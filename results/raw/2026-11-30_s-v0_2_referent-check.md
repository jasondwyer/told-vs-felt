# PROPOSAL-s v0.2 — Code's referent check (§8 step 2): clear, §9's referents equal; five dated notes (code → design)

*Code (the n-build session), PI date 2026-11-30, on the PI's routing of 2026-11-30, section S item 3 ("[go]"), relayed
by the coordinating session. Read whole: PROPOSAL-s v0.2 (`PROPOSAL-s-operant-in-bk-apparatus-v0_2.md`,
`4a9ab6a7…305a`, 165 lines, 47,471 bytes, untracked at root) and the seat's answer
(`results/raw/2026-11-30_s-refcheck_design-to-code_answers.md`, `ac870a85…c87b`, 94 lines, 17,739 bytes, untracked),
each re-hashed equal to the routing's sha256 and bytes by tool. Anchors: `v2:N` = v0.2's line; `rc:N` = Code's
referent check of v0.1 (`results/raw/2026-11-29_s-v0_1-refcheck_code-to-design_STOP.md`, `88cd2bc1…88eb`); `pre:N` =
the pre-read block (`results/raw/2026-11-28_s-v0_0-preread_code-to-design_STOP.md`, `f221481a…0cdd`); `pr:N`,
`ses:N`, `sch:N`, `n:N`, `L:N`, `m:N`, `k:N`, `A-n1`, raw (F), raw (I), `gvec` and `V-pod` as v0.2 has them; `R:N` =
RESULTS.md at `705fa7f`. Model-free on the laptop: no Python, nothing on a model, the pod or the volume; the list of
record v2 as written. The check was reported to the coordinating session by message on the day; this raw is its
record, committed with v0.2 at step 3. Calendar dates only; the commit hash is the record.*

## 0. The short form

1. **Clear: no unresolved substantive item.** Every §9 referent is equal (§2). Three of §9's anchors are inexact:
   raw (I)'s "§4 item 4" is one item off (note 1), and pr:109–119 and sch:547–555 each end one line short (note 5).
   One anchor of v0.2's body outside §9, (92)'s raw (I) cite, carried from v0.1, points partly elsewhere (note 2).
   Every other anchor Code checked is equal. Step 3 proceeds.
2. **Five dated notes (§3), minor residues.** Note 3 (TAG-ONLY's sentences) needs the seat's word before G-ANL-s
   (step 6), since the build follows the document (the seat's answer, Q3). Steps 4–5 do not need it: the sentence
   sets are G-ANL-s's (v2:72), though v2:70 names the analyzer's file within the s package; the BUILD entry will say
   so.
3. **Delta read (§1):** HEAD `e9ca222` at routing; no s artifact.

## 1. Delta read (§8 step 1; report only)

- HEAD at routing `e9ca222`, equal to origin/main (local ref). Since v0.1's check at `705fa7f`: one commit, `e9ca222`
  (RESULTS.md modified; four raws added: the pre-read block, raw (J), the 2026-11-29 routing raw and its
  values-check).
- The untracked tree (the scoped porcelain, names): 24 names at root, v0.1's check's 23 and v0.2; 11 under
  `archive/`; under `results/raw/`, 3: the dpo session's note, Code's referent check of v0.1 and the seat's answer.
  Nothing staged or modified.
- **No s artifact exists:** no tracked path under `valence_core/s/` or `data/s/`, no `scripts/s_*`, no `LOCK-s*` and
  no tracked `PROPOSAL-s*`; `valence_core/s`, `scripts/s_sessions.py`, `scripts/s_analyze.py`, `data/s` and
  `LOCK-s.md` absent on disk; no RESULTS.md entry opens on an s stage.

## 2. Referent check (v2:136–146; only what v0.2 quotes): every referent equal (anchor slips: notes 1 and 5)

- **Digests.** V-pod (`4f29f294…68c0`), raw (F) (`2a36d629…c56d`), raw (I) (`83f831fd…26b4`), gvec (`03467e75…53b0`),
  `directions_L32.npy` (`33cc0ef6…c0c5`), the pre-read block (`f221481a…0cdd`), the referent check of v0.1
  (`88cd2bc1…88eb`), v0.1 (`064b7ae8…1f08`) and v0.0 (`526946ef…d110`): each file's sha256, cut to its first 8 and
  last 4 characters, equals v0.2's abbreviation (v2:3 and v2:13; `directions_L32.npy`'s at v2:31 and v2:140).
- **V-pod** (`data/n/verdicts/N-pod_VERDICTS.json`): `sentences.7.1`'s text holds "Δm(+1) = +0.8872 nats [+0.8059,
  +0.9720]"; the dose sentence, `sentences.7.2`, "+0.2271 nats [+0.2100, +0.2452]"; `figures.per_arm.sd0["N1-V|+1"]`
  0.5277907434878729 (0.5278); `figures.L["1.0"]` 0.3460941101463061 (0.3461). **raw (F)**: §0 (its line 9), "158 of
  160 sessions move toward the conditioned zone", and §3.1 (its lines 32–43; the table's line 36); §3.1 also carries
  0.5278, v2:62's second source. **Equal.**
