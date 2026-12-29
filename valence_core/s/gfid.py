"""PROPOSAL-s step 11 -- G-FID-s's report: one pure function over the stage's trials in launch order.

After the run nothing can be recomputed without opening blind records, so a later choice by the seat must be
answerable from the stage's outputs alone (the coordinating session's notes of 2026-12-27). ``report`` takes the
trials (the stage's re-computed reads in launch order: arm, kind, read, session, direction, absdiff, scale, finite,
ids_sha, launch_index), the end state and the runner's own counts, and returns two documents (the seat's answers on
the false pauses of 2026-12-27, §4; the coordinating session's spec of the outputs, version 2):
  report  readable, ``data/s/gfid/gfid_report.json``: counts and §3's numbers only, pooled and by arm group; no unit
          id, session, direction or tile, and no place in the launch order (a PAUSE is its end state alone; the
          pause's kinds and launch index are on the stage's printed line, and in full in its blind stage report);
  tables  blind with the records until s's VERDICTS and written beside them: every table per trial, by arm, kind,
          direction, session, unit and tile, each under a key of its own, so that one can be opened alone.
This module imports the standard library, the package's schema and the rule's one module, fidelity.py, whose
arithmetic it uses under the names it first wrote here (LOCK-s v1.1 moved them there verbatim, but for the
error's name; ``GfidError`` is that error). Importing it loads the package's ``__init__``, numpy among it, and
never torch, transformers or a box. Every comparison is exact, in integers or in Fractions of the records'
floats; a float in the output is for reading only.

The rule of v1.1 (the seat's raw of 2026-12-27, §3, with the three bullets its answers on the false pauses change):
  units  the launch order's (``launch_unit``): one session under one of C, Cs, D, Ds (9 trials); one yoked pair of
         one session (34 trials), A and B, P_A and P_B, R_A and R_B under one direction;
  rho_g  the largest of rho-hat over the group's units, rho-hat over the units of all three groups in one table and,
         for the random group, (135/33) x rho-hat over its 24 direction blocks (a direction's trials one unit),
         capped at 1; each rho-hat by §3's formula, floored at 0, 0 at 0/0, to four decimals, exact, half up; the
         third term from that four-decimal value, to four decimals after the product (``rho_directions_e4``);
         p0_g = (k_g + 1)/(n_g + 2), counted on levels;
  tile   160 trials in launch order; one cluster per session (the plan's set and index) and arm group in the tile
         (``cluster_key``), K ~ BetaBinomial(m; a_g, b_g), Binomial at rho_g = 0, all or none at rho_g = 1; K the sum
         over the tile's clusters, exact by convolution; the tile fires iff P(K >= k) <= 1/3100.
Code's readings of 2026-12-27, standing (the seat's answers on the false pauses, Q4): (a) a level is the nearest
multiple of 1/128 nat, a midpoint going up (``level_num``); (b) one level per trial for every comparison, the raw
count rel > TAU beside it; the branch's pooled rate k/n, the first branch iff 4k <= n; (c) rho is 0 at 0/0, and at
rho = 1 the limit, a cluster all above or none; (d) TAU_abs the ceil(0.99 n)-th smallest level, L5 the fifth-largest,
with multiplicity; (e) at a PAUSE or a CAP the report is INCOMPLETE: no branch, p0, rho, rule or tile p; the tail tile
is evaluated at COMPLETE or CAP, as the runner's; (g) rho to four decimals, exact, half up; (h) the tile's tail in
exact fractions against alpha = 1/3100. A nonfinite trial has no level, is above nothing and counts in n (the runner
pauses on it, so it arises only in an INCOMPLETE report); quantiles are nearest-rank (type 1).
"""
from __future__ import annotations

import json
from fractions import Fraction
from typing import Any, Mapping, Sequence

from . import schema
from .fidelity import (GROUP_NAMES, GROUP_OF, GROUPS, HALF, L5_RANK, LEVEL_DEN, RHO_BLOCKS_FACTOR,  # noqa: F401
                       RHO_DEN, STATISTICS, TAU_ABS_Q, TAU_F, TILE_ALPHA, FidelityError, _int, _num, cluster_key,
                       cluster_pmf, convolve, launch_unit, level_num, level_rel_gt_tau, p0_of, quantile,
                       rank_ceil, rel_gt_tau4_raw, rel_gt_tau_raw, rho_directions_e4, rho_e4, rho_hat, tail)

