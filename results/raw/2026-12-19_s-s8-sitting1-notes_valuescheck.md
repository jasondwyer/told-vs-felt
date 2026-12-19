# Values-check: the coordinating session's notes on s step 8's sitting 1 and the windows around it

2026-12-19. Code (the coordinating session). The blind values-check of its notes on s step 8's sitting 1 on n's box
and on the windows around it, from `979b258`'s commit to `9b15b52`'s (PI dates 2026-12-13 to 2026-12-19), as
returned, with every disposition.

**What was checked.** One blind pass by a subagent, over these drafts:
- the entry's draft (sha256 `027efbd1…e135`, 278 lines);
- the coordinating session's close line on `979b258`'s entry (`46f195d0…3d67`, 13 lines);
- the raw of the PI's words (`f6d71342…4721`, 47 lines);
- the commit message's draft (`3b8ada4d…bc71`, 3 lines);
- the six files of the pod session's to be committed byte for byte, for what the entry says of them: its first start
  report (`f89f5260…e85a`, 53 lines), its tries ask (`13385dbe…426c`, 109 lines), its second start report
  (`9d80d9e1…441a`, 44 lines), its re-touch lines of 2026-12-15 (`297f9e95…0da8`) and 2026-12-17 (`6ad85b96…0f94`),
  one line each, and its hand-over note (`7c01bc46…693b`, 35 lines);
- their placement in a draft of the new `RESULTS.md` on `9b15b52` (`b9971006…8c07`, 50,692 lines).

