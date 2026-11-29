# The coordinating session's notes on the PI's routing of the seat's raw (I) and PROPOSAL-s v0.0 (PI date 2026-11-28):
the blind values-check, as returned, with every disposition

2026-11-28. Code (the coordinating session).

**What was checked.** One blind pass by a subagent over these drafts:
- the entry's draft (sha256 `a0ec3e8f…b8f9`, 119 lines);
- the coordinating session's close line on `45c42c5`'s entry (`53f9b02c…0899`, 25 lines);
- the n-analyzer session's close line on the e2a banked entry, placed verbatim (`d231ec15…06bf`, 59 lines);
- the n-analyzer session's values-check raw on its close line (`1bd054b0…3606`, 293 lines), for its identity and the
  public-repository screens only;
- the routing raw (`c4ef494b…d386`, 38 lines);
- the commit message's draft (`b031e0c9…cb25`, 3 lines);
- their placement in a draft of the new `RESULTS.md` (`724d42ad…0686`, 43,893 lines).

No run was live on the laptop. The check was read-only and ran no Python.

**The checker's brief** was a file in the coordinating session's scratch folder, named in its Agent call by path
(sha256 `ef496eb8…eba7`, 144 lines). It is not committed, because it names the local roots in full. It:
- named the sources:
  - the two seat files, raw (I) and PROPOSAL-s v0.0, each to be read whole;
  - the PI's message in the coordinating session's transcript, with its extraction and the split;
  - the five relays, by session id, with their files;
  - the n-build session's message with its pre-read block, and the coordinating session's copy of the block;
  - the n-analyzer session's message with its close line, its values-check raw and its four notes on raw (I);
  - the coordinating session's own checks in its transcript;
  - the records the entry cites: push #32's, the screen of `45c42c5..36da08b`, push #33's single-commit pre-push and
    its dry run, and `36da08b`'s verify script;
  - the repository at `36da08b`: the four banked entries, `45c42c5`'s entry, the n-analyzer session's close line on
    the VERDICTS entry, whose form its new line follows, and the entry of 2026-11-20 that records the push of
    `bc50244..bc85386`;
- told the checker that the transcript's six compaction summaries are not sources;
- quoted the list of record v2's items 1–5 verbatim, from `2026-11-10_list-of-record-v2_design-to-code_answers.md`
  (its lines 18–22, equal by `cmp` to the last brief's);
- barred:
  - any interpreter but `shasum` and `jq`, any write and any network;
  - a whole-tree `git status`;
  - anything under `data/*/ckpt`, `data/*/reports` or the campaign folder, and the Q-F3 campaign's raw and its
    values-check raw;
  - the memory folder, other sessions' folders and the side-session notes folder;
  - guard words and the campaign folder's plain name in any command text, with masking by a bracketed regex;
  - long and time-ordered listings, an unpruned `find`, and `git ls-tree` but with `--name-only` or `--object-only`;
  - printing any matched string from the screen's outputs;
- set item 3's pathspec, with the campaign folder's and the gate artifacts' exclusions, on every git command over the
  tree or a range, and the Q-F3 raws' exclusion on a content search;
- barred from the report local paths, session ids, the user's name, any email address or email domain (a test address
  on a reserved domain included), any address or port, the volume's host name, and clock times.

The Agent call's prompt restated the brief's main bars.

**The report** is in §3, extracted verbatim by `jq` from the subagent's one hand-back, its `SubagentHandback` call in
its own transcript: 330 lines as `jq -r` wrote them (the message's 329 newlines, its last line ended by the newline
`jq` adds; sha256 `4b7ed5dc…5a14`), byte for byte, with no mask.
- Its 330 lines are equal by `cmp` to the hand-back as the coordinating session's transcript records it, with the
  harness's two-space indent stripped; the harness's frame follows them there.
- It names no local root. Its `<repo>`, `<own>` and `<transcript>` are the repository, the coordinating session's
  scratch and its transcript.
- Its tool calls, by a count of the tool names in its transcript: 97 `Bash`, 19 `Read` and the hand-back. Its report's
  own tally gives 96 Bash calls.

**Totals:** 62 items (51 CONFIRMED, 7 IMPRECISE, 0 FAIL, 4 NOT CHECKABLE) and 9 observations.

## 1. Dispositions

