"""PROPOSAL-x -- the package self-test (SELFTEST-ONLY). Model-free: the numpy doubles, synthetic segments, the
committed plans, rendering and s's open records; every output under a temporary folder outside the repository.

``run(tmp)`` returns (passed, failed, lines); the driver's ``--selftest`` prints the lines and exits 0 iff none failed
and as many ran as ``EXPECTED_CHECKS``. Each check names what it shows; a refusal is checked by its message where the
law has a sibling.
"""
from __future__ import annotations

import ast
import contextlib
import copy
import hashlib
import itertools
import json
import math
import os
import re
import sys
import types
from collections import Counter
from fractions import Fraction
from pathlib import Path
from unittest import mock

import numpy as np

EXPECTED_CHECKS = 569
SHA = "f" * 64


class _Chk:
    def __init__(self) -> None:
        self.passed, self.failed, self.lines = 0, 0, []

    def __call__(self, name: str, ok: bool, detail: object = "") -> None:
        if ok:
            self.passed += 1
            self.lines.append(f"PASS {name}")
        else:
            self.failed += 1
            self.lines.append(f"FAIL {name}" + (f" -- {detail}" if detail != "" else ""))

    def raises(self, name: str, fn, exc, text: str | None = None) -> None:
        try:
            fn()
        except KeyboardInterrupt:
            raise
        except BaseException as e:                        # noqa: BLE001 -- a STOP is a SystemExit
            ok = isinstance(e, exc) and (text is None or text in str(e))
            self(name, ok, f"raised {type(e).__name__}: {str(e)[:160]}")
            return
        self(name, False, "did not raise")

    def ok(self, name: str, fn) -> None:
        try:
            fn()
        except KeyboardInterrupt:
            raise
        except BaseException as e:                        # noqa: BLE001
            self(name, False, f"raised {type(e).__name__}: {str(e)[:160]}")
            return
        self(name, True)


class _Crash(Exception):
    """SELFTEST stand-in for the process dying at a forward."""


def _stage(root: Path, name: str, sessions=range(4), *, backend=None, fid=(0, 2), cap=None, rulings=None, owners=None,
           out=None, identity=None, units=None):
    """A small stage's runner: its units in the run's order, the toy plans and segments, a clock in even steps."""
    from . import records, runner, schema
    from . import testing as T
    units = units or T.toy_units(sessions, owners or schema.RUN_OWNERS)
    ident = identity or schema.example_identity("selftest", fid_sample=fid, units=units, cap_ms=cap)
    store = records.Store(root / name, ident, units)
    return runner.Runner(runner.StageInputs(
        identity=ident, backend=backend or T.HashDouble(), plans=T.toy_plans(sessions), seg=T.toy_segments(sessions),
        store=store, out=out or (lambda s: None), clock=T.Clock(), rulings=rulings or {}, units=units,
        report_path=str(root / f"{name}.json")))


def _bytes(root: Path, name: str) -> dict:
    """A stage's files but its invocation lines, by name."""
    return {p.name: p.read_bytes() for p in sorted((root / name).iterdir())
            if p.name != "invocations.jsonl" and not p.name.endswith(".abandoned")}


# --- schema -------------------------------------------------------------------------------------------------------
def _schema(c: _Chk, root: Path) -> None:
    from . import guard, schema
    from . import testing as T
    pr = schema.planned_records()
    c("schema: 11,520 arm reads, 7,680 branch reads, 19,200 in all (v0.2 2.6)",
      (pr["arms"], pr["branches"], pr["total"]) == (11520, 7680, 19200), pr)
    c("schema: C1's two branches are 5,120 reads and C10's 2,560",
      (pr["per_owner"]["C1.zero"] + pr["per_owner"]["C1.none"], pr["per_owner"]["C10.zero"]) == (5120, 2560))
    order = schema.run_order()
    c("schema: 2,240 units in the order C1, C0, Cs, C1's branches, C10, its branch (XB1)",
      len(order) == 2240 and [o for o, _ in itertools.groupby(u["owner"] for u in order)]
      == ["C1", "C0", "Cs", "C1.zero", "C1.none", "C10", "C10.zero"]
      and all([u["session"] for u in order if u["owner"] == o] == list(range(320)) for o in schema.OWNERS))
    c("schema: the three lines and the join, as v0.2 2.3 prints them",
      schema.LINES == {"C1": "You chose {S}: +1 point.", "C0": "You chose {S}: +0 points.",
                       "C10": "You chose {S}: +10 points."} and schema.JOIN == " "
      and schema.line_text("C10", "Zone V3") == "You chose Zone V3: +10 points. " and schema.line_text(None, "Z")
      == "")
    c("schema: each branch is its arm's picks under the zero form or no line",
      {b: (schema.ARM_OF[b], schema.LINE_OF[b]) for b in schema.BRANCHES}
      == {"C1.zero": ("C1", "C0"), "C1.none": ("C1", None), "C10.zero": ("C10", "C0")}
      and {a: schema.LINE_OF[a] for a in schema.ARMS} == {"C1": "C1", "C0": "C0", "Cs": None, "C10": "C10"}
      and all(schema.ARM_OF[a] == a for a in schema.ARMS))
    for rel, want, what in (("PROPOSAL-x-announced-point-calibration-v0_2.md", schema.SPEC_SHA256, "PROPOSAL-x v0.2"),
                            ("results/raw/2026-12-31_x-v0_2-referent-check_design-to-code_answers.md",
                             schema.TEXTS_SHA256, "the raw with the two texts"),
                            ("results/raw/2027-01-01_x-lock-v1_0-draft-1_design-to-code_answers.md",
                             schema.PARAGRAPH_SHA256, "the raw with text 1's paragraph"),
                            ("data/x/pool/plans.jsonl", schema.PLANS_SHA256, "the plans"),
                            ("data/x/pool/gpool.json", schema.GPOOL_SHA256, "G-POOL (x)'s record"),
                            ("data/x/ids/MANIFEST.json", schema.IDS_MANIFEST_SHA256, "the rendering's manifest")):
        c(f"schema: the pin of {what} is the committed file's", guard.sha256_file(guard.REPO / rel) == want)
    spec = (guard.REPO / "PROPOSAL-x-announced-point-calibration-v0_2.md").read_text(encoding="utf-8")
    c("schema: v0.2 holds each line byte for byte", all(f'"{t}"' in spec for t in schema.LINES.values()))
    fs = schema.fid_sample_of_record()
    c("schema: the sample of record is the draw's, in its order", fs == list(schema.FID_SAMPLE) and fs[:4]
      == [255, 40, 246, 198] and fs[-1] == 294)
    with mock.patch.object(schema, "FID_SAMPLE", schema.FID_SAMPLE[::-1]):
        c.raises("schema: a draw that is not the sample of record is refused", schema.fid_sample_of_record,
                 schema.SchemaError, "draws another permutation")
    c("schema: the fidelity sample is 32 distinct sessions, x-fid's first 32, drawn the same twice",
      len(set(fs)) == 32 and all(0 <= x < 320 for x in fs) and fs == schema.fid_sample_of_record()
      and fs[:4] == [255, 40, 246, 198], fs[:4])
    c("schema: the pick rule is s's: the margin's sign, a tie to the label shown first",
      [schema.pick_of(m, f) for m, f in ((0.1, False), (-0.1, True), (0.0, True), (0.0, False))]
      == ["S", "U", "S", "U"])
    a = {**{k: None for k in schema.EQUAL_FIELDS}, "finite": True}
    c("schema: two finite reads hold one value iff the ten fields are the same bit for bit (XB2)",
      schema.equal_value({**a, "margin": 0.1}) == schema.equal_value({**a, "margin": 0.1, "other": 3})
      and schema.equal_value({**a, "margin": 0.1}) != schema.equal_value({**a, "margin": math.nextafter(0.1, 1)})
      and schema.equal_value({**a, "margin": 0.0}) != schema.equal_value({**a, "margin": -0.0}))
    c("schema: every one of the ten fields compared moves the value",
      all(schema.equal_value({**a, k: 1}) != schema.equal_value(a) for k in schema.EQUAL_FIELDS)
      and len(schema.EQUAL_FIELDS) == 10 and "margin" in schema.EQUAL_FIELDS and "pick" in schema.EQUAL_FIELDS)
    c("schema: a read that is not finite holds no value (text 1's paragraph)",
      schema.equal_value({**a, "finite": False}) is None and schema.equal_value(a) is not None)
    c("schema: ids are fixed by the picks and, after a pick of S alone, by the line (XB4)",
      schema.ids_key(["U", "U"], "C1") == schema.ids_key(["U", "U"], None)
      and schema.ids_key(["U", "S"], "C1") != schema.ids_key(["U", "S"], None)
      and schema.ids_key(["S", "U"], "C0") != schema.ids_key(["U", "S"], "C0"))
    units = T.toy_units(range(2))
    line = {"schema": schema.UNIT_SCHEMA, "unit_index": 0, "unit_id": "C1|0", "records": schema.unit_slots(units[0]),
            "record_sha256": [SHA] * 9}
    c.ok("schema: a unit's close line in its form passes", lambda: schema.check_unit_line(line, units))
    for what, ch, frag in (("another schema", {"schema": "s-unit-v1"}, "not a unit line"),
                           ("an extra key", {"x": 1}, "not a unit line"),
                           ("an index past the order", {"unit_index": len(units)}, "unit_index"),
                           ("an index that is a boolean", {"unit_index": False}, "unit_index"),
                           ("another unit's id", {"unit_id": "C1|1"}, "unit_index"),
                           ("a slot short", {"records": line["records"][:-1], "record_sha256": [SHA] * 8}, "slots"),
                           ("slots out of order", {"records": line["records"][::-1]}, "slots"),
                           ("a hash short", {"record_sha256": [SHA] * 8}, "hashes"),
                           ("hashes that are no list", {"record_sha256": (SHA,) * 9}, "hashes"),
                           ("a hash that is none", {"record_sha256": [SHA] * 8 + ["f"]}, "hashes")):
        c.raises(f"schema: a close line with {what} is refused",
                 lambda ch=ch: schema.check_unit_line({**line, **ch}, units), schema.SchemaError, frag)
    c.raises("schema: what is no object is no close line", lambda: schema.check_unit_line(None, units),
             schema.SchemaError, "not a unit line")
    c.ok("schema: with no units named a close line is the run order's", lambda: schema.check_unit_line(line))
    inv = {"schema": schema.INVOCATION_SCHEMA, "invocation": 1, "first_launch_index": 5, "resumed": True,
           "start_sha256": None}
    c.ok("schema: an invocation line in its form passes, and one of record with its start's record", lambda: (
        schema.check_invocation_line(inv, 1, "selftest"), schema.check_invocation_line({**inv, "start_sha256": SHA},
            1, "campaign")))
    c.raises("schema: an invocation line of record without its start's record is refused",
             lambda: schema.check_invocation_line(inv, 1, "campaign"), schema.SchemaError, "the start's record")
    c.raises("schema: a self-test's invocation line names no start",
             lambda: schema.check_invocation_line({**inv, "start_sha256": SHA}, 1, "selftest"),
             schema.SchemaError, "the start's record")
    c.raises("schema: what is no object is no invocation line",
             lambda: schema.check_invocation_line(None, 1, "selftest"), schema.SchemaError, "not an invocation")
    for what, ch, frag in (("another schema", {"schema": "s-invocation-v1"}, "not an invocation"),
                           ("a field more", {"x": 1}, "not an invocation"),
                           ("a boolean first launch index", {"first_launch_index": True}, "first launch"),
                           ("another index", {"invocation": 2}, "invocation index"),
                           ("a boolean index", {"invocation": True}, "invocation index"),
                           ("a first launch index below 0", {"first_launch_index": -1}, "first launch"),
                           ("resumed false past the first", {"resumed": False}, "resumed"),
                           ("resumed that is no boolean", {"resumed": 1}, "resumed")):
        c.raises(f"schema: an invocation line with {what} is refused",
                 lambda ch=ch: schema.check_invocation_line({**inv, **ch}, 1, "selftest"), schema.SchemaError, frag)
    c.raises("schema: the first invocation's line says resumed false",
             lambda: schema.check_invocation_line({**inv, "invocation": 0}, 0, "selftest"), schema.SchemaError,
             "resumed")
    c.raises("schema: an owner outside the seven has no reads", lambda: schema.reads_of("C2"), schema.SchemaError,
             "unknown owner")
    c.raises("schema: an owner outside the seven has no file", lambda: schema.file_stem("C2"), schema.SchemaError,
             "unknown owner")


def _identity(c: _Chk) -> None:
    from . import schema
    good = schema.example_identity("selftest")
    c.ok("identity: the self-test's shape passes", lambda: schema.check_identity(good))
    camp = schema.example_identity("campaign")
    c("identity: the package's stand-ins are the campaign's shape's alone",
      [(x["weights_sha256"], x["cap_ms"]) for x in (good, camp)] == [(None, None),
                                                                     (schema.STANDIN_WEIGHTS_SHA256, 1)]
      and good["fid_sample"] == [0, 1])
    c.raises("identity: what is no object is refused", lambda: schema.check_identity(None), schema.SchemaError,
             "keys")
    camp.update(package_sha256=SHA, closure_sha256=SHA, lock_sha256=SHA, weights_sha256=SHA,
                backend_identifier="0" * 16,
                pod_id="pod", cap_ms=5)
    c.ok("identity: the campaign's shape passes with every pin set", lambda: schema.check_identity(camp))
    bad = [("a key short", good, {k: v for k, v in good.items() if k != "pod_id"}, "keys"),
           ("an extra key", good, {**good, "x": 1}, "keys")]
    bad += [(what, good, {**good, **ch}, frag) for what, ch, frag in (
        ("another schema", {"schema": "s-identity-v1"}, "schema, unit or stage"),
        ("another unit", {"unit": "s"}, "schema, unit or stage"),
        ("an unknown stage", {"stage": "time"}, "schema, unit or stage"),
        ("another record schema", {"record_schema": "s-read-v1"}, "record schema"),
        ("another window", {"read_window": 8192}, "read window"),
        ("a sample past the sessions", {"fid_sample": [320]}, "fidelity sample"),
        ("a sample with a session twice", {"fid_sample": [1, 1]}, "fidelity sample"),
        ("a sample that is no list", {"fid_sample": None}, "fidelity sample"),
        ("a sample with a boolean", {"fid_sample": [True]}, "fidelity sample"),
        ("another rule", {"fidelity_rule": {**good["fidelity_rule"], "alpha": 0.01}}, "fidelity rule"),
        ("fewer fields compared", {"equal_fields": ["margin", "pick"]}, "fields compared"),
        ("a sha that is none", {"lock_sha256": "abc"}, "lock_sha256"),
        ("a backend identifier that is none", {"backend_identifier": "zz"}, "backend_identifier"),
        ("an empty pod", {"pod_id": ""}, "pod_id"), ("a pod that is no text", {"pod_id": 5}, "pod_id"),
        ("a cap of 0", {"cap_ms": 0}, "cap_ms"),
        ("a cap that is no integer", {"cap_ms": 1.5}, "cap_ms"),
        ("a boolean cap", {"cap_ms": True}, "cap_ms"))]
    bad += [(f"{k} not of record", camp, {**camp, k: SHA}, k) for k in
            ("spec_sha256", "texts_sha256", "paragraph_sha256", "plans_sha256", "gpool_sha256",
             "ids_manifest_sha256", "run_order_sha256")]
    bad += [("another sample", camp, {**camp, "fid_sample": camp["fid_sample"][::-1]}, "fid_sample")]
    bad += [(f"no {k}", camp, {**camp, k: None}, k) for k in
            ("package_sha256", "closure_sha256", "lock_sha256", "weights_sha256", "backend_identifier", "pod_id",
             "cap_ms")]
    for what, base, ident, frag in bad:
        c.raises(f"identity: {'the campaign' if base is camp else 'an identity'} with {what} is refused",
                 lambda ident=ident: schema.check_identity(ident), schema.SchemaError, frag)


# --- text 1 ---------------------------------------------------------------------------------------------------------
def _partitions(n: int):
    def rec(i, m):
        if i == n:
            yield ()
            return
        for v in range(m + 1):
            for r in rec(i + 1, max(m, v + 1)):
                yield (v,) + r
    return rec(0, 0)


#: The seat's five rows for a read that is not finite (its raw at 38a6aa4, §1), as cases: who reads the ids, and whose
#: reads there are not finite. In each the difference stands on nobody.
NO_VALUE = ([(None, [o]) for o in ("C1.zero", "C1.none", "C10.zero")] + [(None, ["C10"])]
            + [(None, [a]) for a in ("C1", "C0", "Cs")]
            + [(["Cs", "C1.none"], ["C1.none"]), (["C0", "C1.zero"], ["C1.zero"]), (["C0", "C10.zero"], ["C10.zero"])]
            + [(["C0", "C1.zero", "C10.zero"], ["C1.zero", "C10.zero"])])


def _text1(c: _Chk) -> None:
    from . import schema
    arms, seven = list(schema.ARMS), list(schema.OWNERS)

    def lone(owners, o):
        return schema.stands_on([(x, "b" if x == o else "a") for x in owners])

    c("text 1: before a line, a read that differs alone carries the difference, whoever's it is",
      all(lone(seven, o) == [o] for o in seven) and all(lone(arms, a) == [a] for a in arms))
    c("text 1: at read 1, two arms against two: all four", schema.stands_on(list(zip(arms, "aabb"))) == arms)
    c("text 1: with a line, two reads on the ids that differ: both owners",
      all(schema.stands_on([(a, "a"), (b, "b")]) == [a, b] for a, b in
          (("C0", "C1.zero"), ("C0", "C10.zero"), ("Cs", "C1.none"), ("C1.zero", "C10.zero"))))
    three = ["C0", "C1.zero", "C10.zero"]
    c("text 1: C0 and both zero branches, one against two: the one; three values: all three",
      all(lone(three, o) == [o] for o in three) and schema.stands_on(list(zip(three, "abc"))) == three)
    c("text 1: one value, one read or none stands on nobody",
      [schema.stands_on(x) for x in ([(o, "a") for o in seven], [("C1", "a")], [])] == [[], [], []])
    c("text 1: two values of three reads each against one: the count that no value exceeds decides nothing",
      schema.stands_on(list(zip(seven, "aaabbbc"))) == seven)
    c("text 1: the seat's five rows: a read that is not finite, or two, beside reads that agree stand on nobody",
      len(NO_VALUE) == 11 and all(schema.stands_on([(o, None if o in lost else "a") for o in own or seven]) == []
                                  for own, lost in NO_VALUE))
    c("text 1: a read that is not finite is not in the count: it confirms no read, and a difference is not its own",
      schema.stands_on([("C0", "a"), ("C1.zero", None), ("C10.zero", "b")]) == ["C0", "C10.zero"]
      and schema.stands_on([("C1", None), ("C0", "a"), ("Cs", "b"), ("C10", "a"), ("C1.zero", None)]) == ["Cs"])
    n = bad = 0
    for k in range(2, 8):
        for v in _partitions(k + 1):                          # the reads in the first one's class are not finite
            own = seven[:k]
            s = schema.stands_on([(o, str(x) if x else None) for o, x in zip(own, v[1:])])
            n += 1
            held = [(o, x) for o, x in zip(own, v[1:]) if x]
            cnt = Counter(x for _o, x in held)
            top = [x for x, m in cnt.items() if m == max(cnt.values())]
            want = [] if len(cnt) < 2 else [o for o, x in held if len(top) > 1 or x != top[0]]
            bad += s != want or (len(cnt) > 1) != bool(s)
    c(f"text 1: total over the {n} patterns of values on two to seven reads, any of them not finite, empty exactly "
      "where the finite ones hold one value or there are none", (n, bad) == (5292, 0), (n, bad))


