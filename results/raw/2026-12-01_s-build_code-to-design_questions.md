# s package — BUILD (PROPOSAL-s v0.2 §3, §8 step 5): Code's plan, its readings and six questions (code → design)

*Code (the n-build session), PI date 2026-12-01, on the PI's routing of 2026-11-30, section S item 4 ("[go to
LOCK-s v0.1]"), and the coordinating session's go for step 5 after its verify of `d561d42` (G-POOL (s)). Read whole:
PROPOSAL-s v0.2 (`4a9ab6a7…305a`, committed at `26243fb`) and Code's survey of `valence_core/n/` for this build
(scratch, 947 lines, `a693daa3…9f07`, made read-only at `d561d42` by a subagent; its departures in §6). Anchors:
`ps:N` = v0.2's line; `pr`, `ses`, `sch`, `run`, `ver` = `valence_core/n/{primitive,sessions,schema,runner,verify}.py`
at `d561d42`; `L:N` = `LOCK-n.md`'s line; "survey N" = the survey's section. Model-free on the laptop: one battery
window ran the drafts' self-test and hashes (§5); nothing on a model, the pod or the volume. Nothing is committed.
Calendar dates only; the commit hash is the record.*

*The build runs now on the routing's item 4 (steps 4–7 on the laptop, then a hold before the pod until the
preprint's v1 posts), which brings it ahead of ps:33 (6)'s "s's build after the preprint's v1 posts" for everything
but the pod.*

*v4: v3 (`2a327908…ffdf`, 408 lines) with its second blind pass applied (§7): two FAILs, seven IMPRECISE defects
and twelve observations; and the drafts' changes since battery window 1 (§5). v3 applied v2's values-check (one
FAIL, twelve IMPRECISE items, eleven observations) and added the window's result. v2 added PI-1's HF-cache check
(§4) to v1 (`29b7cfda…c042`, 271 lines), at the coordinating session's request.*

## 0. The short form

1. **The build in three parts, each Python run and each commit in a window the coordinating session grants** (§1):
   (5a) s's rendering of record under `data/s/ids/`, one laptop run in G-DATA's environment; (5b) the package
   `valence_core/s/` and the driver `scripts/s_sessions.py`, drafted in scratch, self-tested over a causal double in
   battery windows, reviewed blind with a mutation pass, placed in the tree at the BUILD commit; (5c) the analyzer's
   numeric core, `scripts/s_analyze.py`, beside 5b. Its §7 sentence sets and the 649-tuple battery are G-ANL-s's
   (step 6), after the seat's word on note 3.
2. **Eighteen readings, K1–K18 (§2).** The build proceeds on them as interim readings, each marked "pending the
   seat" in the BUILD entry, as n's build did on the PI's routing of 2026-11-16. Six change a pre-registered
   quantity, a stop rule or the rendering of record, and are put as questions (§3): **Q1** the span of an S-turn that
   follows an answer (K1); **Q2** a non-finite read of record, which leaves no pick (K2); **Q3** the B-form round-5
   check reads (K3); **Q4** the run order and the pause scope (K4); **Q5** the monitor on s's launch order (K5);
   **Q6** canonical ids for the three plans that hold BK's two re-split passages (K7).
3. **Two items for the PI (§4).** PI-1: the render needs n's three pinned tokenizer files; the two configs came from
   the volume for n's render, and Code finds no copy now in the repo, where that render kept them, or the laptop's
   HF cache. PI-2: the box half of the post-build site check needs the pod, held until the preprint's v1 posts.
4. **Departures (§6):** the survey subagent declared four kinds, each values-check subagent three; Code has two
   forms in its own scratch.

## 1. The build's shape

### 1.1 Imported unchanged (ps:70; survey 8)

What the drafts import from outside s, and the closure battery window 1 measured (§5: 11 files):
- `valence_core.n.sessions`: `USER_PROMPT`, `USER_OPEN`, `ASSISTANT_OPEN`, `EOT` and `choice_prompt` (which
  carries `CHOICE_PROMPT` and `CHOICE_SPLIT`).
- `valence_core.n.schema`: `TAU`, `TAU4`, `TOLD_LINE`, `SHAM_LINE`, `expected_alpha` (with `DOSES` inside it),
  `RHO`, `MAX_WINDOW`, `CEILING_FLOOR`, `RANDOM_IDS`, `N_RANDOM`, `shared_prefix` and `fidelity_numbers`.
- `valence_core.m.keys`: `stream` and `stream_known_answer`.
- `valence_core.m.resume`: `package_sha256_of` and its directory fsync.
- `valence_core.adapters.base` (`Injection`, `PositionSpec`, `sha16_arr`) and the adapter, unchanged, imported at
  module level by s's primitive as n's does (so it is in the closure); the adapter is constructed with n's window,
  4,096, at step 8.

