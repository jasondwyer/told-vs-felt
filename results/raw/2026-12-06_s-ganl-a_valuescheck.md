# s — G-ANL-s, commit A: the blind values-checks of the entry and its raws (code → design)

*n-build, assembled in scratch by `build_vcraw.sh` (no interpreter but `shasum`). Two blind values-checks ran in
parallel on the drafts as frozen in `cw/a/vc/frozen_v1/`, whose manifest (`frozen_v1.sha256`, `57da04cb…af33`)
names 18 files: commit A's RESULTS.md entry; its three raws (the values-check raw of 2026-12-03 as rebuilt, and
the windows and review raws of 2026-12-06); four of the files the 12-03 raw is built from (its head, its
dispositions, report D and its builder); and the ten tools that build, fill and check them. E1 checked the entry
and the rebuilt values-check raw of 2026-12-03; E2, the two raws of 2026-12-06 and their builders. A third, E3,
ran after Code's dispositions of the first two, on the files as frozen in `cw/a/vc/frozen_v2/`, whose manifest
(`frozen_v2.sha256`, `75c2cd5c…f584`) names 32 files: the first freeze's eighteen as then changed (the entry draft
now under `parts/`), and fourteen more: this raw as then built; its head, its dispositions (in three parts and
joined) and the two reports; the filled entry, the summary that fills it and the commit message; and the three
tools that extract, assemble and fill. E3 checked every change since the first freeze. Each subagent ran with no
interpreter but `shasum` and `jq`, and nothing ran on a model.*

