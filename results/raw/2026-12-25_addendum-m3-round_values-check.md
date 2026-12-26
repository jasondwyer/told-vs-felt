# ADDENDUM-m3 v0.3, section 2.5's round: the blind values-check of commit (b)'s two entries. PI date 2026-12-25.

*By a subagent of Code's, read-only, given the sources and the rules and no result. It read the entries' draft `558d674c…f1e0`; the entries as
committed hold the fixes below, which Code made and no one re-checked. Its report is quoted whole, as delivered, with three clock
times replaced by `<time>`.*

## What Code did with each point

| Point | What Code did |
|---|---|
| I1, "Declared too" | The entry now says what those lines are, the usage lines and the added case among them, and that Code read them as part of items 1 to 3 and not as the "further line" §2.5 makes a STOP. To the seat with its build read. |
| I2, the hit's texts | The first posting, by hand, is now called what §1's second paragraph calls it, a declared departure from the rule the three texts state. |
| I3, RESULTS.md as an amendment | The entry gives the new analyzer's sha256 in short form, and declared item 4 says why. Checked by tool: no file of commit (b) holds both sha256s in full. |
| I4, the independent read | The entry now says that it read the first build, and that no second reader read the 8 fixes. |
| I5, the stand-ins | The stand-in v2 table is named. |
| I6, "Four texts" | Six, all named. |
| I7, "no function that computes" | "No statement that computes", in both places, here and in the review raw. |
| I8, the leaf counts | The counting rule is stated in both entries. |
| I9, 63 statements | "Its docstring aside" is added. |
| I10, the runs raw's first line | The raw's head now says which runs ended after commit (a). Its sha256 in the entry is the new one. |
| Notes, not counted | All four taken in: this check's own line; the dose note; that LOCK-m-F3 v1.1 is not written yet; the battery file that stood in for the v1 posted output. |

## The report