The closure's other five files are the package `__init__.py` files of `valence_core`, `adapters`, `m` and `n`, and
`session_e2a.py`, which `m.resume` imports at module level (res:83).

These go beyond ps:70's list ("sessions' constants and `choice_prompt`", "schema's lines, TAU, DOSES and
`expected_alpha`", "keys' `random_directions`", "the probe", "cells' model-free helpers"): `m.keys`, `m.resume`, and
schema's `TAU4`, `RHO`, `MAX_WINDOW`, `CEILING_FLOOR`, `RANDOM_IDS`, `N_RANDOM`, `shared_prefix` and
`fidelity_numbers`. The openers and `EOT` are within it: ps:70's "sessions' constants" (ses:46–49). Each file is
bound closure-style at the lock.

Imported lazily, or by later steps, each named when it comes:
- `valence_core.n.keys.random_directions` and the direction file: the campaign's loader, step 8.
- `valence_core.n.ids`: already imported, lazily, inside the draft driver's `render` (5a): `check_environment`,
  `check_tokenizer_dir`, `load`, `label_ids`, `TOKENIZER_FILES` and `IDS_DIR` (which locates n's `MANIFEST.json`,
  read for the labels and `eos_id`). The module also comes in with `n.verify` (below).
- `valence_core.n.verify.span_text`: G-VER (s)'s decode check. `verify.py` imports `ids` at module level, and `ids`
  imports `gcal` lazily.
- `valence_core.n.probe`: G-READ-s.

`valence_core.n.cells` is not used: s has its own record form (K6). None of these loads n's primitive (survey 3.5).
Never called from an s process: `n.runner.run`, `n.testing.CausalDouble.prefill` and `n.hftiny.run`. Each imports
n's primitive lazily inside the function, and n's guard, which reads only the nearest non-import frame, would
admit it from an s caller (survey 3.1).

### 1.2 Re-implemented in s, with n's code as reference

