# s — G-ANL-s: the blind values-checks of the entry and its raws (code → design)

*n-build, assembled in scratch by `build_vcraw.sh` (no interpreter but `shasum`). Blind values-checks ran on the
drafts as frozen in `ckit/vc/frozen_v1/`, whose manifest (`checked_v1.sha256`, `968a07f2…122c`) names ten files:
A, of the RESULTS.md entry's draft; B, of the windows raw, the review raw, their five parts and their two
builders. A second pass, C, checked every edit made after that freeze, on the drafts frozen again in
`ckit/vc/frozen_v2/` (`checked_v2.sha256`, `e3ad3af4…c0f7`, 18 files: the ten, the call record E3 changed and its
earlier form, the two reports, the dispositions, the head, the builder of this raw and a trial build of it). A
third pass, D, checked every edit after the second freeze, on the drafts frozen in `ckit/vc/frozen_v3/`
(`checked_v3.sha256`, `99c95ef3…7f51`, 21 files: the second freeze's but the call record's earlier form, report
C, `extract_report.sh`, which took report C out, and the two messages E5 rests on). Each subagent ran with no
interpreter but `shasum` and `jq`, and nothing ran on a model.*

Each report is as returned, byte for byte and unwrapped. The Write tool refused the first two subagents' report
files, so each came back as text, and C and D were asked to return theirs as text between two marker lines (B
had added its own). Code wrote each out from the session's transcript with `jq`, two ways that agree byte for
byte: the hand-back's plain report field, and its message, in which the app indents each line of the subagent's
text by two spaces (taken off with `sed`). Left out: the cover note before each report, which restates at least
its head line (and, in B's case, names a local path); the app's lines around each message; and the marker lines
(A's report has none: it runs from its title line to the end of its hand-back). Report A's lines run past 118
code points in 162 places, as returned. Code's dispositions follow the reports.

## R1. Report `report_A_v1`, as returned

# G-ANL-s entry draft — blind values-check A, v1

**151 items: 140 CONFIRMED, 6 IMPRECISE, 2 FAIL, 3 NOT CHECKABLE; 14 observations.**

The draft is `ckit/vc/frozen_v1/parts/entry.md`, 218 lines, sha256 `073e1a3e…c69b`. It equals in full (compared in the shell) the first line of `ckit/vc/checked_v1.sha256`.

"Lnn" means a line of the draft. The 21 `[[FILL-…]]` placeholders are skipped, as the brief says, together with the text that only describes what will fill them. One factual clause inside a placeholder (`.gitignore:440`, L149) was checked anyway (item 120).

Names used:
- v0.2 = `PROPOSAL-s-operant-in-bk-apparatus-v0_2.md`.
- block v3 = `results/raw/2026-12-02_s-ganl_code-to-design_prebuild.md`.
- the order note = `results/raw/2026-12-03_s-ganl_code-to-design_order.md`.
- The three routing raws are under `results/raw/`.
- b1 and b2 = `b1/scripts/s_analyze.py` and `b2/scripts/s_analyze.py`.
- "the windows raw" and "the review raw" = the two files in `ckit/vc/frozen_v1/`.
- Other scratch files go by their G-relative names.

Hashes are abbreviated with `cut`; arithmetic is done with `jq -n`.

## Corrections at a glance

- Item 47 (L59–60), IMPRECISE: the mutation children's `TMPDIR` and how they were invoked.
- Item 82 (L106–107), IMPRECISE: what the review raw §6 holds.
- Item 85 (L110–111), IMPRECISE: "one fixture for each condition".
- Item 90 (L116–118, L187–188), IMPRECISE: the expect's form and what is stripped.
- Item 95 (L121–122), FAIL: m13's 25 characters match only its own cell's check.
- Item 97 (L124–126), IMPRECISE: m65 is missing from the list.
- Item 100 (L127), IMPRECISE: m11, m48, m51 and m55 are missing from the list.
- Item 137 (L182–184), FAIL: the quotation from b2 is not in b2.

## Items

### The draft as a file

1. **Manifest:** the draft's sha256 equals the manifest's first line. CONFIRMED (`073e1a3e…c69b`, compared in full).
2. **Width:** every line is at most 118 code points. CONFIRMED: `LC_ALL=en_US.UTF-8 /usr/bin/grep -c -E '^.{119,}'` gives 0. The widest line is 117.
3. **No local path, name, id, email or clock time:** no absolute local path, user or session name or id, email address or clock time. CONFIRMED:
   - none of `/Users/`, `/private/`, `/home/` or `~/` occurs;
   - the only `/tmp` is in the relative path `kit2/tmp`;
   - nothing has an email form or an h:mm form.
4. **Hash forms.** CONFIRMED:
   - one full sha256 (L26);
   - 24 hashes in first-8…last-4 form;
   - no other hex run of 8 characters or more.

   Commit ids appear in 7-character form: `aabcb47` three times, `b6ea27f` and `1641948` (observation 14).
5. **Unfinished text.** CONFIRMED:
   - 21 placeholders on 17 lines, all with distinct names; the two that span lines (L28–30 and L146–150) are closed;
   - no TODO, TBD, XXX or "???";
   - no other unfinished text.

### Head (L1–7)

6. **L1, "PROPOSAL-s v0.2 §3 G-ANL-s, §8 step 6".** CONFIRMED:
   - §3 starts at v0.2 line 66 and names G-ANL-s at line 72;
   - §8 starts at line 127, and step 6 is line 132, "6. G-ANL-s (649 tuples).".
7. **L1–2, the routing of 2026-11-30, section S item 4, "[go to LOCK-s v0.1]".** CONFIRMED: `2026-11-30_s-refcheck-answers_pi-routing.md` line 18.
8. **L2–3, 2026-12-02, section S item 4 of both routings: "[go to LOCK-s v0.1, as routed]" and "[go on, as routed]".** CONFIRMED: `2026-12-02_s-gpool-read_pi-routing.md` line 19 and `2026-12-02_s-build-read_pi-routing.md` line 20.
9. **L3–4, `scripts/s_analyze.py` is new, `0990e3e8…728e`, 4,321 lines.** CONFIRMED:
   - `cut` of b2's sha256 gives that hash;
   - `wc -l` gives 4321;
   - `git ls-files -- scripts` at HEAD (`aabcb47`) lists no `s_analyze.py`.
10. **L4–5, the run of record is `data/s/gates/G-ANL-s.json`.** CONFIRMED as the path (b2:71, `GANL_REL`). The commit itself is future.
11. **L5, 162 of 162 in battery window 2.** CONFIRMED: `kit2/raw/analyze_out.txt` ends "162/162 s_analyze battery checks pass".
12. **L5–6, all 78 mutants killed, the null mutant passing.** CONFIRMED: the last line of `kit2/raw/mutate_out.txt`; `kit2/runs/summary.json` (m00 PASS, 78 KILLED).
13. **L6–7 (and L214), no model ran and nothing of the s package is locked by this commit.** CONFIRMED:
    - every Python run was the model-free battery, a test `ganl --out`, or the harness's batteries (both steps files; `ckit/steps_calls.jsonl`);
    - LOCK-s v0.1 is v0.2 §8 step 7, a later step.

### The authority (L10–23)

14. **L11–14, the 2026-11-30 quote and its raw's path.** CONFIRMED: verbatim at line 18.
15. **L15–19, the quote from the read of G-POOL (s).** CONFIRMED: verbatim at line 19.
16. **L20–23, the quote from the read of the BUILD.** CONFIRMED: verbatim at line 20.

### The file (L25–43)

17. **L25–26, the full sha256.** CONFIRMED: equal in full to b2's.
18. **L26–28, b2 built in Code's scratch on block v3's readings; block v3 is `cf6c90a0…953d`, 389 lines.** CONFIRMED. Block v3 line 294: "The build goes on in Code's scratch on these readings".
19. **L28, "each pending the seat".** CONFIRMED: block v3 lines 42 and 294 ("each marked *pending the seat*").
20. **L31, `--selftest` runs the battery, model-free, with no artifact.** CONFIRMED: b2:4261.
21. **L31–32, `ganl [--out DIR]` runs the battery, then writes `data/s/gates/G-ANL-s.json`, write-once.** CONFIRMED: b2:4263–4264 and b2:2337.
22. **L32–33, `not-run --record R [--out DIR]` writes a NOT-RUN record's output.** CONFIRMED: b2:4265–4268.
23. **L33, `verdicts` writes VERDICTS and secondaries, or the NOT-RUN.** CONFIRMED: b2:4269–4270.
24. **L31 and L33–34: "in n's forms"; of record only from the committed analyzer; an `--out` outside the repository is a test run.** CONFIRMED:
    - `scripts/n_analyze.py:6791`, `:6794` and `:6798` define the same three subcommands;
    - b2's `--out` help reads "a test directory outside the repository (never of record)" (b2:4264, 4267–4268, 4278–4279);
    - block v3 lines 284–285 say the same.
25. **L35, "canonical-uncommitted", exit 2.** CONFIRMED: b2:2319–2326.
26. **L35–36, unless the analyzer and its ten bound files are each committed as they stand.** CONFIRMED: `committed_problems` (b2:2222) runs over the analyzer and `BOUND_RELS`.
27. **L36, checked again after the battery: "the code moved", exit 4.** CONFIRMED: b2:2350–2352.
28. **L36–39, the ten `BOUND_RELS`.** CONFIRMED: b2:2297–2299 holds exactly the ten listed.
29. **L40, 162 checks (`EXPECTED_CHECKS`) and 148 required coverage ids.** CONFIRMED:
    - b2:4214;
    - `REQUIRED_COVERAGE` (b2:4192–4210);
    - window 2's test artifact has 148 `battery.coverage_ids`.
30. **L40–41, 649 tuples and 1,486 evaluations.** CONFIRMED: the artifact's `tuple_space` holds 649 and 1486; 648 + 1 = 649 and 27 × 11 × 5 + 1 = 1486 (`jq -n`).
31. **L41–42, the battery passes only if every check passes, the count equals `EXPECTED_CHECKS` and every id is reached.** CONFIRMED: b2:4250 (`n_ok == n and n == EXPECTED_CHECKS and not unreached`).
32. **L42, v2:72, "a skipped assertion a failure".** CONFIRMED: verbatim at v0.2 line 72.
33. **L42, `--selftest` exits 0, otherwise 4.** CONFIRMED: b2:4281–4282.
34. **L43, `CODE_FORMS_SHA256` `59df45a4…fa58`, n's form.** CONFIRMED: b2:555 (abbreviated with `cut`); n's own pin is at `scripts/n_analyze.py:3546`.

### The build, in order (L44–49)

35. **L44, each Python run was in a window the coordinating session granted on `aabcb47`.** CONFIRMED:
    - line 1 of `ckit/msgs/w1_grant.txt` and of `w2_grant.txt` reads "GRANTED on aabcb47";
    - both steps files set `BASE` to it.
36. **L45, b1: `e1caf2a6…2c0e`, 4,012 lines, 152 checks; window 1 (PI date 2026-12-02): 152 of 152.** CONFIRMED (windows raw lines 5 and 369; `kit1/raw/analyze_out.txt`).
37. **L46, review r1: BUG 1, RISK 6, NIT 4, 60 mutants.** CONFIRMED: `review1/review_r1.md`; `review1/mutants_r1.json` (60 entries).
38. **L47, b2 is a new file, b1 was never edited; 162 checks.** CONFIRMED: b1's sha256 equals both `kit1/drafts.sha256`'s and the b1 hash review r2 cites.
39. **L48, review r2: 0 defects and 4 notes; b2 unchanged.** CONFIRMED:
    - `review2/review_r2.md` line 10;
    - `review2/dispositions_r2.md` ("b2 stands unchanged");
    - b2's sha256 equals `kit2/drafts.sha256`'s.
40. **L49, window 2 (PI date 2026-12-03): 162 of 162 and the mutation pass.** CONFIRMED (windows raw lines 5 and 932).

### Battery window 1 (L50–60)

41. **L50–51, `kit1/steps.sh` `859fddaf…e1d3` (64 lines) and `kit1/drafts.sha256` `172056a0…fe07`.** CONFIRMED.
42. **L51–52, the overlay: `aabcb47`'s `valence_core/` and v0.2 by `git archive`, plus the draft.** CONFIRMED: the steps file's `place` mode.
43. **L52, `place 1` and `check 1` ran before the request, with no interpreter.** CONFIRMED: `ckit/extra_calls.jsonl`; `ckit/msgs/w1_request.txt` lines 13–14.
44. **L52–54, each step was its own call, the last two in the background, each end-waited.** CONFIRMED:
    - `ckit/steps_calls.jsonl`: check 1 in the foreground, analyze 1 and ganlout 1 in the background;
    - `ckit/notices/` holds one end notice per background step.
45. **L55–56, `analyze 1`: "152/152 s_analyze battery checks pass" after its indent, exit 0, 17 s, stderr empty, raw `33a91d77…cf14` (154 lines).** CONFIRMED. The indent is two spaces; the err file is empty.
46. **L57–58, `ganlout 1`.** The claims: "G-ANL-s: PASS", exit 0, 17 s, stderr empty; raw `5ffff935…1e06` (155 lines), its lines 2–154 equal to `analyze 1`'s; artifact `9ef3bf33…38ea` (223 lines), never of record. CONFIRMED: `cmp` of the line ranges; the artifact sits in the test folder `kit1/gout/`.
47. **L59–60: "In both windows the Python was the venv's, reached by a builtin `cd` through a glob in a subshell and run as `nice -n 19 ./python -I -B`, with `TMPDIR` the kit's."** **IMPRECISE.**
    - This is true of each step's own invocation (`kit2/steps.sh:59`, `:64`, `:69`, and window 1's file alike): `( cd "$R"/<glob>/.venv/bin && TMPDIR="$K/tmp" nice -n 19 ./python -I -B … )`.
    - In `mutate 2`, though, the 79 batteries ran as children of the harness, as `./python -I -B <copy>/scripts/s_analyze.py --selftest`, each with `TMPDIR` set to its own `runs/<id>/tmp`. Sources: `kit2/mutants.py:29–31`; `kit2/steps.sh:15`, which says "TMPDIR the kit's (each mutant's child: its own runs/<id>/tmp)".

    Proposed: "In both windows the Python was the venv's, reached by a builtin `cd` through a glob in a subshell and run as `nice -n 19 ./python -I -B`, with `TMPDIR` the kit's; in `mutate 2` each mutant's battery ran as the harness's child `./python -I -B`, with `TMPDIR` its own `runs/<id>/tmp`."

### Review r1 (L61–72)

48. **L61, "(the review raw, §1 and §2)".** CONFIRMED: the review raw's "## 1. Review r1, of draft b1" (line 51) and "## 2. Code's dispositions of review r1" (line 1097).
49. **L61–62, blind, by a subagent with no interpreter, of b1 against v0.2, block v3, the committed s package and n's analyzer.** CONFIRMED: `ckit/msgs/r1_prompt.txt`; `review1/brief_r1.md` §2 and §6.
50. **L62–63, the counts and the nine likely survivors (m19, m21, m27, m32, m39, m41, m52, m58, m60).** CONFIRMED: `review1/review_r1.md` line 31.
51. **L63–64, B1 and R1–R5 applied; R6, N2 and N4 in part; N1 and N3 declared, not applied.** CONFIRMED: `review2/dispositions_r1.md` §1.
52. **L65–66, B1 (low) and its fix.** CONFIRMED:
    - `review_r1.md` line 59: "B1 -- BUG (low): the TAU/4 row names arms and pairs it did not empty";
    - the fix is in b2's `arm_status` docstring, b2:280–282.
53. **L67, R1.** CONFIRMED (`review_r1.md` line 92; the dispositions say APPLIED).
54. **L67–68, R2.** CONFIRMED (line 121; APPLIED).
55. **L68–69, R3.** CONFIRMED (line 140; APPLIED).
56. **L69–70, R4.** CONFIRMED (line 164; APPLIED).
57. **L70–71, R5.** CONFIRMED (line 190; APPLIED).
58. **L71–72, R6: every path reached but two, declared below.** CONFIRMED (line 219; APPLIED IN PART).

### Draft b2 (L73–77)

59. **L73, b2 is `0990e3e8…728e`, 4,321 lines.** CONFIRMED (as item 9).
60. **L73–75, 152 checks become 162, with ten new coverage ids.** CONFIRMED: the set difference of the two test artifacts' `battery.coverage_ids` is exactly the ten, with none removed (138 + 10 = 148).
61. **L75–76, the nine widened checks.** CONFIRMED: `review2/dispositions_r1.md` lines 97–99 list exactly these nine, and each id occurs in `review2/diff_b1_b2.txt`.
62. **L76, IN-GREAD-BIND breaks 11 bindings, each once.** CONFIRMED: b2:3423 and :3426 ("each of {len(binds)+4} bindings"); the printed check reads "G4: each of 11 bindings, broken once, is found".
63. **L76–77, the diff is 878 lines (the review raw, §3).** CONFIRMED: `wc -l`. §3 starts at line 1206, and its body equals the diff's lines 3–878 (header lines: observation 4).

### Review r2 (L78–85)

64. **L78, "(the review raw, §4 and §5)".** CONFIRMED: lines 2091 and 2407.
65. **L78–79, blind, by a subagent with no interpreter, of the diff with b2 whole, hand-traced: 0 defects and 4 notes.** CONFIRMED: `review_r2.md` lines 3 and 10.
66. **L79–80, every new check traced to a pass, none vacuous, no b1 check changing outcome.** CONFIRMED: `review_r2.md` lines 10–12 and 227 (observation 6).
67. **L81, N1: CORE-STREAMS' `moved` half went to the run, and the check passed in `analyze 2`.** CONFIRMED: the check (b2:2729, one conjunction of `same` and `moved`) is `[PASS]` at line 94 of `kit2/raw/analyze_out.txt`.
68. **L82, N2 settled by tool: b2's pin equals window 1's artifact's in full.** CONFIRMED: b2:555 equals the `code_forms_sha256` of `kit1/gout/G-ANL-s.json`, and of window 2's artifact, compared in full.
69. **L83, N3: one of RD-CROSS's four new cases is a regression guard; noted.** CONFIRMED: `review_r2.md` N3; `dispositions_r2.md`.
70. **L84–85, N4 settled by reading `valence_core/s/runner.py` at `aabcb47` (:122, :137, :465–466 against b2:1581, :1551, :1607).** CONFIRMED:
    - the runner's blob at `aabcb47` equals the working tree (`git rev-parse` against `git hash-object`);
    - runner.py:122 `batch = self.evaluate(rec["arm"])` matches b2:1581 `batch = evaluate(r["arm"])`;
    - runner.py:137 and b2:1551 hold the same `at_arm` union;
    - runner.py:465–466 (the tail read only where `tile_reads`) matches b2:1607 (`evaluate(None) if tail and tile["reads"]`).

### Battery window 2 (L86–102)

71. **L86–87, every kit file was named to the coordinating session by sha256 before the grant.** CONFIRMED: all six full sha256s occur in `ckit/msgs/w2_request.txt`.
72. **L87–89, the six kit files.** CONFIRMED (`cut`, `wc -l`, `jq length`):
    - `steps.sh` `f95c671c…7ce6` (80 lines);
    - `drafts.sha256` `43f0ef24…46fc`;
    - `kit.sha256` `5d47ea40…c401`;
    - `mutants.py` `7768ed9b…45d6` (90 lines);
    - `mutants.json` `0b240282…206c` (79 entries);
    - `check_mutants.sh` `f3b4c8fe…4739` (44 lines).
73. **L89–90, five steps, each its own call, the last three in the background, each end-waited.** CONFIRMED: `ckit/steps_calls.jsonl`; `ckit/notices/`.
74. **L91–92, `place 2` ("PASS: overlay_2 placed") and `check 2` (the checker's line, then "PASS: check overlay_2").** CONFIRMED: `ckit/steps_results.jsonl`; `kit2/steps.sh:41` and `:50–51`; the last line of `kit2/tmp/check_mutants.txt`.
75. **L93–94, `analyze 2`.** The claims: "162/162 …" after its indent, exit 0, 18 s, stderr empty; raw `b9ff3050…d4a2` (164 lines), 162 `[PASS]` and 0 `[FAIL]`. CONFIRMED.
76. **L95–96, `ganlout 2`.** The claims: "G-ANL-s: PASS", exit 0, 18 s, stderr empty; raw `02a7ba2e…b0cc` (165 lines), its lines 2–164 equal by `cmp`; artifact `9c65316b…f9a0` (233 lines), never of record. CONFIRMED.
77. **L96–99, window 2's artifact against window 1's.** CONFIRMED by a `jq` comparison of every leaf value:
    - Differ: only `analyzer.sha16`, `analyzer.sha256`, `battery.checks_pass`, `checks_total` and `expected_checks` (152 → 162), and `battery.coverage_ids` (the ten added).
    - Equal: the verdict PASS, `sets_sha256` `05010649…ffd5`, the reachability, `tuple_space` (649, 1486), the readings, `code_forms_sha256`, the imports and the spec.
78. **L100–101, `mutate 2`.** The claims: its line, exit 0, 1469 s, stderr empty; raw `36186986…b506` (80 lines); `runs/summary.json` `9cd3c697…b049` (982 lines). CONFIRMED.
79. **L101–102, a 60-minute cap timer, stopped after the pass ended, never fired.** CONFIRMED (windows raw §5.2):
    - the timer is `sleep 3600; …`, stopped by the app's TaskStop after the pass;
    - its output file holds an empty line and the app's "[killed]", never the timer's own message.

### The mutation pass (L103–138)

80. **L104, m00 with no edit, then m01–m78.** CONFIRMED: the ids in `kit2/mutants.json` are in that order, and m00's `file` is null.
81. **L104–106, the merge.** The claims: review r1's 60 after m00 make `mutants_on_b1.json`; the delta replaces m09 (for B1), moves 28 expects and appends m61–m78; one `jq` program merges them byte for byte. CONFIRMED:
    - `mutants_on_b1.json` holds 61 entries, and its `.[1:]` equals `review1/mutants_r1.json`;
    - the delta's keys are `replace` (m09, now a CORE-TAU4-ABSENT expect), `expect` (28 ids) and `append` (m61–m78);
    - the merge program, run again on the two inputs, is `cmp`-equal to `kit2/mutants.json`.
82. **L106–107, "(the review raw, §6, with all three)".** **IMPRECISE.**
    - The review raw §6 holds the delta (169 lines) and `mutants.json` (555 lines) whole.
    - It holds `mutants_on_b1.json` only as its m00 plus the sentence "m00 followed by review r1's 60 entries unchanged (checked by `jq` at assembly)" (its lines 2450–2460).
    - Review r1's 60 are whole in §1 (`review1/mutants_r1.json`, 422 lines, from line 670).

    Proposed: "One `jq` program merges them into `mutants.json` byte for byte (the review raw, §6: the delta and `mutants.json` whole, `mutants_on_b1.json` as its m00 beside review r1's 60, which §1 holds whole)."
83. **L108–110, the checker's conditions, with no interpreter.** The conditions: m00 first; ids unique; each old text non-empty, unlike its new text, found exactly once in b2, and outside both battery sections. CONFIRMED: `check_mutants.sh` lines 2–9, 21–22 and 30–39 (bash, `jq`, `awk`, `cmp`). See observation 13.
84. **L109–110, §6 is lines 771–1249 and §11 is lines 2549–4254, "model-free" and "on records".** CONFIRMED:
    - b2's banners are at 771 ("# 6. The battery, model-free …"), 1250, 2549 ("# 11. The battery on records …") and 4255;
    - the checker printed the same ranges.
85. **L110–111, "It was run first on three fixture lists, one fixture for each condition (the review raw, §7)".** **IMPRECISE.**
    - What the checker tests: the banners (`:19`), m00 first with no file (`:21`) and ids unique (`:22`). Then, per mutant: the file (`:29`), an empty old text (`:30–31`), a count other than 1 (`:35`), §6 (`:36`), §11 (`:37`), and old equal to new (`:39`).
    - What the three lists give (`kit2/fx/`; outputs in `ckit/fx_results.jsonl` and the review raw §7): a failing fixture for each per-mutant condition, as follows.
      - the file: m08;
      - an empty old text: m09;
      - a count of 0: m02;
      - a count of 14: the second list's m03;
      - §11: m04;
      - old equal to new: m05;
      - §6, three times: the third list's m02–m04 (at the banner, inside, and at the last code line).
    - They also give passing fixtures at §6's edges (the third list's m01, m05 and m06).
    - No fixture fails m00-first, ids-unique or the banners.
    - The first list's m03, labelled `count>1`, gave "ok" on both b1 and b2: its string occurs once, and the review raw §7 says that fixture was wrong.

    Proposed: "It was run first on three fixture lists (the review raw, §7): a failing fixture for each condition on a mutant (the file, an empty old text, a count of 0 and of 14, §11, old equal to new, and §6 at its banner, inside it and at its last line) and passing ones at §6's edges, none for the list's own two (m00 first, the ids unique); then on the list: "ALL OK"."
86. **L111, then on the list: "ALL OK".** CONFIRMED: `kit2/tmp/check_mutants.txt` ends "…; ALL OK" and equals `review2/check_mutants_b2_final.txt` by `cmp`.
87. **L112–113, the harness.** The claims: it copies the overlay per mutant, applies the edit and runs `--selftest` there; a mutant is KILLED on a non-zero exit; the failing checks' names are kept. CONFIRMED: `kit2/mutants.py` lines 6–12, 58, 63–68, 70–71 and 39.
88. **L114, m00 PASS ("exit 0; 162/162 s_analyze battery checks pass").** CONFIRMED: m00's `tail` in `summary.json`.
89. **L114–115, 78 KILLED, 0 SURVIVED, 0 ERROR; every kill exits 4 and names its failing checks.** CONFIRMED: all 78 tails begin "exit 4", and no `killed_by` is empty.
90. **L116–118, with L187–188, the expect's form and the matching.** **IMPRECISE.**

    The draft says: "An expect reads "<coverage id>: <the check's text, at times shortened> (<case>)". With the id stripped, its first 25 characters are found within a kill's text, not at its start". L187–188 repeats "(found within a kill's text, not at its start)".

    **What the expects are.** Of the 78 expects:
    - 37 begin with a real coverage id (one of the 148 in `battery.coverage_ids`) followed by ": ";
    - the other 41 are a check's printed text with no coverage id. Examples: m01 "A3 (held 1): m:159's key function, …", m13 "§5 OPERANT grid (held 7): INC+, A yes, B no -> INSTRUMENTAL", m76 "forms: CODE_FORMS pinned by digest …".

    **Two readings of "the id stripped".** Rerun with `jq`, both give 66 / 5 / 1 / 6 by a substring test.
    - Reading (A) strips everything up to the first ": ". This is the coordinating session's reading (`ckit/msgs/w2_close.txt` line 9: "(id stripped) … A starts-with test gives 33 first and 45 unmatched"). Under A, a start test gives 33 first and 45 not found.
    - Reading (C) strips only a real coverage id. This is what the draft itself describes. Under C, a start test also gives 66 / 5 / 1 / 6, so "not at its start" and the last clause of L122–123 would be false.

    The paragraph's "within a kill's text, not at its start" therefore holds only under A. Reading A strips a prefix that is not an id ("A3 (held 1)", "§5 OPERANT grid (held 7)", "forms") from the 41.

    Proposed, L116–118: "Each kill against its expect. An expect is a check's printed text (41 of 78) or reads "<coverage id>: <the check's text, at times shortened> (<case>)" (37). With everything up to its first ": " stripped, its first 25 characters are found within a kill's text, not at its start: within the first kill in 66 mutants, …". The rest stays as drafted, with item 95's correction.

    Proposed, L187–188: "…, and the expect matching (everything up to the first ": " stripped; found within a kill's text, not at its start), each above."

    If reading C is preferred instead:
    - write "With a coverage id stripped where there is one";
    - delete "not at its start" here and at L187–188;
    - at L122–123 write "The coordinating session, stripping everything up to the first ": ", reproduced these counts only as a substring test.";
    - item 95's sentence then stands as drafted.
91. **L118–119, the counts.** The draft: within the first kill in 66, the second in five (m13, m22, m23, m24, m36), the third in one (m17); six not found (m62, m65, m68, m70, m71, m78). CONFIRMED by a `jq` rerun; readings A and C agree. 66 + 5 + 1 + 6 = 78.
92. **L119, the six are where the expect shortens the check's text.** CONFIRMED:
    - m62 "R5: ... ruled, …";
    - m65 "G4: each of 11 bindings (a median …)";
    - m68 "A9: ... no tau4-emptied cause …";
    - m70, m71 and m78 "the secondary's edges ((…) …)", against the check's "the secondary's edges on a hand-built campaign, …".
93. **L119–120, read by eye: five are the first kill and m71 the second.** CONFIRMED: m62, m65, m68, m70 and m78 match at their first kill. m71's first kill is V-SECONDARY's check, and its second is the expected one. `w2_close.txt` agrees.
94. **L120–121, the expected check is the first kill in 71 mutants and among the kills in 7.** CONFIRMED: 66 + 5 = 71, 5 + 1 + 1 = 7, and 71 + 7 = 78.
95. **L121–122, "m13's 25 characters are found in two grid cells' checks; its match is its own cell (INC+, A yes, B no → INSTRUMENTAL)."** **FAIL** under the matching the paragraph states (reading A, item 90).
    - After the first ": ", m13's 25 characters are "INC+, A yes, B no -> INST".
    - They are found in its second kill, its own cell's check ("… INC+, A yes, B no -> INSTRUMENTAL UNRESOLVED"), and in no other kill.
    - Its third kill, the mirror cell, reads "INC+, A no, B yes -> …".
    - Under A, no expect's 25 characters are found in more than one kill.
    - Two cells' checks are found only under reading C, where nothing is stripped ("§5 OPERANT grid (held 7):" matches kills 2 and 3). But under C the "not at its start" claims fail instead.

    Proposed: "m13's 25 characters ("INC+, A yes, B no -> INST") are found in its own cell's check alone (INC+, A yes, B no → INSTRUMENTAL), its second kill; the mirror cell's check, its third, fails too (below)."
96. **L122–123, the coordinating session reproduced the counts as a substring test; a test at the start of a kill does not.** CONFIRMED for the coordinating session's reading A: `w2_close.txt` line 9, and the rerun gives 33 at the first kill and 45 not found. Item 90 covers reading C.
97. **L124–126, the kills that print their failing cases: "m26, m28–m32, m39–m41, m44, m61, m63, m64, m66 and m67".** **IMPRECISE**: m65 belongs in the list.
    - m65 is an IN-GREAD-BIND expect, one of G4's bindings.
    - Its first kill, "G4: each of 11 bindings, broken once, is found …", ends with the failing-case list ["a median with no steered read of R_A's on disk"].
    - Its expect names that case: "(a median with no steered read of R_A's)".
    - The full list by class:
      - the reader's refusals: m26, m28, m29, m30, m66, m67;
      - the cross-record laws: m31, m32, m63;
      - the report bounds: m39, m40, m41, m61;
      - G4's bindings: m44, m64, m65.
    - Checked one by one, each listed mutant's named case is among its printed cases.

    Proposed: "… and G4's bindings: m26, m28–m32, m39–m41, m44, m61 and m63–m67), …".
98. **L126, m69's fifth value is its named case.** CONFIRMED: m69 prints [0, 0, 4, 4, 'AnlStop']. The check's fifth case is the artifact holding a non-finite number (b2:3653–3660), which is m69's named case.
99. **L126–127, m60's and m73's values ([2, 2, 2, 2]) do not show which part failed.** CONFIRMED.
100. **L127, "m14, m15, m43 and m46 name the check's own list, not a narrower case."** **IMPRECISE** (incomplete). Four more expects name the whole check while their kill prints a bracketed list:
     - m11 (class pairs) and m48 (booleans), as m14 and m15 do;
     - m51 (['takes a Clock cause']) and m55 (["a lock not the identity's"]), as m43 and m46 do.

     Proposed: "m11, m14, m15, m43, m46, m48, m51 and m55 name the check's own list, not a narrower case."
101. **L127–128, m63 fails exactly the three read-1 cases that review r2's N3 says need b2's change, and not the read-2 case b1's law also finds.** CONFIRMED: m63's first kill prints only the three read-1 cases; `review_r2.md` N3.
102. **L129–130, the coverage check is named in 67 of 78.** CONFIRMED (`jq` count over `killed_by`).
103. **L130–131, m02.** The draft: its endpoint rule also fails CALIBRATION's and A6's bars; the bars group raises G2's STOP on C_AB; 145 checks are counted. CONFIRMED:
     - m02's kills are "A4 (held 4): …", "§5 CALIBRATION (held 9) at its bars …", "A6 (held 5) at its bars …" and "bars: group raised AnlStop: STOP: C_AB = 0.3 [0.0, 0.5] …";
     - the STOP's message ends "(G2)" (b2:344);
     - its tail reads "exit 4; 139/145 …".
104. **L131, m71's tercile rule also fails V-SECONDARY.** CONFIRMED: its first kill; its coverage kill lists 'V-SECONDARY' and 'V-SECONDARY-EDGES'.
105. **L131–132, m68's row causes also fail V-TAU4-CAP.** CONFIRMED: its second kill reads "A9 at CAP: the TAU/4 row …", and its coverage kill lists 'CORE-TAU4-ABSENT' and 'V-TAU4-CAP'.
106. **L132, m13's swap also fails the mirror cell and the reachability.** CONFIRMED: its kills are the reachability, its own cell, the mirror cell and the coverage check.
107. **L132–133, m37.** The draft: its verdicts group refuses (its CAP report fails the mutated cap binding), so the count check reads 152 of 162. CONFIRMED:
     - one kill reads "verdicts: group raised AnlRefusal: REFUSED: … ['cap.hit is not cap_ms against the used time']";
     - another reads "check count 152 == EXPECTED_CHECKS 162 …";
     - its tail reads "exit 4; 148/152".
108. **L134, failing checks per mutant: 1 in 6, 2 in 45, 3 in 16, 4 in 7, 5 in 2 (m18, m34), 6 in 2 (m02, m25).** CONFIRMED (`jq` grouping of `n_fail`; the total is 78).
109. **L135, at most five kills are named (`mutants.py:75`, `fails[:5]`), and `n_fail` is the full count.** CONFIRMED: `kit2/mutants.py:75`; every `killed_by` has min(`n_fail`, 5) entries.
110. **L136, m02 and m25 each have one failing check unnamed; both expects are named, first.** CONFIRMED: each has `n_fail` 6 with five named, and each first kill is its expect's check.
111. **L136–137, m02 counted 145 of 162, so its count check failed as m37's did: an inference.** CONFIRMED: its tail shows 145 counted. That the unnamed sixth is the count check is not in the record (observation 7).
112. **L137–138, m25's sixth cannot be named from the record.** CONFIRMED: five of six are named; its tail reads "exit 4; 156/162".

### After window 2 (L139–145)

113. **L139–140, `post_w2_check.sh`.** The draft: Code's, not a kit file, run with no interpreter; it printed "KIT TMP: 1 entr(ies)" and "POST-W2 CHECK FAIL", exit 1. CONFIRMED:
     - windows raw lines 1822–1840;
     - the script is neither in `kit2/` nor in `kit2/kit.sha256`;
     - it uses bash, git and pgrep (observation 3).
114. **L140–141, `kit2/tmp` holds `check_mutants.txt`, which `check 2` writes there by design (`steps.sh:48`).** CONFIRMED: a name-only listing shows one entry; `kit2/steps.sh:48`.
115. **L141–142, `4abc1541…90fb`, equal by `cmp` to the checker's output before the request.** CONFIRMED: `cut`; `cmp` with `review2/check_mutants_b2_final.txt`; `w2_close.txt` line 13.
116. **L142, the criterion came from kit1, whose `tmp/` stayed empty, and is wrong for kit2.** CONFIRMED: `kit1/tmp` holds no entry, and `post_w2_check.sh:37` fails on any entry.
117. **L143, the script is unedited.** CONFIRMED as far as the record goes: its sha256 (`fd424fcb…3321`) is the one the windows raw lists.
118. **L143–145, its other six lines.** CONFIRMED (windows raw lines 1832–1838):
     - OVERLAY: blob-equal, 120 files;
     - PYCACHE: none;
     - RUNS: 79 mutant folders, no tree left (78 + 1 = 79);
     - PROCESSES: none left;
     - HEAD: the base;
     - TREE: nothing staged or modified.
119. **L145, the coordinating session's close check (WINDOW 2 CLOSE CHECK PASS) found the same leftovers.** CONFIRMED: `w2_close.txt` lines 1 and 12–13.

### Inside the run-of-record placeholder (L146–150)

120. **L149, `.gitignore:440` (`/data/s/*`) keeps `data/s/gates/` ignored.** CONFIRMED: `.gitignore` line 439 is `!/data/s/` and line 440 is `/data/s/*`; after that, only `data/s/pool/` is admitted again.

### The raws (L151–162)

121. **L152–155, the windows raw's contents.** CONFIRMED:
     - §1: the kits;
     - §2: the steps files;
     - §3: the harness and checker;
     - §4: the manifests;
     - §5: the windows — requests, grants, steps, end notices, raw files, the cap timer, the post-window check, reports, and the coordinating session's checks;
     - §6: `summary.json`;
     - §7: both test artifacts.
122. **L156–158, the review raw's contents.** CONFIRMED (observation 2):
     - §1: review r1 with its brief;
     - §2 and §5: the dispositions;
     - §3: the diff;
     - §4: review r2 with its brief;
     - §6: the mutation list;
     - §7: the fixtures and the checker's output on b2.
123. **L160, "Both are assembled in scratch with no interpreter."** NOT CHECKABLE: the assembly is not among the brief's sources. Nothing in scope contradicts it.
124. **L160–161, both raws mask Code's scratch and session folders, the repository, the venv and the home folder.** CONFIRMED: neither raw holds the home-folder prefix, the scratch root, the user name, the session id or the app's temporary folder name. Masks such as `<scratch>` and `<repo>` stand in their place.
125. **L161, the windows raw masks the app's task and call ids.** CONFIRMED: no call id and none of the background task ids occur; tasks appear as `<bg-N>`.
126. **L161–162, the review raw drops the file times from the diff's two header lines.** CONFIRMED (observation 4).

### Declared, for the seat (L163–188)

127. **L164–165, `--selftest` exits 4 on a failed battery where n's exits 1 (`n_analyze.py:6810`); `ganl`'s STOP is 4 in both.** CONFIRMED:
     - b2:4281–4282;
     - `scripts/n_analyze.py:6810` reads `return 0 if battery()["ok"] else 1`;
     - both `run_ganl`s return 4 on a STOP (b2:2350–2352; n's from line 6015).
128. **L166–167, INVOCATION prints local paths (n's form, `n_analyze.py:6787`); the committed raws mask them (review r1's N4, its declared part).** CONFIRMED: b2:4259; `n_analyze.py:6787`; `dispositions_r1.md` N4.
129. **L168, `not-run` prints no sha256, n's form (N2, declared part).** CONFIRMED: b2 prints `NOT-RUN: {path.name} ({how})`; `dispositions_r1.md` N2.
130. **L169–171, the `campaign_rels` symlink case.** The draft: it raises ValueError in `verdicts_precheck` before the reader's refusal, exit 1, nothing written; it cannot be tested without writing into the repository (N2, declared part). CONFIRMED: `dispositions_r1.md` N2.
131. **L172–174, the two paths no case reaches (R6, declared part).** The draft: both need a git repository, and a canonical `verdicts` run exercises them. CONFIRMED: `dispositions_r1.md` R6.
132. **L174–175, CMD-OF-RECORD runs the three prechecks with `bound=()`.** CONFIRMED: b2:3665–3668.
133. **L175–177, CMD-GANL-RUN.** The draft: it replaces `battery` (once also `analyzer_sha256`) through `globals()`, restores both, and runs `--out` only. CONFIRMED: b2:3637–3662.
134. **L178–179, N1: a far-side interval certifies, literal to v2:55/58 and A6, unreachable with a percentile interval of resample means.** CONFIRMED: v0.2 lines 55 and 58 (certification and calibration, each by a 95% interval excluding 0); `dispositions_r1.md` N1.
135. **L179–180, N3 is n's form; both N1 and N3 declared, not applied.** CONFIRMED: `dispositions_r1.md` N1 and N3 ("DECLARED, NOT APPLIED").
136. **L181–182, block v3's A9: "empties an arm or a pair only where a non-finite read has already made one of its arms not usable".** CONFIRMED: verbatim at block v3 line 173.
137. **L182–184, "After B1, b2 reads "already not usable (incomplete or non-finite)": …".** **FAIL.**
     - The quoted string occurs nowhere in b2 (0 matches, also with b2's line breaks joined), nor in either test artifact.
     - b2's `arm_status` docstring (b2:279–284) reads: "… A direction with no session in the primary row (an arm not run, or every session incomplete or non-finite) is not emptied by the row: its arm is already not usable, for those causes."
     - "already not usable" occurs only at b2:284, and "incomplete or non-finite" only at b2:283.
     - The unquoted paraphrase is accurate.

     Proposed: "After B1, b2's `arm_status` reads: "A direction with no session in the primary row (an arm not run, or every session incomplete or non-finite) is not emptied by the row: its arm is already not usable, for those causes." For LOCK-s v0.1's words."
138. **L185–186, the checker bars both sections; its first draft barred §11 alone; the first two fixture lists were also run on that draft (not shown).** CONFIRMED (observation 11):
     - in `ckit/fx_results.jsonl` the first draft printed "battery lines 2504-3945" and the single label "in-battery";
     - the review raw §7 says those runs are not shown.

### The order, for the PI (L189–195)

139. **L189–190, the order note: its path, `dee6e909…5712`, 42 lines, placed untracked.** CONFIRMED: `cut` and `wc -l`; git reports the file untracked.
140. **L190, "… and sent on 2026-12-03".** NOT CHECKABLE. The note is dated 2026-12-03 (its line 3, "for the PI with the seat's packet"), but no source in scope records it being sent.
141. **L190–191, block v3 §4 item 3 declares the analyzer and its run of record committed in one window, in G-POOL (s)'s form.** CONFIRMED: block v3 line 304; the order note lines 14–16.
142. **L191–193, so the run of record cannot come before the analyzer's commit, and one commit cannot hold both.** CONFIRMED: b2:2319–2329 and `committed_problems` (b2:2222); the order note lines 18–22.
143. **L193, the words "in G-POOL (s)'s form" were Code's.** CONFIRMED: the order note lines 25–26 ("The citation is my error, made when I wrote the block.").
144. **L193–194, option (i), n's form (`b6ea27f`, then `1641948`): two commits in one window, recommended.** CONFIRMED:
     - the order note lines 30–36 and 41;
     - in git, `1641948`'s parent is `b6ea27f`;
     - per `git show --name-only`, `b6ea27f` holds `scripts/n_analyze.py`, `RESULTS.md` and raws, and `1641948` holds `data/n/gates/G-ANL-n.json`, `.gitignore`, `RESULTS.md` and raws.
145. **L194–195, option (ii), a change to the analyzer and to block v3 §3.** CONFIRMED: the order note lines 37–39 (observation 8).

### Departures, for the seat (L197–209)

146. **L198–202, Code's one departure, declared in block v3 §5 (2026-12-02).** CONFIRMED: block v3 lines 314–318 say the same:
     - the listing, and the `grep -v` pattern holding one marker word;
     - the leftover name passed through a variable, putting the words in three processes' argv;
     - nothing on a model, the pod or the volume;
     - the Read tool only since.
147. **L203, review r1's subagent declared none ("Departures from §6: none.").** CONFIRMED: verbatim in `review1/review_r1.md`.
148. **L204–207, review r2's subagent declared three.** CONFIRMED: `review2/review_r2.md`, "Departures (mine)", items 1–3. The third is, in its own words, "for the record, both within the allowed commands".

### Still open, committed, next (L210–217)

149. **L210–211, still open.** The draft: the order; block v4's Q1–Q6 for the seat's next sitting; PI-1, the PI's word ("[yours]"); 5a after PI-1 and Q6. CONFIRMED: `2026-12-02_s-build-read_pi-routing.md` items 3, 4 and 5.
150. **L212–214 and L217, the paths committed, the prefix count, and "Not pushed."** NOT CHECKABLE: the commit is future. What can be checked is consistent: `data/s/gates/` is ignored today (item 120), so `.gitignore` must change for the artifact to be committed.
151. **L215–217, next: LOCK-s v0.1 (step 7).** The draft: it comes after block v4's six rulings and the seat's answers (block v3 §4 item 4); it binds the analyzer's sha256, carries the seat's §2 words of 2026-12-02, and writes PI-2's list (item 6 of the BUILD read's routing). CONFIRMED:
     - v0.2 §8 step 7;
     - block v3 §4 item 4;
     - the build-read routing raw, item 4 ("LOCK-s v0.1 (step 7) after the six, carrying §2's words") and item 6 (PI-2: LOCK-s v0.1 writes the list).

## Observations

1. **Two meanings of "§6" (L106 and L109–110).** At L106, "§6" is the review raw's section; at L109–110, three lines later, it is b2's battery section. "§11" at L110 and L185 is also b2's. Writing "the review raw's §6" and "b2's §6 … §11" would remove the ambiguity.
2. **L157–158.** "the mutation list with the two files it was merged from" has item 82's nuance: `mutants_on_b1.json` appears only as its m00 and a sentence, and its other 60 entries appear as review r1's file in §1.
3. **"one FAIL line" (L139).** The line "KIT TMP: 1 entr(ies)" does not contain "FAIL"; that word appears only in the verdict line (`post_w2_check.sh:37` and `:43`). "one failing line" would be exact.
4. **The diff header lines (L161–162).** The review raw's two diff header lines lose the tab as well as the date and time. They read "--- b1/scripts/s_analyze.py", where the source has a tab, a date and a time after the path.
5. **The windows' versions (L59–60, L86–102).** No record in scope gives the Python or numpy version used in the windows. The INVOCATION line names only the interpreter's path, and b2 imports numpy (b2:55).
   - The G-POOL (s) entry gives its runs' versions ("Python 3.12.9, numpy 2.5.1").
   - The run of record's placeholder names "the environment".
   - The entry could say that the windows' versions were not recorded.
6. **L79–81.** "Every new check traced to a pass on b2" sits beside N1, where review r2 says CORE-STREAMS' `moved` half "cannot be settled by reading". The check is one conjunction (b2:2729) and passed in `analyze 2`, so the run settles it. "every new check but CORE-STREAMS' moved half (N1)" would match review r2.
7. **m02's count (L136–137).** The 145 is in the record: m02's tail reads "exit 4; 139/145 s_analyze battery checks pass". Only the identity of its unnamed sixth failing check (the count check) is inferred. Suggested: "m02's tail counts 145 checks, so its count check failed as m37's did; that this is its unnamed sixth is an inference, not in the record."
8. **Option (ii) (L194–195).** In the order note, option (ii) is "G-POOL's form: one commit", and it needs "a new sha256, and its battery and mutation pass run again in a window" (lines 37–39). The draft's summary leaves out both points, which bear on the PI's choice.
9. **A line count in the review raw §4.** The raw reproduces review r2's brief (`ckit/msgs/r2_brief.txt`), whose line 6 gives b2 as "4,320 lines". b2 has 4,321, as review r2's own report says. A note in the raw would spare a reader the doubt.
10. **Kills not mentioned (L124–127).** Other kills print values that bear on their named case, and the paragraph does not mention them:
    - m37's and m62's RP-BOUND kills print three problem lists, of which only the third (the CAP part, their named case) is non-empty;
    - m68's prints the pair 'A+B' emptied, with 'tau4-emptied:A+B';
    - m70's, m71's (its second kill) and m78's each print eight booleans with one False (the seventh, fifth and third respectively).

    The paragraph could say so, as it does for m69, or say that it lists only printed case names.
11. **The first-draft fixture runs (L185–186).** The first two fixture lists were run on the checker's first draft against b1 (`../b1/scripts/s_analyze.py`), not b2 (`ckit/fx_calls.jsonl`). "battery lines 2504-3945" is b1's §11, whose banners are at 2504 and 3946. Elsewhere in the entry "§11" means b2's 2549–4254, so a word here would help.
12. **The review raw §7.** It opens with the same claim as item 85 ("one fixture for each condition it tests"), so the same correction applies there.
13. **The checker's conditions (L108–110).** The list omits the file condition (each mutant's file is `scripts/s_analyze.py`, `check_mutants.sh:29`), which fixture m08 tests.
14. **Commit ids.** They appear in 7-character form (`aabcb47`, `b6ea27f`, `1641948`), as in the G-POOL (s) entry. The 8…4 rule binds sha256s, so no change is proposed.

## Commands run, by kind

- **The Read tool:**
  - the brief, and the draft whole;
  - the ten message files the brief names;
  - the §2 files in `review1/` and `review2/`, and `report_w2.md`;
  - the two frozen raws, in ranges;
  - the five repository raws and v0.2;
  - `RESULTS.md`, the G-POOL (s) entry's lines only.
- **Digests:**
  - `shasum -a 256`, abbreviated with `cut -c1-8` and `cut -c61-64`;
  - full values compared in the shell;
  - `git rev-parse aabcb47:<path>` against `git hash-object` (runner.py and n_analyze.py).
- **Text tools, on named files in G and on the in-scope repository files:**
  - `wc -l`; `cmp`, with `sed -n` ranges by process substitution;
  - `sed -n`, `cat -n`, `cat -vet`, `head`, `tail`, `cut`, `awk`, `sort`, `uniq`, `comm`, `tr`, `fold` and `basename`;
  - `wc -c` on the five kit stderr files, to confirm "stderr empty".
- **Searches:**
  - `/usr/bin/grep` (`-n -c -o -E -F -i`) on named files, never recursive;
  - the width check by the brief's own command;
  - one search of `RESULTS.md` for the G-POOL (s) entry's head line, printing only its line number.
- **`jq`** (with `-n` for arithmetic, `--slurpfile` and `paths`):
  - `kit2/runs/summary.json`, the three mutant files and `review1/mutants_r1.json`;
  - the fixture lists, the call and result logs, and both test artifacts;
  - `jq --version`.
- **Listings,** name-only (`ls -A`): folders in G, among them `kit1/tmp`, `kit2/tmp`, `kit2/fx`, `ckit/msgs` and `ckit/notices`; `runs/` by name only; never an overlay folder.
- **git, read-only:**
  - `git rev-parse HEAD` and `git ls-files -- scripts`;
  - `git ls-tree --name-only`;
  - `git log --format` of ids, parents and subjects;
  - `git show --name-only` for `b6ea27f` and `1641948`;
  - the forms listed under Departures.
- **Nothing else:** no interpreter but `shasum` and `jq`; no steps file, script, checker or self-test run; nothing on a model, a pod or a volume; no network. I attempted one write, this report with the Write tool, and the tool refused it.

## Departures

1. **`git ls-files -- data/s/gates`** (it printed a count, 0). This is a name query naming a path under `data/`, where rule 5 allows nothing. No content or metadata was read.
2. **A scoped `git status --porcelain`.** It was limited by two pathspecs to the two untracked `results/raw/` files the entry names, and printed their status codes and names. That is neither the bare form of item 1 nor a status scoped with item 3's exclusions. Its output is a subset of the bare form's.
3. **`git log --format='%h %p %s' -n 400 -- scripts/n_analyze.py data/n/gates`**, filtered to the two commit ids. It printed only ids, parents and subjects, but its pathspec names a path under `data/`, as in departure 1.
4. **One `/usr/bin/grep -n -E 'PI date'` over the glob `ckit/msgs/*.txt`** (together with the windows raw and `report_w2.md`). The glob took in one file outside the brief's list, `ckit/msgs/order_check.txt`. The grep printed no line from that file, and nothing from it informs this report.
5. **The report is not at `ckit/vc/report_A_v1.md`.** The Write tool refused the file because subagents must return findings as text. The report is delivered whole in this message instead.

No guard-marker word appeared in any argv; no root-level glob was used in the repository; no overlay folder was opened, listed or globbed.

## R2. Report `report_B_v1`, as returned

# G-ANL-s — blind values-check B: the windows raw and the review raw (report v1)

**85 items: 70 CONFIRMED, 6 IMPRECISE, 0 FAIL, 9 NOT CHECKABLE; 12 observations.**

Checked, as frozen under `ckit/vc/frozen_v1/`: the windows raw `2026-12-03_s-ganl_windows.txt`
(f8bfc5d4…00cd, 3,435 lines, 71 fenced blocks), the review raw `2026-12-03_s-ganl_review.md` (f6e7fae3…ddbf,
3,455 lines, 20 fenced blocks), the parts `w0_head.md`, `w5_1.md`, `w5_2.md`, `r0_head.md` and `r7_lead.md`, and
the scripts `build_windows.sh` (1663687d…d765) and `build_review.sh` (5281b914…94a3), against the sources in the
brief's §2. Names are G-relative; "windows N" and "review N" are lines of the raws, `part:N` a line of a part.
Hashes are cut to their first 8 and last 4 characters by `cut`. The six background-task output files are named
`<bg-1>`…`<bg-6>`, as the windows raw masks them.

## Items

### A. The frozen copies

1. **The manifest**, `ckit/vc/checked_v1.sha256` (968a07f2…122c, 10 entries). CONFIRMED: `shasum -a 256 -c` run
   in the frozen folder, 10 × OK, exit 0.

### B. Windows raw: fidelity (70 blocks; the 71st, §1's table, is item 11)

Each block was cut by `sed -n` from the lines between its two fence lines (the ranges below run from fence line
to fence line) and compared by `cmp` with its source passed through the script's own `mask` expressions (copied
into my commands) and `body`'s closing newline. `cmp` was silent for every one.

2. §2–§4, 7 file blocks: 45–110 `kit1/steps.sh`; 114–195 `kit2/steps.sh`; 201–292 `kit2/mutants.py`; 296–341
   `kit2/check_mutants.sh`; 349–351 `kit1/drafts.sha256`; 355–357 `kit2/drafts.sha256`; 361–365
   `kit2/kit.sha256`. CONFIRMED.
3. §5, 8 message blocks: 393–438 `ckit/msgs/w1_request.txt`; 442–455 `w1_grant.txt`; 886–921 `w1_report.txt`;
   925–930 `w1_check.txt`; 941–1014 `w2_request.txt`; 1018–1052 `w2_grant.txt`; 1853–1947 `w2_report.txt`;
   1951–1976 `w2_close.txt`. CONFIRMED.
4. §5, 24 call blocks, each command from `.cmd` and each printed text from `.out` by `jq -r` with
   `select(.id==…)`, as `call()` does, then `mask`: place 1 and check 1, 378–380 / 384–389
   (`ckit/extra_*.jsonl`); check 1, 459–461 / 465–467; analyze 1, 471–473 / 477–479; ganlout 1, 678–680 /
   684–686; place 2, 1056–1058 / 1062–1066; check 2, 1070–1072 / 1076–1080; analyze 2, 1168–1170 / 1174–1176;
   ganlout 2, 1386–1388 / 1392–1394; mutate 2, 1605–1607 / 1611–1613 (`ckit/steps_*.jsonl`); the cap timer,
   1617–1619 / 1623–1625; the TaskStop, 1751–1753 / 1757–1759; the post-window check, 1819–1827 / 1831–1849
   (`ckit/extra_*.jsonl`). No `.cmd` or `.out` string in any of the six JSON-lines files ends with a newline, so
   `jq -r` adds no blank line. CONFIRMED.
5. §5, 5 end-notice blocks: 483–491, 690–698, 1180–1188, 1398–1406, 1629–1637 (`ckit/notices/`). Also, in the
   unmasked files, each notice's `tool-use-id` is its own call's id, its `task-id` is the id that call's printed
   text gives, and its `output-file` is that task's file; the status is `completed` in all five. CONFIRMED.
6. §5, 6 task-output blocks: 495–501 `<bg-1>`, 702–708 `<bg-2>`, 1192–1199 `<bg-3>`, 1410–1417 `<bg-4>`,
   1641–1648 `<bg-5>`, 1763–1766 `<bg-6>`. The first five ids come from each call's printed text by `taskid()`'s
   own `sed`; the sixth, fixed at `build_windows.sh:85`, is the id the cap timer's call printed and the TaskStop
   names. CONFIRMED.
7. §5, 15 kit-raw blocks: 505–660, 666–668, 672–674, 712–868, 874–876, 880–882 (`kit1/raw/`); 1203–1368,
   1374–1376, 1380–1382, 1421–1587, 1593–1595, 1599–1601, 1652–1733, 1739–1741, 1745–1747 (`kit2/raw/`). The five
   "empty (0 bytes)" labels (662, 870, 1370, 1589, 1735): each `*_err.txt` hashes to e3b0c442…b855, the empty
   input's digest. CONFIRMED.
8. 5 further file blocks: 1084–1164 `kit2/tmp/check_mutants.txt`; 1770–1815 `post_w2_check.sh`; 1982–2966
   `kit2/runs/summary.json`; 2972–3196 `kit1/gout/G-ANL-s.json`; 3200–3434 `kit2/gout/G-ANL-s.json`. CONFIRMED
   (observation 6 on `summary.json`'s final newline).

### C. Windows raw: masks, table, counts

9. **No local path, name, id, email or clock time remains.** CONFIRMED. `/usr/bin/grep -c -F` for `/Users`,
   `/private`, the user name (and `-i` for each half of it), the temporary folder's per-user name, the session
   folder's id, `toolu_`, each of the six task ids, `Documents` and `Library`: 0 each. `@` and an email pattern:
   0. Free-standing `N:NN`, am/pm, UTC, GMT and `T`NN:NN forms: 0; every digit-colon-digit token is a citation
   (`v2:96`, `b2:1581`, `grid:INC0:…`). Left are generic system paths in code and messages (`/usr/bin/grep`,
   `/usr/bin/true`, `/dev/null`, `${TMPDIR:-/tmp}`); the 24 `/tmp` hits are kit-relative (`kit2/tmp`,
   `runs/<id>/tmp`) or that default, and w2_report's `.../scratchpad/s/sbuild` is already shortened.
10. **Nothing beyond the declared masks.** CONFIRMED. Items 2–8 show each block equals its masked source, and
    `mask`'s substitutions are exactly the declared ones: the scratch root (with and without the `/private`
    prefix), the session's temporary folder (likewise), the venv path under the repository, the
    repository root, the home folder, the six task ids and `toolu_…`. Counts in the raw: `<scratch>` 22,
    `<session-tmp>` 12, `<repo>` 6, `<venv>` 5, `<bg-1>`…`<bg-6>` 5, 4, 4, 4, 4, 6, `<call-id>` 6; `<home>` only
    in the head (observation 7).
11. **§1's table** (rows 24–38, 15 rows). CONFIRMED: each row rebuilt from `shasum -a 256 | cut -c1-64` and
    `wc -l` over the same 15 paths in the same order and compared with `diff`: no difference (observations 3, 4).
12. **Label counts**, 22 labels: 5, 5, 6, 6, 6 and 2 lines (the task files); 154, 155, 164, 165, 80 and 79 lines;
    and ten "(1 line)" labels. CONFIRMED by `wc -l` on each source.

### D. Windows raw: Code's prose

13. `w0_head:3` (windows 3), "assembled in scratch by `build_windows.sh` (no interpreter)". CONFIRMED: the raw's
    order and every label line match the script's `printf` formats; it writes `ckit/out/` in scratch and runs
    `sed`, `jq`, `shasum`, `wc`, `tr`, `cut`, `tail`, `head`, `cat`, `mkdir` and `printf`: no python, node, ruby
    or perl, with `shasum` (a Perl script) and `jq` allowed by name (observation 1).
14. `w0_head:3–5`, two windows ran `scripts/s_analyze.py` from Code's scratch, model-free on the laptop's CPU,
    each granted by the coordinating session on `aabcb47`, window 1 on b1 and window 2 on b2. CONFIRMED: the
    INVOCATION lines run `<scratch>/s/sbuild/ganl/overlay_1` and `overlay_2`'s `scripts/s_analyze.py` with the
    venv's python; both grants read "GRANTED on aabcb47"; `aabcb47` resolves by `git log -1 --format=%H` to the
    full id that both steps files set as `BASE` (`kit1/steps.sh:17`, `kit2/steps.sh:21`), which is also HEAD's;
    the battery's own import checks (module-level imports "no model library"; "no model library (the _HEAVY
    list) … is imported") PASS in all four battery outputs; the drafts manifests pin b1 in kit1 and b2 in kit2.
