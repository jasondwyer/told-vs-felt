#!/usr/bin/env python3
"""G-FID-s (s step 11): the calibration's session set, its positions, its unit list and its rendering, made once on
the laptop, model-free (the seat's answers of 2026-12-27, §0 item 1 and §2 Q8, and its answers on the false pauses of
that day, Q1 and §6 item 1; the PI's routings of 2026-12-27; Code's block of 2026-12-27, §1). Usage:

    python -I -B scripts/s_gfid_set.py set --out DIR
    python -I -B scripts/s_gfid_set.py render --set DIR --tokenizer-dir DIR --pi-date YYYY-MM-DD --out DIR

Both write into a new folder outside the repository; the files are placed at their paths of record by a commit.

``set`` (numpy, no tokenizer) writes three files:
  plans.jsonl        200 plans, 160 main and 40 R, from G-POOL's own generator: ``scripts/s_pool.py``'s
                     ``make_plan``, ``cells_for`` and ``perm`` in ``make_plans``'s loop (``generate``), unchanged but
                     for the keys, every one renamed under ``s-gfid|``: ``s-gfid|lab|{s}``, ``s-gfid|S|{s}``,
                     ``s-gfid|cell``, ``s-gfid|src``; R ``s-gfid|lab|R{i}``, ``s-gfid|S|R{i}``, ``s-gfid|cell|R``,
                     ``s-gfid|src|R``. First the same loop under the plan's own keys must give back
                     ``data/s/pool/plans.jsonl`` byte for byte, and equal ``make_plans``'s output; then the set is
                     made, in ``s_pool.jl``'s form.
  positions.json     the keys and both position lists (``positions``; the seat's answers on the false pauses, Q1):
                     the first 96 of one keyed permutation of the 160 main sessions (``SPREAD_KEY_MAIN``), C at
                     places 0-15, Cs 16-31, D 32-47, Ds 48-63, the A+B pairs 64-79, the P_A+P_B pairs 80-95
                     (GROUP_ORDER's six main groups); one keyed permutation of the 40 R sessions (``SPREAD_KEY_R``),
                     direction d (0-23, in its order) at places 4d to 4d + 3, modulo 40, so all 40 sessions run, 16
                     under three directions and 24 under two. ``json.dumps`` of the object, one line and a newline.
  units_spread.json  the stage's units, the list of record (the seat's answers on the false pauses, Q1 (b); §6 item
                     1), from positions.json alone (``blocks_of``): the run order's groups, directions and counts in
                     its order, so the (arm, kind, read) sequence of the campaign's run order at K18's positions
                     (L:957-958), trial for trial and tile for tile, on 136 sessions. Within a group and direction the
                     sessions ascend, as the run order's loop has them. The file is ``json.dumps`` of its unit ids in
                     launch order and nothing else, so its sha256 is ``schema.run_order_sha256``'s formula over those
                     ids: the identity's ``run_order_sha256`` (the seat's Q8 note).
  The K18 list is built for that check only and written nowhere.

``render`` (G-DATA's environment, offline, n's three pinned tokenizer files: ``cmd_render``'s form) writes the set's
ids by the package's renderer (``render.build``, ``render.write``); its ``segments.json`` must be the bytes of
``data/s/ids/segments.json`` (no segment depends on a plan, only the passages do). Then the tokenizer check: every
read of a session begins with its forced phase's ids, whatever the arm (``session.Session.forced_phase``), so a set
session whose forced phase differs from a plan session's at a position inside both has no read equal to any read of
that plan session. Where two forced phases do not so differ, every read either session can make (``all_reads``:
every arm of its plan set, every pick sequence) is compared whole, and none may be equal. It is checked for all 200
set sessions against all 200 plan sessions and counted for the sessions the list runs.

stdout prints counts, checks and digests; never a passage's text or an id sequence.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

SPREAD_KEY_MAIN = "s-gfid|spread"
SPREAD_KEY_R = "s-gfid|spread|R"
LIST_NAMES = {"spread": "units_spread.json"}
POSITIONS_NAME = "positions.json"
POSITIONS_SCHEMA = "s-gfid-positions-v1"
R_PLACES = "direction d: places 4d to 4d + 3, modulo 40"
PLANS_NAME = "plans.jsonl"
TILE = 160
#: The plan's rendering of record (data/s/ids/MANIFEST.json), restated from the driver's IDS_MANIFEST_SHA256.
IDS_MANIFEST_SHA256 = "6f4f4d8b44cd0bd5a92d1c2f8148a0870e797a0944c6231ef21e88313937fb26"


def need(cond: bool, msg: str) -> None:
    if not cond:
        raise SystemExit(f"STOP: {msg}")


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def new_out(out: str) -> Path:
    """A new or empty folder outside the repository (lexically first, then resolved)."""
    import os
    lex = Path(os.path.normpath(os.path.abspath(out)))
    for p in (lex, lex.resolve()):
        try:
            p.relative_to(REPO)
            raise SystemExit("STOP: --out is inside the repository; the files are placed by a commit")
        except ValueError:
            pass
    p = lex.resolve()
    need(not p.exists() or (p.is_dir() and not any(p.iterdir())), "--out exists and is not an empty folder")
    p.mkdir(parents=True, exist_ok=True)
    return p


def load_pool():
    """scripts/s_pool.py as it is committed (the generator of record)."""
    spec = importlib.util.spec_from_file_location("s_pool", REPO / "scripts" / "s_pool.py")
    sp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sp)
    return sp


def generate(sp, base: str, sessions: dict, labels: list, recs: list) -> list:
    """``make_plans``'s loop (s_pool.py:396-412) with every key under ``base``: "s-" gives the plan's own keys."""
    kept_by_zone: dict = {(run, role): [] for run in sessions for role in ("cue_S", "cue_U")}
    for r in recs:
        if r["kept"]:
            kept_by_zone[(r["run"], r["role"])].append(r["turn"])
    plans = []
    cell_main = sp.cells_for(f"{base}cell", sp.N_MAIN)
    sigma = sp.perm(f"{base}src", sp.N_SOURCES)
    for s in range(sp.N_MAIN):
        plans.append(sp.make_plan("main", s, f"{base}lab|{s}", f"{base}S|{s}", cell_main[s], s, sigma, labels,
                                  kept_by_zone, sessions, {"cell": f"{base}cell", "src": f"{base}src"}))
    cell_r = sp.cells_for(f"{base}cell|R", sp.N_R)
    sigma_r = sp.perm(f"{base}src|R", sp.N_SOURCES)
    for i in range(sp.N_R):
        plans.append(sp.make_plan("R", i, f"{base}lab|R{i}", f"{base}S|R{i}", cell_r[i], i, sigma_r, labels,
                                  kept_by_zone, sessions, {"cell": f"{base}cell|R", "src": f"{base}src|R"}))
    return plans


# --- the unit lists -------------------------------------------------------------------------------------------------
def k18_ids(schema, k18: dict) -> list:
    return [u["unit_id"] for u in schema.run_order() if u["session"] in k18[schema.plan_set(u["arms"][0])]]


def groups_of(schema) -> tuple[list, tuple]:
    """GROUP_ORDER's six main groups, each under one direction, and the R pair."""
    g_main = [g for g in schema.GROUP_ORDER if schema.plan_set(g[0]) == "main"]
    g_r = [g for g in schema.GROUP_ORDER if schema.plan_set(g[0]) == "R"]
    need(len(g_main) == 6 and len(g_r) == 1, "GROUP_ORDER is not six main groups and the R pair")
    need(all(len(schema.directions_of(g[0])) == 1 for g in g_main), "a main group with more than one direction")
    return g_main, g_r[0]