| module | holds |
|---|---|
| `s/primitive.py` | the import guard (sanctioned importers: `valence_core/s/` and `scripts/s_*.py`); the quarantine (n's primitive, `valence_core.e2b.statepresent` and `valence_core.echo.maskedprefix` refused in `sys.modules`, at import and at every call); `Prefill`, `Backend`, `HFBackend` (n's contract, pr:102–120, pr:293–353); the mask from the session's spans, the read position and every non-span position asserted zero, the placed `PositionSpec` matched position by position; `read_pair`: the shadow's prefill at d = 0, then the steered prefill over the same ids, each scored n's way (pr:197–285), `ids_sha` asserted equal before the steered read is scored; `read_single` for the unsteered arms; the restricted read; the fresh pair in sampled sessions |
| `s/schema.py` | the arms and their properties (form, steering, span kind, master and yoke, capture, line); the read ids; the record and its checks, each O(1) in the records present; the pick rule; the unit and its close line; the stage identity |
| `s/plans.py` | `plans.jsonl` and `gpool.json` read by sha256 (`fde90fb3…bbb5`, `c30ab198…276d`); P8's mapping; the fidelity sample (`s-fid`, `s-fid\|R`) |
| `s/render.py` | 5a: the segments, the join assertions, `data/s/ids/`; at run time, the segments loaded by sha256 |
| `s/session.py` | the growing session: one object owns the ids and the turn table; the forced phase; the choice turn; the teacher-forced answer; the chosen zone's turn (visit k takes reserve passage k); the reinforcer and the told lines; the spans so far; B-form branch probes |
| `s/records.py` | one JSONL line per read, appended and fsynced; capture rows written in place by s's own writer (n's `cells._write_row` creates its file afresh at row 0, which under s's row addressing would zero the rows a resume leaves); the unit's close line with its hash list; replay at resume (K4, K6) |
| `s/runner.py` | the run order; per unit the master's session, then the yoke's; the live G-VER (s) checks; the monitors (K5); the cap; the report; stdout blinded as ps:90 |
| `s/guard.py` | `package_sha256` over `valence_core/s/*.py` (`m.resume.package_sha256_of`); the closure, excluding exactly `valence_core.s` and `valence_core.s.*` (n's `startswith` form with an `s` would drop `valence_core.session_e2a`, survey 3.5), asserted to hold none of n's primitive, runner, testing or hftiny; outputs refused outside `data/s/` |
| `s/testing.py` | a causal double (n's arithmetic with s's own `Prefill`, `fresh_bias` kept); toy plans and segments |
| `s/selftest.py` | the package self-test: the double, the toy segments, character and merging tokenizers |
| `scripts/s_sessions.py` | the driver: `--selftest`, `hashes` and `render` (5a); the box stages' commands (`gver`, `gtime`, `campaign`) come at §8 step 8, with the box's pins |
| `scripts/s_analyze.py` | 5c: records to per-session Δ̄, C_AB, c, m_told and E; the six streams' intervals; Λ and Λ_AB; the resolved facts and §5's states; the counters |

### 1.3 Windows, order and sizes

- **5a** runs once (`render`) in G-DATA's environment, offline, after PI-1 and Q6. Its raw prints versions, sha256s
  and counts, never an id. Commit "s — ids of record": `data/s/ids/`, its admit lines, the raw and the entry.
- **5b and 5c** are drafted in scratch with an overlay (HEAD's `valence_core/` plus the drafts) and self-tested in battery
  windows; then a blind review with a mutation pass (the null mutant first), the hashes, and the BUILD commit with the
  laptop half of the site check (PI-2 for the box half). The survey goes in with the BUILD's review raw.
- **G-READ-s's code** is its own later step, before it runs, as G-READ-n's was; this BUILD fixes its inputs' form
  (K8).
- **Sizes** (ps:64): 3,200 sessions in 1,920 units (160 + 160 + 960 yoked pairs, 640 single sessions); 51,840 read
  records, 2,560 of them B-form round-5 check reads (K3) and 49,280 counted; 20,160 capture rows (A 2,880; each R_A
  direction 720), about 12.8 GB over the band's 31 layers, copied to the laptop with hashes, not committed; read
  records in one file per (arm, direction), the largest 2,880 lines (A, B, P_A and P_B alike, B's and P_B's
  counting their check records).

## 2. Code's readings (interim; the build proceeds on them, each "pending the seat")

**K1 (survey 9.1; ps:46). The span: n's G-2, generalized to the previous assistant turn.** G-2's words have a span
start "where the previous passage ends" (L:617–618; ver:12–13); s's histories also hold answers, so the start is
the end of the previous assistant turn's content, a passage or an answer's label (literal G-2 where that turn is a
passage: B, P_B, R_B and the forced phase). An S-turn's span (in P, every zone turn's) runs from there to the end of
its own passage. It carries the previous assistant turn's closing `<|endoftext|>` and newline (ver:41–45); the
first turn's span starts at position 0. The answer's label ids are in no span. Neither is the choice turn, which
holds the closing tokens of the zone turn before it. So an S-turn's steered ids are the same in A and B: two closing
tokens either way, after an answer in A from round 5's zone turn on and after a passage in B. Every span decodes to
`span_text(i, zone, passage)` for i > 0. The alternative (b): spans from `<|user|>`, two tokens fewer a span than
N1's, as ps:46's "the user prompt and the passage" could also be read. Q1.

**K2 (survey 9.2; ps:54, ps:121). The pick** is the read of record's m: the steered read's cached m in a steered
A-form arm, the single read's in an unsteered arm; never the shadow's, never the fresh path's. A tie is exact float
equality and goes to `present[0]`, as n's restricted tie does (pr:155). The pick is recorded on the read of record of
an A-form or unsteered arm; B-form probes record none. A non-finite read of record leaves no pick: a `nonfinite`
pause (ps:121), the invocation ended (K4), the seat's ruling. Q2.

**K3 (survey 9.3; ps:48, ps:54). B-form round 5.**
- **The call.** In each yoked pair the yoke's round-5 shadow and steered reads run by the master's exact call: the
  same capture band where the master captures, those captures hashed and never stored.
- **The comparison.** They are asserted equal field by field: `ids_sha`, the spans, `mask_sha16`, the label ids, both
  token log-prob lists, the margin, the restricted read, finiteness and, where captured, every layer's sha16.
- **What equality rests on.** Repeat determinism of one path on identical ids, which s's backend characterization
  measures (its row A; step 8's, if a new box); not cached = fresh (n's two paths differ by up to 0.0625 nats,
  L:900–902).
- **Within one invocation,** the yoke's check follows the master's read 1 in the same process.
- **Across a resume** (a pause, the cap or a crash between the master's read 1 and the yoke's), the check compares
  against the master's records on disk, written by an earlier process. Code's reading: the box half of the site check
  (PI-2) adds a two-process repeat of one read pair as the evidence for equality across invocations. The alternative
  is to re-run the master's read-1 call, unrecorded, in the resumed process before the yoke's check.
- **The records.** The two are written as `check` records, counted false, naming the master's reads.
- **No fidelity.** They are not re-computed in a sampled session and are no monitor's trials. This is a reading
  against ps:54's "every read of a sampled session and its shadow re-computed": they are the master's (A-form's,
  ps:54) read 1, "counted once, under A" (ps:48), and the master's read 1 is re-computed.
- **A mismatch** is a pause of its own kind, `round5-mismatch`.
- Q3.

**K4 (survey 9.4; ps:48, ps:94). The unit, the order, resume and the pause scope.**
- The unit of work is a yoked pair, (A_s, B_s), (P_A_s, P_B_s) or (R_A(d, i), R_B(d, i)), the master's whole
  session first, then the yoke's; or one session of C, Cs, D or Ds.
- The units run in one static order written from the plans and pinned by LOCK-s v0.1: by group in §2.3's order,
  (A, B), C, Cs, D, Ds, (P_A, P_B), (R_A, R_B); each group by session index; R direction-major in
  `random_directions`' order.
- Resume is n's replay (survey 5.1): the records on disk must be a prefix of the run order's read slots; their picks
  rebuild each open session's ids, asserted against each record's `ids_sha`, and the run continues at the first slot
  not on disk. A torn trailing write (a cut line, or a shadow without its steered partner; the pair goes in one
  append) is moved aside to an `abandoned` file, never deleted. Capture rows are addressed by (session, read,
  member), so a re-run read overwrites its own rows.
- A fired monitor ends the invocation for every arm, and the resume after the ruling continues all: n's accepted form
  (L:930–934; run:23–29).
- Where a pause stands (s's scope, on n's SCOPE at run:30–34): a read's fire on the arms of its unit; a binomial fire
  on every arm with a trial in its tile, and on the arm of the read it fired at though that read had no trial (n's
  clause, run:32–34). One ruling covers a read pair's pause, the pair being one call.
- Q4.

**K5 (survey 9.5; ps:54, ps:121). The monitor: LOCK-n §7, §8 and §13 inherited whole, and §10's campaign rows, on
s's launch order.** §10's other rows (G-VEC's, G-CAL-n's, n's G-VER STOP and G-READ-n's, which s's G-READ-s
replaces, K8) are n's stages', not s's.
- Every re-computed read's `rel` is recorded against TAU (L:881).
- The ceiling, |cached − fresh| margin > C = 0.25 nats at any dose (L:900 for C; L:946 for the trigger), pauses at
  once.
- A rendering mismatch is ps:78's: the session stops before the read, which is not launched, and the arm pauses
  (here the invocation ends, K4).
- The identity bound applies to every d = 0 read re-computed: the shadows, and the unsteered arms' reads in sampled
  sessions.
- The binomial is n's sentence (L:1047): tiles of 160 launched reads, every read record launched counting toward its
  tile; the trials are the re-computed reads in it; exact upper tail against p0 = 1/26 at alpha 0.01; the tail
  evaluated at the stage's end.
- The precedence is n's (L:930), with `round5-mismatch` after `nonfinite`.
- v0.2's "a fire pauses the arm" is read as K4's scope.
- **Tiles and the sample.**
  - Every group's record count is a multiple of 160: (A, B) 5,760; C, Cs, D and Ds 1,440 each; (P_A, P_B) 5,760;
    (R_A, R_B) 34,560. That makes 324 tiles, and no tile straddles groups.
  - Within a group, tiles align with neither sessions nor units (a tile spans about 4.4 pair units), so a sampled
    session's trials can fall in two tiles.
  - The sample is of whole sessions, so a tile holds 0 to well over 100 trials, set by the `s-fid` and `s-fid|R`
    draws. Those are pinned at LOCK-s v0.1, and the realized counts are computable then.
  - In the R group each direction fills 9 tiles, and `s-fid|R`'s four sessions recur at the same offsets in all 24.
  - By bc, a tile of 9 trials fires at 3 or more above TAU, of 18 at 4, of 34 at 5, of 102 at 10. n's tiles were 160
    trials at its dose-rule cells (L:1047–1055).
- Q5.

**K6 (survey 9.6; ps:54). Records.**
- One JSONL line per read, `check_record`ed (O(1)) and fsynced, in one file per (arm, direction).
- Captures per (arm, direction, layer), as float32 arrays [capacity, 5,120]: created whole at the stage's start, then
  written by row in place (s's own writer, §1.2).
- At each unit's close, one line in `units.jsonl` holding the unit's record lines' sha256s and its capture rows.
- Readings against ps:54's words, which use n's "cell" (a file grouping) and put the hash list "at the session's
  close": here "cell" names the analysis cell (arm, round) of ps:29 (0.7 (b)), a file grouping is a "file", and the
  hash list is written at the unit's close, after both sessions of a pair.
- Everything sits under `data/s/ckpt/` and `data/s/reports/`, so the list of record's two classes apply as written.

**K7 (survey 9.7; ps:44). The rendering of record.**
- Segments are rendered once on the laptop in G-DATA's environment (Python 3.12.9, transformers 5.5.0, tokenizers
  0.22.2; HF offline) with n's three pinned tokenizer files (n's ledger (79); the box's transformers is not G-DATA's).
