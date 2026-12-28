"""PROPOSAL-s -- the record form (v0.2 §2.4: "one record per read, appended in a form whose cost does not grow with
the cell ..., the cell's hash list written at the session's close"; the build block's K4, K6, K8).

Under the stage's root (``data/s/ckpt/<stage>/``; never ``data/s/pool/``, ``data/s/ids/`` or ``data/s/gfid/``, and
for a stage other than the campaign never under the campaign's store or report class, ``guard.refuse_campaign``):
  * ``identity.json``                 the stage identity, written at the stage's first invocation; a resume under
                                      another identity is refused (no splice across code, backend, pod or cap);
  * ``<arm>__<direction>.jsonl``      one line per read, appended and fsynced; a read pair (shadow and steered)
                                      goes in one append;
  * ``<arm>__<direction>.L<l>.npy``   float32 [capacity, d_model] per capture layer, for the capture arms the
                                      stage's units hold, created whole (zeros) under a temporary name, fsynced and
                                      renamed into place at the stage's start; rows are addressed by (session, read,
                                      member) and written in place, a pair's two rows in one map per layer;
  * ``units.jsonl``                   one close line per unit: its slots' read ids, their lines' sha256s and the
                                      capture rows;
  * ``invocations.jsonl``             one line per invocation (N2, the seat's raw of 2026-12-05, §3): its index,
                                      its first launch index and whether it resumed, appended and fsynced before
                                      its first read (``begin_invocation``).
G-FID-s's driver writes two blind outputs of its own beside them, ``gfid_tables.json`` and ``gfid_stage.json`` (the
seat's answers on the false pauses of 2026-12-27, §4): the store addresses its files by name and lists no folder,
so it never reads them.

Every append is O(1) in the records present. ``load`` replays once per invocation (n's replay, the survey's 5.1),
planning before it repairs: a crash can tear only the last write, so at most one file may end torn -- a cut line,
or the whole-line head of one call (a shadow without its steered partner; a re-run pair, alone or with its check
pair's shadow), which can only hold the highest launch indices -- and the whole records must be the run order's
first slots, a yoke's re-run pair (the seat's Q3 (c)) admitted only right before its check pair. The invocation
lines are checked in order: the first begins at launch index 0, their first launch indices never decrease, none
passes the records on disk, and records on disk need at least one line. Only when every check holds is a torn tail
moved aside to ``<file>.abandoned`` (appended, never deleted) and the file cut back; anything else is a STOP with
nothing truncated.

n's row writer (``cells._write_row``) is not used: it creates its file afresh at row 0, which under s's addressing
would zero the rows a re-run leaves in place.
"""
from __future__ import annotations

import hashlib
import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Mapping, Sequence

import numpy as np

from ..adapters.base import sha16_arr
from ..m import resume as m_resume
from . import guard, schema

DTYPE = np.dtype("<f4")


class RecordStop(SystemExit):
    """The records on disk are not a state this runner may continue from: a STOP for the seat, never repaired."""


