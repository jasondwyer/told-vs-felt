# Values-check: the coordinating session's notes on the PI's routing of the seat's read of LOCK-s v0.1, draft 1

2026-12-10. Code (the coordinating session). The blind values-check of its notes on the PI's routing of the seat's
read of LOCK-s v0.1, draft 1, and its recount of 5a (PI date 2026-12-08; "route as given"), as returned, with every
disposition.

**What was checked.** One blind pass by a subagent, over these drafts:
- the entry's draft (sha256 `dd6b8ce0…445c`, 219 lines);
- the coordinating session's close line on `87e8bcd`'s entry (`f274e386…f70b`, 38 lines);
- n-build's close line on the lock's entry, accepted as written (`ef734432…71f3`, 67 lines), for the entry's claims
  about it;
- the routing raw (`1a11883d…6048`, 56 lines);
- the commit message's draft (`8eb0b972…fb10`, 3 lines);
- their placement in a draft of the new `RESULTS.md` on `36b3992` (`cc293640…0de9`, 47,916 lines).

No window was open on the laptop during the pass: n-build's placement of C1's raw had ended before it began, and
n-build had said it was holding, at the coordinating session's word: no git command, nothing placed, staged or
committed. The coordinating session's own calls during the pass (four `Bash` commands, which read the previous
commit's kit, the lock's screen records and the previous values-check's models, and checked this commit's kit's
syntax and its differences from the previous kit; five writes of this commit's kit; one edit of its memory notes; one
wrap-up) ran no interpreter and no git command. The pass was read-only: its tools were `Bash`, `Read` and the
hand-back; its commands hold no `tee`, git write, file operation or network call, and redirect nothing but into
`/dev/null`. It started no interpreter but `shasum` and `jq`, and two `awk` runs, each piped into a `head` that
refused its count, so that nothing printed (a slip it declares; the brief barred `awk` by name); and it wrote the
interpreter's name plain once, in a self-check's pattern (a slip it declares).

**The checker's brief** was a file in the coordinating session's scratch folder (sha256 `678201b7…3487`, 107 lines),
named by its path in the Agent call's prompt (`9ea0ac68…ef68`, 9 lines), with its main bars restated; the manifest
the prompt named lists the six drafts. The subagent read the brief whole first, then confirmed the drafts' sha256s by
`shasum -c` over the manifest, in its first command. The brief is not committed, because it names the local roots in
full. It:
- named the texts and their placement, and what the commit is to carry; and told the checker that the entry's
  values-check lines, the message's and the entry's bullet on the calls after record 36954 come after its check;
- named the sources: the seat's raw, untracked, to be read whole, and C1's raw, untracked, to be compared by `cmp`
  with the coordinating session's `c1raw_mine.md`; the repository at `36b3992` (RESULTS.md's three entries, the
  lock's commit's files, the routing raws of
  2026-12-02, the seat's raw committed at `87e8bcd` (its item 4), PROPOSAL-s v0.2 (its lines 33 and 125) and the list
  of record v2); the PI's records in the coordinating session's transcript since `87e8bcd`'s commit, with their
  extraction, and what it asked of the PI; the relay to n-build and its copies, and the messages to the pod session;
  the coordinating session's checks and messages for `87e8bcd` and push #42, LOCK-s v0.1's go, the rider window,
  n-build's report and the placement of 2026-12-08, the routing, the lock's commit window and C1's placement; the
  listing of its own tool calls from record 32572 through 36954, with its table of command texts, unmasked, to be
  printed from only as a finding needs, and masked; the draft build; and the screen records the texts cite;
- told the checker that the transcript's compaction summaries are not sources, that the persisted tool-output files
  are not to be opened, and that a record's UTC date may fall on the day before or after its PI date;
- named what to check, at least, by subject;
- quoted the list of record v2's items 1–5 verbatim, from `2026-11-10_list-of-record-v2_design-to-code_answers.md`
  (its lines 18–22);
