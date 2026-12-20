# s step 10, W8: the blind values-check of LOCK-s v1.0's commit entry and message (code → design)

*n-build, assembled in scratch by `lock10/c10/close/build_vcraw_c10e4.sh` (no interpreter but `shasum`), with
`build_vcraw10.sh`'s mask and checks, for one check, in W6's form (`build_vcraw_c10.sh`'s). One blind values-check
ran on 2026-12-20, a subagent with no interpreter but `shasum`, writing no file, with the list of record's items
1–5 verbatim in its prompt; nothing ran on a model. It read the entry's and the message's drafts for LOCK-s v1.0's
commit as checked (`e4/E4_draft.md`, `7248d759…6863`, 107 lines; `e4/msg_draft.txt`, `788618fe…6fd6`, 7 lines;
paths in the commit kit's folder, the checked copies kept in its `old/before_e4vc/`) against the repository at
`ac13e4b`, with the kit's sources, the PI's block and the coordinating session's answer on item 7 as saved, W7's
report, W5's and W6's records and W6's values-check files (W6's prompt as sent by digest, line counts and `diff`'s
hunk headers only), and the four window scripts (read, not run). Code disposed of its report (D1, below) before
the commit window was requested; no second check ran, so the dispositions were read by no blind check. W8's
request, committed beside this raw (`2026-12-20_s-lock-v1_0-commit_request.md`), gives the check under
THE VALUES-CHECK and the kit's sha256s under THE KIT, the four window scripts among them; W8's report, beside it
too (`2026-12-20_s-lock-v1_0-commit_report.md`), gives the commit, `1ed724a`.*

The prompt is as sent: the Agent call's prompt (record 221848 of n-build's transcript), extracted by `jq -j` and
equal by `cmp` to the brief, `e4/vc/brief_e4_v1.txt` (`a5018e69…1e19`, 109 lines with no final newline, 14,822
bytes). It is masked by `build_vcraw10.sh`'s four rules and nothing else changed: `<scratch>`, Code's scratch
folder for the s track; `<repo>`, the repository's root; `<home>`, the home folder; `<tmp>`, the temporary folder's
per-user name. The mask changes 3 of its lines (3, 10 and 15); the masked prompt is `c3b72b84…4cd3` (109 lines,
14,555 bytes), and the raw adds one newline at its end, where the prompt as sent has none. Its line 88 quotes the
content-search pathspec of the list of record's item 3 as the brief gives it, whose last exclusion names the unit's
raws by the campaign folder's plain name; the mask leaves that line as it is.

The report is as returned, byte for byte, in a fence: the subagent returned it as text between two marker lines,
with the sha256 it computed for that text, and Code wrote it out from the hand-back (record 222338, an attachment
record) with `extract_vc10b.sh` (`2d72c9f7…903b`, 78 lines; the check folder's copy, equal by `cmp` to LOCK-s
v1.0's `lock10/vc/extract_vc10b.sh`; whole in LOCK-s v1.0's values-check raw, its T, committed at `1ed724a`),
three ways that agree byte for byte (the plain text, the prompt and the body, de-indented), each equal to that
sha256: `4ef33e80…40b3`, 337 lines. Code's dispositions follow (`e4/vc/dispositions_e4_v1.md`, `3216c3da…daef`, 95
lines), each item and observation recounted at its source before it was applied.

## P1. Check 1's prompt, as sent (masked)

````text
You are a blind values-checker for an entry and a commit message drafted for a research repository. You check values against their sources. You edit nothing and write no file.

THE DRAFTS, in Code's scratch (call <scratch>/lock10/c10 "C" below; type it out in full in your commands):
- THE ENTRY: C/e4/E4_draft.md — 107 lines, sha256 7248d7593eefb77984bf085603700759a75ca80405d44ec3a41b396d130e6863.
- THE MESSAGE: C/e4/msg_draft.txt — 7 lines, sha256 788618febf344a580289b97ad8ccb18fee9d4ad10665d88fd19f40ab1dda6fd6.
- Verify each sha256 and line count first (`shasum -a 256 < FILE`, `wc -l < FILE`).
- In the entry, `@DATE@` stands for the commit window's PI date. Read it that way.
- The entry will go at the head of RESULTS.md's Log, in one commit of nine paths: LOCK-s.md (C/src/files/LOCK-s.md over the tree's), RESULTS.md, and the seven raws the entry names (two already untracked in the repository; five from C/src/files/results/raw/). The commit has not been made: the entry's window bullet describes calls that have not run.

THE REPOSITORY: <repo>, at HEAD ac13e4b (ac13e4b7d0b7d5ca1c3e0f03fa0ba9e283fd8ee1). Use `git -C <repo> …` or `( cd <repo> && … )`. If HEAD is not ac13e4b, say so in the report, and where it matters check against ac13e4b.
- "R:N at `ac13e4b`" means line N of RESULTS.md at HEAD. Check first that `git -C <repo> rev-parse HEAD:RESULTS.md` equals `git -C <repo> hash-object RESULTS.md`.
- "v2:N" means line N of PROPOSAL-s-operant-in-bk-apparatus-v0_2.md at the repository's root.
- "draft 1" is results/raw/2026-12-19_s-lock-v1_0_draft-1.md; "the seat's raw" is results/raw/2026-12-20_s-lock-v1_0-draft-1-read_design-to-code_answers.md. Both are untracked.

OTHER SOURCES, in Code's scratch (S = <scratch>; type it out in full):
- The PI's block as n-build extracted it from its transcript: C/e4/pi_block_2026-12-20.txt.
- The coordinating session's answer to n-build on item 7: C/q/answer_item7_v1.txt (the message text as it reached n-build's transcript, the wrapper's lines removed).
- W7's report (the window that placed draft 1 and its values-check raw): S/lock10/w7/report_w7_v1.md.
- The sources of the five raws from the kit: W5's request and report, S/step8/w5/req/request_w5.md and S/step8/w5/rep/report_w5.md (their sent copies sent_w5.txt and sent_report_w5.txt beside them); W6's request and report, S/step8/w6/req/request_w6_v1.md and S/step8/w6/report/report_w6_v1.md (sent copies sent_w6_v1.txt and sent_report_w6_v1.txt beside them); W6's values-check, in S/step8/w6/e3/vc/: the prompt as sent, brief_e3_v1.txt, its masked form, brief_e3_v1.masked_trial.txt, the report, report_e3_v1.md, and the dispositions, dispositions_e3_v1.md.
- The window's scripts, to read and never run: C/commit/fill_c10.sh, place_c10.sh, gate_c10.sh, verify_c10.sh.

