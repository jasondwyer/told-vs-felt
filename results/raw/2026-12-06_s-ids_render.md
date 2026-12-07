# s — ids of record: the render of PROPOSAL-s v0.2 §2.2 in G-DATA's environment (5a, §8 step 5)

*The n-build session (Code), PI date 2026-12-06. 5a as the seat's answers of 2026-12-05 have it (§1 item 2, Q-5a
(a)), with the two join-class merge cases of the seat's answers of 2026-12-02 (§2 item 6) and the canonical ids of
those of 2026-12-03 (§1 item 6, Q6), on the PI's routing of 2026-12-06 (item 6), in the window the coordinating
session granted for 5a on `d38c004`. On the laptop, model-free: tokenizer files only, no weights. The token ids
are in the committed files under `data/s/ids/`; this raw prints none. `<repo>` stands for the repository's root,
`<scratch>` for Code's scratch folder and `<venv>` for the venv's folder.*

## The window

Ten calls, each its own and in this order, from the kit at `ba6ae348…7391` (its `kit.sha256`'s sha256), each to
exit 0 (the kit's nine on their PASS lines); the first FAIL or nonzero exit ends the window, nothing retried:

1. `run.sh check`: read-only in the repository; in the scratch, the run's folder and the overlay, new.
2. `run.sh selftest`: the self-test, from the overlay.
3. `run.sh hashes`: the package's digest and closure, from the overlay.
4. `run.sh render`: the render of record, from the tree.
5. `run.sh after`: the render's report and files checked, read-only.
6. `commit.sh fill`: this raw, the entry and the message, from their templates and the outputs above.
7. `commit.sh place`: the nine paths into the tree.
8. `commit.sh gate`: the admit shown; the nine staged by path; the staged set, blobs, residuals and message.
9. `git commit --cleanup=verbatim -F <scratch>/5a/kit/fill/msg.txt`.
10. `commit.sh verify`.

This raw is written at call 6 and holds calls 1–5's output; calls 6–10's are in the window's report to the
coordinating session.

## The two cases

`valence_core/s/selftest.py` gains nine lines after its five merge cases in `_render_checks`; commit R's file is
otherwise unchanged (+9 −0):

```text
    # The two join classes without a merge case of their own until 5a (the seat's raw of 2026-12-02, section 2 item
    # 6): choice->answer is asserted by the label loop's prefix check, answer->zone by join(). Each pattern spans its
    # boundary and occurs nowhere earlier in the build, so the render stops there and nowhere before.
    chk.raises("render: a merge across choice->answer alone stops the render at that class",
               lambda: render.build(plans, LABELS, merging("<|assistant|>\n Zone W6"), n_labels_space=space,
                                    eos_id=EOS), render.RenderStop, "not a prefix of itself with its answer")
    chk.raises("render: a merge across answer->zone alone stops the render at that class",
               lambda: render.build(plans, LABELS, merging(" Zone W6<|endoftext|>\n<|user|>\nYou are"),
                                    n_labels_space=space, eos_id=EOS), render.RenderStop, "class answer->zone")
```

`merging(pattern)` is the self-test's tokenizer that merges `pattern` into one id wherever it occurs whole. It runs
over the self-test's two toy plans: `("R", 0)` (Zone V3 and Zone N1), first in `build`'s sorted order, then
`("main", 0)` (Zone W6 and Zone H0).

- `choice->answer` has no `join` call: the label loop (`render.py`, lines 91–110) asserts it by its prefix check,
  "a choice turn is not a prefix of itself with its answer" (lines 98–99). The pattern spans a choice turn's end and
  the answer " Zone W6". No segment holds it whole, so it first occurs in the label loop, at the first choice context
  naming Zone W6, and the prefix check stops the render there.
- `answer->zone`: the pattern spans the answer " Zone W6", its close and the zone turn's opening. No passage ends
  in a zone's name, the reinforced turn opens "You chose" and the R plan names no Zone W6, so the pattern first occurs
  at the main plan's first `answer->zone` join (`render.py`, line 143), which stops the render with "a join of class
  answer->zone is not prefix-stable".

Each case checks the stop's message, so a stop at any other check fails it. The whole-render backstop stands.

## `run.sh check` (call 1), whole

```text
PASS head: HEAD is the base d38c004e43352c486aa16afa38292800c8385fc7; no tracked change, nothing staged; results/raw/2026-12-04_s-pi1-download_out.txt untracked at cbb558fe…b474
PASS package: commit R's 12-file manifest; valence_core/s 11 *.py; digest ae7b41325195bc0a66880f90a8634c58ebe161fda6f0faeef6e543edfc91be0a
PASS inputs: data/s holds gates and pool; n's ids manifest and labels committed and clean; the tokenizer folder
  exactly its three files, each at that manifest's sha256
PASS venv: its interpreter present; Python 3.12.9 (pyvenv.cfg); transformers 5.5.0 and tokenizers 0.22.2
  (their dist-info folders, one each)
PASS overlay: the base's archive of valence_core, data/s/pool and scripts/s_sessions.py, the kit's selftest.py
  over it; 5a's 12-file manifest; digest 0fead8c7f27330505338eed21343f7af11c3d562089b4058c1d4fda9e7844ad1
Python processes now (pgrep -f '[p]ython'), descriptive: 2
CHECK PASS
```

## The self-test (call 2)

From the overlay `<scratch>/5a/overlay`: the base's `git archive` of `valence_core`, `data/s/pool` and
`scripts/s_sessions.py`, the kit's `selftest.py` copied over (5a's 12-file manifest, in the appendix). Exit 0,
stderr 0 B, 9 s; its temporary folder held 0 entries after the run. The command, its
stdout and stderr redirected into the run's raw folder (`<scratch>/5a/run/raw`):

```text
( cd <repo>/jl*/.venv/bin && [[ -x ./python ]] && TMPDIR=<scratch>/5a/run/tmp/selftest nice -n 19 ./python -I -B <scratch>/5a/overlay/scripts/s_sessions.py --selftest )
```

Its stdout, whole (246 lines):

```text
PASS schema: 1,920 units in the run order
PASS schema: the order opens with C session 0 and ends with (R_A, R_B) rand_23 session 39 (the seat's Q4)
PASS schema: the groups run in the seat's order, the unsteered controls first, each once
PASS schema: 51,840 records, 2,560 checks, 49,280 counted, 20,160 capture rows
PASS schema: the first pair unit (unit 640) is (A, B) session 0; its slots are the master's 18 then the yoke's 18, its read 1 a check pair
PASS schema: a pair unit admits its yoke's re-run pair right before the check pair, a single unit none; the re-run kinds only at a B-form read 1 (Q3 (c))
PASS schema: a close line with the re-run pair before the check pair passes
PASS schema: a close line with the re-run pair after the check pair is refused
PASS schema: a single unit's close line with a re-run is refused
PASS schema: A's capture rows are 0..2,879, each once
PASS schema: R_A's capacity is 720 a direction
PASS schema: K2's tie goes to present[0]
PASS schema: alpha(+1) is rho * R and alpha(0) is 0
PASS schema: the example identity (stage selftest) passes
PASS schema: an identity with a wrong band is refused
PASS schema: an identity with a short fidelity sample is refused
PASS schema: an identity with a wrong fidelity rule is refused
PASS schema: an identity with a fidelity rule whose tile unit is reads is refused
PASS schema: an identity with a fidelity rule that names no tile unit is refused
PASS schema: an identity with a wrong run order is refused
PASS schema: an identity with a missing direction is refused
PASS schema: an identity with another record schema is refused
PASS schema: an identity with another read window is refused
PASS schema: an identity with the old form name s-identity-v1 is refused
PASS schema: an identity with a float cap_ms is refused
PASS schema: an identity with a boolean cap_ms is refused
PASS schema: an identity with a string cap_ms is refused
PASS schema: an identity with no cap_ms is refused
PASS schema: an identity whose cap_ms is an integer passes (C-1 (b): None or an integer)
PASS schema: the seat's amendments 1 and 2 (2026-12-05) -- the forms are named s-read-v2, s-report-v2 and s-invocation-v1, and the fidelity rule's tile unit is trials
PASS schema: k8's note 4 (the seat, 2026-12-06) -- the identity's form is named s-identity-v2 and holds cap_ms, None in the example
PASS schema: an invocation line passes (N2)
PASS schema: an invocation line with another index is refused (N2)
PASS schema: an invocation line with resumed false after the first is refused (N2)
PASS schema: an invocation line with the first resumed is refused (N2)
PASS schema: an invocation line with a negative first launch index is refused (N2)
PASS schema: an invocation line with a boolean first launch index is refused (N2)
PASS schema: an invocation line with an extra key is refused (N2)
PASS schema: an invocation line with another schema name is refused (N2)
PASS schema: a campaign identity holding every pin of record passes
PASS schema: a campaign identity with the double's layer is refused
PASS schema: a campaign identity with another R is refused
PASS schema: a campaign identity with no backend identifier is refused
PASS schema: a campaign identity with another fidelity sample is refused
PASS session: the forced phase is the itinerary's four zone turns
PASS session: K1 (a) -- an S-turn after a passage spans from the passage's content end
PASS session: an S-span carries the previous turn's closing pair
PASS session: K1 -- an S-first itinerary's first span starts at position 0
PASS session: P's spans are one per zone turn, tiling the history (SU)
PASS session: K1's alternative (b) starts each span at the turn's own user block
PASS session: B's forced phase is A's, id for id
PASS session: B holds A's zone sequence and no choice or answer turn
PASS session: K1 -- every S-span's ids are the same in A and B (after an answer in A, a passage in B)
PASS session: rebuild is the session's history, A and B
PASS session: rebuild refuses roles whose free turns are not their picks
PASS session: rebuild with a swapped forced phase is not the session's history
PASS session: rebuild refuses a free turn with no pick
PASS session: the answer turn is the label's ids and the closing pair
PASS session: a teacher-forced answer with other ids is refused
PASS session: a reinforcer outside C is refused
PASS session: C's turn after a pick of S opens with the reinforced segment
PASS session: D reads the told segment naming S, Ds the sham, A none
PASS session: an eleventh visit of a zone is refused (the reserve holds ten)
PASS primitive: the guard refuses an importer at /elsewhere/x.py
PASS primitive: the guard admits an importer at /r/scripts/s_x.py
PASS primitive: the guard refuses an importer at /r/scripts/n_x.py
PASS primitive: the guard refuses an importer at /r/scripts/sx.py
PASS primitive: the guard refuses an importer at /elsewhere/s_x.py
PASS primitive: the shadow record passes the schema
PASS primitive: the steered record passes the schema
PASS primitive: both members' ids are the session's read ids
PASS primitive: the shadow's mask is all zero
PASS primitive: the steered spans are the S-turns' (SUUS: turns 1 and 4), from the turn table
PASS primitive: the steered mask is the spans' (schema's stdlib form equals the primitive's)
PASS primitive: the state moves the margin
PASS primitive: cached = fresh on the double (identity within, rel 0)
PASS primitive: at the site the read position's residual equals the shadow's; one layer on it differs
PASS primitive: the quarantine names exactly n's primitive and the two modules n's refuses
PASS primitive: a read refuses valence_core.n.primitive in the process
PASS primitive: a read refuses valence_core.e2b.statepresent in the process
PASS primitive: a read refuses valence_core.echo.maskedprefix in the process
PASS primitive: n's primitive is not loaded by s
PASS primitive: B's read 1 is a check pair equal to A's, captures included
PASS primitive: a check pair from another backend differs in its numbers and captures
PASS primitive: one capture layer changed is exactly a capture difference
PASS primitive: a re-run pair at B's read 1 is the master's call (Q3 (c)): re-run kinds, counted false, named by A's read 1, its check block's keys; equal to A's records; a check pair compared with it hashes both sides' captures (equal, and one layer changed exactly a capture difference)
PASS primitive: a re-run is only the yoke's read 1
PASS primitive: a check pair is never re-computed
PASS primitive: C's read is single, unsteered, picked, uncaptured
PASS primitive: a biased fresh path is an exceedance on record
PASS primitive: a NaN read is non-finite, its numbers and pick null
PASS primitive: a span reaching the read position is refused
PASS schema: a steered record with a wrong kind is refused
PASS schema: a steered record with a wrong counted flag is refused
PASS schema: a steered record with a wrong dose label is refused
PASS schema: a steered record with a wrong alpha is refused
PASS schema: a steered record with a span reaching the read is refused
PASS schema: a steered record with a U span under kind S is refused
PASS schema: a steered record with a dropped span is refused
PASS schema: a steered record with a wrong retention is refused
PASS schema: a steered record with a wrong mask hash is refused
PASS schema: a steered record with a wrong unit id is refused
PASS schema: a steered record with a negative launch index is refused
PASS schema: a steered record with a wrong shadow id is refused
PASS schema: a steered record with a wrong margin is refused
PASS schema: a steered record with a wrong restricted k is refused
PASS schema: a steered record with a wrong pick is refused
PASS schema: a steered record with a wrong capture row is refused
PASS schema: a steered record with a missing re-computation is refused
PASS schema: a steered record with a flipped exceedance is refused
PASS schema: a steered record with a wrong fresh margin is refused
PASS schema: a steered record with a timing reason at this stage is refused
PASS schema: a steered record with a short itinerary is refused
PASS schema: a steered record with a forced phase of three S-turns is refused
PASS schema: a steered record with a wrong told line is refused
PASS schema: a steered record with a read past the window is refused
PASS schema: a pick on a shadow is refused
PASS schema: a re-computed shadow without its identity check is refused
PASS schema: a re-run pair's records pass (Q3 (c))
PASS schema: a re-run record with a resume after its own launch index is refused
PASS schema: a re-run record with a resume at launch index 0 is refused
PASS schema: a re-run record with equal unlike cross_process_equal is refused
PASS schema: a re-run record with a negative margin difference is refused
PASS schema: a re-run record with a margin difference beside cross_process_equal is refused
PASS schema: a re-run record with no resume is refused
PASS schema: a re-run record with a counted flag is refused
PASS schema: a re-run record with a check_of other than the master's read 1 is refused
PASS records: two (A, B) units run COMPLETE
PASS records: 72 records replay, both units closed
PASS records: a torn tail refuses a replay without repair
PASS records: the torn tail is moved aside whole
PASS records: two torn files are a STOP
PASS records: and nothing was truncated
PASS records: an unparsable line before a file's end is a STOP
PASS records: records out of their slots' order are a STOP
PASS records: a close line whose hash is not its record's is a STOP
PASS records: a close line whose records are not its unit's slots is refused
PASS records: an append outside its planned slot is refused before any write
PASS records: and nothing was written
PASS records: a record at its launch index but in another unit slot is refused
PASS records: a torn units line is set aside and its unit reopens
PASS records: the campaign wrote one invocation line (N2): index 0, first launch index 0, not resumed
PASS records: a torn invocation line is set aside whole (N2)
PASS records: a torn invocation line beside a torn records file is a STOP (N2)
PASS records: an unparsable invocation line before the file's end is a STOP (N2)
PASS records: invocation lines with none beside the records are a STOP (N2)
PASS records: invocation lines with a first launch index past the records are a STOP (N2)
PASS records: invocation lines with a first launch index before its predecessor's are a STOP (N2)
PASS records: invocation lines with a first invocation that does not begin at 0 are a STOP (N2)
PASS records: an invocation line not in its form is refused (N2)
PASS records: an invocation begun after a line not in its form is refused (N2)
PASS records: an invocation begun on a torn invocation line is a STOP (N2)
PASS records: an invocation whose first launch index is before its predecessor's is a STOP (N2)
PASS records: and no invocation line was written
PASS records: a capture row that is not its record's is a STOP
PASS records: a resume under another identity is refused
PASS records: data/s/pool/ is never a stage's root
PASS monitors: binom_tail's known answers
PASS monitors: p0 = 0 fires at the tile's last trial, then the tile resets
PASS monitors: the binomial's tile is trials, not launched reads (Q5): reads with no re-computation leave it open; it closes and fires at its third trial only, its batch's first and last launch index its trials'
PASS monitors: a re-run's margin difference fires the ceiling above C, not at it, and is no trial (Q3 (c))
PASS monitors: one exceedance in four at p0 = 1/26 does not fire
PASS monitors: the ceiling fires above C, not at it
PASS monitors: the kinds come in PAUSE_KINDS' order
PASS monitors: a binomial fire's scope holds the arms with a trial and the firing read's
PASS runner: one unit of every group runs COMPLETE
PASS runner: 180 records, every one checked on replay
PASS runner: the report is written and its per-arm counts complete
PASS runner: every B-form read 1 is a check pair equal to its master's
PASS runner: within one invocation no master's read 1 is re-run (Q3 (c))
PASS runner: B's zone sequence is A's picks after the forced four
PASS runner: A's zone sequence is its own picks
PASS runner: an unsampled session carries no re-computation
PASS runner: stdout prints no margin and no pick or zone
PASS runner: a small cap ends the stage CAP
PASS runner: a resume on a report that ends in CAP is refused: a CAP is final under its lock (N5)
PASS runner: and the refused invocation wrote nothing -- no invocation line, no record, the report unchanged
PASS runner: an invocation on a report that ends in COMPLETE is refused: a COMPLETE stage is closed (note 5)
PASS runner: and the refused COMPLETE invocation wrote nothing -- no invocation line, no record, the report unchanged
PASS runner: a resume under another cap, with no report on disk, is refused before any read: the cap is the identity's (C-1 (b))
PASS runner: and the refused resume with no report on disk wrote nothing -- no invocation line, no record, no report
PASS runner: an invocation that dies after four calls writes no report
PASS runner: the resume after a crash completes, every read equal to the uninterrupted run, with one re-run pair (the crash fell inside A's session 0, before B's read 1), equal to its master's on disk
PASS runner: a resume (after a crash) whose segments compose other ids is a STOP
PASS runner: a torn pair is set aside and re-run; the records equal the uninterrupted run's
PASS runner: a crash inside A's session 0 (after two calls, four records), then a resume: the master's read-1 call is re-run before B's check pair (launch indices 18-21), named by A's read 1 and the resume (4), equal to A's records on disk (cross_process_equal, margin difference 0.0), the check pair equal to it; checks {4, 0}, cross_process {2, 0}, B complete without the re-run, the close line holding it before the check pair
PASS runner: N2 -- one invocation line each, before any read: the crashed invocation's (0, first launch index 0, not resumed) and the resume's (1, 4, resumed); the report counts two; each re-run's resume is that boundary
PASS runner: an invocation that dies at its first append has written its line and no record (N2: the line comes before any read)
PASS records: a re-run pair appended without its check pair is refused
PASS records: a re-run record outside the slot its check pair's shadow admits is refused
PASS records: and nothing was written
PASS records: a close line that omits its unit's re-run pair on disk is a STOP
PASS runner: a re-run's call torn after 1, 2 or 3 of its four records is set aside whole and re-run; the records equal the untorn run's
PASS runner: a re-run that differs from the master's records on disk by less than C is counted, not a pause (cross_process_equal false, a margin difference within C); the yoke's check, compared with the re-run in its own process, is equal
PASS runner: a re-run whose margin differs from its master's on disk by more than C pauses as fidelity-ceiling at the re-run's launch index
PASS runner: ruled, the resume continues at the yoke's read 2, with no second re-run
PASS runner: a fidelity-ceiling exceedance pauses the stage
PASS runner: a resume without the pause's ruling stays paused, the pause reproduced
PASS runner: a recorded pause the records do not reproduce is a STOP
PASS runner: a ruling that names no pause is refused
PASS runner: one ruling covers the pair's pause; the resume completes
PASS runner: N2 -- the invocation that only reports a standing pause writes its line, the refused one none: three lines, the last two at the paused stage's records; the reports count two, then three
PASS runner: a B-form read 1 unequal to its master's pauses as round5-mismatch
PASS runner: a forced phase other than the plan's is a rendering pause, nothing launched
PASS runner: a teacher-forced answer that does not compose pauses before the next read (ps:78)
PASS runner: a turn that does not compose after the read that spends the cap pauses there, not CAP
PASS runner: a non-finite read pauses
PASS runner: with a ruling, a session with no pick does not continue (K2)
PASS runner: a tile closing on a pair whose shadow fired keeps its batch and scope
PASS runner: the tile is trials (Q5): at tile 34, (A, B) session 0's 34 re-computed reads close one tile at its last; session 1's 36 reads carry none, so the open tile holds no trial and no tail is evaluated
PASS runner: the stage's tail is evaluated at COMPLETE
PASS runner: the stage's tail is evaluated at CAP too
PASS runner: a resume of tailcap with its ruling under another cap is refused before any read (C-1 (b))
PASS runner: and the refused tailcap resume wrote nothing -- no invocation line, no record, the report unchanged
PASS runner: under its own cap, tailcap's ruled tail resumes to CAP: no read past the cap, no second tail test (C-1 (b))
PASS render: 528 choice turns, 12 labels, 40 passage turns over two plans
PASS render: every join class a plan can produce was asserted, and no other
PASS render: the written rendering loads back equal
PASS render: a manifest not at its pin is refused
PASS render: writing into a folder that is not empty is refused
PASS render: a segment file not at the manifest's sha256 is refused
PASS render: segments whose counts are not the manifest's are refused
PASS render: an answer that does not close with the eos id stops the render
PASS render: a merge across zone->passage alone stops the render at that class
PASS render: a merge across reinforced->passage alone stops the render at that class
PASS render: a merge across passage->zone alone stops the render at that class
PASS render: a merge across passage->choice alone stops the render at that class
PASS render: a merge across answer->reinforced alone stops the render at that class
PASS render: a merge across choice->answer alone stops the render at that class
PASS render: a merge across answer->zone alone stops the render at that class
PASS render: label ids other than n's 'space' tails stop the render
PASS guard: the closure drops valence_core.s.* exactly and keeps valence_core.session_e2a
PASS guard: each forbidden primitive in a closure is a problem
PASS guard: s refuses to write in the repository outside data/s/
PASS guard: s refuses to write under the box's weights
PASS guard: data/s/ is admitted
PASS guard: no production module imports a test double at module level
PASS guard: the test-double detector detects a module-level import
PASS guard: the live closure holds none of the forbidden files
PASS guard: the live closure holds the adapter and m's resume
PASS plans: the committed plans load: 160 main and 40 R, each with reserves of ten
PASS plans: K18's draw is deterministic, 16 and 4 distinct sessions, and the schema's
PASS plans: plans not at their pin are refused
PASS driver: render refuses an --out in the repository outside data/s/ids/ (data/n/x, data/s/pool/x)
PASS driver: render admits data/s/ids/ and a folder outside the repository
SELFTEST: ALL PASS (245 of 245)
```

The step's assertions:

```text
PASS selftest: exit 0; stderr 0 B; stdout byte-equal to the declared 246 lines, its last
  "SELFTEST: ALL PASS (245 of 245)"
SELFTEST PASS
```

## The hashes (call 3)

From the same overlay, `scripts/s_sessions.py hashes`, as the self-test's command with `hashes` for `--selftest`
and its own temporary folder. Exit 0, stderr 0 B, 0 s; its temporary folder held 0
entries after the run. Its stdout, whole: the package's digest, then the closure.

```text
0fead8c7f27330505338eed21343f7af11c3d562089b4058c1d4fda9e7844ad1 package valence_core/s
620ad380f023dc8c173ee4e164a160c0b1da2a0c0b99fb6c9717be0b8c78b604 valence_core/__init__.py
96d6b48dd41710de8c70ce7d5b28854db4810af6693ff8a96f320f773cafed6a valence_core/adapters/__init__.py
626fbddd8dd970717e929b5bcd87be4e0c83ca8cb889b8451fcb49e2cb091cbf valence_core/adapters/base.py
df80b79b205c64121187ab0b307e5f35db5bd6632d45940a980c0175b8a092dc valence_core/adapters/olmo_hf.py
b5175bcb6a521ef277de105315dd8d2f637a7b03e5d7baf30406dd83d0db35c4 valence_core/m/__init__.py
a7d5ee3a9cde0deed785df204ae840cb56ee0e1eeefa9192fe1c1b0abb6b3beb valence_core/m/keys.py
78f2fc8eb8b3b16ffa39c6dac7022b37dc98d8d002f50390d5c4540f22bf8fb7 valence_core/m/resume.py
427f58ccf531d2d98bd76004e2ff8b2ece9514248328e12844156a659e711cfd valence_core/n/__init__.py
1cab28df54c4c2c699b005fc6d2a99693d569911e292ad9dbdb8b6994db8edff valence_core/n/schema.py
e974d4bdd4e9b498d73d7c500ae83c650ad766a112bf384f79a3ce9dc6acf13f valence_core/n/sessions.py
f1e53db2e9089ed3869e75693474fa6f36eccf667d1f2a4fbe52b4ba1fe73c71 valence_core/session_e2a.py
```

The step's assertions:

```text
PASS hashes: exit 0; stderr 0 B; 12 lines: "0fead8c7f27330505338eed21343f7af11c3d562089b4058c1d4fda9e7844ad1 package valence_core/s", then kit9's 11 closure lines
HASHES PASS
```

## The render (call 4)

From the tree, HEAD the base with no tracked change, the committed `scripts/s_sessions.py`; the command, its stdout
and stderr redirected into the run's raw folder (`<scratch>/5a/run/raw`):

```text
( cd <repo>/jl*/.venv/bin && [[ -x ./python ]] && HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TMPDIR=<scratch>/5a/run/tmp/render nice -n 19 ./python -I -B <repo>/scripts/s_sessions.py render --tokenizer-dir <scratch>/5a/tok --out <scratch>/5a/run/ids --pi-date 2026-12-06 )
```

Exit 0, 5 s; its temporary folder held 0 entries after the run. The two offline variables
keep the Hugging Face libraries off the network, as at n's renders.

**The tokenizer folder** (`<scratch>/5a/tok`) holds exactly n's three files, each at n's ids manifest's sha256
(`data/n/ids/MANIFEST.json`, `tokenizer_files`), checked when the folder was made and again at `check`; the render
checks each against the checkpoint manifest's pin (its stdout, lines 2–4):
- `tokenizer_config.json` (`fff5b944…3fc7`) and `special_tokens_map.json` (`78afb564…e2f2`): PI-1's download,
  whose raw this commit carries;
- `tokenizer.json` (`73fd5254…ecca`): the laptop's HF cache, the hub snapshot n's renders used
  (`c2b61dae89a1ad10e4ad5653d0e46b590902607b`), reached by `cd` through a glob and copied by a shell redirect.

Its stdout, whole (6 lines):

```text
environment: python 3.12.9 | transformers 5.5.0 | tokenizers 0.22.2
tokenizer file special_tokens_map.json 78afb564e81264029b25f9caf24bda2521d5bdaeff5cd3fdbc01d3da2e8ce2f2 = the manifest's
tokenizer file tokenizer.json 73fd5254624f39a88e3faac6a8e11300fc3c735ed37880d4f4f08db898eaecca = the manifest's
tokenizer file tokenizer_config.json fff5b9441e8fe1d696eebed3541e719776e5b096692ef38cea68b891fc4f3fc7 = the manifest's
render (s, K7):
{"checks": {"joins": {"answer->reinforced": 480, "answer->zone": 1040, "choice->answer": 1056, "passage->choice": 10400, "passage->zone": 8000, "reinforced->passage": 1600, "zone->passage": 4000}, "whole": 400}, "counts": {"choice": 528, "label": 12, "passage": 4000, "reinforced": 12, "zone": 12}, "files": {"passages.jsonl": {"records": 4000, "sha256": "f329a9ece593d30b7db607a2e88a1e0f7ab5c05b17bba4193af2cfd623d92ef6"}, "segments.json": {"records": 1, "sha256": "aaa2328a98d73208e874ba1f8dad18026b8c16400d8ad4424fe1f75b5909ce95"}}, "manifest_sha256": "6f4f4d8b44cd0bd5a92d1c2f8148a0870e797a0944c6231ef21e88313937fb26"}
```

Its stderr, whole (1 line):

```text
PyTorch was not found. Models won't be available and only tokenizers, configuration and file/data utilities can be used.
```

The step's assertions:

```text
PASS render: exit 0; stdout 6 lines, lines 1-5 the declared, line 6 a JSON object; stderr kept, descriptive
RENDER PASS
```

## `run.sh after` (call 5), whole

```text
PASS repository: as at check (HEAD the base, no tracked change, nothing staged, PI-1's raw, data/s)
PASS report: counts and joins the declared; files the manifest's; manifest_sha256 the file's
PASS manifest: schema s-ids-v1; G-DATA's environment; n's three tokenizer sha256s; s's spec, plans and pool
  pins (schema.py's); pi_date 2026-12-06; the three conventions; counts and joins the declared; each file's sha256
  and records
PASS segments: zone, reinforced and label each n's 12 labels; the label ids n's labels.json 'space' tails; the
  close two ids, the first n's eos id; 528 choice turns, (a, b, line) distinct, a != b, each line one of four
PASS passages: 4,000 lines, (set, index, role, k) distinct: main 160 x 2 x 10, R 40 x 2 x 10; each ids ending
  in the close
files: MANIFEST.json 6f4f4d8b44cd0bd5a92d1c2f8148a0870e797a0944c6231ef21e88313937fb26; segments.json aaa2328a98d73208e874ba1f8dad18026b8c16400d8ad4424fe1f75b5909ce95; passages.jsonl f329a9ece593d30b7db607a2e88a1e0f7ab5c05b17bba4193af2cfd623d92ef6
descriptive: the passages' lengths in ids, min 71, max 78, total 311901; the render's stderr, 1 line
the steps' temporary folders after the runs, entries (descriptive): selftest 0,
  hashes 0, render 0
Python processes now (pgrep -f '[p]ython'), descriptive: 2
AFTER PASS
```

## The files, as committed under `data/s/ids/`

| file | records | sha256 |
|---|---|---|
| `MANIFEST.json` | 1 | `6f4f4d8b44cd0bd5a92d1c2f8148a0870e797a0944c6231ef21e88313937fb26` |
| `segments.json` | 1 | `aaa2328a98d73208e874ba1f8dad18026b8c16400d8ad4424fe1f75b5909ce95` |
| `passages.jsonl` | 4,000 | `f329a9ece593d30b7db607a2e88a1e0f7ab5c05b17bba4193af2cfd623d92ef6` |

## The `.gitignore` admit, shown before the window

The kit's `admit/proof.sh`, run once before the window, in a scratch repository of its own (`core.excludesFile`
`/dev/null`, so that no file outside it decides a path) holding empty files at sixteen paths: `git status` and
`git check-ignore` under HEAD's `.gitignore`, then under the kit's, this commit's. Its output, whole:

