# LOCK-m-F3 v1.1: the blind values-check of the file and of its log entry. PI date 2026-12-29.

*By a subagent of Code's, read-only, given the two texts, their sources and no view of what is right; it wrote no
file. It read the file to be committed (`7bd93231…e3b9`) and the entry's draft (44 lines, `521d7c66…649e`), before the
commit. In that draft the sentence on this check was a stand-in, named to it as such. The PI's page was hashed and
counted, never printed. The report is whole below, its scratch paths shortened and its lines wrapped; its line numbers
of the entry are that draft's.*

## 1. The checker's report

CHECKED: 66 claims; FINDINGS: 12 (0 wrong, 5 loose, 7 cosmetic)

A claim is one statement of a text, with every hash, count, line and quotation in it. 64 are in list (3). Two more
appear only as findings (2 and 9). Where a finding touches a statement whose facts hold, that statement is also in
(3).

Short names: K and T are the brief's folders. "A-m3" is ADDENDUM-m3 v0.3. "ma" is scripts/m_analyze.py at HEAD
(3d05f82). THE LOCK is `7bd93231…e3b9` and THE ENTRY has 44 lines, both as read today.

(2) FINDINGS

1. ENTRY, lines 22–24. Loose, and the one I would change before the commit.
   - It says of the reader's refusals on this file and the stand-in table: "every one cleared". Two could not clear
     and were not tested: that the amendment is committed at HEAD (ma:4145–4147), and that the v2 table is
     (ma:4167–4169).
   - rehearse.py (lines 64–70, 75) answers "committed" for these two files. Its own output says the real check refuses
     this file today (K/outs/rehearse.txt, line 14).
   - Code's block of 2026-12-26 said so (lines 14–15): "The draft and the stand-in table were taken as committed; the
     real test refuses the draft today". The entry dropped it.
   - Suggested: add "with this file and the table taken as committed".

2. ENTRY, line 5. Loose. "No Q-F3 file was opened": the same entry says the rehearsal read the two input files, which
   are Q-F3's (rehearse.py, lines 78–79). The record's exact form is "No Q-F3 checkpoint, report or outcome was
   opened" (RESULTS.md, line 941). The entry's shorter wording follows A-m3's cost line (line 43).

3. ENTRY, line 14. Loose. "private until the posting" holds for the file, not for all its text. The v2 table's rows
   carry text of it, and that table is committed in the VERDICTS window, before any posting (THE LOCK, line 81; A-m3
   §2.6, line 45). The entry alone lets a reader think nothing of the page is public before the posting. It also drops
   "unless the PI says otherwise" (THE LOCK, lines 78–79).

4. ENTRY, line 30. Loose. "Six texts name ADDENDUM-m1 alone" has no scope. Other texts of ma name it alone too, and
   rightly (for example lines 133, 566, 2010, 4487, 4489). The entry of 2026-12-25 has the scope: "Six texts that give
   `ganl`'s files or G-ANL-F3's authority name ADDENDUM-m1 and not ADDENDUM-m3" (RESULTS.md, lines 999–1001).

5. ENTRY, line 37. Loose, minor. "The posting runs on this round's two blobs, and its output records their sha256s" is
   true of the analyzer's posting. On a hit the first posting is by hand, with no analyzer output (A-m3 §1, line 22;
   the PI's routing of 2026-12-25, item 4, lines 20–21).