YOUR TASK: check every value and claim in the entry and the message against its source, independently.

1. The lock, C/src/files/LOCK-s.md: its sha256, whole and as the entry abbreviates it (first 8 characters … last 4), its lines and bytes (`wc -c` is allowed for it and for draft 1). That `diff` of draft 1 against it is the one hunk `3,4c3,4`; that its lines 3–4 are draft 1's lines 596–597 without their two leading spaces; that its lines 612 to the end equal HEAD's LOCK-s.md byte for byte, and HEAD's LOCK-s.md's sha256 and lines; the byte difference from draft 1. Then the counts over stripped lines (leading and trailing blanks removed): lines beginning `cap_ms`, and whether that line is `cap_ms: 28800000`; lines equal to `lock: LOCK-s v1.0`; lines equal to `lock: LOCK-s v0.1`, and that line's number.

2. The seven raws:
   - draft 1 and its values-check raw (results/raw/2026-12-19_s-lock-v1_0_valuescheck.md): sha256, lines, bytes; untracked (`git status --porcelain`); W7's report on their placement; the values-check raw's structure as the entry describes it (its `##` headings and its head, lines 1–12).
   - the four window records in C/src/files/results/raw/ (2026-12-19_s-step8-w5_request.md, …_w5_report.md, …_w6_request.md, …_w6_report.md): each sha256 and line count, and each equal (`cmp`) to its source and its sent copy.
   - W6's values-check raw, C/src/files/results/raw/2026-12-19_s-step8-w6_valuescheck.md: sha256 and lines; its head (lines 1–28); that its lines 33–129 are the masked prompt with one final newline added (compare `sed -n '33,129p' <raw> | shasum -a 256` with `{ cat <masked>; echo; } | shasum -a 256`); that lines 135–200 are the report and lines 203–268 the dispositions, byte for byte (compare digests); the sha256s of the prompt as sent, the masked prompt, the report and the dispositions; the number of changed lines between the prompt and its masked form and their line numbers (from `diff`'s hunk headers only, which hold numbers; count with `/usr/bin/grep -c '^<'`); that the raw's line 108 is the prompt's line 76 and holds the campaign folder's name (write that name's pattern bracketed, `[m]f3`, and print no line holding it unmasked).
   - the names: the five new names against the form of W3's records (`git -C <repo> show --name-only --format= 9b15b52`), free at HEAD (`git -C <repo> ls-tree --name-only HEAD -- <path>`) and absent from the worktree.
   - each request's lines holding the temporary folder (`/usr/bin/grep -n '/[p]rivate/[A-Za-z0-9]' <file> | cut -d: -f1`, numbers only), and each request's model-size guard form inside a sha256: `/usr/bin/grep -n -o -i -E '[0-9a-f]{64}' <file> | /usr/bin/grep -i -E '27[b]|32[b]'`.
   - the identifier classes, counts only, over LOCK-s.md and the seven raws, with every pattern built from the environment and never typed: the home folder's path (`"$HOME"`), the user's login name (`"$(id -un)"`), the uid's temporary folder (`"claude-$(id -u)"`), this session's id (`"$CLAUDE_CODE_SESSION_ID"`, and its first 8 characters), any UUID (`[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}`), a session's local id (`[l]ocal_`), a call id (`[t]oolu_`). If a variable is empty, say so and skip that class.

