# s step 11 — G-FID-s: the seat's answers to Code's block on false pauses (Q1–Q4); the set on 136 sessions, the null by launch unit and by session, ρ floored at the pool and at the random group's direction blocks, the report in two files (design → PI → Code)

*Design seat, PI date 2026-12-27, at HEAD `9202fb0` (= origin's main). Answers Code's block
`results/raw/2026-12-27_s-gfid-false-pauses_code-to-design.md` (11,981 bytes; read over the file bridge, so no sha256 of
it was taken). Read with it: the seat's raw of the same day (`edad764b…21f2`), §2 Q7 and §3; Code's pre-read block of
that day, §2 and §5; the PI's routing of 2026-12-27 (committed at `9202fb0`), items 6, 7 and 11;
`valence_core/s/schema.py` (`GROUP_ORDER`, `run_order`, `read_kinds`); `valence_core/s/session.py` (`forced_phase`,
`choice_ids`, `read_ids`); `valence_core/n/schema.py`, its FIDELITY paragraph (`scale`). Recomputed by the seat, with a
simulation of its own written from those texts (24,000 pairs a cell, standard error 0.0032 or less): the block's §2
table whole, Q1's figures for (a), §3's figure for the random tiles and the ceiling's three chances, §6's table whole.
Not recomputed: §4's counts on n's records; §3's figures on known p0 and ρ and on ρ̂'s shortfall; §5's dropped floor on
p0. No record of any unit was opened.*

## §0 The rulings, short

1. **The finding stands.** §3 as the seat ruled it on 2026-12-27 pauses a healthy campaign with chance 0.09 to 0.32 on
   the first branch (r from 0.02 to 0.5) and 0.20 to 0.49 on the second. The seat's table differs from Code's by 0.016
   in one cell of 52 and by 0.007 or less in the others. The ruling does not rest on §4's counts: where trials do not
   cluster every form gives 0.008 to 0.011, so the changes cost nothing if n's clustering is not s's.
2. **Q1 — (b):** the same 4,928 trials on 136 sessions. **[decision]**: it amends item 6 of the routing of 2026-12-27.
3. **Q2 — (b)** and **Q3 — (b):** the unit is the launch unit; in a tile one session within one arm group is one
   cluster; ρ_g is not below the pooled ρ̂; p0_g stays the group's own. **[decision]**: they amend item 11.
4. **One addition of the seat's:** for the random group ρ is also not below (135/33) × the ρ̂ over its 24 direction
   blocks (§2, Q3). A **[decision]** of its own.
5. **Q4 — (a) to (e) stand. (f) stands and goes further:** the readable report is pooled and by arm group; every table
   per trial, by arm, kind, direction, session or tile is written beside the records and is blind with them until s's
   VERDICTS (§2, Q4; §4). **[decision]**: it amends item 7's "scale per trial by arm".
6. **Items 8 to 10 and 12 to 17 of the routing stand,** and the rest of items 6 and 7: the stage's monitors, the ties,
   α, C, the lock, identity and box, `cap_ms 6000000`, the start on the PI's word with the price first, the order
   after the run.

## §1 The recount

The chance that at least one of the campaign's 31 tests fires on a healthy apparatus. The model is the block's §1: a
session's rate is a beta draw with mean π and intraclass correlation r; in the "+ u" rows a launch unit's rate is a beta
draw about its session's.

| rate, clustering | as ruled | (1) | (1) + (2) | (1) + (2) + (3) | K18's positions, (2) + (3) | (1) to (3) + the floor of §2 |
|---|---|---|---|---|---|---|
| 0.18, none | 0.011 | 0.011 | 0.010 | 0.009 | 0.009 | 0.009 |
| 0.18, r 0.02 | 0.094 | 0.036 | 0.024 | 0.015 | 0.044 | 0.013 |
| 0.18, r 0.05 | 0.155 | 0.053 | 0.025 | 0.013 | 0.059 | 0.011 |
| 0.18, r 0.1 | 0.202 | 0.066 | 0.024 | 0.012 | 0.066 | 0.011 |
| 0.18, r 0.2 | 0.245 | 0.077 | 0.024 | 0.011 | 0.070 | 0.011 |
| 0.18, r 0.5 | 0.321 | 0.085 | 0.019 | 0.009 | 0.094 | 0.009 |
| 0.18, r 0.05 + u 0.1 | 0.126 | 0.078 | 0.022 | 0.011 | 0.026 | 0.010 |
| 0.10 / 0.25 / 0.18 by group, r 0.05 + u 0.1 | 0.124 | 0.075 | 0.022 | 0.009 | 0.020 | 0.008 |
| 0.01, none | 0.010 | 0.010 | 0.010 | 0.008 | 0.008 | 0.008 |
| 0.01, r 0.03 | 0.198 | 0.073 | 0.058 | 0.021 | 0.067 | 0.019 |
| 0.01, r 0.2 | 0.392 | 0.206 | 0.173 | 0.039 | 0.205 | 0.038 |
| 0.01, r 0.05 + u 0.3 | 0.488 | 0.372 | 0.316 | 0.061 | 0.127 | 0.060 |
| 0.002 / 0.04 / 0.002 by group, r 0.05 + u 0.1 | 0.284 | 0.204 | 0.150 | 0.031 | 0.048 | 0.031 |

- **Against the block.** §2: the largest difference is 0.016 (0.01, r 0.05 + u 0.3, as ruled: 0.488 against 0.504).
  Q1's (a): 0.059 and 0.070 against 0.053 and 0.069, and 0.05 to 0.21 on the second branch against "0.07 to 0.20". §3:
  the random tiles alone, as ruled, r 0.05: 0.106 against 0.11; 0.97^20 = 0.544, 0.97^136 = 0.016, 1 − 0.544 = 0.456.
  Two kinds of session (a fifth at 2.5 times the mean, mean 0.18; a tenth at 6 times, mean 0.01): as ruled 0.329 and
  0.223, all three 0.013 and 0.017.
- **§6,** with a fault added to every trial's rate: within 0.03 of the block's in 33 of its 36 cells; the largest
  difference is 0.18 to 0.59 at r 0.5 under all three, 0.946 against 0.990. The block does not give its fault's form.

## §2 Q1–Q4, with reasons

- **Q1 (the set's sessions).** (b). G-FID-s measures two properties of a population of sessions, a rate and its spread,
  and the campaign applies them to other sessions. The error of both is set by the number of sessions, not of trials,
  and K18's positions put the random group's 3,264 trials on four. (b) keeps every trial, arm, tile, record and minute,
  and the cap. What it gives up is arms matched by session, and §3 uses no such difference. What it also buys: at
  K18's positions a main session gives one computation four times (read 1 under C and Cs and the read-1 shadows of A
  and P_A render to the same ids and carry no injection: `forced_phase`, `choice_ids`, `read_kinds`) and an R session
  gives its read-1 shadow 24 times; under (b) no main read repeats and an R shadow repeats two or three times, so one
  read cannot make Q9's fifth-largest level. The keys and both position lists go in the set's file and in the package
  commit's entry; the stage's unit list (192 units in launch order) is a committed data file whose sha256 the report
  carries; the tokenizer check covers every session that runs. The campaign's own sample stays K18's.
- **Q2 (the units).** (b). The seat's reason for expecting the spread (its Q3 of 2026-12-27: a unit's trials "share a
  prompt prefix, a cache state and a scale regime") names the session, not the arm: a yoked pair shares all three
  across its two arms, and so do a session's trials under two arms of one group. §3 split the main pairs and kept the
  random pair whole. The launch unit is the unit for both, and in a tile a session's trials within an arm group are one
  cluster; a session is the plan's, by set and index. On 136 sessions (2) takes 0.053 to 0.025 at r 0.05 and 0.077 to
  0.024 at r 0.2.
- **Q3 (ρ_g).** (b). After (1) and (2) the second branch still gives 0.058 to 0.316; the pool's floor brings it to
  0.021 to 0.061, and the first branch to 0.009 to 0.015. p0_g stays the group's own, as Q2 of 2026-12-27 ruled.
  **The addition.** K4 runs the random pairs direction-major: each of the campaign's 21 tests with random trials holds
  one to three directions, and in 15 of them one direction holds 100 trials or more. The 24 vectors are the same in
  G-FID-s and in the campaign. If the rate under a vector is partly the vector's (the seat's Q2 of 2026-12-27 gave the
  reason for the arm groups, "the steering changes the label logits' magnitude", and it holds vector by vector), a
  tile's sessions share it, and no cluster by session carries that. Probes under all three changes, r 0.05, the
  steered random reads' rate scaled by a log-normal factor per direction: σ 0.3 gives 0.024, σ 0.6 0.086, σ 1.0 0.171.
  The floor: ρ̂_D by §3's formula over the random group's 24 direction blocks (each direction's 136 trials one unit),
  and ρ of the random group not below (135/33) × ρ̂_D, capped at 1. That is the unit-level value at which four units of
  34 have the variance their block of 136 shows; under (b) a block of G-FID-s holds what a block of the campaign holds,
  four sessions' pairs. With it the three probes give 0.018, 0.029 and 0.020, the table's last column stands at 0.008
  to 0.013 on the first branch and 0.008 to 0.060 on the second, and it costs at most 0.016 of power in any cell of
  §6, under either form of fault.
- **What the rule still does not model:** the arms of a group at different rates. A tile is one or two launch groups,
  so a group's p0 is a mixture and the unit-level ρ̂ takes the arms' differences as spread. Probes under the adopted
  rule, r 0.05: D at a tenth of its group's rate (the told line moves the label log-probs, and `scale` is their larger
  magnitude) 0.021; A's and B's steered reads at a fifth 0.020; on the rare rate, D at six times 0.060 and three
  directions at eight times 0.054. The seat adds no group: under (1) to (3), D apart gives 0.011 where D differs and
  costs up to 0.004 where it does not, and 144 trials on 16 sessions cannot carry a p0 per arm. What follows instead is
  one sentence for v1.1's draft: a `fidelity-binomial` pause is ruled from the monitor's counts and, of G-FID-s's blind
  tables (§4), the paused tile's own arms, kinds and directions, opened by the seat's ruling and no further; the
  campaign's records stay unopened.
