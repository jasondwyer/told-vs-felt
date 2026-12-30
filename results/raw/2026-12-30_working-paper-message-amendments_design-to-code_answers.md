# The working paper, second version — the seat's read of the bytes at the PI's place: the message's quotations and pages checked against the PDF; two corrections and one more item (design → code)

*Design seat of record, PI date 2026-12-30, at HEAD `a898db6` (= origin's main). The PI named the paper's folder on
his computer and gave the seat read-only access to it, in the seat's thread: "yes you may open the folder". The
folder holds four files, each dated 2026-12-28: the PDF `cf894a13…b179` (368,148 bytes, 19 pages) and the .tex
`167d2d4f…b1a6` (80,718 bytes, 693 lines), which are item 9's two sha256s, the second version's; the author's change
list `920ae036…1344` (13,839 bytes, 117 lines); and a source archive `7798ead0…82e7` (466,115 bytes). There is no
later version in it. The seat read the PDF's text by tool on the PI's computer, page by page, and one paragraph of
the .tex. It copied nothing out. The change list and the archive were hashed and not read. From origin: LOCK-n.md
and LOCK-p-OLMo-sft.md at `a898db6`. Nothing blind was listed, opened, hashed or named. Placed untracked; Code
commits by path on the PI's routing.*

## §0 The short form

1. **The folder holds the second version and nothing newer.** No new version has answered the message for the
   author (§4 of the seat's raw `d5a4f251…78e3`).
2. **The message's quotations and pages, against the PDF:** 44 looked for, 42 as the message has them. Two are the
   seat's slips in copying from the return: C7's quotation and C16's page (§1).
3. **One more item for the author, L5:** the paper's sentence on the hardware (§2). It follows from Code's finding
   on respawn step (ii) (the seat's raw of this date on the gate's halt, `525c08ec…fab0`, §3 and §4).
4. **The three amendments** are §3. The PI carries them with the message.

## §1 The message against the PDF

By tool, on each page's text with spaces and hyphens taken out: the phrase or figure the message quotes, on the page
it gives, or on any page where it gives none.

- **As the message has them (42):** R1, R2, R3, R4 (both places), R9, R10; C1, C2, C3, C4 (both), C5, C6 (both), C9,
  C10, C11, C12 (all three), C13, C14 (both), C15, C17 (all three); L1, L2; G1, G2; E1, E3, E4, E5; and six of E7's
  figures (35%, 13.5%, 6.5%, p = .03 and p = .35 on p. 3; "seven models" on pp. 4 and 12).
- **C7.** The return quotes four words, "carried a disclaimer of experience". The message put the seat's own summary
  inside the quotation marks. The sentence, p. 19: "11 of 48 turns generated under the negative full dose carried a
  disclaimer of experience".
- **C16.** The return has p. 15, and the message p. 16. The sentence is on p. 15.
- **Not looked for:** R5 to R8, C8 (it is R1), L3, L4, G3, E2, E6 and two of E7's figures. There the message quotes
  no phrase of the paper, or a figure too short to find alone. L3's and L4's pages are the return's.

## §2 One more item: the hardware sentence

Section 4, "Models", p. 4: "at bf16 precision on a single A100 GPU", said of the lineage. The next sentence names
the place-preference unit's model and no GPU.

- **The lineage ran on more than one machine.** Code's entry of 2026-08-23 records a new box after a terminated
  one, both of one type (RESULTS.md:49986–49995 at `01c8b14`). p's three locks name "the replacement box of the spec
  of record" as the campaign's (LOCK-p-OLMo-sft.md, line 70, and the same line of the other two). It was one GPU at
  a time, and not one machine.
- **The place-preference unit ran on an H100,** at bf16 (LOCK-n.md:1147–1148, :1163).
- **What the paper must not gain in the fix.** The test of record shows that a machine repeats itself. It compares
  no two machines' outputs (the seat's raw `525c08ec…fab0`, §3).
- **The rest of the paper is clear of it.** By tool over the .tex: no line has "determinis", "byte-identical",
  "bit-for-bit", "backend", "respawn", "pod", "rented" or "cloud". "A100" and "GPU" stand once each, in that
  sentence, and "H100" nowhere.

## §3 The amendments, as the PI carries them

```text
From the design thread of record, PI date 2026-12-30. Three amendments
to the message of this date, made after the design seat read the PDF at
cf894a13…b179 itself. Everything else in that message stands.

C7. The quotation is too wide. The sentence, p. 19: "11 of 48 turns
    generated under the negative full dose carried a disclaimer of
    experience". The item is otherwise as given.
C16. The sentence is on p. 15, not p. 16: "its answer is read as a
    margin with a paired unsteered read".
L5 (new). p. 4, 4, "Models": "at bf16 precision on a single A100
    GPU", and no GPU is given for the place-preference unit. The
    lineage's units ran on rented A100s of one type, one at a time, on
    more than one machine over the program (RESULTS.md:49986–49995;
    LOCK-p-OLMo-sft.md, line 70, "the replacement box of the spec of
    record"). The place-preference unit ran at bf16 on an H100
    (LOCK-n.md:1147–1148, :1163). Say "one A100 at a time", and give
    the H100 for the place-preference unit. Do not add that the
    machines were shown to compute the same numbers: the test of
    record shows that each repeats itself, and it compares no two
    machines' outputs.

Key these in your change list with the rest.
```

## §4 A dated note on the seat's own text

**The message** (§4 of `d5a4f251…78e3`): C7's quotation marks take in words of the seat's, and C16's page is the
return's p. 15, miscopied. Both are corrected in §3. Neither reached a pre-registration or a verdict, and the
paper is not posted: a note, no ledger entry.

## §5 The routing block (the W section; the S section is the raw on the gate's halt)

```
W — the working paper: the seat's read of the bytes at the PI's folder
    (results/raw/2026-12-30_working-paper-message-amendments_design-to-code_answers.md)
7. The folder holds the second version at item 9's two sha256s, and nothing newer.
8. Three amendments to the message for the author (§3): two corrections of the seat's (C7, C16) and one more
   item (L5, the hardware sentence). The PI carries them with the message. Code sends nothing.
9. Commit this raw by path, in a notes entry.
10. Nothing further on W until the PI brings the next version and gives the word.
```