3. The citations:
   - the seat's raw: its sha256, bytes and lines; its line 3 (its date, its sitting, what it read); its §0 (lines 5–11), §1 (the table, lines 15–30, and line 32), §3 (lines 46–54), §4, §5 and §7 (lines 78–98), against each claim the entry makes of it;
   - the PI's block copy: its sha256, bytes, lines and final newline; its items 1–3 (lines 9–17) against the entry's quotation (the words; the line breaks are the entry's); its last line;
   - the coordinating session's answer copy: what it orders under item 7, and the two commits it cites (`git -C <repo> show --name-status --format=%h 36b3992`, and the same for 3c85e72), against the entry and the message;
   - draft 1's lines 3–4, 6–15, 263–267 (§3), 393–414 (§7), 528–534 (§11 (1)), 568–583 (§12) and 585–600 (§13), and the quotation the headline takes from §12;
   - v2:125 and v2:132;
   - R:125–147 at `ac13e4b` (the seven files), and the PI dates of W5's and W6's grants in RESULTS.md (the coordinating session's entries; you may search that one file with `/usr/bin/grep -n`);
   - the subjects of 9b15b52, f09c89b, 542ae06 and ac13e4b (`git -C <repo> log -1 --format=%s <rev>`), against what the entry says each is.

4. The window bullet and the last sentence of the files bullet describe calls that have not run. Say whether each statement holds by construction of the scripts: the fill's, placement's, gate's and verify's checks as the entry lists them, and that a FAIL at any call ends the window before the commit.

5. The message: each claim, against the entry and its sources.

6. The form: lines over 118 characters in the entry (count characters, not bytes: the entry has multi-byte characters; `awk` and `cut -c` count bytes; lines holding only a link are exempt), tabs, trailing spaces; the entry's last line blank; the message ASCII, with no slash, its line 2 blank and its last line the attribution line.

7. Anything else in either draft that is wrong, imprecise or could mislead.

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
  - Run no script or program of the repository or of Code's scratch.
  - Write no file anywhere. Use pipes and process substitution.
  - Make no git change: no add, commit, stash, checkout, reset or switch. Use no network.

- Where you may read:
  - Read only inside the repository and these scratch paths: C/e4/ (the drafts and the PI's block), C/src/ (the kit's sources), C/commit/ (the scripts), the file C/q/answer_item7_v1.txt, the file S/lock10/w7/report_w7_v1.md, and the folders S/step8/w5/req/, S/step8/w5/rep/, S/step8/w6/req/, S/step8/w6/report/ and S/step8/w6/e3/vc/. Never read anything else: no other file in C/q/, no other home-folder paths, nothing beside the repository, and no app or memory folders.
  - Never list `valence_core/m/` or `valence_core/adapters/`.
  - Never touch `data/*/ckpt` or `data/*/reports`.
  - Prefer named files to searches.
  - Every content search over the tree carries `-- . ':!data/*/ckpt/**' ':!data/*/reports/**' ':!results/raw/*mf3*'`.

- Guard words.
  - Some files hold guard words: the Apple machine-learning framework's three-letter name, a lens package's name, the names of two model families, a notebook kernel package's name, the interpreter's name, and the campaign folder's three-character name.
  - These words must never appear in a command you type: not in an argument, a heredoc or a pattern (the pathspec exclusion above is the one exception). In a pattern, write each letter bracketed, as in the mask below.
  - Pipe every print of file content through this mask:
    `sed -E 's/[Oo][Ll][Mm][Oo]/<g>/g; s/[Qq][Ww][Ee][Nn]/<g>/g; s/[Mm][Ll][Xx]/<g>/g; s/[Jj][Ll][Ee][Nn][Ss]/<g>/g; s/[Ii][Pp][Yy][Kk][Ee][Rr][Nn][Ee][Ll]/<g>/g; s/[Pp][Yy][Tt][Hh][Oo][Nn]/<interp>/g; s/[Mm][Ff]3/<u>/g'`
  - Your report must contain none of the words.
  - Some file paths hold one of the words. Never put such a path in a command.

- Files whose content you must not print:
  - S/step8/w6/e3/vc/brief_e3_v1.txt holds the home folder's path, the user's name and session ids: never print a line of it; hash it, count its lines, compare it by digest and by `diff`'s hunk headers only.
  - Print no line that holds an identifier of the classes in task 2; report counts and line numbers.

- Shell.
  - The shell is zsh: an unquoted variable is one word.
  - Use /usr/bin/grep; plain `grep` is a different tool here.
  - Never read $? after a pipe.
  - macOS `cut -c` and awk `length` count bytes. The entry has multi-byte characters (— – … § ×).
  - `head -n 0` is refused.

- Privacy: no personal names or email addresses in the report.
````

## V1. Check 1's report, as returned (byte for byte, in a fence)

````text
VALUES-CHECK: the LOCK-s v1.0 commit entry (C/e4/E4_draft.md) and message (C/e4/msg_draft.txt)

Setup. HEAD is ac13e4b (ac13e4b7d0b7d5ca1c3e0f03fa0ba9e283fd8ee1). HEAD:RESULTS.md equals the tree's RESULTS.md
(git rev-parse against git hash-object, both 0fb7a5c1...). Entry draft: sha256 7248d759...6863, 107 lines. Message
draft: sha256 788618fe...6fd6, 7 lines. Both as stated. Below, E:n is the entry's line n and M:n the message's;
seat:n the seat's raw, d:n draft 1, blk:n the PI's block copy, ans:n the answer copy, v2:n PROPOSAL-s v0.2, R:n
RESULTS.md at ac13e4b. Hashes are abbreviated by cut (first 8 ... last 4).

ITEMS

1. E:1. "@DATE@" once, on line 1, in an entry's head. Source: grep -c; fill_c10.sh:99-101. CONFIRMED.

2. E:1, M:1. "PROPOSAL-s v0.2 sec. 3 "LOCK-s v1.0", sec. 8 step 10". Source: v2:80, inside sec. 3 (v2:66-87):
   "**LOCK-s v1.0.** Projections, the cap, D_s, the hashes."; v2:132: "10. LOCK-s v1.0 with D_s.". CONFIRMED.

3. E:1-2, M:1. On the seat's read of draft 1 (2026-12-20) and the PI's routing of 2026-12-20, "route as given".
   Source: seat:3 (PI date 2026-12-20; it reads draft 1, 82738adc...bb89); blk:1; blk:38 "PI: route as given".
   CONFIRMED.

4. E:2, E:8-9, M:3. LOCK-s.md (C/src/files/LOCK-s.md): sha256
   bbfd3a7bfe426375672d5e5ab510e46a838bf16db91b6c506957c3f8a250a356 (bbfd3a7b...a356 by cut), 1,893 lines,
   159,205 bytes. The full sha256 is in each draft once. Source: shasum, wc -l, wc -c, grep -c -F. CONFIRMED.

5. E:2-3, E:52-53, E:59, M:3. Draft 1's bytes with lines 3-4 replaced by the two lines of its sec. 13, nothing
   else; diff one hunk, 3,4c3,4; the new lines are d:596-597 without the two-space indent. Source: diff of draft 1
   against the lock (hunk headers only: one, 3,4c3,4; 2 lines out, 2 in); cmp of the lock's lines 3-4 with
   d:596-597 less two leading spaces: equal; d:596-597 each begin with exactly two spaces. CONFIRMED.

6. E:59-60. 12 bytes shorter than draft 1 (159,205 against 159,217). Source: wc -c of both. CONFIRMED.

7. E:7-8, E:60. v0.1 (665c9a5f...79fe) kept verbatim as lines 612-1893, which are LOCK-s.md as 36b3992 committed
   it. Source: cmp of the lock's lines 612 to the end with git show HEAD:LOCK-s.md: equal; HEAD's LOCK-s.md sha256
   665c9a5fbeece64ce4c34ba0c0e2e6abaca6b91dce06e36fdbb394a18c9979fe, 1,282 lines (1893 - 611); git log --format=%h
   -- LOCK-s.md lists 36b3992 alone; 36b3992's blob equals HEAD's (629b5b50..., the fill's V01BLOB). CONFIRMED.

8. E:9-11, M:3. "the lock the campaign follows"; from this commit the sha256 is the campaign's lock_sha256, as
   v1.0 sec. 12 has it, quoting "the campaign's identity carries the sha256 as `lock_sha256`". Source: the lock's
   lines 3-4; d:570 ("From this file's commit its committed sha256 is the campaign's lock."); d:575 holds the
   quoted words verbatim (the quotation stops before "and the cap as"). CONFIRMED.

9. E:11-12, M:3. D_s 2026-12-31, the day inclusive to 23:59:59 UTC, this commit's committer date deciding
   (v1.0 sec. 3; v2:125). Source: d:263-267; v2:125 ("7.4 The Clock"). CONFIRMED.

10. E:12-14, M:5. Base ac13e4b7d0b7d5ca1c3e0f03fa0ba9e283fd8ee1, the coordinating session's notes commit on its
    notes commit 542ae06 and on W6. Source: git rev-parse HEAD; subject of ac13e4b ("The coordinating session's
    notes on its notes commit 542ae06 and on n-build's window W6, the two logs' commit f09c89b ..."). CONFIRMED.

11. E:15-16. The seat's raw's sec. 7 is the routing block with the seat's defaults in brackets. Source: seat:78
    (the heading says so), seat:80-98. CONFIRMED.

12. E:16-18. The PI's block: eight items, pasted to n-build by the PI; 2,870 bytes; 38 lines with no final
    newline; sha256 45db4d15...386c; as jq extracts it from n-build's transcript; last line "PI: route as given".
    Source: the copy: wc -c 2870; wc -l 37 and its last byte "n" (38 lines, the last unterminated); sha256
    45db4d15d7d66279f7c4f4a7fc4db29a8512dbf4bc49e7f836b7b84aab26386c; items 1-8; blk:38. ans:7 ("a user record of
    human origin, dated 2026-12-20 ... as jq -j extracts it"). CONFIRMED.

13. E:20-28. Items 1-3 quoted. Source: blk:9-17, compared word for word with the entry's lines 20-28 (each side's
    lines joined, runs of spaces collapsed, the "> " prefixes dropped): equal. CONFIRMED.

14. E:30. The seat's read: PI date 2026-12-20, the third sitting of its thread. Source: seat:3. CONFIRMED.

15. E:31-33. The seat's raw: its path; sha256 1443ac4170be591d4dd09e232c4f77d3dd428c0f26255815303461380cae804c;
    24,472 bytes; 98 lines; placed untracked by the seat. Source: shasum, wc -c, wc -l (final newline present);
    porcelain "??"; absent at HEAD (ls-tree); seat:3 ("Placed untracked over the bridge"); blk:2-3. CONFIRMED.

16. E:33-35, M:5. By the coordinating session's order under item 7 (its answer of 2026-12-20) the seat's raw goes
    by path, unchanged, in that session's notes commit after this one, as 3c85e72 carried the seat's read of
    v0.1's draft after v0.1's commit; this commit leaves it untracked. Source: ans:1, ans:3, ans:5, ans:11;
    git show --name-status: 36b3992 adds LOCK-s.md and the four raws of 2026-12-07 and changes RESULTS.md;
    3c85e72 (parent 36b3992) adds 2026-12-08_s-lock-v0_1-draft-read-and-5a-recount_design-to-code_answers.md, its
    routing raw and two values-check raws of 2026-12-10 and changes RESULTS.md; fill_c10.sh:49-57 admits nine
    paths, the raws all 2026-12-19 ones. CONFIRMED.

17. E:35-37. The seat read draft 1's v1.0 part whole and its v0.1 part by diff, the values-check raw at its head,
    its three reports' tallies and Code's dispositions, and the delta 542ae06, f09c89b, ac13e4b. Source: seat:3.
    CONFIRMED.

18. E:38-40. Adopted as drafted (item 1; its sec. 0-2): every sha256, count, draw, constant and projection figure
    equal; every code anchor holding at HEAD; the PI's items 4-7 of 2026-12-19 byte for byte; the seat's list of
    2026-12-19 met item by item; "Nothing differs." Source: blk:9-11; seat:7, seat:20, seat:32, seat:34-44; the
    routing's PI date 2026-12-19 per 542ae06's subject. CONFIRMED.

19. E:40-43. The seat's two observations: v1.0 names the package's 6c9bf2d7...b670 where v0.1 named
    0fead8c7...4ad1, step 8's BUILD and kit standing on the seat's reads ("the lock names what runs"); the report's
    cross_process counts 0 and 0, no re-run, the checks of record site's (c) and (d). Source: seat:32, the
    quotation verbatim; both digests in draft 1 (6c9bf2d7 at d:56, d:291, d:493; 0fead8c7 at d:492, d:1412,
    d:1435; their ends b670 and 4ad1). CONFIRMED.

20. E:44-45. The status lines (its sec. 3): set as the draft's sec. 13 gives them, Code's words verbatim, in place
    of lines 3-4; the drafting paragraph stays; nothing else changes. Source: seat:49-53. CONFIRMED.

21. E:46-48. Code's readings (1)-(7) (item 3; its sec. 3): accepted, none struck; the strikable readings stand
    from this commit as the draft's sec. 7 and sec. 11 (1) list them; the draft's place is s's form (reading (5)).
    Source: blk:16-17; seat:9; seat:48; d:393-414; d:531-534; d:542-552. CONFIRMED.

22. E:49-51. Its sec. 4 and 5 (item 6): flag 8 closed; the readings of sec. 4 accepted (the abort's wait in
    n-build's close line on E2 noted, nothing changes); every sec. 5 departure inert, none struck, n-build's in W6
    and in the draft's generation among them. Source: blk:28-31; seat:10; seat:60; seat:65-69. CONFIRMED.

23. E:53-54. "the drafting paragraph (its lines 6-15)". Source: d:6-16: the paragraph's text is d:6-14, d:15 is
    the blank line after it, d:16 the sec. 0 heading; seat:53 cites d:6-15. IMPRECISE: the paragraph is lines 6-14
    (6-15 takes in its trailing blank line, as the seat's anchor does).

24. E:56-57. The quoted status lines. Source: the lock's lines 3-4 and seat:51, compared word for word: equal.
    CONFIRMED.

25. E:61-64. Stripped lines: one begins cap_ms and is "cap_ms: 28800000" whole; one is "lock: LOCK-s v1.0"; one
    is "lock: LOCK-s v0.1", v0.1's own, at line 1758; neither cap_of_lock nor lock_problems refuses it (the seat's
    sec. 0 and sec. 1, its second row). Source: counts over the lock with leading and trailing blanks stripped:
    cap_ms 1 (line 118, equal to "cap_ms: 28800000"); "lock: LOCK-s v1.0" 1 (line 445); "lock: LOCK-s v0.1" 1
    (line 1758 = HEAD's v0.1 line 1147 + 611); seat:7; seat:18 (the table's second data row);
    scripts/s_sessions.py:107-108 and :122-138, scripts/s_analyze.py:108 and :2068-2076 (no check refuses a v0.1
    lock line). CONFIRMED.

26. E:65-66. "each byte for byte from its source, its sha256 checked at this commit's gate". Source:
    gate_c10.sh:28-35: the gate checks a sha256 only for the two raws W7 placed (shasum -c placed.sha256); every
    other path it checks by blob id against its source (git rev-parse :path against git hash-object); the kit's
    sha256s (files.sha256: LOCK-s.md and the five raws) are checked at the fill (fill_c10.sh:78-80) and the
    placement (place_c10.sh:24), and the committed LOCK-s.md's sha256 at the verify (verify_c10.sh:33).
    IMPRECISE: for LOCK-s.md and the five kit raws the gate checks blob ids, not sha256s ("each blob its
    source's", as the window bullet has it).

27. E:67-69. The v1.0 values-check raw: three blind checks, each prompt as sent, masked; each report byte for
    byte; Code's dispositions of each; T, the generator's files and the extractor, whole. Source: its lines 1-37
    and its headings: P1, V1, P2, V2, P3, V3 at lines 38, 148, 275, 381, 463, 566; three dispositions documents
    at 676, 753, 846; "## T. The generator's files and the extractor, whole" at 915. CONFIRMED.

28. E:69, M:5. Both placed untracked on 2026-12-19 in W7, unchanged since. Source: report_w7_v1.md:4 (the grant,
    PI date 2026-12-19) and :18-29 (CHECK PASS and PLACE PASS for each; the PLACED lines give 82738adc...bb89,
    1893 lines, 159217 bytes and 15d0cca5...6914, 2488 lines, 218998 bytes); today's sha256s are those; porcelain
    "??" for both. CONFIRMED.

29. E:69. "(its close check PASS)", of W7. Source: none in reach: W7's report predates the close check ("NEXT:
    your close check", report_w7_v1.md:138); RESULTS.md at ac13e4b predates W7; the answer copy does not mention
    it. NOT CHECKABLE.

30. E:70-73. Draft 1 82738adc...bb89, 1,893 lines, 159,217 bytes; its values-check raw 15d0cca5...6914, 2,488
    lines, 218,998 bytes. Source: shasum by cut, wc -l, wc -c. CONFIRMED.

31. E:74-75. W5's records with the write-up's commit 9b15b52, W6's with sitting 1's two logs, f09c89b. Source:
    subjects of 9b15b52 ("... the write-up's two entries and their raws ...") and f09c89b ("... sitting 1's two
    G-TIME-s logs, gtime.log and gtime.err ..."); R:751-756 (W5 ended in 9b15b52); R:91-95 (W6's close check,
    HEAD f09c89b). CONFIRMED.

32. E:75, M:5. Each as sent. Source: cmp of each of the four kit raws with its source and its sent copy
    (request_w5.md and sent_w5.txt; report_w5.md and sent_report_w5.txt; request_w6_v1.md and sent_w6_v1.txt;
    report_w6_v1.md and sent_report_w6_v1.txt): eight equal. CONFIRMED.

33. E:75. Named for the PI date of each window's grant, 2026-12-19, in the form of W3's records; the five names
    free. Source: R:751 ("W5 (PI date 2026-12-19)"); R:83-85 (W6's grant, "on 542ae06 with PI date 2026-12-19");
    git show --name-only 9b15b52 (2026-12-13_s-step8-w3_request.md and 2026-12-13_s-step8-w3_report.md); git
    ls-tree --name-only HEAD for each of the five: none; none in the worktree. CONFIRMED.

34. E:76-83. b67dca94...ee98, 293 lines; 314d6cc7...0c13, 182; 389e99f2...65dd, 274; 8299ba40...47a4, 161.
    Source: shasum by cut, wc -l. CONFIRMED.

35. E:84. W6's values-check "one raw in v0.1's values-check raw form". Source: R:130 and seat:54 use these words,
    but the raw's head (its lines 3-4: assembled "with build_vcraw10.sh's mask and checks") and its structure (P1,
    the masked prompt in a fence; V1, the report in a fence; then the dispositions) are LOCK-s v1.0's values-check
    raw's; LOCK-s v0.1's values-check raw (results/raw/2026-12-07_s-lock-v0_1_valuescheck.md at HEAD) carries its
    reports unwrapped and no prompts, naming its briefs by sha256 only. IMPRECISE as a description (it repeats the
    agreement's words).

36. E:84-86. Prompt as sent b348b915...803d, masked by build_vcraw10.sh's four rules, 7 lines changed; masked
    prompt 537ea714...d780; report fa057d6c...135b and dispositions 56569b80...cf8f byte for byte. Source:
    brief_e3_v1.txt b348b9154c587f046fba88c3eba736469fad93954b2938f81ac2a446160d803d (96 newlines, no final
    newline, 10,947 bytes); brief_e3_v1.masked_trial.txt
    537ea7141769dc667a779f9a446d87b93ba1afd56fa5df2a30adc020cdf3d780 (9,875 bytes); report_e3_v1.md
    fa057d6c9b83752c04fc1c3e1f8eb76615367d6995100efe20d0038ae372135b (66 lines); dispositions_e3_v1.md
    56569b809311c560b1dd754472ff9be0ea7af54979f86d61ff9c5565e788cf8f (66 lines). diff hunk headers 4,5c4,5; 10c10;
    12c12; 16c16; 31c31; 72c72 (7 lines out, 7 in). The raw's lines 33-129 are the masked prompt plus one newline,
    135-200 the report, 203-268 the dispositions (digests equal). Four substitutions in order (Code's scratch
    folder to <scratch>, the repository to <repo>, the home folder to <home>, the uid's temporary folder to <tmp>)
    reproduce the masked file byte for byte (cmp). build_vcraw10.sh itself is outside my reading scope; the
    attribution rests on the raw's line 16 and R:131. CONFIRMED.

37. E:87-88. 8c2f633b...aec5, 268 lines. Source: shasum by cut, wc -l. CONFIRMED.

38. E:90. "As n-build proposed and the coordinating session answered (R:125-147 at ac13e4b)". Source: R:125-147
    is the bullet on n-build's note on the seven files (record 75977); the answer accepts the proposal (R:143-144).
    CONFIRMED.

39. E:90-92. Each request names the temporary folder on two lines, line 5 and the calls' command form (W5's line
    61, W6's line 51), neither naming an identifier. Source: /usr/bin/grep -n '/[p]rivate/[A-Za-z0-9]' with cut:
    W5's request 5 and 61, W6's request 5 and 51; the two reports and W6's values-check raw none. The lines hold
    a bracketed uid, folder and session id (line 5) and the home folder's variable and the uid's command
    substitution (61, 51); every identifier count is 0. CONFIRMED.

40. E:92-93. One line where a sha256 of the kit holds a model-size guard form: W5's line 226, W6's line 177.
    Source: grep -n -o -i -E '[0-9a-f]{64}' piped to the size-form pattern: W5's request 226, W6's request 177; no
    other line of either holds a size form or any other guard word. CONFIRMED.

41. E:93-94. W6's values-check raw holds the campaign folder's name on its line 108, the prompt's line 76 (the
    content-search pathspec), which the mask leaves. Source: grep -n -i '[m]f3': the raw 108 only; brief 76,
    masked prompt 76; the three lines' digests equal; the line is the list of record's item-3 pathspec.
    CONFIRMED.

42. E:94-95. "No file of the nine holds any of W6's nine identifier classes." Source: counts over LOCK-s.md, the
    seven raws and RESULTS.md, by the task's classes (home folder, login name, the uid's temporary folder, this
    session's id and its first 8 characters, a UUID, [l]ocal_, [t]oolu_) and by gate_c10.sh:45-59's own nine
    patterns (case-insensitive). LOCK-s.md and the seven raws: 0 in every class. RESULTS.md, one of the nine, all
    of HEAD's lines kept: the home folder's path (4 occurrences), with the user's name and its bracketed-pieces
    pattern, on HEAD's line 34466 (in the entry of 2026-10-19, head at R:34292); the gate's local-id pattern
    [l]ocal_[0-9a-f] on HEAD's line 15003 (a parameter name, the prefix followed by "files_only", no id; entry of
    2026-11-22); after the 107-line insertion, lines 34573 and 15110. (The task's broader [l]ocal_ matches 17 lines
    of RESULTS.md: the prefix as text on 13, three parameter-like names on 4; none an id.) FAIL: right value:
    LOCK-s.md and the seven raws hold none of the classes, and the staged diff none; RESULTS.md holds three of them
    on one line and a match of the local-id pattern on another, both outside the diff.

43. E:96-101. The window's calls as listed. Source: fill_c10.sh (HEAD the grant's base and parent.txt, :37-39;
    origin/main the base or an ancestor, :41-42; nothing staged or modified and LOCK-s.md v0.1 at HEAD and in the
    tree, :44-48; the kit, :51-96; the entry's form and RESULTS_new.md with the entry after line 23, :98-127);
    place_c10.sh (RESULTS.md and LOCK-s.md over the tree's, the five raws by cp -n, each cmp-checked, :37-48);
    gate_c10.sh (git add --pathspec-from-file, :23; the staged name-status, :24-25; each blob its source's,
    :29-35; nine classes over git diff --cached, any above 0 a FAIL, :44-60; the per-path class table against
    expected_classes.txt, :61-76; gitleaks exit 0 and an empty report, :80-86); verify_c10.sh (one parent, the
    base, :22; the name-status, :23-24; each blob, :26-32; the committed LOCK-s.md at the lock's sha256, :33).
    Each listed check holds by construction. CONFIRMED.

44. E:101. "A FAIL at any call ends the window, so this commit exists only on a passed gate." Source: each script
    exits 1 at its first failed assertion; the fill writes base.txt last and the placement requires it; the gate
    requires the placement's untracked_before.txt; the verify requires a HEAD other than the base. The commit
    (call 4) is a bare git command, and nothing tests the gate's outcome before it (observation 2). CONFIRMED as
    the window's rule.

45. E:102-103. What follows: the coordinating session's notes commit with the seat's raw and n-build's close line
    on this entry (item 7); the launch set (item 4), read by the seat; the pod session's sitting request (item
    5). Source: blk:18-20, blk:23-25, blk:32-33; ans:11. CONFIRMED (observation 7).

46. E:104. The v0.1 stages refuse at this commit by design, and none re-runs (v1.0 sec. 12). Source: d:578-583;
    seat:54. CONFIRMED.

47. E:105. Nothing else in the commit: LOCK-s.md, the seven raws and this entry. Source: fill_c10.sh:51-57
    (paths.txt nine: LOCK-s.md, RESULTS.md and seven raws; statuses M M A A A A A A A); gate_c10.sh:24-25 and
    verify_c10.sh:23-24 (name-status cmp). CONFIRMED by construction.

48. E:105-106, M:5. Not pushed; the push of this commit and of the notes commit is the PI's word (item 8).
    Source: blk:36 ("[yours]"); ans:13. CONFIRMED.

49. E:6, M:5. "Nothing ran on a model, the pod or the volume; no interpreter ran but shasum", as to the window's
    four scripts. Source: the scripts read whole: bash and its builtins, git, cat, grep, sed, awk, cut, sort, wc,
    head, tail, tr, diff, cmp, cp, dirname, pwd, shasum, gitleaks and jq; no interpreter named (bracketed search:
    0); nothing on a model, the pod or the volume. CONFIRMED.

50. E:6, M:5. The same sentence, as to n-build's other calls toward this commit (drafting, kit). Source: none in
    reach. NOT CHECKABLE.

51. E (form). No line over 118 characters (counted as characters: the longest is 118, line 25; line 1 is 110, 114
    with a 10-character date in place of @DATE@); no tab; no trailing space; the last line blank (the file ends
    in two newlines); bold and code markers balanced; no other placeholder; no guard word or size form; no
    [l]ocal_ or [t]oolu_ form; no line in the cap-line or lock-line form. CONFIRMED.

52. E, M (identifiers). Neither draft holds any of the task's classes or of the gate's nine (every count 0).
    CONFIRMED.

53. M:1. The subject. Source: as items 2-3; blk:9 (adopted as drafted); the form of 36b3992's subject.
    CONFIRMED.

54. M:3. LOCK-s.md is draft 1's bytes with lines 3 and 4 replaced by sec. 13's two status lines, nothing else;
    the full sha256, 1,893 lines, 159,205 bytes; lock_sha256 from this commit; D_s 2026-12-31 on the committer
    date; items 1 to 3. Source: as items 4, 5, 8, 9 and 13. CONFIRMED.

55. M:5. Committed by path: LOCK-s.md; draft 1 and its values-check raw; W5's and W6's requests and reports as
    sent; W6's values-check as one raw, its prompt masked ("the seven records n-build proposed and the
    coordinating session accepted"); RESULTS.md with the entry at the Log's head. Source: as items 16, 28, 32-36
    and 38; R:125-147. CONFIRMED.

56. M:5. "The commit-time counts of W6's nine identifier classes over the staged diff are 0." Source:
    gate_c10.sh:44-60 (any count above 0 fails before the commit); by content, LOCK-s.md, the seven raws and the
    entry hold none, and RESULTS.md's matches (HEAD's lines 34466 and 15003) are far from the insertion at line
    24, outside the diff's hunks. CONFIRMED (by construction and content; not yet run).

57. M (form). ASCII only; no slash; no placeholder; line 2 blank (4 and 6 too); the last line the attribution
    line exactly as gate_c10.sh:93 requires; a final newline; no tab or trailing space. CONFIRMED.

OBSERVATIONS

1. Item 42: "No file of the nine" takes in RESULTS.md, which at HEAD, and so after this commit, holds the home
   folder's path four times, with the user's name, on HEAD's line 34466, and a match of the gate's local-id
   pattern on HEAD's line 15003. The gate reads only the staged diff and will not see them. The sentence holds
   for LOCK-s.md, the seven raws and the staged diff, not for the nine files.

2. Item 44: "A FAIL at any call ends the window" is the window's rule, not an interlock: the commit (call 4) does
   not test the gate's outcome, and a gate FAIL after its git add leaves the nine paths staged. The scripts chain
   fill, placement and gate through their files (base.txt, untracked_before.txt), but nothing stops call 4 after
   a gate FAIL.

3. Items 26 and 43 differ in the entry itself: the files bullet says each file's sha256 is checked at the gate;
   the window bullet says, correctly, "each blob its source's".

4. Item 35: "v0.1's values-check raw form" is R:130's and the seat's wording; the raw follows LOCK-s v1.0's
   values-check raw form (masked prompt, fenced report, dispositions), not v0.1's (reports unwrapped, no prompts).

5. Line counts: the entry gives the PI's block as "38 lines with no final newline", the answer copy (ans:7) as
   "37 lines" (the wc -l count); both are right. Two raws committed here also describe one brief both ways: "96
   lines, no final newline" (W6's request, its line 36) and "97 lines with no final newline" (W6's values-check
   raw, its line 15). A reader may take either pair for a discrepancy.

6. E:33-35 says the seat's raw "is committed ... in that session's notes commit, which follows this one": present
   tense for a commit not yet made. The message's "it goes in" is clearer.

7. E:102: the answer (ans:11) also names, for that notes commit, the PI's block as a routing raw extracted from
   n-build's record 220579. The entry's list names the seat's raw and n-build's close line only: partial, not
   wrong.

8. E:63-64, "each asking only that v1.0's line be present" (the seat's sec. 0 wording), holds as to lock lines.
   The code also has cap_of_lock require the bytes' sha256 to be the identity's lock_sha256 and exactly one cap
   line of the cap form, and lock_problems require the analyzer's sha256 named (s_sessions.py:122-138;
   s_analyze.py:2068-2076; seat:18).

9. E:68: "T, the generator's files and the extractor, whole": the raw masks one line of T (gen10.sh's line 538,
   six <id>) by its extra rule (the raw's lines 28-30). "Whole" is the raw's own heading word.

10. E:6 and M:5: "no interpreter ran but shasum" follows the project's convention: the window's scripts also run
    awk, jq and gitleaks, and bash itself.

11. E:96-101: the lists of checks are partial without being wrong. The gate also checks the staged LOCK-s.md's
    v0.1 tail, the untracked set and the message's form; the verify also checks the message, the status and
    origin/main.

12. Scope: build_vcraw10.sh (E:85) and the window kit's parent.txt, paths.txt, expected_status.txt and
    expected_classes.txt are outside my reading scope (C/commit holds only the four scripts). Items 36, 43 and 47
    rest on the scripts' code, the raw's head and my replication of the mask's effect.

13. My own departures. A name-only ls of C's top level printed the names gl, standin, tools and vcraw beside the
    folders I may read (nothing in them read). ls over several folders and grep -c over several files printed the
    scratch folders' full paths, which hold the uid's temporary folder and this session's id (no file content).
    One print of the shapes of RESULTS.md's tokens holding the local-id prefix, hex runs masked (four distinct
    shapes, none an id), holds that prefix as text. RESULTS.md and the seat's raw were printed only through
    filters dropping lines with the home folder or the user's name. I read two repository code files
    (scripts/s_sessions.py, scripts/s_analyze.py) at the seat's cited lines, and three committed raws' heads or
    headings by git show, masked, for the form comparison. I used wc -c, od and tail -c on named files outside
    data/ for bytes and final newlines. No file written; no interpreter; no git change; nothing under data/
    touched.

TALLY: 57 items: CONFIRMED 51, IMPRECISE 3 (items 23, 26, 35), FAIL 1 (item 42), NOT CHECKABLE 2 (items 29, 50).
13 observations.
````

# LOCK-s v1.0's commit entry and message: the dispositions of the blind values-check (Code's scratch)

- **The check.** One blind values-checker, model output with no authority, read the entry draft `e4/E4_draft.md`
  (`7248d759…6863`, 107 lines) and the message draft `e4/msg_draft.txt` (`788618fe…6fd6`, 7 lines) against the
  repository at `ac13e4b`; the kit's sources in `src/files/`; the PI's block and the coordinating session's answer
  on item 7 as saved (`e4/pi_block_2026-12-20.txt`, `q/answer_item7_v1.txt`); W7's report; W5's and W6's records
  and W6's values-check files; and the kit's four window scripts (read, not run). Its brief, `e4/vc/brief_e4_v1.txt`
  (`a5018e69…1e19`, 109 lines with no final newline), is its prompt as sent, byte for byte (the Agent call's input by
  `jq -j`, `cmp`; record 221848). Its report, `e4/vc/report_e4_v1.md` (`4ef33e80…40b3`, 337 lines), was extracted
  from its hand-back (record 222338, an attachment record) by a copy of `extract_vc10b.sh` beside the brief
  (`2d72c9f7…903b`, equal to LOCK-s v1.0's by `cmp`) three ways (the plain text, the prompt and the body,
  de-indented), all three equal, and its stated sha256 checked. Verdicts: 57 items, CONFIRMED 51, IMPRECISE 3 (23,
  26, 35), FAIL 1 (42), NOT CHECKABLE 2 (29, 50); 13 observations. The report is kept whole and unchanged.
- **The revised drafts.** `e4/E4_draft.md` (`3d35789e…b730`, 113 lines); `e4/msg_draft.txt` unchanged (`cmp`). The
  drafts as they stood before these dispositions are kept in `old/before_e4vc/`. Line numbers below are the old
  entry's ("E") and the new entry's ("e"); `diff` gives seven hunks: 33c33, 54c54, 63,66c63,66, 68,69c68,70,
  84,86c85,90, 94,95c98,99 and 98,103c102,109.
- Each disposition was recounted against its source by Code before it was applied.

## Items

- **23 (IMPRECISE).** Recounted: draft 1's lines 6–14 hold the drafting paragraph, its line 15 is blank (0 bytes)
  and its line 16 is the §0 heading; the seat's 6–15 takes in the blank line. Applied (e54): "(its lines 6–14)".
- **26 (IMPRECISE).** Recounted: `fill_c10.sh` checks W7's two raws at `placed.sha256` (its line 64) and the kit's
  six at `files.sha256` (78–81); `place_c10.sh` both again (24–25); `gate_c10.sh` W7's two at `placed.sha256` (28)
  and every staged blob against its source (29–35); `verify_c10.sh` W7's two (25), every committed blob (26–32) and
  the committed `LOCK-s.md`'s sha256 (33). Applied (e65–66): "each byte for byte from its source, its sha256 checked
  at the fill and the placement and its blob at the gate and the verify" (observation 3 with it).
- **29 (NOT CHECKABLE).** The source is outside the check's scope: the coordinating session's message on W7's report
  (record 220476 of n-build's transcript, PI date 2026-12-19) reads "My close check, before it (exit 0): CLOSE CHECK
  PASS." No change.
- **35 (IMPRECISE).** Recounted: W6's values-check raw holds the prompt as sent, masked, in a fence (P1, its lines
  30–130), the report in a fence (V1, 132–201) and the dispositions (203–268), as LOCK-s v1.0's values-check raw
  does (P1–P3, V1–V3, the dispositions, T); LOCK-s v0.1's (`2026-12-07_s-lock-v0_1_valuescheck.md`) holds its five
  reports as returned (V1–V5), Code's dispositions and T, with no prompt section. R:130 has "in v0.1's values-check
  raw form", n-build's note (`req/note_raws_v1.md`, its line 14) "in the values-check raws' form (v0.1's, as LOCK-s
  v1.0's)". Applied (e85–86): "one raw in the form of LOCK-s v1.0's values-check raw (the prompt as sent, masked, and
  the report, each in a fence, then the dispositions; R:130 has "v0.1's values-check raw form")" (observation 4 with
  it).
- **42 (FAIL).** Recounted, by line numbers only: RESULTS.md at HEAD (its blob the tree's) holds the home folder's
  path, and with it the user's name, on one line, 34466, four times: the Q-F0 campaign's launch command as the entry
  of 2026-10-19 (head at 34292) records it, last changed in `de6dfc5` (`git blame`); and the gate's local-id pattern
  matches one line, 15003 (the prefix in a parameter's name, no id; the entry of 2026-11-22). `LOCK-s.md` and the
  seven raws hold none (the screen; the gate counts the staged diff). Applied (e98–99): "Neither `LOCK-s.md` nor any
  of the seven raws holds any of W6's nine identifier classes." The two lines are flagged for the seat in the
  request, untouched (observation 1 with it).
- **50 (NOT CHECKABLE).** n-build's other calls toward this commit: its account, in the request, counts no
  interpreter and no guard word in any call of its span. No change.

## Observations

- **1.** With item 42.
- **2.** Recounted: call 4 is the bare commit, as W5's and W6's were, and `gate_c10.sh` stages before it checks;
  W6's request (its line 53) and this request (THE ORDER) give the rule "Any FAIL or nonzero exit ends the window,
  with nothing retried." No change to the kit; the request adds that a gate FAIL leaves the nine paths staged and the
  placed files in the tree, touched by nothing until the coordinating session's word.
- **3.** With item 26.
- **4.** With item 35.
- **5.** Recounted: the PI's block is 2,870 bytes, 37 newlines and an unterminated 38th line; W6's brief is 96
  newlines and an unterminated 97th line (W6's request's lines 36–37, "96 lines, no final newline"; the raw's line
  15, "97 lines with no final newline"). Applied for the brief (e87–88): the two descriptions "count the same file,
  its last line unterminated". The entry's "38 lines with no final newline" stands; the answer's "37 lines" is not
  in this commit.
- **6.** Applied (e33): "it goes by path, unchanged, in that session's notes commit".
- **7.** Recounted: the answer's line 11 names, for its notes commit, the seat's raw, the PI's block as a routing
  raw, its own close line and n-build's on v1.0's entry. Applied (e107–108): "with the seat's raw, the PI's block as
  its routing raw and n-build's close line on this entry (item 7)".
- **8.** Recounted: `cap_of_lock` (scripts/s_sessions.py:122–138) refuses bytes off the identity's `lock_sha256`, a
  lock without the whole line "lock: LOCK-s v1.0", and anything but one cap line of the cap form; `lock_problems`
  (scripts/s_analyze.py:2068–2076) asks for that line and for the analyzer's sha256 named; neither reads a v0.1
  line. Applied (e63–64): "which neither `cap_of_lock` nor `lock_problems` refuses: of lock lines, each asks only
  that v1.0's be present".
- **9.** Recounted: the values-check raw's lines 28–30 mask one line of T (`gen10.sh`'s line 538) by one rule more.
  Applied (e68–69): "whole, but for one line masked by one rule more, as its lines 28–30 say".
- **10.** No change: "no interpreter ran but shasum" is the window requests' form and W6's entry's.
- **11.** Recounted against `gate_c10.sh` (its lines 2–7, 36–43 and 87–93) and `verify_c10.sh` (2–5 and 34–44).
  Applied (e102–106): the gate also checks "the staged `LOCK-s.md` ending in v0.1's text, the untracked set" and "the
  message's form"; the verify "the message, the status, origin's main".
- **12.** No change: the kit's other files are built after these dispositions; the request gives their sha256s, and
  the coordinating session's precheck reads them.
- **13.** The checker's own departures, recorded here and in the request: a name-only `ls` of `c10/`'s top level
  (the names `gl`, `standin`, `tools` and `vcraw` beside its scope's folders, nothing in them read); `ls` over
  several folders and `grep -c` over several files, printing scratch paths that hold the uid's temporary folder and
  n-build's session id (in its own transcript; no file content); one print of RESULTS.md's tokens holding the
  local-id prefix as text, hex runs masked (no id); two code files read at the seat's cited lines; three committed
  raws' heads or headings by `git show`, masked; `wc -c`, `od` and `tail -c` on named files outside `data/`.

## Changed beyond the report

- `tools/form_e4.sh` (`434f6789…9ac2`, 57 lines), new: the fill's and the gate's form checks on the two drafts, and
  the two quotations by words. On the revised drafts: FORM PASS. Its own test, in `tmp_form/`: the unchanged copy
  passes; a word changed in each quotation, a line made too long and the last blank line dropped each fail at their
  checks.
- The request skeleton: the gate-FAIL sentence (observation 2), and the flag on RESULTS.md's two lines (item 42).
- No second blind check: these dispositions are read by no blind check, and the request says so.