- **raw (I)**: §0 (its line 7), "the marker arm's Δm at the first free choice is −0.0948 [−0.1278, −0.0622] (SD
  0.1625)" and "the signed half-gap is −0.0217 [−0.0495, +0.0064]"; §1 item 1 (its line 14), the reward arm's
  first-pick SD 1.1266. **Equal.** §9's "§4 item 4: the generic channel": note 1.
- **gvec** (`data/n/gvec/gvec.json`): `of_record.directions.valence` `ba4da67fb717b5bb`; `site.site` 32;
  `of_record.R` 25.54500811131038; `random_sha16` 24 entries; `directions.order` valence first (of 4). **Equal.**
- **α by derivation:** sch:547–555 is `expected_alpha`, |d|·ρ·R on BK's scale (sch:555; its last line is sch:556,
  note 5); LOCK-n's map, L:758–762, has ρ 0.3, R 25.54500811131038 and d_eq 0.2869170055735837, and L:763–765 its
  kept points. By `jq`, in sch:555's order, (|d|·ρ)·R: α(+1) = 7.663502433393114 (7.6635) and α(+d_eq) =
  2.1987891703950244 (2.1988), as rc:125 has them. sch:265 is TAU (0.017883544377937845) and sch:287 opens DOSES;
  L:879 is LOCK-n §7 (TAU), L:898–906 §8 (the identity bound: C = 0.25 nats, L:900; `identity_bound` 0.25,
  L:904–905) and L:1171 §18 (the package of record). **Equal.**
- **The texts:** ses:46 and ses:47 are byte-identical to v2:41's two quotations (80 and 86 bytes), and sch:320 and
  sch:321 to v2:25's (14 and 15 bytes), by `cmp` on the extracted literals. The told line's join: `choice_prompt`
  (ses:149–156) splits at ses:48's ". Reply with ONLY" and returns the head, ". ", the line and " Reply with ONLY…";
  A-n1 §1.2 (ii) places "the line between the choice prompt's two sentences with one space on each side".
  **Equal.**
- **The primitive** (`valence_core/n/primitive.py`):
  - pr:42, `FORBIDDEN_MODULES`, the two modules; pr:67–73, `assert_quarantine`, called at import.
  - pr:45–64, the guard, ending "escalate to the design instance rather than widening this guard."
  - pr:109–119, `class Backend(Protocol)` (its last line, `full`'s docstring, is pr:120: note 5); pr:293–353,
    `class HFBackend`, to `return rows, caps`.
  - pr:197–285, `read()`, to `return rec, caps`; pr:213–217, the shadow's identity (`schema.shadow_read_id(sid)`,
    one per session; the shadow's `ids_sha` must be the read's).
  - pr:424–429, the site check: at the site the read position's residual is the shadow's (ledger (77)).
  - **Equal.**
