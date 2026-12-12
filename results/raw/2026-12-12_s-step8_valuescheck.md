# s step 8 — the BUILD's commit (W2): the blind values-check of the entry and its raws (code → design)

*n-build, assembled in scratch by `build_vcraw.sh` (no interpreter but `shasum`). The blind values-check, V1, ran
on the drafts as frozen in `w2/vc/frozen_v1/`, whose manifest (`frozen_v1.sha256`, `c952b1eb…152a`) names 14
files: the BUILD's RESULTS.md entry, its windows and review raws, the commit message, and the ten tools that
build, fill and check them; and on the raws' sources as frozen in `w2/src/` (`src_v1.sha256`, `e45131d7…564f`,
22 files: the transcript's extracts and the texts taken from it). Its brief is `w2/vc/brief_v1.md`
(`622d98e1…3a08`, 179 lines); the prompt as sent equals it with one newline added (`cmp`). The subagent ran with
no interpreter but `shasum`, `jq` and `bc`, and nothing ran on a model.*

The report is as returned, byte for byte and unwrapped. The subagent returned it as text between two marker
lines; Code wrote it out from the session's transcript with `jq` (`w2/vc/extract_report.sh`), two ways that agree
byte for byte: the hand-back's plain report field, and its message, in which the app indents each line of the
subagent's text by two spaces (taken off with `sed`). Left out: the two marker lines and what lies outside them.
In the plain field, one line of the subagent's before the first marker ("Report v1 follows."); in the message,
the app's sender line, the wrapper's opening tag, its hand-back note and that line before the first marker, and
the closing tag, a blank line and a note of the app's after the last. Code's dispositions follow the report.

## V1. Report `report_W2_v1`, as returned

# s step 8 — the BUILD's commit (W2): blind values-check (report v1)

Items 96: CONFIRMED 82, IMPRECISE 10, FAIL 2, NOT CHECKABLE 2; observations 8; brief sha256 622d98e1…3a08.

Sources. Paths are S8-relative (S8 = Code's step-8 scratch folder) or repo-relative. E = w2/vc/frozen_v1/
entry_v1.md; WR and RR = the windows and review raws in w2/vc/frozen_v1; MSG = its msg_w2.txt; tools/ =
w2/vc/frozen_v1/tools/; drv:N = w1p/drafts/scripts/s_sessions.py line N; rec N = n-build's transcript,
J line N. Hashes by `shasum -a 256`, compared 8…4 by `cut`; + and − by `diff` against
`git show 3c85e72:<path>`; sums by `jq -n`. Nothing was run but reads: no builder, fill, steps file or check.

## Items

### §1. Manifests

1. CONFIRMED. §1: both manifests verify. `shasum -a 256 -c ../frozen_v1.sha256` in w2/vc/frozen_v1: 14 OK;
    `shasum -a 256 -c ../vc/src_v1.sha256` in w2/src: 22 OK; w2/entry/entry_v1.md and w2/commit/msg_w2.txt
    equal the frozen copies (`cmp`).

### A. The entry

2. CONFIRMED. E:1–2, "on the PI's routing of 2026-12-11 (the seat's answers to n-build's step-8 block)":
    w2/src/msg_166073.txt line 3, "PI date 2026-12-11, the seat's second raw of the day".
3. CONFIRMED. E:2–4 and E:66–67, the package's sha256 from 0fead8c7…4ad1 (LOCK-s v0.1's line 824) to
    6c9bf2d7…b670 (whole at E:67): `sed -n 824p LOCK-s.md` holds the first (64 hex);
    w1p/raw/hashes_out.txt line 1 the second.
4. CONFIRMED. E:4–9, 382 and 436 checks, 175 of 175 each, 207 and 250 killed after the null mutant: the
    last lines of selftest_out, analyze_out and mutants_out in w1/raw and w1p/raw (items 28 and 33).
5. CONFIRMED. E:9 and E:392, nothing on a model, the pod or the volume: by `jq` over recs 162678–178596 an
    interpreter ran only in the windows' eight model-free steps (recs 170285, 170349, 170373, 170447,
    175842, 175880, 175902, 175933: steps.sh's selftest, hashes, analyze, mutants); no network command.
6. CONFIRMED. E:11, @PARENT@'s form A (HEAD = 3c85e72): `git log --format='%h %p' -n 1 3c85e72` gives
    36b3992 as its parent; its subject carries "PI date 2026-12-08"; recv_170140 and recv_175780 grant W1
    and W1' "on 3c85e72"; the filled lines are 103, 110 and 48 characters.
7. CONFIRMED. E:11, @PARENT@'s form B, under the condition fill_w2.sh asserts (HEAD one commit on 3c85e72,
    changing only RESULTS.md and results/raw/); 110, 112 and 17 characters. See observation 1.
