# s package — BUILD (PROPOSAL-s v0.2 §3, §8 step 5): the commit's blind values-checks, as returned, with every disposition (the n-build session)

PI date 2026-12-02. Code (the n-build session).

**What was checked.**
- **A and B** ran in parallel, each by its own read-only subagent, on the same drafts. Those bytes were frozen in
  scratch before any edit (`vc/checked_v1.sha256`, `87d9e658…ffe6`, 22 files).
  - **A** checked the entry (`ckit/parts/entry.md`, `689dc2ae…87d1`, 156 lines) and the commit message
    (`ckit/msg_build.txt`, `91fb4c09…1ff7`, 9 lines): 121 items (102 CONFIRMED, 8 IMPRECISE, 0 FAIL, 11 NOT
    CHECKABLE) and 11 observations.
  - **B** checked the Code-written parts of the review raw and the windows raw, the two scripts that assemble them,
    and the assembly. The raws as built were the review raw (`730cd63d…f66b`, 3,469 lines) and the windows raw
    (`a14ad6ca…96b0`, 3,263 lines). B returned 123 items (95 CONFIRMED, 15 IMPRECISE, 5 FAIL, 8 NOT CHECKABLE) and
    12 observations.
- **C, the second pass**, by a fresh subagent, checked every edit made after A and B, the dispositions of §1–§3, and
  the raws' rebuild, at the pass-2 manifest (`vc/pass2/now.sha256`, `c434ec55…4d9f`, 25 files): 117 items (101
  CONFIRMED, 8 IMPRECISE, 0 FAIL, 8 NOT CHECKABLE) and 8 observations.

**How this raw was made.**
- §1–§4 are Code's, written for this raw.
- §5–§7 are the three reports. Each is the file its subagent wrote in scratch, placed whole: report A
  (`78c456a3…2387`, 520 lines), report B (`389605b2…d01c`, 689 lines) and the second pass (`9a795330…90a0`, 581
  lines). Nothing in them is changed. At assembly, a count by grep found no local path in any of them.

**Contents.**
- §1: report A's items and observations, and what was done with each.
- §2: report B's, likewise.
- §3: the other edits after the reports.
- §4: the second pass, and what was done with its items. §1–§3 stand as it checked them; its corrections to them are
  in §4.
- §5–§7: the three reports, as returned.

## 1. Report A: the entry and the message, item by item

Each FAIL, IMPRECISE item and observation was re-checked at its source before it was applied. "Draft (A)" and
"draft (B)" are the entry and the message as checked; line numbers are theirs.

- **Item 18:** applied as proposed: "None of the 12 files committed here refers to it."
- **Item 22:** applied: "… in `sys.modules`, at import and at the start of every read." `primitive.py`'s docstring
  says so, and `assert_quarantine` runs at lines 70, 279 and 322.
- **Item 29:** applied, naming the tokenizers as the self-test builds them: "`render.py` (`e82c073e…deb3`, 217): 5a's
  segments and join assertions, exercised by the self-test's 14 render checks on character tokenizers, plain and
  merging. 5a's render itself is not run here." Window 6's self-test prints 14 "render:" PASS lines. `selftest.py`'s
  `_render_checks` (lines 694–725) builds a character tokenizer and merging variants of it.
- **Item 32:** applied as proposed, with observation 7.
- **Item 34:** applied as proposed. Window 6's self-test prints 171 PASS lines, 2 of them "driver:".
- **Item 38:** applied as proposed. Report B's item 93 made the same correction in the windows raw's head.
- **Item 72:** applied as proposed. Block v4's PI-1 names the repo, Code's scratch and the HF cache. Relays message 3
  names the pod session's scratch and the notes folder.
- **Item 112:** applied as proposed: "none of the 12 committed files refers to it".
- **The eleven NOT CHECKABLE items:**
  - Items 8–10, 47, 48 and 117, on the notes commit, were checked by tool once it landed. `02a9c160…a3e9`'s parent
    is `d561d42`. Its diff from `d561d42` is RESULTS.md and three new raws under `results/raw/`, the seat's raw of
    2026-12-02 among them. Its `valence_core/` and `data/s/pool/` trees are `d561d42`'s. Its entry opens the Log and
    records push #36. The window's place script asserts the parent, the paths and the trees again before anything
    is placed.
  - Items 101 and 119, the commit-time count: the gate counts it over the staged diff and exits 1 unless it is 0.
  - Items 105 and 121, "Not pushed.": the state after the commit. The push is the PI's word.
  - Item 115, the values-check raw: this raw. The message now names the checks in the plural (observation 8).
- **Observation 1 (HEAD moved; where the entry goes):** met. The fill script builds RESULTS.md on the notes commit's
  own RESULTS.md. The entry goes after line 23, the blank line under the Log's heading, and before the notes
  commit's entry.
- **Observation 2 (the blank line):** met. The fill script adds one blank line after the entry, and asserts the line
  count and that no line is deleted.
- **Observations 3 and 4:** applied in the raws, as report B's items 93 and 74 (§2).
- **Observation 5 (m39's two ends):** applied to draft (A): "ends the stage CAP (or PAUSE, if the tail fires
  there)". The review raw's §4.5 now gives both ends, in report B's item 78's words.
- **Observation 6 (the repeated section numbers):** applied in two places.
  - The entry cites the review raw's §4 as "the review raw's §4, "The mutation pass"", its §4.5 as "on m39" and its
    §5 as ""Departures"".
  - The review raw's head now says that the survey, the reports and block v4's sections keep their own numbers where
    they are placed. The survey and the reports sit inside fenced blocks, so a rendered view shows only the raw's
    own headings.
- **Observation 7 (`NEVER_IN_CLOSURE`):** applied with item 32. The entry names the two other files.
- **Observation 8 (one check or two):** applied. The entry's line now reads "The blind values-checks", with each
  report's counts. The message names the checks in the plural.
