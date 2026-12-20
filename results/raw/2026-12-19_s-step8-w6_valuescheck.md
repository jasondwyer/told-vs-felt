# s step 8, W6: the blind values-check of the entry and the message (code → design)

*n-build, assembled in scratch by `lock10/c10/tools/build_vcraw_c10.sh` (LOCK-s v1.0's commit kit; no interpreter
but `shasum`), with `build_vcraw10.sh`'s mask and checks, for one check. One blind values-check ran on 2026-12-19, a
subagent with no interpreter but `shasum`, writing no file, with the list of record's items 1–5 verbatim in its
prompt; nothing ran on a model. It read W6's entry and message drafts (`e3/E3_draft.md`, `cdf33758…d48b`, 15 lines;
`e3/msg_draft.txt`, `95ca9414…9f26`, 7 lines; paths in W6's kit folder) against the repository at `542ae06`; the
two logs by sha256, line counts and `grep -c` counts only; RESULTS.md at `367f2dc` (the copy, its blob checked);
and the kit's `fill_w6.sh` and `screen_w6.sh` (read, not run). Code disposed of its report (D1, below) before W6
was requested; no second check ran, so the dispositions were read by no blind check. W6's request, committed beside
this raw (`2026-12-19_s-step8-w6_request.md`), gives the check under THE VALUES-CHECK and the kit's sha256s under
THE KIT, the drafts and both scripts among them; W6's report, beside it too, gives the commit, `f09c89b`.*

The prompt is as sent: the Agent call's prompt (record 215332 of n-build's transcript), extracted by `jq -j` and
equal by `cmp` to the brief, `e3/vc/brief_e3_v1.txt` (`b348b915…803d`, 97 lines with no final newline, 10,947
bytes). It is masked by `build_vcraw10.sh`'s four rules and nothing else changed: `<scratch>`, Code's scratch
folder for the s track; `<repo>`, the repository's root; `<home>`, the home folder; `<tmp>`, the temporary folder's
per-user name. The mask changes 7 of its lines (4, 5, 10, 12, 16, 31 and 72); the masked prompt is `537ea714…d780`
(97 lines, 9,875 bytes), and the raw adds one newline at its end, where the prompt as sent has none. Its line 76
quotes the content-search pathspec of the list of record's item 3 as the brief gives it, whose last exclusion names
the unit's raws by the campaign folder's plain name; the mask leaves that line as it is.

The report is as returned, byte for byte, in a fence: the subagent returned it as text between two marker lines,
with the sha256 it computed for that text, and Code wrote it out from the hand-back (record 216369, a user record)
with `lock10/vc/extract_vc10b.sh` (`2d72c9f7…903b`, 78 lines; whole in LOCK-s v1.0's values-check raw, its T,
committed beside this raw), two ways that agree byte for byte, each equal to that sha256: `fa057d6c…135b`, 66
lines. Code's dispositions follow (`e3/vc/dispositions_e3_v1.md`, `56569b80…cf8f`, 66 lines), each item and
observation recounted at its source before it was applied.

## P1. Check 1's prompt, as sent (masked)

````text
You are a blind values-checker for a short entry and a commit message drafted for a research repository. You check values against their sources. You edit nothing and write no file.

THE DRAFTS, in Code's scratch:
- THE ENTRY: <scratch>/step8/w6/e3/E3_draft.md — 15 lines, sha256 cdf33758670f736fb986e93878c7b42067fd75ec788bf8ab92e47584ea20d48b.
- THE MESSAGE: <scratch>/step8/w6/e3/msg_draft.txt — 7 lines, sha256 95ca9414a9688414e674f999e670252a47809aa0444ce53b41c4c8f1c4119f26.
- Verify each sha256 and line count first (`shasum -a 256 < FILE`, `wc -l < FILE`).
- In both, `@NOTES@` stands for `542ae06`, the commit the entry's commit will sit on (a builder fills it in), and `@DATE@` for the commit window's PI date. Read them that way.
- The entry will go at the head of RESULTS.md's Log, in one commit of three paths: RESULTS.md and the two raws the entry names.

THE REPOSITORY: <repo>, at HEAD 542ae06 (542ae062a4ea64108e487e9cee28d1fa9d3206a7). Use `git -C <repo> …` or `( cd <repo> && … )`. If HEAD is not 542ae06, say so in the report, and where it matters check against 542ae06.

