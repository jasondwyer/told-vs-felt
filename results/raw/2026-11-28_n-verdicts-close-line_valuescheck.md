# n — the close line on the N-pod VERDICTS entry: the blind values-check, its dispositions and the replay (the n-analyzer session)

PI date 2026-11-28. One blind values-check ran over the close line's draft v1 (sha256 `447639a3dc1be6aa13df5c29a584ad324d0abf3aee0aa17ba8d8e0b99aef5566`, 37 lines). It checked the draft against raw (F), `results/raw/2026-11-28_n-verdicts-read_design-to-code_answers.md` (sha256 `2a36d629d839efe2c33618da8ddca5da15a1fd25cf355c6f149fe0ee665bc56d`); the coordinating session's relay of the PI's routing of 2026-11-28 (sections N, E and D, copied into the n-analyzer session's scratch); RESULTS.md at HEAD `b2052cd` (the VERDICTS entry and the two close lines of the form); and raw (D). Its report came back as text, since a subagent's file tool refuses report files. It is carried below verbatim, in a fence, extracted from the hand-back with `decode_json` (sha256 `a0e38992e9627c6dd7c993d565b9b6eeb3f2b208a259f43ad567add85288e093`, 126 lines); it holds no local path. The close line sent for placing is v2 (sha256 `877931138197d6378ed269679e4b8702d8ff1b46004e440e00365b53e2feb8c1`, 44 lines), with the observations applied as the dispositions give them, each replayed by tool.

## The values-check's report, verbatim

````text
## 1. The draft's sha256

`447639a3dc1be6aa13df5c29a584ad324d0abf3aee0aa17ba8d8e0b99aef5566`, from `shasum -a 256`. The draft has 37 lines and ends with a single newline.

## 2. Items

- **V1 [CONFIRMED] line 1.** PI date 2026-11-28, "the seat's VERDICTS read", "the thread's second sitting".
  - Raw (F) line 3: "Design seat, PI date 2026-11-28, the thread's second sitting".
  - Routing copy line 1 gives "PI date 2026-11-28", and line 7 gives "raw (F), the seat's VERDICTS read".
- **V2 [CONFIRMED] line 1.** The line is "the n-analyzer session's".
  - Raw (F) line 3 says "the n-analyzer session adds its close line". Its §6 "The close" and §7 item 5 say the same, and so does routing item 5.
- **V3 [CONFIRMED] line 2.** The tuple (REPLICATED, DETECTABLE, SPECIFIC, PASS, PASS), in that order, "stands as computed, and nothing moves".
  - Raw (F) §0's first bullet says "as the analyzer computed it" and "Nothing moves."
  - Routing item 1 says "accepted as computed … nothing moves". The order matches R:217–218.
- **V4 [CONFIRMED] line 3.** The link text and target are raw (F)'s exact path, and the file reads whole at that path.
- **V5 [CONFIRMED] line 4.** The sha256 `2a36d629d839efe2c33618da8ddca5da15a1fd25cf355c6f149fe0ee665bc56d` equals the one I computed and the one on line 2 of the routing copy.
- **V6 [CONFIRMED] lines 4–6.** "Committed by path in the commit that adds this line … the raw's first commit, so `git log --diff-filter=A -- <path>` names it."
  - At HEAD `b2052cd` the raw is untracked:
    - `git ls-files -- <path>` prints nothing;
    - `git status --porcelain -- <path>` prints `??`;
    - `git log --diff-filter=A --format=%h -- <path>` prints nothing.
  - So a commit that adds the raw is its first, and that log would name it. The future commit itself cannot be checked yet.