15. The PI dates, `w0_head:5`, `w5_1:1`, `w5_2:1` (window 1 on 2026-12-02, window 2 on 2026-12-03). NOT
    CHECKABLE: no source holds either window's PI date. Indirect evidence agrees: w1_request names "the
    guard-marker slip of 2026-12-02"; the artifacts' basis names "the PI's routing of 2026-12-02";
    `review2/review_r2.md`, dated 2026-12-03 in its title, precedes window 2; w2_grant and w2_close cite the
    coordinating session's folder `s2026-12-03/ganl-w2/`.
16. `w0_head:6`, "Nothing here is of record: G-ANL-s's canonical run is, and it has its own raw." NOT CHECKABLE.
    The first clause holds (both artifacts say "never of record"; the battery runs write none). But at assembly
    the canonical run had not run (w2_close: it "waits for the seat's answers to GQ1–GQ3 and the PI's routing";
    "The run of record's lines join the entry later"), so "has its own raw" is a forward claim the sources do not
    settle. Wording in observation 10.
17. `w0_head:8–11`, the declared masks. CONFIRMED (items 9 and 10).
18. `w0_head:10`, task ids numbered "in the order they were started", for `<bg-1>`–`<bg-5>`. CONFIRMED: by the
    ids in the calls' printed texts they are analyze 1, ganlout 1, analyze 2, ganlout 2 and mutate 2; window 2
    follows window 1 (w2_request: "No Python has run since window 1 closed"); window 1's steps ran as listed,
    each its own end-waited call (w1_grant, w1_report); in kit2, ganlout needs analyze passed and mutate needs
    both (`kit2/steps.sh:62`, `:67`).
