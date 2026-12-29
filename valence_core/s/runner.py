"""PROPOSAL-s -- the campaign runner (v0.2 §2.2-§2.4, §6; the build block's K2-K5).

PINs (Code's readings, pending the seat until LOCK-s v0.1 carries them; K3, K4 and K5 as the seat's answers of
2026-12-03 changed them):
  * UNIT AND ORDER (K4) -- a unit is a yoked pair, the master's whole session and then the yoke's, or one single
    session; units run in ``schema.run_order()`` (the unsteered controls first; or a stage's own units); a
    session's reads in order 1..9, a steered read as its pair (shadow, then steered) in one call and one append.
    Every record is asserted in its planned slot before it is written.
  * B-FORM READ 1 (K3) -- the yoke's read 1 is the master's exact call, a check pair compared field by field before
    its append, in the same process, each record's ``check.equal`` its own; a difference is a ``round5-mismatch``
    pause. Where the master's read-1 records were written by an earlier invocation (a resume fell between the two
    reads), the master's read-1 call is re-run first, in the same call and append: a ``rerun-*`` pair on the yoke's
    arm, counted false, naming the master's read and the resume (this invocation's first launch index), each
    record compared with the master's on disk (``cross_process_equal``, ``margin_absdiff``; a margin difference
    above C a ``fidelity-ceiling`` pause, a smaller one counted); the check pair then compares with the re-run's.
  * LIVE G-VER (v0.2 §3 G-VER (s), ps:78) -- before every read the session is checked against the plan and the
    records of record, apart from the session's own bookkeeping: its zone roles must be the plan's forced itinerary
    followed by the picks of record (A-form: its own reads'; B-form: its master's), and ``session.rebuild`` from
    those must be its ids. A difference is a rendering pause before the read, which is not launched. The
    teacher-forced answer's ids are asserted equal to the scored label's (``Session.take_answer``); a turn that does
    not compose after a read is a rendering pause before the next read. A read past the window is a STOP.
  * RESUME -- n's replay: the records on disk are the run order's first slots (``records.Store.load``); each open
    session is rebuilt from the plan and its records' picks, every record's ``ids_sha`` asserted against the
    rebuilt ids, a re-run pair's with its check pair's; the run continues at the first slot not on disk. A
    non-finite read of record before a session's last read leaves no pick (K2): this runner does not continue past
    it (Q2: the ruling at the pause decides).
  * MONITORS (K5) -- n's, on s's launch order: nonfinite, round5-mismatch, fidelity-ceiling and identity-bound fire
    at once; the binomial's tile is TILE trials (re-computed reads), evaluated at its last trial, and the stage's
    tail, the trials after the last closed tile, is evaluated when no read remains to launch (the units done, or the
    cap spent). Kinds are ordered by ``schema.PAUSE_KINDS``.
  * LOCK-s v1.1 (the seat's raw of 2026-12-27, §3, with its answers on the false pauses; the identity's rule in
    v1.1's form, ``fidelity.Rule``) -- the campaign's monitors read the rule: a trial above the branch's tolerance on
    its level (a non-finite trial counts in the tile and is above nothing); ``fidelity-ceiling`` on a trial's
    absdiff or a re-run's margin difference whose level passes C, strictly; ``identity-bound`` on a record with an
    identity block whose absdiff is missing or whose level passes C; the tile's clusters ``fidelity.cluster_key``'s,
    each (m, k), the tile firing iff its exact beta-binomial tail is at most alpha; the tail the same at COMPLETE
    and CAP. The batch, the scope and the pause are v1.0's; the binomial state counts ``above`` in place of
    ``exceed_tau`` and, as v1.0's, holds of the open tile only its reads and its trials (a resume rebuilds the tile
    from the records). The identity block's bound is the identity's ``identity_bound``. With v1.0's rule (the stages
    before v1.1), every monitor is v1.0's, unchanged.
  * PAUSES AND RULINGS -- one call (a read, a read pair, or a re-run pair and its check pair) that fires is one
    pause: its first fired record's launch index, its kind the first fired, the rest ``also_fired``, the binomial's
    batch from whichever record closed a tile, and its scope (K4: the unit's arms for a read's fire; the arms with a
    trial in the tile, and the firing read's, for a binomial fire). Every pause has an id, in order, and is written to
    the stage's report, which is written atomically at every invocation's end. A resume needs a ruling for every
    pause, keyed by its id, the value the sha256 of the ruling's file; a ruling that names no pause is refused, and a
    recorded pause that the replay of the records does not reproduce is a STOP. A ruled rendering pause's read is
    attempted again; a new failure is a new pause.
  * BLINDING (v0.2 §4) -- stdout prints the launch index, the unit, arm, session, read and kind, the fidelity rel
    against TAU, and the milliseconds: never a margin, a pick or a zone.
  * CAP -- before each launch, the summed ``duration_ms`` of the stage's records against the cap: the stage
    identity's ``cap_ms``, read there and nowhere else (C-1 (b), the seat's raw of 2026-12-06, §1), written in
    ``identity.json`` at the stage's first invocation before any line or read, so a resume under another cap is
    another identity, refused before any read, with a report on disk or none. A COMPLETE stage is closed (k8's note
    5, the same raw, §2) and a CAP is final under its lock (N5, the seat's raw of 2026-12-05, §3): an invocation on
    a stage whose report ends in either (``FINAL_STATES``) is refused before its line is written; a PAUSE resumes
    on a ruling; a continuation past the cap is a new lock version.
  * IDENTITY (N1, the seat's raw of 2026-12-06 on R, A and B, §2 item 2) -- at the stage's start, before anything
    is written, the identity the runner holds is the store's (m's ``same_json``), so the cap read from it is the
    one ``identity.json`` holds.
  * STAND-INS (Q1 (ii), the seat's raw of 2026-12-11, §1; review 1's finding 14) -- at a stage of record the runner
    refuses an identity holding the package's stand-in weights or its stand-in cap, before anything is written, so
    the guarantee holds inside the package for every caller, beside the driver's ``stage_identity``.
  * G-FID-s (the seat's answers of 2026-12-27, Q5 and Q6) -- at ``schema.GFID_STAGES`` every counted read is
    re-computed (reason ``calibration``), and the binomial, the ceiling and the identity bound (``GFID_COUNTED``)
    count and never pause: each is tallied in ``counters`` and the binomial's evaluations and fires in its state, the
    tail's evaluation too; nonfinite, rendering and round-5 mismatch keep their pauses. A stage other than the
    campaign never writes its report under the campaign's classes (``guard.refuse_campaign``).
  * INVOCATIONS (N2, the same raw, §3) -- each invocation appends one line to the stage's ``invocations.jsonl``,
    fsynced, before any read (``records.Store.begin_invocation``): its index, its first launch index and whether it
    resumed (it is not the stage's first); the report counts the lines. The line is written only once the identity,
    the replay of the records, the prior report and the rulings have passed (``run``'s order), so an invocation
    refused at any of them writes none; an invocation that only reports a standing pause writes its line. A
    re-run's ``resume`` is this invocation's first launch index: a boundary between the master's read-1 call and
    its yoke's, the last of them where several fall between (the seat's "that boundary").
"""
from __future__ import annotations

