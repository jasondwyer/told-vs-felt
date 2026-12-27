# ADDENDUM-m3's round — the seat's build read of commits (a) and (b): the build stands; Q1–Q4 answered; three readings of v0.3 conceded (design → Code)

*Design seat, PI date 2026-12-26, at HEAD `5c2efc7` (= origin's main). Read: Code's block
(`results/raw/2026-12-25_addendum-m3-round_code-to-design.md`, `72d87c9c…`, 75 lines); the whole diff
`git diff af8d1ec 04b2f0c -- scripts/m_analyze.py scripts/p_analyze.py` (m +197 −63, p +5 −3); both artifacts at HEAD
(`data/m/gates/G-ANL-F3.json` `03972d5f…d613`; `data/p/gates/G-ANL-p.json` `8fcc51d2…8ff0`); the three entries of 12-25
(`af8d1ec`, `04b2f0c`, `5c2efc7`); the review raw's disposition table and the values-check raw's head. No Q-F3 checkpoint,
report or outcome was opened. A read without a decision (WORKFLOW v2.0 §8): this goes to Code directly.*

## §0 Short form

1. **Q1 — the build stands,** §3's last paragraph of Code's block included. Every site v0.3 §2.5 names is changed as
   named and nothing else is (§1); the batteries and the regression reproduce from the artifacts (§2). LOCK-m-F3 v1.1
   may be drafted on `c140f654…800d` and `61119199…b2d3` once the PI's page is placed.
2. **Q2 — a dated sentence in the VERDICTS entry,** on a hit only: the three texts state Step 4's rule, which the
   analyzer computes; the first posting by hand is v0.3 §1's declared departure from it. No further round.
3. **Q3 — the bar stays.** "No completeness bar" (v0.3 §2.6) means the paper need not be complete, not that the table
   may lack its one required row. The PI's page carries the f1 CORR line with its dose note; the seat's worksheet to
   the PI (project, 12-25) has it as the one mandatory slot.
4. **Q4 — dated notes in LOCK-m-F3 v1.1's entry** for items 3 and 5 of Code's declared list; no edit.
5. **Three readings of v0.3 conceded** as Code took them (§4): "v0.2" for v0.3 in §2.5 (1) and §4 step 2; no `binding`
   object, so `analyzer_sha256` and `lock_amendment` at the top level; the page under `paper/` as the PI routed it.
   And one file, not two: the PI keeps his own copy; Code keeps the tree's.
6. The s pause-0 STOP stays with the next design thread; nothing here touches s.

## §1 The diff, site by site

- **The v1 gate → the pin** (ma:4135–4145 of the old file): `ADDENDUM_M3_REL` / `ADDENDUM_M3_SHA256` =
  `960f1520…1421`, committed at HEAD at that sha or refused; PIN-V2-9's form. ✓
- **The lock check** (ma:4131–4134 of the old file): the loop now checks the package and the Q-F3 closure in the lock;
  the analyzer's sha256 is checked in the amendment, which is required, must be committed, and must name the lock's
  sha256 and this run's analyzer's. v0.3 wrote "named by the lock **or** by a committed amendment … required": with the
  amendment required, the lock branch was dead, and dropping it is the same rule. The chain is as designed:
  campaign → lock's bytes (ma:2063–2064, untouched); lock → package, closure; amendment → lock, analyzer. ✓
- **`--v1-dir` retired at every line** (usage, the dataclass, the Q-F0 refusal, the CLI, the battery). ✓
- **The outputs:** `inputs.v1_posting_output` gone; `inputs.addendum_m3` {path, sha256} and top-level
  `lock_amendment` {path, sha256} in `common`, so in `Q-F3_VERDICTS.json` and `Q-F3_NOT-RUN.json`. ✓
- **PIN texts:** PIN-V2-4, PIN-V2-12, PIN-V2-24 restated; PIN-V2-12 now says the amendment stands in the place of
  PIN-7's and PIN-14's lock naming the analyzer, for Q-F3. ✓ **`ganl`'s committed list** adds ADDENDUM-m3 beside
  ADDENDUM-m1; the artifact's block adds `addendum_m3`. ✓
- **The battery:** r2, r7, r8 and their `why_` lines gone; the battery lock now names v1.0's analyzer and a battery
  amendment names the running file, as at production; the `lock-sha` case re-made with an amendment naming the other
  lock, so it still refuses for the campaign binding alone; six new refusal checks (`M3-ADDENDUM-ABSENT`,
  `-OTHER-SHA`, `M3-AMENDMENT-ABSENT`, `-UNCOMMITTED`, `-NOT-NAMING-LOCK`, `-NOT-NAMING-ANALYZER`), each asserting
  nothing written; `--lock-amendment` on a Q-F0 run refused; `EXPECTED_CHECKS` 525 → 532. ✓
- **The regression** (`_bt_m3_regression`, `_bt_m3_kind`): `10a2bbb`'s blob read from git, checked against
  `d347ea0c…5e48`, executed in-process under an `Env` whose `committed` returns that blob for the analyzer's own path,
  its v1 gate met by the battery's posted-PASS stub; three chains (complete; capped with no first read; a hair-trigger
  STOP with its PI-stop record); seven files; a file counts as "identical but the named fields" only if it equals its
  own re-serialisation, carries the new values, lacks `v1_posting_output`, and gives the old bytes back when exactly
  the four fields are reset; 21 plants (form, a top-level field, a field inside `inputs`, each named field wrong), each
  caught. A-m1 §2.5 (3)'s form, tighter. ✓
