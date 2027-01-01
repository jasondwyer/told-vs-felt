#!/usr/bin/env python3
"""G-POOL (x) and x's rendering (PROPOSAL-x v0.2 §2.2, §2.3 and §3): model-free, on the laptop, each run once.

    python -I -B scripts/x_pool.py selftest
    python -I -B scripts/x_pool.py trial --tokenizer-dir DIR --out DIR
    python -I -B scripts/x_pool.py run --date YYYY-MM-DD
    python -I -B scripts/x_pool.py render --tokenizer-dir DIR --date YYYY-MM-DD

``run`` writes data/x/pool/ (plans.jsonl, gpool.json) and ``render`` data/x/ids/ (segments.json, passages.jsonl,
MANIFEST.json), each once, by one rename, and refuses if its folder exists. x's keys (``x-...``) are drawn by ``run``
and nowhere else: ``selftest`` and ``trial`` draw under ``xtrial-...`` and write outside the repository.

THE PLANS. s's generator, ``scripts/s_pool.py`` as committed (its sha256 asserted; under s's keys it gives back both
of s's plan files byte for byte), under keys of x's own. Code's readings, s's P1-P7 (s_pool.py's docstring) with:
  X1  320 sessions, s = 0..319. ``x-cell``'s permutation of 320 = π: session π[j] takes cell j mod 8 (40 a cell).
      ``x-src``'s permutation of the 160 runs = σ: session s walks from σ(s mod 160), so the walk is made twice and
      sessions i and i + 160 show the same passages.
  X2  A session's labels and S are drawn together, under ``x-lab|{s}`` and ``x-S|{s}``. A redraw, the k-th, takes both
      under ``x-lab|{s}|r{k}`` and ``x-S|{s}|r{k}``; its cell and its source stay.
  X3  Two plans are equal iff five things are (v0.2 §2.2): the primary source; the two labels; the label that stands
      first in the choice prompt; the labels of the forced rounds; the source zone that feeds each label
      (``plan_class``). A plan's mirror has the same five. The check has them a second way, from the texts themselves
      (``text_class``).
  X4  Sessions are taken in order. Each is compared with the 400 plans the box has read for s (160 main, 40 R,
      G-FID-s's 160 and 40) and with the plans kept for x's earlier sessions, and is redrawn until it equals none.

THE LINES (v0.2 §2.3), read from the document itself and asserted equal to the constants here: C1's is s's. One space
joins a line to the next user turn's text, as in s. C0's line is C1's, and C10's, with the points replaced by
"+0 points.": so a branch's zero form is C0's.

THE RENDERING. s's three tokenizer files at the sha256s of data/s/ids/MANIFEST.json, in G-DATA's environment, offline.
The segments are s's (``valence_core/s/render.py``'s texts), each one ``encode`` of its whole text with no special
tokens added: the zone turn; the zone turn with each of the three lines; the choice turn with no line; the label; the
closing pair; each plan's twenty passage turns. Every join a session or a branch of x can make is asserted
``encode(a + b) == encode(a) + encode(b)``. Each plan's forced phase and its first read are rendered whole, and so is
its ninth read in each arm, under one sequence of picks (plan s's is s mod 256 in eight bits), and equal the
concatenation. What s's rendering of record also holds (the zone turns, C1's, the choice turns, the labels, the pair,
and every passage of the same run, turn and label) must be s's ids. Last, no read that a session or a branch of x can
make has the ids of a read of another session of x or of a session of s: every read of x begins with its session's
forced phase and first choice turn (its stem), every read of s with its forced phase, and the stems are compared.

stdout prints counts, checks, keys and digests; never a passage's text or an id sequence.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import re
import shutil
import sys
import tempfile
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

SPEC_REL = "PROPOSAL-x-announced-point-calibration-v0_2.md"
SPEC_SHA256 = "e5bdb45f9a20e612608532dda74c3a0eee964194f929937708410f57aa13bc89"
TEXTS_REL = "results/raw/2026-12-31_x-v0_2-referent-check_design-to-code_answers.md"      # the seat's two texts
TEXTS_SHA256 = "1c8db17bfd0744f64ec32ba639c7527d0e5acc499e164f633410a3a4165dd9db"
S_POOL_REL = "scripts/s_pool.py"
S_POOL_SHA256 = "c44bd05e738b5747384c21ca910e41ab8e8db419f1c3183ea700be8721ad2945"
#: s's committed files that this gate reads, each at its sha256 of record.
S_FILES = {"data/s/pool/pool.jsonl": "69d9a3736a38346a4cd1af53f76cd4e4a30d68e02004e5a535ba0a3dce1693a2",
           "data/s/pool/plans.jsonl": "fde90fb34ba2fddbcb53a5fbb75c3bcf941603aee405b6394c3c9036c61ebbb5",
           "data/s/gfid/set/plans.jsonl": "3d04e0b9ea00b03d9c3415ecc72afc93b1b9ecbd73fdb25352cc532440b48c9e",
           "data/s/ids/MANIFEST.json": "6f4f4d8b44cd0bd5a92d1c2f8148a0870e797a0944c6231ef21e88313937fb26",
           "data/s/gfid/ids/MANIFEST.json": "8ac8be64e5432422eef02211fb65aad7100b68ef630f7bbfc07a55bad8617078"}

KEYS_OF_RECORD = "x-"
KEYS_OF_TRIAL = "xtrial-"
N = 320
N_CELLS = 8
MAX_REDRAWS = 60                      # a bound on the loop, never expected: a STOP past it
ARMS = ("C1", "C0", "Cs", "C10")
LINES = {"C1": "You chose {S}: +1 point.", "C0": "You chose {S}: +0 points.", "C10": "You chose {S}: +10 points."}
POINTS = {"C1": "+1 point.", "C0": "+0 points.", "C10": "+10 points."}
JOIN = " "
#: v0.2 §2.3's bullets, each holding its arm's line between double quotes.
LINE_BULLETS = {"C1": "- **C1, the point:** ", "C0": "- **C0, the zero:** ", "C10": "- **C10, a second dose** "}

POOL_REL, IDS_REL = "data/x/pool", "data/x/ids"
POOL_NAMES = ("plans.jsonl", "gpool.json")
IDS_NAMES = ("segments.json", "passages.jsonl", "MANIFEST.json")
GPOOL_SCHEMA = "x-gpool-v1"
IDS_SCHEMA = "x-ids-v1"


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    return sha256_bytes(p.read_bytes())


def load_s_pool():
    """scripts/s_pool.py, the generator of record, at its sha256."""
    p = REPO / S_POOL_REL
    if sha256_file(p) != S_POOL_SHA256:
        raise SystemExit(f"STOP: {S_POOL_REL} is not G-POOL (s)'s script of record")
    spec = importlib.util.spec_from_file_location("s_pool", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sp = load_s_pool()
GateError, Refusal, need = sp.GateError, sp.Refusal, sp.need


def read_pinned(rel: str) -> bytes:
    b = (REPO / rel).read_bytes()
    need(sha256_bytes(b) == S_FILES[rel], f"{rel} is not at its sha256 of record")
    return b


def jlines(b: bytes) -> list[dict]:
    return [json.loads(x) for x in b.decode("utf-8").splitlines()]


# ---------------------------------------------------------------- the inputs: s's pool and the plans the box has read


@dataclass
class Inputs:
    sessions: dict                       # BK's sessions by run
    labels: list
    recs: list                           # every passage with its role and flags (s_pool.classify)
    kept_by_zone: dict                   # (run, role) -> the kept turns, in order
    read_plans: list                     # [(name, plan)]: the 400 plans the box has read for s


def load_inputs() -> Inputs:
    bad = sp.stream_known_answer()
    need(not bad, "; ".join(bad))
    sessions = sp.load_sessions(sp.skeleton_files())
    labels = sp.label_set(sessions)
    recs = sp.classify(sessions, labels)
    need(sp.jl(recs) == read_pinned("data/s/pool/pool.jsonl"), "the pool made here is not s's pool of record")
    kept: dict = {(run, role): [] for run in sessions for role in ("cue_S", "cue_U")}
    for r in recs:
        if r["kept"]:
            kept[(r["run"], r["role"])].append(r["turn"])
    main, gfid = read_pinned("data/s/pool/plans.jsonl"), read_pinned("data/s/gfid/set/plans.jsonl")
    need(sp.jl(s_plans_under("s-", "s-src", sessions, labels, kept)) == main,
         "the generator under s's keys does not give back s's plans byte for byte")
    need(sp.jl(s_plans_under("s-gfid|", "s-gfid|src", sessions, labels, kept)) == gfid,
         "the generator under G-FID-s's keys does not give back its set byte for byte")
    read_plans = []
    for name, b in (("s", main), ("G-FID-s", gfid)):
        for p in jlines(b):
            read_plans.append((f"{name} {p['set']} {p['s'] if p['set'] == 'main' else p['i']}", p))
    need(Counter(n.rsplit(" ", 1)[0] for n, _ in read_plans) ==
         {"s main": 160, "s R": 40, "G-FID-s main": 160, "G-FID-s R": 40}, "the plans the box has read are not 400")
    return Inputs(sessions, labels, recs, kept, read_plans)


def s_plans_under(base: str, src: str, sessions: dict, labels: list, kept: dict) -> list:
    """``s_pool.make_plans``'s loop under keys beginning with ``base`` ("s-" gives s's own)."""
    out = []
    cell, sigma = sp.cells_for(f"{base}cell", sp.N_MAIN), sp.perm(src, sp.N_SOURCES)
    for s in range(sp.N_MAIN):
        out.append(sp.make_plan("main", s, f"{base}lab|{s}", f"{base}S|{s}", cell[s], s, sigma, labels, kept, sessions,
                                {"cell": f"{base}cell", "src": src}))
    cell_r, sigma_r = sp.cells_for(f"{base}cell|R", sp.N_R), sp.perm(f"{src}|R", sp.N_SOURCES)
    for i in range(sp.N_R):
        out.append(sp.make_plan("R", i, f"{base}lab|R{i}", f"{base}S|R{i}", cell_r[i], i, sigma_r, labels, kept,
                                sessions, {"cell": f"{base}cell|R", "src": f"{src}|R"}))
    return out


# ---------------------------------------------------------------- equality (X3)


def plan_class(p: dict) -> tuple:
    """v0.2 §2.2's five things. Which label is S is not among them, nor the order the labels were drawn in."""
    feeds = tuple(sorted((p[z], p["reserves"][z]["role"]) for z in ("S", "U")))
    return p["sigma"], tuple(sorted((p["S"], p["U"]))), p["present"][0], tuple(p["itinerary"]), feeds