8. CONFIRMED. E:271, @SEATAT@: both forms ("committed by the coordinating session at `<c>`, by its order
    for item 11." and "untracked at this commit; the coordinating session's next notes commit commits
    it, by its order for item 11.") read in place after "placed untracked by the seat:" and follow the
    order at E:41–43; 81 and 112 characters; the fill picks by `git log --format=%h -n 1 -- <seat raw>`.
9. CONFIRMED. @DATE@ (E:1), @VCSHA@ and @VCLINES@ (E:312) and @VC@ (E:324) are not claims; fill_w2.sh and
    vc_fill.sh (read, not run) fill them (`8…4` in backticks, 15 characters; a count with a thousands
    comma; vc/vc_summary.md) and assert ≤118 (link-only exempt), no tabs and the final blank line; E:1
    goes from 108 to 112 characters, E:312 from 110 to at most 115.
10. CONFIRMED. E:12–15: the relay (rec 166073) holds the block as pasted, 45 lines between its markers
    (awk count), the PI's words before it in the marker "[One sitting. Also ]" (trailing space) and after
    it line 54, " Route as given" (leading space, nothing after it).
11. CONFIRMED. E:16–37, items 1–7: each quote is in msg_166073.txt, differing only at line breaks.
12. CONFIRMED. E:38–40, item 11 (section C) and item 12 (section D, "Those commits [yours]."), verbatim.
13. CONFIRMED. E:41–45: the order for item 11, verbatim, in the same message; W1's and W1''s grants
    (recv_170140, recv_175780) name "step 8 on the coordinating session's windows, the seat's read of
    2026-12-08 as routed"; the placement window's grant is recv_171647.
14. CONFIRMED. E:46–51: the seat's raw 2dab2305…a4ed (whole at E:50), 73 lines, 18,499 bytes, its second
    raw of 2026-12-11; n-build's block 14aa548b…0a6b, 194 lines, 16,953 bytes (shasum, `wc -l`, `wc -c`);
    bare `git status --porcelain` lists both "??".
15. CONFIRMED. E:52–58: the block of 2026-12-12, c597c025…cb7f, 136 lines, 12,058 bytes, "??", placed by
    rec 171660; "I put the block to the PI now, for the seat" (recv_171743).
16. CONFIRMED. E:59–61: three of the package's eleven modules and the driver change, the other eight stay
    3c85e72's. `git ls-files valence_core/s`: 11 .py files; w1p/drafts.sha256 names four files, the three
    package drafts unlike 3c85e72's (`git hash-object` against `git rev-parse 3c85e72:<path>`);
    w2/commit/place_w2.sh places only those four (it asserts n = 4).
17. NOT CHECKABLE. E:60, "(`records.py`'s draft equals its committed file)": neither kit holds a records.py
    draft (four files in each drafts folder); W1's request says the same (WR:151, "records.py's draft
    equals HEAD's and is left out"), but the draft it means is outside this check's scope.
18. CONFIRMED. E:62–64: runner.py 6adf2808…caaf, 589 lines (+13 −0); schema.py 7a796589…7c03, 690
    (+19 −7); selftest.py 08818ae6…d3f9, 1,301 (+80 −7): shasum, `wc -l`, and
    `diff <(git show 3c85e72:<path>) w1p/drafts/<path>` with `^>` and `^<` counted (`diff -d` the same).
19. FAIL. E:65, "`scripts/s_sessions.py` `85843756…6217`, 2,819 lines (+2,692 −41).": by the same `diff`
    (E:60–61 makes + and − `diff`'s) 2,684 lines are added and 33 removed (`diff -d` the same);
    168 + 2,684 − 33 = 2,819 (jq -n). The sha256 and the length are right.
    Correction: "- `scripts/s_sessions.py` `85843756…6217`, 2,819 lines (+2,684 −33)."
20. CONFIRMED. E:67–70: in both kits the sha256 of hashes_out.txt's lines 2–12 is its line 13,
    287b112e…7d89 (whole at E:69); lines 2–13 are equal across the kits (`cmp`); WR:760 prints "lines 2-12
    EQUAL to 5a's lines 2-12".
21. CONFIRMED. E:72–75 (W1's kit): schema.py :42 "s-identity-v3"; :599 ends IDENTITY_KEYS, 25 keys,
    weights_sha256 after lock_sha256; :603–604 the stand-ins (STANDIN_CAP_MS = 1); :675–690
    example_identity; :665 the pinned keys a stage of record requires.
22. CONFIRMED. E:75–87: N1 in runner.py; the driver from 168 lines (`git show 3c85e72:scripts/s_sessions.py
    | wc -l`) to W1's 2,277; 382 = 260 + 2 + 41 + 79 (jq -n); the package 14cceb56…558c
    (w1/raw/hashes_out.txt line 1).
23. CONFIRMED. E:88–114 (W1''s kit): each ref lands on the code it names (drv:528 GTIME_DRAWS, :730
    _stopped, :1606–1607, :1620 campaign_prior, :1384–1416 run_stage, :1067 tiny_compare, :1081, :1184,
    :1571, :1049, :539–540, :1565, :1732 child_argv with "-I" and "-B", :1738 _spawn under
    SITE_SECOND_TIMEOUT_S = 3600 (:545), :457–474, :821, :1349, :1219, :854, runner.py:238–242, :873,
    :301, :1927, :2656–2678); none lands only in W1's kit; 436 = 271 + 3 + 45 + 117 (jq -n); the package
    6c9bf2d7…b670.
24. CONFIRMED. E:115–119: the weights check's form, as reading (8) of W1's request states it (WR §2).
25. CONFIRMED. E:120–130: the keys (drv:526 GTIME_KEYS) and the draws; gtime_draws drv:1324–1335; W1's out
    raw line 305 prints the draws (w1/raw/selftest_out.txt); W1' pins them (drv:528) and draws them again
    (w1p/raw/selftest_out.txt lines 322–323); PROJECTION_OF drv:551–552 and PROJECTION_FORMULA
    drv:553–568 (own_X, duration_Y, wall_Y).
26. IMPRECISE. E:131, "**W1's steps** (PI date 2026-12-12; granted on `3c85e72` …": W1's grant (rec 170140,
    recv_170140) is dated "PI date 2026-12-11"; the placement's (recv_171647) and W1''s (recv_175780) are
    2026-12-12. The kit's 72e4f92c…bcf3 is right (shasum of w1/kit.sha256).
    Correction: "**W1's steps** (PI date 2026-12-11; granted on `3c85e72` …" (the rest of E:131 as is).
27. CONFIRMED. E:131–134: `ov_1` and `ova_1` as w1/steps.sh builds them (read, not run).
28. CONFIRMED. E:135–141: "checked 207 mutants (+ m00); ALL OK" (rec 170173); "SELFTEST: ALL PASS (382 of
    382)", exit 0, 12 s; hashes, 13 lines; "175/175 s_analyze battery checks pass", 34 s; the mutation
    pass, 207 of 207, 2,238 s; each err file 0 bytes (w1/raw).
29. CONFIRMED. E:141–150: 208 = 1 + 106 + 101; 101 = 8 + 23 + 70; 207 = 171 + 17 + 19; 17 = 6 + 6 + 4 + 1;
    19 = 8 + 1 + 4 + 6 (jq -n); the ids as w1read/report_w1.md and w1read/tmp/kills_out.txt give them.
    See observation 5.
30. CONFIRMED. E:151–154: the close check and the check of W1's report as received (recs 171532 and
    171647, WR §2), and Code's answer (rec 171601).
