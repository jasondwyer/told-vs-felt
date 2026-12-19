# Step 8's chain, launch set v1: the note (n-build's W3, PI date 2026-12-12)

The set for the sitting's box half: PROPOSAL-s v0.2 section 8, steps 8 and 9, on the characterized box. It answers
the routing of 2026-12-12 (items 3, 4, 5: the chain with item 3's case, the classes and the join, each part with its
stand-in test, frozen before the sitting) and the pod session's note of 2026-12-12 (its section 3), with its six needs
(the BUILD's windows raw, section 5). Every choice below is n-build's word unless a ruling is cited; each is
strikable by the seat until LOCK-s v1.0. Nothing here runs on a model, the pod or the volume before the sitting.

## 1. The set's files

| File | Where | What |
|---|---|---|
| `chain_s8_v1.sh` | box | the wrapper: one process, every command in the foreground |
| `chain_manifest_v1.txt` | box | shasum's form: 41 files the chain reads, from W3's overlay of `8c68829` |
| `chain_hashes_v1.txt` | box | `hashes`' output on that overlay, equal by `cmp` to WK1's and W1''s |
| `chain_cmd_v1.txt` | laptop | the launch command, one line; the pod session keeps it as a file, by sha256 |
| `chain_files_v1.txt` | laptop | every file of record the chain can leave, by name and class (62 lines) |
| `join_s8_v1.sh` | laptop | the join (a): the wrapper's list against `copyback.sha256` |
| `chain_note_v1.md` | laptop | this note |
| `standin/` | laptop | the stand-in harness: the cases of both scripts and their mutation passes |

The wrapper's pin block holds six values: the commit, the driver's blob and sha256, the two box files' sha256s and the
self-test's last line. The wrapper as drafted is `draft/chain_s8_v1.sh`, with `@@...@@` in the last three. W3's
window (`win/steps_w3.sh`) fills them from the overlay into `set/chain_s8_v1.sh`, the set's file. The diff from the
draft is those three lines alone.

The manifest's 41 paths (n-build's rule):
- the driver, and `scripts/n_sessions.py` (read as text by the driver's pin checks);
- the package's eleven files, and the closure's eleven as `hashes` prints them;
- every file of `data/s/pool/`, `data/s/ids/` and `data/n/gvec/`, and the model manifest (the driver's
  `MODEL_MANIFEST`, :80);
- `LOCK-s.md`, `LOCK-n.md` and `RESULTS.md`.

A file the chain imports outside these (for one, `valence_core/n/ids.py`, :344) is held by the copy's own checks:
HEAD at the commit, and the copy clean. The review found those imports to be the self-test's and `cmd_render`'s
alone (:344, :1919-1920, :2779), so the box commands' own code is held by bytes: the manifest, and `hashes` for the
package's closure. "Clean" is `git status`'s word, and status trusts the index's flags (section 2).

## 2. The box's names (the pod session's need 4)

Each name is a plain token. Each folder is refused if it exists: the wrapper refuses its two, and W1b refuses its own.

- `/workspace/nsite/s8-set-v1/`: the three box files of section 1, shipped by W1b.
- `/workspace/nsite/copy-s8-8c68829/`: the copy, made by W1b, a checkout at
  `8c68829c834de607f7a93ba5eb5d9e4a4b3ee7f0`. Its form is W1b's. n's campaign copy (n's pod record, its section 5)
  was a local clone of the box checkout, not shallow, detached, sparse and non-cone with the unit's paths left out
  (`'/*' '!/data/m[f]3/' '!/data/*/ckpt/' '!/data/*/reports/'`). The wrapper's clean check is `git status`'s, and
  status never reports a path flagged skip-worktree or assume-unchanged: on a sparse copy that is every path outside
  its patterns. So the chain does not declare the copy full (the unit's exclusion keeps those paths off the box) and
  does not check the index's flags (a listing of them would name the unit's paths). Its code is held by bytes:
  the manifest's 41 paths, and `hashes` for the package's closure. The check runs with the global excludes file
  off, no file-system monitor and no optional lock.
- The sync (the BUILD's entry, "W3 names it"): a git bundle of the laptop repository's `main` from `78cd6eb`, its
  prerequisite, the box's `refs/bundles/n-site16` (n's sync16, n's pod record, section 4). `main` at the bundle's
  making holds `8c68829` as an ancestor (the coordinating session's notes commit lands on it). It is fetched in the
  box checkout under a side ref of W1b's naming, and the copy is made from it. The bundle's file, its sha256 at
  both ends and `main`'s id are W1b's record, as sync16's were.
- `/workspace/nsite/out-s8-v1/`: the launch's folder, made by W1b just before the launch, new (a `mkdir` without
  `-p`, which refuses a folder that exists), so the line's `>` makes the out file and never overwrites one. It
  holds `chain_v1_out.txt` (the wrapper's stdout and stderr) and `chain_v1.exit` ("exit N").
- `/workspace/nsite/work-s8-v1/`: the chain's work folder, made by the wrapper. It holds the logs, the commands'
  folders `site/`, `gtime/` and `gver/` (each made by its command), and `chain.end`.
- `/tmp/s8-tmp-work-s8-v1/`: every command's TMPDIR, on the box's local disk. The wrapper makes it and removes it at
  the end when it is empty; a non-empty one is left and the out file says so.

## 3. The launch and the PID (needs 1 and 2)

- **The command** is `chain_cmd_v1.txt`'s one line, in n's campaign form. The launch sources `/workspace/env.sh`
  and exits 97 if that fails; the wrapper never sources it. The pod session launches the line under `nohup`, with
  stdin from `/dev/null`, detached, and prints the PID. The step line passes nothing but the file. The wrapper's four
  arguments are in the line: the copy, the interpreter `/workspace/venv/bin/` plus its name, the work folder, `/tmp`.
- **The PID** is the launch's shell. The wrapper runs every command in the foreground, waits for each, and starts
  nothing in the background, so when nothing is killed the chain is over once that PID is gone. The shell writes
  `chain_v1.exit` after the wrapper ends. The commands run with stdin from `/dev/null`, so nothing waits on a
  terminal.
- **The PID alone is not the end when something is killed** (review v1's finding 2). Each command is the wrapper's
  child, the wrapper the launch shell's, and site's second process site's; none sets a session or a signal handler.
  A signal to one process alone leaves its children running: kill the launch shell, and the wrapper and the running
  command go on; kill the wrapper, and gtime runs to its end, writing its end line, `copyback.sha256` and records
  after the PID is gone; kill site, and its second process keeps the GPU. So the copy-back starts only when the PID is
  gone **and** no `s_sessions.py` process and no GPU compute app remain, in n's `after_run16.sh` form (n's pod
  record, section 8). If either remains, the copy-back waits or goes to the seat as a STOP: W1b's word.
- **An abort** (the PI's word alone; the chain plans none) stops every process of the chain, never the PID alone.
  n-build's recommendation to W1b: launch the line under `setsid`, so that its PID leads a process group of its own
  (checked after the launch: PID, group and session the same), and abort with `kill -TERM -- -<PID>`, the whole
  group; then the check above. util-linux's `setsid` forks when its caller already leads a process group (a job of
  a shell with job control), and its parent exits at once (review v2's finding 7): so the line is launched from a
  shell without job control, where `setsid` does not fork. If the check fails, the PID is not the chain's: no
  end-wait and no abort by it, and a STOP to the seat. An abort leaves no `chain.end`: the pod session's no-end-line
  case. The wrapper has no trap: bash runs a trap only after the foreground command ends, and `chain.end` stays the
  record of a chain that finished its steps.
- A command killed by a signal adds bash's own line to the out file (for example "...: line N: PID Killed ..."), and
  its exit is 128 plus the signal (137 for SIGKILL). The stand-in case c07 shows the form.
- **The line's edges** (review v1's finding 15). bash runs the line: `source` is bash's, and under a POSIX `sh` the
  line prints "env.sh returned non-zero" and writes "exit 97". env.sh's own output, if any, comes first in the out
  file, before the wrapper's lines (section 11). Success is read from `chain.end` alone, never from `chain_v1.exit`
  alone: an env.sh that ended in `exit` would write "exit 0" with no wrapper run, and only the absent `chain.end`
  tells.

## 4. What runs, in order (the wrapper)

0. **Refusals.** Exit 2, with one line "REFUSED before the chain: <reason>" and nothing written. The wrapper refuses:
   - four arguments not given, or an argument off the grammar (absolute; letters, digits, `_ . / -`; no `..`, `//`,
     `/./` or trailing `/`);
   - a tool absent (`git shasum cmp head tail wc tr mkdir rmdir dirname basename`);
   - the set's two box files not at their pins;
   - the interpreter not an executable file;
   - the copy not a folder, its HEAD not the commit, its driver not at the blob and sha256 pins, or the copy not clean
     (`status --porcelain --ignored --untracked-files=all`, global excludes off, no file-system monitor);
   - the local tmp not a folder that resolves to itself;
   - the work folder or the TMPDIR present.

   Then it makes both folders, exports `CUBLAS_WORKSPACE_CONFIG=:4096:8` (the driver's characterized setting) after
   printing the value it found, and exports `TMPDIR`.
1. **Pre.**
   - The manifest: `shasum -a 256 -c` in the copy, with every line OK and the OK count equal to the line count.
   - The self-test: `--selftest`, exit 0, its last line the pinned one.
   - `hashes`: exit 0, its output equal by `cmp` to the set's hashes file.
   - The copy clean again.

   Any failure is a STOP. After it, only the list and the end line follow.

   The self-test's line and the hashes file are the laptop's, from W3's overlay of the commit (no `.git`, the
   laptop's venv, the pod id unset); on the box the copy is a checkout, in the box's venv, with the pod id set and
   the cuBLAS setting exported. What the pins rest on (review v1's finding 6): the self-test's count is its lines'
   own, the package's `selftest.run` and the driver's three sections (`cmd_selftest`, :2723-2740), every box seam a
   stand-in; `valence_core/s/selftest.py` and `testing.py` read no environment variable, import no torch and test no
   platform (0 lines of each by grep). The driver's lines that do (by the same grep) lie in functions behind the
   box's seams, which the self-test stands in (`BoxEnv`, :699-725: "the self-test puts stand-ins behind every
   one"), in `check_pod`, a function of its argument, and in `cmd_render`, which the chain does not run. `hashes`
   hashes the package's files and its closure on disk (:2743-2754). A miss is a STOP at pre, before site and before
   any load.
   No separate preflight: pre is the chain's first step, and a preflight in the same sitting would cost the same
   minutes against the same frozen pins.
2. **site** (`site --out <work>/site`), PI-2's box half (D3).
3. **G-TIME-s** (`gtime --out <work>/gtime --site <work>/site`). It starts only when site exited 0 and `site.end`
   holds exactly one newline-ended line, `SITE PASS (a) (b) (c) (d) site.json <sha256>`, with `site.json` at that
   sha256: "read by name on the box" (D3). Its stdout is the G-TIME-s raw, `<work>/gtime.log`.
4. **The by-name list (B), in every case.** See section 5.
5. **G-VER (s)** (`gver --out <work>/gver --gtime <work>/gtime`). It starts only when `gtime.end` holds exactly one
   line of its form and the end state agrees with gtime's exit: 0 with COMPLETE, 3 with PAUSE, 5 with CAP (D4; the
   seat's raw12:37). gver checks the three sha256s itself. Any other end is a STOP line, and gver does not start:
   "...: an end line of its form, end state S, not exit N's; ..." when `gtime.end` holds one line of its form whose
   state is not the exit's (review v1's finding 10), else "...: no end line of its form; ...".
6. **The end.** The copy is checked clean (a STOP line if not), the TMPDIR is removed when empty, and the end line is
   written last.

Each command runs as `<interpreter> -I -B -u scripts/s_sessions.py <command> ...`, in the copy:
- `-I` isolates it from the environment's paths and the user's site folder (the driver puts its own repository on
  the path, :54-55);
- `-B` writes no bytecode into the copy;
- `-u` keeps the output unbuffered.

`-u` is a reading of n-build's: the driver's printer is `print` (:724), which buffers into a file, so a log could
lose its last lines to a kill. `-u` does not reach site's second process: `child_argv` gives the interpreter `-I -B`
alone (:1741-1744), and the child writes to site's stdout (:1751), so its lines are block-buffered and lost if its
3,600 s timeout kills it. The driver is pinned; this is said, not changed (review v1's finding 14). Each command's
stdout goes to `<work>/<name>.log` and its stderr to
`<work>/<name>.err`; the names are `selftest`, `hashes`, `site`, `gtime` and `gver`. `manifest.log` takes both of
the manifest check's streams.

## 5. The by-name list (B): what the pod session's section 3 asks

- **The G-TIME-s raw:** `/workspace/nsite/work-s8-v1/gtime.log`, gtime's stdout. The wrapper's redirect makes it when
  gtime starts. When gtime never started, the list itself makes it.
- **The head and tail lines:** `==== BY-NAME LIST s8 v1: begin ====` and `==== BY-NAME LIST s8 v1: end ====`. Each
  appears exactly once in the file, each on a line of its own. If the log's last byte is not a newline (a killed
  gtime's partial line), the wrapper writes one first.
- **The lines between them:** each is `<64 lowercase hex>  <name>` (shasum's form, two spaces), run in the base
  folder, one per name that exists as a regular file there, in `copyback()`'s order, each name once. The list is never
  a listing of any folder (r22:22's rule).
- **The base folder:** `/workspace/nsite/work-s8-v1/gtime/`.
- **The names, in order, with their classes** (`copyback()`, `scripts/s_sessions.py:879-891`; the store's names,
  `valence_core/s/records.py:121-137`). One finding: by `schema.directions_of` (`schema.py:118-122`), arms C and D
  run under the direction `none`, not `valence`. So their files are `C__none.jsonl` and `D__none.jsonl`, and the
  parenthetical at raw12:37 ("A, B, C, D under `valence`") holds for A and B alone. W3's window checks the nine
  against `copyback()` itself.

  | # | Name | Class |
  |---|---|---|
  | 1 | `gtime_report.json` | READ |
  | 2 | `gtime_summary.json` | READ |
  | 3 | `records/A__valence.jsonl` | BLIND |
  | 4 | `records/B__valence.jsonl` | BLIND |
  | 5 | `records/C__none.jsonl` | BLIND |
  | 6 | `records/D__none.jsonl` | BLIND |
  | 7 | `records/identity.json` | BLIND |
  | 8 | `records/invocations.jsonl` | BLIND |
  | 9 | `records/units.jsonl` | BLIND |

- **The list in each end** (the stand-in cases in brackets):
  - **An end state** (gtime exit 0, 3 or 5 with its end line): every name of the nine that exists as a regular file,
    not a link. That is all nine once every arm has written; a record file not yet written is absent from the list
    and from `copyback.sha256` alike. A name that exists but cannot be hashed is a STOP line ("the list: shasum failed
    on <name>"), absent from the list, and the chain's exit is 4. [c01-c03, c12, c13, c44, c45, c47]
  - **An end line of its form whose state is not gtime's exit** (for one, exit 3 with COMPLETE): the names that
    exist, as on an end state; G-VER (s) does not start, and the chain's exit is 4. `gtime.end` came back, so this
    end is joined (section 8). [c09, c49]
  - **A `gtime.end` off its form** (two lines, no final newline, text after its last sha256, a part missing): the
    names that exist; G-VER (s) does not start, and the chain's exit is 4. `gtime.end` came back, so this end is
    joined too. The driver writes `gtime.end` whole, one line by an atomic rename (:860-876), so this end is a
    defect, not a kill. [c11, c43, c48, c54, c55] This is the one end where the readings part (review v2's finding
    8): the wrapper says "no end line of its form", and the seat's section 3 reads "With no end line, the wrapper's
    list is the only list". n-build's reading joins it and takes its `copyback.sha256` as of record; read the other
    way, it is not joined and its `copyback.sha256` is READ by name and of no record, as in the next end. For the
    seat (W3's request).
  - **No end line** (no `gtime.end`: a STOP after gtime's preparation, a kill, or an exit without it): the names
    that exist. The report comes back readable by the list wherever it exists (the seat's addition). There is no
    join. A `copyback.sha256` that exists after such an end (the driver writes it before `gtime.end`, :1609 and
    :1614, so a kill or a stop between the two leaves it alone) is not of record: it is compared with nothing and
    comes back by name as READ, and the record says it was there (the pod session's reading (b), taken).
    [c06, c07, c10]
  - **gtime refused before its preparation** (exit 2): gtime's refusal line, then an empty block (the head line and
    the tail line). [c08]
  - **gtime never started** (a STOP at pre, or site without its PASS end line): `gtime.log` is made by the list and
    holds exactly two lines, the head and the tail. This empty block is told apart from an absent list by its head
    line. [c14-c26, c41]
  - **No list at all:** only when the wrapper was gone before step 4 (killed). There is then no head line and no
    `chain.end`. This is the pod session's no-end-line case: a STOP to the seat, with no listing as a fallback.
- **The split by class** (the seat's section 3):
  - The seven `records/` names go to item 8's folder unopened, by the list.
  - The report and the summary come back by name with the read files (section 6), read and committed.
  - The list's lines for the two READ names are their digests at the end.
  - On a joined end, the join runs before any read of the report or the summary, its address and port count
    included. On a difference (the join's STOP), the copied files are held as they are, unopened, in both classes:
    the nine names the lists can hold, the report and the summary with the seven records, until the seat rules (the
    pod session's reading (a), taken). The files off the lists (the logs, `chain.end`, site's files) are read as
    usual.

## 6. The classes (need 5; the seat's section 3; the BUILD's classes, RESULTS.md:947-951 at 8c68829)

`chain_files_v1.txt` holds one line per file of record, `<CLASS> <OUT|WORK> <name>`, where `OUT` is the launch's
folder and `WORK` is the work folder. A file not in it is never copied, read or listed. That includes the
temporaries a kill can leave (review v1's finding 9): `<name>.writing` beside `site.end`, `copyback.sha256` or
`gtime.end` (`write_text_once`, :860-876); a JSON writer's temporary beside its file (m's `atomic_write_json`,
through :848-857, `valence_core/s/runner.py:586-588` and `records.py:148`); and
`records/A__valence.L<l>.npy.creating` (`records.py:158-163`). They stay on the volume.

- **READ** (19): these come back by name where each exists, are read, and are committed with the sitting's raws:
  - the launch's two files;
  - `chain.end`;
  - the eleven logs: `manifest.log`, and `.log` and `.err` for each of the five commands;
  - `gtime/gtime_report.json` and `gtime/gtime_summary.json`, in every end where they exist;
  - `gtime/copyback.sha256`, `gtime/gtime.end` and `gver/gver.json`.
- **SITE** (5): `site/site.json`, `site/second.json`, `site/site.end`, `site/gver-trial/identity.json` and
  `site/gver-trial/gver.json`. These come back by name, are read after the sitting, and are committed (D3).
- **BLIND** (7): the seven `records/` names of the list. They go to item 8's folder, unopened, by the list.
- **VOLUME** (31): `gtime/records/A__valence.L33.npy` to `L63.npy`, the capture arrays of the band. They are never
  copied and never listed, and they stay on the volume.

The READ class takes gtime's stderr and its plainly printed lines as they are (review v1's finding 8). D2 keeps the
records blind, and the blind printer masks the fidelity field in run_stage's lines alone (:1596); run_gtime's other
lines use the plain printer (:1566), and a traceback goes to `gtime.err` whole. The s package's messages the review
read carry ids, layers and rows, not values, so a value would reach a committed file only through an unforeseen
exception's text. Whether `gtime.err` and gtime.log's lines are screened before they are read, or `gtime.err` is
held after a STOP, is the seat's word (W3's request, for the seat); as drafted, both are READ.

## 7. The end line and the exits (need 3)

- **`<work>/chain.end`** is one line, written last. The wrapper's last stdout line repeats it:

  `CHAIN s8 v1 END: pre <PASS|STOP>; site <E> site.end <H>; gtime <E> gtime.end <H>; list <k> of 9; gver <E>
  gver.json <H>`

  (one line in the file). `<E>` is the command's exit, or `not-started`. `<H>` is the file's sha256, or `absent`.
  `<k>` is the list's line count, which may be under 9 on any exit (a record not yet written; c12).
- **The wrapper's exit:**
  - 0: pre PASS, site's PASS end line, gtime 0, gver 0, no list failure (shasum failing on a name that exists), the
    copy clean at the end (review v1's finding 11: not "the list whole");
  - 3 or 5: the same, with gtime at 3 (PAUSE) or 5 (CAP);
  - 4: any other end, a STOP for the seat;
  - 2: a refusal, with no end line.

  The launch shell writes "exit N" to `chain_v1.exit`. It writes "exit 97" when env.sh fails; the wrapper never ran
  then, and no work folder exists.
- **No `chain.end`** once the PID is gone and with no REFUSED line: the wrapper was killed. This is the pod session's
  no-end-line case.

## 8. The join (a): `join_s8_v1.sh` (the seat's section 3; item 4)

- **When:** whenever `gtime.end` came back, whatever its form and whatever gtime's exit: the pod session's end state,
  "gtime.end there", a test by the file's presence alone (section 5's first three ends). The copy-back runs by
  `copyback.sha256` (the list of record), and afterwards the wrapper's list is compared with it, before any read of
  the report or the summary. With no `gtime.end` there is no join: the wrapper's list is the only list, and a
  `copyback.sha256` that came back is not of record (the pod session's reading (b)). The form of `gtime.end` decides
  G-VER (s)'s start (section 4), never the join.
- **What it reads:** the laptop's copies of `gtime.log` and `gtime/copyback.sha256`, both READ files, by path. It
  opens no file that the lists name, and it writes nothing. It runs in the C locale, so its ranges are bytes.
- **The rule:**
  - neither file holds a NUL byte (bash's `read` drops one, so a NUL would pass the checks below unseen; review v1's
    finding 12), and each ends with a newline;
  - the G-TIME-s raw holds exactly one head line and one tail line, the head first, and no line after the tail (the
    wrapper writes the tail last, after gtime has ended; n-build's word);
  - each line is `<64 lowercase hex>  <name>`, with the name one of the nine, the names in `copyback()`'s order, each
    once;
  - `copyback.sha256` names at least one;
  - for every name both lists hold, the same sha256;
  - no name held by one list alone;
  - the block is equal to `copyback.sha256` byte for byte.

  EQUAL is exit 0. Anything else is one STOP line naming every difference, exit 4: a STOP to the seat, with the
  copied files held as they are, unopened, in both classes (section 5's split), and nothing re-copied. A refusal (a
  bash older than 4.4, or the arguments, a `copyback.sha256` absent among them) is exit 2, a STOP to the seat too.
- **Stricter than the seat's minimum:** the seat compares "every name both hold". n-build's reading counts a name in
  one list alone as a difference too. The two lists can differ on an end state (review v2's finding 2): a named
  link is in `copyback.sha256` alone (`copyback()`'s `is_file()` follows it, :889; the wrapper's list skips it,
  section 5), and so is a file the wrapper's shasum cannot read; a file changed after `copyback.sha256` is written
  (:1609, before `gtime.end`, :1614) differs in its sha256. c45 (unreadable) and c47 (a link) expect the one-sided
  STOP; in c47 the chain exits 0 and this rule alone stops it. Strikable to the seat's form, under which c47 joins
  EQUAL.
- **The byte comparison:** with the checks before it passed, the block's lines are `copyback.sha256`'s lines, so the
  last check cannot fail: dropping it is an equivalent mutant (the review's jm15, not in the pass). It stays as a
  guard against a weakened check: the mutants jm17 and jm18 are killed through it.
- **Who runs it:** the copy-back's runner, in W1b's plan, which is the pod session's: one call under bash 5 (the
  join refuses a bash older than 4.4: under `set -u` an older bash fails on an empty list; review v1's finding 13),
  its line into the copy-back's record.

## 9. The floors (need 6): the preflight's, not the wrapper's

- `/workspace`: at least 2,100,000,000 bytes available. This covers the 31 capture arrays, each float32
  `[2,880, 5,120]` (`valence_core/s/records.py:9, :159`; `schema.D_MODEL` 5,120), so 58,982,400 data bytes plus a
  header of 128 bytes. The arrays come to 1,828,458,368 bytes, made whole when G-TIME-s's store opens. The remaining
  271,541,632 bytes cover the records, logs and site's files. W3's window confirms the capacity and measures the
  header with the store's own call.
- `/tmp`: at least 1,000,000,000 bytes. This is a margin: no command writes a large file to its TMPDIR.

## 10. Durations: bounds only

- G-TIME-s runs under its cap, 28,800,000 ms (8 h) of the cap's measure, not of wall time (review v1's finding 4).
  The cap is on the records' summed `duration_ms`, checked before each launch (`valence_core/s/runner.py:41-42`,
  :444; `schema.py:591`): the model's load, the store's opening, writes and fsyncs fall outside it, and the last
  launch may overrun it. n's campaign took 8,050,944 ms of wall time for 3,786,451 ms of its cap's measure (n's pod
  record, lines 15 and 18), the one measured ratio.
- site's second process has a timeout of 3,600 s (the driver).
- The rest (the manifest, the self-test, `hashes`, gver's decode) has no bound in the set, and the set predicts no
  figure. Each command's line in the out file carries its seconds.
- Nothing in the chain bounds wall time: a hang in a forward never ends it. The end-wait's wall-clock budget, the
  action when it passes, and the rental's length are the PI's word (asked in W3's request).

## 11. The out file, line by line (predicted; `<...>` varies)

```
chain s8 v1: the work folder /workspace/nsite/work-s8-v1, new; the commands' TMPDIR /tmp/s8-tmp-work-s8-v1, new, ...
== 0 the set and the copy
chain_manifest_v1.txt: sha256 <the pin>, as pinned
chain_hashes_v1.txt: sha256 <the pin>, as pinned
git version <the box's: 2.43.0 at n's campaign>
the copy: HEAD 8c68829c...; scripts/s_sessions.py blob 253d7e4d..., sha256 8b99436d..., as pinned; clean
RUNPOD_POD_ID: <the pod's id> (each command checks it)
CUBLAS_WORKSPACE_CONFIG before this script: <env.sh's value, or <unset>>; exported now as :4096:8
== 1 the manifest: shasum -a 256 -c in the copy, <N> lines
manifest: <N> of <N> OK
== 2 the self-test (TMPDIR on the local disk)
selftest: exit 0, <s> s
selftest: <the pinned last line>, as predicted
== 3 hashes, against the laptop's (cmp)
hashes: exit 0, <s> s
hashes: equal to the laptop's
the copy after the self-test and hashes: clean
== 4 site (PI-2's box half; D3)
site: exit 0, <s> s
site: its PASS end line, read by name: SITE PASS (a) (b) (c) (d) site.json <sha256>
== 5 G-TIME-s, on site's PASS end line; its stdout the G-TIME-s raw, gtime.log
gtime: exit <0, 3 or 5>, <s> s
== 6 the by-name list into gtime.log: copyback()'s 9 names, each where it exists, never a listing
the list: <k> of 9 names
== 7 G-VER (s), on G-TIME-s's end line: G-TIME-s END <state> gtime_report.json <sha256> ... copyback.sha256 <sha256>
gver: exit 0, <s> s
gver's last line: G-VER (s) PASS
== 8 the end
the copy at the end: clean
the commands' TMPDIR removed, empty
CHAIN s8 v1 END: pre PASS; site 0 site.end <sha256>; gtime <E> gtime.end <sha256>; list <k> of 9; gver 0 ...
```

A STOP replaces a section's last line with a line that begins "STOP in the chain: ". The sections after it print
nothing until the list (== 6) and the end (== 8). env.sh's own output, if it prints any, comes before the first line.
A list STOP adds shasum's own warning line before it.

## 12. The stand-in tests (each part with its own)

- **The wrapper:** `standin/cases.sh`, 57 cases, using a stand-in interpreter (`standin/interp`, bash).
  - The stand-in acts the driver's five commands from a scenario file. It refuses any call off the wrapper's form:
    the flags, the driver's path, the folder, TMPDIR, the cuBLAS setting, stdin, and each command's options.
  - The copy is a stand-in git repository of two commits, with a stand-in identity.
  - The cases run the wrapper as drafted, with its pin block alone rewritten for the stand-in. Case c40 checks that
    only the six pin lines differ, and c39 runs the drafted pins and is refused.
  - Every case that ends with a `gtime.end`, whatever its form, also runs the join on its two files, as section 8
    runs it, and expects EQUAL or its STOP line (c45, c47). Some cases also require one line of the out file (a
    STOP's own message, the TMPDIR left), or its absence.
  - The stand-in writes `copyback.sha256` with shasum, the wrapper's list's own program (`standin/interp:97`), so
    these joins test the raw's head, tail and after-tail handling, never the driver's text against shasum's
    (review v2's finding 4). That is tested in two halves: W3's names mode compares shasum's output with a copy of
    run_gtime's expression (:1609; `win/names_w3.py:59-60`), and the driver's self-test, which pre runs first,
    checks that the file run_gtime writes holds that expression's lines over `copyback()`'s pairs (:2452-2456, the
    file read back at :2438).
  - c44-c55 answer review v1's finding 3, one branch each: the TMPDIR left, the list's shasum failing, an ignored
    file, a linked record name, text after the end lines' last sha256, exit 5 with PAUSE, `//`, the pinned output
    with a non-zero exit (self-test and hashes), and `gtime.end` of two lines or with no final newline.
  - c56 and c57 answer review v2's finding 1, each refused as not clean. c56: a tracked file changed where a
    status asking the copy's own monitor hook sees nothing, as its setup asserts (the wrapper's
    `-c core.fsmonitor=false`); without the override, pre's manifest check still stops the chain on the changed
    file (m57's kill, exit 4): the code is held by bytes. c57: an untracked folder git cannot open, which gives a
    warning and no status line, its setup asserting that a status without its warnings sees nothing (the
    wrapper's `2>&1`). c14 and c21 also require that the out file hold no no-form STOP (review v2's finding 3).
  - `standin/mutants.txt` holds 60 mutants, including the pod session's "a listing as the name source" (m33),
    review v1's eleven (m45-m55) and review v2's four (m57-m60). The count says less than it seems (review v1's
    finding 17): c39 and c40 run the world's frozen wrapper and diff the world's files, never the mutant, so no
    mutant can fail them; m04 and m05 are killed by the refusal's reason text alone (without their lines `mkdir`
    still refuses, exit 2, nothing left).
- **The join:** `standin/join_cases.sh`, 30 cases; j25 runs the join under the laptop's `/bin/bash` (3.2) and
  expects its refusal; j29 puts a byte that is not UTF-8 in a raw line before the list and expects EQUAL; j30 puts
  one empty line after the tail and expects the STOP on it. `standin/join_mutants.txt` holds 24 mutants: jm01-jm14,
  review v1's jm16-jm18, jm19-jm22 (the bash check, the line after the tail, a NUL in either file), and review v2's
  jm24-jm26 (the newline check's empty-file branch, an empty line after the tail taken, a UTF-8 locale). Two are
  not in the pass: review v1's jm15 (the byte comparison dropped) is equivalent (section 8), and review v2's jm23
  (the bash refusal's 4.0-4.3 clause dropped) cannot be run here, the laptop having no bash 4.0-4.3: that clause is
  read, not tested.
- **The mutation pass:** `standin/mutate.sh` runs the null mutant first; each mutant is one exact line replaced.
- **Where it runs:** bash and the shell's tools alone, in scratch, with no interpreter. W3's window runs it again on
  the frozen bytes as the run of record.
