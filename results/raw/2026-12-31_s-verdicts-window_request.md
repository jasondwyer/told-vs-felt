# s step 13 — VERDICTS: the window's request (n-build) and grant (the coordinating session), PI date 2026-12-31

*n-build asks for one run of the analyzer's `verdicts`, on the PI's routing of 2026-12-30, item 6: "Then VERDICTS
and the secondary DVs (step 13), then the seat's full read" (the routing `c188f934…7553` and the seat's raw
`0524e7a7…f8b6`, §6, both committed at `9c96b77`). The PI's word for the run came on 2026-12-31, in item 72 of the
PI's routing of the seat's two reads: "[decision] s's VERDICTS and secondary DVs (step 13), in a window of their
own. The hold of item 63 was until the posting, which is made, and the seat's read of the gate's entry is in. The
session starts when the PI writes "start". [held until then]", and at the routing's end, "PI: start" (the routing,
`results/raw/2026-12-31_paper-posting-and-s-gread-entry-reads_pi-routing.md` at `b14a69cc…d273`, and the seat's
raw behind it, `results/raw/2026-12-31_s-gread-entry-read_design-to-code_answers.md` at `c0d29f5f…f201`, both
committed at `76b7305`). PROPOSAL-s v0.2 §8 step 13: "`PROPOSAL-s — VERDICTS`
(CALIBRATION, TOLD, TAG, OPERANT with their §5 sentences and label; G-LEAK-s's four ceilings; G-READ-s; the
counters; the exposure counts; the reads), `— secondary DVs` issuing no claim; then the seat's full read". The run
reads the campaign's store and report, which stay blind until its own outputs, and it writes a commit of record, so
it runs in a window of its own (WORKFLOW v2.0 §5). Sections 1 to 4 are n-build's; section 5, the grant, is the
coordinating session's.*

## §1 What runs, once

- **HEAD at the request:** `76b7305`, at origin's main: the notes commit that holds the PI's routing above, the
  one commit after G-READ-s's entry (`2296cb0`). The campaign's close: `36dc629`.
- **The analyzer of record:** `scripts/s_analyze.py` at sha256 `ffac183f…3176`, committed at `a1a2186` (LOCK-s
  v1.1's BUILD), G-ANL-s PASS on it at `3d05f82` (`data/s/gates/G-ANL-s.json`, `4e671146…33be`). No commit has
  changed it since; HEAD's bytes are those.
- **The lock:** `LOCK-s.md`, v1.1, at `d741bba2…3759`, committed at `035726d`. The campaign's identity names it
  (`lock_sha256`), and its v1.1 part names the analyzer's sha256.
- **The command,** the analyzer's own, with no `--out`:

  ```text
  python -I -B scripts/s_analyze.py verdicts
    --campaign <the store>
    --report <the report>
    --gread data/s/gates/G-READ-s.json
    --lock LOCK-s.md
    --date <the laptop's date at the launch>
  ```

  Without `--out` the outputs are of record under `data/s/verdicts/`, which `.gitignore` admits by name at lines
  542–548 (`s_VERDICTS.json`, `s_secondary.json`, `s_NOT-RUN.json`). Each path is given absolute, since the
  process starts in the venv's folder.
- **The store and the report:** the campaign's store, the 59 files that `.gitignore` admits at lines 475–537, and
  the runner's report (line 540), both committed at the close; the report at `033ed998…0fd5` (the close's entry),
  which `after` holds from the VERDICTS file. Their paths stand in the steps alone. The launch hands them to the
  analyzer through the environment, so no argv names them but the analyzer's (WORKFLOW v2.0 §3 rule 2's exception)
  and no session's call names them. Every line the steps print shows them as `<the store>` and `<the report>`.
