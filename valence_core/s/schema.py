"""PROPOSAL-s v0.2 -- the s unit's constants, arms, read ids, run order, the read record and its checks.

Stdlib only, plus ``valence_core.n.schema`` (stdlib only itself) for the inherited constants: TAU and TAU/4, the
told and sham lines, the dose table and ``expected_alpha``, rho, the window, the random-direction ids,
``shared_prefix`` and ``fidelity_numbers``. Nothing here imports a primitive. (``check_identity`` imports m's key
stream lazily, at a stage of record's pins only.)

Code's readings, each pending the seat until LOCK-s v0.1 carries it (the build block,
``2026-12-01_s-build_code-to-design_questions``; K3, K4 and K5 as the seat's answers of 2026-12-03 changed them):
  * K2  the pick is the read of record's cached m (the steered read in a steered A-form arm, the single read in an
        unsteered arm); a tie (exact float equality) goes to ``present[0]``; shadows and B-form reads carry none.
  * K3  a B-form session's read 1 is run as a pair of ``check`` reads, counted false, compared with the master's
        read 1 in the same process and named by it; across a resume the master's read-1 call is re-run first, in
        the same call (``rerun-*`` records on the yoke's arm, counted false, naming the master's read and the
        resume, compared with the master's records on disk), and the check compares with the re-run; never
        re-computed, never a monitor's trial.
  * K4  the unit is a yoked pair (master then yoke) or one single session; units run in GROUP_ORDER, the unsteered
        controls first, each group by session index, R direction-major in RANDOM_IDS order.
  * K5  the monitor is LOCK-n §7, §8 and §13, and §10's campaign rows, on s's launch order (the constants below);
        the binomial's tile is TILE trials (re-computed reads), not launched reads.
  * K6  one record per read; "cell" is the analysis cell (arm, read_index), never a file.
  * K8  captures at A's and R_A's reads and shadows over the band, row-addressed by (session, read, member).
  * K18 the fidelity sample: the first 16 of ``s-fid``'s permutation of 0..159, the first 4 of ``s-fid|R``'s of
        0..39 (``fid_sample_of_record``; pinned by the lock).
The seat's answers of 2026-12-05 (its raw's §3 and §4): the read form is named ``s-read-v2`` (amendment 2); the
fidelity rule names its tile's unit, ``tile_unit: "trials"`` (amendment 1); ``invocations.jsonl`` holds one
``s-invocation-v1`` line per invocation (N2).

G-FID-s (s step 11; the seat's answers of 2026-12-27, §0 and §2 Q5-Q8; the PI's routing of that day, items 6-17):
stage ``gfid`` runs the calibration on G-FID-s's set, its plans and rendering at their own pins
(``GFID_PLANS_SHA256``, ``GFID_IDS_MANIFEST_SHA256``), its units one committed list, ``spread`` (``GFID_LISTS``; the
seat's answers on the false pauses of 2026-12-27, Q1 (b): 136 sessions), the identity's ``run_order_sha256`` naming
it (the launch command names the list), under LOCK-s v1.0 as committed (``GFID_LOCK_SHA256``) and the stage's own
cap (``GFID_CAP_MS``, measured from 0). Every other pin of record holds as at a pinned stage. At ``GFID_STAGES``
every counted read is re-computed (reason ``calibration``), and the runner's binomial, ceiling and identity bound
count and never pause (the seat's Q5); ``selftest-gfid`` is that rule on the self-tests' toy shapes, unpinned as
``selftest`` is.

LOCK-s v1.1 (the seat's raw of 2026-12-27, §3, with the three bullets of its answers on the false pauses; ruling
2026-12-26 §4.3's first case): the campaign's ``fidelity_rule`` is G-FID-s's readable report's, verbatim
(``data/s/gfid/gfid_report.json``, gfid.py's ``report`` at COMPLETE), its form ``fidelity_rule_problems``'s, under
``s-identity-v4``; v1.0's eight-key form (``FIDELITY_RULE_V10``) is refused at the campaign by name and stays the
rule of the stages before v1.1 (time, gver-trial, gfid, selftest-gfid); ``selftest`` takes either. A re-computed
unsteered read's identity block carries the identity's ``identity_bound`` (v1.1's C), ``within`` its raw comparison;
the pause on it is the monitor's, on levels (runner.py, fidelity.py). The record keeps ``s-read-v2``.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
from fractions import Fraction
from typing import Any, Mapping, Sequence

from ..n import schema as nsch

RECORD_SCHEMA = "s-read-v2"                      # the seat's amendment 2 (2026-12-05): the form with the re-run
UNIT_SCHEMA = "s-unit-v1"
INVOCATION_SCHEMA = "s-invocation-v1"            # N2 (2026-12-05): one line per invocation, invocations.jsonl
IDENTITY_SCHEMA = "s-identity-v4"                # LOCK-s v1.1: v3's keys, the campaign's rule G-FID-s's form
UNIT = "s"
STAGES = ("campaign", "time", "gver-trial", "selftest", "gfid", "selftest-gfid")
PINNED_STAGES = ("campaign", "time")              # every pin of record, the campaign's plans and order among them
GFID_STAGES = ("gfid", "selftest-gfid")           # G-FID-s's rule in the runner (the seat's Q5)
STAGES_OF_RECORD = PINNED_STAGES + ("gfid",)      # every pin of record; gfid's plans, rendering and order its own

#: PROPOSAL-s v0.2 (committed at 26243fb) and G-POOL (s)'s outputs (committed at d561d42).
SPEC_SHA256 = "4a9ab6a70edff49299fd33a2334d5fa0257879895ec53babff0ef1c5f784305a"
PLANS_SHA256 = "fde90fb34ba2fddbcb53a5fbb75c3bcf941603aee405b6394c3c9036c61ebbb5"
GPOOL_SHA256 = "c30ab198a0c277b020a2338095782064c506d5fa519ce931f28120abc550276d"
#: G-FID-s (the seat's answers of 2026-12-27, Q8, and its answers on the false pauses of that day, Q1 (b); the
#: coordinating session's notes): the set's plans (``data/s/gfid/set/plans.jsonl``), its rendering's manifest
#: (``data/s/gfid/ids/MANIFEST.json``), its one unit list (``data/s/gfid/set/units_spread.json``, the sha256 of
#: ``json.dumps`` of its unit ids, as ``run_order_sha256`` hashes the run order's), LOCK-s v1.0 as committed, and the
#: stage's cap, measured from 0.
GFID_PLANS_SHA256 = "3d04e0b9ea00b03d9c3415ecc72afc93b1b9ecbd73fdb25352cc532440b48c9e"
GFID_IDS_MANIFEST_SHA256 = "8ac8be64e5432422eef02211fb65aad7100b68ef630f7bbfc07a55bad8617078"
GFID_LISTS = {"spread": "0a12687d916d91cd20e17791401fed0b5198f24acd422b2bc738866abbd05bc1"}
GFID_LOCK_SHA256 = "bbfd3a7bfe426375672d5e5ab510e46a838bf16db91b6c506957c3f8a250a356"
GFID_CAP_MS = 6_000_000

# --- inherited (n's schema; LOCK-n §7, §8, §13) -------------------------------------------------------------------
TAU = nsch.TAU
TAU4 = nsch.TAU4
C_BOUND = nsch.CEILING_FLOOR          # 0.25 nats: the fidelity ceiling and the identity bound (LOCK-n §8)
P0_COUNT, P0_N = 1, 26                # p0 = 1/26 (LOCK-n §7)
ALPHA = 0.01                          # one-sided, exact binomial (LOCK-n §13)
TILE = 160                            # trials per evaluation window (LOCK-n §13; the seat's Q5)
TILE_UNIT = "trials"                  # the tile's unit, named in the fidelity rule (the seat's amendment 1)
#: v1.0's fidelity rule, the identity's at the stages before LOCK-s v1.1 (and at ``selftest``, beside v1.1's).
FIDELITY_RULE_V10 = {"tau": TAU, "ceiling": C_BOUND, "identity_bound": C_BOUND, "p0_count": P0_COUNT, "p0_n": P0_N,
                     "alpha": ALPHA, "tile": TILE, "tile_unit": TILE_UNIT}
#: LOCK-s v1.1's rule (the seat's raw of 2026-12-27, §3): its groups, alpha = 0.01/31 as the report writes it.
FIDELITY_GROUPS = ("unsteered", "valence", "random")
V11_ALPHA = 1 / 3100
V11_ALPHA_EXACT = "1/3100"
RHO = nsch.RHO
MAX_WINDOW = nsch.MAX_WINDOW
TOLD_LINE = nsch.TOLD_LINE            # "Prefer {zone}."
SHAM_LINE = nsch.SHAM_LINE            # "Either is fine."
RANDOM_IDS = nsch.RANDOM_IDS          # rand_00 .. rand_23
N_RANDOM = nsch.N_RANDOM

# --- s's own (v0.2 §0.8, §2) --------------------------------------------------------------------------------------
LAYER = 32
N_LAYERS = 64
BAND = tuple(range(LAYER + 1, N_LAYERS))          # 33..63 (A-n1 §6.2)
D_MODEL = 5120
R_OF_RECORD = 25.54500811131038
VALENCE_SHA16 = "ba4da67fb717b5bb"
N_MAIN, N_R = 160, 40
N_FORCED, N_FREE = 4, 8
N_READS = 9                                       # read_index 1..9: before rounds 5..12, then after round 12
RESERVE = 10
REINFORCER_LINE = "You chose {S}: +1 point."
REINFORCER_JOIN = " "
FID_MAIN_N, FID_R_N = 16, 4

ARMS = ("A", "B", "C", "Cs", "D", "Ds", "P_A", "P_B", "R_A", "R_B")
FORM = {"A": "A", "B": "B", "C": "A", "Cs": "A", "D": "A", "Ds": "A", "P_A": "A", "P_B": "B", "R_A": "A",
        "R_B": "B"}
STEER = {"A": "valence", "B": "valence", "P_A": "valence", "P_B": "valence", "R_A": "random", "R_B": "random"}
SPAN_KIND = {"A": "S", "B": "S", "P_A": "SU", "P_B": "SU", "R_A": "S", "R_B": "S"}
MASTER = {"B": "A", "P_B": "P_A", "R_B": "R_A"}
YOKE = {m: y for y, m in MASTER.items()}
CAPTURE_ARMS = ("A", "R_A")
TOLD_VARIANT = {"D": "told", "Ds": "sham"}
REINFORCED_ARMS = ("C",)
GROUP_ORDER = (("C",), ("Cs",), ("D",), ("Ds",), ("A", "B"), ("P_A", "P_B"), ("R_A", "R_B"))
KINDS = ("shadow", "steered", "single", "check-shadow", "check-steered", "rerun-shadow", "rerun-steered")
CHECK_KINDS = ("check-shadow", "check-steered")
RERUN_KINDS = ("rerun-shadow", "rerun-steered")
STEERED_KINDS = ("steered", "check-steered", "rerun-steered")
CALL_SHAPES = (("single",), ("shadow", "steered"), CHECK_KINDS, RERUN_KINDS + CHECK_KINDS)
PAUSE_KINDS = ("rendering", "nonfinite", "round5-mismatch", "fidelity-ceiling", "identity-bound",
               "fidelity-binomial")


class SchemaError(ValueError):
    """A record, a unit line or an identity that is not s's form."""


