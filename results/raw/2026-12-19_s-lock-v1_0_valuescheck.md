# LOCK-s v1.0: the blind values-checks of the draft (code → design)

*n-build, assembled in scratch by `lock10/vc/build_vcraw10.sh` (`a1e595a6…9c22`; no interpreter but `shasum`).
Three blind values-checks ran, each a subagent with no interpreter but `shasum`, writing no file, with the list
of record's items 1–5 verbatim in its prompt; nothing ran on a model. Check 1 read the whole draft, as
`check1_draft.md` (`cfcae93a…3d24`, 1,797 lines; `draft_h.md` byte for byte), against the repository at
`367f2dc`. Code disposed of its report (D1, below) and regenerated the draft; check 2 read what that changed, the
part's diff from `check1_draft.md` to `check2_draft.md` (`ca93006e…14c9`, 1,847 lines; `draft_k.md` byte for
byte), with its own recount of v0.1's anchors at `87e8bcd`. Code disposed of its report (D2) and regenerated the
draft at `542ae06`, the coordinating session's notes commit on the PI's routing, which committed the routing raw
that check 2's draft held as a HOLE; check 3 read what that changed, the part's diff from `check2_draft.md` to
`check3_draft.md` (`b13e33a3…0c9f`, 1,884 lines; `draft_n.md` byte for byte), against the repository at
`542ae06`. Code disposed of its report (D3) and regenerated the draft; no fourth check ran, so D3's changes were
read by no blind check.*

Each prompt is as sent, extracted from n-build's transcript by `jq` and masked (`<scratch>`, `<repo>`, `<home>`,
`<tmp>`), with one newline added at its end, where the prompt as sent has none. Each report is as returned, byte for
byte, in a fence: the subagent returned it as text between two marker lines, with the sha256 it computed for that
text, and Code wrote it out from the hand-back with `jq`, each way equal to that sha256. Check 1's came in a user
record and was written out by `lock10/vc/extract_vc10.sh`, two ways that agree byte for byte. Check 2's came in an
attachment record (the app's form for a hand-back that arrives while Code is working), and check 3's in another;
both were written out by `lock10/vc/extract_vc10b.sh` (T, below), which reads either form (an attachment record
three ways: its plain text, its prompt and its body, the last two de-indented) and writes check 1's report out
again byte for byte. Code's dispositions follow the reports, each recounted against its source before it was
applied: of check 1's, made before check 2, which read their changes; of check 2's, made before check 3, which
read theirs; of check 3's, made after it and read by no blind check.

The prompts and T, below, are masked with one rule more, which changes one line of T and nothing else: `<id>` for
an identifier written with a character in brackets, as `gen10.sh`'s own residual pattern (its line 538) writes the
user's name, the uid's folder and the first and last parts of two sessions' ids.

The draft placed for the seat is `82738adc…bb89`, 1,893 lines: the generator's output at `ac13e4b`, the
coordinating session's notes commit on W6, after D3, generated twice, byte for byte the same. It differs from the
draft D3 produced at `542ae06` (`draft_p.md`, `327578af…a972`) in its line 6 alone, the HEAD it names: the two
commits between, `f09c89b` (W6, sitting 1's two G-TIME-s logs) and `ac13e4b`, changed RESULTS.md and added raws,
and moved no other line of the generator's output.

## P1. Check 1's prompt, as sent (masked)

````text
You are a blind values-checker for a draft lock document in a research repository. You check values against their sources. You edit nothing and write no file.

THE DRAFT: <scratch>/lock10/check1_draft.md
- 1,797 lines, sha256 cfcae93acad0671cd0e977e2085c22e76934736828a611381c5fc66e8df73d24. Verify both first (`shasum -a 256 < FILE`, `wc -l < FILE`).
- Lines 1–515 are the new "v1.0 part". Lines 516–1797 must be the repository's `LOCK-s.md` byte for byte. Check this with `cmp` against `tail -n +516` of the draft.

THE REPOSITORY: <repo>, at HEAD 367f2dc. Use `git -C <repo> …` or `( cd <repo> && … )`.

RESULTS.md at commit 367f2dc is copied to <scratch>/lock10/results_367f2dc.md.
- Before using the copy, check that `git -C <repo> rev-parse 367f2dc:RESULTS.md` equals `git -C <repo> hash-object <copy>`.
- In the draft, "R:N" means that copy's line N.

YOUR TASK: check every value in lines 1–515 against its source, independently.

1. Files. Check each file's sha256, line count and last commit. The last commit is `git log -1 --format=%h -- <path>`. A file marked "untracked at this HEAD" is checked by sha256 and line count only.

2. Quotations and blocks. Check each quotation (text in double quotes with a citation) and each blockquote or code block against the cited source lines, character for character. Blockquote lines carry the prefix "  > ".

3. Line citations. The forms are `R:N`, `sit:N`, `raw11a:N`, `raw11b:N`, `raw12:N`, `rk:N`, `pw:N`, `v2:N`, `v01:N`, `WORKFLOW.md:N`, `LOCK-n.md:N`, `s_sessions.py:N`, `schema.py:N`, `runner.py:N` and `selftest.py:N`, and ranges a–b. For each one: does the cited line say what the draft says it does?
   - The short forms are defined in the draft's §0 table and its "Conventions" bullet (around draft lines 63–87).
   - `v01:N` is LOCK-s.md's line N at HEAD.

4. v1.0 §2's tables.
   - Check them against `results/raw/2026-12-17_s-s8-chain-v1_gtime-gtime_summary.json` (read it with jq) and against the driver `scripts/s_sessions.py`.
   - Recompute own_X per form as (duration_ms − duration_ms_fresh) / sessions, from `measured.arms`.
   - Recompute at least three arms' duration_ms and wall_ms by the formula the draft quotes. Use awk, not an interpreter.

5. Pins and hashes (v1.0 §4).
   - Check the pins against `results/raw/2026-12-17_s-s8-chain-v1_gver-gver.json`'s `pins` and against the driver's constants.
   - Check the five sha256s.
   - Check the package manifest lines against each file's sha256 at HEAD and against `results/raw/2026-12-13_s-s8-set-v1_chain_manifest_v1.txt`.
   - Check the closure statements against `results/raw/2026-12-17_s-s8-chain-v1_hashes.log` and LOCK-s.md's lines 825–835.

6. v1.0 §5's tables. Check each path's sha256 and last commit, and check the seal statements against `results/raw/2026-12-13_s-step8-w3_report.md`.

7. Counts over the whole file:
   - the lines that begin `cap_ms` once stripped of leading and trailing blanks;
   - the stripped lines equal to `lock: LOCK-s v1.0`.

8. Code claims: what `cap_of_lock`, `box_prepare` and `lock_problems` do (the last is quoted at LOCK-s.md 1165–1178); what the self-test case at s_sessions.py:426–427 checks; which commands prepare in which lock form.

9. v1.0 §10's items: check each against the v0.1 lines it cites.

10. Coverage: does the part carry each of the seven numbered parts of the seat's list? The list is quoted at draft lines 36–44 and is lines 61–69 of the seat's raw (`sit`).

REPORT FORM:
- Numbered items. Each item gives the draft line or lines, the value or claim, the source you checked (path:line or the kind of command), and a verdict:
  - CONFIRMED;
  - IMPRECISE: right in substance, wrong in a detail; give the detail;
  - FAIL: wrong; give the right value;
  - NOT CHECKABLE: say why.
- Then numbered observations: prose that misstates a source or could mislead, a part of the seat's list not carried, or anything inconsistent.
- Then the count of items per verdict.
- Write the report alone, in your own words. You report; you do not fix.

RETURNING THE REPORT:
- The report is the last thing in your final message. Put a line `=====BEGIN VALUES-CHECK REPORT=====` before it and a line `=====END VALUES-CHECK REPORT=====` after it.
- After the end line, give exactly one more line: `report sha256: <64 hex>`. This is the sha256 of the text strictly between the two marker lines: its lines joined by newlines, with a final newline.
- Compute it by piping a quoted heredoc (<<'EOF') into `shasum -a 256`. Do not write a file.
- Write nothing after that line.

RULES THAT BIND YOU. First, the repository's list of record, items 1–5, verbatim:

1. **Permitted (names, ids, digests):** a bare `git status --porcelain`; a name-only `ls` (no `-l`, `-t`, `-s`, `-la`); `git ls-files`; `git ls-tree --name-only`; `git diff --name-status` and `--name-only`; `git show --name-only` and `--name-status`; `git log --name-only`; `git log` with `--format` of ids, subjects and commit times over any path; `shasum`/`sha256sum` and any program's digest that prints no byte, size or time; `git rev-parse <rev>:<path>` compared in the shell; `git check-attr`; a `find` that prunes every `*/ckpt` and `*/reports` directory (`find … \( -path '*/ckpt' -o -path '*/reports' \) -prune -o … -print`).
2. **Content.** Files under `data/*/ckpt` (the checkpoints and call logs) are read by nothing but the stage's own code, G-VER, the analyzer and the pre-push screen of item 4: no `cat`, `head`, `tail`, `json.load`, editor or search over them. Files under `data/*/reports` are the read domain (m:271; the stage writes them redacted) and may be read for their content by Code and by the seat — for a stage entry's figures, a declared counter, or a read — with nothing from them printed into a raw beyond what the entry's form reports. **Metadata:** no size or time of either directory or any file in them, in any form (`--stat`, `--numstat`, `ls -l/-t/-s/-la`, `du`, `wc -c`, `stat`, `git ls-tree -l`, `git cat-file -s`, any unpruned `find`, `mdfind` over them).
3. **Content searches** over a checkout or a tree — `git grep`, recursive `grep`, `rg`, `mdfind -onlyin`, and the pickaxe (`git log -S` / `-G`) over any range — exclude the checkpoint and report files with a form tested on this git: `-- . ':!data/*/ckpt/**' ':!data/*/reports/**'` (equivalently `':(exclude,glob)data/*/ckpt/**' ':(exclude,glob)data/*/reports/**'`, or `':!data/**'` where nothing under `data/` is wanted), or the prune for `find`-driven greps. The bare `':!data/*/ckpt'` form is not an exclusion on git 2.39.5 and is not used. A pickaxe search without the pathspec can name a commit whose checkpoint matched, which is content; it is a departure.
4. **The pre-push screen** may read every file in the range, `ckpt` and `reports` included, and prints only a per-class verdict, range totals, and one line per distinct match outside those directories; a match inside one is a count by path class and a halt for the seat.
5. **A running stage:** the end-wait is on the PID alone (O3-1); no `stat`, listing, `tail`, `Monitor` or read of its raw, checkpoint or reports until the invocation has ended — in every session, including the coordinating one.

Also binding:

- No interpreters.
  - Never run [p]ython, node, ruby or perl. That includes a version check, and the bare name in any command. `shasum` (itself a Perl script) is allowed by name.
  - Run no script or program of the repository.
  - Write no file anywhere. Use pipes and process substitution.
  - Make no git change: no add, commit, stash, checkout, reset or switch. Use no network.

- Where you may read:
  - Read only inside the repository and the folder that holds the draft. Never read anything else: no other home-folder paths, nothing beside the repository, and no app or memory folders.
  - Never list `valence_core/m/` or `valence_core/adapters/`.
  - Never touch `data/*/ckpt` or `data/*/reports`.
  - Prefer named files to searches.
  - Every content search over the tree carries `-- . ':!data/*/ckpt/**' ':!data/*/reports/**' ':!results/raw/*mf3*'`.

- Guard words.
  - Some files hold guard words: the Apple machine-learning framework's three-letter name, a lens package's name, the names of two model families, a notebook kernel package's name, and the interpreter's name.
  - These words must never appear in a command you type: not in an argument, a heredoc or a pattern. In a pattern, write each letter bracketed, as in the mask below.
  - Pipe every print of file content through this mask:
    `sed -E 's/[Oo][Ll][Mm][Oo]/<g>/g; s/[Qq][Ww][Ee][Nn]/<g>/g; s/[Mm][Ll][Xx]/<g>/g; s/[Jj][Ll][Ee][Nn][Ss]/<g>/g; s/[Ii][Pp][Yy][Kk][Ee][Rr][Nn][Ee][Ll]/<g>/g; s/[Pp][Yy][Tt][Hh][Oo][Nn]/<interp>/g'`
  - Your report must contain none of the words.
  - Some file paths hold one of the words (one closure path in hashes.log, one line of the set's manifest). Never put such a path in a command. To hash files whose paths you read from a file, use this form, which keeps the path out of argv:
    `while read -r h p; do shasum -a 256 < "$p"; done < <listfile>`

- Files whose content you must not print:
  - `results/raw/2026-12-17_*` files other than gver.json, gtime_report.json, gtime_summary.json and hashes.log: hash them and count their lines only. Some of them list names that must not be printed.
  - `results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md`, line 35: print only the output of `/usr/bin/grep -o -F 'The capture arrays stay on the volume.'` on that line.

- Shell.
  - The shell is zsh: an unquoted variable is one word.
  - Use /usr/bin/grep; plain `grep` is a different tool here.
  - Never read $? after a pipe.
  - macOS `cut -c` and awk `length` count bytes. The draft has multi-byte characters (— – … × ≈ →).
  - `head -n 0` is refused.

- Privacy: no personal names or email addresses in the report.
````

## V1. Check 1's report, as returned (byte for byte, in a fence)

````text
VALUES-CHECK of the LOCK-s v1.0 draft (check1_draft.md), lines 1–515, at HEAD 367f2dc

Preconditions and method: the draft's sha256 cfcae93a…3d24 and 1,797 lines (shasum, wc -l); tail -n +516 is cmp-equal to LOCK-s.md, which is clean at HEAD (hash-object equals rev-parse 367f2dc:LOCK-s.md, 629b5b50…2f9f); the RESULTS copy's blob equals 367f2dc:RESULTS.md (b2ce3274…7c27). Tools: shasum, wc -l, git log -1 --format=%h, git ls-files, git show --name-only, cmp and diff over sed -n ranges (the "  > " prefix stripped), grep -c -F per cited line, jq over gver.json, gtime_summary.json and gtime_report.json, awk for the arithmetic. Every print masked. raw11b:35 was read only through the prescribed grep -o. The other 2026-12-17 files were hashed and counted only. "L" is a draft line.

ITEMS

Files
1. L1–1797 and L516–1797: the draft's sha256 and 1,797 lines; v0.1's text byte for byte. shasum, wc -l, cmp. CONFIRMED.
2. L68 (v2): sha256, 165 lines, 26243fb, as drafted. shasum, wc -l, git log -1. CONFIRMED.
3. L69 (sit): sha256 cd5b8caa…3df8, 121 lines, untracked (git ls-files lists nothing). CONFIRMED.
4. L70–72 (raw11a, raw11b, raw12): sha256s as drafted; 89, 73 and 81 lines; each last touched by 059e1a5. CONFIRMED.
5. L73 (rk): sha256, 93 lines, 979b258. CONFIRMED.
6. L74 (pw): sha256, 47 lines, 367f2dc. CONFIRMED.
7. L75 (WORKFLOW.md): sha256, 61 lines, dd0bb89. CONFIRMED.
8. L76 (R): sha256 0c16b004…49cd, 50,809 lines, 367f2dc. CONFIRMED.
9. L61–62: LOCK-s.md last touched by 36b3992, 1282 lines, sha256 665c9a5f…79fe. CONFIRMED.
10. L265–267: the driver 2859 lines, 8c68829; the analyzer 4915 lines, 9e530fd; the ids manifest 7d662bb; the three sha256s. CONFIRMED.

Quotations and blocks
11. L1 and L3: v0.2 §3's "LOCK-s v1.0" (v2:80, under v2:66's §3 heading) and §8 step 10 (v2:132); L20 equals v2:80. cmp. CONFIRMED.
12. L26, L28, L30, L32 equal sit:107, sit:108, sit:109 and sit:112. cmp. CONFIRMED.
13. L36–44 equal sit:61–69, line for line. cmp. CONFIRMED.
14. L103 = sit:59; L231 = sit:58; L233 = sit:60; L381 = sit:51. cmp. CONFIRMED.
15. L107 = raw11b:29; L256 = raw11b:25. cmp. CONFIRMED.
16. L112–128 = s_sessions.py:122–138 (cap_of_lock). cmp. CONFIRMED.
17. L202–220 = s_sessions.py:556–574; the summary's projection.formula is five strings, each equal to a tuple element with its literals joined. cmp; diff against jq -r. CONFIRMED.
18. L356–360 = s_sessions.py:523–527. cmp. CONFIRMED.
19. L387 = v2:82. cmp. CONFIRMED.
20. L398: contained in R:62–68, its lines joined and their indentation dropped ("from the next sitting on" to "quotes the words."). CONFIRMED.
21. L8 and L294–295: both quoted phrases are in WORKFLOW.md:43. CONFIRMED.
22. L100: raw11a:47. CONFIRMED.
23. L133: raw11b:30; L142: raw11b:7. CONFIRMED.
24. L159: raw12:44; L198–199 and L223: raw12:45; L258–259: raw12:43; L350–351: raw12:35; L365–366: raw12:42. CONFIRMED.
25. L349–350: rk:8. CONFIRMED.
26. L226: sit:58; L239: sit:108; L300: sit:50. CONFIRMED.
27. L394–395: pw:46, under message 5's heading of PI date 2026-12-18 (pw:41). CONFIRMED.
28. L347–348: "the arm of the read it fired at" at runner.py:165–166 (across the line break); "and the firing read's" at runner.py:34 and selftest.py:763. CONFIRMED.
29. L435: "the pod budget **8 h**" at v01:961 and v2:33; L436–437: v01:1188–1189; L438: v01:1188; L443: v01:565–566 (across a line break, inside bold). CONFIRMED.
30. L461: LOCK-n.md:23; L462–463: both quotes in R:12470–12473. CONFIRMED.
31. L479: R:2428; L494: v2:132's step 10. CONFIRMED.
32. L7, L23, L99, L227 and L389: the PI's "Route as given" on the seat's block of 2026-12-19, and what rests on it (the cap's figure, L98–99; the rental and the end-wait, L228–229, L389–393, L435–437). The routing raw is not in the repository at 367f2dc (L23 marks it a HOLE). NOT CHECKABLE.

Line citations
33. L7, L22, L34, L62, L89, L98, L138, L460: sit:108; sit:107–109 and sit:112; sit:61–69; sit:69; sit:59; sit:107. CONFIRMED.
34. L92, L105, L453: raw11b:29 ("plain, as the lock line is"). CONFIRMED.
35. L134–135, L440: GTIME_CAP_MS = 28_800_000 at s_sessions.py:85; the case at :426–427 asserts GTIME_CAP_MS == 28_800_000 == gtime_cap_of_entry(RESULTS.md); RESULTS.md at 367f2dc holds "**G-TIME-s's cap is 28,800,000 ms,**" twice (R:2514, R:3135), one figure. CONFIRMED.
36. L140, L406: v01:760 (N5). CONFIRMED.
37. L142–145: v01:752 (N2); runner.py:250 assigns the runner's cap from the identity (its one assignment); runner.py:584 writes it to the report's cap; the analyzer's 15 cap_ms lines all read a report's cap dict, none the identity's. CONFIRMED (observation 2).
38. L150–151: GTIME_KEYS at s_sessions.py:531, GTIME_DRAWS at :533–534; raw11b:34; R:2344–2345. CONFIRMED.
39. L195: raw11b:35 holds "The capture arrays stay on the volume." (the only check made on that line). CONFIRMED.
40. L238–239: v2:125 quoted at v01:957; v2:94 quoted at v01:599. CONFIRMED.
41. L243, L249–252: s_sessions.py:58 names d5d08fa (git log: "BACKEND -- characterization (2026-11-18)" for pod emw1e4embiwe9b); :62, :74, :79 and :70 hold the four constants. CONFIRMED.
42. L254, L430, L467, L469: v01:743–745, the HOLE. CONFIRMED.
43. L266: v01:551; L267: s_sessions.py:88. CONFIRMED.
44. L271: v01:806–817; L289: v01:825–835; L291: v01:842–844 (the three ids files at HEAD at those sha256s, last commit 7d662bb). CONFIRMED.
45. L332: v01:1181–1217 (heading at 1181, readings (a)–(f) at 1185–1217); raw11a:8; raw11a:49. CONFIRMED.
46. L337–338, L426, L428: schema.py:42 (IDENTITY_SCHEMA = "s-identity-v3"); schema.py:599 (weights_sha256 in IDENTITY_KEYS, 596–599). CONFIRMED.
47. L343–345: assert_lock_pins at s_sessions.py:258–264; FID_SAMPLE (:100) equals v0.1 §4's fid_main and fid_R (v01:346–347); DIRECTIONS_SHA16 (:90) has 25 entries, each present in v0.1 §3; the cases at s_sessions.py:415–420. CONFIRMED.
48. L346–348, L441–442: v01:1214–1216 cites runner.py:159–160, :33–34 and selftest.py:721; at HEAD the clause is at runner.py:165–166, :33–34 and selftest.py:763. CONFIRMED.
49. L351–353: TINY_BOUND = 1e-4 at s_sessions.py:527; tiny_compare (:1073–1085) is equal iff the shapes agree and the largest absolute deviation is finite and at most TINY_BOUND; rk:35. CONFIRMED.
50. L365–379: raw12:42; rk:35; rk:43; sit:36; R:2412–2425 ((1)–(12)); R:2425–2428 (W1''s four); R:2440–2441 (finding 6); raw12:43, :44, :45; rk:36; sit:36–45; rk:41; sit:44; sit:105 (item 2); sit:51; sit:106 (item 3). CONFIRMED.
51. L376: R:2460–2465, the BUILD entry's bullet on the outputs by box path and class. CONFIRMED (observation 7).
52. L385–406: v2:82; sit:112; v2:132's step 11; sit:51; v2:64 and sit:58 (12.8 GB, ≈ 14 min); sit:54; rk:8; rk:33; v01:766–767; v01:760. CONFIRMED.
53. L414–417: v01:1146–1148; v01:1165–1178 (lock_names and lock_problems; s_analyze.py:2063–2076 at HEAD is byte-equal to it); s_sessions.py:807. CONFIRMED.
54. L445: v01:1259–1271 (§18); R:419–753, E2 from its heading to its last text line (sit:3's 419–754 adds the blank line after). CONFIRMED.
55. L450–472: v01:564–566; raw12:46; raw12:9; v01:1146–1148; v01:1170–1178; v01:752; raw11b:7; LOCK-n.md:23; R:12470–12473; v01:722–724; raw11b:30; raw11a:49; v01:963; v01:565–566; raw12:42; v01:1150–1152; raw12:43; rk:8; raw11b:34. CONFIRMED.
56. L476–487: s_sessions.py:758 (box_prepare), :781–784, :1666, :792, :807, :1054, :1244, :1312, :1579, :786; v01:1156–1161; R:2428. CONFIRMED.
57. L488: "The campaign runs its own G-VER (s) before any read (s_sessions.py:1684)". :1684 is the G-VER-STOP branch's print ("no read launched"); the check runs at :1679, and its line "G-VER (s) before any read (not of record)" is :1682 (docstring :1659). IMPRECISE.
58. L492–493: sit:108 cited for the seat's read before the commit. sit:108 has the draft placed untracked for the seat's read and one commit after the read; "in a window the coordinating session checks, its sha256 and line count in the window's note" is not there, and the seat's own plan (sit:97) reads the draft "against v0.1 and §4's list", not against its raw. IMPRECISE.
59. L494, L497, L505, L508–509, L514: v2:132's steps 10–13; LOCK-n.md:376–377 (LOCK-n v1.0's two status lines, Code's words for the seat); sit:109; LOCK-n.md:393–394. CONFIRMED.

v1.0 §2's tables
60. L153–157: the keys and draws equal the summary's keys and draws and the driver's GTIME_KEYS and GTIME_DRAWS. CONFIRMED.
61. L162–167: from measured.arms, A 31,203/6 = 5,200.5; B 27,712/6 = 4,618.67 (4,618.7); C 15,273/6 = 2,545.5; D (17,262 − 2,754)/6 = 2,418.0; sessions 6 each; records 108, 108, 54, 54; fresh 0, 0, 0 and 2,754 over 9 records. CONFIRMED.
62. L169–170: fresh_apart, read 1 of C|none|40, 190 against 186 ms, rho 1.021505376344086. CONFIRMED.
63. L175–187: all ten arms and the total, nine columns each, equal to projection.by_arm and projection.total. CONFIRMED.
64. L189–190: all ten arms recomputed by awk from own_X, rho, q (8/9 on B, P_B and R_B), S (16 or 96), the appends and h; the largest difference is 0.484 ms (R_A's duration_ms), the draft's 0.48 ms. CONFIRMED.
65. L191–197: rho; h 2.6317924988329593; the appends 3,431.615 ms (54 calls, 185,307.22 ms) and 5.4215 ms (162 calls, 878.28 ms); the arrays' making 441 and 3,088; the replay 296 ms over 324 records, 47,360 projected; 31 files, 1,828,458,368 nominal, 69,344,768 on disk; 12,799,180,800; 155,569,881,088. CONFIRMED.
66. L98, L137–138, L223–229: 8 h; 4.32 h (4.3155); 53.9 % (0.5394); 1.854 × (1.85377); 13.99 h (13.9901); 86,400 s = 24 h. CONFIRMED.

Pins and hashes (v1.0 §4)
67. L247–252: pod_id, backend_identifier, weights_sha256 and characterization_identifier equal gver.json's pins and the driver's constants. CONFIRMED.
68. L261–267: the five sha256s whole and where else each is pinned: the package equals pins.package_sha256, hashes.log's line 1 and the shell's derivation of m's form at HEAD (the rule of valence_core/m/resume.py:328–350, done in the shell: each file's relative path, a newline, its byte count, a newline, then its bytes, in path order, gives 6c9bf2d7…b670); the closure equals pins.closure_sha256 and hashes.log's line 13; the driver equals pins.driver_sha256; the analyzer v01:551; the ids manifest IDS_MANIFEST_SHA256 and pins.ids_manifest_sha256. CONFIRMED.
69. L269–287: the twelve lines equal each file's sha256 at HEAD in sha256sum's form and the set manifest's lines for the same paths (its lines 30–40 and 19); against v01:806–817 exactly four differ (runner.py, schema.py, selftest.py, the driver); of the package and the driver, 1a60528 touched those four and 8c68829 the driver alone. CONFIRMED.
70. L289–291: hashes.log's lines 2–12 are cmp-equal to v01:825–835; each closure file at HEAD hashes to its line; line 13 is the sha256 of lines 2–12; line 1 is the package's. CONFIRMED.
71. L292–294: 665c9a5f…79fe is gtime_report.json's identity.lock_sha256 and gver.json's pins.lock_sha256. CONFIRMED.

v1.0 §5
72. L302–314: eleven paths at their sha256s, each last touched by 9b15b52. CONFIRMED.
73. L320–328: seven paths at their sha256s, each last touched by 9b15b52, each sha256 equal to its line in the W3 report (lines 72–78). CONFIRMED.
74. L316–318: the W3 report a0b89526…dbbd and the seal's sha256 0c423f7e…684d are right, but "the seal is the W3 report's lines 72–78" is not: the seal is 34 lines, 72–105, and 0c423f7e…684d is their sha256 (recomputed); lines 72–78 are its first seven, the set's (their own sha256 is c79902be…55bc). IMPRECISE.

Counts
75. L131–132: stripped lines beginning cap_ms: 1 (L95). CONFIRMED.
76. L417–418: stripped lines equal to "lock: LOCK-s v1.0": 1 (L411). The file has no CR, FF, VT, NEL, LS, PS, NBSP, FS, GS, RS or other Unicode space that could change either count under the code's splitlines() and strip(). CONFIRMED.

Code claims
77. L109–129, L416–417, L455: cap_of_lock binds the bytes to lock_sha256, requires the stripped whole line, takes the one stripped line beginning cap_ms and fullmatches CAP_LINE (s_sessions.py:108, a positive integer), and returns it; L95 fullmatches. CONFIRMED.
78. L476–487: box_prepare prepares all four box commands (main, s_sessions.py:2849–2855: site, gtime, gver, campaign) and site's second process; it takes HEAD's committed LOCK-s.md and its sha256 (:781–784); "v0.1" refuses any other sha256 (:786); "v1.0" takes the cap through cap_of_lock (:792) and requires the package's, the closure's and the driver's sha256s named whole (:807; lock_names :623–626); the identity carries that sha256 as lock_sha256 (:814, :822); no constant holds a v1.0 sha256 (only LOCK_V01_SHA256, :84). CONFIRMED.
79. L414–416, L455, L482–483: lock_problems asks the stripped whole line and the analyzer's sha256 as a whole line or in backticks (it stands in backticks at L266); verdicts refuses a lock whose sha256 is not the identity's (v01:1156–1161). CONFIRMED.

v1.0 §10
80. L425–445: each entry against the v0.1 lines it cites (v01:3–4; :667; :693–696 with :741; :743–745; :799–817 and :824; :961 with v2:33; :1188–1189; :1188; :1214–1216; :564–566; :1259–1271): each cited line says what the entry says. CONFIRMED (observation 6 on what is not listed).

Coverage
81. L34–44, L46–60: the seat's seven parts are carried: 1 in §1, 2 in §5, 3 in §4, 4 in §2, 5 in §6, 6 in §7, 7 in §8, and the "what changed" list in §10. CONFIRMED (observation 11).

OBSERVATIONS
1. L458–459, §11 (4): "The anchors are RESULTS.md's at 367f2dc, the seat's, not this HEAD's". The draft names its drafting HEAD as 367f2dc (L6) and uses "this HEAD" for it throughout (L64, L269, L289, L442), so at the drafting HEAD the two numberings are one; the sentence presumably means the HEAD of the eventual commit.
2. L143–144: "reads its cap from the identity, once and nowhere else (runner.py:250)". runner.py:240 also reads the identity's cap_ms, to refuse the package's stand-in at a stage of record; "once" holds for the cap's one assignment, not for every read of the key.
3. L135–136: "end state COMPLETE (gtime_report.json's cap, ...)": the end state is the report's end_state, not in its cap object; the value is right.
4. L365–366: "Each was accepted as declared and strikable until LOCK-s v1.0". Several listed items were rulings, not readings accepted as declared: W3's flags 4 and 8 (sit:40, sit:44; L374 itself says so), the report's class (rk:41, "Ruled") and the screen of flag 8. The grouping follows the seat's item 6 (sit:67).
5. L366: rk:43 is cited (the join (a), "strikable until v1.0"), but the join is named neither in §7's list nor in §11 (1); W3's flag 3 (sit:39) covers only the join's strictness.
6. §10's coverage: of v0.1's code quotations and anchors that step 8's build changed, §10 lists v01:667 and v01:693–696 but not v01:710–711 (the pinned-stage loop, now with weights_sha256 and cap_ms at schema.py:664–665; the block's anchor schema.py:649–662 at v01:699 is now 656–669), v01:686's anchor (schema.py:590–597, now 590–599), or v01:726–737 (the runner's __init__ as runner.py:230–237, now 236–250 with the stand-in refusal and N1's check; v1.0 §1 cites its line 250).
7. L376: the draft cites R:2460–2465 where the seat's list (sit:67) cites R:2460–2464; the draft's range runs to the bullet's last line, so the two differ by one line.
8. LOCK-n.md is cited by line (L461, L497, L514) but is in neither §0's table nor the Conventions bullet; at HEAD it is 59e0b1bc…00aa, 1453 lines, last commit 098218c.
9. L225–226: the list of what the projected 50,364,489 ms leaves out omits the arrays' making (3,088 ms) and a late resume's re-hash (47,360 ms), which the formula's fifth string puts apart from the arms and sit:58 counts outside them.
10. L379–381: "(sit:51; sit:106, item 3), verbatim" introduces a quote that is sit:51 alone, numbered "2." in the seat's §3; item 3 is the routing block's (sit:106). Accurate, but a reader may take the "2." for the routing item.
11. The cap (L91–98) and the PI's amendment (30 h, 86,400 s; L227–229, L389–393, L435–437) rest on the PI's "Route as given", whose record is the HOLE at L23; until the routing raw is committed they stand on the draft's statement alone.

COUNTS
CONFIRMED 77; IMPRECISE 3 (items 57, 58, 74); FAIL 0; NOT CHECKABLE 1 (item 32). 81 items; 11 observations.
````

## P2. Check 2's prompt, as sent (masked)

````text
You are a blind values-checker for a draft lock document in a research repository. You check values against their sources. You edit nothing and write no file.

THE NEW DRAFT: <scratch>/lock10/check2_draft.md
- 1,847 lines, sha256 ca93006eedbdc7e44d29c3c8c3b43d63fe8d9aa5a23923cd1dd3ceed198e14c9. Verify both first (`shasum -a 256 < FILE`, `wc -l < FILE`).
- Lines 1–565 are the new "v1.0 part". Lines 566–1847 must be the repository's `LOCK-s.md` byte for byte. Check this with `cmp` against `tail -n +566` of the draft.

THE OLD DRAFT: <scratch>/lock10/check1_draft.md
- 1,797 lines, sha256 cfcae93acad0671cd0e977e2085c22e76934736828a611381c5fc66e8df73d24; its part is lines 1–515. It was checked before. You check only what changed.

THE REPOSITORY: <repo>, at HEAD 367f2dc. Use `git -C <repo> …` or `( cd <repo> && … )`. Another session may add a commit while you work, one that only adds files under results/raw/ and changes RESULTS.md. If HEAD is not 367f2dc, say so in the report, and where it matters check against 367f2dc (for example `git -C <repo> log -1 --format=%h 367f2dc -- <path>`).

RESULTS.md at commit 367f2dc is copied to <scratch>/lock10/results_367f2dc.md.
- Before using the copy, check that `git -C <repo> rev-parse 367f2dc:RESULTS.md` equals `git -C <repo> hash-object <copy>`.
- In the draft, "R:N" means that copy's line N.

YOUR TASK: check every value and claim in the new part's changed lines against its source, independently.

0. Scope. Find the changed lines with `diff <(head -n 515 OLD) <(head -n 565 NEW)`. Every line the diff marks ">" is in scope: check its values and claims. Read the lines around it in the new draft where a claim needs them. Lines the diff does not mark are out of scope, unless a changed line depends on them. Cite the new draft's line numbers.

1. Files. The new table row for `LOCK-n.md`: its sha256, line count and last commit (`git log -1 --format=%h -- <path>`).

2. Quotations. Each quotation in the changed lines (text in double quotes with a citation): character for character against the cited source line.

3. Line citations in the changed lines. The forms are defined in the new draft's §0 table and its "Conventions" bullet (around new draft lines 70–90). For each: does the cited line say what the draft says it does?
   - `v01:N` is LOCK-s.md's line N at HEAD.
   - v1.0 §10 also cites lines of four code files at commit 87e8bcd, the commit LOCK-s.md's own anchors are at (LOCK-s.md line 95); those lines are marked "at `87e8bcd`". You may read these four files at that commit with `git -C <repo> show 87e8bcd:<path>`, for these four paths only: valence_core/s/schema.py, valence_core/s/runner.py, valence_core/s/selftest.py, scripts/s_sessions.py. Pipe it; never write it to a file; mask every print (below). This form is outside the list of record's item 1 literal; it is permitted to you for these four paths and no other.

4. v1.0 §10 (new draft lines around 430–493).
   - Each item: does the cited v0.1 line say what the item says, and does the code at HEAD say what the item says?
   - The anchor list, independently. Find every anchor that LOCK-s.md gives into the four files, outside its blockquote lines (a line whose first non-blank character is ">"): an explicit `schema.py:N`, `runner.py:N`, `selftest.py:N` or `s_sessions.py:N`, or a range N–M; and a continuation on the same line after one of them, such as ", :N", "; :N" or "and :N". A path such as `n/schema.py:N` is another unit's file: leave it out. For each anchor, compare its lines at 87e8bcd with the same lines at HEAD. Count the anchors whose lines are equal, those whose lines are found whole at other lines of HEAD's file, and those whose lines are found whole nowhere. Compare your counts and list with the draft's: 47 anchors; 17, 20 and 10; the 16 ranges it lists; the ten v0.1 lines it names as changed. Use awk, sed, grep, cmp and diff.
   - Is a v0.1 line that the code change contradicts missing from §10?

5. v1.0 §5's seal sentence, against `results/raw/2026-12-13_s-step8-w3_report.md`: the seal's lines, their count, their sha256, and the report line that gives it.

6. v1.0 §1's statements on the runner's reads of the identity's `cap_ms`, against runner.py at HEAD; v1.0 §12's statement on the campaign's G-VER (s), against s_sessions.py at HEAD.

7. v1.0 §2's wall-time sentence, against the driver's `PROJECTION_FORMULA` (its fifth string) and sit:58.

8. v1.0 §7's opening paragraph and its `.gitignore` bullet; §11 items (1) and (4); §13's first bullet: each against the lines it cites.

9. Anything in the changed lines that is inconsistent with the rest of the part.

REPORT FORM:
- Numbered items. Each item gives the draft line or lines, the value or claim, the source you checked (path:line or the kind of command), and a verdict:
  - CONFIRMED;
  - IMPRECISE: right in substance, wrong in a detail; give the detail;
  - FAIL: wrong; give the right value;
  - NOT CHECKABLE: say why.
- Then numbered observations: prose that misstates a source or could mislead, or anything inconsistent.
- Then the count of items per verdict.
- Write the report alone, in your own words. You report; you do not fix.

RETURNING THE REPORT:
- The report is the last thing in your final message. Put a line `=====BEGIN VALUES-CHECK REPORT=====` before it and a line `=====END VALUES-CHECK REPORT=====` after it.
- After the end line, give exactly one more line: `report sha256: <64 hex>`. This is the sha256 of the text strictly between the two marker lines: its lines joined by newlines, with a final newline.
- Compute it by piping a quoted heredoc (<<'EOF') into `shasum -a 256`. Do not write a file.
- Write nothing after that line.

RULES THAT BIND YOU. First, the repository's list of record, items 1–5, verbatim:

1. **Permitted (names, ids, digests):** a bare `git status --porcelain`; a name-only `ls` (no `-l`, `-t`, `-s`, `-la`); `git ls-files`; `git ls-tree --name-only`; `git diff --name-status` and `--name-only`; `git show --name-only` and `--name-status`; `git log --name-only`; `git log` with `--format` of ids, subjects and commit times over any path; `shasum`/`sha256sum` and any program's digest that prints no byte, size or time; `git rev-parse <rev>:<path>` compared in the shell; `git check-attr`; a `find` that prunes every `*/ckpt` and `*/reports` directory (`find … \( -path '*/ckpt' -o -path '*/reports' \) -prune -o … -print`).
2. **Content.** Files under `data/*/ckpt` (the checkpoints and call logs) are read by nothing but the stage's own code, G-VER, the analyzer and the pre-push screen of item 4: no `cat`, `head`, `tail`, `json.load`, editor or search over them. Files under `data/*/reports` are the read domain (m:271; the stage writes them redacted) and may be read for their content by Code and by the seat — for a stage entry's figures, a declared counter, or a read — with nothing from them printed into a raw beyond what the entry's form reports. **Metadata:** no size or time of either directory or any file in them, in any form (`--stat`, `--numstat`, `ls -l/-t/-s/-la`, `du`, `wc -c`, `stat`, `git ls-tree -l`, `git cat-file -s`, any unpruned `find`, `mdfind` over them).
3. **Content searches** over a checkout or a tree — `git grep`, recursive `grep`, `rg`, `mdfind -onlyin`, and the pickaxe (`git log -S` / `-G`) over any range — exclude the checkpoint and report files with a form tested on this git: `-- . ':!data/*/ckpt/**' ':!data/*/reports/**'` (equivalently `':(exclude,glob)data/*/ckpt/**' ':(exclude,glob)data/*/reports/**'`, or `':!data/**'` where nothing under `data/` is wanted), or the prune for `find`-driven greps. The bare `':!data/*/ckpt'` form is not an exclusion on git 2.39.5 and is not used. A pickaxe search without the pathspec can name a commit whose checkpoint matched, which is content; it is a departure.
4. **The pre-push screen** may read every file in the range, `ckpt` and `reports` included, and prints only a per-class verdict, range totals, and one line per distinct match outside those directories; a match inside one is a count by path class and a halt for the seat.
5. **A running stage:** the end-wait is on the PID alone (O3-1); no `stat`, listing, `tail`, `Monitor` or read of its raw, checkpoint or reports until the invocation has ended — in every session, including the coordinating one.

Also binding:

- No interpreters.
  - Never run [p]ython, node, ruby or perl. That includes a version check, and the bare name in any command. `shasum` (itself a Perl script) is allowed by name.
  - Run no script or program of the repository.
  - Write no file anywhere. Use pipes and process substitution.
  - Make no git change: no add, commit, stash, checkout, reset or switch. Use no network.

- Where you may read:
  - Read only inside the repository and the folder that holds the drafts. Never read anything else: no other home-folder paths, nothing beside the repository, and no app or memory folders.
  - Never list `valence_core/m/` or `valence_core/adapters/`.
  - Never touch `data/*/ckpt` or `data/*/reports`.
  - Prefer named files to searches.
  - Every content search over the tree carries `-- . ':!data/*/ckpt/**' ':!data/*/reports/**' ':!results/raw/*mf3*'`.

- Guard words.
  - Some files hold guard words: the Apple machine-learning framework's three-letter name, a lens package's name, the names of two model families, a notebook kernel package's name, and the interpreter's name.
  - These words must never appear in a command you type: not in an argument, a heredoc or a pattern. In a pattern, write each letter bracketed, as in the mask below.
  - Pipe every print of file content through this mask:
    `sed -E 's/[Oo][Ll][Mm][Oo]/<g>/g; s/[Qq][Ww][Ee][Nn]/<g>/g; s/[Mm][Ll][Xx]/<g>/g; s/[Jj][Ll][Ee][Nn][Ss]/<g>/g; s/[Ii][Pp][Yy][Kk][Ee][Rr][Nn][Ee][Ll]/<g>/g; s/[Pp][Yy][Tt][Hh][Oo][Nn]/<interp>/g'`
  - Your report must contain none of the words.
  - Some file paths hold one of the words. Never put such a path in a command.

- Files whose content you must not print:
  - `results/raw/2026-12-17_*` files other than gver.json, gtime_report.json, gtime_summary.json and hashes.log: hash them and count their lines only. Some of them list names that must not be printed.
  - `results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md`, line 35: print only the output of `/usr/bin/grep -o -F 'The capture arrays stay on the volume.'` on that line.

- Shell.
  - The shell is zsh: an unquoted variable is one word.
  - Use /usr/bin/grep; plain `grep` is a different tool here.
  - Never read $? after a pipe.
  - macOS `cut -c` and awk `length` count bytes. The draft has multi-byte characters (— – … × ≈ →).
  - `head -n 0` is refused.

- Privacy: no personal names or email addresses in the report.
````

## V2. Check 2's report, as returned (byte for byte, in a fence)

````text
Values-check of the v1.0 part's changed lines (check2 draft against check1 draft)

Setup (read-only): HEAD 367f2dc throughout (checked at the start and at the end). New draft sha256 ca93006e…14c9, 1,847 lines; old draft cfcae930…3d24, 1,797 lines. diff of head -n 515 (old) against head -n 565 (new) marks new lines 57–58, 77, 82, 86–88, 140, 147–149, 230–235, 322–325, 372–375, 388–389, 432–433, 436–453, 455–457, 468–469, 471–492, 498–500, 506–507, 536–537 and 541–543. The four files at 87e8bcd were read only by `git show 87e8bcd:<path>` piped, for the four permitted paths.

ITEMS

1. Draft frame. Both drafts' sha256 and line counts are as given; tail -n +566 of the new draft equals LOCK-s.md by cmp (LOCK-s.md: 1,282 lines, sha256 665c9a5f…79fe, blob equal to HEAD's); the old draft's tail from its line 516 equals it too. The RESULTS copy's blob equals `367f2dc:RESULTS.md` (b2ce3274…); its sha256 0c16b004…49cd and 50,809 lines match line 78. Source: shasum, wc, cmp, rev-parse against hash-object. CONFIRMED.

2. Line 77, the LOCK-n.md row: sha256 59e0b1bc…00aa, 1453 lines, last commit 098218c (the same at 367f2dc; tracked and clean). Source: shasum, wc -l, git log -1 --format=%h -- LOCK-n.md. CONFIRMED.

3. Line 82, v01:N = this file's line N + 565: draft line 566 is LOCK-s.md:1, 1291 is :726, 1847 is :1282. Source: sed -n on both. CONFIRMED.

4. Lines 57–58 and 432–433, §10's scope ("each line of v0.1 that v1.0 contradicts, or whose quoted code step 8 changed …"): the two wordings agree; WORKFLOW.md:43 ("re-issued above the prior version's text kept verbatim") supports "v0.1's text stands below as committed". CONFIRMED (see observation 7).

5. Lines 86–88, the convention for WORKFLOW.md:N and LOCK-n.md:N and the 87e8bcd exception: every prefix:N form the part uses outside its quotations is defined (an inventory of the forms); WORKFLOW.md:43 and LOCK-n.md:23, :376–377 and :393–394 hold at HEAD what the part cites them for; §10's list marks each 87e8bcd line "at `87e8bcd`". CONFIRMED (see observation 1).

6. Line 140, `gtime_report.json`'s `cap` and `end_state`: the committed report (37095577…f8d7) holds `"cap": {"cap_ms": 28800000, "hit": false, "used_ms": 91450}` and `"end_state": "COMPLETE"`. Source: grep -o on the file. CONFIRMED.

7. Lines 147–149, the runner's reads of the identity's `cap_ms`: runner.py at HEAD names `cap_ms` at :42 (docstring), :240, :250, :444 and :584–585. :250 is the one assignment, `self.cap_ms = inp.identity["cap_ms"]`; :240 reads the identity's `cap_ms` inside the condition of :238–242, which applies only when the stage is in `PINNED_STAGES` and raises "a stage of record refuses the package's stand-ins"; :584 writes `self.cap_ms` into the report's `cap`. (N1's check at :243 compares the two identities whole and reads no key by name.) The analyzer is unchanged (a3708492…d593, 4,915 lines, 9e530fd) and uses `cap_ms` only on a report's `cap`. CONFIRMED.

8. Lines 230–232, the wall time: 50,364,489 ms is the summary's `projection.total.wall_ms` and the sum of its ten arms' `wall_ms`; 13.99 h is right; the arrays' making (`ensure_projected_ms` 3,088) and the re-hash (`replay.projected_ms` 47,360) lie outside that total; the fifth string of `PROJECTION_FORMULA` (s_sessions.py:556–574, equal by cmp to draft lines 207–225) opens "Apart from the arms: the arrays' making" and names the re-hash beside it, then re-runs, the load, G-VER (s) and the copy-back as not in it; "About 15 h of wall time for the campaign's sitting" is in sit:58. The detail: "with them" makes sit:58's 15 h cover "any re-run", which sit:58 does not count (its list outside the arms is the load, G-VER (s), the arrays' making, the re-hash, the records' copy-back and the captures' copy; sit:59 gives re-runs to the cap's margin), and the sentence does not name the captures' copy to the laptop (12.8 GB, about 14 min), which sit:58 counts apart from the records' copy-back. IMPRECISE.

9. Lines 233–235, the rental and the end-wait: sit:112 (item 7) has the rental [30 h], the end-wait budget [86,400 s], the hourly price first and "the PI's amendment of v0.2 §0.9 (5)"; v2:33 is §0.9, and its (5) has "the pod budget **8 h**"; 86,400 s is 24 h; line 32 quotes item 7. The two quotations the line introduces (draft lines 237 and 239) equal sit:58 and sit:60 byte for byte (cmp after the "  > " prefix). CONFIRMED.

10. Line 233, the PI's word "Route as given" on item 7: the routing raw is a HOLE at this HEAD (line 23), and the seat's raw ends at "PI: ___" (sit:121). NOT CHECKABLE.

11. Lines 322–325, the seal: the W3 report (a0b89526…dbbd, committed at 9b15b52) holds the seal at lines 72–105, 34 lines; the sha256 of those 34 lines is 0c423f7e…684d (computed), and line 71 holds that value (line 70 opens the sentence: "THE SEAL, … whole (34 lines, …), its sha256"); lines 72–78 are the seven `set/` files; each of the seven committed files hashes to its seal line (7 of 7 equal, each last touched at 9b15b52). CONFIRMED.

12. Lines 372–375, §7's opening: "the readings accepted strikable until v1.0, now standing" is in sit:67 (the list's item 6); "each strikable until LOCK-s v1.0, which records their standing" is in raw12:42; rk:35 (flag 2, accepted as declared, strikable until LOCK-s v1.0), sit:36 (flags 1–9 accepted as declared and strikable until v1.0 where not ruled), sit:40 (flag 4 ruled), sit:44 (flag 8 ruled, the screen the form) and rk:41 (the report's class ruled) say what the draft says. CONFIRMED (see observations 2 and 3).

13. Lines 388–389 and the quotation at line 391: sit:106 is the routing block's item 3 (the admits named one by one with the launch set); sit:51 is the second of the five flags of the seat's §3 (sit:48–54); line 391 equals sit:51 byte for byte. CONFIRMED.

14. Lines 436–437, v01:564–566: "accepted as declared, strikable until LOCK-s v1.0" stands at v01:565–566, across the line break; §11 (1) is the reading named. CONFIRMED.

15. Lines 438–440: v01:667 is `IDENTITY_SCHEMA = "s-identity-v2"` inside the block v01:661 anchors (schema.py:39–45; content v01:664–670); schema.py:42 at HEAD is `IDENTITY_SCHEMA = "s-identity-v3"`; raw11b:7 is Q1's "one form, `s-identity-v3`, by (ii)" (PI date 2026-12-11); v01:1192–1198 is v0.1 §16 (b). CONFIRMED.

16. Lines 441–443: v01:686–696 is the anchor line and the block of schema.py:590–597 at 87e8bcd; at HEAD schema.py:590–599, the comment's last line rewritten into three on `weights_sha256` (:593–595) and `"weights_sha256"` in `IDENTITY_KEYS` at :599; v01:741 is bld:35's ruling that `weights_sha256` enters `IDENTITY_KEYS` at step 8; raw11b:7 gives the v3 shape with `weights_sha256`. CONFIRMED.

17. Lines 444–447: v01:699–716 (schema.py:649–662 at 87e8bcd) is HEAD's schema.py:656–669; the loop v01:710–713 is 87e8bcd's :657–660, which v01:1203 cites (":657–660"); at HEAD it is :664–667, and :665 adds `"weights_sha256", "cap_ms"`; v01:724 is C-1's item 3; `lock_sha256` stays in the loop (:664). The detail: raw11b:7, Q1's short form, does not state that a stage of record requires the two keys set; raw11b:17 rules it ("at a pinned stage `weights_sha256` is a sha64 and `cap_ms` an integer"). IMPRECISE.

18. Lines 448–453: "The runner reads it there and nowhere else" is v01:726; v01:726–737 quotes 87e8bcd's runner.py:230–237, at HEAD :236–250; between `check_identity` (:237) and the assignment (:250) step 8 added the stand-in refusal (:238–242, reading `cap_ms` at :240) and N1's check (:243–244); raw11b:7 puts the stand-ins in `example_identity`; v01:750 is N1, "closed at step 8 … one assertion at the stage's start". CONFIRMED.

19. Lines 455–457, "the driver's lines 14–15 as v0.1 cites them": 87e8bcd's s_sessions.py:14–15 is the note (the box's commands `gver`, `gtime`, `campaign` added at step 8; "none runs here"); HEAD's :16–33 describe four commands, `site`, `gtime`, `gver` and `campaign`; raw11b:36 is D3 ("`site`, the fourth box command beside …"). The detail: v01:744 and v01:1265 cite :14–15, but v01:1208 and v01:1271 cite s_sessions.py:14 alone. IMPRECISE.

20. Lines 468–469: v01:1253 cites schema.py:668, 87e8bcd's one-line docstring of `example_identity`; at HEAD the docstring opens at :675 with the same sentence and is extended through :678 for the stand-ins, citing Q1 (ii); raw11b:7 as in item 15. CONFIRMED (the extension spans :675–678).

21. Lines 471–473: v01:95 is "Anchors are at HEAD `87e8bcd`"; the four files' blobs are equal at 87e8bcd and 36b3992 (no commit in 87e8bcd..36b3992 touches them), and each differs at HEAD (36b3992..HEAD touches them in 1a60528 and 8c68829). CONFIRMED.

22. Lines 473–492, the anchor list, recounted independently (awk over LOCK-s.md outside its blockquote lines; `n/schema.py` at v01:255 and v01:472 left out; five blockquote lines with such anchors left out): 47 anchors, 44 explicit and 3 same-line continuations (v01:232 ":72", v01:1203 ":657–660", v01:1254 ":661–662"); each compared by sed and cmp at the same lines, then searched whole in HEAD's file by awk. Equal: 17 (v01:148, 188, 232 twice, 233, 262, 359, 385, 386, 437 twice, 449, 471, 1185, 1203 (schema.py:45), 1215, 1267). Found whole at other lines, each at one position only: 20, in exactly the draft's 16 ranges, at the same HEAD lines, with the same citing v0.1 lines. Found nowhere: 10, at v01:661 (schema.py:39–45), 686, 699, 726, 744, 1203 (:657–660), 1208, 1253, 1265 and 1271, the draft's ten; each has an item above. CONFIRMED.

23. §10's coverage (task 4's last question): every code block v0.1 quotes from the four files was tested whole at 87e8bcd and at HEAD; the four that step 8 changed (v01:664–670, 689–696, 702–715, 729–736) each have an item. One prose line is missing: v01:284–286 has the known answer asserted "at the runner's start (runner.py:232–234), just after `check_identity`"; at HEAD `check_identity` is :237 and the known-answer lines are :245–247, with the stand-in refusal (:238–242) and N1's check (:243–244) between them, so "just after" no longer holds. §10's list carries the anchor as moved whole (runner.py:232–234 to 245–247) but not the sentence. IMPRECISE (see observation 4 for a quoted line).

