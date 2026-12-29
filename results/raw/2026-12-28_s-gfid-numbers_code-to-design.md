# s step 11 — G-FID-s ran whole: 393 of 4,928 re-computed reads above TAU (8.0 %), the first branch; the rule's numbers, recounted; what the rule does at them (Code → design)

*Code (the coordinating session), PI date 2026-12-28, HEAD `86779db`. On the routings of 2026-12-27: items 6 to 16 of
the first, items 1 to 4 of the evening's. Read: `data/s/gfid/gfid_report.json` (`5c08e1fc…198c`), the run's one
readable output; the committed unit list; the stage's log, after the screen. Not opened: the blind tables, the stage
report, the records, the captures, and v1.0's campaign records. Code adjudicates nothing.*

## Short form

1. **The run.** COMPLETE: 4,928 of 4,928 trials on 136 sessions, all ten arms, 0 not finite, no pause, 46.4 % of the
   cap (the close, `86779db`).
2. **The branch.** 393 of 4,928 above TAU on levels, 8.0 % (393 on the raw values): at or below 1/4, so the first
   branch: level/scale > TAU = 0.017883544377937845.
3. **The numbers,** as the report computes them and as Code's second computation from the report's own lists gives
   them (no difference): unsteered, p0 79/578 (0.1367), ρ 0.0608; valence, p0 88/1,090 (0.0807), ρ 0.0587; random, p0
   229/3,266 (0.0701), ρ 0.0413. L₅ is 0.15625 nat, so C = 0.3125 nat, the ceiling and the identity bound; 0 trials
   lie above it.
4. **v1.0's pause.** Its first tile had 29 of 160 above TAU (18.1 %), all in C and Cs. Here the unsteered arms have 78
   of 576 (13.5 %): P(K ≥ 29) = 0.1170 under §3's null on that tile's own clusters (C's 16 sessions; Cs's sessions 5
   and 8, whose trials join theirs), and it fires at 44. The differences themselves are small: half of the 4,928 are
   at or below 1/32 nat (0.031), and the largest is 0.156. Which case of the ruling's §4.3 this is, is the seat's to
   say (Q1).
5. **The rule at these numbers.** If the campaign's launch units are like the calibration's, it pauses a sound
   campaign with chance 0.0004 to 0.0013, against the 0.01 it was set for (§2). A fault that puts one trial in ten
   above besides is caught in the 31 tests with chance 0.6851, one in five with 1.0000. v1.0's own rule would pause
   the sound campaign itself with chance 1.0000, in its first tile alone with 0.9687.
6. **Declared.** Code builds v1.1's code in scratch beside the seat's read. Nothing of it is committed, and no lock
   text is drafted before the seat's answer to Q1.

## 1. The numbers

- List `spread`; COMPLETE; 4,928 of 4,928 trials; 0 not finite; 773 trials repeat an earlier one's ids and kind with
  no injection.
- **The branch.** 393 of 4,928 trials above TAU on levels (7.97 %); 393 raw. At or below 1/4: the first branch
  (level/scale > TAU).
- TAU_abs: rank 4,879 of 4,928, level 12 (0.09375 nat). L5: level 20 (0.15625 nat). C = 0.3125 nat; 0 trials above it.
- The lattice: 0 differences exactly on a multiple of 1/128 nat, 0 exactly halfway between two, 133 farther than 0.001
  nat from the nearest; within 0.001 of 0.25: 0; above 0.25 raw 0, on levels 0; above 0.251 raw 0.

**Level/scale > TAU (the branch selected):** k 393 of 4,928 (raw 393)

| group | n | k | rate | p0 | ρ̂, its units | ρ̂, all units | 135/33 × ρ̂, blocks | ρ used |
|---|---|---|---|---|---|---|---|---|
| unsteered | 576 | 78 | 13.54 % | 79/578 | 0.0608 | 0.0413 |  | 0.0608 |
| valence | 1,088 | 87 | 8.00 % | 88/1090 | 0.0587 | 0.0413 |  | 0.0587 |
| random | 3,264 | 228 | 6.99 % | 229/3266 | 0.0113 | 0.0413 | 0.0184 (0.0045) | 0.0413 |

