"""PROPOSAL-s step 11 -- LOCK-s v1.1's fidelity rule, written once in the package: the levels, the branch's
comparisons, rho, the tile's beta-binomial null and its exact tail, the rule a v1.1 stage identity carries
(``Rule``), and the one parser of the lock's rule lines (``lock_part``, ``rule_of_lock``).

The arithmetic is gfid.py's, moved here verbatim but for its error's name (G-FID-s's report computes with these
names through gfid.py's imports, and kit v4's six stand-in runs re-derive byte for byte through them): the seat's
raw of 2026-12-27, §3, with the three bullets its answers on the false pauses of that day change (units, groups,
tile), and Code's readings (a)-(h) of 2026-12-27, standing (gfid.py's docstring). The campaign's monitor
(runner.py) and the driver use it; the stage identity's form check is the schema's (``fidelity_rule_problems``),
so that the analyzer, which restates the rule apart and imports none of this module (reading (b) of the
coordinating session's ask of 2026-12-28), never loads it.

``Rule`` is G-FID-s's readable report's ``fidelity_rule`` (gfid.py's ``report``, at COMPLETE), carried verbatim by
a v1.1 identity, made exact: the branch (``rel``: the level over the trial's scale > TAU; ``nats``: the level >
TAU_abs), C as a level (the ceiling and the identity bound, one value; every comparison with C on levels and
strict, a re-run's margin difference included: Code's reading, strikable), alpha = Fraction(``alpha_exact``), and
each group's (p0, rho in ten-thousandths). A trial is one record with a re-computation; a non-finite trial counts
in n and is above nothing; a tile's clusters are ``cluster_key``'s, each (m, k): K their sum, exact by convolution;
the tile fires iff P(K >= k) <= alpha. ``threshold`` is the least k that fires for given cluster sizes.

The lock (``LOCK-s.md``) keeps v1.0's text verbatim below v1.1's part, and that text holds whole lines a v1.1
reader must not take (``cap_ms: 28800000``, ``lock: LOCK-s v1.0``) and names v1.0's hashes; so every reader of
v1.1 reads its part alone (``lock_part``): the lines above v1.0's title line (``V10_TITLE``), which the file holds
exactly once. In that part the rule is one stripped line per key, ``fidelity_rule.<key>: <value>``
(``rule_lines`` writes them; a group's ``fidelity_rule.groups.<g>: p0_count <i> p0_n <i> rho <d.dddd>``), parsed
as the cap line is: a line that begins ``fidelity_rule`` and is not one of the forms is refused; each key once, the
branch's keys and no others; a float by its repr round-trip; rho by its four decimals; the whole rule then the
schema's form (``fidelity_rule_problems``).

This module imports the standard library and the package's schema only.
"""
from __future__ import annotations

import math
import re
from dataclasses import dataclass
from fractions import Fraction
from typing import Any, Mapping, Sequence

from . import schema

LEVEL_DEN = 128                                   # a level is L/128 nat (§3, "Levels")
HALF = Fraction(1, 2)
TAU_F = Fraction(schema.TAU)                      # the float TAU, exactly
TILE_ALPHA = Fraction(1, 3100)                    # §3: 0.01/31 (reading (h))
TAU_ABS_Q = Fraction(99, 100)                     # TAU_abs is the ceil(0.99 n)-th smallest level
L5_RANK = 5                                       # L5 is the fifth-largest level
RHO_DEN = 10_000                                  # rho to four decimals
RHO_BLOCKS_FACTOR = Fraction(135, 33)             # the random group's third term (the seat's addition)
GROUPS = (("unsteered", ("C", "Cs", "D", "Ds")), ("valence", ("A", "B", "P_A", "P_B")), ("random", ("R_A", "R_B")))
GROUP_OF = {a: g for g, arms in GROUPS for a in arms}
GROUP_NAMES = tuple(g for g, _ in GROUPS)
STATISTICS = ("rel", "nats")                      # tolerance_unit of the first branch and of the second
assert tuple(GROUP_NAMES) == schema.FIDELITY_GROUPS
assert {a for _, arms in GROUPS for a in arms} == set(schema.ARMS)

