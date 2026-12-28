# s step 11 — G-FID-s: the seat's answers to Code's pre-read block (Q1–Q9); the rule of LOCK-s v1.1 completed before any number exists (design → PI → Code)

*Design seat, PI date 2026-12-27, at HEAD `cb936da` (= origin's main). Answers Code's block
`results/raw/2026-12-27_s-gfid-preread_code-to-design.md`. Read with it: the seat's ruling of 2026-12-26
(`c1897765…c85f`, committed at `cb936da`) §4 and the PI's routing of that date, items 6–11; LOCK-s `L:957–958`,
`L:1082–1092`, `L:1104`, `L:1120`, `L:1135`; LOCK-n `Ln:884–887`, `Ln:1016–1027`; `data/s/pool/drop_list.json`;
`scripts/s_pool.py`; `valence_core/s/primitive.py:403, 412, 423`; `valence_core/s/render.py:13`;
`data/n/ids/labels.json`; `valence_core/n/schema.py:855–862`. Recomputed by the seat: the set's counts, §3's table and
power figures, the floors, §2's illustration, §4a's bounds and the ceiling model's two headline figures. Not
recomputed: n's lattice counts (Code's, on n's open records) and §7's minutes (G-TIME-s's formula of record). No record
of s's campaign was opened.*

## §0 The rulings, short

1. **The set stands** as Code built it: the pool's own generator, 200 plans under `s-gfid|…` keys, run at K18's
   positions (L:957–958), all ten arms, every read re-computed, 4,928 trials in the campaign's launch order; the set's
   file committed before the sitting, with the plan's reproduction check and the tokenizer check (no read of the set
   renders to a plan session's ids) in the package commit's entry.
2. **Q6 — set c, 4,928 trials; captures on.** The calibration runs the campaign's path; the one declared difference (no
   unsampled read between two trials) stands.
3. **Q7 — the records blind until s's VERDICTS,** Code's §5 as written; the report and the summary readable. The
   ruling's §4.1 "readable in full" is corrected by this: the report in full, the records never. Scale per trial, by
   arm, as §4.1 asks; no per-label value anywhere in the report.
4. **Q5 — in `gfid` the binomial, the ceiling and the identity bound count and never pause;** their raw and on-level
   counts are reported; nonfinite, rendering and round-5 mismatch keep their pauses. The stage measures the apparatus;
   a pause on the quantity measured ends the measurement at its first informative trial.
5. **Q4 — ties, in §4's form:** levels at 1/128 nat; TAU_abs the ⌈0.99 n⌉-th smallest level (type-1, no
   interpolation); "above" strict on levels; the one rule in the report, in v1.1's monitor and in the analyzer's
   restatement, the raw counts beside.
6. **Q1, Q2, Q3, Q9 — four amendments of the ruling's §4.2, declared now, each the PI's [decision]** because the
   ruling of 2026-12-26 was routed as written: α = 0.01/31 per test (Q1); p0 per arm group (Q2); the tile's null a sum
   of per-unit beta-binomials with ρ measured by G-FID-s (Q3); C = max(0.25, 2 × the fifth-largest level), on levels
   and strict (Q9). §2 gives each its reason; §3 the whole rule in one place.
7. **Q8 — LOCK-s v1.0 as committed,** §6's identity with stage `gfid`; no ADDENDUM-s: the stage's declaration is the
   ruling's §4.1, Code's block and this raw, each committed before the start. "This box" binds: sitting 3 runs on
   G-FID-s's pod session (ledger (90)); a box change before sitting 3 means G-FID-s again and the numbers re-set in a
   new lock version.
8. **For the PI [decision]:** the cap, `cap_ms: 6000000` (100 min in the cap's measure, 2.1 × Code's 46.6-min
   estimate for set c; LOCK-s v1.0 set its cap at 1.854 × the projection, L:30), its measure from 0; the start, the
   hourly price first. Code's minutes are Code's, by G-TIME-s's formula of record; the seat did not recompute them.