REPORT_SCHEMA = "s-gfid-report-v2"
TABLES_SCHEMA = "s-gfid-tables-v1"
V10_CEILING_NUM = 32                              # v1.0's ceiling and identity bound, 0.25 nat = 32/128
V10_P0 = Fraction(schema.P0_COUNT, schema.P0_N)   # 1/26 (LOCK-n §7)
V10_ALPHA = Fraction(1, 100)                      # LOCK-n §13's 0.01
NEAR = Fraction(1, 1000)                          # the lattice's tolerance: 1/1000 nat
QUARTER = Fraction(1, 4)
RAW_0251 = Fraction(251, 1000)
END_STATES = ("COMPLETE", "PAUSE", "CAP")
TRIAL_KINDS = ("shadow", "steered", "single")
IDENTITY_KINDS = ("shadow", "single")             # no injection: the kinds whose records carry the identity block
POINTS = ("min", "1", "5", "25", "50", "75", "95", "99", "max")
POINT_Q = (Fraction(0), Fraction(1, 100), Fraction(5, 100), Fraction(25, 100), Fraction(1, 2), Fraction(75, 100),
           Fraction(95, 100), Fraction(99, 100), Fraction(1))
TRIAL_KEYS = ("arm", "kind", "read", "session", "direction", "absdiff", "scale", "finite", "ids_sha", "launch_index")
FLAGS = ("level_rel_gt_tau", "rel_gt_tau", "level_gt_tau_abs", "rel_gt_tau4", "level_gt_c", "raw_above_0.25",
         "level_above_0.25")
ROW_COLUMNS = ("trial", "launch_index", "unit_id", "arm", "kind", "read", "session", "direction", "scale", "absdiff",
               "rel", "level") + FLAGS + ("repeat",)
SESSION_COLUMNS = ("group", "set", "session", "m", "k_rel", "k_raw", "k_nats")
UNIT_COLUMNS = ("unit_id", "m", "k_rel", "k_raw", "k_nats")
TILE_COLUMNS = ("tile", "n", "k_rel", "p_rel", "fires_rel", "k_nats", "p_nats", "fires_nats", "k_raw",
                "v10_fires_raw", "v10_fires_level")
RUNNER_KEYS = ("fidelity-ceiling", "identity-bound", "binomial_evaluations", "binomial_fires")
HEX = frozenset("0123456789abcdef")
assert Fraction(schema.C_BOUND) == Fraction(V10_CEILING_NUM, LEVEL_DEN) == QUARTER
assert schema.TAU4 == schema.TAU / 4


GfidError = FidelityError      # the rule's error (fidelity.py), under this module's name: one class


# --- trials --------------------------------------------------------------------------------------------------------
def trials_of(records: Sequence[Mapping]) -> list[dict]:
    """The stage's trials in launch order: each record with its re-computation (the runner's trial, runner.py's
    ``Monitors.observe``), with the record's ids_sha and launch index. A trial is finite when its read and its
    re-computation are and absdiff exists."""
    out = []
    for r in sorted(records, key=lambda r: r["launch_index"]):
        f = r["fidelity"]
        if f is None:
            continue
        fin = bool(r["finite"]) and bool(f["finite"]) and f["absdiff"] is not None
        out.append({"arm": r["arm"], "kind": r["kind"], "read": r["read_index"], "session": r["session"],
                    "direction": r["direction_id"], "absdiff": f["absdiff"] if fin else None,
                    "scale": f["scale"] if fin else None, "finite": fin, "ids_sha": r["ids_sha"],
                    "launch_index": r["launch_index"]})
    return out


def checks_over_bound(records: Sequence[Mapping]) -> int:
    """The records without a re-computation whose check margin passed v1.0's bound: the runner's ceiling counts them
    beside the trials (a re-run, or a check whose margin moved past 0.25 nat)."""
    return sum(1 for r in records if r["fidelity"] is None
               and ((r.get("check") or {}).get("margin_absdiff") or 0.0) > schema.C_BOUND)


