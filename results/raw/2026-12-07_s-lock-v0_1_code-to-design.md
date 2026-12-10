# LOCK-s v0.1: the draft for the seat's read (Code → design)

*n-build's raw, PI date 2026-12-07. It is for the seat's read, as the seat's answers of 2026-12-06 have it in their
routing block's item 4 (rd6:71; `results/raw/2026-12-06_s-ganl-pass-read-R-A-B-recounted_design-to-code_answers.md`,
sha256 `d0fb33bbc0a11d947e98241a0240e20a17578156151166d9bff10d8fab7f78f8`, committed at `87e8bcd`): "LOCK-s v0.1
drafted by Code for the seat's read, in LOCK-m-F3 v1.0's manner, carrying §3's list; the seat reads it before its
commit [go after 5a]". The PI wrote a line of the PI's own for its item 5 and "Route as given" for the rest (rt6).
The coordinating session's message of 2026-12-07 opened the draft once push #42 had put `87e8bcd` on origin (§2). The
draft, this block, the rider window's raw and the values-check raw are placed untracked under `results/raw/` before
they go to the PI, by the seat's rule (raw5:54: "a block is placed before it is given to the PI, whose word gates the
commit, not the placement"). Nothing is committed: Code STOPS here until the seat reads and the PI routes. Nothing is
pushed. Calendar dates only; the commit hash is the record. Short forms are the draft's (its §0 and §1).*

## 1. What landed since the seat's raw

Two commits, both on origin since push #42 (`d38c004..87e8bcd`, on the PI's "Push both", 2026-12-07):

| commit | session | what |
|---|---|---|
| `7d662bb` | n-build | 5a: the two join-class merge cases on commit R's `selftest.py`, the self-test 245 of 245, the render of record (`data/s/ids/`; ren) |
| `87e8bcd` | coordinating | its notes on the PI's routing of rd6, committing rd6 and rt6 unchanged, with the dated note on v0.2 §0.9 (6) (rd6's item 5), and the notes' values-check raw |

HEAD is `87e8bcd`, origin's main.

## 2. The go, and the rider window