RESULTS.md at commit 367f2dc is copied to <scratch>/lock10/results_367f2dc.md.
- Before using the copy, check that `git -C <repo> rev-parse 367f2dc:RESULTS.md` equals `git -C <repo> hash-object <copy>`.
- In the entry, "R:N at `367f2dc`" means that copy's line N.

THE TWO LOGS: <scratch>/step8/w4/in/copy/gtime.log and <scratch>/step8/w4/in/copy/gtime.err, Code's copies, which the entry says are the two raws byte for byte.

YOUR TASK: check every value and claim in the entry and the message against its source, independently.

1. The two logs: each one's sha256, whole and as the entry abbreviates it (first 8 characters … last 4), and its line count.

2. The citations:
   - the seat's read of sitting 1 (results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md): its date, its §2, and flag 8 in that section (its line 44);
   - the PI's routing of it (results/raw/2026-12-19_s-sitting1-read_pi-routing.md): lines 23–26 as item 2 of the PI's block, the PI's words "Route as given" (its line 64), and that 542ae06 is the commit that added it (`git log -1 --format=%h -- <path>`; `git show --name-status --format=%h 542ae06`);
   - R:590–593 at `367f2dc`, and the words the entry quotes from there.

3. The names: the two raws' names against the form of 9b15b52's raws for the chain's top-level files (`git show --name-only --format= 9b15b52`), and that neither name is in HEAD's tree (`git ls-tree --name-only HEAD -- <path>`).

4. The record of the screen, the read and the join: n-build's close line on E2, committed in 542ae06, is RESULTS.md's lines 1037–1214 at HEAD. Check the entry's statements against it: both counts 0 in each file, the wider form 0, each file READ whole, the join re-run on the laptop's copies EQUAL. Check the screen's definition against the seat's raw line 44. You may count lines of the two logs yourself by that definition with `/usr/bin/grep -c` (counts only).

5. The entry's sentence on this commit's window (its first call runs the screen again over the same bytes; any count above 0 ends the window) describes a run that has not happened yet. Say whether its wording holds by construction: a count above 0 ends the window before anything is committed. You may read, not run, <scratch>/step8/w6/commit/fill_w6.sh and <scratch>/step8/w6/commit/screen_w6.sh.

6. The message: each claim, against the entry and its sources.

7. The form: lines over 118 characters in the entry (count characters, not bytes: the entry has multi-byte characters; `awk` and `cut -c` count bytes), tabs, trailing spaces; the entry's last line blank; the message ASCII, with no slash.

8. Anything else in either draft that is wrong, imprecise or could mislead.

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
  - Read only inside the repository and these scratch paths: <scratch>/step8/w6/ (the drafts and the two scripts named above), the two logs, and <scratch>/lock10/results_367f2dc.md. Never read anything else: no other home-folder paths, nothing beside the repository, and no app or memory folders.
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
  - The two logs: never print a line of either; sha256, line counts and `/usr/bin/grep -c` counts only.
  - `results/raw/2026-12-17_*` files: hash them and count their lines only.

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
Values-check of the entry draft (step8/w6/e3/E3_draft.md) and the message draft (step8/w6/e3/msg_draft.txt); scratch files are named from the session scratch's s/sbuild/ folder. E = entry line, M = message line. R:N = line N of lock10/results_367f2dc.md; HEAD:N = line N of RESULTS.md at HEAD. "The seat's raw" = results/raw/2026-12-19_s-sitting1-read-w3-flags-cap-and-v1_0-list_design-to-code_answers.md; "the routing raw" = results/raw/2026-12-19_s-sitting1-read_pi-routing.md; "the W4 raw" = results/raw/2026-12-19_s-step8-w4_windows.txt (sha256 3efbcbb5...4126, 3541 lines). "The two logs" = step8/w4/in/copy/gtime.log and gtime.err. @NOTES@ is read as 542ae06 and @DATE@ as the window's PI date. Quotations here drop markdown markup and write non-ASCII characters in ASCII (three dots for an ellipsis).

ITEMS

