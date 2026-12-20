s -- W7 REPORT: LOCK-s v1.0's draft and its values-check raw placed untracked in results/raw/, on ac13e4b; all
four calls exit 0, CHECK PASS and PLACE PASS for each file; nothing staged, committed or pushed.

THE GRANT: yours of PI date 2026-12-19 (base ac13e4b7d0b7d5ca1c3e0f03fa0ba9e283fd8ee1; <D>
results/raw/2026-12-19_s-lock-v1_0_draft-1.md and <V> results/raw/2026-12-19_s-lock-v1_0_valuescheck.md, the
place (a) with the raw beside the draft, on the PI's "Yes to all." as you quote it; your PRECHECK PASS over the
request, bd9142a6…c423 as sent, 0e6b7a7a…15c5 as delivered without its final newline), my record 219856. My
context was compacted once after it arrived (219874), before my first call on it (219915). The calls ran in
order, each its own call (records 219974, 219994, 220003 and 220012), with no call between them but the app's
task-list updates (219992, 220001, 220010; one more, 219972, with call 1). Each call's text was the request's two
lines for R and L, then the call's own lines as the request writes them (its lines 77-78, 81-82, 84-86 and
89-91), without the list's numbers and indentation, <D> and <V> typed as your grant names them: each equal by cmp
to that form built from the request's lines by sed (the call's text by jq -j from its record). No line beyond
them: each exit is the tool's own, each result (219975, 219995, 220004, 220021) without the error flag (is_error
false, by jq) and without an exit-code line. Each call's printed lines follow whole, indented by five spaces,
written out of the transcript's results by jq; the two PLACED lines keep their length.

  1. check, the draft (219974): exit 0
     source 1893 lines 159217 bytes; untracked 34; destination results/raw/2026-12-19_s-lock-v1_0_draft-1.md
     CHECK PASS
  2. place, the draft (219994): exit 0
     PLACED results/raw/2026-12-19_s-lock-v1_0_draft-1.md 82738adcdab1a8d30b2932dac4e911c8d54a079462207b025aeabb5ee6f9bb89 1893 lines 159217 bytes
     PLACE PASS
  3. check, the values-check raw (220003): exit 0
     source 2488 lines 218998 bytes; untracked 35; destination results/raw/2026-12-19_s-lock-v1_0_valuescheck.md
     CHECK PASS
  4. place, the values-check raw (220012): exit 0
     PLACED results/raw/2026-12-19_s-lock-v1_0_valuescheck.md 15d0cca585eeb37126d8154ff5f38fc3d722c114499e5a0221906831affe6914 2488 lines 218998 bytes
     PLACE PASS

THE END NOTICE: its text written in my scratch by printf, with no final newline (220030; 33 bytes, 068cfe32…bbe2);
sent at 220050, after SendMessage's schema (ToolSearch, 220036); the sent text, by jq -j from 220050, equal by cmp
to the file. The app's receipt: 220051.

AFTER THE WINDOW, read-only (220132): git status --porcelain, kept in my scratch: 36 lines, each untracked, the
two names its lines 34 and 35; the other 34 equal by cmp to W6's status after (step8/w6/commit/status_after.txt,
fc3b7e06…6816); the 36 lines' sha256 491c02e5…c960. HEAD and origin/main by rev-parse: each
ac13e4b7d0b7d5ca1c3e0f03fa0ba9e283fd8ee1. The two placed files, by shasum, awk and cmp: the draft 82738adc…bb89,
1893 lines, and the raw 15d0cca5…6914, 2488 lines, each equal by cmp to its source. The kit, from L, after it:
shasum -a 256 -c req/kit_place_v1.sha256 (c854e2ed…b8ec), 28 OK.

YOUR THREE OBSERVATIONS:
1. Accepted. The first build (2482 lines) against the raw (2488), by diff: four hunks. 3c3, the builder's sha256
   (e197de44…4d01 there, a1e595a6…9c22 here), yours; 26a27,30, the head's rule (lines 28-30) and the blank line
   before it (27); 916c920,922, T's opening, two lines more; 1470c1476, gen10.sh's line 538 with its six <id>.
   The request named the last three, the head's as lines 28-30, and left out the first.
2. Accepted, a difference of class: my 41 are the plain name inside a path; 218957's result writes the name with a
   bracketed first character, which that class does not match, and is declared under "Other results". By the
   name's pieces, as yours, 42.
