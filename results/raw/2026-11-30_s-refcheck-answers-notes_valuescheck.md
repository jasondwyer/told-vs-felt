# The coordinating session's notes on the PI's routing of the seat's answer to n-build's referent check of PROPOSAL-s
v0.1 (PI date 2026-11-30): the blind values-check, as returned, with every disposition

2026-11-30. Code (the coordinating session).

**What was checked.** One blind pass by a subagent, over these drafts:
- the entry's draft (sha256 `79a454d7…72c9`, 120 lines);
- the coordinating session's close line on `e9ca222`'s entry (`108b8d5d…e146`, 22 lines);
- n-build's close line on the referent-check block, placed verbatim (`665ba067…6dbc`, 38 lines);
- the dpo VERDICTS session's close line on its note, placed verbatim (`39cac697…8b78`, 27 lines);
- the routing raw (`39fa9f72…2c1b`, 55 lines);
- the commit message's draft (`9087ed88…dae1`, 3 lines);
- their placement in a draft of the new `RESULTS.md` (`086d669c…c15e`, 44,325 lines).

No run was live on the laptop. The pass was read-only and ran no Python.

**The checker's brief** was the Agent call's prompt, kept as a file in the coordinating session's scratch folder
(sha256 `24026815…943d`, 148 lines). It is not committed, because it names the local roots in full. It:
- named the sources:
  - the seat's raw and the dpo note, each to be read whole, with the referent-check block and PROPOSAL-s v0.2 where a
    claim needs them;
  - the PI's three records in the coordinating session's transcript (the routing, the placement message, and the "Yes"
    with the question it answers), with their extractions;
  - the four relays, by session id, with their templates, built files and extractions;
  - the two sessions' messages after the relays;
  - the coordinating session's own checks in its transcript;
  - the records the entry cites: push #34's, the screen of `705fa7f..e9ca222`, and the side-session event that quotes
    the n-build and n-analyzer sessions' checks of the push;
  - the repository at `e9ca222`: `e9ca222`'s entry, raw (J) and the routing raw of 2026-11-29;
- told the checker that the transcript's compaction summaries are not sources;
- quoted the list of record v2's items 1–5 verbatim, from `2026-11-10_list-of-record-v2_design-to-code_answers.md`
  (its lines 18–22);
- barred:
  - any interpreter but `shasum` and `jq`, any write and any network;
  - a whole-tree `git status`;
  - anything under `data/*/ckpt`, `data/*/reports` or the campaign folder, and the Q-F3 campaign's raw and its
    values-check raw;
  - the memory folder, other sessions' folders and the side-session notes folder;
  - guard words and the campaign folder's plain name in any command text, with masking by a bracketed regex, and a
    quotation of the seat's raw's one plain naming of that folder;
  - long and time-ordered listings, an unpruned `find`, and `git ls-tree` but with `--name-only` or `--object-only`;
  - printing any matched string from the screen's outputs, or the paste markup's tag text;
- set item 3's pathspec, with the campaign folder's and the gate artifacts' exclusions, on every git command over the
  tree or a range, and the Q-F3 raws' exclusion on a content search;
- barred from the report local paths, session ids, the user's name, any email address or email domain (a test address
  on a reserved domain included), any address or port, the volume's host name, and clock times.

**The report** is in §2, extracted verbatim by `jq` from the subagent's hand-back, its `SubagentHandback` call in its
own transcript, byte for byte, with no mask: 314 lines as `jq -r` wrote them (the message's 313 newlines, its last
line ended by the newline `jq` adds; sha256 `1c3089c6…9433`).
- It is equal by `cmp` to the hand-back as the coordinating session's transcript records it, with the harness's
  two-space indent stripped; the harness's frame follows it there.
- It names no local root. Its `<repo>`, `<own>` and `<transcript>` are the repository, the coordinating session's
  scratch and its transcript.
- Its tool calls, by a count of distinct tool-use ids in its transcript: 90 `Bash`, 9 `Read` and the hand-back.

**Totals:** 73 items (64 CONFIRMED, 5 IMPRECISE, 0 FAIL, 4 NOT CHECKABLE) and 9 observations.

## 1. Dispositions

