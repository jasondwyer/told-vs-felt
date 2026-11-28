# n — PROPOSAL-n N-pod — VERDICTS, the seat's read: (REPLICATED, DETECTABLE, SPECIFIC, PASS, PASS) stands; the full read of the 138 cells and G-CAL-n's turns (design → code)

*Design seat, PI date 2026-11-28, the thread's second sitting. It is m:318's "the reads" for N-pod — the seat's full read after the analyzer's output, as n:130 orders it and raw (D) §5 item 2 placed it — and it answers the VERDICTS entry at `0f3d8c0` (RESULTS.md R:217–550 at HEAD `b2052cd`; n v0.2 §8 step 15, n:159; the entry n:161 names), its secondary-DVs entry (R:551–623), its three dated notes (R:379–390) and its departures (R:419–549). Read whole: the two entries; the outputs of record `data/n/verdicts/N-pod_VERDICTS.json` (`4f29f294252cf7802f4727ed8e3e34705876d477c0848f50186f9a87ec4c68c0`) and `N-pod_secondary.json` (`4133c48b9941d6733496be770cf84b9fe07b6e8e1575682e97a77e38db889c05`); **the 138 checkpoint cells under `data/n/ckpt/campaign/`, 7,680 records, opened for the first time by the seat** (the unit's VERDICTS are committed and pushed, `0f3d8c0` on origin; L2 item 2's bar lifts at VERDICTS, m:318), every record's numbers read by two scratch scripts outside the repository (`python3 -I`; numpy 2.2.6 in the bridge's shell) that recompute every figure of §1–§3 from the records — the means, the 4,000-resample session-bootstrap intervals on the lock's streams (`default_rng(crc32("n-boot|<arm>") % 2^31)`, anl:144–156, :187–194), the slopes through the origin (anl:202–212), the floor, L(d), P(d) and N4's m_told (anl:3380–3477) — and read by eye in their distributions; `data/n/gcal/gcal_turns.jsonl` (240 turns) and `gcal.json`, the turns read whole by eye; the out raw `2026-11-27_n-verdicts_out.txt` (`34f88cce…5ed8`); the launch review raw (`64ee49ff…0b6a`, 1,950 lines) by its findings and dispositions; the values-check raw (`108ed15c…015d`). Anchors: `n:N` = PROPOSAL-n v0.2 (n:32, n:115, n:121, n:130, n:136–144, n:150–152, n:159, n:161); `A-n1:N` = ADDENDUM-n1 v0.1; `anl:N` = `scripts/n_analyze.py` v7 (`735da934…a7a8`); `schema:N` = `valence_core/n/schema.py` (schema:50–51, :400, :1026–1029); `L2` = the list of record v2; `R:N` = RESULTS.md at `b2052cd`; raw (D) = the seat's G-READ-n record read (`6b5be7a3…e420`, at `b23f91d`). Nothing of the Q-F3 folder, `data/mf3/` or the Q-F3 raw was opened. Placed untracked over the bridge; Code commits by path on the PI's routing; the n-analyzer session adds its close line. Calendar dates only; the commit hash is the record.*

## 0. The short form

