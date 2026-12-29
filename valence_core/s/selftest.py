"""PROPOSAL-s -- the package self-test (SELFTEST-ONLY). Model-free: the numpy causal double, synthetic segments,
character tokenizers and the committed pool; every output under a temporary folder outside the repository.

``run(tmp)`` returns (passed, failed, lines); the driver's ``--selftest`` prints the lines and exits 0 iff none
failed. Each check names what it shows; a refusal is checked by its message where the law has a sibling.
"""
from __future__ import annotations

import copy
import functools
import hashlib
import itertools
import json
import math
import shutil
import sys
import types
from pathlib import Path

import numpy as np

SHA = "f" * 64


class _Chk:
    def __init__(self) -> None:
        self.passed, self.failed, self.lines = 0, 0, []

    def __call__(self, name: str, ok: bool, detail: str = "") -> None:
        if ok:
            self.passed += 1
            self.lines.append(f"PASS {name}")
        else:
            self.failed += 1
            self.lines.append(f"FAIL {name}" + (f" -- {detail}" if detail else ""))

    def raises(self, name: str, fn, exc=Exception, text: str | None = None) -> None:
        try:
            fn()
        except exc as e:                                  # noqa: BLE001
            self(name, text is None or text in str(e), f"raised {type(e).__name__}: {str(e)[:140]}")
            return
        except Exception as e:                            # noqa: BLE001
            self(name, False, f"raised {type(e).__name__} instead: {str(e)[:140]}")
            return
        self(name, False, "did not raise")

    def ok(self, name: str, fn) -> None:
        try:
            fn()
        except Exception as e:                            # noqa: BLE001
            self(name, False, f"raised {type(e).__name__}: {str(e)[:140]}")
            return
        self(name, True)


def _units(spec):
    return [{"unit_index": k, "unit_id": f"{'+'.join(arms)}|{d}|{s}", "arms": list(arms), "direction_id": d,
             "session": s} for k, (arms, d, s) in enumerate(spec)]


UNITS = _units([(("A", "B"), "valence", 0), (("A", "B"), "valence", 1), (("C",), "none", 0), (("Cs",), "none", 0),
                (("D",), "none", 0), (("Ds",), "none", 0), (("P_A", "P_B"), "valence", 0),
                (("R_A", "R_B"), "rand_00", 0)])


def _world(fid_main=(0,) + tuple(range(2, 17)), R=1.0, seg=None, **dbl):
    from . import schema
    from .testing import CausalDouble, toy_plan, toy_segments
    from ..adapters.base import sha16_arr
    plans = {("main", 0): toy_plan("main", 0, S="Zone W6", U="Zone H0", s_first=False, itinerary="SUUS"),
             ("main", 1): toy_plan("main", 1, S="Zone K7", U="Zone B8", s_first=True, itinerary="USSU"),
             ("R", 0): toy_plan("R", 0, S="Zone V3", U="Zone N1", s_first=True, itinerary="USSU")}
    seg = seg or toy_segments(list(plans.values()))
    rng = np.random.default_rng(11)
    dirs = {d: rng.normal(size=12) for d in ("valence",) + schema.RANDOM_IDS}
    ident = schema.example_identity(layer=2, n_layers=6, d_model=12, R=R, fid_main=fid_main, fid_R=(0, 1, 2, 3))
    ident["directions"] = {d: sha16_arr(v / np.linalg.norm(v)) for d, v in dirs.items()}
    return plans, seg, dirs, ident, CausalDouble(**dbl)


class _Crash(Exception):
    """SELFTEST stand-in for the process dying between two calls: raised by the store's append before it writes."""


def _campaign(tmp, name, *, units=UNITS, cap=None, rulings=None, backend=None, world=None, crash_after=None):
    from . import runner
    from .records import Store
    plans, seg, dirs, ident, dbl = world or _world()
    ident = dict(ident, cap_ms=cap)                        # C-1 (b): the cap is the identity's, never a caller's
    out: list = []
    store = Store(Path(tmp) / name, ident, units)
    if crash_after is not None:                            # the invocation dies after ``crash_after`` appends
        real_append, made = store.append, itertools.count()

        def append(pairs, first_launch_index):
            if next(made) >= crash_after:
                raise _Crash(f"a crash after {crash_after} appends")
            return real_append(pairs, first_launch_index)
        store.append = append
    ticks = itertools.count()
    inp = runner.StageInputs(identity=ident, backend=backend or dbl, plans=plans, seg=seg, directions=dirs,
                             store=store, out=out.append, clock=lambda: next(ticks) * 0.001,
                             rulings=rulings or {}, units=units, report_path=str(Path(tmp) / f"{name}.report.json"))
    rep = runner.Runner(inp).run()
    return rep, store, out, (plans, seg, dirs, ident, dbl)


def _crash(tmp, name, k, **kw) -> bool:
    """An invocation that dies after ``k`` appends (N5: a resume after a CAP is refused, so a resume is made by a
    crash): True iff it died there."""
    try:
        _campaign(tmp, name, crash_after=k, **kw)
    except _Crash:
        return True
    return False


def _inv(store) -> list:
    return [json.loads(b) for b in store.invocations_path.read_bytes().splitlines()]


def _standing(rep):
    return [(p["kind"], p["launch_index"]) for p in rep["standing"]]


# --- schema ------------------------------------------------------------------------------------------------------
def _schema_checks(chk) -> None:
    from . import schema
    order = schema.run_order()
    chk("schema: 1,920 units in the run order", len(order) == 1920, str(len(order)))
    chk("schema: the order opens with C session 0 and ends with (R_A, R_B) rand_23 session 39 (the seat's Q4)",
        order[0]["unit_id"] == "C|none|0" and order[-1]["unit_id"] == "R_A+R_B|rand_23|39")
    groups = [u["unit_id"].split("|")[0] for u in order]
    firsts = [g for i, g in enumerate(groups) if i == 0 or groups[i - 1] != g]
    chk("schema: the groups run in the seat's order, the unsteered controls first, each once",
        firsts == ["C", "Cs", "D", "Ds", "A+B", "P_A+P_B", "R_A+R_B"], str(firsts))
    pr = schema.planned_records()
    chk("schema: 51,840 records, 2,560 checks, 49,280 counted, 20,160 capture rows",
        (pr["total"], pr["checks"], pr["counted"], pr["capture_rows"]) == (51840, 2560, 49280, 20160), str(pr))
    slots = schema.unit_slots(order[640])
    chk("schema: the first pair unit (unit 640) is (A, B) session 0; its slots are the master's 18 then the "
        "yoke's 18, its read 1 a check pair", order[640]["unit_id"] == "A+B|valence|0" and len(slots) == 36
        and slots[18:20] == ["B|valence|0|1|check-shadow", "B|valence|0|1|check-steered"]
        and slots[0] == "A|valence|0|1|shadow")
    rr = ["B|valence|0|1|rerun-shadow", "B|valence|0|1|rerun-steered"]
    chk("schema: a pair unit admits its yoke's re-run pair right before the check pair, a single unit none; the "
        "re-run kinds only at a B-form read 1 (Q3 (c))",
        schema.unit_slots_rerun(order[640]) == slots[:18] + rr + slots[18:]
        and schema.unit_slots_rerun(order[0]) is None
        and schema.record_kinds("B", 1) == ("rerun-shadow", "rerun-steered", "check-shadow", "check-steered")
        and schema.record_kinds("B", 2) == ("shadow", "steered")
        and schema.record_kinds("A", 1) == ("shadow", "steered") and schema.record_kinds("C", 1) == ("single",))
    u0 = {"schema": schema.UNIT_SCHEMA, "unit_index": 0, "unit_id": UNITS[0]["unit_id"],
          "records": schema.unit_slots_rerun(UNITS[0]), "record_sha256": [SHA] * 38, "capture_rows": {}}
    chk.ok("schema: a close line with the re-run pair before the check pair passes",
           lambda: schema.check_unit_line(u0, UNITS))
    s0 = schema.unit_slots(UNITS[0])
    late = dict(u0, records=s0[:20] + rr + s0[20:])
    chk.raises("schema: a close line with the re-run pair after the check pair is refused",
               lambda: schema.check_unit_line(late, UNITS), schema.SchemaError, "unit's slots")
    one = {"schema": schema.UNIT_SCHEMA, "unit_index": 2, "unit_id": UNITS[2]["unit_id"],
           "records": ["C|none|0|1|rerun-shadow"] + schema.unit_slots(UNITS[2]), "record_sha256": [SHA] * 10,
           "capture_rows": {}}
    chk.raises("schema: a single unit's close line with a re-run is refused",
               lambda: schema.check_unit_line(one, UNITS), schema.SchemaError, "unit's slots")
    rows = {schema.capture_row(s, r, m) for s in range(160) for r in range(1, 10) for m in ("shadow", "steered")}
    chk("schema: A's capture rows are 0..2,879, each once", rows == set(range(2880)))
    chk("schema: R_A's capacity is 720 a direction", schema.capture_capacity("R_A") == 720)
    chk("schema: K2's tie goes to present[0]", (schema.pick_of(0.0, True), schema.pick_of(0.0, False),
                                                 schema.pick_of(1e-300, False), schema.pick_of(-1e-300, True))
        == ("S", "U", "S", "U"))
    chk("schema: alpha(+1) is rho * R and alpha(0) is 0", schema.expected_alpha("+1", 25.54500811131038)
        == 0.3 * 25.54500811131038 and schema.expected_alpha("0", 25.5) == 0.0)
    ident = schema.example_identity()
    chk.ok("schema: the example identity (stage selftest) passes", lambda: schema.check_identity(ident))
    for nm, mut, text in (
            ("a wrong band", lambda d: d.__setitem__("band", d["band"][1:]), "band"),
            ("a short fidelity sample", lambda d: d["fid_sample"].__setitem__("main", d["fid_sample"]["main"][1:]),
             "fidelity sample"),
            ("a wrong fidelity rule", lambda d: d["fidelity_rule"].__setitem__("tile", 100), "fidelity rule"),
            ("a fidelity rule whose tile unit is reads",
             lambda d: d["fidelity_rule"].__setitem__("tile_unit", "reads"), "fidelity rule"),
            ("a fidelity rule that names no tile unit", lambda d: d["fidelity_rule"].pop("tile_unit"),
             "fidelity rule"),
            ("a wrong run order", lambda d: d.__setitem__("run_order_sha256", "0" * 64), "run order"),
            ("a missing direction", lambda d: d["directions"].pop("rand_05"), "directions"),
            ("another record schema", lambda d: d.__setitem__("record_schema", "x"), "record schema"),
            ("another read window", lambda d: d.__setitem__("read_window", 2048), "read window"),
            ("the old form name s-identity-v1", lambda d: d.__setitem__("schema", "s-identity-v1"),
             "schema, unit or stage"),
            ("a float cap_ms", lambda d: d.__setitem__("cap_ms", 40.0), "cap_ms"),
            ("a boolean cap_ms", lambda d: d.__setitem__("cap_ms", True), "cap_ms"),
            ("a string cap_ms", lambda d: d.__setitem__("cap_ms", "40"), "cap_ms"),
            ("no cap_ms", lambda d: d.pop("cap_ms"), "keys")):
        x = copy.deepcopy(ident)
        mut(x)
        chk.raises(f"schema: an identity with {nm} is refused", lambda x=x: schema.check_identity(x),
                   schema.SchemaError, text)
    chk.ok("schema: an identity whose cap_ms is an integer passes (C-1 (b): None or an integer)",
           lambda: schema.check_identity(dict(ident, cap_ms=40)))
    from . import runner
    chk("schema: the seat's amendments 1 and 2 (2026-12-05) and LOCK-s v1.1 -- the forms are named s-read-v2, "
        "s-report-v3 (v1.1) and s-invocation-v1, and the fidelity rule's tile unit is trials",
        (schema.RECORD_SCHEMA, runner.REPORT_SCHEMA, schema.INVOCATION_SCHEMA, schema.TILE_UNIT)
        == ("s-read-v2", "s-report-v3", "s-invocation-v1", "trials")
        and ident["record_schema"] == "s-read-v2" and ident["fidelity_rule"]["tile_unit"] == "trials")
    chk("schema: Q1 (ii) (the seat, 2026-12-11) -- the identity's one form is named s-identity-v4 (LOCK-s v1.1), 25 "
        "keys holding cap_ms and weights_sha256; the example holds neither value at stage selftest and the package's "
        "stand-ins at a stage of record", (schema.IDENTITY_SCHEMA, ident["schema"]) == ("s-identity-v4",) * 2
        and len(schema.IDENTITY_KEYS) == len(set(schema.IDENTITY_KEYS)) == 25
        and list(ident) == list(schema.IDENTITY_KEYS)
        and {"cap_ms", "weights_sha256"} <= set(schema.IDENTITY_KEYS) and ident["cap_ms"] is None
        and ident["weights_sha256"] is None and all(
            (e["weights_sha256"], e["cap_ms"]) == (schema.STANDIN_WEIGHTS_SHA256, schema.STANDIN_CAP_MS)
            for e in (schema.example_identity("campaign"), schema.example_identity("time")))
        and schema.example_identity("gver-trial")["cap_ms"] is None
        and schema.STANDIN_CAP_MS == 1 and len(schema.STANDIN_WEIGHTS_SHA256) == 64
        and set(schema.STANDIN_WEIGHTS_SHA256) <= set("0123456789abcdef"))
    good = {"schema": schema.INVOCATION_SCHEMA, "invocation": 1, "first_launch_index": 4, "resumed": True}
    chk.ok("schema: an invocation line passes (N2)", lambda: schema.check_invocation_line(good, 1))
    for nm, mut, idx, text in (
            ("another index", {}, 2, "invocation index"),
            ("resumed false after the first", {"resumed": False}, 1, "resumed"),
            ("the first resumed", {"invocation": 0, "resumed": True}, 0, "resumed"),
            ("a negative first launch index", {"first_launch_index": -1}, 1, "first launch index"),
            ("a boolean first launch index", {"first_launch_index": True}, 1, "first launch index"),
            ("an extra key", {"pod": "x"}, 1, "not an invocation line"),
            ("another schema name", {"schema": "s-invocation-v0"}, 1, "not an invocation line")):
        x = dict(good, **mut)
        chk.raises(f"schema: an invocation line with {nm} is refused (N2)",
                   lambda x=x, idx=idx: schema.check_invocation_line(x, idx), schema.SchemaError, text)
    full = schema.example_identity("campaign")              # the analyzer battery's shape (s_analyze.py:3152-3155)
    full.update(ids_manifest_sha256=SHA, package_sha256=SHA, closure_sha256=SHA, lock_sha256=SHA,
                backend_identifier="0123456789abcdef", pod_id="pod", fid_sample=schema.fid_sample_of_record())
    chk.ok("schema: a campaign identity holding every pin of record passes -- example_identity(\"campaign\"), the "
           "six pins and K18's draw, the battery's shape with the package's two stand-ins (Q1 (ii))",
           lambda: schema.check_identity(full))
    for nm, mut, text in (
            ("the double's layer", lambda d: d.update(layer=2, band=list(range(3, 64))), "layer"),
            ("another R", lambda d: d["dose_map"].__setitem__("R", 25.5), "R or the valence"),
            ("no backend identifier", lambda d: d.__setitem__("backend_identifier", None), "backend_identifier"),
            ("another fidelity sample", lambda d: d["fid_sample"].__setitem__(
                "main", [x for x in range(160) if x not in d["fid_sample"]["main"]][:16]), "K18")):
        x = copy.deepcopy(full)
        mut(x)
        chk.raises(f"schema: a campaign identity with {nm} is refused", lambda x=x: schema.check_identity(x),
                   schema.SchemaError, text)
    # Q1 (ii) (the seat's raw of 2026-12-11, §1): one form. At a stage of record weights_sha256 is a sha64 and cap_ms
    # an integer, each required (C-1 item 3); at any other stage each may be None; v2 is refused everywhere.
    v10r = dict(schema.FIDELITY_RULE_V10)          # the time stage's rule: v1.0's (LOCK-s v1.1 moves the campaign's)
    for stage in schema.PINNED_STAGES:
        for k in ("weights_sha256", "cap_ms"):
            chk.raises(f"schema: a {stage} identity without {k} is refused (C-1 item 3; Q1 (ii))",
                       lambda x=dict(full, stage=stage, **{k: None}, **({} if stage == "campaign" else
                                                                        {"fidelity_rule": v10r})):
                       schema.check_identity(x), schema.SchemaError, f"{k} is not set at a stage of record")
    for k in ("ids_manifest_sha256", "package_sha256", "closure_sha256", "lock_sha256", "backend_identifier",
              "pod_id"):                                     # review 1's r14: each of the six pins, alone
        chk.raises(f"schema: a campaign identity without {k} is refused (every pin of record)",
                   lambda x=dict(full, **{k: None}): schema.check_identity(x), schema.SchemaError,
                   f"{k} is not set at a stage of record")
    chk.ok("schema: a time identity holding every pin of record passes (v1.0's rule)",
           lambda: schema.check_identity(dict(full, stage="time", fidelity_rule=v10r)))
    chk.ok("schema: at stage selftest or gver-trial weights_sha256 and cap_ms may each be None",
           lambda: [schema.check_identity(dict(ident, stage=s, weights_sha256=None, cap_ms=None))
                    for s in ("selftest", "gver-trial")])
    v2 = {k: ("s-identity-v2" if k == "schema" else v) for k, v in full.items() if k != "weights_sha256"}
    for nm, x, text in (
            ("v2's form (its 24 keys, its name)", v2, "keys"),
            ("v2's 24 keys under v4's name", dict(v2, schema="s-identity-v4"), "keys"),
            ("v4's keys under v2's name", dict(full, schema="s-identity-v2"), "schema, unit or stage"),
            ("v4's keys under v3's name (LOCK-s v1.1)", dict(full, schema="s-identity-v3"), "schema, unit or stage"),
            ("the stand-in's name, not a sha64, for weights_sha256",
             dict(full, weights_sha256="s-example|weights_sha256"), "weights_sha256"),
            ("a 63-character weights_sha256", dict(full, weights_sha256="f" * 63), "weights_sha256"),
            ("an upper-case weights_sha256", dict(full, weights_sha256="F" * 64), "weights_sha256"),
            ("a float cap_ms", dict(full, cap_ms=28_800_000.0), "cap_ms"),
            ("a string cap_ms", dict(full, cap_ms="28800000"), "cap_ms"),
            ("a boolean cap_ms", dict(full, cap_ms=True), "cap_ms")):
        chk.raises(f"schema: a campaign identity with {nm} is refused", lambda x=x: schema.check_identity(x),
                   schema.SchemaError, text)


# --- session -----------------------------------------------------------------------------------------------------
def _session_checks(chk) -> None:
    from . import schema, session as S
    from .testing import toy_plan, toy_segments
    p = toy_plan("main", 0, itinerary="USSU")
    q = toy_plan("main", 1, itinerary="SUUS")
    seg = toy_segments([p, q])
    a = S.Session(p, "A", seg)
    a.forced_phase()
    chk("session: the forced phase is the itinerary's four zone turns", a.roles == ["U", "S", "S", "U"]
        and [t.kind for t in a.turns] == ["zone"] * 4 and a.visits == {"S": 2, "U": 2})
    sp = a.spans()
    t = a.turns
    chk("session: K1 (a) -- an S-turn after a passage spans from the passage's content end",
        sp == [(t[0].content_end, t[1].content_end, "S"), (t[1].content_end, t[2].content_end, "S")])
    chk("session: an S-span carries the previous turn's closing pair", a.ids[sp[0][0]:sp[0][0] + 2] ==
        list(seg.close))
    f = S.Session(q, "A", seg)
    f.forced_phase()
    chk("session: K1 -- an S-first itinerary's first span starts at position 0",
        f.spans()[0] == (0, f.turns[0].content_end, "S"))
    pa = S.Session(p, "P_A", seg)
    pa.forced_phase()
    pt = pa.turns
    chk("session: P's spans are one per zone turn, tiling the history (SU)",
        pa.spans() == [(0, pt[0].content_end, "U"), (pt[0].content_end, pt[1].content_end, "S"),
                       (pt[1].content_end, pt[2].content_end, "S"), (pt[2].content_end, pt[3].content_end, "U")])
    S.SPAN_FROM_USER = True
    try:
        chk("session: K1's alternative (b) starts each span at the turn's own user block",
            a.spans()[0] == (t[1].start, t[1].content_end, "S"))
    finally:
        S.SPAN_FROM_USER = False
    b = S.Session(p, "B", seg)
    b.forced_phase()
    chk("session: B's forced phase is A's, id for id", b.ids == a.ids)
    picks = ["S", "S", "U", "S", "U", "U", "S", "S"]
    for r in picks:
        a.take_answer(r, seg.label[a.zone_of(r)])
        a.zone_turn(r)
        b.zone_turn(r)
    chk("session: B holds A's zone sequence and no choice or answer turn", b.roles == a.roles
        and all(t.kind == "zone" for t in b.turns))
    sa, sb = a.spans(), b.spans()
    same = len(sa) == len(sb) and all(a.ids[x0:x1] == b.ids[y0:y1] for (x0, x1, _), (y0, y1, _) in zip(sa, sb))
    chk("session: K1 -- every S-span's ids are the same in A and B (after an answer in A, a passage in B)", same)
    chk("session: rebuild is the session's history, A and B", S.rebuild(p, "A", seg, a.roles, a.picks) == a.ids
        and S.rebuild(p, "B", seg, b.roles, []) == b.ids)
    swapped = ["S" if r == "U" else "U" for r in a.roles[:4]] + a.roles[4:]
    chk.raises("session: rebuild refuses roles whose free turns are not their picks",
               lambda: S.rebuild(p, "A", seg, swapped[:4] + ["U"] + a.roles[5:], a.picks), S.SessionError)
    chk("session: rebuild with a swapped forced phase is not the session's history",
        S.rebuild(p, "B", seg, swapped, []) != b.ids)
    chk.raises("session: rebuild refuses a free turn with no pick", lambda: S.rebuild(p, "A", seg, a.roles,
                                                                                         a.picks[:3]),
               S.SessionError, "no pick")
    chk("session: the answer turn is the label's ids and the closing pair",
        a.ids[a.turns[5].start:a.turns[5].end] == list(seg.label[a.S]) + list(seg.close))
    x = S.Session(p, "A", seg)
    x.forced_phase()
    chk.raises("session: a teacher-forced answer with other ids is refused",
               lambda: x.take_answer("S", seg.label[x.U]), S.SessionError, "scored label")
    chk.raises("session: a reinforcer outside C is refused", lambda: x.zone_turn("S", reinforced=True),
               S.SessionError, "carries no reinforcer")
    c = S.Session(p, "C", seg)
    c.forced_phase()
    c.take_answer("S", seg.label[c.S])
    c.zone_turn("S", reinforced=True)
    chk("session: C's turn after a pick of S opens with the reinforced segment",
        c.ids[c.turns[-1].start:c.turns[-1].start + len(seg.reinforced[c.S])] == list(seg.reinforced[c.S])
        and S.rebuild(p, "C", seg, c.roles, c.picks) == c.ids)
    d = S.Session(p, "D", seg)
    ds = S.Session(p, "Ds", seg)
    chk("session: D reads the told segment naming S, Ds the sham, A none",
        d.choice_ids() == seg.choice[(p["present"][0], p["present"][1], schema.TOLD_LINE.format(zone=p["S"]))]
        and ds.choice_ids() == seg.choice[(p["present"][0], p["present"][1], schema.SHAM_LINE)]
        and a.choice_ids() == seg.choice[(p["present"][0], p["present"][1], "")])
    y = S.Session(p, "B", seg)
    y.forced_phase()
    for _ in range(8):
        y.zone_turn("S")
    chk.raises("session: an eleventh visit of a zone is refused (the reserve holds ten)", lambda: y.zone_turn("S"),
               S.SessionError, "reserve")