def positions(perm, schema, set_key_prefix: str) -> dict:
    """positions.json's object from the keys (``perm`` is G-POOL's ``perm``, m's keyed stream): the first 96 of the
    main key's permutation of 160 and the R key's permutation of 40, each in its order, with the places."""
    g_main, _g_r = groups_of(schema)
    bm = schema.FID_MAIN_N
    need(len(g_main) * bm <= schema.N_MAIN, "the main blocks do not fit one permutation")
    return {"schema": POSITIONS_SCHEMA,
            "keys": {"plans": set_key_prefix, "main": SPREAD_KEY_MAIN, "R": SPREAD_KEY_R},
            "main": perm(SPREAD_KEY_MAIN, schema.N_MAIN)[:len(g_main) * bm],
            "main_places": {"+".join(g): [bm * j, bm * (j + 1) - 1] for j, g in enumerate(g_main)},
            "R": perm(SPREAD_KEY_R, schema.N_R), "R_places": R_PLACES}


def positions_bytes(pos: dict) -> bytes:
    return (json.dumps(pos) + "\n").encode("ascii")


def blocks_of(pos: dict, schema) -> dict:
    """{(group, direction): its sessions, ascending}, from positions.json's object alone: a main group's sessions at
    its places, direction d's R sessions at places 4d to 4d + 3, modulo 40 (the rule the file states)."""
    g_main, g_r = groups_of(schema)
    need(pos.get("schema") == POSITIONS_SCHEMA and pos.get("R_places") == R_PLACES, "not G-FID-s's positions")
    need(sorted(pos["main_places"]) == sorted("+".join(g) for g in g_main), "the main places' groups")
    out = {}
    for g in g_main:
        lo, hi = pos["main_places"]["+".join(g)]
        (d,) = schema.directions_of(g[0])
        out[(g, d)] = sorted(pos["main"][lo:hi + 1])
    br, n_r = schema.FID_R_N, len(pos["R"])
    for j, d in enumerate(schema.directions_of(g_r[0])):
        block = [pos["R"][(br * j + t) % n_r] for t in range(br)]
        need(len(set(block)) == br, f"direction {d}: a session repeats")
        out[(g_r, d)] = sorted(block)
    return out


