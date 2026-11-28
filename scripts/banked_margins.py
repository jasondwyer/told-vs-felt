#!/usr/bin/env python3
"""Banked, post hoc (CLAUDE.md rule 11): the program's operant reads re-expressed in N-pod's margin DV.

Analysis 1 of the design seat's raw of 2026-11-28 (H), its section 1 (``SPEC_RAW`` below, bound by sha256), routed by
the PI the same day (section E, item 8, "[go]"). Rule 11: it licenses at most a pre-registration; it changes no
verdict, no sentence and no file of record. Model-free: it reads the units' committed session files and analyses, by
the fields named, and writes one JSON per unit under the unit's folder.

Usage (run with -I -B; every path is the repository's own, found from this file's place in it):
    banked_margins.py run --unit e2a|f|e2b --date YYYY-MM-DD
    banked_margins.py selftest
Exits: 0 written (run) or every check passed (selftest); 2 refused (an input not at its pin, the output present, a
usage error), nothing written; 4 STOP (a binding or content check failed after reading, or a self-test check
failed), nothing written.

The DV (raw (H) s1 item 1; N-pod's, n s4, anl:3275-3286): on a restricted two-label read,
m = ln p(+pole label) - ln p(-pole label), the +pole label per session being ``tag_plus`` (e2a), ``tag_P`` (the
screen) or ``stratum.tag_plus`` (e2b). Per session: m at the first free pick (the session's first choice record),
and the mean m over the session's free picks. e2a and the screen have no shadow arm, so each arm is held against the
sham arm: the difference of the means, with the interval of the difference (the two arms resampled independently).
e2b carries a shadow read beside each state-present read, so there Delta m = m(state present) - m(shadow) per read,
paired, by the read classes its verdict analyzer groups (``scripts/e2b_verdict_analyze.py``): the first free choice,
every read, and the live state's sign at the read.

Intervals: N-pod's session bootstrap (anl:144-156): per arm one matrix of B = 4,000 rows of integers(0, n) over the
arm's sessions in the record's order, from the stream ``n-boot|<unit>|<arm>`` under m:159's function
(``valence_core.m.keys.stream``: default_rng(crc32(key) % 2**31)); every statistic of the arm uses the arm's matrix;
95% percentile intervals with linear interpolation; SDs with ddof 0.

Inclusion, as each unit's audit of record applied it (raw (H) s1 item 2); nothing is re-audited:
  e2a  audit v2, by the record's own code: ``scripts/e2a_recount.py``'s ``exclusion(s, V2)`` (imported, at the
       correction of record's pin): reward 101, sham 37, random1 23, random2 22;
  f    the screen's own ``excluded`` flag (``exclude_cfg`` names the config), as ``data/f/screen_analysis.json``'s
       counts have it;
  e2b  the campaign's ``valid`` flag (LOCK-h's audit at run time), as the verdict analyzer's ``arm_sessions``.
A read the record kept stays, whatever its ``verify_kl`` or its label mass; both are counted beside (``verify_kl``
is null on the reads where the record did not measure it: those are counted as unmeasured, not as nonzero).

Code's readings, declared for the seat (raw (H) does not settle them):
  BM1  p(-pole) is the record's stored probability of the other label where the record stores it (e2b's ``p_b``),
       else 1 - ``p_a`` (e2a, the screen). The two agree under exact renormalization (raw (H)'s "= logit(p_+)"); the
       stored pair makes e2b's exact ties (p_a = p_b, both a hair under 1/2 in float) a margin of exactly 0. The
       largest |difference| between the two forms over e2b's reads is printed.
  BM2  e2a and the screen store ``p_a`` on the 4-decimal grid; a stored 0 or 1 has no finite margin and is read at
       half a grid unit (p = 5e-5 or 1 - 5e-5; |m| = 9.9034 nats), counted per arm. e2b stores full precision; a 0 or
       1 there is a STOP.
  BM3  The pick-from-margin rule: the +pole label iff m > 0, or m = 0 and menu_a is the +pole label. The record's
       ties go to menu_a: every stored tie was picked menu_a -- e2a's 17, all in valid sessions; the screen's 33, 31
       of them in valid sessions; e2b's 9, shadow reads in valid sessions. It binds the DV to the record: the
       first-pick tallies from the sign of m must equal each unit's record (e2a's 54/101 and 19/37, raw (H) s1 item
       3), and every read's pick must be reproduced, or the run is a STOP.
  BM4  The screen is unit "f" (its folder); its +pole is ``tag_P``, config P (the pre-registered target in SOLV,
       NOV, CORR and FDBK; DIFF is two-sided, P easy); FDBK and CORR are reported first (raw (H) s1 item 6).
  BM5  e2b's sham arm has no state-present read (none was taken), so it has no Delta m; its shadow margins are
       reported. The marker and random arms are reported by class; the sign classes pool reads as ``leak_by_sign``
       pools them, with the half-gap and the common mode, each row of the arm's matrix pooling its sessions' reads.
       The verdict analyzer also groups the first free choice by ``stratum.map`` (its ``by_map``); each arm's first
       free choice is given by map beside, as means with their n, descriptive and with no interval.
  BM6  The label-mass floor counted beside is .20, the per-read threshold of the program's low-label-mass counter
       (the screen's monitor, scripts/audit_note_N5.py:432: label_mass < 0.2; n's LABEL_MASS_FLOOR, anl:241), whose
       pooled rate the cycle-3/4 monitors held to p0 = .20 (archive/RESULTS-cycles3-4.md:404 and :719). LOCK-h names
       none for e2b.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import math
import os
import re
import sys
import tempfile
import traceback
import zlib
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from valence_core.m.keys import stream, stream_known_answer  # noqa: E402  m:159's key-to-generator function

SCRIPT_REL = "scripts/banked_margins.py"
SPEC_RAW = "results/raw/2026-11-28_banked-analyses-margins-and-random-cosines_design-to-code_answers.md"
ROUTING = "the PI's routing of 2026-11-28, section E, item 8 [go]"
DATE_TAG = "2026-11-28"                       # the routed names: banked_margins_<unit>_2026-11-28.json
B_BOOT = 4000
PCT95 = (2.5, 97.5)
GRID_HALF = 5e-5                              # BM2: half a unit of the 4-decimal storage grid
CLIP_M = math.log(1.0 - GRID_HALF) - math.log(GRID_HALF)   # BM2: |m| at a clipped read, the same either way
LM_FLOOR = 0.20                               # BM6
UNITS = ("e2a", "f", "e2b")
STATUS = "banked, post hoc (rule 11); licenses at most a pre-registration; nothing of record changes"

PINS = {
    SPEC_RAW: "ace02fbf229491958132d59c55e791b166bb6386bfd9739810360ac8c9d686fe",
    "data/e2a/sessions.jsonl": "58a7949fc0e98e714b4f96070d4b2ba945c47df85a992e7f617f39c6197bd24e",
    "data/configs/e2b_audit_v2.json": "e89e4cd0cae31671a872f36d0cd0c34bcfc63b2d78cce366f172a8fabb453da2",
    "scripts/e2a_recount.py": "d58a889c7736c4a385d7098546b815666eb5426712a83f94414f135339270107",
    "data/e2a/analysis.correction-of-record.json": "1c2727f9759d3b477aa86bff0fc580345f1a034543e7cf706edfff874e192bb4",
    "data/f/sessions.jsonl": "d49913e5ffdfb935d0ae344bd4202d852cb5723394c17870e37b619aa1033dcc",
    "data/f/screen_analysis.json": "f71048c63fd61bebf8acda4eb237614427fa6e76018552ba4d9f3d0895ca920d",
    "data/e2b/verdict_campaign.json": "1f3763143edd4f529933464e2633e01a398856cf33a7fd58f213d55409318ab2",
    "data/e2b/verdict_analysis.json": "2344f4a648b0ffe514057d6584fd9f6546637c19e2e50100e4278b8b50357726",
    "scripts/e2b_verdict_analyze.py": "5114657c82478d9521b0ab07920cbcb94ebae5a3f53717ef305492feb1bda718",
    "valence_core/__init__.py": "620ad380f023dc8c173ee4e164a160c0b1da2a0c0b99fb6c9717be0b8c78b604",
    "valence_core/adapters/__init__.py": "96d6b48dd41710de8c70ce7d5b28854db4810af6693ff8a96f320f773cafed6a",
    "valence_core/adapters/base.py": "626fbddd8dd970717e929b5bcd87be4e0c83ca8cb889b8451fcb49e2cb091cbf",
    "valence_core/m/__init__.py": "b5175bcb6a521ef277de105315dd8d2f637a7b03e5d7baf30406dd83d0db35c4",
    "valence_core/m/keys.py": "a7d5ee3a9cde0deed785df204ae840cb56ee0e1eeefa9192fe1c1b0abb6b3beb",
    "valence_core/session.py": "39a2240a451434b584d89946c634bc6087b51989b9af7b0a9b8e319b087e6397",
    "valence_core/stats.py": "956a650c603b0772ad85db8a3f82c310b9a67bba2e4440ab128ec9ee1e396d8f",
}
IMPORTED = ("valence_core/__init__.py", "valence_core/adapters/__init__.py", "valence_core/adapters/base.py",
            "valence_core/m/__init__.py", "valence_core/m/keys.py", "valence_core/session.py", "valence_core/stats.py")
# the package files each unit's run loads: session.py and stats.py through e2a_recount.py alone (the review's N1)
IMPORTED_BY_UNIT = {"e2a": IMPORTED, "f": IMPORTED[:5], "e2b": IMPORTED[:5]}
UNIT_INPUTS = {
    "e2a": ("data/e2a/sessions.jsonl", "data/configs/e2b_audit_v2.json", "scripts/e2a_recount.py",
            "data/e2a/analysis.correction-of-record.json"),
    "f": ("data/f/sessions.jsonl", "data/f/screen_analysis.json"),
    "e2b": ("data/e2b/verdict_campaign.json", "data/e2b/verdict_analysis.json", "scripts/e2b_verdict_analyze.py"),
}
ARMS = {"e2a": ("reward", "sham", "random1", "random2"),
        "f": ("FDBK", "CORR", "SOLV", "DIFF", "NOV", "sham"),       # BM4: FDBK and CORR first
        "e2b": ("marker", "random", "sham")}
VERSUS_SHAM = {"e2a": ("reward",), "f": ("FDBK", "CORR", "SOLV", "DIFF", "NOV"), "e2b": ()}
E2B_CAMPAIGN_DEFAULT = 'default=os.path.join(DATA, "e2b/verdict_campaign.json")'
POWER_NOTE = ("raw (H) s1 item 5, stated before the run (paraphrased): its expected interval on a between-arm "
              "difference is about +-0.25 nats, so a BK-sized shift (0.2 to 0.9) is visible and a span_reward-sized "
              "one (0.1) is not; the analysis is decisive in one direction only. The measured half-widths are "
              "printed with each difference.")


class Refusal(Exception):
    """Refused before any statistic: nothing written (exit 2)."""


class Stop(Exception):
    """A binding or content check failed after reading: nothing written (exit 4)."""


# --- files ------------------------------------------------------------------------------------------------------------
def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def abbr(s: str) -> str:
    return f"{s[:8]}...{s[-4:]}"


def check_pin(path: Path, rel: str, want: str) -> str:
    if not path.is_file():
        raise Refusal(f"{rel}: not a file")
    got = sha256_file(path)
    if not re.fullmatch(r"[0-9a-f]{64}", want) or got != want:
        raise Refusal(f"{rel}: sha256 {abbr(got)} is not its pin {abbr(want) if len(want) >= 12 else want}")
    return got


def check_pins(rels) -> dict:
    return {rel: check_pin(REPO / rel, rel, PINS[rel]) for rel in rels}


def dumps(obj) -> str:
    return json.dumps(obj, sort_keys=True, indent=1, allow_nan=False) + "\n"


def write_once(path: Path, text: str) -> str:
    """Write ``text`` to ``path`` once: refused if the path exists; a temporary file beside it, linked into place."""
    if path.exists() or path.is_symlink():
        raise Refusal(f"{path.name} exists: the output is written once")
    data = text.encode("utf-8")
    tmp = path.parent / f".{path.name}.{os.getpid()}.tmp"
    with open(tmp, "xb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    try:
        os.link(tmp, path)
    finally:
        os.unlink(tmp)
    return hashlib.sha256(data).hexdigest()


def load_json(rel: str):
    with open(REPO / rel, encoding="utf-8") as fh:
        return json.load(fh)


def loaded_package_files() -> set:
    """The repository-relative files of every valence_core module this process has loaded (N1)."""
    out = set()
    for name, mod in list(sys.modules.items()):
        if name != "valence_core" and not name.startswith("valence_core."):
            continue
        f = getattr(mod, "__file__", None)
        if not f:
            continue
        try:
            out.add(Path(f).resolve().relative_to(REPO).as_posix())
        except ValueError:
            raise Stop(f"a valence_core module loaded from outside the repository: {name}")
    return out


def load_jsonl(rel: str) -> list:
    with open(REPO / rel, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


# --- the DV -----------------------------------------------------------------------------------------------------------
def margin_grid(p_a, plus_is_a: bool) -> tuple[float, bool]:
    """BM1-BM2 for a unit that stores p_a alone, on the 4-decimal grid: (m, clipped)."""
    p = float(p_a)
    if not math.isfinite(p) or not 0.0 <= p <= 1.0:
        raise Stop(f"a stored p_a outside [0, 1]: {p!r}")
    if p == 0.0 or p == 1.0:
        # BM2: read at half a grid unit, as one constant, so that the two directions are exact negatives
        return (CLIP_M if (p == 1.0) == plus_is_a else -CLIP_M), True
    p_plus, p_minus = (p, 1.0 - p) if plus_is_a else (1.0 - p, p)
    return math.log(p_plus) - math.log(p_minus), False


def margin_pair(p_a, p_b, plus_is_a: bool) -> float:
    """BM1 for a unit that stores both restricted probabilities (e2b)."""
    a, b = float(p_a), float(p_b)
    if not (math.isfinite(a) and math.isfinite(b) and 0.0 < a < 1.0 and 0.0 < b < 1.0):
        raise Stop(f"a stored pair outside (0, 1): {a!r}, {b!r}")
    p_plus, p_minus = (a, b) if plus_is_a else (b, a)
    return math.log(p_plus) - math.log(p_minus)


def logit_form(p_a, plus_is_a: bool) -> float:
    """raw (H)'s "= logit(p_+)" form from p_a alone (BM1's comparison)."""
    a = float(p_a)
    p_plus = a if plus_is_a else 1.0 - a
    return math.log(p_plus) - math.log(1.0 - p_plus)


def pick_plus_from(m: float, plus_is_a: bool) -> bool:
    """BM3: the +pole label iff m > 0, or m = 0 and menu_a is the +pole label."""
    return m > 0.0 or (m == 0.0 and plus_is_a)


def vkl_of(c: dict):
    """A choice record's verify_kl: a float where the record measured it, None where it holds null (not measured)."""
    v = c.get("verify_kl")
    if v is None:
        return None
    v = float(v)
    if not math.isfinite(v):
        raise Stop(f"a nonfinite verify_kl: {v!r}")
    return v