3. In the account below: 219805, and the first extraction's empty copy, overwritten in place (219761, 219767).

DEPARTURES, declared: Code's, records 219286 to 220146 of its transcript, after the request's account (217543 to
219285); by acct_w3.sh and cd_count.sh over the span (220146), masked, counts and record numbers only, and jq over
the span's records (lock10/w7/acct/).
- 79 calls: Bash 43, Edit 12, Read 11, Write 1, update_plan 7, SendMessage 2 (the request, 219746; the end notice,
  220050; each equal by cmp to its file), ToolSearch 2 (SendMessage's schema, 219727 and 220036), wrap_up 1
  (219846). No command named an interpreter, a guard word or the campaign's plain name (0 in calls and results,
  by class). No rm; mv 1 (the spliced request over its source, 219672); mkdir 2 (lock10/w7, 220030;
  lock10/w7/acct, 220098); cp -n 1 (the request into req/old/ before the splice, 219672); sed -i 1 (the request,
  one number, 219677); all in scratch. Every write is in scratch but the window's two copies into R (calls 2 and
  4) and two Edits in the memory folder (MEMORY.md's line 85, 219803; my s-build log, a note appended, 219827).
- Before the send (219286 to 219746), 39 calls, in scratch or read-only, as the request's "After 219285" narrates
  them: the account's checks, by jq and awk over its slices and the transcript, with greps and prints of my
  scripts and a name-only ls of three scratch folders (219291, 219305, 219311, 219325, 219548, 219562, 219576,
  219582, 219598, 219604, 219618, 219624, 219638, 219652); the request's fill by Edit (8: 219330, 219369, 219371,
  219392, 219401, 219420, 219696, 219709) and Write (req/dep_v2.txt, 219659), the splice by head, cat and tail
  into a new file after the copy, then mv of that file over the request (219672; the request's "After 219285"
  names no mv), and the sed -i (219677); its Reads (5: 219379, 219448, 219528, 219682, 219733); its
  checks (219348, 219355, 219403, 219422, 219677, 219698, 219711), brscan.sh in five of them (219348, 219422,
  219677, 219698, 219711), each run reading git config user.name; one update_plan (219526); the ToolSearch; the
  send.
- After the send (219747 to 219855), 12 calls: the sent text's extraction, whose first try (219761) took the
  first record holding the call's id, a data-flow record (219744), and wrote an empty copy, its cmp failing (EOF),
  and whose second (219767) wrote the copy anew, in place by a redirect, from the assistant record 219746, cmp
  EQUAL; NOTES10.md's headings by grep (219775), a Read of it (219787) and two Edits (219792, 219829); in the
  memory folder, two Reads by offset and limit (MEMORY.md's line 85, 219794; my s-build log from line 1878, 18
  lines, 219821), two Edits (219803, 219827), and one Bash call (219805), awk over my s-build log by its named
  path (no glob), a line count, against my rule that the memory folder is the file tools' alone (your
  observation 3); the wrap-up (219846).
- The grant (219856); then, before call 1, in scratch and read-only (219915 to 219958), 6 calls: the plan
  (219915); the request read whole (219917); NOTES10.md's headings by grep and its lines 155-180 by Read (219919,
  219946); W6's report's folder listed by name and a grep for its exit lines under a wrong file name
  (report_w6.md; the file is report_w6_v1.md), grep's message printing that path in full (219952); W6's report's
  exit lines, its head and its end notice printed, masked (219958).
- The window: its four calls and the four task-list updates (above), 8 calls.
- After the window (220028 to 220146), 14 calls: the plan (220028); the end notice's file (220030); the ToolSearch
  (220036); the notice (220050); its record found by grep -n -F of its text over the transcript, record numbers
  and types printed (220060); its jq -j and cmp (220066); W6's report read whole (220080); the account tools'
  heads printed, masked, and two account folders listed by name, which printed each folder's path (220082); the
  span's calls listed into lock10/w7/acct/ with a grep for the grant's text over the transcript, record numbers
  and types printed (220098); that list printed by record and tool (220104); the four calls' texts and results
  by jq (220110); the texts against the request's form by cmp, the outputs printed (220126); the read-only check
  in R (220132); the account (220146).
