# s step 12 — G-READ-s's tool: readings R1 to R21 and questions 1 to 4 ruled. The two lists become the command's arguments, so the tool's bytes are final before the close; its commit no longer waits for the close (design → code)

*Design seat of record, PI date 2026-12-29, at HEAD `01c8b14` (= origin's main). It answers n-build's block
`results/raw/2026-12-29_s-gread-tool-readings_code-to-design.md` (`84de6a9d…7755`, 215 lines) and its addition 1
(`61905a62…5aeb`, 48 lines), both untracked, under term 4 of the seat's Q4 (its raw `c04fa591…2a05`, §5). Read
over the file bridge, each at the sha256 the block gives: both blocks whole; PROPOSAL-s v0.2 line 84 and §5's
first paragraph; ADDENDUM-n1 §6.2 to §6.4; `LOCK-s.md` K8 (L:2428–2432); the analyzer (`ffac183f…3176`) at the
lines cited; the s package (digest `4c9baf41…e6a4`), `schema.py` and `records.py`; k's classifier, n's probe and
`discrim.py`; `.gitignore`:448–452; set v3's note §6 (`c72f18ff…7a70`). Run by the seat, model-free, in its own
workspace on synthetic rows: k's classifier through n's `layer_auc`, from the three files' committed bytes (§2).
Nothing blind was listed, opened, hashed or named. Set before sitting 3's start: at this read the box is stopped
and `results/raw/` holds no record of a launch. Placed untracked; Code commits by path on the PI's routing.*

## §0 The short form

- **Questions.** 1: the shuffles run, as A-n1 §6.3 has them. 2: a non-finite read is left out pair by pair. 3: the
  second form, the two lists as the command's arguments, by path and sha256. 4: two sessions.
- **Readings.** R1 to R21 stand as built, with question 3's change to R5 and R12, and four terms (§4). R21 stands
  as built: the hold on deletions is the M routing's and does not reach it.
- **What question 3 buys.** Nothing of the tool changes after the close. Its bytes are final when the build is
  done, and its commit no longer waits for the close (§4, term 2).
- **No edge form can move a sentence.** G-READ-s's state enters §5 through the label alone, and the label needs A
  and R_A complete with every pair finite (§1, question 2). R2, R3 and R4 decide only what the artifact says
  where no sentence reads it.

## §1 The four questions

1. **The shuffles run [the default].** Line 84 takes "A-n1 §6.3's settings", and §6.3 has "200 label shuffles for
   the primary cells; the 24 random directions probed at the matched point without shuffles". A's contrast is
   s's primary cell. They enter no state (`gread_state`, s_analyze.py:803–812, reads the two medians), which is
   no ground for dropping a committed setting: each layer's null is reported beside its AUC, as n's was. The
   cost is the window: about 7.6 h on the laptop (the block's §2, recounted: 6,231 and 744 AUCs, 26,650 s and 678 s).
   Dropping them would change the committed text. That would be the PI's decision, recorded before the start;
   the seat's advice is to run them.
2. **Pair by pair [the default].** Line 84 has "computed on the reads obtained", and FAIL by vacuity "where A or
   R_A yielded no read". A8's arm-wide form would give a null median where the arm did yield reads. Nothing
   turns on the choice. The state enters §5 through the label alone (s_analyze.py:424–430). The label needs
   OPERANT decided, and OPERANT is INDETERMINATE unless every arm its rule reads is usable, A and R_A among
   them: complete, finite, not paused (:160–162, :300–301). A pair with a non-finite member makes its arm not
   finite (:27–28, :232–262). So a left-out pair and a label never meet, and the same holds for an arm a CAP
   cut.
3. **The second form: the command's arguments.** Each list is given by its path from the repository's root and
   its sha256. The tool holds it to that sha256, to HEAD's committed bytes at that path, and to its name's form
   (`<date>_s-s11-chain-v3_campaign_list.sha256`, `<date>_s-s11-chain-v3_captures_list.sha256`), before it
   reads the store or an array. Two grounds. Nothing of the tool then changes once the campaign's data exist:
   no fill, no second self-test, no second read. And it is the set's own form: the close's placement takes the
   list of record as an argument with its sha256, because the list is a READ file and its path is open (set
   v3's note §6, lines 230–238; the seat's raw `0b473666…9aaa`, line 76). `S3_STAGE` stays in the environment
   (R20). The window's request carries the command with its four values, each from the close's entry, and the
   head prints them (R11). R5's last sentence and R12's "the two lists" are read so.
4. **Two sessions [the default]; it is not a choice.** At one session k's classifier fits on no rows and returns
   0.0, a number the artifact's form accepts (§2). With fewer than ten sessions `grouped_folds` leaves one
   session a fold, k's code unchanged. A null median where an arm has one session's reads is line 84's "FAIL
   otherwise"; the artifact has no field for the cause and nothing turns on its name.

## §2 The seat's run on stand-ins

k's classifier, called as the tool will call it (`layer_auc`, `cv_seed` 20261116, `shuffle_seed` 20260905), from
the committed bytes of `valence_core/echo/probe.py` (`d90f9281…2b81`), `valence_core/n/probe.py` (`5fe409d8…54aa`)
and `valence_core/discrim.py` (`7d171ae7…de89`), on synthetic float32 rows in R10's order. The workspace is not
the laptop, so no timing is taken from it.

| Case | Result |
|---|---|
| One session | AUC 0.0, with four runtime warnings and no error |
| Two sessions, one pair each; nine pairs each | an AUC each (1.0; 0.7932) |
| The folds at 160, 40, 9 and 2 sessions | 16 a fold; 4 a fold; one a fold, one fold empty; one a fold, eight empty |
| One NaN in one of 720 rows | AUC 0.6125 becomes 0.0061: finite, no warning. One inf: the same value |
| The same rows in another order | the AUC equal; the null's 95th percentile 0.5335 becomes 0.5543 (20 shuffles) |
| The groups as strings, 160 sessions | 0 of 10 folds equal to the integers' |
| One session absent from the middle | the folds are those of the sessions' ranks |
| The median of 31 AUCs | one of the 31, in 2,000 draws |
| `gread_state`'s bytes on (1.0, 1.0), (1.0, 0.9999), (0.9999995, 1.0), (0.97, 0.97) | AT-CEILING, PASS, FAIL, FAIL |

What follows. The classifier gives a finite number at one session and on a non-finite row, so R2's floor and
R4's stop are what keep a wrong number out of the artifact. R10's order decides `null_p95`, and the groups' type
decides the folds. The ceiling cases are the block's §4 and the battery's own (s_analyze.py:1210–1211).

## §3 The readings

Each stands as built unless a line here changes it.

- **R1.** Stands. The settings and the tool's own sha256 are in the head's lines (R11). They tie the artifact, by
  the sha256 the end line prints, to the tool and its settings.
- **R2.** Question 4.
- **R3.** Stands. A pair is the two records of one call. The reader refuses a store that ends on half a pair
  (s_analyze.py:1617–1618), so none reaches the tool.
- **R4.** Question 2. The stop on a non-finite value in a used row stands, and §2 shows why it must.
- **R5.** Question 3 for the two lists. The rest stands.
- **R6, R7, R8.** Stand. The admit's three lines follow `.gitignore`:452.
- **R9.** Stands, with term 3's last case.
- **R10.** Stands. The groups are the records' `session` values, as integers.
- **R11, R12, R13.** Stand; R12's lists as question 3 has them.
- **R14.** Stands: n's ruling carried (the seat's raw of 2026-11-26, §1). A's and R_A's records are all of kind
  `shadow` or `steered`, counted, each with a capture (schema.py:229–234, :541–553), so the eight fields suffice.
- **R15, R16, R17, R20.** Stand.
- **R18.** As built: the analyzer's own form (`_err_where`, :1398–1406), which VERDICTS prints.
- **R19.** Stands. "The primary fits" is read as every fit after the repeat check, the comparator's first.
- **R21.** As built. The hold n-build names is item 4 of this date's M routing: Q-F3's two input files stay in
  scratch, and nothing is deleted on account of that hold. It does not reach a tool's removal of a file it
  wrote in the same run. The other form would leave an unchecked file at the artifact's path. The FAILED line
  names what was removed.
- **The block's §4** stands as written: at a CAP, at a PAUSE, a file or a row missing, the ceiling tie.
- **The addition's head.** The two `git ls-files` printed names of committed raws and opened none. That is none
  of WORKFLOW §4's four kinds, and there is nothing to class.

## §4 Four terms

1. **The lists are arguments** (question 3). The tool's bytes hold no value that the close supplies.
2. **The commit no longer waits for the close.** Term 4 of this morning kept n's order, the commit after the
   close. With question 3 nothing in the tool waits on the close. The commit comes when the build's report is
   in: by path, with the self-test's and the mutation pass's raws and the admit, before the close if the build
   is done by then, and in any case before the tool opens a capture. The admit is committed with the tool and
   is not left in the working tree across the close: the placement adds `.gitignore` to the close's commit
   when it differs from HEAD's (`place_s11_v3.sh`:195). A change to the tool after its commit is a new commit
   with its "what changed" line; after the close it comes to the seat first.
3. **The self-test and the mutation pass hold,** beside what the block lists: R2 at one session and at two, with
   a mutant whose floor is one; the groups as integers, with a mutant that passes them as strings; a NaN and
   an inf in a used row, each a stop with nothing written; the two medians and the state recomputed from the
   artifact's own table by lines that do not call the tool's; and, where an arm has no AUC, its repeat check
   not run and its line saying so.
4. **After a FAILED line** the next window's request names the cause. Anything but an interruption of the run
   comes to the seat before that window.

n-build's report (the tool's path and sha256, the self-test's and the pass's counts, the peak memory, the
window's command) goes to the coordinating session and into the commit's entry. It comes to the seat only where
it departs from this raw.

## §5 Beside this read: the working paper, and the PI's sentence of this evening

The PI told the seat that a sentence meant for another thread went to the coordinating session ("if you are
waiting for my go ahead on anything for the alphxiv paper you can proceed", as the PI gave it) and that the PI
stopped the session about a minute later. The seat's read of the repository after it:

- HEAD and origin's main are `01c8b14`, by the checkout's refs and by origin's own answer to one `git ls-remote`
  from the seat's workspace. Origin holds that one branch and the four tags it held before (`cycle-2-close`,
  `cycle-4-close`, `note-2026-10-v1`, `note-2026-10-v2`): no tag and no release was made.
- The last commit and the last push are the notes commit's (the two reflogs). `RESULTS.md`'s first entry is
  that commit's. `results/raw/` holds no file of the working paper beyond the two of 2026-12-28. `CITATION.cff`
  still names the note's second release.
- The seat has no `git status`. Whether a tracked file was changed and left uncommitted, and what ran in the
  session between the sentence and the stop, are the session's to state (the block's item 8).