19. The same, for `<bg-5>` (mutate 2) started before `<bg-6>` (the cap timer). NOT CHECKABLE: no file in scope
    records which of the two started first.
20. `w0_head:11–12`, commands, printed text, notices and messages "as the session's transcript holds them,
    extracted by `jq`", with the labels "as sent" and "as it arrived". NOT CHECKABLE (out of scope by the
    brief). Within scope the raw reproduces the message, call and notice files of `ckit/` exactly (items 3–5),
    and each message's content fits its label.
21. `w0_head:12–13`, "files are as they stand in scratch, each named with its sha256 and line count in §1 where
    it is a kit file." IMPRECISE. The first half holds (items 2–8). But the twenty kit raws shown or named in §5
    (`kit1/raw/`, 8; `kit2/raw/`, 12, five of them empty) are kit files and none is in §1: their line counts are
    in their label lines, their sha256s only in the reports (w1_report, w2_report, the post-window call's
    printed lines), which agree with the files. (`post_w2_check.sh`, in §1, is not a kit file: observation 4.)
    Proposed: "files are as they stand in scratch; §1 gives each kit file's sha256 and line count, except the kit
    raws' (`kit1/raw/`, `kit2/raw/`), whose line counts are in their label lines and whose sha256s are in the
    reports (§5)." Or add the twenty to §1's loop and keep the sentence.
