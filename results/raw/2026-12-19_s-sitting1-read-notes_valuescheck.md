# Values-check: the coordinating session's notes on the PI's routing of the seat's read of sitting 1

2026-12-19. Code (the coordinating session). The blind values-check of its notes on the PI's routing of the seat's
read of sitting 1, of W3 and of `367f2dc` (PI date 2026-12-19), as returned, with every disposition.

**What was checked.** One blind pass by a subagent, over these drafts and copies:
- the entry's draft (sha256 `21eb64ed…7ee7`, 134 lines);
- the coordinating session's close line on `367f2dc`'s entry (`63ab78cc…5e7a`, 47 lines);
- the commit message's draft (`fb21b14c…c8ed`, 3 lines);
- the routing raw (`f8414ee2…f18f`, 65 lines);
- the five window reports, as raws: W1b's (`b12e9d33…507e`, 89 lines, its line 5 masked), W1c's (`4ba45a97…4e67`,
  81 lines), W1d's (`09eea9d7…d54e`, 88 lines), W1e's (`b9a7a7cf…88fc`, 200 lines) and the bundle window's
  (`f98306ba…d352`, 75 lines);
- the two close lines on E2, n-build's (`ecfd1c12…b90f`, 178 lines) and the pod session's (`76f0c1c5…d51b`,
  111 lines);
- their placement in a draft of the new `RESULTS.md` on `367f2dc` (`de5235f5…fead`, 51,279 lines).