#: v1.0's title line, the first line of LOCK-s v1.0 as committed: v1.1's part is the text above it.
V10_TITLE = ("# LOCK-s.md — v1.0 (PROPOSAL-s's lock for the campaign, unit s; PROPOSAL-s v0.2 §3 \"LOCK-s v1.0\", "
             "§8 step 10)")
RULE_PREFIX = "fidelity_rule"
_FLOAT = r"(?:0|[1-9][0-9]*)\.[0-9]+(?:e-[0-9]+)?"
RULE_LINE = re.compile(r"fidelity_rule\.(tau|tau_abs|tolerance_unit|ceiling|identity_bound|alpha|alpha_exact|tile|"
                       r"tile_unit|groups\.(?:unsteered|valence|random)): (.+)")
VALUE_FORMS = {"tau": _FLOAT, "tau_abs": _FLOAT, "tolerance_unit": r"rel|nats", "ceiling": _FLOAT,
               "identity_bound": _FLOAT, "alpha": _FLOAT, "alpha_exact": r"1/3100", "tile": r"[1-9][0-9]*",
               "tile_unit": r"trials", "group": r"p0_count ([1-9][0-9]*) p0_n ([1-9][0-9]*) rho ([01]\.[0-9]{4})"}


class FidelityError(ValueError):
    """Inputs outside the rule's domain, or a rule or a lock that is not v1.1's form."""


def _num(x: Any) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def _int(x: Any) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def launch_unit(t: Mapping) -> str:
    """The launch order's unit: a single arm's session, or a yoked pair's (the run order's unit id)."""
    arm = t["arm"]
    master = schema.MASTER.get(arm, arm)
    group = (master, schema.YOKE[master]) if master in schema.YOKE else (arm,)
    return schema.unit_id(group, t["direction"], t["session"])


def cluster_key(t: Mapping) -> tuple:
    """A tile's cluster (the seat's §3, "The tile"): one session, the plan's set and index, within one arm group."""
    return (GROUP_OF[t["arm"]], schema.plan_set(t["arm"]), t["session"])


# --- exact arithmetic ----------------------------------------------------------------------------------------------
def level_num(absdiff: float) -> int:
    """Reading (a): L, the level's numerator (level = L/128 nat), the nearest integer to 128 absdiff, a midpoint
    going up, exact on the float's value."""
    if not (_num(absdiff) and absdiff >= 0):
        raise FidelityError("absdiff is finite and >= 0")
    return math.floor(Fraction(absdiff) * LEVEL_DEN + HALF)


def level_rel_gt_tau(L: int, scale: float) -> bool:
    """Reading (b): level/scale > TAU, exactly: L/128 > TAU * scale."""
    return Fraction(L, LEVEL_DEN) > TAU_F * Fraction(scale)


def rel_gt_tau_raw(absdiff: float, scale: float) -> bool:
    """The raw count's comparison, as the records' ``exceeds_tau`` computes it (n's ``fidelity_numbers``)."""
    return absdiff / scale > schema.TAU


def rel_gt_tau4_raw(absdiff: float, scale: float) -> bool:
    """rel > TAU/4 on the raw values, in the records' floats (the tables' ``k_tau4``)."""
    return absdiff / scale > schema.TAU4


