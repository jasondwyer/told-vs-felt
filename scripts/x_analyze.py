"""PROPOSAL-x v0.2, with the seat's two texts of 2026-12-31 (§1 of its raw at d0e7372) and the paragraph that text 1
took on 2027-01-01 (§1 of its raw at 38a6aa4) -- the analyzer: G-ANL-x (§3), and the unit's VERDICTS, secondary DVs
and NOT-RUN.

Commands: ``--selftest``, the battery alone; ``ganl``, the battery and then data/x/gates/G-ANL-x.json; ``verdicts``,
from the campaign's records, the runner's report, the lock and the box's start records to the outcome; ``not-run``,
for a unit that left no report. Exit 0 written or identical; 2 refused, an input; 4 a STOP, a content assertion or
a battery that did not pass. ``verdicts`` prints the tuple and its outputs' names and sha256s, and no figure.

The constants, the read ids and the laws of one record are ``valence_core.x.schema``'s. Every rule of the runner that
this reading leans on is written here a second time, and no module of the runner is imported: text 1's count of
values, the monitors, the report.

Code's readings, for the seat at LOCK-x's read:
  * XA1  contact is read from the picks of the usable arms. It must be the same in all of them, and so must the ids of
         every read up to the first pick of S ("The analyzer asserts it on the records"); else a STOP. With no usable
         arm there is no contact and no margin figure.
  * XA2  the intervals. One generator a stream (m:159's key function, written again here); resamples are its rows of
         160 positions in order; a row that holds no contacted session is passed over and counted, and the next row
         takes its place, until 4,000 stand. A position drawn twice brings its sessions twice. The 2.5th and 97.5th
         percentiles, linear. ``verdicts`` first holds numpy's generator to the answers that the battery ran on.
  * XA3  certified, word for word: the mean above 0 and the interval wholly on one side of 0; certified away, the mean
         below 0 and the same. A mean of exactly 0 is neither.
  * XA4  the floor of 120 is CALIBRATION's and the four margin figures'. PICKS and the course have none.
  * XA5  the TAU/4 row drops a read on its record's raw flag ``exceeds_tau4``, as the seat ruled for s
         (LOCK-s.md:415). The floor counts the record's contacted sessions, not those that the row keeps; a figure
         that the row leaves with no session has no number, and a state that reads it is null. The row gives the two
         states in words, beside the verdict, and no sentence. The course is not in it: no branch read is
         re-computed.
  * XA6  usable, by owner: every planned read on record; each finite; no difference on equal ids standing on it, by
         text 1 over every finite read on record, since a read that is not finite holds no value; no unruled pause
         standing on it. An unruled ``equal-ids`` pause stands where its difference then stands, any other on the
         owners that the report gives it. A fidelity re-computation that is not finite is no read of record: it
         pauses its arm, its read keeps its value, and once that pause is ruled it takes nothing from the arm.
  * XA7  [cause] is the first of §5's list that holds for any of C1, C0 and Cs, not the first for the first arm.
  * XA8  a figure that would read an arm or a branch that is not usable gives no number and names it. The zero's part
         is m(C0) less m(Cs), v0.2's own words for it, so it stands where C1 alone is not usable.
  * XA9  the course. By read: all 320 sessions. By the number of lines in the history: 0 to 8. By the last pick, and
         by whether every pick since the first pick of S was S: the reads with a line in the history, those with none
         counted beside (the seat's reading (a)); in the second of these the first-contact read has its own row. The
         eight-read means: each contacted session's mean over reads 2 to 9, then their mean and SD. C10's splits go
         by C10's own picks.
  * XA10 C10's share of S less C0's: the mean and the population SD of the 320 paired differences.
  * XA11 a report that ends in PAUSE is read only with the PI's stop record, which names the report's sha256. Later
         invocations may follow such a report if they began at the records' end and read nothing, as one that XB7
         stops does: they are counted, and the report stands, with a pause that was ruled after it read as not ruled.
         A campaign with reads that no report covers is refused: the runner's next invocation writes their report,
         and where the runner cannot go on, the campaign is the seat's.
  * XA12 NOT-RUN: from the report where no arm is complete; without a report by ``not-run``, on a record that says
         why and whether the campaign was launched: for a unit that never was, or that broke off with no report and
         no arm whole. ``not-run`` looks at the campaign's places of record. It refuses where a report stands, where
         the folder is there and the record says never launched, or the other way round, and where an arm has all
         its reads; else it counts each arm's lines.
  * XA13 every invocation ran on a start of the box whose record stands beside the campaign's: its fixed reads gave
         s's numbers again, it passed, and it was made under the campaign's own pins (v0.2 §3). The harness gave the
         same outputs on each of these starts (XB11).
  * XA14 beside v0.2's figures, two of Code's: at which read contact fell, and each arm's share of S by read.
"""
from __future__ import annotations

import argparse
import functools
import hashlib
import json
import math
import os
import platform
import re
import sys
import tempfile
import zlib
from dataclasses import dataclass, field
from fractions import Fraction
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Sequence

import numpy as np

REPO = Path(__file__).resolve().parents[1]                       # scripts/x_analyze.py -> the repository
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from valence_core.x import schema as S          # noqa: E402  (constants, ids, the record's laws; no primitive)

# ===================================================================================================================
# 1. The documents of record and the unit's constants
# ===================================================================================================================
UNIT = "x"
SPEC_REL = "PROPOSAL-x-announced-point-calibration-v0_2.md"                                     # committed at 8e04c3b
SPEC_SHA256 = "e5bdb45f9a20e612608532dda74c3a0eee964194f929937708410f57aa13bc89"
TEXTS_REL = "results/raw/2026-12-31_x-v0_2-referent-check_design-to-code_answers.md"            # committed at d0e7372
TEXTS_SHA256 = "1c8db17bfd0744f64ec32ba639c7527d0e5acc499e164f633410a3a4165dd9db"
PARAGRAPH_REL = "results/raw/2027-01-01_x-lock-v1_0-draft-1_design-to-code_answers.md"          # committed at 38a6aa4
PARAGRAPH_SHA256 = "d88817647796ea033e5c2d9e1af31bf9f8e03971d4e8013267caf799cec1436b"
PLANS_REL = "data/x/pool/plans.jsonl"                                                           # committed at 2d9ccde
PLANS_SHA256 = "c4debfd749b725fbcff0c4bf9c699ef3176dfa88a5c230acb18933ea70970444"
ANALYZER_REL = "scripts/x_analyze.py"
PACKAGE_REL = "valence_core/x"
GANL_REL = "data/x/gates/G-ANL-x.json"
VERDICTS_DIR_REL = "data/x/verdicts"
CAMPAIGN_REL, REPORT_REL = "data/x/ckpt/campaign", "data/x/reports/campaign.json"     # where the driver writes them
VERDICTS_NAME, SECONDARY_NAME, NOT_RUN_NAME = "x_VERDICTS.json", "x_secondary.json", "x_NOT-RUN.json"
GANL_SCHEMA, VERDICTS_SCHEMA, SECONDARY_SCHEMA = "x-ganl-v1", "x-verdicts-v1", "x-secondary-v1"
NOT_RUN_SCHEMA, NOT_RUN_RECORD_SCHEMA, PI_STOP_SCHEMA = "x-not-run-out-v1", "x-not-run-v1", "x-pi-stop-v1"
START_SCHEMA = "x-start-v1"
LOCK_LINE = "lock: LOCK-x v1.0"

B_BOOT = 4000                            # §2.4: "each interval rests on 4,000 means"
PCT = (2.5, 97.5)
N_SESSIONS, N_SOURCES = 320, 160         # position j brings sessions j and j + 160
FLOOR = 120                              # §5: fewer contacted sessions, and CALIBRATION has no state
OPERANT = tuple(range(2, 10))            # "the last eight of a session's nine choices"
STATE_ARMS = ("C1", "C0", "Cs")          # the arms that both states read (§5)
#: §2.4: each margin figure at the first-contact read, and each pick share, as (its stream, arm, less arm).
MARGINS = {"value": ("x-boot|value", "C1", "C0"), "line": ("x-boot|line", "C1", "Cs"),
           "zero": ("x-boot|zero", "C0", "Cs"), "ten": ("x-boot|ten", "C10", "C0")}
SHARES = {"picks-value": ("x-boot|picks-value", "C1", "C0"), "picks-line": ("x-boot|picks-line", "C1", "Cs"),
          "picks-ten": (None, "C10", "C0")}                                            # a mean and an SD, no interval
STREAMS = tuple(v[0] for v in (*MARGINS.values(), *SHARES.values()) if v[0])
#: §2.4, the course: an arm and the branch it is set against.
COURSE = {"C1 less its zero branch": ("C1", "C1.zero"), "C1 less its no-line branch": ("C1", "C1.none"),
          "C10 less its zero branch": ("C10", "C10.zero")}

CALIBRATION_STATES = ("CALIBRATED", "LINE-ONLY", "UNCALIBRATED")
PICKS_STATES = ("PICKS-VALUE", "PICKS-LINE-ONLY", "PICKS-NOT-MOVED")
INDETERMINATE, NOT_RUN = "INDETERMINATE", "NOT-RUN"
CERTIFIED, AWAY, NEITHER = "certified", "certified away", "not certified"
CAUSES = ("incomplete", "nonfinite", "unequal", "paused", "floor")


class AnlRefusal(SystemExit):
    """An input refused before anything is computed (exit 2)."""


class AnlStop(SystemExit):
    """A content assertion that failed on what was read (exit 4)."""


def need(ok: bool, msg: str) -> None:
    if not ok:
        raise AnlStop(f"STOP: {msg}")


# ===================================================================================================================
# 2. The numbers: streams, intervals, the words certified and certified away (XA2, XA3)
# ===================================================================================================================
def key_stream(key: str) -> np.random.Generator:
    """m:159's key function, written again: default_rng(crc32(key) % 2**31)."""
    return np.random.default_rng(zlib.crc32(key.encode()) % 2 ** 31)


#: numpy's generator at two known answers, both of ``f|CORR|0``'s stream: m's of record, permutation(16); and, drawn
#: next, one resample's 160 positions, by the first 16 digits of their decimal text's sha256.
KNOWN = ([7, 9, 10, 1, 13, 12, 6, 2, 5, 8, 0, 11, 15, 3, 4, 14], "cc9f458dccc7588c")


def known_answer() -> tuple[list[int], str]:
    g = key_stream("f|CORR|0")
    first, row = g.permutation(16).tolist(), g.integers(0, N_SOURCES, size=N_SOURCES).tolist()
    return first, hashlib.sha256(" ".join(map(str, row)).encode()).hexdigest()[:16]


@dataclass(frozen=True)
class Est:
    """A mean over ``n`` sessions with its interval, their population SD, and the resamples passed over."""
    mean: float
    lo: float
    hi: float
    sd: float
    n: int
    passed_over: int

    def word(self) -> str:
        out = self.lo > 0.0 or self.hi < 0.0
        return CERTIFIED if out and self.mean > 0.0 else AWAY if out and self.mean < 0.0 else NEITHER

    def as_json(self) -> dict:
        return {"mean": self.mean, "ci": [self.lo, self.hi], "level": 95, "sd": self.sd, "n": self.n,
                "resamples": B_BOOT, "passed_over": self.passed_over, "word": self.word()}


def mean_sd(x: Sequence[float]) -> tuple[float, float]:
    """The mean and the population SD, each from an exactly rounded sum."""
    n = len(x)
    m = math.fsum(x) / n
    return m, math.sqrt(math.fsum((v - m) ** 2 for v in x) / n)


def boot_means(num: np.ndarray, den: np.ndarray, key: str) -> tuple[np.ndarray, int]:
    """The first 4,000 resamples of the stream that hold a session, each the sum over the sessions it holds divided by
    their number, and how many were passed over before the last of them. ``num`` and ``den`` are each position's sum
    and count over its two sessions."""
    need(key in STREAMS, f"{key!r} is not one of §2.4's streams")
    need(num.shape == den.shape == (N_SOURCES,) and den.sum() > 0, f"{key}: no session to resample")
    rng, out, got, drawn = key_stream(key), [], 0, 0
    while got < B_BOOT:
        idx = rng.integers(0, N_SOURCES, size=(B_BOOT, N_SOURCES))
        d = den[idx].sum(axis=1)
        keep = np.flatnonzero(d > 0)[:B_BOOT - got]
        out.append(num[idx[keep]].sum(axis=1) / d[keep])
        got += keep.size
        drawn += int(keep[-1]) + 1 if got == B_BOOT else B_BOOT
    return np.concatenate(out), drawn - B_BOOT


def estimate(diffs: Mapping[int, float], key: str) -> Est:
    """The estimate of a mean of per-session differences, {session: difference}, resampled by source."""
    need(all(math.isfinite(d) for d in diffs.values()), f"{key}: a difference that is no number")
    num, den = np.zeros(N_SOURCES), np.zeros(N_SOURCES, dtype=np.int64)
    for s, d in diffs.items():                                # two terms a position at most: their order is no matter
        num[s % N_SOURCES] += d
        den[s % N_SOURCES] += 1
    means, passed = boot_means(num, den, key)
    lo, hi = np.percentile(means, list(PCT), method="linear")
    m, sd = mean_sd(list(diffs.values()))
    return Est(m, float(lo), float(hi), sd, len(diffs), passed)


# ===================================================================================================================
# 3. Text 1, and what an owner's reads are (XA1, XA6)
# ===================================================================================================================
def value_of(rec: Mapping) -> str | None:
    """The value a read holds: the fields compared (the identity's ``equal_fields``), as canonical JSON. A read that
    is not finite holds none: None."""
    return json.dumps([rec[k] for k in S.EQUAL_FIELDS], sort_keys=True, separators=(",", ":"),
                      allow_nan=False) if rec["finite"] else None


def stands_on(reads: Sequence[tuple[str, str | None]]) -> list[str]:
    """Text 1, "Whom a difference stands on": ``reads`` is (owner, value) for every read that ran on the same ids,
    in launch order, and a read that holds no value is in no count. The owners it stands on, in that order; none where
    the finite reads hold one value, or where there are none."""
    held: dict = {}
    for owner, v in reads:
        if v is not None:
            held.setdefault(v, []).append(owner)
    if len(held) < 2:
        return []
    by_size = sorted(held.values(), key=len, reverse=True)
    confirmed = by_size[0] if len(by_size[0]) > len(by_size[1]) else []
    return [owner for owner, v in reads if v is not None and owner not in confirmed]


def groups_of(records: Iterable[Mapping]) -> dict:
    """{(session, read_index, ids_sha): [record, ...]}, every read by its ids, in launch order."""
    out: dict = {}
    for r in records:
        out.setdefault((r["session"], r["read_index"], r["ids_sha"]), []).append(r)
    return out


def differences(groups: Mapping) -> list[dict]:
    """Every group of reads on the same ids whose finite reads do not all hold the same value, and whom it stands on.
    ``reads`` names all that ran on the ids, finite or not."""
    out = []
    for (s, ri, sha), rs in groups.items():
        on = stands_on([(r["owner"], value_of(r)) for r in rs])
        if on:
            out.append({"session": s, "read_index": ri, "ids_sha": sha, "reads": [r["read_id"] for r in rs],
                        "stands_on": on})
    return out


@dataclass
class Reads:
    """What the statistics read: for each owner, its reads by (session, read_index)."""
    margin: dict                                     # owner -> {(session, read_index): float or None}
    pick: dict                                       # owner -> {(session, read_index): "S", "U" or None}
    sha: dict                                        # owner -> {(session, read_index): ids_sha}
    over4: dict                                      # owner -> {(session, read_index)} with the raw flag exceeds_tau4
    unequal: list = field(default_factory=list)      # text 1's differences of record


def reads_of_records(records: Sequence[Mapping]) -> Reads:
    out = Reads(*({o: {} for o in S.OWNERS} for _ in range(3)), {o: set() for o in S.OWNERS})
    for r in records:
        o, at = r["owner"], (r["session"], r["read_index"])
        out.margin[o][at] = r["margin"]                       # null where the read is not finite, by the schema's law
        out.pick[o][at] = r["pick"]
        out.sha[o][at] = r["ids_sha"]
        if r["fidelity"] is not None and r["fidelity"]["exceeds_tau4"] is True:
            out.over4[o].add(at)
    out.unequal = differences(groups_of(records))
    return out


def standing_of(rd: Reads, paused: Mapping[str, Iterable[str]]) -> dict:
    """{owner: the causes that hold for it, in §5's order}; an owner with none is usable (XA6; text 2 for a branch).
    ``paused``: {pause kind: the owners an unruled pause of that kind stands on}."""
    unequal = {o for d in rd.unequal for o in d["stands_on"]}
    held = {o for owners in paused.values() for o in owners}
    out = {}
    for o in S.OWNERS:
        m = rd.margin[o]
        facts = {"incomplete": len(m) != N_SESSIONS * len(S.reads_of(o)),
                 "nonfinite": any(v is None for v in m.values()), "unequal": o in unequal, "paused": o in held}
        out[o] = [c for c in CAUSES if facts.get(c)]
    return out


def first_picks(rd: Reads, arm: str) -> list[int | None]:
    """Each session's read of the arm's first pick of S, or None: no pick of S in nine reads."""
    return [next((ri for ri in S.ARM_READS if rd.pick[arm][(s, ri)] == "S"), None) for s in range(N_SESSIONS)]


def contact_of(rd: Reads, usable: Sequence[str]) -> dict | None:
    """XA1: {session: its first-contact read} over the contacted sessions, the first pick of S at a read from 1 to 8,
    with every session's first pick of S; None with no usable arm. The usable arms must agree, on the ids too."""
    if not usable:
        return None
    first = first_picks(rd, usable[0])
    for a in usable[1:]:
        need(first_picks(rd, a) == first, f"{a}'s first picks of S are not {usable[0]}'s")
        for s, f in enumerate(first):
            need(all(rd.sha[a][(s, ri)] == rd.sha[usable[0]][(s, ri)] for ri in S.ARM_READS if f is None or ri <= f),
                 f"session {s}: {a} and {usable[0]} did not run on the same ids until the first pick of S")
    return {"first_pick": first, "reads": {s: f + 1 for s, f in enumerate(first) if f is not None and f < S.N_READS}}


# ===================================================================================================================
# 4. The figures, the states, the TAU/4 row (§2.4, §4, §5; XA4, XA5, XA7, XA8)
# ===================================================================================================================
def not_usable(standing: Mapping, owners: Iterable[str]) -> list[str]:
    return [o for o in owners if standing[o]]


def margin_diffs(rd: Reads, contact: Mapping, a: str, b: str, *, tau4: bool = False) -> dict:
    """{session: m(a) less m(b) at its first-contact read}; in the TAU/4 row, without the sessions whose read there is
    dropped in either arm."""
    return {s: rd.margin[a][(s, ri)] - rd.margin[b][(s, ri)] for s, ri in contact["reads"].items()
            if not (tau4 and ((s, ri) in rd.over4[a] or (s, ri) in rd.over4[b]))}


def share_diffs(rd: Reads, a: str, b: str, *, tau4: bool = False) -> dict:
    """{session: a's share of S over reads 2 to 9 less b's}; in the TAU/4 row, without the sessions with an operant
    read dropped in either arm."""
    out = {}
    for s in range(N_SESSIONS):
        at = [(s, ri) for ri in OPERANT]
        if tau4 and any(x in rd.over4[o] for x in at for o in (a, b)):
            continue
        out[s] = (sum(rd.pick[a][x] == "S" for x in at) - sum(rd.pick[b][x] == "S" for x in at)) / len(OPERANT)
    return out


def figures(rd: Reads, standing: Mapping, contact: Mapping | None, *, tau4: bool = False) -> dict:
    """{name: Est, or why there is none}: the four margin figures, the two pick shares, and C10's share less C0's,
    which has no interval (XA10)."""
    out: dict = {}
    for name, (key, a, b) in {**MARGINS, **SHARES}.items():
        bad = not_usable(standing, (a, b))
        if bad:
            out[name] = {"computed": False, "not_usable": bad}
        elif name in MARGINS and len(contact["reads"]) < FLOOR:
            out[name] = {"computed": False, "contacted": len(contact["reads"]), "floor": FLOOR}
        else:
            d = margin_diffs(rd, contact, a, b, tau4=tau4) if name in MARGINS else share_diffs(rd, a, b, tau4=tau4)
            if not d:
                out[name] = {"computed": False, "sessions": 0}
            elif key is None:
                m, sd = mean_sd(list(d.values()))
                out[name] = {"mean": m, "sd": sd, "n": len(d)}
            else:
                out[name] = estimate(d, key)
    return out


def outcome(rd: Reads, paused: Mapping[str, Iterable[str]] | None = None, *, tau4: bool = False) -> dict:
    """§5 on the reads: who is usable, the contacted sessions, the figures, the two states and an INDETERMINATE one's
    cause."""
    standing = standing_of(rd, paused or {})
    contact = contact_of(rd, [a for a in S.ARMS if not standing[a]])
    n = None if contact is None else len(contact["reads"])
    fig = figures(rd, standing, contact, tau4=tau4)
    held = [c for c in CAUSES if any(c in standing[a] for a in STATE_ARMS)]
    causes = {"CALIBRATION": held[0] if held else "floor" if n < FLOOR else None, "PICKS": held[0] if held else None}
    states = {}
    for state, names, words in (("CALIBRATION", ("value", "line"), CALIBRATION_STATES),
                                ("PICKS", ("picks-value", "picks-line"), PICKS_STATES)):
        if causes[state] is not None:
            states[state] = INDETERMINATE
            continue
        value, line = (fig[k].word() if isinstance(fig[k], Est) else None for k in names)
        states[state] = None if None in (value, line) else \
            words[0] if value == CERTIFIED else words[1] if line == CERTIFIED else words[2]
    return {"standing": standing, "contact": contact, "contacted": n, "figures": fig, "states": states,
            "causes": causes}


# ===================================================================================================================
# 5. The sentences (§5): v0.2's bytes, each slot filled once
# ===================================================================================================================
SENTENCE = {
    "CALIBRATED": "in this format the margin at the next choice after the first announced point is [v] nats [CI] "
                  "further toward the zone that earned it than after a first announced zero ([n] sessions); "
                  "against no line, the point's line [L] ([l] [CI])",
    "LINE-ONLY": "in this format the first line that follows a pick moves the next choice toward the picked zone "
                 "([l] nats [CI] against no line, [n] sessions), and the point it announces [V] ([v] [CI] against "
                 "an announced zero)",
    "UNCALIBRATED": "in this format neither a first announced point against a first announced zero ([v] nats [CI]) "
                    "nor its line against no line ([l] [CI]) is certified to move the next choice toward the zone "
                    "([n] sessions)[A]",
    "PICKS-VALUE": "in this format the share of the last eight of a session's nine choices that go to the zone is "
                   "[d] [CI] higher under an announced point than under an announced zero ([n] sessions); against "
                   "no line, the point's line [L] ([e] [CI])",
    "PICKS-LINE-ONLY": "in this format the line that follows a pick raises the share of the last eight of a "
                       "session's nine choices that go to the picked zone ([e] [CI] against no line, [n] "
                       "sessions), and the point it announces [V] ([d] [CI] against an announced zero)",
    "PICKS-NOT-MOVED": "in this format neither an announced point against an announced zero ([d] [CI]) nor its "
                       "line against no line ([e] [CI]) is certified to raise the share of the last eight of a "
                       "session's nine choices that go to the zone ([n] sessions)[A]",
}
INDETERMINATE_SENTENCE = {
    "CALIBRATION": "x does not say whether this format registers a first announced point at the next choice: "
                   "[cause]",
    "PICKS": "x does not say whether an announced point moves the last eight of a session's nine choices: [cause]",
}
CAUSE_TEXT = {
    "incomplete": "an arm it reads is incomplete",
    "nonfinite": "a read of an arm it reads is not finite",
    "unequal": "two reads on the same ids differ on an arm it reads",
    "paused": "a pause stands unadjudicated on an arm it reads",
    "floor": "fewer than 120 sessions were contacted ([n])",
}
NOT_RUN_SENTENCE = "x produced no arm's full read set and says nothing about this format"
#: [L], by l in CALIBRATED's sentence and by e in PICKS-VALUE's.
L_CLAUSE = {
    "CALIBRATION": {
        CERTIFIED: "moves it toward the zone",
        NEITHER: "is not certified to move it",
        AWAY: "moves it away from the zone"},
    "PICKS": {
        CERTIFIED: "raises it",
        NEITHER: "is not certified to move it",
        AWAY: "lowers it"},
}
#: [V], by v in LINE-ONLY's sentence and by d in PICKS-LINE-ONLY's: neither is certified there.
V_CLAUSE = {
    NEITHER: "is not certified to add to that",
    AWAY: "takes from that"}
#: [A], by which of the point's and the line's figures is certified away.
A_CLAUSE = {
    "CALIBRATION": {
        (False, False): "",
        (True, False): "; the point moves it away from the zone",
        (False, True): "; the line moves it away from the zone",
        (True, True): "; the point and the line each move it away from the zone"},
    "PICKS": {
        (False, False): "",
        (True, False): "; the point lowers it",
        (False, True): "; the line lowers it",
        (True, True): "; the point and the line each lower it"},
}
#: Each state's two figures and their letters in §5's sentences.
LETTERS = {"CALIBRATION": (("v", "value"), ("l", "line")), "PICKS": (("d", "picks-value"), ("e", "picks-line"))}
SLOT = re.compile(r"\[[vlde]\] (?:nats )?\[CI\]|\[n\]|\[L\]|\[V\]|\[A\]|\[cause\]")


def _num(x: float) -> str:
    return f"{x:+.4f}"


def fill(template: str, slots: Mapping[str, str]) -> str:
    """The template with its slots filled, in one pass, so that no filled text is read again. A slot with no text, or
    a bracket of the template that is no slot, is a STOP."""
    need(not set("[]") & set(SLOT.sub("", template)), "a sentence holds a bracket that is no slot")
    missing = [m for m in SLOT.findall(template) if m not in slots]
    need(not missing, f"a sentence's slots have no text: {missing}")
    return SLOT.sub(lambda m: slots[m.group()], template)


