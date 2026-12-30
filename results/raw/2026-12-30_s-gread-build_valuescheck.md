# s step 12 — G-READ-s's tool: the values-checks of its entry, what its self-test does not hold, and the coordinating session's own runs. PI date 2026-12-30.

*Three checks, each by a subagent of Code's, read-only, given the entry's draft and its sources; none wrote a file.
The first two were given no earlier report. Each found the tool itself short of the seat's raw, and the tool was
changed after each. The third read the entry on the tool as committed, with this raw in draft, and found no
departure of the tool from the seat's raw. The reports are whole below, their scratch paths shortened to `C/` and
their lines wrapped; their line numbers of the entry, and of this raw, are those drafts'.*

## §1 The first check's report

On the draft of 61 lines, `5e264d0c…bec7`, for the build's version `020a4e37…94ea`, which was never committed.

(1) CHECKED: 112 claims, entry and message; FINDINGS: 8

(2) entry.md 5e264d0c…bec7, 61 lines

(3) FINDINGS

1. WRONG, and the PI's item 4 turns on it. l. 12-13: "It names no departure, and the coordinating session, which read
   the tool whole, found none." The seat's raw, R21 (l. 101-102), says: "The FAILED line names what was removed." The
   tool's does not. s_gread.py removes its own file at 441-448 and 747-752, re-raises, and prints the cause alone
   (768, 771), for example "OSError: Input/output error" (mutation raw l. 350). If the removal itself fails, that is
   passed over too (446-447, 750-751), so exit 1 can leave a file the line does not mention, against l. 31-32 "with no
   artifact". n-build's report does not raise it. Item 4 (routing l. 25): "Otherwise a short block to the seat first."
   New wording alone does not settle this. If the seat lets it stand: "It names no departure. The coordinating session
   found one difference: the raw's R21 has "The FAILED line names what was removed", and the tool's gives the cause
   alone; the seat lets it stand."

2. Loose. l. 51-52: "the tool's own peak at full width … it is 713 MiB". That run had no fits (flow.out l. 20), so the
   figure leaves the classifier out; the block expects about 1 GiB with it (l. 84). In these files k's classifier runs
   inside the tool only at width 8 (self-test raw l. 16, 129-132). Replace "it is 713 MiB" with "without the fits it
   is 713 MiB", and after "(§2)" add "; the two together were not measured".

3. Loose, a difference not told. l. 53-54: "the self-test's largest part at 1,116 MiB" is the run of record's part 2.
   The same part in the coordinating session's run peaked at 1,293,254,656 bytes, 1,233 MiB (coord_p2.err l. 2). Add
   "in the run of record, 1,233 MiB in the coordinating session's".

4. Loose. l. 34-35: "no list's path and no fill slot stands in the tool's bytes above its self-test". The check
   searches the bytes for list paths only. For fill slots it asks that two names, LISTS and LISTS_FROM, are not module
   globals (s_gread.py:1379). My own search of the bytes found neither. Replace with "no list's path stands in the
   tool's bytes above its self-test, and that the names LISTS and LISTS_FROM are gone".

5. Loose. l. 22: "(the seat's Q3)". Question 3 is n-build's (block §5, l. 200); the seat ruled it. Another seat raw
   has questions of its own ("the seat's Q4", block l. 3), so a reader can go to the wrong file. Replace with
   "(question 3, as the seat ruled it)".

6. Cosmetic. l. 36: "(2) The commit comes before the close, with the admit." The term (l. 110-113) is that it "no
   longer waits for the close", and comes "before the close if the build is done by then". Replace with "(2) The
   commit does not wait for the close, and carries the admit."

7. Cosmetic. l. 38: "each has mutants that it kills". For the recomputed medians and state, the raw shows this for the
   medians (a_bm30, n_bm, n_cm). The state's mutant, n_state, dies in part 5 at another check (mutation raw l.
   649-651). After "lines alone" add "(mutants of the medians)".

8. Cosmetic. l. 28-29: the seat wants "the window's command" in this entry (l. 125-126). The report's (l. 34) also
   sets TMPDIR and uses nohup and the venv's python. After "runs the command" add "with the venv's python and `TMPDIR`
   set, under `nohup`,".

(4) FOUND RIGHT
- Hashes and counts: the tool's sha256, all eight short ones, 2,323 lines, 134,929 bytes; the four raws added at
  6eaeef1 (git_facts).
- Quotations word for word: "Route as given", item 4, "what changed". References: proposal l. 84 and §8 step 12,
  LOCK-s v1.1 §4 (l. 297), WORKFLOW §4 and §6, the raw's §4.
