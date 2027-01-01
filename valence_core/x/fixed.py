"""PROPOSAL-x v0.2 §3 -- s's reads through x's path: the model-free half of the regression, and the fixed reads.

THE MODEL-FREE REGRESSION: x's composer, given s's plans, s's rendering and the picks of s's records, gives the
``ids_sha`` of s's 2,880 reads of C and Cs; and C's picks with every line taken out give Cs's own ids exactly where Cs
made the same picks.

THE FIXED READS, which every new start of the box makes before the campaign's launch:
  * 288 reads: the sixteen sampled sessions of s's C and of its Cs, nine reads each with the fresh pair; each must
    give s's own numbers, the cached read's ten fields and the re-computation's;
  * 256 branch reads: at each operant read of those sixteen sessions of C, C's picks with every line in its zero form,
    and with none. A branch read that repeats a read of s's record (C's own before a line, Cs's where Cs made the same
    picks) must give its ten fields; the others are new numbers on s's sessions.
Every read is composed from s's picks of record, not from the picks just read, so a read that differs cannot move the
ids of the next. Every read is made, also after one that differs. ``expected`` is the canonical text of the reads that
have a record of s's to match, in the order they are made; its sha256 is the digest that the lock names and that a new
start must give again (ledger (101)). A start that differs in one read does not launch.

The new numbers are blind until x's VERDICTS: the tool writes them to a file and prints two counts, compared and
differing, and nothing more (the seat's reading (d)).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Callable, Mapping, Sequence

from ..s import plans as s_plans
from ..s import render as s_render
from ..s import schema as ssch
from . import reader, render, schema
from .session import Segments, of_s, read_ids_of, with_lines

#: s's rendering of record, and its campaign's two record files that these reads come from (LOCK-s v1.1; 36dc629).
S_IDS_MANIFEST_SHA256 = "6f4f4d8b44cd0bd5a92d1c2f8148a0870e797a0944c6231ef21e88313937fb26"
S_RECORDS_SHA256 = {"C": "c909765a9f3255fc23db7e6a3ec9ec8d78ffcd1fec762ba3a819b03b63c86f97",
                    "Cs": "28ff8205128ccec1fd52bb861df3bad3fe290c59dec06e292bcd1c8aeb6d3d02"}
#: The digest of the lines that s's record gives for the reads that have one (``expected``, ``digest``), their count
#: and the count of the new reads: the lock names it, and a new start must give it again (ledger (101)).
EXPECTED_DIGEST = "c510a6ae466ac5f306112d0c591937eda8ece1a36fa722e74a066e58138d38b2"
N_COMPARED, N_NEW = 415, 129
S_LINE_OF = {"C": "C1", "Cs": None}                 # s's arm in x's line forms
FIXED_BRANCHES = ("C.zero", "C.none")
BRANCH_LINE = {"C.zero": "C0", "C.none": None}
FRESH_KEYS = ("finite",) + schema.FIDELITY_FRESH + schema.FIDELITY_DIFF
N_S_SESSIONS = ssch.N_MAIN
RECORD_KEYS = ("read_id", "session", "read_index", "ids_sha", "itinerary", "S", "U", "fidelity") + schema.EQUAL_FIELDS


class FixedStop(SystemExit):
    """s's files are not those of record, or the composer does not give s's ids: a STOP before any read."""


def s_records(paths: Mapping[str, str | Path], *, sha256s: Mapping[str, str] = S_RECORDS_SHA256) -> dict:
    """{(arm, session, read_index): record} of s's C and Cs, each file at its sha256, 1,440 reads each."""
    out = {}
    for arm in ("C", "Cs"):
        b = Path(paths[arm]).read_bytes()
        if hashlib.sha256(b).hexdigest() != sha256s[arm]:
            raise FixedStop(f"s's {arm} records are not those of record")
        for line in b.decode("utf-8").splitlines():
            r = json.loads(line)
            if r["arm"] != arm or r["direction_id"] != "none" or r["plan_set"] != "main" or r["kind"] != "single":
                raise FixedStop(f"{r['read_id']} is not a read of {arm}")
            out[(arm, int(r["session"]), int(r["read_index"]))] = {k: r[k] for k in RECORD_KEYS}
    want = {(a, s, ri) for a in ("C", "Cs") for s in range(N_S_SESSIONS) for ri in schema.ARM_READS}
    if set(out) != want:
        raise FixedStop("s's C and Cs are not 160 sessions of nine reads each")
    return out


