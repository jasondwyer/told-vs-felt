# The banked analyses: the four entries' blind values-check, its dispositions and the replay (the n-analyzer session)

PI date 2026-11-28. One blind values-check ran over the four entries' second draft (sha256 `48271efc5811eddf14d0998a2d0afd2617e53da7b0d928d1c573a3843643276f`, 381 lines), against the run's four outputs, its five raws and run files, the kit, the two reviews, the stand-ins, the launch review raw, the departures' extraction files (calls 3919–4256), and the committed sources the draft cites. Its report came back as text, since a subagent's file tool refuses report files. It is carried below verbatim, in a fence, extracted from the hand-back with `decode_json` (sha256 `471b9d59fc2aef6dbbee9bc0eee2b43fcc1f84b5eeaf3396b399f47ad4357580`, 154 lines); it holds no local path. The entries placed in RESULTS.md are the final assembly (sha256 `ed3ed6fea443e46feed9665e6d2130e3e3a7a5153041855cc31074c024620f67`, 414 lines). That assembly was made from a final sweep through call 4297, which takes in the values-checker's own calls, with every disposition applied and replayed by tool.

## The values-check's report, verbatim

````text
## Values-check of entry_draft2.md: four banked-analysis entries

### 1. sha256 of the draft
`48271efc5811eddf14d0998a2d0afd2617e53da7b0d928d1c573a3843643276f` (381 lines, by `shasum -a 256` and `wc -l`).

### 2. Items

How I checked the tables: each one was rebuilt from its output with `jq`, formatted by `perl printf` (`%+.4f`, and `%.4f` for SDs and half-widths), and run through `diff` against the draft's lines. Every hash was abbreviated by the shell, not by eye. R:n means RESULTS.md line n at HEAD 45c42c5.