No window was open on the laptop during the pass: n-build's W5 had closed, its report checked, and n-build held, the
push of its write-up waiting for the PI's word; the pod session held, its pod stopped since 2026-12-18.
The coordinating session's own calls between the `Agent` call (its transcript's record 68243) and the hand-back's
delivery (record 69045) were 44, in records 68249 to 68817: 38 `Bash` commands, one `Write` and one `Edit` (this
raw's head), one tool load, one `SendMessage` (its answer to n-build's reply on W5's report check, in the entry) and
two wrap-ups. They wrote this commit's stage, gate, verify, screen and pre-push scripts and this raw's head in its
scratch, copied its three listing scripts for the after-span, read its last commit's scripts and its screen tools as
models, dry-ran the pre-push script's digest test on n's id manifest against W5's redacted gitleaks report, checked
the prompt against the transcript, and answered n-build's reply after reading two records of n-build's transcript;
they ran no interpreter and no git write. Their departures (the interpreter's name in the here-document that wrote
the screen script; the earlier pods' addresses and ports printed from the screen tool's own table; `git ls-tree`
without item 3's exclusions; `git show` of n's id manifest and of RESULTS.md at `979b258`; a glob error that printed
a scratch path) are in the entry's account of the calls after record 67166, with the rest.

**The checker's brief** was a file in the coordinating session's scratch folder (sha256 `2d0bf9c8…2dae`, 107 lines),
named by its path in the `Agent` call's prompt (`74e6ad9a…075d`, 9 lines, equal by `cmp` to the call's input as the
transcript records it, its record 68243, with the file's last newline added), with its main bars restated; the
manifest the prompt named lists the eleven frozen copies. The subagent read the brief whole first, then confirmed the
eleven copies' sha256s by `shasum -c` over the manifest, in its first command. Neither the prompt nor the brief is
committed: the prompt names the brief's path in full, and the brief names a session id's prefix, bracketed. The brief:
- named the texts and their placement (the entry after line 23 of HEAD's RESULTS.md, the close line after line 950,
  the last text line of `979b258`'s entry), the six files of the pod session's, to be checked as the files the entry
  says they are and not as claims, and what the commit is to carry; and told the checker that the entry's
  values-check line, the message's, the record number in the message and the entry's account of the calls after
  record 67166 come after its check;
- named the sources: the repository at `9b15b52` (RESULTS.md's entries E2, E1 and `979b258`'s; the raws `9b15b52`
  committed, among them the pod session's four records, n-build's values-check raw and W4's windows raw; the seat's
  raws of 2026-12-11 and 2026-12-12, with the three lines the entry cites; and the list of record v2); the PI's five
  records in the coordinating session's transcript since record 55043, with their extraction and the questions of its
  wrap-up calls, the hourly price in some never to be printed; the relays and the other sessions' messages, with the
  coordinating session's copies; its checks, by window, as tool calls and as files in its scratch; the commit,
  verify, screen and pre-push of `979b258`; the build, with its table of hash abbreviations, whose `pod` and `nbuild`
  rows stand for files in other sessions' scratch, to be checked through the coordinating session's own tool calls
  and the senders' messages, the files never opened; the listing of its own tool calls from record 55043 through
  67166, with its table of command texts, unmasked, to be printed from only as a finding needs, and masked, its
  classes of command lines, and the screen of every result in that span; and the screen records the texts cite, to be
  counted and compared in the shell, no matched string printed;
- told the checker that the transcript's compaction summaries are not sources, that the persisted tool-output files
  are not to be opened, and that a record's UTC date may fall on the day before or after its PI date;
- named what to check, at least, by subject;
- quoted the list of record v2's items 1–5 verbatim, from `2026-11-10_list-of-record-v2_design-to-code_answers.md`
  (its lines 18–22);
- allowed the text class (`awk`, `sed`, `grep` and `jq`) and `shasum`, the text class over the transcript only after
  a prefilter, and barred any other interpreter, the lab's by its description; barred any write and any redirect into
  a file, any network, and an interpreter's name written plain in a command; identifiers typed plain, and patterns
  unbracketed, in scans too; a whole-tree `git status` and any content search over the tree; anything under
  `data/*/ckpt`, `data/*/reports` or the campaign folder, and the Q-F3 raws; the memory folder, other sessions'
  folders and transcripts, and the side-session notes folder; guard words in any command text, and any path holding a
  guard word as an argument; the campaign folder's plain name anywhere but in a pathspec; time-ordered and long
  listings, `stat`, `du` and sizes but on one named file of the scratch where a claim needs it, as a departure, an
  unpruned `find`, and `git ls-tree` but with `--name-only` or `--object-only`; and any file named `gtime.log` or
  `gtime.err`, held unread for the seat (its flag 8);
- set item 3's pathspec, with the campaign folder's exclusion and the unit's stage-name exclusions written plain, on
  every git command over the tree or a range;
- barred from the report local paths, session ids, the user's name, any email address or email domain, any address or
  port, the volume's host name, clock times and money figures; and kept NOT CHECKABLE for claims that no tool can
  check before the commit.

**The report** is in §2, extracted verbatim by `jq -r` from the subagent's hand-back call, its last record in its own
transcript (the report came back through the harness's hand-back call, not as a text message), byte for byte, with
no mask: 353 lines (the message's 352 newlines, its last line ended by the newline `jq -r` adds; sha256
`c731ef01…8e71`).
- It is equal by `cmp` to the hand-back as the coordinating session's transcript records it, in each of its two
  copies there (the queued message and the record that delivered it, its records 69042 and 69045), with the
  harness's two-space indent stripped; the harness's frame surrounds it there.
- It names no local root, session id, user name, email address or domain, address or port, clock time, money figure,
  guard word or interpreter's name. Two of its lines quote shell text with four dollar signs, none a money figure:
  a `sed` range's end in its item 2 and three shell variables in its item 54. The build's screen passes those two
  exact strings, each whole, for its dollar-sign class; nothing else is passed. Its item 75 names the message's
  placeholder, which the head's placeholder check does not read. It names the pod's id twice, each inside a
  question it quotes (its items 7 and 34; the PI raw and the entry name the pod's id too). Its `<own>` and
  `<transcript>` are the coordinating session's scratch and its transcript.
- Its tool calls, by a count of distinct tool-use ids in its transcript: 244 `Bash`, 6 `Read` (the brief; the entry's
  draft twice; the close line's, the PI raw's and the message's drafts once each) and the hand-back. Its departures
  give roughly 200 commands over the transcript, not counted exactly, and name its Read-tool reads of the brief and
  of the entry's draft, not those of the other three drafts. Its transcript holds one compaction (its observation 6).
- Its commands, screened by the coordinating session after the pass: no redirect into a file (its `>` signs are
  `sed` replacement text, `awk` comparisons and `2>/dev/null`); `cp`, `mv`, `rm`, `mkdir` and `touch` only as words
  in `grep`, `awk` and `jq` patterns; no git write; no network call; none of the coordinating session's scripts run;
  no interpreter's name plain; and the campaign folder's name plain only in pathspec exclusions (two commands: item
  3's pathspec, and the two `results/raw` exclusions on a `git status` of `results/raw`).
- Its hash abbreviations, 71 distinct, are all the drafts' but one, the start record's (`6b5b2abf…f79c`, its item 27),
  which the coordinating session checked against the committed record by `shasum` and `cut`.

**Totals:** 75 items (52 CONFIRMED, 17 IMPRECISE, 5 FAIL, 1 NOT CHECKABLE) and 6 observations.

## 1. Dispositions

- **The five FAIL items,** applied, each recounted by the coordinating session first:
  - item 34, the stop's grant: record 63741, not 63737 (a thinking record), in the checker's words;
  - item 54, the long listing at 59067: the pod session's `s8b/close/`, with sizes and times, in the checker's words;
  - item 55, `stat`, `du` and `df`: 27 commands, in the checker's words;
  - item 60, the git forms, in the checker's words;
  - item 73, the PI raw's line 3: E2 has no dates rule; the clause reads as the checker gives it, and the raw is
    rebuilt from its template (its new sha256 in the entry).
- **The seventeen IMPRECISE items,** applied, each new figure recounted first; in the checker's words but where a
  change is named:
  - item 5, the PI raw's five messages, four beside the question each answers, in the entry and in the message;
  - item 15, main's hold at `979b258`, with one change on the coordinating session's recount: from its commit
    (record 55982, PI date 2026-12-13), which preceded the bundle window, through the bundle window, the push and the
    sitting;
  - item 17, the two messages of observations mid-window;
  - item 25, the stop's billing: no compute billed, the volume's storage billed as before;
  - item 31, item 8's folder in the chain record and in the coordinating session's check;
  - item 41, the six NOTE lines of the window's `checks` step, located for E2;
  - item 44, the screen of W5's commit, the message's one email-shaped string the co-author line;
  - item 48, n-build's `step4b` folders, with one addition on the coordinating session's recount: n-build's
    question, its turn report (record 62214), before the answer (62291);
  - item 52, item 8's folder's path in argv, with additions on the coordinating session's recount: both existence
    tests printed the folder absent, 56953 also held the parent folder's name in a `grep` pattern, and the folder
    itself was never listed, read or touched; and slip (14), its three screens named by kind (a script's, 63509, and
    two of message files);
  - item 53, the 18 commands with a `local_` id, with one change on the coordinating session's recount: 60973 holds
    three case labels in one command, where the checker gives one case label;
  - item 56, 41 `find`s, with `grep` set as code;
  - item 58, the app's own folder, probed once and read once; the note after it reads "the probe and the read did not
    wait";
  - item 59, the writes and removals;
  - item 62, the prints, with two changes on the coordinating session's recount: one of the 57 memory views also
    shows an unmasked root (its prints listing's own count), and the sentence on the ten unmasked calls names 62115's
    print of the per-user temp folder's path, where the replacement left "counts, a word or nothing in the rest";
  - item 63, 34 reads by explicit path and 12 commands naming the folder in a pattern or case label alone;
  - item 68, slip (6), with one addition from W1d's close note (59500, its item 8): W1b's two records, before the
    term existed (50805 and 50946);
  - item 69, slip (11): twice, at 61039 and 62908.
- **The NOT CHECKABLE item,** 71, the commit's own lines and the push, is met by the gate, the verify, the screen, the
  pre-push check and the push question.
- **The observations:** 1 is applied as slip (21), each first run and its re-run recounted; 2 is applied ("comes to
  the coordinating session as a block for the PI", as relay 64706's item 3 has it); 3 is applied, the comma placed as
  the checker gives it; 4 is applied, 62268's exclusions recounted (its two overlay folders, and paths named with a
  guard word or the interpreter's name); 5 is met by item 62's replacement; 6 is noted (the checker's compaction, its
  transcript's record 521).
- **Written after the pass and checked by the coordinating session alone:** the W5 bullet's last two sentences
  (n-build's reply of record 68669, the coordinating session's recount of its own report check, which withdrew its
  first imprecision, and the answer of record 68780); the entry's account of the calls after record 67166; the
  entry's values-check line and the message's; and this raw's head. The report's two dollar-sign strings are passed
  by the build's screen, each whole (above).

## 2. The report, as returned

BLIND VALUES-CHECK REPORT: notes on s step 8's sitting 1 (the frozen texts in `<own>`/s2026-12-19/notes8/vc8/)

Items

1. Frozen copies against `checked_manifest.txt`. CONFIRMED. Ran `shasum -a 256 -c checked_manifest.txt` from the vc8 folder: 11 of 11 OK, exit 0. No mismatch.

2. checked_RESULTS_draft.md is HEAD's RESULTS.md with the entry placed after line 23 and the close line after line 950. CONFIRMED. `{ sed -n '1,23p'; entry; sed -n '24,950p'; close; sed -n '951,$p'; } | cmp -` returned 0. Line counts add up: 50,401 + 278 + 13 = 50,692. HEAD's blob equals the working file (955259aa…). Line 950 is the last text line of 979b258's entry. The entry ends with a blank line; the close line does not. Only entry line 25, a link line, runs past 118 characters; the close line has none.

3. Identity of the PI-words raw and the six pod-session files (entry 11–12, 104–115, 141–149). CONFIRMED. By shasum and line count:
   - f6d71342…4721 (47 lines)
   - f89f5260…e85a (53)
   - 13385dbe…426c (109)
   - 9d80d9e1…441a (44)
   - 297f9e95…0da8 (1)
   - 6ad85b96…0f94 (1)
   - 7c01bc46…693b (35)
   Each matches the entry, E2 (HEAD RESULTS 310–314), the hand-over note at record 64214 (body+newline is cmp-equal to the frozen note), and the coordinating session's check at 64234.

4. Entry 1–9: "(PI dates 2026-12-13 to 2026-12-19)" and "E2 and E1, the two entries below this one (at `9b15b52`)". CONFIRMED. Record dates by local strftime: 55982 is 2026-12-13 and 66867 is 2026-12-19. At HEAD, E2 is lines 24–359 and E1 is 360–595.

5. Entry 11–14: "five messages, each extracted by `jq` and reproduced byte for byte, each beside the question it answers as the coordinating session put it in the app's next-step box". The commit message has the same phrase: "reproduced byte for byte beside the question it answers (…, a question, …)". IMPRECISE.
   - Byte for byte holds: the five human-origin records are 61427, 62450, 63574, 63812 and 64584. Bytes and sha256s match, and each fence is cmp-equal to its record's text plus a newline.
   - But message 4 answers no question. The raw itself says "No question of the coordinating session's precedes it", and there is no ask between 63574 and 63812.
   - Replacement (entry): "five messages, each extracted by `jq` and reproduced byte for byte, four of them beside the question each answers as the coordinating session put it in the app's next-step box (message 4, the PI's own question, answers none; the hourly price one question named is elided)".
   - Replacement (message): "each extracted by jq and reproduced byte for byte, four beside the question each answers (the start and the push, the start's tries, the stop, and the rule on later sittings' stops, "Yes, auto-stop the pod after a clean copy-back. Put it on record") and one a question of the PI's own".

6. Entry 13–14: "(the hourly price one question named is elided)". CONFIRMED. The asks at 61116 and 61357 hold the price; the raw shows "…".

7. Entry 14–20: message 1's three questions; message 2's tries question; "it named no stop time, so the tries' grant set none"; message 3 answered "Stop pod emw1e4embiwe9b now?". CONFIRMED. The span has 58 wrap-up calls, 12 of them with asks (56163 … 63886). Every quoted question and button was found by grep -F. The grant at 62548 sets no stop time.

8. Entry 21–23: message 4 "asked why its word was needed for the stop and whether anything waited on the seat"; message 5. CONFIRMED. Checked against the 82-byte and 64-byte texts.

9. Entry 24–35: the answer to message 4. CONFIRMED.
   - The seat raw of 2026-12-11, line 42, matches the quote verbatim.
   - Request v1 line 143 has call 23 "on the PI's word"; line 203 has the early-end clause verbatim.
   - The sitting grant (62881) carries EARLY_END_STOP.
   - 63838 printed "From my first stop question to the PI's yes: 23.0 h".
   - The seat raws of 2026-12-12 match at line 60 (the BUILD's read) and line 71 (the kit's read).
   - The chat text is at 63890.

10. Entry 36–39: the PI's quote; "saved it as a feedback note in its memory"; relays 64706 (29b5c0c0…f8c0, 1,645 bytes) and 64707 (db82ae72…51d2, 1,114 bytes, "For the campaign sitting's plan"). CONFIRMED. The Write at 64646 created the auto-stop note with `type: feedback`. The SendMessage hashes (jq -j) and byte counts match.

11. Entry 39–45: how the rule binds. CONFIRMED against 64706 items 1–5. See Observation 2 on the routing.

12. Entry 45–47: the "LOGGED" reply (64757) was checked by tool. CONFIRMED. 64767 printed: "lines with the PI's words whole 1"; "Runpod calls: 0"; "Bash commands naming ssh, scp, rsync, bx or runpodctl: 0". 64784 printed: "repo: HEAD 979b258; staged 0; tracked changes 0".

13. Entry 48–51: the two commits in full, and the one parent. CONFIRMED.
   - `git log -1 --format='%H %P'` gives 9b15b524… with parent 979b2585…; 979b258's parent is 8c68829….
   - 9b15b52 holds 67 paths (RESULTS.md and 66 raws).

14. Entry 52–55: push #44. CONFIRMED.
   - 56022 and 61636 each printed "PREPUSH PASS", exit 0.
   - The start grant (61701) came before the push (61710).
   - The push exited 0 with "3c85e72..979b258 979b258… -> main", and ls-remote read 979b258.
   - 61743 is e5dc98fe…2ac4.

15. Entry 55–56: "Main was then held at `979b258` through the bundle and the sitting, until W5." IMPRECISE. The bundle window (PI date 2026-12-13, records 60389–60815) came before the push (2026-12-15, 61710), so "then … through the bundle" has the order wrong.
   - Replacement: "Main stayed at `979b258` from the bundle window (PI date 2026-12-13) through the push and the sitting, until W5."

16. Entry 57–62: W1b's relay, request, precheck, grant and correction. CONFIRMED.
   - Relay 56854 is cb101e02…5107; the request is 405edcfe…766b, 561 lines.
   - The precheck printed s8b/ absent.
   - Grant 57010 is 62f14bfb…1463; the correction 57144 is d04509c2…8af4.
   - The figures: 61,235,770 by hand against awk's 61,236,019.481. The request's line 346 reads "about 61,236,000 ms (17.0 h)".

17. Entry 62–66: "Two observations went to the pod session mid-window. The first (record 57426…): the abort's PID test admitted 1 … The second (record 57728…) asked that the end notice's check cover its timers." IMPRECISE.
   - 57426 holds two numbered observations: "1. r11, read: inert as I class it." and "2. … abort_s8_v1.sh's PID test … admits 1".
   - 57728 says the coordinating session itself will check at the end notice that nothing of W1b's still runs, timers included. It adds that "A timer whose run ends first should end with it, or be stopped by its own task id, before the notice".
   - Replacement: "Two messages of observations went to the pod session mid-window. The first (record 57426, ea75211a…4638) held two: r11's read, inert as the coordinating session classed it; and the abort's PID test admitted 1, so on the box `kill -TERM -- -1` would signal every process in the container but init and the caller. The pod session made the abort refuse 1, with a new static check, S13, that asserts it; the change goes to the seat in its W1b report. The second (record 57728, 8dae9409…da00), on the cap timers: the coordinating session's check at the end notice would cover them, and a timer whose run ended first should end with it or be stopped by its own task id before the notice."

18. Entry 66–70: W1b's end and close. CONFIRMED. It ended exit 1 at step 7 (the redirect into test/mut/), with 231 of 231 at step 6. The report is 036be95c…9e66, 89 lines. Close note 58024 is 64db5403…61ec. 31 of 31 files checked. The caps were set in the pod session's thinking.

19. Entry 71–75: W1c. CONFIRMED.
   - Request 7b7793f3…45bc. Grant 58204 is 17167517…5314, with visible caps of 3 h and 2 h.
   - It ended "exit killed".
   - 232 mutants: 230 killed and 2 named.
   - The seal is b862c0ec…c1b1, 31 lines.
   - The walk reached 908,218 of 1,179,634 files.
   - Report 4ba45a97…4e67; close note 58595 is cac7d60d…9576.

20. Entry 76–81: W1d. CONFIRMED.
   - Request 074a84dc…58ba; grant 58899 is 819653b8…738d.
   - The walk covered 1,179,651 files in 11,417 s, then the grep phase ran 3,047 s, and the sweep never ran.
   - Report 09eea9d7…d54e; close note 59500 is a11cf489…167a.
   - The close note says UNEXPLAINED, gives about 400 files per 104 s, and asks for a W1e that does not depend on the cause.

21. Entry 82–87: W1e. CONFIRMED.
   - Request 758ad228…038b, 289 lines; grant 59832 is 1f0b15a8…3bef, with the two terms.
   - It ended exit 0: the count took 134 s over 1,179,661 files, and the sweep took 26 s with its seven patterns at 0.
   - Seal f974e445…aa83; report b9a7a7cf…88fc; close note 60204 is d4fade4a…3d9f, "complete".

22. Entry 88–94: the bundle window. CONFIRMED.
   - Request b5e386c3…0dfe, 162 lines. The range has 36 commits and no merges, with Q-F3's unit files under the seat's line.
   - Grant 60389 is f28a51c7…1ebd.
   - The bundle is 1cc4e10d…c83c, 12,158,246 bytes, with one head, 979b258; the chain record says the same.
   - Report f98306ba…d352; close note 60815 is b47b9fe5…c66f.

23. Entry 95–100: the start ask and the sitting's request. CONFIRMED.
   - 60889 is 6a5c8d9f…26fd, 112 lines; 61076 is 0f867871…f317.
   - 61134 is b104e3cd…bbca, 274 lines, with its table 830b64c1…60b0 at 37 OK.
   - The line-156 finding: lines 1-5, 7-12 and 16. The chain record's §10 declares it, with no v2.
   - 61316 is 75030a92…ab49.

24. Entry 100–102: the re-check, the start grant, and the refusal text. CONFIRMED. 61701 is 04abd695…d0fd: call 0, then S2 to S6 with S2b. The refusal text matches the report v1 raw, line 17.

25. Entry 102–103: "one get-pod after read EXITED, so nothing billed". IMPRECISE. Report v1 lines 23–24 say: "its compute is not billing; the volume's storage bills as before."
   - Replacement: "one get-pod after it read EXITED, so no compute billed (the volume's storage billed as before); no retry."

26. Entry 103–112: report v1, the answer, the tries ask v2, its answer, and the tries' grant. CONFIRMED.
   - 62005 is 0d018e33…e328.
   - The v2 contents check out: S2, S2b, S3; the refusal text; a 1,800 s sleep under caffeinate -is; at most 48 tries in 24 h.
   - 62150 is 74326c92…f66a; 62548 is 3ab4f951…f48b.

27. Entry 112–116: try 1, the checks, report v2, and the gpu block. CONFIRMED.
   - 62779 printed the start record (6b5b2abf…f79c, 72 lines), the tries log (017a91bd…629e, 7 lines) and report v2 (9d80d9e1…441a, 44 lines), each with address 0 and port 0.
   - The 287/18 against 251/16 observation is noted in 62881, with the restart test as its gate.

28. Entry 117–118: the sitting's grant. CONFIRMED. 62881 is bfc8bb08…d5a2, 3,518 bytes. It quotes messages 1 and 2 and says re-touches run "between calls only, never while call 14's end-wait runs".

29. Entry 119–121: the restart test check. CONFIRMED. 63066 printed the record at 132 lines, 63e3d27e…4dc3. The record's line 118 has ED25519, "Recorded, not a gate". 63115 printed "cmp EQUAL" against the committed H100 artifact (blob ba65a86). See Observation 1.

30. Entry 121–122: the launch and call 14's end. CONFIRMED.
   - launch_out reads "LAUNCHED: PID 1002" and "LAUNCH OK".
   - 63204 found the four set files' sha256s in request v1, each abbreviated once.
   - 63272 printed "check 4: GONE (545 s)".

31. Entry 122–123: "the chain record (call 22; b4f3edb8…4ddf): every stage PASS, 24 files copied back, item 8's folder never named or touched". IMPRECISE.
   - Every stage PASS holds, and so do the 24 files (63413's plan: "24 files (READ 19, SITE 5)").
   - But the chain record itself (HEAD raw, lines 63–67 and 128–130) says the pod session made item 8's folder new at call 18 and copied the BLIND 7 into it at call 19. Only after call 19 did no argv or pattern of its name it.
   - "Never named or touched" holds for the coordinating session's own check (63413: "The blind folder (item 8's) was never named or touched").
   - Replacement: "and the chain record (call 22; b4f3edb8…4ddf): every stage PASS, 24 files copied back, item 8's folder made new at call 18 and filled unopened at call 19, and named by no argv or pattern of the pod session's after call 19; the coordinating session's check neither named nor touched it."

32. Entry 124–126: the wrong "stopped early" reading and its correction. CONFIRMED. The reading is in 63301's text; the correction ("I was wrong to read the early end as a stop or an error") is in 63426's.

33. Entry 127–130: the stop ask, the gap, and putting the stop to the PI on 2026-12-17. CONFIRMED.
   - 63428 is 448822a5…656d.
   - The stop grant (63741) item 2 settles the gap and grants the section-2 read.
   - The asks were at 63411, 63475 and 63548, all dated 2026-12-17.

34. Entry 131: "the stop's grant (record 63737, e20806b5…4784; …)". FAIL. Record 63737 is an assistant thinking record. The SendMessage with e20806b5…4784 (2,978 bytes) is record 63741. The rest of the claim is CONFIRMED: 63741's text holds the question "Should the pod session stop pod emw1e4embiwe9b now?", and the next sentence is left out for its money figure.
   - Replacement: "(record 63741, e20806b5…4784; the question quoted without its money figure)".

35. Entry 132–134: the stop record. CONFIRMED. It is 88 lines, 9a560f2f…b65c.
   - RUNNING before the stop (line 17).
   - EXITED in the stop's response (line 29) and in both read-backs (lines 33 and 35).
   - "no other pod read or touched" (line 29).
   - Uptime 86645 s, past the 24 h rental, with the stop waiting on the PI's word (lines 70–72).

36. Entry 135–140: the write-up plan, the answers, and the hand-over ask. CONFIRMED.
   - 64071 is 7c11f621…8fc1; its 6.4 is the gitignored-outputs finding.
   - 64143 is 751de10e…86be, with items 6.1–6.6 as summarized.
   - 64144 is 42c8bc2a…fbd6.

37. Entry 140–149: the note, the list, the forward, and the five files with eleven calls. CONFIRMED.
   - 64234 printed the list: 54 lines, d15b2781…a173, `shasum -c` 54 OK, lines 5-28 EQUAL in order.
   - 64269 is 7c4228b9…a15f.
   - The five files and eleven calls match E2 (310–314) and the note.

38. Entry 150–151: the pod session's re-touch of 2026-12-18 and the comment sentence. CONFIRMED. The script is a8b442b3…d4ae, 90 lines, ending "RETOUCH END: OK". The diff adds the comment "The 12-17 script's form, with the 12-17 list as its base." The pod session's line (64327) names only "its dates, names and one echo's words".

39. Entry 152–156: W4 v1. CONFIRMED.
   - 64816 is n-build's request: 259 lines, 24,464 bytes, 31e0e933…b7cc.
   - 64986 is 00004343…184c and gives the finding as stated: bare names; the place folders out-s8-v1/ and work-s8-v1/; 24 of 24 names; 0 of 24 paths; FAIL at line 5.
   - See Observation 3.

40. Entry 156–159: W4 v2 through the report. CONFIRMED.
   - 65200 is 8a95484a…378d; 65482 is d1323fea…57ed.
   - 65575 printed all seven calls at exit 0.
   - 65593 printed the seal at 139 lines, 1846344a…3db3, with 136 OK and the held two's lines equal to list lines 15–16.
   - 65694 is ab423558…32bd.

41. Entry 159–161: "the answer (record 65781, 5030a472…6f16) sent six NOTEs of the close check for E2". IMPRECISE.
   - The six NOTE lines are output of the window's own `checks` step. 65575 printed "checks … NOTE 6", each line "NOTE: the set's <file>: its sha256 is not in the chain record". 65781 located them in the records.
   - The seven-sha256 split is CONFIRMED.
   - Replacement: "the answer (record 65781, 5030a472…6f16) located for E2 the six NOTE lines of the window's `checks` step: of the set's seven sha256s, three stand abbreviated in the chain record, three in no record, and one whole."

42. Entry 162–166: W5's request, precheck and gitleaks. CONFIRMED. 66039 is b67dca94…ee98, 293 lines. The grant (66362) lines 34–37 cover the six findings: the generic rule; "token" key names in the two G-VER records; values equal to n's MANIFEST at HEAD; cleared at 516b60f's verify; ACCEPTED.

43. Entry 166–169: W5's end, the commit, the close check and the verify. CONFIRMED.
   - 66420 reports "the last call's exit: 0".
   - 66436 printed "67 files changed, 12933 insertions(+)" and "VERIFY PASS".
   - 66454 printed one parent, 979b258.
   - 66867 confirms RESULTS.md as its own fill and the 66 raws as the kit's sources.

44. Entry 169: "and the screen CLEAR over the 12,933 added lines and the message (gitleaks: exactly the six accepted)". IMPRECISE. 66486 printed 0 in each of eleven classes over the added lines. Over the message it printed "an email address 1", the co-author attribution line, with the domain shown. gitleaks exited 1 with the six accepted findings.
   - Replacement: "and the screen 0 in every class over the 12,933 added lines, and over the message 0 but one email-shaped string, the co-author line (gitleaks: exactly the six accepted)".

45. Entry 169–173: W5's report, the two imprecisions, and the grant's corrections. CONFIRMED. 66540 is 314d6cc7…0c13. 66867's text matches each point: rm only at 205952, 207705 and 207711 (and 208535 after the grant); mv in 24 commands; cp in 13; mkdir in 15; one touch; two cds into the repository.

46. Entry 174–178: corrections of the W3 checks. CONFIRMED. E1 records the two (HEAD RESULTS 466–471). The values-check raw's observation 3 is at its line 584. 66362's line 56 gives "six".

47. Entry 179–181: the re-touches. CONFIRMED.
   - 62268 (2026-12-15) printed "in scope: 4595 files … touch exit=0 … not newer than the reference: 0", with overlays left out.
   - 62504 (2026-12-17) printed 4599.

48. Entry 181: "n-build's `step4b` folders were let lapse, on its question (record 62291, bf38000b…9f51)". IMPRECISE. 62291 is the coordinating session's answer to n-build ("STEP4B, AND YOUR RE-TOUCH … Leave it untouched to lapse"), not n-build's question.
   - Replacement: "n-build's `step4b` folders were let lapse, on its question (the coordinating session's answer: record 62291, bf38000b…9f51)".

49. Entry 181–183: the reminder. CONFIRMED. CronCreate 64511 is a one-shot for 2026-12-20, replacing 63965's (CronDelete at 64527). Its prompt re-touches its own scratch (due 12-21) and sends the pod session one line (due 12-22).

50. Entry 184–187: "For the seat". CONFIRMED, as a list of items checked above.

51. Entry 188–190: 1,102 calls by tool. CONFIRMED. An independent jq pass found 1,102 distinct ids: Bash 531, update_plan 169, Edit 147, Read 94, wrap_up 58, Write 48, SendMessage 39, ToolSearch 11, Cron tools 5.

52. Entry 191–192: "none plain in any command's text; slip (14) below is the one breach of the form", and slip (14) at entry 261–262. IMPRECISE.
   - Guard words and the interpreter's name: 0, CONFIRMED.
   - But pieces of item 8's folder's path stood in argv elsewhere too:
     - A longer piece of its parent folder's name, in a screen of a script, at 63509 (PI date 2026-12-17, after call 19). This is the same kind as slip (14).
     - The tail of the parent folder's name, as a loop or count pattern, at 61173, 61302, 61671, 61991, 62136 and 62534 (2026-12-13 to 2026-12-17, before the folder was made).
     - The parent's whole path in two existence tests (56953, 57872; 2026-12-13).
   - Replacement (191–192): "none plain in any command's text. Pieces of item 8's folder's path stood in argv: in slip (14)'s screens; the tail of its parent folder's name as a loop or count pattern at 61173, 61302, 61671, 61991, 62136 and 62534 (before the folder was made); and the parent folder's whole path in two existence tests (56953, 57872; PI date 2026-12-13)."
   - Replacement (slip 14): "(14) PI dates 2026-12-17 and 2026-12-18: three screens of message or script files held pieces of item 8's folder's name in a pattern, in argv (63509, 63999, 64135); nothing of the folder was touched or listed."

53. Entry 193–197: identifiers. IMPRECISE in the class description only. The counts of 18, 13, 22, 2 (63902, 64943) and 3 (57750, 64484, 64499) are CONFIRMED. Of the 18 commands, 16 are sender or recipient checks. At 60958 the id sits in a literal path into the app's side-session notes folder; at 60973 it is a case label.
   - Replacement: "a `local_` id plain in 18 commands (16 sender and recipient checks in `jq` and `grep`, most the pod session's id; one literal path into the app's side-session notes folder, 60958; one case label, 60973)".

54. Entry 198: "(`ls -la`: 59067, its own close folder; …)". FAIL. 59067 ran `ls -la "$C"` with `C=$B/close`, where `B=$SP/s8b` and SP is the pod session's scratch (glob `[c]…`).
   - Replacement: "(`ls -la`: 59067, the pod session's `s8b/close/`, with sizes and times; 59560, the pod session's `w1b/`, with times; 64484 and 64504, slip (15)'s file)".

55. Entry 199–202: "`stat`, `du` or `df` in 22 commands (…; `find … -exec stat` dates at 60355, 61461, 61518, 62239 and 62262; access-time probes … printing 258 time values; …)". FAIL.
   - These forms run in 27 commands: 56484, 57346, 58518, 59067, 59119, 59139, 59175, 59188, 59336, 59645, 60133, 60318, 60355, 61239, 61461, 61496, 61518, 61972, 62110, 62239, 62262, 62485, 62753, 62813, 64454, 65592 and 65996. In 55062, 55738, 61254 and 61611 the word appears only in a pattern or a type check.
   - 62262's `-exec stat` reads sizes, not dates. 61496 is missing from the dates.
   - The probes printed 271 time values: 258 at 59188 and 13 at 59175.
   - Not named: sizes at 59119, 59139, 59188, 62262 and 65592 (the held two's copies against their originals); modes at seven commands; the stray file at 57346.
   - Replacement: "`stat`, `du` or `df` in 27 commands (file times in its own and the pod session's scratch, the stray file of slip (1) at 57346, and `.git/worktrees` at 65996; `find … -exec stat` dates at 60355, 61461, 61496, 61518 and 62239; access-time probes at 59175 and 59188, for W1d's cause, printing 271 time values, 258 of them at 59188; sizes by `stat` at 59119, 59139, 59188, 62262 and 65592, the last the held two's copies against their originals, unopened; file modes at 61239, 61461, 61972, 62110, 62485, 62753 and 62813; free space at 56484 and 60318; sizes by `du` at 58518 and 60133)".

56. Entry 202–205: "42 `find`s". IMPRECISE. There are 41 runs; the 42nd hit, 55062, is the word inside a grep pattern. The named records are CONFIRMED:
   - the repository, pruned (56571; 56754's line 59);
   - `.git/hooks` (60318);
   - `.git` (60601);
   - by date (61611);
   - its own scratch (62239, 62262, 62268, 62504).
   - Replacement: "41 `find`s (a 42nd hit, 55062, is a word in a grep pattern), most pruned …".

57. Entry 206–208: system reads. CONFIRMED. pmset runs at 59132 and 59221. 59044 printed the laptop clock. 58388, 59101 and 63190 printed the app's processes and paths.

58. Entry 208–212: "the app's own folder, read twice (60958, 60973)". IMPRECISE. 60958 tested a literal path and printed "the stop record: not at that path". Only 60973 read the file: "62 lines, eaf42c59…d9d0; marker lines: 1 14". The note about 979b258's entry is CONFIRMED (HEAD RESULTS 715–716: "waits for the PI's word").
   - Replacement: "and the app's own folder, probed once at a literal path (60958: "not at that path") and read once (60973): the sha256, line count and a marker-line search of …".

59. Entry 213–217: writes and removals. IMPRECISE.
   - mkdir in 29 commands, the 14 rm records and the 5 pattern or echo cases are CONFIRMED.
   - 66180 copied two files of its scratch plus n-build's kit `msg.txt` (from n-build's W5 commit folder) into its scratch, so "within its scratch" is not exact.
   - 61867's target is a path in the shared temp folder holding the shell's PID variable, not a literal path.
   - Replacement: "`mkdir` in 29 commands and `cp` in 2 (58667, a snapshot of its memory index into its scratch; 66180, two files of its scratch and n-build's kit message into its scratch). Of 14 `rm`s at a command position, 5 stand in patterns or echo text (57983, 60017, 66202, 66692, 66720); the rest removed its own files: by a variable target at 55666 and 55684 (one temp file of its scratch, twice), 61897 (slip (9)) and 64089 (slip (13)); by a path holding the shell's PID at 61867 (slip (8)); and by literal path at 57351, 57750, 62119 and 64499."

60. Entry 218–222: git forms. FAIL.
   - "`cat-file`, `diff-tree` and `rev-list` once each" is false:
     - cat-file runs in four commands' text (56918 `-t`; 61222 `--batch-check`, `blob`; 63084 `-t`, `--batch-check`, `blob`; 63115 `blob`) and in verify7.sh's run (55986);
     - rev-list runs in two commands (56953 and 60303, `--count`) and in the verify and pre-push scripts' runs;
     - diff-tree runs once (66453).
   - "`git ls-remote` twice (61710, 62779)" leaves out prepush9.sh's own ls-remote (its line 25) in the runs at 56022 and 61636, which printed "ok origin main 3c85e72 by ls-remote".
   - The same script ran `git config --get core.hooksPath` in each run.
   - `git worktree list` printed in full at 65996.
   - `check-attr` is in item 1's literal, so it is not outside it.
   - Replacement: "- **Git forms outside item 1's literal:** `979b258`'s own commit (55982) and push #44 (61710), each in its window or on the PI's word; `git ls-remote` four times (61710, 62779, and in the pre-push script's runs at 56022 and 61636); one `git grep -l` over `results/raw` at HEAD (66180), with Q-F3's two exclusions but without item 3's ckpt and reports pathspec; read-only counts of worktrees, stashes, branches and refs (65980) and `git worktree list` whole (65996); five `git config --get` reads (66094) and one in each pre-push run; `reflog` twice (66248, 66453); `cat-file` in four commands (56918, 61222, 63084, 63115) and in the verify script's run (55986); `rev-list` in two (56953, 60303) and in the verify and pre-push scripts' runs; `diff-tree` once (66453); gitleaks over a directory or a range (66094, 66180, 66477). `check-attr` (twice, 66094) is within item 1."

61. Entry 223: content searches. CONFIRMED. The only other recursive grep (59775) runs over its own scratch folders.

62. Entry 224–231: prints in tool output. IMPRECISE, through omissions and a count.
   - Session ids: nine Bash results print a full UUID; the entry accounts for three (59284, 66122, 62908). It leaves out:
     - three background-run notices (55633, 59247, 61461) holding the app's temp folder path with the user's name and its session id;
     - its own id in a scratch path (59663) and in a 2026-12-13 cmp EOF line (61039);
     - the pod session's id in its scratch path (61883).
   - The co-author address also printed in full in the Read at 67058, and its domain (local part masked) printed in 55131, 55149, 55644, 66146 and 66477.
   - The per-user system temp folder's path also printed at 57341 (three times) and in four process checks (64877, 65408, 65633, 66298), plus 62115.
   - Read tool results go unnamed. Of the 57 memory Reads, the user's name shows in 4 (56128, 58050, 58641, 59858), a UUID in 5, a clock-like time in 9 and a `local_` id in 1. Own-scratch Reads show pieces of the user's name in 3, an unmasked root in 4, an id prefix in 1, a clock time in 1 and the co-author address in 1 (67058). These come from the coordinating session's own prints listing; I checked 67058 and recounted the memory Reads.
   - The "21 Bash results" with clock times already include 66971 and 66242 (named again after the count) and 63829 (digits in a routing-log citation). Kinds left out: transcript timestamps (59044, 59775, 60002), the re-touches' reference times (62355, 63509, 64345), and elapsed times quoted from a committed raw (66152). 64454 printed a time without colons, which the listing's pattern misses.
   - The ten unmasked calls are CONFIRMED.
   - Replacement: "- **Prints in tool output, in no argv:** the file tools' results by full path (Edit 147 of 147, Write 47 of 48); the Read tool's results of memory files (57: the user's name in 4, a full UUID in 5, a clock-like time in 9, a `local_` id in 1) and of its own scratch (30: pieces of the user's name in 3, an unmasked root in 4, an id prefix in 1, a clock time in 1, the co-author address in 1, 67058); the 39 SendMessage receipts with full ids; clock times in 20 Bash results (the power log, access times, long listings, `stat`, process ages, the laptop's clock and transcript timestamps at 59044, 59775 and 60002, the re-touches' reference times at 62355, 63509 and 64345, elapsed times quoted from a committed raw at 66152, a log line at 66971 and a memory note's frontmatter time at 66242; the listing's 21st hit, 63829, is a citation's digits), a time without colons at 64454, and the reminder tools' results (63965, 64455, 64511, 64532); its own session's id in eight Bash results: three background-run notices holding the user's name in the app's temp folder path (55633, 59247, 61461), two persisted-output paths also holding the user's name (59284, 62.9 KB; 66122, 237.9 KB, unopened), a scratch path (59663) and two `cmp` EOF lines (61039, 62908; slip (11)); the pod session's id in its scratch path (61883); the co-author address whole in four Bash results (55333, 55875, 66078, 66094) and its domain, the local part masked, in five (55131, 55149, 55644, 66146, 66477); the per-user temp folder's path at 57341 (three times), 62115, and in four process checks (64877, 65408, 65633, 66298); an id prefix from a system notice (67101). Ten Bash calls ran without the mask (57351, 62115, 62119, 62503, 62780, 63164, 63525, 63697, 64434, 64499); counts, a word or nothing in the rest."

63. Entry 232–236: "read by explicit path in 46 Bash commands". IMPRECISE.
   - The 117 Edits by file (55, 59, 1, 1, 1), the three Writes, the cp at 58667 and the absence of any Bash write into the folder are CONFIRMED.
   - Of the 46 commands that name the folder, 34 read by explicit path. The other 12 name it only in a pattern or case label: 55774, 55792, 56954, 57243, 57970, 58001, 64835, 65353, 65728, 66202, 66228 and 66692.
   - Replacement: "read by explicit path in 34 Bash commands, and the folder's path in a pattern or case label alone in 12 more (46 in all)".

64. Entry 237–238: transcript reads of 109, 23 and 66. CONFIRMED. I counted the bracketed transcript globs independently.

65. Entry 239–241: other sessions' scratch, 64 and 150; cd in 93; Read on 7; slip (9). CONFIRMED. The globs were counted independently, and the coordinating session's own listing gives cd 93 and Read 7.

66. Entry 242–243: the interpreter. CONFIRMED. screen_notes7.sh names it in 2 lines. prepush9.sh and verify7.sh name it in 0.

67. Slips (1)–(5), (7)–(10), (12), (13), (15)–(20). CONFIRMED.
   - (1): 57347 printed "lines 771"; 57341 printed 191116 bytes; 57351 printed "removed".
   - (4): 58173 used a bare status form and printed "status = the 34-line listing (cmp EQUAL)".
   - (8) and (9): 61919 printed 0 and 0 left.
   - (10): 62110 printed 748 lines in TMPDIR; 62119 removed it.
   - (12): 63164 printed 0 while 63191 shows the end-wait alive.
   - (15): 64484 printed 848 bytes; 64499 removed it; 64504 shows it gone.
   - (16): 66299 printed count 2, and the re-run at 64304 returned empty.
   - (17): 66122, 237.9 KB.
   - (18) and (20): 66867's text.

68. Slip (6), entry 250–254. IMPRECISE. W1d's close note (59500, item 8) gives W1d's records 51832, 51968, 52027 and 52070, which fall after W1d's precheck, plus 51388 (W1c's) and 51510 ("between windows"). The screens at W1c's close and W1d's precheck could only have missed 51388 and 51510, and term 8 does not bind 51510.
   - Replacement: "(6) W1c's close and W1d's precheck: its screens of the pod session's calls had no env-file-read pattern, so they missed the pod session's sourcing of its env file in a subshell, counts only, at the pod session's records 51388 (W1c's, against the letter of W1c's term 8) and 51510 (between windows); W1d's close found it with W1d's four (51832, 51968, 52027, 52070, against W1d's term 8) and declared it; every later screen added the pattern."

69. Slip (11), entry 258–259: "PI date 2026-12-17: a reduced mask let its own session's UUID print once, in a `cmp` EOF line." IMPRECISE. It printed twice, at 61039 (2026-12-13) and 62908 (2026-12-17). Both results carry its own id, checked against the bracketed prefix.
   - Replacement: "(11) PI dates 2026-12-13 and 2026-12-17: a reduced mask let its own session's UUID print twice, each in a `cmp` EOF line (61039, 62908)."

70. Entry 270–272: the four held items. CONFIRMED against 979b258's entry (HEAD RESULTS 925–928).

71. Entry 274–277: "The commit-time count of the home-folder prefix over the staged diff is 0", plus the commit's content and the push. NOT CHECKABLE: the commit does not exist yet. My screen of all ten frozen texts found home prefix, temp root, UUID, local id, user-name pieces, dotted quads and guard words at 0 each.

72. Close line 1–13. CONFIRMED.
   - 55986 printed VERIFY PASS: one parent; "the parent's one parent is 059e1a5"; 4 paths; added 1116, removed 0; the interpreter's name in 3 lines of the seat's raw.
   - 56004 printed "1 commits, 4 file-diffs, 1120 added lines", six classes CLEAR, gitleaks 0, gl5 exit 0.
   - 56022 and 61636 printed PREPUSH PASS.
   - 61710 shows the push and ls-remote at 979b258.

73. PI-words raw, line 3: "(the PI's local date, as E2's dates rule has it; …)". FAIL. E2 (HEAD RESULTS 24–359) has no dates rule: no "UTC", "PI-local" or "local date" in it, and none in E1 (360–595) either.
   - Replacement: "(the PI's local date; a record's UTC day can read one day later)".

74. PI-words raw, the rest: headings, records, bytes, sha256s, questions, buttons, "put twice more", "put three times", the message-4 note, and message 5's text item. CONFIRMED.

75. The commit message, apart from item 5: the paths and hashes, "three corrections", the windows list, ASCII-only form, 3 lines, co-author last. CONFIRMED. The record number after "through record" and @VCMSG@ are placeholders, not findings.

Observations

1. Two check glitches at the sitting are not declared; each was re-run, and both are inert. 63084's first cmp of the H100 artifact printed its own command text instead of a verdict; 63115 then printed EQUAL. 63191's pin loop printed only its header; 63204 then found four of four.
2. Relay 64706, item 3, routes "anything else" to the coordinating session "as a block for the PI". The entry's "comes to the PI" drops that step; it is a fair compression.
3. In "v1 NOT GRANTED (record 64816, …)", 64816 is n-build's request, not the refusal. The refusal is 64986, named a line later. "v1 (record 64816, …), NOT GRANTED" would read cleanly.
4. 62268's re-touch also left out marker-named paths along with the overlays.
5. 66299 (W5's precheck) printed the editor's interpreter processes' paths, one under the system temp folder. This is covered in item 62's replacement.
6. A context compaction happened during my check. The findings from before it come from my own notes. After it I re-verified the FAIL items (63737/63741, 59067, the stat count, E2's dates rule) and most IMPRECISE items by tool.

My own departures

- Transcript: roughly 200 Bash commands read `<transcript>` (not counted exactly).
  - Each was prefiltered by `sed -n` (a record or a range) or `/usr/bin/grep -F`. About 25 were whole-span jq passes over records 55043–67166.
  - About 40 commands looped `sed -n 'N{p;q;}'` over lists of up to about 25 records, each read stopping at its record. That goes against the letter of "never loop re-reading the transcript per item".
  - Before the compaction, one long listing of `<transcript>` printed its size, and one `wc -l` counted its lines.
  - Outputs were masked fragments, except as noted under prints below.
- Git, without item 3's pathspec unless noted:
  - `git log -1 --format='%H %P'` (twice); `git rev-parse origin/main`; `git rev-parse HEAD:RESULTS.md`; `git hash-object RESULTS.md`; `git status --porcelain -- RESULTS.md`.
  - `git show --name-only --format= 9b15b52`, with item 3's pathspec.
  - `git status --porcelain --untracked-files=all -- results/raw`, with the Q-F3 exclusions but not the ckpt/reports pathspec.
  - `git cat-file -e` on six named raws at HEAD.
  - `git show HEAD:RESULTS.md` in about 10 commands: one named file outside data/, read with sed or grep.
  - These printed ids, counts and lines of RESULTS.md.
- `<own>`: shasum, wc -l, wc -c, tail -c and od -c on frozen copies and listing files; names-only ls of three folders; cat of four files (masked); grep over the listing files; one cd into vc8.
- Named repository files read by grep or sed: the restart, chain and stop records, the values-check raw, and the seat raws.
- Prints in my tool output, in no argv:
  - A full scratch path with the user's name and the coordinating session's id, unmasked, twice: once as a grep file-name prefix before the compaction, once in a tool result's file path (66340).
  - One harness notice of a persisted output, its path holding both; I did not open it.
  - The system temp folder's path, in printed command texts (57351, 62119).
  - The pod session's sender name and the pod's name (stop record line 17), each holding a guard word.
  - A few clock times: process ages, and a citation's digits.
  - The co-author domain, in my scans' outputs.
- Patterns in my argv, all bracketed: the co-author domain; guard words; the held files' names (in sed masks only; never opened, counted or hashed); the three sessions' id prefixes in globs and jq tests.
- Other: one `> /dev/null` discard and a few `2>/dev/null`; two Read-tool reads (brief.md, and checked_entry.md twice). I wrote no file, ran none of the coordinating session's scripts, used no interpreter and no network.

Tallies

75 items: 52 CONFIRMED, 17 IMPRECISE, 5 FAIL (34, 54, 55, 60, 73), 1 NOT CHECKABLE (71). 6 observations.
