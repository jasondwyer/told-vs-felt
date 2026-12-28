# G-FID-s's package, version 2: the blind values-check of its entry. PI date 2026-12-28.

*By a subagent of Code's, read-only, given the sources and no result, in two passes. The first read the draft `2f0e5230…0fec` whole; the
second read the corrected draft, `5b7633a7…598a`, in its changed passages alone. The entry as committed also holds the fixes to the second
pass's doubts and this check's own line: Code checked those against the sources, and no one else has. Both reports are quoted whole, as
delivered, with two folder paths replaced by `<scratch>` and `<repo>`. Version 1's entry, never committed, had two passes of its own (16
findings, then 6, all taken).*

## What Code did with each point

| First pass | What Code did |
|---|---|
| Mismatch 1, the twenty-eight faults | "None on n-build's list" is out: five are on it, and the entry says so. |
| Mismatch 2, the pause's line | "As the campaign's form does" is out. |
| Mismatch 3, "Every table it listed is written" | Rewritten: what is written where, and the six things not computed, each named, for the seat. |
| Mismatch 4, the readings (a) to (h) | (a) to (f) stand as Q4 has them; (g) and (h) are put to the seat. |
| Mismatch 5, the exact comparisons | Both raw counts, above TAU and above TAU/4, are named as float comparisons. |
| Not verifiable | Code checked the quotation against its own transcript. The declared commands are now counted by one scan of every session's transcript (n-build had declared one; the scan finds 40). The rounds' wording is kept: as the report says, it fits round 5's own lines. |
| Doubt, the printed lines | The opening lines and LOAD are named. |
| Doubt, "either end state" | Now "at COMPLETE and at a PAUSE". |
| Doubt, the set's pins | `positions.json` is said to be pinned by the launch manifest alone, and G-VER's decoding of the rendering is named. |
| Doubts, the second computation's reach | The comparison was widened to every value, the runner's own counts among them, run again on all nine runs, and tried with the values changed one at a time. The tiles' tolerance is stated. |
| Doubt, the other three faults | "It does not reach", with what catches each. |
| Doubts, the leftover refusal text, the launch set's names, the tokenizer, "the list of record", the 0.005 | Each is said as it is: the refusal still names two lists; the manifest is made at the commit; the tokenizer had two uses; the mutation passes' item names the lists of `schema.py`; the figure comes from 16,000 pairs. |
| Its two slips | The search is declared in the entry. The heredoc is not a departure. |

| Second pass | What Code did |
|---|---|
| (a) the search and Q-F3's sealed raws | The draft's "so it read no closed file" was wrong and is out. The entry declares that the search opened copies of those raws. |
| (b) the check's own four commands | The two that hold the names are in the entry's count. The two `git grep` calls held the prescribed exclusions only. |
| (c) "one listing", "read", the checkout | The head and the hold lines are reworded, and the checkout is named. |
| (d) the retired list | The entry says where it is still named. |
| (e) the seat's words | Quoted without that cut; the item is marked for the seat. |
| (f) the four runs | Named: three stand-in runs, and the run from end to end that ends at a pause. |
| (g) the readings | The list comes first, then which of them the seat has seen. |

## The first pass's report