def s_inputs() -> tuple[dict, Segments]:
    """s's main plans by session, and s's rendering with x's line forms (every shared segment asserted the same)."""
    root = render.DATA.parent / "s"
    plans = s_plans.load(root / "pool")
    seg = of_s(s_render.load(root / "ids", manifest_sha256=S_IDS_MANIFEST_SHA256))
    return {s: plans[("main", s)] for s in range(N_S_SESSIONS)}, with_lines(seg, render.load())


def picks_before(rec: Mapping, arm: str, session: int, read_index: int) -> list[str]:
    return [rec[(arm, session, j)]["pick"] for j in range(1, read_index)]


def regression(rec: Mapping, plans: Mapping, seg: Segments) -> dict:
    """The model-free regression's counts: the reads whose ids x's composer gives, by arm; C's no-line branch against
    Cs's own ids, at the operant reads where the two arms' earlier picks are the same and where they are not. A read
    that differs is named."""
    out = {"reads": {}, "differ": [], "no_line_branch": {"same_picks": 0, "same_picks_same_ids": 0, "other_picks": 0,
                                                         "other_picks_same_ids": 0},
           "sessions": N_S_SESSIONS}
    for (arm, s, ri), r in sorted(rec.items()):
        ids = read_ids_of(plans[s], S_LINE_OF[arm], seg, picks_before(rec, arm, s, ri))
        out["reads"][arm] = out["reads"].get(arm, 0) + 1
        if schema.ids_sha(ids) != r["ids_sha"]:
            out["differ"].append(r["read_id"])
        if arm == "C" and ri in schema.BRANCH_READS:
            mine, other = picks_before(rec, "C", s, ri), picks_before(rec, "Cs", s, ri)
            k = "same_picks" if mine == other else "other_picks"
            bare = schema.ids_sha(read_ids_of(plans[s], None, seg, mine))
            out["no_line_branch"][k] += 1
            out["no_line_branch"][k + "_same_ids"] += bare == rec[("Cs", s, ri)]["ids_sha"]
    return out


def sampled_sessions() -> list[int]:
    """s's sixteen sampled main sessions, in ascending order (the campaign's launch order)."""
    return sorted(s_plans.fid_sample()["main"])


def plan_reads(rec: Mapping, plans: Mapping, seg: Segments, sessions: Sequence[int] | None = None) -> list[dict]:
    """Every fixed read, composed: C's sessions, Cs's, then C's zero branch and its no-line branch, each by session
    and read. ``of`` is the read of s's record it must match, or None for a new one."""
    ss = list(sampled_sessions() if sessions is None else sessions)
    by_ids: dict = {}
    for (arm, s, ri), r in sorted(rec.items()):
        by_ids.setdefault((s, ri, r["ids_sha"]), []).append((arm, s, ri))
    out = []

    def add(name: str, arm: str, line: str | None, s: int, ri: int) -> None:
        plan = plans[s]
        ids = read_ids_of(plan, line, seg, picks_before(rec, arm, s, ri))
        sha = schema.ids_sha(ids)
        same = by_ids.get((s, ri, sha), [])
        of = (arm, s, ri) if name in S_LINE_OF else (same[0] if same else None)
        if name in S_LINE_OF and (arm, s, ri) not in same:
            raise FixedStop(f"{name} session {s} read {ri}: x's composer does not give s's ids")
        out.append({"read": f"{name}|{s}|{ri}", "ids": ids, "ids_sha": sha, "S": plan["S"], "U": plan["U"],
                    "first_is_S": plan["present"][0] == plan["S"], "fresh": name in S_LINE_OF, "of": of})

    for arm in ("C", "Cs"):
        for s in ss:
            for ri in schema.ARM_READS:
                add(arm, arm, S_LINE_OF[arm], s, ri)
    for br in FIXED_BRANCHES:
        for s in ss:
            for ri in schema.BRANCH_READS:
                add(br, "C", BRANCH_LINE[br], s, ri)
    return out