import json
import math
import re
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Mapping, Sequence

import numpy as np

from ..adapters.base import Injection
from ..m import resume as m_resume
from ..m.keys import stream_known_answer
from . import fidelity, guard, primitive, schema
from .records import RecordStop, Store
from .session import Segments, Session, SessionError, rebuild

REPORT_SCHEMA = "s-report-v3"                      # LOCK-s v1.1: v2's keys; the state under v1.1's rule counts above
END_STATES = ("COMPLETE", "PAUSE", "CAP")
FINAL_STATES = ("COMPLETE", "CAP")                 # the end states that refuse a further invocation (N5; note 5)
RECORD_BORNE = ("nonfinite", "round5-mismatch", "fidelity-ceiling", "identity-bound", "fidelity-binomial")
GFID_COUNTED = frozenset(("fidelity-ceiling", "identity-bound", "fidelity-binomial"))   # Q5: counted, no pause


def binom_tail(x: int, n: int, p0: float) -> float:
    """P(X >= x) for X ~ Binomial(n, p0), exact, in log space (n's ``runner.binom_tail``, restated)."""
    if x <= 0:
        return 1.0
    if x > n or p0 <= 0.0:
        return 0.0
    if p0 >= 1.0:
        return 1.0
    lp, lq = math.log(p0), math.log1p(-p0)

    def side(ks) -> float:
        logs = [math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * lp + (n - k) * lq for k in ks]
        top = max(logs)
        return math.exp(top) * math.fsum(math.exp(v - top) for v in logs)
    if x > n * p0:
        return min(1.0, side(range(x, n + 1)))
    return max(0.0, 1.0 - side(range(0, x)))


