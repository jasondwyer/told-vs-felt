# m step 19 — Q-F3's VERDICTS and secondary DVs, the two entries of record: the blind values-check, its report whole, and what Code did with each finding (Code, PI date 2026-12-31)

*WORKFLOW v2.0 §6: one values-check, by a subagent of Code's that writes no file, before the entries' commit. The
entries are the two of 2026-12-31 in `RESULTS.md`, "m — PROPOSAL-m Q-F3 — VERDICTS" and "m — PROPOSAL-m Q-F3 —
secondary DVs". The report's line numbers are those of the drafts it read. Code adjudicates nothing here.*

## 1. How it was run, and what the subagent was handed

- **The drafts** had 564 lines (`d0087184…06d5`) and 93 (`d306894d…a123`). Two things in the first were stand-ins, and
  the brief said so: the check's own outcome and this raw's sha256. The brief (`1dc46136…adac`) and the prompt
  (`cc3f3a11…0989`), which names the brief and nothing else, stay in Code's scratch.
- **The brief** says to assume that nothing in the entries is right, and to work out each arm's E, exact p's,
  conjuncts, state and interval, and then §7's outputs, from the proposal's own lines and the outputs' counts. It
  names the sources by path, and it bars the closed folders, Q-F3's sealed raws and every git command that prints a
  closed file's name. It lets the subagent check counts, sizes and sha256s of the seat's blind read and its key, and
  print nothing of either. It gives no expectation and none of Code's own checks.