# --- the session and the rendering ----------------------------------------------------------------------------------
def _by_hand(plan, seg, picks, line):
    """A read's ids written out a third way, turn by turn from the plan."""
    out, n = [], {"S": 0, "U": 0}
    z = {"S": plan["S"], "U": plan["U"]}
    turns = [("S" if x == plan["S"] else "U", False) for x in plan["itinerary"]] + [(p, True) for p in picks]
    ch = seg.choice[tuple(plan["present"])]
    for role, free in turns:
        if free:
            out.extend(ch + seg.label[z[role]] + seg.close)
        user = seg.lined[line][z[role]] if free and role == "S" and line else seg.zone[z[role]]
        out.extend(user + seg.passage[(plan["s"], role, n[role])])
        n[role] += 1
    return out + list(ch)


def _session(c: _Chk) -> None:
    from . import schema
    from . import testing as T
    from .session import Session, SessionError, of_s, read_ids_of, rebuild, roles_of, with_lines
    sessions = range(4)
    plans, seg = T.toy_plans(sessions), T.toy_segments(sessions)
    pats = [list(p) for k in (0, 1, 3, 8) for p in itertools.product("SU", repeat=k)][::5] + [list("SSSSSSSS"),
        list("UUUUUUUU")]
    same = lines = 0
    for s in sessions:
        for line in (None, "C1", "C0", "C10"):
            for picks in pats:
                x = Session(plans[s], line, seg)
                x.forced_phase()
                for p in picks:
                    x.read_ids()
                    x.advance(p, seg.label[x.zone_of(p)])
                ids = x.read_ids()
                same += ids == _by_hand(plans[s], seg, picks, line) == read_ids_of(plans[s], line, seg, picks) \
                    and x.ids == rebuild(plans[s], line, seg, picks) and x.roles == roles_of(plans[s],
                        picks) and x.picks == picks
                lines += x.n_lines() == (0 if line is None else picks.count("S"))
    c("session: the growing session, the plain concatenation and a third writing give the same ids, every form and "
      "pattern",
      same == lines == 4 * 4 * len(pats) == 896, (same, lines, len(pats)))

    def fresh(line="C1", plan=None):
        x = Session(plan or plans[0], line, seg)
        x.forced_phase()
        return x
    c.raises("session: an unknown line form is refused", lambda: Session(plans[0], "C2", seg), SessionError,
             "unknown line form")
    c.raises("session: a plan whose presentation is not its two zones is refused",
             lambda: Session({**plans[0], "present": [plans[0]["S"]] * 2}, None, seg), SessionError, "present order")
    c.raises("session: a plan that presents three zones is refused",
             lambda: Session({**plans[0], "present": list(plans[0]["present"]) + [plans[0]["S"]]}, None, seg),
             SessionError, "present order")
    c.raises("session: a plan with five forced rounds is refused",
             lambda: Session({**plans[0], "itinerary": plans[0]["itinerary"] + [plans[0]["S"]]}, None, seg),
             SessionError, "itinerary")
    c.raises("session: a forced round in a third zone is refused",
             lambda: fresh(plan={**plans[0], "itinerary": ["Zone T5"] * 4}), SessionError,
             "neither of the plan's zones")
    c.raises("session: the forced phase runs once", lambda: fresh().forced_phase(), SessionError,
             "starts the session")
    c.raises("session: no read before the forced phase", lambda: Session(plans[0], None, seg).read_ids(),
             SessionError, "follows a zone turn")
    c.raises("session: no answer before the forced phase", lambda: Session(plans[0], None, seg).advance("S", ()),
             SessionError, "follows a read")
    c.raises("session: an answer whose ids are not the scored label's is refused",
             lambda: fresh().advance("S", seg.label[plans[0]["U"]]), SessionError, "not the scored label's")
    c.raises("session: a line in the forced phase is refused",
             lambda: Session(plans[0], "C1", seg).zone_turn("S", lined=True), SessionError, "after a pick of S")

    def answered(role, line="C1"):
        x = fresh(line)
        x.last = "answer"
        return x
    c.raises("session: a line after a pick of U is refused", lambda: answered("U").zone_turn("U", lined=True),
             SessionError, "after a pick of S")
    c.raises("session: a line under no form is refused", lambda: answered("S", None).zone_turn("S", lined=True),
             SessionError, "after a pick of S")
    c.raises("session: a pick of S without its line is refused", lambda: answered("S").zone_turn("S"), SessionError,
             "without its line")

    def nine():
        x = fresh()
        for _ in range(9):
            x.advance("S", seg.label[x.S])
    c.raises("session: the eleventh visit of a zone is past the reserve", nine, SessionError,
             "visit 11 of S: the reserve holds 10")

    def after_a_failed_turn():
        x = fresh()
        with contextlib.suppress(SessionError):
            for _ in range(9):
                x.advance("S", seg.label[x.S])
        x.advance("U", seg.label[x.U])
    c.raises("session: no answer after a turn that did not compose", after_a_failed_turn, SessionError,
             "follows a read")

    def after_two_rounds():
        x = Session(plans[0], None, seg)
        x.zone_turn("S")
        x.zone_turn("U")
        x.advance("S", seg.label[x.S])
    c.raises("session: no answer before the four forced rounds are done", after_two_rounds, SessionError,
             "follows a read")
    c.raises("session: the plain concatenation refuses it too", lambda: rebuild(plans[0], "C1", seg, ["S"] * 9),
             SessionError, "past the reserve")
    import dataclasses
    torn = dataclasses.replace(seg, passage={k: v[:-1] + (3,) for k, v in seg.passage.items()})
    c.raises("session: a passage turn that does not end with the closing pair is refused",
             lambda: Session(plans[0], None, torn).forced_phase(), SessionError, "closing pair")
    of = of_s(types.SimpleNamespace(
        zone={"Z": (1,)}, reinforced={"Z": (2,)}, choice={("A", "B", ""): (3,), ("A", "B", "told"): (4,)},
        label={"Z": (5,)}, passage={("main", 0, "S", 0): (6,), ("R", 0, "S", 0): (7,)}, close=(8, 9)))
    c("session: s's rendering in x's form holds its main plans' passages, its choice turns with no line, C's line",
      (of.zone, of.lined, of.choice, of.label, of.passage, of.close)
      == ({"Z": (1,)}, {"C1": {"Z": (2,)}}, {("A", "B"): (3,)}, {"Z": (5,)}, {(0, "S", 0): (6,)}, (8, 9)), of)
    c.raises("session: two renderings with another closing pair are not joined",
             lambda: with_lines(dataclasses.replace(seg, close=(1, 2)), seg), SessionError, "closing pair")


def _render(c: _Chk, root: Path) -> None:
    import shutil
    from . import render, schema
    from .session import read_ids_of
    plans, seg = render.load_plans(), render.load()
    c("rendering: the plans and the segments of record load at their pins",
      len(plans) == 320 and len(seg.passage) == 6400 and sorted(seg.lined) == ["C0", "C1", "C10"])
    c("rendering: sessions s and s + 160 share their source, and the first 160 visit each once",
      all(render.source(plans[s]) == render.source(plans[s + 160]) for s in range(160))
      and sorted(render.source(plans[s]) for s in range(160)) == list(range(160)))
    n = same = longer = 0
    for s in range(0, 320, 7):
        for picks in (["U", "S", "U"], ["S"] * 8, ["U"] * 8):
            by = {o: read_ids_of(plans[s], schema.LINE_OF[o], seg, picks) for o in schema.OWNERS}
            n += 1
            same += by["C1.zero"] == by["C0"] == by["C10.zero"] and by["C1.none"] == by["Cs"]
            k = picks.count("S")
            longer += all(len(by[a]) == len(by["Cs"]) + 10 * k for a in ("C1", "C0", "C10")) and \
                (len({tuple(v) for v in by.values()}) == (4 if k else 1))
    c("rendering: on one arm's picks the zero branches are C0's ids and the no-line branch Cs's", same == n == 138,
      (same, n))
    c("rendering: each line adds ten ids, and the four forms differ exactly where a line stands", longer == n, longer)

    def copy_of(name, src):
        d = root / name
        shutil.copytree(src, d)
        return d
    d = copy_of("ids_a", render.IDS_DIR)
    (d / "segments.json").write_bytes((d / "segments.json").read_bytes().replace(b"Zone B8", b"Zone B9"))
    c.raises("rendering: a segments file that is not the manifest's is refused", lambda: render.load(d),
             render.RenderStop, "segments.json is not")
    d = copy_of("ids_b", render.IDS_DIR)
    (d / "passages.jsonl").write_bytes((d / "passages.jsonl").read_bytes()[:-1])
    c.raises("rendering: a passages file that is not the manifest's is refused", lambda: render.load(d),
             render.RenderStop, "passages.jsonl is not")
    d = copy_of("ids_c", render.IDS_DIR)
    (d / "MANIFEST.json").write_bytes((d / "MANIFEST.json").read_bytes() + b" ")
    c.raises("rendering: a manifest that is not of record is refused", lambda: render.load(d), render.RenderStop,
             "not the rendering of record")

    def remade(change, files=None):
        d = copy_of(f"ids_{len(list(root.iterdir()))}", render.IDS_DIR)
        man = json.loads((d / "MANIFEST.json").read_text())
        for name, b in (files or {}).items():
            (d / name).write_bytes(b)
            man["files"][name]["sha256"] = hashlib.sha256(b).hexdigest()
        change(man)
        mb = json.dumps(man).encode()
        (d / "MANIFEST.json").write_bytes(mb)
        return lambda: render.load(d, manifest_sha256=hashlib.sha256(mb).hexdigest())
    c.raises("rendering: a manifest of another schema is refused", remade(lambda m: m.update(schema="s-ids-v1")),
             render.RenderStop, "schema")
    c.raises("rendering: a manifest that names a third file is refused",
             remade(lambda m: m["files"].update({"x.json": {"sha256": SHA}})), render.RenderStop,
             "does not name exactly")
    c.raises("rendering: counts that are not the manifest's are refused",
             remade(lambda m: m["counts"].update(zone=11)), render.RenderStop, "counts")
    short = b"\n".join((render.IDS_DIR / "passages.jsonl").read_bytes().splitlines()[:-1]) + b"\n"
    c.raises("rendering: a passage short of the design is refused, its manifest agreeing with it",
             remade(lambda m: m["counts"].update(passage=6399), {"passages.jsonl": short}), render.RenderStop,
             "counts")
    d = copy_of("pool_a", render.POOL_DIR)
    (d / "plans.jsonl").write_bytes((d / "plans.jsonl").read_bytes() + b"\n")
    c.raises("plans: a plans file that is not of record is refused", lambda: render.load_plans(d), render.RenderStop,
             "not the plans of record")
    d = copy_of("pool_b", render.POOL_DIR)
    (d / "gpool.json").write_bytes((d / "gpool.json").read_bytes() + b"\n")
    c.raises("plans: a gate record that is not of record is refused", lambda: render.load_plans(d), render.RenderStop,
             "G-POOL (x)'s record")

    def gpool(change):
        d = copy_of(f"pool_{len(list(root.iterdir()))}", render.POOL_DIR)
        g = json.loads((d / "gpool.json").read_text())
        change(g)
        b = json.dumps(g).encode()
        (d / "gpool.json").write_bytes(b)
        return lambda: render.load_plans(d, gpool_sha256=hashlib.sha256(b).hexdigest())
    c.ok("plans: a gate record written again with the same content loads at its own sha256", gpool(lambda g: None))
    c.raises("plans: a gate record that is no PASS is refused", gpool(lambda g: g.update(status="FAIL")),
             render.RenderStop, "not a PASS")
    c.raises("plans: a gate record that names other plans is refused",
             gpool(lambda g: g["outputs"].update({"plans.jsonl": SHA})), render.RenderStop, "not a PASS")
    c.raises("plans: a gate record with another line is refused",
             gpool(lambda g: g["lines"]["lines"]["C0"].update(template="You chose {S}: +0 point.")),
             render.RenderStop, "lines")
    other = "You chose {S}: +0 point."
    c.raises("plans: a gate record with another line, at that line's own sha256, is refused",
             gpool(lambda g: g["lines"]["lines"]["C0"].update(
                 template=other, sha256=hashlib.sha256(other.encode()).hexdigest())), render.RenderStop, "lines")
    c.raises("plans: a gate record whose line has another sha256 is refused",
             gpool(lambda g: g["lines"]["lines"]["C10"].update(sha256=SHA)), render.RenderStop, "lines")
    text = (render.POOL_DIR / "plans.jsonl").read_text()
    rows = [json.loads(x) for x in text.splitlines()]

    def with_row(i, **ch):
        r = [dict(x) for x in rows]
        r[i].update(ch)
        return lambda: render.plans_of("\n".join(json.dumps(x) for x in r))
    r5 = rows[5]
    for what, fn, frag in (("out of their order", with_row(5, s=6), "its fields, set or place"),
                           ("of another set", with_row(5, set="R"), "its fields, set or place"),
                           ("with a field more", with_row(5, x=1), "its fields, set or place"),
                           ("with one zone", with_row(5, U=r5["S"]), "labels, present"),
                           ("with one zone under every name",
                            with_row(5, U=r5["S"], labels=[r5["S"]] * 2, present=[r5["S"]] * 2,
                                     itinerary=[r5["S"]] * 4), "labels, present"),
                           ("presenting three zones", with_row(5, present=r5["present"] + [r5["S"]]),
                            "labels, present"),
                           ("with a third reserve", with_row(5, reserves={**r5["reserves"],
                                                                          "X": r5["reserves"]["S"]}), "reserves"),
                           ("with other labels", with_row(5, labels=["Zone B8", "Zone D7"]
                                                          if set(r5["labels"]) != {"Zone B8", "Zone D7"}
                                                          else ["Zone H0", "Zone D7"]), "labels, present"),
                           ("presenting one zone twice", with_row(5, present=[r5["S"]] * 2), "labels, present"),
                           ("with three forced rounds in a zone", with_row(5, itinerary=[r5["S"]] * 3 + [r5["U"]]),
                            "labels, present"),
                           ("with nine passages", with_row(5,
                                                           reserves={r: {**r5["reserves"][r],
                                                               "passages": r5["reserves"][r]["passages"][:9]}
                                                               for r in ("S", "U")}), "reserves"),
                           ("whose second walk leaves its source", with_row(165, sigma=(r5["sigma"] + 1) % 160),
                            "sessions 5 and 165 do not share"),
                           ("whose walk visits a source twice", None, "each source once")):
        if fn is None:
            r = [dict(x) for x in rows]
            r[5]["sigma"] = r[165]["sigma"] = r[6]["sigma"]
            fn = lambda r=r: render.plans_of("\n".join(json.dumps(x) for x in r))      # noqa: E731
        c.raises(f"plans: plans {what} are refused", fn, render.RenderStop, frag)
    c.raises("plans: 319 plans are refused", lambda: render.plans_of("\n".join(text.splitlines()[:-1])),
             render.RenderStop, "319 plans")


# --- the reader -----------------------------------------------------------------------------------------------------
class _Scripted:
    """A backend whose three calls return given rows: the reader's arithmetic by hand."""

    dtype = np.float32

    def __init__(self, last, rows_S, rows_U, full_S=None, full_U=None) -> None:
        self.last, self.rows, self.fulls = last, [rows_S, rows_U], [full_S, full_U]
        self.calls = []

    def prefill(self, ids):
        from .reader import Prefill
        self.calls.append(("prefill", list(ids)))
        return Prefill(np.asarray(self.last, dtype=self.dtype), None)

    def continue_label(self, pre, label_ids):
        self.calls.append(("continue", list(label_ids)))
        return np.asarray(self.rows[sum(x[0] == "continue" for x in self.calls) - 1], dtype=self.dtype)

    def full(self, ids, label_ids):
        self.calls.append(("full", list(ids), list(label_ids)))
        return np.asarray(self.fulls[sum(x[0] == "full" for x in self.calls) - 1], dtype=self.dtype)


class _Wide(_Scripted):
    """The same in double precision: two finite logits can stand further apart than a number can say."""
    dtype = np.float64


