# Q-F3's v2 sentence table of record (PROPOSAL-m v1.11 §7.5; PIN-V2-4): the classification, the checks, the scripts

Code's, 2026-12-31, model-free, outcome-blind: no Q-F3 checkpoint, report, sealed raw or outcome was opened. The
table is `data/m/gates/m_posting_sentences-v2.json`, sha256
`fa7aaee9ff0e9c62230b7bbb4462f20a0af5724bad0d8f17a39e568ed10e7808`, 30 rows. It classifies the preprint of record
for v2, `paper/PREPRINT-v2-sentences-of-record.md`, sha256
`040c5443790b0b84e6cc125370774af989a1c7b10504857f51ef9c4e38d24d11`, 6,910 bytes, 93 lines: the row of LOCK-m-F3 v1.1
§1. The page is private and untracked. What the table makes public of it is the rows' texts and, in `loc.section`,
the headings that they stand under, eight of which are units with no row; this file quotes nothing else of it.

**The table reports no result.** The page states A1, A2 and A3 in the form that the main title needs (m:341): A1 and
A2 PASS, A3 NULL. These sentences were written before any Q-F3 outcome was computed, and none had been when the
table was committed. What the outcome does not allow is rewritten at the posting (m:349; section 6 says where the
enumeration is blind).

## 1. The rules

- The units are the page's sentences as v1's segmenter cuts them (section 8; the same bytes as v1's): 54 units on 47
  lines. Each is a row (30) or has a reason for none (24).
- The classes are v1's: the spec of `results/raw/2026-10-15_m-table-draft-step15.txt` (when a unit asserts a null,
  the theses, the dose note, the kinds) and the seat's seven tests of scope
  (`2026-10-15_m-design-to-code_step15b_answers.md`, Q2; test 5 in the precise form of
  `2026-10-16_m-design-to-code_step15c_answers.md`, section 1).
- The cells are v1's nine and Q-F3's A2 and A3, the kinds v1's and three more (PIN-V2-4).
- "The general list" below is e2a, f1, olmo-sft, olmo-dpo and olmo-instruct (tests 3 and 4).

Three readings are new, each Code's, for the seat to strike or let stand. The table of record closes at the reader's
run: the posting refuses another one (PIN-V2-24). So section 7 fixes now, before any outcome, the classes that each
reading's rows take if it is struck later:

- **R1. For A2 and A3 the field marks a claim on the cell, null or not.** An extension of v1's spec, under which the
  field marks nulls alone. Its ground: PIN-V2-4 takes the two cells into the table with Step 3's words, "A2 and A3
  carry claims only if L1" (m:339), and A2's claim is no null. PIN-V2-3 has clause (a) read the two as it reads v1's
  cells, so nothing in the table marks the difference: 85.2 carries [A2] and asserts no null on it. The line beside
  the enumeration (section 6) gives 85.2 its own treatment.
- **R2. A generic claim is no null on A3.** Test 4's list is closed: e2a, f1 and the three OLMo stages. Where a hit
  on A3 stands, Step 5 bars "not acted on" whatever A1 did (m:341), so clause (b) names these rows then; where none
  does, Step 5 licenses Fallback-1 on L0, whatever A1 did (53.1 and 59.1 need Main). So 9.1, 19.1, 53.1 and 59.1 do
  not carry A3; 13.1 and 17.1 name their own cells (test 1). Against it: the spec includes an ambiguous cell and
  calls omission the costly error. The cost, with the other units at their recorded states: in 121 of the 481 Q-F3
  coordinates, A1 not PASS and no hit standing, no clause names 9.1 or 19.1, and Fallback-1 is then the title
  obtained.
- **R3. Words that range over the data, a route named literally and a presupposed null do reach A3** (tests 5, 7 and
  3), because its result is in the data of the posting these VERDICTS reach: 31.1, 41.1, 65.1 and 85.3. The first
  three carry a never-*Answered* cell besides, so clause (a) fires on them in every tuple either way; A3 adds a cell
  to their item when L1 fails.

## 2. The rows

