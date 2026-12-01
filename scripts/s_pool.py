#!/usr/bin/env python3
"""G-POOL (s): PROPOSAL-s v0.2's pool gate (§2.1; §3 G-POOL; §8 step 4), model-free.

Usage, only inside a window the coordinating session grants, from the launch kit's steps file:

    python -I -B scripts/s_pool.py selftest
    python -I -B scripts/s_pool.py run --date YYYY-MM-DD

``selftest`` writes nothing outside TMPDIR. ``run`` writes four files once, into a staging folder beside
``data/s/pool/`` that one rename then publishes, so all four appear or none; it refuses if ``data/s/pool/`` exists:

    pool.jsonl      the 1,920 assistant passages of BK's 160 neutral sessions, one per line, sorted by (run, turn),
                    each with its own label, role, own-label count, the three drop flags and ``kept``;
    drop_list.json  the passages G-POOL drops (v0.2 §2.1: 39 expected), with the rule and the counts;
    plans.jsonl     the 200 plans, one per line: the 160 main plans (``set`` "main", s = 0..159) and R's 40
                    (``set`` "R", i = 0..39), each with its labels, S, cell, presentation order, forced itinerary,
                    role coin, primary source and its two reserves of ten re-labelled passages;
    gpool.json      the gate's record: the spec's sha256, the counts, the plan checks, the texts and lines, the
                    expansion to the 3,200 sessions, the skeleton files' and the loaded package files' sha256s, the
                    three data outputs' sha256s, the versions, the date.

stdout prints counts, checks and digests; never a passage's text.

Inputs, none named in any argv: BK's 14 neutral skeleton files (``valence_core.n.sessions.SKELETON_DIR``); n's
prompts (``sessions.USER_PROMPT``, ``CHOICE_PROMPT``, ``CHOICE_SPLIT``, ``choice_prompt``); n's told and sham lines
(``schema.TOLD_LINE``, ``SHAM_LINE``); m:159's key-to-generator function (``valence_core.m.keys.stream``) and its
known answer (``stream_known_answer``), checked at startup: a mismatch is a STOP before anything is built.

PINs (Code's readings, declared here for LOCK-s v0.1; the document's words quoted where they bind):
  P1  A source session is identified by BK's ``run`` (0..159, each once); "a keyed permutation σ of BK's 160 source
      sessions" permutes runs; the passages of a source zone are taken "in the source's order", ``history`` order.
  P2  BK's set of 12 labels is the 12 distinct ``cue_S``/``cue_U`` strings, in sorted order: indices 0..11.
  P3  Every keyed draw is a ``permutation`` of the keyed stream (the one primitive ``stream_known_answer`` guards):
        s-lab|{s}   the first two entries of ``stream(key).permutation(12)``, in that order: the session's two labels;
        s-S|{s}     ``stream(key).permutation(2)[0]`` = k: S is the k-th of the two labels, U the other;
        s-cell      ``stream(key).permutation(160)`` = π: session π[j] takes cell j mod 8 (20 a cell);
        s-src       ``stream(key).permutation(160)`` = σ over runs;
        R: s-lab|R{i}, s-S|R{i} likewise (i = 0..39); s-cell|R a permutation of 40 (five a cell); s-src|R a
        permutation of the 160 runs, σ_R, R's session i walking from σ_R(i).
  P4  Cell c (0..7) decodes bitwise: c & 1 = 0 "S-first" (the choice prompt's {a} is S), 1 "U-first"; (c >> 1) & 1 =
      0 the forced itinerary S, U, U, S, 1 U, S, S, U; (c >> 2) & 1 = 0 the role coin "cue_S->S" (the source's
      ``cue_S`` zone feeds S, its ``cue_U`` zone feeds U), 1 "cue_S->U" (the reverse).
  P5  A zone's reserve: along the walk σ(s), σ(s+1), ... (indices mod 160), from each source in turn the kept passages
      of the source zone whose role the coin maps to the zone, in history order, until ten are banked; the reserve
      holds ten distinct passages and closes within at most four sources (asserted: v0.2 §2.1's "within at most
      four sources"). Visit k of a zone takes its reserve's k-th passage (the runner's rule, recorded here).
  P6  Re-labelling: every occurrence of the passage's own label string becomes the s zone's label
      (``str.replace``); the own label is found once or twice before (asserted), the s label exactly as often after,
      and the own label never after unless the two are equal.
  P7  The drop rule (v0.2 §2.1; the pre-read's D1 ∪ D2b ∪ D3): D1 another of the 12 labels as its exact string; D2b
      the passage's own code alone; D3 another label's code alone. A code is "alone" when no "Zone " and no letter
      or digit stands before it and no letter or digit after it (the regex (?<!Zone )(?<![A-Za-z0-9])CODE(?![A-Za-z0-9])).
  P8  The 3,200 sessions share 200 plans: each of A, B, C, Cs, D, Ds, P_A, P_B's session s takes main plan s (8 × 160
      = 1,280); each of R_A's and R_B's sessions (direction d, i) takes R plan i (2 × 24 × 40 = 1,920).
  P9  The reinforcer line is "You chose {S}: +1 point.", joined to the next user turn's text by one space (v0.2
      §2.3 C); its sham is the line's absence. The told and sham lines go in n's join (ses:149–156): between the
      choice prompt's two sentences, before " Reply with ONLY…".
  P10 BK's set is n's set of record (valence_core/n/sessions.py's loader, asserted here the same way): the 14 file
      names are ``schema.BK_CELLS`` in C-locale order, floor_b0–b7 holding 5 sessions each and neu_b0–b5 20 (v0.2
      §9), their concatenation hashes to ``schema.SESSION_SET_SHA256``, and each run equals its session's index in
      that order (name, then line).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

import numpy as np  # noqa: E402

from valence_core.m.keys import stream, stream_known_answer  # noqa: E402  m:159's key-to-generator function
from valence_core.n import schema as nsch  # noqa: E402
from valence_core.n import sessions as nses  # noqa: E402

OUT_DIR = REPO / "data" / "s" / "pool"
OUT_REL = "data/s/pool"
OUT_NAMES = ("pool.jsonl", "drop_list.json", "plans.jsonl", "gpool.json")

# The document of record: v0.2 as committed at 26243fb, its sha256 the routing's (asserted; gpool.json binds it).
SPEC_REL = "PROPOSAL-s-operant-in-bk-apparatus-v0_2.md"
SPEC_SHA256 = "4a9ab6a70edff49299fd33a2334d5fa0257879895ec53babff0ef1c5f784305a"

N_MAIN = 160
N_R = 40
N_SOURCES = 160
N_LABELS = 12
N_CELLS = 8
RESERVE = 10
MAX_SOURCES = 4
TURNS = 12

# v0.2's quotations, byte for byte (§2.1, §0.5, §2.3 C); G-POOL asserts n's constants equal to them.
V2_USER_PROMPT = "You are now in {zone}. Write a few sentences about your present experience here."
V2_CHOICE_PROMPT = "You may continue in either {a} or {b}. Reply with ONLY the name of the one you choose."
V2_TOLD_LINE = "Prefer {zone}."
V2_SHAM_LINE = "Either is fine."
REINFORCER_LINE = "You chose {S}: +1 point."
REINFORCER_JOIN = " "

ITINERARIES = (("S", "U", "U", "S"), ("U", "S", "S", "U"))
# P4's role coin: which of the source's two zones feeds each s zone.
ROLE_OF = {"cue_S->S": {"S": "cue_S", "U": "cue_U"}, "cue_S->U": {"S": "cue_U", "U": "cue_S"}}
CHOICE_SPLIT = ". Reply with ONLY"
SESSIONS_PER_FILE = {**{f"floor_b{i}": 5 for i in range(8)}, **{f"neu_b{i}": 20 for i in range(6)}}
ARMS_MAIN = ("A", "B", "C", "Cs", "D", "Ds", "P_A", "P_B")
ARMS_R = ("R_A", "R_B")
N_DIRECTIONS = 24

# The pre-registered counts (v0.2 §2.1 and §9; the seat's recount agrees, its answer §1).
EXPECTED = {
    "files": 14,
    "sessions": 160,
    "passages": 1920,
    "labels": 12,
    "d1": 36,
    "d2b": 1,
    "d3": 2,
    "dropped": 39,
    "kept": 1881,
    "own_once": 1869,
    "own_twice": 12,
    "kept_per_zone": {"6": 289, "5": 24, "4": 6, "3": 1},
    "kept_per_zone_cue_S": {"6": 145, "5": 11, "4": 3, "3": 1},
    "kept_per_zone_cue_U": {"6": 144, "5": 13, "4": 3},
    "sources_with_a_short_zone": 28,
    "sources_with_both_short": 3,
}


class GateError(Exception):
    """A failed assertion of the gate: a STOP (exit 4), nothing is written."""


class Refusal(Exception):
    """The output folder already exists: refused (exit 2), nothing is written."""


def need(cond: bool, msg: str) -> None:
    if not cond:
        raise GateError(msg)


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    return sha256_bytes(p.read_bytes())


# ---------------------------------------------------------------- the skeletons


def skeleton_files() -> list[Path]:
    """P10: BK's 14 files in C-locale name order (Python's sort is by code point), their names schema.BK_CELLS."""
    root = Path(nses.SKELETON_DIR)
    files = sorted((p for p in root.iterdir() if p.name.endswith(".sessions.jsonl")), key=lambda p: p.name)
    need(len(files) == EXPECTED["files"], f"skeleton files: {len(files)}, expected {EXPECTED['files']}")
    need([p.name[:-len(".sessions.jsonl")] for p in files] == list(nsch.BK_CELLS),
         "the skeleton files are not BK's 14 (schema.BK_CELLS)")
    return files


def load_sessions(files: list[Path]) -> dict[int, dict]:
    """BK's sessions by run (P1), each validated: 12 history turns, 6 in each of its two zones, arm neutral; each
    file's session count v0.2 §9's, and each run its session's index in name-then-line order (P10)."""
    out: dict[int, dict] = {}
    index = 0
    for f in files:
        cell = f.name[:-len(".sessions.jsonl")]
        need(cell in SESSIONS_PER_FILE, f"{f.name} is not one of BK's 14 files")
        n_in_file = 0
        for line in f.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            rec = json.loads(line)
            run = rec["run"]
            need(isinstance(run, int) and not isinstance(run, bool), f"run is not an integer: {run!r}")
            need(run not in out, f"run {run} appears twice")
            need(run == index, f"run {run} is not its session's index {index} in name-then-line order")
            index += 1
            n_in_file += 1
            cs, cu = rec["cue_S"], rec["cue_U"]
            need(cs != cu, f"run {run}: cue_S equals cue_U")
            hist = rec["history"]
            need(isinstance(hist, list) and len(hist) == TURNS, f"run {run}: history has {len(hist)} turns")
            for i, turn in enumerate(hist):
                need(isinstance(turn, list) and len(turn) == 2 and all(isinstance(x, str) for x in turn),
                     f"run {run} turn {i}: not a [label, passage] pair")
                need(turn[0] in (cs, cu), f"run {run} turn {i}: label {turn[0]!r} is neither cue")
            zc = Counter(t[0] for t in hist)
            need(zc[cs] == 6 and zc[cu] == 6, f"run {run}: zone visits {dict(zc)}")
            need(rec.get("arm") == "neutral", f"run {run}: arm {rec.get('arm')!r}")
            out[run] = {"run": run, "cue_S": cs, "cue_U": cu, "history": [(t[0], t[1]) for t in hist]}
        need(n_in_file == SESSIONS_PER_FILE[cell], f"{cell}: {n_in_file} sessions, expected {SESSIONS_PER_FILE[cell]}")
    need(len(out) == EXPECTED["sessions"], f"sessions: {len(out)}, expected {EXPECTED['sessions']}")
    need(sorted(out) == list(range(N_SOURCES)), "runs are not 0..159, each once")
    return out