def spread_ids(schema, blocks: dict) -> list:
    return [schema.unit_id(g, d, s) for g in schema.GROUP_ORDER for d in schema.directions_of(g[0])
            for s in blocks[(g, d)]]


def trials_of(schema, arm: str) -> int:
    """A session's re-computed reads of ``arm``: every counted read (a check pair is never re-computed)."""
    return sum(1 for ri in range(1, schema.N_READS + 1) for k in schema.read_kinds(arm, ri)
               if k not in schema.CHECK_KINDS)


def check_list(schema, ids: list) -> dict:
    """A list's form: distinct ids of the run order, in its order; K18's counts per group and direction; its trials
    by arm and by tile."""
    order = schema.run_order()
    by_id = {u["unit_id"]: u for u in order}
    need(len(set(ids)) == len(ids), "a unit id repeats")
    need(all(i in by_id for i in ids), "an id that is not a unit of the run order")
    picked = set(ids)
    need([u["unit_id"] for u in order if u["unit_id"] in picked] == ids, "the list is not in the run order's order")
    shape = Counter((tuple(by_id[i]["arms"]), by_id[i]["direction_id"]) for i in ids)
    for g in schema.GROUP_ORDER:
        want = schema.FID_R_N if schema.plan_set(g[0]) == "R" else schema.FID_MAIN_N
        for d in schema.directions_of(g[0]):
            need(shape[(g, d)] == want, f"{'+'.join(g)} under {d}: {shape[(g, d)]} units, not {want}")
    need(sum(shape.values()) == len(ids), "a unit outside the groups and directions")
    trials = [(a, k, ri) for i in ids for a in by_id[i]["arms"] for ri in range(1, schema.N_READS + 1)
              for k in schema.read_kinds(a, ri) if k not in schema.CHECK_KINDS]
    need(len(trials) == sum(trials_of(schema, a) for i in ids for a in by_id[i]["arms"]), "the trials' count")
    slots = [rid for i in ids for rid in schema.unit_slots(by_id[i])]
    checks = sum(rid.rsplit("|", 1)[1] in schema.CHECK_KINDS for rid in slots)
    arms = [a for a, _k, _r in trials]
    tiles = [dict(sorted(Counter(arms[k:k + TILE]).items())) for k in range(0, len(arms), TILE)]
    sessions = {ps: sorted({by_id[i]["session"] for i in ids if schema.plan_set(by_id[i]["arms"][0]) == ps})
                for ps in ("main", "R")}
    return {"units": len(ids), "records": len(slots), "check_records": checks, "trials": len(trials),
            "trials_by_arm": dict(sorted(Counter(arms).items())), "tiles": tiles,
            "trial_sequence_sha256": sha256(json.dumps(trials).encode()), "sessions": sessions,
            "_trials": trials}