def pauses_of(stage_pauses: Sequence[Mapping]) -> list[dict]:
    """The stage report's pauses in the printed line's form (the driver's ``G-FID-s PAUSE`` line; the readable report
    holds none): each pause's kinds (its kind, then its also-fired, each once, in order) and its launch index."""
    out = []
    for p in stage_pauses:
        kinds: list = []
        for k in [p["kind"], *p["also_fired"]]:
            if k not in kinds:
                kinds.append(k)
        out.append({"kinds": kinds, "launch_index": int(p["launch_index"])})
    return out


def runner_counts(stage_report: Mapping) -> dict:
    """The runner's own counts, from its stage report: the ceiling's and the identity bound's counters and the
    binomial's evaluations and fires."""
    return {"fidelity-ceiling": stage_report["counters"]["fidelity-ceiling"],
            "identity-bound": stage_report["counters"]["identity-bound"],
            "binomial_evaluations": stage_report["binomial_state"]["evaluations"],
            "binomial_fires": stage_report["binomial_state"]["fires"]}


def planned_trials(units: Sequence[Mapping]) -> list[tuple]:
    """The trials a list's units plan, in launch order: (arm, kind, read, session, direction) for every counted
    slot (a B-form read 1 is a check pair, no trial)."""
    out = []
    for u in units:
        for arm in u["arms"]:
            for ri in range(1, schema.N_READS + 1):
                for k in schema.read_kinds(arm, ri):
                    if k not in schema.CHECK_KINDS:
                        out.append((arm, k, ri, int(u["session"]), u["direction_id"]))
    return out


def _trial(t: Mapping, i: int) -> dict:
    if not isinstance(t, Mapping) or set(t) != set(TRIAL_KEYS):
        raise GfidError(f"trial {i}: keys are {TRIAL_KEYS}")
    arm, kind, read, sess, d = t["arm"], t["kind"], t["read"], t["session"], t["direction"]
    if arm not in schema.ARMS:
        raise GfidError(f"trial {i}: arm")
    if kind not in (("shadow", "steered") if schema.steered_arm(arm) else ("single",)):
        raise GfidError(f"trial {i}: kind")
    if not (_int(read) and 1 <= read <= schema.N_READS) or (schema.FORM[arm] == "B" and read == 1):
        raise GfidError(f"trial {i}: read")
    if not (_int(sess) and 0 <= sess < schema.n_sessions(arm)):
        raise GfidError(f"trial {i}: session")
    if d not in schema.directions_of(arm):
        raise GfidError(f"trial {i}: direction")
    fin = t["finite"]
    if not isinstance(fin, bool):
        raise GfidError(f"trial {i}: finite")
    a, s = t["absdiff"], t["scale"]
    if fin and not (_num(a) and a >= 0 and _num(s) and s > 0):
        raise GfidError(f"trial {i}: a finite trial has absdiff >= 0 and scale > 0, finite")
    if not fin and (a is not None or s is not None):
        raise GfidError(f"trial {i}: a nonfinite trial has no absdiff and no scale")
    sha, li = t["ids_sha"], t["launch_index"]
    if not (isinstance(sha, str) and len(sha) == 16 and set(sha) <= HEX):
        raise GfidError(f"trial {i}: ids_sha is sixteen hex digits")
    if not (_int(li) and li >= 0):
        raise GfidError(f"trial {i}: launch_index")
    return {"arm": arm, "kind": kind, "read": read, "session": sess, "direction": d,
            "absdiff": float(a) if fin else None, "scale": float(s) if fin else None, "finite": fin,
            "ids_sha": sha, "launch_index": li}


def v10_tail(k: int, n: int) -> Fraction:
    """v1.0's binomial: P(X >= k), X ~ Binomial(n, 1/26), exact."""
    return tail([cluster_pmf(n, V10_P0, 0)], k) if n else Fraction(1)


# --- the report ------------------------------------------------------------------------------------------------
def _units(keys: Sequence, above: Sequence) -> list[tuple[int, int]]:
    """(m, k) per key, in the keys' first appearance."""
    mk: dict = {}
    for key, ab in zip(keys, above):
        m, k = mk.get(key, (0, 0))
        mk[key] = (m + 1, k + int(bool(ab)))
    return list(mk.values())


