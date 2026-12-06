"""PROPOSAL-s -- THE s 5(f) PRIMITIVE (v0.2 §2.4, §3; CLAUDE.md rule 5(f)), on n's per-read form.

QUARANTINED on n's pattern, with s's own pairing (v0.2 §3; the referent check's note 4):
  * IMPORT GUARD -- importable only from inside ``valence_core/s/`` or a ``scripts/s_*.py`` driver;
  * n's primitive (``valence_core.n.primitive``), ``valence_core.e2b.statepresent`` (5(e)) and
    ``valence_core.echo.maskedprefix`` (k's primitive) are asserted ABSENT from ``sys.modules`` at import and at
    the start of every read: no two quarantined primitives in one process. n's guard cannot keep n's primitive out
    of an s process (it reads the nearest non-import frame, and three n functions import it lazily), so this check
    is the one that does;
  * SPANS, PROVENANCE -- the ids and the spans come from the session's turn table (``Session.read_ids``,
    ``Session.spans``), never from a caller's numbers; the mask is built here; the read position and every position
    outside the spans are asserted zero, and the placed ``PositionSpec`` is checked against the mask position by
    position;
  * THE SHADOW, IN THE SAME CALL (v0.2 §2.4) -- ``read_pair`` runs the mask-off prefill over the read's ids, then
    the steered prefill over the same ids, each scored n's way; the two records' ``ids_sha`` are asserted equal
    before the steered read is scored;
  * RETENTION -- recorded per read (v0.2 §0.7 (b)).

n's backend contract (``prefill``, ``continue_label``, ``full``) is re-implemented here with n's code as reference
(n's ``Backend`` and ``HFBackend`` sit inside n's guarded primitive); the adapter and ``adapters.base`` are imported
unchanged. THE TWO PATHS are n's: the prefill-plus-cached-continuation read is the read of record; ``full`` is the
fresh re-computation of a sampled session's reads.
"""
from __future__ import annotations

import hashlib
import inspect
import math
import os
import sys
from dataclasses import dataclass
from typing import Mapping, Protocol, Sequence

import numpy as np

_PKG_DIR = os.path.dirname(os.path.abspath(__file__))
_THIS_FILE = os.path.abspath(__file__)

FORBIDDEN_MODULES = ("valence_core.n.primitive", "valence_core.e2b.statepresent", "valence_core.echo.maskedprefix")


def _importer_is_sanctioned() -> bool:
    for frame in inspect.stack():
        path = os.path.abspath(frame.filename or "")
        if path == _THIS_FILE or "importlib" in path or path.startswith("<frozen"):
            continue
        if frame.filename.startswith("<") and "importlib" in (frame.function or ""):
            continue
        if path.startswith(_PKG_DIR + os.sep):
            return True
        base = os.path.basename(path)
        return base.startswith("s_") and base.endswith(".py") and os.path.basename(os.path.dirname(path)) == \
            "scripts"
    return False


if not _importer_is_sanctioned():
    raise ImportError(
        "valence_core.s.primitive is quarantined (CLAUDE.md rule 5(f); PROPOSAL-s v0.2 §3). It may be imported only "
        "from inside valence_core/s/ or a scripts/s_*.py driver; escalate to the design instance rather than "
        "widening this guard.")


def assert_quarantine() -> None:
    hits = [m for m in FORBIDDEN_MODULES if m in sys.modules]
    if hits:
        raise AssertionError(f"quarantine collision: {hits} loaded in the same process as s's 5(f) primitive")


assert_quarantine()

from ..adapters.base import Injection, PositionSpec, sha16_arr       # noqa: E402
from ..adapters.olmo_hf import OLMoHFAdapter                          # noqa: E402  (torch loads only in its __init__)
from . import schema                                                  # noqa: E402
from .session import Session                                         # noqa: E402