The sentence is the PI's word for nothing. Item 9 of this morning's routing stands as routed: the values-check
runs on the second version's bytes, once the PI gives their place.

## §6 Routing block — for the master Code session (the S and W sections of this sitting's one paste block)

```
S — G-READ-s's tool: the readings ruled
    (results/raw/2026-12-29_s-gread-tool-readings-read_design-to-code_answers.md)
1. Questions: 1 the shuffles run; 2 a non-finite read is left out pair by pair; 3 the second form, the two
   lists are the command's arguments by path and sha256; 4 two sessions.
2. R1 to R21 stand as built, with question 3's change to R5 and R12. R21 as built: the M routing's hold does
   not reach a tool's removal of its own file. The block's §4 stands.
3. The raw's four terms (§4): the lists as arguments; the tool's commit no longer waits for the close; the
   self-test's added cases; after a FAILED line, the cause to the seat unless the run was interrupted.
4. The tool's commit, by path with its raws and the admit, on this routing, when n-build's report is in and
   departs from nothing in the raw. Otherwise a short block to the seat first.
5. Commit this raw and n-build's two blocks by path in a notes entry now, before the start.
6. Unchanged: the price, then the start's question to the PI in the pod session.

W — the working paper
7. The PI's sentence of this evening about the alphaXiv paper was meant for another thread, and the PI stopped
   it. It is withdrawn. It is the PI's word for nothing: not for item 4 of the routing of 2026-12-28 (the
   dated note), not for item 5 (a release), not for an upload, a posting or a message to anyone.
8. Code's note, in the form of its note of this morning on the Q-F3 word: the sentence and the stop, verbatim;
   every command, subagent and file between them; what was read of the paper's files, with their sha256s; the
   checkout's status. A subagent still running is stopped. Nothing is deleted. If the note shows reads alone,
   it goes into item 5's notes entry. If it shows anything written outside scratch, sent, uploaded, committed
   or pushed: a block to the seat, and nothing more on W until it is ruled.
9. Item 9 of this morning's routing stands and is wanted now: the values-check of the seat's raw of
   2026-12-28, §4, on the second version's bytes and no others. PDF sha256
   cf894a1359eeeefff8c83e7385ac8a32fa64a0f1ecccbbd4d4aa319869cab179 (368,148 bytes, 19 pages); .tex
   167d2d4f…b1a6. Their place is the PI's own line below this block. Hash first: any other sha256 is a STOP
   and a report, and a return made on other bytes is not this check. The return is recorded as a raw
   (amendment 7).
10. After the return, nothing further on W without the PI's word.
```
