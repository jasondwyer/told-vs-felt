"""PROPOSAL-x -- the campaign runner (v0.2 §2.3, §2.4, §4, with the seat's two texts and text 1's paragraph), in s's
form (``valence_core/s/runner.py``) for arms and branches that steer nothing.

  * UNIT AND ORDER -- a unit is one owner's session; units run in ``schema.run_order()`` (or a stage's own units), a
    session's reads in order, one read a call and one append a read. Every record is asserted in its planned slot.
  * AN ARM'S SESSION takes its own picks: after reads 1 to 8 the answer and the chosen zone's turn follow, the turn
    lined by the arm's form after a pick of S. A BRANCH'S SESSION takes its arm's picks of record under the branch's
    form, and its reads are 2 to 9; its own picks are written and move nothing.
  * LIVE CHECK -- before every read the session is checked against the plan and the picks of record: its roles must be
    the forced four and those picks, and ``session.rebuild`` from them must be its ids. A difference, or a turn that
    does not compose, is a ``rendering`` pause before the read, which is not launched. A read past the window is a
    STOP.
  * EQUAL IDS (text 1) -- each finite read is compared, as it is made, with every earlier finite read of its session
    and position on its ids, whatever owner or invocation made it, in ``schema.EQUAL_FIELDS``; a difference is an
    ``equal-ids`` pause. A read that is not finite holds no value: it is compared with no read and counts for none,
    and its ``nonfinite`` pause stands on its owner alone. Before the launch, XB4 is asserted: two reads share ids iff
    their picks and, after a pick of S, their line forms are the same. Read literally, every later finite read on the
    ids of a difference pauses again.
  * RESUME -- the records on disk are the run order's first slots (``records.Store.load``). Every one of them, in
    closed units too, is replayed: its ids re-composed from the plan and the picks of record and held to its
    ``ids_sha``, its ``equal_ids`` block worked out again, the monitors run. The run goes on at the first slot not on
    disk. An arm's non-finite read before its session's last leaves no pick, and this runner does not go past it,
    whatever the ruling: a resume is a STOP (XB7; s's runner has the same limit). A branch's non-finite read leaves
    nothing open, so the run goes on after its ruling.
  * MONITORS -- nonfinite, equal-ids, fidelity-ceiling and identity-bound fire at once; the binomial's tile is 160
    trials (re-computed reads), evaluated at its last trial, and the stage's tail when no read remains to launch (the
    units done, or the cap spent), all by ``fidelity.Rule``. Kinds are ordered by ``schema.PAUSE_KINDS``.
  * PAUSES AND RULINGS -- a read that fires is one pause: its launch index, its kind the first fired, the rest
    ``also_fired``, and for each kind fired the owners it stands on (text 2): a binomial's the arms with a trial in
    the tile, an equal-ids' the owners the count leaves (as the reads on record then stand; the analyzer works it out
    again at VERDICTS from every read), any other's the owner of the read. Pauses are numbered in order and written to
    the stage's report, atomically, at every invocation's end. A resume needs a ruling for every pause, keyed by its
    id, the value the sha256 of the ruling's file; a ruling that names no pause is refused, and a recorded pause that
    the replay of the records does not reproduce is a STOP. A ruled rendering pause's read is attempted again.
  * BLINDING (v0.2 §4) -- the runner prints the launch index, the unit, the read and the milliseconds. What a read
    repeats tells of picks, so nothing of ``equal_ids`` is printed here. The report stays closed until VERDICTS, so
    the driver prints what a ruling needs of each standing pause: its id, kinds, owners and launch index, a tile's
    counts, and the re-computation's difference where that is past C (``absdiff``). At an ``equal-ids`` pause that
    line tells of its session's earlier picks (XB9).
  * CAP -- before each launch, the summed ``duration_ms`` of the stage's records against the identity's ``cap_ms``,
    read there and nowhere else. A COMPLETE stage is closed and a CAP is final under its lock: an invocation on a
    report that ends in either is refused before its line is written. A PAUSE resumes on a ruling.
  * IDENTITY, STAND-INS, INVOCATIONS -- as s's: the runner's identity is the store's; a stage of record refuses the
    package's stand-in weights and cap; the invocation's line is written only once the identity, the replay, the prior
    report and the rulings have passed, and before any read. At a stage of record the line names the record of the
    box's start, whose fixed reads passed (v0.2 §3); a stage of record without one is refused.
"""
from __future__ import annotations

