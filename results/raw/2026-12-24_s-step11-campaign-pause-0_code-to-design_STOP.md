# s step 11 — the campaign PAUSED at its first binomial tile (pause 0): STOP for the seat's ruling (Code → design)

*The coordinating session, PI date 2026-12-24, HEAD `14973bf`. The campaign's sitting 2, under LOCK-s v1.0. Read: the
report's pause, counter, cap and count fields, and `campaign.log`, both open after the join's EQUAL and the log screen's 0
(the chain note's §13 (4)); committed files at HEAD. No margin, pick, scale, absdiff or capture was opened. `L:` is
LOCK-s.md, `Ln:` LOCK-n.md, `R:` RESULTS.md. Code adjudicates nothing.*

## Short form

- **What fired:** `fidelity-binomial`, the pre-registered monitor, at its first evaluation: 29 of 160 re-computed reads
  above TAU, where p0 = 1/26 expects 6.2 and a tile fires at 13. P(29 or more) is 4 × 10⁻¹².
- **What did not:** `fidelity-ceiling`, `identity-bound`, `nonfinite`, `rendering` and `round5-mismatch` are 0. So each of
  the 160 differences is at most C = 0.25 nats.
- **Everything before it passed:** the restart test, and the chain's manifest, self-test, hashes, lock pin and G-VER (s).
- **It is unlikely to be the last.** The plan closes 30 tiles and a tail (L:1135), each tested alone. If later arms run
  near this rate, nearly every tile pauses.

## The facts

- **The tile:** launches 45 to 1518. It is C's whole sample (16 sessions, 144 reads) and Cs's first 16 reads (sessions 5
  and 8; the sample, L:957). Scope C and Cs. The log at its launch:
  `1518 Cs|none|8 Cs s8 r7 single rel/TAU <blind> ms 655`.
- **On disk:** 1,519 records, C complete and Cs at 79 of 1,440 reads; 6 of the 60 files; 469,653 of the cap's 28,800,000 ms.
- **The same count elsewhere, on this box and checkpoint:** n's campaign, 0 of 3,637 trials, 48 evaluations (R:9724);
  G-TIME-s, 0 of 9; backend-ext-2, p0's source, 0 of 24 (Ln:886); backend-ext, under "bare", 10 of 24, its pause `p01`
  cleared as the measurement with no read excluded (Ln:1027).
- **What a ruling does in the code:** a resume needs one committed file per pause, and only its sha256 is read
  (`runner.py:504–509`). A ruled pause no longer stands, and its arms are then read like any other
  (`s_analyze.py:1964`, `paused_arms`). There is no form for "ruled, and the arms stay out".
- **No ruling can be given ahead:** the runner refuses one that names no recorded pause (`runner.py:504–506`). Each later
  fire ends the run and needs its own ruling and its own start.
- **p0, alpha and the tile are identity keys** (`fidelity_rule`, L:1104). Changing one is a new lock version, under which
  these 1,519 records cannot be resumed. They cost 7.8 minutes of the cap's measure.

## A possible cause, not checked

rel divides the difference by the scale, max(|log p(S)|, |log p(U)|) (Ln:884). TAU comes from BK's reads, whose mean scale
is 11.15 nats: there it allows about 0.20 nats. Where the model puts most of its probability on the two labels, the scale is
near 1 and TAU allows about 0.02 nats, below BK's own median difference of 0.031. So ordinary differences would pass TAU if
this campaign's scales are small. Its scales are blind before VERDICTS, so Code has not looked.

## Questions

- **Q1. Pause 0:** cleared, as `p01` was, or do C and Cs stay out? The second needs a code change (above).
- **Q2. The tiles to come:** (a) the lock stands, with one ruling and one start per fire; (b) a new lock version with p0
  measured on s's own reads, and the campaign run again from its first read; or another way?
- **Q3. Does the ruling need a look at the 160 reads?** Code can build a read-only tool that prints, per arm, the quantiles
  of scale, absdiff and rel, with no margin, pick or session value. Those fields are blind, so it needs the seat's license.
- **Q4. One pod session** (v2:82): the pod stops at this close, on the PI's standing word. Does n's ledger (90) carry to s,
  so that the same pod id, both respawn PASSes and the same backend identifier are one pod session?
