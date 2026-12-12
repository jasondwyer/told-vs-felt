# Values-check: the coordinating session's notes on the PI's three routings since `3c85e72`

2026-12-12. Code (the coordinating session). The blind values-check of its notes on the PI's three routings since
`3c85e72` (the seat's close read of LOCK-s v0.1's commit and of the notes commit on it, and its answers to n-build's
step-8 block, both PI date 2026-12-11; its read of step 8's BUILD with its rulings on n-build's second block, PI date
2026-12-12), as returned, with every disposition.

**What was checked.** One blind pass by a subagent, over these drafts:
- the entry's draft (sha256 `0cea476f…d2d4`, 397 lines);
- the coordinating session's close line on `3c85e72`'s entry (`53dca48e…07b7`, 46 lines);
- n-build's close lines on the BUILD's entry (`e82a6b51…98ea`, 101 lines) and on the lock's entry
  (`33be2aae…a4af`, 39 lines), taken as sent, for the entry's claims about them;
- the three routing raws (`1e05fb50…5bd1`, 48 lines; `8a0f0ba8…99bc`, 69 lines; `3e0c1181…1913`, 41 lines);
- the commit message's draft (`bbbf6fa8…3abb`, 3 lines);
- their placement in a draft of the new `RESULTS.md` on `1a60528` (`c3d728fa…2f2c`, 49,008 lines).

No window was open on the laptop during the pass: n-build's WK1 waited for its grant, after this commit's verify and
screen, and the pod session held, its W1b waiting for W3's sets. The coordinating session's own calls during the pass
(its transcript's records 47738 to 48292: seven `Bash` commands, which hashed the five untracked raws, read the
screens' records of `3c85e72` and `1a60528`, checked this commit's kit's syntax and ran its gate as a read-only smoke
before staging, listed the previous values-check's files by name, found the `Agent` call's record, read its listing
scripts' write lines, and hashed WK1's request in n-build's scratch; twelve reads, of the previous commit's kit, this
commit's build, the previous values-check's five models and WK1's request; six writes of this commit's kit; one
wrap-up) ran no interpreter and no git write. The pass was read-only: its tools were `Bash`, `Read` and the hand-back;
its commands hold no `tee`, git write, file operation or network call, and redirect nothing into a file (one loop's
output went to `/dev/stdout` beside a pipe, which zsh doubled, as it declares). It started no interpreter but `shasum`
and `jq`, and one `awk` run, a line count (a departure it declares; the brief barred `awk` by name); it wrote neither
the interpreter's name nor a guard word plain in a command.

**The checker's brief** was a file in the coordinating session's scratch folder (sha256 `80e764a6…6c8a`, 115 lines),
named by its path in the `Agent` call's prompt (`ed4d7ed7…4821`, 9 lines), with its main bars restated; the manifest
the prompt named lists the nine frozen copies. The subagent read the brief whole first, then confirmed the copies'
sha256s by `shasum -c` over the manifest, in its first command. Neither is committed: the prompt names the brief's
path in full, and the brief names session ids in part. The brief:
- named the texts and their placement (the entry after line 23 of HEAD's RESULTS.md, each close line after its entry's
  last line), and what the commit is to carry; and told the checker that the entry's values-check line, the message's
  and the entry's bullet on the calls after record 46703 come after its check;
- named the sources: the seat's three raws, to be read whole, and n-build's two blocks, all untracked; the repository
  at `1a60528` (RESULTS.md's entries, `3c85e72`'s routing raw, the seat's raw of 2026-12-08, PROPOSAL-s v0.2,
  `LOCK-s.md` and the list of record v2); the PI's records in the coordinating session's transcript since push #43,
  with their extraction, and what it asked of the PI; the relays and the other sessions' messages, with the
  coordinating session's copies; its checks and messages, by window and item; the build, with its table of hash
  abbreviations, whose eight rows naming files in other sessions' scratch were to be checked through the coordinating
  session's own tool calls and the senders' messages, the files never opened; the listing of its own tool calls from
  record 37794 through 46703, with its table of command texts, unmasked, to be printed from only as a finding needs,
  and masked, and the screen of every result in that span; and the screen records the texts cite, to be counted and
  compared in the shell, no matched string printed;
- told the checker that the transcript's compaction summaries are not sources, that the persisted tool-output files
  are not to be opened, and that a record's UTC date may fall on the day before or after its PI date;
- named what to check, at least, by subject;
- quoted the list of record v2's items 1–5 verbatim, from `2026-11-10_list-of-record-v2_design-to-code_answers.md`
  (its lines 18–22);
- barred any write and any redirect into a file, any network, and any interpreter but `shasum` and `jq`, `awk` among
  them by name (with `jq` over the coordinating session's transcript after a prefilter, and over the screens'
  `gl.json` for counts and comparisons only), and an interpreter's name written plain in a command; identifiers typed
  plain, in the seat's form of 2026-12-12 ("identifiers bracketed or from the environment"), and patterns unbracketed,
  in scans too; a whole-tree `git status` and any content search over the tree; anything under `data/*/ckpt`,
  `data/*/reports` or the campaign folder, and the Q-F3 raws; the memory folder, other sessions' folders and
  transcripts, and the side-session notes folder; guard words in any command text, and any path holding a guard word
  as an argument; the campaign folder's plain name anywhere but in a pathspec; time-ordered and long listings, `stat`,
  `du` and sizes but on one named file of the scratch where a claim needs it, as a departure, an unpruned `find`, and
  `git ls-tree` but with `--name-only` or `--object-only`;
- set item 3's pathspec, with the campaign folder's exclusion written plain, on every git command over the tree or a
  range;
- barred from the report local paths, session ids, the user's name, any email address or email domain, any address or
  port, the volume's host name, and clock times; and kept NOT CHECKABLE for claims that no tool can check before the
  commit.

**The report** is in §2, extracted verbatim by `jq` from the subagent's hand-back, its `SubagentHandback` call in its
own transcript, byte for byte, with no mask: 344 lines as `jq -r` wrote them (the message's 343 newlines, its last
line ended by the newline `jq` adds; sha256 `0b3eedad…82de`).
- It is equal by `cmp` to the hand-back as the coordinating session's transcript records it, in each of its two copies
  there (the queued message and the record that delivered it), with the harness's two-space indent stripped; the
  harness's frame surrounds it there.
- It names no local root, session id, user name, email address, clock time, guard word or interpreter's name. Its
  `<repo>`, `<own>` and `<transcript>` are the repository, the coordinating session's scratch and its transcript.
- Its tool calls, by a count of distinct tool-use ids in its transcript: 309 `Bash`, 12 `Read` and the hand-back. Its
  own count, in its departures, is 298 and 12: its 299th `Bash` call made the count, leaving out itself and the ten
  calls after it.
