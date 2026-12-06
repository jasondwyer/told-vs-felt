# Values-check: the coordinating session's notes on the PI's routing of the seat's answers to the C-1 block

2026-12-06, the routing's PI date. Code (the coordinating session). The blind values-check of its notes on the PI's
routing of the seat's answers to n-build's C-1 block (PI date 2026-12-06; "route as given"), as returned, with every
disposition.

**What was checked.** One blind pass by a subagent, over these drafts:
- the entry's draft (sha256 `e40d7ff2…6869`, 88 lines);
- the coordinating session's close line on `c1617c4`'s entry (`b63f6756…99d7`, 28 lines);
- the routing raw (`45951c14…b9b1`, 30 lines);
- the commit message's draft (`d2597e1d…32da`, 3 lines);
- their placement in a draft of the new `RESULTS.md` (`39a2a62f…f16e`, 45,621 lines).

No window was open on the laptop during the pass: window 4 had closed before the routing, and kit9's window was
granted after the pass returned. The pass was read-only: its tools were `Bash`, `Read` and the hand-back; its commands
hold no `tee`, git write or file operation, and redirect nothing into a file. It ran no Python, and none of its
commands names the interpreter plainly.

**The checker's brief** was a file in the coordinating session's scratch folder (sha256 `c94c3ee2…d64b`, 101 lines),
named in the Agent call's prompt by its path and full sha256, with its main bars restated. The subagent confirmed the
brief's sha256 before anything else and read it whole. The brief is not committed, because it names the local roots in
full. It:
- named the sources: the seat's raw, read whole; the C-1 block, by sha256, lines, bytes, tracking and ignore state,
  and read for what a claim needs; PI-1's download raw, by sha256, lines, bytes and tracking only, never opened, read
  or searched, because it names the checkpoint family's hub repository; the repository at `c1617c4` (`c1617c4`'s and
  `10eebba`'s entries, `c1617c4`'s routing and values-check raws, the seat's raw at `c1617c4` (its §7), and the list
  of record v2); the PI's routing record in the coordinating session's transcript, with its extraction; the relay to
  n-build and its copies, with n-build's transcript read by one form only, for the one record that holds the relay;
  the PI's words since `c1617c4` and what the coordinating session asked of the PI; the coordinating session's own
  checks and messages for `c1617c4` and push #39, window 4 and the C-1 block, and its work since the routing; and
  `c1617c4`'s screen records;
- told the checker that the transcript's compaction summaries are not sources, and that a record's UTC date may fall
  on the day before or after its PI date;
- quoted the list of record v2's items 1–5 verbatim, from `2026-11-10_list-of-record-v2_design-to-code_answers.md`
  (its lines 18–22);
- barred any interpreter but `shasum` and `jq` (with `jq` over the coordinating session's transcript, the one record
  of n-build's, the `.jsonl` copies beside the texts, and the screen's `gl.json` for counts and comparisons only), an
  interpreter's name written plain in a command, any write and any network; a whole-tree `git status` and any content
  search over the tree; anything under `data/*/ckpt`, `data/*/reports` or the campaign folder, and the Q-F3 raws; the
  memory folder, other sessions' folders and the side-session notes folder; guard words in any command text, and any
  path holding a guard word as an argument; the campaign folder's plain name anywhere but in a pathspec; long and
  time-ordered listings, an unpruned `find`, and `git ls-tree` but with `--name-only` or `--object-only`; and printing
  a matched string from the screen's records;
- set item 3's pathspec, with the campaign folder's exclusion written plain, on every git command over the tree or a
  range;
- barred from the report local paths, session ids, the user's name, any email address or email domain, any address or
  port, the volume's host name, and clock times.

**The report** is in §2, extracted verbatim by `jq` from the subagent's hand-back, its `SubagentHandback` call in its
own transcript, byte for byte, with no mask: 224 lines as `jq -r` wrote them (the message's 223 newlines, its last
line ended by the newline `jq` adds; sha256 `b415f174…b796`).
- It is equal by `cmp` to the hand-back as the coordinating session's transcript records it, in each of its five
  copies there, with the harness's two-space indent stripped; the harness's frame follows it there.
- It names no local root. Its `<repo>`, `<own>`, `<transcript>` and `<nbt>` are the repository, the coordinating
  session's scratch, its transcript and n-build's.
