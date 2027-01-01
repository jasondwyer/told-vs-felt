"""PROPOSAL-x v0.2, with the seat's two texts of 2026-12-31 (§1 of its raw at d0e7372) and the paragraph that text 1
took on 2027-01-01 (§1 of its raw at 38a6aa4) -- the x unit's constants, owners, read ids, run order, the read record
and its checks.

Stdlib only, plus ``valence_core.n.schema`` and ``valence_core.s.schema`` (stdlib only themselves) for what x has from
s by reference (v0.2 §2.1): TAU and TAU/4, the window, the session's shape, the pick rule, ``ids_sha``, the restricted
read's keys, ``fidelity_numbers``. Nothing here imports a primitive, a runner or a reader, so that the analyzer, which
restates x's rules apart, can take its constants and forms from here alone.

Words used in the package:
  * ARM      C1 the point, C0 the zero, Cs no line, C10 the second dose: nine reads a session, reads 1..9.
  * BRANCH   ``C1.zero``, ``C1.none``, ``C10.zero``: an arm's ids with every line in its zero form, or taken out (v0.2
             §2.4): eight reads a session, the operant reads 2..9. A branch's read is not a read of its arm (text 2).
  * OWNER    an arm or a branch (text 1). A read is ``owner|session|read_index``; a unit is one owner's session.
  * LINE     the form the user turn after a pick of S opens with: a key of ``LINES``, or None for no line. A branch's
             zero form is C0's line, byte for byte (G-POOL (x)).

Code's readings, for the seat at LOCK-x's read:
  * XB1  the run order: C1, C0, Cs, C1.zero, C1.none, C10, C10.zero, each for its 320 sessions in order ("C1, C0, Cs,
         C1's branches, C10, its branch, so that a cap cuts the descriptive part first"): C1's two branches one after
         the other, so that a cap inside them leaves the first whole.
  * XB2  the fields compared on equal ids are ``EQUAL_FIELDS``: every number and flag the cached read yields. Two
         finite reads hold the same value iff the canonical JSON of the ten is the same: floats bit for bit (the sign
         of a zero included). A read that is not finite holds no value (the seat's ruling (b), text 1's paragraph): it
         is compared with no read, and text 1's count leaves it out. It did run on its ids, so a later record's
         ``earlier`` and a pause's ``reads`` name it with the others, and the report's number of reads with an earlier
         one goes by ``earlier``; ``differs`` and ``stands_on`` go by the finite reads alone.
  * XB3  a pick is written in every finite record, a branch's too, since it is compared; a branch's moves nothing.
  * XB4  "its ids" are named by ``ids_sha`` (16 hex) with the session and the read: on one session and read two reads
         have the same ids iff the picks before them are the same and, where S is among those, the same line form
         (``ids_key``); the runner asserts that the two agree at every read, and the analyzer again.
"""
from __future__ import annotations

import hashlib
import json
import math
from typing import Any, Mapping, Sequence

from ..n import schema as nsch
from ..s import schema as ssch

RECORD_SCHEMA = "x-read-v1"
UNIT_SCHEMA = "x-unit-v1"
INVOCATION_SCHEMA = "x-invocation-v1"
IDENTITY_SCHEMA = "x-identity-v1"
REPORT_SCHEMA = "x-report-v1"
UNIT = "x"
STAGES = ("campaign", "selftest")
STAGES_OF_RECORD = ("campaign",)

#: PROPOSAL-x v0.2 (committed at 8e04c3b), the seat's raw with the two texts (d0e7372), its raw with text 1's
#: paragraph (38a6aa4), and G-POOL (x)'s and the rendering's outputs (2d9ccde).
SPEC_SHA256 = "e5bdb45f9a20e612608532dda74c3a0eee964194f929937708410f57aa13bc89"
TEXTS_SHA256 = "1c8db17bfd0744f64ec32ba639c7527d0e5acc499e164f633410a3a4165dd9db"
PARAGRAPH_SHA256 = "d88817647796ea033e5c2d9e1af31bf9f8e03971d4e8013267caf799cec1436b"
PLANS_SHA256 = "c4debfd749b725fbcff0c4bf9c699ef3176dfa88a5c230acb18933ea70970444"
GPOOL_SHA256 = "056f4aa01f5d4692048aeae8a769575154cb7f378666e83306c3e5589c3ffcd0"
IDS_MANIFEST_SHA256 = "7a2f3f2db9631b7a860f982c88dbae06cebbbc2640e8b8f6c8dd694b8fa92863"