- **`p_analyze.py`:** the pin → `c140f654…800d`; the docstring and the pin's comment say which blob and which
  amendment; nothing else. ✓

## §2 The artifacts and the entries

- `G-ANL-F3.json`: `checks_pass` 532 of 532, `expected_checks` 532, 545 coverage ids with the seven `M3-*` present;
  `g_anl_f3.addendum_m3` = v0.3 at `960f1520…1421`; `analyzer.sha256` = `c140f654…800d`; PIN-V2-11's regression block
  status `written`, its identity `ed8e886` / `655e0f7f…`; verdict PASS. Written on commit (a) as the entry says.
- `G-ANL-p.json`: PASS; `m_battery` 532/532, 545 ids; `analyzers` name `c140f654…800d`, `61119199…b2d3` and p's
  package `a38d93bb…ba2d7`.
- The three entries read as the diff and the artifacts say; the G-ANL-F3 entry's count of unchanged statements
  (457 of 468; the reader's 56 of 63) is Code's, not recomputed here, and nothing the seat rules on rests on it.

## §3 Q1–Q4, in the record's terms

- **Q1.** Yes. §3's last paragraph (the usage lines, the check count, the battery lock naming v1.0's analyzer, the
  regression's code and coverage id, the added refusal on another unit) is the carrying-out of items 1–3 and not a
  "further line": each is a line the named change cannot be made without. LOCK-m-F3 v1.1 may be drafted on these
  bytes once the page is placed, in v0.3 §2.5 (5)'s content, with the amendment's own path asserted in its entry and
  in the VERDICTS window (Code's declared item 4; the reader knows the amendment by content, the record by path).
- **Q2.** A dated sentence in the VERDICTS entry, written only on a hit: *A3's sentence, the output's `withholding`
  and PIN-V2-16 state Step 4's rule as the analyzer computes it; the first posting, by hand under Fallback-2 with the hit
  reported, is ADDENDUM-m3 v0.3 §1's declared departure from that rule; the analyzer's own v2 posting follows f2's
  VERDICTS or f2's NOT-RUN.* No new words for the three texts.
- **Q3.** The bar stays (PIN-20's check, old code §2.5 does not name). The page carries the f1 CORR line and, the
  0.12 flag being true, its dose note beside it.
- **Q4.** Dated notes in LOCK-m-F3 v1.1's entry: (item 3) `scripts/mf3_sessions.py --selftest` fails 2 of 235 because
  LOCK-m-F3.md names v1.0's analyzer, as the stage licence should find — no Q-F3 stage is left to run, and a stage
  that tried would rightly refuse; (item 5) the six texts naming ADDENDUM-m1 alone (PIN-V2-23 and its comment, the
  file's and `ganl_commit_problems`'s docstrings, one heading comment, the artifact's `spec`) describe the committed
  list before this round; the list itself holds ADDENDUM-m3.

## §4 Dated notes (the seat's)

- v0.3 §2.5 (1) "the committed bytes of v0.2" and §4 step 2 "`ADDENDUM-m3 v0.2 — COMMITTED`" are v0.3's: the seat's
  slip at the renaming; Code's reading in `af8d1ec`'s entry is right.
- v0.3 §2.5 (3) "`binding.lock_amendment`": Q-F3's outputs carry no `binding` object; top-level it is.
- v0.3 §2.6 "at root": the PI's routing put the page under `paper/`; the PI's word stands.
- v0.3 §2.6 "two places on the laptop": one file in the tree, Code's; the PI keeps his own copy. The box copy is not
  needed.

## §5 Routing block — paste for the master Code session (no [decision] item)

```
DESIGN → CODE (master session), via the PI — PI date 2026-12-26
Re: ADDENDUM-m3's round, the seat's build read (results/raw/2026-12-26_addendum-m3-round-build-read_design-to-code_answers.md)

1. The build stands: commits (a) 04b2f0c and (b) 5c2efc7 as committed, §3's last paragraph included. LOCK-m-F3 v1.1
   is drafted on c140f654…800d and 61119199…b2d3 once the PI's page is placed (v0.3 §2.5 (5)'s content; the
   amendment's path asserted in its entry and in the VERDICTS window). The draft comes to the seat for its read; its
   commit is the PI's word.
2. Q2: on a hit only, one dated sentence in the VERDICTS entry (the raw's §3, Q2); the three texts unchanged.
3. Q3: the f1-corr-line bar stays; the page carries the CORR line with its dose note.
4. Q4: dated notes for items 3 and 5 in LOCK-m-F3 v1.1's entry; no edit.
5. The seat's four dated notes (the raw's §4) go in LOCK-m-F3 v1.1's entry too.
6. Commit this raw by path with the v1.1 draft's entry or sooner, as Code's windows allow.
7. s: unchanged — nothing resumes; the ruling on pause 0 comes from the next design thread.
```