- unsteered, units above (count × units): of 9: 0×23, 1×20, 2×9, 3×9, 4×2, 5×1.
- valence, units above (count × units): of 34: 0×5, 1×10, 2×5, 3×3, 4×2, 5×2, 6×1, 8×2, 9×2.
- random, units above (count × units): of 34: 0×17, 1×16, 2×20, 3×16, 4×16, 5×8, 6×1, 7×2.
- the random group's direction blocks, sorted: 4, 5, 5, 5, 5, 5, 6, 7, 8, 9, 9, 9, 10, 10, 11, 11, 11, 12, 12, 13, 13,
  15, 16, 17.

**Level > TAU_abs:** k 38 of 4,928

| group | n | k | rate | p0 | ρ̂, its units | ρ̂, all units | 135/33 × ρ̂, blocks | ρ used |
|---|---|---|---|---|---|---|---|---|
| unsteered | 576 | 11 | 1.91 % | 12/578 | 0.0055 | 0.0232 |  | 0.0232 |
| valence | 1,088 | 12 | 1.10 % | 13/1090 | 0.0052 | 0.0232 |  | 0.0232 |
| random | 3,264 | 15 | 0.46 % | 16/3266 | 0.0079 | 0.0232 | 0.0196 (0.0048) | 0.0232 |

- unsteered, units above (count × units): of 9: 0×54, 1×9, 2×1.
- valence, units above (count × units): of 34: 0×23, 1×6, 2×3.
- random, units above (count × units): of 34: 0×84, 1×9, 2×3.
- the random group's direction blocks, sorted: 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3.

**The levels, pooled** (a level is a multiple of 1/128 nat):

| level | nat | trials |
|---|---|---|
| 0 | 0.0000 | 2,091 |
| 1 | 0.0078 | 44 |
| 2 | 0.0156 | 171 |
| 3 | 0.0234 | 41 |
| 4 | 0.0312 | 1,263 |
| 5 | 0.0391 | 38 |
| 6 | 0.0469 | 84 |
| 7 | 0.0547 | 11 |
| 8 | 0.0625 | 1,027 |
| 9 | 0.0703 | 17 |
| 10 | 0.0781 | 31 |
| 11 | 0.0859 | 5 |
| 12 | 0.0938 | 67 |
| 13 | 0.1016 | 5 |
| 14 | 0.1094 | 8 |
| 15 | 0.1172 | 1 |
| 16 | 0.1250 | 14 |
| 17 | 0.1328 | 2 |
| 18 | 0.1406 | 2 |
| 20 | 0.1562 | 6 |

**Percentiles, pooled** (nearest-rank):

| | min | 1 | 5 | 25 | 50 | 75 | 95 | 99 | max |
|---|---|---|---|---|---|---|---|---|---|
| scale | 0.7597 | 1.0134 | 1.5207 | 3.2421 | 10.0548 | 10.7745 | 12.3369 | 18.7451 | 27.1422 |
| absdiff | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0312 | 0.0469 | 0.0625 | 0.0938 | 0.1563 |
| rel | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0027 | 0.0063 | 0.0243 | 0.0520 | 0.0777 |

## 2. The rule on the campaign's own tests

The 31 tests are v1.0's: 30 tiles of 160 and the tail of 128, in the run order, on K18's sample. The count at which
each fires, exact, by convolution over its clusters (one session within one arm group):

| arms in the test | tests | fires at |
|---|---|---|
| unsteered | 3 | 44 of 160 |
| unsteered and valence | 1 | 42 of 160 |
| valence | 6 | 40 of 160 |
| valence and random | 1 | 36 of 160 |
| random | 19 | 36 to 37 of 160 |
| random | 1, the tail | 30 of 128 |

False pauses: 200,000 campaigns a row, each launch unit's count drawn with replacement from the report's own sorted
list of its group, so the lists both set the rule and stand for the population. At least one of the 31 tests fires in
(the test of valence and random arms together is counted with the main arms):

