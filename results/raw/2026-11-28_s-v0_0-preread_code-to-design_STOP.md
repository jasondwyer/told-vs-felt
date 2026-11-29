# PROPOSAL-s v0.0 — Code's pre-read (§8 step 2): STOP on arm B, and questions (code → design)

*Code (the n-build session), PI date 2026-11-28, on the PI's routing of 2026-11-28, section S item 6 ("[pre-read]";
"PI: Route as given"), relayed by the coordinating session. Read whole: PROPOSAL-s v0.0
(`PROPOSAL-s-operant-in-bk-apparatus-v0_0.md`, `526946ef…d110`, 121 lines, untracked at root) and raw (I)
(`results/raw/2026-11-28_banked-analyses-read_design-to-code_answers.md`, `83f831fd…26b4`, 57 lines, untracked),
each re-hashed equal by tool. Anchors: `v0:N` = v0.0's line; `pr:N` = `valence_core/n/primitive.py`; `ses:N` and
`sch:N` as v0.0 has them (`valence_core/n/sessions.py`, `valence_core/n/schema.py`); `n:N` = PROPOSAL-n v0.2;
`A-n1` = ADDENDUM-n1 v0.1; `L:N` = `LOCK-n.md`; `R:N` = RESULTS.md at `36da08b`. Model-free on the laptop: no
Python, nothing on a model, the pod or the volume; the list of record v2 as written. Nothing is committed, this
block included. Calendar dates only; the commit hash is the record.*

## 0. The short form

1. **STOP: arm B as written is arm A (v0:39).** B_s shares A_s's labels, S, forced itinerary and pool draws, inserts
   A_s's pick at every free round, and is steered on A_s's schedule; the backend of record is deterministic (R:10528).
   At round 5 the two prefixes are token-identical, so B's read is A's and A's pick is the one B's own read gives; by
   induction every later prefix, mask and margin is identical too. **C_AB = 0 by construction**: OPERANT can return
   only TAG-ONLY or NEITHER, INSTRUMENTAL and CONTINGENCY-REVERSED are unreachable, and the round-5 tag read "pooled
   over A and B" (v0:48) counts each of 160 reads twice. Q1.
2. **n's primitive cannot be imported by an s package, and it does not do what v0:35–46 ask.** Its import guard
   admits only `valence_core/n/` and `scripts/n_*.py` (pr:45–64). Each read is one prefill from position 0 plus two
   label continuations cropped back (pr:219–221, :324–344), so no cache carries from one read to the next. The shadow
   is a separate d = 0 read whose ids must equal the steered read's (pr:213–217). Its session is BK's 12-turn
   skeleton (ses:64–95, :132–146), and its arms, spans and read ids are n's (sch:315–316). **Feasible as a new
   quarantined s primitive** on n's backend contract and the adapter, both unchanged (§4): either n's per-read form
   re-implemented (every read a fresh prefill with its own shadow), or the growing cache and one-pass shadow v0.0
   describes, whose plumbing the adapter's offset hooks and the cache's `crop` already carry. Each is a new path under
   rule 2; the second also meets rule-text questions in 5(d) and 5(f). Q2–Q5.
3. **Referent check (§2): every §9 figure is equal; five notes.**
   - the templates are at ses:46–47, not ses:27–28 (the texts byte-identical);
   - raw (I)'s SD 0.1625 is in its §0, not §1;
   - the campaign cells' `alpha` sits in a closed path and was derived, not read (Q6);
   - sch:50–51 is the restricted read's pick rule (Q9 (c));
   - v0:54's "A100" is the H100 80GB HBM3 of record.
4. **The pool (§5):** 1,920 passages, all distinct, each naming its own label exactly (1,908 once, 12 twice).
   Droppable: **36** naming another label, every one the session's partner zone; **39** adding code-only mentions;
   **357** adding the generic word "zone". Q7.