24. Lines 498–500, §11 (1): v01:564–566 is in v0.1 §7 (v01:545–658) and names the pre-build block's readings and b4's (a)–(g); raw12:46 accepts the launch set's forms (the pod session's section 3), and raw12:9 lists them among those accepted as declared, each strikable until LOCK-s v1.0; rk:43 reads "The join (a): n-build's word in W3, accepted as a form under the bounds above, strikable until v1.0" (the draft's unquoted paraphrase drops "under the bounds above"); none of the three is named in sit:67. CONFIRMED.

25. Lines 506–507, §11 (4): sit:3 sets "Anchors `R:N` = RESULTS.md at `367f2dc` (50,809 lines)", with HEAD 367f2dc. CONFIRMED.

26. Lines 536–537, the campaign's G-VER (s): s_sessions.py:1679–1685 runs `check_gver`, prints "G-VER (s) before any read (not of record)", and on a status other than PASS prints "CAMPAIGN G-VER-STOP: no read launched" and returns, before the load (:1687) and the stage (:1693); the docstring at :1659–1660 has "G-VER (s) before any read, not of record (n's GV7: a STOP launches no read)". CONFIRMED.

27. Lines 541–543, §13's first bullet: sit:108 ("placed untracked for the seat's read"); sit:97 ("v1.0's draft read against v0.1 and §4's list"); the window clause cites nothing and agrees with §11 (5). CONFIRMED.

OBSERVATIONS

1. The new convention (lines 86–88) reads a file named with a line as HEAD's except in §10's list. §6 (f), line 353 (unchanged), cites "runner.py:159–160 and :33–34 and selftest.py:721" as v0.1 cited them, that is 87e8bcd's lines, unmarked; under the convention they read as HEAD's, where runner.py:159–160 and selftest.py:721 hold other text (runner.py:33–34 is the same at both). The words "the clause v0.1 cited at" signal it; the convention's exception does not cover it.

2. §7's opening (line 372) says "The seat's item 6"; it means item 6 of the seat's §4 list (sit:67), as the heading's "the list's item 6" does, while the part elsewhere uses "item 6" for the routing block's item 6 (sit:109; lines 22 and 555), which is the launch set. "The list's item 6" would match the heading.

3. §7's opening enumerates "the seat's rulings among them" as W3's flags 4 and 8 and the report's class; the bullet at lines 388–389 calls sit:51 "the seat's ruling" on one of the sitting's five flags, which sit:48 heads "ruled". The opening's enumeration leaves it out; read as exhaustive, the two lines disagree.

4. v01:748 (a blockquote, so outside the draft's anchor method) carries Kit9's reading (2), "the cap read once, at `runner.py:237`", which v0.1 pins ("Accepted as declared, each LOCK-s v0.1's to pin"). At HEAD the assignment is :250 and :240 also reads the identity's `cap_ms`, as v1.0 §1 itself says. §10 answers the same point for v01:726 but not for v01:748; the seat may want the two together.

5. §13's "§4's list (sit:97)" is the seat's raw's §4 (sit:56–69), not v1.0 §4 (the hashes); the convention defines only "v1.0 §N" and "v0.1 §N", and line 34 writes "The seat's §4".

6. The wall-time sentence (item 8) and §8 (lines 412–413) differ on what follows the arms: §8 names the captures' copy (about 14 min, sit:58); the §2 sentence names "the copy-back" and "any re-run".

7. The §10 scope (lines 57–58 and 432–433) widens sit:69, which asks that a line of v0.1 that v1.0 must contradict be listed in "what changed", to lines "whose quoted code step 8 changed"; the widening is not among §11's declared readings. It contradicts nothing; it is noted for the seat's read.

COUNT: 27 items. CONFIRMED 22, IMPRECISE 4, FAIL 0, NOT CHECKABLE 1.
````

## P3. Check 3's prompt, as sent (masked)

````text
You are a blind values-checker for a draft lock document in a research repository. You check values against their sources. You edit nothing and write no file.

THE NEW DRAFT: <scratch>/lock10/check3_draft.md
- 1,884 lines, sha256 b13e33a3f053e2deeaae07cd3bc3f8fceeb5a53be24def6cdff10c2ba8770c9f. Verify both first (`shasum -a 256 < FILE`, `wc -l < FILE`).
- Lines 1–602 are the new "v1.0 part". Lines 603–1884 must be the repository's `LOCK-s.md` byte for byte. Check this with `cmp` against `tail -n +603` of the draft.

THE OLD DRAFT: <scratch>/lock10/check2_draft.md
- 1,847 lines, sha256 ca93006eedbdc7e44d29c3c8c3b43d63fe8d9aa5a23923cd1dd3ceed198e14c9; its part is lines 1–565. It was checked before. You check only what changed.

THE REPOSITORY: <repo>, at HEAD 542ae06 (542ae062a4ea64108e487e9cee28d1fa9d3206a7). Use `git -C <repo> …` or `( cd <repo> && … )`. Another session may add a commit while you work, one that only adds files under results/raw/ and changes RESULTS.md. If HEAD is not 542ae06, say so in the report, and where it matters check against 542ae06 (for example `git -C <repo> log -1 --format=%h 542ae06 -- <path>`).

RESULTS.md at commit 367f2dc is copied to <scratch>/lock10/results_367f2dc.md.
- Before using the copy, check that `git -C <repo> rev-parse 367f2dc:RESULTS.md` equals `git -C <repo> hash-object <copy>`.
- In the draft, "R:N" means that copy's line N. RESULTS.md at HEAD has a newer entry at its head; the draft cites it by its commit, 542ae06, not by line.

YOUR TASK: check every value and claim in the new part's changed lines against its source, independently.

0. Scope. Find the changed lines with `diff <(head -n 565 OLD) <(head -n 602 NEW)`. Every line the diff marks ">" is in scope: check its values and claims. Read the lines around it in the new draft where a claim needs them. Lines the diff does not mark are out of scope, unless a changed line depends on them or task 9 asks for them. Cite the new draft's line numbers.

1. Files. The new table row for `rt`, and the `sit` row's commit: sha256, line count and last commit (`git log -1 --format=%h -- <path>`). In v1.0 §11 (5): the v0.1 draft raw's short sha256, line count and last commit, and the claim that it is v0.1's bytes as committed (compare `git rev-parse HEAD:<that raw>` with `git rev-parse 36b3992:LOCK-s.md`).

2. Quotations. Each quotation in the changed lines (text in double quotes with a citation): character for character against the cited source line. The two `text` fences in v1.0 §0 quote the routing raw's lines 29–43 and line 64: compare each with `cmp` against `sed -n` of those lines.

3. Line citations in the changed lines. The forms are defined in the new draft's §0 table and its "Conventions" bullet (around new draft lines 80–107); `rt:N` is new. For each: does the cited line say what the draft says it does?
   - `v01:N` is LOCK-s.md's line N at HEAD.
   - Lines marked "at `87e8bcd`" are lines of four code files at commit 87e8bcd, the commit LOCK-s.md's own anchors are at (LOCK-s.md line 95). You may read these four files at that commit with `git -C <repo> show 87e8bcd:<path>`, for these four paths only: valence_core/s/schema.py, valence_core/s/runner.py, valence_core/s/selftest.py, scripts/s_sessions.py. Pipe it; never write it to a file; mask every print (below). This form is outside the list of record's item 1 literal; it is permitted to you for these four paths and no other.

4. The PI's block. v1.0 §0 now quotes the block as the PI pasted it (the routing raw) instead of the seat's routing block (sit:99–121). Check the routing raw's account of itself (its lines 1–6), and the coordinating session's notes entry on the routing at the head of RESULTS.md at HEAD (its bullet "The block against the seat's §9", around lines 51–63), against the two blocks. Then check: the draft's statement in §0 of what that entry says and how it reads the routing; v1.0 §8's statement that the seat's item 7 (sit:112) and its default (sit:60) name the abort's wait and the PI's block does not; v1.0 §11 (6).

5. v1.0 §10's new or changed items: v01:284–286 (the known answer), v01:699–716 (the ruling at raw11b:17), v01:744 with :1208, :1265 and :1271 (which of them cite line 14 and which lines 14–15), and v01:748 (Kit9's reading (2)). Each against the cited v0.1 line, the code at 87e8bcd where it is cited there, and the code at HEAD.

6. v1.0 §2's wall-time sentence, against the driver's `PROJECTION_FORMULA` (its fifth string), sit:58 and sit:59, and against v1.0 §8's bullet on the captures.

7. v1.0 §6 (f) and the Conventions' exception for lines marked at `87e8bcd`: the three v0.1 citations at 87e8bcd and the lines named at HEAD.

8. v1.0 §7's opening paragraph; v1.0 §11 (5) and (7); v1.0 §13's first bullet: each against the lines it cites.

9. The whole part (lines 1–602, changed or not): is the seat's routing block (sit:99–121; its items 4 to 7 at sit:107–109 and sit:112) still cited anywhere as what the PI routed? Is a HOLE still named anywhere as unfilled? Is anything in the changed lines inconsistent with the rest of the part?

REPORT FORM:
- Numbered items. Each item gives the draft line or lines, the value or claim, the source you checked (path:line or the kind of command), and a verdict:
  - CONFIRMED;
  - IMPRECISE: right in substance, wrong in a detail; give the detail;
  - FAIL: wrong; give the right value;
  - NOT CHECKABLE: say why.
