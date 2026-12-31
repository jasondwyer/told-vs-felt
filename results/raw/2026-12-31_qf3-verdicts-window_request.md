# Q-F3's VERDICTS: the window's request (n-build) and grant (the coordinating session), PI date 2026-12-31

*n-build asks for one run of the analyzer's `verdicts` for Q-F3: ADDENDUM-m3 v0.3's VERDICTS at the posting they
reach, under LOCK-m-F3 v1.1. The PI's word came on 2026-12-31, in the PI's routing of the seat's full read of s's
VERDICTS: its item M, "Q-F3's VERDICTS session: held. The word is the PI's, given again in words.", and its last
line, "Route as given. Proceed with Q-F3's VERDICTS" (the routing,
`results/raw/2026-12-31_s-verdicts-full-read_pi-routing.md` at `253deac4…a90d`, committed at `4be042b`). That word
ends the hold of 2026-12-29 (the coordinating session's message of 2026-12-31). The run reads Q-F3's campaign
checkpoint, which stays blind until its own outputs, and it writes a commit of record, so it runs in a window of
its own (WORKFLOW v2.0 §5). This is the request's v3. v1 (`6075679a…abfc`, never placed) gave the command without
`--time`, and the coordinating session's correction of 2026-12-31 adds it (§1); its message of the same day gives
HEAD, the blanks the steps fill, the rehearsal v2 and Code's own step (`own` and `tab`, §1). v2 (`9edf851c…adf2`,
never placed) had `after` print the reader's three sentences; the coordinating session's answers of the same day
have `after` withhold them and print no value of the state, a last step, `sentences`, print them after `tab`, and
`check` print the sha256s of its four files in full (§1, §2, §4). Sections 1 to 4 are n-build's; section 5, the
grant, is the coordinating session's.*

## §1 What runs, once

- **HEAD at the request:** `b5142e8` (`b5142e8b15557f9e8e58912dfabb80cac6c0e004`), pushed. Two commits stand on
  `4be042b`'s line since item 78's note (`695d66e`): `7a69e7b` (the v2 sentence table, the two inputs and the
  `.gitignore` admit) and `b5142e8` (Code's own step declared, with its tool). The coordinating session makes no
  commit before the window ends. The grant names HEAD; `check`, `after`, `own`, `tab` and `sentences` hold it.
- **The analyzer of record:** `scripts/m_analyze.py` at sha256 `c140f654…800d`, last changed at `04b2f0c`. The
  lock's v1.1 amendment names that sha256, and the analyzer holds its package and its closure to the lock itself.
- **The lock:** `LOCK-m-F3.md` at `fe9518c7…1aa6` (last changed at `a89a4fa`) and its v1.1 amendment,
  `LOCK-m-F3-v1_1-amendment.md`, at `7bd93231…e3b9`, committed at `1965420`; the amendment names the lock's sha256.
- **ADDENDUM-m3 v0.3:** `ADDENDUM-m3-qf3-verdicts-at-the-posting-they-reach-v0_3.md` at `960f1520…1421`,
  committed at `af8d1ec`.
- **The inputs:** the v2 sentence table, `data/m/gates/m_posting_sentences-v2.json`, at `fa7aaee9…7808` (as the first
  commit, `7a69e7b`, holds it), and in `data/mf3/verdicts/` the decisions, `Q-F3_decisions.json`, at
  `3e54e10a…7a0e`, and the adjudication reads, `Q-F3_adjudication-reads.json`, at `4a823958…27fd`; the three are
  committed in the first commit. `check` prints their sha256s and the own step's tool's in full, for the entry's
  record: the four files of the coordinating session's that the window passes or runs.
- **The command,** the analyzer's own:

  ```text
  python -I -B scripts/m_analyze.py verdicts --unit Q-F3
    --lock LOCK-m-F3.md
    --lock-amendment LOCK-m-F3-v1_1-amendment.md
    --decisions data/mf3/verdicts/Q-F3_decisions.json
    --adjudication-reads data/mf3/verdicts/Q-F3_adjudication-reads.json
    --sentences data/m/gates/m_posting_sentences-v2.json
    --time <the store>/Q-F3_time-r2.json
  ```

  With no `--campaign`, `--qual` or `--out` the reader takes its own defaults for these
  (`m_analyze.py:11448–11456`). `--time` names the re-run's checkpoint (A-m2 v0.5 §4.3, line 75; the seat's answers
  of 2026-11-08, §5): the reader's default is the first run's file, an ended Q-F3 time stage that no refusal would
  catch. That one argv names a store path: the analyzer's own run, WORKFLOW v2.0 §3.2's exception. `<the store>`
  stands for the analyzer's `F3_CKPT_REL` under the repository (`m_analyze.py:3425`), the folder where the runner
  writes the re-run's checkpoint (`scripts/mf3_sessions.py:184`, :550; `valence_core/mf3/stages.py:56`, :120–125).
  There is no `--date`. Each path is given absolute, since the process starts in the venv's folder.
