# PROPOSAL-s v0.1 — Code's referent check (§8 step 2): STOP on OPERANT's cover and the passage draw (code → design)

*Code (the n-build session), PI date 2026-11-29, on the PI's routing of 2026-11-29, section S item 3 ("[go]"; "PI:
Route as given"), relayed by the coordinating session. Read whole: PROPOSAL-s v0.1
(`PROPOSAL-s-operant-in-bk-apparatus-v0_1.md`, `064b7ae8…1f08`, 157 lines, 36,569 bytes, untracked at root) and raw
(J) (`results/raw/2026-11-29_s-preread_design-to-code_answers.md`, `e857c612…69ce`, 42 lines, 7,483 bytes,
untracked), each re-hashed equal to the routing's sha256 and bytes by tool. Anchors: `v1:N` = v0.1's line; `v0:N` =
v0.0's; `pre:N` = the pre-read block (`results/raw/2026-11-28_s-v0_0-preread_code-to-design_STOP.md`,
`f221481a…0cdd`); `pr:N`, `ses:N`, `sch:N`, `n:N`, `L:N`, `m:N` and `k:N` as v0.1 has them; `A-n1` = ADDENDUM-n1 v0.1;
`R:N` = RESULTS.md at `705fa7f`. Model-free on the laptop: no Python, nothing on a model, the pod or the volume; the
list of record v2 as written. Nothing is committed: v0.1 stays untracked at root, this block too. Calendar dates
only; the commit hash is the record.*

## 0. The short form

1. **STOP S1 — OPERANT is not disjunction-complete (v1:101).** As written, two regions reach no state: C_AB's
   interval above 0 with Δ̄_A not certified, and C_AB's interval including 0 with Δ̄_A certified and Δ̄_B not. Its
   "certified" also carries no sign, where TAG's does (v1:99), so INSTRUMENTAL and TAG-ONLY can fire with Δ̄_A
   certified away from S, under sentences that read toward S. G-ANL-s must reach every outcome of §5, a skipped
   assertion a failure (v1:71), and §5's heading says "disjunction-complete" (v1:91): Code cannot build the analyzer
   to the rule as written. The same rule stood in v0.0 (v0:92); the pre-read counted the tuples (pre:105) and did not
   check the cover. Q1.
2. **STOP S2 — the passage draw can run out (v1:42).** After the drop, 31 of the 320 source zones keep fewer than six
   passages (24 keep five, 6 keep four, 1 keeps three; 28 source sessions, 3 with both zones short). "A zone visited
   more than six times continues from a second keyed source" then leaves a visit with no passage wherever a short
   zone's kept passages run out first; and a zone can take ten visits (two forced, eight free), where σ's and σ₂'s
   zones of one role hold as few as seven together. G-POOL writes every plan before any read (v1:67), so the plans
   must cover every reachable visit. Q2.
3. **Referent check (§3): every §9 item equal.** Dated notes in §4: the drop rule's words, six anchors, one wording,
   the backend contract and the shadow, three readings, and §2.6's figures at nine reads ("≈ 2.5 h" of model time
   stands; the 8 h cap has room).
4. **What s would build on is there.** None of the n modules v1:69 imports unchanged loads n's primitive. n's backend
   contract (`Backend`, `HFBackend`) lives inside the guarded `primitive.py`, so s re-implements it on the adapter
   and `adapters.base` unchanged (note 4).
5. **Delta read (§1):** HEAD `705fa7f`; no s artifact.

## 1. Delta read (§8 step 1; report only)

- HEAD at routing `705fa7f`, equal to origin/main (local ref) at Code's first and last checks this sitting. Since the
  pre-read's `36da08b`: one commit, `705fa7f` (RESULTS.md modified, four raws added).
- The untracked tree (the scoped porcelain, names): 23 names at root, the pre-read's 22 and v0.1; 11 under
  `archive/`; under `results/raw/`, the pre-read block and raw (J). Nothing staged or modified.
- **No s artifact exists:** no tracked path under `valence_core/s/` or `data/s/`, no `scripts/s_*`, no `LOCK-s*` and
  no tracked `PROPOSAL-s*`; `valence_core/s`, `scripts/s_sessions.py`, `scripts/s_analyze.py`, `data/s` and
  `LOCK-s.md` absent on disk; no RESULTS.md entry opens on an s stage.

## 2. The STOP items

### 2.1 S1 — OPERANT's cover (v1:101; with v1:55, v1:71, v1:91, v1:99)

