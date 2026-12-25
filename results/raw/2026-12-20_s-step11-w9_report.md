s -- W9 REPORT: the campaign's launch set v2's model-free window, on your notes commit 1c6487c; all eleven calls
exit 0, no FAIL line; the set frozen at the seal (win/raw/seal_out.txt 70a6c5c9…41d6, 59 files). Nothing written
in the repository; nothing on a model, the pod or the volume; nothing placed, staged, committed or pushed.

THE GRANT: yours of PI date 2026-12-20, my record 234620, on the PI's item 4 ("[go]"), over my request
(req/request_w9_v1.md 2ce59045…c559, 44,182 bytes, sent at record 234498; your record 88935 of it, a907bc2a…2f42,
my file less its final newline, as your grant says). The eleven calls ran in order, each its own call as the
request writes it (W from the environment; N 0 in steps 2 to 6): records 234686, 234702, 234708, 234714, 234728,
234735, 234742, 234758, 234823, 234832 and 234874. Between the grant and step 1: the app's task list (234634,
234684) and four read-only Bash checks in scratch (234636, 234655, 234662, 234677), since the tool's shell starts
in the repository and d2 ran from T: greps and prints of win/steps_s11.sh, dry/d2.sh and the harness's four
scripts (cases.sh, join_cases.sh, place_cases.sh, mutate.sh), masked, for each cd, git call and relative write.
They found each cd inside a subshell, cases.sh's git calls inside its own ( cd ... ) with HOME exported to its
world (:88-101), and place_cases.sh's G() always called with -C; no git ran. Between and after the steps: the
app's task list and wrap-ups (234757, 234779, 234821, 234846, 234880); step 8's deadline timer (234765) and its
stop (234807, TaskStop's schema; 234815: departure 3); and my reads of step 8's and step 10's output files, each
after its task's notice (234794 after 234787; 234860 after 234854). The end notice, "W9 ended; the last call's
exit: 0", is record 234882. Each exit: no foreground result carries the error flag (by jq), each background
task's notice and output file say exit code 0, and each step's exit file in win/raw/ holds "exit 0".

THE STEPS. Each step's printed lines follow whole, indented by five spaces, out of the transcript's results by jq
(report/build_steps.sh; steps 8 and 10 out of their task output files, their first two lines: the app adds an
empty line and "[exited with code 0]"); the lines keep their length. Elapsed: the script's own figure where it
keeps one (steps 3 to 5 and 7 to 10); for steps 1, 2, 6 and 11 the call's time by the transcript's timestamps.
stderr: the err file's size where the script keeps one (steps 3 to 5 and 7 to 10); steps 1, 2, 6 and 11 keep
none, and their results hold only the lines below (the tool merges the two streams; the script's say lines go to
stdout and its FAIL lines to stderr, win/steps_s11.sh:84-85).

  1. check (234686): exit 0; 6 s by the timestamps; no err file.
     the window's files: 22 of 22 OK
     PASS: check
  2. place 0 (234702): exit 0; 5 s by the timestamps; no err file. The overlay's state 296 lines, the dry runs'.
     PASS: ov_0 placed: the commit's chain paths; the driver at its sha256 and blob; the lock at its sha256; the package digest the BUILD's; the overlay's state 296 lines
  3. selftest 0 (234708): exit 0; 13 s (the call 20 s); stderr 0 bytes. 440 of 440, as W3's run on 8c68829.
     selftest: exit 0, elapsed 13 s, stdout 441 lines, stderr 0 lines
     selftest's last line: SELFTEST: ALL PASS (440 of 440)
     selftest: the overlay's state unchanged (296 lines, equal by cmp to place's)
     PASS: selftest
  4. hashes 0 (234714): exit 0; 0 s (the call 7 s); stderr 0 bytes.
     hashes: exit 0, elapsed 0 s, stdout 13 lines, stderr 0 lines
     hashes: the overlay's state unchanged (296 lines, equal by cmp to place's)
     PASS: hashes, equal by cmp to set v1's hashes file and WK1's; sha256 ec76ae7df6900531e9d18f56bfda60a917809395e22276080c6bd0e30cfa9af1
  5. names 0 (234728): exit 0; 0 s (the call 6 s); stderr 0 bytes; names_s11.py's first run.
     names: exit 0, elapsed 0 s, stdout 846 lines, stderr 0 lines
     OVERLAY the driver, records and schema are the overlay's (59 store names, 775 capture names on stdin)
     ROOT data/s/ckpt/campaign
     REPORT data/s/reports/campaign.json
     UNITS 1920
     PAIRS 56
     UNIVERSE 61
     FOUND 59
     ARRAY_SIZES files 775
     CAPTURE_FILES 25 band 31 (L33..L63) dtype <f4 d_model 5120
     CAPTURE_BYTES 12799180800
     HEADER A 128 file 58982528 data 58982400
     HEADER R_A 128 file 14745728 data 14745600
     names: the overlay's state unchanged (296 lines, equal by cmp to place's)
     PASS: names: copyback() finds the wrapper's 59 and array_sizes() its 775, each in its order; the root, the report and the captures' bytes the wrapper's and the note's (a header other than 128 is a finding for the note's section 9, not a FAIL)
  6. fill 0 (234735): exit 0; 4 s by the timestamps; no err file.
     the manifest: 41 paths, 41 of 41 OK in ov_0; sha256 9a2259962d5de14c2aa6a47920a338ade64c82a6f3ec71ef3e04bb89a2cc4b8a
     the hashes file: hashes' output byte for byte; sha256 ec76ae7df6900531e9d18f56bfda60a917809395e22276080c6bd0e30cfa9af1
     the self-test's last line: SELFTEST: ALL PASS (440 of 440)
     < MANIFEST_SHA256=@@MANIFEST_SHA256@@
     < HASHES_SHA256=@@HASHES_SHA256@@
     < SELFTEST_LAST='@@SELFTEST_LAST@@'
     > MANIFEST_SHA256=9a2259962d5de14c2aa6a47920a338ade64c82a6f3ec71ef3e04bb89a2cc4b8a
     > HASHES_SHA256=ec76ae7df6900531e9d18f56bfda60a917809395e22276080c6bd0e30cfa9af1
     > SELFTEST_LAST='SELFTEST: ALL PASS (440 of 440)'
     the filled wrapper: sha256 9aab6774fbe3d17d8c776c4c625eec41f2c0ecb235fb9571302630ed7e21568a, 364 lines
     the set's folder: 10 files, its own alone
     PASS: fill
  7. standin (234742): exit 0; 247 s (d2: 270 s); stderr 0 bytes.
     WORLD: commits ce93a374 610ed6f7; the test wrapper b258758dc19a51ec532bde6a7716393182f0eac2659c5bc45e0c8ed60bb06278; the join a3b554a681726fa3d08cd3dfc8e8260b19512d2d6b11cee66fbb92b7dbae2a70
     CASES chain-null: 92 of 92 as expected
     CASES join-null: 49 of 49 as expected
     PLACE WORLD: the list f696c6177d3696af58c2af28ecfedb2560994258746a4a966a784295bd8463b2 (60), the CAP list 43329ba403acde68fde723c4e7aa8dc604e9a6e9d4687926b418a8d3ce9f0842 (7); repo 8d04971, bare 4ac3fbd
     CASES place-null: 35 of 35 as expected
     PASS: standin (elapsed 247 s)
  8. mutants chain (234758, background): exit 0 by its notice (234787); 2,729 s (d2: 2,912 s), inside the 90
     minutes; stderr 0 bytes.
     MUTANTS chain: 93 KILLED, 0 SURVIVED, 0 ERROR of 93 (+ m00)
     PASS: mutants chain (elapsed 2729 s)
  9. mutants join (234823): exit 0; 76 s (d2: 89 s); stderr 0 bytes.
     MUTANTS join: 54 KILLED, 0 SURVIVED, 0 ERROR of 54 (+ m00)
     PASS: mutants join (elapsed 76 s)
 10. mutants place (234832, background: departure 4): exit 0 by its notice (234854); 644 s (d2: 651 s); stderr 0
     bytes.
     MUTANTS place: 46 KILLED, 0 SURVIVED, 0 ERROR of 46 (+ m00)
     PASS: mutants place (elapsed 644 s)
 11. seal (234874): exit 0; 0 s by the timestamps; no err file. The 59 lines it printed before this one are
     win/raw/seal_out.txt, equal by cmp.
     PASS: seal (59 files)
Step 7's WORLD line holds one of the guard pattern's two size markers, inside the test wrapper's sha256
(b258758d…6278): a run of hex, not a word.

AGAINST THE DRY RUNS AND THE PREDICTIONS
- The manifest 9a225996…4b8a (41 of 41 OK in ov_0; equal by cmp to the prediction from the repository's blobs at
  1c6487c, win/pred/manifest_pred_1c6487c.txt), the hashes file ec76ae7d…9af1 (equal by cmp to set v1's and WK1's)
  and the filled wrapper 9aab6774…568a, 364 lines (its diff from draft/chain_s11_v2.sh, 27600b49…209f, the three
  placeholder lines each way): each the value d0, d1 and d2 printed and the request named.
- The raws against d2's (win/raw against win/test_raw2, by cmp): of the 42 files, 33 equal and 9 differ, each for
  a reason the run carries:
  - five elapsed files: selftest's (d2's stand-in took 0 s), standin's and the three passes';
  - standin_out.txt, lines 1 and 145: the stand-in worlds' commit ids (the chain's two; the placement's repository
    and bare ones), new commits each run, and the test wrapper's sha256 (d2's 2c663fdf…b5e1): the test wrapper is
    the wrapper with its pin block rewritten for its world (standin/cases.sh:7-8). The join's sha256, the
    placement's two lists and every PASS and CASES line are equal;
  - mutants_join_out.txt lines 2, 3, 28 and 29 and mutants_place_out.txt lines 2, 3 and 11: the run folder's name
    (w9 and w9p for d2's t2 and t2p), inside bash's own error text (THE RAWS below);
  - seal_out.txt: d2 sealed test_set2/ and win/test_raw2/ under those names; its hash column differs from W9's at
    exactly the eight sealed files above, and 51 of the 59 are equal.
- The three interpreter steps against the stand-ins the dry runs took (win/dry_standins.sh): selftest_out.txt is
  equal by cmp to W3's window's self-test output on 8c68829 (:23-24): the 441 lines print the same on 1c6487c as on
  8c68829. hashes_out.txt is equal by cmp to WK1's (:25) and to the set's hashes file. names_out.txt is equal by cmp
  to d2's, the predicted lines (:26-44: the draft wrapper's own names block and the predicted figures):
  names_s11.py's first run printed exactly the 846 lines predicted. names_store.txt and names_caps.txt are its 59
  NAME and 775 CAP lines without the prefix (by cmp).
