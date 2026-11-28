# The coordinating session's notes on the PI's routing of three seat raws (raws (F), (G) and (H), PI date 2026-11-28): the blind values-check, as returned, with every disposition

2026-11-28. Code (the coordinating session).

**What was checked.** One blind pass by a subagent over these drafts:
- the entry's draft (sha256 `e895e636…4d3a`, 93 lines);
- the coordinating session's two close lines, on `b2052cd`'s entry (`8f878f4f…08c7`, 37 lines) and on `b23f91d`'s entry (`0c1577c1…105e`, 35 lines);
- the n-analyzer session's close line on the VERDICTS entry, placed verbatim (`87793113…b8c1`, 44 lines);
- the n-analyzer session's values-check raw on its close line (`87419dae…05d7`, 212 lines), for its identity and the public-repository screens only;
- the routing raw (`2623517f…adc8`, 51 lines);
- the commit message's draft (`1a1e6a1f…06a4`, 3 lines);
- their placement in a draft of the new `RESULTS.md` (`471b51e4…ab76`, 43,240 lines).

No run was live on the laptop. The check was read-only and ran no Python.

**The checker's brief** was a file in the coordinating session's scratch folder, named in its Agent call by path (sha256 `66eeffba…652f`, 139 lines). It is not committed, because it names the local roots in full. It:
- named the sources:
  - the three seat raws, each to be read whole;
  - the PI's message in the coordinating session's transcript, with its extraction and the block;
  - the five relays, by session id, with their files;
  - the n-analyzer session's message with its close line and its values-check raw;
  - the coordinating session's own checks in its transcript, the removal of its two scratch copies of the Q-F3 raws among them;
  - the repository at `b2052cd`: the four entries the close lines join, and n-build's close line, whose form the n-analyzer session's follows;
- told the checker that the transcript's five compaction summaries are not sources;
- quoted the list of record v2's items 1–5 verbatim, from `2026-11-10_list-of-record-v2_design-to-code_answers.md` (its lines 18–22, equal by `cmp` to the last brief's);
- barred:
  - any interpreter but `shasum` and `jq`, any write and any network;
  - a whole-tree `git status`;
  - anything under `data/*/ckpt`, `data/*/reports` or the campaign folder, and the Q-F3 campaign's raw and its values-check raw;
  - the memory folder, other sessions' folders and the side-session notes folder;
  - guard words and the campaign folder's plain name in any command text, with masking by a bracketed regex;
  - long and time-ordered listings, an unpruned `find`, and `git ls-tree` but with `--name-only` or `--object-only`;
- set item 3's pathspec, with the campaign folder's and the gate artifacts' exclusions, on every git command over the tree or a range, and the Q-F3 raws' exclusion on a content search;
- barred from the report local paths, session ids, the user's name, email and the email domain, any address or port, the volume's host name, and clock times.

The Agent call's prompt restated the brief's main bars.

**The report** is in §3, extracted verbatim by `jq` from the subagent's one hand-back, its `SubagentHandback` call in its own transcript: 346 lines as `jq -r` wrote them (the message's 345, each ended by its newline, and an empty last line from the newline `jq` adds; sha256 `8ae7b27e…7234`), byte for byte, with no mask.
- Its first 346 lines are equal by `cmp` to the hand-back as the coordinating session's transcript records it, with the harness's two-space indent stripped; the harness's frame follows them there.
- It names no local root. Its `<repo>`, `<own>` and `<transcript>` are the repository, the coordinating session's scratch and its transcript.
- Its tool calls, by a count of the tool names in its transcript: 52 `Bash`, 18 `Read` and the hand-back.

**Totals:** 38 items (30 CONFIRMED, 7 IMPRECISE, 0 FAIL, 1 NOT CHECKABLE) and 11 observations.

## 1. Dispositions

