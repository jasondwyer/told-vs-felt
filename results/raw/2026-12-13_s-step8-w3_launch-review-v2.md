# s step 8 — W3, the chain set v1: the blind delta review v2, as returned, with every disposition

PI date 2026-12-13. Code (the n-build session).

**What was reviewed.** One blind delta pass by a subagent over the drafts as changed by review v1's dispositions,
before W3's request, the window's interpreter steps first, which nothing could test before the grant (the brief's
§1). The set and the window's files as frozen at the seal are whole in the set's raws and W3's windows raw.

**The reviewer's brief** (`review/brief_v2.md`, `04aa9562…3087`, 136 lines) is whole in §3, its 2 lines that name the
repository's root and Code's scratch root masked as `<repo>` and `<scratch>`; nothing else in it is changed. The
subagent was a general-purpose agent (the Agent tool, record 193042 of n-build's transcript).

**The report** is whole in §2 (`review/report_v2.md`, `2e30f491…edcd`, 177 lines), extracted verbatim from the
subagent's hand-back (record 194137) by `review/extract_review.sh` (record 194177), two ways -- the hand-back's
plain report field and its message de-indented -- equal byte for byte. It names no absolute path.

**Totals:** BUG 0, RISK 2, NIT 8; 8 mutants, of which 6 likely survivors (the report's count).

**The dispositions** are whole in §1 (`review/dispositions_v2.md`, `ef0351b4…d027`, 136 lines), n-build's, written
after the report and before the next review or W3's request. A declined part is n-build's word, strikable by the
seat until LOCK-s v1.0.

## 1. Dispositions

````markdown
# s step 8, W3: the dispositions of the blind delta review (report v2)

n-build's dispositions of `review/report_v2.md` (2e30f491…edcd, 177 lines, extracted by tool from the reviewer's
hand-back; its brief `review/brief_v2.md`, 04aa9562…3087): BUG 0, RISK 2, NIT 8, and 8 mutants. For each finding:
its disposition, what changed and where (paths under W3, lines as of this file), and its test. A declined part is
n-build's word, strikable by the seat until LOCK-s v1.0. Nothing here ran an interpreter, a model, the pod or the
volume.

## The state checks

The report's state checks are read with no change: 13 of 13 OK; HEAD 979b258 touches no script and no
valence_core path, and the window archives the kit's commit, so the overlay is the same; selftest, hashes and names
expected to pass as written; the two serializations cannot differ on the laptop for the nine names.

## The findings

1. RISK, the clean check's two parts from v1 have no case.
   - TAKEN: two refusal cases, each expecting "the copy is not clean" (`standin/cases.sh`, c56 and c57, their
     setups `copy_fsmonitor` and `copy_unreadable`).
     - c56: the copy's own config names a hook (version 2) that prints a token and no path. Two plain statuses,
       not the review's one: the first refreshes every entry's stat data (the copy's files are new), and git
       marks each refreshed entry not valid, so after one status the change was still seen. Found by tool, not by
       the pass: r3's c56 passed while testing nothing; a status asking the hook in its copy printed
       " M LOCK-s.md". A traced probe (`runs/r3/fsmon_probe`, git's own trace) showed each entry marked clean,
       then not valid; a second probe (`runs/r3/fsmon_probe2`) showed that after two statuses the hook hides the
       change and the override does not. The setup now checks that a status asking the hook prints nothing after
       the change, and stops the harness otherwise.
     - c57: an untracked folder of mode 000. The setup checks that the status with its warnings dropped prints
       nothing (git warns "could not open directory" and exits 0). The folder is made readable after the case.
     - The harness's own clean check takes `-c core.fsmonitor=false` too, as the review offered.
   - Mutants: m57 (the override dropped), killed by c56 with exit 4 for the refusal's 2: with the clean check
     fooled, pre's manifest check stops the chain on LOCK-s.md's changed bytes ("the manifest: exit 1, 4 of 5
     OK"), the code held by bytes as v1's finding 7 said. m58 (the warnings dropped), killed by c57 with exit 0
     for 2: the chain ran to its end.

2. RISK, "they cannot differ by construction" is false.
   - TAKEN: note §8 ("Stricter than the seat's minimum") now says the two lists can differ on an end state: a
     named link is in `copyback.sha256` alone (`is_file()` follows it, :889; the wrapper's list skips it), and so
     is a file the wrapper's shasum cannot read; a file changed after `copyback.sha256` is written (:1609, before
     `gtime.end`, :1614) differs in its sha256. c45 and c47 expect the one-sided STOP; in c47 the chain exits 0
     and this rule alone stops it; struck to the seat's form, c47 joins EQUAL.
   - The same correction in W3's request: the pod session's section 3, item 4, and FOR THE SEAT 3.
   - The review's wording is not taken whole: "there the one-sided rule is the only STOP" holds for c47 alone. In
     c45 the wrapper's own list STOP stands too, and a changed file is a sha256 difference.

3. NIT, the not-started guard has no case.
   - TAKEN: E_LACKS, a line the out file must not hold (`standin/cases.sh`, `def` and `run_case`), set to the
     no-form STOP's text in c14 (a site STOP) and c21 (a pre STOP).
   - Mutant: m59, killed by c14: its out file held the no-form STOP.

4. NIT, the harness's joins are EQUAL by construction.
   - TAKEN as note text, §12, a bullet after the join's: `standin/interp:97` writes `copyback.sha256` with
     shasum, so the stand-in's joins test the raw's handling alone. The pairing is tested in two halves: the
     names mode (:1609's expression against shasum's output) and the driver's self-test, which pre runs first
     (the file read back at :2438, compared at :2452-2456).
   - The same tie in dispositions_v1's finding 5 (a last bullet) and in W3's request, step 5.

5. NIT, the join's three new lines.
   - (a) The bash check's 4.0-4.3 clause: declared untestable here (note §12). The laptop has bash 3.2 and 5
     alone, so jm23 is not in the pass; the clause is read, not tested.
   - (b) The C locale: TAKEN, j29, a byte that is not UTF-8 (0xFF) in a raw line before the head, expecting
     EQUAL. Mutant jm26 (a UTF-8 locale), killed by j29 with exit 4 for 0: `tr` stops on the byte ("tr: Illegal
     byte sequence" on stderr), and the join reports "the G-TIME-s raw holds a NUL byte" on a raw that holds none.
   - (c) An empty line after the tail: TAKEN, j30, the tail line and then one empty line, expecting the
     after-tail STOP. Mutant jm25, killed by j30 with exit 0 for 4.
   - jm24 (the newline check's empty-file branch dropped), added as given: killed by j16 (its line).

6. NIT, dispositions_v1's citations.
   - TAKEN: dispositions_v1's finding 12 now cites the NUL check at the join's :33-36 and says it precedes the
     newline and block checks, the refusals (:25-31) coming first; jm15's argument is restated on that order.
     Its finding 13 cites :25-27 and :14. W3's request's line on the mutants says the same.

7. NIT, the setsid check has no failure branch.
   - TAKEN as note text, §3: util-linux's `setsid` forks when its caller leads a process group, and its parent
     exits at once; so the line is launched from a shell without job control. If the check (PID, group and
     session the same) fails, the PID is not the chain's: no end-wait and no abort by it, and a STOP to the seat.
     The same in W3's request, need 2.

8. NIT, an off-form `gtime.end` is joined.
   - TAKEN as a flag, with no code change: note §5 (the off-form bullet) names it as the one end where the
     readings part, with the class of its `copyback.sha256` under each reading; W3's request, FOR THE SEAT 4.
     The seat's word decides.

9. NIT, the seal's prefix strip.
   - TAKEN as a comment (`win/steps_w3.sh:55-57`): a dry run gives W3_RAW and W3_SET as physical paths under W3.
     The window sets neither.

10. NIT, the guard-word files.
    - TAKEN: W3's request (THE RAWS AND WHERE THEY GO) names the four files of the window that will hold a guard
      word, counted by a masked tool on d2's copies: set/chain_manifest_v1.txt and win/raw/fill_manifest_check.txt
      (two lines each: the model manifest's path and the adapter module's), set/chain_hashes_v1.txt and
      win/raw/hashes_out.txt (one each); their dry-run copies; WK1's and W1''s hashes raws. They are read by the
      Read tool alone and named in any later brief or screen of the sealed files.
    - The review named the two hashes files; the manifest and its check are added from the count.

## The review's §2 (report v1's findings 1-17)

- AS STATED for 1-11 and 14-17. Its two additions there are its findings 7 and 3 (the setsid branch, the case for
  :267), taken above.
- 12 and 13, "Differs" (the citations): finding 6 above.
- 7, "the decline's reason fits a listing, not a count naming nothing (lowercase tags)": read as right. A count
  of the index's lowercase tags (assume-unchanged) would name no path, so v1's first reason does not cover it. The
  decline stands on v1's other reason: the code the commands run is held by bytes (the manifest's 41 paths, and
  `hashes` over the package's closure). A count stays open to the seat (W3's request, FOR THE SEAT 9).

## The mutants

- m57-m60 and jm24-jm26: added as given (`standin/mutants.txt`, `standin/join_mutants.txt`), each old line found
  once in its script.
- jm23: not added; it cannot be run here (finding 5).
- m60 and jm24, which the review expected killed by c10 and j16: so they were (c10's out file: not one no-form
  STOP line; j16's line).

## The runs (scratch, bash alone, before the request; not of record)

- r3: the null runs, 57 of 57 and 30 of 30 (`runs/r3-null.txt`), before the c56 fix; the check after them found
  c56 testing nothing (finding 1). No mutation pass ran on r3.
- r4: the null runs after the fix, 57 of 57 and 30 of 30 (`runs/r4-null.txt`). One line of `standin/cases.sh`
  was 123 characters wide, so the file changed again (a line break) and r4 is not on the final bytes.
- r5, on the final bytes of the files it runs: the null runs 57 of 57 and 30 of 30 in 29 s (`runs/r5-null.txt`);
  after them, in c56's copy, a status asking the hook prints nothing and the override prints " M LOCK-s.md". The
  mutation passes: "MUTANTS chain: 60 KILLED, 0 SURVIVED, 0 ERROR of 60 (+ m00)" in 709 s and "MUTANTS join: 24
  KILLED, 0 SURVIVED, 0 ERROR of 24 (+ m00)" in 79 s (`runs/r5-mutants-chain.txt`, `runs/r5-mutants-join.txt`).
  The null mutant passed every case in each. Each new mutant fell to its intended case (above), and the old
  mutants' kill lines are r2's, line for line (diff, empty). After r5, one bullet of the note's §12 (c56 and c57)
  was reworded; no step runs the note.
- The dry run d3: in W3's request.

## The review's departures (its §4), declared in W3's request

1. At least seventeen commands printed lines of named files without the brief's §3.4 mask (the driver,
   records.py, guard.py, selftest.py, testing.py, and W3's harness and review files); it saw no guard word in
   their output, and none reached an argv.
2. A Read of `win/test_raw2/hashes_out.txt`, a guard-word file the brief did not name, by the Read tool alone.
3. Three name-only listings of `win/` piped the overlay folders' names to /usr/bin/grep (-v, -c); none printed.
4. A `git log` printed commit times; item 1 permits commit times, and the report carries none.
````

## 2. The report as returned

````markdown
# s step 8 — the chain set v1 (W3): blind delta review (report v2)
BUG 0, RISK 2, NIT 8; mutants 8, of which 6 likely survivors; this brief's sha256 04aa9562…3087 (as computed).

## 1. Findings

State. `shasum -a 256 -c win/w3_files.sha256` from W3: 13 of 13 OK. HEAD is now 979b2585…2664, a child of the
kit's commit: it changes RESULTS.md and adds three raws, one of them §2's seat raw (its bytes unchanged,
ca974ba2…f204; the committed blob equals the file). It touches no script and no valence_core path, and the
driver's blob there is the pinned 253d7e4d…7599. The window pins the kit's commit, not HEAD
(`win/steps_w3.sh:106-107`), and `place` archives that commit (:127): the overlay is the same.

The three interpreter modes, as written:
- selftest: expect PASS. Each repository file I found the self-test reading lies in the overlay (`ARCH`,
  win/steps_w3.sh:53-54, and the model manifest): RESULTS.md (s_sessions.py:427, :456), LOCK-s.md, LOCK-n.md
  and scripts/n_sessions.py (:458-469), data/n/gvec (:389), the package and its closure. It runs no git (the
  committed-bytes seam is stood in); its cwd is WK1's; its temporary folders go to TMPDIR, win/tmp, outside the
  overlay; the in-repository refusal (:2487-2490) creates nothing. `-u` is the one change from WK1's form, and no
  check reads the flags (`child_argv`, :1741-1744, is checked by its form). The mode asks N of N
  (win/steps_w3.sh:157-158), not 440, and fill pins the window's own last line. It needs the glob at
  win/steps_w3.sh:78 to match exactly one venv folder (Code's check).
- hashes: expect PASS. `cmd_hashes` (s_sessions.py:2743-2754) hashes the package and the closure that
  `measure_package` (:599-608) imports, all under valence_core; `place` holds the package to the BUILD's digest
  (win/steps_w3.sh:144), and no commit after the BUILD touches valence_core (059e1a5, 8c68829, 979b258). Same
  venv, same modules: the output should be WK1's byte for byte and pass both cmps (win/steps_w3.sh:167-168).
  The driver's own bytes are not in it.
- names: expect PASS. The driver is loaded under its own name, its `sys.modules` entry made before it runs
  (win/names_w3.py:30-33), so `BoxEnv`'s string annotations resolve; `main` stays idle (s_sessions.py:2858
  keys on `__main__`). The driver puts its REPO, the overlay, first on the path (s_sessions.py:53-55), so
  `records` and `schema` are the overlay's (win/names_w3.py:37-39 stops otherwise). As called:
  `gtime_units(GTIME_DRAWS)` (s_sessions.py:1346, :533) gives 18 units; the pairs are A/valence B/valence
  C/none D/none (schema.py:118-122), so UNIVERSE 9; `Store` is a plain class, and `root` and `units` are all
  that `copyback` reads of it (records.py:100-137; s_sessions.py:885-890); `copyback` returns the nine sorted
  by name, the stray and the empty array off it. The array: `open_memmap` of 2880 x 5120 '<f4' in the scratch
  folder, removed after. I expect HEADER 128 file 58982528 data 58982400 and ARRAYS 31 x 58982528 = 1828458368;
  the mode checks only header + data = file (win/steps_w3.sh:189-190). It writes only under win/tmp/names_0,
  and with -B no bytecode. Each line the mode greps for (win/steps_w3.sh:182-192) is printed once in its form.
  It needs numpy in the venv (testing.py uses it, and WK1's self-test ran).
- The two serializations (win/steps_w3.sh:193-201) cannot differ on the laptop for these nine names. Both are
  "<64 lowercase hex>  <name>" and a newline per line: the expression (win/names_w3.py:59, s_sessions.py:1609's)
  over `_hash_file`'s lowercase hex, and shasum's text mode; one order, checked first (win/steps_w3.sh:182).
  shasum alters a line only for a name holding a backslash or a newline, and none does. The cmp is between two
  programs' output, so it is a real test; that the expression is what run_gtime writes is the self-test's to
  show (finding 4).

1. RISK — `draft/chain_s8_v1.sh:82-83` (`copy_clean`): the two parts added for v1's finding 7 have no case.
   `-c core.fsmonitor=false` (:82) and git's stderr folded into the status text (`2>&1`, :83) make "clean" fail
   closed when a monitor answers for the work tree or git cannot read part of it. c46 and m47 test `--ignored`
   alone; m57 and m58 below should survive all 55 cases. Scenario: (a) a config the copy's git reads names a
   monitor hook that answers "nothing changed", and status skips the lstat of each entry the index marks
   monitor-valid; (b) an untracked folder git cannot open: git warns on stderr, prints no status line and exits
   0, and only the `2>&1` refuses the copy. Fix: two refusal cases, each expecting "the copy is not clean":
   (a) the copy's own config names a hook that prints a token and no path; one plain `git status` gives the index
   the monitor's bits; then a tracked file changes; (b) an untracked folder of mode 000 in the copy. The harness's
   own clean check (`standin/cases.sh:386-387`) could take the same `-c`.

2. RISK — `set/chain_note_v1.md:297-299` (§8, "Stricter than the seat's minimum"): "they cannot differ by
   construction" is false. The two lists differ when a named file is a link (copyback's `is_file()` follows it,
   s_sessions.py:889; the wrapper skips it, draft/chain_s8_v1.sh:236), cannot be read at the list (:237-241), or
   changes after gtime's end. The harness's own c45 and c47 expect that one-sided STOP. Scenario: in c47 the
   chain exits 0 and only the one-sided rule stops the copy-back; struck to the seat's form (shared names only),
   that end joins EQUAL. The sentence presents as idle a load-bearing rule, in a choice it offers the seat. Fix:
   "They differ only when a named file is a link or unreadable at the list, or changes after gtime's end (c45,
   c47); there the one-sided rule is the only STOP, and striking it makes c47's end EQUAL."

3. NIT — `draft/chain_s8_v1.sh:267`: the not-started guard has no case. Under m59, every pre or site STOP adds
   "STOP in the chain: gtime exit not-started, gtime.end absent: no end line of its form; ..." to the out file;
   the exit and `chain.end` are unchanged, and E_HAS tests presence only (`standin/cases.sh:341-343`). Scenario:
   an edit loses the guard, the 55 cases pass, and a site STOP's out file reports a G-TIME-s end that never was.
   Fix: an absence check (the NOFORM line held 0 times) in c14 (site STOP) and c21 (a pre STOP).

4. NIT — the harness's chain joins are EQUAL by construction: `standin/interp:97` writes `copyback.sha256` with
   shasum, the wrapper's list's own program. The join runs in c09, c11, c43, c48, c49, c54 and c55 test the
   raw's head, tail and after-tail handling on each end, never the driver's text against shasum's. The names
   mode tests that, on a copy of the driver's expression (win/names_w3.py:59); what ties the expression to the
   file run_gtime writes is the driver's self-test, s_sessions.py:2452-2456 (the file's lines, read back at
   :2438, equal `f"{s}  {r}"` over copyback()'s pairs), which the selftest mode runs first. Fix: cite
   :2452-2456 beside the names mode in the note and in the dispositions' finding 5, so both halves are named.

5. NIT — `set/join_s8_v1.sh`: three new lines have no case that tells a weakening apart. (a) :25's 4.0-4.3
   clause: the laptop has bash 3.2 and 5 only (jm23). (b) :14's C locale also keeps the NUL check's `tr` (:34)
   byte-wise; in a UTF-8 locale macOS tr likely fails on a byte that is not UTF-8, and the join would STOP "holds
   a NUL byte" on a raw that holds none (jm26). The 28 cases are all ASCII. (c) :59 counts an empty line after
   the tail, but j26 adds only a non-empty one (jm25). Fix: a case for (b), a 0xFF byte in a raw line before the
   head, expecting EQUAL; one for (c), the tail line then one empty line, expecting the after-tail STOP; and (a)
   declared untestable here.

6. NIT — `review/dispositions_v1.md:116` and :127-128 cite the join one line early: the NUL check is :33-36
   (comment, function, two checks), the bash refusal :25-27, the C locale :14. "Before any other check" (:116) is
   not so: the bash, argument and regular-file refusals (:25-31) come first. The NUL checks do precede the newline
   and block checks, which is all jm15's argument needs; that argument holds.

7. NIT — `set/chain_note_v1.md:84-86` (§3, the setsid recommendation): the check "PID, group and session the
   same" has no failure branch. util-linux setsid forks when its caller already leads a process group (a
   background job of a job-control shell): the parent exits at once, so the PID is gone while the chain runs,
   the PID-only end-wait ends at once, and `kill -TERM -- -<PID>` names no group. The after_run16 form (:80-82)
   holds the copy-back while a command runs, but not while the wrapper runs between commands (its step 0, the
   list), with no s_sessions.py process alive. Fix: launch from a shell without job control, where setsid does
   not fork; and say: if the check fails, the PID is not the chain's; no end-wait or abort by it; a STOP to the
   seat.

8. NIT — when the join runs (join header :3-4; note §8 :274-279): an off-form `gtime.end` (c11, c43, c48, c54,
   c55) is joined, though the wrapper itself reports it as "no end line of its form" (draft/chain_s8_v1.sh:268),
   and the seat's §3 reads: "With no end line, the wrapper's list is the only list". The note declares the
   presence test as n-build's word; this off-form end is the one case where the two readings part, so name it to
   the seat as such, with the class of its `copyback.sha256` (of record or not).

9. NIT — `win/steps_w3.sh:316-318` (seal): the prefix strip works only when W3_SET and W3_RAW come in their
   physical form (K and W3 are from `pwd -P`, :37-38); a dry run that passes a path through a link fails
   "outside W3". The window sets neither. Fix: resolve both with `cd -P` before the strip, or say so at :55-56.

10. NIT — guard-word files: `win/test_raw2/hashes_out.txt` and `win/test_set2/chain_hashes_v1.txt` (both
    ec76ae7d…9af1) hold the closure's adapter-module path, a guard-word path, like the two files the brief
    names; the window's `win/raw/hashes_out.txt` and `set/chain_hashes_v1.txt` will too. Fix: list them with the
    other two in later briefs and in any screen of the sealed files.

## 2. Dispositions (report v1's findings 1-17)

1. AS STATED (win/names_w3.py:32 precedes :33; every name exists as used; `fresh`, steps_w3.sh:69, backs it).
2. AS STATED (note §3 :76-88; the trap's reason is true); the setsid check has no failure branch (finding 7).
3. AS STATED (c44-c55; m45-m56 each killed by its row's case in runs/r2-mutants-chain.txt; m47 on the :83 line).
4. AS STATED (note §10; the pod record's lines 15 and 18 hold the two figures).
5. AS STATED (14581bcc…0838 recomputed independently: equal); the tie to the file is :2452-2456 (finding 4).
6. AS STATED (no environ, getenv, torch or platform line in selftest.py or testing.py; pre runs before site).
7. Taken part AS STATED (:82); the decline's reason fits a listing, not a count naming nothing (lowercase tags).
8. AS STATED (for the seat; note §6 :244-249).
9. AS STATED (note §6 :226-230).
10. AS STATED (the wrapper's :253, :264-266; c09, c49; m56); its :267 branch has no case (finding 3).
11. AS STATED (note §7 :261-262).
12. Differs: the NUL check is the join's :33-36, after its refusals (:25-31), not "before any other check".
13. Differs: the citations are the join's :25-27 and :14 (finding 6); the 4.0-4.3 clause has no case (finding 5).
14. AS STATED (note §4 :149-152).
15. AS STATED (note §2 :58, §3 :91-95, §11).
16. AS STATED (note §2 :53-57; the decline's reason holds).
17. AS STATED (note §12 :384-385).

## 3. Mutants (m57-m60 on draft/chain_s8_v1.sh, jm23-jm26 on set/join_s8_v1.sh; each old line once there)

@@ m57 copy_clean without the monitor override (likely SURVIVES; needs finding 1's case a)
-    st=$(git --no-optional-locks -c core.excludesFile=/dev/null -c core.fsmonitor=false -C "$COPY" \
+    st=$(git --no-optional-locks -c core.excludesFile=/dev/null -C "$COPY" \
@@ m58 copy_clean drops git's warnings (likely SURVIVES; needs finding 1's case b)
-        status --porcelain --ignored --untracked-files=all 2>&1) || return 1
+        status --porcelain --ignored --untracked-files=all 2> /dev/null) || return 1
@@ m59 the no-form STOP line when gtime never started (likely SURVIVES; needs finding 3's absence check)
-elif [ "$GTIME_E" != not-started ]; then
+elif true; then
@@ m60 the gate's state set before any end line (KILLED by c10: its NOFORM line becomes the end-state line)
-STATE=
+STATE=COMPLETE
@@ jm23 the bash check without its 4.0-4.3 clause (likely SURVIVES; needs a bash 4.0-4.3, none here)
-if [ "${BASH_VERSINFO[0]}" -lt 4 ] || { [ "${BASH_VERSINFO[0]}" -eq 4 ] && [ "${BASH_VERSINFO[1]}" -lt 4 ]; }; then
+if [ "${BASH_VERSINFO[0]}" -lt 4 ]; then
@@ jm24 an empty file fails the newline check (KILLED by j16: a newline STOP before "names nothing")
-ends_in_newline() { [ ! -s "$1" ] || [ "$(tail -c 1 -- "$1" | wc -l | tr -d ' ')" = 1 ]; }
+ends_in_newline() { [ "$(tail -c 1 -- "$1" | wc -l | tr -d ' ')" = 1 ]; }
@@ jm25 empty lines after the tail taken (likely SURVIVES; needs finding 5's case c)
-    if [ "$INB" = 1 ]; then BLOCK+=("$L"); elif [ "$NT" -gt 0 ]; then AFTER=$((AFTER + 1)); fi
+    if [ "$INB" = 1 ]; then BLOCK+=("$L"); elif [ "$NT" -gt 0 ] && [ -n "$L" ]; then AFTER=$((AFTER + 1)); fi
@@ jm26 the join in a UTF-8 locale (likely SURVIVES; needs finding 5's case b)
-export LC_ALL=C
+export LC_ALL=en_US.UTF-8

## 4. Departures

- Breach: at least seventeen commands printed lines of named files without §3.4's mask (/usr/bin/grep -n or
  sed -n over the driver, records.py, guard.py, selftest.py and testing.py, and over W3's harness and review
  files). I saw no guard word in their output, and none reached an argv.
- Declared, not breaches as I read §3: I read `win/test_raw2/hashes_out.txt`, a guard-word file the brief does
  not name, with the Read tool only (finding 10); three name-only listings of `win/` piped the overlay folders'
  names to /usr/bin/grep (-v, -c) and printed none of them (a count, and that no `ov_0` exists); a `git log`
  printed commit times, which this report does not carry.
- Commands, by kind: digests (shasum -a 256, and -c on the window's list; git hash-object; git rev-parse
  <rev>:<path> compared in the shell); git names and ids only (log --format of ids and commit times, show
  --name-only and --name-status, diff --name-only, ls-tree --name-only, status --porcelain counted); reads of
  named files (/usr/bin/grep, sed -n, head, tail, wc, cut, cmp, tr, fold, and the Read tool); bash -n on seven
  W3 scripts; name-only ls of W3 folders (set, win, win/tmp, runs, pred, the dry run's). Nothing written, no
  interpreter, nothing run, nothing under data/, no tree-wide search, no guard word in any argv.
````

## 3. The brief as given

````markdown
# s step 8 — the chain set v1 (W3): blind delta review

You are a blind delta reviewer. Code (the n-build session) drafted, in scratch, the launch set for one sitting on a
rented GPU box: a bash wrapper that runs a Python driver's commands in order (a self-test, a hashes check, `site`,
the timing stage G-TIME-s and the check G-VER (s)), a join script for the laptop, a note, W3's window script with a
Python helper, and a stand-in harness. A first blind review (report v1) found one BUG and sixteen lesser findings;
Code changed the drafts in answer. You review the changed drafts. Above all: will W3's window run its interpreter
steps as intended, which nothing can test before the window is granted? You wrote none of it. You change nothing,
run nothing, and return your report as text (§4).

Paths: R = <repo> (the repository; HEAD `8c68829`, the kit's commit, unless a
commit that touches none of the files below has landed since). S8 =
<scratch>/s/sbuild/step8
(Code's scratch, outside the repository). W3 = S8/w3.

## 1. What you review

First run `shasum -a 256 -c win/w3_files.sha256` from inside W3 (13 files). If one differs, stop and say so.

1. **The window's interpreter steps (first priority).** `win/names_w3.py` whole, and in `win/steps_w3.sh` the
   helpers (`interp_run`, `interp_ok`, :72-88) and the modes `selftest`, `hashes` and `names` (:149-206). After
   the grant, Code runs them on `win/ov_0/`, a `git archive` of `8c68829` made by the mode `place` (:120-148); the
   interpreter is the laptop venv's, reached by the `cd` and glob at :78, version 3.12.9 (its `pyvenv.cfg`, read by
   Code); WK1 ran the driver's self-test and `hashes` in it. Read the driver and the store where the helper calls
   them, and say whether each mode passes as written: imports, names, signatures, the module loaded outside its
   entry point, the files written, the lines each mode greps for, and the predicted values in the header comment
   (:1-35; the window request's step lines, not given to you, repeat them).
   The names mode's new check compares two serializations of the same nine files: the text the driver's own
   expression makes (s_sessions.py:1609) and shasum's output. Could they differ on the laptop?
2. **The window's other changes:** in `win/steps_w3.sh`, the counts the `standin` and `mutants` modes require, and
   the `seal` mode (:312-331), which now names its folders relative to W3 so that a dry run can seal.
3. **The join,** `set/join_s8_v1.sh`: its new checks (the bash version, the C locale, NUL bytes, a line after the
   list's tail) and its rule for when it runs (header :2-11; the note's §8). Any input on which it says EQUAL while
   the two files differ; any check that can never fire.
4. **The wrapper's changed lines,** `draft/chain_s8_v1.sh`: `copy_clean` (:78-85) and the gate before G-VER (s)
   (:250-270).
5. **The note,** `set/chain_note_v1.md`: claims that disagree with the code, with each other, or with the seat (§2).
6. **Code's dispositions,** `review/dispositions_v1.md`, of report v1 (`review/report_v1.md`): for each finding,
   does the change it names exist and do what it says? Is each declined part's reason true of the code?
7. **The harness's new parts:** `standin/cases.sh` c44-c55 and the join's runs in c09, c11, c43, c48, c49, c54 and
   c55; `standin/interp`'s new behaviors; `standin/join_cases.sh` j25-j28; `standin/mutants.txt` m45-m56;
   `standin/join_mutants.txt` jm16-jm22. Cases that cannot fail; mutants that are equivalent or weak.

Results already in scratch, from runs before the grant (bash only; not of record): `runs/r2-null.txt`,
`runs/r2-mutants-chain.txt`, `runs/r2-mutants-join.txt` (made before the five off-form cases ran the join), and the
window script's second dry run in `win/test_raw2/` and `win/test_set2/`. In the dry run, the selftest, hashes and
names raws are stand-ins written by hand (the interpreter never ran): WK1's self-test and hashes outputs, `exit 0`
files, and for names a one-line `names_out.txt` and two copies of a predicted list (`pred/names_list_pred.txt`).
A mutation pass of the dry run may still be running: never open `runs/t2/`, `win/test_raw2/mutants_*` or
`runs/t2-mutants-chain-step.txt`. Two files hold paths with a guard word (§3.4):
`win/test_set2/chain_manifest_v1.txt` and `win/test_raw2/fill_manifest_check.txt`. Read them with the Read tool
only.

## 2. The design (read-only)

- The seat's read of the kit, with its rulings on the chain:
  `R/results/raw/2026-12-12_s-step8-kit-read-and-three-flags_design-to-code_answers.md` (93 lines, sha256
  `ca974ba240e406af9306585de9a81d68464da448f7cc4c12213ef1d483b1f204`; untracked). Its §3 rules the by-name list,
  the classes and the join.
- The pod session's notes: `S8/w3in/pod_note_byname.txt` (59 lines; its §2 is its copy-back plan, W1b) and
  `S8/w3in/pod_note_item4.txt` (49 lines; it revises the first, line by line). The pod session launches the line,
  waits on its PID and copies back.
- The driver, `R/scripts/s_sessions.py` (first check `git rev-parse 8c68829:scripts/s_sessions.py` against
  `git hash-object R/scripts/s_sessions.py`): `REPO` :53-55; the G-TIME-s constants :527-540; `BoxEnv` :699-725;
  `write_once` :848-857; `write_text_once` :860-876; `copyback` :879-891; `gtime_units` :1346-1354; `run_gtime`
  :1552-1618; `cmd_selftest` :2723-2740; `cmd_hashes` :2743-2754; `main` at the end. The store:
  `R/valence_core/s/records.py` :40-50 and :100-175; `R/valence_core/s/schema.py` :52-122 and :214-232. Open other
  files of `R/valence_core/s/` by name if you need them.
- n's campaign launch: `R/results/raw/2026-11-25_n-campaign_start_pod-record.txt` §1-§9.

## 3. Rules (binding; a breach is a departure you must report)

1. Read-only. Write nothing, not even your report (§4): no Write or Edit tool, no redirection into a file
   (`/dev/null` is not a file for this rule). No git command that changes anything. Touch, move or edit no file.
   If a command's output passes the tool's display limit and the app keeps it in a file of its own, do not open
   that file; say so.
2. No interpreter: none at all, except `shasum` (a Perl script, allowed by name), `jq` and `bc`; never an
   interpreter's name in a command, a pattern or a comment, not even a version query. Run no script: not the
   wrapper, the join, the window script, `names_w3.py`, the stand-in, the cases or the mutation pass;
   `bash -n <file>` is allowed. Nothing on a model, a pod or a remote volume; no network.
3. The list of record v2, items 1-5, verbatim:
"1. **Permitted (names, ids, digests):** a bare `git status --porcelain`; a name-only `ls` (no `-l`, `-t`, `-s`, `-la`); `git ls-files`; `git ls-tree --name-only`; `git diff --name-status` and `--name-only`; `git show --name-only` and `--name-status`; `git log --name-only`; `git log` with `--format` of ids, subjects and commit times over any path; `shasum`/`sha256sum` and any program's digest that prints no byte, size or time; `git rev-parse <rev>:<path>` compared in the shell; `git check-attr`; a `find` that prunes every `*/ckpt` and `*/reports` directory (`find … \( -path '*/ckpt' -o -path '*/reports' \) -prune -o … -print`).
2. **Content.** Files under `data/*/ckpt` (the checkpoints and call logs) are read by nothing but the stage's own code, G-VER, the analyzer and the pre-push screen of item 4: no `cat`, `head`, `tail`, `json.load`, editor or search over them. Files under `data/*/reports` are the read domain (m:271; the stage writes them redacted) and may be read for their content by Code and by the seat — for a stage entry's figures, a declared counter, or a read — with nothing from them printed into a raw beyond what the entry's form reports. **Metadata:** no size or time of either directory or any file in them, in any form (`--stat`, `--numstat`, `ls -l/-t/-s/-la`, `du`, `wc -c`, `stat`, `git ls-tree -l`, `git cat-file -s`, any unpruned `find`, `mdfind` over them).
3. **Content searches** over a checkout or a tree — `git grep`, recursive `grep`, `rg`, `mdfind -onlyin`, and the pickaxe (`git log -S` / `-G`) over any range — exclude the checkpoint and report files with a form tested on this git: `-- . ':!data/*/ckpt/**' ':!data/*/reports/**'` (equivalently `':(exclude,glob)data/*/ckpt/**' ':(exclude,glob)data/*/reports/**'`, or `':!data/**'` where nothing under `data/` is wanted), or the prune for `find`-driven greps. The bare `':!data/*/ckpt'` form is not an exclusion on git 2.39.5 and is not used. A pickaxe search without the pathspec can name a commit whose checkpoint matched, which is content; it is a departure.
4. **The pre-push screen** may read every file in the range, `ckpt` and `reports` included, and prints only a per-class verdict, range totals, and one line per distinct match outside those directories; a match inside one is a count by path class and a halt for the seat.
5. **A running stage:** the end-wait is on the PID alone (O3-1); no `stat`, listing, `tail`, `Monitor` or read of its raw, checkpoint or reports until the invocation has ended — in every session, including the coordinating one."
   Since v2, by the seat's rulings: pathspecs plain, always beside the `-- .` include, never bracketed; listings
   name-only; `git rev-parse` only in its `<rev>:<path>` form; a find, in scratch too, prunes `*/ckpt` and
   `*/reports`. No tree-wide content search at all in this review (Q-F3's VERDICTS waits): search only named
   files. Use /usr/bin/grep (the shell's grep is a different program); never read `$?` after a pipe.
4. **Guard words.** Five words must never appear in any process's argv: the three-letter Apple ML framework's
   name, the lens package's name, the 27B model family's name, the 32B open model family's name, and the Jupyter
   kernel package's name, in any letter case.
   - The Bash tool runs each command as `zsh -c '<the whole text>'`, so a word typed anywhere in a command (a
     heredoc, a path, a comment) is in argv; so is a path or glob the shell expands into one.
   - Match them only with the bracketed, quoted pattern `'[m]lx|[j]lens|[q]wen|[o]lmo|[i]pykernel'` and
     `/usr/bin/grep -i -E`.
   - Never pass a path or glob holding one of them. Never open, list or name `valence_core/adapters/` (a file
     there holds one), the model manifest's folder under `data/`, or `valence_core/m/`. Never use a root-level `*`
     or `*/` glob in the repository. The driver imports the adapter and restates the manifest's entry: read those
     parts in the driver.
   - The venv folder that `win/steps_w3.sh:78` reaches holds one in its path: never list, glob or open anything
     under `R/` whose name begins `jl`. Whether the venv has a package is not yours to check: say what the code
     needs, and Code checks it.
   - Mask any command output that may print one, through
     `sed -E 's/[Oo][Ll][Mm][Oo]/<g>/g; s/[Qq][Ww][Ee][Nn]/<g>/g; s/[Mm][Ll][Xx]/<g>/g; s/[Jj][Ll][Ee][Nn][Ss]/<g>/g; s/[Ii][Pp][Yy][Kk][Ee][Rr][Nn][Ee][Ll]/<g>/g'`.
5. Scope of reads: W3 (never open, list or glob a folder whose name begins `ov_`; the folders under `runs/` by
   name only; §1's exclusions), `S8/w3in/pod_note_byname.txt` and `S8/w3in/pod_note_item4.txt`, this brief, and
   the repository files §2 names. Nothing under `R/data/`. The Q-F3 unit's files are closed to you: never name,
   list, read or search them; its unit name never appears plain in argv (bracket it, `'[m]f3'`, or keep it out).
   The memory folder and the session's transcript are closed.
6. Your report may be committed as a raw in a public repository: no absolute local path, no user or session name
   or id, no agent id, no tool-call or task id, no email address, no clock time. Name sources by
   repository-relative path, or by W3-relative names (`win/names_w3.py:32`).

## 4. Report

Return the report as your final message, as text: the report alone between a line "---- REPORT BEGINS" and a line
"---- REPORT ENDS", with at most one line before the first marker (your head line) and nothing after the second.
Its first line: "# s step 8 — the chain set v1 (W3): blind delta review (report v2)". Then a head line with counts
(BUG, RISK, NIT; mutants, of which likely survivors) and this brief's sha256 as you computed it, first 8 … last 4.
Then:
1. **Findings,** numbered, each classed BUG (wrong behavior the box, the copy-back or the window could hit), RISK
   (fragile, or untested where a defect would matter) or NIT (clarity, naming). Each gives the file and line, what
   happens, a concrete failure scenario where there is one, and the fix you propose. Say plainly, for each of the
   modes `selftest`, `hashes` and `names`, whether you expect it to pass as written, and why.
2. **Dispositions:** one line per finding of report v1 (1-17): AS STATED, or what differs.
3. **Mutants,** at most 8, NOT in the two lists, aimed at the changed lines, each in the lists' form: a line
   `@@ <id> <description>`, then `-` and the exact old line, then `+` and the exact new line, the old line unique
   in its file (the wrapper's mutants apply to `draft/chain_s8_v1.sh`, the join's to `set/join_s8_v1.sh`). For
   each, the case you expect to kill it, or "likely SURVIVES" and the case that would be needed. Number them from
   m57 and jm23.
4. **Departures:** every command that breached a rule above, or "none"; then the commands you ran, by kind.

Hashes abbreviate as first 8 and last 4 characters, computed with `cut`, never by eye. Keep each line of the report
at most 118 characters, with no tab characters.
````
