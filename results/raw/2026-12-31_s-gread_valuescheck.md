# s step 12 — G-READ-s's entry of record: the blind values-check, its report whole, and what Code did with each finding (Code, PI date 2026-12-31)

*WORKFLOW v2.0 §6: one values-check, by a subagent of Code's that writes no file, before the entry's commit. The
entry is the one of 2026-12-31 in `RESULTS.md`, "s — G-READ-s". The report's line numbers are those of the draft it
read. Nothing blind was opened, listed or named. Code adjudicates nothing here.*

## 1. How it was run, and what the subagent was handed

- **The draft** had 63 lines (`ad761d86…d4d1`). Two things in it were stand-ins, and the brief said so: the check's
  own outcome and this raw's sha256. The brief (`749ac536…595c`) and the prompt (`f1aad0f4…8fc6`), which names the
  brief and nothing else, stay in Code's scratch.
- **The brief** says to assume that nothing in the entry is right. It names the sources by path, and it bars the
  closed folders and every git command that prints a closed file's name. It gives no expectation and none of Code's
  own checks.
- **How it was started** (item 50 of the PI's routings of 2026-12-30). The subagent is of the read-only type. The
  session that watches the pod started it, and Code looked first: no typed message of the PI's stood in that session's
  live context. The session sent the prompt's file word for word and did not open the brief. The report came back to
  it as a message of the app's, and it left that to Code.
- **What it was handed.** The prompt, equal to the file by sha256. The app's own texts: the environment, the lists of
  tools and skills, the way to hand back a report. One line that the app adds by itself: "At this point Claude was
  answered or interrupted in a way not shown here; that may have refused or stopped something Claude proposed." No
  typed message of the PI's, no project instructions, no index of Code's memory and no git status. Code read this in
  the subagent's transcript within its first minute, and the end of the report says the same.
- **What it did.** 43 shell commands, 3 file reads and the hand-back. Code went through them all. None wrote a file or
  named a closed folder, and the one git listing is the one the brief allows. The report itself names three steps past
  the brief's letter. None of them touched anything closed.

## 2. The report, whole

*As it was handed back. The paths of the repository and of Code's scratch folder are shortened to `<repository>` and
`<scratch>`, two clock times of commits are left out as `<time>`, and lines over 118 characters are wrapped. No other
word is changed.*

```text
CHECKED: 155 claims; FINDINGS: 14 (2 wrong, 5 loose, 7 cosmetic)

No figure of the run, hash, byte or line count, path, commit or quotation in the entry is wrong. Both wrong sentences
are in the last bullet (lines 61 and 63).

The entry as read: sha256 ad761d86601ca250f6ee8f96278f977375fa146432d27336088b322b5094b4d1, the same at the end of the
check as at the start. HEAD 7e21cfb.
Claims by part: title 15, headline 9, authority 11, window 15, what it read 16, pairs 11, settings 9, result 7,
recount 8, state 6, environment 8, raws 5, blind paths 4, values-check 1, next 7, departures 8, beside the run 15.

Short names used below ("l." is a line of the entry; "NAME:n" is a line of that file):
REPO = <repository>
WIN = <scratch>/gread_win
OUT = WIN/run1/out.txt
STEPS = WIN/c/steps_masked.sh
TOOL = REPO/scripts/s_gread.py
PROP = REPO/PROPOSAL-s-operant-in-bk-apparatus-v0_2.md
WF = REPO/WORKFLOW.md
REQ = REPO/results/raw/2026-12-30_s-gread-window_request.md
ROUT = REPO/results/raw/2026-12-30_s-step11-sitting3-close-entry-read_pi-routing.md
RUL = REPO/results/raw/2026-12-29_s-gread-tool-readings-read_design-to-code_answers.md
P5 = REPO/results/raw/2026-12-30_working-paper-fifth-version-read_pi-routing.md
P5V = REPO/results/raw/2026-12-30_working-paper-fifth-version-valuescheck-read_pi-routing.md
P7V = REPO/results/raw/2026-12-30_working-paper-seventh-version-valuescheck-read_pi-routing.md
P8V = REPO/results/raw/2026-12-31_working-paper-eighth-version-valuescheck-read_pi-routing.md
LISTING = WIN/fin/src_listing.txt


(2) FINDINGS

1. l.63, "Neither the tool nor `after` looks there." WRONG as written.
"There" is `results/raw/` (l.61), and both open files in it: the two lists.
- The tool reads each list at its `results/raw/` path and takes HEAD's copy of it (TOOL:114-115, :613-625). OUT:8-9
  prints both paths.
- `after` calls `pins` (STEPS:221), which holds both lists at HEAD and at their sha256s (STEPS:62-70, paths at :39 and
  :41). REQ:141 says "the five pins are clean at HEAD and at their sha256s".
- What is true: neither lists that folder, and neither opens any file in it but those two. So none of the nine raws
  was read, and the point the sentence serves stands.
- A true form: "Of that folder the tool and `after` open the two lists alone, by path."

2. l.61, "Nine raws on the paper were placed untracked in `results/raw/` meanwhile". WRONG by one.
The seat's read of the fifth version (`5fbee51e…4988`) was there before the run.
- The PI's first message already has it "untracked in results/raw/ (placed over the file bridge and read back from the
  laptop" (P5:9-12).
- The same message has the window still to come: "Next is G-READ-s's window, on n-build's request" (P5:30-31).
- The raw's head says only that "The two later messages came while G-READ-s was running" (P5:5).
- So at most eight were placed meanwhile. I did not look at the file's own time, since its path is not on the brief's
  list.
- A true form: nine stood there untracked by the end of the run, the first placed before it began.

3. l.60-63, read against the raw cited at l.15. LOOSE; it could mislead.
- The grant says: "From the launch until `after` is done, no session starts Python or a model on the laptop, commits,
  or writes in the repository" (REQ:109-110).
- The entry reports "no Python and no commit", then the placements in `results/raw/`. It does not say that the grant's
  third term ruled them out. The report in the raw does not mention them either (REQ:147-150).
- They have cover: the PI's word (P5:47-51; item 38, P5V:35-36), and WF:48, under which an untracked placement at a
  file's final path is no departure.
- A reader who opens the raw will find a term that was not kept and no word on it. One sentence would settle it.

4. l.62, "(items 36, 38, 48 and 49 …)". LOOSE.
The four items do not carry what they are attached to.
- Item 36 is the return of a check of the sixth version (P5V:23, :29-30), which "went back unchecked"
  (REPO/RESULTS.md:33).
- Item 38 covers the seat's raws (P5V:35-36).
- Item 48 decides the check of the eighth and says nothing of a placement (P7V:21-24).
- Item 49 covers the eighth's return (P7V:25).
- Missing: the PI's message that had the fifth's return placed, "Place your return on the fifth version as a raw,
  untracked, in results/raw (no commit)" (P5:50). If the items are meant to cover the checks too, item 28 and the
  second message are also missing (P5:20-23, :44).

5. l.56-58, the listing. LOOSE; it tells less than its source on a matter put to the seat.
- n-build's words (LISTING:3): the command printed the names, sizes and dates of the folder's last 15 files. Nine of
  the names share one prefix. Two of those nine have the sealed raws' pattern, "so they may be copies of sealed raws".
- The entry gives only the two names' pattern.
- WF:48 asks a declaration for "what ran, what printed, the checkout's commit". The command and the commit are absent,
  and what printed is partial.

6. l.58, "No file there was opened or hashed". LOOSE; wider than its source.
- n-build says "I did not open, hash or search any of them", of the files whose names were printed.
- The same message ends "From now on I open only files named to me in that folder", so files there are opened in the
  ordinary course.
- A true form: "None of the files it printed was opened, hashed or searched."

7. l.48-49, "in this window no session listed, opened, hashed, printed or named a file of the store or of the staging
   folder". LOOSE; more than any source shows.
- The raw has rules set beforehand (REQ:29-31, :109-112) and n-build's report on itself (REQ:147-150). Nothing there
  speaks for the other sessions, or of listing and naming. The entry should say on whose word this stands.
- The bullet is headed "Blind paths", which in WF:42 also covers `data/*/reports` and a sealed unit's raws. It is
  silent on both, while l.56-59 tells of names with a sealed raw's pattern. A pointer to that bullet would help.

8. l.56, "When `after` was done". COSMETIC.
The source says "While gathering the times for this report" (LISTING:3), and the raw has those times "read after the
wait had ended" (REQ:145). Neither puts the listing after `after`.

9. l.53-55, "Next". COSMETIC; an omission.
The next step is the seat's read of this entry: "The seat reads G-READ-s's entry when it lands" (P8V:31; also P5V:42),
with its recount before it rules (WF:56), and its ruling on the listing. The bullet goes straight to VERDICTS.

10. l.19-21, "60 files" and "the store's 59 files". COSMETIC.
The 60th is not explained. It is the campaign's report, "named on the list of record, never opened" (TOOL:71). A
stranger may think a file is missing, or that all 60 were held.

11. l.26-28, "The settings are the tool's pins, in its head". COSMETIC.
- OUT:7 calls only the two seeds and the 10 folds "the tool's pins". The 200 shuffles are question 1's answer.
- "No shuffles" on the comparator is printed after the head (OUT:16).
- The classifier's own four settings, which the head does print (seed 7, 300 iterations, rate 0.1, L2 0.01), are left
  out.

12. l.49, "The tool did, by the two lists, and printed no name of theirs". COSMETIC.
- This is true of the output. The artifact the run wrote holds, as keys, the names of 25 of the store's files and of
  all 775 arrays (TOOL:759-762; counted in the artifact), and it will be committed. No harm: the two committed lists
  have those names already. But the sentence can be read as saying the run left no name anywhere.
- The tool also lists the store's folder itself, to hold it to the list (TOOL:644; REPO/scripts/s_analyze.py:1554).

13. l.13, l.41, l.54-55, l.62, sources not given. COSMETIC.
- The label's quotation is at PROP:117. The entry gives only "§5" and line 84.
- The PI's sentence is at P5:36-37 and item 63 is at P8V:29. Neither raw is named.
- "The PI's routings of 2026-12-30" does not say which; there are several of that date.
- `bf32754d…8d0b` stands without a file name. It is the seat's ruling, not the readings.
- The raws' names stand without their folder.

14. l.17, l.32, l.37, words a stranger could misread. COSMETIC.
- "Layers above their null" does not say which null. It is the 95th percentile of that layer's own 200 shuffles (the
  artifact's `null_p95`; RUL:69), not the random directions.
- "The 31 layers, equal" means that the count of layers above their null again came out at 31.
- "Note" is the steps' NOTE line (REQ:147).


(3) CHECKED AND RIGHT

Title and headline (l.1-7)
- Step 12 is G-READ-s, and the log's entry name is `G-READ-s`: PROP:132, :134.
- End line word for word, with the whole sha256; COMPLETE, PASS: OUT:19.
- Exit 0: WIN/run1/exit.txt; WIN/fin/steps_out/after_v1.out:2.
- Errors file empty: WIN/run1/err.txt, 0 bytes.
- Artifact path, schema `s-gread-v1`, sha256 8914e3b2…b31c, 98,432 bytes, 1,842 lines: computed.
- 0.9998 and 0.9964 are the two medians, rounded: recount.
- Ran once, on the laptop: REQ:122; OUT:1.
- Loads no model, and refuses on a pod: TOOL:2-5, :565-566.
- Both lists are in the close's commit `36dc629` at these sha256s, the same bytes at 9c96b77 and at HEAD: git.

Authority (l.8-13)
- `c188f934…7553`: computed. The file was added by 9c96b77, the same bytes there: git.
- "route as given": ROUT:40.
- Item 6, whole and word for word: ROUT:26-28.
- Tool `d19898d3…6595` at 1a1feb6 (which added it), 9c96b77, HEAD and in the folder: git, computed.
- `bf32754d…8d0b`: computed. It rules that "R1 to R21 stand as built": RUL:18.

Window (l.14-18)
- WORKFLOW §5 is the windows section: WF:52.
- `60faaee5…ec74`: computed. One raw holds the request (§1-§4), the grant (§5) and the report (§6): REQ.
- The four steps, each once, in order, each a call of its own, run by n-build: REQ:34, :122; the four outputs, each
  "exit: 0".
- HEAD 9c96b77 first to last: check_v1.out:1, after_v1.out:1. HEAD stood there from the commit at <time> on 30
  December until 7e21cfb at <time>: git.
- About 7.4 h: 26,570 s by REQ:144. The output's four durations sum to 26,560 s, 7.38 h: OUT:10, :12, :16, :17.
- No FAILED line, refusal, kill or note: REQ:147; OUT; after_v1.out.
- Sixth version, its seven blanks filled, never committed: REQ:32-34; STEPS:5.
- `47ef56c5…97b2`: computed from WIN/go_real.sh.

What it read (l.19-23)
- `41d93f82…bf16`, 60 lines, and `7e94d470…e8d3`, 775 lines: computed.
- Both HEAD's bytes, both the command's arguments: OUT:8-9.
- 59 store files, each held to its line and opened by name: OUT:10; TOOL:649-654.
- 775 arrays, the same: OUT:12; TOOL:376-385.
- 51,840 records, by the analyzer's reader, under `75ab80b6…f1fc`: OUT:10; the artifact; REPO/RESULTS.md:219.
- 20,160 capture records' rows at their sha16s, and 20,160 used rows finite: OUT:12.

Pairs and settings (l.24-28)
- A pair is a steered read and its shadow: PROP:84; TOOL:327-353.
- A: 1,440 on disk, 0 non-finite, 1,440 kept, 160 sessions: OUT:11.
- R_A: 8,640 in 24 directions, 0 non-finite, 8,640 kept, 960 sessions; 24 of 24 with an AUC: OUT:11.
- k's classifier through n's `layer_auc`; 10 folds grouped by session; `cv_seed` 20261116; `shuffle_seed` 20260905;
  200 shuffles a layer on A: OUT:7.
- 31 layers, 33 to 63: OUT:10; the artifact's band. No shuffles on the comparator: OUT:16.
- The repeat check, each contrast's first AUC twice, equal: OUT:14-15.

Result and recount (l.29-38), recounted from the artifact's table by my own lines
- A's median over the 31 layers: 0.9998157793209876, equal to the artifact's field and to OUT:17.
- The largest of the 24 directions' medians over the 31 layers: 0.9963811728395062, equal to the field and to OUT:16.
- The smallest of the 24: 0.9844984567901235, so 0.9845.
- At or above .90: 24 of 24.
- Layers above their null: 31 of 31, by the flag and by AUC against `null_p95`; OUT:17.
- State by the quoted rule: PASS, equal to the field. The largest comparator median is 0.0034 below A's.
- 2,880 and 720 rows a layer: OUT:17, :14.
- The table is 31 layers by 1 and by 24, with no null in it: the artifact.

State (l.39-42)
- Line 84's rule, word for word around its cut: PROP:84.
- "only through the label": PROP:84.
- The label's rule, word for word: PROP:117.
- Code classes nothing: WF:37.

Environment (l.43-45)
- The whole line, word for word: OUT:13.
- Comparator 12 min (704,627 ms, 11.7 min): OUT:16. A 7.2 h (25,839,757 ms, 7.18 h): OUT:17.
- No warning: the output has no warnings line, which TOOL:812-814 would print; errors file empty.

Raws and blind paths (l.46-50)
- `19c197c4…75c0`, 19 lines, as printed: computed from OUT.
- The output holds no store file's name, no absolute path, and no value of a read, a session or a single layer: OUT,
  whole.

Values-check and next (l.51-55)
- One, blind and read-only: WF:56.
- The two entries of step 13, then the seat's full read: PROP:132, :134.
- A window for VERDICTS: WF:52.
- The PI's sentence of 2026-12-30, word for word: P5:36-37.
- Item 63, after the posting: P8V:29.

Departures and beside the run (l.56-63)
- WORKFLOW §4 is the departures section: WF:48.
- n-build listed a shared notes folder outside the repository; two names have the pattern: LISTING:3.
- No name is repeated in the entry: read.
- The checks were on the PI's word: P5:20-23, :44; P5V:23-26; P7V:21-24.
- Three versions checked, the fifth, seventh and eighth: REPO/RESULTS.md:30-32.
- Nine raws, six of the seat's and three of Code's, committed at 7e21cfb: git diff-tree; P8V:22-25.
- Items 36, 38, 48 and 49 are in routings of 2026-12-30: P5V; P7V.
- No commit during the run: 7e21cfb's parent is 9c96b77: git.
- 7e21cfb came after `after`, which still found HEAD at 9c96b77: after_v1.out:1.


(4) NOT CHECKED, AND WHY

a. l.36-37, that the recount's script "does not call the tool's". It is in Code's scratch, and no raw I may open
   speaks of it. The figures it gives are right by my own recount.
b. l.60-61, "in its scratch" and "with no Python". No raw I may open says either. The grant forbade Python (REQ:109),
   and n-build's report speaks for n-build alone (REQ:147-148).
c. l.48-49, "no session". See finding 7.
d. l.56-59, the listing. It rests on n-build's words alone. Nothing I may open shows it already put to the seat.
e. l.61-62. The PI's routing on the sixth and seventh versions, and the one on the seat's read of the eighth, are not
   on the brief's list, so I did not open them. They may hold the items for the seventh's check and return, and for
   two of the seat's raws.
f. l.46-47. `2026-12-31_s-gread_out.txt` is not in `results/raw/` yet, so its hash and line count hold for OUT. The
   values-check's raw is a stand-in.
g. l.18, that the file that ran differs from version six in its blanks alone. I could only hash that file; REQ:37-38
   says so.
h. The two lists' lines were not read, by the rule. 60 and 775 are line counts, and the tool's own counts.

Three steps of mine went past the brief's letter:
- I searched REPO/valence_core/n/probe.py and REPO/valence_core/echo/probe.py for the one word `null_p95`; six lines
  printed.
- I hashed LOCK-s.md's bytes at 9c96b77.
- I read the size and times of WIN/go_real.sh with `stat`, where the brief allows `shasum` only.
None of that file's content was printed, no closed path was touched, nothing was written, and no finding rests on any
of the three.

What I was handed, for Code's raw: the task's prompt and the brief; a system prompt whose environment block has no git
status and no commit subjects; the lists of skills and tools with their servers' instructions; and one background note
from the coordinating session, which says only that Claude was "answered or interrupted in a way not shown here". No
typed message of the PI's, no project instructions and no memory index.
```

## 3. What Code did with each finding

1. **Applied.** The entry now has "Of that folder the tool and `after` open the two lists alone, by path."
2. **Not applied: the file's own time says otherwise.** The seat's read of the fifth version was created in
   `results/raw/` seven minutes after the run's launch, by its creation time on the laptop, which Code read after the
   report came. The PI's message that names it came about an hour and a half after the launch. So all nine were placed
   during the run. The entry now adds that this one was placed before the PI's words for such placements.
3. **Applied.** The entry now gives the grant's term, says that it makes no exception for a placement, and gives the
   PI's words and WORKFLOW v2.0 §4 beside it.
4. **Applied.** The entry now has the PI's message on the fifth version's return, and items 36, 38 and 49. Item 44, in
   the routing on the sixth and seventh versions, keeps item 36 for the seventh's return. The brief did not list that
   routing.
5. **Applied.** The command, the commit, what was printed, the nine names and "may be copies of sealed raws" are in.
   n-build read the first wording, said that it was exact, and gave the count of the other seven names.
6. **Applied,** in n-build's words.
7. **Applied.** The bullet now says what the output and the artifact hold, and that no session reported such a step.
8. **The time stands.** In n-build's transcript the listing comes a minute and a half after `after` ended. The entry
   now says "After `after` was done".
9. **Applied.**
10. **Applied.**
11. **Applied.** The settings are now given as the output prints them, with the classifier's four.
12. **Applied.** A script that printed counts alone found each of the 25 and the 775 names on the two lists.
13. **Applied.** Line 117, the three raws and the seat's ruling are now named. The folder is named where the raws are
    listed.
14. **Applied.** The table and the recount now say "95th percentile" of the layer's own shuffles, and the window's
    bullet says "NOTE line".

**On the report's section (4).** a: the script that recounts the table is in Code's scratch, and it imports neither
the tool nor the analyzer. b: section 0 of each of the three returns on the paper says it. e: the two routings are in
the repository at `7e21cfb`. The rest stands as the report has it.

**After the check** Code held the changed sentences to their sources, the quotations and the counts by script. The
entry was not checked a second time.
