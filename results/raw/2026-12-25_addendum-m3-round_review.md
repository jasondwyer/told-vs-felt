# ADDENDUM-m3 v0.3, section 2.5's round: one independent read of the diff before commit (a). PI date 2026-12-25.

*Read-only, by a subagent of Code's that ran no battery and wrote no file. Its report is quoted whole, as delivered, with local
paths scrubbed. It read the first build, `4f159800…78d4` and `d568d7d6…75c7`, whose line numbers it cites. Commit (a) holds the
second build, `c140f654…800d` and `61119199…b2d3`: the first with the fixes below.*

## What Code did with each point

| The report's point | What Code did |
|---|---|
| 2 A, the `f1-corr-line` row | Confirmed. Old code, which §2.5 does not name: left. A table with no such row is refused, so the PI's page needs one sentence on f1's clean-against-corrupted result. The record's 0.12 flag is true, so that sentence's dose note belongs on the page too, or §7.5 (c) asks for it at the posting. To the PI before the page is placed; to the seat as a question. |
| 2 B, the stage licence | Confirmed by running the three drivers' self-tests before and after: 2 of mf3's 235 checks fail now, m's 846 and p's 204 pass as before (the runs raw, part 6). Left; declared. |
| 2, an amendment known by its content | Confirmed. It is §2.5 (1)'s own test. Left; declared. RESULTS.md gives the new analyzer's sha256 in short form only, so that it does not pass, and the VERDICTS window asserts the recorded path. |
| 3, the form of the new files | Fixed: the new file must equal its own re-serialisation. |
| 3, no plant on the values | Fixed: seven planted differences on each of the three files, 21 in all; each of the four values has its own mutant. |
| 3, not covered | Stated in the entry: the synthetic chains reach INDETERMINATE, NULL, NO-READ and NOT-RUN. No statement that computes changed: of the reader's 63 statements, its docstring aside, 56 are the same, and the other 7 are the lock check, the v1 gate and the two records of inputs and hashes (the runs raw, part 5). |
| 4, `--lock-amendment` on another unit | Fixed: a second call in the same check. |
| 4, "before any pick is interpreted" | Fixed: dropped from the six new checks. |
| 5 C, PIN-7 and PIN-14 | Fixed inside PIN-V2-12's two texts: for Q-F3 the amendment stands in the place of their lock naming the analyzer. The amendment's refusal cites ADDENDUM-m3 §2.5 (1) in PIN-14's place. |
| 5 D, the hit's texts | Confirmed. §2.5 names none of the three: left. Declared, every Q-F3 outcome unknown: on a hit the first posting, by hand, is §1's own declared departure from the rule they state. To the seat as a question. |
| 5, PIN-V2-23 | Confirmed at its three places. The artifact's `spec`, the file's docstring and one section's heading comment are the same case. §2.5 names none of the six: left; declared. |
| 5, Q7 | Fixed at PIN-V2-4 and PIN-V2-24: "Q7, as ADDENDUM-m3 §2.6 has it". |
| 5, the usage | Fixed: the lock's amendment is stated as required for Q-F3. |
| 5, "analyzer of record" | Fixed in the new code: "LOCK-m-F3 v1.0's analyzer". |
| 6, "v1.1 names" it | Left: §2.5 (4) asks for it. True from LOCK-m-F3 v1.1's commit. |

## The report

