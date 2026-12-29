# THE CAMPAIGN SITTING'S REQUEST v2, SITTING 3 (PROPOSAL-s v0.2 step 11; LOCK-s v1.1 section 8)

The pod session to the coordinating session, PI date 2026-12-29, for the seat's read with launch set v3 before the
start (the seat's raw of that date, section 7, item 9), in the form of sitting 2's request. Nothing here runs: the
start is the PI's own word, typed in the pod session, the hourly price first. Its values come from the lock's commit,
the launch set's fill there, my re-fit at that commit and, for the four numbers, the PI's word of 2026-12-29. No clock
time, address, port or money figure. Ids in full where a call takes them, elsewhere first 8 … last 4, cut by tool.
v1 (`11672bb0…bd30`) stayed in scratch: v2 dates one figure, section 9's free space, and changes nothing else.

Anchors. COMMIT is LOCK-s v1.1's own commit, `035726d0aaf65c52c2afb0e1da12758b7d901a48`, the one the box runs and the
set was filled at (the note, section 2); `035726d` its first seven hex. L:N is `LOCK-s.md` there, as the seat set it
(`d741bba2…3759`, 2,619 lines). a29 is the seat's raw of 2026-12-29 (`0b473666…9aaa`) and p29 the PI's routing of it
(`f866aeeb…04bf`), both committed with the lock; a21 is the seat's raw of 2026-12-21 (`c68aca90…a698`); req2 is
sitting 2's request (`2026-12-20_s-step11-sitting_request-v1.md`, `546a2128…2f3a`). "The note" is launch set v3's
`chain_note_v3.md`; "v2's note" launch set v2's (`e4d9c1a6…d7dc`). Sitting 2 was s's start 2 of this pod; it ended at
v1.0's first fidelity tile (close `7311dbc`). G-FID-s's sitting was start 3 (close `86779db`).

## 0. The short form

- **What it asks for:** start 4 of pod emw1e4embiwe9b for the campaign's sitting 3, from read 1, on a fresh store, in
  a new copy at `035726d`, under LOCK-s v1.1, after the restart test; then the stop, once the close's commit has
  landed. v1.0's arrays, copy and store and G-FID-s's copy stay on the volume, untouched.
- **The price** comes in the question itself, typed to the PI in the pod session (section 1).
- **The four numbers** are set, by the PI's word (p29, item 4): one wait of 122,400 s (34 h), sitting 1's form when it
  passes, 120 s for the abort, and a rental of 38 h with its clause (section 2). My filled calls hold them.
- **The time:** about 20 h from the start to the stop; for a run that reaches the cap, 31.0 h to 32.3 h from the
  launch to its end (a29, section 3, Q2).
- **Both sets** are filled at COMMIT and frozen (section 5): launch set v3, its `SHA256SUMS` `3280e253…bc92`; my kit
  s11 v3, sealed at `3c8702fa…5712`, its 566 cases passed on the filled scripts and the real set.
- **For the seat** (section 5c): eight points of my kit that are new since sitting 2, each to strike or let stand.

## 1. The hourly price

- One catalog read on the coordinating session's word, in sitting 2's form (req2, section 1). The figure goes to the
  PI first in the question, and into no committed text.
- It is read again just before the start call: a figure other than the one the PI was given ends the start.
- It is the catalog's, not the pod's billed rate. The volume's storage is billed whether the pod runs or not, and is
  not in it.
- The question covers, in one: the start; its tries, one every 30 minutes for up to 24 hours if no GPU is free on this
  pod's host; and the stop of section 4. No other pod can stand in for this one: another box is G-FID-s again and a
  new lock version (L:462).

## 2. The four numbers, and what stands

The PI's word of 2026-12-29 ("Route as given", p29, item 4) takes the seat's default (a29, section 3, Q2):

| Number | Sitting 3's |
|---|---|
| `END_WAIT_BUDGET_S` | 122,400 s (34 h) from the launch, one wait |
| `ON_BUDGET_PASSED` | sitting 1's form, below |
| `ABORT_WAIT_S` | 120 s; a kill on a second word alone |
| `RENTAL_LENGTH` | 38 h from the start, with its clause |

- **Sitting 1's form when the wait passes:** the BUDGET PASSED line to the coordinating session at once, nothing
  touched on the box, then the PI's word (a new wait, or the abort).
- **The rental's clause:** if no end is in sight within it, a report and an ask.
- **The fifth number stands,** by the same word: message 5's auto-stop, which the lock takes over (L:470; section 4).
- **A reading of mine:** the one wait counts from the launch. If the app restarts on the laptop and the wait is lost,
  I arm it again for what is left of the budget, by the launch's recorded time, with no new word.
- **For the PI:** the laptop stays plugged in, its lid open and the app running, for the whole sitting. The chain on
  the box does not depend on it, but the wait, the close and the stop do.
- The date in the box's folder names is not the PI's: it is the PI-local date at the restart test's state call, and
  the filled call list is that day's (section 5b).

## 3. The wait, the rental and the cap

- The cap bounds the cap's measure (the reads' summed milliseconds), not wall time. At G-FID-s's pace the arms take
  16.7 h if the pace is even and up to 17.4 h if it sits outside the measure; a run that reaches the cap takes 31.0 h
  to 32.3 h from the launch (a29, section 3, Q2).