- **The go.** The coordinating session's message of 2026-12-07, whole, verbatim:

  > Push #42 is done and my word for LOCK-s v0.1 is go: 5a's commit and my notes commit are on origin, d38c004..87e8bcd.
  >
  > - The PI's word: "Push both" (2026-12-07, the PI's whole message), the answer to my question whether to push 5a's commit 7d662bb and my notes commit 87e8bcd.
  > - Pre-push: commit4/prepush5.sh (d60a441e…549f, 55 lines) = prepush4 (4dadc70e…e5d5) with one change. For 5a's commit alone, gitleaks's findings are accepted when they are exactly the three read (data/s/ids/MANIFEST.json, line 1, generic-api-key, columns 1021/1114/1198, the secrets equal to n's three tokenizer sha256s in data/n/ids/MANIFEST.json at d38c004) and gl5's four lines are exactly as read; nothing else is accepted, and the notes commit's screen is fully clear. PREPUSH PASS, exit 0 (out fe15a4af…21db, 27 lines).
  > - `git push origin 87e8bcd5068756a032e1ffdd21b7a9f79cb3eb99:refs/heads/main` → d38c004..87e8bcd, exit 0. Origin's main = 87e8bcd by ls-remote; the tracking ref and HEAD are equal to it.
  >
  > LOCK-s v0.1, go. As the seat's raw has it (results/raw/2026-12-06_s-ganl-pass-read-R-A-B-recounted_design-to-code_answers.md, d0fb33bb…78f8, item 4): drafted by you for the seat's read, in LOCK-m-F3 v1.0's manner, carrying the raw's §3 list, with the PI's item-5 amendment of PROPOSAL-s v0.2 §0.9 (6) as my entry at 87e8bcd records it (the pod hold lifted; step 8 on my windows once LOCK-s v0.1 is committed). The seat reads the draft before its commit. Its commit, and any interpreter run on the laptop, go through a window request checked by me, as before. Nothing moves on the pod before LOCK-s v0.1's commit.

- **Why a window.** The seat's §3 binds "the fidelity keys `s-fid` and `s-fid|R`, their draws pinned" (rd6:45). The
  draws are the first 16 of `s-fid`'s permutation of 160 and the first 4 of `s-fid|R`'s permutation of 40, numpy
  streams under m's key function (plans.py:70–78; schema.py:600–604), which no shell form gives. The draft computes
  everything else without an interpreter, but for the lines it takes from the same print, each as the request
  declared it: `fid_equal`, the numpy version and the planned sizes (§3 below).
- **The request,** Code's message of 2026-12-07: one model-free Python call on `87e8bcd`, the second of the kit's
  three calls (check, rider, after), with the rider's eleven lines declared before the window, the two draws by their
  form only (`request_v1.md`, 102 lines, `78ac2873…dbbb`; whole as sent in the rider window's raw, its §4).
- **The grant,** the coordinating session's message of 2026-12-07: the window as request v1 has it, after its own
  read-only pre-check by tool (PRECHECK PASS), with one observation and no change asked: rider.py also imports
  `stream_known_answer` from `valence_core.m.keys` (its line 24), a module among the ten the request names, so the
  closure is as declared. The grant is verbatim in the rider window's raw (its §1), and the raw's §4 gives the
  account of the observation the grant asked for.
- **The calls,** each its own call and each once, on `87e8bcd`: check, CHECK PASS, exit 0; rider, exit 0 (stdout 11
  lines, stderr 0 B, 0 s elapsed); after, AFTER PASS, exit 0 (the repository as at check). The end notice: "rider
  window ended, exit 0". The coordinating session's close check after it, by tool and read-only: CLOSE CHECK PASS,
  the window closed, the run's folder by sha256 and content as below, the draws as printed, the kit unchanged and
  the repository as at check.
- **The run's folder, W/raw, whole,** as the request has it (its "THE OUTPUT'S USE"): check's print of HEAD, check's
  log, the rider's four captures (its stdout, its stderr, its exit and its elapsed seconds) and after's log, kept only
  on its PASS; masked, the mask changing nothing. `after.part`, the log before its copy, is equal to `after.txt` by
  `cmp` and not repeated.

`head.txt`, 1 line, 41 bytes, sha256 `d898b1c44263289f76367a49e37bee2e03d4d7003047a2ad665da5761f16bf77`:

```text
87e8bcd5068756a032e1ffdd21b7a9f79cb3eb99
```

`check.txt`, 4 lines, 335 bytes, sha256 `860b7d1411a610cb2e5499464d5f4b32da77533e3757f16ec550609a1ab81145`:

```text
PASS head: HEAD is the base 87e8bcd5068756a032e1ffdd21b7a9f79cb3eb99; no tracked change, nothing staged; 34 untracked paths
PASS inputs: the rider's ten modules and the pool's two files, each committed and clean at HEAD
PASS venv: its interpreter present; Python 3.12.9 (pyvenv.cfg); numpy 2.5.1 (its dist-info folder, one)
CHECK PASS
```

`rider_out.txt`, 11 lines, 487 bytes, sha256 `b0656e4af8eedef1639634413a63891c970f109120d4519ecf911d47f001f090`:

```text
numpy 2.5.1
known_answer []
fid_main [52, 5, 127, 8, 136, 14, 158, 125, 142, 77, 48, 82, 159, 131, 106, 26]
fid_R [16, 10, 7, 4]
fid_equal True
plans_load main 160 R 40
run_order_units 1920
run_order_sha256 ae70349b39e1e3735eb289005ae419c5583164ca8cbd7644ec777045b56ce8e7
planned per_arm {"A": 2880, "B": 2880, "C": 1440, "Cs": 1440, "D": 1440, "Ds": 1440, "P_A": 2880, "P_B": 2880, "R_A": 17280, "R_B": 17280}
planned total 51840 checks 2560 counted 49280 capture_rows 20160
RIDER PASS
```

`rider_err.txt`, empty: 0 lines, 0 bytes, sha256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

`rider_exit.txt`, 1 line, 7 bytes, sha256 `28d3b9e880a77975493dc7e359144c0295a4f694cfe0af4f928c22307bc5c320`:

```text
exit 0
```

`rider_elapsed.txt`, 1 line, 12 bytes, sha256 `544534c4f2f3d7fdcf632af0e73328a6b758953c0c52cca56b468356816dc784`:

```text
elapsed 0 s
```

`after.txt`, 5 lines, 354 bytes, sha256 `c1956ecece6661f062dbc4ea134a4ad54890a805a6f886ec796a1a3797bf5c06`:

```text
PASS rider: exit 0; stderr 0 B; stdout 11 lines, lines 1-2 and 5-11 byte-equal to the declared nine
PASS draws: line 3 sixteen distinct integers in 0..159, line 4 four distinct integers in 0..39 (JSON lists)
PASS tmp: the rider's TMPDIR empty
PASS repository: as at check (HEAD the base; no tracked change, nothing staged; 34 untracked paths)
AFTER PASS
```

- **What it settles.** K18's draws, `fid_main` (sixteen distinct integers in 0..159) and `fid_R` (four in 0..39),
  as the draft's §4 pins them; `fid_equal True`: `fid_sample()` equals `fid_sample_of_record()`. Lines 1–2 and 5–11
  are byte-equal to the nine the request declared (after's check). The run order's units, 1,920, and its sha256
  equal the shell derivation's (the generator asserts both). The planned total, 51,840, and the capture rows,
  20,160, are v2:64's figures (§2.6); the rest (2,880 in each of A, B, P_A and P_B, 1,440 in each of C, Cs, D and
  Ds, 17,280 in each of R_A and R_B; checks 2,560; counted 49,280) as the request predicted them and the
  coordinating session's pre-check re-derived them.
- **The raw:** `results/raw/2026-12-07_s-lock-v0_1_rider.md` (727 lines, 38,758 bytes). It quotes the grant
  and the three calls from the transcript, the run's folder whole, the kit whole, the request whole as sent and the
  stand-in tests (t2: 33 of 33 as expected), masked. Its sha256:
  `38551bdfe0e8827db01dff9308ae6fe4ddf497e938abe3c885bec9ca54122283`.

## 3. The draft

- **The file:** `results/raw/2026-12-07_s-lock-v0_1_draft-1.md` (1,282 lines, 106,229 bytes), byte-identical to the
  `LOCK-s.md` that the commit would place; sha256 `665c9a5fbeece64ce4c34ba0c0e2e6abaca6b91dce06e36fdbb394a18c9979fe`.
  It is Draft 1 in its own words, the first draft for the seat's read. L1 checked it before the rider window's fill
  (`7bbeb509…8880`, 1,234 lines; the reports' "draft 1"), L2 after the fill and L1's dispositions (`588987bf…699a`,
  1,275 lines; L2-A's "draft 2"), and L3 every change since (`fc60841f…0303`, 1,281 lines). Its changes after L3,
  Code's dispositions of L3 (the values-check raw's V5), are checked by none of them.
- **Where the lists sit.** The draft's §0 quotes v2:74 and the seat's §3 whole and maps them ("The map"):

  | the list's item | the draft |
  |---|---|
  | v2:74: the plans' hash (reserves included), the pool's and the drop list's | §2 |
  | v2:74: the direction's and the random directions' sha16s; the dose | §3 |
  | v2:74: every key | §4 |
  | v2:74: the arms and read sets; the tie rule | §5 |
  | v2:74: TAU and the identity bound (inherited) | §6 |
  | v2:74: the analyzer's hash; every bar (Λ's and Λ_AB's definitions) | §7 |
  | §3 Binds: `plans.jsonl` and `gpool.json`, with P5's runner rule and P6's three refusals | §2 |
  | §3 Binds: the fidelity keys, their draws pinned | §4 (K18) |
  | §3 Binds: the run order and `run_order_sha256` | §5 |
  | §3 Binds: the analyzer; the readings' standing | §7 |
  | §3 Binds: the identity's form with `cap_ms`, `weights_sha256` from step 8; the record and report forms | §8 |
  | §3 Binds: the package with 5a's two cases; the ids' manifest | §9 |
  | §3 Rules: K1's span | §5 |
  | §3 Rules: Q2's pause; Q3's check; Q5's tiles; D1's scope | §6 |
  | §3 Rules: the INC0 clauses; W1, GQ2, GQ3; the TAU/4 row | §7 |
  | §3 Rules: N2's lines and the re-run law; N4's two forms; the end states; a CAP final; the cap; COMPLETE with `cap.hit` | §8 |
  | §3 Rules: the import guard's and `take_answer`'s forms; the two join classes' cases | §9 |
  | §3 Rules: PI-2's four checks; capture arrays at capacity and the late-resume re-hash | §10 |
  | §3 Rules: the corrected anchors of the referent check's notes 1, 2 and 5 | §11 |
  | §3 Rules: the pod hold's status | §12 |
  | §3 The Clock | §13 |

  §14 carries block v4's K1–K18; §15 is the lock's line; §16 lists Code's readings and what v0.1's commit closes;
  §17 says how the stages cite the file; §18, what follows.
- **How it was made.** A generator in Code's scratch (`gen.sh`, with a template and three spec files; bash, awk,
  sed, `jq`, git and the shell's other text tools; no interpreter but `shasum`) wrote every file's sha256, line
  count and last commit from the file's bytes at HEAD (each file tracked and clean there) and `git log`, HEAD's id
  typed and asserted; every blockquote but G-ANL-s's `basis` (a record field, by `jq`) outside the four blocks of
  lines set as quotations, and five inline quotations, each found once in its source's line range, the anchor beside
  it being where the tool found it (the other inline quotations typed); every block of lines, from the file's bytes;
  gvec's, G-POOL's and G-ANL-s's fields, by `jq`, each equal to its pin in the code where one exists (the tuple
  count, to the analyzer's literal), and G-ANL-s's check counts equal to the analyzer's `EXPECTED_CHECKS`; n's `TAU`
  and `RHO`, from their lines; the package's digest in m's form, by a shell derivation, equal to 5a's print; the run
  order's units and sha256, by a shell derivation, equal to the values the request declared and to the rider's
  print; 5a's manifest and the closure, each line equal to the file at HEAD; and K18's draws, `fid_equal`, the numpy
  version and the planned sizes, from the rider's stdout once the after-check passed. Its checks on the output: no
  template token left; no tab; no line over 118 characters outside fences, quotations, tables and link lines; no
  residual (local paths, the user name, session, tool and agent ids, email addresses); no double blank line outside
  fences; every fence closed; a final newline. A second run gives the same bytes (`cmp`, on the pre-fill draft, the
  filled draft L2 read, the draft L3 read and this one). Code typed the prose, with the other counts and constants
  it states inline, the dates (all but G-POOL's) and the map. The generator, its template, its specs and the two
  derivation scripts are whole in the values-check raw, as they generated this file.
- **The blind values-checks,** each a subagent with no interpreter but `shasum` and `jq`, each report whole in the
  values-check raw (`results/raw/2026-12-07_s-lock-v0_1_valuescheck.md`) with Code's dispositions of every finding:
  - L1-A, the generated values and the form, on the pre-fill draft: 38 items, 31 CONFIRMED, 7 IMPRECISE, 0 FAIL,
    0 NOT CHECKABLE; 9 observations.
  - L1-B, the typed claims, the carry list and Code's readings, on the same draft: 126 items, 109 CONFIRMED,
    12 IMPRECISE, 1 FAIL, 4 NOT CHECKABLE; 16 observations; no FAIL in the carry list. The FAIL, its item 45: the
    draft said the key function's known answer is asserted before any draw, and at a stage of record it is not
    (§6 below); corrected.
  - L2-A, the draft's changes since and Code's dispositions of L1, on the filled draft: 76 items, 65 CONFIRMED,
    7 IMPRECISE, 0 FAIL, 4 NOT CHECKABLE; 14 observations.
  - L2-B, this block (its L2 counts a HOLE then), its departures, the rider window's raw and the fill: 140 items,
    119 CONFIRMED, 6 IMPRECISE, 1 FAIL, 14 NOT CHECKABLE; 12 observations. The FAIL, its item 94: the rider raw's
    builder ran four times, not five (§5 below); corrected.
  - L3, every change since L2 in the draft, this block and the rider window's raw, with Code's dispositions of L2:
    112 items, 94 CONFIRMED, 8 IMPRECISE, 1 FAIL, 9 NOT CHECKABLE; 9 observations.
    The FAIL, its item 79: Code's dispositions of L2 abbreviated the rider raw's v2 sha256 with a wrong last four,
    typed by eye where the form is `cut`; corrected.

  Code's dispositions of L3, the changes they made and the values-check raw itself, built after the checks, are
  checked by none of them.

## 4. Questions for the seat

- **Q1.** The draft: adopt as drafted, or amend?
- **Q2.** Code's readings in the draft (its §16), none adjudicated, each strikable until v0.1's commit:
  - (a) G-TIME-s runs under a cap of its own, on its own records' summed `duration_ms`, named in the coordinating
    session's window for it on the PI's word, within the pod budget of 8 h (v2:33 (5)); the campaign's cap is
    v1.0's. The other reading, that the step-8 requirement binds the campaign alone, needs a code change at step 8
    (`PINNED_STAGES` or the assertion).
  - (b) The identity becomes `s-identity-v3` when `weights_sha256` enters it at step 8 (raw5:37; c1:25); the
    other reading keeps `s-identity-v2`, the form rd6:45 names; either name lands in the package alone. The seat's
    word decides the name.
  - (c) One lock line from v0.1 on, the whole-line form the analyzer asks of v1.0 (`LOCK_LINE`), with no route line
    (§15); PIN-n-26's form in n is two lines, the second n's route line.
  - (d) G-TIME-s runs under v0.1's committed sha256 as `lock_sha256`, as G-TIME-n ran under LOCK-n v0.1; G-VER
    (s)'s record carries it if step 8's build requires it, as n's G-VER record did; the campaign runs under v1.0's.
  - (e) Two assertions for the campaign command at step 8, beside N1's: its identity's `fid_sample` equal to §4's
    lists, and its `directions` equal to §3's 25 sha16s.
  - (f) n's clause kept in the code's text: `Monitors.evaluate`'s docstring (runner.py:159–160), in n's words; the
    module's docstring (runner.py:33–34) and a self-test case's label (selftest.py:721), in their own; no change.
- **Q3.** The commit's shape. Code reads LOCK-m-F3 v1.0's manner, under raw5:54's placement rule, as one commit
  after the seat's read and the PI's word, in a window the coordinating session checks: `LOCK-s.md` placed byte for
  byte from the draft the seat adopts; the draft, this block, the rider window's raw and the values-check raw, by
  path; the lock's entry at the Log's head, naming the lock's sha256; and n-build's two close lines, on commit B's
  entry (the G-ANL-s read) and commit R's (kit9's readings, N1 and N2), each naming rd6 by path and full sha256. The
  other reading is LOCK-m-F3's two commits (the raws, then the placed lock on the seat's word). An amendment makes a
  draft 2 under a new name, regenerated and checked before any commit.

## 5. Departures, disclosed (since 5a's report)

- **Declared in the request** (its lines 92–101, whole in the rider window's raw, §4): git forms outside item 1 in
  the kit's check and after, and in the stand-in tests' runs of them; the venv probed by builtins; a `grep -c` over
  the s raws by a glob, a `grep -n` over three named s raws and a name-filtered `ls` of `results/raw`; the first
  `run_order.sh` removing its temporary file by a variable path, in scratch. Of the kit's git forms, `git rev-parse
  HEAD` (run.sh lines 41 and 65), outside item 1's `git rev-parse <rev>:<path>`, the request names only as "5a's
  kit's forms" (5a's `run.sh` ran the same form); for the seat.
- **The request's line 102, corrected.** "My calls from record 32572 and push #42's relay stay owed in my next
  entry, as my notes say; the sweep stays held." puts the coordinating session's account in Code's voice. The calls
  from record 32572 on, and the held sweep, are the coordinating session's (its entry at `87e8bcd`, R:226–228: "Its
  calls from record 32572 on … go to its next notes entry"; the held sweep, R:150 and R:229–230). Push #42 came
  after that entry, so the repository does not place its relay; the go (§2) is the coordinating session's account
  of the push. Code's own since 5a's report are this section's.
- **Since the request,** by Code's own sweep of its transcript from the record after the request's to the sweep's own
  call (502 tool calls), by class; not checked blind. The calls after the sweep go to Code's next entry's account.
  - **git forms outside item 1:** `git status --porcelain --untracked-files=no`, once by hand and inside each of the
    generator's first six runs (from its seventh, the bare form filtered in the shell); `git log --format='%h %ad'
    --date=short -- <path>` over v2, `n/schema.py` and `n/primitive.py`, author dates where item 1 names ids,
    subjects or commit times.
  - **Seven bare `cd`s in the main shell:** four into the draft's scratch folder (`sed -i` edits of `quotes.spec`, of
    `blocks.spec` and of a comment line in `gen.sh`; an `od -c` of a spec line; two `printf`s appending to
    `blocks.spec` and `quotes.spec`), and three into the repository's root: one before a `wc` and a `grep` on
    absolute paths, and two at the head of commands reading this block's cited lines of LOCK-n.md, v0.2 and
    RESULTS.md. The transcript records those two commands without their `cd` (the session's working
    directory), so the sweep does not see them; Code declares them because it typed them, and a `cd` the transcript
    dropped elsewhere would escape the sweep the same way.
  - **The memory folder reached twice by Bash,** where the form is the file tools alone: listed once by `ls`, piped
    to `grep` for three names; and one memory file's lines counted by `wc -l`, by its path; no marker word in any
    argv.
  - **The app's tasks folder, read twice by Bash:** a values-checker's output file while it ran, its lines and bytes
    counted and the last 12 lines of its last 1,500 bytes printed (non-printing bytes replaced), then its lines
    counted again; rd6:58 counted that folder among commit B's departures.
  - **The session-notes folder listed once** by `ls`, names only: the app's shared notes folder for this group of
    sessions, under the home folder's Library, outside the repository and scratch.
  - **Code's own transcript, read** in 34 commands and in the runs of three of its scripts (the sweep, 3 runs; the
    rider raw's builder, 4; the reports' extractor, 2): `wc`, `grep -n` on a record's words, `sed -n` of named lines,
    `tail`, `awk`, `seq` and `jq`, five times over the whole tail from the request on with no prefilter. Extracts
    written unmasked into scratch: the request as sent, the go message whole, a tool id, the grant whole and, once,
    transcript line numbers (`.touch_lines.txt`); and, by the rider raw's builder and the reports' extractor, the
    records and outputs the builder quotes and the reports' two hand-back forms.
  - **Prints in tool output:** the user's name in 197 outputs, 193 of them in a local path of the repository, the
    scratch, the transcript or the memory folder: 137 the file tools' own results (135 naming a scratch path, 2 a
    memory file's), the rest file reads, listings, the shell's messages (`cmp`, `wc`, `diff`, `ls`, errors), script
    lines printed by `grep` and commands printed back; 12 of the 197 name the transcript's or the memory folder's
    path, and 4 print the name outside those four places. Also tool ids, the coordinating session's id and
    prefixes of record uuids.
  - **One `find` unpruned,** in scratch, names only (`find <scratch>/lock -maxdepth 3 -name 'frozen*' -print`), where
    the form is pruned even over the scratch.
  - **Otherwise:** no interpreter, and neither a guard word nor an interpreter's name in any command's text; no `rm`;
    nothing written, staged or committed in the repository. The values-checkers' own are in their reports (the
    values-check raw).

## 6. Not questions

- **The pod hold** is lifted by the PI's amendment of v0.2 §0.9 (6) (the draft's §12): nothing moves on the pod
  before v0.1's commit; from it, step 8 runs on the coordinating session's windows.
- **The HOLEs that stay** are step 8's: `weights_sha256`, `backend_identifier` and `pod_id`, the box's pins, with
  which the box's commands are built, and `cap_ms`, the PI's cap, which the campaign's command takes from v1.0's
  lock (the draft's §8).
- **What v0.1's commit closes** is the draft's §16 list.
- **The box's commands** (the draft's §8 and §18): built at step 8 with the box's pins (`weights_sha256`,
  `backend_identifier`, `pod_id`), the campaign's taking its cap from v1.0's lock (c1:19). Code places the builds
  after the characterization and before PI-2's box half, whose decode-only trial may run through `gver` (L2-A's
  observation 11); the sources put the builds at step 8, not where within it.
- **The draws are the package's own** (the draft's §17): the lock pins them, and a stage checks its identity against
  the package (the draws at a stage of record), reading neither from the lock.
- **The known answer's order** (L1-B's item 45 and observation 5): at a stage of record `check_identity` draws K18's
  sample (runner.py:231; records.py:108) before the runner asserts the key function's known answer
  (runner.py:232–234), though `fid_sample_of_record` leaves that answer to its caller (schema.py:601). The draft now
  says so (its §4). Code's reading: both run before any read, and a changed stream fails one or the other, so no
  check is lost; nothing asked.
- **One time of day stands in the draft,** inside its §13's quotation of v2:125, v0.2's own definition of D_s, kept
  verbatim (L1-A's item 35 and observation 4): a scan of the committed lock for clock times will match it there. The
  convention against clock times binds Code's own text, which holds none.

## 7. After the seat's answer, as Code reads the order

On the PI's routing, the commit window (Q3). Then, on the coordinating session's windows (the draft's §18): the
respawn and its integrity check; a `BACKEND — characterization` if the box is new; the box's commands (`gver`,
`gtime`, `campaign`) built with the box's pins, the campaign's with N1's assertion and C-1 (c)'s case (and (e)'s two
assertions if the seat takes them), its cap from the lock; PI-2's box half; G-TIME-s and the PI's cap; G-VER (s);
then LOCK-s v1.0 by D_s, 2026-12-31.