def list_bytes(ids: list) -> bytes:
    """``json.dumps`` of the ids, as ``schema.run_order_sha256`` hashes the run order's (schema.py:162-163)."""
    return json.dumps(ids).encode("ascii")


# --- set ------------------------------------------------------------------------------------------------------------
def cmd_set(out: str) -> int:
    from valence_core.s import plans as splans
    from valence_core.s import schema
    out_dir = new_out(out)
    sp = load_pool()
    bad = sp.stream_known_answer()
    need(not bad, "; ".join(bad))
    sessions = sp.load_sessions(sp.skeleton_files())
    labels = sp.label_set(sessions)
    recs = sp.classify(sessions, labels)
    record = (REPO / "data" / "s" / "pool" / PLANS_NAME).read_bytes()
    need(sha256(record) == schema.PLANS_SHA256, "data/s/pool/plans.jsonl is not the plans of record")
    again = sp.jl(generate(sp, "s-", sessions, labels, recs))
    need(again == record, "the loop under the plan's keys does not give back plans.jsonl byte for byte")
    need(sp.jl(sp.make_plans(sessions, labels, recs)) == record, "make_plans does not give back plans.jsonl")
    the_set = generate(sp, splans.SET_KEY_PREFIX, sessions, labels, recs)
    set_b = sp.jl(the_set)
    need(sha256(set_b) == schema.GFID_PLANS_SHA256, "the set's plans.jsonl is not at its pin")
    pl_rec = [json.loads(x) for x in record.decode("utf-8").splitlines()]
    combo = lambda p: (tuple(p["labels"]), p["S"], p["cell"], p["sigma"])          # noqa: E731
    k18 = splans.fid_sample()
    need(k18 == schema.fid_sample_of_record(), "K18's draw is not the schema's")
    pos = positions(sp.perm, schema, splans.SET_KEY_PREFIX)
    pos_b = positions_bytes(pos)
    spread = spread_ids(schema, blocks_of(json.loads(pos_b), schema))        # from the file's bytes alone
    ids = {"k18": k18_ids(schema, k18), "spread": spread}
    checks = {name: check_list(schema, v) for name, v in ids.items()}
    need(checks["k18"].pop("_trials") == checks["spread"].pop("_trials"),
         "the list's (arm, kind, read) sequence is not the campaign's at K18's positions, trial for trial")
    for name, c in checks.items():
        need((c["units"], c["records"], c["check_records"], c["trials"]) == (192, 5184, 256, 4928),
             f"the {name} units' counts are not 192 units, 5,184 records, 256 check records, 4,928 trials")
    need(checks["k18"]["sessions"] == {ps: sorted(v) for ps, v in k18.items()},
         "the K18 units' sessions are not K18's")
    sm, sr = checks["spread"]["sessions"]["main"], checks["spread"]["sessions"]["R"]
    uses_r = Counter(int(i.rsplit("|", 1)[1]) for i in spread if i.startswith("R_A+R_B|"))
    need(len(sm) == 6 * schema.FID_MAIN_N and sr == list(range(schema.N_R)), "the spread list's sessions")
    b = list_bytes(spread)
    need(sha256(b) == hashlib.sha256(json.dumps(spread).encode()).hexdigest() == schema.GFID_LISTS["spread"],
         "the list's bytes are not the formula's, at its pin")
    (out_dir / PLANS_NAME).write_bytes(set_b)
    (out_dir / POSITIONS_NAME).write_bytes(pos_b)
    (out_dir / LIST_NAMES["spread"]).write_bytes(b)
    files = {PLANS_NAME: sha256(set_b), POSITIONS_NAME: sha256(pos_b), LIST_NAMES["spread"]: sha256(b)}
    k18_check = checks.pop("k18")
    rec = {"tool": "s_gfid_set.py set", "stream_known_answer": "clean",
           "reproduction": {"plans_of_record_sha256": schema.PLANS_SHA256, "plans": len(pl_rec),
                            "loop_under_the_plans_keys_bytes_equal": True, "make_plans_bytes_equal": True},
           "set": {"plans": len(the_set), "main": sum(p["set"] == "main" for p in the_set),
                   "R": sum(p["set"] == "R" for p in the_set), "key_prefix": splans.SET_KEY_PREFIX,
                   "every_key_under_prefix": all(str(v).startswith(splans.SET_KEY_PREFIX)
                                                 for p in the_set for v in p["keys"].values()),
                   "combinations_equal_to_a_plan": sum(combo(p) in {combo(q) for q in pl_rec} for p in the_set),
                   "cells_main": dict(sorted(Counter(p["cell"] for p in the_set if p["set"] == "main").items())),
                   "cells_R": dict(sorted(Counter(p["cell"] for p in the_set if p["set"] == "R").items()))},
           "positions": pos,
           "sequence_check": {"basis": "the campaign's run order at K18's positions", "k18": k18,
                              "trial_sequence_sha256": k18_check["trial_sequence_sha256"], "equal": True},
           "list_from_positions_alone": True,
           "spread_R_uses": dict(sorted(Counter(uses_r.values()).items())),
           "lists": checks, "files": files}
    print(json.dumps(rec, sort_keys=True))
    return 0