31. CONFIRMED. E:155–159: rec 171660's four PASS lines (WR §3); the verification (rec 171743) with its
    observation of the folders' times.
32. CONFIRMED. E:160–162: W1''s grant "PI date 2026-12-12" (recv_175780), its kit 7a171644…fec0 (shasum of
    w1p/kit.sha256); `ov_1` adds scripts/n_sessions.py and LOCK-n.md (w1p/steps.sh).
33. CONFIRMED. E:163–175: "checked 250 mutants (+ m00); ALL OK" (rec 175832); 436 of 436, 14 s; lines
    2–13 equal to W1's (`cmp`); 175/175, 34 s; 250 of 250, 3,087 s; 251 = 208 + 20 + 23, 250 = 234 + 16,
    43 = 16 + 27 (jq -n); the ids as w1p/report_w1p.md and w1p/tmp/kills_out.txt give them.
34. CONFIRMED. E:176: W1''s close check, PASS, its recount equal (recv_176216).
35. CONFIRMED. E:177–183: BUG 1, RISK 9, NIT 9 and 20 mutants, "All are expected to SURVIVE"
    (review1/review_w1.md); the dispositions as RR §1.5 gives them; v01–v20 each killed, its expect met.
36. IMPRECISE. E:183–184, "W1''s changes had no blind review of their own: each is review 1's disposition
    or Code's answer, with its case": they also hold D1's draws as constants (E:88–90; reading (2)) and
    the cases added while W1''s mutant list was drafted (w1p/request_w1p.md lines 65–69: b29, b41, w22,
    w16, w20, w17).
    Correction: "W1''s changes had no blind review of their own: each is D1's draws, review 1's
    disposition, one of Code's answers (to W1's close check, to the pod session's observation) or a case
    added while its mutant list was drafted, each with its case, and w01–w23 reach the changes no other
    mutant reaches."