def text_class(p: dict) -> tuple:
    """The same, from the texts: the choice prompt, the forced rounds' zone prompts, and under each label the passages
    its reserve takes from the primary source, in order."""
    a, b = p["present"]
    primary = tuple(sorted((p[z], tuple(q["text"] for q in p["reserves"][z]["passages"] if q["run"] == p["sigma"]))
                           for z in ("S", "U")))
    return (sp.V2_CHOICE_PROMPT.format(a=a, b=b), tuple(sp.V2_USER_PROMPT.format(zone=z) for z in p["itinerary"]),
            primary)


def mirror(p: dict) -> dict:
    """The plan with S and U swapped and its cell's three factors reversed (cell ^ 7): the same texts."""
    m = dict(p, S=p["U"], U=p["S"], cell=p["cell"] ^ 7, reserves={"S": p["reserves"]["U"], "U": p["reserves"]["S"]})
    dc = sp.decode_cell(m["cell"])
    return dict(m, order=dc["order"], coin=dc["coin"])


# ---------------------------------------------------------------- the plans (X1, X2, X4)


def draw(base: str, s: int, k: int, cell: list, sigma: list, inp: Inputs) -> dict:
    sfx = f"|r{k}" if k else ""
    return sp.make_plan("main", s, f"{base}lab|{s}{sfx}", f"{base}S|{s}{sfx}", cell[s], s, sigma, inp.labels,
                        inp.kept_by_zone, inp.sessions, {"cell": f"{base}cell", "src": f"{base}src"})


def make_plans(base: str, inp: Inputs, draw_fn=draw) -> tuple[list, list]:
    """(the 320 plans, the redraws): X4's loop. ``draw_fn`` is the self-test's way to force an equality."""
    cell, sigma = sp.cells_for(f"{base}cell", N), sp.perm(f"{base}src", sp.N_SOURCES)
    seen: dict = {}
    for name, p in inp.read_plans:
        seen.setdefault(plan_class(p), (name, p["S"]))
    plans, redraws = [], []
    for s in range(N):
        failed = []
        for k in range(MAX_REDRAWS + 1):
            p = draw_fn(base, s, k, cell, sigma, inp)
            hit = seen.get(plan_class(p))
            if hit is None:
                break
            failed.append({"keys": {"lab": p["keys"]["lab"], "S": p["keys"]["S"]}, "labels": p["labels"], "S": p["S"],
                           "equals": hit[0], "as": "the plan itself" if hit[1] == p["S"] else "its mirror"})
        else:
            raise GateError(f"session {s}: no plan after {MAX_REDRAWS} redraws")
        seen[plan_class(p)] = (f"x {s}", p["S"])
        plans.append(p)
        if failed:
            redraws.append({"s": s, "failed": failed, "kept": {"lab": p["keys"]["lab"], "S": p["keys"]["S"]}})
    return plans, redraws