- barred any write and any redirect into a file, any network, and any interpreter but `shasum` and `jq`, `awk` among
  them by name (with `jq` over the coordinating session's transcript after a prefilter, the named `.json` files in its
  scratch, and the screens' `gl.json` for counts and comparisons only), and an interpreter's name written plain in a
  command; a whole-tree `git status` and any content search over the tree; anything under `data/*/ckpt`,
  `data/*/reports` or the campaign folder, and the Q-F3 raws; the memory folder, other sessions' folders and
  transcripts, and the side-session notes folder; guard words in any command text, and any path holding a guard word
  as an argument; the campaign folder's plain name anywhere but in a pathspec; time-ordered and long listings, an
  unpruned `find`, and `git ls-tree` but with `--name-only` or `--object-only`; and printing a matched string from the
  screens' records;
- allowed one `stat` of C1's placed raw, for its creation time, as a departure to declare;
- set item 3's pathspec, with the campaign folder's exclusion written plain, on every git command over the tree or a
  range;
- barred from the report local paths, session ids, the user's name, any email address or email domain, any address or
  port, the volume's host name, and clock times.

**The report** is in §2, extracted verbatim by `jq` from the subagent's hand-back, its `SubagentHandback` call in its
own transcript, byte for byte, with no mask: 482 lines as `jq -r` wrote them (the message's 481 newlines, its last
line ended by the newline `jq` adds; sha256 `647c3e4d…877d`).
- It is equal by `cmp` to the hand-back as the coordinating session's transcript records it, in each of its two copies
  there (the queued message and the record that delivered it), with the harness's two-space indent stripped; the
  harness's frame surrounds it there.
- It names no local root. Its `<repo>`, `<own>` and `<transcript>` are the repository, the coordinating session's
  scratch and its transcript.
- Its tool calls, by a count of distinct tool-use ids in its transcript: 226 `Bash`, 13 `Read` and the hand-back. Its
  own count, in its departures, is 225 and 13: its 226th `Bash` call made the count and leaves itself out.
- Its hash abbreviations are the drafts' and two of its own, each checked by `cut` against its file: `f80aa663…32ec`
  and `45107d7d…f307`, the outputs of the two first report-check runs.
- The build's screen of this raw for local roots matches one string in §2: a relative path that the report quotes
  from the coordinating session's message to n-build of 2026-12-08 (`W/tmp/rider`), not a local root. The build
  excepts that string alone, once in §2 and once in this note.

**Totals:** 69 items (55 CONFIRMED, 10 IMPRECISE, 3 FAIL, 1 NOT CHECKABLE) and 8 observations.

## 1. Dispositions

- **The three FAIL items,** applied in the checker's words, each recounted by the coordinating session first:
  - item 9, the block's authorship: "The block is the PI's own wording of the seat's §7" is now "The block carries
    the figures that the seat's §7 leaves to "the paste block" (its sha256 and bytes, with 87 lines) and words §7's
    items apart"; with it, the seat's raw's bullet gives its figures as those "of the block the PI pasted", where it
    said "of the PI's block" (the coordinating session's own edit, for the same reason);
  - item 11, "worded shorter": now "worded apart (414 words to §7's 314: items 1, 2 and 6 longer, items 3, 4, 5 and
    7 shorter, item 8 the same)", the counts recounted by `wc -w` and by a split of each into its eight items, §7's
    section lines left out;
  - item 17, the routing raw's "worded shorter": now "worded apart", with observation 8.
- **The ten IMPRECISE items,** applied in the checker's words, each new figure recounted by the coordinating session
  first:
  - item 21, the pod session's two messages: the one-line reply with the modified times that each asked for;
  - item 28, the two first report-check runs: each named by its script, with its output's sha256, lines and counts;
  - item 30, what the coordinating session did not check: n-build's edits after its last blind check (L3), as its
    note to the PI of 2026-12-08 listed;
  - item 33, the lock window's kit: the commit its own call;
  - item 34, the quote check: 52 found, the short fragment not looked up, one not found as typed;
  - item 47, the writes outside the scratch: its commit of `87e8bcd` with push #42;
  - item 49, the finds and stats: two in the repository;
  - item 51, the git forms: `hash-object` in three commands, and one status whose scope took in `data/n`;
  - item 56, the transcript reads: the two report-check runs' listing of every peer message; and, by the coordinating
    session's own count from its record list, the ten listings in eight calls;
  - item 69, the message: `d38c004` among the commits the entry names in full.
- **The NOT CHECKABLE item** (43): the commit's paths, the commit-time count of the home-folder prefix, "Not pushed
  at commit", the close line's promise and what follows the commit: met by the gate, the verify, the pre-push check
  and the push question to the PI; the close line's promise is kept by the coordinating session's next notes entry,
  and item 5 goes to the pod session after this commit.
- **The observations:**
  - 1, the routing record's UTC date two days after its block's PI date: noted; the texts date the routing by its
    block, as the routing raw says, and the relay and the lock window by their own dates;
  - 2, "whole" for the relay: applied; the entry now names what the relay left out (the paste markup's two lines and
    its three empty lines), and the routing raw says the coordinating session "relayed the block and the PI's words
    to n-build, each whole";
  - 3, the form of the routings of 2026-12-02: noted; it fits, as the checker says;
  - 4, "with no interpreter": noted; in these texts the interpreter is the project's, the one the laptop rule bars
    outside a window; `awk` and `jq` are the checks' tools;
  - 5, the listing's own counters: noted; the entry relies on neither;
  - 6, the 21 calls with no mask in their text: answered, no change; the four transcript reads it names carry the
    mask in another form, one `sed -E` script whose expressions are joined by semicolons, which the listing's test
    does not see; every one of the span's 185 `Bash` calls pipes its output through a `sed -E` home-path mask, by the
    coordinating session's count after the pass;
  - 7, prepush5's other differences: applied, the close line now "one functional change";
  - 8, the block's other differences: applied, the routing raw now "its main differences are stated in the notes'
    entry".
- **Item 54, the prints, CONFIRMED on samples:** after the pass, the coordinating session screened every tool result
  of the listing's calls, by `jq` over its transcript's records 32572 through 36960, for the user's name, full
  UUIDs, clock times, email addresses and session ids, and found classes the bullet did not name: the file-send's
  result; the harness's notices of three outputs too large to show; push #42's output; six Read views of five of its
  own scripts; a residue-check pattern in four `Bash` results; a session id in part in one memory view; the child
  sessions' ids in part in seven `Bash` results; the co-author line's address; and PROPOSAL-s v0.2's definition of
  D_s. The bullet now names them, and the four notification reads, which printed none of those classes (an edit
  after the check).
- **The checker's own departures,** in its report's last section, as it states them: for the seat to class. Among
  them: its two `awk` runs, and the self-check pattern that wrote the interpreter's name and five guard words plain
  (slips it declares); 65 commands on the coordinating session's transcript and 9 on its own, each a prefiltered
  `jq` read, a line count or a fixed-string search; git forms outside item 1's literal on named revisions and files,
  and two `ls-files` with a glob pathspec, without item 3's exclusions; name-only `ls` of `data/n` twice and of
  `data/s` once; one `stat` of C1's raw, as the brief allowed; and prints past its masks: two full paths in the
  coordinating session's scratch from one `cmp`, the stray redirect's target from the listing twice, two tool-call
  ids whole and six tails, epoch seconds for eight records, clock times from both screens' run logs and PROPOSAL-s
  v0.2's definition of D_s, and the co-author line's address in a Read view. By the coordinating session's screen of
  its commands: no `tee`, git write, file operation or network call; its four network words, one other
  interpreter's name, two child-session ids and three memory-folder segments are patterns over the coordinating
  session's listing or transcript; and its 13 `Read` calls are the brief, five of the drafts' copies and the seat's
  raw, as it states.
- **Edits after the check,** each written by the file tool into the drafts the pass read, and checked by tool by the
  coordinating session alone, by a word diff of each checked copy against its final text (each split into one word per
  line, then `diff`). No second pass was made. The edits:
  - the three FAIL items, the ten IMPRECISE items and observations 2, 7 and 8, applied as above, with the seat's raw's
    bullet's "of the block the PI pasted";
  - in the entry's bullet on prints, the classes the screen after the pass found, as above;
  - written after the pass, in the entry: the account of the calls after the listing's span, its own bullet;
  - the values-check's lines in the entry and the message, and this raw;
  - the routing raw's sha256 in the entry, which that raw's edits changed (the build fills it);
  - the rewraps those edits made.

## 2. The report, as returned

Blind values-check of the coordinating session's notes on the PI's routing of 2026-12-08 (after `36b3992`)

Key: E = checked_entry.md; C87 = checked_close_87e8bcd.md; CL = checked_close_L.md; RR = checked_routing_raw.md; M = checked_msg.txt; D = checked_RESULTS_draft.md (all in `<own>/s2026-12-10/notes/`). "Seat" = `<repo>/results/raw/2026-12-08_s-lock-v0_1-draft-read-and-5a-recount_design-to-code_answers.md`. "C1 raw" = `<repo>/results/raw/2026-12-10_s-lock-v0_1-commit_valuescheck.md`. R:N = `<repo>/RESULTS.md` at HEAD `36b3992` (the working file equals HEAD's blob). "Record N" = line N of `<transcript>`. Other files named bare are in `<own>`'s dated folders.

## Items

1. **Frozen copies against `checked_manifest.txt`.** CONFIRMED: no mismatch. `shasum -a 256 -c` printed six OK.

2. **Placement (D is HEAD's RESULTS.md with three insertions).** CONFIRMED.
   - HEAD's file has 47,592 lines. Boundaries: R:22 "## Log — Phase 2"; R:23 empty; R:24 the lock's entry head; R:211 its last text line; R:212 empty; R:213 `87e8bcd`'s entry head; R:438 its last text line; R:439 empty; R:440 5a's entry.
   - `{ sed -n 1,23p R; E; sed -n 24,211p R; CL; sed -n 212,438p R; C87; sed -n '439,$p' R; } | cmp - D` printed nothing (equal). 47,592 + 219 + 67 + 38 = 47,916 lines.

3. **Widths and endings.** CONFIRMED.
   - `LC_ALL=en_US.UTF-8 /usr/bin/grep -n '.\{119,\}'` matched only E line 8 and C87 line 5, both link lines. CL had no match.
   - `od -c` of the tails: E ends with an empty line. C87 and CL end on their last text line.

4. **M's form.** CONFIRMED. M has 0 bytes outside printable ASCII and newline. Its last line (line 3) is the co-author line; its address is the vendor's no-reply address (by class).

5. **Every hash abbreviation in E and C87 (29 of them).** CONFIRMED. Each was recomputed by `shasum -a 256` with `cut -c1-8` and `cut -c61-64`:
   - 26 from their files: the seat's raw, RR, LOCK-s.md, precheck_rider.sh, precheck_out1.txt, run_order_derived.json, closecheck_rider.sh and its out, the 2026-12-08 report body (lines 1–89), reportcheck_lock_v2.sh and its out2, reportcheck_lock.sh, the place notice's lines 5–9, request_v1_copy.md, pred_RESULTS.md, pred_msg.txt, C1 raw lines 1–369 and lines 371–464, closecheck_lock.sh, rep_body.txt, reportcheck_lockwin_v2.sh and its out2, reportcheck_lockwin.sh, CL, the C1 raw, and `87e8bcd`'s values-check raw. All printed "ok".
   - `78ac2873…dbbb` and `5201beba…8b01`: against the full values that precheck_rider.sh asserts (its lines 14 and 17) and that precheck_out1.txt passes.
   - `ca02fea8…2f47`: against the full value in request_v1_copy.md (4 matches).

6. **E:1–5, the head:** "(PI date 2026-12-08; "route as given")", "`7d662bb` and `87e8bcd` pushed as #42 on the PI's "Push both"", "item 8 … reads "[yours]"". CONFIRMED.
   - The block's first line reads "PI date 2026-12-08". The PI's words are " route as given".
   - Block item 8 reads "The lock's commit and these commits [yours]."
   - Record 33184's result shows "d38c004..87e8bcd … -> main", on the PI's "Push both" (record 33014).

7. **E:6–11, the seat's raw:** "hashed by tool before the relay (sha256 in full, 87 lines, 21,496 bytes …), untracked and not ignored, with HEAD and origin's main at `87e8bcd`"; "It brings no new version of PROPOSAL-s. Its §7 is the routing block, eight items with the seat's defaults in brackets; the slot it leaves as "PI: ___" stays unfilled". CONFIRMED.
   - `shasum` gives the block's full value. `wc -l -c` gives 87 lines and 21,496 bytes.
   - It was hashed in record 34478, before the relay (record 34625).
   - Relay line 50: the bare status is 39 lines, all untracked, the seat's raw among them, so it is not ignored. Relay line 50 also has "HEAD = tracking ref = origin main (ls-remote) = 87e8bcd".
   - Seat line 71: "No new version of PROPOSAL-s." Line 69: "(the seat's defaults in brackets)". Items 1–8 are at lines 74–85. Line 87: "PI: ___".

8. **E:12–16, the routing raw's form:** "(sha256 `1a11883d…6048`, 56 lines), in the form of the routings of 2026-12-02: one message of the PI, the routing block as the PI pasted it, 38 lines inside the app's paste markup, then the PI's own words …, the message's last line". CONFIRMED.
   - RR has 56 lines.
   - The PI's routing record (34449) is the one human-origin string record. `jq -r` prints it as 44 lines: two empty lines, the markup's opening line, 38 block lines, the markup's closing line, one empty line, then " route as given" with no final newline in the string.
   - The 2026-12-02 BUILD-read routing raw has the same headings: "The routing, verbatim", "The block, as the PI pasted it:", "The PI's own words after the block:". See observation 3.

9. **E:16:** "The block is the PI's own wording of the seat's §7." FAIL. No record supports this, and the records point elsewhere:
   - Seat line 71 (§7's head) leaves the figures to a paste block: "(sha256 and bytes in the paste block)". This block carries exactly those figures.
   - The coordinating session's own relay (relay_v1.txt line 1) calls it "the seat's block as the PI pasted it".
   - The 2026-12-02 BUILD routing raw says only that its block "follows the seat's raw §6 routing block".
   - Fix: "The block carries the figures that the seat's §7 leaves to "the paste block" (its sha256 and bytes, with 87 lines) and words §7's items apart."

10. **E:16–20:** the head "names the seat's raw with its sha256 in full, 87 lines and 21,496 bytes, and says "Code commits by path; n-build and the coordinating session add their close lines. HEAD read: 87e8bcd.""; three sections S/C/D; "with the brackets left out but item 8's "[yours]""; "ends on an unsigned "PI:" line". CONFIRMED.
    - RR:12–15 read as quoted.
    - The section lines are "S — PROPOSAL-s (n-build)", "C — record hygiene (coordinating session)" and "D — push".
    - The block holds one bracket pair, item 8's. Its last line is "PI:".

11. **E:19:** "worded shorter". FAIL.
    - `wc -w -c`: §7 (seat lines 71–87) is 314 words and 1,972 bytes. The block (the record's 38 lines, equal to RR:12–49 by `cmp`) is 414 words and 2,729 bytes.
    - Words by item, block against §7: item 1, 48 against 16; item 2, 130 against 72; item 3, 48 against 50; item 4, 10 against 11; item 5, 55 against 75; item 6, 32 against 9; item 7, 36 against 42; item 8, 8 against 8.
    - Fix: replace "worded shorter," with "worded apart (414 words to §7's 314: items 1, 2 and 6 longer, items 3, 4, 5 and 7 shorter, item 8 the same),".

12. **E:20–21:** "One phrase of §7's item 7 is not in the block: … "as the coordinating session orders"". CONFIRMED. Seat line 82 has ", as the coordinating session orders;" and RR:43–44 lack it. The item's only other difference is its bracket "[route]".

13. **E:21–24, item 2 (a).** The block has "under a cap of its own, named at its window on the PI's word; the seat's default for that word = the pod budget, 28,800,000 ms (v2:33 (5))", where §7 has "G-TIME-s under the pod budget, 28,800,000 ms, as its identity's `cap_ms`". CONFIRMED. Both match RR:22–23 (line break read as a space) and seat line 75 word for word.

14. **E:24–26:** "the PI's signature on this routing block is the word unless the PI writes another"; "the PI wrote no figure, so G-TIME-s's cap is the seat's default, 28,800,000 ms, as the relay read it and the lock's entry records it". CONFIRMED.
    - Seat line 36 holds the quotation.
    - The record holds only the block (with an unsigned "PI:") and " route as given".
    - Relay line 56: "the PI wrote "route as given" and no figure, so G-TIME-s's cap is the seat's default, 28,800,000 ms (v2:33 (5)'s 8 h)".
    - R:61–62: "G-TIME-s's cap is 28,800,000 ms".
    - v0.2 line 33, item (5): "the pod budget 8 h".

15. **RR:1 and RR:3:** the title; "One message of the PI in chat, under the PI date its block gives, 2026-12-08"; the file with "(sha256 `beab6edc…ad17`, 21,496 bytes, 87 lines)"; "The notes' entry cites this raw." CONFIRMED, by the evidence in items 7 and 8. E:13 links RR's path.

16. **RR:5, the source and the cut:** extracted by `jq` and `sed -n`, byte for byte. "The block is the record's 38 lines inside the markup (the markup's two lines, the two empty lines before it and the one empty line after it left out) …". The PI's words are the last line, " route as given", with the newline the extraction adds. "relayed the message whole to n-build". CONFIRMED, by the record layout in item 8, the `cmp`s in item 18 and the relay in item 19. See observations 2 and 8.

17. **RR:5:** "The block follows the seat's raw §7 routing block, worded shorter;". FAIL, on the counts in item 11. Fix: "The block follows the seat's raw §7 routing block, worded apart;".

18. **RR:9–56, the two fenced blocks.** CONFIRMED, byte for byte.
    - `sed -n 12,49p RR | cmp - pi_block.txt` printed nothing (equal).
    - pi_block.txt equals the record's lines 4–41.
    - RR:55 equals the record's line 44 (pi_words.txt).
    - pi_msg_34449.txt equals the record as `jq -r` prints it.

19. **E:27–31, the relay** to n-build (2026-12-10): the block between the first two dash lines, the words between the second two, 65 lines in all, each part equal by `cmp`, and the sent text equal to the relay's file. CONFIRMED.
    - Record 34625 (2026-12-10) is a SendMessage to n-build.
    - Its extracted message is equal by `cmp` to relay_v1.txt and to relay_sent.txt, 65 lines.
    - Dash lines are at lines 3, 42 and 44. Lines 4–41 equal the block and line 43 the words (relay_block_check.txt, relay_words_check.txt).
    - Lines 45–65 hold its checks and a reading of items 1–8.

20. **E:31–33:** "No relay of the routing went to the pod session or the other sessions …". CONFIRMED.
    - From record 32572 to the transcript's end there are 12 SendMessage calls (10 to n-build, 2 to the pod session) and one SendUserFile.
    - Only record 34625 carries the block.
    - The block's sections and item 5 read as quoted.

21. **E:33–34:** "The pod session had two housekeeping messages in this span (2026-12-07 and 2026-12-10), each asking it to re-touch its three connection files, and nothing else." IMPRECISE.
    - Records 33292 (UTC 2026-12-08; its text dates itself 2026-12-07) and 34663 (2026-12-10) each ask for the three files to be re-touched by `touch -c`.
    - Each says "Nothing else: no pod read, nothing on the box or the volume."
    - Each also asks "A one-line reply with the mtimes read back is enough."
    - Fix: "…each asking it to re-touch its three connection files and to reply in one line with their modified times read back, and nothing else."

22. **E:35–43, items 1–5 to n-build:** LOCK-s v0.1 is draft 1 as drafted; `LOCK-s.md` is the draft's bytes (`665c9a5f…79fe`, 1,282 lines, 106,229 bytes); no draft 2; every value recounted (item 1; §2); the six readings (item 2); one commit (item 3); 5a stands (item 4); step 8 (item 5); items 6 and 7 are the coordinating session's and item 8 is the PI's word. CONFIRMED.
    - Block items 1–8 and seat §7 lines 74–85 match these.
    - LOCK-s.md at HEAD is equal by `cmp` to `results/raw/2026-12-07_s-lock-v0_1_draft-1.md`. `wc -l -c` gives 1,282 lines and 106,229 bytes.
    - Seat line 32: "Nothing differs." Seat §0 line 8 and §3 line 43 hold the six.

23. **E:44–51, item 7's order:** the seat's raw goes in this notes commit; the lock's commit was item 3's list exactly; "39 untracked lines before it and 35 after, as the relay told n-build to expect"; the relay's note on the close line and its question; the request's §2 proposed this commit, with C1's report and its dispositions as one raw; the grant accepted it; the close line goes after `87e8bcd`'s entry's last line. CONFIRMED.
    - HEAD has six paths (`git show --name-status`): LOCK-s.md, RESULTS.md and the four 2026-12-07 raws.
    - `87e8bcd` carried the 2026-12-06 seat raw.
    - Relay line 61 gives 39 before and 35 after, and asks the question.
    - request_v1_copy.md's §2 proposes this commit. grant_v1.txt says "Your §2 is accepted".
    - close_status.txt has 35 lines.
    - D places C87 after R:438.

24. **E:52–57, the PI's words since `87e8bcd`.** "Push both" (PI date 2026-12-07) answered the question after the verify and screen, with the replies offered as quoted; the routing followed; "The coordinating session asked the PI nothing else"; it sent the PI the four files on 2026-12-08 with n-build's block as the entry point. CONFIRMED.
    - After `87e8bcd`'s commit output (record 32880) there are two human-origin user records: 33014 "Push both" (UTC 2026-12-08) and 34449 (the routing).
    - Record 33009, after the gate, verify and screen summary (record 32993), reads: "Do you want 5a's commit `7d662bb` and my notes commit `87e8bcd` pushed? Reply "Push both", "Push 5a only", or "Hold both"."
    - After 33014, the only assistant text with a question mark is 34357, and it lists the block's questions for the seat.
    - SendUserFile 34259 (2026-12-08) sent four files, with a caption beginning "Start with the code-to-design block".

25. **E:58–62, LOCK-s v0.1's go** (2026-12-07, after push #42), as the 2026-12-06 seat raw's item 4 has it. CONFIRMED.
    - Record 33238 (UTC 2026-12-08, after record 33184) holds the go.
    - The 2026-12-06 seat raw's item 4 reads: "LOCK-s v0.1 drafted by Code for the seat's read, in LOCK-m-F3 v1.0's manner, carrying §3's list; the seat reads it before its commit [go after 5a]".
    - The amendment is at R:231–237.

26. **E:63–77, the rider window.** CONFIRMED.
    - precheck_out1.txt (17 lines, PRECHECK PASS): line 1 "request_v1.md: 78ac2873…dbbb, 102 lines"; line 3 "kit.sha256: 5201beba…8b01". precheck_rider.sh has 52 lines.
    - run_order_derived.json has 1,920 entries and is equal to n-build's derivation. The planned sizes are as quoted.
    - grant_rider.txt equals the sent grant (record 33483) and grant_sent2.txt: three calls, no commit, nothing placed. Its one observation reads: "rider.py also imports valence_core.m.keys … It is among the ten modules the request names".
    - The end notice (record 33547) reads "rider window ended, exit 0".
    - closecheck_out.txt (45 lines; closecheck_rider.sh is 94 lines) reports CLOSE CHECK PASS:
      - eight raw files; exit 0; stderr 0 bytes;
      - stdout 11 lines, nine of them equal by `cmp`;
      - the draws as quoted;
      - the kit unchanged; "0 entries newer";
      - HEAD, the tracking ref and `ls-remote` at `87e8bcd`;
      - 34 untracked, none under results/raw.

27. **E:78–80:** n-build's report is 89 lines; REPORT CHECK PASS on the second run; the script is 258 lines; its out is 254 lines with 124 ok and 0 FAIL. CONFIRMED by `wc` of body_33974.txt lines 1–89 and `grep -c` of the ok and FAIL lines.

28. **E:81 "The first run (`6b331b62…1a1f`)" and E:112 "The first run (`75391d79…4917`)".** IMPRECISE. Each hash is the first script's (reportcheck_lock.sh and reportcheck_lockwin.sh), not its run's. The runs' outputs are:
    - `<own>/s2026-12-08/rep/reportcheck_out.txt`: `f80aa663…32ec`, 250 lines, 120 ok, 4 FAIL;
    - `<own>/s2026-12-10/lockwin/reportcheck_out.txt`: `45107d7d…f307`, 49 lines, 30 ok, 1 FAIL.
    - Fix for E:81: "The first run (`reportcheck_lock.sh`, `6b331b62…1a1f`; its out `f80aa663…32ec`, 250 lines: 120 ok, 4 FAIL)".
    - Fix for E:112: "The first run (`reportcheck_lockwin.sh`, `75391d79…4917`; its out `45107d7d…f307`, 49 lines: 30 ok, 1 FAIL)".

29. **E:81–83:** the first run "failed on four of the check's own assertions and on none of n-build's claims" (the HOLE in the block's prose, a relative path matched as a local root, guard words in two files). CONFIRMED.
    - The first out's four FAIL lines: HOLE in the block; local-path matches in the rider raw; guard words in out24.md; guard words and local-path matches in the values-check raw.
    - The v2 script's header names three over-strict assertion types.
    - msg_reportcheck_sent.txt reads "W/tmp/rider, a relative path, matched as a local one".

30. **E:83–84:** "Not checked by the coordinating session: the placement test's 11 of 11 (no saved output), and the three calls' quoted outputs against n-build's transcript." IMPRECISE.
    - msg_reportcheck_sent.txt lines 25–27 list these two.
    - The coordinating session's note to the PI of 2026-12-08 (record 34357), under "What I didn't check:", lists a third: "n-build's edits made after its last blind check (L3); no blind check covers them, and its block says so."
    - Fix: "Not checked by the coordinating session: the placement test's 11 of 11 (no saved output), the three calls' quoted outputs against n-build's transcript, and, as its note to the PI added, n-build's edits after its last blind check (L3), which no blind check covers, as n-build's block says."

31. **E:84–89:** the go went with the check; the end notice "placement ended, exit 0" carried the output whole (`a2e1309a…8862`, 5 lines, 584 bytes); PLACEMENT VERIFY PASS; 38 status lines, 34 plus the four; the four went to the PI. CONFIRMED.
    - msg_reportcheck_sent.txt carries "Go for the placement".
    - place_notice_34220.txt lines 5–9 are 584 bytes by `wc -c`.
    - msg_placeverify.txt equals its sent copy: PLACEMENT VERIFY PASS, 38 untracked.
    - status_placed.txt has 38 lines. The SendUserFile is as in item 24.

32. **E:90–98, the lock window's pre-grant check.** Its elements: the request and kit manifest, five calls, PASS, HEAD/`origin/main` at `87e8bcd`, 39 untracked, the four raws and the seat's raw at their sha256s, `LOCK-s.md` absent, the re-derived RESULTS.md and message, and C1's recount with the dispositions. CONFIRMED.
    - request_v1_copy.md has 169 lines.
    - grant_v1.txt (equal to sent_grant.txt, 53 lines) reports PRE-GRANT CHECK PASS with these elements.
    - pred_RESULTS.md has 47,592 lines and equals HEAD's RESULTS.md blob. `git diff --numstat 87e8bcd 36b3992 -- RESULTS.md` printed 264 and 0.
    - pred_msg.txt is 7 lines, ASCII.
    - C1 raw lines 1–369 recounted: 97 items (78 CONFIRMED, 10 IMPRECISE, 0 FAIL, 9 NOT CHECKABLE), 13 observations, 8 departures. Lines 371–464 are 94 lines.

33. **E:94:** "the kit read whole, writing in the repository only at place (two copies) and at gate (the add)". IMPRECISE.
    - grant_v1.txt lines 13–14 read: "The kit writes in R only at place (the two cp) and gate (the add); the commit is its own call". The kit's commit call also writes in the repository.
    - Fix: "the kit read whole, writing in the repository only at place (two copies) and at gate (the add), the commit its own call".

34. **E:98–100:** "every double-quoted span of the three texts looked up in its source (53 quotes, 54 fragments: all found but one, which its source holds with bold markup)". IMPRECISE.
    - The quote check's only run (record 35082's result) printed "quotes 53; fragments 54; short (under 6 bytes, not looked up) 1; not found 1". So 52 were found, one was not looked up, and one was not found.
    - Fix: "every double-quoted span of the three texts looked up in its source but one fragment under six bytes (53 quotes, 54 fragments: 52 found, the short one not looked up, and one not found as typed, which its source holds with bold markup)".

35. **E:100–103:** the kit's tests, 88 ok and 0 BAD; the grant's observation that cases 12–22 came before C1's pass, so "The tests and the edits came after the pass" wants a word. CONFIRMED. req_t4_listing.txt shows 88 ok and 0 BAD. The request's §7 says "cases 12-22, written before C1's pass". R:201 holds the quoted sentence, and grant_v1.txt carries the observation.

36. **E:103–109, the close check and the screen:** the end notice; CLOSE CHECK PASS (`2e8cbc14…1fc4`, 0 FAIL); the screen of `87e8bcd..36b3992` "with no other window open": 1 commit, 6 file-diffs, 7,328 added lines, six classes CLEAR, gitleaks 0, gl5 exit 0. CONFIRMED.
    - Record 35339 reads "LOCK-s v0.1's commit window ended, exit 0".
    - The close check's out (28 lines) reads CLOSE CHECK PASS, 0 FAIL.
    - `git rev-list --parents -n 1 HEAD` printed `36b3992…` and `87e8bcd…`.
    - LOCK-s.md is equal by `cmp` to the draft. HEAD's RESULTS.md blob equals pred_RESULTS.md's. The commit's message (`git cat-file commit`, headers cut) is equal by `cmp` to pred_msg.txt.
    - close_status.txt has 35 lines.
    - In screen-36b3992, screen.txt, gl5.txt and gl_run.txt were read by counts only; `jq length` of gl.json is 0.
    - The screen (record 35402) ran after the window's end (record 35339) and before C1's go (record 35576).

37. **E:110–117, n-build's report on the window:** `f58b1b16…b1fb`, 116 lines, 13,821 bytes, equal to the message from its second line; REPORT CHECK PASS on the second run (out 63 lines: 33 ok, 0 FAIL, 18 info); the first run's one FAIL; the report's contents. CONFIRMED (the first run's hash is item 28).
    - rep_msg.txt lines 2–117 are equal by `cmp` to rep_body.txt.
    - The first out's FAIL is the R:213 anchor test (a byte cut through an em dash).
    - The report's summary line reads "6 files changed, 7320 insertions(+)", and 1,282 + 311 + 1,282 + 727 + 3,454 + 264 = 7,320.

38. **E:118–122, n-build's close line:** the report's text between its markers (`ef734432…71f3`, 67 lines, 6,914 bytes), placed after R:211; its content; "record 160932 through 162677 (177 calls)"; a sub-bullet head; the lock's commit in full once; C1's raw linked by name and sha256; "its nine quotations were each found in their sources". CONFIRMED.
    - The text between the report's "----- close_L_v1.md begins -----" and "----- close_L_v1.md ends -----" lines equals closeL_from_report.txt and CL. `wc -l -c` gives 67 lines and 6,914 bytes.
    - CL:1 begins "  - **Close". Its heads are Q1, Q2, 5a, Step 8, Departures, The window and Values-check C1, and CL:51–52 cover records 160932 through 162677, 177 calls.
    - It names `36b3992` in full once.
    - My own look-up by `grep -c -F` of its nine double-quoted spans found each one:
      - five in the seat's raw;
      - two in R:24–211 ("The tests and the edits came after the pass", "twenty-four more cases");
      - " route as given" in the PI's record;
      - "[yours]" in the block.

39. **E:123–132, C1's raw:** `f344aa9d…7b57`, 464 lines, 40,871 bytes; C1's report, one blank line, then the dispositions; equal to the coordinating session's own join; widest line 118 characters; its one line naming the interpreter is line 40, quoting the seat's line 58; the placement, the end notice and the verify; 36 status lines, 35 plus C1's raw. CONFIRMED.
    - `shasum` and `wc -l -c` give the hash, 464 lines and 40,871 bytes. Line 370 is empty.
    - `cmp` with c1raw_mine.md printed nothing (equal).
    - Only line 386 reaches 118 characters.
    - One line holds the interpreter's name: line 40, "raw line 3 and line 58 ("three … scripts")".
    - The go (record 35576) came after the report check's second run (record 35533). The end notice (record 36670) is as quoted.
    - msg_placeverify_c1.txt equals sent_verify.txt. status_placed_c1.txt has 36 lines.

40. **E:133–137, the commits named in full.** CONFIRMED. `git rev-list --parents -n 1` of HEAD, `87e8bcd` and `7d662bb` gives the chain 36b3992a2160f09b5bf389ee2e1cfb1b5768d9f8 on 87e8bcd5068756a032e1ffdd21b7a9f79cb3eb99, on 7d662bb3d253ab18d91265b2a2b651f30410f020, on d38c004e43352c486aa16afa38292800c8385fc7.

41. **E:138–142, item 5 (step 8),** "as the PI's amendment of 2026-12-06 has it (R:42–48 at `87e8bcd`)", ending "LOCK-s v1.0 by D_s, 2026-12-31 (PROPOSAL-s v0.2's line 125)". CONFIRMED.
    - Seat line 78 has the same list, word for word, up to "LOCK-s v1.0 by D_s".
    - R:231–237 hold the PI's amendment of 2026-12-06. `87e8bcd`'s entry starts at R:24 in that commit and at R:213 here, so R:42–48 there are R:231–237 here.
    - v0.2 line 125 reads "The Clock. D_s 2026-12-31"; line 33's item (5) gives the same date.

42. **E:142:** "Nothing has moved on the pod in this span." CONFIRMED as far as the records reach. None of the 429 calls is a pod tool, and the pod session's two messages ask for nothing on the box or the volume.

43. **Claims about the commit and what follows it.** NOT CHECKABLE: they concern the commit and what follows it.
    - E:142–144: item 5 goes to the pod session after this commit; the hourly price comes before any pod start.
    - E:145–146: the push waits for "[yours]".
    - E:215–218 and M:1: the commit's paths; "The commit-time count of the home-folder prefix over the staged diff is 0"; "Not pushed at commit".
    - C87:8–9: "the coordinating session's next notes entry names it in full".

44. **E:217–218 and M:1:** "The coordinating session ran nothing on a model." CONFIRMED through record 36954. No call ran a model, and the interpreter ran only the two screens' scripts (item 58).

45. **E:147–150, the listing's counts:** 429 calls from record 32572 through 36954, after `87e8bcd`'s account. CONFIRMED.
    - `sed -n '32572,36954p' | /usr/bin/grep -F '"type":"assistant"' | jq` of the tool_use names gives: 185 Bash, 63 Read, 56 Edit, 48 task-list updates, 30 Write, 14 wrap-ups, 12 SendMessage, 10 tool loads, 6 event lists, 4 notification reads and 1 SendUserFile, 429 in all.
    - `87e8bcd`'s message says "through record 32571".

46. **E:151–152, the absent classes:** no interpreter's name plain in a command text, no guard word in an argv, no long listing, no removal. CONFIRMED.
    - Over the 185 Bash texts in listing_final_raw.tsv, with bracketed patterns:
      - the interpreter's name: 0;
      - a guard word: 0;
      - `ls` with -l, -t or -s: 0 (the one match, record 36285, is a grep pattern);
      - `rm`, `rmdir`, `unlink`, `-delete` or `git rm` outside echo text: 0.
    - The span's 22 scripts hold none of these either.
    - For paths that reached an argv through `find -exec`, `xargs` or a loop (records 33891, 33920, 34670, 33986):
      - a pruned `find` of `<own>` lists 1,044 paths, 0 holding a guard word;
      - the coordinating session's list of n-build's LOCK-s folder (`<own>/s2026-12-08/rep/lock_list.txt`, 7,809 entries) has 0;
      - the two pod-scratch finds' results have 0.

47. **E:152–155:** "One write outside its scratch … moved into its scratch by the next call; no other write outside its scratch but its memory files, by the Edit tool." IMPRECISE.
    - The stray write is as described. Record 34546 is the redirect. Record 34553, the next call, moves the file into the scratch. Record 24320 is a SendMessage relaying "The PI's routing of 2026-12-05 …".
    - All 30 Write calls are in `<own>`. Of 56 Edit calls, 30 are in `<own>` and 26 in the memory folder.
    - But the session also wrote in the repository: its stage script's `git add`, then record 32879's `git commit --cleanup=verbatim -F … --` of its four paths (`87e8bcd`). It also pushed (record 33184, push #42).
    - Fix: "…; no other write outside its scratch but its memory files, by the Edit tool, and its commit of `87e8bcd` with push #42, below."

48. **E:156–160, the `ls-files` slip and its timing.** CONFIRMED.
    - go_place_c1.txt (equal to sent_go.txt) holds "While you place I run no git command."
    - slip_calls.tsv names record 36381. Its result printed "(g) the 12-02 routing raws:" and the two names.
    - By one `stat -f %B` of C1's raw, the call came 1,524 seconds (25.4 minutes) after the raw's creation.
    - n-build's end notice (record 36670; its queue record has the same second) came 643 seconds (10.7 minutes) after the call.
    - No other git command ran between the go (record 35576) and the end notice: the draft build ran in its dry mode there (record 36584; build.sh: "dry: no git command").

49. **E:161:** "Finds, stats and touches, none in the repository but one:". IMPRECISE.
    - The bullet itself names two in the repository: the rider close check's `find` (closecheck_rider.sh line 80) and the `stat` of C1's raw (record 36762: `stat -f %B` and `stat -f %m`).
    - There is no other find or stat in the repository in the span's commands or scripts.
    - Fix: "**Finds, stats and touches, none in the repository but two:**".

50. **E:161–168, the finds, stats and touches.** CONFIRMED.
    - Own scratch:
      - record 33891: `find … -exec touch {} +`, then `-exec stat -f '%Sm' -t '%Y-%m-%d'` counted by date;
      - record 33920: over every top folder, with `-exec touch`;
      - record 34670: `xargs -0 touch -c` and `xargs -0 stat`.
    - n-build's LOCK-s folder:
      - record 33986: `find "$L"`, listed and hashed by `-exec shasum`;
      - record 34810: `find . -maxdepth 2 -name '*anifest*'` in its commit's vc folder (its other find is pruned);
      - the report-check scripts' finds.
    - The pod session's scratch: records 33776 and 34751, `-maxdepth 4` by the three names (3 and 8 result lines; one with creation dates).
    - The repository:
      - closecheck_rider.sh line 80, `find valence_core data/s/pool -newer "$W/raw/head.txt"`. My own pruned find shows 0 ckpt or reports folders under those two paths, and the close check's out reads "0 entries newer".
      - record 36762's stat.

51. **E:169–171:** "**Git forms outside item 1's literal, none on a ckpt or reports path:** in commands, `rev-parse` of plain revs (…), porcelain statuses scoped to named paths, `ls-remote` (six commands), `rev-list --count`, and `ls-files` with a glob pathspec (twice)". IMPRECISE.
    - It leaves out two things:
      - (a) `git hash-object` in three commands: record 33126 (of `data/n/ids/MANIFEST.json` and `data/s/ids/MANIFEST.json`) and records 34868 and 34888 (of RESULTS.md). The seat classed this form outside item 1's literal at `87e8bcd` (seat line 63).
      - (b) Record 33126's status, `git status --porcelain -- results/raw RESULTS.md data/s data/n`, takes in `data/n`, which holds n's `ckpt` and `reports` folders (`ls data/n`, names only). It printed no line.
    - The rest is as listed:
      - plain `rev-parse` in records 32879, 33126, 33192, 33890, 34226, 34377, 34478, 34810, 36677;
      - scoped statuses in 33126 and 33192;
      - `ls-remote` in 33192, 33890, 34226, 34571, 34810, 36677;
      - `rev-list --count` in 33192;
      - glob `ls-files` in 33208 and 36381.
    - Fix: "**Git forms outside item 1's literal, none on a ckpt or reports path but one status's scope:** in commands, `rev-parse` of plain revs (`HEAD`, `HEAD^`, `origin/main`, the upstream), porcelain statuses scoped to named paths (one, its record 33126, over `data/n` among them, a folder that holds n's `ckpt` and `reports`; it printed no line), `hash-object` of named files (three commands: the two ids manifests, and RESULTS.md twice), `ls-remote` (six commands), `rev-list --count`, and `ls-files` with a glob pathspec (twice);".

52. **E:171–178, git forms in its scripts; its commit of `87e8bcd` and push #42.** CONFIRMED.
    - A `grep -o` of git forms over the span's scripts finds the forms listed and no other. The scripts: stage4, gate4, verify4, prepush4 and prepush5, precheck_rider, closecheck_rider, reportcheck_lock and its v2, closecheck_lock, reportcheck_lockwin and its v2, and build.
    - Record 32879: `git commit --cleanup=verbatim -F … -- RESULTS.md results/raw/…`.
    - Record 33184: `git push origin 87e8bcd…:refs/heads/main`.

53. **E:179–181, the one content search.** CONFIRMED.
    - Record 34883: `git grep -n -F -e 'rd6' -- results/raw` with item 3's two exclusions and one more exclusion on a name glob.
    - Its result (record 34884): two lines (183 and 205) of `results/raw/2026-11-17_box-gpu_valuescheck.md`.
    - Record 34897: the extra exclusion matched 0 files.

54. **E:182–190, prints in tool output.** CONFIRMED.
    - File-tool results: three sampled results each show a full path; the scratch ones include the session id.
    - SendMessage: each of the 12 results shows the recipient's id and one more id.
    - n-build's run.sh: Read records 33367 and 33611 view it whole; its lines 22–23 hold the two local roots.
    - Memory files: views 32618, 33094, 34091, 35010 and 35214 each show a UUID on line 7 and a UTC timestamp on line 8.
    - The user's name: in 32959 and 34319 (the index, outside a path, as the origin's account) and in 33281 (the pod-session log).
    - Persisted outputs:
      - 34022's was read by the Read tool (record 34034);
      - 34498's was read by `sed -n` (record 34515);
      - the slip's (record 36771, 1.9 MB) was read by no call; later records name it only in an Edit's text.
    - The six event-list results (349 to 1,792 bytes) hold no session id, user name or clock time.

55. **E:191–192, memory files:** read and edited by the file tools, "but in one Bash command, which read one convention file by `grep -n -i -E` and `wc -l` (its record 32614)". CONFIRMED.
    - There are 41 Read calls and 26 Edit calls on memory files.
    - Seven Bash commands name the memory folder:
      - record 32614 runs `wc -l < "$MF"` and `grep -n -i -E … "$MF"` on the list-of-record note;
      - six others (32685, 32696, 32714, 36061, 36341, 36347) only match the folder's name inside the listing.

56. **E:193–199, transcript reads:** "ten read the whole file through `jq`: … of the peer messages after a given record (in seven, two of them runs of its report-check scripts, which also took one record's body by its line number) …". IMPRECISE.
    - The ten are records 33353, 35209, 35669, 35410, 35786, 35865, 35966, 35489, 35533 and 36762, classed as stated, except for the two script runs.
    - reportcheck_lockwin.sh and its v2 (line 26) list every peer message and keep the last (`… | tail -n 1`). Then they take its body by `input_line_number` (line 29).
    - Only the five other listings print the peer records "after" a given record.
    - The rest holds:
      - 47 calls name the transcript;
      - all read only the session's own transcript (the listing's six "another session's" hits name only it, line by line);
      - the prefilters are `grep`, `sed -n`, `awk` or `tail`.
    - Fix: "…, of the peer messages (in seven: five after a given record, and two runs of its report-check scripts, which listed every peer message, kept the last, and took that record's body by its line number) and …".

57. **E:200–201, other sessions' scratch.** CONFIRMED.
    - Read calls 33365, 33367, 33369 and 33611 opened n-build's rider.py, run.sh (twice) and the rider's fixed print.
    - Its scripts read n-build's request, kit, run and vc files by path.
    - The pod session's scratch appears only in records 33776 and 34751.
    - No redirect, `cp`, `mv`, `tee`, `touch` or `mkdir` has a target in either session's folder, by the command texts and their variables.

58. **E:202–204, the interpreter:** only in the screen windows, with `-I`, and `pgrep` before and after on the lock's. CONFIRMED.
    - Across the span's 22 scripts the interpreter is invoked only at screen_notes4.sh lines 12 and 15 and screen_lock.sh lines 11 and 14 (`nice -n 19 …3 -I` on screen4 and gl5).
    - closecheck_rider.sh holds its name only inside a bracketed match pattern.
    - `pgrep -l -f` with a bracketed pattern ran in records 35389 and 35410, around the lock's screen run (record 35402).

59. **E:205–209, the two slips.** CONFIRMED.
    - grant_sent.txt holds "null": record 33490 took record 33464, a Write.
    - Record 33501 found the sent grant (record 33483). grant_sent2.txt is equal by `cmp` to grant_rider.txt.
    - Record 36762 ran `sed -n "${r}p"` with `r` empty. Its result (record 36771) reads "Output too large (1.9MB)" and was not read afterwards.

60. **E:210–213, the four items held again.** CONFIRMED. R:418–421, in `87e8bcd`'s entry, hold the same four items in the same words.

61. **C87:1–9, the head:** PI date 2026-12-08, "the sixth sitting of the seat's thread", item 7 of section C; the seat's raw linked with its sha256 in full; committed in the notes commit after the lock's commit. CONFIRMED.
    - Seat line 3 reads "the sixth sitting of this thread".
    - Block section C holds items 6 and 7.
    - `shasum` of the seat's raw gives the full value.

62. **C87:10–14, the verify.** CONFIRMED.
    - gate4_out.txt reads GATE PASS.
    - verify4_out.txt reads VERIFY PASS and shows:
      - one parent, `7d662bb`, whose one parent is `d38c004`;
      - four paths, each equal to its source; the message equal to its file, with no signature header;
      - 837 lines added, 0 removed, and 0 on the screen classes;
      - nothing staged, no tracked diff, nothing untracked under results/raw;
      - PI-1's download raw unchanged and tracked.

63. **C87:15–16, the screen.** CONFIRMED. screen-87e8bcd reads "1 commit, 4 file-diffs, 841 added lines". Six classes are CLEAR with 0 distinct matches, gitleaks 0 (`jq length` of gl.json is 0) and gl5 exit 0.

64. **C87:17–18:** the seat's reading covers R:24–250 at `87e8bcd`, read whole, with its values-check raw (`d69de97c…39fb`, 482 lines). CONFIRMED by seat line 3 and `wc -l` (482).

65. **C87:19–27, the departures declared:** each inert, no strike (item 6; §6, second bullet; R:149–228). CONFIRMED. Seat line 63 holds each element in the same order and terms.

66. **C87:28–30:** "the `87e8bcd` checker's" departures (§6, fourth bullet) and the form note. CONFIRMED. Seat line 65, the fourth bullet, reads "once built by quote concatenation into a `grep` argv (a count of 2) — the form noted, the name's spelling in an argv is what the list guards against".

67. **C87:31–38, the push.** CONFIRMED.
    - prepush5_out.txt reads PREPUSH PASS. Record 33167 reads "prepush5 exit=0".
    - Record 33184 reads "d38c004..87e8bcd … -> main" and "push exit=0".
    - Record 33192: `ls-remote`, the tracking ref and HEAD are all `87e8bcd`; CONFIRM PASS.
    - prepush4_out.txt reads PREPUSH FAIL, on the 5a commit's three findings alone.
    - `diff prepush4.sh prepush5.sh` shows the added acceptance function for the 5a commit:
      - three findings, each in `data/s/ids/MANIFEST.json`, line 1, rule `generic-api-key`, in the 5a commit;
      - the secrets equal to the three tokenizer values in `data/n/ids/MANIFEST.json`;
      - gl5's output exactly its four lines;
      - "Any other count, field or line fails";
      - the notes commit's screen still required fully clear.
    - See observation 7.

68. **M:1, the message's other claims.** CONFIRMED, as items 6–67: the seat's raw by path; draft 1 committed as `36b3992`, this commit's parent; the six; the cap; one commit; 5a; step 8; every departure inert; the routing raw; n-build's close line and C1's raw as the request's §2 proposed and the grant accepted; the close line on `87e8bcd`'s entry; the entry's contents; "through record 36954"; the sweep held.

69. **M:1:** "which names 87e8bcd, 7d662bb and 36b3992 in full". IMPRECISE. E:136 also names `d38c004` in full (d38c004e43352c486aa16afa38292800c8385fc7). Fix: "which names 87e8bcd, 7d662bb, d38c004 and 36b3992 in full".

## Observations

1. **The routing record's date.** The PI's routing record's UTC date is 2026-12-10, two days after its block's "PI date 2026-12-08". The texts date the routing by its block, as RR:3 says ("under the PI date its block gives"), and date the relay and the lock window 2026-12-10. "Push both" (UTC 2026-12-08) and the first pod message (UTC 2026-12-08; its text says 2026-12-07) are within a day of their stated dates.

2. **"Whole" relay.** The relay carries the block and the PI's words, 39 of the record's 44 lines. It leaves out the paste markup's two lines and the three empty lines. So "the PI's message whole" (E:27) and "relayed the message whole" (RR:5) read "whole" as all of the message's text.

3. **The 2026-12-02 routings.** The BUILD-read raw is one message in this form (39 lines, 4 fence lines). The G-POOL raw holds two messages (49 lines, 8 fence lines): §1 is the routing in this form, and §2 is the word for push #36. E:14's "the form of the routings of 2026-12-02: one message" fits the first raw and the second's §1.

4. **"With no interpreter."** In E:65–66, 79 and 92, "with no interpreter" means without the project's interpreter (the venv's). The checks so described use `awk` and `jq`:
   - precheck_rider.sh: 2 and 1 lines;
   - reportcheck_lock_v2.sh: 4 and 4;
   - quotecheck.sh: 2 and 0;
   - reportcheck_lockwin_v2.sh: 3 and 2.

5. **The listing's own counters are not exact.**
   - Its `find` count misses record 33776, one of the pod-scratch finds.
   - Its six "calls naming another session's transcript or folder under the projects folder" (33358, 34810, 36381, 36461, 36527, 36677) each name only the coordinating session's own transcript when tested line by line.
   - The entry's text relies on neither count.

6. **The 21 unmasked calls.** Of the 21 Bash calls the listing finds without a mask in their text, four read the transcript (33353, 33358, 33490, 33501). Their outputs went to files or the null device, or printed only types, tool names, an origin kind and a sender field that the transcript itself holds as a placeholder. None printed an id, path or name.

7. **The pre-push scripts.** prepush5.sh differs from prepush4.sh in its header comment and usage strings as well as in its one functional change (the acceptance function and the branch that calls it). C87:34's "with one change" reads as the functional one.

8. **RR:5's "the differences are stated in the notes' entry".** The entry states item 7's phrase, item 2 (a), the brackets and the sections. Other differences go unstated:
   - item 1's added list of what was recounted (the run order's sha256, the planned sizes, the package);
   - item 3's "after the PI's word";
   - item 5's "by D_s 2026-12-31", where §7 has "by D_s [go, as the lock's §18]";
   - item 6's naming of the six classes.

   With item 17's fix, "its main differences are stated in the notes' entry" would fit.