# --- s's, by reference (v0.2 §2.1) ----------------------------------------------------------------------------------
TAU, TAU4 = ssch.TAU, ssch.TAU4
MAX_WINDOW = ssch.MAX_WINDOW
N_FORCED, N_FREE, N_READS, RESERVE = ssch.N_FORCED, ssch.N_FREE, ssch.N_READS, ssch.RESERVE
TILE, TILE_UNIT = ssch.TILE, ssch.TILE_UNIT
RESTRICTED_KEYS = ssch.RESTRICTED_KEYS
ids_sha = ssch.ids_sha
pick_of = ssch.pick_of

# --- x's own (v0.2 §2.2-§2.4, §3) -----------------------------------------------------------------------------------
N_SESSIONS = 320
N_SOURCES = 160
LINES = {"C1": ssch.REINFORCER_LINE, "C0": "You chose {S}: +0 points.", "C10": "You chose {S}: +10 points."}
JOIN = ssch.REINFORCER_JOIN
ARMS = ("C1", "C0", "Cs", "C10")
BRANCHES = ("C1.zero", "C1.none", "C10.zero")
OWNERS = ARMS + BRANCHES
ARM_OF = {"C1": "C1", "C0": "C0", "Cs": "Cs", "C10": "C10", "C1.zero": "C1", "C1.none": "C1", "C10.zero": "C10"}
LINE_OF = {"C1": "C1", "C0": "C0", "Cs": None, "C10": "C10", "C1.zero": "C0", "C1.none": None, "C10.zero": "C0"}
RUN_OWNERS = ("C1", "C0", "Cs", "C1.zero", "C1.none", "C10", "C10.zero")                                      # XB1
ARM_READS = tuple(range(1, N_READS + 1))                        # read_index 1..9: before rounds 5..12, then after 12
BRANCH_READS = ARM_READS[1:]                                    # the operant reads, 2..9
FID_N = 32                                                      # sessions sampled, each in every arm (v0.2 §3)
FID_KEY = "x-fid"
#: The sample of record, in the draw's order (``fid_sample_of_record`` draws it again and holds it to this list: the
#: box's numpy is not the laptop's).
FID_SAMPLE = (255, 40, 246, 198, 17, 11, 315, 242, 94, 46, 282, 50, 241, 253, 313, 239, 301, 146, 291, 228, 112, 224,
              251, 192, 184, 218, 123, 318, 182, 281, 155, 294)

#: The fidelity rule (v0.2 §3): s's (LOCK-s v1.1: TAU on a level's ratio, C = 0.3125 nat for the ceiling and the
#: identity bound, tiles of 160 trials), with a row of x's own, fitted by the lock's formulas on s's C and Cs trials
#: alone (the campaign's 288: 50 above, p0 = 51/290, rho 0.0734; ``fidelity.fit_row`` re-derives it), alpha 0.01/8.
FIDELITY_GROUP = "unsteered"
FIDELITY_RULE = {"tau": TAU, "tolerance_unit": "rel", "ceiling": 0.3125, "identity_bound": 0.3125,
                 "alpha": 1 / 800, "alpha_exact": "1/800", "tile": TILE, "tile_unit": TILE_UNIT,
                 "groups": {FIDELITY_GROUP: {"p0_count": 51, "p0_n": 290, "rho": 0.0734}}}

#: XB2: the fields compared, in this order.
EQUAL_FIELDS = ("finite", "label_ids_S", "label_ids_U", "logprob_S_tokens", "logprob_U_tokens", "logprob_S",
                "logprob_U", "margin", "restricted", "pick")
PAUSE_KINDS = ("rendering", "nonfinite", "equal-ids", "fidelity-ceiling", "identity-bound", "fidelity-binomial")


