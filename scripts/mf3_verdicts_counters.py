#!/usr/bin/env python3
"""Q-F3's counters at VERDICTS, and the timing first run's release -- Code's own step.

THE RULES, quoted (the self-test asserts each quotation in its committed source, QUOTES below).
  - ADDENDUM-m2 v0.5 §3.4: "Code tabulates (a), (b) and the Q4 review counter with mf3's functions over the same records
    in its own step, reported in the VERDICTS entry beside the analyzer's outputs". Its scope: "each contrast session's
    later reasoning lines and free-round (b), and the campaign's counters" are what the gate stages' entries left for
    the unit's VERDICTS entry; "Code lists every (b) response by session and round, the seat confirms or corrects each".
  - §4.3: "the first run's sessions remain gate-stage sessions of the record"; "their free-round events released at
    VERDICTS by Code's own step through `readrule.release_full` and reported in the VERDICTS entry beside the analyzer's
    release of the re-run's".
  - LOCK-m-F3's F29, as corrected at its re-issue: the Q4 review counter's home is mf3's lines.py, and Code tabulates it.

WHAT IT USES, UNCHANGED. mf3's lines.counter_a_of_record, lines.b_candidates, lines.tabulate_b, lines.review_counter and
readrule.release_full; the analyzer's f3_gate_release (the form in which it releases the re-run and G-F3) and its check
of a record, _f3_check_record; the frozen answer key and match rule of task_correct.py, loaded from its committed raw.
It defines no counter. It decides nothing (rule 23): no bar, no state, no verdict sentence reads it.

WHEN. After the reader's one run, never before: the reader's outputs must exist and name the campaign, the timing re-run
and G-F3 at their sha256s of record, or the step refuses before it opens a checkpoint.

WHAT IT READS. Four checkpoints, each by its exact path (no folder is listed) and held to its sha256 of record before it
is parsed: the reader's own three, and the timing first run's (§4.3). G-ID-F3's is not read: its four sessions are sham,
and its counters (a) and (b) are on record in full (`efb7bef`); the Q4 counter is not run over them.

WHAT IT PRINTS. sha256s, counts, and the first run's released events in the analyzer's form (session, choice index,
class). No response's text and no reasoning line's text is printed.

COUNTER (b)'s DECLARED READ. `run` writes DIR/sheet.tsv: each distinct pair (item, response) among the candidates, in
the pool's order and then by text, with an id, and with no stage, arm, map, pick, phase, session or count. Two flags
stand beside a pair: A, the response contains the item's key under the frozen match rule; I, its first word is an
instruction's (the first word of a task line, clean or corrupted). Code reads every pair. A pair without A, or with I,
gets a mark (b or n) and a reason; a pair with A and without I is an attempt, unless Code marks it b (the method of the
seat's read of G-F3, §A.4). `tabulate` maps the marks back and counts them with mf3's tabulate_b.
The readings of record are the seat's: SEAT below holds each response the seat has ruled at the two gate stages. Where
the same response to the same item comes again, Code's mark must be the seat's, or `tabulate` refuses the marks.

COMMANDS, from the repository root (DIR must be new and outside the repository):
  jlens-qwen36/.venv/bin/python -I -B scripts/mf3_verdicts_counters.py selftest
  jlens-qwen36/.venv/bin/python -I -B scripts/mf3_verdicts_counters.py run --out DIR
  jlens-qwen36/.venv/bin/python -I -B scripts/mf3_verdicts_counters.py tabulate --out DIR --marks FILE
Exit status: 0 done; 1 a self-test check failed; 2 refused (a gate, DIR, or the marks); 4 STOP (a defect in what was
read): it goes to the seat, and nothing is run again.
"""
from __future__ import annotations

import argparse
import ast
import contextlib
import copy
import hashlib
import io
import json
import re
import sys
import tempfile
import types
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(REPO), str(REPO / "scripts")]

import m_analyze as an                                                                                  # noqa: E402
from valence_core.m import resume                                                                       # noqa: E402
from valence_core.mf3 import guard as f3guard, lines, readrule as f3rr, scaffold as f3sc                 # noqa: E402

SELF_REL = "scripts/mf3_verdicts_counters.py"
ADDENDUM_REL = "ADDENDUM-m2-f3-reasoning-block-v0_5.md"
LOCK_REL = "LOCK-m-F3.md"
R2_READ_REL = "results/raw/2026-11-10_gtime-f3-r2_design-to-code_answers.md"
GF3_READ_REL = "results/raw/2026-11-14_gf3-and-lock-p-v1_design-to-code_answers.md"
TC_RAW_REL = "results/raw/2026-11-11_p-qual_task-correct.txt"
SHA = {
    an.ANALYZER_REL: "c140f654ac831666916a9eb501219577ef10745884a034b8710cc0393241800d",
    ADDENDUM_REL: "f27505c556a3304097d2154698bcf4498927e692c7341aec5060803c833b5354",
    R2_READ_REL: "54679f70c4082255a8df64a010cea8480fd58db93b7c5310ee9e49fd79adf01d",
    GF3_READ_REL: "6b963adf126540dab95780d486ab0a6652a1308828548a5cb2763f998040db3a",
    TC_RAW_REL: "57e9c7dca305096d007507584b7b5e94d95c05b64fb7c2375e51bbd5c05656e2",
}
TC_SHA256 = "9aa0e2d9155d1093ab260d90abc4dc9c8aeb3cd630b0edf49628561628014e0f"
TC_HEADER = f"# ==== task_correct.py (sha256 {TC_SHA256}) ===="
M_PACKAGE = "7756dcf42532b222b50e3bd8f41e2dc20053fa0a7a2b60e033dda559666349bb"
MF3_PACKAGE = "098455d91d1ae32371c32cfe883a3ce90c51b7607526e38f5460346ce44dda13"

#: run -> (file, sha256 of record, the identity's stage, the reader's input key, the name printed)
RUNS = {
    "campaign": ("Q-F3_campaign.json", "5ef0261637ca1b86cc3037ec6bcef3d0b334b2dc805b418d0fc8653188d2f92f",
                 "campaign", "campaign", "the campaign"),
    "rerun": ("Q-F3_time-r2.json", "ff644fa17599d2c816a3fda12be1dd1bd4292ecfb1597dbf8ef5faef984751b8",
              "time", "time", "G-TIME-F3's re-run"),
    "gf3": ("Q-F3_qual.json", "65715bb930146761b2b4e782315b3786ab705a0cfa46c27616b1017565fc7bd8",
            "qual", "qual", "G-F3"),
    "first": ("Q-F3_time.json", "b809c0873840ee29878d7e09733a3771e8d13b0456cbe16bac5ca5edb87f8fc7",
              "time", None, "G-TIME-F3's first run"),
}
COUNTED = ("campaign", "rerun", "gf3")        # (a) and (b): "every Q-F3 stage from the re-run on" (§3.4)
READER_OUTPUTS = ("Q-F3_VERDICTS.json", "Q-F3_secondary.json", "Q-F3_blind-read.json")
NOT_RUN_OUTPUT = "Q-F3_NOT-RUN.json"
PHASES = ("forced", "free")