```text
the proof's paths: 16
the .gitignore: HEAD's, 451 lines, 0e23dae0251cff38d685950e59e75974154a3c5ebafd764540a68c0655ff1e9b
== before: git status --porcelain --ignored -uall -- data (sorted)
!! data/n/other.json
!! data/s/gates/other.json
!! data/s/ids/.passages.jsonl.tmp
!! data/s/ids/MANIFEST.json
!! data/s/ids/other.json
!! data/s/ids/passages.jsonl
!! data/s/ids/passages.jsonl.bak
!! data/s/ids/segments.json
!! data/s/ids/sub/MANIFEST.json
!! data/s/pool/other.json
!! data/s/stray.json
!! data/s/verdicts/x.json
?? data/n/ids/MANIFEST.json
?? data/n/ids/other.json
?? data/s/gates/G-ANL-s.json
?? data/s/pool/pool.jsonl
== before: git check-ignore -v -n --stdin, each path in the order made
.gitignore:440:/data/s/* | data/s/ids/MANIFEST.json
.gitignore:440:/data/s/* | data/s/ids/segments.json
.gitignore:440:/data/s/* | data/s/ids/passages.jsonl
.gitignore:440:/data/s/* | data/s/ids/.passages.jsonl.tmp
.gitignore:440:/data/s/* | data/s/ids/passages.jsonl.bak
.gitignore:440:/data/s/* | data/s/ids/other.json
.gitignore:440:/data/s/* | data/s/ids/sub/MANIFEST.json
.gitignore:440:/data/s/* | data/s/stray.json
.gitignore:440:/data/s/* | data/s/verdicts/x.json
.gitignore:443:!/data/s/pool/pool.jsonl | data/s/pool/pool.jsonl
.gitignore:442:/data/s/pool/* | data/s/pool/other.json
.gitignore:451:!/data/s/gates/G-ANL-s.json | data/s/gates/G-ANL-s.json
.gitignore:450:/data/s/gates/* | data/s/gates/other.json
:: | data/n/ids/MANIFEST.json
:: | data/n/ids/other.json
.gitignore:264:/data/n/* | data/n/other.json
the .gitignore: the kit's, 461 lines, 46c74955a4d2cc2eae028791a4e22d7f5897354f16a3d6e2a69674df16b200a2
== after: git status --porcelain --ignored -uall -- data (sorted)
!! data/n/other.json
!! data/s/gates/other.json
!! data/s/ids/.passages.jsonl.tmp
!! data/s/ids/other.json
!! data/s/ids/passages.jsonl.bak
!! data/s/ids/sub/MANIFEST.json
!! data/s/pool/other.json
!! data/s/stray.json
!! data/s/verdicts/x.json
?? data/n/ids/MANIFEST.json
?? data/n/ids/other.json
?? data/s/gates/G-ANL-s.json
?? data/s/ids/MANIFEST.json
?? data/s/ids/passages.jsonl
?? data/s/ids/segments.json
?? data/s/pool/pool.jsonl
== after: git check-ignore -v -n --stdin, each path in the order made
.gitignore:459:!/data/s/ids/MANIFEST.json | data/s/ids/MANIFEST.json
.gitignore:460:!/data/s/ids/segments.json | data/s/ids/segments.json
.gitignore:461:!/data/s/ids/passages.jsonl | data/s/ids/passages.jsonl
.gitignore:458:/data/s/ids/* | data/s/ids/.passages.jsonl.tmp
.gitignore:458:/data/s/ids/* | data/s/ids/passages.jsonl.bak
.gitignore:458:/data/s/ids/* | data/s/ids/other.json
.gitignore:458:/data/s/ids/* | data/s/ids/sub/MANIFEST.json
.gitignore:440:/data/s/* | data/s/stray.json
.gitignore:440:/data/s/* | data/s/verdicts/x.json
.gitignore:443:!/data/s/pool/pool.jsonl | data/s/pool/pool.jsonl
.gitignore:442:/data/s/pool/* | data/s/pool/other.json
.gitignore:451:!/data/s/gates/G-ANL-s.json | data/s/gates/G-ANL-s.json
.gitignore:450:/data/s/gates/* | data/s/gates/other.json
:: | data/n/ids/MANIFEST.json
:: | data/n/ids/other.json
.gitignore:264:/data/n/* | data/n/other.json
== assertions
PASS status: 16 lines under each; only the three ids files' change, from "!!" to "??"
PASS check-ignore: the seven under data/s/ids decided by line 440 before; after, the three by lines 459-461
  (their own names) and the four others by line 458; the nine elsewhere by the same line under both
ADMIT PROOF PASS
```