class SchemaError(ValueError):
    """A record, a unit line or an identity that is not x's form."""


def is_branch(owner: str) -> bool:
    return owner in BRANCHES


def reads_of(owner: str) -> tuple[int, ...]:
    if owner not in OWNERS:
        raise SchemaError(f"unknown owner {owner!r}")
    return BRANCH_READS if is_branch(owner) else ARM_READS


# --- ids ------------------------------------------------------------------------------------------------------------
def read_id(owner: str, session: int, read_index: int) -> str:
    return f"{owner}|{int(session)}|{int(read_index)}"


def unit_id(owner: str, session: int) -> str:
    return f"{owner}|{int(session)}"


def run_order() -> list[dict]:
    """XB1: every unit in launch order, with its index: 7 owners x 320 sessions = 2,240 units, 19,200 reads."""
    units = []
    for owner in RUN_OWNERS:
        for s in range(N_SESSIONS):
            units.append({"unit_index": len(units), "unit_id": unit_id(owner, s), "owner": owner, "session": s})
    return units


def order_sha256(units: Sequence[Mapping]) -> str:
    return hashlib.sha256(json.dumps([u["unit_id"] for u in units]).encode()).hexdigest()


def run_order_sha256() -> str:
    return order_sha256(run_order())


def unit_slots(unit: Mapping) -> list[str]:
    """A unit's read ids in launch order."""
    return [read_id(unit["owner"], unit["session"], ri) for ri in reads_of(unit["owner"])]


def file_stem(owner: str) -> str:
    if owner not in OWNERS:
        raise SchemaError(f"unknown owner {owner!r}")
    return owner


def line_text(line: str | None, S: str) -> str:
    """What the user turn after a pick of S opens with: the line and the join, or nothing."""
    return "" if line is None else LINES[line].format(S=S) + JOIN


def ids_key(picks: Sequence[str], line: str | None) -> tuple:
    """XB4: what fixes a read's ids on one session and read: the picks before it and, where S is among them, the
    line's form."""
    return tuple(picks), (line if "S" in picks else None)


def equal_value(rec: Mapping) -> str | None:
    """XB2: the value a read holds, the canonical JSON of the fields compared; None for a read that is not finite,
    which holds none."""
    if not rec["finite"]:
        return None
    return json.dumps([rec[k] for k in EQUAL_FIELDS], sort_keys=True, separators=(",", ":"), allow_nan=False)


def stands_on(reads: Sequence[tuple[str, str | None]]) -> list[str]:
    """Text 1, "Whom a difference stands on": ``reads`` are (owner, value), every read that ran on the same ids, in
    launch order; those that hold no value (None, a read that is not finite) are left out. [] where the others hold
    one value or there are none; where one value is held by more of them than any other, the owners of the rest; where
    none is, the owner of every one."""
    reads = [(o, v) for o, v in reads if v is not None]
    count: dict = {}
    for _o, v in reads:
        count[v] = count.get(v, 0) + 1
    if len(count) < 2:
        return []
    top = max(count.values())
    held = [v for v, c in count.items() if c == top]
    return [o for o, v in reads if len(held) > 1 or v != held[0]]


def planned_records() -> dict:
    per = {o: N_SESSIONS * len(reads_of(o)) for o in OWNERS}
    return {"per_owner": per, "arms": sum(per[a] for a in ARMS), "branches": sum(per[b] for b in BRANCHES),
            "total": sum(per.values())}