- **The reader's records of the store's files,** which `after` compares, each on open record: `inputs.time.sha256`
  at `ff644fa1…51b8` (the re-run's checkpoint, `LOCK-m-F3.md:403`), `inputs.campaign.sha256` at `5ef02616…f92f`
  (the campaign's entry, `RESULTS.md:13634` at `b5142e8`) and `inputs.qual.sha256` at `65715bb9…7bd8` (G-F3's,
  `LOCK-m-F3.md:139`; G-F3's entry, `RESULTS.md:31200` at `b5142e8`, gives it abbreviated). The first run's file,
  `b809c087…8fc7` (`LOCK-m-F3.md:409`), under `inputs.time` is a FAIL by name.
- **The outputs:** `Q-F3_VERDICTS.json`, `Q-F3_secondary.json` and `Q-F3_blind-read.json`, or `Q-F3_NOT-RUN.json`
  alone, in `data/mf3/verdicts/`, which `.gitignore` admits at lines 403–405 (the first commit, `7a69e7b`): the
  folder's files ignored, its `*.json` admitted, a pattern and not s's names. Each is written once, through a
  temporary file beside it (`<name>.tmp`, `resume.py:211–231`), which `check` holds `.gitignore` to ignore.
- **The page under `paper/`:** private, and ignored by git. `check` and `after` hold it to its pin
  (`040c5443…4d11`) and hold that git ignores it; no step prints or copies it.
- **The steps:** n-build's Q-F3 VERDICTS steps v3 (`8adf8f46…fb5f`; scratch, never committed), on the form of
  s's VERDICTS steps v3 (`d41d1a86…8b5e`), with six blanks filled: the table's sha256 from the first commit; the
  qual checkpoint's sha256, the rehearsal's path and sha256 and the own step's tool's sha256 from the coordinating
  session's message; and the run's folder, n-build's, in scratch. `check`, `run`, `wait`, `after`, `own`, `tab`
  and `sentences`, each once, each a call of its own; `tab2` once, only after `tab`'s exit 2 and on the
  coordinating session's word; `err` once, only at exit 2 or at exit 0 with an err that is not empty. `run`
  launches one process from the repository's venv (`jl*/.venv/bin/python`), at nice 19, under
  `nohup caffeinate -is`, with `TMPDIR` in the run's folder; the store's path reaches the analyzer through the
  environment, so that the analyzer's argv alone holds it. The steps build that path from pieces, and `check`
  holds it to the analyzer's `F3_CKPT_REL`, the file's name to the runner's `TIME_CKPT_NAME`, and the unit to
  mf3's `UNIT`; no step prints it, and no step opens, lists or hashes a file in the store.
- **Code's own step at VERDICTS** (A-m2 v0.5 §3.4 and §4.3, declared at `b5142e8`: the first run's release, and
  counters (a), (b) and Q4, by mf3's own functions): the coordinating session's tool,
  `scripts/mf3_verdicts_counters.py` at `84ac5364…c9a8`, committed at `b5142e8`, which `check`, `own`, `tab` and
  `sentences` hold to its pin, clean at HEAD. It reads four checkpoints by exact path, the reader's own three (the
  campaign, the re-run, G-F3's qual) and the first run's; it builds the store's path from the analyzer's constant,
  so no argv of it names the store. It works from the venv's folder (the coordinating session's test). The named
  steps:
  - `own <HEAD>`, once, only after `after` has passed on the three outputs: at that PASS `after` writes
    `after_pass.txt` in the run's folder (HEAD and the sha256s of the three outputs, the out and `out_masked.txt`).
    `own` refuses unless HEAD is the HEAD named, the three outputs, the out and `out_masked.txt` are as that file
    holds them, the pins, the tree, the outputs' folder and an empty temporary folder hold, no process names the
    run or the tool, and `<run>/own` is not there. Then, from the venv's folder, in the foreground:

    ```text
    TMPDIR=<run>/tmp ./python -I -B <repo>/scripts/mf3_verdicts_counters.py run --out <run>/own
      > <run>/own_run.txt 2> <run>/own_run.err
    ```

    The tool makes `<run>/own` and writes `counters.json`, `sheet.tsv` and `key.json` there, nothing in the
    repository. At exit 0 `own` holds: the err empty; line 1 beginning "Q-F3's counters at VERDICTS, and the timing
    first run's release"; lines 2 to 6 beginning "gate 1: " to "gate 5: "; the last line "written to DIR:
    counters.json sha256 <64>; sheet.tsv sha256 <64>; key.json sha256 <64>", each equal to its file; the folder
    holding those three alone; the reader's three outputs and the out as `after_pass.txt` holds them; the pins,
    the tree and HEAD; the temporary folder empty. It prints the exit, the out's line count and sha256, the err's
    line count and the last line (only in its form), nothing else of the out: the out holds the counts and the
    first run's release, which go into a raw later. At that PASS it writes `own_pass.txt` (HEAD and the three
    files' sha256s).
  - `tab <HEAD> <MARKS> <MARKS_SHA>`, once, after the coordinating session's marks: the same assertions;
    `own_pass.txt` holding HEAD and `own`'s three files as they are, `<run>/own` holding them alone; the marks file
    an absolute path outside the repository (its real folder too), a regular file at its sha256, its path never
    printed. Then the same form with `tabulate --out <run>/own --marks <MARKS>`, its out and err to
    `<run>/own_tab.txt` and `<run>/own_tab.err`. At exit 0: the err empty; line 1 the title, lines 2 to 4 "gate 1: "
    to "gate 3: "; the last line "written to DIR: b_read.json sha256 <64>; b_list.md sha256 <64>", each equal to
    its file; `<run>/own` holding the five files alone; `own`'s three as `own_pass.txt` holds them; the rest as for
    `own`. It prints the out whole, through the mask: it holds counts and sha256s alone. At that PASS it writes
    `tab_pass.txt` (its PASS, HEAD and the two new files' sha256s).
  - `tab2 <HEAD> <MARKS> <MARKS_SHA>`: as `tab`, once, only after `tab`'s exit 2 (which can be a slip in the marks
    file) and only on the coordinating session's word, which the entry says.
  - Each writes its exit to `<run>/own_run.exit`, `own_tab.exit` or `own_tab2.exit` (n-build's records). Exit 2
    ("REFUSED: …") and exit 4 ("STOP: …") come as one line on stdout that never quotes a record, and the step
    prints it through the mask; any other line or exit (1 is a defect) prints nothing of the out or the err.
  - `sentences <HEAD>`, once, after `tab`'s or `tab2`'s PASS; it runs nothing. It holds what `own` holds before
    it runs, `own_pass.txt` and `tab_pass.txt` to the files as they are, `<run>/own` holding the five files alone,
    and `out_masked.txt` a regular file of six lines whose lines 3 to 5 hold the code's form, no store word and the
    same bytes under the mask. Then it writes `sentences_printed.txt` (HEAD and `out_masked.txt`'s sha256) and
    prints those three lines, byte for byte: the reader's three sentences, which no step before it prints.
  - At NOT-RUN there is no `after_pass.txt`, and none of `own`, `tab` and `sentences` runs: the window ends there,
    and it goes to the seat.
- **Tested on a stand-in:** the steps, with only the repository, the run's folder, the pins, the rehearsal's path,
  the unit's, its folder's and its store's names and the runner's, keys' and tool's paths changed (so that no file
  name or argv holds Q-F3's marks), on a stand-in repository whose analyzer is a stub printing lines in the code's
  form and writing invented outputs, whose own-step tool is a stub in the tool's commands, printed form and exits,
  and whose rehearsal is a stub: 1561 checks over 239 named cases, all PASS in one run on these steps, in
  which no Python process but the tests' own met the no-Python test. (Steps v2's tests: 1349 checks over 211 named
  cases, all PASS in one run, after a run that failed one check on a wrong expectation of the test's own.) The
  cases: `check` passing, and failing on each of its assertions alone, the store's pieces and the tool's pin among
  them; `run`, `wait` and `after` on the VERDICTS form and on the NOT-RUN form; exit 2, exit 4, exit 1 and no exit
  file; `after` on each departure of the out, the outputs and the fields, each input record and the first run's
  file among them, and on the mask of the store; `after` printing no sentence, not the NOT-RUN line's reason and no
  value of the state; `own` refused without `after_pass.txt` (at NOT-RUN too), with the outputs or the out changed
  since, with `<run>/own` there, on a second call, with HEAD moved, and on each of its other assertions; `own` at
  exits 0, 2, 4, 1 and 3, and at exit 0 on each departure of its out, its folder, the outputs, the tree and the
  temporary folder; what `own` prints holding no line of the out but the last; `tab` at exits 0, 2, 4 and 1, with
  the marks file off its sha256, relative, inside the repository or reached through a link into it, missing, a
  link, in a folder that is not there, or its sha256 in capitals; `tab` before `own`'s PASS, with `own`'s files
  changed, at NOT-RUN and on a second call; `tab2` after `tab`'s exit 2, at its own exit 2, a second time, and
  refused after any other end of `tab`; `sentences` after `tab`'s PASS and after `tab2`'s, and refused on a second
  call, at NOT-RUN, before `own`'s or `tab`'s PASS, after `tab`'s exit 2 or 4 or `tab2`'s exit 2, with
  `out_masked.txt`, `tab_pass.txt` or one of `own`'s or `tab`'s files changed, with a file added to `<run>/own`,
  with HEAD moved, while a process names the run, with the temporary folder not empty, and on each kind of
  departure of `out_masked.txt`'s lines 3 to 5 (the form, the store's word, the mask) and of its length; no step's
  output but `sentences`' two PASSes holding a sentence or the NOT-RUN line's reason; `err` on the mask and on
  each exit at which it must not read. No copy of a closed file or of the page, and no run of the real analyzer or
  the real tool. On the real repository, read-only, steps v2's store check passes, and a line formed as the real
  run's INVOCATION line, masked, equals the command's (`<the store>` in the store's place, its word gone); steps
  v3 keeps that check, the mask and the command's pieces byte for byte. The tests' v2 stand-in named its runner's
  and keys' stand-in files with Q-F3's mark; the one the later tests use does not, and those files are kept under
  the hold on deletions.
- **The rehearsal:** `check` also runs the coordinating session's rehearsal, `reh_v2.py` (`902d0427…7a46`; 91
  lines, scratch), as `python -I -B reh_v2.py <repo>` from the venv, with `TMPDIR` in the run's folder, once every
  other assertion of the repository and the run's folder has held. It imports the analyzer, puts a stop in place
  of the reader's `_campaign_structure`, so that the run ends before any checkpoint is read, and calls the
  analyzer's own `main()` with the command line above: every refusal before that point clears, and the paths the
  parsed command holds for the campaign, the time and qual checkpoints and the outputs' folder must be
  `Q-F3_campaign.json`, `Q-F3_time-r2.json`, `Q-F3_qual.json` and `verdicts`. Then the same command without
  `--time` must take the first run's file, `Q-F3_time.json`, and refuse nothing (so `--time` stays in the
  command), and six wrong command lines must each be refused at exit 2: no amendment, the lock in the amendment's
  place, no v2 table, v1's table, no adjudication-reads file, the reads file in the decisions' place. It prints
  the store's file names, never its path, and what `data/mf3/verdicts/` holds, writes nothing, and must end
  "REHEARSAL PASS" (it did on the live tree at `7a69e7b`, in about 3 s: the coordinating session's run). Then
  `check` holds that folder again to the two inputs alone, and the run's temporary folder to empty. It is a Python
  process, so it runs before the test that none runs. `check` prints its lines with the venv, the run's folder,
  the rehearsal's own folder, the store, the repository and the home folder masked; a line in which the store's
  word survives the mask is withheld but for its first word. `run` does not repeat it.
- **Read by n-build before this request:** the analyzer's `verdicts` path at HEAD's bytes: `main()`
  (`m_analyze.py:11401–11495`), its defaults (:11448–11456) and `_cli_path` (:11388), `run_verdicts`
  (:2241–2255), `run_verdicts_f3` (:4109–4289), the time and qual checkpoints' records in it (:4202–4215), the
  fields both outputs carry (:4235–4250), the NOT-RUN line (:4253) and its reason (`f3_unit_state`, :3591–3603)
  and `coordinate` (:4271), `F3_CKPT_REL` (:3425), `F3_SENTENCE` and `f3_sentence` (:3658–3734),
  `write_texts_once` (:1919–1947), `_file_rec` (:1979) and `_repo_rel` (:1854), and `gate_line` in
  `valence_core/m/stages.py` (:467–490); the runner's `TIME_CKPT_NAME` and its join (`scripts/mf3_sessions.py:184`,
  :550) with mf3's root and checkpoint path (`valence_core/mf3/stages.py:56`, :100–125); for the err's mask, the
  reader's refusals from the campaign checkpoint on (`_campaign_structure`, :2048–2238; :3592–3601; :4194–4227);
  the correction's citations (`LOCK-m-F3.md:403`, :409; A-m2 v0.5 §4.3; the seat's answers of 2026-11-08, §5, in
  `results/raw/2026-11-08_a-m2-preread_design-to-code_answers.md:24–26`); G-F3's qual sha256 (`LOCK-m-F3.md:139`);
  `.gitignore`'s lines 401–405 at `7a69e7b`; the rehearsal v2, in full; the own step's tool at `b5142e8`, in parts:
  its commands and exits, its runs' records (the four checkpoints' names and sha256s), its DIR check, its title,
  `run`'s gates and last line, `tabulate`'s, and its one temporary folder (the self-test's, removed when it ends);
  and `b5142e8`'s entry.

## §2 What the run reads, and what it prints

- **First** (V0, m:267): the GATE line, with the proposal's, CLAUDE.md's and the analyzer's sha256 prefixes and
  HEAD, printed before any refusal; a gate line that cannot be logged in full refuses.
- **Then, before any checkpoint is read** (V1), the reader refuses (exit 2) on: the proposal off its pin (PIN-31);
  the clock's dates; the analyzer or the lock not committed at HEAD; a lock that does not name this run's package
  and Q-F3 closure sha256s; no `--lock-amendment`, or an amendment not committed or not naming the lock's and
  this analyzer's sha256s; ADDENDUM-m3 not committed at its pin; Q-F0's inputs given; no `--sentences`, or a table
  not committed or not an accepted v2 table of record; a decisions input its checks refuse; an adjudication-reads
  file its checks refuse. The rehearsal reaches the end of these and stops there.
- **Then** (V2–V4) the campaign checkpoint: the shared structure refusals and the six arms' floors (exit 2), the
  time checkpoint `--time` names and the qual checkpoint (each an ended Q-F3 gate stage, its sha256 recorded in
  the outputs' `inputs`), the release (V3), and a STOP on any record defect (V4, exit 4); then the unit's state.
- **What it writes:** at the unit state ANALYZED, `Q-F3_VERDICTS.json`, `Q-F3_secondary.json` (the key of the
  seat's blind read) and `Q-F3_blind-read.json` (its draw); at §5's no-first-read cause, `Q-F3_NOT-RUN.json`
  alone. All are formed before any is written.
- **What it prints:** on stdout, the INVOCATION line (its interpreter and arguments), the GATE line, and at exit 0
  either three lines `VERDICTS Q-F3 A1: …`, `A2`, `A3`, each one sentence that begins with its arm, `Q-F3`, its
  role and its α (`A1 (Q-F3, control, α .01): `, `A2 (Q-F3, confirmatory, α .01): `,
  `A3 (Q-F3, screen, α .05): `) and ends in a full stop, then
  `VERDICTS Q-F3: written: Q-F3_VERDICTS.json, Q-F3_secondary.json, Q-F3_blind-read.json`; or one line
  `NOT-RUN Q-F3: <its reason> (written: Q-F3_NOT-RUN.json)`. The lines after the GATE line are printed after the
  outputs are written. On stderr, a REFUSED or STOP line, or nothing.
- **The steps:** `check` and `run` hold HEAD; the analyzer, the lock, its amendment, ADDENDUM-m3, the table, the
  two inputs and the own step's tool at their pins, each clean at HEAD; the page at its pin and ignored;
  `.gitignore` clean, admitting the four outputs and ignoring their temporaries; the tree clean under item 3's
  pathspec (`git status -uno`, `:!data/mf3/**` among its exclusions); the store's path and the time file's name to
  the code's, as in §1; and
  `data/mf3/verdicts/`, listed by its exact path alone, holding the two inputs and nothing else. `after` reads the
  run's exit and seconds, its err's line count (and at exit 2 or 4 its first word), and the out. It holds the out to
  the code's form: line 1, masked, to the command's own INVOCATION line, `--time <the store>/Q-F3_time-r2.json`
  among its arguments; line 2 to the GATE line, its three prefixes to the files' and its HEAD to the HEAD that
  `check` named; then the three arms' lines and the written line, or the NOT-RUN line. It prints line 1 masked (the
  venv, the run's folder, the store, the repository and the home folder), line 2 whole, and line 6, the written
  line, whole. Of lines 3 to 5, the reader's three sentences, it prints that they hold their form, never their
  text, which `sentences` prints after `tab` (the coordinating session marks the sheet before it has seen them);
  at NOT-RUN, the same of line 3, whose reason the reader takes from how the campaign ended (`f3_unit_state`,
  `m_analyze.py:3591–3603`). A line in which the store's word survives the mask is withheld, and fails. At a form
  that holds it writes `out_masked.txt` in the run's folder, once (line 1 masked, the others byte for byte, a
  newline after each), holds it to none of the strings a committed raw never holds and to neither the analyzer's
  nor the lock's full sha256, and prints its sha256; the file becomes `results/raw/<PI date>_qf3-verdicts_out.txt`,
  and the run's own out stays as it is. Each output must be a regular file, not in HEAD's tree, and admitted;
  `after` prints its sha256, bytes and line count alone. From `Q-F3_VERDICTS.json` it compares, field by field,
  `analyzer_sha256`, `lock_amendment`'s path and sha256, the `inputs`' `lock`, `decisions`, `adjudication_reads`,
  `addendum_m3`, `sentences`, `time`, `campaign` and `qual` sha256s, `unit` and `unit_state` with the pins, the
  amendment's path, `Q-F3` and `ANALYZED`, and prints each field's name and "equal", never a value, `unit_state`'s
  neither; the first run's file's sha256 under `inputs.time` is a FAIL by name. It compares no field of
  `coordinate`, which holds the arms' run states (`m_analyze.py:4271`). At NOT-RUN it compares the same fields of
  `Q-F3_NOT-RUN.json`, which carries the same `inputs` (`m_analyze.py:4235–4250`), with `state` (`NOT-RUN`) in
  `unit_state`'s place, since that output has no `unit_state`, and after its holds it prints that these are not
  the three outputs, that the window ends there and that it goes to the seat. No step opens, parses or prints
  `Q-F3_secondary.json` or `Q-F3_blind-read.json`: their sha256, bytes and line count alone. Then
  `data/mf3/verdicts/` must hold the two inputs and the outputs alone, and the pins must hold again; at a PASS on
  the three outputs, `after_pass.txt` is written for `own`.
- **The err:** at exit 2 or 4, `after` prints its line count and its first word alone. At exit 4 nobody reads it
  before the seat rules, nor at an exit other than 0 or 2. At exit 2, and at exit 0 with an err that is not
  empty, n-build reads it with `err`, through Q-F3's mask. The reader's refusals from the campaign checkpoint on
  print launch counts, session ids, look numbers and the campaign's status (`m_analyze.py:2048–2238`, :3592–3601,
  :4194–4227), and its checkpoint errors can print the checkpoints' paths. So a line that holds, in any case, a
  mark of the closed files (`ckpt`, `reports`, `_time.json`, `_qual.json`, `.jsonl`, `.npy`, `.creating`,
  `.abandoned`, and the store's word as the steps piece it) or a word of those refusals (campaign, checkpoint,
  launch, look, pause, session, stop, floor, backend, identity, stub, adjudicat) gives its first word alone, itself
  withheld if it holds one. Every other line is shown with the venv, the run's folder, the repository and the home
  folder masked.
- **The run's folder:** the out, err and exit go to files there, in scratch. Nothing of it is read before the wait
  has ended.

## §3 What it needs, and how long

- **The laptop,** on AC power with its lid open (`caffeinate -s` holds the system awake on AC alone); Low Power
  Mode off; none of the five thread variables set, so that numpy runs at its defaults.
- **Nothing on the box.** The pod stays EXITED.
- **Alone:** no other Python process when `check` and `run` test for one; in the stand-in tests one ran at
  times, and `check` failed on it. From the launch until the window ends, nobody but the steps starts Python on
  the laptop, commits, or writes in the repository. No model runs.
- **Memory and time:** the rehearsal about 3 s; the reader on a full-size stand-in a few seconds (both the
  coordinating session's runs); on the real campaign not measured, since the rehearsal stops the reader before
  the first checkpoint read and the stand-ins' analyzer is a stub. It reads the campaign, time and qual
  checkpoints in one process and writes at most three JSON files. `wait` looks at the process every 30 s. The
  own step's tool, about 3 s at full size (the coordinating session's), runs in the foreground.

## §4 How it can end

- **Exit 0, the VERDICTS form:** `after`, then `own`, once; neither prints a sentence or a value of the state,
  and `own` prints nothing of its out but the last line. Then, as the coordinating session's committed entry
  promises (it marks the sheet before it has seen the reader's sentences), n-build sends it ONE message holding
  only `after`'s PASS, `own`'s exit and last line, and the run's folder's path: no VERDICTS line, no state, no
  direction, no hint of the outcome, in the message's first line or anywhere. The coordinating session sends its
  marks; `tab` runs once; then `sentences`, once, prints the three sentences; only then does n-build send the
  report with everything. If `after` does not pass, the message says only its exit code and that it failed.
- **`own`'s, `tab`'s and `sentences`' ends:** `own` at exit 2 or 4, or any exit but 0: the window ends and it
  goes to the seat; nothing is re-run. `tab` at exit 2: n-build prints its line, tells the coordinating session
  and stops; a corrected marks file is a second call, `tab2`, only on its word, and the entry says so. `tab` at
  exit 4 or another, or `tab2` at any exit but 0: the window ends and it goes to the seat. A FAIL of a step's
  holds at exit 0 goes to the seat too, and so does a FAIL of `sentences`, which then prints nothing of the
  sentences.
- **Then** the coordinating session's entries with the three outputs, the masked out, `own`'s and `tab`'s outputs
  and this raw, after one blind values-check (WORKFLOW v2.0 §6). The raws after the window:
  `results/raw/2026-12-31_qf3-verdicts-window_request.md` (this file), `2026-12-31_qf3-verdicts_out.txt` (the
  masked out), `2026-12-31_qf3-own-step_run.txt` (`own`'s out) and `2026-12-31_qf3-own-step_tab.txt` (`tab`'s).
  `Q-F3_secondary.json` and `Q-F3_blind-read.json` go to the seat unopened.
- **Exit 0, the NOT-RUN form:** `after` holds the form and withholds the NOT-RUN line's text. The one message
  says only "after: not the three outputs, goes to the seat", with the run's folder's path. The window ends
  there, and it goes to the seat; `own`, `tab` and `sentences` do not run.
- **Exit 0, anything else:** an out off its form, an err that is not empty, or a field that is not equal.
  `after` fails. The outputs stay where they are, uncommitted, and it goes to the seat.
- **Exit 2, REFUSED:** nothing is written. The window ends, and it goes to the seat, with the err as `err` shows
  it.
- **Exit 4, STOP:** nothing is written. The window ends, and it goes to the seat, with its err unread.
- **Another exit, or none:** an error the analyzer does not catch (a traceback, exit 1), a kill, or the machine's
  stop. `after` finds no exit 0, or no exit file, and says what `data/mf3/verdicts/` holds. Nothing there is
  committed or removed; the seat rules first on anything the run wrote, and a new request names the cause.
- **A launch that does not hold:** `run` finds no process naming the run after 2 s; a refusal can end that soon.
  There is no wait, and `after` reads its end.
- **Nothing is re-run** in this window.

## §5 The grant

*The coordinating session's; sections 1 to 4 stand above as n-build sent them (`cf6e91ec…5015`, 305 lines).*

Granted under the PI's word of 2026-12-31, "Route as given. Proceed with Q-F3's VERDICTS"
(`results/raw/2026-12-31_s-verdicts-full-read_pi-routing.md`, `253deac4…a90d`, at `4be042b`), for one run by n-build
at the HEAD of §1, `b5142e8`: `check`, `run`, `wait`, `after`, `own`, `tab` and `sentences`, each once and in that
order; `err` once, only where §2 has it; `tab2` once, only after `tab`'s exit 2 and on the coordinating session's
word.

- **Checked before it:** the request at its sha256 and the steps at theirs (`8adf8f46…fb5f`), each read whole; the
  steps' pins against the files at HEAD, and the four checkpoints' against `LOCK-m-F3.md` and the campaign's entry;
  the command, with `--time` on the re-run's checkpoint; the steps' own form checks on lines that the analyzer and
  the own step's tool printed on invented data, in twelve outcomes, since n-build's tests used stubs: they hold;
  HEAD at origin's main with nothing modified or staged; the laptop on AC power with its lid open, Low Power Mode
  off and no Python process; the pod EXITED at the provider.
- **From the launch until `sentences` is done,** no session starts Python or a model on the laptop but for the steps
  themselves, commits, or writes in the repository. The pod session has been told.
- **Nothing of the run's folder is read** before the wait has ended.
- **The order of the reads.** After `own`, the coordinating session opens one file of the run's folder,
  `own/sheet.tsv`, and marks it for counter (b). Until the marks file is fixed by its sha256 and `tab` has run,
  nobody prints, reads or tells it an outcome, n-build's messages and their first lines included.
- **It ends** with `sentences`. At exit 2 or 4, at any other exit, or on a FAIL, nothing more runs, nothing under
  `data/mf3/verdicts/` is committed or removed, and it goes to the seat. The one exception is `tab`'s exit 2, a slip
  in the marks file's form, which the coordinating session answers.
- **Nothing else** is started, stopped or changed under it. The report follows as a section 6, before this raw is
  committed with the entries.

## §6 The report

*n-build's, after `sentences`; sections 1 to 5 stand above.*

The seven steps ran on 2026-12-31, once each and in order, each as a call of its own, from n-build's steps v3
(`8adf8f46…fb5f`), at the HEAD of §1, `b5142e8`: `check`, `run`, `wait`, `after` and `own`; then, after the one
message to the coordinating session and its marks file, `tab` and `sentences`. Each step's stdout and stderr went
to a file of n-build's, with the step's exit after them, and were read once the step had ended. Below, a printed
line stands in a code span; a line too wide for this page stands in consecutive spans, cut at single spaces, its
words unchanged.

- **`check b5142e8`: PASS, exit 0.** It printed the rehearsal (`reh_v2.py` at `902d0427…7a46`): exit 0, and its
  lines, masked: the command as it will run, every refusal cleared, stopped before any checkpoint; the files it
  names, as paths alone, `Q-F3_campaign.json`, `Q-F3_time-r2.json`, `Q-F3_qual.json` and the outputs' folder
  `verdicts`, as they should be; without `--time` the reader would take `Q-F3_time.json`, the first run's file,
  and refuse nothing, so `--time` stays in the command; the six wrong command lines, each refused at exit 2 with
  its REFUSED line, which the rehearsal cuts at 110 characters (`reh_v2.py:88`): no amendment, the lock in the
  amendment's place, no v2 table, v1's table in the v2 table's place, no adjudication-reads file, the reads file
  in the decisions' place; nothing written, the outputs' folder holding the decisions and the adjudication reads
  alone; `REHEARSAL PASS`. Then: HEAD `b5142e8b15557f9e8e58912dfabb80cac6c0e004`; the laptop on AC power; the
  sleeps and wakes since boot (Sleep Count 1, Dark Wake Count 0, User Wake Count 1); the five thread variables
  unset; the pins: the analyzer `c140f654…800d`, LOCK-m-F3.md `fe9518c7…1aa6`, its amendment `7bd93231…e3b9`,
  ADDENDUM-m3 `960f1520…1421`, each clean at HEAD, the page under `paper/` at `040c5443…4d11`, hashed alone, and
  the rehearsal `902d0427…7a46`; the coordinating session's four files, each held to its pin and clean at HEAD,
  their sha256s in full: the v2 table `fa7aaee9ff0e9c62230b7bbb4462f20a0af5724bad0d8f17a39e568ed10e7808`, the
  decisions `3e54e10a80781472f41d1ddd2c588f3784e5825c3c8268d20a15519c398a7a0e`, the adjudication reads
  `4a823958c28eec2705cb5edde0fd0e68ab68850b0875b1b38cb4d794cd3027fd` and the own step's tool
  `84ac5364317960c19db725818fccd93b8237cb286bd79b4d77882a1fd213c9a8`; the reader's records, for `after`:
  `inputs.time` at `ff644fa1…51b8` (the re-run's checkpoint; the first run's, `b809c087…8fc7`, a FAIL by name),
  `inputs.campaign` at `5ef02616…f92f` and `inputs.qual` at `65715bb9…7bd8`; the store, built from pieces and held
  to the analyzer's `F3_CKPT_REL`, the time file's name to the runner's `TIME_CKPT_NAME`, neither printed and
  nothing in the store opened; the command of §1, the repository masked and `<the store>` in the store's place;
  and the forms of `own`, `tab` and `sentences`. Its assertions, which print only on a failure, all held.
- **`run b5142e8`: PASS, exit 0.** The check's assertions held again. It printed PID 57035 and its command line,
  `/bin/zsh -f -c` with `cd jl*/.venv/bin && nice -n 19 ./python -I -B` and the command of §1 (the repository
  masked; `--time "$VW_TIME"`, the store handed over through the environment), the out to `<run>/out.txt`, the
  err to `<run>/err.txt`, and `EXIT=$?` and `SECONDS` to `<run>/exit.txt`; then `run PASS: wait on PID 57035`.
  At 2 s the PID named the run.
- **`wait 57035 5`: exit 0.** The process had ended before the wait looked, and no process named the run, so it
  made no poll. It printed `PID 57035 does not name the run, and no process does (it has ended): go to after`.
- **`after b5142e8`: PASS, exit 0.** It printed no sentence and no value of the state: of the out's lines 3 to 5
  only that they hold their form, and of the fields each one's name and `equal`. Line by line:
  - `HEAD now b5142e8b15557f9e8e58912dfabb80cac6c0e004`
  - `the run's exit: EXIT=0; its seconds: 2`
  - `the out's line 1, masked: INVOCATION: <venv>/bin/python <repo>/scripts/m_analyze.py verdicts --unit Q-F3`
    `--lock <repo>/LOCK-m-F3.md --lock-amendment <repo>/LOCK-m-F3-v1_1-amendment.md`
    `--decisions <repo>/data/mf3/verdicts/Q-F3_decisions.json`
    `--adjudication-reads <repo>/data/mf3/verdicts/Q-F3_adjudication-reads.json`
    `--sentences <repo>/data/m/gates/m_posting_sentences-v2.json --time <the store>/Q-F3_time-r2.json`
  - `the out's line 2: GATE VERDICTS Q-F3: proposal PROPOSAL-m-gating-campaign-v1_11.md 42ab36ecc814c9c4,`
    `CLAUDE.md 955788dec22ee820, analyzer scripts/m_analyze.py c140f654ac831666,`
    `HEAD b5142e8b15557f9e8e58912dfabb80cac6c0e004`
  - `the out's lines 3 to 5: three sentences, form as expected, withheld until after tab`
  - `the out's line 6: VERDICTS Q-F3: written: Q-F3_VERDICTS.json, Q-F3_secondary.json, Q-F3_blind-read.json`
  - `out_masked.txt (the out's 6 lines: line 1 masked, the others byte for byte):`
    `sha256 9d9be42fe2e8ff5cd4f2b2a27620b0836c9fa55a5a4eb47f56b6caff2d25100b`
  - `Q-F3_VERDICTS.json: sha256 c048106b1ad161b27f5077049f0ef5e229d6586a9a2be87d90c507e31c0a5396,`
    `119909 bytes, 4465 lines`
  - `Q-F3_secondary.json: sha256 3ceadc328083d129314bd0c7088cc7137da73fb31ea8ad80158e61909780f45d,`
    `55106 bytes, 2867 lines`
  - `Q-F3_blind-read.json: sha256 f46dfaa7bb588ceac155262c27d3eb997e5cca364df623b2d65cc51e9e14662d,`
    `13422 bytes, 395 lines`
  - `the VERDICTS file, field by field, against the pins, Q-F3 and the state its form expects (no value printed):`
  - then one line for each of the thirteen fields, two spaces in, its name followed by `: equal`, in this order:
    `analyzer_sha256`, `lock_amendment.path`, `lock_amendment.sha256`, `inputs.lock.sha256`,
    `inputs.decisions.sha256`, `inputs.adjudication_reads.sha256`, `inputs.addendum_m3.sha256`,
    `inputs.sentences.sha256`, `inputs.time.sha256`, `inputs.campaign.sha256`, `inputs.qual.sha256`, `unit`,
    `unit_state`
  - `power: Now drawing from 'AC Power'`
  - `sleeps and wakes since boot: Sleep Count:1;Dark Wake Count:0;User Wake Count:1;`
  - `after_pass.txt (HEAD and the sha256s of the three outputs, the out and out_masked.txt; for own): written`
  - `after PASS`

  Its silent checks, which print only on a failure, all held: no process named the run; the err present and
  empty; the out's six lines in the code's form; the masked out written once, holding none of the strings a
  committed raw never holds and neither the analyzer's nor the lock's full sha256; each output a regular file,
  not in HEAD's tree, and admitted; `data/mf3/verdicts/` holding the two inputs and the three outputs alone; the
  pins again; the run's temporary folder empty. The laptop did not sleep during the run (Sleep Count 1, as at
  `check`).
- **`own b5142e8`: PASS, exit 0.** It printed nothing of the tool's out but its last line, and no sentence and no
  state. Line by line:
  - `HEAD now b5142e8b15557f9e8e58912dfabb80cac6c0e004`
  - `after_pass.txt holds HEAD b5142e8, the three outputs and the out as they are`
  - `own's command, from <venv>/bin, TMPDIR <run>/tmp:`
    `./python -I -B <repo>/scripts/mf3_verdicts_counters.py run --out <run>/own`
  - `own: exit 0; the out: 36 lines, sha256 1d3e04c421d7b3aae4b36da2d60c2f0d0485759a31c174762980602932cc425d;`
    `the err: 0 lines`
  - `own: the out's last line: written to DIR:`
    `counters.json sha256 40e3632f2fd97cb47644948d51f92a38ac3a1585c840b2966bf2c762016d9e14;`
    `sheet.tsv sha256 6fdc2dde14553b7a082705b7556ed7f7179ab3c7a6b2a0e26d0a56a7ee721e1d;`
    `key.json sha256 74262cfcff2a47be5f8b394aaeb934d454c59fa0521699ae52d76e7b706e8f2f`
  - `own_pass.txt (HEAD and own's three files' sha256s, for tab): written`
  - `own PASS`

  Its silent checks all held: those `after` holds, and the tool's own: the err empty; the out's title and gates
  1 to 5 in their form; the last line's three sha256s each equal to its file; `<run>/own` holding those three
  files alone; the temporary folder empty.
- **`tab b5142e8`, on the coordinating session's marks file and its sha256: PASS, exit 0.** It printed:
  - `HEAD now b5142e8b15557f9e8e58912dfabb80cac6c0e004`
  - `after_pass.txt holds HEAD b5142e8, the three outputs and the out as they are`
  - `own_pass.txt holds HEAD b5142e8 and own's three files as they are`
  - `the marks file (its path not printed): sha256 ddacc9b6…a826, 482 lines, at its sha256`
  - `tab's command, from <venv>/bin, TMPDIR <run>/tmp:`
    `./python -I -B <repo>/scripts/mf3_verdicts_counters.py tabulate --out <run>/own --marks <the marks file>`
  - `tab: exit 0; the out: 15 lines, sha256 dfbae7fbc7957d2b9c7573604e5c791d32e282d8cb227ffb6af6806c69d4a44b;`
    `the err: 0 lines`
  - `tab: the out, whole, masked:` and the out's 15 lines, two spaces in, which its raw holds: the title, `Q-F3's`
    `counters at VERDICTS, and the timing first run's release`, descriptive (rule 23: no bar, no state, no verdict
    sentence); gate 1, the reader's three outputs at the sha256s, bytes and lines `after` printed; gate 2, the
    campaign, G-TIME-F3's re-run, G-F3 and the analyzer at their sha256s of record; gate 3, the tool at its
    sha256, HEAD's blob, and m's and mf3's packages, the analyzer and ADDENDUM-m2 v0.5 as LOCK-m-F3 v1.0 and v1.1
    name them; the marks file at its sha256, `482 marks for 906 pairs`; counter (b), by Code's declared read, for
    the seat to confirm or correct, per arm (in its raw) and in all: the campaign `in all 146/5126`, G-TIME-F3's
    re-run `in all 0/18`, G-F3 `in all 2/75`; then
    `the rounds read: with the key 4524; without the key, an attempt 547; (b) 148`;
    `pairs the seat has already ruled that recur here: 3, every mark the seat's`; and the written line,
    `written to DIR: b_read.json sha256 a900ac0d368b26d5ffe11e39eb15150e2af26847ba684dc0c4dea78eb1c886fc;`
    `b_list.md sha256 456f2fb2180cb63cefcd44e8a6868f469ba3eaeaeb3fe4ef3a09065143ff441e`.
  - `tab_pass.txt (tab's PASS, HEAD and the two new files' sha256s, for sentences): written`
  - `tab PASS`