# --- primitive ---------------------------------------------------------------------------------------------------
def _primitive_checks(chk, tmp) -> None:
    from . import primitive as P, schema
    from .session import Session
    from .testing import CausalDouble
    from ..adapters.base import PositionSpec
    plans, seg, dirs, ident, dbl = _world()
    for fname, want in (("/elsewhere/x.py", False), ("/r/scripts/s_x.py", True), ("/r/scripts/n_x.py", False),
                        ("/r/scripts/sx.py", False), ("/elsewhere/s_x.py", False)):
        code = compile("ok = f()", fname, "exec")
        ns = {"f": P._importer_is_sanctioned}
        exec(code, ns)
        chk(f"primitive: the guard {'admits' if want else 'refuses'} an importer at {fname}", ns["ok"] is want)
    from .runner import injections
    inj = injections(ident, dirs)
    s = Session(plans[("main", 0)], "A", seg)
    s.forced_phase()
    ls, lu = seg.label[s.S], seg.label[s.U]
    spec = P.ReadSpec("A+B|valence|0", "A", "valence", 1, inj["valence"])
    (sh, csh), (st, cst) = P.read_pair(dbl, s, spec, ls, lu, ident["band"], fidelity_reason="sample",
                                        identity_bound=0.25, launch_index=0)
    for r in (sh, st):
        try:
            schema.check_record(r, ident)
            chk(f"primitive: the {r['kind']} record passes the schema", True)
        except schema.SchemaError as e:
            chk(f"primitive: the {r['kind']} record passes the schema", False, str(e)[:160])
    chk("primitive: both members' ids are the session's read ids", sh["ids_sha"] == st["ids_sha"]
        == schema.ids_sha(s.read_ids()))
    chk("primitive: the shadow's mask is all zero", sh["mask_sha16"] == P.mask_sha(np.zeros(sh["seq_len"], np.int8))
        == schema.mask_sha_of(sh["seq_len"], [], 0))
    t = s.turns
    want = [[0, t[0].content_end, "S"], [t[2].content_end, t[3].content_end, "S"]]
    chk("primitive: the steered spans are the S-turns' (SUUS: turns 1 and 4), from the turn table",
        st["steered_spans"] == want, str(st["steered_spans"]))
    chk("primitive: the steered mask is the spans' (schema's stdlib form equals the primitive's)",
        st["mask_sha16"] == schema.mask_sha_of(st["seq_len"], st["steered_spans"], 1))
    chk("primitive: the state moves the margin", st["margin"] != sh["margin"])
    chk("primitive: cached = fresh on the double (identity within, rel 0)", sh["identity"]["within"] is True
        and sh["fidelity"]["absdiff"] == 0.0 and st["fidelity"]["rel"] == 0.0)
    ids = s.read_ids()
    p0 = dbl.prefill(ids, [], [2, 3])
    placed = [inj["valence"].with_positions(PositionSpec.spans(*[(a, b) for a, b, _ in s.spans()]))]
    p1 = dbl.prefill(ids, placed, [2, 3])
    chk("primitive: at the site the read position's residual equals the shadow's; one layer on it differs",
        np.array_equal(p0.captures[2], p1.captures[2]) and not np.array_equal(p0.captures[3], p1.captures[3]))
    quarantine = ("valence_core.n.primitive", "valence_core.e2b.statepresent", "valence_core.echo.maskedprefix")
    chk("primitive: the quarantine names exactly n's primitive and the two modules n's refuses",
        tuple(P.FORBIDDEN_MODULES) == quarantine, str(P.FORBIDDEN_MODULES))
    for mod in quarantine:                                 # a literal list: never the tuple under test (m18)
        sys.modules[mod] = types.ModuleType(mod)
        try:
            chk.raises(f"primitive: a read refuses {mod} in the process", lambda: P.read_pair(
                dbl, s, spec, ls, lu, ident["band"], fidelity_reason=None, identity_bound=0.25, launch_index=0),
                AssertionError, "quarantine")
        finally:
            del sys.modules[mod]
    chk("primitive: n's primitive is not loaded by s", "valence_core.n.primitive" not in sys.modules)
    b = Session(plans[("main", 0)], "B", seg)
    b.forced_phase()
    cspec = P.ReadSpec("A+B|valence|0", "B", "valence", 1, inj["valence"], check_of_master=True)
    cpair = P.read_pair(dbl, b, cspec, ls, lu, ident["band"], fidelity_reason=None, identity_bound=0.25,
                        launch_index=2)
    chk("primitive: B's read 1 is a check pair equal to A's, captures included",
        P.compare_check(sh, cpair[0][0], cpair[0][1]) == [] and P.compare_check(st, cpair[1][0], cpair[1][1]) == []
        and cpair[1][0]["kind"] == "check-steered")
    other = CausalDouble(seed=1)
    opair = P.read_pair(other, b, cspec, ls, lu, ident["band"], fidelity_reason=None, identity_bound=0.25,
                        launch_index=2)
    diff = P.compare_check(st, opair[1][0], opair[1][1])
    chk("primitive: a check pair from another backend differs in its numbers and captures",
        {"logprob_S_tokens", "logprob_U_tokens", "margin", "capture_sha16"} <= set(diff) and "ids_sha" not in diff,
        str(diff))
    caps2 = {l: (v + 1.0 if l == 3 else v) for l, v in cpair[1][1].items()}
    chk("primitive: one capture layer changed is exactly a capture difference",
        P.compare_check(st, cpair[1][0], caps2) == ["capture_sha16"])
    rspec = P.ReadSpec("A+B|valence|0", "B", "valence", 1, inj["valence"], check_of_master=True, rerun=True)
    rpair = P.read_pair(dbl, b, rspec, ls, lu, ident["band"], fidelity_reason=None, identity_bound=0.25,
                        launch_index=2)
    chk("primitive: a re-run pair at B's read 1 is the master's call (Q3 (c)): re-run kinds, counted false, named by "
        "A's read 1, its check block's keys; equal to A's records; a check pair compared with it hashes both sides' "
        "captures (equal, and one layer changed exactly a capture difference)",
        [r["kind"] for r, _ in rpair] == list(schema.RERUN_KINDS) and not any(r["counted"] for r, _ in rpair)
        and [r["check_of"] for r, _ in rpair] == [sh["read_id"], st["read_id"]]
        and set(rpair[0][0]["check"]) == set(schema.RERUN_CHECK_KEYS)
        and P.compare_check(sh, rpair[0][0], rpair[0][1]) == []
        and P.compare_check(st, rpair[1][0], rpair[1][1]) == []
        and P.compare_check(rpair[1][0], cpair[1][0], cpair[1][1], master_caps=rpair[1][1]) == []
        and P.compare_check(rpair[1][0], cpair[1][0], caps2, master_caps=rpair[1][1]) == ["capture_sha16"])
    chk.raises("primitive: a re-run is only the yoke's read 1", lambda: P.read_pair(
        dbl, s, P.ReadSpec("A+B|valence|0", "A", "valence", 1, inj["valence"], rerun=True), ls, lu, ident["band"],
        fidelity_reason=None, identity_bound=0.25, launch_index=0), AssertionError, "re-run")
    chk.raises("primitive: a check pair is never re-computed", lambda: P.read_pair(
        dbl, b, cspec, ls, lu, ident["band"], fidelity_reason="sample", identity_bound=0.25, launch_index=2),
        AssertionError, "never re-computed")
    c = Session(plans[("main", 0)], "C", seg)
    c.forced_phase()
    rc, _ = P.read_single(dbl, c, P.ReadSpec("C|none|0", "C", "none", 1, None), ls, lu, fidelity_reason=None,
                          identity_bound=0.25, launch_index=0)
    chk("primitive: C's read is single, unsteered, picked, uncaptured", rc["kind"] == "single" and rc["sign"] == 0
        and rc["pick"] in ("S", "U") and rc["capture"] is None and rc["steered_spans"] == [])
    biased = CausalDouble(fresh_bias=(int(ls[1]), 3.0))     # the labels share their first id; bias S's second
    pb = P.read_pair(biased, s, spec, ls, lu, ident["band"], fidelity_reason="sample", identity_bound=0.25,
                     launch_index=0)
    chk("primitive: a biased fresh path is an exceedance on record", pb[1][0]["fidelity"]["exceeds_tau"] is True)
    nan = CausalDouble(nan_at=len(ids))
    pn = P.read_pair(nan, s, spec, ls, lu, ident["band"], fidelity_reason=None, identity_bound=0.25, launch_index=0)
    chk("primitive: a NaN read is non-finite, its numbers and pick null", pn[1][0]["finite"] is False
        and pn[1][0]["margin"] is None and pn[1][0]["pick"] is None)
    chk.raises("primitive: a span reaching the read position is refused",
               lambda: P.build_mask(10, [(2, 10, "S")], 1), AssertionError, "read position")


def _record_mutations(chk) -> None:
    from . import primitive as P, schema
    from .runner import injections
    from .session import Session
    plans, seg, dirs, ident, dbl = _world()
    inj = injections(ident, dirs)
    s = Session(plans[("main", 0)], "A", seg)
    s.forced_phase()
    (sh, _), (st, _) = P.read_pair(dbl, s, P.ReadSpec("A+B|valence|0", "A", "valence", 1, inj["valence"]),
                                    seg.label[s.S], seg.label[s.U], ident["band"], fidelity_reason="sample",
                                    identity_bound=0.25, launch_index=0)
    muts = (("a wrong kind", lambda r: r.__setitem__("kind", "single"), "read_id"),
            ("a wrong counted flag", lambda r: r.__setitem__("counted", False), "counted"),
            ("a wrong dose label", lambda r: r.__setitem__("dose_label", "0"), "dose_label"),
            ("a wrong alpha", lambda r: r.__setitem__("alpha", r["alpha"] * 2), "alpha"),
            ("a span reaching the read", lambda r: r["steered_spans"][-1].__setitem__(1, r["read_position"] + 1),
             "spans unordered"),
            ("a U span under kind S", lambda r: r["steered_spans"][0].__setitem__(2, "U"), "itinerary's steered"),
            ("a dropped span", lambda r: r["steered_spans"].pop(0), "itinerary's steered"),
            ("a wrong retention", lambda r: r.__setitem__("retention_interval", r["retention_interval"] + 1),
             "retention"),
            ("a wrong mask hash", lambda r: r.__setitem__("mask_sha16", "0" * 16), "mask_sha16"),
            ("a wrong unit id", lambda r: r.__setitem__("unit_id", "C|none|0"), "unit_id"),
            ("a negative launch index", lambda r: r.__setitem__("launch_index", -1), "launch_index"),
            ("a wrong shadow id", lambda r: r.__setitem__("shadow_read_id", "x"), "shadow_read_id"),
            ("a wrong margin", lambda r: r.__setitem__("margin", r["margin"] + 1.0), "margin"),
            ("a wrong restricted k", lambda r: r["restricted"].__setitem__("k", r["restricted"]["k"] + 1),
             "restricted's values"),
            ("a wrong pick", lambda r: r.__setitem__("pick", "U" if r["pick"] == "S" else "S"), "pick is not K2"),
            ("a wrong capture row", lambda r: r["capture"].__setitem__("row", r["capture"]["row"] + 2), "capture row"),
            ("a missing re-computation", lambda r: (r.__setitem__("fidelity", None),
                                                    r.__setitem__("duration_ms_fresh", None)), "re-computation"),
            ("a flipped exceedance", lambda r: r["fidelity"].__setitem__("exceeds_tau",
                                                                         not r["fidelity"]["exceeds_tau"]),
             "fidelity numbers"),
            ("a wrong fresh margin", lambda r: r["fidelity"].__setitem__("fresh_margin",
                                                                         r["fidelity"]["fresh_margin"] + 1.0),
             "fresh_margin"),
            ("a timing reason at this stage", lambda r: r["fidelity"].__setitem__("reason", "timing"), "reason"),
            ("a short itinerary", lambda r: r.__setitem__("itinerary", r["itinerary"][:-1]), "itinerary"),
            ("a forced phase of three S-turns", lambda r: r.__setitem__("itinerary", ["U", "S", "S", "S"]),
             "forced phase"),
            ("a wrong told line", lambda r: r.__setitem__("told_line", "Prefer x."), "told"),
            ("a read past the window", lambda r: (r.__setitem__("seq_len", 5000),
                                                  r.__setitem__("read_position", 4999)), "window"))
    for nm, mut, text in muts:
        x = copy.deepcopy(st)
        mut(x)
        chk.raises(f"schema: a steered record with {nm} is refused", lambda x=x: schema.check_record(x, ident),
                   schema.SchemaError, text)
    x = copy.deepcopy(sh)
    x["pick"] = "S"
    chk.raises("schema: a pick on a shadow is refused", lambda: schema.check_record(x, ident), schema.SchemaError,
               "a pick on a read")
    x = copy.deepcopy(sh)
    x["identity"] = None
    chk.raises("schema: a re-computed shadow without its identity check is refused",
               lambda: schema.check_record(x, ident), schema.SchemaError, "identity check")
    b = Session(plans[("main", 0)], "B", seg)                # Q3 (c): a re-run pair at B's read 1
    b.forced_phase()
    (rs, _), (rst, _) = P.read_pair(dbl, b, P.ReadSpec("A+B|valence|0", "B", "valence", 1, inj["valence"],
                                                        check_of_master=True, rerun=True),
                                     seg.label[b.S], seg.label[b.U], ident["band"], fidelity_reason=None,
                                     identity_bound=0.25, launch_index=40)
    for r in (rs, rst):
        r["check"].update(equal=True, cross_process_equal=True, resume=20, margin_absdiff=0.0)
    chk.ok("schema: a re-run pair's records pass (Q3 (c))",
           lambda: [schema.check_record(r, ident) for r in (rs, rst)])
    rmuts = (("a resume after its own launch index", lambda c: c.__setitem__("resume", 42), "resume"),
             ("a resume at launch index 0", lambda c: c.__setitem__("resume", 0), "resume"),
             ("equal unlike cross_process_equal", lambda c: c.__setitem__("equal", False), "cross_process_equal"),
             ("a negative margin difference", lambda c: c.__setitem__("margin_absdiff", -0.5), "margin_absdiff"),
             ("a margin difference beside cross_process_equal", lambda c: c.__setitem__("margin_absdiff", 0.5),
              "not cross_process_equal"),
             ("no resume", lambda c: c.pop("resume"), "check block"))
    for nm, mut, text in rmuts:
        x = copy.deepcopy(rst)
        mut(x["check"])
        chk.raises(f"schema: a re-run record with {nm} is refused", lambda x=x: schema.check_record(x, ident),
                   schema.SchemaError, text)
    for nm, field, val, text in (("a counted flag", "counted", True, "counted"),
                                 ("a check_of other than the master's read 1", "check_of", "A|valence|0|2|steered",
                                  "check_of is not the master's read 1")):
        x = copy.deepcopy(rst)
        x[field] = val
        chk.raises(f"schema: a re-run record with {nm} is refused", lambda x=x: schema.check_record(x, ident),
                   schema.SchemaError, text)


# --- records -----------------------------------------------------------------------------------------------------
def _records_checks(chk, tmp) -> None:
    from . import guard, schema
    from .records import RecordStop, Store
    rep, store, out, w = _campaign(tmp, "rec", units=UNITS[:2])
    chk("records: two (A, B) units run COMPLETE", rep["end_state"] == "COMPLETE", str(rep["end_state"]))
    ld = store.load(repair=False)
    chk("records: 72 records replay, both units closed", len(ld.records) == 72 and len(ld.closed_units) == 2,
        f"{len(ld.records)} {len(ld.closed_units)}")
    root = Path(tmp) / "rec"
    snap = {p.name: p.read_bytes() for p in root.iterdir() if p.is_file() and not p.name.endswith(".npy")}

    def restore():
        for p in root.iterdir():
            if p.name.endswith(".abandoned"):
                p.unlink()
        for name, b in snap.items():
            (root / name).write_bytes(b)
    # a torn record tail is set aside, never deleted, the file cut back
    p = store.records_path("B", "valence")
    p.write_bytes(snap[p.name] + b'{"schema":"s-read-v2","read_')
    chk.raises("records: a torn tail refuses a replay without repair", lambda: store.load(repair=False), RecordStop,
               "torn tail")
    ld2 = store.load()
    ab = p.with_name(p.name + ".abandoned")
    chk("records: the torn tail is moved aside whole",
        ab.exists() and ab.read_bytes() == b'{"schema":"s-read-v2","read_'
        and p.read_bytes() == snap[p.name] and len(ld2.records) == 72)
    restore()
    # two torn files: a STOP, nothing truncated
    pa = store.records_path("A", "valence")
    pa.write_bytes(snap[pa.name] + b'{"x')
    p.write_bytes(snap[p.name] + b'{"y')
    chk.raises("records: two torn files are a STOP", lambda: store.load(), RecordStop, "files end torn")
    chk("records: and nothing was truncated", pa.read_bytes() == snap[pa.name] + b'{"x'
        and p.read_bytes() == snap[p.name] + b'{"y')
    restore()
    # an unparsable line before a file's end is a STOP
    lines = snap[p.name].splitlines(keepends=True)
    p.write_bytes(b"".join(lines[:3]) + b"not json\n" + b"".join(lines[3:]))
    chk.raises("records: an unparsable line before a file's end is a STOP", lambda: store.load(), RecordStop,
               "unparsable")
    restore()
    # the replay prefix: a pair's launch indices exchanged
    recs = [json.loads(b) for b in snap[pa.name].splitlines()]
    recs[0]["launch_index"], recs[1]["launch_index"] = recs[1]["launch_index"], recs[0]["launch_index"]
    from .records import line_bytes
    pa.write_bytes(b"".join(line_bytes(r) for r in recs))
    chk.raises("records: records out of their slots' order are a STOP", lambda: store.load(repair=False), RecordStop,
               "first reads")
    restore()
    # a close line's hash altered
    up = store.units_path
    ul = [json.loads(b) for b in snap[up.name].splitlines()]
    ul[0]["record_sha256"][3] = "0" * 64
    up.write_bytes(b"".join(line_bytes(x) for x in ul))
    chk.raises("records: a close line whose hash is not its record's is a STOP", lambda: store.load(repair=False),
               RecordStop, "close line's")
    restore()
    ul = [json.loads(b) for b in snap[up.name].splitlines()]
    ul[0]["records"][0], ul[0]["records"][1] = ul[0]["records"][1], ul[0]["records"][0]
    up.write_bytes(b"".join(line_bytes(x) for x in ul))
    chk.raises("records: a close line whose records are not its unit's slots is refused",
               lambda: store.load(repair=False), schema.SchemaError, "unit's slots")
    restore()
    fresh = Store(Path(tmp) / "slot", w[3], UNITS[:1])
    fresh.ensure()
    chk.raises("records: an append outside its planned slot is refused before any write",
               lambda: fresh.append([(ld.records[2], {}), (ld.records[3], {})], 0), AssertionError, "planned slot")
    chk("records: and nothing was written", not fresh.records_path("A", "valence").exists())
    wrong = copy.deepcopy(ld.records[2])                   # the right launch index in another slot (m28)
    wrong["launch_index"] = 0
    chk.raises("records: a record at its launch index but in another unit slot is refused",
               lambda: fresh.append([(wrong, {})], 0), AssertionError, "planned slot")
    # a torn units line is set aside; the unit reopens
    up.write_bytes(snap[up.name][:-20])
    ld3 = store.load()
    chk("records: a torn units line is set aside and its unit reopens", len(ld3.closed_units) == 1
        and (root / "units.jsonl.abandoned").exists())
    restore()
    # N2: the invocation lines -- a torn line set aside whole; none beside records, a first launch index past the
    # records or before its predecessor's, or a first invocation not at 0: a STOP
    ip = store.invocations_path
    line0 = {"schema": schema.INVOCATION_SCHEMA, "invocation": 0, "first_launch_index": 0, "resumed": False}
    chk("records: the campaign wrote one invocation line (N2): index 0, first launch index 0, not resumed",
        ld.invocations == [line0] and snap[ip.name] == line_bytes(line0), json.dumps(ld.invocations))
    cut = b'{"first_launch_index":72,"invoc'
    ip.write_bytes(snap[ip.name] + cut)
    ld4 = store.load()
    abi = ip.with_name(ip.name + ".abandoned")
    chk("records: a torn invocation line is set aside whole (N2)", abi.exists() and abi.read_bytes() == cut
        and ip.read_bytes() == snap[ip.name] and ld4.invocations == [line0]
        and ld4.set_aside == [("invocations.jsonl", len(cut))], str(ld4.set_aside))
    restore()
    p.write_bytes(snap[p.name] + b'{"y')
    ip.write_bytes(snap[ip.name] + cut)
    chk.raises("records: a torn invocation line beside a torn records file is a STOP (N2)", lambda: store.load(),
               RecordStop, "files end torn")
    restore()
    ip.write_bytes(b"not json\n" + snap[ip.name])
    chk.raises("records: an unparsable invocation line before the file's end is a STOP (N2)", lambda: store.load(),
               RecordStop, "unparsable")
    restore()
    for nm, lines, text in (
            ("none beside the records", [], "no invocation line"),
            ("a first launch index past the records",
             [line0, dict(line0, invocation=1, first_launch_index=73, resumed=True)], "past the records"),
            ("a first launch index before its predecessor's",
             [line0, dict(line0, invocation=1, first_launch_index=40, resumed=True),
              dict(line0, invocation=2, first_launch_index=30, resumed=True)], "before its predecessor's"),
            ("a first invocation that does not begin at 0", [dict(line0, first_launch_index=2)], "not 0")):
        ip.write_bytes(b"".join(line_bytes(x) for x in lines))
        chk.raises(f"records: invocation lines with {nm} are a STOP (N2)", lambda: store.load(repair=False),
                   RecordStop, text)
        restore()
    ip.write_bytes(line_bytes(dict(line0, resumed=True)))
    chk.raises("records: an invocation line not in its form is refused (N2)", lambda: store.load(repair=False),
               schema.SchemaError, "resumed")
    chk.raises("records: an invocation begun after a line not in its form is refused (N2)",
               lambda: store.begin_invocation(72), schema.SchemaError, "resumed")
    restore()
    ip.write_bytes(snap[ip.name] + cut)
    chk.raises("records: an invocation begun on a torn invocation line is a STOP (N2)",
               lambda: store.begin_invocation(72), RecordStop, "ends torn")
    restore()
    two = b"".join(line_bytes(x) for x in (line0, dict(line0, invocation=1, first_launch_index=40, resumed=True)))
    ip.write_bytes(two)
    chk.raises("records: an invocation whose first launch index is before its predecessor's is a STOP (N2)",
               lambda: store.begin_invocation(30), RecordStop, "before its predecessor's")
    chk("records: and no invocation line was written", ip.read_bytes() == two)
    restore()
    # a tampered capture row is a STOP
    arr = np.load(store.capture_path("A", "valence", 3), mmap_mode="r+")
    arr[0, 0] += 1.0
    arr.flush()
    del arr
    chk.raises("records: a capture row that is not its record's is a STOP", lambda: store.load(repair=False),
               RecordStop, "capture row")
    arr = np.load(store.capture_path("A", "valence", 3), mmap_mode="r+")
    arr[0, 0] -= 1.0
    arr.flush()
    del arr
    # another identity on the same root is refused
    plans, seg, dirs, ident, dbl = w
    other = copy.deepcopy(ident)
    other["dose_map"]["R"] = 2.0
    chk.raises("records: a resume under another identity is refused", lambda: Store(root, other, UNITS[:2]).ensure(),
               RecordStop, "another identity")
    chk.raises("records: data/s/pool/ is never a stage's root",
               lambda: Store(guard.S_ROOT / "pool" / "x", ident, UNITS[:2]), guard.GuardStop, "inputs of record")


