# LOCK-s v0.1's commit: blind values-check C1 (report v1)

97 items: 78 CONFIRMED, 10 IMPRECISE, 0 FAIL, 9 NOT CHECKABLE; 13 observations. Brief sha256 cc696dba…e8ce.

## A. The entry (`F/kit/entry.md`)

1. Entry lines 1–5, the head: PROPOSAL-s v0.2 §3 "LOCK-s v0.1", §8 step 7; the seat's read and the PI's routing of
   2026-12-08 ("route as given"); `LOCK-s.md` 665c9a5f…79fe, 1,282 lines; the four raws, the entry and both close
   lines by path; nothing on a model. CONFIRMED: the draft's line 1; the PI block's line 1 and the words file; the
   draft by `shasum` (cut) and `wc -l`; `paths.txt`. The entry's own date: observation 1.
2. Entry line 6, of record until LOCK-s v1.0 at v0.2 §8 step 10. CONFIRMED: the draft's lines 3–4 and its §18
   (line 1261: "10. LOCK-s v1.0 with D_s").
3. Entry lines 7–8: the full sha256, 1,282 lines, 106,229 bytes, at the root beside `LOCK-n.md`. CONFIRMED:
   `shasum`, `wc -l`, `wc -c` of the draft; `git ls-files` lists `LOCK-n.md` and not `LOCK-s.md`.
4. Entry line 8, "(`cmp`-equal; below)". IMPRECISE: nothing below in the entry speaks of `cmp`; the kit asserts it
   at place (commit.sh line 107) and at the gate (line 128). Corrected: "placed byte for byte from draft 1
   (`cmp`-equal at the placement and at the gate)."
5. Entry lines 8–10: from this commit the sha256 is G-TIME-s's `lock_sha256` and G-VER (s)'s record's; the
   campaign runs under v1.0's. CONFIRMED: the seat's raw line 39 ((d)); the PI block's item 2 (d).
6. Entry lines 10–11: the base in full, the coordinating session's notes of 2026-12-06. CONFIRMED: HEAD;
   `git log --format=%cs` gives 2026-12-06; `git show --name-status`: RESULTS.md and three raws.
7. Entry lines 12–14: the routing of PI date 2026-12-08; the seat's §7 with its defaults in brackets; the PI's
   block of eight items; the coordinating session's own order for item 7. CONFIRMED: the PI block's lines 1 and
   7–36; the seat's raw lines 69–87; relay line 63.
8. Entry line 13, "relayed whole by the coordinating session on 2026-12-08". NOT CHECKABLE: the relay carries no
   date (its "my 12-08 verify" dates the verify). Observation 2.
9. Entry lines 14–15: the PI's words " route as given", the record's last line, its leading space kept.
   CONFIRMED: the words file equals relay line 45 by `cmp`; relay line 48.
10. Entry lines 15–19, "Item 1, in the PI's words:" and its quotation. IMPRECISE: the quotation is verbatim (the
    PI block's lines 7–9, re-wrapped; a whitespace-normalized match), but the relay calls the block "the seat's
    block as the PI pasted it", and the entry (line 14), like the close line at R:2441–2452, keeps "the PI's
    words" for " route as given". Corrected: "Item 1 of the PI's block:".
11. Entry lines 21–24: the seat's read (PI date 2026-12-08, the sixth sitting); its path, full sha256, 21,496
    bytes, 87 lines; placed untracked by the seat. CONFIRMED: the seat's raw line 3; `shasum`, `wc -c`, `wc -l`;
    `git ls-files` of the path empty.
12. Entry lines 24–26: the raw goes in the coordinating session's notes commit after this one, by its item-7
    order, as 87e8bcd carried the 12-06 raw; this commit leaves it untracked. CONFIRMED: relay line 63;
    `expected_status.txt`; 87e8bcd's file list.
13. Entry lines 26–29: what the seat read; three scripts of its own, model-free (its §5). CONFIRMED: the seat's
    raw line 3 and line 58 ("three Python scripts"). Observation 3.
14. Entry lines 30–34, Q1: item 1 "[adopt]"; its §0–§2; the quotations; the three values reached on numpy 2.2.6;
    "Nothing differs.". CONFIRMED: the seat's raw lines 7, 32 and 74; the rider raw's printed "numpy 2.5.1".
15. Entry line 34, "The values-checks' three FAILs are "form findings applied in Code's dispositions"."
    IMPRECISE: the seat read two (L1-B's item 45, L2-B's item 94) and adds "as is L3's by the raw's account"
    (its line 32). Corrected: "The values-checks' three FAILs, the two the seat read (L1-B's item 45, L2-B's
    item 94) and L3's by the raw's account, are "form findings applied in Code's dispositions"."
16. Entry lines 35–41, (a): item 2 "[rule as §3]"; its §3 on the draft's §16; both quotations; the cap
    28,800,000 ms, the routing naming no other figure; the campaign's cap v1.0's. CONFIRMED: the seat's raw lines
    34, 36 and 75; the PI block's item 2 (a); relay item 2 (line 58).
17. Entry lines 42–46, (b), and the dated note on line 45 of the 12-06 raw (d0fb33bb…78f8, at 87e8bcd), quoted.
    CONFIRMED: the seat's raw line 37; that raw's line 45 holds `s-identity-v2`; its sha256 by `cut`; 87e8bcd
    adds it.