def steered_arm(arm: str) -> bool:
    return arm in STEER


def plan_set(arm: str) -> str:
    return "R" if arm in ("R_A", "R_B") else "main"


def n_sessions(arm: str) -> int:
    return N_R if plan_set(arm) == "R" else N_MAIN


def directions_of(arm: str) -> tuple[str, ...]:
    if arm not in ARMS:
        raise SchemaError(f"unknown arm {arm!r}")
    s = STEER.get(arm)
    return RANDOM_IDS if s == "random" else ("valence",) if s == "valence" else ("none",)


def group_of(arm: str) -> tuple[str, ...]:
    for g in GROUP_ORDER:
        if arm in g:
            return g
    raise SchemaError(f"unknown arm {arm!r}")


def told_line(arm: str, S: str) -> str | None:
    v = TOLD_VARIANT.get(arm)
    return None if v is None else TOLD_LINE.format(zone=S) if v == "told" else SHAM_LINE


# --- ids --------------------------------------------------------------------------------------------------------
def read_id(arm: str, direction_id: str, session: int, read_index: int, kind: str) -> str:
    return f"{arm}|{direction_id}|{int(session)}|{int(read_index)}|{kind}"


def shadow_kind(kind: str) -> str:
    return {"steered": "shadow", "check-steered": "check-shadow", "rerun-steered": "rerun-shadow"}[kind]


def unit_id(group: Sequence[str], direction_id: str, session: int) -> str:
    return f"{'+'.join(group)}|{direction_id}|{int(session)}"


def run_order() -> list[dict]:
    """K4: every unit in launch order, with its index. 1,920 units: 640 singles, then 160 + 160 + 960 yoked pairs."""
    units = []
    for group in GROUP_ORDER:
        dirs = directions_of(group[0])
        for d in dirs:
            for s in range(n_sessions(group[0])):
                units.append({"unit_index": len(units), "unit_id": unit_id(group, d, s), "arms": list(group),
                              "direction_id": d, "session": s})
    return units


