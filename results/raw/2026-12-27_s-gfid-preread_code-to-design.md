# s step 11 — G-FID-s: the pre-read block for the seat (Code → design)

*n-build (Code), for the seat through the coordinating session. PI date 2026-12-27, HEAD `cb936da`. Read: the seat's
ruling on pause 0 (`2026-12-26_s-step11-pause-0-ruling_design-to-code_answers.md`, `c1897765…c85f`): its §4.1 is this
block's task, and §4.2 to §4.4 say what the numbers are for; the PI's routing of the same day
(`2026-12-26_m3-build-read-and-s-pause-0_pi-routing.md`, `1901bfff…7ceb`), items 6 to 11; WORKFLOW v2.0 §7; and n's
campaign records, only their fidelity blocks' absdiff and scale (N-pod's VERDICTS are of record at `0f3d8c0`, so these
records are open under WORKFLOW §3, rule 2). `L:` is LOCK-s.md and `Ln:` LOCK-n.md at `cb936da`; RESULTS.md is cited
by its entry and bullet. Laptop only and model-free: every figure is a scratch computation by the tools named at the
end, and the coordinating session has recomputed the figures of §2's illustration, §3, §4, §4a and §7 with code of its
own. No stage code was built, nothing ran on the box, and no record of s's campaign was read. Code adjudicates
nothing.*

## Short form

- **The set.** G-POOL's own generator (`scripts/s_pool.py`, unchanged) makes a new plan file of 200 plans (160 main,
  40 R) under new keys `s-gfid|…`. The stage runs it only at K18's positions: main sessions 52, 5, 127, … (16), and R
  sessions 16, 10, 7 and 4, each under the 24 directions. All ten arms, every read re-computed, in the campaign's
  launch order: **4,928 trials**. This is the campaign's own fidelity sample, made again on new sessions. Its 30 tiles
  of 160 and its tail of 128 hold the same arms as the campaign's tiles at the same places. The first is C 144 and Cs
  16, like pause 0's tile.
- **The set has to be generated.** No session was ever dropped: `drop_list.json` lists 39 passages. The set shares
  passages with the plan, but no session (§1).
- **The report:** §4.1's fields per trial and in total, plus k of n by arm, by session and by tile, the spread over
  sessions, the inputs for §4.2's second branch, and the lattice counts. It never holds a margin, log-prob, pick,
  visit, label or capture (§2, §5).
- **The price:** 46.6 min of the cap's measure. The stage takes 104.6 min of wall time with the captures the campaign
  takes, or 47.1 min without them: about 2.0 h of pod time before the copy-back (1.1 h without the captures). Smaller
  sets are in §7.