18. Entry lines 47–48 and 51–54, (c), (e) and (f). CONFIRMED: the seat's raw lines 38, 40 and 41.
19. Entry lines 49–50, (d), "v0.1's committed sha256, this file's,". IMPRECISE: inside RESULTS.md "this file"
    reads as RESULTS.md. Corrected: "G-TIME-s's identity carries v0.1's committed sha256, `LOCK-s.md`'s, as
    `lock_sha256`, …".
20. Entry lines 55–57: where the six go (quoted); the draft's §16 "stands as the readings it declares".
    CONFIRMED: the seat's raw lines 43 and 8.
21. Entry lines 58–60, Q3: item 3 "[commit]" and the one commit's contents. CONFIRMED: the seat's raw line 76; the
    PI block's item 3; `paths.txt`.
22. Entry lines 60–61, "In the window the coordinating session granted on `87e8bcd` after the PI's word and its
    check." NOT CHECKABLE: the grant is not among the sources; it is to come.
23. Entry lines 62–63, 5a: item 4 "[accept]"; its §4; both quotations. CONFIRMED: the seat's raw lines 54 and 77.
24. Entry lines 64–68, step 8: item 5 "[go, as the lock's §18]"; its §5; R:42–48 at 87e8bcd; the list; D_s
    2026-12-31. CONFIRMED: the seat's raw lines 58 and 78; the PI block's item 5; R:42–48; the draft's line 957
    (§13); the 12-06 raw's line 47.
25. Entry lines 69–72, item 6 "[inert]": the six accounts, inert, no strike; the three form notes. CONFIRMED: the
    seat's raw lines 62–67 and 81; the PI block's item 6 names the same six.
26. Entry lines 73–75: item 7 "[route]"; the seat's raw by path in the coordinating session's notes commit, by its
    order; that session's close line on 87e8bcd's entry there. CONFIRMED: the seat's raw line 82; relay line 63.
27. Entry lines 74–76: n-build's close line on this entry goes in that notes commit and there names this commit.
    NOT CHECKABLE: the relay asks Code to say in its request which commit carries it (line 63); the request is not
    among the sources. Item 97.
28. Entry line 77, push: item 8 "[yours]". CONFIRMED: the seat's raw line 85; the PI block's item 8; relay line 64.
29. Entry lines 78–79: the four placed untracked on 2026-12-08 by Code's placement, on the coordinating session's
    word, verified by it the same day. CONFIRMED: the go (`go_placement_1208.txt` line 31; its check script sits
    in a folder named for 2026-12-08); the verify (`verify_placement_1208.txt`: PASS, 38 untracked); relay line 52
    ("my 12-08 verify"). Their sha256 at the gate is the kit's assertion (raws_ok, commit.sh line 129).
30. Entry lines 80–94: the four files' descriptions, links, hashes, lines and bytes. CONFIRMED by `shasum` (cut),
    `wc -l`, `wc -c`: 665c9a5f…79fe 1,282/106,229; 01e3c0e2…7684 311/25,228; 38551bdf…2283 727/38,758;
    380cac5c…4411 3,454/253,774; each description against the file's headings (the block's §1–§5; the rider
    raw's §1–§5 and its printed numpy 2.5.1; the values-check raw's title, V1–V5 and Code's dispositions).
31. Entry lines 95–98: the close lines owed since the routing of 2026-12-06 (that raw's item 7), put here by Q3;
    their subjects; each naming the raw in full, quoting the rulings, its entry's last sub-bullet. CONFIRMED: the
    12-06 raw line 76; the seat's raw line 76; close_B and close_R lines 4–5; anchors 645/647 and 1642/1644.
32. Entry lines 99–100: the block's §5 through record 157394; 5a's entry through its request's sweep at record
    151382. CONFIRMED: `go_placement_1208.txt` line 18 (502 calls ending at record 157394); the seat's raw line
    62; R:384; `report_5a_sent.txt` line 33.
33. Entry line 101, "No blind check has read these lists:". IMPRECISE: this check read them, against Code's own
    listings and counts only. Corrected: "No blind check has read the calls themselves; values-check C1 read
    these lists against Code's own listings and counts:".
34. Entry lines 102–115, 5a's window report: sent 2026-12-06, 39 lines, 7c584f8a…1cd9, checked by the
    coordinating session (87e8bcd's entry); held in no committed file until now; every clause. CONFIRMED: the
    report's lines 33–37; `shasum` (cut), `wc -l`; R:135–136; 7d662bb and 87e8bcd both dated 2026-12-06; neither
    commit's file list holds the report.
35. Entry lines 116–127, the commit window's report: sent 2026-12-06, 162 lines, 45f22ffe…b717; its lines
    135–162; the quotation; every clause. CONFIRMED: the report's lines 135–162; `shasum` (cut), `wc -l`;
    R:112–118; d38c004 and 87e8bcd both dated 2026-12-06.
36. Entry lines 128–136, the rider window's report: 89 lines, 7bc90b33…c4af, its check PASS; records 157395 to
    159888: 261 calls by tool (the eight figures sum to 261) and the 17 after; departures and classes. CONFIRMED:
    the report's lines 70 and 73–86; `go_placement_1208.txt` lines 3 and 18; `sweep_159742.txt` (the 17, the
    last at record 159888).
37. Entry line 128, "sent 2026-12-08". NOT CHECKABLE: no source dates the sending (the report's only date is in a
    raw's file name, 2026-12-07; the go's check folder is named for 2026-12-08).
38. Entry lines 137–140: the span's scope and its 100 calls (42 Bash, 27 Read, 10 Edit, 8 Write, 8 update_plan, 3
    wrap_up, 1 SendMessage, 1 ToolSearch). CONFIRMED: `sweep_159889.txt` to record 160932, by tool; the two acct
    files (49 + 51) give the same eight figures.