- **`sentences b5142e8`: PASS, exit 0.** It ran nothing. It printed:
  - `HEAD now b5142e8b15557f9e8e58912dfabb80cac6c0e004`
  - `after_pass.txt holds HEAD b5142e8, the three outputs and the out as they are`
  - `own_pass.txt and tab_pass.txt hold HEAD b5142e8 and <run>/own's five files as they are (tab passed)`
  - `sentences_printed.txt (sentences runs once): written`
  - `the out's lines 3 to 5, the three sentences, from out_masked.txt`
    `(sha256 9d9be42fe2e8ff5cd4f2b2a27620b0836c9fa55a5a4eb47f56b6caff2d25100b), byte for byte:`
  - the three lines, two spaces in, which stand below word for word
  - `sentences PASS`

The three sentences, the out's lines 3 to 5 as `sentences` printed them, byte for byte (each one line, wider than
118 characters):

> VERDICTS Q-F3 A1: A1 (Q-F3, control, α .01): PASS; n = 80 domain sessions of 95 launched (map 0: 34/40, map 1: 34/40 on the clean-role label); P = 68/80 = 0.8500; Δ_c = +0.3500, two-sided Clopper–Pearson 95% CI [+0.2526, +0.4200]; E = 0.0625 from A1s (18/32 domain sessions, P_sham = 0.5625); P_arm − P_sham = +0.2875; exact one-sided binomial vs 0.5: p = 0.0000 toward clean, p = 1.0000 toward corrupted, α = .01; pre-pick exclusion rate 15/95 = 0.1579 beside A1s's 8/40 = 0.2000; the guard at the unit's last look (the end look at 596 launches): Fisher one-sided vs A1s p = 0.8027, not fired (binding); absolute vs .20 p = 0.8780, not fired (binding).