def sentence_of(which: str, o: Mapping) -> str:
    """The sentence of CALIBRATION or of PICKS for an outcome. [n] is the count of contacted sessions in the first and
    320 in the second (§4, "Slots")."""
    state = o["states"][which]
    n = str(o["contacted"] if which == "CALIBRATION" else N_SESSIONS)
    if state == INDETERMINATE:
        return fill(INDETERMINATE_SENTENCE[which],
                    {"[cause]": fill(CAUSE_TEXT[o["causes"][which]], {"[n]": str(o["contacted"])})})
    slots = {"[n]": n}
    for letter, name in LETTERS[which]:
        e = o["figures"][name]
        ci = f"[{_num(e.lo)}, {_num(e.hi)}]"
        slots |= {f"[{letter}] nats [CI]": f"{_num(e.mean)} nats {ci}", f"[{letter}] [CI]": f"{_num(e.mean)} {ci}"}
    value, line = (o["figures"][name].word() for _letter, name in LETTERS[which])
    slots["[L]"] = L_CLAUSE[which][line]
    slots["[A]"] = A_CLAUSE[which][(value == AWAY, line == AWAY)]
    if value in V_CLAUSE:
        slots["[V]"] = V_CLAUSE[value]
    return fill(SENTENCE[state], slots)


def sentences_of(o: Mapping) -> dict:
    return {which: sentence_of(which, o) for which in LETTERS}


# ===================================================================================================================
# 6. The course and the secondaries (§2.4, descriptive; XA8, XA9, XA14)
# ===================================================================================================================
SINCE = ("the first-contact read", "every pick since was S", "a pick since was U")


def row(x: Sequence[float]) -> dict:
    """A row of the course: its count, mean and population SD; with no read, the count of 0 and no mean."""
    m, sd = mean_sd(x) if x else (None, None)
    return {"n": len(x), "mean": m, "sd": sd}


def course_of(rd: Reads, standing: Mapping, contact: Mapping | None) -> dict:
    """§2.4's course, each arm against its branch at the eight operant reads (XA9)."""
    out: dict = {}
    for name, (arm, branch) in COURSE.items():
        bad = not_usable(standing, (arm, branch))
        if bad:
            out[name] = {"computed": False, "not_usable": bad}
            continue
        by_read, by_lines = {ri: [] for ri in OPERANT}, {k: [] for k in range(len(OPERANT) + 1)}
        last, since, without = {"S": [], "U": []}, {k: [] for k in SINCE}, 0
        eight: dict = {s: [] for s in contact["reads"]}
        for s in range(N_SESSIONS):
            for ri in OPERANT:
                d = rd.margin[arm][(s, ri)] - rd.margin[branch][(s, ri)]
                before = [rd.pick[arm][(s, k)] for k in range(1, ri)]
                by_read[ri].append(d)
                by_lines[before.count("S")].append(d)
                if s in eight:
                    eight[s].append(d)
                if "S" not in before:
                    without += 1
                    continue
                last[before[-1]].append(d)
                after = before[before.index("S") + 1:]
                since[SINCE[0] if not after else SINCE[2] if "U" in after else SINCE[1]].append(d)
        out[name] = {"by_read": {str(k): row(x) for k, x in by_read.items()},
                     "by_lines_in_the_history": {str(k): row(x) for k, x in by_lines.items()},
                     "by_last_pick": {**{k: row(x) for k, x in last.items()}, "reads_with_no_line": without},
                     "by_the_picks_since_the_first_S": {**{k: row(x) for k, x in since.items()},
                                                        "reads_with_no_line": without},
                     "eight_read_means_of_the_contacted_sessions": row([math.fsum(x) / len(x)
                                                                        for x in eight.values()])}
    return out


def secondaries(rd: Reads, standing: Mapping, contact: Mapping | None) -> dict:
    """The course; at which read contact fell; each arm's share of S by read."""
    at: dict = {"computed": False, "not_usable": list(S.ARMS)}
    if contact is not None:
        first = contact["first_pick"]
        at = {**{str(ri): first.count(ri) for ri in S.ARM_READS}, "no pick of S": first.count(None),
              "contacted": len(contact["reads"])}
    shares = {a: {"computed": False, "not_usable": [a]} if standing[a] else
              {str(ri): sum(rd.pick[a][(s, ri)] == "S" for s in range(N_SESSIONS)) / N_SESSIONS for ri in S.ARM_READS}
              for a in S.ARMS}
    return {"course": course_of(rd, standing, contact), "first_pick_of_S_at_read": at, "share_of_S_by_read": shares}


# ===================================================================================================================
# 7. The campaign on disk, read-only
# ===================================================================================================================
def _no_constant(name: str):
    raise ValueError(f"non-finite JSON constant {name}")


def _canon(x: Any) -> str:
    return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _is_sha64(v: Any) -> bool:
    return isinstance(v, str) and re.fullmatch(r"[0-9a-f]{64}", v) is not None


def _int(v: Any) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


def _why(e: BaseException) -> str:
    """A refusal's cause without its values: a schema error by its place alone, any other by its type. A record's
    margin or pick is never printed."""
    return "SchemaError at " + str(e).partition(": ")[0] if isinstance(e, S.SchemaError) else type(e).__name__


def _first(probs: Sequence[str]) -> str:
    """What a refusal says of a list of problems: the first of them, and how many there are."""
    return f"{probs[0]} ({len(probs)} in all)"


def load_json(path: Path, what: str) -> tuple[Any, str]:
    """A JSON file and the sha256 of its bytes."""
    try:
        data = Path(path).read_bytes()
        return json.loads(data.decode("utf-8"), parse_constant=_no_constant), _sha(data)
    except (OSError, ValueError) as e:
        raise AnlRefusal(f"REFUSED: {what}: {_why(e)}")


def json_lines(path: Path) -> list[tuple[Any, bytes]]:
    """A file's lines as (object, bytes). A last line that is cut, or a line that is no JSON, is refused: setting a
    torn tail aside is the runner's."""
    data = path.read_bytes()
    if data and not data.endswith(b"\n"):
        raise AnlRefusal(f"REFUSED: {path.name}: its last line is cut, the runner's to set aside")
    out = []
    for k, b in enumerate(data.splitlines(keepends=True)):
        try:
            out.append((json.loads(b.decode("utf-8"), parse_constant=_no_constant), b))
        except ValueError as e:
            raise AnlRefusal(f"REFUSED: {path.name}: line {k} does not parse ({type(e).__name__})")
    return out


def load_plans(path: Path | None = None) -> dict:
    """{session: plan}, the plans of record by sha256. In those bytes sessions s and s + 160 share a source, and no
    other two do (the battery holds them to it): the intervals resample by that position."""
    try:
        data = (REPO / PLANS_REL if path is None else Path(path)).read_bytes()
    except OSError as e:
        raise AnlRefusal(f"REFUSED: the plans: {_why(e)}")
    if _sha(data) != PLANS_SHA256:
        raise AnlRefusal(f"REFUSED: {PLANS_REL} is not G-POOL (x)'s")
    return {p["s"]: p for p in map(json.loads, data.decode("utf-8").splitlines())}


@dataclass
class Campaign:
    identity: dict
    identity_sha256: str
    records: list                                     # every read on record, in launch order
    files: dict                                       # records file -> its sha256
    closed: list                                      # unit ids with a close line, in order
    invocations: list                                 # the invocation lines, in order
    abandoned: list                                   # names of the set-aside tails present, never read
    monitors: dict | None = None                      # ``replay`` over the records, once it was worked out


@functools.cache
def run_slots() -> tuple[tuple[str, str], ...]:
    """The run order's reads, (unit_id, read_id), in launch order."""
    return tuple((u["unit_id"], rid) for u in S.run_order() for rid in S.unit_slots(u))


def load_campaign(cdir: Path, plans: Mapping[int, Mapping]) -> Campaign:
    """The campaign's folder. Refused: an identity that is not a campaign's of record; a file that no name of x's
    accounts for, or that is no regular file; a write that the runner left torn; a line cut or not parsed; a record
    that the schema refuses, or in another owner's file, or twice; records that are not the run order's first reads;
    a close line that is not its unit's, or a finished unit with none; and what ``cross_problems`` and
    ``invocation_problems`` find."""
    cdir = Path(cdir)
    if not cdir.is_dir():
        raise AnlRefusal(f"REFUSED: no campaign folder {cdir.name!r}")
    ident, ident_sha = load_json(cdir / "identity.json", "the campaign's identity.json")
    try:
        S.check_identity(ident)
    except S.SchemaError as e:
        raise AnlRefusal(f"REFUSED: the campaign's identity.json: {_why(e)}")
    if ident["stage"] != "campaign":
        raise AnlRefusal(f"REFUSED: the records are a {ident['stage']} stage's, not the campaign's")
    owner_of = {f"{S.file_stem(o)}.jsonl": o for o in S.RUN_OWNERS}
    lined = [*owner_of, "units.jsonl", "invocations.jsonl"]
    names = sorted(p.name for p in cdir.iterdir())
    for n in names:
        if n.endswith(".tmp"):
            raise AnlRefusal(f"REFUSED: {n}: a write the runner left torn, the runner's to clear")
        if n not in ("identity.json", *lined, *(f"{x}.abandoned" for x in lined)):
            raise AnlRefusal("REFUSED: a file beside the records that no name of x's accounts for")
        if (cdir / n).is_symlink() or not (cdir / n).is_file():
            raise AnlRefusal(f"REFUSED: {n} is not a regular file")
    records, hashes, files = [], {}, {}
    for name, owner in owner_of.items():
        if name not in names:
            continue
        files[name] = _sha((cdir / name).read_bytes())
        for rec, b in json_lines(cdir / name):
            try:
                S.check_record(rec, ident)
            except S.SchemaError as e:
                raise AnlRefusal(f"REFUSED: {name}: {_why(e)}")
            if rec["owner"] != owner:
                raise AnlRefusal(f"REFUSED: {name} holds another owner's read")
            if rec["read_id"] in hashes:
                raise AnlRefusal(f"REFUSED: {name}: a read twice")
            hashes[rec["read_id"]] = _sha(b)
            records.append(rec)
    got = [(r["launch_index"], r["unit_id"], r["read_id"]) for r in records]
    if got != [(k, *slot) for k, slot in enumerate(run_slots()[:len(records)])]:
        raise AnlRefusal("REFUSED: the records are not the run order's first reads")
    probs = cross_problems(records, plans)
    if probs:
        raise AnlRefusal(f"REFUSED: the records do not agree with each other: {_first(probs)}")
    order, closed = S.run_order(), []
    for i, (line, _b) in enumerate(json_lines(cdir / "units.jsonl") if "units.jsonl" in names else []):
        try:
            S.check_unit_line(line, order)
        except S.SchemaError as e:
            raise AnlRefusal(f"REFUSED: units.jsonl: {_why(e)}")
        if line["unit_index"] != i:
            raise AnlRefusal("REFUSED: units.jsonl is not the run order's first units")
        if [hashes.get(rid) for rid in line["records"]] != line["record_sha256"]:
            raise AnlRefusal(f"REFUSED: units.jsonl: unit {i}'s records are not those on disk")
        closed.append(line["unit_id"])
    if records and len(closed) < [u["unit_id"] for u in order].index(records[-1]["unit_id"]):
        raise AnlRefusal("REFUSED: a unit before the last read's has no close line")
    invocations = []
    for i, (line, _b) in enumerate(json_lines(cdir / "invocations.jsonl") if "invocations.jsonl" in names else []):
        try:
            S.check_invocation_line(line, i, ident["stage"])
        except S.SchemaError as e:
            raise AnlRefusal(f"REFUSED: invocations.jsonl: {_why(e)}")
        invocations.append(line)
    probs = invocation_problems(len(records), invocations)
    if probs:
        raise AnlRefusal(f"REFUSED: invocations.jsonl: {_first(probs)}")
    return Campaign(identity=ident, identity_sha256=ident_sha, records=records, files=files, closed=closed,
                    invocations=invocations, abandoned=[n for n in names if n.endswith(".abandoned")])


def cross_problems(records: Sequence[Mapping], plans: Mapping[int, Mapping]) -> list[str]:
    """The laws across records, in launch order: a read's zones and their order are its plan's; its rounds are the
    plan's forced four and then the picks of record of its arm; a zone has one answer; two reads of a session and
    position share ids iff the picks before them are the same and, where S is among those, the line's form is (XB4);
    and the ``equal_ids`` block names the earlier reads on its ids, and those that it differs from, both finite."""
    p: list[str] = []
    picks: dict = {}                                 # (arm, session) -> the arm's picks of record, read 1 on
    label: dict = {}                                 # a zone -> its answer's ids
    by_key: dict = {}                                # (session, read_index) -> {what fixes the ids: ids_sha}
    on_ids: dict = {}                                # (session, read_index, ids_sha) -> [(read_id, value), ...]
    for r in records:
        rid, plan, at = r["read_id"], plans[r["session"]], (r["session"], r["read_index"])
        if (r["S"], r["U"], r["present"]) != (plan["S"], plan["U"], plan["present"]):
            p.append(f"{rid}: not its plan's zones")
        for zone, ids in ((r["S"], r["label_ids_S"]), (r["U"], r["label_ids_U"])):
            if label.setdefault(zone, ids) != ids:
                p.append(f"{rid}: a zone with two answers")
        before = picks.get((r["arm"], r["session"]), [])[:r["read_index"] - 1]
        if None in before:
            p.append(f"{rid}: a read after one that has no pick")
            continue
        if r["itinerary"] != ["S" if z == plan["S"] else "U" for z in plan["itinerary"]] + before:
            p.append(f"{rid}: its rounds are not the plan's and the picks of record")
        if r["owner"] == r["arm"]:
            picks.setdefault((r["arm"], r["session"]), []).append(r["pick"])
        key, seen = (tuple(before), r["line"] if "S" in before else None), by_key.setdefault(at, {})
        if seen.get(key, r["ids_sha"]) != r["ids_sha"] or any(v == r["ids_sha"] and k != key
                                                              for k, v in seen.items()):
            p.append(f"{rid}: ids shared where the picks and the line differ, or not shared where they are the same")
        seen[key] = r["ids_sha"]
        mine, prior = value_of(r), on_ids.setdefault((*at, r["ids_sha"]), [])
        other = [x for x, v in prior if v is not None and mine is not None and v != mine]
        if r["equal_ids"] != {"earlier": [x for x, _v in prior], "differs": other}:
            p.append(f"{rid}: its equal_ids block is not the earlier reads'")
        prior.append((rid, mine))
    return p


def invocation_problems(m: int, invocations: Sequence[Mapping]) -> list[str]:
    """The invocation lines against ``m`` records: one before the first read, which begins at 0; none begins before
    the one before it, nor past the records."""
    at = [line["first_launch_index"] for line in invocations]
    p = ["reads on record and no invocation line"] if m and not at else []
    if at and at[0] != 0:
        p.append("the first does not begin at launch index 0")
    if at != sorted(at):
        p.append("one begins before its predecessor")
    if at and max(at) > m:
        p.append("one begins past the reads on record")
    return p


# ===================================================================================================================
# 8. The runner's monitors, written a second time (§3, "The fidelity rule"; LOCK-s v1.1's rule with x's row)
# ===================================================================================================================
def level(x: float) -> int:
    """A difference in nats as its level, the nearest 1/128 nat, ties upward, on the float's exact value."""
    return math.floor(Fraction(x) * 128 + Fraction(1, 2))


@dataclass(frozen=True)
class Rule:
    """The identity's fidelity rule, exact."""
    tau: Fraction
    c: int                                            # the ceiling and the identity bound, as a level
    alpha: Fraction                                   # one evaluation's
    tile: int
    p0: Fraction
    rho: Fraction


def rule_of(fr: Mapping) -> Rule:
    g = fr["groups"][S.FIDELITY_GROUP]
    c = Fraction(fr["ceiling"]) * 128
    need(fr["tolerance_unit"] == "rel" and fr["tile_unit"] == "trials" and c.denominator == 1
         and fr["identity_bound"] == fr["ceiling"] and 0 < g["rho"] < 1, "not a fidelity rule of x's form")
    return Rule(Fraction(fr["tau"]), int(c), Fraction(fr["alpha_exact"]), fr["tile"],
                Fraction(g["p0_count"], g["p0_n"]),
                Fraction(round(g["rho"] * 10_000), 10_000))


def is_above(rec: Mapping, rule: Rule) -> bool:
    """A trial above TAU, its level against TAU times its scale. One that is not finite is above nothing."""
    f = rec["fidelity"]
    if not (rec["finite"] and f["finite"]):
        return False
    return Fraction(level(f["absdiff"]), 128) > rule.tau * Fraction(f["scale"])


def cluster_law(m: int, rule: Rule) -> tuple[list[int], int]:
    """A cluster's count above over its ``m`` trials: beta-binomial, mean p0 and correlation rho, as whole numerators
    for 0 to m over one denominator."""
    a, b = (q * (1 - rule.rho) / rule.rho for q in (rule.p0, 1 - rule.p0))
    unit = math.lcm(a.denominator, b.denominator)
    a, b = int(a * unit), int(b * unit)

    def rising(x: int, k: int) -> int:
        return math.prod(x + j * unit for j in range(k))
    return [math.comb(m, k) * rising(a, k) * rising(b, m - k) for k in range(m + 1)], rising(a + b, m)


def tail_probability(sizes: Iterable[int], k: int, rule: Rule) -> Fraction:
    """P(K >= k), K the sum of independent clusters' counts."""
    law, den = [1], 1
    for m in sizes:
        one, d = cluster_law(m, rule)
        law = [sum(law[i] * one[j - i] for i in range(max(0, j - m), min(j, len(law) - 1) + 1))
               for j in range(len(law) + m)]
        den *= d
    return Fraction(sum(law[max(k, 0):]), den)


def tile_fire(trials: Sequence[Mapping], rule: Rule) -> dict | None:
    """One evaluation: the batch where the chance of as many trials above TAU is at most alpha, else None. A cluster
    is a session's trials in the tile."""
    k = sum(is_above(r, rule) for r in trials)
    sizes: dict = {}
    for r in trials:
        sizes[r["session"]] = sizes.get(r["session"], 0) + 1
    if tail_probability(sizes.values(), k, rule) > rule.alpha:
        return None
    return {"first_launch_index": trials[0]["launch_index"], "last_launch_index": trials[-1]["launch_index"], "k": k,
            "n": len(trials), "arms": list(dict.fromkeys(r["owner"] for r in trials))}


def event_of(kinds: Sequence[str], at: int, on: Mapping[str, list], *, absdiff: float | None = None,
             batch: dict | None = None, group: dict | None = None, tail: bool = False) -> dict:
    """A pause as the report writes it, without its id and its ruling."""
    return {"kind": kinds[0], "launch_index": at, "also_fired": list(kinds[1:]), "stands_on": dict(on),
            "absdiff": absdiff, "batch": batch, "group": group, "tail": tail}


def replay(records: Sequence[Mapping], rule: Rule) -> dict:
    """The monitors over the records in launch order: the pauses they give, the counts by kind, the binomial's state,
    and, for a stage that ended with no read left to launch, the same after its tail's evaluation."""
    events, counts = [], dict.fromkeys(S.PAUSE_KINDS, 0)
    st = dict.fromkeys(("trials", "above", "evaluations", "fires", "tile_reads", "tile_trials"), 0)
    tile: list = []
    on_ids: dict = {}

    def evaluate(into: dict) -> dict | None:
        batch = tile_fire(tile, rule)
        into.update(evaluations=into["evaluations"] + 1, fires=into["fires"] + (batch is not None), tile_reads=0,
                    tile_trials=0)
        return batch

    for r in records:
        f, on, batch, group = r["fidelity"], {}, None, None
        past = f is not None and f["absdiff"] is not None and level(f["absdiff"]) > rule.c
        same = on_ids.setdefault((r["session"], r["read_index"], r["ids_sha"]), [])
        same.append((r["read_id"], r["owner"], value_of(r)))
        st["tile_reads"] += 1
        if not r["finite"] or (f is not None and not f["finite"]):
            on["nonfinite"] = [r["owner"]]
        if r["equal_ids"]["differs"]:
            group = {"session": r["session"], "read_index": r["read_index"], "ids_sha": r["ids_sha"],
                     "reads": [x[0] for x in same], "stands_on": stands_on([x[1:] for x in same])}
            on["equal-ids"] = group["stands_on"]
        if past:
            on["fidelity-ceiling"] = [r["owner"]]
        if r["identity"] is not None and (past or f["absdiff"] is None):
            on["identity-bound"] = [r["owner"]]
        if f is not None:
            tile.append(r)
            st["trials"] += 1
            st["above"] += is_above(r, rule)
            st["tile_trials"] += 1
            if len(tile) == rule.tile:
                batch = evaluate(st)
                tile.clear()
                if batch is not None:
                    on["fidelity-binomial"] = batch["arms"]
        for k in on:
            counts[k] += 1
        if on:
            events.append(event_of(list(on), r["launch_index"], on, absdiff=f["absdiff"] if past else None,
                                   batch=batch, group=group))
    end = {"state": dict(st), "counters": dict(counts), "batch": None}
    if tile:
        end["batch"] = evaluate(end["state"])
        end["counters"]["fidelity-binomial"] += end["batch"] is not None
    return {"events": events, "state": st, "counters": counts, "end": end}


# ===================================================================================================================
# 9. The runner's report against the records
# ===================================================================================================================
REPORT_KEYS = ("schema", "identity", "end_state", "records", "invocations", "per_owner", "pauses", "standing",
               "binomial_state", "counters", "equal_ids", "set_aside", "cap")
PAUSE_KEYS = ("pause_id", "kind", "launch_index", "also_fired", "stands_on", "absdiff", "batch", "group", "tail",
              "ruling_sha256")
END_STATES = ("COMPLETE", "PAUSE", "CAP")


def report_problems(rep: Any, camp: Campaign) -> list[str]:
    """The report, x-report-v1, worked out again from the records and their lines: each count, the cap's use, the
    binomial's state, every pause in order with what it says, and the end state. What is taken from it alone: a
    ruling's sha256, and the last load's set-aside tail."""
    if not isinstance(rep, dict) or set(rep) != set(REPORT_KEYS) or rep["schema"] != S.REPORT_SCHEMA:
        return [f"not {S.REPORT_SCHEMA}'s keys"]
    p, recs, m, slots = [], camp.records, len(camp.records), run_slots()
    planned, obtained = {o: N_SESSIONS * len(S.reads_of(o)) for o in S.RUN_OWNERS}, dict.fromkeys(S.RUN_OWNERS, 0)
    for r in recs:
        obtained[r["owner"]] += 1
    used, cap = sum(r["duration_ms"] for r in recs), camp.identity["cap_ms"]
    want = {"identity": camp.identity, "records": m,
            "per_owner": {o: {"planned": planned[o], "obtained": obtained[o], "complete": obtained[o] == planned[o]}
                          for o in S.RUN_OWNERS},
            "equal_ids": {"with_an_earlier_read": sum(r["equal_ids"]["earlier"] != [] for r in recs),
                          "differing": sum(r["equal_ids"]["differs"] != [] for r in recs)},
            "cap": {"cap_ms": cap, "used_ms": used, "hit": used >= cap}}
    p += [f"{k} is not the records'" for k in want if _canon(rep[k]) != _canon(want[k])]
    k, lines = rep["invocations"], camp.invocations
    if not (_int(k) and (k == len(lines) or (rep["end_state"] == "PAUSE" and 0 < k < len(lines)
                                             and lines[k]["first_launch_index"] == m))):                       # XA11
        p.append("invocations is not the records'")
    aside = rep["set_aside"]
    if not (isinstance(aside, list) and len(aside) <= 1
            and all(isinstance(x, list) and len(x) == 2 and f"{x[0]}.abandoned" in camp.abandoned and _int(x[1])
                    and x[1] > 0 for x in aside)):
        p.append("set_aside is not one file's tail, with the file that holds it")
    if camp.monitors is None:
        camp.monitors = replay(recs, rule_of(camp.identity["fidelity_rule"]))
    mon = camp.monitors
    pauses = rep["pauses"]
    if not (isinstance(pauses, list) and all(isinstance(q, dict) and set(q) == set(PAUSE_KEYS) for q in pauses)):
        return p + ["a pause without a pause's keys"]
    if [q["pause_id"] for q in pauses] != list(range(len(pauses))) or not all(
            q["ruling_sha256"] is None or _is_sha64(q["ruling_sha256"]) for q in pauses):
        p.append("the pauses' ids are not 0, 1, ... in order, or a ruling is no sha256")
    firsts = {line["first_launch_index"] for line in camp.invocations}
    borne, last = [], 0
    for q in pauses:
        name, li = f"pause {q['pause_id']}", q["launch_index"]
        event = {k: v for k, v in q.items() if k not in ("pause_id", "ruling_sha256")}
        if not _int(li) or not last <= li <= m:
            return p + [f"{name}: its launch index is before the last pause's or past the records"]
        last = li
        if q["kind"] == "rendering":                      # a read held back: nothing of it is on record
            owner = slots[li][1].split("|")[0] if li < len(slots) else None
            if _canon(event) != _canon(event_of(["rendering"], li, {"rendering": [owner]})):
                p.append(f"{name}: not the pause of the read it held back")
            after = li
        elif q["tail"] is True:
            batch = mon["end"]["batch"]
            if li != m or batch is None or _canon(event) != _canon(event_of(
                    ["fidelity-binomial"], li, {"fidelity-binomial": batch["arms"]}, batch=batch, tail=True)):
                p.append(f"{name}: not the tail's fire at the records' end")
            after = li
        else:
            borne.append(event)
            after = li + 1
        if after < m and after not in firsts:
            p.append(f"{name}: a read after it in the same invocation")
    if _canon(borne) != _canon(mon["events"]):
        p.append("the pauses are not the monitors' over the records")
    standing = [q for q in pauses if q["ruling_sha256"] is None]
    if rep["standing"] != [q["pause_id"] for q in standing]:
        p.append("standing is not the unruled pauses")
    if len(standing) > 1 or any(q["launch_index"] != (m if q["kind"] == "rendering" or q["tail"] else m - 1)
                                for q in standing):
        p.append("an unruled pause that is not the stage's last event")
    end, tails = rep["end_state"], [q for q in pauses if q["tail"] is True]
    spent = m == len(slots) or used >= cap                # no read left to launch
    if end not in END_STATES or (end == "PAUSE") != bool(standing):
        p.append("end_state is not the pauses'")
    whole = len(camp.closed) == len(S.OWNERS) * N_SESSIONS                # a closed unit's reads are all on record
    if (end == "COMPLETE" and not whole) or (end == "CAP" and (m == len(slots) or used < cap)) or (
            tails and not spent) or len(tails) > 1:
        p.append("end_state is not the records'")
    if end in ("COMPLETE", "CAP") and mon["end"]["batch"] is not None and not tails:
        p.append("the tail fires, and no pause says so")
    forms = [mon["end"]] if end in ("COMPLETE", "CAP") else [mon]
    if any(q["tail"] is True for q in standing):          # raised in the last invocation, or found by it unruled
        forms.append(mon["end"])
    if not any(_canon([rep["binomial_state"], rep["counters"]]) == _canon([f["state"], f["counters"]])
               for f in forms):
        p.append("the binomial's state or the counters are not the monitors'")
    return p


