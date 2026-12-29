# The campaign's chain, launch set v3: the note (n-build, drafted PI date 2026-12-28; version 4, 2026-12-29)

The set for sitting 3: PROPOSAL-s v0.2 section 8, step 11, under LOCK-s v1.1, on the characterized box. Drafted in
scratch on the coordinating session's message of 2026-12-28, item C ("draft launch set v3 in scratch (your plan's
section 7)"); version 2 on its later message of the same day (G-FID-s's readable report in the manifest, its
folder kept in the copy, the line citations closed); version 3 on its message of 2026-12-29, after the seat's read
of LOCK-s v1.1's draft 3 (`results/raw/2026-12-29_s-lock-v1_1-draft-3-read_design-to-code_answers.md`
`0b473666…9aaa`, "the seat's raw"): the draft stands, and v1.1 is `d741bba2…3759`, 2,619 lines, 223,934 bytes.
Version 3 fixed the four faults the pod session found in version 2's note (section 6 and the citations below),
filled every pin that does not derive from the lock's commit, and left that commit, and what derives from it, to
one command (section 2). Version 4, on the coordinating session's next message of 2026-12-29 ("the version-4
message"), fixes the two faults the pod session found in the placement, sends the command to the box in section
1's table, quotes none of sitting 3's numbers, and has the one command write this note, the cover block and
`SHA256SUMS` too (section 0). It is sitting 2's set v2 (`2026-12-20_s-s11-set-v2_*`; its note `chain_note_v2.md`
`e4d9c1a6…d7dc`, "v2's note") in its v3 form with its own names. Everything v2's note says holds for v3 with v3's
names unless a section below changes it. Every choice here is n-build's word unless a ruling is cited, each
strikable by the seat. This note's source, `chain_note_v3.src.md`, holds five placeholders where this note holds
the lock's commit, its first seven hex, the manifest's sha256, the manifest's `RESULTS.md` line and the PI's date;
the one command fills them (section 2) and refuses a note with a placeholder left. It filled this note at the
lock's commit, `035726d`, on 2026-12-29 (the PI's date). Nothing here runs on a model, the pod or the volume, and
nothing is committed or placed before the PI's word.