- **The ceiling needs a rule as well as TAU.** C = 0.25 nats is itself a level of the lattice on which bf16 logits put
  absdiff, so float jitter decides whether a trial on that level is above C. If s's label logits lie between 16 and
  32, a noise model fitted on n expects about 17 ceiling fires in the campaign from such ties alone (§4a). Compared on
  levels (§4's rule), the ties go. And on §4.2's second branch TAU_abs can land on C itself, which leaves the tile's
  test nothing to add (§4a). Q9 asks for C's branch before any number exists; Q5 keeps a tie from stopping G-FID-s.
- **Nine questions** below, and two decisions for the PI: G-FID-s's cap, and the start (price first).

## 1. The session set, and why it matches the plan's reads (§4.1)

- `data/s/pool/drop_list.json` counts d1 36, d2b 1, d3 2: 39 dropped. Each entry is a passage (run, turn, zone, role).
  The pool is BK's 160 neutral sessions of 12 passages each, of which 1,881 passages are kept. No session is dropped,
  so the set has to be §4.1's other option: sessions the pool's generator makes.
- **The generator.** The loop of `make_plans` over `make_plan`, `cells_for`, `perm`, `labels_for`, `decode_cell` and
  `reserve_for`, unchanged, with every key renamed: `s-gfid|lab|{s}`, `s-gfid|S|{s}`, `s-gfid|cell`, `s-gfid|src`; for
  R `s-gfid|lab|R{i}`, `s-gfid|S|R{i}`, `s-gfid|cell|R`, `s-gfid|src|R`. K18's own keys are `s-fid` and `s-fid|R`, and
  no tracked file outside `data/` contains `s-gfid`. A check: the same loop under the plan's own keys gives back
  `data/s/pool/plans.jsonl` exactly (all 200 plans, JSON-equal), so the set is made by the code that made the plan.
- **Prompt form and label placement match by construction.** The runner renders every read from fields that come out
  of the same functions: the 12 labels "Zone <code>"; the label pair and which is S (`labels_for`); the cell's three
  bits, which set the order of {a} and {b} in the choice prompt, the forced itinerary and the role coin
  (`decode_cell`); the reserves (the walk over sources from the session's start, taking the coin's zone's kept
  passages in order); the re-labelling (P6). The set's file has the plan file's fields (S, U, cell, coin, itinerary,
  keys, labels, order, present, reserves, s or i, set, sigma), and the stage renders it with the package's renderer
  and the template family of record. Only the random draws differ.
- **What it shares with the plan:** passages, never a session. The whole set's reserves cover all 1,881 kept passages,
  as the plan's do. The 20 sessions the stage runs reserve 360 of them, all in the plan's reserves. Their 72
  always-shown passages (each zone's first two, shown in every session because the forced itinerary visits each zone
  twice) are each always shown in some plan session too. No dropped passage is in either. What differs is every
  session: of the set's 200 combinations of label pair, S, cell and first source, none equals a plan's. The build will
  also check on the laptop, with the tokenizer only, that no read of the set renders to the same ids as a plan
  session's read.
- **Balance.** The 20 sessions are K18's positions in a cell permutation, as the campaign's own sample is, so both are
  uneven: cells {0: 2, 1: 4, 2: 5, 3: 2, 4: 2, 6: 3, 7: 2} here against {0: 3, 1: 1, 2: 2, 3: 3, 5: 6, 6: 1, 7: 4} in
  the campaign's sample; S presented first in 12 of 20 against 6 of 20; all 12 labels in both.

## 2. The arms, the report, and the spread (§4.1)

- **Trials by arm:** C, Cs, D and Ds 144 each; A and P_A 288; B and P_B 256 (read 1 is a check pair, never
  re-computed, as in K18's sample); R_A 1,728 and R_B 1,536 (96 units: 4 sessions × 24 directions, one direction at a
  time). That is 1,664 main and 3,264 R, L:1120's 4,928, arm for arm; 5,184 records in all.
- **Tiles and arms.** The launch order puts one or two arms in each tile, pause 0's tile held unsteered reads only,
  and if the rate differs by arm, one pooled p0 fits no tile (Q2).
- **The report, per trial:** launch index, arm, set session, direction, read, kind (single, shadow or steered), scale,
  absdiff, rel, above TAU, above C (absdiff > 0.25), above TAU/4 (a field the record already has), and absdiff rounded
  by Q4's rule. **In total:** pooled, by arm, by arm group (unsteered C, Cs, D, Ds; valence A, B, P_A, P_B; random
  R_A, R_B), by kind and by direction: the min, the 1, 5, 25, 50, 75, 95 and 99 % points and the max of scale, absdiff
  and rel; k of n above TAU and above C. **For the second branch:** the levels (absdiff rounded by Q4's rule) with
  their counts, TAU_abs and k′. **For the lattice (§4, §4a):** from the levels, the count at each multiple of 1/32;
  raw, the count within 1e-3 of 0.25 and the count above 0.251; on levels, the count above C; and the count of trials
  more than 1e-3 off the 1/128 grid. Each pooled, by arm and by kind (the d = 0 reads are the identity bound's).
- **How it shows tiles spreading wider than a binomial:** (i) k of n for each session within each arm, with the
  Pearson dispersion statistic over sessions, its degrees of freedom and its χ² tail; (ii) the intraclass correlation
  ρ̂ (one-way ANOVA) and the design effect 1 + (m − 1)ρ̂ for m = 9, 16, 18 and 34 (a session's trials by form, and a
  pair unit's 34); (iii) each of the 31 tiles' k beside the 0.5 % and 99.5 % points of Bin(160, p̂), at the pooled
  rate and at its own arms' rates.
- **Why it matters** (an illustration, at p0 = π = 0.18 known): if a session's trials correlate at 0.05, the chance of
  at least one false pause over the 31 tests rises from 0.172 to 0.422 for sessions of 9 trials and to 0.854 for units
  of 34, at α 0.01; at α 0.01/31, from 0.009 to 0.062 and to 0.431 (Q3).

## 3. False pauses

For n = 480 and a rate of 0.18, at least one false pause over 30 tiles and the tail has chance 0.297 (0.160 at a rate
of 0.01); at α 0.01/30 it is 0.034; and one tile catches a true rate of 0.40 against p0 0.18 at α 0.01/31 with power
0.998. The model: the campaign's true rate equals G-FID-s's; branch 1 sets p0 = (k + 1)/(n + 2) with k ~ Bin(n, π);
branch 2 sets TAU_abs at the type-1 99th percentile of a continuous absdiff (no ties; see §4), so k′ = n − ⌈0.99 n⌉;
31 tests, 30 tiles of 160 and the tail of 128. The chance of at least one false pause in the campaign:

| G-FID-s's n | branch 1, π = 0.01 | branch 1, π = 0.18 | branch 2 |
|---|---|---|---|
| (α per test) | 0.01 / 0.01/31 | 0.01 / 0.01/31 | 0.01 / 0.01/31 |
| 480 | 0.160 / 0.017 | 0.297 / 0.034 | 0.273 / 0.054 |
| 1,232 | 0.158 / 0.010 | 0.259 / 0.016 | 0.251 / 0.007 |
| 2,464 | 0.156 / 0.008 | 0.239 / 0.011 | 0.201 / 0.014 |
| 4,928 | 0.155 / 0.006 | 0.229 / 0.009 | 0.188 / 0.011 |

If p0 were known exactly, the floors would be 0.167 (π 0.01) and 0.172 (π 0.18) at α 0.01, and 0.007 and 0.009 at
0.01/31. In branch 1, α 0.01/30 differs from 0.01/31 by at most 0.0012. In branch 2 the two can fall on different
whole-number thresholds: at n = 1,232, p0 = 13/1,234 fires at k ≥ 8 under 0.01/30 and at k ≥ 9 under 0.01/31 (0.027
against 0.007), which is also why branch 2 does not fall steadily with n. **Power of one tile of 160:** branch 1 (p0 ≈
0.18) fires at k ≥ 42 at α 0.01 and at k ≥ 47 at 0.01/31; a true rate of 0.25 is caught with power 0.387 / 0.119, 0.30
with 0.870 / 0.598, 0.35 with 0.993 / 0.944, 0.40 with 1.000 / 0.998. Branch 2 (p0 ≈ 0.0104) fires at k ≥ 6 / k ≥ 8; a
true rate of 0.02 is caught with 0.103 / 0.016, 0.03 with 0.348 / 0.110, 0.05 with 0.816 / 0.551, 0.10 with 0.999 /
0.993 (Q1).

## 4. Ties

The two labels part at their second token, which is read at one position, so the row's normalizer cancels and most of
a margin's discordance is a whole number of bf16 steps of the two label logits (§4a gives the steps); the rest is a
small jitter. n's extension (Ln:1018–1028) prints this box's margins against BK's with a median difference of
0.03125010212219692 and a maximum of 0.0937508301700607 nats: 1/32 and 3/32, plus 1e-7 to 1e-6. Its "bare" stage
prints an absdiff maximum of 0.0625. n's campaign shows the whole lattice: of its 3,637 trials, 3,615 lie within 2e-5
nat of a multiple of 1/64, all but 6 of them on multiples of 1/32 up to 5/32; of those within 1.6e-5 of 1/32, 594 lie
above it and 613 below. A 99th percentile lands on such a level, and the jitter, not the backend, decides which trials
count as above it. On n's trials the type-1 99th percentile is the level 3/32: counted on levels, 18 trials lie above
it; counted raw, 36 lie above the percentile's own value and 44 above 3/32 exactly. p0 would be 19/3,639, 37/3,639 or
45/3,639. Proposed, for the seat to fix now (Q4):
- (i) round absdiff to the nearest multiple of 1/128 nat, its level, before ranking or comparing, in G-FID-s's report
  and in v1.1's monitor alike. A much finer grain fails: at 2^-16, 15 of n's 3,615 lattice trials lie more than 2^-17
  from their level (the farthest 1.9e-5), so they would land a grain off it. At 1/128 every one of them joins its
  level, and the levels of steps 1/128 and coarser (label logits of magnitude 1 or more) stay exact. n's 22 trials
  more than 2e-5 off the lattice lie at most 1.53e-3 from a multiple of 1/128, where a midpoint is 3.9e-3 away;
- (ii) TAU_abs = the type-1 99th percentile of the levels: the ⌈0.99 n⌉-th smallest, with no interpolation;
- (iii) "above" is strict on levels, level > TAU_abs, as `rel > TAU` is now. That is a raw threshold half a grain off
  the lattice, at TAU_abs + 1/256. It is counted the same way for k′, for each tile's k, and for C (§4a).

With ties at TAU_abs, k′ can be well under 1 % of n (n: 18 of 3,637), and p0 is then the rate above that level. If k′
= 0, p0 = 1/(n + 2), and at n = 4,928 a tile fires at k ≥ 2 (α 0.01) or k ≥ 3 (α 0.01/31). Branch 1 needs no such
rule, because TAU is fixed rather than taken from the sample. §3's figures for branch 2 assume no ties.

## 4a. The ceiling on the lattice

- **The step.** The reads take `out.logits` in bf16 and cast them to float32 afterwards (`valence_core/s/primitive.py`
  lines 403, 412 and 423). s's labels are n's "space" tails (`valence_core/s/render.py:13`): three tokens each in
  `data/n/ids/labels.json`, the first shared by all 12, the second different for each. So a discordance is d_S − d_U
  in steps of the two label logits: 1/32 nat for a logit in [4, 8), 1/16 in [8, 16), 1/8 in [16, 32).
- **C came to s inherited.** C = 0.25 nats, the fidelity ceiling and the identity bound alike, came from n with TAU
  (L:1082–1083). The seat's ledger (99) names TAU and p0; C was carried the same way. n set C on its own box
  (A-n2:24): C = max(0.25, 2 × the largest discordance), because "no bf16 realization of either path reaches it". On
  n's campaign that held: the largest absdiff is 0.15625 (5/32), and none lies within 1e-3 of 0.25 or above it. On s's
  apparatus, pause 0's tile has 0 of 160 above C (the ruling's §1).
- **Where it can fail.** 0.25 is itself a level. If s's label logits lie in [16, 32), the step is 1/8, and two
  opposite one-step flips give exactly 1/4, where a strict ">" is decided by the jitter, as at 1/32 and 1/16 in n. A
  noise model has each label's logit rounded to its step, with the cached and fresh values differing before rounding
  by a normal error, the two labels independent, fitted on n. At the step 1/8 it puts 0.70 % of trials at 1/4, half of
  them above C. That is 0.35 % a trial: 17.2 ceiling fires expected in 4,928 trials, none in the first 160 with chance
  0.57, and 21.5 % of trials with any discordance. The campaign's tile had 29 of 160 above TAU, which fits (29 or
  fewer has chance 0.17 at 21.5 %), though a tile at the step 1/16 with larger scales could show it too. With twice
  n's error: 1.4 % a trial, about 69 expected, none in 160 with chance 0.11. At the step 1/16: none at n's error,
  0.015 % a trial (0.7 in 4,928) at twice it. Two implementations, one by the coordinating session and one by n-build
  with the step's distribution in closed form, give the same figures. It is a model, not a measurement: its error is
  n's, carried to a coarser step. Which binade s's labels sit in is in the blind records only; G-FID-s measures it.
- **On levels, the ties at 1/4 go.** Compared on levels and strict (§4), a discordance of exactly 1/4 is not above C;
  three steps of 1/8 or more are. The model then expects none in 4,928 trials, or 0.06 at twice the error.
- **On §4.2's second branch, TAU_abs can land on C.** That branch applies when more than 1/4 of the trials are above
  TAU. At the step 1/8 the model reaches that rate only when the error is about 1.2 times n's or more (each
  discordance counted as above TAU, as it is at scales under 7 nats), and there about 1 % of the trials sit at 1/4
  nat, so the 99th percentile is the level 1/4 itself with chance 0.49 (0.87 at 1.3 times n's error, 1.00 at 1.5; n =
  4,928). Then TAU_abs = C: a trial above TAU_abs has already paused the campaign at the ceiling, and the tile's test
  adds nothing. Q9's (b) rules it out, because C is then at least twice the largest level; (a) and (c) do not.