- **Q4 (§7's readings).** (a), (c), (d) and (e) stand as read. (b) stands and is what "before any comparison" meant: one
  level per trial for every comparison, the raw count beside it. `scale` is at least ln 2 (the two labels' token
  sequences part, so their probabilities sum to at most 1), so TAU × scale is at least 0.0124 nat, and a trial at level
  0 or 1/128 is above TAU by neither count. (d): under Q1's (b) no read repeats more than three times. **(f) stands,
  and the seat goes further than its Q7 of 2026-12-27.** A read's `scale` is how sure the read was, and so, through
  rel, is whether it is above TAU. By arm and kind that is the size of the contrast without its sign, in sessions that
  copy the campaign's arms. Q7 kept `scale` per trial by arm because it is symmetric in S and U; that covers a pick's
  direction, not an effect's size. So the readable report is pooled and by arm group, and every table per trial, by
  arm, kind, direction, session or tile is written beside the records and is blind with them until s's VERDICTS (§4).
  The three groups' rates stay readable: §3 cannot be set without them.

## §3 The rule of v1.1: the three bullets that change (the rest of §3 of the raw of 2026-12-27 stands)

- **Units.** The launch order's: one session under one of C, Cs, D, Ds (9 trials); one yoked pair of one session (34
  trials): A and B, P_A and P_B, R_A and R_B under one direction.