22. `w0_head:15–17`, the contents. CONFIRMED: §1–§7 at windows 19, 41, 197, 345, 367, 1978 and 2968, in that
    order; §5 holds each window's request, grant, steps as run and printed, report and check.
23. `w5_1:3` (windows 371), "Draft b1 (`e1caf2a6…2c0e`, 4,012 lines; 152 checks)". CONFIRMED:
    `b1/scripts/s_analyze.py` is e1caf2a6…2c0e, 4,012 lines by `wc -l`, `EXPECTED_CHECKS = 152` (b1:3905); both
    window-1 runs print 152/152.
24. `w5_1:3–4`, b1 "sat in `overlay_1`: `aabcb47`'s `valence_core/` and PROPOSAL-s v0.2 by `git archive`, plus
    the draft." CONFIRMED: `kit1/steps.sh:29–35` (the base's `valence_core` and the spec archived, then b1,
    checked by the manifest); w1_grant: 119 files blob for blob plus the draft; `git ls-tree -r --name-only
    aabcb47` over `valence_core` and the spec counts 119 (see Departures); the spec's own head reads v0.2, and it
    hashes to 4a9ab6a7…305a, the value the artifacts and brief r1 cite.
25. `w5_1:4–5`, "Before the request, `place 1` and `check 1` ran with no interpreter (the first call below)."
    CONFIRMED: the first call in §5.1 ran both and printed "PASS: overlay_1 placed" and "PASS: check overlay_1";
    place refuses an existing overlay (`kit1/steps.sh:26`), so this was the only place 1, and w1_request reports
    both done "without Python"; the two modes run git, tar, ls, cp, mkdir and `shasum` (observation 1).
26. `w5_1:5–6`, three steps, each its own call, the last two in the background, each end-waited. CONFIRMED:
    `ckit/steps_table.txt`'s window-1 rows are check, analyze, ganlout with background flags 0, 1, 1, equal to
    the calls' `bg` fields; one end notice per background call (item 5).
27. `w5_2:3` (windows 934), "Draft b2 (`0990e3e8…728e`, 4,321 lines; 162 checks)". CONFIRMED: 0990e3e8…728e,
    4,321 lines, `EXPECTED_CHECKS = 162` (b2:4214); both window-2 runs print 162/162.
28. `w5_2:3–4`, b2 "carries review r1's changes; review r2 found no defect in them". CONFIRMED:
    `review2/dispositions_r1.md` (each finding applied in b2 or declared); `review2/review_r2.md:11`, "0 defects,
    4 notes".
29. `w5_2:4–5`, five steps, each its own call, the last three in the background, each end-waited. CONFIRMED: the
    window-2 rows place, check, analyze, ganlout, mutate with flags 0, 0, 1, 1, 1, equal to the calls' `bg`;
    three end notices.
30. `w5_2:5–6`, a 60-minute cap timer beside mutate 2, "stopped once the pass had ended; it never fired."
    CONFIRMED: `sleep 3600; echo …`, run in the background; the TaskStop's result, "Successfully stopped task";
    the timer's file holds no echo line, only the app's `[killed]`; mutate's elapsed 1469 s; w2_report: "stopped
    after the pass ended; it never fired."
31. The "(run in the background)" labels: the five steps (469, 676, 1166, 1384, 1603) and the timer (1615).
    CONFIRMED: `bg` is true in each of the six call records, and 1 in the steps table for the five steps.
32. The six "(the last line is the app's)" labels (493, 700, 1190, 1408, 1639 and 1761). IMPRECISE. Each step
    prints three lines (`tail -1` of its out file, then its exit and elapsed files: `kit1/steps.sh:58–59`,
    `kit2/steps.sh:74–75`), and window 2's calls add a fourth (`echo "steps exit $?"`), so each 5- or 6-line file
    ends with a blank line and the exit line, neither printed by the command. The cap timer's two lines are a
    blank line and `[killed]`: the timer printed nothing. Proposed, `build_windows.sh:52`: "the background task's
    output file (the last two lines, a blank line and the exit line, are the app's)"; `build_windows.sh:85`: "the
    cap timer's output file (both lines are the app's; the timer printed nothing)".
33. Windows 1082, `kit2/tmp/check_mutants.txt` "(the checker's output)". CONFIRMED: `kit2/steps.sh:48` writes the
    checker's output there; the file is `cmp`-equal to `review2/check_mutants_b2_final.txt` (4abc1541…90fb).
34. Windows 1749, "The cap timer stopped, the pass having ended (the app's TaskStop)". CONFIRMED: the call
    record's `name` is `TaskStop`, and its input and result name the timer's task; the order as in item 30.
35. Windows 1768, "with no interpreter: `post_w2_check.sh`, whole". CONFIRMED: the block is equal (item 8); the
    script runs git, awk, sort, find, sed, paste, cmp, wc, ls, grep, pgrep, mkdir and tr (the call around it also
    runs `shasum` and `jq`: observation 1).
36. Windows 1768, "then its first run as printed". NOT CHECKABLE: w2_report says the script "printed, and printed
    again just now" (two runs, the same lines); the kit holds one post-window call, and which run it was is not
    recorded in scope.
37. Windows 343, "`kit2/mutants.json`, the list the pass ran, is in the review raw whole, with the two files it
    was merged from." IMPRECISE. The review raw holds `kit2/mutants.json` whole (review 2645–3201) and the delta
    whole (2464–2634), but `kit2/mutants_on_b1.json` (429 lines) only as its m00 (2452–2460, `jq '.[0]'`) beside
    `review1/mutants_r1.json` whole (672–1095), with `jq` asserting equal values, not bytes. Proposed:
    "`kit2/mutants.json`, the list the pass ran, is in the review raw whole, with the two files it was merged
    from: the delta whole, and `kit2/mutants_on_b1.json` as its m00 beside review r1's 60 entries, which `jq`
    checked it holds unchanged."
38. Windows 1980, "`killed_by` holds at most five names, mutants.py:75; `n_fail` is the full count". CONFIRMED:
    `kit2/mutants.py:75` is `"killed_by": fails[:5], "n_fail": len(fails), …`; by `jq`, no entry of the 79 has
    a `killed_by` length other than min(n_fail, 5).
39. Windows 21, "Each file's sha256 by `shasum -a 256` and its line count by `wc -l`, read at assembly."
    CONFIRMED (`build_windows.sh:93–98`).
40. Windows 2968, 2970 and 3198: the two test artifacts, "(`ganlout 1`)", "(`ganlout 2`)", "never of record".
    CONFIRMED: `kit1/gout/G-ANL-s.json` (9ef3bf33…38ea) and `kit2/gout/G-ANL-s.json` (9c65316b…f9a0) hash to
    the values ganlout 1 and ganlout 2 printed, on lines ending "-- an --out run, never of record".

### E. Review raw: fidelity, merge, table, counts, masks

41. 18 blocks, cut and compared as in B, with the review script's `mask`: 55–61 `ckit/msgs/r1_prompt.txt`;
    65–181 `review1/brief_r1.md`; 185–668 `review1/review_r1.md`; 672–1095 `review1/mutants_r1.json`; 1101–1204
    `review2/dispositions_r1.md`; 1210–2089 `review2/diff_b1_b2.txt`, through the script's `difbody`; 2095–2137
    `ckit/msgs/r2_brief.txt`; 2141–2405 `review2/review_r2.md`; 2411–2446 `review2/dispositions_r2.md`;
    2452–2460 `jq '.[0]'` of `kit2/mutants_on_b1.json`; 2464–2634 `kit2/mutants_b2_delta.json`; 2645–3201
    `kit2/mutants.json`; 3205–3285 `review2/check_mutants_b2_final.txt`; 3304–3306 and 3310–3336, the
    frozen-checker fixture call's command and printed text (`ckit/fx_calls.jsonl`, `ckit/fx_results.jsonl`,
    selected by the prefix `build_review.sh:90` names); 3340–3413, 3417–3434, 3438–3454 `kit2/fx/fixtures.json`,
    `fixtures2.json`, `fixtures3.json`. CONFIRMED: `cmp` silent for all 18.
42. The merge command (2638–2641). CONFIRMED: its `jq` program is the one `build_review.sh:43–44` asserts
    (compared by `diff` after replacing the two file arguments) and equals w2_report's quote (windows 1940–1941,
    less its indent); run with `jq`, its output is `cmp`-equal to `kit2/mutants.json`.
43. The table (rows 30–48, 19 rows). CONFIRMED: rebuilt by `shasum -a 256 | cut -c1-64` and `wc -l` in the same
    order; `diff` silent.
44. Label counts: 5, 115, 482, 422, 102, 878, 41, 263, 34, 169, 555, 79, 72, 16 and 15 lines. CONFIRMED by
    `wc -l`.
45. No local path, name, id, email or clock time remains. CONFIRMED by the searches of item 9 (0 each). The 43
    lines holding `@` are all `diff -u` hunk headers (`^@@ -N,N +N,N @@`); left are `/usr/bin/grep` and
    `~/.claude` (a generic home-relative name in the r2 brief, with no user name in it).
46. Nothing beyond the declared masks, and the diff's header lines. CONFIRMED: every block equals its masked
    source (item 41); in the review sources only the `<scratch>` and `<repo>` substitutions apply (observation
    7); `difbody` removes, on lines 1–2 only, each header's tab and what follows it; the diff source's only two
    tab characters are in those lines; `diff -u` of `b1/scripts/s_analyze.py` and `b2/scripts/s_analyze.py`, to
    stdout, gives the same header names, 878 lines, and a body equal to the file's lines 3–878.

### F. Review raw: Code's prose

47. `r0_head:3`, "assembled in scratch by `build_review.sh` (no interpreter)". CONFIRMED as item 13 (`sed`, `jq`,
    `shasum`, `wc`, `tr`, `cut`, `tail`, `cat`, `mkdir`, `printf`; observation 1).
48. `r0_head:4–5`, block v3 is `results/raw/2026-12-02_s-ganl_code-to-design_prebuild.md`, `cf6c90a0…953d`. NOT
    CHECKABLE: the file is outside my read scope (and untracked). `review1/brief_r1.md:29` and
    `review1/review_r1.md:8` give the same path and the same abbreviation (brief r1 adds "389 lines;
    untracked"); no full value is in scope to cut.
49. `r0_head:5`, the readings "each pending the seat". CONFIRMED: both artifacts' basis ends "the G-ANL-s
    pre-build block's readings, pending the seat"; w1_request ties that phrase to block v3.
50. `r0_head:5–7`, what the raw holds, and the windows in the windows raw. CONFIRMED (the raw's §1–§7).
51. `r0_head:9–11`, the masks and "Nothing else is changed". CONFIRMED (items 45 and 46; observation 7).
52. `r0_head:15`, b1 (`e1caf2a6…2c0e`, 4,012 lines; 152 checks) "ran in battery window 1: 152/152". CONFIRMED
    (item 23; analyze 1 and ganlout 1).
53. `r0_head:16–17`, review r1, blind, of b1, by a subagent with no interpreter: its prompt, brief, report (BUG
    1, RISK 6, NIT 4) and 60 proposed mutants, 9 named as likely survivors. CONFIRMED: `review_r1.md`'s §1 table
    (1, 6, 4) and its headings B1, R1–R6, N1–N4; `mutants_r1.json` holds 60 (m01–m60); by `jq`, 9 expects begin
    "likely survivor" (m19, m21, m27, m32, m39, m41, m52, m58, m60), as `review_r1.md:31` lists;
    `brief_r1.md:4–5` and `review_r1.md:472` ("`shasum` only").
54. `r0_head:18`, each r1 finding "applied, applied in part, or declared for the entry". CONFIRMED:
    `dispositions_r1.md` marks B1 and R1–R5 APPLIED; R6, N2 and N4 APPLIED IN PART; N1 and N3 DECLARED, NOT
    APPLIED.
55. `r0_head:19`, b2 (`0990e3e8…728e`, 4,321 lines; 162 checks), "a new file; b1 was never edited". CONFIRMED:
    item 27; b1 still hashes to the value kit1's manifest pinned before window 1; w2_grant: "b1 is untouched".
56. `r0_head:20–21`, review r2, blind, of the diff with b2 whole, hand-traced, by a subagent with no
    interpreter: 0 defects and 4 notes; Code's dispositions; b2 unchanged. CONFIRMED: `review_r2.md:3` and `:11`
    (N1–N4); `r2_brief.txt`'s hard rules; `dispositions_r2.md:1` and `:6`; b2's hash equals kit2's manifest.
57. `r0_head:22–23`, m00 with no edit and m01–m78: review r1's 60 with m09 replaced and 28 expects moved to b2's
    check names, and m61–m78 for b2's new code. CONFIRMED: by `jq`, `mutants.json` holds 79 unique ids
    m00…m78, m00 with a null file; the delta's `replace` holds m09 alone, its `expect` 28 ids (m09 not among
    them), its `append` m61–m78 (18); each moved expect, read against its old one, names a b2 check.
58. `r0_head:23–24`, "the checker was first run on three fixture lists". IMPRECISE. The first two fixture calls
    ran `fixtures.json` and `fixtures2.json` on the checker's first draft against b1 (their output has one
    battery range, 2504–3945, and a bare `in-battery`; each list was built by `jq` in its call and still equals
    it: rebuilt with `jq`, `cmp` silent). Only the frozen checker's call ran all three, against b2, and when it
    ran beside the b2 check is not recorded. Proposed, with item 59: "The checker's output on b2 follows; the
    checker was also run on three fixture lists (its first draft on two of them, against b1), one fixture for
    each per-mutant condition it tests (§7)."
59. `r0_head:24` and `r7_lead:1–2`, "one fixture for each condition it tests". IMPRECISE. `check_mutants.sh`
    also tests two list-level conditions, m00 first with no file and unique ids (its lines 3 and 21–22); every
    fixture list opens with m00 (file null) and has unique ids, so neither is ever made to fail. Each per-mutant
    condition has a failing fixture: the file (fixtures m08), an empty old (m09), count=0 (m02), count>1
    (fixtures2 m03), in-battery-11 (fixtures m04, on b2), in-battery-6 (fixtures3 m02–m04), old=new (fixtures
    m05). Proposed, `r7_lead:1–2`: "Before window 2, with no interpreter, `check_mutants.sh` was run on three
    fixture lists, one fixture for each per-mutant condition it tests (each list opens with m00 and has unique
    ids, so those two list-level checks are never made to fail):"; for `r0_head`, item 58's wording.
60. `r0_head:24–25`, "m00 PASS; 78 KILLED, 0 SURVIVED, 0 ERROR". CONFIRMED: `kit2/raw/mutate_out.txt`'s last
    line; by `jq` on `summary.json`, KILLED 78 and PASS 1, no kill without a named check.
61. Review 53 and 2093, the r1 prompt "as sent" and the r2 brief "as sent in the launch", each "extracted by
    `jq` from the transcript"; review 3302–3308, the fixture call as run and printed. NOT CHECKABLE (out of
    scope by the brief); the raw reproduces `ckit/msgs/r1_prompt.txt`, `ckit/msgs/r2_brief.txt` and the call's
    fields exactly (item 41).
62. Review 1208, "`review2/diff_b1_b2.txt` (`diff -u`), whole but for the file times in its two header lines".
    IMPRECISE: `diff -u` holds (item 46), but the tab before each time is removed too, as `r0_head:10` says.
    Proposed, `build_review.sh:68`: "`review2/diff_b1_b2.txt` (`diff -u`), whole but for the tab and file time
    in its two header lines (878 lines):"
63. Review 2450, "`kit2/mutants_on_b1.json` is m00 followed by review r1's 60 entries unchanged (checked by
    `jq` at assembly)". CONFIRMED: `build_review.sh:40–42`; re-run with `jq -n`, it prints `true`.
64. Review 2462, the delta is "an object: `replace`, `expect`, `append`". CONFIRMED (`jq`: an object with those
    three keys).
65. Review 2636, "The merge, checked at assembly to give `kit2/mutants.json` byte for byte". CONFIRMED:
    `build_review.sh:43–46` compares the merge's sha256 with the file's; item 42's `cmp`.
66. Review 2643, "The list the pass ran". CONFIRMED: `kit2/steps.sh:69–70` hands `kit2/mutants.json` to
    `mutants.py`; `kit2/kit.sha256` pins it.
67. Review 3203, "The checker's output on b2 (`check_mutants.sh`; no interpreter)". CONFIRMED: `cmp`-equal to
    `kit2/tmp/check_mutants.txt`, which check 2 wrote by running the checker on overlay_2's draft (b2 by kit2's
    manifest); the checker runs bash, `jq`, awk, grep, cmp and mktemp (observation 1).
68. Review 3302 and 3308, "The three lists on the checker as frozen, against b2" and "(the last line is the
    app's)". CONFIRMED: the command runs `check_mutants.sh` in `kit2/` on `fx/fixtures3.json`,
    `fx/fixtures.json` and `fx/fixtures2.json` against `../b2/scripts/s_analyze.py`; the last printed line,
    "Shell cwd was reset to <repo>", is the app's, with no blank line before it.
69. `r7_lead:1`, "Before window 2". NOT CHECKABLE: the fixture calls' times are not in scope. Consistent:
    w2_request, sent before the window, lists `fx/` in kit2 and the checker frozen at f3b4c8fe…4739.
70. `r7_lead:1`, "with no interpreter". CONFIRMED: the checker (item 67) and, in the fixture calls, `jq`,
    `mkdir` and `/usr/bin/grep` (observation 1).
71. `r7_lead:4–6`, the fixtures.json list in order; m03's string occurs once, in b1 and in b2; the checker's
    `ok` is right. CONFIRMED: the expects of m01–m09 are ok, count=0, count>1, in-battery, old=new, ok
    multi-line, ok in 12, file, empty-old; a line ending in `    return probs` occurs once in each draft
    (b1:2195, b2:2236) and no other line holds "return probs"; the checker printed `ok` at those lines.
