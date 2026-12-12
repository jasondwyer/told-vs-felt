# s — step 8: check (a) under D3's bitwise, the campaign's rel/TAU, G-TIME-s with no end line (code → design)

*Code (the n-build session), PI date 2026-12-12, on the coordinating session's W1 grant, which asks for one block
for the seat holding three items before the launch sets freeze: the two that Code's W1 request flags for the seat
(`request_w1.md`, `2167106a…8df1`, 204 lines, in Code's scratch, which the coordinating session read whole;
`rq:N`), and the pod session's case of G-TIME-s ending with no end line, from its note's section 3 as the
coordinating session relayed it on 2026-12-12, which Code answered by message (`reply_v1.md`, `8c9119a9…6ca8`, 51
lines, in Code's scratch; `rp:N`), as it answered the pod session's word on the chain's form, relayed the same day
(`reply_v2.md`, `ba4ed41f…ab02`, 19 lines, in Code's scratch; `rp2:N`). Read whole: the seat's raw of 2026-12-11
(`…_s-step8-block-answers_design-to-code_answers.md`, `2dab2305…a4ed`, 73 lines; `ans:N`). Read at the lines
cited: the seat's raw of 2026-12-05 (`…_s-ganl-commit-order-D1-r3-notes-and-pi1-read_design-to-code_answers.md`,
`1fe05d30…3cc8`; `raw5:N`); the seat's raw of 2026-11-22 (`…_n-gver-record-read_design-to-code_answers.md`,
`cec42b74…f281`; `r22:N`); LOCK-s v0.1 (`LOCK-s.md`, `665c9a5f…79fe`; `LOCK-s:N`); at `3c85e72`,
`valence_core/s/runner.py` (`09f256ea…f6f2`), `valence_core/s/records.py` (`bed1b653…bef9`; `rec:N`),
`valence_core/s/schema.py` and `valence_core/n/hftiny.py` (`7594f815…c08c`); n's site-check raw of 2026-11-16
(`results/raw/2026-11-16_n-build_sitecheck_out.txt`, `485c4fcf…9650`, 45 lines); the step-8 driver as W1's kit
holds it (`scripts/s_sessions.py`, `2b1316ab…3866`, 2,277 lines; `drv:N`); and W1's outputs in Code's scratch,
the self-test's (step 3, 382 of 382; `16d9edff…e49b`; `st:N`) and the battery's (step 5, 175 of 175;
`95f7d7e9…e3fd`; `bat:N`). Nothing is built, changed or committed for it. Calendar dates only; the commit hash is
the record.*

## 0. The short form

- **Item 1, check (a) under D3's "each comparison bitwise equal"** (§1). Code's default (B): n's bound, 1e-4, for
  (a)'s twelve comparisons between the HF backend's paths and the adapter's own forward on the tiny config, each
  deviation recorded in `site.json`; (b)–(d) bitwise, as ruled. Or (A): (a) bitwise too, as drafted.
- **Item 2, the campaign's rel/TAU** (§2). Code's default (i): the campaign's lines masked as G-TIME-s's are (one
  printer, a case, a mutant). Or (ii): printed, as drafted.
- **Item 3, G-TIME-s ending with no end line** (§3). Code's default: the pod session's reading — nothing further
  starts, G-VER (s) included; the logs come back by name; a STOP to the seat; the pod's stop the PI's word (item
  9) — with G-TIME-s's records left on the volume, unlisted and unread, until the seat rules (A). Or (B): hashed
  on the box by the store's own file names after the end and copied back blind by that list; never a listing.

## 1. Item 1 — check (a) under D3's bitwise

- **The ruling** (ans:36): `site` runs LOCK-s §10's four checks, "each comparison bitwise equal, within one
  process and across two where §10 says so". Check (a) is "the HF backend against `adapter.forward`, on a tiny
  config" (LOCK-s:873).