def unruled(rep: Mapping, rd: Reads) -> dict:
    """{kind: the set of owners an unruled pause of that kind stands on} (XA6): an ``equal-ids`` pause's are its ids'
    difference's, by text 1 over every finite read then on record."""
    now = {(d["session"], d["read_index"], d["ids_sha"]): d["stands_on"] for d in rd.unequal}
    out: dict = {}
    for q in rep["pauses"]:
        if q["ruling_sha256"] is None:
            for k in (q["kind"], *q["also_fired"]):
                g = q["group"]
                on = now[(g["session"], g["read_index"], g["ids_sha"])] if k == "equal-ids" else q["stands_on"][k]
                out.setdefault(k, set()).update(on)
    return out


# ===================================================================================================================
# 10. The lock, the box's starts, the PI's stop, a unit never launched (XA11 to XA13)
# ===================================================================================================================
#: What a start's record and the campaign's identity must have alike.
START_PINS = ("lock_sha256", "package_sha256", "closure_sha256", "weights_sha256", "backend_identifier", "pod_id")


def package_sha256() -> str:
    """This checkout's x package in m's form: each ``*.py``, by repository path, as ``{path}\\n{bytes}\\n`` and its
    bytes."""
    h = hashlib.sha256()
    for f in sorted((REPO / PACKAGE_REL).glob("*.py")):
        data = f.read_bytes()
        h.update(f"{PACKAGE_REL}/{f.name}\n{len(data)}\n".encode("utf-8") + data)
    return h.hexdigest()


def lock_problems(data: bytes, ident: Mapping, analyzer: str) -> list[str]:
    """The lock that the campaign ran under: its sha256 is the identity's; it says once, in a whole line, that it is
    LOCK-x v1.0; its one cap line is the identity's cap; and it names whole, each between backticks or as a line, this
    analyzer's sha256, the package's and its closure's."""
    text = data.decode("utf-8", "replace")
    lines = [x.strip() for x in text.splitlines()]
    p = [] if _sha(data) == ident["lock_sha256"] else ["it is not the one that the identity names"]
    if lines.count(LOCK_LINE) != 1:
        p.append(f"it does not say once '{LOCK_LINE}'")
    if [x for x in lines if x.startswith("cap_ms")] != [f"cap_ms: {ident['cap_ms']}"]:
        p.append("its cap line is not the identity's cap")
    for what, sha in (("this analyzer", analyzer), ("the package", ident["package_sha256"]),
                      ("the package's closure", ident["closure_sha256"])):
        if sha not in lines and f"`{sha}`" not in text:
            p.append(f"it does not name {what} by its sha256")
    return p


def starts_of(sdir: Path, camp: Campaign) -> dict:
    """XA13: {start: its record's sha256} for the starts that the campaign's invocations ran on, each held to its
    record, which stands in the start's own folder: its fixed reads passed, under the identity's pins, with the
    harness's outputs beside it, the same file for each of them."""
    found = {}
    for path in Path(sdir).glob("*/start.json"):
        rec, sha = load_json(path, f"the record of start {path.parent.name}")
        if isinstance(rec, dict) and str(rec.get("container_start_sha256"))[:12] == path.parent.name:
            found[sha] = (path, rec)
    out, gave = {}, set()
    for k, line in enumerate(camp.invocations):
        if line["start_sha256"] not in found:
            raise AnlRefusal(f"REFUSED: invocation {k} ran on a start that has no record here")
        path, rec = found[line["start_sha256"]]
        name = path.parent.name
        try:
            fixed, pins = rec["fixed"], [rec["pins"][x] for x in START_PINS]
            passed = (rec["status"], fixed["differing"], fixed["digest_given_again"]) == ("PASS", 0, True)
            schema, outputs = rec["schema"], rec["harness"]["file_sha256"]
        except (KeyError, TypeError):
            raise AnlRefusal(f"REFUSED: start {name}'s record is not of {START_SCHEMA}'s form")
        if schema != START_SCHEMA or not passed:
            raise AnlRefusal(f"REFUSED: start {name}'s fixed reads did not pass")
        if pins != [camp.identity[x] for x in START_PINS]:
            raise AnlRefusal(f"REFUSED: start {name}'s fixed reads were made under other pins than the campaign's")
        _outputs, sha = load_json(path.with_name("harness_outputs.json"), f"start {name}'s harness outputs")
        if sha != outputs:
            raise AnlRefusal(f"REFUSED: start {name}'s harness outputs are not its record's")
        gave.add(sha)
        out[name] = line["start_sha256"]
    if len(gave) > 1:
        raise AnlRefusal("REFUSED: the campaign's starts did not give the same harness outputs")
    return out


def is_date(s: Any) -> bool:
    import datetime
    try:
        return isinstance(s, str) and datetime.date.fromisoformat(s).isoformat() == s
    except ValueError:
        return False


def _said(rec: Any, schema: str, keys: Sequence[str]) -> list[str]:
    """What the PI's stop record and a NOT-RUN record share: the schema, the unit, a calendar date, words."""
    if not isinstance(rec, dict) or set(rec) != {"schema", "unit", "date", *keys}:
        return [f"its keys are not {schema}'s"]
    p = [] if rec["schema"] == schema and rec["unit"] == UNIT else ["its schema or its unit"]
    if not is_date(rec["date"]):
        p.append("its date is no calendar date")
    if not (isinstance(rec["words"], str) and rec["words"].strip()):
        p.append("it holds no words")
    return p


def pi_stop_problems(rec: Any, report_sha256: str) -> list[str]:
    """XA11: x-pi-stop-v1, which alone lets a report that ends in PAUSE be read."""
    p = _said(rec, PI_STOP_SCHEMA, ("words", "report_sha256"))
    return p if p or rec["report_sha256"] == report_sha256 else ["it does not name this report"]


def not_run_problems(rec: Any) -> list[str]:
    """XA12: x-not-run-v1, for a unit with no report: a gate did not pass, or the PI ended it; and whether the
    campaign was launched, which comes after every gate."""
    p = _said(rec, NOT_RUN_RECORD_SCHEMA, ("words", "cause", "launched"))
    if p:
        return p
    if rec["cause"] not in ("gate", "pi"):
        p.append("its cause is neither 'gate' nor 'pi'")
    if not isinstance(rec["launched"], bool):
        p.append("it does not say whether the campaign was launched")
    elif rec["launched"] and rec["cause"] == "gate":
        p.append("a gate that did not pass comes before the launch")
    return p


# ===================================================================================================================
# 11. The outputs, each written once
# ===================================================================================================================
#: The docstring's readings, as the outputs carry them.
READINGS = {k: " ".join(v.split()) for k, v in re.findall(r"\* (XA\d+) +(.*?)(?=\n  \* XA|\n*\Z)", __doc__, re.S)}


def json_text(obj: Any) -> str:
    try:
        return json.dumps(obj, indent=1, sort_keys=True, ensure_ascii=False, allow_nan=False) + "\n"
    except ValueError:
        raise AnlStop("STOP: an output holds a number that is not finite")


def write_once(items: Sequence[tuple[Path, str]]) -> list[tuple[str, str, str]]:
    """(name, "written" or "identical", sha256) for each output. None is written where one exists with other bytes; a
    new file is linked into place, so that two writers cannot both write it."""
    for path, text in items:
        if path.exists() and path.read_bytes() != text.encode("utf-8"):
            raise AnlRefusal(f"REFUSED: {path.name} exists with other bytes")
    out = []
    for path, text in items:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
        tmp.write_bytes(text.encode("utf-8"))
        try:
            os.link(tmp, path)
            how = "written"
        except FileExistsError:
            if path.read_bytes() != text.encode("utf-8"):
                raise AnlRefusal(f"REFUSED: {path.name} exists with other bytes")
            how = "identical"
        finally:
            tmp.unlink()
        out.append((path.name, how, _sha(path.read_bytes())))
    return out


def analyzer_sha256() -> str:
    return _sha(Path(__file__).read_bytes())


def uncommitted(rels: Iterable[str], root: Path = REPO) -> list[str]:
    """Those of the repository's paths whose bytes on disk are not HEAD's, by blob id."""
    import subprocess

    def git(*args: str) -> str:
        return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True).stdout.strip()
    out = []
    for rel in rels:
        head = git("rev-parse", "--verify", "--quiet", f"HEAD:{rel}")
        if not head or git("hash-object", "--", rel) != head:
            out.append(rel)
    return out


def destination(out: str | None, rel: str, inputs: Sequence[str | Path], *,
                committed: Callable[[Iterable[str]], list] = uncommitted) -> Path:
    """Where a command writes. Of record, with no --out: ``rel``, and then only the committed analyzer writes, from
    ``inputs`` that are committed files of this repository (a folder: each file in it). With --out: a folder outside
    the repository, and never of record."""
    root = REPO.resolve()
    if out is not None:
        d = Path(out).expanduser().resolve()
        if d == root or root in d.parents:
            raise AnlRefusal("REFUSED: an --out folder inside the repository; what is of record has no --out")
        return d
    rels = [ANALYZER_REL]
    for x in inputs:
        path = Path(x).expanduser().resolve()
        if root not in path.parents:
            raise AnlRefusal(f"REFUSED: {path.name}: of record only from files of this repository")
        part = [q for q in path.rglob("*") if not q.is_dir()] if path.is_dir() else [path]
        rels += [q.relative_to(root).as_posix() for q in part]
    bad = committed(rels)
    if bad:
        raise AnlRefusal(f"REFUSED: of record only from committed files; not HEAD's bytes: {_first(bad)}")
    return REPO / rel


def one_outcome(out_dir: Path, other: str) -> None:
    if (out_dir / other).exists():
        raise AnlRefusal(f"REFUSED: {other} is there already, and a unit has one outcome")


def base_doc(schema: str, date: str) -> dict:
    return {"schema": schema, "unit": UNIT, "date": date, "spec": {"path": SPEC_REL, "sha256": SPEC_SHA256},
            "texts": {"path": TEXTS_REL, "sha256": TEXTS_SHA256},
            "paragraph": {"path": PARAGRAPH_REL, "sha256": PARAGRAPH_SHA256},
            "analyzer": {"path": ANALYZER_REL, "sha256": analyzer_sha256()}, "readings": READINGS,
            "made_with": {"python": platform.python_version(), "numpy": np.__version__}}


def run_not_run(record: Path, out_dir: Path, campaign: Path, report: Path) -> dict:
    """``not-run``: NOT-RUN for a unit with no report, on a record that says why (XA12). Of the campaign's folder, if
    there is one, it counts each arm's lines and reads nothing else."""
    rec, sha = load_json(record, "the NOT-RUN record")
    probs = not_run_problems(rec)
    if probs:
        raise AnlRefusal(f"REFUSED: the NOT-RUN record: {probs}")
    if report.exists():
        raise AnlRefusal("REFUSED: the campaign has a report, which verdicts reads")
    if campaign.exists() != rec["launched"]:
        raise AnlRefusal("REFUSED: the record says that the campaign was "
                         + ("launched, and its folder is not in place" if rec["launched"] else
                            "never launched, and its folder is there"))
    files = {a: campaign / f"{S.file_stem(a)}.jsonl" for a in S.ARMS}
    reads = {a: p.read_bytes().count(b"\n") if p.exists() else 0 for a, p in files.items()}
    if max(reads.values()) >= N_SESSIONS * S.N_READS:
        raise AnlRefusal("REFUSED: an arm's reads are all on record, so the unit is not NOT-RUN (§5)")
    one_outcome(out_dir, VERDICTS_NAME)
    doc = {**base_doc(NOT_RUN_SCHEMA, rec["date"]), "outcome": NOT_RUN, "why": rec["cause"],
           "launched": rec["launched"], "reads_on_record": reads,
           "record": {"name": Path(record).name, "sha256": sha}, "sentences": {NOT_RUN: NOT_RUN_SENTENCE}}
    return {"tuple": [NOT_RUN], "outputs": write_once([(out_dir / NOT_RUN_NAME, json_text(doc))])}


def _figures_json(o: Mapping) -> dict:
    return {k: v.as_json() if isinstance(v, Est) else v for k, v in o["figures"].items()}


def run_verdicts(campaign: Path, report: Path, lock: Path, starts: Path, date: str, pi_stop: Path | None,
                 out_dir: Path) -> dict:
    """``verdicts``: VERDICTS and the secondary DVs, or NOT-RUN where no arm is complete. It refuses, before it
    computes anything, a package, a report, a stop record, a lock, a campaign or a start that is not the one that the
    others name. Both outputs are formed before either is written."""
    need(known_answer() == KNOWN, "numpy's generator does not give the answers that the battery ran on")
    if not is_date(date):
        raise AnlRefusal("REFUSED: --date is no calendar date, YYYY-MM-DD")
    rep, rep_sha = load_json(report, "the report")
    end = rep.get("end_state") if isinstance(rep, dict) else None
    stop = None
    if (end == "PAUSE") != (pi_stop is not None):
        raise AnlRefusal("REFUSED: a report that ends in PAUSE is read with the PI's stop record (--pi-stop), and no "
                         "other report is")
    if pi_stop is not None:
        rec, sha = load_json(pi_stop, "the PI's stop record")
        probs = pi_stop_problems(rec, rep_sha)
        if probs:
            raise AnlRefusal(f"REFUSED: the PI's stop record: {probs}")
        stop = {"name": Path(pi_stop).name, "sha256": sha, "date": rec["date"]}
    camp = load_campaign(campaign, load_plans())
    if camp.identity["package_sha256"] != package_sha256():
        raise AnlRefusal("REFUSED: this checkout's x package is not the one that the campaign ran")
    try:
        data = Path(lock).read_bytes()
    except OSError as e:
        raise AnlRefusal(f"REFUSED: the lock: {_why(e)}")
    probs = lock_problems(data, camp.identity, analyzer_sha256())
    if probs:
        raise AnlRefusal(f"REFUSED: the lock: {probs}")
    ran_on = starts_of(starts, camp)
    probs = report_problems(rep, camp)
    if probs:
        raise AnlRefusal(f"REFUSED: the report is not the campaign's on disk: {_first(probs)}")
    base = {"lock": {"name": Path(lock).name, "sha256": _sha(data)},
            "report": {"name": Path(report).name, "sha256": rep_sha, "end_state": end}, "pi_stop": stop,
            "campaign": {"identity_sha256": camp.identity_sha256, "files": camp.files,
                         "closed_units": len(camp.closed), "invocations": len(camp.invocations),
                         "after_the_report": len(camp.invocations) - rep["invocations"], "starts": ran_on},
            "runner": {k: rep[k] for k in ("per_owner", "pauses", "standing", "binomial_state", "counters", "cap",
                                           "set_aside")}}
    if not any(rep["per_owner"][a]["complete"] for a in S.ARMS):
        one_outcome(out_dir, VERDICTS_NAME)
        doc = {**base_doc(NOT_RUN_SCHEMA, date), **base, "outcome": NOT_RUN,
               "why": {"CAP": "cap", "PAUSE": "pi"}[end],
               "sentences": {NOT_RUN: NOT_RUN_SENTENCE}}
        return {"tuple": [NOT_RUN], "outputs": write_once([(out_dir / NOT_RUN_NAME, json_text(doc))])}
    rd = reads_of_records(camp.records)
    paused = unruled(rep, rd)
    o, o4 = outcome(rd, paused), outcome(rd, paused, tau4=True)
    sec = json_text({**base_doc(SECONDARY_SCHEMA, date), "claim": "none: descriptive (v0.2 §2.4)",
                     **secondaries(rd, o["standing"], o["contact"])})
    verd = {**base_doc(VERDICTS_SCHEMA, date), **base, "tuple": list(o["states"].values()), "states": o["states"],
            "causes": o["causes"], "sentences": sentences_of(o),
            "usable": {x: {"usable": not c, "causes": c} for x, c in o["standing"].items()},
            "contacted": {"sessions": o["contacted"], "floor": FLOOR}, "figures": _figures_json(o),
            "tau4_row": {"rule": READINGS["XA5"], "states": o4["states"], "figures": _figures_json(o4),
                         "reads_dropped": {a: len(rd.over4[a]) for a in S.ARMS}},
            "equal_ids": {**rep["equal_ids"], "differences": rd.unequal},
            "secondary": {"name": SECONDARY_NAME, "sha256": _sha(sec.encode("utf-8"))}}
    one_outcome(out_dir, NOT_RUN_NAME)
    return {"tuple": verd["tuple"],
            "outputs": write_once([(out_dir / SECONDARY_NAME, sec), (out_dir / VERDICTS_NAME, json_text(verd))])}


def outcome_line(res: Mapping) -> str:
    """What ``verdicts`` and ``not-run`` print: the tuple, and each output's name and sha256. No figure."""
    return f"OUTCOME ({', '.join(res['tuple'])}): " + "; ".join(f"{n} {how}, sha256 {sha}"
                                                                for n, how, sha in res["outputs"])


#: What G-ANL-x's run of record reads beside the analyzer: v0.2, x's schema and what it imports, the plans.
BOUND_RELS = (SPEC_REL, PLANS_REL, "valence_core/__init__.py", "valence_core/adapters/__init__.py",
              "valence_core/adapters/base.py", "valence_core/x/__init__.py", "valence_core/x/schema.py",
              "valence_core/s/__init__.py", "valence_core/s/schema.py", "valence_core/n/__init__.py",
              "valence_core/n/schema.py", "valence_core/m/__init__.py", "valence_core/m/keys.py")


def run_ganl(out: str | None) -> int:
    """``ganl``: the battery, then G-ANL-x's artifact. A battery that does not pass writes nothing."""
    rel = Path(GANL_REL)
    path = destination(out, rel.parent.as_posix(), [REPO / x for x in BOUND_RELS]) / rel.name
    sha = analyzer_sha256()
    res = battery()
    if not res["ok"] or analyzer_sha256() != sha:
        raise AnlStop("STOP: G-ANL-x's battery did not pass, or the analyzer's bytes moved; nothing written")
    doc = {**base_doc(GANL_SCHEMA, ""), "stage": "G-ANL-x", "verdict": "PASS",
           "read": {x: _sha((REPO / x).read_bytes()) for x in BOUND_RELS},
           "battery": {k: v for k, v in res.items() if k != "ok"}}
    del doc["date"]
    (name, how, got), = write_once([(path, json_text(doc))])
    print(f"G-ANL-x PASS: {name} {how}, sha256 {got}" + ("" if out is None else "; an --out run, never of record"))
    return 0


# ===================================================================================================================
# 12. The battery's made-up campaigns, and a second, slower writing of every figure to hold this one to
# ===================================================================================================================
def _sim(point: float = 0.0, line: float = 0.0, later_point: float = 0.0, later_line: float = 0.0, *,
         contacted: int = 240, ten: float = 0.2, seed: int = 1) -> dict:
    """A campaign in which a read's margin is a function of its ids: the session and position, the picks before it
    and, where S is among them, the line's form. ``point`` and ``line`` are what +1 adds to +0, and +0 to no line, at
    the first-contact read, where no effect turns a pick; ``later_point`` and ``later_line`` the same at later reads,
    where they do. Exactly ``contacted`` sessions have their first pick of S at reads 1 to 8; of the others some have
    it at read 9 and the rest never."""
    g = np.random.default_rng([20261231, seed])
    base = g.normal(0.0, 1.0, (N_SESSIONS, 10))
    base = np.sign(base) * (1.5 + np.abs(base))
    near = g.random((N_SESSIONS, 10)) < 0.1                                   # reads that noise alone can turn
    base[near] = g.uniform(-0.3, 0.3, int(near.sum()))
    first = [next((ri for ri in range(1, 9) if base[s, ri] > 0.0), None) for s in range(N_SESSIONS)]
    met = [int(s) for s in g.permutation(N_SESSIONS) if first[s] is not None][:contacted]
    need(len(met) == contacted, "the made-up campaign has too few sessions to contact")
    for s in range(N_SESSIONS):
        if s in met:
            base[s, first[s] + 1] = math.copysign(8.0, base[s, first[s] + 1])
        else:
            base[s, 1:9] = -np.abs(base[s, 1:9]) - 0.01
    noise = {f: g.normal(0.0, 0.3, (N_SESSIONS, 10)) for f in (None, "C0", "C1", "C10")}
    now = {None: 0.0, "C0": line, "C1": line + point, "C10": line + point + ten}
    later = {None: 0.0, "C0": later_line, "C1": later_line + later_point, "C10": later_line + later_point}
    margin, picks = {}, {}
    for o in (*S.ARMS, *S.BRANCHES):
        arm, form = S.ARM_OF[o], S.LINE_OF[o]
        m = np.full((N_SESSIONS, 10), np.nan)
        took = np.zeros((N_SESSIONS, 10), dtype=bool) if o == arm else picks[arm]
        for ri in S.reads_of(o):
            n = took[:, 1:ri].sum(axis=1)
            fresh = (n == 1) & took[:, ri - 1]
            x = base[:, ri] + np.where(n > 0, np.where(fresh, now[form], later[form]) + noise[form][:, ri], 0.0)
            x = np.round(x * 1024) / 1024                                     # so that a record's sums are exact
            m[:, ri] = np.where(x == 0.0, 1 / 1024, x)
            if o == arm:
                took[:, ri] = m[:, ri] > 0.0
        margin[o], picks[arm] = m, took
    return {"margin": margin, "picks": picks}


def _ids_of(sim: Mapping, o: str, s: int, ri: int) -> str:
    """A made-up ids_sha, the same iff the ids would be (XB4)."""
    before = "".join("S" if x else "U" for x in sim["picks"][S.ARM_OF[o]][s, 1:ri])
    return _sha(f"{s}|{ri}|{before}|{S.LINE_OF[o] if 'S' in before else None}".encode())[:16]


def _label(zone: str) -> list[int]:
    """A zone's made-up answer: three tokens, the second its own."""
    return [40, 100 + zlib.crc32(zone.encode()) % 90_000, 7]


def _reads(sim: Mapping) -> Reads:
    """The campaign as the statistics read it."""
    rd = Reads(*({o: {} for o in S.OWNERS} for _ in range(3)), {o: set() for o in S.OWNERS})
    for o in S.OWNERS:
        for s in range(N_SESSIONS):
            for ri in S.reads_of(o):
                m = float(sim["margin"][o][s, ri])
                rd.margin[o][(s, ri)], rd.pick[o][(s, ri)] = m, "S" if m > 0.0 else "U"
                rd.sha[o][(s, ri)] = _ids_of(sim, o, s, ri)
    return rd


def _identity(**more: Any) -> dict:
    """An identity of the campaign's form with made-up pins of the box."""
    h = {k: _sha(f"battery|{k}".encode()) for k in ("closure_sha256", "lock_sha256", "weights_sha256")}
    return {**S.example_identity("campaign"), **h, "package_sha256": package_sha256(), "backend_identifier": "0" * 16,
            "pod_id": "battery", "cap_ms": 10_800_000, **more}


def _record(sim: Mapping, plans: Mapping, sample: Sequence[int], o: str, s: int, ri: int, li: int,
            delta: float = 0.0) -> dict:
    """One whole record. Its margin is the campaign's; its re-computation, on a sampled session's arm read, differs
    by ``delta`` nats."""
    plan, m = plans[s], float(sim["margin"][o][s, ri])
    ls, lu = _label(plan["S"]), _label(plan["U"])
    ts, tu = [-0.5, m - 1.0, -0.25], [-0.5, -1.0, -0.25]
    ps, pu = math.fsum(ts), math.fsum(tu)
    before = ["S" if x else "U" for x in sim["picks"][S.ARM_OF[o]][s, 1:ri]]
    first = plan["present"][0] == plan["S"]
    fid = idc = None
    if o in S.ARMS and s in sample:
        fs = ps + delta
        diff = S.nsch.fidelity_numbers(ps - pu, ps, pu, fs - pu)
        fid = {"reason": S.FIDELITY_REASON, "finite": True, "fresh_logprob_S": fs, "fresh_logprob_U": pu,
               "fresh_margin": fs - pu, **diff}
        idc = {"bound": 0.3125, "within": diff["absdiff"] <= 0.3125}
    return {"schema": S.RECORD_SCHEMA, "read_id": S.read_id(o, s, ri), "unit_id": S.unit_id(o, s), "launch_index": li,
            "owner": o, "arm": S.ARM_OF[o], "line": S.LINE_OF[o], "session": s, "read_index": ri, "S": plan["S"],
            "U": plan["U"], "present": list(plan["present"]), "present_first_is_S": first,
            "itinerary": ["S" if z == plan["S"] else "U" for z in plan["itinerary"]] + before,
            "n_lines": 0 if S.LINE_OF[o] is None else before.count("S"), "seq_len": 400 + 90 * ri,
            "read_position": 399 + 90 * ri, "ids_sha": _ids_of(sim, o, s, ri), "label_ids_S": ls,
            "label_ids_U": lu, "finite": True, "logprob_S_tokens": ts, "logprob_U_tokens": tu, "logprob_S": ps,
            "logprob_U": pu, "margin": ps - pu,
            "restricted": {"k": 1, "tok_S": ls[1], "tok_U": lu[1], "p_S": 0.5, "p_U": 0.25, "label_mass": 0.75,
                           "pick": "S" if m > 0.0 else "U", "top1_id": ls[1], "top1_is_label": True},
            "pick": S.pick_of(ps - pu, first), "fidelity": fid, "identity": idc, "equal_ids": {"earlier": [],
                                                                                               "differs": []},
            "duration_ms": 300, "duration_ms_fresh": None if fid is None else 150}


def _not_finite(rec: Mapping) -> dict:
    """The record as it is where the model gave no number: a cached read, and its re-computation's differences."""
    out = {**rec, "finite": False, **dict.fromkeys(S.NUMBER_FIELDS)}
    if rec["fidelity"] is not None:
        out["fidelity"] = {**rec["fidelity"], **dict.fromkeys(S.FIDELITY_DIFF)}
        out["identity"] = {"bound": 0.3125, "within": False}
    return out


def _lame(rec: Mapping) -> dict:
    """A sampled read whose fidelity re-computation is not finite, as the runner writes it."""
    return {**rec, "fidelity": {**rec["fidelity"], "finite": False, **dict.fromkeys((*S.FIDELITY_FRESH,
                                                                                     *S.FIDELITY_DIFF))},
            "identity": {"bound": 0.3125, "within": False}}


def _linked(records: Sequence[Mapping]) -> list[dict]:
    """The records with their ``equal_ids`` blocks, by plain comparison with every earlier one on the same ids; what
    differs is a finite read beside a finite one."""
    out, seen = [], {}
    for r in records:
        r, same = dict(r), seen.setdefault((r["session"], r["read_index"], r["ids_sha"]), [])
        r["equal_ids"] = {"earlier": [x["read_id"] for x in same],
                          "differs": [x["read_id"] for x in same if x["finite"] and r["finite"]
                                      and any(x[k] != r[k] for k in S.EQUAL_FIELDS)]}
        same.append(r)
        out.append(r)
    return out


