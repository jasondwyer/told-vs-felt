# s step 12 — G-READ-s: the window's request (n-build) and grant (the coordinating session), PI date 2026-12-30

*n-build asks for one run of G-READ-s, on the PI's routing of 2026-12-30, item 6: "G-READ-s's window may be asked
for now (PROPOSAL-s v0.2 §8 step 12): n-build's request, the coordinating session's grant, the command's four
values as §1 gives them" (the routing `c188f934…7553` and the seat's raw `0524e7a7…f8b6`, both committed at
`9c96b77`). The run reads the campaign's records and captures, which stay blind until s's VERDICTS, so it runs in a
window of its own (WORKFLOW v2.0 §5; the seat's raw of 2026-12-29, `c04fa591…2a05`, §5, term 4). PROPOSAL-s v0.2
line 84 has G-READ-s after the campaign and before VERDICTS. Sections 1 to 4 are n-build's; section 5, the grant,
is the coordinating session's.*

## §1 What runs, once

- **HEAD at the request:** `9c96b77bcfc65950a0590170eb5736d056bca387`, origin's main, with the seat's read of the
  close's entry routed. The campaign's close: `36dc629`.
- **The tool of record:** `scripts/s_gread.py` at sha256
  `d19898d3f010e20f389815bf8590dbf5862808c9d07f8247438104f5e6166595` (n-build's v9), committed at
  `1a1feb63afc7dba361c46534e593bfcb08b794b4`. No commit has changed it since; HEAD's bytes are those.
- **The command,** its four values as the seat's raw `0524e7a7…f8b6` (§1) and the close's entry give them:

  ```text
  python -I -B scripts/s_gread.py run
    --campaign-list results/raw/2026-12-29_s-s11-chain-v3_campaign_list.sha256
      41d93f82da8e01dba91bb37a0ba572bd42014cbe1b028e3c198c2ee1ee14bf16
    --captures-list results/raw/2026-12-29_s-s11-chain-v3_captures_list.sha256
      7e94d4702bdca95cc67f017eae88bb8a8f48a06b45836ce224ced987d640e8d3
  ```

  The list of record has 60 lines and the captures' list 775 (the close's entry).
- **`S3_STAGE`** names the staging folder, where the close placed the arrays, in the environment. It stands in no
  argument and is printed nowhere. Nobody lists, opens or tests that folder but the tool, which opens each array
  by name (R5).
- **The steps:** n-build's steps script v6 (`fdc34b6b…ffdc`; scratch, never committed) with its seven blanks
  filled by the coordinating session (`47ef56c5…97b2`): the run's folder, the tool's commit, the four values and
  `S3_STAGE`'s value. `check`, `run`, `wait` and `after`, each once, each a call of its own. `run` launches one
  process from the repository's venv (`jl*/.venv/bin/python`), at nice 19, under `nohup caffeinate -is`, with
  `TMPDIR` in the run's folder.
- **Read by n-build before this request:** the filled steps against v6, which differ in the seven blank lines and
  nothing else (the staging folder's value masked in that reading, never printed); the four values against the
  seat's raw (§1) and the close's entry; HEAD's tool against v9, byte for byte.

## §2 What the run reads, and what it prints

- **Before any fit** (R5, R12): the tool holds its own bytes, the analyzer's, LOCK-s.md's, the s package's and its
  modules' to their pins. It holds each list to its name's form, HEAD's committed bytes and the sha256 the command
  gives. It holds the store, as committed at the close, to the list of record: a file off the list, or one that
  the list names and the store lacks, is a refusal, and each file must be at its listed sha256. It holds the
  campaign's identity to LOCK-s v1.1, to this checkout's s package and to the band 33–63. Then it opens the 775
  arrays in the staging folder by name, each at the captures' list's sha256. It does not list that folder.
- **The fits:** the repeat check (R9); the comparator, 24 random directions × 31 layers, no shuffles; then A's 31
  layers, each with 200 shuffles (Q1 at its default). The folds use `cv_seed` 20261116 and the shuffles
  `shuffle_seed` 20260905 (the dated note on LOCK-s).
- **What it prints** (R11): the head (each pin and list by its sha256; the counts of records, pairs, sessions and
  directions; the environment), the repeat check's two lines, the comparator's largest band median, A's band
  median, the state, how many of the 31 layers are above their null, the artifact's sha256, and any warnings by
  category and message. It prints no value of a read, of a session or of a single layer, no store file's name
  and no absolute path: a REFUSED or FAILED line gives a store file by its list's line and any absolute path as
  "[a path]".
- **What it writes:** the artifact `data/s/gates/G-READ-s.json` (schema `s-gread-v1`), once, through a temporary
  file beside it, then read back. Nothing else in the repository.
- **The steps:** `check` and `run` hold HEAD; the pins, the two lists' among them, by sha256, with nothing of
  their content printed; the admit; and `data/s/gates` with no file beyond what is committed. `after` reads the
  run's exit, its err and its end line, the head's two list lines, and the artifact against the sha256 that the
  out names. The run's out, err and exit go to files in the run's folder in scratch. Nothing of that folder is
  read before the wait has ended.

## §3 What it needs, and how long

- **The laptop,** on AC power with its lid open (`caffeinate -s` holds the system awake on AC alone, and the steps
  refuse to launch otherwise); Low Power Mode off; none of the five thread variables set, so that the fits run at
  numpy's defaults (R8).
- **Nothing on the box:** the tool refuses on a pod (R8). The pod is stopped (EXITED at the seat's read, its raw
  `0524e7a7…f8b6`, §1).
- **Alone:** no other Python process when `check` and `run` test for one. From the launch until `after` is done,
  nobody starts Python on the laptop and nobody commits. No model runs.
- **Memory:** about 1 GiB expected (the block's §2, `84de6a9d…7755`). Measured: the tool without its fits peaks at
  704 MiB at the full design, and the classifier alone at 613 MiB on A's rows (the tool's commit entry,
  `1a1feb6`). The laptop has 48 GiB.
- **Time:** about 7.6 h, in one process (the block's §2): the comparator's 744 AUCs, about 11 min, and A's 6,231
  (31 layers × (1 + 200 shuffles)), about 7.4 h. The first single calls gave 7.8 h. Hashing the inputs takes
  under a minute. `wait` looks at the process every 600 s.

## §4 How it can end

- **Exit 0, COMPLETE,** whatever the state: `after`, then the entry of record with the artifact, the run's out
  and this raw, after one blind values-check (WORKFLOW v2.0 §6).
- **Exit 1, REFUSED** (a refusal before the primary fits, the repeat check's included): nothing is written. The
  next window's request names the cause.
- **Exit 1, FAILED** (once the primary fits have begun, or on any other error): the line names its cause, then
  each file of the run's own that the failure removed, or says that it is still there (R21). The next window's
  request names the cause. A FAILED line that is not an interruption comes to the seat first (the seat's raw
  `bf32754d…8d0b`, §4, term 4; the PI's item 6). At this window a FAILED line cannot come from an interruption:
  the launch starts the process with SIGINT ignored, so an interruption here is a kill, which prints no line.
- **Another exit, or none:** a kill, a crash, or the machine's stop. `after` finds no exit 0, or no exit file. The
  run starts again whole, in a new window whose request names the cause; there is no resume (R6–R9).
- **A launch that does not hold:** `run` finds no process naming the run after 2 s. There is no wait, and
  `after` reads its end.

## §5 The grant

*The coordinating session's; sections 1 to 4 stand above as n-build sent them (`67a8238d…3556`, 100 lines).*

Granted under the PI's routing of 2026-12-30, item 6, for one run by n-build at the HEAD of §1: `check`, `run`,
`wait` and `after`, each once and in that order.

- **Checked before it:** the request at its sha256; the filled steps against v6; the four values in the seat's raw
  and in the steps; HEAD's tool; the request's figures of time and memory in the block's §2; HEAD at origin's main
  with nothing modified or staged; the laptop on AC power with its lid open, Low Power Mode off and no Python
  process; the pod EXITED at the provider.
- **From the launch until `after` is done,** no session starts Python or a model on the laptop, commits, or writes in
  the repository. The pod session has been told.
- **Nothing of the run's folder is read** before the wait has ended. An errors file that is not empty is read by
  n-build alone, with any line that holds the staging folder's value withheld.
- **It ends** with `after`, or with a launch that did not hold. After a FAILED line nothing more runs, and the line
  goes to the seat. After a refusal or a kill, a new request names the cause.
- **Nothing else** is started, stopped or changed under it. The report follows as a section 6, before this raw is
  committed with the gate's entry.

## §6 The report

*n-build's, after `after`; sections 1 to 5 stand above.*

The four steps ran once each and in order, from the coordinator's filled steps (`47ef56c5…97b2`), at the HEAD of
§1, `9c96b77`. Each step's output went to a file of n-build's and was read once the step had ended.

- **`check`: PASS, exit 0.** It printed HEAD `9c96b77bcfc65950a0590170eb5736d056bca387`; the laptop on AC power;
  the sleeps and wakes since boot (Sleep Count 1, Dark Wake Count 0, User Wake Count 1); the five thread
  variables unset; the pins: the tool `d19898d3…6595`, the analyzer `ffac183f…3176`, LOCK-s.md `d741bba2…3759`,
  the list of record `41d93f82…bf16`, the captures' list `7e94d470…e8d3`, and valence_core as at the BUILD
  `1a1feb63`; and the command, with both lists' paths and sha256s (S3_STAGE in the environment).
- **`run`: PASS, exit 0.** PID 13606. Its command line is the check's command under `nice -n 19`, with the out
  and the err sent to the run's folder and `EXIT=$?` to its exit file.
- **`wait 13606`, polling every 600 s: exit 0.** It printed "ended; polls off AC power: 0; go to after".
- **`after 9c96b77…`: PASS, exit 0.** HEAD had not moved (no NOTE line); the run's exit was `EXIT=0`; the status
  was `G-READ-s COMPLETE`; the out's head prints both lists by the command's four values (R11); the laptop was
  on AC power. Sleep Count was 1, as at `check`, so the laptop did not sleep during the run. Its silent checks,
  which print only on a failure, all held:
  - the err file is present and empty;
  - the out names the artifact's sha256, and `data/s/gates/G-READ-s.json` is a regular file at it, with no
    temporary beside it;
  - `data/s/gates` holds exactly the artifact, untracked and admitted;
  - the five pins are clean at HEAD and at their sha256s, and valence_core is unchanged since the BUILD and
    clean;
  - the run's temporary folder is empty.
- **Time:** the process ran about 7.4 h: 26,570 s from the run step's output, written 2 s after the launch, to
  the write of the exit file (the two files' times, read after the wait had ended). §3 said about 7.6 h. The
  wait ended 446 s after the exit, within one poll. Memory was not measured at the window.
- **Off its form:** nothing. There was no FAILED line, no refusal, no kill and no NOTE line. n-build started no
  Python from the launch until `after` was done, and none was running when the wait ended. n-build made no
  commit and no write in the repository. The out's values stay in the out: `after` read it, and n-build printed
  nothing of it beyond `after`'s own lines.