- **The draft** (drv:970–1014): `site_tiny` builds n's tiny model (four layers, width 64, seeded, float32 on the
  CPU, no weights read) and compares the backend's prefill — the read position's logits and the captures at two
  layers — and its full path — the last row and the captures — with the adapter's own `forward` over the same
  ids, unsteered and under one injection on two spans: twelve comparisons, each `np.array_equal`, its largest
  deviation kept for `site.json` (drv:998–1002); `site.end` only when all four checks pass (D3).
- **n's note on these comparisons** (`valence_core/n/hftiny.py`:9–10): "every comparison within 1e-4, the
  deviation recorded, since a kept-last-logits forward and a full one need not agree bit for bit -- but for the
  site check, two prefills of one kind, exact". n's site check of 2026-11-16 ran n's form of them on its box
  within 1e-4 ("166/166 n selftest checks pass", its raw's section 2); n's self-test prints failures and the count
  only, so whether they were also bit-equal is not on record. (The raw's two hftiny FAIL lines are mutant m05's,
  killed as expected.)
- **The risk under (A):** a last-bit difference between a kept-last-logits forward and a full one, or between a
  cached continuation and a full forward over the same ids, ends `site` with no end line; the sitting stops
  before G-TIME-s, the pod start spent, on a difference n's check was built to tolerate. No laptop run settles it
  beforehand: n's tiny check is skipped on the laptop, where torch or transformers is absent (hftiny.py:6), and
  the box's CPU is the one that counts.
- **(B)** keeps D3's bitwise where it tests what D3 is for — (b)'s decodes and (c)–(d), computations of one kind
  within one process and across two — and gives (a), a check of the backend's paths against the adapter's own
  forward on a four-layer random model, n's bound, with each deviation on record. **Code's default: (B).**

## 2. Item 2 — the campaign's rel/TAU

- **The line** (`valence_core/s/runner.py`:264–269): one per call — its launch index, unit, arm, session, read
  and kinds, then `rel/TAU` and, for each of the call's records with a re-computation, its `rel` over TAU to
  three decimals (`-` when none), then `ms` and the call's duration. `rel` is the fidelity field's relative
  difference (`FIDELITY_KEYS`, schema.py:282, beside `absdiff` and `scale`); TAU is its bound, inherited from n
  (LOCK-s:471–472).
- **The draft:** G-TIME-s prints it masked, `rel/TAU <blind> ms` (drv:509, :1199–1201, :1416), Code's reading of
  D2 (rq:90; rq:105–106, "Code's reading: a read's number"); the campaign prints it as the runner does (drv:1447,
  :1468). D2 rules G-TIME-s's records and outputs (ans:35); no ruling covers the campaign's lines.
- **Why it matters:** the campaign's stdout is a raw that rule 27 commits under `results/raw/` before the pod
  stops, so before VERDICTS. Its `rel/TAU` is a number of each re-computed read, and the analyzer's TAU/4 row
  drops pairs by it (A9; bat:88: "the TAU/4 row drops a pair whose shadow re-computed above TAU/4"). Unmasked, a
  committed raw would carry an input of the analysis, call by call, before VERDICTS, beside records that stay
  closed.
- **(i)** masks it with G-TIME-s's printer: the line keeps its launch index, unit, arm, session, read, kinds and
  duration, and the report keeps its counters. **(ii)** prints it, as drafted: each re-computation's fidelity
  live on the box; the seat would then say how that raw is held before VERDICTS. **Code's default: (i).**

## 3. Item 3 — G-TIME-s ending with no end line

- **The ruling** (ans:37): G-VER (s) runs "on G-TIME-s's end line of any end state (COMPLETE, PAUSE or CAP — a
  pause is ruled after, and G-VER (s) is informative either way)". It names the three end states; a G-TIME-s
  that ends with none is not ruled.
- **The case:** `gtime` ends with no `gtime.end` — an uncaught error, a kill or a box fault, its PID gone — or
  with a line that `check_gtime_end` refuses (a file not at its sha256; drv:933–945), or refuses before its stage
  (exit 2; it makes its folder only after every refusal, the load included, drv:1395–1413).
- **The pod session's reading** (its note's section 3): "D4 names only the three end states. My reading: G-VER
  (s) does not start, and the copy-back and a STOP follow. The seat's, through you." The coordinating session
  suggests building it and declaring it here. D3 rules the same for `site` (ans:36): "a non-PASS end, or none,
  starts nothing — the sitting ends with the box's raws copied back and the difference is a STOP to the seat".