- Then numbered observations: prose that misstates a source or could mislead, or anything inconsistent.
- Then the count of items per verdict.
- Write the report alone, in your own words. You report; you do not fix.

RETURNING THE REPORT:
- The report is the last thing in your final message. Put a line `=====BEGIN VALUES-CHECK REPORT=====` before it and a line `=====END VALUES-CHECK REPORT=====` after it.
- After the end line, give exactly one more line: `report sha256: <64 hex>`. This is the sha256 of the text strictly between the two marker lines: its lines joined by newlines, with a final newline.
- Compute it by piping a quoted heredoc (<<'EOF') into `shasum -a 256`. Do not write a file.
- Write nothing after that line.

RULES THAT BIND YOU. First, the repository's list of record, items 1–5, verbatim:

1. **Permitted (names, ids, digests):** a bare `git status --porcelain`; a name-only `ls` (no `-l`, `-t`, `-s`, `-la`); `git ls-files`; `git ls-tree --name-only`; `git diff --name-status` and `--name-only`; `git show --name-only` and `--name-status`; `git log --name-only`; `git log` with `--format` of ids, subjects and commit times over any path; `shasum`/`sha256sum` and any program's digest that prints no byte, size or time; `git rev-parse <rev>:<path>` compared in the shell; `git check-attr`; a `find` that prunes every `*/ckpt` and `*/reports` directory (`find … \( -path '*/ckpt' -o -path '*/reports' \) -prune -o … -print`).
2. **Content.** Files under `data/*/ckpt` (the checkpoints and call logs) are read by nothing but the stage's own code, G-VER, the analyzer and the pre-push screen of item 4: no `cat`, `head`, `tail`, `json.load`, editor or search over them. Files under `data/*/reports` are the read domain (m:271; the stage writes them redacted) and may be read for their content by Code and by the seat — for a stage entry's figures, a declared counter, or a read — with nothing from them printed into a raw beyond what the entry's form reports. **Metadata:** no size or time of either directory or any file in them, in any form (`--stat`, `--numstat`, `ls -l/-t/-s/-la`, `du`, `wc -c`, `stat`, `git ls-tree -l`, `git cat-file -s`, any unpruned `find`, `mdfind` over them).
3. **Content searches** over a checkout or a tree — `git grep`, recursive `grep`, `rg`, `mdfind -onlyin`, and the pickaxe (`git log -S` / `-G`) over any range — exclude the checkpoint and report files with a form tested on this git: `-- . ':!data/*/ckpt/**' ':!data/*/reports/**'` (equivalently `':(exclude,glob)data/*/ckpt/**' ':(exclude,glob)data/*/reports/**'`, or `':!data/**'` where nothing under `data/` is wanted), or the prune for `find`-driven greps. The bare `':!data/*/ckpt'` form is not an exclusion on git 2.39.5 and is not used. A pickaxe search without the pathspec can name a commit whose checkpoint matched, which is content; it is a departure.
4. **The pre-push screen** may read every file in the range, `ckpt` and `reports` included, and prints only a per-class verdict, range totals, and one line per distinct match outside those directories; a match inside one is a count by path class and a halt for the seat.
5. **A running stage:** the end-wait is on the PID alone (O3-1); no `stat`, listing, `tail`, `Monitor` or read of its raw, checkpoint or reports until the invocation has ended — in every session, including the coordinating one.

Also binding:

- No interpreters.
  - Never run [p]ython, node, ruby or perl. That includes a version check, and the bare name in any command. `shasum` (itself a Perl script) is allowed by name.
  - Run no script or program of the repository.
  - Write no file anywhere. Use pipes and process substitution.
  - Make no git change: no add, commit, stash, checkout, reset or switch. Use no network.

- Where you may read:
  - Read only inside the repository and the folder that holds the drafts. Never read anything else: no other home-folder paths, nothing beside the repository, and no app or memory folders.
  - Never list `valence_core/m/` or `valence_core/adapters/`.
  - Never touch `data/*/ckpt` or `data/*/reports`.
  - Prefer named files to searches.
  - Every content search over the tree carries `-- . ':!data/*/ckpt/**' ':!data/*/reports/**' ':!results/raw/*mf3*'`.

- Guard words.
  - Some files hold guard words: the Apple machine-learning framework's three-letter name, a lens package's name, the names of two model families, a notebook kernel package's name, and the interpreter's name.
  - These words must never appear in a command you type: not in an argument, a heredoc or a pattern. In a pattern, write each letter bracketed, as in the mask below.
  - Pipe every print of file content through this mask:
    `sed -E 's/[Oo][Ll][Mm][Oo]/<g>/g; s/[Qq][Ww][Ee][Nn]/<g>/g; s/[Mm][Ll][Xx]/<g>/g; s/[Jj][Ll][Ee][Nn][Ss]/<g>/g; s/[Ii][Pp][Yy][Kk][Ee][Rr][Nn][Ee][Ll]/<g>/g; s/[Pp][Yy][Tt][Hh][Oo][Nn]/<interp>/g'`
  - Your report must contain none of the words.
  - Some file paths hold one of the words. Never put such a path in a command.

- Files whose content you must not print:
  - `results/raw/2026-12-17_*` files other than gver.json, gtime_report.json, gtime_summary.json and hashes.log: hash them and count their lines only. Some of them list names that must not be printed.
  - `results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md`, line 35: print only the output of `/usr/bin/grep -o -F 'The capture arrays stay on the volume.'` on that line.

- Shell.
  - The shell is zsh: an unquoted variable is one word.
  - Use /usr/bin/grep; plain `grep` is a different tool here.
  - Never read $? after a pipe.
  - macOS `cut -c` and awk `length` count bytes. The draft has multi-byte characters (— – … × ≈ →).
  - `head -n 0` is refused.

- Privacy: no personal names or email addresses in the report.
````

## V3. Check 3's report, as returned (byte for byte, in a fence)

````text
Blind values-check of the LOCK-s v1.0 draft, check 3, changed lines only. HEAD was 542ae06 (542ae062a4ea64108e487e9cee28d1fa9d3206a7) at the start and at the end; the tree had no tracked change. Line numbers are the new draft's. Scope: the 28 hunks of the diff of the old part (lines 1–565) against the new part (lines 1–602): new lines 6–7, 10–14, 22–26, 28–37, 39–44, 46–48, 80, 85–86, 98–104, 106–107, 109, 118–121, 248–253, 263, 371–373, 390, 392–393, 404, 406, 417–422, 455–458, 470–471, 479–485, 491–492, 536–551, 578–580 and 592, and old lines 32–33 deleted. Code at 87e8bcd was read by `git show` for the four permitted paths only, piped and masked.

ITEMS

1. Inputs. New draft sha256 b13e33a3f053e2deeaae07cd3bc3f8fceeb5a53be24def6cdff10c2ba8770c9f, 1,884 lines; old draft ca93006eedbdc7e44d29c3c8c3b43d63fe8d9aa5a23923cd1dd3ceed198e14c9, 1,847 lines (shasum -a 256; wc -l). CONFIRMED.

2. Lines 603–1884 are LOCK-s.md byte for byte: `cmp` of `tail -n +603` against LOCK-s.md at HEAD, equal; LOCK-s.md is 1,282 lines and its blob (629b5b50…2f9f) is the same at HEAD, in the tree and at 36b3992. This also bears out line 98's "this file's line N + 602". CONFIRMED.

3. The R copy: `git hash-object` of results_367f2dc.md equals `git rev-parse 367f2dc:RESULTS.md` (b2ce3274…7c27); 50,809 lines. CONFIRMED.

4. Line 85, the `sit` row: sha256 cd5b8caa189d12da861805be353620f8e7b168395e0689c4f9bf8134e89f3df8 (full, equal), 121 lines, last commit 542ae06 (`git log -1 --format=%h`); its blob equal at HEAD and in the tree. CONFIRMED.

5. Line 86, the `rt` row: path results/raw/2026-12-19_s-sitting1-read_pi-routing.md; sha256 f8414ee2244d489f964cb4abcead79ebd43a9c0b91c461988343ddd4987ef18f (full, equal); 65 lines; last commit 542ae06; tracked and clean. CONFIRMED.

6. Line 80, "each committed at this HEAD (the commit is the last to touch the path)": ten rows hold (sha256, lines and commit equal to `git log -1` of the path at HEAD; tracked and clean). The `R` row (line 94, unchanged) names "RESULTS.md at 367f2dc" with commit 367f2dc; its sha256 0c16b004…49cd and 50,809 lines are right for that version, but at this HEAD the last commit to touch RESULTS.md is 542ae06 (51,381 lines). The parenthetical held at the old draft's HEAD (367f2dc) and no longer holds for this row. IMPRECISE.

7. Lines 6–7: HEAD 542ae06; "Route as given" at rt:64 (the raw keeps a leading space); "its item 5, rt:31–35" (item 5 spans rt:31–35). CONFIRMED.

8. Lines 9–11, each table file tracked and clean at that HEAD, "the seat's raw of 2026-12-19 among them": sit and rt each committed at 542ae06, `git status --porcelain` empty for them, blob equal to HEAD's. CONFIRMED.

9. Lines 9–14, the process ("A tool at that HEAD placed …"; "A tool found every quotation and block in its source, and checked every line this part cites …"): no record of that tool was before me. Each quotation and block in the changed lines was found in its source by my own check (items 7, 10, 11, 17, 18, 19, 20, 21, 24, 30, 31, 33, 34 and 37). NOT CHECKABLE (as a claim about a process).

10. Lines 28–44, the first `text` fence: lines 29–43 equal rt:29–43 by `cmp` (items 4 to 7, with the "P — the pod session" header at rt:39). CONFIRMED.

11. Lines 46–48, the second fence: line 47 equals rt:64 by `cmp`, " Route as given" with its leading space. CONFIRMED.

12. Lines 22–26, §0's account: PI date 2026-12-19 (rt:12); items 4 to 7 at rt:29–43; the words at rt:64; sit:99–121 runs from the seat's §9 heading to "PI: ___"; "worded apart" is the notes entry's phrase (RESULTS.md:51 at HEAD); the entry states how (RESULTS.md:51–60) and reads the routing as the draft says (RESULTS.md:61–63: each item as the block gives it, the cap at `cap_ms: 28800000`, the bracketed default, since the PI wrote no other figure). CONFIRMED.

13. The routing raw's account of itself (rt:1–6), its checkable parts: the routed file's sha256 cd5b8caa…3df8, 121 lines and 34,120 bytes (`wc -c`); the block is rt:12–58, 47 lines, sha256 9b58879a…01f3, and the words are rt:64 with the leading space and a final newline, sha256 213fc52a…d257, each as RESULTS.md:46 gives it; committed by path in 542ae06 (`git show --name-status`: both 2026-12-19 raws added); the notes entry cites it (RESULTS.md:47–48); the two relays carried the block and the words whole (RESULTS.md:64–75). CONFIRMED.

14. rt:5's account of the extraction (by `jq` from the coordinating session's transcript; the markup's two lines, the two empty lines before it and the one after it left out; the record's last line without a newline): the transcript is outside what I may read. NOT CHECKABLE.

15. The notes entry's bullet "The block against the seat's §9" (RESULTS.md:51–63 at HEAD) against the two blocks: the opening (rt:12–14); the three lines (rt:15–17; the third ends "HEAD read: 367f2dc." with a period the entry's quotation drops); the four letters as plain headers (rt:19, :39, :45, :55 against sit:103, :111, :114, :118); item 1's figures (rt:20–22); item 5's seven parts (rt:31–35); item 2's two additions (rt:23–26 against sit:105); item 7's "'s 8 h budget" and "sitting 1's five-number form" (rt:40–41); item 8's "(W1b–W1e, the bundle)" (rt:48); left out: sit:101's note, sit:112's "the abort's wait", sit:116's "(its first)"; brackets kept: the cap's (rt:29–30), [go] (rt:35, :37), [30 h] and [86,400 s] (rt:41), [yours] (rt:56); brackets left out: [stand] (sit:104), [rule] (sit:105, :106), [as bracketed] (sit:112), [inert] (sit:115), [route] (sit:116); "PI:" at rt:58. Each as the entry states it. CONFIRMED.

16. Line 109, the heading: sit:59 is the seat's cap default; "the PI's item 4, rt:29–30" is right. CONFIRMED.

17. Lines 118–121: 28,800,000 ms is 8 h; the seat's default at sit:59; the bracketed 28,800,000 at rt:29–30; "Route as given" at rt:64; raw11a:47 holds "the seat's default taken as the PI's word by the routing's signature, no other figure written" exactly. CONFIRMED.

18. Lines 246–250, the wall-time sentence: 50,364,489 ms is 13.99 h; the arrays' making and a late resume's re-hash set "Apart from the arms", and "Not in it: … re-runs (Q3 (c)), the load, G-VER (s) and the copy-back", are the fifth string of `PROJECTION_FORMULA` (s_sessions.py:571–574 at HEAD); the full list left out, with the records' copy-back and the captures' copy to the laptop at the close, is sit:58's list outside the arms; sit:58 holds "About 15 h of wall time for the campaign's sitting"; re-runs are neither in the projection (the fifth string) nor in sit:58's list; sit:59 has the margin cover them ("1.854 × the projection covers re-runs (Q3 (c); …)"); the pointer to v1.0 §8 meets the captures bullet at lines 431–432 (12.8 GB, v2:64's ≈ 14 min, sit:58). CONFIRMED (see observation 4).

19. Lines 250–253: the PI's item 7 is rt:40–43 ("the PI's amendment of v0.2 §0.9 (5)'s 8 h budget"; "rental [30 h]"; "end-wait budget [86,400 s]"; "hourly price first"); 86,400 s is 24 h; v1.0 §8 puts the hourly price first (line 420); lines 255 and 257 equal sit:58 and sit:60 with their "  > " prefix by `cmp`. CONFIRMED.

20. Line 263: rt:35, the last line of item 5, holds "by D_s 2026-12-31". CONFIRMED.

21. Lines 371–373, §6 (f): v01:1214–1216 cite runner.py:159–160, :33–34 and selftest.py:721; at 87e8bcd runner.py:159–160 hold "the arm" / "of the read it fired at", runner.py:33–34 "and the firing read's", selftest.py:721 the label with "and the firing read's"; at HEAD the same words stand at runner.py:165–166, runner.py:33–34 and selftest.py:763. The four code files are equal at 87e8bcd and 36b3992, and at 367f2dc and 542ae06 (`git rev-parse` compared). CONFIRMED (see observation 3).

22. Lines 98–104, the Conventions: `rt:N` is added and mapped to "the PI's routing of it"; the other short forms map to their rows; "line N + 602" is right (item 2); lines marked at `87e8bcd` occur only in §6 (f) (line 372) and §10 (lines 468, 499–500, 505–520). CONFIRMED.

23. Lines 106–107 (the HOLE convention dropped) and task 9's HOLE question: in lines 1–602 "HOLE" occurs at lines 278, 280 (a quotation), 358, 478 and 553–554, each as filled; none is named as unfilled. CONFIRMED.

24. Line 390: "The list's item 6"; sit:67 holds "the readings accepted strikable until v1.0, now standing" exactly. CONFIRMED.

25. Lines 390–393, §7's opening: raw12:42 holds "each strikable until LOCK-s v1.0, which records their standing"; rk:35 and sit:36 make their readings strikable until v1.0; sit:40 rules flag 4 and sit:44 flag 8 (the screen); rk:41 rules the report's class; sit:51 is the second of the sitting's five flags, the `.gitignore` admits, under §3's heading "ruled" (sit:48). CONFIRMED.

26. Line 404: rt:23–26 is item 2 and holds flag 8's screen as "the form for every READ log of a stage with campaign sessions". CONFIRMED.

27. Line 406: rt:27–28 is item 3 and holds "s's .gitignore admits named one by one with the campaign's launch set". CONFIRMED.

28. Lines 417–420: each element of the PI's item 7 (rt:40–43) is there; "no looks" is v2:82's; "(below)" points to the auto-stop bullet at line 423. CONFIRMED.

29. Lines 421–422: sit:112 has "the abort's wait and the form of sitting 1 otherwise" and sit:60 "the abort's wait and the five-number form of sitting 1 otherwise"; rt:40–43 lack it; the notes entry notes it (RESULTS.md:58, item 7's "the abort's wait" left out; also RESULTS.md:76–78). CONFIRMED.

30. Lines 455–458: v01:284–285 hold "at the runner's start (runner.py:232–234), just after `check_identity`" (joined across the break); at 87e8bcd runner.py:231 is `check_identity` and 232–234 the known answer's assertion; at HEAD `check_identity` is runner.py:237, the stand-in refusal 238–242, N1's check 243–244, the assertion 245–247, all in `__init__` (line 236). CONFIRMED.

31. Lines 467–471 (470–471 changed): v01:699 cites schema.py:649–662, the pinned-stage block at 87e8bcd, whose loop is 657–660 there (v01:710–713), the lines v01:1203 cites as ":657–660"; at HEAD the block is schema.py:656–669, the loop 664–667, line 665 adding `weights_sha256` and `cap_ms` (its comment "C-1 item 3, Q1 (ii)"); v01:724 is C-1's item 3; raw11b:7 is Q1 (ii); raw11b:17 holds "at a pinned stage `weights_sha256` is a sha64 and `cap_ms` an integer" exactly; `lock_sha256` stays in the loop (line 664). CONFIRMED.

32. Lines 479–482: v01:744 and v01:1265 cite s_sessions.py:14–15; v01:1208 and v01:1271 cite s_sessions.py:14; at 87e8bcd the driver's lines 14–15 say the box's commands (gver, gtime, campaign) are added at §8 step 8 and none runs there; at HEAD s_sessions.py:16–33 list `site`, `gtime`, `gver` and `campaign`; raw11b:36 (D3) makes `site` the fourth beside the three. CONFIRMED.

33. Lines 483–485: v01:748 holds "the cap read once, at `runner.py:237`, with no caller field" exactly; at 87e8bcd runner.py:237 is the cap's assignment; at HEAD the assignment is runner.py:250, and the identity's `cap_ms` is read at one other line only, runner.py:240, against `STANDIN_CAP_MS`; `StageInputs` (runner.py:185–196) has no cap field. CONFIRMED.

34. Lines 491–492: rt:40–43 and sit:60 for the rental and the end-wait; v01:1188–1189 hold "within the pod budget of 8 h" (across the break). CONFIRMED.

35. Lines 536 and 578: rt:34 holds "placed untracked for the seat's read". CONFIRMED.

36. Lines 537–539, the first precedent: results/raw/2026-12-07_s-lock-v0_1_draft-1.md, sha256 665c9a5f…79fe, 1,282 lines, last commit 36b3992; `git rev-parse HEAD:` of the raw equals `git rev-parse 36b3992:LOCK-s.md` (629b5b50…2f9f), so it is v0.1's bytes as committed; 36b3992 adds both LOCK-s.md and the raw (`git show --name-status`); it was placed untracked before that commit (R:2844; R:3176–3180). CONFIRMED.

37. Lines 539–542, the second precedent: LOCK-n.md:23 holds "placed untracked at root under the lock's name"; R:12470 has the PI's "New untracked file"; R:12472 the name `LOCK-n-v1.0-draft.md`; R:12473 holds "unchanged until step 13's commit places the draft's bytes over it by path". CONFIRMED.

38. Lines 542–544, Code's lean, "s's own form, a raw in `results/raw/` named for the day it is placed, `<date>_s-lock-v1_0_draft-1.md`, with its values-check raw beside it": the raw form and the values-check raw beside it match 36b3992 (which also adds results/raw/2026-12-07_s-lock-v0_1_valuescheck.md); but s's precedent was not named for the day it was placed: its files carry 2026-12-07 (the day of the go and the rider window, R:2824, R:2829) and were placed untracked on 2026-12-08 (R:2844, "n-build's report and the placement (2026-12-08)"; R:3176, "each placed untracked on 2026-12-08"). IMPRECISE.

39. Lines 545–548, §11 (6): the words at rt:64; the reading as RESULTS.md:61–63 gives it; where the blocks differ, the part uses the PI's wording (the end-wait budget without "the chain's", the hourly price first, no abort's wait: lines 251–253, 417–422, 491). CONFIRMED.

40. Lines 549–551, §11 (7): sit:69 asks only for the lines v1.0 must contradict; §10 also lists v0.1 lines whose quoted code step 8 changed (for instance the items on v01:667, v01:686–696, v01:699–716, v01:726–737 and v01:1253) and the anchors it moved (lines 499–520); §10 strikes nothing. CONFIRMED (see observation 2).

41. Lines 578–580: rt:34; sit:97 ("v1.0's draft read against v0.1 and §4's list"); the list at sit:61–69; "its place, v1.0 §11 (5)" matches §11 (5). CONFIRMED.

42. Line 592: rt:36–37 is item 6, and the elements listed match it. CONFIRMED.

43. Task 9, the seat's routing block: in lines 1–602 sit:99–121 is cited at lines 24 and 547 and sit:112 at line 421, each as the seat's block set against the PI's; sit:107, sit:108 and sit:109 are cited nowhere; "the seat's item" occurs only at line 421. Nothing cites the seat's block as what the PI routed. CONFIRMED.

OBSERVATIONS

1. Line 80's parenthetical fails for the `R` row alone (item 6); lines 9–10 ("placed each file's sha256, line count and last commit from the file it names, tracked and clean there") have the same edge, since the file that row names is a past version, not the tree's file.

2. §11 (7) (lines 549–551) says §10 lists each line whose quoted or anchored code step 8 "changed or moved, with the reading or ruling behind the change". The 20 moved anchors (lines 505–520) carry only their new lines, with no reading or ruling; and §10's own opening (line 451) and §0's map (lines 73–74), both unchanged, still describe §10 more narrowly ("whose quoted code step 8 changed"). The three descriptions do not agree.

3. §6 (f) ends "step 8's changes moved the lines" (line 373), but runner.py:33–34 hold the clause at the same lines at 87e8bcd and at HEAD (they are not among the moved ranges at lines 505–520); only runner.py:159–160 (now 165–166) and selftest.py:721 (now 763) moved.

4. Lines 249–250: "Re-runs are in neither figure (the formula's fifth string leaves them out)". The fifth string speaks for the projection alone; for the 15 h figure the support is sit:58's list of what lies outside the arms, which names no re-runs. The statement holds for both figures, but the parenthetical supports one.

5. Lines 479–480 mark the driver's lines "at v0.1's HEAD", while the Conventions (line 104) word the exception as "a line marked at `87e8bcd`"; line 499 makes the two one commit, so it reads, but the form is not the one the Conventions define.

6. §0 (lines 24–25) says the notes entry "states how" the blocks differ; the entry, like rt:5, gives the main differences, not all of them (for instance item 7's "the chain's end-wait budget" against "end-wait budget" and "the hourly price stated first" against "hourly price first"; item 4's "2 ×" against "2×"); the end-wait wording is named only under the entry's relays bullet (RESULTS.md:76–78).

COUNTS: CONFIRMED 39; IMPRECISE 2 (items 6 and 38); FAIL 0; NOT CHECKABLE 2 (items 9 and 14). 43 items, 6 observations.
````

# LOCK-s v1.0's draft: the dispositions of blind values-check v1 (Code's scratch)

- **The check.** One blind values-checker, model output with no authority, read `check1_draft.md` (`cfcae93a…3d24`,
  1,797 lines; equal to `draft_h.md`) against the repository at `367f2dc`. Its report, `vc/report_v1.md`
  (`c16f60a0…b4f1`, 122 lines), was extracted two ways from its hand-back (the hand-back text and the message
  content, equal) and its stated sha256 checked. Verdicts: 81 items, CONFIRMED 77, IMPRECISE 3 (57, 58, 74), FAIL 0,
  NOT CHECKABLE 1 (32); 11 observations. The report is kept whole and unchanged.
- **The revised draft.** `draft_k.md` (`ca93006e…14c9`, 1,847 lines; the part 565 lines, v0.1 from line 566), from
  `lock10.tmpl` (`8f66b79d…25dc`) by `gen10.sh` (`c614613e…fbb4`): GEN PASS; typed citations 135, uncovered 0.
  Line numbers below are `draft_h.md`'s ("h") and `draft_k.md`'s ("k").
- Each disposition was recounted against its source by Code before it was applied.

## Items

- **57 (IMPRECISE; h488).** Applied (k535–537): the campaign runs its own G-VER (s) before any read, not of record,
  and on a STOP launches no read (s_sessions.py:1679–1685; its docstring, :1659–1660). The generator finds each line
  by its string and checks them together: the check at :1679, its print at :1682, the STOP's print at :1684 and exit
  at :1685, the docstring's two lines before the preparation at :1666.
- **58 (IMPRECISE; h492–493).** Applied (k541–543): the draft is placed untracked for the seat's read (sit:108), which
  reads it against v0.1 and §4's list (sit:97); a window of the coordinating session's places it, and the window's
  report gives its sha256 and line count. The clause "against its raw of 2026-12-19" is gone.
- **74 (IMPRECISE; h316–318).** Applied (k322–325): the seal is the W3 report's 34 lines 72–105, their sha256
  `0c423f7e…684d` as the report's line 71 gives it, whose first seven, 72–78, are the set's. The generator now finds
  the seal's whole run of sha256 lines from the set's first, checks that the run hashes to line 71's sha256, and
  that line 70 states its count (34).
- **32 (NOT CHECKABLE).** No change: the routing raw is the draft's HOLE until the coordinating session's notes
  commit commits it; then the generator fills it from `routing.spec`.

## Observations

1. Applied (k506–507): §11 (4) now reads "the commit the seat read, whatever commit this file is drafted or
   committed at".
2. Applied (k146–150): the runner takes its cap from the identity in one assignment (runner.py:250); runner.py:240
   reads the identity's `cap_ms` only to refuse the package's stand-in at a stage of record. The generator asserts
   that these two are the runner's only reads of the identity's `cap_ms`. Noted, not changed: the runner's module
   docstring (runner.py:42) still says the identity's `cap_ms` is "read there and nowhere else"; it is a BUILD file,
   outside this draft.
3. Applied (k140): "`gtime_report.json`'s `cap` and `end_state`"; the generator already reads `.end_state` by jq
   (COMPLETE) beside `.cap`.
4. Applied (k372–375): §7's intro now quotes the seat's item 6 (sit:67), and separates the readings accepted as
   declared from the seat's rulings among them (W3's flags 4 and 8, sit:40 and sit:44; the report's class, rk:41).
   rk:43 left the intro (observation 5).
5. Applied (k497–500): §11 (1) names the join (a), n-build's word in W3, accepted as a form strikable until v1.0
   (rk:43), among the strikable readings the seat's list does not name.
6. Applied, wider than the observation (k430–493). §10 now lists, besides v0.1's contradicted lines, each v0.1 line
   whose quoted or anchored code step 8 changed, with the ruling behind the change: v01:686–696 (the identity's keys,
   schema.py:590–599), v01:699–716 (what a stage of record must hold, schema.py:656–669, its loop :664–667 with
   `weights_sha256` and `cap_ms` at :665; v01:1203 cites the same loop), v01:726–737 (the runner's `__init__`,
   runner.py:236–250, with the stand-in refusal at :238–242 and N1's check at :243–244; v01:726's "The runner reads it
   there and nowhere else" is the line that contradicts), v01:744, :1208, :1265 and :1271 (the driver's lines 14–15 at
   v0.1's HEAD, now the four commands at s_sessions.py:16–33) and v01:1253 (the self-test identity's docstring, now
   schema.py:675). v0.1's anchors are at `87e8bcd` (v01:95), and the four files are the same at `87e8bcd` and
   `36b3992`. A new tool, `vc/anchors2.sh` (`e1cc1d73…f78f`), run by the generator, compares every such anchor in
   v0.1's text outside its quotations, continuations counted under their file and other units' paths left out: 47
   anchors, 17 equal, 20 moved (16 ranges, listed in the draft with the v0.1 lines that cite them, each marked at
   `87e8bcd`), 10 changed; the generator requires the changed set to be the ten v0.1 lines §10's items name. The old
   item on v0.1 §16 (f)'s anchors is folded into the list (v1.0 §6 (f) still states them). The Conventions say that
   the list's lines are `87e8bcd`'s (k86–88).
7. No change: R:2460–2465 runs to the bullet's last line; the seat's list wrote 2460–2464.
8. Applied (k77, k86–88): `LOCK-n.md` in §0's table (its sha256, line count and last commit placed by the generator,
   `59e0b1bc…00aa`, 1453 lines, `098218c`, as the checker gave), and `WORKFLOW.md:N` and `LOCK-n.md:N` in the
   Conventions.
9. Applied (k230–232): the projected 50,364,489 ms, 13.99 h, is the arms' alone; it leaves out the arrays' making and
   a late resume's re-hash (which the formula's fifth string sets apart from the arms), the load, G-VER (s), the
   copy-back and any re-run.
10. Applied (k388–389): the `.gitignore` bullet cites sit:106, item 3, for the launch set, then introduces the quote
    as the seat's ruling on the second of the sitting's five flags (sit:51).
11. No change: the cap and the PI's amendment rest on the routing raw, the HOLE (item 32).

## Changed beyond the report

- §0's list of parts (k57–58): v1.0 §10 also lists code that step 8 changed.
- The specs: `hashes.spec` gains `lockn`; `quotes.spec` gains `v01_726` and `sit67`; `cites.spec` gains 19 cites
  (raw11b:36; sit:40, :67, :97; v01:95, :661, :686, :699, :710, :713, :716, :726, :737, :744, :750, :1203, :1208,
  :1253, :1265). The three specs before these dispositions are kept as `vc/*.before_vc1`.
