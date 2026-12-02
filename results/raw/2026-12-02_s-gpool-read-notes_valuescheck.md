# The coordinating session's notes on the PI's routing of the seat's answer to the v0.2 referent check's notes and its
read of G-POOL (s) (PI date 2026-12-02): the blind values-check, as returned, with every disposition

2026-12-02. Code (the coordinating session).

**What was checked.** One blind pass by a subagent, over these drafts:
- the entry's draft (sha256 `afe5210d…60de`, 85 lines);
- the coordinating session's close line on `d561d42`'s entry (`49e8e2ac…4f71`, 27 lines);
- n-build's close line on the referent check's notes, placed verbatim (`64b45e03…1e6c`, 46 lines);
- n-build's close line on the G-POOL entry, placed verbatim (`e2c71274…2f8d`, 29 lines);
- the routing raw (`9d880463…48c1`, 49 lines);
- the commit message's draft (`85a85486…e4b7`, 3 lines);
- their placement in a draft of the new `RESULTS.md` (`21d63c81…db77`, 44,726 lines).

No run was live on the laptop. The pass was read-only and ran no Python.

**The checker's brief** was a file in the coordinating session's scratch folder (sha256 `e64217de…8e4f`, 97 lines),
named in the Agent call's prompt by its path and full sha256, with its main bars restated. The subagent confirmed the
sha256 and read the brief whole before anything else. The brief is not committed, because it names the local roots in
full. It:
- named the sources: the seat's raw, read whole through a mask of its one plain naming of the campaign's data folder;
  the repository at `d561d42` (`d561d42`'s and `26243fb`'s entries, the referent-check raw, PROPOSAL-s v0.2 and the
  G-POOL record's files); the PI's records in the coordinating session's transcript (the routing, the "Push it" and
  the question it answers) with their extractions; the relay to n-build; n-build's messages and the pod session's
  report; the coordinating session's own checks; and push #36's and the screen's records;
- told the checker that the transcript's compaction summaries are not sources;
- quoted the list of record v2's items 1–5 verbatim, from `2026-11-10_list-of-record-v2_design-to-code_answers.md`
  (its lines 18–22);
- barred any interpreter but `shasum` and `jq` (with `jq` over the screen's `gl.json` for counts and comparisons
  only), any write and any network; a whole-tree `git status`; anything under `data/*/ckpt`, `data/*/reports` or the
  campaign folder, and the Q-F3 raws; the memory folder, other sessions' folders and the side-session notes folder;
  guard words and the campaign folder's plain name in any command text; long and time-ordered listings, an unpruned
  `find`, and `git ls-tree` but with `--name-only` or `--object-only`; and printing a matched string from the screen's
  outputs or the paste markup's tag text;
- set item 3's pathspec, with the campaign folder's and the gate artifacts' exclusions, on every git command over the
  tree or a range;
- barred from the report local paths, session ids, the user's name, any email address or email domain, any address or
  port, the volume's host name, and clock times.

**The report** is in §2, extracted verbatim by `jq` from the subagent's hand-back, its `SubagentHandback` call in its
own transcript, byte for byte, with no mask: 455 lines as `jq -r` wrote them (the message's 454 newlines, its last
line ended by the newline `jq` adds; sha256 `9a0e7369…8a5b`).
- It is equal by `cmp` to the hand-back as the coordinating session's transcript records it, with the harness's
  two-space indent stripped; the harness's frame follows it there.
- It names no local root. Its `<repo>`, `<own>` and `<transcript>` are the repository, the coordinating session's
  scratch and its transcript.
- Its tool calls, by a count of distinct tool-use ids in its transcript: 90 `Bash`, 7 `Read` and the hand-back.

**Totals:** 59 items (52 CONFIRMED, 6 IMPRECISE, 0 FAIL, 1 NOT CHECKABLE) and 7 observations.

## 1. Dispositions