- Its tool calls, by a count of distinct tool-use ids in its transcript: 93 `Bash`, 19 `Read` and the hand-back.

**Totals:** 36 items (30 CONFIRMED, 4 IMPRECISE, 0 FAIL, 2 NOT CHECKABLE) and 7 observations.

## 1. Dispositions

- **The four IMPRECISE items,** applied in the checker's words:
  - item 11 (the push word named as item 9's, where no ask had named an item 9): now "the word on push #39 of
    `c1617c4` (item 11 of the routing of 2026-12-05, "[yours]", which this routing's item 9 restates)"; the
    coordinating session read that item 11 at `c1617c4` by tool, "These commits [yours].";
  - item 16 (python in five command texts, which left out a line of a script): now "five command texts and one line of
    a script", with four process checks, the fourth at line 247 of window 4's pre-grant check script, which ran twice
    before the grant; the coordinating session read that line and found the two runs by tool;
  - item 17 (the prints in tool output, of which the records hold more): applied in the checker's words, the count the
    held sweep's; the coordinating session adds, in the same bullet, the prints of the same classes after the pass;
  - item 29 (the second pre-push check, which also added three hash checks): now "its checks unchanged but for the
    untracked files … and three hash checks added"; the coordinating session diffed the two scripts by tool.
- **The NOT CHECKABLE items** (9 and 21): what the commit makes true, the gate's re-hash of the C-1 block and the
  commit-time count of the home-folder prefix, met by the gate and the verify.
- **The observations:**
  - 1, the seat's raw §6 anchors, which count from the first line of `c1617c4`'s entry: given to the seat in the
    entry as an observation, the raw committed unchanged; the coordinating session read the lines at `c1617c4` by
    tool;
  - 2, the last compaction record after the routing record in file order: noted; no text rests on file order;
  - 3, a record's uuid in two command texts and two whole reads of n-build's transcript: declared in the entry, for
    the seat; the coordinating session found both by tool;
  - 4, the `cmp` with n-build's scratch copy after the routing, on the same PI date: noted; "checked it that day"
    stands;
  - 5, the interpreter's name in an `echo` label of a script of the coordinating session's: applied, the label
    reworded before the script ran;
  - 6, the pre-grant fix's network count, which still reads the whole file: noted; the entry's "that check" is the
    git-write check;
  - 7, the record form admitting no byte compare: noted; the entry's `cmp` claims are of texts, not records.
- **The checker's own departures,** in its report's last section, as it states them: for the seat to class. Among
  them: 19 `Read` calls, two of them over RESULTS.md, which showed the checkpoint family's name; about 55 calls on the
  coordinating session's transcript, each with a `grep -F` prefilter, about 15 of those broad; prints beyond a
  finding's need, in tool output only (tool-use ids; masked command texts and outputs; eight closing messages of the
  coordinating session, the window-4 grant and n-build's window-4 report, whole and masked; the memory folder's file
  paths once, as Edit targets, nothing there listed, globbed or read; dates, counts and booleans); the brief's
  clock-time strings and two ten-character session-id prefixes as keys in its command texts, no clock time printed to
  its knowledge; one `jq` over the copy of n-build's record, which printed its origin field with the coordinating
  session's full session id; two calls on n-build's transcript with six pipelines, three in the brief's form and three
  not (a raw `cmp` that printed a byte position and the copy's full local path; a `shasum` that printed an
  eight-character digest prefix; a `grep -f` that failed out of memory); git forms without item 3's pathspec over one
  file or plain revisions; three name-only `ls`; loops, `cd` prefixes and process substitution; full local paths in
  tool headers, about six times; the campaign folder's plain name inside pathspecs in four scripts it read; and the
  co-author address in reads of the message and two scripts.
- **Edits after the check:** the four applications; observation 1's note and observation 3's declaration; four
  additions written after the pass: kit9's window (granted after the pass returned), the prints of item 17's classes
  after the pass, four command texts after the seat's form note that named the interpreter plainly, with the item-16
  bullet's last sentence, the coordinating session's undertaking on that form, restated there, and a write outside its
  scratch during kit9's close check; the values-check's own lines in the entry and the message, and the message's
  account of the entry; and the rewraps they needed. Checked by tool, by a word diff of each checked copy against its
  final text, each hunk an application, an observation's change, a post-pass addition, a rewrap or a fill. No second
  pass was made.

## 2. The report, as returned

# Values-check: the coordinating session's notes on the PI's routing of the seat's answers to n-build's C-1 block (after `c1617c4`)

The brief's sha256 matched (`c94c3ee2…bd64b`). `checked_manifest.txt` verified all five frozen texts, and each text equals its build output (`entry_final.md`, `close_c1617c4.md`, `routing_raw.md`, `msg.txt`, `RESULTS_new.md`) by `cmp`. Roots are written below in the brief's short forms.

## Items

**1.** checked_entry.md L1–4: "(PI date 2026-12-06; "route as given"): the seat's raw and the C-1 block, committed here unchanged by path, with a close line on `c1617c4`'s entry; `c1617c4` pushed as #39 on the PI's "Push what you hold"; item 9, the push of this commit, reads "[yours]"."
**CONFIRMED.** The PI's record (`grep -F` on its timestamp, then `jq`): its block opens "PI date 2026-12-06." and ends "PI: route as given. Push what you hold." Item 9 reads "9. c1617c4 and these commits [yours]." The push read-back gave origin's main as `c1617c4` (item 28).

**2.** checked_entry.md L5–8: "re-hashed equal to the routing's head by tool (sha256 in full, 69 lines, 16,846 bytes), untracked and not ignored, with HEAD at `c1617c4` and origin's main then at `10eebba`, and read whole … (sha256 `742ec0b5…bfd0`) … It brings no new version of PROPOSAL-s."
**CONFIRMED.**
- `shasum` gives `742ec0b5…bfd0` (by `cut`), equal to the record's head in full. `wc` gives 69 lines and 16,846 bytes.
- The porcelain status scoped to `results/raw` shows `??`. `check-ignore` exits 1.
- The coordinating session's check after the routing printed the full sha256, 69 lines, 16846 bytes, HEAD `c1617c4`, and `10eebba` for the tracking ref. Its Read of the raw after the routing has no offset or limit.
- The PI's line 3 reads "No new version of PROPOSAL-s."

**3.** checked_entry.md L9–13: "(sha256 `45951c14…b9b1`, 30 lines): the PI's message, a plain string with no paste markup, as `jq` extracted it from the record: a block of 18 lines, a blank line, and the slot … filled as "PI: route as given. Push what you hold.""
**CONFIRMED.**
- The routing raw is `45951c14…b9b1`, 30 lines.
- There is one record at the brief's timestamp: type user, userType external, content a string, origin kind human. It has no paste-, image- or attach-named key, and 0 paste markers.
- `jq -r` gives 20 lines and 2,200 bytes: lines 1–18 the block, 19 blank, 20 the filled slot.
- `pi_rec_raw.txt`, `pi_msg.txt` and `pi_record.jsonl` each equal the record by `cmp`.

**4.** checked_entry.md L13–22: the stated differences, "all of form": the three-line head; "raw §1", "raw §2", "raw §3" in items 1–3 and "raw §6" in item 7; "the raw" for "this raw" twice in item 8; plain section heads and no code marks; "each bracket's word is the seat's … item 9 reads "[yours]" in both."
**CONFIRMED.**
- The seat's raw lines 52–69, with `**` and backticks stripped by `sed`, equal `seat_s7_plain.txt`.
- Diffed against the record, they differ only at the head (one line against three), items 1–3, items 7–8 and the slot. Items 4–6, item 9 and the section heads are equal.
- The brackets are [rule as raw §1–§3], [accept]×2, [go], [inert], [route] and [yours]. They differ from the seat's only by "raw".
- `s7_mapped.txt` differs from the record only at the head and the slot. The entry misses no difference.

**5.** checked_entry.md L23–28: the relay "to n-build, the message whole, between two lines of dashes, in a message of 42 lines … The part between the dashes is equal by `cmp` to the record. The sent text, extracted by `jq` …, is equal by `cmp` to its file, and so is the text n-build's transcript records as received, cut from its cross-session frame. No relay went to the dpo VERDICTS session or the other sessions …"
**CONFIRMED.**
- The tool_use is one SendMessage, its `to` beginning with the brief's prefix. `jq -r` of its message equals `sent_tooluse.txt`, which equals `blk_nbuild.txt` (42 lines, 7,500 bytes). Lines 3 and 24 are the dash lines. Lines 4–23 equal the record by `cmp`.
- In `<nbt>`, the brief's form matches 3 records. The second equals `nb_record.jsonl` by `jq` equality.
- The copy's content equals `sent_nbuild_all.txt`. Its lines 3–44 equal `sent_nbuild_body.txt`, which equals the sent text.
- The coordinating session's own runs printed "RELAY = blk_nbuild.txt by cmp", "the tool_use's message (jq -r) = blk_nbuild.txt by cmp" and "cut = pi_rec_raw.txt by cmp".
- After the routing there was one SendMessage and no other messaging tool. Section C's head reads "C (record hygiene; the coordinating session)."

**6.** checked_entry.md L29–40: items 1–6 as paraphrased, each with its bracket.
**CONFIRMED** against the record's items 1–6 and the seat's raw §0–§5. "In the stage identity" is §0's "The stage identity holds `cap_ms`".

**7.** checked_entry.md L40–42: "That message, the grant of window 4, set one window for R, A, the canonical run and B, in that order, each commit through its own gate before the next: the coordinating session's choice under the seat's raw of 2026-12-05, §1 item 1."
**CONFIRMED.**
- The grant (SendMessage of 2026-12-06): "The commit window (the seat's raw §1 item 1, mine): one window for R, A, the canonical run and B, in that order … Each commit passes its own gate before the next is made."
- The seat's raw of 2026-12-05, line 18: "Whether R, A, the run and B share one window or R takes its own is the coordinating session's".
- The C-1 block's head identifies the message of that date as the grant.

**8.** checked_entry.md L43–49: the C-1 block "untracked and not ignored until then, and unchanged since placed … (`7789dc80…7e16`, 285 lines, 23,205 bytes), placed by n-build after window 4's last step and before the block went to the PI … checked it that day by tool: at that sha256, lines and bytes, equal by `cmp` to n-build's scratch copy, untracked, and read whole. It sent the file to the PI … the seat's raw records the relay byte-identical to the placed file."
**CONFIRMED.**
- `shasum`/`wc` give `7789dc80…7e16`, 285 lines and 23,205 bytes. It is untracked and not ignored, with the hash n-build reported at placement.
- n-build's report: "C-1's block was placed after it [the end notice]".
- The order in `<transcript>`: the post-window check (only the download raw untracked) → n-build's report → the coordinating session's check (full sha256, 285, 23205, `??`) → its Read with no limit → SendUserFile of the block. Its `cmp` with n-build's scratch copy ran after the routing, the same PI date, and printed "equal by cmp".
- The seat's head: "the PI's relay of it is byte-identical to the placed file".

**9.** checked_entry.md L43: "re-hashed equal in full at the gate".
**NOT CHECKABLE** (the gate is future). `<own>/s2026-12-06/commit2/gate.sh` holds the block's full sha256 once.

**10.** checked_entry.md L49–51: "PI-1's download raw, `results/raw/2026-12-04_s-pi1-download_out.txt` (`cbb558fe…b474`, 196 lines, 9,804 bytes), stays untracked: it goes in with 5a's commit."
**CONFIRMED** by `shasum`, `wc` and the scoped porcelain status (`??`) only. Not opened. The seat's raw of 2026-12-05 §1 item 2 agrees.

**11.** checked_entry.md L52–53: "Its last line, "Push what you hold", is the word on item 9 that the coordinating session had asked for since `c1617c4`'s verify and screen."
**IMPRECISE.**
- The coordinating session's closing messages after the commit and before the routing (seven longer ones) each ask for the push of `c1617c4`. The first two ask: "item 11 reads "[yours]". Should I push `c1617c4` … as push #39?" The rest use "Your decision — push #39" or "Push #39 (c1617c4)".
- No ask names an item 9: the routing that has item 9 came after them.

Fix: "Its last line, "Push what you hold", is the word on push #39 of `c1617c4` (item 11 of the routing of 2026-12-05, "[yours]", which this routing's item 9 restates) that the coordinating session had asked for since `c1617c4`'s verify and screen."

**12.** checked_entry.md L55–60: window 4 "granted … on 2026-12-06 after its checks by tool, run and closed the same day, its close check PASS. Its pre-grant check failed once, on its own `grep` matching a comment's prose, and passed when that check read code lines only: … (§7, sixth bullet) … (item 5)."
**CONFIRMED.**
- `<own>/s2026-12-06/w4/precheck.sh` ran twice. The first run printed "FAIL ganl/kit4/steps.sh: git writes 1 …" and "PRECHECK FAIL". After an Edit that greps "code lines only" (its comment names "a comment's prose"), the second run printed "PRECHECK PASS".
- The script and its output are at `fc13876e…34e4` and `2d28ad76…9e07`, as the grant states.
- The post-window check printed "POSTCHECK PASS".
- The seat's raw of 2026-12-05 §7, sixth bullet: "observations, not departures". The PI's item 5 agrees.

**13.** checked_entry.md L61–64: "`c1617c4de4b6f5190eaba812dc1493ef750ca6e3`, the coordinating session's notes on … block v3, on commit R and D1, and of its read of PI-1's download, on `10eebba` … `c1617c4`'s entry named `10eebba` in full".
**CONFIRMED.** `rev-parse` gives the same hash. The parent is `10eebba` and the subject matches. RESULTS.md line 98 names `10eebba` in full.

**14.** checked_entry.md L65–67: "Item 9, the push: "[yours]" … "Push what you hold" covered `c1617c4` … this commit waits for its own word".
**CONFIRMED** against item 9 and the coordinating session's message after the routing ("covered only c1617c4").

**15.** checked_entry.md L68–69: "(those it knows of, by a search of its own commands since `c1617c4`'s commit; not a sweep, which stays held, below)".
**CONFIRMED.** Two self-check calls ran after the routing. They printed "Bash calls since: 72", seven lines naming the interpreter, and 0 long listings.

**16.** checked_entry.md L70–73: "python named in five command texts, run in none: three process checks around window 4 (process listings filtered for python by name) and two searches of its own transcript for the words of its rule on Python, which the C-1 block quotes. Each came before the seat's form note …"
**IMPRECISE.**
- The five Bash texts are as stated, all before the routing: three `ps … | grep -i` checks, and two `jq` searches for the rule's words that the block quotes at its lines 246–247. None came after the routing.
- But `<own>/s2026-12-06/w4/precheck.sh`, written after `c1617c4`'s commit, holds the same process check at its line 247: two `grep` calls with the name plain.
- That script ran twice before the grant, each run reaching its end (343 output lines). So `grep`'s argv held the name, the same class as the three. The self-check scanned Bash texts only.

Fix: "**python named in five command texts and in one line of a script, run in none:** four process checks around window 4 (process listings filtered for python by name: three in its Bash calls, and one at line 247 of window 4's pre-grant check script, which ran twice before the grant) and two searches of its own transcript for the words of its rule on Python, which the C-1 block quotes."

**17.** checked_entry.md L74–77: "Prints in tool output, in no argv: the PI's routing record's UTC timestamp beside its id, printed by the search that found the record; a ten-character prefix of n-build's session id, printed by the check of the sent relay; and the cross-session frame's line, with the coordinating session's own session id, printed by the check of the relay as received."
**IMPRECISE.** The three prints are in the records as stated. The search printed 1 UTC timestamp and 1 UUID; the relay check printed one 10-character id. But tool results since `c1617c4`'s commit hold more of the same classes (by `jq` scans, counts only):
- The frame line was printed by two calls: the search of n-build's transcript (once, with that record's uuid) and the extraction of the received text (twice).
- After the routing:
  - the call gathering record dates for this check's brief printed 4 UTC timestamps;
  - the previous values-check brief's source was shown whole: 8 UTC timestamps, a 10-character prefix of n-build's id, and the roots in full (home folder with the user name; scratch path with the session's UUID);
  - a Read of a file in its memory folder showed 1 UTC timestamp and 1 UUID.
- Before the routing:
  - a session listing showed 28 session-id strings and 7 UTC timestamps;
  - n-build's window-4 request was shown with its frame line (n-build's full id).