- Its hash abbreviations are the drafts' and seven of its own, each checked by `cut` against its text: the texts sent
  in item 15's seven messages, by `jq -j` of the coordinating session's records.

**Totals:** 74 items (52 CONFIRMED, 14 IMPRECISE, 6 FAIL, 2 NOT CHECKABLE) and 7 observations.

## 1. Dispositions

- **The six FAIL items,** applied in the checker's words, each recounted by the coordinating session first:
  - item 13, the third block's words: now "245 against §6's 252", with what it adds and where it runs shorter, in the
    checker's words; to what it adds, the coordinating session added the departure sets of its item 6, whose form
    notes leave out "or from the environment" (its own edit, on the same recount, by `wc -w` over each item's lines);
  - item 32, "W2" in the seat's raw of 2026-12-12: five times, not four;
  - item 47, the user's name in scan patterns: the one scan in W2's precheck whose pattern spells it plain, with a
    second spelling of it;
  - item 56, the prints of its own scripts' lines: `build.sh` twice, `mycmds4.sh` once, and `vc_check3.sh` with
    `vc_check4.sh` once;
  - item 59, the transcript reads: the one call that also ran `jq` over its whole transcript, its output discarded,
    and the two of the pod session's transcript that ran `jq` over the whole file and filtered after;
  - item 63, the `ps` checks: six, not five, its record 42877 among them.
- **The fourteen IMPRECISE items,** applied in the checker's words, each new figure recounted by the coordinating
  session first:
  - item 11, the first block's additions: the departure sets alone in its item 3, the form notes being the raw's own;
  - item 12, the second block's words: items 1–7 carry 145 of its 170 added words;
  - item 14, the relays' checks of the seat's raw: in the second and third only;
  - item 15, seven files of sent messages: each the text sent with one final newline added, each equal by `cmp` to the
    text that `jq -j` extracts with "\n" appended;
  - item 24, grant v2's keys: "in their key or repo";
  - item 28, the correction of W1's report: the checks a dying section ran before the crash are dropped;
  - item 48, the full `local_` ids: in 43 commands, by session;
  - item 51, `ls-files -s`: over the tree with item 3's exclusions, filtered to named paths, in four commands;
  - item 52, `config`: the filter keys by `--get-regexp`, counted;
  - item 53, `archive`: three commands, six invocations;
  - item 54, the content search: three tree-wide `git grep -l` in one command, with their counts;
  - item 57, the clock-form hits: ten, not seven;
  - item 60, other sessions' scratch by command: 21 the pod session's, three both;
  - item 65, the address form: seven masks and two counts, six of them with the tool-call-id form.
- **The NOT CHECKABLE items** (67 and 68), "Not pushed at commit" and the commit-time count of the home-folder prefix
  over the staged diff: met by the gate, the verify, the pre-push check and the push question to the PI.
- **The observations:**
  - 1, record 47156's origin: noted; the entry cites its two notes only, as the app's notes of the two sessions'
    turns' ends, not as a PI word;
  - 2, the newline's wording in the routing raws: applied, the first now "ended by a newline the raw adds", as the
    other two say;
  - 3, the close line's "as that session ordered under those items": applied, in the checker's words;
  - 4, "its notes entry": applied, the entry now states the reading, for the seat;
  - 5, the two name-only `ls` of its records 45526 and 45907: applied, the entry's bullet on listings names them;
  - 6, the forward's "74 lines": applied, "74 lines, the last with no newline";
  - 7, `awk`: for the seat; the entry names it as a tool of the checks (a word list, prefilters) and classes nothing.
- **The checker's own departures,** in its report's last section, as it states them: for the seat to class. Among
  them: its one `awk` run, a line count; 15 `jq` reads of its own transcript, for its own count; transcript reads
  beyond the record a finding needed (one whole-file `grep -n` and one `jq` fed the whole file by an empty variable,
  their outputs kept by the app and not opened; records after the listing's span, in nine commands; at least eight
  scans that printed more, one of them two peer messages whole); identifiers typed (its own session's id prefix plain
  once, the three prefixes plain in `sed` masks, fragments of session UUIDs, a part of the user's name in a mask, and
  id prefixes as an alternation of the bracketed and the plain first character); one command, which held the campaign
  folder's name plain in an `echo`, refused by the app's safety check before it ran, as one it could not parse (its
  departures 5 and 11); prints past its masks (the user's name, session ids, the pod's id twice, origin's host and
  repository name, one clock time, two session titles); git forms outside item 1's literal, on named revisions and
  files; name-only `ls` in seven commands and three `find`s pruned by `-name`; counts by `wc`, `od`, `iconv` and
  `cmp`; 12 Read views; and one doubled output. By the coordinating session's screen of its commands: no `tee`, git
  write, file operation or network call (its words for those are patterns); the campaign folder's name in two
  commands, one of them the pathspec and one the refused `echo`; other sessions' id prefixes, as mask patterns, in
  four; and its 12 `Read` calls are the brief three times, six of the frozen copies and the seat's three raws, as it
  states.
- **Edits after the check,** each written by the file tool into the drafts the pass read, and checked by tool by the
  coordinating session alone, by a word diff of each checked copy against its final text (each split into one word per
  line, then `diff`). No second pass was made. The edits:
  - the six FAIL items, the fourteen IMPRECISE items and observations 2–6, applied as above, with item 13's
    departure sets;
  - written after the pass, in the entry: the account of the calls after the listing's span, its own bullet;
  - the values-check's lines in the entry and the message, and this raw;
  - the first routing raw's sha256 in the entry, which that raw's edit changed (the build fills it);
  - the rewraps those edits made.

## 2. The report, as returned

BLIND VALUES-CHECK: the coordinating session's notes on the PI's three routings since `3c85e72` (PI date 2026-12-12)

Frozen texts in `<own>/s2026-12-12/vc/`: checked_entry.md (E), checked_close_3c85e72.md (CL), checked_routing1.md, checked_routing2.md and checked_routing3.md (RR1, RR2, RR3), checked_msg.txt (MSG) and checked_RESULTS_draft.md (DRAFT). n-build's two close lines were taken as sent; only the entry's claims about them were checked. "raw 1/2/3" are the seat's three raws in `<repo>/results/raw/` (the close read, the block answers, the BUILD read). "record N" is line N of `<transcript>`. The placeholders and the missing "After the listing's span" bullet were not checked.

ITEMS

1. Manifest. CONFIRMED. `shasum -a 256 -c checked_manifest.txt` printed nine lines, each OK. No mismatch.

2. E:12–22: "(sha256 `dd7a8531…5543`, 89 lines, 25,332 bytes)", "(sha256 `2dab2305…a4ed`, 73 lines, 18,499 bytes)" and "(sha256 `222710a9…3941`, 81 lines, 23,920 bytes)". MSG:1 and line 3 of RR1–RR3 give the same values. CONFIRMED. I ran `shasum -a 256` (cut 1-8/61-64), `wc -l` and `wc -c` on the three raws. They printed dd7a8531…5543 89 25332, 2dab2305…a4ed 73 18499 and 222710a9…3941 81 23920. Each full sha256 equals the one in the PI's block.

3. E:10–11: "each untracked and not ignored, … each ends on the slot "PI: ___", unfilled". CONFIRMED. `git status --porcelain -- results/raw` printed five `??` lines (the three raws and n-build's two blocks). `git check-ignore -v --no-index` on the five exited 1 and printed nothing. `tail -n 1` of each raw printed `PI: ___`.

4. E:13–22: the sittings ("the seventh sitting…", "the same sitting's second raw", "the eighth sitting"), the HEADs read ("`3c85e72` (origin's main `87e8bcd` at the sitting's first read, `3c85e72` at its last)", "`3c85e72`", "`1a60528`") and the sections ("§7 the routing block, six items"; "§5 the two questions for the PI…, its §7 the routing block, twelve items"; "§6 the routing block, eight items"). CONFIRMED. A grep of the raws' heads printed "seventh sitting of this thread", "seventh sitting of this thread, second raw", "HEAD `3c85e72` = origin's main", "the eighth sitting of this thread" and "HEAD `1a60528`". The headings and item lines are raw 1 §7 (6), raw 2 §5 "For the PI" (two items: the folder and the sitting), raw 2 §7 (12) and raw 3 §6 (8).

5. E:23–28: "(sha256 `14aa548b…0a6b`, 194 lines, 16,953 bytes)" and "(sha256 `c597c025…cb7f`, 136 lines, 12,058 bytes)", with the raws that answer them. CONFIRMED. shasum and wc printed 14aa548b…0a6b 194 16953 and c597c025…cb7f 136 12058. The heads of RR2 and RR3 name each block as the one the raw answers.

6. E:31–39: "(sha256 `1e05fb50…5bd1`, 48 lines)", "(sha256 `8a0f0ba8…99bc`, 69 lines)" and "(sha256 `3e0c1181…1913`, 41 lines)", with "30 lines", "45 lines", "29 lines with no paste markup" and "PI: route as given". CONFIRMED. shasum and `grep -c ''` printed 1e05fb50…5bd1 48, 8a0f0ba8…99bc 69 and 3e0c1181…1913 41. The fences are 30, 45 and 29 lines long, and RR3's last fence line reads "PI: route as given".

7. RR1:5, RR2:5 and RR3:5 ("reproduced byte for byte"), and MSG ("each record as jq extracted it, byte for byte"). CONFIRMED. I extracted records 38874, 40557 and 44636 with `jq` and compared them with the fences cut by `sed -n`. `cmp` printed nothing: each is equal, with the one final newline its head declares. Record 40557's first line equals the second relay's bracketed words by string comparison (18 characters, trailing space kept).

8. The routing raws' heads: RR1:5 "two text items: a reminder the app adds, which is not the PI's, and the PI's message"; RR2:5 "The record is one string"; RR3:5 "one text item with no paste markup… 29 lines". CONFIRMED.
   - Record 38874 is a human-origin record whose first text item is an app reminder.
   - Record 40557 has 3,412 characters, opens "One sitting. Also " and ends " Route as given" with no newline.
   - Record 44636 has 2,050 characters, opens "PI date 2026-12-12." and has no markup.

9. E:40–43: "its head names the seat's raw with its sha256 in full, its lines and bytes and the HEAD the seat read (the second and third also name the block the raw answers)… it leaves out the section's brackets but the push item's "[yours]" (and, in the second, item 8's)." CONFIRMED. `grep -o '\[[^]]*\]'` found `[yours]` in RR1; `[seat's default: as named]` and `[yours]` in RR2; and `[yours]` in RR3. The seat's three sections hold 6, 12 and 8 brackets.

10. E:43–44: "the first block's six items run to 266 words against §7's 177". CONFIRMED. `wc -w` by item gave 51+58+71+51+30+5 = 266 for the block and 32+39+55+15+31+5 = 177 for raw 1 §7.

11. E:44–46: "it adds the lock's figures (item 1), the hourly price and the seat's reads by D_s (item 2), the departure sets and the form notes (item 3) and the three dated notes' content (item 4)." IMPRECISE. Raw 1 §7 item 3 already carries the form notes ("the form notes of §5 stand (prune anyway; …)"). The block adds only the departure sets there (71 words against 55).
    FIX: "it adds the lock's figures (item 1), the hourly price and the seat's reads by D_s (item 2), the departure sets (item 3) and the three dated notes' content (item 4)."

12. E:46–49: "The second's twelve run to 457 against 287: its items 8 and 9 end "— PI: ___"; item 8's bracket…; item 10 names the seat's two slips; and item 11 leaves out §7's "as the coordinating session orders"". IMPRECISE. The totals and the four named differences are right. By `wc -w`, the block's items run 56, 62, 43, 76, 47, 36, 38, 13, 29, 23, 30, 4 and raw 2 §7's run 43, 38, 25, 28, 30, 17, 32, 7, 20, 7, 36, 4. Items 1–7 carry 145 of the 170 added words, and the entry does not name that, which is the main difference.
    FIX: "The second's twelve run to 457 against 287: items 1–7 carry the answers' detail from the raw's §1–§4 (145 of the 170 added words); its items 8 and 9 end …" (the rest as drafted).

13. E:49–50: "The third's eight run to 245 against 245". FAIL. `wc -w` over the block's item lines gave 38+17+18+55+29+45+36+7 = 245. Over raw 3 §6's item lines it gave 31+21+27+56+29+41+40+7 = 252.
    FIX: "The third's eight run to 245 against §6's 252: it adds the recount's figures (item 1), "in sha256sum's form" (item 4) and "hourly price first" (item 5), and runs shorter in items 2, 3, 4 and 7."

14. E:51–53: "each part equal by `cmp` to its part of the record, then the coordinating session's check of the seat's raw by tool and what each item asks of that session." IMPRECISE. The dash lines and the `cmp`-equal parts are as stated (records 38946, 40795, 44828). The first relays (38946 and 38947), however, carry no check of the seat's raw: their only sha256 mentions are the PI's block and the request for the close line. The second and third relays do carry the check.
    FIX: "…each part equal by `cmp` to its part of the record, then (in the second and third) the coordinating session's check of the seat's raw by tool, and what each item asks of that session."

15. Seven hashes:
    - E:54: "`ac23f108…7a31`" and "`5af66ec9…9628`, each extracted from the coordinating session's transcript by `jq`";
    - E:81: "(`relay_pod.txt`, `82e66ecf…653f`)";
    - E:99: "(`b10da7ce…e4e5`)";
    - E:100: "(`f550b5a9…0743`)";
    - E:106: "grant v1 (`48bf4e04…8a11`)";
    - E:107: "grant v2 (`8595774f…65d0`)".
    IMPRECISE. Each file hashes as stated, but each is the text sent plus one final newline. `jq -j` of the sent text in records 38946, 38947, 38809, 39591, 39848, 39339 and 39750 hashes to 8a74a169…adf0, e47d48ce…5ba2, 47b54491…ba42, 3137db69…50c7, 549b57a6…4b3c, 6968392a…6937 and b9ebb410…8a3d. `cmp` of each file against the sent text with "\n" appended found them equal.
    FIX: at E:54, "(to n-build `ac23f108…7a31`, to the pod session `5af66ec9…9628`, each the text sent as `jq` extracted it, with one final newline added)". After each of the other five hashes, add "(the text sent, with one final newline added)".

16. E:56–60: the second relays' and third relays' hashes, "each equal by `cmp` to the text sent", and the hashes of the forwards and replies at E:119–128 and 221–229. CONFIRMED. `jq -j` of each of the span's 41 SendMessages, hashed, matches every hash the entry gives except the seven in item 15. The verbatim parts of the forwards (records 40948, 41751, 41923, 42074, 46579) are equal by `cmp` to the bodies they carry (40887, 41643, 41797, 42024, 46445).

17. E:54–63: what each relay asked. CONFIRMED. I spot-read records 38946/7, 40795/6 and 44828/9; for example, 40795 says "Item 8: the PI left it blank under "Route as given", so my reading is the seat's default", and 38946 asks for the close line "in your scratch" with its sha256.

18. E:64–73: the PI's words since `3c85e72`, and the questions asked with the replies offered. CONFIRMED. The human-origin records in 37794–46703 are 38509 ("Push both", 9 characters, the whole message), 38874, 40557 and 44636. The wrap-up asks, with the replies offered:
    - 38418 and 38472: "Push 36b3992 and 3c85e72 to origin's main?" (Push both / Hold both);
    - 39164: start the pod for sitting 1;
    - 39223–39887: skip the respawn-only sitting;
    - 39953: the folder;
    - 40465 and 40529: "One pod sitting when the build is ready, or an early respawn-only sitting too?" (One sitting / Early respawn too);
    - 40868–44329: the block in the next notes commit;
    - 44473 and 44599: the push of `1a60528`.
    Both start questions come before record 40557.

19. E:74–78: the first routing's items 1–4. CONFIRMED against RR1's fence and raw 1 §7.

20. E:79–84: "each quoted verbatim from its committed routing raw… pointers into PROPOSAL-s v0.2 section 8 and LOCK-s v0.1 sections 10, 12 and 16… ((a)–(e))… ((a)–(d)). The pod was read by the Runpod tool three times in the span, its status EXITED each time, and the GPU type's price and stock once; nothing was created, started, stopped or changed on Runpod." CONFIRMED.
    - `cmp`: `relay_pod.txt` lines 7–10 equal `results/raw/2026-12-08_s-lock-v0_1-read_pi-routing.md` lines 35–38, and its line 14 equals line 12 of `results/raw/2026-12-06_s-ganl-pass-read_pi-routing.md`.
    - The four section pointers appear once each, and items (a)–(e) are at its lines 21–25.
    - Record 38810 holds (a)–(d) and says "read-only".
    - Runpod calls in the span, by distinct id: get-pod 3 (each result "status":"EXITED"; the second result is at record 39316) and get-gpu-type 1; no other Runpod tool.

21. E:85–95: the plans. CONFIRMED.
    - Record 39035, items 1–8: the host key in 2026-11-18's form; W3 as one window, with failures sent "word for word"; the restart rule; "only the pin fill waits on the box"; the form notes "bind from now"; the W1 request "read-only"; the start with the price.
    - Record 39125: plan v1's sha256; section (d) as a code-to-design block; the close line.
    - Record 39204: plan v2's sha256; D2's folder named; "start once, when the BUILD and both launch sets are frozen and read".

22. E:96–104: n-build's first block and its placement. CONFIRMED, apart from the hashes in item 15.
    - The finding file says "the 16 sha256s the block cites" and "17 phrase checks", and cites ":1527-1530" against ":4745-4749".
    - The placement grant says "A plain cp of block_v2.md to the target (no -p)", then `cmp`, the sha256, and a status that "must list exactly two untracked files".
    - Question 39953 asks about D2's folder.

23. E:105–118: the pod session's W1. CONFIRMED, apart from items 15 and 24.
    - Grant v2 says it "supersedes my W1 GRANT v1 (48bf4e04...8a11), which named request v1 and is withdrawn unused". It also says "Not granted: section 7's tar in the notes folder" and "re-touch the s8/ files by explicit path within every four days".
    - The close check (2a950cde…f48f) says:
      - "all 44 rows equal my own hashes";
      - "clean on all 29 scripts";
      - "Your 73 Bash command texts";
      - "the null mutant passed 125 of 125";
      - "135 [k] mutants KILLED, 0 SURVIVED";
      - the one [e] "survived as declared";
      - "Three notes for your record";
      - the connection file's address and port appear in none of the `s8/` files.
    - The report has 131 lines, and its departures run a.–i.

24. E:107–109: "against five top-level keys, four of them holding "Instruct"". IMPRECISE. Grant v2 says "four entries hold "Instruct" in their key or repo".
    FIX: "against five top-level keys, four of them holding "Instruct" in their key or repo".

25. E:119–128: the pod session's note and the forwards after it. CONFIRMED. `grep -c ''` gave 59, 51, 22 and 19 lines. The reply carries the three answers as stated ("Section 3 goes to n-build verbatim", "G-TIME-s with no end line is the seat's word", "The stop on an early end is the PI's word" with "the start word and the price").

26. E:129–136: the re-touch. CONFIRMED.
    - Record 41610's result (the coordinating session's own record of the pod session's message) reads "1,999 files by touch -c": 72 W1 files by explicit path, mut/r1's 1,922, the 3 connection files and the 2 W1 requests, which sum to 1,999. It also says "test/runs left to lapse" and "due by 2026-12-16", and records the `stat` read-back.
    - "name-only everywhere" is at `results/raw/2026-11-28_held-notes-and-observations-classing_design-to-code_answers.md` line 15, in its §1.
    - Record 41734 proposed `find -newer`; record 41987 corrected it.

27. E:137–149: n-build's W1. CONFIRMED. The request has 204 lines.
    - The grant has "The 15 kit files", "208 entries", `_spawn` "without the parent's -I and -B", "at 3 h stop the mutation pass" and the three items for the seat.
    - The close check has "a find pruned … 0", "SELFTEST: ALL PASS (382 of 382)", 14cceb56…558c and 287b112e…7d89, "175/175 s_analyze battery checks pass", "207 KILLED, 0 SURVIVED" and "Twelve of the new 101 died that way. Six declare it…".
    - The report has 130 lines.

28. E:150–151: "(a dying section's checks run, and one FAIL line replaces their lines)". IMPRECISE. The correction (record 42754) reads: "an exception replaces everything the section had run with one FAIL line. So the checks before the crash ran and were dropped". The entry's words read as if every check in the section runs.
    FIX: "(the checks a dying section ran before the crash are dropped, one FAIL line in their place)".

29. E:152–158: the second block and its placement. CONFIRMED.
    - The check says "The header's thirteen sha256s are the files'".
    - The grant's form is: refuse if the target exists, a plain `cp`, the sha256 and `cmp`, and a status of that one path.
    - The verify (f6c5b5a3…e71c) gives 136 lines and 12,058 bytes, "equal by cmp to your frozen block_v1.md", HEAD = origin/main = 3c85e72 and nothing staged, and finds n-build's call to be "the granted form".

30. E:159–169: W1'. CONFIRMED. The request has 220 lines.
    - The grant has "(16 OK)", "251 entries, 251 distinct ids" and "6c9bf2d7…b670 on mine (your line 1)".
    - The close check has "SELFTEST: ALL PASS (436 of 436)", "175/175", "250 KILLED" and "My recount of the expects".
    - The report has 110 lines.
    - The omission is as stated: "The 16 at a later FAIL" names fifteen, and b45 is not among them.

31. E:170–187: W2. CONFIRMED. The request has 176 lines.
    - The grant has "34 OK", "48,425 lines", "email 1, the attribution's address", "The pod id is in 4 lines, as in 108 committed files", "gitleaks over the copies: no leaks", form A, "Any FAIL or nonzero exit ends the window", "no push" and the (B)/(i) clause.
    - The close check has "its one parent 3c85e72", "entry_final.md at 24-464" and "the 8 paths and the six folders".
    - The screen output has "1 commits, 8 file-diffs, 21425 added lines (messages included)", six CLEAR lines, "gitleaks findings: 0" and "gl5 exit=0".
    - The report has 77 lines, and the report check gives "15 tool calls" and "Your 28 quoted lines are each found whole".
    - The push ask (record 44473) comes after the close check was sent (record 44430).

32. E:188–189: "calls n-build's kit for its items 1 and 2 "W2" (four times, its routing block's item 5 among them)". FAIL. `grep -o 'W2'` on raw 3 printed 5 matches, at its lines 8, 11, 38, 58 and 72, each naming the kit.
    FIX: "(five times, its routing block's item 5 among them)".

33. E:189–193: the rest of "One name, two windows". CONFIRMED.
    - RESULTS.md line 386, the HEAD copy (`git diff --quiet HEAD -- RESULTS.md` found the working tree equal to it), reads "the later calls go in W2's request".
    - Record 46462 reads "WK1, the kit's model-free run …, and WK2, its commit; a re-run, if one is needed, WK1'".
    - The BUILD close line uses WK1 once and WK2 once.

34. E:194–203: the folder-time events. CONFIRMED.
    - Record 43061's result, in seconds from the placed file's birth:
      - The root, `results/` and `results/raw/` were all modified at +4.109958.
      - Their status changes and the placed file's fall between +5.923638 and +5.929509 (5.9 ms apart).
      - Each file carries only the provenance attribute.
    - Record 43088: n-build's call at −0.142 s and its result at +0.080 s.
    - Record 42893: "after git status/git diff/git ls-remote/the pruned find: (end)".
    - Record 44380, in seconds from RESULTS.md's modified time:
      - The five subfolders were modified at +7.296413, a whole second, and the root at +19.296413.
      - The committer time falls at +13.296.
      - The status changes of the four files and five subfolders fall between +9.869113 and +9.895522 (26 ms).

35. E:204–206: the two commits in full. CONFIRMED. `git rev-parse 3c85e72 1a60528` printed both ids as written, and the parent of `1a60528` is `3c85e72`.

36. E:207–211: the second routing's items 1–7 go to n-build. CONFIRMED against RR2's fence and raw 2 §1–§4.

37. E:212–219: the third routing's items 1–5, the order, and items 6–8. CONFIRMED against RR3 and raw 3 §6 ("hourly price first" is from raw 3's §5).

38. E:220–233: "record 46445, 59 lines, `dc980a8c…5e13`"; "`05c6eb0f…8b3c`, 74 lines"; "`ce458e8a…3180`"; the BUILD close line "101 lines, 10,885 bytes; valid UTF-8; no tab, trailing space or blank line; its last byte a newline; its widest line 116"; "`d4780ecc…f220`, 156 lines"; and "(its line 37)". CONFIRMED.
    - The note's body is dc980a8c…5e13 with 59 lines.
    - The forward is 05c6eb0f…8b3c, 74 lines by `grep -c ''`; see observation 6.
    - checked_close_build.md: `wc -l` 101; `wc -c` 10885; tabs 0, trailing spaces 0 and blank lines 0; last byte `\n`; `iconv` clean; widest line 116; sha256 e82a6b51…98ea.
    - Record 46465 gives "sha256 d4780ecc…f220, 156 lines".
    - Raw 3 line 37 puts `gtime_report.json` on the list copied back blind.

39. E:233–239: n-build's three items for the seat, and "(the ruling: "The pause lines stay as the runner writes them")". CONFIRMED. Record 46465 lists "1. The pause lines…", "2. A reading: site.json keeps the key "equal" for (a), now meaning within n's bound." and "3. The three mutants beyond "a mutant"". The quote is at raw 3 line 36.

40. E:239–244: "After the listing's span, the app's notes of the two sessions' turns' ends recorded both answers". CONFIRMED. Record 47156 holds both:
    - the pod session's "W1b waits until the coordinator says W3's launch sets are frozen";
    - n-build's "(a) The join to copyback.sha256: take it.", "(b) gtime_report.json: blind, as the seat's item 3 words it.", "That case is exit 3, where `gver` still starts", "I'll restate flag 1 with this consequence in WK2's entry" and "as a kit after WK2 and before W3".

41. E:245–255: item 7 and the close lines. CONFIRMED. Raw 1 §7 item 5 and raw 2 §7 item 11 hold the quoted words, as does RR3 item 7. checked_close_L2.md is 33be2aae…a4af with 39 lines, and checked_close_build.md is e82a6b51…98ea with 101 lines. The places are confirmed by the rebuild in item 72.

42. E:256–260: items 8 and 9 of the second routing. CONFIRMED. Both second relays say "my reading is the seat's default … as named". Record 40882, to the PI, says "I took the seat's default … and told both sessions that's my reading".

43. E:8–9 and 261–262: item 8 "[yours]", and the push asked after the verify. CONFIRMED. RR3 fence line 27 reads "1a60528 and the notes commit [yours]." The asks are at records 44473 and 44599. What happens after the commit is item 67.

44. E:263–267: "840 calls (397 `Bash`, 101 `Read`, 101 task-list updates, 90 `Edit`, 49 `Write`, 41 `SendMessage`, 36 wrap-ups, 14 tool loads, 3 pod reads, 3 notification reads, 2 event lists, and one each of…)", counted from record 37794. CONFIRMED. Distinct tool-use ids by name over records 37794–46703 give exactly these numbers, 840 in all. `3c85e72`'s entry (R:696–698 at HEAD) accounts for the calls through record 37793.

45. E:268–274: the guard words and the interpreter's name. CONFIRMED. Record 40101 is the only command holding the guard words, the unit folder's name and the interpreter's name plain (an `awk` word list; it printed line numbers and positions). The unit folder's name appears otherwise only in item 3's pathspec (20 commands), and the interpreter's name in no other command.

46. E:275–281: "the user's name stands plain in 392 of the 397 and a full UUID in 338… its own in 280, n-build's in 116 and the pod session's in 36, before and after…"; the quote "identifiers bracketed or from the environment"; "`mycmds4.sh` (run twice) holds n-build's and the pod session's id prefixes plain". CONFIRMED.
    - The counts over the 397 Bash texts are 392, 338, 280, 116 and 36.
    - The 116 Bash calls after record 44636 all hold the name.
    - The quote is raw 3 §6 item 6.
    - `mycmds4.sh` ran at records 45162 and 46695, and its patterns hold both prefixes plain.

47. E:281: "where a pattern spells the user's name, it is bracketed (26 commands)". FAIL. Record 44114, the scan in W2's precheck, holds a residue alternation that spells the user's name plain, with a second spelling of the name beside it. In that command the name occurs three times: twice inside paths and once plain in the pattern.
    FIX: "where a pattern spells the user's name, it is bracketed (26 commands), but in one scan in W2's precheck (its record 44114), whose pattern spells it plain, with a second spelling of it."

48. E:275–282 omit the `local_` ids. IMPRECISE. The app's full `local_` ids are typed plain in 43 of the 397 Bash commands (36 with one id, 7 with two): n-build's in 29, the pod session's in 20 and one other in one. They appear as `jq` arguments (records 39523–40335), as variables (44755) and in scan patterns (44114).
    FIX: add "Full `local_` ids stand plain in 43 commands (n-build's in 29, the pod session's in 20, one other in one), as `jq` arguments, variables and scan patterns."

49. E:283–301: listings, stats and finds. CONFIRMED.
    - Record 40075: `ls -la` of `s8/test/shims` (nine files, two folders, owner, sizes, times of day) and `du -sk` of four folders.
    - Record 43061: `ls -l@ … | sed -n '2,$p'`.
    - `stat` ran in nine commands: 39304, 39673 and 40057; 39601 and 39615; 39903; 43061 and 43088; 44380.
    - `find` without `-prune` ran in 22 commands:
      - over the pod session's scratch: 40062, 40075, 40083, 40096 and 45907;
      - over n-build's: 41350, 43911, 44026 and 44200;
      - over the repository: 42893, 42927 and 44058;
      - over its own scratch, ten: 44080, 44114, 44755, 44949, 44995, 45015, 45114, 45732, 45750 and 45763.
    - Record 40062 printed four names (its result is record 40071). The later records 47303 and 47308 show four `ckpt` entries under `podwatch/rev4` and `rev5`: "symbolic links 1, folders 3".

50. E:302–312: git forms (apart from items 51–53). CONFIRMED. `%ad` once (40652, twelve subjects); `blame` (39727); `ls-tree` of five paths and `check-ignore`/`check-attr` of eight paths (44226); `merge-base --is-ancestor` (41659, 44369); `rev-list --count` (38576); the commit (38311) and push #43 (38570).

51. E:307: "`ls-files -s` of one named path, for its blob id". IMPRECISE. Four commands (39703, 39727, 40254, 40274) ran `git ls-files -s` over the tree with item 3's exclusions and filtered the output by `grep` to named paths.
    FIX: "`ls-files -s` over the tree with item 3's exclusions, filtered to named paths, for their blob ids (four commands)".

52. E:308–309: "`config --get` of named keys (the hooks path, signing, line endings, filters, the untracked cache, the file-system monitor)". IMPRECISE. The filters were read with `git config --get-regexp '^filter[.]'` (record 44226), which counted three keys.
    FIX: "`config --get` of named keys (the hooks path, signing, line endings, the untracked cache, the file-system monitor) and `config --get-regexp` of the filter keys, counted".

53. E:311–312: "`archive` … into its scratch, three times". IMPRECISE. There were three commands but six invocations (41418: three, 43300: two, 43316: one).
    FIX: "…into its scratch, in three commands (six invocations), to rebuild n-build's overlays".

54. E:313–315: "one tree-wide `git grep -l -F` at HEAD for the pod's id, … it printed a count of files and the first eight names, none of them a unit raw." IMPRECISE. Record 44130 ran three tree-wide `git grep -l` at HEAD, with item 3's exclusions and the campaign's but without the stage-name exclusion:
    - two `-F` searches for the pod's id, which printed the count 108 and the first eight names, none of them a unit raw;
    - one `-E` search for two other pods' ids, which printed the count 68.
    FIX: "One command (its record 44130) ran three tree-wide `git grep -l` at HEAD, in W2's precheck, with item 3's exclusions but without the unit's stage-name exclusion: two `-F` for the pod's id, printing a count of files (108) and the first eight names, none of them a unit raw, and one `-E` for two other pods' ids, printing a count (68)."

55. E:316–345: the prints (apart from items 56–57). CONFIRMED against `prints6_out.txt`, the two `.tsv` files and spot reads.
    - 136 file-tool results (Edit 90, Write 46) and 41 SendMessage results.
    - Seven ids in the session list (record 46382).
    - Records 45874 and 45570.
    - The residue patterns in eight results (37858, 37940, 38253, 45001, 45453, 45633, 46038, 46322), with prefixes plain in 45001 and 46322.
    - The partial name in three results (37799, 38089, 46297), and the address in one (46297).
    - The no-reply address in seven Bash results and one Read view.
    - Clock times in four results: 40075, 41831, 45874 and 46485.
    - `ps` elapsed times in six results: 38337, 42291, 42373, 43238, 43572 and 45253.
    - D_s in two results: 38065 and 38742.
    - The memory views and the seven views of other sessions' scratch, as stated.

56. E:326–328: "(`build.sh` twice and `mycmds4.sh` twice, in four `Bash` results)". FAIL. The four results are 45453 (`build.sh`), 46034 (`build.sh`), 46322 (`mycmds4.sh`) and 46355 (`vc_check3.sh` and `vc_check4.sh`).
    FIX: "(`build.sh` twice, `mycmds4.sh` once, and `vc_check3.sh` with `vc_check4.sh` once, in four `Bash` results)".

57. E:337–338: "seven further hits of the clock form, in five `Bash` results and two Read-tool views". IMPRECISE. There are ten hits in those seven results: eight in the five Bash results (38757: 1, 42634: 1, 43716: 4, 45768: 1, 46505: 1) and two in the two Read views.
    FIX: "ten further hits of the clock form, in five `Bash` results and two Read-tool views".

58. E:347–349: the memory files. CONFIRMED. On the memory folder's files: Read 69, Edit 67, Write 1. The folder's path appears in one Bash command (42927, a `sed` mask); in record 45288 only the word stands in a pattern.

59. E:350–352: "through `jq` after a prefilter …; none through `jq` over the whole file. Other sessions' transcripts … each through `jq` after a prefilter". FAIL.
    - Record 41313 ran `jq -c --arg p "$NB" '…' "$T" > /dev/null` over its own whole transcript, output discarded, in addition to a prefiltered `jq`.
    - Records 40145 (`jq … "$TP" | tail`, twice) and 40159 (`jq … "$TP" | /usr/bin/grep -F`, twice) ran `jq` over the pod session's whole transcript and filtered afterwards.
    - n-build's ten commands are prefiltered; their direct-file `jq` runs (44496, 44519, 44525) read an extract in the coordinating session's own scratch.
    FIX: replace "none through `jq` over the whole file" with "but one call (its record 41313) also ran `jq` over the whole file, its output discarded". Replace "each through `jq` after a prefilter, masked" with "through `jq` after a prefilter, masked, but for two of the pod session's (its records 40145 and 40159), which ran `jq` over the whole file and filtered after".

60. E:359–362: "in 116 `Bash` commands (98 naming n-build's, 19 the pod session's, one both)". IMPRECISE. Records 45526 (a path built from the pod session's prefix, with an `ls` of the system's temporary project folder) and 45907 (an `ls -d` of the pod session's scratch by glob, then a `find` over its `w1req/`) also name the pod session's scratch. The total stays 116.
    FIX: "(98 naming n-build's, 21 the pod session's, three both)".

61. E:359–366: the rest of this bullet. CONFIRMED. The seven Read views are records 40033, 40236, 40249, 44034, 44036, 44038 and 44040. The three scripts were run at 41400, 41418, 43316, 43322 and 43572, read whole at 41387 and 41400, and hold no interpreter line. The climbing redirect is at record 43911.

62. E:367–369: the interpreter only in the two screen windows, and `pgrep` counting two processes. CONFIRMED (records 38331 and 44396). Record 38337 shows the editor's helpers, 16 days old, by basename.

63. E:370–373: "five more checks … during n-build's W1 (its record 42291)…; and four times after (its records 42373, 43238, 43572 and 45253), the editor's helper alone". FAIL. Record 42877, which has `ps` in its command, also printed the helper's process line with its full path (masked), on its result line 20.
    FIX: "six more checks for running interpreters, … during n-build's W1 (its record 42291) …; and five times after (its records 42373, 42877, 43238, 43572 and 45253), the editor's helper alone".

64. E:375–385: the five slips (apart from item 65). CONFIRMED. Records 37799 and 38089; 41734 and 41987; 46229 ("No such file or directory"); 46297; 21 Bash calls after 46297 within the span.

65. E:385: "and 9 of the span's 21 later `Bash` calls carried them". IMPRECISE. The address form is in nine of the calls: as a mask in 46303, 46405, 46460, 46480, 46485, 46499 and 46695, and as a count pattern in 46548 and 46604. The tool-call-id form is in only six of them (the masks other than 46405).
    FIX: "and 9 of the span's 21 later `Bash` calls carried the address form (seven as a mask, two as a count), six of them the tool-call-id form too".

66. E:387–390: the four items held again. CONFIRMED. HEAD's RESULTS.md lines 727–730 (`3c85e72`'s entry) hold the same four items.

67. E:395–396 and MSG:1: "Not pushed at commit: item 8 is the PI's word, for the BUILD's commit and for this one." NOT CHECKABLE: it concerns the time after the commit, and origin was not read (no network).

68. E:394–395 and MSG:1: "The commit-time count of the home-folder prefix over the staged diff is 0." NOT CHECKABLE: this is the commit's own check.

69. E:395 and MSG:1: "The coordinating session ran nothing on a model." CONFIRMED for records 37794–46703. The interpreter ran only in the two screen windows, on the screen and gitleaks scripts. The `ps` checks show only the editor's helper and n-build's W1 processes. Runpod was read only.

70. CL:1–9: the head (sha256 in full, 25,332 bytes, 89 lines; committed by path, unchanged; on `1a60528`). CONFIRMED, as in items 2 and 35.

71. CL:18–20 and CL:38–46: "Every figure the seat can recount is equal", "is right", "worded apart from the raw's §7 by design", and push #43 with its pre-push check and read-back. CONFIRMED. The quotes are in raw 1's §0 and §2, and the last at its line 43. The push is in records 38509 and 38570 (exit 0). The saved screens show six classes CLEAR, gitleaks 0 and gl5 exit 0. Raw 1's head records both reads of origin's main.

72. DRAFT: the placement. CONFIRMED. I rebuilt it from HEAD's RESULTS.md: lines 1–23, the entry, lines 24–463, the BUILD close line, lines 464–750, the close line on `3c85e72`, lines 751–1006, the lock close line, then line 1007 to the end. `cmp` found the rebuild equal to DRAFT. `LC_ALL=en_US.UTF-8 /usr/bin/grep` found no line over 118 characters except the entry's five link lines. The entry ends with one blank line, and each close-line file ends ".\n".

73. MSG: ASCII only, the co-author line last, and its claims. CONFIRMED. MSG has no byte over 127 and three lines, the last the co-author line. Each claim was found in the entry and checked above: the routing raws byte for byte, the relays' parts by `cmp`, grant v1 withdrawn unused, W2's screen (six classes CLEAR, gitleaks 0) and "through record 46703". Its last three claims are items 67–69.

74. E:392–394 and MSG:1: the files committed by path. CONFIRMED for the files that exist (the placement and RR3 item 7). The values-check raw is written after this check.

OBSERVATIONS

1. Record 47156 is marked as human-origin, but it holds the two sessions' turn-end notes and the app's line "Something went wrong while you were working…". It is not a PI word, and the entry uses only the notes.
2. The routing raws word the added final newline in two ways: RR1 says "the newline the extraction adds", while RR2 and RR3 say "a newline the raw adds". The bytes are right in all three.
3. CL:9, "as that session ordered under those items": the first routing's item 5 names the next notes commit itself, and the third's item 7 names this commit. Only the second's item 11 left the commit to the coordinating session's order. Possible wording: "as those items have it (item 11 of the second routing leaving the commit to that session's order)".
4. The second routing's item 11 and the third's item 7 say "on its notes entry", which the entry reads as `3c85e72`'s entry, so one close line answers three items. This is a reading the seat may want to confirm.
5. Records 45526 and 45907 also ran a name-only `ls` of the system's temporary project folder, and of the pod session's scratch by glob. The listings bullet names only the long listing and the `ls -l@`.
6. The forward's "74 lines" (E:224) counts a last line that has no newline: `grep -c ''` gives 74 and `wc -l` gives 73.
7. The coordinating session's own checks use `awk`: record 40101's word list, the transcript prefilters, and its W1 close note, which lists `awk` among tools run with "no interpreter". Under a checker's brief, `awk` is an interpreter. The entry names `awk` but does not class it; that is for the seat.

MY OWN DEPARTURES
Counted from my own Bash command texts: 298 Bash calls and 12 Read calls in all.

1. Interpreter: `awk 'END{print NR}'` ran once, on one file in `<own>`, and printed 74. The word "awk" also appears in two command texts as part of a shell variable's name; nothing ran.
2. `jq` outside `<transcript>`: in 15 commands it ran over my own transcript, prefiltered by `grep -F`, to count my calls for this section. They printed counts and masked command fragments.
3. Transcript reads: 172 commands set or read `<transcript>` through `sed -n` or `grep -F` before `jq`, with these exceptions:
   - one `grep -n` over the whole file printed thousands of record numbers (the app kept the output; I did not open it);
   - seven whole-file counts (`wc -l`, `grep -c`) each printed one number;
   - one empty variable made `sed -n` pass the whole file to `jq` (the app kept the output; I did not open it);
   - records after the listing's span were read in nine commands (47156; 47200–47302; 47302; 47303; 47304–48088; 47389; 47390; 46704 to the end);
   - at least eight scans printed more than the record a finding needed (record-type lists, the 31 wrap-up asks, the first lines of SendMessages in three ranges, the four human records, the `.origin` of user records); one of them printed two peer messages whole, with session ids, scratch paths and the user's name.
4. Identifiers typed:
   - my own session's id prefix, plain, once (a `printf`);
   - the three sessions' id prefixes, plain, as `sed` mask patterns in four commands (all three in three commands; n-build's and the pod session's in one);
   - fragments of session UUIDs, plain, in three commands;
   - a part of the user's name of four or more characters, once (a `sed` mask);
   - the home root's first components in several mask patterns;
   - in many masks, the id prefixes written as an alternation of the bracketed and the plain first character, rather than as a bracket class;
   - my own transcript's agent id, with its first character bracketed, in 15 commands;
   - the 12 Read calls by full paths, which hold the user's name and the session id.
5. Guard words: one command, refused by the app's safety check before it ran, held the campaign folder's name plain in an `echo` string. Everywhere else the guard words appear only bracketed or as per-character classes, and the folder's name only in item 3's pathspec (one `git ls-files`).
6. Prints in my tool output:
   - The user's name:
     - in two screen folders' paths printed by one `ls`, with the session id;
     - in my mask expression, echoed by `sed` errors once per loop iteration;
     - split across two fragments by a `grep -o` window (record 45526's text);
     - in one temporary-folder path printed whole (record 41313's text);
     - as a second spelling, beside the temporary root's uid (record 44114's text);
     - as name parts and bracketed residue in `prints6_out.txt`.
   - Session ids, in the two peer messages and the `ls` paths.
   - The pod session's id prefix (from `mycmds4.sh`) and UUID fragments (from 44114).
   - The pod's id, twice.
   - Origin's host and repository name, with the account masked.
   - One clock time, in a gitleaks run line.
   - The two sessions' titles, one holding a guard word, twice.
7. Git forms outside item 1, in 13 commands:
   - `git show HEAD:RESULTS.md` (14 invocations);
   - `git log -1 --format` of three revs without a pathspec, and of one named raw;
   - `git rev-parse` of revs in four commands (one `--short` call with two revs failed);
   - `git cat-file -e` of one named blob;
   - `git check-ignore -v --no-index` of five named raws;
   - `git status --porcelain -- results/raw`;
   - `git ls-files` of one named file;
   - `git diff --quiet HEAD -- RESULTS.md`, twice.
   One `git ls-files` ran over the tree with item 3's pathspec and the campaign's exclusion. None reached origin.
8. Listings and finds: a name-only `ls` in seven commands, all of folders in `<own>` (one printed two folders' full paths as headers). `find` ran in three commands over `<own>`, each pruning `ckpt` and `reports` by `-name` rather than item 1's `-path` form; one of them printed the pruned entries (none).
9. Sizes and counts: `wc -c` in five commands (the five raws' bytes in `<repo>`, and files in `<own>`, the BUILD close line among them); `wc -l` in 44, `wc -w` in 9 and `grep -c` in many; `od -c` in 7, `iconv` in 1, `cmp` in 11. No `stat` and no `du`.
10. Content reads of named files:
    - `<own>` files read by `sed -n`, `cat -n` (16 commands), `head`, `tail`, `fold` and `grep`;
    - 12 Read views: the brief three times, six frozen files, and the three seat raws in `<repo>`;
    - named `<repo>` files in 34 commands: the seat's raws, n-build's blocks, RESULTS.md, the routing raws of 2026-12-08 and 2026-12-06, the seat's raw of 2026-12-08, and three seat raws of 2026-11-28 (by count, with one line of one printed).
11. Other: the app's safety check refused one command because it could not parse it; nothing ran. zsh's MULTIOS doubled one command's output; nothing was written. Redirects went only to `/dev/null`, and I wrote nothing. Nothing reached the network. I touched nothing in other sessions' folders or transcripts, the memory folder, any `ckpt`/`reports` folder or the campaign folder.

TALLIES
74 items: CONFIRMED 52, IMPRECISE 14, FAIL 6, NOT CHECKABLE 2. Observations: 7.