- What it computes, and the command: order, repeat check, seeds, folds, band, comparator, gread_state, list checks and
  exit codes, as the functions and both probes have them. 24 × 31 = 744; 31 × 201 = 6,231.
- Self-test: 22+10+3+22+97 = 154, none failing. The coordinating session's 154 have the same names in the same order,
  each part building its own fixtures.
- Mutation pass: 164 mutants, 51+15+12+85 = 163 killed; w_mode left, its account matching s_gread.py:427-431. Term 3,
  each with the case's own check among the failing lines: r2_floor1, q4b; g_str, x_groups; c_fin, inf_ok; a_bm30,
  n_bm, n_cm; rep_none, rep_run.
- Figures: 713, 613 and 1,116 MiB; 7.6 h and 7.4 h.
- .gitignore: three lines, after 452. Only G-READ-s.json is newly admitted; l. 450 still catches the temporary and any
  other new file.
- Form: longest line 118; no clock time, money, address, home path or name. The message holds.

(5) COULD NOT CHECK: that the coordinating session read the tool whole; its overlay, and which tool bytes it ran (its
    outputs name neither); that the flow's arrays were zeros (stated nowhere in C); the steps script, and that the
    window's output folder is outside the repository; "nothing of the campaign opened" and "Departures: none" beyond
    what these files show; what the window will do.

(6) All seven checks completed in full, within the limits in (5). I wrote no file; the app saved two oversized
    displays of the mutation raw outside C, which I did not open.

## §2 The second check's report

On the draft of 82 lines, `4ec3ab3a…c48b`, for the build's version `f5cfb2e0…e012`, which was never committed.

(1) CHECKED: 129 claims, and the ruling sentence by sentence; FINDINGS: 17 (6 on the tool against the ruling, 11 on
    the entry).

(2) entry.md 4ec3ab3a…c48b, 82 lines. msg.txt and status.txt: no finding.

