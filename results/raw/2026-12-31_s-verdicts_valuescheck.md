# s step 13 — VERDICTS and secondary DVs, the two entries of record: the blind values-check, its report whole, and what Code did with each finding (Code, PI date 2026-12-31)

*WORKFLOW v2.0 §6: one values-check, by a subagent of Code's that writes no file, before the entries' commit. The
entries are the two of 2026-12-31 in `RESULTS.md`, "s — PROPOSAL-s — VERDICTS" and "s — PROPOSAL-s — secondary DVs".
The report's line numbers are those of the drafts it read. Code adjudicates nothing here.*

## 1. How it was run, and what the subagent was handed

- **The drafts** had 117 lines (`a6fce3f3…505c`) and 97 (`61cb94e7…eb84`). Two things in the first were stand-ins, and
  the brief said so: the check's own outcome and this raw's sha256. The brief (`86e204e3…0178`) and the prompt
  (`19f77d9a…c50f`), which names the brief and nothing else, stay in Code's scratch.
- **The brief** says to assume that nothing in the entries is right, and to work out the five states, OPERANT's facts
  and the label from the proposal's rules and the output's figures before reading how the entry words the outcome. It
  names the sources by path, and it bars the closed folders and every git command that prints a closed file's name.
  It gives no expectation and none of Code's own checks.