- The four overlay states (place's and the three interpreter steps') are equal by cmp: 8da6b224…a7bc, 296 lines.
- The two places I named for W9's first failure (step 5's first run; step 3's count on 1c6487c's RESULTS.md):
  neither failed.

THE NAMES CHECK (names_out.txt read whole): ROOT data/s/ckpt/campaign; REPORT data/s/reports/campaign.json; UNITS
1920; PAIRS 56; UNIVERSE 61; the 59 NAME lines in the wrapper's order, FOUND 59; the 775 CAP lines in its order;
ARRAY_SIZES files 775; CAPTURE_FILES 25 band 31 (L33..L63) dtype <f4 d_model 5120; CAPTURE_BYTES 12799180800;
HEADER A 128 (file 58982528, data 58982400); HEADER R_A 128 (file 14745728, data 14745600). Both headers are 128,
so there is no finding for note section 9: its figures (set/chain_note_v2.md:342-343) are 12,799,180,800 data
bytes and a header of 128 bytes each, 12,799,280,000 bytes in all (775 x 128 = 99,200 more; 31 of A's arrays at
1,828,458,368 bytes, sitting 1's measure), and section 5's (:222) 12,799,180,800 data bytes.

THE THREE PASSES (their out files read whole; each err file 0 bytes). Each KILLED line names the mutant, the case
that killed it and the exit against the one expected, with the error text where the harness keeps it.
- chain: "m00 (the script unchanged): CASES chain-m00: 92 of 92 as expected", 93 KILLED lines and "MUTANTS chain:
  93 KILLED, 0 SURVIVED, 0 ERROR of 93 (+ m00)"; equal by cmp to d2's.
- join: "m00 (the script unchanged): CASES join-m00: 49 of 49 as expected", 54 KILLED lines and "MUTANTS join: 54
  KILLED, 0 SURVIVED, 0 ERROR of 54 (+ m00)"; d2's but for the run folder's name.
- place: "m00 (the script unchanged): CASES place-m00: 35 of 35 as expected", 46 KILLED lines and "MUTANTS place:
  46 KILLED, 0 SURVIVED, 0 ERROR of 46 (+ m00)"; d2's but for the run folder's name.

THE SEAL: "PASS: seal (59 files)"; win/raw/seal_out.txt, 59 lines, 70a6c5c9…41d6: set/'s ten files (the three the
fill wrote, at the values above, and the seven drafted), draft/'s four, win/'s four, standin/'s eight and 33 of
the raws (its list, win/steps_s11.sh:388-404). The 23 files the window did not write are each at THE FILES'
sha256 (by tool, against the request's lines). Nine raws are outside the seal: seal_out.txt, and the eight
one-line "exit 0" files of the steps whose exit interp_run does not write (check, place, fill, standin, the three
passes and seal, each 28d3b9e8…c320, written by done_ok, :90). My request's step 11 says "(each step's exit and
elapsed files among them)": that is inexact. The seal holds the exit files of steps 3 to 5 (interp_run's, :103
and :107) and the elapsed files of the seven timed steps, as d2 ran it (59 files).