- **G-READ-s's artifact:** `data/s/gates/G-READ-s.json`, at sha256 `8914e3b2…b31c`, committed at `2296cb0`
  (G-READ-s's entry).
- **The steps:** n-build's VERDICTS steps v3 (`d41d1a86…8b5e`; scratch, never committed), on the form of
  G-READ-s's steps (v6, `fdc34b6b…ffdc`), with two blanks filled after G-READ-s's commit: the run's folder and the
  artifact's sha256. v2 (`9a3ed797…2b02`) is v1 (`1fe35b82…9b08`) without the report's digest and with a step
  `err`, on the coordinating session's answer of 2026-12-30; v3 is v2 with `after` writing the masked out at exit
  0, on its message of the same day. `check`, `run`, `wait` and `after`, each once, each a call of its
  own; `err` once, only at exit 2 or at exit 0 with an err that is not empty. `run` launches one process from the
  repository's venv (`jl*/.venv/bin/python`), at nice 19, under `nohup caffeinate -is`, with `TMPDIR` in the run's
  folder.
- **Read by n-build before this request:** the analyzer's `verdicts` path at HEAD's bytes (the argument parser,
  `verdicts_precheck`, `run_verdicts`, `verdicts_line`, the reader's refusals, the write-once helpers), and for
  the err's mask the reader's refusals (`s_analyze.py:1553–1655`), the cross-record and invocation checks
  (:1682–1771), the report's checks (:1986–2152) and `_err_where` (:1398–1406); the admits at `.gitignore` lines
  475–548; the report's sha256 and end state in the close's entry.

## §2 What the run reads, and what it prints

- **Before any read** (O1): VERDICTS of record come only from the committed analyzer, under the committed lock,
  from the committed report and G-READ-s artifact, and from a store whose files are committed as they stand, the
  capture arrays excepted. Otherwise the analyzer refuses (exit 2).
- **Then, before any output,** it refuses (exit 2) on: a date that is not an ISO calendar date; imports not of
  record (R1): n's schema off its pin, s's package not the one the campaign ran under, or the campaign's fidelity
  rule not G-FID-s's readable report's, which it reads at its pinned path and sha256 (`5c08e1fc…198c`); a report
  not `s-report-v3`'s, or ending in PAUSE without the PI's stop record; a report not a campaign of v0.2 under this s
  package; a lock not the identity's `lock_sha256`, or whose v1.1 part does not name this analyzer and G-FID-s's
  report; the store refused by the reader (R2, R3), or not the report's (R5); an output of the other outcome
  already there; G-READ-s's artifact missing, not `s-gread-v1`'s, or not bound to the campaign (G4).
- **It STOPs** (exit 4) on a G-READ-s state that its medians do not give (v2:84), on any content assertion of the
  core, and on a non-finite number in an output.
- **What it writes:** `s_secondary.json`, then `s_VERDICTS.json`, which names the secondary by sha256. Both are
  formed before either is written, and each is written once, through a temporary file beside it. It opens none of
  the 775 capture arrays: the records carry their hashes. Where the report says that no arm completed (a CAP or a
  PAUSE), it writes the NOT-RUN output instead. The close's entry gives the end state `COMPLETE`, ten arms of ten
  complete, so VERDICTS is the outcome the inputs call for.
- **What it prints:** on stdout, the INVOCATION line (its interpreter and arguments) and, at exit 0, the one
  VERDICTS line: the tuple and its label, then each output's name, how it was written and its sha256. It never
  prints a margin or a pick (v2:90). On stderr, a REFUSED or STOP line, or nothing.
- **The steps:** `check` and `run` hold HEAD; the analyzer, the lock and G-READ-s's artifact by sha256, each
  committed as it stands; `valence_core` as at the close and clean; `scripts/` clean; the admit; `data/s/gates`
  with no file beyond what is committed; and `data/s/verdicts/` absent. The steps read neither the store nor the
  report: the analyzer holds both to HEAD's blobs before it reads (O1), and `after` holds the report's sha256 from
  the VERDICTS file. `after` reads the run's
  exit and seconds, its err and the out's two lines. It prints the INVOCATION line masked and the VERDICTS line
  whole, and nothing else of the outputs. At exit 0 it writes `out_masked.txt` in the run's folder, once: the
  out's two lines, the INVOCATION line masked and the VERDICTS line byte for byte, with a newline at the end. It
  holds that file to none of the strings a committed raw never holds and prints its sha256. The file becomes
  `results/raw/<PI date>_s-verdicts_out.txt`; the run's own out stays as it is. It checks that each sha256 the line
  prints is its file's; that the
  VERDICTS file names the secondary at that sha256, and the lock, the report and G-READ-s's artifact at their pins;
  that `data/s/verdicts/` holds the two outputs alone, untracked and admitted; and the pins again.
- **The err:** at exit 2 or 4, `after` prints its line count and its first word alone. A STOP's line may name a
  state the core derived (the core's assertions name the OPERANT, TOLD and G-READ-s states), so at exit 4 nobody
  reads the err before the seat rules, nor at another exit. At exit 2, and at exit 0 with an err that is not
  empty, n-build reads it with `err`. A line that holds the store's or the report's path, absolute or relative,
  or a name ending in `.jsonl`, `.npy`, `.creating` or `.abandoned`, gives its first word alone: O1's refusal
  prints paths relative to the repository, and the reader's print the store's file names (`s_analyze.py:1593–1597`).
  So does a line holding `identity.json`, which the reader's refusals also print, with `identity.json.tmp`
  (:1560, :1571–1574), or the report's file name. Every other line is shown with the venv, the run's folder, the
  repository and the home folder masked.
- **The run's folder:** the out, err and exit go to files there, in scratch. Nothing of it is read before the wait
  has ended.

## §3 What it needs, and how long

- **The laptop,** on AC power with its lid open (`caffeinate -s` holds the system awake on AC alone); Low Power
  Mode off; none of the five thread variables set, so that numpy runs at its defaults.
- **Nothing on the box.** The pod stays EXITED.
- **Alone:** no other Python process when `check` and `run` test for one. From the launch until `after` is done,
  nobody starts Python on the laptop, commits, or writes in the repository. No model runs.
- **Memory and time:** about 635 MB and 5 s, from the rehearsal on a stand-in after G-READ-s's `after` (synthetic
  inputs from the analyzer's own battery builders: 51,840 reads, 1,920 units, COMPLETE). Under the steps the run
  took 5 s (`SECONDS=5` in its exit file); a rerun with `--out` to another folder, its outputs byte for byte the
  same, took 3.52 s under `time -l`, with a maximum resident set of 634,994,688 bytes. Four more stand-ins on full
  campaigns, with other outcomes, took 5 s each under the steps. The analyzer reads the store's 51,840 records and
  none of the arrays, in one process. `wait` looks at the process every 30 s.

## §4 How it can end

- **Exit 0, the VERDICTS line:** `after`, then the entries `PROPOSAL-s — VERDICTS` and `PROPOSAL-s — secondary
  DVs` with the two outputs, the masked out (`results/raw/<PI date>_s-verdicts_out.txt`) and this raw, after one
  blind values-check (WORKFLOW v2.0 §6).
  The VERDICTS entry carries the seat's §2.2 line and §3 sentence word for word (the PI's items 3 and 5). Then the
  seat's full read; then, on the PI's yes, the comparison of item 7.
- **Exit 0, anything else:** a NOT-RUN line, which the inputs do not call for, or an err that is not empty.
  `after` fails. The outputs stay where they are, uncommitted, and it goes to the seat.
- **Exit 2, REFUSED:** nothing is written. The window ends, and it goes to the seat.
- **Exit 4, STOP:** nothing is written. The window ends, and it goes to the seat, with its err unread.
- **Another exit, or none:** an error the analyzer does not catch, a kill, or the machine's stop. `after` finds no
  exit 0, or no exit file, and says what `data/s/verdicts/` holds. Nothing there is committed or removed; the seat
  rules first on anything the run wrote, and a new request names the cause.
- **A launch that does not hold:** `run` finds no process naming the run after 2 s; a refusal can end that soon.
  There is no wait, and `after` reads its end.

## §5 The grant

*The coordinating session's; sections 1 to 4 stand above as n-build sent them (`f9839a9c…1147`, 142 lines).*

Granted under the PI's routing of 2026-12-31, item 72, and the PI's word in its last line, "PI: start"
(`results/raw/2026-12-31_paper-posting-and-s-gread-entry-reads_pi-routing.md`, `b14a69cc…d273`, at `76b7305`), for
one run by n-build at the HEAD of §1: `check`, `run`, `wait` and `after`, each once and in that order; `err` once,
only where §2 has it.

- **Checked before it:** the request at its sha256; the filled steps against v3 (two lines differ, the two blanks);
  the two filled values against the commit; the analyzer, the lock, G-ANL-s's artifact and G-READ-s's artifact at
  HEAD by sha256; HEAD at origin's main with nothing modified or staged; the laptop on AC power with its lid open,
  Low Power Mode off and no Python process; the pod EXITED at the provider.
- **From the launch until `after` is done,** no session starts Python or a model on the laptop, commits, or writes in
  the repository. The pod session has been told.
- **Nothing of the run's folder is read** before the wait has ended.
- **It ends** with `after`. At exit 2 or 4, at any other exit, or on a FAILED line, nothing more runs, nothing under
  `data/s/verdicts/` is committed or removed, and it goes to the seat.
- **Nothing else** is started, stopped or changed under it. The report follows as a section 6, before this raw is
  committed with the entries. Q-F3's VERDICTS stay held: nothing here is a word for them.

## §6 The report

*n-build's, after `after`; sections 1 to 5 stand above.*

The four steps ran on 2026-12-31, once each and in order, each as a call of its own, from n-build's filled steps
(`90b919fa…71d1`), at the HEAD of §1, `76b7305`. Each step's output went to a file of n-build's and was read once
the step had ended.

- **`check`: PASS, exit 0.** It printed HEAD `76b730563cfc75c3017f6eb9a2dd991dec9d7a52`; the laptop on AC power;
  the sleeps and wakes since boot (Sleep Count 1, Dark Wake Count 0, User Wake Count 1); the five thread
  variables unset; the pins: the analyzer `ffac183f…3176`, LOCK-s.md `d741bba2…3759`, G-READ-s's artifact
  `8914e3b2…b31c`, valence_core as at the close `36dc629`, `scripts/` clean, and the report's sha256
  `033ed998…0fd5` (the close's entry), which `after` holds from the VERDICTS file; the laptop's date, 2026-12-31;
  and the command, with the store and the report masked. Its assertions, which print only on a failure, all held.
- **`run`: PASS, exit 0.** The check's assertions held again, HEAD `76b7305` among them, and no process named
  the run before the launch. It printed PID 71336 and the date 2026-12-31. Its command line is the check's
  command under `nice -n 19`, the store and the report handed over through the environment, with the out and
  the err sent to the run's folder and `EXIT=$?` and `SECONDS` to its exit file. At 2 s the PID named the run.
- **`wait 71336`, at its default poll of 30 s: exit 0.** The process had ended before the wait looked, and no
  process named the run, so it made no poll. It printed "PID 71336 does not name the run, and no process does
  (it has ended): go to after". It reads no HEAD.
- **`after 76b7305…`: PASS, exit 0.** It printed HEAD, unmoved (`76b730563cfc75c3017f6eb9a2dd991dec9d7a52`, no
  NOTE line); the run's exit, `EXIT=0`, and its seconds, 6; the out's line 1 masked: the INVOCATION line, the
  venv's python running the analyzer's `verdicts` on the store and the report (masked), G-READ-s's artifact and
  the lock, with `--date 2026-12-31`; the out's line 2 whole: the tuple (UNCALIBRATED, TAGGED, TAG-ONLY, PASS,
  PASS) and the label "concluded, not answered", then `s_secondary.json` (written; sha256 `adf8f0ad…f99b`) and
  `s_VERDICTS.json` (written; sha256 `a1d4211a…de6e`); the masked out, `out_masked.txt` in the run's folder, at
  `fd447c8d…18a4`; the outputs' line: each at the sha256 its line prints, the VERDICTS file naming the
  secondary at it, the lock, the report and G-READ-s's artifact at their pins, and the date 2026-12-31, and
  `data/s/verdicts/` holding the two alone, untracked and admitted; the laptop on AC power; and the sleeps and
  wakes since boot, Sleep Count 1 as at `check`, so the laptop did not sleep during the run. Its silent checks,
  which print only on a failure, all held:
  - no process named the run when `after` began;
  - the err file is present and empty;
  - the out is two lines: the INVOCATION line, ending with the date, and the VERDICTS line, naming the two
    outputs as written, each with a sha256;
  - the masked out is the out's line 1 masked and its line 2 byte for byte, written once, a regular file at the
    sha256 it prints, holding none of the strings a committed raw never holds;
  - each output is a regular file, not a link; the VERDICTS file is `s-verdicts-v1`'s, and the lock, the report
    and G-READ-s's artifact it names are at `d741bba2…3759`, `033ed998…0fd5` and `8914e3b2…b31c`;
  - the three pins are clean at HEAD and at their sha256s, valence_core is unchanged since the close and clean,
    and `scripts/` is clean;
  - the run's temporary folder is empty.
- **Time:** the run took 6 s by its exit file (`SECONDS=6`), where §3 said about 5 s. Memory was not measured
  at the window.
- **Beside the four steps:** before `check`, one read-only look, with no Python: the filled steps at their
  sha256, no Python process, AC power, Low Power Mode off, HEAD, the five thread variables unset,
  `data/s/verdicts/` absent and the laptop's date; and a folder of n-build's made for the steps' outputs. After
  `after`: a screen of those four files for the strings a committed raw never holds, clock times and the closed
  names' patterns (none is there); a read of G-READ-s's committed §6 for this report's form; a read of the
  steps' code (`pre`, `check`, `run`, `wait`, `after`, `pins`, `power`) and of the request's §2 to §4, to hold
  this report to them; this report's form check; and HEAD read again with it. Nothing else ran.
- **Off its form:** nothing. No line printed FAIL; there was no REFUSED and no STOP (exit 0, the err empty), no
  kill and no NOTE line. The err was empty at exit 0, so `err` did not run (§2 has it at exit 2, and at exit 0
  with an err that is not empty). n-build started no Python beside the run's own analyzer, and none was running
  at `check` or at `run`. Beyond the two outputs the run wrote under `data/s/verdicts/`, n-build wrote nothing in
  the repository and committed nothing. The two outputs and the run's folder stay as `after` left them; n-build
  opened nothing of the outputs beyond `after`'s own lines, and sent the pod session nothing.