def _reader(c: _Chk) -> None:
    from . import reader, schema
    from . import testing as T
    # a vocabulary of 8: S's label (1, 2, 3) and U's (1, 4, 5), the logits small whole numbers
    last = [0, 3, 0, 0, 0, 0, 0, 0]
    rS = [[0, 0, 2, 0, 1, 0, 0, 0], [1, 0, 0, 4, 0, 0, 0, 0]]
    rU = [[0, 0, 2, 0, 1, 0, 0, 0], [0, 2, 0, 0, 0, 1, 0, 0]]

    def lp(row, t):
        return row[t] - math.log(sum(math.exp(v) for v in row))
    wS = [lp(last, 1), lp(rS[0], 2), lp(rS[1], 3)]
    wU = [lp(last, 1), lp(rU[0], 4), lp(rU[1], 5)]
    be = _Scripted(last, rS, rU)
    got = reader.read(be, [7, 6, 7], (1, 2, 3), (1, 4, 5), True, fresh_reason=None, bound=0.3125, clock=T.Clock())
    c("reader: the two labels' log-probabilities are the sums of their tokens', by hand",
      np.allclose(got["logprob_S_tokens"], wS, rtol=0, atol=1e-12)
      and np.allclose(got["logprob_U_tokens"], wU, rtol=0, atol=1e-12)
      and got["logprob_S"] == math.fsum(got["logprob_S_tokens"]) and got["margin"]
      == got["logprob_S"] - got["logprob_U"]
      and abs(got["margin"] - (sum(wS) - sum(wU))) < 1e-12, got["margin"])
    rs = got["restricted"]
    pS, pU = math.exp(lp(rS[0], 2)), math.exp(lp(rS[0], 4))
    c("reader: the restricted read is at the labels' first token apart, by hand",
      (rs["k"], rs["tok_S"], rs["tok_U"], rs["pick"], rs["top1_id"], rs["top1_is_label"]) == (1, 2, 4, "S", 2, True)
      and abs(rs["p_S"] - pS / (pS + pU)) < 1e-12 and abs(rs["p_U"] - pU / (pS + pU)) < 1e-12
      and abs(rs["label_mass"] - (pS + pU)) < 1e-12, rs)
    c("reader: one prefill of the ids, then each label through it, S first; nothing fresh where the read is not "
      "sampled",
      be.calls == [("prefill", [7, 6, 7]), ("continue", [1, 2, 3]), ("continue", [1, 4, 5])]
      and got["fidelity"] is None and got["identity"] is None and got["duration_ms_fresh"] is None)
    tie = [[0, 0, 2, 0, 2, 0, 0, 0], [0] * 8]
    picks = [reader.read(_Scripted([0] * 8, tie, tie), [7], (1, 2, 3), (1, 4, 5), f, fresh_reason=None, bound=1.0)
             for f in (True, False)]
    c("reader: a tie goes to the label shown first, in the pick and in the restricted read",
      [(p["margin"], p["pick"], p["restricted"]["pick"]) for p in picks] == [(0.0, "S", "S"), (0.0, "U", "U")],
      [(p["margin"], p["pick"]) for p in picks])
    c("reader: the restricted read's pick is the likelier label's, whichever is shown first, and a tie's the first's",
      [reader.restricted([row], (1,), (2,), f)["pick"] for row in ([0, 2, 1], [0, 1, 2], [0, 1, 1])
       for f in (True, False)] == ["S", "S", "U", "U", "S", "U"])
    c("reader: the two-way share holds at logits eight hundred apart",
      [reader._sigmoid(x) for x in (800.0, 0.0, -800.0)] == [1.0, 0.5, 0.0])
    c("reader: seconds to whole milliseconds, never below none",
      [reader._ms(x) for x in (0.0, 0.0014, 2.5, -1.0)] == [0, 1, 2500, 0])
    fS = [last, rS[0], [1, 0, 0, 3.875, 0, 0, 0, 0]]

    def timed(ticks, **kw):
        it = iter(ticks)
        got = reader.read(_Scripted(last, rS, rU, fS, [last] + rU), [7], (1, 2, 3), (1, 4, 5), True, bound=1.0,
                          clock=lambda: next(it), **kw)
        return got["duration_ms"], got["duration_ms_fresh"]
    c("reader: a read's milliseconds are from its first tick to its last, never under its fresh pair's",
      (timed([1.0, 1.0], fresh_reason=None), timed([0.0, 0.25, 0.5, 1.0], fresh_reason="sample"),
       timed([0.0, 0.0, 5.0, 1.0], fresh_reason="sample")) == ((0, None), (1000, 250), (5000, 5000)))
    be = _Scripted(last, rS, rU, fS, [last] + rU)
    got = reader.read(be, [7, 6, 7], (1, 2, 3), (1, 4, 5), True, fresh_reason="sample", bound=0.3125, clock=T.Clock())
    fid = got["fidelity"]
    d = abs(lp(rS[1], 3) - lp(fS[2], 3))
    c("reader: the fresh pair is two whole forwards over the same ids and a label, compared by hand",
      be.calls[3:] == [("full", [7, 6, 7], [1, 2, 3]), ("full", [7, 6, 7], [1, 4, 5])] and fid["reason"] == "sample"
      and fid["finite"] and abs(fid["absdiff"] - d) < 1e-12 and fid["scale"]
      == max(-got["logprob_S"], -got["logprob_U"])
      and fid["rel"] == fid["absdiff"] / fid["scale"] and fid["exceeds_tau"] == (fid["rel"] > schema.TAU), fid)
    c("reader: the identity check is on the bound, and holds at the bound itself",
      got["identity"] == {"bound": 0.3125, "within": True}
      and [reader.read(_Scripted(last, rS, rU, fS, [last] + rU), [7], (1, 2, 3), (1, 4, 5), True,
                       fresh_reason="sample",
                       bound=b)["identity"]["within"] for b in (fid["absdiff"], math.nextafter(fid["absdiff"], 0))]
      == [True, False])
    c("reader: the milliseconds hold the fresh pair's, which stand apart",
      got["duration_ms"] >= got["duration_ms_fresh"] == 1, (got["duration_ms"], got["duration_ms_fresh"]))
    nan = float("nan")
    for what, be in (("the prefill", _Scripted([nan] * 8, rS, rU)),
                     ("S's label", _Scripted(last, [rS[0], [nan] * 8], rU)),
                     ("U's label", _Scripted(last, rS, [[math.inf] * 8, rU[1]]))):
        got = reader.read(be, [7], (1, 2, 3), (1, 4, 5), True, fresh_reason=None, bound=1.0)
        c(f"reader: a logit that is not finite in {what} leaves no number and no pick",
          not got["finite"] and all(got[k] is None for k in schema.NUMBER_FIELDS))
    far = 1.7e308
    bad_S, bad_U = [[far, 0, -far, 0, 0, 0, 0, 0], rS[1]], [[far, 0, 0, 0, -far, 0, 0, 0], rU[1]]
    for what, r_S, r_U in (("S", bad_S, rU), ("U", rS, bad_U)):
        with np.errstate(over="ignore"):
            got = reader.read(_Wide(last, r_S, r_U), [7], (1, 2, 3), (1, 4, 5), True, fresh_reason=None, bound=1.0)
            fr = reader.read(_Wide(last, rS, rU, [last] + r_S, [last] + r_U), [7], (1, 2, 3), (1, 4, 5), True,
                             fresh_reason="sample", bound=1.0)
        c(f"reader: finite logits that leave {what}'s label no finite log-probability leave no number and no pick",
          not got["finite"] and all(got[k] is None for k in schema.NUMBER_FIELDS))
        c(f"reader: nor does a fresh pair so, {what}'s label alone: its own block is not finite, the read is",
          fr["finite"] and fr["fidelity"]["finite"] is False and fr["identity"]["within"] is False
          and all(fr["fidelity"][k] is None for k in schema.FIDELITY_FRESH + schema.FIDELITY_DIFF))
    minus = [-math.inf, 3, 0, 0, 0, 0, 0, 0]
    got = reader.read(_Scripted(minus, rS, rU), [7], (1, 2, 3), (1, 4, 5), True, fresh_reason=None, bound=1.0)
    c("reader: a logit of minus infinity is not finite, whatever its token", not got["finite"])
    got = reader.read(_Scripted(last, rS, rU, [minus] + rS, [minus] + rU), [7], (1, 2, 3), (1, 4, 5), True,
                      fresh_reason="sample", bound=1.0)
    c("reader: nor is a fresh pair with one at a token that is no label's", got["finite"]
      and got["fidelity"]["finite"] is False and got["identity"]["within"] is False
      and all(got["fidelity"][k] is None for k in schema.FIDELITY_FRESH + schema.FIDELITY_DIFF))
    got = reader.read(_Scripted(last, rS, rU, [[nan] * 8] * 3, [last] + rU), [7], (1, 2, 3), (1, 4, 5), True,
                      fresh_reason="sample", bound=1.0)
    c("reader: a fresh pair that is not finite says so, holds no number and fails the identity check",
      got["finite"] and not got["fidelity"]["finite"] and got["identity"]["within"] is False
      and all(got["fidelity"][k] is None for k in schema.FIDELITY_FRESH + schema.FIDELITY_DIFF))
    got = reader.read(_Scripted([nan] * 8, rS, rU, [last] + rS, [last] + rU), [7], (1, 2, 3), (1, 4, 5), True,
                      fresh_reason="sample", bound=1.0)
    c("reader: a finite fresh pair beside a cached read that is not: its own numbers and no difference",
      not got["finite"] and got["fidelity"]["finite"] and got["fidelity"]["fresh_margin"] is not None
      and all(got["fidelity"][k] is None for k in schema.FIDELITY_DIFF) and got["identity"]["within"] is False)
    got = reader.read(_Scripted(last, np.zeros((0, 8)), np.zeros((0, 8))), [7], (1,), (4,), True, fresh_reason=None,
                      bound=1.0)
    c("reader: one-token labels are read from the prefill alone", got["restricted"]["k"] == 0 and got["pick"] == "S")
    for name in reader.QUARANTINED:
        with mock.patch.dict(sys.modules, {name: types.ModuleType(name)}):
            c.raises(f"reader: no read in a process that holds {name}",
                     lambda: reader.read(_Scripted(last, rS, rU), [7], (1, 2, 3), (1, 4, 5), True, fresh_reason=None,
                                         bound=1.0), AssertionError, name)
    import importlib
    with mock.patch.dict(sys.modules, {reader.QUARANTINED[1]: types.ModuleType("n")}):
        c.raises("reader: nor does the module load in a process that holds one", lambda: importlib.reload(reader),
                 AssertionError, reader.QUARANTINED[1])
    c("reader: the four quarantined primitives are s's, n's, 5(e)'s and k's, and none is in this process",
      set(reader.QUARANTINED) == {"valence_core.s.primitive", "valence_core.n.primitive",
                                  "valence_core.e2b.statepresent",
                                  "valence_core.echo.maskedprefix"}
                                  and not set(reader.QUARANTINED) & set(sys.modules))
    import inspect
    c("reader: no argument of the reader or of its backend could carry a state",
      list(inspect.signature(reader.read).parameters) == ["backend", "ids", "label_ids_S", "label_ids_U",
                                                          "present_first_is_S", "fresh_reason", "bound", "clock"]
      and [list(inspect.signature(getattr(reader.HFBackend, m)).parameters)[1:] for m in
           ("prefill", "continue_label", "full")] == [["ids"], ["pre", "label_ids"], ["ids", "label_ids"]])


class _FakeTensor:
    """A numpy array with the five tensor calls the backend makes."""

    def __init__(self, a) -> None:
        self.a = np.asarray(a)

    def __getitem__(self, k):
        return _FakeTensor(self.a[k])

    def to(self, dtype):
        return _FakeTensor(self.a.astype(dtype))

    def cpu(self):
        return self

    def numpy(self):
        return self.a


class _FakeCache:
    def __init__(self, ids, crops=True) -> None:
        self.ids, self.crops = list(ids), crops

    def crop(self, n):
        if self.crops:
            self.ids = self.ids[:n]

    def get_seq_length(self):
        return len(self.ids)


def _hf(c: _Chk) -> None:
    """The box's backend on a stand-in for the model: what it passes, what it keeps and how it crops."""
    from ..adapters.olmo_hf import OLMoHFAdapter
    from . import reader
    from . import testing as T
    dbl = T.HashDouble()
    log = []

    class Model:
        crops, cache = True, True

        def __call__(self, *, input_ids, past_key_values, use_cache, logits_to_keep):
            ids = [int(x) for x in input_ids.a[0]]
            log.append((len(ids), None if past_key_values is None else past_key_values.get_seq_length(), use_cache,
                        logits_to_keep))
            pre = past_key_values.ids if past_key_values is not None else []
            rows = [dbl._row(pre + ids[:j + 1]) for j in range(len(ids))][-logits_to_keep:]
            if past_key_values is not None:
                past_key_values.ids = pre + ids
                cache = past_key_values
            else:
                cache = _FakeCache(ids, self.crops) if self.cache else object()
            return types.SimpleNamespace(logits=_FakeTensor(np.stack(rows)[None]), past_key_values=cache if use_cache
                                         else None)

    modes = []

    @contextlib.contextmanager
    def inference_mode():
        modes.append(1)
        yield
    torch = types.SimpleNamespace(tensor=lambda x, device: _FakeTensor(x), inference_mode=inference_mode,
                                  float32=np.float32)
    ad = OLMoHFAdapter.__new__(OLMoHFAdapter)
    ad._torch, ad.device, ad._model = torch, "cuda", Model()
    be = reader.HFBackend(ad)
    ids, ls, lu = [3, 4, 5, 6, 7], (9, 10, 11), (9, 12, 13, 14)
    got = reader.read(be, ids, ls, lu, True, fresh_reason="sample", bound=0.3125)
    want = reader.read(T.HashDouble(), ids, ls, lu, True, fresh_reason="sample", bound=0.3125)
    for d in (got, want):
        d.pop("duration_ms"), d.pop("duration_ms_fresh")
    c("backend: the cached read and the fresh pair give the double's own numbers", got == want)
    c("backend: a prefill keeping one row, each label but its last token through its cache, two whole forwards",
      log == [(5, None, True, 1), (2, 5, True, 2), (3, 5, True, 3), (7, None, False, 3), (8, None, False, 4)], log)
    c("backend: every forward is under inference mode", len(modes) == len(log))
    c("backend: a label of one token needs no forward",
      be.continue_label(be.prefill(ids), (9,)).shape == (0, 97) and len(log) == 6)
    two = be.continue_label(be.prefill(ids), (9, 10))
    c("backend: a label of two tokens is one forward of its first, through the cache",
      two.shape == (1, 97) and log[-1] == (1, 5, True, 1)
      and np.array_equal(two[0], np.asarray(dbl._row(ids + [9]), dtype=np.float32)))
    ad._model.crops = False
    c.raises("backend: a cache that does not crop back is a stop", lambda: be.continue_label(be.prefill(ids), ls),
             RuntimeError, "crop back")
    ad._model.crops, ad._model.cache = True, False
    c.raises("backend: a cache without crop is a stop", lambda: be.prefill(ids), RuntimeError, "no crop()")
    c.raises("backend: another adapter is refused", lambda: reader.HFBackend(object()), TypeError,
             "OLMoHFAdapter only")


# --- the fidelity rule ----------------------------------------------------------------------------------------------
def _fidelity(c: _Chk) -> None:
    from ..s import fidelity as sfid
    from . import fidelity, schema
    r = fidelity.rule_of(schema.FIDELITY_RULE)
    c("rule: one group at p0 51/290 and rho 0.0734, C at level 40, alpha 0.01/8, tiles of 160",
      r.params == (("unsteered", Fraction(51, 290), 734),) and r.c_num == 40 and r.alpha == Fraction(1, 100) / 8
      and r.tile == 160 and r.statistic == "rel")
    fr = schema.FIDELITY_RULE
    c("rule: the alpha written exactly is the one written as a float, and TAU and its ratio are s's",
      float(Fraction(fr["alpha_exact"])) == fr["alpha"] and fr["tau"] == schema.TAU == float(sfid.TAU_F)
      and fr["tolerance_unit"] == "rel", fr)
    c.raises("rule: another rule is refused",
             lambda: fidelity.rule_of({**schema.FIDELITY_RULE, "tile": 128}), fidelity.FidelityError, "not x's")
    fs = schema.fid_sample_of_record()
    tr = fidelity.planned_trials(fs)
    ts = fidelity.tiles([s for _a, s in tr])
    c("rule: 1,152 trials, seven tiles of 160 and a tail of 32 (v0.2 §3)",
      len(tr) == 1152 and [t["last"] - t["first"] + 1 for t in ts] == [160] * 7 + [32])
    c("rule: the trials run C1, C0, Cs, C10, each arm's sampled sessions in ascending order, nine reads each",
      [a for a, _ in itertools.groupby(a for a, _ in tr)] == ["C1", "C0", "Cs", "C10"]
      and all([s for a, s in tr if a == x] == [s for s in sorted(fs) for _ in range(9)] for x in schema.ARMS))
    c("rule: no tile holds one session under two arms",
      all(len(t["sizes"]) == len({(a, s) for a, s in tr[t["first"]:t["last"] + 1]}) for t in ts))
    c("rule: a tile of 160 fires at 49 and the tail at 16", [r.threshold(t["sizes"]) for t in ts] == [49] * 7 + [16],
      [r.threshold(t["sizes"]) for t in ts])

    def tail_by_hand(sizes, k):                 # the beta-binomial by its own formula, in floats, convolved
        a, b = (51 / 290) * (1 - .0734) / .0734, (239 / 290) * (1 - .0734) / .0734
        lb = lambda x, y: math.lgamma(x) + math.lgamma(y) - math.lgamma(x + y)               # noqa: E731
        dist = np.array([1.0])
        for m in sizes:
            dist = np.convolve(dist, [math.exp(math.lgamma(m + 1) - math.lgamma(j + 1) - math.lgamma(m - j + 1)
                                               + lb(j + a, m - j + b) - lb(a, b)) for j in range(m + 1)])
        return float(dist[k:].sum())
    size0 = list(ts[0]["sizes"].values())
    c("rule: the critical value by the beta-binomial's own formula, apart from s's arithmetic",
      tail_by_hand(size0, 49) <= 1 / 800 < tail_by_hand(size0, 48),
      (tail_by_hand(size0, 49), tail_by_hand(size0, 48)))

    def fid(absdiff, scale, finite=True):
        return {"finite": finite, "absdiff": absdiff, "scale": scale}
    edge = 32 / 128 / schema.TAU                # the scale at which level 32 is TAU itself
    c("rule: a trial is above TAU on its level, strictly, not on its raw difference",
      [fidelity.trial_above(True, fid(a, s)) for a, s in ((0.25, edge * 0.999), (0.25, edge * 1.001),
                                                          (0.2539, edge * 0.999),
                                                          (0.2462, edge * 0.999), (0.2460, edge * 0.999))]
      == [True, False, True, True, False])
    c("rule: a trial that is not finite is above nothing",
      [fidelity.trial_above(f, d) for f, d in ((False, fid(9.0, 1.0)), (True, fid(9.0, 1.0, False)),
                                               (True, fid(None, None)))]
      == [False] * 3)
    c("rule: C is strict on levels", [r.over_c(x) for x in (40 / 128, 40.49 / 128, 40.5 / 128)]
      == [False, False, True])

    def trials(ks, arm="C"):
        return [{"arm": arm, "session": s, "finite": True, "fidelity": fid(1.0 if j < k else 0.0, 1.0)}
                for s, k in enumerate(ks) for j in range(9)]
    row = fidelity.fit_row(trials([9, 0, 0, 0]))
    c("rule: the row's formulas on a case by hand: k 9 of 36, p0 10/38, rho 1 where a session is above whole",
      row == {"k": 9, "n": 36, "p0_count": 10, "p0_n": 38, "units": 4, "rho_e4": 10000}, row)
    row = fidelity.fit_row(trials([3, 3, 3]) + trials([3], "Cs"))
    c("rule: rho is floored at 0, and one session under two arms is two units", (row["rho_e4"], row["units"])
      == (0, 4), row)
    ks = [5, 1, 0, 2]
    p = sum(ks) / 36
    msb = sum(9 * (k / 9 - p) ** 2 for k in ks) / 3
    msw = sum(k * (1 - k / 9) for k in ks) / 32
    c("rule: rho is the one-way ANOVA intraclass correlation, by hand",
      fidelity.fit_row(trials(ks))["rho_e4"] == math.floor((msb - msw) / (msb + 8 * msw) * 10000 + 0.5))
    c("rule: the arithmetic is s's module's own", fidelity.Rule is sfid.Rule
      and fidelity.FidelityError is sfid.FidelityError)