@dataclass
class Monitors:
    """n's monitors (``valence_core/n/runner.py``), restated for s's records (K5): the binomial's tile is ``tile``
    trials, a trial a record with a re-computation, closed and evaluated at its last trial (the seat's Q5), its
    batch's first and last launch index its first and last trial's; ``tile_reads`` counts the reads launched since
    the last evaluation, descriptive only. A re-run record whose margin differs from its master's by more than the
    ceiling fires ``fidelity-ceiling`` (Q3 (c)); a re-run is no trial. A kind in ``counting`` is tallied and never
    returned as fired (G-FID-s, the seat's Q5): its batch is no pause's. With ``rule`` (LOCK-s v1.1's, a
    ``fidelity.Rule``), the ceiling, the identity bound and the tile are the rule's (``_observe_rule``)."""
    counting: frozenset = frozenset()
    tile: int = schema.TILE
    p0_count: int = schema.P0_COUNT
    p0_n: int = schema.P0_N
    alpha: float = schema.ALPHA
    ceiling: float = schema.C_BOUND
    trials: int = 0
    exceed: int = 0
    evaluations: int = 0
    fires: int = 0
    tile_reads: int = 0
    tile_trials: int = 0
    tile_exceed: int = 0
    tile_first: int | None = None
    tile_last: int | None = None
    tile_arms: set = field(default_factory=set)
    counters: dict = field(default_factory=lambda: {k: 0 for k in schema.PAUSE_KINDS})
    rule: object = None                                 # a fidelity.Rule (LOCK-s v1.1), or None (v1.0's monitors)
    tile_clusters: dict = field(default_factory=dict)   # under a rule: the open tile's cluster key -> [m, k]

    def observe(self, rec: Mapping, *, mismatch: bool = False) -> tuple[list, dict | None]:
        if self.rule is not None:
            return self._observe_rule(rec, mismatch)
        kinds: list = []
        f = rec["fidelity"]
        if not rec["finite"] or (f is not None and not f["finite"]):
            kinds.append("nonfinite")
        if mismatch:
            kinds.append("round5-mismatch")
        md = (rec.get("check") or {}).get("margin_absdiff")
        if (f is not None and f["absdiff"] is not None and f["absdiff"] > self.ceiling) or \
                (md is not None and md > self.ceiling):
            kinds.append("fidelity-ceiling")
        if rec["identity"] is not None and not rec["identity"]["within"]:
            kinds.append("identity-bound")
        self.tile_reads += 1
        batch = None
        if f is not None:
            self.trials += 1
            self.tile_trials += 1
            self.tile_arms.add(rec["arm"])
            if self.tile_first is None:
                self.tile_first = rec["launch_index"]
            self.tile_last = rec["launch_index"]
            if f["exceeds_tau"] is True:
                self.exceed += 1
                self.tile_exceed += 1
            if self.tile_trials >= self.tile:
                batch = self.evaluate(rec["arm"])
                if batch is not None:
                    kinds.append("fidelity-binomial")
        return self._fired(kinds, batch)

    def _fired(self, kinds: list, batch: dict | None) -> tuple[list, dict | None]:
        kinds = [k for k in schema.PAUSE_KINDS if k in kinds]
        for k in kinds:
            self.counters[k] += 1
        fired = [k for k in kinds if k not in self.counting]
        return fired, (batch if "fidelity-binomial" in fired else None)

    def _observe_rule(self, rec: Mapping, mismatch: bool) -> tuple[list, dict | None]:
        """LOCK-s v1.1's monitors (the class docstring above runner.py's): levels against C, strictly; the trial's
        flag the branch's; the open tile's clusters (m, k)."""
        rule = self.rule
        kinds: list = []
        f = rec["fidelity"]
        if not rec["finite"] or (f is not None and not f["finite"]):
            kinds.append("nonfinite")
        if mismatch:
            kinds.append("round5-mismatch")
        a = None if f is None else f["absdiff"]
        md = (rec.get("check") or {}).get("margin_absdiff")
        if (a is not None and rule.over_c(a)) or (md is not None and rule.over_c(md)):
            kinds.append("fidelity-ceiling")
        if rec["identity"] is not None and (a is None or rule.over_c(a)):
            kinds.append("identity-bound")
        self.tile_reads += 1
        batch = None
        if f is not None:
            fin = bool(rec["finite"]) and bool(f["finite"]) and a is not None
            above = fin and rule.above(a, f["scale"])
            self.trials += 1
            self.tile_trials += 1
            self.tile_arms.add(rec["arm"])
            if self.tile_first is None:
                self.tile_first = rec["launch_index"]
            self.tile_last = rec["launch_index"]
            mk = self.tile_clusters.setdefault(fidelity.cluster_key(rec), [0, 0])
            mk[0] += 1
            if above:
                mk[1] += 1
                self.exceed += 1
                self.tile_exceed += 1
            if self.tile_trials >= rule.tile:
                batch = self.evaluate(rec["arm"])
                if batch is not None:
                    kinds.append("fidelity-binomial")
        return self._fired(kinds, batch)

    def evaluate(self, at_arm: str | None = None) -> dict | None:
        """One evaluation of the tile; a fire's scope is the arms with a trial in it and, as n's SCOPE adds, the arm
        of the read it fired at. Under a rule the tile fires iff its clusters' exact tail is at most alpha."""
        self.evaluations += 1
        batch = None
        if self.rule is not None:
            hot = self.rule.fires(self.tile_clusters)
        else:
            hot = binom_tail(self.tile_exceed, self.tile_trials, self.p0_count / self.p0_n) <= self.alpha
        if hot:
            self.fires += 1
            arms = set(self.tile_arms) | ({at_arm} if at_arm else set())
            batch = {"first_launch_index": self.tile_first, "last_launch_index": self.tile_last,
                     "k": self.tile_exceed, "n": self.tile_trials, "arms": sorted(arms)}
        self.tile_reads = self.tile_trials = self.tile_exceed = 0
        self.tile_first = self.tile_last = None
        self.tile_arms = set()
        self.tile_clusters = {}
        return batch

    def state(self) -> dict:
        if self.rule is not None:                       # v1.1: the trials above the branch's tolerance
            return {"trials": self.trials, "above": self.exceed, "evaluations": self.evaluations,
                    "fires": self.fires, "tile_reads": self.tile_reads, "tile_trials": self.tile_trials}
        return {"trials": self.trials, "exceed_tau": self.exceed, "evaluations": self.evaluations,
                "fires": self.fires, "tile_reads": self.tile_reads, "tile_trials": self.tile_trials}


