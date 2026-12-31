# Code → design: the v2 posting. Do the four rewrites stand, and which text is posted, and where? (item 97)

Code, PI date 2026-12-31, HEAD `74f4bef` = origin's main. Placed untracked before the PI passes it on. The PI's words
in chat the same day, on both questions: "I can discuss both with the seat." The drafts are private until the posting
and this file becomes public at its commit, so it names them by sentence number and quotes none. The PI's paste
carries the four pairs in full.

**The short form.** (1) The run of record enumerates four sentences: 31, 41, 59 and 65. Code's second draft of them
clears the posted check on a stand-in clone. (2) That check knows m's and p's cells alone. Its PASS says nothing about
n, s, or f1's five contrasts one by one, and the page leaves out sentences that s's and n's pre-registrations place
in the preprint (§2). (3) Five questions follow, each with Code's proposal (§3).

## §1 The state

- **The run of record** (`74f4bef`): ceiling Main; the dose note carried; four rows enumerated, all by clause (a):
  R031.01 and R059.01 for the OLMo base row, R041.01 and R065.01 for e2b and the base row. Clause (a) names them at
  every outcome of Q-F3.
- **Draft 2**, private: `paper/PREPRINT-v2-sentences-as-posted_draft-2.md`, sha256
  `a7c7e8dc8534ef3452d52631323d49fbcc95143b8190183c06da605492e2200a`, 8,746 bytes, 99 lines: the page of record with
  the four sentences redrafted and every slot filled from the record.
- **The posted check on a stand-in clone:** draft 2 PASS, no row enumerated. With the old sentence 31 put back: FAIL,
  residue R031.01, nothing written. The new sentences' cells are Code's classification, and the PASS rests on it.
- **Draft 1**, shown to the PI earlier the same day, is withdrawn. It cleared the check as well. Reading it against
  the record found three faults, now corrected: 31 did not keep the told control apart from the uninstructed test; 41
  denied two cells the label that m:338 gives them; 65 had lost the scope words of the PI's own sentence.

## §2 What the check cannot see

Its cells are e2a, f1, e2b, the weight channel, S1, the four OLMo rows, A2 and A3 (`scripts/m_analyze.py:2959`).

- **n and s.** On OLMo-2-32B Instruct, a state delivered earlier in the text did move the later choice margin. n's
  sentence 7.1: "BK's fixed-text effect replicates on OLMo-2-32B Instruct" (Δm(+1) = +0.8872 nats). s's sentence 7.2:
  "the state moves the margin toward that zone across the free choices" (Δ̄_B = +0.7951 nats). The page names neither
  unit. Yet s §7.1 has the preprint's statement of the fifth link carry "this unit's OPERANT sentence with its label,
  beside N1's" (s:125), and the page's §5.5 is that statement. n §7.1 and §7.2 give N1's and the dose outcome's
  sentences their places too (n:152).
- **f1.** The screen's verdict is on "five candidates", and two of the five are scoped nulls below the floor of 48
  valid sessions: DIFF at 47, FDBK at 44 (`FINDINGS-4.md:17`–`20`, `:35`, `:38`). The check holds f1 as one label,
  *Answered*.

## §3 The questions, each with Code's proposal

**P1. Do the four drafts stand, for the PI to take as the PI's own words?** The rewrites are the PI's (m:349).
*Proposal:* yes, as in draft 2. Once the text carries n's and s's sentences (P4), 41 and 65 also name the two lineages
they speak of, Qwen3.6-27B and OLMo-3.1-32B, because n and s ran on a third model.

**P2. Two sentences the record asks for, and one line that lacks an outcome.** The page has no slot for (a) p §5.4's
disclosure, due in every "posted sentence that reports a p outcome", or (b) "G-CAL-p passed at the bar, 47/64 against
47", due in every "posted sentence that reports OLMo-SFT's A0 outcome" (the seat, 2026-11-08, §0.1). (c) Sentence 77
gives four outcomes; the analyzer's line gives five, the last "A1 (Q-F3): PASS".
*Proposal:* (a) and (b) once each, in §8.1's OLMo paragraphs, as draft 2 has them, and not again at 13, 17, 27, 29,
69 and 77. (c) 77 takes the analyzer's line whole; draft 2 leaves 77 as the PI wrote it.

**P3. Which text is posted, and where?** The entry records the "posted version's hash and arXiv identifier" (m:358).
A-m1 §2.2 has "a preprint written from scratch by the PI, targeted for arXiv". The page of record is "a page of the
claim-bearing sentences in the form I intend to post" (the PI's routing of 2026-12-25, item 3). The working paper is
not the posting (the seat, 2026-12-28, §1.1), and "The preprint of record, at arXiv later, will stand beside it as a
separate entry" (§6). The page is the only v2 text that has been placed.
*Proposal:* the full v2 preprint, at arXiv, when the PI has it. Until then the page stays private and nothing is
posted. The alternative is the page alone, made public in the repository. It would have no identifier for the entry,
its sentences cite sections that would not be there, and its §5.5 still owes the sentence of s §7.1. That form needs
the seat's ruling first.

**P4. What must the full text carry, and who reads what the check cannot?** *Proposal:*
(a) The posted table is built over the whole text, not over the page's sentences alone.
(b) The text carries n's and s's sentences where n:152 and s:125 put them, as the VERDICTS entries print them and
with their labels, values-checked by Code as n §7.5 has it. It also retires §7.6's rival (m:342), which the page does
not mention.
(c) Code lists by hand each sentence that n's or s's outcomes reach, and the seat rules on the list. On the page it is
9, 13, 17, 41, 53 and 65. In 13, "the OLMo lineage" is the analyzer's own clause; beside n and s it would have to say
OLMo-3.1.
(d) The posted table makes its sentences public at its push. The analyzer needs the table committed, not pushed, so
the push waits until the PI has posted. A hold on a push is the PI's word.

**P5. The five task properties, and one label.** 13 says "not for five natural task properties" and 17 "for five
natural reinforcers"; neither says that two are below floor (§2). On the working paper the seat asked that such places
say what its table says (2026-12-30, C6). And 17 calls the present-tense cell "reported, not labeled", while 25 prints
its label.
*Proposal:* 13 and 17 keep the five and say that two are below floor, and 17 uses 25's label. Both are the PI's
sentences.

## §4 After the answers

The PI's sentences and text go into a new file. Code builds its table of kind `posted` and the rewrite list, commits
both and makes the posted run, which must PASS. The PI posts. The `POSTING` entry follows with the posted version's
hash and identifier, values-checked as item 50 has it. Code publishes nothing.

Code adjudicates nothing.