Citations: "the plan" is Code's plan of 2026-12-28 (`plan_v11_v1.md` `0f880461…7388`); "the go message" is the
coordinating session's of 2026-12-28 with its five dispositions; "the package" is LOCK-s v1.1's package version 4,
committed as the BUILD (`a1a2186`), its s package `4c9baf41…e6a4`, its raws under
`results/raw/2026-12-28_s-v1_1-package_*`; `:N` alone is `scripts/s_sessions.py` at `5fe8627`, the BUILD's driver
(`27b0c6a1…8da7`), every citation taken again there and holding (version 2 cited package v3's driver,
`7306e74f…8b7e`: the pod session's fourth finding); "section N" without a name is this note's.

## 0. What changed from version 3, and why (the version-4 message's items in brackets)

- The placement takes the staging folder from `S3_STAGE`, never from an argument: no argv names the folder [1a].
- It holds no default for the folder and no name of it, since the script is committed as a raw [1a].
- It prints no path and no store file's name: a file goes by its line in the list, the tools' errors silenced [1b].
- A second run finishes a cut one: a target at the list's sha256 counts as placed, one at other bytes is refused [1c].
- Each copy goes to a temporary beside its target, is hashed, then moved: no cut copy bears a target's name [1c].
- It refuses a staging folder that is not its own physical path (a link in it, a trailing slash, `.`) [n-build].
- It refuses a target in the index: the commit follows the placement, and a staged target would ride along [n-build].
- It refuses a list sha256 off its form: version 3 took an empty one for a list that is a link [n-build].
- Its tests: 70 cases, a run cut after 12 files and run again among them, 88 mutants, the whole script again [1d].
- Section 1's table: `chain_cmd_v3.txt` goes to the box; the pod session's kit ships it and launches it there [2a].
- Section 6 quotes no end-wait and no rental: sitting 3's four numbers are in the pod session's request [2b].
- The one command also writes this note, the cover block and `SHA256SUMS`, and prints the eight sha256s [3].
- It takes the PI's date as an argument, since the word may come on another day [3].
- It refuses a note or a block with a placeholder left: the documents it hands on hold no blank [3].
- The intro's sentence on the placeholders and section 10 are worded to hold after the fill [3].
- Unchanged, byte for byte: the wrapper, the join, the paths, the prediction, the lists, the command [the kit's fit].

## 1. The set's files

| File | Where | What |
|---|---|---|
| `chain_s11_v3.sh` | box | the wrapper: one process, every command in the foreground (v2's, section 3's additions) |
| `chain_manifest_v3.txt` | box | shasum's form: 44 paths (`chain_manifest_v3.paths`), from the lock's commit's blobs (section 2) |
| `chain_hashes_v3.txt` | box | the package's hashes raw at the lock's commit, byte for byte: what `hashes` must print on the copy |
| `chain_cmd_v3.txt` | box | the launch command, one line: v2's with five words changed (a word-by-word diff); the pod session's kit ships it to the box and launches it there, as in sitting 2 |
| `chain_files_v3.txt` | laptop | every file of record the chain can leave, by name and class (847 lines) |
| `join_s11_v3.sh` | laptop | the join, v2's with its cap a pin (section 2) |
| `place_s11_v3.sh` | laptop | the close's placement, version 4: the staging folder from `S3_STAGE`, no path printed, a cut run finished by the next (sections 0 and 6) |
| `chain_note_v3.md` | laptop | this note, written by the one command from its source |
| `block_s11_v3.md` | laptop | the cover block for the hand-off, written by the one command from its source: this note's values, and `SHA256SUMS`'s sha256 and its eight lines |
| `SHA256SUMS` | laptop | shasum's form over the set's eight files: the wrapper, the manifest, the hashes file, the command, the list, the join, the placement and this note |
| `fill_pre_v3.sh` | tool | version 3: fills the wrapper's eight pins known now and the join's cap, and writes the prediction (section 2) |
| `fill_commit_v3.sh` | tool | the one command after the lock's commit: writes the wrapper, the manifest, the hashes file, the command, the join, this note, the cover block and `SHA256SUMS` (section 2) |
| `chain_note_v3.src.md` | tool | this note's source: five placeholders, filled by the one command |
| `block_s11_v3.src.md` | tool | the cover block's source: those five, `SHA256SUMS`'s sha256 and the line its eight lines replace |
| `chain_manifest_v3.pred` | tool | the manifest's 43 lines other than `RESULTS.md`'s, predicted at `5fe8627` with v1.1's bytes |
| `gen_lists_v3.sh` | tool | writes `chain_files_v3.txt` from the wrapper's names (no admits file: section 5) |
| `standin/` | laptop | the stand-in harness: the placement's and the fill's cases and mutants (section 9); the wrapper's, the join's and the cross-check are version 3's |

The draft folder holds the five sources, `chain_s11_v3.src.sh` (412 lines, `fc524e8c…9ee9`),
`join_s11_v3.src.sh` (175 lines, `b594068b…a83a`), `chain_cmd_v3.src.txt` (version 2's), `chain_note_v3.src.md`
and `block_s11_v3.src.md`, with the prediction (43 lines, `2639424f…dc81`), the list and the placement;
`fill_commit_v3.sh` writes eight files beside them: the wrapper, the join, the command, the manifest, the hashes
file, this note, the cover block and `SHA256SUMS`. v2's `gitignore_admits_v2.txt` and `gitattributes_s_v2.txt` have
no v3 form: HEAD holds both since `14973bf`, and v3 adds no admit and no attributes line (section 5).

## 2. The pins

The wrapper holds ten (v2's nine and `CAP_MS`); the join one (`CAP_MS`); the command one (the copy's name).
Version 2 left all twelve to two tools and a window. Version 3 fills nine now and leaves three to the lock's commit.

- **Filled now, by tool** (`fill_pre_v3.sh <repository> <base> <v1.1's bytes> <version 2's draft folder>`,
  read-only on the repository; n-build ran it at `5fe8627` on `d741bba2…3759`, and again with `--again` after one
  line of the tool was folded: the three outputs byte for byte the same). It checks v1.1's bytes at that sha256
  and the same form and names as the one command (below), then writes the wrapper's lines 33–38 and 40–41, the
  join's line 30 and the prediction, and nothing else (its own checks: 16 and 2 diff lines from version 2's
  sources, the line counts unchanged, the wrapper's two placeholders left):

| Pin | Value | From |
|---|---|---|
| `DRIVER_BLOB` | `523f65cd…5bf6` | `scripts/s_sessions.py` at `5fe8627` |
| `DRIVER_SHA256` | `27b0c6a1…8da7` | that blob |
| `LOCK_SHA256` | `d741bba2…3759` | v1.1's bytes (the seat's raw, §0.1) |
| `PACKAGE_SHA256` | `4c9baf41…e6a4` | the package's hashes raw, line 1; named whole in v1.1's part |
| `CLOSURE_SHA256` | `287b112e…7d89` | that raw's line 13; named whole in v1.1's part |
| `CAP_MS` | `28800000` | v1.1's part's one cap line, by tool, never typed (the go message's disposition 4); the join's too |
| `HASHES_SHA256` | `fcf460c1…7c7f` | the package's hashes raw, 13 lines |
| `SELFTEST_LAST` | `SELFTEST: ALL PASS (721 of 721)` | the package's self-test raw, its last line |

- **The two the window filled in version 2,** `HASHES_SHA256` and `SELFTEST_LAST`, are the package's raws' because
  a rehearsal showed them so: on a sparse copy at a stand-in commit of v1.1's bytes on `5fe8627`, the driver's
  `--selftest` printed the self-test raw byte for byte and `hashes` the hashes raw byte for byte (section 9). On the
  box the wrapper compares its own two runs against them, as in version 2.
- **At the lock's commit, by one command** (`fill_commit_v3.sh <repository> <commit> <PI date> [--again]`,
  read-only on the repository, writing beside itself):
  - COMMIT, forty hex, a commit, HEAD or HEAD's ancestor: `035726d0aaf65c52c2afb0e1da12758b7d901a48`;
  - the copy's name in the command, from its first seven hex: `copy-s11-035726d`;
  - MANIFEST_SHA256, the sha256 of the manifest it writes from the commit's blobs:
    `1747c2b2d2a09480a72e7b50a56159d06bff7501f01b76478bda52ab746c20c1`;
  - that manifest's `RESULTS.md` line, the one line the prediction leaves open:
    `6418414274ea6b33867d595a32c15a479add1bb64197a4d5fb882d08d2ed5fc8`;
  - the PI's date, YYYY-MM-DD, a day of the calendar, not before 2026-12-29: 2026-12-29.

  Before it writes, it checks every value filled now against the commit: the lock at `LOCK_SHA256` and in v1.1's
  form (v1.0's title line once and not first, v1.0's text from it on byte for byte; in v1.1's part the lock line
  once, 11 rule lines and one cap line, `cap_ms: CAP_MS`); `RESULTS.md` naming the lock's sha256 whole; the driver
  at `DRIVER_BLOB` and `DRIVER_SHA256`; the hashes raw at `HASHES_SHA256`, 13 lines, its first and last lines at
  the package's and the closure's pins, each named whole in v1.1's part with the driver's; the self-test raw's last
  line `SELFTEST_LAST`; the 44 paths, each at the commit, and the manifest's 43 lines other than `RESULTS.md`'s
  equal to the prediction, so the code at the commit is the package's. G-FID-s's report's path and sha256 are not
  among its checks: the lock's bytes, held by `LOCK_SHA256`, carry them, and the wrapper's step 1 and the driver
  read them on the box (section 4). It writes the five files as `.new` and checks them (the wrapper's diff from its
  source 4 lines, no placeholder left; the join its source byte for byte; the command's diff 2 lines, no
  placeholder left; the manifest 44 lines; the hashes file at `HASHES_SHA256`; every byte printable ASCII). Then,
  as `.new` too, it writes this note and the cover block from their sources, each placeholder filled wherever it
  stands (the block's also with `SHA256SUMS`'s sha256, and its eight lines in place of their line), and
  `SHA256SUMS` over the set's eight files in shasum's form, in this order: the wrapper, the manifest, the hashes
  file, the command, the list, the join, the placement, this note. It refuses a note or a block that holds a blank
  mark after the fill, and either off its line count; it moves all eight into place only then, so a refused fill
  puts no file in place, and checks `SHA256SUMS` in place, 8 OK. It prints three lines, a `FILL PASS` line per file
  with its lines and its sha256, and `SHA256SUMS`'s eight lines, each after `SET: `, for the hand-off.
- **The command, for the coordinating session:** `bash <set>/draft/fill_commit_v3.sh <repository> <the lock's
  commit> <the PI's date>`, once the lock's commit is made. As it ran for this note:
  `bash <set>/draft/fill_commit_v3.sh <repository> 035726d0aaf65c52c2afb0e1da12758b7d901a48 2026-12-29`.
  The coordinating session's message of 2026-12-29 makes COMMIT the lock's commit, where the plan's section 7 had
  the commit after G-ANL-s's. The fill takes either, since it reads every file at the commit it is given, whatever
  HEAD is now: of the 44 paths, G-ANL-s's re-run changes `RESULTS.md` alone (its entry), and the manifest takes that
  line, like the others, from the commit given; the rehearsal filled at a stand-in lock's commit with HEAD at a
  stand-in G-ANL-s commit after it (section 9). Step 0 holds the copy's HEAD to COMMIT, so the copy is made at the
  commit the fill was given, and at no other; the pod session's request names it.

## 3. Step 0's additions (each a refusal, exit 2, nothing written)

- **The cap pin's form**, first after the names' check, before the arguments' count: `^[1-9][0-9]*$`, the
  driver's own form (`CAP_LINE`, :132). The join refuses the same way before it reads any of its four files.
- **The copy's HEAD.** The copy is sparse, `data/s/ckpt/` and `data/s/reports/` out of its tree (v2's note,
  section 2), so step 0's working-tree check cannot see a store or a report that HEAD tracks there, and neither can
  the campaign's own resume check, which reads the working tree (`campaign_prior`). So: the campaign's two paths
  missing at HEAD, and v1.0's archive present there, a folder and a file, as the aside leaves them before v1.1's
  commit (the plan, section 6; the driver's `ASIDE_STORE` and `ASIDE_REPORT`). Each path goes to git on stdin
  (`cat-file --batch-check='%(objecttype)'`), never in an argv; only the answer's type, or "missing", is compared,
  and nothing of it is printed. The step's say line ends "absent, in it and at HEAD; v1.0's archive at HEAD; clean".
  The four are blind paths under WORKFLOW §3 rule 2, named on git's stdin inside the wrapper, never in an argv;
  v2's wrapper already names the store in its end form's pathspec.

The seat answered yes (the seat's raw, §3, Q1): step 0's lines are the stage's own code under WORKFLOW v2.0 §3.2,
on three terms: the format stays `%(objecttype)` alone; the lines are kept byte for byte in the set's next version,
or the question is put again; the coordinating session's run at the lock's commit uses the same lines from the
set's file, once, in that commit's window, and the entry gives its outcome in one line. **In version 3 the lines
are version 2's byte for byte** (`chain_s11_v3.src.sh` `8ce16061…c83b`, lines 59–64 and 213–218) **and at the same
line numbers, 59–64 and 213–218,** in the source and in the filled wrapper alike: the pre-fill changes lines 33–38
and 40–41, the fill lines 32 and 39, and neither a line's count (by tool: the twelve lines' sha256 is the same in
version 2's source, version 3's and the rehearsal's filled wrapper). Version 4's wrapper source is version 3's byte
for byte, so this holds for it unchanged.

The copy is new (the plan, section 7) by v2's own check, not an addition: its HEAD must be COMMIT, which sitting 2's
copy (at `1c6487c`) is not; the pod session makes its folder new, as in sitting 2.

## 4. Step 1: the lock, read by v1.1's part alone

`LOCK-s.md` at its pin; v1.0's title line exactly once, whole after the strip; and in v1.1's part alone: the line
`lock: LOCK-s v1.1` once; exactly one line beginning `cap_ms`, and it is `cap_ms: <CAP_MS>`; 11 lines beginning
`fidelity_rule`; the package's, the closure's, the driver's and G-FID-s's readable report's sha256s each named whole
(no letter or digit beside it); the report's path named. These are the driver's conditions before any load
(`v11_part`, `cap_of_lock`, :165–199; `lock_form_of`, :784–797; `rule_of_v11_lock`, :812–840; `box_prepare`'s
names, :1038–1041; fidelity.py's `lock_part` and `rule_of_lock`, :296–354 at `5fe8627`). v1.0's text below the title
holds v1.0's lock line, its cap line and its names; none counts. A wrapped sentence of the part that begins with
the bare word `cap_ms` or `fidelity_rule` is refused by both readers (the coordinating session's note on the lock's
draft; section 9's cross-check). G-FID-s's report's path and sha256 are constants of the wrapper, fixed by its close
(`86779db`).

## 5. The manifest, the hashes, the lists, the admits

- **The manifest:** 44 paths: v2's 41, `valence_core/s/fidelity.py` (the BUILD's), `valence_core/s/gfid.py` (at
  `4944193`) and G-FID-s's readable report, `data/s/gfid/gfid_report.json` (`5c08e1fc…198c`, at `86779db`). The
  plan said fidelity.py alone; gfid.py was missed there. The report is the coordinating session's (its message of
  2026-12-28): the campaign's preparation reads it at the copy's HEAD and the self-test from the working tree, so
  the manifest holds it to its bytes before the self-test; its absence and a changed byte each stop pre at the
  manifest (cases c83–c85). The other six files the coordinating session counted outside v2's manifest stay
  outside it: the set's `plans.jsonl`, `positions.json` and `units_spread.json` under `data/s/gfid/set/`, and
  `valence_core/n`'s `ids.py`, `keys.py` and `verify.py`. Tracked at COMMIT, they are held to their bytes by step
  0's clean check, as long as the copy's patterns keep them in its tree (section 6).
- **The hashes:** line 1 the package; lines 2–13 sitting 2's.
- **The lists:** the list of record's 60 names and the captures' 775 are v2's; `chain_files_v3.txt` is v2's 847
  lines with the out file's and the exit file's v3 names (`gen_lists_v3.sh`, which refuses any archive name among
  the chain's names).
- **No admit.** The archive is tracked, by the aside's index move; `.gitignore` governs untracked files alone, so
  the archive needs no admit and the placement's `check-ignore` never meets it. An admit naming the archive's store
  files would also name which records v1.0's tile left. The plan said "admits v2's plus the archive's two paths":
  changed, n-build's word. HEAD's `.gitattributes:25` (`/data/s/ckpt/** -diff`) covers the archive's store too.
- **v1.0's records are never an input:** no archive name in `chain_files_v3.txt`; to the join and the placement an
  archive path is a path off their names (stand-in cases j53 and p36); none is in the copy-back.

## 6. The launch and the close

As v2's note, sections 2, 3, 9 and 13, with v3's names: `/workspace/nsite/s11-set-v3/`, `copy-s11-035726d`,
`out-s11-v3/` (`chain_v3_out.txt`, `chain_v3.exit`), `work-s11-v3/`, `/tmp/s11-tmp-work-s11-v3/`, `probe-s11-v3/`.
From the plan, section 7: the restart test first (ledger (90)); the auto-stop as v1.0 section 8 (the PI's standing
word of 2026-12-18). Sitting 3's four numbers are in the pod session's request, not in the lock and not in this set
(the seat's raw, item 4, the PI's decision); this note quotes none of them. **No `site` step:** v1.1 has no case for
a changed box (the seat's raw, §2): a box change before sitting 3 is a block to the seat, G-FID-s runs again on the
new box, and a new lock version says what else runs there; the chain has no step for it, where version 2 had
"`site` if the box changed". Sitting 2's copy stays untouched on the volume (the go message's disposition 5). Three
more points:

- **The copy's patterns, for the pod session: `data/s/gfid/` stays in the copy's tree.** The copy is made in
  sitting 1's form, sparse and non-cone, `'/*' '!/data/m[f]3/' '!/data/*/ckpt/' '!/data/*/reports/'` (set v1's note,
  section 2), as in sitting 2. Those patterns keep `data/s/gfid/` in the tree (the readable report, the set's three
  files and `ids/`'s three) and leave every `ckpt/` and `reports/` folder out; they are used as they are, none added.
  A form that left the folder out would pass step 0 (status reports no path outside the patterns) and stop pre at
  the manifest, on the report's line: stand-in case c85. Case c82 runs the whole chain on a copy in these patterns
  and finds the folder's four stand-in files there (the rehearsal, on the laptop's git 2.39.5).
- **The probe** is the pod session's, not the stage's own code, so it asks git nothing about a blind path: it asks
  the wrapper's form (`cat-file --batch-check='%(objecttype)'`, the path on stdin) about three open paths of its own
  choosing, in the probe's clone at the commit, on the box's git (2.43.0 at n's campaign; the laptop's is 2.39.5),
  so that the form's answers on the box are seen before the launch. Step 0's four questions are the wrapper's
  alone, asked at the launch. Version 2 had the probe ask step 0's four, about the closed paths: the pod session's
  third finding.
- **The close's placement** (version 4) runs on the repository whose HEAD holds the archive, as
  `S3_STAGE=<the staging folder, absolute> bash place_s11_v3.sh <the list> <its sha256> <repository> <HEAD>`. It
  checks the 60 targets: each absent, or at its sha256 already (placed by a cut run); none ignored and none in the
  index; each temporary's name (`<target>.place-tmp`) ignored; each store file `-diff` here and at HEAD. It copies
  each file to its temporary, hashes it there and moves it onto the target, so a second run finishes a cut one and
  overwrites a temporary left behind; none is left at the end. It names a file by its line in the list and prints
  no path: the staging folder unset, empty, relative, not a folder, or not resolving to itself (a link in it, a
  trailing slash, `.`) is refused by those words alone. The list stays an argument: `chain_files_v3.txt` classes it
  READ, so its path is open while it is kept outside the staging folder (inside it, the argv would name the folder).
  HEAD's `.gitignore` at `5fe8627` keeps each temporary's name ignored: the stand-in world's `.gitignore` is that
  file, from git's archive of the commit, and every case that places passes the check (section 9).

## 7. Where v3 departs from the plan's section 7 (n-build's word, each strikable)

1. The archive is held present **at the copy's HEAD, by type**, not "in the copy at HEAD's blobs": the copy is
   sparse, so the archive is not in its tree, and checking it there would check v1.0's records out onto the box.
2. The campaign's two paths are also held **absent at HEAD** (section 3): an addition. Both checks name blind
   paths, on git's stdin inside the wrapper (section 3); the seat's Q1 answer covers them.
3. **No admit** (section 5).
4. **CLOSURE_SHA256 is filled** from the package's hashes raw, not kept as a constant.
5. **The manifest has 44 paths**, not 42: gfid.py, and G-FID-s's readable report (the coordinating session's).
6. **The cap is a pin**, filled from the lock's part by tool, refused at step 0 when off its form (wrapper and join).
7. **Eight pins are filled now** (section 2), `HASHES_SHA256` and `SELFTEST_LAST` among them from the package's
   raws, where the plan had a window fill them from its overlay of the commit: the rehearsal is the reason
   (section 9), and the one command checks both raws at the commit.
8. **The manifest is written from the commit's blobs** by the one command, not from a window's overlay; its 43
   predictable lines were predicted now and are checked equal at the commit.
9. **COMMIT is the lock's commit** (the coordinating session's message of 2026-12-29), where the plan had the commit
   after G-ANL-s's (section 2).
10. **`fill_pre_v3.sh` has no cases and no mutation pass of its own:** it ran on the real files (twice, the second
    with `--again`, the same bytes), and every value it wrote is checked again at the commit by
    `fill_commit_v3.sh`, whose cases and mutants cover each check.

## 8. The seat's Q3 of 2026-12-28

The seat answered Q3 (a), on four terms (its answers `50e163eb…90c0`, §2): the re-derivation runs model-free, in a
window on the laptop, before LOCK-s v1.1's draft comes to the seat, and `DIFFERS` is a STOP. It ran and printed
`EQUAL` (`5fe8627`; the seat's raw, §1, read the window's report). The chain has no step for it, nothing in the set
changes for it, and the copy holds none of G-FID-s's records.

## 9. The stand-in tests (bash and the shell's tools; the cross-check alone runs the driver's parsers)

- **The wrapper, the join and the cross-check are version 3's:** their files are byte for byte version 3's, and so
  are their tests and passes, sealed in `SUMS_v3.txt` (`bfbec07e…ad48`): the wrapper's 124 cases and 119 of 119
  mutants, the join's 53 cases and 57 of 57, the cross-check's 7 of 7. Version 3's note, section 9, gives them.
- **The placement** (`standin/place_cases_v4.sh`), 70 cases: version 3's 36, each expected line brought to the new
  script's (no path in any), and 34 new. The staging folder: unset, empty, relative, a file, absent, with a
  trailing slash, as `/.`, through a link, unreadable. Targets there already: lines 1–12 and all 60 (placed, the
  run counting them), a link, a folder, a dangling link, an unreadable file, one placed and staged. Temporaries
  left: junk and read-only junk (overwritten), beside a placed target, a link, a dangling link, a folder.
  `.gitignore` admitting the temporaries; `check-ignore` failing on one; `ls-files` failing. A run killed with
  `kill -9` at its thirteenth move and run again (12 placed, then 12 before and 48 now), and one killed mid-copy
  and run again (the cut temporary overwritten); a copy a byte too long; `mv` failing, copying instead of moving,
  leaving a dangling link at the temporary's name, or a byte added after it; the campaign folder read-only; the
  list a link, its sha256 empty. Every case checks that the output holds no path of the case, no `.place-tmp`, no
  `data/s/` and no store file's name, and a refusal that it changed nothing. The world's base is `5fe8627`, its
  `.gitignore` and `.gitattributes` the commit's blobs, as in version 3.
- **The fill at the commit** (`standin/fillc_cases_v4.sh`), 103 cases on version 3's stand-in repository, with
  stand-in sources for this note and the cover block that hold each placeholder twice on one line: version 3's
  64 with the PI's date added to every call, each checking all eight outputs where it passes; and 39 new. The
  arguments: two, five, a fourth not `--again`, `--again` in the date's place. The date: off its form (a short
  day, a long one, a leading digit more), month 13, April 31, February 29 in 2027 and 2100 (refused) and in 2028
  and 2400 (passed), day 00, the day before 2026-12-29 (refused) and 2026-12-29 (passed), 2027-08-09 (passed: no
  octal reading), 0800-02-29 (a leap day before the floor). The sources: each of the four new ones absent; the
  note's or the block's without the commit's or the date's placeholder; the block's line of `SHA256SUMS`'s lines
  absent, twice, or inside another line. A blank mark left: an unknown placeholder or the block's two in the note,
  a stray opening or closing mark. The note's, the block's or `SHA256SUMS` present without `--again`. A passing
  case checks the note and the block against their sources filled by bash's own replacement, `SHA256SUMS` against
  shasum's own lines over the eight files and by `shasum -c`, no blank mark left, eight `FILL PASS` lines, and the
  `SET:` lines `SHA256SUMS`'s; after each refusal none of the eight outputs is in place but one the case put there.
- **The rehearsals on the real files** (`reh/`; each a sparse, blob-filtered clone holding open paths alone, its
  remote removed after its stand-in commits, deleted after; read-only on the repository):
  - the driver's `--selftest` and `hashes` at a stand-in commit of v1.1's bytes on `5fe8627`: version 3's
    (`st_rehearse_v2.sh`), the files it ran on unchanged.
  - the one command (`reh_fill_v2.sh`, version 3's `reh_fill_v1.sh` with the four new sources and the three new
    outputs): stand-in commit 1, the lock's (v1.1's bytes, `RESULTS.md` naming them), and commit 2 after it, as
    G-ANL-s's re-run's (`.gitignore` one line more, a file in `data/s/gates/`); the fill at commit 1 with HEAD at
    commit 2 and a stand-in date: eight `FILL PASS` lines, the `SET:` lines `SHA256SUMS`'s, `SHA256SUMS` 8 OK by
    `shasum -c` in the set folder; the manifest 44 of 44 OK by `shasum -c` in the clone (commit 2 changed none of
    the 44 paths; the real G-ANL-s commit changes `RESULTS.md`, section 2), its 43 lines other than `RESULTS.md`'s
    equal to an independent reading (Python's hashlib over the base's blobs and the lock's bytes) and its
    `RESULTS.md` line the commit's blob; the hashes file byte for byte the package's raw; this note and the cover
    block equal to their sources filled independently (Python's replacement), no blank mark left, no prose line over
    118 characters, no path or session string; `--again` the same eight files byte for byte; the filled wrapper
    different from its source at lines 32 and 39 alone.
- **The mutation passes**, the null mutant first in each, each mutant one exact line: the placement 88 of 88
  (`standin/place_mutants_v4.txt`: version 3's 46 brought to the new script, and 42 new, among them each
  `S3_STAGE` check, each check of a target or a temporary there already, each step of the copy, its exit codes and
  its hashes, the counts, the temporary's name, and each silencing removed); the fill at
  the commit 129 of 129 (`standin/fillc_mutants_v4.txt`: version 3's 64 at their lines in version 4, and 65 new:
  the arguments, the date's form, anchors, octal readings, month lengths, leap rules and floor, the new sources,
  the outputs' presence, each placeholder's fill dropped, given the wrong value or made once a line, the
  `SHA256SUMS` lines' order, files and form, the block's line of lines, each side of the mark check, the line
  counts' bounds, the moves and the `SET:` lines). Of the checks on the written files, the printable-ASCII one and
  the mark check have their cases and their mutants; the block's and `SHA256SUMS`'s line counts and the check of
  `SHA256SUMS` in place have mutants that make a good fill fail (a bound off by one); the wrapper's and the
  command's diff counts, the manifest's line count, the hashes file's sha256 and the note's line count have none:
  no input reaches them once the checks before them pass. A first launch of the placement's passes was stopped by
  n-build before its mutants ended, its 70 cases passed, to fold lines over 118 characters in the placement, its
  harness and its runner; its outputs were deleted and the passes ran again on the folded scripts. A first run of the
  fill's passes ended at its null mutant on case k103, whose date was off: 0900 is no leap year, so the fill was right
  to refuse February 29; the case took 0800 and the passes ran again.
- **Where it runs:** scratch, the laptop's git 2.39.5 and BSD grep, the scripts under bash 5; the one command also
  under `/bin/bash` 3.2, in cases k98 (k01 again, its eight outputs byte for byte bash 5's) and k99 (a refusal, no
  output in place). The fill changes the wrapper at its two pin lines alone, lines the harness rewrites in every
  case, so no pass runs again on the filled set (n-build's word; version 2 had the window run them again on the
  frozen bytes).

## 10. What the one command filled

At the lock's commit, on 2026-12-29 (the PI's date), the one command filled: the commit (sections 2 and 6),
`035726d0aaf65c52c2afb0e1da12758b7d901a48`; its first seven hex in the copy's name, `035726d`;
the manifest's sha256, `1747c2b2d2a09480a72e7b50a56159d06bff7501f01b76478bda52ab746c20c1`;
and its `RESULTS.md` line, `6418414274ea6b33867d595a32c15a479add1bb64197a4d5fb882d08d2ed5fc8`.
`SHA256SUMS` holds this note's sha256, so this note cannot hold `SHA256SUMS`'s: the cover block gives it, with its
eight lines. n-build's seal of the set before the fill, `SUMS_v4.txt`, holds this note's source and is given beside
the set. Version 2's other eight pin blanks are filled (section 2), and the passes' counts are section 9's.

## 11. Held

LOCK-s v1.1's commit (`aside` in a window just before it: the seat's raw, item 7, the PI's decision), the one
command after it (which writes this note), G-ANL-s's re-run, this set and the pod session's sitting request to the
seat (item 9), and sitting 3's start on the PI's word, the price first. n-build commits and places nothing.
