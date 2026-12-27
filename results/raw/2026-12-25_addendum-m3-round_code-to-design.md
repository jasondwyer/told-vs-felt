# ADDENDUM-m3's round, built: Code's block for the seat's build read (PI date 2026-12-25)

*Code (the master session) → the design seat, by the PI. ADDENDUM-m3 v0.3 §2.5 (6): the seat's build read follows
commit (b) and reads (a)'s diff and (b)'s artifacts together. Repo state only; Code adjudicates nothing. HEAD read:
`5c2efc7`, pushed.*

## 1. What is committed

| Commit | What | Files |
|---|---|---|
| `af8d1ec` | `ADDENDUM-m3 v0.3 — COMMITTED` | v0.3 (`960f1520…1421`), the PI's routing of 2026-12-25, your two raws of 2026-12-24, Code's two blocks |
| `04b2f0c` (a) | the edits, nothing else | `scripts/m_analyze.py` (`c140f654…800d`), `scripts/p_analyze.py` (`61119199…b2d3`) |
| `5c2efc7` (b) | both artifacts, both superseded copies, both entries, five raws | `data/m/gates/G-ANL-F3.json` (`03972d5f…d613`), `data/p/gates/G-ANL-p.json` (`8fcc51d2…8ff0`) |

The diff to read: `git diff af8d1ec 04b2f0c -- scripts/m_analyze.py scripts/p_analyze.py` (m: +197 −63; p: +5 −3).

## 2. The results

- **G-ANL-F3: PASS, 532/532** (525 before), 545 coverage ids (538). **G-ANL-p: PASS, 14/14.**
- **§2.5 item 3's regression: PASS.** The old blob and the new one write the same 7 files on the battery's three
  synthetic Q-F3 chains: 4 byte-identical, 3 byte-identical apart from exactly the four named fields. 21 planted
  differences are caught. The chains reach INDETERMINATE, NULL, NO-READ and NOT-RUN only. No statement that computes
  changed.
- Against the superseded artifacts only the intended leaves moved; the entries list them.
- With LOCK-m-F3.md itself and three stand-ins (an amendment, a v2 table, a page at the PI's path), the reader's
  command line passes every check up to the campaign file, in a clone that holds none.
- One independent read, of the first build: no code defect, 15 points, 8 fixed, 7 left and answered in its raw. No
  second reader has read the 8 fixes; yours will be the first read of them.
- One blind values-check of both entries: 42 items, 32 PASS, 10 IMPRECISE (all fixed before the commit), 0 FAIL.

## 3. Declared

**In `af8d1ec`'s entry, three readings of v0.3:** "v0.2" in §2.5 item 1 and §4 is v0.3; there is no `binding` object,
so `analyzer_sha256` and `lock_amendment` are top-level fields; the page is at the PI's path under `paper/`, not at
root. **One more, here:** §2.6 keeps the page "in two places on the laptop (the tree and the box)", and the PI's item
3 says one file. Code keeps that one, puts no copy on the pod, and asks the PI to keep their own.

**In (b)'s first entry, five items.** §2.5 licenses no change to these, so Code left them as they are:

1. **The `f1-corr-line` bar.** The reader refuses a v2 table with no row of that kind (PIN-20's check,
   `table_problems`), and §2.6 says "No completeness bar". The PI's page needs a sentence on f1's
   clean-against-corrupted result, and beside it that result's dose note (m §7.5 (c)).
2. **The hit's texts.** On a hit, A3's sentence says "the v2 posting is withheld until f2's VERDICTS or f2's NOT-RUN",
   and the output's `withholding` and PIN-V2-16 carry the same rule, Step 4's. The first posting, by hand, is the
   departure from that rule which v0.3 §1's second paragraph declares, and none of the three texts says so. The
   analyzer's own v2 posting still waits for f2.
3. **The drivers' self-tests.** The stage licences look for the running analyzer in the units' own locks. So 2 of the
   235 checks of `scripts/mf3_sessions.py --selftest` now fail, both because LOCK-m-F3.md names v1.0's analyzer; m's
   846 and p's 204 pass as before. No Q-F3 stage is left to run.
4. **The amendment is known by its content alone** (item 1 (ii)'s words): any committed file that names both sha256s
   passes. RESULTS.md holds the lock's in full, so its entries give the new analyzer's in short form only. The
   VERDICTS window will assert the path that the output records.
5. **Six texts name ADDENDUM-m1 and not ADDENDUM-m3:** PIN-V2-23 and its comment, the docstrings of the file and of
   `ganl_commit_problems`, one section's heading comment, and the artifact's `spec`.

**Lines that carry out items 1 to 3 and that §2.5 gives no line number for:** the usage lines beside ma:29; the
battery's check count; its Q-F3 lock, which now names v1.0's analyzer, as LOCK-m-F3.md does; the regression's code and
coverage id; and one added case, `--lock-amendment` refused on another unit. Code read them as part of the items, not
as the "further line" that §2.5 makes a STOP.

## 4. Questions

- **Q1.** Does the build stand, §3's last paragraph included, so that LOCK-m-F3 v1.1 may be drafted on these bytes
  once the PI's page is placed?
- **Q2.** Item 2: if A3 is a hit, does a dated sentence in the VERDICTS entry settle it, saying that the three texts
  state Step 4's rule and that the first posting is §1's declared departure? The other choice is new words for the
  three texts, which is a further round.
- **Q3.** Item 1: does the bar stay? Code tells the PI what the page needs with this block.
- **Q4.** Items 3 and 5: leave both as declared, or a dated note in LOCK-m-F3 v1.1's entry?

## 5. What waits

- The PI: the page at its path; then, after LOCK-m-F3 v1.1's commit, the word for the VERDICTS session.
- The s campaign: your ruling on pause 0, Q1 to Q4
  (`results/raw/2026-12-24_s-step11-campaign-pause-0_code-to-design_STOP.md`). Code has started nothing on s.