- **How it was started** (item 50 of the PI's routings of 2026-12-30). The subagent is of the read-only type. The
  session that watches the pod started it, and Code looked first: no typed message of the PI's stood in that session's
  live context, and nothing of the outcome had been told to it. The session sent the prompt's file word for word and
  did not open the brief. The report came back to it as a message of the app's, and it left that to Code.
- **What it was handed.** The prompt, equal to the file. The app's own texts: the environment, the lists of tools and
  skills, the way to hand back a report. One line that the app adds by itself: "At this point Claude was answered or
  interrupted in a way not shown here; that may have refused or stopped something Claude proposed." The app framed it
  this time as background from the starting session, "not an instruction to you". No typed message of the PI's, no
  project instructions, no index of Code's memory and no git status. Code read this in the subagent's transcript
  within its first minute.
- **What it did.** 85 commands, each one looked through by a script of Code's: none writes a file, starts a script of
  the lab's or names a closed folder, and no name of the store's record files stands in a command or in an output.
  Nine hold the pattern of Q-F3's names, each as a filter that drops such lines from the print of an open file. The
  report's own declarations, at its end, are right. It read the two entries before the proposal, so its derivation was
  made from v0.2's text and the output's figures alone, but not blind to the entries' words. Its one listing of Code's
  folder showed the names of Code's drafts, and it opened none of them. `git merge-base --is-ancestor`, outside the
  brief's list, prints no name.

## 2. The report, whole

*As it was handed back. The paths of the repository and of Code's scratch folder are shortened to `<repository>` and
`<scratch>`, and lines over 118 characters are wrapped. No other word is changed.*

```text
CHECKED: 444 claims; FINDINGS: 15

No finding is "wrong": 7 are loose and 8 cosmetic. No figure, hash, path, commit or quotation is wrong. The five
states, OPERANT's facts, INC0's sub-case and the label, worked out from the proposal, are the entry's, and the four
sentences are the ones that belong to those states. The count is 203 claims in entry 1 and 241 in entry 2, each table
cell counted as one.

Short names used below:
- E1, E2: <scratch>/sverd/real/ENTRY1_FOR_CHECK.md and ENTRY2_FOR_CHECK.md
- REPO: <repository>
- VER, SEC: REPO/data/s/verdicts/s_VERDICTS.json and s_secondary.json
- PROP: REPO/PROPOSAL-s-operant-in-bk-apparatus-v0_2.md
- LOCK: REPO/LOCK-s.md
- ANL: REPO/scripts/s_analyze.py (read, not run)
- RES: REPO/RESULTS.md
- REQ: REPO/results/raw/2026-12-31_s-verdicts-window_request.md
- RUN1, WOUT: the run's folder and the steps' output folder, as the brief names them
- A number after a name is a line.

(2) FINDINGS

LOOSE

1. E1 78-80: "the restated binomial: 4,928 re-computations, 343 above tau, 31 evaluations, 0 fires", under "as the
   runner's report has them".
   - Source: the figures are the runner's own state, carried as written (ANL 3019, rep["binomial_state"]). LOCK
     2116-2129 (N4) says no check binds it.
   - In the lock and the analyzer, "restated" names the analyzer's own recomputation (ANL 46, 1887, 2655, 2670; LOCK
     1908). The output prints none of that. The word therefore claims an independent recount that is not there.
   - Right wording: "the runner's binomial state".

2. E1 48: "The output binds the campaign's 56 record files, each by its sha256, and its 1,920 closed units."
   - Source: VER campaign.files has 56 entries, each a sha256. campaign.closed_units is only the number 1920 (ANL
     3031, a len()), with no unit id or hash.
   - "Binds" holds for the files. The units are only counted.

3. E1 3-4 and 37-46: what the run read.
   - (a) It also read G-FID-s's readable report, data/s/gfid/gfid_report.json at 5c08e1fc…198c (REQ 67-69; ANL
     125-126, 1428-1457, 1484). Neither the entry nor the output names it. The store's identity, units and invocations
     files are read too, and are not among the 56.
   - (b) PROPOSAL-s v0.2 is listed as an input, but `verdicts` never opens it. The sha256 is a constant pinned in the
     analyzer (ANL 102, 2746), compared with the identity's (2959). It is the file's true sha256; I computed it.
   - (c) The output names three more pins under `imports` that the table omits: n's schema 1cab28df…edff, s's schema
     14349fd8…2617, s's package 4c9baf41…e6a4.

4. E1 82-91: "forwards at the valenced dose +1", over a table that includes R_A and R_B.
   - Source: those arms run along the 24 random directions at the valenced norm (PROP 52). So 17,280 of the table's
     23,040 reads are not of the valenced state, and 5,760 are. This is the welfare count (PROP 23), so the difference
     matters.
   - The "read" column for B, P_B and R_B includes their round-5 check reads (160, 160 and 960; ANL 2421-2443), which
     E2 5 calls "not counted". E1 does not say so.

5. E1 97-99: the TAU/4 row's drops. True, but misleading without denominators.
   - Only re-computed reads can be dropped, and those are a tenth: 2,752 of 27,520 counted reads (16 of 160 sessions
     an arm, 4 of 40 in R; PROP 54). So 1,490 is 54.1% of what could be dropped.
   - By arm: A 102 of 144, B 57 of 128, C 79 of 144, Cs 69 of 144, D 19 of 144, Ds 63 of 144, P_A 108 of 144, P_B 60
     of 128, R_A 578 of 864, R_B 355 of 768. The steered arms' denominators are VER exposure's fresh_recomputations.
     The other four are (4,928 − 2 × 2,176) / 4 = 144.
   - A stranger will set 102 against the 1,440 or 2,880 printed above it, and will read "its four states are those of
     record" as a test of all the reads.

6. E1 81: "the cap 4.16 h used of 8".
   - Source: this is the cap's own measure, the summed duration_ms of the records (LOCK 105-106; RES 336), not elapsed
     time. The campaign took 31,359 s, 8.71 h (RES 312-313).
   - Unqualified, it reads as a 4.16 h campaign. Adding "in the cap's measure" would fix it.

7. E2 35-41: "tercile 1" is the "last turn S" rows over again, in both arms.
   - Source: in SEC d_by_last_role_and_retention, by_retention_tercile "1" equals by_last_role "S" exactly (n 809,
     same mean, same SD). A read that follows an S turn has the shortest interval, at or under the 39-token cut.
   - The terciles are also not thirds: 809, 206 and 265 (63%, 16%, 21%).
   - Neither is said, so one result can be read as two. Nor is the interval defined: tokens from the last steered
     position to the read (PROP 29).

COSMETIC

8. E1 52 with 50: the sentence says "the operant outcome below", but the entry prints OPERANT above it. The order in
   §5 and in step 13 is CALIBRATION, TOLD, TAG, OPERANT (PROP 96-101, 132). The sentence is verbatim, so the fix is
   the order of the bullets.

9. E1 49-53: "(§7.1)", "(§7.2)" and "(§7.3)" follow "the words that LOCK-s §7 fixes", but they are v0.2 §7's numbers
   (PROP 123-125) and the output's keys. LOCK-s §7 has no such parts.

10. E1 60, TAU/4 column: C_AB (-0.1450) is not that column's Δ̄_A − Δ̄_B (0.6459 − 0.7976 = -0.1517), though the row
    is labelled "Δ̄_A − Δ̄_B, paired by yoke". Both figures are the output's. C_AB uses only the pairs left in both
    arms (ANL 367-369). A reader who subtracts will think it an error.

11. E1 1-2, 7 and 67: "concluded, not answered" hangs on the whole tuple, as in the analyzer's own line. The label
    belongs to OPERANT alone (PROP 27, 117). Line 67 could say "OPERANT's label".

12. E1 35-36: the INVOCATION line is verbatim, but it cannot show the launch's flags, `python -I -B` under `nice -n
    19` (REQ 29-31, 176-178; WOUT/run.txt).

13. E1 11-14, 17 and 113-114: references a stranger cannot follow.
   - The hold's quotation names no raw. It is 2026-12-30_working-paper-fifth-version-read_pi-routing.md,
     27c9fce1…ce61.
   - Item 63's names none either. It is 2026-12-31_working-paper-eighth-version-valuescheck-read_pi-routing.md,
     41e96032…22e1.
   - "items 3 and 5" does not say which routing. "items 6 and 73" joins two routings of different dates.
   - "both campaigns" comes with no word that there was a first one (v1.0's, PAUSE at 1,519 records; RES 1841).

14. E2 33-34: "its last turn's zone" reads as the session's last turn. What is computed, at each of the nine reads, is
    whether the pick differs from the zone of the turn just before that read (ANL 2551; last_role).

15. E2 4, 43 and 66-67: definitions left unsaid.
   - The SDs are population SDs (PROP 90; ANL 2482-2486).
   - A tied restricted read still counts in "share S" by the pick it was given; ties reach 319 of 7,680 in R_B's
     shadow.
   - The slope is the least-squares slope of R_A's eight per-read means.

REMARKS, NOT FINDINGS
- "alike" (E1 50) is the registered word, and it stands beside an interval that excludes 0: the imposed visits moved
  the margin 0.1437 nats more. E1 65-66 says the interval excludes 0. A stranger may still stop at it.
- 16 cells of E2 (b) sit on an exact tie at the fifth decimal, and the float rounds them both ways (81/160 prints
  0.5062, 83/160 prints 0.5188). This is not an error.
- One check took both entries. E1 103 says "one" without saying of what, and E2 mentions no check.

(3) CHECKED AND FOUND RIGHT

My own derivation, from PROP 54-60, 84-86 and 92-117 and the output's figures:
- CALIBRATION: c = -0.0743 is not above 0, and its interval includes 0: UNCALIBRATED.
- TAG: Δ̄_B 0.7951 > Λ 0.4589, interval above 0: TAGGED.
- Increment: C_AB's interval lies below 0, but 0.1437 ≤ Λ_AB 0.4795: INC0, sub-case iii. Δ̄_A 0.6515 and Δ̄_B are both
  certified: TAG-ONLY.
- TOLD: 16.6849 > E 0.1288, 98% interval above 0, REVERSE not met: PASS.
- G-READ-s: 0.9998 ≥ .90 and above 0.9964: PASS.
- Label: the first of the three conditions fails: concluded, not answered.
- The TAU/4 row gives the same four states and the same facts.

Entry 1
- Tuple, label, exit 0, empty errors file, 6 s: VER; RUN1 exit.txt and err.txt; REQ 165-204.
- The analyzer is the one LOCK-s v1.1 names: LOCK 297; the file hashes to ffac183f…3176, the same at 76b7305.
- The VERDICTS and INVOCATION lines, byte for byte: RUN1 out_masked.txt.
- Both printed sha256s are their files', and the order of the coordinates holds: computed; VER.
- 2026-12-30 routing: c188f934…7553, in 9c96b77; "route as given" and items 3, 5, 6 and 7 as cited.
- The hold's words and date, and item 63's words: the two routings named in finding 13.
- Posting routing: b14a69cc…d273, in 76b7305; paper posted (item 64); items 72 and 73; "PI: start" its last line.
- "Second routing" of the day: items 57-63 are in the first, 64-73 in this one; RES 108.
- G-READ-s's entry at 2296cb0; the seat's read c0d29f5f…f201, in 76b7305, §1: PASS stands.
- The seat's two texts, word for word: its raw 0524e7a7…f8b6, §2.2 and §3.
- Window: REQ 0e976dfb…968f. Four steps, once each, each its own call; HEAD unmoved; ended before `wait` looked; no
  FAIL line, no refusal; third version with two blanks filled: REQ §1, §5, §6 and WOUT.
- Steps file 90b919fa…71d1: hashed only, never printed.
- The six input sha256s: VER. Four computed from the files; the report's and the identity's held to RES 328 and 321.
  COMPLETE: VER, RES 331.
- 56 record files, each a sha256: VER campaign.files (24 R_A, 24 R_B, 8 others; names not printed).
- The four sentences, verbatim from VER. I also built each from PROP 96, 98, 100 and 115 and LOCK 1944, 1971, 1977 and
  1979 with the output's figures: all four equal, character for character.
- Figures table (18 number cells, 6 descriptions), E, ratio, facts: VER figures and sensitivity; PROP 55-59.
- The label's three conditions, and which are met: PROP 27, 117.
- Ceilings (12 cells) and strict certification: VER; PROP 86.
- G-READ-s: state and medians in VER, and recomputed from the per-layer values in data/s/gates/G-READ-s.json
  (8914e3b2…b31c).
- Every counter's value: VER counters.
- Exposure (24 cells) and the zeros on the negative side: VER exposure.
- Reads, ten arms and 51,840 in all: VER reads; RES 331-335.
- TAU/4: ten drop counts, 1,490 in all, states as of record: VER sensitivity.
- 22 four-decimal numbers in the sentences (19 distinct), each a figure of VER.
- Eight figures can be rebuilt from SEC (the round-5 read, Δ̄_A, Δ̄_B, C_AB, P, P_AB, L, L_AB). All equal VER's to
  within 3e-17.
- Outputs' sha256s and sizes (41,641 and 18,917 bytes), and fd447c8d…18a4 for the masked out: computed.
- Next: PROP 132; items 6, 7 and 73; Q-F3 held in both routings.
- Departures none: REQ 213-218; WORKFLOW.md §4. Its §5 and §6 also say what they are cited for.

Entry 2
- Title: PROP 60, 132; adf8f0ad…f99b computed, and named in VER.
- (a) 36 cells, n = 160 each; positions of reads 1 and 9; yoked read 1 a check read: SEC; PROP §2.3 B, §2.4.
- (b) 45 cells, n = 160 each: SEC.
- (c) 0.3361 and 0.4132, over 160 sessions each: SEC.
- (d) 12 cells, cuts included: SEC.
- (e) 48 cells, all 16 rows of SEC present; floor of 20: SEC; ANL 2405.
- (f) -0.0223 and -0.0568: SEC f_common_mode.
- (g) 72 cells, all 24 directions; 40 sessions each; rand_12 gives L, rand_05 gives L_AB: SEC; VER; PROP 52.
- The claim line, word for word: SEC claim.

(4) COULD NOT CHECK
- The figures against the campaign's own records. Those files are closed, so both entries are held to the two outputs,
  not to the reads. The report and identity were not re-hashed for the same reason. 25 of the 56 record hashes also
  agree with those in G-READ-s.json.
- That the re-derivation script "does not call the analyzer's code", and which 8 figures it compared: the script is
  not among the sources. My own recomputation supports the substance.
- "Nothing ran on a model or on the box", and that the steps file "is not in the repository": REQ's word only (48,
  113-114, 212).
- 356876d7…1441, inside the seat's quoted text: not among the sources, so not hashed.
- results/raw/2026-12-31_s-verdicts_out.txt and the values-check raw do not exist yet. The first one's sha256 was held
  to RUN1 out_masked.txt.
- "Second routing": I could not list results/raw, so it rests on the item numbering and RES.
- The two stand-ins (E1 103-104, 112) were left alone, as the brief says.

HOW IT WAS DONE, DECLARED
- I read both entries before the proposal, so the derivation was not blind to the entry's wording, as step 2 asked. I
  made it from the proposal's text and the figures, before opening the output's own state words.
- I ran `ls -la` once on the folder holding the entries and on its steps/ subfolder. It showed the names of scratch
  files the brief does not name. I opened none of them.
- One git command was outside the brief's allowed list: `git merge-base --is-ancestor`, three times. It is read-only
  and prints no names.
- I tested 14 guessed names of working-paper routings with `git cat-file -e` to count the day's routings, and opened
  only the two that the brief names.
- No file was created, changed or deleted. No script was run. No closed folder was listed, opened or named in a
  command.
```

## 3. What Code did with each finding

All 15 were applied, before the commit. The line numbers are the drafts'.

1. **Applied.** The entry now has "the runner's binomial state, which no check binds (LOCK-s v0.1 §8, N4)", and says
   that a re-computed pair counts two.
2. **Applied.** The output "names" the record files, each with its sha256, and "counts" the closed units.
3. **Applied,** (a), (b) and (c). The table of inputs has G-FID-s's readable report, the two schemas and the package.
   The entry says that the run does not open the proposal; in the analyzer's code the self-test's battery alone reads
   it. It says too that the run reads the store's list of units and its list of invocations.
4. **Applied.** The bullet now gives the two directions' reads apart, 5,760 and 17,280, and the check reads by arm.
5. **Applied.** The row now says what can drop, and gives each arm's drops of its re-computed reads. Code counted the
   same ten denominators from the plan's own functions.
6. **Applied.** "in its own measure (the records' durations summed, not elapsed time)".
7. **Applied.** The entry now defines the interval, and says that the two columns are one result and why the terciles
   are not thirds.
8. **Applied.** The four sentences stand in step 13's order, OPERANT's last.
9. **Applied.** They are now "v0.2 §7.1" and so on. With it Code saw that LOCK-s.md holds three versions, each with a
   §7 and a §8 of its own; the entry now cites v0.1's.
10. **Applied.** A sentence under the table says why the two differ.
11. **Applied,** in the title, under the headline and where the label's three conditions stand.
12. **Applied.**
13. **Applied,** all four references.
14. **Applied.**
15. **Applied.** A tie goes to the label presented first (`valence_core/n/schema.py`).

**On the remarks.** "Alike" is the registered word, and the sentence stays as the output has it. The line on OPERANT's
facts now says that the interval lies below 0 and that the imposed visits' mean is the larger. The rounding is as the
report says, and nothing was changed for it. The entries now say that one check took both.

**On the report's section (4).** The script that re-derives the states is in Code's scratch, and it imports nothing of
the lab's code. Its 8 figures are the eight that the report rebuilt from the secondary.

**After the check** Code changed the script that writes the entries and ran it again on the same two outputs. Of 27
test copies the unchanged one builds, and each of the 26 altered ones ends in a STOP. Code alone held the new words to
their sources. The entries were not checked a second time.