@dataclass
class StageInputs:
    identity: Mapping
    backend: object
    plans: Mapping
    seg: Segments
    directions: Mapping[str, np.ndarray]          # unit or raw rows by direction id; sha16s checked
    store: Store
    out: Callable[[str], None] = print
    clock: Callable[[], float] = time.perf_counter
    rulings: Mapping = field(default_factory=dict)   # pause id -> the sha256 of the ruling's file
    units: Sequence[Mapping] | None = None        # the stage's units (G-TIME-s); default the run order
    report_path: str | None = None                # the stage's report, written atomically at the invocation's end


class Pause(Exception):
    def __init__(self, kind: str, launch_index: int, also: Sequence[str] = (), batch: Mapping | None = None,
                 scope: Sequence[str] = ()):
        super().__init__(kind)
        self.kind, self.launch_index, self.also, self.batch, self.scope = kind, launch_index, list(also), batch, \
            sorted(scope)


class _Cap(Exception):
    pass


def injections(identity: Mapping, directions: Mapping[str, np.ndarray]) -> dict:
    """One +1 injection per direction: ``Injection.at_frac`` with the sha checked against the identity, alpha
    asserted equal to ``expected_alpha`` (n's form; K16)."""
    R = float(identity["dose_map"]["R"])
    layer = int(identity["layer"])
    out = {}
    for d, want in identity["directions"].items():
        inj = Injection.at_frac(np.asarray(directions[d], dtype=np.float64), layer, schema.RHO * 1.0, {layer: R},
                                expect_sha=want)
        if inj.alpha != schema.expected_alpha("+1", R):
            raise AssertionError(f"{d}: alpha is not expected_alpha")
        out[d] = inj
    return out


def _rulings(raw: Mapping) -> dict:
    out = {}
    for k, v in dict(raw).items():
        if not re.fullmatch(r"\d+", str(k)) or not (isinstance(v, str) and re.fullmatch(r"[0-9a-f]{64}", v)):
            raise RecordStop("a ruling is keyed by a pause id and valued by its file's sha256")
        out[int(k)] = v
    return out


