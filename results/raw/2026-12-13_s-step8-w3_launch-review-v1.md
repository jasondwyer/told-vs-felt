# s step 8 — W3, the chain set v1: the blind launch review v1, as returned, with every disposition

PI date 2026-12-13. Code (the n-build session).

**What was reviewed.** One blind pass by a subagent over W3's launch set as first drafted, in Code's scratch,
before W3's request: the wrapper as drafted with its three pins unfilled, the join, the launch line, the files
list, the note, W3's window script with its names helper, and the stand-in harness with its two mutation lists (the
brief's §1, the files verified by the window's files list as it then stood). The dispositions changed several of
them; the set and the window's files as frozen at the seal are whole in the set's raws and W3's windows raw.

**The reviewer's brief** (`review/brief_v1.md`, `4c7ed247…1ece`, 151 lines) is whole in §3, its 2 lines that name the
repository's root and Code's scratch root masked as `<repo>` and `<scratch>`; nothing else in it is changed. The
subagent was a general-purpose agent (the Agent tool, record 190807 of n-build's transcript).

**The report** is whole in §2 (`review/report_v1.md`, `82a16b6c…af70`, 282 lines), extracted verbatim from the
subagent's hand-back (record 191586) by `review/extract_review.sh` (record 191629), two ways -- the hand-back's
plain report field and its message de-indented -- equal byte for byte. It names no absolute path.

**Totals:** BUG 1, RISK 7, NIT 9; 15 mutants, of which 13 likely survivors (the report's count).

**The dispositions** are whole in §1 (`review/dispositions_v1.md`, `711bf298…63e2`, 204 lines), n-build's, written
after the report and before the next review or W3's request. A declined part is n-build's word, strikable by the
seat until LOCK-s v1.0.

## 1. Dispositions

````markdown
# s step 8, W3: the dispositions of the blind launch review v1

n-build's dispositions of `review/report_v1.md` (82a16b6c…af70, 282 lines, extracted by tool from the reviewer's
hand-back; its brief `review/brief_v1.md`, 4c7ed247…1ece): BUG 1, RISK 7, NIT 9, and 15 mutants. For each finding:
its disposition (TAKEN, TAKEN in part, or a part declined, with the reason), what changed and where (paths under W3,
lines as of this file), and its test. A declined part is n-build's word, strikable by the seat until LOCK-s v1.0.
Nothing here ran an interpreter, a model, the pod or the volume.

## The findings

1. BUG, `win/names_w3.py`: the driver loaded as a module was never entered in `sys.modules`, so its dataclass
   (`BoxEnv`, :699, under `from __future__ import annotations`, :39) fails while the module runs.
   - TAKEN: `sys.modules[spec.name] = drv` before `exec_module` (`win/names_w3.py:32`); the docstring says why
     (:15-16).
   - Checked by reading, against 8c68829: every name the file calls exists there in the form it uses. `copyback`
     (:879-891) needs only the store's `root`, `units` and path properties (`records.py:121-137`), and its
     `is_file()` follows a link, as c47 assumes. Also `gtime_units` (:1346), `GTIME_DRAWS` (:533), `Store`
     (`records.py:102`), `DTYPE` (:47), the store's array call (:159), `capture_capacity` (`schema.py:214`),
     `D_MODEL` (:71) and `BAND` (:70).
   - Declined: keying the window's raws by N, or a second names run. Each mode runs once (`fresh`), and any FAIL
     ends the window with nothing retried. A fix is a new set and request, never a re-run on the same bytes.
   - Test: none before the grant (no interpreter). Step 5 is the file's first run.

2. RISK, kill and abort: the PID can be gone while a command still runs.
   - TAKEN as note text, §3:
     - The PID alone is not the end when something is killed.
     - The copy-back starts only when the PID is gone and no `s_sessions.py` process and no GPU compute app
       remain (n's `after_run16.sh` form).
     - An abort stops the whole chain, never the PID alone. n-build's recommendation to W1b: launch under
       `setsid` (PID, group and session checked equal after the launch), and abort by `kill -TERM -- -<PID>`.
   - Declined: the wrapper's trap. bash runs a trap only after the foreground command ends, so the trap cannot
     pass a signal to the running command. A background command with `wait` would break the form that need 2
     rests on (every command in the foreground). `chain.end` stays the record of a chain that finished its steps.
   - Test: none in the stand-in. W1b's plan is the pod session's (W3's request, for the seat).

3. RISK, branches that no case reached.
   - TAKEN: cases c44-c55 (`standin/cases.sh`), one branch each, and the review's eleven mutants (m45-m55). m47 is
     re-targeted: finding 7's setting split the clean check's line anew, and the mutant drops `--ignored` from the
     line that now holds it.

     | Case | The branch | Mutant |
     |---|---|---|
     | c44 | a command leaves a file in the TMPDIR: the "left" line, the file kept | m45 |
     | c45 | the list's shasum fails on a name that exists: its STOP, 8 of 9, exit 4; the join's STOP | m46 |
     | c46 | an ignored file in the copy: refused before the chain | m47 |
     | c47 | a record name that is a link: absent from the list; the join's STOP | m48 |
     | c48 | text after `gtime.end`'s last sha256: no end line of its form | m49 |
     | c49 | exit 5 with a PAUSE end line: STOP, gver not started; joined, EQUAL | m50 |
     | c50 | `//` in an argument: refused by the grammar | m51 |
     | c51 | hashes prints the pinned bytes, then exits 4: STOP at pre | m52 |
     | c52 | the self-test prints the pinned line, then exits 1: STOP at pre | m53 |
     | c53 | text after `site.end`'s sha256: G-TIME-s not started | m54 |
     | c54, c55 | `gtime.end` of two lines; `gtime.end` with no final newline | m55 |

   - Result (`runs/r2-mutants-chain.txt`): each of the eleven killed by the case in its row.

4. RISK, "(8 h)" is not a wall-clock bound.
   - TAKEN as note text, §10: 8 h of the cap's measure, not of wall time. The section cites the cap's checks and
     n's one measured ratio: 8,050,944 ms of wall time for 3,786,451 ms of its measure.
   - For the PI: the end-wait's wall-clock budget, the action when it passes, and the rental's length (W3's
     request).

5. RISK, the join's two serializations were compared nowhere before the box.
   - TAKEN: `names_w3.py` writes the text that run_gtime's own expression makes from `copyback()`'s pairs (:1609),
     encoded as `write_text_once` encodes (:866), to `copyback_text.txt` (`win/names_w3.py:59-61`).
   - The window's names mode compares that text by cmp with shasum's output over the nine in the same folder, the
     wrapper's list form (`win/steps_w3.sh:191-205`). Both files go to the raws (`names_cbtext.txt`,
     `names_list.txt`) and to the seal.
   - Prediction, by tool: shasum over nine files, each holding its own name's bytes as names_w3.py makes them,
     gives 9 lines, sha256 14581bcc…0838 (`pred/names_list_pred.txt`).
   - Test: step 5 in the window, the first run of the text side.
   - The other half (review v2's finding 4): what ties that expression to the file run_gtime writes is the
     driver's self-test, which pre runs first: the file's lines, read back (:2438), equal `f"{s}  {r}"` over
     `copyback()`'s pairs (:2452-2456).

6. RISK, pre's three pins are the laptop's.
   - TAKEN in part: note §4, step 1, states what the pins rest on.
     - The self-test's count is fixed by its own lines. `valence_core/s/selftest.py` and `testing.py` read no
       environment variable, import no torch and test no platform (0 lines of each by grep).
     - The driver's lines that do read the environment lie behind the box's seams, which the self-test stands in.
       They are in `check_pod`, a function of its argument, and in `cmd_render`, which the chain does not run.
     - `hashes` hashes files on disk.
   - Declined: a preflight by W1b. The chain's pre is that preflight: its first step, before site and any load.
     The pins are frozen in the set, so a miss needs a new set either way.

7. RISK, "clean" rests on the index's flags.
   - TAKEN in part: `-c core.fsmonitor=false` beside the excludes setting in `copy_clean`
     (`draft/chain_s8_v1.sh:82`). Note §2 says what status trusts, and describes n's sparse form.
   - Declined: declaring the copy full, and the `ls-files -v` check.
     - n's copy was sparse and non-cone, to keep the unit's paths off the box before Q-F3's VERDICTS. A sparse
       copy carries S tags by design, and a listing of the flags would name the unit's paths.
     - The box commands' code is held by bytes: the manifest's 41 paths, and `hashes` over the package's closure.
       The driver's imports outside them are the self-test's and `cmd_render`'s (the review's own reading).
   - Test: m47 (`--ignored` dropped), with c46.

8. RISK, the READ class takes gtime's stderr and plain lines unscreened.
   - FOR THE SEAT, with no code change. Note §6 states the class as drafted (both READ) and leaves the screen or
     the hold to the seat.
   - n-build's proposal: before any read, a by-tool count of the lines of gtime.log and gtime.err that hold
     `rel/TAU` anywhere but in the masked form ` rel/TAU <blind> ms `. Any hit holds both files unopened for the
     seat.

9. NIT, the temporaries are in no class.
   - TAKEN: "every file of record" (note §1, §6). The temporaries are named in §6: never copied, read or listed,
     they stay on the volume.

10. NIT, a `gtime.end` of its form whose state is not gtime's exit.
    - TAKEN: a second STOP message, "an end line of its form, end state S, not exit N's"
      (`draft/chain_s8_v1.sh:253`, :264-266).
    - Note text: §4 step 5; §5 (such an end is joined); §8 (the join runs whenever `gtime.end` came back, whatever
      its form; below, "One change not from the review").
    - Tests: c09 (exit 3 with COMPLETE) and c49 (exit 5 with PAUSE) require the message and run the join (EQUAL).
      m56 (n-build's) drops the branch.

11. NIT, exit 0 and "the list whole".
    - TAKEN: note §7 says no list failure, not nine names.

12. NIT, NUL bytes.
    - TAKEN: the join stops on a NUL in either file before its newline and block checks
      (`set/join_s8_v1.sh:33-36`); only its refusals (the bash, the arguments, a file not regular; :25-31) come
      before (review v2's finding 6). Note §8 is reworded.
    - Tests: j27 (a NUL in a `copyback.sha256` line), j28 (a NUL in a list line of the raw). Mutants: jm21, jm22.
    - jm15 (the byte comparison dropped) is not added: with the NUL check before the newline and block checks, it
      is equivalent.
      - Both files are read by `IFS= read -r`, so every byte but the newline is kept.
      - Every line of both matches the form, anchored at both ends.
      - The names are the same set, in the same order, at the same sha256s.
      - So whenever the checks before the cmp pass, the block re-printed is `copyback.sha256`'s bytes.
    - The cmp stays as a guard: jm17 and jm18 are killed through it.

13. NIT, the join needs bash 4.4 or later.
    - TAKEN: the join refuses a bash older than 4.4 with exit 2 (`set/join_s8_v1.sh:25-27`), and runs in the C
      locale (:14; review v2's finding 6). Note §8 names bash 5 for W1b's runner.
    - Test: j25 runs the join under the laptop's `/bin/bash` (3.2.57) and expects the refusal. Mutant: jm19 drops
      it.

14. NIT, `-u` does not reach site's second process.
    - TAKEN as note text, §4. The driver is pinned.

15. NIT, the launch line's edges.
    - TAKEN as note text:
      - §2: the out folder is new, made by a `mkdir` without `-p`.
      - §3: bash runs the line; env.sh's output comes first; success is read from `chain.end` alone.
      - §11: env.sh's output comes first.

16. NIT, the bundle is not named.
    - TAKEN in part: note §2 names the sync. It is a git bundle of `main` from `78cd6eb` (the box's
      `refs/bundles/n-site16`, n's sync16), with `main` holding `8c68829`.
    - Declined: naming the file and its sha256 now. The bundle is made at W1b's time, after the coordinating
      session's notes commit lands on `main`. Its file, its sha256 at both ends and `main`'s id are W1b's record,
      as sync16's were.

17. NIT, 44 kills overstate the harness's reach.
    - TAKEN as note text, §12: c39 and c40 never run the mutant, and m04 and m05 are killed by the reason text
      alone.

## The review's mutants

- m45-m55: added, in `standin/mutants.txt`. m47 is re-targeted (finding 3).
- jm15: not added, because it is equivalent (finding 12).
- jm16: added as given. The rule it pins is n-build's word: a line after the tail line is a STOP. The wrapper
  writes the tail last, after gtime has ended, so nothing may follow it (j26).
- jm17, jm18: added as given.

n-build's own mutants:
- m56: the end line of its form with another state; the branch dropped.
- jm19: the bash refusal dropped.
- jm20: the count of lines after the tail dropped.
- jm21, jm22: the NUL checks dropped.

## One change not from the review: when the join runs

The pod session's item-4 note (809611fe…a7a0, its §2) defines the end state as "gtime.end there", and the join
itself never reads `gtime.end`. The draft had joined only on a `gtime.end` of its form, a test W1b would have had to
repeat outside the wrapper. n-build's word now: the join runs whenever `gtime.end` came back, whatever its form and
whatever gtime's exit, a test by the file's presence alone; reading (b) covers a `copyback.sha256` with no
`gtime.end`. The form of `gtime.end` still decides G-VER (s)'s start (D4), never the join. An off-form `gtime.end` is
a defect, not a kill: the driver writes it whole, one line by an atomic rename (:1614, :860-876).
- Changed: the join's header (`set/join_s8_v1.sh:2-7`); note §5 (a bullet of its own for an off-form `gtime.end`,
  joined), §8 (When; a refusal is a STOP too) and §12; `standin/cases.sh`, its header and `def`'s comment, and c11,
  c43, c48, c54 and c55, which now run the join and expect EQUAL.
- It only adds checks to cases, so no kill is lost; the dry run re-runs both passes on the final bytes.

## The runs (scratch, bash alone, before the request; not of record)

- The world and the null runs (`runs/r2-null.txt`), before the change above: "CASES chain-null: 55 of 55 as
  expected" and "CASES join-null: 28 of 28 as expected".
- The mutation passes (`runs/r2-mutants-chain.txt`, `runs/r2-mutants-join.txt`), before the change above:
  "MUTANTS chain: 56 KILLED, 0 SURVIVED, 0 ERROR of 56 (+ m00)" in 645 s, and "MUTANTS join: 21 KILLED, 0 SURVIVED,
  0 ERROR of 21 (+ m00)" in 71 s. Each new mutant fell to its intended case: m45-m55 by the cases in finding 3's
  rows; m56 by c09; jm16 and jm20 by j26; jm17 by j22; jm18 by j09; jm19 by j25; jm21 by j27; jm22 by j28.
- The dry run d2, after the change above (outputs in `win/test_raw2`, `win/test_set2`, `runs/t2`; stand-in raws
  for the three modes that need the interpreter): check PASS (13 of 13 OK); place PASS; fill PASS (the manifest
  f9fc2877…b528, 41 of 41 OK; the hashes file ec76ae7d…9af1; the filled wrapper f3dc9007…7ce7, 297 lines);
  standin 55 of 55 and 28 of 28 in 29 s, the join EQUAL in c09, c11, c43, c48, c49, c54 and c55; mutants chain 56
  of 56 in 635 s and join 21 of 21 in 65 s, their KILLED and MUTANTS lines the same as r2's; seal PASS, 34 files
  (834b1b11…a9db). After it, one heading line of the note changed (§6's anchor pinned to 8c68829); the note is
  prose, and win/w3_files.sha256 was regenerated (13 OK).

## The review's departures (its §3), declared in W3's request

1. `awk`, twice, outside the brief's programs; neither wrote anything.
2. `git hash-object` on the driver, and `git show 8c68829:RESULTS.md | sed -n`, outside item 1's list.
3. A name-only `ls` of `win/` printed the overlay folder's name.
````

## 2. The report as returned

````markdown
# s step 8 — the chain set v1 (W3): blind launch review (report v1)

BUG 1, RISK 7, NIT 9; mutants 15, of which 13 likely survivors; the brief's sha256 4c7ed247…1ece

## 1. Findings

1. BUG. `win/names_w3.py:23-25`: the window's `names` mode cannot load the driver. It loads it with
   `spec_from_file_location("s_sessions_w3", …)`, `module_from_spec` and `exec_module`, and never enters it in
   `sys.modules`. The driver has `from __future__ import annotations` (`scripts/s_sessions.py:39`) and a
   module-level `@dataclass class BoxEnv` (:699-725), so every field's annotation is a string; for a string
   annotation the dataclasses module reads `sys.modules.get(cls.__module__).__dict__` (its `_is_type`, reached
   for the first field whatever else is loaded). With "s_sessions_w3" absent that is `None.__dict__`, and
   `exec_module` raises AttributeError (every release since 3.7 that I know of). Scenario: `names N` writes a
   traceback to `names_err.txt` and exits 1; `interp_ok names` fails (`win/steps_w3.sh:178`); `fresh names`
   (:67, :172) refuses any second run, whatever N; `fill` needs `passed names` (:194). The window stops at its
   fifth mode with the pins unfilled, and the fix costs a new window version. The dry run never ran this file:
   `win/test_raw/` holds a stood-in `names_exit.txt` ("exit 0") and no `names_out.txt`. Fix: one line,
   `sys.modules[spec.name] = drv`, between :24 and :25 (the importlib documentation's recipe for importing a
   source file directly); and key the window's raws by N, or let `names` run again on a fresh overlay, so that
   one failure there does not end the window.

2. RISK. Kill and abort: the PID can be gone while a command still runs (`set/chain_note_v1.md:57-59`).
   The note says "the chain is over once that PID is gone"; that holds only when nothing is killed. Each
   command is the wrapper's child (`draft/chain_s8_v1.sh:154`, a subshell that execs); the wrapper has no
   trap; the launch makes no process group; site's second process is a plain child
   (`scripts/s_sessions.py:1747-1753`); the driver sets no session and no signal handler. Scenarios: (a) the
   pod session or the PI kills the PID it holds, to abort: that shell dies, the wrapper and G-TIME-s run on
   (GPU held, records written), and `chain_v1.exit` is never written; (b) the wrapper alone is killed: gtime
   runs to its end as an orphan and writes `gtime.end`, `copyback.sha256` and records after the end-wait has
   ended, perhaps while the copy-back reads; (c) site is killed during its second process: that process keeps
   the GPU, and may write `second.json`, until it ends. No stand-in case kills the wrapper (c07 kills gtime).
   Fix: declare the abort in §3 (launch under `setsid`; abort with `kill -TERM -- -<PID>`, the whole group);
   start W1b's copy-back only when no driver process and no GPU compute app remain (n's `after_run16.sh`
   form, `results/raw/2026-11-25_n-campaign_start_pod-record.txt` §8), else wait or STOP to the seat;
   optionally a wrapper `trap` that passes TERM, INT and HUP to the running command and writes a "killed"
   end line.

3. RISK. Branches no case reaches, so mutants there survive (`standin/cases.sh`):
   - the list's failure (`draft/chain_s8_v1.sh:236-241`; its weight in the exit, :280): no case makes shasum
     fail on a name that exists (m46);
   - the TMPDIR left non-empty (:274-278): every non-refusal case requires it gone (`standin/cases.sh:321`),
     so the "left" branch never runs, and `rm -rf` in place of `rmdir` passes (m45);
   - `--ignored` (:81): no case has an ignored or excluded file; c32's is untracked (m47);
   - the list's link test (:235): no record name is a link (m48);
   - the grammar's `//` (:57): c28 tests `..` alone (m51);
   - the self-test's and hashes' exits (:178, :188): no case prints the pinned output, then exits non-zero
     (m53, m52);
   - exit 5 with a PAUSE line (:252): c09 is exit 3 with COMPLETE (m50);
   - text after the last digest on the one line of `site.end` or `gtime.end` (:47, :49); a `gtime.end` of two
     lines, or with no final newline (:249; c18 and c19 test `site.end` alone) (m54, m49, m55).
   Fix: one case each; section 2 names them.

4. RISK. "(8 h)" is not a wall-clock bound (`set/chain_note_v1.md:228`). The cap is on the records' summed
   `duration_ms`, checked before each launch (`valence_core/s/runner.py:41-42`, :444;
   `valence_core/s/schema.py:591`): the model's load, the store's opening, writes and fsyncs fall outside it,
   and the last launch may overrun it. n's campaign took 8,050,944 ms of wall time for 3,786,451 ms of its
   cap's measure (`results/raw/2026-11-25_n-campaign_start_pod-record.txt:15`, :18). Nothing in the chain
   bounds wall time: a hang in a forward never ends it, and the end-wait has no declared limit. Fix: "8 h of
   the cap's measure, not of wall time"; give the pod session a wall-clock budget and the action when it
   passes (the PI's word), and size the rental to it.

5. RISK. The join's EQUAL on the box rests on two serializations that nothing compares before the box.
   `copyback.sha256` is the driver's `f"{sha}  {rel}\n"` (`scripts/s_sessions.py:1609`); the list is
   shasum's output in the base folder (`draft/chain_s8_v1.sh:236`). They agree by reading. But the stand-in
   writes `copyback.sha256` with shasum itself (`standin/interp:89`), so every chain case's join is EQUAL by
   construction (`standin/cases.sh:11`), and `names_w3.py` prints names only (:48-49). A difference of form
   would show first at the sitting's end, as a false STOP to the seat. Fix: `names_w3.py` also prints the
   text that :1609's expression makes from copyback()'s pairs for the nine empty files, and the window
   compares it by cmp with `shasum -a 256 -- <the nine>` run in that folder.

6. RISK. Pre's three pins are the laptop's predictions, and a miss spends the sitting
   (`draft/chain_s8_v1.sh:30-32`). The self-test's last line and the hashes file come from an overlay with no
   `.git`, the laptop's venv and RUNPOD_POD_ID unset (`win/steps_w3.sh:76`); on the box the copy is a
   checkout in the box's venv, with CUDA, the pod id set and cuBLAS exported. I found no site dependence in
   what I read (the self-test's box seams are stand-ins; `hashes` hashes files on disk,
   `scripts/s_sessions.py:2743-2754`), but a count one check off STOPs the chain at pre, after the rental and
   the copy. Fix: state in the note what the prediction rests on; better, have W1b run `--selftest` and
   `hashes` in the copy against the pins as a preflight before the launch, so a miss costs a preflight, not
   the sitting.

7. RISK. "Clean" says less than it seems (`draft/chain_s8_v1.sh:78-84`; the note's §2, :42-43). `git status`
   trusts the copy's index: an entry flagged skip-worktree or assume-unchanged is never reported, and a
   sparse checkout sets skip-worktree on every path outside its patterns. n's copy was a sparse non-cone clone
   (n's pod record, §5); the note says only "a checkout". The 41 paths hold their own bytes, and the driver's
   imports outside them are the self-test's and `cmd_render`'s alone (`scripts/s_sessions.py:344`,
   :1919-1920, :2779), so the box commands' code is covered; what else "clean" should hold rests on the
   flags. Fix: declare the copy full (no sparse patterns) in §2; refuse unless `git -C "$COPY" ls-files -v`
   shows `H` tags alone; add `-c core.fsmonitor=false` beside the excludes setting in `copy_clean`.

8. RISK. The READ class takes gtime's stderr and its plainly printed lines unscreened
   (`set/chain_files_v1.txt:5-14`). D2 keeps the records blind. The blind printer masks run_stage's lines
   alone (`scripts/s_sessions.py:1596`); run_gtime's other lines use the plain printer (:1566), and a
   traceback goes to `gtime.err` whole. The s package's messages that I read carry ids, layers and rows, not
   values (`valence_core/s/records.py:187`, :219, :351; `valence_core/s/runner.py:359`, :433), so a value
   would reach a committed file only through an unforeseen exception's text. Fix: screen `gtime.err` and
   gtime.log's non-list lines for the records' value fields before the commit, or ask the seat whether
   `gtime.err` is READ after a STOP.

9. NIT. Temporaries a kill can leave are in no class (`set/chain_note_v1.md:17`, :157-158). The note says the
   class list holds "every file the chain can leave". A kill can leave `site.end.writing`,
   `copyback.sha256.writing` or `gtime.end.writing` (`scripts/s_sessions.py:860-876`), a JSON writer's
   temporary (:848-857; `valence_core/s/runner.py:586-588`; `valence_core/s/records.py:148`), or
   `records/A__valence.L<l>.npy.creating` (`records.py:158-163`; `standin/interp:82` makes one). By :158 these
   are never copied, read or listed, which is right. Fix: "every file of record", or one VOLUME line per
   pattern.

10. NIT. `gtime.end` of its form with an exit that is not its state (`draft/chain_s8_v1.sh:261-263`). The STOP
    line says "no end line of its form" for that end too (c09, or a kill after the line was written). The note
    puts it in neither class: §5 (:137, :140) splits "exit 0, 3 or 5 with its end line" from "no `gtime.end`",
    while §8 (:194) joins "on an end state (`gtime.end` came back)". Fix: a second message ("an end line of
    its form; exit N is not its state"), and one line in §5 and §8 saying whether that end is joined.

11. NIT. Exit 0 does not need "the list whole" (`set/chain_note_v1.md:182` against
    `draft/chain_s8_v1.sh:280`). The code needs no list failure, not nine names, and c12 expects exit 0 with
    seven. Fix: the note's word.

12. NIT. The byte comparison can fail alone, and EQUAL can pass a byte (`set/chain_note_v1.md:212-213`).
    bash's `read` drops NUL bytes. A NUL inside a `copyback.sha256` line passes every earlier check, and only
    the cmp (`set/join_s8_v1.sh:105`) stops it, so "cannot fail when the checks before it pass" and "it has no
    mutant" do not hold (jm15). The other way, a NUL inside a list line in gtime.log is dropped before the
    cmp, which compares the re-printed block: EQUAL, though the two files differ there. jm17 and jm18 are
    killed only through this line. Fix: refuse a NUL in either file first
    (`tr -d '\000' < "$f" | cmp -s - "$f"`), and reword the note.

13. NIT. The join needs bash 4.4 or later, and the note names none (`set/join_s8_v1.sh:1`, :74-75). Under
    `set -u` an empty `"${BLOCK[@]}"` is an error before 4.4, and `#!/usr/bin/env bash` on the laptop can
    reach the system's 3.2. On an end state both arrays hold two lines or more, so only non-end inputs change
    (j16's: exit 1, no JOIN line). The harness runs the join under bash 5 alone (`standin/join_cases.sh`).
    Fix: name the bash in §8's runner line, or write `${BLOCK[@]+"${BLOCK[@]}"}`.

14. NIT. `-u` does not reach site's second process (`set/chain_note_v1.md:96-103`). `child_argv` gives the
    interpreter `-I -B` alone (`scripts/s_sessions.py:1741-1744`), and the child inherits site's stdout
    (:1751): its lines are block-buffered, and lost if the 3,600 s timeout kills it. The driver is pinned;
    this is the note's to say.

15. NIT. The launch line's edges (`set/chain_cmd_v1.txt:1`; the note's :53-61, :187-190). env.sh's own output
    comes first in `chain_v1_out.txt`, ahead of the predicted lines (§11); `source` needs bash, so the line
    run by a POSIX `sh` always gives "env.sh returned non-zero" and 97; an env.sh that ends in `exit 0` gives
    "exit 0" with no wrapper run (only the absent `chain.end` tells); `>` needs the out folder and clobbers a
    file in it. Fix: one sentence each in §3 (bash runs the line; success is read from `chain.end` alone; the
    out folder is new, and refused if present).

16. NIT. The bundle is not named. The BUILD's entry says of the bundle (incremental from the box's
    `refs/bundles/n-site16` at 78cd6eb) "W3 names it" (RESULTS.md at 8c68829, the W1b section); the note's
    §2 names the copy's commit, no bundle. 78cd6eb is an ancestor of 8c68829 (checked). Fix: name the bundle
    file, its range and its sha256 in §2.

17. NIT. The harness's 44 kills overstate its reach a little. c39 and c40 run the world's frozen wrapper and
    diff the world's files (`standin/cases.sh:182-184`, :199-207, :222), never the mutant, which
    `standin/mutate.sh:75` passes as the script; no mutant can fail them. m04 and m05 are killed by the
    refusal's reason text alone (c29, c30): without them `mkdir` still refuses, exit 2, nothing left. Fix:
    none needed; one line in §12, so that 44 kills are not read as 44 behaviors.

Checked without a finding: every refusal precedes the first mkdir, and the mkdir pair undoes itself
(`draft/chain_s8_v1.sh:87-124`); the commands' stdin, TMPDIR, cuBLAS setting, flags and working folder
(:134-135, :154); the newline guard only on a non-empty log, the head and tail, shasum in the base folder,
names only from NAMES (:228-245); gver's gate (:249-253); NAMES in copyback()'s order
(`scripts/s_sessions.py:879-891`) and C and D under `none` (`valence_core/s/schema.py:118-122`); the window's
41 paths built with no path in any argv, and the fill's three lines checked both ways
(`win/steps_w3.sh:203-246`); `git check-attr` shows no attribute on the ten non-data paths I tried, so the
overlay's archive bytes are a checkout's there; the floors' arithmetic (§9); the join opens its two arguments
alone.

## 2. Mutants

The wrapper's (`draft/chain_s8_v1.sh`), in `standin/mutants.txt`'s form:

```
@@ m45 the TMPDIR removed whole, not only when empty
-if rmdir -- "$RUN_TMP" 2> /dev/null; then
+if rm -rf -- "$RUN_TMP" 2> /dev/null; then
@@ m46 a list failure not marked
-            LIST_BAD=1
+            true
@@ m47 the clean check without ignored files
-    st=$(git --no-optional-locks -c core.excludesFile=/dev/null -C "$COPY" status --porcelain --ignored \
+    st=$(git --no-optional-locks -c core.excludesFile=/dev/null -C "$COPY" status --porcelain \
@@ m48 a linked name hashed into the list
-    if [ -f "$WORK/gtime/$NAME" ] && [ ! -L "$WORK/gtime/$NAME" ]; then
+    if [ -f "$WORK/gtime/$NAME" ]; then
@@ m49 G-TIME-s's end line: its end anchor alone dropped
-GTIME_RE="$GTIME_RE copyback\.sha256 $HEX64\$"
+GTIME_RE="$GTIME_RE copyback\.sha256 $HEX64"
@@ m50 exit 5 with a PAUSE line taken
-    0:COMPLETE | 3:PAUSE | 5:CAP) GVER_GO=1 ;;
+    0:COMPLETE | 3:PAUSE | 5:CAP | 5:PAUSE) GVER_GO=1 ;;
@@ m51 the grammar's "//" alone dropped
-    case $1 in *//* | */ | *..* | */./* | */.) return 1 ;; esac
+    case $1 in */ | *..* | */./* | */.) return 1 ;; esac
@@ m52 the hashes' exit dropped (the cmp alone)
-    if [ "$RC" -eq 0 ] && cmp -s -- "$WORK/hashes.log" "$HASHES"; then
+    if cmp -s -- "$WORK/hashes.log" "$HASHES"; then
@@ m53 the self-test's exit dropped (its last line alone)
-    if [ "$RC" -eq 0 ] && [ "$LAST" = "$SELFTEST_LAST" ]; then
+    if [ "$LAST" = "$SELFTEST_LAST" ]; then
@@ m54 site's PASS line: its end anchor alone dropped
-SITE_RE="^SITE PASS \(a\) \(b\) \(c\) \(d\) site\.json ($HEX64)\$"
+SITE_RE="^SITE PASS \(a\) \(b\) \(c\) \(d\) site\.json ($HEX64)"
@@ m55 gtime.end read by its first line, not as one line
-if LINE=$(one_line "$WORK/gtime/gtime.end") && [[ $LINE =~ $GTIME_RE ]]; then
+if LINE=$(head -n 1 -- "$WORK/gtime/gtime.end" 2> /dev/null) && [[ $LINE =~ $GTIME_RE ]]; then
```

The join's (`set/join_s8_v1.sh`), in `standin/join_mutants.txt`'s form:

```
@@ jm15 the byte comparison dropped
-printf '%s\n' "${BLOCK[@]}" | cmp -s - "$2" || stop "the block and copyback.sha256 are not equal byte for byte"
+true
@@ jm16 the tail line ends nothing
-        INB=0
+        true
@@ jm17 the line's form without its end anchor
-LINE_RE='^([0-9a-f]{64})  ([A-Za-z0-9_./]+)$'
+LINE_RE='^([0-9a-f]{64})  ([A-Za-z0-9_./]+)'
@@ jm18 a name twice taken, the order kept
-        [ "$i" -gt "$last" ] || stop "$label: a name twice, or out of copyback()'s order: ${BASH_REMATCH[2]}"
+        [ "$i" -ge "$last" ] || stop "$label: a name twice, or out of copyback()'s order: ${BASH_REMATCH[2]}"
```

Each old line occurs exactly once in its file (`grep -c -x -F`, 1 each). Ten share an old line with a listed
mutant (m45 m39, m48 m35, m49 m44, m50 m29, m51 m03, m52 m20, m53 m19, m54 m24, jm17 jm05, jm18 jm07) and
replace it differently.

What I expect:
- m45: likely SURVIVES. Needs a case whose stand-in command leaves a file in the TMPDIR: the "left as it is:
  not empty" line, the TMPDIR and its file still there, the exit unchanged.
- m46: likely SURVIVES. Needs shasum to fail on one name that exists (a shim earlier on PATH, failing for that
  name alone): exit 4, the list's STOP line, the name absent from the block.
- m47: likely SURVIVES. Needs an excluded file in the copy (a pattern in the copy's `.git/info/exclude` and a
  file it matches): a refusal before the chain; and a command that leaves one: exit 4 at the end.
- m48: likely SURVIVES. Needs gtime to leave one record name as a link to a regular file: the name absent from
  the list (8 of 9), and the join's STOP "a name in copyback.sha256 alone".
- m49: likely SURVIVES. Needs gtime exit 0 with the one line `G-TIME-s END COMPLETE … copyback.sha256 <hex> x`:
  STOP, gver not started.
- m50: likely SURVIVES. Needs gtime exit 5 with a PAUSE end line: STOP, gver not started.
- m51: likely SURVIVES. Needs an argument holding `//` (the work folder as `<parent>//work`): exit 2, the
  grammar's reason.
- m52: likely SURVIVES. Needs hashes to print the pinned bytes and exit non-zero: STOP at pre. Near-equivalent
  on the real driver (`cmd_hashes` prints a STOP line before its exit 4, `scripts/s_sessions.py:2750-2753`); a
  crash after the last line is the residue.
- m53: likely SURVIVES. Needs the self-test to print the pinned last line and exit non-zero: STOP at pre.
- m54: likely SURVIVES. Needs site exit 0 with the one line `SITE PASS (a) (b) (c) (d) site.json <hex> x` and
  `site.json` at that hex: STOP, G-TIME-s not started (c19's junk is on a second line, refused by `one_line`).
- m55: likely SURVIVES. Needs gtime exit 0 with a `gtime.end` of two lines, or of one line with no final
  newline: STOP, gver not started.
- jm15: likely SURVIVES. Needs a `copyback.sha256` with a NUL byte inside one line: STOP "not equal byte for
  byte".
- jm16: likely SURVIVES. Needs a gtime.log with a line after the tail: the join as drafted says EQUAL (the line
  is outside the block), the mutant STOPs on the form. Either answer is defensible; the case pins the rule.
- jm17: killed by j22. The CR after a `copyback.sha256` line now passes the form, and the byte comparison STOPs
  with another line than j22's.
- jm18: killed by j09. The second records/units.jsonl now passes the order check, and the byte comparison STOPs
  with another line than j09's.

## 3. Departures

1. `awk`, twice, outside the brief's three allowed programs (shasum, jq, bc): a no-op `awk '{ print }'` in one
   pipeline, and one `awk` printing the `def` lines in three line ranges of `scripts/s_sessions.py`. Neither
   wrote anything.
2. Two git forms outside item 1's list: `git hash-object` on the driver (a digest that prints no byte, size or
   time: arguably item 1's "any program's digest"), and `git show 8c68829:RESULTS.md | sed -n` for the W1b
   section's lines at the commit.
3. A name-only `ls` of `win/` printed the overlay folder's name; that folder was not opened, listed or globbed.

No command wrote a file; no output passed the display limit; I know of no guard word in any argv; no
tree-wide search was run.

The commands, by kind:
- `shasum -a 256` on the brief (in the last part piped to `cut` for its abbreviation), the seat's two raws and
  n's pod record; `shasum -a 256 -c` on W3's thirteen files (13 OK);
- git, read-only: `log --format=%H` (twice, once into `/usr/bin/grep -c`), `rev-parse <rev>:<path>`,
  `hash-object`, `show <rev>:RESULTS.md | sed -n`, `check-attr -a` over ten named paths (it printed nothing);
- name-only `ls` of W3's folders;
- `/usr/bin/grep` (`-n`, `-c`, `-x -F`, `-E`) over named files: the driver; `valence_core/s`'s runner,
  records, schema, primitive, selftest and testing; W3's draft, set, standin and win files; n's pod record;
  outputs masked by the brief's sed and cut to width;
- `sed -n` line ranges of named W3 files, `diff` of the draft against the dry run's filled wrapper, `wc -l` of
  one named raw, and `cut`, `sort`, `head`, `tr` in pipelines;
- the Read tool: the brief; the seat's two raws; the pod note; W3's thirteen files, the dry run's raws and
  test set; the driver, `records.py`, `schema.py`, `primitive.py` and `runner.py` at named lines; n's pod
  record, lines 1-200.
````

## 3. The brief as given

````markdown
# s step 8 — the chain set v1 (W3): blind launch review

You are a blind launch reviewer. Code (the n-build session) drafted, in scratch, the launch set for one sitting on a
rented GPU box: a bash wrapper that runs a Python driver's commands in order (a self-test, a hashes check, `site`,
the timing stage G-TIME-s and the check G-VER (s)), the launch line, a list of every file the chain can leave with
its class, a join script for the laptop, a note, W3's window script, and a stand-in harness with two mutation
lists. Nothing has run on the box. You review the drafts: bugs, risks, nits, and mutants aimed at the harness's
gaps. You wrote none of it. You change nothing, run nothing, and return your report as text (§4).

Paths: R = <repo> (the repository; HEAD `8c68829`, the kit's commit, unless a
commit that touches none of the files below has landed since). S8 =
<scratch>/s/sbuild/step8
(Code's scratch, outside the repository). W3 = S8/w3.

## 1. What you review

First run `shasum -a 256 -c win/w3_files.sha256` from inside W3 (13 files). If one differs, stop and say so.

1. `draft/chain_s8_v1.sh`: the wrapper as drafted. Its pin block holds three placeholders (`@@…@@`) that W3's
   window fills from a fresh overlay of `8c68829` into `set/chain_s8_v1.sh`; `win/test_set/chain_s8_v1.sh` is a
   dry-run fill (not of record), with WK1's self-test line and hashes output standing in.
2. `set/join_s8_v1.sh`: the join (a), run on the laptop on two copied-back files.
3. `set/chain_cmd_v1.txt`: the launch line, one line. It holds the interpreter's real name: read it with the Read
   tool only, and never put its text into a command.
4. `set/chain_files_v1.txt`: every file the chain can leave, `<CLASS> <OUT|WORK> <name>`.
5. `set/chain_note_v1.md`: the note. Its readings are the intended behavior: report where the code departs from
   them, and where a reading conflicts with the seat's rulings (§2).
6. `win/steps_w3.sh` and `win/names_w3.py`: W3's window, run after the grant (the overlay, the self-test,
   `hashes`, a names check against `copyback()` itself, the fill, the stand-in runs of record, the seal).
7. The stand-in harness: `standin/interp` (a bash stand-in for the interpreter, acting the driver's commands from a
   scenario), `standin/cases.sh` (43 cases of the wrapper), `standin/join_cases.sh` (24 cases of the join),
   `standin/mutate.sh`, `standin/mutants.txt` (44 mutants), `standin/join_mutants.txt` (14).

Results already in scratch, from runs before the grant (bash only; not of record): `runs/r1-chain-null.txt`,
`runs/r1-join-null.txt`, `runs/r1-chain-mutants.txt`, `runs/r1-join-mutants.txt`; the window script's dry run in
`win/test_raw/` and `win/test_set/`. Two files there hold paths with a guard word (§3.4):
`win/test_set/chain_manifest_v1.txt` and `win/test_raw/fill_manifest_check.txt`. Read them with the Read tool only.

## 2. The design (read-only)

- The seat's read of the kit, with its rulings on the chain:
  `R/results/raw/2026-12-12_s-step8-kit-read-and-three-flags_design-to-code_answers.md` (93 lines, sha256
  `ca974ba240e406af9306585de9a81d68464da448f7cc4c12213ef1d483b1f204`; untracked). Read it whole; its §3 rules the
  by-name list, the classes and the join, and its §7 the sitting's order.
- The seat's read of the BUILD:
  `R/results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md` (sha256
  `222710a943e337c50a7a9b8f9d3d9249be9b7401b1da1cbf80665dc4723d3941`): item 2 (i), item 3 (the chain and the records
  (B)) and line 46 (the launch set's forms). Its D1-D4 are the BUILD's rulings.
- The PI's routing of the kit read (PI date 2026-12-12), as the coordinating session relayed it; Code holds items
  4 and 5 in these words (elisions marked):
  - item 4: "...The join (a) is your word in W3 under these bounds; your lean to (b), the report blind, is set
    aside... The seat's section 3, last bullet, adds one thing to the wrapper's case: a report that exists after a
    no-end-line end comes back readable by the list."
  - item 5: "my notes commit goes first, on 8c68829 (item 7; it needs your close line). Then W3: the launch sets
    with item 3's case, the classes and the join, each part with its stand-in test, frozen before the sitting, with
    what the pod session's note of 2026-12-12 (its section 3) asks of W3; the pod session's W1b is its own. Send
    W3's request when your drafts are ready; I check it by tool and grant it after my notes commit is verified and
    screened, so the two never overlap. Then the sitting, on the PI's word, with the hourly price stated first."
- The pod session's note on the by-name list: `S8/w3in/pod_note_byname.txt` (59 lines): §2 (its copy-back plan,
  W1b) and §3 (what W1b needs from W3). The pod session launches the line, waits on its PID and copies back.
- The BUILD's entry: `git show 8c68829:RESULTS.md | sed -n '930,1010p'` (its W1b section and items 8-9).
- n's campaign launch, the model the launch line and the wrapper follow:
  `R/results/raw/2026-11-25_n-campaign_start_pod-record.txt` §1-§9.
- The driver, `R/scripts/s_sessions.py` (first check `git rev-parse 8c68829:scripts/s_sessions.py` against
  `git hash-object R/scripts/s_sessions.py`): `REPO` :54-55; `MODEL_MANIFEST` :80; the G-TIME-s constants :527-540;
  `copyback` :879-891; `check_gtime_end` :1019-1039; `run_gver` :1042-1069; `check_site_end` :1192-1210;
  `run_site` :1227-1299; `gtime_units` :1346-1354; `run_gtime` :1552-1618; `cmd_selftest` :2723-2740;
  `cmd_hashes` :2743-2754; `main` and the commands' options at the end. The store:
  `R/valence_core/s/records.py` :100-175; `R/valence_core/s/schema.py` :52-122 and :214-232. Open other files of
  `R/valence_core/s/` by name if you need them.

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
   - Mask any command output that may print one, through
     `sed -E 's/[Oo][Ll][Mm][Oo]/<g>/g; s/[Qq][Ww][Ee][Nn]/<g>/g; s/[Mm][Ll][Xx]/<g>/g; s/[Jj][Ll][Ee][Nn][Ss]/<g>/g; s/[Ii][Pp][Yy][Kk][Ee][Rr][Nn][Ee][Ll]/<g>/g'`.
5. Scope of reads: W3 (never open, list or glob a folder whose name begins `ov_`; `runs/r1/` and `runs/t1/` by
   name only), `S8/w3in/pod_note_byname.txt`, this brief, and the repository files §2 names. Nothing under
   `R/data/`. The Q-F3 unit's files are closed to you: never name, list, read or search them; its unit name never
   appears plain in argv (bracket it, `'[m]f3'`, or keep it out). The memory folder and the session's transcript
   are closed.
6. Your report may be committed as a raw in a public repository: no absolute local path, no user or session name
   or id, no agent id, no tool-call or task id, no email address, no clock time. Name sources by
   repository-relative path, or by W3-relative names (`draft/chain_s8_v1.sh:120`).

## 4. Report

Look hardest at:
- **The wrapper:** every refusal before anything is written; the copy's checks (HEAD, the driver's two pins, clean
  with ignored and untracked files, global excludes off); the commands' environment (stdin, `TMPDIR`, the cuBLAS
  setting, `-I -B -u`, the working folder); pre (the manifest's count, the self-test's last line, the hashes by
  `cmp`, the copy again); site's gate on `site.end`; the by-name list (the newline guard, the head and tail lines,
  shasum's form run in the base folder, regular files only, `copyback()`'s order, the empty block, never a
  listing); gver's gate on `gtime.end` and gtime's exit; the end (the copy, the `TMPDIR`, `chain.end` last); the
  exits 0, 3, 5, 4 and 2; a command killed by a signal; the wrapper itself killed at each step.
- **The launch line:** its quoting, `env.sh`, the redirects, exit 97, `chain_v1.exit`; what the pod session sees in
  each case.
- **The classes:** a file the wrapper or a command (read `run_site`, `run_gtime`, `run_gver`) can write that
  `chain_files_v1.txt` lacks or misclasses, against the seat's §3 and D2-D3.
- **The join:** any input on which it says EQUAL while the two lists differ; any file it opens that the lists
  name; its rule against the seat's §3.
- **The window:** the overlay; the manifest's rule (41 paths, built with no path in any argv) and whether it covers
  what the chain reads; the fill (three lines, nothing else); the names check (does it test `copyback()` itself);
  anything that could act outside scratch or touch the repository.
- **The harness:** cases that cannot fail; a stand-in that hides what the box would do; equivalent or weak mutants.
- **The note:** claims that disagree with the code, with each other, or with the seat.

Return the report as your final message, as text: the report alone between a line "---- REPORT BEGINS" and a line
"---- REPORT ENDS", with at most one line before the first marker (your head line) and nothing after the second.
Its first line: "# s step 8 — the chain set v1 (W3): blind launch review (report v1)". Then a head line with counts
(BUG, RISK, NIT; mutants, of which likely survivors) and this brief's sha256 as you computed it, first 8 … last 4.
Then:
1. **Findings,** numbered, each classed BUG (wrong behavior the box, the copy-back or the window could hit), RISK
   (fragile, or untested where a defect would matter) or NIT (clarity, naming). Each gives the file and line, what
   happens, a concrete failure scenario where there is one, and the fix you propose.
2. **Mutants,** 8-15 NOT in the two lists, each in the lists' form: a line `@@ <id> <description>`, then `-` and
   the exact old line, then `+` and the exact new line, the old line unique in its file (the wrapper's mutants
   apply to `draft/chain_s8_v1.sh`, the join's to `set/join_s8_v1.sh`). For each, the case you expect to kill it,
   or "likely SURVIVES" and the case that would be needed.
3. **Departures:** every command that breached a rule above, or "none"; then the commands you ran, by kind.

Hashes abbreviate as first 8 and last 4 characters, computed with `cut`, never by eye. Keep each line of the report
at most 118 characters, with no tab characters.
````