def _pairs(units: Sequence[tuple[int, int]]) -> list[list[int]]:
    """Units as [m, k] pairs sorted by m, then k: nothing else about a unit."""
    return [[m, k] for m, k in sorted(units)]


def _fl(x: Fraction) -> float:
    return x.numerator / x.denominator


def _e4(x: int | None) -> float | None:
    return None if x is None else x / RHO_DEN


def _tile_p(idx: Sequence[int], trials: Sequence[Mapping], above: Sequence, params: Mapping) -> Fraction:
    """P(K >= k) over one tile: one cluster per ``cluster_key`` among the tile's trials, its group's (p0, rho_e4)."""
    sizes: dict = {}
    for i in idx:
        key = cluster_key(trials[i])
        sizes[key] = sizes.get(key, 0) + 1
    return tail([cluster_pmf(m, *params[key[0]]) for key, m in sizes.items()], sum(bool(above[i]) for i in idx))


def _stat(stat: str, trials: Sequence[Mapping], above: Sequence, units: Sequence[str], *, complete: bool,
          raw: Sequence | None, tolerance) -> tuple[dict, dict]:
    """One statistic's block of the readable report and, at COMPLETE, each group's (p0, rho_e4) for the tiles."""
    out = {"tolerance_unit": stat, ("tau" if stat == "rel" else "tau_abs"): tolerance,
           "k": sum(bool(x) for x in above), "n": len(trials)}
    if raw is not None:
        out["k_raw"] = sum(bool(x) for x in raw)
    pooled = rho_e4(rho_hat(_units(units, above))) if complete else None
    rix = [i for i, t in enumerate(trials) if GROUP_OF[t["arm"]] == "random"]
    blocks = _units([trials[i]["direction"] for i in rix], [above[i] for i in rix])
    groups: dict = {}
    params: dict = {}
    for g in GROUP_NAMES:
        ix = [i for i, t in enumerate(trials) if GROUP_OF[t["arm"]] == g]
        ab = [above[i] for i in ix]
        u = _units([units[i] for i in ix], ab)
        k, n = sum(bool(x) for x in ab), len(ix)
        e: dict = {"k": k, "n": n}
        if raw is not None:
            e["k_raw"] = sum(bool(raw[i]) for i in ix)
        own = rho_e4(rho_hat(u)) if complete else None
        terms = [own, pooled]
        e.update({"p0_count": k + 1 if complete else None, "p0_n": n + 2 if complete else None,
                  "rho_own": _e4(own), "rho_pooled": _e4(pooled)})
        if g == "random":
            be = rho_e4(rho_hat(blocks)) if complete else None
            de = rho_directions_e4(be) if complete else None
            e.update({"rho_blocks": _e4(be), "rho_directions": _e4(de)})
            terms.append(de)
        rho_g = max(terms) if complete else None
        e["rho"] = _e4(rho_g)
        e["units"] = _pairs(u)
        groups[g] = e
        if complete:
            params[g] = (p0_of(k, n), rho_g)
    out["groups"] = groups
    out["direction_blocks"] = _pairs(blocks)
    return out, params


def _percentiles(fin: Sequence[Mapping]) -> dict:
    sc = sorted(t["scale"] for t in fin)
    ad = sorted(t["absdiff"] for t in fin)
    rl = sorted(t["absdiff"] / t["scale"] for t in fin)
    return {"scale": [quantile(sc, q) for q in POINT_Q], "absdiff": [quantile(ad, q) for q in POINT_Q],
            "rel": [quantile(rl, q) for q in POINT_Q]}


def _cell(ix: Sequence[int], trials: Sequence[Mapping], L: Sequence, flags: Mapping, c_num) -> dict:
    """One cell of the tables: the trials ``ix``'s counts, histogram and percentiles."""
    fin = [i for i in ix if trials[i]["finite"]]
    hist: dict = {}
    for i in fin:
        hist[L[i]] = hist.get(L[i], 0) + 1
    count = lambda f: sum(bool(flags[f][i]) for i in ix)        # noqa: E731
    return {"n": len(ix), "nonfinite": len(ix) - len(fin), "k_rel": count("level_rel_gt_tau"),
            "k_raw": count("rel_gt_tau"), "k_nats": count("level_gt_tau_abs"), "k_tau4": count("rel_gt_tau4"),
            "above_c": None if c_num is None else count("level_gt_c"), "raw_above_0.25": count("raw_above_0.25"),
            "level_above_0.25": count("level_above_0.25"), "histogram": {str(k): hist[k] for k in sorted(hist)},
            "percentiles": _percentiles([trials[i] for i in fin])}