> BLIND VALUES-CHECK of S/c3/entry.md (84 lines, sha256 558d674c…f1e0) at HEAD 04b2f0c. Read-only; no file written.
> E:n = line n of entry.md. ma:n = line of scripts/m_analyze.py at HEAD. "§" is ADDENDUM-m3 v0.3 unless said otherwise.
>
> RESULT: no FAIL. Every hash, commit id and count agrees with its source; two counts (I8, I9) need their counting rule stated. Ten items are IMPRECISE. I1 to I3 matter most; the rest are small.
>
> IMPRECISE
>
> I1. E:57-59, "Declared too".
>   Entry: the `lock_amendment` field, the check count, the coverage ids and the fixtures are lines §2.5's items "need and do not name".
>   Source: §2.5 does name the field (item 1 (ii); item 3, `binding.lock_amendment`) and the coverage ids (item 2, "each with a coverage id"). Its head makes "a further line the round finds it needs" a STOP to the seat before commit (a). So the entry reads as saying commit (a) holds such lines, without saying why there was no STOP. It also omits two: the usage lines (old ma:30-31) and the added case `v1-unit-lock-amendment` (ma:10934).
>   Fix: "Declared too: lines that carry out items 1 to 3 and that §2.5 gives no line number for: the usage lines, the battery's check count, its Q-F3 fixtures (...), and one added case, the amendment refused on another unit. Code read them as inside the items, not as the further line that §2.5 makes a STOP; the seat rules."
>
> I2. E:46-49, declared 2 (your check 5).
>   The three texts are there and the quotation is exact: ma:3669; `withholding`, ma:4279; PIN-V2-16, ma:4517-4520.
>   Entry: "the first posting, by hand, is not it."
>   Source: §1's second paragraph calls that hand-made first posting "a departure from Step 4's withholding", the rule all three texts state. The entry's reading is Code's, not the addendum's.
>   Fix: "the first posting, by hand, is §1's declared departure from that rule (its second paragraph)."
>
> I3. E:53-54, declared 4, with E:7.
>   True of the code (ma:4142-4151). But RESULTS.md at HEAD already has LOCK-m-F3.md's sha256 in full (lines 11521, 27611, 27640, 27740), and E:7 adds the new analyzer's in full. From commit (b) on, RESULTS.md itself passes as `--lock-amendment`, before v1.1 exists. Among the committed files I may search, and the files going into commit (b), no other has both.
>   Fix: write `c140f654…800d` at E:7 (the full value is in G-ANL-F3.json), or add to item 4: "from this entry on, RESULTS.md is one."
>
> I4. E:41-42, "One independent read of the diff, before commit (a)".
>   Source: the review raw's head says it read the first build, `4f159800…78d4` and `d568d7d6…75c7`. Commit (a) is the second build, with the 8 fixes. I found no record of a second read.
>   Fix: "of the first build's diff; commit (a) is that build with the 8 fixes, which were not read again."
>
> I5. E:38, the command-line run's stand-ins.
>   Entry: a stand-in amendment and a stand-in page. Source: runs raw part 4 also used a stand-in v2 table; without one the reader stops at `--sentences` (its case 3).
>   Fix: "a stand-in amendment, a stand-in v2 table and a stand-in page".
>
> I6. E:55, "Four texts".
>   The four are right: PIN-V2-23 ma:4545-4547, docstring ma:11194-11195, comment ma:11215-11219, `spec` ma:11309. Two more give G-ANL-F3's authority as ADDENDUM-m1 alone: the module docstring (ma:2-3) and the section comment ma:2944.
>   Fix: "Six texts", adding those two, or "At least four".
>
> I7. E:15 and E:25, "No function that computes changed".
>   Source: run_verdicts and run_verdicts_f3 did change, only in statements that refuse or record. E:25 rests the outcomes the chains do not reach on this sentence.
>   Fix, both places: "No statement that computes changed".
>
> I8. E:31 and E:76, leaf totals.
>   647 to 649 and 68 to 68 reproduce only if a list of strings counts as one leaf. Counted by element they are 1,301 to 1,310 and 82 to 82. The added and changed lists hold.
>   Fix: add "(a list of strings counted as one leaf)".
>
> I9. E:15-16, 63 / 56 / 7.
>   By ast the reader has 64 statements, 57 unchanged, 7 changed. The entry leaves out its docstring, while the 468 beside it counts the module's.
>   Fix: "of the reader's own 63, its docstring aside".
>
> I10. The runs raw's first line, "Code's runs before commit (a)".
>   Part 6's m and p self-tests ended at <time> and <time> by file times in S/sel; commit (a) is <time>. mf3's ended before it. The entry's own bullets at E:34-40 are right.
>   Fix: say so in the raw's head, then refill its hash at E:35.
>
> PASS
>
> Hashes and commits (check 1)
> 1. E:2-17: 03972d5f…d613, d347ea0c…5e48 (at af8d1ec and 10a2bbb), c140f654…800d (HEAD), 960f1520…1421.
> 2. E:30-61: c2b87ab6…c08c (superseded copy, equal to HEAD's blob), fcb87dce…61a0, 1db855e3…2d03, d4b8e9b7…e711.
> 3. E:68-83: 8fcc51d2…8ff0, 61119199…b2d3, d3758fc4…7008, d285d776…5604 (equal to HEAD's blob), c877537f…743a.
> 4. Commit ids: 04b2f0c(…044b) is HEAD; its parent af8d1ec commits v0.3; 10a2bbb holds the old blob.
>
> Entry 1
> 5. E:5-7: §2.5 and the PI's item 2; commit (a) changes exactly the two scripts.
> 6. E:1-4: raw has 532 PASS, 0 FAIL. "No Q-F3 file opened" holds as far as the code and the battery's own refusal check show (raw line 455).
> 7. E:9-10: refusal at ma:4152-4156; `--v1-dir` is now an unrecognised argument (runs raw part 4).
> 8. E:11-12: ma:4139-4151; other units refuse the option.
> 9. E:13: both records are in the VERDICTS and NOT-RUN outputs.
> 10. E:14: exactly those three pins changed; `ganl`'s list has ADDENDUM-m3 at ma:11200.
> 11. E:15-16 (check 4): 468 before, 457 the same. The seven are 1 lock check, 4 v1 gate, 2 records.
> 12. E:17-22 (check 3): three chains, 7 files, 4 identical, 3 identical but for exactly the four named fields (raw line 495).
> 13. E:23: 7 planted differences on each of 3 files, 21 in all, each DIFFERENT.
> 14. E:24-25: at most 2 launched per arm; outcomes INDETERMINATE, NULL, NO-READ, NOT-RUN (runs raw part 7).
> 15. E:26: PIN-V2-11's function is byte-identical and passes (raw line 453).
> 16. E:27-29: 525 to 532, 538 to 545, 7 new ids, none gone; item 2 lists six refusals; the three v1 cases sat in one check, which stays.
> 17. E:31-33 (check 2): 2 leaves added, 0 gone, 9 changed, as listed; package and both closure hashes unchanged.
> 18. E:34-36: the clone script excludes Q-F3's and s's closed folders; both baseline artifacts reproduce the hashes of record.
> 19. E:37: null plus 18 mutants, "19 of 19 as expected".
> 20. E:39-40: stops at the campaign file; page untracked and accepted; refused once changed.
> 21. E:42: 15 points, 8 fixed, 7 left or answered; the review says no code defect.
> 22. E:44-45, declared 1: ma:1646-1647, applied to v2 tables; §2.6 says "No completeness bar".
> 23. E:50-52, declared 3 (check 6): mf3 235/0 before, 233 and 2 failing after; m 846 and p 204 both times. Both failures come from LOCK-m-F3.md not naming the new analyzer.
> 24. E:49, E:52: RESULTS.md has no Q-F3 VERDICTS entry; the campaign entry (b449ed6) says COMPLETE.
> 25. E:60-61: exit 0, stderr 0 bytes.
> 26. E:63-64: matches §2.3, §2.5 (6) and the PI's item 6.
>
> Entry 2
> 27. E:66-69: 14/14 and 532/532 (546 PASS lines, 0 FAIL).
> 28. E:70-72: the diff is the pin, the docstring sentence and the comment, nothing else.
> 29. E:73-74: Q-F0's two outputs and the three OLMo NOT-RUN outputs, byte for byte.
> 30. E:76-77: 9 changed: 4 sha256 fields and 5 battery counts.
> 31. E:78-81 (check 7): all three LOCK-p files name d347ea0c…5e48 and d3758fc4…7008 and neither new blob; p's three VERDICTS record the same two. The posting has no lock argument, and its output records both analyzers' sha256s.
> 32. E:82-83: exit 0, stderr 0 bytes.
>
> NOTES, not counted
> - E:62, "in progress", needs its final text before the commit.
> - E:45: the review raw adds that, with the 0.12 flag true, that sentence's dose note belongs on the PI's page too, or PROPOSAL-m §7.5 (c) asks for it at the posting. The entry leaves this out.
> - E:70-71: both p texts name LOCK-m-F3-v1_1-amendment.md, which does not exist yet. The entry does not say so.
> - E:17: the old analyzer's v1 gate was met by a battery file standing in for the posted output. The entry does not say so.
>
> LIMITS AND SLIPS
> - I ran no analyzer, battery or self-test; those results come from the raws and the logs in S.
> - I read your scratch tools and logs in S, beyond S/c3.
> - One `git diff --name-only` ran without the exclusion pathspec and printed only the number 2. Three other git commands named single open files without it. No closed path was listed, opened, hashed or named.
>
> 42 items checked: 32 PASS, 10 IMPRECISE, 0 FAIL.