- **What a count can show.** The ceiling and the identity bound pause at a single read, and they are one number
  (L:1090; n's `check_stage_identity` holds them equal with C ≥ 0.25, `valence_core/n/schema.py:855–862`). With none
  above C, G-FID-s bounds the rate a trial (one-sided 95 %) at 0.62 % for 480 trials, 0.24 % for 1,232, 0.12 % for
  2,464 and 0.061 % for 4,928: about 31, 12, 6 and 3 in a campaign of 4,928. Pause 0's 0 of 160 bounds it at 1.85 %,
  about 91. For a count to show that a single-read pause false-fires over 4,928 trials with chance at most 0.05 (a
  rate under 1.04e-5), G-FID-s would need about 288,000 trials with none above C. So a single-read ceiling rests on
  A-n2:24's structural argument, and G-FID-s tests that argument: the levels it finds, and any above C. If the model
  holds, G-FID-s finds a raw absdiff above 0.25 with chance 0.81 at 480 trials, 0.99 at 1,232 and nearly 1 at 2,464 or
  more.

## 5. Blinding

The steered arms on 20 new sessions in the plan's form are a small copy of the contrast, and so are C against Cs and D
against Ds. Margins or picks read there would show s's effect before its VERDICTS. Proposed (Q7):
- The records (margins, log-probs, picks and the visits they lead to) stay in the stage's own store, in a new folder
  on the volume outside the repository, as G-TIME-s's did ("its records blind; review 1's finding 7"). They come back
  by name and sha256 only, into `data/s/ckpt/gfid/`, which §3.2's `data/*/ckpt` already makes blind, and nobody opens
  them before s's VERDICTS. The capture arrays stay on the volume (D2).
- What can be read: the report and a summary (counts and durations), which the stage writes on the box from the
  records, and the stage's stdout through the drivers' blind printer. The report holds none of the fields above.
- Scale is symmetric in S and U: it shows how sure a read was, never which way it leaned. §4.1 asks for it per trial.

## 6. The code path, the lock, the identity, the writes

- **The read is the runner's own**, through the driver's `run_stage` as G-TIME-s ran it, with the primitive unchanged:
  `prefill` (cache on, one logit row kept), then `continue_label` for S and for U through the cache, which is the
  margin of record, then the fresh pass `full(ids, label)` for each label with the cache off; n's `fidelity_numbers`
  gives absdiff, scale, rel, above TAU and above TAU/4. That is K18's path; nothing is copied or rewritten. One
  difference from the campaign: no unsampled read runs between two trials. Code expects that to change nothing, on the
  box's determinism characterization (respawn (ii)).
- **What gets built after the seat's read** (model-free, self-tested on the laptop, one package commit before the
  sitting): a stage `gfid` in STAGES with FIDELITY_REASON "sample"; the set's plan file, committed; the units, which
  are the campaign's run order at K18's positions; the report writer, which also computes the levels (Q4); and, in
  this stage only, the binomial monitor made descriptive and the ceiling's and the identity bound's pauses taken on
  levels (Q5). Untouched: the primitive, the read, n's code and v1.0's rule constants.