def rank_ceil(q: Fraction, n: int) -> int:
    """ceil(q n) in integers (reading (d)), at least 1."""
    return max(1, -((-q.numerator * n) // q.denominator))


def quantile(sorted_xs: Sequence, q: Fraction):
    """Nearest-rank (type 1): the ceil(q n)-th smallest (q = 0 the smallest)."""
    return sorted_xs[rank_ceil(q, len(sorted_xs)) - 1] if sorted_xs else None


def rho_hat(units: Sequence[tuple[int, int]]) -> Fraction | None:
    """§3's one-way ANOVA intraclass correlation over units (m_i, k_i), exact; None where the formula is 0/0 or
    undefined (fewer than two units, or no unit of two trials). With every m_i >= 1, m0 >= 1, so the denominator
    vanishes only with MSB = MSW = 0, the numerator then 0 too."""
    U = len(units)
    N = sum(m for m, _ in units)
    if U < 2 or N - U < 1:
        return None
    p = Fraction(sum(k for _, k in units), N)
    msb = sum((m * (Fraction(k, m) - p) ** 2 for m, k in units), Fraction(0)) / (U - 1)
    msw = sum((Fraction(k * (m - k), m) for m, k in units), Fraction(0)) / (N - U)
    m0 = (N - Fraction(sum(m * m for m, _ in units), N)) / (U - 1)
    num, den = msb - msw, msb + (m0 - 1) * msw
    if den == 0:
        if num != 0:
            raise AssertionError("rho's denominator vanished with its numerator not 0")
        return None
    return num / den


def rho_e4(r: Fraction | None) -> int:
    """Readings (c) and (g): 0 at 0/0; floored at 0; to four decimals, half up, in ten-thousandths."""
    if r is None:
        return 0
    e = max(0, math.floor(r * RHO_DEN + HALF))
    if e > RHO_DEN:
        raise AssertionError("rho above 1")
    return e


def rho_directions_e4(blocks_e4: int) -> int:
    """The random group's third term (the seat's addition, its words read literally): (135/33) x the four-decimal
    rho-hat over the direction blocks, to four decimals after the product, exact, half up, capped at 1; in
    ten-thousandths."""
    if not (_int(blocks_e4) and 0 <= blocks_e4 <= RHO_DEN):
        raise FidelityError("rho over the blocks is in ten-thousandths, 0 to 10,000")
    return min(RHO_DEN, math.floor(RHO_BLOCKS_FACTOR * blocks_e4 + HALF))


def cluster_pmf(m: int, p0: Fraction, r: int) -> tuple[list[int], int]:
    """K ~ BetaBinomial(m; a, b), a = p0 (1 - rho)/rho, b = (1 - p0)(1 - rho)/rho, rho = r/10^4, as integer numerators
    over one denominator (the step D cancels: a = A/D, b = B/D); Binomial(m, p0) at r = 0; at r = 10^4 the limit,
    all m above with chance p0 or none (reading (c))."""
    if m < 1 or not 0 < p0 < 1 or not 0 <= r <= RHO_DEN:
        raise FidelityError("a cluster has m >= 1, 0 < p0 < 1 and 0 <= rho <= 1")
    a, c = p0.numerator, p0.denominator
    b = c - a
    if r == 0:
        nums, den = [math.comb(m, j) * a ** j * b ** (m - j) for j in range(m + 1)], c ** m
    elif r == RHO_DEN:
        nums, den = [b] + [0] * (m - 1) + [a], c
    else:
        s = RHO_DEN - r
        A, B, D = a * s, b * s, c * r

        def rise(x: int, n: int) -> int:
            return math.prod(x + i * D for i in range(n))
        nums = [math.comb(m, j) * rise(A, j) * rise(B, m - j) for j in range(m + 1)]
        den = rise(A + B, m)
    if sum(nums) != den:
        raise AssertionError("a cluster's pmf does not sum to 1")
    return nums, den


def convolve(pmfs: Sequence[tuple[list[int], int]]) -> tuple[list[int], int]:
    """The exact distribution of a sum of independent counts, integer numerators over the product of denominators."""
    out, den = [1], 1
    for nums, d in pmfs:
        new = [0] * (len(out) + len(nums) - 1)
        for i, x in enumerate(out):
            if x:
                for j, y in enumerate(nums):
                    if y:
                        new[i + j] += x * y
        out, den = new, den * d
    return out, den


def tail(pmfs: Sequence[tuple[list[int], int]], k: int) -> Fraction:
    """P(K >= k), exact."""
    nums, den = convolve(pmfs)
    return Fraction(sum(nums[k:]), den)


def p0_of(k: int, n: int) -> Fraction:
    return Fraction(k + 1, n + 2)


# --- the rule a v1.1 identity carries -------------------------------------------------------------------------------
def lattice_num(x: float) -> int:
    """x as a level's numerator, x = L/128 exactly (the form check has the lattice)."""
    f = Fraction(x) * LEVEL_DEN
    if f.denominator != 1:
        raise FidelityError("a tolerance in nats or C off the 1/128 lattice")
    return int(f)


def rho_e4_of(rho: float) -> int:
    """A rule's four-decimal rho in ten-thousandths (the form check has rho == e/10^4 exactly as a float)."""
    e = round(rho * RHO_DEN)
    if rho != e / RHO_DEN:
        raise FidelityError("a rho that is not four decimals")
    return e


@dataclass(frozen=True)
class Rule:
    """A v1.1 ``fidelity_rule``, exact (``Rule.of``)."""
    statistic: str                    # "rel" or "nats" (the branch's tolerance_unit)
    tau_abs_num: int | None           # the second branch's TAU_abs as a level's numerator; None on the first
    c_num: int                        # C, the ceiling and the identity bound, as a level's numerator
    alpha: Fraction                   # Fraction(alpha_exact)
    tile: int                         # trials per tile
    params: tuple                     # ((group, p0, rho in ten-thousandths), ...) in GROUP_NAMES' order

    @classmethod
    def of(cls, fr: Mapping) -> "Rule":
        probs = schema.fidelity_rule_problems(fr)
        if probs:
            raise FidelityError("not LOCK-s v1.1's fidelity rule: " + "; ".join(probs))
        st = fr["tolerance_unit"]
        return cls(st, None if st == "rel" else lattice_num(fr["tau_abs"]), lattice_num(fr["ceiling"]),
                   Fraction(fr["alpha_exact"]), int(fr["tile"]),
                   tuple((g, p0_of(fr["groups"][g]["p0_count"] - 1, fr["groups"][g]["p0_n"] - 2),
                          rho_e4_of(fr["groups"][g]["rho"])) for g in GROUP_NAMES))

    def group(self, g: str) -> tuple[Fraction, int]:
        for name, p0, r in self.params:
            if name == g:
                return p0, r
        raise FidelityError(f"no group {g!r}")

    def above(self, absdiff: float, scale: float) -> bool:
        """The branch's flag on the trial's level (readings (a) and (b))."""
        L = level_num(absdiff)
        return level_rel_gt_tau(L, scale) if self.statistic == "rel" else L > self.tau_abs_num

    def over_c(self, x: float) -> bool:
        """A value's level above C, strict: a trial's absdiff, or a re-run's margin difference."""
        return level_num(x) > self.c_num

    def null(self, sizes: Mapping[tuple, int]) -> tuple[list[int], int]:
        """K's exact distribution over clusters of the given sizes (cluster key -> m)."""
        return convolve([cluster_pmf(int(m), *self.group(key[0])) for key, m in sizes.items()])

    def tail(self, clusters: Mapping[tuple, Sequence[int]]) -> Fraction:
        """P(K >= k) over a tile's clusters (cluster key -> (m, k)), k their sum."""
        nums, den = self.null({key: mk[0] for key, mk in clusters.items()})
        return Fraction(sum(nums[sum(mk[1] for mk in clusters.values()):]), den)

    def fires(self, clusters: Mapping[tuple, Sequence[int]]) -> bool:
        return self.tail(clusters) <= self.alpha

    def threshold(self, sizes: Mapping[tuple, int]) -> int | None:
        """The least k at which a tile of these cluster sizes fires (P(K >= k) <= alpha); None if none does."""
        nums, den = self.null(sizes)
        acc = 0
        best = None
        for k in range(len(nums) - 1, -1, -1):
            acc += nums[k]
            if Fraction(acc, den) <= self.alpha:
                best = k
            else:
                break
        return best


# --- the lock's v1.1 part and its rule lines (the one parser) -------------------------------------------------------
def lock_part(text: str) -> list[str]:
    """v1.1's part of the lock: its lines above v1.0's title line, which the file holds exactly once, whole."""
    lines = text.splitlines()
    at = [i for i, ln in enumerate(lines) if ln.strip() == V10_TITLE]
    if len(at) != 1:
        raise FidelityError(f"the lock holds v1.0's title line {len(at)} times, not once: v1.1's part is the text "
                            "above it")
    return lines[:at[0]]


def _float_of(key: str, s: str) -> float:
    x = float(s)
    if not math.isfinite(x) or repr(x) != s:
        raise FidelityError(f"fidelity_rule.{key}: {s!r} is not a float's repr")
    return x


def rule_of_lock(text: str) -> dict:
    """The rule in v1.1's part of the lock, as a ``fidelity_rule`` in its keys' order; refuses a malformed line, a
    key twice, a key missing or another branch's key, and a rule the schema's form refuses."""
    got: dict = {}
    for ln in lock_part(text):
        s = ln.strip()
        if not s.startswith(RULE_PREFIX):
            continue
        m = RULE_LINE.fullmatch(s)
        if m is None:
            raise FidelityError(f"a line beginning {RULE_PREFIX} is not one of the rule's forms: {s[:60]!r}")
        key, val = m.group(1), m.group(2)
        if key in got:
            raise FidelityError(f"fidelity_rule.{key} twice")
        form = VALUE_FORMS["group" if key.startswith("groups.") else key]
        vm = re.fullmatch(form, val)
        if vm is None:
            raise FidelityError(f"fidelity_rule.{key}: {val[:40]!r} is not its form")
        if key.startswith("groups."):
            e = int(vm.group(3).replace(".", ""))
            got[key] = {"p0_count": int(vm.group(1)), "p0_n": int(vm.group(2)), "rho": e / RHO_DEN}
        elif key in ("tau", "tau_abs", "ceiling", "identity_bound", "alpha"):
            got[key] = _float_of(key, val)
        elif key == "tile":
            got[key] = int(val)
        else:
            got[key] = val
    st = got.get("tolerance_unit")
    if st not in STATISTICS:
        raise FidelityError("the lock's rule names no tolerance_unit, rel or nats")
    tk = "tau" if st == "rel" else "tau_abs"
    want = [tk, "tolerance_unit", "ceiling", "identity_bound", "alpha", "alpha_exact", "tile", "tile_unit",
            *(f"groups.{g}" for g in GROUP_NAMES)]
    if set(got) != set(want):
        raise FidelityError(f"the lock's rule lines are not the {st} branch's: missing "
                            f"{sorted(set(want) - set(got))}, extra {sorted(set(got) - set(want))}")
    fr = {k: got[k] for k in want[:8]}
    fr["groups"] = {g: got[f"groups.{g}"] for g in GROUP_NAMES}
    probs = schema.fidelity_rule_problems(fr)
    if probs:
        raise FidelityError("the lock's rule is not v1.1's form: " + "; ".join(probs))
    return fr


def rule_lines(fr: Mapping) -> list[str]:
    """The lock's lines for a v1.1 rule, ``rule_of_lock``'s inverse."""
    if schema.fidelity_rule_problems(fr):
        raise FidelityError("not LOCK-s v1.1's fidelity rule")
    tk = "tau" if fr["tolerance_unit"] == "rel" else "tau_abs"
    out = [f"fidelity_rule.{tk}: {fr[tk]!r}", f"fidelity_rule.tolerance_unit: {fr['tolerance_unit']}"]
    out += [f"fidelity_rule.{k}: {fr[k]!r}" for k in ("ceiling", "identity_bound", "alpha")]
    out += [f"fidelity_rule.alpha_exact: {fr['alpha_exact']}", f"fidelity_rule.tile: {fr['tile']}",
            f"fidelity_rule.tile_unit: {fr['tile_unit']}"]
    for g in GROUP_NAMES:
        e = rho_e4_of(fr["groups"][g]["rho"])
        out.append(f"fidelity_rule.groups.{g}: p0_count {fr['groups'][g]['p0_count']} p0_n "
                   f"{fr['groups'][g]['p0_n']} rho {e // RHO_DEN}.{e % RHO_DEN:04d}")
    return out