- **Groups.** p0_g as it stands, counted on levels. ρ_g is the largest of three terms: ρ̂ over the group's units; ρ̂
  over the units of all three groups in one table; and, for the random group only, (135/33) × ρ̂ over its 24 direction
  blocks, capped at 1. Each ρ̂ by §3's formula, floored at 0, 0 where the formula is 0/0, to four decimals; the third
  term to four decimals after the product.
- **The tile.** For each session (the plan's set and index) and arm group with m trials in the tile,
  K ~ BetaBinomial(m; a_g, b_g); Binomial(m, p0_g) when ρ_g = 0; when ρ_g = 1, K = m with chance p0_g and 0 otherwise.
  K is the sum over the tile's clusters, its distribution exact by convolution; the tile fires iff P(K ≥ k) ≤ α.
- `fidelity_rule` carries per group `p0_count`, `p0_n` and `rho`, the ρ_g as used; the report shows the terms it is the
  largest of.

## §4 The report, in two files

**Readable** (`data/s/gfid/`): counts and §3's numbers only, under each branch's statistic (level/scale > TAU, with the
raw rel count beside it; level > TAU_abs).

1. Pooled: n and k; the levels with their counts; the lattice counts; the percentiles of scale, absdiff and rel; the
   number of trials whose ids and kind repeat an earlier trial's with no injection.
2. By arm group: n and k; the group's launch units as a list of (m, k), sorted, with no arm, session, direction or
   place in the launch order.
3. The random group's 24 direction blocks as a list of k of 136, sorted, with no direction's name.
4. The branch; p0_g; the three terms of ρ_g; TAU_abs; L₅ and C; the trial counts by arm, which are the design's.

**Blind with the records** (`data/s/ckpt/gfid/`, until s's VERDICTS): every other table of Code's pre-read block §2 and
of the block's §7 (f) — per trial, by arm, by kind, by direction, by session, by tile — as Code builds them.

The seat recounts 4 from 1 to 3 in its read.

## §5 Dated notes

- The seat's raw of 2026-12-27: §3's "Units" and "Groups" and §0 item 1's "run at K18's positions" are superseded by
  §3 and Q1 here. The error is the seat's: the null carried the spread among units but not the calibration's own
  sampling of sessions, and it split a session's pair in the main arms. Code found it before any number existed and
  before any lock carried the words; no ledger entry (WORKFLOW v2.0 §7).
- The same raw's Q7, "Scale per trial by arm stays": superseded by Q4 (f) and §4 here, before the stage ran. The
  seat's, on its own re-read.
- The seat's tool is scratch and model-free: `gfid_sim5.c` (sha256 `21d3fc11…f13e`, 20,508 bytes), its 48 cells with
  their seeds, and its output, sent to the PI in chat and not placed in the repository. Its fault is added to every
  trial's rate; with the campaign's sessions redrawn at the higher mean instead, §6's cells move by up to 0.21.

## §6 Routing block — for the master Code session (the S section of this sitting's one paste block)

```
S — G-FID-s (results/raw/2026-12-27_s-gfid-false-pauses-answers_design-to-code_answers.md)
1. [decision] Q1 (b): the set runs on 136 sessions as the block's §5 item 1 has it: C, Cs, D and Ds on 16 sessions
   each, the A+B pairs on 16 others, the P pairs on 16 others, direction d on the R sessions at places 4d to 4d + 3,
   modulo 40. Trials, arms, tiles, records, minutes and cap unchanged. The keys and both position lists in the set's
   file and the package commit's entry; the unit list committed, its sha256 in the report; the tokenizer check over
   every session that runs. This replaces "K18's positions" in item 6 of the routing of 2026-12-27; the rest of item
   6 stands.                                                                               [the seat's default]
2. [decision] Q2 (b) and Q3 (b): the unit is the launch unit; in a tile one session within one arm group is one
   cluster; ρ_g not below the pooled ρ̂; p0_g the group's own. The raw's §3 word for word, in place of item 11's
   null.                                                                                                [default]
3. [decision] The seat's addition: for the random group ρ also not below (135/33) × the ρ̂ over its 24 direction
   blocks (the raw's §2, Q3; §3's "Groups").                                                            [default]
4. [decision] The report in two files (the raw's §4): readable, pooled and by arm group, with the two sorted
   lists; blind with the records until s's VERDICTS, every table per trial, by arm, kind, direction, session or
   tile. This replaces "scale per trial by arm" in item 7 of that routing; the rest of it stands.       [default]
5. Q4: (a) to (e) stand.
6. The package commit's entry states the form of the fault in the block's §6.
7. Items 8 to 10 and 12 to 17 of the routing of 2026-12-27 stand: the cap 6,000,000 ms; the start on the PI's word,
   the pod session's hourly price first; the order after the run.
8. Commit Code's block and this raw by path with the package commit, before the sitting.
```
