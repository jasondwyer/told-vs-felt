# s step 12 — G-READ-s's tool: what line 84, K8 and the dated note leave to the build (Code → design)

*n-build (Code), PI date 2026-12-29, HEAD `01c8b14`, origin's main. On the seat's Q4 (its raw `c04fa591…2a05`,
§5, four terms), routed by the PI on 2026-12-29 ("route as given"), through the coordinating session. Read at HEAD:
that raw; RESULTS.md's first entry (the dated note); PROPOSAL-s v0.2 (`4a9ab6a7…305a`) line 84, §5 and §8;
`LOCK-s.md` (`d741bba2…3759`) K8 (L:2428–2432) and v1.1 §4; ADDENDUM-n1 (`e979f8f2…5e03`) §6.2–§6.4; k's classifier
`valence_core/echo/probe.py` (`d90f9281…2b81`), `valence_core/n/probe.py` (`5fe409d8…54aa`) and
`valence_core/discrim.py` (`7d171ae7…de89`); `scripts/s_analyze.py` (`ffac183f…3176`): the artifact's form and
binding (:2165–2226), the state (:803–812), `load_campaign` (:1539) and VERDICTS' use of the artifact (:2993–3003);
the s package's `schema.py`, `records.py`, `runner.py` and `primitive.py`; G-READ-n's command at `0cc301d`, its
readings GR1–GR14 (the spec raw of 2026-11-25), its review and self-test raws of 2026-11-25, the seat's rulings on
GR3 and GR5 (the raw of 2026-11-26) and its out raw of 2026-11-27; set v3's close fill (n-build's, as accepted).
Not opened, listed, hashed or named: anything of the campaign, of v1.0's archive or of G-FID-s; nothing was read from
the box. Laptop only and model-free; the timing ran on synthetic rows. **Not finished:** the tool, its self-test and
its mutation pass are not written yet (section 6). Code adjudicates nothing.*

## Short form