## My own departures

These cover this check's 225 Bash calls and 13 Read calls, counted from my own transcript.

**Breaches of my brief's rules (slips).**
- `awk` twice, each as `… | awk … | head -0`. `head` refused the count, so nothing was printed.
- One command, a self-check over my own transcript, wrote the five guard words and the interpreter's name unbracketed. It put a `[^[]` class before each word, which leaves each word spelled plain in the argv. It printed two counts.
- Rerun with every word bracketed, the check found that command to be the only one. Two others hold the campaign folder's name only inside item 3's pathspec form, which the brief allows.

**Unmasked prints in tool output.**
- One `cmp` printed two full paths in `<own>`, with the user's name and the session id in them.
- The coordinating session's stray redirect target, a full temp-folder path, printed twice from the listing's command text.
- Two tool-call ids printed whole (from `slip_calls.tsv`), and six-character tails of six more.
- UTC timestamps printed as epoch seconds for eight transcript records.
- Clock times: the gitleaks run-log lines of both screens' `gl_run.txt`, and a fragment of PROPOSAL-s v0.2's line 125 (its own definition of D_s).
- The Read tool's view of M showed its co-author line with an email address (the vendor's no-reply address).

**Transcript reads.**
- `<transcript>`, in 65 commands:
  - each went through `sed -n` of a record or a range (such as 32572–36954), or a `/usr/bin/grep -F` / `-n -F` prefilter, before `jq`;
  - one `wc -l` of the file;
  - a few whole-file `grep -n -F` searches for fixed strings, printing record numbers.