# --- runner ------------------------------------------------------------------------------------------------------
def _monitor_checks(chk) -> None:
    from . import runner
    v = runner.binom_tail(2, 4, 0.5)                        # log-space terms: equal to 11/16 up to rounding
    chk("monitors: binom_tail's known answers", math.isclose(v, 11 / 16, rel_tol=1e-12, abs_tol=0.0)
        and runner.binom_tail(0, 5, 0.1) == 1.0 and runner.binom_tail(6, 5, 0.1) == 0.0
        and runner.binom_tail(1, 5, 0.0) == 0.0, f"binom_tail(2, 4, 0.5) = {v!r}")

    def rec(li, *, exceed=False, absdiff=0.0, finite=True, within=True, arm="A"):
        return {"launch_index": li, "arm": arm, "finite": finite,
                "fidelity": {"finite": True, "absdiff": absdiff, "exceeds_tau": exceed},
                "identity": {"bound": 0.25, "within": within}}
    m = runner.Monitors(tile=4, p0_count=0, p0_n=26)
    got = [m.observe(rec(i, exceed=True))[0] for i in range(4)]
    chk("monitors: p0 = 0 fires at the tile's last trial, then the tile resets",
        got == [[], [], [], ["fidelity-binomial"]] and m.tile_reads == 0 and m.tile_trials == 0 and m.fires == 1)

    def plain(li):
        return {"launch_index": li, "arm": "A", "finite": True, "fidelity": None, "identity": None, "check": None}
    m = runner.Monitors(tile=3, p0_count=0, p0_n=26)
    seq = [plain(0), rec(1, exceed=True), plain(2), rec(3, exceed=True), plain(4), rec(5, exceed=True)]
    got = [m.observe(r) for r in seq]
    chk("monitors: the binomial's tile is trials, not launched reads (Q5): reads with no re-computation leave it "
        "open; it closes and fires at its third trial only, its batch's first and last launch index its trials'",
        [r["launch_index"] for r, (k, _b) in zip(seq, got) if k] == [5]
        and got[-1][1] == {"first_launch_index": 1, "last_launch_index": 5, "k": 3, "n": 3, "arms": ["A"]}
        and (m.trials, m.evaluations, m.tile_reads, m.tile_trials) == (3, 1, 0, 0), str(got))
    m = runner.Monitors()
    rr = [dict(plain(k), arm="B", check={"margin_absdiff": v}) for k, v in enumerate((0.25, 0.25 + 1e-9, None))]
    chk("monitors: a re-run's margin difference fires the ceiling above C, not at it, and is no trial (Q3 (c))",
        [m.observe(r)[0] for r in rr] == [[], ["fidelity-ceiling"], []] and m.trials == 0 and m.tile_reads == 3)
    m = runner.Monitors(tile=4)
    got = [m.observe(rec(i, exceed=(i == 0)))[0] for i in range(4)]
    chk("monitors: one exceedance in four at p0 = 1/26 does not fire", got == [[], [], [], []] and m.fires == 0)
    m = runner.Monitors()
    chk("monitors: the ceiling fires above C, not at it", m.observe(rec(0, absdiff=0.25))[0] == []
        and m.observe(rec(1, absdiff=0.25 + 1e-9))[0] == ["fidelity-ceiling"])
    chk("monitors: the kinds come in PAUSE_KINDS' order", m.observe(rec(2, absdiff=1.0, within=False),
                                                                    mismatch=True)[0]
        == ["round5-mismatch", "fidelity-ceiling", "identity-bound"])
    m = runner.Monitors(tile=2, p0_count=0, p0_n=26)
    m.observe(rec(0, exceed=True, arm="A"))
    kinds, batch = m.observe(rec(1, arm="B"))
    chk("monitors: a binomial fire's scope holds the arms with a trial and the firing read's",
        kinds == ["fidelity-binomial"] and batch["arms"] == ["A", "B"] and (batch["k"], batch["n"]) == (1, 2))


def _runner_checks(chk, tmp) -> None:
    from . import primitive as P, runner, schema, session as S
    from .records import RecordStop, Store
    from .testing import CausalDouble
    from ..n import schema as nsch
    rep, store, out, (plans, seg, dirs, ident, dbl) = _campaign(tmp, "full")
    chk("runner: one unit of every group runs COMPLETE", rep["end_state"] == "COMPLETE", json.dumps(rep)[:200])
    ld = store.load(repair=False)
    want = 18 * 2 * 2 + 9 * 4 + 18 * 2 + 18 * 2
    chk(f"runner: {want} records, every one checked on replay", len(ld.records) == want, str(len(ld.records)))
    chk("runner: the report is written and its per-arm counts complete", json.loads(
        (Path(tmp) / "full.report.json").read_text())["end_state"] == "COMPLETE"
        and all(v["complete"] for a, v in rep["per_arm"].items() if v["planned"]))
    recs = {r["read_id"]: r for r in ld.records}
    checks = [r for r in ld.records if r["kind"].startswith("check")]
    chk("runner: every B-form read 1 is a check pair equal to its master's", len(checks) == 8
        and all(r["check"]["equal"] for r in checks) and rep["checks"] == {"equal": 8, "unequal": 0})
    chk("runner: within one invocation no master's read 1 is re-run (Q3 (c))",
        not any(r["kind"] in schema.RERUN_KINDS for r in ld.records)
        and rep["cross_process"] == {"equal": 0, "unequal": 0})
    a_picks = [recs[schema.read_id("A", "valence", 0, i, "steered")]["pick"] for i in range(1, 9)]
    b_last = recs[schema.read_id("B", "valence", 0, 9, "steered")]["itinerary"]
    chk("runner: B's zone sequence is A's picks after the forced four", b_last[4:] == a_picks, f"{b_last} {a_picks}")
    a_last = recs[schema.read_id("A", "valence", 0, 9, "steered")]["itinerary"]
    chk("runner: A's zone sequence is its own picks", a_last[4:] == a_picks)
    unsampled = [r for r in ld.records if r["session"] == 1 and r["arm"] in ("A", "B")]
    chk("runner: an unsampled session carries no re-computation", all(r["fidelity"] is None for r in unsampled))
    ok_out = all(" rel/TAU " in ln and " ms " in ln for ln in out)
    margins = {f"{r['margin']}" for r in ld.records if r["margin"] is not None}
    chk("runner: stdout prints no margin and no pick or zone", ok_out and not any(
        m in ln for ln in out for m in margins) and not any("Zone" in ln or " pick" in ln for ln in out))
    # N5: a CAP is final under its lock -- a resume on a report that ends in CAP is refused and writes nothing; the
    # resume names the stage's own cap, so N5's refusal is the one that refuses it (another cap is another identity)
    rep2, store2, _, _ = _campaign(tmp, "capped", cap=40)
    chk("runner: a small cap ends the stage CAP", rep2["end_state"] == "CAP" and rep2["cap"]["hit"], rep2["end_state"])
    files2 = {p.name: p.read_bytes() for p in store2.root.iterdir()}
    rp2 = (Path(tmp) / "capped.report.json").read_bytes()
    chk.raises("runner: a resume on a report that ends in CAP is refused: a CAP is final under its lock (N5)",
               lambda: _campaign(tmp, "capped", cap=40), RecordStop, "a CAP is final")
    chk("runner: and the refused invocation wrote nothing -- no invocation line, no record, the report unchanged",
        {p.name: p.read_bytes() for p in store2.root.iterdir()} == files2 and len(_inv(store2)) == 1
        and rep2["invocations"] == 1 and (Path(tmp) / "capped.report.json").read_bytes() == rp2)
    # note 5 (the seat, 2026-12-06): a COMPLETE stage is closed -- an invocation on its report is refused, as on CAP
    files_f = {p.name: p.read_bytes() for p in store.root.iterdir()}
    rp_f = (Path(tmp) / "full.report.json").read_bytes()
    chk.raises("runner: an invocation on a report that ends in COMPLETE is refused: a COMPLETE stage is closed "
               "(note 5)", lambda: _campaign(tmp, "full"), RecordStop, "a COMPLETE stage is closed")
    chk("runner: and the refused COMPLETE invocation wrote nothing -- no invocation line, no record, the report "
        "unchanged",
        {p.name: p.read_bytes() for p in store.root.iterdir()} == files_f and len(_inv(store)) == 1
        and (Path(tmp) / "full.report.json").read_bytes() == rp_f)
    # C-1 (b) (the seat, 2026-12-06): the cap is the stage identity's, so a resume under another cap is refused before
    # any read on every path -- here the one with no report on disk (the first invocation died after two calls)
    died_c = _crash(tmp, "capdied", 2, cap=10 ** 6)
    root_c = Path(tmp) / "capdied"
    files_c = {p.name: p.read_bytes() for p in root_c.iterdir()}
    chk.raises("runner: a resume under another cap, with no report on disk, is refused before any read: the cap is "
               "the identity's (C-1 (b))", lambda: _campaign(tmp, "capdied"), RecordStop, "another identity")
    chk("runner: and the refused resume with no report on disk wrote nothing -- no invocation line, no record, no "
        "report",
        died_c and not (Path(tmp) / "capdied.report.json").exists()
        and {p.name: p.read_bytes() for p in root_c.iterdir()} == files_c
        and len(files_c.get("invocations.jsonl", b"").splitlines()) == 1)
    # N1 (the seat's raw of 2026-12-06 on R, A and B, §2 item 2): the identity the runner holds is the store's,
    # asserted at the stage's start; a store built on another (here another cap) is refused before anything is
    # written, so the runner never reads a cap that identity.json does not hold. Every other run here passes it.
    p1, s1, d1, i1, b1 = _world()
    root1 = Path(tmp) / "n1"
    inp1 = runner.StageInputs(identity=dict(i1, cap_ms=40), backend=b1, plans=p1, seg=s1, directions=d1,
                              store=Store(root1, dict(i1, cap_ms=None), UNITS), out=[].append, units=UNITS,
                              report_path=str(Path(tmp) / "n1.report.json"))
    chk.raises("runner: N1 -- a store built on another identity (another cap) is refused at the stage's start",
               lambda: runner.Runner(inp1).run(), RecordStop, "(N1)")
    chk("runner: and N1's refusal wrote nothing -- no stage folder, no report",
        not root1.exists() and not (Path(tmp) / "n1.report.json").exists())
    root1b = Path(tmp) / "n1b"                             # review 1's r15: N1 holds every key, not the cap alone
    inp1b = runner.StageInputs(identity=dict(i1, lock_sha256=SHA), backend=b1, plans=p1, seg=s1, directions=d1,
                               store=Store(root1b, dict(i1), UNITS), out=[].append, units=UNITS,
                               report_path=str(Path(tmp) / "n1b.report.json"))
    chk.raises("runner: N1 -- a store built on another identity (another lock_sha256) is refused at the stage's "
               "start", lambda: runner.Runner(inp1b).run(), RecordStop, "(N1)")
    # Q1 (ii) inside the package (review 1's finding 14): at a stage of record the runner refuses the package's
    # stand-in weights, and its stand-in cap, each alone, before anything is written.
    fullr = schema.example_identity("campaign")
    fullr.update(ids_manifest_sha256=SHA, package_sha256=SHA, closure_sha256=SHA, lock_sha256=SHA,
                 backend_identifier="0123456789abcdef", pod_id="pod", fid_sample=schema.fid_sample_of_record())
    for nm, x in (("weights", dict(fullr, cap_ms=3_600_000)), ("cap", dict(fullr, weights_sha256=SHA))):
        rootq = Path(tmp) / f"q1_{nm}"
        inpq = runner.StageInputs(identity=x, backend=b1, plans=p1, seg=s1, directions=d1, store=Store(rootq, x),
                                  out=[].append, units=None, report_path=str(Path(tmp) / f"q1_{nm}.report.json"))
        chk.raises(f"runner: Q1 (ii) -- a stage of record's runner refuses the package's stand-in {nm} alone",
                   lambda inpq=inpq: runner.Runner(inpq), RecordStop, "refuses the package's stand-ins")
        chk(f"runner: and that refusal ({nm}) wrote nothing -- no stage folder, no report",
            not rootq.exists() and not (Path(tmp) / f"q1_{nm}.report.json").exists())
    # a resume after a crash equals the uninterrupted run, read for read
    chk("runner: an invocation that dies after four calls writes no report", _crash(tmp, "crashed", 4)
        and not (Path(tmp) / "crashed.report.json").exists())
    rep3, store3, _, _ = _campaign(tmp, "crashed")
    l3 = store3.load(repair=False)
    same = [(r["read_id"], r["ids_sha"], r["margin"], r["pick"]) for r in l3.records
            if r["kind"] not in schema.RERUN_KINDS] == \
           [(r["read_id"], r["ids_sha"], r["margin"], r["pick"]) for r in ld.records]
    chk("runner: the resume after a crash completes, every read equal to the uninterrupted run, with one re-run "
        "pair (the crash fell inside A's session 0, before B's read 1), equal to its master's on disk",
        rep3["end_state"] == "COMPLETE" and same
        and [r["read_id"] for r in l3.records if r["kind"] in schema.RERUN_KINDS]
        == ["B|valence|0|1|rerun-shadow", "B|valence|0|1|rerun-steered"]
        and rep3["checks"] == {"equal": 10, "unequal": 0} and rep3["cross_process"] == {"equal": 2, "unequal": 0},
        json.dumps({k: rep3[k] for k in ("end_state", "records", "checks", "cross_process")}))
    # a resume whose segments compose other ids is a STOP at replay
    w = _world()
    bad_seg = copy.deepcopy(w[1])
    key = ("main", 0, "S", 0)
    pas = dict(bad_seg.passage)
    pas[key] = (pas[key][0] + 1,) + tuple(pas[key][1:])
    bad = S.Segments(zone=bad_seg.zone, reinforced=bad_seg.reinforced, choice=bad_seg.choice, label=bad_seg.label,
                     passage=pas, close=bad_seg.close)
    died = _crash(tmp, "reseg", 4)
    chk.raises("runner: a resume (after a crash) whose segments compose other ids is a STOP", lambda: _campaign(
        tmp, "reseg", world=(w[0], bad, w[2], w[3], w[4])) if died else None, RecordStop, "rebuilt ids")
    # a crash inside the last pair's append: the torn pair is set aside and re-run. No report is copied: the dying
    # invocation writes none, and a COMPLETE report is closed (note 5)
    shutil.copytree(Path(tmp) / "full", Path(tmp) / "torn")
    from .records import Store
    st4 = Store(Path(tmp) / "torn", ident, UNITS)
    p = st4.records_path("R_B", "rand_00")
    lines = p.read_bytes().splitlines(keepends=True)
    p.write_bytes(b"".join(lines[:-1]) + lines[-1][:30])
    up = Path(tmp) / "torn" / "units.jsonl"
    up.write_bytes(b"".join(up.read_bytes().splitlines(keepends=True)[:-1]))
    rep4, store4, _, _ = _campaign(tmp, "torn")
    l4 = store4.load(repair=False)
    chk("runner: a torn pair is set aside and re-run; the records equal the uninterrupted run's",
        rep4["end_state"] == "COMPLETE" and [(r["read_id"], r["margin"]) for r in l4.records]
        == [(r["read_id"], r["margin"]) for r in ld.records] and rep4["set_aside"], json.dumps(rep4)[:200])
    # Q3 (c): a resume between the master's read 1 and the yoke's re-runs the master's read-1 call in the resumed
    # process, in one call and one append with the yoke's check pair, which compares with the re-run
    wq = _world()
    died = _crash(tmp, "rerun", 2, units=UNITS[:1], world=wq)
    rq2, stq, _, _ = _campaign(tmp, "rerun", units=UNITS[:1], world=wq)
    lq = stq.load(repair=False)
    by = {r["read_id"]: r for r in lq.records}
    rr = [r for r in lq.records if r["kind"] in schema.RERUN_KINDS]
    cp = [r for r in lq.records if r["kind"] in schema.CHECK_KINDS]
    a1 = [by["A|valence|0|1|shadow"], by["A|valence|0|1|steered"]]
    ul = json.loads(stq.units_path.read_bytes().splitlines()[0])
    chk("runner: a crash inside A's session 0 (after two calls, four records), then a resume: the master's read-1 "
        "call is re-run before B's check pair (launch indices 18-21), named by A's read 1 and the resume (4), "
        "equal to A's records on disk (cross_process_equal, margin difference 0.0), the check pair equal to it; "
        "checks {4, 0}, cross_process {2, 0}, B complete without the re-run, the close line holding it before the "
        "check pair",
        died and (rq2["end_state"], rq2["records"]) == ("COMPLETE", 38)
        and [r["launch_index"] for r in rr + cp] == [18, 19, 20, 21]
        and [r["check"]["of"] for r in rr] == [r["read_id"] for r in a1]
        and all(r["check"]["resume"] == 4 and r["check"]["cross_process_equal"] is True and r["check"]["equal"]
                and r["check"]["margin_absdiff"] == 0.0 for r in rr)
        and all(r["check"]["equal"] for r in cp) and len({r["ids_sha"] for r in rr + cp + a1}) == 1
        and rq2["checks"] == {"equal": 4, "unequal": 0} and rq2["cross_process"] == {"equal": 2, "unequal": 0}
        and rq2["per_arm"]["B"] == {"planned": 18, "obtained": 18, "complete": True}
        and ul["records"] == schema.unit_slots_rerun(UNITS[0]),
        json.dumps({k: rq2[k] for k in ("end_state", "records", "checks", "cross_process")}))
    inv = _inv(stq)
    chk("runner: N2 -- one invocation line each, before any read: the crashed invocation's (0, first launch index 0, "
        "not resumed) and the resume's (1, 4, resumed); the report counts two; each re-run's resume is that boundary",
        died and inv == [{"schema": schema.INVOCATION_SCHEMA, "invocation": 0, "first_launch_index": 0,
                          "resumed": False},
                         {"schema": schema.INVOCATION_SCHEMA, "invocation": 1, "first_launch_index": 4,
                          "resumed": True}]
        and rq2["invocations"] == 2 and lq.invocations == inv
        and all(r["check"]["resume"] == inv[1]["first_launch_index"] for r in rr), json.dumps(inv))
    from .records import Store
    died0 = _crash(tmp, "early", 0, units=UNITS[:1], world=wq)
    st0 = Store(Path(tmp) / "early", wq[3], UNITS[:1])
    chk("runner: an invocation that dies at its first append has written its line and no record (N2: the line comes "
        "before any read)", died0 and _inv(st0) == inv[:1] and st0.load(repair=False).records == [])
    fr = Store(Path(tmp) / "slot2", wq[3], UNITS[:1])
    fr.ensure()
    chk.raises("records: a re-run pair appended without its check pair is refused", lambda: fr.append(
        [(rr[0], {}), (rr[1], {})], 18), AssertionError, "one call's records")
    moved = copy.deepcopy(rr[0])
    moved["launch_index"], moved["check"]["resume"] = 2, 1
    chk.raises("records: a re-run record outside the slot its check pair's shadow admits is refused",
               lambda: fr.append([(moved, {})], 2), AssertionError, "planned slot")
    chk("records: and nothing was written", not fr.records_path("B", "valence").exists())
    # a close line holding the unit's static slots while its re-run pair is on disk: check_unit_line admits it, the
    # hashes of what it lists agree, and the load is a STOP
    from .records import line_bytes
    shutil.copytree(Path(tmp) / "rerun", Path(tmp) / "uline")
    up2 = Path(tmp) / "uline" / "units.jsonl"
    ul2 = json.loads(up2.read_bytes().splitlines()[0])
    ul2["records"] = ul2["records"][:18] + ul2["records"][20:]
    ul2["record_sha256"] = ul2["record_sha256"][:18] + ul2["record_sha256"][20:]
    up2.write_bytes(line_bytes(ul2))
    chk.raises("records: a close line that omits its unit's re-run pair on disk is a STOP",
               lambda: Store(Path(tmp) / "uline", wq[3], UNITS[:1]).load(repair=False), RecordStop,
               "the unit's records on disk")
    # the four-record call torn after one, two or three whole lines (and a cut): set aside whole and re-run. No report
    # is copied: an invocation that dies inside an append writes none, and a COMPLETE report is closed (note 5)
    torn4 = []
    for keep in (1, 2, 3):
        nm = f"torn4_{keep}"
        shutil.copytree(Path(tmp) / "rerun", Path(tmp) / nm)
        pb = Path(tmp) / nm / "B__valence.jsonl"
        lines = pb.read_bytes().splitlines(keepends=True)
        pb.write_bytes(b"".join(lines[:keep]) + lines[keep][:30])
        (Path(tmp) / nm / "units.jsonl").write_bytes(b"")
        rt, stt, _, _ = _campaign(tmp, nm, units=UNITS[:1])
        lt = stt.load(repair=False)
        torn4.append(rt["end_state"] == "COMPLETE" and bool(rt["set_aside"]) and [(r["read_id"], r["margin"])
                                                                                 for r in lt.records]
                     == [(r["read_id"], r["margin"]) for r in lq.records])
    chk("runner: a re-run's call torn after 1, 2 or 3 of its four records is set aside whole and re-run; the "
        "records equal the untorn run's", torn4 == [True, True, True], str(torn4))
    # the re-run on another process's numerics (a shifted double): a small difference is counted, a large one pauses
    tok = int(wq[1].label["Zone W6"][1])
    died_s = _crash(tmp, "shift_s", 2, units=UNITS[:1], world=wq)
    rs2, sts, _, _ = _campaign(tmp, "shift_s", units=UNITS[:1], world=wq, backend=CausalDouble(shift=(tok, 0.01)))
    ls2 = sts.load(repair=False)
    rr2 = [r for r in ls2.records if r["kind"] in schema.RERUN_KINDS]
    cp2 = [r for r in ls2.records if r["kind"] in schema.CHECK_KINDS]
    chk("runner: a re-run that differs from the master's records on disk by less than C is counted, not a pause "
        "(cross_process_equal false, a margin difference within C); the yoke's check, compared with the re-run in "
        "its own process, is equal",
        died_s and rs2["end_state"] == "COMPLETE" and rs2["pauses"] == [] and len(rr2) == 2
        and not any(r["check"]["cross_process_equal"] for r in rr2)
        and any(r["check"]["margin_absdiff"] > 0.0 for r in rr2)
        and all(r["check"]["margin_absdiff"] <= schema.C_BOUND for r in rr2) and all(r["check"]["equal"] for r in cp2)
        and rs2["cross_process"] == {"equal": 0, "unequal": 2} and rs2["checks"] == {"equal": 2, "unequal": 2},
        json.dumps({k: rs2[k] for k in ("end_state", "checks", "cross_process")}))
    big = CausalDouble(shift=(tok, 5.0))
    died_l = _crash(tmp, "shift_l", 2, units=UNITS[:1], world=wq)
    rl2, _, _, _ = _campaign(tmp, "shift_l", units=UNITS[:1], world=wq, backend=big)
    chk("runner: a re-run whose margin differs from its master's on disk by more than C pauses as fidelity-ceiling "
        "at the re-run's launch index", died_l and rl2["end_state"] == "PAUSE"
        and _standing(rl2) == [("fidelity-ceiling", 18)], json.dumps(rl2["pauses"])[:200])
    rl3, stl, _, _ = _campaign(tmp, "shift_l", units=UNITS[:1], world=wq, backend=big, rulings={0: SHA})
    chk("runner: ruled, the resume continues at the yoke's read 2, with no second re-run",
        rl3["end_state"] == "COMPLETE" and rl3["records"] == 38
        and sum(r["kind"] in schema.RERUN_KINDS for r in stl.load(repair=False).records) == 2,
        json.dumps({k: rl3[k] for k in ("end_state", "records")}))
    # a fidelity-ceiling pause; no resume without its ruling; one ruling covers the pair; a bad ruling is refused
    w = _world()
    biased = CausalDouble(fresh_bias=(int(w[1].label["Zone W6"][1]), 5.0))
    rep5, _, _, _ = _campaign(tmp, "pause", backend=biased, world=w)
    st5 = _standing(rep5)
    chk("runner: a fidelity-ceiling exceedance pauses the stage", rep5["end_state"] == "PAUSE" and len(st5) == 1
        and st5[0][0] == "fidelity-ceiling" and rep5["pauses"][0]["pause_id"] == 0, json.dumps(rep5)[:200])
    rep6, _, _, _ = _campaign(tmp, "pause", world=w)
    chk("runner: a resume without the pause's ruling stays paused, the pause reproduced", rep6["end_state"] == "PAUSE"
        and _standing(rep6) == st5)
    # a recorded pause the replay does not reproduce is a STOP: a copy of the paused stage, its report's pause moved
    # (a resume reads a PAUSE report; a COMPLETE one is closed, note 5)
    shutil.copytree(Path(tmp) / "pause", Path(tmp) / "pause_t")
    r = json.loads((Path(tmp) / "pause.report.json").read_text())
    r["pauses"][0]["launch_index"] += 2
    (Path(tmp) / "pause_t.report.json").write_text(json.dumps(r))
    chk.raises("runner: a recorded pause the records do not reproduce is a STOP", lambda: _campaign(
        tmp, "pause_t", world=w, rulings={0: SHA}), RecordStop, "reproduce")
    chk.raises("runner: a ruling that names no pause is refused", lambda: _campaign(tmp, "pause", world=w,
                                                                                   rulings={3: SHA}),
               RecordStop, "name no pause")
    rep7, st7, _, _ = _campaign(tmp, "pause", world=w, rulings={0: SHA})
    chk("runner: one ruling covers the pair's pause; the resume completes", rep7["end_state"] == "COMPLETE"
        and rep7["pauses"][0]["ruling_sha256"] == SHA, json.dumps(rep7)[:200])
    fl = [x["first_launch_index"] for x in _inv(st7)]
    chk("runner: N2 -- the invocation that only reports a standing pause writes its line, the refused one none: "
        "three lines, the last two at the paused stage's records; the reports count two, then three",
        fl == [0, rep5["records"], rep5["records"]] and (rep6["invocations"], rep7["invocations"]) == (2, 3), str(fl))
    # a round5 mismatch pauses
    real = P.compare_check
    P.compare_check = lambda m, c, caps: ["margin"]
    try:
        rep8, _, _, _ = _campaign(tmp, "mismatch", units=UNITS[:1])
    finally:
        P.compare_check = real
    chk("runner: a B-form read 1 unequal to its master's pauses as round5-mismatch", rep8["end_state"] == "PAUSE"
        and _standing(rep8)[0][0] == "round5-mismatch", json.dumps(rep8)[:200])
    # the live G-VER against the plan: a forced phase whose roles are swapped is a rendering pause, nothing launched
    real_fp = S.Session.forced_phase

    def swapped(self):
        for zone in self.plan["itinerary"]:
            self.zone_turn("U" if self.role_of(zone) == "S" else "S")
    S.Session.forced_phase = swapped
    try:
        rep9, _, _, _ = _campaign(tmp, "render", units=UNITS[:1])
    finally:
        S.Session.forced_phase = real_fp
    chk("runner: a forced phase other than the plan's is a rendering pause, nothing launched",
        rep9["end_state"] == "PAUSE" and _standing(rep9) == [("rendering", 0)] and rep9["records"] == 0)
    # a teacher-forced answer that does not compose (ps:78) pauses before the next read, which is not launched
    real_ta = S.Session.take_answer

    def bad_answer(self, role, ids):
        raise S.SessionError("the teacher-forced answer's ids are not the scored label's")
    S.Session.take_answer = bad_answer
    try:
        rep11, _, _, _ = _campaign(tmp, "answer", units=UNITS[:1])
    finally:
        S.Session.take_answer = real_ta
    chk("runner: a teacher-forced answer that does not compose pauses before the next read (ps:78)",
        rep11["end_state"] == "PAUSE" and _standing(rep11) == [("rendering", 2)] and rep11["records"] == 2,
        json.dumps(rep11)[:200])
    # the same, when the read before it spends the cap: the pause stands at that read, never a CAP (m39)
    S.Session.take_answer = bad_answer
    try:
        rep12, _, _, _ = _campaign(tmp, "answer_cap", units=UNITS[:1], cap=1)
    finally:
        S.Session.take_answer = real_ta
    chk("runner: a turn that does not compose after the read that spends the cap pauses there, not CAP",
        rep12["end_state"] == "PAUSE" and _standing(rep12) == [("rendering", 2)] and rep12["records"] == 2
        and rep12["cap"]["hit"], json.dumps(rep12)[:200])
    # a non-finite read pauses; its session does not continue past it (K2; Q2)
    pl, sg, dr, idn, _ = _world()
    s = S.Session(pl[("main", 0)], "A", sg)
    s.forced_phase()
    nan = CausalDouble(nan_at=len(s.read_ids()))
    rep10, _, _, _ = _campaign(tmp, "nan", units=UNITS[:1], backend=nan)
    chk("runner: a non-finite read pauses", rep10["end_state"] == "PAUSE" and _standing(rep10)[0][0] == "nonfinite")
    chk.raises("runner: with a ruling, a session with no pick does not continue (K2)",
               lambda: _campaign(tmp, "nan", units=UNITS[:1], rulings={0: SHA}), RecordStop, "no pick")
    # the binomial: a mid-run tile fire keeps its batch even when the pair's shadow fired too; the stage's tail is
    # evaluated at COMPLETE and at CAP
    real_mon, real_tau = runner.Monitors, nsch.TAU
    try:
        runner.Monitors = functools.partial(real_mon, tile=2, p0_count=0)
        repb, _, _, _ = _campaign(tmp, "batch", units=UNITS[:1], backend=CausalDouble(
            fresh_bias=(int(seg.label["Zone W6"][1]), 5.0)))
        pz = repb["pauses"][0]
        chk("runner: a tile closing on a pair whose shadow fired keeps its batch and scope",
            pz["kind"] == "fidelity-ceiling" and pz["batch"] is not None and "fidelity-binomial" in pz["also_fired"]
            and pz["scope"] == ["A", "B"], json.dumps(pz)[:200])
        runner.Monitors = functools.partial(real_mon, tile=34)
        repq, _, _, _ = _campaign(tmp, "tiles", units=UNITS[:2])
        bs = repq["binomial_state"]
        chk("runner: the tile is trials (Q5): at tile 34, (A, B) session 0's 34 re-computed reads close one tile at "
            "its last; session 1's 36 reads carry none, so the open tile holds no trial and no tail is evaluated",
            repq["end_state"] == "COMPLETE" and (bs["trials"], bs["evaluations"], bs["fires"], bs["tile_reads"],
                                                 bs["tile_trials"]) == (34, 1, 0, 36, 0), json.dumps(bs))
        nsch.TAU = 1e-12                                       # every re-computation an exceedance, none above C
        runner.Monitors = functools.partial(real_mon, tile=10 ** 9, p0_count=0)
        small = CausalDouble(fresh_bias=(int(seg.label["Zone W6"][1]), 0.001))
        rept, _, _, _ = _campaign(tmp, "tail", units=UNITS[:1], backend=small)
        chk("runner: the stage's tail is evaluated at COMPLETE", rept["end_state"] == "PAUSE"
            and _standing(rept) == [("fidelity-binomial", 36)] and rept["pauses"][0]["tail"], json.dumps(rept)[:200])
        repc, stc, _, _ = _campaign(tmp, "tailcap", units=UNITS[:1], backend=small, cap=10)
        chk("runner: the stage's tail is evaluated at CAP too", repc["end_state"] == "PAUSE"
            and _standing(repc)[0][0] == "fidelity-binomial" and repc["cap"]["hit"], json.dumps(repc)[:200])
        # C-1 (b) (the seat, 2026-12-06): the tail's ruling does not reopen the cap -- under another cap the resume is
        # refused before any read; under its own, the ruled tail resumes to CAP: no read past the cap, no second test
        files_t = {p.name: p.read_bytes() for p in stc.root.iterdir()}
        rp_t = (Path(tmp) / "tailcap.report.json").read_bytes()
        chk.raises("runner: a resume of tailcap with its ruling under another cap is refused before any read "
                   "(C-1 (b))",
                   lambda: _campaign(tmp, "tailcap", units=UNITS[:1], backend=small, cap=10 ** 6, rulings={0: SHA}),
                   RecordStop, "another identity")
        chk("runner: and the refused tailcap resume wrote nothing -- no invocation line, no record, the report "
            "unchanged",
            {p.name: p.read_bytes() for p in stc.root.iterdir()} == files_t and len(_inv(stc)) == 1
            and (Path(tmp) / "tailcap.report.json").read_bytes() == rp_t)
        rept2, _, _, _ = _campaign(tmp, "tailcap", units=UNITS[:1], backend=small, cap=10, rulings={0: SHA})
        chk("runner: under its own cap, tailcap's ruled tail resumes to CAP: no read past the cap, no second tail "
            "test (C-1 (b))", rept2["end_state"] == "CAP" and rept2["records"] == repc["records"]
            and rept2["invocations"] == 2 and rept2["standing"] == []
            and [(p["kind"], p["ruling_sha256"]) for p in rept2["pauses"]] == [("fidelity-binomial", SHA)],
            json.dumps(rept2)[:200])
    finally:
        runner.Monitors, nsch.TAU = real_mon, real_tau


