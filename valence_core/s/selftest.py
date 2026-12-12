"""PROPOSAL-s -- the package self-test (SELFTEST-ONLY). Model-free: the numpy causal double, synthetic segments,
character tokenizers and the committed pool; every output under a temporary folder outside the repository.

``run(tmp)`` returns (passed, failed, lines); the driver's ``--selftest`` prints the lines and exits 0 iff none
failed. Each check names what it shows; a refusal is checked by its message where the law has a sibling.
"""
from __future__ import annotations

import copy
import functools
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
    chk("schema: the seat's amendments 1 and 2 (2026-12-05) -- the forms are named s-read-v2, s-report-v2 and "
        "s-invocation-v1, and the fidelity rule's tile unit is trials",
        (schema.RECORD_SCHEMA, runner.REPORT_SCHEMA, schema.INVOCATION_SCHEMA, schema.TILE_UNIT)
        == ("s-read-v2", "s-report-v2", "s-invocation-v1", "trials")
        and ident["record_schema"] == "s-read-v2" and ident["fidelity_rule"]["tile_unit"] == "trials")
    chk("schema: Q1 (ii) (the seat, 2026-12-11) -- the identity's one form is named s-identity-v3, 25 keys holding "
        "cap_ms and weights_sha256; the example holds neither value at stage selftest and the package's stand-ins at "
        "a stage of record", (schema.IDENTITY_SCHEMA, ident["schema"]) == ("s-identity-v3", "s-identity-v3")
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
    for stage in schema.PINNED_STAGES:
        for k in ("weights_sha256", "cap_ms"):
            chk.raises(f"schema: a {stage} identity without {k} is refused (C-1 item 3; Q1 (ii))",
                       lambda x=dict(full, stage=stage, **{k: None}): schema.check_identity(x),
                       schema.SchemaError, f"{k} is not set at a stage of record")
    for k in ("ids_manifest_sha256", "package_sha256", "closure_sha256", "lock_sha256", "backend_identifier",
              "pod_id"):                                     # review 1's r14: each of the six pins, alone
        chk.raises(f"schema: a campaign identity without {k} is refused (every pin of record)",
                   lambda x=dict(full, **{k: None}): schema.check_identity(x), schema.SchemaError,
                   f"{k} is not set at a stage of record")
    chk.ok("schema: a time identity holding every pin of record passes",
           lambda: schema.check_identity(dict(full, stage="time")))
    chk.ok("schema: at stage selftest or gver-trial weights_sha256 and cap_ms may each be None",
           lambda: [schema.check_identity(dict(ident, stage=s, weights_sha256=None, cap_ms=None))
                    for s in ("selftest", "gver-trial")])
    v2 = {k: ("s-identity-v2" if k == "schema" else v) for k, v in full.items() if k != "weights_sha256"}
    for nm, x, text in (
            ("v2's form (its 24 keys, its name)", v2, "keys"),
            ("v2's 24 keys under v3's name", dict(v2, schema="s-identity-v3"), "keys"),
            ("v3's keys under v2's name", dict(full, schema="s-identity-v2"), "schema, unit or stage"),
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


def run(tmp) -> tuple[int, int, list]:
    from . import guard
    guard.refuse_test_out(tmp)
    chk = _Chk()
    for name, fn in (("schema", lambda: _schema_checks(chk)), ("session", lambda: _session_checks(chk)),
                     ("primitive", lambda: _primitive_checks(chk, tmp)), ("mutations", lambda: _record_mutations(chk)),
                     ("records", lambda: _records_checks(chk, tmp)), ("monitors", lambda: _monitor_checks(chk)),
                     ("runner", lambda: _runner_checks(chk, tmp)), ("render", lambda: _render_checks(chk, tmp)),
                     ("guard", lambda: _guard_checks(chk, tmp))):
        try:
            fn()
        except (Exception, SystemExit) as e:              # noqa: BLE001 -- a section that dies, or a STOP it did
            chk(f"{name}: its section ran to its end", False,   # not expect, is a failure, and the rest still runs
                f"{type(e).__name__}: {str(e)[:200]}")
    return chk.passed, chk.failed, chk.lines