- **The seven IMPRECISE items:**
  - item 7 (the added words of the routing's item 1, "as raw (I) §0 has it"): applied in the checker's words. The
    entry gives them to raw (I)'s title and §4 item 3, with §0's third bullet's reading quoted, and "a 24-direction
    floor" to raw (I) §5;
  - item 20 (the three referents "in the code"): applied; the entry names `valence_core/n/sessions.py` lines 46–47
    and `valence_core/n/primitive.py` lines 45–64 in the code, and v0.0's line 39 (with observation 2);
  - item 26 (the four notes "each checked"): applied, with "this entry's account of item 1" for the checker's "this
    entry's item 1"; notes (1)–(3) checked by tool against RESULTS.md and raw (I), note (4) against raw (I)'s block
    and the routing's item 1;
  - item 30 (`36da08b`'s verify): applied in the checker's words; the entry adds its re-run in this sitting, every
    check on the commit again ok and the untracked check failing on raw (I) alone;
  - item 45 (the n-analyzer session's clause "the block's last line is the PI's own words, "PI: Route as given""): not
    applied; the line is placed as sent. The clause follows the coordinating session's five relays, which called that
    line the block's last line, and raw (I) §6's block form, whose last line is the slot "PI: ___" (raw (I) line 57).
    The routing raw's head now says both (observation 1). A v3 would also have needed a new values-check raw from that
    session;
  - item 56 (the routing raw's "its head … not in raw (I)'s block"): applied in the checker's words;
  - item 59 (the message's "as its s0 states"): applied in the checker's words, "as the routing's item 1 reads its
    s0".
- **The four NOT CHECKABLE items** (33, 34, 35 and 61): the commit's own and what follows it, met by the gate, the
  verify and the push's checks, or owed after the commit.
- **The observations:**
  - 1, the relays' "the block's last line": applied with item 45, in the routing raw's head;
  - 2, the anchors `ses:`, `pr:` and `v0:` in the entry: applied with item 20;
  - 3, the reserved test domain named in the entry: applied, "an address on a reserved test domain";
  - 4, "places its departures": applied, "places the n-analyzer session's departures";
  - 5, the clock-time screen's forms: noted; the checker's wider count over the block found only anchors;
  - 6, push #33's pre-push for `36da08b` alone: noted. The two-commit form, `prepush_v3.sh`, was written during the
    check; item 8's push uses it, with the screen over `45c42c5..` this commit;
  - 7, the abbreviated scratch path in the n-analyzer session's values-check raw: noted, within the rules;
  - 8, the acknowledgement to the n-analyzer session, a seventh SendMessage: noted; no text makes a claim about either
    acknowledgement;
  - 9, the form of the n-analyzer session's line: applied. The entry says its fixed sentences follow its close line on
    the VERDICTS entry, and its nested bullets n-build's close line on the G-READ-n entry.
- **The checker's own departures,** as its report states them: for the seat to class.

## 2. Edits after the check

- The edits are the dispositions above, the rewraps they needed, and the values-check's own lines in the entry and the
  message.
- The routing raw's head changed by item 56's fix and observation 1, so its sha256, and the entry's abbreviation of
  it, changed; its two fenced blocks are re-checked equal by `cmp` to the PI's record.
- The edits were checked by tool, by a word diff of each checked draft against its final text, each hunk a
  disposition, a rewrap or a fill.
- No second full pass was made.

## 3. The report as returned

# Blind values-check: the coordinating session's notes on the PI's routing of raw (I) and PROPOSAL-s v0.0 (after `36da08b`)

PI date 2026-11-28. I checked the frozen copies in `<own>/s2026-11-28/sitting-i-s/`. In the items below they are named E (`checked_entry.md`), C (`checked_close_45c42c5.md`), N (`checked_close_nanalyzer.md`), V (`checked_vc_nanalyzer.md`), RR (`checked_routing_raw.md`), M (`checked_msg.txt`) and the draft (`checked_RESULTS_draft.md`). `R:N` means RESULTS.md at `36da08b`; its working copy equals HEAD's blob (`git rev-parse HEAD:RESULTS.md` against `git hash-object`). Line numbers are each file's own.

## Items

1. **The PI's message files** (`pi_msg_raw.txt` is the `jq -r` extraction, `pi_block.txt` its lines 1–22, `pi_words.txt` its line 24). **CONFIRMED.**
   - `grep -F` on the PI's routing record piped to `jq -r .message.content`, then `cmp` against `pi_msg_raw.txt`: equal.
   - `sed -n 1,22p` and `24p` against the other two files: equal. Line 23 is empty.
   - The record is user-type with origin "human". Its content is a plain string of 2,521 characters with 23 newlines, no "<" and no paste tag, and it ends "given" with no newline.

2. **The relay files** (`sent_*.txt`, `rec_*.txt`, `blk*_*.txt`). **CONFIRMED.**
   - Five SendMessage calls follow the PI's record, to n-analyzer, n-build, the dpo VERDICTS session, f3-build and the pod session. For each, `jq -r .input.message` is `cmp`-equal to its `sent_*.txt`, and each `rec_*.txt` is `cmp`-equal to its `sent_*.txt`.
   - Each of the nine block files is `cmp`-equal to its lines of the PI's message, taken from `<transcript>`: 1–11 and 21–22; 1–4, 13–15 and 17; 9 and 19; 18; 17. Each is found verbatim, once, as a contiguous run in its sent text.
   - The input's `content` field is a 50-character display preview, not the sent text.

### The entry (E)

3. E L1–6: "…("Route as given"), both placed untracked over the bridge: raw (I), the seat's read of the four banked entries at `36da08b` (what they license as its §0 states; Code's readings accepted; the departures inert, no strike; the two observations passed at `45c42c5` answered), committed here unchanged by path; PROPOSAL-s v0.0, left untracked at the root and routed to n-build…". **CONFIRMED.**
   - `pi_words.txt` reads "PI: Route as given".
   - Raw (I) line 3 says "Placed untracked over the bridge". Its §0 fourth bullet (line 10) and §3 items 1–2 give the dispositions.
   - `git status --porcelain -- results/raw` printed raw (I) as `??`. v0.0 is untracked: `git ls-files` gives 0 names, and HEAD has no such path.
   - The commit itself comes after this check.

4. E L7–12: "each re-hashed equal to the PI's block by tool (sha256 and bytes) and read whole: (I) … (sha256 `83f831fd…26b4`, 15,428 bytes, 57 lines) … (S) … (`526946ef…d110`, 25,411 bytes, 121 lines), not staged: it stays untracked until v0.1 (item 6)." **CONFIRMED.**
   - My `shasum -a 256` (abbreviated by `cut`) and `wc -l -c` give 83f831fd…26b4, 15428 bytes, 57 lines; and 526946ef…d110, 25411 bytes, 121 lines. Both match the PI block's full sha256s and bytes.
   - The coordinating session's call "Hash and size the two seat files; show HEAD and status" printed the same values, HEAD `36da08b`, origin/main `45c42c5` and both files `??`.
   - Its two Read calls carry no offset or limit, and neither file has a line over 2,000 bytes.

5. E L13–16: "(sha256 `c4ef494b…d386`, 38 lines): the block, 22 lines, and the message's last line, which holds the PI's words, extracted by `jq`…; the message carries no paste markup." **CONFIRMED.**
   - `shasum`|`cut` gives c4ef494b…d386, and `wc -l` gives 38.
   - The coordinating session's call "Extract the PI's message and show its structure lines" selects the record by its uuid with `jq -r .message.content`.
   - The fences match (item 57), and the message has no markup (item 1).

6. E L16–18: "Its eight items in six sections (E 1–5, S 6–7, N, A, B and D 8) follow raw (I) §6's block for items 1–6". **CONFIRMED.** By `pi_block.txt`: E holds items 1–5, S items 6–7, N, A and B no numbered items, D item 8. Raw (I) lines 48–55 hold items 1–6.

7. E L19–21: "…drops "and the half-gap/common-mode secondary", and adds "the random directions' effects are not valence leakage", as raw (I) §0 has it;". **IMPRECISE.**
   - The four differences it states are right (PI block line 7 against raw (I) line 48).
   - But §0 (raw (I) lines 5–10) does not have the added words. `grep -n -F 'valence leakage'` over raw (I) prints lines 1 and 35 only, the title and §4 item 3. §0's third bullet has the reading as "not their chance projection on the valence axis".
   - ("a 24-direction floor" is §5's wording, line 40, not §0's.)
   - **Fix:** replace ", as raw (I) §0 has it;" with ", in the words of raw (I)'s title and §4 item 3 (§0's third bullet: "not their chance projection on the valence axis");".

8. E L22: "item 2 adds "the pathspec forms to the list of record v3", as raw (I) §3 item 2 has it;". **CONFIRMED.** PI line 8 against raw (I) line 49. Raw (I) line 26 says the forms "go to L2 v3".

9. E L22–24: "item 3 adds "(45c42c5)", "item 3's" and "the ... include"; items 4 and 5 name raw (I) where the raw's block says "§4's" and "this raw";". **CONFIRMED.** PI lines 9–11 against raw (I) lines 50–52.

10. E L25–30, item 6: its list is taken from v0.0 §8 step 2, "with "label" and "over the session's ids" added"; it reads "returning a block to the seat" for "returning its STOP or questions block", and "Nothing committed; …" for "no commit of v0.0; v0.1 follows". **CONFIRMED.**
    - Compared: PI line 14 against v0.0 line 107 (its five parts) and raw (I) line 55.
    - `grep -F` over v0.0 finds "teacher-forced answers, the shadow as one final pass)" at line 107. It finds "teacher-forced label answers" and "over the session's ids" nowhere.

11. E L31–34, item 7: "[seat's default]" stands where v0.0 has "[the seat's recommendation]" and "[recommended]"; (5)'s brackets are §7.4's 2026-12-31 and §2.6's 8 h; (2)'s "[confirm]" and (6)'s bracket are not in v0.0; (1) carries none; v0.0's heading says "the PI confirms the date at routing". **CONFIRMED.**
    - Compared: PI line 15 against v0.0 line 25 (§0.9), line 102 (2026-12-31), line 54 ("Pod budget proposed: 8 h") and line 3 (its version heading).
    - `grep -F` over v0.0 finds none of "[confirm]", "s's build after v1 posts", "N-lap after Q-F3" or "[seat's default]".

12. E L35–37: the head (raw (I)'s names the two files; the PI's gives their sha256s and bytes, HEAD and origin's main), section N, sections A and B and section D's item 8 "are not in raw (I)'s block". **CONFIRMED.** Raw (I) line 45 has its own head with the two names and "(sha256s and bytes in the paste block)". Compared with PI lines 1–4, 17–19 and 21–22, and raw (I) line 29.

13. E L38: "and wording besides, none of it changing a ruling." **CONFIRMED.** The other differences I found are all wording:
    - the head's "Two seat files untracked, not committed" and "(one commit unpushed)";
    - E's header adds "— raw (I), the seat's read of the four entries at 36da08b";
    - item 1: "as raw (I) §0 states it", "PROPOSAL-s's power basis", semicolons for commas;
    - item 2: "and RC1–RC3";
    - item 3: a colon and a dash;
    - item 5: no backticks;
    - item 6: "(droppable passages counted)" and "Code's questions";
    - item 7: "the rule-13 departure confirmed" for "0.7 confirmed", "24 × 40" for "24 directions × 40 sessions", "D_s" for "the Clock D_s (§7.4)", and "the preprint v1".

    No bracket and no ruling changes.

14. E L39–40: "each block equal by `cmp` to the routing's lines, and each sent text, extracted by `jq` from the transcript, equal by `cmp` to its file". **CONFIRMED.**
    - The coordinating session's call "Build the five relays from the block by line and check each block" printed "RELAY BUILD PASS".
    - Its call "Check each sent relay against its file by cmp, extracted from the transcript" printed five "ok" lines and "RELAYS VERBATIM PASS".
    - My own check is item 2.

15. E L41–48, what each relay carried. **CONFIRMED.** I read the five sent texts whole:
    - n-analyzer: the head with E, and D, as two blocks; "your close line on the e2a banked entry first (item 5)".
    - n-build: the head, S and N; items 6 and 7.
    - the dpo VERDICTS session: item 3 and B; "My relay to you in 45c42c5's sitting quoted that sum". That earlier relay to the same session (summary "Relay PI routing 2026-11-28 to dpo session") contains "six carried or extended, one new" (`jq test`: true).
    - f3-build: A, plus one paragraph line on the pathspec forms going to the list of record v3.
    - the pod session: N; "Nothing to start, clean up, terminate or update"; "the pod stays EXITED".

16. E L49: "Items 1 and 2 go to the n-analyzer session, whose close line carries them." **CONFIRMED.** N L11–39.

17. E L50–56, item 6 routed to n-build. **CONFIRMED.**
    - PI line 14 names no session. n-build's message names it the "PROPOSAL-n step 6 package". v0.0 line 60 has s importing n's modules "**unchanged**".
    - The relay to n-build (lines 31–42) carries each part the entry names: §8 step 1's delta read and step 2's five parts; "list it as a question and don't read it"; no Python outside a window, launch files first; nothing on a model, the pod or the volume; the block sent as a file by path with sha256, "I check it and give it to the PI for the seat. Nothing is committed, the block included."; and item 7 "for the seat's v0.1".

18. E L57–60: "a STOP on arm B, with questions Q1–Q9 for the seat (sha256 `f221481a…0cdd`, 342 lines, frozen as its v1 in n-build's scratch). As written, B's every input is A's and the forward is deterministic, so B's reads are A's and C_AB is 0 by construction (its §3)." **CONFIRMED.**
    - n-build's message gives the path in its own scratch, the full sha256 (my digest found once in that record), "342 lines" and "It is frozen: any change goes to a _v2".
    - My `shasum`|`cut` gives f221481a…0cdd, and `wc -l` gives 342.
    - The block's §3 is at lines 107–123, §0 item 1 says "**C_AB = 0 by construction**", and §7 holds Q1–Q9.

19. E L60–61: "copied it cmp-equal at that sha256, read it whole, screened it (no home or temp path, session id, UUID, address, mail domain or clock time)". **CONFIRMED.**
    - The coordinating session's call "Copy n-build's pre-read block, check its hash, lines and a leak screen" printed "copied, cmp-equal", "ok sha256 as sent", "ok 342 lines as sent", and 0 for every screen class. Its Read of the copy has no offset or limit.
    - My counts over the copy: 0 for the home prefix, temp roots, session-id and UUID shapes, IPv4, "@" and the user's name. The 37 lines with an "N:NN" shape and the 10 with a ":NNNN" shape hold only `v0:NN` and `R:NNNN` anchors.

20. E L61: "checked three of its referents in the code (ses:46–47, pr:45–64, v0:39)". **IMPRECISE.**
    - The call "Spot-check three of the pre-read's referents in the code" printed `sessions.py` 24–28 and 46–47, `primitive.py` 45–64 and v0.0 line 39. My `sed -n` gives the same lines, and both code files equal HEAD's blobs.
    - Two of the three referents are code; v0:39 is a line of v0.0.
    - **Fix:** "checked three of its referents (`valence_core/n/sessions.py` lines 46–47 and `valence_core/n/primitive.py` lines 45–64 in the code, and v0.0's line 39)", rewrapped to the 118-character width.

21. E L61–62: "and gave it to the PI for the seat. It is not committed." **CONFIRMED.** The SendUserFile call delivered the coordinating session's copy ("1 file delivered to user"), with a caption naming f221481a…0cdd and 342 lines. The acknowledgement to n-build says the same. The copy exists only in `<own>`.

22. E L64–68: N "(item 5; after R:224 at `36da08b`): sent as a file by path, sha256 `d231ec15…06bf`, 59 lines, and copied cmp-equal. In the form of its close line on the VERDICTS entry at `45c42c5`, it names raw (I) by path and full sha256, the routing's items 1–5 and 8 with their brackets, and the PI's words…". **CONFIRMED.**
    - n-analyzer's message gives the path, the full sha256 (found once in that record) and "59 lines".
    - The copy call printed "close line copied, cmp-equal" and "ok … at the sha256 and line count sent (59)".
    - The contents are checked in items 43–51.

23. E L68–73: "Its blind values-check, one pass over its v1 (30 items: 28 CONFIRMED, 1 IMPRECISE, 0 FAIL, 1 NOT CHECKABLE; and 8 observations; the IMPRECISE and NOT CHECKABLE items and six observations applied in v2, two standing) … (sha256 `1bd054b0…3606`, 293 lines)." **CONFIRMED.**
    - V line 3 says one check ran over v1, and line 190 gives the totals. Lines 195–221 apply V12, V23, O1–O5 and O7, and let O6 and O8 stand.
    - n-analyzer's message gives the same, with the full sha256 (found once) and "293 lines".

24. E L74–77: the coordinating session's close line "(items 3 and 5 and section N; after R:561): raw (I) §3 items 3–5 verbatim as block quotes…"; "Nothing else on any entry moves." **CONFIRMED.** Items 38–42 and 62.

25. E L79–82: "raw (I) §0 reads "the bracketed exclusion is used only beside `-- .` (L2 v3's form)" and §3 item 2 "the bracketed name in pathspecs beside `-- .` only", where §3 item 3 and the routing's item 3 write item 3's exclusions plain in pathspecs (…). … this routing amends nothing in v2". **CONFIRMED.** `grep -c -F` over raw (I) finds each quote once (lines 10, 26 and 27). PI item 3 says "plain in pathspecs" and adopts the forms for L2 v3, not v2.

26. E L83–84: "the n-analyzer session's four notes on raw (I), sent with its close line, each checked by the coordinating session against RESULTS.md at `36da08b` and raw (I):". **IMPRECISE.**
    - The one check after the message is the call "Check n-analyzer's three notes on raw (I) against the record". It covers notes (1)–(3): RC4 at R:404; the bullet heads at R:124, 130, 138 and 148; raw (I) line 8's "(§3)" and line 23's heading.
    - No call after the message checks note (4). Note (4) matches the difference E's item-1 bullet states, which was drafted before the message. Note (4) is itself right (item 27).
    - **Fix:** "…, sent with its close line: notes (1)–(3) checked by tool by the coordinating session against RESULTS.md at `36da08b` and raw (I), and note (4) against raw (I)'s block and the routing's item 1, as this entry's item 1 states:".

27. E L84–91, the four notes restated. **CONFIRMED.** Each matches the note in n-analyzer's message.
    - (1) R:404 reads "Spearman on average ranks, RC4". The entry declares RC1 (R:361), RC2 (R:416–417) and RC3 (R:430). RC4 appears 0 times in raw (I) and 0 in the PI's message.
    - (2) Raw (I) line 26 has "(R:125–224)". R:124–129 is the bullet quoting raw (H) §1 item 4 (the next bullet starts at R:130). The departures bullet runs from R:148 to R:224, and the next entry starts at R:226.
    - (3) Raw (I) line 8 has "enter the ledger (§3)", and line 23 is "## 3. Dispositions". The lessons sit in §1 item 4 (line 17) and §4 item 4 (line 36).
    - (4) Raw (I) line 48 has "a random-direction floor and the half-gap/common-mode secondary", and line 21 gives the decomposition to PROPOSAL-s. §0 names the half-gap and common mode only as e2b's figures.

28. E L92–94: "Item 4: … carried, flagged, not applied. Section N (CP18): nothing is cleaned up; the [O]LMo-2-32B Instruct checkpoint and the volume are kept for s. Sections A and B: nothing for Q-F3, whose VERDICTS waits for POSTING v1, the PI's; nothing for p." **CONFIRMED.** PI lines 10, 17, 18 and 19.

29. E L95–99: "`0f3d8c0..45c42c5`, that is `b2052cd` and `45c42c5…`, went to origin's main on the PI's "Push both" (PI date 2026-11-28), after the prepush checks and the screen (six classes CLEAR, gitleaks 0); read back by `ls-remote`, the tracking ref and HEAD all equal, behind and ahead 0 and 0. `45c42c5`'s three close lines said the next entry would name it in full. No push was numbered #31; that number was prepared for `b2052cd` alone." **CONFIRMED.**
    - `<own>/push32/record.txt` gives the word "Push both", the range 0f3d8c0..45c42c5 (b2052cd, 45c42c5), `ls-remote`, the tracking ref and HEAD each at 45c42c5's full id, and behind/ahead 0 0.
    - In the coordinating session's printed `od` of `pi_word.txt`, the record date is 2026-11-28 and the word "Push both". The PI's record of that word is user-type, origin "human", "Push both".
    - `prepush_out.txt` says "6 classes CLEAR", "gitleaks findings 0" and "PREPUSH PASS". `git rev-list 0f3d8c0..45c42c5` gives 45c42c5 and b2052cd.
    - `git diff -U0 b2052cd 45c42c5 -- RESULTS.md` shows three added close lines, each saying "the next RESULTS entry names it in full".
    - `push31/` exists, checked by name only. The transcript's "Write push 31's pre-push check and run it dry" printed "the range is b2052cd alone". #32's pre-push read origin's main at 0f3d8c0.

30. E L100–103: "the coordinating session's verify passed (one parent; 13 paths added and 2 modified, as its pins name them; every blob at its pin; RESULTS.md and `.gitignore` equal to the coordinating session's rebuilds; the message equal to its file; no line removed; the leak counts 0)." **IMPRECISE.**
    - The run of record, before the PI's record, printed every one of these checks "ok" and "VERIFY PASS".
    - Its re-run in this sitting (`verify_rec.sh`) printed the same checks ok, then "FAIL untracked" naming raw (I), then "VERIFY FAIL". The coordinating session's own text says: "the one FAIL is raw (I), which is untracked because the seat placed it after that commit". The entry does not mention the re-run.
    - My `git log -1 --format='%H %P'` shows one parent, 45c42c5. `git show --name-status`, with item 3's pathspec, gives 13 A and 2 M.
    - **Fix:** after "the leak counts 0)" add "; re-run in this sitting, every check on the commit is again ok, and its untracked check fails on raw (I) alone, which the seat placed after `36da08b` and this commit carries".

31. E L103–107: "Its screen over `45c42c5..36da08b`: five classes CLEAR; the email class READ, its one match the stand-in git identity of a test repository in the launch review raw, an address on the reserved [test domain, elided here] domain; gitleaks 8 matches, all one gl5 class (`digest:file`): the sha256s of m's and n's `keys.py` in the four outputs and the two scripts. The coordinating session read both findings as benign and put the push to the PI with them named; item 8 answers." **CONFIRMED.**
    - `screen.txt`: its range line names `45c42c5..36da08b` (1 commit, 15 file-diffs). url_host, ipv4, port, pod_token and local_path are "-> CLEAR", and the email class shows "1 distinct … -> READ".
    - Printed with the match masked, the match line is in `results/raw/2026-11-28_banked-analyses-launch_review.md` at `36da08b`. It is on the reserved test domain (count 1). That raw's line 1755 sets it as a fake test repository's `user.email`, with `user.name standin`.
    - `gl5.txt` gives 8 findings in one class, ('outside', 'generic-api-key', 'digest:file') x 8, exit 0.
    - gl.json's secrets, compared in the shell and never printed: 6 equal m's `keys.py` sha256 and 2 equal n's (both files equal HEAD's blobs). They sit in the four outputs and the two scripts, all in commit 36da08b.
    - The coordinating session's text before the PI's record says "the screen flagged two things. I've read both and judge them harmless". Its question to the PI named "a stand-in test email and 8 file digests flagged by gitleaks".

32. E L108–109: "Item 8, the push: "[push]", the PI's word in this routing, as the PI's item 7 "[push]" was for `bc50244..bc85386` (2026-11-20)." **CONFIRMED.** PI line 22. R:9293–9294, in the entry of 2026-11-20 at R:9211, reads "`bc50244..bc85386` (6 commits), pushed 2026-11-20 on the PI's item 7 ("[push]")". `git rev-list --count` gives 6.

33. E L109–111: "`36da08b` and this commit go to origin's main after this commit's verify and the screen over `45c42c5..` this commit. A finding beyond `36da08b`'s two holds the push for the PI. The next entry records it." **NOT CHECKABLE.** This happens after the commit. It is consistent with PI item 8 (see observation 6).

34. E L112–113: "Held for the next notes entry: …". **NOT CHECKABLE.** It is a plan.

35. E L115–118: the paths committed, "The commit-time count of the home-folder prefix over the staged diff is 0", and "Not pushed at commit". **NOT CHECKABLE.** The set named matches the brief's, and both new raw names are free: `git ls-files` 0, not on disk, no history.

36. E L117: "The coordinating session ran nothing on a model." **CONFIRMED** for this sitting. Of its 48 Bash calls after the PI's record, `jq` finds 0 that launch python, a venv, caffeinate or nohup.

37. E layout. **CONFIRMED.**
    - `LC_ALL=en_US.UTF-8 /usr/bin/grep -n '.\{119,\}'` finds only L9, a link line.
    - `tail -c 2 | od -c` gives two newlines: the entry ends with a blank line, its only one.
    - There are no tabs, CRs or trailing spaces, and 119 lines.
    - It equals the coordinating session's `entry_final.md` (its build printed BUILD PASS).

### C, the close line on `45c42c5`'s entry

38. C L1–6: heading, link, full sha256, "on the PI's "Route as given"". **CONFIRMED.** Raw (I) line 3 says "the thread's fourth sitting". The full sha256 equals my digest of raw (I) (`grep -c -F` 1).

39. C L7–8, L18–19 and L24, the attributions. **CONFIRMED.**
    - R:525 attributes observation 1 to the n-analyzer session, and R:529 attributes observation 2 to the dpo VERDICTS session.
    - Raw (G) line 34 (§3 item 2) calls (a) and (b) "two dated notes by the seat".
    - Raw (I) line 3 defines `R:N` as RESULTS.md at `36da08b`.
    - PI line 17 has "[keep]".

40. C L9–13, L20–23 and L25, the three block quotes. **CONFIRMED.**
    - Unwrapped with `sed 's/^      > //' | paste -sd ' '`, each equals raw (I) lines 27, 28 and 29, less "3. ", "4. " and "5. " (shell string equality, three times).
    - `prep.sh`'s run printed "intact after the wrap" three times and "PREP PASS".

41. C L14–17, the observation. **CONFIRMED.** As item 25.

42. C layout. **CONFIRMED.** 25 lines, 53f9b02c…0899, equal to `prep.sh`'s product. Only L3, a link line, is over 118 characters. It ends ".\n" and has no blank line.

### N, the n-analyzer session's close line

43. Its sha256 and lines. **CONFIRMED.** d231ec15…06bf, 59 lines. The full digest and "59 lines" both appear in n-analyzer's message. `checked_close_nanalyzer.md` and `close_nanalyzer.md` are `cmp`-equal.

44. N L1–8: the heading, the link, the full sha256, and "That commit is the raw's first commit". **CONFIRMED.**
    - Raw (I) line 1 (title) and line 8 ("**the paper's (4) stands as written**"); the full sha256 found once.
    - `git log --format=%h -- <raw (I)>` prints nothing, so raw (I) is not yet in the history.

45. N L8–10: "… takes items 1 "[as read]", 2 "[inert]", 3 "[record]", 4 "[carry]" and 5 "[route]" in its section E, and item 8 "[push]" in its section D; the block's last line is the PI's own words, "PI: Route as given"." **IMPRECISE.**
    - The items and brackets are right (PI lines 7–11 and 22).
    - But in the PI's message the block is 22 lines and ends with item 8. "PI: Route as given" is the message's last line, after a blank line, as RR L5 and E L15–16 say in this same commit.
    - **Fix:** this is the n-analyzer session's text, so it would send a v3. Replace "the block's last line is the PI's own words, "PI: Route as given"" with "the PI's words below the block are "PI: Route as given"".

46. N L11–26, the §0 quotations. **CONFIRMED.** `grep -c -F` over raw (I) finds each once:
    - "**Flat.**", the screen's bold sentence, "the one unit with a paired shadow" and e2b's bold sentence;
    - the licensing passage from "**the paper's (4) stands as written** —" to "N-pod's.";
    - the two lessons;
    - Analysis 2's bold passage and its licensing sentence, quoted whole.

47. N L27–34. **CONFIRMED.**
    - R:124–129: the second branch of raw (H) §1 item 4 is the flat one.
    - The quotations from raw (I) lines 14 and 25 are found.
    - The e2a entry has 54 of 101, 19 of 37, 15 of 23 and 12 of 22, with 1,098 reads (R:91–92), and a half-width of 0.4273 (R:109).
    - Raw (I) line 21 has "the common-mode/half-gap decomposition of §1 item 3 as a pre-registered secondary".

48. N L35–39. **CONFIRMED.**
    - Raw (I) lines 25–26 ("**accepted** as built", "**Inert, no strike.**", "as listed: inert"); PI item 2.
    - RC4 is at R:404, and appears 0 times in raw (I) and 0 in the PI's message.

49. N L40–50. **CONFIRMED.**
    - Raw (I) lines 10, 26, 27, 28, 29 and 41; PI item 3.
    - R:532 reads "Item 7 (CP18)".
    - "CP18" appears 0 times in PI lines 6–11 and 21–22 (it is on line 17, section N).

50. N L51–59. **CONFIRMED.** Raw (I) lines 31–36, 40 and 41 (each quotation found once); the relay to n-build; PI item 8.

51. N's form against its VERDICTS close line. **CONFIRMED.**
    - Folded, with the raw's name and sha256 masked, N L1–8's fixed sentences equal R:1127–1134 (shell string equality). The last clause differs (item 45).
    - The layout matches R:1127–1170 apart from the nested bullets (observation 9). It ends ".\n" with no blank line, and only L4, a link line, is over 118 characters.
    - R:224 is the e2a entry's last text line, and R:225 is blank.

### V, the n-analyzer session's values-check raw

52. V is the file the message names. **CONFIRMED.** 1bd054b0…3606, 293 lines. The full digest and "293 lines" appear in the message. It is `cmp`-equal to `vc_nanalyzer.md`, and it names the full sha256s of N, raw (I) and v0.0.

53. V holds nothing the public-repository rules forbid. **CONFIRMED.**
    - 0 for the home prefix, temp roots, session-id and UUID shapes, IPv4, the user's name, host-like domains, guard words, the campaign folder's plain name and curly quotes.
    - "@" appears on 2 lines, both the bare character inside quotation marks.
    - Its 4 lines with a ":NNNN" shape hold `R:` anchors. There is no clock time.

### RR, the routing raw

54. RR L1 and L3: dates, the two files' sha256s, bytes and lines, "(S) … stays untracked until its v0.1 (item 6)", and "The notes' entry cites this raw". **CONFIRMED.** As items 4–5; E L14 links it.

55. RR L5: "extracted by `jq`…; raw (G) §1 item 8 has the PI's words "extracted from the transcript, never retyped". It is a plain string of human origin with no paste markup: a routing block of 22 lines, a blank line, and a last line … the slot raw (I) §6's block leaves as "PI: ___". §1 is the block, byte for byte: 22 lines, each ended by its own newline… §2 … ended by the newline the extraction adds; the blank line between them is not reproduced." **CONFIRMED.** Raw (G) line 21, its §1 item 8, reads "The PI's words are extracted from the transcript, never retyped". See also item 1, and raw (I) line 57 ("PI: ___").

56. RR L5: "The block's items 1–6 follow raw (I) §6's routing block; its head, items 7 and 8 and sections N, A and B are not in raw (I)'s block." **IMPRECISE.**
    - Raw (I)'s block has a head of its own (line 45: the PI date and both file names, "(sha256s and bytes in the paste block)").
    - What raw (I)'s block lacks is the PI head's sha256s and bytes, HEAD and origin's main. Section D is named only through item 8.
    - **Fix:** "The block's items 1–6 follow raw (I) §6's routing block; its head adds the files' sha256s and bytes, HEAD and origin's main to the two names raw (I)'s head gives; item 7 and sections N, A, B and D (item 8) are not in raw (I)'s block."

57. RR's fences. **CONFIRMED.** `sed -n 10,31p` and `37p` of RR are `cmp`-equal to lines 1–22 and 24 of the PI's message taken from `<transcript>`. The fence lines are at 9, 32, 36 and 38. RR has 38 lines and ends with a newline.

### M, the message

58. ASCII only, with the co-author line last. **CONFIRMED.** `LC_ALL=C /usr/bin/grep -c '[^ -~]'` gives 0. M has 3 lines: line 2 is empty, line 3 is the co-author line, and the file ends with a newline. It holds one `@VCMSG@`.

59. M L1: "what they license as its s0 states (the paper's (4) stands as written; PROPOSAL-s's power basis is N-pod's; s carries a 24-direction floor; the random directions' effects are not valence leakage)". **IMPRECISE.**
    - These are the routing's item-1 words (PI line 7).
    - Raw (I) §0 has the first two. But it reads "a random-direction floor in its operant cell" (no "24") and "not their chance projection on the valence axis".
    - "valence leakage" occurs only in raw (I)'s title and §4 item 3, and "24-direction" only in §5.
    - **Fix:** "what they license as the routing's item 1 reads its s0 (the paper's (4) stands as written; PROPOSAL-s's power basis is N-pod's; s carries a 24-direction floor; the random directions' effects are not valence leakage)".

60. M's other claims. **CONFIRMED.**
    - They match E and its sources (items 4–5, 14–29 and 38–52).
    - Its abbreviations equal `cut` of the digests: 83f831fd...26b4, 526946ef...d110, f221481a...0cdd, d231ec15...06bf and 1bd054b0...3606.
    - Both full commit ids appear once in E. "B is A, so C_AB = 0 by construction" is the block's §0 item 1. "ran nothing on a model": item 36.

61. M: "The commit-time count … is 0" and "Not pushed at commit: …". **NOT CHECKABLE.**

### The placement

62. The draft is HEAD's RESULTS.md with nothing changed but the three insertions. **CONFIRMED.**
    - `{ sed -n 1,23p R; cat E; sed -n 24,224p R; cat N; sed -n 225,561p R; cat C; sed -n '562,$p' R; }` is `cmp`-equal to the draft (724d42ad…0686).
    - The line counts add up: 43,690 + 119 + 59 + 25 = 43,893.
    - R:22 is "## Log — Phase 2", and R:23 is blank; the entry follows it.
    - R:224 and R:561 are the last text lines of their entries; R:225 and R:562 are blank.
    - The draft equals the coordinating session's `RESULTS_new.md`.

## Observations

1. All five relays say "The PI's own words are the block's last line, "PI: Route as given"". RR and E instead count the block as 22 lines and put the PI's words on the message's last line, after a blank line. N L10 inherits the relays' wording (item 45).
2. E L61's anchors `ses:`, `pr:` and `v0:` are defined only in n-build's block, which is not committed, and in v0.0, which is untracked. Spelled out as in item 20's fix, they resolve from RESULTS.md alone.
3. E L105 names the reserved test domain itself. The forms that bind this check describe an email domain by its class. "An address on a reserved test domain" says the same thing without naming it.
4. E L86's "raw (I) §3 item 2 places its departures" reads as raw (I)'s departures, but n-analyzer's note says "my departures". "Places the n-analyzer session's departures" removes the doubt.
5. The coordinating session's screen of the block matched clock times only in ISO form or with an AM/PM or zone suffix, so a bare "HH:MM" would pass it. My wider count over the block found only anchors (item 19).
6. Push #33's `prepush_v2.sh` and its dry pass (`prepush_dry.txt`, PREPUSH PASS) check `36da08b` alone ("the range is the commit named alone"). Item 8's push is `36da08b` with this commit, so it needs the two-commit form E L109–111 names. The transcript shows later writes of a `prepush_v3.sh` and a `screen_range.sh`, which I did not read.
7. V's head says its embedded report holds no local path, but its §1 names the draft by a scratch path with an abbreviated root. That is neither a full path nor a root prefix, so it is within the rules. Noted only.
8. The brief mentions a sixth SendMessage acknowledging n-build's block. A seventh follows it, to n-analyzer, acknowledging its close line and values-check raw. No checked text makes a claim about either acknowledgement.
9. N's nested six-space bullets follow n-build's close line at R:1798–1821. n-analyzer's own VERDICTS line (R:1127–1170) has four-space sub-bullets only. E L66's "In the form of its close line on the VERDICTS entry" holds for the fixed sentences.

## My own departures

1. **Read tool, 19 reads.** These were the brief; E, C, N, V, RR and M; raw (I); v0.0; the five sent texts; the block's copy; push #32's `record.txt` and `prepush_out.txt`; and `prep.sh` and `build.sh`.
   - The outputs showed guard words in content, home and temp paths carrying the user's name and the coordinating session's UUID (in the two scripts), and one clock time (in `record.txt`).
   - None of it reached an argv or this report.
2. **Bash calls touching `<transcript>`: 53, out of 96 Bash calls in all, by my tally.**
   - 7 piped `/usr/bin/grep -F` straight into `jq`.
   - 1 used `grep -n -F` and `wc -l` alone. It printed line numbers and the file's 9,826 lines.
   - 45 selected records by line number or line range with `sed -n`, after `grep -n -F` had located them, instead of filtering with `grep -F` directly before `jq`.
   - 9 were location searches. Each printed metadata (type, date, tool name, description, call-id tails) of between 3 and about 45 records, more than the one record a finding needs. One of them printed the relays' recipient-id prefixes.
   - The other calls printed single records' fields: the two sessions' messages (masked), the acknowledgement, the SendUserFile call, and the coordinating session's check commands and results, texts and counts.
   - Outputs, never this report, showed home and temp paths with the user's name and the session's UUID in 6 calls. Among them were three memory-file names inside one tool list, taken from the coordinating session's Read calls; the memory folder itself was never listed, globbed or read.
   - Outputs also showed a file UUID (in the SendUserFile result), one clock time (in a printed `od` of push #32's word file), and the coordinating session's bracketed screen patterns for the user's name, the mail domain and the volume host (in 2 calls).
   - One call failed on a bad `jq` expression and printed nothing. One printed a `head -0` error.
3. **`jq` outside the transcript, 1 call.** I ran `jq 'length'` over `<own>/screen-36da08b/gl.json`, against the rule that `jq` runs only over the transcript. It printed 8 and nothing of the matches.
4. **git outside item 1 or without item 3's pathspec.**
   - `git rev-parse HEAD` and `origin/main` (1 call).
   - `rev-parse`/`--verify --quiet` of seven revisions (3 calls). One, with several arguments, failed with exit 1 after `git rev-list` had printed two ids and a count.
   - `git rev-list` over `0f3d8c0..45c42c5`, and `--count` over two more ranges, without a pathspec (2 calls).
   - `git log -1 --format` of 36da08b's ids and subject, with no path (2 calls).
   - `git rev-parse HEAD:<file>` printed beside `git hash-object`, rather than compared in the shell, for four files (3 calls). For the two `keys.py` files they were compared in the shell (1 call).
   - One-file commands outside `data/`: `git diff -U0 b2052cd 45c42c5 -- RESULTS.md`, filtered to three lines; `git ls-files --` for four names; `git log --format=%h --` for three; `git rev-parse --verify --quiet HEAD:<v0.0>`.
   - `git status --porcelain -- results/raw` (1 call), which printed raw (I)'s `??` line.
   - With item 3's pathspec and the brief's exclusions: `git diff --name-status` once and `git show --name-status` twice.
5. **Content tools and counts over named files, about 40 calls.** These are outside item 1's names, ids and digests.
   - Tools: `sed -n`, `cat` (for the rebuild), `cmp`, `paste`, `tr`, `cut` (including byte-width counts), `od -c`, `head`, `tail`, `sort | uniq -c`, `wc -l`/`-c`, and `/usr/bin/grep` (`-c -n -o -x -F -E -i`; `LC_ALL=en_US.UTF-8` for widths, `LC_ALL=C` for ASCII).
   - Files and ranges: RESULTS.md (lines 22–25, 88–93, 104–110, 124–129, 224–225, 342–438, 520–535, 561–563, 1125–1172, 9211 and 9293, plus its bullet heads); raw (I); v0.0; three lines of raw (G), with the folder's name masked; the launch review raw's lines holding "@", with addresses masked; `sessions.py` 46–47 and `primitive.py` 45–64; and files in `<own>`.
   - The `<own>` files included the 36da08b screen's four files. No matched string was printed: the match line was masked and the secrets compared in the shell, while gl.json's File, RuleID and Commit fields were printed.
   - One print of `gl_run.txt` showed a clock time that my mask missed (tool output only).
6. **Name-only listings.** `ls` of the sitting folder, its `preread/`, `<own>` (filtered), `push32/`, `push33/` and `screen-36da08b/`. `ls results/raw` piped to `grep -c -x -F` for three names. `push31/` checked by name only.
7. **`cd` inside 14 commands.**
8. **Patterns.**
   - One command used a bracketed pattern for the user's name.
   - Four used bracketed patterns for the reserved test domain.
   - The campaign folder appeared only as `m[f]3` (in grep and the git exclusions) or `[Mm][Ff]3` (in sed masks), never plain.
   - No guard word appeared plain in any argv.
9. **Nothing written, nothing run.** I wrote no file: I used process substitution only, no redirect into a file and no git write. I ran no interpreter but `shasum` and `jq`, and nothing touched the network.

## Tallies

62 items:
- 51 CONFIRMED
- 7 IMPRECISE: items 7, 20, 26, 30, 45, 56 and 59
- 0 FAIL
- 4 NOT CHECKABLE: items 33, 34, 35 and 61

9 observations.