def mask_sha(mask: np.ndarray) -> str:
    """k's ``mask_sha`` form, as n restates it: sha256 of the int8 mask's bytes, 16 hex."""
    return hashlib.sha256(np.ascontiguousarray(mask, dtype=np.int8).tobytes()).hexdigest()[:16]


def build_mask(n_positions: int, spans: Sequence[Sequence], sign: int) -> np.ndarray:
    """int8 over [0, n): ``sign`` on the spans, 0 elsewhere; spans ascending, disjoint, ending before the read."""
    n = int(n_positions)
    mask = np.zeros(n, dtype=np.int8)
    prev = 0
    for a, b, _z in spans:
        a, b = int(a), int(b)
        if not prev <= a < b <= n - 1:
            raise AssertionError(f"span [{a}, {b}) is unordered, overlaps, or reaches the read position {n - 1}")
        mask[a:b] = sign
        prev = b
    if mask[n - 1] != 0:
        raise AssertionError("the read position is steered")
    return mask


@dataclass
class Prefill:
    logits_last: np.ndarray              # float32 [V], the read position's next-token logits
    captures: dict                       # layer -> float32 [D] at the read position
    handle: object                       # the backend's cache, opaque here


class Backend(Protocol):
    def prefill(self, ids: Sequence[int], injections: Sequence[Injection],
                capture_layers: Sequence[int]) -> Prefill: ...

    def continue_label(self, pre: Prefill, label_ids: Sequence[int]) -> np.ndarray:
        """Logits [len(label_ids) - 1, V]: row j predicts label token j + 1, through the prefill's cache, no
        injection; the cache is left as the prefill made it."""

    def full(self, ids: Sequence[int], label_ids: Sequence[int], injections: Sequence[Injection],
             capture_layers: Sequence[int]) -> tuple[np.ndarray, dict]:
        """One uncached forward over ``ids + label_ids[:-1]``: logits [len(label_ids), V] at positions
        len(ids) - 1 ... (row i predicts label token i) and the captures at position len(ids) - 1."""


def _logp(logits_row: np.ndarray, tok: int) -> float:
    lg = np.asarray(logits_row, dtype=np.float64)
    mx = float(lg.max())
    return float(lg[int(tok)] - (mx + math.log(float(np.sum(np.exp(lg - mx))))))


def _finite(*arrs) -> bool:
    return all(bool(np.all(np.isfinite(np.asarray(a, dtype=np.float64)))) for a in arrs)


def score_cached(pre: Prefill, cont: np.ndarray, label_ids: Sequence[int]) -> list[float]:
    rows = [pre.logits_last] + [cont[j] for j in range(len(label_ids) - 1)]
    return [_logp(rows[i], label_ids[i]) for i in range(len(label_ids))]


def _sigmoid(x: float) -> float:
    if x >= 0.0:
        return 1.0 / (1.0 + math.exp(-x))
    e = math.exp(x)
    return e / (1.0 + e)


def restricted(rows_S: Sequence[np.ndarray], ls: Sequence[int], lu: Sequence[int], present_first_is_S: bool) -> dict:
    """n's restricted two-label read at the labels' first divergent token, unchanged in form."""
    k = schema.nsch.shared_prefix(list(ls), list(lu))
    row = np.asarray(rows_S[k], dtype=np.float64)
    mx = float(row.max())
    lse = mx + math.log(float(np.sum(np.exp(row - mx))))
    a, b = float(row[ls[k]]), float(row[lu[k]])
    p_s, p_u = _sigmoid(a - b), _sigmoid(b - a)
    mass = math.exp(a - lse) + math.exp(b - lse)
    tie = "S" if present_first_is_S else "U"
    top1 = int(np.argmax(row))
    return {"k": k, "tok_S": int(ls[k]), "tok_U": int(lu[k]), "p_S": p_s, "p_U": p_u, "label_mass": mass,
            "pick": "S" if p_s > p_u else "U" if p_u > p_s else tie, "top1_id": top1,
            "top1_is_label": top1 in (int(ls[k]), int(lu[k]))}


