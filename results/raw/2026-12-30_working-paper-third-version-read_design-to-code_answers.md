# The working paper, third version — the seat's read: every item done and nothing else moved (the seat's own comparison); the registered words and the sources bear the new sentences out; two more items from the author's own list, for a fourth version (design → code)

*Design seat of record, PI date 2026-12-30, at HEAD `a898db6` (= origin's main). On the PI's word in the seat's
thread, "New version is in same folder", and under the read-only access he gave to that folder. The four new files
there, each dated 2026-12-30, beside the second version's four:*

- *the PDF `ffe3d06eea4060b4e3feff84ebee47d619084b5728ad2bb337a38459fd25634e` (372,354 bytes, 19 pages);*
- *the .tex `0a7c9f6e2d80274b98360a72e14d81cd6a842d1fb9aab29d69456198095577ea` (85,520 bytes, 693 lines);*
- *the author's change list `041e0c70…882c` (31,076 bytes, 328 lines), read whole;*
- *the source archive `a18a8e29…a57d` (467,648 bytes), whose .tex is the same bytes.*

*In the folder the new files' names carry " 2" (the .tex after its extension). The sha256s are the change list's.
Read by tool on the PI's computer: both .tex files, compared; the new PDF's text, page by page; the two archives'
members, by sha256, and `make_figs.py`, compared. The PDF was copied once to the seat's workspace to look at page 9,
and the copy removed. The sources: Berg and Kaiser's version 3 and Williams's version 1, whole, through the alphaXiv
reader; the Springer book by a search. From origin: PROPOSAL-m v1.11, PROPOSAL-s v0.2, and `RESULTS.md` at `01c8b14`.
Nothing blind was listed, opened, hashed or named. Placed untracked; Code commits by path on the PI's routing.*

## §0 The short form

1. **The third version does what the message and its three amendments asked, in every item, and changes nothing
   else** (§1, the seat's own comparison).
2. **The new sentences hold against the registered words and against the two sources** (§2, §3).
3. **Two more items, both from the author's own "seen and left"** (§4): the ethics statement's second sentence
   (N1), and "bound to its cue" given as a result in the abstract, contribution 2 and Section 5.2's heading (N2).
   One more revision, a small one.
4. **The rest of the author's "seen and left" stands** (§5).
5. **Code's check of the changed passages waits for the fourth version** and runs once, on it against the second.

## §1 The comparison

- **The two .tex files:** 37 lines differ, in 36 runs, each a one-for-one replacement. Every one lies in a sentence
  that an item names: lines 47 (R9), 85 (R2, R3), 89 (R6), 106 (E1), 120 (C6), 132 (L5), 134 (E5), 138 (C9), 140
  (R1), 144 (C10, C11, C12), 153 (L2, C3), 155 (C4), 160 (C12), 162 (L1), 170 (C13), 190 (C5), 195 (R7), 232 (R4),
  241 (C1), 259 (G1), 263 (C14), 265 (C15), 270 (G2), 275 (G3), 282 (R2), 306 (C4, R4), 312 (E2), 316 (R10), 334
  (R5), 530 (C16), 551 (L3), 571 (R8, C17), 573 (L4), 603 (C6), 637 (C2), 689 (C7), 690 (E4). Four are inside a
  table or figure environment (106, 120, 170, 637), as the change list says. No other line differs.
- **The new PDF's text:** 46 of the new sentences were looked for, by a phrase of each, on the pages the change
  list gives. All 46 are there; two run across a page break (C4 on pages 6 to 7, L5 on 4 to 5). Of 18 old phrases,
  17 are gone. The 18th, "+0.050", stands once, in another row of Table 7 (random 19), as it did before.
- **The figure.** `make_figs.py` differs in three lines: the axis's left limit and the two headings' places. The
  two files of Figure 2 are new bytes; the other four figure files and the style file are the second version's.
  The seat looked at page 9: the DPO sham's interval is drawn whole.

## §2 The new sentences against the registered words

- **C10** against PROPOSAL-m v1.11, line 318: the rule's two parties and its four exceptions are rendered one for
  one. The line has "f1 printed picks", and the older log's line 131 the 12 smoke transcripts.
- **C17** against lines 340 and 345: the withholding "iff the screen's A3 ∈ {POSITIVE, REVERSE}", until f2's
  VERDICTS or its NOT-RUN; the re-review on POSITIVE, "or, after a REVERSE screen, any f2 result toward clean".
- **C15, C16, L3** against PROPOSAL-s v0.2, lines 48, 54 and 55: "one at round 6, seven at round 12", and eight
  at the read after round 12; "In C, Cs, D and Ds there is no steering and no shadow"; INC+, INC− and INC0 as
  written, the last with "excludes 0 with |mean C_AB| ≤ Λ_AB".
- **C11's names:** B2-r is the injection-detection replication and B3 the lineage screen (their entries' heads in
  `RESULTS.md`), and the state-present cell's test is in the message of `a2f074d`, which the seat has read.
- **L1** against `RESULTS.md`:43263–43278 and :43366–43371: the three gates and their four figures, as written.
- **The other new figures** are the ones the seat recounted for the values-check's read (`d5a4f251…78e3`, §2).

## §3 The sources

- **Berg and Kaiser, version 3** (the reader's text, 119,490 characters, dated 24 November 2026).
  - R2: "represented as a property of the zone" is in Section 1. Section 4.3 closes with the comparison with
    conditioned place preference, after the third-person transcripts and the predictions about a person who
    visited neither zone.
  - R1: Figure 3's caption has 24 random directions in panel D, and in Section 4.2 the valence direction
    "exceeds the strongest" of them.
  - R4: "1.09" stands twice, both times as an interval's bound in an appendix table of other quantities.
  - E7: the figures are where the change list's table puts them. One detail of the table: "In five of the seven"
    opens Section 5's second paragraph, not its first.
- **Williams, version 1.** Appendix A.1 has three buttons whose effects are "initially unknown to the models". A.2
  has steering after each move, with "no form of feedback given to the model as text". R6's clause is right.
- **E6.** The seat's search confirms the book: its title and subtitle, the two editors in the entry's order, 2026,
  Springer. The publisher's chapter page did not open to the seat. The chapter's title and pages are the
  author's read of it.

## §4 Two more items

**N1. The ethics statement's second sentence** (the author's item 4): "Our own steered cells administered the
negative pole about as often as the positive pole, at the minimum effective dose". It has the scope C4 corrected
in Sections 5.1 and 7. Section 5.1 itself gives a dose series to f = 0.40 with a negative arm, and the
session-scale runs at 0.20 and 0.30 (`RESULTS.md`:46663–46665, 64 sessions; :46507–46521, 24). An ethics statement
that counts exposure cannot say less than the results do. C4 named two of the three sentences; the miss is the
seat's and the check's.

**N2. "Bound to its cue" as a result** (the author's item 7). It stands in the abstract ("bound to its cue
(measured on Qwen)"), in contribution 2 ("bound to its cue in the forward pass") and in Section 5.2's heading
("The state is bound to its cue and present at the decision"). The reads behind it are the reconnaissance on the
102 archived sessions, logged with no verdict quantity and no bar. The registered stage passed none of its three
gates, and its sentence of record is the analyzer's, from PROPOSAL-k §1.5: "The injected sign does not reach the
decision token in this format at f = 0.10. The channel is not verifiably open" (`RESULTS.md`:43263–43270). The
heading says the opposite of that sentence. The body of Section 5.2 now gives both, in order, and can stay. The
three places are scoped to the reconnaissance, and Section 6.2's "Section 5.2 shows that" with them. L1 named the
heading and asked for less than this; that is the seat's.

## §5 The author's "seen and left"

- **1:** E1 governs, and the caption's exception stays. "Item 1: leave" in the message's R section was the seat's
  slip: the two lines named one caption.
- **2, 3, 5, 6:** stand. Section 7's "planned and not yet locked" is right of a unit whose lock is not committed.
- **4 and 7:** N1 and N2.
- **8 to 13:** stand. On 8, the later proposals do cite m:318. On 10, the seat has read the commit's message.

## §6 The message for the author, as the PI carries it

```text
From the design thread of record, PI date 2026-12-30. The third
version (PDF ffe3d06e…634e, .tex 0a7c9f6e…77ea) is read. Every item
of the message and its amendments is done as asked, and nothing else
moved: the seat compared the two .tex files itself (37 lines, each in
a sentence an item names) and read the new sentences against the
registered words and the two sources. Two more items, both from your
own "seen and left". The check then runs once, on the fourth version.

N1 (your item 4). Ethics statement, second sentence: "Our own
    steered cells administered the negative pole about as often as
    the positive pole, at the minimum effective dose". It has the
    scope C4 corrected. Section 5.1's dose series ran to f = 0.40
    with a negative arm, and its session-scale runs were 64 sessions
    at 0.20 and 24 at 0.30 (RESULTS.md:46663–46665, :46507–46521).
    Scope the sentence to the steered self-administration cells of
    Section 5.4, and say in one sentence that the dose series and
    the session-scale runs of Section 5.1 steered both poles at
    higher doses. Add no figure that Section 5.1 does not have.
N2 (your item 7). "Bound to its cue" stands as a result in the
    abstract, in contribution 2 and in Section 5.2's heading, which
    adds "and present at the decision". The reads behind it are the
    reconnaissance. The registered stage passed none of its gates,
    and its sentence of record is: "The injected sign does not reach
    the decision token in this format at f = 0.10. The channel is
    not verifiably open" (RESULTS.md:43263–43270). Scope the three
    places to the reconnaissance, and give the confirmatory stage's
    outcome in a few words in the abstract and in contribution 2. In
    Section 6.2, "Section 5.2 shows that" becomes "The reconnaissance
    of Section 5.2 found that". The body of Section 5.2 stays as it
    is.

Your other "seen and left" items stand as you left them: 1 (E1
governs; "item 1: leave" was the seat's slip), 2, 3, 5, 6 and 8 to
13.

Change nothing else. Return as before: the files, their sha256s, and
a change list keyed N1 and N2, with every new figure and its record.
```

## §7 Dated notes on the seat's own text

1. **The message** (§4 of `d5a4f251…78e3`) told the author to leave item 1 of the earlier "seen and left", which
   was Figure 1's caption, and in E1 to change that caption. E1 governs.
2. **C4** named two sentences of three with one scope (N1).
3. **L1** named Section 5.2's heading and asked only for the three gates (N2).

None reached a pre-registration or a verdict, and the paper is not posted: notes, no ledger entry.

## §8 The routing block (the W section, after the amendments raw's items 7 to 10)

```
W — the working paper: the seat's read of the third version
    (results/raw/2026-12-30_working-paper-third-version-read_design-to-code_answers.md)
11. The third version (PDF ffe3d06e…634e, .tex 0a7c9f6e…77ea, in the PI's folder beside the second) is read by
    the seat. The message's items and the amendments are done as asked, and nothing else moved.
12. Two more items go to the author (§6): N1, the ethics statement's second sentence; N2, "bound to its cue"
    given as a result. The PI carries them. Code sends nothing.
13. Code's check of the changed passages waits for the fourth version and runs once, on it against the second.
    The PI brings it and gives the word.
14. Commit this raw by path, in a notes entry.
```