- **Observation 9 (finding 8's place under PI-2):** applied in the review raw, as report B's item 24: disposition 8
  now says that the entry "adds a fourth check to PI-2's list, after the round-5 pair". The entry keeps its fourth
  bullet.
- **Observation 10 (block v4's lines 83 and 90):** noted, not applied. Block v4 is frozen with the PI for the seat,
  and it is not committed here. The window request tells the coordinating session, so that if the block is placed,
  its lines 83 and 90 are read with items 22 and 32.
- **Observation 11 (relays message 11):** nothing follows; no claim rests on it.
- **The report's four departures** are declared for the seat; the entry's departures point to this raw.

## 2. Report B: the raws' Code-written parts and their assembly, item by item

- **Item 15 (FAIL, `r3_dispositions.md:3–4`):** applied as proposed.
- **Item 74 (FAIL, `r4c.md:53–54`):** applied as proposed. Re-checked: ps:78 holds neither "does not compose" nor
  "whose ids are not", and the runner's comment at `runner.py:374–376` holds both.
- **Items 96 and 105 (FAIL, `w0_head.md:15` and `w5_2.md:3–4`):** applied as proposed.
  - Re-checked on window 2's own drafts, in its overlay. Its self-test's loop caught `Exception` alone. The plans'
    STOP, a `SystemExit`, rose from the guard section, the last. The driver prints only after `selftest.run`
    returns.
  - Code's message requesting window 3 said so at the time.
  - Draft (A) had the same words (A:54). Report A's item 42 confirmed the exit and the empty output. The entry now
    says "died in its last section before printing any line (exit 1)" as well.
- **Item 99 (FAIL, `w0_head.md:25–26`):** applied as proposed, with observation 8's word: "the app's end notice and
  the background output file follow it, before the step's output files."
- **The fifteen IMPRECISE items** (2, 12, 20, 24, 25, 36, 47, 52, 62, 65, 70, 78, 93, 100 and 101): each applied as
  proposed, except:
  - item 12: "place" stands for "restate" (observation 11);
  - item 24: the entry keeps its fourth bullet (report A's observation 9);
  - item 101: the newline exception goes on with observation 2: "so §6 shows each of them one line longer than its
    count in §1".
- **The eight NOT CHECKABLE items:**
  - Items 9, 61, 89, 98, 108, 109 and 110 rest on the transcript or on Code's own reading.
  - Item 91, the PI dates of windows 2–5: the transcript's call stamps fall on 2026-12-01 for windows 1–5 and on
    2026-12-02 for window 6, as UTC dates. That fits the dates as written; by the dates convention nothing more is
    computed.
- **Observation 1 (ids):** applied.
  - The windows raw now prints the background task's id as `<bg-id>` and the tool call's id as `<call-id>`.
    `build_windows.sh`'s mask does both, and it now also passes `w5_4_bg.md`, which was placed unmasked.
  - The raw's head names both masks. No line of either raw holds either id now (counted by grep).
- **Observation 2 (the `summary.json` counts):** applied with item 101.
- **Observation 3 ("(1 lines)"):** applied. `outfile()` prints "(1 line)".
- **Observation 4 (m22's indentation):** applied. `r4b.md` says "(m22's with its line's indentation)".
- **Observation 5 (m12):** applied. `r4c.md` adds: "m12's kill, by its expected check, also ended the runner
  section, through a SchemaError on the mutated spans."
- **Observation 6 (window 5):**
  - m18's second killing check is added to `r4c.md`.
  - m53's window-5 stderr line is left as observed: §4.4's stderr sentence is about window 4's pass.
- **Observation 7 (the step calls' read-only commands):** applied in the windows raw's head.
- **Observation 8 ("harness"):** applied. The app's notice is "the app's end notice" in `w0_head.md`, `w5_4.md` and
  `w5_4_bg.md`, so "harness" names `mutants.py` alone.
- **Observation 9 (the four calls not placed):** nothing follows. They built kits; they were not battery steps.
- **Observation 10 (the repeated relay):** nothing follows.
- **Observation 11 ("restate"):** applied in `r0_head.md`, `r2c_lead.md` and `r5_lead.md`.
- **Observation 12 (HEAD):** nothing follows.
- **The report's four departures** are declared for the seat. Departure 1's file, 32 call ids, is in the system's
  temporary folder, outside the repository and the scratch root, and it is left in place.

## 3. Other edits after the reports

- The entry's departures now say: "This commit's values-check subagents declare theirs in their reports (the
  values-check raw)". Their heading points to this raw as well.
- The message's list now has "the values-check raw (the blind checks of the entry and this message, of the raws'
  Code-written parts, and of every edit after them, each report whole, with the dispositions)".
- Two paragraphs of the entry were rewrapped after the edits above.
- The entry's values-check line is filled after the second pass (§4).

## 4. The second pass, and its dispositions

Report C (`9a795330…90a0`, 581 lines) checked the files at the pass-2 manifest (`vc/pass2/now.sha256`,
`c434ec55…4d9f`, 25 files): 117 items (101 CONFIRMED, 8 IMPRECISE, 0 FAIL, 8 NOT CHECKABLE) and 8 observations. Each
IMPRECISE item and observation was re-checked at its source before it was applied.

- **§1–§3 stand as C checked them** (`a37d8e4d…37de`, 109 lines), so that its line numbers hold. Its corrections to
  them are made here.
- **Its line numbers in the raws** are those of the raws it checked: the review raw `4813e2fa…964a` (3,481 lines) and
  the windows raw `fcf65f84…2c57` (3,268). The edits below add 3 lines to the first and 1 to the second.
- **The files as C checked them** were rebuilt in scratch from the frozen copies and the pass-2 diff. All 20 of the
  manifest's parts, scripts and message gave OK against it. A diff from them to the files now names only the edits
  below.

**The IMPRECISE items.**
- **Item 10 (the entry's PI-1):** applied in its words: "the folder of Code's scratch where n's render kept them (the
  scratch cleanup has cleared it)". Block v4's PI-1 (its lines 308–309) and Code's message 2 name that folder only.
- **Item 14 (`r0_head.md`, what is Code's):** applied in its words: "§4 (but for its three mutation lists, placed
  verbatim from the kits)". With it, observation 5: "So are §1–§3's headings and the line above each placed brief and
  report, which gives its line count and, for a report, its sha256." That was re-checked on `build_review.sh`.
- **Item 23 (`r4a.md`, the expects):** applied in its words. Re-checked by `jq` on `kit4/mutants.json`: m18's
  `expect` is a check's name, " / " and a description, and m00's is "PASS: the null mutant".
- **Item 34 (`w0_head.md`, the step calls' commands):** applied in its words. Re-checked on the 18 step calls of
  windows 4–6. Beside `steps.sh` and `echo`, they ran `head`, `cut`, `awk`, `grep`, `wc`, `tr`, `diff`, `tail` and
  `cat`. In windows 5 and 6 the `diff`s read the previous window's `analyze_out.txt` and `hashes_out.txt`.
- **Item 56 (§1, item 72):** corrected here. Block v4's PI-1 names the repo, the folder of Code's scratch where n's
  render kept the two files (cleared by the scratch cleanup) and the HF cache. With item 10 applied, the entry has
  report A's proposal with the scratch folder named as block v4 names it.
- **Item 79 (§2, the fifteen IMPRECISE items):** corrected here, in its words. Each was applied as proposed, except
  item 100, whose last clause is its own sentence, and item 101, whose newline exception goes on with observation 2.
  Item 12's "place" is observation 11's word as well, and with item 24 the entry keeps its fourth bullet (report A's
  observation 9). Re-checked on report B's proposals (its lines 81–83, 152–153 and 503–505).
- **Item 88 (§2, observation 7):** met by item 34. The windows raw's head now names every command the calls ran,
  `awk` and `cat` among them.
- **Item 96 (§3):** corrected here. Three paragraphs of the entry were rewrapped, not two: "How each ran", "Windows 2
  and 3" and the m39 bullet.

**The NOT CHECKABLE items.**
- **Items 45 and 97:** this raw. Its assembly checks that each report sits in it whole, and that nothing follows the
  last.
- **Item 59:** by tool, on `02a9c160…a3e9`.
  - Its diff from `d561d42`, over the list of record's pathspec, is `M RESULTS.md` and three `A` raws under
    `results/raw/`, the seat's among them.
  - The fill script asserts that its `valence_core/` and `data/s/pool/` trees are `d561d42`'s before it writes.
  - The place script asserts the parent, the paths and the trees again, in the window.
- **Items 60 and 64 (the gate and the fill script):** each asserts, and exits 1 on a failure. The fill runs before
  the window request, and the gate in the window.
- **Item 72:** the window request carries it.
- **Item 81:** it rests on the transcript, as §2 says.
- **Item 93:** outside C's reads, as C says.

**The observations.**
- **1 (the report path):** applied to `r3_dispositions.md`'s item 4: "Every invocation that has a report path
  (`runner.py:163`, `:218`) and ends COMPLETE, PAUSE or CAP writes …".
- **2 and 4:** nothing follows.
- **3:** met by this section.
- **5:** applied with item 14.
- **6:** noted. Report B's item 110 rests on the background output file in the session's temporary folder, whose
  text reached the raw through `w5_4_bg.md`.
- **7 and 8:** nothing follows.
- **The report's five departures** are declared for the seat.

**After this pass.**
- The entry's values-check line now gives the three reports' counts and their departures. The fill script writes
  this raw's sha256 and line count into it.
- Two bullets of the entry were rewrapped, with no word changed: the m53 and m54 bullet, and the notes commit's
  bullet, for its hash in full.
- No third pass checked this section's edits. Each is in C's words, or as said above.

## 5. Report A, as returned

# Values-check A (blind): the s package BUILD entry and its commit message

**121 items: 102 CONFIRMED, 8 IMPRECISE, 0 FAIL, 11 NOT CHECKABLE; 11 observations.**

**Scope.** Draft (A) is the RESULTS.md entry "s package — BUILD" (`ckit/parts/entry.md`, 156 lines). Draft (B) is its commit message (`ckit/msg_build.txt`, 9 lines). Every claim in both was checked at its source; none was sampled.

Not checked:
- the placeholders ([NOTES], [WR SHA], [WR LINES], [RR SHA], [RR LINES], [VC TREE], [POOL TREE], [VC]);
- the claims about the coordinating session's notes commit, which are NOT CHECKABLE as the brief directs (observation 1).

A parallel check covers the raws' Code-written parts. This one uses the raws only as sources.

**References.**
- A:N and B:N are line N of draft (A) and draft (B).
- ps:N is line N of PROPOSAL-s-operant-in-bk-apparatus-v0_2.md. L:N is LOCK-n.md's line. ref:N is the line of results/raw/2026-11-30_s-v0_2_referent-check.md. R:N is RESULTS.md's line at `d561d42`.
- "The seat's raw" is results/raw/2026-12-02_s-v0_2-refcheck-notes-and-gpool-read_design-to-code_answers.md (`6fc62d98…625c`).
- Scratch files are named relative to the BUILD's scratch root:
  - `build/`: the drafts, at the kit6 manifest's paths;
  - `kit1/` … `kit6/`: each step's files in `kitN/raw/`, e.g. `selftest_out.txt`;
  - `ckit/`: `steps_table.txt`, `steps_calls.jsonl`, `commit12.txt`, and `vc/relays_build.txt`, `vc/mine_build.txt`, `vc/finds.txt`;
  - `close/pi_relay.txt`, `block_v4.md`, `survey_n.md`, `review1/review_r1.md`;
  - `vc/`: the block's two values-check reports.
- "The review raw" and "the windows raw" are cited as assembled: `ckit/out/2026-12-02_s-build_review.md` and `ckit/out/2026-12-02_s-build_windows.txt`, by their line numbers there.
- "Relays message N" and "n-build message N" are the numbered messages of `ckit/vc/relays_build.txt` and `ckit/vc/mine_build.txt`.
- Every sha256 is abbreviated first 8 … last 4 by `cut`, and every sum or difference is by `jq -n`.

## Items

### Draft (A)

1. **Head: "(PROPOSAL-s v0.2 §3, §8 step 5)"** (A:1). CONFIRMED.
   - ps:66 is §3's heading. ps:70, §3's paragraph on the s package, names the driver, the analyzer and the entry `s package — BUILD`.
   - ps:127 is §8's heading, and ps:132 has step 5, "The s package — BUILD".

2. **"on the PI's routing of 2026-11-30, section S item 4 ("[go to LOCK-s v0.1]")"** (A:1–2). CONFIRMED.
   - R:153–161 quote the 2026-11-30 routing (from 2026-11-30_s-refcheck-answers_pi-routing.md §1). Its S item 4, at R:161, ends "[go to LOCK-s v0.1]".
   - The G-POOL (s) entry's head (R:24–25) and `d561d42`'s subject cite it in the same words.

3. **"and of 2026-12-02, section S item 4 ("[go to LOCK-s v0.1, as routed]")"** (A:2). CONFIRMED.
   - `close/pi_relay.txt`, S item 4: "Steps 5–7 as routed on 2026-11-30 (the s package — BUILD; G-ANL-s at 649; LOCK-s v0.1), each run and commit in a window; then the hold before the pod until the preprint's v1 posts [go to LOCK-s v0.1, as routed]". The PI's words: "Route as given".
   - The seat's raw line 70 holds the same item.

4. **`valence_core/s/` (11 files) and `scripts/s_sessions.py`; "12 new files and 3,624 lines"** (A:3). CONFIRMED.
   - `kit6/drafts.sha256` lists 13 files. Without `scripts/s_analyze.py`, they are 11 under `valence_core/s/` and the driver: 12.
   - `wc -l` gives 6, 106, 78, 413, 321, 217, 498, 601, 848, 217, 151 and 168. They sum to 3,624.
   - `git ls-files` lists none of the 12 paths, nor the analyzer, at `d561d42` and at the current HEAD.

5. **"Six battery windows tested them; the sixth passed 171 of 171 and 20 of 20, printed the package `b2443156…86ab` and killed m39"** (A:3–5). CONFIRMED.
   - `ckit/steps_table.txt` maps windows 1–6.
   - `kit6/raw/selftest_out.txt` ends "SELFTEST: ALL PASS (171 of 171)", and `analyze_out.txt` ends "ANALYZER SELFTEST: ALL PASS (20 of 20)".
   - The package line of `hashes_out.txt` is `b2443156…86ab`.
   - `mutants_out.txt` has "m39 KILLED by: runner: a turn that does not compose after the read that spends the cap pauses there, not CAP".

6. **"No model ran."** (A:5). CONFIRMED.
   - The 28 steps of `ckit/steps_table.txt` are place, check, selftest, hashes, analyze and mutants.
   - `selftest.py`'s docstring (lines 1–2): "Model-free: the numpy causal double, synthetic segments, character tokenizers and the committed pool".
   - No step ran the driver's `render`.

7. **"Nothing of s is locked, and nothing is rendered: 5a waits on PI-1 and Q6."** (A:5). CONFIRMED.
   - `git ls-files 'LOCK-s*'` lists nothing.
   - No step rendered.
   - `block_v4.md` line 98: "**5a** runs once (`render`) in G-DATA's environment, offline, after PI-1 and Q6".

8. **`[NOTES]` is "this commit's parent"** (A:6–7). NOT CHECKABLE (the brief; observation 1).

9. **The notes commit "committed the seat's raw of 2026-12-02 on n-build's referent-check notes and on G-POOL (s), with n-build's two close lines and the coordinating session's"** (A:7–8). NOT CHECKABLE (the brief). It is consistent with `close/pi_relay.txt`, where the coordinating session sets the order: its notes commit first, then the BUILD entry, which names it in full.

10. **"its entry records push #36"** (A:8). NOT CHECKABLE (the brief).

11. **Push #36 is `26243fb..d561d42`** (A:8). CONFIRMED.
    - Relays message 10: "push #36, 26243fb..d561d42, on the PI's "Push it" (PI date 2026-12-02)".
    - `git rev-parse d561d42^` is `26243fb`, and the local origin/main ref is `d561d42`.

12. **"model-free on the laptop, on Code's readings K1–K18, each pending the seat (block v4, below)"** (A:9–10). CONFIRMED.
    - `block_v4.md` §2 (line 111) is "Code's readings (interim; the build proceeds on them, each "pending the seat")", K1–K18.
    - Relays message 3 gives block v4 to the PI for the seat.
    - No step ran a model (item 6).

13. **"Held for G-ANL-s (step 6): `scripts/s_analyze.py` (`7331d2f5…8acd`, 454 lines), 5c, the analyzer's numeric core, with a self-test of 20 cases"** (A:11–12). CONFIRMED.
    - The kit6 manifest gives the sha256, and `wc -l` gives 454.
    - `block_v4.md` lines 26–27: "(5c) the analyzer's numeric core, `scripts/s_analyze.py`".
    - ps:132, step 6: "G-ANL-s (649 tuples)".
    - The `analyze_out.txt` of kits 4–6 each end "20 of 20".

14. **The seat's §1 quotation** (A:13–15). CONFIRMED. The seat's raw line 24 lies in §1 (lines 12–25). Draft (A)'s wrapped text, joined, matches it once by `grep -F`.

15. **"Block v4's §0 item 1 and K17 put the numeric core beside 5b. They yield to the seat's word."** (A:16). CONFIRMED.
    - `block_v4.md` lines 26–27 have "(5c) … beside 5b".
    - Lines 264–265 have "**K17. The analyzer's split** is as §0 item 1".
    - For the seat's word, see item 14.

16. **"The file stays in Code's scratch at the kit6 manifest's sha256."** (A:17). CONFIRMED. `shasum -a 256 -c` of `kit6/drafts.sha256`, run in `build/`, gives 13 OK, among them `./scripts/s_analyze.py`.

17. **"Its self-test ran in windows 4–6, and the mutation pass's m48–m55 are its mutants."** (A:17–18). CONFIRMED.
    - The analyze step is in windows 4, 5 and 6 only (`ckit/steps_table.txt`).
    - In `kit4/mutants.json`, m48–m55 name the file `scripts/s_analyze.py`.

18. **"No file committed here refers to it."** (A:18). IMPRECISE.
    - The name `s_analyze` is in none of the 12 files (`grep -c` gives 0 for each).
    - The same commit holds the review raw (14 occurrences), the windows raw (88) and this entry (A:11, A:135). The sentence is true only of the 12 files.

    Proposed: "None of the 12 files committed here refers to it."

19. **"What is built (v0.2 §3). The kit6 manifest (`b3bc02ff…d2b9`, 13 files) holds each file's sha256; the line counts follow each name."** (A:19–20). CONFIRMED.
    - `kit6/drafts.sha256` hashes to `b3bc02ff…d2b9` and has 13 lines.
    - Every abbreviation and line count at A:21–46 equals the manifest's sha256 (by `cut`) and `wc -l` (items 20–36).
    - For §3, see item 1.

20. **`valence_core/s/primitive.py` (`f715d07f…e2eb`, 413 lines): the s primitive** (A:21). CONFIRMED.

21. **"Its import guard admits `valence_core/s/` and `scripts/s_*.py`."** (A:22). CONFIRMED. `primitive.py`'s `_importer_is_sanctioned` (lines 42–54) and its docstring (line 4).

22. **The quarantine refuses three modules in `sys.modules` "at import and at every call"** (A:23–24). IMPRECISE.
    - The three modules are right (`FORBIDDEN_MODULES`, line 39).
    - `assert_quarantine` runs at import (line 70) and at the start of `read_pair` (line 279) and `read_single` (line 322).
    - It does not run in `compare_check` (line 339) or in `HFBackend`'s methods (lines 355–413).
    - The module's docstring (lines 6–7) says "at import and at the start of every read".

    Proposed: "Its quarantine refuses n's primitive, `valence_core.e2b.statepresent` and `valence_core.echo.maskedprefix` in `sys.modules`, at import and at the start of every read." (Observation 10.)

23. **"It re-implements n's backend contract (`Prefill`, `Backend`, `HFBackend`) on `adapters/base.py` and the adapter, unchanged."** (A:25–26). CONFIRMED.
    - `primitive.py` defines `Prefill` (line 100), `Backend` (line 106) and `HFBackend` (line 355). Its docstring (lines 18–20) says the same.
    - Window 6's closure (`kit6/raw/hashes_out.txt`) lists `valence_core/adapters/base.py` and the adapter from `d561d42`'s tree.
    - The adapter's digest there equals L:1200's (`df80b79b…92dc`).

24. **"It reads in n's per-read form: the shadow's prefill at d = 0, then the steered prefill over the same ids, with the read position and every position outside the spans asserted unsteered."** (A:27–28). CONFIRMED. `primitive.py`'s docstring (lines 10–16), `read_pair` (lines 273–315), `build_mask` (lines 83–96) and `_placed` (lines 169–183).

25. **`schema.py` (`5e7f428d…4260`, 601): "the arms, the read ids, the record and its checks, the pick rule, the unit and its close line, and the stage identity"** (A:29–30). CONFIRMED by a read of the draft. The stage identity is `IDENTITY_KEYS` (lines 519–522).

26. **`session.py` (`f5f88b38…32ca`, 217): the growing session and what it holds** (A:31–33). CONFIRMED by a full read of the draft:
    - the forced phase and the choice turn;
    - `take_answer`, the teacher-forced answer;
    - the zone turn, and the reinforcer and told lines;
    - `spans`, and the B-form branch probes.

27. **`records.py` (`eecc7b9c…be8c`, 321): "one JSONL line per read, the capture rows, the unit's close line and the replay at resume"** (A:34–35). CONFIRMED by a read of the draft.

28. **`runner.py` (`b3943c6d…28b2`, 498): "the run order, the live G-VER (s) checks, the monitors, the cap, the pauses and the report"** (A:36–37). CONFIRMED by a read of the draft.

29. **`render.py` (`e82c073e…deb3`, 217): "5a's segments and join assertions. It is not run here."** (A:38). IMPRECISE.
    - The sha256 and the line count are right.
    - The module did run. `selftest.py` lines 737–781 call `render.build`, `render.write` and `render.load`, on a character tokenizer (one id per character, plus the eos id) and on merging tokenizers.
    - Window 6's output has 14 "render:" PASS lines.
    - What did not run is 5a: the driver's `render` on n's tokenizer files.

    Proposed: "`render.py` (`e82c073e…deb3`, 217): 5a's segments and join assertions, exercised by the self-test's 14 render checks on character tokenizers; 5a's render itself is not run here."

30. **`plans.py` (`1bfaf8bb…c5ad`, 78): "`plans.jsonl` and `gpool.json`, read by sha256"** (A:39). CONFIRMED by a read of the draft.

31. **`guard.py` (`a6cb4005…2aaa`, 106): "the package hash and the closure, which holds none of n's primitive, runner, testing or hftiny"** (A:40–41). CONFIRMED.
    - `NEVER_IN_CLOSURE` (lines 28–29) names those four.
    - Window 6's closure of 11 files (`kit6/raw/hashes_out.txt`) holds none of them. (Observation 7.)

32. **"It refuses outputs outside `data/s/`."** (A:41). IMPRECISE.
    - `refuse_out` (lines 77–83) refuses a path under the box's weights folder (`WEIGHTS_ROOT`).
    - It also refuses a path inside the repository that is not under `data/s/`.
    - Every other path, including any outside the repository, is admitted.
    - The self-test writes outside the repository (`selftest.py`'s docstring, line 2), and window 6 passes the driver's check "render admits data/s/ids/ and a folder outside the repository".

    Proposed: "Inside the repository it refuses outputs outside `data/s/`, and it refuses any under the box's weights folder." (Observation 10.)

33. **`testing.py` (`ad5e6a2d…8065`, 151): "a causal double, with toy plans and segments"** (A:42). CONFIRMED. `selftest.py` line 68 imports `CausalDouble`, `toy_plan` and `toy_segments` from `.testing`.

34. **`selftest.py` (`2153ee9d…84a4`, 848): "171 checks"** (A:43). IMPRECISE.
    - In `scripts/s_sessions.py`, `cmd_selftest` (lines 55–69) adds the checks of `_driver_checks` (lines 32–52; their names at lines 48–50) to `selftest.run`'s.
    - Of window 6's 171 PASS lines, two are "driver:" lines.
    - So `selftest.py` holds 169 checks (171 − 2).

    Proposed: "`selftest.py` (`2153ee9d…84a4`, 848): 169 checks; the driver adds two, for the self-test's 171."

35. **`__init__.py` (`790012d5…4ccc`, 6)** (A:44). CONFIRMED.

36. **`scripts/s_sessions.py` (`1383a91e…5c75`, 168): "the driver, with `--selftest`, `hashes` and `render` (5a, not run). The box stages' commands (`gver`, `gtime`, `campaign`) come at §8 step 8, with the box's pins."** (A:45–46). CONFIRMED.
    - The driver has those three commands and none of `gver`, `gtime` or `campaign`.
    - No step ran `render`.
    - ps:132 step 8 and `block_v4.md`'s PI-2 (lines 327–331) put the box's work at step 8.

37. **The windows raw's name and path** (A:47–48). CONFIRMED. It is assembled as `ckit/out/2026-12-02_s-build_windows.txt`, to be placed under `results/raw/` (the brief).

38. **"How each ran: from a scratch overlay, `d561d42`'s `valence_core/` and `data/s/pool/` (by `git archive`) plus the drafts."** (A:49–50). IMPRECISE.
    - `kit1/steps.sh` line 25 archives `valence_core` only.
    - In `kit2` to `kit6`, `steps.sh` line 28 archives `valence_core data/s/pool`.
    - All six set `BASE` to `d561d42` (kit1 at line 15, the others at line 18).
    - So window 1's overlay held no `data/s/pool/`.

    Proposed: "**How each ran:** from a scratch overlay, `d561d42`'s `valence_core/` (with `data/s/pool/` from window 2 on), by `git archive`, plus the drafts." (Observation 3.)

39. **"Each step was its own call."** (A:50). CONFIRMED. `ckit/steps_table.txt` maps 28 steps to 28 distinct call ids, and `ckit/steps_calls.jsonl` holds one command for each.

40. **"Each Python run was `./python -I -B` from the venv's bin under `nice -n 19`, with the kit's TMPDIR."** (A:50–51). CONFIRMED. `kitN/steps.sh` and the commands in `ckit/steps_calls.jsonl`.

41. **"Window 1, kit1 (12 drafts): the self-test passed 100 of 100. The hashes printed the package `386c0a83…2618` and the closure of 11 files."** (A:52–53). CONFIRMED.
    - `kit1/drafts.sha256` has 12 lines and no analyzer.
    - `kit1/raw/selftest_out.txt` ends "ALL PASS (100 of 100)".
    - `hashes_out.txt` holds the package line and 11 closure lines.

42. **Windows 2 and 3** (A:54–55). CONFIRMED.
    - `kit2/raw/selftest_out.txt` is empty. Its error file reads "plan ('main', 4): labels, present or itinerary", and its exit is 1.
    - `kit3/raw/selftest_out.txt` ends "1 FAILED (167 of 168 passed)", with the FAIL "monitors: binom_tail's known answers", and exits 4.
    - n-build message 10 gives the cause: floats compared for exact equality.
    - Each window's last step is the self-test (`ckit/steps_table.txt`).

43. **"Window 4, kit4: 168 of 168 and 20 of 20, with the package `02230074…972b` and the closure as window 1's. The mutation pass: 52 KILLED and 3 SURVIVED of 55."** (A:56–57). CONFIRMED.
    - `kit4/raw` holds these outputs.
    - The closures of kits 1, 4, 5 and 6 are equal by `diff`.
    - `mutants_out.txt` ends "MUTATION PASS: null mutant PASS; 52 KILLED, 3 SURVIVED, 0 ERROR of 55".

44. **"Window 5, kit5: 170 of 170 and 20 of 20, with the package `e5c4968a…71fe` and the same closure. m18, m28, m53 and m54 were KILLED."** (A:58–59). CONFIRMED. `kit5/raw`'s `mutants_out.txt` holds m00 PASS, those four KILLED, and "4 KILLED, 0 SURVIVED, 0 ERROR of 4".

45. **"Window 6, kit6: 171 of 171 and 20 of 20, with the package `b2443156…86ab` and the same closure, its adapter equal to LOCK-n's (L:1200). The mutation pass: m00 PASS, and m39 KILLED by kit6's new check, the only one of the 171 to catch it."** (A:60–62). CONFIRMED.
    - `kit6/raw` holds these outputs. One digest in `hashes_out.txt` equals L:1200's (`df80b79b…92dc`).
    - `mutants_out.txt` line 1 is "m00 PASS".
    - In `kit6/runs/summary.json`, m39's killed_by holds that one check, and the mutant's self-test ends "1 FAILED (170 of 171 passed)".
    - The check is `selftest.py` line 657. Kit5's self-test had 170 checks.

46. **"The site check's laptop half (block v4's PI-2 proposal): window 6 ran on `d561d42`, with the 12 files committed here among its drafts, byte for byte (the kit6 manifest)."** (A:63–64). CONFIRMED.
    - `block_v4.md` lines 329–331: "Code's proposal: the BUILD commits with the laptop half (the self-test, the hashes and the closure)".
    - `kit6/steps.sh` sets `BASE` to `d561d42`.
    - The 12 paths of `ckit/commit12.txt` are 12 of the kit6 manifest's 13, and the manifest checks OK on `build/`.

47. **The notes commit "changes from `d561d42` only RESULTS.md and files under `results/raw/`"** (A:64–65). NOT CHECKABLE (the brief).

48. **"Its `valence_core/` and `data/s/pool/` trees are `d561d42`'s"** (A:65–66). NOT CHECKABLE (the brief).

49. **"the two trees the overlay was archived from"** (A:66). CONFIRMED. `kit6/steps.sh` line 28 archives `valence_core data/s/pool` from `BASE`, which is `d561d42` (line 18).

50. **The review raw's name and path** (A:67–68). CONFIRMED. It is assembled as `ckit/out/2026-12-02_s-build_review.md`.

51. **"The survey of `valence_core/n/`, by a read-only subagent (947 lines). The build started from it."** (A:69). CONFIRMED.
    - `survey_n.md` has 947 lines.
    - `block_v4.md` line 5 has "Code's survey of `valence_core/n/` for this build", and line 359 has "The survey subagent (read-only; …)". The block's §1 cites "survey N" throughout.
    - The review raw's §1 (line 49) holds the survey.

52. **The two blind values-checks of the BUILD block, with their tallies** (A:70–72). CONFIRMED. Each FAIL and IMPRECISE item is applied in v3 or v4.
    - `vc/block_v2_valuescheck_v1.md`: 98 items (76, 12, 1, 9) and 11 observations.
    - `vc/block_v3_valuescheck_v2.md`: 98 items (85, 9, 2, 2) and 12 observations.
    - Each tally sums to 98.
    - `block_v4.md` §7 (line 404) records each FAIL and IMPRECISE item as applied.

53. **"The blind review r1 of the drafts: 35 findings (BUG 3, RISK 15, NIT 17) and 30 mutants. Code's dispositions: 26 APPLIED, 6 APPLIED IN PART, 1 CARRIED (finding 8, to PI-2) and 2 LEFT (20 and 31)."** (A:73–74). CONFIRMED.
    - `review1/review_r1.md` gives the counts and the tally "30 mutants".
    - The review raw §3.3 (line 2902), tallied by tool, gives APPLIED IN PART for 5, 10, 11, 18, 22 and 24; CARRIED for 8 (lines 2987–2989); and LEFT for 20 and 31.
    - 3 + 15 + 17 = 35 = 26 + 6 + 1 + 2.

54. **"The mutation pass (the review raw's §4)": "55 mutants in window 4. Of review r1's thirty, 23 kept its old text and 6 were re-anchored; M24 was not carried. The other 26 are Code's own."** (A:75–77). CONFIRMED.
    - §4 (line 3116) is "The mutation pass: its design, and Code's reading of it". §4.2 (line 3193) maps r1's M01–M30.
    - `kit4/mutants.json` has 56 entries: m00 and 55 mutants.
    - 23 of r1's mutants carry their file and old text unchanged, and 6 differ.
    - r1's M24 ("replay asserts the rebuilt ids") has no counterpart.
    - 23 + 6 + 1 = 30, and 23 + 6 + 26 = 55.

55. **"The result: 52 KILLED and 3 SURVIVED"** (A:78). CONFIRMED (item 43). `kit4/runs/summary.json` gives KILLED 52 and SURVIVED 3: m18, m28 and m39.

56. **m18 and m28 were faults in the test's design; both were fixed in kit5 and KILLED in window 5** (A:79–80). CONFIRMED.
    - Code's reading is in the review raw §4.4 (line 3268): m18 at line 3275, m28 at lines 3279–3280.
    - Kit5's self-test has two more checks than kit4's (170 against 168).
    - `kit5/raw/mutants_out.txt` kills m18 by "primitive: the quarantine names exactly n's primitive and the two modules n's refuses".
    - It kills m28 by "records: a record at its launch index but in another unit slot is refused".

57. **"m39, the ps:78 pause turned into `pass`: window 4's third test gap. Under m39, … ends the stage CAP, and the turn is never reported (the review raw's §4.5)."** (A:81–83). CONFIRMED.
    - In `kit4/mutants.json`, m39 replaces `runner.py`'s `raise Pause("rendering", len(self.records), scope=unit["arms"])` with `pass`. Its expect is "runner: a teacher-forced answer that does not compose pauses before the next read (ps:78)".
    - ps:78: "(a mismatch STOPs the session and pauses the arm for the seat)".
    - m39 is the third of window 4's three survivors.
    - The review raw §4.5 (line 3313) gives the CAP end at lines 3336–3337. (Observations 4, 5 and 6.)

58. **Code first read m39 as equivalent and told the coordinating session, and it was to go to the seat as a declared equivalent mutant. Code withdrew the reading before either text was written, so it never reached the seat** (A:83–85). CONFIRMED.
    - n-build message 14 reads m39 as equivalent: "No fixture can tell the two apart in the report".
    - Relays message 8: "m39 goes to the seat as a declared equivalent mutant … in the BUILD's review raw and entry".
    - n-build message 17 withdraws the reading.
    - Relays message 13: "It never reached the seat".

59. **"Kit6's fixture closes the gap, and window 6 KILLED m39 by its check."** (A:85). CONFIRMED (item 45).

60. **"m53 and m54 were killed by crashes rather than by checks. Kit5 guards the analyzer's cases so that a crash is a FAIL line, and window 5 killed both by "core: its cases ran to their end"."** (A:86–87). CONFIRMED.
    - `kit4/runs/summary.json` gives m53 and m54 KILLED, with an empty killed_by and an analyzer that exited 1 with no output.
    - In `kit5/raw/mutants_out.txt`, each is "KILLED by: core: its cases ran to their end".

61. **K1–K18 pending the seat; block v4 (`2644cc68…7f9f`, 475 lines) with the PI for the seat; its placement the PI's word; its K17 yields** (A:88–90). CONFIRMED.
    - `shasum` and `wc -l` of `block_v4.md` give `2644cc68…7f9f` and 475.
    - Relays message 3 gives the block to the PI for the seat: "Placement waits for the PI's word".
    - For K17, see item 15.

62. **"Six are put as questions, with Code's default first; the build proceeds on the default"** (A:91). CONFIRMED. `block_v4.md` §3 (line 272) is "Questions for the seat (Code's default first; the build proceeds on it)", with Q1–Q6 at lines 274–299.

63. **Q1 (K1)** (A:92). CONFIRMED. `block_v4.md` lines 274–275.

64. **Q2 (K2): the default pause; (i) the session ends there; (ii) a fallback pick, `present[0]`** (A:93–95). CONFIRMED. `block_v4.md` lines 276–284.

65. **Q3 (K3): the defaults (a) to (d)** (A:96–98). CONFIRMED. `block_v4.md` lines 285–292, each default as stated.

66. **Q4 (K4): the run order (default §2.3's group order) and the pause scope** (A:99). CONFIRMED. `block_v4.md` lines 293–296.

67. **Q5 (K5): the monitor on s's launch order (default), or tiles of trials** (A:100). CONFIRMED. `block_v4.md` lines 297–298.

68. **Q6 (K7): canonical ids for the three plans that hold BK's two re-split passages (default), or BK's emitted splits** (A:101–102). CONFIRMED. `block_v4.md` line 299, with line 34 ("the three plans that hold BK's two re-split passages") and line 222.

69. **"PI-1, the tokenizer files. 5a needs n's three pinned files."** (A:104–105). CONFIRMED. `block_v4.md` line 303.

70. **"`tokenizer.json` is in the laptop's HF cache."** (A:106). CONFIRMED. `block_v4.md` lines 305–306 and 310–315: the file is byte-equal to the HF-cache copy, EQUAL at `73fd5254…ecca` (= L:596).

71. **The two configs' sha256s, `fff5b944…3fc7` and `78afb564…e2f2`** (A:106). CONFIRMED. L:597 and L:598, abbreviated by `cut`; `block_v4.md` line 307.

72. **"The two configs … are not on the laptop."** (A:106–107). IMPRECISE. The check covered named places, not the whole laptop:
    - the repo, and Code's scratch where n's render kept them: none there (`block_v4.md` lines 307–309; n-build messages 1–2);
    - the laptop's HF cache, which holds files of those names at other sha256s (`block_v4.md` lines 310–315);
    - the pod session's scratch and the notes folder: none there (relays message 3).

    Proposed: "The two configs (`fff5b944…3fc7`, `78afb564…e2f2`) are, at those sha256s, in none of the places checked: the repo, Code's scratch, the laptop's HF cache (its copies differ), and the pod session's scratch and the notes folder."

73. **"Route (iii) is gone."** (A:108). CONFIRMED. Relays message 3: "route (iii) is gone. I asked the pod session, read-only, and it no longer holds either config".

74. **"The route is the PI's word: (i) the pod session copies the two files from the volume when the pod next runs; or (ii) they are downloaded at the checkpoint's pinned revision and checked against the manifest."** (A:108–110). CONFIRMED.
    - `block_v4.md` lines 318–320 give routes (i) and (ii).
    - Relays message 3: "PI-1 is (i) or (ii), the PI's word".

75. **"PI-2, the site check's box half, at §8 step 8, before G-TIME-s."** (A:111). CONFIRMED. `block_v4.md` lines 327–331.

76. **PI-2's first three checks** (A:112–114). CONFIRMED. `block_v4.md` lines 327–329:
    - the HF backend against `adapter.forward` on a tiny config;
    - a decode-only G-VER (s) trial;
    - the round-5 pair, within one process and across two.

77. **"from review r1's finding 8: a sampled master's read-1 call (its fresh path run first) against an unsampled check call, within one process and across two"** (A:115–116). CONFIRMED. The review raw lines 2987–2989 give disposition 8 in the same words. (Observation 9.)

78. **"Flagged (review r1's dispositions applied in part or left, and the BUILD's own limits)"** (A:117). CONFIRMED. The items below it trace to the review raw §3.3:
    - APPLIED IN PART:
      - 5, the identity (lines 2953–2959: "This is flagged in the BUILD entry");
      - 10 and 11, the capture arrays and the resume (lines 3001–3008: "Flagged");
      - 18, the joins (lines 3053–3064);
      - 22, the report (lines 3077–3084: "Flagged");
      - 24, the cap (lines 3087–3090: "Flagged").
    - LEFT:
      - 20, `take_answer` (lines 3073–3074);
      - 31, the import guard (line 3100).
    - The BUILD's own limits: M24's mutant and the box commands.

79. **"The stage identity: s's has no weights sha256; n's has one (n's `schema.py:456`)."** (A:118). CONFIRMED.
    - The draft's `IDENTITY_KEYS` (lines 519–522) has no weights key.
    - valence_core/n/schema.py line 456 has `"weights_sha256"` among n's stage-identity fields.

80. **"A stage whose last read reaches the cap ends COMPLETE with `cap.hit` true; n ends CAP (n's `runner.py:536–537`)."** (A:119–120). CONFIRMED.
    - The draft's `runner.py` ends CAP only on `_Cap` (lines 463–464), raised before a read. It sets `cap.hit` at line 494.
    - valence_core/n/runner.py lines 536–537: `if end == "COMPLETE" and inputs.hour_cap_ms is not None and used_ms >= inputs.hour_cap_ms:`, then `end = "CAP"`.

81. **"The report: s's has no load times. The model load belongs to the stage commands at step 8."** (A:121). CONFIRMED.
    - The draft's report (`runner.py` lines 473–498) has no load time.
    - The driver has no stage command (item 36).

82. **"Capture arrays are made at their arm's campaign capacity for any stage holding an A or R_A unit, a G-TIME-s stage or a G-VER trial included."** (A:122–123). CONFIRMED. In `records.py`, lines 97–98 take the capture files from the stage's units, and lines 126–140 make each at `schema.capture_capacity(arm)`, whatever the stage.

83. **"At a late resume, every written capture row is re-hashed at load. G-TIME-s is to time this and the write path."** (A:124–125). CONFIRMED.
    - `records.py` lines 277–284 re-hash each written row at load.
    - The timing is Code's disposition (the review raw line 3008: "G-TIME-s is to time both").

84. **"The render's join classes: choice → answer and answer → zone have no merge case of their own in the self-test."** (A:126–127). CONFIRMED.
    - `render.py` names seven classes (lines 110–145).
    - `selftest.py` lines 769–777 merge five: zone->passage, reinforced->passage, passage->zone, passage->choice and answer->reinforced.

85. **"The import guard admits an `s_*.py` in any folder named `scripts` (n's form, carried)."** (A:128). CONFIRMED. `primitive.py` lines 42–54 match on the folder's name and the file's pattern. See also disposition 31 (the review raw line 3100).

86. **"`take_answer`'s docstring is unchanged. G-VER (s)'s decode check is the ids' own check."** (A:129). CONFIRMED. Disposition 20 (the review raw lines 3073–3074) and `session.py`'s `take_answer`.

87. **"Review r1's M24 (the replay's rebuilt-ids assertion) is not carried as a mutant; its law has its own check."** (A:130). CONFIRMED.
    - M24 is in `review1/review_r1.md` and absent from `kit4/mutants.json`, which is byte-equal to kit2's list (`cmp`).
    - The review raw line 3052: "its law is the fourth check".

88. **"The box stages' commands (`gver`, `gtime`, `campaign`) are not built; they come at step 8."** (A:131). CONFIRMED (item 36).

89. **"5a's render, after PI-1 and Q6 (commit "s — ids of record")"** (A:133). CONFIRMED. `block_v4.md` lines 98–99.

90. **"G-ANL-s, at step 6, on the seat's word on note 3 (649 tuples, the six clause cases), committing `scripts/s_analyze.py`"** (A:134–135). CONFIRMED.
    - ps:132 has step 6.
    - The seat's raw line 20 ("648 + 1 = 649"; "six cases") and line 67 ("649 tuples stand; G-ANL-s's battery takes the six clause cases").
    - The seat's raw line 24: the analyzer's file is committed at G-ANL-s.

91. **"LOCK-s v0.1, at step 7"** (A:136). CONFIRMED. ps:132.

92. **"the box half of the site check and the box stages' commands, at step 8, on the PI's go after the preprint's v1 posts"** (A:137–138). CONFIRMED. ps:132, step 8: "(Pod, on the PI's go, after the preprint's v1 posts:)", and `block_v4.md`'s PI-2.

93. **"G-READ-s's code, its own later step"** (A:139). CONFIRMED. `block_v4.md` lines 103–104 and ps:132, step 12.

94. **"Departures, for the seat (the review raw's §5)": the survey subagent's four kinds (block v4 §6 items 1–4, with Code's additions), the values-check subagents' three and three, and the review subagent's three** (A:140–142). CONFIRMED.
    - The review raw §5 (line 3384) carries `block_v4.md` §6 (line 357) verbatim from line 3386. Its items 1–4 are the survey subagent's, with Code's check against the brief (§6 item 4).
    - `block_v4.md` line 38 has "each values-check subagent three".
    - Each `vc/` report's departures section lists 3, and `review1/review_r1.md` lists 3.
    - `survey_n.md` itself has no departures section; its two uses of the word concern s's dose rule.

95. **Code's (5) and (6)** (A:144–145). CONFIRMED. n-build message 1, and `block_v4.md` §6 items 5–6.

96. **"(7) 13 unpruned `find . -name '*.py'` in the drafts' scratch folder, in 8 commands"** (A:146). CONFIRMED. `ckit/vc/finds.txt` holds 8 commands, with 2, 1, 2, 2, 1, 1, 2 and 2 finds: 13 in all. A `grep -o` count also gives 13.

97. **"(8) the window 4 request's misstatement, corrected"** (A:147). CONFIRMED. n-build message 12 makes the correction. Relays message 7: "your correction stands".

98. **"(9) the m39 misstatement, withdrawn before this entry and the review raw were written; it never reached the seat"** (A:148–149). CONFIRMED. n-build message 17. Relays message 13: "It never reached the seat … record it there as you propose: … the misstatement among the BUILD entry's departures".

99. **"Committed by path: the 12 files; the review raw, the windows raw and the values-check raw; this entry."** (A:151). CONFIRMED as the plan: the brief's list, the 12 paths of `ckit/commit12.txt`, and the two raws in `ckit/out/`.

100. **"There is no `.gitignore` change: nothing under `data/s/` is new."** (A:151–152). CONFIRMED as to its reason: `ckit/commit12.txt` names nothing under `data/s/`. Whether any of the 12 paths is ignored was not checked, since `git check-ignore` is outside the permitted list.

101. **"The commit-time count of the home-folder prefix over the staged diff is 0."** (A:152–153). NOT CHECKABLE (commit time). Before commit, none of these 16 files holds a home-folder or temp-folder prefix (`grep -c` gives 0 for each):
     - the 12 files in `build/`;
     - the two raws in `ckit/out/`;
     - both drafts.

102. **"Nothing ran on a model, the pod or the volume."** (A:153). CONFIRMED. See items 6 and 39–40. Every step ran on the laptop, in windows granted for the laptop (relays messages 2, 4, 5, 6, 9 and 13).

103. **"Next: 5a, the render, after PI-1 and Q6; G-ANL-s at step 6, on the seat's word on note 3, with the analyzer's file; LOCK-s v0.1 at step 7."** (A:154–155). CONFIRMED (items 89–91).

104. **"Each Python run and each commit is in a window the coordinating session grants; then a hold before the pod until the preprint's v1 posts."** (A:155–156). CONFIRMED. `close/pi_relay.txt`'s S item 4, and the coordinating session's "each run and commit in a window I grant, then the hold before the pod".

105. **"Not pushed."** (A:156). NOT CHECKABLE: it is the state after the commit. It is consistent with the push being the PI's word (`close/pi_relay.txt` item 7, "[yours]").

### Draft (B)

106. **The subject's references** (B:1). CONFIRMED (items 1–3). The form is `d561d42`'s subject's: "--" and "section".

107. **"The s package (valence_core.s, 11 modules) and its driver (s_sessions.py in scripts) are committed: 12 new files, 3,624 lines"** (B:3). CONFIRMED (item 4).

108. **"built model-free on the laptop on Code's readings K1-K18, each pending the seat"** (B:3). CONFIRMED (item 12).

109. **"Six battery windows, each granted by the coordinating session on d561d42, tested them from a scratch overlay."** (B:3). CONFIRMED.
     - Relays messages 2, 4, 5, 6, 9 and 13 grant windows 1–6, each on `d561d42`.
     - `BASE` is `d561d42` in all six kits.

110. **"The sixth is the site check's laptop half: the self-test passed 171 of 171 and the analyzer's 20 of 20, the hashes printed the package b2443156...86ab with the closure unchanged, and the mutation pass killed m39, window 4's third test gap, by the check kit6 added."** (B:3). CONFIRMED (items 45, 46 and 57; the closures are equal by `diff`).

111. **"The analyzer's numeric core (s_analyze.py, 454 lines) is held for G-ANL-s (step 6), as the seat's raw of 2026-12-02 accepts"** (B:3). CONFIRMED (items 13–14).

112. **"no committed file refers to it"** (B:3). IMPRECISE, for the reason given at item 18.

     Proposed: "none of the 12 committed files refers to it".

113. **"Committed by path: the 12 files; the review raw (the survey of n's package, the BUILD block's two blind values-checks, the blind review r1 with Code's dispositions, the mutation pass and Code's reading of it, and the departures for the seat)"** (B:5). CONFIRMED. The review raw's sections:
     - §1, the survey (line 49);
     - §2, the block's two blind values-checks (line 1032);
     - §3, the blind review r1, with Code's dispositions at §3.3 (line 2398);
     - §4, the mutation pass, its design and Code's reading (line 3116);
     - §5, the departures, for the seat to class (line 3384).

114. **"the windows raw (the six kits, every step's command and printed output, and the output files whole)"** (B:5). CONFIRMED. The windows raw's sections:
     - §1, the kits (line 45);
     - §2, the steps file (line 77);
     - §3, the harness (line 460);
     - §4, the manifests (line 556);
     - §5, the windows (line 665): 28 step blocks, each with its command and printed output, and 62 output files placed whole;
     - §6, the summaries (line 2391).

115. **"the values-check raw (the blind check of the entry, this message and the raws' Code-written parts, whole, with the dispositions after it)"** (B:5). NOT CHECKABLE: the file does not exist yet. (Observation 8.)

116. **"and RESULTS.md, the entry at the Log's head"** (B:5). CONFIRMED as the plan. (Observation 1, on where the entry now goes.)

117. **"The entry names this commit's parent in full, [NOTES], the coordinating session's notes commit"** (B:5). NOT CHECKABLE (the brief). A:6 carries the placeholder.

118. **"and lists the m39 misstatement among Code's departures: withdrawn before it reached the seat"** (B:5). CONFIRMED. A:148–149, departure (9) (item 98).

119. **"The commit-time count of the home-folder prefix over the staged diff is 0."** (B:7). NOT CHECKABLE (item 101).

120. **"Nothing ran on a model, the pod or the volume."** (B:7). CONFIRMED (item 102).

121. **"Not pushed."** (B:7). NOT CHECKABLE (item 105).

## Observations

1. **HEAD moved during this check.** HEAD is now `02a9c160…a3e9`, the coordinating session's notes commit. Its parent is `d561d42e…8ba7`, and the local origin/main ref is still `d561d42e…8ba7`.
   - Items 8–10, 47, 48 and 117 stay NOT CHECKABLE, as the brief directs. They can be checked by tool at commit time.
   - RESULTS.md's line 22 is still "## Log — Phase 2", but the notes commit's entry now opens the Log at line 24. Re-checking line 22 showed the head of that entry; its claims were not checked here.
   - Draft (A) therefore goes after the blank line under the heading and before that entry, not before the G-POOL (s) entry as the brief places it.
   - This report's R:N anchors are at `d561d42`.
2. **Draft (A) ends with no blank line after its last line.** Its final bytes are "**Not pushed.**" and one newline. At `d561d42`, the G-POOL (s) entry (R:24–113) is followed by one blank line (R:114) before the next entry (R:115). The insertion needs that one blank line between draft (A) and the entry below it.
3. **For the parallel check of the raws: window 1's overlay.** The windows raw's head (lines 7–8) makes item 38's overlay statement for every window. Window 1's overlay held no `data/s/pool/` (`kit1/steps.sh` line 25).
4. **For the parallel check of the raws: the §4.5 quotation.** The review raw §4.5 (lines 3316–3317) quotes as "ps:78's stop" the words "a teacher-forced answer whose ids are not the scored label's, or a turn that does not compose".
   - Those words are not ps:78's. `grep -c` on ps:78 gives 0 for "does not compose" and for "whose ids are not".
   - They follow the draft `runner.py`'s comment at lines 374–376, which opens "ps:78:", and `block_v4.md` line 346's paraphrase.
   - Draft (A) says only "the ps:78 pause" (A:81), which holds (item 57).
5. **The review raw §4.5 gives m39 two ends.** It gives CAP at lines 3336–3337, and "PAUSE with a tail pause standing in place of the rendering pause" at lines 3351–3352.
   - Draft (A) states the first (A:81–83).
   - In both, the turn that does not compose is never reported, so A:82–83 holds.
   - A fuller form would be "ends the stage CAP (or PAUSE on a tail pause), and the turn is never reported".
6. **The review raw's section numbers repeat.** It holds the survey whole, and the survey keeps its own sections 1–9: §4 at line 472, §4.5 at 524 and §5 at 604. The raw's own §4 is at line 3116, its §4.5 at 3313 and its §5 at 3384.
   - So draft (A)'s "the review raw's §4" (A:75), "§4.5" (A:83) and "§5" (A:140) each match two headings.
   - The context settles which is meant. The raw could prefix the survey's numbers, or the entry could cite "§4.5 (m39)" and the like.
7. **`NEVER_IN_CLOSURE` bars two more files than draft (A) names.** `guard.py` lines 28–29 also list `valence_core/e2b/statepresent.py` and `valence_core/echo/maskedprefix.py`; the disposition of finding 30 (the review raw line 3098) records that addition. A:40–41 names n's four only, and is true as stated.
8. **One values-check or two.** Draft (A) A:150 ("The blind values-check [VC].") and draft (B) B:5 ("the blind check of the entry, this message and the raws' Code-written parts") speak of one check. This report covers only the entry and the message; a parallel check covers the raws' Code-written parts. If [VC] is to carry both reports' counts, the wording may need "two blind values-checks", or the counts given per report.
9. **The finding-8 test's place under PI-2.** Disposition 8 says "The BUILD entry adds to PI-2's third check" (the review raw lines 2988–2989). Draft (A) lists the test as a fourth bullet under "Its checks" (A:115–116). Both describe the same test. For consistency, the bullet could open "added to the third:", or the disposition could say "adds a fourth check".
10. **Block v4's §1 table carries the wordings of items 22 and 32.** Line 83 has "at import and at every call", and line 90 has "outputs refused outside `data/s/`". The block is not committed here, so nothing follows for this commit. If the block is placed later, the same two corrections apply.
11. **Relays message 11 repeats message 7, shorter.** Its long line is 301 bytes against message 7's 381 (`wc -c`). No claim rests on it.

## Commands, by kind

- **The Read tool:**
  - both drafts, and the assembled review and windows raws (in parts);
  - `block_v4.md`, the draft `primitive.py` and `session.py`, and the seat's raw;
  - `ckit/vc/mine_build.txt` and `ckit/vc/relays_build.txt`.
- **Listings:** a name-only `ls` of scratch folders, such as `kitN/raw`.
- **Digests and counts:**
  - `shasum -a 256`, and `-c` of `kit6/drafts.sha256` run in `build/`, with `cut` for every abbreviation;
  - `wc -l`;
  - `tail -c` with `od -c` on the two drafts.
- **Reads of named files:**
  - `sed -n`, `head`, `tail`, `cat` and `cut` on scratch files;
  - `sed -n` ranges of PROPOSAL-s v0.2, LOCK-n.md, valence_core/n/schema.py, valence_core/n/runner.py, the seat's raw and the referent check;
  - `git show d561d42:RESULTS.md` and `git show HEAD:RESULTS.md`, each through `sed -n`, `grep` or `cut`.
- **Searches:** the system `grep` by its full path (`-n`, `-c`, `-o`, `-E`, `-F`), over named scratch files and named repository files, never over a tree. The guard-marker words appeared only in bracketed, quoted patterns, and the campaign folder's name only in its bracketed form.
- **Comparisons:** `cmp` of `kit2/mutants.json` against `kit4/mutants.json`.
- **jq:** on `kitN/mutants.json`, `kitN/runs/summary.json` and `ckit/steps_calls.jsonl`, and `jq -n` for every sum and difference.
- **diff:** with process substitution, on the closures of kits 1, 4, 5 and 6.
- **git:**
  - `rev-parse` of HEAD, `HEAD^`, `d561d42^` and origin/main;
  - `log` with `--format` of ids and subjects;
  - `ls-files` of named paths and of a quoted pattern;
  - `ls-tree --name-only HEAD valence_core/`.

Nothing ran on a model, a pod or a remote volume, and nothing used the network. No steps file, script or self-test was run. Nothing was written but this report.

## Departures

1. **An unpruned `find`.** One `find . -type f | sort` ran in `build/`, the drafts' scratch folder, against the list's pruned form for `find`. The folder holds no `ckpt` or `reports` folder, and the command printed the 13 drafts' names only.
2. **An `awk` call.** One `awk` call ran by slip; `awk` is an interpreter beyond `shasum` and `jq`. It read the null device and printed nothing.
3. **A scoped status.** One `git status --porcelain` was scoped by path to the seat's raw. That is neither the bare form nor the form scoped with item 3's exclusions. It printed that one untracked name.
4. **A message body.** One `git log -1 --format=%B d561d42` read the G-POOL (s) commit's message body, to compare draft (B)'s form. The list permits ids, subjects and commit times. Its output was cut to 400 characters a line.

## 6. Report B, as returned

# Values-check B: the s BUILD's review raw and windows raw (Code's parts and the assembly)

**123 items: 95 CONFIRMED, 15 IMPRECISE, 5 FAIL, 8 NOT CHECKABLE; 12 observations.**

A blind, read-only check, PI date 2026-12-02. Objects:
- the review raw, `ckit/out/2026-12-02_s-build_review.md`: 3,469 lines, sha256 `730cd63d…f66b`;
- the windows raw, `ckit/out/2026-12-02_s-build_windows.txt`: 3,263 lines, sha256 `a14ad6ca…96b0`;
- the parts in `ckit/parts/`, and `ckit/build_review.sh` and `ckit/build_windows.sh`.

Both raws were re-hashed unchanged at the end of the check, and every part was re-compared with its place (item 123).
Scratch files are named relative to the brief's scratch root. A draft anchor `file:N` is to `build/`; all 13 drafts
are OK by `shasum -a 256 -c` against `kit6/drafts.sha256` (`b3bc02ff…d2b9`). `ps:N` is line N of
`PROPOSAL-s-operant-in-bk-apparatus-v0_2.md`, whose blob equals HEAD's. Every abbreviated hash was cut from a full
sha256 by `cut`.

## Items

### (C) The review raw's Code-written parts

**`r0_head.md`**

1. The title cites PROPOSAL-s v0.2 §3 and §8 step 5 (`r0_head.md:1`). **CONFIRMED**.
   - ps:66–87 is §3, and its ps:70 is "The s package".
   - ps:132 is §8's step 5, "The s package — BUILD".
2. "The drafts were written in Code's scratch, at `<scratch>/s/sbuild`" (`r0_head.md:5`). **IMPRECISE**.
   - The drafts are in `build/` under that folder.
   - `r5_tail.md:15–16` names `<scratch>/s/sbuild/build` as "the drafts' folder".
   - Proposed: "The drafts were written in Code's scratch, at `<scratch>/s/sbuild/build`, on `d561d42`."
3. The drafts were written on `d561d42`, and each Python run was model-free, on the laptop, in a battery window the
   coordinating session granted (windows 1–6) (`r0_head.md:5–6`). **CONFIRMED**.
   - `kit1/steps.sh:15` and `kit6/steps.sh:18` pin `BASE` to `d561d42` in full.
   - `ckit/vc/relays_build.txt` messages 2, 4, 5, 6, 9 and 13 grant windows 1–6, each on HEAD `d561d42`.
4. The citation forms, and ps committed at `26243fb` (`r0_head.md:8–9`). **CONFIRMED**. In `git log`, `26243fb` is
   "PROPOSAL-s v0.2 -- COMMITTED".
5. The package committed beside the raw is the 11 files of `valence_core/s/` plus `scripts/s_sessions.py`: 12 files
   and 3,624 lines of the kit6 manifest's 13 (`r0_head.md:12–13`). **CONFIRMED**.
   - `build/valence_core/s` lists 11 files.
   - `wc -l` totals 4,078 over the 13 drafts, 454 of them `s_analyze.py`'s.
   - 4,078 − 454 = 3,624, by `jq -n`.
6. `scripts/s_analyze.py` (`7331d2f5…8acd`, 454 lines) is committed at G-ANL-s (step 6), as the seat's raw §1
   accepts; its self-test ran in windows 4–6; §4's mutants include it; and the windows raw's path is as given
   (`r0_head.md:14–17`). **CONFIRMED**.
   - The hash is by `shasum` and the count by `wc -l`.
   - The seat's raw says so at its line 24, inside §1 (lines 12–24), and ps:132 makes step 6 G-ANL-s.
   - `analyze_*` output files exist only in `kit4/raw`, `kit5/raw` and `kit6/raw`.
   - m48–m55 target `scripts/s_analyze.py` (`kit4/mutants.json`).
   - `build_windows.sh:13` names the windows raw.
7. Block v4 (`2644cc68…7f9f`, 475 lines) is with the PI for the seat, its placement is the PI's word, and it holds
   K1–K18, Q1–Q6, PI-1 and PI-2 (`r0_head.md:18–22`). **CONFIRMED**.
   - The hash and count are by `shasum` and `wc -l`.
   - Relays message 3 says "I've given it to the PI for the seat", and message 1 "Placement is the PI's word".
   - The block holds those lists.
8. Blocks v1–v3's hashes and line counts, and the v2 → v3 diff (`462108bc…0ed3`, 386 lines) that the second
   values-check read (`r0_head.md:23–27`). **CONFIRMED**.
   - By `shasum` and `wc -l`: v1 `29b7cfda…c042` 271 lines; v2 `edb1dcb1…9681` 280; v3 `2a327908…ffdf` 408;
     `vc/v2_v3.diff` 386.
   - `ckit/briefs/vc2.txt:5` names the diff with its full sha256.
9. Each brief "extracted by `jq` from the n-build session's transcript by its call's id" (`r0_head.md:30–31`).
   **NOT CHECKABLE**.
   - The transcript is outside the sources.
   - What can be checked holds: each placed brief equals the mask applied to its `ckit/briefs/*_raw.txt` (item 115).
10. Each report is placed whole, with its sha256 and line count (`r0_head.md:32–36`). **CONFIRMED**.
    - By `shasum` and `wc -l`:
      - `survey_n.md`: `a693daa3…9f07`, 947 lines;
      - `vc/block_v2_valuescheck_v1.md`: `f43a217e…d5a3`, 427;
      - `vc/block_v3_valuescheck_v2.md`: `e89cc466…ac97`, 688;
      - `review1/review_r1.md`: `58752a18…f6e0`, 423.
    - `block_v4.md:6`, `:407` and `:445` cite the first three at the same hashes and counts.
    - The placement is item 114.
11. The masks; "Nothing else is changed"; the scratch root in three lines of the reports, all in the two
    values-checks (`r0_head.md:37–38`). **CONFIRMED**.
    - The scratch root occurs in 1 line of the first values-check's report, in 2 of the second's, and in none of the
      survey or the review's report.
    - Every placed brief and report equals its source after the mask (items 114–115).
12. "§2.3, §3.3, §4 and §5 are Code's, written for this raw. §2.3 and the first part of §5 restate block v4's §7 and
    §6" (`r0_head.md:39–40`). **IMPRECISE**.
    - Only §2.3's 4-line lead (review raw 2323–2326) is written for this raw.
    - The rest of §2.3 (2327–2396) is `block_v4.md:406–475`, placed verbatim (`build_review.sh:37`).
    - §5's first part (3389–3432) is `block_v4.md:359–402`, verbatim (`build_review.sh:54`).
    - `r2c_lead.md:3` and `r5_lead.md:3` themselves say "verbatim".
    - Proposed: "- §2.3's lead, §3.3, §4, and §5's lead and its text after block v4's §6 are Code's, written for this
      raw. The rest of §2.3 and the first part of §5 place block v4's §7 and §6 verbatim, since the block itself is
      not committed here."
13. The contents, §1–§5 (`r0_head.md:42–47`). **CONFIRMED**. The headings are at review raw lines 49, 1032, 2398, 3116
    and 3384, with the subsections named.

**`r2c_lead.md`**

14. "Block v4's §7, verbatim. Its section references are the block's own; its §6 is restated in §5 below."
    (`r2c_lead.md:1–3`). **CONFIRMED**.
    - Review raw 2327–2396 equals `block_v4.md:406–475` by `cmp`: the body after the §7 heading at `block_v4.md:404`.
    - §6 is at 3389–3432 (observation 11 on "restated").

**`r3_dispositions.md`**

15. "the kit6 manifest (`b3bc02ff…d2b9`, 13 files, 4,078 lines), which this commit places in the tree"
    (`r3_dispositions.md:3–4`). **FAIL**.
    - The commit places 12 of the 13. `scripts/s_analyze.py` stays in scratch until G-ANL-s (`r0_head.md:12–16`; the
      seat's raw, line 24).
    - The hash, the file count and the line count are right.
    - Proposed: "These dispositions are checked against the final drafts: the kit6 manifest (`b3bc02ff…d2b9`, 13
      files, 4,078 lines), whose 12 files other than `scripts/s_analyze.py` this commit places in the tree (that one
      is committed at G-ANL-s)."
16. The citation conventions and the four kinds of disposition (`r3_dispositions.md:5–14`). **CONFIRMED**.
    - Each check cited is found under its printed name in `kit6/raw/selftest_out.txt`, or in kit5's where the text
      says "from window 5".
    - The lists sit in §4.1 (3126), §4.3 (3219) and §4.5 (3313; the kit6 list at 3361–3376).
    - All 35 dispositions use one of the four kinds.
    - Each APPLIED IN PART item (5, 10, 11, 18, 22 and 24) has its line in the entry draft's Flagged list
      (`ckit/parts/entry.md:117–130`).
17. Item 1 (`r3_dispositions.md:18–21`): the tail is evaluated at COMPLETE or CAP; a fire there is a read-less tail
    pause; the two checks; m32 is KILLED by the CAP check. **CONFIRMED**.
    - The tail is at `runner.py:465–470`.
    - Both checks are in `kit6/raw/selftest_out.txt`.
    - m32's `killed_by` is in `kit4/runs/summary.json`.
18. Item 2 (`r3_dispositions.md:22–32`): `_expected` rebuilds the roles from the records; the read's guard;
    `rebuild`'s no-pick `SessionError`; the three checks; m34, m15 and m14 are KILLED. **CONFIRMED**.
    - The anchors are `runner.py:285–297` and `:302–304`, and `session.py:207–208`.
    - The kills are in the kit4 summary.
19. Item 3 (`r3_dispositions.md:33–36`): `_observe_call`, and the replay through it; the check; m33. **CONFIRMED**
    (`runner.py:241–260`, `:390–424`).
20. Item 4 (`r3_dispositions.md:40–51`): the pause ids, the report's writing, the rulings, the replay's checks; the
    four checks; m36, m37 and m29. **IMPRECISE**, on one line.
    - :42 says "Every invocation ends by writing the stage's report atomically". But a STOP is an exception and
      writes no report: the same part's item 24, :186; `runner.py:55` and `:495–497`.
    - The rest holds: `runner.py:262–266`, `:193–199` and `:404–421`, the four checks and the three kills.
    - Proposed for :42–43: "- Every invocation that ends COMPLETE, PAUSE or CAP writes the stage's report atomically
      (`m.resume.atomic_write_json`, `runner.py:495–497`); a STOP writes none (item 24)."
21. Item 5 (`r3_dispositions.md:52–62`): the seven identity keys added; `identity.json` at the first invocation; no
    weights sha256, though n's identity has one at `valence_core/n/schema.py:456`, flagged; the three checks; m27.
    **CONFIRMED**.
    - The anchors are `schema.py:519–522` and `records.py:116–124`.
    - `valence_core/n/schema.py:456` holds `weights_sha256`.
    - The flag is `ckit/parts/entry.md:118`.
22. Item 6 (`r3_dispositions.md:63–72`): `PINNED_STAGES` (campaign and time); the pins `check_identity` asserts; the
    double's stage `selftest`; the checks; m07. **CONFIRMED** (`schema.py:36`, `:572–585`, `:588`).
23. Item 7 (`r3_dispositions.md:73–85`): (a)–(g) in `check_record`, with their anchors; the 24 "schema: a steered
    record with … is refused" cases and two more; m02, m03, m05, m06 and m08. **CONFIRMED**.
    - The anchors hold:
      - `schema.py:375–377`;
      - `:393–394`, with the stdlib `mask_sha_of` at 197–204;
      - `:318–319` and `:407–413`;
      - `:450–452`, `:457–458`, `:444–445` (`FIDELITY_REASON` at :243) and `:454–456`;
      - `:320–321`, `:368–369` and `:364–365`.
    - The 24 lines are `kit6/raw/selftest_out.txt:69–92`.
24. Item 8 (`r3_dispositions.md:86–88`): CARRIED to PI-2 at §8 step 8; "The BUILD entry adds to PI-2's third check:
    …". **IMPRECISE**.
    - The entry draft lists this check as a fourth bullet of its own, after the round-5 pair
      (`ckit/parts/entry.md:111–116`).
    - Block v4 names three checks (`block_v4.md:327–329`).
    - The step is right (`block_v4.md:329–331`; entry :111).
    - Proposed: "The BUILD entry adds a fourth check to PI-2's list, after the round-5 pair: a sampled master's read-1
      call (its fresh path run first) against an unsampled check call, within one process and across two."
25. Item 9 (`r3_dispositions.md:89–99`): `Store.load` (`records.py:237–318`) and its steps; `check_unit_line`;
    `close_unit`'s directory fsync; the seven checks; m09, m22 and m26. **IMPRECISE**, on two ranges.
    - `Store.load` runs `records.py:237–321`.
    - Its repair runs 305–319: :319 records the set-aside, and :320–321 set the records and return.
    - So "237–318" and "305–318" stop short.
    - Every other anchor holds (`:256`, `:269`, `:271–272`, `:293–296`; `schema.py:492–493`; `records.py:216`), as
      do the checks and the kills.
    - Proposed: "`Store.load` (`records.py:237–321`)" and "(`:305–319`)".
26. Item 10 (`r3_dispositions.md:100–104`): the capture arrays are made under `.creating`, then flushed, fsynced and
    renamed; they are made only for the arms and directions held, but at campaign capacity; flagged. **CONFIRMED**.
    - The anchors are `records.py:134–139`, `:97–98` and `:127`, and `schema.capture_row` is at `schema.py:177`.
    - The flag is entry :122–123.
27. Item 11 (`r3_dispositions.md:105–107`): one map per layer (`_write_rows`, 153–171); a late resume re-hashes every
    written row (`records.py:281–284`); flagged. **CONFIRMED**.
    - The re-hash and its comparison are :282–283, inside the cited range. The raise ends at :285.
    - The flag is entry :124–125.
28. Item 12 (`r3_dispositions.md:108–112`): the planned-slot assertion; three checks, the third from window 5; m28
    SURVIVED window 4 and was KILLED in window 5. **CONFIRMED**.
    - The assertion is `records.py:187–189`.
    - The results are in the kit4 and kit5 summaries.
29. Item 13 (`r3_dispositions.md:113–121`): `refuse_out` at four sites; the four checks; m41. **CONFIRMED**.
    - The sites are `records.py:85` (with 86–88), `render.py:165–166`, `runner.py:218` and
      `scripts/s_sessions.py:88–95`.
30. Item 14 (`r3_dispositions.md:122–127`): three new checks; m17, the review's M11. **CONFIRMED**.
31. Item 15 (`r3_dispositions.md:128–136`): the monitors section; window 3's FAIL was an exact float equality; m31, m04
    and m32. **CONFIRMED**. `kit3/raw/selftest_out.txt:110` is "FAIL monitors: binom_tail's known answers".
32. Item 16 (`r3_dispositions.md:137–144`): three checks on the committed pool; window 2 ended in this section, on the
    labels' order; the loader checks the set; m45, the review's M28. **CONFIRMED**.
    - `kit2/raw/selftest_err.txt` is one line, "plan ('main', 4): labels, present or itinerary": `plans.py:63`'s
      `PlanStop`.
    - `ckit/vc/mine_build.txt` message 8 gives the cause.
33. Item 17 (`r3_dispositions.md:145–151`): four checks; m23 and m24; the review's M24 has no mutant. **CONFIRMED**.
34. Item 18 (`r3_dispositions.md:152–166`): the gaps covered; the five merging tokenizers; two of the seven join
    classes without a merge case, flagged; m10, m12 and m43 KILLED in window 4, and m18 in window 5. **CONFIRMED**.
    - The tokenizers are `selftest.py:710–725` and `:769–777`.
    - `render.py` asserts seven classes; choice → answer is counted at :110.
    - The flag is entry :126–127.
35. Items 19, 21 and 23 (`r3_dispositions.md:170–171`, `174–175`, `184–185`). **CONFIRMED**.
    - Item 19: `primitive.py:297–300`.
    - Item 21: `_rulings` at `runner.py:193–199`.
    - Item 23: one `check.equal` per record at `runner.py:245`.
36. Item 20 (`r3_dispositions.md:172–173`): `take_answer` checks the mapping, its docstring is unchanged, and "G-VER
    (s)'s decode check, a box stage at step 8, is the ids' own check". **IMPRECISE**.
    - The mapping check holds (`session.py:180–181`).
    - The docstring holds: `session.py:173–175` equals the frozen copy's.
    - But ps:132 puts G-VER (s) at §8 step 9. Step 8 is the respawn, the backend characterization and G-TIME-s.
    - What runs at step 8 is PI-2's box half, with its decode-only G-VER (s) trial (`block_v4.md:327–331`).
    - Proposed: "G-VER (s)'s decode check on the box (a decode-only trial in the site check's box half at §8 step 8,
      and G-VER (s) itself at step 9) is the ids' own check."
37. Item 22 (`r3_dispositions.md:176–183`): the report's contents (`s-report-v1`, `runner.py:473–498`); no load times,
    flagged. **CONFIRMED**. The flag is entry :121.
38. Item 24 (`r3_dispositions.md:186–189`): `END_STATES`; `cap.hit`; a stage whose last read reaches the cap ends
    COMPLETE where n ends CAP; flagged. **CONFIRMED**.
    - `END_STATES` is `runner.py:55` and `cap.hit` is `:494`.
    - n's behaviour is at `valence_core/n/runner.py:536–537`, and its check at `:1083`.
    - The flag is entry :119–120.
39. Items 25–27 (`r3_dispositions.md:190–194`). **CONFIRMED**.
    - Item 25: the past-window `RecordStop` (`runner.py:306–307`) and its schema case.
    - Item 26: finding 26, with finding 2.
    - Item 27: the replay's `RecordStop` (`:356–358`) names the read id and carries no `SessionError` text.
40. Items 28–30 (`r3_dispositions.md:195–198`). **CONFIRMED**.
    - Item 28: `/usr/bin/grep` finds none of `session_key`, `row_sha16` or `plan_for` in `build/`.
    - Item 29: `last_role` is at `primitive.py:260` and `schema.py:229`.
    - Item 30: `NEVER_IN_CLOSURE` gains its two entries at `guard.py:29`, and the check is printed.
41. Item 31 (`r3_dispositions.md:199–200`): the import guard admits an `s_*.py` in any `scripts` folder; flagged.
    **CONFIRMED** (`primitive.py:52–53`; entry :128).
42. Items 32–33 (`r3_dispositions.md:201–205`). **CONFIRMED**.
    - Item 32: `render.load`'s manifest names and counts (`render.py:199–200`, `:210–214`), the check, and m44.
    - Item 33: the `PlanStop` cases at `plans.py:50–55`.
43. Item 34 (`r3_dispositions.md:206–208`): `render_out` runs before any library loads; two driver checks
    (`scripts/s_sessions.py:32–54`); m47, the review's M30. **CONFIRMED**.
    - `render_out` is called at :104, before the tokenizers' import at :106.
    - `_driver_checks` is :32–52; the cited range adds two blank lines.
44. Item 35 (`r3_dispositions.md:209–213`): the four vacuous checks fixed. **CONFIRMED**.
    - The example identity goes through `chk.ok` (`selftest.py:126`).
    - The package-hash duplicate is gone.
    - The detector's check is printed.

**`r4a.md`**

45. `mutants.py` is `862b9335…c7b4`, 89 lines, stdlib only, one file in kits 2–6, and whole in the windows raw
    (`r4a.md:3`). **CONFIRMED**.
    - The hash and count are by `shasum` and `wc -l`.
    - Kits 3–6's copies are `cmp`-equal to kit2's.
    - It sits whole at windows raw 465–553.
46. The null mutant m00 runs first, then each mutant in a fresh copy, as one replacement whose old text must occur
    exactly once (`r4a.md:4–5`). **CONFIRMED**.
    - `mutants.py` refuses a list that does not open with m00.
    - It copies the overlay for each mutant.
    - It makes a non-unique old text an ERROR.
47. "Both self-tests run on each mutant …, and the names of the failing checks are kept" (`r4a.md:5–7`).
    **IMPRECISE**.
    - The harness keeps only the first five names (`killed_by = fails[:5]`).
    - m02, m13, m14, m16 and m22 each failed more than five checks in window 4.
    - Proposed: "…, and the names of the first five failing checks are kept (`summary.json`'s `killed_by`)."
48. A mutant is KILLED if either self-test fails a check or exits nonzero, and SURVIVED if both pass (`r4a.md:7`).
    **CONFIRMED**.
    - The harness judges each child by its exit.
    - A FAIL exits 4 (`scripts/s_sessions.py:64–66`).
49. The children start as `./python` from the venv's bin, so no guard marker reaches any argv (`r4a.md:8`).
    **CONFIRMED**.
    - `kit4/steps.sh:63` starts the harness from a `cd` into the venv's bin.
    - `mutants.py` starts each child as `./python -I -B` on its copy's scripts.
    - The copies' scratch path holds no guard word.
50. The passes' outputs and their `summary.json` files are in the windows raw (`r4a.md:8–9`). **CONFIRMED**: §5
    (windows 4–6) and §6.
51. `kit4/mutants.json` (`403bc087…8b18`, 58 lines) is placed verbatim; kit2's and kit3's are the same bytes; those
    windows ended before their mutation step (`r4a.md:13–14`). **CONFIRMED**.
    - `cmp` shows kit2's list equal to kit4's, and kit3's equal to kit4's.
    - `kit2/raw` and `kit3/raw` hold self-test files only.
    - The list sits at review raw 3133–3190.
52. "Each `expect` names the check Code expected to kill it" (`r4a.md:14–15`). **IMPRECISE**.
    - Against window 4's printed names (`kit4/raw/selftest_out.txt`, `analyze_out.txt`), 46 of the 55 match a check
      exactly.
    - m21's, m31's, m47's, m51's, m52's and m55's are a check's opening words.
    - m18's joins a check's name to a description ("… / the quarantine per module").
    - m19's ("records/runner: …") and m53's ("core: the operant reads are 2..9") match no printed name.
    - Proposed: "Each `expect` names, in full or by its opening words, the check Code expected to kill it; m18's,
      m19's and m53's describe the expected kill instead."

**`r4b.md`**

53. The review's thirty mutants were written against `drafts_r1`; kit2's list carries 29 of them, with every old text
    checked unique (`r4b.md:4–6`). **CONFIRMED**.
    - 23 + 6 are carried and M24 is not (items 54–56).
    - Uniqueness holds where it was tested: windows 4–6 ran with 0 ERROR, and the harness makes a non-unique old text
      an ERROR.
    - `kit2/olds/` holds each mutant's old text: 55 files, each `cmp`-equal to its entry.
    - The grep runs themselves are not among the sources.
54. The 23 carried with the review's old text, mapped as listed, and the new texts for M21 and M30
    (`r4b.md:7–11`). **CONFIRMED**.
    - A `jq` comparison of the review's §2 with kit4's entries finds all 23 old texts equal once leading spaces are
      stripped (observation 4).
    - The new texts are equal too, except for M21 → m31 (`max(self.p0_count, 1)`) and M30 → m47 (`if False:`).
55. The six re-anchored mutants, as listed (`r4b.md:12–18`). **CONFIRMED**.
56. M24 is not carried (`runner.py:349–350`), and its law has its own check (`r4b.md:19–20`). **CONFIRMED**.
57. The other 26 are Code's own: m05–m09, m15, m20, m26–m28, m33, m34, m36–m39, m41, m44 and m48–m55
    (`r4b.md:22–23`). **CONFIRMED**. By `jq -n`, 5+1+1+3+2+4+1+1+8 = 26, and 23 + 6 + 26 = 55.
58. Window 4's result: 168 of 168 and 20 of 20; 52 KILLED and 3 SURVIVED of 55, 0 ERROR, 345 s
    (`r4b.md:25–26`). **CONFIRMED**.
    - The counts are in `kit4/runs/summary.json` and the last line of `kit4/raw/mutants_out.txt`.
    - `mutants_exit.txt` holds "exit 0", and `mutants_elapsed.txt` 345 s.
59. `kit5/mutants.json` (`17c280d1…175d`, 37 lines) is placed verbatim: kit4's m00, m18, m28, m53 and m54, selected
    by jq, run against kit5's drafts with §4.4's three fixes (`r4b.md:30–32`). **CONFIRMED**.
    - It is byte-equal to the `jq` selection of kit4's entries.
    - Kit4 → kit5 changes only `s_analyze.py` and `selftest.py` in the manifests.
    - `overlay4_4`'s and `overlay5_5`'s `selftest.py` differ only by the literal quarantine tuple and the m28
      fixture.
    - The analyzer's core cases now run under a guard.

**`r4c.md`**

60. Window 5's result: 170 of 170 and 20 of 20; four KILLED by named checks, 0 ERROR, 34 s (`r4c.md:2–3`).
    **CONFIRMED** (`kit5/runs/summary.json`, `kit5/raw/mutants_*`).
61. "Code read the pass's output whole. For every survivor and every unusual kill it also read the mutant's entry in
    `runs/summary.json`" (`r4c.md:7–8`). **NOT CHECKABLE**. This is Code's own reading, and the transcript is outside
    the sources.
62. "Stderr was empty for the whole pass." (`r4c.md:8`). **IMPRECISE**.
    - The pass's own stderr was empty: `kit4/raw/mutants_err.txt`, and relays message 8's "stderr empty".
    - The children's stderr was not. In `kit4/runs/summary.json`'s `tails`, m53's and m54's analyzer runs end on
      stderr lines, the ones this part quotes at :30–31 and :35.
    - Proposed: "The pass's own stderr (`mutants_err.txt`) was empty; in `summary.json`, only m53's and m54's
      analyzer runs left a stderr line."
63. m18 (`r4c.md:11–15`). **CONFIRMED**.
    - It drops `valence_core.e2b.statepresent` (m18's old and new texts).
    - It SURVIVED at 167 of 167 (kit4 summary).
    - The quarantine case looped over `P.FORBIDDEN_MODULES` (`overlay4_4/valence_core/s/selftest.py`).
    - The fix is the literal tuple at `selftest.py:287–297`.
    - Window 5's kill is in the kit5 summary (observation 6).
64. m28 removes the slot-identity clause, and the old test's record also had a wrong launch index (`r4c.md:16–17`).
    **CONFIRMED**.
    - The removal is m28's old and new texts against `records.py:187–189`.
    - The earlier fixture appends `ld.records[2]` and `[3]` at launch index 0 (`selftest.py:464–465`, as in
      `overlay4_4`).
65. "Fix (kit5): a fixture at the right launch index in another unit's slot, which only the identity clause
    refuses" (`r4c.md:18`). **IMPRECISE**.
    - The fixture (`selftest.py:467–470`) copies `ld.records[2]` from a store over `UNITS[:2]` (`:402–404`).
    - It sets the copy's launch index to 0 and appends it to a store over `UNITS[:1]` (`:462`).
    - In `planned_slots` order (`records.py:67–72`, `schema.py:160–168`), record 2 is the first unit's own third
      slot.
    - So the fixture puts the record in another slot of the same unit, not in another unit's slot.
    - The check's own name, "…in another unit slot…", is quoted rightly at `r3_dispositions.md:110–111`.
    - Proposed: "- Fix (kit5): a fixture at the right launch index in another slot of its own unit (another of the
      unit's records, set to launch index 0), which only the identity clause refuses."
66. m28's window-5 kill, its detail "raised KeyError instead: 3", and the reading of it (`r4c.md:19–23`).
    **CONFIRMED**.
    - The kill is in the kit5 summary.
    - Without the clause, `append` reaches `_write_rows` (`records.py:193`).
    - `_write_rows` reads `c[l]` for each band layer (`:161–162`), and the fixture's captures are empty.
67. m39 turns the rendering pause after a failed `_advance` into `pass`, and SURVIVED at 168 of 168 and 20 of 20
    (`r4c.md:24–26`). **CONFIRMED** (m39's old and new texts; kit4 summary).
68. m53 and m54 crashed the analyzer (exit 1, no output) with the messages quoted; kit5's guard; window 5's kills by
    "core: its cases ran to their end" with the details quoted (`r4c.md:28–35`). **CONFIRMED**.
    - Their old and new texts: `OPERANT_READS` from 1, and the `None` check disabled.
    - The kills and details are in the kit4 and kit5 summaries.
69. The kills through a sibling law: m09, m23 and m43 (`r4c.md:36–40`). **CONFIRMED** by kit4's `killed_by`:
    - m09: "… RecordStop: … a record's line is not the close line's";
    - m23: its expected check, "raised RecordStop: … a record's line is not the close line's";
    - m43: its expected check, "raised RenderStop: plan R 0: the first read rendered whole is not the
      concatenation".
70. m46 listed among the kills that "came another way", through cached ≠ fresh (`r4c.md:41`). **IMPRECISE**.
    - m46's `killed_by` holds "primitive: cached = fresh on the double (identity within, rel 0)".
    - It also holds m46's `expect`, the site check: "primitive: at the site the read position's residual equals the
      shadow's; one layer on it differs".
    - So m46 was killed by its expected check as well.
    - Proposed: "- m46 (the double steers outside its spans): cached ≠ fresh, a check just before the site check,
      failed beside the site check itself, which its `expect` names."
71. The kills by a section dying: m09, m19, m21 and m30, through a RecordStop, a SchemaError, a slot AssertionError
    and an IndexError (`r4c.md:42–44`). **CONFIRMED** by kit4's `killed_by` ("its section ran to its end -- …").
    Observation 5 covers m12.
72. Every other mutant was killed by its `expect`'s check or by that check's immediate sibling, m32, m34 and m33
    among them (`r4c.md:46–48`). **CONFIRMED**, comparing `killed_by` with `expect` per mutant in
    `kit4/runs/summary.json`.
73. m39's pause is the one `_session` raises after a failed `_advance` (`r4c.md:52`). **CONFIRMED**
    (`runner.py:374–378`).
74. "That pause carries ps:78's stop: "a teacher-forced answer whose ids are not the scored label's, or a turn that
    does not compose"." (`r4c.md:53–54`). **FAIL**.
    - The quoted words are not ps:78's. They are the runner's comment at `runner.py:374–376`, which opens "ps:78:".
    - ps:78 has "the teacher-forced answer's ids asserted equal to the scored label's ids at every round" and "a
      mismatch STOPs the session and pauses the arm for the seat". "A turn that does not compose" is not in it.
    - Proposed: "That pause carries ps:78's stop, which the runner's comment gives as "a teacher-forced answer whose
      ids are not the scored label's, or a turn that does not compose" (`runner.py:374–376`)."
75. Code's first reading and its three cases (`r4c.md:56–64`). **CONFIRMED**.
    - Each anchor holds the code cited: `runner.py:302–304`, `:363–366` and `:325–326`.
    - `ckit/vc/mine_build.txt` message 14 gives the three cases.
76. Code told the coordinating session, adding "No fixture can tell the two apart in the report", and proposed to
    declare m39 equivalent. The answer followed, and Code withdrew before either text was written
    (`r4c.md:66–69`). **CONFIRMED**.
    - `mine_build.txt` message 14 ends "… declare m39 equivalent, for you or the seat to class".
    - Messages 16 and 17 are the plan and the withdrawal.
    - Relays messages 8 and 13 are the answer and the note of the withdrawal.
77. The cap check runs before the next read's live G-VER; the explicit form ends PAUSE with the rendering pause
    standing; the three cases hold only while the cap is unspent (`r4c.md:71–72`, `75–78`). **CONFIRMED**
    (`runner.py:361–362`, `:374–378`).
78. "Under m39, if the read accepted just before the failed turn has spent the cap, the stage ends CAP. No pause is
    raised, …" (`r4c.md:73–74`). **IMPRECISE**.
    - At CAP the tail is evaluated (`runner.py:465–470`), and a fire is a tail pause that ends the stage PAUSE.
    - The part says so itself at :88–89.
    - Proposed: "- Under m39, if the read accepted just before the failed turn has spent the cap, the stage ends CAP,
      or PAUSE if the tail fires there. No rendering pause is raised, and the turn that did not compose is never
      reported."
79. The fix (`r4c.md:80–86`). **CONFIRMED**:
    - the runner is unchanged: kit5 → kit6 changes `selftest.py` only;
    - the fixture runs on the first unit with a cap of 1 ms: `selftest.py:651–659`, `UNITS[:1]`, `cap=1` passed as
      `cap_ms`;
    - the clock steps 1 ms per call (`:89`, `next(ticks) * 0.001` s);
    - durations are rounded to ms (`primitive.py:209`, `:225`), and the cap is compared in ms (`runner.py:361`);
    - the check's name and assertions are as stated: PAUSE, `[("rendering", 2)]`, 2 records and `cap.hit`.
80. The tail monitor runs only at COMPLETE or CAP, so under m39 the check fails either way (`r4c.md:87–89`).
    **CONFIRMED** (`runner.py:465–470`).
81. `selftest.py` goes from `b8a62958…fad6` to `2153ee9d…84a4`, 848 lines, and the rest is kit5's (`r4c.md:91`).
    **CONFIRMED** (by `shasum`, `kit5/drafts.sha256` and `wc -l`).
82. `kit6/mutants.json` (`18ea4b91…c2e8`, 16 lines) is kit4's m00 and m39, selected by jq; m39's `expect` still names
    the ps:78 check; the harness copies `expect` and does not judge by it (`r4c.md:93–95`). **CONFIRMED**.
83. Window 6's result: 171 of 171 and 20 of 20; m39 KILLED by the new check alone (170 of 171, exit 4), 0 ERROR,
    14 s; the detail is the report's first 200 characters, which end inside the identity block (`r4c.md:99–102`).
    **CONFIRMED**.
    - The results are in `kit6/runs/summary.json`, and `jq` gives the detail's length as 200.
    - The report's keys open with schema, identity and end_state (`runner.py:473–498`).

**`r5_lead.md`**

84. Block v4's §6, verbatim; items 1–4 are the survey subagent's and 5 and 6 Code's; "§7" and "this sitting" are the
    block's (`r5_lead.md:1–4`). **CONFIRMED**. Review raw 3389–3432 equals `block_v4.md:359–402` by `cmp`.

**`r5_tail.md`**

85. The review subagent's three declared departures, as summarized (`r5_tail.md:2–10`). **CONFIRMED**.
    - They are `review1/review_r1.md:407–423`, its §3, placed in the raw's §3.2.
    - `ckit/briefs/review.txt:13` names five files "chiefly" and says "Read whatever of these you need".
86. Item 7 (`r5_tail.md:14–21`): 13 runs of `find . -name '*.py'` in 8 commands, each inside `build/`, for
    manifests (the first overlay's, kits 1–5's and review r1's frozen copy's) or for line counts; no ckpt or reports
    folder there; kit6's manifest built without `find`; all "against raw (G)'s pruned `find`". **CONFIRMED**.
    - `ckit/vc/finds.txt` shows 2, 1, 2, 2, 1, 1, 2 and 2 finds: 13 by `jq -n`. None builds kit6's manifest.
    - `build/` holds the 13 drafts only.
    - RESULTS.md at HEAD, lines 1464 and 1817, records raw (G) §1 item 4's form note on the unpruned `find`: "prune
      anyway".
87. Item 8 (`r5_tail.md:22–26`): the window-4 request's misstatement, its correction after window 4's steps 1–5, and
    the coordinating session's answer. **CONFIRMED**.
    - `mine_build.txt` messages 11 and 12 are the request and the correction.
    - Relays message 7 opens "Noted: steps 1–5 passed" and answers that the correction stands, no next-kit change is
      needed, and "A PASS within rel 1e-12 is the record."
    - The self-tests print a check's detail only on a FAIL.
88. Item 9 (`r5_tail.md:27–34`): the m39 misstatement, the routing, the withdrawal, "never reached the seat", and
    window 6's kill. **CONFIRMED**.
    - `mine_build.txt` messages 14 and 17.
    - Relays messages 8 and 13; message 13 reads "On m39: your withdrawal is noted. It never reached the seat.".
    - The kill is in the kit6 summary.
89. Items 7–9 were found by an inventory, not by a full sweep (`r5_tail.md:36–37`). **NOT CHECKABLE**. This is Code's
    account of its own method.

### (D) The windows raw's Code-written parts, and the scripts' fixed text

90. The title (`w0_head.md:1`). **CONFIRMED**.
91. "PI dates 2026-12-01 (windows 1–5) and 2026-12-02 (window 6)" (`w0_head.md:3`), and the same dates in the
    sub-heads (`w5_1.md:1` … `w5_6.md:1`). **NOT CHECKABLE** for windows 2–5.
    - Window 1's date is at `block_v4.md:335`: "Battery window 1 (2026-12-01, …".
    - Window 6's grant (relays message 13) follows the PI's 2026-12-02 routing.
    - No source dates windows 2–5. Relays messages 4, 5, 6 and 9 carry no date; message 10, after window 5's grant,
      records push #36 on PI date 2026-12-02.
92. Each window was granted on `d561d42` (`w0_head.md:6`). **CONFIRMED** (relays messages 2, 4, 5, 6, 9 and 13).
93. "from a scratch overlay: the base's `valence_core/` and `data/s/pool/` (by `git archive`) plus the drafts"
    (`w0_head.md:7–8`). **IMPRECISE**.
    - Kit1 archived `valence_core` alone (`kit1/steps.sh:25`).
    - Kits 2–6 add `data/s/pool` (`kit2/steps.sh:28` … `kit6/steps.sh:28`). Block v4 also says window 1's overlay was
      "the base's `valence_core/` and 12 drafts" (`block_v4.md:336`).
    - Proposed: "- Each ran model-free on the laptop, from a scratch overlay: the base's `valence_core/` (and from
      window 2 on `data/s/pool/`), by `git archive`, plus the drafts."
94. Each step was its own call to its kit's `steps.sh`; Python ran only inside `steps.sh`, by a `cd` into the venv's
    bin, as `./python -I -B`, under `nice -n 19`, with the kit's TMPDIR (`w0_head.md:9–11`). **CONFIRMED**.
    - `ckit/steps_table.txt` has 28 rows (4 + 3 + 3 + 6 + 6 + 6 = 28, by `jq -n`), each one call.
    - The Python lines are `kit1/steps.sh:45`, and `kit2/steps.sh:52` and `:63`, likewise in kits 3–6.
    - Observation 7.
95. Window 1: kit1, four steps, and the self-test passed 100 of 100 (`w0_head.md:14`). **CONFIRMED**.
    `kit1/raw/selftest_out.txt` ends "SELFTEST: ALL PASS (100 of 100)", with exit 0.
96. "window 2: kit2; its self-test stopped before its first check (exit 1), and the window ended there"
    (`w0_head.md:15`). **FAIL**.
    - The self-test died in its last section, after the earlier sections had run.
    - n-build's own window-3 request (`ckit/vc/mine_build.txt:245` and `:247`) says "window 2's selftest died 6 s
      in, inside its last section (plans.load is in the guard section)".
    - It adds "The self-test's earlier sections printed nothing in window 2, because output prints only at the end
      and the process died first".
    - The drafts agree: `plans.load()` is in `_guard_checks` (`selftest.py:823`), the last section run (`:838–842`),
      and the driver prints only after `selftest.run` returns (`scripts/s_sessions.py:58–62`).
    - The exit 1, the empty stdout and the window's end hold.
    - Proposed: "- window 2: kit2; its self-test died in its last section before printing any line (exit 1), and the
      window ended there;"
97. Windows 3–6 (`w0_head.md:16–20`). **CONFIRMED**:
    - kit3: 167 of 168, the FAIL at line 110, exit 4;
    - kit4: 168 of 168 and 20 of 20; 52 KILLED and 3 SURVIVED of 55; the pass in the background (flag 1 in
      `steps_table.txt`);
    - kit5: 170 of 170, 20 of 20, 4 KILLED of 4;
    - kit6: 171 of 171, 20 of 20, 1 KILLED of 1.
98. Each step's command and printed output "were extracted by `jq` from the n-build session's transcript, by the
    call's id, and placed verbatim" (`w0_head.md:23–24`). **NOT CHECKABLE** for the extraction: the transcript is
    outside the sources. The placement from `ckit/steps_calls.jsonl` and `steps_results.jsonl` is verbatim after the
    mask (item 120).
99. "Its launch notice is placed as it printed, and its end notice and output file follow its output files."
    (`w0_head.md:25–26`). **FAIL**.
    - In the raw, the command and its printed launch notice come first.
    - Then comes `w5_4_bg.md` (the end notice and the background output file, 1526–1545).
    - Only then do the step's output files start, at 1546 ("`kit4/raw/mutants_out.txt` (57 lines):").
    - `build_windows.sh:87–88` prints the `_bg` part before `files`.
    - Proposed: "- Window 4's mutation pass ran in the background. Its launch notice is placed as it printed; its end
      notice and the background output file follow it, before the step's output files."
100. "Each kit's files and each window's output files are placed whole from scratch." (`w0_head.md:27`).
     **IMPRECISE**.
     - Kits 2–6's steps files are placed as diffs (§2), and `mutants.py` once (§3).
     - The three mutation lists are not in this raw: they are in the review raw's §4, as :40 says.
     - Proposed: "- Each window's output files, kit1's steps file, `mutants.py`, the six manifests and the three
       `summary.json` files are placed whole from scratch; kits 2–6's steps files as diffs (§2); the mutation lists
       are in the review raw's §4."
101. The three masks, and "Nothing else is changed." (`w0_head.md:28–33`). **IMPRECISE**.
     - The masks hold (item 122).
     - But the three `summary.json` files end without a newline, and `body()` adds one at placement
       (`build_windows.sh:18–21`; §6).
     - Proposed: "Nothing else is changed, except that a file without a final newline (the three `summary.json`
       files) gets one."
102. `olds/`: 55 files, each one mutant's old text, which no step read and which stay in scratch
     (`w0_head.md:34–35`). **CONFIRMED**.
     - `ls` counts 55 files, each `cmp`-equal to its entry's `old` (by `jq -j`).
     - No steps file and no `mutants.py` names `olds`.
     - Their purpose is Code's account.
103. The contents, §1–§6 (`w0_head.md:37–43`). **CONFIRMED**. The headings are at windows raw lines 45, 77, 460, 556,
     665 and 2391.
104. Window 1: kit1 held the first 12 drafts, `s_analyze.py` came in kit2, and there were four steps
     (`w5_1.md:1–4`). **CONFIRMED**.
     - `kit1/drafts.sha256` has 12 lines, and kit2's 13.
     - `steps_table.txt` shows the four steps.
105. "kit2 held 13 drafts, after review r1's dispositions. The self-test stopped before its first check, with one line
     on stderr and exit 1, so the window ended after its third step." (`w5_2.md:3–4`). **FAIL**.
     - "stopped before its first check" is wrong, by item 96's evidence.
     - The rest holds: 13 drafts, one stderr line, exit 1, and the end after step 3 (`mine_build.txt:206`).
     - Proposed: "kit2 held 13 drafts, after review r1's dispositions. The self-test died in its last section before
       printing any line (its lines print only at the end), with one line on stderr and exit 1, so the window ended
       after its third step."
106. Window 3: one FAIL of 168, "monitors: binom_tail's known answers", exit 4, and the end after step 3
     (`w5_3.md:1–4`). **CONFIRMED**.
107. Window 4 had all six steps, and the mutation pass ran in the background (`w5_4.md:3`). **CONFIRMED**:
     `steps_table.txt` has six rows for it, the sixth flagged 1.
108. "The harness's end notice closed it, and no wait command ran." (`w5_4.md:3–4`). **NOT CHECKABLE**. The
     transcript is outside the sources (observation 8 on "harness").
109. The end notice, "as it arrived, extracted by `jq` from the transcript" (`w5_4_bg.md:1–11`). **NOT CHECKABLE**.
     Its text is consistent with the run: completed, exit code 0, and the output-file path masked to `<session-tmp>`.
110. "The background output file (3 lines; the last is the harness's)" (`w5_4_bg.md:13–19`). **NOT CHECKABLE**.
     - The file is in the session's temporary folder, outside the sources.
     - Its three lines fit the step's command, which ends by printing `steps exit $?`.
111. Windows 5 and 6: all six steps, with the pass in the foreground, 34 s and 14 s (`w5_5.md:1–3`, `w5_6.md:1–3`).
     **CONFIRMED**.
     - `steps_table.txt` flags both passes 0.
     - The times are in `kit5/raw/mutants_elapsed.txt` and `kit6/raw/mutants_elapsed.txt`.
112. `build_review.sh`'s fixed text: §1–§3's headings and leads, with each placed brief's and report's line count
     and hash (`build_review.sh:22–41`). **CONFIRMED**.
     - The briefs have 20, 78, 72 and 65 lines, and the reports are as in item 10.
     - "as sent" is subject to the masks, as `r0_head.md:37–38` states.
113. `build_windows.sh`'s fixed text (`:25`, `:27`, `:33–38`, `:49`, `:59–72`, `:75`, `:91–94`). **CONFIRMED**:
     - §1's lead: sha256 by `shasum -a 256` and line count by `wc -l`, read at assembly;
     - §2's headings: each kit's diff from the kit before;
     - §3's lead: kits 2–6 hold the same bytes;
     - §4–§6's headings, with 6.1–6.3 for windows 4–6;
     - the step and output-file labels.
     - Observation 3.

### (E) The assembly

114. The review raw (3,469 lines, `730cd63d…f66b`): each verbatim section equals its source after the mask, by `cmp`.
     **CONFIRMED**:
     - the survey brief at 56–75, and `survey_n.md` at 83–1029;
     - the first values-check's brief at 1039–1116, and its report at 1122–1548;
     - the second's brief at 1556–1627, and its report at 1633–2320;
     - block v4's §7 at 2327–2396;
     - the review brief at 2405–2469, and its report at 2477–2899;
     - kit4's list at 3133–3190, and kit5's at 3226–3262;
     - kit6's at 3361–3376, in place of `r4c.md`'s "[KIT6 LIST]" line 97;
     - block v4's §6 at 3389–3432.
115. Each placed brief equals the mask applied to its `*_raw.txt`. **CONFIRMED**.
     - The mask changed 2 lines of the survey brief, 4 of the first values-check's, 8 of the second's and 5 of the
       review's.
     - No brief line holds the session's temporary folder outside the scratch root.
116. The review raw has no unmasked local path. **CONFIRMED**.
     - No line holds the home folder's prefix, the system's private or temporary folder prefixes, the user's name,
       the session folder's name, or the system's per-user temporary root.
     - `<scratch>` is in 21 lines, `<session-tmp>` in 0 and `<repo>` in 6.
117. The windows raw (3,263 lines, `a14ad6ca…96b0`), §1 (50–74). **CONFIRMED**. Each line's sha256 and `wc -l` equal
     a fresh `shasum -a 256` and `wc -l` of the file it names.
118. The windows raw, §2. **CONFIRMED**.
     - Kit1's steps file is whole at 82–135.
     - The five diffs (141–241, 247–295, 301–349, 355–403 and 409–457) equal `diff -u --label` re-run, then masked.
119. The windows raw, §3 and §4. **CONFIRMED**.
     - `mutants.py` is whole at 465–553.
     - The six manifests are at 561–572, 578–590, 596–608, 614–626, 632–644 and 650–662.
120. The windows raw, §5 (665–2390). **CONFIRMED**.
     - It equals an independent rebuild from `ckit/steps_table.txt`, the two jsonl files (masked), the kit raw files
       and the parts.
     - Each "(N lines)" is its file's `wc -l`, and every kit raw output file ends with a newline.
121. The windows raw, §6. **CONFIRMED**. The three `summary.json` files are at 2396–3159, 3165–3230 and 3236–3261,
     each the masked file plus the newline `body()` adds (item 101).
122. The windows raw has no unmasked local path. **CONFIRMED**.
     - It has none of the forms in item 116.
     - `<scratch>` is in 35 lines, `<session-tmp>` in 3 and `<repo>` in 7.
     - Observation 1 covers ids.
123. Every part equals its place. **CONFIRMED**, re-checked at the end of the check, with both raws' sha256 unchanged:
     - review raw: `r0_head.md` 1–48; `r2c_lead.md` 2323–2326; `r3_dispositions.md` 2902–3114; `r4a.md`
       3116–3131; `r4b.md` 3192–3224; `r4c.md` lines 1–96 at 3264–3359 and 98–102 at 3378–3382; `r5_lead.md`
       3384–3388; `r5_tail.md` 3433–3469;
     - windows raw: `w0_head.md` 1–44; `w5_1.md` 667–671; `w5_2.md` 865–869; `w5_3.md` 930–934; `w5_4.md`
       1164–1168; `w5_4_bg.md` 1526–1545; `w5_5.md` 1622–1625; `w5_6.md` 2009–2012.

## Observations

1. **Ids in the windows raw.** Lines 1523, 1530 and 1532 hold the background task's id, verbatim:
   - 1523 is in window 4 step 6's printed launch notice;
   - 1530 is the end notice's id tag;
   - 1532 is inside the masked output-file name.

   Line 1531 holds a tool-use id. They are not paths, so (E) passes, but the raw goes to a public repository.
   Masking them would need `w0_head.md:33` to name the exception. This report does not repeat them.
2. **The `summary.json` counts.** The three files end without a newline, so §1's counts for them (763, 65 and 25, by
   `wc -l`) are one fewer than the lines a reader counts in §6 (764, 66 and 26).
3. **"(1 lines)".** `outfile()` prints "(1 lines)" 31 times in the windows raw, for example for every exit and
   elapsed file.
4. **m22's indentation.** m22's old text (the review's M15) keeps 12 spaces of indentation in kit4's list, where the
   review's had none. `r4b.md:7`'s "with the review's old text" holds once leading spaces are stripped.
5. **m12's runner section.** m12's kill also ended the runner section ("runner: its section ran to its end --
   SchemaError: …"). `r4c.md:42–44`'s list of section-ending kills does not name it; `r4c.md:46` covers m12 by its
   expected check.
6. **Window 5.**
   - m18 was also killed by "primitive: a read refuses … statepresent … in the process" ("did not raise"), beside the
     check `r4c.md:15` names.
   - m53's analyzer child wrote a numpy warning line to stderr (the kit5 summary's tails).

   Neither changes a verdict.
7. **Post-processing in the step calls.** The step calls of windows 4–6 also ran read-only post-processing in the same
   call (`head`, `awk`, `grep`, `diff`, `wc`, `cat`). The commands are placed whole, so the raw shows it, but
   `w0_head.md:9–11` does not mention it.
8. **"harness".** The word names two things in the windows raw:
   - `mutants.py`, "the mutation harness" (§3);
   - the app's background-task system (`w5_4.md:3`, `w5_4_bg.md:1` and :13).

   "the app's end notice" would avoid the clash.
9. **The four unplaced calls.** `ckit/steps_calls.jsonl` holds 32 calls and the table 28. The other four are the kit1,
   kit3, kit4 and kit5 build calls: not battery steps, and not placed.
10. **A repeated relay.** `ckit/vc/relays_build.txt`'s message 11 repeats the opening of message 7, cut short. This is
    an extraction artifact in a source, not in either raw.
11. **"restate".** "restate"/"restated" names a verbatim placement at `r0_head.md:40`, `r2c_lead.md:3` and
    `r5_lead.md:3–4`; "placed" would match "verbatim".
12. **HEAD.**
    - HEAD is `02a9c16`, whose parent is `d561d42`. It is the coordinating session's notes commit, and it tracks the
      seat's raw. The brief's "HEAD is d561d42" predates it.
    - RESULTS.md and the proposal as read equal HEAD's blobs (`git hash-object` against `git rev-parse HEAD:<path>`).
    - No claim checked depends on which commit is HEAD.

## Commands run, by kind

- **Names and digests:**
  - name-only `ls` of scratch folders (`kit*/raw`, `kit2/olds`, `ckit/briefs`, `ckit/parts`,
    `build/valence_core/s`), counted with `wc -l`;
  - `shasum -a 256`, and `shasum -a 256 -c` from inside `build/` (against `kit6/drafts.sha256`) and inside
    `frozen/drafts_r1/` (against `review1/drafts_r1.sha256`);
  - `cut` for every abbreviation;
  - git: `git rev-parse` of HEAD and of `HEAD:<path>`, compared in the shell with `git hash-object`; `git log
    --format` of ids, parents and subjects; `git ls-files` of one path.
- **Content:**
  - the Read tool, for the parts, both build scripts, the briefs and the reports;
  - `sed -n` line ranges, with `cat`, `cat -n`, `head`, `tail`, `fold` and `od -c`;
  - `cmp`, `diff` and `diff -u --label`;
  - `/usr/bin/grep` with `-n`, `-c`, `-F`, `-x` and `-o`, over named single files, and once recursively (departure
    3);
  - `jq` for selections, and `jq -n` for every sum;
  - `wc -l`, `tr`, `sort` and `uniq`;
  - `sed` substitutions, to re-apply the masks for comparison and for display;
  - `awk` once (departure 4).
- **Nothing else:** no assembly script, steps file, self-test or model; no network; no git command that changes
  anything.

## Departures (for the seat to class)

1. **A file written outside the report (rule 1).** One command wrote the 32 sorted call ids of
   `ckit/steps_calls.jsonl` to a file named `vcB_ids_calls.txt` in the system's temporary folder (`$TMPDIR`), by a
   shell redirect, to compare them with the table's ids. The file is still there. Nothing else was written outside
   this report.
2. **A scoped status (list item 1).** One `git status --porcelain -- valence_core/n`, scoped to one source path. It
   printed nothing. It is neither the bare form nor item 3's exclusion form.
3. **A recursive grep (list item 3).** One recursive `/usr/bin/grep -rn` over `build/valence_core/s`, the 11 drafts
   with no ckpt or reports folder, without the exclusion form.
4. **`awk` (rule 2), if it counts as an interpreter.** One `awk '{print $2}'` picked a field from `jq`'s output. The
   rule names python, node, ruby and perl.

Declared, within the brief's terms:
- `overlay4_4`'s and `overlay5_5`'s `valence_core/s/selftest.py` were read by explicit path, because the m18 and m28
  claims needed them.
- `ckit/parts/entry.md`, in the named parts folder, was read for the "flagged in the BUILD entry" claims.
- RESULTS.md was read with `/usr/bin/grep` and `sed -n` for raw (G).

To the checker's knowledge, no command's argv held a guard word. Nothing under `data/`, and nothing under
`results/raw/` but the seat's raw, was opened, listed or searched.

## 7. The second pass's report, as returned

# Values-check C (blind, second pass): the s BUILD commit's edits after reports A and B, their dispositions, and the raws' rebuild

**117 items: 101 CONFIRMED, 8 IMPRECISE, 0 FAIL, 8 NOT CHECKABLE; 8 observations.**

A blind, read-only check, PI date 2026-12-02.

**Scope.**
- The pass-2 manifest `ckit/vc/pass2/now.sha256` (`c434ec55…4d9f`, 25 files) gave 25 OK from inside `ckit/`, before the check and again at its end.
- **Edits:** `ckit/vc/pass2/edits.diff` (`47cdef0f…f824`, 445 lines): 14 files, 31 hunks, as checked (`ckit/vc/frozen_v1/`, whose manifest `checked_v1.sha256` gave 22 OK) → now. It is `cmp`-equal to a fresh `diff -u` of the 14 files with the same labels.
- **Raws:** `ckit/vc/pass2/raws.diff` (`82d115a7…6d5b`, 548 lines).
  - The review raw: `730cd63d…f66b` (3,469 lines) → `4813e2fa…964a` (3,481).
  - The windows raw: `a14ad6ca…96b0` (3,263) → `fcf65f84…2c57` (3,268).
- **Dispositions:** `ckit/vc/dispositions.md` (`a37d8e4d…37de`, 109 lines).
- **The drafts:** the entry `ckit/parts/entry.md` (`25322f8d…e4ab`, 161 lines) and the message `ckit/msg_build.txt` (`791d6594…fe58`, 9 lines).
- **Not checked, per the brief:** the entry's line 155 ("**The blind values-checks** [VC]."; the entry's hunk 6) and the placeholders [NOTES], [WR SHA], [WR LINES], [RR SHA], [RR LINES], [VC TREE] and [POOL TREE].
- **Line numbers** are the current files' unless marked "as checked". "A" and "B" are the first-pass reports `ckit/vc/2026-12-02_s-build-commit_valuescheck_A_v1.md` and `…_B_v1.md`.

## (1) The edits, file by file and hunk by hunk

### `parts/entry.md` (6 hunks)

1. **"None of the 12 files committed here refers to it."** (`entry.md:18`; hunk 1). Report A's item 18 proposed it, and it is applied verbatim. **CONFIRMED.** `/usr/bin/grep` finds neither `s_analyze` nor "numeric core" in any of the 12 files. `schema.py:16`'s "analysis cell" names no file.

2. **The quarantine runs "at import and at the start of every read"** (`entry.md:24`; hunk 1). Report A's item 22 proposed it, and it is applied verbatim. **CONFIRMED.**
   - `primitive.py`'s docstring (lines 6–7) says so.
   - `assert_quarantine` is called at line 70 (at import), 279 (`read_pair`) and 322 (`read_single`).
   - It is not called in `compare_check` (339), which is not a read.

3. **`render.py` "exercised by the self-test's 14 render checks on character tokenizers, plain and merging. 5a's render itself is not run here."** (`entry.md:38–39`; hunk 2). This is report A's item 29's proposal plus "plain and merging", as the dispositions record. **CONFIRMED.**
   - `kit6/raw/selftest_out.txt` holds 14 "PASS render:" lines.
   - `selftest.py`'s `_render_checks` (from line 694) builds a character tokenizer (699–708) and merging variants of it (710–725), and runs over them (769–777).
   - No step in `ckit/steps_table.txt` runs the driver's `render`.

4. **The closure also holds neither `valence_core/e2b/statepresent.py` nor `valence_core/echo/maskedprefix.py`. Inside the repository the guard refuses outputs outside `data/s/`, and it refuses any under the box's weights folder** (`entry.md:41–43`; hunk 2). This is report A's item 32's proposal, with A's observation 7. **CONFIRMED.**
   - `guard.py:28–29` (`NEVER_IN_CLOSURE`) lists six paths.
   - `refuse_out` (77–83) refuses a path under `WEIGHTS_ROOT`, and a path inside the repository that is not under `data/s/`.
   - Window 6's closure (11 files) holds none of the six.

5. **"169 checks; the driver adds two, for the self-test's 171."** (`entry.md:45`; hunk 2). Report A's item 34 proposed it, and it is applied verbatim. **CONFIRMED.**
   - Window 6 printed 171 PASS lines, 2 of them "PASS driver:".
   - `scripts/s_sessions.py`'s `cmd_selftest` (55–69) adds `_driver_checks` (32–52) to the self-test's checks.
   - 171 − 2 = 169 (`jq -n`).

6. **"How each ran: … `valence_core/` (with `data/s/pool/` from window 2 on), by `git archive`, plus the drafts."** (`entry.md:51–53`; hunk 2). Report A's item 38 proposed it, and it is applied verbatim. The rest of the bullet is reflowed unchanged. **CONFIRMED.**
   - `kit1/steps.sh:25` archives `valence_core` alone.
   - `kit2/steps.sh:28` … `kit6/steps.sh:28` add `data/s/pool`.
   - All six pin `BASE` to `d561d42` in full (kit1 at line 15, the others at 18).

7. **Window 2's self-test "died in its last section before printing any line (exit 1)"** (`entry.md:56–57`; hunk 2). Dispositions §2, items 96 and 105, carry this wording into the entry. **CONFIRMED.**
   - In `kit2/raw`, stdout is empty, stderr is one line ("plan ('main', 4): …"), and the exit is 1.
   - Window 2's own drafts are in `overlay2_2`, which is equal to `kit2/drafts.sha256` (13 OK). In them:
     - the self-test's loop catches `Exception` only (`selftest.py:827`);
     - `PlanStop` is a `SystemExit` (`plans.py:23`, raised at :61);
     - `plans.load` is called only in `_guard_checks` (805, 812), the last section;
     - the driver prints only after `selftest.run` returns.
   - Code's window-3 request says the same at `mine_build.txt:245` and `:247`.

8. **"(the review raw's §4, "The mutation pass")"** (`entry.md:77`; hunk 3). From report A's observation 6. **CONFIRMED.** Line 3122 of the new review raw is "## 4. The mutation pass: its design, and Code's reading of it".

9. **m39 "ends the stage CAP (or PAUSE, if the tail fires there)", with "(the review raw's §4.5, on m39)"** (`entry.md:83–88`; hunk 3). From report A's observations 5 and 6. The rest of the bullet is reflowed unchanged. **CONFIRMED.**
   - `runner.py:361–362` is the cap check before each live read.
   - `runner.py:374–378` is the pause that m39 removes.
   - `runner.py:465–470` evaluates the tail at COMPLETE or CAP, and a fire there is a pause.
   - Line 3325 of the review raw is "### 4.5 m39: …".

10. **PI-1: the two configs "are, at those sha256s, in none of the places checked: the repo, Code's scratch, the laptop's HF cache (its copies differ), and the pod session's scratch and the notes folder."** (`entry.md:109–111`; hunk 4). Report A's item 72 proposed it, and it is applied verbatim. **IMPRECISE**, on "Code's scratch".
    - The place checked in Code's scratch was the folder where n's render kept the two files, which the scratch cleanup had cleared:
      - `block_v4.md:308–309`: "none where n's render kept them in Code's scratch";
      - Code's message 2 (`mine_build.txt:21`): "where that render kept them in my scratch".
    - No source records a check of Code's whole scratch.
    - The rest holds:
      - the repo (the same lines);
      - the HF cache: its one snapshot of the family holds both files, at other sha256s (`block_v4.md:310–315`);
      - the pod session's scratch and the notes folder (relays message 3, `relays_build.txt:25`).
    - **Corrected:** "The two configs (`fff5b944…3fc7`, `78afb564…e2f2`) are, at those sha256s, in none of the places checked: the repo, the folder of Code's scratch where n's render kept them (the scratch cleanup has cleared it), the laptop's HF cache (its copies differ), and the pod session's scratch and the notes folder."

11. **"Departures, for the seat (the review raw's §5, "Departures", and the values-check raw)"** (`entry.md:144`; hunk 5). From report A's observation 6 and dispositions §3. **CONFIRMED.**
    - Line 3396 of the new review raw is "## 5. Departures, for the seat to class".
    - Reports A and B each end with their departures.

12. **"This commit's values-check subagents declare theirs in their reports (the values-check raw)."** (`entry.md:146–147`; hunk 5). From dispositions §3. **CONFIRMED.**
    - Report A's "Departures" section lists four, and report B's "Departures (for the seat to class)" four.
    - This report declares its own below.

### `parts/r0_head.md` (3 hunks)

13. **"The drafts were written in Code's scratch, at `<scratch>/s/sbuild/build`, on `d561d42`."** (`r0_head.md:5–6`; hunk 1). Report B's item 2 proposed it, and it is applied verbatim. The next sentence is reflowed. **CONFIRMED.** `shasum -a 256 -c kit6/drafts.sha256`, run inside `build/`, gives 13 OK.

14. **"§2.3's lead, §3.3, §4, and §5's lead and its text after block v4's §6 are Code's, written for this raw. The rest of §2.3 and the first part of §5 place block v4's §7 and §6 verbatim, …"** (`r0_head.md:39–41`; hunk 2). Report B's item 12 proposed it, and it is applied verbatim. **IMPRECISE**, on §4.
    - §4 places three files verbatim: `kit4/mutants.json`, `kit5/mutants.json` and `kit6/mutants.json`.
      - `build_review.sh` places each by `cat`, inside a json fence.
      - `r4a.md:13` itself calls the kit4 list "verbatim".
      - They were written for the kits, not for this raw.
    - The rest holds (each by `cmp`):
      - §2.3's lead is `r2c_lead.md`, at 2327–2330;
      - block v4's lines 406–475 follow at 2331–2400;
      - §3.3 is `r3_dispositions.md`, at 2906–3120;
      - §5's lead is `r5_lead.md`, at 3396–3400;
      - block v4's lines 359–402 are at 3401–3444;
      - §5's tail is `r5_tail.md`, at 3445–3481.
    - **Corrected:** "- §2.3's lead, §3.3, §4 (but for its three mutation lists, placed verbatim from the kits), and §5's lead and its text after block v4's §6 are Code's, written for this raw. The rest of §2.3 and the first part of §5 place block v4's §7 and §6 verbatim, since the block itself is not committed here."

15. **"The survey, the reports and block v4's sections keep their own section numbers where they are placed: the survey's §4 or §5, inside §1, is not this raw's."** (`r0_head.md:50–51`; hunk 3). From report A's observation 6. **CONFIRMED.**
    - The survey's own "## 4." and "## 5." headings are at review raw lines 476 and 608, inside §1's fenced block.
    - Review r1's report keeps its own §1–§3 inside §3.2.
    - Block v4's placed lines hold no heading.

### `parts/r2c_lead.md` (1 hunk)

16. **"its §6 is placed in §5 below"** (`r2c_lead.md:3`). From report B's observation 11. **CONFIRMED.** `block_v4.md:359–402` equals review raw 3401–3444 (`cmp`).

### `parts/r3_dispositions.md` (4 hunks)

17. **"the kit6 manifest (…), whose 12 files other than `scripts/s_analyze.py` this commit places in the tree (that one is committed at G-ANL-s)"** (`r3_dispositions.md:3–4`; hunk 1). Report B's item 15 proposed it, and it is applied verbatim. **CONFIRMED.** The seat's raw says so at its line 24, as does `r0_head.md:12–16`.

18. **"Every invocation that ends COMPLETE, PAUSE or CAP writes the stage's report atomically (…, `runner.py:495–497`); a STOP writes none (item 24)", and each pause's fields** (`r3_dispositions.md:42–44`; hunk 2). Report B's item 20 proposed it, and it is applied verbatim. **CONFIRMED.**
    - `END_STATES` is at `runner.py:55`, and the report is written at :495–497.
    - A STOP is an exception and never reaches the write (the same part's item 24).
    - `_new_pause` (:262–264) holds the fields named: the pause id, kind, launch index, also-fired kinds, batch, scope, tail flag and ruling sha256.
    - See observation 1.

19. **"The BUILD entry adds a fourth check to PI-2's list, after the round-5 pair: …"** (`r3_dispositions.md:86–88`; hunk 3). Report B's item 24 proposed it, and it is applied verbatim. **CONFIRMED.**
    - `entry.md:119–120` holds that check, as the fourth bullet after the round-5 pair.
    - `block_v4.md:327–329` names three checks.

20. **"`Store.load` (`records.py:237–321`)" and "(`:305–319`)"** (`r3_dispositions.md:90` and `:94`; hunk 3). Report B's item 25 proposed both. **CONFIRMED.**
    - `Store.load` starts at line 237 and runs to the file's last line, 321.
    - The repair opens at `if torn:` (305) and records the set-aside at 319.

21. **Item 20: "G-VER (s)'s decode check on the box (a decode-only trial in the site check's box half at §8 step 8, and G-VER (s) itself at step 9)"** (`r3_dispositions.md:174–175`; hunk 4). Report B's item 36 proposed it, and it is applied verbatim. **CONFIRMED.**
    - At ps:132, step 8 is the respawn, the backend characterization and G-TIME-s, and step 9 is G-VER (s).
    - `block_v4.md:327–331` puts the decode-only trial in the box half.

### `parts/r4a.md` (1 hunk)

22. **"the names of the first five failing checks are kept (`summary.json`'s `killed_by`)"** (`r4a.md:5–6`). Report B's item 47 proposed it. The paragraph's other lines are reflowed unchanged. **CONFIRMED.** `mutants.py:75` sets `killed_by = fails[:5]`.

23. **"Each `expect` names, in full or by its opening words, the check Code expected to kill it; m18's, m19's and m53's describe the expected kill instead."** (`r4a.md:14–15`). Report B's item 52 proposed it, and it is applied verbatim. **IMPRECISE**, on m18 and m00.
    - Each `expect` was matched by `jq --rawfile` against the check names window 4 printed (`kit4/raw/selftest_out.txt` and `analyze_out.txt`):
      - 46 equal a check's name in full;
      - m21's, m31's, m47's, m51's, m52's and m55's are a check's opening words;
      - m19's and m53's match no name.
    - m18's is "guard: each forbidden primitive in a closure is a problem / the quarantine per module". It opens with a check's full name (`selftest_out.txt:156`) and then adds a description, so it does not only describe the kill.
    - m00's is "PASS: the null mutant": it names no check and expects no kill.
    - Report B's item 52 named m18's case in its evidence, but its proposal dropped it.
    - **Corrected:** "The same bytes were kit2's and kit3's; those windows ended before their mutation step. Each mutant's `expect` names, in full or by its opening words, the check Code expected to kill it, except that m18's joins a check's name to a description ("… / the quarantine per module") and m19's and m53's describe the expected kill instead; m00's is "PASS: the null mutant"."

### `parts/r4b.md` (1 hunk)

24. **"23 with the review's old text (m22's with its line's indentation)"** (`r4b.md:7`). From report B's observation 4. The mapping list is reflowed unchanged. **CONFIRMED.**
    - m22's old text keeps the 12 spaces of indentation that its draft line has before `keep = pos`.
    - With those spaces stripped, it equals the review's M15.
    - The other 22 old texts equal the review's as written.

### `parts/r4c.md` (4 hunks)

25. **"The pass's own stderr (`mutants_err.txt`) was empty; in `summary.json`, only m53's and m54's analyzer runs left a stderr line."** (`r4c.md:8–9`; hunk 1). Report B's item 62 proposed it, and it is applied verbatim. **CONFIRMED.**
    - `kit4/raw/mutants_err.txt` is empty.
    - In `kit4/runs/summary.json`, only m53's and m54's `tails` hold "stderr", each on the `s_analyze.py` run.

26. **m18 in window 5 was also killed by "primitive: a read refuses valence_core.e2b.statepresent in the process"** (`r4c.md:16–17`; hunk 1). From report B's observation 6. **CONFIRMED.** m18's `killed_by` in `kit5/runs/summary.json` holds both names, the second with "did not raise".

27. **m28's fix is "a fixture at the right launch index in another slot of its own unit (another of the unit's records, set to launch index 0)"** (`r4c.md:20–21`; hunk 1). Report B's item 65 proposed it, and it is applied verbatim. **CONFIRMED.**
    - `selftest.py:402` builds a store over `UNITS[:2]`.
    - Lines 467–470 copy `records[2]`, set its launch index to 0, and append it to a fresh store over `UNITS[:1]`.
    - In planned-slot order, record 2 is the first unit's third slot.

28. **m46: "cached ≠ fresh, a check just before the site check, failed beside the site check itself, which its `expect` names"** (`r4c.md:44–45`; hunk 2). Report B's item 70 proposed it, and it is applied verbatim. **CONFIRMED.** m46's `killed_by` in kit4 is "primitive: cached = fresh on the double (identity within, rel 0)", then its `expect`'s site check.

29. **"m12's kill, by its expected check, also ended the runner section, through a SchemaError on the mutated spans."** (`r4c.md:48–49`; hunk 2). From report B's observation 5. **CONFIRMED.** m12's `killed_by` in kit4 is its `expect`, then "runner: its section ran to its end -- SchemaError: … the spans are not the itinerary's steered turns, in order".

30. **"ps:78's stop, which the runner's comment gives as "…" (`runner.py:374–376`)"** (`r4c.md:58–59`; hunk 3). Report B's item 74 proposed it, and it is applied verbatim. **CONFIRMED.**
    - `runner.py:374–376` holds the quoted words.
    - `grep -c` on ps:78 gives 0 for "does not compose" and 0 for "whose ids are not".

31. **"the stage ends CAP, or PAUSE if the tail fires there. No rendering pause is raised, …"** (`r4c.md:78–79`; hunk 4). Report B's item 78 proposed it, and it is applied verbatim. **CONFIRMED.**
    - `runner.py:361–362` and :465–470 bear it out.
    - The part's own lines 93–94 agree.

### `parts/r5_lead.md` (1 hunk)

32. **"The block's "§7" is placed in §2.3 above"** (`r5_lead.md:3–4`). From report B's observation 11. **CONFIRMED.** `block_v4.md:406–475` equals review raw 2331–2400 (`cmp`).

### `parts/w0_head.md` (2 hunks)

33. **"the base's `valence_core/` (and from window 2 on `data/s/pool/`), by `git archive`, plus the drafts"** (`w0_head.md:7–8`; hunk 1). Report B's item 93 proposed it, and it is applied verbatim. **CONFIRMED**, on the evidence of item 6.

34. **"In windows 4–6 some steps' calls also ran read-only commands over the step's outputs (`head`, `grep`, `diff`, `wc` and the like); the commands are placed whole."** (`w0_head.md:9–10`; hunk 1). From report B's observation 7. **IMPRECISE**, on two points.
    - **(a) `awk` is left out.** Window 4's hashes call ran `awk`, as a field formatter over `hashes_out.txt`, and observation 7 named it. The rules count `awk` as an interpreter, so it is worth naming. The calls also ran `cut`, `tr`, `tail` and `cat`.
    - **(b) Not only the step's outputs.** The `diff`s in windows 5 and 6 also read the previous window's outputs: kit4's and kit5's `analyze_out.txt` and `hashes_out.txt`.
    - The rest holds:
      - the calls are window 4's hashes step and the analyze, hashes and mutants steps of windows 5 and 6 (`ckit/steps_calls.jsonl`, by the table's ids);
      - the calls of windows 1–3 add only an `echo`;
      - none of the commands writes a file;
      - the commands are placed whole (§5).
    - **Corrected:** "- Each step was its own call to its kit's `steps.sh`. In windows 4–6 some steps' calls also ran read-only commands over the step's outputs and, by `diff`, the previous window's (`head`, `cut`, `awk`, `grep`, `wc`, `tr`, `diff`, `tail` and `cat`); the commands are placed whole."

35. **Window 2 "died in its last section before printing any line (exit 1)"** (`w0_head.md:16–17`; hunk 1). Report B's item 96 proposed it, and it is applied verbatim. **CONFIRMED**, on the evidence of item 7.

36. **"Its launch notice is placed as it printed; the app's end notice and the background output file follow it, before the step's output files."** (`w0_head.md:27–28`; hunk 2). This is report B's item 99's proposal, with observation 8's word. **CONFIRMED.** The new windows raw has, in order:
    - step 6's command and its printed launch notice (line 1528);
    - `w5_4_bg.md` (1531–1550);
    - "`kit4/raw/mutants_out.txt` (57 lines):" at 1551.

    `build_windows.sh:90–91` places them in that order.

37. **"Each window's output files, kit1's steps file, `mutants.py`, the six manifests and the three `summary.json` files are placed whole from scratch; kits 2–6's steps files as diffs (§2). The mutation lists are in the review raw's §4."** (`w0_head.md:29–30`; hunk 2). This is report B's item 100's proposal, with its last clause made a sentence. **CONFIRMED.**
    - §2.1 holds kit1's steps file whole, and §2.2–§2.6 the diffs.
    - §3 holds `mutants.py`, §4 the six manifests, §5 the output files and §6 the three summaries.
    - No mutation list is placed in this raw; §1 gives only their hashes and line counts.

38. **"the background task's id is printed as `<bg-id>`, and the tool call's id in the app's end notice as `<call-id>`"** (`w0_head.md:35`; hunk 2). From report B's observation 1. **CONFIRMED.**
    - `<bg-id>` stands at line 1528 (the launch notice) and at 1535 and 1537 (the end notice's task tag and output file).
    - `<call-id>` stands at 1536 (the end notice's tool-use tag).
    - The head's own line 35 holds both.
    - The raw holds the task id 0 times and the call-id pattern 0 times; the as-checked raw held them 3 times and once.

39. **"Nothing else is changed, except that a file without a final newline (the three `summary.json` files) gets one, so §6 shows each of them one line longer than its count in §1."** (`w0_head.md:37–38`; hunk 2). This is report B's item 101, with its observation 2. **CONFIRMED.**
    - The three files end without a newline (`tail -c1`).
    - §1 gives 763, 65 and 25 lines (`wc -l`).
    - §6.1–§6.3 hold 764, 66 and 26 lines (2401–3164, 3170–3235 and 3241–3266; by `jq -n`).
    - `body()` adds the newline (`build_windows.sh:20–23`).
    - Apart from the masks and the labels, nothing else changed (section 3 below).

### `parts/w5_2.md` (1 hunk)

40. **"The self-test died in its last section before printing any line (its lines print only at the end), with one line on stderr and exit 1, …"** (`w5_2.md:3–4`). Report B's item 105 proposed it, and it is applied verbatim. **CONFIRMED**, on the evidence of item 7. `mine_build.txt:247` says that output prints only at the end.

### `parts/w5_4.md` (1 hunk)

41. **"The app's end notice closed it"** (`w5_4.md:3`). From report B's observation 8. **CONFIRMED** for the word.
    - The notice placed in `w5_4_bg.md` is the app's background-task notice, with a task tag, a tool-use tag, an output file and an exit code. It is not output of `mutants.py`.
    - The unchanged "no wait command ran" stays NOT CHECKABLE (report B's item 108), and is not counted again here.

### `parts/w5_4_bg.md` (2 hunks)

42. **The title, "The app's end notice, as it arrived, extracted by `jq` from the transcript (the task's and the call's ids masked):"** (`w5_4_bg.md:1`). From report B's observations 1 and 8. **CONFIRMED** for the masks and the word.
    - Masked as `build_windows.sh` masks it, the part equals windows raw 1531–1550.
    - The mask changes 3 of its lines: the task tag, the tool-use tag and the output file.
    - The extraction itself stays NOT CHECKABLE (report B's item 109), and is not counted again here.

43. **"The background output file (3 lines; the last is the app's):"** (`w5_4_bg.md:13`). From report B's observation 8. **CONFIRMED.**
    - The file has 3 lines: "steps exit 0", an empty line, and "[exited with code 0]".
    - The step's command prints only `steps exit $?`: the `mutants)` case of `kit4/steps.sh` sends the harness's stdout and stderr to files (lines 63–66). So the last line is not the command's.

### `msg_build.txt` (1 hunk)

44. **"none of the 12 committed files refers to it"** (`msg_build.txt:3`). Report A's item 112 proposed it, and it is applied verbatim. **CONFIRMED**, on the evidence of item 1.

45. **"the values-check raw (the blind checks of the entry and this message, of the raws' Code-written parts, and of every edit after them, each report whole, with the dispositions)"** (`msg_build.txt:5`). From report A's observation 8 and dispositions §3. **NOT CHECKABLE:** that raw is not assembled yet. It is consistent with what exists: reports A and B and the dispositions are in `ckit/vc/`, and this report checks every edit made after them.

### `build_windows.sh` (3 hunks)

46. **The task id is read from `w5_4_bg.md`'s task tag, with a length check** (`build_windows.sh:14–15`; hunk 1). **CONFIRMED.** The extraction yields a 9-character id. An empty or shorter match exits 1 before the raw is written.

47. **The mask adds the task id and the call-id pattern** (`build_windows.sh:16–17`; hunk 1). **CONFIRMED.**
    - Neither new raw holds either id.
    - The review raw is built by `build_review.sh`, whose mask is unchanged, and it held neither id before (item 108).

48. **`outfile()` prints "(1 line)" for a one-line file** (`build_windows.sh:29–30`; hunk 2). **CONFIRMED.** 31 labels changed from "(1 lines)" to "(1 line)", and none of the old form remains.

49. **The end-notice part goes through `mask`** (`build_windows.sh:90`; hunk 3). **CONFIRMED**, on the evidence of item 42. The as-checked script placed it with `cat` (`edits.diff:441`).

## (2) The dispositions, item by item

### §1: report A

50. **Item 18, "applied as proposed"** (`dispositions.md:6`). **CONFIRMED** (item 1).

51. **Item 22: applied; the docstring says so; `assert_quarantine` runs at 70, 279 and 322** (`:7–8`). **CONFIRMED** (item 2).

52. **Item 29: applied, "naming the tokenizers as the self-test builds them"; 14 "render:" PASS lines; `_render_checks` (694–725) builds a character tokenizer and merging variants of it** (`:9–12`). **CONFIRMED** (item 3).

53. **Item 32: applied as proposed, with observation 7** (`:13`). **CONFIRMED** (item 4).

54. **Item 34: applied as proposed; 171 PASS lines, 2 of them "driver:"** (`:14`). **CONFIRMED** (item 5).

55. **Item 38: applied as proposed; report B's item 93 made the same correction in the windows raw's head** (`:15`). **CONFIRMED** (items 6 and 33).

56. **Item 72: "applied as proposed. Block v4's PI-1 names the repo, Code's scratch and the HF cache. Relays message 3 names the pod session's scratch and the notes folder."** (`:16–17`). **IMPRECISE.**
    - Block v4's PI-1 names the place in Code's scratch where n's render kept the files, which the cleanup cleared (`block_v4.md:308–309`). It does not name Code's scratch at large (item 10).
    - The rest holds.
    - **Corrected:** "- **Item 72:** applied as proposed. Block v4's PI-1 names the repo, the folder of Code's scratch where n's render kept the two files (cleared by the scratch cleanup) and the HF cache. Relays message 3 names the pod session's scratch and the notes folder."
    - If item 10's correction is applied, "as proposed" becomes "with the scratch folder named as block v4 names it".

57. **Item 112: applied as proposed** (`:18`). **CONFIRMED** (item 44).

58. **Items 8–10, 47, 48 and 117, checked by tool on the notes commit** (`:20–23`). The claims: `02a9c160…a3e9`'s parent is `d561d42`; its diff is RESULTS.md and three new raws under `results/raw/`, the seat's raw among them; its `valence_core/` tree is `d561d42`'s; its entry opens the Log and records push #36. **CONFIRMED** on all that my reads reach:
    - The parent is `d561d42e…8ba7`.
    - Outside `results/raw/` and `data/`, the diff is `M RESULTS.md` alone, by `git diff --name-status` with `':!results/raw/**' ':!data/**'`.
    - The three raws that the commit's subject names are each `A` (departure 1).
    - `git rev-parse` gives the same `valence_core` tree at both commits.
    - In `HEAD:RESULTS.md`, line 22 is "## Log — Phase 2", line 23 is blank, and line 24 opens the notes entry, whose text records push #36.

59. **The same item's "`data/s/pool/` trees are `d561d42`'s", the completeness of "three new raws", and "The window's place script asserts the parent, the paths and the trees again"** (`:22–24`). **NOT CHECKABLE.**
    - Nothing under `data/`, and nothing under `results/raw/` beyond the seat's raw, is within my reads (rule 5).
    - The place script is in `ckit/commit/`, which is not among the sources.

60. **Items 101 and 119: "the gate counts it over the staged diff and exits 1 unless it is 0"** (`:25`). **NOT CHECKABLE.** The gate is in `ckit/commit/`, which is not among the sources.

61. **Items 105 and 121: "the state after the commit. The push is the PI's word."** (`:26`). **CONFIRMED.** `close/pi_relay.txt:18` reads "These commits' push [yours].", and its line 39 says the same.

62. **Item 115: "this raw. The message now names the checks in the plural"** (`:27`). **CONFIRMED**, at `msg_build.txt:5` (item 45).

63. **Observation 1: the entry goes "after line 23, the blank line under the Log's heading, and before the notes commit's entry"** (`:28–30`). **CONFIRMED** by `HEAD:RESULTS.md` lines 22–24.

64. **Observations 1 and 2: "The fill script builds RESULTS.md on the notes commit's own RESULTS.md" and "adds one blank line after the entry, and asserts the line count and that no line is deleted"** (`:28–32`). **NOT CHECKABLE.**
    - The fill script is in `ckit/commit/`.
    - It is consistent with the entry: `entry.md` still ends at "**Not pushed.**" and one newline, so the fill must add the blank line.

65. **Observations 3 and 4: "applied in the raws, as report B's items 93 and 74"** (`:33`). **CONFIRMED** (items 33 and 30).

66. **Observation 5: the entry's "(or PAUSE, if the tail fires there)", and §4.5's two ends "in report B's item 78's words"** (`:34–35`). **CONFIRMED** (items 9 and 31).

67. **Observation 6: the entry's three citations; the review raw's head note; and "The survey and the reports sit inside fenced blocks, so a rendered view shows only the raw's own headings."** (`:36–41`). **CONFIRMED.**
    - Items 8, 9, 11 and 15 cover the citations and the note.
    - `build_review.sh` fences the survey, the four briefs and the three reports.
    - Block v4's placed lines hold no heading.

68. **Observation 7: applied with item 32; "The entry names the two other files"** (`:42`). **CONFIRMED** (item 4).

69. **Observation 8: "The entry's line now reads "The blind values-checks", with each report's counts. The message names the checks in the plural."** (`:43–44`). **CONFIRMED** for the plural, in both the entry (line 155) and the message (line 5). The counts are the [VC] fill, which the brief excludes.

70. **Observation 9: applied in the review raw as report B's item 24; the entry keeps its fourth bullet** (`:45–47`). **CONFIRMED**: item 19, and `entry.md:119–120`.

71. **Observation 10: block v4 is frozen with the PI for the seat and is not committed here; its lines 83 and 90** (`:48–49`). **CONFIRMED.**
    - `block_v4.md` is `2644cc68…7f9f`, 475 lines, the hash that the review raw's head gives.
    - Relays message 3 says it is with the PI for the seat.
    - Line 83 holds "at every call", and line 90 is the guard row.

72. **Observation 10: "The window request tells the coordinating session, so that if the block is placed, its lines 83 and 90 are read with items 22 and 32."** (`:49–50`). **NOT CHECKABLE.** The request is in `ckit/commit/`.

73. **Observation 11: nothing follows** (`:51`). **CONFIRMED.**

74. **"The report's four departures are declared for the seat; the entry's departures point to this raw."** (`:52`). **CONFIRMED** (items 11 and 12).

### §2: report B

75. **Item 15 (FAIL): applied as proposed** (`:56`). **CONFIRMED** (item 17).

76. **Item 74 (FAIL): applied as proposed, with the re-check of ps:78 and the runner's comment** (`:57–58`). **CONFIRMED** (item 30).

77. **Items 96 and 105 (FAIL): applied as proposed** (`:59–65`). The disposition also cites the re-check on window 2's own drafts, Code's window-3 request, draft (A)'s same words at A:54, report A's item 42, and the entry's new words. **CONFIRMED** (items 7, 35 and 40).
    - As-checked line 54 of the entry held "stopped before its first check" (`edits.diff:47`).
    - Report A's item 42 confirmed the exit and the empty output.

78. **Item 99 (FAIL): applied as proposed, with observation 8's word** (`:66–67`). **CONFIRMED** (item 36).

79. **"The fifteen IMPRECISE items (…): each applied as proposed, except: item 12: "place" stands for "restate" (observation 11); item 24: the entry keeps its fourth bullet (report A's observation 9); item 101: the newline exception goes on with observation 2: …"** (`:68–73`). **IMPRECISE.**
    - Items 12 and 24 were applied exactly as proposed, so neither is an exception:
      - `r0_head.md:39–41` equals report B's proposal at its lines 81–83 word for word, and "place" was already the proposal's word;
      - `r3_dispositions.md:86–88` equals the proposal at B's lines 152–153.
    - Item 100 is an exception that the list leaves out: its proposal's "; the mutation lists are in the review raw's §4" became a sentence (`w0_head.md:30`).
    - Item 101's exception stands as written.
    - The other eleven were applied as proposed.
    - **Corrected:** "- **The fifteen IMPRECISE items** (2, 12, 20, 24, 25, 36, 47, 52, 62, 65, 70, 78, 93, 100 and 101): each applied as proposed, except item 100, whose last clause is its own sentence, and item 101, whose newline exception goes on with observation 2: "so §6 shows each of them one line longer than its count in §1". Item 12's "place" is observation 11's word as well, and with item 24 the entry keeps its fourth bullet (report A's observation 9)."

80. **"Items 9, 61, 89, 98, 108, 109 and 110 rest on the transcript or on Code's own reading."** (`:75`). **CONFIRMED.**
    - Report B gives the transcript as the reason for items 9, 98, 108 and 109.
    - It gives Code's own reading or method for items 61 and 89.
    - For item 110 it gives a file in the session's temporary folder (observation 6).

81. **Item 91: "the transcript's call stamps fall on 2026-12-01 for windows 1–5 and on 2026-12-02 for window 6, as UTC dates"** (`:76–78`). **NOT CHECKABLE.**
    - `ckit/steps_calls.jsonl` and `steps_results.jsonl` hold no time field: their keys are id, cmd, bg and out.
    - The transcript is not among the sources.

82. **Observation 1 (ids)** (`:79–82`). The disposition says: the two masks are applied; `build_windows.sh` masks both and now passes `w5_4_bg.md`, "which was placed unmasked"; the head names both masks; no line of either raw holds either id. **CONFIRMED** (items 38, 42 and 46–49).

83. **Observation 2: applied with item 101** (`:83`). **CONFIRMED** (item 39).

84. **Observation 3: `outfile()` prints "(1 line)"** (`:84`). **CONFIRMED** (item 48).

85. **Observation 4: `r4b.md`'s "(m22's with its line's indentation)"** (`:85`). **CONFIRMED** (item 24).

86. **Observation 5: the m12 sentence added to `r4c.md`, quoted exactly** (`:86–87`). **CONFIRMED** (item 29).

87. **Observation 6: m18's second check added; m53's window-5 stderr line left as observed, since §4.4's sentence is about window 4's pass** (`:88–90`). **CONFIRMED**: item 26, and §4.4 is headed "Code's reading of window 4's pass" (`r4c.md:5`).

88. **Observation 7: "applied in the windows raw's head"** (`:91`). **IMPRECISE.** The head's list (`w0_head.md:9–10`) leaves out `awk` and `cat`, which observation 7 named (item 34).
    - **Corrected**, if item 34's wording is applied to the head: "- **Observation 7 (the step calls' read-only commands):** applied in the windows raw's head, which names every command the calls ran, `awk` among them."
    - If the head stays as it is: "applied in the windows raw's head, without observation 7's `awk` and `cat`."

89. **Observation 8: "the app's end notice" in `w0_head.md`, `w5_4.md` and `w5_4_bg.md`, "so "harness" names `mutants.py` alone"** (`:92–93`). **CONFIRMED.**
    - In the new windows raw, "harness" stands at lines 45 and 465 only, both naming `mutants.py`.
    - "app's end notice" is on 4 lines.

90. **Observations 9, 10 and 12: nothing follows** (`:94–95`, `:97`). **CONFIRMED.** `steps_calls.jsonl` holds 32 calls and the table 28 rows. The other four are the calls that built kit1's manifest and kits 3, 4 and 5 (`jq`, by the table's ids).

91. **Observation 11: applied in `r0_head.md`, `r2c_lead.md` and `r5_lead.md`** (`:96`). **CONFIRMED** (items 14, 16 and 32).

92. **"The report's four departures are declared for the seat."** (`:98`). **CONFIRMED.** Report B's "Departures (for the seat to class)" holds items 1–4.

93. **"Departure 1's file, 32 call ids, is in the system's temporary folder, outside the repository and the scratch root, and it is left in place."** (`:98–99`). **NOT CHECKABLE.** That folder is outside my reads.

### §3: other edits

94. **The entry's new departures sentence, and its heading** (`:103–104`). **CONFIRMED** (items 11 and 12).

95. **The message's list, as quoted** (`:105–106`). **CONFIRMED.** The quotation equals the words of `msg_build.txt:5`.

96. **"Two paragraphs of the entry were rewrapped after the edits above."** (`:107`). **IMPRECISE.**
    - Three bullets carry unchanged words onto new lines after their edits (`edits.diff` 39–44, 47–50 and 65–74):
      - "How each ran" (`entry.md:51–53`);
      - "Windows 2 and 3" (56–57);
      - m39's (83–88).
    - The other edited lines change in place or add lines: 18, 24, 38–39, 41–43, 45, 77, 109–111 and 144–147.
    - **Corrected:** "- Three paragraphs of the entry were rewrapped after the edits above: "How each ran", "Windows 2 and 3" and the m39 bullet."

97. **"The entry's values-check line is filled after the second pass (§4)."** (`:108`). **NOT CHECKABLE.**
    - The line is excluded by the brief.
    - The dispositions hold §1–§3 only, so the "§4" this sentence names is still to be written (observation 3).

### Coverage

98. **No first-pass FAIL, IMPRECISE item, NOT CHECKABLE item, observation or departure was missed.** **CONFIRMED.** Each has its line in §1 or §2, tallied by `grep` against the reports' head lines:
    - report A: 121 items, of them 8 IMPRECISE and 11 NOT CHECKABLE; 11 observations; 4 departures;
    - report B: 123 items, of them 5 FAIL, 15 IMPRECISE and 8 NOT CHECKABLE; 12 observations; 4 departures.

## (3) The raws' rebuild

99. **`raws.diff` is the diff of the two raws as checked against the two raws now.** **CONFIRMED.** A fresh `diff -u` with the same labels is `cmp`-equal to it.

100. **The review raw's changes.** **CONFIRMED.**
     - There are 15 hunks and 78 changed lines.
     - They are line for line the review parts' 15 hunks: `r0_head` 3, `r2c_lead` 1, `r3_dispositions` 4, `r4a` 1, `r4b` 1, `r4c` 4 and `r5_lead` 1.
     - The `-` and `+` lines of `raws.diff`'s review section are `cmp`-equal to those of `edits.diff`'s lines 112–315.

101. **The windows raw's changes.** **CONFIRMED.** Nothing else changed. There are 21 hunks and 103 changed lines (sums by `jq -n`):
     - 33 from the windows parts' edits, `cmp`-equal to `edits.diff`'s lines 316–399;
     - 62 from 31 labels, "(1 lines)" → "(1 line)";
     - 8 from the masks: the 4 lines that held the task id or the call id are replaced by their masked forms. Those lines are the launch notice, the task tag, the tool-use tag and the output file.

102. **The line counts.** **CONFIRMED** (by `jq -n`).
     - The review raw went from 3,469 to 3,481 lines: +12, from `r0_head` +4, `r3_dispositions` +2, `r4b` +1 and `r4c` +5.
     - The windows raw went from 3,263 to 3,268 lines: +5, all from `w0_head`.

103. **Each edited part sits in its raw byte for byte.** **CONFIRMED** by `cmp`.
     - In the review raw:
       - `r0_head.md` at 1–52;
       - `r2c_lead.md` at 2327–2330;
       - `r3_dispositions.md` at 2906–3120;
       - `r4a.md` at 3122–3137;
       - `r4b.md` at 3198–3231;
       - `r4c.md`'s lines 1–101 at 3271–3371 and its lines 103–107 at 3390–3394, with kit6's list between them at 3373–3388, `cmp`-equal to `kit6/mutants.json`;
       - `r5_lead.md` at 3396–3400.
     - In the windows raw:
       - `w0_head.md` at 1–49;
       - `w5_2.md` at 870–874;
       - `w5_4.md` at 1169–1173.

104. **`w5_4_bg.md`, through `build_windows.sh`'s mask, sits at windows raw 1531–1550.** **CONFIRMED** (`cmp`). The mask changes 3 of its 20 lines.

105. **The unedited parts are whole and in place.** **CONFIRMED** (`cmp`).
     - `r5_tail.md` is at review raw 3445–3481.
     - `w5_1.md` is at windows raw 672–676, `w5_3.md` at 935–939, `w5_5.md` at 1627–1630 and `w5_6.md` at 2014–2017.

106. **Neither raw holds a local path.** **CONFIRMED.**
     - No line in either raw holds the home-folder prefix, the private or temporary folder prefixes, the per-user temporary root, the session folder's id or the user's name.
     - The masks stand on these lines (review raw / windows raw):
       - `<scratch>`: 21 / 35;
       - `<session-tmp>`: 0 / 3;
       - `<repo>`: 6 / 7.

107. **Neither raw holds the task id or a call id.** **CONFIRMED.** `grep -c` gives 0 for each in both raws, with the task id passed in a shell variable and the call id matched by the call-id pattern. The as-checked windows raw held them 3 times and once.

108. **`build_review.sh` is unchanged, and its mask needs no id mask.** **CONFIRMED.**
     - The script is `31ca505d…b2ce` in the pass-2 manifest, and `edits.diff` has no hunk for it.
     - The review raw, as checked and now, holds neither id.

## (4) Consistency among the entry, the message and the two raws

109. **Window 2.** **CONFIRMED.** These places agree: the guard section, the last, died before any line printed, with exit 1.
     - The entry, lines 56–57.
     - The windows raw's head, lines 16–17.
     - `w5_2.md:3–4`, at windows raw 870–874.
     - `r3_dispositions.md`'s item 16: "window 2 ended in this section".

110. **m39's end states.** **CONFIRMED.**
     - The entry (line 84): "CAP (or PAUSE, if the tail fires there)".
     - The review raw's §4.5 (`r4c.md:78–79`): "CAP, or PAUSE if the tail fires there".
     - The same section (`r4c.md:93–94`): "CAP, or PAUSE with a tail pause standing in place of the rendering pause".

111. **The overlay.** **CONFIRMED.** The entry (51–53) and the windows raw's head (7–8) both give `data/s/pool/` from window 2 on.

112. **PI-2.** **CONFIRMED.** These agree:
     - the entry's four checks (115–120);
     - `r3_dispositions.md:86–88`: "a fourth check … after the round-5 pair";
     - block v4's three (327–329).

113. **The quarantine.** **CONFIRMED.**
     - The entry says "at the start of every read" (24), and the review raw's m18 lines say "a read refuses …" (`r4c.md:16–17`).
     - None of the entry, the message or the two raws says "at every call".

114. **The analyzer's file.** **CONFIRMED.** These agree: 12 files are committed, and `scripts/s_analyze.py` is committed at G-ANL-s.
     - The entry, line 18.
     - The message, line 3.
     - `r3_dispositions.md:3–4`.
     - `r0_head.md:12–16`.

115. **The superseded wordings are gone.** **CONFIRMED.**
     - Each of these is on 0 lines in the entry, the message and both raws:
       - "stopped before its first check";
       - "harness's end notice";
       - "at every call";
       - "No file committed" and "no committed file";
       - "which this commit places";
       - "(1 lines)";
       - "Stderr was empty";
       - "another unit's slot";
       - "third check".
     - "restate" stands twice in the review raw, both times in placed text that is not Code's: the second values-check's report (line 2282) and block v4's §7 (line 2373).

116. **The citations of the review raw's sections.** **CONFIRMED.** Each citation in the entry points to its heading:
     - line 77 (§4) → review raw 3122, "## 4. The mutation pass: …";
     - line 85 (§4.5) → 3325, "### 4.5 m39: …";
     - line 144 (§5) → 3396, "## 5. Departures, …".

117. **PI-1 in the entry and in the dispositions.** **CONFIRMED** as consistent. The entry (109–111) and dispositions item 72 give the same account, with the same breadth on "Code's scratch". That imprecision is counted at items 10 and 56.

## Observations

1. **The report is written only when the runner is given a report path** (`r3_dispositions.md:42–44`; item 18).
   - `runner.py:163` defaults `report_path` to None, :218 keeps it, and :495 writes only `if self.report_path is not None`.
   - The self-test passes one (`selftest.py:90`).
   - So the sentence holds for an invocation that has a report path. The box stages' commands, not yet built, decide whether every stage has one.
2. **The three IMPRECISE wordings in the parts are the first pass's own proposals, applied verbatim.**
   - Item 10 is report A's item 72's proposal.
   - Items 14 and 23 are report B's items 12 and 52's proposals.
   - Report B's item 52 named m18's case in its evidence but dropped it from its proposal.
3. **Dispositions §3 points to a "§4" that the file does not yet have.** The file ends at §3. The "§4" is presumably the section that will record this pass.
4. **m46 stays under "Kills through a sibling law"** (`r4c.md:44–45`), although its `killed_by` also holds its expected check. The added clause says so, so the bullet reads true, and no change is needed.
5. **`r0_head.md:39–41` lists sections only.** `build_review.sh`'s headings and one-line leads for §1–§3 (each placed brief's and report's line count and hash) are also Code's text for this raw. They frame placed text, and the head does not claim otherwise.
6. **Item 110's source.** Dispositions §2 says the NOT CHECKABLE items "rest on the transcript or on Code's own reading". Report B's item 110 rests on the background output file in the session's temporary folder, whose text reached the raw through the part `w5_4_bg.md`.
7. **The masks in `build_windows.sh`.**
   - The call-id mask is a pattern applied to every placed line. It matched the one tool-use tag only; the as-checked windows raw held one such line.
   - The task-id mask is literal, and its extraction fails closed: exit 1 on an empty or short match.
8. **HEAD during the check** was `02a9c160…a3e9`, the notes commit. Its parent and origin/main are `d561d42e…8ba7`. The pass-2 manifest gave 25 OK at the start and at the end.

## Commands run, by kind

- **Digests and listings:**
  - `shasum -a 256` and `shasum -a 256 -c`: the pass-2 manifest from `ckit/`, the as-checked manifest, and `kit6/drafts.sha256` inside `build/`;
  - `cut` for every abbreviation;
  - `wc -l` and `tail -c1`;
  - name-only `ls`.
- **Reads:**
  - the Read tool: the dispositions, both diffs, `build_windows.sh`, `w0_head.md`, `r4c.md`, ranges of `block_v4.md`, and the two first-pass reports in ranges;
  - `sed -n`, `head` and `cat -n` on named files.
- **Searches:** `/usr/bin/grep`, with `-n`, `-c`, `-F`, `-x`, `-e`, `-v`, `-i`, `-E` and `-m1`, over named single files only and never recursively. The task id was passed in a shell variable.
- **Comparisons:** `cmp`, with process substitution, and `diff -u --label`.
- **jq:**
  - selections over `mutants.json`, `summary.json` and the two step files, by the table's ids;
  - `--rawfile` matching of the expects against the printed check names;
  - `jq -n` for every sum.
- **Text tools:** `sed` substitutions, to re-apply the masks for comparison and display; `tr`, `sort` and `uniq`.
- **git:**
  - `rev-parse` of HEAD, `HEAD^`, origin/main and `<rev>:valence_core`;
  - `diff --name-status`, once with `':!results/raw/**' ':!data/**'` and once by named paths (departure 1);
  - `show HEAD:RESULTS.md`, through `sed -n` and `grep`;
  - `log --format` of ids and subjects;
  - `ls-files` of named paths.
- **Nothing else:**
  - no interpreter beyond `shasum` and `jq`;
  - no script, steps file or self-test run;
  - nothing on a model, a pod or a volume, and no network;
  - no git command that changes anything;
  - no file written but this report.

## Departures

1. **A `git diff --name-status d561d42 HEAD` scoped to three `results/raw/` paths.** The paths are the seat's raw and the two other raws that the notes commit's subject names. Rule 5 names only the seat's raw under `results/raw/`. The command printed the three names, each `A`.
2. **Name-only listings of folders the brief did not name:**
   - `ckit/` and `ckit/commit/`; no file in `ckit/commit/` was opened;
   - `ckit/vc/`, with its `pass2/` and `frozen_v1/`.
3. **Ids in my own tool output, never in this report:**
   - one command's printed output, a `cut` of `raws.diff` lines, showed parts of the task id and the call id;
   - a `head` of `ckit/vc/finds.txt` printed the call ids in its headers, which are other calls' ids, from the calls that built kits and manifests.
4. **One redirect to the null device** (`> /dev/null`) after a `jq` listing of ids. It wrote no file.
5. **One manifest check from the wrong folder.** It ran from inside `vc/pass2/` and printed no OK line. Re-run from `ckit/`, it gave 25 OK. This is not a rule departure; it is declared for completeness.

No command's argv held a guard word. Nothing under `data/` was opened, listed or searched, and nothing under `results/raw/` beyond the seat's raw and departure 1's names.