- Harness results: the three SendMessage results each name the recipient's full id.

Fix: replace "and the cross-session frame's line … as received." with "the cross-session frame's line, with the coordinating session's own session id, printed three times by two calls on the relay as received (the search of n-build's transcript, which also printed that record's uuid, and the extraction, twice); four UTC timestamps, printed by the call that gathered record dates for the values-check's brief; the previous values-check brief's source shown whole (eight UTC timestamps, n-build's ten-character id prefix, the roots in full); and a Read of one of its memory files (one UTC timestamp, one UUID). Before the routing: a session listing (28 session ids, 7 UTC timestamps) and n-build's window-4 request shown with its frame line (n-build's session id). The harness's SendMessage results name each recipient's full id. The count is the held sweep's."

**18.** checked_entry.md L78–79: "n-build's departures that item 7 classes (its refused interpreter call, its two listings, the marker-named path's print, and the reviewers') are n-build's to record, with commit R's entry."
**CONFIRMED** against item 7 ("Code's four (the refused call, the two listings, the path's print) and the reviewers'") and item 8.

**19.** checked_entry.md L80–83: the four held items "`c1617c4`'s entry held".
**CONFIRMED.** They are word for word those at RESULTS.md lines 143–146 at HEAD.

**20.** checked_entry.md L85–87: "Committed by path: the seat's raw, the C-1 block, the routing raw, the values-check raw, this entry and the close line … The coordinating session ran nothing on a model."
**CONFIRMED.**
- The list matches the brief.
- No call since `c1617c4`'s commit ran a model. The only interpreter runs were `c1617c4`'s screen (screen4, gl5) in its screen window.
- The texts and both raws hold 0 home or scratch paths, marker words, campaign-folder names, ISO times, UUIDs or session ids.