72. `r7_lead:7`, fixtures2's string "occurs 14 times on 13 lines". CONFIRMED in b2 (and in b1): `grep -c -F
    'json.loads('` gives 13 lines and `grep -o -F … | grep -c ''` 14; the checker printed count=14.
73. `r7_lead:8`, fixtures3: "each edge of section 6's battery range, inside and outside it". CONFIRMED: the
    checker's §6 range in b2 is 771–1249 (from the "# 6. " banner to the line before "# 7. "); the fixtures sit
    at 767 (the last code line before the banner block, ok), 771 (the banner, in), 936 (in), 1246 (§6's last
    code line, in), 1250 ("# 7. ", ok) and 1252 (the first code line after it, ok).
74. `r7_lead:10`, "The first two lists were also run on the checker's first draft … Those runs are not shown."
    CONFIRMED: the two first fixture calls (item 58); the raw shows neither.
75. `r7_lead:10`, "before its three edits". NOT CHECKABLE: the number of edits between the first draft and the
    frozen checker is not recorded in scope.
76. `r7_lead:11`, the call ran all three lists "on the checker as frozen (`f3b4c8fe…4739`), against b2".
    CONFIRMED: `kit2/check_mutants.sh` is f3b4c8fe…4739, as `kit2/kit.sha256` pins it; the printed lines have
    that version's form (two battery ranges, `in-battery-6` and `in-battery-11`).
77. `r7_lead:11–12`, each FAIL a fixture's expected FAIL and each exit 1 following from them. CONFIRMED:
    fixtures3 FAILs m02–m04 (expects in-battery-6), oks m01, m05, m06 (expects ok); fixtures FAILs m02 count=0,
    m04 in-battery-11, m05 old=new, m08 file, m09 empty-old, each its expect, oks m01, m06, m07 (expects ok) and
    m03 (item 71); fixtures2 FAIL m03 count=14 (expect count>1); `bad=1` on any FAIL gives each list exit 1.

### G. The scripts (read, not run)

78. Neither runs an interpreter. CONFIRMED: their commands are listed in items 13 and 47; no python, node, ruby
    or perl; `shasum` and `jq` by name (observation 1).
79. They write nothing outside `ckit/out/`. CONFIRMED: the only writes are `mkdir -p "$C/out"` and the one
    redirection `{ … } > "$OUT"`, with `OUT` under `$C/out/`; `sed` runs without `-i`, `jq` writes to stdout,
    errors go to stderr (observation 8 on `DATE`).
80. `build_review.sh`'s two `jq` assertions run before it writes anything. CONFIRMED for the raw: lines 40–46
    precede the block at line 47, and each exits 1 on failure; only `mkdir -p` (line 14) comes earlier
    (observation 8). Both hold now (items 63 and 65).
81. The scripts do what the heads say. CONFIRMED: masks by `sed` (`mask`, and `difbody` on the diff's lines 1–2
    only); calls by `jq -r`, each id asserted to match exactly one record (`build_windows.sh:40`,
    `build_review.sh:29`); the tables by `shasum -a 256` and `wc -l`; `notice()` takes each task id from its
    call's printed text; the windows script maps the task ids in the order its comment states (lines 16–17).

### H. Form

82. Lines outside the fences at most 118 code points. CONFIRMED: an `awk` toggling on lines that start with four
    backticks, under `LC_ALL=en_US.UTF-8`, finds none over 118. This awk counts bytes (a three-character
    non-ASCII test string measures 8), an upper bound on code points: the maxima are 114 (windows 1980) and 117
    (review 2450).
83. Fences balanced. CONFIRMED: 142 and 40 fence lines, none open at the end; each opening line names a language
    and each closing line is bare; no line outside them starts with three backticks.
84. Hashes in prose. CONFIRMED: outside the fences the only hex ids are e1caf2a6…2c0e, 0990e3e8…728e and
    f3b4c8fe…4739, each matched to its full value by `cut`, cf6c90a0…953d (item 48), and the commit id
    `aabcb47`.
85. No tabs. CONFIRMED: `grep -c` of a tab gives 0 in each raw.

## Observations

1. "No interpreter" is said of runs that call `shasum` (a Perl script) or `jq`: the two scripts, place and check,
   the checker and the post-window call (w0_head:3, r0_head:3, w5_1:4, windows 1768, r7_lead:1, review 3203).
   The program's rules allow both by name, as `brief_r1.md:4–5` says outright; the raws do not say so. Suggest
   "(no interpreter but `shasum` and `jq`)" at first use in each raw.
2. `outfile()` wraps its whole label in a code span, so prose lands inside backticks: windows 493, 700, 1190,
   1408, 1639 and 1761 ("`the background task's output file (…)`") and 1082 ("`kit2/tmp/check_mutants.txt (the
   checker's output)`"). Suggest passing the note outside the code span.
3. §1's table prints "1 lines" (windows 25 and 27, the two drafts manifests): `outfile()` has a singular branch,
   the table's `printf` (`build_windows.sh:97`) has none.
4. §1, "The kits", lists `post_w2_check.sh` (windows 38), which w2_report calls "mine, not a kit file". Suggest
   "## 1. The kits, and the post-window check", or a word in §1's lead.
5. Windows 382: the first call's printed block ends with the app's "Shell cwd was reset to <repo>" under a bare
   "Printed:", where the review raw labels the same kind of line "(the last line is the app's)" (review 3308).
   The background calls' printed blocks (opening at 477, 684, 1174, 1392, 1611, 1623) are wholly the app's
   text. Suggest the review raw's label for the first.
6. `kit2/runs/summary.json` has no final newline (the only source without one); `body()` adds one to close the
   fence, so the block's 983 lines (1983–2965) run one past the 982 that §1's `wc -l` and the post-window call
   give. Since the head says "Nothing else is changed", suggest a note at §6: "(it has no final newline; one is
   added to close the fence)".
7. Declared masks that occur in no block: `<home>` in both raws; `<session-tmp>` and `<venv>` in the review raw.
   The review script's `mask` also maps `toolu_…` to `<call-id>`, which r0_head does not declare; it matched
   nothing (no review source holds a tool-call id), so "Nothing else is changed" stands. Optional: "where they
   occur".
8. The scripts take `DATE` from the environment unchecked (line 13 of each), so a value holding a slash would
   move the output outside `ckit/out/`; `mkdir -p` (line 14) runs before `build_review.sh`'s assertions (a
   no-op while `ckit/out/` exists); a stop inside the `{ … } > "$OUT"` block ("no call …", "no task id …")
   leaves a partial raw in `ckit/out/`.
9. The r2 brief as sent (review 2095–2137, verbatim) gives b2 as "4,320 lines"; b2 has 4,321 by `wc -l`, as
   `review_r2.md:5` says. Nothing to change in a verbatim copy; worth a line if the entry quotes the brief.
10. For item 16, a wording that stays true whenever the raw is committed: "Nothing here is of record; G-ANL-s's
    run of record is not in this raw."
11. `r7_lead:10` could add that the first draft's two runs were against b1 (the fixture calls' commands name
    `../b1/scripts/s_analyze.py`); r0_head's order of events puts the checker's fixtures under step 6, after b2.
12. Informational, nothing to fix: the figures in the reproduced messages that files in scope can test agree
    with them: the w1 and w2 reports' sha256s of every raw and artifact; w2_request's kit table; `report_w2.md`
    (2d798c4c…3f91, 91 lines) equal to w2_report's lines 3–93; the failing checks per killed mutant (1: 6,
    2: 45, 3: 16, 4: 7, 5: 2, 6: 2), every kill at exit 4; lines 2–154 (kit1) and 2–164 (kit2) equal between
    each window's two runs; 119 files at aabcb47 and, with b2, the post-window check's 120.

## Commands, by kind

- **Digests:** `shasum -a 256 -c` of the manifest, run in the frozen folder; `shasum -a 256` of the frozen
  files, the parts, both drafts, the kit, review and fixture files, the kit raws, `report_w2.md` and the spec;
  each abbreviation by `cut -c1-8` and `cut -c61-64`.
- **Reads:** the Read tool on the brief, both scripts, the five parts, windows-raw ranges (340–509, 640–719,
  860–1089, 1160–1209, 1360–1424, 1580–1659, 1725–1986), review-raw ranges (2440–2469, 2620–2649, 3195–3455),
  `kit1/steps.sh`, `kit2/steps.sh`, `kit2/mutants.py`, `kit2/check_mutants.sh`, `review1/brief_r1.md`,
  `review1/review_r1.md` (1–60, 355–483), `review2/review_r2.md`, `review2/dispositions_r1.md`,
  `review2/dispositions_r2.md`, `ckit/msgs/r1_prompt.txt` and `ckit/msgs/r2_brief.txt`; `cat` of the manifest
  and `ckit/steps_table.txt`; `sed -n` line ranges of the raws, the drafts and the checker; `head -n 2` of the
  diff source and `head -n 3` of the spec; `sed -n l` of the diff's two header lines; `tail -c1` for final
  newlines.
- **Comparisons:** `cmp` and `diff` over process substitutions (raw cuts against masked sources, with the
  scripts' own `sed` expressions copied into my commands); `diff -u` of the two drafts to stdout.
- **jq:** field extraction by `select(.id==…)` and `startswith`; keys, lengths, counts and value checks on the
  JSON files; the review script's two assertions re-run; the merge re-run into `cmp`; the two fixture lists
  rebuilt from the fixture calls' own `jq -n` programs into `cmp`; tallies with `jq -n`.
- **Searches:** `/usr/bin/grep` (`-c -n -o -l -F -E -i`) on named single files; no recursive search, no
  `git grep`.
- **Other:** `awk` (fence toggling, line lengths, outside-fence listings), `wc -l`, `sort | uniq -c`, `cut`,
  `tr`; a shell loop measuring this report's own lines in code points, fed by a quoted heredoc.
- **Listings:** name-only `ls` of `ganl/`, `ckit/`, `ckit/vc/`, the frozen folder and its `parts/`,
  `ckit/msgs/`, `ckit/notices/`, `kit1/raw/` and `kit2/raw/`. The listing of `ganl/` names the two overlay
  folders; I did not list, open or glob either.
- **git, read-only:** `git log -1 --format='%H %s' aabcb47`; `git log -1 --format=%H` of `aabcb47` and of HEAD,
  compared in the shell; `git rev-parse aabcb47`; `git ls-tree -r --name-only aabcb47 -- valence_core <the
  spec>`, counted by `wc -l`; `git ls-tree --name-only aabcb47 -- valence_core/s/`.
- **Writes:** none. The one write attempted, this report with the Write tool at `ckit/vc/report_B_v1.md`, was
  refused (Departures, 3). No script, steps file, checker or self-test run; nothing on a model, a pod or a
  volume; no network.

## Departures

1. `git rev-parse aabcb47` (it printed the commit id that `git log -1 --format=%H` had already given) is not in
   item 1's literal list, which names `git rev-parse <rev>:<path>`.
2. The two `git ls-tree --name-only` calls at aabcb47 are item 1's kind, but they read tree names for item 24,
   beyond §2's stated use of git ("to check a commit id the raws name"). Both read-only; nothing under `data/`
   or `results/raw/` was touched.
3. Not a breach of a rule but of §4's form: the report is not at `ckit/vc/report_B_v1.md`. The Write tool refused
   the write ("Subagents should return findings as text, not write report files"); the report is delivered
   whole to the coordinating session instead. I tried no other route to write it.

No other departure.

## R3. Report `report_C_v1`, as returned

# G-ANL-s — blind values-check C: the second pass (report v1)

**78 items: 70 CONFIRMED, 4 IMPRECISE, 1 FAIL, 3 NOT CHECKABLE; 9 observations.**

Names. v1 and v2 are `ckit/vc/frozen_v1/` and `ckit/vc/frozen_v2/`. "entry" is `parts/entry.md`; "windows" and
"review" are the two raws; w0, w5_1, w5_2, r0 and r7 are the five parts; "head", "dispositions", A, B and
"trial" are the files under `frozen_v2/vc/`. A hunk is cited as `diff -U0` gives it, v1 then v2 (entry
-52,2/+52,3); a bare line number is v2's. There are 98 hunks: entry 12, w0 5, w5_1 1, w5_2 0, r0 5, r7 2,
`build_windows.sh` 25, `build_review.sh` 8, windows 31, review 9.

## Manifests

1. Both freezes against their manifests. CONFIRMED: `shasum -a 256 -c`, run in each folder, gives 10 of 10 OK
   (`checked_v1.sha256`, 968a07f2…122c) and 18 of 18 OK (`checked_v2.sha256`, e3ad3af4…c0f7).

## A. The changes from v1 to v2

### The entry (12 hunks)

2. entry -52,2/+52,3 (52–54), `place 1` and `check 1` "with no interpreter but `shasum`". Accounted: E2 (B obs
   1). CONFIRMED: `kit1/steps.sh`'s place and check modes call git, tar, ls, tr, mkdir, cp and `shasum` only.
3. entry -60,5/+61,7 (61–67): each mutant's battery as the harness's child `./python -I -B` with `TMPDIR` its own
   `runs/<id>/tmp`; "Neither window recorded the Python or numpy version."; review r1 "but `shasum`". Accounted:
   A item 47, A obs 5, E2. CONFIRMED: `kit2/mutants.py` lines 29–31 (`TMPDIR` the folder passed in; the child
   `["./python", "-I", "-B", …]`), 56 (`d = runs / m["id"]`) and 70 (`run_battery(tree, d / "tmp")`); no version
   string in the call and result records, the kit raws, `summary.json` or the end notices; `review1/review_r1.md`
   line 472 ("`shasum` only").
4. entry -79,2/+82,2 (82–83), "Every new check but CORE-STREAMS' `moved` half (N1) traced to a pass on b2".
   Accounted: A obs 6. CONFIRMED: `review2/review_r2.md`'s N1 says that half cannot be settled by reading.
5. entry -106,6/+109,9 (109–117): where the merge is shown, the checker's conditions, its fixture runs.
   Accounted: A item 82 with A obs 1, A obs 13, A item 85, E2. CONFIRMED: review §6 holds the delta (169 lines)
   and `mutants.json` (555) whole and `mutants_on_b1.json` as its m00; review r1's 60 are whole in review §1; the
   review builder's two `jq` assertions, re-run, hold (m00, then `review1/mutants_r1.json`'s 60 entries; the
   merge's sha256 equals `mutants.json`'s). The checker calls `jq`, grep, awk, mktemp, cmp, rm, head and cut; its
   file condition is its line 29; b2's banners at 771, 1250, 2549 and 4255 bound §6 (771–1249) and §11
   (2549–4254). Each fixture list opens with m00 and has unique ids (`jq`); each named condition has a failing
   fixture; the passing ones are m01, m03, m06 and m07 (first list) and m01, m05 and m06 (third), the last three
   at §6's edges.
6. entry -116,4/+122,5 and -121,8/+128,14 (122–132): the expects' form, Code's rule and the other reading.
   Accounted: A items 90 and 95. CONFIRMED by `jq` over `kit2/runs/summary.json`: Code's regex (J line 114026)
   matches 37 of the 78 expects (37 + 41 = 78); their first 25 characters begin the first kill in 66, the second
   in 5 (m13, m22, m23, m24, m36), the third in 1 (m17) and none in 6 (m62, m65, m68, m70, m71, m78), and a
   substring test gives the same. Stripping up to the first ": " gives the same counts within a kill, and 33 first
   and 45 not found at a kill's start (33 + 45 = 78). m13's "§5 OPERANT grid (held 7):" begins its kills 2 and 3;
   "INC+, A yes, B no -> INST" is in kill 2 alone. `report_w2.md` lines 43–48 give the "<coverage id>: …" form
   alone. Line 127's 71 and 7 still follow (66 + 5 = 71; 5 + 1 + 1 = 7).
