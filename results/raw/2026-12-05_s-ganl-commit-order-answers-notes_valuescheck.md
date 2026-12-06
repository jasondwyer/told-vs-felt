# Values-check: the coordinating session's notes on the PI's routing of 2026-12-05 (block v3, commit R and D1, PI-1)

2026-12-05, the routing's PI date (the pass ran on 2026-12-06). Code (the coordinating session). The blind
values-check of its notes on the PI's routing of the seat's answers to block v3, on commit R and D1, and of its read
of PI-1's download (PI date 2026-12-05; "route as given"), as returned, with every disposition.

**What was checked.** One blind pass by a subagent, over these drafts:
- the entry's draft (sha256 `8aad573a…6f40`, 112 lines);
- the coordinating session's close line on `10eebba`'s entry (`49e80550…1713`, 19 lines);
- the routing raw (`6b9098a6…5680`, 32 lines);
- the commit message's draft (`3846e315…5f4b`, 3 lines);
- their placement in a draft of the new `RESULTS.md` (`6d6147eb…4a12`, 45,477 lines).

No window was open on the laptop during the pass. The pass was read-only: its tools were `Bash`, `Read` and the
hand-back; its commands hold no `tee`, git write or file operation, and its eight redirects are all to the null
device. It ran no Python: two of its commands name python only inside one search pattern, over the coordinating
session's transcript, for its item 36.

**The checker's brief** was a file in the coordinating session's scratch folder (sha256 `1c43d96c…4403`, 102 lines),
named in the Agent call's prompt by its path and full sha256, with its main bars restated. The subagent confirmed the
brief's sha256 before anything else and read it whole. The brief is not committed, because it names the local roots in
full. It:
- named the sources: the seat's raw, read whole; block v3, by sha256, lines, bytes, tracking and ignore state, and
  read for what a claim needs; PI-1's download raw, by sha256, lines, bytes and tracking only, never opened, read or
  searched, because it names the checkpoint family's hub repository; the repository at `10eebba` (`10eebba`'s and
  `aabcb47`'s entries, `10eebba`'s routing and values-check raws, the seat's raw at `10eebba` (its line 63), and the
  list of record v2); the PI's routing record in the coordinating session's transcript with its extraction; the relay
  to n-build; the PI's words since `10eebba` and the questions they answer, with the repeat's comparison; the dpo
  VERDICTS session's message after push #38; the coordinating session's own checks for `10eebba` and push #38, window
  3, PI-1, blocks v1–v3 and the placement, the forms the entry declares, and its work since the routing; and
  `10eebba`'s screen records;
- told the checker that the transcript's compaction summaries are not sources, and that a record's UTC date may fall
  on the day before or after its PI date;
- quoted the list of record v2's items 1–5 verbatim, from `2026-11-10_list-of-record-v2_design-to-code_answers.md`
  (its lines 18–22);
- barred any interpreter but `shasum` and `jq` (with `jq` over the transcript, and over the screen's `gl.json` for
  counts and comparisons only), any write and any network; a whole-tree `git status` and any content search over the
  tree; anything under `data/*/ckpt`, `data/*/reports` or the campaign folder, and the Q-F3 raws; the memory folder,
  other sessions' folders and the side-session notes folder; guard words in any command text, and any path holding a
  guard word as an argument; the campaign folder's plain name anywhere but in a pathspec; long and time-ordered
  listings, an unpruned `find`, and `git ls-tree` but with `--name-only` or `--object-only`; and printing a matched
  string from the screen's records;
- set item 3's pathspec, with the campaign folder's exclusion written plain, on every git command over the tree or a
  range;
- barred from the report local paths, session ids, the user's name, any email address or email domain, any address or
  port, the volume's host name, and clock times.

**The report** is in §2, extracted verbatim by `jq` from the subagent's hand-back, its `SubagentHandback` call in its
own transcript, byte for byte, with no mask: 263 lines as `jq -r` wrote them (the message's 262 newlines, its last
line ended by the newline `jq` adds; sha256 `93109540…ff8b`).
- It is equal by `cmp` to the hand-back as the coordinating session's transcript records it, with the harness's
  two-space indent stripped; the harness's frame follows it there.
- It names no local root. Its `<repo>`, `<own>` and `<transcript>` are the repository, the coordinating session's
  scratch and its transcript.
- Its tool calls, by a count of distinct tool-use ids in its transcript: 126 `Bash`, 13 `Read` and the hand-back.

**Totals:** 55 items (45 CONFIRMED, 9 IMPRECISE, 0 FAIL, 1 NOT CHECKABLE) and 8 observations.

## 1. Dispositions