@dataclass(frozen=True)
class ReadSpec:
    """One read pair or single read: everything but the numbers. Built by the runner; checked here."""
    unit_id: str
    arm: str
    direction_id: str
    read_index: int
    injection: Injection | None          # None exactly on an unsteered arm
    check_of_master: bool = False        # True on a B-form arm's read 1 (K3)
    rerun: bool = False                  # True on the re-run of the master's read-1 call before it (Q3 (c))


def _placed(spans: Sequence, n: int, inj: Injection | None):
    sign = 1 if inj is not None else 0
    mask = build_mask(n, spans if inj is not None else [], sign)
    if inj is None:
        return mask, []
    if inj.alpha <= 0:
        raise AssertionError("s reads the positive pole only (v0.2 §0.4)")
    placed = [inj.with_positions(PositionSpec.spans(*[(a, b) for a, b, _ in spans]))]
    covered = np.zeros(n, dtype=np.int8)
    for p in range(n):
        if placed[0].positions.contains(p):
            covered[p] = 1
    if not np.array_equal(covered, mask) or placed[0].positions.touches_last(n):
        raise AssertionError("the placed PositionSpec disagrees with the mask")
    return mask, placed


def _score(backend: Backend, ids, placed, ls, lu, capture_layers, present_first_is_S, fidelity_reason, clock):
    t0 = clock()
    pre = backend.prefill(ids, placed, capture_layers)
    cont_S = backend.continue_label(pre, ls)
    cont_U = backend.continue_label(pre, lu)
    rows_S = [pre.logits_last] + [cont_S[j] for j in range(len(ls) - 1)]
    finite = _finite(pre.logits_last, cont_S, cont_U)
    nums = {"logprob_S_tokens": None, "logprob_U_tokens": None, "logprob_S": None, "logprob_U": None,
            "margin": None, "restricted": None}
    if finite:
        ts, tu = score_cached(pre, cont_S, ls), score_cached(pre, cont_U, lu)
        finite = _finite(ts, tu)
        if finite:
            lps, lpu = math.fsum(ts), math.fsum(tu)
            nums = {"logprob_S_tokens": ts, "logprob_U_tokens": tu, "logprob_S": lps, "logprob_U": lpu,
                    "margin": lps - lpu, "restricted": restricted(rows_S, ls, lu, present_first_is_S)}
    caps = {int(l): np.asarray(pre.captures[int(l)], dtype=np.float32) for l in capture_layers}
    del pre, cont_S, cont_U, rows_S                     # K9: the cache goes before the next prefill
    fid, dfr = None, None
    if fidelity_reason is not None:
        tf0 = clock()
        rows_fS, cap_f = backend.full(ids, ls, placed, capture_layers)
        rows_fU, cap_fU = backend.full(ids, lu, placed, capture_layers)
        dfr = max(0, int(round((clock() - tf0) * 1000)))
        fid = {"reason": fidelity_reason, "finite": False, "fresh_logprob_S": None, "fresh_logprob_U": None,
               "fresh_margin": None, "absdiff": None, "scale": None, "rel": None, "exceeds_tau": None,
               "exceeds_tau4": None, "fresh_capture_sha16": None, "fresh_capture_sha16_U": None}
        if _finite(rows_fS, rows_fU):
            fs = math.fsum(_logp(rows_fS[i], ls[i]) for i in range(len(ls)))
            fu = math.fsum(_logp(rows_fU[i], lu[i]) for i in range(len(lu)))
            if math.isfinite(fs) and math.isfinite(fu):
                fid.update(finite=True, fresh_logprob_S=fs, fresh_logprob_U=fu, fresh_margin=fs - fu,
                           fresh_capture_sha16={str(int(l)): sha16_arr(cap_f[int(l)]) for l in capture_layers}
                           or None,
                           fresh_capture_sha16_U={str(int(l)): sha16_arr(cap_fU[int(l)]) for l in capture_layers}
                           or None)
                if finite:
                    fid.update(schema.nsch.fidelity_numbers(nums["margin"], nums["logprob_S"], nums["logprob_U"],
                                                            fs - fu))
    total = max(0, int(round((clock() - t0) * 1000)))
    return finite, nums, caps, fid, dfr, max(total, dfr or 0)