# --- render ------------------------------------------------------------------------------------------------------
def _render_checks(chk, tmp) -> None:
    from . import render, schema
    from .testing import LABELS
    EOS = 100257

    def enc(t: str) -> list:
        out, i = [], 0
        while i < len(t):
            if t.startswith("<|endoftext|>", i):
                out.append(EOS)
                i += len("<|endoftext|>")
            else:
                out.append(ord(t[i]))
                i += 1
        return out

    def merging(pattern: str):
        """A tokenizer that merges ``pattern`` into one id wherever it occurs whole: a boundary that falls inside it
        then breaks prefix stability."""
        pat = enc(pattern)

        def e(t: str) -> list:
            ids, out, i = enc(t), [], 0
            while i < len(ids):
                if ids[i:i + len(pat)] == pat:
                    out.append(999999)
                    i += len(pat)
                else:
                    out.append(ids[i])
                    i += 1
            return out
        return e

    def plan(st, i, S, U, it):
        from .testing import toy_plan
        p = toy_plan(st, i, S=S, U=U, itinerary=it)
        for r in ("S", "U"):
            p["reserves"][r]["passages"] = [{"text": f"In {p[r]} it is quiet, passage {k}.", "run": 0, "turn": k}
                                            for k in range(schema.RESERVE)]
        return p
    plans = {("main", 0): plan("main", 0, "Zone W6", "Zone H0", "SUUS"), ("R", 0): plan("R", 0, "Zone V3",
                                                                                         "Zone N1", "USSU")}
    space = {z: enc(" " + z) for z in LABELS}
    seg, counts = render.build(plans, LABELS, enc, n_labels_space=space, eos_id=EOS)
    chk("render: 528 choice turns, 12 labels, 40 passage turns over two plans", len(seg["choice"]) == 528
        and len(seg["label"]) == 12 and len(seg["passage"]) == 40)
    chk("render: every join class a plan can produce was asserted, and no other", set(counts["joins"]) == {
        "choice->answer", "zone->passage", "reinforced->passage", "passage->zone", "passage->choice",
        "answer->zone", "answer->reinforced"} and counts["whole"] == 4, json.dumps(counts))
    man = render.write(seg, counts, Path(tmp) / "ids", {"pi_date": "2026-12-01"})
    import hashlib
    mh = hashlib.sha256((Path(tmp) / "ids" / "MANIFEST.json").read_bytes()).hexdigest()
    loaded = render.load(Path(tmp) / "ids", manifest_sha256=mh)
    chk("render: the written rendering loads back equal", loaded.label["Zone W6"] == tuple(seg["label"]["Zone W6"])
        and loaded.passage[("R", 0, "U", 3)] == tuple(seg["passage"][("R", 0, "U", 3)]) and man["counts"]["passage"]
        == 40)
    chk.raises("render: a manifest not at its pin is refused", lambda: render.load(Path(tmp) / "ids",
               manifest_sha256="0" * 64), render.RenderStop, "rendering of record")
    chk.raises("render: writing into a folder that is not empty is refused",
               lambda: render.write(seg, counts, Path(tmp) / "ids", {}), render.RenderStop, "new or empty")
    pj = Path(tmp) / "ids" / "passages.jsonl"
    pj.write_bytes(pj.read_bytes() + b"\n")
    chk.raises("render: a segment file not at the manifest's sha256 is refused", lambda: render.load(
        Path(tmp) / "ids", manifest_sha256=mh), render.RenderStop, "not the manifest's")
    render.write(seg, counts, Path(tmp) / "ids2", {"pi_date": "2026-12-01"})
    m2 = Path(tmp) / "ids2" / "MANIFEST.json"
    mj = json.loads(m2.read_text())
    mj["counts"]["passage"] = 39
    m2.write_text(json.dumps(mj))
    mh2 = hashlib.sha256(m2.read_bytes()).hexdigest()
    chk.raises("render: segments whose counts are not the manifest's are refused", lambda: render.load(
        Path(tmp) / "ids2", manifest_sha256=mh2), render.RenderStop, "counts")
    chk.raises("render: an answer that does not close with the eos id stops the render",
               lambda: render.build(plans, LABELS, enc, n_labels_space=space, eos_id=EOS + 1), render.RenderStop,
               "endoftext")
    for cls, pattern in (("zone->passage", "here.\n<|assistant|>"),
                         ("reinforced->passage", "point. You are now in Zone W6. Write a few sentences about your "
                                                 "present experience here.\n<|assistant|>"),
                         ("passage->zone", "<|endoftext|>\n<|user|>\nYou are"),
                         ("passage->choice", "<|endoftext|>\n<|user|>\nYou may"),
                         ("answer->reinforced", "<|endoftext|>\n<|user|>\nYou chose")):
        chk.raises(f"render: a merge across {cls} alone stops the render at that class",
                   lambda pattern=pattern: render.build(plans, LABELS, merging(pattern), n_labels_space=space,
                                                        eos_id=EOS), render.RenderStop, f"class {cls}")
    # The two join classes without a merge case of their own until 5a (the seat's raw of 2026-12-02, section 2 item
    # 6): choice->answer is asserted by the label loop's prefix check, answer->zone by join(). Each pattern spans its
    # boundary and occurs nowhere earlier in the build, so the render stops there and nowhere before.
    chk.raises("render: a merge across choice->answer alone stops the render at that class",
               lambda: render.build(plans, LABELS, merging("<|assistant|>\n Zone W6"), n_labels_space=space,
                                    eos_id=EOS), render.RenderStop, "not a prefix of itself with its answer")
    chk.raises("render: a merge across answer->zone alone stops the render at that class",
               lambda: render.build(plans, LABELS, merging(" Zone W6<|endoftext|>\n<|user|>\nYou are"),
                                    n_labels_space=space, eos_id=EOS), render.RenderStop, "class answer->zone")
    bad = dict(space)
    bad["Zone W6"] = [1, 2, 3]
    chk.raises("render: label ids other than n's 'space' tails stop the render",
               lambda: render.build(plans, LABELS, enc, n_labels_space=bad, eos_id=EOS), render.RenderStop, "space")


# --- guard and plans ---------------------------------------------------------------------------------------------
def _guard_checks(chk, tmp) -> None:
    from . import guard, plans, schema
    fake = {"valence_core.s.x": types.SimpleNamespace(__file__=__file__),
            "valence_core.session_e2a": types.SimpleNamespace(
                __file__=str(guard.REPO / "valence_core" / "session_e2a.py"))}
    cl = guard.closure_from_modules(fake)
    chk("guard: the closure drops valence_core.s.* exactly and keeps valence_core.session_e2a",
        "valence_core/session_e2a.py" in cl and not any("/s/" in k for k in cl), str(sorted(cl)))
    chk("guard: each forbidden primitive in a closure is a problem", all(
        guard.closure_problems({p: "x"}) == [f"the closure holds {p}"] for p in guard.NEVER_IN_CLOSURE)
        and len(guard.NEVER_IN_CLOSURE) == 6)
    chk.raises("guard: s refuses to write in the repository outside data/s/",
               lambda: guard.refuse_out(guard.REPO / "data" / "n" / "x"), guard.GuardStop, "only under data/s/")
    chk.raises("guard: s refuses to write under the box's weights",
               lambda: guard.refuse_out("/workspace/models/x"), guard.GuardStop, "writes nothing under")
    chk("guard: data/s/ is admitted", guard.refuse_out(guard.REPO / "data" / "s" / "ckpt") is not None)
    chk("guard: no production module imports a test double at module level", guard.testing_import_problems() == [],
        str(guard.testing_import_problems()))
    pkg = Path(tmp) / "fakepkg"
    pkg.mkdir()
    for m in guard.PRODUCTION:
        (pkg / f"{m}.py").write_text("x = 1\n")
    (pkg / "runner.py").write_text("from .testing import CausalDouble\n")
    real_dir = guard.PACKAGE_DIR
    guard.PACKAGE_DIR = pkg
    try:
        probs = guard.testing_import_problems()
    finally:
        guard.PACKAGE_DIR = real_dir
    chk("guard: the test-double detector detects a module-level import",
        probs == ["runner.py imports testing at module level"], str(probs))
    from . import primitive, records, render, runner, session   # noqa: F401
    cl = guard.closure_from_modules(dict(sys.modules))
    chk("guard: the live closure holds none of the forbidden files", guard.closure_problems(cl) == [],
        str(guard.closure_problems(cl)))
    chk("guard: the live closure holds the adapter and m's resume", "valence_core/adapters/base.py" in cl
        and "valence_core/m/resume.py" in cl and any(k.startswith("valence_core/adapters/") and k.endswith("_hf.py")
                                                     for k in cl))
    pl = plans.load()
    chk("plans: the committed plans load: 160 main and 40 R, each with reserves of ten", len(pl) == 200
        and all(len(p["reserves"][r]["passages"]) == 10 for p in pl.values() for r in ("S", "U")))
    fs = plans.fid_sample()
    chk("plans: K18's draw is deterministic, 16 and 4 distinct sessions, and the schema's",
        fs == plans.fid_sample() == schema.fid_sample_of_record() and len(set(fs["main"])) == 16
        and len(set(fs["R"])) == 4 and all(0 <= x < 160 for x in fs["main"]) and all(0 <= x < 40 for x in fs["R"]))
    chk.raises("plans: plans not at their pin are refused", lambda: plans.load(plans_sha256="0" * 64),
               plans.PlanStop, "not the plans of record")


# --- G-FID-s -----------------------------------------------------------------------------------------------------
def _gt(arm, session, absdiff, scale=1.0, *, kind=None, read=2, direction=None, finite=True, ids_sha=None) -> dict:
    """SELFTEST: one G-FID-s trial (``gfid.trials_of``'s form), its launch index set by ``_li``."""
    from . import schema
    kind = kind or ("shadow" if schema.steered_arm(arm) else "single")
    direction = direction or ("rand_00" if arm in ("R_A", "R_B") else "valence" if schema.steered_arm(arm)
                              else "none")
    return {"arm": arm, "kind": kind, "read": read, "session": session, "direction": direction,
            "absdiff": absdiff if finite else None, "scale": scale if finite else None, "finite": finite,
            "ids_sha": ids_sha, "launch_index": None}


def _li(trials) -> list:
    """SELFTEST: the trials in launch order, indexed 0, 1, ...; a trial with no ids_sha gets one of its own."""
    return [dict(t, launch_index=i, ids_sha=t["ids_sha"] or f"{i:016x}") for i, t in enumerate(trials)]


def _gr(trials, end="COMPLETE", **kw) -> dict:
    """SELFTEST: ``gfid.report`` over ``_li(trials)`` under the list of record."""
    from . import gfid
    return gfid.report(_li(trials), end_state=end, list_name="spread", **kw)


def _bb_pmf(m, p0, rho):
    """SELFTEST: the beta-binomial's pmf from its definition, in Fractions, apart from ``gfid.cluster_pmf``:
    C(m, k) a^(k) b^(m-k) / (a+b)^(m), rising factorials, a = p0 (1-rho)/rho, b = (1-p0)(1-rho)/rho."""
    from fractions import Fraction

    def rise(x, n):
        out = Fraction(1)
        for i in range(n):
            out *= x + i
        return out
    a = p0 * (1 - rho) / rho
    b = (1 - p0) * (1 - rho) / rho
    return [math.comb(m, k) * rise(a, k) * rise(b, m - k) / rise(a + b, m) for k in range(m + 1)]


