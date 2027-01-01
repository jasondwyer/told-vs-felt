"""PROPOSAL-x v0.2 §3 -- the fidelity rule of x: s's (LOCK-s v1.1, L:150-216), with a row of x's own.

The arithmetic is s's module's, imported as it stands (``valence_core.s.fidelity``: the levels of 1/128 nat, the
comparison of a level with TAU x scale, rho-hat, the beta-binomial clusters, the exact tail). s's ``Rule.of`` reads
s's three groups and s's alpha and refuses x's rule, so ``rule_of`` builds the same frozen ``Rule`` from
``schema.FIDELITY_RULE``: one group, p0 and rho fitted on s's C and Cs trials alone, alpha 0.01/8 (v0.2 §3: 1,152
trials, seven tiles of 160 and a tail of 32, eight evaluations).

``fit_row`` re-derives the row by the lock's formulas: p0 = (k + 1)/(n + 2) on levels; rho the one-way ANOVA
intraclass correlation over the launch order's units (one session under one arm, nine trials), floored at 0, to four
decimals. Of the lock's three terms for rho only this one is left: with one group, "the units of all groups in one
table" are the same units, and the third is the random pair's.

A tile's cluster is a session (the lock's "one session, within one arm group"). A tile of 160 spans at most two arms
that follow each other in the run, and no session's trials under two arms fall in one tile (the self-test counts it).
"""
from __future__ import annotations

from fractions import Fraction
from typing import Mapping, Sequence

from ..s import fidelity as sfid
from . import schema

Rule = sfid.Rule
FidelityError = sfid.FidelityError


def rule_of(fr: Mapping) -> Rule:
    """x's rule, exact, from the identity's ``fidelity_rule`` (which the schema holds to ``FIDELITY_RULE``)."""
    if fr != schema.FIDELITY_RULE:
        raise FidelityError("not x's fidelity rule")
    row = fr["groups"][schema.FIDELITY_GROUP]
    p0 = sfid.p0_of(row["p0_count"] - 1, row["p0_n"] - 2)
    return Rule(fr["tolerance_unit"], None, sfid.lattice_num(fr["ceiling"]), Fraction(fr["alpha_exact"]),
                int(fr["tile"]), ((schema.FIDELITY_GROUP, p0, sfid.rho_e4_of(row["rho"])),))


def cluster_key(rec: Mapping) -> tuple:
    return (schema.FIDELITY_GROUP, int(rec["session"]))


def trial_above(finite: bool, fid: Mapping) -> bool:
    """A trial above TAU on its level; a non-finite trial counts in the tile and is above nothing."""
    return bool(finite) and bool(fid["finite"]) and fid["absdiff"] is not None and \
        sfid.level_rel_gt_tau(sfid.level_num(fid["absdiff"]), fid["scale"])


def fit_row(trials: Sequence[Mapping]) -> dict:
    """The row from trials (arm, session, finite, fidelity), by the lock's formulas: k above of n, p0's two integers,
    rho-hat to four decimals in ten-thousandths, the units."""
    units: dict = {}
    k = 0
    for t in trials:
        m = units.setdefault((t["arm"], int(t["session"])), [0, 0])
        m[0] += 1
        if trial_above(t["finite"], t["fidelity"]):
            m[1] += 1
            k += 1
    n = len(trials)
    return {"k": k, "n": n, "p0_count": k + 1, "p0_n": n + 2, "units": len(units),
            "rho_e4": sfid.rho_e4(sfid.rho_hat([tuple(u) for u in units.values()]))}


def tiles(trial_sessions: Sequence[int], tile: int = schema.TILE) -> list[dict]:
    """The evaluations of a run's trials in launch order: each tile's first and last trial and its cluster sizes."""
    out = []
    for a in range(0, len(trial_sessions), tile):
        part = list(trial_sessions[a:a + tile])
        sizes: dict = {}
        for s in part:
            key = (schema.FIDELITY_GROUP, int(s))
            sizes[key] = sizes.get(key, 0) + 1
        out.append({"first": a, "last": a + len(part) - 1, "sizes": sizes})
    return out


def planned_trials(fid_sample: Sequence[int]) -> list[tuple[str, int]]:
    """Every planned trial in launch order, (arm, session): the sampled sessions' nine reads under each arm."""
    inside = set(int(x) for x in fid_sample)
    return [(u["owner"], u["session"]) for u in schema.run_order() if not schema.is_branch(u["owner"])
            and u["session"] in inside for _ in schema.reads_of(u["owner"])]