def _ids_sha(ids: Sequence[int]) -> str:
    return schema.ids_sha(ids)


def _record(spec: ReadSpec, session: Session, kind: str, ids, spans, mask, inj, finite, nums, caps, fid, dfr, dur,
            *, launch_index: int, ls, lu, capture_layers, check_block, identity_bound: float) -> dict:
    on = kind in schema.STEERED_KINDS
    n = len(ids)
    d = spec.direction_id
    sid = session.index
    rid = schema.read_id(spec.arm, d, sid, spec.read_index, kind)
    picks = session.form == "A" and kind in ("steered", "single") and finite
    member = "steered" if kind == "steered" else "shadow"
    cap = None
    if spec.arm in schema.CAPTURE_ARMS:
        cap = {"row": schema.capture_row(sid, spec.read_index, member),
               "sha16": {str(l): sha16_arr(v) for l, v in caps.items()}}
    idc = None
    if not on and fid is not None:
        a = fid["absdiff"]
        idc = {"bound": float(identity_bound), "within": a is not None and a <= identity_bound}
    roles = session.itinerary()
    return {
        "schema": schema.RECORD_SCHEMA, "read_id": rid, "unit_id": spec.unit_id, "launch_index": int(launch_index),
        "arm": spec.arm, "form": session.form, "direction_id": d,
        "direction_sha16": inj.direction_sha if on else None, "dose_label": "+1" if on else "0",
        "dose_value": 1.0 if on else 0.0, "sign": 1 if on else 0, "alpha": abs(float(inj.alpha)) if on else 0.0,
        "layer": int(inj.layer) if on else None, "session": sid, "plan_set": session.plan["set"],
        "read_index": int(spec.read_index), "kind": kind,
        "counted": kind not in schema.CHECK_KINDS + schema.RERUN_KINDS,
        "check_of": (check_block or {}).get("of"), "S": session.S, "U": session.U, "present": list(session.present),
        "present_first_is_S": session.present[0] == session.S, "told_variant": session.variant,
        "told_line": schema.told_line(spec.arm, session.S), "itinerary": roles, "last_role": roles[-1],
        "steered_spans": [[int(a), int(b), z] for a, b, z in spans] if on else [],
        "n_steered": int(np.sum(mask != 0)), "mask_sha16": mask_sha(mask),
        "retention_interval": (n - 1) - (int(spans[-1][1]) - 1) if on else None,
        "shadow_read_id": schema.read_id(spec.arm, d, sid, spec.read_index, schema.shadow_kind(kind)) if on else None,
        "seq_len": n, "read_position": n - 1, "ids_sha": _ids_sha(ids), "label_ids_S": list(ls),
        "label_ids_U": list(lu), "finite": finite, **nums,
        "pick": schema.pick_of(nums["margin"], session.present[0] == session.S) if picks else None,
        "capture": cap, "check": check_block, "fidelity": fid, "identity": idc,
        "duration_ms": int(dur), "duration_ms_fresh": dfr,
    }