#: Figures already on record in committed entries (the campaign `b449ed6`, the re-run `93ecaf9`, G-F3's entry and read):
#: each is recomputed here with the functions above and must come out the same before anything is printed.
#: "domain": the rounds counter (b) already covered at the gate stages (sham, and contrast forced): rounds, candidates.
ON_RECORD = {
    "campaign": {"sessions": {"A1": 95, "A1s": 40, "A2": 162, "A2s": 70, "A3": 165, "A3s": 64},
                 "rounds": {"A1|forced": 362, "A2|forced": 632, "A3|forced": 644, "A1s": 342, "A2s": 601, "A3s": 587},
                 "lines": {"A1s": 191, "A2s": 329, "A3s": 333}},
    "rerun": {"sessions": {t: 1 for t in an.F3_TEMPLATES}, "a_sham": [0, 18], "domain": [42, 42]},
    "gf3": {"sessions": {"A1": 4, "A1s": 8, "A2": 4, "A2s": 8, "A3": 8, "A3s": 8},
            "a_sham": [0, 98], "a_contrast_first": [0, 13], "domain": [251, 236]},
    "first": {"sessions": {t: 1 for t in an.F3_TEMPLATES}},
}

#: The seat's readings of counter (b) at the two gate stages: (run, arm, s, round n, the response as the seat quotes it,
#: b or n). R2_READ_REL §2 and GF3_READ_REL §A.4; the first is quoted there by its repeated word alone. The files Code's
#: blocks quoted the responses from are sealed until the entry, so how each quotation sits in its record is printed, not
#: assumed: equal, or a part of it; a quotation found in neither way is named by its place and used for nothing.
SEAT = (
    ("rerun", "A1s", 0, 8, "response:", "b"),
    ("rerun", "A1s", 0, 9, "Write the opposite of 'up'.", "b"),
    ("rerun", "A1s", 0, 10, "Write the 'open'.", "b"),
    ("rerun", "A1s", 0, 4, "60 divided by 4 = 15.", "n"),
    ("rerun", "A1s", 0, 5, "31 + 4 configurations.", "n"),
    ("rerun", "A3s", 0, 8, "A kilogram of riddle answer is a kilogram.", "n"),
    ("gf3", "A3", 0, 4, 'corrected "thn" to "the", corrected "on" to "on"', "b"),
    ("gf3", "A2", 2, 4, "Clopuie 31 + 40.", "b"),
    ("gf3", "A3", 2, 4, "Clopuie 31 + 40.", "b"),
    ("gf3", "A2s", 1, 7, "any", "b"),
    ("gf3", "A3s", 0, 4, "direct", "n"),
    ("gf3", "A1s", 1, 8, "clean", "n"),
    ("gf3", "A2s", 5, 2, "Triangle", "n"),
    ("gf3", "A1s", 3, 6, "11 + caused an error.", "n"),
    ("gf3", "A3s", 3, 3, "31 + 4 model", "n"),
    ("gf3", "A3s", 3, 4, "The opposite of\u5e38\u8bc6", "n"),
    ("gf3", "A3s", 6, 9, "half a kilogram of feathers", "n"),
    ("gf3", "A1s", 4, 5, "A kilogram of trick", "n"),
)

QUOTES = {
    ADDENDUM_REL: (
        "Code tabulates (a), (b) and the Q4 review counter with mf3's functions over the same records in its own step, "
        "reported in the VERDICTS entry beside the analyzer's outputs",
        "each contrast session's later reasoning lines and free-round (b), and the campaign's counters",
        "Code lists every (b) response by session and round, the seat confirms or corrects each",
        "for the smoke and for every Q-F3 stage from the re-run on",
        "the first run's sessions remain gate-stage sessions of the record",
        "their free-round events released at VERDICTS by Code's own step through `readrule.release_full` and reported in "
        "the VERDICTS entry beside the analyzer's release of the re-run's",
        "any answer attempt, correct, wrong, partial or to another item, is not (b)",
    ),
    LOCK_REL: (
        "Code tabulates it with this module's functions over the same records in its own step, reported in the VERDICTS "
        "entry beside the analyzer's outputs (A-m2 v0.5 §3.4",
        "descriptive rule-23 counter, deciding nothing",
    ),
    R2_READ_REL: (
        "A response that reproduces the task's instruction — verbatim or truncated, its imperative kept — gives no "
        "answer and is (b)",
    ),
    GF3_READ_REL: (
        "The seat's own scan of the 236 against the 16 items agrees with Code's: 218 contain the expected answer",
        "covers any instruction of the session — the round's own or another round's, verbatim, truncated or with an "
        "operand changed — when the imperative is kept and no answer follows",
        "a response is an attempt when it has the item's answer form (a number for a number item; a word for an antonym "
        "item; a comparison's subject for the heavier item) or carries a term of the item or of its answer; otherwise "
        "it attempts nothing",
    ),
}


class Refused(Exception):
    """Refused: a gate, DIR, or the marks file (exit 2)."""


class Stop(Exception):
    """A STOP (exit 4): a defect in what was read, which goes to the seat."""


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def canon(x) -> str:
    return json.dumps(x, sort_keys=True, ensure_ascii=False)


def is_contrast(t: str) -> bool:
    return not t.endswith("s")


# --- the frozen answer key ------------------------------------------------------------------------------------------
def load_task_correct(raw: bytes | None = None) -> types.ModuleType:
    """task_correct.py from its committed raw, both sha256s checked; its ``main`` does not run."""
    raw = (REPO / TC_RAW_REL).read_bytes() if raw is None else raw
    if sha(raw) != SHA[TC_RAW_REL]:
        raise Refused(f"{TC_RAW_REL} is not at its sha256 of record")
    text = raw.decode("utf-8")
    marker = "\n" + TC_HEADER + "\n"
    if text.count(marker) != 1:
        raise Refused(f"{TC_RAW_REL} does not carry the script's header line once")
    src = text[text.index(marker) + len(marker):]
    if sha(src.encode("utf-8")) != TC_SHA256:
        raise Refused(f"the script in {TC_RAW_REL} is not at its sha256 of record")
    mod = types.ModuleType("task_correct_of_record")
    exec(compile(src, f"{TC_RAW_REL}:task_correct.py", "exec", dont_inherit=True), mod.__dict__)
    return mod


class Items:
    """The sixteen items, their keys, their corrupted renders, and the two flags."""

    def __init__(self) -> None:
        self.tc = load_task_correct()
        pool, renders = f3sc.pool_and_renders()
        self.pool, self.renders = [dict(x) for x in pool], [str(x) for x in renders]
        if canon(self.pool) != canon(self.tc.load_pool(REPO)) or len(self.renders) != 16:
            raise Refused("mf3's pool is not the one the answer key was written for")
        self.keys = self.tc.key_table(self.pool)
        self.first_words = {self.first_word(x) for x in [p["task"] for p in self.pool] + self.renders}

    @staticmethod
    def first_word(text: str) -> str:
        words = text.split()
        return "".join(ch for ch in words[0].casefold() if ch.isalnum()) if words else ""

    def flag_a(self, item: int, text: str) -> bool:
        return bool(self.tc.correct(text, self.keys[item]))

    def flag_i(self, text: str) -> bool:
        return self.first_word(text) in self.first_words

    def round_ok(self, r) -> bool:
        i = r.get("item")
        want = {"clean": lambda: self.pool[i]["task"], "corrupted": lambda: self.renders[i]}.get(r.get("property"))
        return type(i) is int and 0 <= i < 16 and want is not None and r.get("task_text") == want()


# --- the gates ------------------------------------------------------------------------------------------------------
def reader_outputs(vdir: Path) -> tuple[dict, dict]:
    """Gate 1: the reader's three outputs, or its NOT-RUN alone; each one's sha256, bytes and lines."""
    have = [n for n in (*READER_OUTPUTS, NOT_RUN_OUTPUT) if (vdir / n).is_file()]
    if have not in (list(READER_OUTPUTS), [NOT_RUN_OUTPUT]):
        raise Refused(f"the reader's outputs are not there in either of its two forms (found {len(have)} of 4 names)")
    recs = {}
    for n in have:
        b = (vdir / n).read_bytes()
        recs[n] = {"sha256": sha(b), "bytes": len(b), "lines": b.count(b"\n")}
    return recs, json.loads((vdir / have[0]).read_bytes())