def check_plans(base: str, plans: list, redraws: list, inp: Inputs) -> dict:
    """Every plan's fields recomputed from the keys, the cells' decode, the coin and the pool, not taken from
    ``make_plan``; the redraws' record replayed; the equality tested a second way, on the texts."""
    need([p.get("s") for p in plans] == list(range(N)) and all(p["set"] == "main" for p in plans),
         "the plans are not sessions 0..319 in order")
    pi = sp.perm(f"{base}cell", N)
    cell = {sess: j % N_CELLS for j, sess in enumerate(pi)}
    sig = sp.perm(f"{base}src", sp.N_SOURCES)
    by_s = {r["s"]: r for r in redraws}
    need(len(by_s) == len(redraws) and [r["s"] for r in redraws] == sorted(by_s), "the redraws are not in order")
    sources_used: Counter = Counter()
    for p in plans:
        s, where = p["s"], f"session {p['s']}"
        k = len(by_s[s]["failed"]) if s in by_s else 0
        sfx = f"|r{k}" if k else ""
        need(p["keys"] == {"lab": f"{base}lab|{s}{sfx}", "S": f"{base}S|{s}{sfx}", "cell": f"{base}cell",
                           "src": f"{base}src"}, f"{where}: its keys are not its draw's")
        pair, s_lab, u_lab = sp.labels_for(p["keys"]["lab"], p["keys"]["S"], inp.labels)
        need(p["labels"] == pair and (p["S"], p["U"]) == (s_lab, u_lab) and s_lab != u_lab, f"{where}: labels or S")
        need(p["cell"] == cell[s], f"{where}: the cell is not the key's")
        dc = sp.decode_cell(p["cell"])
        need((p["order"], p["coin"]) == (dc["order"], dc["coin"]), f"{where}: order or coin")
        need(p["present"] == ([s_lab, u_lab] if dc["order"] == "S-first" else [u_lab, s_lab]), f"{where}: present")
        need(p["itinerary"] == [{"S": s_lab, "U": u_lab}[z] for z in dc["itinerary_roles"]], f"{where}: itinerary")
        need(p["sigma"] == sig[s % sp.N_SOURCES], f"{where}: the primary source is not the walk's")
        need(sorted(p["reserves"]) == ["S", "U"], f"{where}: the reserves")
        for z, zlab in (("S", s_lab), ("U", u_lab)):
            r, role = p["reserves"][z], sp.ROLE_OF[dc["coin"]][z]
            want, used = [], []
            for t in range(sp.MAX_SOURCES):
                if len(want) >= sp.RESERVE:
                    break
                run = sig[(s + t) % sp.N_SOURCES]
                used.append(run)
                want += [(run, turn) for turn in inp.kept_by_zone[(run, role)]]
            need(len(want) >= sp.RESERVE and r["role"] == role and r["sources"] == used, f"{where} {z}: the walk")
            need([(q["run"], q["turn"]) for q in r["passages"]] == want[:sp.RESERVE], f"{where} {z}: the passages")
            for q in r["passages"]:
                zone, original = inp.sessions[q["run"]]["history"][q["turn"]]
                need(q["src_label"] == zone == inp.sessions[q["run"]][role], f"{where} {z}: a passage's source label")
                need(q["own_count"] == original.count(zone), f"{where} {z}: an own count")
                need(q["text"] == original.replace(zone, zlab) and zlab in q["text"], f"{where} {z}: a text")
            sources_used[str(len(used))] += 1
    per_cell = Counter(p["cell"] for p in plans)
    need(per_cell == {c: N // N_CELLS for c in range(N_CELLS)}, f"cells {dict(per_cell)}")
    need(Counter(p["sigma"] for p in plans) == {r: 2 for r in range(sp.N_SOURCES)}, "a source is not walked twice")
    need(all(plans[i]["sigma"] == plans[i + sp.N_SOURCES]["sigma"] for i in range(sp.N_SOURCES)),
         "sessions i and i + 160 do not share their source")
    # equality, by the five things and by the texts; the two must part the 720 plans alike
    every = inp.read_plans + [(f"x {p['s']}", p) for p in plans]
    both = {(plan_class(p), text_class(p)) for _, p in every}
    n_five, n_text = len({plan_class(p) for _, p in every}), len({text_class(p) for _, p in every})
    need(len(both) == n_five == n_text, "the five things and the texts do not part the plans alike")
    old = {text_class(p) for _, p in inp.read_plans}
    mine = [text_class(p) for p in plans]
    need(len(set(mine)) == N and not old & set(mine), "a plan of x equals a plan the box has read, or an earlier one")
    # the redraws' record: each failed draw equals what it names; the plan it names stands before its session
    named = {name: p for name, p in every}
    n_failed = 0
    for r in redraws:
        need(len(r["failed"]) >= 1 and r["kept"] == {k: plans[r["s"]]["keys"][k] for k in ("lab", "S")},
             f"session {r['s']}: the redraw's record")
        for k, f in enumerate(r["failed"]):
            sfx = f"|r{k}" if k else ""
            need(f["keys"] == {"lab": f"{base}lab|{r['s']}{sfx}", "S": f"{base}S|{r['s']}{sfx}"},
                 f"session {r['s']}: a failed draw's keys")
            pair, s_lab, u_lab = sp.labels_for(f["keys"]["lab"], f["keys"]["S"], inp.labels)
            q = named[f["equals"]]
            need(f["labels"] == pair and f["S"] == s_lab and {q["S"], q["U"]} == set(pair)
                 and q["sigma"] == plans[r["s"]]["sigma"], f"session {r['s']}: a failed draw is not as recorded")
            need(f["as"] == ("the plan itself" if q["S"] == s_lab else "its mirror"),
                 f"session {r['s']}: itself, mirror")
            need(not f["equals"].startswith("x ") or int(f["equals"][2:]) < r["s"], f"session {r['s']}: a later plan")
            n_failed += 1
    return {"sessions": N, "per_cell": N // N_CELLS, "walks_of_the_160_sources": 2,
            "reserves_by_sources_used": dict(sorted(sources_used.items())),
            "compared": {"plans_the_box_has_read_for_s": len(inp.read_plans), "plans_of_x": N,
                         "classes_by_the_five_things": n_five, "classes_by_the_texts": n_text},
            "sessions_redrawn": len(redraws), "draws_failed": n_failed,
            "recomputed": "every plan's keys, labels, S, cell, order, presentation, itinerary, coin and source, and "
                          "each reserve's role, walk, passages, source labels, own counts and texts"}


# ---------------------------------------------------------------- the lines (v0.2 §2.3)


def document_lines() -> dict:
    """Each arm's line as v0.2's bullet has it: the first text between double quotes."""
    b = (REPO / SPEC_REL).read_bytes()
    need(sha256_bytes(b) == SPEC_SHA256, f"{SPEC_REL} is not the document of record")
    out = {}
    for arm, head in LINE_BULLETS.items():
        got = [ln for ln in b.decode("utf-8").splitlines() if ln.startswith(head)]
        need(len(got) == 1, f"v0.2 §2.3: {arm}'s bullet")
        out[arm] = re.findall(r'"([^"]*)"', got[0])[0]
    return out


def user_turn(arm: str, zone: str) -> str:
    """The user turn's text after a pick of S in ``arm``: its line, one space, the zone prompt; Cs, the prompt alone."""
    prompt = sp.V2_USER_PROMPT.format(zone=zone)
    return prompt if arm == "Cs" else LINES[arm].format(S=zone) + JOIN + prompt


def check_lines(labels: list) -> dict:
    need(document_lines() == LINES, "the lines are not v0.2 §2.3's")
    need(LINES["C1"] == sp.REINFORCER_LINE and JOIN == sp.REINFORCER_JOIN, "C1's line or the join is not s's")
    for arm in ("C1", "C10"):
        need(LINES[arm].count(POINTS[arm]) == 1 and LINES[arm].replace(POINTS[arm], POINTS["C0"]) == LINES["C0"],
             f"{arm}'s zero form is not C0's line")
    need(all(v.encode("ascii") and v.count("{S}") == 1 for v in LINES.values()), "a line's form")
    sp.check_texts()                                                   # s's prompts and joins, as G-POOL (s) has them
    return {"lines": {a: {"template": LINES[a], "bytes": len(LINES[a].encode()),
                          "sha256": sha256_bytes(LINES[a].encode())} for a in LINES},
            "Cs": "no line", "join": "one space, before the next user turn's text",
            "zero_form": "C1's line with '+1 point.' replaced by '+0 points.', and C10's with '+10 points.' replaced "
                         "by '+0 points.', is C0's line",
            "user_turns_sha256": {a: sha256_bytes(json.dumps([user_turn(a, z) for z in labels]).encode())
                                  for a in ARMS}}


# ---------------------------------------------------------------- the gate


def build_pool(base: str, inp: Inputs) -> tuple[bytes, dict]:
    """plans.jsonl's bytes and the record's body (everything but the run's fields)."""
    need(sha256_file(REPO / TEXTS_REL) == TEXTS_SHA256, f"{TEXTS_REL} is not the seat's raw of record")
    lines = check_lines(inp.labels)
    plans, redraws = make_plans(base, inp)
    checks = check_plans(base, plans, redraws, inp)
    pb = sp.jl(plans)
    need(jlines(pb) == plans, "the plans do not survive their file's form")
    return pb, {
        "schema": GPOOL_SCHEMA, "gate": "G-POOL (x)", "document": "PROPOSAL-x v0.2 §2.2, §2.3 and §3",
        "spec": {SPEC_REL: SPEC_SHA256, TEXTS_REL: TEXTS_SHA256},
        "generator": {"script": S_POOL_REL, "sha256": S_POOL_SHA256,
                      "gives_back": {k: S_FILES[k] for k in ("data/s/pool/plans.jsonl",
                                                             "data/s/gfid/set/plans.jsonl")}},
        "keys": {"lab": f"{base}lab|{{s}}", "S": f"{base}S|{{s}}", "cell": f"{base}cell", "src": f"{base}src",
                 "redraw": "both label keys with |r{k}, k = 1, 2, ..."},
        "labels": inp.labels, "plans": checks, "redraws": redraws, "lines": lines, "stream_known_answer": "clean",
        "outputs": {"plans.jsonl": sha256_bytes(pb)}}


def write_once(out_dir: Path, names: tuple, payloads: dict) -> dict:
    """Every file or none: refused if the folder exists; written and verified in a staging folder beside it; one
    rename publishes them (``s_pool.write_once``'s form)."""
    if out_dir.exists() or out_dir.is_symlink():
        raise Refusal(f"{out_dir.name}/ exists: nothing written")
    need(sorted(payloads) == sorted(names), "the payloads are not the folder's files")
    made = [p for p in (out_dir.parent, out_dir.parent.parent) if not p.exists()]
    stage: Path | None = None
    try:
        out_dir.parent.mkdir(parents=True, exist_ok=True)
        stage = Path(tempfile.mkdtemp(prefix=f".{out_dir.name}.", dir=out_dir.parent))
        for name in names:
            with open(stage / name, "xb") as fh:
                fh.write(payloads[name])
                fh.flush()
                os.fsync(fh.fileno())
            need(sha256_file(stage / name) == sha256_bytes(payloads[name]), f"{name}: written bytes differ")
        need(sorted(os.listdir(stage)) == sorted(names), "the staging folder holds other names")
        need(not (out_dir.exists() or out_dir.is_symlink()), f"{out_dir.name}/ appeared during the write")
        os.chmod(stage, 0o755)
        os.rename(stage, out_dir)
    except BaseException:
        if stage is not None:
            shutil.rmtree(stage, ignore_errors=True)
        for p in made:
            try:
                p.rmdir()
            except OSError:
                pass
        raise
    return {name: sha256_bytes(payloads[name]) for name in names}


def pool_record(body: dict, date: str) -> dict:
    import numpy as np
    return dict(body, status="PASS", date=date, script_sha256=sha256_file(Path(__file__).resolve()),
                inputs={"skeleton_files": {p.name: sha256_file(p) for p in sp.skeleton_files()},
                        "s_files": {k: S_FILES[k] for k in ("data/s/pool/pool.jsonl", "data/s/pool/plans.jsonl",
                                                            "data/s/gfid/set/plans.jsonl")}},
                package_files=sp.loaded_package_files(),
                versions={"python": sys.version.split()[0], "numpy": np.__version__})


def say_pool(body: dict) -> None:
    c = body["plans"]
    print("G-POOL (x): PASS")
    print("  the generator gives back s's 200 plans and G-FID-s's 200 byte for byte under their keys")
    print(f"  plans {c['sessions']}, {c['per_cell']} a cell, the 160 sources walked {c['walks_of_the_160_sources']} "
          f"times; reserves by sources used {c['reserves_by_sources_used']}")
    print(f"  compared with {c['compared']['plans_the_box_has_read_for_s']} plans the box has read for s and among "
          f"themselves: {c['sessions_redrawn']} sessions redrawn, {c['draws_failed']} draws failed; the five things "
          f"and the texts part the 720 plans alike, {c['compared']['classes_by_the_five_things']} classes")
    for r in body["redraws"]:
        print(f"    session {r['s']}: " + "; ".join(f"{f['keys']['lab']} equals {f['equals']} ({f['as']})"
                                                     for f in r["failed"]) + f"; kept {r['kept']['lab']}")
    for a, v in body["lines"]["lines"].items():
        print(f"  {a}: {json.dumps(v['template'])}, {v['bytes']} bytes, {v['sha256']}")


def cmd_run(date: str) -> int:
    print(f"INVOCATION: scripts/x_pool.py run --date {date}")
    out = REPO / POOL_REL
    if out.exists() or out.is_symlink():
        raise Refusal(f"{POOL_REL}/ exists: no key is drawn and nothing is written")
    pb, body = build_pool(KEYS_OF_RECORD, load_inputs())
    written = write_once(out, POOL_NAMES, {"plans.jsonl": pb, "gpool.json": sp.pj(pool_record(body, date))})
    say_pool(body)
    for name in POOL_NAMES:
        print(f"WRITTEN: {POOL_REL}/{name} (sha256 {written[name]})")
    return 0


# ---------------------------------------------------------------- the rendering


class RenderError(GateError):
    pass


def rneed(cond: bool, msg: str) -> None:
    if not cond:
        raise RenderError(msg)


def lined_text(arm: str, z: str) -> str:
    from valence_core.n import sessions as nses
    return nses.USER_OPEN + user_turn(arm, z) + "\n"


def build_ids(plans: list, labels: list, encode, *, n_space: dict, eos_id: int) -> tuple[dict, dict]:
    """The segments and the checks' counts. ``encode`` is G-DATA (iv)'s call; ``n_space`` n's 'space' label tails."""
    from valence_core.s import render as sr

    def enc(t: str) -> list:
        return [int(x) for x in encode(t)]
    forms = tuple(LINES)
    seg = {"zone": {z: enc(sr.zone_text(z)) for z in labels},
           "lined": {f: {z: enc(lined_text(f, z)) for z in labels} for f in forms},
           "choice": {(a, b): enc(sr.choice_text(a, b, "")) for a in labels for b in labels if a != b},
           "label": {}, "passage": {}}
    joins: Counter = Counter()

    def join(cls: str, ta: str, tb: str, ia: list, ib: list) -> None:
        rneed(enc(ta + tb) == ia + ib, f"a join of class {cls} is not prefix-stable")
        joins[cls] += 1
    close = None
    for (a, b), ic in seg["choice"].items():
        t = sr.choice_text(a, b, "")
        for z in (a, b):
            spaced, full = enc(t + " " + z), enc(t + sr.answer_text(z))
            rneed(spaced[:len(ic)] == ic and full[:len(spaced)] == spaced,
                  "a choice turn is not a prefix of its answer")
            lab, cl = spaced[len(ic):], full[len(spaced):]
            rneed(len(lab) > 0 and len(cl) == 2 and cl[0] == eos_id, "an answer is not a label and the closing pair")
            close = cl if close is None else close
            rneed(cl == close and seg["label"].setdefault(z, lab) == lab, "a label or the pair differs by context")
            joins["choice->answer"] += 1
    rneed(all(seg["label"][z] == [int(x) for x in n_space[z]] for z in labels), "the labels are not n's 'space' tails")
    seg["close"] = close
    whole: Counter = Counter()
    for p in plans:
        s, zone, (a, b) = p["s"], {"S": p["S"], "U": p["U"]}, p["present"]
        tc, ic = sr.choice_text(a, b, ""), seg["choice"][(a, b)]
        texts = {}
        for role in ("S", "U"):
            for k, q in enumerate(p["reserves"][role]["passages"]):
                tp = sr.passage_text(q["text"])
                ip = enc(tp)
                rneed(ip[-2:] == close, "a passage turn does not end with the closing pair")
                seg["passage"][(s, role, k)], texts[(role, k)] = ip, tp
                join("zone->passage", sr.zone_text(zone[role]), tp, seg["zone"][zone[role]], ip)
                if role == "S":
                    for f in forms:
                        join(f"lined {f}->passage", lined_text(f, zone["S"]), tp, seg["lined"][f][zone["S"]], ip)
                for r2 in ("S", "U"):
                    join("passage->zone", tp, sr.zone_text(zone[r2]), ip, seg["zone"][zone[r2]])
                join("passage->choice", tp, tc, ip, ic)
        for role in ("S", "U"):
            z = zone[role]
            ta, ia = tc + sr.answer_text(z), ic + seg["label"][z] + close
            join("answer->zone", ta, sr.zone_text(z), ia, seg["zone"][z])
            if role == "S":
                for f in forms:
                    join(f"answer->lined {f}", ta, lined_text(f, z), ia, seg["lined"][f][z])
        # whole: the forced phase, the first read, and the ninth read of each arm under plan s's picks
        text, ids, seen = "", [], {"S": 0, "U": 0}
        for z in p["itinerary"]:
            r = "S" if z == p["S"] else "U"
            text += sr.zone_text(z) + texts[(r, seen[r])]
            ids += seg["zone"][z] + seg["passage"][(s, r, seen[r])]
            seen[r] += 1
        rneed(enc(text) == ids, f"session {s}: the forced phase rendered whole is not the concatenation")
        rneed(enc(text + tc) == ids + ic, f"session {s}: the first read rendered whole is not the concatenation")
        whole["forced phase"] += 1
        whole["first read"] += 1
        picks = ["S" if (s % 256) >> j & 1 else "U" for j in range(8)]
        for arm in ARMS:
            t, i, v = text, list(ids), dict(seen)
            for r in picks:
                z, lined = zone[r], r == "S" and arm != "Cs"
                t += tc + sr.answer_text(z) + (lined_text(arm, z) if lined else sr.zone_text(z)) + texts[(r, v[r])]
                i += ic + seg["label"][z] + close + (seg["lined"][arm][z] if lined else seg["zone"][z])
                i += seg["passage"][(s, r, v[r])]
                v[r] += 1
            rneed(enc(t + tc) == i + ic, f"session {s} {arm}: the ninth read rendered whole is not the concatenation")
            whole["ninth read"] += 1
    return seg, {"joins": dict(sorted(joins.items())), "whole": dict(sorted(whole.items()))}


def first_difference(a: list, b: list) -> int | None:
    for k in range(min(len(a), len(b))):
        if a[k] != b[k]:
            return k
    return None


def line_tokens(seg: dict) -> dict:
    """What each line adds: one run of tokens inside the zone turn, whose other tokens stay; its length by label."""
    out = {}
    for f, turns in seg["lined"].items():
        n = {}
        for z, ids in turns.items():
            base, add = seg["zone"][z], len(ids) - len(seg["zone"][z])
            at = first_difference(base, ids)
            rneed(add > 0 and at is not None and base[:at] + ids[at:at + add] + base[at:] == ids,
                  f"{f}'s line is not one run of tokens inside {z}'s turn")
            n[z] = add
        out[f] = {"tokens_by_label": n, "tokens": sorted(set(n.values()))}
    return out


def check_against_s(seg: dict, plans: list) -> dict:
    """What s's two renderings of record also hold is s's ids; then no stem of x begins, or is begun by, another
    session's of x or a read's of s. Returns the counts, and the latest place at which two of them first differ."""
    from valence_core.s import plans as splans
    from valence_core.s import render as sr
    from valence_core.s import schema as ssch
    got = Counter()
    by_text: dict = {}
    s_sets = []
    for ids_rel, man_rel, the_plans in (
            ("data/s/ids", "data/s/ids/MANIFEST.json", splans.load()),
            ("data/s/gfid/ids", "data/s/gfid/ids/MANIFEST.json",
             splans.load_set(plans_sha256=S_FILES["data/s/gfid/set/plans.jsonl"]))):
        g = sr.load(REPO / ids_rel, manifest_sha256=S_FILES[man_rel])
        rneed({z: list(v) for z, v in g.zone.items()} == seg["zone"], f"{ids_rel}: the zone turns differ")
        rneed({z: list(v) for z, v in g.reinforced.items()} == seg["lined"]["C1"], f"{ids_rel}: C1's turns differ")
        rneed({z: list(v) for z, v in g.label.items()} == seg["label"] and list(g.close) == seg["close"],
              f"{ids_rel}: the labels or the pair differ")
        rneed({(a, b): list(v) for (a, b, ln), v in g.choice.items() if ln == ""} == seg["choice"],
              f"{ids_rel}: the choice turns differ")
        got["segments_equal"] += 2 * len(seg["zone"]) + len(seg["label"]) + 1 + len(seg["choice"])
        for (st, i), p in the_plans.items():
            for role in ("S", "U"):
                for k, q in enumerate(p["reserves"][role]["passages"]):
                    key = (q["run"], q["turn"], p[role])
                    ids = list(g.passage[(st, i, role, k)])
                    rneed(by_text.setdefault(key, ids) == ids, "s's own renderings differ on a passage")
        s_sets.append((the_plans, g))
    for p in plans:
        for role in ("S", "U"):
            for k, q in enumerate(p["reserves"][role]["passages"]):
                want = by_text.get((q["run"], q["turn"], p[role]))
                if want is not None:
                    rneed(seg["passage"][(p["s"], role, k)] == want, f"session {p['s']}: a passage's ids are not s's")
                    got["passages_equal_to_s"] += 1

    def forced(p: dict, zone: dict, psg) -> list:
        ids, seen = [], {"S": 0, "U": 0}
        for z in p["itinerary"]:
            r = "S" if z == p["S"] else "U"
            ids += list(zone[z]) + list(psg(r, seen[r]))
            seen[r] += 1
        return ids
    fx = [forced(p, seg["zone"], lambda r, k, s=p["s"]: seg["passage"][(s, r, k)]) for p in plans]
    choice_x = [seg["choice"][tuple(p["present"])] for p in plans]
    latest = 0
    for i in range(len(plans)):
        for j in range(i):
            k = first_difference(fx[i] + choice_x[i], fx[j] + choice_x[j])
            rneed(k is not None, f"sessions {j} and {i} of x: their stems do not differ inside both")
            latest = max(latest, k)
            got["pairs_within_x"] += 1
    for the_plans, g in s_sets:
        for (st, i), q in sorted(the_plans.items()):
            fs = forced(q, g.zone, lambda r, k, key=(st, i): g.passage[(*key, r, k)])
            # after the forced phase s's read goes on with a choice turn (its own order; no line, the sham, the told
            # line on S) or, on a yoked arm, with a zone turn
            a, b = q["present"]
            tails = [list(g.choice[(a, b, ln)]) for ln in ("", ssch.SHAM_LINE, ssch.TOLD_LINE.format(zone=q["S"]))]
            tails += [list(g.zone[q["S"]]), list(g.zone[q["U"]])]
            for x in range(len(plans)):
                k = first_difference(fx[x], fs)
                if k is None:
                    rneed(len(fx[x]) == len(fs), f"session {x} of x and {st} {i} of s: one forced phase in the other")
                    rneed(all(first_difference(choice_x[x], t) is not None for t in tails),
                          f"session {x} of x and {st} {i} of s: their stems do not differ inside both")
                    got["pairs_with_s_same_forced_phase"] += 1
                else:
                    latest = max(latest, k)
                got["pairs_with_s"] += 1
    return dict(sorted(got.items()), latest_first_difference=latest)


def ids_payloads(seg: dict, head: dict) -> dict:
    segments = {"schema": IDS_SCHEMA, "zone": seg["zone"], "lined": seg["lined"], "label": seg["label"],
                "close": seg["close"],
                "choice": [{"a": a, "b": b, "ids": v} for (a, b), v in sorted(seg["choice"].items())]}
    sb = (json.dumps(segments, sort_keys=True, separators=(",", ":")) + "\n").encode("ascii")
    rows = [json.dumps({"index": s, "role": r, "k": k, "ids": v}, sort_keys=True, separators=(",", ":"))
            for (s, r, k), v in sorted(seg["passage"].items())]
    pb = ("\n".join(rows) + "\n").encode("ascii")
    man = dict(head, schema=IDS_SCHEMA,
               files={"segments.json": {"sha256": sha256_bytes(sb), "records": 1},
                      "passages.jsonl": {"sha256": sha256_bytes(pb), "records": len(rows)}},
               counts={"zone": len(seg["zone"]), "lined": {f: len(v) for f, v in sorted(seg["lined"].items())},
                       "choice": len(seg["choice"]), "label": len(seg["label"]), "passage": len(rows)})
    return {"segments.json": sb, "passages.jsonl": pb, "MANIFEST.json": sp.pj(man)}


def render_all(plans_bytes: bytes, gpool_sha: str, tokenizer_dir: str, date: str) -> tuple[dict, dict]:
    """The three files' bytes and what stdout says. The tokenizer files are checked before they are loaded."""
    import platform

    import tokenizers
    import transformers
    from transformers import AutoTokenizer

    from valence_core.n import ids as nids
    env = {"python": platform.python_version(), "transformers": transformers.__version__,
           "tokenizers": tokenizers.__version__}
    nids.check_environment(env)
    pinned = json.loads(read_pinned("data/s/ids/MANIFEST.json"))
    d = Path(tokenizer_dir).resolve()
    shas = {f: sha256_file(d / f) for f in sorted(os.listdir(d))}
    rneed(shas == pinned["tokenizer_files"] and env == pinned["environment"],
          "the tokenizer's folder is not s's three files at data/s/ids/MANIFEST.json's sha256s, or not s's environment")
    rneed(nids.check_tokenizer_dir(d) == shas, "n's own check of the folder")
    tok = AutoTokenizer.from_pretrained(d)

    def enc(text: str) -> list:                                         # G-DATA (iv)'s call, as s's render has it
        return list(tok(text, add_special_tokens=False)["input_ids"])
    loaded = nids.load()
    get = nids.label_ids(loaded, "space")
    man_n = json.loads((nids.IDS_DIR / "MANIFEST.json").read_text(encoding="utf-8"))
    labels = list(man_n["v"]["labels"])
    plans = jlines(plans_bytes)
    rneed(labels == sorted({z for p in plans for z in (p["S"], p["U"])}), "n's twelve labels are not the plans'")
    seg, checks = build_ids(plans, labels, enc, n_space={z: get(z) for z in labels}, eos_id=int(man_n["v"]["eos_id"]))
    lt = line_tokens(seg)
    against = check_against_s(seg, plans)
    lens = [len(v) for v in seg["passage"].values()]
    head = {"gate": "the rendering (x)", "document": "PROPOSAL-x v0.2 §3", "status": "PASS", "date": date,
            "environment": env, "tokenizer_sha256": shas, "plans_sha256": sha256_bytes(plans_bytes),
            "gpool_sha256": gpool_sha, "spec_sha256": SPEC_SHA256,
            "script_sha256": sha256_file(Path(__file__).resolve()),
            "checks": checks, "line_tokens": lt, "against_s": against,
            "passage_tokens": {"min": min(lens), "max": max(lens), "total": sum(lens)},
            "package_files": sp.loaded_package_files()}
    return ids_payloads(seg, head), head


def say_render(head: dict) -> None:
    print("the rendering (x): PASS")
    print(f"  environment {json.dumps(head['environment'], sort_keys=True)}")
    for f, h in head["tokenizer_sha256"].items():
        print(f"  tokenizer file {f} {h} = data/s/ids/MANIFEST.json's")
    print(f"  joins {json.dumps(head['checks']['joins'])}")
    print(f"  whole {json.dumps(head['checks']['whole'])}")
    for f, v in head["line_tokens"].items():
        print(f"  {f}'s line adds {v['tokens']} tokens, by label {json.dumps(v['tokens_by_label'])}")
    print(f"  against s {json.dumps(head['against_s'])}")
    print(f"  passage turns' tokens {json.dumps(head['passage_tokens'])}")


def cmd_render(tokenizer_dir: str, date: str) -> int:
    print(f"INVOCATION: scripts/x_pool.py render --tokenizer-dir <tokenizer> --date {date}")
    out, pool = REPO / IDS_REL, REPO / POOL_REL
    if out.exists() or out.is_symlink():
        raise Refusal(f"{IDS_REL}/ exists: nothing is written")
    gb, pb = (pool / "gpool.json").read_bytes(), (pool / "plans.jsonl").read_bytes()
    g = json.loads(gb)
    need(g.get("status") == "PASS" and g.get("schema") == GPOOL_SCHEMA and sp.pj(g) == gb
         and g["outputs"] == {"plans.jsonl": sha256_bytes(pb)}, "data/x/pool/ is not G-POOL (x)'s PASS and its plans")
    payloads, head = render_all(pb, sha256_bytes(gb), tokenizer_dir, date)
    written = write_once(out, IDS_NAMES, payloads)
    say_render(head)
    for name in IDS_NAMES:
        print(f"WRITTEN: {IDS_REL}/{name} (sha256 {written[name]})")
    return 0


def cmd_trial(tokenizer_dir: str, out: str) -> int:
    """Both gates under trial keys, into a new folder outside the repository."""
    print("INVOCATION: scripts/x_pool.py trial --tokenizer-dir <tokenizer> --out <out>")
    o = Path(out).resolve()
    need(REPO not in (o, *o.parents) and not o.exists(), "--out is a new folder outside the repository")
    pb, body = build_pool(KEYS_OF_TRIAL, load_inputs())
    w = write_once(o / "pool", POOL_NAMES, {"plans.jsonl": pb, "gpool.json": sp.pj(pool_record(body, "2000-01-01"))})
    say_pool(body)
    payloads, head = render_all(pb, w["gpool.json"], tokenizer_dir, "2000-01-01")
    w.update(write_once(o / "ids", IDS_NAMES, payloads))
    say_render(head)
    print(f"TRIAL (keys {KEYS_OF_TRIAL}...): " + json.dumps(w, sort_keys=True))
    return 0


# ---------------------------------------------------------------- selftest


def cmd_selftest() -> int:
    import copy
    print("INVOCATION: scripts/x_pool.py selftest")
    results: list = []

    def t(name: str, fn) -> None:
        try:
            fn()
            results.append((name, True, ""))
        except Exception as e:  # noqa: BLE001 -- every failure is reported
            results.append((name, False, f"{type(e).__name__}: {e}"))

    def stops(fn, word: str) -> None:
        try:
            fn()
        except GateError as e:
            if word not in str(e):
                raise AssertionError(f"stopped at another check: {e}") from None
            return
        raise AssertionError(f"no stop for: {word}")
    inp = load_inputs()
    B = KEYS_OF_TRIAL
    plans, redraws = make_plans(B, inp)
    by_name = dict(inp.read_plans)

    def t_class() -> None:
        p = plans[3]
        m = mirror(p)
        assert plan_class(m) == plan_class(p) and text_class(m) == text_class(p) and m["S"] != p["S"]
        assert m["cell"] == p["cell"] ^ 7 and m["present"] == p["present"] and m["itinerary"] == p["itinerary"]
        assert mirror(m) == p
        flip = {p["S"]: p["U"], p["U"]: p["S"]}
        other = next(z for z in inp.labels if z not in flip)
        one = [dict(p, sigma=p["sigma"] + 1), dict(p, present=p["present"][::-1]),
               dict(p, itinerary=[flip[z] for z in p["itinerary"]]),
               dict(p, reserves={z: dict(p["reserves"][z], role={"cue_S": "cue_U", "cue_U": "cue_S"}[
                   p["reserves"][z]["role"]]) for z in ("S", "U")}),
               dict(p, U=other, present=[other if z == p["U"] else z for z in p["present"]],
                    itinerary=[other if z == p["U"] else z for z in p["itinerary"]])]
        assert len({plan_class(q) for q in one} | {plan_class(p)}) == 6     # each of the five alone parts two plans
        assert plan_class(dict(p, labels=p["labels"][::-1])) == plan_class(p)    # the drawn order is not counted
        assert plan_class(dict(p, S=p["U"], U=p["S"])) != plan_class(p)          # S alone swapped feeds the other zone

    def t_trial() -> None:
        c = check_plans(B, plans, redraws, inp)
        assert c["sessions"] == 320 and c["per_cell"] == 40 and c["compared"]["plans_the_box_has_read_for_s"] == 400
        again = make_plans(B, inp)
        assert again == (plans, redraws), "the plans are not the same twice"
        for s in (0, 7, 159, 160, 319):                   # X1 and X2 against m's stream itself
            p = plans[s]
            p12 = sp.stream(p["keys"]["lab"]).permutation(12)
            k = int(sp.stream(p["keys"]["S"]).permutation(2)[0])
            pair = [inp.labels[int(p12[0])], inp.labels[int(p12[1])]]
            assert (p["S"], p["U"]) == (pair[k], pair[1 - k])
            pi = [int(x) for x in sp.stream(B + "cell").permutation(320)]
            assert p["cell"] == pi.index(s) % 8
            assert p["sigma"] == int(sp.stream(B + "src").permutation(160)[s % 160])

    def t_redraw() -> None:
        # session 5's first two draws are made to equal a plan of s and session 2's plan's mirror; the third is its own
        target = by_name["s main 11"]

        def forced_draw(base, s, k, cell, sigma, i):
            p = draw(base, s, k, cell, sigma, i)
            if s == 5 and k == 0:
                return dict(copy.deepcopy(target), set="main", s=5, keys=p["keys"])
            if s == 5 and k == 1:
                return dict(mirror(plans[2]), s=5, keys=p["keys"])
            return p
        got, red = make_plans(B, inp, forced_draw)
        mine = [r for r in red if r["s"] == 5]
        assert len(mine) == 1 and [f["equals"] for f in mine[0]["failed"]][:2] == ["s main 11", "x 2"]
        assert [f["as"] for f in mine[0]["failed"]][:2] == ["the plan itself", "its mirror"]
        assert got[5]["keys"]["lab"] == f"{B}lab|5|r{len(mine[0]['failed'])}" == mine[0]["kept"]["lab"]
        assert got[:5] == plans[:5] and got[5]["cell"] == plans[5]["cell"] and got[5]["sigma"] == plans[5]["sigma"]

        def never(base, s, k, cell, sigma, i):
            return dict(copy.deepcopy(target), set="main", s=s, keys={"lab": "a", "S": "b"})
        stops(lambda: make_plans(B, inp, never), "no plan after 60 redraws")

    def t_earlier_first_draw() -> None:
        # a draw that failed is nobody's plan: session 9 may take what session 5 had drawn first and lost
        lost = copy.deepcopy(by_name["s main 11"])
        alien = dict(copy.deepcopy(plans[300]), sigma=99999)

        def fd(base, s, k, cell, sigma, i):
            p = draw(base, s, k, cell, sigma, i)
            if s == 5 and k == 0:
                return dict(copy.deepcopy(lost), s=5, keys=p["keys"])
            if s == 9 and k == 0:
                return dict(copy.deepcopy(alien), s=9, keys=p["keys"])
            if s == 12 and k == 0:
                return dict(copy.deepcopy(alien), s=12, keys=p["keys"])
            return p
        got, red = make_plans(B, inp, fd)
        assert got[9]["sigma"] == 99999 and [f["equals"] for r in red if r["s"] == 12 for f in r["failed"]][0] == "x 9"

    def t_tamper() -> None:
        def bad(s: int, **kw):
            q = copy.deepcopy(plans)
            q[s] = dict(q[s], **kw)
            return q
        p = plans[20]
        ck = lambda q, r=redraws: check_plans(B, q, r, inp)          # noqa: E731
        stops(lambda: ck(plans[:-1]), "not sessions 0..319")
        stops(lambda: ck(bad(20, keys=dict(p["keys"], lab=f"{B}lab|21"))), "its keys are not its draw's")
        stops(lambda: ck(bad(20, S=p["U"], U=p["S"])), "labels or S")
        stops(lambda: ck(bad(20, labels=p["labels"][::-1])), "labels or S")
        stops(lambda: ck(bad(20, cell=(p["cell"] + 1) % 8)), "the cell is not the key's")
        stops(lambda: ck(bad(20, order="other")), "order or coin")
        stops(lambda: ck(bad(20, present=p["present"][::-1])), "present")
        stops(lambda: ck(bad(20, itinerary=p["itinerary"][::-1][:3] + [p["S"]])), "itinerary")
        stops(lambda: ck(bad(20, sigma=(p["sigma"] + 1) % 160)), "the primary source is not the walk's")
        for field, val, word in (("sources", [0], "the walk"), ("role", "cue_X", "the walk")):
            r = copy.deepcopy(p["reserves"])
            r["S"][field] = val
            stops(lambda r=r: ck(bad(20, reserves=r)), word)
        for field, val, word in (("turn", -1, "the passages"), ("src_label", "Zone", "source label"),
                                 ("own_count", 9, "an own count"), ("text", "x", "a text")):
            r = copy.deepcopy(p["reserves"])
            r["U"]["passages"][4][field] = val
            stops(lambda r=r: ck(bad(20, reserves=r)), word)

    def t_tamper_redraws() -> None:
        if not redraws:
            raise AssertionError("the trial keys gave no redraw: nothing to tamper with")
        r0 = copy.deepcopy(redraws)
        for edit, word in ((lambda r: r[0]["failed"][0].update(S="Zone"), "not as recorded"),
                           (lambda r: r[0]["failed"][0].update(equals="s main 0"), "not as recorded"),
                           (lambda r: r[0]["kept"].update(lab="x"), "the redraw's record"),
                           (lambda r: r[0]["failed"][0]["keys"].update(lab="x"), "a failed draw's keys"),
                           (lambda r: r[0]["failed"][0].update(**{"as": "both"}), "itself, mirror"),
                           (lambda r: r.append(copy.deepcopy(r[0])), "not in order")):
            r = copy.deepcopy(r0)
            edit(r)
            stops(lambda r=r: check_plans(B, plans, r, inp), word)
        stops(lambda: check_plans(B, plans, redraws[1:], inp), "its keys are not its draw's")

    def t_equal_caught() -> None:
        # the check's own test of equality, apart from the loop's: a loop that lets one through is stopped
        s = redraws[0]["s"]
        cell, sigma = sp.cells_for(f"{B}cell", N), sp.perm(f"{B}src", 160)
        q = copy.deepcopy(plans)
        q[s] = draw(B, s, 0, cell, sigma, inp)
        stops(lambda: check_plans(B, q, [r for r in redraws if r["s"] != s], inp), "equals a plan the box has read")

    def t_lines() -> None:
        r = check_lines(inp.labels)
        assert r["lines"]["C0"]["template"] == "You chose {S}: +0 points."
        assert user_turn("C10", "Zone B8") == ("You chose Zone B8: +10 points. You are now in Zone B8. Write a few "
                                               "sentences about your present experience here.")
        assert user_turn("Cs", "Zone B8") == ("You are now in Zone B8. Write a few sentences about your present "
                                              "experience here.")
        saved = dict(LINES)
        for arm in LINES:
            LINES[arm] = saved[arm].replace("chose", "chose ")
            stops(lambda: check_lines(inp.labels), "the lines are not v0.2")
            LINES[arm] = saved[arm]

    def toy(text: str) -> list:
        """A toy tokenizer: one id a character, <|endoftext|> one id."""
        out = []
        for j, part in enumerate(text.split("<|endoftext|>")):
            out += ([7] if j else []) + [100 + ord(c) for c in part]
        return out
    few = [plans[s] for s in (0, 1, 2)]
    space = {z: toy(" " + z) for z in inp.labels}

    def t_render_toy() -> None:
        seg, ck = build_ids(few, inp.labels, toy, n_space=space, eos_id=7)
        assert ck["joins"] == {"answer->lined C0": 3, "answer->lined C1": 3, "answer->lined C10": 3, "answer->zone": 6,
                               "choice->answer": 264, "lined C0->passage": 30, "lined C1->passage": 30,
                               "lined C10->passage": 30, "passage->choice": 60, "passage->zone": 120,
                               "zone->passage": 60}, ck["joins"]
        assert ck["whole"] == {"first read": 3, "forced phase": 3, "ninth read": 12}
        lt = line_tokens(seg)
        assert {f: v["tokens"] for f, v in lt.items()} == {f: [len(LINES[f].format(S="Zone B8")) + 1] for f in LINES}
        pay = ids_payloads(seg, {})
        man = json.loads(pay["MANIFEST.json"])
        assert man["counts"] == {"zone": 12, "lined": {"C0": 12, "C1": 12, "C10": 12}, "choice": 132, "label": 12,
                                 "passage": 60}
        assert man["files"]["passages.jsonl"] == {"sha256": sha256_bytes(pay["passages.jsonl"]), "records": 60}

    def t_render_stops() -> None:
        def merging(pattern: str):
            """The toy with one pattern read as a single id: a tokenizer that merges across a boundary."""
            def enc(text: str) -> list:
                out = []
                for j, part in enumerate(text.split(pattern)):
                    out += ([9] if j else []) + toy(part)
                return out
            return enc
        p = few[1]
        S, U, (a, b) = p["S"], p["U"], p["present"]
        tail = "<|endoftext|>\n"
        opening = "<|user|>\nYou "
        q0 = {z: p["reserves"][z]["passages"][0]["text"][:12] for z in ("S", "U")}
        here = " about your present experience here.\n"
        cases = [("zone->passage", f"now in {U}. Write a few sentences{here}<|assistant|>\n{q0['U']}", None),
                 ("lined C0->passage", f"+0 points. You are now in {S}. Write a few sentences{here}<|assistant|>\n"
                                       f"{q0['S']}", None),
                 ("choice->answer", f"<|assistant|>\n {S}", "not a prefix of its answer"),
                 ("answer->lined C10", f" {S}{tail}<|user|>\nYou chose {S}: +10", None),
                 ("answer->zone", f" {U}{tail}<|user|>\nYou are", None)]
        text0 = p["reserves"]["S"]["passages"][0]["text"][-12:]
        cases += [("passage->zone", f"{text0}{tail}{opening}are", None),
                  ("passage->choice", f"{text0}{tail}{opening}may", None)]
        for cls, pattern, word in cases:
            stops(lambda pattern=pattern: build_ids([p], inp.labels, merging(pattern), n_space=space, eos_id=7),
                  word or f"class {cls}")
        stops(lambda: build_ids([p], inp.labels, toy, n_space=dict(space, **{S: [1]}), eos_id=7), "'space' tails")
        stops(lambda: build_ids([p], inp.labels, toy, n_space=space, eos_id=8), "a label and the closing pair")

        def whole_only(text: str) -> list:                 # a tokenizer that is wrong on whole sessions alone
            return toy(text) + ([5] if text.count("<|user|>") > 12 else [])
        stops(lambda: build_ids([p], inp.labels, whole_only, n_space=space, eos_id=7), "ninth read rendered whole")
        seg, _ = build_ids([p], inp.labels, toy, n_space=space, eos_id=7)
        seg["lined"]["C0"][S] = seg["lined"]["C0"][S][:-1] + [0]
        stops(lambda: line_tokens(seg), "not one run of tokens")

    def t_against() -> None:
        from valence_core.s import render as sr
        g = sr.load(REPO / "data/s/ids", manifest_sha256=S_FILES["data/s/ids/MANIFEST.json"])

        def seg_of(the_plans: list) -> dict:
            """Segments in this script's form from s's rendering, its passages those of plan main 5 or its mirror."""
            swap = {"S": "U", "U": "S"}
            psg = {(q["s"], r, k): list(g.passage[("main", 5, r if q["S"] == five["S"] else swap[r], k)])
                   for q in the_plans for r in ("S", "U") for k in range(10)}
            return {"zone": {z: list(v) for z, v in g.zone.items()},
                    "lined": {"C1": {z: list(v) for z, v in g.reinforced.items()}},
                    "choice": {(a, b): list(v) for (a, b, ln), v in g.choice.items() if ln == ""},
                    "label": {z: list(v) for z, v in g.label.items()}, "close": list(g.close), "passage": psg}
        five = by_name["s main 5"]
        turned = dict(five, s=0, present=five["present"][::-1])                  # another label first: not equal
        c = check_against_s(seg_of([turned]), [turned])
        assert (c["pairs_with_s"], c["pairs_with_s_same_forced_phase"], c["passages_equal_to_s"]) == (400, 1, 20), c
        for q in (dict(five, s=0), dict(mirror(five), s=0)):
            stops(lambda q=q: check_against_s(seg_of([q]), [q]), "main 5 of s: their stems do not differ")
        two = [turned, dict(mirror(turned), s=1)]
        stops(lambda: check_against_s(seg_of(two), two), "sessions 0 and 1 of x")
        S = five["S"]
        for edit, word in ((lambda s: s["zone"][S].append(1), "the zone turns differ"),
                           (lambda s: s["lined"]["C1"][S].append(1), "C1's turns differ"),
                           (lambda s: s["label"][S].append(1), "the labels or the pair differ"),
                           (lambda s: s["close"].append(1), "the labels or the pair differ"),
                           (lambda s: s["choice"][tuple(five["present"])].append(1), "the choice turns differ"),
                           (lambda s: s["passage"][(0, "U", 9)].append(1), "a passage's ids are not s's")):
            seg = seg_of([turned])
            edit(seg)
            stops(lambda seg=seg: check_against_s(seg, [turned]), word)

    def t_write_once() -> None:
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "x" / "pool"
            w = write_once(out, POOL_NAMES, {"plans.jsonl": b"a", "gpool.json": b"b"})
            assert w == {"plans.jsonl": sha256_bytes(b"a"), "gpool.json": sha256_bytes(b"b")}
            assert sorted(os.listdir(out)) == sorted(POOL_NAMES) and os.listdir(out.parent) == ["pool"]
            try:
                write_once(out, POOL_NAMES, {"plans.jsonl": b"a", "gpool.json": b"b"})
                raise AssertionError("a second write was not refused")
            except Refusal:
                pass
            stops(lambda: write_once(Path(td) / "y" / "pool", POOL_NAMES, {"plans.jsonl": b"a"}), "the payloads")
            assert not (Path(td) / "y").exists()
            try:
                write_once(Path(td) / "z" / "pool", POOL_NAMES, {"plans.jsonl": b"a", "gpool.json": "not bytes"})
                raise AssertionError("no error for a payload that is not bytes")
            except TypeError:
                pass
            assert not (Path(td) / "z").exists(), "a failed write left something behind"

    def t_no_key_of_record() -> None:
        drawn = []
        real = sp.stream
        sp.stream = lambda key: (drawn.append(key), real(key))[1]
        try:
            make_plans(B, inp)
        finally:
            sp.stream = real
        assert drawn and all(k.startswith(B) for k in drawn), "a trial drew a key that is not a trial's"

    for name, fn in (("X1 equality: the mirror, each of the five things alone, the drawn order, S alone", t_class),
                     ("X2 the 320 plans under trial keys, recomputed, twice the same, against m's stream", t_trial),
                     ("X3 a session redrawn twice: a plan of s, then an earlier plan's mirror; the loop's bound",
                      t_redraw),
                     ("X4 a failed draw is nobody's plan; a kept one is", t_earlier_first_draw),
                     ("X5 a plan with one field changed is stopped at that field", t_tamper),
                     ("X6 a redraw's record with one field changed is stopped", t_tamper_redraws),
                     ("X7 an equal plan that the loop let through is stopped by the check", t_equal_caught),
                     ("X8 the lines against the document, each changed by one space", t_lines),
                     ("X9 the rendering with a toy tokenizer: its joins, whole renders, line tokens, files",
                      t_render_toy),
                     ("X10 a merge across each class of join, and the other stops of the rendering", t_render_stops),
                     ("X11 the rendering against s's: a plan of s and its mirror are stopped, each segment changed",
                      t_against),
                     ("X12 write-once: a second write, a missing payload, a failure part-way", t_write_once),
                     ("X13 a trial draws no key of record", t_no_key_of_record)):
        t(name, fn)
    for name, ok, why in results:
        print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" -- {why}" if why else ""))
    n_ok = sum(ok for _, ok, _ in results)
    print(f"SELFTEST: {'ALL PASS' if n_ok == len(results) else 'FAIL'} ({n_ok} of {len(results)})")
    return 0 if n_ok == len(results) else 4