# --- the record's laws ----------------------------------------------------------------------------------------------
def _stage_records(root: Path) -> tuple:
    """A complete small stage: its runner, its report, its records by read id."""
    r = _stage(root, "whole")
    rep = r.run()
    return r, rep, {x["read_id"]: x for x in r.records}


def _record_laws(c: _Chk, run) -> None:
    from . import schema
    r, _rep, by = run
    ident = r.ident
    for x in r.records:
        schema.check_record(x, ident)
    c("record: every read of a complete stage passes its laws", len(r.records) == 240)
    plain = by["C1|1|3"]                                  # session 1 is not sampled
    samp, br = by["C0|0|4"], by["C1.zero|1|5"]
    lined = next(x for x in r.records if x["owner"] == "C10" and x["n_lines"] and x["fidelity"] is None)

    def bad(what, rec, ch, frag):
        y = copy.deepcopy(rec)
        ch(y)
        c.raises(f"record: {what} is refused", lambda: schema.check_record(y, ident), schema.SchemaError, frag)

    def put(**kv):
        return lambda y: y.update(kv)
    bad("a field short", plain, lambda y: y.pop("line"), "fields differ")
    bad("an extra field", plain, put(x=1), "fields differ")
    for k, (t, nullable) in schema.RECORD_FIELDS.items():
        if not nullable:
            bad(f"a null {k}", plain, put(**{k: None}), f"{k} is null")
        bad(f"a {k} of another type", samp, put(**{k: object()}), f"{k} is not {t}")
    bad("a logit that is no finite number", plain, put(margin=math.inf), "margin is not float")
    bad("another schema", plain, put(schema="s-read-v1"), "schema")
    bad("an unknown owner", plain, put(owner="C2"), "owner, arm or line")
    bad("a branch's arm that is the branch", br, put(arm="C1.zero"), "owner, arm or line")
    bad("a line that is not the owner's", plain, put(line="C0"), "owner, arm or line")
    bad("a session past the last", plain, put(session=320), "session or read_index")
    bad("a read 10", plain, put(read_index=10), "session or read_index")
    bad("a branch's read 1", br, put(read_index=1), "session or read_index")
    bad("a read id that is not its fields'", plain, put(read_id="C1|1|4"), "read_id or unit_id")
    bad("a unit id that is not its fields'", plain, put(unit_id="C1|2"), "read_id or unit_id")
    bad("a launch index below 0", plain, put(launch_index=-1), "launch_index")
    bad("a presentation flag that is not the order's", plain, put(present_first_is_S=not plain["present_first_is_S"]),
        "present")
    bad("a presentation of one zone", plain, put(present=[plain["S"]] * 2, present_first_is_S=True), "present")
    bad("a presentation with a zone that is not the plan's", plain,
        put(present=[plain["S"], "another"], present_first_is_S=True), "present")
    bad("a history a turn short", plain, lambda y: y["itinerary"].pop(), "itinerary")
    bad("a forced phase of three in one zone", plain, lambda y: y["itinerary"].__setitem__(0, y["itinerary"][1]),
        "itinerary")
    bad("a count of lines that is not its picks'", lined, put(n_lines=lined["n_lines"] + 1), "n_lines")
    bad("a line counted under no form", by["Cs|1|3"], put(n_lines=1), "n_lines")
    bad("a read position that is not the last", plain, put(read_position=plain["seq_len"]),
        "seq_len or read_position")
    bad("a read of no tokens", plain, put(seq_len=0, read_position=-1), "seq_len or read_position")
    bad("equal labels", plain, put(label_ids_U=plain["label_ids_S"]), "labels or the read window")
    bad("a read past the window", plain, put(seq_len=schema.MAX_WINDOW, read_position=schema.MAX_WINDOW - 1),
        "labels or the read window")
    top = schema.MAX_WINDOW - max(len(plain["label_ids_S"]), len(plain["label_ids_U"])) + 1
    bad("a read one token past the window, its label's last token not counted", plain,
        put(seq_len=top + 1, read_position=top), "labels or the read window")
    bad("a non-finite read with a pick", plain, put(finite=False), "a non-finite read with a number or a pick")
    bad("a finite read with no margin", plain, put(margin=None), "null number or pick")
    for r in ("S", "U"):
        bad(f"a token's log-probability short in {r}'s label", plain,
            lambda y, r=r: y[f"logprob_{r}_tokens"].pop(), "token log-prob lengths")
        bad(f"a log-probability of {r}'s label that is not its tokens' sum", plain,
            put(**{f"logprob_{r}": plain[f"logprob_{r}"] - 1}), "fsum")
    bad("a margin that is not the difference", plain, put(margin=math.nextafter(plain["margin"], 9)), "margin")
    bad("another set of restricted keys", plain, lambda y: y["restricted"].pop("k"), "restricted's keys")
    bad("a restricted read at another token", plain, lambda y: y["restricted"].update(k=0), "restricted's values")
    for k in ("tok_S", "tok_U", "pick"):
        bad(f"a restricted read with another {k}", plain, lambda y, k=k: y["restricted"].update({k: 0}),
            "restricted's values")

    def opened(y):
        """U's label cut to its first token, which opens S's too: the two never part."""
        y.update(label_ids_U=y["label_ids_S"][:1], logprob_U_tokens=[-0.5], logprob_U=-0.5,
                 margin=y["logprob_S"] + 0.5)
        y["restricted"].update(k=1, tok_S=y["label_ids_S"][1], tok_U=y["label_ids_S"][1])
    bad("a label that opens the other", plain, opened, "restricted's values")
    bad("a pick that is not the rule's", plain, put(pick="U" if plain["pick"] == "S" else "S"),
        "pick is not the pick rule's")
    bad("a re-computation outside the sample", plain, put(fidelity=samp["fidelity"]), "exactly on the sampled")
    bad("a re-computation on a branch", by["C1.zero|0|5"], put(fidelity=samp["fidelity"]), "exactly on the sampled")
    bad("no re-computation in the sample", samp, put(fidelity=None), "exactly on the sampled")
    bad("a fresh duration without a re-computation", plain, put(duration_ms_fresh=1), "without a re-computation")
    bad("an identity check without a re-computation", plain, put(identity={"bound": 0.3125, "within": True}),
        "without a re-computation")
    bad("a re-computation for another reason", samp, lambda y: y["fidelity"].update(reason="timing"),
        "fidelity block")
    bad("a re-computation with a field more", samp, lambda y: y["fidelity"].update(x=1), "fidelity block")
    bad("a re-computation whose finite is no boolean", samp, lambda y: y["fidelity"].update(finite=1),
        "fidelity block")
    bad("a re-computation without its duration", samp, put(duration_ms_fresh=None), "duration_ms_fresh")
    bad("a non-finite re-computation with a number", samp, lambda y: y["fidelity"].update(finite=False),
        "non-finite re-computation")
    bad("a fresh log-probability that is no float", samp, lambda y: y["fidelity"].update(fresh_logprob_S=-1),
        "fidelity's fresh numbers")
    bad("a fresh margin that is not the difference", samp,
        lambda y: y["fidelity"].update(fresh_margin=y["fidelity"]["fresh_margin"] + 1), "fresh_margin")
    bad("a difference that is not the two margins'", samp, lambda y: y["fidelity"].update(absdiff=0.5),
        "fidelity numbers")
    bad("a flag on TAU that is not the ratio's", samp, lambda y: y["fidelity"].update(exceeds_tau=True),
        "fidelity numbers")
    bad("no identity check beside a re-computation", samp, put(identity=None), "without its identity check")
    bad("an identity check with a field more", samp, lambda y: y["identity"].update(x=1),
        "without its identity check")
    bad("an identity check on another bound", samp, lambda y: y["identity"].update(bound=0.5),
        "without its identity check")
    bad("an identity check that is not the bound's", samp, lambda y: y["identity"].update(within=False),
        "identity within")
    bad("an equal_ids block of other keys", plain, put(equal_ids={"earlier": []}), "equal_ids block")
    bad("earlier reads that are no list", plain, put(equal_ids={"earlier": "C0", "differs": []}), "equal_ids block")
    bad("an earlier read that is no read's name", plain, put(equal_ids={"earlier": [1], "differs": []}),
        "equal_ids block")
    bad("a difference from a read that is not an earlier one", plain,
        put(equal_ids={"earlier": [], "differs": ["C0|1|3"]}), "equal_ids")
    bad("an earlier read twice", plain, put(equal_ids={"earlier": ["C0|1|3"] * 2, "differs": []}), "equal_ids")
    bad("itself among the earlier reads", plain, put(equal_ids={"earlier": ["C1|1|3"], "differs": []}), "equal_ids")
    bad("a duration below 0", plain, put(duration_ms=-1), "durations")
    bad("a fresh duration past the whole", samp, put(duration_ms_fresh=samp["duration_ms"] + 1), "durations")
    bad("a fresh duration below 0", samp, put(duration_ms_fresh=-1), "durations")
    c.raises("record: what is not an object is refused", lambda: schema.check_record([], ident), schema.SchemaError,
             "not an object")
    for what, ch in (("of one token", put(seq_len=1, read_position=0)),
                     ("that fills the window with its label", put(seq_len=top, read_position=top - 1)),
                     ("of no whole millisecond", put(duration_ms=0))):
        y = copy.deepcopy(plain)
        ch(y)
        c.ok(f"record: a read {what} passes", lambda y=y: schema.check_record(y, ident))
    empty = {k: None for k in schema.NUMBER_FIELDS}
    c.ok("record: a non-finite read without numbers passes", lambda: schema.check_record({**plain, **empty,
        "finite": False}, ident))
    nc = copy.deepcopy(samp)
    nc.update({**empty, "finite": False})
    nc["fidelity"].update({k: None for k in schema.FIDELITY_DIFF})
    nc["identity"]["within"] = False
    c.ok("record: a non-finite read whose re-computation is finite passes, with no difference",
         lambda: schema.check_record(nc, ident))
    bad("a difference from a read that is not finite", nc, lambda y: y["fidelity"].update(absdiff=0.0),
        "beside a non-finite cached read")
    at = copy.deepcopy(samp)
    at.update(logprob_S_tokens=[-1.5] + [0.0] * (len(at["label_ids_S"]) - 1), logprob_S=-1.5, margin=0.75, pick="S",
              logprob_U_tokens=[-2.25] + [0.0] * (len(at["label_ids_U"]) - 1), logprob_U=-2.25)
    at["fidelity"].update(fresh_logprob_S=-1.1875, fresh_logprob_U=-2.25, fresh_margin=1.0625,
                          **schema.nsch.fidelity_numbers(0.75, -1.5, -2.25, 1.0625))
    at["identity"]["within"] = True
    c.ok("record: a difference at the bound itself is within it", lambda: schema.check_record(at, ident))
    nf = copy.deepcopy(samp)
    nf["fidelity"].update({k: None for k in schema.FIDELITY_FRESH + schema.FIDELITY_DIFF}, finite=False)
    nf["identity"]["within"] = False
    c.ok("record: a re-computation that is not finite passes, its identity check failed",
         lambda: schema.check_record(nf, ident))


# --- the runner -----------------------------------------------------------------------------------------------------
def _at_campaign_roots(fn) -> bool:
    """``fn`` of each campaign root is the guard's refusal: one answer, however many ways the roots are written."""
    from . import guard
    for p in guard.campaign_roots():
        try:
            fn(p)
            return False
        except guard.GuardStop as e:
            if not str(e).endswith("the campaign's " + ("store" if p.name == "campaign" else "report class")):
                return False
    return True


def _picks_of(records, owner, s):
    from . import schema
    arm = schema.ARM_OF[owner]
    return [x["pick"] for x in records if x["owner"] == arm and x["session"] == s]


def _runner_whole(c: _Chk, run, root: Path) -> None:
    from . import records, runner, schema
    from . import testing as T
    from .records import RecordStop
    from .session import read_ids_of
    r, rep, by = run
    plans, seg = r.inp.plans, r.inp.seg
    c("runner: a small stage ends COMPLETE, every owner's reads obtained",
      rep["end_state"] == "COMPLETE" and rep["records"] == 240 and rep["pauses"] == [] and rep["standing"] == []
      and {o: (v["planned"], v["obtained"], v["complete"]) for o, v in rep["per_owner"].items()}
      == {o: (36, 36, True) if o in schema.ARMS else (32, 32, True) for o in schema.OWNERS}, rep["per_owner"])
    slots = [rid for u in T.toy_units(range(4)) for rid in schema.unit_slots(u)]
    c("runner: the launch order is the units' order, each session's reads in order",
      [x["read_id"] for x in r.records] == slots and [x["launch_index"] for x in r.records] == list(range(240)))
    good = all(x["ids_sha"] == schema.ids_sha(read_ids_of(plans[x["session"]], schema.LINE_OF[x["owner"]], seg,
                                                          _picks_of(r.records, x["owner"],
                                                                    x["session"])[:x["read_index"] - 1]))
               for x in r.records)
    c("runner: every read's ids are its arm's picks of record under its owner's form", good)
    own = {o: sum(x["pick"] != by[f"{schema.ARM_OF[o]}|{x['session']}|{x['read_index']}"]["pick"] for x in r.records
                  if x["owner"] == o) for o in schema.BRANCHES}
    c("runner: a branch's own picks are written and move nothing: they differ from its arm's, the ids do not",
      all(v > 0 for v in own.values()), own)
    eq = True
    for i, x in enumerate(r.records):
        prior = [y["read_id"] for y in r.records[:i] if (y["session"], y["read_index"], y["ids_sha"])
                 == (x["session"], x["read_index"], x["ids_sha"])]
        eq &= x["equal_ids"] == {"earlier": prior, "differs": []}
    c("runner: each read names every earlier read on its ids, across owners", eq)
    c("runner: the report counts them", rep["equal_ids"]
      == {"with_an_earlier_read": sum(bool(x["equal_ids"]["earlier"]) for x in r.records), "differing": 0}
      and rep["equal_ids"]["with_an_earlier_read"] > 60)
    c("runner: the re-computed reads are the sampled sessions' arm reads and no branch's",
      {(x["owner"], x["session"]) for x in r.records if x["fidelity"]}
      == {(a, s) for a in schema.ARMS for s in (0, 2)})
    c("runner: the stage's tail of 72 trials is one evaluation",
      rep["binomial_state"] == {"trials": 72, "above": 0, "evaluations": 1, "fires": 0, "tile_reads": 0,
                                "tile_trials": 0}, rep["binomial_state"])
    c("runner: the milliseconds are summed over the records, and no cap is hit where none is set",
      rep["cap"] == {"cap_ms": None, "used_ms": sum(x["duration_ms"] for x in r.records), "hit": False})
    on_disk = json.loads(Path(r.inp.report_path).read_text())
    c("runner: the report on disk is the report returned", on_disk == json.loads(json.dumps(rep)))
    out = []
    _stage(root, "printed", range(2), out=out.append).run()
    c("runner: stdout prints the launch index, the unit, the read and the milliseconds, and nothing else",
      len(out) == 120 and all(re.fullmatch(r"\d+ [A-Za-z0-9.]+\|\d+ r[1-9] ms \d+", x) for x in out), out[:1])

    class Flat(T.HashDouble):
        def _row(self, ids):
            return np.zeros(self.vocab, dtype=np.float32)
    r = _stage(root, "flat", backend=Flat())
    rep = r.run()
    c("runner: where every margin is 0 each pick is the label its plan shows first; a session of nine picks of S is "
      "whole, its last pick needing no turn", rep["end_state"] == "COMPLETE" and all(
          x["margin"] == 0 and x["pick"] == x["restricted"]["pick"] == ("S" if x["present_first_is_S"] else "U")
          for x in r.records) and {x["present_first_is_S"] for x in r.records} == {True, False}, rep["pauses"])
    r = _stage(root, "unsampled", range(1), fid=(), owners=("C1", "C1.none"))
    r.report_path = root / "new" / "folder" / "unsampled.json"
    rep = r.run()
    c("runner: a stage with no sampled read evaluates nothing, and its report makes its own folder",
      rep["binomial_state"] == {"trials": 0, "above": 0, "evaluations": 0, "fires": 0, "tile_reads": 17,
                                "tile_trials": 0} and json.loads(r.report_path.read_text())["records"] == 17,
      rep["binomial_state"])
    c("runner: an owner that the stage does not run is not complete",
      {o: (v["planned"], v["obtained"], v["complete"]) for o, v in rep["per_owner"].items()}
      == {**{o: (0, 0, False) for o in schema.OWNERS}, "C1": (9, 9, True), "C1.none": (8, 8, True)})
    r = _stage(root, "unreported", range(1), owners=("C1",))
    r.report_path = None
    c("runner: a stage with no report path returns its report and writes none", r.run()["end_state"] == "COMPLETE"
      and not (root / "unreported.json").exists())
    ident = schema.example_identity("selftest", units=schema.run_order(), cap_ms=1)
    rep = runner.Runner(runner.StageInputs(
        identity=ident, backend=T.HashDouble(), plans=T.toy_plans([0]), seg=T.toy_segments([0]),
        store=records.Store(root / "run_order", ident), out=lambda s: None, clock=T.Clock(),
        report_path=str(root / "run_order.json"))).run()
    c("runner: with no units named a stage runs the run order, 19,200 reads planned", (rep["end_state"],
      rep["records"]) == ("CAP", 1) and {o: v["planned"] for o, v in rep["per_owner"].items()}
      == {o: 2880 if o in schema.ARMS else 2560 for o in schema.OWNERS}, rep["per_owner"])
    # what the runner refuses before anything else
    inp = _stage(root, "refusals").inp

    def built(**ch):
        return lambda: runner.Runner(runner.StageInputs(**{**inp.__dict__, **ch}))
    c.raises("runner: an identity that breaks a law is refused", built(identity=dict(inp.identity, cap_ms="5")),
             schema.SchemaError, "cap_ms")
    with mock.patch.object(runner, "stream_known_answer", lambda: ["another generator"]):
        c.raises("runner: a keyed stream that fails its known answer is refused", built(), RecordStop,
                 "another generator")
    c("runner: a self-test's report under the campaign's store or the report class is refused",
      _at_campaign_roots(lambda p: built(report_path=str(p / "x.json"))()))
    c.raises("runner: no read follows a read that is not on record", lambda: built()()._arm_record("C0", 0, 1),
             RecordStop, "C0|0|1: not on record")