(3) THE TOOL AGAINST THE RULING (check 4; lines after ":" are s_gread.py's)

T1. Seat raw §3, R21 (L101–102), "The FAILED line names what was removed." Done for refusals and errors, not for an
interrupt during the write or the read-back: the file is removed (:452–456, :762–764), no FAILED line is printed
(:781–786 catch SystemExit and Exception alone), and the exit is Python's, not the tool's 1. The sentence makes no
exception; n-build has it "Not tested and not decided" (report L77). steps.sh launches the run detached (L147–149), so
it is unlikely there.
T2. R14 (block L164–165), sentinels in "the restricted read's probabilities and pick": none in the pick (:953–955,
:1357–1360). Self-test only; the check on the fields read (:1637–1640) would catch a read of it.
T3. Seat raw §3, R1 (L83–84), "by the sha256 the end line prints": the end line prints the state alone (:761); the
sha256 is on the line before (:759–760), as R11 has it (block L144–145). Cosmetic: the ruling's two sentences differ;
the tie holds.
T4. R14 (block L163–164), "a refusal over a record prints a field path alone": gather's own prints the record's kind
(:334), and load_campaign's cross-record refusals a sentence with the read's number (s_analyze.py:1662–1734). No blind
value in either. Arguable.
T5. R1 (block L91–92), the settings, "its stdout prints them": k's seed 7, 300 iterations, 0.1 and 0.01 are not
printed, only the sha256 of the table that pins their file (:582–584). Arguable.
T6. R9 (block L134), "a crash or a stop leaves no artifact": a kill between the rename (:449) and the read-back (:754)
would leave one, unchecked. Arguable.

None changes a number, a state, a pin or the artifact's bytes. Every other sentence on the tool in §1, §3, §4, R1–R21
and the block's §4 is carried out. To the letter, the brief's "none" is not met; T1 is the one that bears on a run. If
it counts as a departure, the routing's item 4 (L25) asks for a short block to the seat first.

THE ENTRY

1. L53–54 "hold the FAILED line's words on a removal and the removal itself". WRONG. The self-test removes nothing
   (self-test raw L55–56; a recorder replaces unlink, :2349). Of the eight, three record a removal, three make it
   fail, one has none to make, one holds the tool's unlink to the os's. → "Eight of the checks are on R21: seven hold
   the FAILED line to the removals the tool asks for, which the self-test records and never makes; one holds the
   tool's unlink to the os's."
2. L63 "two made-up lists committed there". WRONG, small: three (wire_script.txt L8–9, wire_test.txt L1–3). → "three".
3. L59–60 "finds it as the reading has it", L17 "finds no other". WRONG at R14's pick, by n-build's own item 16
   (report L82); see T1 too. → L60 add "but for R14's pick, a label that holds no sentinel"; L17 "finds no other but
   the two named below (R14's pick, an interrupt)".
4. L12 "The report is in and names no departure." LOOSE. Its only such sentence is "Nothing departs from WORKFLOW
   v2.0" (L1). Item 4 asks about the raw, on which it says nothing outright. → "The report is in; it says that nothing
   departs from WORKFLOW v2.0, and lists what follows on the raw."
5. L9–13. LOOSE, omission: the quotation stops before item 4's next sentence, "Otherwise a short block to the seat
   first.", though L13 reports a departure. → add it, and say whether the seat was told.
6. L60–61, the interrupt. LOOSE, omission: true of the code, but "not decided" and the exit (T1) are left out. → add
   "It does not end in the tool's exit 1, and n-build's report leaves it undecided."
7. L57 "and lists none without its line in the tool". LOOSE: not n-build's words; its report has a group "Not tool
   behaviour" (L94–98). → "and lists what has no check, or only part of one."
8. L64 "It passed every pin". LOOSE: the pins on the identity's lock, package and band (:643–648) come after the
   store. → "every pin that comes before the store".
9. L52–53. LOOSE, omission: the stand-in arrays are 8 wide (self-test raw L16), and k's classifier runs in parts 1 and
   3 alone (:1552, :1656), a recorder in its place elsewhere (:1340). → add "8 wide, k's classifier itself in parts 1
   and 3 alone".
10. L15 "only that line and the docstrings on it changed". LOOSE: +34 −20, with a new function, a list in State and an
    argument of write_artifact (tool_change.diff). → "only what writes that line, and the docstrings on it, changed".
11. L58 "that a change to part of the sentence would pass". COSMETIC: the change is to the tool (report L59). → "that
    would still pass with part of the sentence broken in the tool".

(4) RIGHT
- Every sha256, line and byte count, date, quotation, and commit 6eaeef1 with its files (git_facts.txt).
- "What it computes", "The command": :538–765, both probe.py at the tool's pins, gread_state (s_analyze.py:803–812),
  steps.sh L146–149. 24×31 = 744; 31×201 = 6,231.
- Terms 1–4. The tool's 16 sha256s above its self-test are the analyzer's, the lock's, the package's and 13 modules';
  none is the close's.
- Self-test: 22+10+3+22+100 = 157, no FAIL; coord_p1–p5 the same names in the same order.
- Mutation pass: 175; 52+15+12+95 = 174 killed; w_mode rightly described (:438–442); the null mutant first.
- Term 3, mutants by name: r2_floor1, q4b; g_str, x_groups; c_fin, inf_ok; a_bm30, n_bm, n_cm; rep_none, rep_run;
  n_state killed elsewhere, as said.
- n-build's 2, 19 and 3; the wire test's nine cases, five on the captures' list.
- 703, 1,114 and 1,187 MiB from the runs; 613 MiB, 7.6 h and 7.4 h from the block's §2.
- .gitignore: +3 −0 after L452, R6's lines exactly; the .tmp and other new files stay ignored.
- Form: longest line 118 characters; nothing forbidden.

(5) NOT CHECKED
- schema.py, records.py, discrim.py, resume.py, keys.py, ADDENDUM-n1 and the dated note are not in the folder; I took
  what rests on them from the seat and the block.
- The coordinating session's own reading; whether the seat was sent a block; earlier builds.
- The runs were read as logs, not repeated.

(6) Checks 1, 2, 3, 5, 6 and 7 completed in full; check 4 in full but for what (5) names.

## §3 The third check's report

On the draft of 102 lines, `d71fca2e…2093`, on the tool as committed, `d19898d3…6595`.

(1) CHECKED: 199 claims (entry, message, paths, the raw's §4 to §6); FINDINGS: 13, none on a number, a hash or a
    quotation.

(2) entry.md d71fca2e…2093, 102 lines (the last blank).

THE TOOL AGAINST THE SEAT'S RAW: I read every changed line (+52 −25 from s_gread_before.py; the diff from
s_gread_ruled.py too) against the raw's §1, §3, §4 and the readings. No departure from the raw's own words found.

(3) FINDINGS

1. LOOSE; bears on the window. Entry l.17–20, "An interruption ended with no FAILED line … changed at each": only the
   keyboard's interrupt changed (s_gread.py:809). A kill still prints none (nbuild_report.md l.84), and in the window
   that interrupt is ignored (steps.sh 152–154). → l.17 "An interrupt from the keyboard ended with no FAILED line,
   where term 4 counts an interruption among that line's causes."; l.30 "…ignored, so there only a kill stops the run,
   and a kill prints no FAILED line."

2. LOOSE; a fifth place. Entry l.27–29: an error in the imports ends in a traceback, exit 1, no FAILED line
   (s_gread.py:48–55; nbuild_report.md l.112), where R19 has "any other error at any point". It stood so in
   s_gread_ruled.py, and vc_raw_draft.md l.289–297 says the entry names it. "a failure's lines" also omits a REFUSED
   line, and the sentence misreads without a comma. → "in the moment a refusal's or a failure's lines print, or after
   the last line, ends in Python's own exit, as an error in the imports does, with exit 1." A failed removal, against
   R7's, R19's and R21's "no artifact", is told at l.50–51 but not counted.

3. LOOSE; omission. Entry l.22, "each as the tool stood when the seat ruled": the seat read the blocks, not the tool
   (self-test's raw l.32), and addition 1 l.9 has "Each reading is the tool as it stands". Of the four, the blocks
   tell only the schema error (R18). → add "; the seat read the readings, not the tool, and they tell only the second
   (R18)".

4. LOOSE. Entry l.13–14, "and the readings … finds the same": reads as no departure from the readings either, against
   l.22. → "and finds the same of the raw's words; the readings say more at four places, below."

5. WRONG, small. Raw §5, l.306, "Each place is as its reading has it, with the limit named at 11": not at 16 or 20
   (l.264, 271–273; entry l.80). → "…, but for 11, 16 and 20, which the entry names." Item 20, l.337, "wherever it is
   raised" → "wherever the run raises it, outside (a) to (c)".

6. WRONG, small. Raw §4, l.215, "Gone with the sentence": the entry has the check's words (l.78–79). → "Taken, in the
   check's words."

7. LOOSE. Entry l.76: the audit read an earlier version; n-build re-read against the later changes (nbuild_report.md
   l.64). → "n-build's audit held R1 to R21 and the raw to an earlier version, and its list, brought up to this one,
   gives what has no check, or only part of one:"

8. LOOSE. Entry l.56, "`LISTS` and `LISTS_FROM`, the pins …": only `LISTS` was to be filled; `LISTS_FROM` chose the
   form (s_gread_ruled.py:118–121). → "that `LISTS`, the pins …, and its switch `LISTS_FROM` are gone".

9. COSMETIC. Entry l.25–26: a field or type error prints "SchemaError at record", no name (schema.py:396–408); other
   refusals also give a direction, a session, a read's number (s_analyze.py:1718–1733). → "prints the read's name or
   nothing (R18), other refusals an arm, a direction, a session, a kind or a place in the run order".

10. COSMETIC. Entry l.49, "A failure in the write": the read-back too (s_gread.py:783–785). → "in the write or the
    read-back".

11. COSMETIC. Entry l.60, "an AUC at one session and at two": at one there is none. → "no AUC at one session, one at
    two".

12. COSMETIC. status.txt and msg.txt omit the values-check's raw, which the entry cites (l.79, 83). → add it to both.

13. COSMETIC. vc_raw_draft.md: 12 lines over 118 characters (1, 370, 371, 374–378, 387, 388, 390, 391). → wrap.

(4) RIGHT
- Every hash, count, date, commit and quotation (git_facts.txt). The five parts' outputs and the mutation report
  rebuild from the raws to their stated sha256s.
- The four places: true of the committed and the ruled file; none in the raw's own words; no measured value printed.
- Self-test: 22+12+3+22+105 = 164, no FAIL; coord_p1–p5 the same names; seven, one, five and two as said.
- Mutation pass: 52+18+11+108 = 189 of 190; w_mode as described; term 3's mutants by name.
- Computation, command, four terms, steps.sh, wire_test.txt; 1,143, 1,184, 704, 613 MiB; 7.6 and 7.4 h.
- .gitignore: +3 −0 after l.452; only G-READ-s.json newly admitted.
- Raw §5: the list equals nbuild_report.md l.64–114; the line numbers hold. §6 equals coord_run.log and wire_test.txt.
- Form: entry's longest line 118; nothing forbidden.

(5) NOT CHECKED
- Version d42aa270…2437 and §6's last output are not in C; "silent, or wrong" rests on the raw.
- No run in C times the write ("milliseconds", l.52) or shows the launch's ignored interrupt.
- resume.py, keys.py, base.py: not in C.
- The coordinating session's reading; that no block was sent; that nothing was opened; the window to come.
- Runs were read as logs. The app saved one oversized display outside C; I did not open it.

(6) All seven checks completed in full, within (5).

## §4 What Code did with each finding

The first check, by its numbers.

1. The tool was changed. Its FAILED line now names each file it removed, or says that the file is still there and why.
2. Taken: "without the fits", and "the two together were not measured".
3. Taken: both sessions' peaks are given.
4. Taken: the sentence says what the check looks for, the lists' paths in the bytes and the two names.
5. Taken: "question 3, as the seat ruled it".
6. Taken, in the check's words.
7. Taken: the medians' mutants are named as such, and the state's as killed at another check.
8. Taken: the venv's python, `TMPDIR` and `nohup`.

The second check, on the tool.

- T1. The tool was changed. An interrupt from the keyboard now ends in the FAILED line and in exit 1. The raw's term 4
  has an interruption among that line's causes. n-build then named a corner left open, an interrupt inside a removal,
  and the coordinating session one beside it, by a real signal as the rename returned: the line said that the
  temporary was still there, and it was not. The tool was changed once more: from the write on it ignores the
  interrupt, so none can land between a file and its record.
- T3. The tool was changed. Its end line now prints the state and the artifact's sha256 (the raw's §3, R1).
- T5. The tool was changed. Its head now prints the settings of k's classifier too: the raw's §3, R1 has "The
  settings" in the head's lines, and they can be read as settings.
- T2, T4, T6. The tool was left as it is. In each a reading's words say more than the tool does, and the raw's own
  words do not have it. By a comparison of the two files, each stands in the tool as committed as it stood in the
  build when the seat ruled (`81492355…bdeb`). The entry names the three, and a fourth that n-build
  found on the version committed: an interrupt from the keyboard before `run` begins, as a failure's lines print, or
  after the last line.

The second check, on the entry.

1. Taken: the checks on the FAILED line are counted by what they hold, and the removals are recorded, never made.
2. Taken: three lists.
3. Taken: the entry names the places above and says "but for the four".
4. Taken: the report on the version committed has its own sentence on the raw, and the entry gives it.
5. Taken: item 4 is quoted with its second sentence, and the entry says why no block went to the seat.
6. Gone with T1.
7. Taken, in the check's words.
8. Taken: "every pin that comes before the store".
9. Taken: the width of the stand-ins, and where k's classifier itself runs.
10. Gone: the entry now names the changes instead.
11. Taken, in the check's words.

The third check, by its numbers.

1. Taken: the entry names the keyboard's interrupt, and says that in the window an interruption is a kill, which
   prints no FAILED line.
2. Taken: an error in the imports, a refusal's lines and a failed removal are now in the entry's four places.
3. Taken: the entry says that the seat had the readings and not the tool, and that of the four they tell only the
   second.
4. Taken.
5. Taken, in §5 below, at its first lines and at 11, 16 and 20.
6. Taken, in the second check's 11 above.
7. Taken.
8. Taken.
9. Taken: "no more than the read's name", and the longer list of what other refusals give.
10. Taken.
11. Taken.
12. Taken: the commit's message and its paths have this raw.
13. Left: the lines over 118 characters are this raw's heading and outputs, which stand whole.

One change was not asked for: the check could not confirm that the write "takes milliseconds", and the entry no longer
says how long it takes. The corrections that followed the third check were not put to a fourth.

## §5 What the self-test does not hold

n-build's list, whole, as its report to the coordinating session has it:

v7's audit agent read the block, addition 1 and the seat's raw against v7, sentence by sentence. For v8 and v9 I
re-read all three against the changes, and I checked every item below against v9's code and the mutant index. "Partly"
means a check exists, but a mutant on the named clause would still pass. Items 3, 11 and 20 changed since v7. The last
section is new: the places left as built, which the entry names.

**No check at all:**
1. **R5:** "never by listing the folder". The tool opens each array by name, and its one listing is the store's. But
   GR13's guard covers only the real folders, so a version that listed the fixtures' staging folder would pass.
2. **R8:** "no text sets threads or determinism". This is an absence, and nothing checks for it.

**Checked only in part:**
3. **R1 and R11, the head's lines.** The PROBE line is now checked whole, k's classifier's settings included (seed 7,
   300 iterations, rate 0.1, L2 0.01, read from its module), and so is the end line with the artifact's sha256. The
   other head lines are still matched by their first word: the sha256s on TOOL, ANALYZER, LOCK and PACKAGE, the
   identity's on STORE, and every ms value are unchecked.
4. **R5 and R16, "held by sha256 … before it is read".** The order is untested: with it swapped, the fixtures give the
   same refusals.
5. **R5 and R16, "(capacity, 5,120)".** No fixture has a wrong row count.
6. **R5 (Q3) and R20, the two lists.** Their checks run in one loop, and every case refuses the list of record first,
   so the captures' list is never the one refused (its form, sha256, HEAD's bytes, a link). "Before the store or an
   array is read" is untested.