- **The six IMPRECISE items,** each applied in the checker's words:
  - item 6 (the entry's account of item 1, "where the block's has", read as a replacement): now "item 1 spells out the
    clause rule (the INC0 condition named; "a print rule") and shortens the block's "649 tuples stand; G-ANL-s's
    battery takes the six clause cases" to "649 tuples stand, six battery cases"";
  - item 11 (the entry's "[go]" for item 1's bracket): now "[go to G-ANL-s on this word]";
  - item 12 (the entry's "which the seat owes" on item 5, a clause the routing drops): removed;
  - item 18 (the entry's "this commit's run and commit windows" for `d561d42`'s): now "`d561d42`'s run and commit
    windows";
  - item 22 (the entry's tails of the dpo session's two digests, written by eye at six and five characters): now
    `8dae7dad…e3fb` and `42ea0a65…bfd1`, by `cut`;
  - item 27 (the coordinating session's close line, which gave the PI's item 3 as the seat's raw's): now "is committed
    by path in the commit that adds this line (item 6, "[route]"); the PI's routing of 2026-12-02 reads, at item 3,
    "…"".
- **The NOT CHECKABLE item** (59): the commit's own and what follows it, met by the gate, the verify and the push's
  checks, or owed after the commit.
- **The observations:**
  - 1, the relay's account of the differences, narrower than the entry's, and its digest written with a
    seven-character tail: noted; the relay is not committed, and the entry's account is the fuller one;
  - 2, n-build's message on its link lines (three over 118 characters, not two): noted; the files are placed as sent;
  - 3, where the G-POOL windows are recorded: applied in the coordinating session's words; the entry now says the run
    window is in `d561d42`'s entry and its commit window in the close line here, the BUILD entry to record the battery
    windows;
  - 4, windows 2, 3 and 6 not summarized in the entry: noted; the BUILD entry is to record them;
  - 5, m39's withdrawal in two steps: noted; the entry's "withdrew" covers both;
  - 6, PI-1's route (iii) resting on one session's answer: applied in the coordinating session's words; the entry now
    says the pod session, through which the November copies came, no longer holds them, so the route "has no holder
    known";
  - 7, the seat's raw's one plain naming of the Q-F3 campaign's data folder: applied in the coordinating session's
    words; the entry's bullet on the raw now says so and that the raw is committed unchanged.
- **The checker's own departures,** as its report states them: for the seat to class. Among them: one mask command
  that typed the paste markup's tag name in a `sed` pattern (it matched nothing); one `jq` over the screen's `gl.json`
  that printed the finding's rule, file, line and commit prefix beyond counts; and two printed lines of the gitleaks
  run record carrying a clock time, in tool output only.
- **Edits after the check:** the six applications, observations 3, 6 and 7, the values-check's own lines in the entry
  and the message, and the rewraps they needed; checked by tool, by a word diff of each checked copy against its final
  text, each hunk an application, an observation's change, a rewrap or a fill. No second pass was made.

## 2. The report, as returned

# Blind values-check: the coordinating session's notes on the PI's routing of 2026-12-02 (after `d561d42`)

**The brief:** `<own>/s2026-12-02/gpool-read/brief.md`. `shasum -a 256` matched the given digest, `e64217de…8e4f` by `cut`, and `wc -l` gave 97 lines. I read it whole and followed it.

**The texts checked:** the frozen copies in `<own>/s2026-12-02/gpool-read/`. Each is at the hash in `checked_manifest.txt` (my `shasum` and `wc -l`):
- `checked_entry.md`: `afe5210d…60de`, 85 lines
- `checked_close_d561d42.md`: `49e8e2ac…4f71`, 27 lines
- `checked_close_nb_refcheck.md`: `64b45e03…1e6c`, 46 lines
- `checked_close_nb_gpool.md`: `e2c71274…2f8d`, 29 lines
- `checked_routing_raw.md`: `9d880463…48c1`, 49 lines
- `checked_msg.txt`: `85a85486…e4b7`, 3 lines
- `checked_RESULTS_draft.md`: `21d63c81…db77`, 44,726 lines

**Results:** 59 items: 52 CONFIRMED, 6 IMPRECISE, 0 FAIL, 1 NOT CHECKABLE. 7 observations.

## Items

### The seat's raw

1. **Claim:** the seat's raw is sha256 `6fc62d98…625c` in full, 79 lines, 13,711 bytes, untracked. This appears in entry L5–8, the routing raw L3, refcheck close line L6, the close lines' full digests, and the message.
   - **Verdict:** CONFIRMED.
   - **Evidence:**
     - `shasum`, `wc -l` and `wc -c` give `6fc62d9848e245c2045d6f2aa1b55f9a6123b6225c5a55048bd84cbef251625c`, 79 and 13711. This equals the PI's block, line 2.
     - `git status --porcelain -- results/raw` shows `??`. `git check-ignore` exits 1, so the raw is not ignored.
     - `git log --all --diff-filter=A` on its path prints nothing, and `git ls-files` prints nothing.
     - The abbreviation `6fc62d98…625c` is right by `cut`.

### The entry (`checked_entry.md`)

2. **Claim (L1–4):** the head: "PI date 2026-12-02; "Route as given"", the seat's raw committed by path, close lines on `26243fb`'s and `d561d42`'s entries, push #36 recorded, and the push is the PI's word.
   - **Verdict:** CONFIRMED.
   - **Evidence:** the PI's block line 1 is "PI date 2026-12-02." The PI's words are " Route as given". Item 6 and item 7 "[yours]" match.

3. **Claim (L5–8):** "re-hashed equal to the routing's head by tool …, untracked and not ignored, with HEAD and origin's main at `d561d42`, and read whole … It brings no new version of PROPOSAL-s."
   - **Verdict:** CONFIRMED.
   - **Evidence:**
     - The coordinating session's check of 2026-12-02, its first after the routing, printed "ok the seat's raw: sha256 in full, 79 lines, 13,711 bytes", "status: ?? …; tracked: no; ignored: no", HEAD `d561d42e…` and tracking `d561d42`.
     - Its Read of the raw had no offset and no limit, and it returned all 79 lines (80 numbered lines).
     - My `git rev-parse` of HEAD and of the tracking ref both give `d561d42e8854b541b8bb5d5c7621caab84d78ba7`.
     - The seat's raw line 64 has "No new version of PROPOSAL-s."
     - A name-only `ls` shows only v0.2 at the root and v0.0 and v0.1 in `archive/`.

4. **Claim (L9–13):** the routing raw is "`9d880463…48c1`, 49 lines": "17 lines from inside the paste markup …, and the PI's own words …, each extracted by `jq`, beside push #36's question and answer (§2)".
   - **Verdict:** CONFIRMED, for the checked copy. The committed file's own re-hash is under item 59.
   - **Evidence:**
     - The `shasum` abbreviation is right by `cut`, and `wc -l` gives 49.
     - The routing raw's lines 12–28 are equal by `cmp` to `pi_block.txt`. That file is equal by `cmp` to lines 4–20 of `jq -r` over the PI's routing record (a plain string of 23 lines).
     - The coordinating session's own extraction was by `jq`, and `prep.sh` re-extracts by `jq`.

5. **Claim (L14–16):** in the head, the PI's paste gives the sha256 in full, the lines and the bytes, and "untracked by the seat, sha256 verified on the laptop". The block's head names the file, "leaves the sha256 and bytes to the paste" and adds "No new version of PROPOSAL-s".
   - **Verdict:** CONFIRMED.
   - **Evidence:** I ran `diff` of the seat's raw lines 64–79 (bold and backticks removed) against `pi_block.txt`. Line 1 is "File placed: … (sha256 and bytes in the paste block). No new version of PROPOSAL-s." against two lines carrying the digest, "79 lines, 13,711 bytes".

6. **Claim (L17–18):** "item 1 spells out the clause rule (the INC0 condition named; "a print rule"), where the block's has "649 tuples stand; G-ANL-s's battery takes the six clause cases"".
   - **Verdict:** IMPRECISE.
   - **Evidence:** the `diff` shows the PI's item 1 keeps those figures in shorter words: "…both where both hold); a print rule, 649 tuples stand, six battery cases [go to G-ANL-s on this word]." "Where the block's has" reads as a replacement.
   - **Fix:** "- item 1 spells out the clause rule (the INC0 condition named; "a print rule") and shortens the block's "649 tuples stand; G-ANL-s's battery takes the six clause cases" to "649 tuples stand, six battery cases";"

7. **Claim (L19–21):** item 3 adds "(every artifact equal from the keys)". Item 5 names the departures by source and drops "(owed by the seat)". Item 6 reads "the raw" for "this raw". Item 7 drops "`d561d42` and", "which push #36 had taken to origin's main".
   - **Verdict:** CONFIRMED.
   - **Evidence:**
     - The `diff` lines for items 3, 5, 6 and 7 show each change.
     - Each quoted phrase is present by `grep -F`: the first in the PI's block and not in the raw, the others in the seat's raw.
     - The PI's "Push it", the push and its read-back are all earlier in the transcript than the routing record of 2026-12-02.

8. **Claim (L22):** "the block's last line, "PI: ___", stands as "PI:" in the paste, and the PI's words follow the paste".
   - **Verdict:** CONFIRMED.
   - **Evidence:** the `diff` gives line 16 against line 17. The record's line 23 comes after the closing markup line, line 21.

9. **Claim (L23–24):** section heads are plain, code marks are dropped, "and there is wording besides, none of it changing a ruling". Implied: nothing else is missed.
   - **Verdict:** CONFIRMED.
   - **Evidence:** the only other changes in the `diff` are wording:
     - "the raw's §1 item 3" (item 1)
     - ", P5's runner rule" for " and P5's runner rule" (item 2)
     - "the raw's §4" (item 5)
     - "These" for "these" (item 7)

     Item 4 is identical. No difference is missed.

10. **Claim (L25–27):** "The relay, verbatim: to n-build, the message whole …, each part equal by `cmp` to its lines of the record, and the sent text, extracted by `jq`, equal by `cmp` to its file. No relay went to the other sessions."
    - **Verdict:** CONFIRMED.
    - **Evidence:**
      - The relay is the SendMessage tool use after the routing, to n-build's id (the brief's prefix). Its message is equal by `cmp` to `rec_nbuild.txt`, which equals `blk_nbuild.txt` (both `ea374344…5631`).
      - `blk_nbuild.txt` lines 4–20 equal `pi_block.txt`, and line 24 equals `pi_words.txt`. The rest equals `tpl_nbuild.txt` without its two placeholders.
      - The session's records printed "ok block 1 = the seat's block as pasted (17 lines)", "ok block 2 = the PI's words" and "ok the sent relay = blk_nbuild.txt". The tool result says the message was queued for n-build.
      - On 2026-12-02 the session made three SendMessage calls, all to n-build: one before the routing (after push #36), the relay, and the battery-window-6 grant. It used no other messaging tool.

11. **Claim (L28–32):** "so G-ANL-s (step 6) proceeds on it after the BUILD [go]".
    - **Verdict:** IMPRECISE.
    - **Evidence:** "[go]" is not item 1's bracket. `grep -F '[go]'` finds 0 in the seat's raw and 0 in the PI's block. Item 1's bracket is "[go to G-ANL-s on this word]". The other brackets on these lines, "[record]" and "[accept]", are verbatim.
    - **Fix:** replace "[go]" with "[go to G-ANL-s on this word]".

12. **Claim (L33–34):** "Item 5: … and the two pattern classes go to the list of record v3, which the seat owes."
    - **Verdict:** IMPRECISE.
    - **Evidence:** "owed by the seat" occurs 0 times in the PI's block and once in the seat's raw (§5). The entry's own L20 says item 5 "drops "(owed by the seat)"". So this sentence gives item 5 a clause the routing drops.
    - **Fix:** "- **Item 5:** every departure of the seat's raw §4 is inert (the referent check's two, review v1's three, the values-check's five), and the two pattern classes go to the list of record v3."

13. **Claim (L35–38):** the seat's raw §1, "the last paragraph's last sentence", verbatim.
    - **Verdict:** CONFIRMED.
    - **Evidence:**
      - I unwrapped entry lines 37–38 (dropped the leading `    > `, joined with a space). The result is equal by `cmp`, byte for byte, to the seat's raw line 24 after "Accepted. ".
      - Line 24 is §1's last paragraph: line 25 is blank and line 26 is "## 2.". It holds one "Accepted. ".
      - `q1.txt` is equal to it.

14. **Claim (L39):** "each placed as written or sent; nothing else on any entry moves".
    - **Verdict:** CONFIRMED.
    - **Evidence:** see item 57.

15. **Claim (L40–47):** n-build's close line on the referent check's notes:
    - after R:225 at `d561d42`, "sent as a file by path, sha256 `64b45e03…1e6c`, 46 lines, and copied cmp-equal";
    - it names the seat's raw with its full sha256, bytes and lines, and the referent-check raw abbreviated;
    - it quotes the brackets of items 1, 2, 4, 5 and 6;
    - it has a bullet for each of the eight topics listed.

    - **Verdict:** CONFIRMED.
    - **Evidence:**
      - At HEAD, R:225 ends "after this commit's verify and the screen.": the last text line of `26243fb`'s entry (R:115–225). R:226 is blank and R:227 heads `a3d9f73`'s entry.
      - n-build's close-lines message (2026-12-02) gives a path in its scratch and "sha256 64b45e03…, 46 lines, 4,489 bytes". My `shasum`, `wc -l` and `wc -c` agree.
      - The coordinating session's copy record printed "copied cmp-equal; the sha256 sent; 46 lines; 4489 bytes". The two copies in `<own>` are equal by `cmp`.
      - The file has eight sub-bullets, at L14, 21, 25, 30, 33, 35, 41 and 44, in the order listed. The brackets are at L11–13.

16. **Claim (L48–52):** n-build's close line on the G-POOL entry:
    - after R:113, `e2c71274…2f8d`, 29 lines, copied cmp-equal;
    - it gives the seat's raw's full sha256 and the brackets of items 3, 5 and 6;
    - it has a bullet for each of the six topics listed.

    - **Verdict:** CONFIRMED.
    - **Evidence:**
      - R:113 ends "**Not pushed.**", the last line of `d561d42`'s entry. R:114 is blank.
      - n-build's message gives "e2c71274…, 29 lines, 2,840 bytes". My counts agree. The copy record printed "copied cmp-equal".
      - The file has six sub-bullets, at L9, 12, 19, 24, 25 and 28.

17. **Claim (L53–55):** "n-build checked both by tool (their 31 quoted strings, 19 and 12, …; the anchors; the digests; widths, blank lines and personal data) and reports no blind check".
    - **Verdict:** CONFIRMED.
    - **Evidence:**
      - n-build's message says "All 31 quoted strings (19 in line 1, 12 in line 2) appear verbatim in the seat's raw or in your relay…", with anchors, digests, widths and a personal-data screen. It names no blind check.
      - My own extraction of double-quoted strings, with wrapped lines joined, finds 19 and 12. Each one is found by `grep -F` in the seat's raw (bold dropped) or in the PI's block and words.

18. **Claim (L56–58):** "The coordinating session's, on `d561d42`'s entry, after n-build's there: this commit's run and commit windows, its verify, the screen of `26243fb..d561d42` with its one read gitleaks string …".
    - **Verdict:** IMPRECISE.
    - **Evidence:** everywhere else in the entry "this commit" means the notes commit (L3, L52, L54, L74, and L75's "This commit"). Here it means `d561d42`. The rest is right: `gl.json` holds one finding, generic-api-key in `data/s/pool/gpool.json` at line 99. Its string equals the `shasum` of `valence_core/m/keys.py` at `d561d42` (shell comparison printed "yes").
    - **Fix:** "…after n-build's there: `d561d42`'s run and commit windows, its verify, the screen of `26243fb..d561d42` …".

19. **Claim (L59–65):** push #36: `26243fb..d561d42`, the full hash, on the PI's "Push it", in answer to the quoted question. It went after the verify, the screen and the pre-push (which "accepted the one read string and nothing else"), and was read back by `ls-remote`, the tracking ref and HEAD, behind and ahead 0 and 0. `d561d42`'s entry named `26243fb` and recorded push #35.
    - **Verdict:** CONFIRMED.
    - **Evidence:**
      - `<own>/push36/push_out.txt`: "26243fb..d561d42 … -> main", push exit 0.
      - `record.txt`: `ls-remote`, the tracking ref and HEAD all `d561d42e8854b541b8bb5d5c7621caab84d78ba7`, "behind/ahead 0 0", READBACK PASS.
      - `prepush_out.txt`: "6 classes CLEAR…" and "gitleaks: the one known finding (generic-api-key, gpool.json:99, keys.py's sha256), nothing else", PREPUSH PASS. `prepush.sh` asserts exactly one finding.
      - Order in the transcript: verify, screen and a dry pre-push on 2026-12-01; then the PI's word; then the pre-push re-run; then the push.
      - `q_push.txt` and `a_push.txt` are equal by `cmp` to their records.
      - R:30–31 name `26243fb4995179acd38e3cddd5b4de8bbd3ea2a2` and push #35.

20. **Claim (L66–70):** since push #35:
    - the G-POOL run and commit windows;
    - battery windows 1–5, with "the null mutant PASS, 52 of 55 mutants killed and 3 surviving, each a gap in the test, two of them killed by kit5's fixes in window 5";
    - battery window 6 for m39, "which n-build first argued was equivalent and then withdrew, giving it a fixture".

    - **Verdict:** CONFIRMED.
    - **Evidence:**
      - The grants for windows 1–5 (2026-12-01) and 6 (2026-12-02) are in the transcript.
      - Window 4's tally check printed "MUTATION PASS: null mutant PASS; 52 KILLED, 3 SURVIVED, 0 ERROR of 55", survivors m18, m28 and m39.
      - Window 5's check printed m18 KILLED and m28 KILLED.
      - n-build argued m39 equivalent on 2026-12-01 ("I'd keep the explicit pause … and declare m39 equivalent"). On 2026-12-02 it wrote "m39 is NOT an equivalent mutant; my earlier argument was wrong. A new self-test fixture tells the two forms apart." and called it window 4's third test gap.
      - Window 6 closed with m39 KILLED. See observations 4 and 5.

21. **Claim (L71–73):** block v4 is "`2644cc68…7f9f`, 475 lines: Q1–Q6 for the seat, PI-1 and PI-2 for the PI; the pod session has since confirmed that it no longer holds the two tokenizer configs, so PI-1's route (iii) is gone".
    - **Verdict:** CONFIRMED.
    - **Evidence:**
      - The copy record of 2026-12-01 printed "copied, cmp-equal" and "sha256 in full, 475 lines, 36,241 bytes". My `shasum` and `wc -l` of the `<own>` copy agree, and the abbreviation is right by `cut`.
      - Q1–Q6 are in its §3, at lines 274–299. PI-1 is at line 303 and PI-2 at 327, both in §4.
      - The pod session's turn report (2026-12-01) says "I no longer have either tokenizer file."
      - The block went to the PI by file share on 2026-12-01, captioned "Not placed, not committed". See observation 6.

22. **Claim (L73–74):** "full disclosure of C (`8dae7dad…73e3fb`, 338 lines) with its blind check (`42ea0a65…7bfd1`, 115 lines)".
    - **Verdict:** IMPRECISE.
    - **Evidence:** the full digests come from the coordinating session's copy record of 2026-12-01, which printed "sha256 equal in full; 338 lines" and "115 lines". The tails given are 6 and 5 characters long. By `cut`, the first 8 … last 4 forms are `8dae7dad…e3fb` and `42ea0a65…bfd1`.
    - **Fix:** "(`8dae7dad…e3fb`, 338 lines) with its blind check (`42ea0a65…bfd1`, 115 lines)".

23. **Claim (L75):** "Item 7, the push: "[yours]", the PI's own word."
    - **Verdict:** CONFIRMED.
    - **Evidence:** the PI's block line 15 is "7. These commits' push [yours]." The rest of L75–76 is under item 59.

24. **Claim (L77–80):** "Held for the next notes entry, as `a3d9f73`'s entry has it: …".
    - **Verdict:** CONFIRMED.
    - **Evidence:** `diff` of R:338–341 (in `a3d9f73`'s entry) against L77–80, both unwrapped, differs only in "as `e9ca222`'s entry" for "as `a3d9f73`'s entry" and "the last" for "the last two".

25. **Claim (L83–84):** "The coordinating session ran nothing on a model."
    - **Verdict:** CONFIRMED.
    - **Evidence:** the session made 49 Bash calls from the G-POOL kit check (2026-12-01) to the draft build. Every other interpreter word in them sits in a process-count pattern. Only two lines start an interpreter: the screen's two text scripts on 2026-12-01.

### The close line on `d561d42` (`checked_close_d561d42.md`)

26. **Claim (L1–2):** "(PI date 2026-12-02, the thread's seventh sitting), …, item 6 of section C".
    - **Verdict:** CONFIRMED.
    - **Evidence:** the seat's raw line 3 says "the thread's seventh sitting". Item 6 is in section C of the PI's block.

27. **Claim (L2–6):** "The seat's raw, …, whose item 3 reads "G-POOL (s) PASS stands on the seat's rebuild (every artifact equal from the keys); Code's twelve readings accepted [accept]" in the PI's routing …".
    - **Verdict:** IMPRECISE.
    - **Evidence:** the raw's own §5 item 3 (line 69) has no "(every artifact equal from the keys)" (`grep -F` count 0). The quoted text is the PI's routing item 3 (`pi_block.txt` line 7), and it is verbatim there.
    - **Fix:** "The seat's raw, [link] (sha256 `6fc62d98…251625c` in full), is committed by path in the commit that adds this line (item 6, "[route]"); the PI's routing of 2026-12-02 reads, at item 3, "G-POOL (s) PASS stands on the seat's rebuild (every artifact equal from the keys); Code's twelve readings accepted [accept]"." Keep the digest in full, as now.

28. **Claim (L8–13):** the run window, including the kit v3 manifest `d1d5924c…26ac`, the six files, the reads, the `s_pool.py` facts, tree, date and power, the end notice "ended, exit status 0", `after`'s ALL PASS, and the post-run check.
    - **Verdict:** CONFIRMED.
    - **Evidence:**
      - n-build's request names "The kit, v3".
      - The kit check printed "ok manifest at its sha256, 6 lines" and six "OK". It showed HEAD = tracking = `26243fb`, nothing staged, and AC power.
      - Its Reads of `gpool_steps.sh` and `NOTES.md` had no limits and returned 455 and 131 numbered lines, so each file was read whole (454 and 130 lines).
      - The `s_pool.py` check printed process-start count 0, a `mkdir`, and `os.rename(stage, out_dir)  # all four, or none`.
      - n-build's notice reads "G-POOL (s): ended, exit status 0", then "after: ALL PASS".
      - The post-run check printed HEAD unchanged, "untracked, at its pin c44bd05e…2945", the four outputs "at the printed sha256, ignored", the two raws "the sha256 sent", and POST-RUN CHECK PASS.

29. **Claim (L14–18):** the commit window: the 11 files at their sha256s and line counts; `.gitignore` as HEAD's 433 lines plus 13 appended; `check-ignore` results; RESULTS.md as its parent with the entry inserted; the entry and message read whole; the screen showing 0 except the launch-review raw's two pattern lines.
    - **Verdict:** CONFIRMED.
    - **Evidence:**
      - The record printed 11 "ok … sha256 in full, N lines" and "ok .gitignore = HEAD's 433 lines + 13 appended".
      - `check-ignore` gave exit 1 for the four outputs. It gave exit 0 for one staging name and two other names.
      - It printed "ok RESULTS.md = HEAD's with lines 24-114 inserted".
      - It read lines 24–114 (offset 24, limit 91) and the whole message, printed by `fold`.
      - The screen counted 0 everywhere except 2 bare-path lines at the launch-review raw's lines 420 and 446.
      - My own `git show 26243fb:.gitignore | wc -l` gives 433, and at `d561d42` it gives 446.

30. **Claim (L19–20):** "VERIFY PASS: one parent; nine files added and two modified, each blob at its granted sha256; the message byte-equal to its file; 5,574 lines added, none removed."
    - **Verdict:** CONFIRMED.
    - **Evidence:**
      - The verify record printed each of these, and "added 5574 (want 5574), removed 0".
      - My own checks with the brief's pathspec: the parent is `26243fb…` alone; `--name-status` gives 9 A and 2 M; `git diff --shortstat` gives "11 files changed, 5574 insertions(+)".

31. **Claim (L21–25):** the screen of `26243fb..d561d42`: six classes CLEAR, one gitleaks string (generic-api-key, `gpool.json` line 99, the sha256 of `keys.py`, `a7d5ee3a…3beb`) in the loaded-files map, the gl5 class "the class of `36da08b`'s eight", read and named to the PI, and accepted alone by the pre-push.
    - **Verdict:** CONFIRMED.
    - **Evidence:**
      - `<own>/screen-d561d42/screen.txt` classes: url_host, ipv4, email, port, pod_token and local_path, all CLEAR.
      - `gl.json` has length 1, with the rule, file and line above. The shell comparison printed "yes", and the abbreviation is right by `cut`.
      - Line 99 sits in `gpool.json`'s `package_files` map (hex masked).
      - `gl5.txt`: "('outside', 'generic-api-key', 'digest:file') x 1".
      - The transcript's gl5 output over `45c42c5..` (2026-11-28) reads "… 'digest:file') x 8".
      - The coordinating session's first message asking for push #36 names the hit and "the eight `keys.py` digests you saw at 36da08b".
      - On `prepush_out.txt`, see item 19.

32. **Claim (L26–27):** "Push #36: `26243fb..d561d42`, on the PI's "Push it" (PI date 2026-12-02)".
    - **Verdict:** CONFIRMED.
    - **Evidence:** same as item 19. `pi_word.txt` and the PI's record give "Push it".

### n-build's close line on the referent check's notes (`checked_close_nb_refcheck.md`)

33. **Claim:** sha256, lines and bytes as sent.
    - **Verdict:** CONFIRMED.
    - **Evidence:** `64b45e03…1e6c`, 46 lines and 4,489 bytes equal n-build's message (item 15). The copies are equal by `cmp`.

34. **Claim (L1–4):** the head: note 3 the seat's word, 649 tuples stand, notes 1, 2 and 5 recorded with anchors, note 4 information, the analyzer's file at G-ANL-s.
    - **Verdict:** CONFIRMED.
    - **Evidence:** the seat's raw §0 and §1 items 1–5, and line 24.

35. **Claim (L4–10):** the seat's raw is "placed untracked by the seat". "Its §1 answers the referent check this entry carries (…, sha256 `2fea7885…70a1`), and its §4 classes the check's departures."
    - **Verdict:** CONFIRMED.
    - **Evidence:**
      - The referent-check raw's sha256 at HEAD is `2fea78852e967b44c02dc0c3a6fd00b9d405ac313307c663a4473fef5caa70a1`, and `cut` gives `2fea7885…70a1`.
      - `git log --diff-filter=A` on it names `26243fb`, and `26243fb`'s entry links it.
      - The seat's raw §4 item 1 is "The referent check's (ref:175–182)".

36. **Claim (L10–13):** the routing's brackets for items 1, 2, 4, 5 and 6.
    - **Verdict:** CONFIRMED.
    - **Evidence:** each is found verbatim in `pi_block.txt` by `grep -F`.

37. **Claim (L14–20):** note 3: TAG-ONLY's "answered" and "concluded" variants and NEITHER's, and the three sub-cases verbatim.
    - **Verdict:** CONFIRMED.
    - **Evidence:** the sub-cases match the seat's raw lines 17–19 by `grep -F`. PROPOSAL-s v0.2 (`4a9ab6a7…305a`) line 115 has TAG-ONLY answered and concluded and NEITHER answered and concluded, and line 55 defines INC0.

38. **Claim (L21–24):** the "print rule" quote, "649 tuples stand", "six cases", and "Steps 4–5 did not wait on it, …".
    - **Verdict:** CONFIRMED.
    - **Evidence:** the seat's raw line 20 (bold dropped) and §0/§5 "649 tuples stand". The referent check's lines 21–24 support "ref:21–24".

39. **Claim (L25–29):** notes 1, 2 and 5 with the anchors, the note-2 quote, and note 4.
    - **Verdict:** CONFIRMED.
    - **Evidence:** the seat's raw §1 items 1, 2, 4 and 5. The referent check §3 notes 1–5 are at its lines 121–143.

40. **Claim (L30–32):** the analyzer's-file quote, and "The BUILD follows it."
    - **Verdict:** CONFIRMED.
    - **Evidence:** the quote is verbatim in the seat's raw line 24. n-build's window-6 report (2026-12-02) says "I'm following the seat", with `scripts/s_analyze.py` staying in scratch for step 6.

41. **Claim (L33–34):** the observation on n-build's close line "at `a3d9f73` (R:201–204 at `d561d42`)".
    - **Verdict:** CONFIRMED.
    - **Evidence:** R:201–204 at HEAD is the bullet "On n-build's close line at `a3d9f73`" (`git blame`: all four lines from `26243fb`). The quote is verbatim.

42. **Claim (L35–40):** departures: routing item 5 quoted, §4 item 1, two inert classes, two quotes.
    - **Verdict:** CONFIRMED.
    - **Evidence:** the quotes are verbatim in the PI's block and the seat's raw §4 item 1.

43. **Claim (L41–43):** Next: steps 5–7, each in a window, then the hold until the preprint's v1.
    - **Verdict:** CONFIRMED.
    - **Evidence:** routing item 4.

44. **Claim (L44–45):** "The commit that adds this line is the seat's raw's first commit, so `git log --diff-filter=A -- …` names it."
    - **Verdict:** CONFIRMED, as far as can be checked now.
    - **Evidence:** no commit in any ref adds the path yet.

### n-build's close line on the G-POOL entry (`checked_close_nb_gpool.md`)

45. **Claim:** sha256, lines and bytes as sent.
    - **Verdict:** CONFIRMED.
    - **Evidence:** `e2c71274…2f8d`, 29 lines and 2,840 bytes equal n-build's message (item 16).

46. **Claim (L1–8):** the head, "reads this entry's record in its §2 and classes its departures in its §4", and the brackets for items 3, 5 and 6.
    - **Verdict:** CONFIRMED.
    - **Evidence:** the seat's raw §2 and §4, and `pi_block.txt`.

47. **Claim (L9–11):** the record (§2.1): the quote, and that the two run raws, the launch-review raw, the values-check raw and the referent-check raw hash to the entries' sha256s.
    - **Verdict:** CONFIRMED.
    - **Evidence:** `git show HEAD:<f> | shasum` gives `1534d2d7…e596`, `2fcfb358…6a31`, `384e0034…e8bb`, `2085880f…3e3a` and `2fea7885…70a1`. Each matches the abbreviation in `d561d42`'s or `26243fb`'s entry. The quote is verbatim in line 28.

48. **Claim (L12–18):** the rebuild (§2.2): "numpy 2.2.6 against the run's 2.5.1", all 200 plans, P1–P7, the "Nothing differs." and "neither a finding" quotes, and the §3 quote.
    - **Verdict:** CONFIRMED.
    - **Evidence:** `gpool.json` line 140 is `"numpy": "2.5.1"`, and the run raw's environment line names numpy 2.5.1. `plans.jsonl` has 200 lines. The quotes are verbatim in the seat's raw lines 46 and 54.

49. **Claim (L19–23):** Code's twelve readings, with P5's rule quote, P6, the fidelity keys and "record, not cache".
    - **Verdict:** CONFIRMED.
    - **Evidence:** R:52 reads "P1–P10 in the script's docstring; the other two in the kit's notes", which makes twelve. The quotes are verbatim in §2.3.

50. **Claim (L24):** ""PASS stands" (§2.4): "Nothing is opened for the seat.""
    - **Verdict:** CONFIRMED.
    - **Evidence:** the seat's raw line 50.

51. **Claim (L25–27):** departures: review v1's three (a)–(c), v2 none, the values-check's five, Code's none, and "the seat finds none".
    - **Verdict:** CONFIRMED.
    - **Evidence:** the seat's raw §4 items 2–3.

### The routing raw (`checked_routing_raw.md`)

52. **Claim:** the four fenced blocks are byte for byte from the transcript.
    - **Verdict:** CONFIRMED.
    - **Evidence:** I extracted the fences by `sed -n` (12–28, 34, 42 and 48) and compared each by `cmp`: equal to `pi_block.txt`, `pi_words.txt`, `q_push.txt` and `a_push.txt`. Each of those equals its record:
      - `pi_block.txt`: lines 4–20 of the routing record.
      - `pi_words.txt`: its line 23.
      - `q_push.txt`: the last line of the coordinating session's message that first asked for push #36 (2026-12-01).
      - `a_push.txt`: the last text block of the PI's "Push it" record (2026-12-02).

53. **Claim (L3):** two messages of the PI plus the question; §1 under PI date 2026-12-02; one untracked file with its digest, bytes and lines; §2 "PI date 2026-12-02 and earlier than §1".
    - **Verdict:** CONFIRMED.
    - **Evidence:** the transcript order and the records above.

54. **Claim (L5):** "the record's 17 lines inside the markup (the markup's two lines, the two empty lines before it and the one empty line after it left out), its last line ended by the record's own newline before the markup's closing line". " Route as given" ends with the newline the extraction adds. "(later messages repeated it)". The answer comes "after the app's notes".
    - **Verdict:** CONFIRMED.
    - **Evidence:**
      - The record has 23 lines. `od -c` shows lines 1, 2 and 22 are empty.
      - Line 3 opens and line 21 closes the same tag (`grep -c` counts and a shell comparison of the tag names; no tag text printed). No other line holds an angle bracket.
      - The content's last character ends " Route as given", with no newline.
      - Seven later assistant messages on 2026-12-01 asked the question again in varied words.
      - The answer record's first text block is an app notice.

### The message (`checked_msg.txt`)

55. **Claim:** ASCII only, with the co-author line last.
    - **Verdict:** CONFIRMED.
    - **Evidence:** `LC_ALL=C grep -c '[^ -~]'` gives 0. The file has 3 lines, line 2 empty, and the last line is the co-author line.

56. **Claim:** the message's claims (the raw's path and `6fc62d98...625c`, the rulings, the routing raw's contents, the close lines' places and digests `64b45e03...1e6c` and `e2c71274...2f8d`, `d561d42` named in full, push #36 `26243fb..d561d42` on "Push it", the relay equal by `cmp`, nothing on a model, and "[yours]").
    - **Verdict:** CONFIRMED.
    - **Evidence:** as items 1–25, and the abbreviations by `cut`. The commit-time count is under item 59.

### The placement (`checked_RESULTS_draft.md`)

57. **Claim:** HEAD's RESULTS.md with four insertions: the entry after 23; n-build's G-POOL line, then the coordinating session's line, after 113; n-build's refcheck line after 225.
    - **Verdict:** CONFIRMED.
    - **Evidence:**
      - `git hash-object RESULTS.md` equals `git rev-parse HEAD:RESULTS.md`, so the working copy is HEAD's.
      - I rebuilt the file: `sed -n` 1–23, the entry, 24–113, then the two close lines, 114–225, the refcheck line, and 226 to the end. It is equal to the draft by `cmp`.
      - 44,539 + 85 + 29 + 27 + 46 = 44,726. R:22 is "## Log — Phase 2", R:23 is blank and R:24 heads `d561d42`'s entry.

58. **Claim:** widths, blank lines and endings.
    - **Verdict:** CONFIRMED.
    - **Evidence:**
      - `LC_ALL=en_US.UTF-8 /usr/bin/grep '.\{119,\}'` matches only link lines: entry L7 and close-line L3 (168 characters each).
      - The longest non-link line in the entry and in the coordinating session's close line is 118 characters.
      - The entry's only empty line is its last. None of the three close-line files has an empty line, and each ends "…\n".
      - There are no tabs and no trailing spaces in the five texts. There are no placeholders but `@VC@` and `@VCMSG@`.
      - My personal-data, marker and campaign-folder counts over the six texts are 0. The one address-shaped hit is the message's co-author line.

### Future statements

59. **Claim:** statements about the commit and later steps:
    - the re-hashes of the committed routing raw, report raw and RESULTS.md;
    - "Committed by path …" (entry L82);
    - "The commit-time count of the home-folder prefix over the staged diff is 0" (entry L83 and the message);
    - "Not pushed at commit" (entry L84);
    - "This commit goes to origin's main only on it, after its verify and the screen." (entry L75–76);
    - the close lines' "committed by path in the commit that adds this line" and "the next RESULTS entry names it in full".

    - **Verdict:** NOT CHECKABLE.
    - **Evidence:** these describe the commit and what follows it; no tool can check them now.

## Observations

1. **The relay understated the differences.** Its "What I checked" told n-build of two differences between the seat's §5 block and the PI's paste: item 1 and item 7. The entry states more: the head, items 3, 5 and 6, and the last line. The relay is not committed and the entry's account is the fuller one, so no change is asked. The relay also abbreviates the raw's digest as first 8 … last 7.

2. **n-build's width note is slightly off.** Its message says every line is within RESULTS.md's widths "except the two link lines". Across its two files there are three link lines over 118 characters:
   - refcheck L5 (168 characters);
   - refcheck L9 (119 characters);
   - G-POOL L4 (168 characters).

   The brief's width bar binds only the entry and the coordinating session's line.

3. **Where the commit window is recorded.** `d561d42`'s entry records the G-POOL run window (R:26, R:41) but not its commit window. The commit window is recorded by this commit's close line on that entry. So the entry's L66 "recorded by their stages' entries" holds only once the close line is placed.

4. **Windows 2, 3 and 6 are not summarized.**
   - Window 2 ended at a failing self-test (exit 1, a plan error on stderr).
   - Window 3 ended at exit 4 (one FAIL in 168).
   - Window 6 closed with m39 KILLED: 171 of 171, then "1 KILLED, 0 SURVIVED, 0 ERROR of 1".

   The entry's parenthetical states none of these. The BUILD entry is to record them.

5. **m39's withdrawal had two steps.** n-build withdrew its argument and asked the coordinating session to withdraw the equivalence declaration it had routed. The window-6 grant's summary reads "m39 withdrawn". The entry's "withdrew" covers both.

6. **Route (iii) rests on one session.** PI-1's route (iii) reads "if another session still holds checked copies"; only the pod session was asked. "Route (iii) is gone" is the coordinating session's reading, told to the PI with block v4 and to n-build on 2026-12-01. It rests on the November copies having come through the pod session.

7. **The seat's raw names the Q-F3 data folder.** It does so plainly once, in §3, while stating the folder was not opened. The coordinating session's screen of 2026-12-02 counted it ("folder 1"). The entry does not mention it. The routing commits the raw unchanged, and the seat's §4 item 1 cites `705fa7f` R:322 for the same class in a values-check report. That line sits in a departure list about a screen spelling the folder's name; I did not trace the ruling sentence itself.

## My own departures

- **Transcript reads:** 48 Bash calls touched `<transcript>`. Each filtered with `/usr/bin/grep -F` before `jq`. They printed:
  - record shapes and timestamps (clock times, in tool output only);
  - the PI's routing block and words, and the push question and answer;
  - the coordinating session's commands and results, and n-build's messages (three of 2026-12-02 and its G-POOL window request and notices, in full);
  - the pod session's turn report, line lists, counts and `cmp` results.

  Inside those records they also printed session ids, session names (one holding a marker word), the side-session notes folder's path, other sessions' scratch paths, and the memory folder's file paths as targets of the session's own calls. I touched none of these folders.
- **The markup:**
  - One `jq` tail of 20 characters printed 3 characters of the closing markup line: a letter, a quote and a bracket.
  - Two printed coordinating-session commands hold the markup's tag name as their own test strings.
  - One of my mask commands typed the tag name plainly in a `sed` pattern; it matched nothing. Later masks used a bracketed form.
- **One redirect to `/dev/null`** in a transcript command. No file was written.
- **`jq` over `<own>/screen-d561d42/gl.json`:** one call printed `length` and the finding's rule id, file, line and commit prefix, which goes beyond counts and comparisons. The secret was compared in the shell only. I also printed the 8…4 abbreviation of `keys.py`'s sha256, computed from the file, which is the abbreviation of that string. I printed two lines of `gl_run.txt` that carry a clock time and color codes.
- **Git forms outside item 1 or without item 3's pathspec**, each naming one file or commit:
  - `git check-ignore -v` on the seat's raw (1), which printed nothing;
  - `git hash-object RESULTS.md` (1);
  - `git show <rev>:<file>` (about 25 single-file reads: RESULTS.md at HEAD and `705fa7f`, `.gitignore` at two revisions, `keys.py`, and 10 committed files hashed in a loop, four of them under `data/s/pool/`, plus `gpool.json`'s line 99 masked);
  - `git log -1 --format=%P` (1);
  - `git log --diff-filter=A -- <one file>` (2, one with `--all`);
  - `git ls-files` on one file (2);
  - `git blame -L 201,204 --porcelain` on RESULTS.md (1), which printed commit ids only.

  With the pathspec: `git show --name-status` and `git diff --shortstat` over `d561d42` (the latter a line total). The porcelain status was scoped to `results/raw`.
- **Counts:** `wc -l` (many), `wc -c` (the seat's raw, the two copies, two record lines), `wc -m` (5 lines), and `grep -c` (many). None was over `data/*/ckpt` or `data/*/reports`.
- **Listings:** name-only `ls` of three `<own>` folders; `ls -d` over the PROPOSAL-s names; one `ls` probe of the routing raw's future path, which printed "absent".
- **Content reads:**
  - the Read tool: the brief and six checked texts;
  - `cat` and `sed` of `<own>` files: the extraction files, the relay files, `prep.sh`, `prepush.sh`, the push #36 and screen records, and block v4's §3–4;
  - from the repository: the seat's raw (masked), RESULTS.md ranges, the referent-check raw's ranges, PROPOSAL-s v0.2 lines 55 and 115, `gpool.json` key lines and lines 86–101 (hex masked), and the run raw's numpy lines.
- **Loops:** over 3–6 small files, 10 committed files, 3–6 timestamps, and about 56 quoted strings. Each was light.

No other interpreter ran, nothing reached the network, and no file or git write happened. Nothing under `data/*/ckpt`, `data/*/reports` or `data/m[f]3/`, and no Q-F3 raw, was listed or read. No marker word went into any argv.

## Tallies

- 59 items: 52 CONFIRMED, 6 IMPRECISE (items 6, 11, 12, 18, 22 and 27), 0 FAIL, 1 NOT CHECKABLE (item 59).
- 7 observations.