39. Entry lines 140–141: five bare `cd`s, each to the repository's root (records 160248, 160275, 160290, 160357,
    160372); every later `cd` in a subshell. CONFIRMED: the listed commands (seven later `cd`s, each in
    parentheses).
40. Entry lines 141–144: the transcript read in 10 commands (the forms named; two sweep runs; the account script
    twice); 5a's report, the relay, the block and the words written into scratch. CONFIRMED: the acct files
    (1 + 9); the listed commands; `F/reports` and `F/src`.
41. Entry lines 144–145, the `find`s, "pruned … names only". IMPRECISE: the five calls with `find` (records
    160091, 160295, 160372, 160462, 160757) prune the guard words (160091 also `overlay*`) but none prunes
    `*/ckpt` and `*/reports`, the form list v2 asks of a find in scratch too; 160462 also ran a depth-2 `find`
    whose `report*` files went to `shasum`, `wc -l` and `grep -n`, and 160757 printed each file's line count.
    Corrected, as a departure: "five calls ran `find` in scratch, each pruning the guard words (one also
    `overlay*`) but none `*/ckpt` and `*/reports` (prune anyway): one with `touch -c` over the scratch (12,542
    files); depth-1 listings of named folders, names only in three calls and with each file's line count in a
    fourth; and, in one of the three, a depth-2 `find` whose `report*` files went to `shasum`, `wc -l` and
    `grep -n`."
42. Entry line 145, "(12,542 files)". NOT CHECKABLE: that output is not among the sources.
43. Entry lines 145–147: reads by `sed -n`, `awk`, `grep` and `cut`; git in item 1's forms: the bare status,
    `git log --format=%H -1`, `git ls-files 'LOCK-*'`. CONFIRMED: record 160248 holds all three (the span's only
    git call; record 160932's match is pattern text) and the listed reads.
44. Entry line 147, "and place.sh's own two". NOT CHECKABLE: `place.sh` is not among the sources.
45. Entry lines 147–148, `mktemp -d` in scratch by the quote check. CONFIRMED: record 160901.
46. Entry lines 148–149, two Write calls refused, nothing written. NOT CHECKABLE: the listing holds no results;
    its order fits (Writes of both close lines at 160811 and 160813, their Reads at 160828 and 160830, Writes
    again at 160836 and 160838).
47. Entry line 149, the memory folder by the Read and Edit tools only. CONFIRMED: its paths occur only in Read and
    Edit inputs (11 records); no Bash command names it.
48. Entry lines 149–151: the user's name in 25 results, 22 in the home folder's paths, 3 outside (the memory index
    by Read; 5a's kit's `lib.sh`, printed twice). CONFIRMED as Code's figures: 11 + 14 = 25, 2 + 1 = 3, 25 - 3 =
    22; `locate_159889_160932` gives 160099, 160303 and 160758 as described (beyond those files, not checkable).
49. Entry lines 151–152, "guard words as file text in 4 (…; three lock files' names listed by `git ls-files`;
    …)". IMPRECISE: 3 + 1 = 4 and `locate` gives 160099, 160258, 160274, 160698, but one is file names, not file
    text. Corrected: "guard words in 4 results, as file text in three (the memory index; two results showing
    RESULTS.md's text) and as names in one (three lock files listed by `git ls-files`)."
50. Entry lines 152–154: no interpreter, no `rm`, no guard word or interpreter's name in any command's text;
    nothing written in the repository but by place.sh. CONFIRMED: whole-line searches of the listing with
    bracketed patterns; Write and Edit targets are the memory folder and scratch; the one repository write is
    place.sh's call (record 160004).