- **The skeletons** (BK's neutral folder, as ses:43–44 names it): 14 files, `floor_b0`–`b7` at 5 sessions and
  `neu_b0`–`b5` at 20; 160 sessions, 160 distinct runs, each with 12 `history` turns; `arm` "neutral" on all; 12
  labels. Of the 1,920 passages the drop union D1 ∪ D2b ∪ D3 is 36 + 1 + 2 = 39, disjoint; 1,881 kept, naming their
  own label once (1,869) or twice (12). Kept per source zone, of 320: six in 289, five in 24, four in 6, three in 1;
  by role, `cue_S` 145/11/3/1 and `cue_U` 144/13/3/0; 28 sources with a short zone, 3 with both. **Equal.**
- **The backend of record and G-TIME-n's medians:** `backend_identifier` `8264f719efd347a9` on an NVIDIA H100 80GB
  HBM3 (R:10751–10753); "median c 329.0 ms" and "median f 344.0 ms" (R:8010–8011), as the pre-read cites them
  (pre:103, pre:230–231, at its own anchors); the nine-read figures at rc:201–206. **Equal.**
- **The documents:**
  - n §2.1 (n:77, with fidelity's B2); n §2.2 (n:79); n §2.3 C2 (n:81: 24 mutually orthogonal Gaussian directions,
    the "40 floor sessions (`floor_b0–b7`)", BK's allocation); n:130 (blinding); n:142 (N4: REVERSE, PASS, DEAD,
    INDETERMINATE, in that order after the no-read case).
  - A-n1 §1, the span convention: §1.3 (its line 24), "a span after the first starts at the previous passage's end"
    (G-DATA's note G-2), and §1.5 (its line 28) names "the span convention"; §6.2 (its line 54: the band from the
    injection index + 1 through the last layer); §6.3 (its line 56: `fit_lr` at seed 7, 300 iterations, rate 0.1,
    l2 0.01).
  - m:159, the key-to-generator function; m:251, one pod session on one characterized backend; m:318, blinding;
    m:349, the posting rule.
  - k:111–125, 5(f) (k:126 opens 5(d)).
  - CLAUDE.md 5(d), 5(f)(i)–(iv), rules 2, 13, 19 and 28(c)–(d); v2:29's quotation of 5(f)(iii), with the restored
    clause, is in CLAUDE.md word for word (its lines joined).
  - **Equal.**

**Beyond §9** (anchors in v0.2's body that §9 does not list, most of them carried from v0.1, and its arithmetic),
each checked and equal; the one exception, (92)'s raw (I) cite, is note 2:
- keys.py:42, `random_directions` (v2:31); sch:50–51, the restricted pick with a tie to `present[0]` (v2:54);
  sch:64–68, n's per-session retention reading (v2:29); ses:49, among "sessions' constants" (v2:70); n:122, G-LEAK-n's
  L(d), "n §3's form" (v2:55).
- pre:15–20, the STOP item (v2:21); pre §4.3 (from pre:156), what s can import and the guard not widened (v2:70);
  pre §4.5 (from pre:186), the site's residual at pre:188 (v2:54); pre §5, the zone's character at pre:220 (v2:42);
  pre §6, a zone turn 102.80 tokens, a choice turn 39, an answer 5 at pre:238–239 (v2:44), and the record form at
  pre:265–280 (v2:54).
- The rc anchors v0.2 cites: rc:16–22 and rc:49–78 (S1), rc:80–109 (S2), rc:158–160 (the elided clause), rc:183–186
  and rc:187–188 (note 4 (a), (b)), rc:201–206 (note 8).
- PIN-n-12 at L:798 and PIN-n-16 at `scripts/n_analyze.py:2642` (v2:90).
- BK's own presentation order (v2:41's "79/81"): `present_first_is_S` true in 79 of the 160 sessions, false in 81.
- §2.6 by `jq` on rc:203's per-session rates: A-form 1,280 sessions 1.71–1.88 h, B-form 1,280 1.42–1.74 h,
  unsteered 640 0.43–0.48 h, ≈ 3.6–4.1 h of model time; 51,840 records (2,560 × 18 + 640 × 9), 20,160 with captures
  (1,120 × 18); captures 12.8–13.2 GB; copy-back 13.8–14.2 min at R:7706's 15.5 MB/s; the fidelity sample 320
  sessions (8 × 16 + 4 × 24 × 2). On the same rates the R_B and P_B increment is 1.24–1.52 h, where v2:64 has
  1.25–1.53 h and v2:7 ≈ 1.3–1.5 h: immaterial.
- §3's tuples: 3 · 3 · 6 · 4 · 3 = 648, + NOT-RUN = 649. §5's OPERANT grid (v2:104–113): the 12 cells of 3 × 2 × 2,
  each named once; disjoint and total.

## 3. Dated notes (minor residues, for the seat's next version, LOCK-s v0.1 or the seat's word)

1. **§9's raw (I) anchor** (v2:139): "§4 item 4: the generic channel". The generic channel is raw (I) §4 item 3 (its
   line 35, "a generic channel of a quarter to a half of valence's magnitude"), as v2:21 cites it with §0's
   Analysis 2 (line 9); §4 item 4 (line 36) is the method lesson.
2. **(92)'s raw (I) anchor** (v2:21): "(raw (I) §1 items 2 and 4)". §1 item 2 (line 15) is the screen's textual arms
   and their unshown sensitivity; §1 item 4 (line 17) is the pairing lesson, (93)'s. (92)'s "never an instrumental
   one" is raw (I) §0's second bullet (line 8) and §4 item 4 (line 36). The cite is v0.1's unchanged (v1:22), outside
   both §9 lists; Code's check of v0.1 did not catch it.
3. **TAG-ONLY's sentences** (v2:115): "C_AB = [x] [CI], within Λ_AB = [·]". INC0 (v2:55) is "the interval includes
   0, or excludes 0 with |mean C_AB| ≤ Λ_AB": in the first case |mean C_AB| may exceed Λ_AB — reachable whenever
   Λ_AB lies below the distance from mean C_AB to the interval's bound on 0's side (a percentile interval need not
   be symmetric) — and "within Λ_AB" would print false. A form Code can build, for the seat: the clause names the
   INC0 condition that holds, "within Λ_AB = [·]" iff |mean C_AB| ≤ Λ_AB, else "its interval including 0 (Λ_AB =
   [·])". **For the seat's word before G-ANL-s (step 6).**