7. **R5 as ruled, "no value the close supplies".** A list's sha256 typed in as a bare constant would pass.
8. **R6, "fsynced and renamed".** The check sees the file's fsync come before the folder's, not before the rename.
9. **R6, "read back and checked again".** Only the "not the one computed" case is run.
   - The sha256 comparison could fire alone (bytes that parse equal) and is untested.
   - The analyzer's re-checks repeat lines 765–767 (v7's 744–746) on equal data, so they cannot fire alone.
10. **R8, the five thread variables.** The check loops over the tool's own list, so a name dropped from it passes. The
    BLAS name is checked only as the text "(BLAS ".
11. **R9, "a crash or a stop leaves no artifact".** No check sees a file written elsewhere during a run.
    - A stop by SIGINT is decided and tested with real signals. Before the write it gives "G-READ-s FAILED:
      KeyboardInterrupt", exit 1 and no artifact. From just before the temporary file is made until the run's last
      line, SIGINT is ignored, and the run ends as it would have.
    - The hold's start is checked only in part. No check sends a signal between the temporary file's making and the
      rename, so a version that began the hold just after the open would pass. Without the hold there, a SIGINT as the
      open returns would leave the temporary file on disk, unnamed and not removed (R21). v9 begins the hold before
      the open.
    - A kill (SIGTERM, SIGKILL) is not tested, and SIGTERM is as built. A kill between the rename and the read-back
      leaves the artifact: one of the places left as built, below.
