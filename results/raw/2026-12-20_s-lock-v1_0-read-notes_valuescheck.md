# Values-check: the coordinating session's notes on `ac13e4b`, push #46, W7, W8 and the seat's read of LOCK-s v1.0

2026-12-20. Code (the coordinating session). The blind values-check of its notes on its notes commit `ac13e4b` and
push #46, on n-build's windows W7 (LOCK-s v1.0's draft placed) and W8 (LOCK-s v1.0's commit `1ed724a`), and on the
seat's read of draft 1 and the PI's routing of it (PI date 2026-12-20), as returned, with every disposition.

**What was checked.** One blind pass by a subagent, over these drafts:
- the entry's draft (sha256 `c9ab5cc1…38f0`, 342 lines);
- the close line on `ac13e4b`'s entry (`816072da…e1fa`, 32 lines);
- the routing raw (`cfa12b22…55c9`, 50 lines);
- the commit message's draft (`57ba6691…6e51`, 3 lines);
- their placement in a draft of the new `RESULTS.md` on `1ed724a` (`8626abd8…9651`, 52,333 lines), with n-build's
  close line (v2) inserted after v1.0's entry.

No window was open on the laptop during the pass: none was granted. n-build's message on its close line's v2 reached
the coordinating session in it (record 85386; observation 5), with the app's note that n-build had ended its turn
(85436); the pod session sent nothing. The coordinating session's own calls between the `Agent` call (its transcript's
record 85152) and the hand-back's delivery (record 85725) were 25, in records 85171 to 85427: 16 `Bash` commands (the
commit scripts of `ac13e4b` read as models in three and those of `542ae06` in one; the screen tool's class lines read;
the counts, in each file this commit carries, of the pod's id and of URL, port and `ssh -p` forms; a syntax check of
this commit's six scripts, with the last byte of each raw it carries and the class lines of `1ed724a`'s screen; the
`Agent` call's prompt compared with its file; the running list of slips read, and appended to twice; the listing tools
read for their next copies, in three; and n-build's delivered v2 compared with the extract twice, first on the
queue-operation record, an empty extract, then on the delivery), seven `Write`s (this commit's six scripts,
`common11.sh`, `stage11.sh`, `gate11.sh`, `verify11.sh`, `screen_notes11.sh` and `prepush14.sh`, and this raw's head)
and two wrap-ups. They ran no interpreter and no git write. Their departures are in the entry's account of the calls
after record 82555, with the rest.

**The checker's brief** was a file in the coordinating session's scratch folder (sha256 `2ad4c0a8…329f`, 119 lines),
named by its path in the `Agent` call's prompt (`7d8c2623…69f2`, 9 lines, equal by `cmp` to the call's input as the
transcript records it, its record 85154, with the file's last newline added), with its main bars restated; the
manifest the prompt named lists the five frozen copies. The subagent read the brief whole first (its view, the line
numbers stripped, equal to the file but for one empty numbered line after the last), then confirmed the five copies'
sha256s by `shasum -c` over the manifest, in its first command (five OK, exit 0). Neither the prompt nor the brief is
committed: the prompt names the brief's path in full, and the brief names a session id's prefix, bracketed. The brief:
- named the texts and their placement (the entry after line 23 of HEAD's RESULTS.md, before v1.0's head; n-build's
  close line, v2, after line 135; the close line after line 444) and what the commit is to carry, nine paths, with
  nothing untracked under `results/raw/` after it; and told the checker that the entry's values-check line and its
  account of the calls after record 82555, and the message's values-check part and its record number, come after its
  check;
- named the sources: the repository at `1ed724a` (RESULTS.md's entries, v1.0's and `ac13e4b`'s, with their lines at
  `1ed724a` and at `ac13e4b`; LOCK-s.md, the draft raw, its values-check raw and the seven window records `1ed724a`
  committed; the seat's raw and the routing raw of 2026-12-19; the list of record v2) and the seat's raw of
  2026-12-20 in the working tree; the PI's record in the span, with the coordinating session's closing messages and
  wrap-up questions, and its extract of the PI's routing pasted to n-build; the other sessions' messages and the
  app's notes of their turns, and the coordinating session's extract of n-build's message on its close line's v2;
  the coordinating session's messages in the span, with its copies; its checks, as tool calls and as files in its
  scratch (`ac13e4b`'s commit scripts and screen folder; the push; W7's precheck, grant, close check, report check and
  answer; the routing's extracts; W8's precheck, grant, close check, screen, report check and answer; the copies and
  checks of n-build's close line, its v2 and the five raws); the build, with its table of hash abbreviations, its
  quote corpus and its wrapping tools; and the listing of its own tool calls from record 77966 through 82555, with
  its table of command texts, unmasked, to be printed from only as a finding needs, its classes of command lines, the
  screen of every result in that span, the two examination scripts with their outputs, the calls table and its
  running list of slips;
- told the checker that the transcript's compaction summaries are not sources, that the persisted tool-output files
  are not to be opened, and that a record's UTC date may fall on the day before or after its PI date;
- named what to check, at least, by subject, the gate's declared table among them;
- quoted the list of record v2's items 1–5 verbatim, from `2026-11-10_list-of-record-v2_design-to-code_answers.md`
  (its lines 18–22);
- allowed the text class (`awk`, `sed`, `grep` and `jq`) and `shasum`, the text class over the transcript only after a
  prefilter, and barred any other interpreter, the lab's by its description; barred any write and any redirect into a
  file, any run of the coordinating session's scripts, any network, and an interpreter's name written plain in a
  command; identifiers typed plain, and patterns unbracketed, in scans too; a whole-tree `git status` and any content
  search over the tree; anything under `data/*/ckpt`, `data/*/reports` or the campaign folder, and the campaign's
  raws; the memory folder, other sessions' folders and transcripts, the side-session notes folder and the app's own
  folder; guard words in any command text, and any path holding a guard word as an argument; item 8's folder's name,
  its parent's and any piece of its path; the campaign folder's plain name anywhere but in a pathspec; time-ordered
  and long listings, `stat`, `du` and sizes but on one named file of the scratch where a claim needs it, as a
  departure, an unpruned `find`, and `git ls-tree` but with `--name-only` or `--object-only`; an output cap not stated
  in a line of the output, and a cut before the mask; and the two logs `f09c89b` committed, or any file named
  `gtime.log` or `gtime.err`;
- set item 3's pathspec, with the campaign folder's exclusion and the unit's stage-name exclusions written plain, on
  every git command over the tree or a range;
- barred from the report local paths, session ids, the pod's id, the user's name, any email address or email domain,
  any address or port, the volume's host name, clock times, money figures, guard words, the checkpoint family's name
  and the interpreter's name; and kept NOT CHECKABLE for claims that no tool can check before the commit.

**The report** is in §2, extracted verbatim by `jq -r` from the subagent's hand-back call, its record 1296 of the 1297
in its own transcript (the report came back through the harness's hand-back call, not as a text message), byte for
byte, with no mask: 374 lines (the message's 373 newlines, its last line ended by the newline `jq -r` adds; sha256
`1463a40b…f859`).
- The coordinating session's transcript holds it only in part: the harness saved the hand-back to a file and delivered
  a notice with a preview, in two copies (the queued message and the record that delivered it, its records 85722 and
  85725). The preview, 14 lines and 1,745 bytes with the harness's two-space indent stripped, is equal by `cmp` to the
  report's first 1,745 bytes in each copy, and the saved file is equal by `cmp` to the extraction less `jq -r`'s last
  newline (53,662 bytes).
- It names no local root, session id, agent id, user name, email address or domain, IP address, clock time, money
  figure, guard word, interpreter's name, campaign folder's name, stage name or the pod's id, and holds no tab; its
  one hit of the port class is a line anchor ("R:1541–1651"), and its 8 dollar signs, on 4 lines, are all in its
  quotes of commands (command substitutions and shell parameters, `awk` fields and `sed`'s last-line address). Its
  `<repo>`, `<own>` and `<transcript>` are the repository, the coordinating session's scratch and its transcript.
- Its tool calls, by a count of distinct tool-use ids in its transcript: 273 `Bash`, 15 `Read`s (the brief; the entry
  eight times, whole once and then in seven parts; the close line three times; the routing raw, the message and the
  seat's raw once each) and the hand-back, as its departures give them. Its transcript holds two compactions (its
  records 511 and 1110).
- Its commands, screened by the coordinating session after the pass (the record numbers here are its transcript's): no
  redirect into a file (its `>` signs are `awk` and `jq` comparisons and pattern text, besides redirects to the null
  device in eight commands and to the standard output in two, as it declares); `cp`, `mv`, `rm`, `mkdir`, `touch`,
  `tee`, `chmod` and `ln` at no command position; git in read forms only (`show`, `log`, `rev-parse`, `hash-object`,
  `merge-base --is-ancestor`, `remote get-url`, `status --porcelain` scoped to `results/raw` with item 3's two raw
  exclusions, and `ls-tree` in its full form twice in one command, as it declares), with `config`, `fetch`, `pull`,
  `push` and `stash` only in one `grep` pattern over the coordinating session's `pre7.sh` (642), and `fetch`, `push`
  and `grep` otherwise only in its own tests' patterns (1240, 1292), so no network call and no content search; none of
  the coordinating session's scripts run (28 commands name them, as text to read or search); no user's name, session
  id or prefix, or pod's id plain; n-build's id prefix bracketed in patterns and masks in 16 commands, three of them
  its own tests, where its departures say 13, and the pod session's, bracketed, in four, two of them its tests, which
  they do not name; the five guard words, the interpreter's name, the campaign folder's name and the stage name plain
  in two late commands, its own tests (1077, once each, in an `awk` pattern; 1081, three times each), where its
  departures name one; the campaign folder's name and the stage name otherwise only in three early commands (48, 271,
  355), nine and five times, in item 3's pathspec and its two raw exclusions as the brief set them, names plain, which
  its departure 1 counts as slips; the memory folder never listed, globbed or read, its name bracketed in patterns in
  eight commands, where its departures say seven, and plain only in labels, an `awk` test over its own commands (1041)
  and one quotation of the seat's raw (1065); no other session's folder or transcript touched; nothing under `data/`
  but in pathspec exclusions; `find` twice over the coordinating session's scratch, names only, pruning `ckpt` and
  `reports` (411, 626); `cd` in 33 commands (20 into the repository, 13 into folders of the scratch), as it declares;
  the coordinating session's transcript named in 118 commands, as it declares, and re-read once per item in loops in
  43 of them: the 36 `for` loops it declares and seven `while` loops (756, 764, 768, 788, 800, 821, 849), which it
  does not; `wc -c` in 14 commands, 17 runs, where its departures give 13 runs in 11 commands, the runs from a file:
  the four into a pipe (86, 764, 768, 936), on transcript texts and on two raws at `1ed724a` through `git show`, are
  among the targets it names but not in its counts; and no `stat`, `du`, long or time-ordered listing (607's `ls -l`
  is pattern text). Its other departures (unstated output caps, cuts before a mask, prints in its own tool output, and
  its errors) are in its report, for the seat to class.
- Its hash abbreviations, 58 distinct, are all the drafts' but four, the frozen copies' own (the entry's, the close
  line's, the message's and the RESULTS draft's), which this head names and its first command checked.

**Totals:** 93 items (73 CONFIRMED, 14 IMPRECISE, 0 FAIL, 6 NOT CHECKABLE) and 6 observations.

## 1. Dispositions

- **The fourteen IMPRECISE items,** applied, each recounted first; in the checker's words but where a change is named:
  - item 13, `pre7.sh`'s cuts before the mask;
  - item 29, what the answer to W8's report asked;
  - items 33 and 84, the third item for the seat in the entry and the close line's "For the seat", together;
  - item 39, the scripts' `cd`s into the repository;
  - item 41, `cp`'s name in patterns;
  - item 45, the git words as pattern text;
  - item 46, `ls-files` and `ls-tree` in the scripts;
  - item 50, the refused task-list update, with a change of form: the input as the record holds it,
    `{"advance":false}`, for its `{"advance": false}`;
  - item 55, slip (5)'s count;
  - item 57, slip (7)'s search;
  - item 66, the SendMessage receipts;
  - item 67, the harness's notices;
  - item 74, raw a's line 124, with a change on the coordinating session's recount: the line sets a pathspec for
    content searches, with three exclusions (`ckpt`, `reports` and the raws named by the campaign folder's name), not
    item 3's, and the entry says so.
- **The six NOT CHECKABLE items:** 76 and 91, the commit-time count in the entry and the message, and 78, 86 and 93,
  the not-pushed clauses in the entry, the close line and the message, are met by the gate, the verify and the push
  question; 79, the entry's next steps, is kept as written.
- **The observations:** 1 is applied as slip (15); 2 in W7's question bullet and the pod session's bullet, which now
  name the wrap-up questions (78769, 79171 and 79249; 80792 and 81369); 3 in the `find` clause, the overlays' forms
  (`ov_*`, `ova_*`, `overlay*`) named on the coordinating session's recount, beside `tmp*`, `standin*` and `fx`; 4
  needs no change (record 80422's whole-tree `git status --porcelain | wc -l` is a count only, which item 1 permits);
  5 in the v2 bullet, which now gives the delivered message's record and bytes; 6 in the close check's clause, which
  now says the closing blank line is counted.
- **The checker's departures:** in its departure 1, the three early commands carry item 3's pathspec and its raw
  exclusions as the brief set them, the names plain, so that part is the brief's form, not the checker's slip. The
  rest, with the coordinating session's screen of its commands in the head above (two late commands with the plain
  words where it names one; seven `while` loops re-reading the transcript besides its 36 `for` loops; `wc -c` in 17
  runs in 14 commands where it gives 13 in 11; the id prefixes and the memory folder's name in more commands than it
  says), are for the seat to class.
- **Written after the pass and checked by the coordinating session alone:** the entry's account of the calls after
  record 82555; the entry's values-check line and the message's, with the message's last record number (86247 for
  82555); the rewrap of the edited bullets, their words unchanged; and this raw's head.

## 2. The report, as returned

# Blind values-check: the coordinating session's notes on `ac13e4b`, push #46, W7, W8 and the seat's read of LOCK-s v1.0's draft 1 (the frozen copies in `<own>/s2026-12-20/notes11/vc11/`)

Roots: `<repo>` (HEAD `1ed724a`), `<own>`, `<transcript>`. "Record N" means line N of `<transcript>` unless it is named as another session's record. "Entry", "close line", "routing raw" and "message" mean the four frozen texts.

## Items

1. The frozen copies against `checked_manifest.txt`. **CONFIRMED (no mismatch).** I ran `shasum -a 256 -c checked_manifest.txt` from `<own>/s2026-12-20/notes11/vc11/`. It printed five lines, each OK: `checked_RESULTS_draft.md` 8626abd8…9651, `checked_close.md` 816072da…e1fa, `checked_entry.md` c9ab5cc1…38f0, `checked_msg.txt` 57ba6691…6e51 and `checked_routing_raw.md` cfa12b22…55c9.

2. The placement: the entry after line 23, n-build's `close_e4_v2.md` after line 135 and the close line after line 444 of HEAD's RESULTS.md. **CONFIRMED.** I rebuilt the file from `git show 1ed724a:RESULTS.md` with `sed -n` ranges 1–23, 24–135, 136–444 and 445 to the end, with the three files between. `cmp` against the draft: EQUAL. The draft has 52,333 lines, which is 51,820 + 342 + 139 + 32.

3. The form of the entry and the close line: no line over 118 characters except link lines, and the entry ends with a blank line. **CONFIRMED.** A grep for lines of 119 or more characters, under `LC_ALL=en_US.UTF-8`, found none in either file. Line 342 of the entry is empty.

4. The message's form: ASCII only, three lines, the co-author line last. **CONFIRMED.** A byte test for non-ASCII found 0. The message has 3 lines: line 2 is empty and line 3 is the co-author line, whose address is of the no-reply class.

5. Entry, lines 1–7: the head ("PI date 2026-12-20; "route as given""; "The entry below this one is v1.0's (R:24–135 at `1ed724a`)"; "`ac13e4b`'s follows it (R:137–444 at `1ed724a`)"). **CONFIRMED.** In HEAD's RESULTS.md, v1.0's entry runs from line 24 to line 135 and `ac13e4b`'s from line 137 to line 444. The PI's words are as in item 20.

6. Entry, lines 8–10: the two commits written in full, and "this commit's parent". **CONFIRMED.** `git rev-parse ac13e4b` and `git rev-parse 1ed724a` each equal the entry's full form (a `grep -F` for the backticked hash found it). `git log -1 --format=%p HEAD` printed `ac13e4b`; `ac13e4b`'s parent is `f09c89b`.

7. Entry, lines 11–21: `ac13e4b`'s stage (78565), gate (78573), commit (78580), verify (78593), screen (78600) and pre-push check (78607). The figures checked: 51,398 to 51,707 lines; the entry at lines 24–332; 835 lines added (526 + 309) and none removed; 0 on every class; the message ASCII in 3 lines with the co-author line last; the home prefix 0; VERIFY PASS with its parents and equalities; 1 commit, 2 file-diffs, 839 added lines, six classes CLEAR, gitleaks 0 findings, gl5 exit 0; PREPUSH PASS, linear on `367f2dc`, the refspec naming `ac13e4b`; `prepush13.sh` at `2dec2dec…d1d7`. **CONFIRMED.** I ran `jq` over `sed -n '78565,78607p'` of `<transcript>`, and each tool result prints its figures as quoted. `shasum -a 256` of `prepush13.sh` printed `2dec2dec…d1d7`.

8. Entry, lines 21–23: the two notices (records 78674 and 78675; `d6dec45a…1d73`, 7 lines, 1,243 bytes, and `607c982e…b8dc`, 3 lines, 706 bytes), each sent equal to its file (record 78693). **CONFIRMED.** I extracted the two SendMessage `message` fields with `jq -j` and compared them by `cmp` with `notice_nb.txt` and `notice_pod.txt`: equal. `shasum`, `awk` and `wc -c` give the hashes, lines and bytes as quoted. The result at record 78693 shows both equal.

9. Entry, lines 24–28: the two sessions' notes at record 79180. **CONFIRMED.** Record 79180's text has the pod session's check of its close line at R:1541–1651 at `ac13e4b`, equal to its frozen file; `shasum` of the coordinating session's copy gives `76f0c1c5…d51b`. It records 326 lines lower (17 + 309), the pod stopped and the next re-touch due by 2026-12-22. It also has n-build's note: W7's request sent, and two departures after the send (a Bash line count of a memory file; an empty extraction file overwritten in place).

10. Entry, lines 29–34: the push asked in three closing messages (78775, 79176, 79255), the last two with W7's question; "Yes to all." at record 79268 (human kind, 11 bytes, equal to `pi_word_w7.txt` by `cmp`), answering 79255's two questions. **CONFIRMED.** The three messages ask for the push of the three commits. 79176 and 79255 add W7's place question (under `results/raw/` or at the root; the values-check raw beside the draft or not). A `jq` scan of records 77966–82555 for user records of human origin finds one, record 79268. Its text is "Yes to all.", 11 bytes, and `cmp` shows it equal to `pi_word_w7.txt`.

11. Entry, lines 35–40: push #46 (records 79331 to 79473). **CONFIRMED.** The results:
    - 79331: HEAD `ac13e4b`; origin's main `367f2dc` by the tracking ref and `ls-remote`; 34 untracked lines, equal to the precheck's listing; nothing staged; no stash; the three destination names absent; the three commits linear.
    - 79443: PREPUSH PASS, exit 0.
    - 79453: `367f2dc..ac13e4b`, exit 0.
    - 79473: `ls-remote`, the tracking ref and HEAD all `ac13e4b`; 0 ahead and 0 behind; the porcelain as before; four tags; no stash.

12. Entry, lines 41–43: W7's request (record 78779): 292 lines, 27,139 bytes, `0e6b7a7a…15c5`. It is equal to its send (n-build's record 219746, by `jq -j`; 27,140 bytes, `bd9142a6…c423`, raw d) except for the final newline. **CONFIRMED.** `shasum`, `awk` and `wc -c` of `req_w7_rec.txt` and `req_w7_sent.txt` in `<own>/s2026-12-19/w7/` give the figures as quoted. Raw d in `in/` has the send's sha256. `cmp` shows the two equal less the final newline.

13. Entry, lines 43–44: "`pre7.sh` … six cuts that ran before the mask removed from it first, its first copy kept, record 78900". **IMPRECISE.**
    - `grep -c 'cut -c'` counts 12 in the first copy (`pre7.sh.v0`) and 5 in `pre7.sh`.
    - `diff pre7.sh.v0 pre7.sh` gives the hunks 76c76, 78c78, 80,81c80,81 and 148,149c148,149: six lines.
    - On the first copy's side those six lines hold 1, 2, 1, 1, 1 and 1 cuts, so seven cuts were removed.

    Fix: "seven cuts, on six lines, that ran before the mask removed from it first".

14. Entry, lines 43–47: the precheck. The figures checked: `63a758fb…e22d`, 235 lines; run at 78908; output `758c1c9a…59bb`, 195 lines; 37 checks ok and none NO; last line "PRECHECK DONE"; the flagged lines read at records 78922–79117; `pre7_findings.txt` at `11a88311…17f3`, 52 lines; PRECHECK PASS as the grant's verdict (its line 11). **CONFIRMED.** `shasum` and `awk` of the three files give the hashes and lines. `grep -c` counts 37 ok lines and 0 NO lines in the output, and its last line is as quoted. The calls are at the records named, and line 11 of `grant_w7_v1.txt` holds "PRECHECK PASS".

15. Entry, lines 47–57: the repository, the kit, the draft, the values-check raw, `place_v2.sh` and n-build's account. The figures checked:
    - the draft: `82738adc…bb89`, 1,893 lines, 159,217 bytes; its lines 612 on equal by blob id; its line 6 the one difference from the build at `542ae06`;
    - the values-check raw: `15d0cca5…6914`, 2,488 lines, 218,998 bytes;
    - the briefs at n-build's records 211143, 212849 and 214658;
    - tests 49 of 49 and CHECK PASS;
    - n-build's account: 165 calls, then 39 calls after it.

    **CONFIRMED.** Lines 33, 37, 40–41, 44, 92–111 and 113 of `pre7_out.txt` give each item. `git show 1ed724a:` of the two raws, through `shasum`, `awk` and `wc -c`, gives their hashes, lines and bytes as quoted. Line 40 of `pre7_findings.txt` and line 18 of `grant_w7_v1.txt` give "39 calls" after record 219285.

16. Entry, lines 57–60: the three observations that went to the grant. **CONFIRMED.** `grant_w7_v1.txt` gives all three: the head's line 3 (the builder's sha256) not named among the differences; 42 results with the user's name against n-build's 41, the 42nd under its other results; and n-build's two departures after the send.

17. Entry, lines 61–70: W7's grant and the pod session's notice. The figures checked: the grant at `86de8506…4be1`, 35 lines, 6,333 bytes, compared by `cmp` at record 79660; its terms; the re-check, with the kit 28 OK at record 79418; the notice at `b8f80ee7…077d`, 3 lines, 544 bytes. **CONFIRMED.** `shasum`, `awk` and `wc -c` of `grant_w7_v1.txt` and `pushed46_pod_v1.txt` give the figures. `jq -j` of the messages at records 79639 and 79640, compared by `cmp` with those files: equal, and the result at record 79660 shows both equal. The grant's lines hold the terms as quoted: line 7 the push, line 13 the kit, line 19 the re-check. The result at record 79418 shows 28 OK.

18. Entry, lines 71–79: W7's close check. The figures checked: n-build's end notice at record 79751; `close7.sh` at `1277321b…a319`, 42 lines; its output at `c96e7363…203a`, 29 lines, with 27 checks ok, CLOSE CHECK PASS and exit 0; the four window calls; records 79838 and 79858. **CONFIRMED.**
    - Record 79751's text is "W7 ended; the last call's exit: 0".
    - `shasum` and `awk` give the hashes and lines of the script and its output, and `grep -c` counts 27 ok lines and 0 NO lines.
    - The result at record 79812 shows exit 0.
    - Record 79838 extracted n-build's records 219974, 219994, 220003 and 220012.
    - Record 79844 shows DIFFERS on indentation alone, and record 79858 shows them equal.

19. Entry, lines 80–87: W7's report, its check and the answer. The figures checked:
    - the report: record 79939, 141 lines, 13,065 bytes, `2db6f87c…32b5`; raw e at `f6c57d45…db03`, 13,066 bytes;
    - the check: `chk_rep7.sh` at `7f242e2c…df72`, 91 lines, run at 80026; its output at `87a6341b…f4d6`, 57 lines, ending "CHECK REP7: no NO line";
    - its findings: one IMPRECISE and two observations;
    - the answer: `8dfc748d…61dd`, 31 lines, 5,585 bytes, compared at record 80253.

    **CONFIRMED.** `shasum`, `awk` and `wc -c` of `rep_w7_rec.txt`, `rep_w7_sent.txt` (raw e's sha256), the script, its output and the answer give the figures as quoted, and the output's last line is as quoted. `jq -j` of the message at record 80237, compared by `cmp` with the answer: equal; the result at record 80253 shows them equal. The answer gives the IMPRECISE (11 calls against 14, three of them by the path written out) and the two observations.

20. Entry, lines 88–96: the seat's raw and the PI's routing. The figures checked:
    - the seat's raw: `1443ac41…804c`, 98 lines, 24,472 bytes, hashed at record 80422 and read at 80442;
    - the routing: n-build's record 220579, of human kind, found at record 80494 and extracted at 80506 — 2,870 bytes in 38 lines, the last without a newline, `45db4d15…386c`, no paste markup;
    - the routing raw: `cfa12b22…55c9`, 50 lines;
    - the PI's words "PI: route as given"; items 2 and 4 [go], 5 [as routed] and 8 [yours].

    **CONFIRMED.** `shasum`, `awk` and `wc -c` of the seat's raw give its figures; the result at record 80422 prints the same hash; record 80442 is a Read of it. The calls at records 80494 and 80506 and their results are as described. `rec220579.txt` has 2,870 bytes, 37 newlines and sha256 `45db4d15…386c`; its last line is "PI: route as given" and it has no paste markup. Line 98 of the seat's raw is "PI: ___". The block's brackets are as quoted.

21. Entry, lines 97–105: the block against the seat's §7. **CONFIRMED.** I compared `rec220579.txt` with lines 78–98 of the seat's raw:
    - the head's additions and "HEAD read: ac13e4b" are there;
    - "No new version of PROPOSAL-s." is absent from the block;
    - the four group headers S, P, C and D stand plain, each with a dash and a name;
    - the added words of items 1, 2, 4, 5 and 6 are as quoted, item 6 naming 70307–72083 and 73754–76404;
    - the brackets of items 2, 4, 5 and 8 are kept, and those of items 1, 3, 6 and 7 are absent.

22. Entry, lines 106–111: item 7. The figures checked: n-build's question at record 80349, 736 bytes, equal to its send (n-build's record 221397); the answer `ans_q7_v1.txt` at `44a91e63…2dac`, 15 lines, 2,190 bytes, compared at record 80661; "as v0.1's rode in `3c85e72` after `36b3992`". **CONFIRMED.** The question's text and its send are as quoted. `shasum`, `awk` and `wc -c` give the answer's figures, and `cmp` with the message at record 80641 shows them equal. `git log -1 --format='%h parent %p' 3c85e72` printed parent `36b3992`. `git show --format= --name-only 3c85e72`, with item 3's pathspec, lists the seat's v0.1 read raw (`results/raw/2026-12-08_s-lock-v0_1-draft-read-and-5a-recount_design-to-code_answers.md`).

23. Entry, lines 112–118: the pod session and the block. The claims checked: the block's head names the pod session among those adding close lines; item 7 names two close lines; item 5 is the pod session's sitting request; no record of human origin in the pod session's transcript after its record 55000 (by the script at record 80583); the PI was asked in the closing messages at records 80797, 81375, 81680 and 81881, with no answer; the pod session has no close line here. **CONFIRMED.** `rec220579.txt`'s head and items 5 and 7 say so. The result at record 80583 shows no record of human origin. The four closing messages ask whether to forward the block. No user record of human origin follows record 79268 in the span. None of the commit's nine paths holds a close line by the pod session.

24. Entry, lines 119–121: W8's request (record 80803): 393 lines, 38,546 bytes, `1c28feb3…f6cf`. It is equal to its send (n-build's record 223414; 38,547 bytes, `7f40e9a7…d645`, raw b) except for the final newline. **CONFIRMED.** `shasum`, `awk` and `wc -c` of `req_c10_rec.txt` and `nb_send_223414.txt` in `<own>/s2026-12-20/c10pre/` give the figures. Raw b has the send's sha256. `cmp` shows them equal less the final newline.

25. Entry, lines 121–135: W8's precheck. The figures checked:
    - the four scripts: `chk_a.sh` at `8dbfe637…d5b8`, run at 80853; `chk_b.sh` at `96f4e259…2664`, 80906; `chk_d.sh` at `2482d579…8e85`, 80983; `chk_e.sh` at `4b35610f…4980`, 81020 and 81040;
    - the repository: 37 untracked lines and 6 refs;
    - the kit: `f1664338…200e`, 37 lines, 37 OK;
    - the lock's one hunk: lines 3–4, which are the draft's 596–597 and the seat's raw's line 51, and equal by `cmp` from line 612 on;
    - n-build's account: records 220408–223019, 251 calls.

    **CONFIRMED.** `shasum` of the four scripts gives the hashes, and their calls are at the records named. `grep -c NO` over their outputs finds 0. Line 10 of `chk_a_out.txt` reads "ok kit_c10.sha256 at f1664338...200e". The outputs give the rest as quoted.

26. Entry, lines 136–143: W8's grant. The figures checked: `9cadcaa0…4fbc`, 43 lines, 8,505 bytes, compared at record 81176; its terms; the PI's word cited as n-build's record 220579, item 2; the answer to n-build's FOR YOU; five observations. **CONFIRMED.** `shasum`, `awk` and `wc -c` of `grant_w8_v1.txt` give the figures. `cmp` with the message at record 81175 shows them equal, as does the result at record 81176. The grant's lines are as quoted.

27. Entry, lines 144–155: W8's close check, the window's calls and the screen. The figures checked:
    - `close8.sh` at `36417f64…d067`, 83 lines; its output at `190caade…a90c`, 76 lines, with 59 checks ok, CLOSE CHECK PASS and exit 0;
    - nine paths at mode 100644, 6,283 lines added;
    - LOCK-s.md at `bbfd3a7b…a356`;
    - RESULTS.md at 51,820 lines, "the entry at lines 24–136";
    - 35 untracked lines and the kit 37 OK;
    - `win8.sh` at `10e838ad…3816`, run at 81525, with n-build's records 223586, 223632, 223641, 223666, 223684 and 223696;
    - the screen at record 81626: 1 commit, 9 file-diffs, 6,291 added lines, six classes CLEAR, gitleaks 0 findings, gl5 exit 0.

    **CONFIRMED.** `shasum` and `awk` of the script, its output and `win8.sh` give their hashes and lines. `grep -c` counts 59 ok lines and 0 NO lines. Line 47 of the output reads "lines 24-136 = my filled entry". `git show 1ed724a:LOCK-s.md | shasum -a 256` printed `bbfd3a7b…a356`. The results at records 81479 to 81626 are as quoted.

28. Entry, lines 156–161: W8's report, its check and the answer. The figures checked:
    - the report: record 81685, 187 lines, 15,557 bytes, `285accf8…23f8`; raw c at `4900c298…e6bb`, 15,558 bytes;
    - the check: `chk_rep8.sh` at `950ae21d…d33b`, 149 lines, run at 81759; its output at `1354741c…2936`, 144 lines; 0 FAIL and 0 IMPRECISE; its two NO lines one observation, that only record 221202's result carries the error flag;
    - the answer: `5ff2a73d…d6c3`, 33 lines, 7,426 bytes, compared at record 81833.

    **CONFIRMED.** `rep8_rec.txt` has 186 newlines and 187 lines (the last without a newline), 15,557 bytes, `285accf8…23f8`. Raw c's sha256 equals that of `nb_send_223877.txt`. `shasum` and `awk` give the script's, the output's and the answer's figures. `cmp` of the answer with the message at record 81832 shows them equal. See observation 1.

29. Entry, lines 161–163: the answer asked for "its close line, the five raws with their counts, and its view on W7's request and report riding here". **IMPRECISE.** Lines 30–33 of `ans_rep_w8_v1.txt` ask for:
    - (1) the close line;
    - (2) three raws (the entry's values-check, W8's request and W8's report) with their counts, under names it proposes;
    - (3) its view on whether W7's request and report should ride here: "If yes, send them with the others, with their counts."

    Fix: "its close line; three raws with their counts (the entry's values-check, W8's request and its report), under names it proposed; and its view on W7's request and report riding here, those two with their counts if yes".

30. Entry, lines 164–186: n-build's close line and its five raws (record 81886). The figures checked:
    - v1: `40ac556a…cded`, 138 lines, 14,691 bytes;
    - raw a: `84d27f85…54f6`, 584 lines, 51,872 bytes, its brief masked by four rules on 3 lines, the masked prompt `c3b72b84…4cd3`;
    - the copy: `in_copy.sh` at `b9a4ff2d…4f2e`, run at 81941, COPY PASS;
    - the check: `chk_in11.sh` at `5ae6d385…f2f8`, 169 lines, its first version kept; its run at 82204 with six NO lines; five Edits at 82318–82326; the re-run at 82328; its output at `157a454c…a997`, 188 lines, ending "CHECK: no NO line";
    - its findings: the IMPRECISE (d:331–332 against d:334 and d:335) and the observation (d:489–491 against d:492 and d:493);
    - the answer: `f0e18dcd…0149`, 17 lines, 4,942 bytes, compared at record 82385.

    **CONFIRMED.** `shasum`, `awk` and `wc -c` of the files give their figures. Lines 18–21 of raw a read "`build_vcraw10.sh`'s four rules", "changes 3 of its lines (3, 10 and 15)" and "`c3b72b84…4cd3`". The calls are at the records named. In the draft raw at `1ed724a`, `site.json` is at line 334 and `second.json` at line 335; `0fead8c7…4ad1` is at line 492; `6c9bf2d7…b670` is at line 493 and also at lines 56 and 291. `cmp` of the answer with the message at record 82384 shows them equal.

31. Entry, lines 187–199: n-build's v2. The figures checked:
    - n-build's record 224675 by `jq -j`: 27 lines, 2,024 bytes, `ff50db08…e513`;
    - `close_e4_v2.md`: `2a41cc69…4bfa`, 139 lines, 14,778 bytes; one hunk, v1's lines 26–28 to v2's 26–29;
    - the copy: COPY PASS;
    - the check: `chk_v2.sh` at `751e365c…36e5`, 60 lines; its output at `d9b7ef53…d08a`, 49 lines, "CHECK V2: no NO line"; its first run's one NO line;
    - v2's form: widest line 116, no tab or trailing space, one final newline, every class 0;
    - the anchors in the draft raw at HEAD.

    **CONFIRMED.**
    - `nb_224675.txt` (the call at record 83960, its result at 83964) and the two copies give the figures by `shasum`, `awk` and `wc -c`.
    - `diff` of v1 and v2 shows one hunk, lines 26–28 to 26–29.
    - The last line of `chk_v2_out.txt` is as quoted. `chk_v2_out_run1.txt` holds one NO line, its line 39, where the test wanted a full form; in the final run that line is ok on the abbreviated form.
    - The width, tab, trailing-space and class tests on v2 give the figures as quoted.
    - In the draft raw at `1ed724a`: §4 heads at line 269, §5 at 325, §10 at 454 and §11 at 528. `6c9bf2d7…b670` appears in full at line 291. `0fead8c7…4ad1` appears abbreviated at line 492 and in full only at lines 1412 and 1435.

32. Entry, lines 200–203: the items for the seat, (1) and (2). **CONFIRMED.** (1) is as item 23. (2): line 32 of the seat's raw cites "d:331–332" and "d:489–491"; the draft raw's lines are as in item 30; v2's lines 26–29 carry "(d:334–335; the seat's raw gives d:331–332)", "(d:291)" and "(d:492–493)".

33. Entry, lines 203–206: item (3) for the seat, "the seat's §5 names records 73754–76404 and anchors them at R:148–310 at `ac13e4b`, a range that also holds that entry's account of the calls after its listing, records 76405–77965, 128 calls (R:236–310)". **IMPRECISE (incomplete).** Line 65 of the seat's raw also anchors records 70307–72083 at R:448–562 at `ac13e4b`. Lines 498–562 of RESULTS.md at `ac13e4b` are `542ae06`'s entry's account of the calls after its listing (records 72084–73753, 146 calls), which those record numbers do not name either. Fix: "(3) the seat's §5 names records 70307–72083 and 73754–76404 and anchors them at R:448–562 and R:148–310 at `ac13e4b`, ranges that also hold each entry's account of the calls after its listing, records 72084–73753, 146 calls (R:498–562), and 76405–77965, 128 calls (R:236–310); the close line on `ac13e4b`'s entry asks whether "inert" covers them;".

34. Entry, lines 206–207: item (4) for the seat, slip (7), which corrects a sentence of the W7 grant that was not committed. **CONFIRMED.** Line 3 of `grant_w7_v1.txt` holds the sentence, and the grant exists only in `<own>`. Its quotations of the word and of its answer match records 79268 and 79255.

35. Entry, lines 208–214: the tally of 425 calls by tool. The figures checked: ToolSearch 5 (four loading SendMessage's schema, each after a compaction, and one TaskStop's); TaskStop 2 (80093, 80190); ReadNotifications 1 (81659); six compactions (78361, 78972, 79289, 80369, 81230, 82024). **CONFIRMED.** `jq` over `sed -n '77966,82555p'` of `<transcript>` counts 425 tool_uses, by tool as quoted and equal to `mycmds13_out.txt`. The SendMessage loads are at records 78659, 79633, 80611 and 82377, after the compactions at 78361, 79289, 80369 and 82024. The result at record 81659 is "No queued notifications.". The six compaction summaries are at the records named.

36. Entry, lines 214–220: what the calls ran, including the values-check raw's head fixes (records 78441–78516) and the listing's preparation and first run (82549, 82555). **CONFIRMED.** `calls_desc.tsv` and the command bodies show Edits at records 78477 and 78479, and record 78516 "Rebuild … with the three fixes". Record 82549 copies the listing tools into `notes11/` by `sed`, and record 82555 runs the listing. The other groups are at their records.

37. Entry, lines 220–223: no interpreter in any command's text; the runs of `screen4` and `gl5` only in their two screen windows (78600, 81626); no guard word, interpreter's name, campaign folder's name or stage name plain in a command; item 3's two exclusions in one pathspec (78640). **CONFIRMED.** `jq` over the span's Bash commands, with bracketed patterns, found no plain hit. The two screen scripts run at records 78600 and 81626; records 81601, 82289 and 82294 only hash them or grep them. The pathspec at record 78640 is `-- . ':!data/*/ckpt/**' ':!data/*/reports/**'`.

38. Entry, lines 223–230: `cd` in 43 commands, with the lists and forms, and the harness's resets after 13. **CONFIRMED.**
    - The command bodies hold the 20 into the repository, the 17 into its own scratch and the 8 into n-build's scratch as listed, and record 80052's `cd` into the temporary folder in a subshell.
    - Records 81833 and 82385 are in the first two lists and record 79413 in the last two, so 20 + 17 + 8 + 1 − 3 = 43.
    - The forms are as stated: a subshell at record 81444, a command substitution at 81114, top level at 80872 and 80932.
    - Reset notices are in the 13 results named.

39. Entry, lines 231–233: "Its scripts' `cd`s: into the repository in eight (`build10.sh`, `chkres10.sh`, `prepush13.sh`, `pre7.sh`, `close7.sh`, `close8.sh` and `chk_in11.sh` at their top level, `chk_b.sh` in a subshell)". **IMPRECISE.** Line 6 of `common10.sh` is a top-level `cd` into the repository (with `|| exit 1`). The stage, gate and verify scripts source it (`K=$(cd "$(dirname "$0")" && pwd); . "$K/common10.sh"`), and they ran at records 78565, 78573 and 78593. Fix: "into the repository in nine (`build10.sh`, `chkres10.sh`, `common10.sh` (sourced by the stage, gate and verify scripts), `prepush13.sh`, `pre7.sh`, `close7.sh`, `close8.sh` and `chk_in11.sh` at their top level, `chk_b.sh` in a subshell)".

40. Entry, lines 235–237: `mkdir` in 7 commands, `cp` in 4, `sed -i` in 2 and `tee` in 1, each in its own scratch. **CONFIRMED.** The command bodies at the records named show them: two `cp`s at record 78311; `sed -i` at 78900 and at 82555, the latter on `prints15.sh`; `tee` at 81941, into an output file.

41. Entry, lines 237–238: "No `rm`, `mv`, `touch`, `ln` or `chmod` run, their names only in patterns and labels, as `cp`'s is outside its four runs (77985, 78125); no `stat` (82459's is `git show`'s `--stat`)". **IMPRECISE (the `cp` list).** There is no run of the five and no `stat`: record 79782's "stat" is a `grep` pattern and record 82459's is `--stat`. But `cp`'s name also stands as pattern text in eight more commands: 78936, 78942, 79864, 80032, 80046, 81468, 81556 and 81743. Fix: "as `cp`'s is outside its four runs (77985 and 78125, and in patterns in eight more: 78936, 78942, 79864, 80032, 80046, 81468, 81556, 81743)".

42. Entry, lines 239–242: `find` (five without `-prune` in four commands; record 81997 pruned) and long listings in five commands (79397, 79505, 80099; 80422; 81428). **CONFIRMED.** The command bodies hold the unpruned finds at records 79413 (two), 79969, 80926 and 81444. Record 81997 prunes `ckpt`, `reports` and other paths (see observation 3). `ls -l` is at the five records, record 80422's on the seat's raw with `awk '{print $1, $5}'`. None lists a `ckpt` or `reports` folder.

43. Entry, lines 242–244: `kill` in records 80212 and 80221. **CONFIRMED.** The bodies hold a poll by `kill -0` and a stop by process id, and their results show that no stop was needed.

44. Entry, lines 244–248: git in the commands. The forms checked: the commit (78580); the push (79453); `ls-remote` twice (79331, 79473); the read forms with their counts; `git grep -c` at record 79026. **CONFIRMED.** The command bodies hold `show` in 13 commands, `diff` in 6, `status` in 6, `rev-parse` in 5, `log` in 2 and `stash list` in 3. They also hold `tag` and `rev-list` at record 79473, `for-each-ref` at 80593 and `blame --porcelain` at 81108. The `git grep -c` at record 79026 runs over the named files with a bracketed pattern.

45. Entry, lines 248–249: "git words otherwise only as label or pattern text (78005, 78019, 78922, 79027, 79870, 79886, 80052)". **IMPRECISE (the list is incomplete).** `cls14_out_masked.txt` and the command bodies show git words as pattern text also in records 79864, 81468 and 81556. Fix: "(78005, 78019, 78922, 79027, 79864, 79870, 79886, 80052, 81468, 81556)".

46. Entry, lines 249–254: git in the scripts, whose read forms include "`ls-files` by path, `ls-tree --name-only`". **IMPRECISE.**
    - Line 29 of `build10.sh` runs `git ls-files` over the tree (`-- .` with item 3's exclusions, the campaign folder's and the stage name's among them), not by path.
    - Line 27 of `close8.sh`, run at record 81479, runs `git ls-tree` in its full form over the commit's nine paths and counts the lines with mode 100644 and type blob. That is against the seat's `--name-only`/`--object-only` form, and it is not declared.
    - The rest of the bullet holds: the stage script's `add` at record 78565; `ls-remote` in the three scripts; `commit`, `push`, `fetch` and `pull` only as text.

    Fix: replace "`ls-files` by path, `ls-tree --name-only`," with "`ls-files` by path and, in `build10.sh` (its line 29), over the tree with item 3's pathspec; `ls-tree --name-only` and, in `close8.sh` (its line 27, run at 81479), `ls-tree` in its full form over the commit's nine paths, its modes and types counted, against the seat's `--name-only`/`--object-only` form (a slip);".

47. Entry, lines 254–257: the transcripts (its own in 31 commands; n-build's in 21 and in its check scripts; the pod session's once, at record 80583) and n-build's scratch named in 39 commands, every redirect into its own scratch. **CONFIRMED.** The command bodies give these counts by the bracketed globs. The redirects in those 39 commands write into variables that name folders of `<own>`.

48. Entry, lines 257–259: the memory folder, by the file tools (Read 25, Edit 24, Write 1) and by Bash twice (79202, 82405); its name in one `jq` substitution (78005). **CONFIRMED.** `jq` over the span's Read, Edit and Write paths (classified only, never opened) counts 25, 24 and 1. The two Bash bodies are as stated, as is record 78005's substitution.

49. Entry, lines 259–260: three commands exited 1 on their last test (81468, 82186, 82485). **CONFIRMED.** Their results show exit 1 after a `grep -c` of 0 (81468, 82485) and after a `cmp -s` that found a difference (82186). Record 79870 also exited 1, from a parse failure, which slip (9) declares.

50. Entry, lines 260–261: "one task-list update was refused for its form and resent (78563)". **IMPRECISE.** Record 78563's input was `{"advance":false}`, refused with "Pass {"items": [...]} (whole plan), {"advance": true}, or {"done": [n], "start": m}.". No resend followed. The next update_plan, `{"advance":true}` at record 78622, came after the calls from the stage to the pre-push check. Fix: "and one task-list update, `{"advance": false}` (78563), was refused for its form; the next, at 78622, advanced the plan".

51. Slip (1), entry lines 262–266. **CONFIRMED.** `cls14_out_masked.txt` and the command bodies show the scratch path typed whole in the nine commands named: an `ls` of two folders, seven `cd`s and two assignments, each after record 80442. Record 78019's `grep` pattern holds pieces of the user's name plain after a one-letter bracket.

52. Slip (2), entry lines 266–267. **CONFIRMED.** The first parts of local ids stand plain in the loop list at record 79660 and in the patterns at records 80052 (one id), 80066, 80099 and 80184.

53. Slip (3), entry lines 267–269. **CONFIRMED.** Record 79202 runs a line count and record 82405 a `grep` of the routing log's bullet heads, both on memory files by explicit path; record 82405 is after record 80442.

54. Slip (4), entry lines 269–274. **CONFIRMED.** The results:
    - 79397: one line with n-build's path and "No such file"; 79418: 28 OK;
    - 79591: one `cmp` line with its own path;
    - 79660: two 14-character fragments;
    - 82294: one line holding the home folder's path;
    - 82549: 12 lines with full paths.

55. Slip (5), entry lines 275–282: "in 102 commands, 83 of them after record 80442". **IMPRECISE.** By the slip's own test (a `cut -c` range other than a hash's, or a `head` or `tail` count above 1, with no statement), the count is 100.
    - Line 3 of `ex11b_out.txt` lists 102 commands, including records 79969 and 80221.
    - The bodies of those two hold only `cut -c1-64` (a full sha256's width, which `ex11b.sh` itself exempts) and `tail -c 1` (a count of 1).
    - Both are before record 80442, so the 83 listed after it stand; that list equals `caps83.txt`.

    Fix: "in 100 commands, 83 of them after record 80442".

56. Slip (6), entry lines 283–285. **CONFIRMED.** The command bodies show the finds at records 79413 (two depth-bounded name searches), 79969 (depth 2), 80926 and 81444, none over `ckpt` or `reports`.

57. Slip (7), entry lines 286–289: "… and the search began at record 79280". **IMPRECISE (incomplete).** The text search did begin at record 79280: record 79367 ran `sed -n '79280,$p'` with a `grep` for the words and found records 79305 and 79308. But a scan from record 78000 (record 79387) took only user records whose content is a string. Record 79268's content is an array of one text part, so the scan missed it. Fix: "and the search for the words began at record 79280 (79367), while a scan from record 78000 (79387) took only user records whose content is a string, and 79268's is an array of one text part".

58. Slip (8), entry lines 289–291. **CONFIRMED.** Record 80066 holds lines with 5 and 7 `grep` substitutions, and record 80184 holds 8. Each was moved to the background at the 120-second limit, as their notices show. TaskStop at records 80093 and 80190 carries the tasks' ids. `scr7.sh` ran at records 80212 and 80221.

59. Slip (9), entry lines 291–294. **CONFIRMED.** Record 79870's result is a parse error with exit 1. Record 79886 runs `awk -f` twice. Record 79844 shows DIFFERS on indentation alone, and record 79858 shows them equal.

60. Slip (10), entry lines 294–296. **CONFIRMED.** The loop at record 80932 sets each pair by an unquoted parameter, and its result is four NO lines with an empty second path. Record 80938 prints four ok lines.

61. Slip (11), entry lines 296–298. **CONFIRMED.** The Write is at record 81451. The Edit at record 81466 removed the test against the sha256 written out. The full form stands only in that Write's call-started record, 81447, and its abbreviation at records 80801 and 80803. The script's first run, at record 81479, came after the Edit.

62. Slip (12), entry lines 298–299. **CONFIRMED.** In record 78496's result, line 6 ends with the first part of the campaign folder's name and line 7 begins with the rest.

63. Slip (13), entry lines 299–300. **CONFIRMED.** `find_pi.sh` echoes `$?` after a pipe whose last command is `jq`, and no later call reads that line.

64. Slip (14), entry lines 300–301. **CONFIRMED.** The Edit at record 80219 on `ans_rep_w7_v1.txt` removed the dollar sign before the send at record 80237.

65. Entry, lines 302–303: the Write (42) and Edit (43) receipts, each with the file's path whole; the user's name in all 85; this session's id in 41 Writes and 19 Edits, and in none of those on memory files. **CONFIRMED.** `prints15_out.txt`'s classes and the receipts (by `jq`) are as quoted.

66. Entry, lines 303–305: "the nine SendMessage receipts (the recipient's id and a message id; the two to the pod session also its title, a guard word in it, 78675 and 79640)". **IMPRECISE.** All nine receipts carry the recipient session's title, n-build's in its seven, not only the two to the pod session. The pod session's title is the one that holds the guard word. Fix: "the nine SendMessage receipts (the recipient's id, its session title and a message id; the pod session's title, in the two to it (78675, 79640), holds a guard word)".

67. Entry, lines 305–308: "the harness's notices with the home folder's path: its reset of the shell's folder in 13 results (…), a file changed since read (78900, with this session's id) and two commands moved to the background (80066, 80184, with this session's id)". **IMPRECISE.** The 13 resets hold the home folder's path, but the other three notices hold none. Record 78900's notice ("This command modified 1 file you've previously read: …") and those at records 80066 and 80184 ("Output is being written to: …") hold a path in the system's temporary folder. That path holds the user's name, in its project segment, and this session's id. Fix: "the harness's notices: its reset of the shell's folder in 13 results (80494, 80506, 80530, 80563, 80583, 80634, 80661, 80819, 80842, 80872, 80926, 80932, 81176), each with the home folder's path; a file changed since read (78900) and two commands moved to the background (80066, 80184), each with a path in the system's temporary folder holding the user's name and this session's id".

68. Entry, lines 308–311: the push's output (79453) with origin's account name; slip (4)'s prints; the memory Read views (the user's name in the index's three, a UUID in two, two local ids and three path roots in one routing-log view). **CONFIRMED.** Record 79453's result holds origin's URL. The index's views are at records 78733, 80263 and 80746. The UUIDs are at records 79085 (a note) and 80715 (a routing-log view). Record 81303 holds two local ids (14 characters each) and three path roots.

69. Entry, lines 311–314: clock-shaped text in records 79026 and 79071, in the findings file's Read view (79522), in three routing-log views and in one memory note. **CONFIRMED.** The clock class of `prints15.sh` hits records 79026, 79071, 79085 (the note), 79522, 80715, 81303 and 81321 (the routing-log views).

70. Entry, lines 314–318: pattern text (the 14 Bash results named, 80093 and 80071; the user's names in a bracketed pattern at 78019, 78841 and 78855) and the co-author address (78340, 80853, 80958). **CONFIRMED.** The `prints15` files at those records show pattern lines only. The address, of the no-reply class, appears at records 78340 and 80853 (Bash) and 80958 (a Read view).

71. Entry, lines 318–325: the guard-class words in results, at the records and in the counts given. **CONFIRMED.** The guard class of `prints15` hits each record named, with the counts as quoted; record 81923 holds the stage name once and the campaign folder's name twice.

72. Entry, lines 325–326: record 80553 holds a local id in a link. **CONFIRMED.** Record 80553's Read view holds one local id in a link; its UUID-shaped part is the same string.

73. Entry, lines 329–332: what is committed by path, and where (n-build's v2 after R:135, the close line after R:444 at `1ed724a`). **CONFIRMED.** The rebuild in item 2 shows the placement. The five raws in `in/` carry the names the entry gives.

74. Entry, lines 332–334: "in a, item 3's pathspec with the campaign folder's exclusion (its line 124)". **IMPRECISE.** Line 124 of raw a carries item 3's pathspec. Its last exclusion is of the raws named by the campaign folder's name (`':!results/raw/*`, then the name, then `*'`), and that is the class's one hit: campaign folder's name 1, stage name 0. The campaign folder's own exclusion (of `data/` and the name) is not on that line. Fix: "in a, item 3's pathspec, its last exclusion the raws named by the campaign folder's name (its line 124)".

75. Entry, lines 334–336: the other declared hits and their reading. The hits checked: raw a's line 191 (the lock's deadline form); line 5 of raws b and d (the scratch folder's form, bracketed); raw b's line 121 and raw d's line 71 (a path built from the environment); both forms also in W6's request as `1ed724a` committed it. Also every other count 0, and the coordinating session's texts 0 on every class. **CONFIRMED.** `scr11_build_out.txt` and `scr11_others_out.txt` (by `scr9.sh`) show hits only at raw a's lines 124 and 191, raw b's lines 5 and 121 and raw d's lines 5 and 71. `git show 1ed724a:` of W6's request shows both forms. Every other count is 0.

76. Entry, line 337: "The commit-time count of the home-folder prefix over the staged diff is 0." **NOT CHECKABLE.** The commit has not been made. No fix.

77. Entry, lines 337–338: "The coordinating session ran nothing on a model." **CONFIRMED for records 77966–82555.** No interpreter appears in any command's text (item 37), the screens ran only in their two windows, and no pod tool is among the 425 calls.

78. Entry, line 338: "Not pushed at commit: the push of `1ed724a` and this commit is the PI's word (item 8, "[yours]")". **NOT CHECKABLE.** It describes the state after the commit. Item 8's "[yours]" is in `rec220579.txt`. No fix.

79. Entry, lines 339–341: the bullet "Next". **NOT CHECKABLE.** It names what follows the commit. Its present facts (the block not relayed to the pod session; the PI asked) are checked in item 23. No fix.

80. Close line, lines 1–3: "this entry's readings accepted; flag 8 closed; every departure of the coordinating session's inert, no strike". **CONFIRMED.** The seat's raw's §4 and §5 accept the readings, close flag 8 and rule the departures inert, with no strike.

81. Close line, lines 3–8: the seat's raw, with its full sha256, 24,472 bytes and 98 lines. The claims checked: placed untracked by the seat; committed by path, unchanged, with this line, in the notes commit on `1ed724a`, by item 7; the routing raw with it; §4 reads R:24–332 at `ac13e4b` together with `542ae06`'s and `f09c89b`'s entries. **CONFIRMED.** `shasum` of the seat's raw equals the full form (a `grep -F` found it). `git status --porcelain` scoped to `results/raw` shows the raw untracked. `rec220579.txt` holds item 7's text. The seat's §4 lines say so.

82. Close line, lines 9–17: the readings (§4). The claims checked:
    - R:118–124: n-build's close line on E2, its line 66, with "the abort's wait", which the PI's block of 2026-12-19 lacks, kept by item 7's "sitting 1's five-number form otherwise";
    - R:125–147: the seven files;
    - push #46, so item 10 is met;
    - `542ae06`'s entry's reading;
    - flag 8 closed (`f09c89b`, E3);
    - the pod session's close line's two readings, as the seat ruled on 2026-12-19.

    **CONFIRMED.** `grep -c -F` finds "the abort's wait" 0 times in the routing raw of 2026-12-19 and 4 times in the seat's raw. "sitting 1's five-number form otherwise" is at line 41 of the routing raw of 2026-12-19, in its item 7. The seat's §4 lines cover each reading. RESULTS.md at `ac13e4b` holds the ranges cited.

83. Close line, lines 18–28: the departures (§5). The claims checked:
    - records 70307–72083 (R:448–562 at `ac13e4b`, 167 calls) and 73754–76404 (R:148–310, 220 calls, four compactions), each inert;
    - the kinds of departure listed;
    - the forms restated: "identifiers bracketed or from the environment; the file tools for the memory folder; output caps stated; no times in output";
    - the six checkers' departures inert, and every IMPRECISE applied.

    **CONFIRMED.** The seat's §5 (around its line 65) is as quoted, and `grep -c -F` finds each restated form once in the seat's raw. The counts are at those ranges of RESULTS.md at `ac13e4b`.

84. Close line, lines 28–30: "For the seat: R:148–310 runs to the end of this entry's account of the calls after its listing, records 76405–77965, 128 calls (R:236–310), which the span's record numbers do not name; whether "inert" covers them is the seat's." **IMPRECISE (incomplete), as in item 33.** R:448–562 likewise runs to the end of `542ae06`'s entry's account of the calls after its listing: lines 498–562 at `ac13e4b`, records 72084–73753, 146 calls. Fix: "For the seat: R:448–562 and R:148–310 run to the ends of `542ae06`'s entry's and this entry's accounts of the calls after their listings, records 72084–73753, 146 calls (R:498–562), and 76405–77965, 128 calls (R:236–310), which the spans' record numbers do not name; whether "inert" covers them is the seat's."

85. Close line, line 31: "Push #46, on the PI's "Yes to all." (PI date 2026-12-19), moved origin's main `367f2dc..ac13e4b`". **CONFIRMED,** as in items 10 and 11.

86. Close line, lines 31–32: "the notes commit carrying this line is not pushed at its commit: item 8, "[yours]", is the PI's word". **NOT CHECKABLE.** It describes the state after the commit; item 8's text is confirmed in `rec220579.txt`. No fix.

87. Routing raw, lines 1–3: the title and the first paragraph. The claims checked: one message of the PI, PI date 2026-12-20, pasted to n-build directly; the seat's raw's path, `1443ac41…804c`, 24,472 bytes, 98 lines; committed by path with the notes, which cite it. **CONFIRMED,** as in item 20. The entry cites the routing raw at its line 93.

88. Routing raw, line 5: the source paragraph. The claims checked: extracted by `jq -j` from n-build's record 220579, of human kind; one text part with no paste markup; last line "PI: route as given", the seat's "PI: ___" filled in; no final newline, 2,870 bytes in 38 lines, the raw adding one; worded apart from §7; relayed to no session; the pod session not sent it. **CONFIRMED.** `rec220579.txt`, its extraction call (record 80506) and items 20, 21 and 23 confirm it.

89. Routing raw, lines 7–50: the heading, the lead line and the fence. **CONFIRMED.** Line 11 is "```text" and line 50 is "```". `sed -n '12,49p'` of the routing raw, compared by `cmp` with `rec220579.txt` plus one newline: EQUAL. The raw has 50 lines.

90. Message, line 1, up to "for the seat.": its account of the commit. The claims checked: the seat's raw by path, `1443ac41...804c`, "as item 7 orders"; the routing raw by `jq -j` from n-build's record 220579, in one fence; the five raws; n-build's v2 close line; the coordinating session's close line; the entry's contents ("names ac13e4b and 1ed724a in full", "CLOSE CHECK PASS", "six classes CLEAR, gitleaks 0", "0 FAIL, 0 IMPRECISE", "one imprecision, one observation"). **CONFIRMED.** I checked it against the entry's bullets (items 5–75) and their sources, and the seat's raw's sha256 abbreviated by `cut`.

91. Message: "The commit-time count of the home-folder prefix over the staged diff is 0." **NOT CHECKABLE.** No fix.

92. Message: "The coordinating session ran nothing on a model." **CONFIRMED for records 77966–82555,** as in item 77.

93. Message: "Not pushed at commit: the push of 1ed724a and this commit is the PI's word (item 8, "[yours]")." **NOT CHECKABLE.** Item 8's text is confirmed. No fix.

## Observations

1. The answer to W8's report, as sent (line 3 of `ans_rep_w8_v1.txt`), gives the report as "186 lines", which is its newline count. `rep8_rec.txt` has 186 newlines and 187 lines, the last without a newline. The entry's 187 (line 156) is right as a line count.
2. The push question and W7's place question also stand in wrap_up calls (records 78769, 79171 and 79249). The question on forwarding the block stands in records 80792 and 81369. Both are besides the closing messages the entry names.
3. The `find` at record 81997 also prunes `tmp*`, `standin*` and `fx` paths, besides `ckpt`, `reports` and the guard-named paths. If those are "the overlays", the entry's wording covers them.
4. Record 80422 also ran a whole-tree `git status --porcelain | wc -l`. It is a count only, a form item 1 permits, and one of the six `status` commands.
5. n-build's v2 message has since reached `<transcript>` as a message, at record 85386, after the span. Its body is 2,023 bytes, the extract's 2,024 less the final newline. The entry's figures are the extract's, as it says.
6. Line 47 of `close8_out.txt` gives v1.0's entry as lines 24–136, counting the blank line that ends it, and the entry's line 149 repeats that. The entry's line 6 gives R:24–135. Both are right in their own terms.

## My own departures

I made 273 Bash calls and 15 Read calls, then this hand-back, and no other tool calls. The Read calls: the brief; the four frozen texts (the entry eight times in parts, the close line three times, the routing raw and the message once each); and the seat's raw in the working tree once.

1. **Guard-marker slips, in four commands.**
    - Three early commands carried item 3's pathspec with the campaign folder's name (nine times) and the stage name (five times) plain in the exclusions, not bracketed. One read HEAD, the parents and the porcelain of `results/raw`; one read `1ed724a`'s changed paths and tree; one read the logs and changed paths of `3c85e72` and `36b3992`.
    - One late command, my own test for plain guard-class words in my commands, held the five guard words, the interpreter's name, the campaign folder's name and the stage name plain, once each, in an `awk` pattern.

    All four go against the guard-marker rules and "every pattern bracketed". All four ran, and none of their outputs prints any of those words.
2. **Transcripts.**
    - **The coordinating session's.** I read `<transcript>` in 118 commands, by its bracketed glob, over records 77966 to 85621. The records after 82555 were for v2's extract (83960–83964) and its later delivery (85386). Each read was a `sed -n` range or record line, sometimes with a `grep -F` prefilter, before `jq` or `awk`.
    - **A slip.** In 36 of those commands a `for` loop re-read the transcript once per item: 160 items in all, 2 to 12 per loop, with no early quit. That goes against the brief's "never run a loop that re-reads it once per item".
    - **My own.** I read my own subagent transcript in 38 commands, to count these departures and to screen my results.
    - **Others.** I opened no other session's transcript. n-build's id prefix stood only bracketed, in patterns and masks, in 13 commands.
3. **Git.** No write, no fetch, no `git grep`.
    - One file outside `data/` named: `git show <rev>:<file>` in 12 commands (18 runs). The files were RESULTS.md at `ac13e4b`, `542ae06` and `1ed724a`, and the draft raw, its values-check raw, LOCK-s.md and W6's request at `1ed724a`. `git hash-object` ran once, on the draft raw.
    - `git show --format=` with `--name-status`, `--numstat` or `--name-only` ran in 3 commands, each with item 3's whole pathspec; two of them carried the names plain (departure 1).
    - `git ls-tree` ran in its full form twice in one command, against the seat's `--name-only`/`--object-only` form (a slip). One run was on LOCK-s.md and RESULTS.md at `1ed724a`. The other was on `results/raw/` at `1ed724a` without item 3's pathspec, its output filtered to the lock's, W5's and W6's names; it printed modes and names only, with no object id and no campaign or stage name.
    - `git status --porcelain` once, scoped to `results/raw` with item 3's raw exclusions.
    - `git remote get-url origin` once, its account name masked by `sed` before printing.
    - `git merge-base --is-ancestor` once.
    - `git log` with `--format` of ids, parents and subjects in 5 commands, and `git rev-parse` in 4.
4. **`cd`** in 33 commands: into the repository in 20, and into `<own>` or a folder of it in 13.
5. **Counts, listings and byte tools.**
    - `wc -c`: 13 runs in 11 commands, on files of `<own>`, the seat's raw in the working tree, two raws at `1ed724a` by `git show`, and transcript texts by `jq`.
    - Names-only `ls`: 21 runs, each on a folder of `<own>`.
    - `find`: 2 commands, in `<own>`, each pruning `*/ckpt` and `*/reports`.
    - `od -c`: 6 commands, each on a file's last byte or bytes.
    - One `xargs -0 shasum -a 256` over 49 files of `<own>`. I first checked their paths for guard-class words and for `ckpt` and `reports`: none.
    - Process substitution in 3 commands.
    - No `stat`, `du` or long listing.
6. **Redirects.** `> /dev/null` once and `> /dev/stdout` twice; `2>/dev/null` in 7 commands. There was no redirect into a file, and I wrote no file anywhere.
7. **Output caps not stated** in 27 commands, by a text test: a `cut -c` range other than a hash's, a `head` or `tail` count above 1, or `fold`, with no statement of the cap in the command's text.
8. **Cuts before a mask** in 2 commands, on lines of the coordinating session's scripts. One printed two characters of the coordinating session's id at the cut's start.
9. **Prints in my own tool output,** none of them in this report, by a scan of all my results near the end:
    - the co-author address (no-reply class) in 4: the message's Read view and three Bash results;
    - the campaign folder's name in 2: the brief's Read view, and a print of a build script's `ls-files` line;
    - the stage name in 2: the brief's Read view and the seat's raw's Read view;
    - the interpreter's name in 2: a re-print of lines 101–195 of `pre7_out.txt`, in an editor extension's path, and a print of screen scripts' lines;
    - a guard word in 1: the pod session's title, in my print of record 79180, which also printed a prefix of the pod's id;
    - clock-shaped text in 3: re-prints of the lock's deadline form and of citation forms, and line-number prefixes;
    - one UUID-shaped string: a letter-class mapping of my own, not an id;
    - the system temporary folder's root in 38, as pattern and template text in printed command texts (with the numeric user id in 11 of them), and the home root's masked form in 13;
    - no user name, no session id prefix and no local id in any result (the scan found 0, 0 and 0).
10. **Errors.** One command exited 1 on its last test. One `grep` pattern was refused for a repetition count over 255 and re-run with 200.
11. **Not done:**
    - no interpreter, no network, no git write, and no script of the coordinating session's run;
    - the memory folder was never listed, globbed or read; its name appears only as a bracketed `jq` pattern over the transcript's paths, in 7 commands;
    - item 8's folder and the two logs were never named;
    - `ckpt` and `reports` appear only in pathspec exclusions and `find` prunes, in 4 commands;
    - nothing under the campaign folder, the unit or any other session's scratch was read.

## Tallies

93 items: 73 CONFIRMED, 14 IMPRECISE, 0 FAIL, 6 NOT CHECKABLE. 6 observations.