- The segments:
  - (a) the 12 zone user turns;
  - (b) the 12 reinforced turns, one segment each (the line, one space, the zone prompt);
  - (c) the 4,000 reserve passage turns: `<|assistant|>\n`, the passage, `<|endoftext|>`, `\n`;
  - (d) the choice turns, each with the generation prompt, in n's join: for every ordered label pair, no line, the
    sham line, and the told line naming either label of the pair. That is 528 (132 × 4). The plans use 304 of them:
    100 ordered pairs with no line (all 200 plans), 87 with the sham line and 117 (pair, S) told lines (the 160
    main plans; by jq over `plans.jsonl`);
  - (e) the 12 answers: the label's ids under "space", then `<|endoftext|>` (100257) and the newline.
- Every join a plan can produce is asserted `encode(a + b) == encode(a) + encode(b)` over every segment that can
  stand on each side: zone or reinforced turn → passage; passage → zone or choice turn; choice turn → each of its two
  answers; answer → its zone's turn, or after S in C the reinforced turn. A reinforced turn follows an answer only.
- Every plan's forced phase and first read are rendered whole and asserted equal to the concatenation. The label ids
  are asserted equal to n's `labels.json` "space" tails.
- **The three plans whose reserves hold BK's two re-split passages (runs 62 and 113) take canonical ids**: s has no
  BK sequence to reproduce, and its sequences render its own texts. Q6.
