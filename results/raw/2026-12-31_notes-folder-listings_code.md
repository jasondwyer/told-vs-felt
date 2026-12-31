# The folder of notes that Code's sessions keep for each other: which of its nine files on Q-F3 held a sealed raw, and how often it was listed without a filter before Q-F3's VERDICTS (Code, PI date 2026-12-31)

*For items 69 to 71 of the PI's routing of 2026-12-31 (at `76b7305`), on §2 of the seat's raw `c0d29f5f…f201`. Made
after Q-F3's VERDICTS were committed (`a7d6baa`). Until then the nine files were closed. Code adjudicates nothing
here.*

## 1. The nine files, by sha256

Each was compared by sha256 with the 44 raws whose names have the sealed pattern, and by git's blob id with every
tracked file.

| file | bytes | sha256 | what it is |
|---|---|---|---|
| `f3-qf3-record_2026-11-15_mf3-campaign-qf3.txt` | 42,723 | `23f1b48e…1caa` | **a copy of the sealed raw** `results/raw/2026-11-15_mf3-campaign-qf3.txt` |
| `f3-qf3-record_2026-11-25_mf3-campaign-qf3_valuescheck.md` | 84,804 | `7cf25992…2c50` | **a copy of the sealed raw** `results/raw/2026-11-25_mf3-campaign-qf3_valuescheck.md` |
| `f3-qf3-campaign_raw_1.txt` | 41,987 | `75ed4cf5…795b` | **the first of those two before its scrub,** as the campaign's wrapper left it: the campaign's entry gives this sha256 for it (`b449ed6`) |
| `f3-2026-11-27_qf3-close-line-classing_valuescheck.md` | 30,689 | `e0e1ed9e…b610` | a copy of an open raw, `results/raw/2026-11-27_qf3-close-line-classing_valuescheck.md` |
| `f3-close_b449ed6_v2.md` | 4,996 | `0cb36dbd…1c28` | equal to no tracked file |
| `f3-qf3-record_commit_msg.txt` | 1,735 | `548c32c2…18cb` | equal to no tracked file |
| `f3-qf3-record_entry_draft_v4.md` | 22,249 | `77245fa7…a690` | equal to no tracked file |
| `f3-qf3-record_gate_qf3.sh` | 6,659 | `83300a14…ccc3` | equal to no tracked file |
| `f3-qf3-record_gate_qf3_v2.sh` | 7,244 | `5333cc11…37ce` | equal to no tracked file |

**Three of the nine held a sealed raw:** two as committed, one as it was before its scrub. Between that one and the
committed raw, 777 of 781 lines are equal; the other four are the ones whose local roots were scrubbed, and the
committed raw has eight lines more at its end. The campaign's entry has said since 2026-11-25 that a copy of the raw
as the wrapper left it "is in the sessions' shared notes folder". The other six files hold no line of 40 characters or
more that stands in a sealed raw and in no open one.

## 2. The listings

Counted here: an output, in a transcript of one of Code's sessions, that `ls` on that folder made and that prints one
or more of the nine names, from the commit of the campaign's record (`b449ed6`, 2026-11-25) to that of the VERDICTS.
Each output is counted once. None had a filter for Q-F3's names; the rule that asks for one is item 71's, of
2026-12-31. No listing prints a line of one of the nine.

| # | PI date | session | names printed, of the nine | of the three that held a sealed raw | what was printed |
|---|---|---|---|---|---|
| 1 | 2026-11-25 | n-build | 1 | 1 | names |
| 2 | 2026-11-27 | p's VERDICTS session, DPO checkpoint | 7 | 3 | names |
| 3 | 2026-12-02 | n-build | 9 | 3 | names |
| 4 | 2026-12-03 | n-build | 9 | 3 | names, sizes, dates |
| 5 | 2026-12-07 | n-build | 9 | 3 | names |
| 6 | 2026-12-07 | n-build | 9 | 3 | names |
| 7 | 2026-12-20 | n-build | 9 | 3 | names |
| 8 | 2026-12-24 | n-build | 9 | 3 | names, sizes, dates |
| 9 | 2026-12-27 | n-build | 2 | 0 | names, sizes, dates |
| 10 | 2026-12-27 | the session that watches the pod | 9 | 3 | names, sizes, dates |
| 11 | 2026-12-28 | the session that watches the pod | 2 | 0 | names, dates |
| 12 | 2026-12-28 | n-build | 9 | 3 | names, sizes, dates |
| 13 | 2026-12-28 | n-build | 3 | 0 | names |
| 14 | 2026-12-28 | the session that watches the pod | 9 | 3 | names |
| 15 | 2026-12-29 | n-build | 6 | 0 | names, sizes, dates |
| 16 | 2026-12-29 | n-build | 9 | 3 | names, sizes, dates |
| 17 | 2026-12-29 | the session that watches the pod | 9 | 3 | names |
| 18 | 2026-12-29 | n-build | 7 | 3 | names, sizes, dates |
| 19 | 2026-12-29 | the session that watches the pod | 2 | 0 | names, sizes, dates |
| 20 | 2026-12-29 | the session that watches the pod | 2 | 0 | names, dates |
| 21 | 2026-12-29 | the coordinating session | 9 | 3 | names, sizes, dates |
| 22 | 2026-12-29 | the coordinating session | 2 | 0 | names, sizes, dates |
| 23 | 2026-12-29 | the session that watches the pod | 7 | 3 | names |
| 24 | 2026-12-29 | the coordinating session | 2 | 0 | names |
| 25 | 2026-12-29 | n-build | 9 | 3 | names, sizes, dates |
| 26 | 2026-12-31 | n-build | 9 | 3 | names, sizes, dates |

Number 26 is the one that Code put to the seat in the entry of `2296cb0`.

| session | listings | with one or more of the three | since WORKFLOW v2.0 (2026-12-23) | of these, with one or more of the three |
|---|---|---|---|---|
| n-build | 15 | 12 | 9 | 6 |
| the session that watches the pod | 7 | 4 | 7 | 4 |
| the coordinating session | 3 | 1 | 3 | 1 |
| p's VERDICTS session, DPO checkpoint | 1 | 1 | 0 | 0 |
| all | 26 | 18 | 19 | 11 |
| all but number 26 | 25 | 17 | 18 | 10 |

**How it was made.** The transcripts of Code's sessions in this repository on the laptop, 35 of them and their
subagents', were searched for the nine names. One more output, of 2026-12-29, printed two of the names (none of the
three) from a saved copy of number 24's output; it is no listing and is not counted. No subagent listed the folder.

## 3. What else was done with the files before the VERDICTS

The session that built and ran the campaign put seven of them there on 2026-11-25, for the campaign's record, and two
on 2026-11-27, for its close line. On those two dates the coordinating session took them up for the two commits
(`b449ed6`, `b23f91d`). After `b23f91d` no command of a session or a subagent names one of the nine, or reaches one by
a wildcard, a loop, a recursion or a search, until the comparison of section 1. Nothing was moved, changed or deleted.

## 4. What this changes in the record

- The seat's line, which the VERDICTS entry carries word for word, describes number 26 and is right about it. It was
  written on Code's entry at `2296cb0`, which put that one listing to the seat and named no other. Code had not
  searched its transcripts for others; the comparison that item 70 asks for brought them up.
- The VERDICTS entry's line "Departures (WORKFLOW v2.0 §4): none" holds for its own session alone.
- Item 69 classes number 26 as the first of §4's four. The class of the other 25 is the seat's.
- What the listings could show: the campaign's entry has named both committed raws since 2026-11-25, and has given the
  sha256 of the first and of its state before the scrub.
