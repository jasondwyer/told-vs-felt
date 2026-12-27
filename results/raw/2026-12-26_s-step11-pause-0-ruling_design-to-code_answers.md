# s step 11 — pause 0 (`fidelity-binomial` at the first tile): the seat's ruling on Code's Q1–Q4 (design → PI → Code)

*Design seat, PI date 2026-12-26, at HEAD `5c2efc7` (= origin's main). Read: Code's STOP
(`results/raw/2026-12-24_s-step11-campaign-pause-0_code-to-design_STOP.md`, `d6d905f3…`, 50 lines); the committed
report `data/s/reports/campaign.json` (READ class, D2) at its `pauses`, `standing`, `binomial_state`, `counters`, `cap`
and `records` fields; the sitting's chain record and close entries (`7311dbc`, `76f0fd4`); LOCK-s v1.0 §8 (`L:416–453`)
and v0.1 §6 (`L:1080–1155`, TAU, p0 and Q5's tiles) and §8's end states; LOCK-n `Ln:884–890` (rel, TAU, p0's source) and
`Ln:1024–1032` (p01); PROPOSAL-s v0.2 `s:121`; `runner.py:488–509`. No record, capture, margin, scale, absdiff or pick
was opened; the campaign's 1,519 records stay blind.*

## §0 The ruling, short

1. **Pause 0 is not cleared and no arm is put out.** The monitor fired as pre-registered (29 of 160 trials above TAU
   against p0 = 1/26, which expects 6.2 and fires at 13; the exact upper tail is 4.1 × 10⁻¹², recomputed). A clearing
   would make the rule a formality; an arms-out ruling needs code the lock does not have and, if the cause is what
   §3 says it most likely is, would empty the campaign one tile at a time.
2. **The cause is established without reading unit data: a fidelity calibration of this apparatus on non-plan
   reads, `G-FID-s`, in the form n used to set p0** (backend-ext-2, `Ln:886`). Its numbers set the fidelity rule of
   **LOCK-s v1.1**; G-ANL-s is re-run on the restated monitor; the campaign runs again from its first read under v1.1
   (TAU, p0 and the tile are identity keys, `L:1104`; a resume under another identity is refused). The 1,519 records of
   v1.0's campaign are archived blind, never read, and listed by hash in v1.1's entry. Cost: 469,653 ms of the cap's
   measure (7.8 minutes), one short pod stage, one lock amendment, one model-free re-run, one new sitting.
   **[decision: the lock version; the calibration stage, the price first]**
3. **Q3's look is licensed only if the calibration does not explain the fire** (§4.3): then one confined, recorded
   read in m:318 exception (1)'s form. Not before.
4. **Q4:** n's ledger (90) carries to s word for word; the identity already binds `backend_identifier` and `pod_id`.
5. The seat's ledger (99): inheriting p0 without a calibration on s's apparatus (§6).

## §1 The facts, from the report

`end_state` PAUSE; `pauses[0]` = {kind `fidelity-binomial`, launch_index 1518, batch {first 45, last 1518, k 29, n 160,
arms [C, Cs]}, scope [C, Cs], tail false, ruling_sha256 null}; `standing` names it alone; `binomial_state` {evaluations
1, fires 1, exceed_tau 29, trials 160}; `counters` fidelity-ceiling 0, identity-bound 0, nonfinite 0, rendering 0,
round5-mismatch 0; `cap` {28,800,000; used 469,653; hit false}; `records` 1,519. So every one of the 160 differences is
within C = 0.25 nats and no identity or rendering check failed; the campaign's reads are reproducible to a quarter nat,
and 29 of 160 are not reproducible to TAU × scale.

## §2 Why neither clearing nor arms-out

- **Clearing** (n's `p01`, `Ln:1027`) was ruled on a diagnostic stage under "bare", descriptive, with the comparison's
  figures in the open (absdiff max 0.0625, rel median 0.0132), before any campaign. Here the figures are blind and the
  stage is the campaign. Clearing on no evidence, and then clearing the next tile, and the next (Code: "nearly every
  tile pauses" at this rate), is thirty rulings that each say nothing.
- **Arms out** removes C and Cs for a defect the arms did not cause: a tile is launches 45–1518 by the plan's order, not
  a property of those arms. If the cause is the rule's calibration (§3), every arm fires in turn and the campaign is
  emptied; if the cause is real non-reproduction, excluding arms hides it.
- **One ruling and one start per fire** (Code's Q2 (a)) is the same thing with the pod's starts added.

## §3 The cause: what the record lets the seat say, and what it does not

- **The rule** (`Ln:884`; `L:1082–1092`): rel = |margin − fresh margin| / scale, scale = max(|log p(S)|, |log p(U)|);
  a trial exceeds iff rel > TAU = 0.01788. TAU and p0 = 1/26 are n's, taken from BK's reads and backend-ext-2 on n's
  apparatus, where the labels sit deep in the tail and the mean scale is 11.15 nats, so TAU allows ≈ 0.20 nats of
  absolute difference. On an apparatus whose two labels carry most of the probability, both log-probabilities are
  small, the scale is near 1 and TAU allows ≈ 0.02 nats — under BK's own median difference of 0.031. Under that regime
  ordinary re-computation noise exceeds TAU most of the time, and the monitor measures the scale regime, not
  fidelity. This is Code's "possible cause, not checked"; the seat reads it the same way, from the formula alone.
- **What does not settle it:** G-TIME-s's 0 of 9 on this box and checkpoint (at the observed rate the chance of 0 of 9 is
  0.17; at p0 it is 0.70 — nine trials separate nothing); n's 0 of 3,637 (n's apparatus, n's scales); backend-ext's
  10 of 24 under "bare" (`Ln:1027`, a different regime again).
- **The other hypothesis** is the one the monitor exists for: the served read and its fresh re-computation differ
  because the backend does not reproduce (a batch effect, a kernel path, a cache state), at differences under a quarter
  nat. The restart test's determinism artifact (IDENTICAL at sitting 2) rules out drift across starts, not a per-read
  effect within one.
- **The two are told apart by the scales and the differences,** which are blind. There are two ways to them: read the
  campaign's own (Q3), or measure the apparatus on reads that are not the unit's. The second costs a short pod stage
  and touches nothing blind, and it is the measurement v1.1's rule needs in any case. So it goes first.

## §4 `G-FID-s` and LOCK-s v1.1, declared now, before any number

**4.1 The stage.** Outside the unit, so readable in full: s's primitive, this checkpoint, this box (`backend_identifier`,
`pod_id` as the identity has them), on sessions that are not in the plan — the pool's dropped sessions or sessions the
pool's generator makes for it, in the plan's form (Code states which, and why they match the plan's reads in prompt
form and label placement, in its pre-read block). At least 480 trials (three tiles' worth), each a served read and its
fresh re-computation as K18's sample does it, in launch order. Its report carries, per trial and in the aggregate: scale,
absdiff, rel, exceeds-TAU, exceeds-C; the quantiles of each; k of n above TAU. No session of it is a unit session and
no pick of the unit is in it. Model-run on the pod in a window, after a start on the PI's word, the price first.

**4.2 The rule of v1.1, in the words of the record, set from 4.1's numbers:**
- if 4.1's exceedance rate at TAU is at most 1/4: n's statistic, n's TAU, n's tile of 160 trials, and **p0 =
  (k + 1)/(n + 2)** from 4.1's k of n (`Ln:886`'s form); the monitor keeps its meaning at this apparatus's noise;
- if it is above 1/4: a relative TAU is not a fidelity test on this apparatus; the rule moves to an **absolute
  tolerance**, TAU_abs = the 99th percentile of 4.1's absdiff, the exceedance count at TAU_abs giving p0 = (k′ + 1)/(n + 2),
  tile and α as before; C = 0.25 nats stays as the ceiling and the identity bound either way.
Both branches are written here so that the choice is 4.1's and not the seat's after the fact; the lock's `fidelity_rule`
gains a `tolerance_unit` field naming which. The analyzer's restatement of the monitor moves with it; G-ANL-s is re-run.

**4.3 What 4.1 explains, and what it does not.** If 4.1's rate at TAU is of the order of the campaign's (29 of 160,
0.18) with absdiffs at ordinary magnitudes, the campaign's fire is the rule's calibration and the unit's data are never
read for it. If 4.1 reproduces under TAU — k small, scales large — the campaign's fire is not explained by the apparatus
at rest, and **then** the seat licenses Code's tool, confined: per arm C and Cs, the min, median and max of scale,
absdiff and rel over the tile's 160 trials and the count above TAU; no margin, pick, zone, session id or per-trial
value; its output committed as the adjudication's read (m:318 exception (1), "recorded as read"), read by the seat
alone, and the campaign STOPPED pending the backend's investigation. No lock is drafted on that branch until the
cause is found.

**4.4 The records of v1.0's campaign.** Archived blind at the close's hashes (the list of record's 6 files and the report `66433362…0ab3`, as
the chain record of 2026-12-24 lists them), never opened, superseded by v1.1's entry; the store under `data/s/ckpt/campaign` is moved aside by
Code, not deleted, so that v1.1's first invocation writes a fresh identity. Sitting 3 is the campaign's first sitting
under v1.1: restart test, `site` if the box changed, the chain's checks, the campaign from read 1, under v1.0 §8's
form otherwise (one sitting, every arm, no looks, the auto-stop).

## §5 Q1–Q4, in the block's terms

- **Q1.** Neither. Pause 0 stands unruled in v1.0's report, which is closed by v1.1's entry; no ruling file is written
  (`runner.py:504–509` is not exercised).
- **Q2.** Neither (a) nor (b) as put: (b)'s "p0 measured on s's own reads" is right in substance and wrong in source —
  not the campaign's reads, which are blind, but 4.1's. Then the campaign again from its first read.
- **Q3.** Not now; licensed on 4.3's second branch only, in the scope 4.3 states.
- **Q4.** Yes: "a container restart on the same pod id under the respawn protocol's two PASSes with the lock's
  characterization identifier is one pod session … a different identifier or pod is a box change and a new lock
  version" (ledger (90)) carries to s unchanged; `site` is run again on a new box (the kit's form).

## §6 Ledger (99), the seat's

LOCK-s v0.1 §6 took TAU and p0 "(inherited)" from n on the seat's Q5, with G-TIME-s's nine trials as the only evidence
from s's own apparatus; n had measured its p0 on its apparatus first (backend-ext-2). A rule whose denominator is the
read's scale was carried into a different scale regime unmeasured. Cost: one sitting's 7.8 minutes of cap, one pod start,
and the round of §4. Found by the monitor doing its job.

## §7 Routing block — paste for the master Code session

```
DESIGN → PI → CODE (master session) — PI date 2026-12-26
Re: s step 11, pause 0 — the seat's ruling (results/raw/2026-12-26_s-step11-pause-0-ruling_design-to-code_answers.md)

1. Pause 0: not cleared, no arm out, no ruling file. v1.0's campaign ends at this pause; its 1,519 records are archived
   blind at the close's hashes and never read.
2. [decision] G-FID-s, the fidelity calibration of §4.1: Code's pre-read block (the session set and why it matches the
   plan's reads; the trial count ≥ 480; the report's fields) → the seat's read → a start on the PI's word, the price
   first. GO / HOLD.
3. [decision] LOCK-s v1.1 with the fidelity rule of §4.2, chosen by G-FID-s's numbers under the two branches written
   there; G-ANL-s re-run on the restated monitor; then sitting 3, the campaign from its first read, under v1.0 §8's
   form. GO / HOLD.
4. Q3's tool: not licensed now; built only on §4.3's second branch, in its scope.
5. Q4: n's ledger (90) carries to s; a new box runs `site` again.
6. Commit this raw by path with G-FID-s's pre-read block or sooner.

"Route as given" takes items 2 and 3 as GO.
```
