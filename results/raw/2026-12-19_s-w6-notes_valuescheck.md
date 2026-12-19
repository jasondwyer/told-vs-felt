# Values-check: the coordinating session's notes on its notes commit `542ae06` and on n-build's window W6

2026-12-19. Code (the coordinating session). The blind values-check of its notes on its notes commit `542ae06` and
on n-build's window W6, the two logs' commit `f09c89b` (PI date 2026-12-19), as returned, with every disposition.

**What was checked.** One blind pass by a subagent, over these drafts:
- the entry's draft (sha256 `dff6aa5a…e668`, 199 lines);
- the commit message's draft (`22bd463e…f931`, 3 lines);
- its placement in a draft of the new `RESULTS.md` on `f09c89b` (`0b10482b…c133`, 51,597 lines).

No window was open on the laptop during the pass: none was granted, and neither n-build nor the pod session sent a
message in it. The coordinating session's own calls between the `Agent` call (its transcript's record 77032) and the
hand-back's delivery (record 77445) were 27, in records 77038 to 77256: eleven `Read`s (`542ae06`'s six commit scripts
and the pre-push script of `542ae06` and `f09c89b` as models, `common9.sh`, `stage9.sh`, `gate9.sh`, `verify9.sh`,
`screen_notes9.sh`, `prepush11.sh` and `prepush12.sh`; the head of `542ae06`'s values-check raw, `vc_head9_src.md`, as
a model; and memory files three times, the routing log twice and the index once), eight `Write`s (this commit's six
scripts, `common10.sh`, `stage10.sh`, `gate10.sh`, `verify10.sh`, `screen_notes10.sh` and `prepush13.sh`; this raw's
head; and a memory note), two `Edit`s of memory files (the routing log and the index), five `Bash` commands (a folder
made for the commit scripts; a syntax check of the six, with their differences from the models counted; the `Agent`
call's prompt compared with its file; the listing tools' differences from their last copies read; and the listing
tools copied under new output names) and one wrap-up. The memory calls correct slip (15) (observation 1 below). They
ran no interpreter and no git write. Their departures are in the entry's account of the calls after record 76404, with
the rest.

**The checker's brief** was a file in the coordinating session's scratch folder (sha256 `11cdd103…7877`, 108 lines),
named by its path in the `Agent` call's prompt (`81e65965…48c4`, 9 lines, equal by `cmp` to the call's input as the
transcript records it, its record 77032, with the file's last newline added), with its main bars restated; the
manifest the prompt named lists the three frozen copies. The subagent read the brief whole first (its view, the line
numbers stripped, equal to the file but for one empty numbered line after the last), then confirmed the three copies'
sha256s by `shasum -c` over the manifest, in its first command (three OK, exit 0). Neither the prompt nor the brief is
committed: the prompt names the brief's path in full, and the brief names a session id's prefix, bracketed. The brief:
- named the texts and their placement (the entry after line 23 of HEAD's RESULTS.md, before E3's head) and what the
  commit is to carry, two paths, with nothing untracked under `results/raw/` after it; and told the checker that the
  entry's values-check line and its account of the calls after record 76404, and the message's values-check part
  and its record number, come after its check;
