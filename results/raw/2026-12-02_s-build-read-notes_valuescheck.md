# Values-check: the coordinating session's notes on the seat's read of the s package — BUILD (PI date 2026-12-02)

2026-12-02. Code (the coordinating session). The blind values-check, as returned, with every disposition.

**What was checked.** One blind pass by a subagent, over these drafts:
- the entry's draft (sha256 `7eaeb7f0…cd3a`, 86 lines);
- the coordinating session's close line on `02a9c16`'s entry (`8c9cc8a1…8999`, 21 lines);
- n-build's close line on `f4cb744`'s entry, placed verbatim (`c13af409…eacd`, 69 lines);
- the routing raw (`f678b8c6…dd54`, 39 lines);
- the commit message's draft (`f42e838c…04a0`, 3 lines);
- their placement in a draft of the new `RESULTS.md` (`e1143ef1…2a1f`, 45,088 lines).

No window was open on the laptop during the pass. The pass was read-only and ran no Python.

**The checker's brief** was a file in the coordinating session's scratch folder (sha256 `2256f3e2…2bde`, 100 lines),
named in the Agent call's prompt by its path and full sha256, with its main bars restated. The subagent read the brief
whole and confirmed its sha256 before anything else. The brief is not committed, because it names the local roots in
full. It:
- named the sources: the seat's raw, read whole (its §1 table holds one guard word, the adapter module's file name,
  never to be typed in a command); the repository at `f4cb744` (`f4cb744`'s and `02a9c16`'s entries, the BUILD's three
  raws, `02a9c16`'s values-check raw and the list of record v2); the three placed files, by sha256, lines, bytes,
  ignore state and `cmp` against the coordinating session's copies (the dpo files' contents unread, and of block v4
  only what a claim needs); the PI's routing record in the coordinating session's transcript with its extractions; the
  relays to n-build and the dpo VERDICTS session; n-build's messages after the relay; the coordinating session's own
  checks for `02a9c16`, for `f4cb744`'s window, verify and screen, and since the routing; and the two screens'
  records;
- told the checker that the transcript's compaction summaries are not sources, and that a record's UTC date may fall
  on the day after its PI date;
- quoted the list of record v2's items 1–5 verbatim, from `2026-11-10_list-of-record-v2_design-to-code_answers.md`
  (its lines 18–22);
- barred any interpreter but `shasum` and `jq` (with `jq` over the transcript, and over the screens' `gl.json` for
  counts and comparisons only), any write and any network; a whole-tree `git status`; anything under `data/*/ckpt`,
  `data/*/reports` or the campaign folder, and the Q-F3 raws; the memory folder, other sessions' folders and the
  side-session notes folder; guard words and the campaign folder's plain name in any command text, and any path
  holding a guard word as an argument; long and time-ordered listings, an unpruned `find`, and `git ls-tree` but with
  `--name-only` or `--object-only`; and printing a matched string from the screens' records or the paste markup's tag
  text;
- set item 3's pathspec, with the campaign folder's and the gate artifacts' exclusions, on every git command over the
  tree or a range;
- barred from the report local paths, session ids, the user's name, any email address or email domain, any address or
  port, the volume's host name, and clock times.

**The report** is in §2, extracted verbatim by `jq` from the subagent's hand-back, its `SubagentHandback` call in its
own transcript, byte for byte, with no mask: 327 lines as `jq -r` wrote them (the message's 326 newlines, its last
line ended by the newline `jq` adds; sha256 `127def75…dbf4`).
- It is equal by `cmp` to the hand-back as the coordinating session's transcript records it, with the harness's
  two-space indent stripped; the harness's frame follows it there.
- It names no local root. Its `<repo>` and `<own>` are the repository and the coordinating session's scratch.
- Its tool calls, by a count of distinct tool-use ids in its transcript: 130 `Bash`, 11 `Read` and the hand-back.

**Totals:** 49 items (47 CONFIRMED, 1 IMPRECISE, 0 FAIL, 1 NOT CHECKABLE) and 7 observations.

## 1. Dispositions

