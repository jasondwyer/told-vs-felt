# The campaign's chain, launch set v2: the note (n-build, PI date 2026-12-20)

The set for the campaign's sitting: PROPOSAL-s v0.2 section 8, step 11, under LOCK-s v1.0 (`LOCK-s.md`
`bbfd3a7b…a356`, committed at `1ed724a`), on the characterized box. It answers the PI's routing of 2026-12-20, item 4
("the chain's v2 with its own names, the campaign command under v1.0, the .gitignore admits named one by one, the
classes, the join, the captures' copy at the close; stand-in tests and a blind launch review; frozen before the
sitting; the seat reads its request"), and that of 2026-12-19, item 6. It is sitting 1's set v1 (its wrapper
`chain_s8_v1.sh` `f3dc9007…7ce7`, its join `join_s8_v1.sh` `91cce137…b72a`, its note `be9ba106…5e07`) in its v2 form
with its own names: the seat's ruling on W3's flag 7 (sit:43), "the campaign's set is that v2's form, its own names".
Every choice below is n-build's word unless a ruling is cited; each is strikable by the seat at its read of the
window's request. Nothing here runs on a model, the pod or the volume before the sitting.

Citations: sit:N is the seat's raw of 2026-12-19 (`cd5b8caa…3df8`) at line N; L:N is `LOCK-s.md` at `bbfd3a7b…a356`;
R:N is `RESULTS.md` at `1c6487c`; v2:N is PROPOSAL-s v0.2; `:N` alone is `scripts/s_sessions.py` at its pinned blob;
"v1's note" is `chain_note_v1.md`; "review v1" alone is set v1's blind launch review (W3's, of sitting 1's set);
"s11 review v1" is this set's blind launch review and "s11 review v2" its blind delta review of the fixes, each with
its report and dispositions in the window's request; "section N" without a name is this note's.

## 1. The set's files

| File | Where | What |
|---|---|---|
| `chain_s11_v2.sh` | box | the wrapper: one process, every command in the foreground |
| `chain_manifest_v2.txt` | box | shasum's form: v1's 41 paths, from the window's overlay of `1c6487c` |
| `chain_hashes_v2.txt` | box | `hashes`' output on that overlay; predicted equal by `cmp` to sitting 1's file |
| `chain_cmd_v2.txt` | laptop | the launch command, one line; the pod session keeps it as a file, by sha256 |
| `chain_files_v2.txt` | laptop | every file of record the chain can leave, by name and class (847 lines) |
| `join_s11_v2.sh` | laptop | the join: the list of record and `chain.end` held to the campaign's own lines |
| `place_s11_v2.sh` | laptop | the close's placement: the list of record's 60 files into the repository |
| `gitignore_admits_v2.txt` | laptop | the `.gitignore` admits, named one by one (83 lines) |
| `gitattributes_s_v2.txt` | laptop | the store's `-diff` line for `.gitattributes`, committed before the placement |
| `chain_note_v2.md` | laptop | this note |
| `standin/` | laptop | the stand-in harness: the three scripts' cases and their mutation passes |

The wrapper's pin block holds nine values: the commit; the driver's blob and sha256; the lock's sha256; the package's
and the closure's sha256s; the two box files' sha256s; the self-test's last line. The first six are filled by tool
before the window (`fill_pre_v2.sh`): the commit, asserted to exist, to be HEAD or HEAD's ancestor and to hold v1.0's
`LOCK-s.md`; the driver's blob and sha256 at the commit; the lock's sha256 at the commit, asserted named whole in
`RESULTS.md` there; the package's and the closure's sha256s from sitting 1's sealed hashes file (`ec76ae7d…9af1`),
each asserted named whole in the lock. The window fills the last three from its overlay of the commit into
`set/chain_s11_v2.sh`; the diff from the draft is those three lines alone. The wrapper as drafted is
`draft/chain_s11_v2.sh` (364 lines, `@@...@@` in the last three).