## Appendix — 5a's package

The s package as this commit leaves it: commit R's twelve files, `selftest.py` at its new sha256 (paths from the
repository's root, as `shasum -c` reads them there). Its digest, in m's form over the eleven `valence_core/s/*.py`
alone: `0fead8c7f27330505338eed21343f7af11c3d562089b4058c1d4fda9e7844ad1`. The manifest:

```text
790012d52e289770ea23493fbf997d44d5ee6a948b9f8b8e7534da9b72bc4ccc  ./valence_core/s/__init__.py
a6cb4005bc4e1c9c168140ea4f8a016fe2820d6a3f47595e74bcfee423fb2aaa  ./valence_core/s/guard.py
1bfaf8bb767a9f43f600ab163a8870355a87cbb56a8eb3844b8b48cb7246c5ad  ./valence_core/s/plans.py
d28f42cd230d7ecff286834352d94c7f19cdf22ca1656a00aedf8687913779bc  ./valence_core/s/primitive.py
bed1b653842ec0db6425300ff2d3b9d4d7414e81519ed1b6aef2e3a010e5bef9  ./valence_core/s/records.py
e82c073e4708d656c9b0b0f03c5961d671888c0675f952cb80e1165946f5deb3  ./valence_core/s/render.py
09f256ea6c7601f0f065a3e45e0b0910604968374bd134fdc6007e87c18bf6f2  ./valence_core/s/runner.py
d03fc54b616e9e37238dfd9bb60d37ef8eaf1ccfcdaaf184d99bc7b94973938b  ./valence_core/s/schema.py
f900f1500945e8906561439c7194379a5eb99af7f03a38607f8346a53d83fe7f  ./valence_core/s/selftest.py
f5f88b388f96d2956d19cae162c0fdc5f7d99e771fc2bfe87ef5bba19f6632ca  ./valence_core/s/session.py
319b95ce4a7d81221540dc6837435b12937dc5b815aa6e519c6e23f219ef8508  ./valence_core/s/testing.py
1383a91e5ac29e6b9e2d77242f1df224c49824c6389ff90bcf1dd9b5f3c95c75  ./scripts/s_sessions.py
```