- **The IMPRECISE item,** applied in the checker's words:
  - item 4 (the entry's account of the paste's head, which gave the change's content but not its split into three
    lines, the reason the block is 21 lines where §6's is 19): now "the head runs to three lines where the block's is
    one: it reads "untracked by the seat, sha256 verified on the laptop", puts the path on a line of its own with the
    file's sha256 in full, its lines and bytes, and gives "No new version of PROPOSAL-s." its own line, where the
    block's head leaves the sha256 and bytes to the paste block;".
- **The NOT CHECKABLE item** (49): the commit's own and what follows it, met by the gate, the verify and the push's
  checks, or owed after the commit.
- **The observations:**
  - 1, the relay to the dpo session, which carries section C's head as well as the block's head and item 7: applied in
    the coordinating session's words; the entry, the routing raw and the message now name section C's head;
  - 2, the four items held again: applied; the entry's bullet now reads "Held again for a later notes entry", with
    "the four items `02a9c16`'s entry held for this one";
  - 3, n-build's close line, which groups "PI-2's list" under "§2's words" where the seat's raw has "LOCK-s v0.1
    writes the list" in §0 and §6 item 6: noted; the close line is placed verbatim at the sha256 n-build sent;
  - 4, "4, 4 and 5", the seat's own count, where §4.6 classes C's fifth entry "not a departure, noted": noted; the
    routing's words stand;
  - 5, the window's first check, which printed two FAIL lines before the grant: applied in the checker's words; the
    entry now says so;
  - 6, "each extracted by `jq`": applied in the coordinating session's words; the entry, the routing raw and the
    message now say that `jq` extracted the record and `sed -n` cut the block and the words from it;
  - 7, the residual screen of the five texts, which found nothing: noted.
- **The checker's own departures,** as its report states them: for the seat to class. Among them: one command whose
  text held a guard word plainly, in a `grep -E` alternation (it printed 0, and its re-run used no guard word); one
  `jq` over `sends.jsonl`, outside the brief's scope for `jq`, which printed two recipient prefixes and two tool-use
  id prefixes; one loop over 91 transcript records whose output held guard words; one `git diff` without item 3's
  pathspec; and prints beyond a finding's need, among them the coordinating session's long listing of its scratch
  folder, with sizes and clock times, in tool output only.
- **Edits after the check:** the application, observations 1, 2, 5 and 6, the values-check's own lines in the entry
  and the message, and the rewraps they needed; checked by tool, by a word diff of each checked copy against its final
  text, each hunk an application, an observation's change, a rewrap or a fill. No second pass was made.

## 2. The report, as returned

Blind values-check: the coordinating session's notes on the PI's routing of the seat's read of the s package — BUILD (after `f4cb744`)

The brief was confirmed at its sha256 (2256f3e2…2bde by `cut`, 100 lines). Abbreviations used below:
- E = `checked_entry.md`
- C2 = `checked_close_02a9c16.md`
- NB = `checked_close_nb_build.md`
- RR = `checked_routing_raw.md`
- M = `checked_msg.txt`

All five are in `<own>/s2026-12-02/build-read/`. "The seat's raw" is `<repo>/results/raw/2026-12-02_s-build-read-and-departures_design-to-code_answers.md`.

## Items

**1. E:1–4 (the heading).** "the seat's raw, committed here unchanged by path, with close lines on `f4cb744`'s and `02a9c16`'s entries; block v4 and the dpo VERDICTS session's C disclosure, with its blind check, placed untracked for the seat; the push of `02a9c16`, `f4cb744` and this commit is the PI's word"
- Verdict: **CONFIRMED**
- Evidence: Routing items 3, 7, 9 and 10 (pi_block.txt). `git status --porcelain -- results/raw` printed four `??` names: the seat's raw, block v4 and the two dpo files.

**2. E:5–8 (the seat's raw).** "re-hashed equal to the routing's head by tool (sha256 in full, 115 lines, 23,712 bytes), untracked and not ignored, with HEAD at `f4cb744` and origin's main at `d561d42`, and read whole … (sha256 `2ae619b1…cf47`) … It brings no new version of PROPOSAL-s."
- Verdict: **CONFIRMED**
- Evidence:
  - `shasum`, `wc -l` and `wc -c` gave 2ae619b1d6a15e05fab3ef35aa3ac8809fc1a7b215fb6bbf505b5384a6dacf47, 115 lines and 23712 bytes, equal to the routing's head (pi_block.txt line 2).
  - `git check-ignore -v` printed nothing (exit 1). HEAD is f4cb744 and origin/main is d561d42.
  - The transcript, after the routing: the coordinating session's check printed "EQUAL to the sha256 the PI gave", "lines 115 bytes 23712", `??`, "HEAD f4cb744 origin/main d561d42". A Read tool call on the file had no limit, so the read was whole.
  - Routing head: "No new version of PROPOSAL-s."

**3. E:9–13 (the routing raw).** "(sha256 `f678b8c6…dd54`, 39 lines): the block as the PI pasted it, 21 lines from inside the paste markup of the PI's record, and the PI's own words after it, "Route as given", each extracted by `jq`"
- Verdict: **CONFIRMED**
- Evidence:
  - `shasum` gave f678b8c6…dd54 by `cut`, and `wc -l` gave 39.
  - The PI's routing record is one plain-string user record (UTC date 2026-12-03, PI date 2026-12-02). `jq -r` gives 27 lines, cmp-equal to pi_rec_raw.txt; the record itself ends without a newline (`jq -j` is one byte shorter).
  - Lines 1–2 and 26 are empty. Lines 3 and 25 are the markup: an opening line, and a closing line equal to it with the slash removed (compared in the shell, tag text never printed). Lines 4–24 are the block (21 lines; `sed` equals pi_block.txt). Line 27 is the PI's words (equals pi_words.txt).
  - The transcript shows the record extracted by `jq`, and the block and the words cut from it by `sed -n` (observation 6).

**4. E:14–15 (the head difference).** "the head gives the file's sha256 in full, its lines and bytes, and "untracked by the seat, sha256 verified on the laptop", where the block's head leaves the sha256 and bytes to the paste block;"
- Verdict: **IMPRECISE**
- Evidence: `diff` of the seat's raw lines 97–115 (bold and code marks stripped) against pi_block.txt prints `1c1,3`. The seat's one-line head becomes three lines in the paste: "File placed untracked by the seat, sha256 verified on the laptop:", then the path on its own indented line with "— <sha256>, 115 lines, 23,712 bytes", then "No new version of PROPOSAL-s." on a line of its own. The entry states the content of this change but not the split. The split is why the block is 21 lines where §6 is 19, and RR:5 points to the entry for the differences.
- Fix (rewrap to 118): "the head runs to three lines where the block's is one: it reads "untracked by the seat, sha256 verified on the laptop", puts the path on a line of its own with the file's sha256 in full, its lines and bytes, and gives "No new version of PROPOSAL-s." its own line, where the block's head leaves the sha256 and bytes to the paste block;"

**5. E:16–18 (items 1–3).** "item 1 reads "(raw §1)" for "(§1)"; item 2 reads "raw §2" for "§2" and "the stage identity" for "the identity", and names the two join classes, "(choice → answer, answer → zone)"; item 3 puts a full stop after "not ruled" where the block has a semicolon"
- Verdict: **CONFIRMED**
- Evidence: Word-level `diff` per item. Item 1: "(§1);" became "(raw §1);". Item 2: "raw" and "stage" were added, plus the six words of the parenthesis. Item 3: "ruled;" became "ruled.". Nothing else differs.

**6. E:19–20 (items 5 and 6).** "item 5 reads "the seat's view is route (ii)" for "the seat's view, route (ii)"; item 6 adds "(the fourth from r1's finding 8)""
- Verdict: **CONFIRMED**
- Evidence: Word diffs. Item 5: "view," became "view is". Item 6: the parenthesis was added after "accepted".

**7. E:21–23 (items 8 and 9).** "item 8 reads "raw §4" for "§4", names the departures by source, reads "the seat's own ls LOCK-* of its last sitting declared, inert" for "the seat's `ls LOCK-*` inert" and "five forms" for "the five forms", and drops "(owed by the seat)"; item 9 reads "the raw" for "this raw""
- Verdict: **CONFIRMED**
- Evidence: Word diff of item 8. Added: "raw", the by-source parenthesis, "own", "of its last sitting declared,". Removed: "the" and "(owed by the seat)". Item 9: "this" became "the".

**8. E:24 (the last line).** "the block's last line, "PI: ___", stands as "PI:" in the paste, and the PI's words follow the paste"
- Verdict: **CONFIRMED**
- Evidence: `diff` gives `19c21`. Record line 27 follows the markup.

**9. E:25–26 (marks and brackets).** "the section heads are plain where the block's are bold, and the block's code marks are dropped. No bracket differs."
- Verdict: **CONFIRMED**
- Evidence: Backticks and `**` in pi_block.txt: 0 each. The ten brackets, extracted with `grep -o` from both blocks, are equal. With the marks stripped, items 4, 7 and 10, the section heads and the empty lines are equal, so the entry misses no other difference.

**10. E:27–30 (the relays).** "to n-build, the message whole …; to the dpo VERDICTS session, the block's head and item 7, with the PI's words. Each part is equal by `cmp` to its lines of the record, and each sent text, extracted by `jq`, is equal by `cmp` to its file. No relay went to the other sessions"
- Verdict: **CONFIRMED**
- Evidence:
  - After the routing there are three SendMessage tool_uses: two to n-build (the relay, then a later status message) and one to the dpo session.
  - Each relay's `.input.message` by `jq -r` is cmp-equal to blk_nbuild.txt and blk_pdpo.txt respectively (and to rec_*.txt).
  - blk_nbuild lines 4–24 and 28 equal the record's lines 4–24 and 27.
  - blk_pdpo lines 4–9 and 13 equal the record's lines 4–7, 16–17 and 27 (observation 1).

**11. E:31–38 (items 1–6 go to n-build).** The paraphrase of items 1–6 and their brackets: "[accept]", "[rule as §2]", "[place; the six ruled next sitting]", "[go on, as routed]", "[accept]".
- Verdict: **CONFIRMED**
- Evidence: Against pi_block.txt items 1–6. Every bracket matches, and every clause is in the item it is given to.

**12. E:39–42 (block v4).** "n-build placed it untracked and unchanged … `results/raw/2026-12-01_s-build_code-to-design_questions.md` (`2644cc68…7f9f`, 475 lines, 36,241 bytes), equal by `cmp` to the coordinating session's copy of the block as sent on 2026-12-01, and not ignored."
- Verdict: **CONFIRMED**
- Evidence:
  - `shasum` gave 2644cc68…7f9f by `cut`; 475 lines; 36241 bytes.
  - `cmp` against `<own>/s2026-12-01/sbuild/block_v4.md` exits 0. The transcript shows that copy made on 2026-12-01 by `cp` and `cmp` from n-build's sent path, at the full sha256.
  - `check-ignore` printed nothing; the file is `??`.
  - n-build's report in the transcript says "untracked, not ignored", and the coordinating session's check printed "CHECK PASS".

**13. E:43–48 (the dpo files).** "copied unchanged from the coordinating session's copies, each re-hashed equal in full, untracked and not ignored: … (`8dae7dad…e3fb`, 338 lines, 24,441 bytes) and … (`42ea0a65…bfd1`, 115 lines, 13,772 bytes)"
- Verdict: **CONFIRMED**
- Evidence:
  - `shasum`, `cut` and `wc` match the figures. `cmp` against `<own>/s2026-11-30/dpo-c-disclosure/` copies exits 0 for both. `check-ignore` printed nothing; both files are `??`.
  - The transcript's placement command (`cp -n`, full-hash re-hash, `cmp`) printed "PLACE PASS".
  - Their contents were not read.

**14. E:49–52 (item 8).** "(the survey subagent's four; the two block checkers' three and three; the review subagent's three; Code's (5)–(9); the commit's checkers' 4, 4 and 5); the seat's own `ls LOCK-*` … declared and inert; the five forms go to the list of record v3, which the seat owes"
- Verdict: **CONFIRMED**
- Evidence: Routing item 8. In the seat's raw: §4.1 has 4 items, §4.2 has 3, §4.3 has 3, §4.4 has 3, §4.5 has (5)–(9), §4.6 has A 4, B 4 and C 5 (observation 4), and §4.7 is the `ls LOCK-*`. The "To the list of record v3" paragraph lists five forms and says "owed by the seat".

**15. E:53–59 (n-build's close line).** "after its last line (R:196 at `f4cb744`): sent as a file by path, sha256 `c13af409…eacd`, 69 lines, and copied cmp-equal. It names the seat's raw by path with its full sha256, bytes and lines; quotes the routing's brackets for items 1–6, 8 and 9; and gives a bullet each to …"
- Verdict: **CONFIRMED**
- Evidence:
  - n-build's message (the cross-session record after the relay) gives the file by path, sha256 c13af409…eacd in full, 69 lines, 6,876 bytes.
  - The coordinating session's copy check printed the sha256 in full, "69 lines, 6876 bytes", "cmp-equal" and "CHECK PASS". My `shasum` of NB and close_nb_build.md gives the same full hash and 69 lines.
  - NB has exactly nine bullets, in the order the entry lists them (the recount; m39 §0/§4.5 (9); the ten items with two rulings and eight accepted; Q1–Q6 with the path and full sha256; PI-1/PI-2; the departures with three quoted form notes; §5; Next; the `git log --diff-filter=A` sentence before the closing sentence).
  - Its brackets are those of items 1–6, 8 and 9.

**16. E:60–61 (n-build's checks).** "n-build checked it by tool (its 33 quoted strings, 32 in the seat's raw and "Route as given" in the relay; widths; residual lines; two abbreviations) and reports no blind check"
- Verdict: **CONFIRMED**
- Evidence:
  - n-build's message states all four checks.
  - My count: 33 double-quoted strings. Matched in-shell against the joined seat's raw and the relay: 32 are in the seat's raw, and "Route as given" is in the relay only.
  - NB's longest line is 118 characters (line 8); there are 0 lines of 119 or more.
  - `grep -i` for blind or values-check in n-build's message: 0.

**17. E:62–64 (the coordinating session's close line).** "after its last line (R:293 at `f4cb744`): `02a9c16`'s verify and screen, the seat's recount of it, the commit window granted on it, the departures its values-check report declares, and the push"
- Verdict: **CONFIRMED**
- Evidence: R:293 is "model. Not pushed at commit: item 7 is the PI's word." and R:294 is empty. C2's six parts match this list.

**18. E:65–71 (f4cb744's window, verify and screen).** "the kit's five files and the 16 sources at their sha256s, the kit6 manifest's 13 files, and the entry read whole. VERIFY PASS: one commit on `02a9c16`, not a merge; its 16 paths as granted …; RESULTS.md equal to the granted copy, 174 lines added and none removed; the message byte-equal to its file; no home or temp path in the diff. The screen of `02a9c16..f4cb744`: six classes CLEAR, gitleaks 0 findings, gl5 exit 0. `f4cb744`'s entry named `02a9c16` in full"
- Verdict: **CONFIRMED**
- Evidence:
  - Window checks in the transcript (2026-12-02): five kit files "the sha256 sent" (55, 43, 16, 16, 9 lines); "all 16 sources (and the entry) at the sha256s and line counts sent"; "kit6 manifest: 13 of 13 OK"; a Read tool call on the entry with no limit; the grant message after these.
  - `git rev-parse HEAD` gives f4cb744404c8e617b56359034486e55dd6b48262. `rev-list --parents` shows one parent, 02a9c16.
  - Name-status with the pathspec: 15 A and 1 M. `--shortstat -- RESULTS.md`: 174 insertions.
  - verify_out.txt (tee'd in the transcript) has every line claimed and "VERIFY PASS". verify_build.sh compares RESULTS.md against the kit's RESULTS_new.md.
  - screen-f4cb744: RANGE 02a9c16..f4cb744, six class lines each CLEAR, nothing else; `jq length` of gl.json is 0; gl5 shows exit=0.
  - R:24–196 contains 02a9c16's full hash once, and E contains f4cb744's full hash once.

**19. E:72–74 (PI-1).** "The seat's view is route (ii): the download at the pinned revision, each file checked against n's ids manifest before any use, in a window, its raw placed. The coordinating session asked for it on 2026-12-02"
- Verdict: **CONFIRMED**
- Evidence: Routing item 5. The PI-facing text after the routing ends with the PI-1 question (route (ii) or route (i)). Its UTC timestamp is minutes after the routing record's, so it falls on the same PI date. No PI record follows.

**20. E:75–76 (the earlier ask).** "The coordinating session had asked the PI for `02a9c16` and `f4cb744` after `f4cb744`'s verify and screen"
- Verdict: **CONFIRMED**
- Evidence: Two PI-facing texts after f4cb744's verify and screen read "Shall I push `02a9c16` and `f4cb744` to the public origin now? Push both, or not yet." No PI answer follows before the routing, whose item 10 is "[yours]".

**21. E:78–81 (held for a later notes entry).** "as `02a9c16`'s entry has it: the coordinating session's part since `b2052cd`'s sweep, every sitting's commands since included; the wording of its relays at `705fa7f`; the paraphrase of raw (J) §1 item 1 …; and the search for the notes folder …"
- Verdict: **CONFIRMED**
- Evidence: R:277–280 lists the same four items. The commands' scope is updated from "this sitting and the last two" (observation 2).

**22. E:84–85 and M:1 ("ran nothing on a model").**
- Verdict: **CONFIRMED** (to date)
- Evidence: Since the routing, the assistant records hold 47 Bash tool_uses. Those mentioning python, torch or `uv run`: 0.

**23. Every hash abbreviation in E, RR, M and NB.**
- Verdict: **CONFIRMED**
- Evidence:
  - From the files: 2ae619b1…cf47, f678b8c6…dd54, c13af409…eacd, 2644cc68…7f9f, 8dae7dad…e3fb, 42ea0a65…bfd1.
  - From the full forms in `results/raw/2026-12-02_s-build_windows.txt`: b3bc02ff…d2b9 and b2443156…86ab.
  - All by `cut -c1-8` and `cut -c61-64`. M's ASCII forms use the same digits.

**24. C2:1–7 (the head).** "(PI date 2026-12-02, … the first sitting of the seat's new thread), the coordinating session's, item 9 of section C … (sha256 `2ae619b1…full`) … (item 9, "[route]")"
- Verdict: **CONFIRMED**
- Evidence: The seat's raw line 3 says "the first sitting of a new thread". Routing item 9 is in section C with the bracket "[route]". The full hash matches.

**25. C2:8–10 (the verify).** "GATE PASS before the commit and VERIFY PASS after it: one parent, `d561d42`; three files added under `results/raw/` and RESULTS.md modified, each blob equal to its source; the message byte-equal to its file; 873 lines added, none removed"
- Verdict: **CONFIRMED**
- Evidence:
  - The transcript's gate result ends "GATE PASS" with "added 873 … removed 0".
  - The verify result shows "one parent", each of the 4 paths "= its source", "the message = msg.txt" (verify.sh: `git cat-file commit | sed '1,/^$/d' | cmp`), "added 873, removed 0" and "VERIFY PASS".
  - `git diff --name-status` with the pathspec prints M RESULTS.md and 3 A under results/raw; `--shortstat` gives "4 files changed, 873 insertions(+)".

**26. C2:11 (the screen).** "six classes CLEAR, with no match line; gitleaks 0 findings; gl5 exit 0"
- Verdict: **CONFIRMED**
- Evidence: screen-02a9c16/screen.txt has a RANGE line (d561d42..02a9c16), six class lines each CLEAR, and "screen4 exit=0", with no other line. gl.json is an empty array; gl_run.txt says "no leaks found"; gl5 shows exit=0. The later dry pre-push re-checked the same.

**27. C2:12–14 (the seat's recount).** "four paths, RESULTS.md and three raws; both trees equal at both commits" and "the quotations equal; the brackets as routed"
- Verdict: **CONFIRMED**
- Evidence: Both are verbatim in the seat's raw §1 table (rows for the notes commit and the three close lines). 02a9c16 placed three close lines (its message).

**28. C2:15–16 (the window granted on it).** "n-build's s package — BUILD, committed as `f4cb744`; the entry at the Log's head records the window's checks, the verify and the screen"
- Verdict: **CONFIRMED**
- Evidence: The grant message reads "Commit window granted … on HEAD 02a9c16…". E:65–71 records the window.

**29. C2:17–18 (its values-check's departures).** "the report's own, in its section "My own departures", which this entry leaves "for the seat to class", are not among the classes of the seat's raw §4"
- Verdict: **CONFIRMED**
- Evidence: `results/raw/2026-12-02_s-gpool-read-notes_valuescheck.md` has "## My own departures" (line 508). R:290 reads "for the seat to class". §4.1–§4.7 class only the BUILD's subagents, checkers, Code and the seat.

**30. C2:19–21 (the push).** "none yet. This entry's item 7 was "[yours]". The coordinating session asked the PI after the verify and the screen, and the routing … puts the push at its item 10, "02a9c16, f4cb744 and these commits [yours]""
- Verdict: **CONFIRMED**
- Evidence:
  - 02a9c16's routing raw line 26 reads "7. These commits' push [yours]."
  - The PI-facing text after 02a9c16's verify and screen asks "Shall I push 02a9c16 to the public origin now?". No PI answer follows.
  - The quote matches pi_block.txt item 10. origin/main is d561d42.

**31. NB as a file.** The sha256 and lines it was sent with.
- Verdict: **CONFIRMED**
- Evidence: The full sha256 c13af409…eacd and 69 lines (6,876 bytes) equal n-build's message. The copy is cmp-equal to n-build's path, per the transcript.

**32. NB:1–12 (the head and the routing's brackets).** "the BUILD stands as committed …; the ten flagged items are ruled; Q1–Q6 are ruled in the seat's next raw … (sha256 …, 23,712 bytes, 115 lines), placed untracked by the seat … Its §1 recounts …, its §2 rules …, its §3 sets out what v0.2 already fixes …, and its §4 classes the departures … item 1 "[accept]" … item 9 "[route]""
- Verdict: **CONFIRMED**
- Evidence: Matches the seat's raw §0–§4 headings, the hash, bytes and lines, and pi_block.txt's brackets.

**33. NB:13–19 (the recount).** "the twelve files at kit6's manifest's sha256s and line counts (3,624 lines); … the PIN of `valence_core/m/resume.py` (its lines 328–350); … "Nothing differs." … "not a finding""
- Verdict: **CONFIRMED**
- Evidence: §0 and §1 of the seat's raw. `git ls-files` lists 12 files; `xargs -0 cat | wc -l` gives 3624. `package_sha256_of` spans resume.py lines 328–350. Both quotes are verbatim (§1, last paragraph).

**34. NB:20–23 (m39).** "missed the cap check that runs before the next read's live G-VER"; "withdrawn … before the review raw or this entry was written"; "The seat accepts the fixture and the order."; "The rule the coordinating session stated — … — held."
- Verdict: **CONFIRMED**
- Evidence: The quotes are verbatim in §0. "Before the review raw or this entry" matches R:178–179.

**35. NB:24–41 (the ten flagged items).** The two rulings, the eight accepted, and the quotes "pinned to the characterized checkpoint's value — …", "is a box change and a new lock version", "before the render of record runs", "every planned read was obtained, …", "from the command's own timing", "not read time", "the package hash and the closure bind what runs"; finding 8 is PI-2's fourth check.
- Verdict: **CONFIRMED**
- Evidence: The seat's raw §2 items 1–10 and its last paragraph. All quotes are verbatim.

**36. NB:42–48 (Q1–Q6).** "with the PI for the seat"; "a Code → design block reaches the seat as a file under `results/raw/`"; the placed path, full sha256, 36,241 bytes and 475 lines; "nothing locked"
- Verdict: **CONFIRMED**
- Evidence: §0 and routing item 3 (quotes verbatim). The figures are as in item 12.

**37. NB:49–52 (PI-1 and PI-2).** "the download at the pinned revision, …"; "the box half's PASS before G-TIME-s; LOCK-s v0.1 writes the list"; "the fourth from r1's finding 8"
- Verdict: **CONFIRMED**
- Evidence: Routing items 5 and 6, and the seat's raw §6 items 5 and 6.

**38. NB:53–58 (the departures).** The counts, and the three form notes quoted.
- Verdict: **CONFIRMED**
- Evidence: §4.1 item 1, the "To the list of record v3" paragraph, and §4.5 (8) (verbatim). The counts are as in item 14.

**39. NB:59–60 (the seat's own run, §5).** "one Python script (`python3 -I`, stdlib only, model-free, in the bridge's VM) … printed one count and one digest"
- Verdict: **CONFIRMED**
- Evidence: The seat's raw §5.

**40. NB:61–66 (Next).** "committing `scripts/s_analyze.py`"; "5a after PI-1 and Q6, with the two merge cases"; "LOCK-s v0.1 (step 7) after the six rulings, carrying §2's words …"; "then the hold before the pod until the preprint's v1 posts"
- Verdict: **CONFIRMED**
- Evidence: R:35 holds `scripts/s_analyze.py` for step 6, and `git ls-files` shows it untracked. Routing item 4. R:195–196. Observation 3.

**41. NB:67–68.** "The commit that adds this line is the seat's raw's first commit"
- Verdict: **CONFIRMED** (as of now)
- Evidence: `git log --all --diff-filter=A` over that path printed nothing.

**42. RR:1–3 (the title and head).** "(`f4cb744`), of 2026-12-02"; "It routes one untracked file the seat placed: … (sha256 `2ae619b1…cf47`, 23,712 bytes, 115 lines)"
- Verdict: **CONFIRMED**
- Evidence: As in item 2. The other placements were made by n-build and the coordinating session, not the seat.

**43. RR:5 (the source sentence).** "the record's 21 lines inside the markup (the markup's two lines, the two empty lines before it and the one empty line after it left out), its last line ended by the record's own newline …; … " Route as given" with its leading space, ended by the newline the extraction adds … relayed the message whole to n-build, and the block's head and item 7, with the PI's words, to the dpo VERDICTS session"
- Verdict: **CONFIRMED**
- Evidence: As in items 3 and 10. The record lacks a final newline (`jq -j` versus `jq -r`), and the PI's words line is 15 characters.

**44. RR:11–39 (the two fences).** Each fence holds its part byte for byte.
- Verdict: **CONFIRMED**
- Evidence: RR lines 12–32 and line 38, each `cmp`'d directly against the transcript record's lines 4–24 and 27 via `jq -r | sed -n`: exit 0. There are four fence lines.

**45. M:1–3 (the message).** All claims, ASCII only, the co-author line last.
- Verdict: **CONFIRMED**
- Evidence: Each clause matches E and items 2–13. `LC_ALL=C grep -c '[^ -~]'` gives 0. The last line is the co-author line, and it appears once.

**46. The placement (checked_RESULTS_draft.md).**
- Verdict: **CONFIRMED**
- Evidence: HEAD's RESULTS.md equals the working copy (`rev-parse HEAD:RESULTS.md` equals `hash-object`). `{ sed -n 1,23p; E; sed -n 24,196p; NB; sed -n 197,293p; C2; sed -n '294,$p'; } | cmp - draft` exits 0. That gives 45,088 = 44,912 + 86 + 69 + 21 lines.

**47. Form of the inserted texts.**
- Verdict: **CONFIRMED**
- Evidence:
  - `LC_ALL=en_US.UTF-8 grep '.\{119,\}'` flags only E:7 and C2:4, both link lines.
  - E ends "\n\n". NB and C2 end ".\n".
  - No wrapped line in E, C2 or NB starts with a block marker.

**48. The seat's raw against the routing and the entry.** The sha256, bytes and lines in pi_block.txt line 2, E:5–8, NB:6 and RR:3.
- Verdict: **CONFIRMED**
- Evidence: As in item 2.

**49. Claims that only the commit or later events can settle.**
- Verdict: **NOT CHECKABLE**
- The claims:
  - E:76–77: "it asks again after this commit's verify and the screen. None of the three goes to origin's main without that word"
  - E:83–85 and M:1: "The commit-time count of the home-folder prefix over the staged diff is 0" and "Not pushed at commit"
  - C2:6–7 and NB:69: "the next RESULTS entry names it in full"
  - C2:21: "The RESULTS entry after the push records it."
  - NB:62: "its commit goes on the commit that adds this line, and its entry names that commit in full"
- Evidence: These are future events, though each is consistent with the relays and the brief's plan.

## Observations

1. The relay to the dpo session carries six lines: the block's three head lines, one empty line, section C's head and item 7 (record lines 4–7 and 16–17). E:28, RR:5 and M:1 call this "the head and item 7" and leave the section head unnamed.
2. 02a9c16's entry (R:277) held the four items "for the next notes entry", which is this one. E:78 holds them again, now "for a later" one. This follows precedent (R:711), but a word such as "again" would make the renewal plain.
3. NB:63–64 groups "PI-2's list" under "§2's words". In the seat's raw, "LOCK-s v0.1 writes the list" is in §0 and §6 item 6. §2 only puts finding 8 "into PI-2's list".
4. "4, 4 and 5" (E:50–51, NB:55, the routing) follows the seat's own count. §4.6 C's fifth entry is classed "not a departure, noted".
5. Before the grant on 2026-12-02, the window's first check of the 16 sources printed "FAIL RESULTS rebuild" and "FAIL entry end". A second check rebuilt RESULTS.md with one empty line after n-build's entry and printed EQUAL, and the grant states that form. E:66's "after its checks by tool" holds.
6. "Each extracted by `jq`" (E:12, RR:5, M:1): `jq` extracted the record whole, and the block's 21 lines and the words' line were then cut from it with `sed -n`.
7. A residual screen of E, C2, NB, RR and M found 0 home or temp paths, session or tool ids, UUIDs, clock times, marker words, the campaign folder's name or the paste tag form. M's one address is the co-author line's.

## My own departures

- **Counts and sizes.** About 20 commands used `wc -l` / `wc -c`, over:
  - the brief, the checked texts and their copies, the seat's raw, the three placed files, RESULTS.md and the record files;
  - the relay files, six scratch scripts, the screens' files and the build-verify files;
  - the transcript (a line count).
  They printed counts only, none under `data/`.
- **Scoped status.** `git status --porcelain -- results/raw` printed four `??` names, and `-- RESULTS.md` printed nothing.
- **Ignore checks.** `git check-ignore -v` ran twice (the seat's raw; the three placed files). It printed nothing and exited 1.
- **Ids and digests.** `git rev-parse` of revisions and of `HEAD:RESULTS.md`, `git hash-object RESULTS.md`, and `git rev-list --parents -n 1` twice printed ids and word counts.
- **Diffs.**
  - `git diff --name-status` ran twice with the brief's pathspec; one run went through `cut`, `sort`, `uniq -c` and `wc -l`.
  - `git diff --shortstat` ran once with the pathspec (printed "4 files changed, 873 insertions") and once on RESULTS.md alone (174 insertions).
- **One git command without the pathspec.** `git diff --name-only d561d42 02a9c16 | wc -l` printed 4.
- **ls-files.** Three `git ls-files` runs over named paths. One of them, `-z | xargs -0 cat | wc -l`, read the twelve committed s files' content into a line count (printed 3624).
- **git log.** `git log --all --diff-filter=A --format=%h` over the seat's raw's path, and `git log --all --format=%h` over the routing raw's path, each through `wc -l` (printed 0 and 0). These name single files outside `data/` and take no pathspec.
- **Content reads of committed files**, all by `sed -n`, `cut` or `/usr/bin/grep` over named files:
  - RESULTS.md: ranges, plus one whole-file `-F` search for the held bullets' heads.
  - The seat's raw §6.
  - The three BUILD raws: one `-o` search for two full hashes, printed only by `cut`.
  - 02a9c16's values-check raw and routing raw.
  - `valence_core/m/resume.py`: two searches and 11 lines. One search printed comment lines holding marker words in its output.
- **Scratch reads in `<own>`.**
  - The Read tool on the brief, the five texts, the seat's raw, prep.sh, build.sh, blk_nbuild.txt and blk_pdpo.txt.
  - `cat checked_manifest.txt` (six names and hashes).
  - Greps over two verify scripts.
  - Masked prints of both screen.txt files, and of verify_out.txt. The verify_out print showed the author and committer name line; it is not repeated here.
- **Comparisons.** `cmp`, `diff` (including word-level diffs of the two blocks), and `tail -c 2 | od -c` on five texts.
- **The transcript.** About 70 commands used `/usr/bin/grep -F`, `sed -n` of single records, `jq`, and one `tail -n 1`.
  - Loops: one over 91 consecutive records (it printed a source-screen table with marker words in its output), and three over the assistant or user records of a range.
  - Prints beyond a finding's need:
    - one tool result holding the coordinating session's own long listing of its scratch folder, with sizes and clock times (no ckpt or reports folder);
    - two of its commands whose text holds the paste markup's tag name;
    - one masked head of the routing record that showed the markup's short id attribute;
    - one command holding residual-screen patterns;
    - an earlier brief, returned as a tool result.
  - None of it is repeated here.
- **`jq` outside its scope.** One `jq` ran over `sends.jsonl`, which is outside the brief's scope for `jq`. It printed two 10-character recipient prefixes and two 12-character tool_use id prefixes; neither is repeated here. `jq length` / `jq type` over the two gl.json files were within scope.
- **A guard-marker word in a command.** One command's text held a marker word plainly, as part of a library name in a `grep -E` alternation over the post-routing commands. It printed 0. Its re-run used no marker.
- **Null-device redirects.** `2>/dev/null` appeared in about a dozen transcript `jq` commands.
- **Loops over named files.** One over 8 scratch files, others over 3–7. `while read` loops ran over the record file (27 lines) and the two screen files (8 lines each), printing lengths and classes. In-shell loops ran over the quoted strings (33, 28 and 7).
- **Name-only `ls`** of build-read, the two screen folders, build-verify and the dpo copies' folder.
- **Not done.** Nothing was written and there was no git write. There was no network use and no interpreter but `shasum` and `jq`. Nothing under `data/*/ckpt`, `data/*/reports` or `data/m[f]3/` was listed or read, and no Q-F3 raw was opened. Block v4 and the two dpo files were only hashed, counted, compared and checked for ignore.

## Tallies

There are 49 items:

| Verdict | Items |
|---|---|
| CONFIRMED | 47 |
| IMPRECISE | 1 (item 4) |
| FAIL | 0 |
| NOT CHECKABLE | 1 (item 49) |

There are 7 observations.