- **The identity:** s-identity-v3 as `stage_identity` builds it, with stage `gfid`; plans_sha256 is the set's file
  (allowed, since `gfid` is not a pinned stage); fid_sample is K18's lists, so `assert_lock_pins` holds unchanged;
  run_order_sha256 is the campaign's (a subset of it runs, as with G-TIME-s); fidelity_rule is v1.0's;
  backend_identifier and pod_id are what the box gives; cap_ms is the PI's.
- **The lock (Q8):** proposed, LOCK-s v1.0 as committed, its sha256 the identity's `lock_sha256`, as G-TIME-s ran
  under v0.1's. The stage is declared by §4.1, this block and the seat's read; no lock text changes before it.
- **Writes:** on the volume, a new folder outside the repository holds the store, the arrays, `gfid_report.json`,
  `gfid_summary.json`, `copyback.sha256` (every file by name and sha256, no capture array) and `gfid.end`, which names
  them. Committed before the pod stops (ledger 27): the records to `data/s/ckpt/gfid/` (§5), the report and summary to
  `data/s/gfid/`, and the end line, the copy-back list and the stdout to `results/raw/`.

## 7. Reads, minutes and the sitting

By G-TIME-s's formula of record (RESULTS.md, G-TIME-s's entry, the bullet "The formula of record"), with every run
session sampled: duration = N × own_X × (1 + q × rho). Wall time adds 9 appends a session (3,431.6 ms each with a
capture, on A and R_A; 5.42 ms without) and 2.632 ms a record. Pod time adds sitting 2's 939 s from the pod's start to
the chain's launch and a 40.5 s load, and stops before the copy-back. It leaves out the chain's own steps before the
stage, under 3 min at sitting 2.