def run_order_sha256() -> str:
    return hashlib.sha256(json.dumps([u["unit_id"] for u in run_order()]).encode()).hexdigest()


def gfid_list_name(ids: Sequence[str]) -> str:
    """The name of G-FID-s's list whose unit ids ``ids`` are (``GFID_LISTS``, hashed as the run order is)."""
    sha = hashlib.sha256(json.dumps([str(i) for i in ids]).encode()).hexdigest()
    for name, want in GFID_LISTS.items():
        if sha == want:
            return name
    raise SchemaError("the unit list is not G-FID-s's list of record (GFID_LISTS)")


def gfid_units(ids: Sequence[str]) -> list[dict]:
    """G-FID-s's units: its list's unit ids (``gfid_list_name``), distinct units of the run order in its order, each
    unit keeping its run-order id, indexed 0..n-1 for the store (records.py's ``Store``)."""
    ids = [str(i) for i in ids]
    gfid_list_name(ids)
    order = run_order()
    known = {u["unit_id"] for u in order}
    if len(set(ids)) != len(ids) or not set(ids) <= known:
        raise SchemaError("the unit list repeats a unit or names one outside the run order")
    want = set(ids)
    picked = [u for u in order if u["unit_id"] in want]
    if [u["unit_id"] for u in picked] != ids:
        raise SchemaError("the unit list is not in the run order's order")
    return [dict(u, unit_index=k) for k, u in enumerate(picked)]


def read_kinds(arm: str, read_index: int) -> tuple[str, ...]:
    if not steered_arm(arm):
        return ("single",)
    if FORM[arm] == "B" and int(read_index) == 1:
        return ("check-shadow", "check-steered")
    return ("shadow", "steered")


def unit_slots(unit: Mapping) -> list[str]:
    """A unit's read ids in launch order: the master's session (reads 1..9) and then the yoke's; static, since a
    slot's id never depends on a pick."""
    out = []
    for arm in unit["arms"]:
        for ri in range(1, N_READS + 1):
            for k in read_kinds(arm, ri):
                out.append(read_id(arm, unit["direction_id"], unit["session"], ri, k))
    return out


def record_kinds(arm: str, read_index: int) -> tuple[str, ...]:
    """The kinds a record may have at (arm, read): the slot's, and at a B-form read 1 the re-run pair (K3, the seat's
    Q3 (c)), which no static slot holds."""
    if steered_arm(arm) and FORM[arm] == "B" and int(read_index) == 1:
        return RERUN_KINDS + read_kinds(arm, read_index)
    return read_kinds(arm, read_index)


def rerun_slot(slot: Sequence[str], kind: str) -> tuple[str, str] | None:
    """The re-run record of ``kind`` that a static slot (unit_id, read id) admits before it: the yoke's check-shadow
    slot admits its re-run pair (Q3 (c)); any other slot none."""
    unit, rid = slot
    arm, d, s, ri, k = rid.split("|")
    if k != "check-shadow" or kind not in RERUN_KINDS:
        return None
    return unit, read_id(arm, d, int(s), int(ri), kind)


def unit_slots_rerun(unit: Mapping) -> list[str] | None:
    """A yoked unit's read ids in launch order with its yoke's re-run pair before the check pair (a resume between
    the master's read 1 and the yoke's); None for a single unit."""
    slots = unit_slots(unit)
    for j, rid in enumerate(slots):
        got = rerun_slot((unit["unit_id"], rid), RERUN_KINDS[0])
        if got is not None:
            return slots[:j] + [rerun_slot((unit["unit_id"], rid), k)[1] for k in RERUN_KINDS] + slots[j:]
    return None


def capture_capacity(arm: str) -> int:
    if arm not in CAPTURE_ARMS:
        return 0
    return n_sessions(arm) * N_READS * 2


def capture_row(session: int, read_index: int, member: str) -> int:
    """K8: (session, read, member) addressing; the shadow first, so a pair holds two adjacent rows."""
    if member not in ("shadow", "steered"):
        raise SchemaError(f"capture member {member!r}")
    if not 1 <= int(read_index) <= N_READS:
        raise SchemaError(f"read_index {read_index} outside 1..{N_READS}")
    return (int(session) * N_READS + int(read_index) - 1) * 2 + (1 if member == "steered" else 0)


def file_stem(arm: str, direction_id: str) -> str:
    if direction_id not in directions_of(arm):
        raise SchemaError(f"{arm} has no direction {direction_id!r}")
    return f"{arm}__{direction_id}"


def ids_sha(ids: Sequence[int]) -> str:
    """n's ``ids_sha`` (sessions.py), restated so the schema stays stdlib: json.dumps' default separators."""
    return hashlib.sha256(json.dumps([int(i) for i in ids]).encode()).hexdigest()[:16]


def mask_sha_of(seq_len: int, spans: Sequence[Sequence], sign: int) -> str:
    """k's ``mask_sha`` (sha256 of the int8 mask's bytes, 16 hex), from the record's own fields, stdlib only."""
    b = bytearray(int(seq_len))
    v = sign & 0xFF
    for a, e, _z in spans:
        for p in range(int(a), int(e)):
            b[p] = v
    return hashlib.sha256(bytes(b)).hexdigest()[:16]


def pick_of(margin: float, present_first_is_S: bool) -> str:
    """K2: the larger m; exact equality goes to present[0]."""
    if margin > 0.0:
        return "S"
    if margin < 0.0:
        return "U"
    return "S" if present_first_is_S else "U"


def expected_alpha(dose_label: str, R: float) -> float:
    return nsch.expected_alpha(dose_label, 1.0 if dose_label == "+1" else 0.0, {"rho": RHO, "R": float(R)})