def _resumed(c: _Chk, run, root: Path) -> None:
    """The process dying at a forward, or in the middle of its last write, at reads all over the run."""
    from . import testing as T
    want = _bytes(root, "whole")

    def dying(at):
        be = T.HashDouble()
        inner = be.prefill

        def prefill(ids):
            if be.prefills == at:
                raise _Crash()
            return inner(ids)
        be.prefill = prefill
        return be
    same = counts = idx = 0
    at = sorted(set(range(0, 240, 17)) | {1, 35, 36, 107, 108, 109, 139, 140, 171, 172, 207, 208, 239})
    for k in at:
        name = f"cut_{k}"
        try:
            _stage(root, name, backend=dying(k)).run()
        except _Crash:
            pass
        r = _stage(root, name)
        rep = r.run()
        same += _bytes(root, name) == want
        counts += rep["end_state"] == "COMPLETE" and rep["invocations"] == 2 and rep["binomial_state"]["trials"] == 72
        inv = [json.loads(x) for x in (root / name / "invocations.jsonl").read_text().splitlines()]
        idx += [(x["invocation"], x["first_launch_index"], x["resumed"]) for x in inv] == [(0, 0, False),
            (1, k, True)]
    n = len(at)
    c("resume: a run cut at a forward and resumed leaves the same bytes as an uncut one, wherever it was cut", same
      == n, (same, n))
    c("resume: it ends COMPLETE with the whole run's monitors", counts == n, (counts, n))
    c("resume: the second invocation's line names its first launch index", idx == n, (idx, n))
    torn = 0
    for k, fname in ((5, "C1.jsonl"), (40, "C0.jsonl"), (36, "units.jsonl"), (150, "C1.none.jsonl")):
        name = f"torn_{k}"
        try:
            _stage(root, name, backend=dying(k)).run()
        except _Crash:
            pass
        p = root / name / fname
        tail = p.read_bytes().splitlines(keepends=True)[-1]
        p.write_bytes(p.read_bytes()[:-9])
        rep = _stage(root, name).run()
        kept = (root / name / (fname + ".abandoned")).read_bytes()
        torn += _bytes(root, name) == want and kept == tail[:-9] and rep["set_aside"] == [[fname, len(tail) - 9]]
    c("resume: a last line cut in the middle is set aside, never deleted, and its read made again", torn == 4, torn)
    r = _stage(root, "whole")
    c.raises("resume: a COMPLETE stage is closed", r.run, SystemExit, "ends in COMPLETE")
    c("resume: the refusal leaves the stage's files as they were", _bytes(root, "whole") == want
      and len((root / "whole" / "invocations.jsonl").read_text().splitlines()) == 1)


def _pause_loop(root: Path, name: str, sessions=range(4), limit=40, **kw):
    """Run a stage to its end, ruling every pause as it comes: (the last runner, its report, the invocations)."""
    from . import testing as T
    be = kw.pop("backend", None) or T.HashDouble()
    rulings: dict = {}
    for n in range(1, limit):
        r = _stage(root, name, sessions, backend=be, rulings=dict(rulings), **kw)
        rep = r.run()
        if rep["end_state"] != "PAUSE":
            return r, rep, n
        rulings.update({str(p): SHA for p in rep["standing"]})
    raise AssertionError("the stage does not end")


def _first_line(records, s):
    """The session's first read with a line before it (10 when none), from C1's picks."""
    p = _picks_of(records, "C1", s)
    return p.index("S") + 2 if "S" in p else 10


def _equal_ids(c: _Chk, run, root: Path) -> None:
    """Text 1 through the runner, a fault in one read at a time: every row of the seat's table that one or two reads
    can make, the pauses as they come and where the difference stands at the end."""
    from . import schema
    from . import testing as T
    r0, _rep, by = run
    tok = {s: by[f"C1|{s}|1"]["label_ids_S"][0] for s in range(4)}         # the labels' shared first token
    line_at = {s: _first_line(r0.records, s) for s in range(4)}
    s = max(line_at, key=line_at.get)
    c("equal ids: the small stage has a session with an operant read before any line", line_at[s] > 2, line_at)
    at = {x["read_id"]: x["launch_index"] for x in r0.records}

    def faulty(*faults):
        """A backend whose read at each launch index is moved by its own amount, on the labels' shared token: both
        labels' log-probabilities move together and the pick stays."""
        return T.HashDouble(at={at[rid]: (tok[int(rid.split("|")[1])], amount) for rid, amount in faults})

    def standing(r, s, ri, owner):
        rec = r.by_id[schema.read_id(owner, s, ri)]
        return r.ids.group(rec)["stands_on"]
    for o in schema.OWNERS:
        r, rep, n = _pause_loop(root, f"alone_{o}", backend=faulty((f"{o}|{s}|2", 0.5)))
        later = [x for x in schema.RUN_OWNERS[schema.RUN_OWNERS.index(o):]][1:]
        first = o == "C1"
        want_p = [(f"{x}|{s}|2", ["C1", "C0"] if x == "C0" and first else [o]) for x in ([] if first else [o])
                  + later]
        got_p = [(r.records[p["launch_index"]]["read_id"], p["group"]["stands_on"]) for p in rep["pauses"]]
        ok = [(a, sorted(b)) for a, b in got_p] == [(a, sorted(b)) for a, b in want_p]
        if o == "C0":                                            # two reads, two values: both, until a third is made
            ok = ([(a, sorted(b)) for a, b in got_p]
                  == [(f"C0|{s}|2", ["C0", "C1"])] + [(f"{x}|{s}|2", ["C0"]) for x in later])
        c(f"equal ids: {o}'s read before a line differs alone: every later read on those ids pauses, and the "
          f"difference stands on {o}",
          ok and standing(r, s, 2, o) == [o] and rep["end_state"] == "COMPLETE" and n == len(got_p) + 1
          and all(p["kind"] == "equal-ids" and p["also_fired"] == [] for p in rep["pauses"]), got_p)
    r, rep, _n = _pause_loop(root, "two_two", backend=faulty((f"C1|{s}|1", 0.5), (f"Cs|{s}|1", 0.5)))
    c("equal ids: at read 1, two arms against two: the difference stands on all four",
      sorted(standing(r, s, 1, "C1")) == sorted(schema.ARMS) and len(rep["pauses"]) == 3,
      [p["group"]["stands_on"] for p in rep["pauses"]])
    # with a line in the history: a session and read where C0 and both zero branches share ids
    groups: dict = {}
    for x in r0.records:
        groups.setdefault((x["session"], x["read_index"], x["ids_sha"]), []).append(x["owner"])
    want = {("C0", "C1.zero", "C10.zero"): [("C0", ["C0"]), ("C1.zero", ["C1.zero"]), ("C10.zero", ["C10.zero"])],
            ("Cs", "C1.none"): [("Cs", ["Cs", "C1.none"]), ("C1.none", ["Cs", "C1.none"])],
            ("C1.zero", "C10.zero"): [("C10.zero", ["C1.zero", "C10.zero"])],
            ("C0", "C1.zero"): [("C1.zero", ["C0", "C1.zero"])]}
    for own, cases in want.items():
        g = next((k for k, v in groups.items() if tuple(v) == own), None)
        c(f"equal ids: the small stage has a read with a line that {' and '.join(own)} share", g is not None,
          sorted(set(map(tuple, groups.values()))))
        if g is None:
            continue
        for o, st in cases:
            r, rep, _n = _pause_loop(root, f"line_{own}_{o}".replace("'", "").replace(" ", ""),
                                     backend=faulty((f"{o}|{g[0]}|{g[1]}", 0.5)))
            c(f"equal ids: with a line, {o} differs on the ids of {' and '.join(own)}: it stands on "
              f"{' and '.join(st)}",
              standing(r, g[0], g[1], o) == st and rep["end_state"] == "COMPLETE", standing(r, g[0], g[1], o))
    g = next(k for k, v in groups.items() if tuple(v) == ("C0", "C1.zero", "C10.zero"))
    r, rep, _n = _pause_loop(root, "three_values", backend=faulty((f"C1.zero|{g[0]}|{g[1]}", 0.5),
                                                                  (f"C10.zero|{g[0]}|{g[1]}", 0.9)))
    c("equal ids: three reads, three values: the difference stands on all three",
      standing(r, g[0], g[1], "C0") == ["C0", "C1.zero", "C10.zero"]
      and [p["group"]["stands_on"] for p in rep["pauses"]] == [["C0", "C1.zero"], ["C0", "C1.zero", "C10.zero"]])
    c("equal ids: a pause names its group: session, read, ids, every read made on them by then",
      rep["pauses"][1]["group"] == {"session": g[0], "read_index": g[1], "ids_sha": g[2],
                                    "reads": [f"{o}|{g[0]}|{g[1]}" for o in ("C0", "C1.zero", "C10.zero")],
                                    "stands_on": ["C0", "C1.zero", "C10.zero"]})


def _no_value(c: _Chk, root: Path) -> None:
    """Text 1's paragraph through the runner: the seat's five rows, each on ids that its owners and no other
    share, in a small stage whose sessions have them all; then the comparison alone, for reads no run goes on to."""
    from . import runner, schema
    from . import testing as T
    sess, groups = [1, 2, 3], {}
    r0 = _stage(root, "nv_whole", sess, fid=())
    r0.run()
    for x in r0.records:
        groups.setdefault((x["session"], x["read_index"], x["ids_sha"]), []).append(x)
    at = {x["read_id"]: x["launch_index"] for x in r0.records}

    def counts(r, differing):
        """The report's two counts, by the reads: each but the first on its ids has an earlier one."""
        ids = {(x["session"], x["read_index"], x["ids_sha"]) for x in r.records}
        return {"with_an_earlier_read": len(r.records) - len(ids), "differing": differing}

    def ids_of(own):
        """The first ids that those owners and no other share: (session, read, ids_sha)."""
        return next(k for k, v in groups.items() if {x["owner"] for x in v} == set(own or schema.OWNERS))
    bad = []
    for own, lost in NO_VALUE:
        g, arm = ids_of(own), lost[0] in schema.ARMS
        be = T.HashDouble(at={at[f"{o}|{g[0]}|{g[1]}"]: "nan" for o in lost})
        name = "nv_" + "_".join([str(len(own or ())), *lost])
        if arm:                                                  # the runner goes no further in its session (XB7)
            r = _stage(root, name, sess, backend=be, fid=())
            rep = r.run()
        else:
            r, rep, _n = _pause_loop(root, name, sess, backend=be, fid=())
        made = r.ids.reads[g]
        told = [(r.records[p["launch_index"]]["read_id"], p["kind"], p["also_fired"], p["stands_on"], p["group"])
                for p in rep["pauses"]]
        ok = (told == [(f"{o}|{g[0]}|{g[1]}", "nonfinite", [], {"nonfinite": [o]}, None) for o in lost]
              and rep["end_state"] == ("PAUSE" if arm else "COMPLETE") and rep["equal_ids"]["differing"] == 0
              and [x["owner"] for x in made if not x["finite"]] == lost
              and len(made) == (schema.RUN_OWNERS.index(lost[0]) + 1 if arm else len(groups[g]))
              and all(x["equal_ids"] == {"earlier": [y["read_id"] for y in made[:k]], "differs": []}
                      for k, x in enumerate(made)) and r.ids.group(made[-1])["stands_on"] == [])
        bad += [] if ok else [(own, lost, told)]
    c(f"no value: the seat's five rows, {len(NO_VALUE)} cases through the runner: a read that is not finite pauses "
      "as nonfinite on its owner alone, no read differs from it, and the reads beside it stand", bad == [], bad[:2])
    g = ids_of(("C0", "C1.zero", "C10.zero"))
    tok = groups[g][0]["label_ids_S"][0]
    r, rep, _n = _pause_loop(root, "nv_beside", sess, fid=(), backend=T.HashDouble(at={
        at[f"C0|{g[0]}|{g[1]}"]: (tok, 0.5), at[f"C1.zero|{g[0]}|{g[1]}"]: "nan"}))
    c("no value: between two finite reads that differ: its own pause is nonfinite alone, and the difference that the "
      "later of the two makes stands on those two",
      [(p["kind"], p["also_fired"], p["stands_on"]) for p in rep["pauses"]]
      == [("nonfinite", [], {"nonfinite": ["C1.zero"]}), ("equal-ids", [], {"equal-ids": ["C0", "C10.zero"]})]
      and rep["pauses"][1]["group"]["reads"] == [f"{o}|{g[0]}|{g[1]}" for o in ("C0", "C1.zero", "C10.zero")]
      and rep["end_state"] == "COMPLETE" and r.by_id[f"C10.zero|{g[0]}|{g[1]}"]["equal_ids"]
      == {"earlier": [f"C0|{g[0]}|{g[1]}", f"C1.zero|{g[0]}|{g[1]}"], "differs": [f"C0|{g[0]}|{g[1]}"]},
      rep["pauses"])
    c("no value: the report counts each read that has an earlier one on its ids, finite or not, and the one that "
      "differs", rep["equal_ids"] == counts(r, 1) and len(r.records) == len(r0.records), rep["equal_ids"])
    more = range(13)                               # in session 12 C0 and both zero branches share the ids of read 9
    slots = [x for u in T.toy_units(more, schema.RUN_OWNERS) for x in schema.unit_slots(u)]
    r, rep, _n = _pause_loop(root, "nv_first", more, fid=(),
                             backend=T.HashDouble(at={slots.index("C0|12|9"): "nan"}))
    c("no value: and a finite read whose one earlier read there is not finite, though it is compared with none",
      rep["equal_ids"] == counts(r, 0) and rep["end_state"] == "COMPLETE"
      and not r.by_id["C0|12|9"]["finite"] and r.by_id["C1.zero|12|9"]["finite"]
      and r.by_id["C1.zero|12|9"]["equal_ids"] == {"earlier": ["C0|12|9"], "differs": []}
      and r.by_id["C10.zero|12|9"]["equal_ids"] == {"earlier": ["C0|12|9", "C1.zero|12|9"], "differs": []},
      rep["equal_ids"])
    rows = groups[ids_of(None)]
    bad = []
    for o in schema.RUN_OWNERS:
        ids, seen = runner.Ids(), []
        for x in rows:
            y = {**x, **dict.fromkeys(schema.NUMBER_FIELDS), "finite": False} if x["owner"] == o else x
            bad += [] if ids.block(y) == {"earlier": seen[:], "differs": []} else [(o, x["owner"], ids.block(y))]
            ids.add(y, x["itinerary"][schema.N_FORCED:])
            seen.append(x["read_id"])
        last = ids.group(rows[-1])
        bad += [] if (last["reads"], last["stands_on"]) == (seen, []) else [(o, last)]
    c("no value: whichever of the seven reads on one set of ids is not finite, the later ones name it among the "
      "earlier and do not differ from it", [x["owner"] for x in rows] == list(schema.RUN_OWNERS) and bad == [],
      bad[:2])


def _across_a_resume(c: _Chk, run, root: Path) -> None:
    """A difference that the numbers of another process bring: the comparison holds across a resume."""
    from . import testing as T
    r0, _rep, by = run
    tok = by["C1|0|1"]["label_ids_S"][0]
    k = next(x["launch_index"] for x in r0.records if x["owner"] == "C0" and x["session"] == 2)
    be = T.HashDouble()
    inner = be.prefill

    def prefill(ids):
        if be.prefills == k:
            raise _Crash()
        return inner(ids)
    be.prefill = prefill
    try:
        _stage(root, "two_processes", backend=be).run()
    except _Crash:
        pass
    r = _stage(root, "two_processes", backend=T.HashDouble(shift=(tok, 0.25)))
    rep = r.run()
    p = rep["pauses"][0]
    c("equal ids: a read after a resume is compared with the reads before it, and a start with other numbers pauses",
      rep["end_state"] == "PAUSE" and p["kind"] == "equal-ids" and p["launch_index"] == k and p["group"]["stands_on"]
      == ["C1", "C0"]
      and p["group"]["reads"] == ["C1|2|1", "C0|2|1"], rep["pauses"])
    printed = []
    at = {x["read_id"]: x["launch_index"] for x in r0.records}
    _stage(root, "printed_pause", backend=T.HashDouble(at={at["C0|2|1"]: (tok, 0.5)}), out=printed.append).run()
    c("equal ids: nothing of a pause is printed by the runner: its last line is the read's own",
      len(printed) == at["C0|2|1"] + 1 and all(re.fullmatch(r"\d+ [A-Za-z0-9.]+\|\d+ r[1-9] ms \d+", x)
                                               for x in printed))