| set (at K18's positions) | trials | records | cap's measure | stage wall, captures on / off | pod, on / off |
|---|---:|---:|---:|---:|---:|
| c: 16 main + 4 R × 24 | 4,928 | 5,184 | 46.6 min | 104.6 / 47.1 min | 2.02 / 1.06 h |
| b: 8 main + 2 R × 24 | 2,464 | 2,592 | 23.3 min | 52.3 / 23.5 min | 1.14 / 0.66 h |
| a: 4 main + 1 R × 24 | 1,232 | 1,296 | 11.6 min | 26.2 / 11.8 min | 0.71 / 0.47 h |
| floor: 2 main + 1 R × 8 | 480 | 504 | 4.5 min | 9.7 / 4.6 min | 0.43 / 0.35 h |

The smaller sets take K18's draws in order: b the first 8 main and first 2 R sessions, a the first 4 and 1, the floor
the first 2 and 1 under the first 8 directions.

**Code would run c, all 4,928 trials.** (1) Its tiles are the campaign's tiles, arm for arm and in order, so the seat
can see how the monitor would behave on this box, tile by tile, under either branch. (2) Its n per arm is the
campaign's own sample's, which a p0 per arm would need (Q2). (3) p0 is least uncertain: at α 0.01/31 the chance of a
false pause is 0.009 (branch 1) and 0.011 (branch 2), against 0.034 and 0.054 at 480. (4) With none above C, c bounds
the ceiling's rate at 0.061 % a trial (about 3 in the campaign), against 0.62 % (about 31) at 480 (§4a). Over the
floor, c costs 42.1 min more of the cap's measure and 94.9 min more stage wall with the captures (42.5 min without).

**The sitting,** as sitting 2's: the PI's word, with the price first; the pod session starts `emw1e4embiwe9b`, held
EXITED; the restart test, respawn (i) and (ii); `site` only if the box changed (the ruling's §5); the chain's sync,
copy, set, probe and preflight; the stage; the copy-back by name and sha256, and the commit before the stop; the
auto-stop after a clean copy-back, if the grant quotes the PI's standing word. The hourly price is the pod session's
to state when it asks; it is not in the committed raws.

## 8. LOCK-s v1.1, in ten lines

1. `fidelity_rule` by §4.2's branch: tau or TAU_abs, `tolerance_unit` (new), p0 from G-FID-s's k of n (or k′), α by
   Q1, per arm group by Q2, levels by Q4; C and the identity bound by Q9.
2. The package: schema's constants, `check_identity` (IDENTITY_SCHEMA bumped), the runner's "above" test, monitor.
3. The analyzer's restatement and LOCK_LINE ("lock: LOCK-s v1.1"); G-ANL-s re-run, its new artifact beside the old.
4. §9's pins: the package's, the closure's and the driver's sha256s measured again; launch set v3 sealed.
5. The cap: v1.1's own `cap_ms`, the PI's; its measure starts at 0 unless the PI carries v1.0's 469,653 ms over.
6. Repository: `data/s/ckpt/campaign` and `data/s/reports/campaign.json` moved aside to an archive path by a commit of
   record in a window, unopened and named in no argv, their blob ids in v1.1's entry.
7. Volume: sitting 2's store and arrays renamed aside, not deleted, so v1.1 writes a fresh identity (§4.4).
8. Sitting 3 in v1.0 §8's form from read 1, on G-FID-s's box (Q8): the restart test, `site` if the box changed.

## Questions

- **Q1. α across the campaign's 31 tests.** (a) 0.01 per tile, as locked (L:1084): at the calibration's own rate, the
  campaign then false-pauses with chance 0.16 to 0.30 (§3). (b) 0.01/31, over 30 tiles and the tail: about 0.01 at n =
  4,928, at a cost in power for small shifts (branch 1 at 0.25: 0.387 → 0.119; branch 2 at 0.03: 0.348 → 0.110), while
  a shift to 0.40 or to 0.10 is still caught in one tile (0.998, 0.993). Either way it changes v1.1's rule, so it must
  be fixed before G-FID-s has numbers.
- **Q2. One p0, or one per arm group?** (a) one pooled p0, as §4.2 is written; (b) one per arm group (unsteered,
  valence, random: 576, 1,088 and 3,264 trials in c), a tile spanning two groups tested exactly against the sum of
  their binomials; the cost is that each p0 rests on fewer trials; (c) (b) only if the groups differ by a declared
  test (for example χ² on the 3 × 2 table at 0.01), otherwise (a). And does §4.2's branch follow the pooled rate or
  each group's?
- **Q3. The spread.** (a) descriptive only; or (b) declared now: if a group's dispersion statistic has a χ² tail ≤
  0.01, the tile's threshold comes from a beta-binomial with G-FID-s's ρ̂ and the campaign's session structure; the
  cost is a fitted number in the lock, and less power.
- **Q4. Ties.** §4's form: levels at 1/128 nat, the type-1 99th percentile of the levels, and "above" strict on
  levels, which is a raw threshold half a grain off the lattice; or another form?
- **Q5. The stage's own monitors.** Proposed: in `gfid` the binomial monitor counts but never pauses (under v1.0's p0
  = 1/26 the stage would otherwise stop at its first tile whenever its rate is of the campaign's order); the ceiling
  and the identity bound pause only on levels (Q4's rule), so that a tie at 0.25 cannot stop the stage that measures
  it, and their raw counts are reported either way; nonfinite, rendering and round-5 mismatch keep their pauses. Kept
  raw, as in LOCK-s v1.0, the ceiling would stop the stage at its 199th trial (median) under §4a's model at the step
  1/8; counted only, it would never stop it.
- **Q6. Size and captures.** c, b, a or the floor (§7; the ceiling's bounds in §4a bear on it)? And the captures as
  the campaign takes them (the same path; 57.5 min more stage wall in c), or off (a stage switch: the read's numbers
  do not depend on them, which a test pinned before the start would show)?
- **Q7. Blinding.** Are the records blind until s's VERDICTS, as §5 proposes, although §4.1 says "readable in full"?
  And scale per trial by arm, as §4.1 asks, or binned?
- **Q8. Lock, identity and box.** Under LOCK-s v1.0 as committed, with §6's identity, or an ADDENDUM-s committed
  first? And does "this box" in §4.1 bind sitting 3 to G-FID-s's backend, so that a change of box means running
  G-FID-s again?
- **Q9. The ceiling's branch, written before the numbers,** as §4.2 is for TAU (§4a). (a) C = 0.25 as ruled, compared
  on levels and strict (Q4): a single-read pause while no level of G-FID-s lies above it, and (c) if one does. (b) n's
  form, re-measured on G-FID-s: C = max(0.25, 2 × its largest level), on levels and strict; it keeps C above TAU_abs
  whatever the numbers are; the cost is a larger C if that level is above 1/8 (0.5 under §4a's model at the step 1/8),
  which leaves a smaller cache-path defect to the binomial alone. (c) A measured base rate (rule 21): C binds by an
  exact binomial against p0 = (k_C + 1)/(n + 2) from G-FID-s's count above C, not at a single read. The identity bound
  moves with C in each. Under (a) or (c), what does §4.2's second branch do if TAU_abs lands on C (§4a)? And is
  G-FID-s's size set with C in mind as well as the tile (Q6)?

**For the PI ([decision], through the seat's routing):** G-FID-s's cap in the cap's measure (46.6 min estimated for c;
G-TIME-s's cap was 28,800,000 ms), and the start on the PI's word, with the hourly price first.

*Tools (scratch, model-free): `fid_set_v2.py` → `fid_set_v2.json` (the set, the plan's reproduction, K18's subset);
`fp_v3.py` → `fp_v3.out` (the model; §2's illustration); `fid_exact_v1.py` to `fid_exact_v4.py` → `.out` (§3's table,
power and α forms, at full precision, rounded once); `fid_cost_v1.py` → `fid_cost_v1.out` (§7); `fid_misc_v1.py` →
`fid_misc_v1.out` (§4's k′ = 0, §7's pod hours); on n's records, `fid_n_check_v1.py` and `fid_n_check_v2.py` → `.out`
(§4's lattice, jitter and percentile counts; §4a's n figures); `fid_cmodel_v1.py` → `.out` (§4a's model, n-build's
implementation); `fid_cbound_v1.py` → `.out` (§4a's bounds); the coordinating session's `model.py` and `n_absdiff.py`,
copied unchanged and re-run (their outputs give its figures). n-build's `fid_check_v3.py` checked the figures against
these. The coordinating session's own recomputation is `check1.py` to `check3.py`, which also give §4a's figures on
TAU_abs and the tile's 0.17.*