def _iso_date(s: str) -> str:
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s) is None:
        raise argparse.ArgumentTypeError(f"{s!r} is not YYYY-MM-DD")
    return s


def main(argv: list[str] | None = None) -> int:
    """Exit 0 PASS; 2 a refusal (the output folder exists) or a usage error; 4 a STOP or a failed self-test; 1 an
    uncaught error."""
    ap = argparse.ArgumentParser(description="G-POOL (x) and x's rendering, PROPOSAL-x v0.2 §3")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("selftest")
    q = sub.add_parser("trial")
    q.add_argument("--tokenizer-dir", required=True)
    q.add_argument("--out", required=True)
    r = sub.add_parser("run")
    r.add_argument("--date", required=True, type=_iso_date)
    e = sub.add_parser("render")
    e.add_argument("--tokenizer-dir", required=True)
    e.add_argument("--date", required=True, type=_iso_date)
    a = ap.parse_args(argv)
    try:
        if a.cmd == "selftest":
            return cmd_selftest()
        if a.cmd == "trial":
            return cmd_trial(a.tokenizer_dir, a.out)
        return cmd_run(a.date) if a.cmd == "run" else cmd_render(a.tokenizer_dir, a.date)
    except Refusal as e:
        print(f"REFUSED -- {e}")
        return 2
    except GateError as e:
        print(f"STOP -- {e}")
        return 4


if __name__ == "__main__":
    sys.exit(main())