THE RAWS (all 42 read whole; the four overlay states as one, by cmp)
- Identifiers: mutants_join_out.txt lines 2, 3, 28 and 29 and mutants_place_out.txt lines 2, 3 and 11 hold the run
  folder's absolute path, the temporary folder's prefix with the user's name and this session's id: bash's own
  error text, which mutate.sh keeps as each kill's "got" (jm01, jm02, jm27, jm28; pm01, pm02, pm10). d2's twins
  have the same, and my request's departure 4 named the form of 228824; its RAWS section did not name these two
  files. No other of the 59 sealed files holds one (grep -q -F for the home folder's path, the user's name, the
  session id and the temporary folder's prefix). If the two are committed, those seven lines want the path's head
  masked first, as W1b's report had (the PI's item 6: "in rule"), with the seal's sha256s named as the unmasked
  files'; that is for the seat.
- Guard words, over the 59 sealed files (the same lines with and without case): eleven hold one. The window wrote
  eight: my RAWS section's four (set/chain_manifest_v2.txt 2 lines, win/raw/fill_manifest_check.txt 2,
  set/chain_hashes_v2.txt 1, win/raw/hashes_out.txt 1) and your observation 1's four overlay states, 42 lines each
  (in the listing the six guard-word paths and the sixteen stage-name paths; in the sha256 part five and fifteen).
  Three were drafted before the window and are at THE FILES' sha256s: set/chain_cmd_v2.txt (1 line: the launch
  line names the interpreter), win/steps_s11.sh (1: interp_run's line) and win/pred/manifest_pred_1c6487c.txt (2:
  the prediction, equal to the manifest). My RAWS section said I would read its four by the Read tool alone: no
  Bash result in the account's span prints a guard word (THE ACCOUNT).