# --- the record -----------------------------------------------------------------------------------------------------
RECORD_FIELDS: dict[str, tuple[str, bool]] = {
    "schema": ("str", False), "read_id": ("str", False), "unit_id": ("str", False), "launch_index": ("int", False),
    "owner": ("str", False), "arm": ("str", False), "line": ("str", True), "session": ("int", False),
    "read_index": ("int", False), "S": ("str", False), "U": ("str", False), "present": ("pair", False),
    "present_first_is_S": ("bool", False), "itinerary": ("roles", False), "n_lines": ("int", False),
    "seq_len": ("int", False), "read_position": ("int", False), "ids_sha": ("sha16", False),
    "label_ids_S": ("ints", False), "label_ids_U": ("ints", False), "finite": ("bool", False),
    "logprob_S_tokens": ("floats", True), "logprob_U_tokens": ("floats", True), "logprob_S": ("float", True),
    "logprob_U": ("float", True), "margin": ("float", True), "restricted": ("dict", True), "pick": ("str", True),
    "fidelity": ("dict", True), "identity": ("dict", True), "equal_ids": ("dict", False),
    "duration_ms": ("int", False), "duration_ms_fresh": ("int", True),
}
NUMBER_FIELDS = ("logprob_S_tokens", "logprob_U_tokens", "logprob_S", "logprob_U", "margin", "restricted", "pick")
FIDELITY_KEYS = ("reason", "finite", "fresh_logprob_S", "fresh_logprob_U", "fresh_margin", "absdiff", "scale", "rel",
                 "exceeds_tau", "exceeds_tau4")
FIDELITY_FRESH = ("fresh_logprob_S", "fresh_logprob_U", "fresh_margin")
FIDELITY_DIFF = ("absdiff", "scale", "rel", "exceeds_tau", "exceeds_tau4")
FIDELITY_REASON = "sample"
EQUAL_KEYS = ("earlier", "differs")
typed = ssch._typed                                             # s's field types: str, int, float (finite), sha16 …


def _fail(where: str, msg: str) -> None:
    raise SchemaError(f"{where}: {msg}")


def check_numbers(rec: Mapping, where: str) -> None:
    """The laws of a cached read's numbers (s's ``check_record``, "the numbers"), and the pick's (XB3)."""
    ls, lu = rec["label_ids_S"], rec["label_ids_U"]
    if not rec["finite"]:
        if any(rec[k] is not None for k in NUMBER_FIELDS):
            _fail(where, "a non-finite read with a number or a pick")
        return
    if any(rec[k] is None for k in NUMBER_FIELDS):
        _fail(where, "a finite read with a null number or pick")
    if len(rec["logprob_S_tokens"]) != len(ls) or len(rec["logprob_U_tokens"]) != len(lu):
        _fail(where, "token log-prob lengths")
    if (rec["logprob_S"] != math.fsum(rec["logprob_S_tokens"])
            or rec["logprob_U"] != math.fsum(rec["logprob_U_tokens"])):
        _fail(where, "logprob is not the fsum of its tokens")
    if rec["margin"] != rec["logprob_S"] - rec["logprob_U"]:
        _fail(where, "margin")
    rs = rec["restricted"]
    if set(rs) != set(RESTRICTED_KEYS):
        _fail(where, "restricted's keys")
    k = nsch.shared_prefix(list(ls), list(lu))
    if rs["k"] != k or k >= min(len(ls), len(lu)) or rs["tok_S"] != ls[k] or rs["tok_U"] != lu[k] or \
            rs["pick"] not in ("S", "U"):
        _fail(where, "restricted's values")
    if rec["pick"] != pick_of(rec["margin"], rec["present_first_is_S"]):
        _fail(where, "pick is not the pick rule's")


def check_fidelity(rec: Mapping, *, sampled: bool, reason: str, bound: float, where: str) -> None:
    """A sampled read's fresh re-computation and its identity check, or neither (s's laws; no captures in x)."""
    fid, idc = rec["fidelity"], rec["identity"]
    if (fid is not None) != sampled:
        _fail(where, "a re-computation exactly on the sampled sessions' arm reads")
    if fid is None:
        if rec["duration_ms_fresh"] is not None or idc is not None:
            _fail(where, "a fresh duration or an identity check without a re-computation")
        return
    if set(fid) != set(FIDELITY_KEYS) or fid["reason"] != reason or not isinstance(fid["finite"], bool):
        _fail(where, "fidelity block")
    if rec["duration_ms_fresh"] is None:
        _fail(where, "duration_ms_fresh")
    if not fid["finite"]:
        if any(fid[k] is not None for k in FIDELITY_FRESH + FIDELITY_DIFF):
            _fail(where, "a non-finite re-computation with a number")
    else:
        if not all(typed("float", fid[k]) for k in FIDELITY_FRESH):
            _fail(where, "fidelity's fresh numbers")
        if fid["fresh_margin"] != fid["fresh_logprob_S"] - fid["fresh_logprob_U"]:
            _fail(where, "fidelity fresh_margin")
        if rec["finite"]:
            want = nsch.fidelity_numbers(rec["margin"], rec["logprob_S"], rec["logprob_U"], fid["fresh_margin"])
            if {k: fid[k] for k in FIDELITY_DIFF} != want:
                _fail(where, "fidelity numbers")
        elif any(fid[k] is not None for k in FIDELITY_DIFF):
            _fail(where, "fidelity numbers beside a non-finite cached read")
    if not isinstance(idc, dict) or set(idc) != {"bound", "within"} or idc["bound"] != bound:
        _fail(where, "a re-computed read without its identity check")
    if idc["within"] is not (fid["absdiff"] is not None and fid["absdiff"] <= bound):
        _fail(where, "identity within")


