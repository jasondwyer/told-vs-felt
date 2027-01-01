"""PROPOSAL-x test doubles. SELFTEST-ONLY: no production x module imports this file at module level.

Two backends with the reader's three calls. ``CausalDouble`` is s's numpy causal double without its injections, its
averages weighted toward the latest tokens so that a line in the history moves later reads: position p's state depends
on tokens 0..p only, and the cache stores each layer's running sums, so the cached and fresh paths agree.
``HashDouble`` gives every distinct id sequence logits of its own, drawn from its hash: equal ids give equal numbers
and any pattern of picks turns up. Both take the same faults. ``toy_plans`` and ``toy_segments`` build plans and a
rendering with synthetic ids in the doubles' vocabulary.
"""
from __future__ import annotations

import zlib
from dataclasses import dataclass, field

import numpy as np

from . import schema
from .reader import Prefill
from .session import Segments

EOS, NL = 95, 96                    # the closing pair in the doubles' vocabulary
LABELS = ("Zone B8", "Zone D7", "Zone H0", "Zone K7", "Zone L4", "Zone M2", "Zone N1", "Zone Q3", "Zone R9",
          "Zone T5", "Zone V3", "Zone W6")


@dataclass
class Double:
    """The reader's three calls and the faults; a subclass gives ``_start`` and ``_rows``."""
    vocab: int = 97
    seed: int = 20261231
    fresh_bias: tuple = ()          # (token id, amount) added to the full path's logits
    shift: tuple = ()               # (token id, amount) added to every path's logits (another process's numerics)
    at: dict = field(default_factory=dict)   # prefill number (from 0) -> (token id, amount) or "nan", that read alone
    fresh_nan: tuple = ()           # prefill numbers whose fresh pair returns NaN logits
    prefills: int = 0
    calls: list = field(default_factory=list)

    def _shifted(self, lg: np.ndarray, *what) -> np.ndarray:
        lg = np.asarray(lg, dtype=np.float32).copy()
        for w in (self.shift,) + what:
            if w:
                lg[..., int(w[0])] += np.float32(w[1])
        return lg

    def prefill(self, ids):
        self.calls.append(("prefill", len(ids)))
        what = self.at.get(self.prefills)
        self.prefills += 1
        row, cache = self._start(list(ids))
        lg = self._shifted(row, () if what in (None, "nan") else what)
        return Prefill(logits_last=np.full_like(lg, np.nan) if what == "nan" else lg, handle=cache)

    def continue_label(self, pre, label_ids):
        self.calls.append(("continue", len(label_ids)))
        toks = list(label_ids)[:-1]
        if not toks:
            return np.zeros((0, self.vocab), dtype=np.float32)
        return self._shifted(self._rows(pre.handle, toks))

    def full(self, ids, label_ids):
        self.calls.append(("full", len(ids), len(label_ids)))
        row, cache = self._start(list(ids))
        toks = list(label_ids)[:-1]
        rows = np.concatenate([np.asarray(row)[None, :]] + ([self._rows(cache, toks)] if toks else []))
        lg = self._shifted(rows, self.fresh_bias)
        return np.full_like(lg, np.nan) if self.prefills - 1 in self.fresh_nan else lg


@dataclass
class CausalDouble(Double):
    d_model: int = 12
    n_layers: int = 3
    recency: float = 1.03           # a token's weight grows by this factor per position

    def __post_init__(self) -> None:
        rng = np.random.default_rng(self.seed)
        self.E = rng.normal(0.0, 1.0, (self.vocab, self.d_model)) / np.sqrt(self.d_model)
        self.W = [rng.normal(0.0, 1.0 / np.sqrt(self.d_model), (self.d_model, self.d_model))
                  for _ in range(self.n_layers)]

    def _states(self, ids, sums: list, start: int) -> np.ndarray:
        """The states at every position of ``ids``, which begin at absolute position ``start``; ``sums`` moves on."""
        h = self.E[np.asarray(ids, dtype=int)].copy()
        w = self.recency ** np.arange(start, start + len(ids), dtype=np.float64)[:, None]
        total = (self.recency * w - 1.0) / (self.recency - 1.0)
        for l in range(self.n_layers):
            c = np.add.accumulate(np.concatenate([sums[l][None, :], w * h]), axis=0)[1:]
            sums[l] = c[-1]
            h = h + np.tanh((c / total) @ self.W[l])
        return h

    def _logits(self, h: np.ndarray) -> np.ndarray:
        return np.array([row @ self.E.T for row in h], dtype=np.float32)

    def _start(self, ids):
        sums = [np.zeros(self.d_model) for _ in range(self.n_layers)]
        return self._logits(self._states(ids, sums, 0)[-1:])[0], (len(ids), sums)

    def _rows(self, cache, toks):
        n, sums = cache
        return self._logits(self._states(toks, [x.copy() for x in sums], n))