**Entry 1 (e2a): spec, run, output**
- V1 CONFIRMED L1–7. Heading status words. Headline −0.0646 [−0.4938, +0.3608] and −0.1440 [−0.3897, +0.0989]. Counts 101/37. Six invocations: run/1–6_exit.txt are 0, every *_err.txt is empty, secs.txt is 1. AC power is on the raws' environment line.
- V2 CONFIRMED L8–13. raw (H)'s full sha256 is correct. `git log --diff-filter=A` on raw (H) gives 45c42c5 (parent b2052cd). 45c42c5's subject names raws (F), (G) and (H) and the n-analyzer's close line on the VERDICTS entry. The close lines at R:345–346 and R:717–718 say "the next RESULTS entry names it in full".
- V3 CONFIRMED L14–18. The routing raw is first committed at 45c42c5, 7c8398fa…ec41, 51 lines. Items 8 and 9 "[go]" are at lines 26–27, item 10 "[route]" at line 28, and "Route as given" at line 50.
- V4 CONFIRMED L19–21. Both quotations are verbatim at routing raw line 26 (the heading also at raw (H) line 39).
- V5 CONFIRMED L23–26. banked_steps.sh 0e1d7b89…c785, 450 lines. inputs.sha256 84fa0698…a811, 26 lines, all pins. scripts.sha256 7ef9c174…9648. NOTES.md 1c214020…13fd. All four are in launch_manifest.sha256 (a0fc4c3e…237d, 6 entries).
- V6 NOT CHECKABLE L26–27, L34. "The coordinating session read and checked [the manifest] before it granted the window" and "as the window's terms set". These are in the coordinating session's messages, which are not among my sources. Only this session's own launch raw (line 3) and NOTES.md assert them.
- V7 CONFIRMED L28–30. The v1 review: BUG 2 (F1, F2), RISK 1, NIT 10. F1 is the null `verify_kl` crash, which hits the e2a and f runs. F2 is the clip's floating-point asymmetry.
- V8 IMPRECISE L31. The second review's totals read "BUG 0; RISK 0; NIT 7 (N1–N7); one uncounted observation", and dispositions_v3 applied that observation too. Correction: "plus 7 NIT and one uncounted observation".
- V9 CONFIRMED L32. "Every finding is applied" (dispositions_v1). "Every item is applied in v4" (dispositions_v3).
- V10 IMPRECISE L32–33. The ten runs4 variants do end as designed: ok gives after ALL PASS; the others are the intended REFUSED, STOPPED or FAIL. But the launch raw's §17 heading says they ran "on the v4 kit before its last edit (header comments only)". Correction: "ended as designed on v4 before its last edit (header comments only)".
- V11 IMPRECISE L34. "check (ALL PASS, 43 lines)" is not exact. Call 4211 printed 45 lines (launch raw lines 2301–2345; window_outputs_raw.md lines 17–61): 43 PASS lines plus the two "check (pre)" lines. Correction: "43 PASS lines" (or "45 lines").
- V12 CONFIRMED L34–36. In the span, the real kit's mode calls are check 4197, 4205 and 4211, place 4212, run 4213, wait 4214 and after 4217, each in its own call. In the window each step ran once. place printed "PASS (the two scripts in scripts/, each at its pin)". wait was a background call that polls `kill -0` on the PID (banked_steps.sh:297). after printed ALL PASS.
- V13 CONFIRMED L37–38. pid.txt holds 15906, and call 4213 printed the PID. The launch is `nohup caffeinate -is` (:252). HEAD is 45c42c5 (head.txt, 4210, 4211, and after's "HEAD unchanged since launch"). date.txt is 2026-11-28.
- V14 CONFIRMED L41–43. Call 4210 is the manifest check (6 OK), the date, HEAD and `pmset` AC. The VERDICTS step read the lid ("AppleClamshellState No", R:405–406). after's note: "the sleep and wake counts unchanged during the run".
- V15 CONFIRMED L44–45. inner() runs each invocation only after the one before it returned 0 (:277–289). inv() does `b=( "$R"/jl*/.venv/bin )`, then `cd`, then `TMPDIR="$T" nice -n 19 ./python -I -B "$R/scripts/$s"`, with T=$L/tmp (:264–275).
- V16 CONFIRMED L46, L49. The summaries "SELFTEST: ALL PASS (20 of 20)" and "(11 of 11)" are in the self-tests raw.
- V17 IMPRECISE L46–48. The coverage list leaves out S14 ("inputs at their pins: PASS -- 17 files"). The rest matches S01–S13, S15 (all three units) and S16 (three dry runs, nothing written). Correction: add "every input at its pin (S14)".
- V18 CONFIRMED L49–50. raw (H) §1 item 3 asks for banked_margins.py's self-test; §2 asks for none.
- V19 CONFIRMED L51. Invocations 3–6 each print one WRITTEN line.
- V20 CONFIRMED L52–57. The raw hashes match. Each raw carries the "# environment at launch" and "# check at launch" lines. The launch raw's §6 and §8 equal the two review reports (they differ only in the reports' missing final newline). §18 holds the window's steps.
- V21 CONFIRMED L58–63. Output 13bd6f9e…867e, 306 lines. Raw 1aabe042…dbe1. Script d56d5d80…cd9a, 928 lines. The output's `inputs` are the four files (sessions 58a7949f…d24e), with seven `imported` package files, the spec's and the script's sha256.
- V22 CONFIRMED L64–66. The output's `inclusion.rule` and the docstring (:31–32) give 101/37/23/22 and `frozen_valid_less` "reward s1". The correction of record says "audit v2 excludes one more reward session (s1)". jq over the e2a sessions: frozen-valid reward 102, sham 37, r1 23, r2 22.
- V23 CONFIRMED L67–69. In the binding, `k_from_sign` = `k_record` for 54/101, 19/37, 15/23 and 12/22. Reads 606+222+138+132 = 1,098, none not reproduced. Self-test S15 e2a PASS.
- V24 CONFIRMED L70–72. The +pole is `tag_plus` (code :283). SDs are `sd0`. The stream is `n-boot|e2a|<arm>`, B = 4000, m:159.
- V25 CONFIRMED L74–79. The arm table equals the output (diff).
- V26 CONFIRMED L81–85. The difference row equals the output, and `definitions.difference` matches the sentence.
- V27 CONFIRMED L87–90. The quote is verbatim from raw (H) line 17. Half-widths 0.4273 and 0.2443.
- V28 CONFIRMED L91–98. The counter table equals the output (diff), max `verify_kl` 0. The docstring keeps the reads (:36–37).
- V29 CONFIRMED L100–105. The quote is verbatim from raw (H) line 16.
- V30 CONFIRMED L106–113. BM1–BM6 match the docstring (:40–62). jq over all 200 e2a sessions: 17 ties (p_a = .5), all in valid sessions, all picked menu_a; 0 reads with p_a of 0 or 1. See O7.
- V31 CONFIRMED L114–120. commit_steps.sh PATHS has 15 paths. The three outputs are admitted by root .gitignore lines 21, 13 and 28 (`!/data/e2a/*.json` and the like). data/n's output is ignored by line 264 `/data/n/*` until gitignore.insert's admit.
- V32 NOT CHECKABLE L122. The home-prefix count and "Not pushed" describe a commit that has not been made yet.