No window was open on the laptop during the pass: none was granted, and neither n-build nor the pod session asked
for one; the pod stayed EXITED, as since 2026-12-18 (the pod session's note of record 73058 reported its log of its
frozen close line). The coordinating session's own calls between the `Agent` call (its transcript's record 72792)
and the hand-back's delivery (record 73106) were 15, in records 72807 to 72925: six `Read`s of `367f2dc`'s commit
scripts as models (`common8.sh`, `stage8.sh`, `gate8.sh`, `verify8.sh`, `screen_notes8.sh` and `prepush10.sh`), six
`Write`s of this commit's (`common9.sh`, `stage9.sh`, `gate9.sh`, `verify9.sh`, `screen_notes9.sh` and
`prepush11.sh`), two `Bash` commands (a syntax check of the six, and a read of the account of the calls after the
listing in `367f2dc`'s entry) and one wrap-up. They ran no interpreter and no git write. Their departures (the
campaign folder's and the unit's names in the pathspec forms of two Read views, `common8.sh`'s and
`prepush10.sh`'s, and the interpreter's name twice in `screen_notes8.sh`'s) are in the entry's account of the calls
after record 72083, with the rest.

**The checker's brief** was a file in the coordinating session's scratch folder (sha256 `e62b11ee…580e`, 111 lines),
named by its path in the `Agent` call's prompt (`f674ec9e…e335`, 9 lines, equal by `cmp` to the call's input as the
transcript records it, its record 72792, with the file's last newline added), with its main bars restated; the
manifest the prompt named lists the twelve frozen copies. The subagent read the brief whole first (its view equal
to the file), then confirmed the twelve copies' sha256s by `shasum -c` over the manifest, in its first command.
Neither the prompt nor the brief is committed: the prompt names the brief's path in full, and the brief names a
session id's prefix, bracketed. The brief:
- named the texts and their placement (the entry after line 23 of HEAD's RESULTS.md, the close line after line 417,
  the last text line of `367f2dc`'s entry, and the two close lines on E2 after line 753, E2's last text line,
  n-build's first); the five window reports, to be checked as the reports the entry says they are, against the
  messages that delivered them, the sha256s `367f2dc`'s entry cites and, for W1b's, its one changed line; the two
  close lines, as the files their sessions' messages name; and what the commit is to carry, nine paths, with
  nothing untracked under `results/raw/` after it; and told the checker that the entry's values-check line and its
  account of the calls after record 72083, and the message's values-check part and its record number, come after
  its check;
- named the sources: the repository at `367f2dc` (RESULTS.md's entries `367f2dc`'s, E2, E1 and `979b258`'s; the
  raws `367f2dc` committed; the seat's raw, untracked, with its sections' lines; the seat's raws of 2026-12-11 and
  2026-12-12, and the four routing raws of those dates for the routing raw's form; and the list of record v2); the
  PI's two records since record 70307, with the routing's extraction; the relays, the answers and the notice, with
  the coordinating session's copies, and the other sessions' messages, the five reports' deliveries among them; the
  coordinating session's checks, as tool calls and as files in its scratch, with the commit, verify, screen and
  pre-push check of `367f2dc` and push #45; the build, with its table of hash abbreviations, whose `pod` and
  `nbuild` rows stand for files in other sessions' scratch, to be checked through the coordinating session's own
  tool calls and the senders' messages, the files never opened; the listing of its own tool calls from record 70307
  through 72083, with its table of command texts, unmasked, to be printed from only as a finding needs, its classes
  of command lines and the screen of every result in that span; and the screen records the texts cite, to be counted
  and compared in the shell, no matched string printed;
- told the checker that the transcript's compaction summaries are not sources, that the persisted tool-output files
  are not to be opened, and that a record's UTC date may fall on the day before or after its PI date;
- named what to check, at least, by subject;
- quoted the list of record v2's items 1–5 verbatim, from `2026-11-10_list-of-record-v2_design-to-code_answers.md`
  (its lines 18–22);
- allowed the text class (`awk`, `sed`, `grep` and `jq`) and `shasum`, the text class over the transcript only after
  a prefilter, and barred any other interpreter, the lab's by its description; barred any write and any redirect into
  a file, any run of the coordinating session's scripts, any network, and an interpreter's name written plain in a
  command; identifiers typed plain, and patterns unbracketed, in scans too; a whole-tree `git status` and any content
  search over the tree; anything under `data/*/ckpt`, `data/*/reports` or the campaign folder, and the Q-F3 raws; the
  memory folder, other sessions' folders and transcripts, the side-session notes folder and the app's own folder;
  guard words in any command text, and any path holding a guard word as an argument; item 8's folder's name, its
  parent's and any piece of its path; the campaign folder's plain name anywhere but in a pathspec; time-ordered and
  long listings, `stat`, `du` and sizes but on one named file of the scratch where a claim needs it, as a departure,
  an unpruned `find`, and `git ls-tree` but with `--name-only` or `--object-only`; an output cap not stated in a line
  of the output, and a cut before the mask; and opening, counting or hashing any file named `gtime.log` or
  `gtime.err`;
- set item 3's pathspec, with the campaign folder's exclusion and the unit's stage-name exclusions written plain, on
  every git command over the tree or a range;
- barred from the report local paths, session ids, the pod's id, the user's name, any email address or email domain,
  any address or port, the volume's host name, clock times, money figures, guard words, the checkpoint family's name
  and the interpreter's name; and kept NOT CHECKABLE for claims that no tool can check before the commit.

**The report** is in §2, extracted verbatim by `jq -r` from the subagent's hand-back call, its record 746 of the 747
in its own transcript (the report came back through the harness's hand-back call, not as a text message), byte for
byte, with no mask: 281 lines (the message's 280 newlines, its last line ended by the newline `jq -r` adds; sha256
`9b93ee5c…d21e`).
- It is equal by `cmp` to the hand-back as the coordinating session's transcript records it, in each of its two
  copies there (the queued message and the record that delivered it, its records 73103 and 73106), with the
  harness's two-space indent stripped; the harness's frame surrounds it there.
- It names no local root, session id, user name, email address or domain, IP address, clock time, money figure,
  guard word, interpreter's name or the pod's id, and holds no dollar sign and no tab. Its `<repo>`, `<own>` and
  `<transcript>` are the repository, the coordinating session's scratch and its transcript.
- Its tool calls, by a count of distinct tool-use ids in its transcript: 147 `Bash`, 18 `Read` (the brief; the
  entry's, the close line's and the message's drafts twice each, its context having been compacted once; the routing
  raw and the two close lines on E2 once each; the seat's raw three times, whole and in two ranges; three of the
  listing's outputs; and the two relay files) and the hand-back. Its departures give 144 `Bash`, the count its own
  145th command printed, before its last three. Its transcript holds one compaction (its record 452).
- Its commands, screened by the coordinating session after the pass: no redirect into a file (its `>` signs are
  `sed` replacement text, `awk` comparisons and two redirects to the null device); `cp`, `mv`, `rm`, `mkdir`,
  `touch`, `tee`, `chmod` and `ln` at no command position; git in read forms only (`show`, `status`, `rev-parse`,
  `cat-file`, `ls-files`, `diff`, `log`), `add` only as label and pattern text in a `grep` of a stage script; no
  network call (`ssh` only inside a `jq` pattern); none of the coordinating session's scripts run (four commands name
  them, as text to read); five guard words and the interpreter's name plain in one command, a `jq` pattern over its
  own calls, as it declares; the campaign folder's name in seven commands, once in item 3's pathspec and in six
  outside it, and the unit's name outside the pathspec in twelve, as it declares; and the held logs' names once,
  among its existence probes of repository paths by `git cat-file -e`, the files not opened.
- Its hash abbreviations, 24 distinct, are all the drafts' but two, the seat's raws of 2026-12-11 on step 8's block
  (`2dab2305…a4ed`) and of 2026-12-12 on the kit (`ca974ba2…f204`), which the coordinating session checked against
  the committed raws by `shasum` and `cut`.

**Totals:** 52 items (33 CONFIRMED, 14 IMPRECISE, 1 FAIL, 4 NOT CHECKABLE) and 6 observations.

## 1. Dispositions

- **The FAIL item, 31** (slip (1)'s plain names), applied, recounted by the coordinating session first, with two
  additions on its recount: the other alternatives of 70441's pattern (a mask's label and command words), and
  70447's label beside its pattern.
- **The fourteen IMPRECISE items,** applied, each recounted first; in the checker's words but where a change is
  named:
  - item 8, the routing raw's form, after the raw of 2026-12-11 on LOCK-s v0.1's close read;
  - item 9, the block against the seat's §9, with two changes of form: item 2's additions given in words where the
    checker quotes the block, and "the note that opens the seat's §9" for its "§9's opening note";
  - item 12, item 10's reading in the relays bullet, with a change of form: the seat's read of origin at
    `979b258` in brackets at its end;
  - item 14, n-build's file's path in its scratch;
  - item 16, "rel/TAU" three times in two lines, with observation 4 beside it;
  - item 17, n-build's anchors, with additions on the coordinating session's recount: E2:704–744 and E1:964–988
    each span its entry's departures section, and raw12's lines 37 and 60, which n-build's lines 94 and 97 cite,
    hold what they cite;
  - item 23, the report as sent, without the fix's last clause ("nothing has asked it kept after"), a claim over
    every later message, which the entry does not need;
  - item 27, `cd` in 27 commands;
  - item 28, the words that stand as pattern or label text, with a change of form: "rm" and "mv" placed beside
    70535;
  - item 29, the git forms;
  - item 33, the results naming identifiers, with additions on the coordinating session's recount: the pod's id
    counted in each of its three Read views (three, two and one); observations 2 and 3 beside it, to which the
    recount adds the unit's name twice in `common8.sh`'s view and gives 71407's four as the campaign's name in
    capitals; and the build script named by its file;
  - item 34, the routing log's Read view (71137) in place of the memory files, the frontmatter times placed with
    item 33;
  - item 43, the close line's dash;
  - item 46, the close line's list of the seat's form notes.
- **The four NOT CHECKABLE items:** 20, the precheck of n-build's next window, is met at that window; 36, the
  commit-time count, by the gate; 38, the push, by the verify and the push question; and 39, the entry's "Next", is
  kept as written, the checker finding it agrees with the seat's §8, the block's items 5–7 and the answer to
  n-build.
- **The observations:** 1 is applied in the relays bullet, as a departure for the seat; 2 and 3 in the bullet on
  results naming identifiers (with item 33); 4 in n-build's close-line bullet (with item 16); 5 in slip (2); and 6 in
  the account of the calls after the listing.
- **Written after the pass and checked by the coordinating session alone:** the entry's account of the calls after
  record 72083; the entry's values-check line and the message's; and this raw's head.

## 2. The report, as returned

# Values-check: the coordinating session's notes on the PI's routing of 2026-12-19 (blind checker's report)

Roots: `<repo>` (HEAD `367f2dc`, one parent `9b15b52`; origin's main `367f2dc`), `<own>` (the coordinating session's scratch), `<transcript>` (its transcript; "record N" is its line N). Placeholders (@VC@, @AFTER@, @VCMSG@, the record number after "through record") are not findings. Anchors in the R-form appear only where quoted from the checked texts.

## Items

1. **The frozen copies against `checked_manifest.txt`.** CONFIRMED. `shasum -a 256 -c checked_manifest.txt`, run from the frozen copies' folder: 12 lines, each OK, exit 0. No mismatch.

2. `checked_entry.md` lines 8–12: "`367f2dc` was committed at record 70652 on `9b15b52`, then verified, screened and pre-push checked (records 70657, 70677, 70684). On the PI's word the pre-push check was run again (record 70904: `prepush10.sh` on the two commits, "PREPUSH PASS", exit 0), and the push, guarded by HEAD and origin's main, sent `367f2dc8928adcae840d0afd31f500de4bb46574` to origin's main (record 70920): `979b258..367f2dc`, exit 0; the read-back gave `367f2dc` for `ls-remote`, the tracking ref, HEAD and main." **CONFIRMED.** By `sed -n` and `jq` on the records: 70652's result shows the commit's exit 0. 70657 shows VERIFY PASS, 70677 the screen (gitleaks 0) and 70684 PREPUSH PASS. From 70307 to the span's end the only human-origin records are 70784 ("Push both", 9 bytes) and 71087. 70904's result (record 70913) shows PREPUSH PASS and the script's exit 0. 70920 is guarded on HEAD = `367f2dc` and on `ls-remote` origin main = `979b258`, pushes `367f2dc` to refs/heads/main, prints `979b258..367f2dc` and push exit 0, and reads back `367f2dc` four times. Today, `git rev-parse` gives HEAD `367f2dc` (parent `9b15b52`) and origin/main `367f2dc`.

3. Lines 13–14: "The notice to n-build (record 70971; `bd54d40d…87df`, 5 lines, 663 bytes) was sent equal to its file by `cmp` (record 70979)." **CONFIRMED.** 70971's message, extracted by `jq -j`: `bd54d40d…87df` (by cut), 5 lines, 663 bytes. 70979's result: SENT = FILE (cmp EQUAL).

4. Lines 14–16: "n-build checked the push read-only (the app's note of its turn, record 71044): origin's main `367f2dc`, "with my write-up 9b15b52 under it, linear on 979b258", its HEAD the same, its tree's 34 untracked paths equal by `cmp` to W5's `status_after.txt`; it held for the seat's reads." **CONFIRMED.** Record 71044 says "Push #45 is confirmed: origin's main is 367f2dc, with my write-up 9b15b52 under it, linear on 979b258. My HEAD matches"; it also says 34 porcelain lines, all untracked, equal by cmp to W5's status_after.txt, and that it is holding until the PI routes E1 and E2 to the seat. The quote is word for word.

5. Lines 17–24: "the PI's message holds the seat's routing block inside paste markup, then the PI's own words, " Route as given"" and "The record was extracted by `jq` (record 71159; `42f04163…aeec`, 3,656 bytes, no final newline) and found equal to its parts put back together (record 71198): two empty lines, the markup's opening line, the block (47 lines, `9b58879a…01f3`), the markup's closing line, one empty line and the PI's words (`213fc52a…d257`, a newline added)." **CONFIRMED.** Record 71087 is a user record with string content: 3,656 bytes, `42f04163…aeec`, its last byte not a newline, 53 lines. Lines 1–2 are empty, line 3 is the markup's opening, lines 4–50 are the block (47 lines, `9b58879a…01f3`), line 51 is the closing, line 52 is empty, and line 53 is " Route as given"; that line plus a newline gives `213fc52a…d257`. 71159's result shows the same digest and bytes. 71198's result: "rebuild check: … EQUAL".

6. Lines 18–21: "The seat's raw, placed untracked, was checked before any relay (record 71103): its sha256 the one the block names, `cd5b8caa…3df8`, 121 lines, 34,120 bytes; the one untracked path under `results/raw/` (the unit's two exclusions applied); no tracked change. It was read whole (record 71118)." **CONFIRMED.** 71103 comes before both relays. Its result shows one untracked path, an empty tracked-change status (item 3's pathspec plus the campaign's and the unit's exclusions), the sha256 equal to line 3 of the block, 121 lines, 34,120 bytes, and HEAD, origin and `ls-remote` all at `367f2dc`. 71118 is a Read with no offset or limit. My own check: `shasum` gives `cd5b8caa…3df8` (the full value equals the block's), 121 lines, 34,120 bytes; `git status --porcelain -- results/raw` lists that file alone.

7. Lines 24–25: "It is committed as the [routing raw](results/raw/2026-12-19_s-sitting1-read_pi-routing.md) (`f8414ee2…f18f`, 65 lines)"; and the raw's head, `checked_raw_routing.md` lines 1–5. **CONFIRMED.** `shasum` gives `f8414ee2…f18f`, 65 lines. The block fence's body equals record 71087's lines 4–50 by `cmp`, and the words fence equals line 53 plus a newline. Each head claim matches the record and the two relay files: one string; 47 lines inside the markup; the markup's two lines, the two empty lines before and the one after left out; " Route as given" with its leading space and an added newline; cut by `sed -n`; relayed whole.

8. Line 25: "in the form of the routing raws of 2026-12-11 and 2026-12-12." **IMPRECISE.** `awk` over the four routing raws of those dates (headings, fence lines, the lines that introduce fences) shows they differ:
   - 2026-12-11, the close read of LOCK-s v0.1: "The block, as the PI pasted it:" with a fence, then "The PI's own words after the block:" with a fence (4 fence lines).
   - 2026-12-11, the step-8 block answers: the same, plus "The PI's own words before the block:" (6 fence lines).
   - Both of 2026-12-12: one fence under "The message, as the PI sent it (the PI's own words on its last line):" (2 fence lines).
   - The new raw has 4 fence lines, in the first form.

   Fix: "in the form of the routing raw of 2026-12-11 on LOCK-s v0.1's close read (the block, then the PI's words after it, each in its own fence; the two of 2026-12-12 hold the PI's message whole in one fence)."

9. Lines 26–32: "It opens with the raw's path, sha256, lines and bytes, then three lines on what the raw reads and answers and on who commits and who closes, the third ending "HEAD read: 367f2dc"; its ten items stand under the seat's four letters (S, P, C, D) as plain headers; item 1 carries the recount's figures and item 5 the seven parts of §4's list; it keeps the seat's bracketed figures for the cap, LOCK-s v1.0, the launch set, the rental, the end-wait and the push, and leaves out the seat's other brackets ([stand], [rule] twice, [as bracketed], [inert], [route]); it ends with "PI:" and the PI's words." **IMPRECISE.** I compared `<own>`/route9/block.txt (equal to the record's lines 4–50) with lines 99–121 of the seat's raw.
   - As stated: the three lines ending "HEAD read: 367f2dc."; the plain S/P/C/D headers; item 1's figures; item 5's seven parts; the brackets kept (the cap's, [go] twice, [30 h], [86,400 s], [yours]) and the ones left out.
   - Not as stated: the block's line 1 is "PI date 2026-12-19. Design seat's raw placed untracked:", which comes before the path. Two of the kept brackets are words, not figures. The block ends with "PI:" (its line 47), and the PI's words come after the markup, outside the block.
   - Not stated: the block leaves out the seat's line 101 note ("No new version of PROPOSAL-s; LOCK-s v0.1 unchanged until v1.0."), item 7's "the abort's wait" and item 9's "(its first)". It adds three things:
     - to item 2: '"no end line" = the file absent' and that the screen is the form for every READ log of a stage with campaign sessions;
     - to item 7: "'s 8 h budget" and "sitting 1's five-number form";
     - to item 8: "(W1b–W1e, the bundle)".

   Fix (from "It opens" to "the PI's words."): "It opens with the PI date and the raw's path, sha256, lines and bytes, then three lines on what the raw reads and answers and on who commits and who closes, the third ending "HEAD read: 367f2dc"; its ten items stand under the seat's four letters (S, P, C, D) as plain headers; item 1 carries the recount's figures and item 5 the seven parts of §4's list; item 2 adds '"no end line" = the file absent' and the screen as the form for every READ log of a stage with campaign sessions, item 7 "'s 8 h budget" and "sitting 1's five-number form", item 8 "(W1b–W1e, the bundle)"; it leaves out §9's opening note ("No new version of PROPOSAL-s; LOCK-s v0.1 unchanged until v1.0."), item 7's "the abort's wait" and item 9's "(its first)"; it keeps the seat's bracketed defaults for the cap, LOCK-s v1.0, the launch set, the rental, the end-wait and the push, and leaves out the seat's other brackets ([stand], [rule] twice, [as bracketed], [inert], [route]); it ends with "PI:", the PI's words following after the markup."

10. Lines 32–34: "Under "Route as given" each item is routed as the block gives it, and the cap at `cap_ms: 28800000`, the bracketed default, since the PI wrote no other figure (a blank slot under "Route as given" is the bracketed default, the reading the seat accepted on 2026-12-12)." **CONFIRMED.** Item 4 of the block keeps the bracket "[28,800,000; or the PI's figure, …]". The PI's words are " Route as given" alone. Line 10 of the seat's raw of 2026-12-12 on the kit (`ca974ba2…f204`) accepts that reading. See observation 1.

11. Lines 35–41 and 44–46, the relays: "(records 71272 and 71293): one to n-build and one to the pod session, each in the form of the relays of 2026-12-11 … The two files, `e6b219e3…decf` (68 lines, 9,865 bytes) and `41711b2a…dcee` (64 lines, 7,767 bytes), were each sent equal to its file by `cmp`, the block and the words in each equal to the record's (records 71288 and 71310)." **CONFIRMED.**
    - The sent texts (by `jq -j`) have those digests, lines and bytes. 71288's and 71310's results: SENT = FILE, the block and the words equal to record 71087's lines 4–50 and line 53.
    - Form, as 71192's comparison with the 2026-12-11 relays shows: a header; "--- the block, as the PI pasted it (N lines) ---"; "--- end of the block ---"; the words between markers; "What this asks of you:".
    - The n-build relay asks items 1–6 and 9: its close line after E2's last line (R:753 at `367f2dc`), sent by "path, sha256, lines and bytes", plus the two counts and the join's result.
    - The pod relay asks items 7 and 9 and says:
      - its close line follows n-build's;
      - the reports are copied "at the sha256s my entry cites; nothing to send" (its line 62);
      - the pod stays EXITED, and the re-touch is "by 2026-12-22" (its line 64).
    - Both relays carry "(my reading of item 9: they go in each of the three close lines)".
    - The PI's closing message after the relays (record 71442) opens "Item 10 is out of date."

12. Lines 41–44: "and of item 10: the seat read origin at `979b258`, but `9b15b52` and `367f2dc` were on origin by push #45 before the routing, so only this notes commit's push is left, the PI's word." **IMPRECISE.** The relays' item 10 (line 66 of the n-build relay, line 63 of the pod relay) reads: "9b15b52 and 367f2dc are already on origin's main (push #45, on the PI's "Push both" earlier today, before this routing); the push of my next notes commit is the PI's own word". Neither relay says that the seat read origin at `979b258`; that is in line 3 of the seat's raw. Fix: "and of item 10 (`9b15b52` and `367f2dc` already on origin's main by push #45, before the routing; the push of this notes commit the PI's own word); the seat had read origin at `979b258`."

13. Lines 47–56, the pod session's close line ("`w1b/close_e2_v1.md` in its scratch, `76f0c1c5…d51b`, 111 lines, 11,733 bytes. Checked by tool (records 71454 to 71516): …; the widest line 116 characters by UTF-8 lead bytes; …; of its eight abbreviated sha256s, seven in the seat's raw and the eighth (`39729393…4544`) equal by `cut` to its re-touch line of 2026-12-18 (1 line); its five anchors at `367f2dc`, each holding what it cites, four read by tool before the answer (…) and the fifth, …, whole only at this entry's build (slip (8)); read whole (record 71472). Frozen: the answer (record 71539; `547c0ed6…69f9`, sent equal to its file, record 71546) asks that any change come as a new name, with its hashes."). **CONFIRMED.**
    - The message is record 71447, from the same sender as the five reports. It names the file, the digest, 111 lines and 11,733 bytes; the frozen copy has exactly those.
    - 71454's result: the file equal, UTF-8 valid, no tab, trailing space or blank line, no line under two spaces, its last byte a newline, widest line 116, screen 0. My own check: widest 116 (two lines); an `iconv` round-trip is clean.
    - Abbreviations: eight distinct, seven found in the seat's raw. The eighth equals the one-line re-touch file (71516).
    - Anchors: exactly five (lines 35, 39, 45, 49 and 52 of the close line). In RESULTS.md at HEAD, lines 59–70, 68–69, 117–119, 162–178 and 177–178 hold what each cites.
    - Reads before 71539: 71267 printed lines 56–72, 71212 lines 105–122, 71488 lines 174–179. Lines 162–178 were first printed whole at record 72589, after the listing, from the working tree's RESULTS.md; it has no diff against HEAD.
    - 71472 is a Read with no offset or limit.
    - 71539's text equals ans_pod_close_v1.txt (`547c0ed6…69f9`, 6 lines); 71546: SENT = FILE. It asks "any change is a new name (close_e2_v2.md), with its sha256, lines and bytes sent again".

14. Line 57: "`step8/e/close_e2_v1.md` in its scratch". **IMPRECISE.** n-build's message (record 71593) puts the file under its scratch's `s/sbuild/`. The frozen answer (line 1 of ans_nb_close_v1.txt) reads "s/sbuild/step8/e/close_e2_v1.md in your scratch". Fix: "`s/sbuild/step8/e/close_e2_v1.md` in its scratch".

15. Lines 57–65, n-build's close line, apart from items 14, 16 and 17: "`ecfd1c12…b90f`, 178 lines, 19,492 bytes. Checked by tool in the same form (records 71600 and 71633): line 1 at two spaces and every later line at four or more; the widest line 117 characters; the screen's classes 0, with [the unit]'s name once (line 109, the form note) … no field word followed by a number; its seven abbreviated sha256s, each in the seat's raw; read whole (record 71617). … One observation sent, no change asked: line 153 is a wrap left over, 28 characters inside its paragraph. Frozen: the answer (record 71656; `95d7f46c…dc44`, sent equal to its file, record 71666)." **CONFIRMED.**
    - The frozen copy matches 71593's figures: `ecfd1c12…b90f`, 178 lines, 19,492 bytes.
    - Line 1 begins with two spaces and a dash; lines 2–178 are all at four spaces or more. The widest line is 117 characters (four lines). The unit's name is in line 109 only. No field word is followed by a number.
    - All seven abbreviations are in the seat's raw (71633's result and my own count).
    - 71617 is a Read with no offset or limit. Line 153 is 28 characters.
    - 71656's text equals ans_nb_close_v1.txt (`95d7f46c…dc44`, 8 lines); 71666: SENT = FILE. The answer carries the line-153 observation and "The file stays as sent".

16. Line 60: ""rel/TAU" twice (lines 36 and 40, the screen's own wording)". **IMPRECISE.** `grep -n -o -F` on the frozen copy finds it twice in line 36 and once in line 40: three times in two lines (71600's result counted lines). Fix: ""rel/TAU" three times in two lines (twice in line 36, once in line 40; the screen's own wording)".

17. Lines 62–63: "Its one anchor, R:189–206 at `367f2dc` (the correction of W5's grant's account), was read only at this entry's build, after the listing, and holds what it cites; the answer claims no anchor." **IMPRECISE.**
    - The close line cites three anchors in RESULTS.md at `367f2dc`: E2's lines 704–744 and E1's lines 964–988 (its line 105, n-build's departures, as the seat's §6 cites them), and lines 189–206 (its line 125). It also cites lines 37 and 60 of raw12 (its lines 94 and 97).
    - HEAD's lines 704 and 964 open the two entries' departures sections, and lines 744 and 988 close them. Lines 189–206 hold W5's bullet with the correction; they were first printed at record 72589.
    - The answer cites none of the close line's anchors, as stated.

    Fix: "Its anchors at `367f2dc`: R:189–206 (the correction of W5's grant's account), read only at this entry's build, after the listing, holding what it cites, and E2:704–744 and E1:964–988 (its departures, as the seat's §6 cites them), each holding them; the answer claims no anchor."

18. Lines 66–67: "each byte for byte after E2's last line (R:753 at `367f2dc`) and before its blank line, n-build's first, then the pod session's." Also the brief's placement. **CONFIRMED.** `cmp` of `checked_RESULTS_draft.md` (51,279 lines) against HEAD's lines 1–23, the entry, lines 24–417, the close line, lines 418–753, n-build's close line, the pod session's, then line 754 to the end: exit 0. At HEAD, line 23 is blank, line 24 opens `367f2dc`'s entry, line 417 is its last text line, line 418 is blank, line 753 is E2's last text line, line 754 is blank and line 755 opens E1.

19. Lines 68–72: "both screens 0 in both of sitting 1's held logs, the wider form 0; both READ; the join re-run on the laptop EQUAL, exit 0. The two logs go in n-build's next commit, through a window of the coordinating session's after this commit's verify and screen; the names n-build proposes (…) follow the form of `9b15b52`'s top-level work-folder raws and are not taken". **CONFIRMED.** n-build's close line says each of these (its flag-8 paragraph and "The order", its lines 101–104). `git cat-file -e` on `results/raw/2026-12-17_s-s8-chain-v1_` plus gver.log, gver.err, site.log, site.err, chain.end and chain_v1.exit: present at HEAD and at `9b15b52`, absent at `979b258`. The two proposed names are absent at all three revisions.

20. Line 72: "and that window's precheck runs the screen again over the exact files." **NOT CHECKABLE**: it is a later window. The answer to n-build says "I check them again at your window's precheck, with the screen re-run over the exact files." Fix: none; keep as written.

21. Lines 73–80: "each was found in the coordinating session's transcript as the pod session's message, its body equal by `cmp` to the report file whose sha256 `367f2dc`'s entry cites (W1b at record 57833, W1c 58511, W1d 59436, W1e 60119, the bundle window 60742), and is committed as a raw under its window's PI date: … (`036be95c…9e66` as sent, 89 lines) … (`4ba45a97…4e67`, 81 lines) … (`09eea9d7…d54e`, 88 lines) … (`b9a7a7cf…88fc`, 200 lines) … (`f98306ba…d352`, 75 lines). Four are byte for byte." **CONFIRMED.**
    - The five records are peer messages from the pod session's sender. Their bodies between the tags hash to the five values that `367f2dc`'s entry cites in its W1b–W1e and bundle bullets.
    - Each first line names its window and PI date 2026-12-13.
    - The frozen W1c, W1d, W1e and bundle copies equal the delivered bodies by `cmp`, with those line counts.
    - The six raws in `<own>`/notes9/raws equal the frozen copies by `cmp`.

22. Lines 80–85: "W1b's is not: its line 5 quotes the shell's error word for word, and the error names a file by its absolute path in the pod session's scratch, which holds the system's temporary folder, the user's name (in the project folder's name) and the pod session's session id. The committed copy (`b12e9d33…507e`, 11,605 bytes against 11,693) puts "[the pod session's scratch]" in place of that path's head, through the scratch folder, and changes nothing else (`diff`: that one line)." **CONFIRMED.**
    - `diff` of the delivered body against the frozen copy: `5c5` alone.
    - The delivered line 5 holds the temporary root, the user's name and a UUID led by the pod session's id prefix. The frozen line 5 reads "(eval):1: no such file or directory: [the pod session's scratch]/s8b/test/mut/r1_console.txt".
    - The frozen copy is `b12e9d33…507e`, 89 lines, 11,605 bytes; the delivered body is 11,693 bytes. The frozen copy holds no user name, UUID or temporary root.

23. Lines 85–86: "The report as sent stays in the pod session's scratch, re-touched, for the seat to ask for otherwise." **IMPRECISE.**
    - The pod session's message (record 71447, its line 10) says the five reports "stay in my scratch, re-touched, until your notes commit".
    - The answer (ans_pod_close_v1.txt line 6) says the same.
    - Nothing after 71539 asks for more: no SendMessage among the calls through the transcript's end.

    Fix: "The report as sent stays in the pod session's scratch, re-touched, until this notes commit (its message, record 71447; the answer, record 71539); nothing has asked it kept after."

24. Lines 86–87: "Each raw passes the commit gate's screen classes; the reports' dollar signs are shell text, no money figure." **CONFIRMED.** `scr9_build_out.txt` shows every class CLEAR for the six raws. The lines with a dollar sign (W1b 7, W1c 2, W1e 3) are shell text only: special parameters, variables, arithmetic and command substitution. My own screen of all frozen copies for the user's name, home prefix, temporary root, UUID, local id, guard words and the interpreter's name: 0. The message holds one email-shaped string, the co-author line.

25. Lines 88–91: "The coordinating session's own calls, records 70307 to 72083 (`367f2dc`'s entry declared them through record 70306), listed by `mycmds9.sh`, classed by `cls10.sh` and their results screened by `prints11.sh` (the notes-8 tools under new names, their folder changed): 167 calls — Bash 85, Read 19, Edit 18, update_plan 18, Write 16, wrap_up 5, SendMessage 5, ToolSearch 1." **CONFIRMED.**
    - `jq` over records 70307–72083: 167 tool calls with that split.
    - `367f2dc`'s commit message says "through record 70306", and lines 393–395 of RESULTS.md at HEAD say "from record 70307 on".
    - Each notes-8 tool, with its folder and output names renamed, equals its notes-9 copy by `cmp` (three EQUAL).

26. Lines 94–95 and 100–102: "No interpreter." … "`cp` 3 and `mkdir` 4, in scratch" … "The coordinating session's transcript read by its bracketed glob (28 commands); the memory folder by explicit path (8 commands; Read 13 and Edit 13 by the file tools); the pod session's scratch (13 commands) and n-build's (1) by bracketed glob, read only." **CONFIRMED.**
    - No command in the span, or later through the transcript's end, names an interpreter.
    - `cp` runs in 71454, 71600 and 72055, and `mkdir` in 70884, 71159, 71869 and 72055, all into `<own>`.
    - The transcript glob appears in 28 commands. The memory folder is named in 8: 70447, 70703, 70856, 71132, 71320, 71341, 71359 and 71402.
    - Memory Reads 13 and memory Edits 13. The other 5 Edits are on one notes-8 file in `<own>`; the other 6 Reads are in `<repo>` or `<own>`.
    - The pod session's scratch is reached by its bracketed glob in 13 commands and n-build's in 1 (71600). Every redirect and copy target in those commands is in `<own>` (route9 or notes9).

27. Lines 94–95: "`cd` in 27 commands, each into the repository (26 at the top level, one in a subshell)". **IMPRECISE.** 27 commands run `cd` into the repository variable; in 70421, 70427 and 70441 the word is only pattern text. 24 of the 27 are at the top level. In 70447 the `cd` is inside a command substitution. In 71198 and 71267 it is inside a brace group piped to the mask, which runs as a subshell in zsh. Fix: "`cd` in 27 commands, each into the repository (24 at the top level; three in a subshell: 70447 in a command substitution, 71198 and 71267 in a brace group piped to the mask)".

28. Lines 95–96: "(the words "find", "ls -l" and "touch" stand in three commands only as pattern or label text)". **IMPRECISE.** The words stand only as pattern or label text in five commands, not three:
    - "find" in 70352 (a `grep` pattern);
    - "ls -l" in 70374 (a label and a pattern), with "stat" there twice;
    - "touch" in 70535, 71494 and 71508 (patterns); 70535's pattern also holds "rm" and "mv".

    Fix: "(the words stand only as pattern or label text, in five commands: "find" in 70352, "ls -l" and "stat" in 70374, "touch" in 70535, 71494 and 71508, the first with "rm" and "mv")".

29. Lines 96–98: "git: the commit and the push, each guarded; `ls-remote` twice; `rev-parse`, `ls-files`, `ls-tree --name-only`, `show --name-only`, `diff --cached --name-only`, `status` and `log` forms; one `git grep -c` (record 71951)". **IMPRECISE.**
    - The typed forms match: commit, `diff --cached` and `log` in 70652; push, `ls-remote` and `rev-parse` in 70920; `ls-remote`, `rev-parse` and two porcelain statuses in 71103; `ls-files` in 71633 and 71696; `ls-tree` in 70447; `show --name-only` in 71820; `grep -c` in 71951. Elsewhere "git push", "git show" and "git status" are only pattern or label text.
    - `ls-remote` ran three times in two commands (70920's guard and read-back; 71103), and once more in each pre-push run (70684, 70904).
    - The scripts the span ran carry forms not listed: the stage script's `add` by path (its line 20, run at 70622, the index write before the commit); `diff`, `hash-object`, `rev-list`, `rev-parse`, `show`, `status`, `cat-file`, `ls-files` and `config` in the stage, gate, verify and pre-push scripts.
    - 70447's `ls-tree --name-only HEAD results/raw/` carries neither item 3's pathspec nor the unit's exclusions; its names are filtered and counted, result 0.

    Fix: "git: the commit and the push, each guarded; `ls-remote` three times in two commands (70920, 71103) and in each pre-push run; `rev-parse`, `ls-files`, `ls-tree --name-only`, `show --name-only`, `diff --cached --name-only`, `status` and `log` forms; one `git grep -c` (record 71951); the stage script's `add` by path (70622) and the read forms of the stage, gate, verify and pre-push scripts; one `ls-tree --name-only` of `results/raw` at HEAD without item 3's pathspec or the unit's exclusions, its names filtered and counted, 0 (70447)".

30. Lines 98–100: "item 3's pathspec in five commands (71103, 71633, 71696, 71820, 71951), and the unit's two exclusions beside `-- results/raw` once (71103), the commit gate's form." **CONFIRMED.** Those five commands carry `-- . ':!data/*/ckpt/**' ':!data/*/reports/**'` with the campaign's and the unit's exclusions. 71103's porcelain status on `-- results/raw` carries the unit's two exclusions, and it is the only `results/raw` command in the span that does (for 70447, see item 29).

31. Lines 103–104: "(1) the campaign folder's name twice and the unit's name once, plain in one `grep` pattern (record 70441), against "patterns bracketed"". **FAIL.** Counted over 70441's whole command text: the campaign folder's name once and the unit's name once, both inside its one `grep -n -E` pattern. Not declared, same class: 70447's `grep -c -i -E` pattern holds the unit's name plain (its campaign-folder form is bracketed), and its echo label holds the unit's name once more. Fix: "(1) the campaign folder's name once and the unit's name once, plain in one `grep` pattern (record 70441), and the unit's name plain in a second (70447, a count over `results/raw` names), against "patterns bracketed";".

32. Lines 104–117, slips (2) to (8). **CONFIRMED.**
    - (2): a local id plain in exactly 70979, 71288, 71310, 71546 and 71666, each a sent message's check; four are after 71087. See observation 5.
    - (3): 70703's path holds the user's name twice (the home folder and the project folder's name).
    - (4): the eight commands without a mask in their text are exactly those named, each as described.
    - (5): 70400 (11 clock-shaped strings) and 70407 (8), both before 71087.
    - (6): the 13 commands named each cap output by `cut -c`, `head` or `tail` without stating the cap. The other capped commands after 71087 state theirs (71820, 71850, 71869, 71875, 71895, 71945, 71951, 71965, 71971, 71993, 72007 and 72077; 71159 and 71987 in words), or cut only hashes.
    - (7): `tail -n 0` in 71546; `head -c 0` in 71552, refused ("illegal byte count -- 0").
    - (8): the answer names four anchors as read; lines 162–178 had been printed only at 174–179 (71488) and were printed whole at 72589.

33. Lines 118–120: "the Write (16) and Edit (18) receipts, each with its file's path whole (the user's name in each; the coordinating session's id in 21); the five SendMessage receipts (the recipient's id); the memory files' Read views (a session id in two)." **IMPRECISE.**
    - As stated, by `jq` over the results: Write 16, the user's name and a UUID in each; Edit 18, the user's name in each and a UUID in 5 (21 in all); memory Read views with a UUID: 2.
    - Not stated: each SendMessage receipt also carries a message id (a UUID), and the two receipts to the pod session (71293, 71539) also carry its session title.
    - Not stated: the pod's id prints in three Read views: the seat's raw (71118, three times), the pod session's close line (71472, twice) and the coordinating session's own notes-8 build script (72020, once, in a count pattern).
    - Not stated: two memory Read views (70690, 71407) print the file's frontmatter time.

    Fix: "the five SendMessage receipts (the recipient's id and a message id; the two to the pod session also its title); the memory files' Read views (a session id in two, a frontmatter time in two: 70690, 71407); the pod's id in three Read views (the seat's raw, 71118; the pod session's close line, 71472; its own build script's count pattern, 72020)."

34. Lines 120–123: "raw-line citations shaped like clock times in two Bash results (71151, 71971) and in the Read views of the seat's raw, n-build's close line and the memory files." **IMPRECISE.**
    - In the span, the Bash results with clock-shaped strings are 70400 and 70407 (slip (5)) and 71151 and 71971 (citations), as stated.
    - Read views with citations: the seat's raw (71118, 71855), n-build's close line (71617) and the routing log (71137).
    - The other two memory views with a clock-shaped string (70690, 71407) print a real time, the frontmatter's modified time, not a citation. `367f2dc`'s entry classed the same print as "a time in the routing log's frontmatter".
    - The pattern-text list (70332, 70400, 70890, 71911, and two Read views of its own scripts) is right.

    Fix: replace "and the memory files." with "and the routing log (71137)." Place the frontmatter time as in item 33's fix.

35. Lines 126–127: "Committed by path: the seat's raw, the routing raw, the five window reports, the values-check raw, and RESULTS.md with this entry, the two close lines on E2 and the close line on `367f2dc`'s entry." **CONFIRMED.** Nine paths, the brief's set. The message names the same set.

36. Lines 127–128: "The commit-time count of the home-folder prefix over the staged diff is 0." The message says the same. **NOT CHECKABLE**: the count is taken at the commit. The frozen copies hold no home prefix now. Fix: none; keep as written.

37. Line 128: "The coordinating session ran nothing on a model." The message says the same. **CONFIRMED**, for `<transcript>` from record 70307 to its end at my read. The tools called were Bash, Read, Edit, Write, the plan and wrap-up tools, SendMessage, ToolSearch and one Agent; no command holds an interpreter or a model-run word.

38. Lines 128–129: "Not pushed at commit: item 10 is the PI's word." The same is in lines 46–47 of the close line and in the message. **NOT CHECKABLE**: it concerns what follows the commit. It agrees with item 10 of the block ("[yours]"). Fix: none; keep as written.

39. Lines 130–133, "Next: …". **NOT CHECKABLE**: it concerns what follows. It agrees with the seat's §8, the block's items 5–7 and the answer to n-build ("The order stands"). Fix: none; keep as written.

40. **The entry's form.** **CONFIRMED.** `LC_ALL=en_US.UTF-8 /usr/bin/grep` finds no line over 118 characters (11 lines are exactly 118). No tab, trailing space or carriage return. The last line is empty.

41. `checked_close_367f2dc.md` lines 1–8: "Close (PI date 2026-12-19, the seat's read of `979b258`, `9b15b52` and this entry's commit `367f2dc`, routed as given), the coordinating session's: … The seat's raw (sha256 [full], 34,120 bytes, 121 lines), placed untracked by the seat, is committed by path, unchanged, … by the PI's item 9, and the routing raw with it. Its §5 reads this entry at R:24–418." **CONFIRMED.** The full digest equals `shasum` of the raw. Line 74 of the seat's raw reads `367f2dc`'s entry at those lines. Item 9 of the block orders the commit by path.

42. Lines 9–17, the readings (§5), apart from item 43. **CONFIRMED** against line 74 of the seat's raw:
    - the PI-words raw: `b79a6e7b…2439`, 47 lines, by `shasum` and `wc`;
    - message 5 as the standing rule, binding as the relay states it;
    - the answer to message 4 stands; HEAD's line 47 opens "The answer to message 4, in chat";
    - the five windows, the two asks, the tries and the stop, accepted;
    - the PID-1 change and S13;
    - W1d's slowdown and W1e, noted;
    - the get-pod read, inert;
    - 287 / 18 against 251 / 16 and the new host key, nothing to rule.

43. Lines 12–13: "the stop alone, a start, terminate, update or clean-up each still the PI's word, the price first." **IMPRECISE.**
    - The seat (line 74 of its raw): "the stop alone — a start, terminate, update or clean-up each still the PI's word, the price first".
    - RESULTS.md at HEAD, line 67: "it covers the stop alone (a start, terminate, update or clean-up each still needs its own word …)".
    - The pod relay (its line 59) uses a colon there.
    - With a comma, the stop reads as one more act still waiting on the PI's word, the reverse of message 5.

    Fix: "the stop alone — a start, terminate, update or clean-up each still the PI's word, the price first."

44. Lines 18–21, the five window reports. **CONFIRMED**: line 74 of the seat's raw, and items 21–22.

45. Lines 22–27, the departures (§6): "1,102 calls through record 67166 and 259 after (R:222–395), each inert, no strike: …". **CONFIRMED** against line 81 of the seat's raw. In RESULTS.md at HEAD, line 222 opens the section, line 223 holds "1,102 calls" through 67166, and line 333 holds "259 calls" from 67167 to 70306.

46. Lines 28–32: "The forms restated, binding the coordinating session's calls from here: item 8's folder's name and its parent's in no argv or pattern …; identifiers bracketed or taken from the environment; names only everywhere and no times in output; prune anyway; a cited record in the app's folder read after the PI's word, or asked for as a raw; patterns bracketed, scans and mask tests included." **IMPRECISE.** Item 8 of the block (block lines 37–39; line 115 of the seat's raw) adds four form notes. Two are missing from this list: "a request's account counts every cd; a cap in a visible line". The entry applies both to the coordinating session's own calls (its `cd` count and slip (6)). Fix: add "; a request's account counts every `cd`; a cap in a visible line" before the final period.

47. Lines 32–34, the three checkers and observation 1. **CONFIRMED**: line 82 of the seat's raw; `70278d14…6582` by `shasum` of the committed values-check raw.

48. Lines 35–45, ledger (97) and the dated notes. **CONFIRMED**: lines 87–90 of the seat's raw, word for word in substance. raw12 (`222710a9…3941`), line 37, holds "(A, B, C, D under `valence`; …". "the campaign in one sitting within 8 h" stands word for word in raw12 line 60 and in line 71 of the seat's raw on the kit. The 2026-12-11 answers raw (`2dab2305…a4ed`), line 37, has "within the 8 h budget". The close line restates the seat's own note, which cites all three.

49. Line 46: "Push #45, on the PI's "Push both" (PI date 2026-12-19), moved origin's main `979b258..367f2dc`". **CONFIRMED**: item 2.

50. **The close line's form.** **CONFIRMED.** No line over 118 characters. Its last line is not empty and the file ends with a newline. It is placed after HEAD's line 417.

51. **The message's form.** **CONFIRMED.** Three lines, ASCII only (0 non-ASCII lines), line 2 empty, the co-author line last.

52. `checked_msg.txt` line 1, the claims ("committed here unchanged by path, as item 9 orders"; "the PI's block and the PI's words as jq extracted them from the record, byte for byte"; "four byte for byte and W1b's with the head of one absolute path masked (its line 5, which held the temporary folder, the user's name and a session id)"; "each as its session sent it, after E2's last line"; "from record 70307 through record 72083"). **CONFIRMED** (items 6, 7, 18, 21, 22, 25), apart from the two NOT CHECKABLE claims of items 36 and 38.

## Observations

1. The relay to the pod session (its line 58) words item 7 with the seat's raw: "the chain's end-wait budget" and "the abort's wait and sitting 1's five-number form otherwise". The PI's block has "end-wait budget" and no abort's wait. The entry says each item is routed as the block gives it (lines 32–33), so the relay carries a clause that the routed block does not. This is for the seat to read.
2. Guard-class words in results, not in the entry's account of results:
   - memory Read views: 71407 (guard words 11 times, the interpreter's name 10, the unit's name 4), 71335 (the interpreter's name once) and 71363 (one guard word);
   - the two SendMessage receipts to the pod session (71293, 71539), whose session title holds a guard word;
   - the Read view of the common notes-8 script (70613), which holds the campaign folder's name three times in its pathspec forms.

   `367f2dc`'s entry had no such class either.
3. Record 70920's result prints the remote's URL: its host and repository name, with the account part masked by the session's own mask. It is not in the entry's list of results.
4. The frozen answer to n-build (record 71656) carries the same "rel/TAU twice (lines 36 and 40 …)" as item 16. It was sent and stays as sent; the fix in item 16 is to the entry alone.
5. Slip (2)'s local ids belong to two sessions: n-build's (70979, 71288, 71666) and the pod session's (71310, 71546).
6. After the listing, for the @AFTER@ part: record 72097's result holds the harness's cwd-reset notice with the home path, which contains the user's name. Record 72589 printed RESULTS.md lines 162–178 and 189–206 from the working tree under an "at HEAD" label; at my read, RESULTS.md has no diff against HEAD in either the tree or the index.

## My own departures

My own calls, counted from my own transcript by its bracketed glob: Bash 144, Read 18.

- **Read tool (18):**
  - the brief;
  - the frozen entry, close line and message, twice each (my context was compacted once);
  - the frozen routing raw and the two close lines on E2;
  - the seat's raw in `<repo>`: whole once, then lines 1–30 and 68–121;
  - three listing outputs in `<own>`/notes9;
  - the two relay files in `<own>`/route9.
- **`<transcript>`:** read by its bracketed glob in 86 commands, each through a `sed -n` record range or a single record before `jq` or `awk`, plus one `wc -l` of it. They printed masked command texts, masked results, counts and extracted message lines of the records the items cite, of the span and of the calls after it.
- **My own transcript (this checker's):** read by a bracketed glob in 8 commands, to count and class my own calls and to show the contexts of my own commands, masked.
- **`cd`:** 29 commands, into `<repo>`, the frozen copies' folder and `<own>` folders.
- **git:** no write and no network.
  - `git show <rev>:<path>` of named files outside `data/`, in 18 commands: RESULTS.md at HEAD by ranges, and six named raws at HEAD. This is outside item 1's literal.
  - `git status --porcelain -- results/raw`, twice, without the unit's exclusions.
  - `git cat-file -e`: one command, 24 existence probes of named raw paths at three revisions.
  - `git rev-parse` and `git log -1 --format`.
  - `git ls-files` over `.` with item 3's, the campaign's and the unit's exclusions, filtered (once).
  - `git diff --name-only` and `--cached --name-only` of RESULTS.md (once).
- **Named committed raws read by `grep`, `awk` and `sed -n`:** the seat's raws of 2026-12-11 and 2026-12-12 (four); the four routing raws' structure; hashes of the PI-words raw and the notes values-check raw.
- **`<own>` files:**
  - `shasum` (10 commands);
  - byte counts by `wc -c` in 6 commands, one a loop over eleven files where three claims needed bytes;
  - `od -c` (4), `iconv` (1), `tail -c 1`;
  - `diff` and `cmp` with process substitution (11);
  - names-only `ls` of `<own>` folders (8);
  - two outputs sent to the null device.
- **Unmasked prints in my output:**
  - n-build's session id once, from record 71044's text, before I corrected my mask's UUID form;
  - the user's name once, in the remote's URL, printed from a push output file in `<own>` that I masked only for the home prefix;
  - item 8's folder's path once, from committed text (a `grep -o` over the seat's raw of 2026-12-12 on the kit, its line 48; I skipped that line afterwards);
  - the campaign folder's name once, from record 70441's text, before my mask covered it;
  - one character of n-build's session id, inside a bracketed glob, printed from a command text.
- **Typed plain, against "patterns bracketed":**
  - the unit's name in 12 commands (labels and patterns);
  - the campaign folder's name in 6 commands (patterns), outside the pathspec form;
  - in one command (a scan of my own calls), the five other guard words and the interpreter's name in a `jq` pattern.
- **Caps:** output caps not stated in a line of the output in 3 commands. One `head -c 0` was refused (a no-op).
- **Not touched:**
  - other sessions' scratch folders and transcripts;
  - the shared notes folder;
  - the app's folder;
  - the memory folder (named only as text in `jq` tests of tool paths);
  - the campaign folder, the unit, `data/*/ckpt` and `data/*/reports`;
  - the held logs.

  No file written, no redirect into a file, no git write, no network, no interpreter, and no script of the coordinating session's run.

## Tallies

52 items: 33 CONFIRMED, 14 IMPRECISE (items 8, 9, 12, 14, 16, 17, 23, 27, 28, 29, 33, 34, 43, 46), 1 FAIL (item 31), 4 NOT CHECKABLE (items 20, 36, 38, 39). 6 observations.