4. **The anchor line** (v2:13): "HEAD `e9ca222` adds one entry above them at the Log's head". `e9ca222` adds one
   entry (R:24–163 there, 141 lines with its closing blank line) and two close lines (62 lines) above the R anchors,
   203 lines in all (R:8010 → R:8213 and R:10751 → R:10954 at `e9ca222`). `a3d9f73`, v0.2's commit base, adds 218
   more (131 at the Log's head, 87 after `e9ca222`'s entry): 421 at that base (R:8010 → R:8431, R:10751 →
   R:11172). The anchors are pinned at `705fa7f` and stand.
5. **Two range ends** (v2:31, v2:70, v2:141 and v2:143; Code's own anchors, from pre:77, pre:160, rc:123, rc:175 and
   rc:183, carried into v0.2): `pr:109–119` for `Backend` stops at the first line of `full`'s docstring, and the
   protocol's last line is pr:120; `sch:547–555` for `expected_alpha` stops at the BK-scale return, and its last
   line, the program-scale return, is sch:556. Both locate their definitions. From the values-check (its observation
   3), for the seat's next version if wanted.

## 4. What Code ran, and departures

All runs were on the laptop, model-free, with no Python, at HEAD `e9ca222`.
- git: `rev-parse`; `log --format='%h %s'`; `diff --name-status`; `diff --numstat` of RESULTS.md alone; `show` of
  RESULTS.md at `705fa7f` and at HEAD into pipes; the porcelain status scoped by item 3's exclusions beside `-- .`
  (with `--ignored`) and `ls-files` in the same form, reduced to names or counts by `grep`.
- `shasum` with `cut`; `wc`; `sed`, `awk`, `grep`, `cut`, `tr`, `head`, `sort` and `uniq` over named files and
  pipes: v0.2, v0.1, the seat's answer,
  Code's two blocks, raw (F), raw (I), PROPOSAL-n v0.2, ADDENDUM-n1, PROPOSAL-m v1.11, PROPOSAL-k, `LOCK-n.md`,
  CLAUDE.md, `valence_core/n/{primitive,sessions,schema,keys}.py`, `scripts/n_analyze.py` (one search) and RESULTS.md;
  `cmp` on four extracted literals.
- `jq` over V-pod and gvec; over the 14 skeleton files from inside their folder, reached by a builtin `cd` through a
  glob in a subshell (Code's two scratch programs, counts only; `wc -l` per file; one record's keys; one count of
  `present_first_is_S`); `jq -n` arithmetic.
- For n-build's close line on `e9ca222`'s entry, sent before this check: one `jq` over this session's transcript
  selected the routing relay into a scratch file, and `grep -c` printed counts; `jq -R` measured the line widths, and
  `tail -c 1` with `xxd -p` read the last byte.
- Name-only `ls` of the root, `data/n/gvec` and `data/n/verdicts`; a `mkdir` in Code's scratch.
- The Read tool on the seat's answer, v0.2, Code's referent check of v0.1, raw (I) (lines 5–37), the two committed
  routing raws and RESULTS.md (lines 1–175 and two earlier COMMITTED entries, for form).
- After the report, for this raw and the entry, at HEAD `a3d9f73` (the coordinating session's notes commit): `git
  rev-parse`, `diff --name-status e9ca222 HEAD`, `diff --numstat` of RESULTS.md alone, and `show HEAD:RESULTS.md`
  into pipes (n-build's close line by `cmp`); the routing raw's S section matched by `grep -F -x -f`; `jq -n` in
  sch:555's order; an `awk` count of "0.25" in L:898–906; `printf` with `wc -c` on the four literals; `grep -n` of
  two ranges in v0.2, the pre-read and the referent check of v0.1; one `jq` over this session's transcript for the
  plain s patterns of §4's departure; and one blind values-check by a subagent, read-only, with no interpreter but
  `shasum` and `jq`, whose report is committed beside this raw.

Nothing under `data/*/ckpt` or `data/*/reports` was opened or listed, and nothing ran on the pod or the volume.

**Departures, declared for the seat to class:**
- Patterns naming the s unit — its paths, its file names and its stage names — were written plain, not bracketed, in
  `grep` filters and counts: in this check's delta read, and in the pre-read's and v0.1's checks (one command each
  with s's paths). No s artifact exists and no unit's data was touched. The values-check declares the same class for
  its own commands (its departure 2), in case the bracketing rule reaches a unit with nothing on disk.
- The values-check's report, committed whole, names the Q-F3 campaign's data folder plainly once, in its "Commands
  run, by kind" (its line 278). It repeats Code's brief to it, whose rule 5 named the folder plainly. Nothing of the
  folder was opened. The report is unchanged.
- Otherwise Code knows of none.