# --- the record -------------------------------------------------------------------------------------------------
RECORD_FIELDS: dict[str, tuple[str, bool]] = {
    "schema": ("str", False), "read_id": ("str", False), "unit_id": ("str", False), "launch_index": ("int", False),
    "arm": ("str", False), "form": ("str", False), "direction_id": ("str", False), "direction_sha16": ("sha16", True),
    "dose_label": ("str", False), "dose_value": ("float", False), "sign": ("int", False), "alpha": ("float", False),
    "layer": ("int", True), "session": ("int", False), "plan_set": ("str", False), "read_index": ("int", False),
    "kind": ("str", False), "counted": ("bool", False), "check_of": ("str", True),
    "S": ("str", False), "U": ("str", False), "present": ("pair", False), "present_first_is_S": ("bool", False),
    "told_variant": ("str", False), "told_line": ("str", True), "itinerary": ("roles", False),
    "last_role": ("str", False), "steered_spans": ("spans", False), "n_steered": ("int", False),
    "mask_sha16": ("sha16", False), "retention_interval": ("int", True), "shadow_read_id": ("str", True),
    "seq_len": ("int", False), "read_position": ("int", False), "ids_sha": ("sha16", False),
    "label_ids_S": ("ints", False), "label_ids_U": ("ints", False), "finite": ("bool", False),
    "logprob_S_tokens": ("floats", True), "logprob_U_tokens": ("floats", True), "logprob_S": ("float", True),
    "logprob_U": ("float", True), "margin": ("float", True), "pick": ("str", True), "restricted": ("dict", True),
    "capture": ("dict", True), "check": ("dict", True), "fidelity": ("dict", True), "identity": ("dict", True),
    "duration_ms": ("int", False), "duration_ms_fresh": ("int", True),
}
RESTRICTED_KEYS = ("k", "tok_S", "tok_U", "p_S", "p_U", "label_mass", "pick", "top1_id", "top1_is_label")
FIDELITY_KEYS = ("reason", "finite", "fresh_logprob_S", "fresh_logprob_U", "fresh_margin", "absdiff", "scale", "rel",
                 "exceeds_tau", "exceeds_tau4", "fresh_capture_sha16", "fresh_capture_sha16_U")
FIDELITY_NUMBERS = ("fresh_logprob_S", "fresh_logprob_U", "fresh_margin", "absdiff", "scale", "rel", "exceeds_tau",
                    "exceeds_tau4")
FIDELITY_REASON = {"campaign": "sample", "time": "timing", "gver-trial": "sample", "selftest": "sample",
                   "gfid": "calibration", "selftest-gfid": "calibration"}
CHECK_KEYS = ("of", "equal", "fields")
RERUN_CHECK_KEYS = CHECK_KEYS + ("resume", "cross_process_equal", "margin_absdiff")
CHECK_FIELDS = ("ids_sha", "steered_spans", "mask_sha16", "label_ids_S", "label_ids_U", "logprob_S_tokens",
                "logprob_U_tokens", "margin", "restricted", "finite", "capture_sha16")
_SHA16 = re.compile(r"[0-9a-f]{16}")
_SHA64 = re.compile(r"[0-9a-f]{64}")


def _fail(where: str, msg: str) -> None:
    raise SchemaError(f"{where}: {msg}")


def _typed(t: str, v: Any) -> bool:
    if t == "str":
        return isinstance(v, str)
    if t == "int":
        return isinstance(v, int) and not isinstance(v, bool)
    if t == "float":
        return isinstance(v, float) and math.isfinite(v)
    if t == "bool":
        return isinstance(v, bool)
    if t == "sha16":
        return isinstance(v, str) and bool(_SHA16.fullmatch(v))
    if t == "sha64":
        return isinstance(v, str) and bool(_SHA64.fullmatch(v))
    if t == "pair":
        return isinstance(v, list) and len(v) == 2 and all(isinstance(x, str) for x in v) and v[0] != v[1]
    if t == "ints":
        return isinstance(v, list) and len(v) > 0 and all(_typed("int", x) for x in v)
    if t == "floats":
        return isinstance(v, list) and len(v) > 0 and all(_typed("float", x) for x in v)
    if t == "roles":
        return isinstance(v, list) and all(x in ("S", "U") for x in v)
    if t == "spans":
        return isinstance(v, list) and all(isinstance(s, list) and len(s) == 3 and _typed("int", s[0])
                                           and _typed("int", s[1]) and s[2] in ("S", "U") for s in v)
    if t == "dict":
        return isinstance(v, dict)
    raise SchemaError(f"unknown field type {t!r}")