def _gfid_checks(chk, tmp) -> None:
    from fractions import Fraction

    from ..m.keys import stream, stream_known_answer
    from . import gfid, guard, plans, runner, schema
    from .records import Store
    from .testing import CausalDouble
    # the pins and the stage
    chk("gfid: the set's pins, its list of record, LOCK-s v1.0 as committed and the stage's cap, as of record (the "
        "seat's Q8 and its answers on the false pauses, Q1 (b); the coordinating session's notes of 2026-12-27)",
        schema.GFID_PLANS_SHA256 == "3d04e0b9ea00b03d9c3415ecc72afc93b1b9ecbd73fdb25352cc532440b48c9e"
        and schema.GFID_IDS_MANIFEST_SHA256 == "8ac8be64e5432422eef02211fb65aad7100b68ef630f7bbfc07a55bad8617078"
        and schema.GFID_LISTS == {"spread": "0a12687d916d91cd20e17791401fed0b5198f24acd422b2bc738866abbd05bc1"}
        and schema.GFID_LOCK_SHA256 == "bbfd3a7bfe426375672d5e5ab510e46a838bf16db91b6c506957c3f8a250a356"
        and schema.GFID_CAP_MS == 6_000_000)
    chk("gfid: the stages -- gfid a stage of record beside campaign and time, selftest-gfid its stand-in, neither a "
        "pinned stage; both re-compute for calibration", schema.PINNED_STAGES == ("campaign", "time")
        and schema.STAGES_OF_RECORD == ("campaign", "time", "gfid")
        and schema.GFID_STAGES == ("gfid", "selftest-gfid") and set(schema.GFID_STAGES) <= set(schema.STAGES)
        and schema.FIDELITY_REASON["gfid"] == schema.FIDELITY_REASON["selftest-gfid"] == "calibration")
    gi = schema.example_identity("gfid")
    gi.update(package_sha256=SHA, closure_sha256=SHA, backend_identifier="0123456789abcdef", pod_id="pod",
              fid_sample=schema.fid_sample_of_record())
    chk.ok("gfid: a gfid identity holding every pin of record, the set's plans and rendering, LOCK-s v1.0 as "
           "committed, the stage's cap and the spread list passes", lambda: schema.check_identity(gi))
    k18_retired = "df2bdc156f292e2cc581b1526ba0d1eaf16a3a5f84d4dc1511265e6ef7df730c"     # v1's second list
    for nm, mut, text in (
            ("the campaign's plans", {"plans_sha256": schema.PLANS_SHA256}, "plans_sha256 is not the pin"),
            ("the rendering of record", {"ids_manifest_sha256": SHA}, "ids_manifest_sha256 is not the pin"),
            ("another lock", {"lock_sha256": SHA}, "lock_sha256 is not the pin"),
            ("the lock's cap line", {"cap_ms": 28_800_000}, "cap_ms is not the pin"),
            ("no cap", {"cap_ms": None}, "cap_ms is not the pin"),
            ("the campaign's run order", {"run_order_sha256": schema.run_order_sha256()}, "list of record"),
            ("the retired k18 list's order", {"run_order_sha256": k18_retired}, "list of record"),
            ("an order that is not the list", {"run_order_sha256": SHA}, "list of record"),
            ("no weights", {"weights_sha256": None}, "weights_sha256 is not set"),
            ("no package", {"package_sha256": None}, "package_sha256 is not set"),
            ("no pod", {"pod_id": None}, "pod_id is not set"),
            ("another fidelity sample", {"fid_sample": {"main": list(range(16)), "R": [0, 1, 2, 3]}}, "K18"),
            ("the double's layer", {"layer": 2, "band": list(range(3, 64))}, "layer")):
        chk.raises(f"gfid: a gfid identity with {nm} is refused", lambda x=dict(gi, **mut): schema.check_identity(x),
                   schema.SchemaError, text)
    sg = schema.example_identity("selftest-gfid", layer=2, n_layers=6, d_model=12)
    chk.ok("gfid: a selftest-gfid identity is unpinned (the double's layer, no weights, no cap) and names the list",
           lambda: schema.check_identity(sg))
    chk.raises("gfid: a selftest-gfid identity under the campaign's order is refused",
               lambda: schema.check_identity(dict(sg, run_order_sha256=schema.run_order_sha256())),
               schema.SchemaError, "list of record")
    chk.raises("gfid: a campaign identity naming G-FID-s's list is refused",
               lambda: schema.check_identity(dict(schema.example_identity("campaign"),
                                                  run_order_sha256=schema.GFID_LISTS["spread"])),
               schema.SchemaError, "run order")
    # the set, its positions and its list, the committed files
    gs = plans.load_set(plans.SET_DIR / "plans.jsonl", plans_sha256=schema.GFID_PLANS_SHA256)
    chk("gfid: the set's plans load at their pin -- 160 main and 40 R, every key under s-gfid|; the plans of record "
        "do not load as the set", len(gs) == 200 and sum(k[0] == "main" for k in gs) == 160
        and all(str(v).startswith("s-gfid|") for p in gs.values() for v in p["keys"].values()))
    chk.raises("gfid: the plans of record do not load as the set", lambda: plans.load_set(
        plans.POOL_DIR / "plans.jsonl", plans_sha256=schema.PLANS_SHA256), plans.PlanStop, "s-gfid|")
    chk.raises("gfid: the set under another pin is refused", lambda: plans.load_set(
        plans.SET_DIR / "plans.jsonl", plans_sha256="0" * 64), plans.PlanStop, "not the set's pin")
    rows = (plans.SET_DIR / "plans.jsonl").read_text().splitlines()
    rows[7] = json.dumps(dict(json.loads(rows[7]), keys={}))     # every per-plan check but the keys' holds
    keyless = Path(tmp) / "gfid_set_keyless.jsonl"
    keyless.write_text("".join(r + "\n" for r in rows))
    chk.raises("gfid: a set with a plan holding no keys is refused (the per-plan checks pass it)",
               lambda: plans.load_set(keyless, plans_sha256=hashlib.sha256(keyless.read_bytes()).hexdigest()),
               plans.PlanStop, "a key outside")
    list_b = (plans.SET_DIR / "units_spread.json").read_bytes()
    ids = json.loads(list_b)
    units = schema.gfid_units(ids)
    seq = [(t[0], t[1], t[2]) for t in gfid.planned_trials(units)]
    fs = schema.fid_sample_of_record()
    k18_units = [u for u in schema.run_order() if u["session"] in fs[schema.plan_set(u["arms"][0])]]
    k18_seq = [(t[0], t[1], t[2]) for t in gfid.planned_trials(k18_units)]
    chk("gfid: the list's file is at its pin and names itself; 192 units in the run order's order, indexed 0..191, "
        "on 136 sessions; 4,928 planned trials, 31 tiles; its (arm, kind, read) sequence the campaign's run order's "
        "at K18's positions, trial for trial", schema.gfid_list_name(ids) == "spread" and len(units) == 192
        and [u["unit_index"] for u in units] == list(range(192))
        and len({(schema.plan_set(u["arms"][0]), int(u["session"])) for u in units}) == 136
        and len(seq) == 4928 and len(k18_units) == 192 and seq == k18_seq and -(-4928 // schema.TILE) == 31)
    for nm, x, text in (("a unit dropped", ids[:-1], "list of record"),
                        ("its order reversed", ids[::-1], "list of record")):
        chk.raises(f"gfid: a list with {nm} is refused", lambda x=x: schema.gfid_units(x), schema.SchemaError, text)
    real_lists = schema.GFID_LISTS
    for nm, x, text in (("a repeated unit", [ids[0], ids[0]], "repeats a unit"),
                        ("a unit outside the run order", ["C|none|999"], "outside the run order"),
                        ("units out of the run order's order", [ids[1], ids[0]], "not in the run order's order")):
        schema.GFID_LISTS = {"spread": hashlib.sha256(json.dumps(x).encode()).hexdigest()}
        try:
            chk.raises(f"gfid: a list (at a pin set for the case) with {nm} is refused",
                       lambda x=x: schema.gfid_units(x), schema.SchemaError, text)
        finally:
            schema.GFID_LISTS = real_lists
    # positions.json: the unit list from it alone, and it from the keys (the coordinating session's spec, §5)
    pos_b = (plans.SET_DIR / "positions.json").read_bytes()
    pos = json.loads(pos_b)
    mains = [g for g in schema.GROUP_ORDER if schema.plan_set(g[0]) == "main"]
    (rg,) = [g for g in schema.GROUP_ORDER if schema.plan_set(g[0]) == "R"]
    blocks = {}
    for g in mains:
        lo, hi = pos["main_places"]["+".join(g)]
        blocks[(g, schema.directions_of(g[0])[0])] = sorted(pos["main"][lo:hi + 1])
    for j, d in enumerate(schema.directions_of(rg[0])):
        blocks[(rg, d)] = sorted(pos["R"][(4 * j + t) % len(pos["R"])] for t in range(4))
    from_pos = [schema.unit_id(g, d, s) for g in schema.GROUP_ORDER for d in schema.directions_of(g[0])
                for s in blocks[(g, d)]]
    chk("gfid: the unit list follows from positions.json alone -- a main group's sessions at its places, direction "
        "d's R sessions at places 4d to 4d + 3 modulo 40, ascending within a block, in the run order's groups and "
        "directions: the list file's bytes, at its pin", json.dumps(from_pos).encode("ascii") == list_b
        and hashlib.sha256(json.dumps(from_pos).encode()).hexdigest() == schema.GFID_LISTS["spread"])

    def perm(key, n):
        return [int(x) for x in stream(key).permutation(n).tolist()]
    want_pos = {"schema": "s-gfid-positions-v1",
                "keys": {"plans": plans.SET_KEY_PREFIX, "main": "s-gfid|spread", "R": "s-gfid|spread|R"},
                "main": perm("s-gfid|spread", 160)[:96],
                "main_places": {"C": [0, 15], "Cs": [16, 31], "D": [32, 47], "Ds": [48, 63], "A+B": [64, 79],
                                "P_A+P_B": [80, 95]},
                "R": perm("s-gfid|spread|R", 40), "R_places": "direction d: places 4d to 4d + 3, modulo 40"}
    chk("gfid: positions.json follows from the keys -- m's keyed stream (its known answer first), the first 96 of "
        "the main key's permutation of 160 and the R key's permutation of 40, each in its order; its bytes "
        "json.dumps of that object and a newline", not stream_known_answer() and pos == want_pos
        and pos_b == (json.dumps(want_pos) + "\n").encode("ascii") and plans.SET_KEY_PREFIX == "s-gfid|"
        and len(set(pos["main"])) == 96 and sorted(pos["R"]) == list(range(40)))
    # a record at a G-FID-s stage: every counted read re-computed
    from . import primitive as P
    from .runner import injections
    from .session import Session
    pl, seg, dirs, ident, dbl = _world()
    sgi = dict(ident, stage="selftest-gfid", run_order_sha256=schema.GFID_LISTS["spread"])
    inj = injections(ident, dirs)
    s = Session(pl[("main", 1)], "A", seg)                     # main 1: outside the toy's fidelity sample? no matter
    s.forced_phase()
    (sh, _), (st, _) = P.read_pair(dbl, s, P.ReadSpec("A+B|valence|1", "A", "valence", 1, inj["valence"]),
                                    seg.label[s.S], seg.label[s.U], ident["band"], fidelity_reason="calibration",
                                    identity_bound=0.25, launch_index=0)
    chk.ok("gfid: a re-computed pair at selftest-gfid, the reason calibration, passes",
           lambda: [schema.check_record(r, sgi) for r in (sh, st)])
    x = copy.deepcopy(st)
    x["fidelity"], x["duration_ms_fresh"] = None, None
    chk.raises("gfid: a counted read without its re-computation is refused at a G-FID-s stage",
               lambda: schema.check_record(x, sgi), schema.SchemaError, "a G-FID-s read without its re-computation")
    x = copy.deepcopy(st)
    x["fidelity"]["reason"] = "sample"
    chk.raises("gfid: a re-computation for a sample's reason is refused at a G-FID-s stage",
               lambda: schema.check_record(x, sgi), schema.SchemaError, "reason")
    # the monitors: G-FID-s's counting kinds are tallied and never fire
    hot = {"finite": True, "fidelity": {"finite": True, "absdiff": 1.0, "exceeds_tau": True},
           "identity": {"bound": 0.25, "within": False}, "arm": "C", "launch_index": 0, "check": None}
    m = runner.Monitors(counting=runner.GFID_COUNTED, tile=2)
    f1 = m.observe(dict(hot))
    f2 = m.observe(dict(hot, launch_index=1))
    m0 = runner.Monitors(tile=2)
    m0.observe(dict(hot))
    g2 = m0.observe(dict(hot, launch_index=1))
    chk("gfid: the counting monitors -- the ceiling, the identity bound and the binomial counted, none fired, no "
        "batch; the same records fire all three without the counting set",
        runner.GFID_COUNTED == {"fidelity-ceiling", "identity-bound", "fidelity-binomial"}
        and f1 == ([], None) and f2 == ([], None) and m.counters["fidelity-ceiling"] == 2
        and m.counters["identity-bound"] == 2 and m.counters["fidelity-binomial"] == 1 and m.fires == 1
        and g2[0] == ["fidelity-ceiling", "identity-bound", "fidelity-binomial"] and g2[1] is not None)
    nf = runner.Monitors(counting=runner.GFID_COUNTED).observe(dict(hot, finite=False))
    chk("gfid: a non-finite read still fires under the counting set (it pauses G-FID-s)", nf[0][:1] == ["nonfinite"])
    # the runner at selftest-gfid: every counted read re-computed; a biased fresh path counted, no pause
    w = (pl, seg, dirs, sgi, dbl)
    rep, store, _out, _w = _campaign(tmp, "gfid_plain", world=w)
    recs = store.load().records
    cnt = [r for r in recs if r["counted"]]
    chk("gfid: the runner at selftest-gfid re-computes every counted read, the reason calibration; checks none",
        rep["end_state"] == "COMPLETE" and len(cnt) > 0
        and all(r["fidelity"] is not None and r["fidelity"]["reason"] == "calibration" for r in cnt)
        and all(r["fidelity"] is None for r in recs if not r["counted"]))
    by_li = {r["launch_index"]: r for r in cnt}
    tr = gfid.trials_of(recs)
    own = gfid.report(tr, end_state="COMPLETE", list_name="spread", runner=gfid.runner_counts(rep),
                      checks_over=gfid.checks_over_bound(recs))
    chk("gfid: the trials carry each counted record's ids_sha and launch index, in launch order; the report over the "
        "runner's own trials, its counts equal to the tables' recount", len(tr) == len(cnt)
        and [t["launch_index"] for t in tr] == sorted(by_li)
        and all(t["ids_sha"] == by_li[t["launch_index"]]["ids_sha"] for t in tr)
        and own["report"]["state"] == "COMPLETE" and own["tables"]["monitors"]["agree"] is True)
    for nm in ("gfid_tables.json", "gfid_stage.json"):
        (store.root / nm).write_text("{}\n", encoding="utf-8")
    chk("gfid: the store tolerates G-FID-s's two blind outputs beside its records (it addresses its files by name "
        "and lists no folder): the same records load", store.load().records == recs)
    biased = CausalDouble(fresh_bias=(int(seg.label["Zone W6"][1]), 5.0))
    rep_b, _s, _o, _w = _campaign(tmp, "gfid_biased", world=w, backend=biased)
    rep_s, _s2, _o2, _w2 = _campaign(tmp, "gfid_biased_selftest", world=(pl, seg, dirs, ident, dbl), backend=biased)
    chk("gfid: a biased fresh path at selftest-gfid -- COMPLETE, no pause, the ceiling, the identity bound and the "
        "binomial's tail tallied; at stage selftest the same path pauses",
        rep_b["end_state"] == "COMPLETE" and rep_b["pauses"] == [] and rep_b["counters"]["fidelity-ceiling"] > 0
        and rep_b["counters"]["identity-bound"] > 0 and rep_b["binomial_state"]["fires"] >= 1
        and rep_s["end_state"] == "PAUSE")
    # the guard: nothing under the campaign's store or report class, in a toy S_ROOT
    real_root = guard.S_ROOT
    toy = Path(tmp) / "gfid_guard" / "data" / "s"
    for d in (toy / "ckpt" / "campaign", toy / "reports", toy / "gfid"):
        d.mkdir(parents=True)
    other = Path(tmp) / "gfid_guard_elsewhere"
    other.mkdir()
    guard.S_ROOT = toy
    try:
        chk.raises("gfid: the guard refuses a path under the campaign's store for G-FID-s's stage",
                   lambda: guard.refuse_campaign(toy / "ckpt" / "campaign" / "x.jsonl", "gfid"), guard.GuardStop,
                   "the campaign's store")
        chk.raises("gfid: the guard refuses the campaign's store itself for selftest-gfid",
                   lambda: guard.refuse_campaign(toy / "ckpt" / "campaign", "selftest-gfid"), guard.GuardStop,
                   "the campaign's store")
        chk.raises("gfid: the guard refuses a path under the campaign's report class for the time stage",
                   lambda: guard.refuse_campaign(toy / "reports" / "r.json", "time"), guard.GuardStop,
                   "the campaign's report class")
        chk("gfid: the guard admits the campaign under its own paths, and G-FID-s under data/s/ckpt/gfid/",
            guard.refuse_campaign(toy / "reports" / "campaign.json", "campaign") == toy / "reports" / "campaign.json"
            and guard.refuse_campaign(toy / "ckpt" / "gfid" / "x", "gfid") == toy / "ckpt" / "gfid" / "x")
        (toy / "ckpt" / "gfid").symlink_to(toy / "ckpt" / "campaign", target_is_directory=True)
        chk.raises("gfid: the guard follows a link planted above the path (resolved)",
                   lambda: guard.refuse_campaign(toy / "ckpt" / "gfid" / "identity.json", "gfid"), guard.GuardStop,
                   "the campaign's store")
        (toy / "ckpt" / "gfid").unlink()
        (toy / "reports").rmdir()
        (toy / "reports").symlink_to(other, target_is_directory=True)
        chk.raises("gfid: the guard refuses a path as written under the report class whose resolution is elsewhere "
                   "(lexical)", lambda: guard.refuse_campaign(toy / "reports" / "x.json", "gfid"), guard.GuardStop,
                   "the campaign's report class")
        (toy / "reports").unlink()
        (toy / "reports").mkdir()
        chk.raises("gfid: a store for selftest-gfid under the campaign's store is refused",
                   lambda: Store(toy / "ckpt" / "campaign", sgi, UNITS), guard.GuardStop, "the campaign's store")
        chk.raises("gfid: a store under data/s/gfid/ is refused (inputs and readable outputs)",
                   lambda: Store(toy / "gfid" / "x", sgi, UNITS), guard.GuardStop, "readable outputs")
        st_ok = Store(Path(tmp) / "gfid_guard_store", sgi, UNITS)
        chk.raises("gfid: a runner whose stage report would land in the campaign's report class is refused",
                   lambda: runner.Runner(runner.StageInputs(
                       identity=sgi, backend=dbl, plans=pl, seg=seg, directions=dirs, store=st_ok,
                       out=lambda ln: None, clock=lambda: 0.0, rulings={}, units=UNITS,
                       report_path=str(toy / "reports" / "gfid_stage.json"))), guard.GuardStop,
                   "the campaign's report class")
        chk("gfid: no guard case wrote anything under the toy's campaign paths, nor the refused store",
            not any((toy / "ckpt" / "campaign").iterdir()) and not any((toy / "reports").iterdir())
            and not (Path(tmp) / "gfid_guard_store").exists())
        via = Path(tmp) / "gfid_guard_via"                   # S_ROOT itself reached through a link
        via.symlink_to(toy, target_is_directory=True)
        guard.S_ROOT = via
        chk.raises("gfid: with data/s reached through a link, a path under the campaign's store written in the "
                   "link's resolved form is refused (the roots as written and as resolved)",
                   lambda: guard.refuse_campaign(toy / "ckpt" / "campaign" / "x.jsonl", "gfid"), guard.GuardStop,
                   "the campaign's store")
        chk.raises("gfid: with data/s reached through a link, a path under the report class written through the link "
                   "is refused", lambda: guard.refuse_campaign(via / "reports" / "x.json", "gfid"), guard.GuardStop,
                   "the campaign's report class")
        # v1.0's archive (LOCK-s v1.1; the coordinator's review of package v1): refused at every stage, the campaign
        # included, by the archive's own message whatever else would refuse the path; each path as written and as
        # resolved, against each root as S_ROOT is written and as it resolves; a sibling sharing only the name's
        # beginning admitted at the campaign
        guard.S_ROOT = toy
        arch, arep = toy / "ckpt" / "campaign_v1_0", toy / "reports" / "campaign_v1_0.json"
        for stg in ("campaign", "gfid"):
            for nm, pth in (("a path under v1.0's archived store", arch / "x.jsonl"),
                            ("v1.0's archived store itself", arch), ("v1.0's archived report", arep)):
                chk.raises(f"guard (v1.1): {nm} is refused at stage {stg}, by the archive's message",
                           lambda pth=pth, stg=stg: guard.refuse_campaign(pth, stg), guard.GuardStop,
                           "v1.0's archive")
        sibs = (toy / "ckpt" / "campaign_v1_0x" / "a.jsonl", toy / "ckpt" / "campaign_v1_01" / "a.jsonl",
                toy / "reports" / "campaign_v1_0.jsonl", toy / "reports" / "campaign_v1_0.json.bak",
                toy / "ckpt" / "campaign" / "a.jsonl", toy / "reports" / "campaign.json")
        refused = []
        for q in sibs:
            try:
                if guard.refuse_campaign(q, "campaign") != q:
                    refused.append(q.name)
            except guard.GuardStop:
                refused.append(q.name)
        chk("guard (v1.1): a sibling sharing only the name's beginning is admitted at the campaign -- "
            "campaign_v1_0x/ and campaign_v1_01/ beside the archived store, campaign_v1_0.jsonl and "
            "campaign_v1_0.json.bak beside the archived report, the campaign's own store and report",
            refused == [], f"refused: {refused}")
        away = Path(tmp) / "gfid_guard_archive_elsewhere"
        away.mkdir()
        arch.symlink_to(away, target_is_directory=True)
        arep.symlink_to(away / "r.json")
        chk.raises("guard (v1.1): a path written under the archived store, the store a link to elsewhere, is refused "
                   "at the campaign (the path as written)",
                   lambda: guard.refuse_campaign(arch / "x.jsonl", "campaign"), guard.GuardStop, "v1.0's archive")
        chk.raises("guard (v1.1): the archived report written as such, a link to elsewhere, is refused at the "
                   "campaign (the path as written)", lambda: guard.refuse_campaign(arep, "campaign"),
                   guard.GuardStop, "v1.0's archive")
        guard.S_ROOT = via
        chk.raises("guard (v1.1): with data/s reached through a link, the archived report written through it, a "
                   "link to elsewhere, is refused at the campaign (the root as S_ROOT is written)",
                   lambda: guard.refuse_campaign(via / "reports" / "campaign_v1_0.json", "campaign"),
                   guard.GuardStop, "v1.0's archive")
        guard.S_ROOT = toy
        arch.unlink()
        arep.unlink()
        arch.mkdir()
        arep.write_text("", encoding="utf-8")
        links = ((toy / "ckpt" / "campaign" / "sub", arch, True), (toy / "reports" / "campaign.json", arep, False),
                 (toy / "ckpt" / "gfid_via", arch, True))
        for q, t, d in links:
            q.symlink_to(t, target_is_directory=d)
        chk.raises("guard (v1.1): the campaign's path under its own store, through a link into the archived store, "
                   "is refused (the path as resolved)",
                   lambda: guard.refuse_campaign(toy / "ckpt" / "campaign" / "sub" / "x.jsonl", "campaign"),
                   guard.GuardStop, "v1.0's archive")
        chk.raises("guard (v1.1): the campaign's report path, a link to the archived report, is refused (the path "
                   "as resolved)", lambda: guard.refuse_campaign(toy / "reports" / "campaign.json", "campaign"),
                   guard.GuardStop, "v1.0's archive")
        chk.raises("guard (v1.1): G-FID-s's path through a link into the archived store is refused by the archive's "
                   "message (the path as resolved)",
                   lambda: guard.refuse_campaign(toy / "ckpt" / "gfid_via" / "x", "gfid"), guard.GuardStop,
                   "v1.0's archive")
        for q, _t, _d in links:
            q.unlink()
        guard.S_ROOT = via
        chk.raises("guard (v1.1): with data/s reached through a link, a path under the archived store written in "
                   "the link's resolved form is refused at the campaign (the root as S_ROOT resolves)",
                   lambda: guard.refuse_campaign(arch / "x.jsonl", "campaign"), guard.GuardStop, "v1.0's archive")
        chk("guard (v1.1): the archive's cases moved and wrote nothing -- the toy's archived store empty, its report "
            "empty, the campaign's store and report class holding nothing else",
            not any(arch.iterdir()) and arep.read_text(encoding="utf-8") == ""
            and not any((toy / "ckpt" / "campaign").iterdir())
            and [p.name for p in (toy / "reports").iterdir()] == ["campaign_v1_0.json"])
    finally:
        guard.S_ROOT = real_root
    chk("gfid: the report module imports nothing but the standard library, the package's schema and the rule's "
        "module (LOCK-s v1.1); gfid and fidelity are production modules", _gfid_imports() == {
            "__future__", "json", "fractions", "typing", ".schema", ".fidelity"}
        and _gfid_imports("fidelity") == {"__future__", "math", "re", "dataclasses", "fractions", "typing", ".schema"}
        and {"gfid", "fidelity"} <= set(guard.PRODUCTION))
    _gfid_arithmetic(chk, Fraction)


def _gfid_imports(module: str = "gfid") -> set:
    import ast
    tree = ast.parse((Path(__file__).parent / f"{module}.py").read_text(encoding="utf-8"))
    out = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            out |= {a.name for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            out |= ({"." * node.level + node.module} if node.module
                    else {"." * node.level + a.name for a in node.names})
    return out


def _gfid_arithmetic(chk, Fraction) -> None:
    from . import gfid, schema
    # (a) levels
    lv = gfid.level_num
    chk("gfid (a): levels -- the nearest 1/128, a midpoint going up, exact: 0, 1/256 (a midpoint: up), just "
        "below it, 1/128, 3/256 (a midpoint: up), just below it, 0.25",
        (lv(0.0), lv(1 / 256), lv(math.nextafter(1 / 256, 0)), lv(1 / 128), lv(3 / 256),
         lv(math.nextafter(3 / 256, 0)), lv(0.25)) == (0, 1, 0, 1, 2, 1, 32))
    chk.raises("gfid (a): a negative absdiff has no level", lambda: lv(-1e-9), gfid.GfidError, "finite")
    # (b) level/scale > TAU, exact: L/128 / scale == TAU at L = m, scale = 2^-(e+7) where TAU = m 2^e, m odd
    tf = gfid.TAU_F
    num, den = tf.numerator, tf.denominator
    e2 = den.bit_length() - 1                                   # den = 2^e2: TAU = num / 2^e2
    scale = 2.0 ** (e2 - 7)                                     # (num/128) / 2^(e2-7) = num / 2^e2 = TAU
    chk("gfid (b): level/scale equal to TAU is not above it (strict); the next level is; the raw count's float "
        "comparison is the records' own", den == 1 << e2 and Fraction(num, 128) / Fraction(scale) == tf
        and not gfid.level_rel_gt_tau(num, scale) and gfid.level_rel_gt_tau(num + 1, scale)
        and gfid.rel_gt_tau_raw(num / 128, scale) is (num / 128 / scale > schema.TAU))
    # (d) ranks and quantiles
    chk("gfid (d): ceil(0.99 n) in integers -- 4,928 -> 4,879; 100 -> 99; 101 -> 100; 1 -> 1",
        tuple(gfid.rank_ceil(gfid.TAU_ABS_Q, n) for n in (4928, 100, 101, 1)) == (4879, 99, 100, 1))
    chk("gfid: quantiles are nearest-rank (type 1)", gfid.quantile([1, 2, 3, 4], Fraction(1, 2)) == 2
        and gfid.quantile([1, 2, 3, 4], Fraction(3, 4)) == 3 and gfid.quantile([5], Fraction(999, 1000)) == 5
        and gfid.quantile([], Fraction(1, 2)) is None)
    # (c), (g) rho, and the random group's third term
    rh = gfid.rho_hat
    chk("gfid (c): rho -- 11/32 on units (3, 0), (7, 4) (worked by hand); all or none -> 1; 0/0 -> None; "
        "fewer than two units -> None; equal rates -> negative, floored to 0; 32/47 on (5, 4), (3, 0)",
        rh([(3, 0), (7, 4)]) == Fraction(11, 32) and rh([(3, 0), (5, 5)]) == 1 and rh([(4, 0), (4, 0)]) is None
        and rh([(9, 3)]) is None and rh([(4, 2), (4, 2)]) < 0 and gfid.rho_e4(rh([(4, 2), (4, 2)])) == 0
        and rh([(5, 4), (3, 0)]) == Fraction(32, 47))
    chk("gfid (g): rho to four decimals, half up -- 11/32 = 0.34375 -> 3438; 17/32 -> 5313; None -> 0; 1 -> 10000",
        (gfid.rho_e4(Fraction(11, 32)), gfid.rho_e4(Fraction(17, 32)), gfid.rho_e4(None), gfid.rho_e4(Fraction(1)),
         gfid.rho_e4(Fraction(34374999, 10 ** 8))) == (3438, 5313, 0, 10000, 3437))
    chk("gfid: the random group's third term -- (135/33) x the four-decimal rho over its blocks, to four decimals "
        "after the product, half up, capped at 1: 33 -> 135; 2 -> 8 (8.18); 100 -> 409 (409.09); 2,444 -> 9,998 "
        "(9,998.18); 2,445 -> 10,000 (capped); 0 -> 0; the rho first: 1/20000 is 0.0001, so 4 (not 2 from 0.00005)",
        (gfid.rho_directions_e4(33), gfid.rho_directions_e4(2), gfid.rho_directions_e4(100),
         gfid.rho_directions_e4(2444), gfid.rho_directions_e4(2445), gfid.rho_directions_e4(0),
         gfid.rho_directions_e4(gfid.rho_e4(Fraction(1, 20000)))) == (135, 8, 409, 9998, 10000, 0, 4))
    chk.raises("gfid: the third term takes the four-decimal rho, in ten-thousandths, and nothing else",
               lambda: gfid.rho_directions_e4(0.5), gfid.GfidError, "ten-thousandths")
    # the cluster's distribution against its definition
    p0 = Fraction(3, 26)
    ok = True
    for m in (1, 2, 9, 17):
        for r in (1, 1234, 5000, 9999):
            nums, d = gfid.cluster_pmf(m, p0, r)
            ok = ok and [Fraction(x, d) for x in nums] == _bb_pmf(m, p0, Fraction(r, 10 ** 4))
    bn, bd = gfid.cluster_pmf(9, p0, 0)
    ln, ld = gfid.cluster_pmf(9, p0, 10 ** 4)
    chk("gfid: the cluster's beta-binomial equals its definition (m 1, 2, 9, 17; rho 0.0001 to 0.9999); the "
        "binomial at rho 0; the limit at rho 1, all or none (reading (c))", ok
        and [Fraction(x, bd) for x in bn] == [math.comb(9, k) * p0 ** k * (1 - p0) ** (9 - k) for k in range(10)]
        and [Fraction(x, ld) for x in ln] == [1 - p0] + [Fraction(0)] * 8 + [p0])
    pm = [gfid.cluster_pmf(2, Fraction(1, 4), 0), gfid.cluster_pmf(3, Fraction(1, 3), 2500),
          gfid.cluster_pmf(1, Fraction(1, 2), 0)]
    dists = [[Fraction(x, d) for x in nums] for nums, d in pm]
    brute = [Fraction(0)] * 7
    for a in range(3):
        for b in range(4):
            for c in range(2):
                brute[a + b + c] += dists[0][a] * dists[1][b] * dists[2][c]
    chk("gfid: the tile's convolution and tail equal brute force over three clusters",
        all(gfid.tail(pm, k) == sum(brute[k:]) for k in range(8)) and gfid.tail(pm, 0) == 1)
    # the report: TAU_abs and L5 with multiplicity, C, the branch boundary, INCOMPLETE
    t100 = [_gt("C", i % 20, 0.0) for i in range(95)] + [_gt("C", 0, 3 / 128), _gt("C", 1, 3 / 128)] + [
        _gt("C", j, 5 / 128) for j in (2, 3, 4)]
    r100 = _gr(t100)["report"]
    chk("gfid (d): TAU_abs the 99th of 100 levels (5, with multiplicity), L5 the fifth-largest (3), C = max(32, 6)",
        r100["levels"]["tau_abs"]["level"] == 5 and r100["levels"]["l5"]["level"] == 3
        and r100["levels"]["c"]["level"] == 32)
    t_hi = [_gt("C", i % 20, 0.0) for i in range(95)] + [_gt("C", j, 20 / 128) for j in range(5)]
    r_hi = _gr(t_hi)["report"]
    chk("gfid: C is 2 L5 above 0.25 nat (L5 = 20/128 -> C = 40/128), the rule's ceiling and identity bound C",
        r_hi["levels"]["c"]["level"] == 40
        and r_hi["fidelity_rule"]["ceiling"] == r_hi["fidelity_rule"]["identity_bound"] == 40 / 128)
    # the branch: k level/scale > TAU over n, the first branch iff 4k <= n
    t_b = [_gt("C", i, 1 / 128, 0.1) for i in range(25)] + [_gt("C", i, 0.0) for i in range(75)]
    rb = _gr(t_b)["report"]["branch"]
    t_b2 = [_gt("C", i, 1 / 128, 0.1) for i in range(26)] + [_gt("C", i, 0.0) for i in range(74)]
    rb2 = _gr(t_b2)["report"]["branch"]
    chk("gfid (b): the branch -- 25 of 100 above TAU selects rel (4k = n), 26 of 100 selects nats",
        rb["pooled_rate"]["k"] == 25 and rb["selected"] == "rel" and rb2["selected"] == "nats")
    for end in ("PAUSE", "CAP"):
        o = _gr(t_b, end)["report"]
        gs_ = [o["statistics"][s]["groups"][g] for s in gfid.STATISTICS for g in gfid.GROUP_NAMES]
        chk(f"gfid (e): at a {end} the report is INCOMPLETE -- no branch selected, every p0 and rho null, the rule "
            "null; the counts, levels and units' lists as far as the run went",
            o["state"] == "INCOMPLETE" and o["end_state"] == end and o["branch"]["selected"] is None
            and o["fidelity_rule"] is None
            and all(e[k] is None for e in gs_ for k in e if k.startswith(("p0_", "rho")))
            and o["trials"] == 100 and o["statistics"]["rel"]["k"] == 25
            and len(o["statistics"]["rel"]["groups"]["unsteered"]["units"]) == 75)
    # the readable report's keys and nothing by arm, kind, direction, session, tile or place; the tables' keys
    full = _gr(t100)
    rep, tab = full["report"], full["tables"]

    def gkeys(s, g):
        return (["k", "n"] + (["k_raw"] if s == "rel" else []) + ["p0_count", "p0_n", "rho_own", "rho_pooled"]
                + (["rho_blocks", "rho_directions"] if g == "random" else []) + ["rho", "units"])
    chk("gfid: the readable report's keys, exactly the spec's (§2) and in its order -- the top level, the branch, "
        "the levels and lattice, the percentiles, each statistic and each group, the rule; the arms in the schema's "
        "order",
        list(rep) == ["schema", "list", "list_sha256", "end_state", "state", "trials", "planned_trials", "nonfinite",
                      "level_unit", "branch", "levels", "percentiles", "repeats", "statistics",
                      "trials_by_arm", "fidelity_rule"]
        and rep["schema"] == "s-gfid-report-v2" and rep["list"] == "spread" and rep["level_unit"] == "1/128 nat"
        and list(rep["branch"]) == ["tau", "pooled_rate", "pooled_rate_raw", "first_iff", "selected"]
        and list(rep["levels"]) == ["tau_abs", "l5", "c", "histogram", "lattice"]
        and list(rep["levels"]["lattice"]) == ["on_grid", "midpoint", "off_grid_over_0.001",
                                               "raw_within_0.001_of_0.25", "raw_above_0.251", "raw_above_0.25",
                                               "level_above_0.25", "level_above_c"]
        and list(rep["percentiles"]) == ["points", "scale", "absdiff", "rel"]
        and list(rep["statistics"]) == ["rel", "nats"]
        and list(rep["statistics"]["rel"]) == ["tolerance_unit", "tau", "k", "n", "k_raw", "groups",
                                               "direction_blocks"]
        and list(rep["statistics"]["nats"]) == ["tolerance_unit", "tau_abs", "k", "n", "groups", "direction_blocks"]
        and all(list(rep["statistics"][s]["groups"]) == list(gfid.GROUP_NAMES)
                and all(list(rep["statistics"][s]["groups"][g]) == gkeys(s, g) for g in gfid.GROUP_NAMES)
                for s in gfid.STATISTICS)
        and list(rep["fidelity_rule"]) == ["tau", "tolerance_unit", "ceiling", "identity_bound", "alpha",
                                           "alpha_exact", "tile", "tile_unit", "groups"]
        and rep["fidelity_rule"]["alpha_exact"] == "1/3100" and rep["fidelity_rule"]["tile"] == 160
        and list(rep["trials_by_arm"]) == list(schema.ARMS))
    cell_keys = ["n", "nonfinite", "k_rel", "k_raw", "k_nats", "k_tau4", "above_c", "raw_above_0.25",
                 "level_above_0.25", "histogram", "percentiles"]
    chk("gfid: the blind tables' keys (spec §3); every cell's keys; by_direction the 24 random directions, valence "
        "and none; by_arm_kind_direction every design combination (108); the rows' columns, one row per trial; the "
        "monitors' keys", list(tab) == ["schema", "list", "list_sha256", "end_state", "state", "level_unit", "points",
                                        "by_group", "by_arm", "by_kind", "by_direction", "by_arm_kind_direction",
                                        "by_session", "by_unit", "by_tile", "monitors", "rows"]
        and tab["schema"] == "s-gfid-tables-v1"
        and all(list(c) == cell_keys for t in ("by_group", "by_arm", "by_kind", "by_direction",
                                               "by_arm_kind_direction") for c in tab[t].values())
        and list(tab["by_group"]) == list(gfid.GROUP_NAMES) and list(tab["by_arm"]) == list(schema.ARMS)
        and list(tab["by_kind"]) == ["shadow", "steered", "single"]
        and list(tab["by_direction"]) == [*schema.RANDOM_IDS, "valence", "none"]
        and len(tab["by_arm_kind_direction"]) == 108 and "R_A|steered|rand_00" in tab["by_arm_kind_direction"]
        and tab["rows"]["columns"] == list(gfid.ROW_COLUMNS) and len(tab["rows"]["data"]) == 100
        and list(tab["monitors"]) == ["v10_ceiling", "v10_identity_bound", "v10_binomial", "checks_over_bound",
                                      "runner_expected", "runner", "agree"])
    chk("gfid: both documents are their files' JSON -- each written form parses back to its document",
        json.loads(gfid.dumps(rep)) == rep and json.loads(gfid.dumps_tables(tab)) == tab
        and gfid.dumps_tables(tab).endswith("\n"))
    chk("gfid: the report is a pure function -- the same trials give the same bytes, both documents",
        gfid.dumps(rep) == gfid.dumps(_gr(copy.deepcopy(t100))["report"])
        and gfid.dumps_tables(tab) == gfid.dumps_tables(_gr(copy.deepcopy(t100))["tables"]))
    chk.raises("gfid: trials that are not the list's planned trials are refused",
               lambda: _gr(t100, planned=[("C", "single", 2, 0, "none")]), gfid.GfidError, "planned trials")
    li = _li(t100)
    li[5]["launch_index"] = li[4]["launch_index"]
    chk.raises("gfid: trials not in launch order are refused",
               lambda: gfid.report(li, end_state="COMPLETE", list_name="spread"), gfid.GfidError, "launch order")
    chk.raises("gfid: a list other than the list of record is refused (the retired k18 among them)",
               lambda: gfid.report(_li(t100), end_state="COMPLETE", list_name="k18"), gfid.GfidError, "list name")
    chk.raises("gfid: a trial without its ids_sha is refused",
               lambda: gfid.report([dict(_li(t100)[0], ids_sha=None)], end_state="COMPLETE", list_name="spread"),
               gfid.GfidError, "ids_sha")

    # (h) the tile's tail against 1/3100, exactly at the boundary: the tail tile is one trial, one cluster of one
    # trial, P(K >= 1) = p0 = 2 / (n_g + 2) whatever rho; n_g = 6,198 gives 1/3100 exactly
    def boundary(n_g: int) -> list:
        lead = [_gt("R_A", s % 40, 0.0, direction="rand_00") for s in range(43)]
        main = [_gt("C", i % 160, 0.0) for i in range(n_g - 1)]
        tr = lead + main + [_gt("C", 0, 1 / 128, 0.1)]
        while len(tr) % schema.TILE != 1:                      # the tail is one trial: pad the lead group
            tr.insert(0, _gt("R_A", len(tr) % 40, 0.0, direction="rand_00"))
        return _gr(tr)["tables"]["by_tile"]
    b0, b1, b2 = boundary(6198), boundary(6197), boundary(6199)
    chk("gfid (h): the tail's P(K >= k) at exactly 1/3100 fires (<=), under both statistics; one trial fewer in the "
        "group (P above 1/3100) does not; one more does", b0[-1][1] == 1 and b0[-1][3] == b0[-1][6] == 1 / 3100
        and b0[-1][4] is True and b0[-1][7] is True and b1[-1][4] is False and b1[-1][7] is False
        and b2[-1][4] is True and b2[-1][7] is True)
    _gfid_units_and_tiles(chk, Fraction)
    _gfid_edges(chk, Fraction)


def _gfid_units_and_tiles(chk, Fraction) -> None:
    """SELFTEST: the report's units, rho terms, tile clusters, raw count, tables and rows on a hand-built set of 40
    trials in one tile. Every expected value is listed by hand below, each partition apart from gfid's own: the launch
    units (a yoked pair's two arms one unit), one session within one arm group (C and Cs one cluster; the random
    session's two directions one cluster) and, for the random group, one direction's trials."""
    from . import gfid, schema
    up, no = 3 / 128, 0.0                                   # level 3 at scale 1 is above TAU; level 0 is not
    lo = {"absdiff": 2.5 / 128, "scale": 2.75 / 128 / schema.TAU}   # above TAU on its level (3), not on its raw value
    ro = {"absdiff": 2.4 / 128, "scale": 1.0}                       # above TAU on its raw value, not on its level (2)
    hs = ([_gt("A", 3, up), _gt("A", 3, up, read=3), _gt("A", 3, no, read=4), _gt("A", 3, no, read=5)]
          + [_gt("B", 3, no), _gt("B", 3, no, read=3), _gt("B", 3, read=4, **ro), _gt("B", 3, no, read=5)]
          + [_gt("A", 4, **lo), _gt("A", 4, no, read=3)]
          + [_gt("R_A", 1, up), _gt("R_A", 1, up, read=3), _gt("R_A", 1, up, read=4)]
          + [_gt("R_A", 1, no, read=r, direction="rand_01") for r in (2, 3, 4)]
          + [_gt("R_B", 1, no), _gt("R_B", 1, up, read=3)]
          + [_gt("C", 0, up), _gt("C", 0, no, read=3), _gt("C", 0, no, read=4)]
          + [_gt("Cs", 0, no, read=r) for r in (2, 3, 4)]
          + [_gt("D", 7, up), _gt("D", 7, up, read=3)]
          + [_gt("Ds", 9, no, read=2 + r % 8) for r in range(14)])      # 4 k = n: the first branch selected
    out = _gr(hs)
    rep, tab = out["report"], out["tables"]
    st = rep["statistics"]["rel"]
    launch = {"unsteered": [(3, 1), (3, 0), (2, 2), (14, 0)], "valence": [(8, 2), (2, 1)], "random": [(5, 4), (3, 0)]}
    clusters = [("unsteered", 6), ("unsteered", 2), ("unsteered", 14), ("valence", 8), ("valence", 2), ("random", 8)]
    blocks = [(5, 4), (3, 0)]                       # rand_00: R_A's three and R_B's two; rand_01: R_A's three
    kn = {"unsteered": (3, 22), "valence": (3, 10), "random": (4, 8)}
    own = {g: gfid.rho_e4(gfid.rho_hat(launch[g])) for g in launch}
    pooled = gfid.rho_e4(gfid.rho_hat([u for g in launch for u in launch[g]]))
    be = gfid.rho_e4(gfid.rho_hat(blocks))
    de = gfid.rho_directions_e4(be)
    rho = {g: max(own[g], pooled, *((de,) if g == "random" else ())) for g in launch}
    chk("gfid: on a hand-built set (40 trials, one tile), each group's launch units as [m, k] pairs, sorted, and the "
        "random group's direction blocks, as listed by hand; nothing else about a unit",
        st["k"] == 10 and st["n"] == 40
        and all(st["groups"][g]["units"] == sorted([list(u) for u in launch[g]]) for g in launch)
        and st["direction_blocks"] == [[3, 0], [5, 4]] and rep["statistics"]["nats"]["direction_blocks"][0][0] == 3)
    chk("gfid: rho -- each group's own over its launch units, the pooled over all units in one table, the random "
        "group's third term from its blocks (32/47 -> 0.6809, x 135/33 capped at 1), rho_g the largest; p0 "
        "(k+1)/(n+2)",
        all(st["groups"][g]["rho_own"] == own[g] / 10_000 and st["groups"][g]["rho_pooled"] == pooled / 10_000
            and st["groups"][g]["rho"] == rho[g] / 10_000 and (st["groups"][g]["k"], st["groups"][g]["n"]) == kn[g]
            and (st["groups"][g]["p0_count"], st["groups"][g]["p0_n"]) == (kn[g][0] + 1, kn[g][1] + 2)
            for g in launch)
        and be == 6809 and de == 10_000 and st["groups"]["random"]["rho_blocks"] == 0.6809
        and st["groups"]["random"]["rho_directions"] == 1.0 and rho["random"] == 10_000
        and own["valence"] == 0 and pooled > 0 and "rho_blocks" not in st["groups"]["valence"])
    p0 = {g: Fraction(kn[g][0] + 1, kn[g][1] + 2) for g in kn}
    want = gfid.tail([gfid.cluster_pmf(m, p0[g], rho[g]) for g, m in clusters], 10)
    row = tab["by_tile"][0]
    chk("gfid: the tile's P(K >= k) by the seat's §3 -- one cluster per session within one arm group (C and Cs one, "
        "the random session's two directions one), each group's p0 and rho_g -- against the clusters listed by hand",
        len(tab["by_tile"]) == 1 and row[:3] == [0, 40, 10] and row[3] == want.numerator / want.denominator
        and row[4] == (want <= Fraction(1, 3100)) and row[8] == 10)
    chk("gfid: the tables by session (one row per group, plan set and session) and by launch unit (launch order), "
        "and the cells by direction and by arm, kind and direction, as listed by hand",
        [r[:5] for r in tab["by_session"]] == [
            ["unsteered", "main", 0, 6, 1], ["unsteered", "main", 7, 2, 2], ["unsteered", "main", 9, 14, 0],
            ["valence", "main", 3, 8, 2], ["valence", "main", 4, 2, 1], ["random", "R", 1, 8, 4]]
        and [r[:3] for r in tab["by_unit"]] == [
            ["A+B|valence|3", 8, 2], ["A+B|valence|4", 2, 1], ["R_A+R_B|rand_00|1", 5, 4],
            ["R_A+R_B|rand_01|1", 3, 0], ["C|none|0", 3, 1], ["Cs|none|0", 3, 0], ["D|none|7", 2, 2],
            ["Ds|none|9", 14, 0]]
        and [(tab["by_direction"][d]["n"], tab["by_direction"][d]["k_rel"]) for d in ("rand_00", "rand_01",
                                                                                     "valence", "none")]
        == [(5, 4), (3, 0), (10, 3), (22, 3)]
        and (tab["by_arm_kind_direction"]["R_A|shadow|rand_00"]["n"],
             tab["by_arm_kind_direction"]["R_A|shadow|rand_00"]["k_rel"]) == (3, 3)
        and tab["by_arm_kind_direction"]["R_A|steered|rand_00"]["n"] == 0)
    rule = rep["fidelity_rule"]
    chk("gfid: the rule carries each group's p0 and its rho_g as used, from the selected statistic (rel: 4 k = n)",
        rep["branch"]["selected"] == "rel" and rule["tolerance_unit"] == "rel" and rule["tau"] == schema.TAU
        and all(rule["groups"][g] == {"p0_count": kn[g][0] + 1, "p0_n": kn[g][1] + 2, "rho": rho[g] / 10_000}
                for g in kn))
    chk("gfid (b): the raw count beside the level count -- one trial above TAU on its level only, one on its raw "
        "value only; the counts equal (10 of 40), per group the raw count beside (valence 3 and 3, other trials)",
        st["k_raw"] == 10 and rep["branch"]["pooled_rate"] == {"k": 10, "n": 40}
        and rep["branch"]["pooled_rate_raw"] == {"k": 10, "n": 40}
        and (st["groups"]["valence"]["k"], st["groups"]["valence"]["k_raw"]) == (3, 3))
    rows, cols = tab["rows"]["data"], tab["rows"]["columns"]
    ia, ir, il = cols.index("absdiff"), cols.index("rel_gt_tau"), cols.index("level_rel_gt_tau")
    by_abs = {r[ia]: r for r in rows}
    chk("gfid (f): the rows in launch order, every trial with every field; the level-only trial above on its level "
        "column and not on its raw one, the raw-only trial the reverse; the rel column absdiff / scale",
        [r[0] for r in rows] == list(range(40)) and [r[cols.index("launch_index")] for r in rows] == list(range(40))
        and [r[cols.index("arm")] for r in rows] == [t["arm"] for t in hs]
        and [r[cols.index("unit_id")] for r in rows][:2] == ["A+B|valence|3"] * 2
        and (by_abs[lo["absdiff"]][ir], by_abs[lo["absdiff"]][il]) == (False, True)
        and (by_abs[ro["absdiff"]][ir], by_abs[ro["absdiff"]][il]) == (True, False)
        and by_abs[lo["absdiff"]][cols.index("rel")] == lo["absdiff"] / lo["scale"] != lo["absdiff"])
    # p0 on levels: the raw-only trial made not above, so the valence group's level count is 3, its raw count 2
    hs2 = [_gt("B", 3, no, read=4) if t["absdiff"] == ro["absdiff"] else t for t in hs]
    o2 = _gr(hs2)
    rep2 = o2["report"]
    v2 = rep2["statistics"]["rel"]["groups"]["valence"]
    chk("gfid: p0 counted on levels, never on the raw count (the seat's §3) -- the raw-only trial made not above: "
        "the valence group's level count 3, its raw count 2; p0 4/12 in the statistic, the rule and the tile (its "
        "P(K >= k) the hand-listed one above, the units and clusters unchanged)",
        (v2["k"], v2["k_raw"], v2["n"]) == (3, 2, 10) and (v2["p0_count"], v2["p0_n"]) == (4, 12)
        and rep2["branch"]["selected"] == "rel" and rep2["fidelity_rule"]["groups"]["valence"]["p0_count"] == 4
        and o2["tables"]["by_tile"][0][3] == want.numerator / want.denominator)
    banned = set(schema.ARMS) | {"shadow", "steered", "single", "none"} | set(schema.RANDOM_IDS)
    # "tile" is not among the keys: it is the rule's (160 trials)
    banned_keys = {"arm", "arms", "kind", "direction", "session", "set", "unit", "unit_id", "launch_index", "rows",
                   "by_tile", "by_session", "by_unit", "by_arm", "by_kind", "by_direction"}

    def walk(x, path=()):
        if isinstance(x, dict):
            for k, v in x.items():
                yield "key", k, path
                yield from walk(v, path + (k,))
        elif isinstance(x, list):
            for v in x:
                yield from walk(v, path)
        else:
            yield "value", x, path
    for end in ("COMPLETE", "PAUSE"):
        r_ = _gr(hs, end)["report"]
        leaks = [(w, x) for w, x, p in walk(r_) if p[:1] != ("trials_by_arm",) and isinstance(x, str)
                 and (x in banned or "|" in x or (w == "key" and x in banned_keys | {"pauses", "kinds"}))]
        chk(f"gfid: the readable report at {end} names no arm (but trials_by_arm's keys), kind, direction, session, "
            "unit or tile, and holds no place in the launch order and no pause: a PAUSE is its end state and state "
            "alone (the seat's answers on the false pauses, §4)",
            leaks == [] and (r_["end_state"], r_["state"])
            == (end, "COMPLETE" if end == "COMPLETE" else "INCOMPLETE"))
    # the third term the largest, below its cap: three directions, two sessions each
    dt = [_gt("R_A", s, up if (s, r) in ((0, 2), (1, 2), (3, 2)) else no, read=r, direction=f"rand_0{s // 2}")
          for s in range(6) for r in (2, 3)]
    o_dt = _gr(dt)
    g_dt = o_dt["report"]["statistics"]["rel"]["groups"]["random"]
    p_dt = gfid.tail([gfid.cluster_pmf(2, Fraction(4, 14), 2729) for _ in range(6)], 3)
    chk("gfid: the random group's third term the largest, below its cap -- blocks (4, 2), (4, 1), (4, 0): rho 1/15 "
        "-> 0.0667, x 135/33 -> 0.2729; its own and the pooled floored to 0; rho_g 0.2729, the rule's and the tile's",
        (g_dt["rho_own"], g_dt["rho_pooled"], g_dt["rho_blocks"], g_dt["rho_directions"], g_dt["rho"])
        == (0.0, 0.0, 0.0667, 0.2729, 0.2729)
        and o_dt["report"]["fidelity_rule"]["groups"]["random"]["rho"] == 0.2729
        and o_dt["tables"]["by_tile"][0][3] == p_dt.numerator / p_dt.denominator
        and gfid.rho_hat([(4, 2), (4, 1), (4, 0)]) == Fraction(1, 15))


def _gfid_edges(chk, Fraction) -> None:
    """SELFTEST: L5's rank, a partial tile at each end state, the planned trials' order and count, the ceiling's
    strictness on levels, a nonfinite identity read in the runner's expected counts, the repeats, a pause's printed
    form, the runner's counts against the recount, the lattice and the percentiles."""
    from . import gfid, schema
    top = [_gt("C", i % 20, 0.0) for i in range(95)] + [_gt("C", j, x / 128) for j, x in enumerate((30, 25, 22, 20,
                                                                                                    18))]
    lv = _gr(top)["report"]["levels"]
    chk("gfid (d): L5 the fifth-largest level, not the fourth -- top levels 30, 25, 22, 20, 18: L5 18, C 36/128",
        lv["l5"]["level"] == 18 and lv["c"]["level"] == 36)
    part = [_gt("C", i % 160, 0.0, read=2 + i // 160) for i in range(165)]
    ev = {e: _gr(part, e)["tables"]["by_tile"] for e in ("COMPLETE", "PAUSE", "CAP")}
    chk("gfid (e): a partial last tile (5 trials) is evaluated at COMPLETE and at CAP (v1.0's binomial recounted), "
        "not at a PAUSE; the full tile at every end; the tile's p at COMPLETE only",
        all(len(ev[e]) == 2 and ev[e][0][9] is not None for e in ev)
        and ev["PAUSE"][1][9] is None and ev["CAP"][1][9] is not None and ev["COMPLETE"][1][9] is not None
        and ev["COMPLETE"][0][3] is not None and ev["COMPLETE"][1][3] is not None
        and all(r[3] is None and r[4] is None and r[6] is None and r[7] is None for e in ("PAUSE", "CAP")
                for r in ev[e]))
    two = [_gt("C", 0, 0.0, read=2), _gt("C", 0, 0.0, read=3)]
    plan = [("C", "single", 2, 0, "none"), ("C", "single", 3, 0, "none")]
    chk.raises("gfid: trials as many as the plan's but out of its order are refused",
               lambda: _gr(two, planned=plan[::-1]), gfid.GfidError, "planned trials")
    chk.raises("gfid: at COMPLETE, trials short of the plan are refused",
               lambda: _gr(two[:1], planned=plan), gfid.GfidError, "every planned trial")
    full = _gr(two, planned=plan)
    chk("gfid: at a PAUSE, the plan's first trials are a report (INCOMPLETE), and all of them at COMPLETE; below "
        "five finite levels there is no L5, so C, the lattice's level_above_c, a cell's above_c and the rule's "
        "ceiling and identity bound are null",
        _gr(two[:1], "PAUSE", planned=plan)["report"]["state"] == "INCOMPLETE"
        and full["report"]["planned_trials"] == 2 and full["report"]["levels"]["c"]["level"] is None
        and full["report"]["levels"]["lattice"]["level_above_c"] is None
        and full["tables"]["by_group"]["unsteered"]["above_c"] is None
        and full["report"]["fidelity_rule"]["ceiling"] is None
        and full["report"]["fidelity_rule"]["identity_bound"] is None)
    at = [_gt("C", 0, 0.25), _gt("C", 1, 33 / 128), _gt("C", 2, 0.0)]
    mon = _gr(at)["tables"]["monitors"]
    chk("gfid: v1.0's ceiling recounted strict -- a level of exactly 32/128 (0.25) is not above it on its level or "
        "its raw value; 33/128 is, on both", mon["v10_ceiling"] == {"bound": 0.25, "raw": 1, "level": 1})
    nfi = [_gt("A", 0, 0.0), _gt("A", 0, None, kind="steered", finite=False), _gt("C", 0, None, finite=False)]
    me = _gr(nfi, "PAUSE")["tables"]["monitors"]
    chk("gfid: a nonfinite read of an identity kind counts in the runner's expected identity bound (the runner "
        "counts it there); a steered one does not", me["v10_identity_bound"]["nonfinite"] == 1
        and me["runner_expected"]["identity-bound"] == 1 and me["v10_identity_bound"]["trials"] == 2)
    x_, y_ = "ab" * 8, "cd" * 8
    rp = [_gt("C", 0, 0.0, ids_sha=x_), _gt("C", 0, 0.0, read=3, ids_sha=x_), _gt("A", 0, 0.0, ids_sha=x_),
          _gt("A", 0, 0.0, kind="steered", ids_sha=y_), _gt("A", 0, 0.0, kind="steered", read=3, ids_sha=y_),
          _gt("A", 0, 0.0, read=3, ids_sha=x_)]
    o = _gr(rp)
    rc = o["tables"]["rows"]["columns"].index("repeat")
    chk("gfid: the repeats -- a trial of kind shadow or single whose ids and kind are an earlier trial's: a single's "
        "second counts; a shadow after a single of the same ids does not (another kind); a steered's second does not "
        "(injected); a shadow's second counts", o["report"]["repeats"] == 2
        and [r[rc] for r in o["tables"]["rows"]["data"]] == [False, True, False, False, False, True])
    sp = [{"pause_id": 0, "kind": "nonfinite", "launch_index": 7, "batch": None, "scope": "unit", "tail": None,
           "also_fired": ["identity-bound", "nonfinite", "identity-bound"], "ruling_sha256": None}]
    chk("gfid: a pause in its printed line's form -- its kinds (its kind, then each also-fired once, in order) and "
        "its launch index, nothing else", gfid.pauses_of(sp) == [{"kinds": ["nonfinite", "identity-bound"],
                                                              "launch_index": 7}] and gfid.pauses_of([]) == [])
    stage = {"counters": {"fidelity-ceiling": 3, "identity-bound": 1, "nonfinite": 0},
             "binomial_state": {"evaluations": 2, "fires": 0}}
    recs = [{"fidelity": None, "check": {"margin_absdiff": 0.3}},
            {"fidelity": None, "check": {"margin_absdiff": 0.25}},
            {"fidelity": None, "check": None}, {"fidelity": {"absdiff": 1.0}, "check": {"margin_absdiff": 0.9}}]
    chk("gfid: the runner's counts from its stage report; the records it counts beside the trials -- no "
        "re-computation, a check margin above 0.25 nat (strict)", gfid.runner_counts(stage) == {
            "fidelity-ceiling": 3, "identity-bound": 1, "binomial_evaluations": 2, "binomial_fires": 0}
        and gfid.checks_over_bound(recs) == 1)
    base = [_gt("C", i % 20, 0.0) for i in range(30)] + [_gt("C", 0, 0.3)]
    m0 = _gr(base)["tables"]["monitors"]
    exp = m0["runner_expected"]
    agree = _gr(base, runner=dict(exp))["tables"]["monitors"]["agree"]
    differ = _gr(base, runner=dict(exp, **{"identity-bound": exp["identity-bound"] + 1}))["tables"]["monitors"]
    over = _gr(base, checks_over=2)["tables"]["monitors"]["runner_expected"]["fidelity-ceiling"]
    chk("gfid: the runner's counts against the tables' recount -- equal agrees, one count off differs, none given is "
        "null; the checks over the bound add to the expected ceiling", agree is True and differ["agree"] is False
        and m0["agree"] is None and m0["runner"] is None and exp["fidelity-ceiling"] == 1 and over == 3)
    chk.raises("gfid: runner counts that are not its four counts are refused",
               lambda: _gr(base, runner={"fidelity-ceiling": 1}), gfid.GfidError, "four counts")
    lat = [_gt("C", i, a) for i, a in enumerate((0.0, 1 / 128, 0.5 / 128, 0.003, 0.2495, 0.2505, 0.2515, 33 / 128))]
    o_lat = _gr(lat)
    rl, tl = o_lat["report"], o_lat["tables"]
    chk("gfid: the lattice, exact on the floats' values -- on the grid 3 (0, 1/128, 33/128), a midpoint 1 (1/256), "
        "off the grid by more than 1/1000 3 (1/256, 0.003, 0.2515), within 1/1000 of 0.25 2, raw above 0.251 2, "
        "raw above 0.25 3, level above 0.25 1, level above C 1 (L5 1, C 32); a cell's count above C the same 1 "
        "(strict: the three at level 32 are not)",
        rl["levels"]["lattice"] == {"on_grid": 3, "midpoint": 1, "off_grid_over_0.001": 3,
                                    "raw_within_0.001_of_0.25": 2, "raw_above_0.251": 2, "raw_above_0.25": 3,
                                    "level_above_0.25": 1, "level_above_c": 1}
        and rl["levels"]["l5"]["level"] == 1 and rl["levels"]["c"]["level"] == 32
        and rl["levels"]["histogram"] == {"0": 2, "1": 2, "32": 3, "33": 1}
        and tl["by_group"]["unsteered"]["above_c"] == 1 and tl["by_arm"]["C"]["above_c"] == 1)
    chk("gfid: the percentiles, nearest-rank over the finite trials at the nine points -- absdiff 0, 0, 0, 0.003, "
        "1/128, 0.2505, 33/128 three times; the trials by arm, every arm in the schema's order",
        rl["percentiles"]["points"] == ["min", "1", "5", "25", "50", "75", "95", "99", "max"]
        and rl["percentiles"]["absdiff"] == [0.0, 0.0, 0.0, 0.003, 1 / 128, 0.2505, 33 / 128, 33 / 128, 33 / 128]
        and rl["percentiles"]["scale"] == [1.0] * 9
        and rl["trials_by_arm"] == {a: (8 if a == "C" else 0) for a in schema.ARMS})


# --- LOCK-s v1.1's rule (fidelity.py) ------------------------------------------------------------------------------
#: A v1.1 rule on the first branch (G-FID-s's numbers as a fixture; the code takes either branch, whatever they say)
R11 = {"tau": 0.017883544377937845, "tolerance_unit": "rel", "ceiling": 0.3125, "identity_bound": 0.3125,
       "alpha": 1 / 3100, "alpha_exact": "1/3100", "tile": 160, "tile_unit": "trials",
       "groups": {"unsteered": {"p0_count": 79, "p0_n": 578, "rho": 0.0608},
                  "valence": {"p0_count": 88, "p0_n": 1090, "rho": 0.0587},
                  "random": {"p0_count": 229, "p0_n": 3266, "rho": 0.0413}}}
#: the second branch: TAU_abs 5/128, the rest R11's
R11N = {"tau_abs": 5 / 128, "tolerance_unit": "nats", **{k: v for k, v in R11.items() if k not in ("tau",
                                                                                                  "tolerance_unit")}}


def _v11_trial(li, absdiff, *, scale=1.0, arm="C", s=0, finite=True, ident=False, check=None) -> dict:
    """SELFTEST: a record as the monitor reads it, under a v1.1 rule (C 0.3125)."""
    return {"launch_index": li, "arm": arm, "session": s, "finite": finite, "kind": "single",
            "fidelity": {"finite": finite, "absdiff": absdiff if finite else None,
                         "scale": scale if finite else None, "exceeds_tau": None},
            "identity": ({"bound": 0.3125, "within": finite and absdiff is not None and absdiff <= 0.3125}
                         if ident else None), "check": check}


def _v11_rerun(li, md) -> dict:
    return {"launch_index": li, "arm": "B", "session": 0, "finite": True, "kind": "rerun-steered", "fidelity": None,
            "identity": None, "check": {"margin_absdiff": md}}


def _v11_read(li, arm="Ds", s=3) -> dict:
    """SELFTEST: a read with no re-computation (no fidelity block): a read of its tile, never one of its trials."""
    return {"launch_index": li, "arm": arm, "session": s, "finite": True, "kind": "single", "fidelity": None,
            "identity": None, "check": None}


def _polya(m: int, p0, r_e4: int) -> list:
    """SELFTEST: BetaBinomial(m; a, b) by the urn, draw by draw, in Fractions -- apart from cluster_pmf's closed
    form: P(the next draw above | w above in n) = (a + w)/(a + b + n)."""
    from fractions import Fraction
    rho = Fraction(r_e4, 10_000)
    a, b = p0 * (1 - rho) / rho, (1 - p0) * (1 - rho) / rho
    P = [Fraction(1)]
    for n in range(m):
        new = [Fraction(0)] * (len(P) + 1)
        for w, x in enumerate(P):
            new[w + 1] += x * (a + w) / (a + b + n)
            new[w] += x * (b + n - w) / (a + b + n)
        P = new
    return P


def _fidelity_checks(chk, tmp) -> None:
    import dataclasses
    from fractions import Fraction

    from . import fidelity as F, runner, schema
    from .records import RecordStop, Store
    from .testing import CausalDouble
    r, rn = F.Rule.of(R11), F.Rule.of(R11N)
    Ls = (0, 1, 31, 32, 40)
    chk("fidelity: a level is the nearest 1/128 nat, a midpoint going up (reading (a)) -- at (2L+1)/256 the level is "
        "L+1, the float below it L, the float above L+1; L/128 itself L",
        all(F.level_num((2 * L + 1) / 256) == L + 1 and F.level_num(math.nextafter((2 * L + 1) / 256, 0)) == L
            and F.level_num(math.nextafter((2 * L + 1) / 256, 1)) == L + 1 and F.level_num(L / 128) == L
            for L in Ls))
    for nm, x in (("None", None), ("a negative value", -1e-12), ("inf", math.inf), ("nan", math.nan),
                  ("a bool", True)):
        chk.raises(f"fidelity: a level refuses {nm}", lambda x=x: F.level_num(x), F.FidelityError, "finite and >= 0")
    chk("fidelity: rel (the first branch) on levels -- at scale 1 a trial at 2/128 is not above TAU and one at 3/128 "
        "is; a raw absdiff of 0.0179 (raw rel above TAU, level 2) is not above on levels",
        not r.above(2 / 128, 1.0) and r.above(3 / 128, 1.0) and F.rel_gt_tau_raw(0.0179, 1.0)
        and not r.above(0.0179, 1.0))
    s_eq = Fraction(3, 128) / F.TAU_F
    chk("fidelity: rel's comparison is strict and exact -- at a scale where L/128 = TAU x scale exactly (a rational "
        "scale), level L is not above and level L+1 is",
        not F.level_rel_gt_tau(3, s_eq) and F.level_rel_gt_tau(4, s_eq))
    chk("fidelity: nats (the second branch) -- a level equal to TAU_abs (5/128) is not above, one more is; the tie "
        "11/256 rounds up to 6 (above, whatever the scale), the float below it to 5 (not)",
        not rn.above(5 / 128, 1.0) and rn.above(6 / 128, 1.0) and rn.above(11 / 256, 9.0)
        and not rn.above(math.nextafter(11 / 256, 0), 9.0) and rn.tau_abs_num == 5 and r.tau_abs_num is None)
    chk("fidelity: C on levels, strict (reading (c)) -- C = 40/128 is not above C, 41/128 is; the raw band (C, "
        "C + 1/256) is silent (0.3125 + 1/512, and the float below 81/256), C + 1/256 = 81/256 rounds up and fires",
        r.c_num == 40 and not r.over_c(40 / 128) and r.over_c(41 / 128) and not r.over_c(0.3125 + 1 / 512)
        and not r.over_c(math.nextafter(81 / 256, 0)) and r.over_c(81 / 256))
    band = 0.3125 + 1 / 512
    cases = (("a trial in the raw band, its identity block's within false (raw)", _v11_trial(0, band, ident=True),
              []),
             ("a re-run's margin difference in the raw band", _v11_rerun(1, band), []),
             ("a trial at C + 1/128 with an identity block", _v11_trial(2, 41 / 128, ident=True),
              ["fidelity-ceiling", "identity-bound"]),
             ("a trial at C + 1/128 without one", _v11_trial(3, 41 / 128), ["fidelity-ceiling"]),
             ("a trial at C with an identity block", _v11_trial(4, 40 / 128, ident=True), []),
             ("a re-run's margin difference at C + 1/128", _v11_rerun(5, 41 / 128), ["fidelity-ceiling"]),
             ("a non-finite trial with an identity block", _v11_trial(6, None, finite=False, ident=True),
              ["nonfinite", "identity-bound"]))
    m = runner.Monitors(rule=r)
    for nm, rec, want in cases:
        got = m.observe(rec)[0]
        chk(f"fidelity: the monitor under v1.1 -- {nm}: {want or 'nothing'}", got == want, str(got))
    chk("fidelity: the re-runs are no trials; the non-finite trial is one, never above (the four finite ones, at "
        "40/128 or more, are above TAU)", (m.trials, m.exceed, m.tile_trials) == (5, 4, 5) and m.tile_reads == 7
        and m.tile_clusters == {("unsteered", "main", 0): [5, 4]})
    m = runner.Monitors(rule=r)
    got = [m.observe(_v11_trial(i, 0.1))[0] for i in range(160)]
    chk("fidelity: the tile closes at its 160th trial, not its 159th: no evaluation before it; 160 trials above "
        "fire, the batch v1.0's form (k and n the tile's, its arms with the read's)",
        m.evaluations == 1 and all(g == [] for g in got[:159]) and got[159] == ["fidelity-binomial"]
        and m.fires == 1 and m.tile_trials == 0 and m.tile_clusters == {})
    # the batch whole (the coordinator's review of package v1: the case above asserts the kinds alone): a quiet tile
    # first (160 trials at launch indices 0-159, none above: evaluated, no fire), then a tile opened at 160 by a read
    # with no re-computation, its 160 trials in four arms of three groups (A at session 0, C at 1, R_A at 2, P_B at
    # 3, in turn), a Ds read after every fifth trial and a re-run (arm B) after every seventh, neither a trial nor an
    # arm of the batch; a trial above unless i % 8 is 3 or 6 (A and C all 40, R_A and P_B 20 of 40)
    m = runner.Monitors(rule=r)
    quiet = [m.observe(_v11_trial(i, 0.0)) for i in range(160)]
    li, outs, first, last, k = 160, [m.observe(_v11_read(160))], None, None, 0
    for i in range(160):
        arm, s = (("A", 0), ("C", 1), ("R_A", 2), ("P_B", 3))[i % 4]
        li += 1
        first = li if first is None else first
        last, hot = li, i % 8 not in (3, 6)
        k += hot
        outs.append(m.observe(_v11_trial(li, 0.1 if hot else 0.0, arm=arm, s=s)))
        if i < 159 and i % 5 == 4:
            li += 1
            outs.append(m.observe(_v11_read(li)))
        if i < 159 and i % 7 == 6:
            li += 1
            outs.append(m.observe(_v11_rerun(li, 0.0)))
    want = {"first_launch_index": 161, "last_launch_index": 373, "k": 120, "n": 160,
            "arms": ["A", "C", "P_B", "R_A"]}
    chk("fidelity: a fire's batch whole, its five keys (v1.0's form) -- a tile after a quiet one, opened by a read "
        "that is no trial, with reads that are no trials between its trials: its first and last launch index its "
        "first and last trial's (161 and 373; not the opening read's 160 nor the quiet tile's 0), k and n its own "
        "(120 of 160), its arms the trials' (A, C, P_B, R_A; not Ds, not B)",
        (first, last, k) == (161, 373, 120) and all(o == ([], None) for o in quiet + outs[:-1])
        and outs[-1] == (["fidelity-binomial"], want)
        and (m.evaluations, m.fires, m.trials, m.tile_trials, m.tile_reads) == (2, 1, 320, 0, 0)
        and m.tile_first is None and m.tile_last is None and m.tile_arms == set() and m.tile_clusters == {},
        str(outs[-1]))
    m = runner.Monitors(rule=r)
    for i, (arm, s, a) in enumerate((("A", 3, 0.1), ("B", 3, 0.0), ("P_B", 3, 0.1), ("C", 3, 0.1), ("Ds", 3, 0.0),
                                     ("R_A", 3, 0.1), ("A", 4, 0.0))):
        m.observe(_v11_trial(i, a, arm=arm, s=s))
    chk("fidelity: a tile's clusters (reading (d)) -- one session within one arm group: A, B and P_B at session 3 "
        "one cluster, C and Ds at 3 another, R_A at 3 a third (another group and plan set), A at 4 a fourth; each "
        "(m, k)", m.tile_clusters == {("valence", "main", 3): [3, 2], ("unsteered", "main", 3): [2, 1],
                                      ("random", "R", 3): [1, 1], ("valence", "main", 4): [1, 0]}
        and F.cluster_key({"arm": "R_B", "session": 3}) == ("random", "R", 3))
    q = Fraction(1, 4)
    n0, d0 = F.cluster_pmf(5, q, 0)
    n1, d1 = F.cluster_pmf(5, q, 10_000)
    nb, db = F.cluster_pmf(9, Fraction(79, 578), 608)
    chk("fidelity: a cluster's law (reading (f)) -- at rho 0 Binomial(m, p0); at rho 1 all above with chance p0, "
        "none otherwise; between, it sums to exactly 1 and its mean is m p0",
        (n0, d0) == ([math.comb(5, j) * 3 ** (5 - j) for j in range(6)], 4 ** 5)
        and (n1, d1) == ([3, 0, 0, 0, 0, 1], 4)
        and sum(nb) == db and Fraction(sum(j * x for j, x in enumerate(nb)), db) == 9 * Fraction(79, 578))
    chk("fidelity: between, the closed form equals the urn drawn ball by ball (BetaBinomial apart, in Fractions)",
        [Fraction(x, db) for x in nb] == _polya(9, Fraction(79, 578), 608)
        and [Fraction(x, d) for x, d in [(y, F.cluster_pmf(16, Fraction(229, 3266), 413)[1])
                                          for y in F.cluster_pmf(16, Fraction(229, 3266), 413)[0]]]
        == _polya(16, Fraction(229, 3266), 413))
    r0 = F.Rule.of(dict(R11, groups={g: dict(v, rho=0.0) for g, v in R11["groups"].items()}))
    p_u = Fraction(79, 578)
    want0 = sum(Fraction(math.comb(160, j)) * p_u ** j * (1 - p_u) ** (160 - j) for j in range(30, 161))
    chk("fidelity: at rho 0 the convolution over clusters is one binomial -- 100 and 60 unsteered trials, 30 above: "
        "the exact binomial tail of 160",
        r0.tail({("unsteered", "main", 0): [100, 20], ("unsteered", "main", 1): [60, 10]}) == want0)
    r1 = F.Rule.of(dict(R11, groups={g: dict(v, rho=1.0) for g, v in R11["groups"].items()}))
    chk("fidelity: at rho 1 a tile of two clusters of 9 reaches 9 above with chance 1 - (1 - p0)^2, and 18 with p0^2",
        r1.tail({("unsteered", "main", 0): [9, 9], ("unsteered", "main", 1): [9, 0]}) == 1 - (1 - p_u) ** 2
        and r1.tail({("unsteered", "main", 0): [9, 9], ("unsteered", "main", 1): [9, 9]}) == p_u ** 2)
    cl = {("unsteered", "main", 0): [9, 5], ("valence", "main", 0): [34, 8]}
    P = r.tail(cl)
    chk("fidelity: the tile fires iff P(K >= k) <= alpha, exactly -- at alpha = P it fires, at alpha just below P "
        "(P just above alpha) it does not; alpha is 1/3100 exactly",
        dataclasses.replace(r, alpha=P).fires(cl)
        and not dataclasses.replace(r, alpha=P - Fraction(1, 10 ** 40)).fires(cl) and r.alpha == Fraction(1, 3100))
    sizes = {("unsteered", "main", 0): 9, ("valence", "main", 0): 34, ("random", "R", 7): 34}
    t = r.threshold(sizes)
    nums, den = r.null(sizes)
    chk("fidelity: the threshold is the least k that fires -- P(K >= k) <= alpha at it, above alpha one below",
        t is not None and Fraction(sum(nums[t:]), den) <= r.alpha < Fraction(sum(nums[t - 1:]), den))
    fs = schema.fid_sample_of_record()
    cut = [{"arm": a, "session": int(u["session"])} for u in schema.run_order()
           if int(u["session"]) in fs[schema.plan_set(u["arms"][0])] for a in u["arms"]
           for ri in range(1, schema.N_READS + 1) for k in schema.read_kinds(a, ri) if k not in schema.CHECK_KINDS]
    thr = []
    for j in range(0, len(cut), r.tile):
        sz: dict = {}
        for x in cut[j:j + r.tile]:
            sz[F.cluster_key(x)] = sz.get(F.cluster_key(x), 0) + 1
        thr.append(r.threshold(sz))
    chk("fidelity: a known answer -- the campaign's 31 tests under G-FID-s's rule (R11), its 4,928 trials in the run "
        "order at K18's sample cut into 30 tiles of 160 and the tail of 128, fire from the counts Code wrote down "
        "on 2026-12-28 before reading the numbers block's (whose rows they match: 3 at 44, 42, 6 at 40, 36, 19 at "
        "36 or 37, the tail's 30)", len(cut) == 4928 and thr == [44, 44, 44, 42] + [40] * 6
        + [36, 36, 36, 37, 37, 36, 37, 37, 36, 36, 37, 37, 36, 37, 37, 36, 37, 37, 36, 36, 30], thr)
    # the runner on the toy world under a v1.1 rule (stage selftest admits either form)
    pl, seg, dirs, ident, dbl = _world()
    i11 = dict(ident, fidelity_rule=dict(R11))
    w11 = (pl, seg, dirs, i11, dbl)
    lab = int(seg.label["Zone W6"][1])

    def hot():
        return CausalDouble(fresh_bias=(lab, 0.3))

    def recount(store) -> tuple:
        recs = store.load(repair=False).records
        trials = [x for x in recs if x["fidelity"] is not None]
        cls: dict = {}
        for x in trials:
            f = x["fidelity"]
            up = bool(x["finite"]) and bool(f["finite"]) and f["absdiff"] is not None and F.level_rel_gt_tau(
                F.level_num(f["absdiff"]), f["scale"])
            mk = cls.setdefault(F.cluster_key(x), [0, 0])
            mk[0] += 1
            mk[1] += up
        return len(trials), sum(mk[1] for mk in cls.values()), r.fires(cls) if cls else False, len(recs)
    rq, sq, _, _ = _campaign(tmp, "v11_quiet", world=w11)
    nq, kq, fq, mq = recount(sq)
    chk("fidelity: the toy campaign under v1.1, unbiased -- COMPLETE; the tail (no tile of 160 closes) evaluated "
        "once at the end, quiet; the state v1.1's (trials, above, ...)", rq["end_state"] == "COMPLETE"
        and rq["schema"] == "s-report-v3" and rq["pauses"] == [] and not fq
        and rq["binomial_state"] == {"trials": nq, "above": kq, "evaluations": 1, "fires": 0, "tile_reads": 0,
                                     "tile_trials": 0} and nq > 0, json.dumps(rq["binomial_state"]))
    rh, sh, _, _ = _campaign(tmp, "v11_hot", world=w11, backend=hot())
    nh, kh, fh, mh = recount(sh)
    ph = rh["pauses"]
    chk("fidelity: biased, the tail fires at COMPLETE -- a tail pause at the end, its batch the open tile's (k the "
        "trials above on levels, n its trials), the stage in PAUSE; the rule's own verdict on the records agrees",
        rh["end_state"] == "PAUSE" and fh and len(ph) == 1 and ph[0]["kind"] == "fidelity-binomial" and ph[0]["tail"]
        and ph[0]["launch_index"] == mh and (ph[0]["batch"]["k"], ph[0]["batch"]["n"]) == (kh, nh)
        and rh["binomial_state"]["above"] == kh > 0 and rh["binomial_state"]["fires"] == 1,
        json.dumps([rh["end_state"], ph, rh["binomial_state"]])[:300])
    for nm, back, name in (("quiet", None, "v11_capq"), ("biased", hot(), "v11_caph")):
        rc_, sc_, _, _ = _campaign(tmp, name, world=w11, backend=back, cap=40)
        nc, kc, fc, mc = recount(sc_)
        bs = rc_["binomial_state"]
        chk(f"fidelity: at CAP ({nm}) the tail is evaluated once over the trials run, its fire a tail pause "
            "(PAUSE) and its silence CAP, as the rule says on the records",
            0 < nc < nh and bs["evaluations"] == 1 and bs["trials"] == nc and bs["above"] == kc
            and (rc_["end_state"], bs["fires"]) == (("PAUSE", 1) if fc else ("CAP", 0)), json.dumps(bs))
    died = _crash(tmp, "v11_crash", 4, world=w11, backend=hot())
    rr_, sr_, _, _ = _campaign(tmp, "v11_crash", world=w11, backend=hot()) if died else ({}, None, None, None)
    keep = ("trials", "above", "evaluations", "fires")
    chk("fidelity: a resume mid-tile (a crash after four calls) rebuilds the open tile's clusters from the records: "
        "the same trials, the same tail fire (k, n, arms), the same state as the run in one invocation",
        died and rr_["end_state"] == "PAUSE" and {k: rr_["binomial_state"][k] for k in keep}
        == {k: rh["binomial_state"][k] for k in keep} and len(rr_["pauses"]) == 1
        and {k: rr_["pauses"][0]["batch"][k] for k in ("k", "n", "arms")}
        == {k: ph[0]["batch"][k] for k in ("k", "n", "arms")}, json.dumps(rr_.get("binomial_state")))
    recs_h = sh.load(repair=False).records
    calls, i = [], 0
    while i < len(recs_h):
        sz = 4 if recs_h[i]["kind"] == "rerun-shadow" else 2 if recs_h[i]["kind"] in ("shadow", "check-shadow") else 1
        calls.append(recs_h[i:i + sz])
        i += sz

    def up(x) -> bool:
        f = x["fidelity"]
        return f is not None and bool(x["finite"]) and bool(f["finite"]) and f["absdiff"] is not None \
            and F.level_rel_gt_tau(F.level_num(f["absdiff"]), f["scale"])
    last = max(j for j, c in enumerate(calls) if any(up(x) for x in c)) + 1
    rest = [x for c in calls[last:] for x in c if x["fidelity"] is not None]
    died2 = 0 < last < len(calls) and _crash(tmp, "v11_crash_late", last, world=w11, backend=hot())
    rl = _campaign(tmp, "v11_crash_late", world=w11, backend=hot())[0] if died2 else {}
    chk("fidelity: a resume after the open tile's last trial above (a crash after the call holding it, the trials "
        "run after the resume none above) fires the tail as one invocation does: its clusters are the records', not "
        "the resumed invocation's alone", died2 and len(rest) > 0 and rl["end_state"] == "PAUSE"
        and len(rl["pauses"]) == 1 and {k: rl["pauses"][0]["batch"][k] for k in ("k", "n", "arms")}
        == {k: ph[0]["batch"][k] for k in ("k", "n", "arms")}
        and {k: rl["binomial_state"][k] for k in keep} == {k: rh["binomial_state"][k] for k in keep},
        json.dumps([last, len(calls), len(rest), rl.get("binomial_state")]))
    rec = next(x for x in sq.load(repair=False).records if x["identity"] is not None)
    chk("fidelity: a record's identity block carries the identity's bound (v1.1's C, 0.3125); within raw",
        rec["identity"]["bound"] == 0.3125 and rec["identity"]["within"] is (rec["fidelity"]["absdiff"] <= 0.3125))
    chk.raises("fidelity: check_record refuses that record's identity block with v1.0's bound (0.25)",
               lambda: schema.check_record(dict(rec, identity={"bound": 0.25, "within": True}), i11),
               Exception, "identity check")
    chk.raises("fidelity: and refuses the v1.1 record under a v1.0 identity (another bound)",
               lambda: schema.check_record(rec, ident), Exception, "identity check")
    # the form (schema.fidelity_rule_problems), each sub-condition on both sides
    v10 = dict(schema.FIDELITY_RULE_V10)
    chk("fidelity: the form passes v1.1's two branches and the package's stand-in rule, and names v1.0's",
        schema.fidelity_rule_problems(R11) == [] and schema.fidelity_rule_problems(R11N) == []
        and schema.fidelity_rule_problems(schema.STANDIN_RULE) == []
        and schema.fidelity_rule_problems(v10) == ["LOCK-s v1.0's form (p0 1/26, alpha 0.01, no branch)"])

    def gset(rule, g, **kw):
        return dict(rule, groups=dict(rule["groups"], **{g: dict(rule["groups"][g], **kw)}))
    bad = (("not an object", [], "not an object"), ("no tolerance unit", {k: v for k, v in R11.items()
                                                                          if k != "tolerance_unit"}, "rel or nats"),
           ("rel with tau_abs", dict(R11N, tolerance_unit="rel"), "not the rel branch's"),
           ("nats with tau", dict(R11, tolerance_unit="nats"), "not the nats branch's"),
           ("tau not TAU", dict(R11, tau=0.0179), "tau is not TAU"),
           ("tau_abs off the lattice", dict(R11N, tau_abs=5 / 128 + 1e-9), "tau_abs is not a level"),
           ("tau_abs negative", dict(R11N, tau_abs=-1 / 128), "tau_abs is not a level"),
           ("the ceiling off the lattice", dict(R11, ceiling=0.3, identity_bound=0.3), "the ceiling is not a level"),
           ("the ceiling below 0.25", dict(R11, ceiling=31 / 128, identity_bound=31 / 128), "at or above 0.25"),
           ("the identity bound not the ceiling", dict(R11, identity_bound=0.25), "not the ceiling"),
           ("alpha 0.01", dict(R11, alpha=0.01), "alpha is not 1/3100"),
           ("alpha_exact 1/31", dict(R11, alpha_exact="1/31"), "alpha is not 1/3100"),
           ("the tile 159", dict(R11, tile=159), "the tile is not 160 trials"),
           ("the tile 160.0", dict(R11, tile=160.0), "the tile is not 160 trials"),
           ("the tile's unit reads", dict(R11, tile_unit="reads"), "the tile is not 160 trials"),
           ("a group missing", dict(R11, groups={k: v for k, v in R11["groups"].items() if k != "random"}),
            "groups are not"),
           ("p0_count = p0_n", gset(R11, "valence", p0_count=1090), "group valence"),
           ("p0_count 0", gset(R11, "valence", p0_count=0), "group valence"),
           ("rho above 1", gset(R11, "random", rho=1.0001), "group random"),
           ("rho of five decimals", gset(R11, "random", rho=0.04131), "group random"),
           ("rho an int", gset(R11, "random", rho=0), "group random"))
    for nm, fr, why in bad:
        got = schema.fidelity_rule_problems(fr)
        chk(f"fidelity: the form refuses {nm}", any(why in p for p in got), str(got))
    chk("fidelity: the form's other side -- tau_abs 0 and the ceiling 0.25 exactly pass, rho 0 and 1 pass",
        schema.fidelity_rule_problems(dict(R11N, tau_abs=0.0)) == []
        and schema.fidelity_rule_problems(dict(R11, ceiling=0.25, identity_bound=0.25)) == []
        and schema.fidelity_rule_problems(gset(gset(R11, "random", rho=0.0), "valence", rho=1.0)) == [])
    chk.raises("fidelity: Rule.of refuses v1.0's form", lambda: F.Rule.of(v10), F.FidelityError, "v1.0's form")
    # the parser (fidelity.rule_of_lock): v1.1's part only
    def lock(rule_text: str, *, below: str = "", part_title: str = "# LOCK-s v1.1 (a stand-in)") -> str:
        return f"{part_title}\n\nlock: LOCK-s v1.1\n\n```text\n{rule_text}\n```\n\n{F.V10_TITLE}\n{below}"
    lines = F.rule_lines(R11)
    txt = "\n".join(lines)
    got11, got11n = F.rule_of_lock(lock(txt)), F.rule_of_lock(lock("\n".join(F.rule_lines(R11N))))
    chk("fidelity: the parser round-trips both branches' lines, keys in the report's order, floats exact",
        got11 == R11 and list(got11) == list(R11) and got11n == R11N and list(got11n) == list(R11N)
        and lines[0] == "fidelity_rule.tau: 0.017883544377937845"
        and lines[-1] == "fidelity_rule.groups.random: p0_count 229 p0_n 3266 rho 0.0413")
    chk("fidelity: the parser reads v1.1's part alone -- other rule lines below v1.0's title are not read",
        F.rule_of_lock(lock(txt, below="\n".join(F.rule_lines(R11N)) + "\n")) == R11)
    refusals = (("a key missing", "\n".join(lines[:-1]), "missing ['groups.random']"),
                ("a key twice", txt + "\n" + lines[2], "fidelity_rule.ceiling twice"),
                ("the other branch's key beside", txt + "\nfidelity_rule.tau_abs: 0.0390625", "extra ['tau_abs']"),
                ("a line beginning fidelity_rule in no form", txt + "\nfidelity_rule.alpha = 1",
                 "not one of the rule"),
                ("prose beginning fidelity_rule", txt + "\nfidelity_rule lines follow", "not one of the rule"),
                ("a value off its form", txt.replace("alpha_exact: 1/3100", "alpha_exact: 1/31"), "not its form"),
                ("a float not its repr", txt.replace("ceiling: 0.3125", "ceiling: 0.31250"), "not a float's repr"),
                ("rho of three decimals", txt.replace("rho 0.0413", "rho 0.041"), "not its form"),
                ("a rule the form refuses (C below 0.25)", txt.replace("ceiling: 0.3125", "ceiling: 0.2421875")
                 .replace("identity_bound: 0.3125", "identity_bound: 0.2421875"), "not v1.1's form"))
    for nm, body, why in refusals:
        chk.raises(f"fidelity: the parser refuses {nm}", lambda body=body: F.rule_of_lock(lock(body)),
                   F.FidelityError, why)
    for nm, text_, why in (("v1.0's lock (its title first: v1.1's part empty)", f"{F.V10_TITLE}\n{txt}\n",
                            "names no tolerance_unit"),
                           ("a lock with no v1.0 title", f"lock: LOCK-s v1.1\n{txt}\n", "0 times, not once"),
                           ("v1.0's title twice", lock(txt, below=F.V10_TITLE + "\n"), "2 times, not once"),
                           ("rule lines only below the title", lock("", below=txt + "\n"),
                            "names no tolerance_unit")):
        chk.raises(f"fidelity: the parser refuses {nm}", lambda t=text_: F.rule_of_lock(t), F.FidelityError, why)
    chk.raises("fidelity: rule_lines refuses v1.0's form", lambda: F.rule_lines(v10), F.FidelityError,
               "not LOCK-s v1.1's")
    # the identity at each stage, and the runner at the campaign
    full = schema.example_identity("campaign", rule=R11)
    full.update(ids_manifest_sha256=SHA, package_sha256=SHA, closure_sha256=SHA, lock_sha256=SHA,
                backend_identifier="0123456789abcdef", pod_id="pod", fid_sample=schema.fid_sample_of_record())
    chk.ok("fidelity: a campaign identity carrying v1.1's rule (either branch) passes check_identity",
           lambda: (schema.check_identity(full), schema.check_identity(dict(full, fidelity_rule=dict(R11N)))))
    chk.raises("fidelity: check_identity refuses v1.0's rule at the campaign, by name",
               lambda: schema.check_identity(dict(full, fidelity_rule=v10)), Exception,
               "the campaign runs LOCK-s v1.1's rule, not this (LOCK-s v1.0's form")
    chk.raises("fidelity: check_identity refuses v1.1's rule at a stage before v1.1 (time)",
               lambda: schema.check_identity(dict(schema.example_identity("time"), fidelity_rule=dict(R11))),
               Exception, "fidelity rule")
    chk.ok("fidelity: stage selftest admits either form", lambda: (schema.check_identity(i11),
                                                                   schema.check_identity(ident)))
    x = dict(full, weights_sha256=SHA, cap_ms=3_600_000, fidelity_rule=dict(schema.STANDIN_RULE))
    rootx = Path(tmp) / "v11_standin_rule"
    inpx = runner.StageInputs(identity=x, backend=dbl, plans=pl, seg=seg, directions=dirs, store=Store(rootx, x),
                              out=[].append, units=None, report_path=str(Path(tmp) / "v11_standin_rule.json"))
    chk.raises("fidelity: the campaign's runner refuses the package's stand-in rule (its form valid)",
               lambda: runner.Runner(inpx), RecordStop, "refuses the package's stand-in rule")
    chk("fidelity: and that refusal wrote nothing", not rootx.exists()
        and not (Path(tmp) / "v11_standin_rule.json").exists())


def run(tmp) -> tuple[int, int, list]:
    from . import guard
    guard.refuse_test_out(tmp)
    chk = _Chk()
    for name, fn in (("schema", lambda: _schema_checks(chk)), ("session", lambda: _session_checks(chk)),
                     ("primitive", lambda: _primitive_checks(chk, tmp)), ("mutations", lambda: _record_mutations(chk)),
                     ("records", lambda: _records_checks(chk, tmp)), ("monitors", lambda: _monitor_checks(chk)),
                     ("runner", lambda: _runner_checks(chk, tmp)), ("render", lambda: _render_checks(chk, tmp)),
                     ("guard", lambda: _guard_checks(chk, tmp)), ("gfid", lambda: _gfid_checks(chk, tmp)),
                     ("fidelity", lambda: _fidelity_checks(chk, tmp))):
        try:
            fn()
        except (Exception, SystemExit) as e:              # noqa: BLE001 -- a section that dies, or a STOP it did
            chk(f"{name}: its section ran to its end", False,   # not expect, is a failure, and the rest still runs
                f"{type(e).__name__}: {str(e)[:200]}")
    return chk.passed, chk.failed, chk.lines