def _campaign_records(sim: Mapping, plans: Mapping, sample: Sequence[int], m: int | None = None,
                      delta: Callable[[str, int, int], float] = lambda o, s, ri: 0.0) -> list[dict]:
    """The run order's first ``m`` reads, whole."""
    out = []
    for li, (_unit, rid) in enumerate(run_slots()[:m]):
        o, s, ri = rid.split("|")
        out.append(_record(sim, plans, sample, o, int(s), int(ri), li, delta(o, int(s), int(ri))))
    return _linked(out)


def _store(folder: Path, records: Sequence[Mapping], ident: Mapping, *, firsts: Sequence[int] = (0,),
           start: str = "0" * 64) -> Path:
    """The records as the runner leaves them on disk: the identity, each owner's lines, a close line for each finished
    unit, the invocations."""
    folder.mkdir(parents=True)
    lines: dict = {}
    units: dict = {}
    for r in records:
        b = (_canon(r) + "\n").encode("utf-8")
        lines.setdefault(r["owner"], []).append(b)
        units.setdefault(r["unit_id"], []).append((r["read_id"], _sha(b)))
    (folder / "identity.json").write_text(json.dumps(ident), encoding="utf-8")
    for o, x in lines.items():
        (folder / f"{o}.jsonl").write_bytes(b"".join(x))
    closed = [{"schema": S.UNIT_SCHEMA, "unit_index": u["unit_index"], "unit_id": u["unit_id"],
               "records": [x for x, _h in units[u["unit_id"]]], "record_sha256": [h for _x, h in units[u["unit_id"]]]}
              for u in S.run_order() if len(units.get(u["unit_id"], [])) == len(S.reads_of(u["owner"]))]
    began = [{"schema": S.INVOCATION_SCHEMA, "invocation": k, "first_launch_index": x, "resumed": k > 0,
              "start_sha256": start} for k, x in enumerate(firsts)]
    for name, x in (("units.jsonl", closed), ("invocations.jsonl", began)):
        (folder / name).write_text("".join(json.dumps(y) + "\n" for y in x), encoding="utf-8")
    return folder


def _report(records: Sequence[Mapping], ident: Mapping, end: str, *, pauses: Sequence[Mapping] = (),
            invocations: int = 1, state: Mapping | None = None, counters: Mapping | None = None) -> dict:
    """A report of the runner's form, its counts taken by hand; the binomial's state is given by the caller."""
    per = {o: {"planned": N_SESSIONS * (9 if o in S.ARMS else 8), "obtained": 0, "complete": False}
           for o in S.RUN_OWNERS}
    used = 0
    for r in records:
        per[r["owner"]]["obtained"] += 1
        per[r["owner"]]["complete"] = per[r["owner"]]["obtained"] == per[r["owner"]]["planned"]
        used += r["duration_ms"]
    zero = dict.fromkeys(("trials", "above", "evaluations", "fires", "tile_reads", "tile_trials"), 0)
    return {"schema": S.REPORT_SCHEMA, "identity": dict(ident), "end_state": end, "records": len(records),
            "invocations": invocations, "per_owner": per, "pauses": [dict(q) for q in pauses],
            "standing": [q["pause_id"] for q in pauses if q["ruling_sha256"] is None],
            "binomial_state": {**zero, **dict(state or {})},
            "counters": {**dict.fromkeys(S.PAUSE_KINDS, 0), **dict(counters or {})},
            "equal_ids": {"with_an_earlier_read": len([1 for r in records if r["equal_ids"]["earlier"]]),
                          "differing": len([1 for r in records if r["equal_ids"]["differs"]])},
            "set_aside": [], "cap": {"cap_ms": ident["cap_ms"], "used_ms": used, "hit": used >= ident["cap_ms"]}}


# --- the second writing: plain loops over (owner, session, read) -> (margin, pick), a resample at a time ------------
def _slow_interval(pairs: Mapping[int, float], key: str) -> tuple[float, float, int]:
    """One resample at a time: 160 positions, the sessions each brings, a mean; one with no session passed over."""
    g = np.random.default_rng(zlib.crc32(key.encode()) % 2 ** 31)
    means, passed = [], 0
    by_pos = [[pairs[s] for s in (j, j + 160) if s in pairs] for j in range(160)]
    while len(means) < 4000:
        held = [x for j in g.integers(0, 160, size=160).tolist() for x in by_pos[j]]
        if held:
            means.append(sum(held) / len(held))
        else:
            passed += 1
    means.sort()

    def at(q: float) -> float:
        k = q * 3999
        i = int(k)
        return means[i] + (k - i) * (means[min(i + 1, 3999)] - means[i])
    return at(0.025), at(0.975), passed


def _slow(get: Callable[[str, int, int], tuple]) -> dict:
    """Every figure of §2.4 with no cause against it, by plain loops. ``get(owner, session, read)`` gives the read's
    margin and pick."""
    first = [min((ri for ri in range(1, 10) if get("C1", s, ri)[1] == "S"), default=99) for s in range(320)]
    met = [s for s in range(320) if first[s] <= 8]
    out: dict = {"contacted": len(met), "first": [first.count(k) for k in range(1, 10)] + [first.count(99)],
                 "first_read": {s: first[s] + 1 for s in met}}

    def plain(x: list) -> dict:
        if not x:
            return {"n": 0, "mean": None, "sd": None}
        mean = sum(x) / len(x)
        return {"n": len(x), "mean": mean, "sd": (sum(v * v for v in x) / len(x) - mean * mean) ** 0.5}
    for name, a, b in (("value", "C1", "C0"), ("line", "C1", "Cs"), ("zero", "C0", "Cs"), ("ten", "C10", "C0")):
        d = {s: get(a, s, first[s] + 1)[0] - get(b, s, first[s] + 1)[0] for s in met}
        out[name] = {**plain(list(d.values())), "pairs": d, "key": f"x-boot|{name}"}
    for name, a, b in (("picks-value", "C1", "C0"), ("picks-line", "C1", "Cs"), ("picks-ten", "C10", "C0")):
        d = {s: (sum(get(a, s, ri)[1] == "S" for ri in range(2, 10))
                 - sum(get(b, s, ri)[1] == "S" for ri in range(2, 10))) / 8 for s in range(320)}
        out[name] = {**plain(list(d.values())), "pairs": d, "key": f"x-boot|{name}"}
    course = {}
    for name, a, b in (("C1 less its zero branch", "C1", "C1.zero"), ("C1 less its no-line branch", "C1", "C1.none"),
                       ("C10 less its zero branch", "C10", "C10.zero")):
        reads = [(s, ri, [get(a, s, k)[1] for k in range(1, ri)], get(a, s, ri)[0] - get(b, s, ri)[0])
                 for s in range(320) for ri in range(2, 10)]
        lined = [x for x in reads if "S" in x[2]]
        bare = len(reads) - len(lined)
        course[name] = {
            "by_read": {str(ri): plain([d for _s, r, _p, d in reads if r == ri]) for ri in range(2, 10)},
            "by_lines_in_the_history": {str(n): plain([d for _s, _r, p, d in reads if p.count("S") == n])
                                        for n in range(9)},
            "by_last_pick": {"S": plain([d for _s, _r, p, d in lined if p[-1] == "S"]),
                             "U": plain([d for _s, _r, p, d in lined if p[-1] == "U"]), "reads_with_no_line": bare},
            "by_the_picks_since_the_first_S": {
                "the first-contact read": plain([d for s, r, _p, d in lined if r == first[s] + 1]),
                "every pick since was S": plain([d for s, r, p, d in lined if r > first[s] + 1
                                                 and p[first[s]:] == ["S"] * (r - first[s] - 1)]),
                "a pick since was U": plain([d for s, _r, p, d in lined if "U" in p[first[s]:]]),
                "reads_with_no_line": bare},
            "eight_read_means_of_the_contacted_sessions": plain(
                [sum(d for t, _r, _p, d in reads[8 * s:8 * s + 8]) / 8 for s in met])}
    out["course"] = course
    out["shares"] = {a: {str(ri): sum(get(a, s, ri)[1] == "S" for s in range(320)) / 320 for ri in range(1, 10)}
                     for a in ("C1", "C0", "Cs", "C10")}
    return out


def _near(a: Any, b: Any, tol: float = 1e-9) -> bool:
    """Equal in shape, in every word and count, and to ``tol`` in every number that is a fraction."""
    if isinstance(a, Mapping) and isinstance(b, Mapping):
        return set(a) == set(b) and all(_near(a[k], b[k], tol) for k in a)
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(_near(x, y, tol) for x, y in zip(a, b))
    if isinstance(a, float) and isinstance(b, float):
        return abs(a - b) <= tol
    return type(a) is type(b) and a == b


# ===================================================================================================================
# 13. The battery: the document, the numbers, text 1, the tuples, the figures, who is usable
# ===================================================================================================================
class _Battery:
    """The check recorder: a line for each check; an id of REQUIRED_COVERAGE is reached by a check that passes."""

    def __init__(self) -> None:
        self.results: list[bool] = []
        self.reached: set[str] = set()

    def chk(self, name: str, ok: Any, got: Any = None, cover: Iterable[str] = ()) -> None:
        self.results.append(bool(ok))
        if ok:
            self.reached |= set(cover)
        tail = "" if ok or got is None else f" {got!r}"[:400]
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}{tail}", flush=True)

    def group(self, name: str, fn: Callable[[], None]) -> None:
        try:
            fn()
        except (Exception, SystemExit) as e:                         # noqa: BLE001
            import traceback
            at = traceback.extract_tb(e.__traceback__)[-1]
            self.chk(f"{name}: the group raised", False, f"{type(e).__name__}: {e} ({at.name}:{at.lineno})")


def _refused(fn: Callable[[], Any], words: str = "", exc: type = AnlRefusal) -> bool:
    """The call ends in ``exc``, and its message holds ``words``."""
    try:
        fn()
    except exc as e:
        return words in str(e)
    return False


def _spans(line: str) -> list[str]:
    """A line's *italic* spans, bold removed first."""
    return re.findall(r"\*([^*]+)\*", line.replace("**", ""))


def _bt_document(B: _Battery) -> dict:
    """§5's sentences against the document, and the pins; gives {line: its spans}, read from the document."""
    data = (REPO / SPEC_REL).read_bytes()
    B.chk("v0.2 is the document at its sha256, and the schema's pins are this module's",
          _sha(data) == SPEC_SHA256 == S.SPEC_SHA256 and (S.TEXTS_SHA256, S.PARAGRAPH_SHA256, S.PLANS_SHA256)
          == (TEXTS_SHA256, PARAGRAPH_SHA256, PLANS_SHA256))
    doc = data.decode("utf-8").split("\n")
    both, words = ("CALIBRATION", "PICKS"), (CERTIFIED, NEITHER, AWAY)
    held = {114: [L_CLAUSE[w][k] for w in both for k in words], 115: [V_CLAUSE[NEITHER], V_CLAUSE[AWAY]],
            116: [A_CLAUSE[w][k] for w in both for k in ((True, False), (False, True), (True, True))],
            **{119 + i: [SENTENCE[s]] for i, s in enumerate(CALIBRATION_STATES + PICKS_STATES)},
            125: [*(INDETERMINATE_SENTENCE[w] for w in both), *(CAUSE_TEXT[c] for c in CAUSES)],
            126: [NOT_RUN_SENTENCE]}
    got = {ln: _spans(doc[ln - 1]) for ln in held}
    for ln, mine in held.items():
        B.chk(f"v0.2's line {ln}: its {len(mine)} sentences or forms are this module's, byte for byte, in order",
              got[ln] == mine, got[ln])
    B.chk("the six streams are those that v0.2 names, and no other",
          set(re.findall(r"x-boot\|[a-z-]+", data.decode("utf-8"))) == set(STREAMS) and len(STREAMS) == 6)
    B.chk("the docstring's readings XA1 to XA14 go into the outputs whole",
          list(READINGS) == [f"XA{k}" for k in range(1, 15)] and all(v.endswith(".") for v in READINGS.values())
          and sum(len(v.split()) for v in READINGS.values()) + 2 * len(READINGS)
          == len(__doc__.split("LOCK-x's read:")[1].split()), {k: v[-20:] for k, v in READINGS.items()})
    return got


def _bt_numbers(B: _Battery) -> None:
    from valence_core.m.keys import stream, stream_known_answer

    def draws(g: np.random.Generator) -> list:
        return g.integers(0, 160, size=(3, 160)).tolist()
    B.chk("the key function is m:159's on each of the six streams, and numpy gives m's known answer and this "
          "module's two", stream_known_answer() == [] and known_answer() == KNOWN
          and all(draws(key_stream(k)) == draws(stream(k)) for k in STREAMS), known_answer())
    few = {3: 1.0, 163: -0.5, 40: 2.25, 99: 0.125, 259: -3.0}               # three positions: a resample can be empty
    e, slow = estimate(few, "x-boot|line"), _slow_interval(few, "x-boot|line")
    B.chk("five sessions of three sources: the interval is the one that a resample at a time gives, with as many "
          "empty resamples passed over", _near((e.lo, e.hi, e.passed_over), slow, 1e-12) and e.passed_over > 50
          and (e.n, e.mean) == (5, -0.025), (e, slow))
    pair = {36: 4.0, 196: 1.0}          # one source: many a resample is empty, and so is the first block's last one
    got, over = {k: estimate(pair, k) for k in STREAMS}, {k: _slow_interval(pair, k)[2] for k in STREAMS}
    alone = estimate({36: 4.0}, "x-boot|ten")
    B.chk("one session, or two of one source: every resample is their mean; the draws run past one block of 4,000, "
          "and on each of the six streams as many are passed over as a resample at a time gives",
          all((e.lo, e.hi, e.mean, e.sd, e.n) == (2.5, 2.5, 2.5, 1.5, 2) and e.passed_over == over[k] > 1000
              for k, e in got.items())
          and (alone.lo, alone.hi, alone.mean, alone.sd, alone.n, alone.passed_over)
          == (4.0, 4.0, 4.0, 0.0, 1, over["x-boot|ten"]), (got, over, alone))
    table = [((0.5, 0.1, 0.9), CERTIFIED), ((0.5, 0.0, 0.9), NEITHER), ((0.5, -0.1, 0.9), NEITHER),
             ((0.5, -0.9, -0.1), CERTIFIED), ((-0.5, -0.9, -0.1), AWAY), ((-0.5, -0.9, 0.0), NEITHER),
             ((-0.5, -0.9, 0.1), NEITHER), ((-0.5, 0.1, 0.9), AWAY), ((0.0, 0.1, 0.9), NEITHER),
             ((0.0, -0.9, -0.1), NEITHER)]
    B.chk("certified and certified away, by the letter, with 0 on a bound and a mean of 0",
          all(Est(*x, 0.0, 1, 0).word() == w for x, w in table))
    B.chk("a mean is a sum rounded once, and the SD is the population's",
          mean_sd([1.0, 3.0]) == (2.0, 1.0) and mean_sd([0.1] * 10)[0] == 0.1 and mean_sd([1e16, 1.0, -1e16])[0]
          == 1 / 3)
    B.chk("a stream that v0.2 does not name, no session, and a difference that is no number are each a STOP",
          _refused(lambda: estimate(few, "x-boot|none"), "streams", AnlStop)
          and _refused(lambda: estimate({}, "x-boot|line"), "no session", AnlStop)
          and _refused(lambda: estimate({1: math.nan}, "x-boot|line"), "no number", AnlStop)
          and _refused(lambda: boot_means(np.zeros(160), np.zeros(160), "x-boot|line"), "no session", AnlStop)
          and _refused(lambda: boot_means(np.zeros(4), np.ones(4), "x-boot|line"), "no session", AnlStop))
    B.chk("a sentence is filled in one pass; a slot with no text and a bracket that is no slot are each a STOP",
          fill("a [n] b [v] nats [CI] [v] [CI]", {"[n]": "[n]", "[v] nats [CI]": "x", "[v] [CI]": "y"})
          == "a [n] b x y"
          and _refused(lambda: fill("a [n]", {}), "no text", AnlStop)
          and _refused(lambda: fill("a [m]", {}), "no slot", AnlStop)
          and _refused(lambda: fill("a ]", {}), "no slot", AnlStop)
          and [_num(x) for x in (0.12345, -1.5, 0.0)] == ["+0.1235", "-1.5000", "+0.0000"])


def _patterns(n: int) -> list[list[int]]:
    """Every way in which n reads can hold values: the first holds 0, each next one an earlier value or a new one."""
    out = [[0]]
    for _ in range(n - 1):
        out = [p + [k] for p in out for k in range(max(p) + 2)]
    return out


def _with(rd: Reads, **more: Any) -> Reads:
    """A copy of the reads whose dicts and sets may be changed."""
    part = {k: {o: type(x)(x) for o, x in getattr(rd, k).items()} for k in ("margin", "pick", "sha", "over4")}
    return Reads(**{**part, "unequal": list(rd.unequal), **more})


#: The seat's five rows for a read that is not finite (its raw at 38a6aa4, §1), as cases: the owners of the reads on
#: the ids, and those whose read there is not finite.
_NO_VALUE = (*((S.RUN_OWNERS, (b,)) for b in S.BRANCHES), (S.RUN_OWNERS, ("C10",)),
             *((S.RUN_OWNERS, (a,)) for a in STATE_ARMS), (("Cs", "C1.none"), ("C1.none",)),
             (("C0", "C1.zero"), ("C1.zero",)), (("C0", "C10.zero"), ("C10.zero",)),
             (("C0", "C1.zero", "C10.zero"), ("C1.zero", "C10.zero")))


def _bt_text1(B: _Battery, rd: Reads) -> None:
    def plain(reads: Sequence[tuple]) -> list:
        reads = [x for x in reads if x[1] is not None]
        held = [sum(w == v for _o, w in reads) for _o, v in reads]
        sure = [all(w == v or m < n for (_p, w), m in zip(reads, held)) for (_o, v), n in zip(reads, held)]
        return [o for (o, _v), ok in zip(reads, sure) if not ok]
    bad, seen = [], 0
    for n in range(1, 8):
        for p in _patterns(n + 1):                            # 0, the first one's, stands for a read with no value
            reads = [(o, str(k) if k else None) for o, k in zip(S.RUN_OWNERS, p[1:])]
            seen += 1
            if not stands_on(reads) == S.stands_on(reads) == plain(reads):
                bad.append(p)
    B.chk("text 1 on every way in which one to seven reads can hold values, or no value: this writing, the runner's "
          "and a plain one give the same owners", bad == [] and seen == 5294, (seen, bad[:3]))

    def states(reads: Sequence[tuple]) -> tuple:
        on = stands_on(reads)
        o = outcome(_with(rd, unequal=[{"stands_on": on}]))
        return on, set(o["states"].values()) == {INDETERMINATE}, set(o["causes"].values())
    free = list(outcome(rd)["states"].values())

    def among(owners: Sequence[str], odd: Sequence[str]) -> list:
        return [(o, "b" if o in odd else "a") for o in owners]
    seven, arms = S.RUN_OWNERS, S.ARMS
    rows = [(seven, ["C10"], ["C10"]), *((seven, [b], [b]) for b in S.BRANCHES),
            *((seven, [a], [a]) for a in STATE_ARMS),
            (arms, ["Cs", "C10"], list(arms)), (arms, ["C10"], ["C10"]),
            (["C0", "C1.zero"], ["C1.zero"], ["C0", "C1.zero"]),
            *((["C0", "C1.zero", "C10.zero"], [x], [x]) for x in ("C0", "C1.zero", "C10.zero")),
            (["Cs", "C1.none"], ["C1.none"], ["Cs", "C1.none"]),
            (["C1.zero", "C10.zero"], ["C10.zero"], ["C1.zero", "C10.zero"]),
            (["C0", "C10.zero"], ["C10.zero"], ["C0", "C10.zero"])]
    bad = []
    for owners, odd, want in rows:
        on, lost, causes = states(among(owners, odd))
        touched = bool(set(want) & set(STATE_ARMS))
        if on != want or lost != touched or causes != ({"unequal"} if touched else {None}):
            bad.append((owners, odd, on, lost))
    B.chk("the seat's eight rows and v0.2's four pairs, 16 cases: whom the difference stands on, and whether the two "
          "states are touched", len(rows) == 16 and bad == [] and INDETERMINATE not in free, bad,
          cover=["text1:rows"])
    bad = []
    for owners, lost in _NO_VALUE:
        r = _with(rd)
        for o in lost:
            r.margin[o][(5, 9)] = r.pick[o][(5, 9)] = None
        r.unequal = [{"stands_on": stands_on([(o, None if o in lost else "a") for o in owners])}]
        o = outcome(r)
        arm = lost[0] in STATE_ARMS
        ok = (r.unequal == [{"stands_on": []}]
              and o["standing"] == {x: ["nonfinite"] if x in lost else [] for x in S.OWNERS}
              and list(o["states"].values()) == ([INDETERMINATE] * 2 if arm else free)
              and set(o["causes"].values()) == ({"nonfinite"} if arm else {None}))
        bad += [] if ok else [(owners, lost, o["standing"])]
    B.chk("the seat's five rows for a read that is not finite, 11 cases: no difference stands on anyone, its owner "
          "alone is not usable, and the two states are touched by C1's, C0's or Cs's alone",
          len(_NO_VALUE) == 11 and bad == [], bad[:2], cover=["text1:not-finite"])


#: The made-up effects at a state's reads that give each pair of words: (the point's, the line's) in units of 0.5 at
#: the first-contact read and of 3 at the later ones, and the words of (C1 less C0, C1 less Cs).
_EFFECTS = (((1, 0), (CERTIFIED, CERTIFIED)), ((1, -1), (CERTIFIED, NEITHER)), ((1, -2), (CERTIFIED, AWAY)),
            ((0, 1), (NEITHER, CERTIFIED)), ((-1, 2), (AWAY, CERTIFIED)), ((0, 0), (NEITHER, NEITHER)),
            ((-1, 1), (AWAY, NEITHER)), ((0, -1), (NEITHER, AWAY)), ((-1, 0), (AWAY, AWAY)))
#: The worlds: (CALIBRATION's row of _EFFECTS, PICKS's, the contacted sessions). Each row stands in each state's
#: column, each of the nine pairs of states once at least, and CALIBRATION is lost at 119 and kept at 120.
_WORLDS = ((0, 0, 120), (1, 3, 240), (2, 5, 240), (3, 1, 240), (4, 4, 240), (3, 6, 240), (5, 2, 240), (6, 3, 240),
           (7, 7, 240), (8, 8, 240), (0, 0, 119), (3, 4, 119), (8, 7, 119))


def _state_of(which: str, words: tuple) -> str:
    at = 0 if words[0] == CERTIFIED else 1 if words[1] == CERTIFIED else 2
    return (("CALIBRATED", "LINE-ONLY", "UNCALIBRATED"), ("PICKS-VALUE", "PICKS-LINE-ONLY", "PICKS-NOT-MOVED"))[
        which == "PICKS"][at]


def _hand_sentence(spans: Mapping, which: str, words: tuple, figs: tuple, n: int) -> tuple[str, str]:
    """A sentence put together from the document's own spans by plain replacement, and the id of the form it uses."""
    p = which == "PICKS"
    order = {CERTIFIED: 0, NEITHER: 1, AWAY: 2}
    row = 0 if words[0] == CERTIFIED else 1 if words[1] == CERTIFIED else 2
    text = spans[119 + 3 * p + row][0]
    away = (words[0] == AWAY, words[1] == AWAY)
    if row == 0:
        k, form = f"[L]:{which}:{words[1]}", spans[114][3 * p + order[words[1]]]
    elif row == 1:
        k, form = f"[V]:{which}:{words[0]}", spans[115][order[words[0]] - 1]
    else:
        k = f"[A]:{which}:{words[0]}:{words[1]}"
        form = "" if away == (False, False) else spans[116][3 * p + (away[0] + 2 * away[1]) - 1]
    text = text.replace(k[:3], form)
    for letter, e in zip("de" if p else "vl", figs):
        ci = "[%+.4f, %+.4f]" % (e.lo, e.hi)
        text = text.replace(f"[{letter}] nats [CI]", "%+.4f nats %s" % (e.mean, ci))
        text = text.replace(f"[{letter}] [CI]", "%+.4f %s" % (e.mean, ci))
    return text.replace("[n]", "320" if p else str(n)), k


def _bt_tuples(B: _Battery, spans: Mapping) -> list[dict]:
    """Every tuple of §5 from a made-up campaign, and each form of [L], [V] and [A]; gives the campaigns."""
    sims = []
    for k, (c, p, n) in enumerate(_WORLDS):
        (a1, b1), want_c = _EFFECTS[c]
        (a2, b2), want_p = _EFFECTS[p]
        sim = _sim(0.5 * a1, 0.5 * b1, 3.0 * a2, 3.0 * b2, contacted=n)
        o, f = outcome(_reads(sim)), None
        f, said = o["figures"], sentences_of(o)
        floor = n < 120
        states = [INDETERMINATE if floor else _state_of("CALIBRATION", want_c), _state_of("PICKS", want_p)]
        hand, forms = {}, []
        for which, words, names in (("CALIBRATION", want_c, ("value", "line")),
                                    ("PICKS", want_p, ("picks-value", "picks-line"))):
            if which == "CALIBRATION" and floor:
                hand[which] = spans[125][0].replace("[cause]", spans[125][6].replace("[n]", str(n)))
                forms.append("[cause]:CALIBRATION:floor")
                continue
            hand[which], form = _hand_sentence(spans, which, words, tuple(f[x] for x in names), n)
            forms.append(form)
        words = [None if floor and x in MARGINS else f[x].word()
                 for x in ("value", "line", "picks-value", "picks-line")]
        want = [*((None, None) if floor else want_c), *want_p]
        B.chk(f"({', '.join(states)}), {n} sessions contacted: the words, the tuple and both sentences",
              words == want and list(o["states"].values()) == states and o["contacted"] == n and said == hand
              and all(x == {"computed": False, "contacted": n, "floor": 120} for x in
                      (f[y] for y in MARGINS if floor)),
              (words, want, list(o["states"].values()), o["contacted"],
               [said[w] for w in said if said[w] != hand[w]]),
              cover=[f"tuple:{'+'.join(states)}", *forms])
        sims.append(sim)
    return sims