37. CONFIRMED. E:185–201: readings (1)–(12) and the four new in W1', against w1/request_w1.md and
    w1p/request_w1p.md (reading (6)'s "read n's files" is a fair paraphrase).
38. CONFIRMED. E:202–207: the block's items 1 and 2 with Code's defaults: (B), n's bound 1e-4 for (a)'s
    twelve comparisons with (b)–(d) bitwise; (i), the campaign's rel/TAU masked.
39. IMPRECISE. E:208–210, "(B) has W3's wrapper hash and copy them back by the store's own names": the
    block (its lines 104–108) has "the wrapper hashes, in `sha256sum`'s form, the store's files" by "the
    names the store gives them" into the G-TIME-s raw, "and the pod session copies them back blind to
    item 8's folder by that list".
    Correction: "(B) has W3's wrapper hash them by the store's own names and the pod session copy them
    back blind by that list."
40. CONFIRMED. E:210–212: a ruling of (B) on item 1 or (i) on item 2 changes the driver, item 3 does not
    (the block's §4).
41. CONFIRMED. E:213–214: v1.0's names at drv:801.
42. CONFIRMED. E:215–217: the pod session's note (rec 169973, PI date 2026-12-11) and six needs (rec
    170813), whole in WR §5 with Code's two answers (recs 170091 and 170864).
43. CONFIRMED. E:218–228: the chain's form (pod_s3/reply_v1.md, reply_v2.md); the end lines at drv:1181,
    :1285 (exit 4), :1598–1605 (gtime.end), :1009 ("RECORD"), :1062 (PASS and STOP), :726 ("REFUSED
    before") and :738 ("STOP in").
44. CONFIRMED. E:229–231: copyback.sha256 and gtime.end only at an end state; gver refuses without
    gtime.end, exit 2 (the self-test's box cases, WR §2 and §4).
45. CONFIRMED. E:232–237: the outputs and classes (valence_core/s/records.py:121–137's path forms;
    drv:511–518 and :530–534; `gver-trial`).
46. CONFIRMED. E:238–241: copyback (drv:873–884) lists from names, no `.npy`, sorted; drv:1598–1605 writes
    "<sha256>  <path>"; neither the list itself nor gtime.end is in it.
47. CONFIRMED. E:242–243: `git log --format=%h 3c85e72` lists 78cd6eb.
48. IMPRECISE. E:244–246, "whose record has the tokenizer's load 14,719 ms and the decode 264 ms, the
    stage's wall time 18,041 ms and its launch's 78,573 ms": the record holds the two durations; G-VER
    (n)'s entry (RESULTS.md lines 10465–10468) gives the two wall times "Beside them", from its out raw's
    lines 120 and 129.
    Correction: "as G-VER (n) was, whose record has the tokenizer's load, 14,719 ms, and the decode,
    264 ms, and whose entry gives beside them the stage's wall time, 18,041 ms, and its launch's,
    78,573 ms (G-VER (n)'s entry, `fd5d61c`);"
49. CONFIRMED. E:247–252: G-TIME-n's loads, 12,365 and 12,375 ms (7d01b02's entry, RESULTS.md line
    12160); 125,924 ms (the coordinating session's notes, RESULTS.md line 7453); the timing fields as
    built.
50. CONFIRMED. E:253–256: 31 × 2,880 × 5,120 × 4 = 1,828,454,400; 31 × 108 × 5,120 × 4 = 68,567,040;
    20,160 × 31 × 5,120 × 4 = 12,799,180,800 (jq -n; 20,160 capture rows, w1p/raw/selftest_out.txt
    line 405); as pod_s3/reply_v1.md gives them.
51. CONFIRMED. E:257–264: the six needs as recv_170813 lists them; (4)'s refusals as built
    (drv:1044–1045, :1233–1234, :1564–1567).
52. CONFIRMED. E:265–270: the seventh sitting and the second raw of the date; the seat raw's sha256
    (whole), 18,499 bytes, 73 lines.
53. CONFIRMED. E:272–274: §0–§7 as the seat raw's headings (its lines 5, 14, 21, 27, 32, 39, 44, 49); the
    block's 45 lines, twelve items in four sections, and the two phrases.
54. CONFIRMED. E:275–278: Q1 as built; a3708492…d593 as item 1 quotes it.
55. CONFIRMED. E:279–282: Q2's pins at drv:62, :74 and :79.
56. CONFIRMED. E:283–285: drv:85 GTIME_CAP_MS = 28_800_000; drv:111 GTIME_CAP_IN_ENTRY; RESULTS.md line
    349, "**G-TIME-s's cap is 28,800,000 ms,**".
57. CONFIRMED. E:286–290: D1–D4 as built (gtime refuses a folder inside the repository, drv:1565).
58. CONFIRMED. E:291–296: items 8–12 as msg_166073.txt gives them: the seat's default folder; one pod
    start, its hourly price first, its scope the seat's §5 item 2; item 10 in section C; "[yours]".
59. CONFIRMED. E:298–307: WR, 04a7304e…4677, 11,218 lines; §1–§8 as described (headings at WR:44, 132,
    2075, 2122, 4385, 4593, 5266, 10923).
60. CONFIRMED. E:308–311: RR, 9d8cd8cc…b5b2, 6,494 lines; §1–§3 as described; schema.py equal by `cmp`.
61. CONFIRMED. E:314–322: the masks as the heads declare and mask.sed applies; guard-word lines: 2 in WR
    (1423 and 3786, the hashes steps), 0 in RR, by `/usr/bin/grep -c -i -E` with the bracketed pattern;
    commit R's windows raw (15ddd59) names the same file.
62. CONFIRMED. E:325–330: 1,606 calls = 834 + 321 + 275 + 44 + 18 + 9 + 2 + 1 + 1 + 79 + 22 (jq -n), by
    tool over recs 162678–178596.
63. CONFIRMED. E:331–334: guard words in recs 178092 and 178105 only, in a loop's list and a `sed`
    alternation, each output masked first.
64. CONFIRMED. E:335–339: the `cd` at rec 167621 persisted and rec 167628 restored it; the four `find`
    calls (168447; 173464 and 173911; 176093) prune as stated.
65. CONFIRMED. E:340–347: plain `rev-parse` in 13 commands; the eight scoped porcelain statuses at the recs
    named; `cat-file -s` at recs 168918 and 168974 (named files, none under a ckpt or reports path); rec
    166806's `ls-files` beside a narrow include, its 50 output lines all s raws' names.
66. CONFIRMED. E:348: rec 166008's echo label.
67. CONFIRMED. E:349–352: the user's name or its 5-grams in recs 176722, 176816, 176836 and 177240; the
    coordinating session's id prefix in 177240 and 178131, its 5-grams in 176836; this session's and the
    review agent's id prefixes in 177240; by `jq` with `"${HOME##*/}"`, J's basename and msg_166073's
    from= value, none typed. See observation 2.
68. CONFIRMED. E:353–358: memory read by Bash in recs 165446 and 167044 only; the name-only listing (E:355)
    at rec 171427; five Reads with guard-word paths (165857, 167319, 167332; 167506, 168211); the Read at
    rec 170333.
69. CONFIRMED. E:359–361: rec 174420's `awk` named its two outputs among its inputs; TaskStop at rec
    174431; rec 174445 shows 9,021,592,330 and 9,021,572,597 bytes; rec 174451 truncates both by path;
    rec 174470 rebuilds with `-v`.
70. CONFIRMED. E:362–363: rec 169523, 22 "command not found" lines; rerun at rec 169536.
71. CONFIRMED. E:364–365: rec 171427's `shasum -c` from the wrong folder (4 FAILED), rerun from the right
    one; the reader's redirect refused at rec 170950, rerun at rec 170966. See observation 3.
72. NOT CHECKABLE. E:366–367: Code's own text at W1's grant is neither a call nor a message; its correction
    is in w1read/report_w1.md §8, and w1/kit.sha256's sha256 does end bcf3 (shasum, cut).
73. IMPRECISE. E:369–370, "read in 51 commands (named records, the windows raw's sources and this
    account's scan)": 51 commands name the transcript or a `tr_` extract; 22 more (recs 176942–178222)
    name only the `dep_use` or `idx_` extracts, this account's scan (recs 178063–178222) among them;
    51 + 22 = 73 (jq -n).
    Correction: "read in 73 commands by name (named records, the windows raw's sources and this account's
    scan: 51 naming the transcript or a `tr_` extract, 22 only the `dep_use` or `idx_` extracts)"
74. CONFIRMED. E:370–372: seven dry-run calls (169173, 169185, 169344, 173664, 174581, 174639, 175419).
75. FAIL. E:372–374, "`ls-files` 17 times (7 with item 3's exclusions beside `-- .`, …; 10 naming paths,
    …)": by `jq` over the commands' text, 17 invocations: 6 with the exclusions beside `-- .` (164440,
    164557 twice, 165209, 170502, 170622), 1 with them beside a narrow include (166806, E:345–347) and 10
    naming paths (163319, 166241, 167435, 168490, 168503, 168918, 168956, 168974 thrice), none under a
    ckpt or reports folder; 6 + 1 + 10 = 17 (jq -n).
    Correction: "`ls-files` 17 times (6 with item 3's exclusions beside `-- .`, Q-F3's raws excluded
    there by name, as raw (J) rules; 166806, above, beside a narrow include; 10 naming paths, none under
    a ckpt or reports folder)"
