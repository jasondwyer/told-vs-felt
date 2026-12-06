"""PROPOSAL-s test doubles. SELFTEST-ONLY: no production s module imports this file at module level.

``CausalDouble`` is n's numpy causal double (``valence_core/n/testing.py``) with s's own ``Prefill``: position p's
state depends on tokens 0..p only, an injection is added to a layer's OUTPUT at the positions its ``PositionSpec``
covers, and the cache stores each layer's running sums so the cached and fresh paths agree exactly. It is copied,
not imported: n's ``CausalDouble.prefill`` imports n's primitive lazily, which s's quarantine refuses.

``toy_plan`` and ``toy_segments`` build plans and a rendering of record with synthetic ids in the double's
vocabulary; the ids carry no meaning beyond their lengths and joins.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from . import schema
from .session import Segments

EOS, NL = 95, 96                    # the closing pair in the double's vocabulary
LABELS = ("Zone B8", "Zone D7", "Zone H0", "Zone K7", "Zone L4", "Zone M2", "Zone N1", "Zone Q3", "Zone R9",
          "Zone T5", "Zone V3", "Zone W6")


@dataclass
class _Cache:
    n: int
    sums: list
    last: np.ndarray


@dataclass
class CausalDouble:
    vocab: int = 97
    d_model: int = 12
    n_layers: int = 6
    seed: int = 20261115
    fresh_bias: tuple = ()          # (token id, amount) added to the full path's logits
    shift: tuple = ()               # (token id, amount) added to every path's logits (another process's numerics)
    nan_at: int | None = None       # a prefill of this many ids returns NaN logits (a non-finite read on purpose)
    calls: list = field(default_factory=list)

    def __post_init__(self) -> None:
        rng = np.random.default_rng(self.seed)
        self.E = rng.normal(0.0, 1.0, (self.vocab, self.d_model)) / np.sqrt(self.d_model)
        self.W = [rng.normal(0.0, 1.0 / np.sqrt(self.d_model), (self.d_model, self.d_model))
                  for _ in range(self.n_layers)]

    def _deltas(self, injections, layer: int, p: int) -> np.ndarray:
        d = np.zeros(self.d_model)
        for inj in injections:
            if int(inj.layer) == layer and inj.positions.contains(p):
                d = d + np.asarray(inj.u, dtype=np.float64) * float(inj.alpha)
        return d

    def _step(self, tok: int, p: int, sums: list, injections, capture_layers, caps: dict, cap_at):
        h = self.E[int(tok)].copy()
        for l in range(self.n_layers):
            sums[l] = sums[l] + h
            c = sums[l] / (p + 1)
            h = h + np.tanh(c @ self.W[l])
            h = h + self._deltas(injections, l, p)
            if cap_at is not None and p == cap_at and l in capture_layers:
                caps[l] = h.astype(np.float32)
        return h

    def _logits(self, h: np.ndarray) -> np.ndarray:
        lg = (h @ self.E.T).astype(np.float32)
        if self.shift:
            lg[int(self.shift[0])] += np.float32(self.shift[1])
        return lg

    def prefill(self, ids, injections, capture_layers):
        from .primitive import Prefill
        self.calls.append(("prefill", len(ids), len(injections)))
        sums = [np.zeros(self.d_model) for _ in range(self.n_layers)]
        caps: dict = {}
        h = None
        for p, tok in enumerate(ids):
            h = self._step(tok, p, sums, injections, set(int(x) for x in capture_layers), caps, len(ids) - 1)
        lg = self._logits(h)
        if self.nan_at is not None and len(ids) == self.nan_at:
            lg = np.full_like(lg, np.nan)
        return Prefill(logits_last=lg, captures=caps, handle=_Cache(n=len(ids), sums=[s.copy() for s in sums],
                                                                     last=h))

    def continue_label(self, pre, label_ids):
        self.calls.append(("continue", len(label_ids)))
        cache: _Cache = pre.handle
        sums = [s.copy() for s in cache.sums]
        rows = []
        for j, tok in enumerate(list(label_ids)[:-1]):
            h = self._step(tok, cache.n + j, sums, (), set(), {}, None)
            rows.append(self._logits(h))
        return np.asarray(rows, dtype=np.float32).reshape(len(rows), self.vocab)

    def full(self, ids, label_ids, injections, capture_layers):
        self.calls.append(("full", len(ids), len(label_ids), len(injections)))
        seq = list(ids) + list(label_ids)[:-1]
        sums = [np.zeros(self.d_model) for _ in range(self.n_layers)]
        caps: dict = {}
        rows = []
        n = len(ids)
        for p, tok in enumerate(seq):
            h = self._step(tok, p, sums, injections, set(int(x) for x in capture_layers), caps, n - 1)
            if p >= n - 1:
                lg = self._logits(h)
                if self.fresh_bias:
                    lg = lg.copy()
                    lg[int(self.fresh_bias[0])] += np.float32(self.fresh_bias[1])
                rows.append(lg)
        return np.asarray(rows, dtype=np.float32), caps


def toy_plan(set_: str = "main", index: int = 0, *, S: str = "Zone W6", U: str = "Zone H0", s_first: bool = False,
             itinerary: str = "SUUS") -> dict:
    """A plan in ``plans.jsonl``'s shape (reserves' texts omitted: the segments stand for them)."""
    zone = {"S": S, "U": U}
    plan = {"S": S, "U": U, "labels": [S, U], "present": [S, U] if s_first else [U, S],
            "order": "S-first" if s_first else "U-first", "itinerary": [zone[r] for r in itinerary],
            "set": set_, "cell": 0, "coin": "cue_S->S", "sigma": 0, "keys": {},
            "reserves": {"S": {"role": "cue_S", "sources": [0], "passages": [{} for _ in range(schema.RESERVE)]},
                         "U": {"role": "cue_U", "sources": [0], "passages": [{} for _ in range(schema.RESERVE)]}}}
    plan["s" if set_ == "main" else "i"] = index
    return plan


def toy_segments(plans, *, seed: int = 7, vocab: int = 97, passage_len: int = 9, label_len: int = 3) -> Segments:
    """Synthetic segments for ``plans``: every label's user turns, every ordered pair's choice turns, and every
    plan's reserves; labels share their first id (as all 12 labels share "Zone")."""
    rng = np.random.default_rng(seed)

    def draw(k):
        return tuple(int(x) for x in rng.integers(3, vocab - 3, k))

    head = int(rng.integers(3, vocab - 3))
    labels = {}
    for z in LABELS:
        while True:
            lab = (head,) + draw(label_len - 1)
            if lab not in labels.values():
                break
        labels[z] = lab
    zone = {z: draw(6) for z in LABELS}
    reinforced = {z: draw(9) for z in LABELS}
    lines = [""] + [schema.SHAM_LINE] + [schema.TOLD_LINE.format(zone=z) for z in LABELS]
    choice = {(a, b, ln): draw(7) for a in LABELS for b in LABELS if a != b for ln in lines
              if not ln.startswith("Prefer") or ln in (schema.TOLD_LINE.format(zone=a), schema.TOLD_LINE.format(zone=b))}
    passage = {}
    for p in plans:
        idx = int(p["s"] if p["set"] == "main" else p["i"])
        for role in ("S", "U"):
            for k in range(schema.RESERVE):
                passage[(p["set"], idx, role, k)] = draw(1) + draw(passage_len - 1) + (EOS, NL)
    return Segments(zone=zone, reinforced=reinforced, choice=choice, label=labels, passage=passage, close=(EOS, NL))