- **The commit** is `1c6487c78c79c5e82fae437f5d83434f189acb32`, the coordinating session's notes commit on v1.0's
  commit. The copy is a checkout at it, so a commit that lands on `main` after it (the set's own, a notes commit)
  changes nothing the campaign reads; the pod session's bundle of `main` carries it as an ancestor.
- **The manifest** is v1's rule (v1's note, section 1), unchanged: the driver and `scripts/n_sessions.py`; the
  package's eleven files and the closure's eleven, as `hashes` prints them; every file of `data/s/pool/`,
  `data/s/ids/` and `data/n/gvec/`, and the model manifest (the driver's `MODEL_MANIFEST`); `LOCK-s.md`, `LOCK-n.md`
  and `RESULTS.md`: 41 paths. Each of v1's 41 exists at `1c6487c`, and of them only `LOCK-s.md` (v1.0) and
  `RESULTS.md` have other bytes than at `8c68829` (their object ids at both commits, compared in the shell). A file
  the campaign imports outside the 41 is held as in v1: by the copy's HEAD at the commit and the copy clean.

## 2. The box's names

Each name is a plain token. Each folder is refused if it exists: the wrapper refuses its two, and the pod session
refuses its own, as in sitting 1.

- `/workspace/nsite/s11-set-v2/`: the three box files of section 1, shipped by the pod session.
- `/workspace/nsite/copy-s11-1c6487c/`: the copy, a checkout at the commit, made by the pod session from its bundle
  in sitting 1's form (a local clone, detached, sparse and non-cone, with the unit's paths, the checkpoints and the
  reports left out: v1's note, section 2). The campaign writes into it, under two of those excluded paths, with no
  `--out` (:30–33, :544–545): `data/s/ckpt/campaign/` (the store: its 59 files and the 775 arrays) and
  `data/s/reports/campaign.json` (the report). A sparse copy's status still reports an untracked or ignored file
  under an excluded folder: a probe on the laptop's git 2.39.5, in a stand-in repository cloned with sitting 1's
  patterns, listed a stray `data/s/ckpt/stray.json` under the end's pathspec (section 4), and the store and the
  report not. The box's git was 2.43.0 at n's campaign (v1's note, section 11).
- `/workspace/nsite/out-s11-v2/`: the launch's folder, made by the pod session just before the launch, new (a
  `mkdir` without `-p`), so the line's `>` makes the out file and never overwrites one. It holds `chain_v2_out.txt`
  (the wrapper's stdout and stderr) and `chain_v2.exit` ("exit N").
- `/workspace/nsite/work-s11-v2/`: the chain's work folder, made by the wrapper. It holds the seven logs, the two
  lists and `chain.end`.
- `/tmp/s11-tmp-work-s11-v2/`: every command's TMPDIR, on the box's local disk. The wrapper makes it and removes it
  at the end when it is empty; a non-empty one is left and the out file says so.
- `/workspace/nsite/probe-s11-v2/`: the end check's probe (section 3), made by the pod session before the launch, in
  the copy's form; left as it is (VOLUME; s11 review v2's finding 9).
- The sync: a git bundle of the laptop's `main`, the pod session's as in sitting 1 (its prerequisite the box's ref of
  sitting 1's bundle; the bundle's file, its sha256 at both ends and `main`'s id are the pod session's record).

## 3. The launch and the PID

- **The gate: the restart test, first** (L:603; n-build's close line on v1.0's entry, R:684). The pod session runs
  it on the box before the chain, as in sitting 1: "the restart test is the sitting's gate" (the PI's routing of the
  seat's answers of 2026-12-11, `results/raw/2026-12-11_s-step8-block-answers_pi-routing.md:31`), and sitting 1's
  chain record, line 2: "after the restart test passed". Its record is committed with the campaign's raws; a FAIL is
  an incident (stop, touch nothing, escalate), and the line is not launched. L:603's "The chain's v2 runs the restart
  test and `campaign`, not the v0.1 stages" is read so: the sitting under the chain's v2 runs it first; the wrapper
  does not (sitting 1's set never named it: 0 lines of its files hold "restart"). For the seat (section 14): a
  reading that puts it in the wrapper rebuilds the set before it freezes.
- **The preflight** (the pod session's, as in sitting 1): the floors (section 9); the three box files at the seal's
  sha256s; the copy at the commit; the end check's probe (below); the box's names absent, the launch's folder made
  last.
- **The end check's probe** (s11 review v1's finding 4). The end's form (section 4, step 4) has run only on the
  laptop's git 2.39.5; the box's was 2.43.0 at n's campaign. Before the launch the pod session runs it once on the
  box's git, outside the copy: in a local clone of the copy at the commit, in the copy's own form (sitting 1's:
  detached, sparse and non-cone, the copy's patterns), made in a new folder `/workspace/nsite/probe-s11-v2/`. With
  two empty stand-ins made there, `data/s/ckpt/campaign/identity.json` and `data/s/reports/campaign.json`, the
  wrapper's end form, verbatim (`git --no-optional-locks -c core.excludesFile=/dev/null -c core.fsmonitor=false -C
  <the probe> status --porcelain --ignored --untracked-files=all -- . ':(exclude)data/s/ckpt/campaign'
  ':(exclude)data/s/reports/campaign.json'`), prints no line; with one more empty file, `data/s/ckpt/stray.json`, it
  prints the one line `!! data/s/ckpt/stray.json`. Any other output is a STOP before the launch, to the seat, and
  the line is not launched. The probe's folder stays as it is (VOLUME); `git --version` and the two outputs go into
  the sitting's record.
- **The command** is `chain_cmd_v2.txt`'s one line: sitting 1's line with its five names changed (the wrapper, the
  copy, the work folder, the out file, the exit file) and nothing else, by a word-by-word diff. The launch sources
  `/workspace/env.sh` and exits 97 if that fails; the wrapper never sources it. The pod session launches the line
  under `nohup`, with stdin from `/dev/null`, detached, and prints the PID. The wrapper's four arguments are in the
  line: the copy, the interpreter (`/workspace/venv/bin/` plus its name), the work folder, `/tmp`.
- **The PID** is the launch's shell. The wrapper runs every command in the foreground, waits for each, and starts
  nothing in the background, so when nothing is killed the chain is over once that PID is gone. The shell writes
  `chain_v2.exit` after the wrapper ends. The commands run with stdin from `/dev/null`, so nothing waits on a
  terminal.
- **The PID alone is not the end when something is killed** (v1's note, section 3; review v1's finding 2). Each
  command is the wrapper's child, the wrapper the launch shell's; none sets a session or a signal handler. A signal
  to one process alone leaves its children running: kill the launch shell, and the wrapper and the running command
  go on; kill the wrapper, and the campaign runs to its end. So the copy-back starts only when the PID is gone
  **and** no `s_sessions.py` process and no GPU compute app remain, in n's `after_run16.sh` form. If either remains,
  the copy-back waits or goes to the seat as a STOP: the pod session's word. The campaign has no second process
  (site's was v1's).
- **An abort** (the PI's word alone; the chain plans none) stops every process of the chain, never the PID alone, in
  v1's form: the line launched under `setsid` from a shell without job control (so its PID leads a process group of
  its own, checked after the launch: PID, group and session the same), and the abort `kill -TERM -- -<PID>`, the
  whole group, then the check above. If the check fails, the PID is not the chain's: no end-wait and no abort by it,
  and a STOP to the seat. An abort leaves no `chain.end`: the pod session's no-end-line case. The wrapper has no trap.
- A command killed by a signal adds bash's own line to the out file, and its exit is 128 plus the signal (137 for
  SIGKILL; stand-in case c07).
- **The line's edges** (review v1's finding 15): bash runs the line (`source` is bash's); env.sh's own output, if
  any, comes first in the out file; success is read from `chain.end` alone, never from `chain_v2.exit` alone.

## 4. What runs, in order (the wrapper)

0. **Refusals.** Exit 2, with one line "REFUSED before the chain: <reason>" and nothing written. The wrapper refuses:
   - four arguments not given, or an argument off the grammar (absolute; letters, digits, `_ . / -`; no `..`, `//`,
     `/./`, trailing `/` or `/.`);
   - a tool absent (`git shasum cmp grep head tail wc tr mkdir rmdir dirname basename`; `grep` is new in v2, for the
     lock's check);
   - the set's two box files not at their pins, or the hashes file not carrying the pinned package line first
     (`<sha256> package valence_core/s`) and the pinned closure line last (its first word `closure`): the lock names
     those two sha256s, and pre's `cmp` compares `hashes` with this file (new in v2);
   - the interpreter not an executable file;
   - the copy not a folder (a link refused), its HEAD absent or not the commit, its driver not at the blob and sha256
     pins;
   - **the store folder or the report present in the copy** (new in v2): a start is a fresh campaign; a store or a
     report there is a resume or a re-run (`campaign_prior` reads both, :1629–1651), neither this set's;
   - the copy not clean (`status --porcelain --ignored --untracked-files=all`, the global excludes file off, no
     file-system monitor, no optional lock; its warnings are lines too);
   - the local tmp not a folder that resolves to itself (a link refused);
   - the work folder or the TMPDIR present, the work folder's parent not a folder, or either `mkdir` failing (the
     work folder removed again when the TMPDIR's fails).

   Then it prints the cuBLAS setting it found and exports `CUBLAS_WORKSPACE_CONFIG=:4096:8` (the driver's
   characterized setting) and `TMPDIR`.
1. **Pre.** v1's four, then the lock:
   - the manifest: `shasum -a 256 -c` in the copy, exit 0, every line OK and the OK count equal to the line count;
   - the self-test: `--selftest`, exit 0, its last line the pinned one;
   - `hashes`: exit 0, its output equal by `cmp` to the set's hashes file;
   - the copy clean again;
   - **the lock** (the routing's "the cap line's check"; v1.0 sections 1, 9 and 12): `LOCK-s.md` in the copy at the
     lock's pin (also a manifest line); exactly one line that, stripped, begins `cap_ms`, and it is
     `cap_ms: 28800000` whole; the line `lock: LOCK-s v1.0` exactly once; the package's, the closure's and the
     driver's sha256s each named whole (no letter or digit on either side). These are the driver's own conditions
     before any load (`cap_of_lock`, :122–138; `lock_names`, :623–626; `box_prepare`, :792, :807); the chain asks
     them first, so a miss is a STOP at pre in the chain's own words, in the out file, before the campaign starts.
     The wrapper's strip is the shell's `[:space:]` class and its lines the newline's; the driver's are the
     interpreter's `strip` and `splitlines`. On the pinned bytes they agree (no line begins with other white space
     before `cap_ms`, and no other line break is there). On the real file the pin decides first; the line checks are
     the chain's guard against a mis-filled pin (the lock's cases, section 12).

   Any failure is a STOP; after it, only the lists and the end follow. What the self-test's line and the hashes file
   rest on is v1's (v1's note, section 4; review v1's finding 6), unchanged: the package, the closure and the driver
   have the bytes they had at `8c68829`. One check of the self-test reads the copy's `LOCK-s.md` and is live from
   v1.0 on (:2696–2718, "vacuous at v0.1"): its cap line and its names of the package's and the driver's sha256s,
   read as `box_prepare` reads them. The window's prediction runs it on the overlay's same bytes.
2. **The campaign** (`campaign`), only on pre's PASS: no `--out` (:544–545) and no `--ruling` (a start has no
   pause). Its stdout is `campaign.log` and its stderr `campaign.err`. Inside it (:1654–1700): the preparation (the
   lock, the cap, the identity, the resume held), its IDENTITY line (:1676–1677), G-VER (s) before any read (not of
   record; on a STOP it launches no read and exits 6, :1678–1685), the load, the stage over the run order, and its
   END line (:1697). Then the wrapper reads `campaign.log`'s lines beginning `CAMPAIGN END `: exactly one, of its
   form (`CAMPAIGN END <COMPLETE|PAUSE|CAP> data/s/reports/campaign.json <sha256>`), gives the state and the END
   sha256; and it takes the report's sha256 where the report is a regular file. One line follows in the out file:
   - exit 0 with COMPLETE, 3 with PAUSE or 5 with CAP, and the END sha256 the report's: "campaign: its END line, the
     report at its sha256: <the END line>";
   - those exits and states with the two sha256s differing: a STOP line naming both;
   - no END line of its form (none, two, text after the sha256, the report by an absolute path; a kill, a refusal,
     G-VER (s)'s STOP): a STOP line with the exit and the count of lines beginning `CAMPAIGN END `;
   - an END line of its form whose state is not the exit's: a STOP line naming both.
3. **The lists, in every case** (section 5).
4. **The end.** The copy is checked clean outside the store folder and the report, each excluded by pathspec and so
   never listed (a STOP line if not); the TMPDIR is removed when empty; the end line is written last (section 7).

Each command runs as `<interpreter> -I -B -u scripts/s_sessions.py <command> ...`, in the copy, with stdin from
`/dev/null`:
- `-I` isolates it from the environment's paths and the user's site folder (the driver puts its own repository on
  the path, :53–55);
- `-B` writes no bytecode into the copy;
- `-u` keeps the output unbuffered, so a log holds every line written before a kill (n-build's reading, accepted,
  sit:41).

Each command's stdout goes to `<work>/<name>.log` and its stderr to `<work>/<name>.err`; the names are `selftest`,
`hashes` and `campaign`. `manifest.log` takes both of the manifest check's streams.

## 5. The lists

- **Two files in the work folder,** each in shasum's form (`<64 lowercase hex>  <name>`, two spaces), run in the
  copy's root: one line per name that exists there as a regular file, not a link, in the wrapper's order, which is C
  byte order, each name once. Neither is ever a listing of any folder (v1's rule, r22:22), and no other name is ever
  hashed, copied or listed. v1 wrote its list into the G-TIME-s raw between a head and a tail line; v2's lists are
  files of their own, made empty before the names, and `campaign.log` is the campaign's stdout alone.
- **The list of record, `campaign_list.sha256`** (60 names): the store's 59 files under `data/s/ckpt/campaign/` by
  the store's own names (`valence_core/s/records.py:121–137`), then the report:
  - one records file `<stem>.jsonl` per arm and direction of the 1,920 units (`schema.py:150–159`): `A__valence`,
    `B__valence`, `P_A__valence`, `P_B__valence`; `C__none`, `Cs__none`, `D__none`, `Ds__none`; `R_A__rand_<d>` and
    `R_B__rand_<d>` for each `<d>` in `00`..`23` (`schema.py:118–122`): 8 + 48 = 56;
  - `identity.json`, `invocations.jsonl` and `units.jsonl`;
  - `data/s/reports/campaign.json`.

  This is `copyback()`'s rule for gtime (:879–890) applied to the campaign's root: the campaign writes no list of
  its own.
- **The captures' list, `captures_list.sha256`** (775 names): `<stem>.L<l>.npy` for `A__valence` and
  `R_A__rand_00`..`23` (`CAPTURE_ARMS`, `schema.py:89`) at each band layer `33`..`63` (`schema.py:70`): 25 × 31.
  Float32 `[2,880, 5,120]` for A and `[720, 5,120]` for each R_A direction (`capture_capacity`,
  `schema.py:214–217`): 12,799,180,800 data bytes (sit:24's figure).
- The window checks the 60 and the 775 against the package's own functions, model-free (W3's names mode, in v2's
  form).
- **The lists in each end** (the stand-in cases in brackets):
  - **COMPLETE** (exit 0, its END line): all 60 and all 775. The store makes every array, whole, when it opens
    (`records.py:140–166`), so an END line of any state means that all 775 exist. [c01, c15, c22, c69]
  - **PAUSE or CAP** (exit 3 or 5): the records files written so far (one not yet written is absent),
    `identity.json`, `invocations.jsonl`, `units.jsonl` once a unit has closed (`close_unit` makes it,
    `records.py:239–245`; a PAUSE inside the first unit leaves none) and the report; all 775. [c02, c03, c28]
  - **G-VER (s)'s STOP** (exit 6) and **a refusal** (exit 2): nothing written; both lists empty. [c04, c05]
  - **A STOP after the preparation** (exit 4), **a kill**, **an exit without an END line**: the names that exist.
    [c06, c07, c09]
  - **pre's STOP:** the campaign never started; both lists empty. [c31–c39]
  - **A name that exists but cannot be hashed:** a STOP line ("the list of record: shasum failed on <name>", or the
    captures' list's), absent from its list; the chain's exit 4. [c18, c19]
  - **A name left as a link:** absent from its list, with no line in the out file; the join stops on it at COMPLETE
    (59 of the 60) and on any end for an array (774 of the 775). [c17, c30, c70] At a PAUSE or a CAP the join asks
    the list of record for the report and `identity.json` alone, so a records file, `units.jsonl` or
    `invocations.jsonl` left as a link (or as a folder) is off the list with no word, and the join says EQUAL; the
    analyzer's load refuses the placed store then, since a close line names records not on disk
    (`scripts/s_analyze.py:1472–1514`). Nothing in the driver makes a link (s11 review v1's finding 6).
  - **No lists at all:** only when the wrapper was gone before step 3 (killed); there is then no `chain.end`
    either: the pod session's no-end-line case, a STOP to the seat, with no listing as a fallback.

## 6. The classes (`chain_files_v2.txt`; the seat's section 3 of 2026-12-12; sit:44, sit:51)

`chain_files_v2.txt` holds one line per file of record, `<CLASS> <OUT|WORK|COPY> <name>`: `OUT` the launch's
folder, `WORK` the work folder, `COPY` the copy's root. A file not in it is never copied, read or listed.

- **READ** (13): these come back by name where each exists, are read, and are committed with the sitting's raws:
  - the launch's two files (OUT);
  - `chain.end`, the seven logs (`manifest.log`, and `.log` and `.err` for `selftest`, `hashes` and `campaign`) and
    the two lists (WORK);
  - the report, `data/s/reports/campaign.json` (COPY), copied with the list of record and read only after the join's
    EQUAL (section 8).

  `campaign.log` and `campaign.err` are read only after flag 8's screen counts 0 (section 13).
- **CKPT** (59): the store's files, by the list of record: copied back into the staging folder, placed into the
  repository at their paths and committed at the close (section 13), and read by nothing but the stage's own code,
  G-VER, the analyzer and the pre-push screen (the list of record's item 2). n-build reads sit:51's "the campaign's
  BLIND records' paths at the close" as these: closed under `data/s/ckpt/` (K6's two classes, :542–545), not
  sitting 1's BLIND class (for the seat, section 14).
- **CAPTURE** (775): the arrays, copied by their list into the staging folder at a final end (COMPLETE or CAP), each
  by sha256, never committed (v2:82; A-n1 §6.2; L:436–437); G-READ-s reads them there (v1.0 §13). At a PAUSE or a
  STOP they stay on the volume (section 13).
- **VOLUME or the local disk:** anything else the chain or the campaign leaves: never copied, listed or read. That
  includes a `<name>.creating` beside an array (`records.py:158–163`), a writer's temporary beside the report or a
  store file, and every file of the copy outside the 60 and the 775 (on the volume); a TMPDIR left non-empty, and
  any library cache under the container's home that env.sh's settings allow (on the container's local disk, gone at
  the stop; s11 review v1's findings 7 and 8). The end check excludes the store folder whole, so a stray inside it,
  past the 59 and the 775, is named on no list and in no line (c15's `.creating`).

## 7. The end line and the exits

- **`<work>/chain.end`** is one line, written last; the wrapper's last stdout line repeats it:

  `CHAIN s11 v2 END: pre <PASS|STOP>; campaign <E> <STATE>; report <H>; list <k> of 60; captures <m> of 775;
  copy <clean|NOT clean>; exit <X>`

  (one line in the file). `<E>` is the campaign's exit, or `not-started`; `<STATE>` the END line's state where
  `campaign.log` holds exactly one line beginning `CAMPAIGN END ` and it is of its form, else `none`; `<H>` the
  report's sha256, or `absent`; `<k>` and `<m>` the lists' line counts; `copy` the end's clean check; `<X>` the
  chain's exit. v1's end line carried neither the clean check nor the exit (the out file and `chain_v1.exit` did);
  v2's carries both, so that the join reads `chain.end` alone (for the seat, section 14).
- **The wrapper's exit:**
  - 0: pre PASS; the campaign 0 with COMPLETE and its END line at the report's sha256; no list failure; the copy
    clean at the end;
  - 3 or 5: the same, with the campaign at 3 and PAUSE, or at 5 and CAP;
  - 4: any other end, a STOP for the seat: G-VER (s)'s STOP (6), the campaign refused (2) or stopped (4), a kill, an
    END line off its form or at another sha256, a list failure, the copy not clean at the end;
  - 2: a refusal, with no end line.

  The exit says nothing of the two counts or of the IDENTITY line: at COMPLETE, a records file left as a link (c17:
  59 of 60) or an array absent (c23: 774 of 775) still gives exit 0. The join asks for those (section 8), and the
  close takes the exit only with the join's EQUAL (section 13; s11 review v1's finding 5).

  The launch shell writes "exit N" to `chain_v2.exit`; "exit 97" when env.sh fails, the wrapper never having run and
  no work folder existing.
- **No `chain.end`** once the PID is gone and with no REFUSED line: the wrapper was killed. This is the pod session's
  no-end-line case.

## 8. The join: `join_s11_v2.sh`

- **What it holds.** The campaign writes no copy-back list (gtime's `copyback.sha256` has no twin in the campaign,
  :1654–1700), so the driver's own digests of its outputs are two printed lines: the END line's report sha256 and
  the IDENTITY line's identity sha256, which is `identity.json`'s bytes' (`identity_sha256`, :827–831). The join
  holds the wrapper's list of record and `chain.end` to those two lines. The other 58 names of the list and the 775
  arrays are held by the list alone, and their bytes from the box to the laptop by the copy-back's
  `shasum -a 256 -c` at both ends (section 13). This is the join's scope (for the seat, section 14).
- **When:** on the laptop, after the copy-back's (a) and (b) and after flag 8's screen counted 0 (section 13). With
  no END line in `campaign.log` there is no join: the list is the only list (the seat's ruling on W3's flag 4,
  sit:40, read for the campaign); the join says so in its STOP line and exits 4.
- **What it reads:** the laptop's copies of the four READ files `campaign.log`, `campaign_list.sha256`,
  `captures_list.sha256` and `chain.end`, by path. It opens no file that the lists name, prints no line of
  `campaign.log` (a line off its form is named by its count, never shown), and writes nothing. It runs in the C
  locale, so its ranges are bytes, and it refuses a bash older than 4.4 (review v1's finding 13).
- **The rule (EQUAL):**
  - no file holds a NUL byte (bash's `read` drops one; review v1's finding 12), and each ends with a newline or is
    empty;
  - `campaign.log` holds exactly one line beginning `CAMPAIGN END `, of its form, and exactly one beginning
    `IDENTITY campaign `, of the form `IDENTITY campaign <sha256>: cap 28800000 ms; rulings []; <n> non-shard files
    at the manifest's sha256s` (:1676–1677: the lock's cap, no ruling);
  - each list holds lines of shasum's form, its names among its own (the 60 or the 775), in C byte order, each once;
  - the list of record names the report at the END line's sha256 and `identity.json` at the IDENTITY line's; at
    COMPLETE it holds all 60;
  - the captures' list holds all 775;
  - `chain.end` is one line of its form (`pre PASS`; the campaign's exit and state 0 COMPLETE, 3 PAUSE or 5 CAP;
    `copy clean`; the exit 0, 3 or 5), its state the END line's, its report the END line's sha256, its two counts the
    lists', its exit the campaign's.

  EQUAL is exit 0. Anything else is one STOP line, exit 4: the first checks (the bytes, the two lines' counts and
  forms, the lists' forms) stop on the first failure, and the rest name every difference. A STOP holds the copied
  files as they are, unopened, in both classes, and nothing is re-copied. A refusal (the bash, the arguments, a file
  absent) is exit 2, a STOP to the seat too.
- **Who runs it:** the copy-back's runner, the pod session's as in sitting 1: one call under bash 5, its line into
  the copy-back's record.

## 9. The floors: the preflight's, not the wrapper's

- `/workspace`: at least 16,000,000,000 bytes available, measured with the copy and the set in place. This covers
  the 775 capture arrays, made whole when the campaign's store opens: 12,799,180,800 data bytes and a header of 128
  bytes each (sitting 1's measure: 31 arrays at 1,828,458,368 bytes, sit:24), 12,799,280,000 bytes. The remaining
  3,200,720,000 bytes cover the records, the report and the logs. The window confirms the shapes with the package's
  own calls (the names mode).
- `/tmp`: at least 1,000,000,000 bytes. This is a margin: no command writes a large file to its TMPDIR.
- The laptop, before the captures' copy (section 13 (d)): at least 14,000,000,000 bytes free on the staging folder's
  disk (n-build's figure: the arrays and the 60 files beside them), the pod session's check before (d).

## 10. Durations: bounds only

- The campaign runs under its cap, `cap_ms: 28800000` (8 h), in the cap's measure (the records' summed
  `duration_ms`, checked before each launch), not in wall time. G-TIME-s projects 15,535,883 ms in the cap's
  measure, 53.9 % of the cap, and about 15 h of wall time (sit:58; L:423). The end-wait budget 86,400 s and the
  rental 30 h are the PI's (L:422–425).
- The rest (the manifest, the self-test, `hashes`, and after the campaign the lists' hashing of 835 files, about
  12.8 GB) has no bound in the set, and the set predicts no figure. Each command's line in the out file carries its
  seconds; the lists' hashing has none.
- Nothing in the chain bounds wall time: a hang in a forward never ends it. The end-wait and the action when it
  passes are the pod session's request, under the PI's figures.
- The cap does not hold the campaign inside the end-wait (s11 review v1's finding 9). G-TIME-s's wall time over its
  cap measure is 50,364,489 / 15,535,883 = 3.24 (L:211); at that ratio a run that reaches the cap takes about
  93.4 M ms, 25.9 h, past the end-wait's 86,400 s and inside the rental's 30 h. If the reads alone slowed, it would
  take 28,800,000 plus the projection's other 34,828,606 ms: about 17.7 h. The end-wait's lapse before the END line
  is so a live branch near the cap, and the pod session's request names its action.

## 11. The out file, line by line (predicted; `<...>` varies, `...` cuts a long line here)

```
chain s11 v2: the work folder /workspace/nsite/work-s11-v2, new; the commands' TMPDIR /tmp/s11-tmp-work-s11-v2, ...
== 0 the set and the copy
chain_manifest_v2.txt: sha256 <the pin>, as pinned
chain_hashes_v2.txt: sha256 <the pin>, as pinned; the package 6c9bf2d7..., the closure 287b112e...
git version <the box's>
the copy: HEAD 1c6487c7...; scripts/s_sessions.py blob 253d7e4d..., sha256 8b99436d..., as pinned; ... absent; clean
RUNPOD_POD_ID: <the pod's id> (the campaign checks it)
CUBLAS_WORKSPACE_CONFIG before this script: <env.sh's value, or <unset>>; exported now as :4096:8
== 1 the manifest: shasum -a 256 -c in the copy, 41 lines
manifest: 41 of 41 OK
== 2 the self-test (TMPDIR on the local disk)
selftest: exit 0, <s> s
selftest: <the pinned last line>, as predicted
== 3 hashes, against the window's (cmp)
hashes: exit 0, <s> s
hashes: equal to the window's
the copy after the self-test and hashes: clean
== 4 the lock: LOCK-s.md in the copy (LOCK-s v1.0 sections 1, 9 and 12)
the lock: sha256 bbfd3a7b..., as pinned; 1 cap line(s), 1 of them 'cap_ms: 28800000'; 'lock: LOCK-s v1.0' 1 ...
== 5 the campaign under LOCK-s v1.0: no --out; in the copy, data/s/ckpt/campaign/ and data/s/reports/campaign.json
campaign: exit <0, 3 or 5>, <s> s
campaign: its END line, the report at its sha256: CAMPAIGN END <state> data/s/reports/campaign.json <sha256>
== 6 the lists, each name where it exists, never a listing: the list of record's 60, the captures' 775
the list of record: <k> of 60 names
the captures' list: 775 of 775 names
== 7 the end
the copy at the end, outside data/s/ckpt/campaign and data/s/reports/campaign.json: clean
the commands' TMPDIR removed, empty
CHAIN s11 v2 END: pre PASS; campaign <E> <STATE>; report <H>; list <k> of 60; captures 775 of 775; copy clean; ...
```

A STOP replaces a section's last line with a line that begins "STOP in the chain: ". After a STOP at pre the
sections print nothing until the lists (== 6) and the end (== 7). env.sh's own output, if any, comes before the first
line. A list STOP adds shasum's own warning line before it. Stand-in case c01's out file holds these lines in this
order, with the stand-in's values (its manifest six lines).

## 12. The stand-in tests (each part with its own)

- **The wrapper:** `standin/cases.sh`, 92 cases: 70 of the chain (c01–c70) and 22 of the lock's check (l01–l22),
  with a stand-in interpreter (`standin/interp`, bash).
  - The stand-in acts the driver's three commands (`--selftest`, `hashes`, `campaign`) from a scenario file. It
    refuses any call off the wrapper's form: the flags `-I -B -u`, the driver's path, the folder (the copy), TMPDIR
    (the commands' own, existing), the cuBLAS setting, stdin from `/dev/null`, one argument; a refusal is "STANDIN
    FAIL", exit 99. Its campaign writes the store's 59 files, the 775 arrays (three bytes each, by their names), the
    report and its IDENTITY and END lines, as the scenario says: a pause, a cap, G-VER (s)'s STOP, a refusal, a stop,
    a kill, an END line off its form or at another sha256, a link, an unreadable file, a stray, a temporary.
  - The copy is a stand-in git repository of two commits, with a stand-in identity. The cases run the wrapper as
    drafted with its pin block alone rewritten for the stand-in: c53 checks that only the nine pin lines differ, and
    c52 runs the drafted pins and is refused.
  - Each case checks the chain's exit, `chain.end`, the calls the stand-in received, the two lists against the names
    that exist (recomputed by shasum), and lines of the out file where it names them (a STOP's own message, the
    TMPDIR left), or their absence. Every case that leaves a `campaign.log` also runs the join on its four files, as
    section 8 runs it, and expects its exact line: EQUAL, a STOP, or the no-END STOP.
  - c31–c39 are pre's STOPs; c40–c51, c54–c68 are refusals, one reason each; c69 (an END line after other text on
    its line: not an END line) and c70 (an array left as a link) are new with v2's reading.
  - The lock's 22 cases run the check alone on variants of a stand-in lock under test pins: the base (PASS); an
    indented cap line (PASS); two cap lines; a second line beginning `cap_ms`; another figure, or
    `cap_ms: 288000000`; two spaces; no cap line; the lock line absent, twice, or inside other text; a sha256 absent,
    or with a letter or digit beside it; the pin itself; CRLF line ends (PASS: the shell's strip takes the carriage
    return, as `splitlines` does); a quoted cap line; no final newline (PASS); a sha256 at a line's end or start
    (PASS).
- **The join:** `standin/join_cases.sh`, 49 cases (j01–j49), each from a good set (COMPLETE, PAUSE or CAP, in the
  forms the wrapper and the driver write) with one thing changed; one runs the join under the laptop's `/bin/bash`
  (3.2) and expects its refusal.
- **The placement:** `standin/place_cases.sh`, 35 cases (p01–p35), on a stand-in repository whose `.gitignore` is
  `1c6487c`'s (by `git archive`, each file checked against its blob, whatever the repository's HEAD holds when the
  cases run; s11 review v2's finding 1) with the admits (and one without them) and whose `.gitattributes` is the
  commit's with `gitattributes_s_v2.txt` appended, both committed; a staging folder holding the 60 names and the
  775 arrays; and the list in the wrapper's form. p24 puts a link in a target's path: git 2.39.5 answers "beyond a
  symbolic link", exit 128, and the placement refuses on `check-ignore`'s exit. p25–p31 are the blinding's
  (s11 review v1's finding 1), each a refusal: the `-diff` line absent at HEAD; the line in the working tree only;
  one store file's `diff` set back at HEAD (the check is per file); an untracked `.gitattributes` holding the line,
  none at HEAD (the case for `hash-object` against HEAD's blob: `git diff HEAD` does not see an untracked file); no
  `.gitattributes` at all; the line staged, not committed; the line in `.git/info/attributes` alone, HEAD's file
  without it (a local file that no clone carries). p32–p35 are s11 review v2's (finding 3), each a refusal: the line
  commented out at the root, with a committed `data/s/.gitattributes` holding `ckpt/** -diff` (the store `-diff` in
  both views, the line not whole: the `-x` match's case); a non-empty `.git/info/attributes` beside the committed
  line; a `.gitattributes` staged, the working copy HEAD's again; and a committed later `/data/s/** diff` with an
  untracked `data/s/.gitattributes` holding `ckpt/** -diff`: `-diff` in the working tree's view, `diff` set in
  HEAD's (`check-attr --cached`, the index's files alone, no system or global file).
- **The mutation passes:** `standin/mutate.sh` runs the null mutant first; each mutant is one exact line replaced.
  - The wrapper: 93 mutants (m01–m93) on the test wrapper: 93 killed, 0 survived (m01–m92 in one pass; m93, added
    at s11 review v1's dispositions, in a pass of its own with m61; the null mutant first in each, 92 of 92).
  - The join: 54 (jm01–jm54): 54 killed, 0 survived. jm24 (the campaign's exit in `chain.end` any digit) survived a
    first pass and is killed by j49, added for it.
  - The placement: 46 (pm01–pm46): 46 killed, 0 survived. pm31–pm40 are the blinding's: each check dropped,
    `HEAD`'s file not required, `diff: set` wanted, no target or the first alone taken for a store file, the working
    tree's or `HEAD`'s file read from the index, the check by `git diff`, and the committed line's check dropped;
    each is killed on its own case of p25–p31 or on p01. pm40 stops at p25 on its message; with all 35 cases run on
    it, p31 refuses it at the `info/attributes` check (another message) and p32 places, exit 0. pm41–pm46 are
    s11 review v2's: the committed line's check without `-x`; each of the three new refusals dropped; HEAD's view
    read from the working tree (`--cached` dropped); and the `info/attributes` path left relative (read from the
    caller's folder). Each of the six is killed by its exit on its own case, placing where the case refuses: pm41
    on p32, pm42 and pm46 on p33, pm43 on p34, pm44 and pm45 on p35.
  - jm27 and pm10 (a list line off the form allowed) keep the match and drop the stop. Their first form dropped the
    match as well, and was killed on the good case through the empty match, not on the line it drops; rewritten,
    each is killed on its off-form case (a crash, exit 1).
  - m01 (the argument count dropped) and m61 (the lock check dropped) are killed by a crash, exit 1, on `$4`
    unbound and on `LOCK_SAID` unbound (the check sets it, the next line says it): each the dropped check's own
    consequence. A crash shows that the line is reached, not that pre stops on it; m93 (the lock's STOP dropped:
    the check runs and its STOP line is said, pre stays PASS) is killed by c39's exit (n-build's reading of the
    pass, at s11 review v1's dispositions).
  - Not in the passes, as equivalent or not testable in the stand-in: the names' count refusals (the counts are
    constants); `export LC_ALL=C` (the stand-in's inputs are ASCII); `core.excludesFile=/dev/null` (`--ignored`
    lists such a file either way); `--no-optional-locks` (no other git process runs on the stand-in's copy;
    s11 review v1's finding 10); `--untracked-files=all` (a folder's line is a line); `--ignored`, `-B` and `-u`
    have no mutant and are held by cases (c16 and c55; the stand-in's argv check); the manifest's exit conjunct (a
    failed line is already short of the OK count); the PRE conjunct and `[ -n "$END_H" ]` in the exit's condition
    (implied by the campaign's state and `END_H = REPORT_H`); `umask 022`; the join's END and IDENTITY else-branches
    (they clear values already empty); in the placement, the staging check's exit conjunct, the `mkdir` guard, `cp`
    for `cp -p`, the sha256 check after the copy (pm30 changes its index instead), the dry-run's check, the tools'
    loop, `hash-object`'s `--no-filters` (no filter applies to `.gitattributes`), the error branches of
    `rev-parse --git-path` and `diff --cached` (each fails only on an unsound repository), and `GIT_ATTR_NOSYSTEM=1`
    and `-c core.attributesFile=/dev/null` in HEAD's view (equivalent while the root holds the whole line: the tree's
    files come before global and system ones, and the line settles `diff` for every store path).
- **What the counts say and do not** (review v1's finding 17): c52 and c53 run the world's frozen wrapper and diff
  the world's files, never the mutant, so no mutant can fail them. A mutant killed by its message alone (the exit
  unchanged) shows that its line decides the message, not that the outcome turns on it: 14 of the join's 54 and 17
  of the placement's 46. pm08 (the top-folder check dropped) is one of them since the blinding's check came in: a
  subfolder given for the repository is still refused, there, with another message. Seven are the blinding's,
  pm31–pm33, pm36, pm37, pm39 and pm40: the state each lets through is refused by a later check, with that check's
  message (pm31, pm33, pm36, pm37 and pm39 by s11 review v2's refusals; in the pass before those, each was killed
  by its exit). pm40's outcome turns on its line at p32 (above).
- **Where it runs:** bash and the shell's tools alone, in scratch, with no interpreter. The window runs the cases and
  the passes again on the frozen bytes as the run of record. The laptop's git is 2.39.5 and the cases' grep is BSD
  grep 2.6.0 (`/usr/bin/grep`); the box's git was 2.43.0 at n's campaign, and its grep is not characterized. The
  forms the set uses were probed on the laptop's: the status forms and the pathspec exclusions, the sparse copy's
  status (section 2), `check-ignore`, `check-attr` and `add --dry-run`. The lock's pattern is a POSIX ERE.
- **What the harness leaves out** (s11 review v1's finding 10): the chain's world is a repository that is not sparse,
  with a `.gitignore` of two lines, so the end check on a sparse copy under HEAD's `.gitignore` rests on probes
  (n-build's and the review's, both on git 2.39.5) and on the box's probe before the launch (section 3). The
  placement's cases set `HOME` to a stand-in folder, so the laptop's own git configuration (a global excludes
  file) never enters one; a pattern there that matched a target would refuse the placement, which is safe.

## 13. The close, in order (the pod session's runner; the set names the rule)

1. **The end-wait** is on the PID alone, then the check that no `s_sessions.py` process and no compute app remain
   (section 3). Nothing of the out folder, the work folder or the copy is read before (the list of record's item 5).
2. **(a) The READ files** of the out and work folders, by name (`chain_files_v2.txt`), each where it exists, each by
   sha256 at both ends, into the pod session's copy-back folder on the laptop, as in sitting 1.
3. **(b) The list of record's files,** by `campaign_list.sha256`, into the staging folder at their paths
   (`data/s/ckpt/campaign/<name>`, `data/s/reports/campaign.json`): `shasum -a 256 -c campaign_list.sha256` in the
   copy on the box and in the staging folder on the laptop, every line OK at both ends. The staging folder is
   `../jspace-lab-box.noindex/campaign-s11-v2/`, beside the repository, new (for the seat, section 14).
4. **(c) Flag 8's screen, then the join.** Before any read of `campaign.log` or `campaign.err` on the laptop, the
   screen as ruled (sit:44): a by-tool count of the lines holding `rel/TAU` anywhere but in the masked form
   ` rel/TAU <blind> ms `, and of the lines holding `margin`, `pick`, `zone`, `absdiff` or `scale` followed by a
   number (`runner.py:39–40`). 0 is READ, committed by path; any hit holds both files unopened and comes to the seat
   as a block, and the join does not run. On 0, the join (section 8); its EQUAL licenses the report's read.
5. **(d) The captures' copy,** at a final end (COMPLETE or CAP) with the join EQUAL: the 775 arrays by
   `captures_list.sha256` into the staging folder at their paths, `shasum -a 256 -c captures_list.sha256` at both
   ends, every line OK (12.8 GB; v2:64's ≈ 14 min, sit:58). At a PAUSE the arrays stay on the volume with the copy
   and the store, for the ruling (L:438–439). At a STOP (the chain's exit 4, the join's STOP, flag 8's hit, no
   `chain.end`) they stay too, with everything not yet copied, and nothing is placed.
6. **The placement,** in the close's commit window (the coordinating session's grant), at a final end or a PAUSE:
   `place_s11_v2.sh <staging> <campaign_list.sha256> <its sha256> <repository> <HEAD>`, under bash 5.
   - Refusals (exit 2), each writing nothing: the list not at its sha256, a line off shasum's form, a name off the
     60, out of C byte order or twice, the report or `identity.json` absent from it; the repository not at the given
     HEAD or not its top folder; its `.gitattributes` in the working tree not byte for byte HEAD's, or HEAD's not
     holding the line of `gitattributes_s_v2.txt` whole (the line is committed before the placement, so no local
     attribute file stands in for it); its `info/attributes` not empty, or a `.gitattributes` staged; a target
     present, or ignored (the admits are in the working tree's `.gitignore`, committed or not); a store target not
     `-diff` by `git check-attr diff` in the working tree's view or in HEAD's (`--cached`, with no system or global
     file: s11 review v2's finding 3); the staging folder not holding each name at the list's sha256
     (`shasum -a 256 -c` there, every line OK). Some good states are refused too, by design (the line of record is
     exact): HEAD holding `binary` or `-diff -text` for the store instead of the line; a `.gitattributes` committed
     with CRLF line ends, whose refusal names the line as absent (the `-x` match misses on
     the carriage return while `check-attr` reads it as `-diff`); and a local file that makes the laptop alone render
     (s11 review v2's finding 6). None is expected at the close; a refusal means no commit, so (8) holds the pod
     RUNNING.
   - Then each file copied (`cp`, never `-p`) to its path, its folder made where absent, its sha256 checked; then
     `git add --dry-run` over the placed paths, with `.gitignore` when it differs from HEAD's, listing each once and
     nothing else. A failure after the first copy is a STOP (exit 4) naming the count placed; the script removes
     nothing, stages nothing and commits nothing.
7. **The commit,** by path, before the pod stops (v2:82; v2:132's step 11; L:434–435): the placed files,
   `.gitignore` with the admits (unless committed before), the sitting's raws (the READ files, the restart test's
   record, the end check's probe's record, the copy-back's record) and the entry. No array is staged: the admits
   name the 59 store files and the report alone. `.gitattributes` is not in it: the placement refuses unless the
   store's `-diff` line is committed already (section 14).
8. **The auto-stop** after a clean copy-back (the PI's message 5, L:428–432, quoted in the sitting's grant), read
   with L:434–435 ("committed before the pod stops"): the pod session stops the pod only once (7)'s commit has
   landed, after (a) and (b) verified at both ends, flag 8's screen at 0, the join's EQUAL and, at a final end
   (COMPLETE or CAP), (d) verified at both ends; at a PAUSE, without (d). It then reads back until EXITED and writes
   the stop record. Any other state (a STOP of the chain, flag 8's hit, the join's STOP, a verify short of all OK,
   no `chain.end`, the commit not landed) holds the pod RUNNING and comes to the coordinating session as a block for
   the PI (s11 review v1's finding 2).

## 14. Points for the seat (in the window's request)

1. L:603's reading: the restart test the sitting's gate, before the chain, not a step of the wrapper (section 3).
2. The staging folder's name (section 13 (b)).
3. The admits' commit: in the close's commit at the latest, or before the sitting in a commit of their own
   (`gitignore_admits_v2.txt`; section 13 (7)).
4. sit:51's "the campaign's BLIND records' paths at the close" read as the store's 59 files, closed under
   `data/s/ckpt/campaign/` (section 6).
5. The join's scope: two of the 60 digests are the driver's own; the rest are held by the copy-back's verify at
   both ends (section 8).
6. A PAUSE: the 60 files placed and committed as of the pause (L:434–435), the arrays on the volume with the copy
   and the store for the ruling (section 13).
7. A resume is not this set's: after a PAUSE's ruling (L:438–439), a v3 with its own set, out and work names, on
   the same copy and store, which this wrapper refuses (flag 7, sit:43: no retries).
8. G-READ-s's outputs: no code at HEAD names them, so their admits come with G-READ-s's build; the VERDICTS' three
   are admitted here (`scripts/s_analyze.py:97–100`).
9. `chain.end`'s two added fields, the copy's clean check and the exit (section 7).
10. `grep` new among the wrapper's tools (section 4); the box's grep and git not characterized for the set's forms,
    which were probed on the laptop's (section 12); the end check's form probed on the box's git before the launch,
    a miss a STOP with the line not launched (section 3; s11 review v1's finding 4).
11. The commit stays `1c6487c` whatever lands on `main` before the sitting (section 1).
12. The laptop's floor before the captures' copy, n-build's figure (section 9).
13. Message 5's clean copy-back read for the campaign's one stage, with L:434–435: the pod stops once the close's
    commit has landed, after the chain's end line with exit 0, 3 or 5 and the campaign's END line, (a) and (b)
    verified, flag 8's screen at 0, the join's EQUAL and, at COMPLETE or CAP, (d) verified; anything else holds it
    RUNNING (section 13 (8); s11 review v1's finding 2). The pod session's to take.
14. The store's `-diff` line (`gitattributes_s_v2.txt`, appended to `.gitattributes`; s11 review v1's finding 1): the
    close commits 56 records files that carry each read's margin and pick, and nothing at `1c6487c` keeps them out
    of a diff or a log -p. The placement refuses unless the line is committed (section 13 (6)). n-build proposes
    the commit before the sitting, with the admits or on its own, so that the blinding precedes the records, as the
    blind tracks' lines did, each at a build or a first run of record (`5f7b968`, `cd9756e`, `a665a09`, `d215d5b`,
    `6df2131`). Nothing under `data/s/ckpt/` is tracked at `1c6487c`.
    What the line keeps out (s11 review v2's finding 5): a diff, a log -p, a `show` of a commit and format-patch's
    text print no byte of a store file; `show <commit>:<path>`, blame, `diff --text`, `log -p -a`, an external diff
    (`GIT_EXTERNAL_DIFF` or `diff.external`) and format-patch's binary patch do, and `--stat` and `git grep` name
    the file. No step of the procedure uses those on the store; the line's comment ("never renders in a diff or a
    log -p") names the forms it holds for.