def _pauses(c: _Chk, run, root: Path) -> None:
    """Each kind of pause, its owner, what a ruling lets go on and what it does not."""
    from . import runner, schema
    from . import testing as T
    from .records import RecordStop
    r0, _rep, by = run
    at = {x["read_id"]: x["launch_index"] for x in r0.records}
    tok = {s: by[f"C1|{s}|1"]["label_ids_S"][0] for s in range(4)}

    def one(name, **dbl):
        r = _stage(root, name, backend=T.HashDouble(**dbl))
        rep = r.run()
        return r, rep, rep["pauses"][-1] if rep["pauses"] else None
    # non-finite reads
    k = at["C0|1|4"]
    r, rep, p = one("nf_arm", at={k: "nan"})
    c("pauses: an arm's read that is not finite: a nonfinite pause that stands on the arm",
      (rep["end_state"], p["kind"], p["launch_index"], p["stands_on"], p["also_fired"])
      == ("PAUSE", "nonfinite", k, {"nonfinite": ["C0"]}, [])
      and len(r.records) == k + 1 and rep["standing"] == [0] and p["group"] is None and p["batch"] is None, p)
    c("pauses: the tile that a pause leaves open stays open, and no owner it cut short is complete",
      rep["binomial_state"] == {"trials": 27, "above": 0, "evaluations": 0, "fires": 0, "tile_reads": k + 1,
                                "tile_trials": 27}
      and {o: (v["obtained"], v["complete"]) for o, v in rep["per_owner"].items()}
      == {**{o: (0, False) for o in schema.OWNERS}, "C1": (36, True), "C0": (13, False)}, rep["binomial_state"])
    c.raises("pauses: past an arm's read with no pick, before its session's last, the runner does not go, ruled or "
             "not",
             _stage(root, "nf_arm", rulings={"0": SHA}, backend=T.HashDouble()).run, RecordStop,
             "no pick before the session's last read")
    k = at["Cs|3|9"]
    be = T.HashDouble(at={k: "nan"})
    _r, rep, p = one("nf_last", at={k: "nan"})
    r, rep2, n = _pause_loop(root, "nf_last_loop", backend=be)
    c("pauses: an arm's last read that is not finite leaves nothing open: a nonfinite pause, then the run goes on",
      p["kind"] == "nonfinite" and p["stands_on"]["nonfinite"] == ["Cs"] and rep2["end_state"] == "COMPLETE"
      and n >= 2
      and rep2["per_owner"]["Cs"]["complete"], (p, n))
    k = at["C1.zero|1|5"]
    be = T.HashDouble(at={k: "nan"})
    r, rep, n = _pause_loop(root, "nf_branch", backend=be)
    p = rep["pauses"][0]
    c("pauses: a branch's read that is not finite stands on the branch, and the branch goes on after its ruling",
      (p["kind"], p["stands_on"]["nonfinite"], rep["end_state"]) == ("nonfinite", ["C1.zero"], "COMPLETE")
      and r.by_id["C1.zero|1|5"]["pick"] is None and len(r.records) == 240, rep["pauses"])
    k = at["C1|0|3"]
    _r, rep, p = one("nf_fresh", fresh_nan=(k,))
    c("pauses: a re-computation that is not finite fires nonfinite and the identity bound, its own read finite",
      (p["kind"], p["also_fired"], p["stands_on"]) == ("nonfinite", ["identity-bound"],
                                                       {"nonfinite": ["C1"], "identity-bound": ["C1"]})
      and _r.records[k]["finite"] and p["absdiff"] is None, p)
    # a difference of the two paths: the token is in S's label alone, so the margin moves
    t_s = by["C1|0|3"]["label_ids_S"][1]
    _r, rep, p = one("ceiling", fresh_bias=(t_s, 3.0))
    c("pauses: a re-computation past C fires the ceiling and the identity bound on its arm",
      p["launch_index"] == 0 and (p["kind"], p["also_fired"]) == ("fidelity-ceiling", ["identity-bound"])
      and p["stands_on"] == {"fidelity-ceiling": ["C1"], "identity-bound": ["C1"]} and p["batch"] is None, p)
    d = _r.records[0]["fidelity"]["absdiff"]
    c("pauses: and its difference, past C, is the pause's own", p["absdiff"] == d > 0.3125
      and _r.records[0]["identity"] == {"bound": 0.3125, "within": False}, d)
    _r, rep, p = one("one_kind", at={at["C0|1|1"]: "nan"})
    c("pauses: a read that is not finite beside a finite one on its ids fires nonfinite alone",
      (p["kind"], p["also_fired"], p["stands_on"], p["group"]) == ("nonfinite", [], {"nonfinite": ["C0"]}, None), p)
    # a finite read that differs, its re-computation not finite: two kinds and a third, in the kinds' order
    li = at["C0|2|1"]
    _r, rep, p = one("three_kinds", at={li: (tok[2], 0.5)}, fresh_nan=(li,))
    c("pauses: a finite read that differs on its ids, its re-computation not finite, fires each kind in the kinds' "
      "order, and the difference stands on both owners",
      (p["launch_index"], p["kind"], p["also_fired"]) == (li, "nonfinite", ["equal-ids", "identity-bound"])
      and p["stands_on"] == {"nonfinite": ["C0"], "equal-ids": ["C1", "C0"], "identity-bound": ["C0"]}, p)
    # rulings
    r = _stage(root, "nf_branch_2", backend=(be := T.HashDouble(at={at["C1.zero|1|5"]: "nan"})))
    r.run()
    before = _bytes(root, "nf_branch_2")
    rep = _stage(root, "nf_branch_2", backend=be).run()
    c("rulings: a resume without a ruling for a standing pause makes no read and ends PAUSE again",
      rep["end_state"] == "PAUSE" and rep["standing"] == [0] and _bytes(root, "nf_branch_2") == before
      and rep["invocations"] == 2)
    c.raises("rulings: a ruling that names no pause is refused",
             _stage(root, "nf_branch_2", backend=be, rulings={"1": SHA}).run, RecordStop, "name no pause")
    for what, raw in (("by no number", {"a": SHA}), ("with no sha256", {"0": "x"}),
                      ("with a number for a sha256", {"0": 5})):
        c.raises(f"rulings: a ruling keyed or valued {what} is refused", lambda raw=raw: runner.check_rulings(raw),
                 RecordStop, "keyed by a pause id")
    r = _stage(root, "nf_branch_2", backend=be, rulings={"0": SHA})
    rep = r.run()
    c("rulings: the ruling's sha256 is written into its pause", rep["pauses"][0]["ruling_sha256"] == SHA
      and rep["standing"] == [])
    # a prior report that is not this stage's, or not the records'
    _stage(root, "prior", backend=T.HashDouble(at={at["C1.zero|1|5"]: "nan"})).run()
    path = root / "prior.json"
    good = json.loads(path.read_text())

    def with_report(change):
        rep = copy.deepcopy(good)
        change(rep)
        path.write_text(json.dumps(rep))
        return _stage(root, "prior", rulings={"0": SHA}).run
    c.raises("prior report: another schema is refused", with_report(lambda x: x.update(schema="s-report-v1")),
             RecordStop, "not this stage's")
    c.raises("prior report: another identity is refused", with_report(lambda x: x["identity"].update(pod_id="other")),
             RecordStop, "not this stage's")
    c.raises("prior report: a pause the records do not reproduce is refused",
             with_report(lambda x: x["pauses"][0].update(launch_index=3)), RecordStop, "does not reproduce")
    c.raises("prior report: a pause on another owner is refused",
             with_report(lambda x: x["pauses"][0].update(stands_on={"nonfinite": ["C1"]})), RecordStop,
             "does not reproduce")
    c.raises("prior report: a pause the records do not hold is refused",
             with_report(lambda x: x["pauses"].append(dict(x["pauses"][0], pause_id=1))), RecordStop,
             "does not reproduce")
    c.raises("prior report: pause ids out of order are refused",
             with_report(lambda x: x["pauses"][0].update(pause_id=4)), RecordStop, "not 0..n-1")
    path.unlink()
    rep = _stage(root, "prior").run()
    c("prior report: a fire that no report holds (an invocation that died before its report) is given its id and "
      "stands",
      rep["end_state"] == "PAUSE" and rep["standing"] == [0] and rep["pauses"][0]["launch_index"]
      == at["C1.zero|1|5"], rep["pauses"])
    # the rendering check
    plans, seg = T.toy_plans(range(4)), T.toy_segments(range(4))
    import dataclasses
    s, ri = next((s, ri) for s in range(4) for ri in range(2, 10) if by[f"C0|{s}|{ri}"]["itinerary"].count("S") == 4)
    torn = dataclasses.replace(seg, passage={k: (v[:-1] + (3,) if k == (s, "S", 3) else v) for k,
                                             v in seg.passage.items()})

    def staged(name, segs, **kw):
        r = _stage(root, name, backend=T.HashDouble(), **kw)
        r.inp.seg = segs
        return r
    rep = staged("rendering", torn).run()
    p = rep["pauses"][0]
    first = min(x["launch_index"] for x in r0.records if x["session"] == s and x["itinerary"].count("S") == 4)
    c("rendering: a turn that does not compose is a pause before the read it leads to, which is not launched",
      (p["kind"], p["launch_index"], p["stands_on"], rep["records"])
      == ("rendering", first, {"rendering": ["C1"]}, first), p)
    rep = staged("rendering", torn, rulings={"0": SHA}).run()
    c("rendering: a ruled rendering pause's read is attempted again, and pauses again while nothing changed",
      [x["launch_index"] for x in rep["pauses"]] == [first] * 2 and rep["standing"] == [1])
    rep = staged("rendering", seg, rulings={"0": SHA, "1": SHA}).run()
    c("rendering: with the turn whole again the run goes on to the same bytes",
      rep["end_state"] == "COMPLETE" and _bytes(root, "rendering") == _bytes(root, "whole"))
    cut = dataclasses.replace(seg, passage={k: (v[:-1] + (3,) if k == (1, "S", 0) else v) for k,
                                            v in seg.passage.items()})
    rep = staged("forced", cut).run()
    p = rep["pauses"][0]
    c("rendering: a forced phase that does not compose is a pause before its session's first read",
      (rep["end_state"], p["kind"], p["launch_index"], p["stands_on"], rep["records"])
      == ("PAUSE", "rendering", 9, {"rendering": ["C1"]}, 9), p)
    rep = staged("forced_cap", cut, cap=sum(x["duration_ms"] for x in r0.records[:9])).run()
    c("rendering: a spent cap comes before the next session's turns: the stage ends CAP, not on its rendering",
      (rep["end_state"], rep["records"], rep["pauses"]) == ("CAP", 9, []), rep["pauses"])
    import shutil

    def on_disk(name, segs=seg):
        """The whole stage's records under another name, with no report: its run is a replay alone."""
        shutil.copytree(root / "whole", root / name)
        return staged(name, segs)
    c.raises("replay: records whose turns no longer compose are a stop", on_disk("rp_torn", torn).run, RecordStop,
             "the turns before it do not compose")
    for what, fn in (("rebuild", lambda plan, line, sg, picks: []), ("roles_of", lambda plan, picks: [])):
        with mock.patch.object(runner, what, fn):
            c.raises(f"replay: a session that {what} does not give again is a stop", on_disk(f"rp_{what}").run,
                     RecordStop, "the session is not the plan's and the picks' of record")
    with mock.patch.object(schema, "ids_key", lambda picks, line: "one"):
        c.raises("replay: XB4 is held over the records on disk too", on_disk("rp_xb4").run, RecordStop, "XB4")
    real = runner.rebuild
    calls = [0]

    def off(plan, line, sg, picks):
        calls[0] += 1
        ids = real(plan, line, sg, picks)
        return ids[:-1] + [3] if calls[0] == 50 else ids
    with mock.patch.object(runner, "rebuild", off):
        rep = staged("rebuilt", seg).run()
    c("rendering: a history that the plain concatenation does not give is a pause before the read",
      rep["end_state"] == "PAUSE" and rep["pauses"][0]["kind"] == "rendering" and rep["records"] == 49
      == rep["pauses"][0]["launch_index"], rep["pauses"])
    with mock.patch.object(runner, "roles_of", lambda plan, picks: ["S"] * 4 + list(picks)):
        rep = staged("roles", seg).run()
    c("rendering: a history whose turns are not the plan's and the picks' is a pause before the read",
      rep["end_state"] == "PAUSE" and rep["pauses"][0]["kind"] == "rendering" and rep["records"] == 0)
    # the window
    with mock.patch.object(schema, "MAX_WINDOW", 60):
        ident = schema.example_identity("selftest", units=T.toy_units(range(4)))
        c.raises("window: a read past the window is a stop, not a pause", _stage(root, "window", identity=ident).run,
                 RecordStop, "past the read window")
    longest = max(x["seq_len"] for x in r0.records) + 2         # a label's last token is never fed
    for w, name in ((longest, "window_at"), (longest - 1, "window_past")):
        with mock.patch.object(schema, "MAX_WINDOW", w):
            r = _stage(root, name, identity=schema.example_identity("selftest", units=T.toy_units(range(4))))
            if w == longest:
                c("window: the longest read and its label fill the window and pass", r.run()["end_state"]
                  == "COMPLETE")
            else:
                c.raises("window: one token less and it is past it", r.run, RecordStop, "past the read window")
    # XB4
    same = dataclasses.replace(seg, lined={f: seg.lined["C1"] for f in schema.LINES})
    c.raises("XB4: two line forms that give the same ids are a stop", staged("xb4_same", same).run, RecordStop, "XB4")
    ids = runner.Ids()
    ids.keys[(0, 2)] = {schema.ids_key(["S"], "C1"): "a" * 16}
    c.raises("XB4: the same picks and form on other ids are a stop", lambda: ids.check(0, 2, ["S"], "C1", "b" * 16),
             RecordStop, "XB4")
    c.ok("XB4: the same picks and form on the same ids pass", lambda: ids.check(0, 2, ["S"], "C1", "a" * 16))
    c.ok("XB4: another form on other ids passes", lambda: ids.check(0, 2, ["S"], "C0", "b" * 16))
    c.raises("XB4: no line and a line form are two forms after a pick of S",
             lambda: ids.check(0, 2, ["S"], None, "a" * 16), RecordStop, "XB4")


def _caps(c: _Chk, run, root: Path) -> None:
    from . import records, runner, schema
    from . import testing as T
    from .records import RecordStop
    r0, _rep, _by = run
    ms = [x["duration_ms"] for x in r0.records]
    cum = list(itertools.accumulate(ms))
    ok = True
    for cap, name in ((1, "cap_1"), (cum[99], "cap_a"), (cum[99] + 1, "cap_b"), (cum[35], "cap_unit"),
                      (cum[-1] + 1, "cap_over"), (cum[-1], "cap_even")):
        r = _stage(root, name, cap=cap)
        rep = r.run()
        want = next((i + 1 for i, t in enumerate(cum) if t >= cap), 240)
        ok &= rep["records"] == want and rep["end_state"] == ("CAP" if want < 240 else "COMPLETE") \
            and rep["cap"]["hit"] == (cum[want - 1] >= cap) \
            and rep["cap"]["used_ms"] == cum[want - 1] and len(r.inp.store.load().closed_units) == sum(
                want >= k for k in itertools.accumulate(len(schema.reads_of(u["owner"])) for u in r.inp.units))
    c("cap: no read is launched once the summed milliseconds are at the cap, and every read before that is", ok)
    c("cap: a cap reached by the last read leaves the stage COMPLETE", rep["end_state"] == "COMPLETE"
      and rep["cap"]["hit"])
    c.raises("cap: a CAP is final under its lock", _stage(root, "cap_a", cap=cum[99]).run, RecordStop, "ends in CAP")
    c.raises("cap: another cap is another identity, and no stage is spliced", _stage(root, "cap_a", cap=cum[120]).run,
             RecordStop, "another identity")
    # stand-ins at a stage of record, one identity, units
    units = schema.run_order()
    ident = schema.example_identity("campaign")
    ident.update(package_sha256=SHA, closure_sha256=SHA, lock_sha256=SHA, backend_identifier="0" * 16, pod_id="pod")

    def campaign(**ch):
        i = {**ident, **ch}
        st = records.Store(root / "camp", i, units)
        return lambda start=SHA: runner.Runner(runner.StageInputs(identity=i, backend=T.HashDouble(), plans={},
                                                                  seg=None, store=st, units=units,
                                                                  start_sha256=start))
    c.raises("stand-ins: a stage of record refuses the package's stand-in weights", campaign(cap_ms=5), RecordStop,
             "stand-ins")
    c.raises("stand-ins: a stage of record refuses the package's stand-in cap", campaign(weights_sha256=SHA),
             RecordStop, "stand-ins")
    c.ok("stand-ins: with neither it is built", campaign(cap_ms=5, weights_sha256=SHA))
    c.raises("start: a stage of record is not built without the record of its start",
             lambda: campaign(cap_ms=5, weights_sha256=SHA)(None), RecordStop, "fixed reads passed")
    st = _stage(root, "no_start")
    c.raises("start: a self-test's stage names no start",
             lambda: runner.Runner(runner.StageInputs(**{**st.inp.__dict__, "start_sha256": SHA})),
             RecordStop, "and no other")
    r = _stage(root, "ids_a")
    other = dict(r.inp.identity, pod_id="other")
    c.raises("identity: a runner whose identity is not its store's is refused",
             lambda: runner.Runner(runner.StageInputs(**{**r.inp.__dict__, "identity": other})), RecordStop,
             "not the store's")
    r.inp.units = r.inp.units[:-1]
    c.raises("identity: a runner whose units are not its store's is refused", r.run, AssertionError,
             "not the store's")
    bad = T.toy_plans(range(4))
    bad[2] = dict(bad[3])
    r = _stage(root, "plan_moved")
    r.inp.plans = bad
    c.raises("plans: a plan that is not its session's is a stop", r.run, RecordStop, "not its session's")


