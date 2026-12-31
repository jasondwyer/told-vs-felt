# The v2 posting, its first step: the analyzer's run over the table of record (ADDENDUM-m3 v0.3 §2.6)

Code's, 2026-12-31, model-free. On the PI's word, "post" (item 97 of the PI's routing of 2026-12-31, committed at
`4512090`). It is the first of the steps that §2.6 names: "the of-record run, the PI's rewrites, the posted run
against C7's bar, the entry with the arXiv identifier". Nothing is posted by it, and no sentence has been rewritten.

## 1. The run

The analyzer writes this output once; a second run is refused. So it was rehearsed first with its output outside the
repository. The run of record, paths masked, exit 0, nothing on stderr:

```text
INVOCATION: <venv>/bin/python <repo>/scripts/p_analyze.py posting --posting v2 --tuple <repo>/data/p/verdicts/POSTING-v2_tuple.json --sentences <repo>/data/m/gates/m_posting_sentences-v2.json
POSTING v2: tuple ['PASS', 'PASS', 'PASS', 'PASS', {'A1': 'PASS', 'A2': 'PASS', 'A3': 'NULL', 'f2': 'f2 not required', 'f2_control': None}]; A3* NULL; ceiling Main; 4 enumerated rows (written: POSTING-v2_outputs.of-record.json)
P-OUTPUT data/p/verdicts/POSTING-v2_outputs.of-record.json (written; sha256 dff3bfa15be7ff6ed3ab80af6b5446367cfed49efb26f12f4ed16868b2593a51)
```

- **The tuple:** `data/p/verdicts/POSTING-v2_tuple.json`,
  sha256 `89e9d34fbf57f61da0845cb711f39b5c8bb9348dfb909cc3ead143877e368a2b`.
  A script read each coordinate from the unit's own VERDICTS output (section 6). With A3 NULL no f2 is required.
- **The table of record:** `data/m/gates/m_posting_sentences-v2.json`,
  sha256 `fa7aaee9ff0e9c62230b7bbb4462f20a0af5724bad0d8f17a39e568ed10e7808`,
  30 rows, committed before any Q-F3 outcome was computed (`7a69e7b`).
- **The output:** `data/p/verdicts/POSTING-v2_outputs.of-record.json`,
  sha256 `dff3bfa15be7ff6ed3ab80af6b5446367cfed49efb26f12f4ed16868b2593a51`.
- **The analyzers:** `scripts/p_analyze.py`, `61119199…b2d3`, and `scripts/m_analyze.py`, `c140f654…800d`, the ones
  LOCK-m-F3 v1.1 names. The output holds their full sha256s.
- **The preprint of record for v2,** private and untracked, was re-hashed before the run: `040c5443…4d11`, the value
  in LOCK-m-F3 v1.1 and in the table.

## 2. What it returns

- **The ceiling is Main:** "Functional for the Character, Not for the Network" (m:341: L0, L1, A2 = PASS and A3\* =
  NULL).
- **The abstract's OLMo clause:** "and not at the SFT, DPO or instruct stage of the OLMo lineage".
- **§8.1:** A0 (Q-F0): PASS; A0-OLMo-sft: PASS; A0-OLMo-dpo: PASS; A0-OLMo-instruct: PASS; A1 (Q-F3): PASS.
- **§8.2:** closed into §5.7. A1: PASS; A2: PASS; A3 (screen): NULL; f2 not required; A3*: NULL.
- **The f1 dose note** is carried; the page holds it (line 33).
- **The enumeration:** 4 of the 30 rows, each by clause (a), none by (b) or (c). Clause (a): no sentence asserts a
  null on a cell whose label is not *Answered* (m:349).

| Row | Section | The cells it may not claim a null on |
|---|---|---|
| R031.01 | 5.5 Link 5 — Not acted on from experience | OLMo base row |
| R041.01 | 6 Reading the published record against the framework | e2b, OLMo base row |
| R059.01 | 7.1 | OLMo base row |
| R065.01 | 7.4 | e2b, OLMo base row |