**21.** checked_entry.md L86–87 and checked_msg.txt L1: "The commit-time count of the home-folder prefix over the staged diff is 0 … Not pushed at commit".
**NOT CHECKABLE** (commit time and after). The inputs hold 0 home-folder prefixes now.

**22.** checked_close_c1617c4.md L1–7: the head "(PI date 2026-12-06 … the fourth sitting of the seat's thread), the coordinating session's, item 8 of section C …", the full sha256, and "(item 8, "[route]")".
**CONFIRMED.** The seat's head reads "the fourth sitting of this thread". Item 8 ends "[route]". The sha256 is equal in full.

**23.** checked_close_c1617c4.md L8–10: "GATE PASS before the commit and VERIFY PASS after it: one parent, `10eebba`; four files added under `results/raw/` and RESULTS.md modified, each blob equal to its source; the message byte-equal to its file; 1,045 lines added, none removed."
**CONFIRMED.**
- The gate ran before the commit-output record and printed GATE PASS. The verify ran after it and printed VERIFY PASS, "ok   the message = msg.txt" and "added 1045, removed 0".
- `git show --name-status` with item 3's pathspec: A×4 and M RESULTS.md. `git diff --shortstat`: 5 files, 1045 insertions.

**24.** checked_close_c1617c4.md L11: "six classes CLEAR, with no match line; gitleaks 0 findings; gl5 exit 0."
**CONFIRMED.** `<own>/screen-c1617c4/`: `screen.txt` has 8 lines (the RANGE line, 6 CLEAR, "screen4 exit=0"). `gl.json` has length 0. `gl5.txt` reads "gitleaks findings: 0" and "gl5 exit=0". `gl_run.txt` reads "gitleaks exit=0".