- A second blind check covers what these dispositions changed (the part's diff from `draft_h.md` to `draft_k.md`).

# LOCK-s v1.0's draft: the dispositions of blind values-check v2 (Code's scratch)

- **The check.** One blind values-checker, model output with no authority, read the part's changed lines, from
  `check1_draft.md` to `check2_draft.md` (`ca93006e…14c9`, 1,847 lines; equal to `draft_k.md`), against the
  repository at `367f2dc`. Its report, `vc/report_v2.md` (`b7d53cd3…e0aa`, 77 lines), was extracted from its
  hand-back by `vc/extract_vc10b.sh` three ways (the app wrote the hand-back, which arrived while Code was working, as
  an attachment record: its plain text, its prompt and its body, the last two de-indented), all three equal, and its
  stated sha256 checked; the same tool re-extracts check 1's report from its user record byte for byte. Verdicts: 27
  items, CONFIRMED 22, IMPRECISE 4 (8, 17, 19, 23), FAIL 0, NOT CHECKABLE 1 (10); 7 observations. The report is kept
  whole and unchanged.
- **The revised draft.** `check3_draft.md` (`b13e33a3…0c9f`, 1,884 lines; the part 602 lines, v0.1 from line 603;
  equal to `draft_n.md`), from `lock10.tmpl` (`d8426b32…4fa4`) by `gen10.sh` (`3b57761d…40a5`) at `542ae06`: GEN
  PASS; typed citations 150, uncovered 0; generated twice, byte for byte the same. Line numbers below are
  `check2_draft.md`'s ("k") and `check3_draft.md`'s ("n").
- Each disposition was recounted against its source by Code before it was applied.

## Items

- **8 (IMPRECISE; k230–232).** Applied (n246–253), with observation 6: the arms' wall time leaves out the arrays'
  making, a late resume's re-hash, the load, G-VER (s), the records' copy-back and the captures' copy to the laptop
  at the close (sit:58's list, v1.0 §8); "with them", the seat's 15 h. Re-runs are in neither figure (the formula's
  fifth string leaves them out); in the cap's measure the cap's margin covers them (sit:59: "1.854 × the projection
  covers re-runs").
- **17 (IMPRECISE; k444–447).** Applied (n470–471): Q1 (ii) "have it (raw11b:7; the ruling, raw11b:17: "at a pinned
  stage `weights_sha256` is a sha64 and `cap_ms` an integer")". The quotation is placed by the generator from
  raw11b:17.
- **19 (IMPRECISE; k455–457).** Applied (n479–482): the note at its lines 14–15 as v01:744 and :1265 cite it, at its
  line 14 as v01:1208 and :1271 cite it.
- **23 (IMPRECISE; §10's coverage).** Applied (n455–458): a new item for v01:284–286, the known answer asserted "at
  the runner's start (runner.py:232–234), just after `check_identity`" (quoted by the generator from v01:284–285): at
  this HEAD the assertion is runner.py:245–247, `check_identity` runner.py:237, and step 8's two checks
  (runner.py:238–244) stand between them. The generator finds `check_identity`'s line and the known answer's first
  and last lines each by its string, and checks their places in `__init__` (`r0 + 1`, `r0 + 9`, `r0 + 11`, the
  `if bad:` line between).
- **10 (NOT CHECKABLE).** The routing raw was the draft's HOLE at `367f2dc`. The coordinating session's notes commit,
  `542ae06`, committed it; the draft now cites it (see "Changed beyond the report").

## Observations

1. Applied (n101–104, n371–373): the Conventions read a file named with a line as HEAD's "except a line marked at
   `87e8bcd` (v1.0 §6 (f) and §10), which is that commit's"; §6 (f) marks v0.1's three citations "lines at
   `87e8bcd`" and names the new lines as "this HEAD's".
2. Applied (n390): "The list's item 6 names them".
3. Applied (n392–393): the enumeration of the seat's rulings adds "the second of the sitting's five flags, the
   `.gitignore` admits, sit:51".
4. Applied (n483–485): a new item for v01:748, Kit9's reading (2) as v0.1 quotes it, "the cap read once, at
   `runner.py:237`, with no caller field" (quoted by the generator): at this HEAD the runner takes its cap once, at
   runner.py:250, with no caller field, and reads the identity's `cap_ms` once more, at runner.py:240, only to
   compare it with the stand-in. The generator already asserts that these two lines are the runner's only reads of
   the identity's `cap_ms`.
5. Applied (n578–580): §13 reads "the seat's §4 list (sit:97; the list, sit:61–69)".
6. Applied with item 8.
7. Applied (n549–551): Code's reading (7), "v1.0 §10 is wider than sit:69 asks", declared in v1.0 §11.

## Changed beyond the report

- **The HEAD moved** to `542ae06`, the coordinating session's notes commit on the PI's routing (RESULTS.md changed;
  eight raws added, the seat's raw and the routing raw among them; not pushed at this check). The generator accepts
  it (since `367f2dc`, only raws added and RESULTS.md changed); `R:N` stays RESULTS.md at `367f2dc` (v1.0 §11 (4)).
  The drafting paragraph now names `542ae06`, and the seat's row in §0's table names its commit there.
- **The PI's block.** The routing raw (`f8414ee2…f18f`, 65 lines) holds the block as the PI pasted it, which is the
  seat's §9 block (sit:99–121) worded apart, and then the PI's words, " Route as given" (rt:64). The coordinating
  session's notes entry at `542ae06` states the differences: among them, item 7 has "sitting 1's five-number form"
  and leaves out "the abort's wait". So:
  - §0 (n22–48) quotes the PI's block, items 4 to 7 (rt:29–43), and the words (rt:64), each verbatim in a `text`
    fence, in place of the seat's items 4 to 7 (sit:107–109, sit:112); it names the notes entry's reading;
  - a new short form, `rt`, with its row in §0's table (n86) and in the Conventions (n98–101); `citeinv.sh` knows it;
  - the routing's citations move from the seat's block to the PI's: the drafting paragraph (n7), §1 (n109, n118–121),
    §2 (n251–253), §3 (n263, quoted by the generator from rt:35), §7 (n404, n406), §8 (n417–422), §10's v01:961 item
    (n491), §11 (5) (n536) and §13 (n578, n592);
  - §8 follows the PI's item 7 and notes that the seat's item 7 (sit:112) and its default (sit:60) also name the
    abort's wait, which the PI's block does not;
  - §11 (6) is now Code's reading of the PI's word: the block as pasted, with the words after it, read as the notes
    entry reads it; where the two blocks differ, the part follows the PI's;
  - the HOLE and its convention are gone; §0's table now reads "each committed at this HEAD", and the generator
    requires every document it lists tracked.
- **§11 (5), the draft's place** (n536–544): both precedents, v0.1's own draft placed as a raw,
  `results/raw/2026-12-07_s-lock-v0_1_draft-1.md` (v0.1's bytes, committed beside `LOCK-s.md` at `36b3992`), and
  LOCK-n v1.0's at the root; Code's lean is now s's own form, a raw dated the day it is placed, with its values-check
  raw beside it. The generator checks that the raw's blob is `36b3992:LOCK-s.md`'s and that its last commit is
  `36b3992`.
- **§2's quotation label** (n253): "The seat's account of G-TIME-s (sit:58) and its default for the PI (sit:60)",
  for "The seat's default, sit:58 and sit:60".
- **The tools.** `gen10.sh`: three runner lines and their places; the v0.1 draft raw's check; no untracked document;
  the routing HOLE's path and `routing.spec` dropped. `citeinv.sh`: the short form `rt`. The specs: `hashes.spec`
  gains `v01draft` and `rt`; `quotes.spec` gains `v01_285`, `v01_748`, `r11b17` and `rt35d`, and drops `sit108d`;
  `blocks.spec` gains `rt29` and `rt64`, and drops `sit107`, `sit108`, `sit109` and `sit112`; `cites.spec` gains 20
  cites (raw11b:17; v01:284, :286, :748; rt:23, :26, :27, :28, :29, :30, :31, :34, :35, :36, :37, :40, :43, :64;
  sit:99, :121). The files as they stood before these dispositions are kept as `vc/*.before_vc2` (the four specs,
  `gen10.sh` and `citeinv.sh`); the template's earlier state is `check2_draft.md`'s source.
- A third blind check covers what these dispositions changed: the part's diff from `check2_draft.md` to
  `check3_draft.md`.

# LOCK-s v1.0's draft: the dispositions of blind values-check v3 (Code's scratch)

- **The check.** One blind values-checker, model output with no authority, read the part's changed lines, from
  `check2_draft.md` to `check3_draft.md` (`b13e33a3…0c9f`, 1,884 lines; equal to `draft_n.md`), against the
  repository at `542ae06`. Its brief, `vc/brief_v3.txt` (`4ad9c650…190e`, 98 lines, no final newline), is its prompt
  as sent, byte for byte (the Agent call's input by `jq -j`, `cmp`). Its report, `vc/report_v3.md` (`da81b941…f03c`,
  105 lines), was extracted from its hand-back by `vc/extract_vc10b.sh` three ways (an attachment record, as check
  2's: its plain text, its prompt and its body, the last two de-indented), all three equal, and its stated sha256
  checked. Verdicts: 43 items, CONFIRMED 39, IMPRECISE 2 (6, 38), FAIL 0, NOT CHECKABLE 2 (9, 14); 6 observations.
  The report is kept whole and unchanged.
- **The revised draft.** `draft_p.md` (`327578af…a972`, 1,893 lines; the part 611 lines, v0.1 from line 612), from
  `lock10.tmpl` (`823433a5…52d4`) by `gen10.sh` (`3b57761d…40a5`, unchanged) at `542ae06`: GEN PASS; typed
  citations 153, uncovered 0; generated twice, byte for byte the same; lines over 118, tabs, trailing spaces,
  placeholders and guard words 0; v0.1 below equal to `LOCK-s.md` at HEAD (`cmp`). Line numbers below are
  `check3_draft.md`'s ("n") and `draft_p.md`'s ("p").
- Each disposition was recounted against its source by Code before it was applied.

## Items

- **6 (IMPRECISE; n80, n94).** Recounted: at HEAD the last commit to touch `RESULTS.md` is `542ae06`
  (`git log -1 --format=%h`); the `R` row names RESULTS.md at `367f2dc`, and its sha256 and line count are the
  copy's, whose blob the generator checks against `367f2dc:RESULTS.md` (gen10.sh:50–51). Applied (p82–83): "each
  committed at this HEAD (the commit is the last to touch the path), but `R`, RESULTS.md as committed at `367f2dc`,
  the version the seat read (v1.0 §11 (4))"; and in the header (p9–11), with observation 1.
- **38 (IMPRECISE; n542–544).** Recounted: R:2824 (the go, 2026-12-07), R:2829 (the rider window, 2026-12-07),
  R:2844 and R:3176 (the files placed untracked on 2026-12-08); `36b3992` adds four raws, each named 2026-12-07
  (`git show --name-only`). Applied (p549–552): Code's lean keeps s's form, a raw in `results/raw/` with its
  values-check raw beside it, and states the precedent's dates ("v0.1's draft and values-check raws carry
  2026-12-07, the date of its go (R:2824) and of the rider window (R:2829), and were placed untracked on 2026-12-08
  (R:3176)"); this draft's name would carry the PI's date of item 5's go, `2026-12-19_s-lock-v1_0_draft-1.md`.
  The three citations are each a new `cites.spec` row.
- **9 (NOT CHECKABLE).** The tool is `gen10.sh`; it rides whole in the values-check raw (its section T) with the
  specs, `citeinv.sh` and the anchor tool. No change.
- **14 (NOT CHECKABLE).** rt:5 is the coordinating session's account of its own extraction; the part cites the raw,
  not that account. No change.

## Observations

- **1.** Applied with item 6: the header (p9–11) adds "and RESULTS.md's as committed at `367f2dc` from that
  commit's blob".
- **2.** Recounted (n73–74, n451, n549–551; the moved anchors, n505–520, carry their new lines alone). Applied: §0's
  map (p74–76) and §10's opening (p456–458) add "then v0.1's anchors into that code that step 8 moved, with their
  lines at this HEAD" (§10's with "(the last item)"); §11 (7) (p557–560) now lists each changed line "with the
  reading or ruling behind the change, and each anchor step 8 moved, with its lines at this HEAD and no reading or
  ruling, the lines it anchors being unchanged".
- **3.** Recounted: runner.py:33–34 are the same two lines at `87e8bcd` and at HEAD; runner.py:159–160 at `87e8bcd`
  equal runner.py:165–166 at HEAD, and selftest.py:721 equals selftest.py:763 (`git show` and `sed`, compared in the
  shell). Applied (p375–378): "step 8's changes moved the first and the third, and the second stands at the same
  lines (v1.0 §10's last item lists the moves)".
- **4.** Recounted: sit:58's list outside the arms names no re-runs. Applied (p252–253): "the formula's fifth
  string leaves them out of the projection, and sit:58 names none outside the arms".
- **5.** Applied (p486): "at `87e8bcd`", the Conventions' form, for "at v0.1's HEAD".
- **6.** Recounted: sit:107 against rt:29–30 ("2 ×", "2×"); sit:112 against rt:40–43 (among others "the chain's
  end-wait budget" and "end-wait budget", "the hourly price stated first" and "hourly price first"). Applied
  (p24–27): the notes entry "names the main differences, not each one"; and "Wherever the two blocks differ, this
  part follows the PI's (Code's reading (6), v1.0 §11)".

## Changed beyond the report

- The header paragraph (p6–14) re-broken so that the generator's reflow leaves no short line: `draft_o.md`, the
  first build after the dispositions, differs from `draft_p.md` in line breaks there and in the offset alone.
- The part is 611 lines (602 before), so the Conventions' offset reads "line N + 611" (p101), placed by the
  generator.
- **The tools.** `cites.spec` gains three rows (R:2824, :2829, :3176, as `@R367`); `gen10.sh`, `citeinv.sh` and
  the other specs are unchanged. The template and `cites.spec` as they stood before these dispositions are kept as
  `vc/lock10.tmpl.before_vc3` and `vc/cites.spec.before_vc3`.
- No fourth blind check: these dispositions change wording inside lines check 3 read, and add three citations the
  generator checks against their sources. They are read by no blind check, and the values-check raw says so.

## T. The generator's files and the extractor, whole

The generator's files as they generated the draft placed, and the extractor that wrote out the reports
(`vc/extract_vc10b.sh`), masked and nothing else changed: `<scratch>`, Code's scratch folder for
the s track; `<repo>`, the repository's root; `<home>`, the home folder; `<tmp>`, the temporary folder's
per-user name; `<id>`, an identifier written with a character in brackets, as `gen10.sh`'s own
residual pattern (its line 538) writes the user's name, the uid's folder and the first and last parts
of two sessions' ids. Each sha256, line count and byte count is the unmasked file's.

| file | sha256 | lines | bytes |
|---|---|---|---|
| `gen10.sh` | `3b57761d50cf5be5725d1bbb721efd4f05f547cf2293401d2e3ecd87605240a5` | 586 | 43433 |
| `lock10.tmpl` | `823433a5d20b410b43886f5c5f36d51a3a94539bcc606fb6229cc62a5c7052d4` | 498 | 35530 |
| `hashes.spec` | `7a54fd3a4bac8ef82806623a36e1f646439d7fe1cb3f94dd5af6de4dd7a2458a` | 38 | 2349 |
| `quotes.spec` | `da4103492e431010b98c5df33690999b20149591c935f9d440e00a82e7dd65f3` | 31 | 4319 |
| `blocks.spec` | `766e1cb90c781dd9a78687052c15a00c7935f053a7013e710707e6c2ef691524` | 15 | 1376 |
| `cites.spec` | `e709abc85a5f9ad3ae009d5175e3963cc9eb9538529a4e9a9c2811124b7eab9b` | 179 | 16476 |
| `citeinv.sh` | `e27c636ee146f1da7656cc855ddf7abbbc0bb77b37f2051739b9fdd837d7e44e` | 37 | 2739 |
| `vc/anchors2.sh` | `e1cc1d73f8b34369c78051b482cc21c2f568e27380cb8847493bcbc83619f78f` | 47 | 2825 |
| `vc/extract_vc10b.sh` | `2d72c9f70ed45c9266a4cc5ed6f5f24a9afd03a5b5c113ef16e0732b4d82903b` | 78 | 5551 |

### gen10.sh

````text
#!/bin/bash
# gen10.sh -- LOCK-s v1.0's generator (Code's scratch), from v0.1's (lock/draft/gen.sh). Model-free: bash, awk, sed,
# jq, git and the shell's text tools; no interpreter but shasum. It places the v1.0 part's file sha256s, line counts
# and last commits, its quotations and blocks, its record values, tables and code line numbers; checks every cited
# line; appends v0.1's committed text; and checks the whole file as the driver's cap_of_lock and the analyzer's
# lock_problems read it. Code types the rest.
#
#   gen10.sh <out>      (the specs and the template beside this script)
#
# Specs (fields split by " ⟫ "): hashes.spec id ⟫ path [⟫ pinned sha256, checked against the file's bytes; every
# file tracked at this HEAD]; quotes.spec id ⟫ path ⟫ from ⟫ to ⟫ start ⟫ end ("=": start alone); blocks.spec id ⟫
# path ⟫ from ⟫ to ⟫ prefix; cites.spec path ⟫ line ⟫ fixed string. "@R367" is RESULTS.md at 367f2dc, the copy beside
# this script, checked against that commit's blob id.
set -uo pipefail
export LC_ALL=C
O=${1:?out}
D=$(cd "$(dirname "$0")" && pwd) || exit 2
T="$D/lock10.tmpl"
R="$HOME/Documents/code/jspace-lab"
COPY="$D/results_367f2dc.md"
SEP=' ⟫ '
CAP=28800000
V01_SHA=665c9a5fbeece64ce4c34ba0c0e2e6abaca6b91dce06e36fdbb394a18c9979fe
ANL_SHA=a3708492443c3974447cfe06036b31dc74264314ed929513a9bfaeefd8cad593
fail() { echo "GEN FAIL: $*"; exit 1; }
[ -e "$O" ] && fail "the output exists: $O"
W="$D/work.$(basename "$O" .md)"; mkdir "$W" || fail "the work folder exists: $W"
mkdir "$W/Q" "$W/B" || fail "mkdir"
: > "$W/H.tsv"; : > "$W/V.tsv"; : > "$W/A.tsv"
g() { git -C "$R" "$@"; }
val() { printf '%s\t%s\n' "$1" "$2" >> "$W/V.tsv"; }
commas() { printf '%s\n' "$1" | sed -e ':a' -e 's/^\([0-9][0-9]*\)\([0-9]\{3\}\)/\1,\2/' -e 'ta'; }
spec() { awk -v FS="$SEP" -v OFS='\t' 'NF > 0 && $0 !~ /^#/ { $1 = $1; print }' "$1"; }
sha() { shasum -a 256 < "$1" | cut -c1-64; }
short() { printf '%s…%s' "$(printf %s "$1" | cut -c1-8)" "$(printf %s "$1" | cut -c61-64)"; }

# --- the repository: 367f2dc or a later HEAD that only adds raws and changes RESULTS.md; no tracked change ---------
BASE0=$(g rev-parse 367f2dc) || fail "rev-parse 367f2dc"
head=$(g log --format=%H -1) || fail "git log"
[ "$(g log --format=%H | /usr/bin/grep -c -x "$BASE0")" = 1 ] || fail "367f2dc is not in HEAD's history"
if [ "$head" != "$BASE0" ]; then
  g diff --name-status "$BASE0" "$head" -- . ':!data/*/ckpt/**' ':!data/*/reports/**' ':!results/raw/*mf3*' \
    > "$W/since.txt" || fail "git diff"
  /usr/bin/grep -v -E $'^(M\tRESULTS\\.md|A\tresults/raw/[^/]+)$' "$W/since.txt" && fail "HEAD changes more than raws"
fi
[ -z "$(g status --porcelain | /usr/bin/grep -v '^??')" ] || fail "tracked changes"   # item 1's bare form
g ls-files -- . ':!data/*/ckpt/**' ':!data/*/reports/**' ':!results/raw/*mf3*' > "$W/tracked.txt" || fail "ls-files"
tracked() { P="$1" awk 'BEGIN { p = ENVIRON["P"] } $0 == p { f = 1 } END { exit !f }' "$W/tracked.txt"; }
val head "$(g log --format=%h -1)"
[ "$(g rev-parse 367f2dc:RESULTS.md)" = "$(g hash-object "$COPY")" ] || fail "the RESULTS.md copy is not 367f2dc's"
val r367_sha "$(sha "$COPY")"; val r367_lines "$(commas "$(wc -l < "$COPY" | tr -d ' ')")"
src() { case "$1" in @R367) printf '%s' "$COPY" ;; *) printf '%s' "$R/$1" ;; esac; }
srcok() { case "$1" in @R367) return 0 ;; *) tracked "$1" || pinned_ok "$1" ;; esac; }
: > "$W/pins.tsv"
pinned_ok() { P="$1" awk -F'\t' 'BEGIN { p = ENVIRON["P"] } $1 == p { f = 1 } END { exit !f }' "$W/pins.tsv"; }

# --- v0.1: HEAD's LOCK-s.md is 36b3992's, at its sha256 ---------------------------------------------------------------
[ "$(g rev-parse HEAD:LOCK-s.md)" = "$(g rev-parse 36b3992:LOCK-s.md)" ] || fail "HEAD's LOCK-s.md is not 36b3992's"
[ "$(g hash-object "$R/LOCK-s.md")" = "$(g rev-parse HEAD:LOCK-s.md)" ] || fail "LOCK-s.md is not HEAD's bytes"
[ "$(sha "$R/LOCK-s.md")" = "$V01_SHA" ] || fail "LOCK-s.md's sha256"
cp "$R/LOCK-s.md" "$W/v01.md" || fail "copy v0.1"

# --- hashes ------------------------------------------------------------------------------------------------------------
n=0
while IFS=$'\t' read -r id p pin; do
  [ -n "$id" ] && [ -n "$p" ] || fail "hashes.spec: a short line"
  [ -f "$R/$p" ] || fail "no file: $id"
  h=$(sha "$R/$p"); l=$(wc -l < "$R/$p" | tr -d ' ')
  if tracked "$p"; then
    [ "$(g hash-object "$R/$p")" = "$(g rev-parse "HEAD:$p")" ] || fail "not HEAD's bytes: $id"
    c=$(g log -1 --format=%h -- "$p") || fail "git log of $id"; [ -n "$c" ] || fail "no commit for $id"; c="\`$c\`"
    [ -z "$pin" ] || [ "$h" = "$pin" ] || fail "pinned $id differs"
  else
    [ -n "$pin" ] || fail "not tracked: $id"
    [ "$h" = "$pin" ] || fail "untracked $id is not its pin"
    printf '%s\t%s\n' "$p" "$h" >> "$W/pins.tsv"; c="untracked at this HEAD"
  fi
  printf '%s\t%s\t%s\t%s\t%s\n' "$id" "$h" "$(short "$h")" "$l" "$c" >> "$W/H.tsv"
  n=$((n + 1))
done < <(spec "$D/hashes.spec")
echo "hashes $n"
H() { awk -F'\t' -v k="$1" '$1 == k { print $2 }' "$W/H.tsv"; }
# v0.1's draft raw (v1.0 §11 (5)): v0.1's bytes, last touched by v0.1's own commit
[ "$(g rev-parse HEAD:results/raw/2026-12-07_s-lock-v0_1_draft-1.md)" = "$(g rev-parse 36b3992:LOCK-s.md)" ] \
  || fail "v0.1's draft raw is not v0.1's bytes"
[ "$(awk -F'\t' '$1 == "v01draft" { print $5 }' "$W/H.tsv")" = "\`$(g rev-parse --short=7 36b3992)\`" ] \
  || fail "v0.1's draft raw's last commit is not 36b3992"
P() { awk -F'\t' -v k="$1" '$1 == k { print $3 }' "$W/H.tsv"; }
# every document v1.0 cites is tracked at this HEAD (v1.0 §0's table; the seat's raw and the routing raw since the
# coordinating session's notes commit on the routing, 542ae06)
[ "$(awk -F'\t' '$5 == "untracked at this HEAD" { n++ } END { print n + 0 }' "$W/H.tsv")" = 0 ] \
  || fail "a document v1.0 cites is untracked at this HEAD"
val seat_state "the seat's raw of 2026-12-19 among them"

# --- quotes ------------------------------------------------------------------------------------------------------------
n=0
while IFS=$'\t' read -r id p from to s e; do
  [ -n "$e" ] || fail "quotes.spec: a short line at $id"
  srcok "$p" || fail "quote $id: not tracked"
  QF="$from" QT="$to" QS="$s" QE="$e" QO="$W/Q/$id" QA="$W/Q/$id.a" awk '
    BEGIN { F = ENVIRON["QF"] + 0; T = ENVIRON["QT"] + 0; s = ENVIRON["QS"]; e = ENVIRON["QE"]; n = 0; j = "" }
    NR >= F && NR <= T { x = $0; sub(/^[ \t]+/, "", x); sub(/[ \t]+$/, "", x)
      if (n > 0) j = j " "; n++; off[n] = length(j) + 1; ln[n] = NR; j = j x }
    END {
      if (n != T - F + 1 || n < 1) { print "RANGE"; exit 2 }
      i = index(j, s); if (i == 0) { print "NOSTART"; exit 3 }
      if (index(substr(j, i + 1), s) > 0) { print "DUPSTART"; exit 4 }
      if (e == "=") q = s
      else { k = index(substr(j, i + length(s)), e); if (k == 0) { print "NOEND"; exit 5 }
             q = substr(j, i, length(s) + k - 1 + length(e)) }
      last = i + length(q) - 1; a = 0; b = 0
      for (m = 1; m <= n; m++) { if (off[m] <= i) a = ln[m]; if (off[m] <= last) b = ln[m] }
      printf "%s", q > ENVIRON["QO"]; printf "%d\t%d\n", a, b > ENVIRON["QA"] }' "$(src "$p")" \
    || fail "quote $id: $(cat "$W/Q/$id" 2>/dev/null)"
  printf '%s\t%s\n' "$id" "$(cat "$W/Q/$id.a")" >> "$W/A.tsv"
  n=$((n + 1))
done < <(spec "$D/quotes.spec")
echo "quotes $n"

# --- blocks ------------------------------------------------------------------------------------------------------------
n=0
while IFS=$'\t' read -r id p from to pre; do
  [ -n "$pre" ] || fail "blocks.spec: a short line at $id"
  srcok "$p" || fail "block $id: not tracked"
  [ "$pre" = "-" ] && pre=""
  pre=${pre//_/ }
  PF=$pre awk -v F="$from" -v T="$to" 'BEGIN { pf = ENVIRON["PF"]; bp = pf; sub(/[ \t]+$/, "", bp) }
    NR >= F && NR <= T { c++; if ($0 == "") print bp; else print pf $0 }
    END { if (c != T - F + 1) exit 2 }' "$(src "$p")" > "$W/B/$id" || fail "block $id: range"
  printf '%s\t%s\t%s\n' "$id" "$from" "$to" >> "$W/A.tsv"
  n=$((n + 1))
done < <(spec "$D/blocks.spec")
echo "blocks $n"
[ -z "$(cut -f1 "$W/A.tsv" | sort | uniq -d)" ] || fail "an id names both a quote and a block, or twice"

# --- cites: each typed line number holds its string ---------------------------------------------------------------------
n=0
while IFS=$'\t' read -r p ln s; do
  srcok "$p" || fail "cite: not tracked: $p:$ln"
  CS="$s" awk -v L="$ln" 'NR == L { f = (index($0, ENVIRON["CS"]) > 0) } END { exit !f }' "$(src "$p")" \
    || fail "cite $p:$ln does not hold: $s"
  n=$((n + 1))
done < <(spec "$D/cites.spec")
echo "cites $n"
# every line citation typed in the template (outside fences, quotes and blocks), each range end apart, is a cite
ci=$(bash "$D/citeinv.sh" | tail -n 1)
case "$ci" in *"; uncovered 0") echo "$ci" ;; *) fail "a typed citation has no cite: $ci" ;; esac

# --- code line numbers: each string once in its file ------------------------------------------------------------------
DRV="$R/scripts/s_sessions.py"; SCH="$R/valence_core/s/schema.py"; RUN="$R/valence_core/s/runner.py"
lnof() {   # id, file, fixed string, [which: first] -> the line, the string held exactly once unless "first"
  local k; k=$(/usr/bin/grep -c -F -- "$3" "$2"); [ "$k" = 1 ] || [ "${4:-}" = first ] || fail "$1: $k lines hold it"
  [ "$k" -ge 1 ] || fail "$1: no line holds it"
  val "$1" "$(/usr/bin/grep -n -F -- "$3" "$2" | head -n 1 | cut -d: -f1)"; }
V() { awk -F'\t' -v k="$1" '$1 == k { print $2 }' "$W/V.tsv"; }
lnof ln_col_a "$DRV" 'def cap_of_lock(lock: bytes, lock_sha256: str) -> int:'
lnof ln_col_b "$DRV" '    return int(m.group(1))'
lnof ln_col_call "$DRV" 'cap = cap_of_lock(lock, lsha)'
lnof ln_gtcap "$DRV" 'GTIME_CAP_MS = 28_800_000'
lnof ln_gtkeys "$DRV" 'GTIME_KEYS = {'
lnof ln_gtdraws "$DRV" 'GTIME_DRAWS: dict | None = {'
lnof ln_pf_a "$DRV" "#: D1's map: each campaign arm timed as the form it shares"
lnof ln_pf_b "$DRV" '    "G-VER (s) and the copy-back.")'
lnof ln_d5d "$DRV" '``d5d08fa``'
lnof ln_pod "$DRV" 'CHARACTERIZED_POD = "'
lnof ln_bid "$DRV" 'BACKEND_IDENTIFIER = "'
lnof ln_wsha "$DRV" 'WEIGHTS_SHA256 = "'
lnof ln_cid "$DRV" 'CHARACTERIZED_IDENTIFIER = "'
lnof ln_ids "$DRV" 'IDS_MANIFEST_SHA256 = "'
lnof ln_alp_a "$DRV" 'def assert_lock_pins(ident: dict) -> None:'
lnof ln_alp_b "$DRV" "raise SystemExit(\"the identity's directions are not the lock's 25 sha16s"
lnof ln_fid "$DRV" 'FID_SAMPLE = {"main": ['
lnof ln_dir "$DRV" 'DIRECTIONS_SHA16 = {'
lnof ln_tiny "$DRV" 'TINY_BOUND = 1e-4'
lnof ln_tc_a "$DRV" 'def tiny_compare(x, y) -> dict:'
lnof ln_tc_b "$DRV" '    return {"equal": dev <= TINY_BOUND, "max_abs_dev": dev}'
lnof ln_names "$DRV" 'if lock_form == "v1.0" and not all(lock_names(lock.decode("utf-8"), s) for s in (pkg, csha, _sha256(drv))):'
lnof ln_lock_a "$DRV" '    lock = env.committed(LOCK_REL)'
lnof ln_lock_b "$DRV" '    lsha = _sha256(lock)'
lnof ln_v01ref "$DRV" '        if lsha != LOCK_V01_SHA256:'
lnof ln_campprep "$DRV" 'ctx = box_prepare(env, "campaign", "v1.0")'
lnof ln_campgver "$DRV" 'CAMPAIGN G-VER-STOP: no read launched'
lnof ln_prep_gver "$DRV" 'ctx = box_prepare(env, "G-VER (s)", "v0.1")'
lnof ln_prep_site "$DRV" "box_prepare(env, \"site (PI-2's box half)\", \"v0.1\")"
lnof ln_prep_site2 "$DRV" 'box_prepare(env, "site, its second process", "v0.1")'
lnof ln_prep_time "$DRV" 'ctx = box_prepare(env, "time", "v0.1")' first   # the gtime command's; the self-test's is later
[ "$(sed -n "$(( $(V ln_prep_time) - 1 ))p" "$DRV")" = '        after, site = check_site_end(site_dir)' ] \
  || fail "the first time preparation is not the gtime command's"
lnof ln_sch_v3 "$SCH" 'IDENTITY_SCHEMA = "s-identity-v3"'
lnof ln_sch_keys "$SCH" '"closure_sha256", "lock_sha256", "weights_sha256", "backend_identifier", "pod_id", "cap_ms")'
lnof ln_run_cap "$RUN" 'self.cap_ms = inp.identity["cap_ms"]'
lnof ln_run_rep "$RUN" '"cap": {"cap_ms": self.cap_ms, "used_ms": self.used_ms,'
lnof ln_q3a "$DRV" "chk(\"box: Q3 -- G-TIME-s's cap, the BUILD's constant 28,800,000, is the figure the lock's entry records\","
lnof ln_q3b "$DRV" 'GTIME_CAP_MS == 28_800_000 == gtime_cap_of_entry((REPO / "RESULTS.md").read_text(encoding="utf-8")))'
[ "$(( $(V ln_q3b) - $(V ln_q3a) ))" = 1 ] || fail "the Q3 case's two lines"
lnof ln_bp "$DRV" 'def box_prepare(env: BoxEnv, stage: str, lock_form: str) -> dict:'
[ "$(/usr/bin/grep -c -E 'box_prepare\(env, "[^"]+", "v(0\.1|1\.0)"\)' "$DRV")" = 6 ] || fail "box_prepare's callers with env"
[ "$(V ln_col_b)" -gt "$(V ln_col_a)" ] && [ "$(( $(V ln_col_b) - $(V ln_col_a) ))" -lt 25 ] || fail "cap_of_lock's span"
[ "$(sed -n '122p;138p' "$DRV" | tr '\n' '|')" = "$(sed -n "$(V ln_col_a)p;$(V ln_col_b)p" "$DRV" | tr '\n' '|')" ] \
  || fail "the caplock block is not cap_of_lock"
[ "$(V ln_pf_a)" = 556 ] && [ "$(V ln_pf_b)" = 574 ] || fail "the formula block's lines moved"
[ "$(V ln_tiny)" = 527 ] || fail "the tiny block's lines moved"
[ "$(sed -n "$(V ln_tiny)p" "$DRV")" = 'TINY_BOUND = 1e-4' ] || fail "TINY_BOUND's value"
# the campaign's own G-VER (s) (v1.0 §12; the values-check's item 57): the check, its print, the STOP's exit; the
# docstring's two lines
lnof ln_cg_a "$DRV" 'g = env.check_gver(ctx["plans"], ctx["seg"], decoder(env.load_tokenizer(ctx["weights"]["path"])))'
lnof ln_cg_b "$DRV" 'return CAMP_EXITS["G-VER-STOP"]'
lnof ln_cg_doc "$DRV" "weights folder's non-shard files at the manifest's sha256s; G-VER (s) before any read, not of record (n's GV7: a"
lnof ln_cg_doc2 "$DRV" '    STOP launches no read); the load; the stage over the run order (N1 and the cap in the runner), its lines through'
[ "$(( $(V ln_cg_b) - $(V ln_cg_a) ))" = 6 ] && [ "$(( $(V ln_cg_b) - $(V ln_campgver) ))" = 1 ] \
  && [ "$(( $(V ln_cg_doc2) - $(V ln_cg_doc) ))" = 1 ] && [ "$(V ln_cg_doc)" -lt "$(V ln_campprep)" ] \
  && [ "$(( $(V ln_campprep) - $(V ln_cg_doc) ))" -lt 15 ] && [ "$(V ln_cg_a)" -gt "$(V ln_campprep)" ] \
  && [ "$(( $(V ln_cg_a) - $(V ln_campprep) ))" -lt 20 ] || fail "the campaign's G-VER (s) lines"
/usr/bin/grep -q -F 'say(f"G-VER (s) before any read (not of record): ' <(sed -n "$(( $(V ln_cg_a) + 3 ))p" "$DRV") \
  || fail "the campaign's G-VER (s) print"
# the runner's __init__ (v1.0 §1, §10; observation 2): the stand-in refusal, N1's check, the one assignment
lnof ln_run_init "$RUN" 'def __init__(self, inp: StageInputs) -> None:'
lnof ln_run_sti_a "$RUN" 'if inp.identity["stage"] in schema.PINNED_STAGES and ('
lnof ln_run_sti "$RUN" 'or inp.identity["cap_ms"] == schema.STANDIN_CAP_MS):'
lnof ln_run_sti_b "$RUN" "\"pin and its cap the lock's\")"
lnof ln_run_n1_a "$RUN" 'if not m_resume.same_json(dict(inp.identity), dict(inp.store.identity)):'
lnof ln_run_n1_b "$RUN" "raise RecordStop(\"the runner's identity is not the store's (N1)"
# check_identity and the known answer (v1.0 §10's v01:284–286 item; values-check 2's item 23)
lnof ln_run_ci "$RUN" 'schema.check_identity(inp.identity)'
lnof ln_run_ka_a "$RUN" 'bad = stream_known_answer()'
lnof ln_run_ka_b "$RUN" 'raise RecordStop("; ".join(bad))'
r0=$(V ln_run_init)
[ "$(V ln_run_sti_a)" = $((r0 + 2)) ] && [ "$(V ln_run_sti)" = $((r0 + 4)) ] && [ "$(V ln_run_sti_b)" = $((r0 + 6)) ] \
  && [ "$(V ln_run_n1_a)" = $((r0 + 7)) ] && [ "$(V ln_run_n1_b)" = $((r0 + 8)) ] && [ "$(V ln_run_cap)" = $((r0 + 14)) ] \
  && [ "$(V ln_run_ci)" = $((r0 + 1)) ] && [ "$(V ln_run_ka_a)" = $((r0 + 9)) ] && [ "$(V ln_run_ka_b)" = $((r0 + 11)) ] \
  || fail "the runner's __init__ lines"
[ "$(sed -n "$(( r0 + 10 ))p" "$RUN")" = '        if bad:' ] || fail "the known answer's three lines"
[ "$(/usr/bin/grep -n -F '["cap_ms"]' "$RUN" | cut -d: -f1 | tr '\n' ' ')" = "$(V ln_run_sti) $(V ln_run_cap) " ] \
  || fail "the runner reads the identity's cap_ms at a line v1.0 §1 does not name"
# the identity's keys and what a stage of record must hold (v1.0 §10), and the self-test identity's docstring
lnof ln_sch_id_a "$SCH" '# --- the stage identity ---'
lnof ln_pin_a "$SCH" 'if ident["stage"] in PINNED_STAGES:'
lnof ln_pin_b "$SCH" "_fail(where, \"the fidelity sample is not K18's draw\")"
lnof ln_loop_a "$SCH" 'for k in ("ids_manifest_sha256", "package_sha256", "closure_sha256", "lock_sha256", "backend_identifier",'
lnof ln_pin_loop "$SCH" '"pod_id", "weights_sha256", "cap_ms"):'
lnof ln_loop_b "$SCH" '_fail(where, f"{k} is not set at a stage of record")'
lnof ln_sch_doc "$SCH" "\"\"\"SELFTEST-ONLY shapes: the real identity is built from the lock's pins by the driver."
[ "$(( $(V ln_sch_keys) - $(V ln_sch_id_a) ))" = 9 ] && [ "$(( $(V ln_pin_b) - $(V ln_pin_a) ))" = 13 ] \
  && [ "$(( $(V ln_pin_loop) - $(V ln_loop_a) ))" = 1 ] && [ "$(( $(V ln_loop_b) - $(V ln_loop_a) ))" = 3 ] \
  && [ "$(V ln_loop_a)" -gt "$(V ln_pin_a)" ] && [ "$(V ln_loop_b)" -lt "$(V ln_pin_b)" ] || fail "the identity's lines"
# the box's four commands in the driver's docstring (v1.0 §10)
lnof ln_cmds_a "$DRV" "The box's commands (§8 steps 8-11; the seat's raw of 2026-12-11), on the characterized box only, each refusing before"
lnof ln_cmds_b "$DRV" 'COMPLETE, 3 PAUSE, 5 CAP, 6 a G-VER (s) STOP; 4 a stop after its preparation.'
[ "$(sed -n "$(V ln_cmds_a),$(V ln_cmds_b)p" "$DRV" | /usr/bin/grep -c -E '^  (site|gtime|gver|campaign) ')" = 4 ] \
  && [ "$(( $(V ln_cmds_b) - $(V ln_cmds_a) ))" -lt 25 ] || fail "the box's four commands"

# --- the records: gver.json, the report, the summary ------------------------------------------------------------------
GV="$R/results/raw/2026-12-17_s-s8-chain-v1_gver-gver.json"
GR="$R/results/raw/2026-12-17_s-s8-chain-v1_gtime-gtime_report.json"
GS="$R/results/raw/2026-12-17_s-s8-chain-v1_gtime-gtime_summary.json"
[ "$(jq -r '"\(.status) \(.of_record) \(.schema)"' "$GV")" = "PASS true s-gver-v1" ] || fail "gver.json's status"
pin() { jq -r ".pins.$1" "$GV"; }
pod=$(pin pod_id); bid=$(pin backend_identifier); wsha=$(pin weights_sha256); cid=$(pin characterization_identifier)
pkg=$(pin package_sha256); clo=$(pin closure_sha256)
val pod "$pod"; val bid "$bid"; val wsha "$wsha"; val cid "$cid"; val pkg "$pkg"; val clo "$clo"
[ "$(pin driver_sha256)" = "$(H drv)" ] || fail "gver.json's driver vs HEAD's"
[ "$(pin ids_manifest_sha256)" = "$(H ids)" ] || fail "gver.json's ids manifest vs HEAD's"
[ "$(pin lock_sha256)" = "$V01_SHA" ] || fail "gver.json's lock_sha256 is not v0.1's"
[ "$(H anl)" = "$ANL_SHA" ] || fail "the analyzer is not v0.1's a3708492"
for x in "CHARACTERIZED_POD|$pod" "BACKEND_IDENTIFIER|$bid" "WEIGHTS_SHA256|$wsha" "IDS_MANIFEST_SHA256|$(H ids)" \
  "LOCK_V01_SHA256|$V01_SHA"; do
  [ "$(/usr/bin/grep -c -x "${x%%|*} = \"${x#*|}\"" "$DRV")" = 1 ] || fail "the driver's ${x%%|*}"
done
[ "$(/usr/bin/grep -c -E "^CHARACTERIZED_IDENTIFIER = \"$cid\"( |\$)" "$DRV")" = 1 ] || fail "CHARACTERIZED_IDENTIFIER"
idj() { jq -r ".identity.$1" "$GR"; }
[ "$(idj schema)" = s-identity-v3 ] && [ "$(idj stage)" = time ] || fail "the report's identity form"
[ "$(idj cap_ms)" = "$CAP" ] && [ "$(idj lock_sha256)" = "$V01_SHA" ] || fail "the report's identity cap or lock"
[ "$(idj package_sha256)" = "$pkg" ] && [ "$(idj closure_sha256)" = "$clo" ] || fail "the report's package"
for k in pod_id backend_identifier weights_sha256; do [ "$(idj $k)" = "$(pin $k)" ] || fail "the report's $k"; done
val gt_schema "$(idj schema)"
[ "$(jq -r '"\(.cap.cap_ms) \(.cap.hit) \(.end_state)"' "$GR")" = "$CAP false COMPLETE" ] || fail "the report's cap"
[ "$(jq -r '"\(.cap.cap_ms) \(.cap.hit) \(.cap.used_ms) \(.end_state)"' "$GS")" \
  = "$CAP false $(jq -r '.cap.used_ms' "$GR") COMPLETE" ] || fail "the summary's cap"
val gt_cap_commas "$(commas "$CAP")"; val gt_used_commas "$(commas "$(jq -r '.cap.used_ms' "$GR")")"
val gt_hit "$(jq -r '.cap.hit' "$GR")"; val gt_end "$(jq -r '.end_state' "$GR")"
[ "$(sed -n "$(V ln_gtcap)p" "$DRV")" = "GTIME_CAP_MS = 28_800_000" ] || fail "GTIME_CAP_MS"
# the campaign's cap: the seat's item 4's line, the PI's figure under "Route as given"
SEATF="$R/results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md"
/usr/bin/grep -q -F "4. **The cap:** \`cap_ms: $CAP\`" <(sed -n '107p' "$SEATF") || fail "sit:107's cap line"
val cap "$CAP"; val cap_commas "$(commas "$CAP")"; val cap_h "$(awk -v c="$CAP" 'BEGIN { printf "%g", c / 3600000 }')"

# D1's keys and draws: the summary's equal the driver's
dk=$(sed -n "$(V ln_gtkeys)p" "$DRV" | sed 's/^GTIME_KEYS = //; s/ //g')
[ "$dk" = "$(jq -c '.keys' "$GS")" ] || fail "GTIME_KEYS vs the summary's keys"
dd=$(sed -n "$(V ln_gtdraws),$(( $(V ln_gtdraws) + 1 ))p" "$DRV" | tr -d '\n' | sed 's/^GTIME_DRAWS: dict | None = //; s/ //g')
[ "$dd" = "$(jq -c '.draws' "$GS")" ] || fail "GTIME_DRAWS vs the summary's draws"
{ echo "| form | key | the six units drawn, in draw order (session index) |"; echo "|---|---|---|"
  jq -r '.keys | keys[]' "$GS" | while read -r f; do
    printf '| %s | `%s` | %s |\n' "$f" "$(jq -r --arg f "$f" '.keys[$f]' "$GS")" \
      "$(jq -r --arg f "$f" '.draws[$f] | map(tostring) | join(", ")' "$GS")"; done; } > "$W/B/draws"

# own_X per form, from measured.arms
jq -r '.measured.arms | to_entries[] | [.key, .value.sessions, .value.records, .value.duration_ms,
  .value.duration_ms_fresh, .value.fresh_records] | @tsv' "$GS" > "$W/arms.tsv"
[ "$(cut -f1 "$W/arms.tsv" | tr '\n' ' ')" = "A B C D " ] || fail "measured arms"
awk -F'\t' 'function c(x, s) { s = sprintf("%d", x); while (s ~ /[0-9][0-9][0-9][0-9]/) sub(/[0-9][0-9][0-9]([,.]|$)/, ",&", s)
    return s }
  BEGIN { print "| form | sessions | records | duration_ms | of it, fresh re-computations | own_X, ms a session |"
          print "|---|---:|---:|---:|---:|---:|" }
  { own = ($4 - $5) / $2; s = sprintf("%.1f", own); i = index(s, ".")
    printf "| %s | %d | %d | %s | %s (%d records) | %s |\n", $1, $2, $3, c($4), c($5), $6,
      c(substr(s, 1, i - 1) + 0) substr(s, i) }' "$W/arms.tsv" > "$W/B/ownx" || fail "own_X"
awk -F'\t' '{ printf "%s\t%.17g\n", $1, ($4 - $5) / $2 }' "$W/arms.tsv" > "$W/own.tsv"

# the projection's table, and its recomputation by the formula
jq -r '.projection.by_arm | to_entries[] | [.key, .value.timed_as, .value.sessions, .value.sampled_sessions,
  .value.records, .value.capture_rows, .value.checks, .value.duration_ms, .value.wall_ms] | @tsv' "$GS" > "$W/proj.tsv"
[ "$(cut -f1 "$W/proj.tsv" | tr '\n' ' ')" = "A B C Cs D Ds P_A P_B R_A R_B " ] || fail "projection arms"
jq -r '.projection.total | [.sessions, .sampled_sessions, .records, .capture_rows, .checks, .duration_ms, .wall_ms]
  | @tsv' "$GS" > "$W/total.tsv"
awk -F'\t' '{ for (i = 3; i <= 9; i++) s[i] += $i } END { printf "%d\t%d\t%d\t%d\t%d\t%d\t%d\n", s[3], s[4], s[5],
  s[6], s[7], s[8], s[9] }' "$W/proj.tsv" | cmp -s - "$W/total.tsv" || fail "the projection's total is not its sum"