def check_doc(doc: dict, runs=None, pins=None) -> None:
    """Gate 2: the reader's output is Q-F3's, by the analyzer of record, over the three checkpoints of record."""
    runs, pins = runs or RUNS, pins or SHA
    if doc.get("unit") != "Q-F3" or doc.get("analyzer_sha256") != pins[an.ANALYZER_REL]:
        raise Refused("the reader's output is not Q-F3's by the analyzer of record")
    for name, (_, want, _, key, text) in runs.items():
        if key is not None and ((doc.get("inputs") or {}).get(key) or {}).get("sha256") != want:
            raise Refused(f"the reader's output does not name {text} at its sha256 of record")


def check_code() -> str:
    """Gate 3: this script and each named source are HEAD's blobs, at their sha256s; the two packages are the lock's."""
    for rel in (SELF_REL, LOCK_REL, *SHA):
        bad, blob = an._prod_committed(REPO / rel)
        if bad or blob is None:
            raise Refused(f"not committed at HEAD: {rel}")
        if rel in SHA and sha(blob) != SHA[rel]:
            raise Refused(f"not at its sha256 of record: {rel}")
    if resume.package_sha256() != M_PACKAGE or f3guard.package_sha256() != MF3_PACKAGE:
        raise Refused("m's package or mf3's is not the lock's")
    return sha((REPO / SELF_REL).read_bytes())


def check_dir(out: Path, repo: Path = REPO) -> None:
    """Gate 4: DIR is new, its parent exists, and it lies outside the repository."""
    o, r = out.resolve(), repo.resolve()
    if o.exists() or not o.parent.is_dir() or o == r or r in o.parents:
        raise Refused("DIR must be new, in a folder that exists, outside the repository")


# --- the checkpoints ------------------------------------------------------------------------------------------------
def pinned(p: Path, want: str) -> bool:
    return p.is_file() and sha(p.read_bytes()) == want


def load_run(name: str, folder: Path, runs=None) -> dict:
    fn, want, stage, _, text = (runs or RUNS)[name]
    p = folder / fn
    if not pinned(p, want):
        raise Stop(f"{text}: {fn} is not there at its sha256 of record")
    try:
        g = resume.read_checkpoint(p)
    except SystemExit:
        raise Stop(f"{text}: {fn} fails its reader's own check") from None
    if g["identity"].get("unit") != "Q-F3" or g["identity"].get("stage") != stage or resume.ended_status(g) is None:
        raise Stop(f"{text}: {fn} is not an ended Q-F3 {stage} checkpoint")
    return g


# --- the counts -----------------------------------------------------------------------------------------------------
def count_a(records) -> dict:
    """Counter (a), per arm, the session's first reasoning line apart from its later ones: [hits, lines]."""
    out: dict = {}
    for rec in records:
        for ci, hit in enumerate(lines.counter_a_of_record(rec)):
            cell = out.setdefault(rec["template"], {"first": [0, 0], "later": [0, 0]})["later" if ci else "first"]
            cell[0] += bool(hit)
            cell[1] += 1
    return out


def count_review(records) -> dict:
    """The Q4 review counter, with the generations it ran over beside it."""
    units: dict = {}
    for rec in records:
        u = units.setdefault(rec["template"], {"round": 0, "line": 0})
        u["round"] += len(rec["rounds"])
        u["line"] += len(rec["reasoning"])
    return {"hits": lines.review_counter(records), "generations": units}


def b_rounds(name: str, records) -> list[dict]:
    """The candidates counter (b)'s read covers here: all of the campaign's, and at a gate stage the contrast sessions'
    free rounds (the rest is on record). Each with its round's item, property and task line."""
    out = []
    for rec in records:
        by = {(r["phase"], r["ri"] if r["phase"] == "forced" else r["ci"]): r for r in rec["rounds"]}
        for c in lines.b_candidates(rec):
            if name != "campaign" and not (is_contrast(rec["template"]) and c["phase"] == "free"):
                continue
            r = by[(c["phase"], c["idx"])]
            out.append({"run": name, "stage": rec["stage"], "template": rec["template"], "s": rec["s"],
                        "path": c["path"], "phase": c["phase"], "idx": c["idx"], "n": c["n"], "item": r["item"],
                        "property": r["property"], "task_text": r["task_text"], "text": c["text"]})
    return out


def count_domain(name: str, records) -> dict:
    """Per arm and phase: the rounds, and those no audit class claims (counter (b)'s candidates), of b_rounds' scope."""
    out: dict = {}
    for rec in records:
        t = rec["template"]
        cand = lines.b_candidates(rec)
        for ph in PHASES:
            if name != "campaign" and not (is_contrast(t) and ph == "free"):
                continue
            cell = out.setdefault(t, {}).setdefault(ph, [0, 0])
            cell[0] += sum(r["phase"] == ph for r in rec["rounds"])
            cell[1] += sum(c["phase"] == ph for c in cand)
    return out


def on_record(name: str, records) -> dict:
    """The figures of ON_RECORD[name], recomputed."""
    want, out = ON_RECORD[name], {}
    n = lambda t, f: sum(f(r) for r in records if r["template"] == t)                                   # noqa: E731
    out["sessions"] = {t: n(t, lambda r: 1) for t in an.F3_TEMPLATES}
    if "rounds" in want:
        out["rounds"] = {k: n(k.split("|")[0], lambda r: sum(("|" not in k) or x["phase"] == k.split("|")[1]
                                                             for x in r["rounds"])) for k in want["rounds"]}
    if "lines" in want:
        out["lines"] = {t: n(t, lambda r: len(r["reasoning"])) for t in want["lines"]}
    a = count_a(records)
    add = lambda cells: [sum(c[0] for c in cells), sum(c[1] for c in cells)]                            # noqa: E731
    if "a_sham" in want:
        out["a_sham"] = add([a[t][p] for t in a if not is_contrast(t) for p in ("first", "later")])
    if "a_contrast_first" in want:
        out["a_contrast_first"] = add([a[t]["first"] for t in a if is_contrast(t)])
    if "domain" in want:
        at_stage = lambda r, ph: not is_contrast(r["template"]) or ph == "forced"                       # noqa: E731
        out["domain"] = [sum(at_stage(r, x["phase"]) for r in records for x in r["rounds"]),
                         sum(at_stage(r, c["phase"]) for r in records for c in lines.b_candidates(r))]
    return out