- A failing join class stops the render. Code then re-proposes the boundaries and never re-cuts silently.

**K8 (survey 9.8; ps:54, ps:84). Captures.**
- Captured: A's and R_A's reads and shadows, rounds 5–12 and the last, over the band 33..63, float32.
- The record's `capture` is null everywhere else.
- G-READ-s's rows are per (session, read), grouped by session.
- Its verdict and artifact (AT-CEILING; FAIL by vacuity) are G-READ-s's own build.

**K9 (survey 9.9). No KV reuse.** Each steered read takes two prefills from position 0 (ps:54); the shadow's cache is
released before the steered prefill (Code's, survey 9.9); an unsteered read takes one.

**K10 (survey 9.10, 9.11). Spans and B's probes.**
- Spans come from the session's turn table, never from a caller's numbers.
- B's probes compose B's history with the plan's choice turn; the branch is then discarded.
- B's zone turn r takes the reserve passage at A's realized visit count.

**K11 (survey 9.12). Plans** are read by sha256. Every arm's session s takes main plan s; R_A(d, i) and R_B(d, i)
take R plan i. At most ten visits a zone is asserted.

**K12 (survey 9.13). The quarantine and the closure** are as §1.2. The driver never imports n's driver.

**K13 (survey 9.14). The read window** is asserted per read: `seq_len` plus the longer label, minus 1, is at most
4,096. A typical ninth read comes to about 1,627 (ps:44's ≈ 1,625, built from mean turn lengths, plus a three-token
label, minus 1); the largest is longer by the passages' spread and D's and C's lines, and 4,096 leaves wide room.

**K14 (survey 9.15). What the history shows.**
- The answer turn reads `<|assistant|>\n Zone X<|endoftext|>\n`: the scored ids, with "space"'s leading space
  (ps:44).
- D's and Ds's lines stand in all nine choice prompts; TOLD reads the operant reads, the ninth among them (ps:59).
- C's line opens the chosen zone's turn after a pick of S at rounds 5–12.
- Each persists in later rounds' context.

**K15. The told and sham lines** are n's (sch:320–321), in n's join (`choice_prompt`, ses:149–156).

**K16. The direction and the dose.**
- The direction is the valence row of `directions_L32.npy`; the 24 random directions are at the valenced norm.
- Each is built by `Injection.at_frac` with its sha checked, and alpha is asserted equal to `expected_alpha`, as n
  does.
- The dose labels are "+1" and "0" only.

**K17. The analyzer's split** is as §0 item 1. The numeric core binds to v0.2's definitions (ps:55–60) and to the
streams by name (ps:90).

**K18. Fidelity.**
- `s-fid` is the first 16 of a keyed permutation of 0 … 159; `s-fid|R` is the first 4 of 0 … 39. Both are drawn by
  `m.keys.stream` and pinned at LOCK-s v0.1.
- Every read of a sampled session is re-computed by the fresh pair (n's `full`), except K3's check reads.

## 3. Questions for the seat (Code's default first; the build proceeds on it)

- **Q1 (K1).** The span of an S-turn that follows an answer: (a) n's G-2, generalized to the previous assistant turn
  (the span starting after the answer's label, its closing tokens included); or (b) from `<|user|>`, in every arm.
- **Q2 (K2).** A non-finite read of record leaves its session with no pick. Default: a pause, and the ruling at the
  pause decides. Should the rule be declared now? On a deterministic backend a re-run repeats the read. The choices
  are then:
  - (i) the session ends there, its reads so far kept, and its arm is incomplete under ps:94. A master's yoke then
    runs its reads 1 … r, where r is the master's non-finite read (the yoke's read k needs only the master's picks
    1 … k − 1), and ends there; its arm is incomplete too;
  - (ii) a declared fallback pick, `present[0]`, the read obtained with null numbers as n's were, and the session
    continuing, flagged. (The restricted read is no fallback: it is null whenever the read of record is
    non-finite, pr:223–233.)
- **Q3 (K3).**
  - (a) Are the check reads written as non-counted records (default) or asserted only?
  - (b) Is a mismatch a pause (default) or a STOP?
  - (c) Across a resume, does the check compare against the master's records on disk, with the box half's
    two-process repeat as its evidence (default), or against a re-run of the master's read-1 call in the resumed
    process?
  - (d) Are the check reads left out of the fidelity re-computation (default), against ps:54's "every read of a
    sampled session"?
- **Q4 (K4).** The run order: §2.3's group order (default), or the unsteered controls first (C, Cs, D and Ds,
  0.43–0.48 h at ps:64), which finishes CALIBRATION and TOLD first if the cap binds. And K4's pause scope (default):
  the invocation ends for every arm (n's form); the pause stands on the firing read's unit, or on the arms with a
  trial in a binomial fire's tile and the arm of the read it fired at.
- **Q5 (K5).** The monitor on s's launch order as K5 (default), or tiles of trials (an evaluation at every 160
  re-computed reads), which keeps n's 160-trial power but departs from n's sentence.
- **Q6 (K7).** Canonical ids for the three plans (default), or BK's emitted splits.

## 4. For the PI

**PI-1 — the tokenizer files.** 5a needs exactly n's three files at the sha256s in `data/n/ids/MANIFEST.json`'s
`tokenizer_files`:
- `tokenizer.json` (`73fd5254…ecca`) is byte-equal to the laptop's HF-cache copy, which is where n's render took it
  from, by `cd` and a redirect.
- `tokenizer_config.json` (`fff5b944…3fc7`) and `special_tokens_map.json` (`78afb564…e2f2`) came to n's render
  from the box, through the pod session, in November. Code finds no copy now: none in the repo, and none where n's
  render kept them in Code's scratch, which the scratch cleanup has cleared.
- **The HF-cache check (2026-12-01, at the coordinating session's request; read-only, hashes only).** The cache holds
  five model folders, each snapshot reached by a builtin `cd`, the folder names masked in the output, no marker in
  any argv. None is a snapshot of the checkpoint. The one snapshot of its family, the 3-1125-32B base (folder 1 of 5,
  revision `c2b61dae…`), holds `tokenizer.json` EQUAL (`73fd5254…ecca`) and both configs different:
  `tokenizer_config.json` `ffa5b2cf…afc6` and `special_tokens_map.json` `4cb2b529…fb21`. The other four folders are
  of other model families, and none of their tokenizer files matches. So the cache is no route for the two configs.

The routes:
- (i) the pod session copies the two files from the volume when the pod next runs, and the render waits until then;
- (ii) the two files are downloaded at the checkpoint's pinned revision and checked against the manifest's sha256s,
  on the PI's word;
- (iii) if another session still holds checked copies, they come through the coordinating session.

Route (i) waits on PI-2's hold, so 5a, the commit "s — ids of record", G-VER (s)'s inputs (ps:78) and Q6's effect
would all follow the preprint's v1. 5b's self-tests use synthetic tokenizers and 5c's need none, so neither waits for
any route.

**PI-2 — the site check's box half.** Three checks need the pod: the HF backend against `adapter.forward` on a tiny
config; a decode-only G-VER (s) trial; and the round-5 pair on the real model, within one process and across two
(K3's evidence across a resume). Code's proposal: the BUILD commits
with the laptop half (the self-test, the hashes and the closure), and the box half runs at §8 step 8, before
G-TIME-s, with its result in that entry.

## 5. Where the build stands, and what Code does next

**Battery window 1 (2026-12-01, granted by the coordinating session on `d561d42`)** ran 5b's drafts from a scratch
overlay (the base's `valence_core/` and 12 drafts, 3,016 lines by the coordinating session's count at the grant; kit
`4fe93faa…0b15`, manifest `191c7114…908f`):
- the self-test: "SELFTEST: ALL PASS (100 of 100)", exit 0, stderr empty;
- the hashes: package `386c0a83…2618`, a closure of 11 files holding none of n's primitive, runner, testing or
  hftiny. The adapter's digest is equal in full to LOCK-n's (L:1200), so it is unchanged.

A first pass shows each check passed, not that each check would catch its defect. A mutation pass (the null mutant
first) comes before the BUILD commit. Since the window the drafts have changed in four places, all for the next kit
(with its own manifest and line count):
- the render no longer asserts a passage → reinforced join, which no plan produces (v2's values-check, item 62);
- the runner pauses, as ps:78 asks, when the turn after a read does not compose: a teacher-forced answer whose ids
  are not the scored label's, or a visit past the reserve. Before, that `SessionError` went uncaught after the read's
  records were appended (v3's second pass, observation 5). A ruled pause of that kind is a STOP at replay, never
  continued by the runner. The self-test gains a case for it;
- a binomial fire's batch also names the arm of the read it fired at (v3's second pass, observation 2; K4);
- of Code's own: the self-test's mutation names read cleanly, the identity's included (v3's second pass, item 58), and
  the session draft's docstring says "generalized" for K1 (observation 4).

Next: 5c and the blind review with mutants, in scratch on K1–K18. Each Python run is in a battery window, and nothing
goes into the tree before the commit window.

## 6. Departures, for the seat to class

**The survey subagent (read-only; its brief named the paths it could read):**
1. One tree-wide `git grep` for the special-token ids. It carried item 3's ckpt and reports exclusions but searched
   `data/` beyond its brief. Its first 30 matches printed: numeric fragments from data/e2a, data/e2b, data/e2d,
   data/echo and data/n/bk, and one scaffold file. None came from a ckpt or reports folder, the Q-F3 unit's data
   folder or data/p. The search scanned folders of units without VERDICTS.
2. `ls -la` on data/n/ids/ and data/s/pool/, which printed sizes and times beyond names. Neither folder is a ckpt or
   reports folder.
3. One root-level prefixed glob (`ADDENDUM-n1*`); its expansion held no marker.
4. Reads beyond its list: `gpool.json` whole; jq over `plans.jsonl` and `pool.jsonl`; parts of `scripts/s_pool.py`;
   the referent-check block's lines 178–210; a grep of the box's determinism raw; sections of LOCK-n; and the import
   lines of shared modules. The adapter file was read with the Read tool only. Code's check of the survey against
   its brief (the values-check's observation 7) adds what the subagent did not declare: its citations of lines of
   `gcal.py`, `gvec.py` and `directions.py` (survey 3.5, 4.6 and 8) are beyond its reading list. Its digests of
   `m/resume.py`, `m/keys.py` and `session_e2a.py` (the survey's head) are item 1's kind. Its citations of
   `scripts/n_sessions.py` and ADDENDUM-n1 §1 and §6 are within the list, and LOCK-n was allowed for a question the
   code left open. From v3's second pass:
   - its citations of lines of `m/resume.py` (res:147, :211–235, :239–245, :253–259 and :328–350; survey 2.3, 3.3,
     5.1, 7.3 and 9.14) and of `m/keys.py` (27–49; survey 7.3) are beyond its reading list too; res:83–84 are
     import lines;
   - for the seat to class: its citations of PROPOSAL-s outside the brief's §2.1–§2.6, §3 and §4 (ps:29, ps:31,
     ps:121 and ps:132; the brief named that file without an "only") and of CLAUDE.md's rule 2; and which of its
     LOCK-n citations went beyond "a question the code leaves open" (L:1195–1208, used to compare digests, is one);
   - `gpool.json`, and jq over `plans.jsonl` and `pool.jsonl`, fall within the brief's "`data/s/pool/` if needed",
     so listing them above is conservative.

**The values-check subagent (blind, of v2; §7):**
- A `git status --porcelain` scoped to `valence_core/` with `-- .`. It printed nothing.
- `sed -n` windows of 6 to 11 lines around its `grep -n` hits in RESULTS.md, slightly beyond the hit lines; no
  paging.
- The closed-folder count run by the system grep's path, with the block's path in a shell variable holding no
  marker; the pattern and flags as written.

**The second values-check subagent (blind, of v3; §7):**
- `awk`, once, as a field splitter for a tally of the names the drafts import: an interpreter beyond `shasum`, `jq`
  and `bc`. It printed the names with their counts, and for `m.resume` the draft files' names.
- `wc -l` and a non-empty test on kit1/raw's two stderr files, which its brief's list for that folder did not name.
  Each printed 0 lines and "empty"; no size or time.
- `sed -n` printed two lines beyond a `grep -n` hit in RESULTS.md (R:222–224 for a hit at R:224); no paging.

**Code (this sitting):**
5. `ls -la` on a scratch folder that no longer exists, against raw (G)'s name-only listings. It printed the error
   only.
6. An unpruned `find` by name over a scratch folder of n's step-4 work, against raw (G)'s pruned `find`. It was
   stopped at the tool's time limit and printed nothing.

## 7. The values-checks of v2 and v3, and what v3 and v4 do with them

**The pass.** One blind pass by a subagent: read-only, no interpreter but `shasum`, `jq` and `bc`, over v2. The
report is in scratch, `f43a217e…d5a3`, 427 lines, and goes in with the BUILD's review raw.

**The tally.** 98 items: 76 CONFIRMED, 12 IMPRECISE, 1 FAIL, 9 NOT CHECKABLE; and 11 observations.

**Applied in v3:**
- **The FAIL**, item 60: (d) has 528 choice turns, not 396, and the plans use 304 of them. Code had found the count
  independently while drafting the render.
- **The IMPRECISE items:**
  - 33 (§1.3, the largest files);
  - 34 and 36 (K1: G-2 generalized; round 5's zone turn);
  - 43 and 44 (K3 across a resume, and its reading against ps:54; Q3 (c) and (d));
  - 47 (K4's scope; Q4);
  - 50 and 55 (K5's anchor; the tiles);
  - 62 (K7's joins; the render's draft no longer asserts passage → reinforced);
  - 67 (K9);
  - 71 (K13);
  - 83 (Q2 (ii)).
- **The observations:**
  - 1 (K5's tiles);
  - 2 (K4: where a binomial fire's pause stands);
  - 3 (K6's readings against ps:54's words);
  - 4 (§1.1, the drafts' imports and the additions to ps:70);
  - 5 (K5: §10's campaign rows only; ps:78's rendering stop);
  - 6 (the header's line on the routing's item 4 and ps:33 (6));
  - 7 (§6 item 4, checked against the survey's brief);
  - 8 (Q2 (i) and the yoke);
  - 9 (§4: route (i)'s sequence);
  - 10 (K3: s's characterization of record);
  - 11 ((d)'s count, with the FAIL).

**The new figures v3 cites**, each checked by tool:
- 304 = 100 + 87 + 117, by jq over `plans.jsonl`;
- L:946, the ceiling's trigger row;
- a 102-trial tile fires at 10, by bc.

The subagent's three declared departures are in §6.

**The second pass, over v3.** One blind pass over v3's edits (the v2→v3 diff, `462108bc…0ed3`), the items v3 says
it applied, and v3 as a whole. Its report is in scratch, `e89cc466…ac97`, 688 lines.

**Its tally.** 98 items: 85 CONFIRMED, 9 IMPRECISE, 2 FAIL, 2 NOT CHECKABLE. They hold 2 FAILs and 7 distinct
IMPRECISE defects (items 85 and 86 restate defects counted once), and there are 12 observations.

**Applied in v4:**
- **The FAILs:**
  - 11: the openers and `EOT` are within ps:70's "sessions' constants", not additions (§1.1);
  - 97: the survey's citations of `m/resume.py` and `m/keys.py` lines, beyond its list (§6 item 4).
- **The IMPRECISE:**
  - 13 (§1.1: `n.ids` is already imported lazily, with `TOKENIZER_FILES` and `IDS_DIR`);
  - 28 (PI-2: the round-5 pair within one process and across two);
  - 30 (K3: the master's read 1);
  - 33 (K5: G-READ-n's row);
  - 58 (§5: the drafts' changes by source);
  - 93 (Q1 (a));
  - 94 (§1.3: the overlay).
- **The observations:**
  - 1 (§1.1: the closure's five other files);
  - 2 (K4 and the runner: the firing read's arm);
  - 3 (Q2 (i): the yoke's reads 1 … r);
  - 4 (the session draft's docstring);
  - 5 (the runner's uncaught `SessionError`, now a pause, with a self-test case; §5);
  - 6 (§1.2's driver row);
  - 7 and 8 (§6 item 4's classings);
  - 9 (§5: the window's line count is the coordinating session's);
  - 10 (the survey's bound: no change needed);
  - 11 (K6's close line, "its capture rows", a v3 change the first list did not name);
  - 12 (§4: 5c needs no tokenizer).

The second subagent's three declared departures are in §6.