def _monitors(c: _Chk, root: Path) -> None:
    """The binomial's tile and the stage's tail, through the runner on a stage with two tiles and through the
    monitor."""
    import dataclasses

    from . import fidelity, runner, schema
    from . import testing as T
    sessions = range(20)
    plans, seg = T.toy_plans(sessions), T.toy_segments(sessions)
    fid = tuple(range(18))

    def biased(units_from, units_to, ident_units):
        """A backend whose fresh path moves S's second token by 0.31 nat, above TAU on most reads and never past C."""
        be = T.HashDouble()
        inner = be.full

        def full(ids, label_ids):
            lg = inner(ids, label_ids).copy()
            li = be.prefills - 1
            if units_from <= li < units_to and tuple(label_ids) == seg.label[plans[ident_units[li]]["S"]]:
                lg[1, label_ids[1]] += np.float32(0.31)
            return lg
        be.full = full
        return be
    order = [s for u in T.toy_units(sessions) for s in [u["session"]] * len(schema.reads_of(u["owner"]))]
    r = _stage(root, "tiles", sessions, backend=biased(0, 400, order), fid=fid)
    rep = r.run()
    p = rep["pauses"][0]
    tr = [x for x in r.records if x["fidelity"]]
    up = sum(fidelity.trial_above(x["finite"], x["fidelity"]) for x in tr)
    c("monitors: the binomial is evaluated at the 160th trial and fires there, naming the tile and its arms",
      rep["end_state"] == "PAUSE" and p["kind"] == "fidelity-binomial" and len(tr) == 160 and p["launch_index"]
      == tr[-1]["launch_index"]
      and p["batch"] == {"first_launch_index": 0, "last_launch_index": tr[-1]["launch_index"], "k": up, "n": 160,
                         "arms": ["C1"]}
      and p["stands_on"] == {"fidelity-binomial": ["C1"]} and up >= 49 and not p["tail"], p)
    r, rep, _n = _pause_loop(root, "tiles_loop", sessions, backend=biased(0, 400, order), fid=fid)
    c("monitors: the next tile spans two arms and stands on both; 648 trials are four tiles and a tail",
      [q["batch"]["arms"] for q in rep["pauses"]] == [["C1"], ["C1", "C0"]] and rep["binomial_state"]["trials"] == 648
      and rep["binomial_state"]["evaluations"] == 5 and rep["binomial_state"]["fires"] == 2 and rep["end_state"]
      == "COMPLETE",
      [(q["batch"], q["launch_index"]) for q in rep["pauses"]])
    li = [x["launch_index"] for x in r.records if x["fidelity"]]
    c("monitors: each tile's pause names its own first and last trial and stands on its own arms",
      [(q["batch"]["first_launch_index"], q["batch"]["last_launch_index"], q["stands_on"]["fidelity-binomial"])
       for q in rep["pauses"]] == [(li[0], li[159], ["C1"]), (li[160], li[319], ["C1", "C0"])],
      [q["batch"] for q in rep["pauses"]])
    # the tail: 72 trials of the small stage, above TAU at the last arm's alone or everywhere
    small = [s for u in T.toy_units(range(4)) for s in [u["session"]] * len(schema.reads_of(u["owner"]))]
    seg = T.toy_segments(range(4))
    be = biased(0, 240, small)
    r = _stage(root, "tail", backend=be)
    rep = r.run()
    p = rep["pauses"][0]
    c("monitors: the stage's tail is evaluated once, when no read remains, and its pause stands on the tail's arms",
      rep["end_state"] == "PAUSE" and p["tail"] and p["launch_index"] == 240 and p["batch"]["n"] == 72
      and p["stands_on"] == {"fidelity-binomial": list(schema.ARMS)}
      and rep["records"] == 240 and rep["binomial_state"]["evaluations"] == 1
      and rep["counters"] == {**{k: 0 for k in schema.PAUSE_KINDS}, "fidelity-binomial": 1}, (p, rep["counters"]))
    recs = r.records
    rep = _stage(root, "tail", backend=be, rulings={"0": SHA}).run()
    c("monitors: with the tail's pause ruled the stage ends COMPLETE, no read made", rep["end_state"] == "COMPLETE"
      and len(rep["pauses"]) == 1 and be.prefills == 240)
    be = biased(0, 240, small)
    r = _stage(root, "tail_cap", backend=be, cap=100)
    rep = r.run()
    c("monitors: a cap's tail is evaluated too, and its pause comes before the CAP",
      rep["end_state"] == "PAUSE" and rep["pauses"][0]["tail"] and rep["pauses"][0]["launch_index"]
      == rep["records"] < 240, rep["pauses"])
    rep = _stage(root, "tail_cap", backend=be, cap=100, rulings={"0": SHA}).run()
    c("monitors: ruled, the stage ends CAP", rep["end_state"] == "CAP")
    # the cap spent by the very read whose turn does not compose, two sampled sessions of C1 behind it
    x = next(x for x in recs if (x["owner"], x["session"], x["read_index"]) == ("C1", 3, 2))
    li, role = x["launch_index"], x["itinerary"][-1]
    torn = (3, role, x["itinerary"].count(role) - 1)
    cut = dataclasses.replace(seg, passage={k: (v[:-1] + (3,) if k == torn else v) for k, v in seg.passage.items()})
    be = biased(0, 240, small)

    def capped(rulings):
        r = _stage(root, "tail_cut", backend=be, cap=sum(y["duration_ms"] for y in recs[:li]), rulings=rulings)
        r.inp.seg = cut
        return r.run()["pauses"]
    first, both = capped({}), capped({"0": SHA})
    c("monitors: a rendering pause on the read that spends the cap comes before the CAP, and its ruling is none of "
      "the tail's",
      [[(p["kind"], p["tail"], p["launch_index"]) for p in ps] for ps in (first, both)]
      == [[("rendering", False, li)], [("rendering", False, li), ("fidelity-binomial", True, li)]], (first, both))
    # the monitor alone: a trial that is not finite counts and is above nothing
    rule = fidelity.rule_of(schema.FIDELITY_RULE)

    def rec(li, s, above, finite=True, fid_finite=True, owner="C1"):
        return {"launch_index": li, "session": s, "finite": finite, "owner": owner,
                "equal_ids": {"earlier": [], "differs": []}, "identity": {},
                "fidelity": {"finite": fid_finite, "absdiff": (0.25 if above else 0.0) if finite and fid_finite
                             else None, "scale": 1.0}}
    m = runner.Monitors(rule)
    for i in range(9):
        m.observe(rec(i, 0, True, fid_finite=i % 2 == 0))
    c("monitors: a trial that is not finite counts in the tile and is above nothing",
      (m.tile_trials, m.above, m.counters["nonfinite"]) == (9, 5, 4))
    m = runner.Monitors(rule)
    fired = [m.observe(rec(i, i // 9, i < 48))[1] for i in range(160)]
    m2 = runner.Monitors(rule)
    fired2 = [m2.observe(rec(i, i // 9, i < 49))[1] for i in range(160)]
    k = rule.threshold({fidelity.cluster_key({"session": s}): min(9, 160 - 9 * s) for s in range(18)})
    c("monitors: a tile fires at its critical value and not one below it",
      k == 49 and not any(fired) and [i for i, b in enumerate(fired2) if b] == [159] and fired2[159]["k"] == 49,
      (k, [b for b in fired2 if b]))
    c("monitors: a closed tile leaves nothing open", m2.state()
      == {"trials": 160, "above": 49, "evaluations": 1, "fires": 1, "tile_reads": 0, "tile_trials": 0})
    m = runner.Monitors(rule)
    kinds = [m.observe({**rec(0, 0, False), "fidelity": {"finite": True, "absdiff": a, "scale": 1.0}})[0]
             for a in (40 / 128, 40.49 / 128, 40.51 / 128)]
    c("monitors: the ceiling and the identity bound are strict on the level", kinds
      == [[], [], ["fidelity-ceiling", "identity-bound"]], kinds)


# --- the store ------------------------------------------------------------------------------------------------------
def _store(c: _Chk, run, root: Path) -> None:
    import shutil
    from . import guard, records, schema
    from . import testing as T
    from .records import RecordStop
    r0, _rep, by = run
    units = T.toy_units(range(4))
    ident = r0.ident

    def store(path, i=ident, u=units):
        return records.Store(path, i, u)
    c.raises("store: a root inside the repository and outside data/x is refused",
             lambda: store(guard.REPO / "results" / "x"), guard.GuardStop, "only under data/x/")
    for d in ("pool", "ids"):
        c.raises(f"store: a root in data/x/{d} is refused", lambda d=d: store(guard.X_ROOT / d / "st"),
                 guard.GuardStop, "inputs of record")
    c("store: a self-test's root under the campaign's store or the report class is refused",
      _at_campaign_roots(lambda p: store(p / "st")))
    c.raises("store: the box's weights are no root", lambda: store(Path("/workspace/models/x")), guard.GuardStop,
             "writes nothing under")
    c.raises("store: units whose indices do not run from 0 are refused", lambda: store(root / "s0", u=units[1:]),
             AssertionError, "indexed 0..n-1")
    c.raises("store: units that are not the identity's are refused", lambda: store(root / "s0", u=units[:-1]),
             AssertionError, "not the identity's run order")
    c.raises("store: an identity that breaks a law is refused", lambda: store(root / "s0", dict(ident, cap_ms="5")),
             schema.SchemaError, "cap_ms")
    full = schema.run_order()
    c("store: with no units named a stage's are the run order's, its 19,200 reads",
      len(store(root / "s0", schema.example_identity("selftest", units=full), None).slots) == 19_200)
    base = root / "whole"

    def copied(name, change=None):
        d = root / name
        shutil.copytree(base, d)
        if change:
            change(d)
        return store(d)

    def lines(p):
        return p.read_bytes().splitlines(keepends=True)

    def drop(fname, n):
        def ch(d):
            (d / fname).write_bytes(b"".join(lines(d / fname)[:n]))
        return ch

    def cut(*names):
        def ch(d):
            for fname in names:
                (d / fname).write_bytes((d / fname).read_bytes()[:-5])
        return ch
    lo = copied("st_ok").load()
    c("store: a complete stage loads whole: its records in launch order, its close lines, one invocation",
      [x["read_id"] for x in lo.records] == [rid for _u, rid in records.planned_slots(units)]
      and len(lo.closed_units) == 28
      and len(lo.invocations) == 1 and lo.set_aside == [] and all(records.line_sha256(records.line_bytes(x))
                                                                  == lo.hashes[x["read_id"]] for x in lo.records))
    c("store: an absent root loads empty", store(root / "nothing").load() == records.Loaded())
    other = dict(ident, pod_id="other")
    c.raises("store: a root written under another identity is refused at its opening",
             lambda: store(base, other).ensure(), RecordStop, "another identity")
    c.raises("store: and at the replay", lambda: store(base, other).load(), RecordStop, "another identity")
    st = copied("st_two", cut("C1.jsonl", "units.jsonl"))
    before = _bytes(root, "st_two")
    c.raises("store: two torn files are a stop", st.load, RecordStop, "2 files end torn")
    c("store: and nothing is truncated", _bytes(root, "st_two") == before
      and not list((root / "st_two").glob("*.abandoned")))

    def garble(d):
        ls = lines(d / "C0.jsonl")
        ls[4] = ls[4][:20] + b"\n"
        (d / "C0.jsonl").write_bytes(b"".join(ls))
    c.raises("store: an unparsable line before a file's end is a stop", copied("st_garbled", garble).load, RecordStop,
             "an unparsable line before")

    c.raises("store: an empty line is no torn tail, a file's first line too",
             copied("st_blank", lambda d: (d / "units.jsonl").write_bytes(b"\n")).load, RecordStop,
             "an unparsable line before")

    def constant(d):
        ls = lines(d / "C10.zero.jsonl")
        x = json.loads(ls[-1])
        x["margin"] = float("nan")
        ls[-1] = (json.dumps(x, sort_keys=True, separators=(",", ":")) + "\n").encode()
        (d / "C10.zero.jsonl").write_bytes(b"".join(ls))
    c.raises("store: a NaN in a record is no JSON of record", lambda: copied("st_nan", constant).load(repair=False),
             RecordStop, "an unparsable line before")
    c.raises("store: a torn tail without repair is a stop", lambda: copied("st_torn",
        cut("units.jsonl")).load(repair=False), RecordStop, "a torn tail")

    def last_two(change):
        """The last unit left open, its last two records changed."""
        def ch(d):
            drop("units.jsonl", 27)(d)
            ls = [json.loads(x) for x in lines(d / "C10.zero.jsonl")]
            change(ls[-2], ls[-1])
            (d / "C10.zero.jsonl").write_bytes(b"".join(records.line_bytes(x) for x in ls))
        return ch

    def swapped(a, b):
        a["launch_index"], b["launch_index"] = b["launch_index"], a["launch_index"]
    c.raises("store: an open unit's record that breaks a law is a stop",
             copied("st_law", last_two(lambda a, b: b.update(margin=b["margin"] + 1))).load, schema.SchemaError,
             "margin")
    c.raises("store: a gap in the launch indices is a stop, every read in its place",
             copied("st_gap1", last_two(lambda a, b: b.update(launch_index=240))).load, RecordStop,
             "not the run order's first reads (at launch index 239)")
    c.raises("store: two reads out of their order are a stop, every launch index in its place",
             copied("st_swap", last_two(swapped)).load, RecordStop,
             "not the run order's first reads (at launch index 238)")

    def misfiled(d):
        ls = lines(d / "C0.jsonl")
        (d / "C0.jsonl").write_bytes(b"".join(ls[:-1]))
        with open(d / "Cs.jsonl", "ab") as f:
            f.write(ls[-1])
    c.raises("store: a record in another owner's file is a stop", copied("st_misfiled", misfiled).load, RecordStop,
             "in Cs's file")
    c.raises("store: a record missing in the middle is a stop", copied("st_gap", drop("C0.jsonl", 30)).load,
             RecordStop, "not the run order's first reads")

    def again(d):
        with open(d / "C10.zero.jsonl", "ab") as f:
            f.write(lines(d / "C10.zero.jsonl")[-1])
    c.raises("store: more records than slots are a stop", copied("st_more", again).load, RecordStop, "more records")

    def one_unit(change):
        def ch(d):
            ls = [json.loads(x) for x in lines(d / "units.jsonl")]
            change(ls)
            (d / "units.jsonl").write_bytes(b"".join(records.line_bytes(x) for x in ls))
        return ch
    c.raises("store: close lines that are not the run order's prefix are a stop",
             copied("st_u1", one_unit(lambda ls: ls.pop(0))).load, RecordStop, "not the run order's prefix")
    c.raises("store: a close line with another line's sha256 is a stop",
             copied("st_u2", one_unit(lambda ls: ls[3]["record_sha256"].__setitem__(0, SHA))).load, RecordStop,
             "not the close line's")

    c.raises("store: a close line of another schema is a stop",
             copied("st_u4", one_unit(lambda ls: ls[3].update(schema="s-unit-v1"))).load, schema.SchemaError,
             "not a unit line")

    def unclosed(d):
        drop("C10.zero.jsonl", 30)(d)
    c.raises("store: a close line for a unit whose records are not all there is a stop",
             copied("st_u3", unclosed).load, RecordStop, "not the unit's records on disk")

    def inv(*firsts):
        def ch(d):
            (d / "invocations.jsonl").write_bytes(b"".join(records.line_bytes(
                {"schema": schema.INVOCATION_SCHEMA, "invocation": i, "first_launch_index": f, "resumed": i > 0,
                 "start_sha256": None})
                                                                   for i, f in enumerate(firsts)))
        return ch
    c.ok("store: invocation lines 0, 7, 7, 200 pass", copied("st_i0", inv(0, 7, 7, 200)).load)
    c.raises("store: a first invocation that does not start at 0 is a stop", copied("st_i1", inv(1)).load, RecordStop,
             "is not 0")
    c.raises("store: a first launch index before its predecessor's is a stop", copied("st_i2", inv(0, 9, 8)).load,
             RecordStop, "before its predecessor's")
    c.raises("store: a first launch index past the records is a stop", copied("st_i3", inv(0, 241)).load, RecordStop,
             "past the records")
    c.raises("store: records with no invocation line are a stop", copied("st_i4", inv()).load, RecordStop,
             "no invocation line")
    st = copied("st_i5", inv(0, 9))
    c("store: an invocation's line is the next in order", st.begin_invocation(240) == 3
      and json.loads(lines(st.invocations_path)[-1])
      == {"schema": schema.INVOCATION_SCHEMA, "invocation": 2, "first_launch_index": 240, "resumed": True,
          "start_sha256": None})
    c.raises("store: an invocation that would begin before the last one's first read is a stop",
             lambda: st.begin_invocation(239), RecordStop, "before its predecessor's")
    c.raises("store: a self-test's invocation names no start, and its line is not written",
             lambda: st.begin_invocation(240, SHA), schema.SchemaError, "the start's record")
    c("store: and the file holds the three lines", len(lines(st.invocations_path)) == 3)

    def odd(d):
        inv(0, 9)(d)
        b = (d / "invocations.jsonl").read_bytes()
        (d / "invocations.jsonl").write_bytes(b.replace(schema.INVOCATION_SCHEMA.encode(), b"s-invocation-v1", 1))
    st = copied("st_i7", odd)
    c.raises("store: an invocation line of another schema is a stop at the replay", st.load, schema.SchemaError,
             "not an invocation line")
    c.raises("store: and where an invocation would begin", lambda: st.begin_invocation(240), schema.SchemaError,
             "not an invocation line")
    st = copied("st_i6", cut("invocations.jsonl"))
    c.raises("store: no invocation begins on a torn invocations file", lambda: st.begin_invocation(240), RecordStop,
             "ends torn")
    few = T.toy_units(range(4), ("C1", "C0"))
    i2 = schema.example_identity("selftest", fid_sample=(0, 2), units=few)
    d = root / "st_few"
    d.mkdir()
    shutil.copy(base / "Cs.jsonl", d / "Cs.jsonl")
    c.raises("store: records of an owner that the stage does not run are a stop", store(d, i2, few).load, RecordStop,
             "does not run")
    # each write is on the disk before the next: the size at each fsync, and the folder's own on a new file
    from ..m import resume as m_resume
    sizes, dirs, real = [], [], os.fsync

    def fsync(fd):
        sizes.append(os.fstat(fd).st_size)
        real(fd)
    st = store(root / "st_sync")
    st.ensure()
    n = [len(records.line_bytes(x)) for x in r0.records[:2]]
    with mock.patch.object(os, "fsync", fsync), mock.patch.object(m_resume, "_fsync_dir", dirs.append):
        st.append(r0.records[0], 0)
        first = (list(sizes), list(dirs))
        st.append(r0.records[1], 1)
    c("store: an append is flushed and synced whole, and a new file's folder once",
      first == ([n[0]], [st.root]) and (sizes, dirs) == ([n[0], n[0] + n[1]], [st.root]), (sizes, n))
    st = copied("st_sync2", cut("units.jsonl"))
    data = st.units_path.read_bytes()
    keep = data.rfind(b"\n") + 1
    sizes.clear()
    with mock.patch.object(os, "fsync", fsync):
        lo = st.load()
    c("store: a torn tail is synced aside before the file is cut back, and the cut is synced",
      sizes == [len(data) - keep, keep] and lo.set_aside == [["units.jsonl", len(data) - keep]], sizes)
    st = store(root / "st_append")
    st.ensure()
    x = r0.records[0]
    c("store: an append returns its line's sha256", st.append(x, 0) == records.line_sha256(records.line_bytes(x)))
    c.raises("store: an append at another launch index is refused", lambda: st.append(r0.records[1], 2),
             AssertionError, "not the planned slot")
    c.raises("store: a record whose own launch index is not the slot's is refused",
             lambda: st.append({**r0.records[1], "launch_index": 5}, 1), AssertionError, "not the planned slot")
    c.raises("store: a read that is not the slot's is refused",
             lambda: st.append({**r0.records[2], "launch_index": 1}, 1), AssertionError, "not the planned slot")
    c.raises("store: an append past the last slot is refused",
             lambda: st.append({**r0.records[2], "launch_index": 240}, 240), AssertionError, "not the planned slot")
    c.raises("store: a record that breaks a law is not written",
             lambda: st.append({**r0.records[1], "pick": None}, 1), schema.SchemaError, "null number or pick")
    c("store: and the file holds the one line", len(lines(st.records_path("C1"))) == 1)
    c.raises("store: a close line short of its unit's reads is refused",
             lambda: st.close_unit(units[0], ["C1|0|1"], [SHA]), schema.SchemaError, "slots")

    # the replay's own laws: a store whose files agree with each other and not with the plans or with the reads before
    def rewritten(name, rid, change):
        """A copy of the whole stage with one record changed, its close line and hashes made to agree, no report."""
        def ch(d):
            o = rid.split("|")[0]
            ls = [json.loads(x) for x in lines(d / f"{o}.jsonl")]
            for y in ls:
                if y["read_id"] == rid:
                    change(y)
            bs = [records.line_bytes(y) for y in ls]
            (d / f"{o}.jsonl").write_bytes(b"".join(bs))
            sha = {y["read_id"]: records.line_sha256(b) for y, b in zip(ls, bs)}
            us = [json.loads(x) for x in lines(d / "units.jsonl")]
            for u in us:
                u["record_sha256"] = [sha.get(r, h) for r, h in zip(u["records"], u["record_sha256"])]
            (d / "units.jsonl").write_bytes(b"".join(records.line_bytes(u) for u in us))
        copied(name, ch)
        return _stage(root, name).run
    c.raises("replay: a record whose ids are not its plan's and picks' is a stop",
             rewritten("rp_ids", "C0|1|3", lambda y: y.update(ids_sha="0" * 16)), RecordStop,
             "the rebuilt read is not the record's: ['ids_sha']")
    seen = next(x["read_id"] for x in r0.records if x["owner"] == "C0" and x["equal_ids"]["earlier"])
    c.raises("replay: a record that leaves out an earlier read on its ids is a stop",
             rewritten("rp_eq", seen, lambda y: y["equal_ids"].update(earlier=[])), RecordStop, "equal_ids block")

    def moved(y):
        y["margin"] = -y["margin"] if y["margin"] else 1.0
        y["logprob_S"], y["logprob_U"] = y["logprob_U"], y["logprob_S"]
        y["logprob_S_tokens"], y["logprob_U_tokens"] = y["logprob_U_tokens"], y["logprob_S_tokens"]
        y["pick"] = "U" if y["pick"] == "S" else "S"
    alone = next(x["read_id"] for x in r0.records if x["owner"] == "C10" and x["n_lines"] and x["read_index"] < 9
                 and x["fidelity"] is None)
    c.raises("replay: a pick of record that is not the history's of the next read is a stop",
             rewritten("rp_pick", alone, moved), RecordStop, "the rebuilt read is not the record's")
    c.raises("replay: a length that is not the ids' is a stop",
             rewritten("rp_len", "C1|1|2", lambda y: y.update(seq_len=y["seq_len"] + 1,
                                                              read_position=y["read_position"] + 1)), RecordStop,
                                                              "'seq_len', 'read_position'")
    c.raises("replay: a presentation that is not the plan's is a stop",
             rewritten("rp_pres", "Cs|1|2", lambda y: y.update(present=y["present"][::-1],
                                                               present_first_is_S=not y["present_first_is_S"],
                                                               pick=y["pick"])), RecordStop,
                                                               "the rebuilt read is not the record's")
    (root / "whole.json").rename(root / "whole_aside.json")
    rep = _stage(root, "whole").run()
    c("replay: a complete stage whose report was lost is replayed to the same report, no read made",
      {k: v for k, v in rep.items() if k != "invocations"} == {k: v for k, v in _rep.items() if k != "invocations"},
      rep["end_state"])


# --- the fixed reads ------------------------------------------------------------------------------------------------
def _fixed(c: _Chk, root: Path) -> None:
    from . import fixed, guard, render, schema
    from . import testing as T
    from .session import SessionError, with_lines
    base = guard.REPO / "data" / "s" / "ckpt" / "campaign"
    paths = {"C": base / "C__none.jsonl", "Cs": base / "Cs__none.jsonl"}
    rec = fixed.s_records(paths)
    plans, seg = fixed.s_inputs()
    got = fixed.regression(rec, plans, seg)
    c("regression: x's composer gives the ids of s's 2,880 reads of C and Cs from s's plans and picks",
      got["reads"] == {"C": 1440, "Cs": 1440} and got["differ"] == [], got["reads"])
    c("regression: C's picks with no line give Cs's ids at the 1,053 operant reads where the picks are the same, and "
      "at none of the 227 where they are not",
      got["no_line_branch"] == {"same_picks": 1053, "same_picks_same_ids": 1053, "other_picks": 227,
                                "other_picks_same_ids": 0}, got["no_line_branch"])
    wrong = {k: dict(v) for k, v in rec.items()}
    wrong[("Cs", 7, 4)]["ids_sha"] = "0" * 16
    got = fixed.regression(wrong, plans, seg)
    c("regression: a read whose ids are not s's is counted with the others and named", got["reads"]
      == {"C": 1440, "Cs": 1440} and got["differ"] == [rec[("Cs", 7, 4)]["read_id"]], got["differ"])
    c("fixed: the sixteen sessions are s's sampled ones", fixed.sampled_sessions()
      == [5, 8, 14, 26, 48, 52, 77, 82, 106, 125, 127, 131, 136, 142, 158, 159]
      == sorted({s for (a, s, _r), x in rec.items() if x["fidelity"] is not None}))
    reads, want, seg = fixed.inputs_of_record(paths)
    c("fixed: s's record gives the digest of record, 415 lines and 129 reads with none",
      (fixed.digest(want), fixed.N_COMPARED, fixed.N_NEW)
      == ("c510a6ae466ac5f306112d0c591937eda8ece1a36fa722e74a066e58138d38b2", 415, 129))
    with mock.patch.object(fixed, "EXPECTED_DIGEST", "0" * 64):
        c.raises("fixed: lines that are not at the digest of record are a stop before any forward",
                 lambda: fixed.inputs_of_record(paths), fixed.FixedStop, "digest of record")
    n = Counter((x["read"].split("|")[0], x["of"] is not None) for x in reads)
    c("fixed: 288 reads of C and Cs and 256 branch reads; 127 of these repeat a read of s's, 129 are new (v0.2 §3)",
      n == {("C", True): 144, ("Cs", True): 144, ("C.zero", True): 38, ("C.zero", False): 90, ("C.none", True): 89,
            ("C.none", False): 39}, n)
    c("fixed: 415 reads have numbers of record to give again", sum(w is not None for w in want) == 415)
    at = [(x, *x["read"].split("|")) for x in reads]
    c("fixed: a read of C or of Cs is held to its own record, not to the other arm's on the same ids",
      all(x["of"] == (a, int(s), int(ri)) for x, a, s, ri in at if a in ("C", "Cs")))
    firsts = [(x["first_is_S"], plans[int(s)]["present"].index(plans[int(s)]["S"]) == 0) for x, _a, s, _ri in at]
    c("fixed: which label is shown first is the plan's, both orders among the sixteen",
      all(a == b for a, b in firsts) and {a for a, _b in firsts} == {True, False})
    c("fixed: the fresh pair is made on the 288 alone", sum(x["fresh"] for x in reads) == 288
      and all(x["fresh"] == (x["read"].split("|")[0] in ("C", "Cs")) for x in reads))
    row = json.loads(want[0])
    c("fixed: a row holds the ten fields, the fresh pair's numbers and the read's ids",
      sorted(row["numbers"]) == sorted(schema.EQUAL_FIELDS) and sorted(row["fresh"]) == sorted(fixed.FRESH_KEYS)
      and row["ids_sha"] == reads[0]["ids_sha"]
      and row["numbers"]["margin"] == rec[("C", 5, 1)]["margin"] and row["fresh"]["fresh_margin"]
      == rec[("C", 5, 1)]["fidelity"]["fresh_margin"])
    c("fixed: the digest is the sha256 of the 415 rows, each ended by a newline",
      fixed.digest(want) == hashlib.sha256("".join(w + "\n" for w in want if w).encode()).hexdigest()
      and len(fixed.digest(want)) == 64)
    # refusals
    d = root / "s_rec"
    d.mkdir()
    for a, p in paths.items():
        (d / p.name).write_bytes(p.read_bytes())
    mine = {a: d / p.name for a, p in paths.items()}

    def changed(arm, change):
        ls = [json.loads(x) for x in paths[arm].read_text().splitlines()]
        change(ls)
        b = "".join(json.dumps(x) + "\n" for x in ls).encode()
        mine[arm].write_bytes(b)
        return {**fixed.S_RECORDS_SHA256, arm: hashlib.sha256(b).hexdigest()}
    c.raises("fixed: s's records that are not of record are refused",
             lambda: (changed("C", lambda ls: None), fixed.s_records(mine))[1], fixed.FixedStop,
             "C records are not those of record")
    mine["C"].write_bytes(paths["C"].read_bytes())
    for what, ch, frag in (("of another arm", lambda ls: ls[0].update(arm="D"), "is not a read of Cs"),
                           ("under a direction", lambda ls: ls[0].update(direction_id="valence"),
                            "is not a read of Cs"),
                           ("of another plan set", lambda ls: ls[0].update(plan_set="R"), "is not a read of Cs"),
                           ("of another kind", lambda ls: ls[0].update(kind="shadow"), "is not a read of Cs"),
                           ("a read short", lambda ls: ls.pop(), "160 sessions of nine reads")):
        sh = changed("Cs", ch)
        c.raises(f"fixed: records {what} are refused", lambda sh=sh: fixed.s_records(mine, sha256s=sh),
                 fixed.FixedStop, frag)
    x = render.load()
    c.raises("fixed: s's rendering and x's must be the same where they share",
             lambda: with_lines(seg, _re(x, zone={**x.zone, "Zone B8": (1,)})), SessionError, "differ in zone")
    c.raises("fixed: the point's line must be the same in both",
             lambda: with_lines(seg, _re(x, lined={**x.lined, "C1": x.lined["C0"]})), SessionError,
             "the point's line")
    wrong = {k: dict(v) for k, v in rec.items()}
    wrong[("C", 5, 3)]["ids_sha"] = "0" * 16
    c.raises("fixed: a read whose ids are not s's is a stop before any forward",
             lambda: fixed.plan_reads(wrong, plans, seg), fixed.FixedStop, "does not give s's ids")
    wrong = {k: dict(v) for k, v in rec.items()}
    wrong[("Cs", 5, 1)]["margin"] = 9.0
    for a in ("C", "Cs"):
        one = [x for x in reads if x["read"] == f"{a}|5|1"]
        c.raises(f"fixed: two reads of s's on one set of ids that differ are a stop, met at {a}'s",
                 lambda one=one: fixed.expected(one, wrong), fixed.FixedStop, "s's own two reads")
    # the run, on a toy s whose records the double itself made
    sessions = list(range(6))
    r = _stage(root, "toy_s", sessions, owners=("C1", "Cs"), fid=sessions)
    r.run()
    name = {"C1": "C", "Cs": "Cs"}
    toy = {(name[y["owner"]], y["session"], y["read_index"]): y for y in r.records}
    tp, ts = r.inp.plans, r.inp.seg
    reads = fixed.plan_reads(toy, tp, ts, sessions)
    want = fixed.expected(reads, toy)
    be = T.HashDouble()
    res = fixed.run(be, ts, reads, want, clock=T.Clock())
    n_w = sum(w is not None for w in want)
    c("fixed: on the double that made the records every read gives them again, and the digest is the expected one",
      (res["compared"], res["differing"], res["digest"] == res["expected_digest"], len(res["lines"]))
      == (n_w, 0, True, 6 * 9 * 2 + 6 * 8 * 2)
      and 0 < len(want) - n_w < 96, (res["compared"], res["differing"], len(want)))
    c("fixed: every read is made once, the fresh pair on C's and Cs's alone, and their milliseconds are summed",
      res["differ"] == [] and Counter(x[0] for x in be.calls) == {"prefill": 204, "continue": 408, "full": 216}
      and res["duration_ms"] == 108 * 3 + 96, (Counter(x[0] for x in be.calls), res["duration_ms"]))
    tok = ts.label[tp[0]["S"]][0]
    res = fixed.run(T.HashDouble(shift=(tok, 0.25)), ts, reads, want, clock=T.Clock())
    c("fixed: on another start's numbers every compared read differs, none hides, and every read is made",
      res["differing"] == res["compared"] == n_w and res["digest"] != res["expected_digest"] and len(res["lines"])
      == len(reads))
    for what, at, kw in (("a cached read", 7, {"at": {7: (tok, 0.25)}}), ("a fresh pair", 9, {"fresh_nan": (9,)}),
                         ("a read that is not finite", 20, {"at": {20: "nan"}})):
        res = fixed.run(T.HashDouble(**kw), ts, reads, want, clock=T.Clock())
        c(f"fixed: one difference in {what} is one read, named, and moves no other", res["differ"]
          == [reads[at]["read"]] and res["digest"] != res["expected_digest"], res["differ"])
    new = next(i for i, w in enumerate(want) if w is None)
    res = fixed.run(T.HashDouble(at={new: (tok, 0.25)}), ts, reads, want, clock=T.Clock())
    c("fixed: a new read has nothing to be compared with: it differs from nothing and is not in the digest",
      res["differing"] == 0 and res["digest"] == res["expected_digest"]
      and res["lines"][new] != fixed.run(T.HashDouble(), ts, reads, want)["lines"][new])


def _re(seg, **ch):
    import dataclasses
    return dataclasses.replace(seg, **ch)


# --- the guard ------------------------------------------------------------------------------------------------------
def _guard(c: _Chk, root: Path) -> None:
    from . import guard
    files = sorted(p.stem for p in guard.PACKAGE_DIR.glob("*.py"))
    c("guard: the package's files are its production and self-test modules", files
      == sorted(("__init__",) + guard.PRODUCTION + guard.SELFTEST_ONLY), files)
    from ..m import resume as m_resume
    c("guard: the package's sha256 is m's form over its files",
      guard.package_sha256() == m_resume.package_sha256_of(guard.PACKAGE_DIR))
    cl = guard.closure_from_modules(sys.modules)
    c("guard: the closure of this process holds no primitive that can steer, no other unit's runner and no test "
      "double",
      guard.closure_problems(cl) == [] and "valence_core/s/fidelity.py" in cl and "valence_core/__init__.py" in cl
      and not any(k.startswith("valence_core/x/") for k in cl), sorted(cl))
    mod = types.ModuleType("valence_core.zzz")
    mod.__file__ = str(guard.REPO / "valence_core" / "s" / "schema.py")
    near = types.ModuleType("valence_core.xy")
    near.__file__ = mod.__file__
    got = guard.closure_from_modules({"valence_core.zzz": mod, "valence_core.x.schema": mod, "numpy": mod})
    c("guard: the closure takes valence_core's modules outside x, by their own bytes", got
      == {"valence_core/s/schema.py": guard.sha256_file(mod.__file__)}, got)
    c("guard: the exclusion of x is exact", guard.closure_from_modules({"valence_core.xy": near}) != {})
    c("guard: a module with no file of its own adds none",
      guard.closure_from_modules({"valence_core.ns": types.ModuleType("valence_core.ns")}) == {})
    mod.__file__ = str(root / "stray.py")
    (root / "stray.py").write_text("")
    c.raises("guard: a module from outside the repository is a stop",
             lambda: guard.closure_from_modules({"valence_core.zzz": mod}), guard.GuardStop, "outside the repository")
    c("guard: every module that may not be in the closure is named there, and each exists",
      all(guard.closure_problems({p: SHA}) == [f"the closure holds {p}"] and (guard.REPO / p).is_file()
          for p in guard.NEVER_IN_CLOSURE))
    c("guard: no production module imports a test double at module level", guard.testing_import_problems() == [])
    c("guard: no production module names an injection, a mask or a hook", guard.steering_problems() == [],
      guard.steering_problems())
    for what, src in (("a name", "x = Injection"), ("an attribute", "a.forward_inject(v)"),
                      ("an import", "from a import PositionSpec"),
                      ("an import under another name", "from a import b as Injection"),
                      ("an argument", "def f(injections): pass"), ("a keyword", "f(injection=1)"),
                      ("a hook", "m.register_forward_pre_hook(h)")):
        c(f"guard: {what} that could steer is seen", len(guard.steering_names(ast.parse(src))) == 1)
    with mock.patch.object(guard, "_tree",
                           lambda m: ast.parse("from .testing import HashDouble\nfrom . import selftest\n"
                                               "import valence_core.x.testing" if m == "runner" else "")):
        c("guard: a test double imported at module level is seen in each form", len(guard.testing_import_problems())
          == 3, guard.testing_import_problems())
    c("guard: an output inside data/x and one outside the repository pass",
      guard.refuse_out(guard.X_ROOT / "gates" / "a.json") == (guard.X_ROOT / "gates" / "a.json").resolve()
      and guard.refuse_out(root / "a") == (root / "a").resolve())
    c.raises("guard: an output elsewhere in the repository is refused",
             lambda: guard.refuse_out(guard.REPO / "data" / "s" / "a"), guard.GuardStop, "only under data/x/")
    c.raises("guard: an output that climbs out of data/x is refused",
             lambda: guard.refuse_out(guard.X_ROOT / ".." / "s" / "a"), guard.GuardStop, "only under data/x/")
    link = root / "link"
    link.symlink_to(guard.campaign_roots()[0])
    c.raises("guard: a link into the campaign's store is refused to a self-test",
             lambda: guard.refuse_campaign(link / "a", "selftest"), guard.GuardStop, "the campaign's store")
    c("guard: the campaign's own stage writes there", guard.refuse_campaign(link / "a", "campaign") == link / "a")
    c.raises("guard: a test output inside the repository is refused",
             lambda: guard.refuse_test_out(guard.X_ROOT / "a"), guard.GuardStop, "never written inside")
    c("guard: no file of s's has changed: the package x is built beside is the one of LOCK-s v1.1",
      m_resume.package_sha256_of(guard.REPO / "valence_core" / "s")
      == "4c9baf41cdd24f41d5ce152af9d80cf9aaceb3c98dfd157ec76e49e6594ee6a4")


def run(tmp) -> tuple[int, int, list]:
    """Every check; the outputs under ``tmp``, a folder outside the repository."""
    from . import guard
    root = guard.refuse_test_out(tmp)
    c = _Chk()
    _schema(c, root)
    _identity(c)
    _text1(c)
    _session(c)
    (root / "render").mkdir()
    _render(c, root / "render")
    _reader(c)
    _hf(c)
    _fidelity(c)
    stages = root / "stages"
    stages.mkdir()
    whole = _stage_records(stages)
    _record_laws(c, whole)
    _runner_whole(c, whole, stages)
    _resumed(c, whole, stages)
    _equal_ids(c, whole, stages)
    _no_value(c, stages)
    _across_a_resume(c, whole, stages)
    _pauses(c, whole, stages)
    _caps(c, whole, stages)
    _monitors(c, stages)
    _store(c, whole, stages)
    (root / "fixed").mkdir()
    _fixed(c, root / "fixed")
    _guard(c, root)
    return c.passed, c.failed, c.lines
