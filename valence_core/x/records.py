"""PROPOSAL-x -- the record store, in s's form (``valence_core/s/records.py``) without its capture arrays and re-runs.

Under the stage's root (``data/x/ckpt/<stage>/``):
  * ``identity.json``       the stage identity, written at the stage's first invocation; a resume under another
                            identity is refused (no splice across code, backend, pod or cap);
  * ``<owner>.jsonl``       one line per read of that arm or branch, appended and fsynced, one append a read;
  * ``units.jsonl``         one close line per unit: its slots' read ids and their lines' sha256s;
  * ``invocations.jsonl``   one line per invocation, appended and fsynced before its first read.

Every append is O(1) in the records present. ``load`` replays once per invocation and plans before it repairs: a crash
can tear only the last write, so at most one file may end in a cut line, and the whole records must be the run order's
first slots. The invocation lines are checked in order: the first begins at launch index 0, the first launch indices
never decrease, none passes the records on disk, and records on disk need at least one line. Only when every check
holds is a torn tail moved aside to ``<file>.abandoned`` (appended, never deleted) and the file cut back; anything
else is a STOP with nothing truncated.
"""
from __future__ import annotations

import hashlib
import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Mapping, Sequence

from ..m import resume as m_resume
from . import guard, schema


class RecordStop(SystemExit):
    """The records on disk are not a state this runner may continue from: a STOP for the seat, never repaired."""


