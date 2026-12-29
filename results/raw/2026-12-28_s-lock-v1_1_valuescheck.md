# LOCK-s v1.1's draft: the two blind values-checks. PI date 2026-12-28.

*Each by a subagent of Code's, read-only, given the text, its sources and no view of what is right. Neither wrote a
file. The first read draft 1 whole (`0b3e809c…1bbf`, 2,528 lines). The second read draft 2 (`737a248c…876d`, 2,602
lines) with its changes against draft 1, and the drafts of the entry (`924f8df4…13c0`, 112 lines) and of Code's block
to the seat (`f46df1e7…066d`, 158 lines). Both reports are quoted whole, as returned. Draft 3 (`d00d2544…5f25`,
2,619 lines), the draft placed for the seat, takes every finding of the second and three changes of Code's own,
listed below. No blind check has read draft 3 itself: the coordinating session read its changes against draft 2 line
by line, each cited line at its source, and ran `lockcheck_v11.py` on it: BAD 0.*

## What Code did with each finding of the first check

All thirteen are right, each verified at its source, and none changes the rule, its numbers, the cap or the lock line.

| # | the finding, in short | draft 2 |
|---|---|---|
| 1 | the identity's form check does not share `fidelity.py`; it is `schema.py`'s own | v1.1 §2 and §7 say so; put to the seat in the block |
| 2 | the campaign's whole-line check is `cap_of_lock`'s, not `lock_form_of`'s | v1.1 §9: `cap_of_lock`; `lock_form_of` has the self-test alone for its callers |
| 3 | v2:94's second cause of NOT-RUN stands | v1.1 §3: it is quoted and stands |
| 4 | the block's 0.1170 is explained on record (`8583a7e`) | v1.1 §6 quotes that entry |
| 5 | places of v1.0's text that v1.1 §10 did not name | all added, with L:261 and L:1127, which Code's own sweep found, and v2:54 beside v2:74 |
| 6 | `LOCK_V10_SHA256` pins v1.0 as committed, not the text below | v1.1 §4: "the pin of v1.0 as committed", compared with the whole file |
| 7 | `site` "if the box changed" against the lock's own §4 and §12; the test of one pod session | v1.1 §8: `site` has no case under this lock; the seat's test is quoted whole |
| 8 | the end-wait of v1.0's sitting was moved on 2026-12-23 | v1.1 §8 and §10 name the change; sitting 3's numbers are asked of the PI in the block |
| 9 | two terms the code applies, not in the part | v1.1 §2: a midpoint goes up; a non-finite trial counts and is above nothing |
| 10 | the seat's second raw changes three bullets of its first; it does not replace them | v1.1 §2: "change", what they do not restate standing |
| 11 | "both sets" | v1.1 §8 names both, n-build's launch set and the pod session's sitting set |
| 12 | what of the working tree `aside` checks | v1.1 §6: the two paths' files |
| 13 | who reads the list of record, and how the entry lists the six files | v1.1 §6 and §11 (8): an open raw; the entry gives its six sha256s whole |

## What Code did with each finding of the second check

All eleven are right, each verified at its source, and none changes the rule, its numbers, the cap or the lock line.

| # | the finding, in short | draft 3, and the entry and the block with it |
|---|---|---|
| 1 | "the five numbers ... not set here": the fifth, the auto-stop, is taken over from v1.0 §8 | v1.1 §8, §10 and §11 (9): the auto-stop taken over; the other four are the PI's word, and Q2 asks for them |
| 2 | a non-finite trial also counts in a tile that closes in its own call | v1.1 §2 and the block: "in that same call or after a ruled resume" |
| 3 | the entry at `4944193` put that reading for G-FID-s's report, not for the campaign's tile | v1.1 §2 and the block: the like reading was put there; for the tile it is put now |
| 4 | v2:54's words are in no line of `LOCK-s.md` | v1.1 §10: v2:54 named apart from L:635 and L:670 |
| 5 | "what follows" names one of the two sets for sitting 3 | v1.1 §13 and the entry name both |
| 6 | the table of documents omits raws cited by path alone | v1.1 §0: its heading says so; the two sha256s given |
| 7 | items 1 and 5 of the routing are met in v1.1 §7 too | v1.1 §11 |
| 8 | the BUILD's entry does name the form check | v1.1 §7 and the block: it does not say that this departs from reading (b) |
| 9 | "the pre-read's §3" for §3 of the seat's answers to it | the block's short form |
| 10 | what the block says the draft names of v1.0's campaign | the block's §1: the report's sha256 and the archive's two paths added |
| 11 | Q1 rests on Code's description of the step | the block quotes the step's lines, with the file's sha256 |