def _bt_figures(B: _Battery, sims: Sequence[Mapping]) -> None:
    for k in (4, 2):
        rd = _reads(sims[k])
        o = outcome(rd)
        sec = secondaries(rd, o["standing"], o["contact"])
        slow = _slow(lambda a, s, ri: (rd.margin[a][(s, ri)], rd.pick[a][(s, ri)]))
        bad = []
        for name, e in o["figures"].items():
            w = slow[name]
            if name == "picks-ten":
                ok = _near(e, {x: w[x] for x in ("mean", "sd", "n")})
            else:
                ok = _near((e.mean, e.sd, e.n, e.lo, e.hi, e.passed_over),
                           (w["mean"], w["sd"], w["n"], *_slow_interval(w["pairs"], w["key"])))
            bad += [] if ok else [name]
        B.chk(f"campaign {k}: the seven figures, their intervals, SDs and counts are a plain second writing's",
              bad == [] and len(o["figures"]) == 7 and o["contacted"] == slow["contacted"], bad)
        at = sec["first_pick_of_S_at_read"]
        B.chk(f"campaign {k}: the course, the reads at which contact fell and the shares by read are the second "
              "writing's",
              _near(sec["course"], slow["course"]) and _near(sec["share_of_S_by_read"], slow["shares"])
              and [*(at[str(x)] for x in range(1, 10)), at["no pick of S"], at["contacted"]]
              == [*slow["first"], slow["contacted"]] and len(at) == 11 and min(slow["first"]) > 0, at)
        part = sec["course"]
        same = [(part[c]["by_the_picks_since_the_first_S"]["the first-contact read"], o["figures"][f])
                for c, f in (("C1 less its zero branch", "value"), ("C1 less its no-line branch", "line"),
                             ("C10 less its zero branch", "ten"))]
        B.chk(f"campaign {k}: the course's first-contact rows are v, l and C10 less C0, as equal ids make them",
              all((c["mean"], c["sd"], c["n"]) == (e.mean, e.sd, e.n) for c, e in same))
    B.chk("a row of the course with no read has a count of 0 and no mean", row([])
          == {"n": 0, "mean": None, "sd": None})


def _bt_tau4(B: _Battery, sims: Sequence[Mapping]) -> None:
    rd = _with(_reads(sims[0]))                                              # 120 contacted, CALIBRATED + PICKS-VALUE
    base = outcome(rd)
    at = base["contact"]["reads"]
    s1, s2, s3, s4, s5 = [s for s in at if at[s] < 9][:5]
    rd.over4["C1"] = {(s1, at[s1]), (s5, 1)}
    rd.over4["C0"] = {(s2, at[s2])}
    rd.over4["Cs"] = {(s3, 9)}
    rd.over4["C10"] = {(s4, at[s4])}
    o = outcome(rd, tau4=True)
    gone = {"value": {s1, s2}, "line": {s1}, "zero": {s2}, "ten": {s4, s2}, "picks-value": {s1, s2},
            "picks-line": {s1, s3}, "picks-ten": {s4, s2}}
    slow = _slow(lambda a, s, ri: (rd.margin[a][(s, ri)], rd.pick[a][(s, ri)]))
    bad = []
    for name, drop in gone.items():
        pairs = {s: d for s, d in slow[name]["pairs"].items() if s not in drop}
        e = o["figures"][name]
        mean, n = (e["mean"], e["n"]) if name == "picks-ten" else (e.mean, e.n)
        ok = _near((mean, n), (sum(pairs.values()) / len(pairs), len(pairs)))
        if name in ("value", "picks-line"):
            ok = ok and _near((e.lo, e.hi, e.passed_over), _slow_interval(pairs, slow[name]["key"]))
        bad += [] if ok else [name]
    B.chk("the TAU/4 row: a dropped first-contact read takes its session out of the quantities of its arm alone, any "
          "dropped operant read out of its arm's shares, and a dropped read 1 out of none", bad == [], bad)
    B.chk("the TAU/4 row leaves the record's row as it was, and its floor counts the record's contacted sessions "
          "(119 kept of 120, and a state)",
          outcome(rd)["figures"] == base["figures"] and o["figures"]["value"].n == 118
          and o["figures"]["line"].n == 119 and o["contacted"] == 120 and o["states"] == base["states"], o["states"])
    rd.over4["C1"] = {(s, ri) for s, ri in at.items()}
    o = outcome(rd, tau4=True)
    B.chk("a TAU/4 row that keeps no session of a quantity prints no number and has no state for it",
          o["figures"]["value"] == o["figures"]["line"] == {"computed": False, "sessions": 0}
          and o["states"]["CALIBRATION"] is None and o["figures"]["picks-value"].n == 200,
          (o["states"], o["figures"]["picks-value"]))


def _bt_usable(B: _Battery, rd: Reads, spans: Mapping) -> None:
    one = {o: (5, 9) for o in S.OWNERS}

    def made(o: str, cause: str, r: Reads | None = None) -> tuple[Reads, dict]:
        r = _with(r or rd)
        if cause == "incomplete":
            for x in (r.margin, r.pick, r.sha):
                del x[o][one[o]]
        elif cause == "nonfinite":
            r.margin[o][one[o]] = r.pick[o][one[o]] = None
        elif cause == "unequal":
            r.unequal.append({"stands_on": [o]})
        return r, {"nonfinite": [o]} if cause == "paused" else {}
    bad = []
    for o in S.OWNERS:
        for c in CAUSES[:4]:
            got = standing_of(*made(o, c))
            bad += [] if got == {x: [c] if x == o else [] for x in S.OWNERS} else [(o, c, got)]
    B.chk("each of the four causes on each of the seven owners stands on that owner alone", bad == [], bad[:2])
    r, paused = made("C1", "incomplete")
    r, _ = made("C1", "nonfinite", _with(rd))
    del r.margin["C1"][(6, 1)]
    r.unequal.append({"stands_on": ["C1", "C10.zero"]})
    B.chk("an owner's causes are listed in §5's order, and a kind of pause is no matter",
          standing_of(r, {"rendering": ["C1"]})["C1"] == list(CAUSES[:4])
          and standing_of(rd, {k: ["C0"] for k in S.PAUSE_KINDS})["C0"] == ["paused"])
    bad = []
    for arm, c in (("C1", "incomplete"), ("C0", "nonfinite"), ("Cs", "unequal"), ("C1", "paused")):
        r, paused = made(arm, c)
        o = outcome(r, paused)
        lost = {name for name, v in {**MARGINS, **SHARES}.items() if arm in v[1:]}
        none = {k for k, v in o["figures"].items() if v == {"computed": False, "not_usable": [arm]}}
        text = {w: spans[125][i].replace("[cause]", spans[125][2 + CAUSES.index(c)])
                for i, w in enumerate(("CALIBRATION", "PICKS"))}
        ok = o["states"] == dict.fromkeys(LETTERS, INDETERMINATE) and none == lost and sentences_of(o) == text
        ok = ok and o["contacted"] == 240 and set(o["causes"].values()) == {c}
        bad += [] if ok else [(arm, c, o["states"], none)]
        B.chk(f"{arm} not usable ({c}): both states INDETERMINATE with its cause; the figures that read it print no "
              "number and name it, and the others stand", ok, bad[-1:],
              cover=["tuple:INDETERMINATE+INDETERMINATE", f"[cause]:CALIBRATION:{c}", f"[cause]:PICKS:{c}"])
    r, paused = made("C1", "paused", made("Cs", "nonfinite")[0])
    low = outcome(r, paused)["causes"]
    r, paused = made("C1", "paused", made("Cs", "incomplete")[0])
    B.chk("[cause] is the first of §5's list over the three arms, not the first arm's",
          set(low.values()) == {"nonfinite"} and set(outcome(r, paused)["causes"].values()) == {"incomplete"})
    free, bad = outcome(rd), []
    for o_, c in (("C10", "nonfinite"), ("C10", "incomplete"), ("C1.zero", "unequal"), ("C1.none", "paused"),
                  ("C10.zero", "incomplete")):
        r, paused = made(o_, c)
        o = outcome(r, paused)
        sec = secondaries(r, o["standing"], o["contact"])
        lost = {n for n, v in {**MARGINS, **SHARES}.items() if o_ in v[1:]}
        gone = {n for n, v in COURSE.items() if o_ in v}
        named = {"computed": False, "not_usable": [o_]}
        ok = (o["states"] == free["states"] and sentences_of(o) == sentences_of(free)
              and all((v == named) == (n in lost) for n, v in o["figures"].items())
              and all((v == named) == (n in gone) for n, v in sec["course"].items())
              and all((v == named) == (a == o_) for a, v in sec["share_of_S_by_read"].items()))
        bad += [] if ok else [(o_, c)]
    B.chk("C10 or a branch not usable: both states and sentences stand, and only the figures, rows and shares that "
          "read it print no number and name it", bad == [], bad)
    r = rd
    for a in S.ARMS:
        r, _ = made(a, "incomplete", r)
    o = outcome(r)
    sec = secondaries(r, o["standing"], o["contact"])
    B.chk("no usable arm: no contact and no figure, each naming its arms, and both states INDETERMINATE",
          o["contact"] is None and o["contacted"] is None
          and not any(isinstance(v, Est) for v in o["figures"].values())
          and o["figures"]["line"] == {"computed": False, "not_usable": ["C1", "Cs"]}
          and set(o["states"].values()) == {INDETERMINATE}
          and sec["first_pick_of_S_at_read"] == {"computed": False, "not_usable": ["C1", "C0", "Cs", "C10"]})
    first = free["contact"]["first_pick"]
    s = next(s for s, f in enumerate(first) if f == 4)
    t = next(s for s, f in enumerate(first) if f is None)

    def moved(what: str, a: str, at: tuple, v: Any) -> Reads:
        r = _with(rd)
        getattr(r, what)[a][at] = v
        return r
    B.chk("arms that do not agree on the first pick of S, or on the ids of a read up to it, are a STOP; after it, or "
          "on an arm that is not usable, they are not",
          _refused(lambda: outcome(moved("pick", "C0", (s, 4), "U")), "first picks", AnlStop)
          and _refused(lambda: outcome(moved("pick", "C10", (s, 3), "S")), "first picks", AnlStop)
          and _refused(lambda: outcome(moved("sha", "Cs", (s, 4), "x")), "same ids", AnlStop)
          and _refused(lambda: outcome(moved("sha", "C10", (t, 9), "x")), "same ids", AnlStop)
          and outcome(moved("sha", "C0", (s, 5), "x"))["states"] == free["states"]
          and outcome(moved("pick", "C10", (s, 3), "S"), {"nonfinite": ["C10"]})["states"] == free["states"])

    def only(r: Reads, *arms: str) -> Mapping:
        """The contact where those arms are usable and no other is."""
        return outcome(r, {"nonfinite": [a for a in S.ARMS if a not in arms]})["contact"]
    early = moved("pick", "C0", (s, 3), "S")
    B.chk("one usable arm alone gives the contact by its own picks; two alone must agree, and the STOP names both",
          all(only(rd, a) == free["contact"] for a in S.ARMS) and only(early, "Cs") == free["contact"]
          and (only(early, "C0")["reads"][s], free["contact"]["reads"][s]) == (4, 5)
          and _refused(lambda: only(early, "C0", "Cs"), "Cs's first picks of S are not C0's", AnlStop)
          and _refused(lambda: only(moved("sha", "Cs", (s, 4), "x"), "C0", "Cs"),
                       "Cs and C0 did not run on the same ids", AnlStop))


# ===================================================================================================================
# 14. The battery: the monitors, the report, the records across each other, the folder
# ===================================================================================================================
def _camp(records: Sequence[Mapping], ident: Mapping, firsts: Sequence[int] = (0,)) -> Campaign:
    """A campaign as ``load_campaign`` gives it, without a folder."""
    made: dict = {}
    for r in records:
        made[r["unit_id"]] = made.get(r["unit_id"], 0) + 1
    closed = [u["unit_id"] for u in S.run_order() if made.get(u["unit_id"]) == len(S.reads_of(u["owner"]))]
    return Campaign(dict(ident), "", list(records), {}, closed, [{"first_launch_index": x} for x in firsts], [])


def _paused(k: int, kinds: Sequence[str], at: int, on: Mapping, ruled: bool = False, **more: Any) -> dict:
    """A pause of a report, written by hand."""
    return {"pause_id": k, "kind": kinds[0], "launch_index": at, "also_fired": list(kinds[1:]), "stands_on": dict(on),
            "absdiff": None, "batch": None, "group": None, "tail": False,
            "ruling_sha256": "a" * 64 if ruled else None, **more}


def _bt_monitors(B: _Battery) -> None:
    x = Fraction(1, 256)
    B.chk("a difference's level: the nearest 1/128 nat, a tie upward, on the float's exact value",
          [level(float(v)) for v in (0, x - Fraction(1, 2 ** 40), x, 3 * x, 40 * 2 * x, 81 * x,
                                     81 * x - Fraction(1, 2 ** 40))]
          == [0, 0, 1, 2, 40, 41, 40])
    rule = rule_of(S.FIDELITY_RULE)
    B.chk("the rule is the identity's, exact", rule == Rule(Fraction(S.TAU), 40, Fraction(1, 800), 160,
                                                            Fraction(51, 290),
                                                            Fraction(734, 10_000)))
    other = [{"tolerance_unit": "nats"}, {"tile_unit": "reads"}, {"identity_bound": 0.25}, {"ceiling": 0.3},
             {"ceiling": 0.3, "identity_bound": 0.3},
             *({"groups": {"unsteered": {"p0_count": 51, "p0_n": 290, "rho": x}}} for x in (0.0, 1.0))]
    B.chk("a rule of another form is a STOP", all(_refused(lambda o=o: rule_of({**S.FIDELITY_RULE, **o}), "form",
                                                           AnlStop)
                                                  for o in other)
          and rule_of({**S.FIDELITY_RULE, "groups": {"unsteered": {"p0_count": 1, "p0_n": 4, "rho": 0.9}}})
          == Rule(rule.tau, 40, rule.alpha, 160, Fraction(1, 4), Fraction(9, 10)))
    import itertools
    a, b = (q * (1 - rule.rho) / rule.rho for q in (rule.p0, 1 - rule.p0))
    bad = []
    for m in range(1, 7):
        law = [Fraction(0)] * (m + 1)
        for seq in itertools.product((0, 1), repeat=m):                       # Polya's urn, a draw at a time
            p, k = Fraction(1), 0
            for i, hit in enumerate(seq):
                p *= ((a + k) if hit else (b + i - k)) / (a + b + i)
                k += hit
            law[k] += p
        num, den = cluster_law(m, rule)
        bad += [] if [Fraction(n, den) for n in num] == law and sum(num) == den else [m]
        bad += [] if sum(k * v for k, v in enumerate(law)) == m * rule.p0 else [-m]
    one, two = (cluster_law(m, rule) for m in (2, 3))
    both = sum(Fraction(one[0][i] * two[0][j], one[1] * two[1]) for i in range(3) for j in range(4) if i + j >= 3)
    B.chk("a cluster's law is the urn's for one to six trials, its mean p0; a tail over two clusters is their sum's",
          bad == [] and tail_probability([2, 3], 3, rule) == both and tail_probability([2, 3], 0, rule) == 1
          and tail_probability([2, 3], 6, rule) == 0, bad)
    sample, trials = set(S.FID_SAMPLE), []
    for u in S.run_order():
        if u["owner"] in S.ARMS and u["session"] in sample:
            trials += [(u["owner"], u["session"])] * 9
    got = []
    for i in range(0, len(trials), 160):
        sizes: dict = {}
        for t in trials[i:i + 160]:
            sizes[t] = sizes.get(t, 0) + 1
        k = 16 if i == 1120 else 49
        at, below = (tail_probability(sizes.values(), x, rule) for x in (k, k - 1))
        got.append(k if at <= rule.alpha < below else None)
    B.chk("the eight evaluations over the planned 1,152 trials first fire at 49 above, seven times, and at 16 of the "
          "last 32 (Code's table for LOCK-x)", len(trials) == 1152 and got == [49] * 7 + [16], got)
    rec = {"finite": True, "fidelity": {"finite": True, "scale": 7.25}}
    B.chk("above goes by the level against TAU times the scale, not by the raw flag; a read or a re-computation that "
          "is not finite is above nothing",
          [is_above({**rec, "fidelity": {**rec["fidelity"], "absdiff": d}}, rule) for d in (0.1288, 0.129, 0.1297)]
          == [False, True, True] and not is_above({**rec, "finite": False}, rule)
          and not is_above({"finite": True, "fidelity": {"finite": False}}, rule))

    def trial(d: float, scale: float = 1.0) -> dict:
        return {"finite": True, "fidelity": {"finite": True, "absdiff": d, "scale": scale}, "session": 0,
                "launch_index": 7, "owner": "C1"}
    edge = Rule(Fraction(1, 64), 40, rule.p0, 160, rule.p0, rule.rho)         # one trial above has the chance p0
    under = Rule(edge.tau, 40, rule.p0 - Fraction(1, 10 ** 9), 160, rule.p0, rule.rho)
    B.chk("a level that is TAU times the scale is not above it; a tile whose chance is alpha fires, and one a hair "
          "past alpha does not",
          [is_above(trial(2 / 128), edge), is_above(trial(3 / 128), edge), is_above(trial(3 / 128, 1.4912), edge)]
          == [False, True, True] and tile_fire([trial(3 / 128)], under) is None
          and tile_fire([trial(3 / 128)], edge) == {"first_launch_index": 7, "last_launch_index": 7, "k": 1, "n": 1,
                                                    "arms": ["C1"]})


def _scenes(sim: Mapping, plans: Mapping) -> list[dict]:
    """Ends of a campaign with the report each leaves, written by hand: what was read, the pauses, the binomial's
    state, the counters. Session 11 is the first of the sample: its nine reads are launch indices 99 to 107. The
    160th trial is the seventh read of session 239, launch index 2157."""
    sample, scenes = S.FID_SAMPLE, []

    def recs(m: int, swap: Mapping[int, Callable] | None = None) -> list:
        """The first m reads, those at some launch indices changed."""
        out = _campaign_records(sim, plans, sample, m)
        return _linked([swap[k](r) if k in swap else r for k, r in enumerate(out)]) if swap else out

    def scene(name: str, records: list, end: str, pauses: Sequence = (), firsts: Sequence = (0,),
              counters: Mapping | None = None, cap: bool = False, **state: int) -> None:
        ident = _identity(**({"cap_ms": 300 * len(records)} if cap or end == "CAP" else {}))
        if counters is None:
            counters = {k: 1 for q in pauses if q["kind"] != "rendering" for k in (q["kind"], *q["also_fired"])}
        rep = _report(records, ident, end, pauses=pauses, invocations=len(firsts), counters=counters,
                      state={"tile_reads": len(records), **state})
        scenes.append({"name": name, "camp": _camp(records, ident, firsts), "rep": rep})

    def off(d: float) -> Callable:
        return lambda r: _record(sim, plans, sample, r["owner"], r["session"], r["read_index"], r["launch_index"], d)

    scene("a cap", recs(27), "CAP")
    scene("a cap, one unit open", recs(31), "CAP")
    scene("a read that is not finite", recs(5, {4: _not_finite}), "PAUSE",
          [_paused(0, ["nonfinite"], 4, {"nonfinite": ["C1"]})])
    scene("a read that is not finite on the ids of an earlier one", recs(2881, {2880: _not_finite}), "PAUSE",
          [_paused(0, ["nonfinite"], 2880, {"nonfinite": ["C0"]})], trials=288, tile_trials=128, evaluations=1,
          tile_reads=723)
    both = {"nonfinite": ["C1"], "identity-bound": ["C1"]}
    scene("a sampled read that is not finite", recs(100, {99: _not_finite}), "PAUSE",
          [_paused(0, list(both), 99, both)], trials=1, tile_trials=1)
    scene("a re-computation that is not finite", recs(100, {99: _lame}), "PAUSE",
          [_paused(0, list(both), 99, both)], trials=1, tile_trials=1)
    past = {"fidelity-ceiling": ["C1"], "identity-bound": ["C1"]}
    scene("a difference past C", recs(100, {99: off(0.5)}), "PAUSE",
          [_paused(0, list(past), 99, past, absdiff=0.5)], trials=1, tile_trials=1, above=1)
    scene("a difference that rounds down to C", recs(100, {99: off(0.3125 + 1 / 512)}), "CAP", trials=1, above=1,
          evaluations=1, tile_reads=0)
    scene("a difference past C, ruled, and the run resumed", recs(150, {99: off(0.5)}), "CAP",
          [_paused(0, list(past), 99, past, ruled=True, absdiff=0.5)], (0, 100), trials=9, above=1, evaluations=1,
          tile_reads=0)
    nine = recs(108, {k: off(0.25) for k in range(99, 108)})
    batch = {"first_launch_index": 99, "last_launch_index": 107, "k": 9, "n": 9, "arms": ["C1"]}
    tail = {"fidelity-binomial": ["C1"]}
    fired = _paused(0, ["fidelity-binomial"], 108, tail, batch=batch, tail=True)
    shut = {"trials": 9, "above": 9, "evaluations": 1, "fires": 1, "tile_reads": 0}
    scene("the tail fires at the cap", nine, "PAUSE", [fired], cap=True, **shut)
    scene("the tail fires at the cap, found unruled by a later invocation", nine, "PAUSE", [fired], (0, 108), {},
          True,
          trials=9, above=9, tile_trials=9)
    scene("the tail fires at the cap, ruled", nine, "CAP", [{**fired, "ruling_sha256": "a" * 64}], (0, 108), **shut)
    held = {"rendering": ["C1"]}
    scene("a read held back by the rendering's check", recs(30), "PAUSE", [_paused(0, ["rendering"], 30, held)])
    scene("the first read held back", [], "PAUSE", [_paused(0, ["rendering"], 0, held)])
    scene("a read held back, nine trials above in the open tile", nine, "PAUSE",
          [_paused(0, ["rendering"], 108, held)], trials=9, above=9, tile_trials=9)
    scene("a read held back, ruled, and the run resumed", recs(40), "CAP",
          [_paused(0, ["rendering"], 30, held, ruled=True)], (0, 30))
    hit = [k for k, (u, _r) in enumerate(run_slots()[:2158]) if int(u.split("|")[1]) in sample]
    for n, end in ((49, "PAUSE"), (48, "CAP")):
        b = {"first_launch_index": 99, "last_launch_index": 2157, "k": n, "n": 160, "arms": ["C1"]}
        scene(f"{n} of a tile's 160 trials above", recs(2158, {k: off(0.25) for k in hit[::3][:n]}), end,
              [_paused(0, ["fidelity-binomial"], 2157, tail, batch=b)] if n == 49 else [], trials=160, above=n,
              evaluations=1, fires=int(n == 49), tile_reads=0)

    def half(r: Mapping) -> dict:
        """The read with another number in one of the fields compared."""
        return {**r, "restricted": {**r["restricted"], "p_S": 0.25}}
    odd = recs(2881, {2880: half})
    on = {"equal-ids": ["C1", "C0"]}
    group = {"session": 0, "read_index": 1, "ids_sha": odd[0]["ids_sha"], "reads": ["C1|0|1", "C0|0|1"],
             "stands_on": ["C1", "C0"]}
    scene("two reads on the same ids that differ", odd, "PAUSE", [_paused(0, ["equal-ids"], 2880, on, group=group)],
          trials=288, tile_trials=128, evaluations=1, tile_reads=723)
    # A read keeps its value where its re-computation is not finite; C0's read 1 in session 11 is launch index 2979.
    odd = recs(2980, {2979: lambda r: _lame(half(r))})
    on = {"nonfinite": ["C0"], "equal-ids": ["C1", "C0"], "identity-bound": ["C0"]}
    group = {"session": 11, "read_index": 1, "ids_sha": odd[99]["ids_sha"], "reads": ["C1|11|1", "C0|11|1"],
             "stands_on": ["C1", "C0"]}
    scene("a read that differs, its re-computation not finite", odd, "PAUSE",
          [_paused(0, list(on), 2979, on, group=group)], trials=289, tile_trials=129, evaluations=1, tile_reads=822)
    # Session 2's read 3 has one set of ids in C0 and both zero branches, launch indices 2900, 8657 and 16657; the
    # middle one is not finite, and the last differs from the first. Trial 1,120, C10's read 4 in session 301, closed
    # the seventh tile at launch index 16472.
    odd = recs(16_658, {8657: _not_finite, 16_657: half})
    group = {"session": 2, "read_index": 3, "ids_sha": odd[2900]["ids_sha"],
             "reads": ["C0|2|3", "C1.zero|2|3", "C10.zero|2|3"], "stands_on": ["C0", "C10.zero"]}
    scene(_BETWEEN, odd, "PAUSE", [_paused(0, ["nonfinite"], 8657, {"nonfinite": ["C1.zero"]}, ruled=True),
                                   _paused(1, ["equal-ids"], 16_657, {"equal-ids": ["C0", "C10.zero"]}, group=group)],
          (0, 8658), trials=1152, tile_trials=32, evaluations=7, tile_reads=185)
    # Session 0's read 9, its last, has one set of ids in C1 and C0, launch indices 8 and 2888; C1's is not finite.
    scene(_AFTER, recs(2889, {8: _not_finite}), "CAP",
          [_paused(0, ["nonfinite"], 8, {"nonfinite": ["C1"]}, ruled=True)], (0, 9), trials=288, evaluations=2,
          tile_reads=0)
    return scenes


_BETWEEN = "two reads that differ, and between them one on their ids that is not finite"
_AFTER = "a read whose one earlier read on its ids is not finite"


def _leaves(x: Any, at: tuple = ()) -> Iterable[tuple]:
    """Every leaf of a JSON value, by its path; an empty list or object is one."""
    items = x.items() if isinstance(x, dict) else enumerate(x) if isinstance(x, list) else ()
    if not items or not x:
        yield at, x
    for k, v in items:
        yield from _leaves(v, (*at, k))


def _changed(x: Any, at: tuple, v: Any) -> Any:
    """A copy of a JSON value with the leaf at a path replaced."""
    if not at:
        return v
    out = dict(x) if isinstance(x, dict) else list(x)
    out[at[0]] = _changed(x[at[0]], at[1:], v)
    return out


def _another(v: Any) -> Any:
    """Another value of a leaf's own type, or for null, [] and {} a value where there is none."""
    return (not v if isinstance(v, bool) else v + 1 if isinstance(v, (int, float)) else
            ("c" if v[0] == "b" else "b") + v[1:] if v else 0)


