# s — G-ANL-s, commit B: the blind values-check of the kit and the entry template (code → design)

*n-build, assembled in scratch by `build_vcraw_b.sh` (`cw/vc/build_vcraw.sh` with its stage b alone; no
interpreter but `shasum`). One blind values-check, B, ran before the commit window's request, on the files as
frozen in `cw/b/vc/frozen_v1/`, whose manifest (`frozen_v1.sha256`, `ec0cb39e…49f3`) names 52 files: this
commit's entry template and Code's list of the full hashes it abbreviates; the kit (its three scripts; each
commit's path list and expected status; the s package's six drafts and their manifest; the analyzer; the bases of
RESULTS.md and `.gitignore` and the new `.gitignore`; the predicted artifact and battery lines; the out raw's
header line; this commit's message template) and `kit_build.sh`, which completes it; the admit's two proofs and
their outputs; the stand-in tests (`test_kit.sh`, its stand-in analyzer and INVOCATION line, `width_fixtures.sh`;
the logs of two runs; the width fixtures' folder, nine fixtures with their expected and got verdicts); and the
sweep of Code's tool calls that the template's departures rest on, with its script. The subagent ran with no
interpreter but `shasum` and `jq`, and nothing ran on a model.*

The report is as returned, byte for byte and unwrapped. The subagent returned it as text between two marker lines;
Code wrote it out from the session's transcript with `jq` (`extract_report_b.sh`, `cw/vc/extract_report.sh` with
its stage b alone), two ways that agree byte for byte: the hand-back's plain report field, and its message, in
which the app indents each line of the subagent's text by two spaces (taken off with `sed`). Left out: the two
marker lines and what lies outside them, in the message the wrapper's opening tag and its hand-back note before
the first marker and the closing tag after the last; the plain field holds nothing outside them, and no note of
the app's precedes the report. Code's dispositions follow the report.

## R1. Report `report_B_v1`, as returned

# G-ANL-s — commit B: blind values-check B, the kit and the entry template (report v1)

55 items: 44 CONFIRMED, 10 IMPRECISE, 0 FAIL, 1 NOT CHECKABLE; 8 observations. Brief sha256 `636610f4…9506`.

Names: F is `cw/b/vc/frozen_v1/` (S-relative); "L n" is line n of F's `entry_tmpl.md`; "row n" is line n of F's
`sweep/calls_v2.txt`; b4 is `ganl/b4/scripts/s_analyze.py`; `kit/…` is under F and equal to `cw/kit/`.

## Items

1. **The frozen set** (`cw/b/vc/frozen_v1.sha256`). CONFIRMED. `shasum -a 256 -c` inside F, at the start and at
   the end: 52 OK, none failed; a pruned `find` lists 52 files in F.

### A. The entry template (F's `entry_tmpl.md`)

2. **L1–6, the headline:** b4 run once at {{A7}}, on R, on the notes commit `c06500f`; battery 175/175; every one
   of the 162 coverage ids reached; the artifact byte-equal to the declared file; its imports naming R's package;
   model-free. CONFIRMED (the window's grant: item 8). `git log -1 --format='%H %s' c06500f`: the coordinating
   session's notes commit. `kit/run/battery_lines.txt`: 175 `[PASS]`, 0 `[FAIL]`, line 174 "[PASS] coverage: every
   one of the 162 required ids reached". `kit/run.sh`'s `after` asserts the lines and the bytes (lines 74–81); the
   predicted artifact's `imports.s_package_sha256` (jq) is `ae7b4132…be0a`, kit9's; b4's `ganl` path (lines
   2555–2597) runs the battery and writes one file, loading no model.

3. **L7–10, the headline's line and numbers.** CONFIRMED. b4 lines 2595–2596 print "G-ANL-s: PASS:
   data/s/gates/G-ANL-s.json (written; sha256 …)" when canonical; `shasum` of the predicted file is `5b8de892…c9b6`,
   in full at L9 and in F's `hashes_full.txt`; `wc -c` 9303, `wc -l` 250; `after` asserts the printed sha256 is the
   file's (run.sh lines 78 and 80).

4. **L11–13, the commits.** CONFIRMED. `kit/r/expected_status.txt`: the six drafts M, three raws A, RESULTS.md M;
   `kit/a/expected_status.txt`: `scripts/s_analyze.py` A, six raws A, RESULTS.md M; `ANL_SHA` in `kit/lib.sh` is
   `a3708492…d593`, b4's; `commit.sh`'s `chain` 1–3 puts R on `c06500f`, A on R and B on A.

5. **L14–19, the seat's answers of 2026-12-03, §2.5.** CONFIRMED. `grep -n -F` of the quote in the named raw: line
   44, in the paragraph headed "2.5 The order"; `shasum` `55121d8e…d180`; `git log -1 --format=%h -- <path>`:
   `10eebba`; `b6ea27f` and `1641948` are G-ANL-n's two commits by their subjects.

6. **L19–23, the seat's answers of 2026-12-05, Q-5a (a).** CONFIRMED. Line 7 of the named raw, verbatim;
   `1fe05d30…3cc8`; `c1617c4`.

7. **L24–38, the PI's three routings.** CONFIRMED. Each quote verbatim by `grep -n -F`: 2026-12-03 item 5 at line
   19 (`e76befcb…82e2`, `10eebba`); 2026-12-05 item 1 at line 15 (`6b9098a6…5680`, `c1617c4`); 2026-12-06 item 6
   at line 20 (`45951c14…b9b1`, `c06500f`), L36's opening "…" an elision.

8. **L39–40, the coordinating session's message of 2026-12-06, item 3; and the window's grant (L3; the message
   template's line 3).** NOT CHECKABLE. The message is in no raw the template names, and none of my sources holds
   the grant.

9. **L43–48, `check`.** IMPRECISE. The rest holds: the two folders made, `head.txt` and `pgrep_check.txt` written
   (run.sh lines 41–44); `headA`; `bound_clean` in b4's `committed_problems` form over the analyzer and the ten;
   `ANL_SHA`; `package.sha256`'s 12 files; `data/s/gates` absent and `ls -A data/s` "pool "; the probe. But "the
   tree clean" is `tracked_clean` (`kit/lib.sh`): `git status --porcelain --untracked-files=no` and
   `git diff --cached --name-only`, both empty; untracked files are not looked at (a bare `git status --porcelain`
   lists 35 lines today, all untracked). Corrected, L44: "…the kit's; no tracked change and nothing staged; the
   analyzer…".

10. **L49–52, `run`.** CONFIRMED. L49–50 are run.sh line 55 with `$R` shown as `<repo>` and `$W` as
    `<scratch>/s/sbuild/cw/run`; stdout and stderr to two files; no `--out`; the analyzer's path absolute; the
    interpreter reached through the glob by the builtin `cd`, in a subshell; `after` asserts exit 0 (line 71).

11. **L53–56, `after`.** IMPRECISE. Lines 66–84 assert all that L53–55 list. But `after` writes `after.part`,
    `tmp_after.txt`, `pgrep_after.txt` and, on a pass, `after.txt` into `cw/run/raw` (lines 86–95), and "the tree"
    is `tracked_clean` again. Corrected, L53: "`after`, read-only but for writing its log and its two counts into the
    run's raw folder:"; L55: "HEAD unchanged, no tracked change and nothing staged, the bound files committed and
    clean;".

12. **L57–64, the inputs.** CONFIRMED. The eleven sha256s equal `shasum` of HEAD's files and F's `hashes_full.txt`
    (the `s/schema.py` one is R's draft, `d03fc54b…938b`); each short id is `git log -1 --format=%h -- <path>`;
    b4's `BOUND_RELS` are these ten; `ganl_precheck` (b4 lines 2555–2569) refuses before the battery, and `run_ganl`
    (lines 2584–2586) stops after it if the analyzer moved or a bound file is not committed and clean, writing
    nothing.

13. **L65–69, the output.** CONFIRMED. 178 lines (`jq -n '1 + 176 + 1'`; run.sh line 74); the battery's last line
    "  175/175 s_analyze battery checks pass", two spaces first (`cat -vet`); the battery file equals lines
    3229–3404 of `cw/r/out/2026-12-06_s-r_windows.txt` (`cmp`); `bfill` asserts the out raw's lines 3–178 (commit.sh
    line 147).

14. **L69–72, the out raw.** CONFIRMED. commit.sh lines 143–151: `kit/b/outraw_head.txt` with {{A7}} filled, then
    the whole stdout through `mask` (`<repo>`, `<venv>`); 179 lines asserted.

15. **L74, window 4's test artifact "(`ganl --out`, over kit8's package, `59c8d0b0…3984`)".** IMPRECISE.
    `59c8d0b0…3984` is that artifact's sha256 (`ganl/kit4/gout/G-ANL-s.json`; F's `hashes_full.txt`); kit8's
    package digest is `192fcf33…2cf1`. Placed last, the hash reads as the package's. Corrected: "window 4's test
    artifact (`59c8d0b0…3984`; `ganl --out`, over kit8's package)".

16. **L74–75 and the message template's line 3, "its two package digests replaced by commit R's".** IMPRECISE. The
    two values are `imports.s_package_sha256` (`192fcf33…2cf1` to `ae7b4132…be0a`) and `imports.s_schema.sha256`,
    the package's `schema.py` (`67db070a…9632` to `d03fc54b…938b`); only the first is a package digest. Corrected,
    L74–75: "with its two digests of the s package (the package's and its `schema.py`'s) replaced by commit R's";
    the message: "with its two digests of the s package (the package's and its schema.py's) replaced by commit R's".

17. **L75–77, the same 176 lines over kit8's and kit9's packages; the schema's change the identity's alone.**
    CONFIRMED. Lines 2–177 of `ganl/kit4/raw/ganlout_out.txt` and of `kit9/raw/analyze_out.txt` each `cmp`-equal the
    battery file; `diff` of kit8's and kit9's `schema.py` drafts: the identity schema to `s-identity-v2`, `cap_ms`
    in the identity's keys, its check and its default; nothing else.

18. **L78–87, the fields.** CONFIRMED by jq over the predicted file: stage, unit, verdict; the analyzer's path and
    digests (`a3708492…d593`); the spec's `4a9ab6a7…305a`; imports as item 16; battery 175 of 175, expected 175, 162
    coverage ids; `evaluations` 1756, `gq2` [144, 96, 225], `gq3` [60, 20, 312], `sets_sha256` `00042096…cd01`;
    reachability 360, 108, 180, 361; 649 tuples and 1756 evaluations; `code_forms_sha256` `6b9ef82e…698a`; 27
    readings named as at L86–87 (`jq -n '9+5+3+1+1+1+1+6'`: 27).

19. **L88–91, `basis`.** CONFIRMED. The string is the artifact's; the seat's raw of 2026-12-03, line 37 (§2.4),
    accepts the readings; the PI's routing of that day, line 18, is item 4; commit A's entry as drafted
    (`cw/test/provisional-ok-w3/inputs/a_entry`, lines 426–430) declares the string; the final one is not in my
    sources. Observation 3.

20. **L92–95, the admit.** CONFIRMED. `diff` of `kit/b/base/.gitignore` and `kit/b/src/.gitignore`: "446a447,451",
    the five lines as L93–95; HEAD's line 446 is the pool's `gpool.json` rule; n's form is HEAD's lines 327–330 (its
    comment and three rules, after the blank line 326).

21. **L96–107, the proof.** CONFIRMED. F's `admit/proof_out.txt` and `proof_out_v2.txt` (the proofs read, not run):
    the status lines equal across the runs, only the artifact's changing, from `!!` to `??`; v2's
    `check-ignore -v -n`: the artifact 440 then 451, the four beside it 440 then 450, the other seven one line each
    under both (440, 440, 443, 442, 330, 329, 415); the proofs' two `.gitignore` copies equal the kit's by `shasum`.

22. **L108–111, in the tree.** CONFIRMED. run.sh line 84; commit.sh line 83, and line 86's
    `git add --pathspec-from-file` without `-f`.

23. **L112–114, the fill.** CONFIRMED. commit.sh lines 124–176: the two hashes by `git rev-parse` after `chain 2`;
    the out raw's sha256 and line count after its 179-line assertion; the three counts asserted integers (line 139).

24. **L114–115, "under a header line the template fixed".** IMPRECISE. The header is the kit's
    `kit/b/outraw_head.txt` (commit.sh line 144), not the template's. Corrected: "The out raw was built there too,
    from the run's stdout by the masks above under the header line fixed in the kit before the window
    (`outraw_head.txt`, commit A's short hash filled)."

25. **L116–120, the values-check's scope.** CONFIRMED: my brief's §1 checks those five things. Tokens skipped
    (§1.A.8).

26. **L121–123, committed by path; the count 0.** CONFIRMED. `kit/b/paths.txt`: the five paths, RESULTS.md the
    fifth; the gate counts the residue pattern over `git diff --cached` (commit.sh line 97) and over the message
    (line 103), the pattern holding the home folder's user part.

27. **L124–126, Next.** CONFIRMED: the PI's routing of 2026-12-05, line 16, item 2.

28. **L127–131, the departures' head.** CONFIRMED. `calls_v2.txt`: 530 rows, 346 Bash (`cut -f1 | sort | uniq -c`);
    the first at J line 140134, the first values-check's launch; the last at J line 144860, the second sweep.
    Observations 2 and 8.

29. **L132–141, departures item 1, the transcript.** IMPRECISE. Found: 25 calls naming the transcript's path; the
    extraction script at rows 179, 277 and 328, the second sweep at row 530; the message's record written into
    `cw/msgs/` at row 178 (J line 142091), after E1's launch (J line 140135) and before its hand-back (J line
    143306) ("not among its frozen files": not in my sources); R's check's named records at rows 289–302 and
    340–342, the `git grep` calls at row 294; E1's comparison masked into scratch at row 407. But rows 341–342 read
    the transcript by `awk` and rows 142, 144, 176, 276 and 327 by `wc -l`; prints also held masked commands, counts
    and parts of past results (row 341's tail is item 33's); and row 342 wrote four of those records' results,
    unmasked, into `cw/r/ptmp/`. Corrected: at L132, add `awk` and `wc -l` to the tools ("read by `jq`, `sed -n`,
    `awk`, `wc -l` and" the grep as written); L140–141: "Prints held line numbers, record types, masked commands and
    paths, counts and parts of past results, and, in that comparison's calls, shortened agent ids; four of commit
    R's check's records' results were written, unmasked, into scratch (`cw/r/ptmp/`)."

30. **L142–143, item 2, the tasks folder.** CONFIRMED. Row 152 (J line 141827): `wc -l`, `wc -c` and a marker count
    over three subagents' output files.

31. **L144–145, item 3, the memory folder.** CONFIRMED. Row 269 (J line 142870): one `grep -n -F` and one `wc -l`
    of one named memory file.

32. **L146–148, item 4, the interpreter's name as pattern text.** CONFIRMED. Rows 148, 253 and 351 (J lines
    141791, 142731, 143578); none invoked it.

33. **L149–155, item 5, prints of identifiers.** CONFIRMED, each print found and its result read by the call's id:
    kit9's hashes raw through `sed` masks, one line naming the adapters folder's marker-named module beside a full
    sha256 (row 25, J line 140433); E2's hand-back's first lines, the wrapper's opening tag naming the subagent's id
    (row 237, J line 142588); `hits.tsv`'s first row, a command holding the home folder's path unmasked and a
    record's id, not the session's (row 403, J line 143937); four rows of the 12-04 sweep, among them a `to` field
    holding a session's id and an Edit of a memory file (row 421, J line 144070); a masked tail holding eight
    distinct paths under reports folders (row 341, J line 143506); the residue test's `printf` holding one subagent
    id, the one the first Agent call's result names (row 30, J line 140485). Observation 1.

34. **L156–159, item 6.** IMPRECISE. Row 227 (J line 142493) piped `ls -la` of `cw/a/vc/` to `awk '{print $NF}'`,
    so its print began with the `total` line's figure (312); the `--include` search over `cw/` is row 524; row 525's
    pruned `find` counted 0 such folders. Corrected, L157: "its names and the listing's `total` figure printed".

35. **L160–163, item 7, the globs.** IMPRECISE. Row 44 (J line 140680) ran `( cd <repo> && set -- jl*; echo
    "matches: $#" )`, printing "matches: 1"; row 422 (J line 144075) printed "entry 1: a plain folder in the
    repository". Corrected, L160: "`set -- jl*; echo "matches: $#"`".

36. **L164–167, item 8, git outside the list's item 1.** IMPRECISE. Row 27: `git check-ignore -v --no-index` over
    13 named paths (`jq -n '11+2'`); row 91: `git config --get core.hooksPath`. But the admit's proofs (rows 53 and
    81; F's `admit/admit_proof.sh` and `admit_proof_v2.sh`, read) use `git init`, `git -C … config`,
    `git status --porcelain --ignored -uall` and `git check-ignore -v -n`, no `git add` and no commit; and the
    stand-in tests (rows 100, 101, 119; test_kit.sh lines 28–40) also take the base's 22 files out of the
    repository by `git show c06500f:<path>`. Corrected, L165–167: "in scratch repositories of their own: for the
    admit's proof (twice), `git init`, a stand-in identity by `git -C … config`, `git status --porcelain --ignored
    -uall` and `git check-ignore -v -n`; for the stand-in tests (three runs), `git init`, the stand-in identity,
    `git add -A`, commits and the kit's own git reads, the base's 22 files taken out of the repository by
    `git show c06500f:<path>`."

37. **L168–169, item 9, abbreviations.** CONFIRMED. The template's write at J line 140922 held both with wrong
    tails; a later call (row 72, J line 140963) replaced them by `sed` with its `ab` function's `cut` of F's
    `hashes_full.txt`; J line 142575 abbreviated by `sed -E` (pattern `^(.{8}).*(.{4})$`), printing
    `57da04cb…af33`, which a `cut` at J line 141941 had printed before.

38. **L170–175, item 10, rows uncertain.** IMPRECISE. The byte and character counts: kit4's stderr (row 10), the
    predicted artifact (rows 49 and 267), the three messages (row 510), two files' last lines (rows 375 and 387),
    the fixtures (row 118), the subagents' files (row 152); the `.gitattributes` print (row 42, J line 140647). But
    the windows-raw grep (row 58, J line 140811) printed 279 lines, 253 of them mutants' `tail` fields (`grep -c`).
    Corrected, L175: "printed 279 lines, 253 of them mutants' `tail` fields."

39. **Abbreviations and short ids, the whole template.** CONFIRMED. Each 8…4 is the `cut` of a full sha256 in F's
    `hashes_full.txt` (21 lines, each recomputed by `shasum`); each short id's `git log -1 --format='%H %s'` fits
    its role.

40. **Tokens and widths (§1.A.8).** CONFIRMED. Ten placeholders on lines 2, 13, 48, 56, 57 and 70, their nine kinds
    all in `bfill`'s `sed` (commit.sh lines 154–156); filled to standard output with the longest values (40, 7 and
    13 characters, three-digit counts): the widest filled line 116 (line 57), the widest line 118 (line 21), none
    over 118, no tab, one final blank line.

41. **The message template, `kit/b/msg.tmpl.txt`.** CONFIRMED. Equal to `cw/b/parts/msg_tmpl.txt` (`cmp`); ASCII
    and no slash (`grep -c`: 0 and 0); {{A-SHA}} and {{R-SHA}} on line 3; the attribution line last; its claims as
    the template's, save item 16's wording and item 8's grant.

### The battery file (§1.A.6)

42. **`kit/run/battery_lines.txt`.** CONFIRMED. 176 lines, 175 `[PASS]`, 0 `[FAIL]`; line 174 the coverage line;
    equal to lines 2–177 of `kit9/raw/analyze_out.txt`, to lines 3229–3404 of `cw/r/out/2026-12-06_s-r_windows.txt`
    and to lines 2–177 of kit4's `ganlout_out.txt` (`cmp`).

### B. The prediction

43. **B.1, re-derived.** CONFIRMED. Two `sed` substitutions over `ganl/kit4/gout/G-ANL-s.json` to standard output
    (kit8's package digest to kit9's, kit8's `schema.py` sha256 to R's), `cmp` with the predicted file: equal; each
    old value found once (`grep -c`: 1 and 1).

44. **B.2, field by field.** CONFIRMED. The analyzer's path and digests: its bytes (`ANL_SHA`, asserted by
    `check`); the spec's: the committed spec, pinned in b4; `imports`: the committed `n/schema.py`, R's
    `s/schema.py`, and `package_sha256_of` over the eleven `*.py` of `valence_core/s` (b4 lines 1384–1400); the
    battery's counts and coverage: b4's code over that package, the same 176 lines over kit8 and kit9; the tuple
    fields, reachability, `code_forms_sha256`, readings and `basis`: b4's constants. No field holds a time, host,
    absolute path, pid or environment value.

45. **B.3, the INVOCATION mask on real paths.** CONFIRMED. In the repository's root the builtin glob `jl*` counts
    1, in a subshell; no link on the way to the interpreter (`[ -L ]` on each part; `pwd -P` equal to the logical
    path); `mask` turns the real line into exactly `after`'s line-75 string; kit9's window printed the same form.

46. **B.4, the failure path.** CONFIRMED. Other bytes or lines fail `after` (lines 71–84), leaving no `after.txt`;
    `bfill` then refuses (commit.sh line 131); nothing is staged and the ignored artifact stays for the seat; the
    bad-artifact log shows `after` failing at line 178 and `b-fill` refusing.

### C. The scripts

47. **`kit/lib.sh`.** CONFIRMED. `kit_ok`; `tracked_clean` (item 9); `is_stage`: the no-rename name-status equal to
    `expected_status.txt` and each path's blob its source's; `bound_clean`: b4's form over the eleven `BOUND`
    paths; `mask`; `abbr` by `cut`; it writes nothing.

48. **`kit/commit.sh`.** CONFIRMED (risks 1, 4, 7 and 9). Each mode's chain; `place`: tracked clean, A paths absent
    with their folders present (the artifact present, the predicted bytes), M paths tracked with HEAD's blob the
    base's and no line deleted, copies `cmp`-equal, the count; `gate`: nothing staged, B's single `??` line, the
    staged set and blobs, no other tracked change, residues 0, the message ASCII, slash-free, placeholder-free,
    attribution last, the parent's full hash on one line; `verify`: the chain, the message by `cmp`, residues 0;
    `bfill` as item 23. Tree changes: `place` copies, `gate` stages, `bfill` writes only in the kit.

49. **`kit/run.sh`.** CONFIRMED (risks 5, 6, 8 and 10). Modes as items 9–11; tree changes: `check` makes
    `cw/run/raw` and `cw/run/tmp` and writes two files; `run` writes four files there and, by b4,
    `data/s/gates/G-ANL-s.json`; `after` writes its files there.

50. **`kit_build.sh`.** CONFIRMED (risk 2). Copies by input name, refusing what exists; checks the 17 hand-placed
    files and the six drafts against `package.sha256`; `entry_ok` (the dated bullet, widths, tab, one final blank
    line); splices each entry after line 23, no line deleted; a source for every stage path but B's out raw and
    RESULTS.md; then writes and checks `kit.sha256` by a pruned `find`. No git, no interpreter.

51. **The kit's placed files.** CONFIRMED. `cw/kit`'s 23 hand-placed files equal F's `kit/` (`cmp`); the six drafts
    match `package.sha256`; `kit/a/src/scripts/s_analyze.py` is b4 (`a3708492…d593`); `kit/r/base/RESULTS.md` and
    `kit/b/base/.gitignore` are HEAD's blobs (`git hash-object --path=…` against `git rev-parse HEAD:<path>`), the
    first's line 22 "## Log — Phase 2" and line 23 blank; the predicted artifact `5b8de892…c9b6`; `paths.txt` and
    `expected_status.txt` tab-separated, in one order, with final newlines.

52. **Guard words and the interpreter in argv.** CONFIRMED. No guard word in the four scripts but commit.sh line
    150's bracketed pattern; the venv's folder is reached by the builtin `cd` through `jl*`, so no program's argv
    holds its name; the interpreter's own argv is `./` and its name, `-I -B`, the analyzer's path and `ganl`;
    `pgrep -f` takes a bracketed pattern.

### D. The tests

53. **`test/test_kit.sh`, `fake_ganl.sh`, `fake_invocation.txt`, the two logs.** CONFIRMED. A stand-in repository
    from the base's 22 files; the kit's copy patched (paths, three hashes, the probe line to `true`, the run line to
    `fake_ganl.sh`) and re-manifested; the window's steps in order, then five refusals. The fake prints a stand-in
    INVOCATION (a venv folder `jlx`), the battery file and the PASS line with the written file's sha256. The ok log:
    every step PASS and the five refused; the bad-artifact log: `after` FAIL at line 178, `b-fill` refused.

54. **`test/width_fixtures.sh` and `test/width-fixtures/`.** CONFIRMED. Nine fixtures (118 and 119 ASCII, 118 and
    119 with a multibyte character, link-only, link-only in parentheses, a prose link, a tab, a clean line);
    `expected` equals `got` (`cmp`). Observation 4.

### E. The sweep

55. **`sweep/calls_v2.txt` against J.** CONFIRMED. `extract_v2.sh` read; its extraction over J lines
    140134–144860, redone to standard output, equals the file (`cmp`); 530 rows: 346 Bash, 106 Edit, 35 Write, 30
    Read, 8 `update_plan`, 3 Agent, 2 `wrap_up`.

## Risks to the window

1. No check catches an unfilled `[[…]]` in the entry: `bfill`'s pattern is `{{…}}` only (commit.sh lines 137 and
   160), `entry_ok` has none, and the gate looks for `[[` in the message only (line 102). A line after commit.sh
   line 160 asserting a zero count of `\[\[[A-Z-]+\]\]` in `$ent` closes it (it does not match L49's `[[ -x`).
2. `kit_build.sh` builds `b/entry.tmpl.md` from `cw/b/parts/entry_final_tmpl.md` (absent at this check), not from
   F's template; nothing asserts that the two differ only at L118–120. A `diff` with that expectation closes it.
3. The tests ran on the template before its departures (127 lines, "[[DEPARTURES]]" replaced by a provisional
   line); L127–175 have not been through `bfill` or `entry_ok`. Measured here they pass both (item 40); a
   provisional test on the final template would exercise them.
4. `b-fill` is one-shot: it refuses once `cw/kit/b/fill` or a filled source exists (lines 128–129), so a failure
   after line 141's `mkdir` needs a cleanup in scratch, a departure for the seat.
5. A stray untracked `*.py` in `valence_core/s` would pass `check` (tracked state and the manifest's 12 files
   only) but change b4's `s_package_sha256` (it globs `*.py`), so `after` would fail after the canonical artifact
   is written. None is there now (a bare `git status --porcelain`: 0 lines under `valence_core/s`, `scripts` or
   `data/s`); a count of the folder's `*.py` names against 11 in `check` would close it.
6. What `data/s` holds today is outside my sources; `check` stops on anything but `pool`, before the run.
7. Each commit is typed by hand between its gate and its verify (the test uses `--cleanup=verbatim -F`); a changed
   message is caught only by `verify`, after the commit exists.
8. The INVOCATION line: a resolved or different interpreter path would fail `after` after the artifact is written;
   item 45's checks make it unlikely.
9. `a-gate` passes the base as the parent (line 195), so commit A's message must name the base's full hash on one
   line; that message is outside my sources.
10. `run.sh`'s `headA` lacks `one_parent`; `a-verify`'s `chain 2` has run before `check`.

## Observations

1. Item 33's list misses two prints of identifiers: row 527 (J line 144836) printed the first sweep extract's last
   three rows, each holding the user's name (in the transcript folder's name) and the session's id; and row 403's
   result printed, after its first row, five rows holding record ids cut short.
2. Code's memo (`cw/b/departures_log.md`) records git forms in the repository beyond item 1's list that item 36's
   text does not carry: `git show c06500f:<path>` of two files into the kit (memo 3, row 49), `git log -1
   --format=%B` (memo 12, row 85), `git log --diff-filter=A` (memo 13, rows 66 and 69) and `git status --porcelain
   --untracked-files=no` (memo 22, row 139). L128–129 reads as listing those Code knows of; whether each is a
   departure is the seat's.
3. L89–90: the seat's §2.4 (its raw's line 37) accepted the readings "as declared, strikable until LOCK-s v1.0";
   the template keeps only the first half.
4. `width-fixtures/got` keeps only `kit_build.sh`'s verdicts (width_fixtures.sh line 31 empties it per script);
   `commit.sh`'s were compared in the run. The two width programs are the same text (commit.sh lines 163–166,
   kit_build.sh lines 45–48).
5. `kit/r/package.sha256` lists 12 files, `scripts/s_sessions.py` among them, while `s_package_sha256` covers the
   eleven `*.py` of `valence_core/s`; L47's "the package's 12 files at kit9's manifest" is right. All 12 sha256s
   and b4's appear in full in `cw/r/out/2026-12-06_s-r_windows.txt`.
6. The stand-in tests replace run.sh's probe and run lines (test_kit.sh lines 77–79); the real INVOCATION rests on
   item 45's reading.
7. Rows 327 and 407 wrote transcript-derived line numbers into scratch (`cw/a/vc/.hb_lines.txt`,
   `cw/a/ptmp/slip_range.txt`); item 29's text does not name them.
8. 78 of Code's tool calls follow the sweep's last before this check began; L127–131 leaves them to the window's
   request and report.

## Commands run, by kind

- Digests: `shasum -a 256` (the brief, the manifest, named files); `git hash-object --path=`.
- Git, read-only: `rev-parse` of revisions and of `<rev>:<path>`; `log -1` with formats of ids and subjects, with
  `-- <path>`; a bare `status --porcelain`, filtered by grep; the status forms under Departures.
- Reading: the file-reading tool; `sed -n`, `awk`, `cut`, `tr`, `fold`, `sort`, `uniq`, `head`, `tail`, `cat -vet`,
  `wc -l` (and `wc -c`, below), `cmp`, `diff`, `jq` (the artifacts; the transcript as §1.E has it, and beyond it
  as below), grep (the system's BSD grep, by its full path).
- Listing: name-only `ls`; `find` with the prune; one builtin glob count in the repository's root (§1.B.3).
- Arithmetic by `jq -n`. Once, the app's task-stop tool (Departures 6). No interpreter, no script, no network;
  nothing written.

## Departures

1. Before reading the brief, one `shasum` over four guessed paths of it; none existed, nothing was read.
2. One print of line 1 of kit9's and kit4's `analyze_out.txt`, masked for the home and scratch prefixes only, showed
   the venv folder's name, which §1.B.3 lets me learn only by the glob's count; later prints masked the folder.
3. The interpreter's bare name in one command's text (a `[ -x … ]` path, a `printf` format, a `grep -x -F`
   pattern); nothing invoked it.
4. `git status` beyond the bare form, read-only, in the repository: `--porcelain --untracked-files=no`,
   `--porcelain -- <path>`, and `--porcelain --ignored -uall` over `valence_core/s` and `scripts` (it printed
   ignored cache files' names).
5. The transcript beyond §1.E: `wc -l` of J; the record type of three records that are neither assistant records
   nor a named call's result (J lines 142069, 142942, 143306); and the results of about 45 calls that no item
   names, read while locating those the items name (the three Agent calls among them, for item 33's id); counts
   and masked fragments printed.
6. One loop over an unsplit list (zsh) ran a grep with an empty id over J and fed every line to `sed` and `jq`
   under a filter that printed nothing; past the time limit the app moved it to the background with an output file
   of its own, which I did not open; I stopped it with the task-stop tool.
7. One grep of mine, too wide, printed five of row 403's past result rows holding record ids cut short, in tool
   output only.
8. Uncertain, as Code's item 10: `wc -c` of scratch files (the predicted artifact, the width fixtures, kit8's and
   kit9's stderr files) and `[ -s ]` tests; none under ckpt or reports.

## Code's dispositions

### Report B, the kit and the entry template

Each applied finding was re-read at its source before it was applied: the template's and the message template's
lines and the kit's scripts by reading, the sweep's rows by `sed -n` (cut short), commit R's windows raw by `grep -n`
and `sed -n`, and commit A's message by `grep -n -F`; the two new checks of risks 1 and 5 were run on stand-ins. The
report's line numbers ("L n") are the frozen template's (`cw/b/vc/frozen_v1/entry_tmpl.md`, `625335a2…fe06`, 176
lines) and the frozen kit's; the template's changes since are named by its bullets, and the kit's by script.

- **Item 8 (NOT CHECKABLE):** applied in part: the template names the coordinating session's message as whole in
  commit R's windows raw (its lines 3967–3986, item 3 at line 3985). The grant is not yet made: the window's
  request follows this raw, and nothing is committed without the grant; the template and the message state it as
  it will stand when commit B is made.
- **Item 9 (IMPRECISE):** applied as proposed (the `check` sub-bullet: "no tracked change and nothing staged").
- **Item 11 (IMPRECISE):** applied as proposed, both corrections (the `after` sub-bullet).
- **Item 15 (IMPRECISE):** applied as proposed (the artifact's bullet).
- **Item 16 (IMPRECISE):** applied as proposed, in the template and in the message template's line 3.
- **Item 24 (IMPRECISE):** applied as proposed ("How this entry was made").
- **Item 29 (IMPRECISE):** applied as proposed, both corrections, with observation 7's two files in the same
  sentence (the departures' bullet on the transcript).
- **Items 34, 35 and 38 (IMPRECISE):** applied as proposed (the departures' bullets on the long listing, the globs
  and the rows uncertain).
- **Item 36 (IMPRECISE):** applied as proposed, after observation 2's forms (the departures' bullet on git).
- **Risks:**
  - 1: applied: `commit.sh`'s `b-fill` now asserts, after its placeholder check (its line 161), that no token of
    the template's double-bracket form is left in the filled entry, by the report's pattern with digits added, as
    the double-brace pattern has them. On stand-in lines it counted one token, and none in a shell test's double
    brackets or in a plain line. The template's "How this entry was made" says so.
  - 2: to be closed before the window's request, which reports it: a `diff` of the joined template and the filled
    one (`vc_fill.sh`'s output, which `kit_build.sh` copies), the values-check bullet's three placeholder lines
    alone changing. The template's other changes since the check are those this list names.
  - 3: to be closed before the window's request, which reports them: the stand-in tests on the final kit, its
    template included, the ok and the bad-artifact runs.
  - 4: no change: a failure after `b-fill`'s `mkdir` stops the window there; any cleanup it needs goes to the
    coordinating session first, as a departure for the seat.
  - 5: applied: `run.sh`'s `check` counts the `*.py` names in `valence_core/s`, hidden ones included (bash's
    `dotglob` and `nullglob`, in a subshell; no program's argv holds the glob), and refuses any count but eleven,
    before the run. On a stand-in folder, eleven passed and eleven beside a cache folder passed; a hidden twelfth,
    a plain twelfth and ten were refused. The template's `check` sub-bullet says so.
  - 6: no change: `check` asserts what `data/s` holds, in the window, before the run.
  - 7: no change: each commit is `git commit --cleanup=verbatim -F` of the kit's message file, as in the tests;
    the request quotes the three commands; a changed message stops the window at that commit's `verify`.
  - 8: no change: `after` asserts the INVOCATION line, and `b-fill` asserts it again in the out raw.
  - 9: checked: commit A's message names `c06500f`'s full hash on one line, its line 3 (`/usr/bin/grep -n -F`).
  - 10: no change: `a-verify`, the window's eighth call, runs `chain 2` before `check`, the ninth, whose `headA`
    asserts `HEAD~2` and each commit's paths and blobs.
- **Observations:**
  - 1: applied (the departures' bullet on prints of identifiers).
  - 2: applied: the departures' bullet on git lists those forms, "recorded in Code's memo, for the seat to class".
  - 3: applied as suggested (the `basis` bullet).
  - 4 to 6: no change: the `got` file keeps `kit_build.sh`'s verdicts by design, and the two width programs are
    the same text; the `check` sub-bullet's 12 files are the manifest's, as the observation reads them; the real
    INVOCATION line is asserted in the window (risk 8).
  - 7: applied with item 29.
  - 8: no change: Code's calls after the sweep go to the window's request, as the departures' head says.
- **Code's own, after the check:** the lines of risks 1 and 5, and `run.sh`'s header comment on its `check`;
  `vc_fill.sh`'s last check narrowed from any two opening brackets to the token form, since the template's run line
  holds a shell test in double brackets (that tool had not run on this template before); the template's `check`
  sub-bullet and "How this entry was made", as above. No blind check has read these changes.
- **Departures:** B's eight, as its report gives them; the values-check bullet carries them.