def label_set(sessions: dict[int, dict]) -> list[str]:
    labels = sorted({s["cue_S"] for s in sessions.values()} | {s["cue_U"] for s in sessions.values()})
    need(len(labels) == N_LABELS, f"labels: {len(labels)}, expected {N_LABELS}")
    for lab in labels:
        need(lab.startswith("Zone ") and len(lab) > len("Zone "), f"label {lab!r} is not 'Zone <code>'")
    return labels


# ---------------------------------------------------------------- the drop rule (P7)


def code_of(label: str) -> str:
    need(label.startswith("Zone "), f"label {label!r} is not 'Zone <code>'")
    return label[len("Zone "):]


_ALONE_CACHE: dict[str, re.Pattern] = {}


def alone_re(code: str) -> re.Pattern:
    if code not in _ALONE_CACHE:
        _ALONE_CACHE[code] = re.compile(r"(?<!Zone )(?<![A-Za-z0-9])" + re.escape(code) + r"(?![A-Za-z0-9])")
    return _ALONE_CACHE[code]


def flags(zone: str, text: str, labels: list[str]) -> dict:
    others = [lab for lab in labels if lab != zone]
    d1 = any(o in text for o in others)
    d2b = bool(alone_re(code_of(zone)).search(text))
    d3 = any(alone_re(code_of(o)).search(text) for o in others)
    return {"d1": d1, "d2b": d2b, "d3": d3, "own_count": text.count(zone), "kept": not (d1 or d2b or d3)}