6. ENTRY, lines 33–34. Cosmetic. The seat's notes are carried as the seat wrote them, but A-m3 has more of the same.
   - "v0.2" for v0.3 stands a third time, in §4's closing list (line 64).
   - `binding.analyzer_sha256` in §2.5 (3) (line 39) is a top-level field too (the seat's build read, lines 21–22).
   - In §4 step 2 (line 59) only the entry's name is the slip; "v0.1 and v0.2 withdrawn" there is right as written.

7. ENTRY, line 22. Cosmetic. "that stand-in table" points at check_page.py's table. rehearse.py builds its own by the
   same method (its lines 32–47) and does not read the other.

8. ENTRY, lines 41–42. Cosmetic. "(v1.1 §5)" covers the table, the run and the entries. It does not cover "the two
   input files and their `.gitignore` admit"; those are the PI's routing of 2026-12-27, M item 2 (lines 15–17).

9. LOCK, lines 20–21. Cosmetic. "The tool took v1.0's values and line numbers from v1.0's committed text": right for
   the line numbers. The two values of §1's last column are computed from the superseded blobs (gen_v11.py, lines 50,
   55, 57, 145–146), and the tool stops unless v1.0's rows hold them (line 64). Same values, another route than the
   one described.

10. LOCK, lines 51–52. Cosmetic.
   - Of the lines cited for "in the lock's own text", L:846 is the licence's other check, the analyzer's file against
     the stage's identity (valence_core/mf3/stages.py, 347–353). L:848 is the one on the lock's text (387–391).
   - The licence does not "find v1.0's": it looks for the running analyzer's and does not find it, because the lock
     names v1.0's. The conclusion is right.

11. LOCK, line 46. Cosmetic. "m:298" is a line of PROPOSAL-m. The conventions (line 22) define "m §N" and "L:N", not
    "m:N".

12. LOCK, line 81. Cosmetic. "public from that commit": from its push. Pushes follow each commit unless the PI holds
    one (WORKFLOW.md §8, line 70).

Findings 9 to 12 are on lines the seat read in the draft and let stand, and the routing allows no change there but the
preprint row. If anything, they are a dated note.

(3) CHECKED AND RIGHT