- cd, every one in a call's text (cd_count.sh): 5 matches. One cd, in a subshell into lock10, for the kit's
  shasum -c (219348); four the word in an echo label or a pattern (219582 twice, 219598, 220146), none of which
  ran. Inside the scripts run: place_v2.sh's cd into R (its line 30) in each of the four calls; acct_w3.sh's (12)
  and cd_count.sh's (17), in substitutions into their own folders (220146).
- In the repository: the window's four calls, place_v2.sh's forms as the request's THE CALLS name them, its two
  copies by cp -n the only writes. Before the send: HEAD and origin/main by rev-parse (with --short=7 too) and a
  bare porcelain status, item 1's forms (219348, 219422, 219677, 219698, 219711). After the window (220132): HEAD
  and origin/main by rev-parse, a bare porcelain status into my scratch, and the two placed files read by shasum,
  awk and cmp. No other git command in any call's text (the matches at 219291, 219311, 219548, 219576 and 219652
  are patterns or labels in scans of my scratch); brscan.sh's git config user.name above. No content search over
  the tree; no file under data/ read; data/ named only as a pattern, in a count of the closure's and the specs'
  paths under it (219638; 0).
- Results naming identifiers (acct_w3.sh): the user's name in 18 results, each inside a path: the file tools'
  receipts (Edit 12, Write 1) and five Bash results, 219583 (the print of lock/derive/package.sh, its line 6 the
  repository's path in full; declared in the request), 219678 (the app's note after 219677's sed -i, naming the
  request's path), 219762 (cmp's EOF message on the empty copy, naming its path), 219953 (grep's message on the
  wrong name, naming its path) and 220083 (the two folders' paths printed by ls). This session's id in 15 of them:
  the 11 receipts in scratch, and 219678, 219762, 219953 and 220083. The coordinating session's id in my two
  sends' addresses (219746, 220050) and the app's receipts (219747, 220051), each receipt with a message id. As
  text, with no id: the local-id prefix in the request account's class table (219286).
- Calls naming the user's name: 24, each a file tool's path (Read 11, Edit 12, Write 1); this session's id in the
  20 in scratch, not in the 4 in the memory folder (219794, 219803, 219821, 219827); neither in any Bash call's
  text.
- Failed: no result with the error flag (0 in the span, by jq). Two commands failed inside calls that ended 0:
  219761's cmp (the empty copy) and 219952's grep (the wrong name).
- The transcript read on its path, built from the environment, in 11 calls (219582, 219598, 219604, 219618,
  219761, 219767, 220060, 220066, 220098, 220110, and 220146 by acct_w3.sh and cd_count.sh), by jq, sed, tail,
  grep and wc; the request account's slices (lock10/req/acct/, step8/closek/tmp/) by jq and awk in the other
  checks before the send.
- Scratch beyond the kit, new: lock10/w7/ (end_notice_w7.txt and sent_end_notice_w7.txt, out_1.raw to out_4.raw,
  acct/: the span's call list, call_N.txt and exp_N.txt, the porcelain listing and its 34-line form, the account
  tools' outputs); lock10/req/sent_place_v1.txt, written twice (above); NOTES10.md's two Edits; acct_w3.sh's work
  files (step8/closek/tmp/) and cd_count.sh's (step8/w6/req/acct/cdc.tmp).
After 220146, every call read-only or in scratch but one file: the account's outputs printed, masked; its checks
by jq and grep over the span's records (the git forms, the scripts run, the error results, the transcript's uses,
the cd lines of 219582 and 219598, the texts of 219761, 219805 and 219711 (its checks, to reuse them), masked)
and the record types around the compaction; the first build against the raw by diff and sed -n (observation 1);
the kit's shasum -c in a subshell cd into lock10; this report's writing (Write, then Edits), its checks (brscan.sh
among them, with its git config user.name), the span's commands checked again for rm, mv, cp, mkdir, sed -i,
data/ and the campaign's name, and the sending. The one file, against my rule: those commands, one per line,
written by a redirect into the system's per-user temporary folder (TMPDIR) and not into my scratch; left in
place, since no rm of mine takes a variable path; it holds no identifier (the span's Bash commands name none, by
class). The next call printed that folder's path once, masked for the home folder only.

NEXT: your close check and your check of this report; the PI routes the draft to the seat, with the request's FOR
THE SEAT; the commit after the seat's read, in a window of its own, by D_s 2026-12-31, with the seven W5 and W6
files from its kit; then the campaign's launch set (item 6). I touch nothing in the repository without a window,
and I push nothing.