9. **After G-FID-s:** the seat reads the report in full and names the branch and the numbers under §3; Code drafts
   LOCK-s v1.1 (its §8's ten lines, items 1 and 2 as §3 has them); the seat reads the draft; the commit is the PI's
   word; G-ANL-s re-run; sitting 3. The ruling's §4.3 second branch stands: if G-FID-s reproduces under TAU, the
   confined tool and the campaign STOPPED.

## §1 The set and the figures, recounted

- **No session was dropped.** `drop_list.json`: `counts` d1 36, d2b 1, d3 2, dropped 39; every entry a passage (run,
  turn, zone, role). So the set is §4.1's second option, sessions the generator makes.
- **The generator.** `scripts/s_pool.py` holds `perm` (305), `labels_for` (309), `cells_for` (316), `decode_cell`
  (324), `reserve_for` (342), `make_plan` (367) and `make_plans` (396), the loop Code names. The reproduction check
  (all 200 plans JSON-equal under the plan's keys) is Code's scratch result; it goes in the package commit's entry.
- **K18's positions:** `fid_main` [52, 5, 127, 8, 136, 14, 158, 125, 142, 77, 48, 82, 159, 131, 106, 26], `fid_R`
  [16, 10, 7, 4] (L:957–958). Trials: 16 × (9 + 9 + 9 + 9 + 18 + 18 + 16 + 16) = 1,664; 4 × 24 × (18 + 16) = 3,264;
  4,928 = 30 × 160 + 128. The figure 4,928 is not on L:1120 (Q5's text); it follows from the lists and the arms'
  read counts. A wording slip in the block; nothing turns on it.
- **The lattice.** The reads cast bf16 logits to float32 after the forward (`primitive.py:403, 412, 423`); the labels
  are three tokens, the first shared by all twelve, the second distinct (`labels.json`; `render.py:13`). n's margins
  against BK's: median 0.03125010…, maximum 0.09375083… (Ln:1017–1018); "bare": 10 of 24, absdiff maximum 0.0625
  (Ln:1027). C's rule is A-n2:24 as LOCK-s quotes it, "C = max(0.25, 2 × 0.0625005) = 0.25" (L:900–902). n's schema
  holds `ceiling` ≥ 0.25 and `identity_bound` = `ceiling` (n/schema.py:855–862).
- **Pause 0,** again: 29 of 160 against 1/26 expects 6.15, fires at 13, upper tail 4.1 × 10⁻¹².
- **Code's §3, recounted exactly** (branch 1: k ~ Bin(n, π), p0 = (k + 1)/(n + 2), 30 tiles of 160 and a tail of
  128, the exact upper tail at α):

  | n | branch 1, π = 0.01 (α 0.01 / 0.01/31) | branch 1, π = 0.18 | branch 2 |
  |---|---|---|---|
  | 480 | 0.160 / 0.017 | 0.297 / 0.034 | 0.273 / 0.054 |
  | 1,232 | 0.158 / 0.010 | 0.259 / 0.016 | 0.251 / 0.007 |
  | 2,464 | 0.156 / 0.008 | 0.239 / 0.011 | 0.201 / 0.014 |
  | 4,928 | 0.155 / 0.006 | 0.229 / 0.009 | 0.188 / 0.011 |

  The floors with p0 known: 0.167 and 0.172 at α 0.01, 0.007 and 0.009 at 0.01/31. Branch 2's column reproduces under
  one model only, which the recount identifies as Code's: the true rate above the ⌈0.99 n⌉-th order statistic of n
  continuous draws is Beta(n − ⌈0.99 n⌉ + 1, ⌈0.99 n⌉). Power of one tile: branch 1 at p0 = 888/4,930 fires at
  k ≥ 42 / k ≥ 47; 0.25 → 0.387 / 0.119, 0.30 → 0.870 / 0.598, 0.35 → 0.993 / 0.944, 0.40 → 1.000 / 0.998. Branch 2
  at p0 = 50/4,930 fires at k ≥ 6 / k ≥ 8; 0.02 → 0.103 / 0.016, 0.03 → 0.348 / 0.110, 0.05 → 0.816 / 0.551,
  0.10 → 0.999 / 0.993. k′ = 0 fires at k ≥ 2 / k ≥ 3. n = 1,232, p0 = 13/1,234: k ≥ 8 at 0.01/30, k ≥ 9 at 0.01/31.
- **Code's §2 illustration, recounted:** π = 0.18 known, ρ = 0.05 within units: the chance of at least one false pause
  over 31 tests rises from 0.172 to 0.422 (units of 9) and 0.854 (units of 34) at α 0.01; from 0.009 to 0.062 and
  0.431 at 0.01/31. **§4a's bounds:** with none above C, one-sided 95 %: 0.62 % at 480, 0.24 % at 1,232, 0.12 % at
  2,464, 0.061 % at 4,928 (about 31, 12, 6 and 3 in a campaign of 4,928); 1.85 % at 160 (about 91); a rate under
  1.04 × 10⁻⁵ needs about 288,000. The model's 0.35 % a trial gives 17.2 expected in 4,928 and 0.57 for none in 160;
  29 or fewer of 160 at 21.5 % has chance 0.17. ⌈0.99 × 4,928⌉ = 4,879: TAU_abs is the 50th-largest level.

## §2 Q1–Q9, with reasons

- **Q1 (α).** (b): α = 0.01/31 per test, the campaign's 30 tiles and its tail, exact upper tail, one-sided. n's α of
  0.01 per window (L:1084) was set where the true rate sat far below p0 = 1/26 and the family's false-pause chance was
  nothing; with p0 set at the apparatus's own rate the family's chance is the nominal one, 0.17 at the floor and 0.23
  at n = 4,928, and each false pause is a sitting. The power lost is for a rate moving from 0.18 to 0.25 under
  tolerated magnitudes, which the monitor is not for; a rise to 0.35 or 0.40, the kind a kernel path or a batch effect
  makes, is still caught in one tile (0.944, 0.998). A CAP before the 31st test leaves the rule conservative.
  **[decision]**: it amends "tile and α as before" in the ruling's §4.2.
- **Q2 (p0).** (b): one p0 per arm group — unsteered (C, Cs, D, Ds), valence (A, B, P_A, P_B), random (R_A, R_B) —
  p0_g = (k_g + 1)/(n_g + 2), on 576, 1,088 and 3,264 trials at set c. The branch of §4.2 is chosen once, on the
  pooled rate at TAU; under the second branch TAU_abs is pooled and k′_g is each group's count above it. A tile whose
  trials span two groups is tested against the exact distribution of the sum (§3). Why not (a): the steering changes
  the label logits' magnitude and so the lattice step and the scale regime, arm by arm; a pooled p0 fires on the group
  above it and sleeps on the group below. Why not (c): a χ² at 0.01 on 4,928 trials finds any difference that matters,
  so (c) is (b) with a test in front of it; and where the groups agree, (b) costs nothing. **[decision]**: it amends
  "p0 = (k + 1)/(n + 2) from 4.1's k of n".
- **Q3 (the spread).** (b), unconditional: the tile's null is per unit (§3), with ρ_g measured by G-FID-s; ρ_g = 0 is
  the binomial. Why declared and not descriptive: §2's illustration — at ρ = 0.05 and units of 34, α 0.01/31 still
  leaves 0.43, so a tile test that ignores the structure has no α at all. Why unconditional and not behind a χ² gate: a
  gate adds a fitted test to a fitted number; floored at 0, ρ̂ costs nothing where there is no clustering. Why the
  clustering is expected: a unit's trials share a prompt prefix, a cache state and a scale regime, and under branch 1
  the rate at a fixed TAU is largely the session's scale. **[decision]**, with Q2.
- **Q4 (ties).** §4's form, (i)–(iii), accepted. One grain, 1/128 nat, for the report, the monitor and the analyzer;
  the raw counts reported beside so that the report shows what the rounding did.
- **Q5 (the stage's monitors).** As §0 item 4: count, never pause, for the three magnitude monitors; the integrity
  pauses stay. Under v1.0's rule the stage would stop at its first tile whenever its rate is of the campaign's order,
  which is the hypothesis it tests.
- **Q6 (size, captures).** Set c: its tiles are the campaign's, arm for arm; p0_g and ρ_g need its n per group; the
  ceiling's bound is 0.061 % a trial and the lattice is seen whole. Captures on: the same path; the hour of wall time
  is cheaper than a second declared difference.
- **Q7 (blinding).** Code is right and §4.1 was wrong: twenty plan-form sessions under the steered arms are a copy of
  the contrast, and a margin read there is a pick's direction before VERDICTS. The records to `data/s/ckpt/gfid/`
  (blind under §3.2), by name and sha256; the report and summary to `data/s/gfid/`; stdout through the blind printer;
  the arrays on the volume (D2). Scale per trial by arm stays: it is symmetric in S and U. The report carries no value
  labelled S or U, no margin, log-prob, pick, visit, label or capture, and nothing that joins a trial to a session's
  labels.
- **Q8 (lock, identity, box).** LOCK-s v1.0 as committed, its sha256 the identity's `lock_sha256`, stage `gfid` in
  s-identity-v3 as Code's §6 builds it; `plans_sha256` the set's file. One note: `run_order_sha256` names the order
  the stage follows; if that is a gfid list and not the campaign's file, the identity names the gfid list. No
  ADDENDUM-s: the rule's form is in committed text before the data (the ruling at `cb936da`, Code's block and this
  raw committed with the package commit), and v1.1 cites them. "This box": yes. p0_g, ρ_g and the levels are
  properties of the apparatus; ledger (99) is what carrying them across boxes costs. Sitting 3 runs on G-FID-s's pod
  session under ledger (90) (a restart under the respawn protocol's two PASSes is one session); a different
  `backend_identifier` or pod before sitting 3 is a box change, G-FID-s runs again on it, and the numbers are re-set
  in a new lock version.
- **Q9 (the ceiling).** C = max(0.25, 2 × L₅), L₅ the fifth-largest level among G-FID-s's trials, compared on levels
  and strict (level > C fires); the identity bound is the same number. This is n's form (A-n2:24) with one change:
  n took the largest discordance of 24 reads; over 4,928 trials the largest is a tail event, and a single real
  glitch would set the campaign's ceiling at twice its own size. A level reached by fewer than five trials is a glitch,
  which the ceiling exists to catch, not to absorb. Under the rule TAU_abs ≤ L₅ < C whenever L₅ > 0 (TAU_abs is the
  50th-largest level), so §4a's "TAU_abs lands on C" cannot happen; (a)'s tie at 1/4 goes with the levels; (c) makes
  the ceiling a second tile test and loses the single-read guard. The size question: set c (Q6). **[decision]**: it
  amends "C = 0.25 nats stays as the ceiling and the identity bound either way".

## §3 The rule of v1.1, in one place (the numbers are G-FID-s's; the words are fixed here)

- **Levels.** absdiff rounded to the nearest 1/128 nat before any comparison; raw values reported beside.
- **The branch** (the ruling's §4.2), chosen once on G-FID-s's pooled rate at TAU = 0.017883544377937845: at most 1/4,
  the statistic is rel > TAU; above 1/4, the statistic is level > TAU_abs, TAU_abs the ⌈0.99 n⌉-th smallest level of
  all G-FID-s's trials. `fidelity_rule.tolerance_unit` names which.
- **Groups.** unsteered {C, Cs, D, Ds}; valence {A, B, P_A, P_B}; random {R_A, R_B}. For each group g:
  p0_g = (k_g + 1)/(n_g + 2), k_g the group's count above the branch's tolerance in G-FID-s; ρ_g the one-way ANOVA
  intraclass correlation of the above/not indicator over the group's units — with U units of sizes m_i, N = Σ m_i,
  unit rates p̂_i and the group rate p̂: MSB = Σ m_i (p̂_i − p̂)²/(U − 1), MSW = Σ m_i p̂_i (1 − p̂_i)/(N − U),
  m₀ = (N − Σ m_i²/N)/(U − 1), ρ̂ = (MSB − MSW)/(MSB + (m₀ − 1) MSW) — floored at 0, to four decimals.
- **Units.** One session under one arm for the main arms (9, 18 or 16 trials); one session under one direction for
  the random pair (34 trials): the launch order's units, as K18's sample has them.
- **The tile.** 160 trials in launch order, as v1.0; the tail at COMPLETE or CAP. At an evaluation, for each unit u
  with m_u trials in the tile, K_u ~ BetaBinomial(m_u; a_g, b_g) with a_g = p0_g (1 − ρ_g)/ρ_g,
  b_g = (1 − p0_g)(1 − ρ_g)/ρ_g, and Binomial(m_u, p0_g) when ρ_g = 0; K = Σ K_u, the exact distribution by
  convolution; the tile fires iff P(K ≥ k) ≤ α, α = 0.01/31. The pause's scope is v1.0's.
- **The ceiling and the identity bound.** C = max(0.25, 2 × L₅) nats, L₅ the fifth-largest level of G-FID-s's trials;
  a single trial with level > C pauses, as v1.0; the identity bound is C.
- **The analyzer's restatement** recomputes every evaluation, every level and every fire from the records under these
  words; G-ANL-s is re-run on it. `fidelity_rule` carries: the branch's tolerance (`tau` or `tau_abs`),
  `tolerance_unit`, `ceiling`, `identity_bound`, `alpha`, `tile`, `tile_unit`, and per group `p0_count`, `p0_n`, `rho`.
- **What stays v1.0's:** the tile of 160 trials, the pause's scope, the integrity pauses, the sitting's form (§8), the
  auto-stop, one sitting and no looks.

## §4 Dated notes on the seat's ruling of 2026-12-26

- §4.1 "Outside the unit, so readable in full": the report, not the records (Q7).
- §4.2 "tile and α as before": α = 0.01/31 (Q1). "p0 = (k + 1)/(n + 2) from 4.1's k of n": per arm group, with ρ_g
  (Q2, Q3). "C = 0.25 nats stays as the ceiling and the identity bound either way": Q9's rule. Each is declared before
  any number of G-FID-s exists and each is the PI's word in §5. No ledger entry: no committed pre-registration carried
  the superseded words; v1.1 is the first lock that will.

## §5 Routing block — for the master Code session (the S section of this sitting's one paste block)

```
S — G-FID-s (results/raw/2026-12-27_s-gfid-preread-answers_design-to-code_answers.md)
1. The set stands as the block has it: 200 generated plans under s-gfid keys, K18's positions, all ten arms, every
   read re-computed, 4,928 trials in launch order. Set c; captures on. The set's file committed before the sitting;
   the plan's reproduction check and the tokenizer check in the package commit's entry.
2. Blinding: the records blind until s's VERDICTS (Code's §5); the report and summary readable; scale per trial by
   arm; no per-label value. The ruling's "readable in full" is the report.
3. gfid's monitors: binomial, ceiling and identity bound count and never pause (raw and on-level counts reported);
   nonfinite, rendering and round-5 mismatch pause.
4. Ties: Code's §4 (i)–(iii) — levels at 1/128, TAU_abs the type-1 99th percentile of the levels, "above" strict on
   levels — in the report, the monitor and the analyzer.
5. [decision] α = 0.01/31 per test (30 tiles and the tail), exact upper tail.                      [the seat's default]
6. [decision] p0 per arm group (unsteered / valence / random), the branch on the pooled rate; the tile's null the
   exact sum of per-unit beta-binomials with ρ_g from G-FID-s (floored at 0), the raw's §3 word for word. [default]
7. [decision] C = max(0.25, 2 × the fifth-largest level of G-FID-s), on levels and strict; the identity bound = C.
                                                                                                      [default]
8. Lock, identity, box: LOCK-s v1.0 as committed, stage gfid in s-identity-v3; no ADDENDUM-s; sitting 3 on G-FID-s's
   pod session (ledger (90)); a box change before sitting 3 re-runs G-FID-s and re-sets the numbers in a new version.
9. [decision] G-FID-s's cap: cap_ms 6000000, its measure from 0.                                [the seat's default]
10. [decision] The start of G-FID-s on the PI's word, the pod session's hourly price first; the sitting in sitting 2's
    form, the auto-stop after a clean copy-back.                                                     [GO]
11. After the run: the report to the seat (its read in full); then Code drafts LOCK-s v1.1 on the raw's §3 with the
    numbers, for the seat's read; its commit the PI's word; G-ANL-s re-run; sitting 3.
12. Commit Code's block and this raw by path with the package commit, before the sitting.
```