51. Entry lines 137–155, a class left out. IMPRECISE: identifiers in command text as residue patterns, the class
    5a's list declares (R:422; the seat's raw line 67), occur at record 160896 (`draftcheck.sh`'s heredoc: the
    residue pattern, with the user's name and two sessions' id fragments plain) and record 160932 (`acct.sh`'s
    heredoc: the user's name, bracketed). Corrected, after "in any command's text;": "identifiers in command
    text as residue patterns, in two heredocs (records 160896 and 160932: the user's name, plain in one and
    bracketed in the other, and two sessions' id fragments);".
52. Entry lines 154–155, the calls after record 160932 go to the window request's account. NOT CHECKABLE: the
    request is not among the sources.
53. Entry lines 156–158: the six by path; the residual count 0; nothing on a model; no interpreter. CONFIRMED:
    `paths.txt`; the residue pattern finds 0 in the four raws, the three texts and RESULTS.md's lines around the
    three insertions (this check's run); the gate asserts it (commit.sh line 143). Observation 5.
54. Entry lines 159–161, next and not pushed. CONFIRMED: relay lines 63–65; "n-build's on this one" rests on item
    27.
55. The entry's abbreviated sha256s (10 distinct). CONFIRMED: eight are the `cut` forms of the four raws, the
    12-06 raw and the three reports; the other two, in item 1's quotation, are the PI block's figures.
56. The entry's quotations (19 from the seat's raw, one from R:24–250, the words, item 1, the section's name).
    CONFIRMED: each found in its whitespace-normalized source with bold marks removed; the words by `cmp`.

## B. The close lines (`close_B.md`, `close_R.md`)

57. close_B lines 1–3, the head: PI date 2026-12-06, the fifth sitting; PASS stands; the `basis` string stands;
    commit A's list accepted; every departure of commits A and B inert. CONFIRMED: the 12-06 raw lines 3, 7, 8 and
    11.
58. close_B lines 3–6: the raw, full sha256, 28,582 bytes, 81 lines, placed by the seat, committed unchanged at
    87e8bcd. CONFIRMED: `shasum`, `wc -c`, `wc -l`; 87e8bcd's file list; `git rev-parse 87e8bcd:<path>` equal to
    `git hash-object` of the file.
59. close_B lines 6–12: its §1, §2 and §5; the routing (the PI's line for item 5 and "Route as given", verbatim at
    87e8bcd); items 1, 2, 6 and 7 at their defaults; the twin on R's entry. CONFIRMED: the 12-06 raw §1, §2
    items 4–5, §5 and lines 68, 69, 75, 76; the routing raw's lines 3–18.
60. close_B lines 13–19, the recount, every figure and "Nothing differs.". CONFIRMED: the 12-06 raw lines 7,
    18–29 and 31; B's entry R:443, R:493–500, R:504–506 and R:532.
61. close_B lines 20–22. CONFIRMED: the 12-06 raw line 7.
62. close_B lines 23–25: the ruling, quoted; the lock's §7 quotes the string verbatim. CONFIRMED: the 12-06 raw
    line 38; the string as B's entry quotes it (R:525–526) occurs once in the draft, inside §7 (lines 545–658).
    The artifact under `data/` was not read.
63. close_B lines 26–27: commit A's list (routing item 2; §2 item 5); the words quoted; the lock's §7 carries
    them. CONFIRMED: the 12-06 raw lines 39 and 69; `arm_status`'s words occur once in the draft, inside §7.
64. close_B lines 28–32, the departures and form notes. CONFIRMED: the 12-06 raw lines 11, 57, 58 and 75; "not
    departures, as Code reads them" stands in both A's and B's bullets.
65. close_R lines 1–11, the head, the raw and the routing. CONFIRMED: the 12-06 raw lines 3, 8, 11, 24–40, 56
    and 68–76. On "every departure of this entry": observation 4.
66. close_R lines 12–18, the recount and the kills' readings. CONFIRMED: the 12-06 raw lines 24–26 and 31.
67. close_R lines 19–20: kit9's seven readings; the lock's §8 quotes §2's items 1–3 verbatim. CONFIRMED: the 12-06
    raw line 35; the draft's lines 748, 750 and 752 (in §8, lines 659–796), their quote marks stripped, equal
    that raw's lines 35–37.
68. close_R lines 21–24: N1, quoted; the lock's §18 builds the campaign's command "with N1's assertion and C-1
    (c)'s case". CONFIRMED: the 12-06 raw line 36; the draft's line 1266, in §18 (lines 1257–1272).
69. close_R lines 25–29: N2 and kit9's report §4, quoted (routing item 2; §2 items 3 and 6). CONFIRMED: the 12-06
    raw lines 37 and 40; item 2's "[rule as §2]" takes §2 whole.
70. close_R lines 30–38, Code's departures and the form notes. CONFIRMED: the 12-06 raw lines 56 and 75.
71. close_B lines 33–34 and close_R lines 39–40: the lock's commit adds the line; the coordinating session's notes
    entry names it in full. NOT CHECKABLE: the first clause holds by the kit's composition; the notes entry is to
    come. Item 97.
72. The close lines' form against R:2441–2452 and R:1788–1794. CONFIRMED: the bold head "Close (PI date …, the
    seat's read of …, the … sitting …), n-build's: …"; the raw with full sha256, bytes and lines; the sections;
    the routing's items with their brackets; sub-bullets "(routing item N; §N)"; the last sub-bullet in
    R:1788–1794's form ("A commit cannot name its own hash; …").
73. The close lines' quotations (15 from the 12-06 raw, one from the routing raw, one from the draft) and their
    nine distinct abbreviated sha256s. CONFIRMED: each quotation in its normalized source; each abbreviation as
    the 12-06 raw prints it. Widths at most 117 characters, no tab, last lines not blank.

## C. The message (`msg.tmpl.txt`)

74. Message line 1, the subject. CONFIRMED: as items 1 and 14.
75. Message line 3: the full sha256, 1,282 lines, 106,229 bytes; the lock G-TIME-s and G-VER (s) run under; the
    campaign under v1.0's; items 1 to 3. CONFIRMED: the PI block's items 1–3; the seat's raw §3 (a) and (d).
76. Message line 5: the six by path; the four placed on 2026-12-08 and unchanged since; RESULTS.md with the entry
    and both close lines; the seat's raw untracked here, to the notes commit; the base; residual 0; nothing on a
    model; not pushed (item 8). CONFIRMED: items 12, 29 and 53; relay line 63; fill fills `{{BASE}}` (commit.sh
    line 90).
77. The message's form. CONFIRMED: no byte outside space to tilde (`LC_ALL=C`), no slash, one `{{BASE}}`, the
    lock's sha256 on one line, 7 lines ending in a newline, the last line equal to `lib.sh`'s attribution.
78. Nothing in the message contradicts the entry. CONFIRMED: its dates, figures, paths and the seat raw's route
    agree with entry lines 1–11, 24–26, 78–94 and 156–161.

## D. The kit

79. fill (commit.sh lines 43–95) against its header. CONFIRMED: at the base; nothing staged or changed; 39
    untracked; no fill folder; the texts' checks, heads and full hashes once; RESULTS.md HEAD's; the anchors;
    lines 23, 646 and 1643 blank; no entry head inside B's or R's range; the composition, its count, no line
    deleted, only the added lines, each text by `cmp` in place; the message by `sed`; fill.sha256; it writes in
    the kit only.
80. place (lines 97–118). CONFIRMED: at the base; the fill's manifest; nothing staged or changed; 39 untracked;
    the four raws and the seat's raw at their sha256s, untracked (raws_ok calls seat_ok); `LOCK-s.md` absent,
    not a link, untracked; the two copies by `cmp`; the lock's sha256; then " M RESULTS.md" alone, 40 untracked,
    `LOCK-s.md` listed.
81. gate (lines 120–155). CONFIRMED: nothing staged; the tree as place left it; both copies by `cmp`; raws_ok;
    the six staged from `paths.txt`; the staged name-status against `expected_status.txt`; each staged blob
    against `hash-object --path` of its source; every status line untracked or staged clean; 35 untracked;
    seat_ok; the residual count over the staged diff; the message's checks.
82. verify (lines 157–175). CONFIRMED: the fill's manifest; HEAD's parents exactly the base; the paths from the
    base; each committed blob; the lock's sha256; the message by `cmp`; nothing staged or changed; 35 untracked;
    seat_ok.
83. `anchors.txt` and the insertion points. CONFIRMED: lines 22, 434, 645, 647, 1310, 1642 and 1644 equal their
    anchors; 23, 646 and 1643 blank; the entry goes after 23 (before line 24's head, ending in its own blank
    line), the close lines after 645 and 1642, each before the blank line that follows.
84. `expected_status.txt` and `paths.txt` against the PI's item 3 (block lines 20–22) and the relay's item-7
    order. CONFIRMED: A `LOCK-s.md`, M RESULTS.md, A each of the four raws, the same six paths; the seat's raw in
    neither; 39 before (34 + 4 + 1) and 35 after (34 + 1), as `lib.sh` sets them and the relay states.
85. `raws.sha256`. CONFIRMED: `shasum -c`, four OK.
86. `lib.sh`'s constants. CONFIRMED: BASE is HEAD; LOCKSHA the draft's sha256; SEATRAW and SEATSHA the seat's
    raw's path and sha256 (the PI block's line 3); DRAFT and LOCK the PI's item 1's; 39 and 35 the relay's; ATTR
    the message's last line; `kit.sha256` gives the ten kit files at the manifest's hashes.
87. The git forms against list item 1. IMPRECISE (the header's grouping): within item 1: the bare status counted
    in the shell; `log --format` of ids (%H, %P); `diff --name-status`/`--name-only` (with `--cached`,
    `--no-renames`); `ls-files`; `rev-parse <rev>:<path>`; `hash-object`, a digest. Outside item 1's literal
    forms, each declared in the header: `rev-parse :<path>` (line 136), `add --pathspec-from-file`, the commit,
    `diff --cached` as a patch (line 143) and `log --format=%B` (line 167); the header counts `:<path>` among
    item 1's. In `tests.sh`, on stand-in repositories only: `init`, `config`, `add`, `commit` (`-m`,
    `--allow-empty`, `--cleanup=verbatim -F`). Corrected header (commit.sh lines 17–20): "Git: item 1's forms
    (the bare status counted in the shell; log --format of ids; diff --name-status and --name-only; ls-files;
    rev-parse <rev>:<path>; hash-object, a digest); beyond them, rev-parse :<path> for the index's blobs, the
    commit's own acts (add --pathspec-from-file; the commit) and two reads of the commit's own text: the staged
    diff, for the residual count, and log --format=%B, for the message."
88. Could a mode pass on a wrong repository? CONFIRMED, none found: fill, place and gate pin HEAD to the full base
    id; fill pins RESULTS.md to HEAD's blob and seven anchors; the raws by sha256; the counts; verify pins the
    parent, every path, blob and the message. Only a copy of this tree at the base, with the same untracked
    files, would pass.
89. Could a mode fail on the right one, as the relay describes it? CONFIRMED, none found: the residue pattern finds
    0 in the four raws, the texts, the message and RESULTS.md's lines around the insertions; widths at most 117,
    no tab, no placeholder (the message's `{{BASE}}` aside); each full hash once in the entry; the entry ends in
    one blank line and the close lines do not; the stand-in path passed on the same texts. After a failed mode:
    observation 7; what the stand-ins cannot show: observation 8.
90. The stand-in tests: does each case test its label? CONFIRMED: each case builds its label's condition (tests.sh
    lines 51–82) and `out_t2.txt` shows the expected exit and the failing check. Two are refused by an earlier
    check than their condition targets: "second fill" by at_base (the commit moved HEAD), not "the fill ran
    already"; "LOCK-s.md present" by the count (40), not place's existence test. Both verify cases fail at the
    parent check.
91. `out_t2.txt`: 27 as expected, 0 not, in `tests.sh`'s order. CONFIRMED. The refusals no case reaches:
    observation 9.

## E. Consistency

92. Dates. CONFIRMED: the routing's PI date 2026-12-08 and the placement 2026-12-08 in the entry and the message;
    the close lines' PI date 2026-12-06 and the 12-06 raw at 87e8bcd alike in all three; the entry's date:
    observation 1; the relay's: item 8.
93. Counts and figures. CONFIRMED: 1,282 lines, 106,229 bytes and the full sha256 in the entry and the message;
    28,582 bytes and 81 lines in both close lines; 39 and 35 in the kit, as the relay gives them.
94. Names. CONFIRMED: commits R, A and B, the seat, the coordinating session, n-build or Code, draft 1 and
    `LOCK-s.md` used alike in the four texts.
95. Contents. CONFIRMED: the same six paths in the entry (lines 156–158), the message (line 5) and the kit's
    lists; each close line its entry's last sub-bullet, as entry line 98 says.
96. Where the seat's raw goes. CONFIRMED: untracked here, into the notes commit that follows (entry lines 24–26,
    73–74 and 160; message line 5; the kit's seat_ok and its 35).
97. Who names this commit in full. IMPRECISE: entry lines 75–76 say n-build's close line, in the notes commit,
    names it; close_B lines 33–34 and close_R lines 39–40 say the coordinating session's notes entry does. Both
    may hold; the texts give two answers. Corrected (entry lines 75–76): "…, each in that notes commit, beside
    the raw they cite; there n-build's close line and the coordinating session's notes entry name this commit in
    full."

## Observations

1. The entry's date, 2026-12-10, is fixed in its head and asserted by fill (commit.sh line 58); a commit on a
   later day needs the head, that check and `kit.sha256` rebuilt.
2. The relay is undated in F. The project memory index loaded into this check's context records the relay to Code
   as of 12-10; if so, entry line 13 should read "on 2026-12-10" (the routing's PI date stays 2026-12-08). For
   Code, from its own record.
3. The seat's raw's head (line 3) says it ran two scripts; its §5 (line 58) lists three. The entry follows §5.
4. close_R line 3, "every departure of this entry is inert": the 12-06 raw's §5 names Code's list in R's entry
   only ("R:1184–1227" at d38c004); R1's and R2's own departures (now R:1575–1578 and R:1588–1591) are not named
   there, though its §0's "commit R's, A's and B's lists … each inert" can be read to cover them. "Code's
   departures in this entry are inert" would rest on §5 alone.
5. Entry line 157, "(and the session's ids)": the pattern holds two sessions' id fragments and the shapes of a
   tool call's and an agent's ids (`lib.sh` line 8's comment); "(and the sessions' ids)" is closer.
6. The residue pattern's `\b` works with this system's grep (BSD grep 2.6.0): on synthetic lines an agent-shaped
   17-character token between spaces matched and the same characters inside a longer word did not. The pattern
   matches the user's name only unspaced; `acct.sh` counts a spaced form too.
7. A mode that fails after its first write blocks its own re-run: fill after its `mkdir` (line 76: "the fill ran
   already", and place finds no manifest); place after its copies (lines 106–110: the count is 40); gate after
   its `git add` (line 130: "something is staged already"). No mode undoes, and an index reset is outside item 1.
   The window's request might say what Code does then.
8. The stand-in repositories carry none of the real tree's hooks, config or attributes, so the tests cannot show
   the commit, its message or `hash-object --path` act the same there; `out_t2.txt` names no kit hash, so its 27
   are tied to the frozen kit by Code's account only.
9. Refusals no case reaches: fill's "the fill ran already", its text checks (placeholder, residual, width, tab,
   the blank last line, the three heads, each full hash once), "the tree's RESULTS.md is not HEAD's" (the tracked
   change check comes first), the blank-line and entry-head checks, and the composition's count, diff and
   position checks; place's at_base, a changed fill, a tracked change, "LOCK-s.md exists", "is tracked", its
   copies' checks and its status after; gate's at_base, fill_ok, a copy changed after place, raws_ok, the staged
   set, the blobs, the status and count after the add, seat_ok, the residual count and every message check;
   verify's fill_ok, paths, blobs, lock sha256, message, tracked change, count and seat_ok.
10. `sweep_160403.txt` ends at record 160919, the call that made it, so it counts 28 Bash calls to 160932; the
    29th is record 160932, the account script's own call. Consistent with the acct files.
11. The entry has no values-check bullet; B's entry (R:554–582) records its check's tally and commits its report
    whole. If this report is committed with the lock, the entry, `paths.txt`, `expected_status.txt`,
    `kit.sha256` and the message change with it.
12. In the values-check raw, the L1 reports' titles say "draft 1" for the draft with HOLEs and L2-A's says "draft
    2" for the filled one (the raw's head names each by sha256); the entry's "draft 1" is the file
    `…_draft-1.md`, as the seat and the PI use it. No change asked.
13. Record 160901's command holds tabs, so in `sweep_159889.txt` it splits into extra fields; a search of the
    command field alone misses its text. This check searched whole lines.

## Commands run, by kind

- Setup: the manifest, 32 of 32 OK from inside F; HEAD the base the brief names; the bare status 39 lines, all
  "?? ", at the start and at the end; RESULTS.md's blob in the tree equal to HEAD's.
- Digests: `shasum -a 256` of named files (`-c` over the manifest and `raws.sha256`), abbreviated by `cut`;
  `git hash-object` of named files.
- Git, item 1's forms: the bare `git status --porcelain`, counted; `git log --format` of ids and commit dates;
  `git rev-parse <rev>:<path>`; `git show --name-status` and `--name-only` of named commits; `git ls-files` of
  named paths.
- Reads: the Read tool on F's files and the brief; `sed -n` on RESULTS.md ranges, named raws and F's files;
  `cat -n`, `cat -et`, `head`, `tail`, `wc -l`, `wc -c`, `cut`, `fold`, `paste`, `od -c`, `cmp`, `sort`, `uniq`,
  `tr`, `awk` and `/usr/bin/grep` on named files; `printf` tests of `\b` on synthetic input; this report's widths
  checked by `awk` from a heredoc. No interpreter; nothing run in F; no write or redirection into a file; no
  network.

## Departures

1. A name-only `ls` of F's parent folder, outside §3.5's scope; it printed two names not among my sources (neither
   read).
2. `awk` line-range reads of RESULTS.md in five calls (entry-head counts; line 24's head; R's entry's sub-bullet
   heads; its close lines' line numbers), where §2 names `sed -n`.
3. RESULTS.md read a few lines past the cited ranges: 1784–1796 and 2437–2454 printed; 20–26, 642–649 and
   1639–1646 counted by the residue pattern, nothing printed.
4. Tool output: the relay's and two placement messages' wrapper lines printed the coordinating session's id; the
   printed `lib.sh` and `draftcheck.sh` showed the residue pattern's identifiers, and `draftcheck.sh` the
   attribution's address.
5. The residue pattern, read from `lib.sh` by `sed`, expanded into `grep`'s argv in two calls (identifiers in
   argv; the command text held the variable only).
6. A zsh slip: one command's unsplit `set -- $p` made three `sed` reads fail; nothing was written; redone with
   explicit line numbers.
7. Uncertain, not departures as I read item 2: `wc -c` of F's report files (scratch); `/usr/bin/grep --version`.
8. Every command's text holds the scratch path, with the home folder's name and this session's id, as the brief's
   own paths do.

# LOCK-s v0.1's commit: n-build's dispositions of values-check C1 (report v1)

C1's report: 97 items (78 CONFIRMED, 10 IMPRECISE, 0 FAIL, 9 NOT CHECKABLE) and 13 observations, on the kit as frozen
for it (the brief's manifest of 32 files). Every finding not CONFIRMED and every observation is disposed of below, in
the report's numbering. "Applied" means the change is in the kit's files as rebuilt after the pass (kit.sha256 named
in the window request); the files C1 read stay frozen as it read them. Code checked each fact a disposition states
against its own record where the report could not.

## IMPRECISE (10), each applied

- **4** (entry line 8): "(`cmp`-equal; below)" → "(`cmp`-equal at the placement and at the gate)", the checker's
  words; the Headline bullet rewrapped.
- **10** (entry line 15): "Item 1, in the PI's words:" → "Item 1 of the PI's block:", the checker's words. The
  coordinating session's relay (its line 53) reads the block against the seat's §7 as "the same eight items, worded
  shorter, the brackets left out but item 8's "[yours]""; " route as given" stays "the PI's words".
- **15** (entry line 34): the three FAILs, in the checker's words: "the two the seat read (L1-B's item 45, L2-B's item
  94) and L3's by the raw's account". The same sentence in n-build's close line on the lock's entry (a draft for the
  notes commit, not in the kit) is changed alike.
- **19** (entry lines 49–50, (d)): "this file's" → "`LOCK-s.md`'s", the checker's words; rewrapped.
- **33** (entry line 101): "No blind check has read these lists:" → "No blind check has read the calls themselves;
  values-check C1 (below) read these lists against Code's own listings and counts:" — the checker's words, with
  "(below)" pointing at the new Values-check bullet.
- **41** (entry lines 144–145, the `find`s): moved from "Other classes" to "Departures", in the checker's words with
  one change of Code's from its own listing: the five calls (records 160091, 160295, 160372, 160462 and 160757) prune
  names that hold three, four or all five of the guard words (all five and `overlay*` in the touch at 160091; all
  five in 160295's first `find` and three in its other four; four in 160372 and 160757; four and three in 160462),
  so "each pruning the guard words" became "each pruning names that hold guard words (three, four or all five of
  the words; the touch also `overlay*`)". None prunes `*/ckpt` or `*/reports`. Code's `find`s before the compaction
  did (records 157882 and 158821, the rider window's span); the lapse runs on into the calls after record 160932,
  declared in the window request's account.
- **49** (entry lines 151–152, the guard words): the checker's words: "guard words in 4 results, as file text in
  three (the memory index; two results showing RESULTS.md's text) and as names in one (three lock files listed by
  `git ls-files`)".
- **51** (a class left out): added after "in any command's text;", each heredoc named, from Code's listing: "record
  160896, `draftcheck.sh`'s: the residue pattern, with the user's name and two sessions' id fragments plain; record
  160932, `acct.sh`'s: the user's name, bracketed". Code's listing confirms the residue pattern in 160896 alone and
  the bracketed name in 160932 alone, so the checker's one parenthesis is split in two.
- **87** (commit.sh lines 17–20, the git forms): the checker's corrected header, word for word. The window request's
  §6 is worded alike.
- **97** (who names this commit in full): entry lines 75–76 → "there n-build's close line and the coordinating
  session's notes entry name this commit in full", the checker's words. Close B's and close R's last lines stand.

## NOT CHECKABLE (9)

- **8** (the relay's date): settled by Code's record. The relay's record in Code's transcript is dated 2026-12-10
  (its date part only), as the coordinating session's own notes record its relay to n-build; the entry said
  2026-12-08, the routing's PI date. Entry line 13 now reads "on 2026-12-10". C1's brief made the same slip ("the
  coordinating session's message of 2026-12-08"); the brief stays frozen as sent.
- **22, 27, 52, 71** (the grant, the commit carrying n-build's close line on the lock's entry, the request's account,
  the notes entry): calls still to come. The window request asks the coordinating session to place n-build's close
  line on the lock's entry, with this report and these dispositions, in its notes commit; if it places them
  elsewhere, the kit changes in a v2 before any call.
- **37** (the rider window's report "sent 2026-12-08"): n-build's notes of that day record the report sent on
  2026-12-08 and the coordinating session's check of it the same day; the entry stands.
- **42** ("12,542 files"): the touch's output at record 160091, by n-build's notes of 2026-12-08; the entry stands.
- **44** ("place.sh's own two"): place.sh's lines 18–19, the bare `git status --porcelain` and
  `git log --format=%H -1`, by Code's `grep` of the file; the entry stands.
- **46** (the two refused Writes): the tool's refusals, read by Code in its record; the entry stands.

## Observations (13)

1. The entry's date is fixed at 2026-12-10: the window request's §10 says a later grant keeps it unless the
   coordinating session asks otherwise, and a change is a v2 of the kit. No change.
2. The relay's date: applied (item 8).
3. The seat's raw's head line says two scripts and its §5 three: the entry now says "(its §5; its head line says
   two)". Raised in the window request for the seat.
4. Close R's "every departure of this entry is inert": its departures bullet now cites the seat's §0 beside §5, in
   the seat's words, "commit R's, A's and B's lists, the eleven subagents', … — each inert, no strike", on which the
   head rests; the head stands.
5. "(and the session's ids)" → "(and the sessions' ids)" in the entry and in the gate's own print (commit.sh).
6. No change. The residue pattern is 5a's kit's. Code counted the user's name with a space, underscore, dot or
   hyphen between its parts in the four raws, the three texts and the message's template: 0.
7. The window request's §4 says what Code does after a failed call: it undoes nothing, resets nothing, and reports
   the tree as it stands; what follows is the coordinating session's. No change to the kit.
8. Applied in part. The tests' output now names the kit it ran on (kit.sha256's sha256, after the kit passes its own
   manifest). The real tree, by item 1's forms and a name-only listing: `git check-attr -a` over the six paths
   prints nothing; `.git/hooks` holds only `.sample` files. The commit and its message form are 5a's window's and
   the commit window's of 2026-12-06, in this repository.
9. Applied: thirteen more cases (23–35 of `tests_v2.sh`): a placeholder, a residual, a wide line, the entry's head,
   close B's head, close R's blank end, the lock's sha256 twice, an entry head inside B's entry, line 646 not blank,
   HEAD moved after the fill, and, after a commit made right, the seat's raw changed, `LOCK-s.md` changed and one
   more untracked file. With cases 12–22 (written before the pass), 35 cases; run t4: 88 checks as expected, each
   refusal at its intended check. Still unreached: the checks a case cannot reach without first failing an earlier
   one (the tree's RESULTS.md against HEAD's after the tracked-change check; `LOCK-s.md` tracked yet absent; the
   staged set and blobs after a clean add), and the composition's own count and position checks.
10. No change: consistent, as the checker says.
11. Applied: the entry's Values-check (C1) bullet. The report and these dispositions are offered for the coordinating
    session's notes commit, not the lock's (the PI's item 3 lists that commit's files).
12. No change asked; none made.
13. Noted: the sweep's field split on commands holding tabs; searches of the listings run on whole lines.

## C1's departures (8)

As its report lists them, for the seat to class; Code adds nothing.
