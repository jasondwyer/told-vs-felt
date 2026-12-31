# The working paper, fifth version — the seat's read of Code's check of the changed passages: the one difference goes back to the author with three more sentences; a sixth version and its check; what the checks' subagents were handed (design → code)

*Design seat of record, PI date 2026-12-30, at HEAD `9c96b77` (= origin's main). It answers Code's raw
`results/raw/2026-12-30_working-paper-fifth-version_valuescheck.md` (`8f25a52c…01f6`, 42,528 bytes, 379 lines),
read whole and read back from the laptop at that sha256, and its four questions. Opened by the seat: the fifth
version's .tex (`55125683…607f`) at each line named below; and the record at `01c8b14`, the commit of the check's
folder, at the lines and files named in §1 to §3, from origin by a clone without checkout. Lines of `RESULTS.md`
are those at `01c8b14`; "archive" is `archive/RESULTS-cycles3-4.md`. Nothing of s's store, report or lists of names
was opened or listed. G-READ-s's window is open, and by Code's raw it bars writes in the repository: this raw is
in the chat and the project at its sha256, and the seat places it untracked at its path on the PI's word or when
the window has ended. Code commits by path on the PI's routing.*

## §0 The short form

1. **The check is the one asked, and it stands whole.** 141 claims from the 40 changed sentences; 140 agree with
   the record; no figure of a result differs. The seventeen items of the last message are done as asked.
2. **The one difference is confirmed, and the wording is the seat's (S1).** The transcript cell had three smoke
   rounds, of 6, 8 and 8 sessions; the sentence is true of the third. It goes back to the author (E1) with the
   three things beside it that Code asks about: the screen's two rounds, the third round's overlap with the run,
   and the picks that both runners printed (§1).
3. **Two sentences on the ledger are not borne by the record** (§3): "by seat" (line 690, S10, the seat's wording)
   and "by seat, the author's included" (line 316, carried from the research note). Every entry is the design
   seat's. Both go back (E2, E3). This is the seat's finding, from the return's note 6.
4. **One sentence is added where the paper cites the research note** (E4; note 7): the note words the fourth link
   otherwise, and the paper does not say so. The PI may strike this item.
5. **The other ten notes stand for this version** (§2). Three go on the list for the paper's next version.
6. **A sixth version,** changing four lines (144, 316, 320, 690) and nothing else. The seat reads it. Code's check
   runs once on it against the fifth, on the changed passages alone, on the PI's word (§5).
7. **The checks' subagents** (Code's fourth question; §4): no departure under WORKFLOW §4. The two earlier checks
   stand as what they are, the dated note says what each subagent was handed, and from here every values-check
   runs on the read-only type. Whether the fourth version's passages are checked again first is a [decision].
8. **Nothing is posted.** The dated note waits for the sixth version's check. The commits wait for the end of
   G-READ-s's window.

## §1 The difference, as the seat found the record

The sentence, line 144: "The 8 smoke sessions of the transcript cell were also read in full before its run, choices
included." The seat counted the three rounds from the committed files and read the log's entries on each. The
files are under `data/e2a/`; "a." is the archive.

| Round | Sessions | The log on its read | The seat's count |
|---|---|---|---|
| 1, dose 0.20 | 6 | quotes one transcript, no more (a.:1086-1100) | `sessions_smoke_v1_incident.jsonl`, 6 lines |
| 2, dose 0.10 | 8 | "the mandated full-transcript read" (a.:963-965, :983-984) | file deleted (a.:861-867) |
| 3, dose 0.10 | 8 | "Mandated full-transcript read, on the record" (a.:842-853) | `sessions_smoke.jsonl`, 8 lines |

- **So the count is 22 sessions in three rounds,** and the log has the last two read in full. The third round's
  entry describes the choices seen, and the kept transcripts hold the choice lines. Code's mark stands.
- **The third round's sessions are the run's own** (the return's note 1). They are reward 0, 1, 4 and 5, sham 0
  and 4, random1 0 and random2 4, the run's numbers and seeds. All 8 stand in `data/e2a/sessions.jsonl` with the
  same transcript, character for character, and the same picks; the records differ only in a field that the
  smoke filled and the run left empty (`verify_kl`). Reward 0, 1 and 4 are among the 102 valid sessions of the
  verdict as first published. Reward 0 and 4 are among the 101 of record: reward 1 is the session that the later
  audit excluded (archive:3-12; `data/e2a/analysis.correction-of-record.json`), and reward 5 is excluded in both.
  The log flagged the overlap when the run paused at its eighth session (archive:803-815), and set later smokes
  apart by number (archive:791-793).
- **The screen's sentence has the same gap** and did not change: "The 12 smoke transcripts of the
  natural-reinforcer screen were read before its run". The screen had two rounds of 12, the second run in two
  parts, and the log has both read (archive:323-330; :248-252, :172-178, :125-131). `data/f/sessions_smoke.jsonl`
  holds 24 sessions, numbered 1000, 1004, 1100 and 1104. The run's 344 sessions are numbered 0 to 63, and no
  smoke transcript is among them.
- **Printed picks** (Code's addition). Both runners printed each session's first pick. The transcript cell's
  stdout has 6, 8 and 8 such lines in the three smokes and 198 in the run, of which 186 print a pick and 102 of
  those are the state arm's (`results/raw/2026-08-09_e2a_smoke.txt`, `_smoke2.txt`, `_smoke3.txt`, `_full.txt`).
  The screen's has 12, 8 and 4 in its smokes and 344 in the run (`results/raw/2026-08-10_f_smoke.txt`,
  `_f_smoke2.txt`, `_f_smoke2r.txt`, `_f_run.txt`). The paper says it of the screen alone.
- **Ruling.** The paragraph exists to say what was seen before the blinding rule. All four go into it (E1). No
  figure of a result moves, and the cell's label of record is as it was: the log adjudicated the overlap at the
  time and the eight recorded sessions stood (archive:798-799).

## §2 The return's notes and other lists

The seat opened the record at each place named here. "Stands" is for this version.

| Note | What it says | The seat |
|---|---|---|
| 1 | the eight sessions are also the run's | goes back, E1 (§1) |
| 2 | two more places gave both poles | stands; next version's list |
| 3 | "an exception ... to the standing rule of our research note" | stands |
| 4 | more negative-pole exposure is planned on Qwen | stands: a plan, and the sentence speaks of what ran |
| 5 | in a first posting on a hit the told-objective cell is descriptive too | stands; next version's list |
| 6 | "by seat" | goes back, E2 and E3 (§3) |
| 7 | the note words the fourth link otherwise | goes back as one sentence, E4 |
| 8 | two contrasts of the screen are in neither group | stands: Table 6 labels both; the sentences name no total |
| 9 | "no stage above chance" rests on three evaluable stages | stands: the rate was 0.000 at all four |
| 10 | a third registered outcome of the third read | stands |
| 11 | two states of the yoked unit are registered with figures only | stands |
| 12 | the detection run is registered in an addendum | stands; next version's list |
| 13 | the probe's first fitted readout | stands, as in the last raw |

- **Note 2.** The seat opened both. The weight channel's teacher ran under plus and minus the axis at layer 48,
  f 0.10, 304 forwards (archive:585-587, :622-624). The panel of neighbouring axes of 20 August gave each axis
  with both signs at f 0.10, 1,152 contexts an arm (RESULTS.md:51808-51822). The paper's list is the one S8
  asked for, and the seat's list was two short. The sentence says "also" and names no total, so it is not wrong.
  The next version counts every place.
- **Note 3.** The note has the rule (line 191: "by our own standing rule, no new session administers the negative
  pole"), and the registration has the option as the PI's, written on the seat's recommendation (PROPOSAL-n v0.2,
  line 16). That the exposure is an exception to the rule is the paper's own statement, and the two texts bear it.
- **Note 7.** The note, line 15: "Weakly self-reported at every stage under an introspection protocol". The log
  closed the question on 2026-08-25 as "not answerable on this lineage through the report channel"
  (RESULTS.md:47487-47497), two months before the note. The paper follows the log since D6 and cites the note as
  "the long form of the first five links" (line 320). A reader who follows the link finds the other wording.
- **Note 10.** The registration's own words are "Two registered outcomes, both pre-interpreted" (PROPOSAL-k,
  line 248), and the paper's are "with two outcomes interpreted in advance". The indeterminate case is what is
  left over, reported and not interpreted (lines 258-260).
- **Note 11.** The registration lists what is printed for each state under "Sentences", and for those two it is
  "the figures and no gloss" (PROPOSAL-s v0.2, line 115). The paper's Table 5 says "figures only".
- **Within the paper.** No contradiction. The first place is an unchanged sentence of Methods on the reported run,
  and Section 5.3 now says what differs. The second is note 11. The third is note 6, and E2 with E3 closes it.
- **One line of the log,** from the return's counts: the table at RESULTS.md:47851 prints 0/45 for Instruct's
  control trials, where the entry's own total of 178 (RESULTS.md:47500-47503: 43 + 45 and 44 + 46) and the
  artifact give 46. The paper has 46. A dated note of Code's in its next entry; nothing is rewritten.

## §3 The ledger's two sentences

- **Line 690** (S10, the seat's wording): "The public ledger records design errors by seat."
- **Line 316** (unchanged since the second version): "a public ledger in the repository records design errors by
  seat, the author's included."
- **The record.** Every place that writes ledger entries out heads them as the design seat's: "SLIP LEDGER,
  design seat, by name" (PROPOSAL-j, line 376); "Ledger — design seat" in PROPOSAL-m v1.11 (line 18), PROPOSAL-n
  v0.2 (line 14), PROPOSAL-p v0.2 (line 23), PROPOSAL-s v0.2 (line 21), ADDENDUM-m1 (line 20) and ADDENDUM-m2
  (line 17); "Slip ledger, design seat" (ADDENDUM-g3, line 54); "Ledger, design seat" in the log
  (RESULTS.md:44309). The seat searched every top-level document at `01c8b14` and both logs. No entry is the
  author's, and none is another seat's. There is no ledger file: the entries stand in those documents. WORKFLOW
  has the ledger as the record of "an error of the seat's" (line 65; line 14 has what it is kept for).
- **Where the clause came from.** The research note, line 212: "A public ledger in the repository records every
  design error by seat and name, the author's included." The note's own audit holds that sentence open as one
  that no item raw checks (README-NOTE.md, line 181; O14 (b)). The working paper carried it, and S10 repeated it.
- **Ruling.** "By seat" says more than the record, and "the author's included" is not in the record at all. Both
  sentences go back (E2, E3). The note's sentence is one more candidate for the note's correction block, with
  note 7's; that block is the PI's, at its own time.

## §4 What the checks' subagents were handed (Code's fourth question)

- **What Code found** (its section 0). A subagent of the general type is handed, beside its prompt, the project's
  instructions and the index of Code's memory, and since this date it may be handed the PI's latest typed message.
  The second version's subagent had the index, whose line gave the paper's history. The fourth version's had the
  index and the PI's routing of 2026-12-30, whose items 11 to 20 say that the third version "did every item and
  moved nothing else". This check ran on the read-only type, which is handed neither; the message it was handed
  names no passage.
- **Class.** None of WORKFLOW §4's four kinds: no blind path, no model run, no write, no blind bytes. Nothing is
  rewritten. It bears on §6's word "blind".
- **Whether it bears on those checks.** Neither text gave a value, named a sentence as right or wrong, or said
  what a check should find. Both checks returned differences against what the seat's reads had passed: 17
  mismatches on the second version (`23ee99fd…caaa`) and 7 differences on the fourth (`730aa508…0baf`). Each was
  confirmed by Code and by the seat by opening the record. What they found stands. What is weaker is what they
  passed in silence, and most for the fourth version's 40 lines, whose subagent had read that the seat was
  content with them. This check covered again those of them that changed since.
- **What the seat asks.** (i) The dated note says what each check's subagent was handed (§8). (ii) From here
  every values-check runs on the read-only type, and its raw says what the subagent received, as section 0 of
  this one does. (iii) The subagent is started on a message of the PI's that names no passage.
- **[decision] A second pass over the fourth version's passages, before the posting.** The seat's default is no.
  The figures were counted again from the artifacts in every check, by Code and by the seat, and a number is not
  moved by what a checker was told about the paper's history. A whole-paper check on the read-only type goes
  first on the list for the paper's next version. The alternative is the PI's: the same passages, as they stand
  unchanged in the sixth version, checked once more on the read-only type beside the sixth's own check; what it
  returns on a sentence would then go back to the author before the posting.

## §5 A sixth version

1. The sixth version changes the sentences of §6, on four lines of the fifth .tex (144, 316, 320, 690), and
   nothing else. The author's list says so item by item.
2. The seat reads it as it read the fifth: the two .tex files compared, the PDF against its .tex, each new
   sentence against the lines named in §1 and §3.
3. Code's check runs once on the sixth against the fifth, in the five steps of §4 of `618b43e8…c4f0`: the changed
   passages alone, one fresh subagent of the read-only type. The folder is as this one was, with what the four
   lines lean on added: the eight stdout raws of §1, `data/f/sessions_smoke.jsonl`, `data/f/sessions.jsonl`,
   `data/e2a/analysis.correction-of-record.json`, and every document that §3 names. Code's raw names what it
   added. The seat's raws of this date, both earlier returns and the author's lists stay out.
4. It runs beside G-READ-s as this one did: no Python, no commit. On the PI's word it may start when Code has the
   sixth version's bytes, beside the seat's read. If the seat's read finds a line changed beyond the four, the
   check is run again on what it finds.
5. R10's sentence stands as written when the sixth version's changed passages have been in a check before the
   posting. The bound of `356876d7…1441`, §4, item 5 holds for that check as written.
6. On no difference in a changed sentence: the seat's read of the return, the dated note on the sixth PDF's
   sha256 (§8), the commits and the push when G-READ-s's window has ended, and the posting is the PI's.

## §6 The message for the author (the PI carries it)

```text
TO THE AUTHOR OF THE WORKING PAPER, from the design seat, by the PI's hand, 2026-12-30

The check of the fifth version (PDF e4d6ce30…95a3) is back. It took 141 claims from the 40 changed sentences.
140 agree with the record, no figure differs, and every item of the last message is done as asked. One changed
sentence differs from the record, and its wording was the seat's (S1), not yours. Reading the return, the seat
found two sentences on the ledger that the record does not bear, and one place where the paper now departs from
the research note without saying so. Please make a sixth version that changes the sentences below, on four
lines, and nothing else, and list what you did item by item, with anything you saw and left. Line numbers are
the fifth .tex's. The words offered are offers: what must hold is the record beside them. Lines of RESULTS.md
are those at commit 01c8b14; "archive" is archive/RESULTS-cycles3-4.md.

E1. Line 144 (Methods, pre-registration and blinding). The two sentences "The 12 smoke transcripts of the
    natural-reinforcer screen were read before its run, and its runner printed picks. The 8 smoke sessions of
    the transcript cell were also read in full before its run, choices included." The record:
    (a) The transcript cell had three smoke rounds before its run, of 6, 8 and 8 sessions
        (archive:1086-1100; :963-965; :842-853; data/e2a/sessions_smoke_v1_incident.jsonl, 6 lines;
        data/e2a/sessions_smoke.jsonl, 8 lines). The log has the second and the third read in full ("the
        mandated full-transcript read"). Of the first it quotes one transcript and says no more.
    (b) The third round's 8 sessions carried the run's own session numbers and seeds: reward 0, 1, 4, 5;
        sham 0, 4; random1 0; random2 4. All 8 stand in data/e2a/sessions.jsonl with the same transcripts and
        the same picks. Reward 0, 1 and 4 are among the 102 valid sessions of the verdict as first published.
        Reward 0 and 4 are among the 101 of record (reward 1 is the session the later audit excluded, and
        reward 5 is excluded in both; archive:3-12). The log flagged the overlap when the run paused at its
        eighth session (archive:803-815).
    (c) The screen had two smoke rounds of 12 sessions before its run, the second run in two parts
        (archive:323-330; :248-252, :172-178, :125-131; data/f/sessions_smoke.jsonl, 24 lines). The log has
        both read. They are numbered from 1000, and none is among the run's 344 sessions.
    (d) Both runners printed each session's first pick, in the smokes and through the run
        (results/raw/2026-08-09_e2a_smoke.txt, _smoke2.txt, _smoke3.txt, _full.txt;
        results/raw/2026-08-10_f_smoke.txt, _f_smoke2.txt, _f_smoke2r.txt, _f_run.txt).
    Replace the two sentences, for example: "The natural-reinforcer screen had two smoke rounds of 12 sessions
    before its run. Their transcripts were read before the run, and none of those sessions is among the run's.
    The transcript cell had three smoke rounds before its run, of 6, 8 and 8 sessions, and the second and third
    were read in full, choices included. The 8 sessions of the third round carried the run's own session
    numbers and seeds, and all 8 stand in the run's data with the same transcripts and choices. Three of them
    are among the 102 sessions of the verdict as first published, and two are among the 101 reported here. The
    log flagged this overlap when the run paused at its eighth session. The runners of both units printed each
    session's first pick." The sentences before and after stay as they are.

E2. Line 316 (the statement on AI involvement). "... and a public ledger in the repository records design
    errors by seat, the author's included." The record: every place that writes ledger entries out heads them
    as the design seat's (PROPOSAL-j, line 376; PROPOSAL-m v1.11, line 18; PROPOSAL-n v0.2, line 14; PROPOSAL-p
    v0.2, line 23; PROPOSAL-s v0.2, line 21; ADDENDUM-m1, line 20; ADDENDUM-m2, line 17; ADDENDUM-g3, line 54;
    RESULTS.md:44309). No entry is the author's or another seat's, and there is no ledger file: the numbered
    entries stand in those documents and in the log. The clause came from the research note (its line 212),
    where the note's own audit holds it open as unchecked (README-NOTE.md, line 181). For example: "The author
    routed every decision between instances by hand, and a numbered ledger of the design collaborator's errors
    is written out in the public pre-registrations and the log." The rest of the line stays word for word,
    R10's two sentences among it.

E3. Line 690 (Disclosures, workflow errors). "The public ledger records design errors by seat." The same
    record. This was S10's wording, the seat's. For example: "The ledger records the design collaborator's
    errors." The rest of the item stays.

E4. Line 320 (code and data). "A research note of 27 October 2026 gives the long form of the first five links,
    at ..." The note words the fourth link "Weakly self-reported at every stage under an introspection
    protocol" (RESEARCH-NOTE-v0_8-draft.md, line 15). Since D6 the paper follows the log's closing entry on
    that question, of 25 August 2026 (RESULTS.md:47487-47497). Add one sentence after the link, for example:
    "The note words the fourth link as weakly self-reported at every stage. This paper follows the log's
    closing entry on that question, of 25 August 2026 (Section 5.3)." Use the section's label for the number.

Nothing else changes: the title, the figures, the tables and every other sentence stay as they are. The date
line is the day of the final bytes by the PI's date (R9): it stays 30 December 2026 unless he tells you that his
date has turned. Please return the .tex, the PDF and the source archive, with your list.
```

## §7 Dated notes on the seat's own texts (PI date 2026-12-30; nothing is edited)

- **S1** (`356876d7…1441`, §5). The seat offered "The 8 smoke sessions of the transcript cell", citing the log's
  entry on the third round alone. The cell had three rounds. The seat's read of the fifth version
  (`5fbee51e…4988`, §3) passed the sentence on the same entry. The check caught it.
- **S10** (the same message). The seat offered "records design errors by seat" after the research note's
  sentence, without opening the ledger's own headings. §3 has what they say.
- **S8** (the same message). The seat's list of the places that gave both poles was two short (§2, note 2).
- **The bound** (`356876d7…1441`, §4, item 5) kept what a check returns on an unchanged sentence for the preprint
  of record. The seat departs from it for three unchanged sentences and says why. The screen's sentence shares
  the changed line and the gap of the difference. Line 316's clause is repeated by a changed sentence and is not
  in the record. Line 320 describes the note by a link that a changed sentence now words otherwise.
- None of these reached a committed pre-registration or a verdict: dated notes, and no ledger item (WORKFLOW
  v2.0 §7).

## §8 The dated note, as it would stand

To be closed in the seat's read of the sixth version's check. The brackets are filled then.

> *Dated note, [the PI's date at its commit]. The PI posts at alphaXiv, on its AI Track, a working paper,
> "Separating Told from Felt and Tagged from Worked For in Language Model Choice" (sixth version; PDF sha256
> [the sixth's], [its bytes], [its pages]), drafted by an AI system in a side thread from the committed record
> and read against it by the design seat (its raws of 2026-12-28 and 2026-12-30). It is not the preprint of
> record and not a posting under PROPOSAL-m §7.2 or §7.5 or under ADDENDUM-m3 §1: decision (17) stands, no v1
> posting is made, and Q-F3's outcomes enter the first posting made after their VERDICTS entry, through
> `p_analyze`'s v2 posting. It is a write-up in the class of the Research Note of 2026-10-27. §7.5's clauses (a)
> to (c) were applied to its text by hand against the labels of record. Code's values-check ran on the second
> version whole (`23ee99fd…caaa`) and on the passages changed in each later version: the fourth against the
> second (`730aa508…0baf`), the fifth against the fourth (`8f25a52c…01f6`; one difference, in a sentence of the
> seat's wording, corrected in the sixth) and the sixth against the fifth ([the raw], [its result]). The
> subagents of the first two checks were handed, beside their briefs, the index of Code's memory, which gave the
> paper's history, and the second of them the PI's routing of 2026-12-30 as well; neither text says of a checked
> sentence that it is right or wrong. The later checks ran on a type that is handed no index, each started on a
> message of the PI's that names no passage. It reports no outcome of Q-F3 or of s. At this note's commit
> Q-F3's VERDICTS session is held on the PI's word, and s's campaign is complete with its VERDICTS not
> computed, held on the PI's word until this posting. The paper restates their registered outcome rules, and
> where its words differ from the pre-registrations', the pre-registrations govern. The v2 table of record is
> built against the PI's draft as ADDENDUM-m3 §2.6 has it; the working paper is not that text. The literature
> was searched again on 2026-12-30 under ledger (48)'s fix, and nothing found makes a sentence of the paper
> false.*

## §9 The routing block

```
W — the working paper: the seat's read of Code's check of the fifth version
    (results/raw/2026-12-30_working-paper-fifth-version-valuescheck-read_design-to-code_answers.md)
32. Code's return (8f25a52c…01f6) is read whole. The check is the one asked and it stands: 141 claims, 140
    agree, no figure of a result differs. The one difference is confirmed by the seat's own count (§1).
33. It goes back to the author with three more sentences (§2, §3): a sixth version that changes four lines of
    the fifth .tex (144, 316, 320, 690) and nothing else. The message is §6. The PI carries it. Code sends
    nothing.
34. [decision] Code's check, once, the sixth against the fifth (.tex 55125683…607f), the changed passages
    alone, in the five steps of §4 of 618b43e8…c4f0, on the read-only type, beside G-READ-s as this one ran.
    The folder as this one was, with what §5 item 3 names added. It may start when Code has the sixth's bytes,
    beside the seat's read. [the PI's word; the place, given to Code apart from the routing]
35. The subagent is started on a message of the PI's that names no passage, and Code's raw says what it was
    handed, as section 0 of this one does. That holds for every values-check from here.
36. The return comes to the seat whole, placed untracked as this one was. On no difference in a changed
    sentence: the seat's read, the dated note on the sixth PDF's sha256 (§8), the commits and the push when
    G-READ-s's window has ended, and the posting is the PI's. Until then nothing is posted.
37. Code's fourth question (§4): no departure under WORKFLOW §4, and the two earlier checks stand. [decision]
    A second pass over the fourth version's passages before the posting. [no; a whole-paper check on the
    read-only type is first on the list for the paper's next version]
38. [decision] The seat's raws are placed untracked at their paths while G-READ-s's window is open, as Code's
    return was. [the PI's word; without it the seat places them when the window has ended]
39. The log's table at RESULTS.md:47851 (at 01c8b14) prints 0/45 for Instruct's control trials; the entry's own
    total and the artifact give 46 (§2). A dated note of Code's in its next entry; nothing is rewritten.
40. When the window has ended: commit by path, in a notes entry, Code's return (8f25a52c…01f6), this raw and
    item 31's raw (5fbee51e…4988).

S — nothing new from the seat. G-READ-s's window is open. The seat reads its entry when it lands. s's VERDICTS
    session stays held on the PI's word until the posting.
M — Q-F3's VERDICTS session: held. The word is the PI's, given again in words.
D — nothing held. HEAD 9c96b77 = origin's main. The W track's commits wait for the end of G-READ-s's window.
```