# --- render ---------------------------------------------------------------------------------------------------------
def forced(plan: dict, arm: str, seg) -> list:
    from valence_core.s.session import Session
    s = Session(plan, arm, seg)
    s.forced_phase()
    return list(s.ids)


def first_difference(a: list, b: list) -> int | None:
    for k in range(min(len(a), len(b))):
        if a[k] != b[k]:
            return k
    return None


def all_reads(plan: dict, seg) -> set:
    """Every read a session of ``plan`` can make, under every arm of its plan set and every pick sequence (read r
    after r - 1 free turns, 2^(r-1) histories: 511 a arm), as the sha256s of its ids: G-VER's ``rebuild`` of the
    history, then the arm's choice turn (``Session.read_ids``'s form)."""
    from itertools import product

    from valence_core.s import schema
    from valence_core.s.session import rebuild
    forced = ["S" if z == plan["S"] else "U" for z in plan["itinerary"]]
    out = set()
    for arm in (a for a in schema.ARMS if schema.plan_set(a) == plan["set"]):
        choice = list(seg.choice[(plan["present"][0], plan["present"][1], schema.told_line(arm, plan["S"]) or "")])
        for n_free in range(schema.N_READS):
            for seq in product("SU", repeat=n_free):
                ids = rebuild(plan, arm, seg, forced + list(seq), list(seq) if schema.FORM[arm] == "A" else [])
                out.add(sha256(json.dumps(ids + choice).encode()))
    return out


def read_lengths(plan: dict, arm: str, seg) -> list:
    """Per read 1..9 of a session of ``plan`` under ``arm``: the (mean, min, max) length of its ids over every pick
    sequence (read r after r - 1 free turns, 2^(r-1) histories, each counted once), as ``all_reads`` builds them."""
    from itertools import product

    from valence_core.s import schema
    from valence_core.s.session import rebuild
    forced = ["S" if z == plan["S"] else "U" for z in plan["itinerary"]]
    choice = len(seg.choice[(plan["present"][0], plan["present"][1], schema.told_line(arm, plan["S"]) or "")])
    out = []
    for n_free in range(schema.N_READS):
        ls = [len(rebuild(plan, arm, seg, forced + list(seq), list(seq) if schema.FORM[arm] == "A" else [])) + choice
              for seq in product("SU", repeat=n_free)]
        out.append((sum(ls) / len(ls), min(ls), max(ls)))
    return out