- G-FID-s's launch came about 16 minutes after its start (PID 1's elapsed 977 s at the last preflight, its chain
  record, line 49). So the wait ends about 34.3 h after the start, 3.7 h inside the rental. The close needs under an
  hour, and then its commit.
- A wait that passes stops nothing: the chain runs on, and what lapses is the laptop's sight of its end. This wait
  covers a run that reaches the cap; its one cost is that a hung stage is reported six hours later than under sitting
  2's numbers (a29).

## 4. Message 5 for sitting 3

- **The PI's words,** quoted in the grant (L:1154–1155): "Yes, auto-stop the pod after a clean copy-back. Put it on
  record".
- **Read as for sitting 2 and G-FID-s** (a21, section 4): the pod stops, with no further ask, once the close's commit
  has landed, and only after all of these:
  1. `chain.end` with exit 0, 3 or 5, and the campaign's END line;
  2. the 12 READ files, and the list of record's files (60 at COMPLETE), verified at both ends;
  3. the screen at 0, and the join's EQUAL;
  4. at COMPLETE or CAP, the 775 arrays verified at both ends (at a PAUSE they stay on the volume);
  5. the commit holds as many of the list of record's files as the list has lines.
- **"Landed":** the coordinating session's message gives the commit, its parent, its open paths, its raws, and point
  5's number by its own gate. My tool checks what is open and names no blind path. (req2 had my check read the placed
  files' blob ids; under WORKFLOW v2.0 section 3.2 that is the gate's alone.)
- **Anything else** holds the pod RUNNING and comes back as a block for the PI. A start, a terminate, an update and a
  clean-up each keep their own word.

## 5. Both sets

**a. n-build's launch set v3** (its version 4), filled at COMMIT by its one command and frozen, eight files:

| File | sha256 |
|---|---|
| `chain_s11_v3.sh`, the wrapper | `967184db3a5df1535a387aea211934574459bc8a48d86dde7d71c3757f8eebe0` |
| `chain_manifest_v3.txt` | `1747c2b2d2a09480a72e7b50a56159d06bff7501f01b76478bda52ab746c20c1` |
| `chain_hashes_v3.txt` | `fcf460c191b1770e353d1a82548509ea8077142eb971b8fc18a4450010717c7f` |
| `chain_cmd_v3.txt` | `ec054bd3c29835d425cb1ac573a515bae6d8a75ad07b66d98d83d037e33f0617` |
| `chain_files_v3.txt` | `101e2486b53797775090693a2aef942b745d35ec9528880f73c0d6c962ad3ebd` |
| `join_s11_v3.sh` | `b594068b1f6f458cc78a54399ddc9e43d587009e6ac3e2b1aab3896b2b4ca83a` |
| `place_s11_v3.sh` | `12375aab9d1cb522eb6e300f6e23524932c77eadc3ec8a496b6a49cd73cd98f3` |
| `chain_note_v3.md` | `c72f18fff26a178bd14f077b116619e5e4eb091627ffc5645ad48f675fcd7a70` |
| `SHA256SUMS`, over the eight | `3280e253e4b4e9f278c5290bf9fff990206e648dbd0ffbbe1bded20b673bbc92` |

**b. The pod session's sitting set,** every file the sitting's calls run or read on the laptop:
- **Kit s11 v3,** 40 files, sealed at `3c8702fa…5712`: nine scripts for the sitting (ship, sync, copy, probe,
  preflight, launch, end-wait, after-run, copy-back), their fill tool, four record templates, the call list, nine
  value tools, the tests and the seal tool. It is sitting 2's kit (`dd973f07…f314`) carried through G-FID-s's
  (`2bc32d77…988f`).