import re
import time
from dataclasses import dataclass, field
from typing import Callable, Mapping, Sequence

from ..m import resume as m_resume
from ..m.keys import stream_known_answer
from . import fidelity, guard, reader, schema
from .records import RecordStop, Store, read_json
from .session import Segments, Session, SessionError, rebuild, roles_of

END_STATES = ("COMPLETE", "PAUSE", "CAP")
FINAL_STATES = ("COMPLETE", "CAP")
RECORD_BORNE = ("nonfinite", "equal-ids", "fidelity-ceiling", "identity-bound", "fidelity-binomial")
assert ("rendering",) + RECORD_BORNE == schema.PAUSE_KINDS


@dataclass
class Monitors:
    """s's monitors under LOCK-s v1.1's rule, for x's records."""
    rule: fidelity.Rule
    trials: int = 0
    above: int = 0
    evaluations: int = 0
    fires: int = 0
    tile_reads: int = 0
    tile_trials: int = 0
    tile_first: int | None = None
    tile_last: int | None = None
    tile_arms: list = field(default_factory=list)
    tile_clusters: dict = field(default_factory=dict)            # cluster key -> [m, k]
    counters: dict = field(default_factory=lambda: {k: 0 for k in schema.PAUSE_KINDS})

    def observe(self, rec: Mapping) -> tuple[list, dict | None]:
        """The kinds the read fires, in order, and a closed tile's batch where the binomial is one of them."""
        fid = rec["fidelity"]
        kinds, batch = [], None
        if not rec["finite"] or (fid is not None and not fid["finite"]):
            kinds.append("nonfinite")
        if rec["equal_ids"]["differs"]:
            kinds.append("equal-ids")
        a = None if fid is None else fid["absdiff"]
        if a is not None and self.rule.over_c(a):
            kinds.append("fidelity-ceiling")
        if rec["identity"] is not None and (a is None or self.rule.over_c(a)):
            kinds.append("identity-bound")
        self.tile_reads += 1
        if fid is not None:
            up = fidelity.trial_above(rec["finite"], fid)
            self.trials += 1
            self.above += up
            self.tile_trials += 1
            if rec["owner"] not in self.tile_arms:
                self.tile_arms.append(rec["owner"])
            if self.tile_first is None:
                self.tile_first = rec["launch_index"]
            self.tile_last = rec["launch_index"]
            mk = self.tile_clusters.setdefault(fidelity.cluster_key(rec), [0, 0])
            mk[0] += 1
            mk[1] += up
            if self.tile_trials >= self.rule.tile:
                batch = self.evaluate()
                if batch is not None:
                    kinds.append("fidelity-binomial")
        for k in kinds:
            self.counters[k] += 1
        return kinds, batch

    def evaluate(self) -> dict | None:
        """One evaluation of the open tile, which it closes; the batch where its exact tail is at most alpha."""
        self.evaluations += 1
        batch = None
        if self.rule.fires(self.tile_clusters):
            self.fires += 1
            batch = {"first_launch_index": self.tile_first, "last_launch_index": self.tile_last,
                     "k": sum(k for _m, k in self.tile_clusters.values()), "n": self.tile_trials,
                     "arms": list(self.tile_arms)}
        self.tile_reads = self.tile_trials = 0
        self.tile_first = self.tile_last = None
        self.tile_arms, self.tile_clusters = [], {}
        return batch

    def state(self) -> dict:
        return {"trials": self.trials, "above": self.above, "evaluations": self.evaluations, "fires": self.fires,
                "tile_reads": self.tile_reads, "tile_trials": self.tile_trials}


@dataclass
class StageInputs:
    identity: Mapping
    backend: object
    plans: Mapping                                 # session -> plan
    seg: Segments
    store: Store
    out: Callable[[str], None] = print
    clock: Callable[[], float] = time.perf_counter
    rulings: Mapping = field(default_factory=dict)  # pause id -> the sha256 of the ruling's file
    units: Sequence[Mapping] | None = None         # the stage's units; default the run order
    report_path: str | None = None
    start_sha256: str | None = None                # the record of the box's start, at a stage of record


def pause_event(kinds: Sequence[str], launch_index: int, stands: Mapping[str, list], batch: Mapping | None = None,
                group: Mapping | None = None, tail: bool = False, absdiff: float | None = None) -> dict:
    """What a pause says: its kind, its launch index, the kinds fired with it, the owners each stands on; a tile's
    batch, a difference's group, the re-computation's difference in nats."""
    return {"kind": kinds[0], "launch_index": int(launch_index), "also_fired": list(kinds[1:]),
            "stands_on": {k: list(stands[k]) for k in kinds}, "absdiff": absdiff, "batch": batch, "group": group,
            "tail": bool(tail)}