@dataclass
class HashDouble(Double):
    def _row(self, ids) -> np.ndarray:
        h = zlib.crc32(np.asarray(ids, dtype="<i4").tobytes())
        return np.random.default_rng([self.seed, h]).normal(0.0, 1.0, self.vocab).astype(np.float32)

    def _start(self, ids):
        return self._row(ids), list(ids)

    def _rows(self, cache, toks):
        return np.stack([self._row(cache + toks[:j + 1]) for j in range(len(toks))])


def toy_plan(s: int, *, S: str = "Zone W6", U: str = "Zone H0", s_first: bool = False,
             itinerary: str = "SUUS") -> dict:
    """A plan in ``plans.jsonl``'s shape (reserves' texts omitted: the segments stand for them)."""
    zone = {"S": S, "U": U}
    return {"S": S, "U": U, "labels": [S, U], "present": [S, U] if s_first else [U, S],
            "order": "S-first" if s_first else "U-first", "itinerary": [zone[r] for r in itinerary], "set": "main",
            "cell": 0, "coin": "cue_S->S", "sigma": s % schema.N_SOURCES, "keys": {}, "s": s,
            "reserves": {r: {"role": f"cue_{r}", "sources": [s % schema.N_SOURCES],
                             "passages": [{} for _ in range(schema.RESERVE)]} for r in ("S", "U")}}


def toy_plans(sessions) -> dict:
    """Plans that vary the labels, the presentation and the itinerary with the session."""
    its = ("SUUS", "USSU", "SUSU", "USUS")
    out = {}
    for s in sessions:
        S, U = LABELS[s % 12], LABELS[(s * 5 + 7) % 12]
        if S == U:
            U = LABELS[(s * 5 + 8) % 12]
        out[s] = toy_plan(s, S=S, U=U, s_first=bool(s % 2), itinerary=its[s % 4])
    return out


def toy_segments(sessions, *, seed: int = 7, vocab: int = 97, passage_len: int = 7, label_len: int = 3) -> Segments:
    """Synthetic segments: every label's plain and lined turns, every ordered pair's choice turn, every session's
    reserves; the labels share their first id (as all 12 labels share "Zone"), and each lined turn is its plain turn
    behind a line of two ids."""
    rng = np.random.default_rng(seed)

    def draw(k):
        return tuple(int(x) for x in rng.integers(3, vocab - 3, k))

    head, labels = int(rng.integers(3, vocab - 3)), {}
    for z in LABELS:
        while True:
            lab = (head,) + draw(label_len - 1)
            if lab not in labels.values():
                break
        labels[z] = lab
    zone = {z: draw(4) for z in LABELS}
    forms = {"C1": (1, 0), "C0": (2, 0), "C10": (0, 1)}
    lined = {f: {z: forms[f] + zone[z] for z in LABELS} for f in schema.LINES}
    choice = {(a, b): draw(5) for a in LABELS for b in LABELS if a != b}
    passage = {(s, r, k): draw(passage_len) + (EOS, NL) for s in sessions for r in ("S", "U")
               for k in range(schema.RESERVE)}
    return Segments(zone=zone, lined=lined, choice=choice, label=labels, passage=passage, close=(EOS, NL))


def toy_units(sessions, owners=schema.RUN_OWNERS) -> list[dict]:
    """A small stage's units in the run's order."""
    out = []
    for o in owners:
        for s in sessions:
            out.append({"unit_index": len(out), "unit_id": schema.unit_id(o, s), "owner": o, "session": s})
    return out


class Clock:
    """A clock that advances a set step at every look, so that durations are the same in every run."""

    def __init__(self, step: float = 0.001) -> None:
        self.t, self.step = 0.0, step

    def __call__(self) -> float:
        self.t += self.step
        return self.t