- **The toolkit:** eight of sitting 1's scripts for the restart test, unchanged; five as v3, which admit start 4;
  sitting 1's bundle and abort scripts, unchanged.
- **The sitting's table** `sitting_files_s11_v3.sha256` (39 lines, `685204b6…86cb`), checked line by line just
  before the start.
- **Filled at the hand-off, by tool:** the nine scripts at COMMIT and the set's sha256s (their own `SHA256SUMS`,
  `f61ec829…b015`); and the bundle from G-FID-s's commit to COMMIT (`65834c3f…c76a`, 2,751,529 bytes, eight commits; a
  transport, not a read).
- **The filled call list** holds the four numbers; none of them is fixed in the kit. Its seven date lines are the
  day's, and nothing else in it changes: `b51318d4…2523` for a restart test on 2026-12-29, `aecb847a…6ac8` on 12-30,
  `e18b5439…5f3a` on 12-31, `d6d6d03a…8e69` on 2027-01-01.

**c. New since sitting 2, for the seat to strike or let stand:**
1. **The arrays come in 25 parts of 31 files.** Sitting 2's form was one stream, and it never ran on real arrays.
   Every name comes whole from `captures_list.sha256`. A part that fails or is cut off is copied again once; a second
   failure of the same part ends the copy, the pod RUNNING. "Clean" stays one test over the whole, 775 of 775 on the
   laptop after the last part, whatever the parts said.
2. **The screen has a third count** beside flag 8's two (G-FID-s's sitting ran with it): `campaign.log`'s lines in
   none of the forms the driver and the runner print. A hit holds the file unopened, as flag 8's does: a block for the
   seat.
3. **The count of the pod's address and port** leaves out the numbers the campaign's own writers print (a read's
   launch index and milliseconds, a stage's seconds, the report's numbers), each by the whole form of its line; every
   other byte is counted. In sitting 2's form a sound campaign would have been held for every port from 10000 to
   28799, each of them some read's launch index.
4. **My probe** asks the wrapper's step 0 question on three open paths (a folder, a file, an absent name), not on the
   four closed ones: a29's Q1 covers the wrapper's lines and the coordinating session's one run of them.
5. **A dropped connection has one more attempt** of the same call, under a new name, in a form the call list declares
   beforehand. A call that makes something on the box first looks whether the earlier call's work stands or still
   runs. A second drop of the same call, and any refusal, STOP or count not 0, is a report, with nothing further run.
6. **The launch** writes its PID on the volume. If its answer is cut off, a read-only form of it gives that PID, or
   says that nothing was launched: the one answer after which the launch is made again.
7. **My fill tool** holds the set to COMMIT before the start: the manifest's files at the commit, and v1.1's part of
   the lock (its cap and four sha256s).
8. **The looks before the launch and after the run** (stage processes, GPU jobs, GPU memory) read each tool's own exit
   first: a look that fails is refused, never counted as none. For nvidia-smi's list of GPU jobs the exit 6 is an
   answer beside 0, a row counting as a job with either: its own list of exits does not say which one an idle GPU
   gives. The preflight prints the exit.

The stop rests on the copy-back's own records: the arrays are not hashed a second time before it.

**d. Tested** on the laptop, the box's steps on a stand-in box:
- **On the filled scripts and the real set, at COMMIT:** 18 static checks; 566 cases; the close end to end on files of
  the wrapper's own stand-in runs, at COMPLETE, CAP and PAUSE, then the set's placement of what it copied (60, 7 and 7
  files); and the box's git steps on a sparse clone of this repository, deleted after: the sync, the copy, the
  manifest 44 of 44, the probe and the preflight.
- **On the fill from version 2,** whose wrapper differs from this set's in three pins and whose join is the same: 580
  mutants, 579 killed and one named equivalent; 150 cases of a connection lost or a process killed in the middle of a
  call.
- **Two blind reviews** by subagents that had the kit and the rules and none of my conclusions: 20 findings, then 14.
  33 are fixed, each with its cases; one was shown to change nothing (a chain's PID has stayed below 10000, where no
  port lies).
- **Not yet met on the box:** the arrays' copy (point 1), every form for a second attempt (points 5 and 6), and the
  exits of point 8. They have run against stand-ins alone.

## 6. The order before the start

1. Done: LOCK-s v1.1's commit, `035726d`, with the coordinating session's one run of step 0's lines in its window,
   from the set's file: 4 of 4 as they require.
