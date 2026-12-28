# G-FID-s's chain, launch set v2: the note (n-build, PI date 2026-12-28)

The set for G-FID-s's sitting: the stage `gfid` (`scripts/s_sessions.py`, `run_gfid`) under LOCK-s v1.0 as committed
(`LOCK-s.md` `bbfd3a7b…a356`), on the characterized box, the same pod as sittings 1 and 2. It answers the
coordinating session's request of 2026-12-28 for the package's second version, item 5 ("The launch set, version 2,
new names throughout (v1's hashes were sent): chain, join, placement, fill, files list, hashes, note, one command
file, the .gitignore admits. 59 store names + 2 blind outputs + 1 readable = 62 names."), on the seat's answers of
2026-12-27 (`edad764b…21f2`; "the seat's Qn" below) and its answers on the false pauses of that day (`d5715655…133f`;
"the seat's answers on the false pauses"), as the PI routed them ("Route as given", `4183b2d5…0932`). It is sitting
2's set v2 (`chain_s11_v2.sh`, `join_s11_v2.sh`, `place_s11_v2.sh`, its note `chain_note_v2.md`; "sitting 2's note")
in G-FID-s's form, with G-FID-s's names, and it replaces launch set v1 (sent, never launched; none of v1's names is
reused). Every choice below is n-build's word unless an answer or a ruling is cited, and each is strikable by the
seat. Nothing here runs on a model, the pod or the volume before the sitting.

**The list is spread, named in one place, the launch command** (the coordinating session's answer of 2026-12-27,
point 3; the seat's answers on the false pauses, item 1 of their routing: "the set runs on 136 sessions as the
block's §5 item 1 has it"): `chain_cmd_gfid_spread_v2.txt` carries the word `spread`, its last, as its name does
(the coordinating session's message of 2026-12-28 on the set's names, point 1). The wrapper takes the list as its
fifth argument and refuses any other word, holds the copy's list file to the list's pin, gives it to the stage
(`gfid --list spread`), and holds the stage's END line to the pin; the identity's `run_order_sha256`, the report and
the END line name the list.

**The report is in two files and the stage writes three outputs** (the seat's answers on the false pauses, §4): the
readable report, `data/s/gfid/gfid_report.json` ("counts and §3's numbers only", pooled and by arm group); and, beside
the records in `data/s/ckpt/gfid/`, blind with them until s's VERDICTS, the tables, `gfid_tables.json`, and the
runner's stage report, `gfid_stage.json` (it counts by kind and over tiles).

## 1. The set's files

| File | Where | What |
|---|---|---|
| `chain_gfid_v2.sh` | box | the wrapper: one process, every command in the foreground (393 lines) |
| `chain_manifest_gfid_v2.txt` | box | shasum's form: 48 paths at the package's commit (below) |
| `chain_hashes_gfid_v2.txt` | box | `hashes`' output on the kit's tree (13 lines); pre compares by `cmp` |
| `chain_cmd_gfid_spread_v2.txt` | laptop | the launch command, the list spread, one line |
| `chain_files_gfid_v2.txt` | laptop | every file of record the chain can leave, by name and class (849) |
| `join_gfid_v2.sh` | laptop | the join: the list of record and `chain.end` held to the stage's own lines |
| `place_gfid_v2.sh` | laptop | the close's placement: the list of record's 62 files into the repository |
| `gitignore_admits_gfid_v2.txt` | laptop | the `.gitignore` admits, one by one (87 lines), in the package commit |
| `fill_gfid_v2.sh` | laptop | after the package's commit: the pins filled from the commit, by tool |
| `chain_note_gfid_v2.md` | laptop | this note |

The stand-in harness (`standin2/`: the scripts' cases and their mutation passes) stays in n-build's scratch; the kit's
test output carries its results.

No `.gitattributes` line comes with this set: the store's line `/data/s/ckpt/** -diff` is committed already (line
25 of `.gitattributes` at `9202fb0`, sitting 2's), and it covers `data/s/ckpt/gfid/`, the two blind outputs beside
the records with them. The readable report under `data/s/gfid/` asks for no attribute. The placement refuses unless
the line is there, whole, at HEAD.

- **The pins.** The wrapper's pin block holds ten values. Two are fixed in the draft: the lock's sha256 and the
  list's (spread `0a12687d…05bc1`, the driver's `schema.GFID_LISTS`). Eight are placeholders (`@@...@@`) filled by
  `fill_gfid_v2.sh` after the package's commit: the commit; the driver's blob and sha256 at it; the package's and
  the closure's sha256s (the hashes file's first and last lines); the manifest's sha256; the hashes file's sha256;
  the self-test's last line. The fill archives the commit (positive includes alone), builds the manifest there, runs
  `hashes` (equal by `cmp` to the set's file) and the self-test (exit 0, its last line the predicted one) on that
  tree, asserts each predicted value equal to its value at the commit, and writes the filled wrapper and the command
  file (`@@COMMIT7@@`, the commit's first seven characters). The filled wrapper's diff from the draft is those eight
  lines alone, and the command file's its one line; the fill asserts both and ends with one line naming every
  output's sha256. The predicted values are the kit's (its entry's draft). The commit is the package's own commit,
  so the copy at it holds the package, the set and the admits; a commit that lands on `main` after it changes
  nothing the stage reads.
- **Why after the commit.** `RESULTS.md` is a manifest path (the driver reads it: the G-TIME-s cap's figure and the
  v0.1 lock's sha256, `gtime_cap_of_entry` and the box check), and the entry the package commit adds changes its
  bytes; the commit id exists only then. Nothing else in the set waits on the commit. The entry must not hold the
  bold phrase `**G-TIME-s's cap is … ms,**`: the self-test reads every occurrence of it and wants one figure.
- **The manifest** is sitting 2's 41 paths (sitting 2's note, section 1) and seven more: `valence_core/s/gfid.py`
  (the report's arithmetic, new), the set's three files `data/s/gfid/set/plans.jsonl`, `positions.json`,
  `units_spread.json` and its rendering's three, `data/s/gfid/ids/MANIFEST.json`, `passages.jsonl`, `segments.json`:
  48 paths, in C byte order. `scripts/s_gfid_set.py` (the set's builder) is not a manifest path: the stage never
  runs it.

## 2. The box's names

Each name is a plain token. Each folder is refused if it exists: the wrapper refuses its two, the pod session its
own.

- `/workspace/nsite/gfid-set-v2/`: the three box files of section 1, shipped by the pod session.
- `/workspace/nsite/copy-gfid-<commit7>/`: the copy, a checkout at the commit, made by the pod session from its
  bundle in sitting 2's form (a local clone, detached, sparse and non-cone, the patterns `'/*' '!/data/m[f]3/'
  '!/data/*/ckpt/' '!/data/*/reports/'`). The stage writes into it under `data/s/ckpt/gfid/` (the store: its 59 files
  and the 775 arrays, and beside them the two blind outputs, `gfid_tables.json` and `gfid_stage.json`; `GFID_ROOT`)
  and `data/s/gfid/` (the readable report, `gfid_report.json`; `GFID_DIR`). `data/s/gfid/set/` and
  `data/s/gfid/ids/` are tracked at the commit and in the copy; the report is an untracked file beside them.
- `/workspace/nsite/out-gfid-v2/`: the launch's folder, made by the pod session just before the launch, new (a
  `mkdir` without `-p`). It holds `chain_gfid_v2_out.txt` (the wrapper's stdout and stderr) and `chain_gfid_v2.exit`.
- `/workspace/nsite/work-gfid-v2/`: the chain's work folder, made by the wrapper: the seven logs, the two lists and
  `chain.end`.
- `/tmp/gfid-tmp-work-gfid-v2/`: every command's TMPDIR, on the box's local disk; made by the wrapper and removed at
  the end when empty.
- `/workspace/nsite/probe-gfid-v2/`: the end check's probe (section 3), in the copy's form; left as it is.
- `/workspace/nsite/sync-gfid-v2/`: the sync, a git bundle of the laptop's `main`, the pod session's, as in sitting
  2; its ref `refs/bundles/gfid-sync-v2`, in the box's checkout.

Sitting 2's copy, store and 775 arrays (`copy-s11-1c6487c/`) stay on the volume untouched; nothing in this set reads,
lists or removes them.

## 3. The launch and the PID

- **The start** is the PI's word, with the fresh hourly price first (WORKFLOW v2.0, section 8), on the pod held
  EXITED since sitting 2. **The restart test first,** as at sittings 1 and 2 ("the restart test is the sitting's
  gate", the PI's routing of the seat's answers of 2026-12-11; sitting 2's note, section 3), the pod session's,
  before the chain; a FAIL is an incident (stop, touch nothing, escalate), and the line is not launched.
- **The preflight** (the pod session's): the floors (section 9); the three box files at their sha256s; the copy at
  the commit; the probe (below); the box's names absent, the launch's folder made last.
- **The end check's probe**, sitting 2's (sitting 2's note, section 3) in G-FID-s's names: in a local clone of the
  copy at the commit, in the copy's own form, made in `/workspace/nsite/probe-gfid-v2/`, with four empty stand-ins
  made there (`data/s/ckpt/gfid/identity.json`, the two blind outputs beside it and `data/s/gfid/gfid_report.json`),
  the wrapper's end form, verbatim:

  `git --no-optional-locks -c core.excludesFile=/dev/null -c core.fsmonitor=false -C <the probe> status --porcelain
  --ignored --untracked-files=all -- . ':(exclude)data/s/ckpt/gfid' ':(exclude)data/s/gfid/gfid_report.json'`

  prints no line; with one more empty file, `data/s/gfid/stray.json`, it prints the one line
  `!! data/s/gfid/stray.json`. Any other output is a STOP before the launch, and the line is not launched.
- **The command** is the command file's line: sitting 2's line with its names changed (the wrapper, the copy, the
  work folder, the out file, the exit file) and the list's word, `spread`, added as the wrapper's fifth argument. It
  sources `/workspace/env.sh` and exits 97 if that fails; the wrapper never sources it. The pod session launches it
  under `nohup` (and `setsid`, for an abort), stdin from `/dev/null`, detached, and prints the PID.
- **The PID, the end-wait and an abort** are sitting 2's (sitting 2's note, section 3), the process name
  `s_sessions.py` and no compute app left: the copy-back starts only when the PID is gone and neither remains. An
  abort is the PI's word alone, `kill -TERM -- -<PID>`, the whole group; it leaves no `chain.end`.
- Success is read from `chain.end` alone, never from `chain_gfid_v2.exit` alone.

## 4. What runs, in order (the wrapper)

0. **Refusals.** Exit 2, one line "REFUSED before the chain: <reason>", nothing written:
   - five arguments not given; the list not `spread` ("the list is spread, G-FID-s's list of record"); an argument
     off the grammar (absolute; letters, digits, `_ . / -`; no `..`, `//`, `/./`, trailing `/` or `/.`);
   - a tool absent (`git shasum cmp grep head tail wc tr mkdir rmdir dirname basename`);
   - the set's two box files not at their pins, or the hashes file not carrying the pinned package line first and
     the pinned closure line last;
   - the interpreter not an executable file;
   - the copy not a folder (a link refused), its HEAD absent or not the commit, its driver not at the blob and sha256
     pins;
   - **the copy's list file** (`data/s/gfid/set/units_spread.json`) not at the list's pin;
   - **the store's folder or the readable report present in the copy** (the two blind outputs are in the store's
     folder): "G-FID-s runs once, from read 1" (the driver's own refusals say the same, `gfid_refusals`; no resume,
     no re-run);
   - the copy not clean (status with the global excludes file off, no file-system monitor, no optional lock; its
     warnings are lines too);
   - the local tmp not a folder that resolves to itself; the work folder or the TMPDIR present, the work folder's
     parent not a folder, or either `mkdir` failing.

   Then it prints the cuBLAS setting it found and exports `CUBLAS_WORKSPACE_CONFIG=:4096:8` and `TMPDIR`.
1. **Pre:** the manifest (`shasum -a 256 -c` in the copy, every line OK); the self-test (exit 0, its last line the
   pinned one); `hashes` (exit 0, equal by `cmp` to the set's file); the copy clean again; **the lock**: `LOCK-s.md`
   at its pin and its line `lock: LOCK-s v1.0` exactly once (stripped by the shell's `[:space:]` class). The stage's
   cap is its own constant, `schema.GFID_CAP_MS` = 6,000,000 ms measured from 0, never the lock's cap line, and v1.0
   names sitting 2's package (v1.1 re-measures it), so the chain asks the lock for no name and no cap: the driver's
   own check at `gfid` is the pin alone (`box_prepare`). Any failure is a STOP; only the lists and the end follow.
2. **The stage** (`gfid --list spread`), only on pre's PASS. Its stdout is `gfid.log`, its stderr `gfid.err`. Inside
   it (`run_gfid`): the refusals; the identity (s-identity-v3, stage `gfid`; every pin of record but `plans_sha256`,
   `run_order_sha256` and `ids_manifest_sha256`, the set's, the list's and the set's rendering's); its IDENTITY line;
   G-VER (s) before any read, on the set, not of record (a STOP launches no read, exit 6); the load; the 192 units in
   the list's launch order, every counted read re-computed; the report and the tables; RUNNER-CHECK (the runner's
   counts against the tables' recount: `equal` or `DIFFERS`, no count, never a stop); a line per pause (its kinds and
   launch index); the results line, pooled; three OUTPUT lines (each output's path and sha256); its END line:

   `G-FID-s END <COMPLETE|PAUSE|CAP> list spread <the list's sha256> gfid_report.json <sha256> gfid_tables.json
   <sha256> gfid_stage.json <sha256>` (one line).

   The wrapper reads `gfid.log`'s lines beginning `G-FID-s END `: exactly one, of its form, gives the state, the
   list's sha256 and the three outputs' (its form names the list spread, the one list); it takes each output's
   sha256 where the output is a regular file. One line follows:
   - exit 0 with COMPLETE, 3 with PAUSE or 5 with CAP; the END line's list sha256 the pin; each of the three sha256s
     the file's: "gfid: its END line, the list spread and the three outputs at their sha256s";
   - those exits and states with any of those differing: a STOP line naming each difference ("its list sha256 is …,
     not …"; "it names … for gfid_tables.json; the file is …");
   - no END line of its form (none, two, text after it, another list's word, a kill, a refusal, G-VER (s)'s STOP): a
     STOP line with the exit and the count of lines beginning `G-FID-s END `;
   - an END line of its form whose state is not the exit's: a STOP line naming both.
3. **The lists, in every case** (section 5).
4. **The end.** The copy clean outside the store's folder and the readable report, each excluded by pathspec and so
   never listed (a STOP line if not); the TMPDIR removed when empty; the end line, last (section 7).

Each command runs as `<interpreter> -I -B -u scripts/s_sessions.py <command> ...` in the copy, stdin from
`/dev/null`; stdout to `<work>/<name>.log`, stderr to `<work>/<name>.err` (`selftest`, `hashes`, `gfid`);
`manifest.log` takes both of the manifest check's streams.

## 5. The lists

- Two files in the work folder, in shasum's form, run in the copy's root: one line per name that exists there as a
  regular file (not a link), in the wrapper's order (C byte order), each once; never a listing of a folder.
- **The list of record, `gfid_record.sha256`** (62 names): under `data/s/ckpt/gfid/`, the store's 56 records files
  by the store's own names (one per arm and direction: `A__valence`, `B__valence`, `P_A__valence`, `P_B__valence`,
  `C__none`, `Cs__none`, `D__none`, `Ds__none`, `R_A__rand_<d>` and `R_B__rand_<d>` for `<d>` in `00`..`23`), the two
  blind outputs `gfid_stage.json` and `gfid_tables.json`, and the store's `identity.json`, `invocations.jsonl` and
  `units.jsonl`; then the readable report, `data/s/gfid/gfid_report.json`. The list spread holds every arm and all
  24 random directions (four R units each), so all 56 records files are written at COMPLETE.
- **The captures' list, `captures_list.sha256`** (775 names): `A__valence` and `R_A__rand_00`..`23` at each band
  layer `33`..`63`. The store makes each array whole when it opens, at the campaign's capacity whatever the units
  (`capture_capacity`): A `[2,880, 5,120]`, each R_A direction `[720, 5,120]`, float32; 12,799,180,800 data bytes,
  12,799,280,000 with the headers. An END line of any state means all 775 exist.
- **In each end** (stand-in cases in brackets): COMPLETE: all 62 and all 775 [c01, c74]; PAUSE or CAP: the records
  files written so far, `identity.json`, `invocations.jsonl`, `units.jsonl` once a unit has closed, the three
  outputs, all 775 [c02, c03]; G-VER (s)'s STOP and a refusal: nothing written, both lists empty [c04, c05]; a STOP
  after the preparation, a kill, an exit without an END line: the names that exist [c06, c07, c09]; pre's STOP: both
  lists empty; a name that exists but cannot be hashed: a STOP line, absent from its list, exit 4 [c18, c19]; a name
  left as a link: absent with no line, the join stops on it at COMPLETE [c17].

## 6. The classes (`chain_files_gfid_v2.txt`)

One line per file of record, `<CLASS> <OUT|WORK|COPY> <name>`. A file not in it is never copied, read or listed.

- **READ** (13): the launch's two files (OUT); `chain.end`, the seven logs and the two lists (WORK); the readable
  report (COPY), copied with the list of record and read only after the join's EQUAL. `gfid.log` and `gfid.err` are
  read only after flag 8's screen counts 0 (section 13). The report holds counts and §3's numbers only, pooled and by
  arm group: no unit id, session, direction or tile, and no place in the launch order (the seat's answers on the
  false pauses, §4). At a PAUSE it says only `end_state` PAUSE and `state` INCOMPLETE; the pause's kinds and launch
  index are on the stage's printed line in `gfid.log`, and in full in the blind stage report (the coordinating
  session's message of 2026-12-28 on the package, point 1).
- **CKPT** (61): the store's 59 files and the two blind outputs beside them, by the list of record: copied back into
  the staging folder, placed into the repository and committed at the close; read by nothing but the stage's own
  code, G-VER, the analyzer and the gate's screen (WORKFLOW v2.0, section 3.2; the seat's Q7: "the records blind
  until s's VERDICTS"; the seat's answers on the false pauses, §4: "Blind with the records (`data/s/ckpt/gfid/`,
  until s's VERDICTS)").
- **CAPTURE** (775): the arrays, **on the volume** (the seat's Q7, D2): listed by name and sha256 in
  `captures_list.sha256` (READ), never copied, never committed. This is the one difference from sitting 2's close.
- **VOLUME or the local disk:** anything else, never copied, listed or read (a `.creating` beside an array, a
  writer's temporary, every other file of the copy).

## 7. The end line and the exits

- **`<work>/chain.end`**, one line, written last, repeated as the wrapper's last stdout line:

  `CHAIN gfid v2 END: pre <PASS|STOP>; gfid <E> <STATE>; list <list>; report <H>; tables <H>; stage <H>; record <k>
  of 62; captures <m> of 775; copy <clean|NOT clean>; exit <X>` (one line in the file)

  `<E>` the stage's exit or `not-started`; `<STATE>` the END line's state where exactly one END line of its form
  exists, else `none`; each `<H>` the output's sha256, or `absent`; `<k>` and `<m>` the lists' counts.
- **The exit:** 0 with pre PASS, the stage 0 COMPLETE, its END line agreeing (the list's pin, the three sha256s), no
  list failure and the copy clean; 3 and 5 the same at PAUSE and CAP; 4 any other end (a STOP for the seat); 2 a
  refusal (no end line). The exit says nothing of the two counts or of the IDENTITY line; the join asks for those,
  and the close takes the exit only with the join's EQUAL.

## 8. The join: `join_gfid_v2.sh`

- **What it holds.** The stage writes no copy-back list, so the driver's own digests are two printed lines: the END
  line's three sha256s (and the list's) and the IDENTITY line's identity sha256, which is `identity.json`'s. The join
  holds the list of record and `chain.end` to those lines; the other 58 names and the 775 arrays are held by the
  lists alone, and the 62 files' bytes from the box to the laptop by the copy-back's `shasum -a 256 -c` at both ends.
- **When:** on the laptop, after the copy-back's (a) and (b) and after flag 8's screen counted 0. With no END line in
  `gfid.log` there is no join ("the list is the only list", sitting 2's rule); it says so and exits 4.
- **The rule (EQUAL):** no NUL byte, each file ending in a newline; `gfid.log` holds exactly one END line of its form
  and exactly one IDENTITY line of the form `IDENTITY gfid <sha256>: list spread <sha256>; cap 6000000 ms; <n> units;
  <n> non-shard files at the manifest's sha256s`, the two naming the list at the same sha256; each list in shasum's
  form, its names among its own, in C byte order, each once; the list of record names the three outputs at the END
  line's sha256s and `identity.json` at the IDENTITY line's, and at COMPLETE all 62; the captures' list all 775;
  `chain.end` one line of its form (`pre PASS`; 0 COMPLETE, 3 PAUSE or 5 CAP; `list spread`; `copy clean`; exit 0, 3
  or 5), its state and three sha256s the END line's, its counts the lists', its exit the stage's. EQUAL is exit 0;
  anything else one STOP line, exit 4; a refusal exit 2. It prints no line of `gfid.log`, opens no listed file,
  writes nothing, runs in the C locale and refuses a bash older than 4.4.

## 9. The floors: the preflight's, not the wrapper's

- `/workspace`: at least 16,000,000,000 bytes available, measured with the copy and the set in place (sitting 2's
  floor, unchanged): the 775 arrays the store makes at open, 12,799,280,000 bytes, and the records, the outputs and
  the logs. **The check against the records** (v1's build request, its last item; unchanged): sitting 2's preflight
  measured 153,344,802,816 bytes available on `/workspace` (RESULTS.md at `9202fb0`, line 248), with its copy and its
  set in place and sitting 1's 31 arrays (1,828,458,368 bytes with their headers; line 2295) already on the volume,
  before its own 775 arrays. Since then those 775 arrays (12,799,280,000 bytes with their headers) and sitting 2's
  records have stayed on the volume: counting the arrays at their nominal size, 140,545,522,816 bytes (about 131 GiB)
  less the records, more than eight times the floor. The figure of record is the preflight's measure on the box.
- `/tmp`: at least 1,000,000,000 bytes (a margin; no command writes a large file to its TMPDIR).
- The laptop: no floor beyond the 62 files and the READ files; the arrays are not copied (section 6).

## 10. Durations: bounds only

- The stage runs under its cap, 6,000,000 ms in the cap's measure (the records' summed `duration_ms`, from 0), a
  constant of the stage (`schema.GFID_CAP_MS`) as G-TIME-s's was; at the cap it ends in CAP (exit 5). The seat's Q6
  kept captures on: "the hour of wall time is cheaper than a second declared difference". G-TIME-s's ratio of wall
  time to the cap's measure was 3.24 (LOCK-s v1.0, its G-TIME-s figures); at that ratio a run that reaches the cap
  takes about 19.4 M ms of wall time, 5.4 h. The set predicts no figure of its own; the end-wait budget and the rental
  are the PI's at the start.
- The rest (the manifest, the self-test, `hashes`, the lists' hashing of 837 files, about 12.8 GB) has no bound in
  the set; each command's line in the out file carries its seconds.

## 11. The out file, line by line (predicted; `<...>` varies, `...` cuts a long line here)

```
chain gfid v2: the list spread; the work folder /workspace/nsite/work-gfid-v2, new; the commands' TMPDIR ...
== 0 the set and the copy
chain_manifest_gfid_v2.txt: sha256 <the pin>, as pinned
chain_hashes_gfid_v2.txt: sha256 <the pin>, as pinned; the package <the pin>, the closure 287b112e...
git version <the box's>
the copy: HEAD <the commit>; scripts/s_sessions.py blob <the pin>, sha256 <the pin>, as pinned; data/s/gfid/set/...
RUNPOD_POD_ID: <the pod's id> (the stage checks it)
CUBLAS_WORKSPACE_CONFIG before this script: <env.sh's value, or <unset>>; exported now as :4096:8
== 1 the manifest: shasum -a 256 -c in the copy, 48 lines
manifest: 48 of 48 OK
== 2 the self-test (TMPDIR on the local disk)
selftest: exit 0, <s> s
selftest: <the pinned last line>, as predicted
== 3 hashes, against the set's (cmp)
hashes: exit 0, <s> s
hashes: equal to the set's
the copy after the self-test and hashes: clean
== 4 the lock: LOCK-s.md in the copy (LOCK-s v1.0 as committed, the seat's Q8)
the lock: sha256 bbfd3a7b..., as pinned; 'lock: LOCK-s v1.0' 1 time(s)
== 5 G-FID-s: gfid --list spread, in the copy, data/s/ckpt/gfid/ with its two blind outputs and data/s/gfid/'s report
gfid: exit <0, 3 or 5>, <s> s
gfid: its END line, the list spread and the three outputs at their sha256s: G-FID-s END <state> list spread ...
== 6 the lists, each name where it exists, never a listing: the list of record's 62, the captures' 775
the list of record: <k> of 62 names
the captures' list: 775 of 775 names
== 7 the end
the copy at the end, outside data/s/ckpt/gfid and data/s/gfid/gfid_report.json: clean
the commands' TMPDIR removed, empty
CHAIN gfid v2 END: pre PASS; gfid <E> <STATE>; list spread; report <H>; tables <H>; stage <H>; record <k> of 62; ...
```

A STOP replaces a section's last line with a line beginning "STOP in the chain: "; after a STOP at pre the sections
print nothing until the lists and the end. Stand-in case c01's out file holds these lines in this order.

## 12. The stand-in tests (each part with its own)

- **The wrapper:** `standin2/cases.sh`, 86 cases: 76 of the chain (c01–c76) and 10 of the lock's check (l01–l10),
  with a stand-in interpreter (`standin2/interp`, bash) that acts the driver's three commands and refuses any call
  off the wrapper's form. The copy is a stand-in repository of two commits (a stand-in identity) holding a stand-in
  lock and the stand-in list file; the cases run the wrapper as drafted with its pin block alone rewritten. Changed
  with this set: c10 (the END line naming another sha256 than the tables file's), c13 (an END line naming another
  list, k18: off the form), c71 (k18, a list no longer of record: refused), c72 (the copy's list file off its pin:
  refused), c73 (the END line naming the list at another sha256), c74 (RUNNER-CHECK DIFFERS: a line, never a stop;
  the chain COMPLETE, the join EQUAL), c75 (a stray beside the readable report: the copy not clean at the end), c76
  (a dangling link at the readable report's path: refused). Every case that leaves a `gfid.log` also runs the join
  on its four files and expects its exact line.
- **The join:** `standin2/join_cases.sh`, 59 cases (j01–j59), each from a good set (COMPLETE, PAUSE or CAP) with one
  thing changed; j37 runs it under the laptop's `/bin/bash` 3.2 and expects its refusal. j50 and j51 name the list at
  another sha256 in the END line and in the IDENTITY line; j52–j55 and j59 the tables and the stage.
- **The placement:** `standin2/place_cases.sh`, 39 cases (p01–p39), on a stand-in repository whose `.gitignore` and
  `.gitattributes` are `9202fb0`'s (by `git archive`, each checked against its blob) with the admits appended (and
  one without them), committed; a staging folder holding the 62 names and the 775 arrays; the list in the wrapper's
  form. p25–p35 are sitting 2's blinding cases, the `-diff` line taken out of HEAD's file where a case needs it
  absent; p36 and p38 (no `gfid_tables.json`, no `gfid_stage.json` in the list), p37 (the store admitted, the
  readable report not) and p39 (a blind output with `diff` set back in `.gitattributes`: refused) are this set's.
- **The fill:** `standin3/fill_cases.sh` (`standin2`'s, the command file's new name in f07), 9 cases (f01–f09) on
  a stand-in repository built from the kit's tree with a stand-in paragraph in `RESULTS.md`, committed: refusals
  and early STOPs; and one full run (FILLED; the self-test on the archived tree; the manifest's 48 lines; the
  wrapper's diff the eight pin lines).
- **The mutation passes:** `standin2/mutate.sh`, the null mutant first, each mutant one exact line replaced; the
  wrapper's 102 (m01–m102), the join's 62 (jm01–jm62), the placement's 50 (pm01–pm50). The counts killed are in the
  kit's test output. Left out as equivalent: the names' count refusals (constants); the join's else-branches that
  clear values already empty; and sitting 2's list (sitting 2's note, section 12).
- **Where it runs:** bash and the shell's tools, in scratch, the fill's one full run excepted (the laptop's
  interpreter, model-free: `hashes` and the self-test). The laptop's git is 2.39.5, its grep BSD grep 2.6.0.

## 13. The close, in order (the pod session's runner)

1. **The end-wait** on the PID, then no `s_sessions.py` process and no compute app (section 3). Nothing of the out
   folder, the work folder or the copy is read before.
2. **(a) The READ files** of the out and work folders, by name, each by sha256 at both ends, into the pod session's
   copy-back folder on the laptop.
3. **(b) The list of record's files,** by `gfid_record.sha256`, into the staging folder at their paths:
   `shasum -a 256 -c gfid_record.sha256` in the copy on the box and in the staging folder on the laptop, every line
   OK at both ends. The staging folder is `../jspace-lab-box.noindex/gfid-v2/`, beside the repository, new.
4. **(c) Flag 8's screen, then the join.** Before any read of `gfid.log` or `gfid.err`, sitting 2's screen as ruled:
   a by-tool count of the lines holding `rel/TAU` anywhere but in the masked form ` rel/TAU <blind> ms `, and of the
   lines holding `margin`, `pick`, `zone`, `absdiff` or `scale` followed by a number. 0 is READ; any hit holds both
   files unopened and comes to the seat as a block, and the join does not run. On 0, the join; its EQUAL licenses the
   readable report's read. The stage's printed lines (its per-read lines in the masked form, its RUNNER-CHECK,
   results, OUTPUT and END lines) count 0 on the screen in the driver's toy run.
5. **No captures' copy:** the arrays stay on the volume at every end (the seat's Q7, D2), with the copy and the
   store; `captures_list.sha256` (READ) names them by sha256.
6. **The placement,** in the close's commit window, at COMPLETE, CAP or a PAUSE: `place_gfid_v2.sh <staging>
   <gfid_record.sha256> <its sha256> <repository> <HEAD>`, under bash 5: its refusals as sitting 2's (the list's form
   and sha256; the three outputs and `identity.json` named in it; HEAD and the top folder; HEAD's `.gitattributes`
   holding `/data/s/ckpt/** -diff` whole, the working tree's byte for byte HEAD's, `info/attributes` empty, none
   staged; each target absent and not ignored; each store target, the two blind outputs among them, `-diff` in both
   views; the staging folder at the list's sha256s), then each file copied (never `-p`) and checked, then `git add
   --dry-run` listing each placed path once. The admits are committed in the package commit, so `.gitignore` is
   unchanged at the close.
7. **The commit,** by path, before the pod stops: the placed 62 files, the sitting's raws (the READ files, the
   restart test's record, the probe's record, the copy-back's record) and the entry. No array is staged: the admits
   name the 59 store files, the two blind outputs beside them and the readable report alone.
8. **The auto-stop** after a clean copy-back, on the PI's standing word of 2026-12-18, quoted in the sitting's grant:
   the pod session stops the pod once (7)'s commit has landed, after (a) and (b) verified at both ends, flag 8's
   screen at 0 and the join's EQUAL; then reads back until EXITED and writes the stop record. Any other state holds
   the pod RUNNING and comes to the coordinating session as a block for the PI.

## 14. Points for the seat (and the coordinating session)

1. The list of record is spread (the seat's answers on the false pauses, item 1 of their routing); the launch
   command is the one file that carries it (above).
2. The arrays on the volume (the seat's Q7, D2): listed by name and sha256, never copied; so no laptop floor and no
   (d) at the close (sections 6, 9, 13).
3. The staging folder's name, `../jspace-lab-box.noindex/gfid-v2/` (section 13 (b)).
4. The admits in the package commit, with the set's files that they admit (`gitignore_admits_gfid_v2.txt`).
5. The pins after the commit, by `fill_gfid_v2.sh`; the kit's predicted values asserted equal there (section 1).
6. A PAUSE: the 62 files placed and committed as of the pause; the arrays, the copy and the store on the volume for
   the ruling. A resume is not this set's: the wrapper and the driver both refuse a copy that holds the store or an
   output.
7. The restart test first, then the probe, then the line (section 3).
8. The volume: the floor, and n-build's estimate from the records against it (section 9).
9. The two blind outputs beside the records (the seat's answers on the false pauses, §4): the store addresses its
   files by name and lists no folder, so it takes the two extra names in its folder and no subfolder is needed; they
   are CKPT, `-diff` by the store's line, placed and committed with the records, and read by nothing until s's
   VERDICTS.
