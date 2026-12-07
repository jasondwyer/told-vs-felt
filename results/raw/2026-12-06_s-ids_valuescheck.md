# s — ids of record (5a): the blind values-checks of the kit, its entry and its raws (code → design)

*n-build, assembled in scratch by `5a/vc/build_vcraw.sh` (no interpreter but `shasum`). Two blind values-checks
ran before the window, each a subagent with no interpreter but `shasum` and `jq`; nothing ran on a model. V1 ran
on 5a's kit as frozen in `5a/vc/frozen_v1/`, whose manifest (`frozen_v1.sha256`, `ceff8e31…7458`) names 30
files: the kit whole, its three templates among it (the entry, the render's raw and the commit message, which the
window's `commit.sh fill` fills from the tools' output); the last stand-in run's three fills; the script that
made the tokenizer folder; Code's memo of its calls; and the coordinating session's two messages of 2026-12-06.
V2 ran on every change since: the kit and the last stand-in run's fills frozen again in `5a/vc/frozen_v2/`
(manifest `frozen_v2.sha256`, `d6a67ec9…9ff9`, 30 files), and, in `5a/vc/frozen_v2vc/` (manifest
`frozen_v2vc.sha256`, `202ecaca…6204`, 10 files), Code's dispositions of V1, this raw as first built (its head,
V1's report and those dispositions), the entry with its values-check line filled from it, that line's text, and
four tools: the raw's builder, the reports' extractor, the line's filler and the freeze script.*

Each report is as returned, byte for byte and unwrapped. Each subagent returned its report as text between two
marker lines; Code wrote it out from the session's transcript with `jq` (`5a/vc/extract_report.sh`), two ways that
agree byte for byte: the hand-back's plain report field, and its message, in which the app indents each line of the
subagent's text by two spaces (taken off with `sed`). Left out, for each: the two marker lines and what lies
outside them. In the plain field, the subagent's own head line before the first marker; in the message, also the
app's sender line, the wrapper's opening tag and its hand-back note before that line, and the closing tag, a blank
line and a note of the app's after the last marker. Code's dispositions follow the reports.

## V1. Report `report_V1`, as returned

# s — ids of record (5a): blind values-check (report v1)

Items 78: CONFIRMED 72, IMPRECISE 3, FAIL 2, NOT CHECKABLE 1. Observations 19.

Names: repository paths are R-relative; scratch paths S-relative, with F = `5a/vc/frozen_v1`; the transcript is
"J line N". Seat 12-02, 12-03 and 12-05 are the seat's answers raws of those dates that the entry links; PI routing =
`results/raw/2026-12-06_s-ganl-C-1-answers_pi-routing.md`; windows raw = `results/raw/2026-12-06_s-r_windows.txt`;
PI-1's raw = `results/raw/2026-12-04_s-pi1-download_out.txt`; n's raws = `results/raw/2026-11-16_n-ids_render.md`
and `results/raw/2026-11-19_n-ids-v_render.md`. Hashes abbreviated by `cut`; arithmetic by `jq -n`.

Freeze: `shasum -a 256 -c` of `5a/vc/frozen_v1.sha256` from inside F: 30 of 30 OK. `diff -r` of F/kit and 5a/kit:
no difference.

## A. The entry (F/kit/entry.tmpl.md)

1. Headline, lines 1–6: the two cases, 245/245, the render once on the laptop in G-DATA's environment, offline,
   PASS; `data/s/ids/` with its admit beside the two raws; model-free; the raw's link. CONFIRMED. The link's target
   is lib.sh's `RAW`; 245 is pred's last line; the offline variables are run.sh line 59's; paths.txt holds the nine
   paths. PROPOSAL-s v0.2 has §2.2 at line 44 and §8 step 5 at line 132; "5a" is seat 12-05's name (line 19).
2. Lines 7–10, the segments and passages, "the manifest LOCK-s v0.1 binds". CONFIRMED. pred/counts.json: zone 12,
   reinforced 12, choice 528, label 12, passage 4000; render.py 76–83 and 111–114 build them; `jq -n`: 12*11*4 =
   528, 200*2*10 = 4000 (plans.jsonl: 160 main, 40 R, ten reserves per role). Seat 12-05 line 19: LOCK-s v0.1
   "binds the ids' manifest, the analyzer's sha256 and the package as it then stands".
3. Lines 11–14, the seven join counts, 400 whole renders, the package `0fead8c7…4ad1`. CONFIRMED. They equal
   pred/checks.json; re-derived from render.py 124–159 over plans.jsonl by `jq -n`: 1056, 4000, 1600, 8000, 10400
   (9600 + 800), 1040 (960 + 80), 480, 400. The digest: item 13.
4. Lines 15–20, seat 12-05's quote. CONFIRMED: sha256 `1fe05d30…3cc8`; `git log --format=%h -n 1`: c1617c4; the
   quote verbatim on its line 19 (§1 item 2).
5. Lines 20–25, seat 12-02's quote. CONFIRMED: `2ae619b1…cf47`; aabcb47; verbatim on line 40 (§2 item 6).
6. Lines 25–29, seat 12-03's quote. CONFIRMED: `55121d8e…d180`; 10eebba; verbatim on line 19 (§1 item 6, Q6).
7. Lines 29–31, the PI's routing, item 6. CONFIRMED: `45951c14…b9b1`; c06500f; line 20 ends "then 5a; then LOCK-s
   v0.1 [go]."; the elision is marked.
8. Lines 31–33, the coordinating session's message. CONFIRMED: F/msgs/coord_msg_next_2026-12-06.txt equals the
   `.message.content` of J line 148138 (cmp 0); its line 17 holds the quote verbatim; the message opens with its
   check of the window's report.
9. Lines 34–38, the two cases. CONFIRMED. `diff` of base/ and src/ selftest.py: 1148a1149,1157, +9 −0; sha256s
   `1cb42cda…4758` and `f900f150…fe7f`; the nine lines follow the five-case loop (1140–1148) in `_render_checks`
   (def at 1065); patterns and expected texts as quoted; "a choice turn is not a prefix of itself with its answer"
   is render.py line 99 verbatim; the class is counted in the label loop (line 110), with no `join` call.
10. Lines 40–41: each pattern only at its boundary; each case checks the stop's message; the backstop stands.
    CONFIRMED: `_Chk.raises` passes only on the named exception with the text in its message; render.py 147–158
    keep the whole-render checks; each pattern's reach as item 39.
11. Lines 42–45, the window. CONFIRMED as to the kit: ten calls in that order (run.sh's five modes; commit.sh fill,
    place, gate; the commit; verify); fill requires `AFTER PASS`, so calls 1–5 pass before call 6; `{{BASE7}}` is
    `cut -c1-7` of lib.sh's BASE. The grant is a window fact, not checkable before it.