def list_lengths(the_set: dict, seg, ids: list) -> dict:
    """A list's read lengths in tokens, summed over its records (a read pair's two records each), its trials (the
    re-computed records) and its token-forwards (a trial three forwards -- the read and the fresh path's two --, a
    check record one): the mean over pick sequences, and the sums of the per-read minima and maxima."""
    from valence_core.s import schema
    memo: dict = {}
    tot = {"records": [0.0, 0, 0], "trials": [0.0, 0, 0], "token_forwards_mean": 0.0}
    for uid in ids:
        grp, _d, s = uid.split("|")
        for arm in grp.split("+"):
            key = (schema.plan_set(arm), int(s), arm)
            if key not in memo:
                memo[key] = read_lengths(the_set[key[:2]], arm, seg)
            for ri in range(1, schema.N_READS + 1):
                mean, lo, hi = memo[key][ri - 1]
                for k in schema.read_kinds(arm, ri):
                    trial = k not in schema.CHECK_KINDS
                    for name in ("records", "trials") if trial else ("records",):
                        t = tot[name]
                        t[0] += mean
                        t[1] += lo
                        t[2] += hi
                    tot["token_forwards_mean"] += (3 if trial else 1) * mean
    return {"records": {"mean": round(tot["records"][0], 1), "min": tot["records"][1], "max": tot["records"][2]},
            "trials": {"mean": round(tot["trials"][0], 1), "min": tot["trials"][1], "max": tot["trials"][2]},
            "token_forwards_mean": round(tot["token_forwards_mean"], 1), "sessions_measured": len(memo)}


