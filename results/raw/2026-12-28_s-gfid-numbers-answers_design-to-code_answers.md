# s step 11 — G-FID-s's numbers: the seat's read of the report and its answers to Code's Q1–Q4; the branch and the numbers of LOCK-s v1.1 named (design → PI → Code)

*Design seat, PI date 2026-12-28, at HEAD `06d2fcd` (= origin's main). Answers Code's block
`results/raw/2026-12-28_s-gfid-numbers_code-to-design.md` (10,504 bytes; `b4108956…b1f1` by the entry at `06d2fcd`;
read over the file bridge, so the seat took no sha256 of it). Read in full: `data/s/gfid/gfid_report.json`; the seat's
copy, rebuilt from the bridge's text, is 10,322 bytes at `5c08e1fc…198c`, the sha256 of the close's entry (`86779db`,
"The report"). Recounted from it with tools written for this read (§5): every figure of the block's short form, §1
and §2.*

## §0 The rulings, short

1. **The report is as Code read it.** Recounted from its own lists (the raw `d5715655…133f`, §4: item 4 from items 1
   to 3), under both statistics: the branch, TAU_abs, L₅, C, and each group's k, n, p0 and the terms of ρ. No
   difference.
2. **Q1 — yes to both.** The first branch, with §3's numbers. The first case of §4.3 of the ruling of 2026-12-26
   (`c1897765…c85f`, "the ruling") holds: pause 0 was the rule's calibration. The campaign's records are never read
   for it, the confined tool is not built, and Code drafts LOCK-s v1.1.
3. **Q2 — (a):** the TAU/4 row stays on the record's raw flag.
4. **Q3 — (a),** before the draft comes to the seat, on four terms (§2).
5. **Q4 — (a) to (g) stand,** with notes for the draft on (a), (c) and (f).
6. **The rule is not re-tuned on its numbers.** It pauses a sound campaign with chance 0.0004 to 0.0013, where 0.01
   was the aim. The null's width costs that; its words were fixed on 2026-12-27 before any number, and they stay.
7. **For the PI [decision]: v1.1's cap.** The seat's default, and Code's: `cap_ms: 28800000`, measured from 0.
8. **One figure differs:** P(K ≥ 29) on v1.0's tile is 0.1166 by the seat's exact count; the block has 0.1170.

## §1 The recount

- **The report's arithmetic.** The histogram sums to 4,928, and so do the arms (576, 1,088 and 3,264 by group).
  4 × 393 = 1,572 ≤ 4,928: the first branch. ⌈0.99 × 4,928⌉ = 4,879; 4,823 trials lie at or below level 11 and 4,890
  at or below level 12, so TAU_abs is level 12, with 38 above it. Six trials sit at the largest level, 20, so L₅ is
  20 and C = max(0.25, 2 × 20/128) = 0.3125 nat, level 40; none above it, none above level 32. The report's
  percentiles of absdiff fall on the histogram's levels at their ranks (25 %: 0; 50 %: 4; 75 %: 6; 95 %: 8; 99 %:
  12; the maximum: 20).
- **The groups, from the sorted unit lists.** k and n summed from each list equal the fields; p0 = (k + 1)/(n + 2);
  each ρ̂ by §3's formula (unrounded in brackets):

  | statistic, group | units | k of n | p0 | ρ̂, its units | ρ̂, all 192 | third term | ρ |
  |---|---|---|---|---|---|---|---|
  | rel, unsteered | 64 of 9 | 78 of 576 | 79/578 | 0.0608 (0.060818) | 0.0413 (0.041327) | | 0.0608 |
  | rel, valence | 32 of 34 | 87 of 1,088 | 88/1,090 | 0.0587 (0.058740) | 0.0413 | | 0.0587 |
  | rel, random | 96 of 34 | 228 of 3,264 | 229/3,266 | 0.0113 (0.011337) | 0.0413 | 0.0184 | 0.0413 |
  | nats, unsteered | 64 of 9 | 11 of 576 | 12/578 | 0.0055 | 0.0232 (0.023224) | | 0.0232 |
  | nats, valence | 32 of 34 | 12 of 1,088 | 13/1,090 | 0.0052 | 0.0232 | | 0.0232 |
  | nats, random | 96 of 34 | 15 of 3,264 | 16/3,266 | 0.0079 | 0.0232 | 0.0196 | 0.0232 |

  The 24 direction blocks sum to the random group's k under each statistic (228; 15). `fidelity_rule` is the first
  branch's terms with C twice and α = 0.01/31, which as a float is 1/3100's.