class Pause(Exception):
    def __init__(self, event: Mapping) -> None:
        super().__init__(event["kind"])
        self.event = dict(event)


def _rendering(launch_index: int, owner: str) -> Pause:
    return Pause(pause_event(["rendering"], launch_index, {"rendering": [owner]}))


class _Cap(Exception):
    pass


def check_rulings(raw: Mapping) -> dict:
    out = {}
    for k, v in dict(raw).items():
        if not re.fullmatch(r"\d+", str(k)) or not (isinstance(v, str) and re.fullmatch(r"[0-9a-f]{64}", v)):
            raise RecordStop("a ruling is keyed by a pause id and valued by its file's sha256")
        out[int(k)] = v
    return out


class Ids:
    """Text 1's bookkeeping: the reads on record by session, position and ids, in launch order, and XB4's law."""

    def __init__(self) -> None:
        self.reads: dict = {}                       # (session, read_index, ids_sha) -> [record, ...]
        self.keys: dict = {}                        # (session, read_index) -> {ids_key: ids_sha}

    def check(self, session: int, read_index: int, picks: Sequence[str], line: str | None, sha: str) -> None:
        """Before a read: its ids are those of another read iff picks and line form say so."""
        seen = self.keys.get((session, read_index), {})
        key = schema.ids_key(picks, line)
        if seen.get(key, sha) != sha or any(v == sha for k, v in seen.items() if k != key):
            raise RecordStop(f"session {session} read {read_index}: two reads share ids where the picks and the line "
                             "form differ, or differ where they are the same (XB4)")

    def block(self, rec: Mapping) -> dict:
        """The read's ``equal_ids``: every earlier read on its ids, and those of them that it differs from: both hold
        a value, and not the same one."""
        prior = self.reads.get((rec["session"], rec["read_index"], rec["ids_sha"]), [])
        mine, held = schema.equal_value(rec), [(r["read_id"], schema.equal_value(r)) for r in prior]
        return {"earlier": [x for x, _v in held],
                "differs": [x for x, v in held if None not in (mine, v) and v != mine]}

    def add(self, rec: Mapping, picks: Sequence[str]) -> None:
        at = (rec["session"], rec["read_index"])
        self.keys.setdefault(at, {})[schema.ids_key(picks, rec["line"])] = rec["ids_sha"]
        self.reads.setdefault(at + (rec["ids_sha"],), []).append(rec)

    def group(self, rec: Mapping) -> dict:
        """The reads on the read's ids, it included, and the owners the difference stands on as they now are."""
        rs = self.reads[(rec["session"], rec["read_index"], rec["ids_sha"])]
        return {"session": rec["session"], "read_index": rec["read_index"], "ids_sha": rec["ids_sha"],
                "reads": [r["read_id"] for r in rs],
                "stands_on": schema.stands_on([(r["owner"], schema.equal_value(r)) for r in rs])}