- **The code:** `run_gtime` writes the timing summary, the copy-back list and the end line last, after its stage
  returns (drv:1425–1435), and the runner writes no report for an invocation that dies (st:199); a G-TIME-s that
  ends with no end line leaves its records and arrays on the volume and no list of them. `gver` checks the line
  and its three files before its preparation and refuses without them, writing nothing (drv:948–958; st:345,
  st:348; exit 2).
- **Code's default, as the pod session reads it** (declared by message, rp:20–24): the chain's wrapper, which W3
  freezes, starts `gver` only when `gtime` exited 0, 3 or 5 and `gtime.end` exists (`gver` then checks it); else
  it starts nothing further and ends, its own end line naming `gtime`'s exit and the missing line. The logs come
  back by name (the wrapper's, `site`'s and `gtime`'s, whose lines are blind under D2), `site`'s outputs as on a
  PASS; a STOP goes to the seat; the pod's stop is the PI's word (item 9), not the wrapper's; nothing resumes
  G-TIME-s in the sitting.
- **The records after such an end.** **(A)**, Code's default: they stay on the volume with the capture arrays,
  unlisted and unread, until the seat rules; the volume persists, so nothing is lost, and the only list of record
  stays the command's own (D2: "the copy-back's list (names and sha256s as the box printed them) is in the G-TIME-s
  raw", ans:35). **(B):** they come back by name: the wrapper hashes, in `sha256sum`'s form, the store's files
  that are not capture arrays, by the names the store gives them — `identity.json`, `units.jsonl`,
  `invocations.jsonl` and one `<arm>__<direction>.jsonl` for each arm and direction of the stage's eighteen units
  (rec:121–137) — and the report (`gtime_report.json`, drv:498), each where it exists, into the G-TIME-s raw, and
  the pod session copies them back blind to item 8's folder by that list — a list the command did not write, so
  its own case in W3.
- **Not offered: a listing of the folder.** The seat's raw of 2026-11-22 (r22:22) keeps every cell on the volume
  "checked by name and digest" and "no cell root … listed, counted or compared against an expected set", since "a
  root on the volume can hold a `.nfs…` name for a moment", with "the copy-back by name". Declared, not asked:
  W1' brings G-TIME-s's own copy-back list to that form. `copyback` (drv:800–804) lists `<out>`; W1' builds the
  list from the names the command wrote, with a case and a mutant (rp2:11–17).

## 4. What each answer changes

- **Item 1, (B):** a comparison passes when its shapes agree and its largest deviation is finite and at most
  1e-4, a named constant, the deviation recorded as now; the rule in a function the laptop's self-test reaches
  with numpy alone (a case on each side of the bar, one for unequal shapes, one for a NaN) and a mutant, in W1';
  `site.json`'s form unchanged. **(A):** no change.
- **Item 2, (i):** `run_campaign`'s printer becomes G-TIME-s's; a case (a campaign line with a re-computed record
  prints `<blind>`) and a mutant, in W1'. **(ii):** no change to the code.
- **Item 3:** no driver change; the wrapper carries the reading, with its stand-in test (a `gtime` that ends with
  no line: `gver` not started, the wrapper's end line naming it), frozen in W3. (B) adds the by-name step and its
  case.
- Nothing here changes LOCK-s v0.1, the analyzer, PROPOSAL-s or any committed file before the BUILD.

## 5. For the PI

- This block goes to the seat before W3 freezes the launch sets. W1 does not wait for it; W1' (certain: the D1
  draws) carries items 1 and 2 if the seat's word has come by then, else a later window does, before W3.
- The block is placed untracked under `results/raw/` in its own placement window, after W1's end notice and the
  coordinating session's close check, before it goes to the PI — the form raw5:54 sets: "a block is placed before
  it is given to the PI, whose word gates the commit, not the placement."
- n-build's calls since its W1 request are declared in the step-8 BUILD's entry; none is declared here.