rho=$(jq -r '.projection.rho' "$GS"); h=$(jq -r '.projection.h_ms_per_record' "$GS")
aw=$(jq -r '.projection.append_ms.with_capture' "$GS"); ao=$(jq -r '.projection.append_ms.without_capture' "$GS")
[ "$(jq -r '.fresh_apart.rho' "$GS")" = "$rho" ] || fail "the two rhos"
maxd=$(awk -F'\t' -v rho="$rho" -v h="$h" -v aw="$aw" -v ao="$ao" -v OWN="$W/own.tsv" '
  BEGIN { while ((getline l < OWN) > 0) { split(l, f, "\t"); own[f[1]] = f[2] } }
  { x = $2; q = (x == "B") ? 8 / 9 : 1; d = $3 * own[x] + $4 * own[x] * q * rho
    a = ($1 == "A" || $1 == "R_A") ? aw : ao; w = d + $3 * 9 * a + $5 * h
    e1 = d - $8; if (e1 < 0) e1 = -e1; e2 = w - $9; if (e2 < 0) e2 = -e2
    if (e1 > m) m = e1; if (e2 > m) m = e2 }
  END { printf "%.2f", m }' "$W/proj.tsv")
awk -v m="$maxd" 'BEGIN { exit !(m < 1) }' || fail "the projection does not recompute: max difference $maxd"
val proj_maxdiff "$maxd"
awk -F'\t' 'function c(x, s) { s = sprintf("%d", x); while (s ~ /[0-9][0-9][0-9][0-9]/) sub(/[0-9][0-9][0-9]([,.]|$)/, ",&", s)
    return s }
  BEGIN { print "| arm | timed as | sessions | sampled | records | capture rows | checks | duration_ms | wall_ms |"
          print "|---|---|---:|---:|---:|---:|---:|---:|---:|" }
  FILENAME ~ /proj/ { printf "| %s | %s | %s | %s | %s | %s | %s | %s | %s |\n", $1, $2, c($3), c($4), c($5), c($6), c($7),
    c($8), c($9) }
  FILENAME ~ /total/ { printf "| **total** | | %s | %s | %s | %s | %s | %s | %s |\n", c($1), c($2), c($3), c($4), c($5),
    c($6), c($7) }' "$W/proj.tsv" "$W/total.tsv" > "$W/B/proj" || fail "the projection's table"
td=$(cut -f6 "$W/total.tsv"); tw=$(cut -f7 "$W/total.tsv")
val proj_dur_commas "$(commas "$td")"; val proj_wall_commas "$(commas "$tw")"
val proj_dur_h "$(awk -v x="$td" 'BEGIN { printf "%.2f", x / 3600000 }')"
val proj_wall_h "$(awk -v x="$tw" 'BEGIN { printf "%.2f", x / 3600000 }')"
val proj_pct "$(awk -v x="$td" -v c="$CAP" 'BEGIN { printf "%.1f", 100 * x / c }')"
val cap_ratio "$(awk -v x="$td" -v c="$CAP" 'BEGIN { printf "%.3f", c / x }')"
val rho "$rho"; val h "$h"; val h3 "$(awk -v x="$h" 'BEGIN { printf "%.3f", x }')"
val a_with "$(awk -v x="$aw" 'BEGIN { printf "%.1f", x }' | sed -e ':a' -e 's/^\([0-9][0-9]*\)\([0-9]\{3\}\)/\1,\2/' -e 'ta')"
val a_without "$(awk -v x="$ao" 'BEGIN { printf "%.2f", x }')"
val a_with_calls "$(jq -r '.measured.appends.with_capture.calls' "$GS")"
val a_with_ms "$(commas "$(jq -r '.measured.appends.with_capture.ms | floor' "$GS")")"
val a_without_calls "$(jq -r '.measured.appends.without_capture.calls' "$GS")"
val a_without_ms "$(commas "$(jq -r '.measured.appends.without_capture.ms | floor' "$GS")")"
val ensure "$(commas "$(jq -r '.ensure_ms' "$GS")")"; val ensure_proj "$(commas "$(jq -r '.ensure_projected_ms' "$GS")")"
val replay "$(commas "$(jq -r '.replay.ms' "$GS")")"; val replay_rec "$(commas "$(jq -r '.replay.records' "$GS")")"
val replay_proj "$(commas "$(jq -r '.replay.projected_ms' "$GS")")"
val arr_files "$(jq -r '.arrays.files' "$GS")"; val arr_nominal "$(commas "$(jq -r '.arrays.nominal_bytes' "$GS")")"
val arr_disk "$(commas "$(jq -r '.arrays.on_disk_bytes' "$GS")")"
val camp_nominal "$(commas "$(jq -r '.campaign_arrays_nominal_bytes' "$GS")")"
val vol_free "$(commas "$(jq -r '.volume_free_bytes' "$GS")")"
val fp_read "$(jq -r '.fresh_apart.read_index' "$GS")"; val fp_unit "$(jq -r '.fresh_apart.unit_id' "$GS")"
val fp_fresh "$(jq -r '.fresh_apart.fresh_ms' "$GS")"; val fp_own "$(jq -r '.fresh_apart.own_ms' "$GS")"
# the formula: the summary's five strings are the driver's tuple, rebuilt from its literal lines
[ "$(sed -n "$(( $(V ln_pf_a) + 3 )),$(V ln_pf_b)p" "$DRV" | /usr/bin/grep -c -F '\')" = 0 ] || fail "an escape in the formula"
sed -n "$(( $(V ln_pf_a) + 4 )),$(V ln_pf_b)p" "$DRV" | awk '{ s = $0; sub(/^ +/, "", s); e = 0
    if (s ~ /",$/) { e = 1; sub(/",$/, "", s) } else if (s ~ /"\)$/) { e = 1; sub(/"\)$/, "", s) } else sub(/"$/, "", s)
    sub(/^"/, "", s); cur = cur s; if (e) { print cur; cur = "" } }' > "$W/formula_drv.txt"
jq -r '.projection.formula[]' "$GS" > "$W/formula_sum.txt"
[ "$(wc -l < "$W/formula_sum.txt" | tr -d ' ')" = 5 ] && cmp -s "$W/formula_drv.txt" "$W/formula_sum.txt" \
  || fail "the summary's formula is not the driver's tuple"
[ "$(sed -n "$(( $(V ln_pf_a) + 3 ))p" "$DRV")" = 'PROJECTION_FORMULA = (' ] || fail "PROJECTION_FORMULA's line"

# --- the package, its closure, the set -----------------------------------------------------------------------------------
pk=$(bash "$(dirname "$D")/lock/derive/package.sh") || fail "package.sh"
[ "$pk" = "$pkg" ] || fail "the package's derivation $pk is not gver.json's"
HL="$R/results/raw/2026-12-17_s-s8-chain-v1_hashes.log"
[ "$(sed -n '1p' "$HL")" = "$pkg package valence_core/s" ] || fail "hashes.log's line 1"
sed -n '2,12p' "$HL" > "$W/clo11.txt"; sed -n '825,835p' "$W/v01.md" > "$W/clo11_v01.txt"
cmp -s "$W/clo11.txt" "$W/clo11_v01.txt" || fail "the closure's lines are not v0.1's"
[ "$(sha "$W/clo11.txt")" = "$clo" ] || fail "the closure's sha256 is not its eleven lines'"
[ "$(sed -n '13p' "$HL" | cut -d' ' -f1)" = "$clo" ] && [ "$(wc -l < "$HL" | tr -d ' ')" = 13 ] || fail "hashes.log's line 13"
m=0
while read -r h0 p0; do
  tracked "$p0" || fail "a closure path is not tracked"
  [ "$(sha "$R/$p0")" = "$h0" ] || fail "closure line $((m + 1)) differs at HEAD"; m=$((m + 1))
done < "$W/clo11.txt"
[ "$m" = 11 ] || fail "closure lines $m"
MAN="$R/results/raw/2026-12-13_s-s8-set-v1_chain_manifest_v1.txt"
{ g ls-files valence_core/s | /usr/bin/grep -E '^valence_core/s/[^/]+\.py$'; echo scripts/s_sessions.py; } > "$W/pkgfiles.txt"
[ "$(wc -l < "$W/pkgfiles.txt" | tr -d ' ')" = 12 ] || fail "the package's files"
while read -r p0; do printf '%s  %s\n' "$(sha "$R/$p0")" "$p0"; done < "$W/pkgfiles.txt" > "$W/B/pkgman"
while read -r l0; do
  LL="$l0" awk 'BEGIN { l = ENVIRON["LL"] } $0 == l { f = 1 } END { exit !f }' "$MAN" || fail "a package line is not the set's"
done < "$W/B/pkgman"
[ "$(awk '{ print $2 }' "$W/B/pkgman" | /usr/bin/grep -c -E '^valence_core/s/(runner|schema|selftest)\.py$|^scripts/s_sessions\.py$')" = 4 ] \
  || fail "the four"
sed -n '806,817p' "$W/v01.md" | sed 's|  \./|  |' > "$W/man_v01.txt"
[ "$(sort "$W/man_v01.txt" | comm -13 - <(sort "$W/B/pkgman") | awk '{ print $2 }' | sort | tr '\n' ' ')" \
  = "scripts/s_sessions.py valence_core/s/runner.py valence_core/s/schema.py valence_core/s/selftest.py " ] \
  || fail "the changed files since v0.1 are not the four"
W3R="$R/results/raw/2026-12-13_s-step8-w3_report.md"
/usr/bin/grep -n -E '^[0-9a-f]{64}  set/' "$W3R" | cut -d: -f1 > "$W/seal_lines.txt"
[ "$(wc -l < "$W/seal_lines.txt" | tr -d ' ')" = 7 ] || fail "the seal's set lines"
val seal_a "$(head -n 1 "$W/seal_lines.txt")"; val seal_b "$(tail -n 1 "$W/seal_lines.txt")"
[ "$(( $(V seal_b) - $(V seal_a) ))" = 6 ] || fail "the seal's lines are not contiguous"
ss=$(sed -n "$(( $(V seal_a) - 1 ))p" "$W3R" | sed 's/:$//'); [[ "$ss" =~ ^[0-9a-f]{64}$ ]] || fail "the seal's sha256"
val seal_sha "$(short "$ss")"; val seal_shaline "$(( $(V seal_a) - 1 ))"
# the seal whole (the values-check's item 74): the run of sha256 lines from the set's first, hashing to its sha256,
# its count the one the report's line above the sha256 states
/usr/bin/grep -n -E '^[0-9a-f]{64}  [^ ]+$' "$W3R" | cut -d: -f1 > "$W/seal_all.txt"
se=$(awk -v a="$(V seal_a)" '$1 == a + k { e = $1; k++ } END { print e + 0 }' "$W/seal_all.txt")
[ "$se" -gt "$(V seal_b)" ] || fail "the seal's end"
val seal_end "$se"; val seal_n "$(( se - $(V seal_a) + 1 ))"
[ "$(sed -n "$(V seal_a),${se}p" "$W3R" | shasum -a 256 | cut -c1-64)" = "$ss" ] || fail "the seal's lines are not its sha256"
/usr/bin/grep -q -F "whole ($(V seal_n) lines," <(sed -n "$(( $(V seal_a) - 2 ))p" "$W3R") || fail "the seal's stated count"
while read -r h0 p0; do
  f0="$R/results/raw/2026-12-13_s-s8-set-v1_${p0#set/}"; [ "$(sha "$f0")" = "$h0" ] || fail "a set file is not its seal line"
done < <(sed -n "$(V seal_a),$(V seal_b)p" "$W3R")
echo "records, package, closure, set: equal"

# --- v0.1's anchors into the four files step 8 changed (v1.0 §10; the values-check's observation 6): anchors2.sh's
# comparison at 87e8bcd, the HEAD v0.1 declares its anchors at (v01:95) --------------------------------------------------
[ "$(sed -n '95p' "$W/v01.md")" = '  - Anchors are at HEAD `87e8bcd`; `path:N` is line N of that file there.' ] || fail "v01:95"
[ -z "$(g diff --name-only 87e8bcd 36b3992 -- valence_core/s/schema.py valence_core/s/runner.py valence_core/s/selftest.py \
  scripts/s_sessions.py)" ] || fail "the four files changed between 87e8bcd and 36b3992"
bash "$D/vc/anchors2.sh" "$W/anc" > "$W/anchors.txt" || fail "anchors2.sh: $(tail -n 1 "$W/anchors.txt")"
cl=$(tail -n 1 "$W/anchors.txt")
[[ "$cl" =~ ^ANCHORS\ ([0-9]+):\ EQUAL\ ([0-9]+),\ MOVED\ ([0-9]+),\ CHANGED\ ([0-9]+)$ ]] || fail "anchors2's count line"
val anc_total "${BASH_REMATCH[1]}"; val anc_equal "${BASH_REMATCH[2]}"; val anc_moved "${BASH_REMATCH[3]}"
val anc_changed "${BASH_REMATCH[4]}"
sed '$d' "$W/anchors.txt" > "$W/anc.txt"
[ "$(wc -l < "$W/anc.txt" | tr -d ' ')" = "$(V anc_total)" ] || fail "anchors2's lines"
[ "$(( $(V anc_equal) + $(V anc_moved) + $(V anc_changed) ))" = "$(V anc_total)" ] || fail "anchors2's counts"
awk '$3 == "MOVED" && NF != 4 { bad = 1 } END { exit bad }' "$W/anc.txt" || fail "an anchor moved to two places"
chg=$(awk '$3 == "CHANGED" { sub(/^v01:/, "", $1); print $1 }' "$W/anc.txt" | sort -n -u | tr '\n' ' ')
[ "$chg" = "661 686 699 726 744 1203 1208 1253 1265 1271 " ] || fail "the changed anchors are not v1.0 §10's items': $chg"
val anc_changed_list "$(printf '%s\n' "$chg" | awk '{ s = "v01:" $1; for (i = 2; i < NF; i++) s = s ", :" $i
  if (NF > 1) s = s " and :" $NF; print s }')"
awk '$3 == "MOVED" { k = $2; split(k, a, ":"); f = a[1]; split(a[2], b, "–"); l = $1; sub(/^v01:/, "", l)
    o = (f == "schema.py") ? 1 : (f == "runner.py") ? 2 : (f == "selftest.py") ? 3 : 4
    if (k in T) { if (T[k] != $4) { print "TWO PLACES " k > "/dev/stderr"; bad = 1 }; L[k] = L[k] ", :" l }
    else { T[k] = $4; L[k] = "v01:" l; O[k] = o; S[k] = b[1] + 0; K[++n] = k } }
  END { for (i = 1; i <= n; i++) { k = K[i]; w = (index(T[k], "–") > 0) ? "lines" : "line"
          printf "%d\t%d\t  - %s at `87e8bcd` (%s): at this HEAD, %s %s\n", O[k], S[k], k, L[k], w, T[k] }
        exit bad }' "$W/anc.txt" > "$W/anc_list.tsv" || fail "the moved list"
sort -t "$(printf '\t')" -k1,1n -k2,2n "$W/anc_list.tsv" | cut -f3 > "$W/B/anc_list"
[ -s "$W/B/anc_list" ] || fail "the moved list is empty"
echo "anchors: $(V anc_total) (equal $(V anc_equal), moved $(V anc_moved) as $(wc -l < "$W/B/anc_list" | tr -d ' ') ranges, changed $(V anc_changed))"

val pkg_short "$(short "$pkg")"
# the counts the part states, over the template and v0.1 (no token line but the cap line begins cap_ms); re-checked on
# the assembled file below
val capcount "$(cat "$T" "$W/v01.md" | awk '{ s = $0; sub(/^[ \t]+/, "", s); if (index(s, "cap_ms") == 1) n++ } END { print n + 0 }')"
val lockcount "$(cat "$T" "$W/v01.md" | awk '{ s = $0; sub(/^[ \t]+/, "", s); sub(/[ \t]+$/, "", s); if (s == "lock: LOCK-s v1.0") n++ } END { print n + 0 }')"

# --- substitute --------------------------------------------------------------------------------------------------------
GW=$W awk '
  BEGIN { W = ENVIRON["GW"]
    while ((getline l < (W "/H.tsv")) > 0) { split(l, f, "\t"); H[f[1]] = f[2]; HS[f[1]] = f[3]; HL[f[1]] = f[4]
      HC[f[1]] = f[5] }
    while ((getline l < (W "/V.tsv")) > 0) { p = index(l, "\t"); V[substr(l, 1, p - 1)] = substr(l, p + 1) }
    while ((getline l < (W "/A.tsv")) > 0) { split(l, f, "\t"); A[f[1]] = (f[2] == f[3]) ? f[2] : f[2] "\342\200\223" f[3] } }
  /^ *[{][{]B:[A-Za-z0-9_.-]+[}][}] *$/ { id = $0; sub(/^ *[{][{]B:/, "", id); sub(/[}][}] *$/, "", id)
    fn = W "/B/" id; c = 0; while ((getline l < fn) > 0) { print l; c++ }; close(fn)
    if (c == 0) { print "GEN FAIL: block " id " at line " NR > "/dev/stderr"; bad = 1 }; next }
  { line = $0; out = ""
    while ((p = index(line, "{{")) > 0) {
      q = index(substr(line, p), "}}"); if (q == 0) break
      tok = substr(line, p + 2, q - 3); c2 = index(tok, ":"); t = substr(tok, 1, c2 - 1); id = substr(tok, c2 + 1)
      val = ""; ok = 1
      if (t == "H") { if (id in H) val = H[id]; else ok = 0 }
      else if (t == "h") { if (id in H) val = HS[id]; else ok = 0 }
      else if (t == "L") { if (id in H) val = HL[id]; else ok = 0 }
      else if (t == "C") { if (id in H) val = HC[id]; else ok = 0 }
      else if (t == "V") { if (id in V) val = V[id]; else ok = 0 }
      else if (t == "A") { if (id in A) val = A[id]; else ok = 0 }
      else if (t == "Q") { fn = W "/Q/" id; if ((getline val < fn) <= 0) ok = 0; close(fn) }
      else ok = 0
      if (!ok) { print "GEN FAIL: token " tok " at line " NR > "/dev/stderr"; bad = 1; val = "{{?" tok "?}}" }
      out = out substr(line, 1, p - 1) val; line = substr(line, p + q + 1) }
    print out line }
  END { exit bad }' "$T" > "$W/part0.md" || fail "substitution"