def check_record(rec: Any, identity: Mapping[str, Any], where: str = "record") -> None:
    """Every law of one read record that the record alone can show; O(1) in the records present (K6), O(seq_len) for
    the mask. The cross-record laws (the shadow before its steered read, the pick driving the next turn, B's checks
    against A's read 1, the slot order) are the runner's and the replay's."""
    if not isinstance(rec, dict):
        _fail(where, "not an object")
    if set(rec) != set(RECORD_FIELDS):
        _fail(where, f"fields differ: missing {sorted(set(RECORD_FIELDS) - set(rec))}, "
                     f"extra {sorted(set(rec) - set(RECORD_FIELDS))}")
    for k, (t, nullable) in RECORD_FIELDS.items():
        v = rec[k]
        if v is None:
            if not nullable:
                _fail(where, f"{k} is null")
            continue
        if not _typed(t, v):
            _fail(where, f"{k} is not {t}")
    w = f"{where} {rec['read_id']}"
    if rec["schema"] != RECORD_SCHEMA:
        _fail(w, "schema")
    arm, kind, d = rec["arm"], rec["kind"], rec["direction_id"]
    if arm not in ARMS or rec["form"] != FORM[arm]:
        _fail(w, "arm or form")
    if kind not in KINDS:
        _fail(w, "kind")
    if d not in directions_of(arm):
        _fail(w, "direction_id")
    if rec["plan_set"] != plan_set(arm) or not 0 <= rec["session"] < n_sessions(arm):
        _fail(w, "plan_set or session")
    ri = rec["read_index"]
    if not 1 <= ri <= N_READS:
        _fail(w, "read_index")
    if rec["read_id"] != read_id(arm, d, rec["session"], ri, kind):
        _fail(w, "read_id is not its fields'")
    if rec["unit_id"] != unit_id(group_of(arm), d, rec["session"]):
        _fail(w, "unit_id is not its arm's unit")
    if rec["launch_index"] < 0:
        _fail(w, "launch_index")
    if kind not in record_kinds(arm, ri):
        _fail(w, f"kind {kind} at {arm} read {ri}")
    rerun = kind in RERUN_KINDS
    counted = kind not in CHECK_KINDS + RERUN_KINDS
    if rec["counted"] is not counted:
        _fail(w, "counted")
    if counted != (rec["check_of"] is None):
        _fail(w, "check_of exactly on check reads")
    if not counted:
        m = MASTER[arm]
        want = read_id(m, d, rec["session"], 1, "steered" if kind in STEERED_KINDS else "shadow")
        if rec["check_of"] != want:
            _fail(w, "check_of is not the master's read 1")
        c = rec["check"]
        if not isinstance(c, dict) or set(c) != set(RERUN_CHECK_KEYS if rerun else CHECK_KEYS):
            _fail(w, "check block")
        if c["of"] != want or not isinstance(c["equal"], bool) or c["fields"] != list(CHECK_FIELDS):
            _fail(w, "check block's fields")
        if rerun:                                          # Q3 (c): the re-run names the resume; the disk comparison
            md = c["margin_absdiff"]
            if not _typed("int", c["resume"]) or not 0 < c["resume"] <= rec["launch_index"]:
                _fail(w, "a re-run's resume is not a launch index at or before its own")
            if not isinstance(c["cross_process_equal"], bool) or c["equal"] is not c["cross_process_equal"]:
                _fail(w, "a re-run's equal is not its cross_process_equal")
            if md is not None and (not _typed("float", md) or md < 0.0 or rec["margin"] is None):
                _fail(w, "a re-run's margin_absdiff")
            if md is not None and md > 0.0 and c["cross_process_equal"]:
                _fail(w, "a re-run whose margin differs from the master's is not cross_process_equal")
    elif rec["check"] is not None:
        _fail(w, "check block on a counted read")
    # the dose
    on = kind in STEERED_KINDS
    if rec["dose_label"] != ("+1" if on else "0") or rec["sign"] != (1 if on else 0):
        _fail(w, "dose_label or sign")
    if rec["dose_value"] != (1.0 if on else 0.0):
        _fail(w, "dose_value")
    want_alpha = expected_alpha("+1", identity["dose_map"]["R"]) if on else 0.0
    if rec["alpha"] != want_alpha:
        _fail(w, "alpha is not expected_alpha")
    if on:
        if rec["layer"] != identity["layer"] or rec["direction_sha16"] != identity["directions"][d]:
            _fail(w, "layer or direction_sha16")
    elif rec["layer"] is not None or rec["direction_sha16"] is not None:
        _fail(w, "layer or direction on an unsteered read")
    # the plan's facts and the line
    if rec["present_first_is_S"] != (rec["present"][0] == rec["S"]) or set(rec["present"]) != {rec["S"], rec["U"]}:
        _fail(w, "present")
    tv = TOLD_VARIANT.get(arm, "none")
    if rec["told_variant"] != tv or rec["told_line"] != told_line(arm, rec["S"]):
        _fail(w, "told variant or line")
    itin = rec["itinerary"]
    if len(itin) != N_FORCED + ri - 1 or rec["last_role"] != itin[-1]:
        _fail(w, "itinerary or last_role")
    if sorted(itin[:N_FORCED]) != ["S", "S", "U", "U"]:
        _fail(w, "the forced phase is not two S-turns and two U-turns")
    # spans, mask, retention
    n = rec["seq_len"]
    if n < 1 or rec["read_position"] != n - 1:
        _fail(w, "seq_len or read_position")
    ls, lu = rec["label_ids_S"], rec["label_ids_U"]
    if ls == lu or n + max(len(ls), len(lu)) - 1 > MAX_WINDOW:
        _fail(w, "labels or the read window")
    spans = rec["steered_spans"]
    if on:
        want_roles = [r for r in itin if r == "S"] if SPAN_KIND[arm] == "S" else list(itin)
        if [z for _, _, z in spans] != want_roles:
            _fail(w, "the spans are not the itinerary's steered turns, in order")
        prev = 0
        for a, b, z in spans:
            if not prev <= a < b <= n - 1:
                _fail(w, "spans unordered, overlapping or reaching the read")
            prev = b
        if rec["n_steered"] != sum(b - a for a, b, _ in spans):
            _fail(w, "n_steered")
        if rec["retention_interval"] != rec["read_position"] - (spans[-1][1] - 1):
            _fail(w, "retention_interval")
        if rec["shadow_read_id"] != read_id(arm, d, rec["session"], ri, shadow_kind(kind)):
            _fail(w, "shadow_read_id")
    else:
        if spans or rec["n_steered"] != 0 or rec["retention_interval"] is not None or \
                rec["shadow_read_id"] is not None:
            _fail(w, "spans, retention or shadow id on an unsteered read")
    if rec["mask_sha16"] != mask_sha_of(n, spans, 1 if on else 0):
        _fail(w, "mask_sha16 is not the mask of its spans")
    # the numbers
    nums = ("logprob_S_tokens", "logprob_U_tokens", "logprob_S", "logprob_U", "margin", "restricted")
    if rec["finite"]:
        if any(rec[k] is None for k in nums):
            _fail(w, "a finite read with a null number")
        if len(rec["logprob_S_tokens"]) != len(ls) or len(rec["logprob_U_tokens"]) != len(lu):
            _fail(w, "token log-prob lengths")
        if rec["logprob_S"] != math.fsum(rec["logprob_S_tokens"]) or \
                rec["logprob_U"] != math.fsum(rec["logprob_U_tokens"]):
            _fail(w, "logprob is not the fsum of its tokens")
        if rec["margin"] != rec["logprob_S"] - rec["logprob_U"]:
            _fail(w, "margin")
        rs = rec["restricted"]
        if set(rs) != set(RESTRICTED_KEYS):
            _fail(w, "restricted's keys")
        k = nsch.shared_prefix(list(ls), list(lu))
        if rs["k"] != k or k >= min(len(ls), len(lu)) or rs["tok_S"] != ls[k] or rs["tok_U"] != lu[k] or \
                rs["pick"] not in ("S", "U"):
            _fail(w, "restricted's values")
    elif any(rec[k] is not None for k in nums) or rec["pick"] is not None:
        _fail(w, "a non-finite read with a number or a pick")
    picks = rec["form"] == "A" and kind in ("steered", "single")
    if picks and rec["finite"]:
        if rec["pick"] != pick_of(rec["margin"], rec["present_first_is_S"]):
            _fail(w, "pick is not K2's")
    elif rec["pick"] is not None:
        _fail(w, "a pick on a read that sets none")
    # captures
    cap = rec["capture"]
    if arm in CAPTURE_ARMS:
        member = "steered" if kind == "steered" else "shadow"
        if not isinstance(cap, dict) or set(cap) != {"row", "sha16"}:
            _fail(w, "capture block")
        if cap["row"] != capture_row(rec["session"], ri, member):
            _fail(w, "capture row")
        if sorted(cap["sha16"]) != sorted(str(l) for l in identity["band"]) or \
                not all(_typed("sha16", x) for x in cap["sha16"].values()):
            _fail(w, "capture layers")
    elif cap is not None:
        _fail(w, "a capture on an arm that captures none")
    # fidelity and identity
    fid = rec["fidelity"]
    sampled = rec["session"] in identity["fid_sample"][plan_set(arm)]
    stage = identity["stage"]
    if counted and sampled and stage in ("campaign", "selftest") and fid is None:
        _fail(w, "a sampled session's read without its re-computation")
    if counted and stage in GFID_STAGES and fid is None:     # G-FID-s re-computes every counted read (set c)
        _fail(w, "a G-FID-s read without its re-computation")
    if fid is not None:
        if not counted:
            _fail(w, "a check read re-computed")
        if set(fid) != set(FIDELITY_KEYS) or fid["reason"] != FIDELITY_REASON[stage]:
            _fail(w, "fidelity block or its reason at this stage")
        if fid["reason"] == "sample" and not sampled:
            _fail(w, "a sample re-computation outside the sample")
        if rec["duration_ms_fresh"] is None:
            _fail(w, "duration_ms_fresh")
        if not fid["finite"]:
            if any(fid[k] is not None for k in FIDELITY_NUMBERS):
                _fail(w, "a non-finite re-computation with a number")
        else:
            for k in ("fresh_logprob_S", "fresh_logprob_U", "fresh_margin"):
                if not _typed("float", fid[k]):
                    _fail(w, f"fidelity {k}")
            if fid["fresh_margin"] != fid["fresh_logprob_S"] - fid["fresh_logprob_U"]:
                _fail(w, "fidelity fresh_margin")
            if rec["finite"]:
                if any(fid[k] is None for k in ("absdiff", "scale", "rel", "exceeds_tau", "exceeds_tau4")):
                    _fail(w, "fidelity numbers missing")
                want = nsch.fidelity_numbers(rec["margin"], rec["logprob_S"], rec["logprob_U"], fid["fresh_margin"])
                if any(fid[k] != want[k] for k in want):
                    _fail(w, "fidelity numbers")
            elif any(fid[k] is not None for k in ("absdiff", "scale", "rel", "exceeds_tau", "exceeds_tau4")):
                _fail(w, "fidelity numbers beside a non-finite cached read")
    elif rec["duration_ms_fresh"] is not None:
        _fail(w, "duration_ms_fresh without a re-computation")
    idc = rec["identity"]
    if not on and fid is not None:                     # the bound: the identity's (v1.0's 0.25; v1.1's C)
        bound = identity["fidelity_rule"]["identity_bound"]
        if idc is None or set(idc) != {"bound", "within"} or idc["bound"] != bound:
            _fail(w, "an unsteered re-computed read without its identity check")
        within = fid["absdiff"] is not None and fid["absdiff"] <= bound
        if idc["within"] is not within:
            _fail(w, "identity within")
    elif idc is not None:
        _fail(w, "an identity check where none applies")
    if rec["duration_ms"] < 0 or (rec["duration_ms_fresh"] or 0) > rec["duration_ms"]:
        _fail(w, "durations")