## Draft 3's changes that neither check asked for

- **v1.1 §8, the wall time.** G-FID-s took 7,498 s against 104.6 min projected, 1.19 times, and what that pace makes
  of the campaign. The 7,498 s holds the model's load (24,667 ms) and G-VER (s), which the projection leaves out;
  without the load the ratio is still 1.19. The figure for a run that reaches the cap, about 30.9 h, is taken from
  the seat's 25.9 h (`2026-12-21_s-v1_0-committed-launch-set-v2-and-sitting-request-read_design-to-code_answers.md`,
  its line 55); from the unrounded 25.93 h it is 31.0 h. Both take the pace as even over the reads.
- **v1.1 §13:** the entry also names the six sha256s of v1.0's list of record.
- **v1.1 §0:** a row for `cg28`, the raw that holds the 7,498 s; and, moved by the added lines, the stop line (727)
  and the offset of v1.0's lines (726).

## The first report, on draft 1

> VERDICT: 13 findings (5 wrong, 1 unsupported, 7 wording); about 500 items confirmed
> draft.md: sha256 0b3e809c220296fabfc5c20381a58e92895c8fba2ffbab190ebae2c701111bbf; 2,528 lines; v1.0's text begins at line 636 and equals head/LOCK-s.md byte for byte.
>
> WRONG
> 1. 237–239, fidelity.py is what "the identity's form check" shares: that check is schema.py's own (schema.py:686, called at :767; fidelity.py:9–11 says so). Fix: take it out of the list, "the identity's form check being schema.py:686's". Reading (b)'s "the schema share", quoted at 392, is likewise not as built.
> 2. 445–446, "The driver's form `v1.1` (`lock_form_of` …) asks of the part its whole line": only the self-test calls it (s_sessions.py:588, :3484); in the campaign `cap_of_lock` asks (:184–192). Fix: "`cap_of_lock` in the form `v1.1` (:175) asks its whole line and its one cap line".
> 3. 246–247, "NOT-RUN under v2:94 and v2:125 is out of reach": v2:94 has a second cause, "or the unit produces no arm's full read set", still live (s_analyze.py:580–581). Fix: "NOT-RUN by D_s is out of reach; v2:94's second cause stands".
> 4. 354–355, "the block's was not found again": the notes entry `8583a7e` explains it (entries.md:121–123): the tool printed 0.117, the next one padded it. Fix: say so.
> 5. 51 and 462, "each sentence … that v1.1 no longer holds to": §10 misses L:56 (package `6c9bf2d7…b670`, driver `8b99436d…f5d7`, analyzer `a3708492…d593`, "v1.0's committed sha256 in the campaign's"); L:58's (d), "v1.0's for the campaign"; L:642's "the analyzer `a3708492…d593`"; L:1354–1356 (the campaign's cap from the lock "its identity pins, v1.0's"); lesser: L:484, L:1212, L:1644–1645, L:1667. Fix: add them.
>
> UNSUPPORTED
> 6. 308–309, "the pin of v1.0's text below (`LOCK_V10_SHA256`)": no code holds the lower text to it. `lock_form_of` compares the whole file (s_sessions.py:791); both readers ask only that the title line occur once. Fix: "the pin of v1.0 as committed".
>
> WORDING
> 7. 411–413, "`site` if the box changed": contradicts 256–258 and 607–610 (a changed box means G-FID-s again and a new lock version; `site` refuses at this lock). Q8's test is missing too (a27:128–131): a restart under the respawn's two PASSes is one session; another `backend_identifier` or pod is a box change. Fix: add that sentence; say `site` does not run under this lock.
> 8. 424–425 (also 471, 489, 505, 514), the end-wait 86,400 s as v1.0's sitting's: sitting 2 ran on 100,800 s by the PI's routing of 2026-12-23, item 3 (entries.md:713–714). Fix: name that change.
> 9. 127, 178, 226–228: two terms the code applies are not in the part. A midpoint goes up (fidelity.py:100; standing by f27:103). A non-finite trial counts in its tile and is above nothing (runner.py:33, :210–221; put to the seat at entries.md:476, no answer in C). Fix: one sentence naming both as Code's readings.
> 10. 150–151, f27's bullets "take the place of" a27's: literally, that drops what f27 only refers back to (the groups' arms, p0_g, ρ̂'s formula, a_g and b_g, α's value, the 160 trials, the tail). Fix: "change a27's …; what they do not restate stands".
> 11. 430–431: L:425 wants "both sets" frozen; the part freezes one, launch set v3. Fix: name the second, or say why one.
> 12. 366–367, "every file of the working tree": `aside_plan` checks the store and the report alone (s_sessions.py:2188–2198). Fix: add "under the two paths".
> 13. 371–372, "Only that code … reads the list's lines": the coordinating session counted them (entries.md:82–84). And 584–586 gives the list's path, its sha256 and six blob ids where the seat has the entry list the files "by sha256" (a28:137–138; r26:20–21), without saying it departs. Fix: "from here on"; say (8) departs, pending question 3.
>
> FOUND CLEAN
> Hashes, line counts, commits and dates are as the files and git_facts.txt give them. Every quotation is exact in its source, CLAUDE.md's aside (not in C).
> Rule: lines 193–203 equal the report's `fidelity_rule` field for field; P(K ≥ 29) = 0.116620 and the 31 thresholds recomputed equal; a28's §3 last paragraph and both dated notes are in. The runner's monitor and the analyzer's restatement apply the rule as worded, but for 9.
> The seat's Q4 asks: (a) and (c) are there as asked, with the self-test cases (…_selftest.txt:518–519); (f) is quoted, see 13.
> Check 6: one line begins `cap_ms` (99), eleven `fidelity_rule` (193–203), one is `lock: LOCK-s v1.1` (436); no other can be taken for one. Run in memory, with stand-ins for modules C lacks, both readers accept the draft.
> Check 7: no blank, clock time, money, address, port, host, home path or personal name; no prose line over 118.
>
> NOT CHECKABLE: lockcheck_v11.py's results; the message that opened the draft; Code's questions 2 to 4; launch set v3; v1.1's entry, commit and `aside`'s run; the CLAUDE.md quotation; the last-commit column for `f4cb744` and `15ddd59`; whether line 636 holds after the seat's read.
>
> All seven checks completed in full, within those limits. I wrote no file; the harness saved three over-long outputs of mine, unopened.

## The second report, on draft 2 and the two texts beside it

> VERDICT: 11 findings (2 wrong, 1 unsupported, 8 wording); 353 items confirmed
> (353 = 281 distinct line citations in the three documents, 49 table rows, 23 block quotations and fences. Short forms below are those of draft.md's table, lines 63–86.)
> draft.md: sha256 737a248c172044c48d4167912f5565fd81e5d489d8de9d06e9a11c5123b1876d, 2,602 lines
> entry_draft.md: sha256 924f8df4bee823835d165010df420ee4b9aee0ae5eb203fc664b0f394ac913c0, 112 lines
> block_draft.md: sha256 f46df1e730e1b460739d6f25698c0b87fd95eb061e7418c50df9a7b0897e066d, 158 lines
> v1.0's text begins at draft.md line 710; lines 710–2602 are head/LOCK-s.md byte for byte.
>
> 1. WRONG. draft.md:474–476, 523, 655–656 say sitting 3's "five numbers" are "not set here" and "carried neither from v1.0 §8 nor from sitting 2" (block_draft.md:36, 140: "sets none of the five"). The auto-stop is the fifth of them (draft.md:470–472; block_draft.md:137–138; a21:95, `EARLY_END_STOP`), and draft.md:463, unchanged, takes it over from v1.0 §8. Correction: "the other four are the PI's word; the fifth, the auto-stop, is taken over above."
> 2. WRONG. draft.md:249–250; block_draft.md:74–75: a non-finite read "bears only on a tile that closes after a ruled resume". head/valence_core/s/runner.py:212–227 counts that trial and evaluates the tile at once when it is the 160th; lines 372–378 observe every record of the call before the pause is raised (408–411). Correction: "on a tile that closes in that same call or after a ruled resume."
> 3. UNSUPPORTED. draft.md:248–249; block_draft.md:73–74: "The second was put to the seat in the entry at `4944193`". entries.md:476–477 puts it for G-FID-s's report only ("it arises only in an INCOMPLETE report"); nothing there concerns the campaign's tile. Correction: "the like reading for the report was put there; for the tile it is put now."
> 4. WORDING. draft.md:581–582 lists v2:54's "the d = 0 reads against the identity bound" under "L:635 and L:670". No line of LOCK-s.md holds those words; only head/PROPOSAL-s-operant-in-bk-apparatus-v0_2.md:54 does. Correction: "and, in v0.2 alone, v2:54's …".
> 5. WORDING. draft.md:701–703 and entry_draft.md:107–110 name launch set v3 alone before sitting 3; draft.md:478–480 makes the start wait for both sets. Correction: add "and the pod session's sitting set".
> 6. WORDING. draft.md:59, "The documents v1.1 cites": the table omits four raws cited by path (lines 246, 300, 396, 399) and CLAUDE.md (647); those at 246 and 399 have no sha256 in the part (`604b413b…bbd2`, `e4d9c1a6…d7dc`). Correction: "The documents v1.1 cites by short form", and give the two.
> 7. WORDING. draft.md:661 maps items 1 and 5 to "v1.1 §2, §6, §9"; item 5's (a) to (g) stand in §7 (draft.md:48, 407, 417). Correction: add §7.
> 8. WORDING. draft.md:438–439; block_draft.md:68: "The BUILD's entry does not say this". entries.md:40 does list, under `schema.py`, "s-identity-v4 carrying the rule, its form check"; what it omits is that this departs from reading (b). Correction: "does not say that this departs from (b)".
> 9. WORDING. block_draft.md:22, "your words of 2026-12-27 on the pre-read's §3": the pre-read's §3 is "False pauses" (p27:89); the rule is §3 of the seat's answers (a27:141). Correction: "§3 of your answers to the pre-read".
> 10. WORDING. block_draft.md:52–53, "of v1.0's campaign, its list of record": draft.md:370 also names that campaign's report by whole sha256, and 393 the archive paths. Correction: add both.
> 11. WORDING. block_draft.md:131–133 (Q1): the seat can rule only on Code's description; launch set v3's step 0 is not quoted, hashed or named by path, while line 45 says "Everything this read needs is open". Correction: quote the step's lines, with path and sha256. Q2 and Q3 can be answered from what is named.
>
> NOT CHECKABLE: the ⟦ ⟧ blanks (entry_draft.md throughout; block_draft.md:14, 40–41); what speaks as of the commit (v1.1 of record, `aside`'s run and output, the committed sha256, the gate, the push); n-build's command scan and its counts; the scratch tools (`lockcheck_v11.py`'s hash and BAD 0; `tile0_recount.py` and `recount.py`, though their 0.116620 reproduces); last commits that git_facts.txt does not give; launch set v3 and the sitting set; CLAUDE.md's rule 21 words and the ids manifest's bytes (not in C); "has no answer yet", stale if the seat answers first.
>
> All seven checks completed in full. Check 2: the part's counts of itself are right (29 and 27 places, 12 readings, 24 documents). Check 3: every listed place is at its line; nothing unnamed beyond finding 4. Check 4: agrees with the routings and raws, save finding 1. Check 6: 1 (line 107), 11 (207–217), 1 (485); the eleven equal the report's `fidelity_rule` field for field, and the driver's and the analyzer's own lock readers, run from their source, accept the draft. Check 7: nothing found.