def _check_inputs(runner, checks_over) -> None:
    if runner is not None and not (isinstance(runner, Mapping) and set(runner) == set(RUNNER_KEYS)
                                   and all(_int(runner[k]) and runner[k] >= 0 for k in RUNNER_KEYS)):
        raise GfidError("the runner's counts are its four counts")
    if not (_int(checks_over) and checks_over >= 0):
        raise GfidError("the checks over the bound are a count")


def report(trials_in: Sequence[Mapping], *, end_state: str, list_name: str, planned: Sequence[tuple] | None = None,
           runner: Mapping | None = None, checks_over: int = 0) -> dict:
    """G-FID-s's readable report and blind tables over ``trials_in`` (launch order) at ``end_state``. With
    ``planned`` (the list's ``planned_trials``), the trials must be its first trials, all of them at COMPLETE.
    ``runner`` the runner's own counts (``runner_counts``) and ``checks_over`` the records it counts beside the
    trials (``checks_over_bound``). A PAUSE's kinds and launch index are not inputs: the readable report has no place
    in the launch order (the seat's answers on the false pauses, §4)."""
    if end_state not in END_STATES:
        raise GfidError("end state")
    if list_name not in schema.GFID_LISTS:
        raise GfidError("list name")
    trials = [_trial(t, i) for i, t in enumerate(trials_in)]
    n = len(trials)
    lis = [t["launch_index"] for t in trials]
    if any(b <= a for a, b in zip(lis, lis[1:])):
        raise GfidError("the trials are not in launch order")
    if planned is not None:
        keys = [(t["arm"], t["kind"], t["read"], t["session"], t["direction"]) for t in trials]
        if n > len(planned) or keys != [tuple(p) for p in planned[:n]]:
            raise GfidError("the trials are not the list's planned trials, in order")
        if end_state == "COMPLETE" and n != len(planned):
            raise GfidError("a COMPLETE stage holds every planned trial")
    _check_inputs(runner, checks_over)
    complete = end_state == "COMPLETE"
    L = [level_num(t["absdiff"]) if t["finite"] else None for t in trials]
    levels = sorted(x for x in L if x is not None)
    nf = len(levels)
    tau_abs_rank = rank_ceil(TAU_ABS_Q, nf) if nf else None
    tau_abs = levels[tau_abs_rank - 1] if nf else None
    l5 = sorted(levels, reverse=True)[L5_RANK - 1] if nf >= L5_RANK else None
    c_num = max(V10_CEILING_NUM, 2 * l5) if l5 is not None else None
    fl: dict = {f: [] for f in FLAGS}
    for i, t in enumerate(trials):
        fin = t["finite"]
        fl["level_rel_gt_tau"].append(fin and level_rel_gt_tau(L[i], t["scale"]))
        fl["rel_gt_tau"].append(fin and rel_gt_tau_raw(t["absdiff"], t["scale"]))
        fl["level_gt_tau_abs"].append(fin and tau_abs is not None and L[i] > tau_abs)
        fl["rel_gt_tau4"].append(fin and rel_gt_tau4_raw(t["absdiff"], t["scale"]))
        fl["level_gt_c"].append(None if c_num is None else (fin and L[i] > c_num))
        fl["raw_above_0.25"].append(fin and t["absdiff"] > schema.C_BOUND)
        fl["level_above_0.25"].append(fin and L[i] > V10_CEILING_NUM)
    lev_rel, raw_rel, lev_abs = fl["level_rel_gt_tau"], fl["rel_gt_tau"], fl["level_gt_tau_abs"]
    seen: set = set()
    repeat = []
    for t in trials:                                   # ids and kind an earlier trial's, with no injection
        key = (t["ids_sha"], t["kind"])
        repeat.append(t["kind"] in IDENTITY_KINDS and key in seen)
        if t["kind"] in IDENTITY_KINDS:
            seen.add(key)
    k_rate = sum(bool(x) for x in lev_rel)
    selected = (("rel" if 4 * k_rate <= n else "nats") if complete else None)
    unit = [launch_unit(t) for t in trials]
    stats, params = {}, {}
    stats["rel"], params["rel"] = _stat("rel", trials, lev_rel, unit, complete=complete, raw=raw_rel,
                                        tolerance=schema.TAU)
    stats["nats"], params["nats"] = _stat("nats", trials, lev_abs, unit, complete=complete, raw=None,
                                          tolerance=None if tau_abs is None else tau_abs / LEVEL_DEN)
    # tiles: 160 trials in launch order; the tail evaluated at COMPLETE or CAP (the runner's)
    v10 = {"raw": {"evaluations": 0, "fires": 0, "fired_tiles": []},
           "level": {"evaluations": 0, "fires": 0, "fired_tiles": []}}
    by_tile = []
    for j in range(0, n, schema.TILE):
        idx = list(range(j, min(n, j + schema.TILE)))
        tile = j // schema.TILE
        kr, kn, kw = (sum(bool(x[i]) for i in idx) for x in (lev_rel, lev_abs, raw_rel))
        p_rel = f_rel = p_nats = f_nats = vr = vl = None
        if len(idx) == schema.TILE or end_state in ("COMPLETE", "CAP"):
            vr = v10_tail(kw, len(idx)) <= V10_ALPHA
            vl = v10_tail(kr, len(idx)) <= V10_ALPHA
            for nm, fired in (("raw", vr), ("level", vl)):
                v10[nm]["evaluations"] += 1
                if fired:
                    v10[nm]["fires"] += 1
                    v10[nm]["fired_tiles"].append(tile)
            if complete:
                pr = _tile_p(idx, trials, lev_rel, params["rel"])
                pn = _tile_p(idx, trials, lev_abs, params["nats"])
                p_rel, f_rel, p_nats, f_nats = _fl(pr), pr <= TILE_ALPHA, _fl(pn), pn <= TILE_ALPHA
        by_tile.append([tile, len(idx), kr, p_rel, f_rel, kn, p_nats, f_nats, kw, vr, vl])
    # v1.0's monitors, recounted raw and on levels (they counted and never paused); the runner's own counts beside
    fin_ix = [i for i, t in enumerate(trials) if t["finite"]]
    id_ix = [i for i, t in enumerate(trials) if t["kind"] in IDENTITY_KINDS]
    ceil_raw = sum(bool(fl["raw_above_0.25"][i]) for i in fin_ix)
    id_raw = sum(bool(fl["raw_above_0.25"][i]) for i in id_ix)
    id_nonfinite = sum(1 for i in id_ix if not trials[i]["finite"])
    expected = {"fidelity-ceiling": ceil_raw + checks_over, "identity-bound": id_raw + id_nonfinite,
                "binomial_evaluations": v10["raw"]["evaluations"], "binomial_fires": v10["raw"]["fires"]}
    monitors = {
        "v10_ceiling": {"bound": schema.C_BOUND, "raw": ceil_raw,
                        "level": sum(bool(fl["level_above_0.25"][i]) for i in fin_ix)},
        "v10_identity_bound": {"bound": schema.C_BOUND, "kinds": list(IDENTITY_KINDS), "trials": len(id_ix),
                               "raw": id_raw, "level": sum(bool(fl["level_above_0.25"][i]) for i in id_ix),
                               "nonfinite": id_nonfinite},
        "v10_binomial": {"p0": [schema.P0_COUNT, schema.P0_N], "alpha": 0.01, **v10},
        "checks_over_bound": checks_over, "runner_expected": expected,
        "runner": None if runner is None else {k: runner[k] for k in RUNNER_KEYS},
        "agree": None if runner is None else {k: runner[k] for k in RUNNER_KEYS} == expected}
    # the readable report: pooled and by arm group
    hist: dict = {}
    lat = {"on_grid": 0, "midpoint": 0, "off_grid_over_0.001": 0, "raw_within_0.001_of_0.25": 0,
           "raw_above_0.251": 0, "raw_above_0.25": 0, "level_above_0.25": 0,
           "level_above_c": None if c_num is None else 0}
    for i in fin_ix:
        a = Fraction(trials[i]["absdiff"])
        x = a * LEVEL_DEN
        hist[L[i]] = hist.get(L[i], 0) + 1
        lat["on_grid"] += x.denominator == 1
        lat["midpoint"] += (x - HALF).denominator == 1
        lat["off_grid_over_0.001"] += abs(a - Fraction(L[i], LEVEL_DEN)) > NEAR
        lat["raw_within_0.001_of_0.25"] += abs(a - QUARTER) <= NEAR
        lat["raw_above_0.251"] += a > RAW_0251
        lat["raw_above_0.25"] += a > QUARTER
        lat["level_above_0.25"] += L[i] > V10_CEILING_NUM
        if c_num is not None:
            lat["level_above_c"] += L[i] > c_num
    rule = None
    if complete:
        st = stats[selected]
        tk = "tau" if selected == "rel" else "tau_abs"
        c_nats = None if c_num is None else c_num / LEVEL_DEN     # no L5 below five finite levels
        rule = {tk: st[tk], "tolerance_unit": selected, "ceiling": c_nats, "identity_bound": c_nats,
                "alpha": _fl(TILE_ALPHA), "alpha_exact": "1/3100", "tile": schema.TILE,
                "tile_unit": schema.TILE_UNIT,
                "groups": {g: {"p0_count": st["groups"][g]["p0_count"], "p0_n": st["groups"][g]["p0_n"],
                               "rho": st["groups"][g]["rho"]} for g in GROUP_NAMES}}
    rep = {
        "schema": REPORT_SCHEMA, "list": list_name, "list_sha256": schema.GFID_LISTS[list_name],
        "end_state": end_state, "state": "COMPLETE" if complete else "INCOMPLETE", "trials": n,
        "planned_trials": None if planned is None else len(planned), "nonfinite": n - len(fin_ix),
        "level_unit": f"1/{LEVEL_DEN} nat",
        "branch": {"tau": schema.TAU, "pooled_rate": {"k": k_rate, "n": n},
                   "pooled_rate_raw": {"k": sum(bool(x) for x in raw_rel), "n": n}, "first_iff": "4 k <= n",
                   "selected": selected},
        "levels": {"tau_abs": {"rank": tau_abs_rank, "of": nf, "level": tau_abs,
                               "nats": None if tau_abs is None else tau_abs / LEVEL_DEN},
                   "l5": {"level": l5, "nats": None if l5 is None else l5 / LEVEL_DEN},
                   "c": {"level": c_num, "nats": None if c_num is None else c_num / LEVEL_DEN,
                         "rule": "max(0.25, 2 L5)"},
                   "histogram": {str(k): hist[k] for k in sorted(hist)}, "lattice": lat},
        "percentiles": {"points": list(POINTS), **_percentiles([trials[i] for i in fin_ix])},
        "repeats": sum(repeat), "statistics": stats,
        "trials_by_arm": {a: sum(1 for t in trials if t["arm"] == a) for a in schema.ARMS},
        "fidelity_rule": rule}
    # the blind tables: per trial, by arm, kind, direction, session, unit and tile
    cell = lambda pred: _cell([i for i, t in enumerate(trials) if pred(t)], trials, L, fl, c_num)   # noqa: E731
    combos = [(a, k, d) for a in schema.ARMS
              for k in (("shadow", "steered") if schema.steered_arm(a) else ("single",))
              for d in schema.directions_of(a)]
    sess: dict = {}
    units_t: dict = {}
    for i, t in enumerate(trials):
        for table, key in ((sess, cluster_key(t)), (units_t, unit[i])):
            v = table.setdefault(key, [0, 0, 0, 0])
            v[0] += 1
            v[1] += bool(lev_rel[i])
            v[2] += bool(raw_rel[i])
            v[3] += bool(lev_abs[i])
    rows = [[i, t["launch_index"], unit[i], t["arm"], t["kind"], t["read"], t["session"], t["direction"], t["scale"],
             t["absdiff"], t["absdiff"] / t["scale"] if t["finite"] else None, L[i],
             *(fl[f][i] for f in FLAGS), repeat[i]] for i, t in enumerate(trials)]
    tables = {
        "schema": TABLES_SCHEMA, "list": list_name, "list_sha256": schema.GFID_LISTS[list_name],
        "end_state": end_state, "state": rep["state"], "level_unit": rep["level_unit"], "points": list(POINTS),
        "by_group": {g: cell(lambda t, g=g: GROUP_OF[t["arm"]] == g) for g in GROUP_NAMES},
        "by_arm": {a: cell(lambda t, a=a: t["arm"] == a) for a in schema.ARMS},
        "by_kind": {k: cell(lambda t, k=k: t["kind"] == k) for k in TRIAL_KINDS},
        "by_direction": {d: cell(lambda t, d=d: t["direction"] == d)
                         for d in (*schema.RANDOM_IDS, "valence", "none")},
        "by_arm_kind_direction": {f"{a}|{k}|{d}": cell(lambda t, a=a, k=k, d=d: (t["arm"], t["kind"], t["direction"])
                                                       == (a, k, d)) for a, k, d in combos},
        "by_session": [[g, ps, s, *v] for (g, ps, s), v in sorted(
            sess.items(), key=lambda kv: (GROUP_NAMES.index(kv[0][0]), kv[0][1], kv[0][2]))],
        "by_unit": [[u, *v] for u, v in units_t.items()],
        "by_tile": by_tile, "monitors": monitors,
        "rows": {"columns": list(ROW_COLUMNS), "data": rows}}
    return {"report": rep, "tables": tables}