2. Done: n-build's set v3 filled there by its one command, then frozen. G-ANL-s again, in a commit of its own
   (`3d05f82`): PASS, 202 of 202 checks; its entry and artifact to the seat.
3. Done: the hand-off of the set to me, with the gate's word that the driver (`27b0c6a1…8da7`) and the runner
   (`89664f59…e663`) at COMMIT are the BUILD's. My own hash of the two there gives the same.
4. Done: my re-fit, on the laptop, model-free: the fill, every case again on the filled scripts and the real set, the
   rehearsals at COMMIT, the bundle and the filled call list (section 5, b and d).
5. Now: launch set v3 and this request to the seat, and the PI's routing of its read.
6. The price read, then the question to the PI in the pod session, the price first.
7. On the PI's word, typed there: the grant with the four numbers and message 5, and the start.

## 7. The calls, an outline (the filled call list, section 5b, has each)

- **The start:** the pods' states, the price again, one start call a try, the read-backs, the env file, the start's
  record.
- **The gate, the restart test** (v2's note, section 3): the host key, the container's state, the ids, (i) integrity
  and (ii) determinism, the identifier by byte identity, the copy-back and the restart record. Anything but (i) PASS
  and (ii) IDENTICAL starts nothing further: an incident.
- **The set-up:** the bundle to the box and into refs/bundles/s11-sync-v3; the copy `copy-s11-035726d`; the set's
  four box files; the probe; the preflight (every name of the launch absent, the disk's floors, the GPU idle).
- **The launch and the wait:** the set's one command line, under `setsid`; the end-wait on the PID alone, from the
  laptop; then the after-run (the PID gone, no stage process, no GPU job).
- **The close** (v2's note, section 13): the 12 READ files; the list of record's files into a new staging folder
  beside sitting 2's, by the list alone; the screen; the join; the report's copy (READ class, D2); at COMPLETE or CAP
  the arrays, after a check that the laptop has 14,000,000,000 bytes free; the chain's record.
- **The placement and the commit** are the coordinating session's, in its window, at once after the chain's record:
  the pod bills until that commit has landed. My raws for it: the READ files, the start's, the restart's and the
  chain's records, and the probe's.
- **The stop** of section 4, its read-backs until EXITED, and the stop record.
- **The abort,** between the launch and the after-run, on the PI's word alone: a TERM to the chain's group, then
  `ABORT_WAIT_S`; a kill on a second word alone.

## 8. Terms

1. Each call its own, in order. On the box nothing else; on Runpod the start's calls and the stop alone. A step's name
   is used once. But for section 5c's point 5, nothing is retried or worked around.
2. The pod's address and port stay in two files of my scratch, read by tool; they are in no message, record or
   committed file.
3. On the laptop: bash and the shell's tools, ssh, git; no interpreter and no model.
4. Blinding: the store's files move by their list alone. None is opened, and none is named in a command. The report is
   read after the join's EQUAL.
5. To the coordinating session, as they come: the start's and the restart's records; LAUNCH OK and the PID; the
   end-wait's line; the chain's record; the stop's record. Each file is screened by tool first.
6. A departure is one of WORKFLOW v2.0 section 4's four, declared in the record.

## 9. Predictions and durations

- **The gate:** PROBE OK, STATE OK, HOOK OK, PREFLIGHT OK; (i) exit 0 with its PASS line, 51 of 51 files over 5
  checkpoints; (ii) exit 0, the artifact IDENTICAL; the identifier `4ed3f2c70fe8afbf`.
- **The chain:** pre PASS, the self-test's last line `SELFTEST: ALL PASS (721 of 721)`; the campaign's exit 0,
  COMPLETE, at about 15,535,883 ms of the cap's 28,800,000 (L:485); the list 60 of 60, the captures 775 of 775, the
  copy clean; the chain's exit 0. A sound campaign pauses on the fidelity rule with chance 0.0004 to 0.0013 (L:261).
- **The close:** 12 of 12; 60 of 60 at both ends; the screen 0; the join EQUAL: COMPLETE; the report at its digest;
  775 of 775 at both ends (12.8 GB, about 14 minutes, L:1162–1163; the laptop had 384 GB free on 2026-12-29).
- **The time:** about 16 minutes to the launch, 16.7 h to 17.4 h of reads, the lists' hashing after them, 40 minutes
  of close, then the commit's window: about 20 h in all (a29).