7. entry -121,8/+128,14 (133–141): the case paragraph. Accounted: A item 97, A obs 10, A item 100. CONFIRMED by
   `jq`: m26, m28–m32, m39–m41, m44, m61 and m63–m67 each print their named case (m65's first kill holds "a median
   with no steered read of R_A's on disk"); m37's and m62's RP-BOUND kills end in three lists, only the third
   non-empty, a problem at CAP; m68's prints ['A+B'] and 'tau4-emptied:A+B'; m70's, m71's second and m78's end in
   eight booleans, the seventh, fifth and third False; m60 and m73 print [2, 2, 2, 2]; each of the eight expects
   listed equals its kill's check text, which lists cases. See observation 4.
8. entry -136,10/+149,11 (149–159): m02's 145; "one failing line"; the post-window call's interpreters.
   Accounted: A obs 7, A obs 3, E2. CONFIRMED: m02's tail reads "139/145"; the KIT TMP line holds no "FAIL"
   (`post_w2_check.sh` line 37); J line 113847 ran `shasum` and `jq`; `kit2/tmp/check_mutants.txt` is
   4abc1541…90fb (79 lines), equal by `cmp` to `review2/check_mutants_b2_final.txt`; `kit2/steps.sh` line 48
   writes it. See observation 5.
9. entry -158/+172,2 (172–173), the review raw's mutation list. Accounted: A obs 2. CONFIRMED (item 5).
10. entry -160,3/+175,4 (175–178), the assembly. Accounted: E2, B obs 7, B obs 6, A obs 4 with B item 62.
    CONFIRMED: both builders call `shasum` and `jq` and no other interpreter; both masks map tool-call ids to
    `<call-id>`, the windows mask alone the six task ids; `summary.json` is the only file shown without a final
    newline; `difbody` drops each header line's tab and what follows it.
11. entry -182,7/+198,7 (198–204): the `arm_status` quote, the checker's first draft, the matching. Accounted:
    A item 137, A obs 11, A item 90. CONFIRMED: the sentence is verbatim at b2 lines 282–284 (once in the joined
    text); the first draft (J line 111102) barred one range, and its fixture calls (J lines 111115 and 111129) ran
    against b1 and printed "battery lines 2504-3945", b1's §11 (banners at 2504 and 3946).
12. entry -190,7/+206,16 (206–215), the order bullet. Accounted: E1, A obs 8. CONFIRMED but for its date (item
    77): the order note (dee6e909…5712, 42 lines) is untracked; its option (ii), lines 37–39, needs "a new sha256,
    and its battery and mutation pass run again in a window"; `ckit/msgs/order_check.txt` line 1 gives the tool
    check and the recommendation of (i), and line 4 the start on 284; the note says "its line 285" (line 12);
    block v3's sentence starts on its line 284, inside its §3 (lines 139–291).
13. entry -190,7/+206,16 (216–221), the values-checks bullet, filling [[FILL-VC]]. IMPRECISE (§1.A.1): its
    figures hold (item 73; briefs A and B allow only `shasum` and `jq`), but no finding and none of E1–E3
    accounts for the bullet or for [[FILL-VC-C]]; its "re-checked every finding at its source" is item 78's
    process claim. Proposed, after E3 in the dispositions: "- **E4**, the entry's values-checks bullet:
    [[FILL-VC]] filled with both reports' counts and what Code applied, with [[FILL-VC-C]] and
    [[FILL-VC-C-DEPARTURES]] left for the second pass."
14. entry -208,4/+233,16 (233–248): both subagents' departures, Code's placement, Still open. Accounted: both
    "Departures … declared in the entry", E1. CONFIRMED: A's five and B's three as their Departures sections
    give them; `order_check.txt` line 8 (results/raw only on the PI's word; "didn't say scratch"; the PI told and
    asked; the file left exactly as it is); `ckit/msgs/w2_close.txt` line 21's "write down the reason" names no
    place.
15. The entry's placeholders. CONFIRMED: v2 holds 23 [[FILL-…]] tokens: v1's 21, less FILL-VC and
    FILL-VC-DEPARTURES, plus FILL-VC-C, FILL-VC-C-DEPARTURES, FILL-PLACEMENT and a second FILL-VC-RAW
    (21 − 2 + 4 = 23); no other unfinished text.

### The windows raw's head (w0, 5 hunks; windows lines 1–19 equal w0 by `cmp`)

16. w0 -3,2/+3,2, "(no interpreter but `shasum` and `jq`)". Accounted: E2. CONFIRMED (item 10).
17. w0 -6/+6, "Nothing here is of record; G-ANL-s's run of record is not in this raw." Accounted: B item 16 by B
    obs 10. CONFIRMED: B obs 10's words.
18. w0 -8,2/+8,2, "Masked where they occur". Accounted: B obs 7. CONFIRMED.
19. w0 -11,3/+11,4 (11–12), the added final newline, "only `kit2/runs/summary.json`, §6". Accounted: B obs 6.
    CONFIRMED: no other file shown lacks one; the builder fails unless NONL names that file alone.
20. w0 -11,3/+11,4 (13–14), "files are as they stand in scratch, each kit file and the post-window check named
    with its sha256 and line count in §1." IMPRECISE: the checker's fixture lists (`kit2/fx/fixtures.json`,
    `fixtures2.json`, `fixtures3.json`) are kit files, so the w2 request says at windows line 1008 ("In kit2 but
    used by no step: fx/ …", beside two files §1 lists), and §1 does not name them; the review raw's head names
    them by sha256 and line count and its §7 shows them. B item 21's second form kept v1's sentence, which spoke
    only of the files shown. Proposed: "…files are as they stand in scratch, each kit file shown here and the
    post-window check named with its sha256 and line count in §1 (the checker's fixture lists, `kit2/fx/`, are
    named so and shown in the review raw)." Or add the three to §1's loop.
21. w0 -15,3/+16,3, Contents "§1 the kits and the post-window check". Accounted: B obs 4. CONFIRMED: it equals
    §1's heading (windows 20); no text names §1 by its old name.

### w5_1 and w5_2

22. w5_1 -5,2/+5,2 (windows 397–398), "with no interpreter but `shasum`". Accounted: E2. CONFIRMED (item 2).
    w5_2 has no hunk.

### The review raw's head (r0, 5 hunks; review lines 1–29 equal r0 by `cmp`)

23. r0 -3,5/+3,5, rewrapped with "(no interpreter but `shasum` and `jq`)". Accounted: E2. CONFIRMED: block v3
    is cf6c90a0…953d, 389 lines, at the path named.
24. r0 -9,3/+9,3, "Masked where they occur", `<call-id>` added. Accounted: B obs 7. CONFIRMED: the review mask
    maps tool-call ids; the review raw's one `<call-id>` is this line's own.
25. r0 -16,2/+16,2, review r1 "with no interpreter but `shasum`". Accounted: E2. CONFIRMED (item 3).
26. r0 -21/+21,3, step 5 on the brief's 4,320. Accounted: A obs 9, B obs 9. CONFIRMED: `ckit/msgs/r2_brief.txt`
    line 6 gives "4,320 lines" and it holds no sha256; it equals J line 112785's `input.prompt` (`cmp`); J line
    112676's `wc -l` printed 4320; three Edits to b2 follow (J lines 112703, 112705, 112707), and none after
    them; b2 has 4,321 lines, as `review2/review_r2.md` line 5 gives.
27. r0 -24,2/+26,3, step 6. Accounted: B items 58 and 59. CONFIRMED (items 5 and 11).

### The review raw's §7 lead (r7, 2 hunks; review lines 3292–3305 equal r7 by `cmp`)

28. r7 -1,2/+1,3 (review -3289,2/+3292,3): "no interpreter but `jq`", the failing fixtures, the list-level
    checks. Accounted: B item 59, A obs 12, E2. CONFIRMED (item 5).
29. r7 -10,3/+11,3 (review -3298,3/+3302,3): "against b1, before its three edits"; f3b4c8fe…4739. Accounted: B
    obs 11. CONFIRMED: J lines 111115 and 111129; three Edits to the checker (J lines 112805, 112807, 112809),
    and no other Edit or Write to it, before the frozen checker's call (J line 112913, against b2); the checker
    is f3b4c8fe…4739, 44 lines.

### The review raw's other hunks

30. review -1208/+1211, "whole but for the tab and file time in its two header lines (878 lines)". Accounted:
    B item 62. CONFIRMED: `difbody`'s `sed` acts on lines 1–2 only; the block is unchanged.
31. review -3203/+3206, "The checker's output on b2 (`check_mutants.sh`; no interpreter but `jq`) (79 lines)".
    Accounted: E2. CONFIRMED.
32. The review raw's fenced blocks. CONFIRMED: each review hunk lies outside the fences (an `awk` toggle); no
    block changed.

### The windows raw's other hunks

33. windows -19/+20 and -21/+22,2, §1's heading and lead. Accounted: B item 21, B obs 4. CONFIRMED: rows 40–59,
    the kits' raw files, follow rows 26–39; `post_w2_check.sh` is row 60, last.
34. windows -25/+27 and -27/+29, "1 line". Accounted: B obs 3. CONFIRMED (item 35).
35. windows -37,0/+40,20, the twenty kit raws. Accounted: B item 21. CONFIRMED: each changed row's sha256
    (`shasum -a 256 | cut -c1-64`) and line count (`wc -l`) recomputed and compared in the shell, 22 rows
    (2 + 20), none differs; the 35 rows (26–60), rebuilt in order, show no diff.
36. windows -343/+365,3, the §3 sentence. Accounted: B item 37, its proposal verbatim. CONFIRMED (item 5).
37. windows -382/+406, "Printed (the last line is the app's):". Accounted: B obs 5. CONFIRMED: the block
    (409–412) ends with the app's "Shell cwd was reset to <repo>".
38. windows -475/+499, -682/+706, -1172/+1196, -1390/+1414, -1609/+1633, -1621/+1645, -1755/+1779, "Printed (all
    of it the app's):". Accounted: B obs 5. CONFIRMED: each block is one app line (six background starts, then
    the TaskStop's result).
39. windows -493/+517, -700/+724, -1190/+1214, -1408/+1432, -1639/+1663, the background output labels.
    Accounted: B item 32 with B obs 2. CONFIRMED: the files of `<bg-1>` to `<bg-5>` have 5, 5, 6, 6 and 6 lines,
    each ending in a blank line and "[exited with code 0]".
40. windows -1082/+1106, "`kit2/tmp/check_mutants.txt` (79 lines; the checker's output):". Accounted: B obs 2.
    CONFIRMED.
41. windows -1749/+1773 and -1751,2/+1775,2, the TaskStop's label and block. Accounted: E3. CONFIRMED (item 49).
42. windows -1761/+1785, "The cap timer's output file (2 lines; both lines are the app's; the timer printed
    nothing):". Accounted: B item 32. CONFIRMED: `<bg-6>`'s file is a blank line and "[killed]".
43. windows -1768/+1792,3, the post-window lead. Accounted: B item 36, B obs 1, E2. CONFIRMED but for its
    ordinals (item 76): `post_w2_check.sh` (fd424fcb…3321) runs git, awk, sort, find, sed, paste, cmp, wc, tr,
    ls, grep, pgrep and mkdir; the call shown is J line 113847, which also ran `shasum` and `jq`; J line 114087's
    "(re-run)" section prints the same lines as J line 113848 (`diff`: equal), before the report (J line 114158,
    its message `ckit/msgs/w2_report.txt` by `cmp`), whose line 66 reads "printed, and printed again just now".
44. windows -1980,0/+2007, "It has no final newline; one is added to close the fence." Accounted: B obs 6.
    CONFIRMED: `summary.json`'s last byte is "]" (`kit2/mutants.py` line 81 adds no newline).

### The builders

45. `build_windows.sh`, 25 hunks. CONFIRMED, each accounted: line 2 (E2); `DATE` check 14, TMPOUT and NONL
    17–18, the NONL check and `mv` 157–159 (B obs 8, B obs 6); `body` 27, 29 (B obs 6); `outfile`'s label and
    note 31–32, 34, 36–38 (B obs 2, B obs 3); `call`'s labels and language 42–44, 46–48 (B obs 5, E3); APP and
    its uses 51, 78, 88, 91 (B obs 5); the output labels 58–59, 92 (B item 32); the kit raws' labels 64 and check
    2's 84 (B obs 2); §1's heading, lead and twenty files 98–100, 105–109 (B item 21, B obs 4); "1 line" 111–112
    (B obs 3); §3's sentence 123–125 (B item 37); the first call's label 132–133 (B obs 5); the post-window lead
    143–145 (B item 36); §6's note 151 (B obs 6). Its strings give the v2 labels.
46. `build_review.sh`, 8 hunks. CONFIRMED, each accounted: line 2 (E2); `DATE` check 14 and `mkdir` after the
    two assertions, 49 (B obs 8); TMPOUT and NONL 16–17, the check and `mv` 97–99 (B obs 8, B obs 6); `body` 23
    (B obs 6); the diff label 71 (B item 62); the checker label 90 (E2).

### Form

47. The entry, the parts and the raws. CONFIRMED: no line over 118 code points (entry and parts whole; the raws
    outside the fences, by an `awk` toggle under `LC_ALL=en_US.UTF-8` and `grep -c -E '^.{119,}'`); no tab;
    fences balanced and alternating, 71 blocks in windows and 20 in review; hashes in prose as 8…4 or in full,
    commits as 7-character ids; no absolute local path, user or session name or id, task or tool-call id, email
    address or clock time.
48. The builders, over the whole of each v2 file (§1.A.5). FAIL: `build_windows.sh` has 14 lines over 118 code
    points (2, 44, 45, 52, 84, 92, 99, 124, 132, 143, 144, 151, 155, 158), 11 new or changed (all but 45, 52
    and 155; 11 + 3 = 14); `build_review.sh` has 6 (2, 31, 48, 71, 83, 90), 3 new or changed (2, 71, 90;
    3 + 3 = 6). v1 had 7 and 5; brief B's form rule covered only the raws. No tab. Proposed: wrap each line to
    118 code points; or, if the builders stay out of every commit, add to the dispositions: "The two builders
    are scratch tools, never committed; their lines are not held to 118 code points."

## B. The TaskStop's call record

49. CONFIRMED: `extra_calls_v1.jsonl` and `extra_calls.jsonl` differ only in record 3's `cmd` (the rest equal by
    `jq -c 'del(.cmd)'`); v1's was a rendering, "TaskStop <bg-6>"; the new one equals J line 113806's input
    (`jq -c`, `cmp`); `ckit/extra_calls.jsonl` (d4aeda16…2b84) equals the frozen copy; the windows builder's own
    `mask` of that `cmd` equals windows line 1776, of J line 113807's result line 1782, and of `<bg-6>`'s file
    lines 1788–1789 (`cmp`, each silent).

## C. The two reports, as extracted

50. A. CONFIRMED: equal by `cmp` to J line 115928's field from its title line (its line 18) to its end, line 494
    (494 − 18 + 1 = 477 lines).
51. B. CONFIRMED: equal by `cmp` to J line 115789's lines 38–455, between the markers at 37 and 456, each with
    its two leading spaces removed (455 − 38 + 1 = 418 lines, every one of which began with two spaces).
52. head's account of the hand-backs. CONFIRMED: A's cover note (the field's lines 1–17) restates the head line,
    both FAILs and departures 1–5; B's restates the head line, its findings in short and departures 1–3, and
    names a local path; each report's departures give the Write tool's refusal. See observation 1.

## D. The new files

53. head lines 1–7. CONFIRMED: `build_vcraw.sh` calls `shasum` and no other interpreter; `checked_v1.sha256` is
    968a07f2…122c and names ten files (A's entry; B's two raws, five parts and two builders); briefs A and B, and
    this one, allow only `shasum` and `jq`, and the reports run nothing on a model. See observation 7.
54. head lines 9–13. CONFIRMED: each report is as returned, byte for byte and unwrapped (items 50–51); the means
    named, `jq` and, for B's two spaces, `sed`, reproduce both.
55. dispositions lines 5–6, the reports' line numbers. CONFIRMED: A's are v1 entry's (item 82's L106–107, item
    137's L182–184), B's are v1 raws' and parts' (item 21's `w0_head:12–13`, item 37's windows 343).
56. Item 47. CONFIRMED (item 3; `kit2/mutants.py:29–31` and `:70` as cited).
57. Item 82. CONFIRMED: applied (item 5); the words quoted are in entry 112–113. See observation 6.
58. Item 85. CONFIRMED: applied with A obs 13's file condition; "first" is gone, and the entry no longer orders
    the fixture runs and the run on the list.
59. Item 90. CONFIRMED: J line 114026's regex and its 25-character start test, as quoted; the re-run's counts as
    item 6; `ckit/msgs/w2_close.txt` line 9 gives the other reading's figures and its words. Its date: item 77.
60. Item 95. CONFIRMED (item 6).
61. Item 97. CONFIRMED: the string quoted is in m65's first kill (`jq` `contains`).
62. Item 100. CONFIRMED (item 7).
63. Item 137. IMPRECISE: "(b2:281–284)"; line 281 holds the previous sentence, and the sentence quoted starts on
    line 282. Proposed: "- **Item 137 (FAIL):** applied. The entry quotes b2's `arm_status` docstring sentence
    whole (b2:282–284)."
64. Items 123, 140 and 150. IMPRECISE: "no change" holds for item 150's text (v1 entry 212–217, unchanged), but
    item 123's sentence changed (entry 175, by E2), and item 140's line too (entry 206, by E1, its "sent on
    2026-12-03" kept). Proposed: "- **Items 123, 140 and 150 (NOT CHECKABLE):** no change on their account. Item
    123's sentence now reads "no interpreter but `shasum` and `jq`" (E2), and item 140's line carries E1's
    words, its "sent on 2026-12-03" kept. Item 150's count is made over the staged diff at the commit."
65. Report A's observations. CONFIRMED: 1, 2, 3, 6, 7, 8, 10, 11 and 13 applied (items 5, 9, 8, 4, 8, 12, 7, 11
    and 5); 4 with B item 62 (items 10, 30); 5 (item 3); 9 (item 26); 12 (item 28); 14 asks no change, and none
    was made (commits stay 7-character ids).
66. "Departures 1–5" of A. CONFIRMED (item 14).
67. B item 21. CONFIRMED: applied as rows 40–59 and §1's heading and lead (items 33–35); the head's sentence is
    item 20.
68. B items 32, 37, 58, 59 and 62. CONFIRMED: applied as proposed (items 39 and 42, 36, 27, 28, 30); 58 and 59
    with "a failing fixture", the count failing at 0 and at 14, §6 at three places.
69. B's NOT CHECKABLE items. CONFIRMED: 16 reworded (item 17); 36 rewritten (item 43); 48 rests on A's item 18,
    CONFIRMED there, and block v3's path, sha256 and 389 lines hold (item 23); 19, J line 113719 before 113725;
    75, the three Edits (item 29); 15, 20, 61 and 69 keep their claims' words (w0 5; w0 12–13; review 56, 2096
    and 3306–3312; r7 1's "Before window 2").
70. Report B's observations. CONFIRMED: 1 per run (items 2, 3, 5, 8, 10, 16, 22–25, 28 and 31; review r2 keeps
    "no interpreter" at entry 81, as `review2/review_r2.md` line 3 allows); 2, 3, 4, 7, 9, 10 and 11 (items
    39–40, 34, 21 and 33, 18 and 24, 26, 17, 29); 5 (items 37–38); 6 (items 19, 44, 45 and 46); 8 (items 45–46);
    12 asks no change, and none was made.
71. "Departures 1–3" of B. CONFIRMED (item 14).
72. E1, E2 and E3. CONFIRMED: E1's quoted "sent on 2026-12-03 and placed untracked without the PI's word" is
    entry 206 (items 12, 14); E2 per run (item 70); E3 (item 49).
73. The counts. CONFIRMED: A's head line gives 151 items (140 + 6 + 2 + 3), 14 observations; B's 85
    (70 + 6 + 0 + 9), 12; each tally recounts from the items; both FAILs (A's 95 and 137), all twelve IMPRECISE
    items and 24 observations are applied, A's 14 and B's 12 asking none (14 + 12 − 2 = 24).
74. `build_vcraw.sh`, read and not run. CONFIRMED: no interpreter but `shasum` (beside grep, tail, od, tr, mkdir,
    cat, printf, sed, cmp, wc, mv and cut); it writes only in `ckit/out/`, a `.partial` then `mv`; it checks
    `DATE`, placeholders and widths in head and dispositions, a residual pattern in every input and in the raw,
    final newlines, each title line, each report and the dispositions whole by `cmp`, and nothing after them.
    It does what head says. See observations 2 and 8.
75. The trial. CONFIRMED (`cmp` of each `sed -n` range): lines 1–14 are head; 15 "## R1. Report `report_A_v1`,
    as returned"; 16 blank; 17–493 A; 494 blank; 495 R2's title; 496 blank; 497–914 B; 915 blank; 916–1001
    dispositions; nothing else (14 + 1 + 1 + 477 + 1 + 1 + 1 + 418 + 1 + 86 = 1001).

## Not checkable

76. The post-window runs' ordinals ("the call that first ran it", "A second run": windows 1792–1793; B item 36's
    disposition). NOT CHECKABLE: J line 113702, a Bash call after the script's last Edit (J line 113700) and
    before `mutate 2`'s call (J line 113719), names the script in its input, and the fields §1.E lets me read
    do not show whether it ran the script or only, say, checked its syntax. No other Bash call before J line
    113847 names it.
77. The dates "sent on 2026-12-03" (entry 206, E1), "on 2026-12-03 Code placed" (entry 242) and "its call of
    2026-12-03" (dispositions 16, J line 114026). NOT CHECKABLE in the fields I may read. Indirect evidence
    agrees: the order note is dated 2026-12-03 (its line 3 and its name); `ckit/msgs/w2_grant.txt` and
    `w2_close.txt`, before and after J line 114026, cite the coordinating session's folder for 2026-12-03.
78. dispositions lines 3–5 and entry 219: each finding "re-checked at its source before it was applied", and by
    which tool. NOT CHECKABLE as process; each re-check I repeated (items 6, 7, 26, 29, 49) gives the result the
    dispositions state.

## Observations

1. head lines 10–12: for B, the extraction also left out the app's lines around the hand-back (three before
   the cover note; a closing tag, a blank line and an app note after the end marker) and the two marker lines.
   Suggest adding: "; and, in B's case, the app's lines around the hand-back and the two marker lines".
2. The values-check raw will carry report A's 162 lines over 118 code points, as returned (B has none);
   `build_vcraw.sh` measures head and dispositions only. head could say so.
3. `build_review.sh` line 40: `difbody` adds a missing final newline without noting it in NONL, so the
   "none is expected" check (97–99) covers `body` alone. No effect now: the diff file ends with a newline.
4. entry 139–140, "m11, m14, m15, m43, m46, m48, m51 and m55 name the check's own list": by report A's item 100
   criterion as written ("name the whole check while their kill prints a bracketed list"), m22, m23, m24 (their
   second kills) and m50 qualify too; their checks state rules, not lists of cases. Suggest naming the
   criterion, or adding the four.
5. entry 152–153, "the call that ran it also ran `shasum` and `jq`": two calls ran it (item 43), and the second,
   J line 114080, ran `jq` but not `shasum`. Suggest "the call that first ran it", as windows line 1792 has it.
6. dispositions line 12, item 82 "in observation 1's words": the text quoted is item 82's proposal with A obs
   1's "the review raw's §6" and "its §1". Suggest "applied as proposed, with observation 1's possessive:".
7. head line 5, "their five head parts": two are heads (w0, r0) and three are section leads (w5_1, w5_2, r7).
   Suggest "their five parts".
8. `build_vcraw.sh` lines 7, 22 and 25 are over 118 code points (as item 48).
9. [[FILL-VC-RAW]] stands twice in the entry (lines 174 and 216); one fill serves both.

## Commands, by kind

- Digests: `shasum -a 256 -c` in each freeze folder; `shasum -a 256` of each file cited, abbreviated by
  `cut -c1-8` and `cut -c61-64`; full values compared in the shell.
- Comparisons: `diff -U0` of v1 against v2; `cmp` and `diff` over `sed -n` ranges by process substitution, with
  the builders' `mask` and `difbody` expressions copied into my commands.
- `jq`: fields of the call records and `summary.json`; counts and tallies; Code's expect rule, the other reading
  and the review builder's two assertions, re-run; arithmetic with `jq -n`.
- J: `sed -n` of one line into `jq`, at §1.E's lines and fields; for the path-tail check, `/usr/bin/grep -n -F`
  of the tail, then each listed line's type and, on assistant records, each tool_use's name and
  `input.file_path` (paths masked in my output).
- Text tools: `/usr/bin/grep` (`-n -c -o -E -F -i -v -w`) on named files, never recursive; `awk` (fence
  toggles, fields); `wc -l`, `tr`, `cut`, `sort`, `uniq`, `head`, `tail`, `cat -n`, `fold`, `od`, `seq`;
  `printf` of this report's text, from a shell variable, through the same width and screen checks.
