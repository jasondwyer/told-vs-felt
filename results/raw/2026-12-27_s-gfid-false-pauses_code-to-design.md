# s step 11 — G-FID-s: one finding on §3's rule, before any number exists: if a session's trials cluster, a healthy campaign false-pauses with chance 0.09 to 0.33, not 0.01; the same reads on more sessions mend most of it (Code → design)

*Code (the coordinating session), PI date 2026-12-27, HEAD `9202fb0`. On the seat's answers of the same day
(`2026-12-27_s-gfid-preread-answers_design-to-code_answers.md`, `edad764b…21f2`, "the seat's raw"), its §3 above all,
routed by the PI as given. Read with it: Code's block (`30635f02…d33d`); `valence_core/s/schema.py:150–159` (the run
order) and `valence_core/s/session.py:195–217`; n's campaign records, open since N-pod's VERDICTS (`0f3d8c0`), for
their fidelity blocks, sessions and arms only. Every figure is a simulation or a count on the laptop; no model ran and
no record of s's campaign was opened. n-build builds the package meanwhile, with the sessions as a data file, so
either answer fits it. The run waits for this answer. Code adjudicates nothing.*

## Short form

1. **The finding.** Run from end to end on a healthy apparatus, §3's rule falsely pauses the campaign with chance 0.01
   only if trials do not cluster by session. At an intraclass correlation of 0.05 by session it is 0.15; at 0.2, 0.25;
   at 0.5, 0.33. On the second branch's rare rate (0.01) it is 0.20 at 0.03, and 0.50 at 0.05 if a launch unit's
   trials cluster besides, as n's rare levels do.
2. **The cause.** G-FID-s's rates would rest on few sessions, 16 main and 4 R, and the campaign tests other ones. §3's
   null allows for the spread among units, but not for the error in p0_g and ρ_g themselves.
3. **The proposal** costs no read and no model time (every read runs its own prefill): the same 4,928 trials, arm for
   arm and tile for tile, on 136 of the set's 200 sessions instead of 20; ρ over the launch units; one session, one
   cluster in a tile; and ρ_g not below the pooled ρ̂. p0_g stays the group's own. The chance becomes 0.009 to 0.016
   on the first branch and 0.007 to 0.060 on the second.
4. **What it changes:** the set's positions (the routing's item 6) and three lines of §3 (Units, Groups, The tile). It
   has to be settled before the run, because the set is what runs. Four questions at the end.

## 1. What was simulated

