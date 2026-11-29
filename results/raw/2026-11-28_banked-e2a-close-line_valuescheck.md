# banked — the close line on the e2a banked entry: the blind values-check, its dispositions and the replay (the n-analyzer session)

PI date 2026-11-28. One blind values-check ran over the close line's draft v1 (sha256 `4f1893b8eebc448a40a2e6b193ff32b037a16e96b55cb812ef75db12f6edc6ec`, 49 lines). It checked the draft against raw (I), `results/raw/2026-11-28_banked-analyses-read_design-to-code_answers.md` (sha256 `83f831fd39ccc0bd84184f9c5daeb0af704fc9585e27735822b4fcaa0bcb26b4`); the coordinating session's relay of the PI's routing of 2026-11-28 (the block's head and its sections E and D, the PI's words and three passages of the relay, copied into the n-analyzer session's scratch; sha256 `6cf49aa1935e2d7d603e417d005de23ad60637a6d0b1d376bd754f6016799241`, 18 lines); RESULTS.md at HEAD `36da08b` (the e2a entry, the three other banked entries, the coordinating session's entry at `45c42c5`, and two close lines of the form); raw (H); and raw (G). Its report came back as text, since a subagent's file tool refuses report files. It is carried below verbatim, in a fence, extracted from the hand-back with `decode_json` (sha256 `7389b624a2b9dc13ba7d8d4b10180118a031647193d7c8b0842cc88747acf473`, 182 lines); it holds no local path. The close line sent for placing is v2 (sha256 `d231ec1541138753c6ceaf31563e999b63cd181de380ba9f9c7909e3a45706bf`, 59 lines), with the findings applied as the dispositions give them, each replayed by tool.

## The values-check's report, verbatim

````text
## 1. The draft's sha256 (computed with shasum -a 256)

`4f1893b8eebc448a40a2e6b193ff32b037a16e96b55cb812ef75db12f6edc6ec`, for K/n10/closeI/close_line_v1.md (49 lines).

## 2. Items

V1 [CONFIRMED] L1: the heading's frame, "PI date 2026-11-28, the seat's read of the four banked entries, the thread's fourth sitting", and "the n-analyzer session's". Raw (I) line 3 has "Design seat, PI date 2026-11-28, the thread's fourth sitting. It reads the four banked entries at `36da08b`". The routing copy's E header has "raw (I), the seat's read of the four entries at 36da08b". Raw (I) §5 and routing item 5 give the e2a close line to the n-analyzer session.

V2 [CONFIRMED] L2–3: the three readings, "as read". Readings 1 and 2 are verbatim in raw (I)'s title (line 1). Reading 3 is §0 bullet 2's bold "the paper's (4) stands as written" (line 8). Routing item 1 has readings 2 and 3 verbatim, with the bracket "[as read]".

V3 [CONFIRMED] L3–5: raw (I)'s link, path and sha256. I computed `83f831fd39ccc0bd84184f9c5daeb0af704fc9585e27735822b4fcaa0bcb26b4`. It equals both the draft's value and the routing copy's head line (I). The link target is the file's path, and the link text is its basename, as in the models.

V4 [CONFIRMED] L5–7: the commit that adds this line is the raw's first commit, so `git log --diff-filter=A` names it.
- `git rev-parse --verify --quiet HEAD:<raw (I)>` printed nothing.
- In the index: 0.
- No commit in HEAD's history touches the name: 0. The positive control works: raw (H)'s name gives 1, and 1 again with `--diff-filter=A`.
- The relay says "in my commit with raw (I)".

V5 [CONFIRMED] L3–8: the fixed sentences, from "The seat's raw," to "names it in full.". After the raw's name and sha256 are replaced with placeholders, they are identical by tool to both models (R:1127–1135 and R:1798–1806).

V6 [CONFIRMED] L8–10: the routing sentence.
- PI date 2026-11-28 (routing copy line 1).
- E items 1 "[as read]", 2 "[inert]", 3 "[record]", 4 "[carry]" and 5 "[route]" (lines 7–11).
- D item 8 "[push]" (line 14).
- "PI: Route as given" (line 16).
- The clause "the block's last line is the PI's own words" differs from the models' "the PI's words below the block are". It follows the routing copy's own line 16, so it is right for this block.

V7 [CONFIRMED] L11: §0 is "The short form" (raw (I) line 5). Routing item 1 has "what they license as raw (I) §0 states it".

V8 [CONFIRMED] L12–15: the e2a, screen and e2b quotes are verbatim in §0 bullet 1 (raw (I) line 7). This covers "**Flat.**", the screen's bold sentence, "the one unit with a paired shadow" and e2b's bold sentence, including "7×".

V9 [CONFIRMED] L16–18: Analysis 1's licensing quote is verbatim, from "**the paper's (4)…" to "…N-pod's.", in §0 bullet 2 (line 8). The cite "(raw (H) §1 item 4, second branch)" is raw (I)'s own. Raw (H) line 16: §1 item 4's second "If" sentence is the flat branch, "(4) stands as written and s's power basis is N-pod's".

V10 [CONFIRMED] L18–20: the two lessons are verbatim (line 8). "for the ledger" is a fair paraphrase of "enter the ledger".

V11 [CONFIRMED] L21–22: Analysis 2's quote is verbatim in §0 bullet 3 (line 9).

V12 [IMPRECISE] L22–24: "What it licenses (raw (H) §2 item 4, second branch): "**PROPOSAL-s carries…** …magnitude.""
- What is right: the cite is correct (raw (I) line 9; raw (H) line 25's second branch, "If they do not (|r| small; R² near 0)…"), and the quoted words are verbatim.
- What is inexact: the quote is only the second clause. Raw (I)'s licensing sentence opens with "the readout has a generic, direction-specific channel of about a quarter to a half of valence's magnitude, through a route the cosines do not name;". The draft presents the second clause as the whole of what it licenses, under a bullet that says "its readings, verbatim".
- Correction: quote it whole: "the readout has a generic, direction-specific channel of about a quarter to a half of valence's magnitude, through a route the cosines do not name; **PROPOSAL-s carries a random-direction floor in its operant cell**, as N1-R did in BK's, and the specificity sentence in the paper stays a sentence about magnitude."

V13 [CONFIRMED] L25–26: "This entry's **What raw (H) §1 item 4 says the result would license**, the seat's to read: the seat reads the second branch, the flat one, as §0's second bullet gives it."
- The bullet's name is exact (R:124).
- Its quote equals raw (H) §1 item 4's first two sentences (raw (H) line 16). The second is "If the differences are flat (intervals spanning 0 with means near 0)…".
- §0 bullet 2 (raw (I) line 8) reads exactly that branch.
- e2a's intervals both span 0 (R:109).

V14 [CONFIRMED] L26–28: §1 item 1 reads e2a. The quote is verbatim (raw (I) line 14, after "**Read:**"). ±0.43 matches R:109's half-width of 0.4273.

V15 [CONFIRMED] L28–29: "The binding is the check raw (H) §1 item 3 asked for".
- Those words are raw (I) §3 item 1's (line 25).
- R:91 has "The binding (raw (H) §1 item 3)", and raw (H) line 15 has the pick-from-margin check.
- The quote is verbatim (raw (I) line 14).
- The figures equal R:91–92, and the counters' reads sum to the total: 606 + 222 + 138 + 132 = 1,098.

V16 [CONFIRMED] L29–30: §1 items 2–4 and §2 are the screen (item 2), e2b (item 3), the method lesson (item 4) and the random cosines (§2): the other three entries plus the lesson.

V17 [CONFIRMED] L31–33: §3 items 1–2 under routing item 2.
- "**accepted** as built", "**Inert, no strike.**" and "as listed: inert" are verbatim (lines 25–26).
- "the cosines' RC1–RC3" is the raw's own wording.
- Routing item 2 has "the pathspec forms to the list of record v3".

V18 [CONFIRMED] L33–36: the coordinating session's observation.
- The relay (routing copy line 18) says it: "I pass one observation to the seat… raw (I) §0 (…) and §3 item 2 (…) read the other way from §3 item 3 and the block's item 3".
- "§0's fourth bullet" is exact: §0 has four bullets (lines 7–10), and the phrase is on line 10.
- All four quotes are verbatim: lines 10, 26 and 27, and routing item 3 (also raw (I) line 50).

V19 [CONFIRMED] L37: §3 items 3–5 belong to the coordinating session's close line on `45c42c5`'s entry, per §5 bullet 2 (line 41) and routing item 5.

V20 [CONFIRMED] L38–39: "observation 1, this session's finding passed at `45c42c5`, adopted for L2 v3".
- R:525 has "the n-analyzer session's (names only, tested on this git)".
- R:169–171 records the finding sent to the coordinating session (call 3981).
- R:524 is the list of observations passed to the seat.
- Raw (I) line 27 has "Adopted for L2 v3".
- Routing item 3 covers §3 items 3 and 4.

V21 [CONFIRMED] L39–40: "on observation 2, the seat's dated note on raw (G) §3 item 2 (b), "five carried or extended and one new, six in all"".
- Raw (I) §3 item 4 (line 28) calls it "a dated note on the seat's dated note".
- Routing item 3 has "a dated note on raw (G) §3 item 2 (b)".
- The quote is verbatim in both.
- Raw (G) line 34: its list gives items 1, 2, 3, 5 and 6 carried or extended and item 4 new, but sums them as "six carried or extended, one new". So the note's correction is right.

V22 [CONFIRMED] L40: "Item 5, CP18, "stands"". This is §3 item 5 (line 29), and "stands" is verbatim. That item's own label is "Item 7, CP18", which is the `45c42c5` entry's numbering (R:532).

V23 [NOT CHECKABLE] L40: "no routing item names it".
- Why: the routing copy holds only the head and sections E (items 1–5) and D (item 8), and none of those names CP18. Section S (item 6 in raw (I)'s own block) is known only from the relay, and whatever item 7 is (the copy's numbering jumps from 5 to 8) is not in the copy at all.
- Both earlier routings put CP18 at item 7 (R:532 "Item 7 (CP18)"; R:1167–1168 "Routing item 7 (CP18)").
- Fix: check the claim against the whole block, or narrow it to "no item of sections E and D names it", which the copy does settle.

V24 [CONFIRMED] L41–44: §4 under routing item 4. "flagged, not applied" is verbatim (§4's heading, line 31). The four lines are faithful paraphrases of lines 33–36. Routing item 4 has "carried, flagged, not applied".

V25 [CONFIRMED] L45–46: "the first of the four" is verbatim (line 41). §5 and routing item 5 name close lines on the e2a entry and on `45c42c5`'s entry only, so no line is named for the other three entries. Raw (I) §5 asks this line to name "this raw by path and sha256 and §0's readings", and the draft does all three.

V26 [CONFIRMED] L46–47: both PROPOSAL-s quotes are verbatim (line 40). The file is at the root, untracked (not at HEAD), with sha256 `526946efbe8716c483fb8de2e508441a039d759c790e3afca6ce7c21e9fbd110`, equal to the routing head's (S). The relay sends section S to n-build.

V27 [CONFIRMED] L47–48: the clocks are verbatim (line 41).

V28 [CONFIRMED] L48–49: the push quote is verbatim in routing D item 8 (copy line 14).

V29 [CONFIRMED] Layout.
- Indentation: the sub-bullet sits at 2 spaces with continuations at 4. Nested bullets sit at 4 (continuations at 6) and 6 (continuations at 8), exactly as in the models (R:1127–1170, R:1798–1821).
- Line length: no line exceeds 118 bytes, so none exceeds 118 characters, except the link line (L4: 136, all ASCII). The longest other line is L31 at 118 bytes.
- 49 lines, ending in ".\n": a single final newline.
- No blank or whitespace-only lines, tabs, carriage returns or trailing spaces.
- Placement: R:224, the e2a entry's last line, is an 8-space continuation, and R:225 is blank, so the line fits between them.

V30 [CONFIRMED] Content screens, each 0:
- guard markers (bracketed pattern, -i; positive control: 1470 lines in RESULTS.md);
- the campaign folder's name (`m[f]3`, -i; positive control: 2 in raw (G));
- email-shaped strings (no "@" at all);
- the home-folder prefix, its dashed scratch form and the scratch roots;
- curly quotes.

## 3. Observations

O1. The random-cosines entry declares four of Code's readings: RC1 (R:361), RC2 (R:416–417), RC3 (R:430) and RC4 (R:404, "Spearman on average ranks"). Raw (I) §3 item 1 and routing item 2 accept only RC1–RC3, and "RC4" appears in neither (0 and 0). The draft follows them faithfully, but RC4's status is open. A clause noting it, or a note to the seat, would close the gap.

O2. The relay attaches the coordinating session's observation to routing item 3 ("On item 3"). The draft carries it in the routing-item-2 bullet. That is fine in substance, since it bears on both items, but placing it with item 3 would match the relay.

O3. The draft names observation 1's author but not observation 2's, which is the dpo VERDICTS session's (R:529).
- "the seat's dated note on raw (G) §3 item 2 (b)" could be read as the note at raw (G) §3 item 2 (b), which is itself the seat's dated note on raw (C). Raw (I)'s own phrase, "a dated note on the seat's dated note", would remove the ambiguity.
- Raw (I)'s scope words for the note are not carried: "raw (G) stands as committed; raw (C) §5 does not change".

O4. "Item 5, CP18": raw (I) labels this item "Item 7, CP18". Writing "§3 item 5 (CP18)" would stop a reader from taking it for a misprint.

O5. The words "the check raw (H) §1 item 3 asked for" (L28) come from §3 item 1, not §1 item 1. A cite "(§3 item 1)" would place them.

O6. The routing sentence's departure from the models' fixed clause (V6) is warranted by the routing copy. It is noted here so that no reviewer "corrects" it back to the models' form.

O7. Neither raw (I)'s §0 nor the PI's item 1 names the half-gap/common-mode secondary for PROPOSAL-s. Raw (I) §2 (line 21) and its own block item 1 (line 48) do, and the draft never mentions it, so a reader following "as §0 gives them" will not meet it. One clause would cover it.

O8. This is about the source, not the draft. Raw (I) §0 bullet 2 cites the ledger lessons as "(§3)", but its §3 holds dispositions. The lessons appear in §1 item 4 and §4 item 4, and §5 mentions "ledger (92) and (93)" in PROPOSAL-s §0.3, which I did not check. The draft is right to omit "(§3)".

## 4. Commands I ran

Read tool (not shell): the draft, raw (I), the routing copy, raw (H), raw (G), and RESULTS.md lines 1–568, 1118–1177 and 1790–1849.

Shell commands:
1. `shasum -a 256` of the draft. Printed `4f1893b8…edc6ec` (full value in §1).
2. One call:
   - `shasum -a 256` of raw (I): `83f831fd…26b4`.
   - `git rev-parse HEAD`: `36da08bd5f961c35f45eead6f3053f5d09a8c52c`.
   - `git rev-parse --verify --quiet HEAD:<raw (I)>`: nothing.
   - `git ls-files -- . <the three exclusions>`, filtered by `/usr/bin/grep -c -F <name>`: 0.
   - `git log --format=%h --name-only HEAD -- . <the three exclusions>`, filtered by `/usr/bin/grep -c -F`: 0.
   - Exit status 1 came from grep's zero count.
3. One call:
   - `git rev-parse HEAD:RESULTS.md` against `git hash-object -- RESULTS.md`, operands asserted non-empty: EQUAL.
   - Positive control, the same log filter for raw (H)'s name: 1; with `--diff-filter=A`: 1.
4. `awk`, whitespace-folded, extracting the draft's double-quoted passages and testing each with `index()` against raw (I) and the routing copy. Printed 32 passages with flags; all 32 were found.
5. `/usr/bin/grep -n -o -F` with 24 phrases over raw (I). Printed line numbers and the matched phrases only.
6. One call over the draft:
   - `awk`: indentation, first two characters and byte length per line.
   - `wc -l`: 49.
   - `tail -c 2 | od -An -c`: ". \n".
   - `/usr/bin/grep -c` for whitespace-only lines, tabs, carriage returns and trailing spaces: 0 each.
7. One call over the draft, the screens as `/usr/bin/grep -c`: guard markers, folder name, email-shaped strings, "@", the home-folder prefix, its dashed form, scratch roots and curly quotes. All 0.
8. One call:
   - Positive controls: the marker pattern over RESULTS.md gave 1470, and the folder pattern over raw (G) gave 2.
   - `awk` indentation over R:1127–1170, R:1798–1821 and R:222–226: layout as in V29, with R:225 empty.
9. One call:
   - `awk | tr | sed` normalizing the two models and the draft's L1–10, operands asserted non-empty: the draft equals both models. It printed the normalized fixed text.
   - `awk` for RC labels over R:342–438: RC1 at 361, RC4 at 404, RC2 at 416 and 417, RC3 at 430.
   - `/usr/bin/grep -c -F RC4` over raw (I) and the routing copy: 0 and 0.
10. One call, with a `cd` into the repository:
   - `test -e` for PROPOSAL-s v0.0: present.
   - Its `shasum -a 256`: `526946ef…d110`.
   - `git rev-parse --verify --quiet HEAD:<it>`: nothing.
   - `git rev-parse --verify --quiet` of `45c42c5^{commit}` and `36da08b^{commit}`: the full ids.
   - `git merge-base --is-ancestor 45c42c5 HEAD`: yes.

My departures, all read-only:
- I read RESULTS.md beyond the named ranges, as adjacent context: lines 1–23, 563–568, 1118–1126, 1171–1177, 1790–1797 and 1822–1849.
- I ran one `cd` inside a command.
- I took a digest of PROPOSAL-s v0.0, which is not a named source; I read none of its content.
- The Read tool's output showed guard-marker words, and raw (G)'s output showed the campaign folder's plain name. Neither reached any argv, and neither is repeated here.

Nothing was written. No interpreter ran, nothing under `data/`, `data/m[f]3` or `results/raw` was listed, and no transcript was read.

## 5. Totals

30 items: 28 CONFIRMED, 1 IMPRECISE (V12), 0 FAIL, 1 NOT CHECKABLE (V23). 8 observations.
````

## Dispositions (Code, 2026-11-28 PI date; every finding)

V1–V11, V13–V22 and V24–V30 are CONFIRMED and ask for no edit. The IMPRECISE item, the NOT CHECKABLE item and the
observations are disposed of below; each applied one is in v2 of the close line, and the replay after this list
checks each by tool.

- **V12 (the licensing quote cut to its second clause): applied.** The quote is now raw (I) §0's licensing
  sentence whole, from "the readout has a generic, direction-specific channel" to "a sentence about magnitude".
- **V23 ("no routing item names it"): applied, narrowed.** It now reads "no item of the routing's sections E and D
  names it": the relay carried the block's head and its sections E and D only, which the routing copy settles.
- **O1 (RC4): applied.** The §3 items 1–2 bullet now says that the random-cosines entry also declares RC4 (Spearman
  on average ranks), which neither raw (I) nor the routing names. This session's note on it goes to the
  coordinating session with the close line, for the seat; Code does not class it.
- **O2 (where the coordinating session's observation sits): applied.** It moved from the routing-item-2 bullet to
  observation 1's sub-bullet, under routing item 3, where the relay sets it.
- **O3 (observation 2's author, the note's referent and its scope): applied.** The sub-bullet names the dpo VERDICTS
  session (R:529 at `36da08b`), quotes raw (I) §3 item 4's "a dated note on the seat's dated note", and carries its
  scope words, "raw (G) stands as committed; raw (C) §5 does not change".
- **O4 ("Item 5, CP18"): applied.** It now reads "§3 item 5, headed "Item 7, CP18" (the earlier routing's item 7,
  as `45c42c5`'s entry records it)".
- **O5 (the source of "the check raw (H) §1 item 3 asked for"): applied.** The sentence now gives those words to §3
  item 1, and the binding's figures to §1 item 1.
- **O6 (the routing sentence's clause): stands.** "the block's last line is the PI's own words" follows the routing
  copy, as V6 finds.
- **O7 (the half-gap/common-mode secondary): applied.** The line now quotes raw (I) §2's "the common-mode/half-gap
  decomposition of §1 item 3 as a pre-registered secondary" and notes that §0 does not name it.
- **O8 (raw (I) §0's "(§3)" for the ledger lessons): stands; a note on the source, not on the draft.** The close
  line carries no "(§3)". The note goes to the coordinating session with this session's other notes on raw (I), for
  the seat.

## The replay (`replay.sh`, over v2)

```text
PASS V12: present (1)
PASS V23: present (1)
PASS V23b: absent
PASS O1: present (1)
PASS O2: present (1)
PASS O2b: absent
PASS O3: present (1)
PASS O3b: present (1)
PASS O3c: absent
PASS O4: present (1)
PASS O4b: absent
PASS O5: present (1)
PASS O5b: absent
PASS O6: present (1)
PASS O7: present (1)
PASS O7b: present (1)
PASS O8: absent
replay: 17 of 17
```

## The quote, layout and screen check (`check_close_I.pl`, over v2)

Each quoted passage of v2, with whitespace folded, is found in raw (I) (I), in the relayed routing (R), or in both. The last lines give the layout, the non-ASCII characters by code point, and the content screens (each a count).

```text
Q01 [IR] [as read]
Q02 [IR] [inert]
Q03 [IR] [record]
Q04 [IR] [carry]
Q05 [IR] [route]
Q06 [-R] [push]
Q07 [-R] PI: Route as given
Q08 [I-] **Flat.**
Q09 [I-] **The archive cannot show the operant format registering a textual rei…
Q10 [I-] the one unit with a paired shadow
Q11 [I-] **No signed effect of the state at the present-tense read, at a resolu…
Q12 [I-] **the paper's (4) stands as written** — in our operant and present-ten…
Q13 [I-] the pairing, not the margin, is what buys sensitivity (e2b's paired SD…
Q14 [I-] **The random directions' effects — slopes to 0.40, means to 0.47 nats …
Q15 [I-] the readout has a generic, direction-specific channel of about a quart…
Q16 [I-] no positive shift; the point estimates lean the other way; the first-p…
Q17 [I-] the check raw (H) §1 item 3 asked for
Q18 [I-] the pick-from-margin binding reproduces every pick of record (1,098 re…
Q19 [I-] the common-mode/half-gap decomposition of §1 item 3 as a pre-registere…
Q20 [I-] **accepted** as built
Q21 [I-] **Inert, no strike.**
Q22 [I-] as listed: inert
Q23 [IR] the bracketed exclusion is used only beside `-- .`
Q24 [IR] the bracketed name in pathspecs beside `-- .` only
Q25 [I-] is for patterns, never for pathspecs
Q26 [IR] plain in pathspecs
Q27 [I-] a dated note on the seat's dated note
Q28 [IR] five carried or extended and one new, six in all
Q29 [I-] raw (G) stands as committed; raw (C) §5 does not change
Q30 [I-] Item 7, CP18
Q31 [IR] stands
Q32 [IR] flagged, not applied
Q33 [IR] the first of the four
Q34 [I-] is placed at root with this raw
Q35 [I-] awaits the PI's routing and Code's pre-read
Q36 [I-] D_p 2026-12-15; D2 2026-12-22; N-lap 2027-01-15; D_s the PI's at routi…
Q37 [-R] 36da08b and this sitting's commits [push]
quote marks 74 (even: yes); quotes 37, not found 0
lines 59; ends with one newline: yes; blank lines 0; trailing spaces 0; control bytes 0
longest non-link line 115 chars (line 5)
non-ASCII: U+00A7 25, U+00B1 1, U+00D7 1, U+2013 5, U+2014 4
screens: guard markers 0; the campaign folder's name 0; email-shaped 0; home prefix 0
```
