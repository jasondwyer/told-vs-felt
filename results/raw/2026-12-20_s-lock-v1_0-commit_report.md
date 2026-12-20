s -- W8 REPORT: LOCK-s v1.0's commit 1ed724a011970b84816d97faf8f0433e5bd9c2fb, on ac13e4b; all five calls exit 0,
VERIFY PASS; not pushed.

THE GRANT: yours of PI date 2026-12-20 (base ac13e4b7d0b7d5ca1c3e0f03fa0ba9e283fd8ee1, call 1's date 2026-12-20; the
kit at kit_c10.sha256 f1664338…200e; your PRECHECK PASS over the request, 1c28feb3…f6cf as you received it, my
file 7f40e9a7…d645 less its final newline), my record 223586, on the PI's item 2 ("[go]") and its last line ("PI:
route as given"). The calls ran in order, each its own call (records 223632 to 223696), with nothing between them
but the app's task-list updates (223639, 223664, 223682, 223694; one more, 223630, before call 1). No stand-in
variable was set in any of them, and no "A STAND-IN RUN" line was printed (0 in each output, by grep -c). Each
call's text was the request's two lines for R and C and the call's own line as the request writes it, and nothing
more (W6's calls had an echo line for the exit; these have none). Each exit is read alone from the call's result:
none of the five results (223633, 223650, 223667, 223685, 223697) carries the error flag, by jq. After call 5, one
Bash call read those flags, made C/w8 and wrote the end notice's text there (223714); the end notice ("W8 ended;
the last call's exit: 0") is record 223723, equal by jq -j and cmp to that file. Each call's printed lines follow
whole, indented by five spaces, written out of the transcript's results by jq; lines of git's and the scripts'
output keep their length.

  1. bash "$C/commit/fill_c10.sh" 2026-12-20 ac13e4b7d0b7d5ca1c3e0f03fa0ba9e283fd8ee1 (223632): exit 0
     base ac13e4b7d0b7d5ca1c3e0f03fa0ba9e283fd8ee1; origin/main ac13e4b7d0b7d5ca1c3e0f03fa0ba9e283fd8ee1; date 2026-12-20
     placed raws at placed.sha256, untracked: 2; the kit's six at files.sha256; LOCK-s.md (tree and HEAD) v0.1
     E4_final.md 113 lines; RESULTS_new.md 51820 lines
     FILL PASS
  2. bash "$C/commit/place_c10.sh" (223641): exit 0
     placed: LOCK-s.md, RESULTS.md and the five raws; the two raws W7 placed left as they are; untracked before 37
     PLACE PASS
  3. bash "$C/commit/gate_c10.sh" (223666): exit 0
     the identifier classes over the staged diff (lines):
       the home folder's path           0
       the user's name                  0
       the user's name, bracketed pieces 0
       the uid's temporary folder       0
       this session's id                0
       this session's id, first part    0
       a UUID                           0
       a session's local id             0
       a call id                        0
     the class table, lines added per path (private, then the nine guard forms), as declared:
       LOCK-s.md 0 0 0 0 0 0 0 0 0 0
       RESULTS.md 0 0 0 0 0 0 0 0 0 0
       results/raw/2026-12-19_s-lock-v1_0_draft-1.md 0 0 0 0 2 0 1 1 1 0
       results/raw/2026-12-19_s-lock-v1_0_valuescheck.md 0 0 0 0 0 0 0 0 1 5
       results/raw/2026-12-19_s-step8-w5_report.md 0 0 0 0 0 0 0 0 0 0
       results/raw/2026-12-19_s-step8-w5_request.md 2 0 0 0 0 0 0 1 0 0
       results/raw/2026-12-19_s-step8-w6_report.md 0 0 0 0 0 0 0 0 0 0
       results/raw/2026-12-19_s-step8-w6_request.md 2 0 0 0 0 0 0 0 1 0
       results/raw/2026-12-19_s-step8-w6_valuescheck.md 0 0 0 0 0 0 0 0 0 1
     gitleaks over the staged changes: exit 0, no finding
     staged: 9 paths, as expected_status.txt
     GATE PASS
  4. git -C "$R" commit --cleanup=verbatim -F "$C/commit/msg.txt" (223684): exit 0, read alone
     [main 1ed724a] s -- LOCK-s v1.0 COMMITTED (PROPOSAL-s v0.2 section 3 "LOCK-s v1.0", section 8 step 10): draft 1 adopted as drafted, on the seat's read of 2026-12-20 and the PI's routing of that date ("route as given")
      9 files changed, 6283 insertions(+)
      create mode 100644 results/raw/2026-12-19_s-lock-v1_0_draft-1.md
      create mode 100644 results/raw/2026-12-19_s-lock-v1_0_valuescheck.md
      create mode 100644 results/raw/2026-12-19_s-step8-w5_report.md
      create mode 100644 results/raw/2026-12-19_s-step8-w5_request.md
      create mode 100644 results/raw/2026-12-19_s-step8-w6_report.md
      create mode 100644 results/raw/2026-12-19_s-step8-w6_request.md
      create mode 100644 results/raw/2026-12-19_s-step8-w6_valuescheck.md
  5. bash "$C/commit/verify_c10.sh" (223696): exit 0
     LOCK-s.md committed: bbfd3a7bfe426375672d5e5ab510e46a838bf16db91b6c506957c3f8a250a356 (the campaign's lock_sha256)
     commit 1ed724a011970b84816d97faf8f0433e5bd9c2fb
     VERIFY PASS

THE COMMIT: 1ed724a011970b84816d97faf8f0433e5bd9c2fb, one parent ac13e4b7d0b7d5ca1c3e0f03fa0ba9e283fd8ee1 (verify:
the commit's %P is base.txt; after the window, git log -1 --format='%H %P'). Its 9 paths: M LOCK-s.md, M
RESULTS.md and A for the seven raws (git show --name-status: 7 A, 2 M; equal by cmp to expected_status.txt,
8c3afb2b…a402). 6,283 lines in and none out: LOCK-s.md's 611 (v1.0's part, its lines 1-611; from its line 612,
HEAD's v0.1 text unchanged, by the fill's and the gate's cmp), RESULTS.md's 113 (the entry at its lines 24-136,
equal by cmp to E4_final.md, read in RESULTS_new.md, the committed blob by verify's check; line 137 an entry's
head; 51,707 lines before, 51,820 after) and the raws' 5,559 (draft 1,893, values-check 2,488, W5's request 293
and report 182, W6's request 274 and report 161, W6's values-check 268, by wc -l over the tree's and the kit's
copies, each the committed blob by verify's check). The committed LOCK-s.md is
bbfd3a7bfe426375672d5e5ab510e46a838bf16db91b6c506957c3f8a250a356, the campaign's lock_sha256. HEAD is 1ed724a;
origin/main is ac13e4b; nothing pushed. After it: 35 untracked paths, the 37 before the placement less the two
placed raws, and nothing staged or modified (verify's check; after the window, a bare porcelain status: 35 lines,
0 not untracked).

VERIFY'S CHECKS (verify_c10.sh, d682d95c…7dfe in the kit, 47 lines; W6's verify_w6.sh, for nine paths), each an
assertion that exits 1 on failure:
- no STANDIN mark without a stand-in repository; a stand-in run prints "A STAND-IN RUN" (none here);
- its nine inputs present and not empty (base.txt, origin.txt, paths.txt, expected_status.txt,
  untracked_before.txt, RESULTS_new.md, msg.txt, files.sha256, placed.sha256);
- HEAD is not the base; the commit's parent is the base (git log -1 --format=%P against base.txt);
- its name-status (git show --name-status --format=) is written to commit_status.txt, equal by cmp to
  expected_status.txt;
- the placed raws at placed.sha256 (shasum -c);
- each committed blob is its source's (git rev-parse <C>:<path> against git hash-object): RESULTS.md against
  RESULTS_new.md, the placed two against the tree's files, LOCK-s.md and the five raws against commit/files/;
- the committed LOCK-s.md's sha256 is the lock's (git show <C>:LOCK-s.md piped to shasum);
- the subject is msg.txt's first line; git log -1 --format=%B is written to msg_committed.txt, equal by cmp to
  msg.txt and one newline;
- git status --porcelain, written to status_after.txt, has no line but untracked ones, and its lines, sorted,
  equal the untracked set before the placement less the placed two, sorted (cmp);
- origin/main resolves, is as the fill recorded it (origin.txt, ac13e4b) and is not the commit.

THE CALLS' FILES in C/commit (by shasum after the window, cut; lines by wc -l; cmp as stated):
- fill (call 1): base.txt ac13e4b7d0b7d5ca1c3e0f03fa0ba9e283fd8ee1 (c62fafc2…9c1f, equal by cmp to parent.txt)
  and origin.txt ac13e4b7d0b7d5ca1c3e0f03fa0ba9e283fd8ee1 (c62fafc2…9c1f); RESULTS_base.md c1a90034…3492, 51,707
  lines (ac13e4b's RESULTS.md: git hash-object against git rev-parse ac13e4b:RESULTS.md); E4_final.md
  33f355cd…d1b8, 113 lines; RESULTS_new.md ac8c1ff5…fd3b, 51,820 lines (HEAD's RESULTS.md, the same way). Each of
  the five is equal by cmp to the preview's (C/preview/k, PI date 2026-12-20); E4_final.md's and RESULTS_new.md's
  sha256s are the ones your precheck names.
- place (call 2): status_before.txt 57a8ef39…4bf4, 37 lines, and its copy untracked_before.txt (equal by cmp);
  status_placed.txt c49b609f…16aa, 44 lines (42 untracked: the 37 and the five raws; 2 modified: LOCK-s.md and
  RESULTS.md).
- gate (call 3): staged_status.txt 8c3afb2b…a402, 9 lines (equal by cmp to expected_status.txt); status_gate.txt
  150007a1…bbac, 44 lines (35 untracked; 7 staged A and 2 staged M); classes_staged.txt e5ecb7da…641f (equal by
  cmp to expected_classes.txt); gitleaks.json 37517e5f…b570 (redacted; by jq, 0 findings); gitleaks_out.txt empty
  (e3b0c442…b855, the empty input's sha256).
- verify (call 5): commit_status.txt 8c3afb2b…a402 (equal by cmp to expected_status.txt); msg_committed.txt
  d7abcdcb…5eef, 8 lines (msg.txt and one newline, by cmp); status_after.txt b7b78825…ecda, 35 lines (equal by cmp
  to untracked_before.txt less the placed two).
- The kit after the window: shasum -a 256 -c kit_c10.sha256 from C, 37 OK.

YOUR FIVE OBSERVATIONS, each checked by tool, masked:
1. 221202's call exited 1: its result, 221211, carries the error flag, and its last line is a grep -c that counted
   0. My failed commands in that account are three: 220844 (cat -A), 221003 (the PIPESTATUS print) and 221202.
   Its other output, the PI's block at 45db4d15…386c, stands.
2. 222067 holds the word cd in an echo label ("=== cd"): the counter's fifth text match, beside 220483, 220502,
   222060 and 223011; none ran.
3. 223369's kit-list check ran shasum -c of kit_c10.sha256 after a cd into C in a subshell (my form, into
   scratch); the request's "After 223019" paragraph named the check and not the cd.
4. The stage name's form: as you have it; nothing new reaches the tree (the kit's LOCK-s.md from its line 612 is
   HEAD's v0.1 text, by the fill's and the gate's cmp).
5. FOR THE SEAT: as you checked it; line 15003's match is a parameter's name (the local-id prefix, then
   files_only), no id.

YOUR FOR YOU: the entry's values-check as one raw in LOCK-s v1.0's values-check raw form (its brief masked by
build_vcraw10.sh's four rules; the report and the dispositions byte for byte; each sha256 the unmasked file's),
the request and this report byte for byte as sent, for your notes commit; with my close line on v1.0's entry, each
file's path, sha256, lines and bytes and its counts in the gate's ten classes, and the masked prompt's sha256 and
its masked lines' count.

DEPARTURES, declared: Code's, records 223415 to 223793 of its transcript, after the request's account (whose last
paragraph covered 223020 to the send, 223414); by acct_w3.sh, cd_count.sh and by-record listings, masked, counts
and record numbers only.
- 41 calls: Bash 21, Edit 3, Read 5, Write 1, SendMessage 1 (the end notice, 223723; its sent copy equal by jq -j
  and cmp), update_plan 9, wrap_up 1. No command named an interpreter or a guard word (the touch's find holds six
  guard forms, bracketed and quoted); no rm, no mv, no cp; mkdir 2, in scratch (C/w8, 223714; C/w8/acct, 223793).
  cd: one in a call's text, in a subshell, into the scratchpad's root for the touch (223507); the counter's other
  match is the word in a label ("cd exit", 223793). In a script's text: post_w8.sh's kit check, a cd into C in a
  subshell (223757).
- After the request's send, before the grant (223432 to 223561), in scratch or read-only: the request's sent copy
  by jq -j and cmp (223432); NOTES10.md's headings by grep (223440), a Read of its lines 199-260 (223454), an Edit
  (223529) and a heading and width check (223550); the memory folder by the file tools alone, Read 3 (my s-build
  log from line 1878, 200 lines, 223459; MEMORY.md's line 86, 223531, and its lines 84-85, 223548) and Edit 2
  (MEMORY.md's index line, 223559; my s-build log, 223561); the transcript searched for the 12-19 touch's form
  (223475 and 223481, record numbers only; 223495 and 223501, record 201727's command and 201728's result, printed
  masked); the touch (223507): in a subshell, a cd into the scratchpad's root, touch_ref_2026-12-20 made there,
  then find s with the 12-19 prune list (the ckpt and reports paths, one frozen folder, three overlay name forms,
  six bracketed guard forms) and -exec touch -c, exit 0; its check (223521: nine inputs newer than the ref; files
  not newer in lock10, step8/w5, step8/w6 and step8/closek: 0). Then the wrap-up, and your grant.
- From the grant to the window's end (223601 to 223714): the end notice's and the report's forms (223601: W7's end
  notice files' bytes and text, W6's report's heads by grep; 223615, a Read of W6's report whole); the five calls;
  223714 (above).
- After the window, read-only or in scratch: the end notice's jq -j and cmp, the five results written out of the
  transcript by jq into C/w8, each counted for the home folder's path, this session's id and the user's name (0
  each), and a name-only ls of C/commit (223739); post_w8.sh, written (223755) and run (223757): git log -1
  --format='%H %P', git rev-parse origin/main, git show --name-status --format= HEAD, a bare porcelain status piped
  to wc -l and grep -c, git hash-object of RESULTS_base.md and RESULTS_new.md compared in the shell with git
  rev-parse ac13e4b:RESULTS.md and HEAD:RESULTS.md, the two placed raws in the tree by cat piped to wc -l (a
  count), and in scratch the calls' files by shasum, wc, cmp and jq, and the kit by shasum -c; record 223011's
  command printed masked, and verify_c10.sh's fail lines by grep (223773); verify_c10.sh's lines 1-47, in part, by
  sed -n (223779); this account (223793).
- In the repository, besides the window's five calls: item 1's forms (git log of ids, rev-parse, show
  --name-status) and, outside item 1's literal, a bare porcelain status piped to counts, git hash-object compared
  in the shell with git rev-parse <rev>:RESULTS.md, and cat of the two placed raws piped to wc -l (223757).
- Results naming identifiers: the user's name in 4, each inside a path: the file tools' receipts (Edit 3: 223530,
  223560, 223562; Write 1: 223756); this session's id in 2 of them (223530, 223756: scratch paths). The
  coordinating session's id in the app's receipts for my two sends (223416, the request; 223724, the end notice),
  each with its message id (a UUID).
- Calls naming the user's name: 9, each a file tool's path (Read 5, Edit 3, Write 1); this session's id in the 4
  of them in scratch (223454, 223529, 223615, 223755); neither in any Bash call's text. The coordinating session's
  id: the end notice's address (223723).
- Failed commands: none (no result in the span carries the error flag, by jq).
- The transcript read by jq, sed or awk on its path in 9 calls (223432, 223475, 223481, 223495, 223501, 223714,
  223739, 223773, 223793, the last by acct_w3.sh and cd_count.sh).
After 223793, every call read-only or in scratch: the account's listing by jq over the transcript (records, tools
and masked command heads), your observations' records checked by jq (221202 and 221211, 222067, 223369) with the
span's error flags, the grant's and the task-list updates' records and the request's sha256 less its final newline
by tool, and this report's writing in C/w8, its checks and its sending.

NEXT: your close check, your screen of 1ed724a and your report check. The push of 1ed724a and of your notes commit
on it is the PI's word (item 8). Then my close line on v1.0's entry (item 7), with the three files for your notes
commit as you asked; then the campaign's launch set (item 4), in its own windows and request. I touch nothing in
the repository without a window.