1. [pre] The entry draft's sha256 and length. Source: shasum -a 256 and wc -l: cdf33758670f736fb986e93878c7b42067fd75ec788bf8ab92e47584ea20d48b, 15 lines. CONFIRMED.
2. [pre] The message draft's sha256 and length. Source: the same: 95ca9414a9688414e674f999e670252a47809aa0444ce53b41c4c8f1c4119f26, 7 lines. CONFIRMED.
3. [pre] HEAD is 542ae06. Source: git rev-parse HEAD = 542ae062a4ea64108e487e9cee28d1fa9d3206a7. CONFIRMED.
4. [pre] The copy of RESULTS.md at 367f2dc. Source: git rev-parse 367f2dc:RESULTS.md and git hash-object of the copy, both b2ce32745b14d4b0cc6625cec9313cf4b4057c27; 50809 lines. CONFIRMED.
5. [E6] gtime.log's sha256, 70a3ddaf...58ea. Source: shasum -a 256 of the log, 70a3ddaf5e3cf70cd9056e2578dd89ffba3ff4bb636289fca40120f9d0b258ea; first 8 and last 4 by cut. CONFIRMED.
6. [E6] gtime.log, 247 lines. Source: wc -l, 247. CONFIRMED.
7. [E7] gtime.err's sha256, 2e47f093...8244. Source: shasum -a 256 of the log, 2e47f093518915d4a6e60cc0e1be810afc0424370008b4a25e3b57f7ff2c8244; first 8 and last 4 by cut. CONFIRMED.
8. [E7] gtime.err, 2 lines. Source: wc -l, 2. CONFIRMED.
9. [E1] "s step 8", the two files being G-TIME-s's logs, "READ at flag 8's screen and committed by path". Source: PROPOSAL-s-operant-in-bk-apparatus-v0_2.md line 132 (G-TIME-s in step 8; G-VER (s) is step 9); the seat's raw line 44 (G-TIME-s's .log and .err; "0 is READ, committed by path"); HEAD:1070-1071 and HEAD:1080. CONFIRMED.
10. [E2] The seat's read of sitting 1, PI date 2026-12-19. Source: the seat's raw line 3 ("Design seat, PI date 2026-12-19"); its sha256 cd5b8caa...3df8, 121 lines, its HEAD blob equal to the worktree file. CONFIRMED.
11. [E2] "its section 2 item 8". Source: the seat's raw line 33 opens section 2 (W3 recounted, its nine flags ruled); line 44 is item 8 of that section's numbered list, the ruling that the screen is the form. CONFIRMED.
12. [E2-E3] Item 2 of the PI's routing, lines 23-26 of the routing raw. Source: the routing raw; item 2 opens at line 23 and ends at line 26 (W3's flags; flag 4; flag 8's screen; "sitting 1's gtime.log and gtime.err READ at 0, committed, the join re-run on the laptop"); item 3 opens at line 27. CONFIRMED.
13. [E2] "Route as given". Source: the routing raw line 64 (with one leading space). CONFIRMED.
14. [E3] The routing raw committed in @NOTES@ (542ae06). Source: git log -1 --format=%h and git log --diff-filter=A on its path, both 542ae06; git show --name-status 542ae06 lists it with status A. CONFIRMED.
15. [E5] R:590-593 at 367f2dc. Source: the copy; lines 590-593 are one bullet of E2, which spans R:419-754 (head 419, last text line 753, 754 blank; the seat's raw line 3 gives the same span); R:594 opens the next bullet, "(f) The stop". The seat's raw line 44 cites the same bullet as E2:590-593. CONFIRMED.
16. [E5] The quoted words "Held, for the seat's word on W3's flag 8". Source: R:590, an exact substring (grep -c -F on that line: 1); the source goes on "(the coordinating session's answer 6.5): ...". CONFIRMED.
17. [E4] "which E2 held unopened". Source: R:590-592 ("Held ..."; "never opened by n-build, out of this commit"). CONFIRMED.
18. [E4; M3] The raws are byte for byte the copies W4 checked at the hand-over list's sha256s. Source: the W4 raw lines 553-555 (the held two copied by redirect to in/copy/ and "checked at the list's sha256 (copyin)"), line 856 ("COPY-IN: 54 of 54 files copied by redirect, each at the list's sha256"), lines 1066-1067 (the seal's full sha256s of in/copy/gtime.err and in/copy/gtime.log, equal to items 5 and 7) and lines 1590-1591; R:591. The two logs checked here sit in W4's folder and hash to the seal's values; fill_w6.sh lines 52-55 hold the kit's two files to the same full sha256s. CONFIRMED (wording: observation 1).
19. [E6-E7] Both raw names are free at HEAD. Source: git ls-tree --name-only HEAD on each path lists nothing; git ls-files results/raw holds no name ending in _gtime.log or _gtime.err; neither path is in the worktree. CONFIRMED.
20. [E7-E8] The names follow 9b15b52's form for the chain's top-level files. Source: git show --name-only 9b15b52, 67 paths: twelve top-level chain files named 2026-12-17_s-s8-chain-v1_<name> (_site.log, _site.err, _gver.log, _gver.err, _hashes.log, _hashes.err, _manifest.log, _selftest.log, _selftest.err, _chain.end, _chain_v1.exit, _chain_v1_out.txt) and ten subfolder files with a hyphen for the slash (for example _gtime-gtime.end); gtime.log and gtime.err are WORK top-level files in the chain's list (results/raw/2026-12-13_s-s8-set-v1_chain_files_v1.txt lines 11-12, beside site.* at 9-10 and gver.* at 13-14); the W4 raw line 545 gives the rule "2026-12-17_s-s8-chain-v1_<the box's name, its slashes as hyphens>". CONFIRMED.
21. [E9-E10] n-build's close line on E2, after E2's last line, committed in @NOTES@. Source: HEAD:1036 is E2's last text line (R:753); HEAD:1037-1214 is the bullet "Close (PI date 2026-12-19, ...), n-build's"; git blame -s over HEAD:1037-1214 gives 542ae06 for all 178 lines; HEAD:1215 opens the pod session's close line. CONFIRMED.
22. [E10] "both counts 0 in each file". Source: HEAD:1078, "0 and 0 in gtime.log, 0 and 0 in gtime.err". CONFIRMED.
23. [E10] "the wider form 0". Source: HEAD:1078-1079, "a wider form (...) also 0 in each". CONFIRMED.
24. [E10] "each file READ whole". Source: HEAD:1079-1083, "READ, whole, by cat, masked: gtime.log, 247 lines ...; gtime.err, 2 lines ...". CONFIRMED.
25. [E10-E11] "the join re-run on the laptop's copies EQUAL". Source: HEAD:1083-1087: re-run on W4's gtime.log and copyback.sha256 by the frozen join_s8_v1.sh, "JOIN s8 v1: EQUAL: 9 names ...", exit 0. CONFIRMED (observation 3).
26. [E10] The screen behind "both counts", against the seat's definition. Source: the seat's raw line 44 defines two counts: the lines holding rel/TAU anywhere but in the masked form " rel/TAU <blind> ms ", and the lines holding margin, pick, zone, absdiff or scale followed by a number. The close line (HEAD:1070-1079) records n-build's form of those two (a sed strip, then grep -c; at most four non-alphanumeric characters before the number, a sign or a point allowed) and a wider form of n-build's own, not the seat's; screen_w6.sh lines 17-20 implement the same four counts (a, b, wa, wb). CONFIRMED.
27. [E10; E12] My own counts by that definition. Source: C locale; a sed strip of the masked form (with and without its trailing space), then /usr/bin/grep -c: gtime.log a 0, b 0, wider rel-tau 0, wider five-words 0; gtime.err the same four 0. For the record, gtime.log holds 216 lines with the masked form and 216 with rel/TAU at all (HEAD:1080, "216 per-call lines"); gtime.err 0 and 0. CONFIRMED.
28. [E11-E12] The window sentence, judged by construction. Source: fill_w6.sh and screen_w6.sh, read, not run. screen_w6.sh exits 1 when any of a, b, wa or wb is above 0 in any file (its lines 23 and 25) and 2 on a missing file (line 16); fill_w6.sh line 58 turns any non-zero exit into "FAIL: a screen hit, or the screen failed: both logs held; a block to the seat" and exit 1, before the date is filled (line 64) and before E3_final.md, RESULTS_base.md, RESULTS_new.md, base.txt and origin.txt are written (lines 64-87); fill_w6.sh writes nothing in the repository at any point. A hit therefore stops call 1 before anything a commit needs is built, and the values stated (a, b, wa and wb 0 in each file) are the only ones with which call 1 passes. CONFIRMED by construction; that a FAIL ends the window, and that the commit call takes only this call 1's outputs, rest on the window's rule and the commit call, outside the two scripts (observations 2 and 5).
29. [E11] "in its first call". Source: fill_w6.sh's header, "W6, the two logs' commit window, call 1 (fill)"; the screen is its line 58, after the argument, kit-file, HEAD, origin/main, path and sha256 assertions. CONFIRMED.
30. [E11] "over these bytes". Source: fill_w6.sh lines 48-55 verify files.sha256 and hold the kit's two files to the full sha256s of items 5 and 7, then line 58 screens those same paths. CONFIRMED.
31. [E13] "Nothing else is in this commit: the two raws and this entry". Source: the commit does not exist and its staging call is not among the files I may read; fill_w6.sh asserts that paths.txt holds exactly RESULTS.md and the two raw paths (lines 37-41) and builds RESULTS_new.md as HEAD's RESULTS.md with the entry alone inserted at line 24 (lines 81-85), in agreement with the brief's three paths. NOT CHECKABLE.
32. [E13-E14] "Nothing ran on a model, the pod or the volume, and no interpreter ran". Source: a window not yet run. In the two scripts nothing touches a model, the pod or the volume and no guard-word interpreter starts; .git/hooks holds only .sample files and core.hooksPath is unset, so the commit starts no hook. NOT CHECKABLE (observation 4).
33. [E14] "Not pushed at commit; a push is the PI's word". Source: none yet; a future state. NOT CHECKABLE.
34. [M1] The subject: gtime.log and gtime.err; READ at flag 8's screen; committed by path; the seat's read of sitting 1, PI date 2026-12-19, its section 2 item 8; item 2 of the PI's routing; "Route as given". Source: as items 9-13. CONFIRMED (form: observation 6).
35. [M3] "byte for byte n-build's copies, which W4 checked in at the hand-over list's sha256s (70a3ddaf...58ea and 2e47f093...8244)". Source: HEAD:1074-1075 ("n-build's copies (W4's, at E2's sha256s ...)") and items 5, 7 and 18. CONFIRMED (observation 1).
36. [M3] "the entry at the Log's head names them". Source: E6-E7 name both paths; fill_w6.sh lines 78-85 put the entry at line 24, under the Log's heading (HEAD:22) and its blank line. CONFIRMED.
37. [M3] "recorded in n-build's close line on E2, committed in @NOTES@". Source: as item 21. CONFIRMED.
38. [M3] "this commit's window ran the screen again over the same bytes in its first call (0 in each file, the wider form 0)". Source: as items 28-30. CONFIRMED by construction.
39. [M5] "Nothing else: no other path, no line of RESULTS.md but the entry". Source: as item 31; the RESULTS.md half holds for RESULTS_new.md by construction (fill_w6.sh lines 81-85); the committed tree is not checkable. NOT CHECKABLE.
40. [M5] "Nothing ran on a model, the pod or the volume, and no interpreter ran. Not pushed at commit." Source: as items 32-33. NOT CHECKABLE.
41. [M7] The attribution trailer. Source: the form this session's attribution rule gives; it is the last line and the file ends with a newline. CONFIRMED.
42. [E1-E15] No line over 118 characters. Source: characters per line (UTF-8 continuation bytes removed before awk length; cross-checked by wc -m in a UTF-8 locale): the widest is 116 (line 4); line 1 is 112 and becomes 116 when @DATE@ (6 characters) gives way to a 10-character date; @NOTES@ and 542ae06 are both 7. Line 8 is 119 bytes but 111 characters, so a byte count would flag it falsely. CONFIRMED.
43. [E1-E15] No tabs or trailing spaces; last line blank. Source: grep -c: 0 tabs, 0 trailing spaces, 0 carriage returns; line 15 is empty; the file ends with a newline. CONFIRMED.
44. [E1, E3, E10] Placeholders and fill_w6.sh's form gates. Source: grep -c on the draft: @DATE@ once, on line 1, which matches the head pattern of fill_w6.sh line 63; @NOTES@ on lines 3 and 10, which the builder must fill before fill_w6.sh runs, since its line 65 fails on any placeholder left; guard words, id forms, the cap's bold form and the home prefix 0 lines each. CONFIRMED.
45. [E1-E14] Markup. Source: per-line counts: an even number of backticks on every line; the bold opened on line 1 closes on line 3, and lines 4 and 9 each hold a pair; indents 0, 2, 2 and 4 in an entry's pattern; the non-ASCII characters are two em dashes, two en dashes, six ellipses and one section sign (32 bytes). CONFIRMED.
46. [M1-M7] The message is ASCII with no slash. Source: tr and grep counts: 0 non-ASCII bytes, 0 slashes, 0 backslashes, 0 tabs or carriage returns, 0 trailing spaces; guard words, id forms and the home prefix 0 lines; @NOTES@ once (line 3). CONFIRMED.