def row(read: Mapping, num: Mapping) -> str:
    """One read's canonical line: its name, its ids, the ten fields and, on a re-computed read, the fresh pair's."""
    fid = num["fidelity"]
    return json.dumps({"read": read["read"], "ids_sha": read["ids_sha"],
                       "numbers": {k: num[k] for k in schema.EQUAL_FIELDS},
                       "fresh": None if not read["fresh"] else {k: fid[k] for k in FRESH_KEYS}},
                      sort_keys=True, separators=(",", ":"), allow_nan=False)


def expected(reads: Sequence[Mapping], rec: Mapping) -> list[str | None]:
    """Each read's line as s's record has it, None for a read with no record of s's. Where C and Cs both hold the ids
    their ten fields are the same (asserted): s's own equality."""
    out = []
    for r in reads:
        if r["of"] is None:
            out.append(None)
            continue
        src = rec[r["of"]]
        arm, s, ri = r["of"]
        other = rec[("Cs" if arm == "C" else "C", s, ri)]
        if other["ids_sha"] == src["ids_sha"] and schema.equal_value(other) != schema.equal_value(src):
            raise FixedStop(f"{r['read']}: s's own two reads on its ids differ")
        out.append(row(r, src))
    return out


def inputs_of_record(s_paths: Mapping[str, str | Path]) -> tuple[list[dict], list[str | None], Segments]:
    """The fixed reads composed from s's records of record, each read's line as s's record has it, and the segments;
    the counts and the digest held to the pins."""
    rec = s_records(s_paths)
    plans, seg = s_inputs()
    reads = plan_reads(rec, plans, seg)
    want = expected(reads, rec)
    n = sum(w is not None for w in want)
    if (n, len(want) - n, digest(want)) != (N_COMPARED, N_NEW, EXPECTED_DIGEST):
        raise FixedStop("the lines that s's record gives are not at the digest of record")
    return reads, want, seg


def digest(lines: Sequence[str | None]) -> str:
    """The sha256 of the lines that have a record of s's, each ended by a newline, in order."""
    return hashlib.sha256("".join(x + "\n" for x in lines if x is not None).encode("utf-8")).hexdigest()


def run(backend, seg: Segments, reads: Sequence[Mapping], want: Sequence[str | None], *,
        clock: Callable[[], float] | None = None) -> dict:
    """Every fixed read made through the reader, in order: the count compared and the count differing, the digest of
    the lines obtained on the reads compared, every line obtained (``lines``: blind), and the summed milliseconds."""
    lines, differ, ms = [], [], 0
    for r, w in zip(reads, want, strict=True):
        ls, lu = seg.label[r["S"]], seg.label[r["U"]]
        num = reader.read(backend, r["ids"], ls, lu, r["first_is_S"],
                          fresh_reason=schema.FIDELITY_REASON if r["fresh"] else None,
                          bound=schema.FIDELITY_RULE["identity_bound"], clock=clock)
        ms += num["duration_ms"]
        lines.append(row(r, {**num, "label_ids_S": list(ls), "label_ids_U": list(lu)}))
        if w is not None and lines[-1] != w:
            differ.append(r["read"])
    got = [x if w is not None else None for x, w in zip(lines, want, strict=True)]
    return {"compared": sum(w is not None for w in want), "differing": len(differ), "digest": digest(got),
            "expected_digest": digest(want), "differ": differ, "lines": lines, "duration_ms": ms}