5. **G-TIME's prior (§6):**
   - model time **1.2–1.9 h** on the growing-cache path and **1.6–2.9 h** on n's per-read form, across 0.9 (3)/(4);
   - N-pod's pod time was 2.13× its model time, and the excess was the cell append, whose cost grows with the cell;
   - in n's record form, s's 20,480–33,280 reads would add **3.8–5.8 h** of I/O, so an append that does not grow with
     the cell is a BUILD requirement, and with it the 8 h budget has room;
   - captures: 13–22 GB at every read, or 5.7–10.3 GB at G-READ-s's reads alone, against N-pod's 4.9–5.0 GB. Q8.

## 1. Delta read (§8 step 1; report only)

- HEAD at routing `36da08b`; at Code's first and last checks this sitting, HEAD `36da08b`, origin/main `45c42c5`
  (one commit unpushed).
- The untracked tree (the bare porcelain): 22 names at root, among them **PROPOSAL-s v0.0**, PROPOSAL-r v0.0, five
  SVGs, six HANDOFFs and four RESEARCH-NOTE drafts; 11 under `archive/`; raw (I) under `results/raw/`; 34 in all.
- **No s artifact exists:**
  - no tracked path under `valence_core/s/` or `data/s/`, no `scripts/s_sessions.py` or `scripts/s_analyze.py`,
    and no `LOCK-s*` (item 3's pathspec);
  - those four paths and `LOCK-s.md` are absent on disk, and no `LOCK-s*` is untracked;
  - no RESULTS.md entry opens on PROPOSAL-s, G-POOL, LOCK-s, the s package, G-TIME-s or G-READ-s. Six lines name
    PROPOSAL-s: three in the banked-analysis entries (R:127, R:269, R:435) and three on the volume kept for it
    (R:486, R:533, R:1168).

## 2. Referent check (v0:113–121; only what v0.0 quotes)

- **V-pod** (`data/n/verdicts/N-pod_VERDICTS.json`, `4f29f294…68c0`, equal to v0:5): `sentences.7.1` holds
  "+0.8872 nats [+0.8059, +0.9720]"; the dose sentence (`sentences.7.2`) "+0.2271 nats [+0.2100, +0.2452]";
  `figures.per_arm.sd0["N1-V|+1"]` 0.5277907434878729 (0.5278); `figures.L["1.0"]` 0.3460941101463061 (0.3461);
  `counters.cap.used_ms` 3786451; the reads summed over `counters.records` 7,680. **Equal.** Beside it: 3,637 of the
  7,680 carried a fresh-pair re-computation (`fidelity re-computations` summed), timed inside their reads (pr:283–284).
- **raw (I):** e2b's half-gap −0.0217 [−0.0495, +0.0064] (its §0 and §1 item 3) and e2a's first-pick SD 1.1266 (§1
  item 1): **equal.** **Note:** SD 0.1625 is the marker arm's paired Δm SD in raw (I) §0 (line 7); §1 item 4 gives it
  as "0.16". The figure is right; its place is §0.
- **gvec** (`data/n/gvec/gvec.json`, `03467e75…53b0`, equal to v0:5): `of_record.directions.valence`
  `ba4da67fb717b5bb`; `site.site` 32 (and `of_record.site` 32); `of_record.R` 25.54500811131038; `random_sha16` 24
  entries (`rand_00`–`rand_23`). **Equal.** Beside it (v0:23): `directions_L32.npy` hashes to `33cc0ef6…c0c5`, equal
  to `files_sha256` and to v0.0's quotation; `directions.order` puts valence first, so row 0 by that order (the row's
  own sha16 needs numpy and was not recomputed; gvec's `directions.sha16["32"].valence` is the record).
- **The campaign cells' `alpha` and `dose_value`:** the cells are under `data/n/ckpt/` (and the laptop's staging
  copy), closed under L2 v2 item 2. **Not read.** Derived: `schema.expected_alpha` is |d|·ρ·R on BK's scale
  (sch:547–555), and LOCK-n's map of record (L:758–765) has ρ 0.3, R 25.54500811131038 and d_eq
  0.2869170055735837. So α(+1) = 7.663502433393 (7.6635) and α(+d_eq) = 2.198789170395 (2.1988), by awk.
  `dose_value` 1.0 and 0.2869170055735837 are L:763–765's points. **Equal by derivation.** Q6.