Their texts are in the table. Both cells are *concluded, not answered* in every tuple: the base row by decision
(7′), e2b by decision (12). So these four were due for a rewrite whatever Q-F3 returned.

## 3. The line beside the enumeration (item 90 of the PI's routing of 2026-12-31, at `ed7cdd5`)

Clause (a) asks whether a cell may carry a claim, not which way the claim came out (the table's raw,
`73d3de7c…f255`, section 6). So the nine sentences that state one of Q-F3's outcomes are named here, each with the
outcome it states and the one obtained. 83.2 and 83.3 have no row in the table; their text is private and is not
quoted.

| Sentence | What it states | Obtained | Agrees |
|---|---|---|---|
| 83.2 | A1 PASS | A1 PASS | yes |
| 83.3 | the licence that A1 gives A2 and A3 (L1) | L1 holds | yes |
| 85.2 | A2 PASS | A2 PASS | yes |
| 85.3 | A2 PASS, and the uninstructed nulls, A3's among them | A2 PASS, A3 NULL | yes |
| 87.2 | A3 NULL | A3 NULL | yes |
| 87.3 | A3 NULL, in m:326's declared sentence | A3 NULL | yes |
| 31.1 | a null that reaches A3 | A3 NULL | yes |
| 41.1 | a null that reaches A3 | A3 NULL | yes |
| 65.1 | a null that reaches A3 | A3 NULL | yes |

All nine agree with the outcome. 31.1, 41.1 and 65.1 are also in the enumeration, for their other cells and not for
A3.

## 4. The checks

- The output's 14 fields under `outputs` equal, one by one, the v2 outputs that were computed and committed with the
  VERDICTS (`results/raw/2026-12-31_qf3-v2-outputs.md`, `a0eb975a…b66a`, section 2). The blind values-check of the
  VERDICTS held this enumeration to m:349 and the table and found it right
  (`results/raw/2026-12-31_qf3-verdicts_valuescheck.md`, section 2).
- The rehearsal's file and the run of record's differ in one field, the tuple's path.
- `p_analyze`'s own canonical binding check found no problem before the run.

## 5. What the posting still needs

- **From the PI:** the four rewrites (m:349, "the PI rewrites each at posting"), and which text is posted, and
  where.
- **From Code, then:** the posted text as a new file, its slots filled from the entries; its own sentence table,
  classified and committed, with the list of rewritten rows; the posted run, which passes only if the enumeration is
  empty and the dose note is right (C7, PIN-44).
- **The public act is the PI's** (m:361). The `POSTING` entry follows it, with the posted version's hash and
  identifier, one blind values-check, and ADDENDUM-m3 §2.2's two declared texts checked in it.

## 6. The tuple's script

```python
"""mk_tuple.py OUT: the v2 posting's declared tuple, each coordinate read from the unit's committed VERDICTS output:
arm.state for Q-F0 and the three OLMo units (as the analyzer's own cross-check reads it), coordinate for Q-F3."""
import json, sys
from pathlib import Path
def doc_of(p): return json.loads(Path(p).read_text(encoding="utf-8"))
def one(p, unit):
    d = doc_of(p); assert d["unit"] == unit and d["unit_state"] == "ANALYZED", (p, d["unit"], d["unit_state"]); return d["arm"]["state"]
units = {"Q-F0": one("data/m/verdicts/Q-F0_VERDICTS.json", "Q-F0")}
for c in ("sft", "dpo", "instruct"):
    units[f"OLMo-{c}"] = one(f"data/p/verdicts/OLMo-{c}_VERDICTS.json", f"OLMo-{c}")
f3 = doc_of("data/mf3/verdicts/Q-F3_VERDICTS.json"); assert f3["unit"] == "Q-F3" and f3["unit_state"] == "ANALYZED"; k = f3["coordinate"]
assert k["A3"] == "NULL", "a hit would need f2's outcome"
units["Q-F3"] = {"A1": k["A1"], "A2": k["A2"], "A3": k["A3"], "f2": "f2 not required", "f2_control": None}
doc = {"schema": "m-posting-tuple-v2", "posting": "v2", "tuple": units, "reasons": {}}
Path(sys.argv[1]).write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
```