- The guard pattern's two size markers: nine lines of the sealed files, each inside a 64-hex sha256 (lines 198 and
  231 of each overlay state; standin_out.txt line 1, the test wrapper's), which my RAWS section did not name; and
  seal_out.txt line 44 (names_caps.txt's d3bf6b26…7dbb), which it did.
- The window's other writes are left as it made them: win/tmp/, win/ov_0/, runs/w9/, runs/w9p/.

YOUR THREE OBSERVATIONS
1. Confirmed by count (THE RAWS), with three more among the sealed files: eleven in all.
2. Confirmed: step 4 runs the interpreter by interp_run (win/steps_s11.sh:211), as steps 3 (:198) and 5 (:235) do.
   My STEPS section's step 4 says nothing of it, where step 3 names the venv, step 5 names_s11.py and the other
   steps "no interpreter"; the window's interpreter steps are 3, 4 and 5, as your grant has them and as my dry-run
   section counts them.
3. Confirmed by reading the two records: 226146 (standin/t2_ci128: mkdir, init, add, commit, a symbolic link and a
   check-ignore, with HOME exported to the probe folder) and 226984 (standin/t3_sparse: mkdir, init, the stand-in
   identity by git config in that repository, add -A, commit, a local clone with no checkout, sparse-checkout,
   checkout). Each did a bare cd into its probe folder in the call's own shell; neither names the repository. They
   belong in my request's account and its departure 11, beside 230995 and 232398.

THE REPOSITORY after the window (235178, and again in this report's checks; read-only: a bare git status
--porcelain counted, diff --name-only and --cached --name-only counted, rev-parse of HEAD and origin/main): HEAD
1c6487c, origin/main ac13e4b, 34 porcelain lines, all untracked, nothing staged or modified: the counts at your
grant. No process of steps_s11.sh, mutate.sh, the three cases scripts, names_s11 or d2.sh (pgrep: 0).

THE ACCOUNT, declared: my records 233815 to 235198, from the record after my request's account (233814) to my
call that read the window's step records (235198): the request's last checks and its send, my log after it, the
grant, the window and the reads of its raws. By req/acct_w9.sh and req/tail_scan.sh over that span (235212),
masked, counts and record numbers only: req/acct/acct_233815_235198.txt and req/acct/tail_233815_235198.txt.
130 calls: Bash 68, Read 24, Edit 22, update_plan 8, wrap_up 3, SendMessage 2 (234498, the request; 234882, the
end notice), ToolSearch 2 (234470, SendMessage's schema; 234807, TaskStop's), TaskStop 1 (234815).
- Writes: 18 Edits in scratch and 4 in the memory folder, all 4 after the send (my log, 234540 and 234599;
  MEMORY.md, 234558; a memory note, 234572). Reads: scratch 20, the memory folder 4 (234523, 234542, 234560,
  235055).
- The user's name in 46 calls and 31 results, the session id in 38 calls and 26 results. The calls: the file tools'
  paths alone (22 Edits, 24 Reads; the memory folder's path holds the name, not the id); no Bash input names
  either. The results (each by the tool of its call, jq): 22 Edit results naming their file's path; six Bash
  results, five of them the app's notices with a path (234150, a file I had read was changed; 234760, 234766 and
  234833, background launches; 234955, a large output saved) and one the app's cwd-reset line, with the name alone
  (234903); and four Read results: 235113 and 235115 (the two mutants raws: THE RAWS), 234543 (MEMORY.md, whose
  index names the public repository's owner: the name outside a path) and 234561 (a memory note whose frontmatter
  records the session it was written in: this one's id, outside a path).
- The coordinating session's id: in calls 234498 and 234882 (the two SendMessages' addresses) and in their results,
  234499 and 234883 (with the message ids: the uuid class). The local-id prefix as a word, no id after it: in calls
  233819 and 233826 (awk and jq naming my account's class) and in results 233820, 233835 and 234816 (TaskStop's
  result: the app's task type); the call-id prefix as a word in result 233835 alone (a print quoting my request's
  account).
- Guard words in no call. In results: 234543 (MEMORY.md: guard words and the interpreter's name in its index
  lines) and 234926, 234928 and 234930 (the Read tool on fill_manifest_check.txt, hashes_out.txt and
  place_ovstate.txt). Size markers unbracketed in calls: 234498 (the request: one inside a digest, declared there)
  and 235154 (departure 5).
- The transcript read by Bash in 12 calls: my request's last checks (233826, 233841, 233848, 234330, 234337,
  234359, 234425, 234492: its account's slices and records, masked), the sent copy's extraction and cmp (234515),
  the search for my MEMORY.md count among my calls (234592, which found 234574), the nine raws outside the seal
  hashed with the account tools' heads printed by sed (235184: their text names the transcript), and the step
  records' table with your observation 3's two records (235198).
- The memory folder through Bash: 234574 (departure 2).
- tail_scan.sh: error flags at 233879 and 234127 (each a final count of 0, its grep's exit 1); slip markers in
  233864 and 234493 (prints of earlier records' text, masked: quotes), 234663 (a grep print of cases.sh's case
  c57, whose text holds "refused"), 234955 (the self-test's lines in the large-output preview) and 235066 (the
  diff of the kill lines against d2's: bash's own text in the raws); git: 234144, 234235 and 234248 (my request's
  after-line; 234248 is departure 1), 234425 (a scan's section names; no git ran), 234636 and 234662 (grep
  patterns over scratch scripts; no git ran) and 235178 (above); TaskStop 234815; "rm " in 234425 alone, inside an
  awk pattern; no bracketed pathspec.
- After 235198, for the next account: the account tools' run (235212); my checks of the flagged records and of
  this report's facts (records, cmp, the name classes by tool: report/verify_facts.sh, read-only); the report's
  build (235296: report/build_steps.sh, whose two BSD sed calls took "--" for a file and printed "sed: --: No such
  file or directory" four times, its files right); and this report's checks and send.

Departures, each inert by my reading; the seat classes them:
1. 234248 (before the send): git ls-tree -r of 1c6487c over results/raw/ with a format of object id and path, its
   output filtered by grep to the blob id of my place request (lock10/req/request_place_v1.md), to find it among
   the raws 1c6487c committed; item 1 lists ls-tree --name-only. My request's after-line named it.
2. 234574 (after the send): two awk counts over MEMORY.md, its lines and bytes, counts alone printed, one file
   named, no glob; the memory folder is for the file tools.
3. In the window: step 8's deadline timer, a background sleep of 5,400 s (234765; it printed nothing and read
   nothing), so that your grant's 90 minutes would wake me; stopped by its id (234815) when step 8 ended at
   2,729 s, TaskStop's schema loaded first (234807). Not a step: my own process.
4. In the window: step 10 (234832) in the background, where my STEPS wrote "background" of step 8 alone; its text
   as written. The tool's foreground limit is 600 s and d2's step 10 took 651 s (W9's: 644 s). End-waited on its
   task's notice alone (234854); its output file read after it, masked (234860).
5. After the window: 235154, the guard pattern's two size markers unbracketed in an awk regex (the scan for the
   markers' places in the raws); every pattern since brackets them.
6. After the window: 235112 and 235114, the Read tool on mutants_join_out.txt and mutants_place_out.txt: their
   seven path lines printed unmasked in the results (235113, 235115), the class of my request's departure 4
   (228824).

FOR THE SEAT'S READ of the request, from this report: the eleven guard-word files and the two raws with the
temporary path (THE RAWS); step 11's inexact parenthetical (THE SEAL); your observations 2 and 3 (above).

The set is frozen at the seal; a change is a v3 under new names. The push of 1ed724a and 1c6487c stays the PI's
word (item 8); I have pushed nothing.