- **The third term.** 0.0184 and 0.0196 are 135/33 times the four-decimal ρ̂ over the blocks (0.0045; 0.0048),
  rounded again. From the unrounded ρ̂ (0.004469; 0.004817) they would be 0.0183 and 0.0197. The report's reading is
  the words' (§4). The term is the largest under neither statistic.
- **What rests on the stage alone** (the close's entry, "The terms"): the counts above TAU themselves, the raw counts,
  the percentiles and the 773 repeats; the lattice counts likewise. Q3's comparison is the check on the first of
  these.
- **The rule on the campaign's 31 tests,** built from `run_order()` and K18's draws (64, 32 and 96 sampled launch
  units; 4,928 trials). The count at which each test fires, in the run's order: 44, 44, 44, 42, 40, 40, 40, 40, 40,
  40, 36, 36, 36, 37, 37, 36, 37, 37, 36, 36, 37, 37, 36, 37, 37, 36, 37, 37, 36, 36, and 30 at the tail. That is the
  block's table; its "36 to 37" is nine tests at 36 and ten at 37. In floats and again in exact rationals (p0 as its
  fraction, ρ at four decimals, α = 1/3100): the same 31. The closest calls: at tests 22 and 27 (clusters of 54, 38,
  34 and 34 trials) P(K ≥ 36) is 1.0029 α, so they fire at 37; test 11's tail at its threshold is 0.9712 α. A random
  tile is always four clusters, K18's four R sessions, of 34 to 58 trials (26 to 34 at the tail).
- **v1.0's pause tile under v1.1's null** (C's 16 sessions with Cs's sessions 5 and 8 joined: clusters of 18, 16 and
  fourteen of 9): the null's mean is 21.9; P(K ≥ 29) = **0.1166** (floats; exact rationals, 0.116620); it fires at
  44. The block has 0.1170. No variant the seat tried gives that: ρ unrounded 0.11663, p0 at the raw rate 0.1095,
  Cs's two sessions as clusters of their own 0.1087. A simulation of 200,000 draws would err by 0.0007. With the
  tile's units drawn from the report's unsteered list instead, P(K ≥ 29) = 0.0999. Nothing turns on the fourth
  decimal; v1.1's entry should carry the exact figure and name its computation.
- **v1.0's own rule:** it fires from 13 of 160 and 12 of 128 (tails 0.0093 and 0.0040 at 1/26); 29 of 160 expects
  6.15, tail 4.1 × 10⁻¹².
- **False pauses and power,** by the seat's simulation (2,000,000 campaigns a row, 1,000,000 a fault; a unit split
  by a tile's close is divided hypergeometrically) and, where it can be done, exactly by test:

  | | the block | the seat |
  |---|---|---|
  | each launch unit on its own: any / main / random | 0.0004 / 0.0004 / 0.0000 | 0.00041 / 0.00041 / 0 |
  | a session's units at one quantile | 0.0007 / 0.0007 / 0.0000 | 0.00070 / 0.00070 / 0 |
  | each direction at one block's rate | 0.0013 / 0.0006 / 0.0007 | 0.00127 / 0.00047 / 0.00080 |
  | a fault of 0.05 | 0.0365 | 0.0362 |
  | a fault of 0.1: any / main / random | 0.6851 / 0.4702 / 0.4084 | 0.6833 / 0.4683 / 0.4050 |
  | a fault of 0.2; of 0.3 | 1.0000; 1.0000 | 1.0000; 1.0000 |
  | v1.0's rule: any / its first tile alone | 1.0000 / 0.9687 | 1.0000 / 0.9675 (exact) |

  Exact, by test, first row: summed 0.00039; at a fault of 0.1 with the tests taken as independent, 0.6845 (main
  0.4687, random 0.4062). Both are the block's. In the first two rows no random test can fire: the list's largest
  unit is 7 of 34, so a tile holds at most 32.9 against 36. The largest differences are the third row's split (its
  total agrees) and 0.4084 against 0.4050, about three standard errors at 200,000 campaigns. Nothing turns on them.

## §2 Q1–Q4, with reasons