76. CONFIRMED. E:374–377: `log --format` 15; `hash-object` 15; `rev-parse <rev>:<path>` 18 (in 13
    commands); `show --name-only` at recs 164155 and 177623; `diff --cached --name-only` at rec 177132;
    `show <rev>:<path>` 79.
77. CONFIRMED. E:377–380: 109 `cd … || exit`, 21 `cd` in a subshell, 3 top-level `cd … &&` (169213,
    176559, 177623); `touch -c` over 20,240 files at rec 169251 (its pruned `find` counted 20240).
78. CONFIRMED. E:380–382: memory otherwise by Read (40) and Edit (41), no Write; the Agent calls at recs
    166849 and 171470; 18 SendMessage calls, all to one session.
79. CONFIRMED. E:382–385: 41 results with guard words as file text, 32 Read views (20 repository, 7
    scratch draft driver, 5 memory) and 9 Bash outputs at the nine recs named.
80. IMPRECISE. E:384–386, "(163457, 163470, 163475, 164440, 164663, 165253 and 167471, greps and reads of
    n's driver and the s package; …)": rec 167471's guard-word line came from its unmasked seven-line read
    of the adapter interface's module, outside n's driver and the s package (its `sed -E "$M"` masks only
    its other prints).
    Correction: "(163457, 163470, 163475, 164440, 164663 and 165253, greps and reads of n's driver and
    the s package; 167471, an unmasked read of the adapter interface's module; 171427, the listing above;
    174606, W1's hashes_out.txt)"