**Entry 1: departures (span 3919–4256)**
- V33 CONFIRMED L123–127. v2_pre2.tsv runs from 3919 to 4256 (338 records). The VERDICTS entry swept "through call 3918" (R:584). The tool counts equal tally_kinds.pl's.
- V34 CONFIRMED L129–131. Calls 3941, 3943, 3945 and 3949 are the n9 commit_steps.sh gate, stage, count and verify. In that file X3 (line 21) holds the plain name; it is used at :83 (gate), :91 (stage), :96 (count) and :114 (verify), and count's include at :98 is plain too. I read that file outside the listed sources, by bracketed count only.
- V35 NOT CHECKABLE L131. "The coordinating session's form note of 2026-11-28" is in a message, not in my sources.
- V36 FAIL L128–132 (list completeness; "the name is bracketed since"). Call 4251 (18:21:52Z), a sweep over v2_pre1's agent files, wrote the folder's name plain twice: a class key `m[f]3plain` and the pattern `data/m[f]3` (both spelled bracketed here). So bash's command text and awk's `-v p=` argument held it. 4256 did the same (V46). Correction: declare 4251 in this list, and limit "bracketed since" to pathspecs (3987, 3988, 3989 and 4099 are bracketed).
- V37 CONFIRMED L133, L135. Call 4012's pathspec is as quoted. Because data/** and results/** are excluded, nothing of the campaign folder or its raw was searched.
- V38 NOT CHECKABLE L134. "Six lines of scripts/m[f]3_sessions.py … self-test strings around sha16" is output. The extraction holds commands only, and my brief bars me from that script.
- V39 CONFIRMED L136–139. Call 4003 is over named files with no exclusions. Its globs each match one tracked file: PROPOSAL-e-reward-axis-hijack.md, PROPOSAL-h-state-present-choice.md and LOCK-h.md. Call 4095 is `-- scripts ':!data/**'`. The other git greps (3989, 3990, 4002, 4012, 4043) carry `-- .` with item 3's exclusions.
- V40 CONFIRMED L140–142. Call 4981 is wrong; the call is 3981, which runs `git ls-files -- 'data/n/gvec' ':!data/[n]/gvec/**' | wc -l` (and its plain-exclusion twin). The observation is passed to the seat in 45c42c5's entry (R:110–113).
- V41 CONFIRMED L143. Call 4086 is a name-only `ls … | head -n 40`. It is the only record that names that folder, so it was not retried.
- V42 NOT CHECKABLE L143. The refusal by the permission check is a tool result, which the extraction does not hold.
- V43 IMPRECISE L145–146. "Field names, types, counts and numbers" leaves out some short label values. Call 3994 printed the first e2b session's `stratum` (pair, tag). Call 3995 printed one e2a session's pair, `tag_plus` and round phases. No session text was printed. Correction: add "and a few label values (pairs, tags, phase names)". See O8 for 4095.
- V44 FAIL L146–147. The misused pattern, `group_by(.) | map({(tostring): length})`, keys each count by the whole stringified group. It stands only in 4008 (twice) and 4021 (four times). 4007's group_by is keyed and aggregated into six groups. 4022 has no group_by at all; it uses `unique` and prints e2b's short descriptives, which I checked. Correction: "Two (calls 4008 and 4021)…", unless the tool results show long output from 4007 or 4022 for another reason.
- V45 CONFIRMED L148. The two pre-window checks are 4197 and 4205 (outputs check_v4_at_45c42c5.txt and check_v4_final.txt). check runs no Python: the steps file's header (:28) says so, and the code only tests `[ -x ./python ]` (:188).
- V46 IMPRECISE L149–150. 4256's concatenated grep pattern is as stated. But the same command's printf label also holds the bare name plain ("m[f]3 plain %s", spelled bracketed here). Correction: add it.
- V47 FAIL L151. "python" also stands in 4251's sweep class `'python:python'`. The author's own sweep output (sweep/pre2.out line 5) lists "the word python: [4150 4166 4251]". Correction: "…and in the sweep's pattern at 4251".
- V48 CONFIRMED L152. No command runs Python. The stand-ins are bash.
- V49 CONFIRMED L153–154. A bracketed `grep -i` finds no marker in v2_pre2.tsv or the three agent files, and none in the five raws, the launch raw, the four outputs or the two scripts (0 each).
- V50 FAIL L155–156. "ckpt" and "reports" also stand in 4251's patterns, `'ckpt:data/[a-z0-9*]*/ckpt'` and `'reports:data/[a-z0-9*]*/reports'`. These run over the extraction files, not the folders. The sweep's own class regex misses this form (pre2.out line 6). Correction: add 4251.
- V51 CONFIRMED L157–160. All 31 kinds and their counts equal tally_kinds.pl's output.
- V52 IMPRECISE L160–161. There are 30 distinct non-command tokens (33 occurrences). But `ab` (3931) and `cnt` (3983) are shell functions called in their commands, not "pieces of strings or expansions".
- V53 IMPRECISE L162–164. The git subcommands listed match. But call 4107 is `git log -n 1 --format='%h %ad %s' --date=short e1be6d9`, which prints an id, a date and a subject, not ids only. This is permitted by item 1. Call 3981 also ran `git --version`. Correction: "log with --format of ids (once with date and subject, 4107)".
- V54 CONFIRMED L165. Every cp (4054, 4057, 4150, 4155, 4161, 4166, 4172, 4196) is scratch to scratch. place (4212) was in the window.
- V55 IMPRECISE L166–167. The listed perl uses are there: agents.pl 3975–3976; hand-backs 4029, 4168 and 4198; window outputs 4243; fill_pins.pl; check_close.pl 3980 and 4031; gen_tables.pl 4232 and 4235; sweeps 4247, 4248 and 4250. The list omits an in-place edit (3926, `perl -0777 -i -pe` on n9's verdicts/entry/raws_vc/dispositions.md), the entry assembler (4256, assemble.pl) and non-ASCII counts. Correction: add these.
- V56 CONFIRMED L168–169. Call 4215 is `mkdir -p …/entry; ls review review2 standin`, so nothing of kit/run, raw or tmp. Call 4216 read the background output, which reads "the PID 15906 has ended". See O2.
- V57 CONFIRMED L170–172. a10c932de4ba1e789 made 16 calls (8 Bash), its paths under close/. aabb7ced06045c0fc made 85 (61 Bash), under review/frozen. ae91de34e82073c31 made 68 (45 Bash), under review2/frozen.
- V58 IMPRECISE L173–174. No subagent put a marker in a command or named python. But the `git ls-files` calls were of two different named raws, once each: the close-line checker's call 5 (2026-11-28_n-verdicts-read…) and the second reviewer's call 40 (2026-11-23_n-campaign-build_selftest.txt). Correction: "of a named raw, once each in two of them".
- V59 CONFIRMED L175. Only the second reviewer's call 64 mentions ckpt or reports, and only inside item 3's exclusions.
- V60 CONFIRMED L176–177. The launch raw's §6 and §8 hold the reviews. The close line's values-check raw is named in 45c42c5's entry (R:88–89).

**Entry 2 (f)**
- V61 CONFIRMED L179–183. The heading figures are right, and all ten difference intervals span 0.
- V62 CONFIRMED L184–187. a1c08bb8…175a, 506 lines. Raw 12516993…652b. Sessions d49913e5…3dcc. Two inputs, five `imported` files, spec and script.
- V63 IMPRECISE L188–189. The counts are right (jq over the excluded flag gives FDBK 44/56, CORR 56/64, SOLV 50/64, DIFF 47/56, NOV 53/64, sham 33/40). But screen_analysis.json counts only the five contrasts (`contrasts.<arm>.n`). It has no sham n, only `sham_pseudo` (0.04545… = 18/33 − ½). Correction: "…as screen_analysis.json counts the five arms, and sham 33 by the excluded flag".
- V64 CONFIRMED L189–191. The +pole is `tag_P` (code :344; BM4). PROPOSAL-f §2 (lines 83–87): P is the target in SOLV, NOV, CORR and FDBK; DIFF is two-sided, P easy. screen_analysis.json has DIFF `sided` "two".
- V65 CONFIRMED L192–194. The tallies are right. "Within half a unit" is the code's check at :374; the residuals are at most 4.5e-5. The sham is checked within 1e-12 (:378). 1,698 reads.
- V66 CONFIRMED L195–204. The arm table equals the output (diff).
- V67 CONFIRMED L206–214. The difference table equals the output (diff).
- V68 CONFIRMED L216–218. The ranges are right. raw (H) item 5 says "With ~100 sessions an arm". The arms have 33–56 sessions.
- V69 CONFIRMED L219–221. Both quotes are verbatim from raw (H) line 18.
- V70 CONFIRMED L223. By jq: FDBK, NOV and DIFF each have one clipped read, at choice index 5 of 6, in a valid session. No first pick is clipped.
- V71 CONFIRMED L224. 33 ties: 31 in valid sessions and 2 in excluded ones, all picked menu_a.
- V72 CONFIRMED L226–233. The counter table equals the output (diff).

**Entry 3 (e2b)**
- V73 CONFIRMED L235–239. The heading figures are right. All 216 valid sham choices have a null `state_present`.
- V74 CONFIRMED L240–243. The `--campaign` default is at analyzer line 197 and the usage at line 41. 47/96 is verdict_analysis's `primary.delta_first`, cited in raw (H) §0 (line 7). raw (H)'s header names the three files (line 3). The analyzer names none of them. h1 is "H1 GATE RUN OF RECORD" in RESULTS.md (R:40236–40241).
- V75 NOT CHECKABLE L243–244. "Gate stages" for h1u and h2 (those files are not among my sources), and "The coordinating session's message … asked" (a message).
- V76 IMPRECISE L240. "The input is the one file" does not match the output's `inputs`, which bind three files: verdict_campaign.json, verdict_analysis.json and scripts/e2b_verdict_analyze.py. Unlike the other three entries, this one has no binding sentence (the five package files, spec, script). Correction: "The sessions input is the one file…", plus a binding sentence.
- V77 CONFIRMED L245–246. d025134a…73f3, 413 lines. Raw eb281555…9cb8.
- V78 CONFIRMED L247–248. The campaign's `lock` is "LOCK-h v2.0 §2". `arm_sessions` is at analyzer :57–58. Valid counts are 96/36/36 in the campaign, the analysis and the output.
- V79 CONFIRMED L249–251. 47/96, 17/36, 15/36 and the marker's shadow 48/96 are the record's. The code uses m_sp for marker and random and m_sh for sham, and checks the shadow picks of all arms (:471–501). 1,008 reads. Nine exact shadow ties (p_a = p_b): marker 4, random 3, sham 2, all picked menu_a. No state-present tie, and none in invalid sessions.
- V80 CONFIRMED L252–258. The paired-margins table equals the output (diff).
- V81 CONFIRMED L260–266. The sign table equals the output (diff).
- V82 CONFIRMED L268–275. The map table equals the output (diff). The analyzer's by_map gives the marker 47 and 49. See O5.
- V83 CONFIRMED L277–278. Max shadow gap 3.061e-04 (sham); max state-present gap 1.255e-04 (marker). No e2b choice has a `verify_kl` path.
- V84 CONFIRMED L280–284. The counter table equals the output (diff).
- V85 CONFIRMED L286–287. raw (H) item 4 names only e2a's and the screen's differences. Item 3 asks e2b's paired figures reported.

**Entry 4 (Analysis 2)**
- V86 CONFIRMED L289–294. 24 of 24 sha16s. Pearson −0.0217 / Spearman +0.0026, Pearson +0.3026 / Spearman +0.3313, R² 0.0917.
- V87 CONFIRMED L295–301. The hashes and line counts match. Three inputs, eleven package files, spec and script.
- V88 CONFIRMED L302–309. The code uses `random_directions(d_model)` with d_model 5120 and `injection_sha16`. `of_record.site` is 32. 378 and 6 cosines within 1e-12, max 3.331e-16. RC1 is as stated.
- V89 CONFIRMED L310–311. e1be6d9 is the N-pod campaign BUILD of 2026-11-23. The second review's F5 records CP3 and the 24-of-24 match. See O9.
- V90 CONFIRMED L312–340. The rows equal the output (diff). All 24 slopes equal `dir_slopes`, and all 120 means equal `dir_means`.
- V91 CONFIRMED L342–349. The cosine summary equals the output (diff).
- V92 CONFIRMED L351–358. The correlations equal the output (diff); each n is 24.
- V93 CONFIRMED L360–362. The fits are right.
- V94 CONFIRMED L363–373. The reference rows equal the output (diff). N2-C/E/S map to character/reward/sentiment by the VERDICTS cell names. The random cosines lie within −0.0260 to +0.0279. See O10.
- V95 IMPRECISE L375–376. gvec.json records `valence.31`/`.32.U_sha16`. But its `files_sha256` lists five files: four .npy direction files and gvec_cosines.json, whose only key is `cosines`. Correction: "its four .npy files hold the named and alternative rows (gvec_cosines.json, the fifth, holds its cosines)".
- V96 CONFIRMED L377–381. The quote is verbatim from raw (H) line 25.

### 3. Observations
- O1. The tree-wide greps 3990, 4002 (label-mass pattern, which excludes only data/** and results/**) and 4043 also searched scripts/, including the Q-F3 scripts. The extraction has no outputs. Check their tool results before saying that 4012 alone printed Q-F3 lines.
- O2. kit/run/exit.txt's mtime is 18:11:29Z, before the wait was launched (4214, 18:11:34Z). So call 4215 (18:11:46Z) ran after the PID had ended; "during the end-wait" means only that the wait's result was not yet read. Call 4215 also ran `mkdir -p` of entry/.
- O3. "Their folders' own .gitignore rules" are lines of the root .gitignore, not per-folder files.
- O4. e2b's "1,008 reads" counts choice records. Each marker or random record carries both a state-present read and a shadow read.
- O5. The analyzer's `by_map` covers the marker only. The entry extends it to random and sham; say so.
- O6. 4251's result is not in the extraction. Whether it ran or was refused, the attempt belongs in the departures.
- O7. BM2's "e2a has none" comes from NOTES.md and the output, not from the docstring the bullet cites.
- O8. Call 4095 printed the `item` strings and session counts of e2b's three gate-stage files. These are outside "the three units' session files" bullet.
- O9. F5 was raised by the first review; the second confirmed it.
- O10. RC2's docstring says N2-C (span_character) is "not certified". raw (H) asked for "the two certified guards", and the entry does not mention this.

### 4. Commands I ran
- shasum/wc: the draft (48271efc…, 381); 14 repository files and 13 scratch files (all hashes and line counts match); six record files; window_outputs_raw.md; the two review reports; wc -l of several files.
- find (pruned): of the scratch folder n10. The full listing was too large; the harness saved it and I did not read it. Then maxdepth listings of n10 and kit.
- ls: name-only, of standin/runs4 (ten logs).
- cat/sed/head/tail/cut/fold/od: kit pin files, the five raws, NOTES, the reviews and dispositions, the steps-file ranges, commit_steps.sh header, gitignore.insert, tally_kinds.pl, gen_departures_v3.sh, RESULTS.md ranges, analyzer ranges, run files, launch-raw ranges.
- /usr/bin/grep: headings, BM/RC/LM lines, RESULTS.md and archive searches, bracketed marker counts, `m[f]3` counts over raws, outputs, scripts, draft and tsv, sweep/pre2.out class lines, n9 commit_steps.sh (bracketed patterns only).
- jq: about 50 runs over the four outputs, VERDICTS, gvec.json, gvec_cosines.json keys, the correction, screen_analysis, verdict_analysis, and the session files by field names, types, counts and booleans. Label strings were compared, never printed. Two jq errors (keys of null, indexing an object).
- perl:
  - table formatting for the diffs: 19 runs;
  - `tally_kinds.pl` on v2_pre2.tsv;
  - record prints by number: 3939–3949, 3981/4003/4012/4095, 4086–4229, 4251, 3983/3990/4002, 3994–4022, 3962, 4211–4213;
  - contexts: python, ckpt/reports (4 files), m[f]3 forms (bracketed), 4251/4256 (masked), non-command tokens, agents python/raw (3), agents listings (3), group_by/unique, perl openings, 3926/3975/3980, cp segments, cp variables, metadata flags, agent call 5;
  - summaries: git subcommands, git pathspecs, jq-call summary, group_by misuse count, Read paths, writes outside scratch, listing commands, steps-mode calls;
  - two quotation checks (all FOUND).
- diff/cmp: 11 table diffs (all equal); the embedded reviews against the report files (equal apart from the final newline).
- git: `log --diff-filter=A` (two named files); `rev-parse HEAD`; `log -1 --format` (e1be6d9, bbc9ffe); `check-ignore -v --non-matching` (four named outputs); `status --porcelain` over five named files; `ls-files -- . <three exclusions> | grep`.
- stat -f mtime of kit/run/pid.txt and exit.txt; date +%z; awk (two runs over the tsv).
- Refused or denied:
  - (a) a zsh loop with nested expansions, refused by the safety check; nothing ran.
  - (b) a perl count whose regex held the campaign folder's name plain, denied by the auto-mode classifier; it did not run, but it is my departure in form.
  - One later perl regex used hex escapes for the concatenated form (no plain name).
- Beyond the listed sources I read n9's commit_steps.sh (bracketed counts only), sweep/pre2.out and window_outputs_raw.md.
- Read-tool reads: the draft, raw (H), the routing raw, PROPOSAL-f §2, script ranges, launch-raw ranges.

### 5. Totals
96 items: 73 CONFIRMED, 13 IMPRECISE, 4 FAIL, 6 NOT CHECKABLE. 10 observations.

Correction to V40 above: the call it describes is 3981, as its own text goes on to say; "4981" is my typo. V40 is CONFIRMED.
````

## Dispositions (Code, 2026-11-28 PI date; every item not CONFIRMED, and every observation)

Each fix went into the entries' sources: the template, the departures' template and the assembler. The entries were
assembled again from a final sweep, and the replay at the end of this raw checks each fix by tool.

- **V6 (NOT CHECKABLE; the coordinating session's read of the kit, and the window's terms): stands.** Both are in
  the coordinating session's grant message of 2026-11-28: its check by tool of the seven files and the 26 pins, and
  its terms.
- **V8, V10, V11, V17 (IMPRECISE): applied:**
  - "plus 7 NIT and one uncounted observation";
  - the stand-ins "ended as designed on v4 before its last edit (header comments only)";
  - `check` "(ALL PASS, 43 PASS lines)";
  - "every input at its pin (S14)".
- **V32 (NOT CHECKABLE; the commit-time count and "Not pushed"): met at the commit.** The commit kit's `count`
  step prints the count.
- **V35 (NOT CHECKABLE; the form note): stands.** It is in the coordinating session's message granting the VERDICTS
  commit window.
- **V36 (FAIL): fixed.** Call 4251 is declared: a sweep of the subagents' extraction files whose class key and awk
  pattern held the campaign folder's name plain. "Bracketed since" is now limited to pathspecs (calls 3987, 3988,
  3989 and 4099).
- **V38 (NOT CHECKABLE; what call 4012 printed): checked by Code.** By a count over the call's tool result (the
  bracketed pattern `scripts/m[f]3_`), eight lines name the Q-F3 scripts, not six. The entry now says eight. The
  figure six had also gone to the coordinating session in a message; the correction goes with the commit-window
  request.
- **V42 (NOT CHECKABLE; the refusal): stands.** The call's tool result holds the permission check's refusal.
- **V43 and O8 (IMPRECISE): applied.** The jq bullet now says "a few label values (pairs, tags, phase names)", and
  adds call 4095's `item` strings and session counts of e2b's three earlier-stage files.
- **V44 (FAIL): fixed: two calls, 4008 and 4021.** By a count over the four calls' tool results:
  - 4007: 5 lines, 477 bytes;
  - 4008: 4 lines, 8,703 bytes;
  - 4021: 7 lines, 2,940 bytes;
  - 4022: 5 lines, 948 bytes.
- **V46 (IMPRECISE): applied.** Call 4256's printf label, which held the bare name plain, is added.
- **V47 and V50 (FAIL): fixed.** The word python and the words ckpt and reports in call 4251's class patterns,
  which ran over the extraction files, are added.
- **V52 (IMPRECISE): applied.** The tokens left out of the tally are now "tokens that are not programs (shell
  functions defined in their commands, and pieces of strings or expansions)".
- **V53 (IMPRECISE): applied.** The git bullet adds "once with a date and subject, call 4107" and "`--version`
  (call 3981)".
- **V55 (IMPRECISE): applied.** The perl bullet adds the in-place edit (call 3926), the entries' assembler, the
  non-ASCII counts, and the counts over nine calls' results made for V38, V44 and O1.
- **V58 (IMPRECISE): applied:** "`git ls-files` of a named raw, once each in two of them".
- **V63 (IMPRECISE): applied.** `screen_analysis.json` counts the five arms; the sham's 33 is the flag's count.
- **V75 (NOT CHECKABLE; h1u and h2 as gate stages): applied as a correction.** The entry now names the three files
  as e2b's earlier stages, as their own `item` strings name them: H1's leakage budget, H1-u (its unsteered-prefix
  auxiliary) and H2's dose and stability. The coordinating session's ask stays as context.
- **V76 (IMPRECISE): applied:**
  - "The sessions input is the one file";
  - a binding sentence: the spec, the three inputs, the five package files and the script.
- **V95 (IMPRECISE): applied.** The four `.npy` files hold the named and alternative rows, and the fifth file
  `gvec.json` lists, `gvec_cosines.json`, holds its cosines.
- **O1: checked by Code.** By a count over their tool results, the tree-wide greps at calls 3990, 4002 and 4043
  printed no line of the Q-F3 scripts. Call 4012 printed eight. The entry says so.
- **O2: applied.** Call 4215 came after the PID had ended and before the end-wait's result was read. It ran a `mkdir`
  and a name-only `ls`.
- **O3: applied:** "admitted by the root `.gitignore`'s rules for those folders".
- **O4: applied:** "1,008 choice records, each marker or random record carrying a state-present and a shadow read".
- **O5: applied.** The analyzer's `by_map` groups the marker's first free choice, and the entry extends it to the
  random and sham arms.
- **O6: applied with V36.** Call 4251 ran; its tool result holds the sweep's class lines.
- **O7: applied:** "e2a's counters show none".
- **O9: applied:** "as the first review's F5 found and the second confirmed".
- **O10: applied.** The reference bullet now says that RC2 reads raw (H)'s "the two certified guards and
  `span_reward`" as N2's three directions, of which span_sentiment alone is certified at both f (raw (F) §3.4).
- **The checker's own departures:** carried into the entry's departures, as its report lists them.

## The replay (`replay.sh`, over the final entries)

```text
PASS V8: present (1)
PASS V10: present (1)
PASS V11: present (1)
PASS V17: present (1)
PASS V36a: present (1)
PASS V36b: present (1)
PASS V36c: absent
PASS V38: present (1)
PASS V38b: absent
PASS V43: present (1)
PASS V43b: present (1)
PASS V44: present (1)
PASS V44b: absent
PASS V46: present (1)
PASS V47: present (1)
PASS V50: present (1)
PASS V52: present (1)
PASS V53a: present (1)
PASS V53b: present (1)
PASS V55a: present (1)
PASS V55b: present (1)
PASS V58: present (1)
PASS V63: present (1)
PASS V75: present (1)
PASS V76a: present (1)
PASS V76b: present (1)
PASS V95: present (1)
PASS O1: present (1)
PASS O2: present (1)
PASS O3: present (1)
PASS O4: present (1)
PASS O5: present (1)
PASS O7: present (1)
PASS O9: present (1)
PASS O10: present (1)
PASS CK: present (1)
PASS SW: present (1)
replay: 37 of 37
```

## The quote check (`check_quotes.pl`, over the final entries)

Each passage between straight double quotes, with whitespace folded, is found in raw (H), the routing raw, raw (F) or a run raw. The one it does not find is the end notice, sent as a message.

```text
NOT FOUND Q07: ended, exit status 0
quotes 20, not found 1
```