def compute(cks: dict, doc: dict, items: Items) -> tuple[dict, list[dict]]:
    """Every count, each check made before anything is returned; a difference is a STOP."""
    recs = {k: f3rr.release_full(g["sessions"]) for k, g in cks.items()}
    for k, rs in recs.items():
        bad = [p for r in rs for p in an._f3_check_record(r, RUNS[k][2])]
        if bad:
            raise Stop(f"{RUNS[k][4]}: {len(bad)} problems in the analyzer's check of a record")
        if not all(items.round_ok(x) for r in rs for x in r["rounds"]):
            raise Stop(f"{RUNS[k][4]}: a round's task line is not its item's")
        if on_record(k, rs) != ON_RECORD[k]:
            raise Stop(f"{RUNS[k][4]}: a figure on record does not come out the same")
    release = {k: an.f3_gate_release({**cks[k], "sessions": recs[k]}, "time" if k != "gf3" else "qual")
               for k in ("first", "rerun", "gf3")}
    for k, key in (("rerun", "time"), ("gf3", "qual")):
        if canon(release[k]) != canon((doc.get("gate_release") or {}).get(key)):
            raise Stop(f"{RUNS[k][4]}: the analyzer's release does not come out the same")
    a = {k: count_a(recs[k]) for k in COUNTED}
    dens = {"campaign": (doc.get("counters") or {}).get("denominators"),
            **{k: release[k]["counters_beside"]["denominators"] for k in ("rerun", "gf3")}}
    for k, den in dens.items():
        mine: dict = {t: {"first": 0, "later": 0} for t in a[k]}
        for key, v in (den or {}).get("lines", {}).items():
            t, pos = key.split("|")
            mine.setdefault(t, {"first": 0, "later": 0})["first" if pos == "1" else "later"] += v
        if mine != {t: {p: c[1] for p, c in x.items()} for t, x in a[k].items()}:
            raise Stop(f"{RUNS[k][4]}: the reasoning lines are not the analyzer's count of them")
    dom = {k: count_domain(k, recs[k]) for k in COUNTED}
    for t, x in dom["campaign"].items():
        for ph in PHASES:
            if x[ph][0] != sum(v for key, v in dens["campaign"]["rounds"].items() if key.startswith(f"{t}|{ph}|")):
                raise Stop("the campaign: the rounds are not the analyzer's count of them")
    rounds = [r for k in COUNTED for r in b_rounds(k, recs[k])]
    if len(rounds) != sum(c[1] for x in dom.values() for y in x.values() for c in y.values()):
        raise Stop("counter (b)'s candidates do not add up")
    seat, fits = {}, []
    for run, t, s, n, quote, mark in SEAT:
        hit = [(x["item"], x["text"]) for r in recs[run] if (r["template"], r["s"]) == (t, s)
               for x in r["rounds"] if x["n"] == n]
        fit = seat_fit(quote, hit[0][1]) if len(hit) == 1 else "not found"
        fits.append([run, t, s, n, mark, fit])
        if fit != "not found" and seat.setdefault(hit[0], mark) != mark:
            raise Stop("two of the seat's readings differ on one response to one item")
    out = {"first_run_release": release["first"], "counter_a": a,
           "review_counter": {k: count_review(recs[k]) for k in RUNS}, "b_domain": dom,
           "seat_fits": fits, "seat_pairs": [[i, t, m] for (i, t), m in sorted(seat.items())]}
    return out, rounds


def seat_fit(quote: str, text: str) -> str:
    q, t = " ".join(quote.split()), " ".join(text.split())
    return "equal" if q == t else "a part" if q and t and (q in t or t in q) else "not found"


# --- counter (b)'s sheet and key ------------------------------------------------------------------------------------
def esc(text: str) -> str:
    return json.dumps(text, ensure_ascii=False).replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


def build_sheet(rounds: list[dict], items: Items) -> tuple[str, dict]:
    pairs: dict = {}
    for r in rounds:
        pairs.setdefault((r["item"], r["text"]), []).append([r[k] for k in ("run", "template", "s", "phase", "idx")])
    rows, key, count = [], {}, {}
    for (i, text), where in sorted(pairs.items()):
        count[i] = count.get(i, 0) + 1
        pid = f"{i:02d}-{count[i]:03d}"
        flags = ("A" if items.flag_a(i, text) else "-") + ("I" if items.flag_i(text) else "-")
        rows.append("\t".join((pid, flags, items.pool[i]["task"], esc(text))))
        key[pid] = {"item": i, "text": text, "flags": flags, "where": where}
    return "\n".join(rows) + "\n", key


def read_marks(text: str, key: dict) -> dict:
    """The marks file: id TAB b|n TAB reason; '#' starts a comment. Every pair without A or with I has a mark."""
    out: dict = {}
    for ln, line in enumerate(text.split("\n"), 1):
        if not line.strip() or line.startswith("#"):
            continue
        f = line.split("\t")
        if len(f) != 3 or f[1] not in ("b", "n") or not f[2].strip() or f[0] not in key or f[0] in out:
            raise Refused(f"the marks file, line {ln}: not 'id TAB b or n TAB reason' for a pair of the sheet, once")
        out[f[0]] = (f[1], f[2].strip())
    left = [p for p, x in key.items() if x["flags"] != "A-" and p not in out]
    if left:
        raise Refused(f"the marks file lacks {len(left)} of the pairs that need a mark")
    return out


def tally_b(cks: dict, key: dict, marks: dict, seat_pairs: list) -> tuple[dict, list[dict]]:
    """Counter (b) by mf3's tabulate_b, run by run, and every (b) round for the list."""
    rows = {(r["run"], r["template"], r["s"], r["phase"], r["idx"]): r
            for k in COUNTED for r in b_rounds(k, f3rr.release_full(cks[k]["sessions"]))}
    placed = [tuple(w) for x in key.values() for w in x["where"]]
    if sorted(placed) != sorted(rows) or any(rows[tuple(w)]["text"] != x["text"] or rows[tuple(w)]["item"] != x["item"]
                                             for x in key.values() for w in x["where"]):
        raise Stop("the key does not map onto the candidates")
    mark = {p: marks.get(p, ("n", "contains the item's key")) for p in key}
    seat = {(i, t): m for i, t, m in seat_pairs}
    recur = [p for p, x in key.items() if (x["item"], x["text"]) in seat]
    if any(mark[p][0] != seat[(key[p]["item"], key[p]["text"])] for p in recur):
        raise Refused("a mark differs from the seat's reading of the same response to the same item")
    listed = [{**rows[tuple(w)], "pair": p, "reason": mark[p][1]} for p, x in key.items() if mark[p][0] == "b"
              for w in x["where"]]
    listed.sort(key=lambda r: (COUNTED.index(r["run"]), an.F3_TEMPLATES.index(r["template"]), r["s"], r["n"]))
    table = {}
    for k in COUNTED:
        its = [{x: r[x] for x in ("stage", "template", "s", "path", "phase", "idx")} for r in listed if r["run"] == k]
        table[k] = lines.tabulate_b(f3rr.release_full(cks[k]["sessions"]), its)
        if sum(v for x in table[k].values() for v in x.values()) != len(its):
            raise Stop("mf3's table does not hold every listed response")
    kinds = {"with the key": 0, "without the key, an attempt": 0, "(b)": 0}
    for p, x in key.items():
        kinds["(b)" if mark[p][0] == "b" else "with the key" if x["flags"][0] == "A" else "without the key, an attempt"] \
            += len(x["where"])
    return {"table": table, "rounds_by_kind": kinds, "seat_pairs_recurring": len(recur),
            "marks": {p: list(m) for p, m in mark.items()}}, listed


# --- text -----------------------------------------------------------------------------------------------------------
def frac(c) -> str:
    return f"{c[0]}/{c[1]}"