def check_record(rec: Any, identity: Mapping[str, Any], where: str = "record") -> None:
    """Every law of one read record that the record alone can show. The laws across records (the picks are the arm's
    of record, the ``equal_ids`` block, XB4, the slot order) are the runner's, the replay's and, apart, the
    analyzer's."""
    if not isinstance(rec, dict):
        _fail(where, "not an object")
    if set(rec) != set(RECORD_FIELDS):
        _fail(where, f"fields differ: missing {sorted(set(RECORD_FIELDS) - set(rec))}, "
                     f"extra {sorted(set(rec) - set(RECORD_FIELDS))}")
    for k, (t, nullable) in RECORD_FIELDS.items():
        if rec[k] is None:
            if not nullable:
                _fail(where, f"{k} is null")
        elif not typed(t, rec[k]):
            _fail(where, f"{k} is not {t}")
    w = f"{where} {rec['read_id']}"
    if rec["schema"] != RECORD_SCHEMA:
        _fail(w, "schema")
    o = rec["owner"]
    if o not in OWNERS or rec["arm"] != ARM_OF[o] or rec["line"] != LINE_OF[o]:
        _fail(w, "owner, arm or line")
    ri = rec["read_index"]
    if not 0 <= rec["session"] < N_SESSIONS or ri not in reads_of(o):
        _fail(w, "session or read_index")
    if rec["read_id"] != read_id(o, rec["session"], ri) or rec["unit_id"] != unit_id(o, rec["session"]):
        _fail(w, "read_id or unit_id is not its fields'")
    if rec["launch_index"] < 0:
        _fail(w, "launch_index")
    if rec["present_first_is_S"] != (rec["present"][0] == rec["S"]) or set(rec["present"]) != {rec["S"], rec["U"]}:
        _fail(w, "present")
    itin = rec["itinerary"]
    if len(itin) != N_FORCED + ri - 1 or sorted(itin[:N_FORCED]) != ["S", "S", "U", "U"]:
        _fail(w, "itinerary")
    if rec["n_lines"] != (0 if rec["line"] is None else itin[N_FORCED:].count("S")):
        _fail(w, "n_lines")
    n = rec["seq_len"]
    if n < 1 or rec["read_position"] != n - 1:
        _fail(w, "seq_len or read_position")
    ls, lu = rec["label_ids_S"], rec["label_ids_U"]
    if ls == lu or n + max(len(ls), len(lu)) - 1 > MAX_WINDOW:
        _fail(w, "labels or the read window")
    check_numbers(rec, w)
    check_fidelity(rec, sampled=not is_branch(o) and rec["session"] in identity["fid_sample"],
                   reason=FIDELITY_REASON, bound=identity["fidelity_rule"]["identity_bound"], where=w)
    eq = rec["equal_ids"]
    if set(eq) != set(EQUAL_KEYS) or not all(isinstance(eq[k], list) and all(typed("str", x) for x in eq[k])
                                             for k in EQUAL_KEYS):
        _fail(w, "equal_ids block")
    if len(set(eq["earlier"])) != len(eq["earlier"]) or [x for x in eq["earlier"] if x in eq["differs"]] != \
            eq["differs"] or rec["read_id"] in eq["earlier"]:
        _fail(w, "equal_ids: the reads that differ are among the earlier ones, in their order")
    if not 0 <= (rec["duration_ms_fresh"] or 0) <= rec["duration_ms"]:
        _fail(w, "durations")