81. CONFIRMED. E:386–390: no `rm` and no network command (rec 178125's match is pattern text); the
    interpreter only in the eight steps named; the three placement calls (162842, 165106, 171660).
82. CONFIRMED. E:391–392: w2/commit/paths.txt lists the four files, the three raws and RESULTS.md;
    expected_status.txt's M and A lines match.
83. CONFIRMED. E:393–397: "Next" follows item 12 and the block's §4; HEAD is 3c85e72 at this check.

### B. The raws

84. CONFIRMED. WR: every §1 row matches shasum and `wc -l`; all 150 fenced blocks equal their sources
    through mask.sed, in order, rebuilt read-only from gen_windows.sh's sequence (commands and outputs
    by rec from idx_use and idx_res, texts between tags from tr_162678 and idx_notif, the eight task
    outputs, files whole): `diff` of the two sha256 lists is empty; the seven sent messages each equal
    their file with one newline added (`cmp`); "NOT EQUAL" occurs 0 times.
85. IMPRECISE. WR:7–8 (tools/windows_head.md line 7), "The coordinating session granted all three on
    `3c85e72` (PI date 2026-12-12; W1 on the PI's routing of 2026-12-11).": W1's grant is dated PI date
    2026-12-11 (recv_170140); the placement's and W1''s are 2026-12-12. WR:132's heading names the
    routing's date and is right.
    Correction: "The coordinating session granted all three on `3c85e72` (W1 PI date 2026-12-11, on the
    PI's routing of that date; the placement window and W1' PI date 2026-12-12)."
86. CONFIRMED. RR: its rows (the brief, 62 lines, ebad8d79…1d31; the report, 435 lines, da420643…28eb;
    the W1 and W1' drafts; the specs, 101 and 50 blocks; the lists, 208 and 251 entries) match shasum,
    `wc -l`, `grep -c` and `jq length`; its 11 fenced blocks equal their sources through mask.sed and the
    agent-id line (`cmp`; the three diffs rebuilt by `diff -u` with the labels); the prompt equals
    brief_v1.md with one newline added.
87. IMPRECISE. RR:10–11 (tools/review_head.md line 10), "The reviewer's hand-back message is as the
    transcript holds it, shown without its two wrapper lines (the first names the subagent)":
    gen_review.sh line 39 keeps only the text between the `agent-message` tags, as RR:100 says, so
    anything outside them is left out as well (departure 2).
    Correction: "The reviewer's hand-back message is the text between its wrapper tags (the first names
    the subagent), as the transcript holds it:"
88. IMPRECISE. RR:593 (tools/review_disp.md line 27), "each command refuses a folder that exists, and the
    wrapper starts the chain on fresh folders.": `gver` refuses only a folder that holds gver.json
    (drv:1044–1045); `site` (drv:1233–1234) and `gtime` (drv:1564–1567) refuse a folder that exists, as
    E:262–263 has it.
    Correction: "`site` and `gtime` refuse a folder that exists and `gver` one that holds gver.json, and
    the wrapper starts the chain on fresh folders."
89. IMPRECISE. RR:629–630 (gen_review.sh line 57), "1b44ea82...4f7e" and "697459b4...a250": the values
    are right (shasum of w1/drafts.sha256 and w1p/drafts.sha256), but the prose has three ASCII dots for
    the 8…4 form's "…".
    Correction: "1b44ea82…4f7e" and "697459b4…a250".
90. CONFIRMED. WR and RR: the other prose statements (the heads' sources and masks, RR's guard-word
    paragraph, RR §2's schema.py note, RR §3's descriptions) are true; each raw holds what its builder
    (read, not run) writes. See observation 6.

### D. The message

91. CONFIRMED. MSG: every claim true and as the entry has it; 0 non-ASCII bytes, no "/", 9 lines, the
    last the co-author line the brief names; equal to w2/commit/msg_w2.txt.

### E. Form

92. CONFIRMED. E: lines ≤118 by the brief's awk count but E:48, 51 and 55 (link-only: 140, 128, 152); no
    tabs; an empty last line; every fill keeps its line ≤118 (items 6–9).
93. CONFIRMED. WR and RR: 300 and 22 fence lines, none open at the end; no line over 118 outside fences;
    no tabs.
94. CONFIRMED. E, WR and RR: hashes in prose as 8…4 or whole, but item 89; E's seven-hex commits (3c85e72,
    36b3992, 78cd6eb, 7d01b02, fd5d61c, and d5d08fa in item 2's quote) resolve by
    `git log --format='%h %s' -n 1`. See observation 7.
95. CONFIRMED. E, WR, RR and MSG: none holds the user's name, J's basename or its first 8 characters, the
    coordinating session's id or its first 8, the review agent's id or its first 8, "toolu_", a time of
    day or an absolute local path; the one email address is MSG's co-author line. By
    `/usr/bin/grep -c -F` with `"${HOME##*/}"`, J's basename and msg_166073's from= value, none typed.
    See observations 4 and 8.
96. CONFIRMED. Guard words: no line in E, RR or MSG; WR's two lines are where E:320–322 says.

## Observations

1. @PARENT@'s form B: fill_w2.sh checks the commit's shape, not that the coordinating session made it or
    that the grant came after it; "on which this commit window was granted" holds only if it did.
2. Recs 176978 and 176983 type the review agent's id whole, as a `jq` select value and a `grep -F`
    pattern (lookup keys, not residue patterns); E:349–352 does not name them.