- **The nine IMPRECISE items,** applied in the checker's words:
  - item 11 (the relay bullet's "section C names the coordinating session alone", where items 9 and 10 name others):
    now "section C's head names the coordinating session alone";
  - item 15 (the PI's words, "each the answer to a question", where the repeat answered none): now "the first three
    each the answer to a question the coordinating session put";
  - item 17 (block v3's contents, which left out its §1a): now "with Q-R, Q-5a and D1";
  - item 20 (the PI-1 close check's "nothing used", which no check tests): now "`dl/` and `out/` holding only the
    files n-build's report names; n-build reported nothing used";
  - item 24 (the repeat's "All of it had been done at `10eebba`"): now with its two exceptions, item 6, PI-1, which
    the PI answered on 2026-12-04, and item 10's close line by n-build on the pre-build, which goes in with commit A;
  - item 25 (window 3's description): now "Window 3 of G-ANL-s (kit7, the s package's changes, and kit3, the
    analyzer's restatement)";
  - item 29 (the bracketed exclusion, declared for `10eebba`'s gate, stage and verify scripts and two calls of
    2026-12-04): applied in the checker's words, and widened by observations 1 and 3 and by the coordinating session's
    own count of its tool inputs and search of its scratch. These find the form from raw (J)'s arrival in its
    transcript to 2026-12-04, in Bash calls, scripts, three subagents' briefs and one prompt, among them the kit of
    `02a9c16`'s commit, its verify of `f4cb744` and its checks of the order note. No count is given: the count is the
    held sweep's;
  - item 31 (the long listings, which gave n-build's two listings as printing dates): applied in the checker's words
    ("cut to sizes", "cut to modes and sizes"), and widened by observation 2 and by the coordinating session's own
    count of its Bash calls since raw (G)'s arrival: three listings in records UTC-dated 2026-12-01 (its screen folder
    of `e9ca222`, its tools folder, a pre-push script of its own) and one UTC-dated 2026-12-02 (its screen folder of
    `d561d42`);
  - item 32 (which of its messages called `git show --stat` a slip): now "its note to n-build and its message to the
    PI on n-build's sweep report, both of 2026-12-05".
- **The NOT CHECKABLE item** (55): what the commit and the steps after it make true (the gate's re-hash, the commit by
  path, the commit-time prefix count, the push's wait for the PI's word), met by the gate, the verify and the push's
  checks, or owed after the commit.
- **The observations:**
  - 1, the bracketed exclusion earlier, in `aabcb47`'s commit kit, its placement and stats calls, and the checks of
    windows 1 and 2: applied, in item 29's bullet;
  - 2, a long listing of its own scratch folder of 2026-12-02: applied, in item 31's bullet;
  - 3, "Twice today" against three calls: applied, in item 29's bullet; the message to the PI is not edited;
  - 4, the basis for "`curl` the script's only network tool": applied in the coordinating session's words; the PI-1
    bullet now says that the check printed the script's external commands, `git` six times among them, and asserted
    nothing about them, and that the claim rests on the coordinating session's reading of those calls as local, a
    version print and reads of the repository;
  - 5, the close line's "Its", ambiguous under its bullet's head: applied, in the seat's words, "The coordinating
    session's two checks";
  - 6, N6's blended wording: applied, in the routing's words, "wherever the interval is against the mean's sign";
  - 7, the relay's line on n-build's close line on the pre-build, which agrees with item 24's fix: noted; a sent text
    is not edited;
  - 8, the checked copies' provenance, with the commit kit's scripts written during the pass, outside them: noted.
- **The checker's own departures,** in its report's last section, as it states them: for the seat to class. Among
  them: about 19 transcript filters by `sed -n` line ranges, and two by a broad `grep -F` on the tool's name, in place
  of `grep -F` on a record's own text; prints beyond a finding's need, in tool output only (record ids and UUIDs, two
  prefixes of n-build's session id, and one full session id in a cross-session header of a scratch copy; local paths
  and the user's name, in tool-call listings, script reads and one `ls -la` owner column; clock times, in record
  timestamps; the memory folder's file paths, as targets of the coordinating session's Read and Edit calls, nothing
  listed, globbed or read there; the campaign folder's plain name, inside the coordinating session's pathspecs in
  three printed commands or scripts; the hub organization's name, the hub repository's name, its family word masked,
  and the hub's host name, in n-build's window report and a URL template; the co-author email address, in two reads;
  other sessions' messages in full, masked); about 10 `git show 10eebba:RESULTS.md` calls, two `git check-ignore -v`
  calls and two `git rev-parse` calls of plain revisions; `wc` counts in about 14 calls, PI-1's raw among them, by
  `wc` only; and about 8 null-device redirects.
- **Edits after the check:** the nine applications, observations 4–6, the values-check's own lines in the entry and
  the message, and the rewraps they needed; checked by tool, by a word diff of each checked copy against its final
  text, each hunk an application, an observation's change, a rewrap or a fill. No second pass was made.

## 2. The report, as returned

# Blind values-check: the coordinating session's notes on the PI's routing of 2026-12-05 (the seat's answers to block v3, and its read of PI-1's download)

Brief checked first: `shasum -a 256` printed 1c43d96c…4403 (abbreviated by cut), equal in full to the given value, 102 lines. Texts checked: the frozen copies in `<own>/s2026-12-06/route/`. `shasum -a 256 -c checked_manifest.txt` printed 5 OK. By cut: entry 8aad573a…6f40 (112 lines), close line 49e80550…1713 (19), routing raw 6b9098a6…5680 (32), message 3846e315…5f4b (3), draft 6d6147eb…4a12 (45,477). Roots are written `<repo>`, `<own>` and `<transcript>`. Line numbers are each file's own.

## Items

### checked_entry.md

1. L1–3: "(PI date 2026-12-05; "route as given"): the seat's raw and block v3, committed here unchanged by path, with a close line on `10eebba`'s entry; item 11, the push, reads "[yours]"." **CONFIRMED.** I filtered `<transcript>` with `grep -F` on the routing record's timestamp, then `jq -r .message.content`. Line 1 of the result is "PI date 2026-12-05. …", item 11 is "11. These commits [yours].", and the last line is "PI: route as given". The commit itself is item 55.

2. L4–5: "re-hashed equal to the routing's head by tool (sha256 in full, 82 lines, 21,147 bytes), untracked and not ignored, with HEAD and origin's main at `10eebba`, and read whole". **CONFIRMED.**
   - My checks: `shasum` gave 1fe05d30…3cc8, equal in full to the record's 64-hex. `wc -l` gave 82 and `wc -c` 21147. `git status --porcelain -- results/raw` printed it as "??", and `git check-ignore -v` exited 1. `git rev-parse HEAD origin/main` printed 10eebba6661b… twice.
   - The coordinating session's check after the routing printed "ok sha256 1fe05d30…3cc8, equal in full to the PI's line", "ok 82 lines, 21147 B" and "ok untracked". It showed the file among the "??" lines, printed "HEAD 10eebba, origin/main 10eebba" and ended "SEAT RAW CHECK PASS".
   - Its Read of the raw had no offset or limit and returned 83 of 83 lines (the tool counts the final empty line).

3. L7: "(sha256 `1fe05d30…3cc8`) … It brings no new version of PROPOSAL-s." **CONFIRMED.** By cut: 1fe05d30 / 3cc8. Record line 3 and the seat's §8 head both read "No new version of PROPOSAL-s."

4. L8–12: the routing raw "(sha256 `6b9098a6…5680`, 32 lines): the PI's message, a plain string with no paste markup, as `jq` extracted it from the record: a block of 20 lines, a blank line, and the slot … "PI: ___", filled as "PI: route as given"". **CONFIRMED.**
   - By cut the hash is 6b9098a6 / 5680; `wc -l` gives 32.
   - The record is a user record with string content, `origin.kind` "human". It holds 0 backticks or asterisks, 0 trailing spaces and no paste tag.
   - Its lines 1–20 are the block, line 21 is blank and line 22 is "PI: route as given". The seat's raw line 82 is "PI: ___".

5. L13–15: the head "runs to three lines where the block's is one: it reads "untracked by the seat, sha256 verified on the laptop", puts the path on a line of its own with the file's sha256 in full, its lines and bytes, and gives "No new version of PROPOSAL-s." its own line, where the block's head leaves the sha256 and bytes to the paste block". **CONFIRMED.** I diffed the seat's raw lines 63–82 against the record: hunk 1c1,3 is exactly this, and the seat's head reads "(sha256 and bytes in the paste block)".

6. L16–18: the references "raw §1 item 1" … "raw §4" in items 1–5, "raw §7" and "raw §7's" in item 9, and "item 10 reads "the raw" for "this raw", twice". **CONFIRMED.** Diff hunks 3,8c5,10 and 13,15c15,17.

7. L19: "the section heads are plain where the block's are bold, and the block's code marks are dropped". **CONFIRMED.** The S, C and D heads lose their `**`. The record holds 0 backticks; the head's path and `selftest.py`, `data/s/ids/`, `invocations.jsonl`, `--resume`, the schema names, `reads_per_session`, `cmp` and `10eebba` all appear plain.

8. L12 and L20–21: "with these differences, all of form" and "each bracket's word is the seat's: items 1–5's brackets differ only by the references' "raw", and item 11 reads "[yours]" in both." **CONFIRMED.** I normalized the seat's lines 63–82 by `sed`: strip `**` and backticks, add "raw " before the seven references, and turn "this raw" into "the raw". The diff against the record then leaves only the head hunk and the PI line. Items 6–11 are byte-identical in the raw diff. No difference is missed.

9. L22–24: the relay "to n-build, the message whole, between two lines of dashes, in a message of 44 lines that adds the coordinating session's checks and a reading of each item. The part between the dashes is equal by `cmp` to the record, and the sent text, extracted by `jq`, is equal by `cmp` to its file." **CONFIRMED.**
   - The relay's SendMessage `.input.message` by `jq -r` is `cmp`-equal to `sent_nbuild_all.txt` and to `blk_nbuild.txt`. It has 44 lines; lines 3 and 26 are ten dashes each.
   - Its lines 4–25 are `cmp`-equal to the record by `jq -r`. Lines 28–44 hold "What I checked by tool" and a reading of every item.
   - The coordinating session's own runs printed "RELAY PREP PASS", then "sends found: 1", "the sent message = blk_nbuild.txt, by cmp" and "its part between the dashes = the PI's record, by cmp".

10. L24–26: "No relay went to the dpo VERDICTS session or the other sessions … and item 9's classing of the dpo session's three reads asks nothing of it." **CONFIRMED.**
    - I listed every tool_use after the routing record up to the transcript's end at my check: Agent 1 (this check), Bash 43, Edit 2, Read 4, SendMessage 1, ToolSearch 1, Write 8, list_sessions 1, update_plan 3.
    - The one SendMessage went to n-build (recipient matched by its id prefix); no other message tool was used.
    - Item 9 reads "the dpo session's three reads … [inert]".

11. L25: "section C names the coordinating session alone". **IMPRECISE.**
    - Evidence: record line 15, the head, is "C (record hygiene; the coordinating session).". But item 9 names "Code's perl call" and "the dpo session's three reads", and item 10 names "n-build's [close line] with commit R's entry".
    - Fix: replace with "section C's head names the coordinating session alone".

12. L27–38: the items 1–8 summary ("Q-R (a): commit R, the package's changed files … [rule as raw §1 item 1]" through "PI-1: PASS on the seat's read; its raw, placed, goes in with 5a's commit [accept]"). **CONFIRMED.** Every bracket matches record items 1–8 word for word. The content matches the record and the seat's §1–§6; "changed files" is §1 item 1's own wording. See observation 6 on N6.

13. L39–43: block v3 "untracked and not ignored until then, and unchanged since placed: n-build's block of 2026-12-04, … (`2da1fcdd…32f0`, 388 lines, 29,460 bytes), placed by n-build on the PI's "Place both" (PI date 2026-12-05), by `cp -n` and `cmp`, from its scratch copy at the same sha256." **CONFIRMED.** The gate re-hash is item 55.
    - My checks: `shasum` with cut gave 2da1fcdd / 32f0; `wc` gave 388 and 29460. Porcelain status shows "??", and `check-ignore` exited 1.
    - The block's head reads "Code (the n-build session), PI date 2026-12-04".
    - The coordinating session's placement verify printed "…: 2da1fcdd…32f0 (full), 388 lines, 29460 B", "= its source in n-build's scratch, by cmp", "untracked", "status '??'" and "PLACEMENT VERIFY PASS".
    - n-build's placement report in `<transcript>` reads "Each file went in by cp -n and then cmp, untracked" and "Both sources were at their full sha256s". The hash today equals the placed one, so the file is unchanged.

14. L43–45: PI-1's download raw "(`cbb558fe…b474`, 196 lines, 9,804 bytes), stays untracked: it goes in with 5a's commit (items 2 and 8)." **CONFIRMED.** `shasum` with cut gave cbb558fe / b474; `wc -l` 196 and `wc -c` 9804; the scoped porcelain status shows "??". Record items 2 and 8 say the same. The file was not opened.

15. L46–47: "each extracted by `jq` from the coordinating session's transcript and each the answer to a question the coordinating session put:". **IMPRECISE.**
    - Evidence: the three `pi_words.txt` files are `cmp`-equal to `jq -r` of their records, and the repeat was extracted by `jq -j`.
    - The wrap-ups before "Seat decides (c)", "(ii) n-build downloads" and "Place both" each carry an ask, with buttons bearing those labels. The two wrap-ups before the repeat carry a recap and no ask. The closing message before it asks nothing ("Nothing new has come in since … I'm still waiting for the seat's answers.").
    - Fix: "each extracted by `jq` from the coordinating session's transcript, the first three each the answer to a question the coordinating session put:".

16. L48–50: "Seat decides (c)" (PI date 2026-12-04), "the button on the question of 2026-12-03 whether the runner changes go in (a) a commit R before commit A, (b) commit A, or (c) the seat's next sitting with D1, the commits waiting." **CONFIRMED.**
    - The closing message before it (UTC-dated 2026-12-04, PI's 2026-12-03, after window 3's close) lists (c) hold for the seat's next sitting with D1, (a) a separate commit R before commit A, and (b) inside commit A.
    - Its wrap-up has ask "Where should the runner changes be committed?", actions "Seat decides (c)" and "Commit R first (a)", and recap "Both commits wait on your answer".
    - The record is the plain string "Seat decides (c)", of human origin.

17. L50–52: "Under (c), n-build drafted block v3 for the seat, with Q-R and D1, r3's notes N2 and N4–N7, its readings in kit7 and b3, window 3 and m74's withdrawal, and its departures; it wrote v1, v2 and v3, each checked by the coordinating session's tool before the next." **IMPRECISE.**
    - The block's headings are §1 Q-R; "§1a. Q-5a: where 5a's commit falls (new in v2)"; §2 D1; §3 N2, N4, N5, N6, N7; §4 readings; §5 window 3 and m74; §6 departures. The coordinating session's own placement question described v3 as asking "Q-R …, Q-5a …, D1's scope".
    - The checks part holds: "BLOCK V1 CHECK PASS", "V2 FORM AND COUNT CHECK PASS", "V3 FORM PASS" and "V3 CLAIMS CHECK PASS", each before the next version.
    - Fix: "with Q-R, Q-5a and D1, r3's notes N2 and N4–N7, …".

18. L53–54: "(ii) n-build downloads" (PI date 2026-12-04), "choosing (ii), the download at the checkpoint's pinned revision, the seat's view, over (i) a copy from the pod and (iii) another session's copies." **CONFIRMED.**
    - The closing message before it offers "(ii) n-build downloads them from [the hub] at the pinned revision … This is the seat's view", "(i) The pod session copies them from the volume" and "(iii) Another session's checked copies".
    - The wrap-up's actions are "(ii) n-build downloads" and "(i) Pod copies them".

19. L54–57: "checked n-build's window request by tool before the grant (n's ids manifest at its blob, the pinned revision at its records, `curl` the script's only network tool, its writes in its own scratch); the window ran its four steps, each its own call, each PASS". **CONFIRMED.**
    - I read `pi1-grant/precheck.sh` as a file. Its run, before the grant, printed "ok blob 3b8682db…ac18 at HEAD and at 516b60f", G-DATA, G-ACQ and LOCK-n revision lines "ok", and the external-command list. It also printed write lines, "ok dl/ absent, out/ empty" and "PI-1 PRECHECK PASS".
    - The grant (`msg_grant.txt`) reads "curl is its only network tool" and "Writes go to S/pi1/out/ and S/pi1/dl/ only".
    - n-build's report reads "Steps 1–4 each PASS with exit 0 and 0 bytes of stderr, run in order, each its own call". See observation 4.

20. L57–58: "the coordinating session's close check passed: each config at n's manifest's sha256 and size, fetched at the pinned revision, nothing used." **IMPRECISE.**
    - Evidence: I read `close_pi1.sh` as a file and checked its run's output. dl/ holds exactly the two files; each is "= n's manifest's, in full", at 4869 B and 581 B. x-repo-commit is the pinned revision. out/ holds exactly the 17 named files; steps 1–4 exited 0 with 0 B of stderr; the raw is cbb558fe…b474; it ended "PI-1 DOWNLOAD CLOSE CHECK PASS".
    - No check tests use. "nothing was used" is n-build's report, and step 2's own last line reads "not yet checked and not used".
    - Fix: "each config at n's manifest's sha256 and size, fetched at the pinned revision, `dl/` and `out/` holding only the files n-build's report names; n-build reported nothing used."

21. L58–59: "The seat reads the raw PASS (item 8)." **CONFIRMED.** Seat §6 is headed "read — PASS"; record item 8 reads "PI-1: PASS on the seat's read".

22. L60–63: "Place both" (PI date 2026-12-05), "the button on the question whether n-build places block v3 and the download raw under `results/raw/` for the seat. n-build placed both; the coordinating session's verify passed: each file at its sha256, lines and bytes, equal by `cmp` to its source and untracked; 36 untracked, no tracked change, nothing staged." **CONFIRMED.** The wrap-up has ask "Place seat block v3 and the download raw in results/raw/ for the seat?" and actions "Place both" and "Place v3 only". The verify printed "36 untracked (34 + the two), 0 tracked changes, none under data/, the two under results/", "nothing staged" and "PLACEMENT VERIFY PASS".

23. L64–66: "later on 2026-12-05 the PI pasted the routing of 2026-12-03 again, with "Route as given". By `jq` and `diff`, its head and items 1–10 are byte-identical to the record committed at `10eebba`, and its item 11 reads "[yours]", the seat's word, where the record reads "[push]"." **CONFIRMED.**
    - I diffed lines 10–31 of `results/raw/2026-12-03_s-v4-and-ganl-answers_pi-routing.md` against `jq -r` of the repeat. The only differences are three lines added at the head (two blank lines and a paste tag), item 11 ("[push]" against "[yours]"), and the PI line ("PI:", a closing tag, a blank line and " Route as given").
    - The coordinating session's own `jq` and `diff` comparison printed the same.
    - The seat's raw at 10eebba, line 84, reads "11. These commits [yours]."

24. L66–67: "All of it had been done at `10eebba` and push #38; the coordinating session acted on none of it and told the PI so." **IMPRECISE.**
    - The committed 12-03 routing has item 6, "PI-1: the PI's word, still owed; … [yours]", which the PI answered on 2026-12-04. Its item 10 has n-build's close line "with G-ANL-s's commit A, on the pre-build", which is still to come.
    - The coordinating session's own message after the repeat says "n-build's close line on the pre-build still to come, which goes in with commit A. PI-1, which you answered on 12-04". See also observation 7.
    - The rest holds: no SendMessage, commit or push between the repeat and the routing. Its message reads "I did nothing with that paste … I sent nothing to n-build or the dpo session, and committed and pushed nothing."
    - Fix: "All of it had been done at `10eebba` and push #38 but item 6, PI-1, which the PI answered on 2026-12-04, and item 10's close line by n-build on the pre-build, which goes in with commit A; the coordinating session acted on none of it and told the PI so."

25. L68–70: "**Window 3 (G-ANL-s's battery, kit7 and kit3), on `10eebba`,** granted by the coordinating session on 2026-12-03 after its checks by tool, run and closed the same day, its close check PASS. The seat recounts its figures from the window raws at R's and A's entries (item 6)." **IMPRECISE** (the description; the rest holds).
    - The request as relayed reads "window 3 requested: the s package's changes (kit7) and the analyzer's restatement (ganl kit3)". The precheck's head reads "(kit7: the s package's changes; ganl kit3: the analyzer draft b3)".
    - The runs printed "PRECHECK PASS", the grant was sent, and the close check printed "WINDOW 3 CLOSE CHECK PASS", all on the PI's 2026-12-03 (UTC-dated 2026-12-04). Record item 6 and seat §5 give the recount.
    - Fix: "**Window 3 of G-ANL-s (kit7, the s package's changes, and kit3, the analyzer's restatement), on `10eebba`,**".

26. L71–74: `10eebba6661b7960f191fb1fe29fbefe2d4dcebb` and its subject, "on `aabcb47`"; "`10eebba`'s entry named `aabcb47` in full". **CONFIRMED.** `git rev-parse HEAD` matches. `git log -1 --format='%H %s'` and `%P`, with item 3's pathspec plus the campaign's exclusion, give the subject and parent aabcb47d4fbe… (equal to `git rev-parse aabcb47`). The full hash appears once in RESULTS.md at HEAD, at line 140. The close line carries the verify, the screen and push #38.

27. L75: "**Item 11, the push:** "[yours]", the PI's own word." **CONFIRMED.** Record item 11. The rest of the bullet is item 55.

28. L79–84: the PI-1 grant departure. **CONFIRMED.**
    - The coordinating session's masked `cat -n` of the request (2026-12-04), request lines 110–115, reads: "Twice in this stretch a `cd` through the checkpoint folder's glob … ran in the session's own shell" and "the reads were `ls -la` and `jq`".
    - `grep -c 'ls -la' msg_grant.txt` printed 0.
    - Raw (G), `results/raw/2026-11-28_held-notes-and-observations-classing_design-to-code_answers.md` line 15, §1 item 2, reads "Form note: name-only everywhere, so that the sweeps need not tell scratch from record."
    - Its call of 2026-12-05 was `find data -mindepth 2 -maxdepth 2 \( -name ckpt -o -name reports \) -prune -print`. It printed, masked, ckpt and reports only under the Q-F3 campaign's folder, m, n and p.

29. L85–88: the bracketed exclusion "in the gate, stage and verify scripts of `10eebba`'s commit, and on 2026-12-04 in its admit-lines `git grep` and in the scoped `git status` of its PI-1 close check, which printed counts only." **IMPRECISE.** I searched the coordinating session's tool_use inputs for the bracketed data-folder form.
    - On the PI's 2026-12-03 the form also sits in:
      - `prepush.sh` (run for push #38) and `prep.sh` (run twice);
      - two Bash calls of the 10eebba work: a status and ls-files check, and `git diff --numstat` and `--name-status` of f4cb744..aabcb47;
      - the 10eebba values-check brief's pathspec rule;
      - window 3's `precheck.sh`, `steps14_k7.sh`, `step5_k7_steps67_k3.sh` and `close_w3.sh`, each run and each using the array in git commands;
      - two more Bash calls.
    - On 2026-12-04 it also sits in `git grep -c -F 'PI-1' HEAD`, which printed eleven file names with counts. The admit-lines `git grep -l -i 'admit'` printed file names, not counts; only the close check's status printed counts alone.
    - Its own message to the PI that day said "Twice today".
    - Fix: "…: on 2026-12-03 in the gate, stage, verify, pre-push and prep scripts of `10eebba`'s commit, two Bash calls of that work and its values-check brief, and in window 3's pre-grant, step and close scripts and two Bash calls; and on 2026-12-04 in its `git grep -c` for PI-1 (file names with counts), its admit-lines `git grep -l` (file names) and the scoped `git status` of its PI-1 close check (counts only)."

30. L88–89: "It has written the form plain since it saw the slip on 2026-12-04." **CONFIRMED.** After its message of 2026-12-04 noting the slip, the search for the bracketed data-folder form returns nothing. Its later scripts (the placement verify, the seat-raw check) write the exclusion plain.

31. L90–92: "`ls -la` of scratch folders of its own (window 3's folders and folders of 2026-12-04) and of n-build's (`pi1chk/`, with sizes; `kit7/`, with modes and sizes), printing sizes and dates, a form outside raw (G) §1 item 2; names-only listings since 2026-12-05." **IMPRECISE.**
    - There were four `ls -la` calls on the PI's 2026-12-04. Two were of its own folders (window 3's `close/` and folder, and the 2026-12-04 folder with two subfolders) and printed whole lines, with sizes and dates.
    - The pi1chk listing went through awk to size and name, and the kit7 listing to mode, size and name: no dates.
    - No size, time or long-listing form appears in its Bash calls after the kit7 listing; the only hits are grep patterns naming "--stat".
    - Fix: "`ls -la` of scratch folders of its own (window 3's folders and folders of 2026-12-04), printing sizes and dates, and of n-build's (`pi1chk/`, cut to sizes; `kit7/`, cut to modes and sizes), a form outside raw (G) §1 item 2; names-only listings since 2026-12-05."

32. L93–95: "its note to n-build and its first message to the PI of 2026-12-05 called n-build's `git show --stat` on named commits a slip in the listing form. The seat's raw at `10eebba` (its line 63) admits that form as used". **IMPRECISE.**
    - The note to n-build (2026-12-05) reads "2. The --stat calls. … These too are the listing form only." The message to the PI on n-build's sweep reads "So these are slips in how commands were written".
    - That message was its fifth text to the PI that date, after texts on the placement and on n-build's stat departure. Its next report that day carried "A correction to my last message: the seat's own answer at 10eebba (line 63) allows `git show --stat` …".
    - Line 63 of `results/raw/2026-12-03_s-block-v4-and-ganl-prebuild-answers-and-dpo-C-classing_design-to-code_answers.md` (blob equal to HEAD's) reads "`git show --stat` on a named commit touching no ckpt or reports path is permitted as used."
    - Fix: "its note to n-build and its message to the PI on n-build's sweep report, both of 2026-12-05, called …".

33. L96–101: the dpo VERDICTS session's two prints. **CONFIRMED.**
    - Its message after push #38 reads "1. Line 14 of 679122e's commit message, shown whole in tool output once … names the campaign folder plainly" and "2. My Read of the C raw's lines 283–338 displayed its line 321, which names the same folder plainly". It adds "neither was in any argv" and "check_note_679122e.zsh wrote 679122e's whole message to one scratch file … (three runs, the same file). Nothing was printed from it."
    - The three earlier reads are in RESULTS.md lines 133–135 at HEAD; item 9 classes them inert.

34. L102–103: "n-build's own departures since 2026-12-01 … go in its G-ANL-s entries … not here." **CONFIRMED.** Notes to n-build of 2026-12-05: "carry it in the G-ANL-s entry's declared departures (commit A's entry)". Message to the PI: "It will declare them all in its G-ANL-s entry, the one that goes with commit A".

35. L104–107: the four held items. **CONFIRMED.** RESULTS.md lines 149–152 at HEAD hold the same four.

36. L110–111: "The coordinating session ran nothing on a model." **CONFIRMED to date.** In its Bash calls since 10eebba's commit, the only command lines naming python are two `ps … | grep -i python` process checks. The commit-time clauses are item 55.

### checked_close_10eebba.md

37. L1–3: "PI date 2026-12-05 … the third sitting of the seat's thread … item 10 of section C". **CONFIRMED.** The seat's raw line 3 reads "the third sitting of this thread". Record item 10, in C, reads "the coordinating session's on 10eebba's entry [route]".

38. L3–6: the full sha256 `1fe05d30014968d8f2d8ae142126dcf81957630afbdfd165b45b618bfef43cc8` and "(item 10, "[route]")". **CONFIRMED.** It equals my `shasum` (`grep -c -F` printed 1). The commit is item 55.

39. L8–10: "GATE PASS before the commit and VERIFY PASS after it: one parent, `aabcb47`; eight files added under `results/raw/` and RESULTS.md modified, each blob equal to its source; the message byte-equal to its file; 2,097 lines added, none removed." **CONFIRMED.**
    - The gate ran before the commit call and printed "staged name-status as wanted (9 paths)", nine "= its source", "added 2097 … removed 0 (want 0)" and "GATE PASS".
    - The verify printed "ok one parent, the one named" (run with aabcb47), nine "at the commit = its source", "ok the message = msg.txt", "added 2097, removed 0" and "VERIFY PASS".
    - Reading `verify.sh`: blobs are compared by rev-parse against hash-object, and the message by `cmp`.
    - `git show --name-status` with the pathspec printed 8 A under results/raw/ and 1 M RESULTS.md.

40. L11: "six classes CLEAR, with no match line; gitleaks 0 findings; gl5 exit 0." **CONFIRMED.** `screen.txt`: the RANGE line equals aabcb47's full hash to 10eebba's full hash (count 1). Six lines read "0 distinct; inside: 0 -> CLEAR" (count 6). `gl.json` has `jq length` 0, and `gl5.txt` reads "gitleaks findings: 0" and "gl5 exit=0". No matched string exists to print.

41. L12–13: the seat's reading "(R:24–169), with HEAD equal to origin's main and nothing unpushed, and the values-check raw's observations and departures." **CONFIRMED.** The seat's raw line 3.

42. L14–17: "inert, with no strike (item 9; the seat's raw §7, sixth bullet)"; the print of line 14, "which the entry declared: inert (item 9; §7, fourth bullet)"; and the two checks that failed once, "observations, not departures (§7, sixth bullet)". **CONFIRMED.** §7's fourth bullet is the print; its sixth is "The `10eebba` checker's … Each inert, no strike … two checks that failed once before passing … are observations, not departures". RESULTS.md lines 131–133 at HEAD declare the print. See observation 5.

43. L18–19: "#38, `aabcb47..10eebba` (`10eebba` alone), on the PI's item 11, "[push]" (PI date 2026-12-03), after the verify, the screen and the pre-push check; origin's main read back equal to `10eebba`." **CONFIRMED.** The calls ran in order: verify, screen, pre-push ("PREPUSH PASS"), then the push ("aabcb47..10eebba … -> main"). The read-back printed "origin main = 10eebba…" and "ORIGIN CHECK PASS (push #38, aabcb47..10eebba, 1 commit)". The 12-03 routing's item 11 is "[push]".

### checked_routing_raw.md

44. L1 and L3: the title; "One message of the PI in chat, under the PI date its block gives, 2026-12-05. It routes one untracked file the seat placed: … (sha256 `1fe05d30…3cc8`, 21,147 bytes, 82 lines)". **CONFIRMED.** See items 1–3.

45. L5: "extracted by `jq` … reproduced byte for byte … a plain string of human origin with no paste markup, its last line ended by the newline the extraction adds. It is 22 lines: a routing block of 20 lines, a blank line, and the last line, the slot … "PI: ___" (the raw's line 82)". **CONFIRMED.**
    - `jq -j` of the record is `cmp`-equal to `pi_msg.txt`: 2645 B, with no final newline.
    - `jq -r` is `cmp`-equal to `pi_rec_raw.txt`: 2646 B, 22 lines.
    - The record's origin kind is human, and the seat's raw line 82 is "PI: ___".
    - The coordinating session's extraction call printed "user text records holding the header: 1".

46. L5: "The coordinating session relayed the message whole to n-build." **CONFIRMED.** See item 9.

47. L9–32: the fenced block. **CONFIRMED.** `cmp` of `sed -n '10,31p'` against `jq -r` of the record exited 0. Lines 9 and 32 are "```text" and "```", and the file ends with a newline.

### checked_msg.txt

48. Its form: ASCII only, the co-author line last. **CONFIRMED.** `LC_ALL=C grep -c '[^ -~]'` printed 0, and tabs 0. Line 3 is the co-author line and line 2 is blank.

49. "(results/raw/2026-12-05_…_answers.md, 1fe05d30...3cc8) and block v3 (results/raw/2026-12-04_s-ganl_code-to-design_commit-R-and-D1.md, 2da1fcdd...32f0, placed on the PI's "Place both")". **CONFIRMED.** Cut abbreviations, and items 13 and 22.

50. The rulings summary, "Q-R (a) … every departure the seat classes inert". **CONFIRMED.** Record items 1–9 and seat §1–§7; §7 classes every listed departure inert, and the seat's own slip is corrected by a dated note under item 9's "[inert]".

51. "With it: the PI's routing raw (the message as jq extracted it, byte for byte); the coordinating session's close line … push #38); and the entry … records the PI's words since 10eebba ("Seat decides (c)", "(ii) n-build downloads", "Place both") and the repeat …, adds the dpo VERDICTS session's two late prints, and declares … its sweep stays held. Relay verbatim to n-build (the message whole), equal by cmp." **CONFIRMED.** Items 9, 26, 33, 35, 45 and 47.

52. "item 11 ("[yours]") is the PI's word". **CONFIRMED.** Record item 11. The commit-time clauses are item 55.

### Placement

53. `checked_RESULTS_draft.md` is HEAD's RESULTS.md with the entry after line 23 and the close line after line 168. **CONFIRMED.**
    - `cmp` of `{ git show 10eebba:RESULTS.md | sed -n '1,23p'; cat entry; … '24,168p'; cat close; … '169,$p'; }` against the draft exited 0.
    - The counts add up: 45,346 + 112 + 19 = 45,477.
    - Line 22 is "## Log — Phase 2", 23 is blank, 168 is "    screen.", 169 is blank and 170 heads aabcb47's entry. The worktree's RESULTS.md is `cmp`-equal to HEAD's.
    - The three link texts equal their targets; the routing raw's path is still free.

54. Widths and endings. **CONFIRMED.** With `LC_ALL=en_US.UTF-8 grep '.\{119,\}'`, only the link lines exceed 118 characters (entry 6, 9 and 41; close line 4); non-link lines at 119 or more number 0 in each file. `tail -c 2 | od -c` shows the entry ending "\n\n" and the close line ".\n".

### State and the future

55. **NOT CHECKABLE** (commit-time and later):
    - the gate's "re-hashed equal in full" (entry L39);
    - "committed here" and "Committed by path …" (entry L3, L7, L109), and the close line's "is committed by path in the commit that adds this line";
    - "The commit-time count of the home-folder prefix over the staged diff is 0" (entry and message);
    - "asks the PI after this commit's verify and the screen; the commit does not go to origin's main without that word" and "Not pushed at commit".

    Today: the home-folder prefix count is 0 in the four texts, the seat's raw and block v3. results/raw holds exactly three untracked files (block v3, PI-1's raw, the seat's raw), so after the planned commit only PI-1's raw would remain untracked.

## Observations

1. **More bracketed exclusions, earlier.** The same bracketed exclusion appears earlier than 10eebba's routing work, in records UTC-dated 2026-12-03 from that date's first hours (the PI's 2026-12-02 into 2026-12-03). It sits in aabcb47's commit kit (stage, gate, verify and pre-push scripts), its placement and stats calls, and the window 1 and window 2 checks. RESULTS.md lines 24–400 at HEAD (10eebba's and aabcb47's entries) hold no declaration of it. The 10eebba values-check brief wrote it into its pathspec rule, so that checker's git commands may carry it too. This is for the held sweep; not counted here.
2. **An own long listing missing from the list.** An `ls -la` of the coordinating session's own scratch folder of 2026-12-02 (a record UTC-dated 2026-12-03, PI date 2026-12-02) printed whole lines. It is not in this entry's list nor declared in the two prior entries. For the held sweep.
3. **"Twice" versus three.** Its 2026-12-04 message to the PI on the slip says "Twice today". The records show three such calls that PI day (item 29).
4. **The basis for "curl is its only network tool".** The PI-1 pre-grant check printed `dl.sh`'s external commands, git six times among them, and asserted nothing about git. "curl is its only network tool" rests on the coordinating session's reading of those git calls as local, not on an assertion of the check.
5. **"Its" in the close line.** Close line L16, "Its two checks that failed once before passing", sits under a bullet headed "Its values-check's departures". The seat's words are "The coordinating session's two checks"; writing that removes the ambiguity.
6. **N6's wording.** Entry L33's "clause (iv) wherever the interval lies against the mean's sign" blends the routing's "is against" with the raw's "lies on one side of 0 against". It is unquoted, so not scored.
7. **The relay already says it.** The relay to n-build (its line 41) already says n-build's close line on the pre-build "still goes with commit A (the 12-03 routing's item 10)", which agrees with item 24's fix.
8. **Provenance of the checked copies.** The five checked copies match the manifest and the digests the coordinating session's draft build printed ("BUILD PASS"). That session kept writing kit scripts after this check began; nothing in the checked copies changed.

## My own departures

- **Transcript:** about 77 Bash calls over `<transcript>`, all `jq`. About 19 of them used `sed -n` line ranges (up to about 370 lines) as the pre-`jq` filter in place of `grep -F`. Two used a broad `grep -F '"name":"Bash"'` prefilter and printed counts and a few lines.
- **Prints beyond a finding's need:**
  - record ids and UUIDs: one in the extraction's match line, three in the repeat comparison's, two UUID-named files in a name-only listing of `<own>/s2026-12-05/repaste/`, two prefixes of n-build's session id, and one full session id in a cross-session header of a scratch copy;
  - local paths and the user name, in tool-call listings, script reads and one `ls -la` owner column;
  - clock times, in record timestamps;
  - the memory folder's file paths, as targets of the coordinating session's Read and Edit calls (nothing listed, globbed or read there);
  - the campaign folder's plain name, inside the coordinating session's pathspecs in three printed commands or scripts;
  - the hub organization's name, the hub repository's name (family word masked) and the hub's host name, in n-build's window report and a URL template;
  - the co-author email address, in two reads;
  - other sessions' messages in full (n-build's two reports, masked; the dpo message, masked) and block v4 and v2 lines from an old output.

  All were tool output only; none enters this report.
- **Read tool:** 13 calls: the brief, the four texts, the seat's raw, `sent_nbuild_all.txt`, `build.sh`, `verify_place.sh`, the PI-1 `precheck.sh`, `msg_grant.txt`, `close_pi1.sh` and `msg_close.txt`.
- **git forms outside item 1's literal:**
  - `git show 10eebba:RESULTS.md`: about 10 calls (ranges, greps, `wc`, `cmp`);
  - `git check-ignore -v`: 2 calls, which printed nothing and exited 1;
  - `git rev-parse` of plain revs: 2 calls.

  Permitted forms used: a porcelain status scoped to results/raw (1); `git log --format` ids and subjects with the pathspec (2); `git show --name-status` and `--name-only` with the pathspec (2); `git ls-files` with the pathspec, filtered (2); `git rev-parse <rev>:<path>` with `git hash-object` (1).
- **Counts outside data/:** `wc -l` and `wc -c` in about 14 calls, on the texts, the raws, PI-1's raw (by `wc` only), scripts and side files. `grep -c` in many calls.
- **Content prints and searches of single named files:**
  - RESULTS.md at HEAD;
  - raw (G) (2 calls) and raw (J) (2);
  - the 12-03 seat raw's line 63, the 12-03 routing raw's lines 1–31, block v3's headings and lines 1–8, and the 12-03 values-check raw's head and marker counts (0 and 0);
  - scripts and side files in `<own>`.

  No content search over the tree.
- **Listings:** 7 name-only `ls` calls in `<own>`, and 1 `cat` (`checked_manifest.txt`).
- **Redirects:** about 8 `2>/dev/null`; nothing written to any file (process substitution only).
- **Loops:** about 24 small ones, over 2–7 files, timestamps or script names.
- **Exit-1 calls:** three: a diff by design; a print whose trailing `grep -v` matched nothing; a `grep -c` printing 0.
- **Rules kept:** no guard word in any command text (bracketed patterns only) and no marker-named path as an argument. The memory folder and other sessions' scratch were untouched. PI-1's raw got only `shasum`, `wc` and a scoped status. Nothing under `data/*/ckpt`, `data/*/reports` or the campaign's folder was touched, and no Q-F3 raw was opened. No network; no interpreter but `shasum` and `jq`.

## Tallies

55 items: 45 CONFIRMED, 9 IMPRECISE (11, 15, 17, 20, 24, 25, 29, 31, 32), 0 FAIL, 1 NOT CHECKABLE (55). 8 observations.