def line_bytes(rec: Mapping) -> bytes:
    return (json.dumps(rec, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")


def line_sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _no_constant(name: str):
    raise ValueError(f"non-finite JSON constant {name}")


def read_json(p: Path):
    return json.loads(Path(p).read_text(encoding="utf-8"), parse_constant=_no_constant)


def planned_slots(units: Sequence[Mapping]) -> list[tuple[str, str]]:
    """Every read slot of ``units`` in launch order: (unit_id, read_id)."""
    return [(u["unit_id"], rid) for u in units for rid in schema.unit_slots(u)]


def parse(data: bytes) -> tuple[list, int]:
    """Whole lines as (object, bytes) up to the first cut or unparsable line; the byte offset kept."""
    recs, keep = [], 0
    while keep < len(data):
        nl = data.find(b"\n", keep)
        if nl < 0:
            break
        b = data[keep:nl + 1]
        try:
            rec = json.loads(b.decode("utf-8"), parse_constant=_no_constant)
        except ValueError:
            break
        recs.append((rec, b))
        keep = nl + 1
    return recs, keep


@dataclass
class Loaded:
    records: list = field(default_factory=list)           # every whole record, in launch order
    hashes: dict = field(default_factory=dict)            # read_id -> its line's sha256
    closed_units: list = field(default_factory=list)      # unit ids with a close line, in order
    set_aside: list = field(default_factory=list)         # [file name, bytes moved aside]
    invocations: list = field(default_factory=list)       # the invocation lines on disk, in order


class Store:
    def __init__(self, root: str | os.PathLike, identity: Mapping, units: Sequence[Mapping] | None = None) -> None:
        self.root = guard.refuse_out(root)
        for inp in ("pool", "ids"):
            if guard.within(self.root, (guard.X_ROOT / inp).resolve()):
                raise guard.GuardStop(f"data/x/{inp}/ holds inputs of record, never a stage's records")
        schema.check_identity(identity)
        guard.refuse_campaign(root, identity["stage"])      # the root as written and as resolved
        self.identity = dict(identity)
        self.units = [dict(u) for u in (units if units is not None else schema.run_order())]
        if [u["unit_index"] for u in self.units] != list(range(len(self.units))):
            raise AssertionError("a stage's units are indexed 0..n-1 in order")
        if schema.order_sha256(self.units) != identity["run_order_sha256"]:
            raise AssertionError("the stage's units are not the identity's run order")
        self.slots = planned_slots(self.units)
        self.owners = [o for o in schema.RUN_OWNERS if any(u["owner"] == o for u in self.units)]

    # --- paths -----------------------------------------------------------------------------------------------
    def records_path(self, owner: str) -> Path:
        return self.root / f"{schema.file_stem(owner)}.jsonl"

    @property
    def units_path(self) -> Path:
        return self.root / "units.jsonl"

    @property
    def identity_path(self) -> Path:
        return self.root / "identity.json"

    @property
    def invocations_path(self) -> Path:
        return self.root / "invocations.jsonl"

    def _same_identity(self) -> None:
        if not m_resume.same_json(read_json(self.identity_path), self.identity):
            raise RecordStop("the stage's records were written under another identity: no splice (rule 27)")

    def ensure(self) -> None:
        """The root and its identity, written once; any other identity refused."""
        self.root.mkdir(parents=True, exist_ok=True)
        if self.identity_path.exists():
            self._same_identity()
        else:
            m_resume.atomic_write_json(self.identity_path, self.identity)

    # --- appends ---------------------------------------------------------------------------------------------
    def _append_line(self, p: Path, obj: Mapping) -> str:
        b = line_bytes(obj)
        new = not p.exists()
        with open(p, "ab") as f:
            f.write(b)
            f.flush()
            os.fsync(f.fileno())
        if new:
            m_resume._fsync_dir(self.root)
        return line_sha256(b)

    def append(self, rec: Mapping, launch_index: int) -> str:
        """One read's record: checked, asserted in its planned slot, appended to its owner's file and fsynced. Returns
        the line's sha256."""
        schema.check_record(rec, self.identity)
        want = self.slots[launch_index] if 0 <= launch_index < len(self.slots) else None
        if rec["launch_index"] != launch_index or (rec["unit_id"], rec["read_id"]) != want:
            raise AssertionError(f"{rec['read_id']} is not the planned slot at launch index {launch_index}")
        return self._append_line(self.records_path(rec["owner"]), rec)

    def close_unit(self, unit: Mapping, read_ids: Sequence[str], hashes: Sequence[str]) -> None:
        line = {"schema": schema.UNIT_SCHEMA, "unit_index": int(unit["unit_index"]), "unit_id": unit["unit_id"],
                "records": list(read_ids), "record_sha256": list(hashes)}
        schema.check_unit_line(line, self.units)
        self._append_line(self.units_path, line)

    def begin_invocation(self, first_launch_index: int, start_sha256: str | None = None) -> int:
        """This invocation's line, appended and fsynced before its first read. The lines on disk are the replay's, a
        torn tail already set aside; a first launch index before its predecessor's is a STOP. Returns the count of
        lines on disk, this one included."""
        p = self.invocations_path
        data = p.read_bytes() if p.exists() else b""
        lines, keep = parse(data)
        if keep < len(data):
            raise RecordStop("invocations.jsonl ends torn: the replay sets a torn tail aside before an invocation")
        for i, (prior, _b) in enumerate(lines):
            schema.check_invocation_line(prior, i, self.identity["stage"])
        k = len(lines)
        if lines and lines[-1][0]["first_launch_index"] > first_launch_index:
            raise RecordStop("an invocation's first launch index before its predecessor's")
        line = {"schema": schema.INVOCATION_SCHEMA, "invocation": k, "first_launch_index": int(first_launch_index),
                "resumed": k > 0, "start_sha256": start_sha256}
        schema.check_invocation_line(line, k, self.identity["stage"])
        self._append_line(p, line)
        return k + 1

    # --- replay ----------------------------------------------------------------------------------------------
    def load(self, *, repair: bool = True) -> Loaded:
        """The replay: plan, check, and only then repair (the module's docstring)."""
        loaded = Loaded()
        if not self.root.exists():
            return loaded
        if self.identity_path.exists():
            self._same_identity()
        torn: list = []                                        # (path, bytes kept)

        def lines_of(p: Path) -> list:
            data = p.read_bytes() if p.exists() else b""
            recs, keep = parse(data)
            if keep < len(data):
                if data.find(b"\n", keep) >= 0:
                    raise RecordStop(f"{p.name}: an unparsable line before the file's end")
                torn.append((p, keep))
            return recs

        whole = [(r, b, o) for o in self.owners for r, b in lines_of(self.records_path(o))]
        for o in schema.OWNERS:
            if o not in self.owners and self.records_path(o).exists():
                raise RecordStop(f"{o}.jsonl: records of an owner the stage does not run")
        ulines, ilines = lines_of(self.units_path), lines_of(self.invocations_path)
        if len(torn) > 1:
            raise RecordStop(f"{len(torn)} files end torn; a crash tears only the last write -- nothing truncated")
        for rec, b, o in whole:
            schema.check_record(rec, self.identity)
            if rec["owner"] != o:
                raise RecordStop(f"{rec['read_id']} in {o}'s file")
            loaded.hashes[rec["read_id"]] = line_sha256(b)
        allrecs = sorted((r for r, _b, _o in whole), key=lambda r: r["launch_index"])
        if len(allrecs) > len(self.slots):
            raise RecordStop("more records than the run order's slots")
        for k, rec in enumerate(allrecs):
            if rec["launch_index"] != k or (rec["unit_id"], rec["read_id"]) != self.slots[k]:
                raise RecordStop(f"the records on disk are not the run order's first reads (at launch index {k})")
        by_unit: dict = {}
        for r in allrecs:
            by_unit.setdefault(r["unit_id"], []).append(r["read_id"])
        for i, (line, _b) in enumerate(ulines):
            schema.check_unit_line(line, self.units)
            if line["unit_index"] != i:
                raise RecordStop("units.jsonl is not the run order's prefix")
            if line["records"] != by_unit.get(line["unit_id"], []):
                raise RecordStop(f"{line['unit_id']}: the close line's records are not the unit's records on disk")
            if [loaded.hashes[rid] for rid in line["records"]] != line["record_sha256"]:
                raise RecordStop(f"{line['unit_id']}: a record's line is not the close line's")
            loaded.closed_units.append(line["unit_id"])
        prev = 0
        for i, (line, _b) in enumerate(ilines):
            schema.check_invocation_line(line, i, self.identity["stage"])
            if i == 0 and line["first_launch_index"] != 0:
                raise RecordStop("invocations.jsonl: the first invocation's first launch index is not 0")
            if line["first_launch_index"] < prev:
                raise RecordStop("invocations.jsonl: a first launch index before its predecessor's")
            if line["first_launch_index"] > len(allrecs):
                raise RecordStop("invocations.jsonl: a first launch index past the records on disk")
            prev = line["first_launch_index"]
        if allrecs and not ilines:
            raise RecordStop("records on disk with no invocation line")
        loaded.invocations = [line for line, _b in ilines]
        for p, keep in torn:                                   # every check holds: only now is anything moved
            if not repair:
                raise RecordStop(f"{p.name}: a torn tail; replay with repair to set it aside")
            data = p.read_bytes()
            with open(p.with_name(p.name + ".abandoned"), "ab") as f:
                f.write(data[keep:])
                f.flush()
                os.fsync(f.fileno())
            with open(p, "r+b") as f:
                f.truncate(keep)
                f.flush()
                os.fsync(f.fileno())
            loaded.set_aside.append([p.name, len(data) - keep])
        loaded.records = allrecs
        return loaded