OBSERVATIONS

1. "checked in" (E4; M3): in a repository the phrase reads as "committed", and W4 committed nothing (the W4 raw line 549, "No commit"; R:592, "out of this commit"). E2's own words are "copied in and checked at the hand-over list's sha256s" (R:591).
2. "any count above 0 ends the window" (E11-E12): screen_w6.sh also prints a fifth figure, the masked-line count, which will read 216 for gtime.log in the window's output and ends nothing; only a, b, wa and wb gate (its line 23). In the entry's own terms ("both counts", "the wider form") the sentence is right; set against the window's printed line it could mislead.
3. "the join re-run on the laptop's copies" (E10-E11) sits in a sentence about the two logs, but the join's inputs were W4's gtime.log and copyback.sha256 (HEAD:1084), not gtime.log and gtime.err.
4. "no interpreter ran" (E13-E14; M5) holds under the repository's convention, which allows shasum by name: fill_w6.sh runs shasum, itself an interpreted script, at its lines 48, 52 and 54, and awk at 49 and 66. E2's head makes the same claim (R:429-430) over windows that ran shasum (the W4 raw line 551).
5. E11-E12 state a result in the past tense with fixed values, written before the run and not filled from its output. They can appear in a commit only if call 1 passed, so they hold in any committed copy; but the step from a FAIL in call 1 to "the window ends, nothing committed" rests on the window's rule and on the commit call taking only this call 1's fresh outputs (a stale E3_final.md or RESULTS_new.md left in the kit folder by an earlier run is not excluded by these two scripts). Neither is in my read scope. The screen is also not call 1's first action (item 29), which "in its first call" allows.
6. The message's subject opens "s step 8 --", where the track's earlier commit subjects open "s -- step 8, ..." (1a60528, 8c68829) and "s -- steps 8 and 9, ..." (9b15b52). The entry head's form follows RESULTS.md's heading form (HEAD:1327). Form only.
7. The entry uses E2 and W4 without a gloss (E2 = 9b15b52's sitting-1 entry, R:419-754; W4 = the copy-in window on the laptop, R:601). R:590-593 pins E2; W4 is identified only through E2.
8. Outside the drafts: screen_w6.sh's header (lines 2-4) quotes the seat's line 44 in quotation marks but drops, with no ellipsis, the masked form's literal between "masked form" and ", and of lines" (and the backticks). The code itself uses the literal (lines 17, 19, 21).
9. Checker's departure: I piped tail -c 1 of each log through od, which printed each file's last byte (a newline in both); that goes beyond the brief's "sha256, line counts and grep -c counts only" for the two logs. No line of either log was printed. All other reads stayed within the brief.

COUNTS

CONFIRMED 41; IMPRECISE 0; FAIL 0; NOT CHECKABLE 5 (46 items).
````

# W6's entry and message: the dispositions of the blind values-check (Code's scratch)

- **The check.** One blind values-checker, model output with no authority, read the entry draft `e3/E3_draft.md`
  (`cdf33758…d48b`, 15 lines) and the message draft `e3/msg_draft.txt` (`95ca9414…9f26`, 7 lines) against the
  repository at `542ae06`, the two logs (sha256, line counts and `grep -c` counts only), RESULTS.md at `367f2dc`
  (the copy, its blob checked), and `commit/fill_w6.sh` and `commit/screen_w6.sh` (read, not run). Its brief,
  `e3/vc/brief_e3_v1.txt` (`b348b915…803d`, 96 lines, no final newline), is its prompt as sent, byte for byte (the
  Agent call's input by `jq -j`, `cmp`; record 215332). Its report, `e3/vc/report_e3_v1.md` (`fa057d6c…135b`, 66
  lines), was extracted from its hand-back by a copy of `extract_vc10b.sh` beside the brief (`2d72c9f7…903b`, equal
  to LOCK-s v1.0's) two ways (a user record: its plain text and the message, de-indented), both equal, and its
  stated sha256 checked. Verdicts: 46 items, CONFIRMED 41, IMPRECISE 0, FAIL 0, NOT CHECKABLE 5 (31, 32, 33, 39,
  40: the commit and the window, not yet run); 9 observations. The report is kept whole and unchanged.
- **The revised drafts.** `e3/E3_draft.md` (`af98621d…bdba`, 17 lines) and `e3/msg_draft.txt` (`c1fbc95a…4b6a`, 7
  lines); the kit's `commit/E3_vc.md` and `commit/msg.txt` are these with `@NOTES@` filled (`542ae06`). The drafts,
  `fill_w6.sh`, `screen_w6.sh` and `standin_w6.sh` as they stood before these dispositions are kept in
  `old/before_e3vc/`. Line numbers below are the old entry's ("E") and the new entry's ("e").
- Each disposition was recounted against its source by Code before it was applied.

## Items

- **31, 32, 33, 39, 40 (NOT CHECKABLE).** Claims about the commit and the window: the gate and verify check the
  commit's three paths and its name-status (expected_status.txt), and the push is the PI's word. Items 32 and 40's
  wording changes with observation 4. No other change.

## Observations

- **1.** Recounted: R:591 holds "copied in and checked at the hand-over list's sha256s"; W4 committed nothing.
  Applied: e4–6 quote E2's words ("the copies that E2, `9b15b52`'s entry on sitting 1, held unopened, "copied in
  and checked at the hand-over list's sha256s" by W4, the copy-in on the laptop (R:601; E2's line "Held, for the
  seat's word on W3's flag 8", R:590–593 at `367f2dc`)"); the message's second paragraph the same, unquoted.
- **2.** Recounted: `screen_w6.sh` gates on a, b, wa and wb alone (its line 24 now); the masked-line count is for
  the record. Applied (e13–14): "where a count above 0, of the two or of the wider form's two, in either file ends
  the window before anything is placed".
- **3.** Recounted: HEAD:1083–1085, the join re-run on "W4's `gtime.log` and `copyback.sha256`". Applied (e11–12):
  "the join re-run on the two laptop copies it reads, W4's `gtime.log` and `copyback.sha256`, EQUAL".
- **4.** Applied (e16; the message's third paragraph): "no interpreter ran but shasum", the form of the window
  requests.
- **5.** Recounted: `fill_w6.sh` wrote its outputs over any left by an earlier run, and checked none; `place_w6.sh`
  wants `base.txt`, which the fill writes last. Applied in the kit, not the entry: the fill now refuses a kit that
  holds any of its outputs (E3_final.md, RESULTS_base.md, RESULTS_new.md, base.txt, origin.txt) before it checks
  anything else, so a failed call 1 leaves nothing that call 2 can place, whatever the kit folder held. Two new
  dry-run refusals: n20 (a `base.txt` in the kit: "the kit holds a fill's output already: base.txt") and n21 (place
  with no fill: "no base.txt (fill first)").
- **6.** Recounted: 1a60528's and 8c68829's subjects open "s -- step 8, …", 9b15b52's "s -- steps 8 and 9, …".
  Applied: the message's subject opens "s -- step 8, sitting 1's two G-TIME-s logs, …". The entry's head keeps
  RESULTS.md's heading form.
- **7.** Recounted: R:419 heads E2 (`9b15b52`'s entry on sitting 1); R:601 names "W4, the copy-in on the laptop".
  Applied (e4–6): both glossed where first named.
- **8.** Recounted: the seat's line 44 against `screen_w6.sh`'s header. Applied: the header quotes the seat's words
  whole, backticks and the masked form's literal included (a substring of line 44, checked by `grep -F`); the
  script's code is unchanged (`diff`: comment lines only). The screen's fixtures ran again: 21 of 21 as expected
  (`fx/r2_out.txt`).
- **9.** The checker's own departure: it printed each log's last byte (a newline in both), beyond its brief's
  "sha256, line counts and grep -c counts only"; no line of either log. Recorded here and in W6's request; the two
  logs were READ whole at flag 8's screen before the check (my close line on E2).

## Changed beyond the report

- The dry runs again on the new drafts and scripts, run r3 (`standin/r3_out.txt`, 7 s): A passed its five calls;
  n1–n21 each refused at its call with its line, nothing run after it.
- The preview on R again (the first moved to `old/preview_v1/`): the fill from a copy of the new kit in
  `preview/k`, on `542ae06` with PI date 2026-12-19, printed the screen's two lines at 0, "SCREEN 0", "E3_final.md
  17 lines; RESULTS_new.md 51398 lines", "FILL PASS"; its outputs equal Code's own build of them (`cmp`); R's bare
  porcelain status the same before and after (34 untracked lines, nothing else).
- No second blind check: these dispositions are the check's own observations, applied, and a refusal in the fill
  that the dry runs exercise. They are read by no blind check, and W6's request says so.