def line_bytes(rec: Mapping) -> bytes:
    return (json.dumps(rec, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")


def line_sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _fsync_file(path: Path) -> None:
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def _no_constant(name: str):
    raise ValueError(f"non-finite JSON constant {name}")


def planned_slots(units: Sequence[Mapping] | None = None) -> list[tuple[str, str]]:
    """Every read slot of ``units`` (the run order by default) in launch order: (unit_id, read_id)."""
    out = []
    for u in (units if units is not None else schema.run_order()):
        out += [(u["unit_id"], rid) for rid in schema.unit_slots(u)]
    return out


def torn_call(kinds: Sequence[str]) -> int:
    """How many whole records at a file's end are the head of a call a crash cut short: a re-run pair with its check
    pair's shadow (3), a re-run pair alone (2), or a call's lone first member (1). A re-run pair is never written
    without its check pair (Q3 (c): one call, one append)."""
    if list(kinds[-3:]) == list(schema.RERUN_KINDS) + ["check-shadow"]:
        return 3
    if list(kinds[-2:]) == list(schema.RERUN_KINDS):
        return 2
    return 1 if kinds and kinds[-1] in ("shadow", "check-shadow", "rerun-shadow") else 0


@dataclass
class Loaded:
    records: list = field(default_factory=list)           # every whole record, in launch order
    hashes: dict = field(default_factory=dict)            # read_id -> its line's sha256
    closed_units: list = field(default_factory=list)      # unit ids with a close line, in order
    set_aside: list = field(default_factory=list)         # (file name, bytes moved aside)
    invocations: list = field(default_factory=list)       # the invocation lines on disk, in order (N2)


class Store:
    def __init__(self, root: str | os.PathLike, identity: Mapping, units: Sequence[Mapping] | None = None) -> None:
        self.root = guard.refuse_out(root)
        for inp in ("pool", "ids", "gfid"):
            if guard._within(self.root, (guard.S_ROOT / inp).resolve()):
                raise guard.GuardStop(f"data/s/{inp}/ holds inputs of record or readable outputs, never a stage's "
                                      "records")
        schema.check_identity(identity)
        guard.refuse_campaign(root, identity["stage"])      # the root as written and as resolved
        self.identity = dict(identity)
        self.d_model = int(identity["d_model"])
        self.band = [int(l) for l in identity["band"]]
        self.units = [dict(u) for u in (units if units is not None else schema.run_order())]
        if [u["unit_index"] for u in self.units] != list(range(len(self.units))):
            raise AssertionError("a stage's units are indexed 0..n-1 in order")
        self.slots = planned_slots(self.units)
        self.n_rerun = 0             # re-run records before the next launch index (Q3 (c)); ``load`` counts them
        self.capture_files = sorted({(a, u["direction_id"]) for u in self.units for a in u["arms"]
                                     if a in schema.CAPTURE_ARMS})

    # --- paths -----------------------------------------------------------------------------------------------
    def records_path(self, arm: str, d: str) -> Path:
        return self.root / f"{schema.file_stem(arm, d)}.jsonl"

    def capture_path(self, arm: str, d: str, layer: int) -> Path:
        return self.root / f"{schema.file_stem(arm, d)}.L{int(layer)}.npy"

    @property
    def units_path(self) -> Path:
        return self.root / "units.jsonl"

    @property
    def identity_path(self) -> Path:
        return self.root / "identity.json"

    @property
    def invocations_path(self) -> Path:
        return self.root / "invocations.jsonl"

    # --- the stage's start -----------------------------------------------------------------------------------
    def ensure(self) -> None:
        """The root, its identity (written once; any other refused) and every capture array at its shape."""
        self.root.mkdir(parents=True, exist_ok=True)
        if self.identity_path.exists():
            prior = json.loads(self.identity_path.read_text(encoding="utf-8"), parse_constant=_no_constant)
            if not m_resume.same_json(prior, self.identity):
                raise RecordStop("the stage's records were written under another identity: no splice (rule 27)")
        else:
            m_resume.atomic_write_json(self.identity_path, self.identity)
        made = False
        for arm, d in self.capture_files:
            cap = schema.capture_capacity(arm)
            for l in self.band:
                p = self.capture_path(arm, d, l)
                if p.exists():
                    del_ = self._open(p, cap, "r")
                    del del_
                    continue
                tmp = p.with_name(p.name + ".creating")
                arr = np.lib.format.open_memmap(tmp, mode="w+", dtype=DTYPE, shape=(cap, self.d_model))
                arr.flush()
                del arr
                _fsync_file(tmp)
                os.replace(tmp, p)
                made = True
        if made:
            m_resume._fsync_dir(self.root)

    def _open(self, p: Path, capacity: int, mode: str) -> np.ndarray:
        try:
            arr = np.load(p, mmap_mode=mode, allow_pickle=False)
        except (OSError, ValueError) as e:
            raise RecordStop(f"{p.name}: a capture array is missing or unreadable ({type(e).__name__})")
        if arr.dtype != DTYPE or arr.shape != (capacity, self.d_model):
            raise RecordStop(f"{p.name}: not float32 ({capacity}, {self.d_model})")
        return arr

    def _write_rows(self, recs_caps: Sequence[tuple[Mapping, Mapping]]) -> None:
        """The capture rows of one call (a read or a pair), one map per layer for all of them."""
        todo = [(r, c) for r, c in recs_caps if r["capture"] is not None]
        if not todo:
            return
        arm, d = todo[0][0]["arm"], todo[0][0]["direction_id"]
        cap = schema.capture_capacity(arm)
        for r, c in todo:
            for l in self.band:
                if sha16_arr(np.asarray(c[l], dtype=DTYPE)) != r["capture"]["sha16"][str(l)]:
                    raise AssertionError(f"{r['read_id']}: layer {l}'s row is not the record's")
        for l in self.band:
            p = self.capture_path(arm, d, l)
            arr = self._open(p, cap, "r+")
            for r, c in todo:
                arr[int(r["capture"]["row"])] = np.asarray(c[l], dtype=DTYPE)
            arr.flush()
            del arr
            _fsync_file(p)

    # --- appends ---------------------------------------------------------------------------------------------
    def append(self, pairs: Sequence[tuple[dict, Mapping]], first_launch_index: int) -> list[str]:
        """One call's records (one read, one read pair, or a re-run pair and its check pair) and their captures: each
        record checked and asserted in its planned slot (a re-run record in the one its check pair's shadow admits),
        the call's shape asserted, its rows written, then the lines appended to the arm's file in one write and
        fsynced. Returns the lines' sha256s."""
        if not pairs:
            return []
        files = {(r["arm"], r["direction_id"]) for r, _ in pairs}
        if len(files) != 1:
            raise AssertionError("one append writes one arm's file")
        out, blob = [], b""
        nr = self.n_rerun
        for j, (rec, _caps) in enumerate(pairs):
            li = first_launch_index + j
            schema.check_record(rec, self.identity)
            c = li - nr                                        # the static slot this launch index reaches
            want = None
            if 0 <= c < len(self.slots):
                want = schema.rerun_slot(self.slots[c], rec["kind"]) if rec["kind"] in schema.RERUN_KINDS \
                    else self.slots[c]
            if rec["launch_index"] != li or (rec["unit_id"], rec["read_id"]) != want:
                raise AssertionError(f"{rec['read_id']} is not the planned slot at launch index {li}")
            nr += rec["kind"] in schema.RERUN_KINDS
            b = line_bytes(rec)
            out.append(line_sha256(b))
            blob += b
        if tuple(r["kind"] for r, _ in pairs) not in schema.CALL_SHAPES:
            raise AssertionError("not one call's records: a read, a read pair, or a re-run pair and its check pair")
        self._write_rows(pairs)
        arm, d = next(iter(files))
        p = self.records_path(arm, d)
        new = not p.exists()
        with open(p, "ab") as f:
            f.write(blob)
            f.flush()
            os.fsync(f.fileno())
        if new:
            m_resume._fsync_dir(self.root)
        self.n_rerun = nr
        return out

    def close_unit(self, unit: Mapping, read_ids: Sequence[str], hashes: Sequence[str],
                   capture_rows: Mapping[str, list]) -> None:
        line = {"schema": schema.UNIT_SCHEMA, "unit_index": int(unit["unit_index"]), "unit_id": unit["unit_id"],
                "records": list(read_ids), "record_sha256": list(hashes), "capture_rows": dict(capture_rows)}
        schema.check_unit_line(line, self.units)
        new = not self.units_path.exists()
        with open(self.units_path, "ab") as f:
            f.write(line_bytes(line))
            f.flush()
            os.fsync(f.fileno())
        if new:
            m_resume._fsync_dir(self.root)

    def begin_invocation(self, first_launch_index: int) -> int:
        """N2 (the seat's raw of 2026-12-05, §3): this invocation's line, appended and fsynced before its first read
        -- its index, its first launch index and whether it resumed. The lines on disk are the replay's, a torn
        tail already set aside; a first launch index before its predecessor's is a STOP. Returns the count of lines
        on disk, this one included (the report's ``invocations``)."""
        p = self.invocations_path
        data = p.read_bytes() if p.exists() else b""
        lines, keep = self._parse(data)
        if keep < len(data):
            raise RecordStop("invocations.jsonl ends torn: the replay sets a torn tail aside before an invocation")
        for i, (prior, _b) in enumerate(lines):
            schema.check_invocation_line(prior, i)
        k = len(lines)
        if lines and lines[-1][0]["first_launch_index"] > first_launch_index:
            raise RecordStop("an invocation's first launch index before its predecessor's (N2)")
        line = {"schema": schema.INVOCATION_SCHEMA, "invocation": k, "first_launch_index": int(first_launch_index),
                "resumed": k > 0}
        schema.check_invocation_line(line, k)
        new = not p.exists()
        with open(p, "ab") as f:
            f.write(line_bytes(line))
            f.flush()
            os.fsync(f.fileno())
        if new:
            m_resume._fsync_dir(self.root)
        return k + 1

    # --- replay ----------------------------------------------------------------------------------------------
    @staticmethod
    def _parse(data: bytes) -> tuple[list, int]:
        """Whole lines as (record, bytes) up to the first cut or unparsable line; the byte offset kept."""
        recs, pos, keep = [], 0, 0
        while pos < len(data):
            nl = data.find(b"\n", pos)
            if nl < 0:
                break
            b = data[pos:nl + 1]
            try:
                rec = json.loads(b.decode("utf-8"), parse_constant=_no_constant)
            except ValueError:
                break
            recs.append((rec, b))
            pos = nl + 1
            keep = pos
        return recs, keep

    def load(self, *, repair: bool = True) -> Loaded:
        """The replay: plan, check, and only then repair (the module's docstring)."""
        loaded = Loaded()
        if not self.root.exists():
            return loaded
        if self.identity_path.exists():
            prior = json.loads(self.identity_path.read_text(encoding="utf-8"), parse_constant=_no_constant)
            if not m_resume.same_json(prior, self.identity):
                raise RecordStop("the stage's records were written under another identity: no splice (rule 27)")
        torn: list = []                                        # (path, keep, set-aside records)
        whole: list = []
        for arm in schema.ARMS:
            for d in schema.directions_of(arm):
                p = self.records_path(arm, d)
                if not p.exists():
                    continue
                data = p.read_bytes()
                recs, keep = self._parse(data)
                if keep < len(data) and data.find(b"\n", keep) >= 0:
                    raise RecordStop(f"{p.name}: an unparsable line before the file's end")
                aside = []
                for _ in range(torn_call([r.get("kind") for r, _b in recs])):
                    aside.insert(0, recs[-1][0])
                    keep -= len(recs[-1][1])
                    recs.pop()
                if keep < len(data):
                    torn.append((p, keep, aside))
                whole += recs
        units_data = self.units_path.read_bytes() if self.units_path.exists() else b""
        ulines, ukeep = self._parse(units_data)
        if ukeep < len(units_data):
            if units_data.find(b"\n", ukeep) >= 0:
                raise RecordStop("units.jsonl: an unparsable line before the file's end")
            torn.append((self.units_path, ukeep, []))
        inv_data = self.invocations_path.read_bytes() if self.invocations_path.exists() else b""
        ilines, ikeep = self._parse(inv_data)
        if ikeep < len(inv_data):
            if inv_data.find(b"\n", ikeep) >= 0:
                raise RecordStop("invocations.jsonl: an unparsable line before the file's end")
            torn.append((self.invocations_path, ikeep, []))
        if len(torn) > 1:
            raise RecordStop(f"{len(torn)} files end torn; a crash tears only the last write -- nothing truncated")
        maps: dict = {}
        try:
            for rec, b in whole:
                schema.check_record(rec, self.identity)
                if rec["capture"] is not None:
                    for l in self.band:
                        key = (rec["arm"], rec["direction_id"], l)
                        if key not in maps:
                            maps[key] = self._open(self.capture_path(*key), schema.capture_capacity(rec["arm"]), "r")
                        got = sha16_arr(np.array(maps[key][int(rec["capture"]["row"])]))
                        if got != rec["capture"]["sha16"][str(l)]:
                            raise RecordStop(f"{rec['read_id']}: capture row {rec['capture']['row']} at layer {l} "
                                             "is not the record's")
                loaded.hashes[rec["read_id"]] = line_sha256(b)
        finally:
            maps.clear()
        allrecs = sorted((r for r, _ in whole), key=lambda r: r["launch_index"])
        nr, k = 0, 0                                           # re-run records so far; the launch index
        while k < len(allrecs):
            rec, c = allrecs[k], k - nr                        # c: the static slot this launch index reaches
            if c >= len(self.slots):
                raise RecordStop(f"the records on disk are not the run order's first reads (at launch index {k})")
            if rec["kind"] in schema.RERUN_KINDS:              # a re-run pair, then the check pair its slot holds
                want = [schema.rerun_slot(self.slots[c], kd) for kd in schema.RERUN_KINDS] + [self.slots[c]]
                got = [(r["unit_id"], r["read_id"]) for r in allrecs[k:k + 3]]
                if got != want or [r["launch_index"] for r in allrecs[k:k + 2]] != [k, k + 1]:
                    raise RecordStop(f"the records on disk are not the run order's first reads (a re-run pair at "
                                     f"launch index {k} not right before its check pair)")
                nr, k = nr + 2, k + 2
                continue
            if rec["launch_index"] != k or (rec["unit_id"], rec["read_id"]) != self.slots[c]:
                raise RecordStop(f"the records on disk are not the run order's first reads (at launch index {k})")
            k += 1
        for _p, _keep, aside in torn:
            for j, r in enumerate(aside):
                if r.get("launch_index") != len(allrecs) + j:
                    raise RecordStop("a torn call that is not the last write -- nothing truncated")
        by_unit: dict = {}
        for r in allrecs:
            by_unit.setdefault(r["unit_id"], []).append(r["read_id"])
        for i, (line, _b) in enumerate(ulines):
            schema.check_unit_line(line, self.units)
            if line["unit_index"] != i:
                raise RecordStop("units.jsonl is not the run order's prefix")
            if line["records"] != by_unit.get(line["unit_id"], []):
                raise RecordStop(f"{line['unit_id']}: the close line's records are not the unit's records on disk")
            for rid, h in zip(line["records"], line["record_sha256"]):
                if loaded.hashes.get(rid) != h:
                    raise RecordStop(f"{line['unit_id']}: a record's line is not the close line's")
            loaded.closed_units.append(line["unit_id"])
        prev = 0
        for i, (line, _b) in enumerate(ilines):                # N2: one line per invocation, in order
            schema.check_invocation_line(line, i)
            if i == 0 and line["first_launch_index"] != 0:
                raise RecordStop("invocations.jsonl: the first invocation's first launch index is not 0")
            if line["first_launch_index"] < prev:
                raise RecordStop("invocations.jsonl: a first launch index before its predecessor's")
            if line["first_launch_index"] > len(allrecs):
                raise RecordStop("invocations.jsonl: a first launch index past the records on disk")
            prev = line["first_launch_index"]
        if allrecs and not ilines:
            raise RecordStop("records on disk with no invocation line (N2)")
        loaded.invocations = [line for line, _b in ilines]
        if torn:                                               # every check holds: only now is anything moved
            if not repair:
                raise RecordStop(f"{torn[0][0].name}: a torn tail; replay with repair to set it aside")
            p, keep, _aside = torn[0]
            data = p.read_bytes()
            ab = p.with_name(p.name + ".abandoned")
            with open(ab, "ab") as f:
                f.write(data[keep:])
                f.flush()
                os.fsync(f.fileno())
            with open(p, "r+b") as f:
                f.truncate(keep)
                f.flush()
                os.fsync(f.fileno())
            loaded.set_aside.append((p.name, len(data) - keep))
        loaded.records = allrecs
        self.n_rerun = nr
        return loaded