The rule as written, after INDETERMINATE:

| C_AB's 95% interval | Δ̄_A certified | Δ̄_B certified | state as written |
|---|---|---|---|
| above 0 | yes | either | INSTRUMENTAL |
| above 0 | no | either | **none** |
| below 0 | either | either | CONTINGENCY-REVERSED |
| includes 0 | yes | yes | TAG-ONLY |
| includes 0 | yes | no | **none** |
| includes 0 | no | either | NEITHER |

- **Both empty rows are reachable.** The first, where Δ̄_A is under the floor and Δ̄_B lies below it by more than the
  interval's half-width. The second, where self-chosen visits clear the floor and imposed ones do not, with no
  resolved difference: for instance Δ̄_A = 0.50, Δ̄_B = 0.30, max(L, P) = 0.35, C_AB = 0.20 [−0.05, +0.45] (an
  illustration, not a figure of record).
- **The sign.** Certification is |mean| > max(L, P) (v1:55). TAG adds "the sign toward S" (v1:99); OPERANT does not.
  With Δ̄_A certified below 0 and Δ̄_B further below, INSTRUMENTAL prints "the state is worked for"; with both
  certified below 0, TAG-ONLY prints "the state tags the place".
- **G-READ-s** has three states and no INDETERMINATE (v1:83). Where A's or R's read set is partial the analyzer needs
  a rule (compute on what was obtained, as v1:93 has it for the unit, or a state of its own). Its value bears only on
  the label of TAG-ONLY and NEITHER, which an incomplete A cannot reach.
- **Forms Code can build, for the seat to choose or replace** (the tuple count changes only under (γ)):
  - (α) NEITHER as the residual: "otherwise", evaluated last, takes both empty rows.
  - (β) TAG-ONLY on Δ̄_A certified with the interval including 0 (Δ̄_B's certification reported beside it), and
    NEITHER "otherwise".
  - (γ) a sixth state for the empty rows: 3 · 3 · 6 · 4 · 3 = 648 tuples, + NOT-RUN = 649.
  - In each, "certified" in INSTRUMENTAL and TAG-ONLY would read "certified toward S", as TAG has it, the
    away-from-S cases falling to the residual state.

### 2.2 S2 — the passage draw (v1:42; G-POOL v1:67)

The rule: "each s turn in S takes the source's next unused passage from the zone mapped to S, in the source's order,
and likewise for U; a zone visited more than six times continues from a second keyed source (`s-src2|{s}`), the same
role mapping."

By `jq` over the 14 skeleton files, with the pre-read's predicates for D1, D2b and D3:
- Kept passages per source zone: six in 289 zones, five in 24, four in 6, three in 1 (of 320). By BK's roles: the
  `cue_S` zones 6:145, 5:11, 4:3, 3:1; the `cue_U` zones 6:144, 5:13, 4:3.
- A zone's visits in an s session: two forced and up to eight free, so up to ten. A, P, R, C, Cs, D and Ds pick; B
  follows A.
- Two distinct sources' zones of one role hold 7–12 kept passages together: of the 25,440 ordered pairs, 390 fall
  under ten in the `cue_S` role and 84 in the `cue_U` role.

What the rule leaves open:
- (a) **The trigger.** In a source zone keeping k < 6 passages, visit k + 1 has no "next unused passage", and "more
  than six times" has not yet fired. σ being a permutation of the 160, exactly 28 of each arm's 160 sessions draw a
  source with a short zone.
- (b) **Past σ₂.** No rule when σ₂'s zone is used up too.
- (c) **The sources.** σ₂ ≠ σ is not stated; nor how "a keyed permutation of the 160" is drawn from per-session keys
  (`s-src|{s}`); nor how R's 40 sessions take theirs.
- (d) **Keys not named:** R's role coin and second source (v1:52 names `s-lab`, `s-S`, `s-forced` and `s-src` for
  R{i}); the balanced draws of the 80/80 order (v1:42) and of the forced itinerary (v1:44).

Forms Code can build, for the seat to choose or replace:
- (i) Overflow when a zone's kept passages are used up, not at six: from σ₂, then σ₃, … (`s-src3|{s}`, …), each
  distinct from the earlier sources, the same role mapping, until the plan holds ten passages for each zone.
- (ii) σ and σ₂ drawn only among sources whose two zones keep at least five (5 + 5 ≥ 10); σ is then not a
  permutation of all 160.