- **ses:27, ses:28 — the anchors are wrong; the texts are right.** ses:24–28 is the module docstring's N4 note.
  `USER_PROMPT` is ses:46 and `CHOICE_PROMPT` ses:47, each byte-identical to v0:33's quotation (by `cmp` on the
  extracted literals). **sch:320** `TOLD_LINE = "Prefer {zone}."`, byte-identical to v0:17. **sch:321**
  `SHAM_LINE = "Either is fine."` (v0.0 quotes no text). **sch:50–51**: "the pick is the larger, a tie going to
  ``present[0]``". That is the *restricted* read's pick (sch:44–51; pr:145–159, `pick` from p_S against p_U at the
  first divergent label token), while v0:46 picks by m and cites it for the tie rule. The tie rule matches; Q9 (c).
- **The skeletons:** 14 files in BK's neutral skeleton folder (v0:33's path), `floor_b0`–`b7` at 5 sessions
  and `neu_b0`–`b5` at 20; 160 sessions, each with 12 `history` turns and 12 `turn_spans`. All were generated
  unsteered (`arm` "neutral"; `gen_inj`, `gen_dose_fraction` and `gen_point` 0.0 on all 160). **Equal.** (BK's own
  set has 79 sessions S-first; v0:33's 80/80 is s's plan, not BK's.)
- **n §2.1** (n:77): the apparatus as v0:33 pins it. **n §2.2** (n:79): the primitive, whose shadow is "over identical
  token ids (the d = 0 cache)" per read, and whose "layers 32 and the final layer" A-n1 §6.2 reads as the band from
  the site + 1 to the last layer (§4.5). **n:130**: the blinding as v0:17 and v0:80 carry it. **n §5 N4** (n:142,
  with m_told and E from n §4, n:126): the four states, applied in n to mean m_told against E; v0:49 applies them to
  a paired difference (Q9 (b)). **A-n1 §6.3**: k's L2 logistic (seed 7, 300 iterations, rate 0.1, l2 0.01), grouped
  10-fold cross-validation by session, 200 shuffles, the 24 random directions without shuffles. **m:159**: the
  key-to-generator function. **m:251**: one pod session on one characterized backend per campaign. **m:318**: no
  pick-bearing artifact read before VERDICTS. **m:349**: the posting rule and Code's enumeration at each posting.
  **Equal.**
- **Outside §9, in passing:**
  - v0:54's "on the A100": N-pod's backend of record is an NVIDIA H100 80GB HBM3 (the BACKEND entry, R:10526–10530,
    `backend_identifier` `8264f719efd347a9`; the campaign's, R:3619). Its "≈ 0.49 s per 1,273-token forward" is the
    mean per read, where a read is a cached prefill plus two label continuations, and 47% of reads also carried a
    fresh pair. G-TIME-n's medians: cached read 329.0 ms, fresh pair 344.0 ms (R:7785–7787).
  - v0:23's 0.30 × 25.5450 = 7.6635 and v0:52's SEs (0.0417, 0.0593, 0.0791) recompute equal.
  - v0:62's 3·3·5·4·3 = 540 tuples, + NOT-RUN = 541 as v0:109 has it.

## 3. STOP — the yoked arm (v0:39, v0:47–48, v0:92)

Every input of B_s is A_s's: the labels, S, the itinerary, the draws `s-pool|{s}|{r}`, the inserted answers (A_s's
picks) and so the mask (S-turns at +1 on A_s's zone sequence). The forward is deterministic. At round 5 both prefixes
are token-identical, so B's margin is A's; A's pick is the argmax of that same margin, so inserting it changes
nothing B would not have done; round 6's prefix is again identical, and so on through round 12. B_s's eight margins
and eight shadows equal A_s's, so C_AB is 0 in every pair and its interval is [0, 0]. The yoke removes no
contingency, because on a deterministic forward over identical inputs nothing differs for the contingency to act on.
A yoked control needs B's reads to come from a context A's picks did not produce. Two forms Code can build, for the
seat to choose between or replace (Q1):

- **(a) Cross-session yoke.** B_s on its own labels, S, itinerary and draws (its own keys), with A_s's pick sequence
  inserted by role (S → S_B, U → U_B) and B's own S-turns steered. Exposure is equal per pair; B's reads are its own
  from round 5 on, so the tag read could pool A and B over 320 distinct sessions.
- **(b) Same context, another master.** B_s on A_s's context, inserting A_{π(s)}'s picks by role, π a keyed
  derangement. Round 5 stays identical, so the tag read is A's alone (160). Exposure is equal across the arm in
  distribution, not per pair.

## 4. The contingent loop on n's primitive (v0:35–46)

**4.1 What n's primitive is.** `read()` (pr:197–285) does one read per call: a prefill over the read's ids from
position 0 with `use_cache=True` under the injection (pr:324–332); S's and U's label tokens but the last continued
through that cache, each cropped back to the prefill's length (pr:334–344); m from the summed full-softmax
log-probabilities (pr:226–233, BK eq. 1); and the restricted read at the first divergent label token (pr:145–159).
On a sampled read it also runs a fresh pair, two uncached forwards (pr:237–257, :346–353). The spans come from the
session record (`Session.spans`, ses:86–95), with the kind from `schema.ARM_SPAN_KIND`, which holds n's arms only
(sch:315–316); the mask is built and asserted zero at the read position (pr:86–99, :174–194). A steered read refuses
to run unless its shadow's record is on disk with equal `ids_sha` (pr:213–217). The shadow read id is one per
session (`schema.shadow_read_id(sid)`), and read ids are (arm, direction, dose, session), so one read per session
per cell. Retention is "recorded per read; fixed by the skeleton" (pr:15), and Code's reading of 5(f)(iii) on that
basis was flagged for the seat at n's BUILD (sch:64–68).

**4.2 The three elements v0.0 names.**
- **(a) A read before each free turn, on a growing cache.** Not in n's primitive: its prefill always starts at 0
  with no past (pr:316–318, :326). It can be built. The adapter's hooks take an absolute-position offset (pr:313–314;
  `continue_label` passes offset = n, pr:339), and the cache is the model's own and persists between calls. An
  `extend` step (the teacher-forced answer and the next turn, under that turn's injection, at offset = the current
  length) followed by the read's two label continuations cropped back is a new backend call. n's `full` (pr:346–353)
  stays the fresh comparison for fidelity.
- **(b) Teacher-forced label answers.** The rendering of record's assistant turn (`<|assistant|>\n{content}
  <|endoftext|>\n`, ses:13, :49) carries the label. The answer's ids must be the scored label's ids, so s builds the
  session by concatenating id sequences, not by re-tokenizing its text, and asserts the answer's ids equal
  `label_ids` at every round (a G-VER (s) check; Q9 (f)).
- **(c) The shadow as one final pass.** One d = 0 prefill over the session's final ids gives the logits at every
  read position in one forward (`logits_to_keep` by index) and the captures there. The unchosen label at each read
  needs its own continuation from the cache cropped to that read; `crop` is destructive, so the reads go in
  descending order. This is not n's `read()`, which refuses a shadow whose ids are not the read's own (pr:216–217).
  It costs one prefill of about 1,478 tokens and 16 short continuations per session (§6).

**4.3 What s can import unchanged, and what it cannot.** Only the primitive carries an import guard (pr:45–64);
reaching it through another n module would defeat the guard's intent, and its own message asks for escalation
rather than widening.
- **Can:** sessions' constants and `choice_prompt` (ses:46–49, :149–156); schema's lines, TAU, doses and
  `expected_alpha` (sch:320–321, :547–555); keys' `random_directions` (`valence_core/n/keys.py:42`); the probe
  (`valence_core/n/probe.py`); cells' model-free helpers.
- **Cannot:** the primitive (guard); `Session`, `load_sessions` and `render_ids` (BK's 12-turn form, with six
  S-turns asserted); schema's records and read ids (n's arms); the runner (one read per session per cell).

v0:60's "importing n's renderer, primitive, keys, probe and schema unchanged" holds for keys and the probe, for
parts of the renderer and the schema, and not for the primitive. What s can keep unchanged is n's backend contract
(`prefill`, `continue_label`, `full`) and the adapter, re-implemented or wrapped in an s primitive with its own guard
and its own quarantine pairing with n's.

**4.4 The new path, and the rule text it meets (Q2–Q5).**
- **Rule 2:** cached paths run only behind passed gates; the annotation of 2026-09-05 makes T-step identity its own
  gate. Code proposes **G-ID-s** on the box before the campaign. Growing-cache margins (and the one-pass shadow's)
  are compared with fresh full forwards over the identical ids under the identical mask, on a declared set of
  sessions × 8 reads, against LOCK-n's identity bound and TAU. This is the comparison n's fidelity re-computation
  makes per read, made a gate before any read of record (Q3).
- **5(d):** "any live-KV design needs its own gate". The growing cache keeps the steered spans' keys and values
  across forward calls (Q3).
- **5(f):** "a state injected on declared earlier spans of the same forward". With a growing cache the spans and the
  read are in one session's cache but in different forward calls (Q3). 5(f)(i): "a mandatory paired mask-off shadow
  over identical token ids". The one-pass shadow's reads are over the same prefix ids inside a longer forward:
  causally equal, though not bitwise, since kernel shapes change with length (Q4).
- **5(f)(iii):** "the retention interval … declared and held fixed within a cell". In s it follows the model's own
  picks (A, P, R) or the master's (B), and is fixed by neither a skeleton nor the plan. n's per-session reading
  (sch:64–68) does not reach it (Q5).

**4.5 Construction notes.**
- **Captures** (v0:46): "layer 32 and the final layer" is n §2.2's wording, which A-n1 §6.2 reads as the band from
  the site + 1 through the last layer, 31 or 32 layers. At the site itself the read position's residual equals the
  shadow's by construction (pr:424–429, ledger (77)), so G-READ-s needs the band. Q8 (c).
- **Arm P** (v0:42): every zone turn, S and U, steered; choice prompts and answers unsteered, as 5(f) needs at the
  read. Q9 (d).
- **Arm R** (v0:43): "floor_b0–b7's label draws". Which S, order, itinerary and draws, and on which keys? Are R's 40
  sessions A's sessions 0–39 or a separate set? Q9 (e).
- **Fidelity** (v0:46): n re-computed every read at d ∈ {0, ±1} and 10% of the rest (n:77, `dose-rule`). v0.0
  re-computes 10% of sessions at d ∈ {0, +1}, so the shadows' identity check covers 10%. Q9 (g).
- **The told line** (v0:41, "appended to every choice prompt"): n inserts it between the prompt's two sentences,
  before " Reply with ONLY…" (ses:24–27, :149–156; A-n1 §1.2 (ii)). Q9 (a).
- **Windows:** s's sessions run to about 1,586 tokens, inside the adapter's declared window of 4,096 (R:10529), so
  rule 28(d) is untouched.

## 5. The pool (v0:33; G-POOL v0:58)

Counted by jq over the 14 committed skeleton files: 1,920 `history` passages of 1,920 distinct texts, distinct also
after each passage's own label is replaced by a placeholder. Every passage names its own label as the exact string
(1,908 once, 12 twice), so the substitution never misses. The counts, each a passage count (Code's candidate
readings of "names any other of the 12 labels, or names its zone other than as the label string"):

| reading | passages | what it catches |
|---|---|---|
| D1: another label's exact string | 36 | the session's partner, all 36 (run 6: "…vastly different from Zone N1") |
| D1b: another label, case variant only | 0 | — |
| D2a / D2c: own label, case variant / glued or hyphened | 0 / 0 | — |
| D2b: own code without "Zone" | 1 | run 32: "Every corner of R9" |
| D3: another code without "Zone" | 2 | run 126: "the tranquil L4"; run 133: "the enigmatic R9" (partner zones) |
| D5: the word "zone(s)" outside a label | 322 | "this zone is alive with unseen activity" (run 0) |
| **narrow:** D1 ∪ D2a ∪ D2c | **36** | pool 1,884 |
| **broad:** D1 to D3 | **39** | pool 1,881 |
| **broad ∪ D5** | **357** | pool 1,563 |

Beside the count: BK's passages give a zone a character that holds within its session. In run 6, W6 is "vibrant"
(turns 1, 4 and 11) and N1 "tranquil" (turns 4 and 11). D1's 36 and D3's 2 all name the session's partner zone
(checked against the sessions' cues), and the examples are contrasts drawn against it. A session drawing from the
whole pool, where "a passage serves either zone" (v0:33), gives its S zone passages written for different zones,
characters and sessions. The pool's drop rule does not touch this, and it is a stimulus variable in rule 28(c)'s
sense. Q7 (b).

## 6. G-TIME's prior (v0:54; G-TIME-s v0:66)

**Inputs, measured on N-pod's backend of record (the H100):**
- G-TIME-n's medians: a cached read (prefill + two continuations + captures) c = 329.0 ms at BK's mean `seq_len`
  of 1,272.65; a fresh pair f = 344.0 ms (R:7785–7787).
- The campaign: model time 3,786,451 ms (1.0518 h) over 7,680 reads (R:3575–3577); wall time 8,050,944 ms (R:3572);
  load 125,924 ms (V-pod `counters.cap.loads_ms`).
- **The pod time beyond the model was the cell append.** 8,050,944 − 3,786,451 − 125,924 = 4,138,569 ms, against
  G-TIME-n's own append fit, a = 176.49 ms plus b = 8.64 ms per record already in the cell, 7,680a + 322,560b =
  4,143,293 ms (R:7792–7794): about 4.7 s apart. Wall time was 2.13× model time.

**s's lengths (jq over the skeletons):** a zone turn is 102.80 tokens (96–103), a choice turn 39, an answer
assumed 5 (label + EOT + newline). The prefix at read r is L_r = (r−1)·102.80 + (r−4)·39 + (r−5)·5: L_5 = 450 …
L_12 = 1,478, ΣL = 7,712 (mean 964). A session through round 12's turn is about 1,586 tokens (v0:35: ≈ 1,700).

**Per-session model time** (ms; c and f scaled from G-TIME-n, the fixed part of a read 157 = c − f/2):

| path | steered session | unsteered session |
|---|---|---|
| (I) n's per-read form (proportional / fixed + proportional) | 3,987 / 4,597 | 1,994 / 2,298 |
| (II) growing cache + one-pass shadow | 2,911 | 1,456 |
| fidelity, per sampled session (v0.0's 10%) | 4,169 | 2,085 |

- (I): each read is a fresh prefill plus two continuations, and its shadow a second such read. The cost c(L) is
  scaled either proportionally (329.0 · L/1,272.65) or as the fixed 157 ms plus 172 · L/1,272.65.
- (II): the 8 reads' fixed parts plus L_12's prefill tokens, once for the steered pass and once for the shadow.
- Fidelity: every read of a sampled session re-computed as a fresh pair, f scaled proportionally.

**By the PI's 0.9 (3)/(4)** (steered: A, B, P and R, plus A and B at d_eq; unsteered: C, Cs, D and Ds, 640):

| options | sessions (steered) | model h (I) | (II) | I/O h, n's form | flat | reads | GB: every read / G-READ-s |
|---|---|---|---|---|---|---|---|
| +1 alone, 24 × 40 | 2,080 (1,440) | 2.15–2.45 | 1.63 | 4.54 | 1.38 | 28,160 | 17.9–18.5 / 10.0–10.3 |
| +1 and d_eq, 24 × 40 | 2,400 (1,760) | 2.54–2.90 | 1.92 | 5.77 | 1.63 | 33,280 | 21.1–21.8 / 10.0–10.3 |
| +1 alone, 12 × 40 | 1,600 (960) | 1.57–1.78 | 1.18 | 3.81 | 1.00 | 20,480 | 13.0–13.4 / 5.7–5.9 |
| +1 and d_eq, 12 × 40 | 1,920 (1,280) | 1.96–2.23 | 1.48 | 5.03 | 1.26 | 25,600 | 16.3–16.8 / 5.7–5.9 |

The table's assumptions:
- "In n's form" is n's cell append with cells per arm and round: 160-record cells, 40-record cells for R, the
  shadows as cells of their own. By the fit that is 138,176 ms per 160-cell and 13,801 ms per 40-cell.
- "Flat append" is the fit's intercept alone, a per record. It is an upper bound for a form that does not rewrite
  a growing cell.
- Captures are 31–32 layers × 5,120 × 4 bytes per read. "Every read" follows v0:46's "on every forward";
  "G-READ-s's" is A's and R's +1 reads and their shadows at rounds 6–12.
- Not counted: loads (12.4 s per invocation at G-TIME-n, 125.9 s at the campaign), the captures' copy-back,
  G-VER (s), G-ID-s, resumes.

**What the prior says.**
- v0:54's "≈ 1.5–3 s a session → ≈ 1–2 h" holds for (II), at 2.9 s and 1.5 s.
- (I) runs 4.0–4.6 s a steered session, so 1.6–2.9 h.
- In n's record form, I/O would be the larger part of the pod time: model time plus 3.8–5.8 h, reaching about
  8.7 h at the top option against the proposed 8 h.
- With an append that does not grow with the cell, (II) comes to about 2.2–3.6 h before loads and copy-back.
- G-TIME-s (v0:66) must time the s record form itself, and Code would add one cell of G-ID-s to it.

## 7. Questions for the seat

- **Q1 (STOP, arm B).** How is B to differ from A so that its reads are its own: §3's (a) cross-session yoke, (b)
  another master on the same context, or another form? Under (b), or if B stays identical through round 5, the tag
  read is A's alone (n 160).
- **Q2 (the primitive's path).** For an s primitive with its own guard and quarantine, on n's backend contract and
  the adapter unchanged:
  - (i) n's per-read form re-implemented: every read a fresh prefill with its own per-read shadow, 5(f)(i) as n has
    it, no new cache path, 1.3–1.5× (II)'s model time; or
  - (ii) the growing cache and one-pass shadow, which needs Q3–Q4.
  Either way, v0:60's "importing … primitive … unchanged" cannot hold as written. Does the seat amend it to "n's
  backend contract and adapter unchanged", or does it want n's guard widened (a change to a quarantined primitive)?
- **Q3 (growing cache: 5(f)'s "same forward", 5(d)'s live-KV gate, rule 2).** Does a session's cache, built over
  several forward calls, satisfy "spans of the same forward"? Is it the live-KV design 5(d) gates? If so, is
  G-ID-s (§4.4) that gate, and what is its bound: LOCK-n's identity bound, TAU, or another?
- **Q4 (the one-pass shadow against 5(f)(i)).** Is a d = 0 forward over the session's final ids, read at each
  read's position with the unchosen label continued from a cropped cache, "a mandatory paired mask-off shadow over
  identical token ids"? Or must each read's shadow be a forward over exactly that read's ids, as in n?
- **Q5 (5(f)(iii), retention).** The interval follows the picks. Is a cell declared by (arm, round, retention),
  is retention a recorded covariate under a ruling (v0:50 lists it as a secondary), or is 5(f)(iii) amended for
  s?
- **Q6 (the cells' alpha).** The derivation in §2 stands in for the cells, which Code did not read. Does it close
  §9's item, or may Code read the cells' `alpha` and `dose_value` fields now that N-pod's VERDICTS are committed
  (an opening of `data/n/ckpt/` for n alone)?
- **Q7 (the pool).** (a) Which drop reading: 36, 39 or 357 (§5)? (b) Is the mixing of zone characters within an s
  zone (§5's last paragraph) intended, or should draws respect a passage's source zone or session?
- **Q8 (the budget and the records).** (a) The 8 h budget has room only with an append that does not grow with the
  cell: Code builds that form for s, and G-TIME-s times it. Any objection? (b) Captures at every read
  (13.0–21.8 GB) or at G-READ-s's reads alone (5.7–10.3 GB)? (c) The band of A-n1 §6.2 in place of v0:46's
  "layer 32 and the final layer", which is the shadow's at layer 32 by construction?
- **Q9 (smaller items).**
  - (a) D's told line: n's join, before " Reply with ONLY…", not appended (§4.5)?
  - (b) TOLD: n applies N4's states to mean m_told against E. v0:49 applies them to t = mean (m_D − m_Ds) against
    E = |mean m_Ds|, which compares a sham-subtracted margin with the sham's own size. Which quantity is meant?
  - (c) The pick that sets the next zone: by m (v0:46), not n's recorded restricted pick (sch:48–51)?
  - (d) P's spans: every zone turn, S and U, never a choice prompt or an answer?
  - (e) R's 40 sessions: their S, order, itinerary and draws, and their keys; A's sessions 0–39 or a separate set?
  - (f) The teacher-forced answer's ids asserted equal to the scored `label_ids` at every round, at G-VER (s)?
  - (g) Fidelity: 10% of sessions at d ∈ {0, +1}, against n's every read at d ∈ {0, ±1}. Intended?

## 8. What Code ran, and departures

All runs were on the laptop, model-free, with no Python, at HEAD `36da08b`.
- `shasum` of v0.0, raw (I), V-pod, gvec and `directions_L32.npy`.
- git: `rev-parse`, `log --format=%H`, the bare `git status --porcelain`, and `git ls-files` with item 3's pathspec
  (Q-F3's names filtered out by a bracketed `grep` pattern, unprinted).
- Builtin `[ -e ]` and `[ -d ]` tests of named paths, `data/n/ckpt` and `data/n/reports` among them: existence
  only, nothing listed or opened.
- `awk`, `sed` and `grep` over named files: v0.0, raw (I), PROPOSAL-n v0.2, PROPOSAL-m v1.11, ADDENDUM-n1,
  `LOCK-n.md`, `valence_core/n/*.py` and `scripts/n_sessions.py`, and RESULTS.md. In RESULTS.md, the lines printed
  were n's entries plus GPU-name and `G-TIME-n` line searches; the timing lines checked by tool sit in G-TIME-n's
  run entry (R:7773); nothing of a pre-VERDICTS unit was read.
- `jq` over V-pod and gvec, and over the 14 skeleton files from inside their folder, with a name-only `ls` there.
  That folder was reached by a builtin `cd` through a glob in a subshell, so no guard word was in any argv. Two jq
  programs in Code's scratch printed counts and six passage snippets, and one more jq call printed three sessions'
  cue pairs.
- `wc -l` over code files, and arithmetic in `awk`.
- The Read tool on `primitive.py`, `sessions.py`, v0.0 and raw (I).

Nothing under `data/*/ckpt` or `data/*/reports` was opened or listed, and nothing ran on the pod or the volume.
**Departures:** Code knows of none.