- **The five IMPRECISE items,** each applied in the checker's words:
  - item 16 (the entry's "so that the seat's raw, the referent-check block and the note are committed before v0.2's
    commit cites them", where v0.2 cites only the block): now "so that the seat's raw, the referent-check block (which
    v0.2 cites, its line 3) and the note are committed before v0.2's commit";
  - item 21 (the entry's account of n-build's checks of its close line): now "n-build ran no blind check on it, but
    checked by tool each quotation against its source, the block's and the seat's raw's sha256s in full and v0.2's by
    cut, the widths and a leak screen (0); this commit's values-check covers it";
  - item 23 (the entry's "and ran no blind check" for the dpo VERDICTS session's line, where the session's message
    says nothing of a blind check): now "and reports no blind check";
  - item 56 (the routing raw's head, "its last line ended by the newline the extraction adds", which §2's last line
    is not): now "the last line of §1 and of each §3 text is ended by the newline the extraction adds, and §2's by
    its record's own newline before the markup's closing line";
  - item 63 (the message's "(items 3 and 4)" for the referent check and v0.2's commit): now "(item 3)".
- **The four NOT CHECKABLE items** (34, 36, 66 and 69): the commit's own and what follows it, met by the gate, the
  verify and the push's checks, or owed after the commit.
- **The observations:**
  - 1, n-build's referent check of v0.2, which came back clear after the drafts froze, its note 3 wanting the seat's
    word before G-ANL-s (step 6): left to v0.2's commit, which records the check and its four notes; note 3 went to
    the PI for the seat;
  - 2, item 10's clause on screen findings: noted; no finding has been read and named for these commits, so any
    finding holds the push for the PI;
  - 3, section M's citation of the seat's raw §4 items 1 and 2 for "inert", where §4 item 2 calls D "clean": noted;
    "A, B, D inert" is routing item 5's, as the seat's raw §0 has it;
  - 4: noted; it reads correctly;
  - 5, n-build's figure "≈ 1.3–1.5 h" under its cite of the seat's raw §0, which has "≈ 1.25–1.53 h": passed
    to n-build, no change asked; it is not a quotation, and the rounding is v0.2's and routing item 2's;
  - 6, the dpo VERDICTS session's account of its widths: noted; the session has corrected it, and the entry was right;
  - 7, the relay bullet's compression: noted;
  - 8, the coordinating session's later messages (two acknowledgements of the close lines, and two notes to n-build on
    v0.2's check and its window), none of them a relay of the routing: noted;
  - 9, the copies of the close lines from n-build's scratch folder and the shared notes folder, and the routing
    extraction's `jq` over the whole transcript with no `grep -F` prefilter (one output of about 1.3 MB persisted):
    under the entry's held clause, for the seat to class.