- **The seven IMPRECISE items,** each applied in the checker's words, fitted to the texts:
  - item 7 (sections A and B called the PI's own): the routing raw's head now says that the block's head and its sections A and B are in none of the three raws' blocks, and the entry says the same, naming the head (observation 3);
  - item 10: item 3's "four declared departures" is among the entry's stated differences;
  - item 11: item 8's e2b input is stated as the difference it is, and a note went to the n-analyzer session to name in its launch files the file or files `e2b_verdict_analyze.py` names;
  - item 12: items 12, 13 and 15's differences, as the checker gives them;
  - item 18: the n-analyzer session's values-check's observations, "ten applied in v2, O10's only in its clocks, and two standing";
  - item 22: the list of record v3 and WORKFLOW.md v1.1 "will carry raw (G) §5 item 5's forms among them";
  - item 26: the heading of the close line on `b2052cd`'s entry, "with the seat's form notes".
- **The NOT CHECKABLE item** (38): the commit's own and what follows it, met by the gate and the verify, or owed after the commit.
- **The observations:**
  - 1, the hash's tail typed by eye in the acknowledgement to the n-analyzer session: that session caught it too; declared in the coordinating session's next notes entry;
  - 2, wording differences the entry does not state: applied as one line among the entry's differences, pointing to this observation;
  - 3, the block's head: applied with item 7;
  - 4, "the departures passed there": applied, "§3's classes of the form and the declarations passed there and of the checkers' departures";
  - 5, "bootstrap streams": applied, "stream function";
  - 6, Analysis 2's self-test: a note went to the n-analyzer session that raw (H) asks a self-test of Analysis 1 alone, and that the relay's "each with its self-test" was the coordinating session's term;
  - 7, the `cat -A` that BSD `cat` refused: declared in the coordinating session's next notes entry;
  - 8, the quotation check's line-by-line form: noted; the checker's joined-text check found every span;
  - 9, the copies from another session's scratch: a class the seat has classed inert before; the n-analyzer session's own departure is for its next entry;
  - 10, the calls after the check began: noted; they wrote the commit's gate, verify and pre-push scripts;
  - 11, the build's width bar for the n-analyzer session's line: noted; the line passes at 118.
- **The checker's own departures,** as its report states them: for the seat to class.

## 2. Edits after the check

- The edits are the dispositions above, the rewraps they needed, the values-check's own lines in the entry and the message, and one addition the check did not see: the dpo VERDICTS session's observation on raw (G) §3 item 2's note (b), five carried or extended where the note says six, which came in while the check ran. It is a sub-bullet of the close line on `b23f91d`'s entry, after the note's block quote, and one of the entry's observations passed to the seat; the clause it quotes is found in raw (G) by fixed-string count.
- The routing raw's head changed by item 7's fix, so its sha256, and the entry's abbreviation of it, changed; its two fenced blocks are re-checked equal by `cmp` to the PI's record.
- The edits were checked by tool, by a word diff of each checked draft against its final text, each hunk a disposition, a rewrap, a fill or the addition.
- No second full pass was made.

## 3. The report as returned

# Blind values-check: the coordinating session's notes on the PI's routing of raws (F), (G) and (H), after `b2052cd`

**Conventions.**
- Roots are written `<repo>`, `<own>` and `<transcript>`. The sitting folder is `<own>/s2026-11-28/sitting-f-g-h/`.
- The checkpoint family's name is written "[O]LMo" throughout, quotations included. The Q-F3 campaign folder is written m[f]3.
- R:N is RESULTS.md at HEAD `b2052cd`.
- "The block" is the routing block in the PI's routing record: lines 4–38 of its content. Its items are N1–N7, E8–E10, C11–C16 and D17.
- The raws' own routing items are F7.n (raw (F) §7), G5.n (raw (G) §5) and H4.n (raw (H) §4).

**Texts checked** (sha256 abbreviated by `cut -c1-8` / `cut -c61-64`, then `wc -l`):

| File | sha256 | Lines |
|---|---|---|
| checked_entry.md | e895e636…4d3a | 93 |
| checked_close_b2052cd.md | 8f878f4f…08c7 | 37 |
| checked_close_b23f91d.md | 0c1577c1…105e | 35 |
| checked_close_nanalyzer.md | 87793113…b8c1 | 44 |
| checked_vc_nanalyzer.md | 87419dae…05d7 | 212 |
| checked_routing_raw.md | 2623517f…adc8 | 51 |
| checked_msg.txt | 1a1e6a1f…06a4 | 3 |
| checked_RESULTS_draft.md | 471b51e4…ab76 | 43,240 |

Each checked copy is equal to its working copy where one exists.

## Items

### A. The three raws

1. **CONFIRMED.** The raws' sha256s, bytes and lines.
   - Claim: checked_entry.md:7–16 has "(sha256 `2a36d629…c56d`, 27,704 bytes, 141 lines)", "(`3c12bf90…fa21`, 17,496 bytes, 58 lines)" and "(`ace02fbf…86fe`, 12,569 bytes, 44 lines)". It says they were "each re-hashed equal to the PI's block by tool (sha256 and bytes) and read whole". The same figures are in checked_routing_raw.md:3, and the abbreviations are in checked_msg.txt:1.
   - My check: `shasum -a 256 | cut`, `wc -c` and `wc -l` on each raw printed 2a36d629…c56d / 27704 / 141, 3c12bf90…fa21 / 17496 / 58 and ace02fbf…86fe / 12569 / 44. The full digests equal the block's lines 2–4. Each raw ends with "PI: ___\n" (`tail -c | od -c`).
   - The coordinating session's call after the PI's record compared sha256 and bytes with the block's values. It printed "ok … equal to the PI's block" three times, "ok HEAD b2052cd" and "ok origin/main 0f3d8c0 (tracking ref)". Its scoped `git status --porcelain` printed three `??`, and it printed the line counts 141, 58 and 44.
   - Its three Read calls on the raws carry no offset and no limit, so each raw was read whole.

### B. The PI's message and the routing raw

2. **CONFIRMED.** The extraction files: pi_msg_raw.txt, pi_block.txt and pi_words.txt, as the brief describes them.
   - I ran `grep -F` on the record's timestamp, then `jq -r '.message.content'`. It matched one record, of user type, whose content is a string.
   - `cmp` against pi_msg_raw.txt: equal. Content lines 4–38 against pi_block.txt: equal. Line 41 against pi_words.txt: equal.
   - The coordinating session's own extraction is in its calls. Its `jq` match on the block's first words found 1 record, of 41 lines, with the markup at lines 3 and 39. It then took `sed -n '4,38p'` and `'41p'`.

3. **CONFIRMED.** The routing raw's two fenced blocks (checked_routing_raw.md:10–44 and :50) are byte-equal to the record. `cmp` of lines 10–44 against content lines 4–38: equal. `cmp` of line 50 against line 41: equal.

4. **CONFIRMED.** The routing raw's account of the message's form (checked_routing_raw.md:5).
   - Claims: "a plain string of human origin in two parts"; "35 lines, each ended by its own newline in the message"; "the message's last line, ended by the newline the extraction adds"; "The markup's two lines, the two blank lines before the markup and the blank line after it are not reproduced; the markup carries an identifier of the client's".
   - The record's content is a string, and its `origin` is `{"kind":"human"}`.
   - The content begins "\n\n<" and ends "…\n\n Route as given" with no final newline (from `jq` slices).
   - The markup is at lines 3 and 39, an element carrying an id attribute. Line 40 is blank.
   - Lines 4–38 are 35 lines, each followed by "\n". Line 38 is "PI:\n" (`od -c`).

5. **CONFIRMED.** checked_routing_raw.md:5 says raw (G) §1 item 8 has the PI's words "extracted from the transcript, never retyped". Raw (G):21 reads: "The PI's words are extracted from the transcript, never retyped, as the session already practises." Every quotation in the routing raw's head is found by `grep -F` in raw (G), raw (H) or the block.

6. **CONFIRMED.** checked_routing_raw.md:5 has "raw (F)'s §7, six items in one group; raw (G)'s §5, seven items in two; raw (H)'s §4, four items in one".
   - Raw (F):133–139 holds N items 1–6.
   - Raw (G):47–56 holds C items 1–6 and D item 7.
   - Raw (H):38–42 holds E items 1–4.

7. **IMPRECISE.** That sections A and B are the PI's own.
   - Claims: checked_routing_raw.md:5 ("and its sections A and B are the PI's own") and checked_entry.md:32 ("sections A and B, "nothing", are the PI's own").
   - What holds: A and B are in none of the three raws' blocks.
   - That they are the PI's own text is not checkable, and the record points the other way:
     - Section A reads "VERDICTS waits for POSTING v1 (yours)", which addresses the PI. R:1954 says "POSTING v1 the PI's", and the entry's own line 84 and the relay to f3-build both read it as "the PI's".
     - Each raw's routing block says "(sha256 and bytes in the paste block)". That is what the block's head carries (lines 1–5), and the head is in no raw's block.
     - The block ends with an empty "PI:", and the PI's own words stand after the markup.
   - The block reads as the seat's paste block, pasted by the PI. The 2026-11-27 routing raw made no such attribution: `grep` over it, the 2026-11-26 routing raw and RESULTS.md finds no "are the PI's own".
   - Fix for routing raw:5: "…raw (H)'s §4, four items in one), and its head and its sections A and B are in none of the three raws' blocks; the differences are stated in the notes' entry."
   - Fix for entry:32: "- sections A and B, "nothing", are in none of the three raws' blocks."

8. **CONFIRMED.** checked_routing_raw.md:3.
   - Claims: the message was "received by the coordinating session on PI date 2026-11-28, under the PI date its block gives, 2026-11-28". It routes three raws "placed untracked": (F) "the seat's read of PROPOSAL-n N-pod — VERDICTS at `0f3d8c0`, with its full read of the 138 cells and of G-CAL-n's turns"; (G) the seat's classing; and (H) "two banked analyses after N-pod, post hoc under rule 11".
   - The record's date (UTC) is 2026-11-28, which is also the environment's date at this check. Block line 1 reads "PI routing, PI date 2026-11-28".
   - The three raws show `??`. The descriptions match raw (F):1 and :3, raw (G):1 and :3, and raw (H):1 and :3.

9. **CONFIRMED.** checked_entry.md:18–21.
   - Claims: "committed verbatim as [...] (sha256 `2623517f…adc8`, 51 lines): the block, 35 lines, and the PI's words, extracted by `jq`"; "Its seventeen items in six sections (N 1–7, E 8–10, C 11–16, A, B and D 17)".
   - `shasum | cut` and `wc -l` on checked_routing_raw.md: 2623517f…adc8, 51.
   - The coordinating session's assembly call took its abbreviations by `cut -c1-8` / `-c61-64` and printed "51 lines, 7000 bytes", "ok §1 block equal by cmp…" and "ok §2 words equal by cmp…".
   - The block's section heads are N, E, C, A, B and D. Its numbered items run 1–17.

### C. The entry's account of the routing (checked_entry.md:22–32)

10. **IMPRECISE.** checked_entry.md:23–26, raw (F) §7 against N1–N6.
    - The differences it states are right:
      - N1 names "every figure of the entry, the outputs, the secondaries and the TAU/4 row recounted equal from the 138 cells" and adds "G-CAL-n's 240 turns re-read" (raw (F):7, 9 and 102).
      - N2 drops "the list of record's next version names it" (F7.2, raw (F):135) and adds "as L2 item 1's kind". C15 carries the dropped part through G5.5's "the scoped porcelain status with `--ignored`/`-uall` as item 1's kind".
      - N5 adds "the secondary-DVs entry gets no line" (raw (F):127).
    - Missed difference of scope:
      - F7.3 reads "n-analyzer's departures, the reviewer's and the values-checker's inert, no strike (§4 item 4) [inert]".
      - N3 reads "n-analyzer's four declared departures, …" and drops the § pointer.
      - Raw (F) §4 item 4 also classes "The rest … inert".
    - Fix: after "…and adds "as L2 item 1's kind";" insert "item 3 names "n-analyzer's four declared departures", where the raw's item 3 names its departures as §4 item 4 classes them;".

11. **IMPRECISE.** checked_entry.md:27–28, raw (H) §4 against E8–E10 and N7.
    - Claim: "raw (H) §4's items 1–3 are E 8–10, each with the specification's details from the raw's §1 and §2, and item 10 adds "raws"; its item 4, the volume, is N 7, which names the [O]LMo-2-32B Instruct checkpoint".
    - What matches:
      - E9's details are all in raw (H) §2 items 1–3.
      - E8's self-test, file names, audits, outputs and FDBK/CORR order are in raw (H)'s header and §1 items 2, 3 and 6.
      - E10 adds "raws" and carries no details.
      - N7 names the checkpoint.
    - What does not: E8's e2b input, "e2b's sessions file of record (as e2b_verdict_analyze.py names it)", is not in raw (H).
      - `grep -c -F 'e2b_verdict_analyze'` on raw (H) prints 0.
      - Raw (H):39 has "e2b's files of record", and its header names three e2b session files (`data/e2b/h1_sessions.json`, `h1u_sessions.json`, `h2_sessions.json`).
      - The script exists: `git ls-files -- scripts/e2b_verdict_analyze.py` prints it.
    - Fix: "- raw (H) §4's items 1–3 are E 8–10: items 8 and 9 carry the specification's details from the raw's §1 and §2, except that item 8 names e2b's input as "e2b's sessions file of record (as e2b_verdict_analyze.py names it)", where the raw has "e2b's files of record", names three e2b session files and names no script; item 10 adds "raws"; its item 4, the volume, is N 7, which names the [O]LMo-2-32B Instruct checkpoint;"

12. **IMPRECISE.** checked_entry.md:29–31, raw (G) §5 against C11–C16 and D17.
    - Claim: "Item 11 calls the verify's form note its no-print rule; items 12 and 13 give the observations' answers and the dated notes in substance; item 15 names the list of record's next version v3".
    - What matches: the mapping, item 11, item 13 and item 15's "v3" (raw (G):48–56 against block lines 22–27 and 33). C14 equals G5.4, and D17 equals G5.7 once backticks are dropped.
    - What does not: G5.2 (raw (G):49) already gives the three observations' answers. C12's real differences are these:
      - It adds the anchor "(ans18 §6.1)".
      - It words observation 3 as the session's own act: "the coordinating session removes its two scratch copies … and names them". G5.2 has "the two scratch copies of the Q-F3 raws removed by the coordinating session, named in its next notes entry".
    - C15 also cites the forms by reference rather than listing them.
    - Fix: "Item 11 calls the verify's form note its no-print rule; item 12 adds the anchor "(ans18 §6.1)" and words observation 3 as the coordinating session's own act; item 13 gives the three dated notes in substance; item 15 names the list of record's next version v3 and its forms by reference to (G) §5 item 5;"

### D. The relays

13. **CONFIRMED.** checked_entry.md:33–42 and the message: the five relays.
    - Claim: "each block equal by `cmp` to the routing's lines, and each sent text, extracted by `jq` from the transcript, equal by `cmp` to its file". Plus each relay's content as the entry gives it.
    - In `<transcript>` there are six SendMessage calls after the PI's record: the five relays and one acknowledgement (observation 1).
    - For each relay, the assistant record's `.input.message` plus a newline is `cmp`-equal to sent_*.txt and to rec_*.txt. A second copy of each call, in an api-request-blob record, was excluded.
    - The block files equal these lines of the block:

      | Session | Block lines |
      |---|---|
      | n-analyzer | 1–19 and 32–33 |
      | n-build | 7–14 and 21–27 |
      | f3-build | 21–27 and 29 |
      | the dpo VERDICTS session | 21–27 and 30 |
      | the pod session | 14 |

    - Inside each sent file, the blocks between the dash lines are `cmp`-equal to the block files.
    - The sent texts carry what the entry says:
      - n-analyzer: the close line first (item 5), then items 8–10.
      - n-build: "for your information", with item 14 accepting its stricter form.
      - f3-build: item 14 classes its two declarations inert, item 13 records the note on raw (E) §0, and "Nothing for you to do".
      - The dpo VERDICTS session: item 13's two notes on raw (C) §0.
      - The pod session: item 7 alone, with "Nothing to start, clean up, terminate or update" and "the pod stays EXITED".
    - The coordinating session's own check printed "records 1 … EQUAL" five times and "block 1 EQUAL, block 2 EQUAL" (pod: "none sent").

### E. The rest of the entry

14. **CONFIRMED.** checked_entry.md:1–6, the heading. It matches raw (F):1 and :3, raw (G):1 and :7–9, and raw (H):1 and :3.

15. **CONFIRMED.** checked_entry.md:16–17.
    - Claims: "It is committed here with (F) and (G), as every routed seat raw has been…"; "item 10's raws are the analyses' own stdout raws".
    - `git status --porcelain -- results/raw` lists only the three new raws as untracked.
    - Raw (H):3 says "Code commits by path on the PI's routing".
    - E8 has "a stdout raw each" and E9 has "its raw".

16. **CONFIRMED.** checked_entry.md:43–47, items 8–10 go to n-analyzer.
    - Block lines 17–19 name no session.
    - Raw (H):3 has "the session that runs the analyses adds its entry".
    - The session's own message names it "n-analyzer: n_analyze.py and its 385-tuple battery".
    - Raw (H) §1 item 1 takes N-pod's DV (anl:3275–3286) and the analyzer's stream function (anl:144–156). §2 item 1 reads `N-pod_VERDICTS.json`.
    - The window terms are the relay's own (sent_nanalyzer.txt:41).
    - See observation 5.

17. **CONFIRMED.** checked_entry.md:49–53, n-analyzer's close line.
    - Claims: "(item 5; after R:549 at `b2052cd`): sent as a file by path, sha256 `87793113…b8c1`, 44 lines, and copied cmp-equal. In n-build's form at `b23f91d`, it cites raw (F) by path and full sha256 and names the routing's items 1–6 and 17 with their brackets; it quotes §0's first bullet whole, and carries §1–§3, §4's dispositions, §5's seven disclosures, §6's next steps and clocks, and item 7's blank word".
    - n-analyzer's message (a user-type cross-session record after the relay) gives a scratch path and the full sha256 ending …b8c1. It says "44 lines; it ends with one newline and no blank line", places the line "after R:549 at b2052cd", and says "It follows n-build's form at b23f91d".
    - `shasum | cut` and `wc -l` on the copies: 87793113…b8c1, 44.
    - The coordinating session's copy call printed "ok close_nanalyzer.md at the sha256 and line count sent (44)" and "ok both copies cmp-equal to the sent files".
    - The contents are checked in items 30–33.

18. **IMPRECISE.** checked_entry.md:53–56, the n-analyzer session's values-check.
    - Claim: "Its blind values-check, one pass over its v1 (27 items, all CONFIRMED, and 12 observations, ten applied in v2 and two standing), is committed here as [...] (sha256 `87419dae…05d7`, 212 lines)".
    - The digest and the line count are as the message gives them: 87419dae…05d7 and 212.
    - The raw's :3 describes one pass over v1. Its :134 reads "27 items: 27 CONFIRMED … 12 observations".
    - Its dispositions apply O1–O9. O10 is applied in part ("the clocks applied"; its other two parts stay out). O11 and O12 stand.
    - The message itself says "O1–O10 are applied in v2 (of O10, the clocks only)".
    - Fix: "(27 items, all CONFIRMED, and 12 observations: ten applied in v2, O10's only in its clocks, and two standing)".

19. **CONFIRMED.** checked_entry.md:57–61, the two coordinating close lines as described: §1's classes with each form note in its words and §2's answers; the three dated notes verbatim as block quotes; §3's classes. See items 26–29, and observation 4.

20. **CONFIRMED.** checked_entry.md:62: "Each line is placed as written or sent. Nothing else on any entry moves." Shown by item 34.

21. **CONFIRMED.** checked_entry.md:63–71, the removal (item 12, observation 3). Every sub-claim holds against the coordinating session's calls and their results:
    - It wrote `git ls-tree -r --object-only HEAD -- results/raw/` into a scratch file (1129 blobs), then ran `git hash-object` on each copy and `grep -c -x`. Each copy printed its abbreviated blob id and "equal to 1 committed file(s) under results/raw at HEAD".
    - `git ls-tree -r --format='%(objectname) %(path)'` printed the two committed names: the Q-F3 campaign's raw and its values-check raw.
    - The removal was one `rm --` call. Its first line has 4 words, 0 `$` and 0 `*`, and 2 literal absolute arguments.
    - `[ -e ]` then printed "removed: raw.txt" and "removed: vc_raw.md", and the folder's names were listed.
    - After the PI's record, four Bash calls name the folder (names, ids, names, the removal), plus three writes of text. None prints a line of either copy.
    - Now, `ls -1 <own>/s2026-11-25/f3-record-window/` lists RESULTS_mine.md, R_head.md, V_ns.txt, V_tree.txt, entry.md, gate.sh, msg.txt, results_dry.md and verify_f3rec.sh. Neither copy is there.
    - Raw (G):29 has "taken in `b449ed6`'s window". The removal call's date is 2026-11-28.

22. **IMPRECISE.** checked_entry.md:72–75, the form notes taken.
    - Claim: "(raw (G) §1 items 1–8 and §3 item 5; raw (F) §4 items 2 and 4) … among them the verify's no-print rule …, a window closing at its end notice, and the bracketed forms in patterns. The list of record v3 and WORKFLOW.md v1.1, which will carry them, are the seat's (item 15; no date)".
    - The sources and the three named notes are right (raw (G):14–21 and :37; raw (F):107 and :109).
    - But C15 has the two documents "carrying (G) §5 item 5's forms". Those are four forms (raw (G):52):
      - the scoped porcelain status;
      - `--name-only`/`--object-only`;
      - the verify's no-print rule;
      - the bracketed forms.
    - That list does not include the window's end notice, the prune, name-only listings, the substitution line or raw (F) §4's scratch note.
    - Fix: "The list of record v3 and WORKFLOW.md v1.1, which will carry raw (G) §5 item 5's forms among them, are the seat's (item 15; no date)."

23. **CONFIRMED.** checked_entry.md:76–80, the observation passed to the seat.
    - It matches n-analyzer's message: "With `.` as the include, a bracketed exclusion excludes exactly as the plain form does…"; "`git ls-files -- data/n/gvec ':!data/[n]/gvec/**'` left 6 of 6 names, while the plain form left 0. So ':!data/m[f]3/**' is safe only beside `-- .`, which item 3's form always has."
    - "names only, tested on this git" is the message's own label. I did not re-test it.

24. **CONFIRMED.** checked_entry.md:81–85.
    - Item 7's word is blank again, and the checkpoint and the volume are kept for PROPOSAL-s (block line 14). `b23f91d`'s message has "Item 7 leaves the PI's word on the volume's folders blank".
    - Item 6, section A, section B and item 17 "[yours]" match block lines 13, 29–30 and 33.

25. **CONFIRMED.** "The coordinating session ran nothing on a model" (entry:91 and the message), for the calls recorded in this sitting. A `jq` test over every Bash command after the PI's record finds none naming python, the stage scripts, torch or ssh.

### F. The close lines

26. **IMPRECISE.** checked_close_b2052cd.md:1–2, the heading.
    - Claim: "this entry's departures inert, no strike, each with its form note; its three observations answered."
    - Raw (G):7 gives "each with its form note" for the six "against the rules as written" only. §1 items 9 and 10 (raw (G):22–23) carry no form note, and item 8 carries one line.
    - Fix: "this entry's departures inert, no strike, with the seat's form notes; its three observations answered."

27. **CONFIRMED.** checked_close_b2052cd.md:2–37 and checked_close_b23f91d.md:1–7 and :28–35, the links, digests, quotations and attributions.
    - The full digest equals raw (G)'s sha256. Each link's text equals its target, and the target exists.
    - Every double-quoted span was tested with `grep -c -F` against raw (G) with `**` stripped: 23 spans in the first file and 8 in the second. Each was found, except "Route as given", which is the PI's own words.
    - The attributions are by reading:
      - §1 items 1–6 at raw (G):14–19: "Inert, no strike" five times, and item 5 "Permitted as used; inert".
      - Item 7 at :20, item 8 at :21, and items 9–10 at :22–23.
      - §2 (1)–(3) at :27–29.
      - §3 items 1, 4 and 5 at :33, :36 and :37.
      - f3-build's two facts as in R:772–781.

28. **CONFIRMED.** checked_close_b23f91d.md:10–15, :18–23 and :26–27, the three block quotes, byte for byte.
    - For each quote I removed the leading "      > ", joined the lines with spaces and ran `cmp` against the raw.
    - (a) against raw (G):34 from "(a) Raw (C)" up to " (b) Raw (C)": equal.
    - (b) against raw (G):34 from "(b) Raw (C)" to the end: equal.
    - The raw (E) note against raw (G):35 after "a dated note by the seat: ": equal.

29. **CONFIRMED.** checked_close_b23f91d.md:8–9, :16–17 and :24–25, the anchors "(the dpo session's observation (a) above)", "(b) above" and "the observation on raw (E) above". They match R:795–803, which come before R:841.

30. **CONFIRMED.** checked_close_nanalyzer.md: its identity and ending against the message.
    - sha256 87793113…b8c1 and 44 lines.
    - It ends with a single "\n" and has no blank last line.

31. **CONFIRMED.** checked_close_nanalyzer.md: its quotations. I tested 18 spans with `grep -c -F`:
    - The five N brackets are in both raw (F) and the block. "[yours]" and "Route as given" are in the block and the PI's words only.
    - The §0 quote is found whole in raw (F), bold included. It is raw (F):7 after the bullet's "- ".
    - The rest are in raw (F).

32. **CONFIRMED.** checked_close_nanalyzer.md: its claims and figures, against raw (F), the block and the VERDICTS entry.
    - The routing sentence matches the N1–N6 brackets, D17's "[yours]" and the PI's words.
    - §1–§3 match raw (F):1, :3 and :12–102: 138 cells, 7,680 records, 24 directions, 240 turns, and "L2 item 2's bar lifts at VERDICTS, m:318".
    - §4 items 1–4 and 5–6 match raw (F):106–111.
    - §5's seven disclosures match raw (F):115–121, and §6 matches raw (F):125–127.
    - "Routing item 6" is block line 13. Item 7 is block line 14.
    - The What-follows sentence matches R:548–549.
    - The VERDICTS entry itself (R:217–549) holds neither "7,680" nor "240". The line attributes those figures to raw (F)'s sections.
    - The raw is untracked, and `git log --diff-filter=A` over its path prints nothing, so the commit that adds it will be its first.

33. **CONFIRMED.** checked_close_nanalyzer.md: its form against n-build's line (R:1139–1162).
    - Nine fixed strings are each found once in both joined texts: the head, the committed-by-path and first-commit sentence with its `git log` span, the own-hash and routing sentence, "in its section N, and item 17 "[", the PI's-words sentence, "- This entry's **", and "which routing item 7 leaves blank".
    - Layout: one top bullet at 2 spaces, 8 continuation lines at 4, 8 sub-bullets at 4, and 27 continuation lines at 6.

### G. Placement, widths, the values-check raw, the message

34. **CONFIRMED.** The placement.
    - The RESULTS.md working blob equals the HEAD blob: `git rev-parse HEAD:RESULTS.md` and `git hash-object` both give a8ecb5a0.
    - I rebuilt the draft by process substitution: R:1–23, then checked_entry.md, R:24–215, checked_close_b2052cd.md, R:216–549, checked_close_nanalyzer.md, R:550–841, checked_close_b23f91d.md, and R:842 to the end. `cmp` against checked_RESULTS_draft.md: equal.
    - The line counts agree: 43,031 + 93 + 37 + 44 + 35 = 43,240.
    - R:22 is the Log heading and R:23 is blank. At each insertion point the lines are the last text line, a blank line and the next heading: R:215–217, R:549–551 and R:841–843.

35. **CONFIRMED.** Widths and endings.
    - `LC_ALL=en_US.UTF-8 /usr/bin/grep -n '.\{119,\}'` finds only link lines: entry lines 9, 12 and 15; line 3 of the b2052cd close; line 4 of the b23f91d close; and line 3 of n-analyzer's close.
    - No file has tabs or trailing spaces.
    - The entry ends "\n\n". Each close-line file ends with a single "\n".

36. **CONFIRMED.** checked_vc_nanalyzer.md: its identity and the public-repository screen.
    - It is the file the message names (item 18).
    - `grep -c` finds no local root, no session id or UUID, no user name, no at-sign, no IPv4, no clock-time pattern, no plain marker word and no campaign-folder name.
    - The one host-shaped match is the script name "replay.sh". Its two mentions of the system temp folder's name also appear 10 times in RESULTS.md at HEAD.

37. **CONFIRMED.** checked_msg.txt: its form and its claims.
    - `LC_ALL=C tr -d '\000-\177' | wc -c` prints 0, so it is ASCII only. It has 3 lines: line 2 is empty and line 3 is the co-author line.
    - Its claims agree with the entry and the raws: the three paths with cut-checked abbreviations; "every figure recounted equal from the 138 cells" (raw (F):7, whose 7,680 records are the 138 cells'); (G)'s six departures, each with a form note (raw (G):7); the reads at the edge of item 1, observations 1–3 and the three dated notes; (H) post hoc; the routing raw; 87793113…b8c1 and 87419dae…05d7; "(raw (G) s1-s2)" and "s3's classes"; the relays; item 7.

### H. Not checkable now

38. **NOT CHECKABLE.** The future commit and what follows it.
    - entry:89–92: "Committed by path: …", the commit-time count of 0, and "Not pushed".
    - The message: "committed here unchanged by path", the count, and "Not pushed".
    - The close lines: "is committed by path in the commit that adds this line" and "the next RESULTS entry names it in full".
    - Everything about them that is checkable now holds: the contents as described, the raws untracked and unchanged, and no earlier add of raw (F).

## Observations

1. **A digest slip in a chat message.**
   - The sixth SendMessage after the PI's record is the acknowledgement to n-analyzer. It is not a relay, and the entry does not name it.
   - It gives the close line's digest as "877931138197…c8c1". By `cut -c61-64` the last four characters are "b8c1".
   - It is a slip by eye in a chat text, and no committed text carries it.
2. **Differences the entry does not state.** None of these changes a ruling.
   - N1 says "accepted as computed" where F7.1 has "The VERDICTS of record accepted", and N1 drops "(§1–§3)".
   - N4 adds "24-direction". N6 adds "enter".
   - N7 writes "KEPT" in capitals, and its bracket reads "volume and checkpoint" where H4.4 has "the volume and checkpoint".
   - E9 drops "run the same way".
   - C11 adds "of the Q-F3 raw". C13 drops "§3 items 2–3".
   - C15's bracket is "[owed; no date]" where G5.5 has "[owed by the seat with WORKFLOW.md v1.1; no date]".
   - "this raw" becomes "raw (F)" and "raw (G)", and the section heads add the raws' letters.
3. **The block's head.**
   - Lines 1–5 (the three raws with their sha256s and bytes, and "HEAD b2052cd; origin/main 0f3d8c0 (one commit unpushed)") are in no raw's block.
   - Neither the routing raw nor the entry names the head among the parts that are not from the raws (item 7).
   - The head's facts hold: HEAD is b2052cd, the tracking ref is 0f3d8c0, and b2052cd's parent is 0f3d8c0.
4. **"The departures passed there" (entry:60–61).** Raw (G) §3 item 5 also classes "the two `b2052cd` checks'" departures. Those were declared at `b2052cd`, not passed at `b23f91d`. The close line itself names both correctly.
5. **"Whose DV and bootstrap streams Analysis 1 takes" (entry:44–45).** Raw (H) §1 item 1 takes N-pod's DV and the analyzer's stream function (anl:144–156), but under its own keys `n-boot|<unit>|<arm>`, not N-pod's streams. "Stream function" would be exact.
6. **A self-test the raw does not ask for.** The relay to n-analyzer asks for both scripts "each with its self-test". Raw (H) specifies a self-test only for Analysis 1 (§1 item 3), so this is the coordinating session's own term.
7. **A command that did not run as meant.** In the coordinating session's extraction call, `cat -A` failed on BSD cat ("illegal option -- A"). The next call's `sed -n l` showed the bytes. This belongs to the held sweep.
8. **Its quotation check, line by line.** The coordinating session checked quotations with `grep -o '"[^"]*"'` line by line over its sources, which would not pair a quotation broken across lines. The joined-text check here found every span, so nothing is affected.
9. **Copies from another session's scratch.** n-analyzer's two files were copied with `cp` from that session's scratch, a class raw (G) §1 item 9 lists. n-analyzer's message also declares a departure of its own, a `git grep` that printed six lines of the Q-F3 driver script. That is for n-analyzer's next entry and is rightly not in this one.
10. **Calls after this check began.** `<transcript>` shows tool calls after this check was launched: writes of gate.sh, verify.sh and a pre-push script. They fall outside this check.
11. **The build's width bar.** The build checked n-analyzer's line against a 120-character bar. It passes at 118 as well (item 35).

## My own departures

- **Transcript.** 26 Bash calls ran over `<transcript>`, each with `/usr/bin/grep -F` on a fixed string before `jq`.
  - Output beyond a single needed record:
    - metadata of every tool call after the PI's record (id tails, tool names, descriptions and file basenames, memory-file basenames among them);
    - metadata (type, length, booleans) of five cross-session records;
    - six SendMessage calls' short fields, including the first ten characters of each recipient id;
    - the commands and results of 14 of the coordinating session's own calls, which the brief names. These were masked for roots, ids, ISO stamps and the campaign folder with `sed 's/m[f]3/<F>/g'`. Their results include name-only listings of folders in `<own>`.
  - Two outputs showed full local paths: my first relay `cmp` (its EOF messages) and n-analyzer's message, which holds two paths into that session's scratch with its UUID.
  - That message also showed the campaign folder's plain name once, in a script name.
  - The PI record's print showed the paste markup's identifier.
  - My first relay extraction caught a duplicate api-request-blob record. I redid it over assistant records only.
  - None of this output is in this report.
- **Reads (Read tool):** 18. The brief; the seven checked texts; the three raws, whole; five sent files; and RESULTS.md lines 766–841 and 1136–1163.
- **Content searches:** `/usr/bin/grep` over named files only: RESULTS.md (several searches and `sed -n` ranges), raws (F), (G) and (H), the two latest committed routing raws, the list of record v2, and files in the sitting folder. No recursive grep, no `git grep`, no pickaxe.
- **git:**
  - `git rev-parse` of HEAD, HEAD:RESULTS.md, origin/main (the tracking ref) and `b2052cd^`.
  - `git ls-files` with the brief's pathspec, piped to a name grep and `tail`.
  - `git status --porcelain -- results/raw`.
  - Three commands naming one file outside data/ without the exclusions: `git hash-object -- RESULTS.md`, `git ls-files -- scripts/e2b_verdict_analyze.py`, and `git log --diff-filter=A --format=%h` over raw (F)'s path (which printed nothing).
  - No git write, no fetch, no network.
- **Counts, listings, hashes:**
  - `wc -c` / `wc -l` on the three raws, on sitting-folder files and on RESULTS.md; `grep -c` counts; `LC_ALL=C tr | wc -c` on the message; `[ -e ]` tests of five results/raw paths.
  - Two `ls -1`, of the sitting folder and of `<own>/s2026-11-25/f3-record-window/`, names only.
  - `shasum` on 3 raws and on 11 sitting-folder files.
  - `od -c` of last bytes; `cut`, `paste`, `sed`, `sort | uniq -c`, and process substitution for `cmp`.
  - `for` loops over 3, 7, 11 and 5–6 items; `while read` loops over quoted spans (three runs) and over links (one).
- **A stray no-op.** One command held an environment-variable assignment named awk_free before a `grep -c` redirected to the null device. No awk ran. The display after it was garbled, and I redid it with `grep -c`.
- **Patterns.** Guard words and the campaign folder appeared only bracketed and quoted, in patterns and in the pathspec. One screening pattern typed a user-name string, in command text only.
- **Bars kept.** No interpreter but `shasum` and `jq`, and `jq` over the transcript only. No file written. Nothing under data/ listed or read. No other session's folder, the side-session folder or the memory folder touched.

## Tallies

38 items: 30 CONFIRMED, 7 IMPRECISE (items 7, 10, 11, 12, 18, 22 and 26), 0 FAIL, 1 NOT CHECKABLE (item 38). 11 observations.