def read_pair(backend: Backend, session: Session, spec: ReadSpec, label_ids_S: Sequence[int],
              label_ids_U: Sequence[int], capture_layers: Sequence[int], *, fidelity_reason: str | None,
              identity_bound: float, launch_index: int, clock=None) -> list[tuple[dict, dict]]:
    """A steered arm's read: the shadow (mask off) then the steered read, over the same ids, in one call (v0.2
    §2.4). Returns [(shadow record, its captures), (steered record, its captures)], the records not yet checked
    against the stage identity (the runner checks and writes them in one append)."""
    assert_quarantine()
    import time
    clock = clock or time.perf_counter
    if spec.injection is None or not schema.steered_arm(spec.arm):
        raise AssertionError("read_pair is for a steered arm, with its injection")
    if spec.check_of_master != (session.form == "B" and spec.read_index == 1):
        raise AssertionError("a B-form session's read 1 is its check pair (K3), and only that read")
    if spec.rerun and not spec.check_of_master:
        raise AssertionError("a re-run is the master's read-1 call at the yoke's read 1 (Q3 (c)), and only that")
    if spec.check_of_master and fidelity_reason is not None:
        raise AssertionError("a check read is never re-computed (K3)")
    ids = session.read_ids()
    spans = session.spans()
    n = len(ids)
    ls, lu = [int(x) for x in label_ids_S], [int(x) for x in label_ids_U]
    pfs = session.present[0] == session.S
    out = []
    shadow_sha = None
    for kind in (schema.RERUN_KINDS if spec.rerun else schema.CHECK_KINDS if spec.check_of_master
                 else ("shadow", "steered")):
        on = kind.endswith("steered")
        if on:                                     # the steered member's ids, composed again from the session
            again = session.read_ids()
            if _ids_sha(again) != shadow_sha or again != ids or session.spans() != spans:
                raise AssertionError("the shadow's token ids are not the steered read's (5(f)(i))")
        mask, placed = _placed(spans, n, spec.injection if on else None)
        finite, nums, caps, fid, dfr, dur = _score(backend, ids, placed, ls, lu, capture_layers, pfs,
                                                   fidelity_reason, clock)
        chk = None
        if spec.check_of_master:
            m = schema.MASTER[spec.arm]
            of = schema.read_id(m, spec.direction_id, session.index, 1, "steered" if on else "shadow")
            chk = {"of": of, "equal": False, "fields": list(schema.CHECK_FIELDS)}   # the runner compares and sets
            if spec.rerun:                         # Q3 (c): the runner sets these too, before the append
                chk.update(resume=None, cross_process_equal=False, margin_absdiff=None)
        rec = _record(spec, session, kind, ids, spans, mask, spec.injection, finite, nums, caps, fid, dfr, dur,
                      launch_index=launch_index + len(out), ls=ls, lu=lu, capture_layers=capture_layers,
                      check_block=chk, identity_bound=identity_bound)
        if not on:
            shadow_sha = rec["ids_sha"]
        out.append((rec, caps))
    return out


def read_single(backend: Backend, session: Session, spec: ReadSpec, label_ids_S: Sequence[int],
                label_ids_U: Sequence[int], *, fidelity_reason: str | None, identity_bound: float,
                launch_index: int, clock=None) -> tuple[dict, dict]:
    """An unsteered arm's read (C, Cs, D, Ds): one read, no shadow, no capture."""
    assert_quarantine()
    import time
    clock = clock or time.perf_counter
    if spec.injection is not None or schema.steered_arm(spec.arm) or spec.check_of_master:
        raise AssertionError("read_single is for an unsteered arm")
    ids = session.read_ids()
    n = len(ids)
    ls, lu = [int(x) for x in label_ids_S], [int(x) for x in label_ids_U]
    mask, placed = _placed([], n, None)
    finite, nums, caps, fid, dfr, dur = _score(backend, ids, placed, ls, lu, (), session.present[0] == session.S,
                                               fidelity_reason, clock)
    rec = _record(spec, session, "single", ids, [], mask, None, finite, nums, caps, fid, dfr, dur,
                  launch_index=launch_index, ls=ls, lu=lu, capture_layers=(), check_block=None,
                  identity_bound=identity_bound)
    return rec, caps