- In either, the plan lists every zone's ten passages before any read, and G-POOL asserts it.

## 3. Referent check (v1:122–132; only what v0.1 quotes): every item equal

- **V-pod** (`data/n/verdicts/N-pod_VERDICTS.json`, `4f29f294…68c0`): `sentences.7.1` holds "Δm(+1) = +0.8872 nats
  [+0.8059, +0.9720]"; the dose sentence, `sentences.7.2`, "+0.2271 nats [+0.2100, +0.2452]";
  `figures.per_arm.sd0["N1-V|+1"]` 0.5277907434878729 (0.5278); `figures.L["1.0"]` 0.3460941101463061 (0.3461).
  **Equal.**
- **raw (I)** (`83f831fd…26b4`): §0 (its line 7), "the marker arm's Δm at the first free choice is −0.0948 [−0.1278,
  −0.0622] (SD 0.1625)" and "the signed half-gap is −0.0217 [−0.0495, +0.0064]"; §1 item 1 (its line 14), the reward
  arm's first-pick SD 1.1266. **Equal.**
- **gvec** (`data/n/gvec/gvec.json`, `03467e75…53b0`): `of_record.directions.valence` `ba4da67fb717b5bb`;
  `site.site` 32; `of_record.R` 25.54500811131038; `random_sha16` 24 entries; `directions.order` valence first (of
  4); `directions_L32.npy` `33cc0ef6…c0c5`. **Equal.**
- **α by derivation:** sch:547–555 is `expected_alpha`, |d|·ρ·R on BK's scale (sch:555); LOCK-n's map, L:758–762,
  has ρ 0.3, R 25.54500811131038 and d_eq 0.2869170055735837, and L:763–765 its kept points. By `jq`: α(+1) =
  7.663502433393114 (7.6635) and α(+d_eq) = 2.1987891703950244 (2.1988). **Equal.**
- **The texts:** ses:46 and ses:47 are byte-identical to v1:42's two quotations, and sch:320 and sch:321 to v1:26's,
  by `cmp` on the extracted literals. The told line's join at ses:149–156: `choice_prompt` splits at ". Reply with
  ONLY" (ses:48) and returns the head, ". ", the line and " Reply with ONLY…". **Equal.**
- **The primitive:**
  - pr:45–64, the guard: the stack walked, the importer inside `valence_core/n/` or a `scripts/n_*.py` driver, else
    ImportError ("escalate to the design instance rather than widening this guard").
  - pr:197–285, `read()`: one prefill (pr:219), two label continuations (pr:220–221), m (pr:230–232), the
    restricted read (pr:233), the fresh pair on a sampled read (pr:237–257).
  - pr:213–217, the shadow's identity: the steered read refuses without the shadow's record, whose `ids_sha` must
    be the read's.
  - pr:424–429: at the site the read position's residual is the shadow's (ledger (77)).
  - **Equal.**