- Listings: name-only `ls`; one `find` over the freezes pruning `*/ckpt` and `*/reports`.
- git, read-only: `git log --format` of ids and subjects; a bare `git status --porcelain`, piped to grep.
- The Read tool: the brief, head, dispositions, both reports, `build_vcraw.sh` and other in-scope files.
- Nothing else: no interpreter but `shasum` and `jq`; no script, builder, steps file, checker or self-test run;
  nothing on a model, a pod or a volume; no network; no file written.

## Departures

1. Redirections to `/dev/null` (`> /dev/null`, twice; `2>/dev/null` on a `cat -A`; a `tee /dev/null`) and,
   twice, to `/dev/stdout`. None wrote a file. One of the latter printed past the tool's display limit, and the
   app kept that output in its own results folder; I did not open it.
2. A `tail -c1` loop over the glob `ckit/msgs/*.txt` read the last byte of two message files outside §2's list
   (`expect_question.txt`, `expect_ruling.txt`) and printed nothing from them; a name-only listing showed a
   third, never opened.
3. For §1.E's path-tail check I printed the type of each listed J line, among them records of types §3 rule 5
   bars (file-history-delta, api-request-blob, attachment); nothing else of them was printed.

## R4. Report `report_D_v1`, as returned

# G-ANL-s — blind values-check D: the third pass (report v1)

**48 items: 42 CONFIRMED, 3 IMPRECISE, 2 FAIL, 1 NOT CHECKABLE; 7 observations.**

Names. v2 and v3 are `ckit/vc/frozen_v2/` and `ckit/vc/frozen_v3/`. "entry" is `parts/entry.md`;
"windows" and "review" are the two raws; w0, w5_1, w5_2, r0 and r7 are the five parts; "head",
"dispositions", C and "trial" are `vc/head.md`, `vc/dispositions.md`, `vc/report_C_v1.md` and
`vc/2026-12-03_s-ganl_valuescheck_trial.md`. J is the session's transcript. A hunk is cited as
`diff -U0` gives it, v2 then v3 (entry -152,3/+154,3); a bare line number is v3's. The sixteen files of
brief D's §1.A hold 18 hunks: entry 6, `build_windows.sh` 1, `build_review.sh` 1, windows 1, head 2 and
dispositions 7; the other ten have none. The trial, in both freezes, has 11 hunks and is checked whole
(item 46).

## Manifests

1. Both freezes against their manifests. CONFIRMED: `shasum -a 256 -c`, run in each folder, gives 18 of
   18 OK for v2 (`checked_v2.sha256`, e3ad3af4…c0f7) and 21 of 21 OK for v3 (`checked_v3.sha256`,
   99c95ef3…7f51), run twice; a pruned `find` lists no other file in either folder. By the two name
   lists (`cut`, `sort`, `diff`), v3 holds v2's files but `extra_calls_v1.jsonl`, and adds C,
   `vc/extract_report.sh`, `msgs/expect_question.txt` and `msgs/expect_ruling.txt`.

## A. The changes from v2 to v3

### The ten files with no hunk

2. w0, w5_1, w5_2, r0, r7, review, `extra_calls.jsonl`, `vc/build_vcraw.sh`, `vc/report_A_v1.md` and
   `vc/report_B_v1.md`. CONFIRMED unchanged: `cmp` silent on each pair. No disposition calls for
   a change to any of them: observation 8's `build_vcraw.sh` is declared, not applied, and observation 3
   leaves the review raw unchanged (item 18).

### The entry (6 hunks)

3. -124,9/+124,10 (124–127), the rule of record. Code's rule, the first 25 characters after a leading
   coverage id, at a kill's start: the first kill in 66, the second in five (m13, m22, m23, m24, m36),
   the third in one (m17), none in six (m62, m65, m68, m70, m71, m78). CONFIRMED: the rule J line
   114026 runs, re-run by `jq` on `kit2/runs/summary.json`, gives these classes and ids, and its strip
   takes off exactly the 37 expects that begin with a coverage id (the other 41: 78 − 37). Accounted: E5.
4. Same hunk (127), "Tested within a kill's text instead of at its start, they give the same class for
   every mutant." CONFIRMED: the same 25 characters, tested as a substring, give the same class to each
   of the 78. Accounted: E5 (the ruling's line 11).
5. Same hunk (128–129), the six by eye and the totals. CONFIRMED: read by eye in `summary.json`, the
   expects of m62, m65, m68, m70 and m78 shorten their first kill's check and m71's its second, as
   `ckit/msgs/w2_close.txt` line 9 also reads them; the first kill in 66 + 5 = 71 and among the kills
   in 5 + 1 + 1 = 7 (`jq -n`).
6. Same hunk (129–131), m13. CONFIRMED: its 25 characters, "§5 OPERANT grid (held 7):", begin its
   second and third kills, two grid cells' checks, and the first match, kill 2, is its own cell (INC+,
   A yes, B no -> INSTRUMENTAL), by `jq` (`startswith` over m13's kills) and against its expect.
   Accounted: E5 (the ruling's line 14).
7. Same hunk (131–133), the coordinating session's close check. CONFIRMED: the strip through the first
   ": " (by `index`) reaches into 39 of the 41 expects with no coverage id (m14 and m15 hold no ": ");
   at a kill's start it gives 33 first and 45 none (33 + 45 = 78), and within a kill's text item 3's
   classes, mutant for mutant. "found within" is from `w2_close.txt` line 9; `expect_ruling.txt`
   withdraws it (line 8) after its check by `jq` (line 3). Accounted: E5 (the ruling's line 13).
8. -139,3/+140,4 (140–142), "Where the expect is the check's whole text, it names no narrower case, and
   the kill prints the check's own list (m11, m14, m15, m22–m24 at their second kills, m43, m46, m48,
   m50, m51 and m55) or its values (m01, m04, m05, m20 and m54)." FAIL. Accounted: C's observation 4.
   Evidence, by `jq` on `summary.json` (Code's strip; the expect equal to one of the 162 "[PASS]" check
   texts of `kit2/raw/analyze_out.txt`; then what the matched kill prints after that text): the
   criterion as stated holds for 40 mutants, not 17. After the check's text their kills print a
   bracketed list in 12 (the twelve named), a tuple in 5 (the five named), a dict in 9 (m06, m07, m08,
   m18, m33, m34, m35 and m45, and m36 at its second kill), another value in 3 (m13's second kill
   "UNRESOLVED", m56 "no-arm:pi-stop", m76 a hash) and nothing in 11 (m02, m03, m10, m12, m16, m17 at
   its third kill, m25, m47, m49, m57 and m59). The lists name 17 of the 40, and "the kill prints the
   check's own list … or its values" is false for the 11. Proposed: "Where the expect is the check's
   whole text (40 mutants), it names no narrower case; after that text the kill prints the check's own
   list (m11, m14, m15, m22–m24 at their second kills, m43, m46, m48, m50, m51 and m55), its values
   (m01, m04–m08, m13 at its second kill, m18, m20, m33–m35, m36 at its second, m45, m54, m56 and m76)
   or nothing (m02, m03, m10, m12, m16, m17 at its third, m25, m47, m49, m57 and m59)." Or, to keep
   the 17: "Where the expect is the check's whole text and the kill prints a bracketed list or a tuple
   after it, the expect names no narrower case: the check's own list (m11, m14, m15, m22–m24 at their
   second kills, m43, m46, m48, m50, m51 and m55) or its values (m01, m04, m05, m20 and m54)."
9. Same hunk (142–143), m63 "fails exactly the three read-1 cases review r2's N3 says need b2's
   change, and not the read-2 case b1's law also finds": v2's words, rewrapped. CONFIRMED against m63's
   kill in `summary.json` and N3 (`review2/review_r2.md` lines 51–57).
10. -152,3/+154,3 (154–156), "the call that first ran it also ran `shasum` and `jq`". CONFIRMED: J line
    113702 only runs `bash -n` on the script; J line 113847 is the first run, and its command also runs
    `shasum` and `jq`; J line 114080 runs it again, with `jq` and no `shasum`; their printed texts (J
    lines 113848 and 114087) are equal. The J lines naming the script show its Write and two Edits
    before J line 113702, and no other run of it before J line 113847. `post_w2_check.sh` (44 lines)
    runs no interpreter. Accounted: C's observation 5.
11. -203,2/+205,2 (205–206), the declared items: "the expect matching's rule, with the six it leaves to
    the eye". CONFIRMED: the six are item 3's none class, read by eye in item 5. Accounted: E5.
12. -220,2/+222,7 (222–228), C's account. CONFIRMED against C's head line (78 items: 70 CONFIRMED, 4
    IMPRECISE, 1 FAIL, 3 NOT CHECKABLE; 9 observations), its items and the dispositions: the four
    IMPRECISE items (13, 20, 63, 64) and observations 1–7 applied; of the NOT CHECKABLE items, 76
    settled by J line 113702 (`bash -n`, a syntax check), 77 and 78 no change; the FAIL (48) and
    observation 8, lines over 118 code points in `build_windows.sh`, `build_review.sh` and
    `build_vcraw.sh`, declared; observation 9 asks for no change. Accounted: E6.
13. -241/+248,7 (248–254), C's departures. CONFIRMED against C's Departures 1–3 (its lines 332–340),
    but for one clause (observation 1). "placed while it ran" holds by J: the call that wrote the two
    messages, J line 117213, falls between C's launch (J line 116951) and its hand-back (J line
    117438). Accounted: E6.
14. The placeholders: 23 `[[FILL-…]]` tokens (`grep -o`), skipped as the brief says; the two new ones,
    at 228 and 254, are E6's places for this pass. No other unfinished text in the hunks. CONFIRMED.

### The builders and the windows raw

15. `build_windows.sh` -103,0/+104 (104): §1's list (102–114) gains `kit2/fx/fixtures.json`,
    `kit2/fx/fixtures2.json` and `kit2/fx/fixtures3.json`, after `kit2/mutants_on_b1.json` and
    `kit2/mutants_b2_delta.json` ("after the merge's two files"). CONFIRMED (read, not run): the raw
    holds what the line writes (item 16). Accounted: C's item 20, in its second form.
16. Windows -35,0/+36,3 (36–38): `kit2/fx/fixtures.json` f8b91f6f…1a55, 72 lines; `fixtures2.json`
    0ef1e9dd…6dc0, 16 lines; `fixtures3.json` 98ba519d…a906, 15 lines. CONFIRMED: `shasum -a 256` and
    `wc -l` on each file in `kit2/fx/`; each full hash found by `grep -n -F` at its row, and in the
    review raw's rows 47–49, which hold the same three rows.
17. Consistency: §1 now names each kit file. CONFIRMED: its fence (25–64) lists 37 kit files at rows
    26–62 (kit1 11, kit2 26, none under `runs/mNN/`) and `post_w2_check.sh` at 63, the same 37 names a
    pruned `find` over `kit1/` and `kit2/` gives outside `runs/mNN/` (`diff` of the sorted lists). So
    w0's "each kit file and the post-window check named with its sha256 and line count in §1"
    (windows 13–14) now holds; §1's lead (22–23) and "After the window" (1795–1797) still hold.
18. `build_review.sh` -40/+40 (40): `difbody` now adds a file it closes with a newline to NONL, as
    `body()` does (23). It is called at 73, inside the group of 50–97, in the builder's own shell, so
    the check at 98 sees it. CONFIRMED (read, not run): `review2/diff_b1_b2.txt` ends with a newline,
    so nothing is added and the review raw is unchanged (item 2), as the dispositions say; see
    observation 4. Accounted: C's observation 3.

### The head (2 hunks)

19. -5,3/+5,8 (5–12), the first paragraph. CONFIRMED: "five parts" (C's observation 7); the second
    freeze, `e3ad3af4…c0f7` (`cut`), with 18 files, and the third, with 21, as item 1 lists them: the
    ten, the call record and its earlier form, the two reports, the dispositions, the head, the builder
    and the trial (10 + 2 + 2 + 1 + 1 + 1 + 1 = 18), then 18 − 1 + 4 = 21 (`jq -n`). "Each subagent ran
    with no interpreter but `shasum` and `jq`" holds for C by its commands section, and for this pass.
    Accounted: C's observation 7 and E7.
20. -9,5/+14,8 (14–21), the second paragraph. CONFIRMED claim by claim in items 36–41. Accounted: C's
    observations 1 and 2 and E7, but for one clause (item 33).

### The dispositions (7 hunks)

21. -5,2/+5,3 (5–7), the opening: report C's line numbers are the second freeze's files (as brief D
    says), and the passes split at the second freeze. CONFIRMED as true; but no finding of C and none of
    E5–E7 accounts for it (item 33).
22. -12,2/+13,2 (13–14), item 82: "applied as proposed, with observation 1's possessive:". CONFIRMED:
    C's observation 6's suggested words, verbatim.
23. -24/+25,2 (25–26), item 90's new sentence: true (E5; `expect_ruling.txt`). IMPRECISE: the sentence
    before it (22–24), unchanged, "The entry now gives … and the other reading with the coordinating
    session's words, "within a kill's text, not at its start"", no longer holds: the phrase is in v2's
    entry once and in v3's not at all (`grep -c`), and v3 states Code's rule as the rule of record.
    Proposed (22–26, from "The entry now gives"): "At the second freeze the entry gave the expects' form
    (37 after a coverage id, 41 alone), Code's rule with its start test, and the other reading with the
    coordinating session's words, "within a kill's text, not at its start". Code's report, in the
    windows raw, gives the 37's form alone; the entry says so. After the second freeze, the coordinating
    session ruled for Code's rule alone, and the entry now states it as the rule of record (E5, below)."
24. -27/+29 (29), item 95: "The entry states both; E5 keeps the first." IMPRECISE: v3 no longer states
    the other reading's characters for m13 ("INC+, A yes, B no -> INST": once in v2's entry, none in
    v3's, by `grep -c`), as E5 says ("m13 is stated under Code's rule alone"). Proposed: "The entry
    stated both at the second freeze; under E5 it states the first alone."
25. -29,4/+31,5 (31–35). CONFIRMED: item 100's new sentence (C's observation 4 did widen the entry's
    sentence: item 8); item 137's "b2:282–284" (C's item 63: the sentence runs from line 282 to 284 of
    `b2/scripts/s_analyze.py`); items 123, 140 and 150, "no change on their account", with E2's words
    in item 123's sentence and E1's in item 140's, its "sent on 2026-12-03" kept (C's item 64's
    proposal, verbatim).
26. -65/+68 (68), report B's observation 1: "the call that first ran it also ran `shasum` and `jq`".
    CONFIRMED as item 10. Accounted: C's observation 5.
27. -86,0/+90,50, E4 (90–91). CONFIRMED against v1's and v2's entries: v1 line 196 "- **The blind
    values-check** ([[FILL-VC]])." and line 208 "[[FILL-VC-DEPARTURES]]"; v2 lines 216–221 fill the
    bullet with A's and B's counts and what Code applied, leaving [[FILL-VC-C …]] (220–221) and
    [[FILL-VC-C-DEPARTURES]] (241). Accounted: C's item 13, in its words but for the placeholders' names.
28. Same hunk (93–104), "### Report C, the second pass", the items: 13 (E4, item 27), 20 (items 15–17),
    48 (declared: item 12), 63 and 64 (item 25), 76 (settled by J line 113702: item 10), 77 and 78 (no
    change: the dates and the process claim they concern stand as in v2). Each is a finding of C of that
    number and verdict, and says what C's item says. CONFIRMED; see observation 3.
29. Same section (105–119), observations 1–3 and 5–9 and departures 1–3: 1 (items 39 and 40), 2 (item
    41), 3 (item 18), 5 (items 10 and 26), 6 (item 22), 7 (item 19), 8 (as item 48: item 12), 9 (no
    change asked), the departures (item 13). CONFIRMED.
30. Same section (111–113), observation 4: "applied, with the criterion named and its members found by
    `jq`: where the expect is the check's whole text, the kill prints the check's own list (report A's
    eight and observation 4's four) or its values (five more: m01, m04, m05, m20 and m54)." FAIL: by
    item 8's `jq`, the criterion named has 40 members, not 17. Report A's eight (v1's m14, m15, m43 and
    m46, and its item 100's m11, m48, m51 and m55) and C's four (m22, m23, m24 and m50) are the twelve
    lists. Proposed: "- 4: applied, with the criterion named and its members found by `jq`: where the
    expect is the check's whole text (40 mutants), the kill prints the check's own list (report A's
    eight and observation 4's four), its values (seventeen) or nothing after that text (eleven)." Or,
    with item 8's second wording: "- 4: applied, with the criterion named and its members found by
    `jq`: where the expect is the check's whole text and the kill prints a bracketed list or a tuple
    after it, the check's own list (report A's eight and observation 4's four) or its values (five
    more: m01, m04, m05, m20 and m54)."
31. Same hunk (123–132), E5. CONFIRMED against `expect_ruling.txt` (lines 3, 5, 6, 8, 11, 13, 14 and
    16), `expect_question.txt`, `report_w2.md` line 44 ("an expect reads "<coverage id>: …"") and items
    3–7 and 11.
32. Same hunk (133–135), E6. CONFIRMED: items 12–14.
33. Same hunk (136–139), E7. IMPRECISE: true as far as it goes, but it leaves out two changes that no
    finding of C accounts for: the head's cover-note clause, v2's "which restates the report's head
    line, its findings in short and its departures", now "which restates at least its head line" (true:
    item 38); and the dispositions' own opening (item 21). Proposed: "- **E7**, this raw's head, beyond
    observations 1, 2 and 7: its first paragraph names the second freeze (its manifest, hash and 18
    files) and the third (its manifest and 21 files); its second says that C and D were asked for their
    reports between two marker lines, that each report was taken out two ways that agree, what the
    app's message indents, that each cover note restates at least its report's head line, and that A's
    report has no marker lines. The dispositions' opening now names report C's line numbers and the
    third pass."
34. Lines 3–5 (the first hunk's line 5 among them), "Each finding was re-checked at its source before it
    was applied", now over C's findings too. NOT CHECKABLE: a claim about Code's process; J was read
    only at §1.F's lines. Each re-check I repeated (items 3–8, 10, 25 and 27) gives what the
    dispositions state, but item 30's members.

## B. Report C, as extracted

35. `vc/report_C_v1.md` (340 lines) against J line 117438. CONFIRMED both ways. The plain field
    (`jq -r '.origin.handbackReportText'`): the first begin marker at line 2, the last end marker at
    343, lines 3–342 equal to C by `cmp`. The message (`jq -r '.message.content'`): the markers at 5
    and 346, lines 6–345 with `sed -E 's/^  //'` equal to C by `cmp`.

## C. The head's second paragraph, against the three hand-backs

36. Head 14–15, "The Write tool refused the first two subagents' report files, so each came back as
    text, and C and D were asked to return theirs as text between two marker lines." CONFIRMED: A's and
    B's cover notes say the Write tool refused the file; briefs C and D ask for the marker lines, and
    briefs A and B never name them (`grep -c`: 0 and 0). See observation 5.
37. Head 15–18, "two ways that agree byte for byte", the plain field and the message de-indented.
    CONFIRMED, each way equal to the report's file by `cmp`: A, the plain field
    (`.attachment.origin.handbackReportText`) from line 18, its title, to its end (494), and
    `.attachment.prompt` lines 20–496; B, plain lines 35–452 and message lines 38–455; C, item 35. In
    each message the app indents each line of the subagent's text by two spaces (A lines 3–496, B
    4–456, C 4–346).
38. Head 18–19, the cover notes. CONFIRMED: each restates at least its head line: A's (plain lines
    1–17) at its line 3, B's (lines 1–33) at line 1, and C's single line holds C's counts; B's names a
    local path (not quoted here).
39. Head 19, "the app's lines around each message". CONFIRMED: two before and one after A's, three
    before and three after B's and C's; none is in a report as extracted.
40. Head 19–20, "A's report has none: it runs from its title line to the end of its hand-back".
    CONFIRMED: no line of A's plain field begins with a marker; its title is line 18, its last line 494.
41. Head 20–21, "Report A's lines run past 118 code points in 162 places". CONFIRMED: the brief's
    `grep -c -E '^.{119,}'` under `LC_ALL=en_US.UTF-8` on `vc/report_A_v1.md` gives 162 (an `awk`
    length test gives 164: this `awk` counts bytes, and A's lines 48 and 298 hold 116 and 118 code
    points).

## D. The two messages

42. `msgs/expect_ruling.txt` (18 lines). CONFIRMED: equal by `cmp` to J line 117120's `.origin.body`,
    and to its `.message.content` lines 3–20, strictly between the tag lines (2 and 21).
