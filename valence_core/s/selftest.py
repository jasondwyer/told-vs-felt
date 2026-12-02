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


def _campaign(tmp, name, *, units=UNITS, cap=None, rulings=None, backend=None, world=None):
    from . import runner
    from .records import Store
    plans, seg, dirs, ident, dbl = world or _world()
    out: list = []
    store = Store(Path(tmp) / name, ident, units)
    ticks = itertools.count()
    inp = runner.StageInputs(identity=ident, backend=backend or dbl, plans=plans, seg=seg, directions=dirs,
                             store=store, out=out.append, clock=lambda: next(ticks) * 0.001, cap_ms=cap,
                             rulings=rulings or {}, units=units, report_path=str(Path(tmp) / f"{name}.report.json"))
    rep = runner.Runner(inp).run()
    return rep, store, out, (plans, seg, dirs, ident, dbl)


def _standing(rep):
    return [(p["kind"], p["launch_index"]) for p in rep["standing"]]


# --- schema ------------------------------------------------------------------------------------------------------
def _schema_checks(chk) -> None:
    from . import schema
    order = schema.run_order()
    chk("schema: 1,920 units in the run order", len(order) == 1920, str(len(order)))
    chk("schema: the order opens with (A, B) session 0 and ends with (R_A, R_B) rand_23 session 39",
        order[0]["unit_id"] == "A+B|valence|0" and order[-1]["unit_id"] == "R_A+R_B|rand_23|39")
    groups = [u["unit_id"].split("|")[0] for u in order]
    firsts = [g for i, g in enumerate(groups) if i == 0 or groups[i - 1] != g]
    chk("schema: the groups run in §2.3's order, each once", firsts == ["A+B", "C", "Cs", "D", "Ds", "P_A+P_B",
                                                                         "R_A+R_B"], str(firsts))
    pr = schema.planned_records()
    chk("schema: 51,840 records, 2,560 checks, 49,280 counted, 20,160 capture rows",
        (pr["total"], pr["checks"], pr["counted"], pr["capture_rows"]) == (51840, 2560, 49280, 20160), str(pr))
    slots = schema.unit_slots(order[0])
    chk("schema: a pair unit's slots are the master's 18 then the yoke's 18, its read 1 a check pair",
        len(slots) == 36 and slots[18:20] == ["B|valence|0|1|check-shadow", "B|valence|0|1|check-steered"]
        and slots[0] == "A|valence|0|1|shadow")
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
            ("a wrong run order", lambda d: d.__setitem__("run_order_sha256", "0" * 64), "run order"),
            ("a missing direction", lambda d: d["directions"].pop("rand_05"), "directions"),
            ("another record schema", lambda d: d.__setitem__("record_schema", "x"), "record schema"),
            ("another read window", lambda d: d.__setitem__("read_window", 2048), "read window")):
        x = copy.deepcopy(ident)
        mut(x)
        chk.raises(f"schema: an identity with {nm} is refused", lambda x=x: schema.check_identity(x),
                   schema.SchemaError, text)
    full = copy.deepcopy(ident)
    full.update(stage="campaign", ids_manifest_sha256=SHA, package_sha256=SHA, closure_sha256=SHA, lock_sha256=SHA,
                backend_identifier="0123456789abcdef", pod_id="pod", fid_sample=schema.fid_sample_of_record())
    chk.ok("schema: a campaign identity holding every pin of record passes", lambda: schema.check_identity(full))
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
    p.write_bytes(snap[p.name] + b'{"schema":"s-read-v1","read_')
    chk.raises("records: a torn tail refuses a replay without repair", lambda: store.load(repair=False), RecordStop,
               "torn tail")
    ld2 = store.load()
    ab = p.with_name(p.name + ".abandoned")
    chk("records: the torn tail is moved aside whole", ab.exists() and ab.read_bytes() == b'{"schema":"s-read-v1","read_'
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
    chk("monitors: p0 = 0 fires at the tile's last read, then the tile resets",
        got == [[], [], [], ["fidelity-binomial"]] and m.tile_reads == 0 and m.fires == 1)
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
    from .records import RecordStop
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
    # resume after a cap equals the uninterrupted run, read for read
    rep2, _, _, _ = _campaign(tmp, "capped", cap=40)
    chk("runner: a small cap ends the stage CAP", rep2["end_state"] == "CAP" and rep2["cap"]["hit"], rep2["end_state"])
    rep3, store3, _, _ = _campaign(tmp, "capped")
    l3 = store3.load(repair=False)
    same = [(r["read_id"], r["ids_sha"], r["margin"], r["pick"]) for r in l3.records] == \
           [(r["read_id"], r["ids_sha"], r["margin"], r["pick"]) for r in ld.records]
    chk("runner: the resume after the cap completes, every read equal to the uninterrupted run",
        rep3["end_state"] == "COMPLETE" and same)
    # a resume whose segments compose other ids is a STOP at replay
    w = _world()
    bad_seg = copy.deepcopy(w[1])
    key = ("main", 0, "S", 0)
    pas = dict(bad_seg.passage)
    pas[key] = (pas[key][0] + 1,) + tuple(pas[key][1:])
    bad = S.Segments(zone=bad_seg.zone, reinforced=bad_seg.reinforced, choice=bad_seg.choice, label=bad_seg.label,
                     passage=pas, close=bad_seg.close)
    _campaign(tmp, "reseg", cap=40)
    chk.raises("runner: a resume whose segments compose other ids is a STOP", lambda: _campaign(
        tmp, "reseg", world=(w[0], bad, w[2], w[3], w[4])), RecordStop, "rebuilt ids")
    # a crash inside the last pair's append: the torn pair is set aside and re-run
    shutil.copytree(Path(tmp) / "full", Path(tmp) / "torn")
    shutil.copy(Path(tmp) / "full.report.json", Path(tmp) / "torn.report.json")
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
    chk.raises("runner: a ruling that names no pause is refused", lambda: _campaign(tmp, "pause", world=w,
                                                                                   rulings={3: SHA}),
               RecordStop, "name no pause")
    rep7, _, _, _ = _campaign(tmp, "pause", world=w, rulings={0: SHA})
    chk("runner: one ruling covers the pair's pause; the resume completes", rep7["end_state"] == "COMPLETE"
        and rep7["pauses"][0]["ruling_sha256"] == SHA, json.dumps(rep7)[:200])
    # a recorded pause the replay does not reproduce is a STOP
    rp = Path(tmp) / "pause.report.json"
    r = json.loads(rp.read_text())
    r["pauses"][0]["launch_index"] += 2
    rp.write_text(json.dumps(r))
    chk.raises("runner: a recorded pause the records do not reproduce is a STOP", lambda: _campaign(
        tmp, "pause", world=w, rulings={0: SHA}), RecordStop, "reproduce")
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
        nsch.TAU = 1e-12                                       # every re-computation an exceedance, none above C
        runner.Monitors = functools.partial(real_mon, tile=10 ** 9, p0_count=0)
        small = CausalDouble(fresh_bias=(int(seg.label["Zone W6"][1]), 0.001))
        rept, _, _, _ = _campaign(tmp, "tail", units=UNITS[:1], backend=small)
        chk("runner: the stage's tail is evaluated at COMPLETE", rept["end_state"] == "PAUSE"
            and _standing(rept) == [("fidelity-binomial", 36)] and rept["pauses"][0]["tail"], json.dumps(rept)[:200])
        repc, _, _, _ = _campaign(tmp, "tailcap", units=UNITS[:1], backend=small, cap=10)
        chk("runner: the stage's tail is evaluated at CAP too", repc["end_state"] == "PAUSE"
            and _standing(repc)[0][0] == "fidelity-binomial" and repc["cap"]["hit"], json.dumps(repc)[:200])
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