12. **R11, "printed before the artifact is written".** Only the order of the printed lines is checked.
13. **R11, "no single layer's AUC is printed".** Text added inside an existing line would pass.
14. **R12, "the tool at HEAD's committed bytes"** (and the same check for LOCK-s.md and the lists). The two git
    readers never run in the self-test; part 1 checks only that they are wired in.
15. **R12, n's seeds.** The refusal case changes `CV_SEED` alone.
16. **R14, sentinels "in … pick among them".** The pick itself holds no sentinel, because it is a label that
    `check_record` holds as the argmax. A read of the pick is caught by the field-log check, not by a sentinel. It is
    left as built, below.
17. **R15, rows "of an arm or a direction with no AUC".** No bad row is ever planted in one.
18. **R16, "its form held again"** at the second read. No case changes an array's form between the two reads.
19. **R19, REFUSED until "the comparator's first fit".** No refusal is raised during the comparator's fits, so setting
    the flag at A's first fit instead would pass.
20. **R19, "any other error at any point".** An interruption before the primary fits is now tested: a real SIGINT at
    the repeat check's last fit gives FAILED, never REFUSED. An ordinary error before the fits is still untested
    alone. Places (a) to (c) below are where a SIGINT falls outside R19's words.
21. **R20, "a link leads to its folder".** Only the store's last path component is ever made a link.