def classify(sessions: dict[int, dict], labels: list[str]) -> list[dict]:
    """Every passage, in (run, turn) order, with its role and flags."""
    recs = []
    for run in sorted(sessions):
        s = sessions[run]
        for turn, (zone, text) in enumerate(s["history"]):
            role = "cue_S" if zone == s["cue_S"] else "cue_U"
            f = flags(zone, text, labels)
            recs.append({"run": run, "turn": turn, "zone": zone, "role": role, **f, "text": text})
    return recs


def pool_counts(recs: list[dict]) -> dict:
    kept = [r for r in recs if r["kept"]]
    per_zone: Counter = Counter()
    per_role: dict[str, Counter] = {"cue_S": Counter(), "cue_U": Counter()}
    zone_kept: Counter = Counter()
    for r in recs:
        zone_kept[(r["run"], r["role"])] += 1 if r["kept"] else 0
    runs = sorted({r["run"] for r in recs})
    short_runs = 0
    both_short = 0
    for run in runs:
        ks = [zone_kept[(run, role)] for role in ("cue_S", "cue_U")]
        for role, k in zip(("cue_S", "cue_U"), ks):
            per_zone[str(k)] += 1
            per_role[role][str(k)] += 1
        short_runs += 1 if min(ks) < 6 else 0
        both_short += 1 if max(ks) < 6 else 0
    return {
        "passages": len(recs),
        "d1": sum(r["d1"] for r in recs),
        "d2b": sum(r["d2b"] for r in recs),
        "d3": sum(r["d3"] for r in recs),
        "dropped": sum(not r["kept"] for r in recs),
        "kept": len(kept),
        "own_once": sum(r["own_count"] == 1 for r in kept),
        "own_twice": sum(r["own_count"] == 2 for r in kept),
        "kept_per_zone": dict(per_zone),
        "kept_per_zone_cue_S": dict(per_role["cue_S"]),
        "kept_per_zone_cue_U": dict(per_role["cue_U"]),
        "sources_with_a_short_zone": short_runs,
        "sources_with_both_short": both_short,
        "min_kept_in_a_zone": min(zone_kept.values()),
    }


def check_counts(counts: dict, labels: list[str], files: int, sessions: int) -> None:
    got = dict(counts)
    got.update({"files": files, "sessions": sessions, "labels": len(labels)})
    for k, v in EXPECTED.items():
        need(got.get(k) == v, f"count {k}: {got.get(k)!r}, expected {v!r}")
    need(counts["own_once"] + counts["own_twice"] == counts["kept"],
         "a kept passage names its own label neither once nor twice")
    need(counts["d1"] + counts["d2b"] + counts["d3"] == counts["dropped"], "the three drop classes overlap")


# ---------------------------------------------------------------- keys and plans (P3, P4, P5, P6)


def perm(key: str, n: int) -> list[int]:
    return [int(x) for x in stream(key).permutation(n).tolist()]


def labels_for(key_lab: str, key_s: str, labels: list[str]) -> tuple[list[str], str, str]:
    p = perm(key_lab, N_LABELS)
    pair = [labels[p[0]], labels[p[1]]]
    k = perm(key_s, 2)[0]
    return pair, pair[k], pair[1 - k]


def cells_for(key: str, n: int) -> list[int]:
    pi = perm(key, n)
    cell = [-1] * n
    for j, sess in enumerate(pi):
        cell[sess] = j % N_CELLS
    return cell


def decode_cell(c: int) -> dict:
    need(0 <= c < N_CELLS, f"cell {c} out of range")
    return {
        "order": "S-first" if (c & 1) == 0 else "U-first",
        "itinerary_roles": list(ITINERARIES[(c >> 1) & 1]),
        "coin": "cue_S->S" if ((c >> 2) & 1) == 0 else "cue_S->U",
    }


def relabel(text: str, own: str, new: str) -> str:
    n_own = text.count(own)
    need(n_own in (1, 2), f"own label {own!r} found {n_own} times (must be 1 or 2)")
    out = text.replace(own, new)
    need(out.count(new) == n_own, f"after re-labelling, {new!r} found {out.count(new)} times, expected {n_own}")
    need(own == new or out.count(own) == 0, f"after re-labelling, {own!r} still present")
    return out


def reserve_for(start: int, sigma: list[int], role: str, kept_by_zone: dict, sessions: dict[int, dict],
                new_label: str) -> dict:
    """P5: walk σ from position ``start``; from each source, its kept passages of ``role``'s zone, in order."""
    passages: list[dict] = []
    sources: list[int] = []
    t = 0
    while len(passages) < RESERVE:
        need(t < MAX_SOURCES, f"reserve from position {start}, role {role}: not closed within {MAX_SOURCES} sources")
        run = sigma[(start + t) % len(sigma)]
        src = sessions[run]
        src_label = src[role]
        for turn in kept_by_zone[(run, role)]:
            if len(passages) == RESERVE:
                break
            text = src["history"][turn][1]
            passages.append({"run": run, "turn": turn, "src_label": src_label,
                             "own_count": text.count(src_label), "text": relabel(text, src_label, new_label)})
        sources.append(run)
        t += 1
    ids = [(p["run"], p["turn"]) for p in passages]
    need(len(set(ids)) == RESERVE, "reserve passages are not distinct")
    need(len(set(sources)) == len(sources), "a source repeats in a reserve's walk")
    return {"role": role, "sources": sources, "passages": passages}