- **Q1.** The branch is the first and the numbers are §3's. §4.3's first case holds, on three counts.
  *The rate.* The campaign's tile was C and Cs, 29 of 160 (18.1 %). The calibration's unsteered arms, on 64 sessions
  that are not the plan's and with nothing known wrong, have 78 of 576 (13.5 %). v1.0's rule fires from 13, and a
  first tile made of the calibration's own unsteered units fires it with chance 0.97. Under v1.1's null on the
  tile's own clusters, 29 or more has chance 0.12, and the tile fires at 44.
  *The magnitudes.* No difference above 0.25 nat in 4,928 trials. The largest level is 20 (0.156 nat, six trials),
  which is also n's largest (5/32, Code's count on n's open records, the pre-read block's §4a). 73.3 % of the trials
  lie at or below 1/32 nat and 96.8 % at or below 1/16.
  *The mechanism* is the one the ruling's §3 named, the scale. A quarter of the trials have a scale at or below
  3.24, where TAU allows 0.058 nat, less than two steps of 1/32. At the median scale, 10.05, it allows 0.18 nat,
  more than any difference seen. The largest rel, 0.078, sits on a scale of at most 2.01.
  So the campaign's fire is the rule's calibration. Its 1,519 records are never read for it, and the confined tool
  (§4.3's second case; Q3 of the STOP of 2026-12-24) is not licensed and not built. Code drafts v1.1.
- **The rule stands as worded.** At these numbers it catches a fault that puts one more trial in ten above TAU with
  chance 0.68, and one in five with 1.00; one in twenty it mostly misses. The gap to 0.01 is the null's width: the
  beta-binomial's tail, the session clusters and, for the random group, the pool's floor on ρ (0.0413 where its own
  ρ̂ is 0.0113). Each was written before any number so that the choice would not be the seat's after the fact. A
  single read off by more than C still pauses on its own.
- **Q2 — (a).** The TAU/4 row is the analyzer's (A9, in `arm_status`'s words, LOCK-s v0.1 §7): pre-registered on
  the record's raw rel, descriptive, with no sentence (the block's Q2). v1.1 amends the fidelity rule and the
  monitor's restatement. It does not re-define an analysis row once the calibration's numbers are in. Raw and levels
  can part only for a trial within a hair of TAU/4 × scale; at TAU the two counts are equal in every group (78, 87,
  228).
- **Q3 — (a).** What the readable report cannot show is whether v1.1's module puts each trial on the same side of
  TAU as the stage did. A rule and its calibration out of step is ledger (99) again. (b) would find a difference
  after the lock's commit and the pod's start, at the price of a sitting. (c) runs on stand-ins, which carry neither
  the 133 off-grid differences nor the real scales; the six runs stay in the self-test as they are. The comparison
  runs under WORKFLOW v2.0 §3.2's exception for the stage's own code, which term 3 makes true of it. The terms:
  1. model-free, on the laptop, in a window (WORKFLOW v2.0 §5: it reads blind data), its request and report
     committed as raws;
  2. the stage's own code, v1.1's module, reads G-FID-s's records and the committed list, writes the report again
     in scratch, compares it byte for byte with `data/s/gfid/gfid_report.json` (`5c08e1fc…198c`) and prints `EQUAL`
     or `DIFFERS` and nothing else: no count, field or value;
  3. the window's report names the module's sha256, and v1.1's commit holds those bytes; if the module changes
     afterwards, the comparison runs again;
  4. `DIFFERS` is a STOP: a block to the seat, the re-written file unopened, no lock text.
