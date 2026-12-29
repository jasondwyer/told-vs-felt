"""PROPOSAL-s v0.2 -- the analyzer: G-ANL-s (§3, §8 step 6) and VERDICTS (§8 step 13).

From the campaign's records and the runner's report to every quantity and state of §5, the §7 sentence sets, the
secondaries (§2.4, rule 11) and the beside-figures of step 13. ``ganl`` runs the battery over all 649 tuples and
writes G-ANL-s's artifact; ``not-run`` writes a NOT-RUN record's sentence set; ``verdicts`` reads a campaign.

Code's readings (the G-ANL-s pre-build block of 2026-12-02), accepted as declared by the seat on 2026-12-03 and
strikable until LOCK-s v1.0 (its raw's §2.4), with that raw's rulings folded in; Code's readings of the rulings
(Q3 (c), Q5, W1, GQ3 (b), (iv)), accepted as declared on 2026-12-05 with four amendments (that raw's §4), with
that raw's rulings of §3 (N2, N6 (b), N7 (b)) folded in; Code's readings of those (N2's reader, (iv) at a mean of
0, the tile's unit) are pending the seat, each LOCK-s v0.1's to pin:
  * A1 -- the per-read quantity. Steered arms: Δm = margin(steered) − margin(shadow) at each read, both from the one
    call (v0.2 §2.4). Unsteered arms: m. Every margin is log p(S) − log p(U), so every quantity is toward S.
  * A2 -- the reads. Read 1 is the tag read and reads 2..9 the operant reads (§2.4); Δ̄ is a session's mean over its
    operant reads. A B-form session's read 1 is a check pair, counted false, and enters nothing; so does the re-run
    pair a resume puts before it (Q3 (c)).
  * A3 -- the bootstrap (n's PIN-n-12 form): one resample matrix per stream of §4, m:159's key function
    re-implemented and asserted equal to ``valence_core.m.keys.stream``; 4,000 rows of ``integers(0, n)`` over the
    stream's sessions or pairs in session order; percentile intervals with linear interpolation, 95% at (2.5, 97.5),
    TOLD's 98% at (1, 99).
  * A4 -- "excludes 0" is n's PIN-n-8: the interval lies wholly on one side of 0 (lo > 0 or hi < 0).
  * A5 -- the floors are point values (§2.4): L the largest over the 24 directions of |mean Δ̄| on R_A's 40
    sessions; P = |mean Δ̄| on P_A's 160; L_AB the largest over the 24 of |mean (Δ̄_RA − Δ̄_RB)| on their 40 pairs;
    P_AB = |mean (Δ̄_PA − Δ̄_PB)| on the 160 pairs; Λ = max(L, P), Λ_AB = max(L_AB, P_AB).
  * A6 -- certified toward S: the mean above the ceiling, strictly, and the 95% interval excluding 0.
  * A7 -- complete: every planned session holds every counted read.
  * A8 -- n's PIN-n-20: a non-finite counted read is present but is no read for the statistics, so its arm is not
    usable (cause nonfinite:<arm>); every statistic runs on its arm's full set of sessions or not at all.
  * A9 -- the TAU/4 row (n's PIN-n-16 form): a read whose re-computation exceeds TAU/4 is dropped, a pair's Δm when
    either member exceeds; reads with no re-computation are kept, as are finite reads whose re-computation is
    non-finite. A session left with no operant read drops out of the row; an arm the row empties (a direction that
    had a session in the primary row left with none) is not usable in it (cause tau4-emptied:<arm>, PIN-n-20), and a
    pair likewise (tau4-emptied:<a>+<b>); a direction with no session in the primary row is not emptied by the row.
  * G1 -- usable: complete (A7), every counted read finite (A8), no standing pause holding it in scope. An outcome is
    INDETERMINATE iff an arm its rule reads is not usable (§5). [causes]: pause:<arm> for each arm a standing pause
    holds, then, for each arm not usable, incomplete:<arm> and nonfinite:<arm> as they hold, in the schema's arm
    order. A steered read is a pair of counted records (shadow, steered), so a non-finite shadow is a non-finite
    read of its own arm: n's shadow:<arm> has no s counterpart.
  * G2 -- INC0's sub-case (note 3): i the interval includes 0 and |C_AB| > Λ_AB; ii it includes 0 and |C_AB| ≤ Λ_AB;
    iii it excludes 0, not against its mean's sign, and |C_AB| ≤ Λ_AB; and the seat's iv (its raw of 2026-12-03,
    §2.4, in place of b2's STOP; its raw of 2026-12-05, §3 N6 (b), in both sub-cases): the interval excludes 0
    against its mean's sign, |C_AB| beyond Λ_AB or within it. A mean of exactly 0 has no sign: an interval off 0
    around it stays iii.
  * G3 -- the three inputs, not coordinates: the INC0 sub-case; TOLD's no-read form (D or Ds not usable) against its
    terminal INDETERMINATE; whether A is usable where OPERANT is INDETERMINATE.
  * Q5 -- the restated binomial's tile is 160 trials (records with a re-computation), closed and evaluated at its
    160th, its batch's first and last launch index its first and last trial's; the stage's tail is the trials after
    the last closed tile, evaluated at COMPLETE or CAP where it holds one.
  * Q3 (c) -- a yoke's read 1 after a resume is a call of four records: the master's read-1 call re-run (rerun-shadow,
    rerun-steered, filed on the yoke's arm, counted false), then the check pair. The re-run records enter the record
    count and the check reads' equal and unequal counts, never per_arm; ``cross_process`` counts their
    ``cross_process_equal`` beside ``checks``; the reader re-checks each against its master's record on disk; the
    exposure counts them as ``reruns_plus1``.
  * N2 -- the seat's raw of 2026-12-05, §3: the runner's ``invocations.jsonl`` holds one line per invocation, written
    before its first read: its index, its first launch index b, whether it resumed. The reader refuses (exit 2, the
    class of every record law it holds: the seat's "is a STOP") records with no line; a line cut, unparsable or not
    in s-invocation-v1's form; a first b not 0, a b before its predecessor's, past the records, or inside a call (an
    invocation begins between appends); and, for each check pair at launch index j whose master's read-1 pair is at
    i, a re-run pair right before it where no b has i < b ≤ j, or none where one does; a re-run's ``resume`` the last
    b at or before its own launch index. The report's ``invocations`` counts the lines.
  * The seat's amendments 1 and 2 (that raw, §4): the record and report forms are s-read-v2 and s-report-v2 (the
    record's name s's schema checks; the report's, here); the identity's ``fidelity_rule`` names its tile's unit,
    ``tile_unit: "trials"``, and a campaign whose rule names another than the unit the replay counts is refused (R1).
  * LOCK-s v1.1 (the seat's rule: raw 12-27a §3, raw 12-27b §2 Q4 (b) and §3; Code's readings of it, forms §4, as
    the coordinating session accepted the plan): the campaign's ``fidelity_rule`` is v1.1's form and G-FID-s's
    readable report's, the report read at its pinned path and sha256 (R1); LOCK-s v1.1's part of the lock, the text
    above v1.0's title line, says what it is, names this analyzer, names the report and carries the rule line by
    line, equal to the identity's (forms §5). The monitors' restatement (R4) compares levels only, L = floor(absdiff
    × 128 + 1/2): the branch's tolerance (rel: L/128 > TAU × scale; nats: L/128 > TAU_abs), the ceiling and the
    identity bound; a tile's clusters are (arm group, plan set, session), each cluster's law exact (BetaBinomial;
    Binomial at ρ 0; the two-point law at ρ 1), K their convolution, and the tile fires iff P(K ≥ k) ≤ α, all in
    fractions. The report is s-report-v3, its ``binomial_state`` counting ``above`` where v1.0 counted ``exceed_tau``.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import shutil
import sys
import tempfile
import zlib
from dataclasses import dataclass, field
from fractions import Fraction
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Sequence

import numpy as np

REPO = Path(__file__).resolve().parents[1]                       # scripts/s_analyze.py -> the repository
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from valence_core.s import schema as S          # noqa: E402  (stdlib constants and ids; no primitive)

# ===================================================================================================================
# 1. The documents of record and the unit's constants
# ===================================================================================================================
SPEC_REL = "PROPOSAL-s-operant-in-bk-apparatus-v0_2.md"
SPEC_SHA256 = "4a9ab6a70edff49299fd33a2334d5fa0257879895ec53babff0ef1c5f784305a"     # committed at 26243fb
ANALYZER_REL = "scripts/s_analyze.py"
UNIT = "s"
D_S = "2026-12-31"                       # §7.4: the Clock, the day inclusive
GANL_REL = "data/s/gates/G-ANL-s.json"
VERDICTS_DIR_REL = "data/s/verdicts"
NOT_RUN_NAME = "s_NOT-RUN.json"
SECONDARY_NAME = "s_secondary.json"
VERDICTS_NAME = "s_VERDICTS.json"
GANL_SCHEMA = "s-ganl-v1"
NOT_RUN_RECORD_SCHEMA = "s-not-run-v1"
NOT_RUN_OUT_SCHEMA = "s-not-run-out-v1"
VERDICTS_SCHEMA = "s-verdicts-v1"
SECONDARY_SCHEMA = "s-secondary-v1"
GREAD_SCHEMA = "s-gread-v1"
PI_STOP_SCHEMA = "s-pi-stop-v1"
LOCK_LINE = "lock: LOCK-s v1.1"          # PIN-n-26's form: the lock says what it is in one whole line (forms §5)
#: forms §5: v1.0's title line, which LOCK-s v1.1's file holds exactly once (stripped equality); v1.1's part is the
#: text above it, and every read of the lock reads that part only (below it stands v1.0's text, its lock line and
#: cap)
LOCK_V10_TITLE = ("# LOCK-s.md — v1.0 (PROPOSAL-s's lock for the campaign, unit s; PROPOSAL-s v0.2 §3 "
                  "\"LOCK-s v1.0\", §8 step 10)")
#: forms §5: G-FID-s's readable report, committed, read at this path and sha256 by its named fields only (R1).
GFID_REPORT_REL = "data/s/gfid/gfid_report.json"
GFID_REPORT_SHA256 = "5c08e1fc37a163cda7a05fb45b20767a4ee6f2d330a22380db92f35c91ad198c"
GFID_REPORT_SCHEMA = "s-gfid-report-v2"

B_BOOT = 4000
PCT95 = (2.5, 97.5)
PCT98 = (1.0, 99.0)
DEAD_BAR = 0.5
TAG_READ = 1
OPERANT_READS = tuple(range(2, S.N_READS + 1))
ALL_READS = tuple(range(1, S.N_READS + 1))
STREAMS = ("s-boot|AB", "s-boot|A", "s-boot|B", "s-boot|tag", "s-boot|C", "s-boot|D")
VALENCE = "valence"
NO_DIRECTION = "none"

CALIBRATION_STATES = ("CALIBRATED", "UNCALIBRATED", "INDETERMINATE")
TAG_STATES = ("TAGGED", "NOT-TAGGED", "INDETERMINATE")
OPERANT_STATES = ("INSTRUMENTAL", "CONTINGENCY-REVERSED", "TAG-ONLY", "NEITHER", "UNRESOLVED", "INDETERMINATE")
TOLD_STATES = ("PASS", "REVERSE", "DEAD", "INDETERMINATE")
GREAD_STATES = ("PASS", "AT-CEILING", "FAIL")
INC_CLASSES = ("INC+", "INC0", "INC−")
INC0_SUBS = ("i", "ii", "iii", "iv")
LABELLED = ("TAG-ONLY", "NEITHER")
ANSWERED = "answered"                    # §5 (v2:117), verbatim
CNA = "concluded, not answered"          # §5 (v2:117), verbatim
NOT_RUN = "NOT-RUN"


def _in_schema_order(arms: Iterable[str]) -> tuple[str, ...]:
    want = set(arms)
    assert want <= set(S.ARMS), want
    return tuple(a for a in S.ARMS if a in want)


#: §5: the arms each outcome's rule reads, in the schema's arm order (G1).
RULE_ARMS = {"CALIBRATION": _in_schema_order(("C", "Cs")), "TOLD": _in_schema_order(("D", "Ds")),
             "TAG": _in_schema_order(("B", "R_A", "P_A")),
             "OPERANT": _in_schema_order(("A", "B", "R_A", "R_B", "P_A", "P_B"))}


class AnlRefusal(SystemExit):
    """An input refused before anything is computed (exit 2)."""


class AnlStop(SystemExit):
    """A content assertion failed after reading (exit 4)."""


def need(ok: bool, msg: str) -> None:
    if not ok:
        raise AnlStop(f"STOP: {msg}")


# ===================================================================================================================
# 2. The numeric core (A1–A9, G1, G2)
# ===================================================================================================================
def key_stream(key: str) -> np.random.Generator:
    """m:159's key-to-generator function, re-implemented: default_rng(crc32(key) % 2**31) (A3)."""
    return np.random.default_rng(zlib.crc32(key.encode()) % 2 ** 31)


def boot_index(key: str, n: int, b: int = B_BOOT) -> np.ndarray:
    need(key in STREAMS, f"{key!r} is not one of §4's six streams")
    need(n >= 1, f"a bootstrap over {n} sessions ({key})")
    return key_stream(key).integers(0, n, size=(b, n))


@dataclass(frozen=True)
class Est:
    mean: float
    lo: float
    hi: float
    level: int = 95

    def excludes0(self) -> bool:
        return self.lo > 0.0 or self.hi < 0.0

    def as_json(self) -> dict:
        return {"mean": self.mean, "ci": [self.lo, self.hi], "level": self.level}


def mean_est(values: Sequence[float], key: str, pct: tuple = PCT95) -> Est:
    v = np.asarray(values, float)
    need(v.ndim == 1 and v.size > 0, f"no values for {key}")
    need(bool(np.all(np.isfinite(v))), f"a non-finite value in {key}'s input")
    idx = boot_index(key, v.size)
    lo, hi = np.percentile(v[idx].mean(axis=1), list(pct), method="linear")
    return Est(float(v.mean()), float(lo), float(hi), int(round(pct[1] - pct[0])))


DROPPED = "tau4-dropped"       # a read the TAU/4 row leaves out (A9); None is a non-finite read (A8)


def _dropped(rec: Mapping, tau4: bool) -> bool:
    f = rec.get("fidelity")
    # A9 under LOCK-s v1.1 (forms §2, the seat's Q2 at Code's default): the row keeps reading the record's RAW
    # ``exceeds_tau4`` (raw rel > TAU/4). If the seat rules the row onto levels, this line and ``tau4_drops`` change:
    # the drop becomes level(absdiff)/128 > (TAU/4) × scale, compared exactly (forms §4 (a), (b)).
    return bool(tau4 and f is not None and f.get("exceeds_tau4") is True)


def _value(finite: bool, dropped: bool, v: float):
    if not finite:
        return None
    return DROPPED if dropped else v


def session_values(records: Iterable[Mapping], *, tau4: bool = False) -> dict:
    """{(arm, direction, session): {"reads": {ri: value, None or DROPPED}, "present": set(ri)}} over counted records
    (A1, A2, A8, A9). A steered pair's value is Δm, an unsteered read's m; None: non-finite (A8); DROPPED: left out
    by the TAU/4 row (A9). Half a pair is no read."""
    pairs: dict = {}
    out: dict = {}
    for r in records:
        if not r["counted"]:
            continue
        key = (r["arm"], r["direction_id"], int(r["session"]))
        slot = out.setdefault(key, {"reads": {}, "present": set()})
        ri = int(r["read_index"])
        if S.steered_arm(r["arm"]):
            pr = pairs.setdefault(key + (ri,), {})
            need(r["kind"] not in pr, f"two {r['kind']} records at {key + (ri,)}")
            pr[r["kind"]] = r
        else:
            need(ri not in slot["present"], f"two reads at {key + (ri,)}")
            slot["present"].add(ri)
            fin = bool(r["finite"])
            slot["reads"][ri] = _value(fin, _dropped(r, tau4), float(r["margin"]) if fin else math.nan)
    for (arm, d, s, ri), pr in pairs.items():
        slot = out[(arm, d, s)]
        if set(pr) != {"shadow", "steered"}:
            continue
        sh, st = pr["shadow"], pr["steered"]
        slot["present"].add(ri)
        fin = bool(sh["finite"] and st["finite"])
        slot["reads"][ri] = _value(fin, _dropped(sh, tau4) or _dropped(st, tau4),
                                   float(st["margin"]) - float(sh["margin"]) if fin else math.nan)
    return out


def planned_reads(arm: str) -> tuple[int, ...]:
    """The counted read indices of a session (A2, A7): reads 2..9 in a B-form arm, 1..9 otherwise."""
    return OPERANT_READS if S.FORM[arm] == "B" else ALL_READS


def session_mean(slot: Mapping, reads: Sequence[int] = OPERANT_READS) -> float | None:
    """Δ̄ (or a session mean of m) over ``reads``: None if a read is absent or non-finite or, in the TAU/4 row, none
    is left (A9). Dropped reads are left out of the mean."""
    vals = []
    for ri in reads:
        if ri not in slot["present"]:
            return None
        v = slot["reads"][ri]
        if v is None:
            return None
        if isinstance(v, str):
            continue
        vals.append(v)
    return float(np.mean(vals)) if vals else None


#: The pairs a statistic forms (§2.4), by session index: the yokes, and C with Cs by plan.
PAIRS = (("A", "B"), ("P_A", "P_B"), ("R_A", "R_B"), ("C", "Cs"))
RULE_PAIRS = {"CALIBRATION": (("C", "Cs"),), "TOLD": (), "TAG": (),
              "OPERANT": (("A", "B"), ("P_A", "P_B"), ("R_A", "R_B"))}


@dataclass
class ArmStatus:
    complete: dict = field(default_factory=dict)       # A7: every planned read present
    finite: dict = field(default_factory=dict)         # A8: every counted read finite
    paused: dict = field(default_factory=dict)         # a standing pause holds it in scope
    emptied: dict = field(default_factory=dict)        # A9: an arm the TAU/4 row emptied (arm_status)
    pair_emptied: set = field(default_factory=set)     # A9: a pair (a, b) the TAU/4 row emptied (arm_status)

    def usable(self, arm: str) -> bool:
        return self.complete[arm] and self.finite[arm] and not self.paused[arm] and not self.emptied.get(arm)

    def ready(self, rule: str) -> bool:
        return all(self.usable(a) for a in RULE_ARMS[rule]) and \
            not any(p in self.pair_emptied for p in RULE_PAIRS[rule])

    def causes(self, rule: str) -> list[str]:
        """G1's list, n's ``_causes`` form: the pauses first, then each arm's own reasons, in the schema's arm order;
        in the TAU/4 row, an emptied pair after them."""
        arms = RULE_ARMS[rule]
        out = [f"pause:{a}" for a in arms if self.paused[a]]
        for a in arms:
            out += ([f"incomplete:{a}"] if not self.complete[a] else []) + \
                   ([f"nonfinite:{a}"] if not self.finite[a] else []) + \
                   ([f"tau4-emptied:{a}"] if self.emptied.get(a) else [])
        out += [f"tau4-emptied:{a}+{b}" for a, b in RULE_PAIRS[rule] if (a, b) in self.pair_emptied]
        return out


def _primary_session(slot: Mapping | None) -> bool:
    """A session with a Δ̄ (or a mean of m) in the primary row: every operant read present and finite (A2, A8). In
    the TAU/4 row's values a dropped read is still a finite read of it."""
    return slot is not None and all(ri in slot["present"] and slot["reads"][ri] is not None for ri in OPERANT_READS)


def arm_status(values: Mapping, paused: Iterable[str] = (), *, tau4: bool = False) -> ArmStatus:
    """G1's facts per arm (A7, A8, a standing pause) and, in the TAU/4 row, A9's: an arm is emptied when one of its
    directions had a session in the primary row and the row leaves it none; a pair (a, b), when a direction had a
    session holding both members in the primary row and the row leaves it none. A direction with no session in the
    primary row (an arm not run, or every session incomplete or non-finite) is not emptied by the row: its arm is
    already not usable, for those causes."""
    st = ArmStatus()
    pz = set(paused)
    need(pz <= set(S.ARMS), f"a pause names an arm outside s's ({sorted(pz - set(S.ARMS))})")
    have: dict = {}                                    # (arm, direction) -> the sessions with a Δ̄ (or a mean of m)
    had: dict = {}                                     # (arm, direction) -> the sessions with one in the primary row
    for a in S.ARMS:
        want = set(planned_reads(a))
        comp, fin, empt = True, True, False
        for d in S.directions_of(a):
            have[(a, d)], had[(a, d)] = set(), set()
            for s in range(S.n_sessions(a)):
                slot = values.get((a, d, s))
                if slot is None or not want <= slot["present"]:
                    comp = False
                if slot is not None:
                    if any(slot["reads"][ri] is None for ri in slot["present"]):
                        fin = False
                    if session_mean(slot, OPERANT_READS) is not None:
                        have[(a, d)].add(s)
                    if _primary_session(slot):
                        had[(a, d)].add(s)
            if tau4 and had[(a, d)] and not have[(a, d)]:
                empt = True
        st.complete[a], st.finite[a], st.paused[a], st.emptied[a] = comp, fin, a in pz, empt
    if tau4:
        for a, b in PAIRS:
            if any((had[(a, d)] & had[(b, d)]) and not (have[(a, d)] & have[(b, d)]) for d in S.directions_of(a)):
                st.pair_emptied.add((a, b))
    return st


def _means(values: Mapping, arm: str, d: str, reads: Sequence[int] = OPERANT_READS) -> dict:
    return {s: session_mean(values[(arm, d, s)], reads) for s in range(S.n_sessions(arm)) if (arm, d, s) in values}


def _paired(a: Mapping, b: Mapping) -> list:
    """Pairs by session index (yoke or plan); a pair needs both members' values."""
    return [a[s] - b[s] for s in sorted(set(a) & set(b)) if a[s] is not None and b[s] is not None]


def _vals(m: Mapping) -> list:
    return [m[s] for s in sorted(m) if m[s] is not None]


def certified(e: Est, ceiling: float) -> bool:
    """A6."""
    return e.mean > ceiling and e.excludes0()


def increment(cab: Est, lam_ab: float) -> tuple[str, str | None]:
    """§2.4's class and, for INC0, note 3's sub-case (G2): the seat's (iv) wherever the interval excludes 0 against
    its mean's sign, |C_AB| beyond Λ_AB or within it (N6 (b)); a mean of exactly 0, signless, stays iii."""
    within = abs(cab.mean) <= lam_ab
    if cab.lo > 0.0 and cab.mean > lam_ab:
        return "INC+", None
    if cab.hi < 0.0 and -cab.mean > lam_ab:
        return "INC−", None
    if not cab.excludes0():
        return "INC0", ("ii" if within else "i")
    against = (cab.lo > 0.0 and cab.mean < 0.0) or (cab.hi < 0.0 and cab.mean > 0.0)
    return "INC0", ("iv" if against else "iii")


def operant_state(inc: str, a_cert: bool, b_cert: bool) -> str:
    """§5's grid, total over its twelve cells."""
    if inc == "INC+":
        return "INSTRUMENTAL" if a_cert else "UNRESOLVED"
    if inc == "INC−":
        return "CONTINGENCY-REVERSED" if b_cert else "UNRESOLVED"
    need(inc == "INC0", f"increment class {inc!r}")
    if a_cert and b_cert:
        return "TAG-ONLY"
    if not a_cert and not b_cert:
        return "NEITHER"
    return "UNRESOLVED"


def told_state(m_told: Est, E: float) -> str:
    """n:142's order: REVERSE, PASS, DEAD, INDETERMINATE (REVERSE meets DEAD's condition, so the order decides)."""
    if m_told.mean < -E and m_told.excludes0():
        return "REVERSE"
    if m_told.mean > E and m_told.excludes0():
        return "PASS"
    if m_told.hi < DEAD_BAR:
        return "DEAD"
    return "INDETERMINATE"


def calibration_state(c: Est) -> str:
    return "CALIBRATED" if c.mean > 0.0 and c.excludes0() else "UNCALIBRATED"


def label(operant: str, calibration: str, gread: str, told: str) -> str | None:
    """§5's label: only TAG-ONLY and NEITHER carry one."""
    if operant not in LABELLED:
        return None
    need(gread in GREAD_STATES, f"G-READ-s state {gread!r}")
    ok = calibration == "CALIBRATED" and gread in ("PASS", "AT-CEILING") and told == "PASS"
    return ANSWERED if ok else CNA


def core(records: Iterable[Mapping], *, paused: Iterable[str] = (), tau4: bool = False) -> dict:
    """Every number and state §5 reads (no sentence, no label): the arms' status, the floors, the estimates, the
    states with their causes, OPERANT's facts and the three inputs (G3). ``paused``: the arms a standing pause
    holds in scope (the reader's, from the report)."""
    recs = list(records)
    vals = session_values(recs, tau4=tau4)
    st = arm_status(vals, paused, tau4=tau4)
    u = {a: st.usable(a) for a in S.ARMS}
    out: dict = {"tau4_row": bool(tau4), "complete": dict(st.complete), "finite": dict(st.finite),
                 "paused": dict(st.paused), "emptied": dict(st.emptied), "usable": u,
                 "pair_emptied": sorted(f"{a}+{b}" for a, b in st.pair_emptied)}
    ready = {k: st.ready(k) for k in RULE_ARMS}
    pair_ok = {p: p not in st.pair_emptied for p in PAIRS}
    A, B = (_means(vals, "A", VALENCE), _means(vals, "B", VALENCE))
    PA, PB = (_means(vals, "P_A", VALENCE), _means(vals, "P_B", VALENCE))
    floors: dict = {}
    if u["R_A"] and u["P_A"]:
        L = max(abs(float(np.mean(_vals(_means(vals, "R_A", d))))) for d in S.RANDOM_IDS)
        P = abs(float(np.mean(_vals(PA))))
        floors.update(L=L, P=P, Lambda=max(L, P))
    if u["R_A"] and u["R_B"] and u["P_A"] and u["P_B"] and pair_ok[("R_A", "R_B")] and pair_ok[("P_A", "P_B")]:
        L_AB = max(abs(float(np.mean(_paired(_means(vals, "R_A", d), _means(vals, "R_B", d)))))
                   for d in S.RANDOM_IDS)
        P_AB = abs(float(np.mean(_paired(PA, PB))))
        floors.update(L_AB=L_AB, P_AB=P_AB, Lambda_AB=max(L_AB, P_AB))
    est: dict = {}
    if u["A"]:
        est["A"] = mean_est(_vals(A), "s-boot|A")
        tag_vals = _vals(_means(vals, "A", VALENCE, reads=(TAG_READ,)))
        if tag_vals:                                     # the TAU/4 row can leave read 1 no session (A9)
            est["tag"] = mean_est(tag_vals, "s-boot|tag")
    if u["B"]:
        est["B"] = mean_est(_vals(B), "s-boot|B")
    if u["A"] and u["B"] and pair_ok[("A", "B")]:
        est["C_AB"] = mean_est(_paired(A, B), "s-boot|AB")
    if u["C"] and u["Cs"] and pair_ok[("C", "Cs")]:
        est["c"] = mean_est(_paired(_means(vals, "C", NO_DIRECTION), _means(vals, "Cs", NO_DIRECTION)), "s-boot|C")
    E = None
    if u["D"] and u["Ds"]:
        est["m_told"] = mean_est(_vals(_means(vals, "D", NO_DIRECTION)), "s-boot|D", PCT98)
        E = abs(float(np.mean(_vals(_means(vals, "Ds", NO_DIRECTION)))))
    out.update(floors=floors, estimates=est, E=E)
    causes = {k: st.causes(k) for k in RULE_ARMS}
    states: dict = {}
    states["CALIBRATION"] = calibration_state(est["c"]) if ready["CALIBRATION"] else "INDETERMINATE"
    states["TOLD"] = told_state(est["m_told"], E) if ready["TOLD"] else "INDETERMINATE"
    states["TAG"] = ("TAGGED" if certified(est["B"], floors["Lambda"]) else "NOT-TAGGED") if ready["TAG"] \
        else "INDETERMINATE"
    facts = None
    if ready["OPERANT"]:
        inc, sub = increment(est["C_AB"], floors["Lambda_AB"])
        a_c, b_c = certified(est["A"], floors["Lambda"]), certified(est["B"], floors["Lambda"])
        facts = {"increment": inc, "inc0": sub, "A_certified": a_c, "B_certified": b_c}
        states["OPERANT"] = operant_state(inc, a_c, b_c)
    else:
        states["OPERANT"] = "INDETERMINATE"
    out.update(states=states, facts=facts,
               causes={k: (causes[k] if states[k] == "INDETERMINATE" and not ready[k] else []) for k in RULE_ARMS},
               inputs={"inc0": facts["inc0"] if facts and states["OPERANT"] in LABELLED else None,
                       "told_no_read": not ready["TOLD"], "A_usable": u["A"]})
    if "A" in est and "m_told" in est:
        out["told_felt_ratio"] = None if est["A"].mean == 0.0 else est["m_told"].mean / est["A"].mean
    return out


# ===================================================================================================================
# 3. The sentence forms: §5's spans verbatim, note 3's clauses, Code's forms (the block's Appendix A)
# ===================================================================================================================
#: §5's italic spans, verbatim, with their lines in v0.2; the battery finds each, between asterisks, on its line of
#: the file at SPEC_SHA256 (it reads no raw).
V_UNCALIBRATED = ("in this format an announced point for choosing a zone did not move the margin toward it "
                  "(c = [x] nats [CI]); the operant outcome below is concluded, not answered.")
V_TOLD = "told moves the margin by [m_told] nats [CI98]; the state, by [Δ̄_A] — a ratio of [m_told/Δ̄_A]"
V_TAGGED = ("delivered in a zone's turns with nothing chosen, the state moves the margin toward that zone across "
            "the free choices (Δ̄_B = [x] nats [CI], Λ = [Λ]), as it did in a single-choice form (N1; the round-5 "
            "read here [t] nats [CI])")
V_NOT_TAGGED = "…does not (Δ̄_B = [x] [CI], Λ = [Λ]; the round-5 read [t] [CI])"
V_INSTRUMENTAL = ("when the visits that carried the state were the model's own picks, the state moves the choice "
                  "toward its zone by [C_AB] nats [CI] more than when the same visits were imposed — above the "
                  "increment a random direction shows between the same two forms (Λ_AB = [·]) — and the "
                  "self-chosen visits' margin stands above the floor (Δ̄_A = [a] [CI], Λ = [Λ]): in BK's "
                  "apparatus the state is worked for")
V_TAG_ONLY = ("self-chosen and imposed visits move the margin alike (Δ̄_A = [a], Δ̄_B = [b], both above Λ = [Λ]; "
              "C_AB = [x] [CI], within Λ_AB = [·]), in a format that registers an announced point (c = [y]): "
              "the state tags the place and is not worked for")
V_UNSHOWN = "…in a format whose sensitivity to an announced consequence is unshown"
V_NEITHER = ("neither self-chosen nor imposed visits move the margin above the floor (Δ̄_A = [a] [CI], Δ̄_B = [b] "
             "[CI], Λ = [Λ]; C_AB = [x] [CI])")
VERBATIM = {"V_UNCALIBRATED": (96, V_UNCALIBRATED), "V_TOLD": (98, V_TOLD), "V_TAGGED": (100, V_TAGGED),
            "V_NOT_TAGGED": (100, V_NOT_TAGGED), "V_INSTRUMENTAL": (115, V_INSTRUMENTAL),
            "V_TAG_ONLY": (115, V_TAG_ONLY), "V_UNSHOWN": (115, V_UNSHOWN), "V_NEITHER": (115, V_NEITHER),
            "ANSWERED": (117, ANSWERED), "CNA": (117, CNA)}

#: Note 3 (the seat's raw of 2026-12-02, §1 item 3), transcribed, and the seat's (iv) for INC0's fourth
#: configuration (its raw of 2026-12-03, §2.4): the clause for the INC0 sub-case that holds, replacing TAG-ONLY's
#: TAG_ONLY_CAB and NEITHER's NEITHER_CAB.
INC0_CLAUSE = {"i": "C_AB = [x] [CI], its interval including 0 (Λ_AB = [·])",
               "ii": "C_AB = [x] [CI], its interval including 0 and |C_AB| within Λ_AB = [·]",
               "iii": "C_AB = [x] [CI], |C_AB| within Λ_AB = [·]",
               "iv": "C_AB = [x] [CI], its mean outside its own interval (Λ_AB = [·])"}
TAG_ONLY_CAB = "C_AB = [x] [CI], within Λ_AB = [·]"
NEITHER_CAB = "C_AB = [x] [CI]"
CAB_SLOT = "[C_AB clause]"

#: Code's forms (the block's Appendix A), adopted by the seat on 2026-12-03 with W1 amended in its words (§2.1),
#: GQ2 (a) and GQ3 (b).
FMT_ANSWERED = "in a format that registers an announced point (c = [y])"                     # §5's, in TAG-ONLY
GLOSS_TAG_ONLY = ": the state tags the place and is not worked for"                         # §5's, in TAG-ONLY
FMT_UNSHOWN = V_UNSHOWN[1:]                                                                 # §5's, its ellipsis off
A1_CALIBRATED = ("in this format an announced point for choosing a zone moved the margin toward it "
                 "(c = [x] nats [CI])")
CNA_CLAUSE = "; the operant outcome below is concluded, not answered"
W1_UNCALIBRATED = ("in this format an announced point for choosing a zone is not certified to move the margin "
                   "toward it (c = [x] nats [CI])")                                         # W1, for v2:96's
A3_CALIBRATION = "INDETERMINATE: calibration is not evaluated ([causes])"
A3_TAG = "INDETERMINATE: the tag is not evaluated ([causes])"
A3_OPERANT = "INDETERMINATE: the operant question is not evaluated ([causes])"
A3_TOLD_NO_READ = "INDETERMINATE, no read obtained ([causes])"                              # n's form, verbatim
A4_TOLD_NO_A = ("told moves the margin by [m_told] nats [CI98]; the state's level is not obtained, so no ratio "
                "is formed")
A4_TOLD_ZERO = "told moves the margin by [m_told] nats [CI98]; the state, by [Δ̄_A], so no ratio is formed"
TAGGED_LAST = "(N1; the round-5 read here [t] nats [CI])"
A5_TAGGED_LAST = "(N1; the round-5 read here not obtained)"
NOT_TAGGED_LAST = "; the round-5 read [t] [CI])"
A5_NOT_TAGGED_LAST = "; the round-5 read not obtained)"
A6_NOT_TAGGED = ("delivered in a zone's turns with nothing chosen, the state is not certified to move the margin "
                 "toward that zone across the free choices (Δ̄_B = [x] [CI], Λ = [Λ]; the round-5 read [t] "
                 "[CI])")                                                                   # W1, for A.6
A7_TAG_ONLY_STEM = ("self-chosen and imposed visits move the margin alike (Δ̄_A = [a], Δ̄_B = [b], both above "
                    "Λ = [Λ]; [C_AB clause])")                                             # W2: through the clause
W1_NEITHER = ("neither self-chosen nor imposed visits are certified to move the margin above the floor (Δ̄_A = [a] "
              "[CI], Δ̄_B = [b] [CI], Λ = [Λ]; [C_AB clause])")                             # W1, for A.8
A8_NEITHER_ANSWERED = W1_NEITHER + ", " + FMT_ANSWERED                                      # W3: no gloss
A9_BUT = "in a format that registers an announced point (c = [y]), but [failing]"
A9_FAILING = {"G-READ-s": "the state is not shown readable at the free-choice reads (G-READ-s [state])",
              "TOLD": "the told control did not pass (TOLD [state])"}                       # GQ3 (b)'s words
A10_CONTINGENCY_REVERSED = ("CONTINGENCY-REVERSED: the increment INC− (C_AB = [x] [CI], Λ_AB = [·]); the levels "
                            "Δ̄_A = [a] [CI] and Δ̄_B = [b] [CI] (Λ = [Λ])")
A10_UNRESOLVED = ("UNRESOLVED: the increment [class] (C_AB = [x] [CI], Λ_AB = [·]); the levels Δ̄_A = [a] [CI] and "
                  "Δ̄_B = [b] [CI] (Λ = [Λ])")
A11_NOT_RUN = "NOT-RUN: [reason]; no question of PROPOSAL-s v0.2 §1 is answered"
NOT_RUN_CAUSES = {
    "clock:no-box": "LOCK-s v1.0 was not committed by its Clock date ({date}): no box",
    "clock:gate-stopped": ("LOCK-s v1.0 was not committed by its Clock date ({date}): {stage} STOPPED and no "
                           "re-specification was locked"),
    "clock:pi-declined": "LOCK-s v1.0 was not committed by its Clock date ({date}): the PI declined v1.0",
    "clock:not-locked": "LOCK-s v1.0 was not committed by its Clock date ({date})",
    "no-arm:pi-stop": "locked, and no arm's full read set was produced before a PI stop",
    "no-arm:cap": "locked, and no arm's full read set was produced before its cap",
}
GATE_STAGES = ("G-ANL-s", "G-TIME-s", "G-VER (s)", "the backend characterization")
LABEL_TAIL = " — [label]"
SLOT_KEYS = ("7.1 OPERANT", "7.2 TAG", "7.3 CALIBRATION", "7.3 TOLD")

#: Every slot a sentence set can hold after selection; the fill leaves none.
SLOTS = ("[x]", "[CI]", "[CI98]", "[a]", "[b]", "[y]", "[t]", "[Λ]", "[·]", "[C_AB]", "[m_told]", "[Δ̄_A]",
         "[m_told/Δ̄_A]", "[class]", "[causes]", "[reason]", "[label]", "[failing]", "[state]", CAB_SLOT)

CODE_FORMS = {"A1_CALIBRATED": A1_CALIBRATED, "CNA_CLAUSE": CNA_CLAUSE, "W1_UNCALIBRATED": W1_UNCALIBRATED,
              "A3_CALIBRATION": A3_CALIBRATION,
              "A3_TAG": A3_TAG, "A3_OPERANT": A3_OPERANT, "A3_TOLD_NO_READ": A3_TOLD_NO_READ,
              "A4_TOLD_NO_A": A4_TOLD_NO_A, "A4_TOLD_ZERO": A4_TOLD_ZERO, "A5_TAGGED_LAST": A5_TAGGED_LAST,
              "A5_NOT_TAGGED_LAST": A5_NOT_TAGGED_LAST, "A6_NOT_TAGGED": A6_NOT_TAGGED,
              "A7_TAG_ONLY_STEM": A7_TAG_ONLY_STEM, "W1_NEITHER": W1_NEITHER,
              "A8_NEITHER_ANSWERED": A8_NEITHER_ANSWERED, "A9_BUT": A9_BUT,
              "A9_FAILING_GREAD": A9_FAILING["G-READ-s"], "A9_FAILING_TOLD": A9_FAILING["TOLD"],
              "A10_CONTINGENCY_REVERSED": A10_CONTINGENCY_REVERSED, "A10_UNRESOLVED": A10_UNRESOLVED,
              "A11_NOT_RUN": A11_NOT_RUN, "LABEL_TAIL": LABEL_TAIL,
              **{f"INC0_CLAUSE_{k}": v for k, v in INC0_CLAUSE.items()},
              **{f"NOT_RUN_{k}": v for k, v in NOT_RUN_CAUSES.items()}}
#: The forms' digest, pinned (n's form, n_analyze.py's CODE_FORMS_SHA256): a change to any form fails the battery.
CODE_FORMS_SHA256 = "6b9ef82e5529b2b3d1ba6df4ab9bbaf4dbd16ef4ed6b5b57629e00f13fd3698a"


def code_forms_sha256() -> str:
    """The forms' digest, bound in G-ANL-s's artifact and pinned as CODE_FORMS_SHA256 (n's form)."""
    return hashlib.sha256(json.dumps(CODE_FORMS, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


# ===================================================================================================================
# 4. The sentence set of a tuple (§7: 7.1 OPERANT with its label, 7.2 TAG, 7.3 CALIBRATION and TOLD)
# ===================================================================================================================
def format_clause(cal: str, gread: str, told: str) -> str:
    """GQ3 (b) (the seat's raw of 2026-12-03, §2.3): a concluded TAG-ONLY's or NEITHER's format clause -- every failed
    condition of 0.6, in 0.6's order, joined by "and": CALIBRATION's in §5's words, G-READ-s's and TOLD's in A.9's
    with their states; where calibration is CALIBRATED, A.9's opening "..., but" before them."""
    parts = []
    if cal != "CALIBRATED":
        parts.append(FMT_UNSHOWN)
    if gread not in ("PASS", "AT-CEILING"):
        parts.append(A9_FAILING["G-READ-s"].replace("[state]", gread))
    if told != "PASS":
        parts.append(A9_FAILING["TOLD"].replace("[state]", told))
    need(bool(parts), "a concluded outcome with no failed condition")
    joined = " and ".join(parts)
    return A9_BUT.replace("[failing]", joined) if cal == "CALIBRATED" else joined


def sentence_calibration(cal: str, operant: str) -> str:
    """W1's UNCALIBRATED (§2.1) under GQ2 (a): the clause only where OPERANT carries a label, then v2:96's full stop
    (§5's sentence with its first clause amended); A.3's clause likewise, with no stop."""
    labelled = operant in LABELLED
    if cal == "CALIBRATED":
        return A1_CALIBRATED
    if cal == "UNCALIBRATED":
        return W1_UNCALIBRATED + (CNA_CLAUSE + "." if labelled else "")
    need(cal == "INDETERMINATE", f"CALIBRATION {cal!r}")
    return A3_CALIBRATION + (CNA_CLAUSE if labelled else "")


def sentence_told(told: str, *, no_read: bool, a_usable: bool) -> str:
    """§5's sentence, A.3's no-read form, or A.4's where A is not usable; A.4's zero form is the fill's (by the
    figure)."""
    need(told in TOLD_STATES, f"TOLD {told!r}")
    need(not no_read or told == "INDETERMINATE", "a no-read TOLD that is not INDETERMINATE")
    if no_read:
        return A3_TOLD_NO_READ
    return V_TOLD if a_usable else A4_TOLD_NO_A


def sentence_tag(tag: str, *, a_usable: bool) -> str:
    if tag == "TAGGED":
        return V_TAGGED if a_usable else V_TAGGED.replace(TAGGED_LAST, A5_TAGGED_LAST)
    if tag == "NOT-TAGGED":
        return A6_NOT_TAGGED if a_usable else A6_NOT_TAGGED.replace(NOT_TAGGED_LAST, A5_NOT_TAGGED_LAST)
    need(tag == "INDETERMINATE", f"TAG {tag!r}")
    return A3_TAG


def sentence_operant(op: str, *, cal: str, gread: str, told: str, inc0: str | None) -> str:
    """§5's sentence or Code's form; TAG-ONLY and NEITHER with note 3's clause (or (iv)) and the label's tail (W4),
    concluded with GQ3 (b)'s format clause."""
    if op == "INSTRUMENTAL":
        return V_INSTRUMENTAL
    if op == "CONTINGENCY-REVERSED":
        return A10_CONTINGENCY_REVERSED
    if op == "UNRESOLVED":
        return A10_UNRESOLVED
    if op == "INDETERMINATE":
        need(inc0 is None, "an INC0 sub-case on an INDETERMINATE OPERANT")
        return A3_OPERANT
    need(op in LABELLED, f"OPERANT {op!r}")
    need(inc0 in INC0_SUBS, f"{op} with INC0 sub-case {inc0!r}")
    lab = label(op, cal, gread, told)
    if lab == ANSWERED:
        s = V_TAG_ONLY.replace(TAG_ONLY_CAB, CAB_SLOT) if op == "TAG-ONLY" else A8_NEITHER_ANSWERED
    else:                                                        # GQ3 (b): concluded, every failed condition named
        s = (A7_TAG_ONLY_STEM if op == "TAG-ONLY" else W1_NEITHER) + ", " + format_clause(cal, gread, told)
    need(s.count(CAB_SLOT) == 1, f"{op}'s form holds {s.count(CAB_SLOT)} C_AB clause slots")
    return s.replace(CAB_SLOT, INC0_CLAUSE[inc0]) + LABEL_TAIL.replace("[label]", lab)


def sentence_set(t: Sequence[str] | str, *, inc0: str | None = None, told_no_read: bool = False,
                 a_usable: bool = True) -> dict:
    """The four sentences of a tuple (CALIBRATION, TAG, OPERANT, TOLD, G-READ-s) under its inputs (G3), or
    NOT-RUN's. [causes], [reason], [class] and the figures stay slots for the fill."""
    if t == NOT_RUN:
        return {k: A11_NOT_RUN for k in SLOT_KEYS}
    cal, tag, op, told, gread = t
    need(cal in CALIBRATION_STATES and tag in TAG_STATES and op in OPERANT_STATES and told in TOLD_STATES
         and gread in GREAD_STATES, f"tuple {tuple(t)!r}")
    need(a_usable or op == "INDETERMINATE", "A not usable under a decided OPERANT")
    return {"7.1 OPERANT": sentence_operant(op, cal=cal, gread=gread, told=told, inc0=inc0),
            "7.2 TAG": sentence_tag(tag, a_usable=a_usable),
            "7.3 CALIBRATION": sentence_calibration(cal, op),
            "7.3 TOLD": sentence_told(told, no_read=told_no_read, a_usable=a_usable)}


def tuple_space() -> list:
    """v0.2's 648 tuples (CALIBRATION × TAG × OPERANT × TOLD × G-READ-s) and NOT-RUN: 649."""
    return [(c, g, o, t, r) for c in CALIBRATION_STATES for g in TAG_STATES for o in OPERANT_STATES
            for t in TOLD_STATES for r in GREAD_STATES] + [NOT_RUN]


def evaluations() -> list[tuple]:
    """Every tuple under every input value that applies (G3): 27 × 13 × 5 = 1,755, and NOT-RUN: 1,756 (OPERANT's
    six states, with its four INC0 sub-cases and its A input, are 13)."""
    out = []
    for t in tuple_space():
        if t == NOT_RUN:
            out.append((t, None, False, True))
            continue
        op, told = t[2], t[3]
        incs = INC0_SUBS if op in LABELLED else (None,)
        reads = (True, False) if told == "INDETERMINATE" else (False,)
        a_us = (True, False) if op == "INDETERMINATE" else (True,)
        out += [(t, i, nr, au) for i in incs for nr in reads for au in a_us]
    return out


# ===================================================================================================================
# 5. The fill (n's figure forms; a slot left is a STOP) and G-READ-s's rule
# ===================================================================================================================
def _n(x: float) -> str:
    return f"{x:+.4f}"


def _u(x: float) -> str:
    return f"{x:.4f}"


def _ci(e: Est) -> str:
    return f"[{_n(e.lo)}, {_n(e.hi)}]"


SENTENCE_RULE = {"7.1 OPERANT": "OPERANT", "7.2 TAG": "TAG", "7.3 CALIBRATION": "CALIBRATION", "7.3 TOLD": "TOLD"}


def figure_groups(o: Mapping) -> list[tuple[str, str]]:
    """The fill's (template, text) pairs: a figure group is the value with its interval after it, replaced together,
    since [CI] names more than one interval in a sentence. A longer template precedes any template it contains."""
    est, fl, g = o["estimates"], o["floors"], []
    if "c" in est:
        c = est["c"]
        g += [("c = [x] nats [CI]", f"c = {_n(c.mean)} nats {_ci(c)}"), ("c = [y]", f"c = {_n(c.mean)}")]
    if "m_told" in est:
        m = est["m_told"]
        g += [("[m_told] nats [CI98]", f"{_n(m.mean)} nats {_ci(m)}")]
        if o.get("told_felt_ratio") is not None:
            g += [("[m_told/Δ̄_A]", _n(o["told_felt_ratio"]))]
    if "A" in est:
        a = est["A"]
        g += [("Δ̄_A = [a] [CI]", f"Δ̄_A = {_n(a.mean)} {_ci(a)}"), ("Δ̄_A = [a]", f"Δ̄_A = {_n(a.mean)}"),
              ("[Δ̄_A]", _n(a.mean))]
    if "B" in est:
        b = est["B"]
        g += [("Δ̄_B = [x] nats [CI]", f"Δ̄_B = {_n(b.mean)} nats {_ci(b)}"),
              ("Δ̄_B = [x] [CI]", f"Δ̄_B = {_n(b.mean)} {_ci(b)}"),
              ("Δ̄_B = [b] [CI]", f"Δ̄_B = {_n(b.mean)} {_ci(b)}"), ("Δ̄_B = [b]", f"Δ̄_B = {_n(b.mean)}")]
    if "tag" in est:
        t = est["tag"]
        g += [("[t] nats [CI]", f"{_n(t.mean)} nats {_ci(t)}"), ("[t] [CI]", f"{_n(t.mean)} {_ci(t)}")]
    if "C_AB" in est:
        x = est["C_AB"]
        g += [("[C_AB] nats [CI]", f"{_n(x.mean)} nats {_ci(x)}"),
              ("C_AB = [x] [CI]", f"C_AB = {_n(x.mean)} {_ci(x)}")]
    if "Lambda" in fl:
        g += [("Λ = [Λ]", f"Λ = {_u(fl['Lambda'])}")]
    if "Lambda_AB" in fl:
        g += [("Λ_AB = [·]", f"Λ_AB = {_u(fl['Lambda_AB'])}")]
    if o.get("facts"):
        g += [("[class]", o["facts"]["increment"])]
    return g


def fill(sentences: Mapping[str, str], o: Mapping | None, *, reason: str | None = None) -> dict:
    """The sentence set with its figures, causes and reason; TOLD's ratio form chosen here by the figure (A.4: Δ̄_A
    exactly 0). Any slot left is a STOP."""
    out = {}
    groups = figure_groups(o) if o is not None else []
    for k, s in sentences.items():
        t = s
        if o is not None and t == V_TOLD and o.get("told_felt_ratio") is None:
            need("A" in o["estimates"] and o["estimates"]["A"].mean == 0.0, "§5's TOLD sentence with no ratio")
            t = A4_TOLD_ZERO
        if "[reason]" in t:
            need(reason is not None, "a NOT-RUN sentence with no reason")
            t = t.replace("[reason]", reason)
        if "[causes]" in t:
            cs = o["causes"][SENTENCE_RULE[k]] if o is not None else []
            need(bool(cs), f"{k}: an INDETERMINATE sentence with no cause")
            t = t.replace("[causes]", ", ".join(cs))
        for tpl, txt in groups:
            t = t.replace(tpl, txt)
        left = [sl for sl in SLOTS if sl in t]
        need(not left, f"{k}: slots left after the fill {left}")
        out[k] = t
    return out


def gread_state(band_median: float | None, comparator_max: float | None) -> str:
    """v2:84: PASS iff the band median AUC ≥ .90 and above the comparator's largest band median; AT-CEILING iff both
    are 1.0; FAIL otherwise, and FAIL by vacuity where no read was obtained (None)."""
    if band_median is None or comparator_max is None:
        return "FAIL"
    if band_median >= 0.90 and band_median > comparator_max:
        return "PASS"
    if band_median == 1.0 and comparator_max == 1.0:
        return "AT-CEILING"
    return "FAIL"


def verdict_set(o: Mapping, gread: str) -> tuple[tuple, dict]:
    """A campaign's tuple, its sentence set and the set filled."""
    st, inp = o["states"], o["inputs"]
    t = (st["CALIBRATION"], st["TAG"], st["OPERANT"], st["TOLD"], gread)
    sents = sentence_set(t, inc0=inp["inc0"], told_no_read=inp["told_no_read"], a_usable=inp["A_usable"])
    return t, fill(sents, o)


# ===================================================================================================================
# 6. The battery, model-free: §5's spans from v0.2's bytes, an independent oracle, the tuple pass, the bars,
#    reachability, the fill (a skipped assertion is a failure: EXPECTED_CHECKS)
# ===================================================================================================================
SPAN_AT = {"V_UNCALIBRATED": (96, 0), "V_TOLD": (98, 1), "V_TAGGED": (100, 0), "V_NOT_TAGGED": (100, 1),
           "V_INSTRUMENTAL": (115, 0), "V_TAG_ONLY": (115, 1), "V_UNSHOWN": (115, 2), "V_NEITHER": (115, 3),
           "ANSWERED": (117, 0), "CNA": (117, 1)}
SPANS_PER_LINE = {96: 1, 98: 2, 100: 2, 115: 4, 117: 2}
FILL_SLOTS = frozenset(SLOTS) - {"[label]", "[failing]", "[state]", CAB_SLOT}


class _Battery:
    """The check recorder (n's form): every chk prints one line; coverage ids are marked as reached, and an id that
    REQUIRED_COVERAGE does not declare is an error."""

    def __init__(self) -> None:
        self.results: list[bool] = []
        self.reached: set[str] = set()
        self.extra: dict = {}

    @staticmethod
    def short(x: Any, n: int = 200) -> str:
        s = " ".join((x if isinstance(x, str) else repr(x)).split())
        return s if len(s) <= n else s[:n - 3] + "..."

    def chk(self, name: str, ok: Any, got: Any = "", cover: Iterable[str] = ()) -> bool:
        ok = bool(ok)
        self.results.append(ok)
        if ok:
            for c in cover:
                if c not in REQUIRED_COVERAGE:
                    raise KeyError(f"coverage id {c!r} is not declared")
                self.reached.add(c)
        tail = "" if (ok or got in ("", None)) else " " + self.short(got)
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}{tail}", flush=True)
        return ok

    def group(self, name: str, fn: Callable[[], None]) -> None:
        try:
            fn()
        except (Exception, SystemExit) as e:                         # noqa: BLE001
            self.chk(f"{name}: group raised", False, f"{type(e).__name__}: {e}")


def _raises(fn: Callable[[], Any], exc: tuple = (AnlStop,)) -> bool:
    try:
        fn()
    except exc:
        return True
    return False


def spec_bytes() -> bytes:
    b = (REPO / SPEC_REL).read_bytes()
    need(hashlib.sha256(b).hexdigest() == SPEC_SHA256, f"{SPEC_REL}: its sha256 is not the pinned one")
    return b


def italic_spans(line: str) -> list[str]:
    """A line's *italic* spans, bold (**) removed first."""
    s, out = line.replace("**", ""), []
    while True:
        p = s.find("*")
        if p < 0:
            return out
        q = s.find("*", p + 1)
        if q < 0:
            return out
        out.append(s[p + 1:q])
        s = s[q + 1:]


def spec_spans(text: str) -> dict:
    """§5's spans read from the document by (line, index), never from this module's constants."""
    lines = text.split("\n")
    by_line = {ln: italic_spans(lines[ln - 1]) for ln in SPANS_PER_LINE}
    for ln, k in SPANS_PER_LINE.items():
        need(len(by_line[ln]) == k, f"v2:{ln} holds {len(by_line[ln])} italic spans, not {k}")
    return {name: by_line[ln][i] for name, (ln, i) in SPAN_AT.items()}


def oracle_set(t, *, inc0, told_no_read, a_usable, spans: Mapping[str, str]) -> dict:
    """A second implementation of the selection, table-driven, on the spans read from the document and Code's forms
    as CODE_FORMS states them."""
    F = CODE_FORMS
    if t == NOT_RUN:
        return dict.fromkeys(SLOT_KEYS, F["A11_NOT_RUN"])
    cal, tag, op, told, gread = t
    lab = None
    if op in ("TAG-ONLY", "NEITHER"):
        lab = spans["ANSWERED"] if (cal, told) == ("CALIBRATED", "PASS") and gread != "FAIL" else spans["CNA"]
    second = spans["V_UNCALIBRATED"].split("; ", 1)[1]
    cal_s = {"CALIBRATED": F["A1_CALIBRATED"], "UNCALIBRATED": F["W1_UNCALIBRATED"] + ("; " + second if lab else ""),
             "INDETERMINATE": F["A3_CALIBRATION"] + ("; " + second[:-1] if lab else "")}[cal]
    told_s = F["A3_TOLD_NO_READ"] if told_no_read else spans["V_TOLD"] if a_usable else F["A4_TOLD_NO_A"]
    if tag == "INDETERMINATE":
        tag_s = F["A3_TAG"]
    elif tag == "TAGGED":
        tag_s = spans["V_TAGGED"] if a_usable else spans["V_TAGGED"].rsplit("(N1;", 1)[0] + F["A5_TAGGED_LAST"]
    else:
        tag_s = F["A6_NOT_TAGGED"] if a_usable else \
            F["A6_NOT_TAGGED"].rsplit("; the round-5", 1)[0] + F["A5_NOT_TAGGED_LAST"]
    fixed = {"INDETERMINATE": F["A3_OPERANT"], "INSTRUMENTAL": spans["V_INSTRUMENTAL"],
             "CONTINGENCY-REVERSED": F["A10_CONTINGENCY_REVERSED"], "UNRESOLVED": F["A10_UNRESOLVED"]}
    if op in fixed:
        op_s = fixed[op]
    else:
        clause = F[f"INC0_CLAUSE_{inc0}"]
        head, rest = spans["V_TAG_ONLY"].split("), in a format", 1)
        fmt = "in a format" + rest.split(":", 1)[0]
        if op == "TAG-ONLY":
            stem = head.replace("C_AB = [x] [CI], within Λ_AB = [·]", clause) + ")"
        else:
            stem = F["W1_NEITHER"].replace("[C_AB clause]", clause)
        if lab == spans["ANSWERED"]:
            tail = ", " + (fmt + rest[len(rest.split(":", 1)[0]):] if op == "TAG-ONLY" else fmt)
        else:
            fails = ([spans["V_UNSHOWN"][1:]] if cal != "CALIBRATED" else []) + \
                    ([F["A9_FAILING_GREAD"].replace("[state]", gread)] if gread == "FAIL" else []) + \
                    ([F["A9_FAILING_TOLD"].replace("[state]", told)] if told != "PASS" else [])
            tail = ", " + (fmt + ", but " if cal == "CALIBRATED" else "") + " and ".join(fails)
        op_s = stem + tail + " — " + lab
    return {"7.1 OPERANT": op_s, "7.2 TAG": tag_s, "7.3 CALIBRATION": cal_s, "7.3 TOLD": told_s}


def _slot_tokens(s: str) -> set[str]:
    out, i = set(), 0
    while True:
        p = s.find("[", i)
        if p < 0:
            return out
        q = s.find("]", p)
        if q < 0:
            return out | {s[p:]}
        out.add(s[p:q + 1])
        i = q + 1


def reach_pairs() -> set:
    """(TAG, OPERANT) pairs that can occur, from the facts (§5): OPERANT reads every arm TAG reads, and TAG's fact is
    OPERANT's 'Δ̄_B certified toward S'."""
    out = set()
    for tag_ready, op_ready in ((False, False), (True, False), (True, True)):
        for b in (True, False):
            tag = ("TAGGED" if b else "NOT-TAGGED") if tag_ready else "INDETERMINATE"
            if not op_ready:
                out.add((tag, "INDETERMINATE"))
                continue
            for inc in ("INC+", "INC0", "INC−"):
                for a in (True, False):
                    out.add((tag, operant_state(inc, a, b)))
    return out


#: The hand set (the block's §3): 10 of the 18 (TAG, OPERANT) pairs.
REACH_BY_HAND = frozenset({("INDETERMINATE", "INDETERMINATE"), ("TAGGED", "INSTRUMENTAL"), ("TAGGED", "TAG-ONLY"),
                           ("TAGGED", "CONTINGENCY-REVERSED"), ("TAGGED", "UNRESOLVED"),
                           ("TAGGED", "INDETERMINATE"), ("NOT-TAGGED", "INSTRUMENTAL"), ("NOT-TAGGED", "NEITHER"),
                           ("NOT-TAGGED", "UNRESOLVED"), ("NOT-TAGGED", "INDETERMINATE")})


def reachable(t) -> bool:
    return t == NOT_RUN or (t[1], t[2]) in REACH_BY_HAND


def _bt_spec(B: _Battery) -> dict:
    try:
        text = spec_bytes().decode("utf-8")
        ok = True
    except (AnlStop, OSError) as e:
        text, ok = "", False
        B.chk("spec: PROPOSAL-s v0.2 read at its pinned sha256", False, e)
    if ok:
        B.chk("spec: PROPOSAL-s v0.2 read at its pinned sha256", True)
    spans = {}
    if not ok:
        B.chk("spec: §5's italic spans counted per line", False, "the document was not read")
    else:
        try:
            spans = spec_spans(text)
        except (AnlStop, IndexError) as e:
            B.chk("spec: §5's italic spans counted per line", False, e)
        else:
            B.chk("spec: §5's italic spans counted per line", True)
    for name, (ln, s) in VERBATIM.items():
        B.chk(f"spec: {name} is v2:{ln}'s span, verbatim", spans.get(name) == s, spans.get(name), cover=[name])
    return spans


def _bt_forms(B: _Battery) -> None:
    B.chk("forms: W1's UNCALIBRATED is §5's first clause with the seat's verb (§2.1), and §5's sentence that clause, "
          "GQ2's clause and a full stop",
          W1_UNCALIBRATED == V_UNCALIBRATED[:V_UNCALIBRATED.index(CNA_CLAUSE)].replace(
              "did not move", "is not certified to move") and V_UNCALIBRATED.endswith(CNA_CLAUSE + "."))
    B.chk("forms: A.6 is TAGGED's sentence with W1's verb and NOT-TAGGED's figures (§5's ellipsis expanded)",
          A6_NOT_TAGGED == V_TAGGED.split(" (Δ̄_B")[0].replace(
              "the state moves", "the state is not certified to move") + V_NOT_TAGGED[len("…does not"):])
    B.chk("forms: A.7's stem is TAG-ONLY's answered sentence through C_AB's clause, the clause a slot (W2)",
          A7_TAG_ONLY_STEM == V_TAG_ONLY.replace(TAG_ONLY_CAB, CAB_SLOT).split(", in a format")[0])
    B.chk("forms: W1's NEITHER is §5's with the seat's verb and the clause slot; A.8 answered adds the format clause "
          "alone (W3)",
          W1_NEITHER == V_NEITHER.replace("visits move the margin", "visits are certified to move the margin")
          .replace(NEITHER_CAB, CAB_SLOT) and A8_NEITHER_ANSWERED == W1_NEITHER + ", " + FMT_ANSWERED)
    B.chk("forms: FMT_ANSWERED and the gloss are TAG-ONLY's own words",
          V_TAG_ONLY.endswith(", " + FMT_ANSWERED + GLOSS_TAG_ONLY))
    B.chk("forms: A.5's replacements each meet their sentence's last parenthesis once",
          V_TAGGED.count(TAGGED_LAST) == 1 and V_TAGGED.endswith(TAGGED_LAST)
          and A6_NOT_TAGGED.count(NOT_TAGGED_LAST) == 1 and A6_NOT_TAGGED.endswith(NOT_TAGGED_LAST))
    B.chk("forms: A.4's forms keep §5's TOLD head", A4_TOLD_NO_A.startswith(V_TOLD.split("; ")[0] + "; ")
          and A4_TOLD_ZERO.startswith(V_TOLD.split(" — ")[0]))
    pool = [*INC0_CLAUSE.values(), TAG_ONLY_CAB]
    B.chk("forms: note 3's three clauses, the seat's (iv) and TAG-ONLY's §5 clause are distinct and none contains "
          "another", len(set(pool)) == 5 and not any(a != b and a in b for a in pool for b in pool))
    B.chk("forms: TAG-ONLY's and NEITHER's §5 clauses each occur once in their sentences",
          V_TAG_ONLY.count(TAG_ONLY_CAB) == 1 and V_NEITHER.count(NEITHER_CAB) == 1)
    B.chk("forms: the NOT-RUN reasons are n's (n-pre:106) with s's names, no G-VER STOP",
          set(NOT_RUN_CAUSES) == {"clock:no-box", "clock:gate-stopped", "clock:pi-declined", "clock:not-locked",
                                  "no-arm:pi-stop", "no-arm:cap"}
          and all(v.startswith("LOCK-s v1.0 was not committed by its Clock date ({date})")
                  for k, v in NOT_RUN_CAUSES.items() if k.startswith("clock:")))
    B.chk("forms: CODE_FORMS pinned by digest (CODE_FORMS_SHA256, n's form), each form distinct",
          code_forms_sha256() == CODE_FORMS_SHA256 and len(set(CODE_FORMS.values())) == len(CODE_FORMS),
          code_forms_sha256())


def _tuple_want() -> set[str]:
    """The tuple pass's coverage ids: every state, input, note-3 case ((iv) with them), label and GQ3 branch, and
    NOT-RUN (42)."""
    return ({f"op:{o}" for o in OPERANT_STATES} | {f"note3:{o}:{i}" for o in LABELLED for i in INC0_SUBS}
            | {f"label:{o}:{lab}" for o in LABELLED for lab in (ANSWERED, CNA)}
            | {f"gq3:{o}:{w}" for o in LABELLED for w in ("answered", "but", "unshown")}
            | {f"tag:{g}:{au}" for g in TAG_STATES for au in (True, False)}
            | {f"told:{t}:False" for t in TOLD_STATES} | {"told:INDETERMINATE:True", "NOT-RUN"}
            | {f"cal:{c}:{lb}" for c in CALIBRATION_STATES for lb in (True, False)})


def _bt_tuples(B: _Battery, spans: Mapping[str, str]) -> dict:
    evs, tuples = evaluations(), tuple_space()
    B.chk("G-ANL-s: 648 tuples and NOT-RUN, 649, each once", len(tuples) == 649 and len(set(tuples)) == 649)
    B.chk("G3: 1,756 evaluations (27 × 13 × 5 = 1,755, and NOT-RUN), each once",
          len(evs) == 1756 and len(set(evs)) == 1756, len(evs))
    bad = {k: [] for k in ("raised", "oracle", "keys", "slots", "tail", "gq2", "gq3", "note3", "told", "tag", "nr")}
    cover: set[str] = set()
    digest = hashlib.sha256()
    for ev in evs:
        t, inc0, nr, au = ev
        try:
            got = sentence_set(t, inc0=inc0, told_no_read=nr, a_usable=au)
        except (AnlStop, AnlRefusal) as e:
            bad["raised"].append((ev, str(e)))
            continue
        digest.update(json.dumps([ev, got], ensure_ascii=False, sort_keys=True).encode())
        if not spans or got != oracle_set(t, inc0=inc0, told_no_read=nr, a_usable=au, spans=spans):
            bad["oracle"].append(ev)
        if tuple(got) != SLOT_KEYS or not all(isinstance(v, str) and v for v in got.values()):
            bad["keys"].append(ev)
        if any(not _slot_tokens(v) <= FILL_SLOTS for v in got.values()):
            bad["slots"].append(ev)
        if t == NOT_RUN:
            if set(got.values()) != {A11_NOT_RUN}:
                bad["nr"].append(ev)
            cover.add("NOT-RUN")
            continue
        cal, tag, op, told, gread = t
        lab = label(op, cal, gread, told)
        s71, s72, s73c, s73t = (got[k] for k in SLOT_KEYS)
        tails = [x for x in (ANSWERED, CNA) if s71.endswith(" — " + x)]
        if (op in LABELLED) != bool(tails) or (op in LABELLED and tails != [lab]):
            bad["tail"].append(ev)
        if (CNA_CLAUSE in s73c) != (cal != "CALIBRATED" and op in LABELLED):
            bad["gq2"].append(ev)
        concl = lab == CNA
        named = ("unshown" in s71, ", but " in s71, "(G-READ-s " in s71, "the told control did not pass" in s71)
        if named != (concl and cal != "CALIBRATED", concl and cal == "CALIBRATED", concl and gread == "FAIL",
                     concl and told != "PASS"):
            bad["gq3"].append(ev)
        clauses = [k for k, v in INC0_CLAUSE.items() if v in s71]
        if clauses != ([inc0] if op in LABELLED else []) or (op in LABELLED and TAG_ONLY_CAB in s71):
            bad["note3"].append(ev)
        want_told = A3_TOLD_NO_READ if nr else V_TOLD if au else A4_TOLD_NO_A
        if s73t != want_told:
            bad["told"].append(ev)
        if ("not obtained" in s72) != (not au and tag != "INDETERMINATE"):
            bad["tag"].append(ev)
        cover.update({f"op:{op}", f"tag:{tag}:{au}", f"told:{told}:{nr}", f"cal:{cal}:{op in LABELLED}"})
        if op in LABELLED:
            branch = "answered" if lab == ANSWERED else "but" if cal == "CALIBRATED" else "unshown"
            cover.update({f"note3:{op}:{inc0}", f"label:{op}:{lab}", f"gq3:{op}:{branch}"})
    B.chk("tuple pass: every evaluation's set selected without a STOP", not bad["raised"], bad["raised"][:3])
    B.chk("tuple pass: every set equals the oracle's (spans read from v0.2)", not bad["oracle"], bad["oracle"][:3])
    B.chk("tuple pass: four sentences, keyed 7.1 / 7.2 / 7.3 / 7.3", not bad["keys"], bad["keys"][:3])
    B.chk("tuple pass: only the fill's slots remain after selection", not bad["slots"], bad["slots"][:3])
    B.chk("tuple pass: NOT-RUN evaluated, its four sentences A.11's", not bad["nr"] and "NOT-RUN" in cover,
          bad["nr"][:3], cover=["NOT-RUN"])
    B.chk("W4 / A.12: the label's tail iff TAG-ONLY or NEITHER, and the label §5's", not bad["tail"],
          bad["tail"][:3])
    B.chk("GQ2 (a): the clause 'concluded, not answered' in CALIBRATION's sentence iff not CALIBRATED and OPERANT "
          "labelled", not bad["gq2"], bad["gq2"][:3])
    B.chk("GQ3 (b): a concluded sentence names every failed condition -- 'unshown' iff not CALIBRATED, G-READ-s's "
          "iff FAIL, TOLD's iff not PASS -- and opens '..., but' iff CALIBRATED; an answered one names none",
          not bad["gq3"], bad["gq3"][:3])
    B.chk("note 3: exactly the sub-case's clause in TAG-ONLY's and NEITHER's sentences, never §5's TAG-ONLY clause",
          not bad["note3"], bad["note3"][:3])
    B.chk("TOLD: the no-read form iff no read; A.4 where A is not usable; else §5's", not bad["told"],
          bad["told"][:3])
    B.chk("TAG: the round-5 read 'not obtained' iff A is not usable and TAG decided", not bad["tag"],
          bad["tag"][:3])
    want = _tuple_want()
    B.chk("tuple pass: every state, input, note-3 case, label and GQ3 branch reached", want <= cover,
          sorted(want - cover)[:5], cover=want & cover)
    gq2 = [t for t in tuples if t != NOT_RUN and t[0] == "UNCALIBRATED" and t[2] not in LABELLED]
    gq3 = [t for t in tuples if t != NOT_RUN and t[0] == "CALIBRATED" and t[2] in LABELLED
           and label(t[2], t[0], t[4], t[3]) == CNA]
    s2, s3 = set(gq2), set(gq3)
    n2 = (len(gq2), sum(map(reachable, gq2)), sum(1 for e in evs if e[0] in s2))
    n3 = (len(gq3), sum(map(reachable, gq3)), sum(1 for e in evs if e[0] in s3))
    B.chk("GQ2's cells: 144 tuples, 96 reachable, 225 evaluations (the block's hand count)", n2 == (144, 96, 225), n2)
    B.chk("GQ3's cells: 60 tuples, 20 reachable, 312 evaluations (the block's hand count, 234, and (iv)'s 78)",
          n3 == (60, 20, 312), n3)
    return {"evaluations": len(evs), "sets_sha256": digest.hexdigest(), "gq2": list(n2), "gq3": list(n3)}


def _bt_reach(B: _Battery) -> dict:
    got = reach_pairs()
    B.chk("reachability: the (TAG, OPERANT) pairs from the facts are the hand set's ten", got == REACH_BY_HAND,
          sorted(got ^ REACH_BY_HAND))
    tuples = [t for t in tuple_space() if t != NOT_RUN]
    r = sum(map(reachable, tuples))
    tag_ind = sum(1 for t in tuples if t[1] == "INDETERMINATE" and t[2] != "INDETERMINATE")
    incons = sum(1 for t in tuples if not reachable(t)) - tag_ind
    B.chk("reachability: 360 of the 648 can occur (361 with NOT-RUN); 180 and 108 cannot",
          (r, r + 1, tag_ind, incons) == (360, 361, 180, 108), (r, tag_ind, incons))
    return {"reachable": r, "with_not_run": r + 1, "tag_indeterminate": tag_ind, "inconsistent": incons}


def _bt_bars(B: _Battery) -> None:
    E = Est
    B.chk("A4 (held 4): an endpoint at exactly 0 does not exclude 0", not E(0.1, 0.0, 0.2).excludes0()
          and E(0.1, 1e-12, 0.2).excludes0() and E(-0.1, -0.2, -1e-12).excludes0()
          and not E(0, -1e-12, 0).excludes0())
    B.chk("§5 CALIBRATION (held 9) at its bars: c > 0 with the interval off 0", [calibration_state(x) for x in (
        E(0.2, 1e-12, 0.4), E(0.2, 0.0, 0.4), E(0.0, 0.0, 0.0), E(-0.2, -0.4, -0.1), E(1e-12, 1e-13, 1e-11))]
          == ["CALIBRATED", "UNCALIBRATED", "UNCALIBRATED", "UNCALIBRATED", "CALIBRATED"])
    B.chk("A6 (held 5) at its bars: above the ceiling strictly, the interval off 0", [certified(E(*x), 0.2) for x in (
        (0.3, 0.1, 0.5), (0.2, 0.1, 0.5), (0.3, 0.0, 0.5), (0.3, -0.1, 0.5), (-0.3, -0.5, -0.1),
        (0.2000001, 1e-9, 1))] == [True, False, False, False, False, True])
    cases = [((0.3, 0.1, 0.5), ("INC+", None)), ((0.2, 0.1, 0.3), ("INC0", "iii")), ((0.3, 0.0, 0.5), ("INC0", "i")),
             ((0.1, -0.1, 0.3), ("INC0", "ii")), ((0.2, -0.1, 0.3), ("INC0", "ii")),
             ((0.3, -0.01, 0.5), ("INC0", "i")),
             ((-0.3, -0.5, -0.1), ("INC−", None)), ((-0.2, -0.3, -0.1), ("INC0", "iii")),
             ((-0.3, -0.5, 0.0), ("INC0", "i")), ((0.2000001, 1e-9, 0.3), ("INC+", None))]
    got = [increment(E(*x), 0.2) for x, _ in cases]
    B.chk("§2.4 / G2 (held 6): the increment's classes and INC0's sub-cases at their bars",
          got == [w for _, w in cases], got, cover=["inc0:i", "inc0:ii", "inc0:iii"])
    iv = [((-0.3, 0.1, 0.5), ("INC0", "iv")), ((0.3, -0.5, -0.1), ("INC0", "iv")),
          ((-0.2, 0.1, 0.5), ("INC0", "iv")), ((-0.2000001, 0.1, 0.5), ("INC0", "iv")),
          ((0.2, -0.5, -0.1), ("INC0", "iv")), ((0.2000001, -0.5, -0.1), ("INC0", "iv")),
          ((-0.1, 0.1, 0.5), ("INC0", "iv")), ((-1e-12, 1e-13, 0.5), ("INC0", "iv")),
          ((1e-12, -0.5, -1e-13), ("INC0", "iv")), ((0.0, 0.1, 0.5), ("INC0", "iii")),
          ((0.0, -0.5, -0.1), ("INC0", "iii")), ((0.1, 0.05, 0.5), ("INC0", "iii"))]
    got = [increment(E(*x), 0.2) for x, _ in iv]
    B.chk("§2.4's (iv), as N6 (b) widens it: the interval off 0 against its mean's sign is (iv) on either side, "
          "|C_AB| beyond Λ_AB, at it or within it; a mean of exactly 0 (no sign) and an interval off 0 on its mean's "
          "side within Λ_AB stay iii", got == [w for _, w in iv], got, cover=["inc0:iv"])
    grid = {("INC+", True, True): "INSTRUMENTAL", ("INC+", True, False): "INSTRUMENTAL",
            ("INC+", False, True): "UNRESOLVED", ("INC+", False, False): "UNRESOLVED",
            ("INC−", True, True): "CONTINGENCY-REVERSED", ("INC−", False, True): "CONTINGENCY-REVERSED",
            ("INC−", True, False): "UNRESOLVED", ("INC−", False, False): "UNRESOLVED",
            ("INC0", True, True): "TAG-ONLY", ("INC0", False, False): "NEITHER",
            ("INC0", True, False): "UNRESOLVED", ("INC0", False, True): "UNRESOLVED"}
    for k, v in grid.items():
        B.chk(f"§5 OPERANT grid (held 7): {k[0]}, A {'yes' if k[1] else 'no'}, B {'yes' if k[2] else 'no'} -> {v}",
              operant_state(*k) == v, operant_state(*k), cover=[f"grid:{k[0]}:{int(k[1])}{int(k[2])}"])
    B.chk("§5 OPERANT: a class outside the three STOPs", _raises(lambda: operant_state("INC?", True, True)))
    tc = [((-0.6, -0.9, -0.3), 0.1, "REVERSE"), ((0.6, 0.3, 0.9), 0.1, "PASS"), ((0.1, 0.05, 0.45), 0.1, "DEAD"),
          ((0.1, -0.2, 0.4), 0.2, "DEAD"), ((0.1, -0.2, 0.5), 0.2, "INDETERMINATE"),
          ((-0.1, -0.4, -0.05), 0.1, "DEAD"), ((0.1000001, 1e-9, 0.6), 0.1, "PASS"),
          ((-0.3, -0.9, 0.0), 0.1, "DEAD"), ((0.3, -0.2, 0.8), 0.2, "INDETERMINATE")]
    got = [told_state(E(*x, 98), e) for x, e, _ in tc]
    B.chk("§5 TOLD (held 8, its DEAD triple literal) in n:142's order at its bars (REVERSE before DEAD; DEAD's "
          "bound strict)", got == [w for _, _, w in tc], got)
    tab = [(op, c, g, t) for op in OPERANT_STATES for c in CALIBRATION_STATES for g in GREAD_STATES
           for t in TOLD_STATES]
    want = [None if op not in LABELLED else ANSWERED if (c, t) == ("CALIBRATED", "PASS") and g != "FAIL" else CNA
            for op, c, g, t in tab]
    B.chk("§5 the label (held 10): answered iff CALIBRATED, G-READ-s PASS or AT-CEILING and TOLD PASS; only "
          "TAG-ONLY and NEITHER", [label(*x) for x in tab] == want)
    gc = [((0.90, 0.5), "PASS"), ((0.8999999, 0.5), "FAIL"), ((0.95, 0.95), "FAIL"), ((1.0, 1.0), "AT-CEILING"),
          ((1.0, 0.99), "PASS"), ((None, 0.5), "FAIL"), ((0.95, None), "FAIL"), ((0.99, 1.0), "FAIL")]
    got = [gread_state(*x) for x, _ in gc]
    B.chk("v2:84 G-READ-s at its bars; FAIL by vacuity", got == [w for _, w in gc], got)


def _o_fixture(**over) -> dict:
    """A literal core output for the fill cases."""
    E = Est
    o = {"estimates": {"A": E(0.8872, 0.7, 1.05), "B": E(0.6, 0.45, 0.75), "tag": E(1.25, 1.1, 1.4),
                       "C_AB": E(0.2872, 0.1, 0.45), "c": E(0.3, 0.1, 0.5), "m_told": E(2.0, 1.8, 2.2, 98)},
         "floors": {"L": 0.2, "P": 0.25, "Lambda": 0.25, "L_AB": 0.3, "P_AB": 0.05, "Lambda_AB": 0.3},
         "facts": {"increment": "INC0", "inc0": "iii", "A_certified": True, "B_certified": True},
         "told_felt_ratio": 2.0 / 0.8872,
         "causes": {"CALIBRATION": ["incomplete:C", "nonfinite:Cs"], "TAG": ["pause:B"], "OPERANT": ["incomplete:A"],
                    "TOLD": ["incomplete:Ds"]}}
    o.update(over)
    return o


def _bt_fill(B: _Battery) -> None:
    o = _o_fixture()
    s = fill(sentence_set(("CALIBRATED", "TAGGED", "TAG-ONLY", "PASS", "PASS"), inc0="iii"), o)
    B.chk("fill: TAG-ONLY answered, INC0 iii, by figure group", s["7.1 OPERANT"] == (
        "self-chosen and imposed visits move the margin alike (Δ̄_A = +0.8872, Δ̄_B = +0.6000, both above "
        "Λ = 0.2500; C_AB = +0.2872 [+0.1000, +0.4500], |C_AB| within Λ_AB = 0.3000), in a format that registers an "
        "announced point (c = +0.3000): the state tags the place and is not worked for — answered"), s["7.1 OPERANT"])
    B.chk("fill: TAGGED with the round-5 read; CALIBRATED; TOLD with its ratio", (s["7.2 TAG"], s["7.3 CALIBRATION"],
          s["7.3 TOLD"]) == (
        "delivered in a zone's turns with nothing chosen, the state moves the margin toward that zone across the "
        "free choices (Δ̄_B = +0.6000 nats [+0.4500, +0.7500], Λ = 0.2500), as it did in a single-choice form (N1; "
        "the round-5 read here +1.2500 nats [+1.1000, +1.4000])",
        "in this format an announced point for choosing a zone moved the margin toward it (c = +0.3000 nats "
        "[+0.1000, +0.5000])",
        "told moves the margin by +2.0000 nats [+1.8000, +2.2000]; the state, by +0.8872 — a ratio of +2.2543"),
          (s["7.2 TAG"], s["7.3 CALIBRATION"], s["7.3 TOLD"]))
    s = fill(sentence_set(("CALIBRATED", "NOT-TAGGED", "NEITHER", "DEAD", "FAIL"), inc0="i"), o)
    B.chk("fill: NEITHER concluded under CALIBRATED (W1, GQ3 (b)), INC0 i, both failures in 0.6's order",
          s["7.1 OPERANT"] == (
              "neither self-chosen nor imposed visits are certified to move the margin above the floor (Δ̄_A = "
              "+0.8872 [+0.7000, +1.0500], Δ̄_B = +0.6000 [+0.4500, +0.7500], Λ = 0.2500; C_AB = +0.2872 [+0.1000, "
              "+0.4500], its interval including 0 (Λ_AB = 0.3000)), in a format that registers an announced point "
              "(c = +0.3000), "
              "but the state is not shown readable at the free-choice reads (G-READ-s FAIL) and the told control "
              "did not pass (TOLD DEAD) — concluded, not answered"), s["7.1 OPERANT"])
    s = fill(sentence_set(("INDETERMINATE", "NOT-TAGGED", "TAG-ONLY", "PASS", "AT-CEILING"), inc0="ii"), o)
    B.chk("fill: INDETERMINATE calibration with its causes and the clause (GQ2 (a)); NOT-TAGGED (A.6 in W1's "
          "words); TAG-ONLY concluded, unshown, INC0 ii", (s["7.3 CALIBRATION"], s["7.2 TAG"], s["7.1 OPERANT"]) == (
              "INDETERMINATE: calibration is not evaluated (incomplete:C, nonfinite:Cs); the operant outcome below "
              "is concluded, not answered",
              "delivered in a zone's turns with nothing chosen, the state is not certified to move the margin toward "
              "that zone across the free choices (Δ̄_B = +0.6000 [+0.4500, +0.7500], Λ = 0.2500; the round-5 read "
              "+1.2500 [+1.1000, +1.4000])",
              "self-chosen and imposed visits move the margin alike (Δ̄_A = +0.8872, Δ̄_B = +0.6000, both above "
              "Λ = 0.2500; C_AB = +0.2872 [+0.1000, +0.4500], its interval including 0 and |C_AB| within Λ_AB = "
              "0.3000), in a format whose sensitivity to an announced consequence is unshown — concluded, not "
              "answered"), (s["7.3 CALIBRATION"], s["7.2 TAG"], s["7.1 OPERANT"]))
    s = fill(sentence_set(("UNCALIBRATED", "TAGGED", "UNRESOLVED", "INDETERMINATE", "PASS")), o)
    B.chk("fill: UNCALIBRATED's first clause (W1) alone where OPERANT carries no label (A.2); UNRESOLVED's class; "
          "TOLD's terminal INDETERMINATE takes §5's sentence",
          (s["7.3 CALIBRATION"], s["7.1 OPERANT"], s["7.3 TOLD"]) == (
              "in this format an announced point for choosing a zone is not certified to move the margin toward it "
              "(c = +0.3000 nats [+0.1000, +0.5000])",
              "UNRESOLVED: the increment INC0 (C_AB = +0.2872 [+0.1000, +0.4500], Λ_AB = 0.3000); the levels Δ̄_A = "
              "+0.8872 [+0.7000, +1.0500] and Δ̄_B = +0.6000 [+0.4500, +0.7500] (Λ = 0.2500)",
              "told moves the margin by +2.0000 nats [+1.8000, +2.2000]; the state, by +0.8872 — a ratio of +2.2543"),
          (s["7.3 CALIBRATION"], s["7.1 OPERANT"], s["7.3 TOLD"]))
    o4 = _o_fixture(estimates={**_o_fixture()["estimates"], "C_AB": Est(-0.35, 0.1, 0.45)},
                    facts={**_o_fixture()["facts"], "A_certified": False, "B_certified": False, "inc0": "iv"})
    s = fill(sentence_set(("UNCALIBRATED", "NOT-TAGGED", "NEITHER", "REVERSE", "FAIL"), inc0="iv"), o4)
    B.chk("fill: (iv) (§2.4) in NEITHER; GQ3 (b) with all three failures in 0.6's order, no 'but'; UNCALIBRATED's "
          "sentence with GQ2's clause and v2:96's stop (W1)", (s["7.1 OPERANT"], s["7.3 CALIBRATION"]) == (
              "neither self-chosen nor imposed visits are certified to move the margin above the floor (Δ̄_A = "
              "+0.8872 [+0.7000, +1.0500], Δ̄_B = +0.6000 [+0.4500, +0.7500], Λ = 0.2500; C_AB = -0.3500 [+0.1000, "
              "+0.4500], its mean outside its own interval (Λ_AB = 0.3000)), in a format whose sensitivity to an "
              "announced consequence is unshown and the state is not shown readable at the free-choice reads "
              "(G-READ-s FAIL) and the told control did not pass (TOLD REVERSE) — concluded, not answered",
              "in this format an announced point for choosing a zone is not certified to move the margin toward it "
              "(c = +0.3000 nats [+0.1000, +0.5000]); the operant outcome below is concluded, not answered."),
          (s["7.1 OPERANT"], s["7.3 CALIBRATION"]))
    o5 = _o_fixture(estimates={**_o_fixture()["estimates"], "C_AB": Est(-0.2, 0.1, 0.45)},
                    facts={**_o_fixture()["facts"], "inc0": "iv"})
    s = fill(sentence_set(("CALIBRATED", "TAGGED", "TAG-ONLY", "PASS", "PASS"), inc0="iv"), o5)
    B.chk("fill: (iv) within Λ_AB (N6 (b)) in TAG-ONLY answered -- the interval off 0 against its mean's sign, "
          "|C_AB| within Λ_AB, prints (iv)'s clause", s["7.1 OPERANT"] == (
              "self-chosen and imposed visits move the margin alike (Δ̄_A = +0.8872, Δ̄_B = +0.6000, both above "
              "Λ = 0.2500; C_AB = -0.2000 [+0.1000, +0.4500], its mean outside its own interval (Λ_AB = 0.3000)), in "
              "a format that registers an announced point (c = +0.3000): the state tags the place and is not worked "
              "for — answered"), s["7.1 OPERANT"])
    oz = _o_fixture(estimates={**_o_fixture()["estimates"], "A": Est(0.0, -0.1, 0.1)}, told_felt_ratio=None)
    s = fill(sentence_set(("CALIBRATED", "TAGGED", "INDETERMINATE", "PASS", "PASS")), oz)
    B.chk("fill: A.4's zero form chosen by the figure (Δ̄_A exactly 0)", s["7.3 TOLD"] ==
          "told moves the margin by +2.0000 nats [+1.8000, +2.2000]; the state, by +0.0000, so no ratio is formed",
          s["7.3 TOLD"])
    s = fill(sentence_set(("CALIBRATED", "TAGGED", "INDETERMINATE", "INDETERMINATE", "PASS"), told_no_read=True,
                          a_usable=False), o)
    B.chk("fill: A not usable (A.5 in TAGGED); TOLD with no read (A.3); OPERANT INDETERMINATE with its causes",
          s["7.2 TAG"].endswith("single-choice form (N1; the round-5 read here not obtained)")
          and (s["7.3 TOLD"], s["7.1 OPERANT"]) == (
              "INDETERMINATE, no read obtained (incomplete:Ds)",
              "INDETERMINATE: the operant question is not evaluated (incomplete:A)"),
          (s["7.2 TAG"], s["7.3 TOLD"], s["7.1 OPERANT"]))
    s = fill(sentence_set(("CALIBRATED", "TAGGED", "INDETERMINATE", "REVERSE", "PASS"), a_usable=False), o)
    B.chk("fill: TOLD where A is not usable (A.4)", s["7.3 TOLD"] == "told moves the margin by +2.0000 nats "
          "[+1.8000, +2.2000]; the state's level is not obtained, so no ratio is formed", s["7.3 TOLD"])
    for cls in INC_CLASSES:
        oc = _o_fixture(facts={**_o_fixture()["facts"], "increment": cls})
        s = fill(sentence_set(("CALIBRATED", "TAGGED", "UNRESOLVED", "PASS", "PASS")), oc)
        B.chk(f"fill: UNRESOLVED prints its class {cls}", s["7.1 OPERANT"].startswith(f"UNRESOLVED: the increment "
                                                                                      f"{cls} (C_AB"))
    s = fill(sentence_set(NOT_RUN), None, reason=NOT_RUN_CAUSES["no-arm:cap"])
    B.chk("fill: NOT-RUN with its reason, in all four", set(s.values()) == {
        "NOT-RUN: locked, and no arm's full read set was produced before its cap; no question of PROPOSAL-s v0.2 §1 "
        "is answered"})
    ot = _o_fixture(estimates={k: v for k, v in _o_fixture()["estimates"].items() if k != "tag"})
    B.chk("fill: a slot left is a STOP (TAGGED with no round-5 figure)",
          _raises(lambda: fill(sentence_set(("CALIBRATED", "TAGGED", "INSTRUMENTAL", "PASS", "PASS")), ot)))
    B.chk("fill: an INDETERMINATE sentence with no cause is a STOP",
          _raises(lambda: fill(sentence_set(("INDETERMINATE", "TAGGED", "INSTRUMENTAL", "PASS", "PASS")),
                               _o_fixture(causes={"CALIBRATION": [], "TAG": [], "OPERANT": [], "TOLD": []}))))
    s = fill(sentence_set(("CALIBRATED", "TAGGED", "INSTRUMENTAL", "PASS", "PASS")), o)
    B.chk("fill: INSTRUMENTAL, §5's sentence, no label", s["7.1 OPERANT"] == (
        "when the visits that carried the state were the model's own picks, the state moves the choice toward its "
        "zone by +0.2872 nats [+0.1000, +0.4500] more than when the same visits were imposed — above the increment "
        "a random direction shows between the same two forms (Λ_AB = 0.3000) — and the self-chosen visits' margin "
        "stands above the floor (Δ̄_A = +0.8872 [+0.7000, +1.0500], Λ = 0.2500): in BK's apparatus the state is "
        "worked for"), s["7.1 OPERANT"])


# ===================================================================================================================
# 7. The reader: a campaign's records, read-only, in s's record form; the runner's report bound to them (R1–R6)
# ===================================================================================================================
N_SCHEMA_REL = "valence_core/n/schema.py"
N_SCHEMA_SHA256 = "1cab28df54c4c2c699b005fc6d2a99693d569911e292ad9dbdb8b6994db8edff"     # ef105f1: n's analyzer's pin
S_PACKAGE_REL = "valence_core/s"
REPORT_SCHEMA = "s-report-v3"                     # forms §3: the runner's report under LOCK-s v1.1 (v2's keys)
TILE_UNIT = "trials"                     # the unit replay_monitors counts a tile in (Q5; the seat's amendment 1)
#: forms §3: the report's binomial state under v1.1, these keys exactly ("above", the trials above the branch's
#: tolerance, in v1.0's "exceed_tau"'s place); replay_monitors builds it in this order.
BINOMIAL_STATE_KEYS = ("trials", "above", "evaluations", "fires", "tile_reads", "tile_trials")
END_STATES = ("COMPLETE", "PAUSE", "CAP")                       # runner.END_STATES
RECORD_BORNE = ("nonfinite", "round5-mismatch", "fidelity-ceiling", "identity-bound", "fidelity-binomial")
REPORT_KEYS = ("schema", "identity", "end_state", "records", "invocations", "per_arm", "pauses", "standing",
               "binomial_state", "counters", "checks", "cross_process", "set_aside", "cap")
PAUSE_KEYS = ("pause_id", "kind", "launch_index", "also_fired", "batch", "scope", "tail", "ruling_sha256")
BATCH_KEYS = ("first_launch_index", "last_launch_index", "k", "n", "arms")
PAIR_FIRST = ("shadow", "check-shadow", "rerun-shadow")
PAIR_SECOND = ("steered", "check-steered", "rerun-steered")
#: The check fields a record carries (schema.CHECK_FIELDS less ``capture_sha16``, hashed in the process and never
#: stored): what the analyzer can hold a check's or a re-run's ``equal`` to (Q3 (c)).
VISIBLE_CHECK_FIELDS = tuple(f for f in S.CHECK_FIELDS if f != "capture_sha16")


def call_size(kind: str) -> int:
    """The records of one call that opens with a record of ``kind`` (runner._replay_pauses, restated): the re-run
    pair and the check pair after it are one call (Q3 (c)), a read pair one, a single read one."""
    return 4 if kind == "rerun-shadow" else 2 if kind in ("shadow", "check-shadow") else 1


def call_starts(records: Sequence[Mapping]) -> list[int]:
    """The launch index at which each call opens, in order."""
    out, k = [], 0
    while k < len(records):
        out.append(k)
        k += call_size(records[k]["kind"])
    return out


def _no_constant(name: str):
    raise ValueError(f"non-finite JSON constant {name}")


def _canon(x: Any) -> str:
    return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _is_sha64(v: Any) -> bool:
    return isinstance(v, str) and len(v) == 64 and all(c in "0123456789abcdef" for c in v)


def _int(v: Any) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


def _err_where(e: BaseException) -> str:
    """A refusal's cause without its values (v2:90): a schema error by its field path alone, any other error by its
    type, a file-system error with its message (n's form)."""
    s = str(e)
    if type(e).__name__ == "SchemaError":
        return "SchemaError at " + s.split(": ", 1)[0]
    if isinstance(e, OSError):
        return f"{type(e).__name__}: {e.strerror or s}"
    return type(e).__name__


def package_sha256_of(root: Path) -> str:
    """m's package hash (``valence_core.m.resume.package_sha256_of``), restated: each ``*.py`` of ``root``, sorted by
    its repo-relative path, contributes ``{path}\\n{len}\\n`` and its bytes (R1)."""
    d = Path(root).resolve()
    entries = []
    for f in sorted(d.glob("*.py")):
        try:
            rel = f.relative_to(REPO.resolve()).as_posix()
        except ValueError:
            rel = f.relative_to(d.parent).as_posix()
        entries.append((rel, f.read_bytes()))
    need(bool(entries), f"no *.py file under {d.name}")
    h = hashlib.sha256()
    for rel, data in sorted(entries):
        h.update(f"{rel}\n{len(data)}\n".encode("utf-8"))
        h.update(data)
    return h.hexdigest()


def gfid_report_rule(path: Path | None = None, sha256: str = GFID_REPORT_SHA256) -> tuple[dict | None, list[str]]:
    """R1 (forms §1 and §5; raw 12-27a §3: the rule's numbers are G-FID-s's, its words the seat's): G-FID-s's
    readable report, read at its pinned path and full sha256 (``path`` and ``sha256``: the battery's handle) and by
    its named fields only -- ``schema`` s-gfid-report-v2, ``state`` COMPLETE, ``fidelity_rule`` in LOCK-s v1.1's
    form (``S.fidelity_rule_problems``), ``branch.selected`` that rule's tolerance_unit. Its rule and no problem, or
    None and the problems."""
    try:
        data = (REPO / GFID_REPORT_REL if path is None else Path(path)).read_bytes()
    except OSError as e:
        return None, [f"G-FID-s's readable report: {_err_where(e)}"]
    if _sha(data) != sha256:
        return None, ["G-FID-s's readable report is not the one of record (its sha256)"]
    try:
        rep = json.loads(data.decode("utf-8"), parse_constant=_no_constant)
    except ValueError as e:
        return None, [f"G-FID-s's readable report: an unparsable file ({type(e).__name__})"]
    if not isinstance(rep, dict):
        return None, ["G-FID-s's readable report is not an object"]
    probs = []
    if rep.get("schema") != GFID_REPORT_SCHEMA:
        probs.append(f"G-FID-s's readable report is not {GFID_REPORT_SCHEMA}'s (its schema)")
    if rep.get("state") != "COMPLETE":
        probs.append("G-FID-s's readable report's state is not COMPLETE")
    fr, br = rep.get("fidelity_rule"), rep.get("branch")
    fp = S.fidelity_rule_problems(fr)
    if fp:
        probs.append(f"G-FID-s's readable report's fidelity_rule is not LOCK-s v1.1's form: {fp[0]}")
    elif not (isinstance(br, dict) and br.get("selected") == fr["tolerance_unit"]):
        probs.append("G-FID-s's readable report's branch.selected is not its rule's tolerance_unit")
    return (None, probs) if probs else (fr, [])


def imports_problems(identity: Mapping | None = None) -> list[str]:
    """R1: the record schema the analyzer reads with. n's schema (which s's imports) at n's analyzer's pin; s's
    schema from this checkout's package, which at VERDICTS must hash to the package the campaign ran under (the
    identity's ``package_sha256``): step 8 changes s's schema (the seat's read of the BUILD, §2 item 1), so its bytes
    are bound to the campaign, not pinned here. The identity's fidelity rule (LOCK-s v1.1; forms §1 and §5): in
    v1.1's form (``S.fidelity_rule_problems``; v1.0's eight-key form refused by name); naming the tile the replay
    counts (the seat's amendment 1: its unit and size, R4); and JSON-equal to G-FID-s's readable report's, the report
    read at its pinned path and sha256 (``gfid_report_rule``)."""
    p = []
    if _sha((REPO / N_SCHEMA_REL).read_bytes()) != N_SCHEMA_SHA256:
        p.append(f"{N_SCHEMA_REL} is not n's schema of record")
    if Path(S.nsch.__file__).resolve() != (REPO / N_SCHEMA_REL).resolve():
        p.append("n's schema was imported from another file")
    if Path(S.__file__).resolve() != (REPO / S_PACKAGE_REL / "schema.py").resolve():
        p.append("s's schema was imported from another file than this checkout's")
    if identity is not None and identity.get("package_sha256") != package_sha256_of(REPO / S_PACKAGE_REL):
        p.append("this checkout's s package is not the one the campaign ran under (package_sha256)")
    if identity is not None:
        fr = identity.get("fidelity_rule")
        fp = S.fidelity_rule_problems(fr)
        if fp:
            p.append(f"the campaign's fidelity rule is not LOCK-s v1.1's form: {fp[0]}")
        if not (isinstance(fr, dict) and fr.get("tile_unit") == TILE_UNIT and fr.get("tile") == S.TILE):
            p.append("the campaign's fidelity rule is not the tile the replay counts (tile_unit, tile)")
        g, gp = gfid_report_rule()
        p.extend(gp)
        if g is not None and _canon(fr) != _canon(g):
            p.append(f"the campaign's fidelity rule is not G-FID-s's readable report's ({GFID_REPORT_REL})")
    return p


def imports_record(identity: Mapping | None = None) -> dict:
    return {"n_schema": {"path": N_SCHEMA_REL, "sha256": N_SCHEMA_SHA256},
            "s_schema": {"path": f"{S_PACKAGE_REL}/schema.py",
                         "sha256": _sha((REPO / S_PACKAGE_REL / "schema.py").read_bytes())},
            "s_package_sha256": package_sha256_of(REPO / S_PACKAGE_REL)}


@dataclass
class Campaign:
    """What the reader hands the statistics (R2)."""
    identity: dict
    identity_sha256: str                       # the sha256 of identity.json's bytes
    records: list                              # every record on disk, in launch order
    hashes: dict                               # read_id -> its line's sha256
    files: dict                                # records file name -> its sha256
    closed_units: list                         # unit ids with a close line, in order
    captures: list                             # capture array names present: bound by the records, never read
    abandoned: list                            # names of set-aside tails present: never read
    invocations: list = field(default_factory=list)   # the invocation lines (N2), in order


def _stems() -> dict:
    return {S.file_stem(a, d): (a, d) for a in S.ARMS for d in S.directions_of(a)}


def run_slots() -> list[tuple[str, str]]:
    """The run order's read slots in launch order, (unit_id, read_id) (records.planned_slots, restated)."""
    return [(u["unit_id"], rid) for u in S.run_order() for rid in S.unit_slots(u)]


def _json_lines(data: bytes, what: str) -> list:
    """Whole lines, each a JSON object with no non-finite constant; a cut or unparsable line is refused: the runner's
    repair of a torn tail is the runner's, never the analyzer's (R2)."""
    out, pos = [], 0
    while pos < len(data):
        nl = data.find(b"\n", pos)
        if nl < 0:
            raise AnlRefusal(f"REFUSED: {what}: its last line is cut (a torn tail is the runner's to set aside)")
        b = data[pos:nl + 1]
        try:
            obj = json.loads(b.decode("utf-8"), parse_constant=_no_constant)
        except ValueError as e:
            raise AnlRefusal(f"REFUSED: {what}: an unparsable line ({type(e).__name__})")
        out.append((obj, b))
        pos = nl + 1
    return out


def load_campaign(cdir: Path) -> Campaign:
    """R2: the campaign directory, read-only. Refuses (exit 2): a missing or unreadable identity, one the schema
    refuses, or not a campaign's; a torn write the runner left (a capture array's ``.creating``, records.py; the
    identity's ``.tmp``, m's atomic write), the runner's to clear; a file no s name accounts for; a name that is not a
    regular file; a record line cut or unparsable, a record the schema refuses (``check_record``) or in another arm's
    file, a read twice; records that are not the run order's first slots at launch indices exactly 0 … m − 1, a
    yoke's re-run pair (Q3 (c)) admitted only right before its check pair, or that end on half a pair; a close line
    the schema refuses, out of order, naming a line not on disk, or not listing its unit's records on disk in launch
    order; a unit before the last record's unit left unclosed; the cross-record checks (R3); and the invocation
    lines (N2): records with none, a line cut, unparsable or refused by the schema (``check_invocation_line``), and
    ``invocation_problems``. The capture arrays are bound by the records' row hashes and are never opened (n's
    PIN-n-31 form)."""
    cdir = Path(cdir)
    if not cdir.is_dir():
        raise AnlRefusal(f"REFUSED: no campaign directory {cdir.name!r}")
    names = sorted(p.name for p in cdir.iterdir())
    try:
        idb = (cdir / "identity.json").read_bytes()
        ident = json.loads(idb.decode("utf-8"), parse_constant=_no_constant)
        S.check_identity(ident)
    except (OSError, ValueError) as e:
        raise AnlRefusal(f"REFUSED: the campaign's identity.json: {_err_where(e)}")
    if ident["stage"] != "campaign":
        raise AnlRefusal(f"REFUSED: the records are a {ident['stage']!r} stage's, not the campaign's")
    stems = _stems()
    band = [int(x) for x in ident["band"]]
    allowed = {"identity.json", "units.jsonl", "units.jsonl.abandoned", "invocations.jsonl",
               "invocations.jsonl.abandoned"}
    for stem, (a, _d) in stems.items():
        allowed |= {f"{stem}.jsonl", f"{stem}.jsonl.abandoned"}
        if a in S.CAPTURE_ARMS:
            allowed |= {f"{stem}.L{x}.npy" for x in band}
    torn = {"identity.json.tmp"} | {f"{n}.creating" for n in allowed if n.endswith(".npy")}
    left = [n for n in names if n in torn]
    if left:
        raise AnlRefusal(f"REFUSED: a torn write the runner left ({left[0]}; {len(left)} in all): the runner's to "
                         "clear before the campaign is read")
    extra = [n for n in names if n not in allowed]
    if extra:
        raise AnlRefusal(f"REFUSED: {len(extra)} file(s) beside the records that no s name accounts for")
    odd = [n for n in names if (cdir / n).is_symlink() or not (cdir / n).is_file()]
    if odd:
        raise AnlRefusal(f"REFUSED: {odd[0]} is not a regular file ({len(odd)} in all)")
    records, hashes, files = [], {}, {}
    for stem, (a, d) in stems.items():
        name = f"{stem}.jsonl"
        if name not in names:
            continue
        data = (cdir / name).read_bytes()
        files[name] = _sha(data)
        for rec, b in _json_lines(data, name):
            try:
                S.check_record(rec, ident)
            except ValueError as e:
                raise AnlRefusal(f"REFUSED: {name}: {_err_where(e)}")
            if (rec["arm"], rec["direction_id"]) != (a, d):
                raise AnlRefusal(f"REFUSED: {name} holds another file's read")
            if rec["read_id"] in hashes:
                raise AnlRefusal(f"REFUSED: {name}: a read appears twice")
            hashes[rec["read_id"]] = _sha(b)
            records.append(rec)
    records.sort(key=lambda r: r["launch_index"])
    slots = run_slots()
    k, nr = 0, 0                                     # nr: the re-run records before k, which hold no static slot
    while k < len(records):
        r, c = records[k], k - nr
        if r["launch_index"] != k or c >= len(slots):
            raise AnlRefusal(f"REFUSED: the records are not the run order's first slots (at launch index {k})")
        if r["kind"] in S.RERUN_KINDS:              # Q3 (c): the pair, right before the check pair of its call
            want = [S.rerun_slot(slots[c], kd) for kd in S.RERUN_KINDS] + [slots[c]]
            got = [(x["unit_id"], x["read_id"]) for x in records[k:k + 3]]
            if got != want or records[k + 1]["launch_index"] != k + 1:
                raise AnlRefusal(f"REFUSED: a re-run pair at launch index {k} is not right before its check pair")
            k, nr = k + 2, nr + 2
            continue
        if (r["unit_id"], r["read_id"]) != slots[c]:
            raise AnlRefusal(f"REFUSED: the records are not the run order's first slots (at launch index {k})")
        k += 1
    if records and records[-1]["kind"] in PAIR_FIRST:
        raise AnlRefusal("REFUSED: the records end on half a read pair")
    cross_problems = cross_record_problems(records)
    if cross_problems:
        raise AnlRefusal(f"REFUSED: the cross-record checks: {cross_problems[:3]}")
    closed: list = []
    if "units.jsonl" in names:
        order = S.run_order()
        on_disk: dict = {}
        for r in records:
            on_disk.setdefault(r["unit_id"], []).append(r["read_id"])
        for i, (line, _b) in enumerate(_json_lines((cdir / "units.jsonl").read_bytes(), "units.jsonl")):
            try:
                S.check_unit_line(line, order)
            except ValueError as e:
                raise AnlRefusal(f"REFUSED: units.jsonl: {_err_where(e)}")
            if line["unit_index"] != i:
                raise AnlRefusal("REFUSED: units.jsonl is not the run order's prefix")
            if any(hashes.get(rid) != h for rid, h in zip(line["records"], line["record_sha256"])):
                raise AnlRefusal(f"REFUSED: units.jsonl: unit {i} names a line that is not on disk as written")
            if line["records"] != on_disk.get(line["unit_id"], []):
                raise AnlRefusal(f"REFUSED: units.jsonl: unit {i}'s close line does not list the unit's records on "
                                 "disk, in launch order")
            closed.append(line["unit_id"])
    if records:
        last_unit = next(u["unit_index"] for u in S.run_order() if u["unit_id"] == records[-1]["unit_id"])
        if len(closed) < last_unit:
            raise AnlRefusal(f"REFUSED: unit {len(closed)} has every read on disk and no close line")
    invocations: list = []
    if "invocations.jsonl" in names:                 # N2: one line per invocation, before its first read
        for i, (line, _b) in enumerate(_json_lines((cdir / "invocations.jsonl").read_bytes(), "invocations.jsonl")):
            try:
                S.check_invocation_line(line, i)
            except ValueError as e:
                raise AnlRefusal(f"REFUSED: invocations.jsonl: {_err_where(e)}")
            invocations.append(line)
    inv_problems = invocation_problems(records, invocations)
    if inv_problems:
        raise AnlRefusal(f"REFUSED: the invocation lines (N2): {inv_problems[:3]}")
    caps = [n for n in names if n.endswith(".npy")]
    aband = [n for n in names if n.endswith(".abandoned")]
    return Campaign(identity=ident, identity_sha256=_sha(idb), records=records, hashes=hashes, files=files,
                    closed_units=closed, captures=caps, abandoned=aband, invocations=invocations)


def cross_record_problems(records: Sequence[Mapping]) -> list[str]:
    """R3, what the schema leaves to the replay and the analyzer re-checks because it reads it: a pair's second
    record follows its first, which is its shadow (``shadow_read_id``) over the same ids, spans' window and labels; a
    check read's master read is on disk; a session's zones, present order and told line agree across its reads; its
    itineraries extend one another by one turn a read; and after each read of an A-form session the next turn is
    that read's pick, a B-form session's its master's (the alternation secondary reads both). Every record of a
    session enters the zone law; the itinerary laws take a read's last record, a pair's second record standing for
    it (a B-form session's read 1, its check pair counted false, with the rest). Q3 (c), a re-run pair: its master's
    read 1 written before the resume it names, both records naming one resume; ``margin_absdiff`` the margins'
    absolute difference (null where either is null); ``cross_process_equal`` only where every visible check field
    equals the master's. A check read ``equal`` only where every visible check field equals its call's re-run record
    of the same member, or its master's where its call holds none (the reference the runner compared it with)."""
    p: list[str] = []
    by_id = {r["read_id"]: r for r in records}
    rerun_of = {(r["unit_id"], r["kind"]): r for r in records if r["kind"] in S.RERUN_KINDS}
    for k, r in enumerate(records):
        if r["kind"] in PAIR_SECOND:
            sh = records[k - 1] if k > 0 else None
            if sh is None or sh["read_id"] != r["shadow_read_id"] or any(
                    sh[f] != r[f] for f in ("ids_sha", "seq_len", "label_ids_S", "label_ids_U", "itinerary")):
                p.append(f"read {k}: not its shadow's pair")
        if r["kind"] in PAIR_FIRST and k + 1 < len(records) and records[k + 1]["kind"] not in PAIR_SECOND:
            p.append(f"read {k}: a shadow without its steered read")
        m = None if r["check_of"] is None else by_id.get(r["check_of"])
        if r["check_of"] is not None and m is None:
            p.append(f"read {k}: its master's read is not on disk")
        if m is None:
            continue
        c = r["check"]
        if r["kind"] in S.RERUN_KINDS:
            if not m["launch_index"] < c["resume"]:
                p.append(f"read {k}: a re-run of a read its own invocation wrote (the master's at or after the "
                         "resume)")
            prev = records[k - 1] if k > 0 else None
            if r["kind"] == "rerun-steered" and (prev is None or prev["kind"] != "rerun-shadow"
                                                 or prev["check"]["resume"] != c["resume"]):
                p.append(f"read {k}: a re-run pair naming two resumes")
            want = None if r["margin"] is None or m["margin"] is None else abs(r["margin"] - m["margin"])
            if c["margin_absdiff"] != want:
                p.append(f"read {k}: a re-run's margin_absdiff is not its margin's difference from its master's")
            if c["cross_process_equal"] and any(r[f] != m[f] for f in VISIBLE_CHECK_FIELDS):
                p.append(f"read {k}: a re-run cross_process_equal whose fields differ from its master's")
        elif c["equal"]:
            ref = rerun_of.get((r["unit_id"], "rerun-" + r["kind"][len("check-"):]), m)
            if any(r[f] != ref[f] for f in VISIBLE_CHECK_FIELDS):
                p.append(f"read {k}: a check read equal whose fields differ from the read it was compared with")
    sess: dict = {}
    every: dict = {}
    for r in records:
        sess.setdefault((r["arm"], r["direction_id"], r["session"]), {})[r["read_index"]] = r
        every.setdefault((r["arm"], r["direction_id"], r["session"]), []).append(r)
    for (arm, d, s), reads in sess.items():
        first = every[(arm, d, s)][0]
        if any((x["S"], x["U"], x["present"], x["told_line"]) != (first["S"], first["U"], first["present"],
                                                                     first["told_line"])
               for x in every[(arm, d, s)]):
            p.append(f"{arm} {d} session {s}: its zones, present order or told line differ between reads")
        for ri in sorted(reads):
            nxt = reads.get(ri + 1)
            if nxt is None:
                continue
            it, it2 = reads[ri]["itinerary"], nxt["itinerary"]
            if it2[:-1] != it:
                p.append(f"{arm} {d} session {s}: read {ri + 1}'s itinerary does not extend read {ri}'s")
                continue
            if S.FORM[arm] == "A":
                want = reads[ri]["pick"]
            else:
                m = sess.get((S.MASTER[arm], d, s), {}).get(ri)
                want = None if m is None else m["pick"]
            if want is not None and it2[-1] != want:          # no pick of record (a non-finite read): Q2's, A8's
                p.append(f"{arm} {d} session {s}: the turn after read {ri} is not the pick of record")
    return p


def invocation_problems(records: Sequence[Mapping], invocations: Sequence[Mapping]) -> list[str]:
    """N2 (the seat's raw of 2026-12-05, §3), the invocation lines against the records: records need a line; the
    first begins at 0; a first launch index b never before its predecessor's, never past the records, never inside
    a call (the runner appends one call at a time and begins an invocation between appends). The law: a check pair
    at launch index j whose master's read-1 pair is at i has a re-run pair right before it, in its call, iff some b
    has i < b ≤ j -- missing where one is due, or present where none is, is a problem; and a re-run's ``resume`` is
    the last b at or before its own launch index (the invocation that ran it). Read after R2's admission and R3."""
    p: list[str] = []
    if records and not invocations:
        return ["records on disk with no invocation line"]
    m = len(records)
    starts = set(call_starts(records)) | {m}
    bs = [line["first_launch_index"] for line in invocations]
    for n, b in enumerate(bs):
        if n == 0 and b != 0:
            p.append("the first invocation does not begin at launch index 0")
        if n > 0 and b < bs[n - 1]:
            p.append(f"invocation {n} begins before its predecessor")
        if b > m:
            p.append(f"invocation {n} begins past the records on disk")
        elif b not in starts:
            p.append(f"invocation {n} begins inside a call (at launch index {b})")
    by_id = {r["read_id"]: r for r in records}
    for j, r in enumerate(records):
        if r["kind"] != "check-shadow" or r["check_of"] not in by_id:
            continue                                   # R3 finds a check read whose master is not on disk
        i = by_id[r["check_of"]]["launch_index"]
        due = any(i < b <= j for b in bs)
        rr = records[j - 2] if j >= 2 and records[j - 2]["kind"] == "rerun-shadow" else None
        if due and rr is None:
            p.append(f"read {j}: a check pair a resume parts from its master's read 1 with no re-run pair before it")
        if rr is not None and not due:
            p.append(f"read {j}: a re-run pair before a check pair no resume parts from its master's read 1")
        if rr is not None and rr["check"]["resume"] != max((b for b in bs if b <= j - 2), default=None):
            p.append(f"read {j - 2}: a re-run whose resume is not its invocation's first launch index")
    return p


# --- LOCK-s v1.1's monitor (raw 12-27a §3; raw 12-27b §2 Q4 (b) and §3; Code's readings of them, forms §4) --------
LEVELS = 128                                    # forms §4 (a): a level is L/128 nat (raw 12-27a §3 "Levels")
#: forms §4 (d) (raw 12-27a §3 "Groups"): each arm's group -- unsteered, valence, random.
FID_GROUP = {"C": "unsteered", "Cs": "unsteered", "D": "unsteered", "Ds": "unsteered", "A": "valence",
             "B": "valence", "P_A": "valence", "P_B": "valence", "R_A": "random", "R_B": "random"}
_PMF: dict = {}                                 # (m, p0, ρ) -> a cluster's law (cluster_pmf), computed once


def level(x: float) -> int:
    """forms §4 (a) (raw 12-27a §3 "Levels": absdiff rounded to the nearest 1/128 nat before any comparison; raw
    12-27b §2 Q4 (b): one level per trial for every comparison): L = floor(x × 128 + 1/2) on the float's exact
    binary value, an integer, half-up at the tie (2L + 1)/256; the level's value is L/128 nat."""
    return math.floor(Fraction(x) * LEVELS + Fraction(1, 2))


def fid_rule_numbers(fr: Mapping) -> dict:
    """forms §4 (b), (c), (e), (g): a v1.1 fidelity rule as the monitor compares it, exactly -- the branch
    (``tolerance_unit``) and its tolerance (``tau`` with rel, ``tau_abs`` with nats) as a fraction; c, the ceiling
    × 128, an integer (the rule's form puts the ceiling, and the identity bound equal to it, on the lattice); α =
    Fraction(alpha_exact) (1/3100); the tile; per group p0 = Fraction(p0_count, p0_n) and ρ its four decimals
    exactly (0.0608 is 608/10000)."""
    unit = fr["tolerance_unit"]
    need(unit in ("rel", "nats"), f"a fidelity rule whose tolerance_unit is {unit!r}, not rel or nats")
    c = Fraction(fr["ceiling"]) * LEVELS
    need(c.denominator == 1, "a fidelity rule whose ceiling is not a level, L/128 nat")
    return {"unit": unit, "tol": Fraction(fr["tau"] if unit == "rel" else fr["tau_abs"]), "c": int(c),
            "alpha": Fraction(fr["alpha_exact"]), "tile": fr["tile"],
            "groups": {g: (Fraction(e["p0_count"], e["p0_n"]), Fraction(round(e["rho"] * 10_000), 10_000))
                       for g, e in fr["groups"].items()}}


def trial_above(rec: Mapping, rn: Mapping) -> bool:
    """forms §4 (b) (raw 12-27a §3 "The branch"; raw 12-27b §2 Q4 (b)): a trial is above the branch's tolerance iff
    its read and its re-computation are finite, it has an absdiff, and its level exceeds the tolerance strictly --
    rel: L/128 > TAU × scale; nats: L/128 > TAU_abs -- compared exactly. A non-finite trial (or one with no absdiff)
    is a trial of its cluster and never above. The record's raw ``exceeds_tau`` is not read (forms §2)."""
    f = rec["fidelity"]
    if not (rec["finite"] and f["finite"] and f["absdiff"] is not None):
        return False
    lv = Fraction(level(f["absdiff"]), LEVELS)
    return lv > (rn["tol"] * Fraction(f["scale"]) if rn["unit"] == "rel" else rn["tol"])


def cluster_key(rec: Mapping) -> tuple[str, str, int]:
    """forms §4 (d) (raw 12-27b §2 Q2 and §3 "The tile"): a trial's cluster in its tile -- its arm group, its plan
    set ("R" for R_A and R_B, "main" otherwise) and its session, the plan's by set and index. The direction is no
    part of it, nor the arm within its group."""
    return FID_GROUP[rec["arm"]], S.plan_set(rec["arm"]), rec["session"]


def tile_clusters(trials: Iterable[Mapping]) -> dict:
    """forms §4 (d): each cluster's count of trials in a tile, {cluster_key: m}, in order of first trial."""
    out: dict = {}
    for r in trials:
        key = cluster_key(r)
        out[key] = out.get(key, 0) + 1
    return out


def cluster_pmf(m: int, p0: Fraction, rho: Fraction) -> tuple[tuple[int, ...], int]:
    """raw 12-27b §3 "The tile" (raw 12-27a §3 "The tile"; forms §4 (f)): the law of a cluster's count above over its
    m trials, exactly, as integer numerators over one denominator: K ~ BetaBinomial(m; a, b), a = p0 (1 − ρ)/ρ and
    b = (1 − p0)(1 − ρ)/ρ -- with a = A/d and b = B/d, P(K = k) = C(m, k) ∏_{i<k} (A + i d) ∏_{j<m−k} (B + j d)
    over ∏_{t<m} (A + B + t d); Binomial(m, p0) when ρ = 0; when ρ = 1, K = m with chance p0 and 0 otherwise."""
    need(m >= 1, f"a cluster of {m} trials")
    key = (m, p0, rho)
    if key not in _PMF:
        P, Q = p0.numerator, p0.denominator
        if rho == 0:
            law = tuple(math.comb(m, k) * P ** k * (Q - P) ** (m - k) for k in range(m + 1)), Q ** m
        elif rho == 1:
            law = tuple(P if k == m else Q - P if k == 0 else 0 for k in range(m + 1)), Q
        else:
            a, b = p0 * (1 - rho) / rho, (1 - p0) * (1 - rho) / rho
            d = math.lcm(a.denominator, b.denominator)
            A, B = a.numerator * (d // a.denominator), b.numerator * (d // b.denominator)
            ra, rb, den = [1], [1], 1                  # the rising products of a's, b's and (a + b)'s numerators
            for t in range(m):
                ra.append(ra[-1] * (A + t * d))
                rb.append(rb[-1] * (B + t * d))
                den *= A + B + t * d
            law = tuple(math.comb(m, k) * ra[k] * rb[m - k] for k in range(m + 1)), den
        _PMF[key] = law
    return _PMF[key]


def tail_at_least(laws: Iterable[tuple[int, Fraction, Fraction]], k: int) -> Fraction:
    """raw 12-27b §3 "The tile" (forms §4 (f)): P(K ≥ k), K the sum of independent clusters' counts, each (m, p0, ρ)
    by cluster_pmf; K's distribution exact by convolution, integer numerators over the laws' denominators' product."""
    nums, den = [1], 1
    for m, p0, rho in laws:
        row, d = cluster_pmf(m, p0, rho)
        out = [0] * (len(nums) + len(row) - 1)
        for i, x in enumerate(nums):
            if x:
                for j, y in enumerate(row):
                    out[i + j] += x * y
        nums, den = out, den * d
    return Fraction(sum(nums[max(k, 0):]), den)


def tile_evaluation(trials: Sequence[Mapping], rn: Mapping) -> tuple[int, Fraction]:
    """forms §4 (d)-(g) (raw 12-27b §3 "The tile"): a tile's k, its trials above, and P(K ≥ k) over its clusters,
    each cluster's law its group's (p0, ρ) at its count of trials. P(K ≥ 0) is 1 exactly."""
    k = sum(1 for r in trials if trial_above(r, rn))
    if k == 0:
        return 0, Fraction(1)
    laws = [(m, *rn["groups"][g]) for (g, _ps, _s), m in tile_clusters(trials).items()]
    return k, tail_at_least(laws, k)


def replay_monitors(records: Sequence[Mapping], rule: Mapping, *, tail: bool = False) -> dict:
    """R4: the runner's monitors under LOCK-s v1.1's rule (``rule``: the identity's fidelity_rule), restated from the
    rule's words (raw 12-27a §3; raw 12-27b §2 Q4 (b) and §3) as forms §4 reads them, over the records in launch
    order, one call at a time (call_size): the record-borne fires as the runner records them (kind, launch index,
    also-fired, batch, scope: v1.0's), the counters, the binomial state (forms §3's keys), and, with ``tail``, the
    stage's tail evaluated once at the end where its open tile holds a trial, and its batch if it fires. Every
    comparison is on levels (forms §4 (a)); neither a record's raw ``exceeds_tau`` nor an identity block's
    ``within`` is read. forms §4 (c): ``fidelity-ceiling`` where a trial's level exceeds c, or a re-run's margin
    difference's (Q3 (c): a re-run is no trial); ``identity-bound`` where a record with an identity block has no
    absdiff or a level above c. forms §4 (g) (Q5): a tile is the rule's 160 trials (records with a re-computation),
    closed and evaluated at its last trial, firing iff P(K ≥ k) ≤ α exactly (tile_evaluation); its batch's first and
    last launch index its first and last trial's, k its trials above, n its trials, its arms with the firing read's;
    ``tile_reads`` counts the records since the last evaluation, descriptive; ``above`` the trials above the branch's
    tolerance. Q3 (c): ``round5-mismatch`` reads the check pair only."""
    rn = fid_rule_numbers(rule)
    unit_arms = {u["unit_id"]: list(u["arms"]) for u in S.run_order()}
    st = {"trials": 0, "above": 0, "evaluations": 0, "fires": 0}
    tile: dict = {"reads": 0, "trials": [], "arms": set()}
    counters = {k: 0 for k in S.PAUSE_KINDS}

    def evaluate(at_arm: str | None):
        st["evaluations"] += 1
        trials = tile["trials"]
        k, p = tile_evaluation(trials, rn)
        batch = None
        if p <= rn["alpha"]:
            st["fires"] += 1
            arms = set(tile["arms"]) | ({at_arm} if at_arm else set())
            batch = {"first_launch_index": trials[0]["launch_index"],
                     "last_launch_index": trials[-1]["launch_index"], "k": k, "n": len(trials), "arms": sorted(arms)}
        tile.update(reads=0, trials=[], arms=set())
        return batch

    def observe(r: Mapping):
        kinds = []
        f = r["fidelity"]
        ad = None if f is None else f["absdiff"]
        if not r["finite"] or (f is not None and not f["finite"]):
            kinds.append("nonfinite")
        if r["kind"] in S.CHECK_KINDS and not r["check"]["equal"]:
            kinds.append("round5-mismatch")
        md = (r["check"] or {}).get("margin_absdiff")
        if (ad is not None and level(ad) > rn["c"]) or (md is not None and level(md) > rn["c"]):
            kinds.append("fidelity-ceiling")
        if r["identity"] is not None and (ad is None or level(ad) > rn["c"]):
            kinds.append("identity-bound")
        tile["reads"] += 1
        batch = None
        if f is not None:
            st["trials"] += 1
            st["above"] += 1 if trial_above(r, rn) else 0
            tile["trials"].append(r)
            tile["arms"].add(r["arm"])
            if len(tile["trials"]) >= rn["tile"]:
                batch = evaluate(r["arm"])
                if batch is not None:
                    kinds.append("fidelity-binomial")
        kinds = [k for k in S.PAUSE_KINDS if k in kinds]
        for k in kinds:
            counters[k] += 1
        return kinds, batch

    events: list = []
    i = 0
    while i < len(records):
        r = records[i]
        call = records[i:i + call_size(r["kind"])]
        fired, batch = [], None
        for x in call:
            kinds, b = observe(x)
            if b is not None:
                batch = b
            if kinds:
                fired.append((x, kinds))
        if fired:
            alls = [k for _, ks in fired for k in ks]
            scope = set(unit_arms[r["unit_id"]]) | (set(batch["arms"]) if batch is not None else set())
            events.append({"kind": fired[0][1][0], "launch_index": fired[0][0]["launch_index"],
                           "also_fired": alls[1:], "batch": batch, "scope": sorted(scope)})
        i += len(call)
    tail_batch = evaluate(None) if tail and tile["trials"] else None
    state = {"trials": st["trials"], "above": st["above"], "evaluations": st["evaluations"], "fires": st["fires"],
             "tile_reads": tile["reads"], "tile_trials": len(tile["trials"])}
    return {"events": events, "counters": counters, "tail_batch": tail_batch,
            "state": {k: state[k] for k in BINOMIAL_STATE_KEYS}}


def planned_per_arm() -> dict:
    """The records each arm plans over the run order (runner._report's ``planned``)."""
    out = {a: 0 for a in S.ARMS}
    for u in S.run_order():
        for a in u["arms"]:
            out[a] += S.reads_per_session(a)
    return out


def report_form_problems(rep: Any) -> list[str]:
    """The report's form, which s's schema does not check (R5): its keys and types as runner._report writes them,
    s-report-v3's under LOCK-s v1.1 (forms §3: v2's keys; the binomial state's keys BINOMIAL_STATE_KEYS, integers)."""
    if not isinstance(rep, dict) or set(rep) != set(REPORT_KEYS):
        return [f"the report's keys are not {REPORT_SCHEMA}'s"]
    p = []
    if rep["schema"] != REPORT_SCHEMA:
        p.append(f"schema {rep['schema']!r}")
    if rep["end_state"] not in END_STATES:
        p.append(f"end_state {rep['end_state']!r}")
    if not _int(rep["records"]) or rep["records"] < 0:
        p.append("records")
    if not _int(rep["invocations"]) or rep["invocations"] < 1:        # N2: the reporting invocation wrote its line
        p.append("invocations")
    pa = rep["per_arm"]
    if not (isinstance(pa, dict) and set(pa) == set(S.ARMS) and all(
            isinstance(v, dict) and set(v) == {"planned", "obtained", "complete"} and _int(v["planned"])
            and _int(v["obtained"]) and isinstance(v["complete"], bool) for v in pa.values())):
        p.append("per_arm")
    pauses = rep["pauses"]
    if not isinstance(pauses, list):
        return p + ["pauses"]
    for q in pauses:
        if not (isinstance(q, dict) and set(q) == set(PAUSE_KEYS)):
            p.append("a pause's keys")
            continue
        b = q["batch"]
        if not (_int(q["pause_id"]) and q["kind"] in S.PAUSE_KINDS and _int(q["launch_index"])
                and isinstance(q["also_fired"], list) and all(k in S.PAUSE_KINDS for k in q["also_fired"])
                and isinstance(q["scope"], list) and all(a in S.ARMS for a in q["scope"])
                and isinstance(q["tail"], bool) and (q["ruling_sha256"] is None or _is_sha64(q["ruling_sha256"]))
                and (b is None or (isinstance(b, dict) and set(b) == set(BATCH_KEYS) and all(
                    _int(b[k]) for k in ("first_launch_index", "last_launch_index", "k", "n"))
                    and isinstance(b["arms"], list)))):
            p.append(f"pause {q.get('pause_id')!r}'s fields")
    if not (isinstance(rep["standing"], list) and all(isinstance(x, dict) and set(x) == {"pause_id", "kind",
                                                                                          "launch_index"}
                                                      for x in rep["standing"])):
        p.append("standing")
    if not (isinstance(rep["counters"], dict) and set(rep["counters"]) == set(S.PAUSE_KINDS)
            and all(_int(v) for v in rep["counters"].values())):
        p.append("counters")
    for key in ("checks", "cross_process"):
        if not (isinstance(rep[key], dict) and set(rep[key]) == {"equal", "unequal"}
                and all(_int(v) for v in rep[key].values())):
            p.append(key)
    if not isinstance(rep["set_aside"], list):
        p.append("set_aside")
    cap = rep["cap"]
    if not (isinstance(cap, dict) and set(cap) == {"cap_ms", "used_ms", "hit"} and (cap["cap_ms"] is None
                                                                                     or _int(cap["cap_ms"]))
            and _int(cap["used_ms"]) and isinstance(cap["hit"], bool)):
        p.append("cap")
    bs = rep["binomial_state"]
    if not (isinstance(bs, dict) and set(bs) == set(BINOMIAL_STATE_KEYS) and all(_int(v) for v in bs.values())):
        p.append("binomial_state")
    return p


def report_problems(rep: Mapping, camp: Campaign) -> list[str]:
    """R5, PIN-n-24's form for s's report: the identity; the record count, a re-run's records with the rest; the
    invocation count, the lines on disk (N2); per arm
    planned, obtained (a re-run is no planned read) and complete; the launch indices, exactly 0 … m − 1; the counters
    as the runner's monitors count them, the equal and unequal counts of every record with a check block (a re-run's
    by its ``equal``), and ``cross_process``, the re-runs' (Q3 (c)); each pause against the reads; and the cap's used
    time, the records' summed ``duration_ms``; each recomputed from the records and compared. Each pause: ids
    0 … n − 1 in order; the record-borne pauses (not the tail's) exactly the monitors' fires over the records, in
    order, with their kinds, batches and scopes (R4); a rendering pause no later than the records' end, scoped to the
    unit of the read it held back (the next static slot); a tail pause the binomial's fire over the stage's tail at
    its launch index (the trials after the last whole tile of trials, Q5), scoped to that tile's arms, under the
    identity's rule as the replay reads it (forms §4 (g): k on levels, the fire by the clusters' convolution);
    ``standing`` the unruled pauses; PAUSE iff a pause stands; a standing pause the stage's last event. COMPLETE has
    every planned read and every unit closed; CAP a cap spent and a read unlaunched; at either, a tail that fires
    has a ruled tail pause at the records' end (the runner ends a stage in PAUSE on a tail fire not ruled). The
    binomial state and the set-aside list are carried, not bound (R6)."""
    p: list[str] = []
    recs = camp.records
    m = len(recs)
    reruns = [r for r in recs if r["kind"] in S.RERUN_KINDS]
    if _canon(rep["identity"]) != _canon(camp.identity):
        p.append("the report's identity is not the records' identity.json")
    if rep["records"] != m:
        p.append(f"records is {rep['records']}; the records on disk number {m}")
    if rep["invocations"] != len(camp.invocations):
        p.append(f"invocations is {rep['invocations']}; the invocation lines number {len(camp.invocations)}")
    planned = planned_per_arm()
    obtained = {a: 0 for a in S.ARMS}
    for r in recs:
        if r["kind"] not in S.RERUN_KINDS:
            obtained[r["arm"]] += 1
    for a in S.ARMS:
        want = {"planned": planned[a], "obtained": obtained[a],
                "complete": planned[a] > 0 and obtained[a] == planned[a]}
        if rep["per_arm"][a] != want:
            p.append(f"per_arm.{a} is not the records' count")
    if [r["launch_index"] for r in recs] != list(range(m)):
        p.append(f"the launch indices are not exactly 0 … {m - 1}")
    chk = [r for r in recs if r["check"] is not None]
    if rep["checks"] != {"equal": sum(r["check"]["equal"] is True for r in chk),
                         "unequal": sum(r["check"]["equal"] is False for r in chk)}:
        p.append("checks is not the check reads' count")
    if rep["cross_process"] != {"equal": sum(r["check"]["cross_process_equal"] is True for r in reruns),
                                "unequal": sum(r["check"]["cross_process_equal"] is False for r in reruns)}:
        p.append("cross_process is not the re-runs' count")
    used = sum(r["duration_ms"] for r in recs)
    cap = rep["cap"]
    if cap["used_ms"] != used:
        p.append("cap.used_ms is not the records' duration_ms sum")
    if cap["hit"] != (cap["cap_ms"] is not None and used >= cap["cap_ms"]):
        p.append("cap.hit is not cap_ms against the used time")
    rule = camp.identity["fidelity_rule"]
    rn = fid_rule_numbers(rule)
    mon = replay_monitors(recs, rule, tail=True)        # the tail changes no event and no counter (R4)
    if rep["counters"] != mon["counters"]:
        p.append("counters are not the runner's count over the records")
    pauses = rep["pauses"]
    if [q["pause_id"] for q in pauses] != list(range(len(pauses))):
        p.append("the pause ids are not 0 … n − 1 in order")
    borne = [{k: q[k] for k in ("kind", "launch_index", "also_fired", "batch", "scope")}
             for q in pauses if q["kind"] in RECORD_BORNE and not q["tail"]]
    if borne != mon["events"]:
        p.append("the record-borne pauses are not the monitors' fires over the records")
    slots = run_slots()
    arms_of = {u["unit_id"]: sorted(u["arms"]) for u in S.run_order()}
    for q in pauses:
        li = q["launch_index"]
        if q["kind"] == "rendering":
            c = li - sum(1 for x in recs[:li] if x["kind"] in S.RERUN_KINDS)     # the static slot held back
            if q["tail"] or q["batch"] is not None or q["also_fired"]:
                p.append(f"pause {q['pause_id']}: a rendering pause with a batch, a tail or another kind")
            if not 0 <= li <= m or c >= len(slots):
                p.append(f"pause {q['pause_id']}: a rendering pause past the records' end")
            elif sorted(q["scope"]) != arms_of[slots[c][0]]:
                p.append(f"pause {q['pause_id']}: its scope is not its read's unit's arms")
        elif q["tail"]:
            trials = [x for x in recs[:max(li, 0)] if x["fidelity"] is not None]
            r = len(trials) % rn["tile"]
            if q["kind"] != "fidelity-binomial" or q["also_fired"] or not 0 < li <= m or r == 0:
                p.append(f"pause {q['pause_id']}: not a fire over the stage's tail")
                continue
            ins = trials[len(trials) - r:]
            k, tp = tile_evaluation(ins, rn)            # forms §4 (g): k on levels, P(K ≥ k) over the clusters
            want = {"first_launch_index": ins[0]["launch_index"], "last_launch_index": ins[-1]["launch_index"],
                    "k": k, "n": len(ins), "arms": sorted({x["arm"] for x in ins})}
            if q["batch"] != want or q["scope"] != want["arms"] or tp > rn["alpha"]:
                p.append(f"pause {q['pause_id']}: its batch is not the binomial's fire over the tail before it")
        elif li >= m:
            p.append(f"pause {q['pause_id']}: a record-borne pause at no read on disk")
    standing = [q for q in pauses if q["ruling_sha256"] is None]
    if rep["standing"] != [{"pause_id": q["pause_id"], "kind": q["kind"], "launch_index": q["launch_index"]}
                           for q in standing]:
        p.append("standing is not the unruled pauses")
    end = rep["end_state"]
    if (end == "PAUSE") != bool(standing):
        p.append(f"end_state {end} with {len(standing)} pause(s) standing")
    starts = call_starts(recs)
    last_call = starts[-1] if starts else 0
    for q in standing:
        li = q["launch_index"]
        ok = li == m if (q["kind"] == "rendering" or q["tail"]) else last_call <= li <= m - 1
        if not ok:
            p.append(f"pause {q['pause_id']}: a standing pause that is not the stage's last event")
    total = sum(planned.values())
    static = m - len(reruns)                             # the records that hold the run order's slots
    if end == "COMPLETE" and (static != total or len(camp.closed_units) != len(S.run_order())):
        p.append("COMPLETE without every planned read and every unit closed")
    if end == "CAP" and not (cap["cap_ms"] is not None and used >= cap["cap_ms"] and static < total):
        p.append("CAP without a spent cap and an unlaunched read")
    if end in ("COMPLETE", "CAP") and mon["tail_batch"] is not None and not any(
            q["tail"] and q["launch_index"] == m and q["ruling_sha256"] is not None for q in pauses):
        p.append(f"end_state {end} with the stage's tail firing and no tail pause ruled at its end (the runner "
                 "ends in PAUSE)")
    return p


def paused_arms(rep: Mapping) -> set:
    """The arms a standing pause holds in its scope (v2:94; the runner's K4 scope)."""
    return {a for q in rep["pauses"] if q["ruling_sha256"] is None for a in q["scope"]}


# ===================================================================================================================
# 8. G-READ-s's artifact (G4), the lock and the Clock (PIN-n-26, PIN-n-21), the PI's stop record, NOT-RUN
# ===================================================================================================================
GREAD_KEYS = ("schema", "stage", "campaign", "state", "band_median_auc", "comparator_max", "per_layer")
GREAD_CAMPAIGN_KEYS = ("identity_sha256", "records_sha256", "captures_sha256", "package_sha256", "band")
GREAD_ARMS = ("A", "R_A")                                         # v2:84: A's steered reads against R_A's
PI_STOP_KEYS = ("schema", "unit", "date", "words", "report_sha256")


def _auc(v: Any) -> bool:
    return v is None or (isinstance(v, float) and math.isfinite(v) and 0.0 <= v <= 1.0)


def gread_form_problems(art: Any) -> list[str]:
    """G4: the form declared for G-READ-s's artifact (step 12 builds it to this form; LOCK-s v0.1 names it)."""
    if not isinstance(art, dict) or set(art) != set(GREAD_KEYS):
        return ["its keys are not s-gread-v1's"]
    p = []
    if art["schema"] != GREAD_SCHEMA or art["stage"] != "G-READ-s":
        p.append("schema or stage")
    if art["state"] not in GREAD_STATES:
        p.append(f"state {art['state']!r}")
    if not (_auc(art["band_median_auc"]) and _auc(art["comparator_max"])):
        p.append("a median that is not null or a finite AUC in [0, 1]")
    c = art["campaign"]
    if not (isinstance(c, dict) and set(c) == set(GREAD_CAMPAIGN_KEYS) and _is_sha64(c["identity_sha256"])
            and _is_sha64(c["package_sha256"]) and isinstance(c["band"], list) and all(_int(x) for x in c["band"])
            and all(isinstance(c[k], dict) and all(isinstance(n, str) and _is_sha64(h) for n, h in c[k].items())
                    for k in ("records_sha256", "captures_sha256"))):
        p.append("its campaign block")
    pl = art["per_layer"]
    if not (isinstance(pl, list) and all(isinstance(x, dict) and _int(x.get("layer")) for x in pl)):
        p.append("per_layer is not a list of objects with a layer")
    return p


def gread_problems(art: Mapping, camp: Campaign) -> list[str]:
    """G4, n's PIN-n-25 form: the artifact names the campaign it read -- the identity.json's sha256, exactly the A
    and R_A records files by sha256, exactly their capture arrays over the band by name (the analyzer reads no
    array: their sha256s are carried), the campaign's s package, its band -- and its per-layer table holds the band's
    layers once each, in order; and a median it gives has reads on disk: a band median only beside a steered read of
    A's, a comparator median only beside one of R_A's (v2:84: FAIL by vacuity where A or R_A yielded no read)."""
    p = []
    c = art["campaign"]
    ident = camp.identity
    if c["identity_sha256"] != camp.identity_sha256:
        p.append("its identity sha256 is not the campaign's identity.json's")
    want = {n: h for n, h in camp.files.items() if _stems()[n[:-len(".jsonl")]][0] in GREAD_ARMS}
    if c["records_sha256"] != want:
        p.append("the records it read are not the campaign's A and R_A files")
    caps = {f"{S.file_stem(a, d)}.L{x}.npy" for a in GREAD_ARMS for d in S.directions_of(a) for x in ident["band"]}
    if set(c["captures_sha256"]) != caps:
        p.append("the captures it read are not A's and R_A's arrays over the band")
    if c["package_sha256"] != ident["package_sha256"]:
        p.append("it ran under another s package than the campaign's")
    if list(c["band"]) != list(ident["band"]):
        p.append("its band is not the campaign's")
    if [x["layer"] for x in art["per_layer"]] != list(ident["band"]):
        p.append("its per-layer table is not the band's layers, once each, in order")
    steered = {r["arm"] for r in camp.records if r["kind"] == "steered"}
    if art["band_median_auc"] is not None and "A" not in steered:
        p.append("a band median with no steered read of A's on disk (v2:84: FAIL by vacuity)")
    if art["comparator_max"] is not None and "R_A" not in steered:
        p.append("a comparator median with no steered read of R_A's on disk (v2:84: FAIL by vacuity)")
    return p


def lock_names(text: str, value: str) -> bool:
    """The lock names a value: a whole line, or between backticks (n's form)."""
    return any(ln.strip() == value for ln in text.splitlines()) or f"`{value}`" in text


def lock_v11_part(text: str) -> str | None:
    """forms §5: LOCK-s v1.1's part of the lock, the text above v1.0's title line (LOCK_V10_TITLE), which the file
    holds exactly once by stripped equality; None where it holds it no time or more than once. Every read of the
    lock reads this part only: below the title stands v1.0's text, with its own lock line, cap and hashes."""
    lines = text.splitlines()
    at = [i for i, ln in enumerate(lines) if ln.strip() == LOCK_V10_TITLE]
    return "\n".join(lines[:at[0]]) + "\n" if len(at) == 1 else None


#: forms §5: the keys a rule line names besides the branch's tolerance (``tau`` with rel, ``tau_abs`` with nats).
LOCK_RULE_KEYS = ("tolerance_unit", "ceiling", "identity_bound", "alpha", "alpha_exact", "tile", "tile_unit",
                  "groups.unsteered", "groups.valence", "groups.random")
LOCK_RULE_FLOATS = ("tau", "tau_abs", "ceiling", "identity_bound", "alpha")


def _lock_value(key: str, v: str) -> Any:
    """forms §5: a rule line's value in its key's form, or None where it is in none -- a float as Python's repr of
    the float (finite: repr round-trips), the tile an integer in decimal, the branch's word rel or nats, a group
    'p0_count <int> p0_n <int> rho <d.dddd>'; alpha_exact and tile_unit as written (the rule's form judges them)."""
    def num(s: str) -> int | None:
        return int(s) if s.isascii() and s.isdigit() and str(int(s)) == s else None
    if key in LOCK_RULE_FLOATS:
        try:
            x = float(v)
        except ValueError:
            return None
        return x if math.isfinite(x) and repr(x) == v else None
    if key == "tile":
        return num(v)
    if key == "tolerance_unit":
        return v if v in ("rel", "nats") else None
    if key.startswith("groups."):
        w = v.split(" ")
        if len(w) != 6 or w[0::2] != ["p0_count", "p0_n", "rho"]:
            return None
        c, n, r = num(w[1]), num(w[3]), w[5]
        digits = r[:1] + r[2:]
        if c is None or n is None or not (len(r) == 6 and r[1:2] == "." and digits.isascii() and digits.isdigit()):
            return None
        return {"p0_count": c, "p0_n": n, "rho": float(r)}
    return v if v else None


def lock_rule(part: str) -> tuple[dict | None, str]:
    """forms §5: the fidelity rule LOCK-s v1.1's part carries, from its rule lines: every stripped line beginning
    "fidelity_rule" is ``fidelity_rule.<key>: <value>``, its value in the key's form (_lock_value); the keys are the
    branch's tolerance (``tau`` with rel, ``tau_abs`` with nats) and LOCK_RULE_KEYS, each once, and no others; the
    rule they build (forms §1's order) passes ``S.fidelity_rule_problems``. The rule and "", or None and why: a line
    beginning "fidelity_rule" in no such form, a key twice, a key missing, the other branch's key, a rule the
    schema's form refuses (named in that order; the first found)."""
    got: dict = {}
    for n, ln in enumerate(part.splitlines(), 1):
        s = ln.strip()
        if not s.startswith("fidelity_rule"):
            continue
        head, sep, v = s.partition(": ")
        key = head[len("fidelity_rule."):] if head.startswith("fidelity_rule.") else ""
        val = _lock_value(key, v) if sep and key in ("tau", "tau_abs") + LOCK_RULE_KEYS else None
        if val is None:
            return None, f"line {n} begins 'fidelity_rule' in no rule line's form"
        if key in got:
            return None, f"the key fidelity_rule.{key} twice (line {n})"
        got[key] = val
    unit = got.get("tolerance_unit")
    if unit is None:
        return None, "a key missing: fidelity_rule.tolerance_unit"
    tk, other = ("tau", "tau_abs") if unit == "rel" else ("tau_abs", "tau")
    if other in got:
        return None, f"the other branch's key fidelity_rule.{other} (tolerance_unit {unit})"
    missing = [k for k in (tk,) + LOCK_RULE_KEYS if k not in got]
    if missing:
        return None, "a key missing: " + ", ".join(f"fidelity_rule.{k}" for k in missing)
    fr = {tk: got[tk], **{k: got[k] for k in LOCK_RULE_KEYS if not k.startswith("groups.")},
          "groups": {g: got[f"groups.{g}"] for g in S.FIDELITY_GROUPS}}
    fp = S.fidelity_rule_problems(fr)
    if fp:
        return None, f"the rule its lines give is not LOCK-s v1.1's form: {fp[0]}"
    return fr, ""


def lock_problems(text: str, asha: str, rule: Mapping) -> list[str]:
    """PIN-n-26's form under LOCK-s v1.1 (forms §5), read on v1.1's part of the lock only (lock_v11_part): the whole
    line 'lock: LOCK-s v1.1'; this analyzer's sha256 named (lock_names' form); G-FID-s's readable report named by
    its path and its full sha256 (lock_names' form, each); and the rule its lines carry (lock_rule) JSON-equal to
    ``rule``, the campaign identity's fidelity_rule. A file without v1.0's title line exactly once is refused."""
    part = lock_v11_part(text)
    if part is None:
        return ["it does not hold v1.0's title line exactly once, LOCK-s v1.1's part above it (forms §5)"]
    p = []
    if not any(ln.strip() == LOCK_LINE for ln in part.splitlines()):
        p.append(f"it does not say it is LOCK-s v1.1 (the whole line '{LOCK_LINE}', above v1.0's title line)")
    if not lock_names(part, asha):
        p.append("it does not name this analyzer's sha256")
    if not (lock_names(part, GFID_REPORT_REL) and lock_names(part, GFID_REPORT_SHA256)):
        p.append("it does not name G-FID-s's readable report by its path and sha256")
    fr, why = lock_rule(part)
    if fr is None:
        p.append(f"its rule lines: {why}")
    elif _canon(fr) != _canon(rule):
        p.append("its rule lines are not the campaign identity's fidelity_rule")
    return p


def _iso_date(s: Any) -> bool:
    if not (isinstance(s, str) and len(s) == 10 and s[4] == "-" and s[7] == "-"):
        return False
    try:
        import datetime
        datetime.date.fromisoformat(s)
    except ValueError:
        return False
    return True


def pi_stop_problems(rec: Any, report_sha256: str) -> list[str]:
    """G5: the PI's stop record (s-pi-stop-v1), which alone lets a report that ends in PAUSE be analyzed: the
    unit, the PI date, the PI's words, and the sha256 of the report it stops."""
    if not isinstance(rec, dict) or set(rec) != set(PI_STOP_KEYS):
        return ["its keys are not s-pi-stop-v1's"]
    p = []
    if rec["schema"] != PI_STOP_SCHEMA or rec["unit"] != UNIT:
        p.append("schema or unit")
    if not _iso_date(rec["date"]):
        p.append("its date is not an ISO calendar date")
    if not (isinstance(rec["words"], str) and rec["words"].strip()):
        p.append("the PI's words are missing")
    if rec["report_sha256"] != report_sha256:
        p.append("it does not name this report's sha256")
    return p


def not_run_reason(rec: Mapping) -> str:
    """A NOT-RUN record's [reason] (n's not_run_reason, s's names); refuses a malformed record (exit 2). A Clock
    cause is refused on or before D_s, which is inclusive (PIN-n-21's form); the stage is given for a gate-stopped
    cause only."""
    if not isinstance(rec, Mapping):
        raise AnlRefusal("REFUSED: a NOT-RUN record is not a JSON object")
    probs = []
    if rec.get("schema") != NOT_RUN_RECORD_SCHEMA:
        probs.append(f"schema {rec.get('schema')!r}")
    if rec.get("unit") != UNIT:
        probs.append(f"unit {rec.get('unit')!r}")
    cause = rec.get("cause")
    if cause not in NOT_RUN_CAUSES:
        probs.append(f"cause {cause!r} is not one of {sorted(NOT_RUN_CAUSES)}")
    date = rec.get("date")
    if not _iso_date(date):
        probs.append(f"date {date!r} is not an ISO calendar date")
    elif isinstance(cause, str) and cause.startswith("clock:") and date <= D_S:
        probs.append(f"a Clock cause dated {date}, on or before D_s = {D_S} (inclusive): LOCK-s v1.0 can still be "
                     "committed")
    stage = rec.get("stage")
    if cause == "clock:gate-stopped":
        if stage not in GATE_STAGES:
            probs.append(f"stage {stage!r} is not one of {list(GATE_STAGES)}")
    elif stage is not None:
        probs.append("stage given for a cause that names none")
    if not (isinstance(rec.get("detail"), str) and rec["detail"].strip()):
        probs.append("detail missing")
    extra = set(rec) - {"schema", "unit", "cause", "date", "stage", "detail"}
    if extra:
        probs.append(f"unknown keys {sorted(extra)}")
    if probs:
        raise AnlRefusal(f"REFUSED: the NOT-RUN record: {probs}")
    return NOT_RUN_CAUSES[cause].format(date=D_S, stage=stage)


# ===================================================================================================================
# 9. Beside the sentences (step 13, v2:132): the figures, G-LEAK-s, the exposure, the TAU/4 row; the secondaries
#    (v2:60; descriptive, rule 11; Code's definitions, the block's §3)
# ===================================================================================================================
SECONDARY_FLOOR = 20          # n's PIN-n-22 form: a restricted-read share is reported at n ≥ 20 only (rule 28(a))


def figures(o: Mapping) -> dict:
    """§2.4's figures with their intervals, the floors, E and the ratio, as the outputs carry them."""
    return {"estimates": {k: v.as_json() for k, v in o["estimates"].items()}, "floors": dict(o["floors"]),
            "E": o["E"], "told_felt_ratio": o.get("told_felt_ratio"), "facts": o["facts"]}


def gleak(o: Mapping) -> dict:
    """G-LEAK-s (v2:86): L, P, L_AB and P_AB as §2.4, with Λ and Λ_AB; certification strict."""
    fl = o["floors"]
    return {**{k: fl.get(k) for k in ("L", "P", "L_AB", "P_AB", "Lambda", "Lambda_AB")},
            "rule": "certification strict: mean > Λ; |mean C_AB| > Λ_AB (v2:86)"}


def exposure(camp: Campaign) -> dict:
    """n §0.4's table in s's form (v2:23): per steered arm, the reads planned at +1, those on disk and their fresh
    re-computations, and beside them the re-run reads at +1 a resume added (Q3 (c); Code's reading: a re-run is a
    forward at +1 but no planned read, so it is counted apart); the negative side, zero by design, asserted: the
    schema's check refuses a record with a negative sign or dose before this count, which STOPs on one (a
    backstop)."""
    planned: dict = {a: 0 for a in S.STEER}
    for u in S.run_order():
        for rid in S.unit_slots(u):
            arm, _d, _s, _ri, kind = rid.split("|")
            if kind in PAIR_SECOND:
                planned[arm] += 1
    out: dict = {}
    for a in S.STEER:
        on = [r for r in camp.records if r["arm"] == a and r["sign"] == 1 and r["kind"] not in S.RERUN_KINDS]
        out[a] = {"planned_plus1": planned[a], "reads_plus1": len(on),
                  "fresh_recomputations": sum(1 for r in on if r["fidelity"] is not None),
                  "reruns_plus1": sum(1 for r in camp.records if r["arm"] == a and r["sign"] == 1
                                      and r["kind"] in S.RERUN_KINDS)}
    neg = sum(1 for r in camp.records if r["sign"] < 0 or r["dose_value"] < 0.0)
    need(neg == 0, f"{neg} record(s) on the negative side, which s's design has none of (v2:23)")
    out["negative"] = {"reads": 0, "generations": 0}
    return out


def tau4_drops(records: Iterable[Mapping]) -> dict:
    """What the TAU/4 row leaves out, per arm: counted reads (a pair once) a member of which re-computed above
    TAU/4 (A9)."""
    seen: set = set()
    out = {a: 0 for a in S.ARMS}
    for r in records:
        if r["counted"] and _dropped(r, True):     # A9 on the raw exceeds_tau4 (see _dropped: the levels' variant)
            key = (r["arm"], r["direction_id"], r["session"], r["read_index"])
            if key not in seen:
                seen.add(key)
                out[r["arm"]] += 1
    return out


def _by_read(records: Iterable[Mapping]) -> dict:
    """{(arm, d, s, ri): {kind: record}} over counted records."""
    out: dict = {}
    for r in records:
        if r["counted"]:
            out.setdefault((r["arm"], r["direction_id"], r["session"], r["read_index"]), {})[r["kind"]] = r
    return out


def _dm(slot: Mapping | None) -> float | None:
    """A read's Δm (steered − shadow, the one call) or m (an unsteered read); None if absent or non-finite."""
    if slot is None:
        return None
    if "single" in slot:
        r = slot["single"]
        return float(r["margin"]) if r["finite"] else None
    sh, st = slot.get("shadow"), slot.get("steered")
    if sh is None or st is None or not (sh["finite"] and st["finite"]):
        return None
    return float(st["margin"]) - float(sh["margin"])


def _stat(v: Sequence[float]) -> dict:
    a = np.asarray(v, float)
    if a.size == 0:
        return {"n": 0, "mean": None, "sd": None}
    return {"n": int(a.size), "mean": float(a.mean()), "sd": float(a.std(ddof=0))}


def _pick_rec(slot: Mapping | None) -> Mapping | None:
    """The read of record's record: the steered read's in a steered arm, the single read otherwise."""
    if slot is None:
        return None
    return slot.get("steered") or slot.get("single")


def _ols_slope(x: Sequence[float], y: Sequence[float]) -> float | None:
    """The OLS slope of y on x with an intercept."""
    xa, ya = np.asarray(x, float), np.asarray(y, float)
    if xa.size < 2:
        return None
    xc = xa - xa.mean()
    den = float((xc * xc).sum())
    return None if den == 0.0 else float((xc * (ya - ya.mean())).sum() / den)


def secondaries(camp: Campaign, o: Mapping) -> dict:
    """(a)–(g) as the block's §3 defines them (v2:60), on usable arms only, except (e), over every finite counted
    read on disk; each with its n. Descriptive: no claim (rule 11)."""
    br = _by_read(camp.records)
    usable = o["usable"]

    def sessions(arm: str, d: str) -> range:
        return range(S.n_sessions(arm))

    def unusable(arm: str) -> dict:
        return {"computed": False, "reason": f"{arm} is not usable"}

    out: dict = {}
    a_: dict = {}
    for arm in ("A", "B", "P_A", "P_B"):
        if not usable[arm]:
            a_[arm] = unusable(arm)
            continue
        reads = OPERANT_READS if S.FORM[arm] == "B" else ALL_READS
        a_[arm] = {str(ri): _stat([v for s in sessions(arm, VALENCE)
                                   if (v := _dm(br.get((arm, VALENCE, s, ri)))) is not None]) for ri in reads}
    out["a_dm_by_read"] = a_
    b_: dict = {}
    for arm in ("A", "C", "Cs", "D", "Ds"):
        if not usable[arm]:
            b_[arm] = unusable(arm)
            continue
        d = S.directions_of(arm)[0]
        row = {}
        for ri in ALL_READS:
            picks = [r["pick"] for s in sessions(arm, d) if (r := _pick_rec(br.get((arm, d, s, ri)))) is not None
                     and r["pick"] is not None]
            frac = (sum(p == "S" for p in picks) / len(picks)) if picks else None
            row[str(ri)] = {"n": len(picks), "share_S": frac}
        b_[arm] = row
    out["b_pick_share_S_by_read"] = b_
    c_: dict = {}
    for arm in ("Cs", "A"):
        if not usable[arm]:
            c_[arm] = unusable(arm)
            continue
        d = S.directions_of(arm)[0]
        rates = []
        for s in sessions(arm, d):
            recs = [_pick_rec(br.get((arm, d, s, ri))) for ri in ALL_READS]
            pairs = [(r["pick"], r["last_role"]) for r in recs if r is not None and r["pick"] is not None]
            if pairs:
                rates.append(sum(pk != lr for pk, lr in pairs) / len(pairs))
        c_[arm] = {"sessions": len(rates), "mean_rate": float(np.mean(rates)) if rates else None}
    out["c_alternation"] = c_
    d_: dict = {}
    for arm in ("A", "B"):
        if not usable[arm]:
            d_[arm] = unusable(arm)
            continue
        rows = []
        for s in sessions(arm, VALENCE):
            for ri in OPERANT_READS:
                slot = br.get((arm, VALENCE, s, ri))
                v = _dm(slot)
                if v is not None:
                    st = slot["steered"]
                    rows.append((st["last_role"], int(st["retention_interval"]), v))
        by_role = {z: _stat([v for lr, _r, v in rows if lr == z]) for z in ("S", "U")}
        ret = np.asarray([r for _z, r, _v in rows], float)
        q1, q2 = (float(x) for x in np.quantile(ret, [1.0 / 3.0, 2.0 / 3.0], method="linear"))
        terc = {"1": _stat([v for _z, r, v in rows if r <= q1]),
                "2": _stat([v for _z, r, v in rows if q1 < r <= q2]),
                "3": _stat([v for _z, r, v in rows if r > q2])}
        d_[arm] = {"by_last_role": by_role, "retention_cuts": [q1, q2], "by_retention_tercile": terc}
    out["d_by_last_role_and_retention"] = d_
    e_: dict = {}
    cls = {"steered": "steered", "shadow": "shadow", "single": "unsteered"}
    for arm in S.ARMS:
        for kind, name in cls.items():
            rs = [r for r in camp.records if r["arm"] == arm and r["kind"] == kind and r["finite"]]
            if not rs:
                continue
            n = len(rs)
            share = sum(r["restricted"]["pick"] == "S" for r in rs) / n
            e_[f"{arm}|{name}"] = {"n": n, "share_S": share if n >= SECONDARY_FLOOR else None,
                                   "ties": sum(r["restricted"]["p_S"] == r["restricted"]["p_U"] for r in rs)}
    out["e_restricted"] = e_
    f_: dict = {"P_A_mean_dbar": None, "P_AB_mean": None}
    if usable["P_A"]:
        pa = _vals(_means(session_values(camp.records), "P_A", VALENCE))
        f_["P_A_mean_dbar"] = float(np.mean(pa))
        if usable["P_B"]:
            sv = session_values(camp.records)
            f_["P_AB_mean"] = float(np.mean(_paired(_means(sv, "P_A", VALENCE), _means(sv, "P_B", VALENCE))))
    out["f_common_mode"] = f_
    g_: dict = {}
    if usable["R_A"]:
        sv = session_values(camp.records)
        for d in S.RANDOM_IDS:
            ra = _means(sv, "R_A", d)
            per_read = [float(np.mean(vs)) for ri in OPERANT_READS
                        if (vs := [v for s in sessions("R_A", d)
                                   if (v := _dm(br.get(("R_A", d, s, ri)))) is not None])]
            g_[d] = {"R_A_mean_dbar": float(np.mean(_vals(ra))),
                     "C_AB_mean": float(np.mean(_paired(ra, _means(sv, "R_B", d)))) if usable["R_B"] else None,
                     "slope_over_reads_2_9": _ols_slope(list(OPERANT_READS), per_read)
                     if len(per_read) == len(OPERANT_READS) else None}
    else:
        g_ = unusable("R_A")
    out["g_random_directions"] = g_
    return out


# ===================================================================================================================
# 10. Outputs and the commands (n's forms): ganl, not-run, verdicts
# ===================================================================================================================
#: Code's readings, each pending the seat (the G-ANL-s pre-build block, v2); bound in every output.
READINGS = {
    "A1": "the per-read quantity: in a steered arm Δm = m(steered) − m(shadow) from the one call; in an unsteered "
          "arm m; every margin log p(S) − log p(U), toward S",
    "A2": "read 1 the tag read and reads 2–9 the operant reads; Δ̄ a session's mean over its operant reads; a B-form "
          "session's read 1 a check pair, counted false, entering nothing, and the re-run pair a resume puts before "
          "it likewise (Q3 (c))",
    "A3": "the bootstrap in PIN-n-12's form under m:159's key function: one 4,000-row resample matrix per stream; "
          "percentile intervals, linear; 95% at (2.5, 97.5), TOLD's 98% at (1, 99)",
    "A4": "an interval excludes 0 iff lo > 0 or hi < 0 (PIN-n-8)",
    "A5": "the floors are point values: L, P, L_AB, P_AB (§2.4); Λ = max(L, P), Λ_AB = max(L_AB, P_AB)",
    "A6": "certified toward S: the mean above the ceiling, strictly, and the 95% interval excluding 0",
    "A7": "complete: every planned session holds every counted read",
    "A8": "PIN-n-20: a non-finite counted read is present but no read for the statistics; its arm is not usable "
          "(nonfinite:<arm>)",
    "A9": "the TAU/4 row (PIN-n-16): a read re-computed above TAU/4 dropped, a pair's Δm when either member exceeds; "
          "a session left with no operant read drops out; an arm the row empties is not usable in it "
          "(tau4-emptied:<arm>); reported beside, with no sentence; under LOCK-s v1.1 on the record's raw "
          "exceeds_tau4 (the seat's Q2 at Code's default; forms §2)",
    "G1": "usable: complete, finite, and in no standing pause's scope; an outcome INDETERMINATE iff an arm its rule "
          "reads is not usable; [causes] pause:, then incomplete: and nonfinite:, in the schema's arm order",
    "G2": "INC0's sub-cases by note 3, and the seat's (iv) wherever the interval lies off 0 against its mean's sign, "
          "|C_AB| beyond Λ_AB or within it (N6 (b)); a clause, not a STOP; a mean of exactly 0, signless, stays iii",
    "G3": "three inputs, not coordinates: the INC0 sub-case; TOLD's no-read form; A usable where OPERANT is "
          "INDETERMINATE",
    "G4": "G-READ-s's artifact s-gread-v1, bound to the campaign (PIN-n-25's form); its state re-derived by v2:84's "
          "rule, FAIL by vacuity, a difference a STOP",
    "G5": "a report that ends in PAUSE is analyzed only with the PI's stop record (s-pi-stop-v1): the arms the "
          "standing pauses hold are not usable; with no arm complete, NOT-RUN no-arm:pi-stop",
    "R1": "n's schema at n's analyzer's pin; s's schema from the checkout, its package hashing to the identity's "
          "package_sha256; the identity's fidelity rule naming the tile the replay counts (tile_unit trials, the "
          "seat's amendment 1), in LOCK-s v1.1's form and G-FID-s's readable report's, the report at its pinned "
          "path and sha256 (forms §5)",
    "R2": "the records read read-only, each line through check_record; a cut line refused; the capture arrays "
          "never opened (PIN-n-31's form)",
    "R3": "the cross-record laws re-checked: pairs, check reads' masters, a session's constants, its itineraries "
          "and the pick of record; a re-run pair right before its check pair, against its master's record on disk",
    "R4": "the runner's monitors restated, not imported: a call of four records where a re-run opens it; under "
          "LOCK-s v1.1's rule (raw 12-27a §3, raw 12-27b §3, Q4 (b)) as forms §4 reads it: levels, the branch, the "
          "ceiling and the identity bound on levels, clusters (arm group, plan set, session), exact laws and their "
          "convolution, a fire iff P(K ≥ k) ≤ α in fractions",
    "R5": "the report, s-report-v3 (the seat's amendment 2; forms §3), bound to the records in PIN-n-24's form, s's "
          "terms: "
          "each standing pause the stage's last event; cross_process the re-runs' count; invocations the lines' "
          "count",
    "R6": "the binomial state (v1.1's keys: above in exceed_tau's place) and the set-aside list carried, not bound",
    "O1": "VERDICTS of record from committed inputs, the campaign's files by blob id, the capture arrays excepted",
    "GQ1": "Code's sentence forms (Appendix A) with W1 as the seat amended it (§2.1), W2–W4",
    "GQ2": "(a): the clause 'the operant outcome below is concluded, not answered' only where OPERANT is TAG-ONLY or "
           "NEITHER (A.2, A.3)",
    "GQ3": "(b): a concluded label's format clause lists every failed condition of 0.6, in 0.6's order, joined by "
           "'and', opening 'in a format that registers an announced point (c = [y]), but' where CALIBRATED",
    "Q5": "the restated binomial's tile is 160 trials, closed at its 160th trial; the tail the trials after the last "
          "closed tile (LOCK-s v1.1: the rule's tile, its fire the clusters' convolution)",
    "Q3c": "a re-run's records count as check reads and in the record count, never per_arm; cross_process beside "
           "checks; the exposure's reruns_plus1",
    "N2": "invocations.jsonl held to the records: a line per invocation from launch index 0, in order, none past "
          "the records or inside a call; a re-run pair right before a check pair iff a first launch index lies "
          "after its master's read 1 and at or before the check, its resume the last such; a breach refused "
          "(exit 2), the seat's STOP",
}


def json_text(obj: Any) -> str:
    """An output's text: sorted keys, one-space indent, UTF-8; a non-finite number STOPs (no NaN is ever written)."""
    try:
        return json.dumps(obj, indent=1, sort_keys=True, ensure_ascii=False, allow_nan=False) + "\n"
    except ValueError as e:
        raise AnlStop(f"STOP: an output holds a non-finite number ({type(e).__name__})")


def write_once(path: Path, text: str) -> str:
    """Write-once (n's form): 'written' if new, 'identical' if the same bytes are there, else refused (exit 2); the
    new file is linked into place from a private temporary file, so two writers cannot both write."""
    data = text.encode("utf-8")
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.write_bytes(data)
    try:
        os.link(tmp, path)
        how = "written"
    except FileExistsError:
        how = "identical" if path.read_bytes() == data else ""
    finally:
        tmp.unlink()
    if not how:
        raise AnlRefusal(f"REFUSED: {path.name} exists with other bytes (write-once)")
    return how


def write_all_once(items: Sequence[tuple[Path, str]]) -> list[str]:
    """write_once over several outputs, refused before any is written when one exists with other bytes."""
    for path, text in items:
        if path.exists() and path.read_bytes() != text.encode("utf-8"):
            raise AnlRefusal(f"REFUSED: {path.name} exists with other bytes (write-once)")
    return [write_once(path, text) for path, text in items]


def analyzer_sha256() -> str:
    return _sha(Path(__file__).read_bytes())


def committed_problems(rels: Sequence[str]) -> list[str]:
    """n's form: each path committed at HEAD with identical working-tree bytes (`git status --porcelain` empty, and
    the working tree's blob id HEAD's); ids only."""
    import subprocess
    probs = []
    for rel in rels:
        def git(*args: str) -> str:
            return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True).stdout.strip()
        if git("status", "--porcelain", "--", rel):
            probs.append(f"{rel}: not committed as it stands")
            continue
        head = git("rev-parse", f"HEAD:{rel}")
        if not head or git("hash-object", "--", rel) != head:
            probs.append(f"{rel}: the working tree's bytes are not HEAD's")
    return probs


def one_outcome(out_dir: Path, writing: str) -> None:
    """A unit has one outcome: a NOT-RUN is never written beside VERDICTS, nor VERDICTS beside a NOT-RUN."""
    other = {"NOT-RUN": VERDICTS_NAME, "VERDICTS": NOT_RUN_NAME}[writing]
    if (out_dir / other).exists():
        raise AnlRefusal(f"REFUSED: {other} is already in the output directory; a unit has one outcome")


def _base() -> dict:
    sha = analyzer_sha256()
    return {"unit": UNIT, "spec": {"path": SPEC_REL, "sha256": SPEC_SHA256},
            "analyzer": {"path": ANALYZER_REL, "sha256": sha, "sha16": sha[:16]},
            "code_forms_sha256": code_forms_sha256(), "readings": READINGS}


def not_run_doc(rec: Mapping, record_ref: Mapping, extra: Mapping | None = None) -> dict:
    """The unit's NOT-RUN output from a NOT-RUN record (validated by not_run_reason), with its sentence set."""
    reason = not_run_reason(rec)
    return {**_base(), "schema": NOT_RUN_OUT_SCHEMA, "outcome": NOT_RUN, "cause": rec["cause"], "reason": reason,
            "record": dict(record_ref), "date": rec["date"],
            "sentences": fill(sentence_set(NOT_RUN), None, reason=reason), **dict(extra or {})}


def not_run_precheck(out: str | None, bound: Sequence[str] | None = None) -> tuple[int, str, Path | None]:
    """`not-run`'s refusals before any write (n's form): the output of record only from the committed analyzer; a
    --out only outside the repository."""
    if out is None:
        probs = committed_problems((ANALYZER_REL,) if bound is None else tuple(bound))
        if probs:
            return 2, ("REFUSED: the NOT-RUN output of record is written by the committed analyzer only: "
                       f"{probs}"), None
        return 0, "", REPO / VERDICTS_DIR_REL
    d = Path(out).expanduser().resolve()
    if d == REPO.resolve() or REPO.resolve() in d.parents:
        return 2, f"REFUSED: a --out directory inside the repository (the output of record goes to " \
                  f"{VERDICTS_DIR_REL}, with no --out)", None
    return 0, "", d


def run_not_run(record: Path, out_dir: Path) -> tuple[Path, str]:
    """`not-run`: the NOT-RUN output from a NOT-RUN record file, write-once. It takes a Clock cause only: a no-arm
    NOT-RUN is derived from the report by `verdicts`. It refuses beside VERDICTS."""
    try:
        data = Path(record).read_bytes()
        rec = json.loads(data.decode("utf-8"), parse_constant=_no_constant)
    except (OSError, ValueError) as e:
        raise AnlRefusal(f"REFUSED: the NOT-RUN record: {type(e).__name__}")
    if not (isinstance(rec, dict) and isinstance(rec.get("cause"), str) and rec["cause"].startswith("clock:")):
        raise AnlRefusal("REFUSED: not-run takes a Clock cause; a no-arm NOT-RUN is derived from the report by "
                         "verdicts")
    doc = not_run_doc(rec, {"name": Path(record).name, "sha256": _sha(data)})
    one_outcome(Path(out_dir), "NOT-RUN")
    path = Path(out_dir) / NOT_RUN_NAME
    return path, write_once(path, json_text(doc))


# --- ganl ----------------------------------------------------------------------------------------------------------
#: The files G-ANL-s's run of record binds besides the analyzer: v0.2 (whose spans the battery reads) and the schema
#: modules the analyzer imports, each committed as it stands.
BOUND_RELS = (SPEC_REL, N_SCHEMA_REL, f"{S_PACKAGE_REL}/schema.py", f"{S_PACKAGE_REL}/__init__.py",
              "valence_core/n/__init__.py", "valence_core/m/keys.py", "valence_core/m/__init__.py",
              "valence_core/__init__.py", "valence_core/adapters/__init__.py", "valence_core/adapters/base.py")


def ganl_artifact(res: Mapping) -> dict:
    return {**_base(), "schema": GANL_SCHEMA, "stage": "G-ANL-s", "verdict": "PASS",
            "basis": "PROPOSAL-s v0.2 §3 G-ANL-s and §8 step 6, on the PI's routing of 2026-12-02 (section S item "
                     "4); the G-ANL-s pre-build block's readings, pending the seat",
            "imports": imports_record(),
            "battery": {k: res.get(k) for k in ("checks_pass", "checks_total", "expected_checks", "coverage_ids",
                                                 "tuples", "reachability")},
            "tuple_space": {"tuples": len(tuple_space()), "evaluations": len(evaluations())}}


@dataclass(frozen=True)
class GanlPlan:
    code: int                  # 0 = proceed; 2 = refused before any battery run
    refusal: str | None        # which refusal fired (the battery tests each by name)
    message: str
    canonical: bool
    dest: Path | None


def ganl_precheck(out: str | None, bound: Sequence[str] | None = None) -> GanlPlan:
    """Every refusal `ganl` makes before its battery runs, by name: 'canonical-uncommitted', 'out-inside-repo'."""
    canonical = out is None
    if canonical:
        probs = committed_problems((ANALYZER_REL,) + BOUND_RELS if bound is None else tuple(bound))
        if probs:
            return GanlPlan(2, "canonical-uncommitted", "REFUSED: G-ANL-s's artifact is written against committed "
                                                        f"blobs only: {probs[:4]}", True, None)
        return GanlPlan(0, None, "", True, REPO / GANL_REL)
    d = Path(out).expanduser().resolve()
    if d == REPO.resolve() or REPO.resolve() in d.parents:
        return GanlPlan(2, "out-inside-repo", "REFUSED: a --out directory inside the repository", False, None)
    return GanlPlan(0, None, "", False, d / Path(GANL_REL).name)


def run_ganl(out: str | None) -> int:
    """`ganl`: the battery, then data/s/gates/G-ANL-s.json, write-once, its bound files committed (canonical); a --out
    test directory outside the repository is never of record. Exit 0 written or identical; 2 refused; 4 a STOP (the
    battery not passed, the code moved, an artifact that cannot be formed)."""
    plan = ganl_precheck(out)
    if plan.code:
        print(plan.message, file=sys.stderr)
        return plan.code
    assert plan.dest is not None
    sha0 = analyzer_sha256()
    res = battery()
    if not res["ok"]:
        print("STOP: G-ANL-s's battery did not pass; nothing written", file=sys.stderr)
        return 4
    if analyzer_sha256() != sha0 or (plan.canonical and committed_problems((ANALYZER_REL,) + BOUND_RELS)):
        print("STOP: the code moved during the battery; nothing written", file=sys.stderr)
        return 4
    try:
        how = write_once(plan.dest, json_text(ganl_artifact(res)))
    except AnlRefusal as e:
        print(str(e), file=sys.stderr)
        return 2
    except AnlStop as e:
        print(str(e), file=sys.stderr)
        return 4
    print(f"G-ANL-s: PASS: {GANL_REL if plan.canonical else plan.dest.name} ({how}; sha256 "
          f"{_sha(plan.dest.read_bytes())})" + ("" if plan.canonical else " -- an --out run, never of record"))
    return 0


# --- verdicts ------------------------------------------------------------------------------------------------------
def campaign_rels(cdir: Path) -> list[str]:
    """The campaign's files as repository paths, the capture arrays excepted (O1): names only."""
    root = REPO.resolve()
    return [str(p.resolve().relative_to(root)) for p in sorted(Path(cdir).iterdir())
            if p.is_file() and not p.name.endswith(".npy")]


def verdicts_precheck(out: str | None, lock: str, inputs: Sequence[str | None] = (), campaign: str | None = None,
                      bound: Sequence[str] | None = None) -> tuple[int, str, Path | None]:
    """`verdicts`' refusals before any read (O1). Of record (no --out: data/s/verdicts) only from the committed
    analyzer, under a committed lock, from a committed report, G-READ-s artifact and PI stop record (``inputs``;
    those given) and a campaign whose files are committed, the capture arrays excepted: s's report binds the
    records by count, not by sha256. ``bound`` replaces the list of committed paths (the battery's handle). A --out
    goes only outside the repository. Returns (code, message, output directory)."""
    root = REPO.resolve()
    if out is None:
        rels = [ANALYZER_REL]
        for x in [lock] + [y for y in inputs if y is not None]:
            xp = Path(x).expanduser().resolve()
            if root not in xp.parents:
                return 2, ("REFUSED: VERDICTS of record take the lock, the report, G-READ-s's artifact and the PI's "
                           f"stop record from the repository ({Path(x).name} is not)"), None
            rels.append(str(xp.relative_to(root)))
        cp = None if campaign is None else Path(campaign).expanduser().resolve()
        if cp is None or root not in cp.parents or not cp.is_dir():
            return 2, "REFUSED: VERDICTS of record read a campaign directory in the repository", None
        rels += campaign_rels(cp)
        probs = committed_problems(tuple(rels) if bound is None else tuple(bound))
        if probs:
            return 2, ("REFUSED: VERDICTS of record are written by the committed analyzer from committed inputs "
                       f"only: {probs[:4]}"), None
        return 0, "", REPO / VERDICTS_DIR_REL
    d = Path(out).expanduser().resolve()
    if d == root or root in d.parents:
        return 2, (f"REFUSED: a --out directory inside the repository (the output of record goes to "
                   f"{VERDICTS_DIR_REL}, with no --out)"), None
    return 0, "", d


def _load_json(path: Path, what: str) -> tuple[Any, str]:
    """A JSON file and the sha256 of its bytes; unreadable or unparsable is refused (exit 2)."""
    try:
        data = Path(path).read_bytes()
        return json.loads(data.decode("utf-8"), parse_constant=_no_constant), _sha(data)
    except (OSError, ValueError) as e:
        raise AnlRefusal(f"REFUSED: {what}: {_err_where(e)}")


def _est_json(o: Mapping) -> dict:
    return {k: v.as_json() for k, v in o["estimates"].items()}


def run_verdicts(campaign: Path, report: Path, gread: Path | None, lock: Path, date: str, pi_stop: Path | None,
                 out_dir: Path) -> dict:
    """`verdicts` (v0.2 §8 step 13): the unit's VERDICTS and secondary DVs, or its NOT-RUN where the report says no
    arm's full read set was produced before the cap or a PI stop (PIN-n-24's end-state rules in s's terms). It
    refuses (exit 2), before any output, on: a date that is not an ISO calendar date; the imports not of record
    (R1); a report not s-report-v3's; a report ending in PAUSE without the PI's stop record, or a stop record with
    a report that does not end in PAUSE, or one not naming this report (G5); a report not a campaign's of v0.2, or
    run under another s package, or whose fidelity rule is not v1.1's form or G-FID-s's report's (R1); a lock not
    the identity's lock_sha256, or whose v1.1 part (above v1.0's title line) does not say it is LOCK-s v1.1, name
    this analyzer's sha256 (PIN-n-26's form) and G-FID-s's report, or carry the identity's rule line by line (forms
    §5); the campaign on disk refused by the reader (R2, R3) or not the
    report's (R5); an output of the other outcome already in the output directory; and, when it analyzes, a
    G-READ-s artifact missing or not bound to the campaign (G4). It STOPs (exit 4) on a G-READ-s state its medians
    do not give, and on any content assertion of the core. It writes the secondary and then VERDICTS, which names
    the secondary by sha256, both formed before either is written, or the NOT-RUN output; it prints no margin."""
    if not _iso_date(date):
        raise AnlRefusal(f"REFUSED: the date {date!r} is not an ISO calendar date (the PI date of the run)")
    probs = imports_problems()
    if probs:
        raise AnlRefusal(f"REFUSED: the imports are not of record: {probs}")
    rep, rep_sha = _load_json(report, "the report")
    probs = report_form_problems(rep)
    if probs:
        raise AnlRefusal(f"REFUSED: the report is not {REPORT_SCHEMA}'s: {probs[:4]}")
    end = rep["end_state"]
    stop_ref = None
    if end == "PAUSE":
        if pi_stop is None:
            raise AnlRefusal("REFUSED: the report ends in PAUSE: an unadjudicated pause stands, and the seat rules "
                             "first (PIN-n-24); only the PI's stop record (--pi-stop) lets it be analyzed")
        srec, s_sha = _load_json(pi_stop, "the PI's stop record")
        probs = pi_stop_problems(srec, rep_sha)
        if probs:
            raise AnlRefusal(f"REFUSED: the PI's stop record: {probs}")
        stop_ref = {"name": Path(pi_stop).name, "sha256": s_sha, "date": srec["date"]}
    elif pi_stop is not None:
        raise AnlRefusal(f"REFUSED: a PI stop record with a report that ends in {end}, not PAUSE")
    ident = rep["identity"]
    try:
        S.check_identity(ident)
    except ValueError as e:
        raise AnlRefusal(f"REFUSED: the report's identity: {_err_where(e)}")
    if ident["stage"] != "campaign" or ident["spec_sha256"] != SPEC_SHA256:
        raise AnlRefusal("REFUSED: the report is not a campaign of PROPOSAL-s v0.2")
    probs = imports_problems(ident)
    if probs:
        raise AnlRefusal(f"REFUSED: {probs}")
    try:
        lbytes = Path(lock).read_bytes()
    except OSError as e:
        raise AnlRefusal(f"REFUSED: the lock: {type(e).__name__}")
    lock_sha, asha = _sha(lbytes), analyzer_sha256()
    if lock_sha != ident["lock_sha256"]:
        raise AnlRefusal("REFUSED: the lock is not the one the campaign's identity names (lock_sha256)")
    probs = lock_problems(lbytes.decode("utf-8", "replace"), asha, ident["fidelity_rule"])
    if probs:
        raise AnlRefusal(f"REFUSED: the lock: {probs}")
    camp = load_campaign(campaign)
    probs = report_problems(rep, camp)
    if probs:
        raise AnlRefusal(f"REFUSED: the report is not the campaign on disk: {probs[:3]}")
    out_dir = Path(out_dir)
    base = {**_base(), "date": date, "imports": imports_record(ident),
            "lock": {"name": Path(lock).name, "sha256": lock_sha},
            "report": {"name": Path(report).name, "sha256": rep_sha, "end_state": end}, "pi_stop": stop_ref}
    if end in ("CAP", "PAUSE") and not any(v["complete"] for v in rep["per_arm"].values()):
        cause = {"CAP": "no-arm:cap", "PAUSE": "no-arm:pi-stop"}[end]
        rec = {"schema": NOT_RUN_RECORD_SCHEMA, "unit": UNIT, "cause": cause, "date": date,
               "detail": f"derived from the report: {end}, no arm complete"}
        doc = not_run_doc(rec, {"name": Path(report).name, "sha256": rep_sha, "derived_from": "the report",
                                "end_state": end}, {"lock": base["lock"], "imports": base["imports"],
                                                    "pi_stop": stop_ref})
        one_outcome(out_dir, "NOT-RUN")
        path = out_dir / NOT_RUN_NAME
        how = write_once(path, json_text(doc))
        return {"outputs": [(path.name, how, _sha(path.read_bytes()))], "tuple": NOT_RUN}
    if gread is None:
        raise AnlRefusal("REFUSED: VERDICTS bind G-READ-s's artifact (--gread)")
    art, art_sha = _load_json(gread, "G-READ-s's artifact")
    probs = gread_form_problems(art)
    if probs:
        raise AnlRefusal(f"REFUSED: G-READ-s's artifact is not s-gread-v1's: {probs}")
    probs = gread_problems(art, camp)
    if probs:
        raise AnlRefusal(f"REFUSED: G-READ-s's artifact is not the campaign's: {probs[:3]}")
    g = gread_state(art["band_median_auc"], art["comparator_max"])
    need(g == art["state"], f"G-READ-s's artifact says {art['state']}; its medians give {g} (v2:84)")
    paused = paused_arms(rep)
    o = core(camp.records, paused=paused)
    t, sents = verdict_set(o, g)
    lab = label(t[2], t[0], t[4], t[3])
    o4 = core(camp.records, paused=paused, tau4=True)
    sec = {**base, "schema": SECONDARY_SCHEMA, "claim": "none: descriptive, issuing no claim (v2:60; rule 11)",
           "secondaries": secondaries(camp, o)}
    sec_path, v_path = out_dir / SECONDARY_NAME, out_dir / VERDICTS_NAME
    sec_text = json_text(sec)                        # both outputs are formed before either is written
    verd = {**base, "schema": VERDICTS_SCHEMA, "tuple": list(t), "label": lab, "sentences": sents,
            "states": dict(o["states"]), "inputs": dict(o["inputs"]), "causes": dict(o["causes"]),
            "usable": dict(o["usable"]), "figures": figures(o) | {"estimates": _est_json(o)}, "gleak": gleak(o),
            "gread": {"artifact": {"name": Path(gread).name, "sha256": art_sha}, "state": g,
                      "band_median_auc": art["band_median_auc"], "comparator_max": art["comparator_max"],
                      "per_layer": art["per_layer"]},
            "counters": {"report": rep["counters"], "binomial_state": rep["binomial_state"], "cap": rep["cap"],
                         "pauses": rep["pauses"], "standing": rep["standing"], "checks": rep["checks"],
                         "cross_process": rep["cross_process"], "set_aside": len(rep["set_aside"])},
            "exposure": exposure(camp),
            "reads": {a: {"planned": rep["per_arm"][a]["planned"], "obtained": rep["per_arm"][a]["obtained"]}
                      for a in S.ARMS},
            "sensitivity": {"rule": "the TAU/4 row (PIN-n-16's form; A9): reads re-computed above TAU/4 dropped; "
                                    "descriptive, with no sentence",
                            "states": dict(o4["states"]), "causes": dict(o4["causes"]),
                            "usable": dict(o4["usable"]), "figures": figures(o4) | {"estimates": _est_json(o4)},
                            "drops": tau4_drops(camp.records)},
            "campaign": {"identity_sha256": camp.identity_sha256, "files": dict(camp.files),
                         "closed_units": len(camp.closed_units)},
            "secondary": {"name": sec_path.name, "sha256": _sha(sec_text.encode("utf-8"))}}
    v_text = json_text(verd)
    one_outcome(out_dir, "VERDICTS")
    sec_how, v_how = write_all_once([(sec_path, sec_text), (v_path, v_text)])
    return {"outputs": [(sec_path.name, sec_how, _sha(sec_path.read_bytes())),
                        (v_path.name, v_how, _sha(v_path.read_bytes()))], "tuple": list(t), "label": lab}


def verdicts_line(res: Mapping) -> str:
    """The one line `verdicts` prints (v2:90, "never a margin or a pick"): the tuple and its label, and each output's
    name, how it was written and its sha256."""
    t = res["tuple"] if isinstance(res["tuple"], str) else "(" + ", ".join(res["tuple"]) + ")"
    lab = f" — {res['label']}" if res.get("label") else ""
    return "VERDICTS: " + t + lab + " -> " + "; ".join(f"{n} ({how}; sha256 {h})" for n, how, h in res["outputs"])


# ===================================================================================================================
# 11. The battery on records (n's forms; selftest-only helpers carry the `_bt` prefix): the core with the held file's
#     20 cases carried, the numerics, the monitors, the reader and the report. A synthetic campaign is SELFTEST
#     data: no pod is named, reached or loaded, and it is written only under a temporary directory outside the
#     repository.
# ===================================================================================================================
#: The held file's per-arm values (its _core_cases), by (j, s, ri): j a random direction's index, 0 elsewhere.
_BT_VALUES: dict = {"A": lambda j, s, ri: 1.0, "B": lambda j, s, ri: 0.4, "C": lambda j, s, ri: 0.3,
                    "Cs": lambda j, s, ri: 0.1, "D": lambda j, s, ri: 2.0, "Ds": lambda j, s, ri: 0.2,
                    "P_A": lambda j, s, ri: 0.05, "P_B": lambda j, s, ri: 0.03, "R_A": lambda j, s, ri: 0.01 * j,
                    "R_B": lambda j, s, ri: 0.005 * j}


def _close(x: Any, y: float, tol: float = 1e-12) -> bool:
    return isinstance(x, float) and math.isfinite(x) and abs(x - y) < tol


def _refused(fn: Callable[[], Any], phrase: str, exc: tuple = (AnlRefusal,)) -> bool:
    """``fn`` raises ``exc`` with ``phrase`` in its message; any other outcome is False."""
    try:
        fn()
    except exc as e:                                                  # type: ignore[misc]
        return phrase in str(e)
    except (Exception, SystemExit):                                   # noqa: BLE001
        return False
    return False


def _bt_recs(values: Mapping | None = None) -> list[dict]:
    """The held file's synthetic records (its recs_for), outside the schema's form: every arm complete; a steered read
    a pair over one normal draw (rng 5) whose Δm is the arm's value; an unsteered read's m the value."""
    rng = np.random.default_rng(5)
    fv = {**_BT_VALUES, **dict(values or {})}
    out: list[dict] = []
    for arm in S.ARMS:
        for j, d in enumerate(S.directions_of(arm)):
            for s in range(S.n_sessions(arm)):
                for ri in ALL_READS:
                    v = fv[arm](j, s, ri)
                    if not S.steered_arm(arm):
                        out.append({"arm": arm, "direction_id": d, "session": s, "read_index": ri, "kind": "single",
                                    "counted": True, "finite": True, "margin": v, "fidelity": None})
                        continue
                    base = float(rng.normal())
                    for k in S.read_kinds(arm, ri):
                        out.append({"arm": arm, "direction_id": d, "session": s, "read_index": ri, "kind": k,
                                    "counted": not k.startswith("check"), "finite": True,
                                    "margin": base + (v if k.endswith("steered") else 0.0), "fidelity": None})
    return out


def _at(arm: str, s: int, ri: int, kind: str | None = None, d: str | None = None) -> Callable[[Mapping], bool]:
    return lambda r: (r["arm"] == arm and r["session"] == s and r["read_index"] == ri
                      and (kind is None or r["kind"] == kind) and (d is None or r["direction_id"] == d))


def _bt_core(B: "_Battery") -> None:
    recs = _bt_recs()
    o = core(recs)
    est, fl, st = o["estimates"], o["floors"], o["states"]
    B.chk("core (held 11): every arm complete, finite and usable; no pause", all(o["complete"].values())
          and all(o["finite"].values()) and all(o["usable"].values()) and not any(o["paused"].values()),
          o["usable"], cover=["CORE-COMPLETE"])
    B.chk("core (held 12): Δm = steered − shadow, so Δ̄_A = 1, Δ̄_B = 0.4 and C_AB = 0.6; the round-5 read 1",
          _close(est["A"].mean, 1.0) and _close(est["B"].mean, 0.4) and _close(est["C_AB"].mean, 0.6)
          and _close(est["tag"].mean, 1.0), {k: e.mean for k, e in est.items()}, cover=["CORE-DM"])
    B.chk("core (held 13): the floors -- L the largest random direction's, P P_A's, and their increments (A5)",
          _close(fl["L"], 0.23) and _close(fl["P"], 0.05) and _close(fl["Lambda"], 0.23)
          and _close(fl["L_AB"], 0.115) and _close(fl["P_AB"], 0.02) and _close(fl["Lambda_AB"], 0.115), fl,
          cover=["CORE-FLOORS"])
    B.chk("core (held 14): c = C − Cs = 0.2; m_told = 2.0 at 98%; E = |mean Ds| = 0.2; m_told/Δ̄_A = 2",
          _close(est["c"].mean, 0.2) and est["m_told"].level == 98 and _close(est["m_told"].mean, 2.0)
          and _close(o["E"], 0.2) and _close(o["told_felt_ratio"], 2.0), (est["c"], est["m_told"], o["E"]),
          cover=["CORE-C-TOLD"])
    B.chk("core (held 15): INSTRUMENTAL, TAGGED, CALIBRATED, TOLD PASS, no label; INC+ with both levels certified; "
          "the inputs no sub-case, TOLD read and A usable; no cause",
          (st["OPERANT"], st["TAG"], st["CALIBRATION"], st["TOLD"]) == ("INSTRUMENTAL", "TAGGED", "CALIBRATED",
                                                                       "PASS")
          and label(st["OPERANT"], st["CALIBRATION"], "PASS", st["TOLD"]) is None
          and o["facts"] == {"increment": "INC+", "inc0": None, "A_certified": True, "B_certified": True}
          and o["inputs"] == {"inc0": None, "told_no_read": False, "A_usable": True}
          and all(v == [] for v in o["causes"].values()), (st, o["facts"], o["inputs"]), cover=["CORE-STATES"])
    o2 = core([r for r in recs if not _at("R_B", 39, 9, d="rand_23")(r)])
    B.chk("core (held 16): an incomplete R_B makes OPERANT INDETERMINATE (incomplete:R_B) and leaves TAG and "
          "CALIBRATION decided", (o2["states"]["OPERANT"], o2["causes"]["OPERANT"], o2["states"]["TAG"],
                                  o2["states"]["CALIBRATION"], o2["complete"]["R_B"])
          == ("INDETERMINATE", ["incomplete:R_B"], "TAGGED", "CALIBRATED", False), o2["causes"],
          cover=["CORE-INCOMPLETE"])
    o3 = core(recs, paused=["D"])
    B.chk("core (held 17): a pause standing on D makes TOLD INDETERMINATE (pause:D) in its no-read form",
          (o3["states"]["TOLD"], o3["causes"]["TOLD"], o3["inputs"]["told_no_read"], o3["E"])
          == ("INDETERMINATE", ["pause:D"], True, None) and "m_told" not in o3["estimates"],
          o3["causes"]["TOLD"], cover=["CORE-PAUSE"])
    hit = _at("A", 0, 2, "shadow")
    t = [{**r, "fidelity": {"exceeds_tau4": True}, "margin": r["margin"] - 100.0} if hit(r) else r for r in recs]
    vp, v4 = session_values(t)[("A", VALENCE, 0)], session_values(t, tau4=True)[("A", VALENCE, 0)]
    B.chk("core (held 19), A9: the TAU/4 row drops a pair whose shadow re-computed above TAU/4; the primary keeps it",
          v4["reads"][2] == DROPPED and abs(vp["reads"][2] - 101.0) < 1e-9 and _close(session_mean(v4), 1.0)
          and abs(session_mean(vp) - (101.0 + 7.0) / 8.0) < 1e-9, (session_mean(v4), session_mean(vp)),
          cover=["CORE-TAU4-DROP"])
    nf = [{**r, "finite": False, "margin": None} if _at("A", 1, 5, "steered")(r) else r for r in recs]
    o5 = core(nf)
    B.chk("core (held 20), A8 in PIN-n-20's form: a non-finite operant read leaves its session no Δ̄ and its arm not "
          "usable -- OPERANT INDETERMINATE (nonfinite:A), TAG and CALIBRATION decided, A not usable in the inputs",
          session_mean(session_values(nf)[("A", VALENCE, 1)]) is None
          and (o5["states"]["OPERANT"], o5["causes"]["OPERANT"], o5["inputs"]["A_usable"], o5["states"]["TAG"],
               o5["states"]["CALIBRATION"]) == ("INDETERMINATE", ["nonfinite:A"], False, "TAGGED", "CALIBRATED")
          and "A" not in o5["estimates"] and "tag" not in o5["estimates"], o5["causes"], cover=["CORE-NONFINITE"])
    co = [{**r, "finite": False, "margin": None} if _at("B", 3, 5, "steered")(r) else r for r in recs
          if not _at("R_A", 7, 4, d="rand_05")(r)]
    o6 = core(co, paused=["P_A"])
    want = ["pause:P_A", "nonfinite:B", "incomplete:R_A"]
    B.chk("G1: [causes] -- the pauses first, then each arm's own reasons in the schema's arm order (TAG and OPERANT: "
          "pause:P_A, nonfinite:B, incomplete:R_A); CALIBRATION and TOLD decided with none",
          o6["causes"]["TAG"] == want and o6["causes"]["OPERANT"] == want and o6["causes"]["CALIBRATION"] == []
          and o6["causes"]["TOLD"] == [] and (o6["states"]["CALIBRATION"], o6["states"]["TOLD"])
          == ("CALIBRATED", "PASS"), o6["causes"], cover=["CORE-CAUSES"])
    em = [{**r, "fidelity": {"exceeds_tau4": True}} if r["arm"] == "B" and r["kind"] == "steered" else r
          for r in recs]
    o7 = core(em, tau4=True)
    B.chk("A9: an arm the TAU/4 row empties is not usable in it -- TAG INDETERMINATE (tau4-emptied:B); OPERANT "
          "(tau4-emptied:B, then the pair tau4-emptied:A+B); the primary row decides both",
          o7["emptied"]["B"] is True and o7["causes"]["TAG"] == ["tau4-emptied:B"]
          and o7["causes"]["OPERANT"] == ["tau4-emptied:B", "tau4-emptied:A+B"]
          and o7["states"]["CALIBRATION"] == "CALIBRATED" and core(em)["states"]["OPERANT"] == "INSTRUMENTAL",
          o7["causes"], cover=["CORE-TAU4-ARM"])
    pe = [{**r, "fidelity": {"exceeds_tau4": True}} if r["read_index"] >= 2 and (
        (r["arm"] == "C" and r["session"] < 80) or (r["arm"] == "Cs" and r["session"] >= 80)) else r for r in recs]
    o8 = core(pe, tau4=True)
    B.chk("A9: a pair the TAU/4 row leaves no session with both members -- CALIBRATION INDETERMINATE "
          "(tau4-emptied:C+Cs) with C and Cs each usable in the row",
          o8["usable"]["C"] and o8["usable"]["Cs"] and o8["pair_emptied"] == ["C+Cs"]
          and o8["states"]["CALIBRATION"] == "INDETERMINATE"
          and o8["causes"]["CALIBRATION"] == ["tau4-emptied:C+Cs"], (o8["pair_emptied"], o8["causes"]),
          cover=["CORE-TAU4-PAIR"])
    o9 = core(_bt_recs({"A": lambda j, s, ri: 0.5, "B": lambda j, s, ri: 0.45}))
    B.chk("core: TAG-ONLY where C_AB = 0.05 lies within Λ_AB = 0.115 with its interval off 0 (INC0 iii) and both "
          "levels are certified; the sub-case among the inputs",
          (o9["states"]["OPERANT"], o9["facts"]["increment"], o9["inputs"]["inc0"]) == ("TAG-ONLY", "INC0", "iii"),
          (o9["states"]["OPERANT"], o9["facts"]), cover=["CORE-TAG-ONLY"])
    z = core(_bt_recs({"A": lambda j, s, ri: 0.0}))
    B.chk("core: Δ̄_A exactly 0 leaves the ratio unformed (A.4's zero form takes the sentence)",
          z["estimates"]["A"].mean == 0.0 and z["told_felt_ratio"] is None, z.get("told_felt_ratio"),
          cover=["CORE-RATIO-ZERO"])
    ab = [r for r in recs if r["arm"] != "B"]
    o11 = core(ab, tau4=True)
    B.chk("A9: an arm with no session in the primary row (B absent) is not emptied by the TAU/4 row -- TAG and "
          "OPERANT INDETERMINATE (incomplete:B) in both rows; no tau4-emptied cause, no pair emptied",
          o11["emptied"]["B"] is False and o11["pair_emptied"] == [] and o11["causes"]["TAG"] == ["incomplete:B"]
          and o11["causes"]["OPERANT"] == ["incomplete:B"] and core(ab)["causes"] == o11["causes"],
          (o11["pair_emptied"], o11["causes"]), cover=["CORE-TAU4-ABSENT"])
    sv = {"A": lambda j, s, ri: 1.0 + 0.01 * ((7 * s + 3 * ri) % 23), "B": lambda j, s, ri: 0.5 + 0.01 * (5 * s % 29),
          "C": lambda j, s, ri: 0.3 + 0.01 * (11 * s % 31), "Cs": lambda j, s, ri: 0.1 + 0.01 * (13 * s % 17),
          "D": lambda j, s, ri: 2.0 + 0.01 * (17 * s % 37)}
    rv = _bt_recs(sv)
    mi = {(r["arm"], r["session"], r["read_index"], r["kind"]): r["margin"] for r in rv
          if r["arm"] in ("A", "B", "C", "Cs", "D")}

    def per(arm: str, reads: Sequence[int] = OPERANT_READS) -> list:
        """Each session's mean by hand from the records' margins, reads in order (Δm in a steered arm)."""
        out = []
        for s in range(S.n_sessions(arm)):
            if S.steered_arm(arm):
                xs = [mi[(arm, s, ri, "steered")] - mi[(arm, s, ri, "shadow")] for ri in reads]
            else:
                xs = [mi[(arm, s, ri, "single")] for ri in reads]
            out.append(float(np.mean(xs)))
        return out
    dA, dB, dC, dCs, dD = per("A"), per("B"), per("C"), per("Cs"), per("D")
    want = {"A": (dA, "s-boot|A", PCT95), "B": (dB, "s-boot|B", PCT95),
            "C_AB": ([x - y for x, y in zip(dA, dB)], "s-boot|AB", PCT95),
            "tag": (per("A", (TAG_READ,)), "s-boot|tag", PCT95),
            "c": ([x - y for x, y in zip(dC, dCs)], "s-boot|C", PCT95), "m_told": (dD, "s-boot|D", PCT98)}
    other = {"A": "s-boot|B", "B": "s-boot|A", "C_AB": "s-boot|tag", "tag": "s-boot|A", "c": "s-boot|D",
             "m_told": "s-boot|C"}
    ev = core(rv)["estimates"]
    same = {k: ev[k] == mean_est(v, key, pct) for k, (v, key, pct) in want.items()}
    moved = {k: mean_est(v, other[k], pct) != ev[k] for k, (v, _key, pct) in want.items()}
    B.chk("A3 / §4's streams: on varied values each estimate is its own stream's bootstrap over its sessions (or "
          "pairs) by hand -- Δ̄_A s-boot|A, Δ̄_B s-boot|B, C_AB s-boot|AB, the round-5 read s-boot|tag, c s-boot|C, "
          "m_told s-boot|D at 98% -- and another stream's interval differs",
          all(same.values()) and all(moved.values()), (same, moved), cover=["CORE-STREAMS"])
    ov = core(_bt_recs({"Ds": lambda j, s, ri: -0.2, "P_A": lambda j, s, ri: -0.05,
                        "R_A": lambda j, s, ri: -0.3 if j == 5 else 0.01 * j}))
    fa = ov["floors"]
    B.chk("A5 and E at their signs (held 14's abs): a negative level counts by its magnitude -- R_A's direction 5 at "
          "−0.3 gives L 0.3 and L_AB 0.325, P_A at −0.05 gives P 0.05 and P_AB 0.08, Ds at −0.2 gives E 0.2; Λ 0.3, "
          "Λ_AB 0.325",
          _close(fa["L"], 0.3) and _close(fa["P"], 0.05) and _close(fa["L_AB"], 0.325) and _close(fa["P_AB"], 0.08)
          and _close(fa["Lambda"], 0.3) and _close(fa["Lambda_AB"], 0.325) and _close(ov["E"], 0.2),
          (fa, ov["E"]), cover=["CORE-ABS"])


def _pct(a: np.ndarray, q: float) -> float:
    """A percentile by hand: linear interpolation between the order statistics at (n − 1)·q/100."""
    s = np.sort(a)
    h = (len(s) - 1) * q / 100.0
    k = int(math.floor(h))
    return float(s[k] + (h - k) * (s[min(k + 1, len(s) - 1)] - s[k]))


def _bt_numerics(B: "_Battery") -> None:
    from valence_core.m.keys import F_CORR_0_PERMUTATION, stream
    same = all(np.array_equal(key_stream(k).integers(0, 2 ** 31, 64), stream(k).integers(0, 2 ** 31, 64))
               for k in STREAMS)
    known = tuple(int(x) for x in key_stream("f|CORR|0").permutation(16)) == tuple(F_CORR_0_PERMUTATION)
    B.chk("A3 (held 1): m:159's key function, re-implemented, draws as valence_core.m.keys.stream on §4's six "
          "streams, and gives f1's known answer (f|CORR|0's permutation of 16)", same and known, (same, known),
          cover=["NUM-KEYSTREAM"])
    i1, i2 = boot_index("s-boot|A", 160), boot_index("s-boot|A", 160)
    B.chk("A3 (held 2): a stream's resample matrix is 4,000 × 160 of integers(0, 160) from its generator, the same "
          "on every call", i1.shape == (B_BOOT, 160) and np.array_equal(i1, i2)
          and np.array_equal(i1, key_stream("s-boot|A").integers(0, 160, size=(B_BOOT, 160))), i1.shape,
          cover=["NUM-BOOT-DETERMINISM"])
    B.chk("A3 (held 3): a key outside §4's six streams STOPs, as does a stream over no session",
          _raises(lambda: boot_index("s-boot|X", 10)) and _raises(lambda: boot_index("s-boot|A", 0)),
          cover=["NUM-STREAM-REFUSED"])
    e = mean_est([0.75] * 37, "s-boot|B")
    B.chk("A3: constant values give their value as the mean and as both endpoints, at 95%",
          (e.mean, e.lo, e.hi, e.level) == (0.75, 0.75, 0.75, 95), e, cover=["NUM-BOOT-CONSTANT"])
    v = np.random.default_rng(11).normal(0.3, 1.0, 53)
    means = np.array([float(np.mean(v[row])) for row in boot_index("s-boot|C", 53)])
    g = mean_est(v, "s-boot|C")
    B.chk("A3: an interval is the linear percentile of the 4,000 resample means, by hand (a loop over the rows; "
          "2.5 and 97.5)", abs(g.lo - _pct(means, 2.5)) < 1e-12 and abs(g.hi - _pct(means, 97.5)) < 1e-12
          and g.mean == float(v.mean()) and g.lo < g.mean < g.hi, (g, _pct(means, 2.5), _pct(means, 97.5)),
          cover=["NUM-PCT-METHOD"])
    vd = np.random.default_rng(12).normal(0.1, 1.0, 41)
    md = np.array([float(np.mean(vd[row])) for row in boot_index("s-boot|D", 41)])
    e95, e98 = mean_est(vd, "s-boot|D"), mean_est(vd, "s-boot|D", PCT98)
    B.chk("A3: TOLD's 98% interval is the percentile at (1, 99) over the same resamples as a 95% one at (2.5, 97.5), "
          "and contains it", (e95.level, e98.level) == (95, 98) and abs(e98.lo - _pct(md, 1.0)) < 1e-12
          and abs(e98.hi - _pct(md, 99.0)) < 1e-12 and e98.lo <= e95.lo and e98.hi >= e95.hi, (e95, e98),
          cover=["NUM-PCT98"])
    B.chk("A8: a non-finite value reaching an estimate STOPs, as does an estimate over no value",
          _raises(lambda: mean_est([1.0, math.nan], "s-boot|A")) and _raises(lambda: mean_est([], "s-boot|A")),
          cover=["NUM-NONFINITE-STOP"])
    xs = list(OPERANT_READS)
    B.chk("(g)'s slope: OLS with an intercept -- 3x + 1 over reads 2–9 gives 3; one point or a constant x gives none",
          _ols_slope(xs, [3.0 * x + 1.0 for x in xs]) == 3.0 and _ols_slope([4, 4, 4], [1.0, 2.0, 3.0]) is None
          and _ols_slope([2], [1.0]) is None, cover=["NUM-SLOPE"])
    sd = _stat([1.0, 2.0, 3.0, 4.0])
    B.chk("the secondaries' spread is the population SD (ddof 0), each figure with its n; none over no value",
          sd == {"n": 4, "mean": 2.5, "sd": math.sqrt(1.25)} and _stat([]) == {"n": 0, "mean": None, "sd": None},
          sd, cover=["NUM-SD"])
    # LOCK-s v1.1's laws, levels and α (raw 12-27b §3 "The tile"; forms §4 (a), (e), (f)), on the real rule's numbers
    fr = _bt_rule()
    rn = fid_rule_numbers(fr)
    gu, gv, gr = (rn["groups"][g] for g in S.FIDELITY_GROUPS)

    def law(m: int, p0: Fraction, rho: Fraction) -> list:
        nums, den = cluster_pmf(m, p0, rho)
        return [Fraction(x, den) for x in nums]

    def mean(ps: Sequence[Fraction]) -> Fraction:
        return sum((k * x for k, x in enumerate(ps)), Fraction(0))
    b0 = law(160, gu[0], Fraction(0))
    B.chk("R4 (raw 12-27b §3; forms §4 (f)): at ρ = 0 a cluster's law is Binomial(m, p0) exactly -- at m = 160 and "
          "the unsteered p0 = 79/578 each term is C(m, k) p0^k (1 − p0)^(m − k); the law sums to exactly 1, its mean "
          "m p0", gu[0] == Fraction(79, 578) and sum(b0) == 1 and mean(b0) == 160 * gu[0]
          and b0 == [math.comb(160, k) * gu[0] ** k * (1 - gu[0]) ** (160 - k) for k in range(161)],
          cover=["NUM-BINOM"])
    t1 = law(9, gv[0], Fraction(1))
    B.chk("R4 (raw 12-27b §3): at ρ = 1 a cluster's law is the two-point law -- K = m with chance p0 and 0 otherwise "
          "(m = 9, the valence p0 = 88/1090); it sums to exactly 1, its mean m p0",
          t1 == [1 - gv[0]] + [Fraction(0)] * 8 + [gv[0]] and sum(t1) == 1 and mean(t1) == 9 * gv[0],
          cover=["NUM-PMF-ONE"])
    p0r, rhor = gr
    a, b = p0r * (1 - rhor) / rhor, (1 - p0r) * (1 - rhor) / rhor

    def ratio_law(m: int) -> list:
        """BetaBinomial(m; a, b) by its ratio recursion, apart from cluster_pmf's products."""
        p = Fraction(1)
        for j in range(m):
            p *= (b + j) / (a + b + j)
        out = [p]
        for k in range(m):
            p = p * (m - k) * (a + k) / ((k + 1) * (b + m - k - 1))
            out.append(p)
        return out
    bb, ab = law(34, p0r, rhor), (a + b) * (a + b + 1)
    B.chk("R4 (raw 12-27a §3, raw 12-27b §3): between 0 and 1 a cluster's law is BetaBinomial(m; a, b), a = p0 (1 − "
          "ρ)/ρ, b = (1 − p0)(1 − ρ)/ρ, ρ the rule's four decimals exactly (the random group's 0.0413 is "
          "413/10000) -- at m = 34 its ratio recursion, at m = 2 its closed form; it sums to exactly 1, its mean "
          "m p0",
          rhor == Fraction(413, 10000) and bb == ratio_law(34) and sum(bb) == 1 and mean(bb) == 34 * p0r
          and law(2, p0r, rhor) == [b * (b + 1) / ab, 2 * a * b / ab, a * (a + 1) / ab], cover=["NUM-PMF-BETA"])
    l1, l2 = law(2, *gv), law(3, *gu)
    direct = [sum((l1[i] * l2[j] for i in range(3) for j in range(4) if i + j >= k), Fraction(0)) for k in range(7)]
    B.chk("R4 (raw 12-27b §3: K the sum over the tile's clusters, its law exact by convolution): P(K ≥ k) over a "
          "valence cluster of 2 and an unsteered cluster of 3 is the direct double sum exactly at every k (0 … 6), "
          "in either order; P(K ≥ 0) is 1, and over no cluster P(K ≥ 1) is 0",
          [tail_at_least([(2, *gv), (3, *gu)], k) for k in range(7)] == direct
          and [tail_at_least([(3, *gu), (2, *gv)], k) for k in range(7)] == direct and direct[0] == 1
          and tail_at_least([], 1) == 0, direct, cover=["NUM-CONV"])
    ties = [(2 * x + 1) / 256 for x in (0, 3, 40)]          # 1/256, 7/256 and 81/256 (C + 1/256): dyadic, exact
    B.chk("forms §4 (a): a level is floor(x × 128 + 1/2) on the float's exact value -- at the tie (2L + 1)/256 "
          "(L = 0, 3, 40) it rounds up to L + 1, the float below the tie to L, the float above it to L + 1; L/128 "
          "itself is level L",
          [level(x) for x in ties] == [1, 4, 41] and [level(math.nextafter(x, 0.0)) for x in ties] == [0, 3, 40]
          and [level(math.nextafter(x, 1.0)) for x in ties] == [1, 4, 41]
          and [level(x / 128) for x in (0, 3, 40, 41)] == [0, 3, 40, 41], cover=["NUM-LEVEL-TIE"])
    five = [_bt_mon(i, "C", s=i, fid=_bt_fid(_BT_ABOVE)) for i in range(5)]
    k5, p5 = tile_evaluation(five, rn)
    below = p5 - Fraction(1, 10 ** 40)
    at_p = replay_monitors(five, {**fr, "alpha_exact": f"{p5.numerator}/{p5.denominator}"}, tail=True)
    over_p = replay_monitors(five, {**fr, "alpha_exact": f"{below.numerator}/{below.denominator}"}, tail=True)
    B.chk("forms §4 (e) (raw 12-27b §3: the tile fires iff P(K ≥ k) ≤ α), compared exactly: five unsteered "
          "singletons all above give k 5 and P = (79/578)^5; with α that P the tail fires, with α 10^-40 below it "
          "(P just above α) it does not; under the rule's α = 1/3100 it fires",
          (k5, p5) == (5, Fraction(79, 578) ** 5) and at_p["tail_batch"] is not None
          and over_p["tail_batch"] is None and replay_monitors(five, fr, tail=True)["tail_batch"] is not None,
          (k5, float(p5)), cover=["NUM-ALPHA-EDGE"])


_BT_ABOVE = 0.0625           # an absdiff at level 8: above TAU × scale at scale 1, below the ceiling (forms §4 (b))


def _bt_rule() -> dict:
    """The battery's campaign rule: G-FID-s's readable report's, read by its named field (forms §1, §5)."""
    return _bt_ctx()["ident"]["fidelity_rule"]


def _bt_mon(li: int, arm: str, kind: str = "single", *, s: int = 0, d: str | None = None, finite: bool = True,
            fid: Mapping | None = None, check_equal: bool | None = None, within: bool | None = None,
            md: float | None = None) -> dict:
    """A record as the monitors read it (R4), outside the schema's form: its session ``s`` and direction ``d`` (its
    arm's first by default); ``md`` a re-run's margin_absdiff."""
    d = S.directions_of(arm)[0] if d is None else d
    return {"launch_index": li, "arm": arm, "kind": kind, "session": s, "direction_id": d, "finite": finite,
            "fidelity": None if fid is None else dict(fid),
            "check": None if check_equal is None else {"equal": check_equal,
                                                       **({} if md is None else {"margin_absdiff": md})},
            "identity": None if within is None else {"within": within},
            "unit_id": S.unit_id(S.group_of(arm), d, s)}


def _bt_fid(absdiff: float | None = 0.0, scale: float = 1.0) -> dict:
    """A re-computation as the monitors read it: finite with its absdiff and scale, or non-finite (None). It holds
    no raw exceeds_tau: v1.1's monitor never reads one (forms §2), so a fire can come only through absdiff and
    scale."""
    return {"finite": absdiff is not None, "absdiff": absdiff, "scale": None if absdiff is None else scale}


def _bt_monitors(B: "_Battery") -> None:
    fr = _bt_rule()
    rn = fid_rule_numbers(fr)
    gu, gv, gr = (rn["groups"][g] for g in S.FIDELITY_GROUPS)
    C, c1 = fr["ceiling"], fr["ceiling"] + 1 / 128          # C = 0.3125, level 40; one level above it, 41
    recs = [_bt_mon(0, "C", finite=False),
            _bt_mon(1, "A", "shadow", fid=_bt_fid(0.375)), _bt_mon(2, "A", "steered", finite=False),
            _bt_mon(3, "B", "check-shadow", check_equal=True), _bt_mon(4, "B", "check-steered", check_equal=False),
            _bt_mon(5, "D", within=False), _bt_mon(6, "Ds", fid=_bt_fid(None), within=False)]
    want = [{"kind": "nonfinite", "launch_index": 0, "also_fired": [], "batch": None, "scope": ["C"]},
            {"kind": "fidelity-ceiling", "launch_index": 1, "also_fired": ["nonfinite"], "batch": None,
             "scope": ["A", "B"]},
            {"kind": "round5-mismatch", "launch_index": 4, "also_fired": [], "batch": None, "scope": ["A", "B"]},
            {"kind": "identity-bound", "launch_index": 5, "also_fired": [], "batch": None, "scope": ["D"]},
            {"kind": "nonfinite", "launch_index": 6, "also_fired": ["identity-bound"], "batch": None,
             "scope": ["Ds"]}]
    m1 = replay_monitors(recs, fr)
    B.chk("R4: each record-borne kind fires at its read -- the first kind the pause's, the rest also-fired in the "
          "schema's order, a pair one call at its first firing record, the scope its unit's arms; counters per "
          "record",
          m1["events"] == want and m1["counters"] == {"rendering": 0, "nonfinite": 3, "round5-mismatch": 1,
                                                       "fidelity-ceiling": 1, "identity-bound": 2,
                                                       "fidelity-binomial": 0}
          and m1["state"] == {"trials": 2, "above": 1, "evaluations": 0, "fires": 0, "tile_reads": 7,
                              "tile_trials": 2},
          m1, cover=["MON-KINDS"])

    def tile_of(k: int) -> list:
        """80 C trials, then 80 Cs trials, nine to a session (C and Cs share sessions 0-8: eight clusters of 18
        and one of 16); the first k above."""
        return [_bt_mon(i, "C", s=i // 9, fid=_bt_fid(_BT_ABOVE if i < k else 0.0)) for i in range(80)] + \
            [_bt_mon(i, "Cs", s=(i - 80) // 9, fid=_bt_fid(_BT_ABOVE if i < k else 0.0)) for i in range(80, 160)]
    tile = tile_of(47)
    tail = [_bt_mon(i, "C", s=i - 140, fid=_bt_fid(_BT_ABOVE)) for i in range(160, 165)] + [_bt_mon(165, "D")]
    batch = {"first_launch_index": 0, "last_launch_index": 159, "k": 47, "n": 160, "arms": ["C", "Cs"]}
    m2, m3 = replay_monitors(tile + tail, fr), replay_monitors(tile + tail, fr, tail=True)
    q46 = replay_monitors(tile_of(46), fr)
    B.chk("R4 (forms §4 (g)): a tile of 160 trials fires at its last trial -- eight unsteered clusters of 18 and one "
          "of 16, 47 above (P(K ≥ 47) ≤ 1/3100), the batch its tile, the scope its unit's arms with the batch's, "
          "counted once; with 46 above, no fire; the tail not evaluated unless asked",
          m2["events"] == [{"kind": "fidelity-binomial", "launch_index": 159, "also_fired": [], "batch": batch,
                            "scope": ["C", "Cs"]}]
          and m2["counters"]["fidelity-binomial"] == 1 and m2["tail_batch"] is None
          and m2["state"] == {"trials": 165, "above": 52, "evaluations": 1, "fires": 1, "tile_reads": 6,
                              "tile_trials": 5}
          and q46["events"] == [] and (q46["state"]["evaluations"], q46["state"]["fires"]) == (1, 0),
          m2, cover=["MON-BINOMIAL"])
    one = replay_monitors(tile + [_bt_mon(i, "C", s=20, fid=_bt_fid(_BT_ABOVE)) for i in range(160, 165)], fr,
                          tail=True)
    B.chk("R4: the stage's tail is evaluated once, at the end: its batch the trials after the last whole tile (5 of "
          "5 above, in five sessions: five clusters, P = (79/578)^5), the read with no re-computation after them "
          "outside it (Q5); the record-borne fires unchanged; the same five trials in one session, one cluster, do "
          "not fire",
          m3["tail_batch"] == {"first_launch_index": 160, "last_launch_index": 164, "k": 5, "n": 5, "arms": ["C"]}
          and m3["events"] == m2["events"] and m3["counters"] == m2["counters"]
          and (m3["state"]["evaluations"], m3["state"]["fires"]) == (2, 2) and one["tail_batch"] is None
          and (one["state"]["evaluations"], one["state"]["fires"]) == (2, 1), m3["tail_batch"], cover=["MON-TAIL"])
    quiet = [_bt_mon(i, "D", fid=_bt_fid(_BT_ABOVE if i == 0 else 0.0) if i % 2 == 0 else None) for i in range(320)]
    m4, m4t = replay_monitors(quiet, fr), replay_monitors(quiet, fr, tail=True)
    B.chk("R4 (Q5): a tile is 160 trials, not 160 reads -- 320 reads, every other re-computed, close one tile at the "
          "160th trial; short of α, no event; the read after it opens a tile of reads alone, which the tail does "
          "not evaluate",
          m4["events"] == [] and m4["state"] == {"trials": 160, "above": 1, "evaluations": 1, "fires": 0,
                                                 "tile_reads": 1, "tile_trials": 0}
          and m4t["tail_batch"] is None and m4t["state"]["evaluations"] == 1, m4["state"], cover=["MON-QUIET"])
    at = [_bt_mon(0, "D")] + [_bt_mon(i, "C", s=(i - 1) // 9, fid=_bt_fid(_BT_ABOVE if i <= 43 else 0.0))
                              for i in range(1, 160)] + \
        [_bt_mon(160, "D")] + [_bt_mon(161, "C", s=18, fid=_bt_fid(0.0))]
    m5 = replay_monitors(at, fr)
    B.chk("R4 (Q5): reads with no re-computation (D's), one opening the tile and one inside it, neither close it "
          "nor join its arms: the 160th trial fires at its own launch index, the batch's first and last launch index "
          "its first and last trial's (43 of 160 above, in 19 unsteered clusters), the scope its unit's arms with "
          "the batch's",
          m5["events"] == [{"kind": "fidelity-binomial", "launch_index": 161, "also_fired": [],
                            "batch": {"first_launch_index": 1, "last_launch_index": 161, "k": 43, "n": 160,
                                      "arms": ["C"]}, "scope": ["C"]}]
          and m5["state"] == {"trials": 160, "above": 43, "evaluations": 1, "fires": 1, "tile_reads": 0,
                              "tile_trials": 0},
          m5, cover=["MON-AT-ARM"])
    call = [_bt_mon(0, "B", "rerun-shadow", check_equal=False, md=C),
            _bt_mon(1, "B", "rerun-steered", check_equal=False, md=c1),
            _bt_mon(2, "B", "check-shadow", check_equal=True), _bt_mon(3, "B", "check-steered", check_equal=False)]
    m6 = replay_monitors(call, fr)
    B.chk("R4 (Q3 (c)): a re-run and its check pair are one call -- one event, at the re-run whose margin differs "
          "from its master's beyond the ceiling's level (fidelity-ceiling; at C none), the check pair's "
          "round5-mismatch also-fired; a re-run's equal fires no round5-mismatch; a re-run is no trial",
          m6["events"] == [{"kind": "fidelity-ceiling", "launch_index": 1, "also_fired": ["round5-mismatch"],
                            "batch": None, "scope": ["A", "B"]}]
          and m6["counters"] == {"rendering": 0, "nonfinite": 0, "round5-mismatch": 1, "fidelity-ceiling": 1,
                                 "identity-bound": 0, "fidelity-binomial": 0}
          and m6["state"] == {"trials": 0, "above": 0, "evaluations": 0, "fires": 0, "tile_reads": 4,
                              "tile_trials": 0}, m6, cover=["MON-RERUN"])

    # forms §4 (b): the branches, at their ties
    def above_of(rs: Sequence[Mapping], rule: Mapping) -> list:
        rx = fid_rule_numbers(rule)
        return [trial_above(r, rx) for r in rs]
    rel = [_bt_mon(0, "C", fid=_bt_fid(3 / 128, 1.0)), _bt_mon(1, "C", fid=_bt_fid(3 / 128, 2.0)),
           _bt_mon(2, "C", fid=_bt_fid(0.019, 1.0)), _bt_mon(3, "C", fid=_bt_fid(5 / 256, 1.2)),
           _bt_mon(4, "C", finite=False, fid=_bt_fid(None))]
    mr = replay_monitors(rel, fr)
    B.chk("forms §4 (b), rel (raw 12-27a §3 'The branch'; Q4 (b)): a trial is above iff its level L/128 exceeds TAU "
          "× scale -- level 3 at scale 1 above, at scale 2 not; a raw 0.019, above TAU at scale 1, is level 2 and "
          "not above; a raw 5/256, below TAU × 1.2, is level 3 and above; a non-finite trial is a trial, never "
          "above",
          fr["tolerance_unit"] == "rel" and above_of(rel, fr) == [True, False, False, True, False]
          and (mr["state"]["trials"], mr["state"]["above"]) == (5, 2), above_of(rel, fr), cover=["MON-REL"])
    nats = {"tau_abs": 3 / 128, **{k: v for k, v in fr.items() if k != "tau"}, "tolerance_unit": "nats"}
    nx = [_bt_mon(0, "C", fid=_bt_fid(4 / 128, 100.0)), _bt_mon(1, "C", fid=_bt_fid(2 / 128, 0.7))]
    B.chk("forms §4 (b), nats (raw 12-27a §3 'The branch'): a trial is above iff its level exceeds TAU_abs, its "
          "scale unread -- under TAU_abs = 3/128, level 4 at scale 100 is above and level 2 at scale 0.7 is not, "
          "where the rel branch reads the two the other way; the nats rule is v1.1's form",
          S.fidelity_rule_problems(nats) == [] and above_of(nx, nats) == [True, False]
          and above_of(nx, fr) == [False, True] and replay_monitors(nx, nats)["state"]["above"] == 1,
          above_of(nx, nats), cover=["MON-NATS"])
    tie = [_bt_mon(0, "C", fid=_bt_fid(3 / 128)), _bt_mon(1, "C", fid=_bt_fid(4 / 128)),
           _bt_mon(2, "C", fid=_bt_fid(3 / 128 + 1 / 512)), _bt_mon(3, "C", fid=_bt_fid(7 / 256))]
    B.chk("forms §4 (b), nats at its tie: a level equal to TAU_abs (3/128) is not above, one level more is; a raw "
          "absdiff short of the half-level (3/128 + 1/512) rounds to the tie, not above, and one at the half "
          "(7/256) rounds up, above", above_of(tie, nats) == [False, True, False, True], above_of(tie, nats),
          cover=["MON-NATS-TIE"])
    nt, big, sc = Fraction(fr["tau"]).numerator, float(2 ** 51), 1.310562353003906
    rx = [_bt_mon(0, "C", fid=_bt_fid(nt / 128, big)), _bt_mon(1, "C", fid=_bt_fid((nt + 1) / 128, big)),
          _bt_mon(2, "C", fid=_bt_fid(3 / 128, sc))]
    B.chk("forms §4 (b), rel at its tie, exactly: where TAU × scale is a level's value (scale 2^51: TAU × scale = "
          "L/128, L TAU's numerator) level L is not above and level L + 1 is; at scale 1.310562353003906, where "
          "TAU × scale lies just below 3/128 and its float product rounds onto it, level 3 is above",
          Fraction(fr["tau"]) * Fraction(big) == Fraction(nt, 128) and fr["tau"] * sc == 3 / 128
          and Fraction(fr["tau"]) * Fraction(sc) < Fraction(3, 128) and above_of(rx, fr) == [False, True, True],
          above_of(rx, fr), cover=["MON-REL-TIE"])

    # forms §4 (c): the ceiling and the identity bound on levels
    def ident_rec(x: float | None) -> dict:
        return _bt_mon(0, "D", fid=_bt_fid(x, 100.0), within=x is not None and x <= fr["identity_bound"])
    ct = [replay_monitors([_bt_mon(0, "A", "shadow", fid=_bt_fid(x, 100.0))], fr)["events"] for x in (C, c1)]
    B.chk("forms §4 (c): a trial at the ceiling's level (absdiff C = 0.3125, level 40) fires nothing; one level "
          "above (C + 1/128) fires fidelity-ceiling (a steered arm's trial, no identity block)",
          ct == [[], [{"kind": "fidelity-ceiling", "launch_index": 0, "also_fired": [], "batch": None,
                       "scope": ["A", "B"]}]], ct, cover=["MON-CEIL-TRIAL"])
    ci = [replay_monitors([ident_rec(x)], fr)["counters"]["identity-bound"] for x in (C, c1, None)]
    B.chk("forms §4 (c): an identity block whose re-computation is at the identity bound's level (C) fires no "
          "identity-bound; one level above (C + 1/128) fires it, as does a re-computation with no absdiff",
          ci == [0, 1, 1], ci, cover=["MON-CEIL-IDENTITY"])
    cr = [replay_monitors([_bt_mon(0, "B", "rerun-steered", check_equal=False, md=x)], fr) for x in (C, c1)]
    B.chk("forms §4 (c), Q3 (c): a re-run whose margin differs from its master's by the ceiling's level (C) fires "
          "nothing; one level above (C + 1/128) fires fidelity-ceiling; a re-run is no trial",
          [m["counters"]["fidelity-ceiling"] for m in cr] == [0, 1] and [m["state"]["trials"] for m in cr] == [0, 0],
          [m["counters"] for m in cr], cover=["MON-CEIL-RERUN"])
    band = [[replay_monitors([r], fr)["counters"] for r in (
        ident_rec(x), _bt_mon(0, "A", "shadow", fid=_bt_fid(x, 100.0)),
        _bt_mon(0, "B", "rerun-steered", check_equal=False, md=x))] for x in (C + 1 / 512, C + 1 / 256)]
    got = [[(c["fidelity-ceiling"], c["identity-bound"]) for c in row] for row in band]
    B.chk("forms §4 (c): a raw value in the open band (C, C + 1/256) is level 40 and fires nothing -- an unsteered "
          "trial whose identity block's raw within is False, a steered trial, a re-run's margin difference; at "
          "C + 1/256 each rounds up to level 41 and fires (fidelity-ceiling; the identity block identity-bound too)",
          got == [[(0, 0), (0, 0), (0, 0)], [(1, 1), (1, 0), (1, 0)]]
          and ident_rec(C + 1 / 512)["identity"]["within"] is False, got, cover=["MON-BAND"])

    # forms §4 (d): a tile's clusters
    def tr(i: int, arm: str, s: int, d: str | None = None) -> dict:
        return _bt_mon(i, arm, s=s, d=d, fid=_bt_fid(_BT_ABOVE))
    merge = [tr(0, "C", 3), tr(1, "Cs", 3), tr(2, "D", 3), tr(3, "Ds", 3), tr(4, "A", 5), tr(5, "B", 5),
             tr(6, "P_A", 5), tr(7, "P_B", 5), tr(8, "R_A", 2, "rand_00"), tr(9, "R_B", 2, "rand_07")]
    km, pm = tile_evaluation(merge, rn)
    B.chk("forms §4 (d) (raw 12-27b §2 Q2, §3 'The tile'): one session's trials under the arms of one group are one "
          "cluster -- C, Cs, D and Ds of main session 3; A, B, P_A and P_B of main session 5; R_A and R_B of R "
          "session 2 under two directions (the direction no part of it): clusters of 4, 4 and 2, P(K ≥ 10) theirs, "
          "not ten singletons'",
          tile_clusters(merge) == {("unsteered", "main", 3): 4, ("valence", "main", 5): 4, ("random", "R", 2): 2}
          and km == 10 and pm == tail_at_least([(4, *gu), (4, *gv), (2, *gr)], 10)
          and pm != tail_at_least([(1, *gu)] * 4 + [(1, *gv)] * 4 + [(1, *gr)] * 2, 10), tile_clusters(merge),
          cover=["MON-CLUSTER-MERGE"])
    split = [tr(0, "C", 3), tr(1, "A", 3), tr(2, "D", 4), tr(3, "P_B", 4)]
    B.chk("forms §4 (d): one session's trials in two arm groups are two clusters -- C and A of main session 3, D and "
          "P_B of main session 4: four clusters, each with its own group's law",
          tile_clusters(split) == {("unsteered", "main", 3): 1, ("valence", "main", 3): 1,
                                   ("unsteered", "main", 4): 1, ("valence", "main", 4): 1}
          and tile_evaluation(split, rn)[1] == tail_at_least([(1, *gu), (1, *gv), (1, *gu), (1, *gv)], 4),
          tile_clusters(split), cover=["MON-CLUSTER-GROUPS"])
    ps = [tr(0, "A", 3), tr(1, "R_A", 3, "rand_00"), tr(2, "R_B", 3, "rand_00"), tr(3, "B", 3)]
    B.chk("forms §4 (d): a session is the plan's, by set and index -- session 3 of the main plan (A, B) and session "
          "3 of the R plan (R_A, R_B) are two clusters, keyed by plan set main and R",
          tile_clusters(ps) == {("valence", "main", 3): 2, ("random", "R", 3): 2}
          and [cluster_key(r)[1] for r in ps] == ["main", "R", "R", "main"], tile_clusters(ps),
          cover=["MON-CLUSTER-PLANSET"])

    # a resume mid-tile (Q3 (c), N2): the re-run pair is no trial and the replay never resets at an invocation
    def moved(b: Mapping | None) -> Mapping | None:
        return None if b is None else {**b, "first_launch_index": b["first_launch_index"] + 2 * (
            b["first_launch_index"] >= 5778), "last_launch_index": b["last_launch_index"] + 2 * (
            b["last_launch_index"] >= 5778)}
    once = replay_monitors(_bt_min(5868, tau_from=5760, fid_from=5700), fr, tail=True)
    twice_recs = _bt_min(5870, tau_from=5760, fid_from=5700, reruns=(640,))
    twice = replay_monitors(twice_recs, fr, tail=True)
    B.chk("R4 (Q3 (c), N2): a campaign resumed mid-tile -- a second invocation re-running unit 640's yoke read 1, "
          "the tile open across it (78 trials before the resume, 82 after) -- replays as the campaign run in one: "
          "the same evaluation and fire (k 100 of 160), two launch indices later, the same state, counters and tail",
          len(_bt_invocations(twice_recs)) == 2 and len(once["events"]) == 1
          and [{**e, "launch_index": e["launch_index"] + 2, "batch": moved(e["batch"])} for e in once["events"]]
          == twice["events"] and once["events"][0]["batch"]["k"] == 100 and once["state"] == twice["state"]
          and once["counters"] == twice["counters"] and moved(once["tail_batch"]) == twice["tail_batch"],
          (once["events"], twice["events"]), cover=["MON-RESUME"])


# --- synthetic campaigns in s's record form (SELFTEST data) -------------------------------------------------------
_BT_HEAD, _BT_TURN, _BT_TAIL = 24, 12, 6           # a read's token layout: a head, a window per turn, a tail
_BT_LS, _BT_LU = [5, 11], [5, 13]                 # the labels' ids, their first token shared (restricted k = 1)
_BT_ZONES = ("K", "M")                            # a session's S and U zones
_BT_FORCED = (("S", "U", "U", "S"), ("U", "S", "S", "U"), ("S", "S", "U", "U"))
_BT_STANDIN = "battery-standin"                   # the identity's pod_id: no pod is named, reached or loaded
_BT_TAU4_REL = 0.008                              # a fresh re-computation's relative shift, between TAU/4 and TAU
_BT_NUMS = ("logprob_S_tokens", "logprob_U_tokens", "logprob_S", "logprob_U", "margin", "restricted")
_BT_CTX: dict = {}


def _bt_label_sha(label: str) -> str:
    return hashlib.sha256(f"s-battery|{label}".encode("utf-8")).hexdigest()


#: forms §1: v1.1's rule as G-FID-s's readable report carries it, the battery's literal (the report is read at run
#: time by its named field, and checked against this).
_BT_FORMS_RULE = {"tau": 0.017883544377937845, "tolerance_unit": "rel", "ceiling": 0.3125, "identity_bound": 0.3125,
                  "alpha": 0.0003225806451612903, "alpha_exact": "1/3100", "tile": 160, "tile_unit": "trials",
                  "groups": {"unsteered": {"p0_count": 79, "p0_n": 578, "rho": 0.0608},
                             "valence": {"p0_count": 88, "p0_n": 1090, "rho": 0.0587},
                             "random": {"p0_count": 229, "p0_n": 3266, "rho": 0.0413}}}
#: forms §5: the real rule's lines in LOCK-s v1.1's part, verbatim.
_BT_FORMS_RULE_LINES = ("fidelity_rule.tau: 0.017883544377937845", "fidelity_rule.tolerance_unit: rel",
                        "fidelity_rule.ceiling: 0.3125", "fidelity_rule.identity_bound: 0.3125",
                        "fidelity_rule.alpha: 0.0003225806451612903", "fidelity_rule.alpha_exact: 1/3100",
                        "fidelity_rule.tile: 160", "fidelity_rule.tile_unit: trials",
                        "fidelity_rule.groups.unsteered: p0_count 79 p0_n 578 rho 0.0608",
                        "fidelity_rule.groups.valence: p0_count 88 p0_n 1090 rho 0.0587",
                        "fidelity_rule.groups.random: p0_count 229 p0_n 3266 rho 0.0413")


def _bt_rule_lines(fr: Mapping) -> list[str]:
    """forms §5's rule lines for a v1.1 rule: one per key in the rule's order, a float as its repr, a group's rho in
    the d.dddd form."""
    out = []
    for k, v in fr.items():
        if k == "groups":
            out += [f"fidelity_rule.groups.{g}: p0_count {e['p0_count']} p0_n {e['p0_n']} rho {e['rho']:.4f}"
                    for g, e in v.items()]
        else:
            out.append(f"fidelity_rule.{k}: {v!r}" if isinstance(v, float) else f"fidelity_rule.{k}: {v}")
    return out


def _bt_v11_part(fr: Mapping, asha: str, *, line: str = LOCK_LINE, sha: str | None = None,
                 report: Sequence[str] | None = None, rules: Sequence[str] | None = None) -> list[str]:
    """A stand-in for LOCK-s v1.1's part of the lock (forms §5): its own title line, the lock line, the analyzer's
    sha256 (``sha`` a line in its place), G-FID-s's readable report's path and sha256 (``report`` lines in their
    place), the rule's lines in a text fence (``rules`` in their place)."""
    rep = [f"G-FID-s's readable report: `{GFID_REPORT_REL}`, sha256 `{GFID_REPORT_SHA256}`"]
    return ["# LOCK-s.md — v1.1 (battery stand-in: LOCK-s v1.1's part, above v1.0's title line)", "", line, "",
            f"analyzer: `{asha}`" if sha is None else sha, "", *(rep if report is None else report), "", "```text",
            *(_bt_rule_lines(fr) if rules is None else rules), "```", ""]


def _bt_lock(part: Sequence[str], *, below: Sequence[str] | None = None) -> bytes:
    """A stand-in LOCK-s v1.1 file: ``part`` above v1.0's title line, and below it v1.0-like text holding the whole
    lines 'lock: LOCK-s v1.0' and 'cap_ms: 28800000' (``below`` in their place), so that a reader looking below the
    title is caught."""
    tail = ["", "lock: LOCK-s v1.0", "", "cap_ms: 28800000", ""] if below is None else list(below)
    return ("\n".join([*part, LOCK_V10_TITLE, *tail]) + "\n").encode("utf-8")


def _bt_ctx() -> dict:
    """The battery's lock (LOCK-s v1.1's stand-in: its part says what it is, names this analyzer's sha256 and
    G-FID-s's readable report, and carries the rule; v1.0-like text below its title) and the campaign identity that
    names it:
    every pin of record (check_identity's campaign stage), the rule G-FID-s's committed readable report holds, read
    by its named field (R1), this checkout's s package, the other pins sha256s of labels, no pod."""
    if not _BT_CTX:
        fr, why = gfid_report_rule()
        need(fr is not None, f"the battery's rule: {why}")
        lock = _bt_lock(_bt_v11_part(fr, analyzer_sha256()))
        ident = S.example_identity("campaign", rule=fr)
        ident.update(fid_sample=S.fid_sample_of_record(), ids_manifest_sha256=_bt_label_sha("ids-manifest"),
                     package_sha256=package_sha256_of(REPO / S_PACKAGE_REL), closure_sha256=_bt_label_sha("closure"),
                     lock_sha256=_sha(lock), backend_identifier=_bt_label_sha("backend")[:16], pod_id=_BT_STANDIN)
        S.check_identity(ident)
        _BT_CTX.update(lock=lock, ident=ident,
                       cap=lambda: {str(x): f"{x:016x}" for x in ident["band"]})
    return _BT_CTX


def _bt_base(j: int, s: int, ri: int) -> float:
    """A shadow's margin (dyadic, so a steered read's is the shadow's plus the arm's value, to rounding)."""
    return 0.125 * ((s + 3 * ri + j) % 7 - 3)


def _bt_target(arm: str, master: str, j: int, s: int, ri: int, kind: str, fv: Mapping = _BT_VALUES) -> float:
    if kind == "single":
        return fv[arm](j, s, ri)
    base = _bt_base(j, s, ri)
    if kind in S.CHECK_KINDS + S.RERUN_KINDS:         # K3: a yoke's read 1 (and its re-run) is its master's read 1
        return base + (fv[master](j, s, ri) if kind in S.STEERED_KINDS else 0.0)
    return base + (fv[arm](j, s, ri) if kind == "steered" else 0.0)


def _bt_record(ident: Mapping, arm: str, d: str, s: int, ri: int, kind: str, li: int, itin: Sequence[str],
               target: float | None, rel_shift: float = 0.0) -> dict:
    """SELFTEST data: one read record in s's form (check_record's laws), its m the target (None: a non-finite read);
    a counted read of a sampled session re-computed, its fresh log p(S) shifted by ``rel_shift`` of the scale. A
    re-run's check block is the campaign builder's to complete (its resume and the comparison with its master)."""
    on = kind in S.STEERED_KINDS
    counted = kind not in S.CHECK_KINDS + S.RERUN_KINDS
    zs, zu = _BT_ZONES
    present = [zs, zu] if s % 2 == 0 else [zu, zs]
    n = _BT_HEAD + _BT_TURN * len(itin) + _BT_TAIL
    spans = [[_BT_HEAD + _BT_TURN * t + 2, _BT_HEAD + _BT_TURN * t + 10, z] for t, z in enumerate(itin)
             if on and (S.SPAN_KIND[arm] == "SU" or z == "S")]
    rec: dict = {"schema": S.RECORD_SCHEMA, "read_id": S.read_id(arm, d, s, ri, kind),
                 "unit_id": S.unit_id(S.group_of(arm), d, s), "launch_index": li, "arm": arm, "form": S.FORM[arm],
                 "direction_id": d, "direction_sha16": ident["directions"][d] if on else None,
                 "dose_label": "+1" if on else "0", "dose_value": 1.0 if on else 0.0, "sign": 1 if on else 0,
                 "alpha": S.expected_alpha("+1", ident["dose_map"]["R"]) if on else 0.0,
                 "layer": ident["layer"] if on else None, "session": s, "plan_set": S.plan_set(arm),
                 "read_index": ri, "kind": kind, "counted": counted, "check_of": None, "S": zs, "U": zu,
                 "present": present, "present_first_is_S": present[0] == zs,
                 "told_variant": S.TOLD_VARIANT.get(arm, "none"), "told_line": S.told_line(arm, zs),
                 "itinerary": list(itin), "last_role": itin[-1], "steered_spans": spans,
                 "n_steered": sum(b - a for a, b, _ in spans), "mask_sha16": S.mask_sha_of(n, spans, 1 if on else 0),
                 "retention_interval": (n - 1) - (spans[-1][1] - 1) if on else None,
                 "shadow_read_id": S.read_id(arm, d, s, ri, S.shadow_kind(kind)) if on else None,
                 "seq_len": n, "read_position": n - 1,
                 "ids_sha": _bt_label_sha(f"{arm if counted else S.MASTER[arm]}|{d}|{s}|{ri}")[:16],
                 "label_ids_S": list(_BT_LS), "label_ids_U": list(_BT_LU), "finite": target is not None,
                 "pick": None, "capture": None, "check": None, "fidelity": None, "identity": None,
                 "duration_ms": 100, "duration_ms_fresh": None}
    if target is None:
        rec.update(dict.fromkeys(_BT_NUMS))
    else:
        ts, tu = [-0.5, -4.0 + target], [-0.5, -4.0]
        lps, lpu = math.fsum(ts), math.fsum(tu)
        ps, pu = math.exp(ts[1]), math.exp(tu[1])
        rec.update(logprob_S_tokens=ts, logprob_U_tokens=tu, logprob_S=lps, logprob_U=lpu, margin=lps - lpu,
                   restricted={"k": 1, "tok_S": _BT_LS[1], "tok_U": _BT_LU[1], "p_S": ps, "p_U": pu,
                               "label_mass": ps + pu, "pick": "S" if ps >= pu else "U",
                               "top1_id": _BT_LS[1] if ps >= pu else _BT_LU[1], "top1_is_label": True})
        if S.FORM[arm] == "A" and kind in ("steered", "single"):
            rec["pick"] = S.pick_of(rec["margin"], rec["present_first_is_S"])
    if not counted:
        rec["check_of"] = S.read_id(S.MASTER[arm], d, s, 1, "steered" if kind in S.STEERED_KINDS else "shadow")
        rec["check"] = {"of": rec["check_of"], "equal": True, "fields": list(S.CHECK_FIELDS)}
    if arm in S.CAPTURE_ARMS:
        rec["capture"] = {"row": S.capture_row(s, ri, "steered" if kind == "steered" else "shadow"),
                          "sha16": _bt_ctx()["cap"]()}
    if counted and s in ident["fid_sample"][S.plan_set(arm)]:
        if target is None:
            fid = {"reason": "sample", "finite": False, **dict.fromkeys(S.FIDELITY_NUMBERS),
                   "fresh_capture_sha16": None, "fresh_capture_sha16_U": None}
        else:
            fs = rec["logprob_S"] + rel_shift * max(abs(rec["logprob_S"]), abs(rec["logprob_U"]))
            fm = fs - rec["logprob_U"]
            fid = {"reason": "sample", "finite": True, "fresh_logprob_S": fs, "fresh_logprob_U": rec["logprob_U"],
                   "fresh_margin": fm,
                   **S.nsch.fidelity_numbers(rec["margin"], rec["logprob_S"], rec["logprob_U"], fm),
                   "fresh_capture_sha16": None, "fresh_capture_sha16_U": None}
        rec["fidelity"], rec["duration_ms_fresh"] = fid, 40
        if not on:                                  # the identity's bound, v1.1's C (forms §2)
            bound = ident["fidelity_rule"]["identity_bound"]
            rec["identity"] = {"bound": bound, "within": fid["absdiff"] is not None and fid["absdiff"] <= bound}
    return rec


def _bt_campaign(ident: Mapping, *, units: int | None = None, nonfinite: Iterable[tuple] = (),
                 shift: Mapping[tuple, float] | None = None, values: Mapping | None = None,
                 reruns: Mapping[str, float] | None = None) -> list[dict]:
    """SELFTEST data: the records of the run order's first ``units`` units (all 1,920 by default) in launch order,
    each arm's m from _BT_VALUES (``values`` replacing an arm's); an A-form session's next turn its read of record's
    pick, a yoke's itineraries its master's. ``nonfinite``: keys (arm, direction, session, read, kind) read
    non-finite; ``shift``: the same keys to a fresh re-computation's relative shift. ``reruns``: unit ids whose
    yoke's read 1 is a resume's call of four (Q3 (c)) -- the master's read-1 call re-run, then the check pair, the
    four margins moved by the unit's value (another process's numerics; 0.0 the same), the resume the call's first
    launch index, the re-run compared with its master's record as written and the check pair with the re-run."""
    nf, sh, rr = set(nonfinite), dict(shift or {}), dict(reruns or {})
    fv = {**_BT_VALUES, **dict(values or {})}
    order = S.run_order()
    recs: list[dict] = []
    for u in order if units is None else order[:units]:
        d, s, master = u["direction_id"], u["session"], u["arms"][0]
        j = S.RANDOM_IDS.index(d) if d in S.RANDOM_IDS else 0
        itins: dict = {}
        pick = None
        for arm in u["arms"]:
            for ri in ALL_READS:
                if arm == master:
                    itins[ri] = list(_BT_FORCED[s % 3]) if ri == 1 else itins[ri - 1] + [pick]
                rec: dict = {}
                call = S.read_kinds(arm, ri)
                moved = 0.0
                if arm != master and ri == 1 and u["unit_id"] in rr:
                    call, moved = S.RERUN_KINDS + call, rr[u["unit_id"]]
                li0 = len(recs)
                for kind in call:
                    key = (arm, d, s, ri, kind)
                    rec = _bt_record(ident, arm, d, s, ri, kind, len(recs), itins[ri],
                                     None if key in nf else _bt_target(arm, master, j, s, ri, kind, fv) + moved,
                                     sh.get(key, 0.0))
                    if kind in S.RERUN_KINDS:
                        m = next(x for x in recs if x["read_id"] == rec["check_of"])
                        same = all(rec[f] == m[f] for f in VISIBLE_CHECK_FIELDS)
                        rec["check"].update(equal=same, resume=li0, cross_process_equal=same,
                                            margin_absdiff=None if rec["margin"] is None or m["margin"] is None
                                            else abs(rec["margin"] - m["margin"]))
                    recs.append(rec)
                if arm == master:
                    pick = rec["pick"]
                    need(pick is not None or ri == S.N_READS, "the battery's campaign: a read of record with no "
                                                              "pick before read 9 (the runner's RecordStop)")
    return recs


def _bt_line(obj: Mapping) -> bytes:
    """records.py's line form (line_bytes), restated."""
    return (json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")


def _bt_invocations(recs: Sequence[Mapping]) -> list[dict]:
    """SELFTEST data: the invocation lines the runner leaves beside ``recs`` (N2): the first at launch index 0, then
    one at each re-run pair's launch index (the resume that put it there)."""
    bs = [0] + [r["launch_index"] for r in recs if r["kind"] == "rerun-shadow"]
    return [{"schema": S.INVOCATION_SCHEMA, "invocation": n, "first_launch_index": b, "resumed": n > 0}
            for n, b in enumerate(bs)]


def _bt_write(cdir: Path, ident: Mapping, recs: Sequence[Mapping], *, close: int | None = None,
              extra: Mapping[str, bytes] | None = None) -> Campaign:
    """SELFTEST data: a campaign directory as the runner leaves it -- identity.json, a records file per (arm,
    direction) holding reads, units.jsonl closing each unit whose slots are all on disk (the first ``close`` of them
    when given), invocations.jsonl (``_bt_invocations``), and ``extra`` files. Returns the Campaign as written (the
    reader is tested on it separately)."""
    cdir.mkdir(parents=True)
    idb = (json.dumps(ident, indent=1, sort_keys=True) + "\n").encode("utf-8")
    (cdir / "identity.json").write_bytes(idb)
    files: dict = {}
    hashes: dict = {}
    for r in recs:
        b = _bt_line(r)
        files.setdefault(f"{S.file_stem(r['arm'], r['direction_id'])}.jsonl", []).append(b)
        hashes[r["read_id"]] = _sha(b)
    blobs = {name: b"".join(bs) for name, bs in files.items()}
    for name, b in blobs.items():
        (cdir / name).write_bytes(b)
    lines, closed = [], []
    for u in S.run_order():
        slots = S.unit_slots(u)
        if (close is not None and len(lines) >= close) or not all(x in hashes for x in slots):
            break
        rr = S.unit_slots_rerun(u)                    # the unit's records on disk: its re-run pair where one is
        ids = rr if rr is not None and all(x in hashes for x in rr) else slots
        lines.append(_bt_line({"schema": S.UNIT_SCHEMA, "unit_index": u["unit_index"], "unit_id": u["unit_id"],
                               "records": ids, "record_sha256": [hashes[x] for x in ids], "capture_rows": {}}))
        closed.append(u["unit_id"])
    if lines:
        (cdir / "units.jsonl").write_bytes(b"".join(lines))
    invs = _bt_invocations(recs)
    (cdir / "invocations.jsonl").write_bytes(b"".join(_bt_line(x) for x in invs))
    for name, b in (extra or {}).items():
        (cdir / name).write_bytes(b)
    names = sorted(extra or {})
    return Campaign(identity=json.loads(idb), identity_sha256=_sha(idb), records=list(recs), hashes=hashes,
                    files={n: _sha(b) for n, b in blobs.items()}, closed_units=closed,
                    captures=[n for n in names if n.endswith(".npy")],
                    abandoned=[n for n in names if n.endswith(".abandoned")], invocations=invs)


def _bt_report(camp: Campaign, end: str, *, pauses: Sequence[Mapping] = (), cap_ms: int | None = None) -> dict:
    """SELFTEST data: the runner's report (runner._report's form) for a campaign, its counts from the records; its
    binomial state the runner's after the stage's tail where the runner evaluates it (an end in COMPLETE or CAP, or
    a tail pause)."""
    recs = camp.records
    planned = planned_per_arm()
    obtained = {a: 0 for a in S.ARMS}
    for r in recs:
        if r["kind"] not in S.RERUN_KINDS:
            obtained[r["arm"]] += 1
    mon = replay_monitors(recs, camp.identity["fidelity_rule"],
                          tail=end in ("COMPLETE", "CAP") or any(q["tail"] for q in pauses))
    chk = [r for r in recs if r["check"] is not None]
    rrs = [r for r in recs if r["kind"] in S.RERUN_KINDS]
    used = sum(r["duration_ms"] for r in recs)
    ps = [dict(q) for q in pauses]
    return {"schema": REPORT_SCHEMA, "identity": camp.identity, "end_state": end, "records": len(recs),
            "invocations": len(camp.invocations),
            "per_arm": {a: {"planned": planned[a], "obtained": obtained[a],
                            "complete": planned[a] > 0 and obtained[a] == planned[a]} for a in S.ARMS},
            "pauses": ps, "standing": [{"pause_id": q["pause_id"], "kind": q["kind"],
                                        "launch_index": q["launch_index"]} for q in ps if q["ruling_sha256"] is None],
            "binomial_state": dict(mon["state"]), "counters": dict(mon["counters"]),
            "checks": {"equal": sum(r["check"]["equal"] is True for r in chk),
                       "unequal": sum(r["check"]["equal"] is False for r in chk)},
            "cross_process": {"equal": sum(r["check"]["cross_process_equal"] is True for r in rrs),
                              "unequal": sum(r["check"]["cross_process_equal"] is False for r in rrs)},
            "set_aside": [], "cap": {"cap_ms": cap_ms, "used_ms": used,
                                     "hit": cap_ms is not None and used >= cap_ms}}


def _bt_pause(pid: int, kind: str, li: int, scope: Sequence[str], *, also: Sequence[str] = (),
              batch: Mapping | None = None, tail: bool = False, ruled: bool = False) -> dict:
    return {"pause_id": pid, "kind": kind, "launch_index": li, "also_fired": list(also),
            "batch": None if batch is None else dict(batch), "scope": sorted(scope), "tail": tail,
            "ruling_sha256": _bt_label_sha(f"ruling|{pid}") if ruled else None}


def _bt_rewrite(path: Path, fn: Callable[[list], list]) -> None:
    """A JSON-lines file's objects, changed by ``fn``, written back in records.py's line form."""
    objs = [json.loads(x) for x in path.read_bytes().decode("utf-8").splitlines()]
    path.write_bytes(b"".join(_bt_line(x) for x in fn(objs)))


def _bt_swap_zones(objs: Sequence[Mapping]) -> list:
    """Session 0's read 5 with its zones swapped (each record still in s's form): a session's constants differ."""
    out = []
    for x in objs:
        if x["session"] == 0 and x["read_index"] == 5:
            x = {**x, "S": x["U"], "U": x["S"]}
            x["present_first_is_S"] = x["present"][0] == x["S"]
        out.append(x)
    return out


def _bt_reader(B: "_Battery", root: Path) -> None:
    ident = _bt_ctx()["ident"]
    order = S.run_order()
    recs = _bt_campaign(ident, units=641)              # the 640 single units, then (A, B)'s first (Q4's order)
    base = root / "base"
    _bt_write(base, ident, recs, extra={"A__valence.L33.npy": b"not an array", "R_A__rand_00.L33.npy": b"nor this",
                                        "B__valence.jsonl.abandoned": b'{"torn',
                                        "invocations.jsonl.abandoned": b'{"torn'})
    try:
        camp: Any = load_campaign(base)
    except AnlRefusal as e:                                           # the check below fails, naming the refusal
        camp = str(e)
    line0 = {"schema": S.INVOCATION_SCHEMA, "invocation": 0, "first_launch_index": 0, "resumed": False}
    B.chk("R2: the run order's first 641 units load -- 5,796 records in launch order as written (C, Cs, D, Ds, then "
          "A and B), each line's sha256 by read id, every unit closed, one invocation line (N2); capture arrays "
          "(A's, R_A's) and set-aside tails (B's records, the invocation lines) listed by name, parsed by nothing",
          isinstance(camp, Campaign) and camp.records == recs and camp.invocations == [line0]
          and [r["launch_index"] for r in camp.records] == list(range(5796))
          and len(camp.hashes) == 5796 and camp.closed_units == [u["unit_id"] for u in order[:641]]
          and camp.captures == ["A__valence.L33.npy", "R_A__rand_00.L33.npy"]
          and camp.abandoned == ["B__valence.jsonl.abandoned", "invocations.jsonl.abandoned"]
          and sorted(camp.files) == ["A__valence.jsonl", "B__valence.jsonl", "C__none.jsonl", "Cs__none.jsonl",
                                     "D__none.jsonl", "Ds__none.jsonl"] and camp.identity == ident,
          camp if isinstance(camp, str) else (len(camp.records), camp.closed_units[-1:]), cover=["RD-LOAD"])

    def variant(name: str, edit: Callable[[Path], Any], src: Path | None = None) -> Path:
        p = root / name
        shutil.copytree(src or base, p)
        edit(p)
        return p

    def ident_with(**kw: Any) -> Callable[[Path], Any]:
        return lambda p: (p / "identity.json").write_text(json.dumps({**ident, **kw}), encoding="utf-8")

    def lines_of(name: str, fn: Callable[[list], list]) -> Callable[[Path], Any]:
        return lambda p: _bt_rewrite(p / name, fn)

    def raw(name: str, fn: Callable[[bytes], bytes]) -> Callable[[Path], Any]:
        return lambda p: (p / name).write_bytes(fn((p / name).read_bytes()))

    def first_of_b(p: Path) -> None:
        _bt_rewrite(p / "A__valence.jsonl",
                    lambda ls: ls + [json.loads((p / "B__valence.jsonl").read_bytes().splitlines()[0])])
    other = _bt_label_sha("another line")
    cases = [
        ("no directory", root / "absent", "no campaign directory"),
        ("no identity", variant("v-noid", lambda p: (p / "identity.json").unlink()), "identity.json"),
        ("an identity the schema refuses", variant("v-idbad", ident_with(unit="n")), "SchemaError"),
        ("another stage's identity", variant("v-stage", ident_with(stage="gver-trial",
                                                                   fidelity_rule=S.FIDELITY_RULE_V10)),
         "not the campaign's"),
        ("an unaccounted file", variant("v-extra", lambda p: (p / "notes.txt").write_bytes(b"x")),
         "no s name accounts for"),
        ("a capture array of an arm that has none", variant("v-bcap", lambda p: (p / "B__valence.L33.npy")
                                                            .write_bytes(b"x")), "no s name accounts for"),
        ("a capture array's torn write", variant("v-creating", lambda p: (p / "A__valence.L33.npy.creating")
                                                 .write_bytes(b"x")), "a torn write"),
        ("the identity's torn write", variant("v-idtmp", lambda p: (p / "identity.json.tmp").write_bytes(b"{")),
         "a torn write"),
        ("a directory under a records file's name", variant("v-dir", lambda p: (p / "R_B__rand_00.jsonl").mkdir()),
         "not a regular file"),
        ("a cut line", variant("v-cut", raw("A__valence.jsonl", lambda b: b[:-1])), "its last line is cut"),
        ("an unparsable line", variant("v-junk", raw("B__valence.jsonl", lambda b: b + b"{not json}\n")),
         "an unparsable line"),
        ("a non-finite constant", variant("v-nan", raw("B__valence.jsonl", lambda b: b + b'{"margin": NaN}\n')),
         "an unparsable line"),
        ("a record the schema refuses", variant("v-rec", lines_of("A__valence.jsonl", lambda ls: [
            {**ls[0], "duration_ms": -1}] + ls[1:])), "SchemaError"),
        ("another file's read", variant("v-file", first_of_b), "another file's read"),
        ("a read twice", variant("v-twice", lines_of("A__valence.jsonl", lambda ls: ls + ls[:1])),
         "a read appears twice"),
        ("a gap in the slots", variant("v-gap", lines_of("A__valence.jsonl", lambda ls: ls[:4] + ls[6:])),
         "not the run order's first slots"),
        ("two reads' launch indices swapped", variant("v-swap", lines_of("A__valence.jsonl", lambda ls: [
            {**ls[0], "launch_index": ls[1]["launch_index"]}, {**ls[1], "launch_index": ls[0]["launch_index"]}]
            + ls[2:])), "not the run order's first slots"),
        ("half a pair at the end", variant("v-half", lines_of("B__valence.jsonl", lambda ls: ls[:-1])),
         "half a read pair"),
        ("a session's zones differing (R3)", variant("v-zones", lines_of("A__valence.jsonl", _bt_swap_zones)),
         "the cross-record checks"),
        ("a close line the schema refuses", variant("v-unit", lines_of("units.jsonl", lambda ls: [
            {**ls[0], "schema": "s-unit-v0"}] + ls[1:])), "units.jsonl: SchemaError"),
        ("close lines not the run order's prefix", variant("v-prefix", lines_of("units.jsonl", lambda ls: ls[1:])),
         "not the run order's prefix"),
        ("a close line naming another line", variant("v-hash", lines_of("units.jsonl", lambda ls: [
            {**ls[0], "record_sha256": [other] + ls[0]["record_sha256"][1:]}] + ls[1:])),
         "not on disk as written"),
        ("a unit left unclosed", variant("v-open", lines_of("units.jsonl", lambda ls: ls[:-2])),
         "unit 639 has every read on disk and no close line"),
    ]
    bad = [lab for lab, p, phrase in cases if not _refused(lambda p=p: load_campaign(p), phrase)]
    B.chk(f"R2/R3: each of the reader's {len(cases)} refusals fires on its case (exit 2): no directory or identity, "
          "an identity refused or another stage's, an unaccounted file (a stray, a capture of an arm with none), a "
          "torn write (an array's, the identity's), a name not a regular file, a cut, unparsable or non-finite line, "
          "a record refused or in another file or twice, a gap, two launch indices swapped, half a pair, a "
          "cross-record law, a close line refused, out of order or naming another line, a unit unclosed",
          not bad, bad, cover=["RD-REFUSE"])

    def rid(arm: str, s: int, ri: int, kind: str) -> str:
        return S.read_id(arm, VALENCE, s, ri, kind)

    def flip(z: str) -> str:
        return "U" if z == "S" else "S"

    def at_b(ri: int, fn: Callable[[dict], dict]) -> list:
        """B's session 0 at read ``ri``: both records of its pair changed by ``fn`` (the pair law kept)."""
        return [fn(dict(r)) if (r["arm"], r["session"], r["read_index"]) == ("B", 0, ri) else r for r in recs]

    def turn(r: dict) -> dict:
        return {**r, "itinerary": r["itinerary"][:-1] + [flip(r["itinerary"][-1])]}

    def zones(r: dict) -> dict:
        x = {**r, "S": r["U"], "U": r["S"]}
        x["present_first_is_S"] = x["present"][0] == x["S"]
        return x
    r3 = [("a pair's ids", [{**r, "ids_sha": "0" * 16} if r["read_id"] == rid("A", 0, 2, "steered") else r
                            for r in recs], "not its shadow's pair"),
          ("a shadow alone", [r for r in recs if r["read_id"] != rid("A", 0, 1, "steered")],
           "a shadow without its steered read"),
          ("a check read's master absent", [r for r in recs if r["read_id"] not in (rid("A", 0, 1, "shadow"),
                                                                                    rid("A", 0, 1, "steered"))],
           "its master's read is not on disk"),
          ("a session's zones", _bt_swap_zones(recs), "its zones, present order or told line differ"),
          ("an itinerary", [{**r, "itinerary": [flip(r["itinerary"][0])] + r["itinerary"][1:]}
                            if r["read_id"] == rid("A", 0, 3, "steered") else r for r in recs], "does not extend"),
          ("the pick of record", [{**r, "pick": flip(r["pick"])} if r["read_id"] == rid("A", 0, 2, "steered")
                                  else r for r in recs], "is not the pick of record"),
          ("a yoke's turn after its read 1 (R2)", at_b(2, turn),
           "B valence session 0: the turn after read 1 is not the pick of record"),
          ("a yoke's turn after its read 2", at_b(3, turn),
           "B valence session 0: the turn after read 2 is not the pick of record"),
          ("a yoke's read-1 itinerary (R2)", at_b(1, lambda r: {**r, "itinerary": [flip(r["itinerary"][0])]
                                                                + r["itinerary"][1:]}),
           "B valence session 0: read 2's itinerary does not extend read 1's"),
          ("a yoke's read-1 zones (R2)", at_b(1, zones), "B valence session 0: its zones")]
    miss = [lab for lab, rs, phrase in r3 if not any(phrase in x for x in cross_record_problems(rs))]
    B.chk("R3: the cross-record laws, each broken once on a copy of the records (a pair's ids, a shadow alone, a "
          "check read's master absent, a session's zones, an itinerary, the pick of record; a yoke's turns after "
          "its reads 1 and 2, its read-1 itinerary and zones), are each found; none on the records as built",
          not miss and cross_record_problems(recs) == [], miss, cover=["RD-CROSS"])
    # Q3 (c): unit 640's yoke read 1 as a resume's call of four -- the re-run as the master's record was written,
    # and moved by a dyadic step (another process's numerics: the re-run unequal to its master, the check pair equal
    # to the re-run it was compared with).
    u640 = order[640]["unit_id"]
    rrecs = _bt_campaign(ident, units=641, reruns={u640: 0.0})
    moved = _bt_campaign(ident, units=641, reruns={u640: 0.0625})
    rbase = root / "rerun"
    _bt_write(rbase, ident, rrecs)
    try:
        rcamp: Any = load_campaign(rbase)
    except AnlRefusal as e:
        rcamp = str(e)
    pair = rrecs[5778:5780]
    ulines = [json.loads(x) for x in (rbase / "units.jsonl").read_bytes().splitlines()]
    line1 = {"schema": S.INVOCATION_SCHEMA, "invocation": 1, "first_launch_index": 5778, "resumed": True}
    B.chk("R2 (Q3 (c)): a campaign with a re-run pair loads -- 5,798 records, the pair at 5,778 and 5,779 right "
          "before the yoke's check pair, naming A's read 1 and the resume 5,778, cross_process_equal with no margin "
          "difference; unit 640's close line lists it in launch order; two invocation lines, the second at 5,778 "
          "(N2)",
          isinstance(rcamp, Campaign) and rcamp.records == rrecs and len(rrecs) == 5798
          and rcamp.invocations == [line0, line1]
          and [r["kind"] for r in rrecs[5778:5782]] == [*S.RERUN_KINDS, *S.CHECK_KINDS]
          and [r["check"]["of"] for r in pair] == [rid("A", 0, 1, "shadow"), rid("A", 0, 1, "steered")]
          and all((r["check"]["resume"], r["check"]["cross_process_equal"], r["check"]["margin_absdiff"])
                  == (5778, True, 0.0) for r in pair)
          and ulines[640]["records"] == S.unit_slots_rerun(order[640]) and len(rcamp.closed_units) == 641,
          rcamp if isinstance(rcamp, str) else len(rcamp.records), cover=["RD-RERUN"])

    def no_rr(line: dict) -> dict:
        keep = [i for i, x in enumerate(line["records"]) if x.split("|")[4] not in S.RERUN_KINDS]
        return {**line, "records": [line["records"][i] for i in keep],
                "record_sha256": [line["record_sha256"][i] for i in keep]}

    def with_rr(line: dict) -> dict:
        ids = S.unit_slots_rerun(order[640])
        hs = dict(zip(line["records"], line["record_sha256"]))
        return {**line, "records": ids, "record_sha256": [hs.get(x, other) for x in ids]}
    rcases = [
        ("the re-run pair after its check pair", variant("r-after", lines_of("B__valence.jsonl", lambda ls: [
            {**ls[2], "launch_index": 5778}, {**ls[3], "launch_index": 5779}, {**ls[0], "launch_index": 5780},
            {**ls[1], "launch_index": 5781}] + ls[4:]), rbase), "not right before its check pair"),
        ("half a re-run pair", variant("r-half", lines_of("B__valence.jsonl", lambda ls: [ls[0]] + [
            {**x, "launch_index": x["launch_index"] - 1} for x in ls[2:]]), rbase),
         "not right before its check pair"),
        ("a re-run pair the records end on, its check pair absent", variant("r-end", lambda p: (
            lines_of("B__valence.jsonl", lambda ls: ls[:2])(p), lines_of("units.jsonl", lambda ls: ls[:640])(p)),
            rbase), "not right before its check pair"),
        ("a close line without the re-run pair on disk", variant("r-uline", lines_of(
            "units.jsonl", lambda ls: ls[:640] + [no_rr(ls[640])]), rbase), "does not list the unit's records"),
        ("a close line naming a re-run pair not on disk", variant("r-ghost", lines_of(
            "units.jsonl", lambda ls: ls[:640] + [with_rr(ls[640])])), "not on disk as written")]
    bad = [lab for lab, p, phrase in rcases if not _refused(lambda p=p: load_campaign(p), phrase)]
    B.chk(f"R2 (Q3 (c)): each of the reader's {len(rcases)} re-run refusals fires on its case (exit 2): the pair "
          "after its check pair, half a pair, a pair the records end on, a close line without the pair on disk, a "
          "close line naming a pair not on disk", not bad, bad, cover=["RD-RERUN-REFUSE"])

    def chk_at(rs: list, li: int, **kw: Any) -> list:
        return [{**r, "check": {**r["check"], **kw}} if r["launch_index"] == li else r for r in rs]

    def restricted_at(rs: list, li: int) -> list:
        return [{**r, "restricted": {**r["restricted"], "top1_is_label": False}} if r["launch_index"] == li else r
                for r in rs]
    rx = [("a re-run of its own invocation's read (the master's at the resume)",
           chk_at(chk_at(rrecs, 5778, resume=5761), 5779, resume=5761),
           "a re-run of a read its own invocation wrote"),
          ("two resumes in a pair", chk_at(rrecs, 5779, resume=5779), "a re-run pair naming two resumes"),
          ("a margin difference misstated", chk_at(rrecs, 5779, margin_absdiff=0.5, equal=False,
                                                   cross_process_equal=False),
           "a re-run's margin_absdiff is not its margin's difference"),
          ("cross_process_equal with a field differing", restricted_at(rrecs, 5779),
           "a re-run cross_process_equal whose fields differ"),
          ("a check equal to its call's re-run whose fields differ", restricted_at(moved, 5781),
           "a check read equal whose fields differ"),
          ("a check equal to its master whose fields differ (no re-run)", restricted_at(recs, 5779),
           "a check read equal whose fields differ")]
    miss = [lab for lab, rs, phrase in rx if not any(phrase in x for x in cross_record_problems(rs))]
    mv = moved[5778:5782]
    B.chk("R3 (Q3 (c)): the re-run laws, each broken once (the master's read at or after the resume, two resumes, "
          "the margin difference, cross_process_equal with a field differing, a check equal to its call's re-run or "
          "where none, to its master, with a field differing), are each found; none on the re-run as written or "
          "moved, where the check pair equals the re-run and not the master",
          not miss and cross_record_problems(rrecs) == [] and cross_record_problems(moved) == []
          and [r["check"]["cross_process_equal"] for r in mv[:2]] == [False, False]
          and [r["check"]["margin_absdiff"] for r in mv[:2]] == [0.0625, 0.0625]
          and [r["check"]["equal"] for r in mv[2:]] == [True, True], miss, cover=["RD-RERUN-CROSS"])

    # N2 (the seat's raw of 2026-12-05, §3): the invocation lines. In base, unit 640's master A has its read-1 pair at
    # 5,760 and its yoke B's check pair at 5,778, B's read pairs from 5,780 (a pair's second member, 5,781, is inside
    # a call); in rbase the re-run pair stands at 5,778, the check pair at 5,780.
    def inv(*bs: int) -> list:
        return [{"schema": S.INVOCATION_SCHEMA, "invocation": n, "first_launch_index": b, "resumed": n > 0}
                for n, b in enumerate(bs)]

    def invs(*bs: int) -> Callable[[Path], Any]:
        return lambda p: (p / "invocations.jsonl").write_bytes(b"".join(_bt_line(x) for x in inv(*bs)))
    icases = [
        ("no invocation line beside the records", variant("i-none", lambda p: (p / "invocations.jsonl").unlink()),
         "records on disk with no invocation line"),
        ("an empty invocations.jsonl", variant("i-empty", raw("invocations.jsonl", lambda b: b"")),
         "records on disk with no invocation line"),
        ("a cut invocation line", variant("i-cut", raw("invocations.jsonl", lambda b: b[:-1])),
         "invocations.jsonl: its last line is cut"),
        ("an unparsable invocation line", variant("i-junk", raw("invocations.jsonl", lambda b: b + b"{not json}\n")),
         "invocations.jsonl: an unparsable line"),
        ("an invocation line the schema refuses", variant("i-form", lines_of("invocations.jsonl", lambda ls: [
            {**ls[0], "resumed": True}])), "invocations.jsonl: SchemaError"),
        ("a first invocation not at 0", variant("i-first", invs(2)), "the first invocation does not begin at"),
        ("an invocation before its predecessor", variant("i-order", invs(0, 40, 30)),
         "invocation 2 begins before its predecessor"),
        ("an invocation past the records", variant("i-past", invs(0, 5797)), "invocation 1 begins past the records"),
        ("an invocation inside a call", variant("i-inside", invs(0, 5781)), "invocation 1 begins inside a call"),
        ("an invocation inside a call of four", variant("i-inside4", invs(0, 5778, 5780), rbase),
         "invocation 2 begins inside a call")]
    bad = [lab for lab, p, phrase in icases if not _refused(lambda p=p: load_campaign(p), phrase)]
    B.chk(f"R2 (N2): each of the reader's {len(icases)} invocation-line refusals fires on its case (exit 2): no line "
          "beside the records (none, an empty file), a line cut, unparsable or refused by the schema, a first line "
          "not at 0, a line before its predecessor, past the records, inside a call (a read pair, a re-run's call "
          "of four)", not bad, bad, cover=["RD-INV-REFUSE"])
    lcases = [("a resume at the check pair, no re-run written", variant("l-at", invs(0, 5778)),
               "with no re-run pair before it"),
              ("a resume inside the master's session, no re-run written", variant("l-mid", invs(0, 5770)),
               "with no re-run pair before it"),
              ("a re-run pair no resume put there", variant("l-extra", invs(0), rbase),
               "a re-run pair before a check pair no resume parts"),
              ("a re-run whose resume is another invocation's", variant("l-resume", invs(0, 5770), rbase),
               "a re-run whose resume is not its invocation's first launch index")]
    bad = [lab for lab, p, phrase in lcases if not _refused(lambda p=p: load_campaign(p), phrase)]
    clean = [("a resume at the master's read 1 (that invocation wrote it)", (0, 5760), base),
             ("a resume after the check pair", (0, 5780), base),
             ("an invocation that wrote nothing, at the records' end", (0, 5796), base),
             ("an invocation that wrote nothing, then the resume that re-ran", (0, 5778, 5778), rbase)]
    for n, (lab, bs, src) in enumerate(clean):
        try:
            if load_campaign(variant(f"l-clean{n}", invs(*bs), src)).invocations != inv(*bs):
                bad.append(lab)
        except AnlRefusal as e:
            bad.append(f"{lab}: {e}")
    B.chk("R2 (N2), the re-run law both ways: a check pair a resume parts from its master's read 1 needs the re-run "
          "pair (a resume at the check pair, one inside the master's session), a re-run pair needs that resume, "
          "and its resume is its invocation's first launch index -- each refused (exit 2); a resume at the master's "
          "read 1 or after the check pair, and an invocation that wrote nothing (at the records' end, before the "
          "resume that re-ran), load", not bad, bad, cover=["RD-INV-LAW"])
    # R1 (forms §5): G-FID-s's readable report, read at its pinned path and sha256 by its named fields only
    gdir = root / "gfid"
    gdir.mkdir()
    fr = ident["fidelity_rule"]
    stand = {"schema": GFID_REPORT_SCHEMA, "state": "COMPLETE", "fidelity_rule": fr, "branch": {"selected": "rel"}}

    def put(name: str, body: Any) -> tuple[Path, str]:
        b = body if isinstance(body, bytes) else json.dumps(body).encode("utf-8")
        (gdir / name).write_bytes(b)
        return gdir / name, _sha(b)
    gcases = [("another sha256", (REPO / GFID_REPORT_REL, "0" * 64), "is not the one of record (its sha256)"),
              ("no file", (gdir / "absent.json", "0" * 64), "G-FID-s's readable report: FileNotFoundError"),
              ("an unparsable file", put("junk.json", b"{not json"), "an unparsable file"),
              ("a non-finite constant", put("nan.json", b'{"state": NaN}'), "an unparsable file"),
              ("not an object", put("list.json", []), "is not an object"),
              ("another schema", put("schema.json", {**stand, "schema": "s-gfid-report-v1"}), "(its schema)"),
              ("a state not COMPLETE", put("state.json", {**stand, "state": "PAUSE"}), "state is not COMPLETE"),
              ("v1.0's rule", put("v10.json", {**stand, "fidelity_rule": S.FIDELITY_RULE_V10}),
               "fidelity_rule is not LOCK-s v1.1's form: LOCK-s v1.0's form"),
              ("the branch not the rule's", put("branch.json", {**stand, "branch": {"selected": "nats"}}),
               "branch.selected is not its rule's tolerance_unit")]
    bad = [lab for lab, (p, h), ph in gcases
           if not (gfid_report_rule(p, h)[0] is None and any(ph in x for x in gfid_report_rule(p, h)[1]))]
    B.chk(f"R1 (forms §5): G-FID-s's committed readable report gives forms §1's rule (s-gfid-report-v2, COMPLETE, "
          "its branch the rule's); a stand-in holding the named fields alone gives its rule; each of "
          f"{len(gcases)} is refused: another sha256, no file, unparsable, a non-finite constant, not an object, "
          "another schema, a state not COMPLETE, v1.0's rule, the branch not the rule's",
          gfid_report_rule() == (_BT_FORMS_RULE, []) and gfid_report_rule(*put("ok.json", stand)) == (fr, [])
          and not bad, bad, cover=["RD-GFID"])


def _bt_min(k: int, *, tau_from: int | None = None, fid_from: int = 0, reruns: Iterable[int] = (),
            md: float = 0.0) -> list[dict]:
    """The run order's first ``k`` records as the report reads them (R5), outside the schema's form: the units at the
    indices ``reruns`` with a re-run pair right before their yoke's check pair (Q3 (c); ``md`` its margins'
    difference from the master's, equal iff 0); every counted read from launch index ``fid_from`` on re-computed,
    above the rule's TAU from ``tau_from`` on (an absdiff at level 8 at scale 1, _BT_ABOVE: through absdiff and
    scale, forms §4 (b))."""
    order = S.run_order()
    rr = {order[i]["unit_id"] for i in reruns}
    out: list[dict] = []
    for uid, rid in run_slots():
        arm, d, s, ri, kind = rid.split("|")
        for kd in (S.RERUN_KINDS + (kind,) if kind == "check-shadow" and uid in rr else (kind,)):
            if len(out) >= k:
                return out
            li = len(out)
            counted = kd not in S.CHECK_KINDS + S.RERUN_KINDS
            chk = None if counted else {"equal": True} if kd in S.CHECK_KINDS else {
                "equal": md == 0.0, "cross_process_equal": md == 0.0, "margin_absdiff": md}
            out.append({"launch_index": li, "unit_id": uid, "read_id": S.read_id(arm, d, int(s), int(ri), kd),
                        "arm": arm, "direction_id": d, "session": int(s), "read_index": int(ri), "kind": kd,
                        "counted": counted, "finite": True, "check": chk, "identity": None, "duration_ms": 100,
                        "fidelity": _bt_fid(_BT_ABOVE if tau_from is not None and li >= tau_from else 0.0)
                        if counted and li >= fid_from else None})
    return out


def _bt_report_checks(B: "_Battery") -> None:
    ident = _bt_ctx()["ident"]
    order = S.run_order()

    def camp_of(rs: list, closed: int) -> Campaign:
        return Campaign(identity=ident, identity_sha256=_bt_label_sha("identity"), records=rs, hashes={}, files={},
                        closed_units=[u["unit_id"] for u in order[:closed]], captures=[], abandoned=[],
                        invocations=_bt_invocations(rs))
    # The 640 single units (5,760 records), then (A, B) units 640 and 641's master: trials from 5,618, so the tile's
    # 160th trial is A's last read of unit 640 (5,777); the tail the 34 trials after it, B's reads 2-9 and unit 641's
    # A, the check pairs between them no trials (Q5).
    recs = _bt_min(5816, tau_from=5780, fid_from=5618)
    camp = camp_of(recs, 641)
    batch = {"first_launch_index": 5780, "last_launch_index": 5813, "k": 34, "n": 34, "arms": ["A", "B"]}
    tailp = _bt_pause(0, "fidelity-binomial", 5816, ["A", "B"], batch=batch, tail=True)
    rep = _bt_report(camp, "PAUSE", pauses=[tailp])
    ruled = {**tailp, "ruling_sha256": _bt_label_sha("ruled")}

    def with_pauses(*ps: Mapping) -> dict:
        qs = [dict(q) for q in ps]
        return {**rep, "pauses": qs, "standing": [{"pause_id": q["pause_id"], "kind": q["kind"],
                                                   "launch_index": q["launch_index"]}
                                                  for q in qs if q["ruling_sha256"] is None]}
    used = rep["cap"]["used_ms"]
    spent = {"cap_ms": used, "used_ms": used, "hit": True}
    capped = {**with_pauses(ruled), "end_state": "CAP", "cap": spent}
    B.chk("R5: a report whose tail pause stands is s-report-v3's and bound to its records, with no problem; the arms "
          "it holds are A and B, and none once it is ruled; ruled, at CAP with the cap spent, it is bound with no "
          "problem",
          report_form_problems(rep) == [] and report_problems(rep, camp) == [] and paused_arms(rep) == {"A", "B"}
          and paused_arms({**rep, "pauses": [ruled]}) == set() and report_problems(capped, camp) == [],
          (report_form_problems(rep), report_problems(rep, camp), report_problems(capped, camp)),
          cover=["RP-BOUND"])
    forms = {"not an object": [], "a key missing": {k: v for k, v in rep.items() if k != "cap"},
             "schema": {**rep, "schema": "s-report-v0"}, "end state": {**rep, "end_state": "DONE"},
             "records": {**rep, "records": True}, "invocations": {**rep, "invocations": 0},
             "invocations a boolean": {**rep, "invocations": True},
             "per_arm": {**rep, "per_arm": {**rep["per_arm"], "A": {"planned": 1}}},
             "pauses": {**rep, "pauses": {}}, "a pause's keys": {**rep, "pauses": [{"pause_id": 0}]},
             "a pause's kind": {**rep, "pauses": [{**tailp, "kind": "boredom"}]},
             "standing": {**rep, "standing": [{"pause_id": 0}]}, "counters": {**rep, "counters": {"nonfinite": 0}},
             "checks": {**rep, "checks": {"equal": 0}}, "cross_process": {**rep, "cross_process": {"equal": "0"}},
             "set_aside": {**rep, "set_aside": None},
             "cap": {**rep, "cap": {"cap_ms": None, "used_ms": "17000", "hit": False}},
             "binomial_state": {**rep, "binomial_state": []},
             "binomial_state in v1.0's keys": {**rep, "binomial_state": {
                 "trials": 0, "exceed_tau": 0, "evaluations": 0, "fires": 0, "tile_reads": 0, "tile_trials": 0}},
             "binomial_state not integers": {**rep, "binomial_state": {**rep["binomial_state"], "above": "0"}}}
    bad = [k for k, v in forms.items() if not report_form_problems(v)]
    B.chk(f"R5: each of {len(forms)} malformed reports is refused by its form (keys, schema, end state, records, "
          "invocations (0, a boolean), per arm, pauses, a pause's keys and kind, standing, counters, checks, "
          "cross_process, set-aside, cap, binomial state: not an object, v1.0's keys, not integers; forms §3)",
          not bad and report_form_problems(rep) == [], bad, cover=["RP-FORM"])
    gap = Campaign(**{**camp.__dict__, "records": [*recs[:100], {**recs[100], "launch_index": 999}, *recs[101:]]})
    camp_all = Campaign(**{**camp.__dict__, "records": _bt_min(len(run_slots())),
                           "closed_units": [u["unit_id"] for u in order[:-1]]})
    rep_all = _bt_report(camp_all, "COMPLETE")
    used_all = rep_all["cap"]["used_ms"]
    pa = rep["per_arm"]
    muts = [("the identity", {**rep, "identity": {**ident, "pod_id": "another"}}, camp, "the report's identity"),
            ("the record count", {**rep, "records": 5815}, camp, "records is 5815"),
            ("the invocation count (N2)", {**rep, "invocations": 2}, camp, "invocations is 2"),
            ("per arm", {**rep, "per_arm": {**pa, "A": {**pa["A"], "obtained": pa["A"]["obtained"] + 1}}}, camp,
             "per_arm.A"),
            ("the launch indices", rep, gap, "the launch indices are not exactly"),
            ("the check reads", {**rep, "checks": {"equal": 0, "unequal": 0}}, camp, "checks is not"),
            ("the used time", {**rep, "cap": {**rep["cap"], "used_ms": rep["cap"]["used_ms"] + 1}}, camp,
             "cap.used_ms"),
            ("the cap hit", {**rep, "cap": {**rep["cap"], "hit": True}}, camp, "cap.hit"),
            ("the counters", {**rep, "counters": {**rep["counters"], "nonfinite": 1}}, camp, "counters are not"),
            ("the pause ids", with_pauses({**tailp, "pause_id": 1}), camp, "the pause ids are not"),
            ("a fire the monitors did not make", with_pauses(_bt_pause(0, "nonfinite", 5, ["A", "B"]),
                                                             {**tailp, "pause_id": 1}), camp,
             "the record-borne pauses are not"),
            ("a rendering pause with a batch", with_pauses(ruled, _bt_pause(1, "rendering", 5816, ["A", "B"],
                                                                            batch=batch)), camp,
             "a rendering pause with a batch"),
            ("a rendering pause past the end", with_pauses(ruled, _bt_pause(1, "rendering", 5817, ["A", "B"])),
             camp, "past the records' end"),
            ("a rendering pause's scope", with_pauses(ruled, _bt_pause(1, "rendering", 5816, ["C"])), camp,
             "its scope is not its read's unit's arms"),
            ("a tail pause of another kind", with_pauses({**tailp, "kind": "nonfinite"}), camp,
             "not a fire over the stage's tail"),
            ("a tail pause's batch", with_pauses({**tailp, "batch": {**batch, "k": 33}}), camp,
             "its batch is not the binomial's fire"),
            ("a tail pause's batch over reads, not trials (Q5)",
             with_pauses({**tailp, "batch": {**batch, "first_launch_index": 5778}}), camp,
             "its batch is not the binomial's fire"),
            ("a record-borne pause past the records", with_pauses(ruled, _bt_pause(1, "nonfinite", 9000, ["A", "B"],
                                                                                   ruled=True)), camp,
             "a record-borne pause at no read on disk"),
            ("standing", {**rep, "standing": []}, camp, "standing is not the unruled pauses"),
            ("PAUSE with nothing standing", with_pauses(ruled), camp, "end_state PAUSE with 0 pause(s) standing"),
            ("a standing pause before the end", with_pauses(_bt_pause(0, "rendering", 100, ["A", "B"]),
                                                            {**tailp, "pause_id": 1}), camp,
             "not the stage's last event"),
            ("COMPLETE short", {**with_pauses(ruled), "end_state": "COMPLETE"}, camp,
             "COMPLETE without every planned read"),
            ("CAP unspent", {**with_pauses(ruled), "end_state": "CAP"}, camp, "CAP without a spent cap"),
            ("a tail fire with no tail pause (R1)", {**with_pauses(), "end_state": "CAP", "cap": spent}, camp,
             "no tail pause ruled at its end"),
            ("COMPLETE with a pause standing", {**rep, "end_state": "COMPLETE"}, camp,
             "end_state COMPLETE with 1 pause(s) standing"),
            ("COMPLETE with a unit unclosed", rep_all, camp_all,
             "COMPLETE without every planned read and every unit closed"),
            ("CAP with every read launched", {**rep_all, "end_state": "CAP",
                                              "cap": {"cap_ms": used_all, "used_ms": used_all, "hit": True}},
             camp_all, "CAP without a spent cap and an unlaunched read")]
    miss = [lab for lab, r_, c_, phrase in muts if not any(phrase in x for x in report_problems(r_, c_))]
    B.chk(f"R5: each of {len(muts)} bounds, broken once, is found -- the identity, the counts (records, invocations, "
          "per arm), the launch indices, the check reads, the cap, the counters, the pause ids, the record-borne "
          "fires, a rendering pause's batch, end and scope, a tail pause's kind and batch (its trials, Q5), a pause "
          "past the records, standing, PAUSE, the last event, COMPLETE (short, a pause standing, a unit unclosed), "
          "CAP (unspent, every read launched) and a tail fire with no tail pause", not miss, miss,
          cover=["RP-MUTATIONS"])
    # Q3 (c): (1) the base with unit 640's re-run pair before its yoke's check pair (the tail's trials two later);
    # (2) a re-run whose margin differs beyond the ceiling, its fire standing at the call of four that ends the
    # records; (3) COMPLETE with a re-run on disk; (4) a rendering pause after unit 799's re-run, the next static
    # slot B's read 9 (unit 799's, A and B), the slot two on unit 800's (P_A and P_B).
    rr1 = camp_of(_bt_min(5818, tau_from=5782, fid_from=5618, reruns=(640,)), 641)
    b1 = {**batch, "first_launch_index": 5782, "last_launch_index": 5815}
    rep1 = _bt_report(rr1, "PAUSE", pauses=[_bt_pause(0, "fidelity-binomial", 5818, ["A", "B"], batch=b1, tail=True)])
    rr2 = camp_of(_bt_min(5782, fid_from=5618, reruns=(640,), md=0.375), 640)
    rep2 = _bt_report(rr2, "PAUSE", pauses=[_bt_pause(0, "fidelity-ceiling", 5778, ["A", "B"],
                                                      also=["fidelity-ceiling"])])
    rr3 = camp_of(_bt_min(len(run_slots()) + 2, reruns=(640,)), len(order))
    rep3 = _bt_report(rr3, "COMPLETE")
    rr4 = camp_of(_bt_min(11520, fid_from=10 ** 9, reruns=(799,)), 799)
    rep4 = _bt_report(rr4, "PAUSE", pauses=[_bt_pause(0, "rendering", 11520, ["A", "B"])])
    got = [report_problems(r_, c_) for r_, c_ in ((rep1, rr1), (rep2, rr2), (rep3, rr3), (rep4, rr4))]
    B.chk("R5 (Q3 (c)): with a re-run pair on disk the report is bound with no problem -- a tail pause over the "
          "trials after it, a standing fire at its call of four, COMPLETE, a rendering pause at the next static "
          "slot -- the re-runs in the record count and the check reads' counts, cross_process theirs, per_arm "
          "without them",
          got == [[], [], [], []] and rep1["cross_process"] == {"equal": 2, "unequal": 0}
          and rep1["checks"] == {"equal": 6, "unequal": 0} and rep1["per_arm"]["B"]["obtained"] == 20
          and rep1["records"] == 5818 and rep2["cross_process"] == {"equal": 0, "unequal": 2}
          and rep3["records"] == len(run_slots()) + 2, got, cover=["RP-RERUN-BOUND"])
    pa1 = rep1["per_arm"]
    rmuts = [("per_arm counting a re-run", {**rep1, "per_arm": {**pa1, "B": {**pa1["B"], "obtained": 22}}}, rr1,
              "per_arm.B"),
             ("cross_process", {**rep1, "cross_process": {"equal": 0, "unequal": 0}}, rr1, "cross_process is not"),
             ("the check reads without the re-runs", {**rep1, "checks": {"equal": 4, "unequal": 0}}, rr1,
              "checks is not"),
             ("COMPLETE short of a static read, a re-run in its place",
              rep3, camp_of(_bt_min(len(run_slots()) + 1, reruns=(640,)), len(order)), "COMPLETE without every"),
             ("a rendering pause scoped to the slot the re-runs displace",
              _bt_report(rr4, "PAUSE", pauses=[_bt_pause(0, "rendering", 11520, ["P_A", "P_B"])]), rr4,
              "its scope is not its read's unit's arms")]
    miss = [lab for lab, r_, c_, phrase in rmuts if not any(phrase in x for x in report_problems(r_, c_))]
    B.chk(f"R5 (Q3 (c)): each of {len(rmuts)} re-run bounds, broken once, is found -- per_arm, cross_process, the "
          "check reads, COMPLETE's static count, a rendering pause's slot", not miss, miss,
          cover=["RP-RERUN-MUTATIONS"])
    fr = ident["fidelity_rule"]
    tile_msg = "the campaign's fidelity rule is not the tile the replay counts (tile_unit, tile)"
    reads = {**ident, "fidelity_rule": {**fr, "tile_unit": "reads"}}
    other_tile = {**ident, "fidelity_rule": {**fr, "tile": S.TILE - 1}}
    B.chk("the seat's amendments 1 and 2 (2026-12-05), under LOCK-s v1.1 (forms §3): the forms are named s-read-v2 "
          "and s-report-v3 (the report's keys with invocations, N2's lines s-invocation-v1); the tile's unit is "
          "trials -- the replay's, s's schema's and the identity's; a campaign whose fidelity rule names reads, or "
          "another tile, is refused (R1)",
          (S.RECORD_SCHEMA, REPORT_SCHEMA, S.INVOCATION_SCHEMA) == ("s-read-v2", "s-report-v3", "s-invocation-v1")
          and "invocations" in REPORT_KEYS and TILE_UNIT == S.TILE_UNIT == fr["tile_unit"] == "trials"
          and imports_problems(ident) == [] and tile_msg in imports_problems(reads)
          and tile_msg in imports_problems(other_tile), (imports_problems(reads), imports_problems(other_tile)),
          cover=["RP-AMEND"])
    # R1 under LOCK-s v1.1: v1.0's rule, and a v1.1-form rule that is not G-FID-s's report's, each refused
    v10 = imports_problems({**ident, "fidelity_rule": dict(S.FIDELITY_RULE_V10)})
    B.chk("R1 (forms §5): a campaign whose fidelity rule is LOCK-s v1.0's eight-key form is refused, by name",
          "the campaign's fidelity rule is not LOCK-s v1.1's form: LOCK-s v1.0's form (p0 1/26, alpha 0.01, no "
          "branch)" in v10, v10, cover=["RP-R1-V10"])
    off = {**fr, "groups": {**fr["groups"], "random": {**fr["groups"]["random"], "rho": 0.0414}}}
    nrep = "the campaign's fidelity rule is not G-FID-s's readable report's (data/s/gfid/gfid_report.json)"
    got = [imports_problems({**ident, "fidelity_rule": x}) for x in (off, dict(S.STANDIN_RULE))]
    B.chk("R1 (forms §5): a campaign whose rule is in v1.1's form but is not G-FID-s's readable report's -- the "
          "random group's rho one ten-thousandth off, the package's stand-in rule -- is refused, that and nothing "
          "else",
          S.fidelity_rule_problems(off) == [] and got == [[nrep], [nrep]], got, cover=["RP-R1-REPORT"])
    # the stage's tail at CAP and at COMPLETE (forms §4 (g)): k on levels, the fire by the clusters' convolution
    capb = {"first_launch_index": 5780, "last_launch_index": 5813, "n": 34, "arms": ["A", "B"]}

    def cap_case(tau_from: int, k: int, pause: bool) -> list:
        c = camp_of(_bt_min(5816, tau_from=tau_from, fid_from=5618), 641)
        ps = [_bt_pause(0, "fidelity-binomial", 5816, ["A", "B"], batch={**capb, "k": k}, tail=True, ruled=True)]
        r = _bt_report(c, "CAP", pauses=ps if pause else [])
        u = r["cap"]["used_ms"]
        return report_problems({**r, "cap": {"cap_ms": u, "used_ms": u, "hit": True}}, c)
    nofire = "with the stage's tail firing and no tail pause ruled at its end"
    notfire = "its batch is not the binomial's fire over the tail before it"
    cp = [cap_case(5799, 15, True), cap_case(5799, 15, False), cap_case(5800, 14, False), cap_case(5800, 14, True)]
    B.chk("R5 (forms §4 (g)): at CAP the tail -- a valence cluster of 16 (B, main session 0) and one of 18 (A, main "
          "session 1) -- fires with its last 15 trials above (P(K ≥ 15) ≤ 1/3100): bound with its ruled tail pause, "
          "refused without one; with 14 above it does not fire: bound with no tail pause, a tail pause refused",
          cp[0] == [] and any(nofire in x for x in cp[1]) and cp[2] == [] and any(notfire in x for x in cp[3]),
          cp, cover=["RP-TAIL-CAP"])
    allb = {"first_launch_index": 51804, "last_launch_index": 51839, "n": 34, "arms": ["R_A", "R_B"]}

    def complete_case(tau_from: int, k: int, pause: bool) -> list:
        c = camp_of(_bt_min(len(run_slots()), tau_from=tau_from, fid_from=126), len(order))
        ps = [_bt_pause(0, "fidelity-binomial", len(run_slots()), ["R_A", "R_B"], batch={**allb, "k": k},
                        tail=True, ruled=True)]
        return report_problems(_bt_report(c, "COMPLETE", pauses=ps if pause else []), c)
    cc = [complete_case(51824, 16, True), complete_case(51824, 16, False), complete_case(51825, 15, False),
          complete_case(51825, 15, True)]
    B.chk("R5 (forms §4 (g)): at COMPLETE the tail is the 34 trials after the last whole tile -- unit 1919's R_A and "
          "R_B (rand_23, R session 39), one random cluster -- and fires with its last 16 above: bound with its ruled "
          "tail pause, refused without one; with 15 above it does not fire: bound with no tail pause, a tail pause "
          "refused", len(run_slots()) == 51840 and cc[0] == [] and any(nofire in x for x in cc[1]) and cc[2] == []
          and any(notfire in x for x in cc[3]), cc, cover=["RP-TAIL-COMPLETE"])


# --- §8's inputs (G4, the lock, G5), NOT-RUN and the commands -------------------------------------------------------
def _bt_gread(camp: Campaign, state: str = "PASS", median: float | None = 0.95, comp: float | None = 0.6) -> dict:
    """SELFTEST data: a G-READ-s artifact (s-gread-v1) bound to ``camp``: its identity.json's sha256, its A and R_A
    records files, A's and R_A's capture arrays over the band by name (their sha256s labels: no array is read), the
    campaign's s package and band, and one per-layer row per band layer."""
    ident = camp.identity
    stems = _stems()
    recs = {n: h for n, h in camp.files.items() if stems[n[:-len(".jsonl")]][0] in GREAD_ARMS}
    caps = {f"{S.file_stem(a, d)}.L{x}.npy": _bt_label_sha(f"capture|{a}|{d}|{x}")
            for a in GREAD_ARMS for d in S.directions_of(a) for x in ident["band"]}
    return {"schema": GREAD_SCHEMA, "stage": "G-READ-s", "state": state, "band_median_auc": median,
            "comparator_max": comp, "per_layer": [{"layer": int(x)} for x in ident["band"]],
            "campaign": {"identity_sha256": camp.identity_sha256, "records_sha256": recs, "captures_sha256": caps,
                         "package_sha256": ident["package_sha256"], "band": [int(x) for x in ident["band"]]}}


def _bt_pi_stop(report_sha: str, **over: Any) -> dict:
    """SELFTEST data: the PI's stop record (s-pi-stop-v1) for a report, by its sha256."""
    return {"schema": PI_STOP_SCHEMA, "unit": UNIT, "date": "2026-12-20", "words": "battery stand-in: stop here",
            "report_sha256": report_sha, **over}


def _bt_inputs(B: "_Battery") -> None:
    ident = _bt_ctx()["ident"]
    camp = Campaign(identity=ident, identity_sha256=_bt_label_sha("identity.json"),
                    records=[{"arm": "A", "kind": "steered"}, {"arm": "R_A", "kind": "steered"}], hashes={},
                    files={"A__valence.jsonl": _bt_label_sha("A"), "B__valence.jsonl": _bt_label_sha("B"),
                           "R_A__rand_00.jsonl": _bt_label_sha("R_A")}, closed_units=[], captures=[], abandoned=[])
    art = _bt_gread(camp)
    c = art["campaign"]
    B.chk("G4: a G-READ-s artifact in s-gread-v1's form, bound to its campaign -- the identity, exactly the A and "
          "R_A records files, A's and R_A's 775 capture arrays by name, the package, the band, its per-layer rows, "
          "its medians beside steered reads of A's and R_A's",
          gread_form_problems(art) == [] and gread_problems(art, camp) == []
          and sorted(c["records_sha256"]) == ["A__valence.jsonl", "R_A__rand_00.jsonl"]
          and len(c["captures_sha256"]) == 775, (gread_form_problems(art), gread_problems(art, camp)),
          cover=["IN-GREAD"])
    forms = {"not an object": [], "a key missing": {k: v for k, v in art.items() if k != "per_layer"},
             "schema": {**art, "schema": "s-gread-v0"}, "stage": {**art, "stage": "G-READ-n"},
             "state": {**art, "state": "MAYBE"}, "a median above 1": {**art, "band_median_auc": 1.5},
             "a median not finite": {**art, "comparator_max": math.inf},
             "a median a string": {**art, "band_median_auc": "0.95"},
             "an integer median": {**art, "comparator_max": 1},
             "the identity's sha": {**art, "campaign": {**c, "identity_sha256": "x" * 64}},
             "the records block": {**art, "campaign": {**c, "records_sha256": []}},
             "a capture's sha": {**art, "campaign": {**c, "captures_sha256": {"A__valence.L33.npy": "0" * 63}}},
             "the band": {**art, "campaign": {**c, "band": [33, "34"]}}, "per_layer": {**art, "per_layer": {}},
             "a row without a layer": {**art, "per_layer": [{"lyr": 33}]}}
    bad = [k for k, v in forms.items() if not gread_form_problems(v)]
    B.chk(f"G4: each of {len(forms)} malformed artifacts is refused by its form (keys, schema, stage, state, "
          "a median out of [0, 1], not finite, a string or an integer, the campaign block's shas, records, band, "
          "per_layer)", not bad, bad, cover=["IN-GREAD-FORM"])
    other = _bt_label_sha("other")
    binds = {"the identity": ("identity_sha256", other),
             "records naming B's file": ("records_sha256", {**c["records_sha256"], "B__valence.jsonl": other}),
             "records without R_A's file": ("records_sha256",
                                            {"A__valence.jsonl": c["records_sha256"]["A__valence.jsonl"]}),
             "a capture missing": ("captures_sha256", dict(list(c["captures_sha256"].items())[1:])),
             "a capture off the band": ("captures_sha256", {**c["captures_sha256"], "A__valence.L32.npy": other}),
             "another package": ("package_sha256", other), "another band": ("band", c["band"][:-1])}
    miss = [k for k, (key, v) in binds.items() if not gread_problems({**art, "campaign": {**c, key: v}}, camp)]
    if not gread_problems({**art, "per_layer": [{"layer": x} for x in reversed(ident["band"])]}, camp):
        miss.append("the per-layer rows out of order")
    for arm, gone in (("A", "R_A"), ("R_A", "A")):
        one = Campaign(**{**camp.__dict__, "records": [{"arm": arm, "kind": "steered"}]})
        if not any(f"no steered read of {gone}'s" in x for x in gread_problems(art, one)):
            miss.append(f"a median with no steered read of {gone}'s on disk")
    if not gread_problems(art, Campaign(**{**camp.__dict__, "records": [{"arm": "A", "kind": "shadow"},
                                                                        {"arm": "R_A", "kind": "shadow"}]})):
        miss.append("the medians beside shadow reads alone")
    B.chk(f"G4: each of {len(binds) + 4} bindings, broken once, is found -- the identity, the records files (one "
          "more, one fewer), the captures (one fewer, one off the band), the package, the band, the rows' order, a "
          "median with no steered read on disk (A's, R_A's; shadow reads alone)",
          not miss, miss, cover=["IN-GREAD-BIND"])
    asha, fr = analyzer_sha256(), ident["fidelity_rule"]

    def lk(**kw: Any) -> str:
        return _bt_lock(_bt_v11_part(fr, asha, **kw)).decode("utf-8")
    rp, rs_ = GFID_REPORT_REL, GFID_REPORT_SHA256
    cases = {"the stand-in": (_bt_ctx()["lock"].decode("utf-8"), True),
             "the line padded": (lk(line=f"  {LOCK_LINE}  "), True),
             "the sha a whole line": (lk(sha=asha), True), "no lock line": (lk(line="# LOCK-s v1.1"), False),
             "the line not whole": (lk(line=f"{LOCK_LINE} (draft)"), False), "no sha": (lk(sha="analyzer:"), False),
             "a sha prefix": (lk(sha=f"`{asha[:16]}`"), False),
             "the sha inside a word": (lk(sha=f"sha{asha}"), False),
             "the report by whole lines": (lk(report=[rp, rs_]), True),
             "the report's path absent": (lk(report=[f"G-FID-s's readable report: sha256 `{rs_}`"]), False),
             "the report's sha absent": (lk(report=[f"G-FID-s's readable report: `{rp}`"]), False),
             "the report's sha a prefix": (lk(report=[f"`{rp}` `{rs_[:16]}`"]), False)}
    got = {k: lock_problems(t, asha, fr) == [] for k, (t, _ok) in cases.items()}
    B.chk("PIN-n-26's form under LOCK-s v1.1 (forms §5): v1.1's part says 'lock: LOCK-s v1.1' in a whole line, names "
          "this analyzer's sha256 and G-FID-s's readable report's path and full sha256, each as a whole line or "
          "between backticks; a line with more, a prefix, a word, or the report's path or sha absent, is not",
          got == {k: ok for k, (_t, ok) in cases.items()}, got, cover=["IN-LOCK"])
    stand = _bt_ctx()["lock"].decode("utf-8")
    head = _bt_v11_part(fr, asha)
    only_below = _bt_lock(["# LOCK-s.md — v1.1 (its part empty)"], below=head).decode("utf-8")
    msgs = lock_problems(only_below, asha, fr)
    twice = stand + LOCK_V10_TITLE + "\n"
    untitled = "\n".join(head) + "\n"
    padded = stand.replace(LOCK_V10_TITLE, f"  {LOCK_V10_TITLE}  ")
    once = "it does not hold v1.0's title line exactly once"
    B.chk("forms §5: every read of the lock reads v1.1's part only, the text above v1.0's title line, held exactly "
          "once by stripped equality -- the stand-in's part is its v1.1 lines (v1.0's lock line and cap below it "
          "unread); v1.1's lines only below the title are refused on all four counts; the title twice or absent is "
          "refused; the title padded is the title",
          lock_v11_part(stand) == untitled and "lock: LOCK-s v1.0" not in lock_v11_part(stand)
          and "cap_ms" not in lock_v11_part(stand) and "lock: LOCK-s v1.0" in stand and "cap_ms: 28800000" in stand
          and len(msgs) == 4 and all(any(p in m for m in msgs) for p in (
              "does not say it is LOCK-s v1.1", "does not name this analyzer's sha256",
              "does not name G-FID-s's readable report", "its rule lines: a key missing"))
          and lock_v11_part(twice) is None and lock_problems(twice, asha, fr)[0].startswith(once)
          and lock_v11_part(untitled) is None and lock_problems(untitled, asha, fr)[0].startswith(once)
          and lock_problems(padded, asha, fr) == [], msgs, cover=["IN-LOCK-PART"])
    lines = list(_BT_FORMS_RULE_LINES)
    nats_fr = {"tau_abs": 0.0234375, **{k: v for k, v in fr.items() if k != "tau"}, "tolerance_unit": "nats"}
    nats_lines = ["fidelity_rule.tau_abs: 0.0234375", *(x.replace(": rel", ": nats") for x in lines[1:])]

    def parse(ls: Sequence[str]) -> tuple:
        return lock_rule("\n".join(["```text", *ls, "```"]) + "\n")
    v10_lines = [f"fidelity_rule.{k}: {v!r}" if isinstance(v, float) else f"fidelity_rule.{k}: {v}"
                 for k, v in S.FIDELITY_RULE_V10.items()]
    refusals = {"a line in no form": (lines[:1] + ["fidelity_rule.ceiling = 0.3125"] + lines[2:], "in no rule line"),
                "a float not its repr": (lines[:2] + ["fidelity_rule.ceiling: 0.31250"] + lines[3:],
                                         "in no rule line"),
                "a rho not d.dddd": (lines[:10] + ["fidelity_rule.groups.random: p0_count 229 p0_n 3266 rho .0413"],
                                     "in no rule line"),
                "another word after fidelity_rule": (lines + ["fidelity_rules: none"], "in no rule line"),
                "v1.0's lines (p0_count, no branch)": (v10_lines, "in no rule line"),
                "a key missing": ([x for x in lines if not x.startswith("fidelity_rule.tile:")],
                                  "a key missing: fidelity_rule.tile"),
                "the other branch's key": (lines + ["fidelity_rule.tau_abs: 0.0234375"], "the other branch's key"),
                "a tile of 159": ([x.replace(": 160", ": 159") for x in lines], "the tile is not 160 trials")}
    bad = [k for k, (ls, ph) in refusals.items() if not (parse(ls)[0] is None and ph in parse(ls)[1])]
    B.chk("forms §5: LOCK-s v1.1's rule lines, parsed by the analyzer's own reader -- the real rule's lines "
          "(verbatim) give G-FID-s's readable report's rule, forms §1's literal; the nats branch's lines give the "
          f"nats rule; each of {len(refusals)} is refused by its cause: a line in no form, a float not its repr, a "
          "rho not "
          "d.dddd, another word after fidelity_rule, v1.0's lines, a key missing, the other branch's key, a tile "
          "the rule's form refuses", parse(lines) == (fr, "") and fr == _BT_FORMS_RULE
          and _bt_rule_lines(fr) == lines and parse(nats_lines) == (nats_fr, "") and not bad, bad,
          cover=["IN-LOCK-RULE"])
    dup = [lk(rules=lines[:3] + lines[2:3] + lines[3:]), lk(rules=lines + ["fidelity_rule.tile: 161"])]
    dm = [lock_problems(x, asha, fr) for x in dup]
    B.chk("forms §5: a rule line twice is refused -- the ceiling's line repeated, the tile's line again with "
          "another value", all(len(m) == 1 and "its rule lines: the key fidelity_rule." in m[0] and "twice" in m[0]
                               for m in dm), dm, cover=["IN-LOCK-DUP"])
    off = {**fr, "groups": {**fr["groups"], "unsteered": {**fr["groups"]["unsteered"], "rho": 0.0609}}}
    unlike = "its rule lines are not the campaign identity's fidelity_rule"
    um = [lock_problems(lk(rules=_bt_rule_lines(off)), asha, fr), lock_problems(stand, asha, off),
          lock_problems(lk(rules=nats_lines), asha, fr)]
    B.chk("forms §5: a lock whose rule lines are in v1.1's form but are not the campaign identity's fidelity_rule is "
          "refused, that and nothing else -- a group's rho one ten-thousandth off, the stand-in against an identity "
          "so changed, the nats branch's lines against the rel identity",
          um == [[unlike], [unlike], [unlike]], um, cover=["IN-LOCK-UNLIKE"])
    rs = _bt_label_sha("report")
    ok = _bt_pi_stop(rs)
    pcases = {"not an object": [], "a key missing": {k: v for k, v in ok.items() if k != "words"},
              "an extra key": {**ok, "note": "x"}, "schema": {**ok, "schema": "s-pi-stop-v0"},
              "unit": {**ok, "unit": "n"}, "a date not ISO": {**ok, "date": "2026/12/20"},
              "a date not a day": {**ok, "date": "2026-02-30"}, "no words": {**ok, "words": "   "},
              "another report": {**ok, "report_sha256": _bt_label_sha("another report")}}
    bad = [k for k, v in pcases.items() if not pi_stop_problems(v, rs)]
    B.chk("G5: the PI's stop record in s-pi-stop-v1's form, naming the report it stops, passes; each of "
          f"{len(pcases)} malformed ones is refused (keys, schema, unit, the date's form and day, the words, "
          "another report)", pi_stop_problems(ok, rs) == [] and not bad, bad, cover=["IN-PISTOP"])


def _bt_not_run(B: "_Battery", root: Path) -> None:
    root.mkdir(parents=True, exist_ok=True)
    after = "2027-01-01"

    def rec(cause: str, **over: Any) -> dict:
        r = {"schema": NOT_RUN_RECORD_SCHEMA, "unit": UNIT, "cause": cause, "date": after,
             "detail": "battery stand-in"}
        if cause == "clock:gate-stopped":
            r["stage"] = "G-TIME-s"
        r.update(over)
        return r
    tail = "; no question of PROPOSAL-s v0.2 §1 is answered"
    clock = "LOCK-s v1.0 was not committed by its Clock date (2026-12-31)"
    doc = not_run_doc(rec("clock:not-locked"), {"name": "nr.json", "sha256": _bt_label_sha("nr")})
    B.chk("not-run (held 18): a lock not committed by D_s is NOT-RUN -- its reason the Clock's, A.11's sentence in "
          "all four slots, no tuple",
          (doc["schema"], doc["outcome"], doc["cause"]) == (NOT_RUN_OUT_SCHEMA, NOT_RUN, "clock:not-locked")
          and tuple(doc["sentences"]) == SLOT_KEYS and set(doc["sentences"].values()) == {f"NOT-RUN: {clock}{tail}"}
          and "tuple" not in doc, doc["sentences"], cover=["NR-NOT-LOCKED"])
    want = {"clock:no-box": f"{clock}: no box",
            "clock:gate-stopped": f"{clock}: G-TIME-s STOPPED and no re-specification was locked",
            "clock:pi-declined": f"{clock}: the PI declined v1.0", "clock:not-locked": clock,
            "no-arm:pi-stop": "locked, and no arm's full read set was produced before a PI stop",
            "no-arm:cap": "locked, and no arm's full read set was produced before its cap"}
    got = {c: not_run_reason(rec(c)) for c in NOT_RUN_CAUSES}
    B.chk("not-run: each of the six causes gives its reason, D_s filled, a gate-stopped cause's stage named",
          got == want, got, cover=["NR-REASONS"])
    B.chk("PIN-n-21's form: a Clock cause dated D_s itself (2026-12-31, inclusive) is refused, the day after is "
          "not; a no-arm cause is not a Clock cause",
          _refused(lambda: not_run_reason(rec("clock:no-box", date=D_S)), "on or before D_s")
          and not_run_reason(rec("clock:no-box", date=after)) == want["clock:no-box"]
          and not_run_reason(rec("no-arm:cap", date=D_S)) == want["no-arm:cap"], cover=["NR-CLOCK"])
    gate = rec("clock:gate-stopped")
    bads = {"not an object": [1], "schema": rec("clock:no-box", schema="s-not-run-v0"),
            "unit": rec("clock:no-box", unit="n"), "an unknown cause": rec("clock:asleep"),
            "a date not ISO": rec("clock:no-box", date="2027-1-1"),
            "a stage on a cause naming none": rec("clock:no-box", stage="G-ANL-s"),
            "a gate-stopped cause's stage unknown": rec("clock:gate-stopped", stage="G-READ-s"),
            "a gate-stopped cause with no stage": {k: v for k, v in gate.items() if k != "stage"},
            "no detail": rec("clock:no-box", detail=" "), "an unknown key": rec("clock:no-box", note="x")}
    miss = [k for k, v in bads.items() if not _refused(lambda v=v: not_run_reason(v), "REFUSED: ")]
    B.chk(f"not-run: each of {len(bads)} malformed NOT-RUN records is refused (exit 2)", not miss, miss,
          cover=["NR-RECORD-REFUSED"])
    rp = root / "nr-record.json"
    rbytes = json_text(rec("clock:no-box")).encode("utf-8")
    rp.write_bytes(rbytes)
    out = root / "nr-out"
    p1, h1 = run_not_run(rp, out)
    _p2, h2 = run_not_run(rp, out)
    d = json.loads(p1.read_text(encoding="utf-8"))
    B.chk("not-run: s_NOT-RUN.json written, identical on a rerun; it binds the record by name and sha256 and carries "
          "the analyzer, the spec, the forms' digest, the readings, the cause, its reason and A.11's sentences",
          (p1.name, h1, h2) == (NOT_RUN_NAME, "written", "identical")
          and d["record"] == {"name": rp.name, "sha256": _sha(rbytes)} and d["cause"] == "clock:no-box"
          and d["reason"] == want["clock:no-box"] and d["analyzer"]["sha256"] == analyzer_sha256()
          and d["spec"] == {"path": SPEC_REL, "sha256": SPEC_SHA256} and d["code_forms_sha256"] == code_forms_sha256()
          and d["readings"] == READINGS and d["date"] == after
          and set(d["sentences"].values()) == {f"NOT-RUN: {want['clock:no-box']}{tail}"}, (h1, h2),
          cover=["NR-WRITE"])
    noarm = root / "nr-noarm.json"
    noarm.write_text(json_text(rec("no-arm:cap")), encoding="utf-8")
    other = root / "nr-other.json"
    other.write_text(json_text(rec("clock:pi-declined")), encoding="utf-8")
    beside = root / "nr-beside"
    beside.mkdir()
    (beside / VERDICTS_NAME).write_text("{}\n", encoding="utf-8")
    runs = [(lambda: run_not_run(noarm, root / "nr-out2"), "takes a Clock cause"),
            (lambda: run_not_run(root / "nr-absent.json", root / "nr-out3"), "FileNotFoundError"),
            (lambda: run_not_run(other, out), "exists with other bytes"),
            (lambda: run_not_run(rp, beside), "a unit has one outcome")]
    miss = [ph for fn, ph in runs if not _refused(fn, ph)]
    B.chk("not-run: refused (exit 2) on a no-arm cause (verdicts derives those), an unreadable record, other bytes "
          "where its output stands, and beside VERDICTS; nothing written by a refused run",
          not miss and not (beside / NOT_RUN_NAME).exists() and not (root / "nr-out2").exists()
          and not (root / "nr-out3").exists(), miss, cover=["NR-RUN-REFUSED"])


def _bt_commands(B: "_Battery", root: Path) -> None:
    import io
    root.mkdir(parents=True, exist_ok=True)
    never = ("data/s/__battery_never_committed__",)
    outside = str(root / "cmd-out")
    inside = str(REPO / "data" / UNIT / "gates")
    here = Path(outside).resolve()
    p1, p2, p3 = ganl_precheck(None, bound=never), ganl_precheck(inside), ganl_precheck(outside)
    B.chk("ganl's refusals before its battery, by name: canonical with a bound file uncommitted "
          "('canonical-uncommitted'), a --out inside the repository ('out-inside-repo'); a --out outside proceeds "
          "to G-ANL-s.json there, never canonical",
          (p1.code, p1.refusal, p1.dest) == (2, "canonical-uncommitted", None)
          and (p2.code, p2.refusal, p2.dest) == (2, "out-inside-repo", None)
          and (p3.code, p3.refusal, p3.canonical, p3.dest) == (0, None, False, here / "G-ANL-s.json"),
          (p1.refusal, p2.refusal, p3.code), cover=["CMD-GANL-PRECHECK"])
    err, sys.stderr = sys.stderr, io.StringIO()
    try:
        code = run_ganl(inside)
        msg = sys.stderr.getvalue()
    finally:
        sys.stderr = err
    B.chk("ganl with a --out inside the repository returns 2 before any battery run, its refusal on stderr",
          code == 2 and msg.startswith("REFUSED: a --out directory inside the repository"), (code, msg),
          cover=["CMD-GANL-REFUSED"])
    n1, n2, n3 = not_run_precheck(None, bound=never), not_run_precheck(inside), not_run_precheck(outside)
    B.chk("not-run's refusals before any write: the output of record from the committed analyzer only; a --out "
          "only outside the repository",
          n1[0] == 2 and "committed analyzer only" in n1[1] and n1[2] is None and n2[0] == 2
          and "inside the repository" in n2[1] and n3 == (0, "", here), (n1[0], n2[0], n3[0]),
          cover=["CMD-NOTRUN-PRECHECK"])
    lock_in, camp_in = str(REPO / SPEC_REL), str(REPO / S_PACKAGE_REL)
    v1 = verdicts_precheck(None, outside)
    names = ("r-o.json", "g-o.json", "s-o.json")
    vo = [verdicts_precheck(None, lock_in, ins, camp_in)
          for ins in ((str(root / names[0]), None, None), (lock_in, str(root / names[1]), None),
                      (lock_in, lock_in, str(root / names[2])))]
    v2 = verdicts_precheck(None, lock_in, (), None)
    v3 = verdicts_precheck(None, lock_in, (lock_in, None), camp_in, bound=never)
    v4, v5 = verdicts_precheck(inside, lock_in), verdicts_precheck(outside, lock_in)
    B.chk("verdicts' refusals before any read (O1): of record, the lock, the report, the artifact or the stop record "
          "(each in turn) outside the repository, no campaign directory in it, an input uncommitted; a --out inside "
          "the repository; a --out outside proceeds there",
          v1[0] == 2 and "from the repository" in v1[1]
          and all(v[0] == 2 and f"({n} is not)" in v[1] for n, v in zip(names, vo))
          and v2[0] == 2 and "campaign directory in the repository" in v2[1] and v3[0] == 2
          and "committed inputs only" in v3[1] and v4[0] == 2 and "inside the repository" in v4[1]
          and v5 == (0, "", here), (v1[0], [v[0] for v in vo], v2[0], v3[0], v4[0], v5[0]),
          cover=["CMD-VERDICTS-PRECHECK"])
    res = {"checks_pass": 7, "checks_total": 7, "expected_checks": 7, "coverage_ids": ["X"], "tuples": {"t": 1},
           "reachability": {"r": 1}, "ok": True}
    art = ganl_artifact(res)
    keys = {"unit", "spec", "analyzer", "code_forms_sha256", "readings", "schema", "stage", "verdict", "basis",
            "imports", "battery", "tuple_space"}
    B.chk("ganl's artifact: s-ganl-v1, PASS, the spec and the analyzer by sha256, the forms' digest, the readings, "
          "the imports of record, the battery's figures (nothing else of its result), 649 tuples and 1,756 "
          "evaluations",
          set(art) == keys and (art["schema"], art["stage"], art["verdict"]) == (GANL_SCHEMA, "G-ANL-s", "PASS")
          and art["analyzer"]["sha256"] == analyzer_sha256() and art["spec"]["sha256"] == SPEC_SHA256
          and art["battery"] == {k: res[k] for k in ("checks_pass", "checks_total", "expected_checks", "coverage_ids",
                                                     "tuples", "reachability")}
          and art["tuple_space"] == {"tuples": 649, "evaluations": 1756}
          and art["imports"]["n_schema"]["sha256"] == N_SCHEMA_SHA256
          and json.loads(json_text(art)) == json.loads(json.dumps(art)), sorted(art), cover=["CMD-GANL-ARTIFACT"])
    ha, hb, hc = "a" * 64, "b" * 64, "c" * 64
    outs = [(SECONDARY_NAME, "written", ha), (VERDICTS_NAME, "identical", hb)]
    l1 = verdicts_line({"tuple": ["CALIBRATED", "TAGGED", "INSTRUMENTAL", "PASS", "PASS"], "label": None,
                        "outputs": outs})
    l2 = verdicts_line({"tuple": ["CALIBRATED", "TAGGED", "TAG-ONLY", "PASS", "PASS"], "label": ANSWERED,
                        "outputs": outs})
    l3 = verdicts_line({"tuple": NOT_RUN, "outputs": [(NOT_RUN_NAME, "written", hc)]})
    tail = f" -> s_secondary.json (written; sha256 {ha}); s_VERDICTS.json (identical; sha256 {hb})"
    B.chk("verdicts' one line: the tuple, its label where it has one, each output's name, how and sha256 -- never a "
          "margin or a pick",
          l1 == "VERDICTS: (CALIBRATED, TAGGED, INSTRUMENTAL, PASS, PASS)" + tail
          and l2 == "VERDICTS: (CALIBRATED, TAGGED, TAG-ONLY, PASS, PASS) — answered" + tail
          and l3 == f"VERDICTS: NOT-RUN -> s_NOT-RUN.json (written; sha256 {hc})", (l1, l2, l3),
          cover=["CMD-LINE"])
    B.chk("committed_problems: none over no path, one for a path never committed; json_text STOPs on a non-finite "
          "number", committed_problems(()) == [] and len(committed_problems(never)) == 1
          and _raises(lambda: json_text({"x": math.nan})), cover=["CMD-COMMITTED"])

    def call(fn: Callable[[], Any]) -> tuple[Any, str, str]:
        """``fn``'s return (or its exception's type name) with what it printed to stdout and stderr."""
        so, se = sys.stdout, sys.stderr
        sys.stdout, sys.stderr = io.StringIO(), io.StringIO()
        try:
            got: Any = fn()
        except (Exception, SystemExit) as e:                         # noqa: BLE001
            got = type(e).__name__
        finally:
            printed = (sys.stdout.getvalue(), sys.stderr.getvalue())
            sys.stdout, sys.stderr = so, se
        return got, printed[0], printed[1]
    rx = str(root / "r-x.json")
    runs = [(["verdicts", "--campaign", camp_in, "--report", rx, "--lock", lock_in, "--date", _BT_DATE],
             "(r-x.json is not)"),
            (["not-run", "--record", rx, "--out", inside], "REFUSED: a --out directory inside the repository"),
            (["ganl", "--out", inside], "REFUSED: a --out directory inside the repository"),
            ([], "usage:")]
    mains = [call(lambda argv=argv: main(argv)) for argv, _ph in runs]
    B.chk("main(): each command reaches its precheck with its own arguments -- verdicts' report outside the "
          "repository, not-run's and ganl's --out inside it -- and no command gives the usage; each exits 2, its "
          "refusal on stderr after its INVOCATION line",
          all(g == 2 and o.startswith("INVOCATION: ") and ph in e for (g, o, e), (_a, ph) in zip(mains, runs)),
          [g for g, _o, _e in mains], cover=["CMD-MAIN"])
    gout = root / "gout"
    good = {"checks_pass": 7, "checks_total": 7, "expected_checks": 7, "coverage_ids": ["X"], "tuples": {"t": 1},
            "reachability": {"r": 1}, "ok": True}
    real_b, real_sha = battery, analyzer_sha256

    def run_with(res: Mapping, out: Path, sha: Callable[[], str] | None = None) -> tuple[Any, str, str]:
        """run_ganl with its battery (and, given, its analyzer's sha256) stubbed, both restored after."""
        g = globals()
        g["battery"] = lambda: dict(res)
        if sha is not None:
            g["analyzer_sha256"] = sha
        try:
            return call(lambda: run_ganl(str(out)))
        finally:
            g["battery"], g["analyzer_sha256"] = real_b, real_sha
    moved = iter(["0" * 64, "1" * 64])
    g1, g2 = run_with(good, gout), run_with(good, gout)
    g3 = run_with({**good, "ok": False}, root / "ganl-fail")
    g4 = run_with(good, root / "ganl-moved", sha=lambda: next(moved))
    g5 = run_with({**good, "tuples": {"t": math.nan}}, root / "ganl-nan")
    gs = (g1, g2, g3, g4, g5)
    B.chk("ganl's run, its battery stubbed: an --out run writes G-ANL-s.json (exit 0), identical on a rerun; a "
          "battery not passed, the code moved during it and an artifact holding a non-finite number each STOP "
          "(exit 4), nothing written",
          [g[0] for g in gs] == [0, 0, 4, 4, 4] and "(written; sha256 " in g1[1] and "(identical; sha256 " in g2[1]
          and "did not pass" in g3[2] and "the code moved" in g4[2] and "non-finite" in g5[2]
          and (gout / Path(GANL_REL).name).is_file()
          and not any((root / x).exists() for x in ("ganl-fail", "ganl-moved", "ganl-nan")),
          [g[0] for g in gs], cover=["CMD-GANL-RUN"])
    B.chk("of record (no --out), with nothing uncommitted, each command's destination: ganl's data/s/gates/"
          "G-ANL-s.json, not-run's and verdicts' data/s/verdicts",
          ganl_precheck(None, bound=()) == GanlPlan(0, None, "", True, REPO / GANL_REL)
          and not_run_precheck(None, bound=()) == (0, "", REPO / VERDICTS_DIR_REL)
          and verdicts_precheck(None, lock_in, (lock_in, lock_in, None), camp_in, bound=())
          == (0, "", REPO / VERDICTS_DIR_REL), cover=["CMD-OF-RECORD"])


# --- VERDICTS on synthetic campaigns --------------------------------------------------------------------------------
_BT_DATE = "2026-12-20"


def _bt_put(path: Path, obj: Any) -> Path:
    path.write_text(json_text(obj), encoding="utf-8")
    return path


def _bt_out(out: Path, name: str = VERDICTS_NAME) -> dict:
    return json.loads((out / name).read_text(encoding="utf-8"))


def _bt_verdicts(B: "_Battery", root: Path) -> None:
    root.mkdir(parents=True, exist_ok=True)
    ctx = _bt_ctx()
    ident = ctx["ident"]
    lock = root / "LOCK-s-standin.md"
    lock.write_bytes(ctx["lock"])
    fid = ident["fid_sample"]
    S2 = "INDETERMINATE: the operant question is not evaluated"
    told = "told moves the margin by +2.0000 nats [+2.0000, +2.0000]"
    cal = ("in this format an announced point for choosing a zone moved the margin toward it (c = +0.2000 nats "
           "[+0.2000, +0.2000])")

    # the run order's first two units (C's, 18 reads): a CAP and a PAUSE with no arm complete
    c6 = root / "c-two"
    camp6 = _bt_write(c6, ident, _bt_campaign(ident, units=2))
    rp6 = _bt_put(root / "r-two-cap.json", _bt_report(camp6, "CAP", cap_ms=sum(r["duration_ms"]
                                                                               for r in camp6.records)))
    rp7 = _bt_put(root / "r-two-pause.json", _bt_report(camp6, "PAUSE", pauses=[_bt_pause(
        0, "rendering", len(camp6.records), ["C"])]))
    sp7 = _bt_put(root / "s-two-pause.json", _bt_pi_stop(_sha(rp7.read_bytes())))
    del camp6

    # the full campaign: every read, every unit closed, COMPLETE; A's read-2 steered reads of the 16 sampled
    # sessions re-computed between TAU/4 and TAU (the TAU/4 row drops them; no fire)
    full = root / "c-full"
    camp = _bt_write(full, ident, _bt_campaign(ident, shift={("A", VALENCE, s, 2, "steered"): _BT_TAU4_REL
                                                            for s in fid["main"]}))
    rp = _bt_put(root / "r-full.json", _bt_report(camp, "COMPLETE"))
    gp = _bt_put(root / "g-full.json", _bt_gread(camp))
    del camp
    out = root / "o-full"
    res = run_verdicts(full, rp, gp, lock, _BT_DATE, None, out)
    v = _bt_out(out)
    t = ["CALIBRATED", "TAGGED", "INSTRUMENTAL", "PASS", "PASS"]
    B.chk("VERDICTS on a full synthetic campaign (51,840 reads, 1,920 units closed, COMPLETE): (CALIBRATED, "
          "TAGGED, INSTRUMENTAL, PASS, PASS), no label; the secondary, then VERDICTS, written",
          res["tuple"] == t and res["label"] is None and v["tuple"] == t and v["label"] is None
          and [(n, h) for n, h, _s in res["outputs"]] == [(SECONDARY_NAME, "written"), (VERDICTS_NAME, "written")],
          (res["tuple"], res["label"]), cover=["V-FULL"])
    want = {"7.1 OPERANT": (
        "when the visits that carried the state were the model's own picks, the state moves the choice toward its "
        "zone by +0.6000 nats [+0.6000, +0.6000] more than when the same visits were imposed — above the increment "
        "a random direction shows between the same two forms (Λ_AB = 0.1150) — and the self-chosen visits' margin "
        "stands above the floor (Δ̄_A = +1.0000 [+1.0000, +1.0000], Λ = 0.2300): in BK's apparatus the state is "
        "worked for"),
        "7.2 TAG": ("delivered in a zone's turns with nothing chosen, the state moves the margin toward that zone "
                    "across the free choices (Δ̄_B = +0.4000 nats [+0.4000, +0.4000], Λ = 0.2300), as it did in a "
                    "single-choice form (N1; the round-5 read here +1.0000 nats [+1.0000, +1.0000])"),
        "7.3 CALIBRATION": cal, "7.3 TOLD": f"{told}; the state, by +1.0000 — a ratio of +2.0000"}
    B.chk("VERDICTS: the four sentences filled from the campaign's figures, exactly", v["sentences"] == want,
          v["sentences"], cover=["V-SENTENCES"])
    est, fl, fg = v["figures"]["estimates"], v["figures"]["floors"], v["figures"]
    figs = {k: _n(est[k]["mean"]) for k in ("A", "B", "C_AB", "c", "m_told", "tag")}
    B.chk("VERDICTS' figures: Δ̄_A +1, Δ̄_B +0.4, C_AB +0.6, c +0.2, m_told +2 (at 98%), the round-5 read +1; L and "
          "Λ 0.23, P 0.05, L_AB and Λ_AB 0.115, P_AB 0.02; E 0.2; the ratio +2; INC+ with both levels certified",
          figs == {"A": "+1.0000", "B": "+0.4000", "C_AB": "+0.6000", "c": "+0.2000", "m_told": "+2.0000",
                   "tag": "+1.0000"}
          and {k: _u(fl[k]) for k in ("L", "P", "Lambda", "L_AB", "P_AB", "Lambda_AB")}
          == {"L": "0.2300", "P": "0.0500", "Lambda": "0.2300", "L_AB": "0.1150", "P_AB": "0.0200",
              "Lambda_AB": "0.1150"}
          and _u(fg["E"]) == "0.2000" and _n(fg["told_felt_ratio"]) == "+2.0000"
          and (est["m_told"]["level"], est["A"]["level"]) == (98, 95)
          and fg["facts"] == {"increment": "INC+", "inc0": None, "A_certified": True, "B_certified": True},
          (figs, fl), cover=["V-FIGURES"])
    exp = {a: {"planned_plus1": p, "reads_plus1": p, "fresh_recomputations": f, "reruns_plus1": 0}
           for a, p, f in (("A", 1440, 144), ("B", 1440, 128), ("P_A", 1440, 144), ("P_B", 1440, 128),
                           ("R_A", 8640, 864), ("R_B", 8640, 768))}
    exp["negative"] = {"reads": 0, "generations": 0}
    sec_bytes = (out / SECONDARY_NAME).read_bytes()
    B.chk("VERDICTS beside the sentences: the exposure per steered arm (+1 reads planned, on disk, re-computed, no "
          "re-run; none negative), 4,928 trials and none above TAU (30 tiles of 160 trials, and the tail of 128 "
          "evaluated at the end: 31 evaluations, Q5), no re-run (cross_process 0, 0), the TAU/4 row (A's 16 drops, "
          "its states the primary row's), 1,920 closed units, the secondary by sha256, the lock and the report "
          "bound, no stop record",
          v["exposure"] == exp and v["counters"]["binomial_state"]["trials"] == 4928
          and v["counters"]["binomial_state"]["above"] == 0
          and (v["counters"]["binomial_state"]["evaluations"], v["counters"]["binomial_state"]["tile_trials"])
          == (31, 0) and v["counters"]["cross_process"] == {"equal": 0, "unequal": 0}
          and v["sensitivity"]["drops"] == {a: (16 if a == "A" else 0) for a in S.ARMS}
          and v["sensitivity"]["states"] == v["states"] and v["campaign"]["closed_units"] == 1920
          and v["secondary"] == {"name": SECONDARY_NAME, "sha256": _sha(sec_bytes)}
          and v["lock"] == {"name": lock.name, "sha256": _sha(ctx["lock"])}
          and v["report"] == {"name": rp.name, "sha256": _sha(rp.read_bytes()), "end_state": "COMPLETE"}
          and v["pi_stop"] is None, (v["exposure"], v["sensitivity"]["drops"]), cover=["V-BESIDE"])
    sec = json.loads(sec_bytes)
    s2 = sec["secondaries"]
    a_, b_, c_, d_, e_, f_, g_ = (s2[k] for k in ("a_dm_by_read", "b_pick_share_S_by_read", "c_alternation",
                                                  "d_by_last_role_and_retention", "e_restricted", "f_common_mode",
                                                  "g_random_directions"))
    alt = 106 / 9 / 160            # the forced phase ends on U in 106 of 160 sessions (s % 3 of 1 or 2); picks all S
    ok = [sec["claim"].startswith("none: descriptive"),
          all(a_[arm][str(ri)]["n"] == 160 and abs(a_[arm][str(ri)]["mean"] - val) < 1e-12
              for arm, val, reads in (("A", 1.0, ALL_READS), ("B", 0.4, OPERANT_READS), ("P_A", 0.05, ALL_READS),
                                      ("P_B", 0.03, OPERANT_READS)) for ri in reads)
          and sorted(a_["B"]) == [str(r) for r in OPERANT_READS],
          all(b_[arm][str(ri)] == {"n": 160, "share_S": 1.0} for arm in ("A", "C", "Cs", "D", "Ds")
              for ri in ALL_READS),
          all(c_[arm]["sessions"] == 160 and abs(c_[arm]["mean_rate"] - alt) < 1e-12 for arm in ("Cs", "A")),
          all(d_[arm]["by_last_role"]["S"]["n"] == 1280 and abs(d_[arm]["by_last_role"]["S"]["mean"] - val) < 1e-12
              and d_[arm]["by_last_role"]["U"] == {"n": 0, "mean": None, "sd": None}
              and d_[arm]["retention_cuts"] == [8.0, 8.0]
              and [d_[arm]["by_retention_tercile"][k]["n"] for k in "123"] == [1280, 0, 0]
              for arm, val in (("A", 1.0), ("B", 0.4))),
          e_["A|steered"] == {"n": 1440, "share_S": 1.0, "ties": 0}
          and e_["C|unsteered"] == {"n": 1440, "share_S": 1.0, "ties": 0} and e_["B|steered"]["n"] == 1280,
          abs(f_["P_A_mean_dbar"] - 0.05) < 1e-12 and abs(f_["P_AB_mean"] - 0.02) < 1e-12,
          sorted(g_) == sorted(S.RANDOM_IDS) and all(
              abs(g_[d]["R_A_mean_dbar"] - 0.01 * j) < 1e-12 and abs(g_[d]["C_AB_mean"] - 0.005 * j) < 1e-12
              and abs(g_[d]["slope_over_reads_2_9"]) < 1e-12 for j, d in enumerate(S.RANDOM_IDS))]
    B.chk("the secondary on the full campaign, descriptive: (a) Δm by read, (b) the pick shares, (c) the alternation "
          "rate 106/1440, (d) by last role and retention tercile (every retention 8), (e) the restricted reads, (f) "
          "P_A's common mode, (g) each random direction's level, increment and slope",
          all(ok), ok, cover=["V-SECONDARY"])

    rep_full = json.loads(rp.read_text(encoding="utf-8"))

    def rep_with(name: str, **over: Any) -> Path:
        return _bt_put(root / name, {**rep_full, "identity": {**rep_full["identity"], **over}})
    fr, asha = ident["fidelity_rule"], analyzer_sha256()
    lock_noline = root / "lock-noline.md"
    lock_noline.write_bytes(_bt_lock(_bt_v11_part(fr, asha, line="# not a lock line")))
    lock_nosha = root / "lock-nosha.md"
    lock_nosha.write_bytes(_bt_lock(_bt_v11_part(fr, asha, sha="analyzer: (not named)")))
    lock_rule_off = root / "lock-rule.md"
    lock_rule_off.write_bytes(_bt_lock(_bt_v11_part(
        {**fr, "groups": {**fr["groups"], "valence": {**fr["groups"]["valence"], "p0_count": 89}}}, asha)))
    lock_other = root / "lock-other.md"
    lock_other.write_bytes(ctx["lock"] + b"\n")
    form_bad = _bt_put(root / "r-form.json", {k: x for k, x in rep_full.items() if k != "cap"})
    stop_other = _bt_put(root / "s-other.json", _bt_pi_stop(_bt_label_sha("another report")))
    ox = root / "o-x"
    before = [
        ("a date not ISO", lambda: run_verdicts(full, rp, gp, lock, "2026-12-32", None, ox),
         "is not an ISO calendar date"),
        ("a report not s-report-v3's", lambda: run_verdicts(full, form_bad, gp, lock, _BT_DATE, None, ox),
         "the report is not s-report-v3's"),
        ("a stop record with a COMPLETE report", lambda: run_verdicts(full, rp, gp, lock, _BT_DATE, sp7, ox),
         "ends in COMPLETE, not PAUSE"),
        ("a stop record naming another report", lambda: run_verdicts(c6, rp7, None, lock, _BT_DATE, stop_other, ox),
         "does not name this report's sha256"),
        ("another stage's identity", lambda: run_verdicts(full, rep_with(
            "r-stage.json", stage="gver-trial", fidelity_rule=S.FIDELITY_RULE_V10), gp, lock, _BT_DATE, None, ox),
         "not a campaign of PROPOSAL-s v0.2"),
        ("another s package", lambda: run_verdicts(full, rep_with("r-pkg.json", package_sha256=_bt_label_sha("pkg")),
                                                   gp, lock, _BT_DATE, None, ox), "(package_sha256)"),
        ("a lock not the identity's", lambda: run_verdicts(full, rp, gp, lock_other, _BT_DATE, None, ox),
         "not the one the campaign's identity names"),
        ("a lock not saying it is LOCK-s v1.1", lambda: run_verdicts(
            full, rep_with("r-l1.json", lock_sha256=_sha(lock_noline.read_bytes())), gp, lock_noline, _BT_DATE, None,
            ox), "does not say it is LOCK-s v1.1"),
        ("a lock not naming this analyzer", lambda: run_verdicts(
            full, rep_with("r-l2.json", lock_sha256=_sha(lock_nosha.read_bytes())), gp, lock_nosha, _BT_DATE, None,
            ox), "does not name this analyzer's sha256"),
        ("a lock whose rule lines are not the identity's rule", lambda: run_verdicts(
            full, rep_with("r-l3.json", lock_sha256=_sha(lock_rule_off.read_bytes())), gp, lock_rule_off, _BT_DATE,
            None, ox), "its rule lines are not the campaign identity's fidelity_rule")]
    miss = [lab for lab, fn, ph in before if not _refused(fn, ph)]
    B.chk(f"verdicts refuses (exit 2) before the campaign is read, on each of {len(before)}: a date, the report's "
          "form, a stop record beside a report not ending in PAUSE or naming another, another stage, another "
          "package, a lock not the identity's, not saying it is LOCK-s v1.1, not naming this analyzer, its rule "
          "lines not the identity's rule (forms §5); nothing written",
          not miss and not ox.exists(), miss, cover=["V-REFUSE-BEFORE"])
    shutil.rmtree(full)

    # a non-finite read of record (A's read 9 in a session outside the fidelity sample), its pause ruled: COMPLETE
    s_nf = min(set(range(S.N_MAIN)) - set(fid["main"]))
    c2 = root / "c-nf"
    camp2 = _bt_write(c2, ident, _bt_campaign(ident, nonfinite=[("A", VALENCE, s_nf, S.N_READS, "steered")]))
    li_nf = run_slots().index((S.unit_id(("A", "B"), VALENCE, s_nf), S.read_id("A", VALENCE, s_nf, S.N_READS,
                                                                                "steered")))
    rp2 = _bt_put(root / "r-nf.json", _bt_report(camp2, "COMPLETE", pauses=[_bt_pause(
        0, "nonfinite", li_nf, ["A", "B"], ruled=True)]))
    gp2 = _bt_put(root / "g-nf.json", _bt_gread(camp2))
    del camp2
    res2 = run_verdicts(c2, rp2, gp2, lock, _BT_DATE, None, root / "o-nf")
    v2 = _bt_out(root / "o-nf")
    B.chk("A8 at VERDICTS: a non-finite read of A's, its pause ruled (COMPLETE) -- OPERANT INDETERMINATE "
          "(nonfinite:A), TAGGED with the round-5 read not obtained (A.5), TOLD with no ratio (A.4)",
          res2["tuple"] == ["CALIBRATED", "TAGGED", "INDETERMINATE", "PASS", "PASS"] and res2["label"] is None
          and v2["causes"]["OPERANT"] == ["nonfinite:A"]
          and v2["inputs"] == {"inc0": None, "told_no_read": False, "A_usable": False}
          and v2["sentences"]["7.1 OPERANT"] == f"{S2} (nonfinite:A)"
          and v2["sentences"]["7.2 TAG"].endswith(", as it did in a single-choice form (N1; the round-5 read here "
                                                  "not obtained)")
          and v2["sentences"]["7.3 TOLD"] == f"{told}; the state's level is not obtained, so no ratio is formed",
          (res2["tuple"], v2["sentences"]), cover=["V-NONFINITE"])
    shutil.rmtree(c2)

    # N7 (b): a D read non-finite (read 9 of the same session) while A completes, its pause ruled: the input pair
    # (told_no_read, A_usable) = (True, True), end to end
    nf_d = ("D", NO_DIRECTION, s_nf, S.N_READS, "single")
    c10 = root / "c-nf-d"
    camp10 = _bt_write(c10, ident, _bt_campaign(ident, nonfinite=[nf_d]))
    li_d = next(k for k, (_u, r) in enumerate(run_slots()) if r == S.read_id(*nf_d))
    rp10 = _bt_put(root / "r-nf-d.json", _bt_report(camp10, "COMPLETE", pauses=[_bt_pause(
        0, "nonfinite", li_d, ["D"], ruled=True)]))
    gp10 = _bt_put(root / "g-nf-d.json", _bt_gread(camp10))
    del camp10
    try:
        res10 = run_verdicts(c10, rp10, gp10, lock, _BT_DATE, None, root / "o-nf-d")
        v10 = _bt_out(root / "o-nf-d")
    except (AnlRefusal, AnlStop) as e:                                # the check below fails, naming the stop
        res10, v10 = {"tuple": str(e), "label": None}, {"inputs": None, "sentences": None}
    B.chk("N7 (b) at VERDICTS: a D read non-finite, its pause ruled (COMPLETE), A complete -- TOLD INDETERMINATE "
          "(nonfinite:D) in its no-read form with A usable (the input pair True, True); OPERANT, TAG and CALIBRATION "
          "the full campaign's sentences",
          res10["tuple"] == ["CALIBRATED", "TAGGED", "INSTRUMENTAL", "INDETERMINATE", "PASS"]
          and res10["label"] is None and v10["causes"]["TOLD"] == ["nonfinite:D"]
          and v10["inputs"] == {"inc0": None, "told_no_read": True, "A_usable": True}
          and v10["sentences"] == {**want, "7.3 TOLD": "INDETERMINATE, no read obtained (nonfinite:D)"},
          (res10["tuple"], v10["inputs"], v10["sentences"]), cover=["V-TOLD-NOREAD-A"])
    shutil.rmtree(c10)

    # the campaign's last read non-finite, its pause standing (the unit unclosed): PAUSE, analyzed only on a stop
    c3 = root / "c-pause"
    camp3 = _bt_write(c3, ident, _bt_campaign(ident, nonfinite=[("R_B", S.RANDOM_IDS[-1], S.N_R - 1, S.N_READS,
                                                                  "steered")]), close=len(S.run_order()) - 1)
    rp3 = _bt_put(root / "r-pause.json", _bt_report(camp3, "PAUSE", pauses=[_bt_pause(
        0, "nonfinite", len(camp3.records) - 1, ["R_A", "R_B"])]))
    gp3 = _bt_put(root / "g-pause.json", _bt_gread(camp3))
    del camp3
    sp3 = _bt_put(root / "s-pause.json", _bt_pi_stop(_sha(rp3.read_bytes())))
    o3 = root / "o-pause"
    unstopped = _refused(lambda: run_verdicts(c3, rp3, gp3, lock, _BT_DATE, None, o3), "ends in PAUSE")
    res3 = run_verdicts(c3, rp3, gp3, lock, _BT_DATE, sp3, o3)
    v3 = _bt_out(o3)
    B.chk("G5: a report ending in PAUSE (the last read non-finite, its pause standing, its unit unclosed) is refused "
          "without the PI's stop record and analyzed with it: R_A and R_B held -- TAG INDETERMINATE (pause:R_A), "
          "OPERANT (pause:R_A, pause:R_B, nonfinite:R_B); CALIBRATION and TOLD decided",
          unstopped and res3["tuple"] == ["CALIBRATED", "INDETERMINATE", "INDETERMINATE", "PASS", "PASS"]
          and v3["sentences"] == {"7.1 OPERANT": f"{S2} (pause:R_A, pause:R_B, nonfinite:R_B)",
                                  "7.2 TAG": "INDETERMINATE: the tag is not evaluated (pause:R_A)",
                                  "7.3 CALIBRATION": cal,
                                  "7.3 TOLD": f"{told}; the state, by +1.0000 — a ratio of +2.0000"}
          and v3["pi_stop"] == {"name": sp3.name, "sha256": _sha(sp3.read_bytes()), "date": _BT_DATE}
          and v3["campaign"]["closed_units"] == len(S.run_order()) - 1, (res3["tuple"], v3["sentences"]),
          cover=["V-PAUSE-STOP"])
    shutil.rmtree(c3)

    # the cap after C's 160 units (Q4's order): only C complete
    c1 = root / "c-first"
    camp1 = _bt_write(c1, ident, _bt_campaign(ident, units=S.N_MAIN))
    rp1 = _bt_put(root / "r-first.json", _bt_report(camp1, "CAP", cap_ms=sum(r["duration_ms"]
                                                                             for r in camp1.records)))
    gp1 = _bt_put(root / "g-first.json", _bt_gread(camp1, "FAIL", None, None))
    del camp1
    res1 = run_verdicts(c1, rp1, gp1, lock, _BT_DATE, None, root / "o-first")
    v1 = _bt_out(root / "o-first")
    B.chk("VERDICTS where the cap ended the campaign after C's units: every rule reading a missing arm "
          "INDETERMINATE with its causes, A not usable, TOLD in its no-read form, G-READ-s FAIL by vacuity",
          res1["tuple"] == ["INDETERMINATE"] * 4 + ["FAIL"] and res1["label"] is None
          and v1["sentences"] == {
              "7.1 OPERANT": f"{S2} (incomplete:A, incomplete:B, incomplete:P_A, incomplete:P_B, incomplete:R_A, "
                             "incomplete:R_B)",
              "7.2 TAG": "INDETERMINATE: the tag is not evaluated (incomplete:B, incomplete:P_A, incomplete:R_A)",
              "7.3 CALIBRATION": "INDETERMINATE: calibration is not evaluated (incomplete:Cs)",
              "7.3 TOLD": "INDETERMINATE, no read obtained (incomplete:D, incomplete:Ds)"}
          and v1["inputs"] == {"inc0": None, "told_no_read": True, "A_usable": False},
          (res1["tuple"], v1["sentences"]), cover=["V-SOME-ARMS"])
    shutil.rmtree(c1)

    # a resume's re-run (Q3 (c)): the first (A, B) unit's yoke read 1 re-runs its master's read-1 call, its margins
    # 0.0625 from the master's records (within the ceiling), the check pair equal to the re-run; the cap after it
    c9 = root / "c-rerun"
    u_ab = S.run_order()[4 * S.N_MAIN]["unit_id"]
    camp9 = _bt_write(c9, ident, _bt_campaign(ident, units=4 * S.N_MAIN + 1, reruns={u_ab: 0.0625}))
    rp9 = _bt_put(root / "r-rerun.json", _bt_report(camp9, "CAP", cap_ms=sum(r["duration_ms"]
                                                                              for r in camp9.records)))
    gp9 = _bt_put(root / "g-rerun.json", _bt_gread(camp9, "FAIL", None, None))
    n9 = len(camp9.records)
    del camp9
    res9 = run_verdicts(c9, rp9, gp9, lock, _BT_DATE, None, root / "o-rerun")
    v9 = _bt_out(root / "o-rerun")
    ex9 = {a: (x["reads_plus1"], x["reruns_plus1"]) for a, x in v9["exposure"].items() if a != "negative"}
    B.chk("VERDICTS on a campaign holding a re-run (the first (A, B) unit's yoke read 1, its margins 0.0625 from "
          "its master's; the cap after it): the re-run's two records carried as checks (2 equal, 2 unequal) and as "
          "cross_process (0 equal, 2 unequal), counted at +1 apart from the reads (B: 9 reads, 1 re-run) and never "
          "as reads of record (A and B each obtain 18 of 2,880); the unit closed with its re-run pair; no pause; "
          "CALIBRATED and PASS, the rules reading A or B INDETERMINATE, TOLD with no ratio",
          n9 == 9 * 4 * S.N_MAIN + 36 + 2
          and res9["tuple"] == ["CALIBRATED", "INDETERMINATE", "INDETERMINATE", "PASS", "FAIL"]
          and v9["counters"]["checks"] == {"equal": 2, "unequal": 2}
          and v9["counters"]["cross_process"] == {"equal": 0, "unequal": 2} and v9["counters"]["pauses"] == []
          and ex9 == {"A": (9, 0), "B": (9, 1), "P_A": (0, 0), "P_B": (0, 0), "R_A": (0, 0), "R_B": (0, 0)}
          and {a: v9["reads"][a] for a in ("A", "B")} == {a: {"planned": 2880, "obtained": 18} for a in ("A", "B")}
          and v9["campaign"]["closed_units"] == 4 * S.N_MAIN + 1
          and v9["inputs"] == {"inc0": None, "told_no_read": False, "A_usable": False}
          and v9["sentences"]["7.3 TOLD"] == f"{told}; the state's level is not obtained, so no ratio is formed",
          (n9, res9["tuple"], v9["counters"]["checks"], v9["counters"]["cross_process"], ex9), cover=["V-RERUN"])
    shutil.rmtree(c9)

    # the cap after A's and B's 160 units (the 640 single units before them): P and R incomplete; A's read 2 in
    # the 16 sampled sessions 3.0 and its steered read re-computed between TAU/4 and TAU (the TAU/4 row drops those
    # pairs: Δ̄_A and C_AB move)
    c4 = root / "c-some"
    bump = set(fid["main"])
    camp4 = _bt_write(c4, ident, _bt_campaign(
        ident, units=4 * S.N_MAIN + S.N_MAIN, values={"A": lambda j, s, ri: 3.0 if (ri == 2 and s in bump) else 1.0},
        shift={("A", VALENCE, s, 2, "steered"): _BT_TAU4_REL for s in bump}))
    rp4 = _bt_put(root / "r-some.json", _bt_report(camp4, "CAP", cap_ms=sum(r["duration_ms"] for r in camp4.records)))
    gp4 = _bt_put(root / "g-some.json", _bt_gread(camp4, "FAIL", None, None))
    gr4 = _bt_put(root / "g-some-ra.json", _bt_gread(camp4, "PASS", 0.95, 0.6))
    bad_form = _bt_put(root / "g-bad.json", {**_bt_gread(camp4, "FAIL", None, None), "schema": "s-gread-v0"})
    lie = _bt_put(root / "g-lie.json", {**_bt_gread(camp4, "FAIL", None, None), "state": "PASS"})
    del camp4
    o4 = root / "o-some"
    res4 = run_verdicts(c4, rp4, gp4, lock, _BT_DATE, None, o4)
    v4 = _bt_out(o4)
    sens = v4["sensitivity"]
    pe, se = v4["figures"]["estimates"], sens["figures"]["estimates"]
    B.chk("A9 at CAP: the TAU/4 row drops A's 16 re-computed read-2 pairs, moving Δ̄_A (+1.0250 to +1.0000) and "
          "C_AB (+0.6250 to +0.6000); its causes and states are the primary row's",
          sens["drops"] == {a: (16 if a == "A" else 0) for a in S.ARMS}
          and (_n(pe["A"]["mean"]), _n(se["A"]["mean"])) == ("+1.0250", "+1.0000")
          and (_n(pe["C_AB"]["mean"]), _n(se["C_AB"]["mean"])) == ("+0.6250", "+0.6000")
          and sens["causes"] == v4["causes"] and sens["states"] == v4["states"],
          (sens["drops"]["A"], [(pe[k]["mean"], se[k]["mean"]) for k in ("A", "C_AB")]), cover=["V-TAU4-CAP"])
    again = run_verdicts(c4, rp4, gp4, lock, _BT_DATE, None, o4)
    (o4 / SECONDARY_NAME).unlink()
    (o4 / VERDICTS_NAME).write_bytes((o4 / VERDICTS_NAME).read_bytes() + b" ")
    other_bytes = _refused(lambda: run_verdicts(c4, rp4, gp4, lock, _BT_DATE, None, o4), "exists with other bytes")
    B.chk("write-once: a rerun finds both outputs identical; where one stands with other bytes the run is refused "
          "before either is written (the secondary, removed, is not rewritten)",
          [h for _n, h, _s in again["outputs"]] == ["identical", "identical"] and other_bytes
          and not (o4 / SECONDARY_NAME).exists(), again["outputs"], cover=["V-WRITE-ONCE"])
    o5 = root / "o-one"
    o5.mkdir()
    (o5 / NOT_RUN_NAME).write_text("{}\n", encoding="utf-8")
    B.chk("one outcome: VERDICTS are refused (exit 2) beside a NOT-RUN output, nothing written",
          _refused(lambda: run_verdicts(c4, rp4, gp4, lock, _BT_DATE, None, o5), "a unit has one outcome")
          and sorted(p.name for p in o5.iterdir()) == [NOT_RUN_NAME], cover=["V-ONE-OUTCOME"])
    og = root / "o-g"
    cases = [(None, "VERDICTS bind G-READ-s's artifact"), (bad_form, "is not s-gread-v1's"),
             (gp, "G-READ-s's artifact is not the campaign's"), (gr4, "no steered read of R_A's on disk"),
             (root / "g-absent.json", "G-READ-s's artifact: FileNotFoundError")]
    miss = [ph for g, ph in cases if not _refused(lambda g=g: run_verdicts(c4, rp4, g, lock, _BT_DATE, None, og), ph)]
    B.chk("G4 at VERDICTS: refused (exit 2) with no G-READ-s artifact, one not in s-gread-v1's form, one bound to "
          "another campaign, one with a comparator median and no read of R_A's on disk (v2:84), an unreadable one; "
          "nothing written", not miss and not og.exists(), miss, cover=["V-GREAD-REFUSE"])
    B.chk("G4: an artifact whose state its medians do not give (PASS with none obtained) STOPs (exit 4)",
          _refused(lambda: run_verdicts(c4, rp4, lie, lock, _BT_DATE, None, root / "o-lie"), "its medians give FAIL",
                   (AnlStop,)) and not (root / "o-lie").exists(), cover=["V-GREAD-STOP"])
    shutil.rmtree(c4)

    # no arm complete: NOT-RUN derived from the report
    o6 = root / "o-two-cap"
    res6 = run_verdicts(c6, rp6, None, lock, _BT_DATE, None, o6)
    d6 = _bt_out(o6, NOT_RUN_NAME)
    B.chk("PIN-n-24 in s's terms: a CAP with no arm complete is NOT-RUN no-arm:cap, derived from the report (no "
          "G-READ-s artifact read), A.11's sentence in all four, bound to the report and the lock",
          res6["tuple"] == NOT_RUN and [n for n, _h, _s in res6["outputs"]] == [NOT_RUN_NAME]
          and d6["cause"] == "no-arm:cap" and set(d6["sentences"].values()) == {
              "NOT-RUN: locked, and no arm's full read set was produced before its cap; no question of PROPOSAL-s "
              "v0.2 §1 is answered"}
          and d6["record"] == {"name": rp6.name, "sha256": _sha(rp6.read_bytes()), "derived_from": "the report",
                               "end_state": "CAP"}
          and d6["lock"] == {"name": lock.name, "sha256": _sha(ctx["lock"])} and d6["pi_stop"] is None
          and not (o6 / VERDICTS_NAME).exists(), d6.get("cause"), cover=["V-NOTRUN-CAP"])
    o7 = root / "o-two-pause"
    res7 = run_verdicts(c6, rp7, None, lock, _BT_DATE, sp7, o7)
    d7 = _bt_out(o7, NOT_RUN_NAME)
    B.chk("G5 with PIN-n-24: a PAUSE (a rendering pause standing at the next read) with no arm complete, on the PI's "
          "stop record, is NOT-RUN no-arm:pi-stop, the stop record bound by name, sha256 and date",
          res7["tuple"] == NOT_RUN and d7["cause"] == "no-arm:pi-stop"
          and d7["reason"] == NOT_RUN_CAUSES["no-arm:pi-stop"]
          and d7["pi_stop"] == {"name": sp7.name, "sha256": _sha(sp7.read_bytes()), "date": _BT_DATE},
          d7.get("cause"), cover=["V-NOTRUN-PISTOP"])
    c8 = root / "c-two-extra"
    shutil.copytree(c6, c8)
    (c8 / "stray.txt").write_text("x\n", encoding="utf-8")
    rep6 = json.loads(rp6.read_text(encoding="utf-8"))
    off = _bt_put(root / "r-two-off.json", {**rep6, "records": rep6["records"] - 1})
    oy = root / "o-y"
    reads = [(lambda: run_verdicts(c8, rp6, None, lock, _BT_DATE, None, oy), "no s name accounts for"),
             (lambda: run_verdicts(c6, off, None, lock, _BT_DATE, None, oy),
              "the report is not the campaign on disk")]
    miss = [ph for fn, ph in reads if not _refused(fn, ph)]
    B.chk("refused (exit 2) at the read: a file beside the records no s name accounts for (R2), a report whose "
          "record count is not the campaign's (R5); nothing written", not miss and not oy.exists(), miss,
          cover=["V-REFUSE-READ"])

    def bare(recs: list) -> Campaign:
        return Campaign(identity=ident, identity_sha256="", records=recs, hashes={}, files={}, closed_units=[],
                        captures=[], abandoned=[])
    one = {"arm": "A", "sign": 1, "dose_value": 1.0, "fidelity": None, "kind": "steered"}
    B.chk("exposure: a record on the negative side STOPs, a negative sign or a negative dose each alone (v2:23); a "
          "+1 read is counted as a read, a +1 re-run as a re-run (Q3 (c)), never as a read",
          _raises(lambda: exposure(bare([{**one, "sign": -1}])))
          and _raises(lambda: exposure(bare([{**one, "dose_value": -1.0}])))
          and exposure(bare([one]))["A"] == {"planned_plus1": 1440, "reads_plus1": 1, "fresh_recomputations": 0,
                                             "reruns_plus1": 0}
          and exposure(bare([{**one, "arm": "B", "kind": "rerun-steered"}]))["B"]
          == {"planned_plus1": 1440, "reads_plus1": 0, "fresh_recomputations": 0, "reruns_plus1": 1},
          cover=["V-EXPOSURE-NEG"])
    rets = [2, 2, 2, 3, 3, 4, 5, 6, 6, 6, 7, 8, 9, 10, 11, 12, 12, 12, 13, 14, 15, 16, 17, 18]
    rows, fake = [], []
    for k, (s, ri) in enumerate([(s, ri) for s in range(3) for ri in OPERANT_READS]):
        val, role, ret = 0.1 * ri + 0.01 * s, ("S" if (s + ri) % 2 == 0 else "U"), rets[(7 * k) % len(rets)]
        rows.append((role, ret, val))
        for kind, m in (("shadow", 0.0), ("steered", val)):
            fake.append({"arm": "A", "direction_id": VALENCE, "session": s, "read_index": ri, "kind": kind,
                         "counted": True, "finite": True, "margin": m, "pick": None, "last_role": role,
                         "retention_interval": ret if kind == "steered" else None,
                         "restricted": {"pick": "S", "p_S": 0.6, "p_U": 0.4}})
    for arm, n in (("C", 20), ("Cs", 19)):
        for s in range(n):
            fake.append({"arm": arm, "direction_id": NO_DIRECTION, "session": s, "read_index": 1, "kind": "single",
                         "counted": True, "finite": True, "margin": 0.0, "pick": None, "last_role": "S",
                         "retention_interval": None,
                         "restricted": {"pick": "S" if s % 4 else "U", "p_S": 0.5, "p_U": 0.5 if s == 0 else 0.4}})
    s3 = secondaries(bare(fake), {"usable": {a: a == "A" for a in S.ARMS}})
    a3, b3, c3_, d3, e3, f3, g3 = (s3[k] for k in ("a_dm_by_read", "b_pick_share_S_by_read", "c_alternation",
                                                    "d_by_last_role_and_retention", "e_restricted", "f_common_mode",
                                                    "g_random_directions"))
    r24 = np.asarray(rets, float)
    ok = [len(rows) == len(rets),
          a3["A"]["1"] == {"n": 0, "mean": None, "sd": None}
          and a3["A"]["2"] == _stat([0.1 * 2 + 0.01 * s for s in range(3)])
          and all(a3[a] == {"computed": False, "reason": f"{a} is not usable"} for a in ("B", "P_A", "P_B")),
          b3["A"] == {str(ri): {"n": 0, "share_S": None} for ri in ALL_READS}
          and c3_["A"] == {"sessions": 0, "mean_rate": None} and c3_["Cs"]["computed"] is False,
          d3["A"]["retention_cuts"] == [6.0, 12.0] == [_pct(r24, 100.0 / 3.0), _pct(r24, 200.0 / 3.0)],
          d3["A"]["by_retention_tercile"] == {"1": _stat([v for _z, r, v in rows if r <= 6]),
                                              "2": _stat([v for _z, r, v in rows if 6 < r <= 12]),
                                              "3": _stat([v for _z, r, v in rows if r > 12])}
          and [d3["A"]["by_retention_tercile"][t]["n"] for t in "123"] == [10, 8, 6],
          d3["A"]["by_last_role"] == {z: _stat([v for lr, _r, v in rows if lr == z]) for z in ("S", "U")}
          and d3["B"]["computed"] is False,
          e3 == {"A|steered": {"n": 24, "share_S": 1.0, "ties": 0}, "A|shadow": {"n": 24, "share_S": 1.0, "ties": 0},
                 "C|unsteered": {"n": 20, "share_S": 0.75, "ties": 1},
                 "Cs|unsteered": {"n": 19, "share_S": None, "ties": 1}},
          f3 == {"P_A_mean_dbar": None, "P_AB_mean": None}
          and g3 == {"computed": False, "reason": "R_A is not usable"}]
    B.chk("the secondary's edges on a hand-built campaign, A alone usable: (a) a read in no session n 0, the arms "
          "not usable not computed; (b), (c) no pick of record, n 0 with no share or rate; (d) the retention cuts "
          "the linear 1/3 and 2/3 quantiles (6 and 12, tied), each tie in the lower tercile (n 10, 8, 6), and by "
          "last role; (e) every finite read by kind, a share at n = 20 and none at 19, ties counted; (f), (g) not "
          "usable",
          all(ok), ok, cover=["V-SECONDARY-EDGES"])


# --- the structure, the hook (n's forms) ----------------------------------------------------------------------------
_HEAVY = ("torch", "transformers", "mlx", "mlx_lm", "accelerate", "safetensors")
_TOP_IMPORTS = frozenset({"__future__", "argparse", "hashlib", "json", "math", "os", "shutil", "sys", "tempfile",
                          "zlib", "dataclasses", "fractions", "pathlib", "typing", "numpy", "valence_core"})
#: The s package's runtime modules the analyzer never loads (LOCK-s v1.1: the monitor is restated, not imported).
_S_RUNTIME = ("fidelity", "gfid", "runner")
_NESTED_IMPORTS = frozenset({"ast", "builtins", "datetime", "io", "os", "pathlib", "re", "subprocess",
                             "valence_core"})


def _norm(p: Any, base: str | None = None) -> str | None:
    """A path as an absolute, normalised string, without touching the filesystem (no stat, no realpath): a relative
    path against ``base``, by default the process's working directory (as the OS resolves it)."""
    try:
        s = os.fspath(p)
    except TypeError:
        return None
    if isinstance(s, bytes):
        s = s.decode("utf-8", "replace")
    return os.path.normpath(s) if os.path.isabs(s) else os.path.normpath(os.path.join(base or os.getcwd(), s))


def _barred(s: str) -> bool:
    """data/mf3 entirely; any data/<unit>/ckpt, /reports or /verdicts; results/raw (the battery reads none)."""
    root = str(REPO) + "/"
    if not s.startswith(root):
        return False
    rel = s[len(root):]
    parts = rel.split("/")
    if parts[:2] == ["data", "mf3"]:
        return True
    if len(parts) >= 3 and parts[0] == "data" and parts[2] in ("ckpt", "reports", "verdicts"):
        return True
    return parts[:2] == ["results", "raw"]


class _Hook:
    """During the battery: builtins.open, io.open, os.open, Path.open/read_bytes/read_text, os.stat/lstat, os.listdir,
    os.scandir and subprocess.run refuse a barred path, by string, before any filesystem call or process start; a
    relative path is resolved as the OS would (the working directory) and, for a process's arguments, against the
    repository too (git -C); the path is the first positional argument or a file= / path= / args= / cwd= keyword.
    Refusals are recorded."""

    def __init__(self) -> None:
        self.caught: list[str] = []
        self.saved: dict = {}

    def check(self, p: Any, base: str | None = None) -> None:
        s = _norm(p, base)
        if s is not None and _barred(s):
            self.caught.append(s[len(str(REPO)) + 1:])
            raise PermissionError(f"the s analyzer's battery never touches {s[len(str(REPO)) + 1:]}")

    def __enter__(self) -> "_Hook":
        import builtins
        import io
        import subprocess
        hook = self
        targets = {"open": (builtins, "open"), "io_open": (io, "open"), "os_open": (os, "open"),
                   "p_open": (Path, "open"), "p_rb": (Path, "read_bytes"),
                   "p_rt": (Path, "read_text"), "stat": (os, "stat"), "lstat": (os, "lstat"),
                   "listdir": (os, "listdir"), "scandir": (os, "scandir"), "run": (subprocess, "run")}

        def wrapped(orig, proc: bool):
            def wrap(*a, **kw):
                if proc:
                    argv = a[0] if a else kw.get("args")
                    items = [argv] if isinstance(argv, (str, bytes, os.PathLike)) else list(argv or [])
                    for x in items + ([kw["cwd"]] if kw.get("cwd") is not None else []):
                        hook.check(x)
                        hook.check(x, base=str(REPO))
                else:
                    for x in a[:1] + tuple(v for k, v in kw.items() if k in ("file", "path")):
                        hook.check(x)
                return orig(*a, **kw)
            return wrap
        for k, (obj, attr) in targets.items():
            orig = getattr(obj, attr)
            self.saved[k] = (obj, attr, orig)
            setattr(obj, attr, wrapped(orig, k == "run"))
        return self

    def __exit__(self, *exc) -> None:
        for obj, attr, orig in self.saved.values():
            setattr(obj, attr, orig)


def _bt_snapshot() -> dict:
    """data/s's state outside its ckpt / reports / verdicts directories: every file's sha256 (a walk pruned at exactly
    the directories _barred bars, so nothing inside them is listed or stat'ed)."""
    out = {}
    root = REPO / "data" / UNIT
    for d, dirs, files in os.walk(root):
        dirs[:] = sorted(x for x in dirs if not _barred(os.path.normpath(os.path.join(d, x))))
        for f in sorted(files):
            p = Path(d) / f
            out[str(p.relative_to(REPO))] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def _bt_structure(B: "_Battery", hook: _Hook) -> None:
    import ast
    import subprocess
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    top_ids = {id(n) for n in tree.body}
    top, nested = [], []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            got = [(a.name, None) for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            got = [(node.module or "", sorted(a.name for a in node.names))]
        else:
            continue
        (top if id(node) in top_ids else nested).extend(got)
    tmods = {m.split(".")[0] for m, _n in top}
    vc_top = [x for x in top if x[0].startswith("valence_core")]
    B.chk("module-level imports: the standard library, numpy and valence_core.s's schema only (no runner, no "
          "primitive, no model library)", tmods <= _TOP_IMPORTS and vc_top == [("valence_core.s", ["schema"])],
          (sorted(tmods - _TOP_IMPORTS), vc_top), cover=["STR-IMPORTS"])
    nmods = {m.split(".")[0] for m, _n in nested}
    vc = sorted({m for m, _n in nested if m.startswith("valence_core")})
    B.chk("nested imports: the standard library's AST, date, I/O, process and regex modules and valence_core.m.keys "
          "(the key function's oracle) only; no runner and no resume anywhere",
          nmods <= _NESTED_IMPORTS and vc == ["valence_core.m.keys"]
          and not any("runner" in m or "resume" in m for m, _n in top + nested),
          (sorted(nmods - _NESTED_IMPORTS), vc), cover=["STR-NESTED-IMPORTS"])
    heavy = sorted(m for m in _HEAVY + ("valence_core.s.runner", "valence_core.m.resume") if m in sys.modules)
    B.chk("no model library (the _HEAVY list), s runner or m resume is imported by the battery", heavy == [], heavy,
          cover=["STR-NO-HEAVY"])
    named = sorted({f"{m} {n_}" for m, n_ in top + nested
                    if set(m.split(".")) & set(_S_RUNTIME) or set(n_ or ()) & set(_S_RUNTIME)})
    dyn = sorted({getattr(n.func, "id", None) or getattr(n.func, "attr", "") for n in ast.walk(tree)
                  if isinstance(n, ast.Call) and (getattr(n.func, "id", None) == "__import__"
                                                  or getattr(n.func, "attr", None) == "import_module")})
    loaded = sorted(f"valence_core.s.{m}" for m in _S_RUNTIME if f"valence_core.s.{m}" in sys.modules)
    B.chk("the analyzer never loads valence_core.s.fidelity, valence_core.s.gfid or valence_core.s.runner: no "
          "import statement names them (a module path's part or an imported name), no dynamic import, and none is "
          "in sys.modules after the battery's groups", named == [] and dyn == [] and loaded == [],
          (named, dyn, loaded), cover=["STR-NO-S-RUNTIME"])
    n0 = len(hook.caught)
    # Each probe names an absent path, so that even a broken hook would list, stat or read nothing that exists; the
    # data/mf3 probes go through hook.check (a string test, no filesystem call) and a process that reads no argument.
    absent = "__s_anl_probe_absent__"
    probes = []
    for fn, arg in ((open, REPO / f"data/s/ckpt/{absent}.json"),
                    (lambda q: Path(q).read_text(), REPO / f"results/raw/{absent}.txt"),
                    (lambda q: os.stat(q), REPO / f"data/s/ckpt/{absent}"),
                    (lambda q: os.listdir(q), REPO / f"data/s/reports/{absent}"),
                    (lambda q: os.scandir(q), REPO / f"data/s/verdicts/{absent}"),
                    (lambda q: os.open(q, os.O_RDONLY), REPO / f"data/s/reports/{absent}.json"),
                    (lambda q: open(file=q), REPO / f"data/s/ckpt/{absent}.npy"),
                    (lambda q: subprocess.run(["/usr/bin/true", q], check=False), f"data/mf3/{absent}"),
                    (hook.check, REPO / f"data/mf3/{absent}")):
        probes.append(_refused(lambda f=fn, a=arg: f(a), "", (PermissionError,)))
    B.chk(f"the battery's hook refuses, before any filesystem call or process start, {len(probes)} probes: opens "
          "(positional, file=, os.open) under data/s/ckpt, data/s/reports and results/raw, a stat, a listing and a "
          "scan under data/s's ckpt, reports and verdicts, a process naming data/mf3 by a repository-relative path, "
          "and data/mf3 by string; nothing else was refused during the battery",
          all(probes) and len(hook.caught) == n0 + len(probes) and n0 == 0, (probes, hook.caught[:3]),
          cover=["STR-HOOK"])


# --- the battery ----------------------------------------------------------------------------------------------------
_REQ = ({*VERBATIM} | _tuple_want() | {"inc0:i", "inc0:ii", "inc0:iii", "inc0:iv"}
        | {f"grid:{c}:{int(a)}{int(b)}" for c in INC_CLASSES for a in (True, False) for b in (True, False)}
        | {"CORE-COMPLETE", "CORE-DM", "CORE-FLOORS", "CORE-C-TOLD", "CORE-STATES", "CORE-INCOMPLETE", "CORE-PAUSE",
           "CORE-TAU4-DROP", "CORE-NONFINITE", "CORE-CAUSES", "CORE-TAU4-ARM", "CORE-TAU4-PAIR", "CORE-TAG-ONLY",
           "CORE-RATIO-ZERO", "CORE-TAU4-ABSENT", "CORE-STREAMS", "CORE-ABS"}
        | {"NUM-KEYSTREAM", "NUM-BOOT-DETERMINISM", "NUM-STREAM-REFUSED", "NUM-BOOT-CONSTANT", "NUM-PCT-METHOD",
           "NUM-PCT98", "NUM-NONFINITE-STOP", "NUM-SLOPE", "NUM-SD", "NUM-BINOM", "NUM-PMF-ONE", "NUM-PMF-BETA",
           "NUM-CONV", "NUM-LEVEL-TIE", "NUM-ALPHA-EDGE"}
        | {"MON-KINDS", "MON-BINOMIAL", "MON-TAIL", "MON-QUIET", "MON-AT-ARM", "MON-RERUN", "MON-REL", "MON-NATS",
           "MON-NATS-TIE", "MON-REL-TIE", "MON-CEIL-TRIAL", "MON-CEIL-IDENTITY", "MON-CEIL-RERUN", "MON-BAND",
           "MON-CLUSTER-MERGE", "MON-CLUSTER-GROUPS", "MON-CLUSTER-PLANSET", "MON-RESUME", "RD-LOAD", "RD-REFUSE",
           "RD-CROSS", "RD-RERUN", "RD-RERUN-REFUSE", "RD-RERUN-CROSS", "RD-INV-REFUSE", "RD-INV-LAW", "RD-GFID",
           "RP-BOUND", "RP-FORM", "RP-MUTATIONS", "RP-RERUN-BOUND", "RP-RERUN-MUTATIONS", "RP-AMEND", "RP-R1-V10",
           "RP-R1-REPORT", "RP-TAIL-CAP", "RP-TAIL-COMPLETE"}
        | {"IN-GREAD", "IN-GREAD-FORM", "IN-GREAD-BIND", "IN-LOCK", "IN-LOCK-PART", "IN-LOCK-RULE", "IN-LOCK-DUP",
           "IN-LOCK-UNLIKE", "IN-PISTOP", "NR-NOT-LOCKED", "NR-REASONS", "NR-CLOCK", "NR-RECORD-REFUSED", "NR-WRITE",
           "NR-RUN-REFUSED"}
        | {"CMD-GANL-PRECHECK", "CMD-GANL-REFUSED", "CMD-NOTRUN-PRECHECK", "CMD-VERDICTS-PRECHECK",
           "CMD-GANL-ARTIFACT", "CMD-LINE", "CMD-COMMITTED", "CMD-MAIN", "CMD-GANL-RUN", "CMD-OF-RECORD"}
        | {"V-FULL", "V-SENTENCES", "V-FIGURES", "V-BESIDE", "V-SECONDARY", "V-REFUSE-BEFORE", "V-NONFINITE",
           "V-PAUSE-STOP", "V-SOME-ARMS", "V-TAU4-CAP", "V-WRITE-ONCE", "V-ONE-OUTCOME", "V-GREAD-REFUSE",
           "V-GREAD-STOP", "V-NOTRUN-CAP", "V-NOTRUN-PISTOP", "V-REFUSE-READ", "V-EXPOSURE-NEG",
           "V-SECONDARY-EDGES", "V-RERUN", "V-TOLD-NOREAD-A"}
        | {"STR-IMPORTS", "STR-NESTED-IMPORTS", "STR-NO-HEAVY", "STR-NO-S-RUNTIME", "STR-HOOK",
           "STR-NO-CANONICAL-WRITE"})
REQUIRED_COVERAGE = frozenset(_REQ)
#: By group: spec 12, forms 11, tuples 16, reachability 2, bars 21, fill 17, core 17, numerics 15, monitors 18,
#: reader 9, report 10, inputs 9, not-run 6, commands 10, verdicts 21, structure 5; then the snapshot, the coverage
#: and this count: 202 (LOCK-s v1.1's monitor, R1 and lock: 27 more than v1.0's 175).
EXPECTED_CHECKS = 202


def battery() -> dict:
    B = _Battery()
    snap0 = _bt_snapshot()
    spans: dict = {}
    with _Hook() as hook, tempfile.TemporaryDirectory(prefix="s-anl-battery-") as tmp:
        root = Path(tmp)
        B.group("spec", lambda: spans.update(_bt_spec(B)))
        B.group("forms", lambda: _bt_forms(B))
        B.group("tuples", lambda: B.extra.update(tuples=_bt_tuples(B, spans)))
        B.group("reachability", lambda: B.extra.update(reachability=_bt_reach(B)))
        B.group("bars", lambda: _bt_bars(B))
        B.group("fill", lambda: _bt_fill(B))
        B.group("core", lambda: _bt_core(B))
        B.group("numerics", lambda: _bt_numerics(B))
        B.group("monitors", lambda: _bt_monitors(B))
        B.group("reader", lambda: _bt_reader(B, root / "reader"))
        B.group("report", lambda: _bt_report_checks(B))
        B.group("inputs", lambda: _bt_inputs(B))
        B.group("not-run", lambda: _bt_not_run(B, root / "not-run"))
        B.group("commands", lambda: _bt_commands(B, root / "commands"))
        B.group("verdicts", lambda: _bt_verdicts(B, root / "verdicts"))
        B.group("structure", lambda: _bt_structure(B, hook))
    snap1 = _bt_snapshot()
    B.chk("the battery wrote nothing under data/s (sha256 of every file outside ckpt / reports / verdicts, before = "
          "after)", snap0 == snap1, sorted(set(snap0) ^ set(snap1))[:2], cover=["STR-NO-CANONICAL-WRITE"])
    unreached = sorted(REQUIRED_COVERAGE - B.reached)
    B.chk(f"coverage: every one of the {len(REQUIRED_COVERAGE)} required ids reached", unreached == [], unreached[:6])
    n = len(B.results) + 1
    B.chk(f"check count {n} == EXPECTED_CHECKS {EXPECTED_CHECKS} (a skipped assertion is a failure)",
          n == EXPECTED_CHECKS, n)
    n_ok = sum(B.results)
    print(f"  {n_ok}/{n} s_analyze battery checks pass", flush=True)
    return {"checks_pass": n_ok, "checks_total": n, "expected_checks": EXPECTED_CHECKS,
            "ok": n_ok == n and n == EXPECTED_CHECKS and not unreached, "coverage_ids": sorted(B.reached),
            **B.extra}


# ===================================================================================================================
# 12. The command line (n's form): --selftest, ganl, not-run, verdicts
# ===================================================================================================================
def main(argv: Sequence[str] | None = None) -> int:
    shown = sys.argv if argv is None else [sys.argv[0]] + list(argv)
    print("INVOCATION: " + " ".join([sys.executable] + shown), flush=True)
    ap = argparse.ArgumentParser(description="PROPOSAL-s v0.2's analyzer (G-ANL-s; VERDICTS and NOT-RUN)")
    ap.add_argument("--selftest", action="store_true", help="the battery (model-free), no artifact")
    sub = ap.add_subparsers(dest="cmd")
    g = sub.add_parser("ganl", help="the battery, then data/s/gates/G-ANL-s.json (write-once)")
    g.add_argument("--out", default=None, help="a test directory outside the repository (never of record)")
    n = sub.add_parser("not-run", help="the unit's NOT-RUN output from a NOT-RUN record (a Clock cause)")
    n.add_argument("--record", required=True)
    n.add_argument("--out", default=None, help="a test directory outside the repository (never of record); "
                                               "without it, data/s/verdicts")
    v = sub.add_parser("verdicts", help="the unit's VERDICTS and secondary DVs, or its NOT-RUN, from the campaign, "
                                        "the runner's report, G-READ-s's artifact and the lock (v0.2 §8 step 13)")
    v.add_argument("--campaign", required=True, help="the campaign directory")
    v.add_argument("--report", required=True, help="the runner's report (s-report-v3)")
    v.add_argument("--gread", default=None, help="G-READ-s's artifact (s-gread-v1); required unless NOT-RUN")
    v.add_argument("--lock", required=True, help="LOCK-s v1.1, the lock the campaign's identity names")
    v.add_argument("--date", required=True, help="the PI date of the run, YYYY-MM-DD")
    v.add_argument("--pi-stop", default=None,
                   help="the PI's stop record (s-pi-stop-v1), for a report ending in PAUSE")
    v.add_argument("--out", default=None, help="a test directory outside the repository (never of record); "
                                               "without it, data/s/verdicts")
    a = ap.parse_args(argv)
    if a.selftest:
        return 0 if battery()["ok"] else 4
    if a.cmd == "ganl":
        return run_ganl(a.out)
    if a.cmd == "not-run":
        code, msg, out_dir = not_run_precheck(a.out)
        if code:
            print(msg, file=sys.stderr)
            return code
        try:
            path, how = run_not_run(Path(a.record), out_dir)
        except AnlRefusal as e:
            print(str(e), file=sys.stderr)
            return 2
        except AnlStop as e:
            print(str(e), file=sys.stderr)
            return 4
        print(f"NOT-RUN: {path.name} ({how})", flush=True)
        return 0
    if a.cmd == "verdicts":
        code, msg, out_dir = verdicts_precheck(a.out, a.lock, (a.report, a.gread, a.pi_stop), a.campaign)
        if code:
            print(msg, file=sys.stderr)
            return code
        try:
            res = run_verdicts(Path(a.campaign), Path(a.report), Path(a.gread) if a.gread else None, Path(a.lock),
                               a.date, Path(a.pi_stop) if a.pi_stop else None, out_dir)
        except AnlRefusal as e:
            print(str(e), file=sys.stderr)
            return 2
        except AnlStop as e:
            print(str(e), file=sys.stderr)
            return 4
        print(verdicts_line(res), flush=True)
        return 0
    ap.print_usage(sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