THE LOCK (the number after each item number is the text's line)
1. 3: LOCK-m-F3.md is v1.0, committed at a89a4fa; the same blob at HEAD, `fe9518c7…1aa6`.
2. 3–4: its sha256 is the campaign's `lock_sha256`: L:291; A-m3, line 41.
3. 4: the round is 04b2f0c and 5c2efc7; ma moved at 04b2f0c, `d347ea0c…5e48` to `c140f654…800d`.
4. 4–5: the seat's build read let the build stand: the raw it names, line 12.
5. 6–7: draft, read, commit on the PI's word: the routing of 2026-12-26, item 2 (lines 15–17).
6. 7–8: no VERDICTS session before this commit: the routing of 2026-12-25, M item 6 (line 23).
7. 8–9: its own sha256 is in its entry: ENTRY, line 3.
8. 13–15: item 5 is quoted byte for byte: A-m3, line 41.
9. 17–18: the generator ran on 3d05f82 and checks each file against its blob: K/outs/gen.txt; gen_v11.py, 19–23,
   49–54.
10. 18–19: the page is untracked (no index entry, in no commit on any ref) and its row is read from the tree:
    gen_v11.py, 88–92.
11. 19–20: the two "was" values, recomputed from p_analyze.py at af8d1ec and from the superseded copy.
12. 20: §2's four come from the functions named: gen_v11.py, 77–82, 96–97.
13. 22: "v1.0 §N", "L:N" and "m §N" are used as defined.
14. 28: v1.0's sha256 in full.
15. 29: ma's sha256 in full and its git blob id; L:130 and `d347ea0c…5e48`.
16. 30: G-ANL-F3's artifact `03972d5f…d613`, PASS, 532 of 532, on `c140f654…800d`; L:137 and `c2b87ab6…c08c`.
17. 31: A-m3's path and sha256 `960f1520…1421`, the same at af8d1ec; decision (17) is its §1 (line 20).
18. 32: p_analyze.py `61119199…b2d3`, before `d3758fc4…7008`; it runs the posting (PROPOSAL-p v0.2, line 90).
19. 33: G-ANL-p's artifact `8fcc51d2…8ff0`, PASS, naming both analyzers; before `d285d776…5604`.
20. 31–33: v1.0 names none of these three (0 lines of LOCK-m-F3.md).
21. 34: the page's path, `040c5443…4d11`, 6,910 bytes, 93 lines, recomputed: the PI's values; L:118's words.
22. 38–40: the four values equal L:131–134. I recomputed the two packages with my own code from resume.py's definition
    (18 and 15 files), and the closures from the artifact's two closure blocks.
23. 40–41: the reader checks the package and the closure in the lock's text: ma:4139–4141.
24. 43: L:130, L:137.
25. 44–45: L:300–302, L:852; the reader now looks in the amendment: ma:4148–4151.
26. 46–47: L:118; m:298's words; L:9's words; A-m3 §2.6 (line 45).
27. 48: the clause at L:9 and L:317, word for word; decision (17).
28. 49–50: L:144's words; the table at the session's start, before any checkpoint: A-m3, line 45; ma:4159–4163,
    4548–4552.
29. 51–53: the licence refuses a stage on the new analyzer: stages.py, 347–353, 387–391; L:300–302, L:846, L:848.
30. 53: none left to run: the seat's build read, Q4 (lines 79–81).
31. 54–55: the seven lines name `d347ea0c…` or `c2b87ab6…`; apart from L:130 and L:137 no other line of v1.0 does.
32. 55–56: L:700, L:981, L:989 and the 27 rows L:1359–1385 anchor on the old blob's lines. All 27 rows open at those
    lines of 10a2bbb's blob and none at the new blob's. No other line of v1.0 anchors on the analyzer.
33. 56–57: L:1338's words.
34. 54, 58: those lines are in the texts of v0.2 (from L:323) and v0.1 (from L:604 and L:797); no other line of v1.0
    states the `POSTING v1` clause.
35. 62–67: the command's form: ma:27–32, 11414, 11461–11462.
36. 69–70: required, committed at HEAD, naming both sha256s: ma:4142–4151.
37. 71: path and sha256 go to the output's top-level `lock_amendment`: ma:4236.
38. 71–73: known by content, by path in the record: the seat's build read, Q1 (lines 68–72).
39. 74: the campaign's identity is checked against the lock's bytes: ma:2068–2069.
40. 78–79: the routing of 2026-12-25, M item 3 (lines 15–19); A-m3, line 45.
41. 80: re-hashed at each use, other bytes a STOP: A-m3, line 45; the PI's routing of 2026-12-29, item 1 (line 11).
42. 81: the reader requires the table committed: ma:4167–4169.
43. 85–88: the order, the two entries, §2.3's record, one blind values-check: A-m3, lines 32, 62; PROPOSAL-m, line 361
    (§8 step 19).
44. 89: the seat's full read and the run list's ruling: A-m3, line 32.

THE ENTRY
45. 1–3: `7bd93231…e3b9`, 89 lines, 6,944 bytes; a second generation in K/outs gives the same bytes.
46. 3–4: LOCK-m-F3.md is not edited: as 1.
47. 4–5: the path passed as `--lock-amendment`: as 35.
48. 6: the routing, `edc6dbb6…ae19`, and its final path (K/dry2's placement list).
49. 6–7: the words quoted, and GO at item 3: the routing, lines 10, 13, 16.
50. 7–8: it replaces the M line (the routing, line 8); the raw `f866aeeb…04bf`, line 26, has the page "still the
    template".
51. 8–9: item 4 word for word: the routing, line 14.
52. 10–13: the five short sha256s and the page's values.
53. 14–15: untracked; other bytes a STOP: THE LOCK, lines 78–80.
54. 16–18: `d6c7b155…669d`; the read's path and `4748713f…da05`; my own diff gives line 34 alone.
55. 18–19: `dc00a523…599e`; HEAD and origin/main are 3d05f82; the bytes written are THE LOCK's.
56. 20–22: `81e0199f…bd0c`; 12 "ok" of 12; the validator is ma's `table_problems`; no sentence of the page is printed.
57. 22–24: `98f802d6…0895`; stopped at the reader's first use of a checkpoint (ma:4194); three refusals, each for its
    own reason (K/outs/rehearse.txt, lines 7, 9, 11); the copy it ran on is byte-identical to THE LOCK.
58. 25–26: the three sources ask for these notes: the routing of 2026-12-26, item 5; the seat's read, Q5 (lines
    67–68); A-m3, line 61.
59. 27–29: 2 of 235, and why: RESULTS.md, lines 993–995; the seat's build read, lines 79–81.
60. 30–32: the six texts found, three and three: ma:4545–4547, 11215–11219, 11194–11195; ma:2–3, 2944, 11309. The list
    holds ADDENDUM-m3 (ma:11200); PIN-V2-12 names it (ma:4497–4505).
61. 33–35: the seat's four: its build read, lines 87–92; A-m3, lines 37, 39, 45, 59.
62. 36–37: each LOCK-p names both blobs (lines 57–58); PROPOSAL-p v0.2 §4.4 (line 90); the posting's output records
    both sha256s (p_analyze.py, 102–106, 126–131, 197–214).
63. 39–40: the four files are those of K/dry2's placement list and RESULTS.md. In the dry run's RESULTS.md the entry
    is the only change.
64. 41–43: THE LOCK, lines 85–88; the routing of 2026-12-27, M items 2 and 4.

(4) NOT CHECKED, AND WHY
- The `lock_sha256` in the campaign's own checkpoint: the file is closed. The claim rests on L:291 and A-m3.
- ENTRY 13–14, that the page was re-hashed before the generator ran: the values are right now; the saved outputs do
  not show the order.
- ENTRY 5 and 40, that nothing ran on a model or the pod, and "Departures: none": no source I may open.
- ENTRY 27, 2 of 235: a script I may not run; taken from the entry of 2026-12-25.
- The two closures were not re-imported at HEAD, because that reads a file under data/. The generator stops unless
  they recompute at HEAD, and it wrote the file.
- The three tools were read, not run; what they printed is from K/outs.
- rehearse.py's stand-in table holds the page's text, so I did not open it. That it equals check_page.py's table is
  not checked.
- ENTRY 8, "first": the PI's message says "today's block"; whether it was that day's first is not in the sources.
- ENTRY 19: the parent is 3d05f82 only while nothing is committed before this.

BESIDE THE TWO TEXTS, not counted: the PI's routing, which this commit makes public, says in its item 2 how the page
was made, while the page is private until the posting. Code may want the PI's word that the item may be public now.

No file was created, changed or deleted, and no closed folder was listed or opened. The page was only hashed and
counted, and looked up in git by its path.

## 2. What Code did with each finding

None is a wrong value. The entry was corrected on every finding that concerns it; the lock was not edited.

- **1, taken.** The entry says that this file and the stand-in table were taken as committed, which neither was yet.
- **2, taken,** in the record's form: "No Q-F3 checkpoint, report or outcome was opened".
- **3, taken.** The entry says "unless the PI says otherwise", and that the v2 table's rows carry text of the page and
  are committed in the VERDICTS window.
- **4, taken.** The six texts have their scope.
- **5, taken.** The sentence is on the analyzer's posting, with the first posting by hand on a hit beside it.
- **6, taken.** The third "v0.2" and `binding.analyzer_sha256` are named, and step 2's slip is the entry's name alone.
- **7, taken:** "a stand-in table built the same way".
- **8, taken.** The input files and their admit carry their own source.
- **9 to 12, one dated note in the entry; the lock is not edited.** They are on lines the seat read and let stand, and
  the PI's routing allows no change but the preprint row.
- **From the report's part 4:** "first block" is now "earlier block". That the page was hashed before the generator
  ran is the coordinating session's own order of work.
- **Beside the two texts.** Item 2 of the PI's message, on how the page was made, is left out of the public copy at a
  mark in square brackets. The checker read the message whole, so its items 48, 49 and 51 give that copy's sha256 and
  line numbers; the committed raw's are in the entry.

The entry was not given to a second reader after these changes. Code compared it by tool with the draft that was
checked: the changes are the ones above and the sentence on this check.