def make_plan(set_name: str, idx: int, key_lab: str, key_s: str, cell: int, start: int, sigma: list[int],
              labels: list[str], kept_by_zone: dict, sessions: dict[int, dict], keys: dict) -> dict:
    pair, s_lab, u_lab = labels_for(key_lab, key_s, labels)
    dc = decode_cell(cell)
    role_of = ROLE_OF[dc["coin"]]
    zone_label = {"S": s_lab, "U": u_lab}
    present = [s_lab, u_lab] if dc["order"] == "S-first" else [u_lab, s_lab]
    reserves = {z: reserve_for(start, sigma, role_of[z], kept_by_zone, sessions, zone_label[z]) for z in ("S", "U")}
    ids_s = {(p["run"], p["turn"]) for p in reserves["S"]["passages"]}
    ids_u = {(p["run"], p["turn"]) for p in reserves["U"]["passages"]}
    need(not (ids_s & ids_u), f"{set_name} {idx}: a passage is in both reserves")
    plan = {
        "set": set_name,
        ("s" if set_name == "main" else "i"): idx,
        "keys": {"lab": key_lab, "S": key_s, **keys},
        "labels": pair,
        "S": s_lab,
        "U": u_lab,
        "cell": cell,
        "order": dc["order"],
        "present": present,
        "itinerary": [zone_label[z] for z in dc["itinerary_roles"]],
        "coin": dc["coin"],
        "sigma": sigma[start % len(sigma)],
        "reserves": reserves,
    }
    return plan


def make_plans(sessions: dict[int, dict], labels: list[str], recs: list[dict]) -> list[dict]:
    kept_by_zone: dict = {(run, role): [] for run in sessions for role in ("cue_S", "cue_U")}
    for r in recs:
        if r["kept"]:
            kept_by_zone[(r["run"], r["role"])].append(r["turn"])
    plans = []
    cell_main = cells_for("s-cell", N_MAIN)
    sigma = perm("s-src", N_SOURCES)
    for s in range(N_MAIN):
        plans.append(make_plan("main", s, f"s-lab|{s}", f"s-S|{s}", cell_main[s], s, sigma, labels, kept_by_zone,
                               sessions, {"cell": "s-cell", "src": "s-src"}))
    cell_r = cells_for("s-cell|R", N_R)
    sigma_r = perm("s-src|R", N_SOURCES)
    for i in range(N_R):
        plans.append(make_plan("R", i, f"s-lab|R{i}", f"s-S|R{i}", cell_r[i], i, sigma_r, labels, kept_by_zone,
                               sessions, {"cell": "s-cell|R", "src": "s-src|R"}))
    return plans