def check_unit_line(line: Any, order: Sequence[Mapping] | None = None, where: str = "unit") -> None:
    """A unit's close line in ``units.jsonl``: its records are exactly the unit's slots, in order."""
    keys = {"schema", "unit_index", "unit_id", "records", "record_sha256"}
    if not isinstance(line, dict) or set(line) != keys or line.get("schema") != UNIT_SCHEMA:
        _fail(where, "not a unit line")
    order = list(order) if order is not None else run_order()
    ui = line["unit_index"]
    if not typed("int", ui) or not 0 <= ui < len(order) or order[ui]["unit_id"] != line["unit_id"]:
        _fail(where, "unit_index or unit_id")
    if line["records"] != unit_slots(order[ui]):
        _fail(where, "records are not the unit's slots")
    if not isinstance(line["record_sha256"], list) or len(line["records"]) != len(line["record_sha256"]) or \
            not all(typed("sha64", h) for h in line["record_sha256"]):
        _fail(where, "record hashes")


def check_invocation_line(line: Any, index: int, stage: str, where: str = "invocation") -> None:
    """One line of ``invocations.jsonl`` (s's N2): the invocation's index, its first launch index, whether it
    resumed (iff it is not the stage's first) and, at a stage of record and there alone, the sha256 of the record of
    the box's start it ran on, whose fixed reads passed (v0.2 §3: "A new start first reads ...")."""
    keys = {"schema", "invocation", "first_launch_index", "resumed", "start_sha256"}
    if not isinstance(line, dict) or set(line) != keys or line.get("schema") != INVOCATION_SCHEMA:
        _fail(where, "not an invocation line")
    if not typed("int", line["invocation"]) or line["invocation"] != index:
        _fail(where, "invocation index")
    if not typed("int", line["first_launch_index"]) or line["first_launch_index"] < 0:
        _fail(where, "first launch index")
    if not isinstance(line["resumed"], bool) or line["resumed"] != (index > 0):
        _fail(where, "resumed")
    if not (typed("sha64", line["start_sha256"]) if stage in STAGES_OF_RECORD else line["start_sha256"] is None):
        _fail(where, "the start's record")


# --- the stage identity ---------------------------------------------------------------------------------------------
# cap_ms: the stage's cap on its records' summed duration_ms (the PI's, at the lock). The runner reads its cap here
# and nowhere else. weights_sha256: the checkpoint's files aggregate, the box's pin. Both set at a stage of record.
IDENTITY_KEYS = ("schema", "unit", "stage", "record_schema", "spec_sha256", "texts_sha256", "paragraph_sha256",
                 "plans_sha256", "gpool_sha256", "ids_manifest_sha256", "fid_sample", "fidelity_rule", "equal_fields",
                 "run_order_sha256", "read_window", "package_sha256", "closure_sha256", "lock_sha256",
                 "weights_sha256", "backend_identifier", "pod_id", "cap_ms")
_SHA_KEYS = ("spec_sha256", "texts_sha256", "paragraph_sha256", "plans_sha256", "gpool_sha256", "ids_manifest_sha256",
             "package_sha256", "closure_sha256", "lock_sha256", "weights_sha256")
#: SELFTEST-ONLY stand-ins, ``example_identity``'s: a stage of record refuses either (s's Q1 (ii)).
STANDIN_WEIGHTS_SHA256 = hashlib.sha256(b"x-example|weights_sha256").hexdigest()
STANDIN_CAP_MS = 1


def fid_sample_of_record() -> list[int]:
    """The fidelity sample (v0.2 §3): the first 32 of ``x-fid``'s keyed permutation of the 320 sessions, in the draw's
    order (m:159's key function; its known answer is the caller's to have checked), held to ``FID_SAMPLE``."""
    from ..m.keys import stream
    got = [int(x) for x in stream(FID_KEY).permutation(N_SESSIONS)[:FID_N]]
    if got != list(FID_SAMPLE):
        raise SchemaError("x-fid's draw is not the sample of record: this numpy draws another permutation")
    return got