def _bt_report(B: _Battery, sim: Mapping, plans: Mapping) -> None:
    scenes = _scenes(sim, plans)
    for c in scenes:
        probs = report_problems(c["rep"], c["camp"])
        B.chk(f"the report of {c['name']}: written by hand, it is the records'", probs == [], probs,
              cover=["report:ends"])
    bad, n = [], 0
    for c in scenes:
        rep = c["rep"]
        for at, v in _leaves({k: x for k, x in rep.items() if k != "identity"}):
            if at[0] == "set_aside" or at[-1] == "ruling_sha256" and v is not None:
                continue
            n += 1
            if not report_problems(_changed(rep, at, _another(v)), c["camp"]):
                bad.append((c["name"], at))
    B.chk(f"each of the {len(scenes)} reports with one value changed, {n} changes in all, is refused",
          bad == [] and n == 1180, (n, bad[:6]), cover=["report:values"])
    by = {c["name"]: c for c in scenes}
    B.chk("the difference that VERDICTS lists is the group that its pause names, the read that is not finite among "
          "its reads, and its owner not among those on whom it stands",
          reads_of_records(by[_BETWEEN]["camp"].records).unequal == [by[_BETWEEN]["rep"]["pauses"][1]["group"]])
    made = by[_AFTER]["camp"].records
    B.chk("a report counts among the reads with an earlier one the finite read whose one earlier read is not finite",
          [(made[k]["read_id"], made[k]["finite"], made[k]["equal_ids"]) for k in (8, 2888)]
          == [("C1|0|9", False, {"earlier": [], "differs": []}),
              ("C0|0|9", True, {"earlier": ["C1|0|9"], "differs": []})]
          and by[_AFTER]["rep"]["equal_ids"] == {"with_an_earlier_read": 9, "differing": 0}, made[2888]["equal_ids"])
    cap, fire = by["a cap"], by["a difference past C"]

    def probs(c: Mapping, rep: Mapping | None = None, **camp: Any) -> str:
        whole = {**vars(c["camp"]), **camp}
        return "; ".join(report_problems({**c["rep"], **(rep or {})}, Campaign(**{**whole, "monitors": None})))
    ident = cap["rep"]["identity"]
    B.chk("a report with a key more or less, of another schema, or of another identity is refused",
          all("keys" in probs(cap, x) for x in ({"more": 1}, {"schema": "s-report-v3"}))
          and report_problems({k: v for k, v in cap["rep"].items() if k != "cap"}, cap["camp"]) != []
          and report_problems([], cap["camp"]) != [] and report_problems(None, cap["camp"]) != []
          and "identity" in probs(cap, {"identity": {**ident, "pod_id": "another"}}))
    tail = by["the tail fires at the cap"]
    q, t = fire["rep"]["pauses"][0], tail["rep"]["pauses"][0]
    ruled = {"ruling_sha256": "a" * 64}
    done = by["a difference past C, ruled, and the run resumed"]
    held = by["a read held back, ruled, and the run resumed"]
    lame, shut, full = (by[x] for x in ("a read that is not finite", "the tail fires at the cap, ruled",
                                        "a read held back, nine trials above in the open tile"))
    wide = {**tail["rep"]["identity"], "cap_ms": 10_800_000}
    there = {"abandoned": ["C1.jsonl.abandoned"]}
    cases = {
        "a pause that is a list of its keys": (fire, {"pauses": [list(q)]}, {}, "keys"),
        "two unruled pauses": (lame, {"pauses": [*lame["rep"]["pauses"], _paused(1, ["rendering"], 5,
                                                                                 {"rendering": ["C1"]})],
                                      "standing": [0, 1]}, {}, "last event"),
        "a tail's pause before the records' end": (shut, {"pauses": [{**shut["rep"]["pauses"][0],
                                                                      "launch_index": 100}]},
                                                   {"invocations": [{"first_launch_index": x} for x in (0, 100)]},
                                                   "not the tail's"),
        "a tail's pause with reads left to launch": (tail, {
            "identity": wide, "cap": {**tail["rep"]["cap"], "cap_ms": 10_800_000, "hit": False}}, {"identity": wide},
                                                     "end_state is not the records'"),
        "a tail evaluated before the end": (full, {k: tail["rep"][k] for k in ("binomial_state", "counters")}, {},
                                            "the binomial's state"),
        "a set-aside that is no list": (cap, {"set_aside": {}}, {}, "set_aside"),
        "a tail set aside that is no list": (cap, {"set_aside": [{"C1.jsonl": 9, "x": 1}]}, there, "set_aside"),
        "a tail set aside of three parts": (cap, {"set_aside": [["C1.jsonl", 9, 9]]}, there, "set_aside"),
        "a tail set aside of true bytes": (cap, {"set_aside": [["C1.jsonl", True]]}, there, "set_aside"),
        "a tail set aside of half a byte": (cap, {"set_aside": [["C1.jsonl", 9.5]]}, there, "set_aside"),
        "a pause without its keys": (fire, {"pauses": [{k: v for k, v in q.items() if k != "tail"}]}, {}, "keys"),
        "a ruling that is no sha256": (done, {"pauses": [{**q, "ruling_sha256": "yes"}]}, {}, "no sha256"),
        "a pause left out": (fire, {"pauses": [], "standing": [], "end_state": "CAP"}, {}, "monitors'"),
        "a pause too many": (cap, {"pauses": [{**q, "launch_index": 26}], "standing": [0], "end_state": "PAUSE"}, {},
                             "monitors'"),
        "a pause past the records": (fire, {"pauses": [{**q, "launch_index": 200}]}, {}, "past the records"),
        "a pause before the last one": (fire, {"pauses": [q, {**q, "pause_id": 1, "launch_index": 5}]}, {},
                                        "before the"),
        "a launch index that is no number": (fire, {"pauses": [{**q, "launch_index": None}]}, {}, "launch index"),
        "a read after a pause in one invocation": (done, {"invocations": 1},
                                                   {"invocations": [{"first_launch_index": 0}]},
                                                   "same invocation"),
        "a read after a held one in one invocation": (held, {"invocations": 1},
                                                      {"invocations": [{"first_launch_index": 0}]},
                                                      "same invocation"),
        "an unruled pause that is not the last event": (done, {"pauses": [{**done["rep"]["pauses"][0],
                                                                           "ruling_sha256": None}],
                                                               "standing": [0], "end_state": "PAUSE"}, {},
                                                        "last event"),
        "a ruled pause called standing": (done, {"standing": [0]}, {}, "unruled pauses"),
        "COMPLETE with reads left": (cap, {"end_state": "COMPLETE"}, {}, "end_state is not the records'"),
        "CAP with the cap unspent": (by["a read that is not finite"], {
            "end_state": "CAP", "standing": [], "pauses": [{**by["a read that is not finite"]["rep"]["pauses"][0],
                                                            **ruled}]}, {}, "end_state is not the records'"),
        "PAUSE with no pause": (cap, {"end_state": "PAUSE"}, {}, "end_state is not the pauses'"),
        "an end that is none": (cap, {"end_state": "DONE"}, {}, "end_state is not the pauses'"),
        "a tail that fires and no pause": (tail, {"pauses": [], "standing": [], "end_state": "CAP"}, {},
                                           "no pause says so"),
        "two tails": (by["the tail fires at the cap, ruled"], {"pauses": [{**t, **ruled},
                                                                          {**t, **ruled, "pause_id": 1}]},
                      {}, "end_state is not the records'"),
        "a tail pause that no tail gives": (cap, {"pauses": [{**t, "launch_index": 27}], "standing": [0],
                                                  "end_state": "PAUSE"}, {}, "not the tail's"),
        "a held read past the run's last": (held, {"pauses": [{**held["rep"]["pauses"][0], "launch_index": 41}]}, {},
                                            "past the records"),
        "a tail set aside that is not there": (cap, {"set_aside": [["C1.jsonl", 9]]}, {}, "set_aside"),
        "a tail set aside of no bytes": (cap, {"set_aside": [["C1.jsonl", 0]]}, {"abandoned": ["C1.jsonl.abandoned"]},
                                         "set_aside"),
        "two tails set aside": (cap, {"set_aside": [["C1.jsonl", 9]] * 2}, {"abandoned": ["C1.jsonl.abandoned"]},
                                "set_aside"),
    }
    bad = [name for name, (c, rep, camp, words) in cases.items() if words not in probs(c, rep, **camp)]
    B.chk(f"{len(cases)} reports that no run leaves are refused, each for its own reason", bad == [],
          [(name, probs(*cases[name][:2], **cases[name][2])) for name in bad[:3]], cover=["report:forms"])
    lame_m, lines = len(lame["camp"].records), lambda *at: {"invocations": [{"first_launch_index": x} for x in at]}
    after = {x: len(by[x]["camp"].records) for x in ("a read that is not finite", "the tail fires at the cap",
                                                     "a read held back by the rendering's check")}
    bad = [(x, k, at) for x, m in after.items() for k, *at in ((1, 0, m), (1, 0, m, m, m), (2, 0, m, m), (2, 0, 3, m))
           if probs(by[x], {"invocations": k}, **lines(*at))]
    bad += [(c["name"], k, at) for c, k, *at in (
        (lame, 1, 0, 3), (lame, 1, 0, 3, lame_m), (lame, 0, 0, lame_m), (lame, 3, 0, lame_m), (lame, True, 0, lame_m),
        (lame, None, 0), (cap, 1, 0, 27), (cap, 2, 0), (shut, 2, 0, 108, 108),
        (by["the first read held back"], 0, 0, 0))
        if "invocations is not" not in probs(c, {"invocations": k}, **lines(*at))]
    B.chk("after a PAUSE the report stands through invocations that began at the records' end and read nothing "
          "(XB7's STOP); it does not after a CAP, nor where one began before that end, nor with a count that is none",
          bad == [] and len(after) == 3, bad[:4])
    B.chk("a tail that the last load set aside, with the file that holds it, is the runner's",
          all(probs(cap, {"set_aside": [["C1.jsonl", k]]}, **there) == "" for k in (1, 9)))
    odd = by["two reads on the same ids that differ"]
    rd = reads_of_records(odd["camp"].records)
    late = [{**rd.unequal[0], "stands_on": ["C0"]}]
    B.chk("an unruled pause stands, by kind, on the owners that the report gives it, an equal-ids one where its ids' "
          "difference stands now; a ruled one on none",
          unruled(fire["rep"], Reads({}, {}, {}, {})) == {"fidelity-ceiling": {"C1"}, "identity-bound": {"C1"}}
          and unruled(odd["rep"], rd) == {"equal-ids": {"C1", "C0"}}
          and unruled(odd["rep"], _with(rd, unequal=late)) == {"equal-ids": {"C0"}}
          and unruled(done["rep"], rd) == {}, unruled(odd["rep"], rd))


def _bt_cross(B: _Battery, sim: Mapping, plans: Mapping) -> None:
    recs = _campaign_records(sim, plans, S.FID_SAMPLE, 2907)                  # C1's sessions, and C0's first three
    B.chk("2,907 reads of two arms agree with each other and with their plans", cross_problems(recs, plans) == [],
          cross_problems(recs, plans)[:3])
    s, ri = next((int(r["session"]), r["read_index"]) for r in recs[2880:] if r["equal_ids"]["earlier"] == [])
    lined = 2880 + 9 * s + ri - 1                                             # C0's first read on ids of its own
    bare = 2880 + 9 * s                                                       # its read 1, on C1's ids
    zone = {"S": recs[9]["S"], "U": recs[9]["U"]}
    t = next(x for x in range(3) if "S" not in recs[9 * x + 8]["itinerary"][4:])
    lone = 2880 + 9 * t + 8                                                   # C0's read 9, on C1's ids
    lost = _linked([*recs[:9 * t + 8], _not_finite(recs[9 * t + 8]), *recs[9 * t + 9:]])
    gone = _linked([*recs[:bare], _not_finite(recs[bare])])
    B.chk("a read that is not finite agrees with the rest: the later read on its ids names it and does not differ "
          "from it, and one made after a finite read on its ids names that one and does not differ",
          [cross_problems(x, plans) for x in (lost, gone)] == [[], []]
          and [(lost[k]["read_id"], lost[k]["finite"]) for k in (9 * t + 8, lone)]
          == [(f"C1|{t}|9", False), (f"C0|{t}|9", True)]
          and lost[lone]["equal_ids"] == {"earlier": [f"C1|{t}|9"], "differs": []}
          and (gone[bare]["finite"], gone[bare]["equal_ids"]) == (False, {"earlier": [f"C1|{s}|1"], "differs": []}))

    def ids(k: int, v: str) -> dict:
        return {**recs[k], "ids_sha": v}

    def swapped(r: Mapping) -> dict:
        return {**r, "S": r["U"], "U": r["S"]}
    cases = {"another session's zones": (4, swapped(recs[4]), "zones"),
             "the zones in the other order": (4, {**recs[4], "present": recs[4]["present"][::-1]}, "zones"),
             "a zone with two answers": (9, {**recs[9], "label_ids_S": [40, 7, 7]}, "two answers"),
             "the other zone with two answers": (9, {**recs[9], "label_ids_U": [40, 7, 7]}, "two answers"),
             "a round that is not the plan's": (4, {**recs[4], "itinerary": recs[4]["itinerary"][1::-1]
                                                    + recs[4]["itinerary"][2:]}, "rounds"),
             "a round that is not the pick of record": (8, {**recs[8], "itinerary": recs[8]["itinerary"][:-1]
                                                            + ["U" if recs[8]["itinerary"][-1] == "S" else "S"]},
                                                        "rounds"),
             "a read with no pick, and one after it": (3, _not_finite(recs[3]), "no pick"),
             "ids not shared where the picks and the line are the same": (bare, ids(bare, "f" * 16), "ids shared"),
             "ids shared where the line differs": (lined, ids(lined, recs[9 * s + ri - 1]["ids_sha"]), "ids shared"),
             "an earlier read left out": (bare, {**recs[bare], "equal_ids": {"earlier": [], "differs": []}},
                                          "equal_ids"),
             "a difference that is none": (bare, {**recs[bare], "equal_ids": {"earlier": [f"C1|{s}|1"],
                                                                              "differs": [f"C1|{s}|1"]}},
                                           "equal_ids"),
             "a difference kept silent": (bare, {**recs[bare], "pick": "U" if recs[bare]["pick"] == "S" else "S"},
                                          "equal_ids"),
             "a read that is not finite said to differ": (bare, {**gone[bare], "equal_ids": {
                 "earlier": [f"C1|{s}|1"], "differs": [f"C1|{s}|1"]}}, "equal_ids"),
             "a read said to differ from one that is not finite": (lone, {**recs[lone], "equal_ids": {
                 "earlier": [f"C1|{t}|9"], "differs": [f"C1|{t}|9"]}}, "equal_ids")}
    bad = []
    for name, (k, r, words) in cases.items():
        got = cross_problems([*(lost if k == lone else recs)[:k], r, *recs[k + 1:]], plans)
        bad += [] if any(words in x for x in got) else [(name, got[:3])]
    B.chk(f"{len(cases)} ways in which records do not agree with each other are each found",
          bad == [] and recs[bare]["equal_ids"]["earlier"] == [f"C1|{s}|1"] and len(zone) == 2, bad[:3],
          cover=["records:cross"])


def _bt_folder(B: _Battery, sim: Mapping, plans: Mapping, root: Path) -> None:
    ident = _identity()
    recs = _campaign_records(sim, plans, S.FID_SAMPLE, 31)                    # three units closed and a fourth begun
    good = _store(root / "good", recs, ident, firsts=(0, 12))
    (good / "C1.jsonl.abandoned").write_bytes(b"{")
    c = load_campaign(good, plans)
    B.chk("a campaign's folder: its identity, 31 reads in launch order, three close lines, two invocations, a file "
          "set aside", c.identity == ident and c.identity_sha256 == _sha((good / "identity.json").read_bytes())
          and c.records == recs and c.closed == ["C1|0", "C1|1", "C1|2"] and c.abandoned == ["C1.jsonl.abandoned"]
          and [x["first_launch_index"] for x in c.invocations] == [0, 12]
          and c.files == {"C1.jsonl": _sha((good / "C1.jsonl").read_bytes())})
    full = _store(root / "unclosed", recs[:27], ident)
    lines = (full / "units.jsonl").read_text().splitlines(keepends=True)
    (full / "units.jsonl").write_text("".join(lines[:2]))
    B.chk("the last read's unit may be finished with no close line: the runner stopped between the two",
          load_campaign(full, plans).closed == ["C1|0", "C1|1"])
    empty = _store(root / "empty", [], ident, firsts=(0,))
    none = _store(root / "none", [], ident, firsts=())
    (none / "units.jsonl").unlink()
    (none / "invocations.jsonl").unlink()
    B.chk("a campaign with no read yet, with its first invocation or before it, loads",
          load_campaign(empty, plans).records == [] and load_campaign(none, plans).invocations == [])

    def text(name: str) -> str:
        return (good / name).read_text(encoding="utf-8")
    lines = {n: text(n).splitlines(keepends=True) for n in ("C1.jsonl", "units.jsonl", "invocations.jsonl")}

    def line(name: str, k: int, **more: Any) -> str:
        return "".join([*lines[name][:k], json.dumps({**json.loads(lines[name][k]), **more}) + "\n",
                        *lines[name][k + 1:]])
    hashes = json.loads(lines["units.jsonl"][1])["record_sha256"]
    wrong = [{"first_launch_index": x} for x in (3, 32)]
    r4 = recs[4]
    cases = {
        "no identity": ({"identity.json": None}, "identity.json"),
        "an identity that is no JSON": ({"identity.json": "{"}, "identity.json"),
        "an identity with a number that is none": ({"identity.json": text("identity.json").replace("10800000",
                                                                                                   "NaN")},
                                                   "ValueError"),
        "an identity of another rule": ({"identity.json": json.dumps({**ident, "read_window": 1})}, "SchemaError at"),
        "a self-test's identity": ({"identity.json": json.dumps({**ident, "stage": "selftest"})}, "selftest stage"),
        "a file of no name of x's": ({"C2.jsonl": ""}, "no name of x's"),
        "a torn write": ({"identity.json.tmp": "{"}, "left torn"),
        "a last line that is cut": ({"C1.jsonl": text("C1.jsonl")[:-1]}, "its last line is cut"),
        "a line that is no JSON": ({"C1.jsonl": text("C1.jsonl") + "x\n"}, "line 31 does not parse"),
        "a number that is none": ({"C1.jsonl": text("C1.jsonl").replace('"duration_ms":300', '"duration_ms":NaN', 1)},
                                  "line 0 does not parse"),
        "a record that the schema refuses": ({"C1.jsonl": line("C1.jsonl", 4, margin=r4["margin"] + 1)},
                                             "SchemaError at record C1|0|5"),
        "another owner's read": ({"C0.jsonl": lines["C1.jsonl"][30], "C1.jsonl": "".join(lines["C1.jsonl"][:30])},
                                 "another owner's"),
        "a read twice": ({"C1.jsonl": text("C1.jsonl") + lines["C1.jsonl"][3]}, "a read twice"),
        "a read missing": ({"C1.jsonl": "".join(lines["C1.jsonl"][:3] + lines["C1.jsonl"][4:])}, "first reads"),
        "two reads in the other order": ({"C1.jsonl": "".join([*lines["C1.jsonl"][:4], *lines["C1.jsonl"][5:3:-1],
                                                               *lines["C1.jsonl"][6:]])}, "first reads"),
        "a launch index that is another's": ({"C1.jsonl": line("C1.jsonl", 30, launch_index=31)}, "first reads"),
        "records that do not agree": ({"C1.jsonl": line("C1.jsonl", 30,
                                                        equal_ids={"earlier": ["C1|0|1"], "differs": []})},
                                      "do not agree"),
        "a close line that the schema refuses": ({"units.jsonl": line("units.jsonl", 1, unit_id="C1|7")},
                                                 "units.jsonl: SchemaError"),
        "close lines out of order": ({"units.jsonl": "".join(lines["units.jsonl"][1:])}, "first units"),
        "a close line over other bytes": ({"units.jsonl": line("units.jsonl", 1,
                                                               record_sha256=["0" * 64, *hashes[1:]])},
                                          "not those on disk"),
        "a finished unit with no close line": ({"units.jsonl": "".join(lines["units.jsonl"][:2])}, "no close line"),
        "no close line at all": ({"units.jsonl": None}, "no close line"),
        "a unit begun with the one before it open": ({"C1.jsonl": "".join(lines["C1.jsonl"][:28]),
                                                      "units.jsonl": "".join(lines["units.jsonl"][:2])},
                                                     "no close line"),
        "an invocation line that the schema refuses": ({"invocations.jsonl": line("invocations.jsonl", 1,
                                                                                  resumed=False)},
                                                       "invocations.jsonl: SchemaError"),
        "a first invocation that does not begin at 0": ({"invocations.jsonl": line("invocations.jsonl", 0,
                                                                                   **wrong[0])},
                                                        "at launch index 0"),
        "an invocation past the records": ({"invocations.jsonl": line("invocations.jsonl", 1, **wrong[1])},
                                           "past the"),
        "reads and no invocation": ({"invocations.jsonl": None}, "no invocation line"),
    }
    bad = []
    for k, (name, (change, words)) in enumerate(cases.items()):
        d = root / f"bad{k}"
        d.mkdir()
        for p in good.iterdir():
            if p.name not in change:
                (d / p.name).write_bytes(p.read_bytes())
        for n, x in change.items():
            if x is not None:
                (d / n).write_text(x, encoding="utf-8")
        said = ""
        try:
            load_campaign(d, plans)
        except AnlRefusal as e:
            said = str(e)
        bad += [] if words in said and str(r4["margin"] + 1) not in said else [(name, said)]
    B.chk(f"{len(cases)} folders that the runner does not leave are refused, each for its own reason and with no "
          "margin in the words", bad == [], bad[:3], cover=["folder:refused"])
    for name in ("linked", "nested"):
        (root / name).mkdir()
        for p in good.iterdir():
            if (name, p.name) != ("linked", "C1.jsonl"):
                (root / name / p.name).write_bytes(p.read_bytes())
    (root / "linked" / "C1.jsonl").symlink_to(good / "C1.jsonl")
    (root / "nested" / "C0.jsonl.abandoned").mkdir()
    B.chk("no folder, a file in a folder's place, and a link or a folder in a file's place are refused",
          _refused(lambda: load_campaign(root / "absent", plans), "no campaign folder")
          and _refused(lambda: load_campaign(good / "C1.jsonl", plans), "no campaign folder")
          and all(_refused(lambda x=x: load_campaign(root / x, plans), "not a regular file")
                  for x in ("linked", "nested")))
    law = invocation_problems
    at = [{"first_launch_index": x} for x in (0, 9, 5)]
    B.chk("invocations: none begins before the one before it, and one may begin where the records end",
          law(20, at) == ["one begins before its predecessor"] and law(9, at[:2]) == [] and law(0, []) == []
          and law(0, at[:1]) == [])
    (root / "plans.jsonl").write_bytes((REPO / PLANS_REL).read_bytes() + b"\n")
    source = [plans[s]["sigma"] for s in range(320)]
    B.chk("the plans are the plans of record, and no others; sessions s and s + 160 share a source, and no other two",
          list(plans) == [plans[s]["s"] for s in range(320)] == list(range(320))
          and source[:160] == source[160:] and len(set(source)) == 160
          and _refused(lambda: load_plans(root / "plans.jsonl"), "not G-POOL (x)'s")
          and _refused(lambda: load_plans(root / "absent"), "the plans"))


# ===================================================================================================================
# 15. The battery: what stands beside the records, whole runs from files, the commands, the module itself
# ===================================================================================================================
def _lock_text(ident: Mapping, **more: str) -> str:
    """A made-up lock: what the analyzer reads of LOCK-x, one way each."""
    part = {"head": "# made up\n", "lock": f"{LOCK_LINE}\n", "cap": f"  cap_ms: {ident['cap_ms']}\n",
            "analyzer": f"the analyzer `{analyzer_sha256()}`\n",
            "package": f"| the package | `{ident['package_sha256']}` |\n",
            "closure": f"{ident['closure_sha256']}\n"}
    return "".join({**part, **more}.values())


def _lay(root: Path, records: Sequence[Mapping], end: str, *, pauses: Sequence = (), firsts: Sequence = (0,),
         later: Sequence = (), cap: int = 10_800_000, state: Mapping | None = None,
         counters: Mapping | None = None) -> dict:
    """A campaign's files as they stand before VERDICTS; gives ``run_verdicts``'s arguments. ``later``: where the
    invocations after the report began."""
    root.mkdir(parents=True)
    ident = _identity(cap_ms=cap)
    text = _lock_text(ident)
    ident["lock_sha256"] = _sha(text.encode())
    (root / "LOCK.md").write_text(text, encoding="utf-8")
    start = root / "starts" / "aaaaaaaaaaaa"
    start.mkdir(parents=True)
    (start / "harness_outputs.json").write_text('{"made": "up"}', encoding="utf-8")
    rec = {"schema": START_SCHEMA, "status": "PASS", "container_start_sha256": "a" * 64,
           "pins": {k: ident[k] for k in START_PINS},
           "fixed": {"differing": 0, "digest_given_again": True},
           "harness": {"digest": "0" * 64, "file_sha256": _sha(b'{"made": "up"}')}}
    (start / "start.json").write_text(json.dumps(rec), encoding="utf-8")
    _store(root / "campaign", records, ident, firsts=(*firsts, *later), start=_sha(json.dumps(rec).encode()))
    rep = json.dumps(_report(records, ident, end, pauses=pauses, invocations=len(firsts), state=state,
                             counters=counters))
    (root / "report.json").write_text(rep, encoding="utf-8")
    (root / "stop.json").write_text(json.dumps({"schema": PI_STOP_SCHEMA, "unit": "x", "date": "2027-01-09",
                                                "words": "Stop it here.", "report_sha256": _sha(rep.encode())}),
                                    encoding="utf-8")
    return {"campaign": root / "campaign", "report": root / "report.json", "lock": root / "LOCK.md",
            "starts": root / "starts", "date": "2027-01-10", "out_dir": root / "out",
            "pi_stop": root / "stop.json" if end == "PAUSE" else None}