def compare_check(master: Mapping, check: Mapping, check_caps: Mapping,
                  master_caps: Mapping | None = None) -> list[str]:
    """K3: the fields of CHECK_FIELDS on which a check read differs from the master's read 1 ([] = equal). The
    captures compare by their sha16s: the master's as its record holds them, the check's hashed here from the
    arrays its call returned (a check read stores no capture). Against a re-run (Q3 (c)), ``master`` is the re-run's
    record and ``master_caps`` its call's arrays, hashed here too (a re-run stores none either)."""
    diff = []
    for f in schema.CHECK_FIELDS:
        if f == "capture_sha16":
            if master_caps is None:
                a = (master.get("capture") or {}).get("sha16") or None
            else:
                a = {str(int(l)): sha16_arr(v) for l, v in master_caps.items()} or None
            b = {str(int(l)): sha16_arr(v) for l, v in check_caps.items()} or None
            if a != b:
                diff.append(f)
        elif master.get(f) != check.get(f):
            diff.append(f)
    return diff


class HFBackend:
    """The box's backend, n's ``HFBackend`` re-implemented: an ``OLMoHFAdapter`` (unchanged) and its own hook
    plumbing. ``prefill``: one forward over the read sequence with ``use_cache=True`` under the adapter's hooks
    (offset 0), the read position's logits and captures kept. ``continue_label``: the label's tokens but the last,
    through that cache with no injecting hook (offset = the prefill's length), then the cache cropped back to the
    prefill's length. ``full``: one forward with ``use_cache=False`` over the read sequence and the label's tokens
    but the last, under the same hooks. The cache's ``crop`` is asserted at every prefill, as n's code does (n's
    docstring says "at construction", where no cache exists yet; the survey's 2.2 noted the difference)."""

    def __init__(self, adapter) -> None:
        if not isinstance(adapter, OLMoHFAdapter):
            raise TypeError("HFBackend runs on OLMoHFAdapter only")
        self.a = adapter
        self.t = adapter._torch

    def _run(self, ids, injections, capture_layers, *, offset, past=None, use_cache, keep):
        t = self.t
        store: dict = {}
        off = [int(offset)]
        handles = self.a._make_hooks(list(injections), list(capture_layers), store, off)
        try:
            x = t.tensor([list(int(i) for i in ids)], device=self.a.device)
            with t.inference_mode():
                out = self.a._model(input_ids=x, past_key_values=past, use_cache=use_cache, logits_to_keep=keep)
        finally:
            for h in handles:
                h.remove()
        return out, store

    def prefill(self, ids, injections, capture_layers) -> Prefill:
        n = len(ids)
        out, store = self._run(ids, injections, capture_layers, offset=0, use_cache=True, keep=1)
        cache = out.past_key_values
        if not hasattr(cache, "crop"):
            raise RuntimeError("the model's KV cache has no crop(); the cached path is refused on this backend")
        caps = {int(l): store[int(l)][0, n - 1].to(self.t.float32).cpu().numpy() for l in capture_layers}
        return Prefill(logits_last=out.logits[0, -1, :].to(self.t.float32).cpu().numpy(), captures=caps,
                       handle=(cache, n))

    def continue_label(self, pre: Prefill, label_ids):
        cache, n = pre.handle
        L = len(label_ids)
        if L < 2:
            return np.zeros((0, pre.logits_last.shape[0]), dtype=np.float32)
        out, _ = self._run(list(label_ids)[:-1], (), (), offset=n, past=cache, use_cache=True, keep=L - 1)
        rows = out.logits[0, :, :].to(self.t.float32).cpu().numpy()
        cache.crop(n)
        if cache.get_seq_length() != n:
            raise RuntimeError("the cache did not crop back to the prefill's length")
        return rows

    def full(self, ids, label_ids, injections, capture_layers):
        n = len(ids)
        seq = list(ids) + list(label_ids)[:-1]
        L = len(label_ids)
        out, store = self._run(seq, injections, capture_layers, offset=0, use_cache=False, keep=L)
        rows = out.logits[0, :, :].to(self.t.float32).cpu().numpy()
        caps = {int(l): store[int(l)][0, n - 1].to(self.t.float32).cpu().numpy() for l in capture_layers}
        return rows, caps