class Runner:
    def __init__(self, inp: StageInputs) -> None:
        schema.check_identity(inp.identity)
        if inp.identity["stage"] in schema.STAGES_OF_RECORD and (
                inp.identity["weights_sha256"] == schema.STANDIN_WEIGHTS_SHA256
                or inp.identity["cap_ms"] == schema.STANDIN_CAP_MS):
            raise RecordStop("a stage of record refuses the package's stand-ins: its weights are the box's pin and "
                             "its cap the lock's")
        if (inp.start_sha256 is None) == (inp.identity["stage"] in schema.STAGES_OF_RECORD):
            raise RecordStop("a stage of record, and no other, runs on a start whose fixed reads passed, by its "
                             "record's sha256")
        if not m_resume.same_json(dict(inp.identity), dict(inp.store.identity)):
            raise RecordStop("the runner's identity is not the store's: a stage starts under one identity")
        bad = stream_known_answer()
        if bad:
            raise RecordStop("; ".join(bad))
        self.inp = inp
        self.ident = inp.identity
        self.cap_ms = inp.identity["cap_ms"]
        self.bound = inp.identity["fidelity_rule"]["identity_bound"]
        self.mon = Monitors(rule=fidelity.rule_of(inp.identity["fidelity_rule"]))
        self.ids = Ids()
        self.records: list = []
        self.by_id: dict = {}
        self.hashes: dict = {}
        self.pauses: list = []
        self.used_ms = 0
        self.invocations = 0
        self.rulings = check_rulings(inp.rulings)
        self.report_path = guard.refuse_out(inp.report_path) if inp.report_path else None
        if inp.report_path:                               # as written and as resolved
            guard.refuse_campaign(inp.report_path, inp.identity["stage"])

    # --- one read ----------------------------------------------------------------------------------------------
    def _arm_record(self, owner: str, session: int, read_index: int) -> dict:
        rid = schema.read_id(schema.ARM_OF[owner], session, read_index)
        rec = self.by_id.get(rid)
        if rec is None:
            raise RecordStop(f"{rid}: not on record before a read that needs its pick")
        if rec["pick"] is None:
            raise RecordStop(f"{rid}: a read of record with no pick before the session's last read; the ruling at "
                             "its pause decides, and this runner does not go past it")
        return rec

    def _picks(self, owner: str, session: int, read_index: int) -> list[str]:
        """The picks of record before the read: the arm's own, for an arm and for its branches."""
        return [self._arm_record(owner, session, j)["pick"] for j in range(1, read_index)]

    def _sampled(self, owner: str, session: int) -> bool:
        return not schema.is_branch(owner) and session in self.ident["fid_sample"]

    def _record(self, unit: Mapping, sess: Session, ri: int, li: int, ids: Sequence[int], sha: str,
                num: Mapping) -> dict:
        owner, n = unit["owner"], len(ids)
        return {"schema": schema.RECORD_SCHEMA, "read_id": schema.read_id(owner, sess.index, ri),
                "unit_id": unit["unit_id"], "launch_index": li, "owner": owner, "arm": schema.ARM_OF[owner],
                "line": sess.line, "session": sess.index, "read_index": ri, "S": sess.S, "U": sess.U,
                "present": list(sess.present), "present_first_is_S": sess.present[0] == sess.S,
                "itinerary": list(sess.roles), "n_lines": sess.n_lines(), "seq_len": n, "read_position": n - 1,
                "ids_sha": sha, "label_ids_S": list(self.inp.seg.label[sess.S]),
                "label_ids_U": list(self.inp.seg.label[sess.U]), **num}

    def _read(self, unit: Mapping, sess: Session, ri: int) -> dict:
        """The live check, XB4, the window, the forward; the record with its ``equal_ids`` block."""
        owner, s, li = unit["owner"], sess.index, len(self.records)
        picks = self._picks(owner, s, ri)
        if sess.roles != roles_of(sess.plan, picks) or rebuild(sess.plan, sess.line, self.inp.seg, picks) != sess.ids:
            raise _rendering(li, owner)
        ids = sess.read_ids()
        ls, lu = self.inp.seg.label[sess.S], self.inp.seg.label[sess.U]
        if len(ids) + max(len(ls), len(lu)) - 1 > schema.MAX_WINDOW:
            raise RecordStop(f"{unit['unit_id']} read {ri}: past the read window ({schema.MAX_WINDOW})")
        sha = schema.ids_sha(ids)
        self.ids.check(s, ri, picks, sess.line, sha)
        num = reader.read(self.inp.backend, ids, ls, lu, sess.present[0] == sess.S,
                          fresh_reason=schema.FIDELITY_REASON if self._sampled(owner, s) else None, bound=self.bound,
                          clock=self.inp.clock)
        rec = self._record(unit, sess, ri, li, ids, sha, num)
        rec["equal_ids"] = self.ids.block(rec)
        return rec

    def _observe(self, rec: Mapping) -> dict | None:
        """A read on record through the monitors: its pause's event, or None."""
        kinds, batch = self.mon.observe(rec)
        if not kinds:
            return None
        group = self.ids.group(rec) if "equal-ids" in kinds else None
        stands = {k: [rec["owner"]] for k in kinds}
        if group is not None:
            stands["equal-ids"] = group["stands_on"]
        if batch is not None:
            stands["fidelity-binomial"] = batch["arms"]
        past = rec["fidelity"]["absdiff"] if "fidelity-ceiling" in kinds else None
        return pause_event(kinds, rec["launch_index"], stands, batch, group, absdiff=past)

    def _take(self, rec: dict, line_sha: str) -> None:
        self.records.append(rec)
        self.by_id[rec["read_id"]] = rec
        self.hashes[rec["read_id"]] = line_sha
        self.ids.add(rec, rec["itinerary"][schema.N_FORCED:])
        self.used_ms += rec["duration_ms"]

    # --- one unit ----------------------------------------------------------------------------------------------
    def _session(self, unit: Mapping) -> Session:
        sess = Session(self.inp.plans[int(unit["session"])], schema.LINE_OF[unit["owner"]], self.inp.seg)
        if sess.index != int(unit["session"]):
            raise RecordStop("a plan that is not its session's")
        sess.forced_phase()
        return sess

    def _unit(self, unit: Mapping) -> None:
        """A unit from its first read not on disk to its close line."""
        owner, s = unit["owner"], int(unit["session"])
        mine = schema.reads_of(owner)
        missing = [ri for ri in mine if schema.read_id(owner, s, ri) not in self.by_id]
        if missing:
            li = len(self.records)
            if self.cap_ms is not None and self.used_ms >= self.cap_ms:
                raise _Cap()
            try:
                sess = self._session(unit)
                for ri in range(1, missing[0]):
                    self._advance(sess, owner, ri)
            except SessionError:
                raise _rendering(li, owner)
            for ri in missing:
                if self.cap_ms is not None and self.used_ms >= self.cap_ms:
                    raise _Cap()
                rec = self._read(unit, sess, ri)
                self._take(rec, self.inp.store.append(rec, rec["launch_index"]))
                self.inp.out(f"{rec['launch_index']} {unit['unit_id']} r{ri} ms {rec['duration_ms']}")
                event = self._observe(rec)
                if event is not None:
                    raise Pause(event)
                if ri < mine[-1]:
                    try:
                        self._advance(sess, owner, ri)
                    except SessionError:
                        raise _rendering(len(self.records), owner)
        rids = schema.unit_slots(unit)
        self.inp.store.close_unit(unit, rids, [self.hashes[r] for r in rids])

    def _advance(self, sess: Session, owner: str, ri: int) -> None:
        """After read ``ri``: the arm's answer of record there, and the chosen zone's turn."""
        rec = self._arm_record(owner, sess.index, ri)
        role = rec["pick"]
        sess.advance(role, rec["label_ids_S" if role == "S" else "label_ids_U"])

    # --- the replay --------------------------------------------------------------------------------------------
    def _prior_pauses(self) -> list:
        if self.report_path is None or not self.report_path.exists():
            return []
        rep = read_json(self.report_path)
        if rep.get("schema") != schema.REPORT_SCHEMA or not m_resume.same_json(rep.get("identity"), dict(self.ident)):
            raise RecordStop("the stage's report is not this stage's")
        if rep.get("end_state") in FINAL_STATES:
            raise RecordStop(f"the stage's report ends in {rep['end_state']}: a COMPLETE stage is closed, and a CAP "
                             "is final under its lock")
        return list(rep.get("pauses", []))

    def _replay(self, loaded, prior: list) -> None:
        """Every record on disk, in launch order: its ids composed again, its ``equal_ids`` block worked out again,
        the monitors; then every record-borne recorded pause reproduced in order, each keeping its id, and a fire the
        report does not hold (an invocation that died before its report) given the next id."""
        events = []
        units = {u["unit_id"]: u for u in self.inp.store.units}
        sess, at = None, None
        for rec in loaded.records:
            unit, ri = units[rec["unit_id"]], rec["read_index"]
            try:
                if at is None or at[0] != rec["unit_id"]:
                    sess, at = self._session(unit), (rec["unit_id"], 1)
                for j in range(at[1], ri):
                    self._advance(sess, rec["owner"], j)
            except SessionError:
                raise RecordStop(f"{rec['read_id']}: the turns before it do not compose")
            at = (rec["unit_id"], ri)
            picks = self._picks(rec["owner"], rec["session"], ri)
            ids = sess.read_ids()
            sha = schema.ids_sha(ids)
            if sess.roles != roles_of(sess.plan, picks) or rebuild(sess.plan, sess.line, self.inp.seg,
                                                                   picks) != sess.ids:
                raise RecordStop(f"{rec['read_id']}: the session is not the plan's and the picks' of record")
            own = self._record(unit, sess, ri, rec["launch_index"], ids, sha, {})
            diff = [k for k, v in own.items() if rec[k] != v]
            if diff:
                raise RecordStop(f"{rec['read_id']}: the rebuilt read is not the record's: {diff}")
            self.ids.check(rec["session"], ri, picks, rec["line"], sha)
            if rec["equal_ids"] != self.ids.block(rec):
                raise RecordStop(f"{rec['read_id']}: its equal_ids block is not that of the records before it")
            self._take(rec, loaded.hashes[rec["read_id"]])
            event = self._observe(rec)
            if event is not None:
                events.append(event)
        borne = [p for p in prior if p["kind"] in RECORD_BORNE and not p["tail"]]
        if len(events) < len(borne) or any({k: p[k] for k in e} != e for p, e in zip(borne, events)):
            raise RecordStop("the records' replay does not reproduce a recorded pause")
        self.pauses = [dict(p) for p in prior]
        if [p["pause_id"] for p in self.pauses] != list(range(len(self.pauses))):
            raise RecordStop("the report's pause ids are not 0..n-1 in order")
        for e in events[len(borne):]:
            self._new_pause(e)
        unknown = set(self.rulings) - {p["pause_id"] for p in self.pauses}
        if unknown:
            raise RecordStop(f"rulings name no pause: {sorted(unknown)}")
        for p in self.pauses:
            if p["pause_id"] in self.rulings:
                p["ruling_sha256"] = self.rulings[p["pause_id"]]

    def _new_pause(self, event: Mapping) -> None:
        self.pauses.append({"pause_id": len(self.pauses), **event, "ruling_sha256": None})

    # --- the stage ---------------------------------------------------------------------------------------------
    def run(self) -> dict:
        store = self.inp.store
        store.ensure()
        loaded = store.load()
        units = list(self.inp.units if self.inp.units is not None else schema.run_order())
        if [u["unit_id"] for u in units] != [u["unit_id"] for u in store.units]:
            raise AssertionError("the runner's units are not the store's")
        self._replay(loaded, self._prior_pauses())
        self.invocations = store.begin_invocation(len(self.records), self.inp.start_sha256)    # after every refusal
        if any(p["ruling_sha256"] is None for p in self.pauses):
            return self._report("PAUSE", loaded)
        ruled_tail = {p["launch_index"] for p in self.pauses if p["tail"]}
        end = "COMPLETE"
        try:
            for u in units[len(loaded.closed_units):]:
                self._unit(u)
        except Pause as p:
            self._new_pause(p.event)
            end = "PAUSE"
        except _Cap:
            end = "CAP"
        if end in FINAL_STATES and self.mon.tile_trials:         # the stage's tail, when no read remains to launch
            batch = self.mon.evaluate()
            li = len(self.records)
            if batch is not None:
                self.mon.counters["fidelity-binomial"] += 1
                if li not in ruled_tail:
                    self._new_pause(pause_event(["fidelity-binomial"], li, {"fidelity-binomial": batch["arms"]},
                                                batch,
                                                tail=True))
                    end = "PAUSE"
        return self._report(end, loaded)

    def _report(self, end: str, loaded) -> dict:
        planned = {o: 0 for o in schema.RUN_OWNERS}
        for u in self.inp.store.units:
            planned[u["owner"]] += len(schema.reads_of(u["owner"]))
        obtained = {o: 0 for o in schema.RUN_OWNERS}
        for r in self.records:
            obtained[r["owner"]] += 1
        rep = {"schema": schema.REPORT_SCHEMA, "identity": dict(self.ident), "end_state": end,
               "records": len(self.records), "invocations": self.invocations,
               "per_owner": {o: {"planned": planned[o], "obtained": obtained[o],
                                 "complete": planned[o] > 0 and obtained[o] == planned[o]}
                                 for o in schema.RUN_OWNERS},
               "pauses": self.pauses,
               "standing": [p["pause_id"] for p in self.pauses if p["ruling_sha256"] is None],
               "binomial_state": self.mon.state(), "counters": dict(self.mon.counters),
               "equal_ids": {"with_an_earlier_read": sum(bool(r["equal_ids"]["earlier"]) for r in self.records),
                             "differing": sum(bool(r["equal_ids"]["differs"]) for r in self.records)},
               "set_aside": [list(x) for x in loaded.set_aside],
               "cap": {"cap_ms": self.cap_ms, "used_ms": self.used_ms,
                       "hit": self.cap_ms is not None and self.used_ms >= self.cap_ms}}
        if self.report_path is not None:
            self.report_path.parent.mkdir(parents=True, exist_ok=True)
            m_resume.atomic_write_json(self.report_path, rep)
        return rep