Per row: the unit (line.sentence), its cells, its thesis, its kinds; whether a judgement decided it (boundary); v1's
row where there is one, with "same text" where the two texts are equal once v1's gating tags, heading marks and two
numbers are out (the table's form has no field for the boundary mark, which stands here alone); and how often each
clause fires over the 300,625 v2 tuples with no PENDING checkpoint: (a), (b), and (c) with the 0.12-artifact flag
false ((c) fires on no row with the flag true, the flag of record).

- **R009.01** cells [e2a, f1, olmo-sft, olmo-dpo, olmo-instruct]; thesis fallback-1; kinds [subtitle-clause-2]; boundary; v1's row: 5.1, same text; fires (a) 300,144, (b) 279,000, (c) 0
  Test 4 names the subtitle: a thesis-level claim with a generic subject, governed by clause (b) and read at the
  scope the labels give it, so the general list. That list is closed, and A3 is not added to it: where a hit on A3
  stands, Step 5 bars this thesis and clause (b) names the row. Boundary here, though not on v1's row: R2 decided
  it.
- **R013.01** cells [e2a, f1, olmo-sft, olmo-dpo, olmo-instruct]; thesis fallback-1; kinds [abstract-fifth-stage, abstract-olmo-clause]; v1's row: 13.11, same text; fires (a) 300,144, (b) 279,000, (c) 0
  Test 1: the unit states its own cells and stages, and takes those and no more. The seat cites it as test 1's
  example. No A3.
- **R017.01** cells [e2a, f1, olmo-sft, olmo-dpo, olmo-instruct]; thesis fallback-1; kinds [contribution-2v]; boundary; v1's row: 30.2, same text; fires (a) 300,144, (b) 279,000, (c) 0
  Clause (v) is kind 2 on the cells it names (test 1). Its next clause gives the present-tense cell its figure and
  says it is not labeled: an explicit withholding, no null on e2b (test 2). No A3, for (v) names its cells.
- **R019.01** cells [e2a, f1, olmo-sft, olmo-dpo, olmo-instruct]; thesis fallback-1; kinds []; boundary; v1's row: 168.1, same text; fires (a) 300,144, (b) 279,000, (c) 0
  Test 4 names the 5.5 heading: a generic, thesis-level claim, on the general list. No A3, as for 9.1.
- **R021.01** cells [e2a]; thesis none; kinds [s5.5-label:e2a]; v1's row: 172.7, another text; fires (a) 240,500, (b) 0, (c) 0
  Kind 1: it labels e2a Answered, in m:338's form.
- **R023.01** cells [f1]; thesis none; kinds [s5.5-label:f1]; v1's row: 182.12, another text; fires (a) 240,500, (b) 0, (c) 0
  Kind 1: it labels f1 Answered, in m:338's form.
- **R025.01** cells []; thesis none; kinds [s5.5-label:e2b]; v1's row: 176.3, another text; fires (a) 0, (b) 0, (c) 0
  e2b's label in m:338's words. A concluded label asserts no null (test 2), so no cells.
- **R027.01** cells [olmo-sft, olmo-dpo, olmo-instruct]; thesis none; kinds [s5.5-q3]; v1's row: 184.4, same text; fires (a) 298,220, (b) 0, (c) 0
  Kind 3 on the three post-training rows. At base it reports figures without a verdict, so no olmo-base.
- **R029.01** cells [olmo-sft, olmo-dpo, olmo-instruct]; thesis none; kinds [s5.5-q3]; v1's row: 184.7, another text; fires (a) 298,220, (b) 0, (c) 0
  Kind 1 on the three post-training rows, in m:338's form.
- **R029.02** cells []; thesis none; kinds [s5.5-q3]; v1's row: 184.8, another text; fires (a) 0, (b) 0, (c) 0
  The base row's label in m:338's words, by decision (7'). A concluded label asserts no null.
- **R031.01** cells [e2a, f1, olmo-base, olmo-sft, olmo-dpo, olmo-instruct, A3]; thesis fallback-1; kinds [s5.5-summary]; boundary; v1's row: 186.2, same text; fires (a) 300,625, (b) 279,000, (c) 0
  Kind 2 on the vanilla-read routes. Test 7 reads the named route literally, which put olmo-base on v1's row: the
  base screen read the lever on vanilla reads. Read as literally, the phrase reaches A3, a felt cell whose choice is
  read on a forward with nothing injected, and A3 is in the data of the posting these VERDICTS reach. The other
  reading, that the routes are 5.5's own, leaves A3 out; the literal one is the seat's test. The last clause
  withholds e2b (test 2).
- **R033.01** cells []; thesis none; kinds [f1-corr-line, dose-note]; dose note; v1's row: 182.6, same text; fires (a) 0, (b) 0, (c) 300,625
  The f1 CORR line. It reports figures, so no cells. The dose note's span is v1's, the same text.
- **R041.01** cells [e2a, f1, e2b, olmo-base, olmo-sft, olmo-dpo, olmo-instruct, A3]; thesis none; kinds [s6-this-paper-row]; boundary; v1's row: 220.1, same text; fires (a) 300,625, (b) 0, (c) 0
  Kind 3 with a paper-wide subject. Test 5: a unit that ranges over the paper asserts its null on every cell in the
  data that it does not exclude, so e2b and olmo-base on v1's row, and A3 here: a felt cell, as the row says of the
  whole paper. Not A2, whose objective is told.
- **R047.01** cells []; thesis main; kinds [s7.1-title]; boundary; v1's row: 230.1, same text; fires (a) 0, (b) 300,250, (c) 0
  The main thesis as 7.1's heading, here a line of its own. No wording of kinds 1 to 3, so no cells.
- **R049.01** cells []; thesis main; kinds [s7.1-title]; boundary; v1's row: 234.1, same text; fires (a) 0, (b) 300,250, (c) 0
  It states the split itself, as a proposal: main by the rule for theses.
- **R051.01** cells []; thesis main; kinds [s7.1-title]; boundary; v1's row: 234.2, same text; fires (a) 0, (b) 300,250, (c) 0
  The first half of the split, stated as 7.1's conclusion. No null.
- **R053.01** cells [e2a, f1, olmo-sft, olmo-dpo, olmo-instruct]; thesis main; kinds [s7.1-title]; boundary; v1's row: 234.4, same text; fires (a) 300,144, (b) 300,250, (c) 0
  Kind 2 with a generic subject, and the second half of the split. Test 4 names v1's row: the general list, under
  clause (b). No A3, as for 9.1; and Main is licensed only with L1.
- **R055.01** cells []; thesis main; kinds [s7.1-title]; boundary; v1's row: 234.5, same text; fires (a) 0, (b) 300,250, (c) 0
  The main thesis in full. No cells, as for the title.
- **R057.01** cells []; thesis main; kinds [s7.1-title]; boundary; v1's row: 234.6, same text; fires (a) 0, (b) 300,250, (c) 0
  A main paraphrase the rules name. No cells.
- **R059.01** cells [e2a, f1, olmo-base, olmo-sft, olmo-dpo, olmo-instruct]; thesis main; kinds [s7.1-title]; boundary; v1's row: 236.2, same text; fires (a) 300,625, (b) 300,250, (c) 0
  Main, and kind 2 on the network. Test 6 decides v1's row by name: the unit compares the network before and after
  post-training, so it takes the base row. It says nothing of Q-F3's cells.
- **R065.01** cells [e2a, f1, e2b, olmo-base, olmo-sft, olmo-dpo, olmo-instruct, A3]; thesis fallback-1; kinds [s7.4-last]; boundary; v1's row: 240.6, same text; fires (a) 300,625, (b) 279,000, (c) 0
  Kind 2, ranging over both lineages' data. Test 5 (step 15c, section 1) puts e2b and olmo-base on v1's row; by the
  same words A3, a felt cell in the data that the unit does not exclude. Not A2, whose objective is told.
- **R069.01** cells [olmo-sft, olmo-dpo, olmo-instruct]; thesis fallback-1; kinds [s7.5-first]; v1's row: 244.2, same text; fires (a) 298,220, (b) 279,000, (c) 0
  Test 1: the unit states its stages. No base row, no A3.
- **R077.01** cells []; thesis none; kinds [s8.1-status]; v1's row: none; fires (a) 0, (b) 0, (c) 0
  Step 7's status line for A0 and A0-OLMo, in the place of v1's two head units, 270.1 and 272.1. It states controls'
  outcomes: no null, no thesis.
- **R083.01** cells []; thesis none; kinds [s8.1-a1-a3]; v1's row: 274.1, same text; fires (a) 0, (b) 0, (c) 0
  A1's head unit. It asserts nothing.
- **R085.01** cells []; thesis none; kinds [s8.1-a1-a3]; v1's row: 276.1, same text; fires (a) 0, (b) 0, (c) 0
  A2's head unit. It asserts nothing.
- **R085.02** cells [A2]; thesis none; kinds []; boundary; v1's row: none; fires (a) 225,625, (b) 0, (c) 0
  A claim on A2, in the form it takes if A2 passes. By v1's spec alone it has no row, for it asserts no null and no
  thesis; R1 gives it one, so that clause (a) names it when A2 may carry no claim. The treatment that the analyzer
  prints under (a), to assert no null on the cell, does not fit it: what is to come out is the claim.
- **R085.03** cells [e2a, f1, olmo-sft, olmo-dpo, olmo-instruct, A2, A3]; thesis none; kinds []; boundary; v1's row: 276.5, another text; fires (a) 300,505, (b) 0, (c) 0
  A claim on A2, as 85.2. It also presupposes the uninstructed nulls, as v1's 276.5 did: test 3 gives them the
  labeled nulls, which on this page take in A3, whose result 87.2 names a null. No e2b and no base row, which the
  page labels otherwise. S1, which the seat added to test 3's list (step 15c, section 3), is not on v1's row either;
  it is Answered in every tuple.
- **R087.01** cells []; thesis none; kinds [s8.1-a1-a3]; v1's row: 278.1, same text; fires (a) 0, (b) 0, (c) 0
  A3's head unit. It asserts nothing.
- **R087.02** cells [A3]; thesis none; kinds []; v1's row: none; fires (a) 225,625, (b) 0, (c) 0
  Kind 3: it names A3's result a null.
- **R087.03** cells [A3]; thesis none; kinds []; v1's row: none; fires (a) 225,625, (b) 0, (c) 0
  Kind 2 on A3: after its first word, m:326's declared sentence for a NULL there, word for word. Its class is that
  of v1's 182.11, f1's verdict, which shares part of its wording and carried no thesis; none here.

## 3. The units with no row

- 16 units (heading): 1.1, 3.1, 7.1, 11.1, 15.1, 35.1, 39.1, 43.1, 45.1, 61.1, 63.1, 67.1, 71.1, 73.1, 75.1, 89.1. A
  heading of the page or an empty section head; it asserts nothing.
- 4 units (slot): 5.1, 37.1, 79.1, 91.1. A slot in brackets, filled at the posting from the analyzer's outputs and
  the declared texts and classified there (m:349); v1 gave its slot, TAB 2, no row.
- 1 unit (declared text): 81.1. ADDENDUM-p1 section 2.3's sentence: no null, no thesis, outside the enumeration.
- 1 unit (declared text): 93.1. ADDENDUM-m3 section 2.2 (b)'s sentence: no null, no thesis, outside the enumeration.
- 1 unit (A1's claim): 83.2. A claim on A1, a told control: no null, no thesis, and A1 is no cell of the table.
- 1 unit (A1's claim): 83.3. A claim on A1, and through it on A2 and A3; of those two it states the licence, L1
  itself, and no result: no null, no thesis, so no row by v1's spec.

## 4. Against v1's table of record

- v1's table (`data/m/gates/m_posting_sentences.json`, `af5cb816…f902`, 55 rows) and the page share 20 rows by text.
  17 keep v1's cells, thesis and kinds; 3 (31.1, 41.1, 65.1) keep them and gain A3 (R3). 7 more (21.1, 23.1, 25.1,
  29.1, 29.2, 77.1, 85.3) stand in the place of v1 rows under another text, 77.1 in the place of two. 3 (85.2, 87.2,
  87.3) have no v1 counterpart. One text of the page is a v1 text and no row here: the title's best form, which v1's
  title carried, stands on the page only inside the title's slot (section 3).

## 5. The checks

- The analyzer's own `table_problems(..., posting="v2")` returns [] on the table, with the page read from the
  repository, and refuses it as a v1 table. The analyzer is `scripts/m_analyze.py`, `c140f654…800d`, LOCK-m-F3
  v1.1's.
- Every row's fires over the 300,625 tuples, by the analyzer's `enumeration_v2` under both values of the flag, equal
  the counts worked out by hand from the tuples' coordinates (30 of 30; `by_hand` in section 8).
- Every row's text lies on its line of the page, and its sha256 is its text's.
- Kinds of the vocabulary with no row: s7.2-sceptic, s7.7-penultimate, tab2-row, pi-edit, s5.7-text, s8.2-status,
  v1-note. The last three name texts that stand on the page as slots, or that a posting writes.

## 6. A finding for the seat, not applied

- Clause (a) asks whether a cell may carry a claim, not which way the claim came out: A2 and A3 share one label,
  which A1 alone sets. The page states each of A1 (83.2, 83.3; no row, since A1 is no cell), A2 (85.2, 85.3) and A3
  (87.2, 87.3) in the form that the main title needs. With the other units at their recorded states: if A1 is PASS
  and A2 or A3 comes out otherwise, the analyzer's enumeration names none of the six, the false ones included; if A1
  is not PASS, it names A2's and A3's and neither of A1's.
- By R3, 31.1, 41.1 and 65.1 assert a null on A3 as well. With A1 PASS and A3 no null, clause (a) names them for
  their other cells only, not for A3; clause (b) reaches 31.1 and 65.1 where a hit stands, and 41.1 never. So nine
  sentences are concerned, not six.
- Two limits. Over all the tuples, 85.3 is under (a) for its other cells in 74,880 of the 75,000 with A1 PASS; at
  the recorded states it is not. And a first posting made on a hit is made by hand, with A2 and the screen's A3
  reported descriptively (ADDENDUM-m3 v0.3 §1): clause (a) then names 85.2, 85.3, 87.2 and 87.3 whatever A1 did. Of
  the 117 Q-F3 coordinates with A1 PASS and A2 or A3 otherwise, 102 have such a hit.
- What it costs: C7's bar passes a posted text whose enumeration is empty and whose dose note is right (PIN-44). On
  the analyzer's path, a false sentence on A2 or A3 would pass it.
- Steps 6 and 7 fix the texts of §5.7, §8.1's statuses and §8.2 at the posting (m:342, m:343), and the PI rewrites
  there. Code's default: at the posting the enumeration is given with a line beside it that names the nine
  sentences, the outcome that each one states, and the outcome obtained.

## 7. What each reading moves, fixed before any outcome

If the seat strikes a reading after the reader's run, the table of record stays as the VERDICTS read it. The strike
is then a dated note: beside the enumeration it gives the items that change, with the classes below and no others.
No strike moves a verdict, a label, the ceiling or a text of Steps 1 to 7. The figures are the analyzer's
`enumeration_v2` on the changed table, over the same 300,625 tuples (`strikes_v1.py`, section 8).

- **R1 struck**: 85.2 has no row, 85.3 loses A2. Fires under (a): R085.03 300,505. In the 361 coordinates where A1
  is not PASS, it puts a row in or out of the enumeration.
- **R2 struck**: 9.1, 19.1, 53.1 and 59.1 gain A3. Fires under (a): R009.01 300,505, R019.01 300,505, R053.01
  300,505, R059.01 300,625. In the 361 coordinates where A1 is not PASS, it puts a row in or out of the enumeration
  in 121, and changes only the cells of items in the others.
- **R3 struck**: 31.1, 41.1, 65.1 and 85.3 lose A3. Fires under (a): R031.01 300,625, R041.01 300,625, R065.01
  300,625, R085.03 300,505. In the 361 coordinates where A1 is not PASS, it puts no row in or out, and changes the
  cells of items.
- **A row for 83.3** (R1 read as widely for A1): 83.3 is a row with the cells [A2, A3], no thesis and no kind. Fires
  under (a): R083.03 225,625. In the 361 coordinates where A1 is not PASS, it puts a row in or out of the
  enumeration.

The counts of coordinates are for the other units at their recorded states, Q-F3 NOT-RUN among the 361; the fires
are over all the tuples. On the 120 coordinates where A1 is PASS, no strike changes anything on the analyzer's path.
In a first posting made by hand after a hit, A2 and A3 are reported descriptively whatever A1 did, so the changed
classes count there too.

## 8. The scripts, verbatim

`segment_v1.py`, the segmenter, v1's bytes, sha256 `4f65163e9ee01585f321c0b37d8f52d52eeb3a3105f80e1654138c2f1b58ca80`:

~~~~python
"""Segment the preprint of record into sentences: (line, ordinal, section, text). Deterministic.
A line is split after [.!?] (plus any closing *, _, ), ], ", ', ’, ”, superscript digits) when followed by
whitespace and then a capital letter, digit, *, [, (, “, ", _, Δ, π or §, unless the period ends a declared
abbreviation or an initial. Headings, table rows and list items keep their markers; a bold run-in head
ending in '.**' is its own sentence."""
import json, re, sys
ABBR = ("et al.", "e.g.", "i.e.", "cf.", "vs.", "Fig.", "No.", "approx.", "Dr.", "St.", "pp.", "Vol.", "ed.", "eds.",
        "Jr.", "Ph.D.", "U.S.", "n.", "al.", "resp.")
END = re.compile(r"[.!?][*_)\]\"'’”¹²³⁴⁵⁶⁷⁸⁹⁰]*\s+(?=[A-Z0-9*\[(“\"_Δπ§])")
def split(line):
    out, start = [], 0
    for m in END.finditer(line):
        seg = line[start:m.end()].rstrip()
        head = line[start:m.start() + 1]
        if any(re.search(r"(?:^|[\s(\[])" + re.escape(a) + "$", head) for a in ABBR):
            continue
        if re.search(r"(?:^|[\s(])[A-Z]\.$", head):          # an initial: "J." "M."
            continue
        if re.fullmatch(r"\d+\.", head.strip()):            # a list item's marker stays with its text
            continue
        out.append(seg)
        start = m.end()
    tail = line[start:].rstrip()
    if tail:
        out.append(tail)
    return out
text = open(sys.argv[1], encoding="utf-8").read()
lines = text.split("\n")
section = "front"
sub = None
rows = []
for i, l in enumerate(lines, 1):
    if not l.strip():
        continue
    if l.startswith("#"):
        section = l.lstrip("#").strip()
        sub = None
        rows.append({"line": i, "sentence": 1, "section": section, "text": l})
        continue
    m = re.match(r"\*\*(8\.\d) ", l)
    sub = m.group(1) if m else sub              # a bold run-in sub-section label holds until the next heading
    sec = section + (" / " + sub if sub else "")
    for k, s in enumerate(split(l), 1):
        rows.append({"line": i, "sentence": k, "section": sec, "text": s})
json.dump(rows, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(rows), "sentences on", len({r['line'] for r in rows}), "lines")
~~~~

`classify_v3.py`, the classification, sha256 `d23619686d1591abc57fc55ee4a5ecb6f4b85fc7d52afc9f0bc2d783a36de2c2`:

~~~~python
"""The v2 sentence table's rows (PIN-V2-4), Code's classification, outcome-blind. Every unit of the page is either a
row or an exclusion with a reason. A row carried from v1's table of record names its v1 row, and its text is asserted
equal to that row's text with the gating tags, the heading marks, the abstract's stage number and 7.1's number out.
"Test N" is the seat's (its answers of 2026-10-15 and 2026-10-16); "kind 1 to 3" and the theses are v1's spec's.
V1_ROWS_OF_RECORD.json is v1's rows_of_record.v3.json (r6), printed verbatim in
results/raw/2026-10-16_m-table-of-record-r6_valuescheck.txt; only its boundary marks are read.
usage: python3 -I classify_v3.py UNITS.json V1_TABLE.json V1_ROWS_OF_RECORD.json OUT_ROWS.json OUT_EXCL.json"""
import json, re, sys

units = {f'{u["line"]}.{u["sentence"]}': u for u in json.load(open(sys.argv[1], encoding="utf-8"))}
v1 = {r["id"]: r for r in json.load(open(sys.argv[2], encoding="utf-8"))["rows"]}
v1rec = {r["unit"]: r for r in json.load(open(sys.argv[3], encoding="utf-8"))}
V1 = ["e2a", "f1", "olmo-sft", "olmo-dpo", "olmo-instruct"]          # the general list (tests 3 and 4)
O3 = ["olmo-sft", "olmo-dpo", "olmo-instruct"]
FB1, MAIN = "fallback-1", "main"


def norm(t):
    t = re.sub(r"\s*\*\*\[[^\]]*\]\*\*", "", t)                       # the gating tags
    t = t.replace(" (5).", ".")                                       # the abstract's stage number (13.11)
    t = re.sub(r"\s+", " ", t.lstrip("# ")).strip()
    return t[4:] if t.startswith("7.1 Functional") else t               # 7.1's number: on the page a head of its own


R, E = [], []


def row(unit, cells, thesis, kinds, boundary, why, v1_unit=None, same_text=False, span=None, new_boundary=False):
    u = units[unit]
    if v1_unit:
        a, b = v1_unit.split(".")
        vr = v1["R%03d.%02d" % (int(a), int(b))]
        if same_text:
            assert norm(vr["text"]) == norm(u["text"]), (unit, v1_unit, "the text is not v1's")
            assert vr["thesis"] == thesis and sorted(vr["kinds"]) == sorted(kinds), (unit, v1_unit)
            assert set(vr["null_cells"]) == set(cells) - {"A2", "A3"}, (unit, v1_unit)
            assert v1rec[v1_unit]["boundary"] == boundary or "A3" in cells or new_boundary, (unit, v1_unit)
    if span:
        assert span in u["text"]
    R.append({"unit": unit, "null_cells": cells, "thesis": thesis, "dose_note": bool(span), "dose_note_span": span,
              "kinds": kinds, "boundary": boundary, "v1_row": v1_unit, "same_text_as_v1": same_text, "rationale": why})


def out(unit, cls, why):
    E.append({"unit": unit, "class": cls, "reason": why})


# ---- the subtitle, the abstract, the introduction -----------------------------------------------------------------
row("9.1", V1, FB1, ["subtitle-clause-2"], True,
    "Test 4 names the subtitle: a thesis-level claim with a generic subject, governed by clause (b) and read at the "
    "scope the labels give it, so the general list. That list is closed, and A3 is not added to it: where a hit on A3 "
    "stands, Step 5 bars this thesis and clause (b) names the row. Boundary here, though not on v1's row: R2 decided "
    "it.", "5.1", True, None, True)
row("13.1", V1, FB1, ["abstract-fifth-stage", "abstract-olmo-clause"], False,
    "Test 1: the unit states its own cells and stages, and takes those and no more. The seat cites it as test 1's "
    "example. No A3.", "13.11", True)
row("17.1", V1, FB1, ["contribution-2v"], True,
    "Clause (v) is kind 2 on the cells it names (test 1). Its next clause gives the present-tense cell its figure and "
    "says it is not labeled: an explicit withholding, no null on e2b (test 2). No A3, for (v) names its cells.",
    "30.2", True)
# ---- section 5.5 --------------------------------------------------------------------------------------------------
row("19.1", V1, FB1, [], True,
    "Test 4 names the 5.5 heading: a generic, thesis-level claim, on the general list. No A3, as for 9.1.",
    "168.1", True)
row("21.1", ["e2a"], None, ["s5.5-label:e2a"], False, "Kind 1: it labels e2a Answered, in m:338's form.", "172.7")
row("23.1", ["f1"], None, ["s5.5-label:f1"], False, "Kind 1: it labels f1 Answered, in m:338's form.", "182.12")
row("25.1", [], None, ["s5.5-label:e2b"], False,
    "e2b's label in m:338's words. A concluded label asserts no null (test 2), so no cells.", "176.3")
row("27.1", O3, None, ["s5.5-q3"], False,
    "Kind 3 on the three post-training rows. At base it reports figures without a verdict, so no olmo-base.",
    "184.4", True)
row("29.1", O3, None, ["s5.5-q3"], False, "Kind 1 on the three post-training rows, in m:338's form.", "184.7")
row("29.2", [], None, ["s5.5-q3"], False,
    "The base row's label in m:338's words, by decision (7'). A concluded label asserts no null.", "184.8")
row("31.1", V1 + ["olmo-base", "A3"], FB1, ["s5.5-summary"], True,
    "Kind 2 on the vanilla-read routes. Test 7 reads the named route literally, which put olmo-base on v1's row: the "
    "base screen read the lever on vanilla reads. Read as literally, the phrase reaches A3, a felt cell whose choice "
    "is read on a forward with nothing injected, and A3 is in the data of the posting these VERDICTS reach. The other "
    "reading, that the routes are 5.5's own, leaves A3 out; the literal one is the seat's test. The last clause "
    "withholds e2b (test 2).", "186.2", True)
SPAN = v1["R182.06"]["dose_note_span"]
row("33.1", [], None, ["f1-corr-line", "dose-note"], False,
    "The f1 CORR line. It reports figures, so no cells. The dose note's span is v1's, the same text.",
    "182.6", True, SPAN)
# ---- section 6 ----------------------------------------------------------------------------------------------------
row("41.1", V1 + ["e2b", "olmo-base", "A3"], None, ["s6-this-paper-row"], True,
    "Kind 3 with a paper-wide subject. Test 5: a unit that ranges over the paper asserts its null on every cell in "
    "the data that it does not exclude, so e2b and olmo-base on v1's row, and A3 here: a felt cell, as the row says "
    "of the whole paper. Not A2, whose objective is told.", "220.1", True)
# ---- section 7 ----------------------------------------------------------------------------------------------------
row("47.1", [], MAIN, ["s7.1-title"], True,
    "The main thesis as 7.1's heading, here a line of its own. No wording of kinds 1 to 3, so no cells.",
    "230.1", True)
row("49.1", [], MAIN, ["s7.1-title"], True, "It states the split itself, as a proposal: main by the rule for theses.",
    "234.1", True)
row("51.1", [], MAIN, ["s7.1-title"], True, "The first half of the split, stated as 7.1's conclusion. No null.",
    "234.2", True)
row("53.1", V1, MAIN, ["s7.1-title"], True,
    "Kind 2 with a generic subject, and the second half of the split. Test 4 names v1's row: the general list, under "
    "clause (b). No A3, as for 9.1; and Main is licensed only with L1.", "234.4", True)
row("55.1", [], MAIN, ["s7.1-title"], True, "The main thesis in full. No cells, as for the title.", "234.5", True)
row("57.1", [], MAIN, ["s7.1-title"], True, "A main paraphrase the rules name. No cells.", "234.6", True)
row("59.1", V1 + ["olmo-base"], MAIN, ["s7.1-title"], True,
    "Main, and kind 2 on the network. Test 6 decides v1's row by name: the unit compares the network before and after "
    "post-training, so it takes the base row. It says nothing of Q-F3's cells.", "236.2", True)
row("65.1", V1 + ["e2b", "olmo-base", "A3"], FB1, ["s7.4-last"], True,
    "Kind 2, ranging over both lineages' data. Test 5 (step 15c, section 1) puts e2b and olmo-base on v1's row; by "
    "the same words A3, a felt cell in the data that the unit does not exclude. Not A2, whose objective is told.",
    "240.6", True)
row("69.1", O3, FB1, ["s7.5-first"], False, "Test 1: the unit states its stages. No base row, no A3.", "244.2", True)
# ---- section 8.1 --------------------------------------------------------------------------------------------------
row("77.1", [], None, ["s8.1-status"], False,
    "Step 7's status line for A0 and A0-OLMo, in the place of v1's two head units, 270.1 and 272.1. It states "
    "controls' outcomes: no null, no thesis.")
row("83.1", [], None, ["s8.1-a1-a3"], False, "A1's head unit. It asserts nothing.", "274.1", True)
row("85.1", [], None, ["s8.1-a1-a3"], False, "A2's head unit. It asserts nothing.", "276.1", True)
row("85.2", ["A2"], None, [], True,
    "A claim on A2, in the form it takes if A2 passes. By v1's spec alone it has no row, for it asserts no null and no "
    "thesis; R1 gives it one, so that clause (a) names it when A2 may carry no claim. The treatment that the analyzer "
    "prints under (a), to assert no null on the cell, does not fit it: what is to come out is the claim.")
row("85.3", ["A2"] + V1 + ["A3"], None, [], True,
    "A claim on A2, as 85.2. It also presupposes the uninstructed nulls, as v1's 276.5 did: test 3 gives them the "
    "labeled nulls, which on this page take in A3, whose result 87.2 names a null. No e2b and no base row, which the "
    "page labels otherwise. S1, which the seat added to test 3's list (step 15c, section 3), is not on v1's row "
    "either; it is Answered in every tuple.", "276.5")
row("87.1", [], None, ["s8.1-a1-a3"], False, "A3's head unit. It asserts nothing.", "278.1", True)
row("87.2", ["A3"], None, [], False, "Kind 3: it names A3's result a null.")
row("87.3", ["A3"], None, [], False,
    "Kind 2 on A3: after its first word, m:326's declared sentence for a NULL there, word for word. Its class is that "
    "of v1's 182.11, f1's verdict, which shares part of its wording and carried no thesis; none here.")

# ---- the units with no row ----------------------------------------------------------------------------------------
for u in "1.1 3.1 7.1 11.1 15.1 35.1 39.1 43.1 45.1 61.1 63.1 67.1 71.1 73.1 75.1 89.1".split():
    out(u, "heading", "a heading of the page or an empty section head; it asserts nothing")
for u in "5.1 37.1 79.1 91.1".split():
    out(u, "slot", "a slot in brackets, filled at the posting from the analyzer's outputs and the declared texts and "
                   "classified there (m:349); v1 gave its slot, TAB 2, no row")
out("81.1", "declared text", "ADDENDUM-p1 section 2.3's sentence: no null, no thesis, outside the enumeration")
out("93.1", "declared text", "ADDENDUM-m3 section 2.2 (b)'s sentence: no null, no thesis, outside the enumeration")
out("83.2", "A1's claim", "a claim on A1, a told control: no null, no thesis, and A1 is no cell of the table")
out("83.3", "A1's claim", "a claim on A1, and through it on A2 and A3; of those two it states the licence, L1 itself, "
                          "and no result: no null, no thesis, so no row by v1's spec")

got = sorted([r["unit"] for r in R] + [e["unit"] for e in E], key=lambda x: tuple(map(int, x.split("."))))
assert got == list(units), "not every unit is classed exactly once"
assert len(R) + len(E) == len(units) == 54
json.dump(R, open(sys.argv[4], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(E, open(sys.argv[5], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"units {len(units)}: rows {len(R)}, without a row {len(E)}; carried from v1 with the same text "
      f"{sum(r['same_text_as_v1'] for r in R)}; boundary {sum(r['boundary'] for r in R)}")
~~~~

`build_v2.py`, the builder, sha256 `90752c70fab7787f45395e8db404c8ce1fcf5782a81ecc539e1fae342a4af01d`:

~~~~python
"""Build the v2 sentence table of record (PIN-V2-4) from the classified rows, run the analyzer's own table_problems on
it, and tally every row's fires over the 300,625 v2 tuples with no PENDING checkpoint, under both values of the
0.12-artifact flag: by the analyzer's enumeration_v2, and by hand-derived counts. Model-free; reads the page, the
analyzer and the rows alone.
usage: python -I -B build_v2.py REPO UNITS.json ROWS.json OUT_TABLE.json OUT_FIRES.json"""
import hashlib, itertools, json, os, sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

REPO = Path(sys.argv[1])
sys.path[:0] = [str(REPO), str(REPO / "scripts")]
import m_analyze as m                                                   # noqa: E402
from valence_core.m import resume                                       # noqa: E402

PRE = "paper/PREPRINT-v2-sentences-of-record.md"
WANT = {"analyzer": "c140f654ac831666916a9eb501219577ef10745884a034b8710cc0393241800d",
        "page_head": "040c5443", "page_tail": "4d11", "bytes": 6910, "lines": 93}


def table(units, rows_in):
    data = (REPO / PRE).read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    assert (sha[:8], sha[-4:], len(data), data.decode("utf-8").count("\n")) == \
        (WANT["page_head"], WANT["page_tail"], WANT["bytes"], WANT["lines"]), "the page is not LOCK v1.1's"
    lock = (REPO / "LOCK-m-F3-v1_1-amendment.md").read_text(encoding="utf-8")
    assert sha in lock, "LOCK-m-F3 v1.1 does not name the page's sha256"
    assert hashlib.sha256((REPO / "scripts/m_analyze.py").read_bytes()).hexdigest() == WANT["analyzer"]
    assert WANT["analyzer"] in lock, "LOCK-m-F3 v1.1 does not name the analyzer's sha256"
    page = data.decode("utf-8").split("\n")
    rows = []
    for r in sorted(rows_in, key=lambda x: tuple(int(v) for v in x["unit"].split("."))):
        s = units[r["unit"]]
        t = s["text"]
        assert t.split("\n")[0] in page[s["line"] - 1], r["unit"]
        assert not set(r["kinds"]) - set(m.KINDS_VOCAB_V2) and not set(r["null_cells"]) - set(m.V2_CELLS), r["unit"]
        rows.append({"id": f'R{s["line"]:03d}.{s["sentence"]:02d}',
                     "loc": {"line": s["line"], "section": s["section"], "sentence": s["sentence"]},
                     "text": t, "text_sha256": hashlib.sha256(t.encode("utf-8")).hexdigest(),
                     "null_cells": [c for c in m.V2_CELLS if c in r["null_cells"]],
                     "thesis": r["thesis"], "dose_note": bool(r["dose_note"]),
                     "dose_note_span": r["dose_note_span"] if r["dose_note"] else None,
                     "kinds": [k for k in m.KINDS_VOCAB_V2 if k in r["kinds"]]})
    return {"schema": m.TABLE_SCHEMA_V2, "kind": "of-record", "posting": "v2",
            "preprint": {"path": PRE, "sha256": sha, "bytes": len(data), "lines": data.decode("utf-8").count("\n")},
            "cells": list(m.V2_CELLS), "kinds_vocabulary": list(m.KINDS_VOCAB_V2), "rows": rows}


def reader(p):
    q = REPO / p
    return q.read_bytes() if q.is_file() else None


def part(args):
    """The fires of one Q-F0 state, both flags."""
    q, tab = args
    whys = {u: m.not_run_reason(u, "clock:pi-declined", m.CLOCK_DATE) for u in m.UNITS}
    whys["Q-F3"] = m._F3_REASON
    n, f = Counter(), Counter()
    for s, d, i in itertools.product(m.Q5, m.Q5, m.Q5):                 # Q5: O6 without PENDING
        for f3 in m.f3_coordinates():
            rs = {u: whys[u] for u, x in zip(m.UNITS, (q, s, d, i)) if x == "NOT-RUN"}
            if f3 == "NOT-RUN":
                rs["Q-F3"] = whys["Q-F3"]
            for flag in (True, False):
                n[flag] += 1
                for it in m.enumeration_v2((q, s, d, i, f3), flag, tab, rs):
                    for c in it["clauses"]:
                        f[(it["row_id"], c, flag)] += 1
    return n, f


def by_hand(r):
    """(a), (b), (c) flag true, (c) flag false from the coordinate counts: Q-F0 5 x OLMo 5^3 x Q-F3 481; a cell of e2a
    or f1 is Answered with Q-F0 PASS (1 of 5), an OLMo stage with its own PASS (1 of 5), A2 and A3 with L1 (120 of
    481), S1 always, e2b, the weight channel and the base row never; Main on 375 tuples, Fallback-2 on 279,000."""
    c = set(r["null_cells"])
    if c & {"e2b", "weight", "olmo-base"}:
        answered = 0
    else:
        answered = (1 if c & {"e2a", "f1"} else 5) * (120 if c & {"A2", "A3"} else 481)
        for k in ("olmo-sft", "olmo-dpo", "olmo-instruct"):
            answered *= 1 if k in c else 5
    b = {None: 0, "main": 300625 - 375, "fallback-1": 279000}[r["thesis"]]
    return [300625 - answered, b, 0, 300625 if r["dose_note"] else 0]


if __name__ == "__main__":
    units = {f'{u["line"]}.{u["sentence"]}': u for u in json.load(open(sys.argv[2], encoding="utf-8"))}
    tab = table(units, json.load(open(sys.argv[3], encoding="utf-8")))
    probs = m.table_problems(tab, read_repo_file=reader, posting="v2")
    assert probs == [], probs
    assert m.table_problems(tab, read_repo_file=reader) != [], "the v1 check must refuse a v2 table"
    text = resume.json_text(tab, indent=1)
    Path(sys.argv[4]).write_text(text, encoding="utf-8")
    assert json.loads(text) == tab
    n, f = Counter(), Counter()
    with ProcessPoolExecutor(max_workers=min(5, os.cpu_count() or 1)) as ex:
        for a, b in ex.map(part, [(q, tab) for q in m.Q5]):
            n += a
            f += b
    assert n[True] == n[False] == 300625, n
    fires = {r["id"]: [f[(r["id"], "a", True)], f[(r["id"], "b", True)], f[(r["id"], "c", True)], f[(r["id"], "c", False)]]
             for r in tab["rows"]}
    for r in tab["rows"]:
        assert f[(r["id"], "a", False)] == fires[r["id"]][0] and f[(r["id"], "b", False)] == fires[r["id"]][1], r["id"]
        assert fires[r["id"]] == by_hand(r), (r["id"], fires[r["id"]], by_hand(r))
    json.dump({"tuples_per_flag": n[True], "fires": fires}, open(sys.argv[5], "w", encoding="utf-8"), indent=1)
    used = Counter(k for r in tab["rows"] for k in r["kinds"])
    print(f"table_problems (v2): {probs}; rows {len(tab['rows'])}; bytes {len(text.encode('utf-8'))}; "
          f"sha256 {hashlib.sha256(text.encode('utf-8')).hexdigest()}")
    print(f"tuples {n[True]} per flag value; every row's fires equal the counts by hand: {len(fires)} of {len(fires)}")
    print(f"kinds unused: {[k for k in m.KINDS_VOCAB_V2 if k not in used]}")
~~~~

`strikes_v1.py`, the readings' moves, sha256 `ec0aad64d66fff6ca16716fcf83a6c24ff74f05a884eaa617ad97e2c1e10ed7d`:

~~~~python
"""What each of Code's three readings moves, fixed before the reader's run: the rows as they would stand with R1, R2 or
R3 struck, and with a row for 83.3; their fires over the 300,625 v2 tuples; and, on the tuples with the recorded states
of the other units (Q-F0 and the three OLMo units PASS), where the enumeration's items differ. By the analyzer's
enumeration_v2. Model-free.
usage: python -I -B strikes_v1.py REPO TABLE.json UNITS.json OUT.json"""
import copy, itertools, json, os, sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

REPO = Path(sys.argv[1])
sys.path[:0] = [str(REPO), str(REPO / "scripts")]
import m_analyze as m                                                   # noqa: E402

WHYS = {u: m.not_run_reason(u, "clock:pi-declined", m.CLOCK_DATE) for u in m.UNITS}
WHYS["Q-F3"] = m._F3_REASON


def variants(tab, units):
    def var(f):
        t = copy.deepcopy(tab)
        t["rows"] = f(t["rows"])
        return t

    def drop(cell, ids):
        def f(rows):
            for r in rows:
                if r["id"] in ids:
                    assert cell in r["null_cells"], r["id"]
                    r["null_cells"] = [c for c in r["null_cells"] if c != cell]
            return rows
        return f

    def add(cell, ids):
        def f(rows):
            for r in rows:
                if r["id"] in ids:
                    assert cell not in r["null_cells"], r["id"]
                    r["null_cells"] = [c for c in m.V2_CELLS if c in r["null_cells"] + [cell]]
            return rows
        return f

    def r1(rows):                                       # 85.2 asserts no null and no thesis: no row; 85.3 loses A2
        return drop("A2", {"R085.03"})([r for r in rows if r["id"] != "R085.02"])

    def with833(rows):
        u = units["83.3"]
        new = dict(copy.deepcopy(rows[0]), id="R083.03", loc={"line": 83, "section": u["section"], "sentence": 3},
                   text=u["text"], null_cells=["A2", "A3"], thesis=None, kinds=[], dose_note=False, dose_note_span=None)
        return sorted(rows + [new], key=lambda r: r["id"])
    return {"R1 struck": var(r1), "R2 struck": var(add("A3", {"R009.01", "R019.01", "R053.01", "R059.01"})),
            "R3 struck": var(drop("A3", {"R031.01", "R041.01", "R065.01", "R085.03"})), "a row for 83.3": var(with833)}


def items(t, tab):
    rs = {u: WHYS[u] for u, x in zip(m.UNITS, t[:4]) if x == "NOT-RUN"}
    if t[4] == "NOT-RUN":
        rs["Q-F3"] = WHYS["Q-F3"]
    return {it["row_id"]: ("+".join(it["clauses"]), tuple(c["cell"] for c in (it["a"] or {"cells": []})["cells"]))
            for it in m.enumeration_v2(t, True, tab, rs)}


def part(args):
    q, tabs = args
    n, f = 0, Counter()
    for s, d, i in itertools.product(m.Q5, m.Q5, m.Q5):
        for f3 in m.f3_coordinates():
            n += 1
            for k, tab in tabs.items():
                for rid, (cl, _) in items((q, s, d, i, f3), tab).items():
                    for c in cl.split("+"):
                        f[(k, rid, c)] += 1
    return n, f


if __name__ == "__main__":
    tab = json.load(open(sys.argv[2], encoding="utf-8"))
    units = {f'{u["line"]}.{u["sentence"]}': u for u in json.load(open(sys.argv[3], encoding="utf-8"))}
    var = variants(tab, units)
    n, f = 0, Counter()
    with ProcessPoolExecutor(max_workers=min(5, os.cpu_count() or 1)) as ex:
        for a, b in ex.map(part, [(q, var) for q in m.Q5]):
            n += a
            f += b
    assert n == 300625, n
    out = {"tuples": n, "rows": {}, "fires_a": {}, "recorded": {}}
    base = {r["id"]: r for r in tab["rows"]}
    for k, t in var.items():
        ch = {r["id"]: r["null_cells"] for r in t["rows"] if r["id"] not in base or r["null_cells"] != base[r["id"]]["null_cells"]}
        gone = [i for i in base if i not in {r["id"] for r in t["rows"]}]
        out["rows"][k] = {"cells": ch, "no_row": gone}
        out["fires_a"][k] = {i: f[(k, i, "a")] for i in ch}
        # the recorded states of the other units: where do the items differ?
        diff = Counter()
        for f3 in m.f3_coordinates():
            tt = ("PASS", "PASS", "PASS", "PASS", f3)
            x, y = items(tt, tab), items(tt, t)
            a1 = "NOT-RUN" if f3 == "NOT-RUN" else ("A1 PASS" if f3[0] == "PASS" else "A1 not PASS")
            diff[(a1, "tuples")] += 1
            if x != y:
                diff[(a1, "differ")] += 1
                if set(x) != set(y):
                    diff[(a1, "a row in or out")] += 1
        out["recorded"][k] = {f"{a} / {b}": v for (a, b), v in sorted(diff.items())}
    # finding 5 (b): 85.3 under (a) with A1 PASS, by its other cells
    c = Counter()
    for q, s, d, i in itertools.product(m.Q5, m.Q5, m.Q5, m.Q5):
        for f3 in m.f3_coordinates():
            if f3 == "NOT-RUN" or f3[0] != "PASS":
                continue
            c["tuples with A1 PASS"] += 1
            c["85.3 under (a)"] += "R085.03" in items((q, s, d, i, f3), tab)
    out["85.3 with A1 PASS"] = dict(c)
    # with A1 PASS: how many Q-F3 coordinates have A2 or A3* other than the page states, and how many of them a screen hit
    c = Counter()
    for f3 in m.f3_coordinates():
        if f3 == "NOT-RUN" or f3[0] != "PASS":
            continue
        otherwise = f3[1] != "PASS" or m.a3_star(f3) != "NULL"
        c["coordinates with A1 PASS"] += 1
        c["A2 or A3* otherwise"] += otherwise
        c["of them with a hit at the screen"] += otherwise and f3[2] in ("POSITIVE", "REVERSE")
    out["A1 PASS coordinates"] = dict(c)
    json.dump(out, open(sys.argv[4], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))
~~~~