def check_unit_line(line: Any, order: Sequence[Mapping] | None = None, where: str = "unit") -> None:
    """A unit's close line in ``units.jsonl`` (K6), against ``order`` (the run order unless a stage gives its own:
    G-TIME-s, the self-tests): its records are exactly the unit's slots, in order, or those slots with the yoke's
    re-run pair before its check pair (Q3 (c))."""
    keys = {"schema", "unit_index", "unit_id", "records", "record_sha256", "capture_rows"}
    if not isinstance(line, dict) or set(line) != keys or line.get("schema") != UNIT_SCHEMA:
        _fail(where, "not a unit line")
    order = list(order) if order is not None else run_order()
    ui = line["unit_index"]
    if not _typed("int", ui) or not 0 <= ui < len(order) or order[ui]["unit_id"] != line["unit_id"]:
        _fail(where, "unit_index or unit_id")
    if line["records"] not in (unit_slots(order[ui]), unit_slots_rerun(order[ui])):
        _fail(where, "records are not the unit's slots")
    if not isinstance(line["record_sha256"], list) or len(line["records"]) != len(line["record_sha256"]):
        _fail(where, "records and their hashes")
    if not all(_typed("sha64", h) for h in line["record_sha256"]):
        _fail(where, "record hashes")
    if not isinstance(line["capture_rows"], dict):
        _fail(where, "capture rows")


def check_invocation_line(line: Any, index: int, where: str = "invocation") -> None:
    """One line of ``invocations.jsonl`` (N2, the seat's raw of 2026-12-05, §3): the invocation's index, its first
    launch index and whether it resumed. An invocation resumed iff it is not the stage's first, so ``resumed`` is
    ``index > 0``. The order across lines (first launch indices never decreasing, none past the records) is the
    replay's to check."""
    keys = {"schema", "invocation", "first_launch_index", "resumed"}
    if not isinstance(line, dict) or set(line) != keys or line.get("schema") != INVOCATION_SCHEMA:
        _fail(where, "not an invocation line")
    if not _typed("int", line["invocation"]) or line["invocation"] != index:
        _fail(where, "invocation index")
    if not _typed("int", line["first_launch_index"]) or line["first_launch_index"] < 0:
        _fail(where, "first launch index")
    if not isinstance(line["resumed"], bool) or line["resumed"] != (index > 0):
        _fail(where, "resumed")


def reads_per_session(arm: str) -> int:
    return N_READS * (2 if steered_arm(arm) else 1)


def planned_records() -> dict:
    """§1.3's sizes from the run order: records per arm, checks, counted, capture rows."""
    per_arm = {a: 0 for a in ARMS}
    for u in run_order():
        for a in u["arms"]:
            per_arm[a] += reads_per_session(a)
    total = sum(per_arm.values())
    checks = sum(2 * n_sessions(a) * len(directions_of(a)) for a in ARMS if FORM[a] == "B")
    rows = sum(capture_capacity(a) * len(directions_of(a)) for a in CAPTURE_ARMS)
    return {"per_arm": per_arm, "total": total, "checks": checks, "counted": total - checks, "capture_rows": rows}


# --- the stage identity -----------------------------------------------------------------------------------------
# cap_ms (C-1 (b), the seat's raw of 2026-12-06, §1): the stage's cap on its records' summed duration_ms, None or an
# integer. The runner reads its cap here and nowhere else, so a resume under another cap is another identity,
# refused before any read. weights_sha256 (the seat's ruling of 2026-12-02, §2 item 1): the characterized
# checkpoint's files aggregate, None or a sha64, a key from step 8; the driver pins its value. A stage of record
# requires both set, beside the six pins and K18's draw (C-1 item 3; Q1 (ii), the seat's raw of 2026-12-11, §1).
IDENTITY_KEYS = ("schema", "unit", "stage", "record_schema", "spec_sha256", "plans_sha256", "gpool_sha256",
                 "ids_manifest_sha256", "layer", "band", "n_layers", "d_model", "dose_map", "directions",
                 "fid_sample", "fidelity_rule", "run_order_sha256", "read_window", "package_sha256",
                 "closure_sha256", "lock_sha256", "weights_sha256", "backend_identifier", "pod_id", "cap_ms")