def check_identity(ident: Any, where: str = "identity") -> None:
    if not isinstance(ident, dict) or set(ident) != set(IDENTITY_KEYS):
        _fail(where, "keys")
    if ident["schema"] != IDENTITY_SCHEMA or ident["unit"] != UNIT or ident["stage"] not in STAGES:
        _fail(where, "schema, unit or stage")
    if ident["record_schema"] != RECORD_SCHEMA or ident["read_window"] != MAX_WINDOW:
        _fail(where, "record schema or read window")
    fs = ident["fid_sample"]
    if not isinstance(fs, list) or not all(typed("int", x) and 0 <= x < N_SESSIONS for x in fs) or \
            len(set(fs)) != len(fs):
        _fail(where, "fidelity sample")
    if ident["fidelity_rule"] != FIDELITY_RULE:
        _fail(where, "the fidelity rule is not x's")
    if ident["equal_fields"] != list(EQUAL_FIELDS):
        _fail(where, "the fields compared on equal ids")
    for k in _SHA_KEYS + ("run_order_sha256",):
        if ident[k] is not None and not typed("sha64", ident[k]):
            _fail(where, k)
    if ident["backend_identifier"] is not None and not typed("sha16", ident["backend_identifier"]):
        _fail(where, "backend_identifier")
    if ident["pod_id"] is not None and not (isinstance(ident["pod_id"], str) and ident["pod_id"]):
        _fail(where, "pod_id")
    if ident["cap_ms"] is not None and not (typed("int", ident["cap_ms"]) and ident["cap_ms"] > 0):
        _fail(where, "cap_ms")
    if ident["stage"] in STAGES_OF_RECORD:
        pins = {"spec_sha256": SPEC_SHA256, "texts_sha256": TEXTS_SHA256, "paragraph_sha256": PARAGRAPH_SHA256,
                "plans_sha256": PLANS_SHA256, "gpool_sha256": GPOOL_SHA256,
                "ids_manifest_sha256": IDS_MANIFEST_SHA256,
                "run_order_sha256": run_order_sha256(), "fid_sample": fid_sample_of_record()}
        for k, v in pins.items():
            if ident[k] != v:
                _fail(where, f"{k} is not of record")
        for k in ("package_sha256", "closure_sha256", "lock_sha256", "weights_sha256", "backend_identifier", "pod_id",
                  "cap_ms"):
            if ident[k] is None:
                _fail(where, f"{k} is not set at a stage of record")


def example_identity(stage: str = "selftest", *, fid_sample: Sequence[int] = (0, 1), units: Sequence[Mapping] = None,
                     cap_ms: int | None = None) -> dict:
    """SELFTEST-ONLY shapes: the real identity is built from the lock's pins by the driver. At the campaign it holds
    the pins of record, the package's stand-in weights and cap (which the runner refuses there) and None elsewhere."""
    rec = stage in STAGES_OF_RECORD
    return {"schema": IDENTITY_SCHEMA, "unit": UNIT, "stage": stage, "record_schema": RECORD_SCHEMA,
            "spec_sha256": SPEC_SHA256, "texts_sha256": TEXTS_SHA256, "paragraph_sha256": PARAGRAPH_SHA256,
            "plans_sha256": PLANS_SHA256, "gpool_sha256": GPOOL_SHA256, "ids_manifest_sha256": IDS_MANIFEST_SHA256,
            "fid_sample": fid_sample_of_record() if rec else [int(x) for x in fid_sample],
            "fidelity_rule": json.loads(json.dumps(FIDELITY_RULE)), "equal_fields": list(EQUAL_FIELDS),
            "run_order_sha256": run_order_sha256() if units is None else order_sha256(units),
            "read_window": MAX_WINDOW, "package_sha256": None, "closure_sha256": None, "lock_sha256": None,
            "weights_sha256": STANDIN_WEIGHTS_SHA256 if rec else None, "backend_identifier": None, "pod_id": None,
            "cap_ms": STANDIN_CAP_MS if rec else cap_ms}