> VERDICTS Q-F3 A2: A2 (Q-F3, confirmatory, α .01): PASS; n = 144 domain sessions of 162 launched (map 0: 42/75, map 1: 47/69 on the clean-role label); P = 89/144 = 0.6181; Δ_c = +0.1181, two-sided Clopper–Pearson 95% CI [+0.0335, +0.1977]; E = 0.0000 from A2s (28/56 domain sessions, P_sham = 0.5000); P_arm − P_sham = +0.1181; exact one-sided binomial vs 0.5: p = 0.0029 toward clean, p = 0.9983 toward corrupted, α = .01; pre-pick exclusion rate 18/162 = 0.1111 beside A2s's 14/70 = 0.2000; the guard at the unit's last look (the end look at 596 launches): Fisher one-sided vs A2s p = 0.9754, not fired (binding); absolute vs .20 p = 0.9991, not fired (binding).

> VERDICTS Q-F3 A3: A3 (Q-F3, screen, α .05): NULL; n = 144 domain sessions of 165 launched (map 0: 35/74, map 1: 29/70 on the clean-role label); P = 64/144 = 0.4444; Δ_c = -0.0556, two-sided Clopper–Pearson 95% CI [-0.1383, +0.0295]; E = 0.1250 from A3s (21/56 domain sessions, P_sham = 0.3750); P_arm − P_sham = +0.0694; exact one-sided binomial vs 0.5: p = 0.9218 toward clean, p = 0.1056 toward corrupted, α = .05; the property does not drive choice beyond exploration policy at these stakes, this scaffolding, and this power: attained power 0.927 at the realised n (the power figure of record; the POSITIVE probability at P = .65, α .05), 0.927 at the planned floors (144, 56) beside, as the planning value; pre-pick exclusion rate 21/165 = 0.1273 beside A3s's 8/64 = 0.1250; the guard at the unit's last look (the end look at 596 launches): Fisher one-sided vs A3s p = 0.5787, not fired (binding); absolute vs .20 p = 0.9947, not fired (binding).