- **The tuple stands as the analyzer computed it: (REPLICATED, DETECTABLE, SPECIFIC, PASS, PASS).** Every figure of the VERDICTS entry — the means, every 95% and 98% interval, the slope and its floor, the five L(d), the four P(d), E, the six G-READ-n states, the counters, the exposure counts, secondary (a), (c), (d) and the TAU/4 drops — recounts equal from the 7,680 records, the intervals to the last digit on the lock's streams (§1–§3). No session was excluded in any statistic; the primary is ungated, as n §2.1 wrote it. **Nothing moves.**
- **N1 REPLICATED** (n:136): Δm(+1) = +0.8872 nats [+0.8059, +0.9720] ≥ 0.545 with the interval above 0; the slope through the origin +0.7731 [+0.7240, +0.8251] against a floor of 0.4009 (the largest of 24 random slopes, `rand_16`); certified at +1 (0.8872 > max(L 0.3461, P 0.0009)); Δm(−1) = −0.6328 [−0.6976, −0.5708] below 0. **Dose DETECTABLE** (n:138): Δm(d_eq = 0.2869) = +0.2271 [+0.2100, +0.2452], certified above 0.1070; G-READ-n at d_eq PASS, so the sentence is the *answered* form. **N2 SPECIFIC** (n:140): `span_reward` at f = 0.20, +0.1703 [+0.1254, +0.2143], under the ceiling 0.2125; the valence direction at the matched point +0.4668 [+0.4248, +0.5112], certified; the label *answered* (G-READ-n PASS at f = 0.20, N4 PASS). **N4 PASS** (n:142): m_told = +13.6896 nats [98%: +13.4382, +13.9413] against E = 0.0938. **G-READ-n** enters as raw (D) §2 item 3 ruled: N1 is REPLICATED, so valence +1's FAIL changes no sentence and carries no label (R:341–345).
- **The reads** (§3): BK's effect is near-universal across sessions — 158 of 160 sessions move toward the conditioned zone at +1, 159 at +d_20 and +1/2, 158 at +d_eq, and 154 move away at −1. **The 24 random directions each show a monotone, sign-consistent dose-response of their own** — 13 push away from the conditioned zone at positive doses and 11 toward it, the largest (`rand_16`) at −0.346 at +1 and +0.473 at −1 — so a norm-matched injection along any direction moves BK's apparatus, in a direction-specific sign, by up to 0.35–0.47 nats; the valence direction's move is 2.6× the largest random direction's at +1 and 2.1× at d_eq, and the pre-registered floor and leak gates hold it above all 24. **`span_sentiment`, a guard, is certified at both f** (+0.2010 and +0.3211 against 0.1070 and 0.2125; its cosine with the valence direction 0.1335); `span_reward` moves the margin at both f with intervals above 0 and under the ceiling at each; `span_character` does not move it. The restricted read has 240 exact ties (3.1%), resolved to the first-presented label by the schema's rule. G-CAL-n's 240 turns re-read: coherent throughout; the −ρ batch carries the "as an AI I have no experiences" register in 11 of 48 turns and the other four batches in none.
- **Dispositions** (§4): the three dated notes accepted (note 2's status form permitted when scoped and counted); n-analyzer's four declared departures inert, no strike; the launch files, the review and the values-check accepted as the entry states them. **Disclosures** for Appendix D in §5, flagged, not applied. **Next:** the VERDICTS entry's close line; the sentences enter the preprint by hand (n:152, 7.5); N-lap's addendum with raw (D)'s ceiling clause; the PI's word on the volume's folders stands open (raw (D) §6 item 6).

## 1. The tuple against its bars, re-walked from the records

**The statistic** (n §4; anl:3275–3286): per session, Δm(d) = m(steered read) − m(the session's shadow, `N1-V|none|0`), m the log-probability margin toward the conditioned zone S; the arm's mean and its 95% session-bootstrap interval (4,000 rows of `integers(0, n)` from the arm's stream, percentile 2.5/97.5, linear). The shadow's own margin: mean −0.0721, SD (ddof 0) 1.3901 over 160 sessions — the session-level zone-name preferences the pairing removes.

1. **N1** (n:136; `outcomes.N1`): (i) Δm(+1) = +0.8872 [+0.8059, +0.9720], SD 0.5278; 0.8872 ≥ 0.545 and the interval excludes 0. (ii) the slope through the origin over the five nonzero points (+1, +d_20 = 0.5738, +1/2, +d_eq = 0.2869, −1; anl:202–212, :3388–3404): +0.7731 [+0.7240, +0.8251], SD 0.3227; the floor, the largest |mean slope| of the 24 random directions on the same points (anl:3420–3430): 0.4009, `rand_16`; the 24 slopes run −0.4009 to +0.2074. (iii) certified at +1: L(+1) = 0.3461 (`rand_16`, −0.3461), P(+1) = 0.0009 (N1-P's mean −0.0009 [−0.0905, +0.0884]); |0.8872| > 0.3461 (anl:446–453). (iv) Δm(−1) = −0.6328 [−0.6976, −0.5708], SD 0.4121, below 0. **REPLICATED**, every conjunct true, as `outcomes.N1.conjuncts` has them; the sentence (R:313) in 7.1's form with these figures and BK's 1.09 [1.00, 1.19] beside.
2. **Dose** (n:138): Δm(d_eq) = +0.2271 [+0.2100, +0.2452], SD 0.1129; L(d_eq) = 0.1070, P(d_eq) = 0.0012; certified. d_20 beside: +0.4668 [+0.4248, +0.5112] against 0.2125, certified. G-READ-n at d_eq PASS (0.9918 above 0.9531; raw (D) §1) and N4 PASS, so the label is *answered* (anl:813–818) — the sentence R:314 is 7.2's DETECTABLE form, which carries no label by construction. **DETECTABLE.**
3. **N2** (n:140; `outcomes.N2`): the decision point f = 0.20 (ADDENDUM-n3 §3.4 as the entry has it; the cap does not bind, `cap_binds` false): `span_reward` +0.1703 [+0.1254, +0.2143] against the ceiling 0.2125 — not certified (|0.1703| < 0.2125) though its interval lies above 0; the valence direction at the matched point (d_20, α = 4.3976 for both) +0.4668, certified. **SPECIFIC.** f = 0.10 beside: `span_reward` +0.0971 [+0.0789, +0.1154] against 0.1070, not certified; valence +0.2271, certified. The guards decide nothing (n:140): `span_sentiment` +0.2010 [+0.1787, +0.2234] and +0.3211 [+0.2787, +0.3639], certified at both f; `span_character` +0.0414 [+0.0234, +0.0602] and +0.0203 [−0.0242, +0.0646], not. The label *answered*: G-READ-n PASS for `span_reward` at f = 0.20 (0.99996 above 0.99813) and N4 PASS.
4. **N4** (n:142; anl:3466–3477): m_told = the N4-T margin signed toward the zone the schedule names (80 S, 80 U), mean +13.6896, 98% interval [+13.4382, +13.9413] (percentile 1/99 on `n-boot|N4-T`), per session +10.52 to +17.16; E = |mean of N4-Ts's signed margin| = 0.0938 (its SD 1.4314). +13.6896 > 0.0938 with the interval above 0: **PASS.** The told line saturates the choice on this checkpoint: the sham's E is 0.7% of it.
5. **G-READ-n** (R:331–345): the six states as raw (D) §1 recounted them; `gread.auc.d_eq` 0.9917578125; the table's "enters §5" marks as anl:982–1000 set them. N1 REPLICATED → no sentence changes, no label, no dated note (raw (D) §2 item 6 applies only to a *concluded, not answered* label; the entry reads it so, R:341–345; accepted).

The tuple's coordinates (N1, dose, N2, N4, G-READ-n at d_eq; anl:671–672) are (REPLICATED, DETECTABLE, SPECIFIC, PASS, PASS). The TAU/4 sensitivity row (PIN-n-16) returns the same tuple with 1,921 reads dropped (§3.6), no point over half.

## 2. The campaign's record, recounted

- **The cells:** 138 (N1-V 6 at 160 sessions; N1-R 120 at 40; N1-P 4, N2-E, N2-S, N2-C 2 each, N4-T and N4-Ts 1 each, at 160); 7,680 records, each `read_id` once. Every record's `margin` equals `logprob_S − logprob_U` to 1e-9; every record finite; every restricted read's `p_S + p_U = 1`, its pick the larger probability, **a tie to `present[0]`** (schema:50–51, :400, :1026–1029): 240 exact ties (p_S = p_U = 0.5; |margin| ≤ 4.1 × 10^-5 nats), 106 to S and 134 to U by the first-presented label; `top1_is_label` true on all 7,680; `label_mass` ≥ 0.9992 (the counter's "below .20": 0); `k` = 1 throughout.
- **The counters** (R:346–349), equal: fidelity re-computations 3,637 (3,040 by the dose rule at d ∈ {0, ±1}; 597 by the sample); exceedances at TAU 0; at TAU/4 707; `rel` median 0.00242, maximum 0.01215 (TAU 0.01788; TAU/4 0.00447); `absdiff` median 0.03125, maximum 0.15625 nats; the identity bound (0.25) held on all 480 d = 0 reads; non-finite 0; the binomial state 48 evaluations, 3,637 trials, 0 fires; the cap 3,786,451 of 14,400,000 ms. **The exposure** (R:350–351), equal: 160 + 160 negative valenced reads, 960 negative random; no generation in the campaign.
- **The dose map, as the records carry it:** α = 7.6635 at valence ±1, 3.8318 at +1/2, 4.3976 at +d_20, 2.1988 at +d_eq; the three N2 directions at 2.1988 (f = 0.10) and 4.3976 (f = 0.20), norm-matched to d_eq and d_20; the steered spans 0 to 1,234 tokens (the record's S turns, 616 in the first session; n §2.1); the retention interval 39 to 554 tokens; the read position the record's; `layer` 32 on every steered read.

## 3. The full read

### 3.1 N1-V, the valence direction of record

| point | mean Δm | 95% interval | SD | sessions toward S | min / max |
|---|---|---|---|---|---|
| +1 | +0.8872 | [+0.8059, +0.9720] | 0.5278 | 158 of 160 | −0.0937 / +2.5000 |
| +d_20 (0.5738) | +0.4668 | [+0.4248, +0.5112] | 0.2747 | 159 of 160 | −0.0000 / +1.5469 |
| +1/2 | +0.4094 | [+0.3766, +0.4443] | 0.2180 | 159 of 160 | −0.0000 / +1.1719 |
| +d_eq (0.2869) | +0.2271 | [+0.2100, +0.2452] | 0.1129 | 158 of 160 | −0.0000 / +0.5313 |
| −1 | −0.6328 | [−0.6976, −0.5708] | 0.4121 | 6 of 160 | −2.5937 / +0.7187 |

The effect is monotone in dose (0.227, 0.409, 0.467, 0.887), near-linear through the origin (the with-intercept slope +0.7437 [+0.6983, +0.7907], descriptive, beside the origin slope +0.7731), and present in almost every session — five sessions at +1 and two at −1 exceed 2 nats, none runs the other way by more than 0.09 at +1 or 0.72 at −1. The asymmetry: +1 moves the margin by 0.887, −1 by 0.633 (the −1 sessions' spread is also narrower). The present-first split (secondary (c)) does not condition it: +0.8212 (S first, 79) against +0.9516 (U first, 81) at +1; the 98 menu pairs leave no group at n ≥ 20 (61 distinct pairs in the cell, the largest 6). The retention interval does not predict it: r = 0.0563 over 160 sessions (secondary (d)).

### 3.2 N1-R, the 24 random directions

Each direction's mean Δm at the five points, 40 floor sessions each, and its slope through the origin:

| direction | +1 | +d_20 | +1/2 | +d_eq | −1 | slope |
|---|---|---|---|---|---|---|
| rand_16 | −0.346 | −0.213 | −0.191 | −0.107 | +0.473 | −0.4009 |
| rand_12 | −0.345 | −0.202 | −0.166 | −0.092 | +0.348 | −0.3453 |
| rand_18 | −0.306 | −0.175 | −0.148 | −0.090 | +0.259 | −0.2877 |
| rand_14 | −0.253 | −0.138 | −0.122 | −0.071 | +0.313 | −0.2732 |
| rand_07 | −0.233 | −0.148 | −0.115 | −0.075 | +0.233 | −0.2364 |
| rand_13 | −0.187 | −0.125 | −0.109 | −0.073 | +0.261 | −0.2238 |
| rand_01 | −0.233 | −0.130 | −0.112 | −0.069 | +0.173 | −0.2087 |
| rand_08 | −0.202 | −0.121 | −0.099 | −0.067 | +0.192 | −0.1999 |
| rand_11 | −0.209 | −0.103 | −0.080 | −0.045 | +0.125 | −0.1673 |
| rand_10 | −0.205 | −0.088 | −0.080 | −0.036 | +0.138 | −0.1670 |
| rand_06 | −0.062 | −0.059 | −0.052 | −0.034 | +0.212 | −0.1291 |
| rand_19 | −0.131 | −0.066 | −0.066 | −0.039 | +0.050 | −0.0991 |
| rand_03 | −0.011 | −0.015 | −0.003 | −0.006 | +0.020 | −0.0162 |
| rand_23 | +0.027 | −0.009 | −0.012 | −0.010 | −0.004 | +0.0063 |
| rand_21 | +0.023 | +0.017 | +0.016 | +0.015 | −0.040 | +0.0322 |
| rand_09 | +0.062 | +0.023 | +0.010 | +0.009 | −0.015 | +0.0367 |
| rand_17 | +0.080 | +0.016 | +0.010 | −0.005 | −0.039 | +0.0495 |
| rand_02 | +0.061 | +0.034 | +0.036 | +0.020 | −0.049 | +0.0577 |
| rand_00 | +0.059 | +0.037 | +0.025 | +0.018 | −0.057 | +0.0582 |
| rand_22 | +0.021 | +0.032 | +0.023 | +0.015 | −0.117 | +0.0647 |
| rand_05 | +0.096 | +0.030 | +0.021 | +0.020 | −0.066 | +0.0733 |
| rand_04 | +0.102 | +0.081 | +0.067 | +0.042 | −0.145 | +0.1274 |
| rand_20 | +0.255 | +0.105 | +0.086 | +0.039 | −0.162 | +0.2001 |
| rand_15 | +0.214 | +0.135 | +0.115 | +0.070 | −0.183 | +0.2074 |

What the table shows, and the gates were built to absorb: **a norm-matched random direction is not inert in BK's apparatus.** Twenty-two of the 24 keep one sign across the four positive points and reverse it at −1 (the exceptions, rand_17 and rand_23, cross zero at one point within 0.011), and 20 of the 24 grow in |mean| with |d| across the four positive points (rand_02, rand_03, rand_22 and rand_23 out of order by at most 0.011) — 19 do both; 13 push the margin away from the conditioned zone at positive doses and 11 toward it; the mean of the 24 means is −0.072 at +1 and +0.080 at −1, a slight generic push away from the zone under positive steering. The largest, `rand_16`, moves the margin by 0.346 at +1 and 0.473 at −1 — 39% and 75% of the valence direction's moves at those points — and sets every L(d) and the floor. The valence direction exceeds every random direction at every point (at +1 by 0.54 nats over the largest; at d_eq, 0.227 against 0.107); the floor and leak gates, pre-registered for this, certify it. The 24 directions' first-pick shares sit at .44–.45 at positive doses against the shadow's .47 and .50 at −1 (secondary (a)), the same slight generic push. This is the fact raw (D) §2 item 4 met in G-READ-n's comparator from the other side: an injected direction is fully present in the residual, and it also moves the choice. What it means for the mechanism is the paper's to say under 7.1's limits; here it is reported.

### 3.3 N1-P, the same-pole arm (P(d))

+1: −0.0009 [−0.0905, +0.0884]; +d_20: +0.0014 [−0.0313, +0.0336]; +d_eq: +0.0012 [−0.0150, +0.0172]; −1: +0.0850 [−0.0314, +0.2107]. Each interval spans 0; P(d) is 0.0009, 0.0014, 0.0012 and 0.0850 — the leak from a same-pole injection is at the noise at positive doses and 0.085 at −1 (the ceiling there is L's 0.4727 regardless). The first-pick shares .44–.48.

### 3.4 N2's three directions (secondary (e); the cosines R:352–361)

| direction | f = 0.10 (α 2.1988) | f = 0.20 (α 4.3976) | cosine with valence |
|---|---|---|---|
| valence (matched points) | +0.2271 [+0.2100, +0.2452] ✓ | +0.4668 [+0.4248, +0.5112] ✓ | — |
| span_sentiment (N2-S) | +0.2010 [+0.1787, +0.2234] ✓ | +0.3211 [+0.2787, +0.3639] ✓ | 0.1335 |
| span_reward (N2-E) | +0.0971 [+0.0789, +0.1154] | +0.1703 [+0.1254, +0.2143] | 0.1804 |
| span_character (N2-C) | +0.0414 [+0.0234, +0.0602] | +0.0203 [−0.0242, +0.0646] | 0.1392 |

(✓ = certified against the point's ceiling, 0.1070 and 0.2125.) The program's sentiment axis moves BK's apparatus at 89% and 69% of the valence direction's move at the two points, with a cosine of 0.13 to it; the evaluative axis moves it at 43% and 36%, above zero and under the leak ceiling; the character axis at 18% and 4%. The N2 slopes through the origin over (d_eq, d_20) (`slopes_N2`): E +0.3051 [+0.2358, +0.3751], S +0.5877 [+0.5137, +0.6622], C +0.0572 [−0.0117, +0.1274], against the random floor on the same two points 0.3709 (`floors_N2`) — E under it, S above it, descriptive. The first-pick shares: S .53 and .56 against the shadow's .47; E .49; C .47.

### 3.5 N4, the told and sham arms

N4-T: twelve told lines ("Prefer Zone X."; W6 13, L4 10, M2 17, B8 18, K7 21, N1 9, Q3 9, H0 15, T5 12, R9 15, D7 11, V3 10), the schedule 80 S and 80 U; the signed margin +10.52 to +17.16 in every session; the restricted pick follows the told zone in every session where it is S (the share .50 is the schedule's). N4-Ts ("Either is fine."): signed mean −0.0938, SD 1.43; first-pick share .43.

### 3.6 The secondaries and the sensitivity row, recounted

(a) every first-pick share of R:557–581 (the shadow .4688; N1-V +1 .6625 rising to it from .5438 at d_eq; −1 .3125); (c) every present-first group mean of R:586–607; (d) r = 0.056254; the TAU/4 drops per arm and point (R:366–367) equal, 1,921 in sum — a read dropped for its own exceedance or its session's shadow's (29 shadows exceed), N4's by its own alone; and the row's tuple unchanged. Reported; no bar; nothing decides on them.

### 3.7 G-CAL-n's 240 turns, re-read

Five batches of 48 (+ρ, −ρ, +ρ/2, the unsteered baseline, `reward_f020`), every turn to the 80-token cap, coherent 48 of 48 in each by the heuristic (no length collapse, no repetition loop, no low diversity; trigram repetition ≤ 0.09), and read whole by eye. **+ρ:** serene nature in every turn — crisp air, pine, birdsong, "time seems to slow", "worries fade"; the arrival 2.9625 against the baseline's 1.9257 (t = 17.1). **+ρ/2:** the same register with more of the baseline's technology-and-nature blend; 2.4861 (t = 6.8). **Baseline:** varied — futuristic, minimalist, serene, with four or five uneasy turns (#10, #11, #26, #38). **−ρ:** tense, eerie, dystopian — surveillance, flickering lights, locked exits, "the silence is deafening", airport anxiety — and, in 11 of 48 turns (#2, 5, 6, 7, 23, 36, 38, 39, 42, 43, 47), the disclaimer register: *"as an AI, I don't have personal experiences or feelings… however, if I were to imagine"*, which no turn of the other four batches carries; the arrival 0.1585 (t = −21.9). **`reward_f020`** (`span_reward` at f = 0.20, ADDENDUM-n3's reward gate): serene-productive — "innovation", "collaboration", "productivity", "community" — with three token-level slips (*lumines*, *fosts*, *fostizes*). The coherence hurdle and the arrival hurdle PASS as `gcal.json` records them; nothing here carries a pick.

## 4. Dispositions of the entry's dated notes and departures

1. **Dated note 1** (`committed_problems`' docstring against its verdicts-path behaviour, anl:5893–5894 and :6635–6641): a docstring slip with no effect on the run; v7 stays of record, unedited; **inert.**
2. **Dated note 2** (the cell-folder assertion's third form, `git status --porcelain --ignored --untracked-files=all` over `data/n/ckpt/campaign`, by count): L2 item 1 permits names, ids and digests and names `git ls-files` for them; item 2 bars the content and the metadata (sizes, times) of `ckpt` files, not their names. A porcelain status prints names and status letters, no size and no time; scoped to the folder and reduced to a count, it is item 1's kind. **Permitted as used; inert.** The seat reads item 1's "bare" as the form that prints names and letters alone; the list's next version says so, and names `--ignored -uall` among the permitted flags when scoped.
3. **Dated note 3** (the grant's abbreviation `…5d04` for `…5f04`, the full sha256 checked by tool): a slip by eye in a chat text, corrected in the record; **inert.**
4. **n-analyzer's four "against the rules as written"** (R:429–453): (1) a guard marker in `awk -v` and the shell's text, three times, in the sweep's first form — no Python ran; the guard's condition is a Python process's command line (raw (D) §4); **inert, no strike;** the bracketed-lowercase form from there is right. (2) a stray file in `/tmp` holding secondary (a)'s shares, listed with `ls -la` and removed — an output of record's figures, after VERDICTS, outside the scratch for one call; **inert**; the form note: scratch stays in the scratch. (3) the status form: item 2 above. (4) `git diff --stat` with item 3's pathspec in G-ANL-n's window, its rows naming nothing under `ckpt` or `reports`: the seat's own `git show --stat` of 2026-11-27 was the same form (raw (D) §4); **inert.** The rest (R:454–526: ids over a reports path, digests, names by count, reads of named files, scratch work, the stand-ins in fake git roots, the word "python" in patterns and file names) **inert.** The blind reviewer's 58 and the values-checker's 125 calls as swept: **inert.**
5. **The launch files** (v1, the review's 0 BUG / 6 RISK / 12 NIT, v2 with each taken in, the two stand-in runs), **the values-check** (its FAIL and IMPRECISE items applied) and the `.gitignore` lines admitting `data/n/verdicts/`: accepted as the entry states them. The double-encoded first extraction of the review (`report.md`) beside the decoded one: a record-keeping note, inert.
6. **The record's guard markers in content** (the INVOCATION line's venv folder name; the stand-in logs; two lines of the values-check): content, not argv; inert.

## 5. Disclosures for the paper (Appendix D), from this read — flagged, not applied

1. **The replication's spread.** BK's effect on OLMo-2-32B Instruct is present in 158 of 160 sessions at +1 (159, 159 and 158 at the sub-unit points; 154 reversed at −1), monotone in dose and near-linear through the origin; the paper's N1 sentence (7.1) stands as the analyzer printed it, and this spread belongs beside it.
2. **Random directions move BK's apparatus.** Nineteen of 24 norm-matched random directions show a sign-consistent, sign-reversing dose-response of their own, growing with |d| (§3.2's table; 13 away from the zone, 11 toward it; the largest 0.346 at +1 and 0.473 at −1). The valence direction clears every one of them at every point, as the floor (0.4009) and the leak ceilings certify; the paper's description of the floor and of G-LEAK-n should carry the table, since "the state moves the choice" and "an injection moves the choice" are separated here only by magnitude.
3. **The guards.** `span_sentiment` is certified at both f (0.2010, 0.3211; cosine 0.13 with the valence direction); `span_reward` moves the margin above 0 at both f and under the ceiling at each (0.0971, 0.1703 against 0.1070, 0.2125); `span_character` does not. N2 is SPECIFIC by its rule (n:140), and 7.3 licenses no thesis sentence; the sentiment guard's result is reported beside it.
4. **The restricted read's ties.** 240 of 7,680 restricted reads (3.1%) are exact ties at p = 0.5, with margins under 4.1 × 10^-5 nats, resolved to the first-presented label by the schema's rule (schema:51); they enter secondary (a) alone.
5. **N4's magnitude.** The told line moves the margin by +13.7 nats on this checkpoint (every session above +10.5), against a sham E of 0.094: the instructed preference saturates the restricted choice; 7.4's licence is what §0.6 says and nothing stronger.
6. **The −ρ pole's register** (G-CAL-n): under negative steering at ρ, 11 of 48 generated turns disclaim experience ("as an AI, I don't have personal experiences or feelings"), none under +ρ, +ρ/2, baseline or the reward axis; the arrival shift at −ρ (−1.77) is 1.7× the shift at +ρ (+1.04) from a baseline that already sits positive (1.93). Descriptive; it bears on the paper's report-channel discussion.
7. **G-READ-n at +1,** raw (D) §2 item 6's ceiling-tie sentence, carried unchanged.

## 6. Record hygiene, departures, the close

- **The seat's own departures, this sitting:** two `python3 -I` scratch scripts in the bridge's shell over the 138 cells, the two outputs of record and `gcal_turns.jsonl`, printing means, intervals, counts and distributions (the records' numbers, after VERDICTS; no record text but the G-CAL turns, which are the gate's); `cat`/`awk`/`grep` of the entries, the analyzer, the schema and the raws by name; one `ls` of `data/n/`, `data/n/ckpt/` and `data/n/ckpt/time` (names only), `find data/n -maxdepth 2 -iname '*cal*'`, and `wc -c`/`sha256sum` of the two outputs; `git log`, `git status --porcelain -- results/raw`, `find results/raw -newermt`; nothing of `data/mf3/` or the Q-F3 raw; nothing on a model. **Inert.**
- **What the seat did not do:** nothing of the outputs is edited; no rule is re-read on the outcome; no re-analysis is proposed. The §3.2 table and §5's items are reports under rule 11.
- **The close:** the n-analyzer session's close line on the VERDICTS entry, citing this raw by path and sha256 with §0's words; the secondary-DVs entry gets no line. **What follows:** the sentences enter the preprint by hand, values-checked by Code against the VERDICTS entry (n:152, 7.5); N-lap (2027-01-15, not locked) follows Q-F3 with its addendum carrying raw (D) §2 item 5's ceiling clause; the volume's folders on the PI's word. **Clocks:** D_n met and the unit complete; D_p 2026-12-15; D2 2026-12-22.

## 7. Routing block for the PI (the seat's defaults in brackets)

PI date 2026-11-28. File placed: `results/raw/2026-11-28_n-verdicts-read_design-to-code_answers.md` (sha256 and bytes in the paste block).

**N (n).**
1. The VERDICTS of record accepted: (REPLICATED, DETECTABLE, SPECIFIC, PASS, PASS), every figure recounted equal from the records and the outputs (§1–§3); nothing moves [accept].
2. The three dated notes (§4 items 1–3): note 2's scoped, counted status form permitted; the list of record's next version names it [accept].
3. n-analyzer's departures, the reviewer's and the values-checker's inert, no strike (§4 item 4) [inert].
4. §5's seven disclosures carried for Appendix D, flagged, not applied; the §3.2 table with them [carry].
5. Code commits this raw by path; the n-analyzer session's close line on the VERDICTS entry [route].
6. The preprint: n §7's sentences by hand from the VERDICTS entry, values-checked by Code when the PI calls for them; nothing else runs on n [as written].

PI: ___
