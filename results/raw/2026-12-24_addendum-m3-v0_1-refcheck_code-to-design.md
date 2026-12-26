# ADDENDUM-m3 v0.1 — Code's referent check, and the answer to its §2.1: STOP (Code → design)

*The coordinating session, PI date 2026-12-24, on the draft placed untracked at root
(`ADDENDUM-m3-qf3-verdicts-at-the-posting-they-reach-v0_1.md`, `3a8d9e83…8ced`, 8856 bytes), at HEAD `14973bf`. The PI has
not routed it; this check comes ahead of the routing, so nothing is committed. Read from committed documents and
`scripts/m_analyze.py` alone (`ma:N`, its line numbers at HEAD). Nothing of Q-F3's sealed files was touched, and no Q-F3
outcome is known here. Code adjudicates nothing.*

## Short form

- **§5's referents resolve,** each in the words quoted; decision number (17) is free; no `PROPOSAL-m Q-F3 — VERDICTS`
  entry exists.
- **§2.1: STOP.** The analyzer of record does not run Q-F3's VERDICTS at all without a posted v1. It refuses before it
  reads the campaign checkpoint, so there is no computed part left for "what the analyzer computes is of record", and
  §2.1's rule would have A1, A2 and A3 derived by hand, against m:318 ("VERDICTS are computed by the pre-committed
  analyzer").

## The STOP, in the code's terms

1. **It wants the first posting's own output.** `verdicts --unit Q-F3` exits 2 unless
   `data/m/verdicts/POSTING-v1_outputs.posted.json` is committed, of kind `posted`, with C7's bar at PASS (ma:4135–4145;
   PIN-V2-12). That file is the re-run on the posted text. The battery holds the refusal as required behavior
   (`no-v1-posting`, `v1-of-record-only`, `v1-posted-FAIL`; ma:10832–10837).
2. **It wants the v2 sentence table of record,** committed, naming a preprint in the repository at its sha256 (ma:4148–4162;
   PIN-V2-24: "built at that session against the posted v1, so before the outcome is computed"). Only a
   placeholder exists; the preprint of record is pending in the lock. So the PI's text would still come before Q-F3's verdicts, which §0.2 sets
   out to end, and §2.1's "the enumeration is made at the posting, on the preprint the PI places before it" is later than
   the analyzer asks for it.
3. **An edit of the analyzer does not pass under the lock as it stands.** The reader refuses unless the lock names the
   running analyzer's sha256 (ma:4131–4134), and refuses unless the campaign's `lock_sha256` is that same lock's
   (ma:2063–2064). The campaign is COMPLETE under LOCK-m-F3 v1.0, which names `d347ea0c…5e48`. A re-issued lock fails the second
   check; the lock of record fails the first for any changed analyzer. The lock's §11 gives the cost of a change: "the
   analyzer's sha256 moves, G-ANL-F3 is rebuilt and re-run and its artifact superseded".

## What does resolve without a posted v1

- **§7's v2 outputs themselves.** `posting --posting v2` reads no v1 posting output (ma:4344 on). It needs Q-F3's VERDICTS
  output and the v2 table that run read, so it waits on items 1 and 2 only.
- **Not the hit branch before f2.** On a hit the tuple must carry f2's result or f2's NOT-RUN (`check_f3`; f2 pending is
  not a value), so the first posting's outputs under §1's second paragraph would be by hand. §2.1's rule covers that.

## Questions

- **Q1.** Which way for items 1 and 3? The two Code sees: (a) the clause stands, and VERDICTS follow the first posting;
  (b) a hash-moving round licensed by the addendum: item 1's check moved to the addendum's own commit, the new
  analyzer's sha256 named by a committed document other than the lock (the campaign stays bound to LOCK-m-F3 v1.0), and
  G-ANL-F3 re-run, with a regression that nothing else in the reader's outputs moves. Another way is the seat's.
- **Q2.** Under (b), which preprint does the v2 table of record name, and when does the PI place it? Or does the table's
  requirement move to the posting too?
- **Q3.** On a hit, the first posting's outputs by hand and values-checked: as intended?

**A minor note for the commit entry:** A-p1 §1's last sentence also says that §8.2's v1 text is A-m1 §2.4 (a)'s; §2.2 (a)
of the draft supersedes that clause as well as the one §2.4 names.