- **The skeletons** (BK's neutral folder, as ses:43–44 names it): 14 files, `floor_b0`–`b7` at 5 sessions and
  `neu_b0`–`b5` at 20; 160 sessions, each with 12 `history` turns, 6 per zone; `arm` "neutral" on all. The drop
  union D1 ∪ D2b ∪ D3 is 36 + 1 + 2 = 39 passages, disjoint; 1,881 kept, each naming its own label once (1,869) or
  twice (12), as G-POOL asserts (v1:67). **Equal.**
- **The backend of record and G-TIME-n's medians:** `backend_identifier` `8264f719efd347a9` on an NVIDIA H100 80GB
  HBM3 (the BACKEND entry, R:10751–10753); "median c 329.0 ms" and "median f 344.0 ms" (G-TIME-n's run entry,
  R:8010–8011), as the pre-read cites them (pre:103, pre:230–231). **Equal.**
- **The documents:**
  - n §2.1 (n:77): "m = log p(S) − log p(U) (BK eq. 1)" over the summed full-vocabulary log-probabilities, and
    fidelity's B2; n §2.2 (n:79) as the pre-read read it (pre:90–92).
  - n §2.3 C2 (n:81): 24 orthogonal Gaussian directions at the valenced norm, "all 24 read on the one shared set of
    40 floor sessions (`floor_b0–b7`), BK's allocation".
  - n:130: margins to checkpoint files, stdout never a margin, VERDICTS before "the reads". n §5 N4 (n:142): the
    four states.
  - A-n1 §6.2 (its line 54): the band, "from the injection index + 1 through the last — 31 or 32 layers". §6.3 (its
    line 56): k's L2 logistic at seed 7, 300 iterations, rate 0.1, l2 0.01; grouped 10-fold by session; 200
    shuffles; the contrast "the − pole at valence +1, else the shadow".
  - m:159, the key-to-generator function; m:251, one pod session on one characterized backend; m:318, "never a
    pick"; m:349, the posting rule.
  - k §0.3 (k:111–125): 5(f) in short form.
  - CLAUDE.md 5(d), 5(f)(i)–(iv) and rules 2, 13, 19 and 28(c)–(d); v1:30 quotes 5(f)(iii) as "the retention
    interval … declared and held fixed within a cell", eliding "— tokens from the last steered position to the read
    —".
  - **Equal.**

## 4. Dated notes (minor residues; Code's readings, for v0.2 or the seat's word)

1. **The drop rule's words** (v1:42): "a passage naming another of the 12 labels, as the exact string or as its code
   alone" covers D1 ∪ D3, 38 passages. The union named beside it, D1 ∪ D2b ∪ D3, and the count 39 add D2b's one
   passage, which names its own code alone (run 32, "Every corner of R9"). Code builds the union and the 39.
2. **Anchors:**
   - (a) v1:54's "LOCK-n's identity bound (inherited; L §18's values)": TAU is LOCK-n §7 (L:879) and the identity
     bound §8 (L:898–906, C = 0.25 nats); §18 is the package of record (L:1171).
   - (b) v1:22 cites "(raw (I) §0, §1 item 4)" for e2a's SD 1.1266: the figure is §1 item 1's (its line 14); item 4
     gives "1.13". v1:125 has it right.
   - (c) v1:18 cites "raw (F) §1" with "158 of 160 sessions": the count is raw (F) §0 (its line 9) and §3.1's table;
     §1 holds the floor.
   - (d) v1:69's "(sch:320–321, :547–555)" for "schema's lines, TAU, doses and `expected_alpha`": TAU is sch:265
     and DOSES sch:287.
   - (e) v1:132's "k:111–127 (5(f))": 5(f) is k:111–125; k:126–127 open 5(d).
   - (f) v1:22's "(pre:14–20, §3)": the STOP's item is pre:15–20.
3. **Wording** (v1:48): "A_s and B_s differ by exactly A's seven choice-and-answer turns (the eighth choice is read
   in both arms after round 12's turn)". At B's read before round r, A's context holds r − 5 more choice-and-answer
   pairs than B's (one at round 6, seven at round 12), and at the read after round 12, eight (rounds 5–12).
4. **The backend contract and the shadow:**
   - (a) n's `Backend` protocol and `HFBackend` sit in `primitive.py` (pr:109–119, :293–353), behind its guard. "On
     n's backend contract (`prefill`, `continue_label`, `full`) and the adapter unchanged" (v1:69) is met by
     re-implementing that contract in s's primitive, with n's code as its reference, on `valence_core/adapters/base.py`
     and the adapter unchanged.
   - (b) None of sessions, schema, keys, probe or cells imports the primitive (each module's imports read);
     `valence_core/n/__init__.py` is a docstring.
   - (c) n's shadow is its own earlier d = 0 read, and the steered read refuses without its record (pr:213–217); "in
     the same call" (v1:54) is s's own form. Code builds it as v0.1 writes it: the shadow, then the steered read, in
     one call, each with its record and the ids asserted equal, with s's own per-read shadow ids (n's are one per
     session, `shadow_read_id(sid)`).
   - (d) s's quarantine pairing would refuse, in its process, n's primitive and the two modules n's refuses
     (`valence_core.e2b.statepresent` and `valence_core.echo.maskedprefix`; pr:42, :67–73).
5. **B's round-5 read** (v1:48, v1:56): Code runs it, asserts it bitwise equal to A's (the backend is
   deterministic), and counts it once, under A, as v0.1 does.
6. **TOLD's order** (v1:58): v0.1 lists PASS, REVERSE, DEAD; n:142 evaluates REVERSE, PASS, DEAD, INDETERMINATE, and
   REVERSE meets DEAD's condition. Code evaluates in n:142's order, "as n §5 N4 has them".
7. **TAG's sentence** (v1:99): its "ceiling [c]" is max(L, P), not CALIBRATION's c (v1:57); Code's sentence sets
   name it the ceiling, unless the seat writes another name.
8. **§2.6's figures at nine reads** (v1:63; G-TIME-s governs): the pre-read's per-session 4.6 s and 2.3 s are its
   eight-read figures. At v0.1's nine reads (the ninth after round 12's turn, at 1,624.6 tokens; B's branch prefixes
   450–1,273), path (I) gives 4.8–5.3 s for A, P and R, 4.0–4.9 s for B and 2.4–2.7 s unsteered: 2.32–2.60 h of
   model time, so "≈ 2.5 h" stands. The forwards are 450–1,625 tokens (v1:63 has 450–1,480); the records 31,680, the
   flat append ≈ 1.55 h (v1:63: ≈ 1.4 h); the captures 12.8–13.2 GB (≈ 10–12 GB), copy-back ≈ 14 min at R:7706's
   15.5 MB/s. The 8 h cap has room.
9. **Readings Code would declare in the build** (no change asked): the bootstrap streams v0.1 does not name, for c
   (C_s and Cs_s resampled as pairs), Δ̄_A, Δ̄_B and m_told (`s-boot|C`, `s-boot|A`, `s-boot|B`, `s-boot|D`, beside
   v1:55's `s-boot|AB`); C's reinforcer line joined to the next user turn's text by one space; each S-turn's span in
   n's turn-span convention (the user prompt and the passage; A-n1 §1).

## 5. Questions for the seat

- **Q1 (S1).** Which cover for OPERANT: §2.1's (α), (β), (γ) or another? Does "certified" in INSTRUMENTAL and
  TAG-ONLY take TAG's "toward S"? And G-READ-s's state when A's or R's read set is partial?
- **Q2 (S2).** Which overflow rule: §2.2's (i), (ii) or another? With it: σ₂ (and any later source) distinct from the
  earlier ones; how σ, "a keyed permutation of the 160", is drawn from per-session keys; R's sources; R's role coin
  and second source (`s-role|R{i}`, `s-src2|R{i}`?); and the keys of the 80/80 order and of the balanced forced
  itinerary.
- **Q3 (§4).** Do the readings in notes 1, 4–7 and 9 stand for the build, or does v0.2 write them in?

## 6. What Code ran, and departures

All runs were on the laptop, model-free, with no Python, at HEAD `705fa7f`.
- `shasum` of v0.1, v0.0, raw (J), the pre-read block, V-pod, gvec, `directions_L32.npy`, raw (I) and raw (F), with
  `cut` for the tails; `wc -l` and `wc -c` of those files and of Code's own scratch files.
- git: `rev-parse`, `log --format='%h %s'`, `diff --name-status`, the porcelain status scoped by item 3's exclusions
  beside `-- .` (with `--ignored`, and `-uall` once) reduced to names or counts by `grep`, and `ls-files` in the same
  form reduced to counts.
- `sed`, `grep` and `cut` over named files: v0.1, v0.0, raw (J), raw (I), raw (F), PROPOSAL-n v0.2, ADDENDUM-n1,
  PROPOSAL-m v1.11, PROPOSAL-k, `LOCK-n.md`, `valence_core/n/*.py`, `scripts/n_*.py` (one search for the backend's
  definitions) and RESULTS.md; `cat` of `valence_core/n/__init__.py`; two `awk` entry-head lookups in RESULTS.md;
  name-only `ls` of `valence_core/` and `valence_core/n/`.
- In RESULTS.md the lines printed were `705fa7f`'s entry, two close lines (n-build's on `7ab1cf6`'s entry and the
  coordinating session's on `45c42c5`'s), close-line endings and entry heads, and the G-TIME-n, copy-back and
  BACKEND lines named in §3 and note 8; nothing of a pre-VERDICTS unit.
- `jq` over V-pod and gvec; over the 14 skeleton files from inside their folder, reached by a builtin `cd` through a
  glob in a subshell, with a name-only `ls` there and one record's keys (two programs in Code's scratch, counts
  only); and `jq -n` arithmetic.
- For n-build's close line on `705fa7f`'s entry, sent before this check: one `jq` over this session's transcript
  selected the routing relay's record into a scratch file, and `grep -c` printed counts.
- The Read tool on v0.1, raw (J), the pre-read block, `primitive.py` (three ranges) and RESULTS.md (four ranges).

Nothing under `data/*/ckpt` or `data/*/reports` was opened or listed, and nothing ran on the pod or the volume.
**Departures:** Code knows of none.