> Blind values-check of W/gfrev2/c1/entry.md (342 lines, sha256 2f0e5230…0fec). W = <scratch>; K = W/gfrev2/kit/repo; R = <repo> at 9202fb0.
> Every sha256, line count, byte count, "+n −m" pair, printed position, test tally, trial and record count, fault rate and simulated chance matches its source. Five statements do not.
>
> (1) MISMATCHES
> 1. L282 "Twenty-eight faults of its own, none on n-build's list". Three are on it, the same edit character for character:
>    - N05 = G33 (the rule's rho the group's own); N09 = G52 (the lattice's level above C not strict); N24 = D16 (the tables in the readable folder).
>    - Two more are listed faults written another way: N20 and D13 (the runner check always equal), N27 and R04 (only the sample re-computed).
>    - Sources: W/gfrev2/mymut/run2.py; K/results/raw/2026-12-28_s-gfid-package_mutation.txt:394, 448, 535, 526, 469 (v5), and 657, 714, 798, 789, 732 (v4).
> 2. L163–165, a pause is said on one printed line, "as the campaign's form does". The campaign prints no pause line.
>    - run_campaign prints only `CAMPAIGN END <state> <path> <sha256>` (K/scripts/s_sessions.py:1761). Sitting 2's log ends with that line (R/results/raw/2026-12-24_s-s11-chain-v2_campaign.log:1530).
>    - Pause 0's kind and launch index came from the report file (R/results/raw/2026-12-26_s-step11-pause-0-ruling_design-to-code_answers.md:31). No tracked file outside the closed folders holds a "PAUSE: kinds" line.
> 3. L201–202 "Every table it listed is written", against the next sentence, L203–206 "Not computed".
>    - The pre-read block's §2 lists these: k of n per session within each arm with the Pearson statistic; the design effects; the lattice counts by arm and by kind; each tile's k beside the 0.5 % and 99.5 % points. gfid.py writes none of them.
>    - Source: R/results/raw/2026-12-27_s-gfid-preread_code-to-design.md:76–84.
> 4. L150–151 "Code's readings (a)–(h) … stand as Q4 has it". Q4 rules on (a)–(f) only.
>    - The question's §7 declares (a)–(f). The seat: "(a) to (e) stand. (f) stands and goes further" (R/results/raw/2026-12-27_s-gfid-false-pauses-answers_design-to-code_answers.md:25, 103–112).
>    - (g) and (h) have only the coordinating session's agreement (W/gfrev/chk/mine/messages_to_nbuild.txt:210).
> 5. L140–141 "Every comparison is exact … but the raw count's". The above-TAU/4 count is a float comparison too: `absdiff / scale > schema.TAU4` (K/valence_core/s/gfid.py:224–226).
>
> (2) NOT VERIFIABLE
> - L23–24, the third quotation ("Please build the package's second version …"): in no file I was given. The first two are word for word in messages_to_nbuild.txt:73 and 199.
> - L332–337, the pod session's two and the coordinating session's six declared commands: I have no transcripts. The six add up (2 + 2 + 1 + 1). n-build's one and its admits check are in W/gfrev2/nbuild_long_texts.txt.
> - L251 "after the new check was mended": the raw's headers say round 5 ran "after two of the three checks" and round 6 "after the third". Round 5's own lines count 573 checks, which fits the entry, not the header.
> - L9–10 and L328–330, that nothing ran on the box and no closed record was opened: no file can show it.
>
> (3) DOUBTS
> - L127–133 "Its printed lines": reads as the whole list, but leaves out the STAGE, WEIGHTS, DRIVER, LOCK-s.md, IDENTIFIER, PACKAGE, INPUTS and LOAD lines (run 6's printed lines, K/results/raw/2026-12-28_s-gfid-package_standin-runs.txt).
> - L238 "at either end state": there are three. The self-test covers COMPLETE and PAUSE (selftest raw :358–359); no such check covers CAP.
> - L252–253 "its outputs are pinned, and the coordinating session re-derived them":
>    - positions.json has no pin in the code, only in the launch manifest.
>    - The evidence re-derives the three set files, not the rendering. Its reads check composed ids from the rendering's JSON (L105), and G-VER decoded it.
> - L271–272 "every number of their reports and tables": cmp2.py does not recompute the monitors' `runner`, `runner_expected` and `checks_over_bound`, only `agree`. It takes the tiles' P as equal within 1e-9 relative. By eye, runner_expected matches the recounts in runs 1, 3, 4 and 5.
> - L273–274 "60 drawn from the tables": the draw left out the rows, the largest table (canfail_cmp.py).
> - L284 "The other three its toy cannot show": doubtful for N25 (one group's count in the results line). The toy's biased run should give a pooled count that differs from the valence group's; the self-test just does not compare that line. This is from reading the code (s_sessions.py, `_gfid_cases`), not from a run.
> - L63–64 "every branch on it are gone": the driver still refuses with "one of its two lists" (s_sessions.py:289). Leftover wording, not a branch.
> - L314–317 "in n-build's kit", then ten names: the kit holds nine. The manifest is made at the commit, as L320 says.
> - L330 "the tokenizer alone, for the rendering": L276 has the tokenizer's file also used at G-VER in the end-to-end runs.
> - "The list of record" means the unit list at L243 and the 62 file names at L280 and L318.
> - L174–177: the median-1 figure 0.005 comes from the 16,000-pair run, not the 12,000-pair probes.
>
> (4) COUNT
> About 500 numbers (136 of them positions), 42 distinct abbreviated sha256s and 2 in full, 19 quoted strings (18 found word for word), about 50 file names, 25 files' line counts, 8 byte counts and 8 "+n −m" pairs.
> - Recomputed by me: the fault rates, sums, repeats, midpoints and ties in the stand-in runs, the file digests and the diffs.
> - By `cmp`: the re-run self-test, hashes and set outputs and the three set files equal the commit's. The battery's output differs only in its INVOCATION line (the two paths).
> - L296–313 and part of L323–327 were mostly checked in my earlier rounds and their text is unchanged. This time I re-checked only the pins, the two G-ANL-s.json digests and the volume figure.
>
> HANDLING
> I created and changed no file of yours, and ran no self-test and no model. Two slips:
> - One Python call used a shell heredoc, for which zsh writes a short-lived temporary file.
> - One recursive grep for "second version" over .md and .txt files walked all of W, including scratch copies of the repository. The 20 names it printed show none under a closed folder. Because it was recursive, I cannot rule out that it read .md or .txt files under a closed-folder name in those copies.

## The second pass's report

> Blind check of the second version, changed passages only: W/gfrev2/c1/entry.md (353 lines, sha256 5b7633a7…598a). By words it differs from the first version in 49 places; I checked each against its source.
> W = <scratch>; K = W/gfrev2/kit/repo; R = <repo>.
>
> (1) MISMATCHES
> None. The five earlier ones are corrected rightly. I re-ran cmp3.py on the nine runs: same nine lines as the evidence, the only differences being run 4's planted ones. The four fail3 files say MISSED 0, and their counts cover every value of the report and tables, all 13 plain row columns and 400 flags. For the rows, --fail tests the change inline and never calls the row comparison, so I called it on 1,040 changed row values: none missed.
>
> (2) DOUBTS
> a. L341, "so it read no closed file": my record does not support this for Q-F3's sealed raws. WORKFLOW §3.2 counts "a sealed unit's raws" as blind, and they lie in results/raw, not under a closed folder. My search filtered by file type alone. The 20 names it printed show it went through results/raw in two clones (gt_nolist and gt_user, both now gone). If those held results/raw/*mf3* or *q-f3*, it opened the copies. None is among the names printed.
> b. L343–350, the commands that held the folders' names: none of mine is listed, and I ran four. On 2026-12-27, a `find` over gfrev/chk/head and a Python walk over gfrev/chk/repo, both using the names only to skip such paths. On 2026-12-28, two with your prescribed `git grep` exclusions. The rest agrees with my record: one recursive search over the scratch, .md and .txt only. My other recursive commands over scratch stayed inside gfrev/chk and gfrev2/kit/repo.
> c. L10 says "closed but for one listing"; L337 says "One listing and hashing". WORKFLOW §4 names listing and hashing separately. If the hashed copies included records of s's campaign, "no record of s's campaign was read" (L9, L334) needs the same exception. §4 also asks for the checkout's commit; the passage says only "at HEAD".
> d. L63–65: the list k18 is "gone from the package", with one leftover named. But scripts/s_gfid_set.py still builds it in memory for the sequence check (lines 32, 125–126, 246–254). The self-test also rebuilds its units (selftest.py:1399) and holds its sha256 as a refused word (:1351).
> e. L204–206: the quotation's ellipsis cuts "of Code's pre-read block §2 and of the block's §7 (f)" (the seat's answers on the false pauses, lines 140–141). Those words ask for the very tables from which six things are left out, and the reader cannot see that.
> f. L278, "in each of four runs": this stands under the six stand-in runs, but the fourth is the run from end to end that ends at a pause (fail3_out_pause.txt).
> g. L154–155, "the seat has not been asked: (a) a level is …" can be read as (a) to (h) all unasked. The "further readings, for the seat" (L163) also leave open whether (g) and (h) are now put to it.
>
> (3) LOST OR ALTERED BY MISTAKE
> Nothing. Outside the 49 places every word is the same. No line is over 118 characters; bold marks, backticks and brackets balance in every bullet; the file ends with an empty line.
>
> FILES READ
> - W/gfrev2/evidence: entry_checked_1, cmp3_*, fail3_*, e2e_planted, out2, sim10_16k, set_check_v2, check_pos, reads_check_v2. W/gfid_expect2: cmp3.py, cmp2.py, expect2.py.
> - W/gfrev2/si (six runs) and W/gfrev2/e2e (e2e.py, lines_names.py, three runs); W/gfrev2/ac_reh/set/chain_manifest_gfid_v2.txt; W/gfrev/chk/mine/messages_to_nbuild.txt.
> - K: scripts/s_sessions.py and s_gfid_set.py, valence_core/s/*.py, and the mutation, selftest, standin-runs, set-check and render-check raws. R: WORKFLOW.md and three s-gfid raws of 2026-12-27 (both Code blocks, the false-pauses answers). My own transcript, for a and b.
> I created and changed no file, and ran no self-test and no model.