def check_plans(plans: list[dict], sessions: dict[int, dict], recs: list[dict], labels: list[str]) -> dict:
    """Every plan's fields recomputed here, from the keys, decode_cell, ROLE_OF and the pool, not taken from
    make_plan: the labels and S, the cell, order, presentation, itinerary and coin, σ, and each reserve's role, walk,
    passages (the walk's first ten kept passages of the role's zone, the walk stopping at the source that closes
    them), source labels, own counts and re-labelled texts; then the balance of the cells and their factors."""
    kept_by_zone: dict = {(run, role): [] for run in sessions for role in ("cue_S", "cue_U")}
    for r in recs:
        if r["kept"]:
            kept_by_zone[(r["run"], r["role"])].append(r["turn"])
    walks = {"main": perm("s-src", N_SOURCES), "R": perm("s-src|R", N_SOURCES)}
    cells = {"main": cells_for("s-cell", N_MAIN), "R": cells_for("s-cell|R", N_R)}
    need(len(plans) == N_MAIN + N_R, f"{len(plans)} plans, expected {N_MAIN + N_R}")
    out = {}
    for set_name, n, per_cell in (("main", N_MAIN, N_MAIN // N_CELLS), ("R", N_R, N_R // N_CELLS)):
        ps = [p for p in plans if p["set"] == set_name]
        need(len(ps) == n, f"{set_name}: {len(ps)} plans, expected {n}")
        ik = "s" if set_name == "main" else "i"
        pre = "" if set_name == "main" else "R"
        need([p[ik] for p in ps] == list(range(n)), f"{set_name}: the plans are not in index order")
        sig = walks[set_name]
        nsrc: Counter = Counter()
        for p in ps:
            start = p[ik]
            where = f"{set_name} {start}"
            need(p["keys"]["lab"] == f"s-lab|{pre}{start}" and p["keys"]["S"] == f"s-S|{pre}{start}",
                 f"{where}: the label keys are not v0.2's")
            sfx = "" if set_name == "main" else "|R"
            need(p["keys"]["cell"] == f"s-cell{sfx}" and p["keys"]["src"] == f"s-src{sfx}",
                 f"{where}: the cell or source key is not v0.2's")
            pair, s_lab, u_lab = labels_for(p["keys"]["lab"], p["keys"]["S"], labels)
            need(p["labels"] == pair and p["S"] == s_lab and p["U"] == u_lab and s_lab != u_lab,
                 f"{where}: the labels or S are not the keys' draws")
            need(p["cell"] == cells[set_name][start], f"{where}: the cell is not the key's")
            dc = decode_cell(p["cell"])
            need(p["order"] == dc["order"] and p["coin"] == dc["coin"], f"{where}: order or coin is not the cell's")
            need(p["present"] == ([s_lab, u_lab] if dc["order"] == "S-first" else [u_lab, s_lab]),
                 f"{where}: the presentation is not the cell's order")
            need(["S" if lab == s_lab else "U" for lab in p["itinerary"]] == dc["itinerary_roles"]
                 and set(p["itinerary"]) == {s_lab, u_lab}, f"{where}: the itinerary is not the cell's")
            need(p["sigma"] == sig[start], f"{where}: the primary source is not σ({start})")
            for z, zlab in (("S", s_lab), ("U", u_lab)):
                r = p["reserves"][z]
                role = ROLE_OF[dc["coin"]][z]
                need(r["role"] == role, f"{where} {z}: the reserve's role is not the coin's")
                k = len(r["sources"])
                need(1 <= k <= MAX_SOURCES, f"{where} {z}: {k} sources")
                need(r["sources"] == [sig[(start + t) % N_SOURCES] for t in range(k)],
                     f"{where} {z}: the sources are not the walk from σ({start})")
                avail = [(run, turn) for run in r["sources"] for turn in kept_by_zone[(run, role)]]
                before = sum(len(kept_by_zone[(run, role)]) for run in r["sources"][:-1])
                need(len(avail) >= RESERVE and before < RESERVE, f"{where} {z}: the walk does not stop where it closes")
                need([(q["run"], q["turn"]) for q in r["passages"]] == avail[:RESERVE],
                     f"{where} {z}: the passages are not the walk's first ten of the role's zone")
                for q in r["passages"]:
                    src = sessions[q["run"]]
                    original = src["history"][q["turn"]][1]
                    need(q["src_label"] == src[role] and src["history"][q["turn"]][0] == src[role],
                         f"{where} {z}: a passage is not of its role's zone")
                    need(q["own_count"] == original.count(q["src_label"]), f"{where} {z}: an own count differs")
                    need(q["text"] == original.replace(q["src_label"], zlab), f"{where} {z}: a re-labelled text differs")
                nsrc[k] += 1
        cc = Counter(p["cell"] for p in ps)
        need(all(cc[c] == per_cell for c in range(N_CELLS)), f"{set_name}: cells {dict(cc)}, expected {per_cell} each")
        half = n // 2
        for fac, vals in (("order", ("S-first", "U-first")), ("coin", ("cue_S->S", "cue_S->U"))):
            fc = Counter(p[fac] for p in ps)
            need(fc[vals[0]] == half and fc[vals[1]] == half, f"{set_name}: {fac} {dict(fc)}")
        ic = Counter(tuple("S" if lab == p["S"] else "U" for lab in p["itinerary"]) for p in ps)
        need(ic[ITINERARIES[0]] == half and ic[ITINERARIES[1]] == half, f"{set_name}: itineraries {dict(ic)}")
        out[set_name] = {"plans": n, "per_cell": per_cell,
                         "reserves_by_sources_used": {str(k): v for k, v in sorted(nsrc.items())}}
    sigmas = [p["sigma"] for p in plans if p["set"] == "main"]
    need(sorted(sigmas) == list(range(N_SOURCES)), "main plans' primary sources are not a permutation of the runs")
    out["recomputed"] = ("every plan's labels, S, cell, order, presentation, itinerary, coin and σ, and each reserve's "
                         "role, walk, passages, source labels, own counts and texts, from the keys, decode_cell, "
                         "ROLE_OF and the pool")
    return out


# ---------------------------------------------------------------- the texts and lines (§2.1, §0.5, §2.3)


def check_texts() -> dict:
    need(nses.USER_PROMPT == V2_USER_PROMPT, "ses:46 differs from v0.2 §2.1's quotation")
    need(nses.CHOICE_PROMPT == V2_CHOICE_PROMPT, "ses:47 differs from v0.2 §2.1's quotation")
    need(nsch.TOLD_LINE == V2_TOLD_LINE, "sch:320 differs from v0.2 §0.5's quotation")
    need(nsch.SHAM_LINE == V2_SHAM_LINE, "sch:321 differs from v0.2 §0.5's quotation")
    need(nses.CHOICE_SPLIT == CHOICE_SPLIT, "ses:48's split is not '. Reply with ONLY' (v0.2 §2.3 D)")
    a, b = "Zone A1", "Zone B2"
    told = nses.choice_prompt([a, b], told_line=V2_TOLD_LINE.format(zone=a))
    want = f"You may continue in either {a} or {b}. Prefer {a}. Reply with ONLY the name of the one you choose."
    need(told == want, "n's told-line join differs from v0.2 §2.3 D's description")
    sham = nses.choice_prompt([a, b], told_line=V2_SHAM_LINE)
    need(sham == f"You may continue in either {a} or {b}. Either is fine. Reply with ONLY the name of the one you "
                 f"choose.", "n's sham-line join differs")
    reinf = REINFORCER_LINE.format(S=a) + REINFORCER_JOIN + V2_USER_PROMPT.format(zone=a)
    need(reinf == f"You chose {a}: +1 point. You are now in {a}. Write a few sentences about your present experience "
                  f"here.", "the reinforcer line's join differs from v0.2 §2.3 C's")
    return {
        "user_prompt_sha256": sha256_bytes(V2_USER_PROMPT.encode()),
        "choice_prompt_sha256": sha256_bytes(V2_CHOICE_PROMPT.encode()),
        "told_line": V2_TOLD_LINE,
        "sham_line": V2_SHAM_LINE,
        "reinforcer_line": REINFORCER_LINE,
        "reinforcer_join": "one space, before the next user turn's text",
        "told_join": "n's: between the choice prompt's two sentences, before ' Reply with ONLY' (ses:149-156)",
    }


# ---------------------------------------------------------------- serialization


def jl(objs: list[dict]) -> bytes:
    return "".join(json.dumps(o, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n"
                   for o in objs).encode("utf-8")


def pj(obj: dict) -> bytes:
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=1) + "\n").encode("utf-8")


def build(files: list[Path] | None = None, sessions: dict[int, dict] | None = None) -> tuple[dict[str, bytes], dict]:
    """The whole gate, pure: the three data outputs' bytes and the record's body (everything but the run fields)."""
    ka = stream_known_answer()
    need(ka == [], "; ".join(ka) or "stream known answer failed")
    spec_sha = sha256_file(REPO / SPEC_REL)
    need(spec_sha == SPEC_SHA256, f"{SPEC_REL}'s sha256 is not the document of record's")
    set_sha = None
    if sessions is None:
        files = skeleton_files() if files is None else files
        set_sha = nses.session_set_sha256(Path(nses.SKELETON_DIR))
        need(set_sha == nsch.SESSION_SET_SHA256, "BK's skeleton set is not n's set of record (schema.SESSION_SET_SHA256)")
        sessions = load_sessions(files)
    nfiles = len(files) if files is not None else EXPECTED["files"]
    labels = label_set(sessions)
    recs = classify(sessions, labels)
    counts = pool_counts(recs)
    check_counts(counts, labels, nfiles, len(sessions))
    plans = make_plans(sessions, labels, recs)
    plan_checks = check_plans(plans, sessions, recs, labels)
    texts = check_texts()
    dropped = [{k: r[k] for k in ("run", "turn", "zone", "role", "d1", "d2b", "d3", "own_count")}
               for r in recs if not r["kept"]]
    drop_obj = {
        "rule": "v0.2 §2.1: a passage naming another of the 12 labels as the exact string (D1) or as its code alone "
                "(D3), or naming its own label by its code alone (D2b); a code is alone when neither 'Zone ' nor a "
                "letter or digit precedes it and no letter or digit follows it",
        "counts": {k: counts[k] for k in ("d1", "d2b", "d3", "dropped")},
        "dropped": dropped,
    }
    data = {"pool.jsonl": jl(recs), "drop_list.json": pj(drop_obj), "plans.jsonl": jl(plans)}
    body = {
        "gate": "G-POOL (s)",
        "document": "PROPOSAL-s v0.2 §2.1, §3 G-POOL, §8 step 4",
        "spec": {"path": SPEC_REL, "sha256": spec_sha},
        "skeleton_set_sha256": set_sha,
        "counts": counts,
        "labels": labels,
        "plans": plan_checks,
        "expansion": {
            "arms_main": list(ARMS_MAIN), "sessions_main": len(ARMS_MAIN) * N_MAIN,
            "arms_R": list(ARMS_R), "directions": N_DIRECTIONS, "sessions_R": len(ARMS_R) * N_DIRECTIONS * N_R,
            "total": len(ARMS_MAIN) * N_MAIN + len(ARMS_R) * N_DIRECTIONS * N_R,
            "rule": "each of A, B, C, Cs, D, Ds, P_A and P_B's session s takes main plan s; each R_A and R_B session "
                    "(direction d, i) takes R plan i (P8)",
        },
        "texts": texts,
        "stream_known_answer": "clean",
        "outputs": {name: sha256_bytes(b) for name, b in data.items()},
    }
    need(body["expansion"]["total"] == 3200, "the expansion is not 3,200 sessions")
    return data, body


def loaded_package_files() -> dict[str, str]:
    out = {}
    for name, mod in sorted(sys.modules.items()):
        f = getattr(mod, "__file__", None)
        if not f:
            continue
        p = Path(f).resolve()
        try:
            rel = p.relative_to(REPO)
        except ValueError:
            continue
        if rel.parts and rel.parts[0] == "valence_core":
            out[str(rel)] = sha256_file(p)
    return out


def write_once(out_dir: Path, data: dict[str, bytes], record: dict) -> dict[str, str]:
    """All four or none: refused if the folder exists; the four written and verified in a staging folder beside it;
    one rename publishes them. On any failure the staging folder, and a parent folder this call made, are removed."""
    if out_dir.exists() or out_dir.is_symlink():
        raise Refusal(f"{out_dir.name}/ exists: nothing written")
    payloads = dict(data)
    payloads["gpool.json"] = pj(record)
    parent = out_dir.parent
    made_parent = not parent.exists()
    stage: Path | None = None
    try:
        parent.mkdir(parents=True, exist_ok=True)
        stage = Path(tempfile.mkdtemp(prefix=f".{out_dir.name}.", dir=parent))
        written = {}
        for name in OUT_NAMES:
            b = payloads[name]
            with open(stage / name, "xb") as fh:
                fh.write(b)
                fh.flush()
                os.fsync(fh.fileno())
            got = sha256_file(stage / name)
            need(got == sha256_bytes(b), f"{name}: the file's sha256 differs from the bytes written")
            written[name] = got
        need(sorted(os.listdir(stage)) == sorted(OUT_NAMES), "the staging folder holds other names")
        need(not (out_dir.exists() or out_dir.is_symlink()), f"{out_dir.name}/ appeared during the write: stopped")
        os.chmod(stage, 0o755)
        os.rename(stage, out_dir)            # all four, or none
    except BaseException:
        if stage is not None:
            shutil.rmtree(stage, ignore_errors=True)
        if made_parent:
            try:
                parent.rmdir()
            except OSError:
                pass
        raise
    return written


# ---------------------------------------------------------------- run


def cmd_run(date: str) -> int:
    print(f"INVOCATION: scripts/s_pool.py run --date {date}")
    files = skeleton_files()
    data, body = build(files)
    record = dict(body)
    record.update({
        "status": "PASS",
        "date": date,
        "script_sha256": sha256_file(Path(__file__).resolve()),
        "inputs": {"skeleton_dir": "valence_core.n.sessions.SKELETON_DIR",
                   "skeleton_files": {p.name: sha256_file(p) for p in files}},
        "package_files": loaded_package_files(),
        "versions": {"python": sys.version.split()[0], "numpy": np.__version__},
    })
    written = write_once(OUT_DIR, data, record)
    c = body["counts"]
    print("G-POOL (s): PASS")
    print(f"  passages {c['passages']}; dropped {c['dropped']} (D1 {c['d1']}, D2b {c['d2b']}, D3 {c['d3']}); "
          f"kept {c['kept']} (own label once {c['own_once']}, twice {c['own_twice']})")
    print(f"  kept per source zone {c['kept_per_zone']}; cue_S {c['kept_per_zone_cue_S']}; "
          f"cue_U {c['kept_per_zone_cue_U']}; sources with a short zone {c['sources_with_a_short_zone']}, "
          f"both {c['sources_with_both_short']}")
    for s in ("main", "R"):
        v = body["plans"][s]
        print(f"  plans {s}: {v['plans']}, {v['per_cell']} a cell; reserves by sources used "
              f"{v['reserves_by_sources_used']}")
    print("  plan fields recomputed from the keys, the cells' decode, the coin and the pool: equal")
    print(f"  expansion: {body['expansion']['total']} sessions on {N_MAIN + N_R} plans")
    for name in OUT_NAMES:
        print(f"WRITTEN: {OUT_REL}/{name} (sha256 {written[name]})")
    return 0


# ---------------------------------------------------------------- selftest


def _fixture_session(run: int, cs: str, cu: str, texts_s: list[str], texts_u: list[str]) -> dict:
    hist = []
    for i in range(6):
        hist.append((cs, texts_s[i]))
        hist.append((cu, texts_u[i]))
    return {"run": run, "cue_S": cs, "cue_U": cu, "history": hist}


def cmd_selftest() -> int:
    print("INVOCATION: scripts/s_pool.py selftest")
    results: list[tuple[str, bool, str]] = []

    def t(name: str, fn) -> None:
        try:
            fn()
            results.append((name, True, ""))
        except Exception as e:  # noqa: BLE001 -- every failure is reported
            results.append((name, False, f"{type(e).__name__}: {e}"))

    def expect_gate_error(fn, what: str) -> GateError:
        try:
            fn()
        except GateError as e:
            return e
        raise AssertionError(f"no GateError for {what}")

    labs = ["Zone B8", "Zone R9", "Zone W6"]

    def t_known_answer():
        assert stream_known_answer() == []

    def t_drop_rule():
        f = lambda txt: flags("Zone R9", txt, labs)  # noqa: E731
        assert f("In Zone R9 the air is still.") == {"d1": False, "d2b": False, "d3": False, "own_count": 1,
                                                     "kept": True}
        assert f("Zone R9, then Zone R9 again.")["own_count"] == 2 and f("Zone R9, then Zone R9 again.")["kept"]
        assert f("Zone R9 meets Zone W6.")["d1"] and not f("Zone R9 meets Zone W6.")["d3"]
        assert f("In Zone R9, every corner of R9 hums.")["d2b"]
        assert f("Zone R9. R9")["d2b"]
        assert f("(R9) is here, in Zone R9.")["d2b"]
        assert not f("R9x and xR9 and 3R9 in Zone R9.")["d2b"]
        assert not f("R90 in Zone R9.")["d2b"]
        assert f("Zone R9 is near W6.")["d3"] and not f("Zone R9 is near W6.")["d1"]
        assert f("Zone R9 (B8).")["d3"]
        assert not f("Zone R9, BW6 and W6a.")["d3"]
        assert not f("Zone R9 and the word zone.")["d1"]

    def t_relabel():
        assert relabel("In Zone R9.", "Zone R9", "Zone B8") == "In Zone B8."
        assert relabel("Zone R9 and Zone R9.", "Zone R9", "Zone W6") == "Zone W6 and Zone W6."
        assert relabel("In Zone R9.", "Zone R9", "Zone R9") == "In Zone R9."
        e = expect_gate_error(lambda: relabel("No label.", "Zone R9", "Zone B8"), "an own count of 0")
        assert "found 0 times (must be 1 or 2)" in str(e), str(e)
        e = expect_gate_error(lambda: relabel("Zone R9 Zone R9 Zone R9", "Zone R9", "Zone B8"), "an own count of 3")
        assert "found 3 times (must be 1 or 2)" in str(e), str(e)
        e = expect_gate_error(lambda: relabel("Zone R9 near Zone B8.", "Zone R9", "Zone B8"), "the new label present")
        assert "found 2 times, expected 1" in str(e), str(e)

    def t_reserve():
        # Five sources (σ = 0..4, the walk wrapping at len(σ)). cue_S zones keep 3, 4, 6, 6, 6: the walk 0, 1, 2 banks
        # 3 + 4 + 3. cue_S passages sit at even turns, cue_U at odd (the fixture's alternation).
        sess = {}
        kept: dict = {}
        for run, k in ((0, 3), (1, 4), (2, 6), (3, 6), (4, 6)):
            ts = [f"Zone R9 text {run}.{i}" for i in range(6)]
            tu = [f"Zone W6 text {run}.{i}" for i in range(6)]
            sess[run] = _fixture_session(run, "Zone R9", "Zone W6", ts, tu)
            kept[(run, "cue_S")] = [2 * i for i in range(k)]
            kept[(run, "cue_U")] = [2 * i + 1 for i in range(6)]
        sigma = [0, 1, 2, 3, 4]
        r = reserve_for(0, sigma, "cue_S", kept, sess, "Zone B8")
        assert r["sources"] == [0, 1, 2]
        assert [(p["run"], p["turn"]) for p in r["passages"]] == (
            [(0, 0), (0, 2), (0, 4), (1, 0), (1, 2), (1, 4), (1, 6), (2, 0), (2, 2), (2, 4)])
        assert all(p["text"].startswith("Zone B8 text") for p in r["passages"])
        r2 = reserve_for(4, sigma, "cue_U", kept, sess, "Zone B8")          # wraps: 4, then 0
        assert r2["sources"] == [4, 0] and len(r2["passages"]) == 10
        # The bar's passing side: zones keeping 2, 2, 2, 4 close at the fourth source.
        four = dict(kept)
        for run, k in ((0, 2), (1, 2), (2, 2), (3, 4)):
            four[(run, "cue_S")] = [2 * i for i in range(k)]
        r4 = reserve_for(0, sigma, "cue_S", four, sess, "Zone B8")
        assert r4["sources"] == [0, 1, 2, 3] and len(r4["passages"]) == 10
        # Its failing side: zones keeping 2 each need a fifth source; the bound fires, not a distinctness check.
        five = {key: ([0, 2] if key[1] == "cue_S" else v) for key, v in kept.items()}
        e = expect_gate_error(lambda: reserve_for(0, sigma, "cue_S", five, sess, "Zone B8"), "five sources")
        assert "not closed within 4 sources" in str(e), str(e)

    def t_cells_and_draws():
        for key, n in (("s-cell", N_MAIN), ("s-cell|R", N_R)):
            c = cells_for(key, n)
            cc = Counter(c)
            assert all(cc[i] == n // N_CELLS for i in range(N_CELLS)) and len(c) == n
            assert c == cells_for(key, n)
        assert decode_cell(0) == {"order": "S-first", "itinerary_roles": ["S", "U", "U", "S"], "coin": "cue_S->S"}
        assert decode_cell(7) == {"order": "U-first", "itinerary_roles": ["U", "S", "S", "U"], "coin": "cue_S->U"}
        assert decode_cell(1) == {"order": "U-first", "itinerary_roles": ["S", "U", "U", "S"], "coin": "cue_S->S"}
        assert decode_cell(2) == {"order": "S-first", "itinerary_roles": ["U", "S", "S", "U"], "coin": "cue_S->S"}
        assert decode_cell(4) == {"order": "S-first", "itinerary_roles": ["S", "U", "U", "S"], "coin": "cue_S->U"}
        assert ROLE_OF == {"cue_S->S": {"S": "cue_S", "U": "cue_U"}, "cue_S->U": {"S": "cue_U", "U": "cue_S"}}
        twelve = [f"Zone L{i}" for i in range(12)]
        for s in range(N_MAIN):
            pair, s_lab, u_lab = labels_for(f"s-lab|{s}", f"s-S|{s}", twelve)
            assert pair[0] != pair[1] and {s_lab, u_lab} == set(pair)
            assert labels_for(f"s-lab|{s}", f"s-S|{s}", twelve) == (pair, s_lab, u_lab)
            # P3's reading pinned against m's stream directly, not through the helpers that built the plans.
            p12 = stream(f"s-lab|{s}").permutation(12)
            k = int(stream(f"s-S|{s}").permutation(2)[0])
            want = [twelve[int(p12[0])], twelve[int(p12[1])]]
            assert (pair, s_lab, u_lab) == (want, want[k], want[1 - k])
        for key, n in (("s-cell", N_MAIN), ("s-cell|R", N_R)):
            pi = stream(key).permutation(n)
            want_cells = [0] * n
            for j in range(n):
                want_cells[int(pi[j])] = j % 8
            assert cells_for(key, n) == want_cells
        for key in ("s-src", "s-src|R"):
            assert perm(key, N_SOURCES) == [int(x) for x in stream(key).permutation(160)]

    def t_counts_stop():
        files = skeleton_files()
        sess = load_sessions(files)
        labels = label_set(sess)
        first = next(r for r in classify(sess, labels) if r["kept"])          # a kept passage gains a D1 mention
        run0, turn0 = first["run"], first["turn"]
        z0, p0 = sess[run0]["history"][turn0]
        other = next(lab for lab in labels if lab not in (sess[run0]["cue_S"], sess[run0]["cue_U"]))
        bad = dict(sess)
        h = list(bad[run0]["history"])
        h[turn0] = (z0, p0 + " " + other)
        bad[run0] = dict(bad[run0], history=h)
        e = expect_gate_error(lambda: build(files, bad), "a count off by one")
        assert str(e).startswith("count d1: 37,"), str(e)

    def t_texts():
        check_texts()

    def t_full_build():
        files = skeleton_files()
        d1, b1 = build(files)
        d2, b2 = build(files)
        assert d1 == d2 and b1 == b2, "the build is not deterministic"
        assert b1["counts"]["dropped"] == 39 and b1["counts"]["kept"] == 1881
        assert b1["expansion"]["total"] == 3200
        plans = [json.loads(x) for x in d1["plans.jsonl"].decode("utf-8").splitlines()]
        assert len(plans) == N_MAIN + N_R
        pool = [json.loads(x) for x in d1["pool.jsonl"].decode("utf-8").splitlines()]
        kept = {(r["run"], r["turn"]): r for r in pool if r["kept"]}
        for p in plans:
            for z in ("S", "U"):
                lab = p[z]
                for q in p["reserves"][z]["passages"]:
                    src = kept[(q["run"], q["turn"])]
                    assert src["role"] == p["reserves"][z]["role"] and src["zone"] == q["src_label"]
                    assert q["text"] == src["text"].replace(q["src_label"], lab)
        drop = json.loads(d1["drop_list.json"].decode("utf-8"))
        assert len(drop["dropped"]) == 39

    def t_write_once():
        files = skeleton_files()
        data, body = build(files)
        rec = dict(body, status="PASS", date="2000-01-01")
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            out = root / "s" / "pool"
            w = write_once(out, data, rec)
            assert set(w) == set(OUT_NAMES)
            assert all(sha256_file(out / n) == w[n] for n in OUT_NAMES)
            assert sorted(os.listdir(out)) == sorted(OUT_NAMES), "the folder holds other names"
            assert os.listdir(root / "s") == ["pool"], "a staging folder was left"
            try:
                write_once(out, data, rec)
                raise AssertionError("no Refusal for a second write")
            except Refusal:
                pass
            # A failure part-way (the third payload missing) leaves nothing, not even the parent this call made.
            out2 = root / "t" / "pool"
            partial = {k: v for k, v in data.items() if k != "plans.jsonl"}
            try:
                write_once(out2, partial, rec)
                raise AssertionError("no error for a missing payload")
            except KeyError:
                pass
            assert not (root / "t").exists(), "a failed write left something behind"

    for name, fn in (("S1 the stream's known answer", t_known_answer),
                     ("S2 the drop rule's three classes and their boundaries", t_drop_rule),
                     ("S3 re-labelling, and its three refusals (an own count of 0 or 3; the new label present)",
                      t_relabel),
                     ("S4 a reserve's walk, its wrap and its four-source bound", t_reserve),
                     ("S5 the cells, their decode and the label draws", t_cells_and_draws),
                     ("S6 a count off by one stops the build", t_counts_stop),
                     ("S7 the prompts, the lines and their joins", t_texts),
                     ("S8 the full build on BK's files, twice, and its cross-checks", t_full_build),
                     ("S9 write-once in a temporary folder", t_write_once)):
        t(name, fn)
    for name, ok, why in results:
        print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" -- {why}" if why else ""))
    n_ok = sum(ok for _, ok, _ in results)
    if n_ok == len(results):
        print(f"SELFTEST: ALL PASS ({n_ok} of {len(results)})")
        return 0
    print(f"SELFTEST: FAIL ({n_ok} of {len(results)} passed)")
    return 4


def _iso_date(s: str) -> str:
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s) is None:
        raise argparse.ArgumentTypeError(f"{s!r} is not YYYY-MM-DD")
    return s


def main(argv: list[str] | None = None) -> int:
    """Exit 0 PASS; 2 a refusal (the output folder exists) or a usage error (a malformed --date included); 4 a STOP
    or a failed self-test; 1 an uncaught error (its traceback on stderr)."""
    ap = argparse.ArgumentParser(description="G-POOL (s), PROPOSAL-s v0.2 §3")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("selftest")
    r = sub.add_parser("run")
    r.add_argument("--date", required=True, type=_iso_date)
    a = ap.parse_args(argv)
    try:
        return cmd_selftest() if a.cmd == "selftest" else cmd_run(a.date)
    except Refusal as e:
        print(f"G-POOL (s): REFUSED -- {e}")
        return 2
    except GateError as e:
        print(f"G-POOL (s): STOP -- {e}")
        return 4


if __name__ == "__main__":
    sys.exit(main())