**Unsure:**
- **R5's "first".** Whether the store files are hashed before `load_campaign` reads them is tested only if
  `load_campaign` doesn't itself refuse the doubled final newline; I did not establish which.
- **R6, the JSON form.** It is the analyzer's `json_text`, checked by byte equality. The NaN case accepts any FAILED
  line, so which check refuses the NaN is not pinned.
- **R8, "one process".** It has no check of its own; the fit recorder's call count is an indirect one.

**Not tool behaviour:**
- R5's "no second self-test"; R6's admit; R8's interpreter, nice and caffeinate; R9's restart in a new window.
- R10's, R13's, R15's, R16's, R19's and R21's history and rationale sentences; R18's alternative, which was not taken.
- The clauses on k's folds, the analyzer's reader, "VERDICTS reads the same" and the comparison with n.
- R9's twice-run sentence and R17's eleven, which describe the self-test; R17's now covers all fourteen.

**Left as built; the entry names them:**
- **R14's pick** (item 16).
- **R14's "a field path alone".** A refusal over a record prints the record's read in the analyzer's own form (R18,
  "As built"), not a field path.
- **R9, a kill between the rename and the read-back.** It leaves the artifact at its path, not read back.
- **(a) to (c): a SIGINT in a run started in the foreground, outside the hold.** They touch the readings' R7 and R19,
  not the raw's own words. The window's launch starts Python with SIGINT ignored, so none of them can arise there.
  - **(a) Before the run begins** (the imports, about 0.1 s, and the argument check): Python's own exit by SIGINT, a
    traceback, and no G-READ-s line. An import error is the same with exit 1, as built since v4.
  - **(b) In a run that never reached the write**, while it prints its REFUSED or FAILED line or the warnings line
    after it: Python's own exit, not 1 (R7), and no FAILED line naming the interruption (R19's "at any point"). It
    lasts microseconds.
  - **(c) After the run has put the handler back** (its return, main's, `sys.exit`): Python's own exit after all of
    the run's lines. A complete run's artifact is whole and checked, but the exit is not 0 (R7). It lasts
    microseconds, and it follows from putting the handler back.

**What the coordinating session read in the code**, by the list's numbers; the lines are `scripts/s_gread.py`'s, all
above the self-test. Each place is as its reading has it, but for 11, 16 and 20, which the entry names.

1. The one directory listing is the store's (644). The arrays are opened by the names of `capture_names()` and of the
   contrast (376–387, 405–410).
2. No line sets the environment, a thread count or a determinism flag; the environment line reads the five variables
   (545–553).
3. Each head line prints a value just measured and held, or a constant equal to it (581, 589, 594, 598, 607, 670).
4. A store file is held to its sha256 (653) before `load_campaign` (656); an array to its own (383) before it is
   opened (387).
5. The shape is held at 362, with the stage's own capacity and the width 5,120 (387, 410).
6. Both lists pass the same lines (613–624), before the store (641). In §6 the command refuses on the captures' list
   alone, five ways.
7. Sixteen sha256s stand there: the analyzer's, LOCK-s.md's and thirteen modules', each equal to the file at HEAD, and
   the s package's of LOCK-s v1.1 §4. No list's date, path or sha256.
8. The temporary's fsync (451) comes before the rename (454).
9. The read-back compares the content and the sha256 and runs the analyzer's checks again (775–778).
10. The five variables are listed at 110–111.
11. Only 447–454 writes, and the hold begins before it (446). A stop before the rename leaves at most the temporary,
    at which the next run refuses (574). A kill in the moment after the rename would leave the artifact whole, not yet
    read back and with no end line; so would a failure whose removal fails too, and the FAILED line then says so
    (423–430).
12. The result line (748) comes before the write (773).
13. The run's own lines (722, 727, 740, 748, 780, 782) hold the medians, the largest and counts, and no single layer's
    AUC.
14. In §6 the two git readers (157–165) run for real.
15. The three pins are compared as one (605).
16. `take` reads the eight fields of a record (303–309), and nothing else there reads a record but `gather`'s look at
    its arm. The pick is not among the eight; the stand-in's holds no sentinel, as the entry has it.
17. Every capture record's row is held to its `sha16` (389–392); finiteness is held on the used rows (393–395), and an
    arm with no AUC has none (324).
18. The second read opens an array by the same function as the first (410).
19. `fitting` is set (731) before the comparator's first fit (735).
20. Any other error, and an interruption, prints FAILED wherever the run raises it (809–810), outside n-build's (a)
    to (c).
21. A link at any step from the repository's root to the store's folder refuses (217–223, 642).

Of the three left open: the store files' sha256s come first, as at 4; the artifact's text is the analyzer's
`json_text` (771), which sorts the keys, indents by one space, refuses a non-finite number and ends with a newline;
and the only other program the tool starts is `git show` (159).

## §6 The coordinating session's own runs

The self-test on the tool as committed, its five parts side by side on an overlay of HEAD, each on fixtures it built
itself.

```text
the tool: sha256 d19898d3f010e20f389815bf8590dbf5862808c9d07f8247438104f5e6166595, 2536 lines
overlay of 2fcfc2c: 123 files, the tool among them
part 1: exit 0, 22 ok, 0 FAIL, 14.75 s, 547749888 bytes; SELFTEST s_gread: 22 of 22 checks passed; parts [1]; PASS
part 2: exit 0, 12 ok, 0 FAIL, 30.69 s, 1242021888 bytes; SELFTEST s_gread: 12 of 12 checks passed; parts [2]; PASS
part 3: exit 0, 3 ok, 0 FAIL, 39.27 s, 543326208 bytes; SELFTEST s_gread: 3 of 3 checks passed; parts [3]; PASS
part 4: exit 0, 22 ok, 0 FAIL, 44.30 s, 542539776 bytes; SELFTEST s_gread: 22 of 22 checks passed; parts [4]; PASS
part 5: exit 0, 105 ok, 0 FAIL, 54.08 s, 796360704 bytes; SELFTEST s_gread: 105 of 105 checks passed; parts [5]; PASS
MY RUN PASS: 164 checks
```

The command itself in a clone of the repository without the campaign's data, with the tool and made-up lists committed
there (three lists, one of them a line short). Each line is one invocation: how many lines it printed before its last,
and the last. Each exited 1, printed nothing on its errors and left no artifact and no temporary.

```text
2026-12-31_s-s11-chain-v3_campaign_list.sha256 60 4ef2fe4e97039a73fa8938ae753fef8d0c2f7391
2026-12-31_s-s11-chain-v3_captures_list.sha256 775 f0da072984bf4493dfc8530f8baa9b36504192f
2026-12-30_s-s11-chain-v3_captures_list.sha256 774 982648077d2742c052048cbf0c6ee5de8dd7207
ok   all_pins: 9 lines, then: G-READ-s REFUSED: the store is absent, not a folder, or reached through a link (R5)
ok   no_lists: 0 lines, then: G-READ-s REFUSED: run --campaign-list PATH SHA256 --captures-list PATH SHA256 (R5; Q3)
ok   campaign_sha: 7 lines, then: G-READ-s REFUSED: the list of record results/raw/2026-12-31_s-s11-chain-v3_campaign_list.sha256 is absent, not HEAD's committed bytes, or not at the sha256 the command gives (R5)
ok   captures_sha: 7 lines, then: G-READ-s REFUSED: the captures' list results/raw/2026-12-31_s-s11-chain-v3_captures_list.sha256 is absent, not HEAD's committed bytes, or not at the sha256 the command gives (R5)
ok   captures_form: 7 lines, then: G-READ-s REFUSED: the captures' list's path or sha256 is not of its form (R5; Q3)
ok   captures_short: 7 lines, then: G-READ-s REFUSED: the captures' list names 774 of the 775 arrays (R5; §4)
ok   captures_not_head: 7 lines, then: G-READ-s REFUSED: the captures' list results/raw/2026-12-31_s-s11-chain-v3_captures_list.sha256 is absent, not HEAD's committed bytes, or not at the sha256 the command gives (R5)
ok   captures_link: 7 lines, then: G-READ-s REFUSED: the captures' list results/raw/2026-12-31_s-s11-chain-v3_captures_list.sha256 is absent, not HEAD's committed bytes, or not at the sha256 the command gives (R5)
ok   tool_edited: 1 lines, then: G-READ-s REFUSED: G-READ-s runs only the committed tool: scripts/s_gread.py is not HEAD's committed bytes (R12)
ok   lock_edited: 3 lines, then: G-READ-s REFUSED: LOCK-s.md is absent, not HEAD's committed bytes, or not LOCK-s v1.1's (R12)
ok   all_pins_again: 9 lines, then: G-READ-s REFUSED: the store is absent, not a folder, or reached through a link (R5)
WIRE TEST OK
```

The write alone, on a made-up text, with a real SIGINT sent as the rename returns, and as a removal returns after the
folder's fsync has failed. The removal is recorded and not made, so the artifact stays on disk in the second case.

```text
the version before (d42aa270…2437):
interrupt_as_the_rename_returns: ends in KeyboardInterrupt; the line adds '; data/s/gates/G-READ-s.json.tmp is still there: its removal failed (FileNotFoundError: No such file or directory)'; asked to remove ['G-READ-s.json.tmp']; on disk: artifact True, temporary False
interrupt_as_the_unlink_returns: ends in KeyboardInterrupt; the line adds ''; asked to remove ['G-READ-s.json']; on disk: artifact True, temporary False
the version committed (d19898d3…6595):
rename: ends in no exception; the line adds ''; asked to remove []; artifact on disk True; during the write SIGINT ignored, after it the handler that stood before
unlink: ends in OSError; the line adds '; removed data/s/gates/G-READ-s.json'; asked to remove ['G-READ-s.json']; artifact on disk True; during the write SIGINT ignored, after it the handler that stood before
```

The window's launch form (`nohup caffeinate -is /bin/zsh -f -c "… nice -n 19 ./python -I -B …" &`, from bash), with
one line of Python in the run's place: whether it starts with the keyboard's interrupt ignored.

```text
True
EXIT=0
```