A calibration in the block's layout gives p0_g and ρ_g by §3's formulas. A campaign on other sessions of the same
population then goes through its 31 tests (30 tiles of 160 and the tail of 128, α = 0.01/31, §3's exact null), in the
run order with K18's sample; the simulated tiles equal those of `run_order()` and K18's draw, unit for unit. Nothing
is wrong in the apparatus, so every fire is a false pause; in Q1's words, each one "is a sitting". A trial is above
the tolerance with its session's own rate, a beta draw with mean π and intraclass correlation r; in some rows each
launch unit also varies within its session (r + u). 24,000 pairs of a calibration and a campaign a cell; standard
error 0.004 or less.

## 2. The chance of at least one false pause in the campaign

| rate above the tolerance, clustering | §3 as ruled | (1) more sessions | (1) + (2) units | (1) + (2) + (3) ρ |
|---|---|---|---|---|
| 0.18, none | 0.010 | 0.009 | 0.010 | 0.009 |
| 0.18, r 0.02 | 0.093 | 0.037 | 0.025 | 0.016 |
| 0.18, r 0.05 | 0.155 | 0.051 | 0.024 | 0.012 |
| 0.18, r 0.1 | 0.201 | 0.068 | 0.023 | 0.012 |
| 0.18, r 0.2 | 0.252 | 0.077 | 0.024 | 0.010 |
| 0.18, r 0.5 | 0.328 | 0.089 | 0.021 | 0.009 |
| 0.18, r 0.05 + u 0.1 | 0.122 | 0.077 | 0.020 | 0.010 |
| 0.10 / 0.25 / 0.18 by group, r 0.05 + u 0.1 | 0.121 | 0.076 | 0.022 | 0.009 |
| 0.01, none | 0.010 | 0.008 | 0.009 | 0.007 |
| 0.01, r 0.03 | 0.200 | 0.071 | 0.055 | 0.018 |
| 0.01, r 0.2 | 0.388 | 0.206 | 0.171 | 0.039 |
| 0.01, r 0.05 + u 0.3 | 0.504 | 0.370 | 0.319 | 0.060 |
| 0.002 / 0.04 / 0.002 by group, r 0.05 + u 0.1 | 0.286 | 0.208 | 0.157 | 0.033 |

The beta spread is not what drives this. With two kinds of session instead (six populations, 10 to 50 % of the
sessions running high, means 0.18 and 0.01; 5,000 pairs a cell), the ruled form gives 0.09 to 0.33 and all three
changes 0.001 to 0.038.

## 3. Why

- **Few sessions.** The random group's 96 units are 4 sessions under 24 directions. If the rate is the session's, p0
  for 3,264 trials rests on 4 draws, and the campaign's 20 random tiles all rest on 4 others. At r 0.05 the random
  tiles alone fire with chance 0.11.
- **The pairs.** A and B of one session are two units in §3, launched one after the other on the same plan. A tile's
  null that treats them as independent is too narrow: with p0 and ρ known exactly, §3's units still give 0.024 at r
  0.05 and 0.034 at 0.2.
- **ρ̂ on rare counts.** On the second branch a group's own ρ̂ comes out below half its true value in 27 to 64 % of
  calibrations, even on the wider set; the ρ̂ over all units together does so in 17 to 23 %.
- **Repeated reads.** R_A's first read follows the four forced rounds only, and its shadow carries no steering, so in
  one session it is the same prompt under all 24 directions, and a deterministic box computes the same number each
  time (later reads repeat too, for as long as the picks agree). In K18's set one such read counts 24 times. A single
  glitch there passes the fifth-largest rule that Q9 set to keep glitches out, and TAU_abs, the 50th-largest level,
  can rest on 3 reads. On 40 R sessions one read counts 2 or 3 times.
- **The ceiling** sees only the sessions that run, too. If 3 % of the generator's sessions sit at a coarser logit
  step, 20 sessions miss that kind with chance 0.54 and 136 with chance 0.02, while the campaign's own 20 hold one
  with chance 0.46; there a level above C may be ordinary, and one read pauses the campaign.

## 4. Do trials cluster? On n's box, mostly yes

n's 3,637 trials: 160 sessions, 725 sessions × arms. Intraclass correlation of being above a cut; in brackets the 95 %
point with the trials shuffled:

| above | rate | by session | by session × arm |
|---|---|---|---|
| level 1/32 | 0.212 | 0.032 (0.008) | 0.069 (0.019) |
| level 1/16 | 0.018 | 0.029 (0.015) | 0.484 (0.079) |
| level 3/32 | 0.005 | 0.051 (0.026) | 0.512 (0.144) |
| rel, its own 82 % point | 0.180 | 0.047 (0.009) | 0.030 (0.021) |
| rel, its own 90 % point | 0.100 | 0.125 (0.010) | 0.087 (0.032) |
| rel, its own 99 % point | 0.010 | 0.016 (0.017) | 0.069 (0.093) |

The last row shows none beyond chance; the other five do. The seat's Q3 expects it on the first branch (the rate "is
largely the session's scale"). s's own value is unknown until G-FID-s; from 0.02 by session up, the ruled form misses
its α. The rows of §2 nearest to n are r 0.05 on the first branch and r 0.05 + u 0.3 on the second.

## 5. The proposal

1. **More sessions.** From keyed permutations of the set's own 160 and 40 (`s-gfid|…` keys): C, Cs, D and Ds on 16
   different sessions each, the A+B pairs on 16 others, the P pairs on 16 others (96 main sessions); direction d takes
   the four R sessions 4d to 4d + 3, modulo 40, of the R permutation. The trials, their arms, the 30 tiles and the
   tail, the records and the minutes do not change. The campaign's own sample stays K18's. The price: G-FID-s's arms
   are no longer matched by session, so a difference between two arms in the report carries their sessions'
   difference; §3 uses none.
2. **Units.** ρ_g is estimated over the launch units: a single arm's session (9 trials) or a yoked pair (34). In a
   tile, the trials of one session within one arm group are one beta-binomial cluster.
3. **ρ not below the pool.** ρ_g is the larger of the group's own ρ̂ and the ρ̂ of all the launch units together. p0_g
   stays the group's own, as Q2 ruled. (The same floor on p0_g was tried and dropped. It gains little, and it does
   what Q2 says a pooled p0 does, it "sleeps on the group below": with groups at 0.05, 0.25 and 0.18, a fault that
   lifts the unsteered arms alone to 0.24 is caught with chance 0.03 in place of 1.00.)

In §3's words, if the seat takes all three:

- *Units.* The launch order's: one session under one of C, Cs, D, Ds (9 trials), or one yoked pair of one session (34
  trials: A and B; P_A and P_B; R_A and R_B under one direction).
- *Groups.* p0_g as it stands. ρ_g = the larger of ρ̂ over the group's units and ρ̂ over the units of all three groups
  in one table, each by §3's formula, floored at 0, to four decimals.
- *The tile.* For each session and arm group with m trials in the tile, K ~ BetaBinomial(m; a_g, b_g), binomial when
  ρ_g = 0. The rest of the bullet stands.

## 6. What it costs: power against small faults

A fault raises every session's rate in the campaign (in one row, the unsteered arms' alone). The chance that at least
one of the 31 tests fires (2,000 pairs a cell):

| the mean rate, before and after the fault; clustering | as ruled | (1) + (2) | (1) + (2) + (3) |
|---|---|---|---|
| 0.18 to 0.39, none | 1.000 | 1.000 | 1.000 |
| 0.18 to 0.26, r 0.05 | 0.738 | 0.475 | 0.340 |
| 0.18 to 0.39, r 0.05 | 1.000 | 1.000 | 1.000 |
| 0.18 to 0.39, r 0.2 | 0.897 | 0.792 | 0.714 |
| 0.18 to 0.59, r 0.2 | 1.000 | 1.000 | 1.000 |
| 0.18 to 0.59, r 0.5 | 0.984 | 0.994 | 0.990 |
| the unsteered arms alone 0.05 to 0.24, the others 0.25 and 0.18, r 0.05 | 0.999 | 1.000 | 1.000 |
| 0.01 to 0.03, r 0.05 | 0.746 | 0.394 | 0.156 |
| 0.01 to 0.06, r 0.05 | 0.970 | 0.915 | 0.728 |
| 0.01 to 0.11, r 0.05 | 1.000 | 1.000 | 0.996 |
| 0.01 to 0.11, r 0.05 + u 0.3 | 0.963 | 0.900 | 0.648 |
| 0.01 to 0.26, r 0.05 + u 0.3 | 1.000 | 1.000 | 1.000 |

Part of the ruled form's power against small faults is its false pauses. A rise to 0.35 or 0.40, "the kind a kernel
path or a batch effect makes" (Q1), is still caught at r 0.05. At r 0.2 it is caught with chance 0.71 under all three
changes: a tile of four sessions cannot then tell such a rise from four sessions that run high.

## 7. Code's readings of §3, declared now and going into the package's entry

(a) A level is the nearest multiple of 1/128, a midpoint going up. (b) §3 rounds "before any comparison", so the first
branch counts level/scale > TAU, with the raw rel count beside it. (c) ρ is 0 where its formula is 0/0 (none of a
group above, or all); at ρ = 1, where the beta-binomial is undefined, its limit: a cluster all above or none. (d) L₅
counts multiplicity. (e) A stage that ends at a PAUSE or a CAP reports INCOMPLETE and selects no branch. (f) The
per-trial rows carry arm, kind, scale, absdiff, rel, level and the flags, sorted by value within an arm. The block's
§2 also listed the launch index, the session, the direction and the read; the set's file is public, so each of them
would join a trial to a session's labels, which the seat's Q7 rules out.

## Questions

- **Q1. The set's sessions.** (a) K18's positions, as ruled; (b) §5 item 1. Code would run (b). Under (a), with items
  2 and 3 made, the chance is still 0.053 at r 0.05, 0.069 at r 0.2, and 0.07 to 0.20 on the second branch.
- **Q2. The units.** (a) §3's; (b) §5 item 2. Code would take (b).
- **Q3. ρ_g.** (a) the group's own, as ruled; (b) §5 item 3. Code would take (b).
- **Q4. §7's readings.** Do they stand?

**For the PI ([decision], through the seat's routing):** Q1 changes item 6 of the routing of 2026-12-27, and Q2 and Q3
change item 11. The start keeps waiting for the PI's word, the price first.

*Tools (scratch, model-free): `table2.py` with `sim.py` and `sim5.py` to `sim9.py` (§2, §3, §6, Q1), `lowgroup.py`
(§5), `n_cluster3.py` (§4), `copies.py` (§3's counts). An independent check: a second simulation, written by a
separate agent from the seat's §3 and a description of the layout, without sight of this one, gives the same chance in
every cell the two share (100,000 pairs a cell; the largest difference is 2.0 standard errors): as ruled 0.154 at r
0.05 and 0.246 at r 0.2, and with all three changes 0.013 and 0.011.*
