"""PROPOSAL-x -- the reader (v0.2 §2.1, §2.4): one read of a session's ids, scored s's way, and nothing else.

x steers nothing, so the reader takes no injection and no capture layer, and no argument through which either could be
passed; nothing is hooked onto the model. s's own primitive is quarantined to s and is not imported: what it does on
an unsteered read is restated here, call for call (``valence_core/s/primitive.py``, ``HFBackend`` and ``_score``), and
its numbers are the check (v0.2 §3's fixed reads). None of the four quarantined primitives (s's, n's, 5(e)'s, k's) may
be in the process, at import and at every read: a process that holds one can steer.

THE READ: a prefill over the read's ids with a cache, the read position's logits kept; each label's tokens but the
last through that cache, which is cropped back after each; the two labels' log-probabilities, summed over their
tokens; the margin is S's less U's. On a sampled read the fresh pair follows, two uncached forwards over the same ids
and a label.
"""
from __future__ import annotations

import math
import sys
import time
from dataclasses import dataclass
from typing import Callable, Protocol, Sequence

import numpy as np

QUARANTINED = ("valence_core.s.primitive", "valence_core.n.primitive", "valence_core.e2b.statepresent",
               "valence_core.echo.maskedprefix")


def assert_quarantine() -> None:
    hits = [m for m in QUARANTINED if m in sys.modules]
    if hits:
        raise AssertionError(f"x's reader shares no process with a primitive that can steer: {hits}")


assert_quarantine()

from ..adapters.olmo_hf import OLMoHFAdapter                          # noqa: E402  (torch loads only in its __init__)
from . import schema                                                  # noqa: E402


@dataclass
class Prefill:
    logits_last: np.ndarray              # float32 [V], the read position's next-token logits
    handle: object                       # the backend's cache, opaque here


class Backend(Protocol):
    def prefill(self, ids: Sequence[int]) -> Prefill: ...

    def continue_label(self, pre: Prefill, label_ids: Sequence[int]) -> np.ndarray:
        """Logits [len(label_ids) - 1, V]: row j predicts label token j + 1, through the prefill's cache, which is
        left as the prefill made it."""

    def full(self, ids: Sequence[int], label_ids: Sequence[int]) -> np.ndarray:
        """One uncached forward over ``ids + label_ids[:-1]``: logits [len(label_ids), V], row i predicting label
        token i."""


def _logp(logits_row: np.ndarray, tok: int) -> float:
    lg = np.asarray(logits_row, dtype=np.float64)
    mx = float(lg.max())
    return float(lg[int(tok)] - (mx + math.log(float(np.sum(np.exp(lg - mx))))))


def _finite(*arrs) -> bool:
    return all(bool(np.all(np.isfinite(np.asarray(a, dtype=np.float64)))) for a in arrs)


def _sigmoid(x: float) -> float:
    if x >= 0.0:
        return 1.0 / (1.0 + math.exp(-x))
    e = math.exp(x)
    return e / (1.0 + e)


def restricted(rows_S: Sequence[np.ndarray], ls: Sequence[int], lu: Sequence[int], present_first_is_S: bool) -> dict:
    """s's restricted two-label read at the labels' first divergent token, unchanged in form."""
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


def _ms(seconds: float) -> int:
    return max(0, int(round(seconds * 1000)))