1. **The committed text fixes** the contrast, the band, the classifier with its seeds, the 200 shuffles, the
   comparator, the three states (the analyzer's own rule, imported), the artifact's form and binding (the analyzer's
   own checks, run before the file is written) and the tool's place, `scripts/s_gread.py`, outside the s package
   (section 1).
2. **The timing** (section 2): about **7.6 h** on the laptop in one process. The shuffles take 7.4 h of it and enter
   no state; without them the run takes about 15 min.
3. **The build is on G-READ-n's form** (GR1–GR14), where s's texts allow it: one invocation, no resume; a lost run is
   started again whole and gives the same bytes, which the self-test will show; k's classifier unchanged, with no
   faster form of it; exits 0 and 1; n's printed lines; GR3's rule on what is read of a record, as the seat ruled it
   for n (section 3, R7–R11 and R14).
4. **Code's readings** (section 3): fourteen, each with its default in brackets and each the seat's to strike.
5. **What the tool does** at a CAP, at a PAUSE, with a file or a row missing, and at the ceiling tie (section 4).
6. **Four questions** (section 5): the shuffles with their cost, a non-finite read, the two lists' pins, the minimum
   for an AUC.

## 1. Fixed by the committed text

- **The contrast** (v2:84; K8, L:2431): A's steered reads against their shadows, one row per (session, read), grouped
  by session. A full A gives 160 × 9 pairs: 2,880 rows a layer, 1,440 of each label.
- **The band and the rows** (K8, L:2429; A-n1 §6.2): layers 33..63, 31 of them. A row is the read position's
  residual as the runner wrote it into `<arm>__<direction>.L<layer>.npy`, float32, at the row the record names
  (`capture.row`).
- **The classifier** (A-n1 §6.3; the dated note): k's `fit_lr` (seed 7, 300 iterations, rate 0.1, l2 0.01) through
  `kfold_auc`, grouped 10-fold by session at `cv_seed` 20261116. It is called as `valence_core/n/probe.py`'s
  `layer_auc`, the function G-READ-n used, unchanged.
- **The shuffles** (A-n1 §6.3, "200 label shuffles for the primary cells"): 200 on A's contrast at each layer, by k's
  `kfold_shuffle_null` at `shuffle_seed` 20260905 on the statistic's own folds. Each layer's 95th percentile and
  `above_null` are reported as `layer_auc` gives them. They enter no state: line 84's rule reads the medians alone.
  Their cost is question 1.
- **The comparator** (v2:84; A-n1 §6.3): each of the 24 random directions' steered reads against their shadows on
  R_A's own 40 sessions (720 rows a layer at a full R_A), on folds drawn at the same `cv_seed`, without shuffles.
  Each direction gets a band median; the comparator is the largest of them.
- **The state** (v2:84; s_analyze.py:803–812): `gread_state`, imported from the analyzer. PASS iff the band median is
  at least .90 and above the comparator's largest; AT-CEILING iff both are exactly 1.0; FAIL otherwise, and FAIL by
  vacuity where either is null.
- **The artifact** (s_analyze.py:2165–2226): `s-gread-v1` with its seven keys exactly. Its campaign block names the
  identity's sha256, A's and R_A's records files by sha256, the 775 arrays by name with their sha256s, the
  campaign's s package and its band; its per-layer table holds the band's layers once each, in order. Before writing,
  the tool runs the analyzer's own `gread_form_problems` and `gread_problems` on it, against the campaign as
  `load_campaign` reads it, and holds its state to `gread_state`, as VERDICTS will (:2996–3003). On any problem it
  writes nothing.
- **The tool's place** (term 3): `scripts/s_gread.py`, a file of its own; G-READ-n's command lived in n's driver
  (GR1), which term 3 rules out here. The tool imports the analyzer by path once the analyzer's bytes are v1.1 §4's
  sha256. Neither the driver nor the analyzer is edited; no sha256 of v1.1 §4 moves.
- **Its order** (term 4): the seat's ruling; then the commit, by path with the self-test's raws and the admit, after
  the close and before the tool opens a capture; the run in a window of its own.

## 2. The timing

Measured on the laptop (Apple M4 Pro, 14 CPUs, 48 GiB; the venv's Python 3.12.9, numpy 2.5.1 on Accelerate), at the
real shape on synthetic rows 5,120 wide, through `layer_auc` without shuffles:

| One AUC | Rows | Seconds, mean of 8 (range) | Peak RSS |
|---|---|---|---|
| A, one layer | 2,880 | 4.277 (4.201–4.348) | 613 MiB |
| R_A, one direction and layer | 720 | 0.911 (0.897–0.926) | 249 MiB |

- A: 31 layers × (1 + 200 shuffles) = 6,231 AUCs, about 26,650 s (7.4 h); the 6,200 shuffles alone, about 26,520 s.
- The comparator: 24 × 31 = 744 AUCs, about 680 s (11 min).
- The inputs: sha256 over the 775 arrays (12.8 GB) at the 3.2 GiB/s measured, and about 625,000 row checks at
  6.5 µs each: under a minute.
- In all about 27,400 s, **7.6 h**, in one process; about 15 min without the shuffles. The first single calls gave
  4.35 s and 1.01 s, so 7.8 h, of which the shuffles 7.5 h.
- More processes do not help: four gave 3.7 s per A AUC in effect, and eight with one BLAS thread each gave 3.8 s.
  The fits are bound by memory.
- Memory: the fits' 0.6 GiB, with one array held at a time (A's is 59 MB at a layer), so about 1 GiB is expected.
  The tool's own peak at full width is to be measured on it before the commit.

## 3. Code's readings (the default in brackets; each the seat's to strike)

- **R1. The per-layer table** [each band layer once, in order, with: `layer`; `auc`, `null_p95` and `above_null` for
  A, each null where A has no AUC; `comparator`, the 24 directions' AUCs at that layer in `rand_00` … `rand_23`
  order, null where a direction has none]. The artifact's keys are fixed, so the settings are not in it: the tool's
  bytes carry them and its stdout prints them.
- **R2. The minimum for an AUC** (question 4) [two sessions with a pair each; with one, grouped CV has no training
  fold. If A has fewer, it has no AUC at any layer: the band median is null, FAIL by vacuity. A random direction with
  fewer is left out of the comparator; if none is left, the comparator is null, FAIL by vacuity].
- **R3. The pairs** [every pair of A's and R_A's on disk as `load_campaign` reads the store, including those of a
  session that a CAP cut: "computed on the reads obtained"].
- **R4. A non-finite read** (question 2) [a pair with a record whose `finite` is false is no read for G-READ-s, as A8
  has it for the statistics (s_analyze.py:27–28), applied pair by pair: left out and counted on stdout, its rows
  still held to their records. A non-finite value in a row the contrast uses stops the run with nothing written
  (rule 21: a class with no base rate)].
- **R5. The inputs** (question 3) [the store as committed at the close: `load_campaign` on the repository's folder,
  each file in it first held by sha256 to the list of record (the close's raw
  `<date>_s-s11-chain-v3_campaign_list.sha256`). The 775 arrays from the staging folder, which `S3_STAGE` names in the
  environment (never an argument; outside the repository; no link), as set v3's placement takes it, and each array is
  opened by name, never by listing the folder (GR2). Each array is held by sha256 to the captures' list
  (`<date>_s-s11-chain-v3_captures_list.sha256`, the 775 names once each) before it is read, then to float32 and
  (capacity, 5,120); each row the contrast uses is held to its record's `sha16` at that layer, the runner's own check
  (records.py:192, :355). The two lists are the tool's pins, by path and sha256, each at HEAD's committed bytes: n's
  form, the close list's pin (GR8). They are filled after the close from the close's entry, the one change to the
  tool after the seat's read, and the self-test runs again on the filled tool].
- **R6. The artifact's file** [`data/s/gates/G-READ-s.json`, written once (GR12). Refused if it or its temporary
  exists; a temporary beside it, fsynced and renamed onto the absent path; read back and checked again. JSON with a
  one-space indent and sorted keys, no NaN, a final newline (n's form)]. The admit, three lines after G-ANL-s's
  (.gitignore:448–452), in n's form:

  ```text
  # PROPOSAL-s's G-READ-s artifact (s v0.2 line 84, §8 step 12; scripts/s_gread.py run): record (ledger 27).
  # Its temporary file (G-READ-s.json.tmp) stays ignored.
  !/data/s/gates/G-READ-s.json
  ```

- **R7. Exits** (GR8) [0 when the artifact is written, whatever its state; 1 on any refusal or failure, with no
  artifact, a `REFUSED` line for a refusal before any fit and a `FAILED` line for a failure after].
- **R8. Where and how it runs** (GR1, GR10) [the laptop's CPU; the venv's interpreter with `-I -B`; one process; no
  text sets threads or determinism, so the fits run at numpy's defaults under `nice -n 19` and `caffeinate`; refused
  on a pod. The environment line names Python, numpy with its BLAS, the CPUs and the five thread variables, each set
  or unset].
- **R9. One invocation, no resume** (GR9, GR10) [every pin and input checked and hashed first, about a minute. Then
  the repeat check at both row counts, both before the primary fits: the first comparator AUC (720 rows) and A's
  first AUC (2,880 rows, without shuffles) each computed twice and held equal, else a refusal: the seat's note for
  N-lap's build (its raw of 2026-11-26, §3 item 1), taken here since this build comes first; about 10 s. Then the
  comparator, about 11 min; then A's 31 layers with their shuffles, 7.4 h; the artifact written once at the end. No
  checkpoint inside the run: a crash or a stop leaves no artifact, and the run is started again whole in a new
  window. The artifact holds no time or date, so the run again gives the same bytes; the self-test runs twice on the
  same stand-ins and holds the two artifacts' bytes equal].
- **R10. The rows' order** [A's steered rows by (session, read), then their shadows in the same order; labels 1 and
  0; the groups are the sessions' integer indices, which k's folds sort before the seeded permutation]. The folds and
  the shuffles' permutations depend on the order, so it is declared.
- **R11. What the command prints while it runs** (GR11, kept) [the head: each pin and input by sha256, with the
  counts (pairs and sessions per arm, directions with an AUC, pairs left out as non-finite) and the ms; the
  environment line; the repeat check's line at each row count; one comparator line, with the largest of the 24 band
  medians and the ms; one result line for A, with the rows, the band median, the comparator's largest, the state,
  the layers above their null and the ms; then the artifact's path from the repository's root and its sha256,
  written once and read back with the analyzer's checks holding; and the end line with the state]. So the two
  medians and the state are printed before the artifact is written, as G-READ-n's GR11 printed its results' medians
  and statuses; no single layer's AUC is printed, and none of a read or a session. Paths: set v3's rule, stricter
  than n's out raw, which named its staging folder: no path outside the repository and no store file's name.
- **R12. The pins it holds before any fit** (GR7, GR8) [no pod; numpy's stream at a known answer; the artifact and
  its temporary absent; the tool at HEAD's committed bytes; the analyzer at `ffac183f…3176` (v1.1 §4); `LOCK-s.md`
  at the identity's `lock_sha256`, v1.1's; the checkout's `valence_core/s` at the identity's `package_sha256` (m's
  form); every `valence_core` module the process imports at its sha256 in the tool's table, k's and n's probe files
  and `discrim.py` among them; n's `CV_SEED` and `SHUFFLE_SEED` held to the tool's own pins, 20261116 and 20260905;
  the identity's band 33..63; the two lists (R5)].
- **R13. The report** [not read: the tool works from the records, which carry each row's `sha16`]. G-READ-n read n's
  report and held it to COMPLETE with every arm complete, for its cells' hashes and counts (GR2). Line 84 instead
  computes on the reads obtained and gives FAIL by vacuity, so the tool asks no end state.
- **R14. What is read of a record** (GR3, as the seat ruled it for n: its raw of 2026-11-26, §1) [`load_campaign`
  parses every arm's records whole, not only A's and R_A's, and `check_record` checks each field by field, so the
  margins, picks and fidelity values of all ten arms pass through this process's memory; the analyzer's binding check
  (`gread_problems`) needs that campaign object, and VERDICTS reads the same. The tool takes from a record, by field:
  `arm`, `direction_id`, `kind`, `session`, `read_index`, `finite`, and `capture`'s `row` and `sha16`; nothing else.
  No margin, log-probability, pick or fidelity value is computed on, printed or written; a refusal over a record
  prints a field path alone (`_err_where`, s_analyze.py:1398–1406). The self-test plants sentinels in those fields in
  every arm, the restricted read's probabilities and pick among them, chosen to satisfy `check_record`'s invariants
  (the seat's note for N-lap's build, the same raw, §1 item 5), and asserts that none reaches the fits' inputs,
  stdout or the artifact]. What differs from n: n's reader parsed its cells whole (`load_cell`) and its command took
  a record's `session_id` and `capture.row`; s's records come by arm and direction rather than by cell, so the tool
  also takes the kind (the label), the read (R10's order), `finite` (R4) and the row's `sha16` (R5).

## 4. What the tool does

- **At a CAP:** the arrays come back in 25 parts, so the tool runs on the reads obtained (R3). A's AUCs are over
  the sessions A has; the comparator is over the directions with an AUC. R_A runs direction by direction
  (`rand_00`'s 40 sessions first), so a CAP in R_A leaves whole directions, at most one cut and none after it. An
  arm under two sessions gives FAIL by vacuity (R2). Line 84: the value enters §5 only through the label, which an
  incomplete A or R_A cannot reach.
- **At a PAUSE:** the arrays stay on the volume. The captures' list is committed in every end state and pins them
  there, so the staging folder lacks what it names: the tool refuses (exit 1, `REFUSED`) at the first absent array,
  before any fit. G-READ-s waits for the PAUSE's ruling; VERDICTS refuses a PAUSE without the PI's stop record
  (LOCK-s L:1910).
- **A file missing:** a store file absent or off the list of record, or a list off its pin or its form: refused. An
  arm's records file absent from both the list and the store is an arm not reached, not an error: its AUCs are null.
  The 775 arrays must all be present, an arm with no reads included, since the binding names all 775
  (s_analyze.py:2212–2214). An array absent, a link, or off its sha256, dtype or shape: refused.
- **A row missing:** every array exists whole from the stage's start (records.py:156–169), so a row never written
  holds zeros. A row whose record is on disk and whose bytes are not the record's `sha16`: refused. A row with no
  record on disk is never read into a contrast.
- **The ceiling tie:** compared exactly, with no tolerance. A band median over 31 layers is one layer's AUC, and an
  AUC of 1.0 is exact (every steered score above every shadow score). A and the comparator both 1.0: AT-CEILING. A at
  1.0 and the comparator below it: PASS. A below 1.0 and the comparator at 1.0: FAIL. Equal below 1.0: FAIL, since A
  is not above. This is `gread_state` as imported; the tool computes nothing of the state itself.

## 5. Questions (the default in brackets)

1. The shuffles: run as §6.3 has them and line 84 takes them [default]. They cost 7.4 of the 7.6 h and enter no
   state. Or not run, the run then about 15 min?
2. A non-finite read (R4): left out pair by pair [default], or A8's arm-wide form, where any non-finite pair makes
   the arm's AUCs null (A then FAIL by vacuity; a direction left out of the comparator)?
3. The two lists (R5): the tool's pins, filled after the close, n's form [default]; or the command's arguments, by
   path and sha256, so that the tool's bytes are final before the close?
4. The minimum for an AUC (R2): two sessions [default]?

## 6. Not finished, and next

- Not yet written, in scratch on stand-ins n-build makes: the tool; its self-test, in which the analyzer's own checks
  accept the artifact the self-test writes on a stand-in campaign that `load_campaign` reads, and two runs on the
  same stand-ins give the same bytes; a mutation pass, the null mutant first; the tool's own timing and peak memory
  at full width; the window's exact command. Each file goes to the coordinating session by path and sha256. As in
  GR13, the self-test cannot open the staging folder or anything under `data/s/`, nor write there: a guard in its
  process refuses those paths, and G-FID-s's report reader is trapped.
- A reading found while building comes as a short addition to this block, before the commit.
- The seat rules before the commit; the commit follows the close. The window is the coordinating session's, after
  the commit: one process at `nice -n 19`, detached under `caffeinate` as G-READ-n's was, on power, nothing heavy
  beside it, the pod stopped; in GR14's three steps (`check`, `run` with the end-wait on the PID alone, `after`).