- named the sources: the repository at `f09c89b` (RESULTS.md's entries E3 and `542ae06`'s and the two close lines on
  E2, with their lines at `f09c89b` and at `542ae06`; the seat's raw, the routing raw and the values-check raw that
  `542ae06` committed; W4's windows raw; and the list of record v2); the PI's records, none in records 73754 to 76404
  as the entry says, with the coordinating session's closing messages and wrap-up questions; the other sessions'
  messages and the app's notes of their turns; the coordinating session's five messages in the span, with its copies;
  its checks, as tool calls and as files in its scratch (`542ae06`'s commit scripts, their outputs and its screen
  folder; W6's request, precheck, own fill, grant, close check, screen, pre-push check, report check and answer, the
  check of the seven files and its answer, the copies of W6's values-check and n-build's calls as listed; the last
  routing's block, words and relays, and the frozen copies of the two close lines on E2); the build, with its table
  of hash abbreviations, whose `pod` and `nbuild` rows stand for files in other sessions' scratch, to be checked
  through the coordinating session's own outputs and the senders' messages, the files never opened; and the listing
  of its own tool calls from record 73754 through 76404, with its table of command texts, unmasked, to be printed
  from only as a finding needs, its classes of command lines, the screen of every result in that span, the two
  examination scripts with their outputs, the calls table and its running list of slips;
- told the checker that the transcript's compaction summaries are not sources, that the persisted tool-output files
  are not to be opened, and that a record's UTC date may fall on the day before or after its PI date;
- named what to check, at least, by subject;
- quoted the list of record v2's items 1–5 verbatim, from `2026-11-10_list-of-record-v2_design-to-code_answers.md`
  (its lines 18–22);
- allowed the text class (`awk`, `sed`, `grep` and `jq`) and `shasum`, the text class over the transcript only after a
  prefilter, and barred any other interpreter, the lab's by its description; barred any write and any redirect into a
  file, any run of the coordinating session's scripts, any network, and an interpreter's name written plain in a
  command; identifiers typed plain, and patterns unbracketed, in scans too; a whole-tree `git status` and any content
  search over the tree; anything under `data/*/ckpt`, `data/*/reports` or the campaign folder, and the campaign's
  raws; the memory folder, other sessions' folders and transcripts, the side-session notes folder and the app's own
  folder; guard words in any command text, and any path holding a guard word as an argument; item 8's folder's name,
  its parent's and any piece of its path; the campaign folder's plain name anywhere but in a pathspec; time-ordered
  and long listings, `stat`, `du` and sizes but on one named file of the scratch where a claim needs it, as a
  departure, an unpruned `find`, and `git ls-tree` but with `--name-only` or `--object-only`; an output cap not stated
  in a line of the output, and a cut before the mask; and opening, printing, counting or searching the two logs
  `f09c89b` committed, or any file named `gtime.log` or `gtime.err`, their committed blobs to be hashed through `git
  show` and `shasum` and nothing else;
- set item 3's pathspec, with the campaign folder's exclusion and the unit's stage-name exclusions written plain, on
  every git command over the tree or a range;
- barred from the report local paths, session ids, the pod's id, the user's name, any email address or email domain,
  any address or port, the volume's host name, clock times, money figures, guard words, the checkpoint family's name
  and the interpreter's name; and kept NOT CHECKABLE for claims that no tool can check before the commit.

**The report** is in §2, extracted verbatim by `jq -r` from the subagent's hand-back call, its record 827 of the 828
in its own transcript (the report came back through the harness's hand-back call, not as a text message), byte for
byte, with no mask: 376 lines (the message's 375 newlines, its last line ended by the newline `jq -r` adds; sha256
`fc1b4455…c5b2`).
- It is equal by `cmp` to the hand-back as the coordinating session's transcript records it, in each of its two copies
  there (the queued message and the record that delivered it, its records 77442 and 77445), with the harness's
  two-space indent stripped; the harness's frame surrounds it there.
- It names no local root, session id, agent id, user name, email address or domain, IP address or port, clock time,
  money figure, guard word, interpreter's name or the pod's id, and holds no tab; its 21 dollar signs, on 11 lines,
  are all in its quotes of commands (shell parameters, and `sed`'s last-line address and end-of-line anchor), its two
  "/private/" strings are class text for the temporary-folder form (its lines 164 and 166), and the stage name stands
  in it twice (its lines 279 and 287). Its `<own>` and `<transcript>` are the coordinating session's scratch and its
  transcript.
- Its tool calls, by a count of distinct tool-use ids in its transcript: 179 `Bash`, five `Read`s (the brief; the
  entry's and the message's drafts twice each, its context having been compacted once) and the hand-back. Its
  departures give "About 180 Bash calls in all". Its transcript holds one compaction (its record 457).
- Its commands, screened by the coordinating session after the pass: no redirect into a file (its `>` signs are `sed`
  replacement text and `awk` and `jq` comparisons, besides redirects to the null device in ten commands); `cp`, `mv`,
  `rm`, `mkdir`, `touch`, `tee`, `chmod` and `ln` at no command position (`mkdir` once in a `grep` pattern); git in
  read forms only (`show`, `cat-file`, `log`, `diff --numstat`, `rev-parse`), with `config`, `push` and `grep` only as
  pattern or label text; no network call (`ls-remote` only as a `grep -F` pattern over the coordinating session's
  scripts); none of the coordinating session's scripts run (19 commands name them, as text to read or search); no
  guard word of the five, interpreter's name, user's name (whole, first or last), session id or prefix, or pod's id
  plain, n-build's id prefix bracketed in two patterns over the coordinating session's copies of n-build's
  values-check brief; the campaign folder's name only in three pathspecs in two commands, as it declares; the stage
  name in seven commands (the stage-name exclusions of those two, and labels or patterns in five); the two logs' names
  once, in hashing their committed blobs through `git show` and `shasum`, as the brief allowed, and, as it declares, a
  `git diff --numstat` over `542ae06..f09c89b` that printed the two logs' added-line counts, against the brief's rule
  on the two logs; the memory folder never listed, globbed or read, its name only in `jq` tests and `grep` patterns
  over the coordinating session's transcript and command files; no other session's folder or transcript touched;
  `find` twice over the coordinating session's scratch, names only, pruning `ckpt` and `reports`; `cd` in 27 commands
  (16 into the repository, 11 into folders of the scratch) and the transcript re-read once per record in 13 loops, as
  it declares; and `wc -c` in five commands (four on named files of the scratch, one on HEAD's commit message read
  through `git cat-file`), where its departures say six. Its other departures (prints of identifiers and clock values
  in its own tool output, cuts before the mask, and two refused commands) are in its report, for the seat to class.
- Its hash abbreviations, 28 distinct, are all the drafts' but one, `674bab2d…caa9`, the message of `f09c89b` (the
  kit's `msg.txt`), which the coordinating session checked against the commit by `shasum` and `cut`.

**Totals:** 86 items (68 CONFIRMED, 16 IMPRECISE, 0 FAIL, 2 NOT CHECKABLE) and 8 observations.

## 1. Dispositions

- **The sixteen IMPRECISE items,** applied, each recounted first; in the checker's words but where a change is named:
  - item 14, the push asks, with "the coordinating session's six closing messages" for its "its six closing messages";
  - item 17, the precheck's output as read, with changes on the coordinating session's recount: the 28 bytes lost from
    line 218 hold the end of one raw's name as well as the Read of RESULTS.md, and the clause stands without brackets
    inside the entry's own;
  - item 18, the precheck's verdict;
  - item 27, the window's quiet on the coordinating session's side;
  - item 31, the commit message's form;
  - item 36, the report check's output as read;
  - item 42, the masked brief's line 76, with a change of form for observation 4: "of the guard words, only the
    campaign folder's name" for its "no guard word but the campaign folder's name", the defining clause beside it;
  - item 47, the guard words in commands;
  - item 50, the write and listing forms, with `tee` added on the coordinating session's recount (in 75008, 75022 and
    75036);
  - items 53 and 55, with observations 2 and 3: the Git clause rewritten on the coordinating session's recount, the
    forms in commands and in the scripts apart, carrying both fixes' facts, with `git push` and `git commit` added to
    the label text (75629);
  - item 71, the call lines' substring check;
  - item 74, the file tools' receipts, with observation 5 and a change of form: "33 with the file's path whole" and
    "two tool errors" for its "each with its file's path whole but two tool errors", the counts beside them kept;
  - item 76, the Read views' guard-class words, with a change of form: the stage name not written out;
  - item 78, the routing log's Read view added;
  - item 85, the message's precheck verdict.
- **The two NOT CHECKABLE items:** 81, the commit's paths, its commit-time count and "Not pushed at commit", is met by
  the gate, the verify and the push question; 83, the entry's next steps, is kept as written.
- **The observations:** 1 is applied in slip (15) and in the account of the calls after the listing, which names the
  three memory calls; 2 and 3 in the Git clause (with items 53 and 55); 4 by a defining clause on the guard words at
  their first use in the six-word sense (with item 42), the precheck's own class named where its count is cited; 5 in
  item 74; 6 in item 17's wording; 7 and 8 need no change.
- **Written after the pass and checked by the coordinating session alone:** the entry's account of the calls after
  record 76404; the entry's values-check line and the message's; the wording of the precheck's guard class and the
  place of the defining clause; and this raw's head.

## 2. The report, as returned

# Blind values-check: the notes entry on `542ae06` and W6, and its commit message (PI date 2026-12-19)

Checked: `checked_entry.md` (199 lines), `checked_msg.txt` (3 lines) and `checked_RESULTS_draft.md`, frozen in `<own>/s2026-12-19/notes10/vc10/`. Placeholders, not judged: `@AFTER@`, `@VC@`, `@VCMSG@`, and the record number after "through record" in the message. A record is a record of `<transcript>` unless it is called n-build's. Each call is cited by its call record, as the entry does.

## Items

1. **Claim:** the frozen copies are the ones the manifest names (`checked_manifest.txt`). **CONFIRMED.** Evidence: `shasum -a 256 -c checked_manifest.txt`, run in the vc10 folder, printed checked_RESULTS_draft.md OK, checked_entry.md OK and checked_msg.txt OK, exit 0.

2. **Claim:** the draft is HEAD's RESULTS.md with the entry inserted after line 23; no line of the entry is over 118 characters; the entry ends with an empty line. **CONFIRMED.** Evidence: `cmp <(git show HEAD:RESULTS.md | sed -n '1,23p'; cat checked_entry.md; git show HEAD:RESULTS.md | sed -n '24,$p') checked_RESULTS_draft.md` reported them equal. The draft has 51,597 lines (51,398 + 199). Line 199 of the entry is empty. `LC_ALL=en_US.UTF-8 grep -c '.\{119,\}'` printed 0. The entry has no tab and no trailing space.

3. **Claim (checked_msg.txt):** the message is ASCII, in 3 lines, with the co-author line last. **CONFIRMED.** Evidence: `wc -l` printed 3. Line 2 is empty and line 3 is the co-author line. `LC_ALL=C grep -c '[^ -~]'` printed 0.

4. Lines 1–3 of checked_entry.md: "PI date 2026-12-19; the seat's read of sitting 1, its section 2 item 8, and item 2 of the PI's routing of it, "Route as given"". **CONFIRMED.** Evidence: line 44 of the seat's raw (`git show HEAD:<raw>`) is section 2 item 8, flag 8's screen. Item 2 of the routing raw's block (its lines 12–58) holds flag 8, and the routing raw holds the PI's words "Route as given".

5. Lines 6–8: "The entry below this one is E3, `f09c89b`'s (… 24–40 at that commit); `542ae06`'s follows it (… 41–276 at `f09c89b`)." **CONFIRMED.** Evidence: in `git show HEAD:RESULTS.md | sed -n`, line 22 is the Log's heading and line 23 is empty. Lines 24–40 are E3, equal by `cmp` to the coordinating session's own fill (`dc516747…264b`). Line 41 is the head of `542ae06`'s entry and line 277 is the next entry's head.

6. Lines 9–12: the two full hashes, `542ae06` on `367f2dc` and `f09c89b` on `542ae06`. **CONFIRMED.** Evidence: `git log --format='%H %P'` on HEAD, `542ae06` and `367f2dc`: HEAD is f09c89b053f9cb08bb467ef7f7e496bb90ac688c. Its one parent is 542ae062a4ea64108e487e9cee28d1fa9d3206a7, whose one parent is `367f2dc`, whose one parent is `9b15b52`.

7. Lines 13–14: the stage at record 74308. **CONFIRMED.** Evidence: stage9_out (result 74309) placed the seven raws and RESULTS.md, each equal by cmp to its source, with the seat's raw in place, and staged nine names by path.

8. Lines 14–17: the gate (74321). **CONFIRMED.** Evidence from gate9_out:
   - GATE PASS on nine paths.
   - RESULTS.md went from 50,809 to 51,381 lines: +236 for the entry, +47 for the close line on `367f2dc`'s entry, +178 for n-build's close line and +111 for the pod session's. The rest equals the parent.
   - 1,724 lines added and 0 removed; every class 0.
   - The message is ASCII, 3 lines, co-author line last; the home-folder prefix count is 0.
   - My own `git diff --numstat 367f2dc 542ae06` with the full pathspec: 9 paths, 1,724 added, 0 removed.

9. Lines 17–20: the commit (74328) and the verify (74335). **CONFIRMED.** Evidence: result 74329 printed "commit exit 0; HEAD 542ae06…". verify9_out:
   - VERIFY PASS; one parent, `367f2dc`, whose parent is `9b15b52`.
   - The nine paths are equal; the message equals msg.txt, with no signature header.
   - 1,724 added, 0 removed; classes 0.
   - Nothing staged, no tracked diff, nothing untracked under results/raw.

10. Lines 20–23: the screen (74359) and the pre-push check (74374). **CONFIRMED.** Evidence: screen9_out shows 1 commit, 9 file-diffs and 1,728 added lines (message included), six classes CLEAR, gitleaks 0 findings and gl5 exit 0. prepush11_out shows PREPUSH PASS with a refspec naming `542ae06`.

11. Lines 23–24: the two notices. **CONFIRMED.** Evidence:
    - landed_nbuild_v1.txt is `b9eb1ffc…9012`, 10 lines, 1,290 bytes.
    - landed_pod_v1.txt is `b3f6112a…3517`, 14 lines, 1,226 bytes.
    - Each is equal by cmp to the `jq -j` message of records 74469 and 74470.
    - Record 74489 printed equality for both.

12. Lines 25–29: the pod session's note (record 74598). **CONFIRMED.** Evidence: I read the note's text, masked. My `cmp` of lines 1215–1325 of `542ae06`'s RESULTS.md (lines 1232–1342 at HEAD) against the pod session's frozen close line (`76f0c1c5…d51b`) found them equal. Its five reports, its stopped pod, the re-touch due by 2026-12-22 and the two slips are as stated.

13. Lines 29–32: n-build's note. **CONFIRMED.** Evidence, record 74598:
    - "Check 3's findings are applied to LOCK-s v1.0's draft".
    - W6's fill "passed read-only on the repository from a preview kit built on 542ae06".
    - The request is to be sent "once W6's entry check, still running, comes back".
    - "Two notes in it": one for the coordinating session (the window records as raws in LOCK-s v1.0's commit) and one for the seat (the item 7 wording).
    - Two slips "to declare in W6's account".

14. Lines 33–35: "asked of the PI in each closing message: `542ae06` alone at records 74593 and 74630; at W6's grant the PI was told no answer was needed until n-build's commit had landed and passed the checks (75338); `542ae06` and `f09c89b` together at 75676, 75972 and 76141". **IMPRECISE.** Evidence: the wrap_up calls are 74588, 74626, 75333, 75671, 75967 and 76136. Their closing texts at 74593 and 74630 ask about `542ae06`, and those at 75676, 75972 and 76141 ask about both commits. The text at 75338 asks nothing: it tells the PI no answer is needed yet. So five of the six closing messages ask. **Fix:** "asked of the PI in five of its six closing messages: `542ae06` alone at records 74593 and 74630, `542ae06` and `f09c89b` together at 75676, 75972 and 76141; the sixth (75338, with W6's window open) asked nothing and told the PI no answer was needed until n-build's commit had landed and passed the checks."

15. Lines 35–36: "No message of the PI's arrives in records 73754 to 76404." **CONFIRMED.** Evidence: `jq` over records 73754–76404 (after a `sed -n` prefilter). The user records are 221 tool results, 4 messages from other sessions (74643, 75342, 75681, 75977), 2 side-session notes (74598, 76145) and 4 compaction summaries. Records of human origin: 0 in the span, 49 in the whole transcript.

16. Lines 37–39: the request (record 74643): 274 lines, 26,595 bytes, `389e99f2…65dd`, equal to its file and to its send (n-build's record 217255, by `jq -j`). **CONFIRMED.** Evidence: the body of 74643 between the cross-session tags is equal by cmp to req_w6_v1.rec. Line 242 of pre6_out reads "the request as sent (its record 217255, by jq -j) = my received copy". Records 74709 and 74716 show it equal to n-build's request files.

17. Lines 39–40: "run at record 74994, its output `a5a6453d…47bd`, 248 lines, read whole". **IMPRECISE.** Evidence:
    - 74994's command ends with `cut -c1-400; echo "(every line, cut at 400)"`.
    - pre6_out has two lines over 400 bytes: line 218 (428 bytes) and line 236 (973 bytes). Both show in 74995 at exactly 400 bytes.
    - Every later part of line 236 appears in 75009, the result of 75008.
    - The last 28 characters of line 218 appear in no record of the span. They are the end of one raw's name and n-build's Read of RESULTS.md at its record 214215, in n-build's list of repository Reads.

    **Fix:** "run at record 74994, its output `a5a6453d…47bd`, 248 lines, read in one listing with each line cut at 400 characters (as the listing said); of its two longer lines, line 236 was read whole at 75008, and line 218 lost its last 28 characters (one Read in n-build's list of repository Reads, RESULTS.md at its record 214215, which its request also names)".

18. Line 40: "read-only, no interpreter: PRECHECK PASS." **IMPRECISE.** Evidence:
    - pre6.sh prints only "ok" and "NO" lines and ends with `echo "PRECHECK DONE"` (its line 243). It never prints PASS.
    - pre6_out has 28 ok lines, 0 NO lines, no PASS word, and its last line is "PRECHECK DONE".
    - "PRECHECK PASS" is the coordinating session's verdict in line 5 of the grant, which also says "written only in my scratch". pre6.sh does write in its own scratch (mkdir; cp into its gl folder; a `git show` into a file).

    **Fix:** "read-only on the repository (written only in its own scratch), no interpreter: 28 checks ok and none NO, its last line "PRECHECK DONE"; PRECHECK PASS is the grant's verdict (its line 5), after the flagged items were read (75008 to 75098)."

19. Lines 40–42: "The kit: 27 OK, the request's 27 hash lines equal to `kit_w6.sha256` (`551a5e71…23c9`). The five scripts, read whole: the repository written only by the place, the gate's `add` and the commit." **CONFIRMED.** Evidence:
    - pre6_out shows 27 OK and the hash lines equal to kit_w6.sha256 (its line 22: `551a5e71…23c9`).
    - Records 74715 and 74730 read fill, screen, place, gate and verify by `cat -n` with no cut; the longest displayed lines are 181 and 140 bytes.
    - pre6_out: place has cp 3, gate has `git add` 1, and `git commit` is in none of the five. The commit is call 4, `git -C "$R" commit --cleanup=verbatim -F …/msg.txt`, at line 88 of the request.

20. Lines 42–46: the inputs, the real inputs, and its own fill. **CONFIRMED.** Evidence, pre6_out:
    - HEAD `542ae06`; tracking ref and ls-remote `367f2dc`; porcelain 34 lines.
    - Neither name at HEAD nor in the tree.
    - E3 17 lines (`dc516747…264b`) and RESULTS_new.md 51,398 lines (`1aeefa23…5321`), each equal by cmp to n-build's preview.
    - The two logs at E2's sha256s (247 and 2 lines); msg.txt 7 lines.

21. Lines 46–48: the screen; "a guard word on one line and the pod's id on one line of `gtime.log`, counted, as in W5's commit"; the progress bar in `gtime.err`. **CONFIRMED.** Evidence:
    - pre6_out: identifier classes 0; the email class 1, in the message (the attribution); a guard word 1 and the pod's id 1 in the log; one clock-like line in the err.
    - Line 30 of the grant reads the err's line as a progress bar's elapsed and remaining time.
    - Line 29 of the grant and line 33 of W5's grant (`<own>/s2026-12-19/w5/grant_w5_v1.txt`) say: "a guard word in 18 files …; the interpreter's name in 12; the pod's id in 17", of the 69 files W5's screen covered (record 75099).

22. Lines 48–50: flag 8's screen (a 0 and b 0 in each log, the wider forms 0), gitleaks 0 and 0, and the logs equal to W4's copies. **CONFIRMED.** Evidence: pre6_out, sections 2 and 3.

23. Lines 50–52: the values-check: 46 items, 41 CONFIRMED and 5 NOT CHECKABLE, 9 observations, the three sha256s, and "its four checkers wrote no file". **CONFIRMED.** Evidence:
    - rep_from_216369.txt: ITEMS at line 3, OBSERVATIONS at line 52; COUNTS at line 64 reads "CONFIRMED 41; IMPRECISE 0; FAIL 0; NOT CHECKABLE 5 (46 items)".
    - The brief is vc_prompt.txt, recomputed as `b348b915…803d`; the dispositions are `56569b80…cf8f` (pre6_out line 91).
    - Line 35 of the grant resolves the two flagged forms: the git write form at 212849, and 215332's tee into process substitutions.

24. Lines 52–53: n-build's account, 716 calls, with three undeclared departures told in the grant. **CONFIRMED.** Evidence: pre6_out and line 37 of the grant give Bash 397, Edit 167, Read 101, Write 34, update_plan 8, Agent 4, wrap_up 3, ToolSearch 1 and SendMessage 1. The grant names the three departures:
    - 211597 and 211630;
    - the prune clauses at 211296, 211842 and 213054;
    - 211504.

25. Lines 54–55: `grant_w6_v1.txt`, `0a2773a2…70b2`, 64 lines, 10,370 bytes, sent equal by cmp (record 75187; the first compare is slip (6)). **CONFIRMED.** Evidence: recomputed by `shasum` and `wc`. The .sent copy and rep6/grant_rec.txt are equal to it. Record 75165's message is equal by cmp. 75181 printed unmasked paths; 75187 printed "EQUAL", masked.

26. Lines 55–57: the grant's terms: five calls in order, each its own, on `542ae06` with PI date 2026-12-19; any FAIL or nonzero exit ends the window, nothing retried; no push or other write in R; no interpreter but `shasum`; nothing on a model, the pod or the volume. **CONFIRMED.** Evidence: the grant's text.

27. Lines 57–58: "on the coordinating session's side no commit, screen, write or push while the window was open". **IMPRECISE.** Evidence: line 62 of the grant reads "no commit, no screen, nothing written in the repository and no push". Between 75165 and 75342 the coordinating session made three edits: 75212 (next_slips.txt, in its scratch), 75306 (the routing log, in memory) and 75326 (MEMORY.md). It made no commit, no screen, no repository write and no push. **Fix:** "on the coordinating session's side no commit, no screen, nothing written in the repository and no push while the window was open".

28. Lines 58–60: the end-notice form, the yes to n-build's FOR YOU note (each record checked at that window's precheck), and line 66 going to the seat in this entry. **CONFIRMED.** Evidence: the grant's text, including "my precheck checks each against its source", and its line 50.

29. Lines 61–64: the end notice (record 75342), HEAD and parent, the name-status, RESULTS.md's blob, E3 at lines 24–40 and line 41. **CONFIRMED.** Evidence:
    - 75342's body is "W6 ended; the last call's exit: 0".
    - Result 75358 shows HEAD `f09c89b` with one parent `542ae06`, and the name-status equal to the expected status, c_ns.txt (`32335bdd…7177`).
    - My own cmp: HEAD:RESULTS.md equals k/RESULTS_new.md (51,398 lines), and lines 24–40 equal k/E3_final.md.

30. Lines 64–65: the two raw blobs at E2's sha256s (`70a3ddaf…58ea`, 247 lines; `2e47f093…8244`, 2 lines). **CONFIRMED.** Evidence: `git show HEAD:<log path> | shasum -a 256` gave both sha256s. The line counts come from pre6_out and the grant; I did not count them.

31. Lines 65–66: "the message the kit's `msg.txt` and one newline (`2e16e134…89ea`, 8 lines)". **IMPRECISE.** Evidence: `git cat-file commit HEAD | sed '1,/^$/d'` gives `674bab2d…caa9`, 7 lines, 911 bytes. That is msg.txt's sha256 (chk_rep6_out line 65: `674bab2d…caa9`, 7 lines, 911 B), so the commit's message is msg.txt byte for byte. c_msg.txt (`2e16e134…89ea`, 8 lines, 912 bytes) is the output of `git log -1 --format=%B` in 75357, which adds one newline. **Fix:** "the message the kit's `msg.txt` byte for byte (7 lines; printed by `git log --format=%B` with one newline added, `2e16e134…89ea`, 8 lines)".

32. Lines 66–68: 266 lines added (17, 2 and 247), none deleted; the porcelain; origin's main; the refs; the reflog; the processes. **CONFIRMED.** Evidence: result 75358; status_pre equals status_after (`fc3b7e06…6816`, 34 lines). My own `git diff --numstat 542ae06 f09c89b` with the full pathspec gave 266 added and 0 removed (see departures).

33. Lines 68–70: the screen of `542ae06..f09c89b` (record 75400). **CONFIRMED.** Evidence: screen_w6c_out shows 1 commit, 3 file-diffs and 274 added lines with the message, six classes CLEAR, gitleaks 0 and gl5 exit 0.

34. Lines 70–72: the pre-push check (75569, `prepush12.sh`, `0abf6028…e764`). **CONFIRMED.** Evidence: prepush12_out shows PREPUSH PASS, two commits linear, screens of `367f2dc..542ae06` and `542ae06..f09c89b`, and a refspec naming `f09c89b`.

35. Lines 73–74: the report (record 75681): 161 lines, 13,519 bytes, `8299ba40…47a4`, equal to its send (n-build's record 217893; record 75715). **CONFIRMED.** Evidence: 75681's body equals rep_w6_rec.txt and rep_w6_sent.txt by cmp, and 75716 printed sent = received.

36. Lines 74–76: "its output `1ec33805…e4b3`, 198 lines, read whole". **IMPRECISE.** Evidence: chk_rep6_out was read in two listings: lines 1–95 at 75764 with `cut -c1-260`, and lines 96–198 at 75770 with `cut -c1-230`. Its lines 86–93 are 316 to 341 bytes long, and each shows in 75765 at exactly 260 bytes. Every other line fits its cap. **Fix:** "its output `1ec33805…e4b3`, 198 lines, read in two listings (75764: lines 1 to 95, cut at 260 characters; 75770: lines 96 to 198, cut at 230), whole but its lines 86 to 93 (section 4's quotes of eight of n-build's commands, 316 to 341 characters, shown cut at 260)".

37. Lines 76–81: the grant's receipt; the five calls; call 1's blanks; the quoted results; the end notice; the commit and the kit files; `verify_w6.sh`; the three items; the two spans. **CONFIRMED.** Evidence from chk_rep6_out:
    - The receipt at 217365 equals the grant.
    - The calls are 217380, 217398, 217416, 217426 and 217437, with only update_plans between them.
    - Each quoted output equals its result but the exit line, which is printed by each call's line 4, `echo "exit $?"`.
    - 217458 equals end_notice_w6.txt.
    - verify_w6.sh is `ef0268b4…ea95`, 36 lines (line 64).
    - Section 4 holds the three items. Span A (216661–217542) has 84 calls; span B (217543–217893) has 26.
    - Call 1's line holds the PI date 2026-12-19 and the base `542ae062…` (report line 17, and a result between records 75700 and 75900).

38. Lines 81–85: the answer (record 75905; `33e62ebe…b0e7`, 43 lines, 5,711 bytes; equal at 75914) and its two observations. **CONFIRMED.** Evidence: 75905's message equals ans_rep_w6_v1.txt and 75914 printed "EQUAL". 75786 shows n-build's records 217822 and 217870 running `git config user.name`.

39. Lines 86–92: line 66 of n-build's close line: the quote; "the abort's wait" is the seat's wording, absent from the block and from the relay to n-build; n-build's own note; the grant; the wording of the pod relay. **CONFIRMED.** Evidence:
    - Line 1119 at HEAD and line 1102 at `542ae06` hold the quote.
    - Lines 60 and 112 of the seat's raw say "the abort's wait".
    - Item 7 of the routing raw's block (its lines 12–58) does not.
    - relay_nb_v1.txt is the block whole, with 0 occurrences; line 58 of relay_pod_v1.txt has it; lines 92–95 of HEAD's RESULTS.md record the pod relay's wording.
    - In 74598 n-build says "my frozen close line on E2 uses the seat's wording for item 7 … It stands as sent".
    - The grant's line 50.

40. Lines 93–100: the brief's identifiers, and n-build's proposal and its sha256s. **CONFIRMED.** Evidence:
    - In vc_prompt.txt the home path is on line 10, and the user's name on lines 4, 5, 10, 12, 16, 31 and 72. The temporary folder and n-build's id are on lines 4, 5, 12, 16, 31 and 72.
    - 75977 says: "place_v2.sh as tested, its three names"; the seven are to go in at LOCK-s v1.0's commit window from its kit; W6's values-check is one raw in v0.1's form, masked by four rules (scratch, repo, home, tmp), each sha256 the unmasked file's.
    - The four sha256s (`b67dca94…ee98`, `314d6cc7…0c13`, `389e99f2…65dd`, `8299ba40…47a4`) are as stated.

41. Lines 100–104: `chk7.sh` (`01b8efd3…60dc`, run at 76027), its output (`4a1bb5fd…6b2a`, 35 lines), 76044 and 76060, and the copies, counts and mask. **CONFIRMED.** Evidence from chk7_out:
    - Each of the seven is at its sha256 and equal to its as-sent and received copies.
    - The brief equals record 215332's prompt and the report equals the hand-back; the dispositions are `56569b80…cf8f`.
    - The replicated mask equals the masked trial, `537ea714…d780`: 97 lines (96 newlines and an unterminated last line), 7 lines changed.

42. Lines 104–105: "leaving none of the identifier classes and no guard word". **IMPRECISE.** Evidence:
    - A bracketed count finds the campaign folder's name plain on line 76 of the masked trial (and of the brief), in its last exclusion.
    - chk7_out line 29 gives the masked brief "guard words 0 … campaign 1". chk7's guard class holds five words and the interpreter's name.
    - This check's brief counts the campaign folder's name among the six guard words, and the entry's own line 125 counts it as a guard word.

    **Fix:** "leaving none of the identifier classes and no guard word but the campaign folder's name, once, on its line 76 (the observation below)".

43. Lines 105–109: the other six files, the size pattern, the one imprecision and the one observation. **CONFIRMED.** Evidence:
    - chk7_out lines 16–22: all classes are 0 in the other six, except that the two requests each show uid command form 1, /private/ 2 and the size pattern 1.
    - Each size-pattern match lies inside a kit sha256 (W5's line 226, W6's line 177).
    - /private/ appears on line 5, and on line 61 (W5) or 51 (W6).
    - The last exclusion on line 76 holds the campaign folder's name.

44. Lines 109–114: the answer (record 76095; `29f09c0d…7bed`, 22 lines, 2,621 bytes; equal at 76110) and n-build's turn note (record 76145). **CONFIRMED.** Evidence: 76095's message equals ans_seven_v1.txt; 76110 printed "EQUAL". Its lines 13, 15 and 20 hold the three asks. 76145 says the figures were re-checked and equal, the repository unchanged (HEAD `f09c89b`), and the kit to be built on the notes commit once it lands.

45. Lines 115–120: the tools; 220 calls by tool; ToolSearch; ReadNotifications; four compactions. **CONFIRMED.** Evidence:
    - `jq` over 73754–76404 gives 220 calls, the first at 73759 and the last at 76393: Bash 126, Read 29, Edit 20, Write 15, update_plan 14, wrap_up 6, SendMessage 5, ToolSearch 3, ReadNotifications 2.
    - ToolSearch ran at 74454, 75159 and 75891, each `select:SendMessage`, after the compactions at 74007, 74858 and 75410.
    - ReadNotifications ran at 75501 and 75586, each "No queued notifications."
    - Compaction boundaries: 74007, 74858, 75410 and 76219.
    - mycmds11/cls12/prints13 differ from mycmds10/cls11/prints12 only in the folder and the numbered output names (`diff` after renaming: 0 lines each).

46. Lines 120–125: what the calls ran, and "No interpreter." **CONFIRMED.** Evidence: none of the 126 command texts holds the five guard words or the interpreter's name (bracketed counts: 0). None of the 20 scripts run or written in the span calls an interpreter at a command position (0 each). The calls' descriptions match the run list.

47. Lines 124–126: "No guard word plain in a command but item 3's pathspec and the unit raws' two exclusions (74781, 75357, 76044, 76060, 76162)." **IMPRECISE.** Evidence: counting per command text, the campaign folder's name appears plain only in pathspec exclusions:
    - the data-folder exclusion in 74781, 75357 and 76162, beside item 3's two exclusions;
    - the first raws exclusion in all five.

    Item 3's own two exclusions hold no guard word (the brief: "item 3's pathspec, the campaign's exclusion and the unit's stage-name exclusions"). **Fix:** "No guard word plain in a command but the campaign folder's name in pathspec exclusions: the campaign's exclusion beside item 3's pathspec (74781, 75357, 76162) and the first of the unit raws' two exclusions (those three, 76044 and 76060); item 3's own two exclusions hold none."

48. Lines 126–130: `cd` in 19 commands, with their targets and forms. **CONFIRMED.** Evidence: in the per-call texts, 73759 has `( cd "$Y"` (the notes-9 folder, running prints12.sh) and 74708 has `( cd "$W"` (n-build's kit folder, running `shasum -c`). 76060, 76162 and 76388 use `{ cd "$R"` piped to the mask; 76294 uses `{ cd "$S0/s2026-12-19"`. The other 13 use `cd "$R" || exit 1` at the top level.

49. Lines 130–131: `mkdir` in 74109 and 74708 and in six scripts, each in its own scratch. **CONFIRMED.** Evidence: 74109 runs `mkdir -p "$W"` (W is the notes-9 msgcheck folder) and 74708 runs `mkdir -p "$V"` (V is its w6 folder). The six scripts are cls11, screen_notes9, pre6, screen_w6c, chk_rep6 and chk7.

50. Lines 131–133: "(their names only as pattern or label text: 73809, 73865, 75629)". **IMPRECISE.** Evidence: whole-word bracketed greps over the 126 texts:
    - rm: 73809, 75008, 75022, 75036, 75629, 75785
    - mv: 73809, 75008, 75022, 75036, 75785
    - cp: 74163, 75008, 75022, 75036, 75050, 75629, 75785
    - touch: 73809, 74395, 75008, 75022, 75036
    - ln: 75036
    - find: 73809, 73865
    - stat: 73809
    - chmod, du, df and long listings: none.

    Every one is pattern or label text; none sits at a command position. **Fix:** "(their names only as pattern or label text: 73809, 73865, 74163, 74395, 75008, 75022, 75036, 75050, 75629, 75785)".

51. Lines 133–134: `cp` into its own scratch (`build9.sh`, `pre6.sh`) and the stage script's placing of the eight files. **CONFIRMED.** Evidence: build9.sh line 36 runs `cp RESULTS.md "$D/R_base.md"`, and pre6.sh line 139 copies into its gl/text folder. stage9.sh lines 18–19 place the seven raws and RESULTS.md, and its line 22 runs `git add`.

52. Lines 134–135: the add by path, the commit, no push, and `ls-remote` in one command and in the precheck and pre-push scripts. **CONFIRMED.** Evidence: the commit ran at 74328 (`git commit -q`). No `git push` appears at a command position (only as label text at 75629; observation 2). `ls-remote` is in 75357, pre6.sh, prepush11.sh and prepush12.sh; cls11.sh holds it only as a pattern.

53. Line 136: "`ls-files` with item 3's pathspec". **IMPRECISE.** Evidence: the one form with item 3's pathspec is `build9.sh` line 30. stage9.sh uses `--error-unmatch` on named paths. The span's one command with `ls-files` is 76060: `git ls-files -- results/raw` twice bare and twice with the unit raws' two exclusions, without item 3's pathspec (slip (9)). **Fix:** "`ls-files` (with item 3's pathspec in `build9.sh`; by path with `--error-unmatch` in the stage script; in one command, 76060, over `results/raw`, slip (9))".

54. Lines 136–138: the other read forms. **CONFIRMED.** Evidence:
    - show: 74417, 74432, 74781, 75357, 76162, 76187, 76209, 76367, 76388, 76393
    - rev-parse: 74328, 74417, 74766, 75357
    - log: 75357, 76388
    - hash-object, show --name-status, rev-list --count, reflog, for-each-ref and diff --numstat: 75357
    - status --porcelain: 74417, 75357
    - show --name-only: 74781
    - diff --name-only: 74766

55. Line 138: "one content search, `git grep -l` over `results/raw` (76044, slip (9))". **IMPRECISE.** Evidence: pre6.sh line 76, run at 74994, loops `git grep -l -F` at HEAD over the two logs' full sha256s. It uses `-- .` with item 3's exclusions and the campaign's and unit's exclusions. Each search found only W4's windows raw (pre6_out lines 38–39). That makes two content searches by script beside 76044's. **Fix:** "content searches: the precheck script's two `git grep -l -F` at HEAD (the two logs' sha256s, under item 3's pathspec with the campaign's and the unit's exclusions; each found only W4's windows raw) and one in a command, `git grep -l` over `results/raw` (76044, slip (9))".

56. Lines 138–139: "`git config` and `git grep` elsewhere only as label text (75856, 76060)". **CONFIRMED** for the commands. Evidence: 75856 has the echo label "the two git config calls' git words", and 76060 has git grep only in a label. For the scripts, see observation 3.

57. Lines 139–141: its own transcript in 37 commands, n-build's in 13, n-build's scratch in 29, every redirect into its own `w6` folder. **CONFIRMED.** Evidence: the classes of cls12, and ex10's redirect list for the 29 commands.

58. Lines 141–142: the memory folder by file tools (Read 19, Edit 10) and by Bash twice. **CONFIRMED.** Evidence: mycmds11 shows Read 19 (MEMORY.md 4, the routing log 15) and Edit 10 (4 and 6). Bash touched the folder at 74496 and 74531.

59. Slip (1), lines 143–145. **CONFIRMED.** Evidence, counted with the environment's values: 74496 and 74531 each hold the project folder's name followed by the memory folder once. 74178 holds the first name once, in lower case, in a name-class pattern.

60. Slip (2), lines 145–146. **CONFIRMED.** Evidence: ex10's and ex10b's fixed-string counts (not printed) find the pod session's id prefix once and a seven-character piece of n-build's id once in 74163.

61. Slip (3), lines 147–148. **CONFIRMED.** Evidence: 74496 is a line count of the routing log and the index by explicit path; 74531 is a `grep` of the routing log's headings.

62. Slip (4), lines 148–150. **CONFIRMED.** Evidence: ex10 finds three commands with no mask in their text, 74328, 74496 and 74531; result 74329 printed the exit and HEAD's hash.

63. Slip (5), lines 150–152. **CONFIRMED.** Evidence, prints13_out:
    - 73815's result holds the W1d probe's clock line, two process-listing lines and a record's time stamp. 74246's search shows they came from 72159's result.
    - 74225's result holds the hour and minute of a time stamp after its T.

64. Slip (6), lines 152–154. **CONFIRMED.** Evidence: prints13_out shows 75181's result with the user's name twice, two unmasked roots and two UUIDs; 75187 printed "EQUAL", masked.

65. Slip (7), lines 155–157. **CONFIRMED.** Evidence:
    - Of the 22 commands with cut, head or tail, the 11 named hold output caps their output does not state. Examples: 73815's `cut -c1-80/150/160/170` and `head -n 4/8`; 74417's `cut -c1-40` before the mask on line 419 of RESULTS.md at `367f2dc`.
    - The other 11 cut only values: sha256 abbreviations, a first tool-use id, a last record, a last byte.
    - 76171 printed "head: illegal line count -- 0".

66. Slip (8), lines 157–159. **CONFIRMED.** Evidence: 75036's result redoes the classes on the command text alone: 397 commands; mv at 211736 and 216587; cp in 11; cd 104 times in 101 commands; "only now 209822 214127". Line 39 of the grant uses the redo's counts: mv twice, cp in 11, cd 104 times plus one label, 105 in all.

67. Slip (9), lines 159–163. **CONFIRMED.** Evidence: 76044 runs `git -C "$R" grep -l -F` for item 3's exclusion text over `results/raw` with the unit raws' two exclusions. 76060's names-only test printed 1,312 names, 44 with the unit pattern, 1,268 after the exclusions and 0 unit raws (76061).

68. Slip (10), lines 163–164. **CONFIRMED.** Evidence: 74417's text has `"$C:RESULTS.md` and `"$C:results/raw/$p`, and its result has 16 abbreviations of the empty input's sha256. 74432 uses `${C}:results/raw/${p}`, and its result has none.

69. Slip (11), line 165. **CONFIRMED.** Evidence: 74163 runs `ls "$Y"/abbrev* "$Y"/*_abbr* 2>/dev/null`. Result 74172 is zsh's "no matches found:" with the path in masked form.

70. Slip (12), lines 165–167. **CONFIRMED.** Evidence: 75505, the result of 75502, reads "jq: error (at <stdin>:217458): number (0) and object … cannot be added". 75523 re-runs the listing "with the counter fixed".

71. Slip (13), lines 167–169: "checked again by substring (75807), each found". **IMPRECISE.** Evidence: chk_rep6_out lines 19–27 give "lines 1-3 found whole in the request: 0 of 3" for each call. 75816, the result of 75807, shows:
    - each call's lines 1–2 equal to the request's lines 51–52 with their indent removed ("yyyyy");
    - calls 2 to 5 each "inside item N whole";
    - call 1 "NOT whole inside item 1", because its two blanks hold the PI date and the base (report line 17).

    **Fix:** "checked again by substring (75807): each call's first two lines the request's lines 51–52 without their indent, and each call's own line inside its item whole but call 1's, whose two blanks hold the granted PI date and base".

72. Slip (14), lines 169–170. **CONFIRMED.** Evidence: 74101 says "the file had been modified on disk since you last read it". 74118 finds the Write at 72325 and the Edits at 72678 and 74100. 74124 reads "EQUAL: the file = the Write of record 72325 with the Edits of records 72678 and 74100 applied".

73. Slip (15), lines 170–173. **CONFIRMED.** Evidence:
    - The routing log's Edits at 75949 and 76120 say "The PI's "Tool loaded."".
    - Record 74457, a request record after the load at 74454, holds the text once; so do the records after the loads at 75159 and 75891 (75161, 75893).
    - HEAD's RESULTS.md and the files of the five sent messages hold none.
    - The memory was corrected at 77199, 77209 and 77226 (observation 1).

74. Lines 174–175: "the Write (15) and Edit (20) receipts, each with its file's path whole". **IMPRECISE.** Evidence: of the receipts, 14 Writes and 19 Edits hold the path. The other two are tool errors with no path:
    - 74960: "File has not been read yet. Read it first before writing to it." This was a Write of pre6.sh after the compaction at 74858; a Read at 74973 and the Write at 74978 followed.
    - 74550: "String to replace not found in file." This was an Edit of the routing log; 74570 followed.

    **Fix:** "the Write (15) and Edit (20) receipts, each with its file's path whole but two tool errors, which hold none (74960, a Write of `pre6.sh` refused as the file had not been read since the compaction at 74858, written at 74978 after a Read; 74550, an Edit of the routing log whose old string was not found, followed by 74570)".

75. Lines 175–177: the co-author address in one Edit receipt; the five SendMessage receipts; the cmp line of slip (6). **CONFIRMED.** Evidence: prints13_out shows one Edit receipt with the address, and each SendMessage result with a UUID and a local id. 74470's result holds one guard word, the pod session's title.

76. Lines 177–182: "(74512, a guard word once; 74535, the campaign's name twice; 75219, … the unit's name twice and the campaign's name four times; 75237, … the unit's name twice; …; 75281, the campaign's name once) … (76330: the unit's name twice and the campaign's once, in its pathspec forms)". **IMPRECISE.** Evidence: bracketed counts on the results give the following.

    | Result of | Campaign folder's name | Stage name Q-F3 | Interpreter's name |
    |---|---|---|---|
    | 74535 | 0 | 2 | 0 |
    | 75219 | 2 | 4 | 4 |
    | 75237 | 2 | 0 | 6 |
    | 75281 | 0 | 1 | 0 |
    | 76330 | 2 | 1 | 0 |

    The counts are right, but here "the unit's name" is the campaign folder's name (the sixth guard word) and "the campaign's name" is the stage name. At line 109 the entry calls the folder's name "the campaign's plain name". **Fix:** "(74512, a guard word once; 74535, the stage name Q-F3 twice; 75219, the interpreter's name four times, the campaign folder's name twice and the stage name four times; 75237, the interpreter's name six times and the campaign folder's name twice; 75250, the interpreter's name five times; 75281, the stage name once) … (76330: the campaign folder's name twice and the stage name once, in its pathspec forms)".

77. Lines 182–184: clock-shaped text. **CONFIRMED.** Evidence: 75238, the result of 75237, has five clock-shaped lines. prints13_out's clock class appears only in 73779 (raw-line citations), 73815, 74225 and that one Read view.

78. Lines 184–186: "Pattern text, not identifiers: … in nine Bash results (…) and in the Read views of `mycmds10.sh`, `cls11.sh` and `prints12.sh`". **IMPRECISE.** Evidence: prints13_out shows one root hit among the memory Read views. It is 75237's view (75238), a form note in the log quoting the home and temporary-folder path patterns; the list omits it. **Fix:** append ", and in the routing log's Read view at 75237 (a form note in the log quoting the home and temporary-folder path patterns)".

79. Lines 186–188: the address in 73997, 74730, 74766 and the Read view of `build9.sh`, and the process listings. **CONFIRMED.** Evidence: the no-reply class in prints13_out. pre6_out and 75358 show two of the PI's editor's helper processes and no other interpreter.

80. Line 192: "The coordinating session ran nothing on a model." **CONFIRMED.** Evidence: item 46's counts.

81. Lines 191–193 and the last three sentences of line 1 of checked_msg.txt: what is committed by path, the commit-time count of the home-folder prefix, and "Not pushed at commit". **NOT CHECKABLE**: the commit is not made yet. As of now origin's tracking ref is `367f2dc`, so neither `542ae06` nor `f09c89b` is pushed.

82. Lines 194–198, the facts the Next section rests on: "by `place_v2.sh` as tested", "placed untracked for the seat's read", "by D_s 2026-12-31", "with the seven window records from its kit as agreed". **CONFIRMED.** Evidence: lines 10, 61 and 108 of the seat's raw (D_s 2026-12-31; placed untracked for the seat's read; one commit after the read). 75977 says "place_v2.sh as tested". 76095 accepts the proposal.

83. Lines 194–198, the future steps (the request, precheck and grant, the commit window, the launch set, the sitting request, the price to the PI first). **NOT CHECKABLE** (future).

84. Line 1 of checked_msg.txt: its account of `542ae06`'s checks, the notices and notes, the push asked with no word in the span, the close check, both screens, PREPUSH PASS, the report check (0 FAIL, 0 IMPRECISE), line 66, and the seven checked with one imprecision and one observation and the proposal accepted. **CONFIRMED.** Evidence: items 7–16 and 29–44.

85. Line 1 of checked_msg.txt: "W6's precheck (PRECHECK PASS)". **IMPRECISE.** Evidence: item 18. **Fix:** "W6's precheck (every check ok; PRECHECK PASS by its grant)".

86. The 30 distinct sha256 abbreviations in the entry, and the line and byte counts given with them. **CONFIRMED.** Evidence:
    - The coordinating session's own files were recomputed with `shasum -a 256 | cut -c1-8` and `cut -c61-64`, with `wc`.
    - The two log blobs were checked with `git show HEAD:<path> | shasum -a 256`.
    - n-build's three (kit_w6.sha256, the dispositions, verify_w6.sh) were checked through pre6_out lines 22 and 91 and chk_rep6_out line 64.
    - Every one matches.

## Observations

1. Slip (15)'s "corrected in memory" rests on records 77199 (an Edit of the routing log), 77209 (a new memory note) and 77226 (an Edit of the index). All three come after the account's span and after this check's launch (77032). When the frozen copies were built (77008), the log still held the misattribution. The `@AFTER@` account may want to name the three calls.
2. "git push" and "git commit" occur as label text in one command, 75629, an echo of counts over n-build's window commands. The Git clause names only `git config` and `git grep` as label text.
3. The scripts run in the span used git read forms the clause does not list:
   - `cat-file -e` and `cat-file commit`
   - `check-attr -a`
   - `config --get` of core.hooksPath and commit.gpgsign
   - `diff --cached`, `--quiet` and `--name-status`
   - `rev-list --parents` and `--merges`
   - `rev-parse --verify`
   - `stash list`

   So "git config … only as label text" holds for the commands but not for the precheck and pre-push scripts. Scoping the list to commands, with `build9.sh`'s `ls-files` named as the script form, would make it exact.
4. The entry's guard-class words shift:
   - "Guard word" means the five words alone at lines 47, 105 and 177, but takes in the campaign folder's name at line 125.
   - "The campaign's name" is the folder's name at line 109 but the stage name at lines 177–182, where the folder's name is "the unit's name".

   This check's brief counts the folder's name as the sixth guard word. Items 42, 47 and 76 come from this; one defining clause would settle all three.
5. Two file-tool errors in the span go unnamed in the account: 74550 and 74960. Item 74's fix names them.
6. Item 17 is a point of form, not a hidden fact. The unshown part of pre6_out's line 218 names n-build's Read of RESULTS.md at its record 214215. n-build's request lists that Read itself (record 74643, shown again at 74948).
7. The lines item 36 names (chk_rep6_out lines 86–93) quote n-build's commands named in the report's three items. Most of those commands appear in the results of the precheck's flag inspections (75008 to 75050).
8. The entry cites each call by its call record: for example 74470 for the notice whose receipt is record 74473, and 75715 for the compare whose result is 75716. It does so consistently.

## My own departures

- **The transcript.** About 80 commands read `<transcript>`, each after a `sed -n` range or a `/usr/bin/grep -F` prefilter. They printed counts, record numbers and masked excerpts.
  - 13 of them looped over record numbers with one `sed -n` per record, re-reading the file, against the no-loop form.
  - Two `grep -F` prefilters ran over the whole file and printed record numbers only.
  - Records after the span, through the file's end (records after this check's launch included), were read for slip (15).
- **My own transcript.** I read it in 3 commands, after a `grep -F` prefilter, to count this section's calls. It sits in the coordinating session's subagents folder; I reached it by a glob with the id's first character bracketed.
- **Git forms without item 3's pathspec**, each on named revisions or one named file outside data/:
  - `git log --format='%H %P'` and `git rev-parse` on HEAD, `542ae06`, `367f2dc` and origin's tracking ref;
  - `git show <rev>:RESULTS.md` into `wc`, `sed -n` or `cmp`;
  - `git show HEAD:<raw>` for the seat's raw and the routing raw;
  - `git show HEAD:<log path> | shasum -a 256` for the two logs;
  - `git cat-file commit HEAD | sed '1,/^$/d'` into `cmp`, `wc` and `shasum` (6 commands);
  - `git log -1 --format=%B HEAD` into `cmp`.
- **Git forms with the full pathspec.** `git show --name-status --format= HEAD`, and two `git diff --numstat` (`367f2dc..542ae06` and `542ae06..f09c89b`). The second printed the two logs' added-line counts, 2 and 247, against the two-logs rule. The campaign folder's name was typed plain only in these three pathspecs. No git write, no ls-remote, no fetch, no network.
- **cd:** 16 commands into the repository and 11 into folders of `<own>` (the vc10 folder; the per-call folder three times; the notes9, commit9 and w6 folders in subshells; the w5 folder; the date folder).
- **Sizes and counts.**
  - `wc -c` on named files of `<own>` in 6 commands: the brief, the entry, the notices, the grant and others. The brief's size served no claim.
  - `wc -l`, `awk` line lengths and `grep -c` counts on many files of `<own>`; `tail -c 1` or `od` on two.
- **Listings.** Names-only `ls` of folders of `<own>` in 10 commands. Names-only `find` of `<own>` twice, pruning ckpt and reports.
- **Output that printed what it should not have** (none of it is repeated here):
  - two grep error lines showing this session's scratch path unmasked, with the user's name and this session's id, from a file looked for in the wrong folder;
  - one listing that cut the receipts' heads by `jq` before the mask, printing a nine-character piece of the user's name, within the project folder's name, on 9 lines;
  - one read of prints13_out.txt that printed the clock values it quotes (slip (5)'s);
  - 75008's command text, printed with the user's name in a bracketed pattern.
  - Before my compaction: the checkpoint family's name in two outputs (the pod session's title); the pod's id once; two tool-use ids; the user's name in a bracketed case-class pattern (74929's result); n-build's id prefix in bracketed form (pre6.sh lines 12–14); id-prefix pieces in a quote of 74163.
- **Cuts before the mask.** About 20 commands took context windows by `grep -o` or `jq` `match`, and 12 used `jq` slices, before the mask. One early listing (records 74300 to 74380) was cut by `jq` before the mask. Only the receipts listing above cut an identifier short of the mask.
- **Refusals.**
  - One command was refused by the app's safety check, which read a pattern naming the remove command as a removal. Nothing ran; I re-ran it with bracketed patterns.
  - One `head -n 0` was refused; it did nothing.
- **Other.**
  - About 10 commands sent output to the null device; no file was written.
  - One output (the abbreviation table, whole) was persisted by the harness; I did not open the persisted file.
  - 5 Read calls, all on files of `<own>`.
  - About 180 Bash calls in all.

## Tallies

- Items: 86 (CONFIRMED 68, IMPRECISE 16, FAIL 0, NOT CHECKABLE 2).
- Observations: 8.