**25.** checked_close_c1617c4.md L12–13: "the notes at `c1617c4` (R:24–163), with one commit unpushed and origin at `10eebba`, and the values-check raw, its departures."
**CONFIRMED** against the seat's head.

**26.** checked_close_c1617c4.md L14–15: "the `c1617c4` checker's": inert, with no strike (item 7; the seat's raw §6, fifth bullet).
**CONFIRMED.** The fifth bullet of §6 is line 47. `vc5:347–382` fits that raw's departures section.

**27.** checked_close_c1617c4.md L16–23: the four items, their wording, "(item 7; §6, third bullet)" and the dpo session's two prints "(item 7; §6, fourth bullet)".
**CONFIRMED** against §6 bullets (i)–(iv) at line 45 and the fourth bullet at line 46.

**28.** checked_close_c1617c4.md L24–26: "#39, `10eebba..c1617c4` (`c1617c4` alone), on the PI's "Push what you hold" … after the pre-push check; origin's main read back equal to `c1617c4`."
**CONFIRMED.** After the routing, the second pre-push check printed PREPUSH PASS, with "1 commit, linear". The push printed "10eebba..c1617c4 … -> main". The read-back gave `c1617c4` for both ls-remote and the tracking ref, and "unpushed: 0".

**29.** checked_close_c1617c4.md L26–28: "The pre-push check was a second version of the first, with the same checks but one: the untracked files it allows under `results/raw/`, widened from PI-1's download raw alone to the three placed by then …, each at its sha256."
**IMPRECISE.** `diff` of `<own>/s2026-12-06/commit/prepush.sh` and `<own>/s2026-12-06/push39/prepush_v2.sh` shows the widened untracked set and also three new hash checks, which the first version did not have:
- the C-1 block and the seat's raw at their full sha256s;
- the download raw at its abbreviation only (first 8 and last 4 characters).

Both runs printed PREPUSH PASS.

Fix: "The pre-push check was a second version of the first, with its checks unchanged but for the untracked files it allows under `results/raw/`, widened from PI-1's download raw alone to the three placed by then (the download raw, the C-1 block and the seat's raw), and three hash checks added: the C-1 block and the seat's raw at their full sha256s, the download raw at its first eight and last four characters (`cbb558fe…b474`)."

**30.** checked_routing_raw.md L1, L3: one message of the PI "under the PI date its block gives, 2026-12-06 … (sha256 `742ec0b5…bfd0`, 16,846 bytes, 69 lines)".
**CONFIRMED** (items 2–3).

**31.** checked_routing_raw.md L5: "extracted by `jq` … never retyped … byte for byte … plain string of human origin with no paste markup, its last line ended by the newline the extraction adds. It is 20 lines: a routing block of 18 lines, a blank line, and the last line … (the raw's line 69) … relayed the message whole to n-build."
**CONFIRMED.** `jq -j` ends without a newline and `jq -r` adds it. The seat's raw line 69 is "PI: ___". The relay is item 5.

**32.** checked_routing_raw.md L9–30: the fenced record.
**CONFIRMED.** `jq -r` of the record equals lines 10–29 by `cmp`. Lines 9 and 30 are the fence lines.

**33.** checked_msg.txt L1: the hashes `742ec0b5...bfd0` and `7789dc80...7e16`, "placed by n-build after window 4", the rulings' summary, the routing raw, the close line, the entry, and "Relay verbatim to n-build (the message whole), equal by cmp."
**CONFIRMED** against items 2–8 and 22–28.

**34.** checked_msg.txt: ASCII only, with the co-author line last.
**CONFIRMED.** 0 lines hold a character outside printable ASCII. The last line is the co-author line, one occurrence, ending in a newline.

**35.** checked_RESULTS_draft.md: HEAD's RESULTS.md with the entry after line 23 and the close line after line 162.
**CONFIRMED.**
- `git show HEAD:RESULTS.md` with `sed -n` ranges 1–23, 24–162 and 163–$, interleaved with the two files, equals the draft by `cmp` (exit 0).
- The line counts are 45505 + 88 + 28 = 45621.
- The working RESULTS.md blob equals HEAD's.
- Line 162 at HEAD is `c1617c4`'s entry's last text line and line 163 is blank.

**36.** Widths and endings.
**CONFIRMED.** With `LC_ALL=en_US.UTF-8 /usr/bin/grep '.\{119,\}'`, only the link lines exceed 118 characters (entry L7 and L45, close L4). The entry ends `.\n\n`; the close-line file ends `.\n`. The three link targets match their names; the routing raw's target is created at commit. Every hash abbreviation was checked by `cut`. The five short ids resolve to commits.

## Observations

1. The seat's raw §6 anchors "(R:81–111)" and "(R:112–117)" are 23 lines off RESULTS.md at `c1617c4`. There, the coordinating session's departures bullet spans lines 104–134 and the dpo prints 135–140. The anchors fit a count that starts at the entry's first line. Its head's R:24–163 and its `blk:` and `vc5:` anchors are file lines. This is a note for the seat, like `10eebba`'s note on a digest slip.
2. The last compaction record (by the brief's timestamp) sits after the PI's routing record in file order (`<transcript>` lines 26369 and 26350). Selection by timestamp and selection by file order differ there.
3. Two command texts after the routing hold a record UUID as a `jq` argument (the PI's record, n-build's record). Two calls read `<nbt>` whole through `jq` without a `grep` prefilter. No rule I know names either class.
4. The coordinating session compared the block with n-build's scratch copy by sha256 equality before the routing. The `cmp` ran after it, on the same PI date, so "checked it that day" holds.
5. `<own>/s2026-12-06/commit2/vcfill.sh` line 28 holds the interpreter's name plain in an `echo` label, beside a bracketed pattern; it has not run yet. Bracketing or rewording the label would keep the form note literal.
6. The pre-grant fix moved the git-write and `rm` counts to code lines. The network count still reads the whole file. This fits "that check read code lines only".
7. In `<nbt>`, the brief's form matches three records. `nb_record.jsonl` equals the second by `jq` equality; the form admits no byte compare.

## My own departures

- **Read tool, 19 calls:** the brief; the four texts; the seat's raw (whole); RESULTS.md lines 1–329 in two reads, which showed the checkpoint family's name (allowed); the C-1 block lines 1–30 and 180–285; the seat's raw of 2026-12-05 (whole); eight files in `<own>`: `blk_nbuild.txt`, the gate, verify, screen and two pre-push scripts, `build.sh`, and `build_draft_out.txt`.
- **Content prints and counts outside `data/`:** about 25 Bash calls of `cat`, `sed`, `cut`, `wc -l -c`, `od -c`, `diff`, `cmp` and `grep -c/-n` over named files in `<repo>` and `<own>`. PI-1's download raw got `shasum`, `wc` and the scoped status only.
- **`<transcript>`, about 55 Bash calls:** each used `/usr/bin/grep -F` before `jq`, but about 15 prefilters were broad (a record type, a tool name, "tool_result"). One call was `grep -n | cut` (line numbers only). These printed:
  - tool_use ids;
  - masked command texts and outputs;
  - eight closing messages of the coordinating session, the window-4 grant, and n-build's window-4 report, whole (ids, paths and guard words masked);
  - the memory folder's file paths (with the home folder and user name) once, as Edit targets; nothing there was listed, globbed or read;
  - dates, counts and booleans.

  The brief's clock-time strings, and two 10-character session-id prefixes, appeared as keys in command texts. To my knowledge no clock time was printed: every timestamp was compared inside `jq`, cut to its date, or masked.
- **`jq` over the copies:** one call over `nb_record.jsonl` printed its origin field, holding the coordinating session's full session id and the relay's body.
- **`<nbt>`, 2 calls with 6 pipelines:** three used the one form (count; normalized `cmp`; `jq` equality). Three did not:
  - a raw `cmp` of the `grep` output, which printed a byte position and the copy's full local path;
  - a `shasum` of the matched records, which printed an 8-character digest prefix;
  - a `grep -f`, which failed "out of memory" and printed nothing else.
- **git forms without item 3's pathspec:**
  - `git show HEAD:RESULTS.md`: 13 calls, one file;
  - `rev-parse` of HEAD:RESULTS.md, of revs, and `--verify` ×5;
  - `hash-object RESULTS.md`;
  - `check-ignore -v` on three named raws;
  - `status --porcelain -- results/raw`;
  - `ls-files` of one path.

  With the pathspec: `log -1` (ids and subject), `show --name-status`, and `diff --shortstat` ×2 (counts).
- **Listings:** three name-only `ls` (of `<own>` folders, and of one absent path in `results/raw`).
- **Shell forms:** for-loops over named paths (≤9 each); one `while read` over link targets; `cd` prefixes (about 8); process substitution with `cmp`.
- **Other prints in tool output:**
  - full local paths (the scratch root, which holds the user name and the session's UUID) in `cmp`/`wc`/`grep` headers, about 6 times;
  - the campaign folder's plain name inside pathspecs in four scripts I read;
  - the co-author address (a no-reply class) in reads of the message and two scripts.
- **None of the following:** writes, redirects into files, git writes, network, an interpreter other than `shasum` and `jq`, a plain guard word or campaign-folder name outside a pathspec in any command, a marker-named path as an argument, anything under `data/`, or anything in another session's scratch.

## Tallies

36 items: 30 CONFIRMED, 4 IMPRECISE (11, 16, 17, 29), 0 FAIL, 2 NOT CHECKABLE (9, 21). 7 observations.