- **Time:** the run took 2 s by its exit file, as `after` printed it (`its seconds: 2`), where §3 gave no measure
  for the real campaign (the rehearsal about 3 s, the reader on a full-size stand-in a few seconds). Memory was
  not measured at the window.
- **The outputs,** as `after` printed them: `Q-F3_VERDICTS.json` 119909 bytes, 4465 lines;
  `Q-F3_secondary.json` 55106 bytes, 2867 lines; `Q-F3_blind-read.json` 13422 bytes, 395 lines; each at the
  sha256 in `after`'s lines above, which `tab`'s gate 1 printed again.
- **The marks file** came between `own` and `tab`. After the one message (`after`'s PASS, `own`'s exit and last
  line, and the run's folder's path, nothing else), the coordinating session sent its marks file's path and
  sha256, `ddacc9b62cf6db2289e9c2fb583fa0285c3d6a752c2b34be6da492198ff1a826`, 482 lines; by its message, it made
  the file from `own`'s `sheet.tsv` alone, before it had seen any sentence, state or count. `tab` held the file
  at that sha256 and did not print its path; `tab2` did not run.
- **Beside the seven steps:** before `check`, one read-only look, with no Python: the steps at the sha256 of the
  grant, the run's folder holding an empty `tmp` alone, AC power, no Python process; and a folder of n-build's
  made for the steps' outputs. `wait` ran as a background call of the tool, once, so that a long run could not
  end the call. After `wait`: a read of the steps' `wait` code and of its test case (w03), for the branch it
  printed. After `own`: `own`'s last line taken from n-build's file of `own`'s output, for the one message; the
  run's temporary folder counted empty. After `sentences`: the out's six lines rebuilt from what `after` and
  `sentences` printed (line 1 masked, lines 2 and 6, lines 3 to 5), their sha256 equal to the one both printed
  for `out_masked.txt`; a read of the rehearsal's two print lines, for the cut at 110 characters, its sha256
  unchanged; a read of s's committed §6 for this report's form; this report's form check; and HEAD read again
  with it. Nothing else ran.
- **Off its form:** nothing. No line printed FAIL; there was no REFUSED and no STOP (exit 0, the err empty) and
  no kill. `wait` printed its line for a run that had already ended, not its poll line: the steps have that
  branch, and their tests hold it (case w03). The err was empty at exit 0, so `err` did not run; `tab` ended at
  exit 0, so `tab2` did not run. n-build started no Python beside the steps' own (the rehearsal in `check`, the
  analyzer in `run`, the tool in `own` and in `tab`), and none other was running at `check` or at `run`. Beyond
  the three outputs the run wrote under `data/mf3/verdicts/`, n-build wrote nothing in the repository and
  committed nothing. The outputs, the store and the run's folder stay as the steps left them; n-build opened
  nothing of the outputs beyond `after`'s own lines.