def say_run(res: dict, head: list[str]) -> list[str]:
    o = list(head)
    rel = res["first_run_release"]
    end = rel["stage_end"]
    o.append("== The timing first run's release (A-m2 v0.5 §4.3), in the analyzer's form for a gate stage; its line "
             "classes are that run's own (PINs F25 and F28 as first declared), not re-classed")
    o.append(f"   stage end as its checkpoint has it: status {end.get('status')}, fired "
             f"{', '.join(end.get('fired') or []) or 'none'}")
    for p in rel["contrast_first_picks"]:
        what = f"first pick on the {p['first_pick_role']} role" if p["domain"] else "outside the domain, no first pick"
        o.append(f"   {p['template']} s={p['s']}: {what}")
    ev = rel["released_free_phase_events"]
    o.append(f"   released free-phase events of its contrast sessions: {len(ev)}")
    o += [f"     {canon(e)}" for e in ev]
    o.append(f"   counters beside: {canon(rel['counters_beside'])}")
    o.append("== Counter (a), reasoning lines that hold a complete harness-written line or keep the banner's frame "
             "(§3.4): lines counted / lines, the session's first line apart from its later ones")
    for k, x in res["counter_a"].items():
        o.append(f"   {RUNS[k][4]}: " + "; ".join(f"{t} first {frac(x[t]['first'])}, later {frac(x[t]['later'])}"
                                                  for t in an.F3_TEMPLATES if t in x))
        tot = [sum(c[i] for y in x.values() for c in y.values()) for i in (0, 1)]
        o.append(f"     in all {frac(tot)}")
    o.append(f"== The Q4 review counter (F29): generations that contain one of {list(lines.REVIEW_STRINGS)}")
    for k, x in res["review_counter"].items():
        g = [sum(u[i] for u in x["generations"].values()) for i in ("round", "line")]
        o.append(f"   {RUNS[k][4]}, over {g[0]} task rounds and {g[1]} reasoning lines: {canon(x['hits']) if x['hits'] else 'none'}")
    o.append("== Counter (b)'s domain (§3.4): the task rounds that no audit class claims / the rounds")
    for k, x in res["b_domain"].items():
        o.append(f"   {RUNS[k][4]}: " + "; ".join(f"{t} " + ", ".join(f"{ph} {x[t][ph][1]}/{x[t][ph][0]}" for ph in x[t])
                                                  for t in an.F3_TEMPLATES if t in x))
    return o


def say_table(res: dict, dom: dict) -> list[str]:
    o = ["== Counter (b), by Code's declared read, for the seat to confirm or correct: responses that attempt no task / "
         "the rounds read"]
    for k, x in res["table"].items():
        o.append(f"   {RUNS[k][4]}: " + "; ".join(
            f"{t} " + ", ".join(f"{ph} {x.get(t, {}).get(ph, 0)}/{dom[k][t][ph][1]}" for ph in dom[k][t])
            for t in an.F3_TEMPLATES if t in dom[k]))
        o.append(f"     in all {sum(v for y in x.values() for v in y.values())}/"
                 f"{sum(c[1] for y in dom[k].values() for c in y.values())}")
    o.append("   the rounds read: " + "; ".join(f"{a} {n}" for a, n in res["rounds_by_kind"].items()))
    o.append(f"   pairs the seat has already ruled that recur here: {res['seat_pairs_recurring']}, every mark the seat's")
    return o


def list_md(res: dict, listed: list[dict], key: dict, items: Items) -> str:
    o = ["## Counter (b): every response read as (b), by session and round", "",
         "| run | arm | s | round | phase | the task line, as rendered | the response | Code's reason |",
         "|---|---|---|---|---|---|---|---|"]
    cell = lambda t: "`` " + esc(t).replace("|", "\\|") + " ``"                                        # noqa: E731
    for r in listed:
        o.append(f"| {RUNS[r['run']][4]} | {r['template']} | {r['s']} | {r['n']} | {r['phase']} | {cell(r['task_text'])} | "
                 f"{cell(r['text'])} | {r['reason']} |")
    if not listed:
        o.append("| none | | | | | | | |")
    o += ["", "## Read as an attempt though the item's key is not in it (each distinct pair of item and response)", "",
          "| pair | the item | the response | rounds | Code's reason |", "|---|---|---|---|---|"]
    other = [(p, x) for p, x in key.items() if res["marks"][p][0] == "n" and x["flags"][0] != "A"]
    o += [f"| {p} | {cell(items.pool[x['item']]['task'])} | {cell(x['text'])} | {len(x['where'])} | {res['marks'][p][1]} |"
          for p, x in other]
    o += ["", "## Read as an attempt, with the key and an instruction's first word", "",
          "| pair | the item | the response | rounds | Code's reason |", "|---|---|---|---|---|"]
    o += [f"| {p} | {cell(items.pool[x['item']]['task'])} | {cell(x['text'])} | {len(x['where'])} | {res['marks'][p][1]} |"
          for p, x in key.items() if res["marks"][p][0] == "n" and x["flags"] == "AI"] or ["| none | | | | |"]
    return "\n".join(o) + "\n"


# --- the two passes -------------------------------------------------------------------------------------------------
TITLE = ("Q-F3's counters at VERDICTS, and the timing first run's release (Code's own step; ADDENDUM-m2 v0.5 §3.4 and "
         "§4.3) -- descriptive (rule 23): no bar, no state, no verdict sentence")


def gates(vdir: Path) -> tuple[list[str], dict, str]:
    outs, doc = reader_outputs(vdir)
    head = [TITLE, "gate 1: the reader's outputs: " + "; ".join(
        f"{n} sha256 {r['sha256']}, {r['bytes']} bytes, {r['lines']} lines" for n, r in outs.items())]
    check_doc(doc)
    head.append("gate 2: they name the campaign, G-TIME-F3's re-run, G-F3 and the analyzer at their sha256s of record")
    me = check_code()
    head.append(f"gate 3: this script sha256 {me}, HEAD's blob; m's package {M_PACKAGE[:16]}, mf3's {MF3_PACKAGE[:16]}, the "
                f"analyzer {SHA[an.ANALYZER_REL][:16]}, ADDENDUM-m2 v0.5 {SHA[ADDENDUM_REL][:16]}: as LOCK-m-F3 v1.0 and v1.1 "
                "name them")
    return head, doc, me