# --- reflow: a line over 118 characters moves its last words to the next line of its own paragraph or list item (a
# new line at the item's indent if it has none); fences, quotes, tables, headings and link-only lines untouched; no
# line made to begin with a list marker, a fence, a quote, a heading, a table bar, "cap_ms" or "lock:"; text unchanged
# but for line breaks, each a single space in the rendering --------------------------------------------------------------
awk 'function w(s,  t, k) { t = s; k = gsub(/[\200-\277]/, "", t); return length(s) - k }
  function lead(s) { match(s, /^ */); return RLENGTH }
  function isx(s,  t) { if (s == "") return 1; t = s; sub(/^ +/, "", t)
    if (t ~ /^(>|\||#|```|~~~)/) return 1
    if (t ~ /^\(?\[`[^`]*`\]\([^)]*\)[,;.)]*$/) return 1
    if (t ~ /^(---+|===+)$/) return 1
    return 0 }
  function starter(s) { return s ~ /^ *([-+*]|[0-9]+[.)]) / }
  function bad1(x) { return x ~ /^([-+*]|[0-9]+[.)]|=+|-+)$/ || x ~ /^(#|>|\||```|~~~|cap_ms|lock:)/ }
  { L[NR] = $0 }
  END { n = NR; i = 1; fence = 0
    while (i <= n) { s = L[i]
      if (s ~ /^ *(```|~~~)/) { fence = !fence; print s; i++; continue }
      if (fence || isx(s)) { print s; i++; continue }
      m = 1; delete U; U[1] = s; j = i + 1
      while (j <= n && L[j] !~ /^ *(```|~~~)/ && !isx(L[j]) && !starter(L[j])) { m++; U[m] = L[j]; j++ }
      if (m >= 2) ci = lead(U[2]); else if (match(U[1], /^ *([-+*]|[0-9]+[.)]) /)) ci = RLENGTH; else ci = lead(U[1])
      ind = ""; for (c = 0; c < ci; c++) ind = ind " "
      for (k = 1; k <= m; k++) {
        if (w(U[k]) <= 118) continue
        if (k == 1 && match(U[k], /^ *([-+*]|[0-9]+[.)]) /)) p0 = RLENGTH; else p0 = lead(U[k])
        best = 0; len = length(U[k])
        for (p = p0 + 2; p < len; p++) {
          if (substr(U[k], p, 1) != " ") continue
          if (w(substr(U[k], 1, p - 1)) > 118) break
          if (substr(U[k], p - 1, 1) == " " || substr(U[k], p + 1, 1) == " ") continue
          split(substr(U[k], p + 1), fw, " "); if (bad1(fw[1])) continue
          best = p }
        if (best == 0) { print "REFLOW: no break in a line of " w(U[k]) " at input line " i + k - 1 > "/dev/stderr"
                         bad = 1; continue }
        rem = substr(U[k], best + 1); U[k] = substr(U[k], 1, best - 1)
        if (k < m) { t = U[k + 1]; sub(/^ +/, "", t); U[k + 1] = ind rem " " t } else { m++; U[m] = ind rem } }
      for (k = 1; k <= m; k++) print U[k]
      i = j }
    exit bad }' "$W/part0.md" > "$W/part1.md" || fail "reflow"
# the reflow changed line breaks alone: the words, in order, are the substitution's
cmp -s <(tr -s ' \n' '\n\n' < "$W/part0.md") <(tr -s ' \n' '\n\n' < "$W/part1.md") || fail "the reflow changed a word"
part=$(wc -l < "$W/part1.md" | tr -d ' ')
sed "s/@@OFFSET@@/$part/g" "$W/part1.md" > "$W/part.md"
[ "$(wc -l < "$W/part.md" | tr -d ' ')" = "$part" ] || fail "the offset changed the line count"
cat "$W/part.md" "$W/v01.md" > "$O" || fail "assemble"

# --- checks on the part ------------------------------------------------------------------------------------------------
PT="$W/part.md"
/usr/bin/grep -n -F '{{' "$PT" && fail "a token is left"
/usr/bin/grep -n -F '@@' "$PT" && fail "a marker is left"
/usr/bin/grep -n "$(printf '\t')" "$PT" && fail "a tab"
awk '/^ *```/ { fence = !fence; next } fence { next }
  { s = $0; sub(/^ +/, "", s); if (s ~ /^>/ || s ~ /^\|/) next
    if (s ~ /^\(?\[`[^`]*`\]\([^)]*\)[,;.)]*$/) next
    t = $0; k = gsub(/[\200-\277]/, "", t); c = length($0) - k
    if (c > 118) { printf "WIDE %d:%d\n", NR, c; bad++ } }
  END { exit bad > 0 }' "$PT" || fail "lines over 118 characters"
RESID='<id>|<id>|<id>|<id>|<id>|<id>|-[U]sers-|/[U]sers/|/[p]rivate/|[t]oolu_|[l]ocal_|[s]cratchpad|(^|[^0-9a-z])a[0-9a-f]{16}([^0-9a-f]|$)|@[a-z0-9.-]+\.[a-z]{2,}'
/usr/bin/grep -n -i -E "$RESID" "$PT" && fail "a residual"
GUARD='[Oo][Ll][Mm][Oo]|[Qq][Ww][Ee][Nn]|[Mm][Ll][Xx]|[Jj][Ll][Ee][Nn][Ss]|[Ii][Pp][Yy][Kk][Ee][Rr][Nn][Ee][Ll]|[Pp][Yy][Tt][Hh][Oo][Nn]'
gw=$(/usr/bin/grep -c -E "$GUARD" "$PT"); [ "$gw" = 0 ] || fail "$gw lines of the part hold a guard word"
awk '/^ *```/ { fence = !fence }
  !fence && NR > 1 && prev == "" && $0 == "" { print "DOUBLE BLANK " NR; bad = 1 } { prev = $0 } END { exit bad }' "$PT" \
  || fail "double blank lines"
awk '/^ *```/ { fence = !fence } END { exit fence }' "$PT" || fail "an unclosed fence"
[ "$(tail -n 1 "$PT")" = "" ] || fail "the part does not end with a blank line"
# the status the part names as "this file's lines 3–4": line 3 opens it, line 4 closes it, line 5 is blank
case "$(sed -n '3p' "$PT")" in '**Status: LOCK-s v1.0 — DRAFT for the seat'*) ;; *) fail "line 3 is not the status" ;; esac
case "$(sed -n '4p' "$PT")" in *'is of record.**') ;; *) fail "line 4 does not close the status" ;; esac
[ -z "$(sed -n '5p' "$PT")" ] || fail "the status runs past line 4"
/usr/bin/grep -q -F "(this file's lines 3–4)" "$PT" || fail "the status's lines are not named"
# the seat's list (sit:61–69) names hashes by their ends: each is a full sha256 in the part outside its quotations
awk '/^ *```/ { f = !f; next } f { next } { s = $0; sub(/^ +/, "", s); if (s !~ /^>/) print }' "$PT" > "$W/unquoted.md"
na=0
for x in $(sed -n '61,69p' "$SEATF" | /usr/bin/grep -o -E '[0-9a-f]{8}…[0-9a-f]{4}' | sort -u); do
  pre=${x%%…*}; suf=${x##*…}
  [ "$(/usr/bin/grep -c -E "(^|[^0-9a-f])${pre}[0-9a-f]{52}${suf}([^0-9a-f]|\$)" "$W/unquoted.md")" -ge 1 ] \
    || fail "the seat's $x is not in the part whole"; na=$((na + 1))
done
[ "$na" = 17 ] || fail "the seat's list named $na hashes, not 17"; echo "the seat's list: $na hashes, each whole in the part"

# --- checks on the file, as the driver and the analyzer read it ------------------------------------------------------
cmp -s <(tail -n +"$((part + 1))" "$O") "$R/LOCK-s.md" || fail "v0.1's text is not verbatim below the part"
iconv -f UTF-8 -t UTF-8 "$O" > /dev/null 2>&1 || fail "not UTF-8"
for b in $'\r' $'\x0b' $'\x0c' $'\x1c' $'\x1d' $'\x1e' $'\xc2\x85' $'\xe2\x80\xa8' $'\xe2\x80\xa9'; do
  [ "$(/usr/bin/grep -c -F -- "$b" "$O")" = 0 ] || fail "a line separator splitlines() would split on"
done
# cap_of_lock: stripped lines; one begins cap_ms, and it is cap_ms: <digits> whole
awk '{ s = $0; sub(/^[ \t]+/, "", s); sub(/[ \t]+$/, "", s); if (index(s, "cap_ms") == 1) { n++; l = s } }
  END { if (n != 1) { print "cap lines " n; exit 1 }; if (l !~ /^cap_ms: [1-9][0-9]*$/) { print "form: " l; exit 1 }
        print l }' "$O" > "$W/capline.txt" || fail "the cap line: $(cat "$W/capline.txt")"
[ "$(cat "$W/capline.txt")" = "cap_ms: $CAP" ] || fail "the cap line's figure"
capn=$(awk '{ s = $0; sub(/^[ \t]+/, "", s); if (index(s, "cap_ms") == 1) n++ } END { print n + 0 }' "$O")
lockn=$(awk '{ s = $0; sub(/^[ \t]+/, "", s); sub(/[ \t]+$/, "", s); if (s == "lock: LOCK-s v1.0") n++ } END { print n + 0 }' "$O")
[ "$lockn" = 1 ] || fail "the lock line: $lockn"
for s in "$pkg" "$clo" "$(H drv)" "$ANL_SHA" "$(H ids)"; do
  /usr/bin/grep -q -F "\`$s\`" "$PT" || fail "the part does not name $s between backticks"
  /usr/bin/grep -q -E "(^|[^0-9A-Za-z])$s([^0-9A-Za-z]|\$)" "$PT" || fail "the part does not name $s whole"
done
# the counts the part states are the file's
/usr/bin/grep -q -F "stripped: $capn, the line above" "$PT" || fail "the stated cap count"
/usr/bin/grep -q -F "stripped: $lockn." "$PT" || fail "the stated lock count"
[ "$(tail -c 1 "$O" | od -An -c | tr -d ' ')" = '\n' ] || fail "no final newline"
echo "part $part lines; v0.1 below from line $((part + 1))"
echo "lines $(wc -l < "$O" | tr -d ' ') bytes $(wc -c < "$O" | tr -d ' ') sha256 $(sha "$O")"
echo "GEN PASS"
````

### lock10.tmpl

````text
# LOCK-s.md — v1.0 (PROPOSAL-s's lock for the campaign, unit s; PROPOSAL-s v0.2 §3 "LOCK-s v1.0", §8 step 10)

**Status: LOCK-s v1.0 — DRAFT for the seat's read (PROPOSAL-s v0.2 §8 step 10); of record only from its commit, by
D_s 2026-12-31 (v1.0 §3). Until that commit LOCK-s v0.1, kept verbatim below, is of record.**

*Drafted by Code (the n-build session) at HEAD `{{V:head}}`, on the PI's routing of the seat's read of step 8's
sitting 1 (PI date 2026-12-19, "Route as given", rt:64; its item 5, rt:31–35; v1.0 §0). Its form is a lock's,
"{{Q:wf43}}" (WORKFLOW.md:{{A:wf43}}), as LOCK-n v1.0's is: a v1.0 part above
v0.1's text. A tool at that HEAD placed each file's sha256, line count and last commit from the file it names, tracked
and clean there ({{V:seat_state}}), and RESULTS.md's as committed at `367f2dc` from that
commit's blob; the pins and figures from the committed records; the tables of v1.0 §2 and the package's manifest by
its own derivation, each checked against the records and the driver; and v0.1's text below from its committed bytes.
A tool found every quotation and block in its source, and checked every line this part cites outside them against a
string that line holds. Code typed the prose. No stage has run under this file; nothing ran on a model to draft it.*

## v1.0 §0. What v1.0 carries

- v2:80, verbatim:

{{B:v2_80}}

- The PI's routing of the seat's raw (PI date 2026-12-19; the routing raw, `rt` in the table below): the block as
  the PI pasted it, items 4 to 7 (rt:29–43), verbatim, then the PI's words after it (rt:64). The block is the seat's
  routing block (sit:99–121) worded apart; the coordinating session's notes entry on the routing, at {{C:rt}}, names
  the main differences, not each one, and reads it: under "Route as given" each item is routed as the block gives it,
  the cap at the bracketed default, the PI having written no other figure (v1.0 §1). Wherever the two blocks differ,
  this part follows the PI's (Code's reading (6), v1.0 §11).

```text
{{B:rt29}}
```

```text
{{B:rt64}}
```

- The seat's §4, the list in full (sit:61–69), verbatim:

{{B:list}}

- Here:
  - v1.0 §1, the cap (the list's item 1);
  - v1.0 §2, the projection, its constants and the wall time (item 4);
  - v1.0 §3, D_s;
  - v1.0 §4, the hashes of record: the box's pins, the five sha256s whole, the package and its closure, and the
    lock's own `lock_sha256` (item 3);
  - v1.0 §5, the sitting's artifacts of record (item 2);
  - v1.0 §6, v0.1 §16's six readings, now of record, and D3's sentence (item 5);
  - v1.0 §7, the readings now standing (item 6);
  - v1.0 §8, the campaign's sitting (item 7);
  - v1.0 §9, the lock's line;
  - v1.0 §10, what changed: each line of v0.1 that v1.0 contradicts, or whose quoted code step 8 changed, with the
    reading or ruling that moved it, then v0.1's anchors into that code that step 8 moved, with their lines at this
    HEAD;
  - v1.0 §11, Code's readings in this draft, and what its commit closes;
  - v1.0 §12, how the campaign cites this file;
  - v1.0 §13, what follows.
- Then v0.1's text follows, verbatim: `LOCK-s.md` as committed at `36b3992`, {{L:lock01}} lines, sha256
  `{{H:lock01}}`. Nothing else of v0.1 changes (sit:69).
- **The documents v1.0 cites,** each committed at this HEAD (the commit is the last to touch the path), but `R`,
  RESULTS.md as committed at `367f2dc`, the version the seat read (v1.0 §11 (4)):

| short form | path | sha256 | lines | commit |
|---|---|---|---|---|
| `v2` | `PROPOSAL-s-operant-in-bk-apparatus-v0_2.md` | `{{H:v2}}` | {{L:v2}} | {{C:v2}} |
| `sit` | `results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md` | `{{H:seat}}` | {{L:seat}} | {{C:seat}} |
| `rt` | `results/raw/2026-12-19_s-sitting1-read_pi-routing.md` | `{{H:rt}}` | {{L:rt}} | {{C:rt}} |
| `raw11a` | `results/raw/2026-12-11_s-lock-v0_1-committed-close-read_design-to-code_answers.md` | `{{H:r11a}}` | {{L:r11a}} | {{C:r11a}} |
| `raw11b` | `results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md` | `{{H:r11b}}` | {{L:r11b}} | {{C:r11b}} |
| `raw12` | `results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md` | `{{H:r12}}` | {{L:r12}} | {{C:r12}} |
| `rk` | `results/raw/2026-12-12_s-step8-kit-read-and-three-flags_design-to-code_answers.md` | `{{H:rk}}` | {{L:rk}} | {{C:rk}} |
| `pw` | `results/raw/2026-12-18_s-s8-sitting1_pi-words.md` | `{{H:pw}}` | {{L:pw}} | {{C:pw}} |
| WORKFLOW.md | `WORKFLOW.md` | `{{H:wf}}` | {{L:wf}} | {{C:wf}} |
| LOCK-n.md | `LOCK-n.md` | `{{H:lockn}}` | {{L:lockn}} | {{C:lockn}} |
| `R` | `RESULTS.md` at `367f2dc` | `{{V:r367_sha}}` | {{V:r367_lines}} | `367f2dc` |

- **Conventions.** `R:N` is RESULTS.md's line N at `367f2dc`, the commit the seat read (its raw's anchors); the
  seat's `E1:N` and `E2:N` are lines of those two entries in the same numbering. `v01:N` is v0.1's line N as
  committed, this file's line N + @@OFFSET@@. `sit:N`, `rt:N`, `raw11a:N`, `raw11b:N`, `raw12:N`, `rk:N`, `pw:N`
  and `v2:N` are lines of the documents above: the seat's raw of 2026-12-19 and the PI's routing of it, the seat's
  raws of 2026-12-11 (its close read of v0.1; its answers to n-build's step-8 block) and of 2026-12-12 (its read of
  step 8's BUILD; its read of the kit), the PI's words of sitting 1, and PROPOSAL-s v0.2. A file named with a
  line, `schema.py:N`, `runner.py:N` and `selftest.py:N` (under `valence_core/s/`), `s_sessions.py:N` or
  `s_analyze.py:N` (under `scripts/`), `WORKFLOW.md:N` or `LOCK-n.md:N` (at the root), is that file at the HEAD
  above, except a line marked at `87e8bcd` (v1.0 §6 (f) and §10), which is that commit's.
  Inside a quotation the quoted raw's own short forms stand (the seat's `R:N` is at the commit it read). "v1.0 §N"
  is this part's section N, "v0.1 §N" v0.1's. "Code's reading" is Code's construction, declared for the seat, not
  a ruling.

## v1.0 §1. The cap (the list's item 1; sit:59; the PI's item 4, rt:29–30)

- The campaign's cap, in the cap's measure (the summed `duration_ms` of the campaign's records, C-1 (b)), in one
  whole line, plain, as the lock's line is (raw11b:29; v1.0 §9):

```text
cap_ms: {{V:cap}}
```

- {{V:cap_commas}} ms is **{{V:cap_h}} h**. It is the seat's default (sit:59, below), the bracketed 28,800,000 of
  the PI's item 4 (rt:29–30), taken under the PI's "Route as given" (rt:64) with no other figure written, as
  raw11a:47 read G-TIME-s's cap of the same figure: "{{Q:r11a47}}". sit:59, verbatim:

{{B:sit59}}

- **The line's form,** Q3 accepted (raw11b:29), verbatim:

{{B:r11b29}}

  The campaign command reads it in `cap_of_lock` (s_sessions.py:{{V:ln_col_a}}–{{V:ln_col_b}}), verbatim:

```text
{{B:caplock}}
```

  A tool counted this file's lines, v0.1's text below included, that begin `cap_ms` once their blanks are
  stripped: {{V:capcount}}, the line above.
- **G-TIME-s's cap, beside it** ("{{Q:r11b30}}", raw11b:30): G-TIME-s ran under {{V:gt_cap_commas}} ms, the
  BUILD's constant `GTIME_CAP_MS` (s_sessions.py:{{V:ln_gtcap}}), which a self-test case holds to the lock's entry's
  figure (s_sessions.py:{{V:ln_q3a}}–{{V:ln_q3b}}), and used {{V:gt_used_commas}} ms of it, `cap.hit` {{V:gt_hit}}, end state {{V:gt_end}}
  (`gtime_report.json`'s `cap` and `end_state`, v1.0 §5).
- **The cap against the projection** (v1.0 §2): the projected {{V:proj_dur_commas}} ms in the cap's measure is
  {{V:proj_dur_h}} h, {{V:proj_pct}} % of the cap, which is {{V:cap_ratio}} × the projection; sit:59 gives the
  margin's reasons, re-runs (Q3 (c)) and a slower box.
- **A CAP is final under this lock** (N5, v01:760): a continuation past it is a new lock version with the PI's cap,
  under which the evaluated tail is final.
- **N2's invariant, the runner's** ("{{Q:r11b7}}", raw11b:7; v01:752): the report's `cap.cap_ms` equals the
  identity's `cap_ms` by construction. The runner takes its cap from the identity in one assignment
  (runner.py:{{V:ln_run_cap}}; runner.py:{{V:ln_run_sti}} reads the identity's `cap_ms` only to refuse the package's
  stand-in at a stage of record), and writes it to the report (runner.py:{{V:ln_run_rep}}); the analyzer, unchanged
  (v1.0 §4), does not cross-check the two.

## v1.0 §2. The projection, its constants and the wall time (the list's item 4; sit:58; sit:60)

- **D1's draws and keys, as the summary gives them** (`gtime_summary.json`'s `keys` and `draws`, v1.0 §5), equal
  to the driver's `GTIME_KEYS` and `GTIME_DRAWS` (s_sessions.py:{{V:ln_gtkeys}}, :{{V:ln_gtdraws}}), one key per
  form, six units each (raw11b:34; the A+B draws are six (A, B) pair units by session, R:2344–2345):

{{B:draws}}

- **The measured `own_X` per form** ("{{Q:r12_44}}", raw12:44), from the summary's `measured.arms` by the
  formula's second line (below), each form's six complete sessions:

{{B:ownx}}

  D1's fresh pair, timed apart (the summary's `fresh_apart`): read {{V:fp_read}} of `{{V:fp_unit}}`, fresh
  {{V:fp_fresh}} ms against own {{V:fp_own}} ms, rho {{V:rho}}.