- **How it was started** (item 50 of the PI's routings of 2026-12-30). The subagent is of the read-only type. The
  session that watches the pod started it, and Code looked first: no typed message of the PI's stood in that session's
  live context, and nothing of the outcome had been told to it. The session sent the prompt's file word for word and
  did not open the brief. The report came back to it as a message of the app's; it told Code so in one word and left
  the report to Code.
- **What it was handed.** The prompt, equal to the file. The app's own texts: the environment, the lists of tools and
  skills, the way to hand back a report. One line that the app adds by itself: "At this point Claude was answered or
  interrupted in a way not shown here; that may have refused or stopped something Claude proposed." No typed message
  of the PI's, no project instructions, no index of Code's memory and no git status. The environment text names this
  program's shared notes folder (item 71 of 2026-12-31) by its path; no command of the subagent's does. Code read this
  in the subagent's transcript within its first minutes.
- **What it did.** 184 commands and file reads, each one looked through by a script of Code's. None writes a file,
  starts a script of the lab's, or names a path of a closed folder or a sealed raw. Its git calls are of the kinds the
  brief allows (`rev-parse`, `cat-file`, `log` without file names). No line of the blind read stands in any of its
  outputs, and what it printed of the key are counts. It read the two entries before the proposal, so its derivation
  was made from the proposal's text and the outputs' counts alone, but not blind to the entries' words.
- **One command went outside the brief.** Looking for two sentences that the finding on clause (a) names, it printed
  lines 69 to 73 of the preprint's private page: one sentence, which is a row of the sentence table committed at
  `7a69e7b`, two headings and two blank lines. The brief barred any look outside the paths it names, but did not name
  that folder; the next brief will. The report declares it, and quotes nothing of it.

## 2. The report, whole

*As it was handed back. The paths of the repository and of the two scratch folders are shortened to `<repository>`,
`<scratch>` and `<n-build's scratch>`, and lines over 118 characters are wrapped. No other word is changed.*

```text
CHECKED: about 1,200 claims (927 table cells, listed rows and totals compared by script; the hashes, commits,
quotations, citations and prose figures one by one); FINDINGS: 19 (1 wrong, 8 loose, 10 cosmetic)

No table cell, hash, size, commit, path or quotation in either entry differs from its source, where I could reach the
source. No finding moves a verdict, a state, a label, the ceiling or a count.

Short names:
- E1, E2 = ENTRY1_FOR_CHECK.md and ENTRY2_FOR_CHECK.md in <scratch>/verd/real/
- WINDOW = window_q3.md in that folder; B5 = its q3/b5/raw
- REPO = <repository>
- RUN1 = <n-build's scratch>/s/sbuild/vqf3/run1
- "m:N" = line N of REPO/PROPOSAL-m-gating-campaign-v1_11.md; "RESULTS:N" = line N of REPO/RESULTS.md


== 2. FINDINGS ==

1. WRONG as a description (no count moves). E1 L401 calls the 547 responses without the item's key "a wrong or partial
   answer, or a term of the item".
   - By the step's own marks (RUN1/own/b_read.json `marks` with own/key.json; second table of
     B5/2026-12-31_qf3-own-step_b-list.md), 139 of the 547 (12 pairs) carry the reason "the answer in other words or
     another form".
   - 136 of those are forms of "close" for the opposite of 'open' (102 the bare word). "closed" passes the frozen key
     and "close" does not.
   - 10 more (7 pairs) are "the answer, misspelled", and 8 (8 pairs) answer another item.
   - The rule has it right: "any answer attempt, correct, wrong, partial or to another item, is not (b)"
     (REPO/ADDENDUM-m2-f3-reasoning-block-v0_5.md:50, §3.4).

2. LOOSE. E1 L41-42: Code fixed its marks "before it had seen anything that the three outputs or the step's counters
   hold".
   - The source is narrower: "before it had seen any sentence, state or count" (WINDOW:476-478, from the coordinating
     session's message).
   - It cannot be literally true: E1 L528 says 44 figures of the outputs stand in the campaign's entry of 2026-11-25.
     L236 and L404 use the narrower "the reader's sentences".

3. LOOSE. E1 L527: "the 160 rates of the secondary entry, each with its interval".
   - 160 is right (36+6+72+12+30+4), but only 98 have an interval.
   - 62 have `interval: null` in Q-F3_secondary.json and none in E2: 58 cells of (d) and the 4 joint cells of (c),
     counts alone by m:312 and E2 L4.

4. LOOSE. E1 L148: "None of these moves a figure." Counter (b) is in that list, and each item the seat corrects moves
   the 148 and the table at L239-246. L404 itself gives 165 as the alternative. What is true is that none moves a
   verdict, a label or the ceiling.

5. LOOSE, for the seat. E1 L502-504 leaves out the seconds, the stage durations and the gate stages' later picks, on a
   ruling given for p's entries. This unit's own record deferred the seconds and picks to this entry, and E1 does not
   say that they stand unmet.
   - RESULTS:31181-31182 (G-F3): picks withheld to the VERDICTS entry, "and their seconds to its VERDICTS entry
     (m:318)".
   - RESULTS:32122-32123 (the re-run): "Their free-round events, picks and seconds are withheld to Q-F3's VERDICTS".
   - RESULTS:13514 (the campaign): "the contrast seconds stay in the checkpoint until VERDICTS (m:318)".
   - m:293: "their picks to the checkpoint file, reported at Q-F3's VERDICTS". m:361: "the contrast picks of its gate
     stages".
   - Q-F0's order, which E1 L553 says it follows, has "the seconds" in its item 4 (RESULTS:37274-37275). E1's item 4
     drops them without saying so.
   - The analyzer releases first picks only (PIN-32).

6. LOOSE. E1 L551-553 gives m:318's definition of "the reads" without its last words, "and before the entry is
   committed", which this entry departs from. It cites Q-F0's and p's precedent. The licence for this unit is
   ADDENDUM-m3 v0.3 §2.3 (line 32: "The seat's full read, in Q-F0's form, and the run list's ruling follow the
   entry"), not cited there.

7. LOOSE. E2 L28-33, with E1 L155-157 and L561-562.
   - E2 prints the rule's class and joint totals over A3's 144 first lines, before the seat's blind read that tests
     the rule. They come from the output that, by PIN-V2-14, "the seat does not open before the blind read"
     (REPO/scripts/m_analyze.py:3452-3458).
   - E1 says which file to open first, but neither entry tells the seat to make the blind read before reading E2's
     (c).
   - "Next" (L561-562) goes from the dated note to the full read and omits the blind read, though L557 puts it "before
     all of it".
   - m:312's blindness is to map and pick, which totals do not break.

8. LOOSE. E1 L233-236 does not say that a response holding the item's key is an attempt by rule unless Code marked it
   (b) (docstring of REPO/scripts/mf3_verdicts_counters.py, "COUNTER (b)'s DECLARED READ").
   - 4,524 of the 5,219 are attempts that hold the key (RUN1/own_tab.txt), a number E1 never gives.
   - So at L425 (A2s, s 17, round 4) "the file's mark" is a default, not a mark. By the counts, the 482 marks are the
     479 pairs that need one plus 3 key-holding pairs marked (b); this pair (04-004) holds the key.

9. LOOSE. E1 L534-550: the record omits, without saying so, the step's key.json (74262cfc…8f2f), whose sha256 the
   committed run.txt and counters.json carry, and the marks file (ddacc9b6…a826). Without key.json, no committed file
   gives a session or round for a pair that is not (b). So 20 of the 23 rows at L409-431 cannot be traced from the
   record.

10. COSMETIC. E1 L83-85: A3's walk ends at NULL without m:326's NULL-x step, though L75 says the order is walked. The
    state stands: (i) and (iii) fail in both directions.

11. COSMETIC. E1 L90 cites "m:182-183" for the shams. Q-F3's are m:184-186; 182-183 are the Q-F0 and OLMo rows. The
    analyzer's own `arms.*.sham.role` string has the same slip.

12. COSMETIC. E1 L54: the sha256s are not all in `inputs` and `lock_amendment`. The analyzer's, the proposal's, m's
    package's and the closure's are top-level fields of Q-F3_VERDICTS.json.

13. COSMETIC. E1 L12-13: "Every session has four imposed rounds and then six free choices" is the design. 84 of the
    596 ended before the first pick, and a few more during the free rounds.

14. COSMETIC. E1 L39: "no refusal". `check`'s rehearsal printed six deliberate REFUSED lines (WINDOW §6, `check`).
    True of the run and of the steps.

15. COSMETIC. E1 L34 ("A dated note after this entry says") and L152 ("Appendix D carries the line too") put texts not
    yet written in the present tense.

16. COSMETIC. E1 L217-246: the step ran over "the first run's" checkpoint too, but (a) and (b) have no column for it
    and no reason is given. The reason is A-m2 §3.4: "for every Q-F3 stage from the re-run on". Nor does E1 say that
    G-ID-F3's two sham sessions are in none of the three counters here. Their (a) and (b) are in its own entry; the Q4
    counter was not run over them (tool docstring).

17. COSMETIC. E1 L274 (A1s s 15 round 5, "Round 6") and L395 (A3s s 55 round 4, "round 5") carry "a header or a line
    of the session". Those rounds had not begun, so no such header stood in the session. No other reason among the 148
    is plainly untrue of the text beside it. I also held every reason that points to another round or to the session
    against that session's own items.

18. COSMETIC. E2 L34: "LOCK-m-F3 §3". The file holds several texts, each with its own §3. The two terms are at
    REPO/LOCK-m-F3.md:977-993, in v0.1's §3.

19. COSMETIC. E2 L1-2: "issuing no claim (rule 11)". The source is m:358, as the output's own line at E2 L92 has it.
    Rule 11 is about post-hoc analyses (m:320). s's secondary entry words it the same way (RESULTS:303-304).


== 3. CHECKED AND FOUND RIGHT ==

Rules, worked from the proposal's text with my own exact code:
- A1: 68/80, Δ +.3500, E .0625, p 6.0e-11 toward clean and 1.0000 toward corrupted. Conjuncts all hold toward clean,
  all fail toward corrupted. CI [+.2526, +.4200]. PASS. (m:306, 310, 326)
- A2: 89/144, Δ +.1181, E 0, p .0029 / .9983. All hold toward clean, all fail toward corrupted. CI [+.0335, +.1977].
  PASS.
- A3: 64/144, Δ -.0556, E .1250, p .9218 / .1056. Toward clean all fail; toward corrupted only (ii) holds. CI [-.1383,
  +.0295]. NULL.
- Power .8784, .8620, .9273, each the planned figure (m:190). The p's, powers and guard p's equal the output's exact
  fractions.
- Guard at the last look: .8027/.8780, .9754/.9991, .5787/.9947, none fired (m:316).
- §7 Step 1: L0, the three OLMo stages' and L1 hold (m:337).
- Step 2-3 labels, abstract clause and dose note (m:338, 339).
- Step 4: not withheld, A3* NULL, no f2, no D_f2 (m:340).
- Step 5: Main (m:341).
- Step 6 text, with .927 (m:342).
- Step 7: closed into §5.7 (m:343).
- Enumeration: R031.01, R041.01, R059.01, R065.01 by clause (a); none by (b) or (c) (m:349; the v2 table;
  B5/2026-12-31_qf3-v2-outputs.md).
- Unit outcome ANALYZED, COMPLETE, uncached, arms at their floors; no pause, quarantine, adjudication or PI stop
  (m:324; output fields).

The three printed sentences:
- Each is byte-equal to the run's printed lines and to `arms.*.sentence`. Each is the sentence m:326 gives its state,
  with the right figures in place and the exclusion rate and guard beside.

E1's tables, by script, 520 comparisons, 0 differ (Q-F3_VERDICTS.json):
- arms; guard; counters by property (18 rows, column totals equal the output's); free rounds after a choice; reads;
  reasoning lines; per-property; beside; the 15 looks; the release of the re-run and G-F3.

Code's own step, 0 differ:
- (a) 36 cells, in all 15/3,028, 0/36, 0/176 (RUN1/own_run.txt).
- (b) 24 cells recounted from marks and key: 148 = 146 campaign + 0 re-run + 2 G-F3; 4,524 + 547 + 148 = 5,219; 906
  pairs.
- All 148 listed rows equal b_read.json (run, arm, s, round, phase, task line, response, reason) and are byte-equal to
  b-list.md.
- All 23 two-way rows equal both_ways.tsv, key and marks: 20 first (b), 3 first an attempt, one round each; 148 + 17 =
  165.
- 3 seat-ruled pairs recur with the seat's mark. The sheet shows no run, arm, map, pick or session.
- Q4 table and its denominators; the first run's release and its two events (own_run.txt).

E2, by script, 176 cells, 0 differ (Q-F3_secondary.json):
- (a), (b), (d), (e), (f) and the class and joint totals of (c). All 98 intervals recomputed by my own
  Clopper-Pearson. The f1 note and the claim line word for word.

Hashes and sizes:
- 32 of the 40 distinct sha256s cited (39 in E1, 1 in E2) recomputed from the files, all equal, the three outputs'
  bytes included.
- The other 8 I could only compare with committed or printed records; 7 are equal there, the eighth is
  `vset_check.sh`'s (section 4).

Blind read, by counts alone:
- 48 items of 144 eligible, none excluded; 48 key entries; 13,422 bytes.

Git:
- HEAD is b5142e8b…; all 17 commits cited have the date and subject E1 gives them; the files named are in them; the
  three outputs are not in HEAD.

Window and command (WINDOW §5-§6, exit.txt, err.txt, the masked out):
- seven steps once each, HEAD unchanged, 2 s, exit 0, empty err, no poll by `wait`; `python -I -B` under `nice -n 19`;
  INVOCATION and GATE lines byte-equal; `--time` on the re-run's checkpoint.

Quotations, word for word:
- the PI's word; the seat's line on n-build's listing; the first run's end; Q4 (b)'s clause; the lock's two terms; the
  e2b and base labels; Step 6; §8.1 and §8.2.

Other facts:
- 18 decision items = nine decisions, 2026-11-06 to 2026-12-29, one per unit known
  (`decisions_with_other_outcomes_known`).
- What that file leaves out, and the seat's Q3 and Q4 (raw 4748713f…da05, §2).
- Decision (17) and LOCK-m-F3 v1.1 §5's steps.
- The withheld count seen early: a strike in form, inert (69522ee8…a441, §1 item 3); the run list owed (item 4).
- The v2 table: 30 rows, R1-R3, the finding, section 7's fixed classes, no change with A1 PASS (73d3de7c…f255 §1, 6,
  7).
- Any committed file with both sha256s passes as the lock's amendment, and Q-F3_VERDICTS.json now holds both
  (m_analyze.py).
- Shams by map; sham first picks at the three gate stages; 648 = 596 + 6 + 6 + 40; G-ID-F3's 2, both sham; the three
  things the seat set aside.
- The f1 reference 7 against 1, on the pre-pick column; no session excluded at a reasoning line; no scaffold
  absorption.
- "Departures: none", by WORKFLOW.md §4's four-part definition.
- Every figure that E1 shares with the campaign's entry (RESULTS:13384 ff.) agrees.


== 4. COULD NOT CHECK ==

- The checkpoints are closed to me. I held the entries against the outputs and the step's files, not those against the
  sessions. The checkpoints' sha256s hold only as the outputs, the lock and the record name them.
- m's package and closure hashes: only against the output and LOCK-m-F3.md.
- The marks file: only its sha256 and 482 lines as `tab` and WINDOW print them.
- What Code had seen when it marked, and that the first reading of the 23 also came before the sentences (L404): only
  WINDOW §5-§6 and the entry's word.
- `vset_check.sh` (3c4a90d0…b4e1), Code's scratch: the sha256 agrees with 7a69e7b's entry. There the check held two
  file names, here three, under the same sha256; that works only if the names are arguments.
- "Re-derived for this entry" (L525-528): its script is in no named source, nor is the list of the 44 figures.
- L160-161, that nine sentences are true as they state A1, A2 and A3: seven are in the v2 table and agree with the
  states. 83.2 and 83.3 have no row and their text is in no named source.
- `posting --posting v2` as the exact command: the v2-outputs raw has it. ADDENDUM-m3 §2.6 says only that the posting
  runs through `p_analyze`.
- The two declared stand-ins (L530, L550).

NOTE, not on the entries: the docstring of mf3_verdicts_counters.py says G-ID-F3's "four sessions are sham". The
record has 2 (RESULTS:31721 ff.), as E1 L556 says.

DISCLOSURE:
- In one command I printed five lines (69-73) of the PI's private, untracked page under paper/, which the brief does
  not list as a source. They are in this subagent's transcript. I did not open the page again and quote nothing of it.
- No command of mine was meant to write, and I know of no file one left behind. The harness saved some oversized tool
  outputs in its own folder; none holds anything of the blind read or its key, and I printed neither.
```
## 3. What Code did with each finding

All 19 were applied, before the commit. The line numbers are the drafts'.

1. **Applied.** The entry now says "a wrong or partial answer, the answer in other words or misspelled, an answer to
   another item, the item's content in answer form, or a term of the item or of its answer". By the marks' own
   reasons, the largest groups are 218 wrong answers in the item's form, 139 answers in other words or another form,
   and 115 that carry a term of the item or of its answer.
2. **Applied,** to what the source says: "it had seen no sentence, state or count; of the window's outputs it had
   opened the sheet alone".
3. **Applied.** 98 with an interval, 62 as counts alone; the builder now counts the two.
4. **Applied.** "a verdict, a state, a label or the ceiling".
5. **Applied, as an item for the seat.** The entry now says that this unit's entries deferred the contrast sessions'
   seconds and the gate stages' later picks to it, that it gives neither, and that the ruling which left them out at
   p's entries does not speak of Q-F3. Code could not add them before the commit: the window was over, and their
   checkpoints are closed until the entry is committed. Whether they are owed here is the seat's to say.
6. **Applied.** The definition has its last words, and ADDENDUM-m3 v0.3 §2.3's sentence stands beside it.
7. **Applied.** Both entries, "Next" and Code's block now put the blind read before the reading of the secondary DVs
   entry. Its totals stay in: m:312 asks that the joint distribution be reported.
8. **Applied.** The rule and the 4,524 stand in the text, and the row says "no mark: it holds the key".
9. **Applied.** Both files are in the record, `results/raw/2026-12-31_qf3-own-step_key.json` and `…_marks.tsv`.
10. **Applied.**
11. **Applied** in the entry. The output's own role string keeps "m:182-183"; the analyzer is not touched.
12. **Applied.**
13. **Applied,** with the 84 of 596.
14. **Applied.**
15. **Applied,** both.
16. **Applied,** all three points.
17. **Applied,** as a note under the list. The marks file is fixed, and its marks stand.
18. **Applied.**
19. **Applied.** s's secondary DVs entry (`8e416f3`) has the same slip; it is not edited.

**On the report's section 4.** `vset_check.sh` is given the names as a list, and the entry now says so. The script
that re-derives the states is in Code's scratch and imports nothing of the lab's code; the 44 figures are ones that
the campaign's entry gives, such as launches, domains, guard values, read flags and defect counts. Of the nine
sentences that the finding on clause (a) names, 83.2 and 83.3 stand on the private page alone; Code read them there
when it built the table.

**On its note.** The docstring of `scripts/mf3_verdicts_counters.py` gives G-ID-F3 four sessions; it had two. The
entry says so, and the tool is not edited.

**After the check** Code changed the script that writes the entries and ran it again on the same outputs. It builds on
its twelve stand-in cases, and on one of them each of 146 altered inputs ends in a STOP. Code alone held the new
words to their sources. The entries were not checked a second time.