Each report is as returned, byte for byte and unwrapped. Each subagent returned its report as text between two
marker lines; Code wrote each out from the session's transcript with `jq` (`cw/vc/extract_report.sh`), two ways
that agree byte for byte: the hand-back's plain report field, and its message, in which the app indents each line
of the subagent's text by two spaces (taken off with `sed`). Left out: the two marker lines and what lies outside
them. Before the first: the app's opening frame tag and notes, and each subagent's head line (E1's, "E1 report
v1, returned as text; no file written."; E2's and E3's, which restate their count lines); in E3's message, also
the app's sender line. After the last, in the message only: the frame's closing tag, and after E3's also a blank
line and a note of the app's. The app's note before E2's report says the text matched a pattern it treats as an
envelope tag and that it stored each such tag with its `<` as `<\`. The tag is the closing wrapper tag that E2's
item 20 quotes; it reads `<\/agent-message>` in both fields and is kept so. E3's report writes that stored form
itself (its item 61), and no note of the app's precedes it. Code's dispositions follow the reports.

## R1. Report `report_E1_v1`, as returned

# G-ANL-s — commit A: blind values-check E1, the entry and the 12-03 values-check raw (report v1)

**Counts:** 97 items — 78 CONFIRMED, 9 IMPRECISE, 3 FAIL, 7 NOT CHECKABLE; 10 observations.

**Names.** E = `cw/a/vc/frozen_v1/entry_s1.md` (585 lines), cited E:N. V = the values-check raw of 2026-12-03,
`cw/a/vc/frozen_v1/2026-12-03_s-ganl_valuescheck.md` (1,780 lines), cited V:N. b1–b4 = `ganl/b1/` … `ganl/b4/`
`scripts/s_analyze.py`. The extracts = `sweep/main_all.tsv`, `sweep/main_to0753.tsv`, `sweep/sub_since_1201.tsv`.
The blind report = `sweep_blind/report_blind_v1.md`. The 12-03 draft = `ganl/ckit/parts/entry.md` (284 lines) and,
as values-check D read it, `ganl/ckit/vc/frozen_v3/parts/entry.md` (268). The manifest `cw/a/vc/frozen_v1.sha256`:
18 files, each OK by `shasum -a 256 -c` inside the freeze. The four placeholders are skipped. Dates are PI dates.
Unchanged carried text is confirmed as unchanged (A.1), by a line-by-line match against the 12-03 draft.

## A. The entry

1. **Head** (E:1–9): b4 `a3708492…d593`, 4,915 lines, 175 checks; batteries 152, 162, 170, 175; passes 78, 108,
   142, the null mutant first; kit9's run 175 of 175. **CONFIRMED.** `shasum -a 256 | cut`, `wc -l` and
   `EXPECTED_CHECKS` (grep) on b1–b4; each window's battery and MUTATION PASS lines in the two windows raws;
   `cw/msgs/k9_report.sent.txt` (175/175).
2. **The commit in full** (E:10–11): `c06500f7d501a27fd23c3108c837173ccb752501`, the notes on the routing of
   2026-12-06, on `c1617c4`. **CONFIRMED.** `git log --format` (full id, parent, subject).
3. **The window and the parent** (E:11–12): "on which the commit window was granted"; "This commit's parent is
   commit R". **NOT CHECKABLE.** No grant is among `cw/msgs/` or `cw/a/x/`, and commit R is not made yet; the
   12-06 routing's item 6 and the coordinating session's message after kit9's window (`cw/msgs/k9_close.raw.txt`
   line 16) frame the window.
4. **The authority's quotes** (E:14–54). **CONFIRMED.** Each quoted run found by `/usr/bin/grep -F` in its routing
   raw (across the raw's line breaks); `[...]` marks elisions only; sections and items as cited.
5. **The routing raws** (E:15–50): `e76befcb…82e2` at `10eebba`, `6b9098a6…5680` at `c1617c4`, `45951c14…b9b1` at
   `c06500f`; "each committed by the coordinating session". **CONFIRMED.** `shasum | cut`; `git log --format=%h
   -n 1 -- <path>` gives those and `a3d9f73`, `02a9c16`, `aabcb47` for the raws of 11-30 and 12-02, each commit's
   subject opening "The coordinating session's notes".
6. **The message after kit9's window** (E:55–56). **CONFIRMED,** verbatim at `cw/msgs/k9_close.raw.txt` line 16.
7. **The blocks and the seat's raw named in full** (E:57–68): `cf6c90a0…953d` 389 lines, 35,483 bytes;
   `dee6e909…5712` 42, 3,010; `55121d8e…d180` 86, 23,758; each at `10eebba`. **CONFIRMED.** Full sha256s equal
   to `shasum`; `wc -l`; `wc -c` (departure 2); `git log --format=%h -n 1 -- <path>`.
8. **Named in full in commit R's entry** (E:70–71). **CONFIRMED:** the seat's raws of 12-05 and 12-06 and the
   blocks they answer, by full sha256, in `cw/r/vc/frozen_v1/entry_s1.md`.
9. **The file** (E:72–75): full sha256, 4,915 lines, draft b4. **CONFIRMED** (`shasum`, `wc -l`).
10. **Commands and refusals** (E:76–84). **CONFIRMED.** Unchanged; and b4:2501 and :2506 (not-run), :2556–2567
    ("canonical-uncommitted", 2), :2570–2594 ("the code moved", 4), :2621–2635, :4855–4872 (the parser);
    `BOUND_RELS`, the ten as listed, at b4:2531–2533.
11. **The battery** (E:85–90). **CONFIRMED.** `jq -n`: 27×13×5+1 = 1756, 27×11×5+1 = 1486; v0.2's line 72 holds
    the quote; b4:4876 returns 0 or 4; `CODE_FORMS_SHA256` `6b9ef82e…698a` (b4:582, b3:568), b2's `59df45a4…fa58`
    (b2:555).
12. **The artifact names the package** (E:91–92). **CONFIRMED.** Kit4's test artifact holds
    `imports.s_package_sha256` and `valence_core/s/schema.py` with its sha256 (`jq`).
13. **The build, in order** (E:93–111). **CONFIRMED.** Drafts by `shasum | cut`, `wc -l` and `EXPECTED_CHECKS`;
    windows' dates and bases against the requests in `cw/msgs/` and the windows raws; reviews' counts against
    their reports.
14. **The carried note** (E:113–116). **IMPRECISE.** The line match and the 12-03 draft's headings show that E
    also carries, from that draft, the authority's first three quotes (E:14–26, verbatim), the file's commands,
    `BOUND_RELS` and battery (E:76–84 verbatim), the build's first five steps, draft b2 (E:143–147 verbatim), the
    check after window 2 (E:223–230 verbatim), the 12-03 raws' descriptions, the values-checks and the departures
    (r1's, r2's and values-checks B–D's items verbatim in the draft as it stands, A's in part). E12 (V:1776–1777)
    names "the values-checks and the departures" among them. Proposed: "The paragraphs on the authority's first
    three quotes, the file (its commands, `BOUND_RELS` and battery), the build's first five steps, battery windows
    1 and 2, reviews r1 and r2, draft b2, window 2's mutation pass and the check after it, the 12-03 raws, the
    first nine declared items, the values-checks and the departures were drafted for this entry on 2026-12-03,
    before the seat's answers, and checked then by values-checks A–D (the 12-03 values-check raw, below); they
    are carried with the changes values-check E read."
15. **Battery window 1** (E:117–126). **CONFIRMED:** unchanged; kit1's files, both raws (154 and 155 lines) and
    the artifact (223) re-hashed and counted as stated.
16. **The interpreter's route** (E:127–130, new). **CONFIRMED.** All four kits' `steps.sh` reach the venv by a
    builtin `cd` through a glob in a subshell and run `nice -n 19 ./… -I -B` with `TMPDIR` the kit's; kit2–kit4's
    harnesses start each mutant's child `-I -B` with `TMPDIR` `runs/<id>/tmp`; neither windows raw records either
    version (grep).
17. **Review r1** (E:131–142). **CONFIRMED:** unchanged but E:132's "the pre-build" for the draft's "block v3",
    the same block (`2026-12-02_s-ganl_code-to-design_prebuild.md`) under its present name.
18. **Draft b2** (E:143–147). **CONFIRMED:** unchanged.
19. **Review r2** (E:148–155). **CONFIRMED:** unchanged.
20. **Battery window 2** (E:156–172). **CONFIRMED:** unchanged.
21. **Window 2's mutation pass** (E:173–206, 213–222). **CONFIRMED:** unchanged but its heading (the draft's "The
    mutation pass").
22. **The whole-text expects** (E:207–212, changed after D's freeze on D's FAIL): 40 mutants; lists 12, values 17,
    nothing 11. **CONFIRMED.** `jq` over kit2's list and record; `jq -n` 12 + 17 + 11 = 40.
23. **After window 2** (E:223–230). **CONFIRMED:** unchanged.
24. **Draft b3** (E:231–244). **CONFIRMED.** `dd0aa401…7b5c`, 4,707 lines; 170 checks and 158 ids (b2: 162 and
    148); the 12-05 routing's items 5 and 6.
25. **Review r3** (E:245–261). **CONFIRMED** against the 12-06 review raw §1 and `ganl/review3/review_r3.md`.
26. **Window 3's kit** (E:262–268): each file named by sha256 before the grant; the merge. **CONFIRMED:** each of
    kit3's five files appears once, by full sha256, in `cw/msgs/w3_request.sent.txt`; the merge by `jq`.
27. **Window 3's steps** (E:269–277). **CONFIRMED** (the 12-06 windows raw).
28. **Window 3's kills** (E:278–284): 67 and 41; first in 105; second in m13, m24, m71; the group raises.
    **CONFIRMED** (`jq` over kit3's record and list, with the kill-reading rule of window 3's report).
29. **Draft b4** (E:285–299). **CONFIRMED.**
30. **Review r4** (E:300–316). **CONFIRMED** (as reviewed: `99109651…2c7f`, 4,909 lines; list `bb7ab289…ddd1`;
    after: 143 entries, `a1369ad2…8b14`).
31. **Window 4's kit and steps** (E:317–330). **CONFIRMED** (the 12-06 windows raw; `shasum | cut`, `wc -l`).
32. **Window 4's kills** (E:331–339). **IMPRECISE.** The 96/46 split counts by the upper-case cover-id form; six
    of the 46, m12 and j01–j05, lead with the lower-case cover id `inc0:iv`, which is in `_REQ` (b4:4785), and
    each of their kills lists it unreached (the 12-06 windows raw; m12's and j05's records read whole). The rest
    holds: 91 + 5 (m27 6 FAILs, m88 7, j15 7, j16 9, j34 6); 139 first and 3 second; 15 group raises; 92 + 15 +
    1 = 108 (`jq`, `jq -n`). Proposed: "The other 46 lead with a check's own text, found in a killed_by line (m12
    and j01–j05 after the lower-case cover id `inc0:iv`, which each of their kills lists unreached)."
33. **Close** (E:340–353). **CONFIRMED** (the 12-03 seat raw and routing raw; the 12-05 routing's item 1;
    `b6ea27f`, `1641948` by `git log --format`).
34. **The raws' hashes and lines** (E:355–379). **CONFIRMED.** `8233c96d…62c7` 3,465; `93ae69b8…d15b` 3,459;
    `a0457b88…8596` 1,780; `a8e48fef…4c15` 6,388; `d1f69fe8…70a5` 6,255; the 12-03 raws at `ganl/ckit/out/` equal
    by `cmp` to their third-freeze copies; descriptions against each raw's head and sections.
35. **Assembly and masks** (E:380–384, to "header lines"). **CONFIRMED** (the raws' heads; the tools in the
    freeze; the 12-03 windows raw's close of `summary.json`; the review raw's diff headers).
36. **Root words in V** (E:384–385). **FAIL.** `grep -F` counts give eight lines, not four: V:62, 561, 562, 563,
    569, 571, 706 and 860 hold the top folders of local paths, the home folder's shorthand or the call ids'
    prefix; "four" fits only the lines with a root word and its trailing slash, or the prefix (62, 563, 571, 860).
    V:706 also holds a home-relative folder name and V:567 a scratch path cut at its root ("already shortened").
    Proposed: "The values-check raw of 2026-12-03 holds, in eight lines (62, 561–563, 569, 571, 706 and 860), the
    bare root words its checks name (the top folders of local paths, the home folder's shorthand and the call
    ids' prefix), and two shortened forms, a home-relative folder name (line 706) and a scratch path cut at its
    root (line 567); no full path."
37. **Guard words in the raws** (E:385–387). **CONFIRMED.** Bracketed counts: the 12-03 review raw, two lines (2054
    and 2126, as described); the two 12-06 raws, 0.
38. **Declared, for the seat** (E:388–413). **CONFIRMED:** unchanged but A9's item (E:406–409), whose new
    reference holds (`arm_status` at b4:307–309, and in b2); b4:4876 (exit 4) re-read.
39. **n's analyzer lines** (E:389, 391). **CONFIRMED** as unchanged carried text (A.1); not re-derived, the file
    being outside §2's sources.
40. **The basis string** (E:414–423). **CONFIRMED.** b4:2538–2539, the same string in b1–b4 (grep -F); the
    docstring b4:7–11; the artifact check b4:4096–4097 tests the key only; the seat's raws as cited (12-03 §2.4,
    12-06 item 4).
41. **The values-checks** (E:424–438). **CONFIRMED.** A 151 (140, 6, 2, 3; 14), B 85 (70, 6, 0, 9; 12), C 78 (70,
    4, 1, 3; 9), D 48 (42, 3, 2, 1; 7), each against its report's head in V; 14 + 12 = 26 observations (`jq -n`);
    the dispositions as V holds them.
42. **The departures' heading** (E:439–442). **IMPRECISE.** (a) "from the pre-build" does not cover rows the list
    carries from before it: N1–N3, N7's two and N8's and N10's first (PI 11-30 to 12-02), which E:549–551 says
    complete three earlier entries; (b) the sweep's span starts on a UTC date (2026-12-01) while its rows use PI
    dates, N3's 11-30 rows inside it. The closing pointers hold (the C-1 block's §6; kit9's report §4,
    `cw/msgs/k9_report.sent.txt` line 217; commit R's draft line 221). Proposed: "(Code's and its subagents',
    from the pre-build to the C-1 block, with the earlier rows that complete three committed entries' accounts,
    below; those Code knows of. Code's sweep of its own record from the evening of PI date 2026-11-30 to the
    early morning of PI date 2026-12-05 had one blind check, below; the rest of the stretch had none, so this
    list claims no completeness. Code's since are in the C-1 block's §6, kit9's report and commit R's entry.)"
43. **Declared before, and classed** (E:443–450). **CONFIRMED.** The pre-build's §5 (its lines 312–326) and the
    12-03 seat raw's item 9, with its line 63 on `--stat`; the 12-05 seat raw's item 9;
    `ganl/ckit/msgs/placement_answer.txt` line 1 ("Keep it placed"); the 12-06 seat raw's item 7 and §6.
44. **r1's and r2's** (E:451–455). **CONFIRMED:** unchanged; `ganl/review1/review_r1.md` line 482;
    `ganl/review2/review_r2.md` lines 255–263.
45. **r3's six** (E:456–461, to "§1.8)"). **CONFIRMED** against the 12-06 review raw §1.4 and §1.8.
46. **"named the six"** (E:461–462). **IMPRECISE.** `cw/msgs/w3_request.sent.txt` lines 26–27 count "6 departures
    of its own" and name the report and dispositions that list them (by sha256 at lines 146–147). Proposed:
    "Window 3's request counted the six for the coordinating session and named, by sha256, the report and the
    dispositions that list them; no block has carried them to the seat."
47. **Values-checks A–D's own** (E:463–482). **CONFIRMED** against each report's departures
    (`ganl/ckit/vc/report_A_v1.md` … `report_C_v1.md`, `vc12-03/report_D_v1.md`).
48. **The `stat` departure** (E:484–492, but item 49's counts). **CONFIRMED.** J line 126901 (the message
    beginning "Scratch sources touched today": the loop, both sides, the 474 files, no interpreter, nothing
    written, the touch's counted list); J line 126945's `.content` holds the quote; J line 127222.
49. **The 20 marker-named and 75 unit-named paths** (E:487–488). **NOT CHECKABLE:** they sit in overlay folders
    barred to me. J line 126901 gives both; the blind report line 391 gives four guard-named files per overlay,
    which over the five overlays E:501 names is 20.
50. **The second sweep's counts** (E:493–509, but items 51, 52 and 55). **CONFIRMED.** J line 127222 (380
    commands); in the extracts and the blind report, 17 calls holding 20 long listings (14 calls on PI 12-03, 3 on
    12-04), the folders as listed; the `--stat` calls; 8 calls holding 15 `find`s, 1+1+1+1+2+2+5+2 (`jq -n`);
    block v3's §7 (its lines 351–382) names `git show` on `1641948` without `--stat` and lists its finds unmarked.
51. **The data folder's listing among "rows not declared before"** (E:494, 497–499). **IMPRECISE.** That row is
    the PI-1 request's long listing: RESULTS.md 251–252 records that n-build's window request declared "two
    `cd`s through a glob over the checkpoint family's data folder in its own shell, with `ls -la` there", and
    E:448–450 says the seat has classed it. Proposed for E:497–499: "and 3 on 2026-12-04 (the transcript's size;
    sizes and names at the top level of the checkpoint family's data folder, which holds no ckpt or reports
    folder, so raw (G) §1 item 2's form only: the PI-1 request's listing, declared in that request and classed
    since, above; sizes and names in `pi1chk/`)."
52. **The 12-03 mtime read reached no named path** (E:500–502). **NOT CHECKABLE:** it turns on the overlays'
    contents and their order, barred to me (the blind report marks the row uncertain); "three of `ganl/`'s five
    overlays pruned" agrees with the blind report line 343.
53. **The blind check** (E:510–513, but its span). **CONFIRMED.** One subagent; its brief `e4078d70…77bc` (153
    lines) bars writes and interpreters (its lines 5 and 9); 3,739 calls, 1,837 Bash, 1,407 subagent Bash (the
    blind report §0; `sweep/compare_blind_v1.md` lines 7–8); its report `0453ea01…fd5a`, 593 lines, 0 guard
    words, 0 home paths, 0 unit-name hits (bracketed counts).
54. **The blind check's span** (E:511). **FAIL** (form, §1.C: no clock time): it gives two UTC timestamps with
    clock times. Proposed: "the tool inputs from the evening of PI date 2026-11-30 to the early morning of PI date
    2026-12-05 (3,739 main tool calls, …".
55. **The second sweep's span** (E:493). **IMPRECISE:** "from 2026-12-04" is a UTC date; its rows include 14
    calls E:495 dates PI 2026-12-03. Proposed: "Code's sweep of its own record from the evening of PI date
    2026-12-03 to the touch".
56. **The classifier's faults and the fixed pass** (E:513–516). **CONFIRMED.** `sweep/compare_blind_v1.md`
    (a)–(c); for N5's rows, `sweep/hits.tsv` against `sweep/hits2.tsv`: three classed in form and one with no row,
    each unpruned now; the departure-class rows of `hits2.tsv` whose ids the blind report lacks, 44, each read:
    pattern, echo or quoted text, no invocation.
57. **"Rows declared before"** (E:517–518). **IMPRECISE.** The rows left out as declared also come from the
    BUILD's values-check raw (`results/raw/2026-12-02_s-build-commit_valuescheck.md` line 729, one `find`: the
    blind report line 268, which N5 omits), the v0.2 values-check raw
    (`results/raw/2026-11-30_s-v0_2-commit_valuescheck.md` lines 242 and 255: its checker's three `--numstat`
    calls, which N3 omits) and the PI-1 request (RESULTS.md 251–252: two `cd`s through a glob, the blind report
    lines 367–368); `sweep/compare_blind_v1.md` lines 19–22 lists all three as declared. Proposed: "(rows declared
    before, above and in block v4's §6, the BUILD entry's (5)–(7) and its values-check raw's `find`, the v0.2
    values-check raw's three `--numstat` calls, the PI-1 request's two `cd`s and the pre-build's §5, are not
    repeated)".
58. **N1** (E:519–520). **CONFIRMED** (one call, PI 12-01: a `sed -n` range of `valence_core/n/ids.py` piped to
    `/usr/bin/grep -n -E`, its pattern holding an upper-case constant's name with a guard word; the blind report
    line 252).
59. **N2** (E:521). **CONFIRMED** (two calls, PI 12-02, before `f4cb744` by commit time).
60. **N3** (E:522–525). **CONFIRMED.** Seven calls (six on RESULTS.md, one on `.gitignore`); by commit times five
    before `26243fb` (two PI 11-30, three PI 12-01) and two before `d561d42`; RESULTS.md's v0.2 entry holds no
    "numstat"; the G-POOL entry (RESULTS.md 1120) and raw (G) §1 item 9 as quoted.
61. **N4** (E:526–527). **CONFIRMED** (13 calls holding 19 commands; one subagent call, PI 12-03, three folders).
62. **N5** (E:528–530). **FAIL.** Of the 14 calls (the blind report lines 284 and 299–318), five sat beside a
    pruned `find` (299, 300, 311) or pruned only the overlays (315, 318); nine had no prune at all (284, 308–310,
    312–314, 316, 317), each read in the extracts. Two calls, not one, counted ckpt and reports folders by name
    (316 over the whole scratch, 318 over `ganl/`). Three used `-newermt` (316–318) and two pruned the overlays by
    path only (315, 318), as stated. Proposed: "N5 (12-02 one call, 12-03 thirteen): unpruned `find`s in scratch,
    printing names or counts only, 14 calls; five sat beside a pruned `find` or pruned only the overlays (four of
    them rows Code's first pass missed), nine had no prune; two counted ckpt and reports folders by name in
    scratch, three used `-newermt` time tests, two pruned the overlays by path only (one call did all three)."
63. **N6** (E:531–532). **CONFIRMED.** `git ls-tree -r --name-only aabcb47 -- results/raw`, names holding
    "valuescheck": 259; bracketed counts 8 marker-named and 13 unit-named, none both; `jq -n` 16 and 26.
64. **N7** (E:533–536). **CONFIRMED.** Calls and PI dates in the extracts; `git show --name-only --format=`: no
    ckpt or reports path in `d561d42`, `83a50a0`, `aabcb47`, `f4cb744`, `10eebba` or `1641948`; raw (G) §1 item
    9 as quoted.
65. **N8** (E:537–538). **CONFIRMED** as far as it goes (`sweep/findings_code.md` lines 48–49: PI 12-02 two, 12-03
    one); see observation 6.
66. **N9** (E:539–540). **CONFIRMED** (two calls, PI 12-03; raw (G) §1 item 3).
67. **N10's calls** (E:541–548, but item 68's count). **CONFIRMED.** The blind report's nine (its lines 556–559):
    by PI date 12-01 one, 12-02 three, 12-03 three, 12-04 two; two with `':!data/**'`, two filtered to the s
    files, one `-l`; the survey's in block v4's §6 item 1; review r1's at `ganl/review1/review_r1.md` line 458;
    `sweep/findings_code.md` line 53; block v3 holds no `git grep`.
68. **N10's zero count** (E:544). **NOT CHECKABLE:** it rests on tool outputs outside §1.E; see observation 7.
69. **Completes three entries** (E:549–551). **CONFIRMED** by the rows' PI dates against `26243fb`, `d561d42` and
    `f4cb744`'s commit times.
70. **Uncertain rows** (E:552–558). **CONFIRMED.** 70 + 3 = 73 (the blind report §2; `jq -n`); the `ls-files` row
    falls in G-POOL's period and that entry does not list it; the false positive's call opens with a `cd` into the
    scratch build folder, where `sweep/filetools.tsv` shows two files under `scripts/`.
71. **Noted counts** (E:559–560). **IMPRECISE.** The blind report line 566 names seven calls by four subagents; in
    the extracts one holds two `[ -s file ]` tests, so eight tests. Line 565's two `-mtime` rows are two calls
    holding seven `find`s, all pruned, four with `-mtime` (three and one). Proposed: "seven calls holding eight
    `[ -s file ]` tests on scratch files by four subagents; two calls holding four pruned `find`s that count
    scratch files by `-mtime` age (12-03); …".
72. **Five kit-raw reads after completion** (E:560–561). **NOT CHECKABLE:** the completion notices' times are in J
    outside §1.E; the count, five, matches `sweep/compare_blind_v1.md`.
73. **Sixteen commands with the interpreter's name** (E:561–562). **CONFIRMED:** the blind report §3 lists 16;
    each read in the extracts: pattern, echo, stand-in or path text, none invoking it.
74. **The blind check's own** (E:563–576). **CONFIRMED** (the blind report §4, eleven items, and §3 item 8(a)).
75. **Code's unit-name grep** (E:577–578). **CONFIRMED.** The slip window's Bash inputs (J, §1.E, masked) hold one
    `/usr/bin/grep -c` with the plain unit name over `sweep_blind/brief_v1.md`; that brief has 0 such lines
    (bracketed count) and the sha256 E states.
76. **Code's reads for the comparison** (E:578–579). **IMPRECISE.** In the same inputs: `jq` over its transcript
    and three subagents' (the blind check's, saving its report, and two for N10's counts); two reads of subagent
    descriptions (one, then six); task-notification times and statuses; the last lines of a past tool output (a
    listing); one names-only `ls … | head`. Proposed: "For the comparison Code read its transcript and three
    subagents' by `jq` (the blind check's, keeping its report, and two for N10's counts) and seven subagents'
    descriptions, printing counts, commands, descriptions, task-notification times and statuses, the tail of one
    past tool output (a listing) and one names-only listing."
77. **Committed by path** (E:580): the analyzer, the six raws and this entry. **CONFIRMED** (the six at E:355–379).
78. **The commit-time count; "Nothing ran on a model, the pod or the volume"** (E:580–581). **NOT CHECKABLE**
    (commit-time and process facts).
79. **Next** (E:582–584). **CONFIRMED** (the 12-05 routing's item 1 and the 12-05 seat raw's Q-5a (a); b4's
    `ganl` writes `data/s/gates/G-ANL-s.json`).
80. **Unfinished text** (E whole). **CONFIRMED:** only the four placeholders (E:378, 379, 438, 483); no other `[[`,
    TODO, TBD or XXX.
81. **Against commit R's draft** (A.3; E:12, 70–71, 264, 318–319, 372, 442, 582–584). **CONFIRMED.** E's
    inconsistencies with itself are items 42 and 51 and observations 1 and 5.

## B. The values-check raw of 2026-12-03 (V)

82. **Structure** (B.1). **CONFIRMED.** `sed -n` ranges of V equal by `cmp` to `vc12-03/head.md` (22 lines), the
    four reports (`ganl/ckit/vc/report_A_v1.md` … `report_C_v1.md`, `vc12-03/report_D_v1.md`), each after its
    title line ("## R1. Report `report_A_v1`, as returned", R2–R4 likewise) and a blank line, one blank line
    between reports, then a blank line and `vc12-03/dispositions.md` (192 lines); nothing else.
83. **Report D as extracted** (B.2). **CONFIRMED.** J line 118219: the lines strictly between the markers, from
    `.origin.handbackReportText` and from `.message.content` (two leading spaces removed), each equal by `cmp` to
    `vc12-03/report_D_v1.md`.
84. **The head's changes since D's freeze** (B.3, `diff -U0` against `ganl/ckit/vc/frozen_v3/vc/head.md`).
    **CONFIRMED,** every hunk.
85. **The head's first paragraph** (B.3). **CONFIRMED** against the freezes and `ganl/ckit/vc/checked_v1.sha256` …
    `checked_v3.sha256`.
86. **The dispositions' changes since D's freeze** (B.3). **CONFIRMED,** every hunk: each disposition of report D
    against D's finding of that number; each "applied" found in the 12-03 draft as it stands or in E.
87. **E8** (V:1753–1756). **CONFIRMED:** the third freeze's entry line 251 and dispositions lines 25, 123 and 131
    said ruling; the present texts say answer; `ganl/ckit/msgs/wording_answer.txt`.
88. **E9 and E10** (V:1757–1761). **CONFIRMED** (E:478–482; the dispositions' opening).
89. **E11's quote and changes** (V:1762–1770). **CONFIRMED:** `ganl/ckit/msgs/placement_answer.txt` (11 lines),
    line 1, "Keep it placed", as E:446 quotes it.
90. **E11's extraction** ("taken out of the session's transcript with `jq` and `awk`, and equal by `cmp` …").
    **NOT CHECKABLE:** that record is outside §1.E.
91. **E12** (V:1774–1780). **CONFIRMED,** but for the carried list (item 14).
92. **`vc12-03/build_vcraw.sh`** (B.4, read, not run). **CONFIRMED:** it writes the head, each report under its
    title line, then the dispositions; asserts each part whole by `cmp`; refuses placeholders and lines over 118
    in the head and dispositions, residual path or id words in every part, and a missing final newline: B.1's
    structure.
93. **Placeholders quoted in V** (V:73; 997–1002, 1234, 1424). **CONFIRMED:** TODO/TBD/XXX and `[[FILL-…]]`
    inside reports A, C and D as returned: quotations, not unfinished text.

## C. Form

94. **E's widths.** **CONFIRMED:** two lines over 118, E:37 (130) and E:66 (208), each a link line (see
    observation 9); E:28 is 118. Counted with `LC_ALL=C awk` and the continuation-byte `gsub`.
95. **E's tabs and hashes.** **CONFIRMED:** 0 tabs; 65 hashes as first-8…last-4, four full sha256s, one full
    commit id; other commit ids 7 characters.
96. **E's paths, names and ids.** **CONFIRMED:** 0 absolute local paths, user or session names or ids, agent, task
    or call ids and emails (bracketed and plain counts); clock times only at E:511 (item 54).
97. **V's head and dispositions.** **CONFIRMED:** 22 and 192 lines, 0 over 118, 0 tabs, no hex run of 9 or more,
    0 paths, ids, emails or clock times.

## Observations

1. **m106** (E:283–284 against E:337): window 3's paragraph lists eight kills a group raise follows and makes
   m106's raise "part of its expect"; window 4's counts "window 3's nine". Both hold; a clause at E:337 (m106's
   in its expect) would save a recount.
2. **N7's disposition:** `ganl/review3/dispositions_r3.md` line 54 and window 3's request (lines 87–88) leave N7
   "Noted; no check added", while E:253–256 lists N7 for the seat, as block v3 carried it. A line on when it
   went to the seat would match the review raw to the entry.
3. **Window 4's stop** (E:329–330): the guard loop's bound is 8,940 s from its own start, 149 minutes (the 12-06
   windows raw line 1814; `cw/msgs/w4_report.sent.txt` line 37, "the 150-min stop at 8,940 s"); "150-minute" is
   the grant's name for it.
4. **Shortened scratch forms** in two raws E names: the 12-03 windows raw line 1888 and the 12-06 windows raw line
   2065 (a `pgrep` pattern) hold the scratch path cut at its root. Not full paths; E2's to read against E:380–383.
5. **One folder, two names:** E:449 "cache folder" (the seat's word, 12-06 raw §6 (i), which adds "outside the
   repository") and E:497–498 "data folder" (RESULTS.md 251–252). The command in the extracts reached it through
   the repository's `data/`. For the seat, if "outside the repository" carried its classing.
6. **N8's completeness:** the blind report's C5 list has ten in-rule recursive greps over named files or folders;
   N8 names three. At least three more over named scratch folders fall in the stretch: a subagent's (PI 12-02,
   the BUILD's period) and two of Code's (PI 12-03, in the second sweep's span). "Listed for completeness"
   overstates.
7. **N10's count and raw (G) 7(b):** Code's count (its 12-05 inputs) matched output lines holding the unit's name
   only; three `results/raw/` names hold Q-F3's lower-case `qf3` without it. E:544 says "Q-F3's stage name", 7(b)
   "the unit's stage names": say which names the count covered.
8. **Code's 12-05 inputs, further:** two commands held the interpreter's name as pattern and echo text, and one
   defined a function, never called, that would have written outside the session's scratch. E:577–579 lists
   neither.
9. **E:37** holds its link between "(" and ")," (130 characters); E:28's same form fits at 118. If a link line
   must hold the link alone, E:37 needs E:66's form.
10. **Window 4's kit naming:** windows 2's and 3's paragraphs say their kits' files were named by sha256 before the
    grant; window 4's does not, and `cw/msgs/w4_request.sent.txt` holds none of kit4's sha256s. A clause saying
    how kit4 was named (or that it was not) would close the parallel.

## Commands, by kind

- Read tool on the brief, E, V, the freeze's parts, the scratch sources and the repository files; `sed -n`,
  `cat -n`, `head`, `cut`, `fold`, `tr`, `sort`, `uniq`.
- `shasum -a 256` (with `cut`; `-c` on the manifest), `cmp`, `diff`, `diff -u`, `diff -U0`, `wc -l`, `wc -c`
  (departure 2), `[ -f ]` tests.
- `/usr/bin/grep` (-c, -n, -o, -F, -E, -i); guard words and the unit name only in bracketed patterns.
- `jq` over kit lists and records, J's permitted records (§1.E) and the slip window's Bash inputs; `jq -n` for
  arithmetic.
- `LC_ALL=C awk` (widths, line maps, extracts).
- git, item 1's forms: `log --format` (ids, parents, subjects, commit times), `log --format=%h -n 1 -- <path>`,
  `ls-files`, `ls-tree -r --name-only`, `show --name-only --format=`; see departure 12.
- Name-only `ls` of named scratch folders.
- No interpreter, no script, builder or checker run, no network, no model; nothing written.

## Departures

1. Before the compaction, one grep pattern over kit4's `mutants.py` held the interpreter's name as pattern text.
2. `wc -c` of two scratch test artifacts and of repository raws, to check stated bytes; none under ckpt or
   reports.
3. `diff -U0` (B.3's form) and one `sed` of a diff header printed scratch files' modification times.
4. Name-only `ls` of `S` and `ganl/` showed overlay folders' names; none was opened, listed or globbed.
5. One `awk` wrote to `/dev/stderr`; other redirections only to `/dev/null` and `/dev/stdout`.
6. In tool output only, none of it quoted here: id-bearing names in message files and `cw/a/x/` notices; agent
   ids and record ids in the extracts, J's commands and the blind report; three scratch-root fragments cut
   before the mask could match (one before the compaction, two after), where §1.E asks the slip window's
   commands masked; the project folder's dashed name, which holds part of the user name; UTC times; commit
   times; two `results/raw/` names holding the plain unit name, from a name-only filter with bracketed patterns.
7. To find the permitted J records: `.type` of 13 other candidate lines from `grep -n -F`; for one other
   assistant line, its tool_use name and two starts-with tests.
8. The slip window's selection read `.type` and `.timestamp` of every record in its J line range, more than
   once, and I printed counts of every tool_use name there, beyond the Bash inputs.
9. Reads of two `results/raw/` files named by RESULTS.md entries, not by E or a raw it names: the v0.2
   values-check raw (one grep; its last commit) and the BUILD's values-check raw (one grep); and `git show
   --name-only --format= f4cb744 -- results/raw`.
10. Commands that did not run as meant: one zsh glob with no match; two `awk` syntax errors; nothing ran in them.
11. The memory index loaded into my context at start; I used none of it as evidence.
12. My record from before the compaction lists `git rev-parse` without its form: if it was a bare revision (for a
    commit's full id), it is the form values-checks B and D declared.
13. A.2 directs `jq` over the kits' `runs/summary.json`; §2 lists the kits' `runs/` by name only. I followed A.2;
    the same records are whole in the 12-06 windows raw.

## R2. Report `report_E2_v1`, as returned

# G-ANL-s — commit A: blind values-check E2, the two raws of 2026-12-06 (report v1)

36 items: 26 CONFIRMED, 7 IMPRECISE, 2 FAIL, 1 NOT CHECKABLE. 13 observations. 5 departures.

Checked: W = `cw/a/vc/frozen_v1/2026-12-06_s-ganl_windows.txt` (6,388 lines, `a8e48fef…4c15`) and
V = `cw/a/vc/frozen_v1/2026-12-06_s-ganl_review.md` (6,255 lines, `d1f69fe8…70a5`). Paths are `S`-relative
(`S` = Code's scratch root, `…/s/sbuild`; F = `cw/a/vc/frozen_v1`) or repository-relative; J = the session's
transcript, named by line. Line numbers are W's or V's unless another file is named.

## Items

1. The freeze, `cw/a/vc/frozen_v1.sha256` (18 lines, `57da04cb…af33`). CONFIRMED: `shasum -a 256 -c` from inside
   F, at the start and again at the end: 18 OK both times.

2. W §1's table (lines 45-91). CONFIRMED: 47 rows; each row's sha256 (`shasum -a 256`) and line count (`wc -l`)
   equal the file's, 47 of 47; the two drafts come first, as §1's lead says.

3. W's call blocks (§2, §3): 26 commands or tool inputs and 26 printed outputs. CONFIRMED: each equals its
   record's `input` in `cw/a/x/calls.jsonl` or `out` in `cw/a/x/results.jsonl` after the head's masks (`sed`,
   then `diff`): 52 of 52. Each extract holds 27 records; the one not shown is window 4's kill reading (J line
   133429), as the head declares.

4. W's seven end notices (blocks at lines 256, 529, 810, 1284, 1557, 1826, 1876). CONFIRMED: each equals its file
   in `cw/a/x/notices/` (7 files) after the masks, the tags included as the labels say.

5. W's 34 file blocks (§2-§3 20, §4 6, §5 4, §6 2, §7 2) and its six "empty (0 bytes)" lines. CONFIRMED: each
   block equals its file after the masks (`cmp`, `diff`); the only other change is a closing newline on the two
   `runs/summary.json` (block = file + one newline, `cmp`); the six `_err.txt` files are 0 bytes (`wc -c`).

6. W's eight background-task output blocks (lines 266-276, 539-549, 820-830, 844-849, 1294-1303, 1567-1576,
   1836-1845, 1886-1893) and the head's source "the background tasks' output files, whole" (line 15).
   NOT CHECKABLE: `build_windows.sh` reads them from the session's temporary folder, outside §2's scope, and
   `cw/a/x/` holds no copies (name-only `ls`). Corroborated where in scope: each label's count equals the lines
   shown (6, 6, 6, 2, 5, 5, 5, 3), each block ending with a blank line and the app's line; the content lines of
   bg-1 to bg-3 and bg-5 to bg-7 (a step's last line, exit and elapsed) equal the kits' raw files; their exit
   lines and bg-8's agree with the seven end notices ("completed", "exit code 0"); bg-8's text is printed again
   by window 4's last call (lines 2120-2123); bg-4's "[killed]" agrees with the TaskStop result. Window 3's
   "steps.sh exit 0" lines have no second witness.

7. W's masks. CONFIRMED: `build_windows.sh`'s `sed` chain applies the head's list and no other mask; each mask
   stands only where its class does; `<cut-path>` only in the two INVOCATION lines (299, 1343); `<bg-1>` to
   `<bg-8>` follow the tasks' start order (`cw/a/x/bg_ids.txt` against the J lines of their launches).

8. W's labels and leads. CONFIRMED: each file label's line count is the file's `wc -l` (§1's method; item 12 on
   the two summaries); the §4-§7 labels' sha256s are §1's; §7's labels name `ganlout 1` (window 3) and
   `ganlout 3` (window 4) as the reports do; §6's lead holds (`jq`: `killed_by` at most 5 names in both
   summaries; `n_fail` at least its length in all 109 and 143 entries, above 5 in 3 and 11); the "After the
   window" checks name kit7's and kit8's paths, as lines 1014 and 2058 say.

9. W's first paragraph (lines 3-9), but for item 10's clause. CONFIRMED against commit R's windows raw
   (`cw/r/vc/frozen_v1/2026-12-06_s-r_windows.txt`, 8,545 lines, `434acb98…8419`): its §2 "Window 3 (kit7; PI
   date 2026-12-03, granted on `10eebba`)" and §3 "Window 4 (kit8; PI date 2026-12-06, granted on `c1617c4`)"
   hold kit7's and kit8's steps 1-5 and each window's request, grant and report; its §4, kit9's window, has b4's
   battery as step 5; battery windows 1 and 2 are in the 12-03 windows raw (`ganl/ckit/out/`, 3,465 lines).

10. W lines 5-7: "each window's request, grant and report and the coordinating session's message after it, are
    whole in commit R's windows raw". IMPRECISE: R's raw holds window 3's close check (its line 1159 on) but says
    at its lines 2441-2442 that no close-check message came for window 4 (it cites the PI's routing, item 5,
    instead). Proposed: "those steps, and each window's request, grant and report, with window 3's close check
    (none came for window 4; that raw says why), are whole in commit R's windows raw, ..."

11. W's Sources (lines 11-16), but for the background outputs (item 6). CONFIRMED: the builder takes the
    transcript's text through the `jq` extracts, by each call's id, and the kits' files whole; neither builder
    runs an interpreter.

12. W lines 24-25: "A copied file that lacks a final newline is closed with one to end its fence and is named
    where it is shown." FAIL: two copied files lack one, `ganl/kit3/runs/summary.json` and
    `ganl/kit4/runs/summary.json` (`wc -l` 1,380 and 1,818; `awk` 1,381 and 1,819 lines), and neither is named
    so: W's only "newline" is line 24 (`grep -n -i`), and their labels (lines 2668-2669, 4055-4056) say 1380 and
    1818 lines above blocks of 1,381 and 1,819. `build_windows.sh` reports such a file on standard error only.
    Proposed, as §6's lead (line 2666): "Each `runs/summary.json` whole (`killed_by` holds at most five names;
    `n_fail` is the full count). Neither file ends with a newline (`wc -l` 1,380 and 1,818); each is closed with
    one to end its fence, so its block shows 1,381 and 1,819 lines." (Or strike "and is named where it is
    shown" from the head.)

13. W lines 28-29: "(the drafting of other files and the reading of documents, each declared by class in its
    window's report)". IMPRECISE: window 4's are declared by class in the C-1 block's §6 (its bullet "Code, in
    the window: ..."), to which `ganl/report_w4.md` (154 lines, `3a0ce057…f16c`) points; window 3's report
    (`ganl/report_w3.md`, 118 lines, `b5892358…6aaf`, verbatim in R's raw) declares no such calls (its sections:
    STEPS, two SHA256 lists, the two mutation passes, a note, NOT DONE; it names the steps, the two stop timers
    and the checks after, nothing else). Whether window 3 had any is not checkable under §1.D. Proposed: "(the
    drafting of other files and the reading of documents: window 4's declared by class in the C-1 block's §6, to
    which its report points; window 3's report declares none)".

14. W's "Not shown", the rest (lines 29-33). CONFIRMED: window 3's report reads kit3's kills ("KIT3'S MUTATION
    PASS"); window 4's kill reading is one call (`cw/a/x/calls.jsonl`, J line 133429, after the guard loop and
    the counts' read) whose command includes `shasum -a 256` of the four step-10 raws and `runs/summary.json`;
    §1's twelve kit4 raw rows equal `report_w4.md`'s K4 list (`diff`: same); its readings are the report's and
    the C-1 block's §5; §6 holds both summaries whole, and V §3 both lists.

15. W's Contents (lines 35-37) and "Nothing here is of record" (line 9). CONFIRMED: §1-§7 are as listed
    (`grep '^## '`); the only artifacts are §7's two `--out` test artifacts, "never of record" in their own lines.

16. W lines 94-95: "each window's last call below lists what changed there while it was open." IMPRECISE:
    window 3's last call (line 1072) lists both TMPDIRs since step 1's marker; window 4's (line 2092) lists
    kit8's since step 1 but kit4's only since step 6's (`overlay4_3`), so a change in kit4's `tmp/` during steps
    1-5 would not show; and each runs after its window (lines 1014, 2058), so it lists what changed up to it.
    Proposed: "each window's last call below (after the window) lists the entries newer than a step's marker:
    window 3's two folders since step 1; window 4's kit8 since step 1 and kit4 since step 6."

17. W line 2092, the label "the TMPDIR entries since step 1". IMPRECISE: its command lists kit4's `tmp/` newer
    than step 6's marker (`find . -newer "$S/ganl/overlay4_3"`, echoed "(step 6)"). Proposed: "**The step facts
    for the report, the TMPDIR entries since step 1 (kit8) and step 6 (kit4), and the guard loop's output.**"

18. V's two briefs (§1.1, §2.1). CONFIRMED: each equals `cw/a/rv/r3_brief.txt` or `r4_brief.txt` (36 and 40
    lines) after the masks; each file equals the prompt of J's Agent call, found by the brief's first line.

19. V's two hand-backs (§1.2, 39 lines; §2.2, 29 lines). CONFIRMED: each equals `cw/a/rv/r3_handback.txt` or
    `r4_handback.txt` (41 and 31 lines) without its tag lines, after the masks; each file equals, by `cmp`, the
    part of J's hand-back record's `.message.content` from the opening tag to the closing one (J lines 123762,
    131794).

20. V lines 10-11: "returned a hand-back message, shown as the transcript holds it without its two wrapper lines
    (which name the subagent)". IMPRECISE: J's `.message.content` holds 44 and 34 lines, three of them outside
    the tags (a lead line before; a blank line and an app note after), which V drops too; and only the opening
    tag names the subagent (the closing one is `<\/agent-message>`). Proposed: "returned a hand-back message,
    shown as the text between the two wrapper tags of the transcript's record (the opening tag names the
    subagent; the record also holds a lead line before the tags and a blank line and an app note after them)."

21. V's two end notices (§1.3, §2.3, 9 lines each). CONFIRMED: each equals its `cw/a/rv/` file (11 lines)
    without the tag lines, after the masks; each file equals J's task-notification text.

22. V's 25 file blocks and the as-reviewed table (lines 4231-4238). CONFIRMED: each block equals its file after
    the masks; the two diffs' header lines lose only the tab, date and time; r4's report line 98 changes by
    `expand` alone; a newline is added only where a file lacks one. The table's six sha256s are
    `review4/as_reviewed/`'s (6 of 6); `review4/r4_kit4.diff` reproduces from `as_reviewed/` to `kit4/src/`
    (`diff`, then `cmp`: equal); `as_reviewed/mutants.json` is window 4's `jq` merge over kit3's list and
    `as_reviewed/`'s two `src` files (`cmp`: equal).

23. V's patch chain (lines 721-724, 3255-3258; §1.9, §2.9). CONFIRMED by `patch -s -o -` to standard output and
    `cmp`: b2 (`0990e3e8…728e`) + `review3/diff_b2_b3_v2.txt` = `cw/a/r3x/b3_as_read.py` (`0d6c3038…a7f5`,
    4,706 lines); + `review3/m1_b3.diff` = `ganl/b3` (`dd0aa401…7b5c`, 4,707); b3 + `review4/diff_b3_b4.txt` =
    `review4/as_reviewed/s_analyze.py` (`99109651…2c7f`, 4,909); + `review4/r4_b4.diff` = `ganl/b4`
    (`a3708492…d593`, 4,915). The `+++` lines name `ganl/b3/…` and `ganl/b4/…`, as V says.

24. V §1.10 and `cw/a/r3x/`. CONFIRMED: V's `rebuild.sh` equals `F/tools/rebuild.sh` and `cw/a/r3x/rebuild.sh`
    (39 lines, `a3e4e9ae…1ddb`; read, not run); the rebuilt files' sha256s are r3's table rows
    (`ganl/review3/review_r3.md`): `b3_as_read.py` row 18, `plan_as_read.md` (`7246483c…1f1e`) row 21,
    `list_as_read.json` (`811fa987…e624`) row 22, `delta_as_read.json` (`6b8708f7…0bb2`) row 23,
    `chk_as_read.txt` (`282ecab5…6fdb`) row 25; the four `d_*.diff` reproduce by `diff -u --label` (`cmp`);
    `list_as_read.json` is kit2's list merged with `delta_as_read.json` by `rebuild.sh`'s program (normalized
    `cmp`); `edits.jsonl` (11 lines, `3a38c3fb…8093`) equals the `input` of J's Edit calls by id, 11 of 11;
    `kit3/tmp/chk_list_on_b3.txt` now equals `check_mutants.txt` (`03256e44…481f`), "rewritten by the re-merge".

25. V lines 592-596: "Four of the files r3 read changed after its dispositions and were not kept as it read them
    ... (its report, lines 16-29)". IMPRECISE: r3 also read b3 (its row 18), which changed too (M1: `ganl/b3` is
    4,707 lines, `dd0aa401…7b5c`, not 4,706, `0d6c3038…a7f5`); the last sentence treats it apart, but the count
    is five. r3's table is lines 16-36 (header 16, rows 18-36); the four files are rows 21, 22, 23 and 25.
    Proposed: "Besides the draft (b3, changed by M1: §1.9), four of the files r3 read changed after its
    dispositions and were not kept as it read them: ... each rebuilt file's sha256 is the one in r3's own table
    (its report, lines 16-36: rows 21, 22, 23 and 25; b3 before M1 is row 18)."

26. V lines 2785-2786, the lead to `edits.jsonl`. IMPRECISE: its records hold six keys, `t`, `id`, `file`,
    `old`, `new` and `all` (`jq keys`, 11 of 11): `all` (the replace-all flag, false in all 11) goes unnamed,
    `t` is the J line, and `file` is not as J holds it: J's `file_path` is the full path (masked,
    `<scratch>/s/sbuild/ganl/kit3/mutants_b3_delta.json` and `<scratch>/s/sbuild/ganl/plan_r_b3.md`), the
    extract's `kit3/mutants_b3_delta.json` and `ganl/plan_r_b3.md`; the sentence also lacks its closing colon.
    Proposed: "The edits made after r3's launch to the account and the delta, extracted by `jq` from the
    transcript: each Edit call's J line (`t`), id, file (its path shortened, under `ganl/` for the delta and
    under `sbuild/` for the account), `old` and `new` text as the transcript holds them, and `all`, its
    replace-all flag:"

27. V §1.9's labels (lines 2549-2741). CONFIRMED against `review3/dispositions_r3.md` (79 lines,
    `d539d686…0924`): M1 in b3; N7 in the account (`d_plan.diff`: "320 units" to "160 units, the cap after C");
    M2 (m100's edit), M3 (m106's expect) and N1 (eight expects) in the delta and the list (ten entries changed
    in `d_list.diff`); the checker's output: see observation 12.

28. V §3's lead (lines 4242-4245), but for item 29. CONFIRMED: kit3's list (109 entries) is kit2's merged with
    `mutants_b3_delta.json` by `rebuild.sh`'s program (`jq -s`, normalized `cmp`: equal); the 12-03 review raw
    (`ganl/ckit/out/`, 3,459 lines) holds kit2's list whole (its lines 2649-3203, `cmp`).

29. V lines 4243-4245: "kit4's is kit3's merged by the same `jq` with its two `src/` files (window 3's and
    window 4's requests, whole in commit R's windows raw)". FAIL: kit3's program (`rebuild.sh` line 23,
    `.[0] as $b | .[1] as $d | [$b[] | select(...) | ...] + $d.append`, over a delta's `drop`, `replace`,
    `expect` and `append`) is not kit4's, which is `jq -s '.[1] as $rt | .[2] as $new | [.[0][] | . +
    ($rt[.id] // {})] + $new'`: `ganl/request_w4.md` gives it for kit8's list (lines 146-147; R's raw line
    1400) and calls it "the same jq" for kit4's (lines 182-183). With it, kit3's list and the two `src/` files
    give `ganl/kit4/mutants.json` byte for byte (`cmp`). Proposed: "kit3's list is kit2's merged by `jq` with
    its delta; kit4's is kit3's merged with its two `src/` files by another `jq`, the one window 4's request
    gives for kit8's list, `jq -s '.[1] as $rt | .[2] as $new | [.[0][] | . + ($rt[.id] // {})] + $new'` (both
    requests whole in commit R's windows raw)."

30. V's head, its pointers and "No line of this raw holds a guard word" (lines 3-22). CONFIRMED: r1 and r2 are
    in the 12-03 review raw; windows 1-2 in the 12-03 windows raw, 3-4 in W; the labels' paths resolve as the
    head says (under `ganl/`; `cw/` ones under `sbuild/`); guard-word lines 0.

31. The builders and their tools (`F/tools/build_windows.sh`, 227 lines, `62fe0760…a4a9`;
    `F/tools/build_review.sh`, 167 lines, `bb25c84a…204f`; `wrap118.awk`; `rebuild.sh`), read, not run.
    CONFIRMED: the masks the heads declare are the `sed` chains the builders apply (with the diff headers' time
    strip and the one `expand`); each raw's sections and blocks follow its builder's order and labels; the
    prose is wrapped by `wrap118.awk`; no interpreter. The no-final-newline flag goes to standard error only
    (item 12).

32. B, the raws against each other. CONFIRMED: the seven sha256s both name agree (kit3's delta and list, kit4's
    two `src/` files and list; b3 and b4 in V's prose against W §1); W sends the lists to V and V sends windows
    3-4 to W; V's chain ends at W §1's drafts.

33. B, the C-1 block (`results/raw/2026-12-06_s-ganl_code-to-design_C-1-and-window-4.md`, 285 lines,
    `7789dc80…7e16`), §5. CONFIRMED: kit4's steps 6-10 as W shows them: "checked 142 mutants (+ m00); battery
    lines 802-1317 and 2783-4848; ALL OK"; analyze and ganlout "175/175 s_analyze battery checks pass", exit 0,
    34 s each, stderr 0 bytes; the artifact `59c8d0b0…3984`, 9303 bytes (`wc -c`; W line 2115 prints 9303);
    mutate "142 KILLED, 0 SURVIVED, 0 ERROR of 142", exit 0, 4713 s, stderr 0. Its list, 108 + 34 = 142 and m00
    (`jq -n`: 143), is `jq length` of `ganl/kit4/mutants.json`. Its readings add up (`jq -n`: 96 + 46 = 142,
    139 + 3 = 142, 92 + 16 = 108, 91 + 5 = 96); W does not restate them.

34. B, commit R's windows raw. CONFIRMED (item 10 aside): §2 holds window 3's request (`ganl/request_w3.md`,
    187 lines, whole), grant, kit7's steps, report (`ganl/report_w3.md` as its last 118 lines, `cmp`) and close
    check; §3 window 4's request (`ganl/request_w4.md`, 243 lines, whole), grant, kit8's steps, end notice and
    report (`ganl/report_w4.md` as its last 154 lines, `cmp`), and no close check; §4 kit9's window.

35. C, form, over both raws. CONFIRMED: outside the fences no line over 118 characters (counted as characters:
    `LC_ALL=C awk` less continuation bytes); fences balanced (W 204 fence lines, 102 blocks; V 64, 32); no tab;
    no guard word (bracketed, quoted pattern: 0 lines each); no local root, user name, session or agent id, call
    id, email-shaped string or clock time, fences included (`grep -c`: 0 each); prose hashes: observation 9.

36. D, every extract on J. CONFIRMED: `calls.jsonl`, `results.jsonl` and `found.jsonl` (27 records each) equal
    J's `tool_use` `input` and `tool_result` `content` by id; the seven notices J's task-notification text;
    `cw/a/rv/`'s briefs the Agent calls' prompts, hand-backs J's records' tags-inclusive part, notices J's text;
    `edits.jsonl`'s 11 records J's Edit inputs by id. J read only as §1.D allows (departures 4 and 5 aside).

## Observations

1. `cw/a/x/` holds no copies of the background tasks' output files, which the brief (§1.A.2) names; the
   builder reads them from the session's temporary folder (item 6).
2. `cw/a/r3x/b3_pre_m1.py`, named in neither raw, equals `cw/a/r3x/b3_as_read.py` (`cmp`; `0d6c3038…a7f5`).
3. Both heads declare `<home>` and `<session-id>`; neither occurs elsewhere in either raw (`grep -c -F`: 1, the
   head's own line).
4. Two of W's printed outputs end with the app's line "Shell cwd was reset to <repo>" (lines 1322, 1597), not
   marked as the app's, as the background-output labels mark theirs; it is in J's tool result.
5. Both raws end with an empty line (their last two bytes are newlines).
6. W and V point to `results/raw/2026-12-06_s-r_windows.txt`, `results/raw/2026-12-03_s-ganl_windows.txt`,
   `results/raw/2026-12-03_s-ganl_review.md` and each other, none tracked at `c06500f` (`git ls-files`: of the
   pointed-to raws only the C-1 block is); checked in scratch (`cw/r/vc/frozen_v1/`, `ganl/ckit/out/`, F).
   They resolve once commits R and A land.
7. The kill-reading call's result (J line 133430) is the app's persisted-output preview (output over 50 KB); the
   app keeps the full output in a file of its own, which I did not open. W does not show the call, as declared.
8. Window 3's stop timer runs `sleep 7185` (`jq -n`: 119.75 min) under "the 120-minute stop timer" (line 796);
   window 4's guard stops at 8940 s (149 min) under "the 150-minute stop" (line 1809), as `report_w4.md` gives
   it ("the 150-min stop at 8,940 s"). As run; the labels round.
9. W's prose names commits in the repository's seven-character form (`10eebba`, `c1617c4`; four times); every
   sha256 in either raw's prose is full (W 14, V 27) or first-8…last-4 (V 4).
10. Code's dispositions (V §1.8, copied as kept) say of M2 "the expect is unchanged"; the delta's first recorded
    edit (`edits.jsonl`, J line 123872), `d_delta.diff` and `d_list.diff` change m100's expect as well (it gains
    "not reads," and "; also RP-RERUN-BOUND"). For the author; the raw copies both faithfully.
11. V line 2561's "(as read to as window 3 ran it)" reads as a slip for "(from as r3 read it to as window 3 ran
    it)".
12. V line 2741's "(M1 moves three lines by one)" names three of `d_chk.diff`'s four changes (m60 4686 to 4687,
    m73 4671 to 4672, the battery range's end 4639 to 4640, all past b3's line 3376); the fourth, m100's 1863 to
    1864, is M2's new `old` text. A clause would say so: "(M1 moves three lines by one; m100's line is M2's)".
13. V's labels at lines 717-719 and 3251-3253 break before "lines.", leaving it alone on lines 719 and 3253.

## Commands, by kind

- Hashes and counts: `shasum -a 256` (`-c` from inside F, at the start and at the end), `cut` for the 8…4
  forms, `wc -l`, `wc -c` (scratch files only), `od -An -c`, `tail -c`.
- Reading and comparing: `sed -n`, `awk` (printing; `LC_ALL=C` for character counts), `cat`, `head`, `tail`,
  `tr`, `sort`, `uniq`, `expand`, `/usr/bin/grep` (the guard pattern bracketed and quoted), `diff` and `cmp`
  over process substitutions (`diff -u --label` to standard output), `patch -s -o -` (standard output only).
- `jq`: on the extracts and Code's files; on J lines selected by number with `sed`, printing only §1.D's
  fields; `jq -s` merges to standard output; `jq -n` for the arithmetic.
- Listings: name-only `ls` in scratch. git: `git ls-files` over named paths; one `status --porcelain`.
- Tools: Read (the brief and `F/tools/`); TaskStop once (departure 4).
- No interpreter but `shasum` and `jq`; no file written; no script, builder, checker or self-test run; nothing
  on a model, a pod or the network. `ganl/kit2/mutants.json`, `ganl/ckit/out/` and the window requests and
  reports were read as part of §2's `G/`.

## Departures

1. One `git -C <repo> status --porcelain`: the list's item 1 permits the bare form; mine named the repository.
   Read-only.
2. One `patch --version`, a print of the program's version.
3. Name-only listings of `cw/` (two levels) and `cw/r/vc/`, the parents of §2's folders, and one read of
   `cw/r/vc/frozen_v1.sha256` (commit R's freeze manifest, beside §2's `C/r/vc/frozen_v1/`).
4. One `grep` of J by the extracts' ids (§1.D's form) passed the tool's two-minute limit and the app moved it to
   the background; I stopped it (TaskStop) and did not open its output file; re-run in the foreground, by line.
   No other output of mine passed the display limit.
5. To classify J records I printed only their `type` (types and counts). To find the two hand-back records I
   searched J for each hand-back's head line, not the brief's first line (§1.D's key, which finds the Agent
   call), and for the 11 lines found printed only the type, whether `.origin.handbackReportText` is present,
   `.message.content`'s type and whether it holds the opening tag: four values, on 9 records not hand-backs.

## R3. Report `report_E3_v1`, as returned

# G-ANL-s — commit A: blind values-check E3, the changes since E1 and E2 (report v1)

75 items: 64 CONFIRMED, 8 IMPRECISE, 0 FAIL, 3 NOT CHECKABLE; 9 observations. This brief's sha256 `9788b84d…0475`.

Paths are `S`-relative. F1 = `cw/a/vc/frozen_v1/`, F2 = `cw/a/vc/frozen_v2/`. E = F2's `entry_final.md` (642
lines); P = F2's `parts/entry_s1.md` (627 lines: E's lines to 449, then E's less 15 from E:466). T = F2's 12-03
values-check raw; W and V = F2's 12-06 windows and review raws; N = F2's `2026-12-06_s-ganl-a_valuescheck.md`;
D = F2's `vc/dispositions.md` (N line = D line + 668); M = F2's `parts/msg.txt`; E1r and E2r = F2's
`vc/report_E1_v1.md` and `vc/report_E2_v1.md`. "Hunk k" is the k-th of the 28 hunks of `diff F1/entry_s1.md P`.

## Items

### The freezes

1. **Manifests.** **CONFIRMED.** `shasum -a 256 -c` from inside each: F1 18 of 18 OK (`57da04cb…af33`), F2 32 of
   32 OK (`75c2cd5c…f584`); both re-run before this report, unchanged.
2. **The change set.** **CONFIRMED.** By `diff` and `cmp`: seven files changed (the entry, T,
   `vc12-03/dispositions.md`, W, V, `tools/build_windows.sh`, `tools/build_review.sh`); the other three `vc12-03/`
   parts and eight tools equal; F2 adds 14 files (N, E, M, `parts/vc_summary.md`, seven under `vc/`, three tools)
   and moves the entry under `parts/`.

### A. The entry's 28 hunks

3. **Hunks 1–3** (E:27–29, 36–38, 48–50; E1 obs 9). **CONFIRMED.** Each routing raw's link alone on its line,
   its hash and commit after it, as before.
4. **Hunk 4** (E:55–56; Code's own, D:52–53). **CONFIRMED.** "close message on kit9's window, of 2026-12-06", as
   commit R's entry (`cw/r/vc/frozen_v2/entry_final.md` line 38) calls it; the quoted words unchanged, re-wrapped.
5. **Hunk 5** (E:113–118; E1 item 14). **CONFIRMED.** E1's proposed list, with "values-check E1" for
   "values-check E", as D:16–17 says.
6. **Hunk 6** (E:257–259; E1 obs 2). **CONFIRMED.** N7 "NOTED; NO CHECK ADDED" at
   `ganl/review3/dispositions_r3.md` line 54; carried to the seat by block v3 (its lines 40 and 233).
7. **Hunk 7** (E:322–323; E1 obs 10). **CONFIRMED.** `ganl/request_w4.md`'s KIT4 section (lines 163–171) names
   the eight kit4 files by full sha256; `cw/msgs/w4_request.sent.txt` line 4 names that file by its sha256
   (`17e8d26b…49ca`); the request is whole in commit R's windows raw (its lines 1256–1498).
8. **Hunk 8** (E:334–335; E1 obs 3). **CONFIRMED.** "150 min" is the grant's (commit R's windows raw line 1507);
   W:1817–1818, a loop bounded at 8940 s from its own `t0`; its end, "after 4714 s" (W:1894).
9. **Hunk 9** (E:338–344; E1 item 32 and obs 1; D:20 = N:688). **IMPRECISE.** The new text is true: of 142
   expects, 106 open with an upper-case token and ": ", ten of them not cover ids (G5 twice, G4 twice, G3, G1,
   R4, A3, A8, A9), so 96 (`jq` over `ganl/kit4/mutants.json`; `jq -n` 106−10); m12 and j01–j05 open with
   `inc0:iv`, listed unreached in each kill (`ganl/kit4/runs/summary.json`); "(m106's in its expect)" is obs 1's
   clause. But "a cover id" became "an upper-case cover id" for the 96, which item 32's proposal (E1r:88–93) does
   not hold and D:20 does not declare. Proposed for D:20: "- **Item 32:** applied as proposed (window 4's
   kills), with observation 1, and "upper-case" added before the 96's cover id."
10. **Hunks 10–12** (E:371, 373–374, 380). **CONFIRMED.** T `e0fc507f…87e0`, 1,783 lines; W `e36bd307…4c62`,
    6,395; V `c13a3a0c…a6ef`, 6,261 (`shasum`, `cut`, `wc -l`); the fourth pass named as T:1780–1781 names it.
11. **Hunks 13 and 15, and hunk 16's lead** (E:386–387, E:436; P:449–450 and E:450). **IMPRECISE.** Each is
    true: N holds both reports whole with D (item 59); E1 read the entry and T, E2 the two 12-06 raws (their
    reports' titles); the summary's lead now opens `parts/vc_summary.md` ("E1, of this entry and the 12-03
    values-check raw, every change since D's freeze included (that raw's E12):"), the placeholder alone on P:450.
    No disposition accounts for them: D's "Code's own, after the check" (D:52–53) names hunk 4 only. Proposed,
    after D:53: "The entry also names the fourth pass as values-checks E1 and E2 in the raws' bullet and the
    values-checks' bullet, gives the 12-06 values-check raw's scope as each check read it, and moves the
    summary's lead into its fill (`parts/vc_summary.md`)."
12. **Hunk 14** (E:392–399; E1 item 36, FAIL, and obs 4). **CONFIRMED.** Root words on T:62, 561–563, 569, 571,
    706 and 860; the shortened forms at T:706 and T:567; in the windows raws, shortened forms of the scratch root
    only at the 12-03 raw's lines 421, 424 and 1888 and W:2069 (`grep -n -F`); commit R's entry says the same of
    its raws (its lines 246–249).
13. **Hunk 16's departures heading** (E:466–470; E1 item 42). **CONFIRMED.** E1's proposed words, the span in
    PI dates as item 54 gives it.
14. **Hunk 17's words** (E:478–481; E1 obs 5; D:41–42 = N:709–710). **IMPRECISE.** "reached by a `cd` through a
    glob", where RESULTS.md 251–252 ("two `cd`s through a glob over the checkpoint family's data folder"), the
    seat's raw of 2026-12-06, line 45 ("reached by two `cd`s through a glob"), and E:568–569 ("the PI-1
    request's two `cd`s") count two. The seat's raw:
    `results/raw/2026-12-06_s-ganl-C-1-cap-identity-k8-r4-notes-and-window-4_design-to-code_answers.md`.
    Proposed for E:479: "folder is a plain folder under the repository's `data/`, reached by two `cd`s through
    a glob (a test by shell" (the rest as it stands, re-wrapped).
15. **Hunk 17's test** (E:479–480: "a plain folder … (a test by shell builtins, 2026-12-06)").
    **NOT CHECKABLE.** No disposition names its record, and the folder is under `data/`, outside this check's
    reads.
16. **Hunk 18** (E:492–493; E1 item 46). **CONFIRMED.** `cw/msgs/w3_request.sent.txt` lines 26–27 ("6
    departures of its own") and 146–147 (the sha256s of `ganl/review3/review_r3.md` and `dispositions_r3.md`).
17. **Hunk 19, E1's thirteen** (E:514–526; D:54 = N:722, "as its report gives them"). **IMPRECISE.** Thirteen,
    in E1r's order (E1r:339–362), but three qualifiers that bear on their classing are dropped: departure 2's
    "none under ckpt or reports", departure 4's "none was opened, listed or globbed" (E: "none opened") and
    departure 7's "two starts-with tests". Proposed: E:515, "`wc -c` of two scratch test artifacts and of
    repository raws, none under ckpt or reports;"; E:517, "none opened, listed or globbed;"; E:520–521, "the
    `.type` of 13 other candidate lines, and one assistant line's tool name with two starts-with tests, to find
    the records it was allowed;".
18. **Hunk 19, E2's five** (E:527–531; D:99 = N:767, "as its report gives them"). **IMPRECISE.** Departures 1–4
    as E2r:269–276 give them; departure 5 (E2r:277–280) loses what makes it one: the record types printed across
    the transcript, and the search key (each hand-back's head line, not the brief's). Proposed for E:530–531,
    from "and, to find": "and, to classify records, their `type` alone (types and counts); to find its two
    hand-backs, a search of the transcript by each hand-back's head line, not its brief's key (the brief's first
    line), with four values (the type and three more) printed for each of the eleven lines found, nine of them
    not hand-backs."
19. **Hunk 20** (E:541–542; E1 item 55). **CONFIRMED.** E1's proposed heading, in PI dates.
20. **Hunk 21** (E:546–548; E1 item 51). **CONFIRMED.** E1's proposed words (E1r:152–158); the row is the PI-1
    request's listing (RESULTS.md 251–252), classed in E:476–478.
21. **Hunk 22** (E:559–562; E1 item 54, FAIL). **CONFIRMED.** E1's proposed span in PI dates; no clock time
    left.
22. **Hunk 23** (E:568–569; E1 item 57). **CONFIRMED.** E1's proposed list of the rows declared before.
23. **Hunk 24** (E:579–582; E1 item 62, FAIL). **CONFIRMED.** E1's proposed N5: fourteen calls, five beside a
    pruned `find` or pruning only the overlays, nine with none, two counting ckpt and reports folders by name.
24. **Hunk 25** (E:590–591; E1 obs 6). **CONFIRMED.** `sweep_blind/report_blind_v1.md`'s C5 list: 8 main and 2
    subagent recursive greps over named files or folders, all in rule (`jq -n` 8+2 = 10).
25. **Hunk 26** (E:597–601; E1 obs 7). **CONFIRMED.** Three `results/raw/` names hold `qf3` without the unit name
    (`git ls-files -- results/raw`, filtered by `grep`, the unit name bracketed: 3).
26. **Hunk 27** (E:612–615; E1 item 71). **CONFIRMED.** E1's proposed row.
27. **Hunk 28** (E:632–636; E1 item 76 and obs 8). **CONFIRMED.** Against the slip window's 72 Bash inputs (E1's
    brief §1.E): descriptions read in three commands, 1, 1 and 6 (`jq -n` 8); `jq` over transcripts in four;
    task notifications in one; the last 25 lines of a past output (a listing) in one; every listing names-only
    or a count; the interpreter's name as pattern and echo text in two; one defines a function, never called,
    that would write outside the session's scratch. "Last lines" for E1's "tail" falls under "on Code's own
    count".

### A. The other raws and the builders

28. **T's E12** (T:1776–1783 = `vc12-03/dispositions.md` 188–195; E1 item 14). **CONFIRMED.** The one hunk of T
    and of its parts; the carried list now as hunk 5's; the fourth pass named; N's path right.
29. **T's structure on F2's copies** (E1's brief §1.B.1). **CONFIRMED.** Head 1–22, R1 23, A 25–501, R2 503, B
    505–922, R3 924, C 926–1265, R4 1267, D 1269–1587, dispositions 1589–1783, each equal by `cmp` to
    `ganl/ckit/vc/report_A_v1.md` … `report_C_v1.md` and F2's `vc12-03/` parts (`jq -n`
    22+479+421+343+322+1+195 = 1783).
30. **W:5–8** (E2 item 10; the hunk at 6–8). **CONFIRMED.** E2's proposal; window 3's close check is at commit
    R's windows raw line 1161, and its line 2443 says why none came for window 4.
31. **W:26–27** (E2 obs 4). **CONFIRMED.** The app's line ends two printed outputs, at W:1326 and W:1601 only.
32. **W:30–36** (E2 item 13). **CONFIRMED.** E2's proposal at W:30–31; W:32–36 the old words re-wrapped, word
    for word; `ganl/report_w4.md` line 132 points to the C-1 block's §6; `ganl/report_w3.md` declares none.
33. **W:98–99** (E2 item 16). **CONFIRMED.** As D:75 says: a sentence of its own, commas for the parentheses.
34. **W:2096–2097** (E2 item 17). **CONFIRMED.** E2's proposal.
35. **W:2671–2673** (E2 item 12, FAIL). **CONFIRMED.** §6's lead: `wc -l` 1,380 and 1,818, neither ending with a
    newline (`tail -c 1`), blocks of 1,381 and 1,819 lines (W:2679–4059, 4066–5884; `jq -n`).
36. **The windows builder** (F2 `tools/build_windows.sh`, `604f3a0c…2950`, 232 lines; read, not run).
    **CONFIRMED.** Its prose gives W's six hunks; `NONL` is gone and `body()` names on standard error each file
    it closes; its masks are those W's head lists (W:19–25), `<venv>` included.
37. **V:11–12** (E2 item 20). **CONFIRMED.** E2's proposal; J lines 123762 and 131794 hold 44 and 34 lines, the
    tags at their lines 2 and 42 and 2 and 32: 39 and 29 lines between.
38. **V:593–598** (E2 item 25). **CONFIRMED.** `ganl/review3/review_r3.md`'s table: b3 at its line 18, the four
    files at 21, 22, 23 and 25.
39. **V:720 and V:3258** (E2 obs 13). **CONFIRMED.** Neither label leaves "lines." alone on a line.
40. **V:2547–2550** (E2 obs 10). **CONFIRMED.** The note follows §1.8 (V:2462–2551; "the expect is unchanged" at
    V:2485); `cw/a/r3x/edits.jsonl`'s first record (J line 123872) changes m100's expect, as it says.
41. **V:2566 and V:2746** (E2 obs 11 and 12). **CONFIRMED.** E2's proposals.
42. **V:2790–2792** (E2 item 26). **CONFIRMED.** As text: `cw/a/r3x/edits.jsonl` holds 11 records, keys `all`,
    `file`, `id`, `new`, `old`, `t` (`jq keys`); `t` is the J line (J line 123872 holds the first Edit); files
    `kit3/mutants_b3_delta.json` ten times (under `ganl/`) and `ganl/plan_r_b3.md` once (under `sbuild/`). D's
    wording: item 57.
43. **V:4248–4251** (E2 item 29, FAIL; the hunk at 4249–4251). **CONFIRMED.** `jq -s` with the quoted program
    over kit3's list and kit4's `src/retarget.json` and `src/new_mutants.json` equals `ganl/kit4/mutants.json`
    by `cmp`, the other order not; `ganl/request_w4.md` line 147 gives the program and line 182 "the same jq".
    Its parenthesis: obs 5.
44. **The review builder** (F2 `tools/build_review.sh`, `78059f59…e06c`, 176 lines; read, not run).
    **CONFIRMED.** Its prose gives V's nine hunks (one in a quoted heredoc); sections and order as V has them.
45. **V's masks, and D's disposition of E2's obs 3** (V:17–19; the builder's lines 21–24; D:88 = N:756).
    **IMPRECISE.** The builder's `mask()` also replaces the venv folder under the repository by `<venv>`; V's
    head lists `<repo>`, `<scratch>`, `<session-tmp>`, `<home>`, `<call-id>`, `<session-id>`, `<agent-1>` and
    `<agent-2>`, not `<venv>` (W's head lists it); `grep -c '<venv>'`: V 0, W 7. So D:88's "each head lists
    every mask its builder applies" is false for V. Proposed for D:88: "  - 3: no change: two of the masks each
    head lists matched nothing; the review raw's builder also applies a `<venv>` mask its head does not list,
    which matched nothing there." (Or V's head lists "the venv's folder `<venv>`" after `<repo>`.)

### B. The dispositions

46. **D whole** (`535bdd62…b096`, 99 lines). **CONFIRMED.** Equal by `cmp` to `disp_head.md`,
    `dispositions_E1.md` and `dispositions_E2.md` joined by `cat`. Every item not CONFIRMED (E1: 9 IMPRECISE, 3
    FAIL, 7 NOT CHECKABLE; E2: 7, 2, 1) and every observation (10; 13) has a disposition (labels: obs 4).
47. **D's head figures** (D:5–8). **CONFIRMED.** F1's entry `52fa9570…4861`, 585 lines; T in F1
    `a0457b88…8596`, 1,780 lines.
48. **D's E2 head** (D:58–63). **CONFIRMED.** W and V in F1 (`a8e48fef…4c15`, 6,388; `d1f69fe8…70a5`, 6,255)
    and in F2 (item 10); outside the fences no line of either passes 118 characters (maxima 117 and 118); no
    tab, guard word or residue in either (item 74).
49. **D's process claims** (D:3–5 and D:58–60, "Each finding was re-checked at its source before it was
    applied", with the methods). **NOT CHECKABLE.** Claims about Code's process; no record named.
50. **E1's NOT CHECKABLE items** (D:12–15). **CONFIRMED.** Each reason as E1r gives it (items 3, 49, 52, 68, 72,
    78, 90); obs 7 applied for 68 (hunk 26). Item 3's "not yet granted": obs 8.
51. **E1's other items** (D:16–33: 14, 36, 42, 46, 51, 54, 55, 57, 62, 71, 76). **CONFIRMED.** By hunks 5 with
    T's E12, 14, 16, 18, 21, 22, 20, 23, 24, 27 and 28. Item 32's: item 9; item 51's wording: obs 7.
52. **E1's observations** (D:34–51). **CONFIRMED.** 1, 2, 3, 4, 6, 7, 8, 9 and 10 by hunks 9, 6, 8, 14, 25, 26,
    28, 1–3 and 7; 5 by hunk 17 (its words: item 14); obs 4's "Commit R's entry now says the same" by that
    entry's lines 246–249.
53. **Code's own, after E1** (D:52–53). **CONFIRMED.** Hunk 4; it is not all of Code's own (item 11).
54. **E2's items 6, 10, 13, 16, 17, 20, 25 and 29** (D:65–83). **CONFIRMED.** 6: `cw/a/x/` holds no output
    copies, and the builder reads eight task output files in the session's temporary folder (seven tasks with a
    notice, and the timer); the others by items 30, 32, 33, 34, 37, 38 and 43.
55. **E2's item 12, by reading** (D:70–73). **CONFIRMED.** F1's builder set `NONL` inside the brace group piped
    to `awk`, a subshell, so its last line printed " none" on every run; F2's `body()` names each such file on
    standard error, and the change leaves standard output as it was.
56. **E2's item 12, by runs** (D:72–73: "names these two and no other"; "its sha256 before and after, equal").
    **NOT CHECKABLE.** Of the 49 files `body()` copies, the 41 in scope (34 kit files, 7 notices) hold two
    without a final newline, the two `runs/summary.json` (`tail -c 1`; `jq -n` 41); the eight task output files
    in the session's temporary folder, and the builder's runs, are outside scope.
57. **E2's item 26** (D:80–81 = N:748–749). **IMPRECISE.** V:2790–2792 also recasts the proposal's parenthesis
    ("its path shortened, under `ganl/` for the delta and under `sbuild/` for the account" to "the path
    shortened: under `ganl/` for the delta, under `sbuild/` for the account"), which D does not declare.
    Proposed: "- **Item 26:** applied, with "line in the transcript" for "J line" (the raw names no J), "its"
    before each field, and the file's parenthesis recast ("the path shortened: under `ganl/` for the delta,
    under `sbuild/` for the account") (V lines 2790–2792)."
58. **E2's observations 1, 2 and 4–13** (D:84–98). **CONFIRMED.** 1 (item 54); 2 (`cw/a/r3x/b3_pre_m1.py` in
    neither builder nor `rebuild.sh`: 0); 4 and 10–13 by items 31, 40, 41 and 39; 5 (each raw ends with a
    closing fence and a blank line); 6 (each pointer resolves once R and A land); 7 and 9 (no change asked); 8
    (the labels as the request and report name the stops; W:803 and W:1818 run 7185 s and 8940 s). Obs 3: item
    45.

### C. The values-check raw of 2026-12-06

59. **N's structure** (C.1). **CONFIRMED.** N:1–19 `vc/head.md`; N:20 blank; N:21 the R1 title; N:22 blank;
    N:23–384 `vc/report_E1_v1.md` (362 lines); N:385–387 blank, the R2 title, blank; N:388–667
    `vc/report_E2_v1.md` (280); N:668 blank; N:669–767 D (99); `cmp` on each `sed -n` range; `jq -n`
    19+3+362+3+280+1+99 = 767.
60. **The reports as extracted** (C.2). **CONFIRMED.** J lines 143306 and 142069, each of type "attachment":
    from `.attachment.origin.handbackReportText` and from `.attachment.prompt` (each line less its two leading
    spaces), the lines strictly between the one "---- REPORT BEGINS" and the one "---- REPORT ENDS", equal by
    `cmp` to each other and to E1r and E2r.
61. **N's head, but for "Left out"** (N:1–14, 16–19). **CONFIRMED.** The manifest `57da04cb…af33` and its 18
    files as described; each check's scope; "no interpreter but `shasum` and `jq`" as E1r's and E2r's own
    command lists give it; the two ways and the two-space indent; E1's head line as quoted and E2's restating
    its count line; the app's note on E2's text (`<` stored as `<\`) and `<\/agent-message>` in both fields.
62. **N's head, "Left out"** (N:14–16). **IMPRECISE.** Each `.attachment.prompt` ends with the frame's closing
    tag after its last marker (E1's line 368 after 367, E2's 288 after 287), which the head does not name.
    Proposed: "Left out: the lines before the first marker (the app's opening frame tag and notes, and each
    subagent's head line: E1's, "E1 report v1, returned as text; no file written."; E2's, which restates its
    count line), the two marker lines, and, in the message, the frame's closing tag after the last marker."
63. **The two tools** (C.4: F2 `tools/build_vcraw.sh` and `tools/extract_report.sh`; read, not run).
    **CONFIRMED.** The first writes the head; for each report a blank line, its title and a blank line, then
    the report; then a blank line and D; and asserts the placement. The second cuts each field between the first
    BEGINS and the last ENDS, takes two spaces off the message's lines, compares by `cmp`, keeps the plain field.

### D. The fill

64. **The fill** (`diff P E`; F2 `tools/vc_fill.sh`, read). **CONFIRMED.** Three changes only: `[[VC-SHA]]` to
    `2f1b916c…9f66` (N's sha256, `shasum` and `cut`); `[[VC-LINES]]` to 767 (`wc -l`); the `[[VC-SUMMARY]]` line
    to `parts/vc_summary.md` whole (16 lines, E:450–465). `vc_fill.sh` writes that.
65. **The summary's counts** (E:450–452). **CONFIRMED.** Counted in E1r and E2r: E1, 97 items, 78/9/3/7, 10
    observations; E2, 36, 26/7/2/1, 13 (`jq -n` 97 and 36).
66. **Its FAIL sentences** (E:452–458). **CONFIRMED.** E1's items 36, 54 and 62 and E2's 12 and 29, as D gives
    them and as hunks 14, 22 and 24 and items 35 and 43 show.
67. **Its IMPRECISE sentence** (E:459–460). **CONFIRMED.** Sixteen (`jq -n` 9+7): eleven as proposed (E1's 32,
    42, 46, 51, 55, 57, 71; E2's 10, 13, 17, 20; `jq -n` 7+4), E1's 14 and 76, E2's 16, 25 and 26 (`jq -n`
    11+1+1+3 = 16). Item 32's addition: item 9.
68. **Its other sentences** (E:460–465). **CONFIRMED.** The NOT CHECKABLE classes as D gives them; E1's ten
    observations applied, 5 as a flag; E2's 4 and 10–13 applied, the other eight no change, two asking none
    (`jq -n` 13−5); T's E12 completed after E1; the reports and D whole in N; the departures below.

### E. The commit message

69. **M's form.** **CONFIRMED.** Seven lines, the last the co-author line; no byte outside printable ASCII
    (`LC_ALL=C grep -c '[^ -~]'`: 0); no slash (`grep -c -F '/'`: 0); no tab.
70. **M line 1.** **CONFIRMED.** E:1–2's heading and its five routing dates, "section" for "§".
71. **M line 3.** **CONFIRMED.** b4's sha256 equal in full to E:73's (`shasum` of
    `ganl/b4/scripts/s_analyze.py`), 4,915 lines (`wc -l`), 175 checks; `c06500f` in full equal to the
    repository's HEAD (`git log -1 --format=%H`); R, A, the canonical run and B in one window (E:7–12, 55–56);
    the windows, their counts and kit9's 175 as E:3–7 give them.
72. **M line 5.** **CONFIRMED.** Against E: the six raws as E:361–387 describe them; E:10 and 57 (named in
    full); E:347 (the close line); E:466 and 532 (the departures, the `stat` one with both sides); E:637–638 (the
    commit-time count 0, as E states it); E:8 (nothing on a model; E adds "of the s package"); E:639–641.

### F. Form

73. **E's form.** **CONFIRMED.** Over 118 characters only E:37 (128) and E:66 (208), each a link alone; no tab;
    hex runs: one of 40, four of 64, the rest first-8…last-4; no absolute path, user or session name or id, agent
    id, call id, address or clock time; guard words 0 (`grep -c -i -E` with the bracketed pattern).
74. **The raws' changed lines** (T 8, W 19, V 22). **CONFIRMED.** At most 114, 113 and 118 characters; no tab;
    no hex run of 9 or more; T's changed lines: guard words and residue 0; W and V whole: guard words 0, residue
    0 (the path hits relative, e.g. `kit3/tmp/…`), fences 204 and 64, balanced.
75. **N's form.** **CONFIRMED.** Head and D at most 115 characters; no tab; no hex run of 9 or more; whole N:
    guard words 0, residue 0 (one relative `kit3/tmp/…` path, in E2r).

## Observations

1. **No third pass named.** E's carried note, raws' bullet and summary, T's E12, N's head and M name E1 and E2
   only (`grep -c 'E3'`: 0 in E, N and M; T's eight hits are its edit labels). If this report is committed, they
   need to name it.
2. **Two date conventions.** E:627–629 keep the blind check's UTC dating ("Code's 12-05 counts for the 12-04
   period"; "blind for 2026-12-01 to 12-03 and only partly blind for 12-04 to 12-05"), while hunks 16, 20 and 22
   put the headings in PI dates. "(UTC, the check's dates)" there, or PI dates, would keep one convention.
3. **An unwrapped line.** E:344 holds 29 characters ("j31 and j32. Of the 108"); E:345 continues the sentence.
4. **IMPRECISE unlabeled.** D labels FAIL and NOT CHECKABLE items but no IMPRECISE one (e.g. D:16, "**Item
   14:**"); the brief's B asks each disposition to give the verdict. "(IMPRECISE)" after each number would do.
5. **"Both requests"** (V:4251, E2's proposed words): the sentence names only window 4's request; "window 3's
   and window 4's requests, both whole in commit R's windows raw" says which (that raw's lines 137–323 and
   1256–1498).
6. **E2's item 31** (E2r:187–192) confirmed the masks the heads declare as those the builders apply; it missed
   the review builder's `<venv>` (item 45). D could say so beside obs 3.
7. **Item 51's "with observation 5"** (D:26 = N:694): hunk 21 is E1's proposal alone; obs 5 went to the
   departures' first bullet (hunk 17; D:41–42).
8. **The grant.** D:12–13 has item 3 resting on "the commit window, not yet granted or made"; E:11 ("on which the
   commit window was granted") and M line 3 ("the commit window the coordinating session granted") state it.
   Both hold only if the grant comes before the commit: worth a look at the gate.
9. **E1 and E2 twice over.** In T, "E1" to "E12" also label Code's edits (T:1670 and T:1674 open "E1" and "E2");
   T:1780–1783 names "values-checks E1 … and E2", then writes "among what E1 read" and "on E1's item 14" bare,
   beside "E8–E12". "values-check E1" in both places would settle it.

## Commands, by kind

- The Read tool: this brief; E1's and E2's briefs; F1's and F2's files; the reports, D and its parts; the tools.
- `shasum -a 256` (with `-c` on the two manifests and on commit R's), digests abbreviated with `cut`.
- `diff`, `cmp` (with process substitution), `sed -n`, `awk` (character counts under `LC_ALL=C`; ranges), `cut`,
  `head`, `tail` (`-c 1` for last bytes), `od`, `tr`, `fold`, `sort`, `uniq`, `wc -l`; name-only `ls`; `find`
  with the ckpt and reports prunes; shell tests (`-s`, `-e`).
- `/usr/bin/grep` (`-c`, `-n`, `-o`, `-F`, `-E`); guard words only by the bracketed, quoted pattern.
- `jq`: J lines 143306 and 142069 (the two fields, and `.type`); the records E1's brief §1.E names (the slip
  window's Bash inputs) and those E2's brief §1.D names under V:11–12 and V:2790–2792; `ganl/kit4/mutants.json`,
  its `src/` files and kit3's list; the kits' `runs/summary.json`; `cw/a/r3x/edits.jsonl`; `jq -n`.
- git: `git log --format` of ids (once with `-C`, once after a `cd`); `git ls-files -- results/raw`.
- No interpreter but `shasum` and `jq`; nothing written; no script, builder, checker or self-test run; nothing on
  a model, a pod or the network.

## Departures

1. `shasum -a 256 -c` of commit R's freeze manifest, `cw/r/vc/frozen_v2.sha256`, beside §2's
   `C/r/vc/frozen_v2/`; and name-only `ls` of `cw/` and `cw/r/vc/`.
2. To pick the slip window's Bash inputs, five `jq` passes read each record's `type` and `timestamp` over the
   window's J line range, printing only those inputs and counts.
3. The `.type` of J lines 143306 and 142069, beside C.2's two fields.
4. `jq` (kill lines) and `tail -c 1` over the kits' `runs/summary.json`, which §2 lists by name only (E2's §2
   names the file).
5. One `git -C <repo> log --format` (item 1 names the bare form); one `git ls-files -- results/raw`, a narrow
   include not beside `-- .`, names only, filtered by `grep`.
6. One read of block v3 (`results/raw/2026-12-04_s-ganl_code-to-design_commit-R-and-D1.md`), which E names as
   "block v3", not by path.
7. In tool output only, none quoted here: agent ids (the hand-backs' frame lines; a builder's mask), call and task
   ids (the builders' text; Code's commands in J), the user's name and absolute paths (builders' variables,
   `cmp` messages, my own commands), the attribution address on M's line 7, a cut temporary path, the unit name
   plain in one of Code's commands, the project folder's dashed name.
8. Commands that did not run as meant: `cat -A` (an option macOS lacks); one `awk` that printed nothing; one
   `jq -n` with wrong operands; one `cmp` against a path that does not exist; one `awk` that printed E2's
   departure 3 for its observation 3. Each was re-run in a working form.
9. A compaction: the commands before it are listed from my own record of them.
10. The memory index loaded into my context at the start; none of it used as evidence.

## Code's dispositions

Each finding was re-checked at its source before it was applied: the entry's parts and the raws by reading, the
kits' files and records by `jq`, `cmp` and `wc -l`, the message files by `grep`, and, for what only it records,
the session's transcript (`jq`). The reports' line numbers are their freezes': E1's and E2's, `cw/a/vc/frozen_v1/`
(E, the entry draft `52fa9570…4861`, 585 lines; the values-check raw of 2026-12-03, `a0457b88…8596`, 1,780
lines; the two raws of 2026-12-06 as E2's section gives them); E3's, `cw/a/vc/frozen_v2/`, as its section gives
them. The entry's changes are named by its bullets, the raws' by their line numbers as rebuilt.

### Report E1, the entry and the 12-03 values-check raw

- **Items 3, 49, 52, 68, 72, 78 and 90 (NOT CHECKABLE):** no change. Item 3 rests on the commit window, not yet
  granted or made; items 49 and 52 on the overlay folders barred to the check; items 68 and 72 on tool outputs
  and notices outside its sources (observation 7 applied for 68); item 78 on commit-time and process facts; item
  90 on the extraction's record, outside its sources.
- **Item 14 (IMPRECISE):** applied as proposed, with "values-check E1" for "values-check E" (the carried note,
  after the build's steps). The 12-03 values-check raw's E12 gave the carried paragraphs in the same short list;
  Code completed the list there too and named the fourth pass as E1 and E2. That raw changed in E12 alone
  (`diff`): its lines 1774–1783 as rebuilt, `e0fc507f…87e0`, 1,783 lines (E12 changed again after E3, below).
- **Item 32 (IMPRECISE):** applied as proposed (window 4's kills), with observation 1, and "upper-case" added
  before the 96's cover id.
- **Item 36 (FAIL):** applied as proposed (the raws' bullet); the eight lines and the two shortened forms re-read
  in the raw as rebuilt, where they did not move.
- **Items 42, 55 and 57 (IMPRECISE):** applied as proposed (the departures' heading; the second sweep's heading;
  the blind check's rows declared before).
- **Item 46 (IMPRECISE):** applied as proposed (review r3's departures).
- **Item 51 (IMPRECISE):** applied as proposed (the second sweep's long listings).
- **Item 54 (FAIL):** applied as proposed (the blind check's bullet); its heading, "Code's sweep of 2026-12-01 to
  2026-12-03", now gives the same span in PI dates, from the evening of 2026-11-30 to the evening of 2026-12-03.
- **Item 62 (FAIL):** applied as proposed (N5).
- **Item 71 (IMPRECISE):** applied as proposed (the noted row).
- **Item 76 (IMPRECISE):** applied on Code's own count, with observation 8 (Code's bullet of 2026-12-05): its
  calls read eight subagents' descriptions, in three calls (one, one, then six), not seven, and its listings were
  names-only or counts.
- **Observations:**
  - 1: applied: "window 3's nine (m106's in its expect)" (window 4's kills).
  - 2: applied: N7 "noted in Code's dispositions of r3 and carried to the seat by block v3" (review r3's bullet).
  - 3: applied: "150-minute stop (the grant's name; 8,940 s from the loop's own start)" (window 4's steps).
  - 4: applied: the raws' bullet names the shortened forms left as written in the two windows raws, the 12-03
    raw's lines 421, 424 and 1888 (Code found the first two by `grep`) and the 12-06 raw's line 2069 (E1's 2065,
    before E2's changes), a `pgrep` pattern. Commit R's entry now says the same of its raws.
  - 5: applied as a flag for the seat (the departures' first bullet): the folder is a plain folder under the
    repository's `data/`, by a test with shell builtins.
  - 6: applied: N8 drops "listed for completeness" and gives the check's count of ten, all in rule.
  - 7: applied: N10 says its count covered the paths holding Q-F3's unit name (it said "stage name"), not the
    three raws whose names hold `qf3` without it.
  - 8: applied with item 76.
  - 9: applied: each of the three routing raws' links is alone on its line, its hash and commit after it. Read by
    the strict rule, no line of the entry passes 118 characters but two that hold a link alone.
  - 10: applied: window 4's kit bullet says each file was named by sha256 before the grant in the request,
    `ganl/request_w4.md` (its KIT4 section), whole in commit R's windows raw; the message that sent it,
    `cw/msgs/w4_request.sent.txt`, names that file by its sha256.
- **Code's own, after the check:** the authority's last sub-bullet now calls the coordinating session's message
  its close message on kit9's window, as commit R's entry does. The entry also names the fourth pass as
  values-checks E1 and E2 in the raws' bullet and the values-checks' bullet, gives the 12-06 values-check raw's
  scope as each check read it, and moves the summary's lead into its fill (`parts/vc_summary.md`).
- **Departures:** the check's thirteen, as its report gives them; the entry's departures carry them.

### Report E2, the two raws

Each finding was re-checked at its source before it was applied: the raws and their builders by reading, the
kits' files by `wc -l`, `cmp` and `jq`, r3's report and the window requests by `grep`, and, for what only it
records, the session's transcript (`jq`). E2's line numbers are the freeze's raws (W `a8e48fef…4c15`, 6,388
lines; V `d1f69fe8…70a5`, 6,255 lines); the line numbers below are the raws as rebuilt (W `e36bd307…4c62`, 6,395
lines; V `c13a3a0c…a6ef`, 6,261 lines, its lines 4250–4251 changed again after E3, below). Outside the fences no
line of either passes 118 characters; neither holds a tab, a guard word or a residue (`cw/scan.sh`).

- **Item 6 (NOT CHECKABLE):** no change. The builder reads the eight output files where the app wrote them, in the
  session's temporary folder, outside the check's scope; the checker corroborated each label's count and every
  line it could reach in scope. The brief's §1.A.2 placed copies in `cw/a/x/` that were never made (observation
  1).
- **Item 10 (IMPRECISE):** applied as proposed (W lines 5–8).
- **Item 12 (FAIL):** applied, the first of its two proposals, as §6's lead (W lines 2671–2673). The builder's
  report on standard error, which the item cites, printed "none" on every run: the flag was set inside the
  pipeline's subshell and lost there. It now names each such file as it is copied, and names these two and no
  other; the raw's bytes are unchanged by that fix (its sha256 before and after, equal).
- **Item 13 (IMPRECISE):** applied as proposed (W lines 30–31).
- **Item 16 (IMPRECISE):** applied, as a sentence of its own, with commas for the parentheses (W lines 98–99).
- **Item 17 (IMPRECISE):** applied as proposed (W lines 2096–2097).
- **Item 20 (IMPRECISE):** applied as proposed (V lines 11–12).
- **Item 25 (IMPRECISE):** applied, with "lines" for "rows": r3's report numbers its table's rows by its own lines
  (the four files at lines 21, 22, 23 and 25, b3 at line 18; re-read) (V lines 593–598).
- **Item 26 (IMPRECISE):** applied, with "line in the transcript" for "J line" (the raw names no J), "its" before
  each field, and the file's parenthesis recast ("the path shortened: under `ganl/` for the delta, under
  `sbuild/` for the account") (V lines 2790–2792).
- **Item 29 (FAIL):** applied as proposed (V's §3 lead, lines 4248–4251). With window 4's `jq`, kit3's list and
  kit4's two `src/` files give `ganl/kit4/mutants.json` byte for byte, as the item says.
- **Observations:**
  - 1: no change to the raws; the brief erred (item 6).
  - 2: no change: `cw/a/r3x/b3_pre_m1.py` is a scratch copy that neither raw names nor rests on (`grep` of both
    builders and of `rebuild.sh`).
  - 3: no change: two of the masks each head lists matched nothing; the review raw's builder also applies a
    `<venv>` mask its head does not list, which matched nothing there. E2's item 31, which found the masks each
    head declares to be those its builder applies, missed that one (values-check E3's item 45 and observation 6).
  - 4: applied: W's head says so (W lines 26–27).
  - 5: no change: each raw ends with its last block's closing fence and the blank line that follows every block.
  - 6: no change: commit R carries `results/raw/2026-12-06_s-r_windows.txt`, and commit A the two 12-03 raws with
    these two; each pointer resolves once both commits land.
  - 7 and 9: no change asked.
  - 8: no change: the labels name each stop as the window's request and report do ("at 120 min I stop", "the
    150-min stop"); the raw shows the commands as run, 7185 s and 8940 s.
  - 10: applied: a note after V's §1.8 (V lines 2548–2550) says so; the dispositions stay as kept.
  - 11 and 12: applied as proposed (V lines 2566 and 2746).
  - 13: applied: neither label leaves "lines." on a line of its own (V lines 720 and 3258).
- **Departures:** E2's five, as its report gives them; commit A's entry carries them.

### Report E3, the changes since E1 and E2

Each finding was re-checked at its source before it was applied: the entry's parts, the heads and the
dispositions by reading, the raws by `diff` and `grep`, and the blind check's report by `grep`. E3's line
numbers are the second freeze's (`cw/a/vc/frozen_v2/`: E, the filled entry `1099ccac…378e`, 642 lines; N, this
raw as then built, `2f1b916c…9f66`, 767 lines; D, the dispositions as then joined, `535bdd62…b096`, 99 lines;
the 12-03 values-check raw `e0fc507f…87e0`, 1,783 lines; the 12-06 review raw `c13a3a0c…a6ef`, 6,261 lines).
Rebuilt after this check: the 12-03 values-check raw, `7f642497…b52a`, 1,785 lines (its E12 alone, on
observations 1 and 9), and the 12-06 review raw, `be2d5fab…22e5`, 6,261 lines (its lines 4250–4251 alone, on
observation 5); the windows raw of 2026-12-06 is unchanged. No blind check has read the changes below.

- **Items 15, 49 and 56 (NOT CHECKABLE):** no change. Item 15 rests on a folder under `data/`, outside the
  check's reads; item 49 on Code's process; item 56 on the builder's runs and on the eight task output files in
  the session's temporary folder, outside its scope.
- **Item 9 (IMPRECISE):** applied as proposed (E1's item 32, above).
- **Item 11 (IMPRECISE):** applied as proposed (E1's "Code's own, after the check", above).
- **Item 14 (IMPRECISE):** applied as proposed (the departures' first bullet).
- **Items 17 and 18 (IMPRECISE):** applied as proposed (E1's thirteen and E2's five, in the departures' bullet on
  the values-checks' own).
- **Item 45 (IMPRECISE):** applied as proposed, its first form (E2's observation 3, above), with observation 6.
- **Item 57 (IMPRECISE):** applied as proposed (E2's item 26, above).
- **Item 62 (IMPRECISE):** applied in other words, for three reports: this raw's head names the two marker lines
  and what lies outside them, each message's closing tag after the last marker included.
- **Observations:**
  - 1: applied: the entry (the raws' bullet, the values-checks' bullet and its summary), this raw's head, the
    commit message and the 12-03 values-check raw's E12 name E3.
  - 2: applied in other words: the blind check's bullet gives that check's dates as its window's UTC dates, and
    the memory line as that check's report describes it, one line summarizing Code's own sweep from PI date
    2026-12-04.
  - 3: applied: the sentence re-wrapped (window 4's kills).
  - 4: applied: each IMPRECISE item is labeled, in E1's and E2's sections and here.
  - 5: applied as proposed (the review raw's §3 lead, its lines 4250–4251).
  - 6: applied with item 45.
  - 7: applied: E1's item 51 no longer names observation 5, which went to the departures' first bullet (E1's
    observation 5).
  - 8: no change: Code commits only inside a window the coordinating session has granted, on a request sent after
    this check; E and M state the grant as it stands when the commit is made, and nothing is committed without
    it.
  - 9: applied: the 12-03 values-check raw's E12 says "values-check E1" in both places.
- **Code's own, after the check:** this raw's head says that E3's report writes the stored form
  `<\/agent-message>` itself; E1's and E2's sections note the two raws rebuilt after E3; the entry's departures
  gain E3's ten, beside E1's and E2's.
- **Departures:** E3's ten, as its report gives them; the entry's departures carry them.