- **Q4.**
  - (a) stands. For the draft: v1.0's text below is v1.0's file byte for byte (the lower part hashes to
    `bbfd3a7b…a356`, by tool), and the draft names the line at which a reader stops. v1.0's text holds a `cap_ms`
    line and a lock line of its own, so v1.1's reader counts both in v1.1's part alone, with a self-test case for
    each.
  - (b) stands: `fidelity_rule` is the report's block, field for field, `alpha_exact` with it.
  - (c) stands, with one sentence in the draft: the record's `exceeds_tau`, `exceeds_tau4` and `identity.within`
    are n's, raw and descriptive; the monitor and the analyzer decide on levels; where a record's flag and the
    level differ, the level decides.
  - (d), (e) and (g) stand as read. (e)'s sentence, word for word: "a `fidelity-binomial` pause is ruled from the
    monitor's counts and, of G-FID-s's blind tables (§4), the paused tile's own arms, kinds and directions, opened
    by the seat's ruling and no further; the campaign's records stay unopened."
  - (f) stands. The moved-aside files stay under `data/s/ckpt/` and `data/s/reports/`, so WORKFLOW v2.0 §3.2 still
    covers them, and v1.1's entry lists them by sha256 from the close's list of record (the ruling's §4.4).
- **For the PI [decision]: v1.1's cap.** The seat's default, and Code's: `cap_ms: 28800000`, its measure from 0 in
  the fresh store. v1.1 changes the fidelity rule and no read, so the campaign's projection is v1.0's: 15,535,883
  ms (4.32 h), 53.9 % of the cap, which is 1.854 times it (LOCK-s v1.0 §1). The formula of record has now been tried
  on this pod session: G-FID-s used 2,784,365 ms, 46.4 min, against the 46.6 estimated. v1.0's 469,653 ms bought
  records that v1.1 does not keep, so they are not carried. The alternative is the one LOCK-s v1.0 §1 quotes,
  32,400,000 ms (9 h).

## §3 The numbers of LOCK-s v1.1

The words are §3 of the raw `edad764b…21f2` as §3 of `d5715655…133f` amends it. The numbers:

```text
tolerance_unit            rel: level/scale > TAU, strict; a level is absdiff to the nearest 1/128 nat
tau                       0.017883544377937845
unsteered {C, Cs, D, Ds}  p0 79/578     rho 0.0608
valence {A, B, P_A, P_B}  p0 88/1090    rho 0.0587
random {R_A, R_B}         p0 229/3266   rho 0.0413
ceiling, identity_bound   0.3125 nat (level 40), on levels and strict
alpha                     1/3100 (0.01/31)
tile                      160 trials; the tail at COMPLETE or CAP
```

TAU_abs (level 12, 0.09375 nat) and the `nats` terms are not used; they stay in G-FID-s's report. The numbers are
this box's: sitting 3 runs on G-FID-s's pod session (ledger (90)), and a box change before it runs G-FID-s again
(Q8 of 2026-12-27).

## §4 Dated notes

- The raw `d5715655…133f`, §3, "Groups": "the third term to four decimals after the product" reads as the report
  computes it: each ρ̂ to four decimals, then the product, then four decimals again. A wording note; no number of
  v1.1 moves.
- The same raw's §2, Q4 (b), "one level per trial for every comparison": every comparison of §3's rule, which are
  the branch's statistic, TAU_abs, C and the identity bound. The TAU/4 row is the analyzer's, not §3's (Q2).

## §5 The seat's tools

Scratch and model-free, sent to the PI in chat and not placed in the repository: `mkreport.py` (the report's bytes
from the bridge's text, held to the entry's sha256); `recount.py` (`1cf5e4f2…cc53`, 18,633 bytes; §1's exact
figures; its output ends `BAD 0`); `gfid_fp.c` (`a5ddf73c…9a86`, 6,629 bytes; the simulation; seeds 20261228,
20261229, 20261230 and, for the faults, 2026122805); `tile0.py` (the variants of P(K ≥ 29)).

## §6 Routing block — for the master Code session (the S section of this sitting's one paste block)

```
S — LOCK-s v1.1 (results/raw/2026-12-28_s-gfid-numbers-answers_design-to-code_answers.md)
1. Q1: the report is as computed (the seat's recount, the raw's §1: no difference). The first branch. §4.3's first
   case holds. Code drafts LOCK-s v1.1 on the raw's §3: tolerance_unit rel, tau 0.017883544377937845; unsteered p0
   79/578, rho 0.0608; valence p0 88/1090, rho 0.0587; random p0 229/3266, rho 0.0413; ceiling = identity_bound =
   0.3125 nat (level 40), on levels and strict; alpha 1/3100; tile 160 trials. fidelity_rule is the report's block,
   field for field.
2. Pause 0 is closed by v1.1's entry. The campaign's 1,519 records are never read for it; the confined tool (Q3 of
   the STOP of 2026-12-24) is not built.
3. Q2 (a): the TAU/4 row stays on the record's raw flag, descriptive, as v1.0 has it.
4. Q3 (a): one window on the laptop, model-free, before the draft comes to the seat. The stage's own code (v1.1's
   module, its sha256 in the window's report) writes G-FID-s's report again from the blind records, compares it byte
   for byte with data/s/gfid/gfid_report.json (5c08e1fc…198c) and prints EQUAL or DIFFERS and nothing else. The
   request and the report are committed as raws. v1.1's commit holds the bytes that printed EQUAL. DIFFERS is a
   STOP.
5. Q4: (a) to (g) stand, with the raw's notes for the draft on (a), (c) and (f).
6. One figure for the draft's entry: P(K >= 29) on v1.0's tile under v1.1's null is 0.1166 by the seat's exact
   count; the block has 0.1170. The entry carries the exact figure and names its computation. The 31 thresholds, in
   the run's order, are in the raw's §1.
7. [decision] v1.1's cap: cap_ms: 28800000, its measure from 0 in the fresh store.        [the seat's default]
8. Standing from the routing of 2026-12-27, item 16: the draft to the seat for its read; v1.1's commit on the PI's
   word; G-ANL-s's re-run; sitting 3 from read 1 on the PI's word, the pod session's hourly price first.
9. Commit Code's block and this raw by path with the routing's notes commit, before item 4's window.
```