3. Rec 169213 is a second `shasum -c` from the wrong folder (w1/kit.sha256 run from the sbuild root; its
    first three lines show the failures); E:364's "one" counts rec 171427 alone.
4. WR:693 and WR:728 show the app's saved-output file name, nine characters in the form of the eight
    masked task ids; I did not establish what the app names it by. If by the call's task, the masks miss
    it.
5. E:146–147, "the five FAILs the harness then kept": the harness keeps the first five, and d21 had 2,
    s01 and b21 3 (w1read/tmp/kills_out.txt lines 97, 103, 107; W1's report, WR:1903, uses the same
    words). "the first five FAILs" would read exactly.
6. The heads' tool lists (WR:12–13, RR:7–8) leave out commands the builders also call (cat, wc, tail and
    tr in both; grep in gen_review.sh; head and mkdir in gen_windows.sh). No value depends on it.
7. E:20–21 quote a pod id and a 16-hex identifier from the routing, verbatim; neither is a class the
    brief bars, and d5d08fa's subject names the same pod.
8. WR's 27 lines matching "/tmp/" hold kit-relative paths (`w1/tmp/…`, `$K/tmp/…`, `runs/…/tmp/…`); its
    "~/.bashrc" (WR:4540) is inside the pod session's relayed note; "00:05" and "00:08" (WR:931–933,
    2833) are `ps` elapsed times.

## Commands run, by kind

shasum -a 256 (-c for the two manifests; abbreviations by cut); jq (the extracts and transcript records:
tool_use name, id and input; tool_result content; texts between tags; jq -n for arithmetic); sed -n and
sed -E (the brief's mask and mask.sed); awk (fences, lengths by the brief's count, block extraction);
cut, fold, tr, sort, uniq, wc, head, tail, cat, cmp, diff (plain, -d, -u with labels), printf, echo,
basename, `[ -f ]`; ls (name-only); one find; /usr/bin/grep on named files (guard words only by the
bracketed pattern); git: status --porcelain (bare), ls-files of one named path, log --format (ids,
parents, subjects), show 3c85e72:<path> outside data/, show --name-only of 15ddd59,
rev-parse 3c85e72:<path>, hash-object of named files (no -w).

## Departures

1. Early in this check, printing the whole entry passed the display limit and the app kept that output in
    a file of its own; I did not open it, and read the entry in parts.
2. Comparing RR's hand-back block with rec 171869, I saw that record's text outside its wrapper tags (the
    app's lines around them), beyond the hand-back text the brief lets me read.
3. Tool outputs showed text that my argv never held and this report does not carry: item 3's exclusion
    text, paths in the folders the brief closes to naming (WR's hashes-step lines, Code's commands), the
    user's name and a time of day (an `ls -l` output Code printed), one task id (a TaskStop result), and
    the literal values in mask.sed and gen_review.sh.
4. A name-only `ls` of w1p/ showed the overlay folders' names (not their contents).
5. One `find . -type f` in w1/drafts and w1p/drafts without the ckpt and reports prunes (neither holds
    one).
6. Two `cmp` reads in w2/tools/ (mask.sed and gen_windows.sh, each equal to its frozen copy), a folder
    outside the brief's list.
7. A here-string (`<<<`) fed my block list to a loop; the shell may back it with a temporary file of its
    own.
8. In three commands' `sed` patterns I wrote the adapter folder's path, to mask it in their output; the
    brief says never to name that folder.
These are the departures I know of.

## Code's dispositions

### Report V1, the entry, its raws and the commit message

Each finding was re-checked at its source before it was applied: the entry and the raws by reading, the code by
`diff` against `3c85e72`'s files, the kits' files and records by `jq`, `cmp` and `shasum`, and, for what only it
records, the session's transcript by `jq` over its extracts. The report's line numbers are the freeze's (E, the
entry draft `794b0719…fd38`, 397 lines; WR `04a7304e…4677`, 11,218 lines; RR `9d8cd8cc…b5b2`, 6,494 lines);
those below are the raws as rebuilt (WR `1eaf37fe…205c`, 11,236 lines; RR `7290626e…84cc`, 6,494 lines), and the
entry's changes are named by its bullets. Outside the fences no line of either raw passes 118 characters; neither
holds a tab or a residue, and the guard-word lines are the declared two (WR 1424 and 3787; RR none).

- **Item 17 (NOT CHECKABLE):** applied by removal: the files bullet no longer says that `records.py`'s draft
  equals its committed file; W1's request, whole in WR §2, says so where it applies.
- **Item 72 (NOT CHECKABLE):** no change but the record: Code's text at W1's grant is the transcript's record
  170152, an assistant text block, neither a call nor a message; the bullet now names it.
- **Item 19 (FAIL):** applied as proposed (the files bullet). `diff` of `3c85e72`'s driver against W1''s draft
  gives 2,684 lines added and 33 removed, `diff -u` the same; 168 + 2,684 − 33 = 2,819.
- **Item 75 (FAIL):** applied as proposed (the departures' other classes). By `jq` over the extract of records
  162678–178596: 17 invocations, 6 with item 3's exclusions beside `-- .` (164440, 164557 twice, 165209, 170502,
  170622), 166806 beside a narrow include, 10 naming paths.