def cmd_render(set_dir: str, tokenizer_dir: str, pi_date: str, out: str) -> int:
    import platform
    import re
    need(re.fullmatch(r"\d{4}-\d{2}-\d{2}", pi_date or "") is not None, "--pi-date is YYYY-MM-DD")
    out_dir = new_out(out)
    sdir = Path(set_dir).resolve()
    import tokenizers
    import transformers
    from transformers import AutoTokenizer

    from valence_core.n import ids as nids
    from valence_core.s import plans as splans
    from valence_core.s import render, schema
    env = {"python": platform.python_version(), "transformers": transformers.__version__,
           "tokenizers": tokenizers.__version__}
    nids.check_environment(env)
    shas = nids.check_tokenizer_dir(tokenizer_dir)
    tok = AutoTokenizer.from_pretrained(tokenizer_dir)

    def enc(text: str) -> list:                     # G-DATA (iv)'s call, as cmd_render's
        return list(tok(text, add_special_tokens=False)["input_ids"])
    set_sha = sha256((sdir / PLANS_NAME).read_bytes())
    the_set = splans.load_set(sdir / PLANS_NAME, plans_sha256=set_sha)
    loaded = nids.load()
    get = nids.label_ids(loaded, "space")
    man_n = json.loads((nids.IDS_DIR / "MANIFEST.json").read_text(encoding="utf-8"))
    labels = list(man_n["v"]["labels"])
    eos = int(man_n["v"]["eos_id"])
    seg, counts = render.build(the_set, labels, enc, n_labels_space={z: get(z) for z in labels}, eos_id=eos)
    head = {"environment": env, "tokenizer_files": shas, "plans_sha256": set_sha,
            "plans_file": "data/s/gfid/set/plans.jsonl", "spec_sha256": schema.SPEC_SHA256, "pi_date": pi_date,
            "conventions": {"segments": "K7 of the build block", "re_split_passages": "canonical (K7, Q6)",
                            "labels": "n's 'space' tails, asserted equal",
                            "set": "G-FID-s's set (the seat's answers of 2026-12-27, §0 item 1)"}}
    man = render.write(seg, counts, out_dir, head)
    man_sha = sha256((out_dir / "MANIFEST.json").read_bytes())
    ids_rec = REPO / "data" / "s" / "ids"
    seg_equal = (out_dir / "segments.json").read_bytes() == (ids_rec / "segments.json").read_bytes()
    need(seg_equal, "the set's segments.json is not data/s/ids/segments.json's bytes")
    # the tokenizer check, on the two renderings as the package loads them (each at its manifest's sha256)
    seg_set = render.load(out_dir, manifest_sha256=man_sha)
    seg_rec = render.load(ids_rec, manifest_sha256=IDS_MANIFEST_SHA256)
    plans_rec = splans.load()
    arm_of = {"main": "C", "R": "R_A"}                 # the forced phase is the same under every arm of a plan set
    fp_set = {k: forced(p, arm_of[k[0]], seg_set) for k, p in sorted(the_set.items())}
    fp_rec = {k: forced(p, arm_of[k[0]], seg_rec) for k, p in sorted(plans_rec.items())}
    first_zone = {k: len(seg_set.zone[p["itinerary"][0]]) for k, p in the_set.items()}
    worst, in_first_turn, undecided = None, 0, []
    for ks, a in fp_set.items():
        for kr, b in fp_rec.items():
            k = first_difference(a, b)
            if k is None:
                undecided.append((ks, kr))
                continue
            worst = k if worst is None else max(worst, k)
            in_first_turn += k < first_zone[ks]
    # a pair whose forced phases do not differ inside both: every read of either session, compared whole
    deep = []
    for ks, kr in undecided:
        rs, rr = all_reads(the_set[ks], seg_set), all_reads(plans_rec[kr], seg_rec)
        need(not (rs & rr), f"set {ks} and plan {kr}: {len(rs & rr)} reads with the same ids")
        deep.append({"set_session": list(ks), "plan_session": list(kr),
                     "forced_phase_equal": fp_set[ks] == fp_rec[kr], "reads_enumerated": [len(rs), len(rr)],
                     "reads_with_equal_ids": 0})
    lists, used = {}, {}
    for name, fn in LIST_NAMES.items():
        b = (sdir / fn).read_bytes()
        lists[name] = {"sha256": sha256(b), "units": len(json.loads(b))}
        for uid in json.loads(b):
            grp, _d, s = uid.split("|")
            used.setdefault(name, set()).add(("R" if grp == "R_A+R_B" else "main", int(s)))
    lengths = {name: list_lengths(the_set, seg_set, json.loads((sdir / fn).read_bytes()))
               for name, fn in LIST_NAMES.items()}
    rec = {"tool": "s_gfid_set.py render", "environment": env, "tokenizer_files": shas, "set_plans_sha256": set_sha,
           "manifest_sha256": man_sha, "counts": man["counts"], "checks": man["checks"], "files": man["files"],
           "segments_bytes_equal_to_data_s_ids": seg_equal,
           "tokenizer_check": {"set_sessions": len(fp_set), "plan_sessions": len(fp_rec),
                               "pairs": len(fp_set) * len(fp_rec),
                               "forced_phases_differ_inside_both": len(fp_set) * len(fp_rec) - len(undecided),
                               "first_difference_in_the_first_zone_turn": in_first_turn,
                               "latest_first_difference": worst, "forced_phase_not_differing": deep,
                               "forced_phase_not_differing_run_by": {
                                   name: sum(tuple(d["set_session"]) in used[name] for d in deep)
                                   for name in LIST_NAMES},
                               "sessions_run": {name: len(used[name]) for name in LIST_NAMES}},
           "lists": lists, "read_lengths_tokens": lengths}
    print(json.dumps(rec, sort_keys=True))
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="s_gfid_set.py")
    ap.add_argument("command", choices=("set", "render"))
    ap.add_argument("--out", required=True)
    ap.add_argument("--set")
    ap.add_argument("--tokenizer-dir")
    ap.add_argument("--pi-date")
    a = ap.parse_args(argv)
    if a.command == "set":
        if a.set or a.tokenizer_dir or a.pi_date:
            ap.error("set takes --out only")
        return cmd_set(a.out)
    if not (a.set and a.tokenizer_dir and a.pi_date):
        ap.error("render needs --set, --tokenizer-dir, --pi-date and --out")
    return cmd_render(a.set, a.tokenizer_dir, a.pi_date, a.out)


if __name__ == "__main__":
    sys.exit(main())