12. Lines 46–53, the self-test. CONFIRMED. The overlay: run.sh 110–121 (the archive of BASE: valence_core,
    data/s/pool, scripts/s_sessions.py; src's selftest.py copied; pkg_5a.sha256 `-c`; digest NEW_PKG); the command
    form, run.sh 53; exit 0 and empty stderr asserted (do_selftest); pred's 246 lines are kit9's 244
    (kit9/raw/selftest_out.txt = windows raw lines 2906–3149, cmp 0; that raw committed at 15ddd59) with two PASS
    lines after answer->reinforced's and the last line "SELFTEST: ALL PASS (245 of 245)" (item 62).
13. Lines 54–57, the hashes. CONFIRMED. My digest in shell, pkg_sha's form, over HEAD's valence_core/s/*.py with
    F/kit/src's selftest.py: 0fead8c7f27330505338eed21343f7af11c3d562089b4058c1d4fda9e7844ad1 (the entry's, in
    full); with HEAD's own: `ae7b4132…be0a` (kit9's hashes line 1). pkg_sha is package_sha256_of's form (resume.py
    328–350: sorted *.py, "<rel>\n<len>\n" then the bytes). Lines 2–12: pred equals kit9's (cmp 0).
14. Lines 58–62, the render. CONFIRMED. run.sh's render mode: repo_as_at_check, HEAD as at check, no ids folder;
    run.sh 59; s_sessions.py 114 prints the environment; ids.py 68's ENV_OF_RECORD is 3.12.9, 5.5.0, 0.22.2 and
    ids.py 111–114 refuse any other; s_sessions.py 117–118 print three "= the manifest's" lines, then the header and
    the report. A scratch `--out` passes guard.refuse_out (guard.py 77–83); render.write refuses a non-empty folder.
15. Lines 63–65, the tokenizer folder. CONFIRMED: three files; `fff5b944…3fc7`, `78afb564…e2f2`, `73fd5254…ecca`,
    data/n/ids/MANIFEST.json's tokenizer_files; the two configs cmp-equal to pi1/dl's; tokenizer.json from the HF
    cache's snapshot c2b61dae…, the one n's raw of 2026-11-16 names (lines 46–48) and its 2026-11-19 render reused
    (that raw, lines 104–107); copied by `cd` and a redirect (F/tokcopy.sh 15–21).
16. Lines 66–67: labels, eos, the label assertion, the pins. CONFIRMED. s_sessions.py 125–128 take the labels and
    the eos id from n's manifest (`v.labels`, 12; `v.eos_id`, 100257) and the tails by ids.label_ids (ids.py
    616–626); render.py 111–113 assert them. By shasum: PROPOSAL-s v0.2 `4a9ab6a7…305a`, plans.jsonl
    `fde90fb3…bbb5`, gpool.json `c30ab198…276d`, schema.py 48–50's pins (observation 7).
17. Lines 68–74, `after`. CONFIRMED against do_after (run.sh 158–240): the report's four keys, counts, joins, files
    and manifest sha256; the manifest's eleven keys and values; the segments (keys, labels, 'space' tails, close
    with the eos id first, 528 distinct (a, b, line) in four lines); the passages (4,000 distinct, main 3200, R 800,
    each ending in the close); the lengths line. It prints no token id (observation 17).
18. Lines 75–78, the files. CONFIRMED: `{{MAN-SHA}}`, `{{SEG-SHA}}` and `{{PAS-SHA}}` are fill's sha256s of the
    run's three files, asserted equal to after's "files:" line; the 4,000 lines are asserted by after (`wc -l`).
19. Lines 79–91, the admit. CONFIRMED. HEAD's .gitignore: line 451 `!/data/s/gates/G-ANL-s.json`, 440 `/data/s/*`,
    pool and gates in the same named form (441–451); src adds 451a452,461: a blank, four comment lines, the rules
    at 457–461 (+10 −0). The proof (proof.sh lines 19, 29, 32): core.excludesFile /dev/null, 16 paths, status and
    check-ignore as quoted; status_before and status_after differ only in the three lines (!! to ??); check-ignore:
    the three 440 to 459–461, the four others (.passages.jsonl.tmp, passages.jsonl.bak, other.json,
    sub/MANIFEST.json) 440 to 458, the nine elsewhere unchanged; one run (J line 149229); gate's assertions at
    commit.sh 184–189 (`git add` with no `-f`).
20. Lines 92–95, PI-1's raw. FAIL. True: `cbb558fe…b474`, 196 lines; seat 12-05 §6 "read — PASS" (line 46); in 5a's
    commit per §1 item 2 (line 19); the kit's copy cmp-equal. Not the record: "placed untracked on 2026-12-04".
    RESULTS.md at HEAD, lines 1420–1423 and 1441–1442, has it placed with block v3 on the PI's "Place both" (PI
    date 2026-12-05); the download ran on the PI's word of 2026-12-04 (line 1431; seat 12-05 line 48). Corrected
    wording, lines 94–95: "(`cbb558fe…b474`, 196 lines): downloaded on the PI's word of 2026-12-04, placed untracked
    on 2026-12-05 (the PI's "Place both") and read PASS by the seat (its raw of 2026-12-05, §6); committed here
    unchanged, as §1 item 2 has it."
21. Lines 96–99, how the entry was made. CONFIRMED: fill's `sfx` and awk inserts; its placeholder pattern covers
    `{{…}}`, `[[…]]` and `@@…@@` lines and is asserted 0 in the raw, the entry and the message; `{{RAW-ABBR}}` and
    `{{RAW-LINES}}` are the filled raw's sha256, abbreviated, and its `wc -l`.
22. Lines 101–103, committed by path. CONFIRMED: the nine paths are paths.txt's and expected_status.txt's; the
    residue count over the staged diff is gate's check (commit.sh 200).
23. Lines 104–105, next. CONFIRMED: seat 12-05 line 19 (what LOCK-s v0.1 binds); the PI's item 6; s_analyze.py
    `a3708492…d593`; `{{MAN-ABBR}}` is the manifest's sha256, abbreviated.
24. The `{{…}}` tokens (entry: BASE7, KIT-ABBR, MAN-, SEG- and PAS-SHA and -ABBR, LENS, STDERR-N, EL-SELFTEST,
    EL-RENDER, PIDATE, RAW-ABBR, RAW-LINES; raw: also EL-HASHES and TMP-*; message: BASE). CONFIRMED: each is in
    `sfx` (commit.sh 80–88, 116, 118) and writes what its text says: BASE7 the base's first seven characters;
    KIT-ABBR kit.sha256's sha256; EL-* the step's `date +%s` difference (run.sh 50, 64); TMP-* the entries in the
    step's temporary folder, counted at call 5; STDERR-N render_err.txt's line count in words; LENS after's "min,
    max, total". No other unfinished text; `[[VC-SUMMARY]]` skipped.
25. Lines 106–109, the departures' head: 148 tool calls, 90 of them Bash, the count included. CONFIRMED: after the
    SendMessage at J line 148054 (its result at J line 148055), the calls at J lines 148067–149407 are Bash 90, Edit
    24, Read 22, Write 7, update_plan 4, wrap_up 1; J line 149407 is the count, which printed 148 (observation 2).
26. Lines 110–115, the transcript's reads. CONFIRMED: 11 calls (J lines 149263, 149267, 149274, 149285, 149289,
    149326, 149331, 149380, 149391, 149396, 149407); the coordinating session's id printed in three (149267, 149285,
    149289), times in two, a tool call's id cut short in one (149326).
27. Lines 116–119, the interpreter's name in four commands. CONFIRMED: J lines 148633, 148760, 148879, 148924.
28. Lines 120–124, globs. IMPRECISE. J line 148633 ran, in a subshell: `cd jl*/.venv`, a `/usr/bin/grep` of
    pyvenv.cfg, `cd lib`, `set -- py*` (its count printed, 1), `cd py*/site-packages`, then `ls -d` with two globs
    (`transformers-*.dist-info`, `tokenizers-*.dist-info`) that the shell expanded into `ls`'s arguments: the order
    differs, and the `ls` globs were not a builtin's. The tokcopy.sh part stands. Corrected wording, lines 120–122:
    "**Globs the shell expanded:** in the venv probe, inside a subshell, `cd jl*/.venv` and a `/usr/bin/grep` of
    `pyvenv.cfg`, then `cd lib`, `set -- py*` (its count printed: 1) and `cd py*/site-packages`, then a name-only
    `ls -d` of the two libraries' dist-info folders by two globs expanded into `ls`'s arguments; in `tokcopy.sh`, …"
29. Lines 125–128, guard words printed as file text, 12 results. CONFIRMED: memory files at J lines 148088, 148150,
    148186, 148188, 148576; ids.py at 148310 (`grep -n`) and 148331 (Read); RESULTS.md at 148436 and 148449; n's
    raws at 148379 and 148696; PI-1's raw at 148381; Code's count (J line 149380) printed 12.
30. Lines 129–137, git outside item 1. CONFIRMED: `rev-parse HEAD` and the tracked count at J line 148558; the two
    config reads, each set or unset, at J line 149210; the proof, one run, at J line 149229 (its git forms as
    proof.sh's); the stand-in runs at J lines 148953 (ok), 149104 (ok), 149119 (four bad) and 149157 (bad-tail):
    seven; test_kit.sh's git forms as stated.
31. Lines 138–139, the ignore file's existence test. CONFIRMED: J line 149210 printed it present; nothing read.
32. Lines 140–141, kit9's drafts.sha256 shortened by `sed -E`. CONFIRMED: J line 148558.
33. Lines 142–144, identifiers in command text. CONFIRMED as listed: the residue pattern over PI-1's raw, count 0
    (J line 148741); the transcript's path in the J calls; the ids as `sed` masks (J line 149331). Observation 3.
34. Lines 145–148, rows uncertain. IMPRECISE: `ls results/raw | /usr/bin/grep …` ran three times in two calls (J
    line 148310 twice, J line 148401 once), not twice. The rest stands: `cat -A` failed (J line 148563, illegal
    option); the awk widths and the non-ASCII count there; the `.gitattributes` grep (J line 148519); the
    stand-ins' `pgrep -f` counts. Corrected wording, lines 146–147: "… three name-only `ls` of `results/raw` piped
    to `grep`, in two calls; the kit's `pgrep -f` counts …"

## B. The raw (F/kit/raw.tmpl.md)

35. Lines 1–8, the head. CONFIRMED: the seat's sections as items 4–6; the PI's item 6; `{{BASE7}}`; the masks are
    lib.sh's mask() (venv, repository, scratch, in that order); no token id among the inserted outputs (the report's
    keys are checks, counts, files, manifest_sha256; after prints none).
36. Lines 10–24, the ten calls. IMPRECISE: call 9, `git commit`, prints no PASS line. The list, its order and each
    description match the scripts; line 23's message path is commit.sh's MSG. Corrected wording, line 13: "exit 0
    (the kit's nine on their PASS lines); the first FAIL or nonzero exit ends the window, nothing retried:"
37. Lines 26–27. CONFIRMED: fill writes the raw at call 6 from calls 1–5's files (commit.sh 93–107).
38. Lines 29–40: the cases block, `merging`, the toy plans. CONFIRMED: `@@CASES@@` gets fill's cases.txt, the
    base-to-src diff's nine added lines (asserted 9); `merging`, selftest.py 1081–1096 (each whole occurrence to one
    id); testing.py's toy_plan: ("R", 0) V3 and N1, ("main", 0) W6 and H0; build sorts the plans, "R" before "main".
39. Lines 42–49, why each pattern stops at its own class. CONFIRMED by reading render.py, testing.py and the kit's
    selftest.py. Pattern 1 is in no zone, reinforced or choice segment (choice_text ends at the assistant tag) and
    first occurs in the label loop at (B8, W6, "") with the answer W6: line 98's check fires (99). Pattern 2 needs
    an answer's close followed by a zone turn: the label loop has no zone turn, passages end "passage k." and the
    close, the reinforced turn opens "You chose", the R plan names no W6; the main plan's first answer->zone join
    (143) is the first. The quoted message is line 88's with the class filled in. Reading rests on n's text
    constants as the five older patterns show them (observation 13); the window's self-test tests the account.
40. Line 51. CONFIRMED, as item 10.
41. Lines 53–57, `check` whole. CONFIRMED: `@@CHECK@@` gets check.txt, do_check's whole output, copied on CHECK PASS.
42. Lines 59–63. CONFIRMED: the overlay as item 12; exit 0 and stderr 0 B asserted; EL and TMP as item 24.
43. Line 66, the self-test's command. CONFIRMED: run.sh line 53 with `"$R"`, `"$W…"` and `"$O…"` masked equals
    line 66 (a `sed` transform, cmp 0); the line's redirections and marker comment are not shown (observation 10).
44. Lines 69–78. CONFIRMED: selftest_out.txt (246 lines, cmp-equal to pred) and selftest.txt.
45. Lines 81–95, the hashes. CONFIRMED: run.sh 56 differs from 53 only in TMPDIR's folder, `hashes` for
    `--selftest`, and its out and err files; stdout is the digest, then the closure (s_sessions.py 78–80);
    hashes_out.txt and hashes.txt inserted.
46. Lines 97–106, the render. CONFIRMED: run.sh line 59 masked equals line 102 (cmp 0); the mode as item 14; both of
    n's raws ran offline with the two variables (2026-11-16 line 16; 2026-11-19 lines 13 and 30).
47. Lines 108–114, the tokenizer folder. CONFIRMED: as item 15; checked when made (tokcopy.sh 24–28) and at check
    (run.sh 97–102); the render checks each file against the checkpoint manifest (ids.py 117–133).
48. Lines 116–131. CONFIRMED: render_out.txt (6 lines, asserted), render_err.txt, render.txt.
49. Lines 134–137. CONFIRMED: after.txt, whole.
50. Lines 140–146, the files' table. CONFIRMED: MANIFEST.json one line (asserted); segments 1 and passages 4000, the
    manifest's records (render.py 181–182).
51. Lines 148–156, the admit. CONFIRMED: proof.sh as item 19; `@@ADMIT@@` gets F/kit/admit/out.txt, cmp-equal to
    5a/admit/out.txt; 16 paths; HEAD's .gitignore, then the kit's (out.txt: 451 and 461 lines).
52. Lines 158–166, the appendix. CONFIRMED: pkg_5a.sha256, twelve lines, paths from the root (`./…`); the digest in
    full as item 13 (observation 8).

## C. The message (F/kit/msg.tmpl.txt)

53. Line 1, the subject. CONFIRMED, as items 1 and 9.
54. Line 3. CONFIRMED: seat 12-05 §1 item 2 and seat 12-02 §2 item 6; +9 -0; 245 of 245; the overlay;
    ENV_OF_RECORD's versions; offline; `{{BASE}}` the base in full (`sfx`; gate asserts one line names it); n's three
    files at n's manifest's sha256s; the joins asserted; Q6 of 2026-12-03 (seat 12-03 line 19).
55. Line 5, committed by path. FAIL on the date, as item 20; the paths, "unchanged", model-free and "Not pushed"
    hold. Corrected wording: "PI-1's download raw, downloaded on the PI's word of 2026-12-04, placed untracked on
    2026-12-05 and read PASS by the seat, unchanged;" (ASCII, no slash).
56. Line 7. CONFIRMED: lib.sh's ATTR, the attribution line, last.

## D. The kit

57. lib.sh. CONFIRMED: pkg_sha's form (item 13); mask() replaces the venv, then the repository, then the scratch
    (the scratch root does not hold the repository's path, so the order is safe); RESID's `\b` works in
    /usr/bin/grep (a probe on a synthetic string: 1, 0, 1).
58. run.sh's head comment, the entry and the raw against its code. CONFIRMED: each mode's checks as described
    (check 84–126, selftest 128–135, hashes 137–146, render 148–156, after 158–240); the interpreter reached only by
    `cd` on a glob in a subshell, `-I -B`, nice 19, a new TMPDIR; stdout, stderr, exit and elapsed kept apart.
59. run.sh's order. CONFIRMED: check refuses if check.txt or the run's folder exists (243–244); selftest needs CHECK
    PASS; hashes SELFTEST PASS; render HASHES PASS, the repository as at check and no ids folder; after RENDER PASS
    and no after.txt; run_py refuses a step's second run (its out file; its tmp folder's mkdir). Observation 4.
60. run.sh's `after` against what the render writes. CONFIRMED: the report's keys (s_sessions.py 138–139) and the
    manifest's (s_sessions.py 131–134 with render.py 179–185) match after's lists; the conventions' strings match;
    schema.py 48–50 fit after's `sed` form; n's `v.labels` and `v.eos_id` exist; labels.json's candidates are an
    array whose 'space' entry holds 12 labels of 3 ids; the plans' indices are main 0–159 (`s`) and R 0–39 (`i`), as
    plans.load keys them (plans.py 50–53). The told and sham lines rest on schema.py's comments (n's schema lies
    outside the sources). Observation 7.
61. commit.sh's head comment, order and placement. CONFIRMED: fill needs AFTER PASS, no fill folder, no ids folder;
    place needs fill.sha256 and a clean tree, so it refuses a second run; gate needs nothing staged and the three
    ids files listed "??" (place first); verify needs HEAD^ to be the base. src(): the ids from the run, RESULTS.md
    and the raw from fill, the rest from F/kit/src. RESULTS.md's lines 22–23 at HEAD are "## Log — Phase 2" and a
    blank, as fill asserts.
62. pred/selftest_out.txt. CONFIRMED: 246 lines, kit9's 244 with lines 229–230 inserted after line 228
    (answer->reinforced) and the last line 245 of 245; the two inserted lines are "PASS " and the two new raises'
    names (selftest.py 31, 1152, 1155); kit9's equals windows raw lines 2906–3149 (cmp 0).
63. pred/hashes_line1.txt and hashes_closure.txt. CONFIRMED: "<digest> package valence_core/s" (s_sessions.py 78)
    with item 13's digest; the closure equals kit9's lines 2–12 (cmp 0), with no selftest.py among them.
64. pred/render_head.txt's form. CONFIRMED: line 1 is s_sessions.py 114's string with ENV_OF_RECORD; lines 2–4 line
    118's, in TOKENIZER_FILES order (ids.py 69), with n's manifest's sha256s; line 5 "render (s, K7):".
65. That the render prints lines 2–4 rather than stopping. NOT CHECKABLE: ids.py 128–132 compare the folder with the
    checkpoint manifest's pins, which lie outside the sources (observation 14).
66. pred/counts.json and checks.json. CONFIRMED: item 3's derivation.
67. pkg_r.sha256 and pkg_5a.sha256. CONFIRMED: pkg_r cmp-equal to cw/kit/r/package.sha256, its `-c` from R 12 of 12
    OK; pkg_5a differs only in selftest.py's line, `f900f150…fe7f`.
68. base/. CONFIRMED: `git rev-parse HEAD:<path>` equals `git hash-object` for .gitignore and selftest.py.
69. src/ against base/ and the tree. CONFIRMED: item 9's diff; .gitignore 451a452,461; src's PI-1 raw cmp-equal to
    the untracked copy in the tree.
70. expected_status.txt and paths.txt. CONFIRMED: nine paths, each line newline-ended; M .gitignore, RESULTS.md and
    selftest.py; A the three ids files, PI-1's raw (untracked now), the render's raw and the values-check raw.
71. admit/. CONFIRMED: proof.sh cmp-equal to 5a/admit/proof.sh; out.txt cmp-equal to 5a/admit/out.txt; the side
    files equal out.txt's sections; each line fits git's rules (the subfolder's file by 458, its directory excluded).
72. 5a/tok and F/tokcopy.sh. CONFIRMED: item 15; the script refuses a non-empty folder, takes the configs from
    pi1/dl, finds the hub's folder by an array glob with one match, and checks each sha256 and the three-file count.
73. F/standin's three fills: form and tokens. CONFIRMED: no line over 118 but the entry's three link-only lines; the
    raw's prose at most 118, its 28 fence lines balanced; no tab; residue 0; no local path, time or email but the
    attribution's; the kit's placeholder pattern finds 0 in each (one JSON line in a fence holds "}}").
74. The stand-in harness and logs. CONFIRMED: test_kit.sh's scenarios (ok, bad-selftest, bad-env, bad-passages,
    bad-label, bad-tail), its 16 files copied after the rev-parse and hash-object check, its patches; the logs show
    each pass and each refusal as designed; ok-t3's fill is F/standin.

## E. The transcript

75. F/msgs. CONFIRMED: coord_msg_next equals the `.message.content` of J line 148138 and coord_msg_item6-relay that
    of J line 134096, each of type "user", by cmp.

## F. Form

76. The entry template. CONFIRMED: 149 lines, the last blank; over 118 only lines 16, 22 and 26 (184, 150, 206),
    each link-only; line 6, filled, is 75; no tab; 15 sha256s abbreviated and one in full; four 7-character commit
    ids; no residue (lib.sh's pattern), local path, email or time (observation 19).
77. The raw template. CONFIRMED: 166 lines; 28 fence lines, balanced; prose at most 118 (lines 66 and 102 fenced);
    no tab; three sha256s abbreviated, one in full, and one 40-character revision in full; no residue, email or time.
78. The message template. CONFIRMED: 7 lines, ASCII, no slash, the attribution last, `{{BASE}}` once.

## Observations

1. lib.sh line 17's comment repeats "placed untracked on 2026-12-04" (scratch only; fix it with items 20 and 55).
2. The departures' head and their first item count "from" the report's message: the SendMessage itself (J line
   148054) is not among the 148; "after its message …, through its count" would say so.
3. The identifiers item lists those Code knows of; two more uses lie in the range: the residue pattern over the
   admit's out.txt (J line 149240, count 0) and a `grep -c` of the user's name and the ids' heads (J line 149331).
4. "Nothing retried" rests on procedure: `run.sh after` can run again after a failed after (it writes only into
   scratch), and `check` again if it failed before its mkdir; every other mode refuses a second run.
5. Unused: VCRAW (lib.sh 21), and fill's PG-CHECK and PG-AFTER substitutions (no template holds them; the pgrep
   counts reach the raw through check.txt and after.txt).
6. The freeze holds no kit.sha256 and no src/results/raw/2026-12-06_s-ids_valuescheck.md: kit_ok and place need
   both, and `[[VC-SUMMARY]]` must be filled before kit.sha256 is cut, as fill refuses any `[[…]]` token.
7. after's `.spec_sha256 == $spec` compares schema.py's constant with itself (the render writes that constant): it
   cannot fail while the wiring stands, and nothing in the window hashes PROPOSAL-s v0.2 (at its pin today, item
   16). The plans and the pool are checked by plans.load (plans.py 37–40).
8. The appendix (raw 160–162) sets the digest beside twelve files; the digest covers the eleven valence_core/s/*.py
   only. "(over the eleven `valence_core/s/*.py`)" would say so.
9. The admit's "the nine elsewhere … keep … their deciding lines": two of them, under data/n/ids/, have none ("::")
   under either file.
10. The fenced commands (raw 66 and 102) leave out run.sh's redirections and marker comments; "(stdout and stderr
    into the run's raw folder)" would say so.
11. fill's inc() prints nothing for a missing file, and pkg_sha's `exit 1` inside its piped loop ends only the loop;
    neither can pass a wrong value (the gates make the files exist; a short digest fails its comparison).
12. mask() covers the repository, the scratch and the venv: a home-folder path elsewhere in the render's stderr (the
    HF cache, say) would stop fill at the residue check: a stop, not a leak.
13. The two cases' account rests on n's text constants (the user and assistant tags, the zone prompt opening "You
    are", the choice prompt "You may") as selftest.py 1140–1145 show them; n's sessions.py is outside the sources.
14. The checkpoint manifest is outside the sources; n's raw of 2026-11-16 (lines 60–62) shows the same three
    sha256s equal to its instruct entry's pins then.
15. Entry line 37, "the class's only assertion": the label loop also asserts the answer's form (render.py 100–108);
    "the class's only prefix assertion" would be exact.
16. The message's attribution line holds an email address, as the attribution requires; §1.F's "no email" cannot
    hold for that line.
17. `after` is read-only in the repository; it also uses `sed`, `wc`, `ls`, `git rev-parse` and `pgrep`, and writes
    five count files into the run's raw folder.
18. run.sh's head comment for `check` names n's ids manifest; the code also checks labels.json committed and clean
    (line 96), as check's own output says.
19. The entry's 7-character ids (lines 17, 23, 27, 31; `{{BASE7}}`) are commit ids, read as outside the sha256
    rule. The absolute forms are system names (`/dev/null`, entry 83 and 133, raw 151; `/usr/bin/grep`, entry 110
    and 122) and root-anchored .gitignore patterns (entry 80–81, 86–87); none is a local folder.

## Commands, by kind

- Digests: `shasum -a 256` (the freeze's `-c`; files in F, 5a/tok, pi1/dl, kit9's lists and the repository's
  named sources) with `cut`; the package digest in shell over valence_core/s/*.py (`ls -A`, `wc -c`, `cat`).
- Comparison: `diff -r`, `diff`, `cmp`, with process substitutions.
- Git: `git log --format=%h -n 1 -- <path>`; `git rev-parse HEAD:<path>` against `git hash-object`; `git
  ls-files`; `git diff --name-only`; `git status --porcelain`; the departing forms below.
- Reading: the Read tool; `sed -n`, `awk`, `fold`, `head`, `tail`, `wc -l`, `tr`, `sort`, `uniq`, `cut`; name-only
  `ls -A`; a `find` pruning ckpt and reports; `/usr/bin/grep` over named files, and once over a synthetic string.
- `jq`: n's manifest, labels.json, plans.jsonl, pred's JSON; J's two message records (cmp); in J lines
  148055–149407, tool_use names, ids and inputs and tool_result contents, printed masked by `sed`; `jq -n`.
- `awk` over this report's text, by heredoc, for its widths. Nothing written; no interpreter; nothing of the kit
  run; no network.

## Departures

1. A `find` over 5a/test (ckpt, reports and repo pruned) descended into the stand-in runs' `5a/overlay` folders and
   printed their file names: rule 4 bars listing a folder named overlay… in scratch. No marker in any argv.
2. A name-only `ls -A valence_core/m` (§2 names only resume.py there); its output named two marker-named files.
3. One `git status --porcelain -- <six paths>`: item 1 permits it bare. It printed nothing.
4. Uncertain: one `git diff --name-only c06500f HEAD -- valence_core scripts`, its pathspec not beside `-- .`.
5. J beyond §1.E's fields: a count of record types over J lines 148055–149407, and the types of J lines
   148055–148066, an assistant record's block types among them; no content printed.
6. One print from J's range left part of Code's scratch root unmasked (the user's name and the ids were masked);
   later prints masked it whole.
7. One command looped over pred/hashes_closure.txt's eleven paths with `git rev-parse HEAD:<path>` and `git show
   HEAD:<path> | shasum -a 256`: `git show` of content is outside item 1; ten of the files lie outside §2's
   sources; and one path, the adapters folder's marker-named file, put a guard word into two git processes' argv.
   It printed one count (all eleven equal); no content; nothing written. It informs no verdict here.

## V2. Report `report_V2`, as returned

# s — ids of record (5a): blind values-check V2, the changes since V1 (report v1)

Items 54: CONFIRMED 50, IMPRECISE 2, FAIL 0, NOT CHECKABLE 2. Observations 10. This brief's sha256 `18637661…cf94`.

Names: repository paths are R-relative; scratch paths S-relative, with F1 = `5a/vc/frozen_v1`, F2 = `5a/vc/frozen_v2`
and FV = `5a/vc/frozen_v2vc`; the transcript is "J line N". V1 = the first check's report (`FV/vc/report_V1.md`),
its items and observations cited "V1 #N" and "V1 obs N"; disp = `FV/vc/dispositions.md`; this report's own are
"item N" and "observation N". Kit and fill line numbers are F2's unless F1's are named. Hashes abbreviated by `cut`;
arithmetic by `jq -n`.

Freezes: `shasum -a 256 -c` from inside each: F1 30 of 30 OK, F2 30 of 30 OK, FV 10 of 10 OK; each holds its
manifest's files and no other (a pruned `find`). `diff -r` of F2/kit and 5a/kit: no difference. F1 against F2: eight
files differ (kit: entry.tmpl.md, raw.tmpl.md, msg.tmpl.txt, lib.sh, run.sh; standin: entry.md, msg.txt and the
render's raw); the other 22 are `cmp`-equal.

## A. The changes since F1 (every hunk)

1. run.sh lines 7–12, `check`'s head comment: "n's ids manifest and labels committed and clean" (V1 obs 18).
   CONFIRMED: a word diff of F1's and F2's lines 7–12 adds "and labels" and nothing else (the rest reflowed); line
   97 checks `NLAB` (`data/n/ids/labels.json`) committed and clean beside n's manifest.
2. run.sh lines 21–24 (F1 21–23), `after`'s head comment: "read-only in the repository"; "descriptive counts, four
   of them written into the run's raw folder beside its log" (V1 obs 17). CONFIRMED: the word diff adds only those
   words; lines 233–236 write tmp_selftest, tmp_hashes, tmp_render and pgrep_after into `$W/raw` (W = `$S/5a/run`),
   where `log` (lines 72–83) keeps after.part and after.txt.
3. run.sh and lib.sh, comment text alone. CONFIRMED: both run.sh hunks are `#` lines before and after; lib.sh line 17
   is an assignment with a trailing comment, and its part before `#` is byte-equal (a shell compare): only the
   comment changed; `diff` shows no other hunk in either file.
4. lib.sh line 17's comment, "downloaded on the PI's word of 2026-12-04, placed untracked on 2026-12-05" (V1 obs 1).
   CONFIRMED: RESULTS.md at HEAD (clean: `rev-parse HEAD:` equals `hash-object`), line 1431 (the PI's "(ii) n-build
   downloads", PI date 2026-12-04), lines 1420–1423 (placed with block v3 on the PI's "Place both", PI date
   2026-12-05, and left untracked) and 1441–1442 ("Place both"); the seat's raw of 2026-12-05, line 48.
5. msg.tmpl.txt line 5, PI-1's raw (V1 #55). CONFIRMED: V1's corrected wording, cut by `sed` from V1's lines
   178–180, is found verbatim in the joined message (`grep -F`); its facts as item 4, with the seat's §6 heading
   "read — PASS" (its line 46); the line is ASCII with no slash.
6. entry line 37, "the class's only prefix assertion" (V1 obs 15). CONFIRMED: V1's wording; the diff adds "prefix"
   alone; render.py (clean at HEAD) lines 98–99 are the label loop's one prefix assertion, lines 100–108 assert the
   answer's form, the close and the label, and the class has no `join` call (line 110 counts it).
7. entry lines 68–76 (F1 68–74), the `after` bullet (V1 obs 17). IMPRECISE. True: "read-only in the repository",
   "printing no id", "it writes only its log and four counts, in the scratch" (item 2); the rest is F1's words, the
   parenthesis moved and `{{LENS}} ids.` set on a line of its own (word diff). Not whole: of git it names `rev-parse`
   alone, but `after` also runs `git status --porcelain --untracked-files=no` and `git diff --cached --name-only`
   (lib.sh 28–31) and `git ls-files` (lib.sh 44–48) through `repo_as_at_check` (run.sh 162, 39–44), and `cat`,
   `tail`, `tr`, `sort`, `cut` and `cp`. Corrected wording, lines 68–69: "(by `jq` and `shasum`, with `sed`, `wc`,
   `ls`, `pgrep`, git's `rev-parse`, `status`, `diff --cached` and `ls-files`, and the shell's text tools; it writes
   only its log and four counts, in the scratch)".
8. entry lines 91–92 (F1 89), "(the two under `data/n/ids/` have none, under either file)" (V1 obs 9). CONFIRMED:
   the diff adds that parenthesis alone; 5a/admit/ci_before.txt and ci_after.txt, lines 14–15, read `::` for
   data/n/ids/MANIFEST.json and other.json; F2's admit/out.txt (`cmp`-equal to 5a/admit/out.txt) has the same at its
   lines 34–35 and 69–70.
9. entry lines 97–99 (F1 94–95), PI-1's raw (V1 #20). CONFIRMED: V1's corrected wording found verbatim in the joined
   entry; its facts as items 4–5; the raw in the tree is untracked, `cbb558fe…b474`, 196 lines, `cmp`-equal to the
   kit's copy.
10. entry lines 110–114 (F1 106–109), the departures' head (V1 obs 2). CONFIRMED: "after its message …, through its
    count" as proposed (found verbatim), with "with what the values-check found" and "no second blind check has
    swept the calls" (word diff). J lines 148055–149407 hold 148 tool calls, 90 of them Bash (Edit 24, Read 22,
    Write 7, update_plan 4, wrap_up 1); J line 148055's result answers a call before the range (a message delivered
    to the coordinating session); J line 149407 is the count, a Bash call counting from J line 148055. What the
    values-check found: V1 #28, #34 and obs 3, applied. Observation 4.
11. entry lines 125–130 (F1 120–124), the globs row (V1 #28). CONFIRMED: V1's wording found verbatim, the old
    tokcopy.sh tail after it unchanged (a shell compare); J line 148633's input runs in that order, its result
    printed "lib entries: 1" and the two dist-info names; no program's argv there holds a guard word.
12. entry lines 149–151 (F1 143–144), the identifiers row (V1 obs 3). CONFIRMED: J line 148741 (the residue pattern
    over PI-1's raw, count 0), J line 149240 (a residue pattern over the admit's out.txt, count 0) and J line 149331
    (both sessions' ids as `sed` masks; a `grep -c` of the home folder's name and the ids' heads over the
    extraction's output). Observation 5.
13. entry lines 153–155 (F1 146–148), the uncertain rows (V1 #34). CONFIRMED: V1's wording found verbatim; J line
    148310's input holds two `ls results/raw` and J line 148401's one: three in the range's Bash inputs.
14. raw line 13, "(the kit's nine on their PASS lines)" (V1 #36). CONFIRMED: V1's wording found verbatim; run.sh's
    five modes and commit.sh's four (lines 138, 176, 210, 233) end on "<MODE> PASS"; call 9, `git commit`, prints
    none.
15. raw lines 63–64 and 100–101, the redirections (V1 obs 10). CONFIRMED: run.sh lines 54 and 60 send stdout and
    stderr into `$W/raw`, which `mask` (lib.sh 26) prints as `<scratch>/5a/run/raw`; these are the raw's two fenced
    commands (lines 67 and 104); the hashes' command is described, not fenced.
16. raw lines 163–164 (F1 161–162), the appendix's digest (V1 obs 8). CONFIRMED: pkg_5a.sha256's twelve lines are
    the eleven `valence_core/s/*.py` and `scripts/s_sessions.py`; `pkg_sha` (lib.sh 32–42) and m's
    `package_sha256_of` (valence_core/m/resume.py 328–350) hash the folder's `*.py` alone; `git ls-files
    valence_core/s` lists eleven `.py` files.
17. standin/msg.txt, two hunks. CONFIRMED: line 3, the base in full, a stand-in value (ok-t3's base `4215eb7`,
    ok-t4's `3c47dbe`, each the harness's own commit, test_kit.sh 32–36); line 5, V1 #55's change carried.
18. standin/entry.md, ten hunks. CONFIRMED: eight carry the template's; lines 42–43, the base's seven characters and
    the kit at `28fb0bb5…89b1` (F1 `9e6abc2e…c688`), each the sha256 of its own run's kit.sha256 (ok-t4, ok-t3);
    line 103, the raw at `5c656022…7d5e`, 550 lines (F1 `6a447d02…6737`, 548), each freeze's stand-in raw by `shasum`
    and `wc -l` (548 + 2, the template's two added lines).
19. The stand-in render's raw, six hunks. CONFIRMED: lines 6, 12–13 and 64, the stand-in base and kit (12–13 also
    V1 #36's change); lines 80–81, 376–377 and 534–535, the template's three other changes carried.
20. The stand-in run `ok-t4`. CONFIRMED: its kit copy differs from F2/kit only by the harness's patches (lib.sh's R,
    S and BASE; the two source lines; the probes and run lines; the values-check token) and additions (kit.sha256,
    fill.sha256, fill/, a stand-in values-check raw); its three fills are `cmp`-equal to F2/standin, and ok-t3's to
    F1/standin; its log shows each pass and refusal of the `ok` sequence through the last refused `place`; the two
    runs' logs differ only in the base, the fill's outputs and the commit (observation 9).

## B. The dispositions (disp, whole)

21. Coverage. CONFIRMED: V1 #20 and #55 (FAIL), #28, #34 and #36 (IMPRECISE), #65 (NOT CHECKABLE), V1 obs 1–19 and
    V1's departures each have a disposition, under V1's number and verdict; V1 has 78 items (72, 3, 2, 1) and 19
    observations (my count by item).
22. The opening paragraph. CONFIRMED as to its sources: RESULTS.md lines 1420–1423, 1431 and 1441–1442 and the
    seat's raw line 48 (§6) hold the record; 5a/sweep/bash_all.txt lies in the folder the entry names; the five kit
    files changed are those listed (A); `ok-t4` as item 20. That Code re-checked each finding is its own account.
23. V1 #20 and #55. CONFIRMED: items 4, 5 and 9.
24. V1 #28 and #34. CONFIRMED: items 11 and 13; 5a/sweep/bash_all.txt line 34 is the venv probe as V1 #28 gives it,
    its line 8 holds two `ls results/raw` and its line 14 one.
25. V1 #36. CONFIRMED: item 14.
26. V1 #65, no change. CONFIRMED: no hunk answers it; n's ids.py (clean at HEAD), `check_tokenizer_dir` (lines
    122–133), raises SystemExit on a pin mismatch, so the render exits nonzero; `do_render` asserts exit 0 (run.sh
    151); fill needs AFTER PASS and place needs the fill (commit.sh 37, 41).
27. V1 obs 1, 2, 3, 8, 9, 10, 15 and 18, "applied". CONFIRMED: items 4, 10, 12, 16, 8, 15, 6 and 1.
28. V1 obs 4, "no change to the scripts". CONFIRMED: run.sh's code and commit.sh are unchanged; the raw's "The
    window" keeps "each its own" and "nothing retried". Its clause on the window's request: item 36.
29. V1 obs 5, no change. CONFIRMED: no hunk; `VCRAW` (lib.sh 21) is used nowhere; the two `PG-` substitutions
    (commit.sh 86) meet no token in the three templates (`grep -c` 0 each); the counts reach the raw in check.txt
    and after.txt.
30. V1 obs 6, "as planned". CONFIRMED as to the present: no hunk; 5a/kit (equal to F2/kit) holds no kit.sha256 and no
    values-check raw; FV holds the raw and the line filled from it. The rest is a plan (observation 3).
31. V1 obs 7, no change. CONFIRMED: no hunk; `check` asserts HEAD the base and no tracked change (run.sh 86–87);
    PROPOSAL-s v0.2, clean at HEAD, is at schema.py's SPEC_SHA256, `4a9ab6a7…305a`.
32. V1 obs 11, 13, 14, 16 and 19, no change. CONFIRMED: no hunk answers any; each, as V1 gives it, is a reading with
    no defect to fix.
33. V1 obs 12, but the library reading. CONFIRMED: no hunk; n's raw of 2026-11-16 (clean at HEAD), line 58, is the
    notice that PyTorch was not found, with no path; `/usr/bin/grep` over the six files named finds no `logging`,
    `sys.stdout` or `stderr`; kit9/raw's selftest_err.txt and hashes_err.txt are 0 B (`wc -c`; its two others too).
34. V1 obs 12, Code's reading of the venv's library (the logger's default handler on stderr) and the stdout it
    expects from it. NOT CHECKABLE: the library lies outside the sources.
35. V1 obs 17. IMPRECISE. True: "four counts (…; `run.sh` lines 233–236), not five" (F2's numbering: observation 6);
    "`run.sh`'s head comment says "read-only in the repository"". Overstated: "the entry's `after` bullet names its
    tools" (item 7). Corrected wording, with item 7's correction applied: "the entry's `after` bullet names its tools
    (git's `status`, `diff --cached` and `ls-files` among them, which the observation left out) and those writes".
36. The window's request: V1 obs 4 ("the window's request says so"), V1 obs 17 ("The window's request says four")
    and the closing paragraph ("takes the same two corrections"). NOT CHECKABLE: the request lies outside the sources.
37. Departures. CONFIRMED: V1 lists seven; the seventh as disp gives it (`git rev-parse` and `git show` of
    `HEAD:<path>` on the adapters folder's marker-named file; one count printed, nothing written); the values-check
    line names them by number and the seventh by its content, and the raw holds all seven whole. Observation 7.
38. "After the check, Code's own: none in the kit". CONFIRMED: each kit hunk answers a finding (items 1–16).

## C. The values-check raw (FV/2026-12-06_s-ids_valuescheck.md)

39. Structure. CONFIRMED: 398 lines (`jq -n`: 17 + 1 + 1 + 1 + 317 + 1 + 60); head.md at lines 1–17, a blank at 18,
    "## V1. Report `report_V1`, as returned" at 19, a blank at 20, report_V1.md at 21–337, a blank at 338,
    dispositions.md at 339–398 (`sed -n` ranges, `cmp`); the whole is `cmp`-equal to that concatenation; each part
    ends in a newline.
40. The report as extracted. CONFIRMED: J line 149879 is of type "user"; from `.origin.handbackReportText` (320
    lines; BEGINS once, at 2; ENDS once, at 320) and from `.message.content`, a string (326 lines; the markers at 5
    and 323; de-indented by `sed -E 's/^  //'`), the lines strictly between are each `cmp`-equal to report_V1.md
    (process substitution; nothing written).
41. The head's statements. CONFIRMED: frozen_v1.sha256's sha256 is `ceff8e31…7458`; it names 30 files: the kit's 23,
    its three templates among them, the three fills (ok-t3's, by `cmp`), tokcopy.sh (the tokenizer folder's
    script), memo.txt (a memo of Code's calls) and the coordinating session's two messages; V1's report says it ran
    no interpreter and nothing of the kit. Outside the markers: in the plain field, V1's head line alone (line 1;
    the field ends on the ENDS line); in the message, the sender line, the opening tag and the hand-back note (lines
    1–3) before that head line, and the closing tag, a blank line and the app's note (lines 324–326); lines 4–323
    each carry the two-space indent (21 of them nothing else). Observations 1 and 2.
42. The tools. CONFIRMED: build_vcraw.sh writes the head, then per report "\n<title>\n\n" and the report, then "\n"
    and the dispositions, its title "## V<k>. Report `<name less .md>`, as returned", and checks each part's place;
    extract_report.sh takes each field's first BEGINS and last ENDS, de-indents the message's lines, and keeps the
    plain field's text only if the two agree (`cmp`). Neither was run.

## D. The entry's values-check line (FV/entry_vcfilled.md)

43. The fill. CONFIRMED: `diff` of F2's template and the filled entry is one hunk, line 104 to lines 104–115; those
    lines equal vc_summary.md with `[[VC-SHA]]` as `2e92d410…9af8` (the raw's sha256, by `cut`) and `[[VC-LINES]]`
    as 398 (`cmp`); the other lines are `cmp`-equal to the template's.
44. vc_fill.sh. CONFIRMED: it fills the two tokens from the raw by `cut` and `wc -l`, asserts the line once
    (`grep -c -x -F`), puts the filled summary whole in its place (`awk`), and asserts no token and no long line
    left. Not run. Observation 10.
45. "one blind values-check before the window, of the kit whole (…) and the last stand-in run's fills, its report
    committed whole with Code's dispositions". CONFIRMED as of the freezes (V1's brief, F1, items 39–41);
    observation 1.
46. "78 items (72 CONFIRMED, 3 IMPRECISE, 2 FAIL, 1 NOT CHECKABLE) and 19 observations". CONFIRMED: my count of each
    item's first verdict, items numbered 1–78 with no gap; `jq -n` 72 + 3 + 2 + 1 = 78; observations 1–19.
47. The two FAILs, the three IMPRECISE items and the NOT CHECKABLE one, as described: "applied as proposed" and
    "the window's". CONFIRMED: items 5, 9, 11, 13, 14 and 26.
48. "Observations 1–3, 8–10, 15, 17 and 18 applied; 4–7, 11–14, 16 and 19 no change". CONFIRMED: nine and ten,
    together 1–19 with no overlap (`jq -n`), as disp and the hunks have them.
49. The check's own departures, seven, the seventh as described. CONFIRMED: item 37.

## E. The commit message (F2/kit/msg.tmpl.txt)

50. CONFIRMED: the changed claim as item 5; no byte outside ASCII (`LC_ALL=C grep -c '[^ -~]'`: 0); no slash (0);
    7 lines; the last the co-author line, lib.sh's `ATTR`.

## F. Form

51. The changed lines of the entry and raw templates. CONFIRMED: at most 116 characters (entry) and 115 (raw), by
    the brief's `awk`; the raw's 28 fence lines alternate open and close; no tab; hashes in full or first 8 … last
    4 only (seven-character commit ids aside); no local path, residue, email or clock time.
52. FV/entry_vcfilled.md, whole. CONFIRMED: 167 lines; over 118 only lines 16, 22 and 26, each a link alone; no tab;
    lib.sh's residue pattern finds 0; its two time-like matches are the seat's "v4" line references, not times.
53. F2's three stand-in fills, whole. CONFIRMED for the entry (over 118 only its three link-only lines) and the raw
    (over 118 only fenced lines; 28 fence lines in order); no tab, residue or clock time in any. The message's lines
    1, 3 and 5 hold 261, 741 and 428 characters, by its form (E): observation 8.
54. The values-check raw. CONFIRMED: its head and dispositions at most 115 characters, no tab, no hash but
    `ceff8e31…7458`; the whole raw has no tab, no line over 118, no match for the home folder's name or prefix, the
    session ids, a tool call's or an agent's id, an email, an absolute path or a clock time (lib.sh's residue
    pattern and build_vcraw.sh's: 0 each), and no guard word (the brief's bracketed pattern: 0).

## Observations

1. The line counts "one blind values-check", while the head's title and text speak of "values-checks", "Each
   report" and "the reports", and disp (V1 obs 6) has the raw and the line made "after the checks". This check, V2,
   is a second before the window. If its report joins the raw, the head (which describes V1's freeze alone), the
   line ("one", and V2's counts), the raw's sha256 and line count all change and vc_fill runs again; if it does
   not, the head's plurals should be singular.
2. The head names the live tools, `5a/vc/build_vcraw.sh` and `5a/vc/extract_report.sh`; FV holds copies under
   `tools/`. That the two are equal lies outside the sources.
3. test_kit.sh line 46 writes "stand-in values-check raw" over the test kit's
   `src/results/raw/2026-12-06_s-ids_valuescheck.md`, whatever the kit holds: a re-run "on the kit with them"
   (disp, V1 obs 6) would carry the filled entry line through fill, place and gate, but not the real raw. That raw
   first meets gate's residue count over the staged diff (commit.sh 200) in the window, where a stop at call 8
   leaves the nine paths placed and staged (`git add`, line 189).
4. "no second blind check has swept the calls" presupposes a first; V1's brief (its §1.A) had V1 check "what each
   item says, not whether the list is complete". "no blind check has swept the calls for completeness" is exact.
5. The identifiers row (entry lines 148–151) is less than whole: J line 149240's pattern held the home folder's
   name and one session id's head, not "the session ids"; J line 149331's `sed` masks held, beside the two
   sessions' ids, the scratch root, the repository's path and the home folder, each with the user's name in it.
   The list claims no completeness; naming those would make the row whole.
6. disp's "`run.sh` lines 233–236" are F2's numbering (F1's 232–235), while its opening says the report's line
   numbers are F1's; "(the second freeze's)" would say so.
7. V1's departure 1, a `find` that listed the stand-in runs' overlay folders, was also against its brief's rule 4,
   as V1 says; disp calls only the seventh a breach of rule 4, and the line singles out the seventh alone.
8. §1.F's 118 rule over "F2's three stand-in fills whole" cannot hold for the message, whose 7-line form (E) keeps
   each paragraph on one line; gate checks its ASCII, slash, tokens, residue, base and last line, not its widths
   (commit.sh 202–208). V1 #73 said "no line over 118 but the entry's three link-only lines": F1's stand-in message
   had lines 1, 3 and 5 at 261, 741 and 385.
9. The "SCENARIO PASS" disp cites is test_kit.sh's own stdout (its line 93), not in ok-t4's log.txt; the log shows
   every step through the last refusal, after which the harness prints it.
10. vc_fill.sh's head says it writes "<out> only (and a dot-file beside it)": the dot-file is
    `5a/vc/.vc_summary_filled.md`, beside <out> only when <out> is in 5a/vc, and `<out>.part` is written before the
    move.

## Commands, by kind

- Digests: `shasum -a 256` (the three manifests' `-c`; this brief, the manifests, FV's raw, the stand-in raws, the
  test kits' kit.sha256, PI-1's raw, the seat's raw of 2026-12-05, PROPOSAL-s v0.2) with `cut`.
- Comparison: `diff -r`, `diff`, `cmp`, word diffs by `tr`, with process substitutions; shell string compares.
- Git, in the repository: `git rev-parse HEAD:<path>` against `git hash-object -- <path>`; a bare `git status
  --porcelain`, counted; `git ls-files`; `git rev-parse HEAD` (departure 1).
- Reading: the Read tool; `sed -n`, `cat -n`, `cut`, `fold`, `head`, `tail`, `wc -l`, `tr`, `sort`, `uniq`, `od`,
  `awk`; name-only `ls -A`; a pruned `find`; `/usr/bin/grep` over named files; `wc -c` of kit9/raw's four
  `*_err.txt` and of FV's raw.
- `jq`: J line 149879's two fields; in J lines 148055–149407, tool_use names, ids (compared, not printed) and
  inputs, and tool_result contents selected by id, printed masked by `sed`; `jq -n`; and my own drafts of this
  report from this check's own transcript (departure 7).
- `awk` over this report's text, by heredoc, for its widths, numbering, verdict counts and residue. Nothing written
  (one `/dev/stdout`); no interpreter; nothing of the kit or its tools run; no network; no output passed the
  display limit.

## Departures

1. `git rev-parse HEAD` printed once (item 1 of the list permits `git rev-parse <rev>:<path>` compared in the shell).
2. Uncertain: two `git ls-files` with a narrow pathspec not beside `-- .` (`valence_core/s`; PI-1's raw's path).
3. J line 148055: its tool_result's content printed (masked, cut at 200 characters), though its call precedes the
   range; V1's brief §1.E allows contents for the range's calls.
4. The `type` of each J record read printed (for J line 149879 also the origin's and its two fields' JSON types and
   the plain field's length), beyond §1.G's fields; nothing else of them.
5. One print of J line 149879's message (its lines 1–5) showed V1's agent id in the wrapper's opening tag, unmasked:
   §1.G's masks were applied, my extra mask's word boundaries fail in BSD `sed`; it is quoted nowhere here.
6. Uncertain: a name-only `ls` of `5a/vc` named files outside the sources; none was read.
7. My context was compacted before this report was assembled; my drafts of its head and items 1–54 were recovered
   by `jq` from this check's own transcript, outside rule 5's scope: only my own `Bash` inputs holding the width
   check's `awk` were printed.

## Code's dispositions

### Report V1, the kit, its entry and its raws

Each finding was re-checked at its source before it was applied: the record of PI-1's raw in `RESULTS.md` at HEAD
(lines 1420–1423, 1431 and 1441–1442) and in the seat's answers of 2026-12-05 (line 48, §6), by reading; the
departures' rows by the sweep of the session's transcript that the entry's departures name
(`5a/sweep/bash_all.txt`); the admit's side files, the package manifest and the scripts by reading. The report's
line numbers are the first freeze's (`5a/vc/frozen_v1/`); the changes are named by file and section. Changed after
the check, in the kit: `entry.tmpl.md`, `raw.tmpl.md`, `msg.tmpl.txt`, one comment in `lib.sh` and the head
comment of `run.sh`; nothing else. The stand-in test `ok` ran again on the changed kit (`5a/test/ok-t4`): its log
shows each step through the last refusal, after which its harness printed SCENARIO PASS; its three fills are in
the second freeze (`5a/vc/frozen_v2/standin/`).

- **Items 20 and 55 (FAIL):** applied as proposed: the entry's bullet on PI-1's raw, and the message's line 5 in
  its ASCII form. The record has the raw downloaded on the PI's word of 2026-12-04 and placed untracked, with block
  v3, on the PI's "Place both" (PI date 2026-12-05).
- **Items 28 and 34 (IMPRECISE):** applied as proposed (the departures' globs; the uncertain rows). The sweep holds
  the venv probe as item 28 gives it (its line 34), and the listings of `results/raw` as item 34 counts them: two
  in one call (its line 8), one in another (its line 14).
- **Item 36 (IMPRECISE):** applied as proposed (the raw's "The window").
- **Item 65 (NOT CHECKABLE):** no change: the checkpoint manifest lies outside the check's sources (observation
  14). The render checks the tokenizer folder against its pins in the window; a refusal there fails call 4, and the
  window ends with nothing placed.
- **Observations:**
  - 1: applied: `lib.sh`'s comment on PI-1's raw says what the entry now says.
  - 2: applied as proposed (the departures' head), which now also says that the list holds what the check found
    and that no blind check has swept the calls for completeness (V2's observation 4).
  - 3: applied: the identifiers row names both uses.
  - 4: no change to the scripts: the window's procedure, each call once and nothing retried, bars a second `after`
    or `check`; the window's request says so.
  - 5: no change: `VCRAW` and the two `PG-` substitutions are inert; the counts reach the raw in `check`'s and
    `after`'s logs.
  - 6: as planned: this raw, the entry's values-check line (filled from this raw) and `kit.sha256` are made after
    the checks; the stand-in tests run again on the kit with them, and `kit.sha256` is cut last.
  - 7: no change: `check` holds the tracked tree at the base (HEAD the base, no tracked change), where item 16
    found PROPOSAL-s v0.2 at `schema.py`'s pin; `after`'s comparison checks the render's wiring, no more.
  - 8: applied: the appendix names the eleven `valence_core/s/*.py` the digest covers.
  - 9: applied: the admit's bullet says that the two under `data/n/ids/` have no deciding line under either file
    (`::` in `5a/admit/ci_before.txt` and `ci_after.txt`, lines 14–15).
  - 10: applied: the raw says, before each fenced command, that its stdout and stderr go into the run's raw folder.
  - 11, 13, 14, 16 and 19: no change: each a reading, not a defect.
  - 12: no change: a stop, not a leak, as the observation says; and not expected. n's render of 2026-11-16 printed,
    beside its report, one line, the transformers library's notice that PyTorch was not found, with no path (its
    raw, line 58). By Code's reading of the venv's library (its `__init__.py` and `utils/logging.py`), the notice
    goes through the library's logger, whose default handler writes to stderr, and none of the render's files Code
    searched configures logging or names `sys.stdout` (a `grep` of `scripts/s_sessions.py`,
    `valence_core/n/ids.py` and four s modules, `render.py`, `guard.py`, `schema.py` and `plans.py`): the render's
    stdout should keep the six lines declared, and its stderr, kept whole and descriptive, the notice. kit9's
    self-test and hashes wrote no stderr (`kit9/raw/`, 0 B each), as calls 2 and 3 require.
  - 15: applied as proposed.
  - 17: applied: `after` writes its log and four counts (the three temporary folders' entries and the process
    count; `run.sh` lines 233–236, the second freeze's numbering), not five; the entry's `after` bullet names its
    tools (git's `status`, `diff --cached` and `ls-files` among them, which the observation left out) and those
    writes, and `run.sh`'s head comment says "read-only in the repository". The window's request says four.
  - 18: applied: `run.sh`'s head comment names n's labels.
- **Departures:** the check's seven, as its report gives them; the entry's values-check line carries them. Two
  were against the brief's rule 4: the first, as the report says, a `find` that printed the stand-in runs'
  overlay folders' file names; and the seventh, which put a guard word into two git processes' argv
  (`git rev-parse` and `git show` of `HEAD:<path>`, the path the adapters folder's marker-named file). Both are
  recorded for the seat. The seventh printed one count and wrote nothing.
- **After the check, Code's own:** none in the kit. The window's request, outside it, takes the same two
  corrections (PI-1's raw's placement date; `after`'s four counts).

### Report V2, the changes since V1

Each finding was re-checked at its source before it was applied: `run.sh`'s `do_after` and the checks it calls in
`lib.sh`; the session's transcript at the lines observation 5 names (their commands, masked); V1's brief (its rule
4); the stand-in harness; the tools against their copies in the third freeze (`5a/vc/frozen_v2vc/tools/`, by
`cmp`). The report's line numbers are the second freeze's, as it says. Changed after the check: in the kit,
`entry.tmpl.md` (the `after` bullet, the departures' head, the identifiers row, and the values-check line filled
from this raw) and this raw's copy under `kit/src/`; outside the kit, V1's dispositions above (four places), this
section, the raw's head, the values-check line's text (`5a/vc/vc_summary.md`), `vc_fill.sh`'s head comment and the
stand-in harness (`5a/test/test_kit.sh`). No blind check has read these changes.

- **Item 7 (IMPRECISE):** applied as proposed: the entry's `after` bullet names `pgrep`, git's `rev-parse`,
  `status`, `diff --cached` and `ls-files`, and the shell's text tools, in the check's words (`run.sh`'s `do_after`
  and `repo_as_at_check`; `lib.sh`'s `tracked_clean` and `pi1_ok`).
- **Item 35 (IMPRECISE):** applied as proposed, in V1's dispositions above (observation 17), with item 7.
- **Items 34 and 36 (NOT CHECKABLE):** no change. 34: the library lies outside the check's sources; the reading
  stays Code's, and call 4 keeps the render's stderr whole and descriptive, whatever it holds. 36: the request,
  sent after this check, says "four counts" at call 5, gives the procedure (each call once, nothing retried) with
  V1's observation 4's reason, and gives PI-1's raw's placement as the entry does; the coordinating session checks
  it by tool before any grant.
- **Observations:**
  - 1: applied: this raw holds both reports; its head describes both checks and their freezes; the values-check
    line counts two checks with both reports' counts, and `vc_fill.sh` filled the raw's sha256 and line count
    again.
  - 2: no change: `build_vcraw.sh` and `extract_report.sh`, the two the head names, are `cmp`-equal to their copies
    (by tool, after the check); `vc_fill.sh` changed after it (observation 10).
  - 3: applied outside the kit: the stand-in harness writes its stand-in raw only where the kit holds none, so the
    final stand-in runs carry this raw through `fill`, `place` and `gate`'s residue count over the staged diff; and
    before the request the kit's residue pattern (`lib.sh`'s) counted 0 over each file under `kit/src/`, this raw
    among them (`build_vcraw.sh` refuses any residue in it, by a wider pattern). No change to `commit.sh`: every
    path call 8 stages is checked for residue before it: the files under `kit/src/` so, the three fills by `fill`
    (call 6), PI-1's raw by the pattern (count 0, the identifiers row), and the render's three files hold only keys
    and values that `after` asserts one by one (call 5). A stop at call 7 or 8 would leave paths placed (at 8,
    staged); the request says so, and that the window ends there with nothing undone without the coordinating
    session's word.
  - 4: applied: the departures' head says "no blind check has swept the calls for completeness, so this list
    claims none", and V1's observation 2's disposition above says so too.
  - 5: applied: the identifiers row names what each pattern held: the residue pattern over PI-1's raw (`lib.sh`'s);
    the shorter one over the admit's output (the home folder's name and this session's id's head); the sweep's
    `sed` masks (the two sessions' ids, the scratch root, the repository's path and the home folder) and its
    `grep -c` (the user's name and both ids' heads).
  - 6: applied: "the second freeze's numbering" beside `run.sh` lines 233–236, above.
  - 7: applied: V1's dispositions above name the first departure with the seventh as against the brief's rule 4
    (its sentence on folders named `overlay`), and the values-check line names both.
  - 8: no change: the commit message keeps one paragraph to a line, as the earlier commits' messages do, and `gate`
    checks its form (ASCII, no slash, no token, no residue, the base in full, the last line), not its widths. The
    brief's rule (§1.F) was too wide for the message, and V1's item 73, which confirmed it over the three fills,
    missed the message's long lines.
  - 9: applied: V1's dispositions above say that the harness, not the log, printed SCENARIO PASS.
  - 10: applied: `vc_fill.sh`'s head comment names where its dot-file goes and the `<out>.part` it writes first.
- **Departures:** the check's seven, as its report gives them; the entry's values-check line carries them. None
  of the seven, as the report gives them, names a guard word in any argv; the fifth printed V1's agent id once in
  tool output.
- **After the check, Code's own:** none in the kit beyond the above. The six stand-in scenarios run again on the
  kit with this raw and the filled line before `kit.sha256` is cut; the window's request gives their results.