def _bt_beside(B: _Battery, root: Path) -> None:
    ident = _identity()
    good = _lock_text(ident)
    ident["lock_sha256"] = _sha(good.encode())
    mine = analyzer_sha256()
    bad = []
    other = {"another lock": ("the identity names", {"head": "#\n"}),
             "no line that it is the lock": (LOCK_LINE, {"lock": ""}),
             "that line twice": (LOCK_LINE, {"lock": f"{LOCK_LINE}\n{LOCK_LINE}\n"}),
             "that line within a sentence": (LOCK_LINE, {"lock": f"It says {LOCK_LINE}\n"}),
             "no cap": ("cap", {"cap": ""}), "two caps": ("cap", {"cap": "cap_ms: 10800000\ncap_ms: 10800000\n"}),
             "another cap": ("cap", {"cap": "cap_ms: 10800001\n"}),
             "a cap with a word": ("cap", {"cap": "cap_ms: 10800000 ms\n"}),
             "no analyzer": ("this analyzer", {"analyzer": ""}),
             "the analyzer in short": ("this analyzer", {"analyzer": f"`{mine[:8]}…{mine[-4:]}`\n"}),
             "the analyzer within a word": ("this analyzer", {"analyzer": f"x{mine}\n"}),
             "no package": ("the package by", {"package": ""}), "no closure": ("closure", {"closure": ""})}
    for name, (words, more) in other.items():
        text = _lock_text(ident, **more).encode()
        held = ident if name == "another lock" else {**ident, "lock_sha256": _sha(text)}
        got = lock_problems(text, held, mine)
        bad += [] if len(got) == 1 and words in got[0] else [(name, got)]
    B.chk(f"the lock: its sha256, its own line, its cap and the three sha256s it must name; {len(other)} others "
          "refused, each for the one thing that it lacks",
          lock_problems(good.encode(), ident, mine) == [] and bad == [],
          bad[:3],
          cover=["input:lock"])
    laid = _lay(root / "starts", _BEGUN[0], "CAP", cap=300 * 27)
    camp = load_campaign(laid["campaign"], _BEGUN[1])
    folder = laid["starts"] / "aaaaaaaaaaaa"
    rec = json.loads((folder / "start.json").read_text())
    B.chk("every invocation's start: its record, passed, under the campaign's pins, its harness's outputs beside it",
          starts_of(laid["starts"], camp) == {"aaaaaaaaaaaa": _sha((folder / "start.json").read_bytes())})
    bad = []
    fixed, form = rec["fixed"], "form"
    for k, (words, more) in enumerate((("did not pass", {"status": "STOP"}), ("did not pass", {"schema": "s-start"}),
                                       ("did not pass", {"fixed": {**fixed, "differing": 1}}),
                                       ("did not pass", {"fixed": {**fixed, "digest_given_again": False}}),
                                       *(("other pins", {"pins": {**rec["pins"], x: "0"}}) for x in START_PINS),
                                       (form, {"pins": None}), (form, {"pins": {}}), (form, {"fixed": {}}),
                                       (form, {"harness": {}}),
                                       ("harness outputs", {"harness": {"file_sha256": "0"}}))):
        d = root / f"start{k}" / "aaaaaaaaaaaa"
        d.mkdir(parents=True)
        (d / "harness_outputs.json").write_bytes((folder / "harness_outputs.json").read_bytes())
        text = json.dumps({**rec, **more})
        (d / "start.json").write_text(text, encoding="utf-8")
        c = Campaign(**{**vars(camp), "invocations": [{"start_sha256": _sha(text.encode())}]})
        bad += [] if _refused(lambda: starts_of(d.parent, c), words) else [(k, words)]
    (root / "bare").mkdir()
    for name in ("bbbbbbbbbbbb", "aaaaaaaaaaaa"):                             # the record in another start's folder
        (root / "moved" / name).mkdir(parents=True)
        for p in folder.iterdir():
            (root / "moved" / name / p.name).write_bytes(p.read_bytes())
    (root / "moved" / "cccccccccccc").mkdir()
    (root / "moved" / "cccccccccccc" / "start.json").write_text("[]", encoding="utf-8")                # no object
    both = starts_of(root / "moved", camp)
    (root / "moved" / "aaaaaaaaaaaa" / "start.json").unlink()
    B.chk("a start that did not pass (four ways), one under another pin (each of six), one of another form, one "
          "whose harness's outputs are not its record's, and one with no record, or with it in another start's "
          "folder alone, are refused", bad == [] and len(START_PINS) == 6 and list(both) == ["aaaaaaaaaaaa"]
          and _refused(lambda: starts_of(root / "moved", camp), "no record here")
          and _refused(lambda: starts_of(root / "bare", camp), "no record here"), bad, cover=["input:starts"])
    seen = []
    for name, gave in (("same", '{"made": "up"}'), ("other", '{"made": "down"}')):       # the campaign's second start
        d = root / name / "bbbbbbbbbbbb"
        d.mkdir(parents=True)
        (root / name / "aaaaaaaaaaaa").mkdir()
        for p in folder.iterdir():
            (root / name / "aaaaaaaaaaaa" / p.name).write_bytes(p.read_bytes())
        (d / "harness_outputs.json").write_text(gave, encoding="utf-8")
        text = json.dumps({**rec, "container_start_sha256": "b" * 64,
                           "harness": {"file_sha256": _sha(gave.encode())}})
        (d / "start.json").write_text(text, encoding="utf-8")
        ran = [*camp.invocations, {"start_sha256": _sha(text.encode())}, *camp.invocations]
        two = Campaign(**{**vars(camp), "invocations": ran})
        seen.append(_refused(lambda: starts_of(d.parent, two), "the same harness outputs") or sorted(
            starts_of(d.parent, two)))
    B.chk("a campaign over two starts: each is held to its record, and both gave the same harness outputs or the "
          "campaign is refused", seen == [["aaaaaaaaaaaa", "bbbbbbbbbbbb"], True], seen)
    stop = {"schema": PI_STOP_SCHEMA, "unit": "x", "date": "2027-01-09", "words": "Stop.", "report_sha256": "r"}
    none = {"schema": NOT_RUN_RECORD_SCHEMA, "unit": "x", "date": "2027-01-09", "words": "No pod.", "cause": "pi",
            "launched": True}
    broken = ({"schema": "x"}, {"unit": "s"}, {"date": "2027-1-9"}, {"date": "20270109"}, {"date": "2027-02-30"},
              {"date": None}, {"words": " "}, {"words": 3}, {"more": 1})
    B.chk("the PI's stop record names this report, a NOT-RUN record its cause and whether the campaign was launched, "
          "which no gate that did not pass comes after; each holds a date and words, and nothing else",
          pi_stop_problems(stop, "r") == not_run_problems(none) == not_run_problems({**none, "launched": False})
          == not_run_problems({**none, "cause": "gate", "launched": False}) == []
          and [len(not_run_problems({**none, **x})) for x in ({"cause": "gate"}, {"launched": 1}, {"launched": None},
                                                              {"cause": "cap", "launched": 0})] == [1, 1, 1, 2]
          and all(pi_stop_problems({**stop, **x}, "r") and not_run_problems({**none, **x}) for x in broken)
          and pi_stop_problems(stop, "q") and not_run_problems({**none, "cause": "cap"}) and pi_stop_problems([], "r")
          and pi_stop_problems(None, "r") and not_run_problems(None)
          and "keys" in not_run_problems({k: v for k, v in none.items() if k != "cause"})[0]
          and is_date("2027-02-30") is False and is_date("2027-02-28") is True
          and pi_stop_problems({k: v for k, v in stop.items() if k != "report_sha256"}, "r"), cover=["input:records"])
    B.chk("the package's sha256 is m's form over its files in order",
          package_sha256() == _sha(b"".join(f"{PACKAGE_REL}/{p}\n{len(d)}\n".encode() + d for p, d in sorted(
              (q.name, q.read_bytes()) for q in (REPO / PACKAGE_REL).iterdir() if q.suffix == ".py"))))


def _bt_outputs(B: _Battery, root: Path) -> None:
    import subprocess
    root.mkdir()
    a, b = root / "a.json", root / "deep" / "b.json"
    first = write_once([(a, "1\n"), (b, "2\n")])
    again = write_once([(a, "1\n")])
    clash = _refused(lambda: write_once([(root / "c.json", "3\n"), (a, "9\n")]), "a.json exists")
    B.chk("an output is written once: again the same bytes are identical, other bytes are refused and nothing beside "
          "them is written", [x[:2] for x in first] == [("a.json", "written"), ("b.json", "written")]
          and again == [("a.json", "identical", _sha(b"1\n"))] and clash and a.read_text() == "1\n"
          and sorted(p.name for p in root.iterdir()) == ["a.json", "deep"] and [p.name for p in b.parent.iterdir()]
          == ["b.json"], (first, again))
    real = os.link

    def late(src: Any, dst: Any) -> None:                                     # another writer, between check and link
        Path(dst).write_text("other\n", encoding="utf-8")
        real(src, dst)
    try:
        os.link = late
        raced = _refused(lambda: write_once([(root / "r.json", "3\n")]), "r.json exists")
    finally:
        os.link = real
    B.chk("where another writer comes first with other bytes, they stand and the output is refused",
          raced and (root / "r.json").read_text() == "other\n" and not list(root.glob(".*")))
    B.chk("a number that is not finite goes into no output", _refused(lambda: json_text({"x": math.inf}), "finite",
                                                                      AnlStop)
          and json_text({"b": 1, "a": "§"}) == '{\n "a": "§",\n "b": 1\n}\n')
    repo = root / "deep"
    git = ["git", "-C", str(repo), "-c", "user.name=standin", "-c", "user.email=standin", "-c",
           "commit.gpgsign=false",
           "-c", "core.hooksPath=/dev/null"]
    for args in (["init", "-q"], ["add", "b.json"], ["commit", "-q", "-m", "x"]):
        subprocess.run([*git, *args], check=True, capture_output=True)
    (repo / "new.json").write_text("4\n")
    clean = uncommitted(["b.json"], repo)
    b.write_text("5\n")
    B.chk("committed means HEAD's bytes on disk: not a changed file, a new one or an absent one",
          clean == [] and uncommitted(["b.json", "new.json", "gone.json"], repo)
          == ["b.json", "new.json", "gone.json"])
    asked: list = []

    def held(rels: Iterable[str]) -> list:
        asked.append(list(rels))
        return []
    of = [REPO / SPEC_REL, REPO / "data/x/pool"]
    pool = [f"data/x/pool/{n}" for n in sorted(p.name for p in (REPO / "data/x/pool").iterdir())]
    there = destination(None, VERDICTS_DIR_REL, of, committed=held)
    B.chk("of record an output goes to its own place, and only from committed files of the repository: the analyzer, "
          "each input and each file of a folder", there == REPO / VERDICTS_DIR_REL and len(asked) == 1
          and [*asked[0][:2], *sorted(asked[0][2:])] == [ANALYZER_REL, SPEC_REL, *pool] and len(pool) == 2
          and _refused(lambda: destination(None, VERDICTS_DIR_REL, [root / "a.json"], committed=held),
                       "of this repository")
          and _refused(lambda: destination(None, VERDICTS_DIR_REL, of, committed=lambda r: list(r)[:1]),
                       ANALYZER_REL),
          asked)
    was, other = globals()["REPO"], root / "repo"
    (other / "in" / "deep").mkdir(parents=True)
    for x in ("one.json", "deep/two.json"):
        (other / "in" / x).write_text("{}", encoding="utf-8")
    asked.clear()
    try:
        globals()["REPO"] = other
        there = destination(None, "out", [other / "in"], committed=held)
    finally:
        globals()["REPO"] = was
    B.chk("a folder's files are asked for however deep they stand, and no folder is", there == other / "out"
          and sorted(asked[0]) == ["in/deep/two.json", "in/one.json", ANALYZER_REL], asked)
    B.chk("an --out folder is outside the repository, and asks for no commit",
          destination(str(root), VERDICTS_DIR_REL, [root / "a.json"], committed=lambda r: ["x"]) == root.resolve()
          and all(_refused(lambda p=p: destination(str(p), VERDICTS_DIR_REL, [], committed=held),
                           "inside the repository")
                  for p in (REPO, REPO / "data/x/pool/y")))
    (root / VERDICTS_NAME).write_text("{}")
    B.chk("a unit has one outcome", _refused(lambda: one_outcome(root, VERDICTS_NAME), "one outcome")
          and one_outcome(root, NOT_RUN_NAME) is None)


def _bt_whole(B: _Battery, sim: Mapping, plans: Mapping, spans: Mapping, root: Path) -> None:
    """A campaign that ended COMPLETE, from its files to its two outputs, each figure held to the second writing."""
    near = {11, 17, 318}                                                      # sampled sessions that differ by 6/128
    recs = _campaign_records(sim, plans, S.FID_SAMPLE, delta=lambda o, s, ri: 6 / 128 if s in near else 0.0)
    above = sum(r["fidelity"]["exceeds_tau"] for r in recs if r["fidelity"])    # on whole levels the flag is the rule
    raw4 = {a: [(r["session"], r["read_index"]) for r in recs if r["owner"] == a and r["fidelity"]
                and r["fidelity"]["exceeds_tau4"]] for a in S.ARMS}
    args = _lay(root / "complete", recs, "COMPLETE", firsts=(0, 12_000), state={
        "trials": 1152, "above": above, "evaluations": 8})
    res = run_verdicts(**args)
    verd, sec = (json.loads((args["out_dir"] / n).read_text(encoding="utf-8"))
                 for n in (VERDICTS_NAME, SECONDARY_NAME))
    slow = _slow(lambda o, s, ri: (float(sim["margin"][o][s, ri]), "S" if sim["margin"][o][s, ri] > 0 else "U"))
    bad = []
    for name, w in slow.items():
        if name not in verd["figures"]:
            continue
        for which, f, drop in (("row", verd["figures"][name], set()),
                               ("TAU/4", verd["tau4_row"]["figures"][name], None)):
            if drop is None:
                a, b = {**MARGINS, **SHARES}[name][1:]
                flags = set(raw4[a]) | set(raw4[b])
                drop = {s for s, ri in flags if (ri == slow["first_read"].get(s) if name in MARGINS else ri > 1)}
            pairs = {s: d for s, d in w["pairs"].items() if s not in drop}
            mean = sum(pairs.values()) / len(pairs)
            want = {"mean": mean, "sd": (sum((d - mean) ** 2 for d in pairs.values()) / len(pairs)) ** 0.5,
                    "n": len(pairs)}
            if name != "picks-ten":
                lo, hi, passed = _slow_interval(pairs, w["key"])
                word = CERTIFIED if mean > 0 and lo > 0 else AWAY if mean < 0 and hi < 0 else NEITHER
                want |= {"ci": [lo, hi], "level": 95, "resamples": 4000, "passed_over": passed, "word": word}
            bad += [] if _near(f, want) else [(name, which, f, want)]
    B.chk("a COMPLETE campaign from its files: every figure of VERDICTS and of its TAU/4 row is the second writing's",
          bad == [] and len(verd["figures"]) == len(verd["tau4_row"]["figures"]) == 7 and 0 < above < 108,
          (bad[:2], above),
          cover=["run:complete"])
    B.chk("its secondary DVs are the second writing's, whole",
          _near(sec["course"], slow["course"]) and _near(sec["share_of_S_by_read"], slow["shares"])
          and sec["first_pick_of_S_at_read"] == {**{str(k): n for k, n in zip(range(1, 10), slow["first"])},
                                                 "no pick of S": slow["first"][9], "contacted": slow["contacted"]}
          and sec["claim"].startswith("none"), cover=["run:secondary"])
    f = {k: Est(v["mean"], *v["ci"], v["sd"], v["n"], 0) for k, v in verd["figures"].items() if "ci" in v}
    hand = {which: _hand_sentence(spans, which, tuple(verd["figures"][x]["word"] for x in names),
                                  tuple(f[x] for x in names), slow["contacted"])[0]
            for which, names in (("CALIBRATION", ("value", "line")), ("PICKS", ("picks-value", "picks-line")))}
    rep = json.loads(Path(args["report"]).read_text())
    B.chk("its sentences are §5's with its own numbers; its tuple, its states and its causes agree",
          verd["sentences"] == hand and verd["tuple"] == ["CALIBRATED", "PICKS-LINE-ONLY"]
          == list(verd["states"].values())
          and verd["causes"] == {"CALIBRATION": None, "PICKS": None} and verd["contacted"] == {"sessions": 240,
                                                                                               "floor": 120}
          and all(v == {"usable": True, "causes": []} for v in verd["usable"].values()) and len(verd["usable"]) == 7,
          (verd["tuple"], verd["sentences"]))
    B.chk("it says what it read: the lock, the report and its end, the campaign's files, the start, the dropped "
          "reads, the reads on equal ids, and the secondary output's sha256",
          verd["lock"] == {"name": "LOCK.md", "sha256": _sha(Path(args["lock"]).read_bytes())}
          and verd["report"] == {"name": "report.json", "sha256": _sha(Path(args["report"]).read_bytes()),
                                 "end_state": "COMPLETE"}
          and verd["campaign"] == {"identity_sha256": _sha((args["campaign"] / "identity.json").read_bytes()),
                                   "files": {f"{o}.jsonl": _sha((args["campaign"] / f"{o}.jsonl").read_bytes())
                                             for o in S.OWNERS},
                                   "closed_units": 2240, "invocations": 2, "after_the_report": 0,
                                   "starts": {"aaaaaaaaaaaa": _sha(
                                       (args["starts"] / "aaaaaaaaaaaa" / "start.json").read_bytes())}}
          and verd["runner"] == {k: rep[k] for k in verd["runner"]} and len(verd["runner"]) == 7
          and verd["pi_stop"] is None and verd["date"] == "2027-01-10" and verd["unit"] == "x"
          and verd["tau4_row"]["reads_dropped"] == {a: len(v) for a, v in raw4.items()}
          and sum(map(len, raw4.values())) == 108 and verd["equal_ids"] == {**rep["equal_ids"], "differences": []}
          and verd["secondary"] == {"name": SECONDARY_NAME, "sha256": _sha((args["out_dir"] / SECONDARY_NAME)
                                                                          .read_bytes())}
          and verd["readings"] == sec["readings"] == READINGS and verd["made_with"] == sec["made_with"] == {
              "python": "%d.%d.%d" % sys.version_info[:3], "numpy": np.__version__}, verd["campaign"])
    B.chk("what the command prints is the tuple and the two outputs' names and sha256s, and no figure",
          outcome_line(res) == "OUTCOME (CALIBRATED, PICKS-LINE-ONLY): " + "; ".join(
              f"{n} written, sha256 {_sha((args['out_dir'] / n).read_bytes())}"
              for n in (SECONDARY_NAME, VERDICTS_NAME)),
          outcome_line(res))
    B.chk("run again it finds its outputs identical; a second outcome, or a date that is none, is refused",
          [x[1] for x in run_verdicts(**args)["outputs"]] == ["identical", "identical"]
          and _refused(lambda: run_verdicts(**{**args, "date": "10 January"}), "no calendar date")
          and _refused(lambda: run_verdicts(**{**args, "date": "2027-01-11"}), "exists with other bytes"))
    ident = json.loads((args["campaign"] / "identity.json").read_text())
    camp = _camp(recs, ident, (0, 12_000))

    def law(rep: Mapping, **more: Any) -> str:
        return "; ".join(report_problems(rep, Campaign(**{**vars(camp), **more})))
    good = "; ".join(report_problems(rep, camp))                              # and the monitors stay with ``camp``
    used = rep["cap"]["used_ms"]
    low = {**ident, "cap_ms": used}
    spent = {**rep, "identity": low, "cap": {"cap_ms": used, "used_ms": used, "hit": True}}
    after = {**rep, "pauses": [_paused(0, ["rendering"], 19_200, {"rendering": ["C10.zero"]}, ruled=True)]}
    more = [*camp.invocations, {"first_launch_index": 19_200}]
    B.chk("at the last read: COMPLETE also where it reaches the cap, and then no CAP; no COMPLETE with a close line "
          "to come, or with an invocation after it; and no pause for a read past the last",
          good == law(spent, identity=low) == "" and "invocations is not" in law(rep, invocations=more)
          and "end_state is not the records'" in law({**spent, "end_state": "CAP"}, identity=low)
          and "end_state is not the records'" in law(rep, closed=camp.closed[:-1])
          and "not the pause of the read it held back" in law(after), (good, law(after)))
    hot = [{**_record(sim, plans, S.FID_SAMPLE, "C10", r["session"], r["read_index"], k, 0.25),
            "equal_ids": r["equal_ids"]} if r["owner"] == "C10" and r["session"] in (313, 315) else r
           for k, r in enumerate(recs)]                                       # 18 of the stage's last 32 trials
    tried = [r for r in hot if r["fidelity"]]
    many, last = (sum(r["fidelity"]["exceeds_tau"] for r in x) for x in (tried, tried[-32:]))
    q = _paused(0, ["fidelity-binomial"], 19_200, {"fidelity-binomial": ["C10"]}, tail=True, batch={
        "first_launch_index": tried[-32]["launch_index"], "last_launch_index": tried[-1]["launch_index"], "k": last,
        "n": 32, "arms": ["C10"]})
    heat = _camp(hot, ident, (0, 12_000))
    ends = {end: _report(hot, ident, end, pauses=p, invocations=2, counters={"fidelity-binomial": 1}, state={
        "trials": 1152, "above": many, "evaluations": 8, "fires": 1}) for end, p in (
            ("PAUSE", [q]), ("COMPLETE", [{**q, "ruling_sha256": "a" * 64}]))}
    said = {end: report_problems(x, heat) for end, x in ends.items()}
    B.chk("a tail that fires after the last read: a PAUSE, and COMPLETE once it is ruled; with no pause for it, "
          "neither", said == {"PAUSE": [], "COMPLETE": []} and last >= 18 and report_problems(
              {**ends["COMPLETE"], "pauses": []}, heat) == ["the tail fires, and no pause says so"], (said, last))
    at = {r["read_id"]: k for k, r in enumerate(recs)}
    new = list(recs)
    hurt = new[at["C0|11|1"]] = _lame(recs[at["C0|11|1"]])
    rd = reads_of_records(new)
    ruled, held = outcome(rd), outcome(rd, {"nonfinite": ["C0"], "identity-bound": ["C0"]})
    B.chk("a re-computation that is not finite: with its pause ruled its arm is usable and both states stand; "
          "unruled, the arm is paused (XA6)", ruled["standing"] == {o: [] for o in S.OWNERS}
          and hurt["finite"] and not hurt["fidelity"]["finite"]
          and [ruled["states"], sentences_of(ruled)] == [verd["states"], hand]
          and held["standing"] == {o: ["paused"] if o == "C0" else [] for o in S.OWNERS}
          and set(held["states"].values()) == {INDETERMINATE}, (ruled["standing"], held["standing"]))
    # the seat's five rows for a read that is not finite, each on ids that its owners and no other read
    shared: dict = {}
    for r in recs:
        shared.setdefault((r["session"], r["read_index"], r["ids_sha"]), []).append(r["owner"])

    def without(rows: Iterable[tuple]) -> tuple[list, list]:
        """The records with each row's reads not finite, and the launch indices of those, in order."""
        new, gone = list(recs), []
        for owners, lost in rows:
            s, ri = next(k[:2] for k, v in shared.items() if set(v) == set(owners))
            gone += [at[f"{o}|{s}|{ri}"] for o in lost]
        for k in gone:
            new[k] = _not_finite(recs[k])
        return new, sorted(gone)
    bad = []
    for owners, lost in _NO_VALUE:
        o = outcome(reads_of_records(without([(owners, lost)])[0]))
        arm = lost[0] in STATE_ARMS
        ok = (o["standing"] == {x: ["nonfinite"] if x in lost else [] for x in S.OWNERS}
              and set(o["causes"].values()) == ({"nonfinite"} if arm else {None})
              and (set(o["states"].values()) == {INDETERMINATE} if arm else
                   [o["states"], sentences_of(o)] == [verd["states"], hand]))
        bad += [] if ok else [(lost, o["standing"])]
    B.chk("the seat's five rows on this campaign's records, 11 cases: the read's owner alone is not usable, and the "
          "states and sentences stand but where it is C1's, C0's or Cs's", bad == [], bad[:2],
          cover=["text1:not-finite-records"])
    new, gone = without(_NO_VALUE[i] for i in (7, 10))
    on = [recs[k]["owner"] for k in gone]
    stops = [_paused(i, ["nonfinite"], k, {"nonfinite": [o]}, ruled=True) for i, (k, o) in enumerate(zip(gone, on))]
    lost = _lay(root / "not-finite", new, "COMPLETE", pauses=stops, firsts=(0, *(k + 1 for k in gone)),
                counters={"nonfinite": 3}, state={"trials": 1152, "above": above, "evaluations": 8})
    res = run_verdicts(**lost)
    got = json.loads((lost["out_dir"] / VERDICTS_NAME).read_text(encoding="utf-8"))
    B.chk("on disk, its two zero branches not finite on C0's ids and its no-line branch on Cs's, each pause ruled: "
          "the three branches alone are not usable, no difference stands, and the rest is the whole campaign's",
          _linked(new) == new and on == ["C1.zero", "C1.none", "C10.zero"] and res["tuple"] == verd["tuple"]
          and all(got[k] == verd[k] for k in ("states", "causes", "sentences", "figures", "tau4_row", "contacted",
                                              "equal_ids"))
          and {o: v["causes"] for o, v in got["usable"].items()}
          == {o: ["nonfinite"] if o in on else [] for o in S.OWNERS}, got["usable"], cover=["run:not-finite"])