# --- writing -------------------------------------------------------------------------------------------------------
def dumps(obj: Any, width: int = 112, level: int = 0, col: int = 0) -> str:
    """JSON, a container on one line when it fits in ``width`` from column ``col``, else one member per line,
    indented one space a level (deterministic)."""
    one = json.dumps(obj, ensure_ascii=False, allow_nan=False)
    if not isinstance(obj, (dict, list)) or not obj or col + len(one) <= width:
        return one
    pad = " " * (level + 1)
    vals = obj.values() if isinstance(obj, dict) else obj
    if not any(isinstance(v, (dict, list)) for v in vals):          # scalars: filled to the width, line by line
        pieces = ([json.dumps(str(k), ensure_ascii=False) + ": " + json.dumps(v, allow_nan=False)
                   for k, v in obj.items()] if isinstance(obj, dict)
                  else [json.dumps(v, allow_nan=False) for v in obj])
        lines, cur = [], ""
        for j, pc in enumerate(pieces):
            pc += "," if j < len(pieces) - 1 else ""
            if cur and len(pad) + len(cur) + 1 + len(pc) > width:
                lines.append(pad + cur)
                cur = pc
            else:
                cur = f"{cur} {pc}" if cur else pc
        lines.append(pad + cur)
        o, c = ("{", "}") if isinstance(obj, dict) else ("[", "]")
        return o + "\n" + "\n".join(lines) + "\n" + " " * level + c
    if isinstance(obj, dict):
        items = []
        for k, v in obj.items():
            kk = json.dumps(str(k), ensure_ascii=False) + ": "
            items.append(pad + kk + dumps(v, width, level + 1, len(pad) + len(kk)))
        return "{\n" + ",\n".join(items) + "\n" + " " * level + "}"
    items = [pad + dumps(v, width, level + 1, len(pad)) for v in obj]
    return "[\n" + ",\n".join(items) + "\n" + " " * level + "]"


def dumps_tables(doc: Mapping) -> str:
    """The tables file: every key by ``dumps``, but the rows' data, one trial per line."""
    parts = []
    for k, v in doc.items():
        kk = json.dumps(str(k), ensure_ascii=False) + ": "
        if k == "rows":
            body = ",\n".join("  " + json.dumps(r, ensure_ascii=False, allow_nan=False) for r in v["data"])
            data = "[\n" + body + "\n ]" if v["data"] else "[]"
            parts.append(" " + kk + '{"columns": ' + json.dumps(v["columns"]) + ', "data": ' + data + "}")
        else:
            parts.append(" " + kk + dumps(v, 112, 1, 1 + len(kk)))
    return "{\n" + ",\n".join(parts) + "\n}\n"