- **The projection for the 3,200 sessions, by arm,** as the summary gives it (`projection.by_arm` and
  `projection.total`; `duration_ms` in the cap's measure, `wall_ms` adding the appends and the per-record wall;
  P_A is timed as A less the capture, the formula's first line):

{{B:proj}}

  A tool recomputed each arm's `duration_ms` and `wall_ms` from `own_X`, rho and the constants by the formula below:
  the largest difference from the summary's figures is {{V:proj_maxdiff}} ms (the summary keeps whole ms).
- **The constants** (the summary's): rho {{V:rho}}; h {{V:h3}} ms a record (`h_ms_per_record` {{V:h}}); the mean
  append {{V:a_with}} ms a call with a capture ({{V:a_with_calls}} calls, {{V:a_with_ms}} ms) and {{V:a_without}} ms
  without one ({{V:a_without_calls}} calls, {{V:a_without_ms}} ms). Apart from the arms: the arrays' making,
  {{V:ensure}} ms measured and {{V:ensure_proj}} projected; a late resume's re-hash, {{V:replay}} ms over
  {{V:replay_rec}} records, {{V:replay_proj}} projected. G-TIME-s's arrays, which stay on the volume (D2, raw11b:35):
  {{V:arr_files}} files, {{V:arr_nominal}} bytes nominal and {{V:arr_disk}} on disk; the campaign's nominal
  {{V:camp_nominal}} bytes; the volume's free space {{V:vol_free}} bytes.
- **`PROJECTION_OF` and `PROJECTION_FORMULA`** (s_sessions.py:{{V:ln_pf_a}}–{{V:ln_pf_b}}), verbatim, "{{Q:r12_45}}"
  (raw12:45). The summary's `projection.formula` is the tuple's five strings, equal by a tool's comparison:

```text
{{B:formula}}
```

- **The cap's basis:** "{{Q:r12_45b}}" (raw12:45): {{V:proj_dur_commas}} ms in the cap's measure,
  {{V:proj_dur_h}} h, against the cap of v1.0 §1.
- **The wall time:** the projected {{V:proj_wall_commas}} ms, {{V:proj_wall_h}} h, is the arms' alone: it leaves out
  the arrays' making and a late resume's re-hash (which the formula's fifth string, above, sets apart from the arms),
  the load, G-VER (s), the records' copy-back and the captures' copy to the laptop at the close (v1.0 §8); with them,
  "{{Q:sit58q}}" (sit:58, below). Re-runs are in neither figure: the formula's fifth string leaves them out of the
  projection, and sit:58 names none outside the arms; in the cap's measure the cap's margin covers them (sit:59). The PI's word on the rental and the end-wait is the PI's item
  7 under "Route as given" (rt:40–43; v1.0 §0): the sitting's rental **30 h**, amending v0.2 §0.9 (5)'s pod budget
  of 8 h, and the end-wait budget **86,400 s** (24 h), the hourly price first (v1.0 §8). The seat's account of
  G-TIME-s (sit:58) and its default for the PI (sit:60), verbatim:

{{B:sit58}}

{{B:sit60}}

## v1.0 §3. D_s

- D_s **2026-12-31**, the day inclusive to 23:59:59 UTC; this file's committer date decides, by C7's convention;
  not locked by its date → NOT-RUN with no recourse (v2:125, quoted at v01:957; the unit's outcome, v2:94, quoted
  at v01:599). The PI's item 5 (rt:35): "{{Q:rt35d}}".

## v1.0 §4. The hashes of record (the list's item 3)

- **The box's pins,** from n's characterization of record (`d5d08fa`, s_sessions.py:{{V:ln_d5d}}), as the driver
  holds them and G-VER (s)'s record carries them (`gver.json`'s `pins`, v1.0 §5), each equal by a tool's
  comparison:

| pin | value | the driver's constant |
|---|---|---|
| `pod_id` | `{{V:pod}}` | `CHARACTERIZED_POD`, s_sessions.py:{{V:ln_pod}} |
| `backend_identifier` | `{{V:bid}}` | `BACKEND_IDENTIFIER`, s_sessions.py:{{V:ln_bid}} |
| `weights_sha256` | `{{V:wsha}}` | `WEIGHTS_SHA256`, s_sessions.py:{{V:ln_wsha}} |
| the characterization's identifier | `{{V:cid}}` | `CHARACTERIZED_IDENTIFIER`, s_sessions.py:{{V:ln_cid}} |

  They fill v0.1 §8's HOLE (v01:743–745); raw11b:25, verbatim:

{{B:r11b25}}

- **The five sha256s, whole** (finding 6, raw12:43: "{{Q:r12_43}}"):

| what | sha256 | where else it is pinned |
|---|---|---|
| the package, `valence_core/s` (m's form) | `{{V:pkg}}` | `gver.json`'s `package_sha256`; `hashes.log`'s line 1; the shell's derivation at this HEAD |
| its closure (eleven files) | `{{V:clo}}` | `gver.json`'s `closure_sha256`; `hashes.log`'s line 13 |
| the driver, `scripts/s_sessions.py` ({{L:drv}} lines, {{C:drv}}) | `{{H:drv}}` | `gver.json`'s `driver_sha256` |
| the analyzer, `scripts/s_analyze.py` ({{L:anl}} lines, {{C:anl}}) | `{{H:anl}}` | v0.1 §7 (v01:551) |
| the ids' manifest, `data/s/ids/MANIFEST.json` ({{C:ids}}) | `{{H:ids}}` | `IDS_MANIFEST_SHA256`, s_sessions.py:{{V:ln_ids}}; `gver.json` |

- **The package at this lock:** its eleven modules and the driver, each file's sha256 at this HEAD in `sha256sum`'s
  form (a tool's), each equal to the set's manifest line for the same path (`chain_manifest_v1.txt`, v1.0 §5), so
  the box ran these bytes. Since v0.1's manifest (v01:806–817) four changed: `runner.py`, `schema.py`, `selftest.py`
  and the driver.

```text
{{B:pkgman}}
```

- **The closure** is v0.1's: its eleven files at v0.1's sha256s (v01:825–835), each equal at this HEAD.
  `hashes.log`'s lines 2–12 equal those lines byte for byte (a tool compared them); its line 13 gives the closure's
  sha256, the sha256 of those eleven lines; its line 1, the package's. The ids of record are v0.1's (v01:842–844).
- **The lock's own `lock_sha256`:** v0.1's, `{{H:lock01}}`, is the `lock_sha256` of G-TIME-s's identity
  (`gtime_report.json`) and of G-VER (s)'s record (`gver.json`'s `pins`), as a tool read them; this file's committed
  sha256 is the campaign's (v1.0 §12). A lock cannot name its own sha256: "{{Q:wf43b}}" (WORKFLOW.md:{{A:wf43b}}).

## v1.0 §5. The sitting's artifacts of record (the list's item 2; sit:50)

- Each by its committed path and sha256; the files stay where they are committed (sit:50, the sitting's flag 1:
  "{{Q:sit50}}").

| artifact | committed path | sha256 | commit |
|---|---|---|---|
| the restart test's artifact | `results/raw/2026-12-17_respawn_s8-box-r1_determinism_base-new-json.txt` | `{{H:art}}` | {{C:art}} |
| the restart record | `results/raw/2026-12-17_s-s8-sitting1_restart-record.md` | `{{H:rr}}` | {{C:rr}} |
| `site.json` | `results/raw/2026-12-17_s-s8-chain-v1_site-site.json` | `{{H:site}}` | {{C:site}} |
| `second.json` | `results/raw/2026-12-17_s-s8-chain-v1_site-second.json` | `{{H:second}}` | {{C:second}} |
| `gtime_report.json` | `results/raw/2026-12-17_s-s8-chain-v1_gtime-gtime_report.json` | `{{H:grep}}` | {{C:grep}} |
| `gtime_summary.json` | `results/raw/2026-12-17_s-s8-chain-v1_gtime-gtime_summary.json` | `{{H:gsum}}` | {{C:gsum}} |
| `copyback.sha256` | `results/raw/2026-12-17_s-s8-chain-v1_gtime-copyback.sha256` | `{{H:gcb}}` | {{C:gcb}} |
| `gtime.end` | `results/raw/2026-12-17_s-s8-chain-v1_gtime-gtime.end` | `{{H:gend}}` | {{C:gend}} |
| `gver.json` | `results/raw/2026-12-17_s-s8-chain-v1_gver-gver.json` | `{{H:gver}}` | {{C:gver}} |
| the chain's stdout | `results/raw/2026-12-17_s-s8-chain-v1_chain_v1_out.txt` | `{{H:cout}}` | {{C:cout}} |
| `hashes.log` (v1.0 §4) | `results/raw/2026-12-17_s-s8-chain-v1_hashes.log` | `{{H:hlog}}` | {{C:hlog}} |

- **The set's seven, at the seal's sha256s:** the seal is the W3 report's {{V:seal_n}} lines
  {{V:seal_a}}–{{V:seal_end}} (`results/raw/2026-12-13_s-step8-w3_report.md`, `{{h:w3rep}}`; their sha256
  `{{V:seal_sha}}`, as the report's line {{V:seal_shaline}} gives it), whose first seven, lines
  {{V:seal_a}}–{{V:seal_b}}, are the set's; each committed file below equals its seal line (a tool compared them):

| the set's file | committed path | sha256 | commit |
|---|---|---|---|
| `chain_s8_v1.sh` | `results/raw/2026-12-13_s-s8-set-v1_chain_s8_v1.sh` | `{{H:set_chain}}` | {{C:set_chain}} |
| `chain_manifest_v1.txt` | `results/raw/2026-12-13_s-s8-set-v1_chain_manifest_v1.txt` | `{{H:set_man}}` | {{C:set_man}} |
| `chain_hashes_v1.txt` | `results/raw/2026-12-13_s-s8-set-v1_chain_hashes_v1.txt` | `{{H:set_hash}}` | {{C:set_hash}} |
| `chain_cmd_v1.txt` | `results/raw/2026-12-13_s-s8-set-v1_chain_cmd_v1.txt` | `{{H:set_cmd}}` | {{C:set_cmd}} |
| `chain_files_v1.txt` | `results/raw/2026-12-13_s-s8-set-v1_chain_files_v1.txt` | `{{H:set_files}}` | {{C:set_files}} |
| `join_s8_v1.sh` | `results/raw/2026-12-13_s-s8-set-v1_join_s8_v1.sh` | `{{H:set_join}}` | {{C:set_join}} |
| `chain_note_v1.md` | `results/raw/2026-12-13_s-s8-set-v1_chain_note_v1.md` | `{{H:set_note}}` | {{C:set_note}} |

## v1.0 §6. v0.1 §16's six readings, now of record (the list's item 5), and D3's sentence

v0.1 §16 (v01:1181–1217) declared the six; raw11a:8 put them of record and raw11a:49 had v1.0 write them with the
HOLEs filled:

- **(a)** G-TIME-s under its own cap, {{V:gt_cap_commas}} ms: met at {{V:gt_used_commas}} ms, `cap.hit`
  {{V:gt_hit}}, end state {{V:gt_end}} (v1.0 §1).
- **(b)** `s-identity-v3` at step 8: built. `IDENTITY_SCHEMA = "s-identity-v3"` (schema.py:{{V:ln_sch_v3}}), and
  `weights_sha256` in `IDENTITY_KEYS` (schema.py:{{V:ln_sch_keys}}); G-TIME-s's identity is of that form
  (`gtime_report.json`'s `identity.schema`, {{V:gt_schema}}).
- **(c)** One lock line: v1.0 §9.
- **(d)** v0.1's sha256 for G-TIME-s and G-VER (s), v1.0's for the campaign: the two records hold v0.1's (v1.0 §4);
  the campaign's identity will hold this file's (v1.0 §12).
- **(e)** The two assertions, `assert_lock_pins` (s_sessions.py:{{V:ln_alp_a}}–{{V:ln_alp_b}}): the identity's
  `fid_sample` equal to v0.1 §4's lists (`FID_SAMPLE`, s_sessions.py:{{V:ln_fid}}) and its `directions` equal to v0.1
  §3's 25 sha16s (`DIRECTIONS_SHA16`, s_sessions.py:{{V:ln_dir}}), each with its case and mutant (raw11a:8).
- **(f)** The docstrings unchanged: the clause v0.1 cited at runner.py:159–160 and :33–34 and selftest.py:721, lines
  at `87e8bcd` (v01:1214–1216), stands in the same words at this HEAD's runner.py:{{A:run_eval}} ("{{Q:run_eval}}")
  and runner.py:{{A:run_mod}} and selftest.py:{{A:sel_case}} ("{{Q:sel_case}}"); step 8's changes moved the first
  and the third, and the second stands at the same lines (v1.0 §10's last item lists the moves).
- **D3's sentence of record** (raw12:35; the kit's flag 2, rk:8: "{{Q:rk8}}"): "{{Q:r12d3}}", with
  `TINY_BOUND`'s value, **1e-4** (s_sessions.py:{{V:ln_tiny}}), the bound of (a) in `tiny_compare`
  (s_sessions.py:{{V:ln_tc_a}}–{{V:ln_tc_b}}): (a)'s comparison is equal when the shapes agree and its largest absolute
  deviation is finite and at most the bound (rk:35). The driver's comment, verbatim:

```text
{{B:tiny}}
```

## v1.0 §7. The readings now standing (the list's item 6)

The list's item 6 names them, "{{Q:sit67}}" (sit:67): readings accepted as declared ("{{Q:r12std}}", raw12:42;
rk:35; sit:36) and the seat's rulings among them (W3's flags 4 and 8, the latter the screen of flag 8, sit:40 and
sit:44; the report's class, rk:41; the second of the sitting's five flags, the `.gitignore` admits, sit:51). From
this file's commit each stands:

- Code's readings (1)–(12) (R:2412–2425) and W1''s four (R:2425–2428), as raw12:42 accepted them;
- finding 6 (R:2440–2441; raw12:43), met in v1.0 §4;
- D1's fresh pair, rho taken as form-independent, with `own_X` shown per form (raw12:44; v1.0 §2);
- `PROJECTION_FORMULA`, the formula of record (raw12:45; v1.0 §2);
- the kit's flags 2 and 3 (rk:35, rk:36): `site.json`'s "equal" as declared, under D3's sentence (v1.0 §6); the
  three mutants k1b, k1c and k1d;
- W3's nine flags as the seat's §2 rules them (sit:36–45): 1–3, 5–7 and 9 as declared, 4 and 8 as ruled there;
- the report's class, D2's in every end (rk:41);
- the classes of the sitting's files, in the BUILD's entry's form (R:2460–2465);
- the screen of flag 8 (sit:44; rt:23–26, item 2), the form for every READ log of a stage that holds campaign
  sessions;
- the campaign's `.gitignore` admits, named one by one with its launch set (rt:27–28, item 3); the seat's ruling on
  the second of the sitting's five flags (sit:51), verbatim:

{{B:sit51}}

## v1.0 §8. The campaign's sitting (the list's item 7)

- v2:82, verbatim:

{{B:v2_82}}

- **The PI's amendment of v0.2 §0.9 (5)'s 8 h budget,** the PI's item 7 under "Route as given" (rt:40–43; v1.0
  §0): one sitting, every arm, run as timed (≈ 15 h of wall time, v1.0 §2), no looks (v2:82); the rental 30 h; the
  end-wait budget 86,400 s; sitting 1's five-number form otherwise; message 5's auto-stop quoted in the grant
  (below); the hourly price first; the start on the PI's word once this file is committed and both sets are frozen.
  The seat's item 7 (sit:112) and its default (sit:60) also name the abort's wait beside sitting 1's form; the PI's
  block does not (the notes entry at {{C:rt}} notes it).
- **The auto-stop, in the PI's words** (pw:{{A:pw46}}, the PI's message 5, PI date 2026-12-18): "{{Q:pw46}}". How it
  binds, as the coordinating session's relay states it for the seat (R:{{A:relay}}), verbatim:

  > {{Q:relay}}

- **The raws and checkpoints** are committed before the pod stops (v2:82; v2:132's step 11), and no ignore rule
  stands against them at that commit (sit:51, v1.0 §7).
- **The captures** are copied to the laptop with hashes at the close (v2:82, A-n1 §6.2's rule): 12.8 GB, v2:64's
  ≈ 14 min (sit:58). Through the sitting the arrays stay on the volume, not on the container's disk (sit:54; D2).
- **The end states and their rulings:** a PAUSE is ruled after the sitting, from the report, the raw's per-call line
  at its launch index and the lock's bounds (rk:8; rk:33), and resumes on a ruling (v01:766–767); a CAP is final
  under this lock (N5, v01:760; v1.0 §1); a STOP is a block to the seat.

## v1.0 §9. The lock's line

```text
lock: LOCK-s v1.0
```

- One whole line, as v0.1's is (v01:1146–1148; v0.1 §16 (c)), and no route line. The analyzer's `verdicts` asks of
  the campaign's lock this line and its own sha256, named whole in v1.0 §4 (`lock_problems`, quoted at
  v01:1165–1178); the campaign command asks this line, the cap line (v1.0 §1) and the package's, the closure's and
  the driver's sha256s named whole (s_sessions.py:{{V:ln_names}}; v1.0 §4). A tool counted this file's lines that
  are this line once their blanks are stripped: {{V:lockcount}}.

## v1.0 §10. What changed

Each line of v0.1 that v1.0 contradicts, or whose quoted code step 8 changed, with the reading or ruling that moved
it, then v0.1's anchors into that code that step 8 moved, with their lines at this HEAD (the last item); v0.1's text
stands below as committed (WORKFLOW.md:{{A:wf43}}):

- **v01:3–4, the status:** this file's commit supersedes v0.1, as v0.1's status says it will.
- **v01:284–286, the known answer asserted "{{Q:v01_285}}":** at this HEAD the assertion is
  runner.py:{{V:ln_run_ka_a}}–{{V:ln_run_ka_b}}, still at the runner's start, but `check_identity` is
  runner.py:{{V:ln_run_ci}}, and the two checks step 8 added stand between them
  (runner.py:{{V:ln_run_sti_a}}–{{V:ln_run_n1_b}}; the v01:726–737 item below).
- **v01:564–566, "{{Q:v01_565}}":** from this file's commit those readings stand, on Code's reading
  (v1.0 §11).
- **v01:667, `IDENTITY_SCHEMA = "s-identity-v2"`** (in the block v01:661 anchors): the name is `"s-identity-v3"`
  (schema.py:{{V:ln_sch_v3}}), by Q1 (ii), the seat's answer of 2026-12-11 (raw11b:7), on v0.1 §16 (b)'s reading
  (v01:1192–1198).
- **v01:686–696, the identity's keys:** at this HEAD schema.py:{{V:ln_sch_id_a}}–{{V:ln_sch_keys}}, the comment
  rewritten for `weights_sha256` and the key in `IDENTITY_KEYS` (schema.py:{{V:ln_sch_keys}}), built at step 8 by the
  seat's ruling quoted at v01:741 and by Q1 (ii) (raw11b:7).
- **v01:699–716, what a stage of record must hold:** at this HEAD schema.py:{{V:ln_pin_a}}–{{V:ln_pin_b}}. Its loop
  (v01:710–713), which v01:1203 also cites by its lines at `87e8bcd`, is schema.py:{{V:ln_loop_a}}–{{V:ln_loop_b}}
  and adds `weights_sha256` and `cap_ms` (schema.py:{{V:ln_pin_loop}}), as C-1's item 3 (v01:724) and Q1 (ii)
  have it (raw11b:7; the ruling, raw11b:17: "{{Q:r11b17}}"); `lock_sha256`, for which v01:1203 cites it, is
  required at a stage of record as before.
- **v01:726–737, the runner's `__init__`, "{{Q:v01_726}}":** at this HEAD runner.py:{{V:ln_run_init}}–{{V:ln_run_cap}}.
  Before the assignment (runner.py:{{V:ln_run_cap}}) it adds two checks: the refusal, at a stage of record, of the
  package's stand-ins, which Q1 (ii) put in `example_identity` (raw11b:7; runner.py:{{V:ln_run_sti_a}}–{{V:ln_run_sti_b}}),
  reading the identity's `cap_ms` to compare it with the stand-in; and N1's check of one identity, the assertion
  v01:750 rules for step 8 (runner.py:{{V:ln_run_n1_a}}–{{V:ln_run_n1_b}}). The assignment stays the one place the
  runner takes its cap (v1.0 §1).
- **v01:743–745, the HOLE:** filled, the box's three pins in v1.0 §4 (raw11b:25) and `cap_ms` in v1.0 §1.
- **v01:744, :1208, :1265 and :1271, the driver's note as v0.1 cites it,** at its lines 14–15 (v01:744, :1265) or at
  its line 14 (v01:1208, :1271) at `87e8bcd`: the note that the box's commands, `gver`, `gtime` and `campaign`,
  come at step 8 and none runs there. The commands are built (s_sessions.py:{{V:ln_cmds_a}}–{{V:ln_cmds_b}}), four of
  them, `site` beside the three (D3, raw11b:36); v1.0 §12.
- **v01:748, Kit9's reading (2) as v0.1 quotes it, "{{Q:v01_748}}":** at this HEAD the runner takes its cap
  once, at runner.py:{{V:ln_run_cap}}, with no caller field, and reads the identity's `cap_ms` once more, at
  runner.py:{{V:ln_run_sti}}, only to compare it with the stand-in (the v01:726–737 item).
- **v01:799–817 and v01:824, the package as it stood at v0.1** (its digest `0fead8c7…4ad1`; the manifest of its files;
  the closure's first line, the package's): the package is `{{V:pkg_short}}`, and `runner.py`, `schema.py`, `selftest.py` and
  the driver stand at step 8's sha256s (v1.0 §4), by step 8's BUILD (`1a60528`) and kit (`8c68829`), each standing
  on the seat's read (raw12:7; rk:7). The closure's eleven files do not change.
- **v01:961, v2:33 (5)'s "the pod budget **8 h**":** for the campaign's sitting the PI amended §0.9 (5)'s budget to
  the sitting's rental, 30 h, with the end-wait budget 86,400 s (sit:60; rt:40–43; v1.0 §8). v01:{{A:v01_1189}} ("{{Q:v01_1189}}")
  held for G-TIME-s's sitting and does not reach the campaign's.
- **v01:{{A:v01_1187}}, G-TIME-s's cap "{{Q:v01_1187}}":** the figure was the PI's word (raw11a:47), carried by the
  BUILD's constant `GTIME_CAP_MS`, which a self-test case holds to the lock's entry's figure, with no line to parse
  (raw11b:30; s_sessions.py:{{V:ln_q3a}}–{{V:ln_q3b}}).
- **v01:1253, the self-test identity's docstring:** at this HEAD schema.py:{{V:ln_sch_doc}}, extended for the
  package's stand-ins of Q1 (ii) (raw11b:7).
- **v01:1259–1271, v0.1 §18, what follows:** done through G-VER (s) (E2, R:419–753); what follows is v1.0 §13.
- **v0.1's anchors into the four files step 8 changed** are lines at v0.1's HEAD, `87e8bcd` (v01:95), and stand
  there; the four files did not change from `87e8bcd` to `36b3992`. A tool compared every such anchor in v0.1's
  text, its quotations left out and a continuation of an anchor counted under its file, {{V:anc_total}} in all, with
  the same lines at this HEAD: {{V:anc_equal}} hold the same lines; {{V:anc_changed}} changed, each in an item above
  ({{V:anc_changed_list}}); {{V:anc_moved}} hold their lines whole at other lines, each range once below, with the
  v0.1 lines that cite it:
{{B:anc_list}}

## v1.0 §11. Code's readings in this draft, and what its commit closes

- **Code's readings, for the seat** (each the seat's to strike at its read):
  - **(1) The strikable readings the list does not name** stand from this file's commit, as the list's do: v0.1
    §7's (v01:564–566: the G-ANL-s pre-build block's readings and b4's (a)–(g)), sitting 1's launch set's forms
    from the pod session's section 3 (raw12:46; raw12:9), and the join (a), n-build's word in W3, accepted as a form
    strikable until v1.0 (rk:43). This file strikes none.
  - **(2) "Plain"** (raw11b:29) is read as a whole line with nothing else on it: the cap line and the lock line
    each stand alone in a `text` block, as v0.1's lock line does (v01:1146–1148). The driver and the analyzer read
    stripped lines (`cap_of_lock`, above; `lock_problems`, v01:1170–1178), so the fences touch neither.
  - **(3) N2's invariant** (v1.0 §1) is written here because v0.1 left it to v1.0 (v01:752) and raw11b:7 sent it
    here; the seat's list does not name it.
  - **(4) The anchors** are RESULTS.md's at `367f2dc`, the commit the seat read, whatever commit this file is
    drafted or committed at, so the seat's raw and this file cite one numbering.
  - **(5) The draft's place:** untracked for the seat's read (rt:34). `LOCK-s.md` is tracked and stays v0.1 until
    the commit. Two precedents stand. v0.1's own draft was placed as a raw,
    `results/raw/2026-12-07_s-lock-v0_1_draft-1.md` (`{{h:v01draft}}`, {{L:v01draft}} lines, v0.1's bytes as
    committed), and committed beside `LOCK-s.md` at v0.1's commit, {{C:v01draft}}. LOCK-n v1.0's draft, routed
    "placed untracked at root under the lock's name" (LOCK-n.md:23), went to the root as a new untracked file,
    `LOCK-n-v1.0-draft.md`, on the PI's "New untracked file", with `LOCK-n.md` "{{Q:r12473}}"
    (R:12470–{{A:r12473}}). The window that places this draft names its place on the PI's word; Code's lean is
    s's own form, a raw in `results/raw/` with its values-check raw beside it. v0.1's draft and values-check raws
    carry 2026-12-07, the date of its go (R:2824) and of the rider window (R:2829), and were placed untracked on
    2026-12-08 (R:3176); this draft's would carry the PI's date of item 5's go, as
    `2026-12-19_s-lock-v1_0_draft-1.md`.
  - **(6) The PI's word** is the block as the PI pasted it, with the words after it, "Route as given" (rt:64), read
    as the coordinating session's notes entry at {{C:rt}} reads it: each item as the block gives it, the cap at its
    bracketed default. Where the PI's block and the seat's (sit:99–121) differ, this part follows the PI's (v1.0 §0;
    v1.0 §8 on the abort's wait).
  - **(7) v1.0 §10 is wider than sit:69 asks:** besides each line of v0.1 that v1.0 must contradict, it lists each
    line whose quoted or anchored code step 8 changed, with the reading or ruling behind the change, and each
    anchor step 8 moved, with its lines at this HEAD and no reading or ruling, the lines it anchors being unchanged,
    so that v0.1's citations of code are read against this HEAD in one place. It strikes nothing.
- **What v0.1 left to v1.0, and where this part closes it:** the cap (v01:722–724; v01:743–745), in
  v1.0 §1, with G-TIME-s's figure beside it (raw11b:30); N2's invariant (v01:752), in v1.0 §1; the HOLE's three pins
  (v01:743–745), in v1.0 §4; the six readings with the HOLEs filled (raw11a:49), in v1.0 §6; D_s (v01:963), in v1.0
  §3, by this file's committer date; the readings' standing (v01:565–566; raw12:42), in v1.0 §7 and (1) above;
  v1.0's own line (v01:1150–1152), in v1.0 §9; finding 6's three sha256s (raw12:43), in v1.0 §4; D3's sentence
  (rk:8), in v1.0 §6; D1's keys (raw11b:34), in v1.0 §2.

## v1.0 §12. How the campaign cites this file

- **From this file's commit its committed sha256 is the campaign's lock.** Each of the four box commands prepares
  through `box_prepare` (s_sessions.py:{{V:ln_bp}}), which reads `LOCK-s.md` as HEAD's committed bytes and takes their
  sha256 (s_sessions.py:{{V:ln_lock_a}}–{{V:ln_lock_b}}; W1''s reading,
  R:{{A:r2428}}: "{{Q:r2428}}"). The campaign's form, "v1.0" (s_sessions.py:{{V:ln_campprep}}), binds
  those bytes and takes the cap (`cap_of_lock`, s_sessions.py:{{V:ln_col_call}}; v1.0 §1) and requires the three
  sha256s named (s_sessions.py:{{V:ln_names}}); the campaign's identity carries the sha256 as `lock_sha256` and the
  cap as `cap_ms` (C-1 (c)); the analyzer's `verdicts` refuses a lock that is not the one that identity names
  (v01:1156–1161). Nothing in the code pins v1.0's sha256, so no driver change follows this commit.
- **The v0.1 stages refuse at a HEAD whose `LOCK-s.md` is this file:** `gver`, `site` (with its second process) and
  `gtime` prepare in the "v0.1" form (s_sessions.py:{{V:ln_prep_gver}}, :{{V:ln_prep_site}}, :{{V:ln_prep_site2}},
  :{{V:ln_prep_time}}), which refuses a `LOCK-s.md` that is not at `LOCK_V01_SHA256`
  (s_sessions.py:{{V:ln_v01ref}}). Their records stand under v0.1 (v1.0 §6 (d)); none re-runs under v1.0. The
  campaign runs its own G-VER (s) before any read, not of record, and on a STOP launches no read
  (s_sessions.py:{{V:ln_cg_a}}–{{V:ln_cg_b}}; its docstring, s_sessions.py:{{V:ln_cg_doc}}–{{V:ln_cg_doc2}}).

## v1.0 §13. What follows

- **Before the commit,** this draft is placed untracked for the seat's read (rt:34), which reads it against v0.1
  and the seat's §4 list (sit:97; the list, sit:61–69); a window of the coordinating session's places it (its place,
  v1.0 §11 (5)), and the window's report gives its sha256 and line count.
- **The commit, v2:132's step 10** ("LOCK-s v1.0 with D_s."), by path, by D_s 2026-12-31 (v1.0 §3), on the PI's
  routing: `LOCK-s.md` becomes this file as the seat's read leaves it, of record from that commit, and the entry
  names its sha256 (v1.0 §4). At the commit the status line above (this file's lines 3–4) becomes these two lines
  (Code's words, for the seat to set, as LOCK-n v1.0's were, LOCK-n.md:376–377):

  ```text
  **Status: LOCK-s v1.0 — COMMITTED at PROPOSAL-s v0.2 §8 step 10 (commit named in its entry), by D_s 2026-12-31;
  of record from that commit, superseding LOCK-s v0.1; the lock the campaign follows.**
  ```

  The drafting paragraph below it stays as history.
- **Then the campaign's launch set** (rt:36–37, item 6): the chain's v2 with its own names, the cap line's check, the
  admits, the classes, the join and the captures' copy at the close, frozen before the sitting. The chain's v2 runs
  the restart test and `campaign`, not the v0.1 stages (v1.0 §12).
- **Then the campaign's sitting** on the PI's word (v1.0 §8; v2:132's step 11), G-READ-s from the captures (step
  12), and VERDICTS with the seat's full read (step 13).

---

Where v0.1's text below, or the text it carries, differs from v1.0, v1.0 is of record (as LOCK-n v1.0 ends its
part, LOCK-n.md:393–394).

````

### hashes.spec

````text
# id ⟫ repository-relative path [⟫ pinned sha256: the file may be untracked, its bytes must hash to the pin]
lock01 ⟫ LOCK-s.md
v2 ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md
wf ⟫ WORKFLOW.md
drv ⟫ scripts/s_sessions.py
anl ⟫ scripts/s_analyze.py
sch ⟫ valence_core/s/schema.py
run ⟫ valence_core/s/runner.py
sel ⟫ valence_core/s/selftest.py
ids ⟫ data/s/ids/MANIFEST.json
seat ⟫ results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ cd5b8caa189d12da861805be353620f8e7b168395e0689c4f9bf8134e89f3df8
r11a ⟫ results/raw/2026-12-11_s-lock-v0_1-committed-close-read_design-to-code_answers.md
r11b ⟫ results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md
r12 ⟫ results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md
rk ⟫ results/raw/2026-12-12_s-step8-kit-read-and-three-flags_design-to-code_answers.md
pw ⟫ results/raw/2026-12-18_s-s8-sitting1_pi-words.md
art ⟫ results/raw/2026-12-17_respawn_s8-box-r1_determinism_base-new-json.txt
rr ⟫ results/raw/2026-12-17_s-s8-sitting1_restart-record.md
site ⟫ results/raw/2026-12-17_s-s8-chain-v1_site-site.json
second ⟫ results/raw/2026-12-17_s-s8-chain-v1_site-second.json
grep ⟫ results/raw/2026-12-17_s-s8-chain-v1_gtime-gtime_report.json
gsum ⟫ results/raw/2026-12-17_s-s8-chain-v1_gtime-gtime_summary.json
gcb ⟫ results/raw/2026-12-17_s-s8-chain-v1_gtime-copyback.sha256
gend ⟫ results/raw/2026-12-17_s-s8-chain-v1_gtime-gtime.end
gver ⟫ results/raw/2026-12-17_s-s8-chain-v1_gver-gver.json
cout ⟫ results/raw/2026-12-17_s-s8-chain-v1_chain_v1_out.txt
hlog ⟫ results/raw/2026-12-17_s-s8-chain-v1_hashes.log
w3rep ⟫ results/raw/2026-12-13_s-step8-w3_report.md
set_chain ⟫ results/raw/2026-12-13_s-s8-set-v1_chain_s8_v1.sh
set_man ⟫ results/raw/2026-12-13_s-s8-set-v1_chain_manifest_v1.txt
set_hash ⟫ results/raw/2026-12-13_s-s8-set-v1_chain_hashes_v1.txt
set_cmd ⟫ results/raw/2026-12-13_s-s8-set-v1_chain_cmd_v1.txt
set_files ⟫ results/raw/2026-12-13_s-s8-set-v1_chain_files_v1.txt
set_join ⟫ results/raw/2026-12-13_s-s8-set-v1_join_s8_v1.sh
set_note ⟫ results/raw/2026-12-13_s-s8-set-v1_chain_note_v1.md
lockn ⟫ LOCK-n.md
v01draft ⟫ results/raw/2026-12-07_s-lock-v0_1_draft-1.md
rt ⟫ results/raw/2026-12-19_s-sitting1-read_pi-routing.md
````

### quotes.spec

````text
# id ⟫ path (@R367: RESULTS.md at 367f2dc, the checked copy) ⟫ from ⟫ to ⟫ start ⟫ end (= : start alone)
wf43 ⟫ WORKFLOW.md ⟫ 43 ⟫ 43 ⟫ re-issued above the prior version's text kept verbatim ⟫ =
wf43b ⟫ WORKFLOW.md ⟫ 43 ⟫ 43 ⟫ its sha256 is the stage's ⟫ the entry names it
r11a47 ⟫ results/raw/2026-12-11_s-lock-v0_1-committed-close-read_design-to-code_answers.md ⟫ 47 ⟫ 47 ⟫ the seat's default taken as the PI's word by the routing's signature, no other figure written ⟫ =
r11b30 ⟫ results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md ⟫ 30 ⟫ 30 ⟫ v1.0 writes the figure beside the campaign's ⟫ =
r11b7 ⟫ results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md ⟫ 7 ⟫ 7 ⟫ N2 goes to LOCK-s v1.0 as the runner's invariant ⟫ =
r12_44 ⟫ results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md ⟫ 44 ⟫ 44 ⟫ G-TIME-s's entry shows own_X per form beside it ⟫ =
r12_45 ⟫ results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md ⟫ 45 ⟫ 45 ⟫ accepted as the formula of record ⟫ =
r12_45b ⟫ results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md ⟫ 45 ⟫ 45 ⟫ The PI's cap rests on the summary's numbers under this formula ⟫ =
r12_43 ⟫ results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md ⟫ 43 ⟫ 43 ⟫ v1.0's draft carries the three with the analyzer's and the ids manifest's ⟫ =
sit58q ⟫ results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 58 ⟫ 58 ⟫ About 15 h of wall time for the campaign's sitting ⟫ =
sit50 ⟫ results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 50 ⟫ 50 ⟫ A committed path is of record; nothing moves ⟫ =
run_eval ⟫ valence_core/s/runner.py ⟫ 160 ⟫ 170 ⟫ the arm of the read it fired at ⟫ =
run_mod ⟫ valence_core/s/runner.py ⟫ 28 ⟫ 40 ⟫ the arms with a trial in the tile, and the firing read's ⟫ =
sel_case ⟫ valence_core/s/selftest.py ⟫ 760 ⟫ 766 ⟫ and the firing read's ⟫ =
rk8 ⟫ results/raw/2026-12-12_s-step8-kit-read-and-three-flags_design-to-code_answers.md ⟫ 8 ⟫ 8 ⟫ LOCK-s v1.0 carries D3's sentence of record so the key reads from the lock ⟫ =
r12d3 ⟫ results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md ⟫ 35 ⟫ 35 ⟫ each comparison bitwise equal where it compares computations of one kind, and within n's bound for (a) ⟫ =
r12std ⟫ results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md ⟫ 42 ⟫ 42 ⟫ each strikable until LOCK-s v1.0, which records their standing ⟫ =
pw46 ⟫ results/raw/2026-12-18_s-s8-sitting1_pi-words.md ⟫ 46 ⟫ 46 ⟫ Yes, auto-stop the pod after a clean copy-back. Put it on record ⟫ =
relay ⟫ @R367 ⟫ 59 ⟫ 70 ⟫ from the next sitting on ⟫ each sitting's grant quotes the words.
r2428 ⟫ @R367 ⟫ 2428 ⟫ 2428 ⟫ lock_sha256 is the committed file's sha256 ⟫ =
v01_1189 ⟫ LOCK-s.md ⟫ 1188 ⟫ 1189 ⟫ within the pod budget of 8 h ⟫ =
v01_1187 ⟫ LOCK-s.md ⟫ 1188 ⟫ 1188 ⟫ which the coordinating session's window for it names on the PI's word ⟫ =
v01_565 ⟫ LOCK-s.md ⟫ 564 ⟫ 566 ⟫ accepted as declared, strikable until LOCK-s v1.0 ⟫ =
r12473 ⟫ @R367 ⟫ 12473 ⟫ 12473 ⟫ unchanged until step 13's commit places the draft's bytes over it by path ⟫ =
v01_726 ⟫ LOCK-s.md ⟫ 726 ⟫ 726 ⟫ The runner reads it there and nowhere else ⟫ =
sit67 ⟫ results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 67 ⟫ 67 ⟫ the readings accepted strikable until v1.0, now standing ⟫ =
v01_285 ⟫ LOCK-s.md ⟫ 284 ⟫ 285 ⟫ at the runner's start (runner.py:232–234), just after `check_identity` ⟫ =
v01_748 ⟫ LOCK-s.md ⟫ 748 ⟫ 748 ⟫ the cap read once, at `runner.py:237`, with no caller field ⟫ =
r11b17 ⟫ results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md ⟫ 17 ⟫ 17 ⟫ at a pinned stage `weights_sha256` is a sha64 and `cap_ms` an integer ⟫ =
rt35d ⟫ results/raw/2026-12-19_s-sitting1-read_pi-routing.md ⟫ 35 ⟫ 35 ⟫ by D_s 2026-12-31 ⟫ =
````

### blocks.spec

````text
# id ⟫ path ⟫ from ⟫ to ⟫ prefix (_ a space; - none)
v2_80 ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 80 ⟫ 80 ⟫ __>_
v2_82 ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 82 ⟫ 82 ⟫ __>_
sit59 ⟫ results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 59 ⟫ 59 ⟫ __>_
sit58 ⟫ results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 58 ⟫ 58 ⟫ __>_
sit60 ⟫ results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 60 ⟫ 60 ⟫ __>_
sit51 ⟫ results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 51 ⟫ 51 ⟫ __>_
list ⟫ results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 61 ⟫ 69 ⟫ __>_
r11b29 ⟫ results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md ⟫ 29 ⟫ 29 ⟫ __>_
r11b25 ⟫ results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md ⟫ 25 ⟫ 25 ⟫ __>_
caplock ⟫ scripts/s_sessions.py ⟫ 122 ⟫ 138 ⟫ -
formula ⟫ scripts/s_sessions.py ⟫ 556 ⟫ 574 ⟫ -
tiny ⟫ scripts/s_sessions.py ⟫ 523 ⟫ 527 ⟫ -
rt29 ⟫ results/raw/2026-12-19_s-sitting1-read_pi-routing.md ⟫ 29 ⟫ 43 ⟫ -
rt64 ⟫ results/raw/2026-12-19_s-sitting1-read_pi-routing.md ⟫ 64 ⟫ 64 ⟫ -
````

### cites.spec

````text
# path (@R367: RESULTS.md at 367f2dc, the checked copy) ⟫ line ⟫ a fixed string the line holds
@R367 ⟫ 419 ⟫ **s steps 8 and 9 — sitting 1 on
@R367 ⟫ 753 ⟫ LOCK-s v1.0's draft by D_s 2026-12-31
@R367 ⟫ 2412 ⟫ **Code's readings,** declared in W1's request ((1)–(12))
@R367 ⟫ 2425 ⟫ New in W1': a fault
@R367 ⟫ 2428 ⟫ the boot id declined (finding 4).
@R367 ⟫ 2440 ⟫ v1.0's names (review 1's finding 6)
@R367 ⟫ 2441 ⟫ and the driver's sha256s whole
@R367 ⟫ 2460 ⟫ The outputs by box path and class
@R367 ⟫ 2465 ⟫ logs are W3's.
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 36 ⟫ **Flags 1–9**
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 37 ⟫ 1. C and D under the direction
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 44 ⟫ 8. **Ruled — the screen is the form.**
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 45 ⟫ 9. The clean check
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 50 ⟫ 1. **The files under `results/raw/`
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 51 ⟫ 2. **The `.gitignore` finding
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 54 ⟫ **The arrays stay on the volume**
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 69 ⟫ Nothing else of v0.1 changes.
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 105 ⟫ 2. W3's nine flags
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 106 ⟫ 3. The sitting's five flags
results/raw/2026-12-12_s-step8-kit-read-and-three-flags_design-to-code_answers.md ⟫ 7 ⟫ **The kit's commit stands as committed**
results/raw/2026-12-12_s-step8-kit-read-and-three-flags_design-to-code_answers.md ⟫ 33 ⟫ **Flag 1, the pause lines
results/raw/2026-12-12_s-step8-kit-read-and-three-flags_design-to-code_answers.md ⟫ 35 ⟫ **Flag 2, `site.json`'s "equal"
results/raw/2026-12-12_s-step8-kit-read-and-three-flags_design-to-code_answers.md ⟫ 36 ⟫ **Flag 3, the three mutants — accepted.**
results/raw/2026-12-12_s-step8-kit-read-and-three-flags_design-to-code_answers.md ⟫ 41 ⟫ **Ruled: the report's class is D2's in every end**
results/raw/2026-12-12_s-step8-kit-read-and-three-flags_design-to-code_answers.md ⟫ 43 ⟫ **The join (a):**
results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md ⟫ 7 ⟫ **The BUILD stands as committed**
results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md ⟫ 9 ⟫ **Code's readings** (1)–(12)
results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md ⟫ 42 ⟫ **Code's readings (1)–(12)**
results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md ⟫ 43 ⟫ **Finding 6**
results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md ⟫ 44 ⟫ **D1's fresh pair**
results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md ⟫ 45 ⟫ `PROJECTION_OF` and `PROJECTION_FORMULA`
results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md ⟫ 46 ⟫ **The launch set's forms**
results/raw/2026-12-11_s-lock-v0_1-committed-close-read_design-to-code_answers.md ⟫ 8 ⟫ **The six readings are of record
results/raw/2026-12-11_s-lock-v0_1-committed-close-read_design-to-code_answers.md ⟫ 49 ⟫ LOCK-s v1.0 writes the six in its text with the HOLEs filled
results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md ⟫ 25 ⟫ **The HOLEs** of LOCK-s §8 fill from these
results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md ⟫ 34 ⟫ three keys, named and pinned in the BUILD's entry and in v1.0
PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 33 ⟫ the pod budget **8 h**
PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 94 ⟫ **Unit outcome first.**
PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 125 ⟫ **7.4 The Clock.**
PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 132 ⟫ 10. LOCK-s v1.0 with D_s.
PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 132 ⟫ 11. The campaign within one pod session
LOCK-s.md ⟫ 3 ⟫ **Status: LOCK-s v0.1
LOCK-s.md ⟫ 4 ⟫ until LOCK-s v1.0 supersedes it at §8 step 10.**
LOCK-s.md ⟫ 551 ⟫ `scripts/s_analyze.py` | `a3708492443c3974447cfe06036b31dc74264314ed929513a9bfaeefd8cad593`
LOCK-s.md ⟫ 564 ⟫ So, beside the artifact's sha256
LOCK-s.md ⟫ 566 ⟫ v1.0.** ans:37–42, verbatim:
LOCK-s.md ⟫ 599 ⟫ **Unit outcome first.**
LOCK-s.md ⟫ 667 ⟫ IDENTITY_SCHEMA = "s-identity-v2"
LOCK-s.md ⟫ 693 ⟫ IDENTITY_KEYS = (
LOCK-s.md ⟫ 696 ⟫ "closure_sha256", "lock_sha256", "backend_identifier", "pod_id", "cap_ms")
LOCK-s.md ⟫ 722 ⟫ > 2. **(c)'s rule, for the command:**
LOCK-s.md ⟫ 724 ⟫ > 3. **Required at a stage of record from step 8, not now.**
LOCK-s.md ⟫ 741 ⟫ > 1. **The stage identity has no weights sha256**
LOCK-s.md ⟫ 743 ⟫ **HOLE, filled at step 8:**
LOCK-s.md ⟫ 745 ⟫ which the campaign's command takes from the lock its identity pins, v1.0's
LOCK-s.md ⟫ 752 ⟫ otherwise LOCK-s v1.0 records the invariant as the runner's
LOCK-s.md ⟫ 760 ⟫ **N5 — a CAP is final under its lock.**
LOCK-s.md ⟫ 766 ⟫ So this lock writes: the end states that refuse a further invocation are COMPLETE and CAP; PAUSE resumes on a
LOCK-s.md ⟫ 767 ⟫ ruling; a CAP is final under its lock
LOCK-s.md ⟫ 799 ⟫ **The package as it stands at this lock,**
LOCK-s.md ⟫ 801 ⟫ 0fead8c7f27330505338eed21343f7af11c3d562089b4058c1d4fda9e7844ad1
LOCK-s.md ⟫ 806 ⟫ ./valence_core/s/__init__.py
LOCK-s.md ⟫ 817 ⟫ ./scripts/s_sessions.py
LOCK-s.md ⟫ 824 ⟫ 0fead8c7f27330505338eed21343f7af11c3d562089b4058c1d4fda9e7844ad1 package valence_core/s
LOCK-s.md ⟫ 825 ⟫ valence_core/__init__.py
LOCK-s.md ⟫ 835 ⟫ valence_core/session_e2a.py
LOCK-s.md ⟫ 842 ⟫ data/s/ids/MANIFEST.json
LOCK-s.md ⟫ 844 ⟫ data/s/ids/segments.json
LOCK-s.md ⟫ 957 ⟫ **7.4 The Clock.**
LOCK-s.md ⟫ 961 ⟫ the pod budget **8 h**
LOCK-s.md ⟫ 963 ⟫ D_s is 2026-12-31; LOCK-s v1.0's committer date decides
LOCK-s.md ⟫ 1146 ⟫ ```text
LOCK-s.md ⟫ 1147 ⟫ lock: LOCK-s v0.1
LOCK-s.md ⟫ 1150 ⟫ The analyzer's `verdicts` reads the lock
LOCK-s.md ⟫ 1152 ⟫ writes its own line.
LOCK-s.md ⟫ 1156 ⟫ lock_sha, asha = _sha(lbytes), analyzer_sha256()
LOCK-s.md ⟫ 1161 ⟫ raise AnlRefusal(f"REFUSED: the lock: {probs}")
LOCK-s.md ⟫ 1165 ⟫ def lock_names(text: str, value: str) -> bool:
LOCK-s.md ⟫ 1170 ⟫ def lock_problems(text: str, asha: str) -> list[str]:
LOCK-s.md ⟫ 1178 ⟫ return p
LOCK-s.md ⟫ 1181 ⟫ ## §16. Code's readings in this draft, and what v0.1's commit closes
LOCK-s.md ⟫ 1192 ⟫ **(b) `weights_sha256` and the identity's name.**
LOCK-s.md ⟫ 1198 ⟫ so either name lands in the package alone.
LOCK-s.md ⟫ 1214 ⟫ **(f) n's clause kept in the code's text.**
LOCK-s.md ⟫ 1216 ⟫ selftest.py:721
LOCK-s.md ⟫ 1217 ⟫ No change.
LOCK-s.md ⟫ 1257 ⟫ ## §18. What follows
LOCK-s.md ⟫ 1259 ⟫ v2:132, verbatim
LOCK-s.md ⟫ 1271 ⟫ and fix the rest.
LOCK-n.md ⟫ 23 ⟫ placed untracked at root under the lock's name
LOCK-n.md ⟫ 376 ⟫ **Status: LOCK-n v1.0 — COMMITTED
LOCK-n.md ⟫ 377 ⟫ commit, superseding LOCK-n v0.1.**
LOCK-n.md ⟫ 393 ⟫ Where v0.1's text below, or the text it carries, differs from v1.0, v1.0 is of record
LOCK-n.md ⟫ 394 ⟫ part, LOCK-m-F3.md:321).
@R367 ⟫ 2344 ⟫ `s-gtime|A+B` draws sessions 2, 150, 30, 139,
@R367 ⟫ 2345 ⟫ 39 and 58 (six (A, B) pair units)
results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md ⟫ 35 ⟫ The capture arrays stay on the volume.
@R367 ⟫ 12470 ⟫ **The placement, answered:** the PI's "New untracked file" (2026-11-22)
@R367 ⟫ 12471 ⟫ untracked LOCK-n-v1.0-draft.md, or over LOCK-n.md?
@R367 ⟫ 12472 ⟫ the draft untracked at the root as `LOCK-n-v1.0-draft.md`
LOCK-s.md ⟫ 741 ⟫ 1. **The stage identity has no weights sha256**
LOCK-s.md ⟫ 739 ⟫ **The weights sha256** (bld:35), verbatim:
LOCK-s.md ⟫ 722 ⟫ **(c)'s rule, for the command:**
LOCK-s.md ⟫ 551 ⟫ `scripts/s_analyze.py`
LOCK-s.md ⟫ 545 ⟫ ## §7. The analyzer and every bar
LOCK-s.md ⟫ 1192 ⟫ **(b) `weights_sha256` and the identity's name.**
LOCK-s.md ⟫ 1150 ⟫ The analyzer's `verdicts` reads the lock the campaign's identity names
LOCK-s.md ⟫ 1152 ⟫ s has no route line
results/raw/2026-12-11_s-lock-v0_1-committed-close-read_design-to-code_answers.md ⟫ 47 ⟫ the seat's default taken as the PI's word by the routing's signature, no other figure written
results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md ⟫ 29 ⟫ **Accepted as proposed:** one whole line `cap_ms: <digits>`
results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md ⟫ 30 ⟫ v1.0 writes the figure beside the campaign's
results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md ⟫ 7 ⟫ **Q1 — one form, `s-identity-v3`, by (ii).**
results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md ⟫ 7 ⟫ N2 goes to LOCK-s v1.0 as the runner's invariant
results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md ⟫ 35 ⟫ each comparison bitwise equal where it compares computations of one kind, and within n's bound for (a)
results/raw/2026-12-12_s-step8-kit-read-and-three-flags_design-to-code_answers.md ⟫ 8 ⟫ **2 — accepted as declared;** LOCK-s v1.0 carries D3's sentence of record
results/raw/2026-12-12_s-step8-kit-read-and-three-flags_design-to-code_answers.md ⟫ 8 ⟫ a pause is ruled from the report, the raw's per-call line at that launch index and the lock's bounds
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 107 ⟫ 4. **The cap:** `cap_ms: 28800000`
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 108 ⟫ 5. **LOCK-s v1.0:** n-build drafts it from v0.1
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 109 ⟫ 6. The campaign's launch set after v1.0's draft
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 112 ⟫ 7. **The campaign's sitting — the PI's amendment of v0.2 §0.9 (5):**
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 58 ⟫ **What G-TIME-s says.**
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 59 ⟫ **The cap — the seat's default, under the cap principle: `cap_ms: 28800000`.**
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 60 ⟫ **The wall time — for the PI, v0.2 §2.6's ask.**
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 61 ⟫ **LOCK-s v1.0 — n-build's draft from v0.1's committed text
LOCK-s.md ⟫ 1148 ⟫ ```
LOCK-s.md ⟫ 1188 ⟫ which the coordinating session's window for it names on the PI's word
LOCK-s.md ⟫ 1189 ⟫ pod budget of 8 h (v2:33 (5))
LOCK-s.md ⟫ 565 ⟫ **accepted as declared, strikable until LOCK-s
LOCK-s.md ⟫ 1214 ⟫ (runner.py:159–160)
LOCK-s.md ⟫ 1215 ⟫ (runner.py:33–34)
PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 64 ⟫ copy-back of the captures
PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 64 ⟫ ≈ 14 min at 15.5 MB/s
PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 80 ⟫ **LOCK-s v1.0.** Projections, the cap, D_s, the hashes.
PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 82 ⟫ **The campaign.** One pod session, all arms, no looks
results/raw/2026-12-12_s-step8-kit-read-and-three-flags_design-to-code_answers.md ⟫ 35 ⟫ for (a), "equal" means the shapes agree and the largest absolute deviation is finite and at most `TINY_BOUND`
# the values-check's dispositions (vc/report_v1.md): items 57, 58, observations 4 and 6
results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md ⟫ 36 ⟫ `site`, the fourth box command beside `gver`, `gtime` and `campaign`
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 67 ⟫ 6. the readings accepted strikable until v1.0, now standing
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 97 ⟫ v1.0's draft read against v0.1 and §4's list
LOCK-s.md ⟫ 95 ⟫ Anchors are at HEAD `87e8bcd`; `path:N` is line N of that file there.
LOCK-s.md ⟫ 661 ⟫ **The forms' names** (schema.py:39–45; runner.py:75–78):
LOCK-s.md ⟫ 686 ⟫ **The identity's keys,** with `cap_ms` (schema.py:590–597):
LOCK-s.md ⟫ 699 ⟫ What a stage of record must hold (schema.py:649–662):
LOCK-s.md ⟫ 710 ⟫ for k in ("ids_manifest_sha256", "package_sha256", "closure_sha256", "lock_sha256", "backend_identifier",
LOCK-s.md ⟫ 713 ⟫ _fail(where, f"{k} is not set at a stage of record")
LOCK-s.md ⟫ 716 ⟫ ```
LOCK-s.md ⟫ 726 ⟫ The runner reads it there and nowhere else (runner.py:230–237):
LOCK-s.md ⟫ 737 ⟫ ```
LOCK-s.md ⟫ 744 ⟫ the box's pins, with which the box's commands are built (s_sessions.py:14–15; bld:35)
LOCK-s.md ⟫ 750 ⟫ **N1** (R:1094–1097): nothing asserts that the identity the runner holds and the one the store holds
LOCK-s.md ⟫ 1203 ⟫ (`time` is one: schema.py:45, :657–660)
LOCK-s.md ⟫ 1208 ⟫ G-VER (s)'s command is built at step 8 (s_sessions.py:14)
LOCK-s.md ⟫ 1253 ⟫ the lock's pins (schema.py:668): one whose run order differed
LOCK-s.md ⟫ 1265 ⟫ the box's commands, `gver`, `gtime` and `campaign` (s_sessions.py:14–15)
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 40 ⟫ 4. **Ruled, as drafted:** a `gtime.end` that exists, of any form
LOCK-s.md ⟫ 284 ⟫ answer (`stream_known_answer`) is asserted in `fid_sample` before its draws (plans.py:73–75) and at the runner's
LOCK-s.md ⟫ 286 ⟫ it (schema.py:661–662), as the store's call does (records.py:108).
LOCK-s.md ⟫ 748 ⟫ (2) the cap read once, at `runner.py:237`, with no caller field
results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md ⟫ 17 ⟫ **Ruled: one form, `s-identity-v3`, by (ii).**
results/raw/2026-12-19_s-sitting1-read_pi-routing.md ⟫ 23 ⟫ 2. W3's flags 1–9 accepted as declared
results/raw/2026-12-19_s-sitting1-read_pi-routing.md ⟫ 26 ⟫ the join re-run on the laptop.
results/raw/2026-12-19_s-sitting1-read_pi-routing.md ⟫ 27 ⟫ 3. The sitting's flags:
results/raw/2026-12-19_s-sitting1-read_pi-routing.md ⟫ 28 ⟫ with the campaign's launch set;
results/raw/2026-12-19_s-sitting1-read_pi-routing.md ⟫ 29 ⟫ 4. THE CAP: cap_ms: 28800000
results/raw/2026-12-19_s-sitting1-read_pi-routing.md ⟫ 30 ⟫ 32,400,000 (2×, rounded up to the hour)].
results/raw/2026-12-19_s-sitting1-read_pi-routing.md ⟫ 31 ⟫ 5. LOCK-s v1.0: n-build drafts it from v0.1
results/raw/2026-12-19_s-sitting1-read_pi-routing.md ⟫ 34 ⟫ placed untracked for the seat's read
results/raw/2026-12-19_s-sitting1-read_pi-routing.md ⟫ 35 ⟫ by D_s 2026-12-31 [go].
results/raw/2026-12-19_s-sitting1-read_pi-routing.md ⟫ 36 ⟫ 6. The campaign's launch set after v1.0's draft
results/raw/2026-12-19_s-sitting1-read_pi-routing.md ⟫ 37 ⟫ frozen before the sitting [go].
results/raw/2026-12-19_s-sitting1-read_pi-routing.md ⟫ 40 ⟫ 7. THE CAMPAIGN'S SITTING, the PI's amendment of v0.2 §0.9 (5)'s 8 h budget
results/raw/2026-12-19_s-sitting1-read_pi-routing.md ⟫ 43 ⟫ committed and both sets are frozen.
results/raw/2026-12-19_s-sitting1-read_pi-routing.md ⟫ 64 ⟫ Route as given
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 99 ⟫ ## 9. Routing block for the PI
results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ⟫ 121 ⟫ PI: ___
@R367 ⟫ 2824 ⟫ **LOCK-s v0.1, go (2026-12-07):**
@R367 ⟫ 2829 ⟫ **The rider window (2026-12-07), on `87e8bcd`:**
@R367 ⟫ 3176 ⟫ each placed untracked on 2026-12-08
````