class Runner:
    def __init__(self, inp: StageInputs) -> None:
        schema.check_identity(inp.identity)
        if inp.identity["stage"] in schema.STAGES_OF_RECORD and (
                inp.identity["weights_sha256"] == schema.STANDIN_WEIGHTS_SHA256
                or inp.identity["cap_ms"] == schema.STANDIN_CAP_MS):
            raise RecordStop("a stage of record refuses the package's stand-ins (Q1 (ii)): its weights are the box's "
                             "pin and its cap the lock's")
        fr = inp.identity["fidelity_rule"]
        if inp.identity["stage"] == "campaign" and fr == schema.STANDIN_RULE:
            raise RecordStop("the campaign refuses the package's stand-in rule: its rule is G-FID-s's, as LOCK-s "
                             "v1.1 carries it")
        rule = None if fr == schema.FIDELITY_RULE_V10 else fidelity.Rule.of(fr)
        if not m_resume.same_json(dict(inp.identity), dict(inp.store.identity)):      # N1: one identity, both held
            raise RecordStop("the runner's identity is not the store's (N1): a stage starts under one identity")
        bad = stream_known_answer()
        if bad:
            raise RecordStop("; ".join(bad))
        self.inp = inp
        self.ident = inp.identity
        self.cap_ms = inp.identity["cap_ms"]               # C-1 (b): the identity's cap, never a caller's
        self.inj = injections(inp.identity, inp.directions)
        self.mon = Monitors(counting=GFID_COUNTED if inp.identity["stage"] in schema.GFID_STAGES else frozenset(),
                            rule=rule)
        self.bound = fr["identity_bound"]                  # the identity block's bound: v1.0's 0.25, or v1.1's C
        self.records: list = []
        self.by_id: dict = {}
        self.hashes: dict = {}
        self.pauses: list = []
        self.used_ms = 0
        self.start_li = 0                                  # this invocation's first launch index (set by run)
        self.invocations = 0                               # the invocation lines on disk, this one's included (N2)
        self.rulings = _rulings(inp.rulings)
        self.report_path = guard.refuse_out(inp.report_path) if inp.report_path else None
        if inp.report_path:                               # as written and as resolved (the hold lines)
            guard.refuse_campaign(inp.report_path, inp.identity["stage"])

    # --- helpers ---------------------------------------------------------------------------------------------
    def _labels(self, sess: Session):
        return self.inp.seg.label[sess.S], self.inp.seg.label[sess.U]

    def _sampled(self, arm: str, session: int) -> bool:
        if self.ident["stage"] in schema.GFID_STAGES:      # G-FID-s re-computes every counted read
            return True
        return int(session) in self.ident["fid_sample"][schema.plan_set(arm)]

    def _capture_layers(self, arm: str, ri: int) -> list:
        """A capturing arm's band; a yoke's check read takes its master's (K3: the master's exact call, hashed and
        never stored); every other read captures nothing."""
        if arm in schema.CAPTURE_ARMS or (schema.MASTER.get(arm) in schema.CAPTURE_ARMS and ri == 1):
            return list(self.ident["band"])
        return []

    def _say(self, recs: Sequence[Mapping]) -> None:
        r = recs[-1]
        fids = [x["fidelity"] for x in recs if x["fidelity"] is not None and x["fidelity"]["rel"] is not None]
        fid = " ".join(f"{f['rel'] / schema.TAU:.3f}" for f in fids) if fids else "-"
        self.inp.out(f"{recs[0]['launch_index']} {r['unit_id']} {r['arm']} s{r['session']} r{r['read_index']} "
                     f"{'+'.join(x['kind'] for x in recs)} rel/TAU {fid} ms {sum(x['duration_ms'] for x in recs)}")

    def _observe_call(self, recs: Sequence[Mapping], unit_arms: Sequence[str]):
        """One call's records through the monitors: (kind, launch index, also-fired, batch, scope) or None."""
        fired, batch = [], None
        for r in recs:
            mismatch = r["kind"] in schema.CHECK_KINDS and not r["check"]["equal"]    # a re-run's is counted (Q3 (c))
            kinds, b = self.mon.observe(r, mismatch=mismatch)
            if b is not None:
                batch = b
            if kinds:
                fired.append((r, kinds))
        if not fired:
            return None
        first_rec, first_kinds = fired[0]
        alls = [k for _, ks in fired for k in ks]
        kind = first_kinds[0]
        also = alls[1:]
        scope = set(unit_arms)
        if batch is not None:
            scope |= set(batch["arms"])
        return kind, first_rec["launch_index"], also, batch, sorted(scope)

    def _new_pause(self, kind: str, li: int, also=(), batch=None, scope=(), tail: bool = False) -> dict:
        p = {"pause_id": len(self.pauses), "kind": kind, "launch_index": int(li), "also_fired": list(also),
             "batch": batch, "scope": list(scope), "tail": bool(tail), "ruling_sha256": None}
        self.pauses.append(p)
        return p

    def _accept(self, pairs, unit: Mapping, unit_ids: list, unit_hashes: list) -> None:
        recs = [r for r, _ in pairs]
        li0 = len(self.records)
        hashes = self.inp.store.append(pairs, li0)
        for r, h in zip(recs, hashes):
            self.records.append(r)
            self.by_id[r["read_id"]] = r
            self.hashes[r["read_id"]] = h
            unit_ids.append(r["read_id"])
            unit_hashes.append(h)
            self.used_ms += r["duration_ms"]
        self._say(recs)
        ev = self._observe_call(recs, unit["arms"])
        if ev is not None:
            kind, li, also, batch, scope = ev
            raise Pause(kind, li, also, batch, scope)

    def _expected(self, sess: Session, unit: Mapping, ri: int) -> tuple[list, list]:
        """The zone roles and A-form picks the session must hold before read ``ri``, from the plan and the records of
        record (never from the session's own bookkeeping)."""
        plan = sess.plan
        forced = ["S" if z == plan["S"] else "U" for z in plan["itinerary"]]
        d, s = unit["direction_id"], int(unit["session"])
        if sess.form == "A":
            kind = "steered" if schema.steered_arm(sess.arm) else "single"
            picks = [self.by_id[schema.read_id(sess.arm, d, s, j, kind)]["pick"] for j in range(1, ri)]
            return forced + picks, picks
        m = schema.MASTER[sess.arm]
        mpicks = [self.by_id[schema.read_id(m, d, s, j, "steered")]["pick"] for j in range(1, ri)]
        return forced + mpicks, []

    def _rerun_needed(self, arm: str, unit: Mapping) -> bool:
        """Q3 (c): a yoke's read 1 re-runs its master's read-1 call exactly when that call's records were written by
        an earlier invocation (a resume fell between the two reads)."""
        mid = schema.read_id(schema.MASTER[arm], unit["direction_id"], int(unit["session"]), 1, "steered")
        m = self.by_id.get(mid)
        if m is None:
            raise RecordStop(f"{mid}: the master's read 1 is not on disk before its yoke's")
        return m["launch_index"] < self.start_li

    def _compare(self, pairs) -> None:
        """K3 and Q3 (c), before the append: a re-run record against the master's on disk (``cross_process_equal``
        and ``equal``, the margins' difference, the resume); a check record against its call's re-run record of the
        same member where the call holds one (same process), else against the master's read 1 (one invocation)."""
        rer = {r["kind"]: (r, c) for r, c in pairs if r["kind"] in schema.RERUN_KINDS}
        for rec, caps in pairs:
            of = self.by_id.get(rec["check"]["of"])
            if of is None:
                raise RecordStop(f"{rec['read_id']}: its master's read 1 is not on disk")
            if rec["kind"] in schema.RERUN_KINDS:
                same = not primitive.compare_check(of, rec, caps)
                a, b = rec["margin"], of["margin"]
                rec["check"].update(equal=same, cross_process_equal=same, resume=self.start_li,
                                    margin_absdiff=None if a is None or b is None else abs(a - b))
                continue
            ref = rer.get("rerun-" + rec["kind"][len("check-"):])
            if ref is None:
                rec["check"]["equal"] = not primitive.compare_check(of, rec, caps)
            else:
                rec["check"]["equal"] = not primitive.compare_check(ref[0], rec, caps, master_caps=ref[1])

    # --- one session -----------------------------------------------------------------------------------------
    def _read(self, sess: Session, unit: Mapping, ri: int, launch_index: int):
        arm = sess.arm
        roles, picks = self._expected(sess, unit, ri)
        if None in roles or sess.roles != roles or rebuild(sess.plan, arm, self.inp.seg, roles, picks) != sess.ids:
            raise Pause("rendering", launch_index, scope=unit["arms"])
        ls, lu = self._labels(sess)
        if len(sess.read_ids()) + max(len(ls), len(lu)) - 1 > schema.MAX_WINDOW:
            raise RecordStop(f"{unit['unit_id']} read {ri}: past the read window ({schema.MAX_WINDOW})")
        d = unit["direction_id"]
        if schema.steered_arm(arm):
            check = schema.FORM[arm] == "B" and ri == 1
            reason = None if check or not self._sampled(arm, sess.index) else \
                schema.FIDELITY_REASON[self.ident["stage"]]
            out = []
            if check and self._rerun_needed(arm, unit):         # Q3 (c): the re-run, then the check, one call
                rspec = primitive.ReadSpec(unit["unit_id"], arm, d, ri, self.inj[d], check_of_master=True,
                                           rerun=True)
                out += primitive.read_pair(self.inp.backend, sess, rspec, ls, lu, self._capture_layers(arm, ri),
                                           fidelity_reason=None, identity_bound=self.bound,
                                           launch_index=launch_index, clock=self.inp.clock)
            spec = primitive.ReadSpec(unit["unit_id"], arm, d, ri, self.inj[d], check_of_master=check)
            return out + primitive.read_pair(self.inp.backend, sess, spec, ls, lu, self._capture_layers(arm, ri),
                                             fidelity_reason=reason, identity_bound=self.bound,
                                             launch_index=launch_index + len(out), clock=self.inp.clock)
        reason = schema.FIDELITY_REASON[self.ident["stage"]] if self._sampled(arm, sess.index) else None
        spec = primitive.ReadSpec(unit["unit_id"], arm, d, ri, None)
        return [primitive.read_single(self.inp.backend, sess, spec, ls, lu, fidelity_reason=reason,
                                      identity_bound=self.bound, launch_index=launch_index,
                                      clock=self.inp.clock)]

    def _advance(self, sess: Session, ri: int, rec_of_record: Mapping | None, master_roles: Sequence[str] | None):
        """After read ``ri`` (1..8): A-form takes its answer and the chosen zone's turn; B-form the master's."""
        if ri >= schema.N_READS:
            return
        if sess.form == "A":
            if rec_of_record is None or rec_of_record["pick"] is None:
                raise RecordStop("a read of record with no pick before the session's last read (K2; Q2 is the "
                                 "seat's)")
            role = rec_of_record["pick"]
            sess.take_answer(role, rec_of_record["label_ids_S" if role == "S" else "label_ids_U"])
            sess.zone_turn(role, reinforced=(sess.arm in schema.REINFORCED_ARMS and role == "S"))
        else:
            sess.zone_turn(master_roles[schema.N_FORCED + ri - 1])

    def _session(self, unit: Mapping, arm: str, done: Sequence[Mapping], unit_ids: list, unit_hashes: list,
                 master: Session | None) -> Session:
        plan = self.inp.plans[(schema.plan_set(arm), int(unit["session"]))]
        sess = Session(plan, arm, self.inp.seg)
        sess.forced_phase()
        per = 2 if schema.steered_arm(arm) else 1
        reruns = [r for r in done if r["kind"] in schema.RERUN_KINDS]       # Q3 (c): replayed with the check pair
        done = [r for r in done if r["kind"] not in schema.RERUN_KINDS]
        if reruns and ([r["kind"] for r in reruns] != list(schema.RERUN_KINDS) or len(done) < per):
            raise RecordStop(f"{unit['unit_id']}: a re-run pair without its check pair")
        for ri in range(1, schema.N_READS + 1):
            have = done[(ri - 1) * per: ri * per]
            if len(have) == per:                               # replay: assert, then advance
                ids = sess.read_ids()
                for r in (reruns if ri == 1 else []) + have:
                    if r["ids_sha"] != schema.ids_sha(ids):
                        raise RecordStop(f"{r['read_id']}: the rebuilt ids are not the record's")
                    unit_ids.append(r["read_id"])
                    unit_hashes.append(self.hashes[r["read_id"]])
                try:
                    self._advance(sess, ri, have[-1] if sess.form == "A" else None,
                                  master.roles if master is not None else None)
                except SessionError:
                    raise RecordStop(f"{have[-1]['read_id']}: the turn after it does not compose; a ruled "
                                     "rendering pause is the seat's to resolve, never this runner's")
                continue
            li = len(self.records)
            if self.cap_ms is not None and self.used_ms >= self.cap_ms:
                raise _Cap()
            try:
                pairs = self._read(sess, unit, ri, li)
            except SessionError:
                raise Pause("rendering", li, scope=unit["arms"])
            if pairs[0][0]["check"] is not None:
                self._compare(pairs)
            self._accept(pairs, unit, unit_ids, unit_hashes)
            try:                                               # ps:78: a teacher-forced answer whose ids are not
                self._advance(sess, ri, pairs[-1][0] if sess.form == "A" else None,   # the scored label's, or a
                              master.roles if master is not None else None)        # turn that does not compose,
            except SessionError:                               # stops the session before the next read, which is
                raise Pause("rendering", len(self.records), scope=unit["arms"])     # not launched, and pauses
        return sess

    # --- the stage -------------------------------------------------------------------------------------------
    def _prior_pauses(self) -> list:
        if self.report_path is None or not self.report_path.exists():
            return []
        rep = json.loads(self.report_path.read_text(encoding="utf-8"))
        if rep.get("schema") != REPORT_SCHEMA or not m_resume.same_json(rep.get("identity"), dict(self.ident)):
            raise RecordStop("the stage's report is not this stage's")
        end = rep.get("end_state")
        if end in FINAL_STATES:                            # N5 and note 5: a final end state refuses an invocation
            why = ("a CAP is final under its lock; a continuation past it is a new lock version (N5)" if end == "CAP"
                   else "a COMPLETE stage is closed (note 5)")
            raise RecordStop(f"the stage's report ends in {end}: {why}")
        return list(rep.get("pauses", []))

    def _replay_pauses(self, prior: list, units: Sequence[Mapping]) -> None:
        """The records' calls through the monitors; every record-borne recorded pause reproduced, in order, keeping
        its id; a fire the report does not hold (an invocation that died before its report) gets the next id."""
        arms_of = {u["unit_id"]: u["arms"] for u in units}
        events = []
        recs = self.records
        k = 0
        while k < len(recs):
            r = recs[k]
            size = 4 if r["kind"] == "rerun-shadow" else 2 if r["kind"] in ("shadow", "check-shadow") else 1
            call = recs[k:k + size]
            ev = self._observe_call(call, arms_of[r["unit_id"]])
            if ev is not None:
                events.append(ev)
            k += len(call)
        borne = [p for p in prior if p["kind"] in RECORD_BORNE and not p.get("tail")]
        if len(events) < len(borne):
            raise RecordStop("the records' replay does not reproduce a recorded pause")
        for j, (kind, li, also, batch, scope) in enumerate(events):
            if j < len(borne):
                p = borne[j]
                if (p["kind"], p["launch_index"]) != (kind, li):
                    raise RecordStop("the records' replay does not reproduce a recorded pause")
        # ids: the prior report's pauses keep theirs, in their order; a new record-borne fire takes the next
        self.pauses = [dict(p) for p in prior]
        for kind, li, also, batch, scope in events[len(borne):]:
            self._new_pause(kind, li, also, batch, scope)
        ids = {p["pause_id"] for p in self.pauses}
        if [p["pause_id"] for p in self.pauses] != list(range(len(self.pauses))):
            raise RecordStop("the report's pause ids are not 0..n-1 in order")
        unknown = set(self.rulings) - ids
        if unknown:
            raise RecordStop(f"rulings name no pause: {sorted(unknown)}")
        for p in self.pauses:
            if p["pause_id"] in self.rulings:
                p["ruling_sha256"] = self.rulings[p["pause_id"]]

    def run(self) -> dict:
        store = self.inp.store
        store.ensure()
        loaded = store.load()
        units = list(self.inp.units if self.inp.units is not None else schema.run_order())
        if [u["unit_id"] for u in units] != [u["unit_id"] for u in store.units]:
            raise AssertionError("the runner's units are not the store's")
        self.records = list(loaded.records)
        self.start_li = len(self.records)
        self.by_id = {r["read_id"]: r for r in self.records}
        self.hashes = dict(loaded.hashes)
        self.used_ms = sum(r["duration_ms"] for r in self.records)
        self._replay_pauses(self._prior_pauses(), units)
        self.invocations = store.begin_invocation(self.start_li)     # N2: after every refusal, before any read
        standing = [p for p in self.pauses if p["ruling_sha256"] is None]
        if standing:
            return self._report("PAUSE", loaded, units)
        ruled_tail = {p["launch_index"] for p in self.pauses if p.get("tail")}
        by_unit: dict = {}
        for r in self.records:
            by_unit.setdefault(r["unit_id"], []).append(r)
        end = "COMPLETE"
        try:
            for u in units:
                if u["unit_id"] in loaded.closed_units:
                    continue
                mine = by_unit.get(u["unit_id"], [])
                ids, hashes = [], []
                master = None
                for arm in u["arms"]:
                    done = [r for r in mine if r["arm"] == arm]
                    sess = self._session(u, arm, done, ids, hashes, master)
                    master = sess if schema.YOKE.get(arm) else master
                rows = {rid: [self.by_id[rid]["capture"]["row"]] for rid in ids
                        if self.by_id[rid]["capture"] is not None}
                store.close_unit(u, ids, hashes, rows)
        except Pause as p:
            self._new_pause(p.kind, p.launch_index, p.also, p.batch, p.scope)
            end = "PAUSE"
        except _Cap:
            end = "CAP"
        if end in ("COMPLETE", "CAP") and self.mon.tile_trials:  # the stage's tail, when no read remains to launch
            batch = self.mon.evaluate()
            li = len(self.records)
            if batch is not None and li not in ruled_tail and "fidelity-binomial" not in self.mon.counting:
                self._new_pause("fidelity-binomial", li, (), batch, batch["arms"], tail=True)
                end = "PAUSE"
        return self._report(end, loaded, units)

    def _report(self, end: str, loaded, units: Sequence[Mapping]) -> dict:
        planned = {a: 0 for a in schema.ARMS}
        for u in units:
            for a in u["arms"]:
                planned[a] += schema.reads_per_session(a)
        obtained = {a: 0 for a in schema.ARMS}
        for r in self.records:
            if r["kind"] not in schema.RERUN_KINDS:              # a re-run is no planned read (Q3 (c))
                obtained[r["arm"]] += 1
        checks = [r for r in self.records if r["check"] is not None]
        reruns = [r for r in self.records if r["kind"] in schema.RERUN_KINDS]
        rep = {"schema": REPORT_SCHEMA, "identity": dict(self.ident), "end_state": end,
               "records": len(self.records), "invocations": self.invocations,
               "per_arm": {a: {"planned": planned[a], "obtained": obtained[a],
                               "complete": planned[a] > 0 and obtained[a] == planned[a]} for a in schema.ARMS},
               "pauses": self.pauses,
               "standing": [{"pause_id": p["pause_id"], "kind": p["kind"], "launch_index": p["launch_index"]}
                            for p in self.pauses if p["ruling_sha256"] is None],
               "binomial_state": self.mon.state(), "counters": dict(self.mon.counters),
               "checks": {"equal": sum(r["check"]["equal"] for r in checks),
                          "unequal": sum(not r["check"]["equal"] for r in checks)},
               "cross_process": {"equal": sum(r["check"]["cross_process_equal"] for r in reruns),
                                 "unequal": sum(not r["check"]["cross_process_equal"] for r in reruns)},
               "set_aside": [list(x) for x in loaded.set_aside],
               "cap": {"cap_ms": self.cap_ms, "used_ms": self.used_ms,
                       "hit": self.cap_ms is not None and self.used_ms >= self.cap_ms}}
        if self.report_path is not None:
            self.report_path.parent.mkdir(parents=True, exist_ok=True)
            m_resume.atomic_write_json(self.report_path, rep)
        return rep