- **V7 [CONFIRMED] lines 6–7.** "A commit cannot name its own hash; the next RESULTS entry names it in full." These are the same words as n-build's close line (R:1144–1145).
- **V8 [CONFIRMED] lines 7–8.** The routing's PI date is 2026-11-28, and items 1–2 "[accept]", 3 "[inert]", 4 "[carry]", 5 "[route]" and 6 "[as written]" are all in section N (routing lines 1 and 7–13). Raw (F) §7 gives the same defaults.
- **V9 [CONFIRMED] lines 8–9.** "Route as given" is verbatim from routing line 24. It is in the routing copy only, not in raw (F), as expected.
- **V10 [CONFIRMED] lines 10–15.** The §0 quote, 544 characters after folding whitespace, is verbatim raw (F) line 7 (§0's first bullet), bold marks included. Routing item 1 is its routing.
- **V11 [CONFIRMED] lines 16–19.** The §1–§3 summary is faithful:
  - §1 is "The tuple against its bars, re-walked from the records".
  - §2 is "The campaign's record, recounted": 138 cells, 7,680 records, and the counters and the exposure "equal".
  - §3 is "The full read", in its own order 3.1–3.7: N1-V, the 24 directions with their table, N1-P, N2's three directions, N4's told and sham arms, the secondaries with the TAU/4 (sensitivity) row, and G-CAL-n's 240 turns re-read.
  - Routing item 1 names the 138 cells, the TAU/4 row and the 240 turns.
- **V12 [CONFIRMED] lines 20–21.** "Three dated notes accepted" matches raw (F) §0 bullet 4 and routing item 2. "**Permitted as used; inert.**" is verbatim raw (F) §4 item 2.
- **V13 [CONFIRMED] lines 21–23.** The four departures against the rules as written are inert, no strike (raw (F) §0 bullet 4 and §4 item 4; routing item 3).
  - Both quoted sentences are verbatim from §4 item 4, parts (1) and (2).
  - The `awk -v` and `/tmp` pointers match those parts and R:430–444.
- **V14 [CONFIRMED] lines 23–24.** "The rest of the entry's departures and the blind reviewer's and the values-checker's calls are inert" matches the last two sentences of raw (F) §4 item 4.
- **V15 [CONFIRMED] lines 24–25.** "Accepted as the entry states them" is verbatim raw (F) §4 item 5; "the review" comes from §0 bullet 4. The guard markers in content being inert is §4 item 6.
- **V16 [CONFIRMED] lines 26–28.** Seven disclosures for Appendix D.
  - "Flagged, not applied" is verbatim in raw (F) §5's heading and in routing item 4. "Carried with §3.2's table" is routing item 4.
  - The order and names match §5 items 1–7. Item 2's title, "Random directions move BK's apparatus", is turned into a gerund.
  - The "−ρ" uses the same U+2212 minus sign in both files.
- **V17 [CONFIRMED] line 28.** "Raw (D) §2 item 6's ceiling-tie sentence" is raw (F) §5 item 7's wording. Raw (D) §2 item 6 is the Appendix-D disclosure that at +1 (AUC 1.0, all 24 directions at 1.0) the bar is "not met at the ceiling".
- **V18 [CONFIRMED] line 29.** The line goes on the VERDICTS entry. "The secondary-DVs entry gets no line" is verbatim in raw (F) §6 and in routing item 5.
- **V19 [CONFIRMED] lines 30–31.** n §7's sentences go into the preprint by hand from the VERDICTS entry, values-checked by Code when the PI calls for them, and nothing else runs on n. This is faithful to routing item 6 (the same as raw (F) §7 item 6).
- **V20 [CONFIRMED] line 32.** "The seat's full read is this raw": the VERDICTS entry's What follows (R:548–549) names that read, and raw (F)'s title and line 3 say it is that read.
- **V21 [CONFIRMED] lines 32–35.** The §6 "What follows" quote (251 characters) is verbatim. "Raw (D) §2 item 5's ceiling clause" is right: raw (D) §2 item 5 is ledger (91), whose Fix puts the ceiling clause in N-lap's addendum ("N-lap is not locked; 2027-01-15").
- **V22 [CONFIRMED] lines 35–36.** Routing item 7 (CP18) keeps the checkpoint and the volume for PROPOSAL-s, and leaves the PI's word on n's campaign and G-TIME-n folders blank. Its bracket reads "[PI's word on the folders: ___; volume and checkpoint: keep]".
- **V23 [CONFIRMED] lines 36–37.** "The push is the PI's word" matches routing item 17 in section D: "b2052cd and this sitting's commits [yours]".
- **V24 [CONFIRMED] form.** The structure and sentences match n-build's close line (R:1139–1162):
  - the heading form, and the link with its sha256;
  - "is committed by path in the commit that adds this line";
  - the `git log` sentence, with the code span split over lines 5–6 as in the model;
  - the sentence about a commit naming its own hash, and the routing sentence;
  - the §-bullets in the form "§N, <what> (routing item N)";
  - the next-steps bullet, named after the VERDICTS entry's own "What follows".
  - Eight fixed strings matched in both by tool.
- **V25 [CONFIRMED] layout.** Indentation matches the VERDICTS entry's bullets (for example R:223–224 and R:243–244):
  - The top bullet is at 2 spaces, with continuation at 4.
  - Sub-bullets are at 4 spaces, with continuation at 6.
  - All lines are at most 117 characters, except line 3 (126, the link line).
  - There are no tabs and no trailing spaces. The `**` marks (10) and backticks (12) are balanced.
- **V26 [CONFIRMED] placement.**
  - R:549 is `    item 2). The push is the PI's word.`, R:550 is blank, and R:551 is the secondary-DVs heading.
  - RESULTS.md is tracked and clean: the HEAD blob equals the working blob (`a8ecb5a0…`).
  - The draft has no trailing blank line, so placed before R:550 it leaves one blank line before the next entry.
- **V27 [CONFIRMED] what raw (F) asks of this line.** Everything asked is present:
  - §0 bullet 4 asks for the VERDICTS entry's close line.
  - §6 "The close" asks for it on the VERDICTS entry, by path and sha256, with §0's words, and no line on the secondary DVs.
  - §7 item 5 asks that Code commit the raw by path, with the n-analyzer session's close line.
  - See O1 on what "§0's words" covers.

## 3. Observations

- **O1. What "§0's words" covers.** Raw (F) §6 asks for "§0's words". The draft quotes §0's first bullet only, under the label "§0, the short form"; §0 has four bullets, and the second, with all the figures, is not quoted. n-build's model does the same ("§2, the ruling" quoting only §2's ruling line), so this is a reading, not an error. For exactness, the label could be "§0's first bullet".
- **O2. A bolded fact in raw (F) is missing.** Raw (F) line 3 bolds that the 138 checkpoint cells (7,680 records) were "opened for the first time by the seat", with "L2 item 2's bar lifts at VERDICTS, m:318". The draft's §1–§3 bullet says only "from the records". Anyone tracking L2 item 2 would want this stated.
- **O3. The seat's own departures are not mentioned.** Raw (F) §6 lists the seat's own departures this sitting and classes them "Inert." itself. No item of the relayed routing takes them. They include:
  - two `python3 -I` scripts over the 138 cells, the outputs and `gcal_turns.jsonl`;
  - name-only `ls` of `data/n/`, `data/n/ckpt/` and `data/n/ckpt/time`;
  - an unpruned `find data/n -maxdepth 2 -iname '*cal*'`, a form L2 item 2 lists;
  - `wc -c` of the two outputs.

  The draft says nothing about them. The instruct model carried a line ("Its §6 records the seat's own departures, which the routing's item 9 classes inert"). If one is added here, it should say they are self-classed and not routed.
- **O4. The §4 bullet's routing tag is broader than the items it names.** The tag "(routing items 2–3)" also covers §4 items 5–6 (the launch files etc. accepted; guard markers in content inert). Neither routing item names those: raw (F) §7 item 2 cites §4 items 1–3, and item 3 cites §4 item 4.
- **O5. Note 2's qualifier and a forward commitment are dropped.**
  - Routing item 2 says the status form is permitted as "scoped, counted"; the draft does not carry that qualifier.
  - Raw (F) §4 item 2 adds that "the list's next version says so, and names `--ignored -uall` among the permitted flags when scoped". Raw (F)'s own §7 item 2 says "the list of record's next version names it", but the PI's relayed item 2 drops it. The draft carries neither.
- **O6. "Two form notes" is the draft's label, not raw (F)'s.** Raw (F) calls only part (2)'s sentence "the form note". Part (1)'s sentence approves the form the entry itself adopted "from there" (R:440–441). The draft's label is a fair reading.
- **O7. The preprint step is stated twice.** Lines 30–31 use routing item 6's words under the "§6" label, but raw (F) §6 itself says "values-checked by Code against the VERDICTS entry (n:152, 7.5)". The draft then quotes that §6 wording on lines 32–34. Consider marking line 30 "(routing item 6)" or dropping one of the two.
- **O8. Item 7's effect is not stated.** Routing item 7 says the folders are "removed on your word". The draft says only that the word is blank, not what it would do. The model wrote "wait for the PI's word, which routing item 7 leaves blank".
- **O9. Item 17's bracket and section are not named.** The draft does not name item 17's "[yours]" or its section D, though it is right in substance. The model named a non-N item in its routing sentence ("item 17 "[inert]" in its section C").
- **O10. Minor parts of raw (F) are not carried.**
  - §6's clocks: D_n met and the unit complete; D_p 2026-12-15; D2 2026-12-22.
  - §6's "What the seat did not do": the §3.2 table and §5's items are reports under rule 11.
  - §4 item 5's record-keeping note on the double-encoded `report.md`.

  The model also left its clocks out, so these are optional.
- **O11. The routing copy has a gap.** The relayed copy numbers items 1–10 and 17. Items 11–16, presumably raw (G)'s section, are absent, so I cannot check from it whether any of them bears on this line.
- **O12. A trivial heading difference.** The draft's heading says "the n-analyzer session's"; the model uses the bare "n-build's". Both read clearly.

## 4. Commands I ran

- **File-tool reads (no shell):**
  - the draft;
  - raw (F), whole;
  - the routing copy;
  - RESULTS.md lines 217–556, 1125–1184 and 14855–14914;
  - raw (D), whole.
- **Shell commands:**
  - `shasum -a 256` of the draft: printed `447639a3…5566`.
  - In the repo, over the one named raw (F) path:
    - `shasum -a 256` printed `2a36d629…c56d`;
    - `git rev-parse HEAD` printed `b2052cd2…`;
    - `git ls-files -- <path>` printed nothing;
    - `git log --diff-filter=A --format=%h -- <path>` printed nothing;
    - `git status --porcelain -- <path>`, scoped to that one file and not whole-tree, printed `?? <path>`.
  - `git rev-parse HEAD:RESULTS.md` and `git hash-object -- RESULTS.md`: both printed `a8ecb5a0…`.
  - Five `/usr/bin/grep -n -F` searches over RESULTS.md alone: printed lines 217, 551, 1139, 14868 and 549.
  - Perl run 1 (`perl -CSD -e`, over the draft, raw (F) and the routing copy; folds whitespace, pairs the straight double quotes, tests each by `index`): 28 quote marks, 14 passages. Thirteen are in raw (F) and 8 in the routing copy; every one is in at least one source, and "Route as given" is in the routing copy only.
  - Perl run 2 (`perl -CSD -ne` over the draft: width, indentation, trailing whitespace, tabs), plus `wc -l` and `tail -c 6 | od -c` of the draft: 37 lines, widths as in V25, the file ends `17).\n`.
  - Perl run 3 (`perl -CSD -ne`, counting `**` marks and backticks in the draft, plus a test of the character before ρ in the draft and raw (F)): 10 and 12. The ρ test's output was void: my own print's second regex match overwrote `$1`, so it printed each file name's first character.
  - Perl run 4 (`perl -CSD -ne`, the ρ test corrected, over the draft and raw (F)): U+2212 at draft line 28 and raw (F) line 120.
  - Perl run 5 (`perl -CSD -e`, eight fixed strings tested in the draft and RESULTS.md lines 1139–1147, whitespace folded): all 8 found in both.
- **What I did not do:** I wrote nothing and ran no Python. I put no guard marker in any argv. I read, listed and searched nothing under `data/`, did not list `results/raw`, and used no glob.

## 5. Totals

27 items: 27 CONFIRMED, 0 IMPRECISE, 0 FAIL, 0 NOT CHECKABLE. 12 observations.
````

## Dispositions (Code, 2026-11-28 PI date; every observation)

V1–V27 are CONFIRMED, so no item asks for an edit. The observations are applied in a v2 of the close line, as the
list gives each, and the replay at the end of this raw checks each one by tool.

- **O1 (what "§0's words" covers): applied.** The bullet's label is now "§0's first bullet, the short form".
- **O2 (the cells opened for the first time): applied.** The §1–§3 bullet now quotes raw (F)'s header, "opened for
  the first time by the seat", with "L2 item 2's bar lifting at VERDICTS, m:318".
- **O3 (the seat's own departures): applied, in the form the observation gives.** The line now says that raw (F) §6
  records the seat's own departures, which the seat classes inert, and that no item of the routing's section N takes
  them. Of the other relayed sections, E is the banked analyses and D the push.
- **O4 (the §4 bullet's routing tag): applied.** The bullet is split. §4 items 1–4 carry routing items 2–3, and §4
  items 5–6 are marked as named by no routing item.
- **O5 (note 2's qualifier and the list's next version): applied.** The line now has "scoped and counted", and it
  paraphrases the seat's reading of L2 item 1's "bare" and what the list's next version is to say. The paraphrase
  avoids nesting a quotation inside a quotation.
- **O6 ("two form notes"): applied.** The label is gone. Each sentence now stands with its subject: "On the guard
  marker in `awk -v`, …" and "on the stray file in `/tmp`, …".
- **O7 (the preprint step twice): applied.** The routing's wording now stands as its own bullet, "Routing item 6: …".
  §6's own wording stays in the What-follows bullet.
- **O8 (item 7's effect): applied:** "n's campaign and G-TIME-n folders are removed on the PI's word, which routing
  item 7 leaves blank".
- **O9 (item 17's bracket and section): applied.** The routing sentence now reads "and item 17 "[yours]" in its
  section D".
- **O10 (minor parts not carried): the clocks applied.** "Its clocks:" quotes §6's sentence. The rule-11 note and
  the record-keeping note stay out, which the observation calls optional.
- **O11 (the routing copy's gap): stands.** The coordinating session relayed the PI's sections N, E and D only. Its
  message said: "Sections N and E concern you; item 17 is the PI's". The line names nothing from the other sections.
- **O12 (the heading's name): stands.** "the n-analyzer session's" is how raw (F) §6 and routing item 5 name the line's
  author.

## The replay (`replay.sh`, over v2)

```text
PASS O1: present (1)
PASS O1b: absent
PASS O2: present (1)
PASS O2b: present (1)
PASS O3: present (1)
PASS O4: present (1)
PASS O4b: present (1)
PASS O5: present (1)
PASS O5b: present (1)
PASS O6: absent
PASS O7: present (1)
PASS O8: present (1)
PASS O9: present (1)
PASS O10: present (1)
replay: 14 of 14
```

## The quote and layout check (`check_close.pl`, over v2)

Each quoted passage of v2, with whitespace folded, is found in raw (F) (F), in the relayed routing (R), or in both. The last line gives the layout.

```text
Q01 [FR] [accept]
Q02 [FR] [inert]
Q03 [FR] [carry]
Q04 [FR] [route]
Q05 [FR] [as written]
Q06 [-R] [yours]
Q07 [-R] Route as given
Q08 [F-] **The tuple stands as the analyzer computed it: (REPLICATED, DETECTABL…
Q09 [F-] opened for the first time by the seat
Q10 [F-] **Permitted as used; inert.**
Q11 [F-] bare
Q12 [F-] the bracketed-lowercase form from there is right
Q13 [F-] the form note: scratch stays in the scratch
Q14 [F-] accepted as the entry states them
Q15 [FR] flagged, not applied
Q16 [FR] the secondary-DVs entry gets no line
Q17 [F-] the sentences enter the preprint by hand, values-checked by Code again…
Q18 [F-] D_n met and the unit complete; D_p 2026-12-15; D2 2026-12-22
quotes 18, not found 0; lines 44; ends with one newline: yes; longest non-link line 117 chars (line 2); U+2212 in the line 1; '−ρ pole' in raw (F) 1
```