| the campaign's units | any test | main arms | random arms |
|---|---|---|---|
| each launch unit drawn on its own | 0.0004 | 0.0004 | 0.0000 |
| a session's units all at one quantile of their lists, the most a session can share | 0.0007 | 0.0007 | 0.0000 |
| each direction's 136 random trials at the rate of one of the report's 24 blocks, its units spread by the group's own ρ̂ | 0.0013 | 0.0006 | 0.0007 |

v1.0's own rule fires from 13 of 160 and 12 of the tail's 128. On campaigns drawn as in the first row it pauses with
chance 1.0000 (20,000 drawn), its first tile alone with 0.9687.

Power, on the first row: a fault that puts each trial above besides with chance 0.05: 0.0365; 0.1: 0.6851; 0.2:
1.0000; 0.3: 1.0000. At one in ten, the tests in the main arms alone catch it with chance 0.4702 and those in the
random arms alone with 0.4084; one in twenty is mostly missed.

## 3. Code's readings for v1.1's draft, declared now

- (a) `LOCK-s.md` itself goes to v1.1, as v0.1 went to v1.0: v1.1's part on top, v1.0's text below it unchanged, and
  every reader of the lock reads v1.1's part alone. v1.0's report is closed by v1.1's entry (the ruling of 2026-12-26,
  §5, Q1).
- (b) The rule is written once in the package, in a module the monitor, the report and the schema share, and once more
  in the analyzer, on its own. `fidelity_rule` is the report's, field for field, and the lock, the identity and the
  analyzer are each held to it.
- (c) The record keeps its form: its flags above TAU and TAU/4 are n's raw ones and descriptive. The branch's flag, on
  levels, is computed where it is used. C is the bound in the record's identity block, and a pause is decided on
  levels.
- (d) Every comparison with C is on levels and strict, the margin difference of a yoke's re-run included.
- (e) The draft carries the seat's sentence on a `fidelity-binomial` pause (raw `d5715655…133f`, §2, Q3).
- (f) v1.0's store and report are moved aside in the repository by the stage's own code, each file held to the close's
  list of record, before v1.1's first invocation (the ruling, §4.4). On the volume nothing is renamed: sitting 3 runs
  in a new copy.
- (g) G-ANL-s runs again on the restated monitor; the old artifact is kept under a dated name.

## Questions

- **Q1. The branch and the numbers.** Are they as computed, and does §4.3's first case hold, so that Code drafts v1.1?
- **Q2. The TAU/4 row (A9).** v1.0 has it on the record's raw rel, descriptive, with no sentence; the seat's Q4 (b) of
  2026-12-27 has "one level per trial for every comparison". It can drop only re-computed reads, those of 16 of a main
  arm's 160 sessions and of 4 of each direction's 40, and the pooled percentiles put the 50th at or below TAU/4 =
  0.004471 and the 75th above it. (a) it stays raw; (b) it goes to levels. Code would take (a).
- **Q3. The same report through v1.1's module.** The rule moves into a module of its own, so G-FID-s's report should
  come out of it byte for byte the same; that takes the blind records. (a) the stage's own code reads them on the
  laptop, in a window, and prints EQUAL or DIFFERS and nothing else; (b) the same as a step of sitting 3's chain; (c)
  the six stand-in runs alone. Code would take (a).
- **Q4. §3's readings.** Do they stand?

**For the PI ([decision], through the seat's routing):** v1.1's cap. Code would keep v1.0's `cap_ms: 28800000`,
measured from 0 in the fresh store. v1.1's commit and sitting 3's start stay the PI's word, each asked on its own, the
start with the price first.

*Tools (scratch, model-free): `after_run2.py` with `expect2.py` (the numbers derived again from the report's lists and
the committed unit list: `BAD 0`), `block2.py` (§1), `fp_report.py` with `sim.py` and `sim7.py` (§2), its 31
thresholds each computed again by `expect2.py`'s exact tail, and its first row and the one-in-ten fault held against
each test's exact chance (summed, 0.00039; the tests taken as independent, 0.6845). What the readable report cannot
show was not checked: the counts above the tolerance themselves need each trial's scale, which is blind.*