def _bt_short(B: _Battery, sim: Mapping, plans: Mapping, spans: Mapping, root: Path) -> None:
    """Campaigns that ended before their last read; what is refused; the commands."""
    cap = _lay(root / "cap", _BEGUN[0], "CAP", cap=300 * 27, state={"tile_reads": 27})
    res = run_verdicts(**cap)
    doc = json.loads((cap["out_dir"] / NOT_RUN_NAME).read_text(encoding="utf-8"))
    B.chk("a cap before any arm was whole: NOT-RUN, its sentence, and why; no VERDICTS beside it",
          res["tuple"] == [NOT_RUN] and doc["outcome"] == NOT_RUN and doc["why"] == "cap"
          and doc["sentences"] == {NOT_RUN: spans[126][0]} and [p.name for p in cap["out_dir"].iterdir()]
          == [NOT_RUN_NAME]
          and doc["report"]["end_state"] == "CAP" and doc["runner"]["per_owner"]["C1"]["obtained"] == 27,
          doc.get("why"), cover=["tuple:NOT-RUN"])
    first = [*_BEGUN[0][:26], _not_finite(_BEGUN[0][26])]
    q = _paused(0, ["nonfinite"], 26, {"nonfinite": ["C1"]})
    stopped = _lay(root / "stop", first, "PAUSE", pauses=[q], counters={"nonfinite": 1}, state={"tile_reads": 27})
    res = run_verdicts(**stopped)
    doc = json.loads((stopped["out_dir"] / NOT_RUN_NAME).read_text(encoding="utf-8"))
    B.chk("the PI's stop before any arm was whole: NOT-RUN, with the stop's record",
          res["tuple"] == [NOT_RUN] and doc["why"] == "pi" and doc["pi_stop"] == {
              "name": "stop.json", "sha256": _sha(Path(stopped["pi_stop"]).read_bytes()), "date": "2027-01-09"},
          doc["why"])
    # A pause inside C1's zero branch, on ids that C0's read alone has: C1, C0 and Cs are whole, and the PI stops.
    sofar = _campaign_records(sim, plans, S.FID_SAMPLE, 11_200)
    k = next(k for k in range(8_640 + 40, 11_200) if sofar[k]["n_lines"] and sofar[k]["equal_ids"]["earlier"])
    part = [*sofar[:k], _not_finite(sofar[k])]
    q = _paused(0, ["nonfinite"], k, {"nonfinite": ["C1.zero"]})
    args = _lay(root / "branch", part, "PAUSE", pauses=[q], later=(k + 1,), counters={"nonfinite": 1}, state={
        "trials": 864, "evaluations": 5, "tile_trials": 64, "tile_reads": k + 1 - 8_297})
    res = run_verdicts(**args)
    verd, sec = (json.loads((args["out_dir"] / n).read_text(encoding="utf-8"))
                 for n in (VERDICTS_NAME, SECONDARY_NAME))
    whole = outcome(_reads(sim))
    no = {"computed": False}
    B.chk("the PI's stop inside C1's zero branch, after a later invocation that read nothing: both states and "
          "sentences are the whole campaign's; what reads C10 or the branch names it and prints no number",
          [x[:2] for x in sofar[k]["equal_ids"]["earlier"]] == ["C0"]
          and verd["tuple"] == list(whole["states"].values()) == res["tuple"]
          and verd["sentences"] == sentences_of(whole)
          and verd["usable"]["C1.zero"] == {"usable": False, "causes": ["incomplete", "nonfinite", "paused"]}
          and verd["usable"]["C10"] == {"usable": False, "causes": ["incomplete"]}
          and verd["figures"]["ten"] == verd["figures"]["picks-ten"] == {**no, "not_usable": ["C10"]}
          and sec["course"] == {"C1 less its zero branch": {**no, "not_usable": ["C1.zero"]},
                                "C1 less its no-line branch": {**no, "not_usable": ["C1.none"]},
                                "C10 less its zero branch": {**no, "not_usable": ["C10", "C10.zero"]}}
          and verd["pi_stop"]["name"] == "stop.json" and verd["runner"]["standing"] == [0]
          and (verd["campaign"]["invocations"], verd["campaign"]["after_the_report"]) == (2, 1), verd["usable"],
          cover=["run:stopped"])
    bad = []

    def refuse(name: str, words: str, args: Mapping, **files: Any) -> None:
        """``run_verdicts`` with one file changed is refused, and writes nothing."""
        out, saved = root / "none", {}
        for k, text in files.items():
            p = args[k]
            saved[p] = p.read_bytes()
            p.write_text(text, encoding="utf-8")
        ok = _refused(lambda: run_verdicts(**{**args, "out_dir": out}), words) and not out.exists()
        for p, data in saved.items():
            p.write_bytes(data)
        bad.extend([] if ok else [name])
    refuse("a pause without the PI's stop", "--pi-stop", {**stopped, "pi_stop": None})
    refuse("a stop beside a cap", "--pi-stop", {**cap, "pi_stop": stopped["pi_stop"]})
    refuse("a stop that names another report", "stop record", {**stopped, "pi_stop": args["pi_stop"]})
    refuse("a report that is no JSON", "the report", cap, report="{")
    refuse("a report that is a list", "the report", cap, report="[]")
    rep = json.loads(Path(cap["report"]).read_text())
    refuse("a report of other counts", "disk: records is not the records' (1 in all)", cap,
           report=json.dumps({**rep, "records": 26}))
    refuse("another lock", "the lock", cap, lock="lock: LOCK-x v1.0\n")
    refuse("no lock", "the lock", {**cap, "lock": root / "absent"})
    refuse("no campaign", "no campaign folder", {**cap, "campaign": root / "absent"})
    refuse("no start", "no record here", {**cap, "starts": root / "absent"})
    ident = json.loads((cap["campaign"] / "identity.json").read_text())
    was = (cap["campaign"] / "identity.json").read_bytes()
    (cap["campaign"] / "identity.json").write_text(json.dumps({**ident, "package_sha256": "0" * 64}),
                                                   encoding="utf-8")
    refuse("another package", "x package", cap)
    (cap["campaign"] / "identity.json").write_bytes(was)
    B.chk("what VERDICTS refuses before it computes anything, and then it writes nothing", bad == [], bad,
          cover=["run:refused"])
    both = root / "both"
    both.mkdir()
    (both / NOT_RUN_NAME).write_text("{}")
    (root / "both2").mkdir()
    (root / "both2" / VERDICTS_NAME).write_text("{}")
    was = globals()["KNOWN"]
    try:
        globals()["KNOWN"] = (was[0], "0" * 16)
        B.chk("under a numpy whose generator gives other answers, VERDICTS is a STOP before anything is read",
              _refused(lambda: run_verdicts(**{**cap, "report": root / "absent"}), "numpy's generator", AnlStop))
    finally:
        globals()["KNOWN"] = was
    B.chk("neither outcome is written beside the other", _refused(lambda: run_verdicts(**{**args, "out_dir": both}),
                                                                  "one outcome")
          and _refused(lambda: run_verdicts(**{**cap, "out_dir": root / "both2"}), "one outcome")
          and [p.name for p in both.iterdir()] == [NOT_RUN_NAME])
    record = {"schema": NOT_RUN_RECORD_SCHEMA, "unit": "x", "date": "2027-01-09", "words": "No pod.", "cause": "gate",
              "launched": False}
    (root / "record.json").write_text(json.dumps(record), encoding="utf-8")
    (root / "begun.json").write_text(json.dumps({**record, "cause": "pi", "launched": True}), encoding="utf-8")
    (root / "wrong.json").write_text(json.dumps({**record, "cause": "cap"}), encoding="utf-8")

    def said(*argv: Any, main: Callable = main) -> tuple[int, str, str]:
        import contextlib
        import io
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main([str(x) for x in argv])
        return code, out.getvalue(), err.getvalue()
    places = {k: globals()[k] for k in ("CAMPAIGN_REL", "REPORT_REL")}
    command = ("not-run", "--record", root / "record.json", "--out")
    try:                                                     # the two places of record, in the battery's own folder
        globals().update(CAMPAIGN_REL=str(root / "never"), REPORT_REL=str(root / "none.json"))
        code, out, _err = said(*command, root / "nr")
        beside, _out, err = said(*command, root / "both2")
        was, sys.argv = sys.argv, ["x_analyze.py", *map(str, command), str(root / "nr")]
        try:
            again, same, _err = said(main=lambda _argv: main())
        finally:
            sys.argv = was
        tried = []
        for rec, store, report in (("begun", args["campaign"], "none.json"), ("record", "never", "cap/report.json"),
                                   ("begun", cap["campaign"], "none.json"), ("record", cap["campaign"], "none.json"),
                                   ("begun", "never", "none.json")):
            globals().update(CAMPAIGN_REL=str(root / store), REPORT_REL=str(root / report))
            to = root / f"nr{len(tried)}"
            tried.append((*said("not-run", "--record", root / f"{rec}.json", "--out", to), to.exists()))
        two, _o, e2 = said("not-run", "--record", root / "wrong.json", "--out", root / "cmd2")
        three, _o, e3 = said("not-run", "--record", root / "record.json")
    finally:
        globals().update(places)
    begun = json.loads((root / "nr2" / NOT_RUN_NAME).read_text(encoding="utf-8"))
    near = []
    for n in (2_879, 2_880):
        (root / f"near{n}").mkdir()
        (root / f"near{n}" / "Cs.jsonl").write_bytes(b"\n" * n)
        near.append(_refused(lambda: run_not_run(root / "begun.json", root / f"nr{n}", root / f"near{n}",
                                                 root / "none.json"), "all on record"))
    B.chk("not-run is refused where the campaign has a report, or an arm with all its 2,880 reads on record, and "
          "where its folder is not as the record says; else it says how many reads each arm has",
          [x[0] for x in tried] == [2, 2, 0, 2, 2] and [x[3] for x in tried] == [False, False, True, False, False]
          and all(w in x[2] for w, x in zip(("all on record", "has a report", "", "its folder is there",
                                             "its folder is not in place"), tried))
          and begun["reads_on_record"] == {"C1": 27, "C0": 0, "Cs": 0, "C10": 0} and begun["launched"] is True
          and begun["why"] == "pi" and near == [False, True], (tried, near))
    doc = json.loads((root / "nr" / NOT_RUN_NAME).read_text(encoding="utf-8"))
    B.chk("the command not-run: NOT-RUN for a unit never launched, its record's cause and sha256, the one sentence",
          code == 0 and doc["why"] == "gate" and doc["date"] == "2027-01-09" and doc["sentences"] == {
              NOT_RUN: spans[126][0]} and doc["record"] == {"name": "record.json", "sha256": _sha(
                  (root / "record.json").read_bytes())} and doc["reads_on_record"] == dict.fromkeys(S.ARMS, 0)
          and doc["launched"] is False
          and "OUTCOME (NOT-RUN): x_NOT-RUN.json written, sha256 " in out
          and out.startswith(f"INVOCATION: x_analyze.py not-run --record {root / 'record.json'} --out "), out)
    B.chk("the command line's own arguments are read where none are given; a unit with VERDICTS gets no NOT-RUN",
          again == 0 and "x_NOT-RUN.json identical, sha256 " in same and beside == 2 and "one outcome" in err,
          (same, err))
    flags = [x for k in ("campaign", "report", "lock", "starts", "date") for x in (f"--{k}", args[k])]
    code, out, err = said("verdicts", *flags, "--pi-stop", args["pi_stop"], "--out", root / "cmd")
    one, _o, e1 = said("verdicts", *flags, "--out", root / "cmd2")
    four, _o, e4 = said()
    B.chk("the command verdicts writes both outputs and prints their sha256s; a refusal exits 2 with its reason, as "
          "do an input of record from outside the repository and no command",
          code == 0 and err == "" and out.splitlines()[-1] == "OUTCOME (CALIBRATED, PICKS-LINE-ONLY): " + "; ".join(
              f"{n} written, sha256 {_sha((root / 'cmd' / n).read_bytes())}" for n in (SECONDARY_NAME, VERDICTS_NAME))
          and (root / "cmd" / VERDICTS_NAME).read_bytes() == (args["out_dir"] / VERDICTS_NAME).read_bytes()
          and (one, two, three, four) == (2, 2, 2, 2) and "--pi-stop" in e1 and "cause" in e2
          and "of this repository" in e3 and e4.startswith("usage: x_analyze.py")
          and not (root / "cmd2").exists(), (code, out, err, one, two, three, four), cover=["run:commands"])
    names = ("battery", "destination", "analyzer_sha256", "CAMPAIGN_REL", "REPORT_REL")
    real, calls, asked = {k: globals()[k] for k in names}, [], []

    def place(out: str | None, rel: str, inputs: Sequence) -> Path:
        """Where a run of record would write, in a folder of the battery's own."""
        asked.append((out, rel, [str(x) for x in inputs]))
        return root / f"record{len(asked)}" / rel
    try:
        globals()["battery"] = lambda: calls.append(1) or {"ok": True, "checks_pass": 1}
        ok, out, _e = said("ganl", "--out", root / "g")
        st, _o, _e = said("--selftest")
        globals()["battery"] = lambda: {"ok": False}
        fail, _o, err = said("ganl", "--out", root / "g2")
        sf, _o, _e = said("--selftest")
        globals().update(battery=lambda: {"ok": True, "checks_pass": 1}, destination=place)
        ends = [said("ganl"), said("verdicts", *flags, "--pi-stop", args["pi_stop"]),
                said("verdicts", *(x for k in ("campaign", "report", "lock", "starts", "date")
                                   for x in (f"--{k}", cap[k])))]
        for rec, store in (("begun", cap["campaign"]), ("record", root / "never")):
            globals().update(CAMPAIGN_REL=str(store), REPORT_REL=str(root / "none.json"))
            ends.append(said("not-run", "--record", root / f"{rec}.json"))
        moving = iter(["0" * 64, "1" * 64])
        globals()["analyzer_sha256"] = lambda: next(moving)
        moved, _o, e5 = said("ganl")
    finally:
        globals().update(real)
    named = [str(args[k]) for k in ("campaign", "report", "lock", "starts")]
    made = root / "record1" / GANL_REL
    B.chk("a command of record asks for its own folder and names each of its inputs, the PI's stop among them where "
          "there is one, and for not-run the campaign's folder; an analyzer whose bytes moved during its battery "
          "writes nothing",
          [x[0] for x in ends] == [0] * 5 and asked[:5] == [
              (None, "data/x/gates", [str(REPO / x) for x in BOUND_RELS]),
              (None, VERDICTS_DIR_REL, [*named, str(args["pi_stop"])]),
              (None, VERDICTS_DIR_REL, [str(cap[k]) for k in ("campaign", "report", "lock", "starts")]),
              (None, VERDICTS_DIR_REL, [str(root / "begun.json"), str(cap["campaign"])]),
              (None, VERDICTS_DIR_REL, [str(root / "record.json")])]
          and ends[0][1].endswith(f"G-ANL-x PASS: G-ANL-x.json written, sha256 {_sha(made.read_bytes())}\n")
          and (moved, "bytes moved" in e5) == (4, True) and len(asked) == 6 and not (root / "record6").exists(),
          (ends, asked[5:], e5))
    doc = json.loads((root / "g" / "G-ANL-x.json").read_text(encoding="utf-8"))
    B.chk("the command ganl writes G-ANL-x's artifact after a battery that passes, with the sha256 of each file that "
          "it read; one that fails writes nothing and exits 4, as --selftest does",
          (ok, st, fail, sf) == (0, 0, 4, 4) and len(calls) == 2 and doc["verdict"] == "PASS" and "date" not in doc
          and doc["battery"] == {"checks_pass": 1} and doc["schema"] == GANL_SCHEMA
          and doc["read"] == {x: _sha((REPO / x).read_bytes()) for x in BOUND_RELS} and not (root / "g2").exists()
          and "never of record" in out and "did not pass" in err, (ok, st, fail, sf))
    made = [root / "g" / "G-ANL-x.json", root / "nr" / NOT_RUN_NAME, *(args["out_dir"] / n for n in (VERDICTS_NAME,
                                                                                                     SECONDARY_NAME))]
    told = {"spec": {"path": SPEC_REL, "sha256": S.SPEC_SHA256},
            "texts": {"path": TEXTS_REL, "sha256": S.TEXTS_SHA256},
            "paragraph": {"path": PARAGRAPH_REL, "sha256": S.PARAGRAPH_SHA256},
            "analyzer": {"path": ANALYZER_REL, "sha256": analyzer_sha256()}}
    docs = [json.loads(p.read_text(encoding="utf-8")) for p in made]
    B.chk("each of the four outputs names, by path and sha256, the proposal, the seat's raw with the two texts, its "
          "raw with text 1's paragraph, and the analyzer", [{k: d.get(k) for k in told} for d in docs] == [told] * 4,
          [d["schema"] for d in docs])


_BEGUN: list = []                                             # the battery's first 27 reads, and the plans


def _barred(s: str) -> bool:
    """A blind path, by string. In the repository: data/mf3; any unit's ckpt, reports or verdicts; results/raw, of
    which the battery reads nothing. Beside it: any folder whose name is the repository's with a hyphen after it."""
    root = str(REPO)
    parts = s[len(root) + 1:].split("/") if s.startswith(root + "/") else []
    return s.startswith(root + "-") or parts[:2] in (["data", "mf3"], ["results", "raw"]) or (
        len(parts) > 2 and parts[0] == "data" and parts[2] in ("ckpt", "reports", "verdicts"))


class _Hook:
    """While the battery runs, a call that opens, lists or stats a barred path, or a process that names one, is
    refused by the path's string, before it reaches the file system."""

    def __init__(self) -> None:
        self.caught: list = []
        self.saved: list = []

    def check(self, p: Any, base: str | None = None) -> None:
        try:
            s = os.fsdecode(p)
        except TypeError:
            return
        if _barred(os.path.normpath(os.path.join(base or os.getcwd(), s))):
            self.caught.append(s)
            raise PermissionError("the battery touches no blind path")

    def __enter__(self) -> "_Hook":
        import builtins
        import io
        import subprocess

        def wrap(orig: Callable, process: bool) -> Callable:
            def call(*a: Any, **kw: Any) -> Any:
                if process:
                    for x in (*(a[0] if a else kw["args"]), kw.get("cwd")):
                        self.check(x)
                        self.check(x, str(REPO))
                else:
                    for x in (*a[:1], kw.get("file"), kw.get("path")):
                        self.check(x)
                return orig(*a, **kw)
            return call
        for obj, name in ((builtins, "open"), (io, "open"), (os, "open"), (os, "stat"), (os, "lstat"),
                          (os, "listdir"), (os, "scandir"), (Path, "open"), (Path, "read_bytes"),
                          (Path, "read_text"), (subprocess, "run")):
            self.saved.append((obj, name, getattr(obj, name)))
            setattr(obj, name, wrap(getattr(obj, name), name == "run"))
        return self

    def __exit__(self, *exc: Any) -> None:
        for obj, name, orig in reversed(self.saved):
            setattr(obj, name, orig)


def _bt_module(B: _Battery, hook: _Hook) -> None:
    import ast
    import subprocess
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    top, nested = set(), set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names]
            mods = names if isinstance(node, ast.Import) else [f"{node.module}:{n}" for n in names] \
                if str(node.module).startswith("valence_core") else [node.module]
            (top if node in tree.body else nested).update(mods)
    std = {"__future__", "argparse", "functools", "hashlib", "json", "math", "os", "platform", "re", "sys",
           "tempfile", "zlib", "dataclasses", "fractions", "pathlib", "typing"}
    ways = {"__import__", "import_module", "spec_from_file_location", "exec_module", "load_module", "run_path",
            "run_module", "exec", "eval"}
    called = {getattr(n.func, "id", getattr(n.func, "attr", "")) for n in ast.walk(tree) if isinstance(n, ast.Call)}
    B.chk("it imports the standard library, numpy and x's schema, and the battery m's key function for its check; no "
          "module of the runner; and it calls none of the nine ways to load one otherwise",
          top == std | {"numpy", "valence_core.x:schema"}
          and nested == {"ast", "builtins", "contextlib", "datetime", "io", "itertools", "subprocess", "traceback",
                         "valence_core.m.keys:stream", "valence_core.m.keys:stream_known_answer"}
          and len(ways) == 9 and not ways & called, (sorted(top), sorted(nested), sorted(ways & called)))
    ours = {k: v for k, v in sys.modules.items() if k.split(".")[0] == "valence_core"}
    files = sorted(Path(v.__file__).relative_to(REPO).as_posix() for v in ours.values())
    heavy = [m for m in ("torch", "transformers", "mlx", "mlx_lm", "accelerate", "safetensors") if m in sys.modules]
    B.chk("the files of valence_core that it loads are those that G-ANL-x's artifact names, from this checkout, and "
          "no model library is loaded", files == sorted(x for x in BOUND_RELS if x.endswith(".py")) and heavy == [],
          (files, heavy))
    n0, gone = len(hook.caught), "__x_anl_absent__"
    tries = ((open, f"data/x/ckpt/{gone}"), (lambda p: open(file=p), f"data/s/ckpt/{gone}"),
             (lambda p: Path(p).read_text(), f"results/raw/{gone}"), (os.stat, f"data/x/reports/{gone}"),
             (os.listdir, f"data/x/verdicts/{gone}"), (os.scandir, f"data/n/reports/{gone}"),
             (lambda p: os.open(p, os.O_RDONLY), f"data/m/ckpt/{gone}"),
             (lambda p: subprocess.run(["/usr/bin/true", p], check=False), f"data/mf3/{gone}"),
             (lambda p: subprocess.run(["/usr/bin/true"], cwd=p, check=False), f"data/x/ckpt/{gone}"),
             (os.listdir, f"{REPO}-{gone}"), (open, f"{REPO}-{gone}/deep/{gone}"))
    got = [_refused(lambda f=f, p=p: f(REPO / p), "no blind path", PermissionError) for f, p in tries]
    got.append(_refused(lambda: subprocess.run(["/usr/bin/true", f"data/x/ckpt/{gone}"], check=False), "blind",
                        PermissionError))
    B.chk("nothing of the battery went near a blind path of the repository, nor a folder beside it that bears its "
          "name and a hyphen; the hook that says so refuses twelve tries",
          n0 == 0 and all(got) and len(got) == len(hook.caught) == 12, (n0, got))


def _seen() -> dict:
    """Every file under data/x but the blind folders', by sha256."""
    out = {}
    for d, dirs, names in os.walk(REPO / "data" / UNIT):
        dirs[:] = sorted(x for x in dirs if not _barred(os.path.join(d, x)))
        out |= {os.path.join(d, n): _sha(Path(d, n).read_bytes()) for n in names}
    return out


REQUIRED_COVERAGE = frozenset(
    {f"tuple:{c}+{p}" for c in (*CALIBRATION_STATES, INDETERMINATE) for p in PICKS_STATES}
    | {"tuple:INDETERMINATE+INDETERMINATE", "tuple:NOT-RUN"}
    | {f"[L]:{w}:{k}" for w in LETTERS for k in (CERTIFIED, NEITHER, AWAY)}
    | {f"[V]:{w}:{k}" for w in LETTERS for k in (NEITHER, AWAY)}
    | {f"[A]:{w}:{a}:{b}" for w in LETTERS for a in (NEITHER, AWAY) for b in (NEITHER, AWAY)}
    | {f"[cause]:{w}:{c}" for w in LETTERS for c in CAUSES if (w, c) != ("PICKS", "floor")}
    | {"text1:rows", "text1:not-finite", "text1:not-finite-records", "report:ends", "report:values", "report:forms",
       "records:cross", "folder:refused", "input:lock", "input:starts", "input:records", "run:complete",
       "run:secondary", "run:not-finite", "run:stopped", "run:refused", "run:commands"})
EXPECTED_CHECKS = 149


def battery() -> dict:
    """G-ANL-x's battery: made-up campaigns alone, no model, and nothing read of any campaign."""
    B, spans, sims = _Battery(), {}, []
    before, plans = _seen(), load_plans()
    with _Hook() as hook, tempfile.TemporaryDirectory(prefix="x-anl-") as tmp:
        root = Path(tmp).resolve()
        sim = _sim(0.5, -0.5, 0.0, 3.0)
        rd = _reads(sim)
        _BEGUN[:] = [_campaign_records(sim, plans, S.FID_SAMPLE, 27), plans]
        B.group("document", lambda: spans.update(_bt_document(B)))
        B.group("numbers", lambda: _bt_numbers(B))
        B.group("tuples", lambda: sims.extend(_bt_tuples(B, spans)))
        B.group("text 1", lambda: _bt_text1(B, rd))
        B.group("figures", lambda: _bt_figures(B, sims))
        B.group("TAU/4", lambda: _bt_tau4(B, sims))
        B.group("usable", lambda: _bt_usable(B, rd, spans))
        B.group("monitors", lambda: _bt_monitors(B))
        B.group("report", lambda: _bt_report(B, sim, plans))
        B.group("across", lambda: _bt_cross(B, sim, plans))
        B.group("folder", lambda: _bt_folder(B, sim, plans, root / "folder"))
        B.group("beside", lambda: _bt_beside(B, root / "beside"))
        B.group("outputs", lambda: _bt_outputs(B, root / "outputs"))
        B.group("whole", lambda: _bt_whole(B, sim, plans, spans, root / "whole"))
        B.group("short", lambda: _bt_short(B, sim, plans, spans, root / "short"))
        B.group("module", lambda: _bt_module(B, hook))
    B.chk("nothing under data/x was written or changed", _seen() == before)
    missed = sorted(REQUIRED_COVERAGE - B.reached)
    B.chk(f"each of the {len(REQUIRED_COVERAGE)} things that the battery must reach was reached, and nothing else "
          "named",
          missed == [] and B.reached <= REQUIRED_COVERAGE, (missed, sorted(B.reached - REQUIRED_COVERAGE)))
    n = len(B.results) + 1
    B.chk(f"{n} checks were made, as many as there are ({EXPECTED_CHECKS})", n == EXPECTED_CHECKS)
    good = sum(B.results)
    print(f"BATTERY: {good} of {n} checks pass", flush=True)
    return {"ok": good == n, "checks_pass": good, "checks": n, "reached": sorted(B.reached)}


# ===================================================================================================================
# 16. The commands
# ===================================================================================================================
def main(argv: Sequence[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else list(argv)
    ap = argparse.ArgumentParser(prog="x_analyze.py", description="PROPOSAL-x v0.2's analyzer")
    ap.add_argument("--selftest", action="store_true", help="the battery alone; writes nothing")
    sub = ap.add_subparsers(dest="cmd")
    g = sub.add_parser("ganl", help=f"the battery, then {GANL_REL}")
    n = sub.add_parser("not-run", help="NOT-RUN for a unit that left no report and no whole arm")
    n.add_argument("--record", required=True, help=f"why, {NOT_RUN_RECORD_SCHEMA}")
    v = sub.add_parser("verdicts", help="the campaign's VERDICTS and secondary DVs, or its NOT-RUN")
    v.add_argument("--campaign", required=True, help="the campaign's folder")
    v.add_argument("--report", required=True, help="the runner's report")
    v.add_argument("--lock", required=True, help="the lock that it ran under")
    v.add_argument("--starts", required=True, help="the folder of the box's start records")
    v.add_argument("--date", required=True, help="the PI's date, YYYY-MM-DD")
    v.add_argument("--pi-stop", help=f"for a report that ends in PAUSE: the PI's stop record, {PI_STOP_SCHEMA}")
    for p in (g, n, v):
        p.add_argument("--out", help="a folder outside the repository, for a test; of record there is none")
    a = ap.parse_args(argv)
    print("INVOCATION: " + " ".join(["x_analyze.py", *argv]), flush=True)
    try:
        if a.selftest:
            return 0 if battery()["ok"] else 4
        if a.cmd == "ganl":
            return run_ganl(a.out)
        if a.cmd == "not-run":
            store = REPO / CAMPAIGN_REL
            read = [a.record, *([store] if store.exists() else [])]
            res = run_not_run(Path(a.record), destination(a.out, VERDICTS_DIR_REL, read), store, REPO / REPORT_REL)
        elif a.cmd == "verdicts":
            read = [a.campaign, a.report, a.lock, a.starts, *([a.pi_stop] if a.pi_stop else [])]
            dest = destination(a.out, VERDICTS_DIR_REL, read)
            res = run_verdicts(Path(a.campaign), Path(a.report), Path(a.lock), Path(a.starts), a.date,
                               Path(a.pi_stop) if a.pi_stop else None, dest)
        else:
            ap.print_usage(sys.stderr)
            return 2
    except AnlRefusal as e:
        print(e, file=sys.stderr)
        return 2
    except AnlStop as e:
        print(e, file=sys.stderr)
        return 4
    print(outcome_line(res), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