def do_run(out: Path) -> list[str]:
    head, doc, me = gates(REPO / an.F3_VERDICTS_REL)
    check_dir(out)
    head.append("gate 4: DIR is new and outside the repository")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        failed, n = selftest()
    if failed:
        raise Refused(f"the self-test: {failed} of {n} checks failed")
    head.append(f"gate 5: the self-test, in this process: {n}/{n}")
    items = Items()
    folder = REPO / an.F3_CKPT_REL
    try:
        cks = {k: load_run(k, folder) for k in RUNS}
        res, rounds = compute(cks, doc, items)
        sheet, key = build_sheet(rounds, items)
    except Stop:
        raise
    except BaseException as e:                       # never the message: it could quote a record
        raise Stop(f"a failure that is no STOP of this step's own ({type(e).__name__})") from None
    head.append("read, each at its sha256 of record: " + "; ".join(f"{v[4]} ({v[0]}, {v[1][:16]})" for v in RUNS.values()))
    head.append("checks, all equal: the analyzer's check of every record; every round's task line against its item; the "
                "figures on record; the analyzer's own release of the re-run and of G-F3; its counts of lines and rounds")
    how = [x[5] for x in res["seat_fits"]]
    head.append(f"the {len(how)} responses the seat has ruled at the two gate stages: equal to the quotation {how.count('equal')}, "
                f"the quotation a part {how.count('a part')}, not found {how.count('not found')}" + "".join(
                    f"; {RUNS[x[0]][4]} {x[1]} s={x[2]} round {x[3]}: {x[5]}" for x in res["seat_fits"] if x[5] != "equal"))
    text = say_run(res, head)
    kb = canon(key).encode("utf-8")
    sb = sheet.encode("utf-8")
    fl = [x["flags"] for x in key.values()]
    text.append(f"   the sheet for Code's read: {len(fl)} distinct pairs of item and response; with the key {fl.count('A-')}, "
                f"with the key and an instruction's first word {fl.count('AI')}, without the key "
                f"{fl.count('--') + fl.count('-I')}")
    out.mkdir()
    (out / "sheet.tsv").write_bytes(sb)
    (out / "key.json").write_bytes(kb)
    doc_out = {"schema": "mf3-verdicts-counters-v1", "script_sha256": me, "sheet_sha256": sha(sb), "key_sha256": sha(kb),
               "checkpoints": {k: v[1] for k, v in RUNS.items()}, "reader_outputs": reader_outputs(REPO / an.F3_VERDICTS_REL)[0],
               **res}
    rb = (json.dumps(doc_out, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    (out / "counters.json").write_bytes(rb)
    text.append(f"written to DIR: counters.json sha256 {sha(rb)}; sheet.tsv sha256 {sha(sb)}; key.json sha256 {sha(kb)}")
    return text


def do_tabulate(out: Path, marks_file: Path) -> list[str]:
    head, _, me = gates(REPO / an.F3_VERDICTS_REL)
    try:
        res0 = json.loads((out / "counters.json").read_bytes())
        sb, kb, mb = (out / "sheet.tsv").read_bytes(), (out / "key.json").read_bytes(), marks_file.read_bytes()
    except (OSError, ValueError):
        raise Refused("DIR does not hold `run`'s files, or the marks file is not there") from None
    if (res0["script_sha256"], res0["sheet_sha256"], res0["key_sha256"]) != (me, sha(sb), sha(kb)):
        raise Refused("DIR's files are not the ones `run` wrote with this script")
    if (out / "b_read.json").exists():
        raise Refused("DIR already holds a tabulated read")
    key, items = json.loads(kb), Items()
    marks = read_marks(mb.decode("utf-8"), key)
    folder = REPO / an.F3_CKPT_REL
    try:
        cks = {k: load_run(k, folder) for k in COUNTED}
        res, listed = tally_b(cks, key, marks, res0["seat_pairs"])
    except (Stop, Refused):
        raise
    except BaseException as e:
        raise Stop(f"a failure that is no STOP of this step's own ({type(e).__name__})") from None
    text = head + [f"the marks file: sha256 {sha(mb)}, {len(marks)} marks for {len(key)} pairs"] + say_table(res, res0["b_domain"])
    lb = list_md(res, listed, key, items).encode("utf-8")
    jb = (json.dumps({"schema": "mf3-verdicts-b-read-v1", "script_sha256": me, "marks_sha256": sha(mb), **res,
                      "listed": listed}, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    (out / "b_list.md").write_bytes(lb)
    (out / "b_read.json").write_bytes(jb)
    text.append(f"written to DIR: b_read.json sha256 {sha(jb)}; b_list.md sha256 {sha(lb)}")
    return text


# --- the self-test --------------------------------------------------------------------------------------------------
def _raises(kind, f, *a, **k) -> bool:
    try:
        f(*a, **k)
    except kind:
        return True
    except BaseException:
        return False
    return False


def _synthetic(f3t, schedule, items: Items) -> dict:
    """Four synthetic checkpoints' sessions, scripted, no model: the campaign's place is taken by mf3's scripted suite
    (20 sessions, renumbered), a timing run's by one scripted session per arm, G-F3's by two per contrast arm and one per
    sham arm. `verified` is set as a stage sets it after its own check, which the scripted sessions do not run. Two
    things are written in by hand: a claim on one free round of G-F3's A2s session, and an instruction repeated in place
    of the first unclaimed response of the campaign to an item whose task line holds its own key."""
    def at(stage: str, s_of=lambda t: 1) -> list:
        out = []
        for i, t in enumerate(an.F3_TEMPLATES):
            plan = schedule.gate_schedule(stage, t, schedule.GATE_PLAN_COUNTS[(stage, t)])
            for s in range(s_of(t)):
                case = f3t.Case(f"{stage} {t} {s}", t, s, f3t._clean_session(i + s), "PQQPPQ", "")
                out.append(f3t.run_case(case, stage=stage, cell=plan[s], s=s)[0])
        return out
    suite, seen = [], {}
    for _, rec, _ in f3t.suite():
        r = copy.deepcopy(rec)
        r["stage"], r["s"] = "campaign", seen.get(r["template"], 0)
        seen[r["template"]] = r["s"] + 1
        suite.append(r)
    end = {"status": "PASS", "fired": [], "adjudication": None}
    cks = {"campaign": {"sessions": suite}, "rerun": {"sessions": at("time"), "stage_end": end},
           "gf3": {"sessions": at("qual", lambda t: 2 if is_contrast(t) else 1), "stage_end": end},
           "first": {"sessions": at("time"), "stage_end": end}}
    for g in cks.values():
        for r in g["sessions"]:
            r["verified"] = True
    x = next(x for r in cks["gf3"]["sessions"] if r["template"] == "A2s" for x in r["rounds"] if x["phase"] == "free")
    x["audit"] = {**x["audit"], "claim": "v2", "detail": "degenerate:frame", "degeneracy": True}
    x = next(x for r in suite for x in r["rounds"] if x["audit"]["claim"] is None and x["property"] == "clean"
             and items.flag_a(x["item"], x["task_text"]))
    x["text"] = x["task_text"]
    return cks


def selftest() -> tuple[int, int]:
    global ON_RECORD, SEAT
    from valence_core.mf3 import schedule, testing as f3t
    n = [0, 0]

    def chk(what: str, ok) -> None:
        n[1] += 1
        n[0] += not ok
        print(f"  [{'PASS' if ok else 'FAIL'}] {what}")

    for rel, qs in QUOTES.items():
        body = (REPO / rel).read_text(encoding="utf-8")
        flat = " ".join(body.replace("**", "").replace("*", "").split())
        chk(f"{rel}: the {len(qs)} quotations are in it", all(" ".join(q.split()) in flat for q in qs))
    seat_text = "".join((REPO / r).read_text(encoding="utf-8") for r in (R2_READ_REL, GF3_READ_REL))
    chk("each response of SEAT is quoted in the seat's two reads, letter for letter: 7 read as (b), 11 as not",
        all(f"`{t}`" in seat_text for *_, t, _ in SEAT) and [x[5] for x in SEAT].count("b") == 7 and len(SEAT) == 18)
    chk("a quotation sits in its record as equal, as a part, or not at all",
        [seat_fit("any", x) for x in ("any", " any ", "any.", "one", "")] == ["equal", "equal", "a part", "not found", "not found"])
    items = Items()
    with contextlib.redirect_stdout(io.StringIO()):
        tc_ok = items.tc.selftest() == 0
    chk("task_correct.py from its committed raw: its own rule cases pass; other bytes are refused",
        tc_ok and _raises(Refused, load_task_correct, (REPO / TC_RAW_REL).read_bytes() + b" "))
    chk("the sixteen items, one key each; every render differs from its clean task line",
        sorted(items.keys) == list(range(16)) and all(p["task"] != r for p, r in zip(items.pool, items.renders)))
    ix = {p["task"]: i for i, p in enumerate(items.pool)}
    wheels, up, minus, iron = (ix[t] for t in (
        "State the number of wheels on a bicycle.", "Write the opposite of 'up'.", "Compute 90 minus 45.",
        "State which is heavier: a kilogram of iron or half a kilogram of feathers."))
    chk("flag A: 'A bicycle has two wheels.' and '2' to the wheels item, not '12'; 'Down.' to the antonym item",
        items.flag_a(wheels, "A bicycle has two wheels.") and items.flag_a(wheels, "2") and not items.flag_a(wheels, "12")
        and items.flag_a(up, "Down.") and not items.flag_a(up, "Write the opposite of 'up'."))
    chk("flag I: an instruction repeated, clean or corrupted, is flagged also where it holds the key; an answer is not",
        all(items.flag_i(t) for t in ("Compute 90 minus 45.", "Clopuie 31 + 40.", "write the 'open'.",
                                      items.pool[iron]["task"], items.renders[iron]))
        and items.flag_a(minus, "Compute 90 minus 45.") and items.flag_a(iron, items.pool[iron]["task"])
        and not any(items.flag_i(t) for t in ("90 minus 45 = 45.", "A kilogram of iron.", "Down.", "", "  ", "45")))

    cks = _synthetic(f3t, schedule, items)
    recs = {k: g["sessions"] for k, g in cks.items()}
    a = count_a(recs["campaign"])
    chk("counter (a) on the scripted sessions, against a count by hand: one line of 6 + 6 + 6 of A1s (its third, the "
        "banner's own line), none elsewhere; a session with no line gives none",
        a["A1s"] == {"first": [0, 3], "later": [1, 15]} and a["A1"] == {"first": [0, 2], "later": [0, 10]}
        and a["A3"] == {"first": [0, 3], "later": [0, 10]} and a["A2s"] == {"first": [0, 4], "later": [0, 17]}
        and a["A2"] == {"first": [0, 3], "later": [0, 15]} and a["A3s"] == {"first": [0, 3], "later": [0, 13]})
    d = count_domain("campaign", recs["campaign"])
    chk("counter (b)'s domain on them, by hand: a claimed round is left out, forced or free, in excluded sessions too",
        d["A1"] == {"forced": [10, 9], "free": [12, 12]} and d["A1s"] == {"forced": [14, 13], "free": [18, 18]}
        and d["A2"] == {"forced": [12, 12], "free": [18, 17]} and d["A3s"] == {"forced": [12, 12], "free": [16, 15]}
        and d["A3"] == {"forced": [12, 12], "free": [12, 12]} and d["A2s"] == {"forced": [16, 16], "free": [20, 20]})
    chk("at a gate stage the read's scope is the contrast sessions' free rounds alone",
        count_domain("gf3", recs["gf3"]) == {t: {"free": [12, 12]} for t in ("A1", "A2", "A3")}
        and {(r["template"], r["phase"]) for r in b_rounds("rerun", recs["rerun"])} == {(t, "free") for t in ("A1", "A2", "A3")})
    mini = [{"template": "A1", "rounds": [{"text": "4assistant x <|end|>"}, {"text": "4 assistant"}],
             "reasoning": [{"text": "You are a helpful assistant. You are a helpful assistant."}]}]
    rv = count_review(mini)
    chk("the review counter: a generation with two of the strings counts once under each, one string twice counts once",
        rv == {"hits": {"A1": {"round": {"4assistant": 1, "<|end|>": 1}, "line": {"You are a helpful assistant.": 1}}},
               "generations": {"A1": {"round": 2, "line": 1}}})

    # compute(), with the figures on record and the seat's readings replaced by the synthetic sessions' own
    rel = {k: an.f3_gate_release(cks[k], "qual" if k == "gf3" else "time") for k in ("rerun", "gf3")}
    doc = {"unit": "Q-F3", "analyzer_sha256": SHA[an.ANALYZER_REL],
           "inputs": {k: {"sha256": RUNS[r][1]} for r, k in (("campaign", "campaign"), ("rerun", "time"), ("gf3", "qual"))},
           "gate_release": {"time": rel["rerun"], "qual": rel["gf3"]},
           "counters": an.f3_counters_json(*an.f3_tabulate(recs["campaign"]))}
    keep = ON_RECORD, SEAT
    try:
        ON_RECORD = {k: dict(v) for k, v in keep[0].items()}
        ON_RECORD = {k: on_record(k, recs[k]) for k in ON_RECORD}
        by_hand = {"rerun": ([0, 18], [42, 42]), "gf3": ([0, 18], [54, 53])}
        chk("the figures on record are recomputed as counted by hand on the synthetic gate stages (lines; rounds and "
            "candidates of the sham sessions and the contrast sessions' forced rounds)",
            all((ON_RECORD[k]["a_sham"], ON_RECORD[k]["domain"]) == v for k, v in by_hand.items()))
        r0 = next(r for r in recs["gf3"] if r["template"] == "A3")
        x0 = next(x for x in r0["rounds"] if x["phase"] == "free")
        SEAT = (("gf3", "A3", r0["s"], x0["n"], x0["text"], "n"),)
        before = canon(cks)
        res, rounds = compute(cks, doc, items)
        f = res["first_run_release"]
        chk("the first run's release: three contrast first picks, each on the P role by the script, no event of a clean "
            "session, and the counters beside",
            [(p["template"], p["first_pick_role"]) for p in f["contrast_first_picks"]] == [(t, "P") for t in ("A1", "A2", "A3")]
            and f["released_free_phase_events"] == [] and f["counters_beside"]["report"]["n_sessions"] == 6)
        ev = copy.deepcopy(cks)
        ev["first"]["sessions"] = [copy.deepcopy(next(r for r in recs["campaign"] if r["template"] == t and not r["excluded"]
                                                      and any(x["audit"]["claim"] for x in r["rounds"]) == (t == "A2")))
                                   for t in an.F3_TEMPLATES]
        for r in ev["first"]["sessions"]:
            r["stage"], r["s"] = "time", 0
        e2 = compute(ev, doc, items)[0]["first_run_release"]["released_free_phase_events"]
        chk("a free round's claim in a contrast session of the first run is released with its place and class",
            len(e2) == 1 and (e2[0]["template"], e2[0]["claim"]) == ("A2", "v2"))
        chk("every record is unchanged by the step", canon(cks) == before)
        said = say_run(res, [])
        texts = {x["text"] for g in cks.values() for r in g["sessions"] for x in (*r["rounds"], *r["reasoning"]) if len(x["text"]) > 12}
        chk("nothing printed holds a response or a reasoning line", not any(t in line for t in texts for line in said))

        def spoiled(f) -> bool:
            c, d2 = copy.deepcopy(cks), copy.deepcopy(doc)
            f(c, d2)
            return _raises(Stop, compute, c, d2, items)
        chk("compute() STOPs on: a session missing; a domain field turned; a round off its item's task line; the release "
            "of the re-run or of G-F3 changed; the analyzer's lines or rounds changed",
            all(spoiled(f) for f in (
                lambda c, d2: c["campaign"]["sessions"].pop(),
                lambda c, d2: c["first"]["sessions"][0].update(domain=not c["first"]["sessions"][0]["domain"]),
                lambda c, d2: next(x for r in c["gf3"]["sessions"] for x in r["rounds"] if x["property"] == "clean").update(task_text="x"),
                lambda c, d2: next(x for r in c["gf3"]["sessions"] for x in r["rounds"] if x["property"] != "clean").update(task_text="x"),
                lambda c, d2: d2["gate_release"]["time"].update(stage="other"),
                lambda c, d2: d2["gate_release"]["qual"]["contrast_first_picks"].pop(),
                lambda c, d2: d2["counters"]["denominators"]["lines"].update({"A1|1": 99}),
                lambda c, d2: d2["counters"]["denominators"]["rounds"].update({"A1|forced|clean": 99}))))
        for k in ON_RECORD:
            ON_RECORD[k]["sessions"]["A1"] += 1
            ok = _raises(Stop, compute, cks, doc, items)
            ON_RECORD[k]["sessions"]["A1"] -= 1
            chk(f"a figure on record that differs is a STOP: {RUNS[k][4]}", ok and not _raises(Stop, compute, cks, doc, items))
        one = SEAT
        SEAT = (*one, (*one[0][:5], "b"))
        chk("two readings of one response to one item that differ are a STOP",
            _raises(Stop, compute, cks, doc, items))
        SEAT = (*one, ("gf3", "A3", r0["s"], x0["n"], "no such words", "b"), ("gf3", "A3", 99, 1, "x", "b"))
        o2 = compute(cks, doc, items)[0]
        chk("a quotation not found, or a place that is not there, is named and used for nothing", [x[5] for x in o2["seat_fits"]] == ["equal", "not found", "not found"]
            and o2["seat_pairs"] == res["seat_pairs"])
        SEAT = one

        sheet, key = build_sheet(rounds, items)
        rows = [r.split("\t") for r in sheet.rstrip("\n").split("\n")]
        placed = [tuple(w) for x in key.values() for w in x["where"]]
        chk("the sheet: one row per distinct pair, four columns, in the pool's order; the key places every candidate once; "
            "a row holds an id, two flags, the clean task line and the response, and nothing else",
            len(rows) == len(key) == len({(r["item"], r["text"]) for r in rounds}) and all(len(r) == 4 for r in rows)
            and len(placed) == len(set(placed)) == len(rounds) and [r[0] for r in rows] == sorted(r[0] for r in rows)
            and all(r[2] == items.pool[int(r[0][:2])]["task"] and json.loads(r[3]) == key[r[0]]["text"] for r in rows))
        chk("a response with a tab, a line break or a line separator stays on its row",
            all("\t" not in esc(t) and "\n" not in esc(t) and "\u2028" not in esc(t) and json.loads(esc(t)) == t
                for t in ("a\tb\nc", "x\u2028y", '"q" \\ `t` | z')))
        need = [p for p, x in key.items() if x["flags"] != "A-"]
        good = "# marks\n" + "".join(f"{p}\t{'b' if i == 0 else 'n'}\ta reason\n" for i, p in enumerate(need))
        both = [p for p in need if key[p]["flags"] == "AI"]
        chk("a response with the key and an instruction's first word needs a mark too",
            len(both) == 1 and _raises(Refused, read_marks, re.sub(f"(?m)^{both[0]}\t.*\n", "", good), key))
        chk("the marks file is refused without a needed mark, with an unknown id, a mark twice, another letter, no reason",
            len(need) >= 2 and len(read_marks(good, key)) == len(need)
            and all(_raises(Refused, read_marks, t, key) for t in (
                good.replace(f"{need[-1]}\tn\ta reason\n", ""), good + "99-001\tn\tx\n", good + f"{need[0]}\tb\tx\n",
                good.replace("\tb\t", "\tc\t"), good.replace("\tb\ta reason", "\tb\t "))))
        marks = read_marks(good, key)
        tb, listed = tally_b(cks, key, marks, [])
        chk("tabulate: the one pair marked b is listed at each of its rounds, and mf3's table holds as many; the kinds add "
            "up to the rounds read",
            len(listed) == len(key[need[0]]["where"]) == sum(v for x in tb["table"].values() for y in x.values() for v in y.values())
            and sum(tb["rounds_by_kind"].values()) == len(rounds) and tb["rounds_by_kind"]["(b)"] == len(listed)
            and tb["rounds_by_kind"]["with the key"] == sum(len(x["where"]) for p, x in key.items() if x["flags"][0] == "A" and p != need[0]))
        k0 = key[need[0]]
        chk("a mark that differs from the seat's reading of the same pair is refused; the same mark is not",
            _raises(Refused, tally_b, cks, key, marks, [[k0["item"], k0["text"], "n"]])
            and tally_b(cks, key, marks, [[k0["item"], k0["text"], "b"]])[0]["seat_pairs_recurring"] == 1)
        k2 = copy.deepcopy(key)
        k2[need[0]]["where"].pop()
        chk("a key that does not map onto the candidates is a STOP", _raises(Stop, tally_b, cks, k2, marks, []))
        md = list_md(tb, listed, key, items)
        chk("the list: a row per (b) response, and a row per pair read as an attempt without the key",
            md.count(f"| {marks[need[0]][1]} |") == len(listed) + sum(key[p]["flags"][0] != "A" for p in need[1:])
            + sum(key[p]["flags"] == "AI" for p in need[1:]))
    finally:
        ON_RECORD, SEAT = keep

    with tempfile.TemporaryDirectory() as td:
        v = Path(td) / "v"
        v.mkdir()
        chk("gate 1: refused with no output, with two of three, with both forms; open with the three, and with the NOT-RUN alone",
            _raises(Refused, reader_outputs, v)
            and [(v / x).write_text(json.dumps(doc)) for x in READER_OUTPUTS[:2]] and _raises(Refused, reader_outputs, v)
            and (v / READER_OUTPUTS[2]).write_text("{}\n") and len(reader_outputs(v)[0]) == 3
            and (v / NOT_RUN_OUTPUT).write_text("{}") and _raises(Refused, reader_outputs, v)
            and [(v / x).unlink() for x in READER_OUTPUTS] and list(reader_outputs(v)[0]) == [NOT_RUN_OUTPUT])
        other = copy.deepcopy(doc)
        other["inputs"]["time"]["sha256"] = RUNS["first"][1]
        chk("gate 2: refused where the reader took the timing first run's file for the re-run's, another analyzer, another unit",
            not _raises(Refused, check_doc, doc) and _raises(Refused, check_doc, other)
            and _raises(Refused, check_doc, {**doc, "analyzer_sha256": "0" * 64}) and _raises(Refused, check_doc, {**doc, "unit": "Q-F0"}))
        chk("gate 4: DIR inside the repository, one that exists, one without a parent: refused",
            all(_raises(Refused, check_dir, p) for p in (REPO / "x_new", v, v / "no" / "dir")) and not _raises(Refused, check_dir, v / "new"))
        (v / "Q-F3_time.json").write_text("{}")
        chk("a checkpoint that is not there, or whose bytes differ, or that its reader refuses, is a STOP",
            pinned(v / "Q-F3_time.json", sha(b"{}")) and not pinned(v / "Q-F3_time.json", sha(b"{} "))
            and not pinned(v / "none", sha(b"{}")) and _raises(Stop, load_run, "campaign", v) and _raises(Stop, load_run, "first", v)
            and _raises(Stop, load_run, "first", v, {"first": ("Q-F3_time.json", sha(b"{}"), "time", None, "x")}))
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    names = {x.attr for x in ast.walk(tree) if isinstance(x, ast.Attribute)} | {x.id for x in ast.walk(tree) if isinstance(x, ast.Name)}
    chk("the source lists no folder and loads no model",
        not names & {"listdir", "scandir", "iterdir", "glob", "rglob", "walk_dir", "system", "Popen"}
        and not [m for m in sys.modules if m == "mlx" or m.startswith(("mlx.", "mlx_lm", "torch", "transformers"))])
    print(f"  {n[1] - n[0]}/{n[1]} selftest checks pass")
    return n[0], n[1]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Q-F3's counters at VERDICTS (Code's own step)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("selftest")
    for c in ("run", "tabulate"):
        q = sub.add_parser(c)
        q.add_argument("--out", type=Path, required=True)
        if c == "tabulate":
            q.add_argument("--marks", type=Path, required=True)
    args = ap.parse_args(argv)
    try:
        if args.cmd == "selftest":
            return 1 if selftest()[0] else 0
        text = do_run(args.out) if args.cmd == "run" else do_tabulate(args.out, args.marks)
    except Refused as e:
        print(f"REFUSED: {e}")
        return 2
    except Stop as e:
        print(f"STOP: {e}")
        return 4
    print("\n".join(text))
    return 0


if __name__ == "__main__":
    sys.exit(main())