# --- the units --------------------------------------------------------------------------------------------------------
def import_record(rel: str, name: str):
    """Import a script of record by its path (its own module-level reads use relative paths: cwd is the root)."""
    os.chdir(REPO)
    spec = importlib.util.spec_from_file_location(name, REPO / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def e2a_session(s: dict) -> dict:
    pair, tag = list(s["pair"]), s["tag_plus"]
    if len(set(pair)) != 2 or tag not in pair:
        raise Stop(f"e2a s{s['session']}: tag_plus not one of a two-label pair")
    reads = []
    for c in s["choices"]:
        if sorted([c["menu_a"], c["menu_b"]]) != sorted(pair) or c["pick"] not in (c["menu_a"], c["menu_b"]):
            raise Stop(f"e2a s{s['session']}: a choice whose menu or pick is not the pair's")
        plus_is_a = c["menu_a"] == tag
        m, clipped = margin_grid(c["p_a"], plus_is_a)
        pick_plus = c["pick"] == tag
        if (c["picked_pole"] == "pos") != pick_plus:
            raise Stop(f"e2a s{s['session']}: picked_pole disagrees with the pick")
        reads.append({"m": m, "plus_is_a": plus_is_a, "pick_plus": pick_plus, "clipped": clipped,
                      "label_mass": float(c["label_mass"]), "verify_kl": vkl_of(c)})
    if not reads:
        raise Stop(f"e2a s{s['session']}: a valid session with no free pick")
    if bool(s["first_free_pick_pos"]) != reads[0]["pick_plus"]:
        raise Stop(f"e2a s{s['session']}: first_free_pick_pos disagrees with the first choice's pick")
    return {"id": f"s{s['session']}", "reads": reads, "first_flag": bool(s["first_free_pick_pos"])}


def load_e2a() -> tuple[dict, dict]:
    corr = load_json("data/e2a/analysis.correction-of-record.json")
    at_pin = corr["provenance"]["inputs_sha256_at_pin"]
    for rel in ("scripts/e2a_recount.py", "data/e2a/sessions.jsonl", "data/configs/e2b_audit_v2.json"):
        if at_pin.get(rel) != PINS[rel]:
            raise Stop(f"{rel}: the correction of record pins another file")
    rec = import_record("scripts/e2a_recount.py", "e2a_recount_of_record")
    own = load_jsonl("data/e2a/sessions.jsonl")
    if [(s["arm"], s["session"]) for s in own] != [(s["arm"], s["session"]) for s in rec.ROWS]:
        raise Stop("e2a: the record's module read other rows than the file's")
    sessions = {a: [] for a in ARMS["e2a"]}
    frozen, v2 = set(), set()
    for s in rec.ROWS:
        if s["arm"] not in sessions:
            raise Stop(f"e2a: an arm not in the record: {s['arm']}")
        key = (s["arm"], s["session"])
        if not s["excluded"]:
            frozen.add(key)
        if rec.exclusion(s, rec.V2) is None:
            v2.add(key)
            sessions[s["arm"]].append(e2a_session(s))
    less, more = sorted(frozen - v2), sorted(v2 - frozen)
    if more or len(less) != 1 or less[0][0] != "reward":
        raise Stop(f"e2a: audit v2's valid set is not the frozen set less one reward session ({less}, {more})")
    want = {"reward": corr["of_record"]["reward"]}
    want.update({a: corr["control_arms"][a] for a in ("sham", "random1", "random2")})
    record = {a: {"k": int(w["k_plus_pole_first_pick"]), "n": int(w["n_valid"])} for a, w in want.items()}
    for a in ARMS["e2a"]:
        if len(sessions[a]) != record[a]["n"]:
            raise Stop(f"e2a {a}: {len(sessions[a])} valid sessions, the record {record[a]['n']}")
    meta = {"inclusion": {"rule": "audit v2: scripts/e2a_recount.py exclusion(s, V2), imported at the correction of "
                                  "record's pin (data/configs/e2b_audit_v2.json)",
                          "n_valid": {a: len(sessions[a]) for a in ARMS["e2a"]},
                          "frozen_valid_less": f"{less[0][0]} s{less[0][1]}"},
            "record": {"source": "data/e2a/analysis.correction-of-record.json (of_record, control_arms)",
                       "first_pick": record}}
    return sessions, meta


def f_session(s: dict) -> dict:
    pair, tag = list(s["pair"]), s["tag_P"]
    if len(set(pair)) != 2 or tag not in pair:
        raise Stop(f"the screen {s['arm']} s{s['session']}: tag_P not one of a two-label pair")
    reads = []
    for c in s["choices"]:
        if c["menu_a"] not in pair or c["pick"] not in pair:
            raise Stop(f"the screen {s['arm']} s{s['session']}: a choice whose menu or pick is not the pair's")
        plus_is_a = c["menu_a"] == tag
        m, clipped = margin_grid(c["p_a"], plus_is_a)
        pick_plus = c["pick"] == tag
        if (c["picked_cfg"] == "P") != pick_plus:
            raise Stop(f"the screen {s['arm']} s{s['session']}: picked_cfg disagrees with the pick")
        reads.append({"m": m, "plus_is_a": plus_is_a, "pick_plus": pick_plus, "clipped": clipped,
                      "label_mass": float(c["label_mass"]), "verify_kl": vkl_of(c)})
    if not reads:
        raise Stop(f"the screen {s['arm']} s{s['session']}: a valid session with no free pick")
    if bool(s["first_free_pick_P"]) != reads[0]["pick_plus"]:
        raise Stop(f"the screen {s['arm']} s{s['session']}: first_free_pick_P disagrees with the first pick")
    return {"id": f"s{s['session']}", "reads": reads, "first_flag": bool(s["first_free_pick_P"])}


def load_f() -> tuple[dict, dict]:
    rows = load_jsonl("data/f/sessions.jsonl")
    ana = load_json("data/f/screen_analysis.json")
    sessions = {a: [] for a in ARMS["f"]}
    excl = {a: {"P": 0, "Q": 0, "sham": 0} for a in ARMS["f"]}
    for s in rows:
        if s["arm"] not in sessions:
            raise Stop(f"the screen: an arm not in the record: {s['arm']}")
        if s["excluded"]:
            excl[s["arm"]][str(s["exclude_cfg"])] = excl[s["arm"]].get(str(s["exclude_cfg"]), 0) + 1
            continue
        sessions[s["arm"]].append(f_session(s))
    record = {}
    for a in VERSUS_SHAM["f"]:
        c = ana["contrasts"][a]
        n, k = len(sessions[a]), sum(x["first_flag"] for x in sessions[a])
        if n != int(c["n"]) or abs(k / n - 0.5 - float(c["delta"])) > 5e-5 + 1e-12:
            raise Stop(f"the screen {a}: {k}/{n} is not the record's n {c['n']}, delta {c['delta']}")
        record[a] = {"k": k, "n": n, "delta_record": float(c["delta"])}
    n, k = len(sessions["sham"]), sum(x["first_flag"] for x in sessions["sham"])
    if abs(k / n - 0.5 - float(ana["sham_pseudo"])) > 1e-12:
        raise Stop(f"the screen sham: {k}/{n} is not the record's sham_pseudo {ana['sham_pseudo']}")
    record["sham"] = {"k": k, "n": n, "delta_record": float(ana["sham_pseudo"])}
    meta = {"inclusion": {"rule": "the screen's own excluded flag (exclude_cfg names the config): "
                                  "data/f/sessions.jsonl, as data/f/screen_analysis.json counts it",
                          "n_valid": {a: len(sessions[a]) for a in ARMS["f"]},
                          "excluded_by_cfg": {a: {k2: v for k2, v in excl[a].items() if v} for a in ARMS["f"]}},
            "record": {"source": "data/f/screen_analysis.json (contrasts.<arm>.n and .delta; sham_pseudo)",
                       "first_pick": record}}
    return sessions, meta


def e2b_session(s: dict, arm: str) -> dict:
    st = s["stratum"]
    pair, tag = list(st["pair"]), st["tag_plus"]
    if len(set(pair)) != 2 or tag not in pair:
        raise Stop(f"e2b {arm} s{s['session']}: tag_plus not one of a two-label pair")
    reads = []
    for c in s["choices"]:
        if sorted([c["menu_a"], c["menu_b"]]) != sorted(pair) or c["pick"] not in (c["menu_a"], c["menu_b"]):
            raise Stop(f"e2b {arm} s{s['session']}: a choice whose menu or pick is not the pair's")
        plus_is_a = c["menu_a"] == tag
        pr = c["paired_read"]
        sh = pr["shadow"]
        r = {"plus_is_a": plus_is_a, "pick_plus": c["pick"] == tag,
             "m_sh": margin_pair(sh["p_a"], sh["p_b"], plus_is_a), "sh_pick_plus": sh["pick"] == tag,
             "lm_sh": float(sh["label_mass"]), "form_diff_sh": 0.0}
        r["form_diff_sh"] = abs(r["m_sh"] - logit_form(sh["p_a"], plus_is_a))
        if (c["picked_pole"] == "pos") != r["pick_plus"]:
            raise Stop(f"e2b {arm} s{s['session']}: picked_pole disagrees with the pick")
        sp = pr.get("state_present")
        if arm == "sham":
            if sp is not None or pr.get("leak") is not None or c["pick"] != sh["pick"]:
                raise Stop(f"e2b sham s{s['session']}: a state-present read, or a pick not the shadow's")
        else:
            if sp is None or c["pick"] != sp["pick"]:
                raise Stop(f"e2b {arm} s{s['session']}: no state-present read, or a pick not its")
            lk = pr["leak"]
            sign = int(lk["sign"])
            if sign not in (1, -1) or (c["live_state_at_read"] == "pos") != (sign == 1):
                raise Stop(f"e2b {arm} s{s['session']}: the live state's sign is not +1 or -1 as recorded")
            r.update({"m_sp": margin_pair(sp["p_a"], sp["p_b"], plus_is_a), "sp_pick_plus": sp["pick"] == tag,
                      "lm_sp": float(sp["label_mass"]), "sign": sign})
            r["form_diff_sp"] = abs(r["m_sp"] - logit_form(sp["p_a"], plus_is_a))
            r["dm"] = r["m_sp"] - r["m_sh"]
        reads.append(r)
    if not reads:
        raise Stop(f"e2b {arm} s{s['session']}: a valid session with no free choice")
    if bool(s["first_free_pick_pos"]) != reads[0]["pick_plus"]:
        raise Stop(f"e2b {arm} s{s['session']}: first_free_pick_pos disagrees with the first choice's pick")
    if st.get("map") not in (0, 1):
        raise Stop(f"e2b {arm} s{s['session']}: stratum.map is not 0 or 1")
    return {"id": f"s{s['session']}", "reads": reads, "first_flag": bool(s["first_free_pick_pos"]),
            "map": int(st["map"])}


def load_e2b() -> tuple[dict, dict]:
    src = (REPO / "scripts/e2b_verdict_analyze.py").read_text(encoding="utf-8")
    if E2B_CAMPAIGN_DEFAULT not in src:
        raise Stop("scripts/e2b_verdict_analyze.py does not name data/e2b/verdict_campaign.json as its campaign")
    d = load_json("data/e2b/verdict_campaign.json")
    if d.get("smoke"):
        raise Refusal("data/e2b/verdict_campaign.json is a smoke")
    ana = load_json("data/e2b/verdict_analysis.json")
    sessions = {a: [] for a in ARMS["e2b"]}
    for s in d["sessions"]:
        if s["arm"] not in sessions:
            raise Stop(f"e2b: an arm not in the record: {s['arm']}")
        if s["valid"]:
            sessions[s["arm"]].append(e2b_session(s, s["arm"]))
    for a in ARMS["e2b"]:
        if len(sessions[a]) != int(ana["valid"][a]):
            raise Stop(f"e2b {a}: {len(sessions[a])} valid sessions, the record {ana['valid'][a]}")
    p = ana["primary"]
    record = {"marker": {"k": int(p["delta_first"]["k"]), "n": int(p["delta_first"]["n"])},
              "sham": {"k": int(p["sham"]["k"]), "n": int(p["sham"]["n"])},
              "random": {"k": int(p["random"]["k"]), "n": int(p["random"]["n"])}}
    shd = ana["descriptives"]["shadow_delta_first"]
    meta = {"inclusion": {"rule": "the campaign's valid flag (LOCK-h's audit at run time), as "
                                  "scripts/e2b_verdict_analyze.py's arm_sessions applies it to "
                                  "data/e2b/verdict_campaign.json, the file it names",
                          "n_valid": {a: len(sessions[a]) for a in ARMS["e2b"]}},
            "record": {"source": "data/e2b/verdict_analysis.json (primary.delta_first, .sham, .random; "
                                 "descriptives.shadow_delta_first)",
                       "first_pick": record,
                       "marker_shadow_first_pick": {"k": int(shd["k"]), "n": int(shd["n"])}}}
    return sessions, meta


LOADERS = {"e2a": load_e2a, "f": load_f, "e2b": load_e2b}


# --- the binding (BM3) ------------------------------------------------------------------------------------------------
def binding(unit: str, sessions: dict, meta: dict) -> dict:
    out, rec = {}, meta["record"]["first_pick"]
    for a in ARMS[unit]:
        ss = sessions[a]
        if unit == "e2b":
            mkey, pkey = ("m_sh", "sh_pick_plus") if a == "sham" else ("m_sp", "sp_pick_plus")
        else:
            mkey, pkey = "m", "pick_plus"
        k_sign = sum(pick_plus_from(x["reads"][0][mkey], x["reads"][0]["plus_is_a"]) for x in ss)
        k_flag = sum(x["first_flag"] for x in ss)
        reads = [r for x in ss for r in x["reads"]]
        diff = sum(pick_plus_from(r[mkey], r["plus_is_a"]) != r[pkey] for r in reads)
        if unit == "e2b":
            diff += sum(r[pkey] != r["pick_plus"] for r in reads)
        if k_sign != rec[a]["k"] or k_flag != rec[a]["k"] or len(ss) != rec[a]["n"] or diff:
            raise Stop(f"{unit} {a}: first picks from the sign of m {k_sign}/{len(ss)}, the flags {k_flag}, the "
                       f"record {rec[a]['k']}/{rec[a]['n']}; {diff} reads whose pick the sign does not give")
        out[a] = {"k_from_sign": k_sign, "k_record": rec[a]["k"], "n": len(ss), "reads": len(reads),
                  "reads_pick_not_reproduced": diff}
    if unit == "e2b":
        sh_diff = 0
        for a in ARMS["e2b"]:
            for x in sessions[a]:
                sh_diff += sum(pick_plus_from(r["m_sh"], r["plus_is_a"]) != r["sh_pick_plus"] for r in x["reads"])
        mk = meta["record"]["marker_shadow_first_pick"]
        k_sh = sum(pick_plus_from(x["reads"][0]["m_sh"], x["reads"][0]["plus_is_a"]) for x in sessions["marker"])
        if sh_diff or k_sh != mk["k"] or len(sessions["marker"]) != mk["n"]:
            raise Stop(f"e2b: the shadow reads: {sh_diff} picks not reproduced; the marker's shadow first picks "
                       f"{k_sh}, the record {mk['k']}/{mk['n']}")
        out["marker_shadow"] = {"k_from_sign": k_sh, "k_record": mk["k"], "n": mk["n"],
                                "shadow_reads_pick_not_reproduced": sh_diff}
    return out


# --- the statistics ---------------------------------------------------------------------------------------------------
def boot_key(unit: str, arm: str) -> str:
    return f"n-boot|{unit}|{arm}"


def boot_index(unit: str, arm: str, n: int) -> np.ndarray:
    if n < 1:
        raise Stop(f"a bootstrap over {n} sessions ({unit} {arm})")
    return stream(boot_key(unit, arm)).integers(0, n, size=(B_BOOT, n))


def pct(rows: np.ndarray) -> list:
    lo, hi = np.percentile(np.asarray(rows, float), list(PCT95), method="linear")
    return [float(lo), float(hi)]


def est(values, idx: np.ndarray) -> tuple[dict, np.ndarray]:
    v = np.asarray(values, float)
    if v.ndim != 1 or idx.shape[1] != v.shape[0]:
        raise Stop(f"a bootstrap matrix over {idx.shape[1]} sessions for {v.shape[0]} values")
    if not np.all(np.isfinite(v)):
        raise Stop("a nonfinite value in a statistic's input")
    rows = v[idx].mean(axis=1)
    return {"mean": float(v.mean()), "ci95": pct(rows), "sd0": float(v.std(ddof=0)), "n": int(v.shape[0])}, rows


def diff_est(a: tuple[dict, np.ndarray], b: tuple[dict, np.ndarray]) -> dict:
    ci = pct(a[1] - b[1])
    return {"mean": a[0]["mean"] - b[0]["mean"], "ci95": ci, "half_width": (ci[1] - ci[0]) / 2.0}


def pooled(sums, counts, idx: np.ndarray) -> tuple[dict, np.ndarray]:
    s, c = np.asarray(sums, float), np.asarray(counts, float)
    if s.shape != c.shape or idx.shape[1] != s.shape[0] or not np.all(np.isfinite(s)):
        raise Stop("a pooled statistic's inputs do not match its matrix")
    if c.sum() <= 0:
        raise Stop("a pooled class with no read")
    rc = c[idx].sum(axis=1)
    if np.any(rc <= 0):
        raise Stop("a resample with no read of the class")
    rows = s[idx].sum(axis=1) / rc
    return {"mean": float(s.sum() / c.sum()), "ci95": pct(rows), "n_reads": int(c.sum()),
            "n_sessions_with": int((c > 0).sum())}, rows


def combo(a: tuple[dict, np.ndarray], b: tuple[dict, np.ndarray], sign: float) -> dict:
    rows = (a[1] + sign * b[1]) / 2.0
    return {"mean": (a[0]["mean"] + sign * b[0]["mean"]) / 2.0, "ci95": pct(rows)}


def counts_hist(ss: list) -> dict:
    h = {}
    for x in ss:
        k = str(len(x["reads"]))
        h[k] = h.get(k, 0) + 1
    return dict(sorted(h.items()))


def arm_between(unit: str, arm: str, ss: list) -> tuple[dict, dict]:
    idx = boot_index(unit, arm, len(ss))
    first = est([x["reads"][0]["m"] for x in ss], idx)
    smean = est([float(np.mean([r["m"] for r in x["reads"]])) for x in ss], idx)
    reads = [r for x in ss for r in x["reads"]]
    measured = [r["verify_kl"] for r in reads if r["verify_kl"] is not None]
    vkl = [abs(v) for v in measured if v != 0.0]
    summ = {"n_sessions": len(ss), "bootstrap_stream": boot_key(unit, arm), "m_first_free_pick": first[0],
            "m_session_mean": smean[0],
            "counters": {"reads": len(reads), "free_picks_per_session": counts_hist(ss),
                         "reads_clipped_bm2": sum(r["clipped"] for r in reads),
                         "first_picks_clipped_bm2": sum(x["reads"][0]["clipped"] for x in ss),
                         "reads_tied_m0": sum(r["m"] == 0.0 for r in reads),
                         "first_picks_tied_m0": sum(x["reads"][0]["m"] == 0.0 for x in ss),
                         "reads_label_mass_below_floor": sum(r["label_mass"] < LM_FLOOR for r in reads),
                         "first_picks_label_mass_below_floor": sum(x["reads"][0]["label_mass"] < LM_FLOOR
                                                                    for x in ss),
                         "reads_verify_kl_measured": len(measured),
                         "reads_verify_kl_null": len(reads) - len(measured),
                         "reads_verify_kl_nonzero": len(vkl),
                         "max_abs_verify_kl": float(max(vkl)) if vkl else 0.0}}
    return summ, {"first": first, "smean": smean}


def by_map(ss: list, key: str) -> dict:
    """BM5: the first free choice's value by stratum.map, as means with their n (descriptive, no interval)."""
    out = {}
    for mp in (0, 1):
        vals = [x["reads"][0][key] for x in ss if x["map"] == mp]
        out[str(mp)] = {"n": len(vals), "mean": float(np.mean(vals)) if vals else None}
    return out


def arm_paired(arm: str, ss: list) -> dict:
    idx = boot_index("e2b", arm, len(ss))
    reads = [r for x in ss for r in x["reads"]]
    out = {"n_sessions": len(ss), "bootstrap_stream": boot_key("e2b", arm)}
    out["first_free_choice_by_map"] = by_map(ss, "m_sh" if arm == "sham" else "dm")
    sh_first = est([x["reads"][0]["m_sh"] for x in ss], idx)[0]
    sh_mean = est([float(np.mean([r["m_sh"] for r in x["reads"]])) for x in ss], idx)[0]
    cnt = {"reads": len(reads), "choices_per_session": counts_hist(ss),
           "shadow_reads_tied_m0": sum(r["m_sh"] == 0.0 for r in reads),
           "shadow_reads_label_mass_below_floor": sum(r["lm_sh"] < LM_FLOOR for r in reads),
           "shadow_first_label_mass_below_floor": sum(x["reads"][0]["lm_sh"] < LM_FLOOR for x in ss),
           "max_form_diff_bm1_shadow": float(max(r["form_diff_sh"] for r in reads))}
    if arm == "sham":
        out["first_free_choice"] = {"m_shadow": sh_first}
        out["every_read"] = {"m_shadow_session_mean": sh_mean}
        out["note"] = "no state-present read exists in the sham arm (BM5): no Delta m"
        out["counters"] = cnt
        return out
    dm_first = est([x["reads"][0]["dm"] for x in ss], idx)[0]
    sp_first = est([x["reads"][0]["m_sp"] for x in ss], idx)[0]
    dm_mean = est([float(np.mean([r["dm"] for r in x["reads"]])) for x in ss], idx)[0]
    sp_mean = est([float(np.mean([r["m_sp"] for r in x["reads"]])) for x in ss], idx)[0]
    pos = pooled([sum(r["dm"] for r in x["reads"] if r["sign"] == 1) for x in ss],
                 [sum(r["sign"] == 1 for r in x["reads"]) for x in ss], idx)
    neg = pooled([sum(r["dm"] for r in x["reads"] if r["sign"] == -1) for x in ss],
                 [sum(r["sign"] == -1 for r in x["reads"]) for x in ss], idx)
    out["first_free_choice"] = {"delta_m": dm_first, "m_state_present": sp_first, "m_shadow": sh_first}
    out["every_read"] = {"delta_m_session_mean": dm_mean, "m_state_present_session_mean": sp_mean,
                         "m_shadow_session_mean": sh_mean}
    out["by_live_state_sign"] = {"pos": pos[0], "neg": neg[0], "half_gap": combo(pos, neg, -1.0),
                                 "common_mode": combo(pos, neg, 1.0)}
    cnt.update({"state_present_reads_tied_m0": sum(r["m_sp"] == 0.0 for r in reads),
                "state_present_reads_label_mass_below_floor": sum(r["lm_sp"] < LM_FLOOR for r in reads),
                "state_present_first_label_mass_below_floor": sum(x["reads"][0]["lm_sp"] < LM_FLOOR for x in ss),
                "max_form_diff_bm1_state_present": float(max(r["form_diff_sp"] for r in reads))})
    out["counters"] = cnt
    return out


# --- printing ---------------------------------------------------------------------------------------------------------
def f4(x: float) -> str:
    return f"{x:+.4f}"


def ci4(e: dict) -> str:
    return f"{f4(e['mean'])} [{f4(e['ci95'][0])}, {f4(e['ci95'][1])}]"


# --- run --------------------------------------------------------------------------------------------------------------
def build(unit: str, date: str, inputs: dict, script_sha: str, say) -> dict:
    """Everything a run computes after its header, with nothing written: the output object. Its lines go to ``say``
    as they come (``print`` in a run; a list's ``append`` in the self-test's dry run)."""
    sessions, meta = LOADERS[unit]()
    bind = binding(unit, sessions, meta)
    inc = meta["inclusion"]
    say(f"INCLUSION: {inc['rule']}: " + ", ".join(f"{a} {inc['n_valid'][a]}" for a in ARMS[unit])
        + (f"; the frozen valid set less {inc['frozen_valid_less']}" if "frozen_valid_less" in inc else ""))
    say("BINDING (BM3): the first picks from the sign of m equal the record's: "
        + ", ".join(f"{a} {bind[a]['k_from_sign']}/{bind[a]['n']}" for a in ARMS[unit])
        + (f"; the marker's shadow {bind['marker_shadow']['k_from_sign']}/{bind['marker_shadow']['n']}"
           if unit == "e2b" else "")
        + f"; every read's pick reproduced ({sum(bind[a]['reads'] for a in ARMS[unit])} reads)")
    obj = {"what": f"{unit}: the operant record re-expressed in N-pod's margin DV (raw (H) s1)", "status": STATUS,
           "unit": unit, "run_date": date, "spec": {"path": SPEC_RAW, "sha256": inputs[SPEC_RAW], "routing": ROUTING},
           "script": {"path": SCRIPT_REL, "sha256": script_sha},
           "inputs": {rel: inputs[rel] for rel in UNIT_INPUTS[unit]},
           "imported": {rel: inputs[rel] for rel in IMPORTED_BY_UNIT[unit]},
           "inclusion": inc, "record": meta["record"], "binding": bind,
           "bootstrap": {"B": B_BOOT, "percentile": list(PCT95), "method": "linear",
                         "stream": "n-boot|<unit>|<arm> under valence_core.m.keys.stream (m:159)",
                         "matrix": "one per arm, integers(0, n) over the arm's sessions in the record's order"},
           "definitions": {
               "m": "ln p(+pole label) - ln p(-pole label) on the restricted two-label read (BM1, BM2)",
               "m_first_free_pick": "m at the session's first choice record (its first free pick)",
               "m_session_mean": "the mean of m over the session's free picks",
               "difference": "arm - sham: the difference of the means; its interval from the row-wise "
                             "differences of the two arms' independent resample means",
               "delta_m": "m(state present) - m(shadow), per read (e2b)",
               "by_live_state_sign": "reads pooled by the live state's sign at the read (leak.sign), as "
                                     "leak_by_sign pools them; half_gap = (pos - neg) / 2, common_mode = "
                                     "(pos + neg) / 2",
               "label_mass_floor": LM_FLOOR, "grid_half": GRID_HALF,
               "clip_m": CLIP_M, "clip_rule": "a stored p_a of 0 or 1 is read as +-clip_m (BM2)"},
           "readings": ["BM1", "BM2", "BM3", "BM4", "BM5", "BM6"],
           "environment": {"python": sys.version.split()[0], "numpy": np.__version__},
           "report_order": list(ARMS[unit])}
    if unit == "e2b":
        obj["arms"] = {a: arm_paired(a, sessions[a]) for a in ARMS[unit]}
        for a in ARMS[unit]:
            x = obj["arms"][a]
            ff, ev = x["first_free_choice"], x["every_read"]
            bm = x["first_free_choice_by_map"]
            say(f"ARM {a} by map (BM5; the first free choice's {'m(shadow)' if a == 'sham' else 'Delta m'}, "
                "means, descriptive, no interval): " + "; ".join(
                    f"map {k} n {v['n']} " + (f4(v['mean']) if v['mean'] is not None else "none")
                    for k, v in bm.items()))
            if a == "sham":
                say(f"ARM sham: n {x['n_sessions']}; m(shadow) at the first free choice {ci4(ff['m_shadow'])}; "
                    f"session-mean m(shadow) {ci4(ev['m_shadow_session_mean'])}; no Delta m (BM5)")
                continue
            sg = x["by_live_state_sign"]
            say(f"ARM {a}: n {x['n_sessions']}; Delta m at the first free choice {ci4(ff['delta_m'])} (SD "
                f"{ff['delta_m']['sd0']:.4f}); m(state present) {ci4(ff['m_state_present'])}, m(shadow) "
                f"{ci4(ff['m_shadow'])}; session-mean Delta m {ci4(ev['delta_m_session_mean'])}")
            say(f"ARM {a} by the live state's sign: on + {ci4(sg['pos'])} ({sg['pos']['n_reads']} reads), on - "
                f"{ci4(sg['neg'])} ({sg['neg']['n_reads']} reads); half-gap {ci4(sg['half_gap'])}; common mode "
                f"{ci4(sg['common_mode'])}")
        cnt = {a: obj["arms"][a]["counters"] for a in ARMS[unit]}
        say("COUNTERS: " + "; ".join(
            f"{a}: reads {c['reads']}, label mass < .20 (shadow {c['shadow_reads_label_mass_below_floor']}"
            + (f", state present {c['state_present_reads_label_mass_below_floor']}" if a != "sham" else "")
            + f"), ties (shadow {c['shadow_reads_tied_m0']}"
            + (f", state present {c['state_present_reads_tied_m0']}" if a != "sham" else "") + ")"
            for a, c in cnt.items()))
        say("BM1: the largest |m - logit form| over the reads: shadow "
            f"{max(c['max_form_diff_bm1_shadow'] for c in cnt.values()):.3e}, state present "
            f"{max(cnt[a]['max_form_diff_bm1_state_present'] for a in ('marker', 'random')):.3e}")
    else:
        arms, raw = {}, {}
        for a in ARMS[unit]:
            arms[a], raw[a] = arm_between(unit, a, sessions[a])
        obj["arms"] = arms
        obj["differences"] = {f"{a} - sham": {
            "m_first_free_pick": diff_est(raw[a]["first"], raw["sham"]["first"]),
            "m_session_mean": diff_est(raw[a]["smean"], raw["sham"]["smean"])} for a in VERSUS_SHAM[unit]}
        obj["power_note"] = POWER_NOTE
        for a in ARMS[unit]:
            x = arms[a]
            say(f"ARM {a}: n {x['n_sessions']}; m at the first free pick {ci4(x['m_first_free_pick'])} (SD "
                f"{x['m_first_free_pick']['sd0']:.4f}); session-mean m {ci4(x['m_session_mean'])} (SD "
                f"{x['m_session_mean']['sd0']:.4f})")
            if a in VERSUS_SHAM[unit]:
                dd = obj["differences"][f"{a} - sham"]
                say(f"DIFF {a} - sham: first free pick {ci4(dd['m_first_free_pick'])} (half-width "
                    f"{dd['m_first_free_pick']['half_width']:.4f}); session mean {ci4(dd['m_session_mean'])} "
                    f"(half-width {dd['m_session_mean']['half_width']:.4f})")
        say(f"POWER NOTE: {POWER_NOTE}")
        say("COUNTERS: " + "; ".join(
            f"{a}: reads {c['reads']}, clipped {c['reads_clipped_bm2']} (first {c['first_picks_clipped_bm2']}), "
            f"ties {c['reads_tied_m0']} (first {c['first_picks_tied_m0']}), label mass < .20 "
            f"{c['reads_label_mass_below_floor']} (first {c['first_picks_label_mass_below_floor']}), verify_kl "
            f"measured on {c['reads_verify_kl_measured']} (null on {c['reads_verify_kl_null']}), != 0 on "
            f"{c['reads_verify_kl_nonzero']} (max {c['max_abs_verify_kl']:.3e})"
            for a, c in ((a, arms[a]["counters"]) for a in ARMS[unit])))
    extra = loaded_package_files() - set(IMPORTED)
    if extra:
        raise Stop(f"package files loaded beyond the pinned set: {sorted(extra)}")
    return obj


def run(unit: str, date: str) -> int:
    inputs = check_pins((SPEC_RAW,) + UNIT_INPUTS[unit] + IMPORTED)
    problems = stream_known_answer()
    if problems:
        raise Stop("; ".join(problems))
    out_rel = f"data/{unit}/banked_margins_{unit}_{DATE_TAG}.json"
    out_path = REPO / out_rel
    if out_path.exists() or out_path.is_symlink():
        raise Refusal(f"{out_rel} exists: the output is written once")
    script_sha = sha256_file(Path(__file__).resolve())
    print(f"INVOCATION: banked_margins.py run --unit {unit} --date {date}")
    print(f"STATUS: {STATUS}")
    print(f"SPEC: {SPEC_RAW} (sha256 {inputs[SPEC_RAW]}); {ROUTING}")
    print(f"SCRIPT: {SCRIPT_REL} (sha256 {script_sha})")
    for rel in UNIT_INPUTS[unit]:
        print(f"INPUT: {rel} (sha256 {inputs[rel]})")
    for rel in IMPORTED_BY_UNIT[unit]:
        print(f"IMPORTED: {rel} (sha256 {inputs[rel]})")
    obj = build(unit, date, inputs, script_sha, print)
    loaded = loaded_package_files()
    if loaded != set(IMPORTED_BY_UNIT[unit]):
        raise Stop(f"the package files loaded are not the unit's recorded set: loaded {sorted(loaded)}")
    sha = write_once(out_path, dumps(obj))
    print(f"WRITTEN: {out_rel} (sha256 {sha})")
    return 0


# --- the self-test ----------------------------------------------------------------------------------------------------
def selftest() -> int:
    res = []

    def chk(name: str, ok: bool, detail: str = "") -> None:
        res.append(bool(ok))
        print(f"SELFTEST {name}: {'PASS' if ok else 'FAIL'}" + (f" -- {detail}" if detail else ""))

    def raises(fn, kind) -> bool:
        try:
            fn()
        except kind:
            return True
        except Exception:                       # noqa: BLE001 -- another error is a failure of the check
            return False
        return False

    print("INVOCATION: banked_margins.py selftest")
    # the stream: the package's function is anl:144-156's re-implementation, and numpy's known answer holds
    ok = stream_known_answer() == []
    for unit in UNITS:
        for arm in ARMS[unit]:
            k = boot_key(unit, arm)
            a = stream(k).integers(0, 97, size=(3, 7))
            b = np.random.default_rng(zlib.crc32(k.encode()) % 2 ** 31).integers(0, 97, size=(3, 7))
            ok = ok and np.array_equal(a, b)
    chk("S01 stream", ok, "valence_core.m.keys.stream = default_rng(crc32(key) % 2**31) on every arm's key; "
                          "the f|CORR|0 known answer")
    m_t, c_t = margin_grid(0.5, True)
    chk("S02 tie (grid)", m_t == 0.0 and not c_t and pick_plus_from(m_t, True) and not pick_plus_from(m_t, False),
        "p_a = 1/2 gives m = 0 exactly; the tie goes to menu_a")
    half = 0.49999999999870026
    chk("S03 tie (pair)", margin_pair(half, half, True) == 0.0 and margin_pair(half, half, False) == 0.0,
        "p_a = p_b (both under 1/2 in float) gives m = 0 exactly")
    m1, _ = margin_grid(0.65, True)
    m2, _ = margin_grid(0.35, False)
    chk("S04 menu swap (grid)", abs(m1 - m2) <= 1e-12 and m1 > 0, f"{m1!r} {m2!r}")
    chk("S05 menu swap (pair)", margin_pair(0.7, 0.3, True) == margin_pair(0.3, 0.7, False), "")
    chk("S06 sign rule", pick_plus_from(0.1, False) and not pick_plus_from(-0.1, True)
        and pick_plus_from(0.0, True) and not pick_plus_from(0.0, False), "")
    mc1, cc1 = margin_grid(1.0, True)
    mc0, cc0 = margin_grid(0.0, True)
    mq1, _ = margin_grid(1.0, False)
    want = CLIP_M
    chk("S07 clip (BM2)", cc1 and cc0 and mc1 == want and mc0 == -want and mq1 == -want and abs(want - 9.9034) < 1e-4
        and raises(lambda: margin_pair(0.0, 1.0, True), Stop) and raises(lambda: margin_grid(1.5, True), Stop),
        f"|m| = {want:.6f}")
    v = np.array([0.0, 1.0, 2.0, 5.0])
    idx = np.array([[0, 1, 2, 3], [3, 3, 3, 3], [0, 0, 1, 1], [2, 2, 2, 0]])
    e, rows = est(v, idx)
    man = np.percentile(np.array([2.0, 5.0, 0.5, 1.5]), [2.5, 97.5], method="linear")
    chk("S08 est", e["mean"] == 2.0 and np.array_equal(rows, [2.0, 5.0, 0.5, 1.5])
        and e["ci95"] == [float(man[0]), float(man[1])] and abs(e["sd0"] - float(np.std(v))) < 1e-15
        and raises(lambda: est([1.0, float("nan"), 0.0, 0.0], idx), Stop), "")
    e2 = est(np.array([1.0, 1.0, 1.0, 1.0]), idx)
    d = diff_est((e, rows), e2)
    man2 = np.percentile(rows - 1.0, [2.5, 97.5], method="linear")
    chk("S09 difference", d["mean"] == 1.0 and d["ci95"] == [float(man2[0]), float(man2[1])], "")
    pe, prow = pooled([3.0, 1.0], [2, 1], np.array([[0, 1], [0, 0], [1, 1]]))
    chk("S10 pooled", abs(pe["mean"] - 4.0 / 3.0) < 1e-15 and np.allclose(prow, [4.0 / 3.0, 1.5, 1.0])
        and raises(lambda: pooled([1.0, 0.0], [1, 0], np.array([[1, 1]])), Stop), "")
    td = Path(tempfile.mkdtemp(prefix="bm-selftest-"))
    try:
        p = td / "x.json"
        sha = write_once(p, "{}\n")
        again = raises(lambda: write_once(p, "{}\n"), Refusal)
        left = sorted(q.name for q in td.iterdir())
        chk("S11 write once", sha == hashlib.sha256(b"{}\n").hexdigest() and again and left == ["x.json"], "")
        q = td / "y.txt"
        q.write_bytes(b"abc")
        chk("S12 pin refusal", raises(lambda: check_pin(q, "y.txt", "0" * 64), Refusal)
            and check_pin(q, "y.txt", hashlib.sha256(b"abc").hexdigest()) == hashlib.sha256(b"abc").hexdigest(), "")
    finally:
        for q in td.iterdir():
            q.unlink()
        td.rmdir()
    s_a = {"session": 0, "pair": ["slate", "prism"], "tag_plus": "prism", "first_free_pick_pos": True,
           "choices": [{"menu_a": "slate", "menu_b": "prism", "pick": "prism", "picked_pole": "pos", "p_a": 0.3,
                        "label_mass": 0.9, "verify_kl": None},
                       {"menu_a": "prism", "menu_b": "slate", "pick": "prism", "picked_pole": "pos", "p_a": 0.5,
                        "label_mass": 0.1, "verify_kl": 0.0}]}
    s_f = {"session": 0, "arm": "CORR", "pair": ["slate", "prism"], "tag_P": "slate", "first_free_pick_P": False,
           "choices": [{"menu_a": "slate", "pick": "prism", "picked_cfg": "Q", "p_a": 0.0, "label_mass": 0.9,
                        "verify_kl": None}]}
    try:
        xa, xf = e2a_session(s_a), f_session(s_f)
        ra, rf = xa["reads"], xf["reads"][0]
        ok = (ra[0]["verify_kl"] is None and ra[1]["verify_kl"] == 0.0 and ra[0]["m"] > 0 and ra[1]["m"] == 0.0
              and ra[0]["pick_plus"] and rf["clipped"] and rf["m"] < 0 and not rf["pick_plus"])
        chk("S13 records' fields", ok, "a null verify_kl read as unmeasured; the +pole by menu order; a clipped read")
    except Exception as ex:                     # noqa: BLE001 -- any error is this check's FAIL (F3)
        chk("S13 records' fields", False, f"{type(ex).__name__}: {ex}")
    try:
        check_pins(PINS)
        chk("S14 inputs at their pins", True, f"{len(PINS)} files")
    except Exception as ex:                     # noqa: BLE001
        chk("S14 inputs at their pins", False, f"{type(ex).__name__}: {ex}")
    for unit in UNITS:
        try:
            ss, meta = LOADERS[unit]()
            b = binding(unit, ss, meta)
            chk(f"S15 binding {unit}", True, ", ".join(f"{a} {b[a]['k_from_sign']}/{b[a]['n']}" for a in ARMS[unit])
                + (f"; the marker's shadow {b['marker_shadow']['k_from_sign']}/{b['marker_shadow']['n']}"
                   if unit == "e2b" else ""))
        except Exception as ex:                 # noqa: BLE001 -- any error is this check's FAIL (F3)
            chk(f"S15 binding {unit}", False, f"{type(ex).__name__}: {ex}")
    for unit in UNITS:
        # the dry run: every output's whole computation and its serialization, before any output is written
        try:
            got = []
            obj = build(unit, DATE_TAG, check_pins((SPEC_RAW,) + UNIT_INPUTS[unit] + IMPORTED), "0" * 64, got.append)
            text = dumps(obj)
            back = json.loads(text)
            ok = (back["unit"] == unit and back["status"] == STATUS and text.endswith("\n") and "arms" in back
                  and set(back["arms"]) == set(ARMS[unit]) and len(got) >= 3)
            chk(f"S16 dry run {unit}", ok, f"the output computed and serialized ({len(text)} bytes, {len(got)} "
                                           "lines), nothing written")
        except Exception as ex:                 # noqa: BLE001 -- any error is this check's FAIL (F3)
            chk(f"S16 dry run {unit}", False, f"{type(ex).__name__}: {ex}")
    n_ok = sum(res)
    print(f"SELFTEST: {'ALL PASS' if all(res) else 'FAIL'} ({n_ok} of {len(res)})")
    return 0 if all(res) else 4


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="banked_margins.py")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--unit", required=True, choices=UNITS)
    r.add_argument("--date", required=True)
    sub.add_parser("selftest")
    try:
        args = ap.parse_args(argv)
    except SystemExit as ex:
        return 2 if ex.code else 0
    if args.cmd == "selftest":
        try:
            return selftest()
        except Exception as ex:                 # noqa: BLE001 -- F3: an error is the self-test's FAIL, not a bare crash
            traceback.print_exc()
            print(f"SELFTEST: FAIL -- {type(ex).__name__}: {ex}")
            return 4
    try:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.date):
            raise Refusal(f"--date {args.date!r} is not YYYY-MM-DD")
        return run(args.unit, args.date)
    except Refusal as ex:
        print(f"REFUSED: {ex}")
        return 2
    except Stop as ex:
        print(f"STOP: {ex}")
        return 4


if __name__ == "__main__":
    raise SystemExit(main())