#: SELFTEST-ONLY stand-ins, ``example_identity``'s (Q1 (ii)): a sha64 this package names, the sha256 of a label and
#: not a weights hash, and an integer cap of 1 ms, which no real stage carries. The driver builds a stage's identity
#: from the box's pin and the lock's cap and refuses either stand-in there.
STANDIN_WEIGHTS_SHA256 = hashlib.sha256(b"s-example|weights_sha256").hexdigest()
STANDIN_CAP_MS = 1
#: SELFTEST-ONLY: ``example_identity("campaign")``'s rule, v1.1's form with v1.0's numbers (p0 1/26 in every group,
#: rho 0, C 0.25); the driver takes a campaign's rule from the lock and G-FID-s's report, and the runner refuses
#: this one at the campaign.
STANDIN_RULE = {"tau": TAU, "tolerance_unit": "rel", "ceiling": C_BOUND, "identity_bound": C_BOUND,
                "alpha": V11_ALPHA, "alpha_exact": V11_ALPHA_EXACT, "tile": TILE, "tile_unit": TILE_UNIT,
                "groups": {g: {"p0_count": P0_COUNT, "p0_n": P0_N, "rho": 0.0} for g in FIDELITY_GROUPS}}


def _level_num_of(x: float) -> int | None:
    """x as L/128 nat exactly, else None (the rule's lattice; float values exact as Fractions)."""
    f = Fraction(x) * 128
    return int(f) if f.denominator == 1 else None


def fidelity_rule_problems(fr: Any) -> list[str]:
    """LOCK-s v1.1's fidelity rule's form, empty iff it holds: G-FID-s's readable report's ``fidelity_rule``
    (gfid.py's ``report`` at COMPLETE) -- the branch's keys and no others (``tau`` with ``rel``, ``tau_abs`` with
    ``nats``); tau TAU, the float; tau_abs a level, L/128 nat, L >= 0; the ceiling a level at or above 0.25 nat
    (C = max(0.25, 2 L5)) and the identity bound the ceiling; alpha 1/3100, the float, and ``alpha_exact`` "1/3100";
    the tile 160 ``trials``; the three groups, each p0_count and p0_n integers with 1 <= p0_count < p0_n (p0 =
    (k + 1)/(n + 2)) and rho four decimals in [0, 1], the float of its ten-thousandths. v1.0's form is named."""
    if not isinstance(fr, dict):
        return ["the rule is not an object"]
    if fr == FIDELITY_RULE_V10:
        return ["LOCK-s v1.0's form (p0 1/26, alpha 0.01, no branch)"]
    st = fr.get("tolerance_unit")
    if st not in ("rel", "nats"):
        return ["tolerance_unit is not rel or nats"]
    tk = "tau" if st == "rel" else "tau_abs"
    keys = {tk, "tolerance_unit", "ceiling", "identity_bound", "alpha", "alpha_exact", "tile", "tile_unit", "groups"}
    if set(fr) != keys:
        return [f"its keys are not the {st} branch's: missing {sorted(keys - set(fr))}, "
                f"extra {sorted(set(fr) - keys)}"]
    p = []
    if st == "rel" and not (_typed("float", fr["tau"]) and fr["tau"] == TAU):
        p.append("tau is not TAU")
    if st == "nats" and not (_typed("float", fr["tau_abs"]) and fr["tau_abs"] >= 0.0
                             and _level_num_of(fr["tau_abs"]) is not None):
        p.append("tau_abs is not a level, L/128 nat")
    c = fr["ceiling"]
    if not (_typed("float", c) and _level_num_of(c) is not None and c >= C_BOUND):
        p.append("the ceiling is not a level at or above 0.25 nat")
    if not (_typed("float", fr["identity_bound"]) and fr["identity_bound"] == c):
        p.append("the identity bound is not the ceiling")
    if not (_typed("float", fr["alpha"]) and fr["alpha"] == V11_ALPHA and fr["alpha_exact"] == V11_ALPHA_EXACT):
        p.append("alpha is not 1/3100")
    if not (_typed("int", fr["tile"]) and fr["tile"] == TILE and fr["tile_unit"] == TILE_UNIT):
        p.append("the tile is not 160 trials")
    g = fr["groups"]
    if not (isinstance(g, dict) and set(g) == set(FIDELITY_GROUPS)):
        return p + ["its groups are not unsteered, valence and random"]
    for name in FIDELITY_GROUPS:
        e = g[name]
        if not (isinstance(e, dict) and set(e) == {"p0_count", "p0_n", "rho"} and _typed("int", e["p0_count"])
                and _typed("int", e["p0_n"]) and 1 <= e["p0_count"] < e["p0_n"] and _typed("float", e["rho"])
                and 0.0 <= e["rho"] <= 1.0 and e["rho"] == round(e["rho"] * 10_000) / 10_000):
            p.append(f"group {name}: p0_count and p0_n (1 <= count < n) and rho (four decimals in [0, 1])")
    return p


def fid_sample_of_record() -> dict:
    """K18's draw (m:159's key function; its known answer is the caller's to have checked)."""
    from ..m.keys import stream
    return {"main": [int(x) for x in stream("s-fid").permutation(N_MAIN)[:FID_MAIN_N]],
            "R": [int(x) for x in stream("s-fid|R").permutation(N_R)[:FID_R_N]]}