> Read-only review: neither analyzer and no battery was run. `ma` = <scratch>/new/m_analyze.py (4f159800…78d4); `pa` = p_analyze.py beside it (d568d7d6…75c7). Other paths are under <repo>.
>
> **Bottom line:** I found no code defect. Settle A to D before commit (a). C gets frozen by the pins, and D should be declared before the outcome is known.
>
> **1. Licence**
> No unlicensed change in substance, and nothing in items 1–4 is missing. Checked: the full diff, an AST comparison (seven definitions changed, two added), and each line the items name.
>
> **2. Refusals**
> Production passes by reading. LOCK-m-F3.md names the package and Q-F3 closure I recomputed at HEAD, and the addendum at HEAD matches its pin. A wrong lock (ma:2067), amendment (ma:4142–4151) or addendum (ma:4152–4156) is refused. Nothing on Q-F3's VERDICTS or v2-posting path needs a v1 posting output, or needs the lock to name the running analyzer.
> - **A. Observation, ma:1645–1646 with 4171–4174 (old code).** A v2 table with no `f1-corr-line` row is refused, although addendum §2.6 says "No completeness bar". Case: the PI's page lacks the f1 CORR-line sentence, and VERDICTS is refused after v1.1 has frozen the page's sha256. Fix: tell the PI before the page is placed.
> - **B. Observation, valence_core/mf3/stages.py:389–391.** The stage licence still needs the lock itself to name the running analyzer. The campaign is complete, so production is unaffected. But `scripts/mf3_sessions.py --selftest` will fail two checks from commit (a) (its lines 1377 and 1388, by reading). Fix: declare it in the entry; an edit is unlicensed.
> - **Observation, ma:4145–4151.** An amendment is recognised by content only. RESULTS.md already holds the lock's full sha256. If an entry prints the new analyzer's sha256 in full, `--lock-amendment RESULTS.md` passes before v1.1 exists. Fix: check the recorded `lock_amendment.path` at the session.
>
> **3. Regression**
> I found no false pass on values. The old blob is sha-checked and executed in its own module, with its own `_BT_STATE` and `__file__` set to this file's path (ma:10805–10816). `valence_core` is shared, and equals the package and closure the lock names. Exactly four fields are reset, each checked for value (ma:10789–10796).
> - **Observation, ma:10788 and 10796.** The new VERDICTS and NOT-RUN files are parsed and re-serialised before comparison. A formatting-only difference therefore passes a check that says "byte for byte". Fix: also require the new bytes to equal their own re-serialisation.
> - **Observation, ma:10828–10831.** No plant tests the value checks: reducing 10790–10791 to bare pops would survive. Fix: plant a wrong sha256 in each field.
> - **Not covered:**
>   - PASS, POSITIVE and REVERSE (at most 4 launches per arm, ma:10735, so p ≥ 1/16)
>   - a CAP with reads, PI-STOP, adjudicated pauses, a G-VER quarantine
>   - non-empty adjudication reads
>   - printed lines (dropped at ma:10820) and the CLI
>
>   The computing functions are AST-identical, so the risk is low.
>
> **4. Fixtures**
> All six new refusals isolate their condition (ma:10956–10970), as does the re-fixtured `lock-sha` (ma:10935). The count is right by reading: 525 + 6 + 1 = 532.
> - **Observation, ma:2255 against 10928–10930.** Refusing `--lock-amendment` on another unit has no fixture; only `adj_reads` is passed. Fix: add a second call to the same check.
> - **Observation, ma:10972.** "before any pick is interpreted" is claimed, not asserted. Fix: drop the clause.
>
> **5. Texts**
> - **C. Text error, ma:4680–4685 (PIN-14; site 2274–2280) and 4622–4624 (PIN-7).** Unchanged, and now false for Q-F3. PIN-14 says the analyzer of record is the blob in the unit's LOCK v1.0, and otherwise to run from a worktree of the lock commit. Both go into G-ANL-F3.json (ma:11323), and the message at 4151 cites PIN-14. Case: a reader of the artifact is sent to the old blob. Fix, inside the licensed PIN-V2-12 text (4111–4123, 4497–4504): say it replaces their analyzer clause for this unit, and drop PIN-14 from 4151.
> - **D. Text error on a hit only, ma:3669, 4279 and 4518 (unchanged).** They say the v2 posting is withheld until f2's VERDICTS or NOT-RUN. The PI adopted decision (17)'s hit branch (item 4, `af8d1ec`), which posts first. Case: A3 POSITIVE, and the sentence of record states the rule that was departed from. Item 3 freezes these bytes, so route it to the seat and declare the reading before VERDICTS.
> - **Text error, ma:4544–4546, 11185–11186 and 11206–11208.** PIN-V2-23's texts omit ADDENDUM-m3, which 11191 adds; only 4502–4503 says so. Fix: add it if the seat allows, else declare it.
> - **Text error (minor), ma:2980–2982, 4470 and 4547–4549.** They cite Q7 for "the preprint of record for v2"; Q7 said "against the posted v1". Fix: "Q7 as amended by ADDENDUM-m3 §2.6".
> - **Observation, ma:29–31.** The usage does not say `--lock-amendment` is required for Q-F3. Fix: add it.
> - **Observation.** "analyzer of record" means the old blob at ma:10783, 10801, 10853, 10968 and 11003, but the new one at pa:58. Fix: "LOCK-m-F3 v1.0's analyzer" in `ma`.
>
> **6. p_analyze.py**
> The change is confined to pa:5–6 and 58–60. The pin equals the new file's sha256, and LOCK-m-F3 v0.1 and v1.0 do name `d347ea0c`.
> - **Observation, pa:5–6 and 58.** "v1.1 names" it is untrue until v1.1 is committed. Item 4 asks for that wording, so accept it.
> - **Note.** Any fix above to m_analyze.py moves pa:60. G-ANL-p must run after the new G-ANL-F3.json is in place (pa:348–357).