43. `msgs/expect_question.txt` (18 lines). CONFIRMED: equal by `cmp` to the `input.message` of the
    SendMessage `tool_use` at J line 116987.
44. The call that wrote them. CONFIRMED: J line 117213's `input.command` writes both files, and
    116951 < 117213 < 117438 (`jq -n`); J line 116951 is an Agent `tool_use` whose prompt names brief C.
    The copies in `ckit/msgs/` equal the frozen ones (`cmp`).

## E. The other new and rebuilt files

45. `vc/extract_report.sh` (48 lines), read, not run. CONFIRMED: no interpreter but `jq` and `shasum`;
    it writes only in `ckit/vc/` (four dot-files, and the report file named in its call, which must
    match `^report_[A-Za-z0-9_]+\.md$` and must not exist yet); it takes the lines strictly between the
    first begin marker and the last end marker from the plain field and from the message (for an
    attachment record, `.attachment.origin.handbackReportText` and `.attachment.prompt`), takes the
    indent off with `sed -E 's/^  //'`, and copies the report only if `cmp` finds the two equal: what
    the head says of it. The J lines naming it show its Write (J line 117058), dry runs at 117060 and
    117081 around its one Edit (117079), the run of record at 117462 (`117438 report_C_v1.md`) and the
    copy into the freeze at 117647.
46. The trial (1405 lines). CONFIRMED by `sed -n` ranges and `cmp`: 1–22 the head; 23 "## R1. Report
    `report_A_v1`, as returned", 24 blank, 25–501 report A, 502 blank; 503 R2's title, 504 blank,
    505–922 report B, 923 blank; 924 R3's title, 925 blank, 926–1265 report C, 1266 blank; 1267–1405
    the dispositions; nothing else:
    22 + 1 + 1 + 477 + 1 + 1 + 1 + 418 + 1 + 1 + 1 + 340 + 1 + 139 = 1405 (`jq -n`).

## Form

47. The entry, the five parts, the head and the dispositions. CONFIRMED: no line over 118 code points
    (the brief's `grep -c` under `LC_ALL=en_US.UTF-8`: 0 in each), no tab, no fence; hashes in prose
    abbreviated (entry 24, w5_1 1, w5_2 1, r0 3, r7 1, head 2) or in full (entry 1); commit ids aabcb47,
    b6ea27f and 1641948, each a commit by `git log --format`; no absolute local path, user or session
    name or id, task or tool-call id, email address or clock time.
48. The two raws. CONFIRMED: outside the fences (the `awk` toggle, its output counted by the same
    `grep`, as this `awk` counts bytes) no line over 118 code points; fences balanced (windows 71
    blocks, review 20, closers bare); no tab; hashes outside the fences abbreviated (windows 2, review
    4) or a commit id (aabcb47); no absolute local path, user or session name or id, task or tool-call
    id, email address or clock time.

## Observations

1. Entry 252–253, C's third departure: C's report adds "nothing else of them was printed" (its line
   340), which the entry leaves out. Suggest "…the type of each line listed, among them types its brief
   barred, and nothing else of them."
2. Dispositions line 79, "### Code's own edits after the freeze", now stands beside "### Code's own
   edits after the second freeze" (121). Suggest "### Code's own edits after the first freeze".
3. Dispositions line 100, "Brief C's form rule named them in error": brief C's rule (its §1.A.5, "over
   the whole of each v2 file") names no file; it took the builders in with every v2 file. Suggest
   "Brief C's form rule, over the whole of each v2 file, took them in, in error."
4. `build_review.sh` line 17's comment, "the files body() closed with a newline they lack", now also
   covers `difbody` (line 40). Suggest "the files body() or difbody() closed with a newline they lack".
5. Head 14–15 say C and D were asked for marker lines, and line 19 counts "the marker lines" among
   what is left out, A's having none; but B, whose brief asked for none, returned its own (its plain
   field's lines 34 and 453), which the head does not say. Suggest, after "between two marker lines":
   "(B had added its own)".
6. `checked_v3.sha256` (99c95ef3…7f51) is named in v3 without its hash, where the head gives v1's and
   v2's: [[FILL-VC-D…]] or the final head could carry it, so that a reader can tie this report to its
   freeze.
7. Brief D's §1.A names "the sixteen files both freezes hold" and lists sixteen; the trial raw is in
   both freezes too (11 hunks), a seventeenth. This check took it whole, under §1.E (item 46).

## Commands, by kind

- Digests: `shasum -a 256`, and `-c` run in each freeze folder; hashes abbreviated with `cut`.
- Comparisons: `cmp`; `diff -U0`, v2 first; `diff` of sorted name lists (process substitution).
- `jq`: on `kit2/runs/summary.json` and `kit2/mutants.json` (Code's rule as J line 114026 runs it, the
  other strip, the substring test, the whole-text test); on the J lines §1.F names, in the fields it
  names; `jq -n` for arithmetic.
- Text tools on the freezes and sources: `cat -n`, `sed -n`, `cut`, `tr`, `sort`, `fold`, `wc -l`,
  `/usr/bin/grep`, `awk` (the fence toggle, a field print, one `awk --version`), `printf`, `head` on a
  pipe; one `cat -A`, which this `cat` refused.
- Listings: name-only `ls` of `ckit/vc/`, the freezes, `kit1/`, `kit2/`, `kit2/raw/` and `kit2/fx/`;
  a pruned `find` over the freezes and both kits; J lines by file name (`/usr/bin/grep -n -F`, `cut`),
  with each listed line's `.type` and, on assistant lines, each `tool_use`'s `name`, `input.command`
  and `input.file_path`.
- git: `git log --format` for three commit ids; one `git rev-parse` (departure 1).
- The Read tool: brief D, report C, the v3 dispositions and the v3 entry.
- Redirections only to `/dev/null`. No other interpreter; no script, builder, checker or steps file
  run; nothing on a model, a pod or a remote volume; no network; no file written.

## Departures

1. `git rev-parse --short=7 HEAD`, outside the list of record's item 1, which names only the
   `<rev>:<path>` form; it printed HEAD's short id alone. After it, only `git log --format`.
2. Declared under rule 1: a `cat -n` of report C printed past the tool's display limit, and the app
   kept that output in a file of its own; I did not open it, and read report C with the Read tool.
3. At J line 116951, besides the prompt's first lines, as far as the brief it names, the prompt's line
   count (7) was printed.
4. `cmp` of the live copies in `ckit/` (`parts/entry.md`, the two builders, and under `vc/` the head,
   the dispositions, report C, `extract_report.sh` and `build_vcraw.sh`) against their v3 copies: in
   `G/`, but not among §2's named sources. Nothing of their content was printed.

## Dispositions (n-build, after the reports)

Each finding was re-checked at its source before it was applied: `kit2/runs/summary.json`, `kit2/mutants.json`
and the test artifacts by `jq`; b2, the kit files, the reviews, the messages and the order note by reading; and,
for what only it records, the session's transcript. Report A's line numbers are the first freeze's entry; report
B's, the first freeze's raws and parts; report C's, the second freeze's files; report D's, the third freeze's. The
edits are in the drafts as rebuilt. The second pass, C, checked those made before the second freeze; the third,
D, those made between the second and the third; those made after the third wait for a fourth pass.

### Report A, the entry's draft

- **Item 47:** applied as proposed. Each mutant's battery ran as the harness's child `./python -I -B`, with
  `TMPDIR` its own `runs/<id>/tmp` (`kit2/mutants.py:29–31` and `:70`).
- **Item 82:** applied as proposed, with observation 1's possessive: "the review raw's §6: the delta and
  `mutants.json` whole, `mutants_on_b1.json` as its m00 beside review r1's 60, which its §1 holds whole".
- **Item 85:** applied, with observation 13's condition (the file) and the passing fixtures as "three of them at
  §6's edges". "First" is dropped: the entry no longer orders the fixture runs and the run on the list.
- **Item 90:** applied, with both readings. Code's own rule, in its call of 2026-12-03 (the session's transcript),
  stripped a leading id of the form `^[A-Z][A-Z0-9]*([-_][A-Z0-9]+)+: ` and tested the first 25 characters at the
  start of each kill. Re-run by `jq`: it strips exactly the 37 expects that begin with a coverage id, and gives 66
  first, 5 second, 1 third and 6 not found, as a start test and as a substring test alike. The coordinating
  session's figures (`ckit/msgs/w2_close.txt` line 9) are those of the reading that strips everything up to the
  first ": ": the same counts within a kill, and 33 first and 45 not found at its start. At the second freeze the
  entry gave the expects' form (37 after a coverage id, 41 alone), Code's rule with its start test, and the other
  reading with the coordinating session's words, "within a kill's text, not at its start". Code's report, in the
  windows raw, gives the 37's form alone; the entry says so. After the second freeze, the coordinating session's
  answer kept Code's rule alone, and the entry now states it as the rule of record (E5, below).
- **Item 95 (FAIL):** applied. The two cells are Code's rule's: its 25 characters ("§5 OPERANT grid (held 7):")
  begin m13's second and third kills. Under the other reading, m13's ("INC+, A yes, B no -> INST") are found in
  its own cell's check alone. The entry stated both at the second freeze; under E5 it states the first alone.
- **Item 97:** applied: m65 added (its kill's case list holds "a median with no steered read of R_A's on disk").
- **Item 100:** applied: m11, m48, m51 and m55 added. Report C's observation 4 widened the sentence (below).
- **Item 137 (FAIL):** applied. The entry quotes b2's `arm_status` docstring sentence whole (b2:282–284).
- **Items 123, 140 and 150 (NOT CHECKABLE):** no change on their account. Item 123's sentence now reads "no
  interpreter but `shasum` and `jq`" (E2), and item 140's line carries E1's words, its "sent on 2026-12-03" kept.
  Item 150's count is made over the staged diff at the commit.
- **Observations:**
  - 1, 2, 3, 6, 7, 8, 10, 11 and 13: applied, as proposed or in the entry's own wording.
  - 4: applied (the tab and file time), with report B's item 62.
  - 5: applied: "Neither window recorded the Python or numpy version." The run of record's lines give the
    environment.
  - 9: applied in the review raw's head (step 5). The brief's count came from a `wc -l` Code ran before its last
    edits to b2; no edit to b2 followed the brief.
  - 12: applied in the review raw's §7 lead, with report B's item 59.
  - 14: no change asked.
- **Departures 1–5:** declared in the entry, for the seat.

### Report B, the raws and their assembly

- **Item 21:** applied in its second form. §1 lists the twenty kit raws after the other kit files, by sha256 and
  line count; its heading and lead name the post-window check (observation 4).
- **Item 32:** applied as proposed, with each note outside the code span (observation 2).
- **Item 37:** applied as proposed.
- **Items 58 and 59:** applied, with "a failing fixture for each per-mutant condition", since two conditions have
  more than one (the count, at 0 and 14; §6, at three places).
- **Item 62:** applied as proposed.
- **Items 15, 16, 19, 20, 36, 48, 61, 69 and 75 (NOT CHECKABLE):**
  - 16: reworded by observation 10.
  - 36: the raw now says the call shown first ran the script, and that a second run, before the report, printed
    the same lines (the two runs' printed lines compared by `diff`: equal; the second call is not shown).
  - 48: block v3's path, sha256 and 389 lines are report A's item 18, CONFIRMED.
  - 19 and 75: the session's transcript gives `mutate 2`'s call before the cap timer's, and three edits to the
    checker between its first draft's two fixture calls and the frozen checker's call.
  - 15, 20, 61 and 69: no change.
- **Observations:**
  - 1: applied per run. Both builders and both values-checks: "no interpreter but `shasum` and `jq`". `place 1`
    and `check 1`, and review r1 (its report: "`shasum` only"): "but `shasum`". The checker and its fixture calls:
    "but `jq`". Review r2 ran none (its report) and keeps "no interpreter". The post-window script runs none, and
    the call that first ran it also ran `shasum` and `jq`.
  - 2, 3, 4, 7, 9, 10 and 11: applied as proposed (9 with report A's observation 9).
  - 5: applied. The first call's printed text is labelled "(the last line is the app's)"; each background
    call's, and the TaskStop's, "(all of it the app's)".
  - 6: applied in §6 and in the head. The windows builder now fails unless `kit2/runs/summary.json` is the only
    file it closes with a newline; the review builder, unless there is none.
  - 8: applied. `DATE` must read YYYY-MM-DD; the review builder makes `ckit/out/` only after its two assertions;
    each raw is written whole to a `.partial` file, then moved into place.
  - 12: no change asked.
- **Departures 1–3:** declared in the entry, for the seat.

### Code's own edits after the first freeze

- **E1**, on the coordinating session's message about the order note: the entry's order bullet ("sent on
  2026-12-03 and placed untracked without the PI's word"; its tool check and its recommendation of (i); the note's
  line 285 against block v3's line 284, the text left as it is), a departure (the placement), and still open (the
  placement, the PI's word).
- **E2**, "no interpreter" where `shasum` or `jq` ran: as report B's observation 1, above.
- **E3**, the TaskStop's call. The windows raw showed it as "TaskStop <bg-6>" under "The command:", a rendering
  Code's extraction made, where the session's transcript holds the call's input, `{"task_id": …}`. The kit's call
  record now holds that input, taken from the transcript by `jq`; the raw shows it under "The call's input, as the
  transcript holds it:".
- **E4**, the entry's values-checks bullet: its placeholder filled with both reports' counts and what Code
  applied, with two placeholders left for the second pass (its counts and its subagent's departures).

### Report C, the second pass

- **Item 13:** applied as E4, above, in its words but for the placeholders' names.
- **Item 20:** applied in its second form: §1 now lists the checker's three fixture lists, `kit2/fx/`, after the
  merge's two files, so each kit file is named there.
- **Item 48 (FAIL):** not applied; declared in the entry. The bound of 118 code points binds committed text, and
  the two builders, like `build_vcraw.sh` (observation 8), are scratch tools that no commit holds or reproduces.
  Brief C's form rule, over the whole of each v2 file, took them in, in error.
- **Items 63 and 64:** applied as proposed.
- **Item 76:** settled by the transcript. The call it names ran `bash -n` on the script, a syntax check and not a
  run, so the call shown is the first run. No change.
- **Items 77 and 78:** no change.
- **Observations:**
  - 1: applied in the head for every report, not only B's: the app's lines around each message, and the marker
    lines.
  - 2: applied in the head: report A's 162 lines over 118 code points, as returned.
  - 3: applied. `difbody` now records a file it closes with a newline, so the review builder's check covers it;
    the review raw is unchanged.
  - 4: applied, with the criterion named and its members found by `jq`: where the expect is the check's whole
    text (40 mutants), the kill prints, after that text, the check's own list (report A's eight and observation
    4's four), its values (seventeen) or nothing (eleven). As first applied, the sentence and this line named only
    the lists and five of the values; report D's items 8 and 30 found the other 23 (below).
  - 5: applied, in the entry and in report B's observation 1, above.
  - 6: applied (item 82, above).
  - 7: applied.
  - 8: as item 48.
  - 9: no change asked.
- **Departures 1–3:** declared in the entry, for the seat.

### Code's own edits after the second freeze

- **E5**, the expect matching, on the coordinating session's answer (`ckit/msgs/expect_ruling.txt`) to Code's
  message (`ckit/msgs/expect_question.txt`). The coordinating session re-checked by `jq` that Code's rule
  reproduces Code's report's counts at a kill's start, and withdrew its instruction to say "found within". The
  entry now states Code's rule, with its start test, as the rule of record, and adds that a test within a kill's
  text gives the same class for every mutant (re-run by `jq`: no mutant's class differs). It names the
  coordinating session's close check only for what it did: its strip through the first ": ", which reaches into
  39 of the 41 expects with no coverage id, found 33 first and 45 none at a kill's start, and within a kill's
  text, the same classes. m13 is stated under Code's rule alone. The form line (37 of 78 after a coverage id, 41
  alone) stays; the answer notes that it corrects Code's report, whose line 44 gives the 37's form alone. The
  declared-items line now names the rule, with the six it leaves to the eye.
- **E6**, on report C's return, the entry's values-checks bullet and its departures: the two places E4 left for
  the second pass filled with C's counts and what Code applied, and with its subagent's three departures; two
  places left for the third pass (its counts and its subagent's departures).
- **E7**, this raw's head, beyond observations 1, 2 and 7: its first paragraph names the second freeze (its
  manifest, hash and 18 files) and the third (its manifest and 21 files); its second says that C and D were asked
  for their reports between two marker lines, that each report was taken out two ways that agree, what the app's
  message indents, that each cover note restates at least its report's head line, and that A's report has no
  marker lines. The dispositions' opening now names report C's line numbers and the third pass.

### Report D, the third pass

- **Items 8 and 30 (FAIL):** applied, item 8 in its first wording and item 30 in the sense of its first, each
  re-derived by `jq` (Code's strip; an expect equal to one of the battery's 162 check texts; then what the first
  kill that begins with it prints after it): 40
  whole-text expects, whose kills print a list in 12, a tuple in 5, a dict in 9, another value in 3 and nothing
  in 11, D's members exactly. The entry's sentence now names all 40, and report C's observation 4, above, says so.
- **Item 23:** applied as proposed, but with the coordinating session's answer in place of D's "ruled" (E8,
  below).
- **Items 24 and 33:** applied as proposed.
- **Item 34 (NOT CHECKABLE):** no change. Each re-check D repeated gives what the dispositions state, but item
  30's members, now corrected.
- **Observations:**
  - 1, 2, 3 and 5: applied as proposed.
  - 4: applied: the comment in `build_review.sh` now names `difbody` too; the review raw is unchanged.
  - 6: applied in the head, which now gives the third freeze's manifest with its hash.
  - 7: no change asked: brief D left the trial build out of its sixteen files, and D checked it whole.
- **Departures 1–4:** declared in the entry, for the seat.

### Code's own edits after the third freeze

- **E8**, on the coordinating session's message about wording (`ckit/msgs/wording_answer.txt`): Code's own text
  now calls its expect message its answer, at the four places that called it a ruling or said it ruled (the third
  freeze's entry 251 and dispositions 25, 123 and 131). The seat's rulings, the file name `expect_ruling.txt` and
  the reports' own words are as they were.
- **E9**, on report D's return, the entry's values-checks bullet and its departures: the two places E6 left for
  the third pass filled with D's counts and what Code applied, and with its subagent's four departures; two places
  left for a fourth pass.
- **E10**, the dispositions' opening: report D's line numbers, and the edits after the third freeze left for a
  fourth pass.
- **E11**, on the coordinating session's message relaying the PI's answer on the order note
  (`ckit/msgs/placement_answer.txt`, 11 lines, taken out of the session's transcript with `jq` and `awk`, and equal
  by `cmp` to the message's body as the transcript also holds it). The entry's placement departure now quotes the
  PI's words, "Keep it placed", where its placeholder was, and says that the note stays placed, untracked and
  unchanged, for the seat's packet. The order bullet is now for the seat: the note was kept placed on the PI's
  word; the coordinating session asked the PI whether it stays placed, adding that the PI could choose (i) or
  (ii); the PI added neither, so the order goes to the seat with the note, beside block v3's GQ1–GQ3. The still-open
  line drops the placement, and the order's placeholder and the committed files' placeholder name the choice as
  routed, where they named the PI's.

### After the seat's answers (2026-12-06)

- **E12**, the fourth pass. The entry's draft of 2026-12-03 was not committed as it stood: the seat's answers of
  2026-12-03, 2026-12-05 and 2026-12-06 came first, and commit A's entry (RESULTS.md, 2026-12-06) replaces it.
  That entry carries this draft's paragraphs on the authority's first three quotes, the file (its commands,
  `BOUND_RELS` and battery), the build's first five steps, battery windows 1 and 2, reviews r1 and r2, draft b2,
  window 2's mutation pass and the check after it, the 12-03 raws, the first nine declared items, the
  values-checks and the departures, with changes, and it names this raw and the two raws of 2026-12-03 beside it.
  The fourth pass is values-checks E1, of that entry and this raw, every change since D's freeze included, and E2,
  of the two raws of 2026-12-06, then E3, of every change after them:
  `results/raw/2026-12-06_s-ganl-a_valuescheck.md`. The dispositions of report D and E8–E12, written after the
  third freeze, are among what values-check E1 read; E12's list of the carried paragraphs was then completed on
  values-check E1's item 14, and this paragraph then named E3 and wrote "values-check E1" for a bare "E1", on
  values-check E3's observations 1 and 9.