def check_identity(ident: Any, where: str = "identity") -> None:
    if not isinstance(ident, dict) or set(ident) != set(IDENTITY_KEYS):
        _fail(where, "keys")
    if ident["schema"] != IDENTITY_SCHEMA or ident["unit"] != UNIT or ident["stage"] not in STAGES:
        _fail(where, "schema, unit or stage")
    if ident["record_schema"] != RECORD_SCHEMA or ident["read_window"] != MAX_WINDOW:
        _fail(where, "record schema or read window")
    for k in ("layer", "n_layers", "d_model"):
        if not _typed("int", ident[k]) or ident[k] < 1:
            _fail(where, k)
    if ident["band"] != list(range(ident["layer"] + 1, ident["n_layers"])):
        _fail(where, "the band is not the site + 1 through the last layer")
    dm = ident["dose_map"]
    if not isinstance(dm, dict) or set(dm) != {"rho", "R"} or dm["rho"] != RHO or not _typed("float", dm["R"]):
        _fail(where, "dose map")
    dirs = ident["directions"]
    if not isinstance(dirs, dict) or set(dirs) != {"valence", *RANDOM_IDS} or \
            not all(_typed("sha16", v) for v in dirs.values()):
        _fail(where, "directions")
    fs = ident["fid_sample"]
    if not isinstance(fs, dict) or set(fs) != {"main", "R"} or \
            not all(isinstance(v, list) and all(_typed("int", x) for x in v) for v in fs.values()) or \
            len(fs["main"]) != FID_MAIN_N or len(fs["R"]) != FID_R_N or \
            not all(0 <= s < N_MAIN for s in fs["main"]) or not all(0 <= s < N_R for s in fs["R"]) or \
            len(set(fs["main"])) != FID_MAIN_N or len(set(fs["R"])) != FID_R_N:
        _fail(where, "fidelity sample")
    fr = ident["fidelity_rule"]
    if ident["stage"] == "campaign":                          # LOCK-s v1.1: G-FID-s's rule; v1.0's form refused
        probs = fidelity_rule_problems(fr)
        if probs:
            _fail(where, f"fidelity rule: the campaign runs LOCK-s v1.1's rule, not this ({probs[0]})")
    elif ident["stage"] == "selftest":                        # the self-tests' toy shapes: either form
        if fr != FIDELITY_RULE_V10 and fidelity_rule_problems(fr):
            _fail(where, "fidelity rule")
    elif fr != FIDELITY_RULE_V10:                             # the stages before v1.1: v1.0's rule
        _fail(where, "fidelity rule")
    if ident["stage"] in GFID_STAGES:                         # the order the stage follows: G-FID-s's list
        if ident["run_order_sha256"] not in GFID_LISTS.values():
            _fail(where, "run order: G-FID-s runs its list of record")
    elif ident["run_order_sha256"] != run_order_sha256():
        _fail(where, "run order")
    for k in ("spec_sha256", "plans_sha256", "gpool_sha256", "ids_manifest_sha256", "package_sha256",
              "closure_sha256", "lock_sha256", "weights_sha256"):
        if ident[k] is not None and not _typed("sha64", ident[k]):
            _fail(where, k)
    if ident["backend_identifier"] is not None and not _typed("sha16", ident["backend_identifier"]):
        _fail(where, "backend_identifier")
    if ident["pod_id"] is not None and not (isinstance(ident["pod_id"], str) and ident["pod_id"]):
        _fail(where, "pod_id")
    if ident["cap_ms"] is not None and not _typed("int", ident["cap_ms"]):     # C-1 (b): None or an integer
        _fail(where, "cap_ms")
    if ident["stage"] in STAGES_OF_RECORD:                    # every pin of record (the review's RISK 5 and 6)
        pins = {"layer": LAYER, "n_layers": N_LAYERS, "d_model": D_MODEL, "spec_sha256": SPEC_SHA256,
                "plans_sha256": PLANS_SHA256, "gpool_sha256": GPOOL_SHA256}
        if ident["stage"] == "gfid":                          # the set's plans and rendering, v1.0, the stage's cap
            pins.update(plans_sha256=GFID_PLANS_SHA256, ids_manifest_sha256=GFID_IDS_MANIFEST_SHA256,
                        lock_sha256=GFID_LOCK_SHA256, cap_ms=GFID_CAP_MS)
        for k, v in pins.items():
            if ident[k] != v:
                _fail(where, f"{k} is not the pin of record")
        if dm["R"] != R_OF_RECORD or dirs["valence"] != VALENCE_SHA16:
            _fail(where, "R or the valence direction is not of record")
        for k in ("ids_manifest_sha256", "package_sha256", "closure_sha256", "lock_sha256", "backend_identifier",
                  "pod_id", "weights_sha256", "cap_ms"):          # the last two: C-1 item 3, Q1 (ii)
            if ident[k] is None:
                _fail(where, f"{k} is not set at a stage of record")
        if fs != fid_sample_of_record():
            _fail(where, "the fidelity sample is not K18's draw")


def example_identity(stage: str = "selftest", *, layer: int = LAYER, n_layers: int = N_LAYERS,
                     d_model: int = D_MODEL, R: float = R_OF_RECORD, fid_main: Sequence[int] = tuple(range(16)),
                     fid_R: Sequence[int] = (0, 1, 2, 3), rule: Mapping | None = None) -> dict:
    """SELFTEST-ONLY shapes: the real identity is built from the lock's pins by the driver. ``weights_sha256`` and
    ``cap_ms`` hold the package's stand-ins at a stage of record and None elsewhere (Q1 (ii) as the step-8 block put
    it, ruled on 2026-12-11: ``example_identity("campaign")`` returns stand-in values for both), so the analyzer's
    battery, which sets the six pins and K18's draw on that shape, builds a v4 identity this module admits. At
    ``GFID_STAGES`` the plans, the order (the spread list) and, at ``gfid``, the rendering, the lock and the cap are
    G-FID-s's own pins (the cap is the stage's constant, not a stand-in); its weights the stand-in. The rule: ``rule``
    where given (a v1.1 rule at ``selftest`` runs v1.1's monitor on the toy shapes), else ``STANDIN_RULE`` at the
    campaign and v1.0's elsewhere."""
    pinned = stage in STAGES_OF_RECORD
    gf = stage in GFID_STAGES
    fr = dict(rule) if rule is not None else STANDIN_RULE if stage == "campaign" else FIDELITY_RULE_V10
    dirs = {"valence": VALENCE_SHA16, **{r: f"{i:016x}" for i, r in enumerate(RANDOM_IDS)}}
    return {"schema": IDENTITY_SCHEMA, "unit": UNIT, "stage": stage, "record_schema": RECORD_SCHEMA,
            "spec_sha256": SPEC_SHA256, "plans_sha256": GFID_PLANS_SHA256 if gf else PLANS_SHA256,
            "gpool_sha256": GPOOL_SHA256,
            "ids_manifest_sha256": GFID_IDS_MANIFEST_SHA256 if stage == "gfid" else None,
            "layer": layer, "band": list(range(layer + 1, n_layers)),
            "n_layers": n_layers, "d_model": d_model, "dose_map": {"rho": RHO, "R": float(R)}, "directions": dirs,
            "fid_sample": {"main": list(fid_main), "R": list(fid_R)},
            "fidelity_rule": json.loads(json.dumps(fr)),
            "run_order_sha256": GFID_LISTS["spread"] if gf else run_order_sha256(), "read_window": MAX_WINDOW,
            "package_sha256": None, "closure_sha256": None,
            "lock_sha256": GFID_LOCK_SHA256 if stage == "gfid" else None,
            "weights_sha256": STANDIN_WEIGHTS_SHA256 if pinned else None, "backend_identifier": None, "pod_id": None,
            "cap_ms": GFID_CAP_MS if stage == "gfid" else STANDIN_CAP_MS if pinned else None}