- **Items 26, 36, 39, 48, 73 and 80 (IMPRECISE):** applied as proposed: the W1's steps bullet (26: W1's grant,
  record 170140, is dated PI date 2026-12-11); the review bullet (36: W1''s request, its lines 65–69, names the
  six cases); the seat-flags bullet (39: the block's lines 104–108); the durations bullet (48: G-VER (n)'s entry,
  `fd5d61c`, gives the two wall times beside the record's two durations); the departures' other classes (73: the
  22 commands at records 176942–178222; 80: record 167471's guard-word line came from its unmasked read of the
  adapter interface's module).
- **Items 85, 87, 88 and 89 (IMPRECISE):** applied as proposed, in the raws' builders: WR's head (85, WR lines
  7–8: W1's grant PI date 2026-12-11, the placement window's and W1''s 2026-12-12); RR's head (87, RR lines
  10–11: `gen_review.sh` takes the text between the wrapper tags); review 1's disposition 4 (88, RR lines
  593–594: `site` (drv:1233–1234) and `gtime` (drv:1564–1567) refuse a folder that exists, `gver` one that holds
  gver.json (drv:1044–1045)); and the diffs' head (89, RR lines 630–631, `gen_review.sh` line 57: `…` for the
  three dots).
- **Observations:**
  - 1: applied: `fill_w2.sh` takes the base the grant names, its full hash, as its second argument and refuses
    unless HEAD is that commit, so that in both forms the parent line's "on which this commit window was
    granted" rests on the grant's own words, and form B's commit is the one the grant names. The kit's stand-in
    runs (`w2/standin/run2` to `run5`, the last over the kit, the entry draft and the two raws as sent) add n7, a
    grant naming HEAD's parent where HEAD is a notes child: refused at the fill in each. A and B reach VERIFY
    PASS; n1–n6 are refused where run 1 refused them.
  - 2: applied (the departures' identifiers bullet): records 176978 and 176983, the review agent's id whole as a
    lookup key.
  - 3: applied (the departures' `shasum` bullet): two runs from the wrong folder, 169213 and 171427.
  - 4: applied: `mask.sed` masks the name as `<saved-1>` (WR lines 694 and 729); WR's head (lines 24–25) and the
    raws' bullet declare it. It is none of the eight task ids WR masks: mask.sed's eight task-id lines left it.
  - 5: applied: "the expect among the first five FAILs, which the harness then kept" (the W1 bullet). W1's
    report, copied whole in WR as sent, keeps its own words.
  - 6: applied: each head's tool list names every command its builder calls (WR lines 12–13; RR lines 7–8).
  - 7: no change: the pod id and the identifier are the routing's words, quoted verbatim from the block's item 2
    (Q2 (A)'s pins, which the BUILD makes constants); neither is a class the entry bars.
  - 8: no change: as the checker reads them, kit-relative paths, text inside the pod session's relayed note, and
    `ps` elapsed times; none is a local absolute path or a time of day.
- **Departures:** the check's eight, as its report gives them; the entry's values-check bullet carries them. Its
  third led to Code's change (2) below.
- **After the check, Code's own** (no blind check has read these):
  (1) the coordinating session's check of W1''s report (record 179656, PASS with one omission to mend): the W1'
  bullet records it, its omission (b45) already in the entry's list; WR §4 carries the message as it arrived (WR
  lines 4386–4401), read from a one-record extract, `w2/src/tr_179656.jsonl` (`sed -n` of the transcript's line
  179656; `gen_windows.sh`'s `recv_src`), and the raws' bullet names it;
  (2) from the check's third departure (an `ls -l` output in a record it read), Code scanned the stretch's 834
  Bash commands for listings beyond names (`ls` with `-l`, `-t` or `-s`; `stat`; `du`; `df`; `find` with a size
  or time test; `wc -c`): 3 `ls -l`, 1 `du`, 2 `df`, 1 `-mtime` count, 0 `stat`, and `wc -c` in 52 commands, none
  of a ckpt or reports path; the departures account gains a bullet for the long-listing class and a clause for
  `wc -c` in its other classes, and its head says so;
  (3) the fill's base argument and the stand-in's n7 (observation 1);
  (4) the raws' bullet: the rebuilt raws' hashes and WR's line count, and the values-check raw's line now names
  the commit message among the texts checked;
  (5) the commit message's account of W1' (item 91 CONFIRMED it as it stood) now names Code's answers to W1's
  close check and to the pod session's observation, and the cases added with its mutant list, as the entry's
  review bullet does after item 36;
  (6) found while drafting W2's request: `verify_w2.sh` held origin/main equal to the base, which fails in form
  B while the coordinating session's notes commit is not pushed; the fill now records origin/main (3c85e72 or
  the base, or it refuses) and verify holds it unchanged, the commit off it. The stand-in gives each repository
  an origin/main by `update-ref` (no remote) and adds C (form B, origin/main at the notes child) and n8
  (origin/main moved to the commit before verify): run5, eleven scenarios, each as designed.
