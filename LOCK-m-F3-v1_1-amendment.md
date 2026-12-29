# LOCK-m-F3 v1.1 — amendment to LOCK-m-F3 v1.0 (Q-F3; ADDENDUM-m3 v0.3 §2.5 (5))

*It amends LOCK-m-F3 v1.0 (`LOCK-m-F3.md`, `a89a4fa`), whose bytes are not edited: they are the campaign's
`lock_sha256`. ADDENDUM-m3's round (`04b2f0c`, `5c2efc7`) moved the analyzer that v1.0 §4 names, and the seat's build
read let that build stand (`results/raw/2026-12-26_addendum-m3-round-build-read_design-to-code_answers.md`). This file
names what moved and binds the preprint of record for v2. Code drafts it, the seat reads it, and it is committed on
the PI's word (the PI's routing of 2026-12-26, item 2). It licenses no model run and no VERDICTS session: that session
waits for the PI's own word, given after this commit (the routing of 2026-12-25, section M, item 6). Its own sha256 is
in its entry.*

## v1.1 §0. What v1.1 carries

- ADDENDUM-m3 v0.3 §2.5, item 5, verbatim:

  > 5. `LOCK-m-F3-v1_1-amendment.md` at root, generated not transcribed (v1.0 §0's manner), naming: `LOCK-m-F3.md`'s sha256 (v1.0's bytes, the campaign's `lock_sha256`); the new analyzer's sha256; G-ANL-F3's new artifact; this addendum's committed sha256; `p_analyze.py`'s new sha256 and G-ANL-p's artifact; the preprint of record for v2 {path, sha256, bytes, lines}, resolving v1.0 §4's "preprint of record pending" line (L:118). v1.0 §4's package and closure lines stand. `LOCK-m-F3.md` is not edited.

- **Generated, not transcribed.** A tool (`gen_v11.py`, Code's scratch), run on this file's parent commit, computed
  §1's sha256s from the files, each first found equal to its blob at that commit. The page is untracked, so its row
  comes from the file in the tree. The two values marked "was" come from p's analyzer at `af8d1ec` and from G-ANL-p's
  superseded copy. §2's four come from the functions named there. The tool took v1.0's values and line numbers from
  v1.0's committed text. Code typed the prose.
- **Conventions.** "v1.0 §N" is a section and "L:N" a line of `LOCK-m-F3.md`; "m §N" is a section of PROPOSAL-m v1.11.

## v1.1 §1. The hashes

| Binds | Path | sha256 | In v1.0 |
|---|---|---|---|
| the lock amended (v1.0; the campaign's `lock_sha256`) | `LOCK-m-F3.md` | `fe9518c7368fe1b34ee9e67f8ba663b1b3c7c02431b5f83d1b5d4b7e7b0c1aa6` | — |
| the analyzer (git blob `69ce7d2f4e0bff8e857b043482fb1df6bc8d55a1`) | `scripts/m_analyze.py` | `c140f654ac831666916a9eb501219577ef10745884a034b8710cc0393241800d` | L:130, `d347ea0c…5e48` |
| G-ANL-F3's artifact (re-run under ADDENDUM-m3, PASS) | `data/m/gates/G-ANL-F3.json` | `03972d5f0fbe225c1cba8ea09ba07775ec55485d2f00d9a5c759f4b97784d613` | L:137, `c2b87ab6…c08c` |
| ADDENDUM-m3 v0.3 (decision (17)) | `ADDENDUM-m3-qf3-verdicts-at-the-posting-they-reach-v0_3.md` | `960f1520d625ecfaea72c4f480533bb7dd99f7a4cf724e87a6565020db041421` | not named |
| p's analyzer (the posting's path) | `scripts/p_analyze.py` | `611191994a7c1f5e3a5f9febedfe45ce871909ab101f9d666b156a1fe44bb2d3` | not named (was `d3758fc4…7008`) |
| G-ANL-p's artifact (re-run under ADDENDUM-m3, PASS) | `data/p/gates/G-ANL-p.json` | `8fcc51d2687ffc17832e66866dc628c31b9f984a17802681e4926e7132478ff0` | not named (was `d285d776…5604`) |
| the preprint of record for v2 | `paper/PREPRINT-v2-sentences-of-record.md` | `040c5443790b0b84e6cc125370774af989a1c7b10504857f51ef9c4e38d24d11`; 6,910 bytes; 93 lines | L:118, "preprint of record pending" |

## v1.1 §2. What stands and what is superseded

- **v1.0 §4's package and closure lines stand.** Recomputed on the same commit with the functions of
  `valence_core/m/resume.py` and the analyzer, each equals its row in v1.0: m's package `7756dcf4…49bb`, mf3's package
  `098455d9…da13`, the Q-F3 closure `06a36cbf…63e8` and the base closure `a3bc7bb9…b22b`. The reader checks m's
  package and the Q-F3 closure in v1.0's text, not here.
- **Superseded in v1.0:**
  - the analyzer's row (L:130) and G-ANL-F3's (L:137), by §1's rows;
  - the VERDICTS reader's search for the running analyzer's sha256 in the lock's own text (L:300–302, L:852), by §3:
    the reader now finds it here;
  - the preprint row (L:118), by §1's last row, and the reading that m:298's "as edited for v2" "cannot exist before
    v1 posts" (L:9), by ADDENDUM-m3 v0.3 §2.6;
  - "the VERDICTS session waits for `POSTING v1` (10′)" (L:9, L:317), by decision (17);
  - "against the posted v1" in the v2 sentence table's row (L:144). The table is built at the VERDICTS session's
    start, before any checkpoint is read, against the preprint of record for v2 (ADDENDUM-m3 v0.3 §2.6; PIN-V2-24).
- **The stage licence is not moved.** It too looks for the running analyzer's sha256 in the lock's own text
  (L:300–302, L:846, L:848). It finds v1.0's, so it refuses any further Q-F3 stage on a model. That is right: none is
  left to run (the seat's build read, Q4).
- **Not corrected:** the texts of v0.2 and v0.1 that v1.0 keeps verbatim. They name the superseded blobs (L:386,
  L:393, L:631, L:638, L:657, L:711, L:888), anchor the analyzer on the old blob's lines (L:700, L:981, L:989, and the
  PIN table, L:1359–1385), and list PIN-V2-12 with "the posted v1 precondition" (L:1338). They stand as the record of
  their dates.
- On a superseded line this file is of record. Every other line of v1.0 stands.

## v1.1 §3. How the reader uses this file

- Q-F3's VERDICTS session passes it beside v1.0. This is a part of the command line; the session's other inputs (the
  v2 table, the decisions and adjudication-reads files, the checkpoints) are named in its entry:

```
verdicts --unit Q-F3 --lock LOCK-m-F3.md --lock-amendment LOCK-m-F3-v1_1-amendment.md ...
```

- The reader refuses without it. It must be committed at HEAD and name v1.0's sha256 and the running analyzer's
  (PIN-V2-12).
- The reader knows this file by its content, and records its path and sha256 in the output's `lock_amendment`. The
  record knows it by its path: this file's entry and the VERDICTS session each assert `LOCK-m-F3-v1_1-amendment.md`
  (the seat's build read, Q1).
- The campaign stays bound to v1.0's bytes, not to this file.

## v1.1 §4. The preprint of record for v2

- It is the PI's page of claim-bearing sentences: one untracked, frozen file at §1's path, private until the posting
  unless the PI says otherwise (ADDENDUM-m3 v0.3 §2.6; the routing of 2026-12-25, section M, item 3).
- Code re-hashes it at each use. Bytes other than §1's are a STOP before the v2 table is built.
- The v2 table is committed, as the reader requires, so the text of its rows is public from that commit.

## v1.1 §5. What follows

1. The PI's word for the VERDICTS session.
2. In a window: the v2 table built against the page, values-checked and committed; the reader's run; then `PROPOSAL-m
   Q-F3 — VERDICTS` and `— secondary DVs` (m §8 step 19), with the record that ADDENDUM-m3 v0.3 §2.3 asks for and one
   blind values-check.
3. The seat's full read, and the run list's ruling.