- These printed counts, record numbers, types, tool names and the epoch seconds above, plus these masked texts:
  - the PI's question and both PI messages;
  - closing messages, the go and the relay;
  - the pod session's two messages (sentences only);
  - end notices and peer-message heads;
  - three lines of the note to the PI of 2026-12-08;
  - record 24320's first line.
- My own transcript, in 9 commands, by `/usr/bin/grep -F` then `jq` (a `jq` use outside the brief's list). These printed counts of my calls and forms, my git forms, my Read targets and masked matches.

**Git.** All on named revisions and files; nothing over the tree or a range; no write; no network.
- Item 1 forms:
  - `git show --name-status --format=…` of HEAD and `87e8bcd`, with item 3's pathspec and the campaign's exclusion (2);
  - `git rev-parse <rev>:<path>` (2);
  - `git status --porcelain -- results/raw` (1);
  - `git ls-files -- <one file>` (1, PROPOSAL-s v0.2).
- Outside item 1's literal:
  - `git rev-parse` of plain revisions (2);
  - `git rev-list --parents -n 1` (3);
  - `git hash-object` of RESULTS.md and LOCK-s.md (2);
  - `git cat-file commit 36b3992` through `sed` into `cmp` (1; printed only the verdict);
  - `git diff --numstat 87e8bcd 36b3992 -- RESULTS.md` (1; printed 264 and 0);
  - `git ls-files` with a glob pathspec and without item 3's exclusions (2, for the routing raws of 2026-12-02 and of 2026-12-06; printed four names).

**Listing, find and stat.**
- Name-only `ls` in 16 commands: folders in `<own>`, plus `data/n` twice and `data/s` once. Names only; nothing under any ckpt or reports folder.
- `find` twice, both pruned:
  - in the repository, over `valence_core` and `data/s/pool` (printed 0);
  - over `<own>` (printed counts: 1,044 paths, 0 with a guard word).
- `stat -f %B` once, on C1's raw, as the brief allows. It printed only intervals.

**Counting and comparing.**
- `wc` (lines, bytes, words) in about 61 commands, over named repository files outside `data/`, files in `<own>`, and transcript extracts.
- Width counts by `LC_ALL=en_US.UTF-8 /usr/bin/grep` (3).
- `od -c` of file tails (4).
- `cmp` (19).
- `diff` of files in `<own>` (4).
- `shasum -a 256` in 21 commands, one of them over a glob in `<own>`'s `w_raw_copy/`.
- `jq` counts over both screens' `gl.json` and over `<own>`'s named .json files.
- The user's name, taken once from the home folder's name into a shell variable. It was used only as a `grep -F` pattern for counts and never printed.

**Reads.**
- The Read tool 13 times: the brief twice; E, C87, RR and M twice each; CL once; the seat's raw twice.
- `sed` and `grep` reads of repository files outside `data/`: RESULTS.md ranges, the seat's raw, C1's raw, the routing raws of 2026-12-02 and 2026-12-06, the 2026-12-06 seat raw, and PROPOSAL-s v0.2's lines 33 and 125.
- Reads of files in `<own>`, masked.
- One `> /dev/null`.
- Nothing in any other session's scratch, transcript or notes folder, the memory folder, the campaign's data folder or raws, or any persisted tool-output file.

## Tallies

Items: 69, of which 55 CONFIRMED, 10 IMPRECISE, 3 FAIL and 1 NOT CHECKABLE.

Observations: 8.