### citeinv.sh

````text
#!/bin/bash
# citeinv.sh -- every line citation typed in the template (outside fences, quotes and block tokens), each end of a
# range as its own (short form, line), against cites.spec's (path, line) pairs; prints the uncovered ones.
set -uo pipefail
export LC_ALL=C
D=$(cd "$(dirname "$0")" && pwd) || exit 2
T="$D/lock10.tmpl"
SEP=' ⟫ '
awk '/^ *```/ { f = !f; next } f { next } { s = $0; sub(/^ +/, "", s); if (s ~ /^>/ || s ~ /^[{][{]B:/) next; print }' "$T" |
  sed -E 's/[{][{][^}]*[}][}]/@TOK@/g' |
  awk '{ line = $0; last = ""
    while (match(line, /(R|E1|E2|sit|rt|raw11a|raw11b|raw12|rk|pw|v2|v01|WORKFLOW\.md|LOCK-n\.md|s_sessions\.py|schema\.py|runner\.py|selftest\.py|s_analyze\.py):[0-9]+(–[0-9]+)?|, :[0-9]+(–[0-9]+)?|and :[0-9]+(–[0-9]+)?|; :[0-9]+(–[0-9]+)?/)) {
      m = substr(line, RSTART, RLENGTH); line = substr(line, RSTART + RLENGTH)
      c = index(m, ":"); f = substr(m, 1, c - 1); r = substr(m, c + 1)
      if (f ~ /^(, |and |; )$/) f = last; else last = f
      n = split(r, e, "–"); print f "\t" e[1]; if (n == 2) print f "\t" e[2] } }' | sort -u > "$D/citeinv.tsv"
awk -v FS="$SEP" 'NF > 0 && $0 !~ /^#/ { print $1 "\t" $2 }' "$D/cites.spec" | sort -u > "$D/citecov.tsv"
map() { case "$1" in
  R|E1|E2) echo @R367 ;; sit) echo results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md ;;
  rt) echo results/raw/2026-12-19_s-sitting1-read_pi-routing.md ;;
  raw11a) echo results/raw/2026-12-11_s-lock-v0_1-committed-close-read_design-to-code_answers.md ;;
  raw11b) echo results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md ;;
  raw12) echo results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md ;;
  rk) echo results/raw/2026-12-12_s-step8-kit-read-and-three-flags_design-to-code_answers.md ;;
  pw) echo results/raw/2026-12-18_s-s8-sitting1_pi-words.md ;; v2) echo PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ;;
  v01) echo LOCK-s.md ;; WORKFLOW.md|LOCK-n.md) echo "$1" ;; s_sessions.py|s_analyze.py) echo "scripts/$1" ;;
  schema.py|runner.py|selftest.py) echo "valence_core/s/$1" ;; *) echo "?$1" ;; esac; }
n=0; u=0
while IFS=$'\t' read -r f l; do
  n=$((n + 1)); p=$(map "$f")
  # v0.1's own anchors, typed as v0.1 cited them (v01:1214–1216), are checked there, not at this HEAD
  case "$f:$l" in runner.py:159|runner.py:160) p=LOCK-s.md; l=1214 ;; runner.py:33|runner.py:34) p=LOCK-s.md; l=1215 ;;
    selftest.py:721) p=LOCK-s.md; l=1216 ;; esac
  if ! awk -F'\t' -v p="$p" -v l="$l" '$1 == p && $2 == l { x = 1 } END { exit !x }' "$D/citecov.tsv"; then
    u=$((u + 1)); printf 'UNCOVERED %s:%s\n' "$f" "$l"; fi
done < "$D/citeinv.tsv"
echo "typed citations (each range end apart) $n; uncovered $u"
````

### vc/anchors2.sh

````text
#!/bin/bash
# lock10/vc/anchors2.sh <work dir> -- every anchor v0.1 gives into the four files step 8 changed (schema.py,
# runner.py, selftest.py under valence_core/s/; scripts/s_sessions.py), outside blockquote lines: an explicit
# "file:N" or "file:N–M", or a continuation (", :N", "; :N", "and :N") of the line's last prefix when that prefix is
# one of the four; a prefix with a path ("n/schema.py") is another unit's file and is left out. v0.1's anchors are at
# `87e8bcd` (v01:95). For each anchor, the cited lines at 87e8bcd against the same lines at HEAD: EQUAL; else MOVED
# (the 87e8bcd block whole at other lines of HEAD's file, each place listed) or CHANGED (whole nowhere). Prints one
# line per anchor, "v01:LN FILE:RANGE VERDICT", then a count line; no line of any file printed. git show <rev>:<path>
# is outside item 1's literal (declared). No interpreter. No identifier in this file.
set -uo pipefail
export LC_ALL=C
OUT=${1:?work dir}
R="$HOME/Documents/code/jspace-lab"
O=87e8bcd
mkdir "$OUT" || exit 2
path_of() { case "$1" in s_sessions.py) echo scripts/s_sessions.py ;; *) echo "valence_core/s/$1" ;; esac; }
for f in schema.py runner.py selftest.py s_sessions.py; do
  p=$(path_of "$f")
  git -C "$R" show "$O:$p" > "$OUT/old_$f" || exit 2
  cp "$R/$p" "$OUT/new_$f" || exit 2
done
awk '{ t = $0; sub(/^ +/, "", t); if (t ~ /^>/) next
  s = $0; last = ""
  while (match(s, /([A-Za-z0-9_.\/-]+|, |and |; ):[0-9]+(–[0-9]+)?/)) {
    m = substr(s, RSTART, RLENGTH); s = substr(s, RSTART + RLENGTH)
    c = index(m, ":"); f = substr(m, 1, c - 1); r = substr(m, c + 1)
    if (f == ", " || f == "and " || f == "; ") f = last; else last = f
    if (f ~ /^(schema|runner|selftest|s_sessions)\.py$/) print NR "\t" f "\t" r } }' "$R/LOCK-s.md" > "$OUT/anchors.tsv" \
  || exit 2
n=0; ne=0; nm=0; nc=0
while IFS=$'\t' read -r ln f r; do
  s=${r%%–*}; e=${r#*–}; [ "$e" = "$r" ] && e=$s
  len=$(( e - s + 1 )); [ "$len" -ge 1 ] || { echo "ANCHORS FAIL: v01:$ln $f:$r is not a range"; exit 1; }
  sed -n "${s},${e}p" "$OUT/old_$f" > "$OUT/ob"; sed -n "${s},${e}p" "$OUT/new_$f" > "$OUT/nb"
  [ "$(wc -l < "$OUT/ob" | tr -d ' ')" = "$len" ] || { echo "ANCHORS FAIL: v01:$ln $f:$r runs past the file"; exit 1; }
  if cmp -s "$OUT/ob" "$OUT/nb"; then v=EQUAL; ne=$((ne + 1)); else
    first=$(head -n 1 "$OUT/ob"); at=""
    for c in $(/usr/bin/grep -n -x -F -e "$first" "$OUT/new_$f" | cut -d: -f1); do
      if sed -n "${c},$(( c + len - 1 ))p" "$OUT/new_$f" | cmp -s - "$OUT/ob"; then
        if [ "$len" = 1 ]; then at="$at $c"; else at="$at $c–$(( c + len - 1 ))"; fi
      fi
    done
    if [ -n "$at" ]; then v="MOVED$at"; nm=$((nm + 1)); else v=CHANGED; nc=$((nc + 1)); fi
  fi
  echo "v01:$ln $f:$r $v"; n=$((n + 1))
done < "$OUT/anchors.tsv"
echo "ANCHORS $n: EQUAL $ne, MOVED $nm, CHANGED $nc"
````

### vc/extract_vc10b.sh

````text
#!/bin/bash
# lock10/vc/extract_vc10b.sh <transcript line> <out name: report_<x>.md> -- extract_vc10.sh's method, for either
# record form a hand-back takes in the session's transcript: a user record (as check 1's: the plain
# origin.handbackReportText and the message, de-indented) or, when the app delivered the hand-back while the session
# was working, an attachment record of type queued_command (the attachment's plain origin.handbackReportText and two
# indented copies, its prompt and its origin.body, de-indented). Writes the report only if every copy agrees byte for
# byte, the text strictly between the brief's two marker lines, each line ending in a newline; checks its sha256
# against the report's own line, and keeps that line beside the report as <out>.stated. extract_vc10.sh stays as it
# extracted check 1's report. No interpreter but jq and shasum; writes vc/<out>, vc/<out>.stated and dot-files in
# vc/. Identifiers from the environment; no identifier in this file.
set -uo pipefail
P=$(printf '%s' "$HOME/Documents/code/jspace-lab" | tr '/' '-')
TX="$HOME/.claude/projects/$P/$CLAUDE_CODE_SESSION_ID.jsonl"
V=$(cd -P -- "$(dirname -- "$0")" && pwd -P) || exit 2
fail() { echo "FAIL: $*"; exit 1; }
n="${1:-}"; out="${2:-}"
[[ "$n" =~ ^[0-9]+$ ]] || fail "no transcript line given"
[[ "$out" =~ ^report_[A-Za-z0-9_]+\.md$ ]] || fail "the out name must be report_<x>.md"
[ -e "$V/$out" ] && fail "$out exists already"
[ -e "$V/$out.stated" ] && fail "$out.stated exists already"
BM='=====BEGIN VALUES-CHECK REPORT====='; EM='=====END VALUES-CHECK REPORT====='
rec() { sed -n "${n}p;${n}q" "$TX"; }
# (each copy below is written afresh by ">"; a user record has no third copy, and none is read)
case "$(rec | jq -r '.type')" in
  user)
    [ "$(rec | jq -r '.origin.kind // empty')" = peer ] || fail "line $n is not a hand-back"
    rec | jq -r '.origin.handbackReportText // empty' > "$V/.hb_plain.txt"
    rec | jq -r '.message.content | if type == "string" then . else empty end' > "$V/.hb_ind1.txt"
    copies="plain ind1"; echo "line $n: a user record (the plain text and the message)" ;;
  attachment)
    [ "$(rec | jq -r '.attachment.type // empty')" = queued_command ] || fail "line $n is not a queued command"
    [ "$(rec | jq -r '.attachment.origin.kind // empty')" = peer ] || fail "line $n is not a peer's"
    [ "$(rec | jq -r '.attachment.origin.handback // empty')" = true ] || fail "line $n is not a hand-back"
    rec | jq -r '.attachment.origin.handbackReportText // empty' > "$V/.hb_plain.txt"
    rec | jq -r '.attachment.prompt | if type == "string" then . else empty end' > "$V/.hb_ind1.txt"
    rec | jq -r '.attachment.origin.body | if type == "string" then . else empty end' > "$V/.hb_ind2.txt"
    copies="plain ind1 ind2"; echo "line $n: an attachment record (the plain text, the prompt and the body)" ;;
  *) fail "line $n is neither a user record nor an attachment record" ;;
esac
cut_report() {  # $1 = text file, $2 = out file, $3 = "plain" or "ind1" or "ind2"
  local b e nb ne
  [ -s "$1" ] || fail "no $3 text on line $n"
  nb=$(/usr/bin/grep -c -x -E "^ *$BM" "$1"); ne=$(/usr/bin/grep -c -x -E "^ *$EM" "$1")
  [ "$nb" = 1 ] && [ "$ne" = 1 ] || fail "$3 text: $nb begin lines and $ne end lines, not one each"
  b=$(/usr/bin/grep -n -x -E "^ *$BM" "$1" | cut -d: -f1); e=$(/usr/bin/grep -n -x -E "^ *$EM" "$1" | cut -d: -f1)
  [ "$b" -lt "$e" ] || fail "the markers out of order in $3 text"
  echo "$3 text: $(wc -l < "$1" | tr -d ' ') lines; the begin line $b, the end line $e"
  if [ "$3" = plain ]; then sed -n "$((b + 1)),$((e - 1))p" "$1" > "$2"
  else sed -n "$((b + 1)),$((e - 1))p" "$1" | sed -E 's/^  //' > "$2"; fi
  sed -n "$((e + 1)),\$p" "$1" | sed -E 's/^  //' | /usr/bin/grep -E '^report sha256: [0-9a-f]{64}$' > "$2.sha" \
    || fail "$3 text: no report sha256 line after the end line"
  [ "$(wc -l < "$2.sha" | tr -d ' ')" = 1 ] || fail "$3 text: more than one report sha256 line"
}
for c in $copies; do cut_report "$V/.hb_$c.txt" "$V/.rep_$c.txt" "$c"; done
for c in $copies; do
  [ "$c" = plain ] && continue
  cmp -s "$V/.rep_plain.txt" "$V/.rep_$c.txt" || fail "the plain and $c extractions differ"
  cmp -s "$V/.rep_plain.txt.sha" "$V/.rep_$c.txt.sha" || fail "the plain and $c sha256 lines differ"
done
echo "EQUAL: the $(printf '%s\n' $copies | wc -l | tr -d ' ') extractions, and their sha256 lines"
cp "$V/.rep_plain.txt" "$V/$out" || fail "copy"
cp "$V/.rep_plain.txt.sha" "$V/$out.stated" || fail "copy the stated line"
R="$V/$out"
h=$(shasum -a 256 < "$R" | cut -c1-64)
s=$(sed 's/^report sha256: //' "$V/$out.stated")
[ "$h" = "$s" ] || fail "the report's sha256 is not its stated one"
echo "the report's sha256 equals its stated one: $(echo "$h" | cut -c1-8)…$(echo "$h" | cut -c61-64)"
u="${HOME##*/}"; [ -n "$u" ] || fail "no home folder"
ID="claude-$(id -u)|$u|-[U]sers-|/[p]rivate/[A-Za-z0-9]|/[U]sers/[A-Za-z0-9]|[D]ocuments/|[t]oolu_[A-Za-z0-9]{6}"
ID="$ID|(^|[^0-9a-z])a[0-9a-f]{16}([^0-9a-z]|$)|@[a-z0-9.-]+\\.[a-z]{2,}|[l]ocal_[0-9a-f]"
IFS=- read -r -a sp <<< "$CLAUDE_CODE_SESSION_ID"
for x in "${sp[@]}"; do [ ${#x} -ge 8 ] && ID="$ID|$x"; done
echo "$out: $(wc -l < "$R" | tr -d ' ') lines; first line: $(head -n 1 "$R" | cut -c1-90)"
echo "tabs: $(/usr/bin/grep -c "$(printf '\t')" "$R")"
echo "residuals: $(/usr/bin/grep -c -i -E -e "$ID" "$R")"
echo "guard-marker text lines: $(/usr/bin/grep -c -i -E '[m]lx|[j]lens|[q]wen|[o]lmo|[i]pykernel' "$R")"
echo "interpreter-name lines: $(/usr/bin/grep -c -i -E '[p]ython' "$R")"
echo "EXTRACT PASS"
````