- **The checker's own departures,** as its report states them: for the seat to class. Among them, two slips against
  its brief: `jq` once outside the transcript (the `length` of the screen's `gl.json`, which printed 0), and `awk`
  once with no program (which printed nothing).
- **Edits after the check:** the five applications above, the values-check's own lines in the entry and the message,
  and the rewraps they needed; checked by tool, by a word diff of each checked copy against its final text, each hunk
  an application, a rewrap or a fill. No second pass was made.

## 2. The report, as returned

# Blind values-check: the coordinating session's notes on the PI's routing of the seat's answer to n-build's referent check of PROPOSAL-s v0.1 (after `e9ca222`)

Scope: the six frozen texts and the draft in `<own>/s2026-11-30/refcheck-answers/`. Sources: the seat's raw, v0.2, the block and the note, `<repo>` at HEAD `e9ca222`, the records in `<own>`, and the PI's, sessions' and coordinating session's records in `<transcript>`. Everything was read-only. The only interpreters were `shasum` and `jq`, apart from two slips listed under departures.

**Result:** 73 items, 0 FAIL, 5 IMPRECISE (items 16, 21, 23, 56, 63), 4 NOT CHECKABLE.

## Items

### checked_entry.md

1. **L1–5, heading.** Claim: the seat's raw, the block "as the check of record" and the note are "committed here unchanged by path", with three close lines; v0.2 goes to n-build "for its referent check (v0.2 §8 step 2) and, if that is clear, its commit after this one". **CONFIRMED.**
   - v0.2 L130: "2. Referent check (§9) of v0.2".
   - Routing item 9: "(committed with the raw, by path, as the check of record)".
   - `stage.sh` L17 stages exactly the seat's raw, the block, the note, the routing raw, the values-check raw and RESULTS.md. It stages no PROPOSAL-s file.

2. **L6–10, the placement message (§2).** Claim: each file placed untracked and unchanged, nothing committed, "for the seat to read both in one sitting". **CONFIRMED.**
   - Lines 4–8 of the jq extraction of the PI's placement record are cmp-equal to `<own>/s2026-11-29/s-refcheck-place/pi_msg_raw.txt` and to routing raw L36–40.
   - The record's last line is "Nothing committed; the seat reads both and answers in one sitting."

3. **L10–11.** Claim: "relayed the message whole to each session, and each placed its file by a plain copy". **CONFIRMED.**
   - Both placement relays (the SendMessage `message` field) are cmp-equal to `rec_*.txt`, which equal `blk_*.txt`. Lines 4–8 of each are cmp-equal to the PI's five lines.
   - n-build's report: "a plain cp -n of v1 … cmp gives EQUAL".
   - The dpo session's turn, read by the coordinating session through list_events: "I copied the note, unchanged … Commands run: only `cp`, `shasum`, `wc`, `cmp` and `git`".

4. **L11–14, the placement checks.** Claim: sha256s checked in full, 245 lines and 19,438 bytes, 67 lines and 4,646 bytes, each cmp-equal to its own copy, untracked, not ignored, nothing staged. **CONFIRMED.**
   - The coordinating session's two check calls printed both full sha256s, "lines 245, bytes 19438" and "lines 67, bytes 4646", "cmp EQUAL to my copy" (copies under `<own>/s2026-11-29/sitting-j-s1/`), "??", "not tracked", "not ignored" and "nothing staged".
   - My own `shasum`, `cut` and `wc` give the same figures.

5. **L15–17, the seat's two files.** Claim: re-hashed equal to the routing's head (sha256 in full, lines, bytes), untracked, not ignored, HEAD and origin's main at e9ca222; the seat's raw read whole. **CONFIRMED.**
   - The re-hash call printed both full sha256s (equal to routing L11–12), 165 lines / 47,471 bytes and 94 lines / 17,739 bytes, "??", not tracked, not ignored, and HEAD and the tracking ref at e9ca222.
   - Its Read of the seat's raw had no offset or limit and returned 94 lines.

6. **L18–20.** Claim: the seat's raw is `ac870a85…c87b`, 17,739 bytes, 94 lines. **CONFIRMED** (`shasum` with `cut`; `wc`).

7. **L21–23.** Claim: v0.2 is `4a9ab6a7…305a`, 47,471 bytes, 165 lines, the answer of record (seat's raw line 3), not staged, its commit n-build's (item 3). **CONFIRMED.**
   - Seat's raw L3: "**The answer of record is PROPOSAL-s v0.2**".
   - `stage.sh` names no PROPOSAL-s file. `git log --all` on v0.2 shows 0 commits.

8. **L24–28.** Claim: routing raw `39fa9f72…2c1b`, 55 lines; the message whole, 21 lines, extracted by jq, no paste markup; §2 and §3; ten items in four sections. **CONFIRMED.**
   - The routing record is a plain string of 21 lines with no `<` or `>`.
   - Sections hold items 1–4, 5–6, 7–9 and 10.

9. **L30–36, differences in the head and brackets.** Claim: the head names v0.2 first with full sha256s, lines and bytes and "untracked by the seat, sha256 verified on the laptop", where the block leaves sha256s and bytes "to the paste"; items 2 and 6 carry the PI's words; item 10 is "[push]" where the block has "[yours]"; the message has no line for "PI: ___". **CONFIRMED.**
   - Seat's raw L74, L78, L84, L92 and L94 against message L1–3, L7, L13 and L21, by `grep -F` counts.

10. **L37–38, the listed drops.** Claim: item 2 drops "more model time" and "with less room"; item 3 drops "Code's" and "(step 3)"; item 4 drops "(the PI's order, 0.9 (6))" and "the pod on your word"; item 8 drops "(rc:245)". **CONFIRMED.**
    - Word diff of seat's raw L76–92 against message L5–21, with bold and code marks removed.

11. **L39–41.** Claim: section S's head adds "n-build"; heads plain; marks dropped; "and wording besides, none of it changing a ruling". **CONFIRMED.** The rest of the word diff is wording only, and no bracket or ruling moves:
    - item 1: "(95) and (96) recorded … as its §10 has them" became "(95), (96) … (its §10)";
    - item 4: "on the laptop and model-free, then" became "laptop, model-free;";
    - item 5: "B and D" became "B, D";
    - item 7: "The three dated notes of §5 recorded in" became "The seat's three dated notes on raw (J) (raw §5) into";
    - item 8: "in §6" became "(raw §6)";
    - item 9: the session names are reworded.

12. **L42–45, the routing relays.** Claim: verbatim, each block cmp-equal to the routing's lines, each sent text equal to its file; n-build got the message whole, the dpo session the head, M and C. **CONFIRMED.**
    - `blk_nbuild.txt` L4–24 equals `pi_msg_raw.txt`.
    - `pi_msg_pdpo.txt` equals lines 1–4 and 11–18 of `pi_msg_raw.txt`, and equals `blk_pdpo.txt` L4–15.
    - Both sent `message` fields are cmp-equal to `rec_*.txt`, which equal `blk_*.txt`. The templates' heads and tails are equal.
    - Each relay's body puts "Item 9 first".

13. **L46–49.** Claim: no relay to n-analyzer, the pod session or f3-build; Q-F3's VERDICTS waits "as before, for POSTING v1, the PI's", and now also for C's disclosure. **CONFIRMED.**
    - Every message-sending call after the routing went to n-build or the dpo session.
    - HEAD R:119: "nothing for Q-F3, whose VERDICTS waits for POSTING v1, the PI's".
    - Routing item 6 sets C's disclosure before Q-F3's VERDICTS entry.

14. **L50–53, items 1 and 2.** **CONFIRMED.**
    - v0.2 L3 gives "PI date 2026-11-30".
    - v0.2 L7: "1,120 more sessions, ≈ 1.3–1.5 h more model time; 8 h still holds".
    - v0.2 L21 holds ledger (95) and (96); §10 is at L152–163; routing items 1–2.

15. **L54–58, item 3.** Claim: the referent check against §9 (§8 step 2); a STOP to the PI and the seat with nothing committed; minor residues as dated notes; else v0.2's commit (step 3) with the archive moves and three routing blocks quoted as §0.9's record, in a window on this commit. **CONFIRMED** (v0.2 L130–131; the n-build relay).

16. **L58–59.** Claim: "so that the seat's raw, the referent-check block and the note are committed before v0.2's commit cites them". **IMPRECISE.**
    - Of the three files, v0.2 cites only the block: its path appears 2 times and `88cd2bc1` 3 times. The seat's raw's path and `ac870a85` appear 0 times; the note's path and `19d8f101` appear 0 times.
    - n-build's stated plan for its v0.2 entry (quoting the routing blocks' S sections and its four notes) does not cite the note.
    - Fix: "…so that the seat's raw, the referent-check block (which v0.2 cites, its line 3) and the note are committed before v0.2's commit."

17. **L59–61, steps 4–7.** **CONFIRMED** (routing item 4; v0.2 L132 "6. G-ANL-s (649 tuples)"; the relay's item 4). See observation 1.

18. **L62–66, section M.** **CONFIRMED** (routing items 5–6; seat's raw L11 and L57–60). See observation 3.

19. **L67–68.** Claim: three close lines after R:163 in item 9's order. **CONFIRMED.**
    - At HEAD, L163 is "…Not pushed at commit: item 8 is the PI's word.", L164 is blank and L165 opens the 2026-11-28 entry.

20. **L69–77, n-build's close line.** Claim: sent by path, `665ba067…6dbc`, 38 lines, copied cmp-equal; its contents as described; one line over 118 characters (the link line); the conditional quote. **CONFIRMED.**
    - n-build's message gives that sha256 in full and 38 lines.
    - The copy call printed "copied, cmp-equal" and the equal sha256.
    - Only L4 is over 118 characters (120). The quoted phrase spans the close line's L31–32.

21. **L75.** Claim: "n-build ran no blind check on it, but checked each quotation and figure by tool". **IMPRECISE.**
    - n-build's message lists what it checked: every quotation against its source; the block's and the raw's sha256s in full; v0.2's abbreviation by cut; the line widths; a leak screen of 0.
    - It names no check of the other figures (bytes, lines, 1,120, 649).
    - Fix: "n-build ran no blind check on it, but checked by tool each quotation against its source, the block's and the seat's raw's sha256s in full and v0.2's by cut, the widths and a leak screen (0); this commit's values-check covers it."

22. **L78–84 and L86, the dpo session's close line.** **CONFIRMED.**
    - Its message gives `39cac697…8b78` in full and 27 lines; the copy is cmp-equal.
    - It cites R:127–132; quotes the brackets of items 5, 6 and 9; and has bullets on §4 items 1, 2 and 4, on §4 item 3, on its next step and on the git-log sentence.
    - Only L5 is over 118 characters (138).

23. **L84–85.** Claim: "The session checked it by tool (…) and ran no blind check". **IMPRECISE.**
    - Its message reports "The check (CHECK PASS)": 14 quotes verbatim, both digests, the anchors, no marker word, no local path. It says nothing about a blind check either way.
    - Fix: "…no marker word and no local path) and reports no blind check; this commit's values-check covers it."

24. **L87–89.** The coordinating session's close line: three verbatim block quotes; raw (J) stands. **CONFIRMED** (items 39–40).

25. **L90.** Claim: "Each line is placed as written or sent. Nothing else on any entry moves." **CONFIRMED** (item 71).

26. **L91–93, item 8.** **CONFIRMED.**
    - Block L245, its last line: "**Departures:** Code knows of none."
    - Seat's raw §6: "an `ls` of the folder and a `head -c` of one file, both before the script was written — the kind of §4 item 1, declared here".
    - Routing item 8 rules them "[inert]".

27. **L94–97, push #34.** Claim: `705fa7f..e9ca222` (full hash) on the PI's "Yes", answering "Shall I push e9ca222 to the public origin now? Yes or not yet.", for item 8 "[yours]". **CONFIRMED.**
    - `git rev-parse` gives the full hash; its parent is 705fa7f.
    - In the transcript, the push result ("705fa7f..e9ca222 … -> main", "push exit=0") comes after the Yes record.
    - `pi_word.txt`; the 2026-11-29 routing raw L33: "8. These commits' push [yours]."

28. **L97–100.** Claim: the push went after the verify, the screen (six classes CLEAR, gitleaks 0) and the pre-push; read back with HEAD, tracking ref and ls-remote equal, behind/ahead 0 0; e9ca222's close lines said the next entry names it; n-build and n-analyzer each checked. **CONFIRMED.**
    - The question's record says "it passed verify and the screen".
    - `screen.txt`: range 705fa7f..e9ca222, six classes each "0 distinct; inside: 0 -> CLEAR". `gl5.txt`: "gitleaks findings: 0".
    - The pre-push re-run after the Yes printed "PREPUSH PASS"; the read-back printed "READBACK PASS".
    - e9ca222's RESULTS.md, L336–337 and L343–344: "the next RESULTS entry names it in full".
    - The side-session event: n-analyzer, "Push #34 is on origin … checked by tool"; n-build, "I checked e9ca222 by tool".

29. **L101–104, item 10.** **CONFIRMED** (routing L21 against seat's raw L92; the read-back; the relay's "Item 10 is mine"). See observation 2.

30. **L106–108, observation 1.** **CONFIRMED.**
    - n-build's placement report discloses the two jq reads.
    - The dpo session's report names only `cp`, `shasum`, `wc`, `cmp` and `git`.
    - The seat's raw contains "jq" 0 times, "placement" 0 and "transcript" 0.

31. **L109–110, observation 2.** **CONFIRMED** (seat's raw L92; push #34).

32. **L111–114, the held clause.** **CONFIRMED** (HEAD R:142–146, and R:159 for the second pass's observation 1).

33. **L116–117, committed by path.** **CONFIRMED** as staged by `stage.sh` (L4–8, L17). The commit itself comes after this check.

34. **L117–118, the home-folder count of 0.** **NOT CHECKABLE.**

35. **L118, "ran nothing on a model".** **CONFIRMED.** The session's 45 Bash calls from the placement record to this check's launch contain no `python`, no marker word and no `nice` or `caffeinate` (bracketed, case-insensitive count 0).

36. **L118–119, "Not pushed at commit: item 10 pushes it…".** **NOT CHECKABLE** (future).

### checked_close_e9ca222.md

37. **L1–3.** Claim: PI date 2026-11-30, the sixth sitting, item 7 of section C, "R:121–126 at e9ca222". **CONFIRMED.**
    - At HEAD, R:121–123 is the n-analyzer session's observation and R:124–126 the values-check's observations 2 and 3. R:127 starts the note's bullet.

38. **L3–7.** The seat's raw's link and full sha256; item 7 "[record]", item 9 "[route]". **CONFIRMED.**

39. **L8–10, L14, L18–19, the note headers.** **CONFIRMED.**
    - Seat's raw L3: "`R:N` = RESULTS.md at `705fa7f`"; L64–66.
    - At 705fa7f, RESULTS.md L103–117 is the passage, and L112 ends with "and name no RC4".

40. **L11–13, L16–17, L20–22, the three block quotes.** **CONFIRMED.** Each, unwrapped, is cmp-equal to seat's raw L64, L65 and L66 without "1. ", "2. ", "3. ".

### checked_close_nbuild.md

41. The file is `665ba067…6dbc`, 38 lines, 4,035 bytes, equal to n-build's message (shell compare). **CONFIRMED.**

42. **L1–8.** Block link, full sha256, 19,438 bytes, 245 lines; "carried only by sha256"; placed as a plain copy; quote of routing item 9. **CONFIRMED.**
    - HEAD R:85 gives `88cd2bc1…88eb` and 245 lines, with no path.

43. **L8–15.** The seat's raw and v0.2 figures; "§10 disposes of every item of the block by its label"; brackets of items 1–4, 8 and 9. **CONFIRMED** (v0.2 L148; routing L6–9 and L17–18).

44. **L16–23, the S1 and S2 bullet.** **CONFIRMED.**
    - Both quotes are verbatim (seat's raw L7; v0.2 L21).
    - The §10 content matches v0.2 L152–153: (γ), UNRESOLVED, 3 × 2 × 2, 649 tuples, (α) and (β) declined; form (i) fixed, `s-src`, G-POOL. "to the number" is at seat's raw L9.

45. **L24–27, the ledger (96) bullet.** **CONFIRMED** (seat's raw L8; v0.2 L7; routing item 2). See observation 5.

46. **L28–30.** Q1–Q3 and the nine notes; "the build follows the document, never a note"; the block's §6, none. **CONFIRMED** (seat's raw L51; block L222 and L245).

47. **L31–35, what follows.** **CONFIRMED** (v0.2 §8; routing items 3–4).

48. **L36–38, first commit of the block and the seat's raw.** **CONFIRMED** (`git log --all -- <path>`: 0 commits for each).

### checked_close_pdpo.md

49. The file is `39cac697…8b78`, 27 lines, 2,702 bytes, equal to the dpo session's message. **CONFIRMED.**

50. **L1–13.** Note figures; "passed to the seat by sha256 only (R:127–132)"; plain copy; the seat's raw "classes the note in its §4, read whole"; brackets of items 5, 6 and 9. **CONFIRMED** (HEAD R:127–132 gives a sha256 and 67 lines with no path; seat's raw L55).

51. **L14–22.** All eleven §4 quotations are found verbatim in seat's raw L57–60. **CONFIRMED.**

52. **L23–27, next step and the note's first commit.** **CONFIRMED** (the relay's item 6; `git log --all`: 0 commits).

### checked_routing_raw.md

53. **L1 and L3, title and head.** Three messages and one question; §1 dated 2026-11-30; both files' sha256s, bytes and lines; who commits what (item 3). **CONFIRMED.**

54. **L3, the §2 and §3 claims.** **CONFIRMED.**
    - §2: the block `88cd2bc1…88eb` (245 lines) and the note `19d8f101…02ea` (67 lines); items 5 and 9.
    - §3: earlier than §2 (the Yes record precedes the placement record); item 8 "[yours]".

55. **L5.** Claim: "extracted by jq … never retyped, and is reproduced byte for byte". **CONFIRMED** (item 61; the extraction call wrote the record by `jq -r`, then copied it unchanged).

56. **L5.** Claim: "its last line ended by the newline the extraction adds". **IMPRECISE.**
    - True for §1 and both §3 texts, whose record strings have no final newline.
    - §2's last line (the record's line 8) is followed in the record itself by a newline and then the markup's closing line.
    - Fix: "…reproduced byte for byte; the last line of §1 and of each §3 text is ended by the newline the extraction adds, and §2's by its record's own newline before the markup's closing line."

57. **L5.** Claim: §1 is "a plain string of human origin with no paste markup, 21 lines", a three-line head, each section after a blank line. **CONFIRMED.**
    - The record's origin is human (user type external). Its string has 21 lines, no `<` or `>`, and blank lines at 4, 10, 14 and 19.

58. **L5.** Claim: the items follow §7, with the stated differences. **CONFIRMED** (items 9–11).

59. **L5.** Claim: §2 is five lines inside the paste markup, with the markup's two lines and two empty lines left out; it was relayed whole. **CONFIRMED.**
    - The record is: lines 1–2 empty, line 3 an opening tag, lines 4–8 the message, line 9 the matching closing tag, then a final newline.
    - Line 3 with "<" changed to "</" equals line 9.

60. **L5, §3.** **CONFIRMED.** The question's record has 18 lines and opens by reporting the commit; the Yes record is a 3-character string.

61. **The four fenced blocks.** **CONFIRMED.**
    - L10–30 equal the jq extraction of the routing record.
    - L36–40 equal lines 4–8 of the placement record.
    - L48 equals the question record's last line; L54 equals the Yes record.
    - There are eight fence lines.

### checked_msg.txt

62. The three files' paths, abbreviations and line counts; "placed untracked on the PI's word of 2026-11-29"; v0.2 untracked with v0.0 and v0.1. **CONFIRMED.**

63. Claim: "its commit is n-build's, after its referent check of v0.2, in a window on this commit (items 3 and 4)". **IMPRECISE.**
    - The referent check and v0.2's commit are item 3; item 4 is steps 4–7.
    - Fix: "…in a window on this commit (item 3)."

64. The routing raw's parts; the close lines at the sha256s sent; the entry naming e9ca222 and push #34. **CONFIRMED.**

65. The relays, and items 1, 2, 5, 6 and 8 as summarized. **CONFIRMED.**

66. The home-folder count of 0. **NOT CHECKABLE.**

67. "ran nothing on a model". **CONFIRMED** (item 35).

68. "item 10 ("[push]", where the seat's block has "[yours]")". **CONFIRMED.**

69. "pushes it after the verify and the screen". **NOT CHECKABLE** (future).

70. ASCII only, with the co-author line last. **CONFIRMED** (`LC_ALL=C grep '[^ -~]'` finds 0 lines).

### Placement (checked_RESULTS_draft.md)

71. The draft is HEAD's RESULTS.md plus the four insertions. **CONFIRMED.**
    - HEAD L1–23, then the entry, then HEAD L24–163, then the three close lines, then HEAD L164 to the end, is cmp-equal to the draft.
    - 44,118 + 207 = 44,325 lines. The working-tree RESULTS.md has no diff to HEAD.

72. Line widths. **CONFIRMED.**
    - The entry and the coordinating session's close line have 0 lines over 118 characters (counted with `LC_ALL=en_US.UTF-8 grep`).
    - n-build's and the dpo session's close lines have one each, their link lines.

73. The entry ends with a blank line ("\n\n"), and each close line ends ".\n". **CONFIRMED.**

## Observations

1. **n-build's referent check of v0.2 arrived after the drafts froze.** Its report: "clear, no STOP. Every §9 referent is equal. There are four dated notes (minor residues), and note 3 needs the seat's word before G-ANL-s (step 6)."
   - The coordinating session replied that its entry stays conditional, that n-build's v0.2 entry is the record of the check, and that it will pass note 3 to the PI for the seat.
   - As drafted, the entry's steps-4–7 sentence does not say that step 6 waits on note 3. Its list of observations passed to the seat does not carry note 3.
   - A clause would record it, if wanted.

2. **Item 10's screen-finding clause.** "A screen finding beyond those read and named to the PI holds the push" follows HEAD R:278's form ("A finding beyond `36da08b`'s two…"). No finding has been read and named for these commits, so here it means any screen finding.

3. **Section M's citation of §4 items 1 and 2.** It cites them for "A, B and D … inert, the form note standing". But §4 item 2 calls D "clean; the bracketed form in every script". The words "inert" for D and "the form note stands" come from §0 and routing item 5. The dpo session's close line keeps the distinction.

4. **Item 8's "as the seat's raw §6 declares them".** §6 declares the commands "the kind of §4 item 1", which is the inert class; the "[inert]" ruling is item 8's. This reads correctly as is.

5. **n-build's L24–27 figure.** It cites "the seat's answer, §0" for "≈ 1.3–1.5 h", but §0 has "≈ 1.25–1.53 h"; the 1.3–1.5 rounding is from v0.2 L7 and routing item 2. It is not a quotation. n-build's v0.2 check recomputes 1.24–1.52 h and calls the difference immaterial.

6. **The dpo session's width statement.** Its message says "the two link lines, the widest 138". Only the note's link line is over 118 characters; the seat's raw's link line is 116. The entry is right.

7. **The relay bullet's compression.** "section S, with item 8 and item 9's close line first" is compressed. The relay's own head reads "section S (items 1–4) is yours, with item 8 and item 9's close line…".

8. **Later messages not in the entry.** The coordinating session sent three later messages: two acknowledgements of the close lines, and its reply on v0.2's check with the window plan. One more went to n-build after this check began. None is a relay of the routing.

9. **For the held "commands of this sitting".** The coordinating session copied the close lines by path from n-build's scratch folder and from the shared notes folder. Its routing extraction ran `jq` over the whole transcript with no `grep -F` prefilter; one output of about 1.3 MB was persisted. Neither is a claim of these texts.

## My departures

1. **Transcript reads: 46 calls,** each `/usr/bin/grep -F` followed by `jq`.
   - Most printed record types, lengths, booleans and `cmp` results.
   - Others printed masked texts the findings needed:
     - the PI's and the sessions' messages;
     - the dpo session's placement turn report and two list_events results;
     - the coordinating session's check, extraction, build, copy, relay and push calls with their results;
     - three later message texts;
     - n-build's v0.2 report, with lines holding a marker word dropped and the folder name masked;
     - the push-check lines.
   - Also printed: 260-character previews of seven records (one was the head of an earlier brief), one 50-character preview field, and the first 10 characters of the recipient ids in two listings.
   - One output carried two session UUIDs that my mask missed. Outputs also carried marker words inside session names. None of these appears here, and none was in any argv.
2. **`git show <rev>:RESULTS.md`** (HEAD, `e9ca222`, `705fa7f`; one named file outside `data/`), piped to `sed -n`, `grep` or `wc -l`: 11 calls.
3. **`git diff` naming RESULTS.md only:** 2 calls. `--name-only HEAD` printed nothing; `--unified=0 705fa7f e9ca222`, filtered to hunk headers, printed 2 lines.
4. **`git log`:** `--all --format=%h -- <path>` over five named files (printed counts of 0), and `--format='%h %P' -n 1 e9ca222`.
5. **`git status --porcelain -- results/raw`:** once. **`git rev-parse`:** 2 calls (permitted by item 1).
6. **Counting:** `wc -l`, `wc -c` and `wc -m` on named files outside `data/` (the four files, extractions, the checked texts and kit files, link lines), in about 10 calls; plus `grep -c` counts.
7. **Reads and searches over named files:** `grep`, `sed -n`, `cat`, `tail`, `od`, `diff`, `cmp`, `cut` and `tr` over the seat's raw, v0.2, the block, raw (J), the 2026-11-29 routing raw, `stage.sh`, push #34's and the screen's records, and the files in `<own>`. Only the screen record's verdict lines were printed (every class had 0 matches).
8. **`jq` outside the transcript, once:** `jq 'length'` on the screen's `gl.json` printed 0. This departs from my brief.
9. **`awk` once, by slip,** with no program inside a measuring command (stderr to /dev/null). It printed nothing. This departs from my brief.
10. **Redirects to /dev/null:** one `> /dev/null` and two `2>/dev/null`. No file was written.
11. **One abbreviation by `sed -E` instead of `cut`:** raw (J)'s sha256, which no checked text abbreviates.
12. **Read tool:** the six checked texts; the seat's raw whole (its §6 folder name is not quoted here); v0.2 L1–40 and L127–165.
13. **Name-only `ls`** of four `<own>` folders; `[ -e ]` and `basename` on four link targets.

What I did not do:
- I ran no git command over the tree, and none over a range without a named file.
- I made no git write and used no network.
- I ran no Python.
- I touched nothing under `data/`, in other sessions' folders, in the notes folder or in the memory folder, and did not open the Q-F3 campaign's raw.
- No marker word and no plain folder name went into any argv.

## Tallies

73 items: 64 CONFIRMED, 5 IMPRECISE, 0 FAIL, 4 NOT CHECKABLE; 9 observations.