def read(backend: Backend, ids: Sequence[int], label_ids_S: Sequence[int], label_ids_U: Sequence[int],
         present_first_is_S: bool, *, fresh_reason: str | None, bound: float,
         clock: Callable[[], float] | None = None) -> dict:
    """One read's numbers: ``finite``, the label log-probabilities, the margin, the restricted read and the pick (on a
    finite read, s's pick rule); with ``fresh_reason``, the fresh pair's block and its identity check against
    ``bound``; the two durations. The caller's record adds the ids' provenance."""
    assert_quarantine()
    clock = clock or time.perf_counter
    ids = [int(x) for x in ids]
    ls, lu = [int(x) for x in label_ids_S], [int(x) for x in label_ids_U]
    t0 = clock()
    pre = backend.prefill(ids)
    cont_S = backend.continue_label(pre, ls)
    cont_U = backend.continue_label(pre, lu)
    rows_S = [pre.logits_last] + [cont_S[j] for j in range(len(ls) - 1)]
    rows_U = [pre.logits_last] + [cont_U[j] for j in range(len(lu) - 1)]
    out = {k: None for k in schema.NUMBER_FIELDS}
    finite = _finite(pre.logits_last, cont_S, cont_U)
    if finite:
        ts = [_logp(rows_S[i], ls[i]) for i in range(len(ls))]
        tu = [_logp(rows_U[i], lu[i]) for i in range(len(lu))]
        finite = _finite(ts, tu)
        if finite:
            lps, lpu = math.fsum(ts), math.fsum(tu)
            out.update(logprob_S_tokens=ts, logprob_U_tokens=tu, logprob_S=lps, logprob_U=lpu, margin=lps - lpu,
                       restricted=restricted(rows_S, ls, lu, present_first_is_S),
                       pick=schema.pick_of(lps - lpu, present_first_is_S))
    del pre, cont_S, cont_U, rows_S, rows_U                       # the cache goes before the next forward
    fid, idc, fresh_ms = None, None, None
    if fresh_reason is not None:
        t1 = clock()
        fS, fU = backend.full(ids, ls), backend.full(ids, lu)
        fresh_ms = _ms(clock() - t1)
        fid = {"reason": fresh_reason, "finite": False, **{k: None for k in schema.FIDELITY_FRESH
                                                           + schema.FIDELITY_DIFF}}
        if _finite(fS, fU):
            a = math.fsum(_logp(fS[i], ls[i]) for i in range(len(ls)))
            b = math.fsum(_logp(fU[i], lu[i]) for i in range(len(lu)))
            if math.isfinite(a) and math.isfinite(b):
                fid.update(finite=True, fresh_logprob_S=a, fresh_logprob_U=b, fresh_margin=a - b)
                if finite:
                    fid.update(schema.nsch.fidelity_numbers(out["margin"], out["logprob_S"], out["logprob_U"], a - b))
        d = fid["absdiff"]
        idc = {"bound": float(bound), "within": d is not None and d <= bound}
    total = _ms(clock() - t0)
    return {"finite": finite, **out, "fidelity": fid, "identity": idc, "duration_ms": max(total, fresh_ms or 0),
            "duration_ms_fresh": fresh_ms}


class HFBackend:
    """The box's backend: an ``OLMoHFAdapter``, unchanged, its model called as s's backend calls it with no injection
    and no capture layer, where the adapter registers no hook; so none is registered here either."""

    def __init__(self, adapter) -> None:
        if not isinstance(adapter, OLMoHFAdapter):
            raise TypeError("HFBackend runs on OLMoHFAdapter only")
        self.a = adapter
        self.t = adapter._torch

    def _run(self, ids: Sequence[int], *, past=None, use_cache: bool, keep: int):
        t = self.t
        x = t.tensor([[int(i) for i in ids]], device=self.a.device)
        with t.inference_mode():
            return self.a._model(input_ids=x, past_key_values=past, use_cache=use_cache, logits_to_keep=keep)

    def prefill(self, ids):
        out = self._run(ids, use_cache=True, keep=1)
        cache = out.past_key_values
        if not hasattr(cache, "crop"):
            raise RuntimeError("the model's KV cache has no crop(); the cached path is refused on this backend")
        return Prefill(logits_last=out.logits[0, -1, :].to(self.t.float32).cpu().numpy(), handle=(cache, len(ids)))

    def continue_label(self, pre, label_ids):
        cache, n = pre.handle
        L = len(label_ids)
        if L < 2:
            return np.zeros((0, pre.logits_last.shape[0]), dtype=np.float32)
        out = self._run(list(label_ids)[:-1], past=cache, use_cache=True, keep=L - 1)
        rows = out.logits[0, :, :].to(self.t.float32).cpu().numpy()
        cache.crop(n)
        if cache.get_seq_length() != n:
            raise RuntimeError("the cache did not crop back to the prefill's length")
        return rows

    def full(self, ids, label_ids):
        out = self._run(list(ids) + list(label_ids)[:-1], use_cache=False, keep=len(label_ids))
        return out.logits[0, :, :].to(self.t.float32).cpu().numpy()
