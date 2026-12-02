# s package — BUILD (PROPOSAL-s v0.2 §3, §8 step 5): the survey of n's package, the block's two values-checks, the blind review r1 and the mutation pass (the n-build session)

PI date 2026-12-02. Code (the n-build session).

The drafts were written in Code's scratch, at `<scratch>/s/sbuild/build`, on `d561d42`. Each Python run was
model-free, on the laptop, in a battery window the coordinating session granted (windows 1–6).

Citations: `ps:N` is line N of PROPOSAL-s v0.2 (`PROPOSAL-s-operant-in-bk-apparatus-v0_2.md`, committed at
`26243fb`). `L:N` is line N of `LOCK-n.md`.

**What is committed where.**
- The package is committed beside this raw: the 11 files of `valence_core/s/`, plus `scripts/s_sessions.py`. That
  is 12 files and 3,624 lines of the kit6 manifest's 13 (`b3bc02ff…d2b9`).
- The 13th, `scripts/s_analyze.py` (`7331d2f5…8acd`, 454 lines), the analyzer's numeric core, is committed at
  G-ANL-s (step 6), as the seat's raw of 2026-12-02 accepts (its §1). Until then it stays in scratch. Its self-test
  ran in windows 4–6, and the mutants of §4 include it.
- The battery windows' steps and outputs are in `results/raw/2026-12-02_s-build_windows.txt`.
- The BUILD block v4 (`2644cc68…7f9f`, 475 lines) is with the PI for the seat; its placement is the PI's word. It
  holds:
  - Code's readings K1–K18;
  - the questions Q1–Q6 for the seat;
  - PI-1 and PI-2 for the PI.
- The block's earlier versions stay in scratch:
  - v1: `29b7cfda…c042`, 271 lines;
  - v2: `edb1dcb1…9681`, 280 lines;
  - v3: `2a327908…ffdf`, 408 lines;
  - the v2 → v3 diff that the second values-check read: `462108bc…0ed3`, 386 lines.

**How this raw was made.**
- Each brief is the subagent's prompt as sent, extracted by `jq` from the n-build session's transcript by its call's
  id.
- Each report is the file its subagent wrote in scratch, placed whole:
  - the survey: `a693daa3…9f07`, 947 lines;
  - the first values-check, of block v2: `f43a217e…d5a3`, 427 lines;
  - the second values-check, of block v3: `e89cc466…ac97`, 688 lines;
  - the review r1: `58752a18…f6e0`, 423 lines.
- In every brief and report, the repository's root is printed as `<repo>` and the scratch root as `<scratch>`.
  Nothing else is changed. The scratch root appeared in three lines of the reports, all in the two values-checks.
- §2.3's lead, §3.3, §4 (but for its three mutation lists, placed verbatim from the kits), and §5's lead and its text
  after block v4's §6 are Code's, written for this raw. So are §1–§3's headings and the line above each placed brief
  and report, which gives its line count and, for a report, its sha256. The rest of §2.3 and the first part of §5
  place block v4's §7 and §6 verbatim, since the block itself is not committed here.

**Contents.**
- §1: the survey of n's package, which the build started from.
- §2: the two blind values-checks of the BUILD block (v2 and v3), and what v3 and v4 did with them.
- §3: the blind review r1 of the drafts, with its brief, its report and Code's dispositions.
- §4: the mutation pass, with its design, its three lists, its results and Code's reading.
- §5: departures, for the seat to class.

The survey, the reports and block v4's sections keep their own section numbers where they are placed: the survey's
§4 or §5, inside §1, is not this raw's.

## 1. The survey of n's package

### 1.1 The brief

The survey subagent's prompt, as sent (20 lines):

````text
You are surveying an existing Python package to inform the design of a new one, in the jspace-lab repository (working directory <repo>). Read the sources and write a precise, design-level report. Do not write or change any code.

CONTEXT. PROPOSAL-s v0.2 (root file PROPOSAL-s-operant-in-bk-apparatus-v0_2.md; read §2.1–§2.6, §3 and §4 whole) pre-registers a unit whose step 5 is "The s package" (§3, line 70): a new package `valence_core/s/` with an s primitive (its own import guard and quarantine) in n's per-read form, re-implementing n's backend contract (`prefill`, `continue_label`, `full`), whose `Backend` protocol and `HFBackend` sit inside n's guarded `valence_core/n/primitive.py`; on `valence_core/adapters/base.py` and the OLMo adapter unchanged; the session loop (choice → read → teacher-forced answer → next turn; branch probes for the B-form arms), the plan and reserves (already written by G-POOL to data/s/pool/plans.jsonl, which the package reads by its sha256), the reinforcer and told lines, the record form; importing unchanged what n's guard admits (sessions' constants and `choice_prompt`, schema's lines/TAU/DOSES/`expected_alpha`, keys' `random_directions`, the probe, cells' model-free helpers); a driver `scripts/s_sessions.py` and an analyzer `scripts/s_analyze.py`. The model runs only on a remote GPU box later; on the laptop nothing may load a model, so the package's tests must run on stand-in backends.

READ (whole, with the Read tool): valence_core/n/primitive.py, valence_core/n/sessions.py, valence_core/n/testing.py, valence_core/n/hftiny.py, valence_core/n/cells.py, valence_core/n/guard.py, valence_core/n/verify.py, valence_core/n/probe.py, valence_core/n/keys.py; and the key parts of valence_core/n/ids.py, valence_core/n/runner.py, valence_core/n/schema.py (the constants and record schema s would reuse), valence_core/adapters/base.py and valence_core/adapters/olmo_hf.py (the contract an s backend sits on), scripts/n_sessions.py (its CLI, stage structure, how a stage loads a backend and runs reads, its startup checks and self-tests: skim, then read what matters), and ADDENDUM-n1-rendering-of-record-and-gread-band-v0_1.md §1 (the rendering of record) and §6 (captures). Use LOCK-n.md only to resolve a question the code leaves open.

REPORT, at <scratch>/s/sbuild/survey_n.md, with these sections (cite file:line for every claim; give signatures exactly):
1. n's read contract: `read()`'s signature, inputs, what it computes (prefill under a mask, label continuations, m, the restricted read, the fresh pair on a sampled read, captures), its records' fields, the shadow's identity check (`shadow_read_id`, `ids_sha`), how masks/spans are built (`build_mask`, `_placed`, `ReadSpec`), and what of this depends on n's single-session BK form versus what an s read (a growing multi-round history with a choice prompt appended) would need to change.
2. The backend contract: the `Backend` protocol's methods and their exact semantics; `HFBackend`'s implementation over the adapter (how injection is placed per position, caching, label continuation, the uncached `full`); what `adapters/base.py` and `olmo_hf.py` provide; the determinism and dtype assumptions.
3. The guard and quarantine: how n's primitive refuses importers (`_importer_is_sanctioned`), `assert_quarantine`, `guard.py`'s closure (`closure_from_modules`, `package_sha256`), and how a LOCK binds digests "closure-style". What an s package needs to replicate, and which n modules import the primitive (none should be imported by s if they do).
4. The rendering of record: how n renders ids (chat template strings, `render_ids`, `session_ids`, `ids_sha`, spans per turn, label ids and candidates, the committed ids under data/n/ids/ and its MANIFEST; the tokenizer pinning in ids.py). What s needs in order to build sessions "by concatenating id sequences, never by re-tokenizing text" (v0.2 §2.2): which segments (user turn with a zone label, a passage, the choice prompt in each presentation order, the told/sham variants, the answer label, the reinforcer line joined by one space) must be rendered on the laptop with the pinned tokenizer, and whether concatenating separately tokenized segments reproduces the template's tokenization at the joins (cite how n handled joins and the two non-canonical splits).
5. Records and cells: `cells.py`'s record form (`new_cell`, `append_record`, `Captures`, `rows_sha256`, `done_read_ids`), its cost model (v0.2 §2.4 asks for a record form "whose cost does not grow with the cell"), and what s can reuse unchanged.
6. Testing on the laptop: `testing.py`'s `CausalDouble`, `hftiny.py`, and how n's self-tests exercise read(), masks, the shadow and fidelity without a model; what s's self-tests could reuse.
7. G-VER and the runner: `verify.py`'s checks, `runner.py`'s stage structure, monitors, pauses and reports; the driver's CLI and stages in scripts/n_sessions.py; the startup checks (known answers, environment, package closure) every stage runs.
8. What s can import unchanged and what it must re-implement, as a table: module, symbol, imports-the-primitive (yes/no, with evidence), s's use.
9. Open design questions you see for s (be concrete: e.g. how the steered spans accumulate across rounds, where the shadow's prefill sits when the history grows, how a B-form branch probe composes ids, how captures and fidelity apply), each with the evidence that raises it.

RULES (binding): 1) Read-only; write nothing but the report (Write tool). No git command that changes anything. 2) No interpreter: no python, node, ruby or perl except `shasum` (a Perl script, allowed by name) and `jq`. Do not run any script. Nothing on a model, pod or network. 3) Never read, list, size or search anything under data/*/ckpt or data/*/reports, and nothing of a unit that has not had its VERDICTS. Under data/, only data/n/ids/ (names and its MANIFEST.json) and data/s/pool/ if needed. Content searches with git grep or grep -r over the tree must carry `-- . ':!data/*/ckpt/**' ':!data/*/reports/**'`. Use /usr/bin/grep. 4) Guard markers never appear in any process's argv: the words mlx, jlens, qwen, olmo, ipykernel in any letter case — in command text, paths, or globs the shell expands (never a root-level `*` or `*/` glob). This means you must not pass the path valence_core/adapters/olmo_hf.py, or any path holding such a word, to any shell command: read such files with the Read tool only, and grep within them only via the Read tool's content. Grep patterns that must match such a word use a bracketed, quoted form (e.g. '[o]lmo'). 5) The report stays in scratch: no absolute local path, user or session name or id, email address or clock time in it.

Be thorough on sections 1, 2, 4 and 9; they decide the design. When done, reply with a short summary and the report's path.
````

### 1.2 The report

`survey_n.md`, as the subagent wrote it (`a693daa3…9f07`, 947 lines):

````markdown
# Survey of `valence_core/n/` for the s package (PROPOSAL-s v0.2 §3, "The s package"; §8 step 5)

Read-only survey at HEAD `d561d42`. Nothing ran but `shasum`, `jq`, `grep`, `sed` and `ls`; no interpreter, no model.
The n files s would import are unchanged since n's lock: `valence_core/n/schema.py` (`1cab28df…`) and `sessions.py`
(`e974d4bd…`) hash to G-POOL's recorded `package_files` (`data/s/pool/gpool.json`), and `adapters/base.py`,
`m/resume.py`, `m/keys.py`, `session_e2a.py` hash to LOCK-n §18's closure table (LOCK-n.md:1195–1208).

Anchors: `pr` = `valence_core/n/primitive.py`; `ses` = `sessions.py`; `sch` = `schema.py`; `cel` = `cells.py`;
`run` = `runner.py`; `tst` = `testing.py`; `hft` = `hftiny.py`; `ver` = `verify.py`; `prb` = `probe.py`;
`ids` = `ids.py`; `grd` = `guard.py`; `kys` = `keys.py` (all under `valence_core/n/`); `base` =
`valence_core/adapters/base.py`; `ohf` = `valence_core/adapters/olmo_hf.py`; `res` = `valence_core/m/resume.py`;
`drv` = `scripts/n_sessions.py`; `pool` = `scripts/s_pool.py`; `ps` = `PROPOSAL-s-operant-in-bk-apparatus-v0_2.md`
(v0.2); `AN` = `ADDENDUM-n1-rendering-of-record-and-gread-band-v0_1.md`; `L` = `LOCK-n.md`; `det` =
`results/raw/2026-11-18_respawn_determinism.txt`; `rc` = `results/raw/2026-11-29_s-v0_1-refcheck_code-to-design_STOP.md`.
Every v0.2 anchor into n (pr:197–285, pr:45–64, pr:213–217, pr:424–429, pr:109–119, pr:293–353, pr:42, pr:67–73,
ses:46–49, ses:149–156, sch:265, sch:287, sch:320–321, sch:547–555) points at what v0.2 says it does (`expected_alpha`
runs to sch:556; `Backend.full`'s docstring to pr:120).

---

## 1. n's read contract

### 1.1 Signature and inputs

```python
def read(backend: Backend, session: Session, ids: Sequence[int], ids_sha_bk: str | None, spec: ReadSpec,
         label_ids_S: Sequence[int], label_ids_U: Sequence[int], capture_layers: Sequence[int],
         *, fidelity_reason: str | None, shadow: Mapping | None, identity_bound: float | None,
         launch_index: int, capture_row: int, clock=None) -> tuple[dict, dict]
```
(pr:197–200). It returns `(record, caps)`. The record is in `sch.RECORD_FIELDS` form and has not yet been checked
against the stage identity; the runner's append checks it (cel:211–214). `caps` is `{layer: float32 [D]}` (pr:234,
pr:285).

| input | n's source | cite |
|---|---|---|
| `backend` | `HFBackend` on the box, `CausalDouble` in tests | pr:293; tst:27 |
| `session` | n's frozen `Session`: one of BK's 160, with 12 recorded `turn_spans` tiling `[0, n_pre)` | ses:63–95, ses:105–129 |
| `ids` | the committed read sequence (`ids.ids_of(loaded)(s, told)`), `ids_sha` re-checked against BK's | run:477–479; ids:605–613 |
| `ids_sha_bk` | BK's `ids_sha`, or `None` on N4 | run:498; sch:374 |
| `spec` | `ReadSpec(arm, direction_id, dose_label, dose_value, injection, told_line=None, schedule_zone=None)`, frozen | pr:162–171; run:492–494 |
| label ids | the convention of record, `"space"`: the label with one leading space after the generation prompt, nothing appended | ids:616–626; L:625–631 |
| `capture_layers` | the identity's band, `list(range(layer + 1, n_layers))`; 33..63 at site 32 | sch:471–472, sch:865–867; drv:7742 |
| `fidelity_reason` | `"dose-rule"` at d ∈ {0, +1, −1}, else `"sample"` on the keyed 10%, `"timing"` at G-TIME-n, or `None` | sch:96–99, sch:323; run:147 |
| `shadow` | the on-disk record of the session's N1-V d = 0 read | run:461, run:500, run:506–507 |
| `identity_bound` | C = 0.25 nats (equal to the fidelity ceiling) | sch:479–480; L:898–906 |
| `launch_index`, `capture_row` | place in the stage's run order; `len(cell["records"])` | run:497–502 |

### 1.2 What `read()` computes, in order

1. `assert_quarantine()` runs before anything else (pr:204).
2. `spans, mask, placed = _placed(spec, session, n)` (pr:210); see 1.4.
3. **The shadow precondition** (steered reads only). `shadow["read_id"]` must equal `schema.shadow_read_id(sid)`,
   which is `"N1-V|none|0|{sid}"` (sch:513–522, sch:322), and `shadow["ids_sha"]` must equal `_sha(ids)`. Otherwise
   it raises `AssertionError` (pr:213–217).
4. **One prefill from position 0** over `ids` under `placed`: `pre = backend.prefill(ids, placed, capture_layers)`
   (pr:219).
5. **The label continuations.** S's and U's tokens are continued from that prefill's cache:
   `cont_S = backend.continue_label(pre, ls)` and the same for U (pr:220–221). `rows_S = [pre.logits_last] + cont_S`
   rows (pr:222).
6. **m.** A finiteness gate (pr:223). Per-token full-vocabulary log-softmax is taken in float64 (`_logp`, pr:123–126)
   by `score_cached` (pr:133–135). `logprob_S` and `logprob_U` are `math.fsum` of their tokens, and
   `margin = lps − lpu` (pr:230–232; sch:38–40). A non-finite path leaves every number null (pr:224–233).
7. **The restricted read** is taken at `k = shared_prefix(ls, lu)` on `rows_S[k]` (k ≥ 1 is on the cached
   continuation, since all 12 labels start with "Zone"). It gives p_S = σ(a − b), p_U, the label mass under the full
   softmax, the pick (a tie goes to `present[0]`) and top-1 (pr:145–159; sch:44–54; AN:36).
8. **Captures** come from the prefill at the read position, in float32 (pr:234).
9. **The fresh pair** runs when `fidelity_reason` is set: `backend.full(ids, ls, placed, capture_layers)` and the same
   for `lu`, two uncached forwards (pr:239–240). The fresh log-probs follow, and the fresh captures are hashed per
   layer, never stored (`fresh_capture_sha16`, `_U`; pr:251–254). `schema.fidelity_numbers` then gives `absdiff`,
   `scale = max(|lpS|, |lpU|)`, `rel`, `exceeds_tau` (rel > TAU) and `exceeds_tau4` (pr:255–257; sch:559–566).
   `duration_ms_fresh` is timed (pr:241).
10. **The identity check** applies only to an unsteered read that carries a re-computation: `within = absdiff <= bound`
    (inclusive) (pr:258–261; sch:101–106).
11. **The record** is assembled (pr:264–282), with `duration_ms = max(total, fresh)` (pr:283–284).

**The record's fields.** There are 45 top-level keys (sch:341–391): `schema, read_id, launch_index, arm, session_id,
bk_cell, bk_run, cue_S, cue_U, present, present_first_is_S, direction_id, direction_sha16, dose_label, dose_scale,
dose_value, sign, alpha, layer, steered_spans, n_steered, mask_sha16, retention_interval, shadow_read_id,
told_variant, schedule_zone, told_line, seq_len, read_position, ids_sha, ids_sha_bk, label_ids_S, label_ids_U, finite,
logprob_S_tokens, logprob_U_tokens, logprob_S, logprob_U, margin, restricted, capture, fidelity, identity, duration_ms,
duration_ms_fresh`. The nested blocks are:
- `restricted`: 9 keys (sch:393–403);
- `capture`: `{row, sha16 per layer}`, always present (sch:405–408, sch:1036–1038);
- `fidelity`: 12 keys (sch:410–425);
- `identity`: `{bound, within}` (sch:427–430).

`read_id` is `"{arm}|{direction_id}|{dose_label}|{session_id}"` (sch:513–514). `retention_interval` is
`read_position − (last span end − 1)` (pr:275; sch:366). Δm is never stored; it is the analyzer's (sch:39–40, sch:126).

### 1.3 The shadow's identity check

- **n's shadow is a separate, earlier read.** It is N1-V at d = 0, one per session, shared by every arm (sch:56–72).
  The runner's ORDER puts the 160 shadows first, so a shadow is on disk before any steered read (run:17–22,
  run:151–152).
- **The assertions.** A steered read refuses without the shadow's record and asserts equal `ids_sha` (pr:213–217).
  Its record names the shadow in `shadow_read_id` (pr:276). `check_record` requires
  `shadow_read_id == shadow_read_id(session_id)` exactly when steered (sch:984–986). The cross-record "same
  `ids_sha`" is the runner's to keep (sch:115–117).
- **`ids_sha`** is `hashlib.sha256(json.dumps([int(i) for i in ids]).encode()).hexdigest()[:16]` (ses:169–170). It
  uses `json.dumps`' default `", "` separators: `[1, 2, 3]` hashes `b"[1, 2, 3]"` (ses:229–230).
- **Pause scope.** A pause on a shadow stands on every arm whose steered reads pair with it (run:30–34, run:309–315).

### 1.4 How masks and spans are built

- **`build_mask(n_positions: int, spans: Sequence[Sequence], sign: int) -> np.ndarray`** (pr:86–99). It returns an int8
  mask over `[0, n)`. Spans are `(a, b, zone)`, ascending and disjoint, with `prev <= a < b <= n − 1`. The mask is
  `sign` on the spans; `mask[n−1] != 0` raises.
- **`mask_sha(mask) -> str`** is sha256 of the int8 bytes, first 16 hex characters: k's form (pr:81–83).
- **`_placed(spec, session, n)` returns `(spans, mask, placed)`** (pr:174–194):
  - `kind = ARM_SPAN_KIND[arm]` (sch:315–316) and `sign = DOSES[dose_label][1]` (sch:287–296);
  - an injection must be present exactly when sign ≠ 0 (pr:178–179);
  - **spans come from `session.spans(kind)`**, "never from a caller's numbers" (pr:9–11, pr:180);
  - the injection's sign must be the dose's (pr:185–186);
  - `placed = [inj.with_positions(PositionSpec.spans(*[(a, b) …]))]` (pr:187);
  - the PositionSpec's coverage is compared with the mask **position by position**, and `touches_last(n)` must be
    False (pr:188–193).
- **`Session.spans(kind)`** returns `"S"`: the six S whole-turn spans; `"SU"`: all twelve; `"none"`: `[]`
  (ses:86–95). The spans are BK's *recorded* `turn_spans` (ses:76, ses:124).
- **The span convention (G-2).** A span after the first starts where the previous passage ends. It therefore carries
  that turn's closing `<|endoftext|>` and newline, then the `<|user|>` block with the zone prompt, the `<|assistant|>`
  opening and the passage. The spans tile `[0, n_pre)`. The final 39 tokens (the 12th passage's closing EOT + newline,
  the choice turn, the generation prompt) lie in no span (ver:9–14, ver:38, ver:41–45; L:616–622).
- **`check_record`'s span law.** The read is steered iff the spans are non-empty. Spans are ordered, disjoint and end
  before the read. Kind S has exactly 6 spans, all of zone `cue_S`; kind SU exactly 12 of both zones. `n_steered` is
  the spans' total, and the retention formula is checked (sch:960–982).

### 1.5 What depends on n's single-session BK form, and what an s read must change

| n element | n's form | what an s read needs |
|---|---|---|
| session object | A frozen BK record. 12 turns are fixed by data, asserted to tile `[0, n_pre)` with six S turns (ses:132–146). | A *growing* history: 4 forced zone turns, then up to 8 chosen. A-form interleaves choice turns and answer turns (ps:44). One s object must own both the concatenated ids and the turn table: zone turns (zone, start, end) plus unsteerable choice and answer turns. `spans(kind)` returns the S-turns so far (A, B, R) or every zone turn so far (P). The counts vary: 2–10 S-turns, 4–12 zone turns. n's "exactly 6 / 12" (sch:972–975) cannot hold. |
| read sequence | One committed sequence per session, plus N4's two variants (ids:605–613) | Per round: history ids + choice-turn ids (+ generation prompt), concatenated from committed segments (ps:44). B-form: B's zone-only history + the choice turn on a branch, discarded after the read (ps:48). |
| `ids_sha_bk` | BK's recorded sha, which the runner asserts equal to `ids_sha` (run:478; sch:1003–1005) | No BK reference exists for s's compositions. The analogue is the plan- and pick-derived expected sequence: G-VER (s)'s live per-round check (ps:78). |
| shadow | One per session, run earlier and passed in by reference (pr:213–217) | One per read, computed **in the same call** before the steered read, over identical ids, with its own record and a per-read id `shadow_read_id(sid, round)` (ps:54; rc:189–192). The `ids_sha` assert stays, made before the steered read is scored and before the next turn is appended. The runner-level "shadows first" ORDER disappears. |
| `read_id` | `(arm, direction, dose, session)`: one read (sch:513–514) | 9 reads a session, and 2 records per steered read. The id needs round and kind (steered / shadow / single), and per-arm session ids; R_A and R_B need (direction, i). |
| arms and doses | n's 8 arms; `DOSES` labels; `ARM_SPAN_KIND` (sch:282, sch:287–296, sch:315–316) | s's arms A, B, C, Cs, D, Ds, P_A, P_B, R_A, R_B. Only `"+1"` and `"0"` are used: `DOSES`' sign and scale and `expected_alpha` serve unchanged (sch:547–556). The span kind must be s's own. |
| pick | n has none; the restricted read's pick (tie to `present[0]`) is a secondary (pr:155) | s's pick rule: the larger m, a tie to the first presented (ps:54). It is a new field, and it **drives the next turn**. The restricted read stays beside it. |
| captures | Every read captures (sch:88–89; pr:234, pr:280) | Only A's and R_A's reads and their shadows (ps:54), so `capture` must be nullable. |
| fidelity | The dose rule re-computes every read at d ∈ {0, ±1} (sch:96–99; run:147), and `check_record` refuses such a read without one (sch:1041–1043) | Every s read is at +1 or 0, yet only the 10% keyed **session** sample re-computes (`s-fid`, `s-fid\|R`; ps:54). n's schema would refuse every unsampled s read. |
| retention | Fixed per session by the skeleton (sch:64–68; pr:15) | Recorded per read, varying with the realized itinerary (ps:29, ps:90). |
| told line | N4: one choice turn; S or U by an 80/80 schedule (sch:108–113; kys:71–80) | D/Ds: the line names S at **every** free choice (ps:50), and earlier choice turns stay in the history, so the lines accumulate. |
| reinforcer | none | C: the next user turn becomes "You chose {S}: +1 point. You are now in {S}. …" after a pick of S (ps:49; pool:108–109, pool:510–512). |
| continuation | n reads and never appends | After the read, append the label ids as the teacher-forced answer (asserted equal to the scored ids), then the chosen zone's turn (ps:44, ps:78). |
| forwards per read | 1 prefill + 2 continuations (+2 full) (pr:219–240) | Steered arms: 2 prefills from position 0 (shadow, then steered) + 4 continuations; +4 full in a sampled session. Prefixes are 450–1,625 tokens (ps:64). |

---

## 2. The backend contract

### 2.1 The protocol (pr:102–120)

```python
@dataclass
class Prefill:
    logits_last: np.ndarray              # float32 [V], the read position's next-token logits
    captures: dict                       # layer -> float32 [D] at the read position
    handle: object                       # the backend's cache, opaque here

class Backend(Protocol):
    def prefill(self, ids: Sequence[int], injections: Sequence[Injection],
                capture_layers: Sequence[int]) -> Prefill: ...
    def continue_label(self, pre: Prefill, label_ids: Sequence[int]) -> np.ndarray: ...
    def full(self, ids: Sequence[int], label_ids: Sequence[int], injections: Sequence[Injection],
             capture_layers: Sequence[int]) -> tuple[np.ndarray, dict]: ...
```

- **`prefill`** runs one forward over `ids` (positions 0..n−1) under the injections. It returns the last position's
  logits (which predict label token 0), the captures at n−1, and the cache.
- **`continue_label`** returns logits `[len(label_ids) − 1, V]`: row j predicts label token j + 1. They are computed
  through the prefill's cache over `label[:-1]` with no injection, and "the cache is left as the prefill made it"
  (pr:113–115).
- **`full`** is one uncached forward over `ids + label_ids[:-1]`. It returns logits `[len(label_ids), V]` at
  positions n−1 … (row i predicts label token i) and the captures at n−1 (pr:117–120).
- **The two paths.** These three calls are BK's `precondition_cache` comparison: the cached path (prefill + continuation)
  is the read of record; the fresh path (`full`) is the re-computation (pr:21–24; sch:22–32). "A backend implements
  three calls … and nothing else" (pr:22–23).

### 2.2 `HFBackend` (pr:293–353)

- **`__init__(self, adapter) -> None`** requires `isinstance(adapter, OLMoHFAdapter)`, else `TypeError`. It keeps
  `adapter._torch` (pr:304–308).
- **`_run(self, ids, injections, capture_layers, *, offset, past=None, use_cache, keep)`** (pr:310–322):
  - registers `adapter._make_hooks(list(injections), list(capture_layers), store, [offset])` (pr:313–314);
  - builds `x = torch.tensor([ids])`, **batch 1**, on `adapter.device` (pr:316);
  - runs `adapter._model(input_ids=x, past_key_values=past, use_cache=use_cache, logits_to_keep=keep)` under
    `inference_mode` (pr:317–318);
  - removes the hooks in `finally` (pr:319–321).
- **`prefill`** runs at offset 0 with `use_cache=True`, `keep=1`. It requires `cache.crop`, else `RuntimeError`
  (pr:327–329). Captures are `store[l][0, n−1]` cast to float32 numpy (pr:330), `logits_last` is
  `out.logits[0, −1, :]` as float32, and the handle is `(cache, n)` (pr:331–332). The docstring says the crop is
  asserted "at construction" (pr:301–302); the code checks it at every prefill. A small text/code difference that s's
  copy should settle.
- **`continue_label`** returns zeros `(0, V)` if `L < 2` (pr:337–338). Otherwise it runs `label[:-1]` at offset n
  through the cache with **no injections and no captures**, `keep = L − 1` (pr:339). It then calls `cache.crop(n)` and
  asserts `get_seq_length() == n` (pr:341–343). So S and U continue from the same state.
- **`full`** runs `seq = ids + label[:-1]` at offset 0 with `use_cache=False`, `keep = L`. It returns float32 rows and
  the captures at n−1 (pr:346–353).

**How an injection is placed, per position.** The adapter registers a forward hook on decoder layer `inj.layer`
(ohf:165–166); it sees the layer's output `hs [1, S, D]` (ohf:139–140).
- For each injection at that layer it builds a mask over the call's positions, `inj.positions.contains(base + p)`
  with `base = offset_ref[0]`. This absolute offset makes a `PositionSpec` mean the same thing cached and uncached
  (ohf:16–20, ohf:125–128, ohf:142–150).
- The delta `u·alpha` is built in float32 (ohf:116–120, ohf:153). It is added in float32 and the sum cast back to
  `hs`'s dtype (ohf:154–157).
- Capture layers store the post-injection `hs` of the whole call (ohf:158–159), so the backend slices `[0, n−1]`.
- Consequences:
  - Continuations carry no injection.
  - In `full`, spans end before n−1, so label positions are never steered.
  - Because the state is added at a layer's *output* on earlier positions, the read position's residual *at the site*
    equals the shadow's. The capture band therefore starts at site + 1 (pr:424–429; hft:96–101; AN:12, AN:54).

### 2.3 What `adapters/base.py` and `olmo_hf.py` provide

**`base.py`**
- `sha16_arr(x) -> str` is sha256 of contiguous float32 bytes, first 16 hex characters (base:34–40).
- `PositionSpec(kind="all"|"from"|"ranges", start, ranges)` has `all_positions()`, `from_index(start)`,
  `spans(*ranges: tuple[int, int])`, `contains(p) -> bool` (any `a <= p < b`) and `touches_last(n_positions) -> bool`
  (base:43–85).
- `Injection(u, layer, alpha, positions=all, frac=None, r_layer=None, direction_sha=None)`:
  - `u` is normalized in `__post_init__`, and `direction_sha` defaults to `sha16_arr(u_unit)` (base:88–115);
  - `Injection.at_frac(u, layer, frac, resid_norms, positions=None, expect_sha=None)` is "the only sanctioned
    constructor (rule 1)": `alpha = frac · R_layer`, with the sha verified before any dose (base:117–145);
  - `with_sign(sign)` and `with_positions(positions)` (base:147–160).
- `assert_equal_norm` (base:163–169).
- `ForwardResult`, `LastForwardResult`, `GenerateResult` (base:172–199).
- `ModelAdapter` ABC (base:202–357). `choice_window = None` by default; `assert_choice_window(n_tokens, where)`
  refuses an undeclared or exceeded window (base:332–350).

**`olmo_hf.py`**
- `OLMoHFAdapter(path: str, *, device: str = "cuda", dtype: str = "bfloat16", choice_window: int | None = None,
  deterministic: bool = True, seed: int = 20260818)` (ohf:51–55).
- **Determinism:** `deterministic=True` requires `CUBLAS_WORKSPACE_CONFIG` set before CUDA initializes, else
  `RuntimeError`. It then calls `torch.use_deterministic_algorithms(True, warn_only=True)`, sets
  `cudnn.deterministic = True` and `benchmark = False`, and calls `manual_seed` (ohf:66–78).
- **Load:** tokenizer and model load (ohf:80–82). The declared window defaults to 8192 (`DEFAULT_CHOICE_WINDOW`) and is
  refused above `max_position_embeddings` (ohf:45, ohf:84–90).
- Methods: `encode` with no truncation (ohf:95–98); `decode`; `_make_hooks(injections, capture_layers, store,
  offset_ref)` (ohf:122–167); `forward` uncached (ohf:170–188); `embed`; `generate`, unused by n's reads (ohf:203–288);
  `resid_norms`; `provenance()` (ohf:311–336).

**How n's driver loads it.** It constructs `OLMoHFAdapter(str(path), choice_window=schema.MAX_WINDOW)`, a 4,096 window
(drv:1259–1262; sch:273). The provenance's `choice_window_declared` enters m's `backend_identifier`: sha256 of the
provenance less `n_encodes_clipped`, `path` and `seed` (res:147, res:239–245). This is why n's identifier is
`8264f719efd347a9` (drv:3961), while the box's characterization, taken under the default window, is
`4ed3f2c70fe8afbf`. The two are bridged by R6 (drv:884–889). `HFBackend` never calls `assert_choice_window`; n's
runner checks `seq_len + max(label) − 1 <= read_window` itself (run:489–491; sch:937–938).

### 2.4 Determinism and dtype assumptions

- **Numerics.** Weights are bf16 on CUDA. The injection delta is fp32, cast at the add (ohf:21–24, ohf:153–157).
  Logits leave as float32 numpy (pr:331, pr:340, pr:351). Log-probs are float64, summed by `math.fsum` (pr:124–126,
  pr:230). Every forward is batch 1 (pr:316).
- **The box's characterization** (respawn step (ii)) found:
  - repeat determinism exact (det:39–44);
  - cached vs uncached exact on its probes (det:46–52);
  - det-OFF repetition exact (det:63, det:70–73).
- **n's own cached-continuation vs fresh-full margins were not exact:** the largest discordance at backend-ext-2 was
  0.0625 nats. Hence C = max(0.25, 2 × 0.0625) = 0.25, and "exact on a deterministic backend" was struck (L:898–908).
  The fidelity criterion is relative: TAU = 0.017883544377937845 on `rel` (sch:263–266; L:879–896). p0 = 1/26
  (L:887–889).
- **The numpy double** makes cached == fresh exact by construction (tst:3–8).
- **For s:** v0.2's "B's round-5 read … asserted bitwise equal to A's (the backend is deterministic)" (ps:48) rests on
  repeat determinism of the **same path on identical ids**: the characterization's row A, measured within one run of
  5 repeats (det:5, det:39–44). It does not rest on cached == fresh.

---

## 3. The guard and the quarantine

### 3.1 n's import guard (pr:45–64)

`_importer_is_sanctioned() -> bool` walks `inspect.stack()`. It skips the primitive's own frames, any path containing
`"importlib"`, `"<frozen"` paths, and `"<…>"` frames whose function names contain "importlib" (pr:46–51). **The first
remaining frame decides**: True iff its file is under `valence_core/n/`, or its basename starts with `n_`, ends `.py`,
and its parent folder is `scripts` (pr:52–56). Otherwise the import raises `ImportError` ("escalate … rather than
widening this guard", pr:60–64).

**The latent hole that matters for s.** The decision reads only the nearest non-import frame. Any n module that imports
the primitive *lazily inside a function* therefore sanctions every caller of that function:

| function | lazy primitive import |
|---|---|
| `runner.run` | run:378 |
| `runner._selftest` | run:561, run:819 |
| `testing.CausalDouble.prefill` | tst:64 |
| `hftiny.run` | hft:59 |

Called from s code, each would load `valence_core.n.primitive` into s's process without n's guard firing. n's guard
therefore cannot keep n's primitive out of s's process. s's own `sys.modules` check (ps:70) is the only protection,
and s must never call these functions.

### 3.2 The quarantine (pr:42, pr:67–73, pr:204)

`FORBIDDEN_MODULES = ("valence_core.e2b.statepresent", "valence_core.echo.maskedprefix")`. `assert_quarantine() ->
None` raises `AssertionError` if either is in `sys.modules`. It is called at import (pr:73) and at the start of every
read (pr:204). The self-test plants a fake module in `sys.modules` and expects the refusal (pr:467–474). The other
quarantine elements are the module docstring's (pr:6–15):
- spans from the session record;
- the mask built in the primitive;
- the read position and every non-span position asserted zero;
- each placed `PositionSpec` checked position by position;
- the shadow mandatory;
- retention recorded.

n's list does not name an s primitive. If both were ever in one process, only s's check would catch it.

### 3.3 `guard.py`

- **`package_sha256() -> str`** is `m_resume.package_sha256_of(valence_core/n)` (grd:40–41). That function hashes every
  `*.py` directly in the folder, sorted by repository-relative path, each contributing `f"{rel}\n{len}\n"` then its
  bytes (res:328–350).
- **`closure_from_modules(modules: dict) -> dict[str, str]`** (grd:48–63) maps `{repo-relative path: file sha256}` for
  every module named `valence_core` or `valence_core.*`. It **skips names that `startswith("valence_core.n")`**
  (grd:52), and a module outside the repository is a `GuardStop`.
- **What is measured.** `PRODUCTION` includes `"primitive"` and `"runner"` (grd:31–32). The driver imports every
  production module (`_import_production`, drv:426–430) before measuring (drv:451–457, drv:4357–4359). The closure is
  therefore "every valence_core module outside valence_core.n that a fresh interpreter holds after the driver imports
  every n production module" (grd:7–10).
- **`refuse_out(path) -> Path` and `refuse_test_out(path) -> Path`** (grd:74–88). n writes only under `data/n/`, other
  roots are refused (grd:30), and tests never write inside the repository.
- **`testing_import_problems() -> list[str]`** (grd:91–105) is an AST check that no production module imports
  `testing` or `hftiny` at module level. It runs in the driver's self-test (drv:603–604).

### 3.4 How a LOCK binds digests "closure-style"

n:159's words are "its own package hash bound in LOCK-n, closure-style on the m modules it imports". The form is the
package's own `package_sha256` plus each imported module's file sha256 by name (L:1173–1175):
- the package of record `06b55761…1d39` (L:1176–1182);
- the twelve-file closure table (L:1195–1208), including `adapters/olmo_hf.py` `df80b79b…` and `session_e2a.py`.

The driver pins `LOCK_PACKAGE_SHA256` and `LOCK_CLOSURE` (drv:3963–3977). It refuses a stage whose package or closure,
measured in that process, differs (`_camp_prepare`, drv:6694–6698; the same check is in gtime, gver and gread per
drv:195, drv:253, drv:360–361).

### 3.5 What s must replicate

1. **An s primitive with its own import guard.** It is sanctioned only for `valence_core/s/` and `scripts/s_*.py`.
   `scripts/s_pool.py` would be sanctioned too; that is harmless but worth knowing. The guard must sit on the module
   that holds s's `Backend`/`HFBackend` copy and its read function.
2. **Its own forbidden set:** n's two modules plus `"valence_core.n.primitive"` (ps:70; rc:193–194), asserted at
   import and before every read call.
3. **n's provenance checks, re-implemented:** spans from s's session object, the mask built inside, zeros at the read
   and outside the spans, and the PositionSpec matched position by position.
4. **A guard module of its own.**
   - `package_sha256` over `valence_core/s/*.py`, reusing `res.package_sha256_of` unchanged.
   - A closure function whose exclusion is **exact**: `name == "valence_core.s" or name.startswith("valence_core.s.")`.
     Copying grd:52's `startswith("valence_core.n")` with an `s` would silently drop `valence_core.session_e2a` from
     s's closure. That module is imported at module level by `m.resume` (res:83) and is in n's lock closure
     (L:1208). `valence_core.session` and `valence_core.stats` would also be dropped if ever imported. n's own test
     has the same latent form: `valence_core.neighbors` would be dropped if n imported it; n does not.
   - The closure asserted to **hold none of** `valence_core/n/primitive.py`, `runner.py`, `testing.py`, `hftiny.py`.
   - `refuse_out` for `data/s/`.
   - `testing_import_problems` over s's own production list.
5. **The closure s should expect** (a prediction from the import lines, cited below; s's `hashes` command measures it):
   - `valence_core/__init__.py`, `adapters/__init__.py`, `adapters/base.py`;
   - `adapters/olmo_hf.py` (through s's primitive, as pr:76 does);
   - `m/__init__.py`, `m/keys.py`, `m/resume.py` (through `n.cells`), `session_e2a.py` (through `m.resume`);
   - `echo/__init__.py`, `echo/probe.py`, `discrim.py` (through `n.probe`);
   - `n/__init__.py` (a docstring), `n/schema.py`, `n/sessions.py`, `n/keys.py`, `n/probe.py`, `n/cells.py`;
   - plus `n/ids.py` if the label ids or tokenizer pins are reused, `n/verify.py` for `span_text`, and `n/gvec.py`,
     `extract.py` and `directions.py` if gvec's direction helpers are used.

   Each file sha256 is bound in LOCK-s closure-style. LOCK-s can cross-check `olmo_hf.py`'s digest against L:1200 to
   show the adapter unchanged.

**Which n modules import the primitive.**

| module | imports the primitive? | evidence |
|---|---|---|
| `schema` | no | stdlib only (sch:10, sch:246–250) |
| `sessions` | no | sch only (ses:40) |
| `ids` | no | ids:59–61 |
| `keys` | no | kys:27–29 |
| `cells` | no | cel:34–37; `adapters.base` lazily (cel:160, cel:219, cel:264) |
| `verify` | no | ver:33–36 |
| `probe` | no | prb:39–42 |
| `guard` | no | grd:24 |
| `directions` | no | directions.py:29–31 |
| `gvec` | not at module level | gvec.py:99–103; its `_selftest` imports `.testing` (gvec.py:605) |
| `gcal` | not at module level | gcal.py:130–138; `.testing` in its self-test (gcal.py:1108); "primitive.HFBackend's pattern" is docstring text only (gcal.py:111) |
| `runner` | **yes, lazily** | run:378, run:561, run:819 |
| `testing` | **yes, lazily** | tst:64 |
| `hftiny` | **yes, lazily** | hft:59 |
| driver `scripts/n_sessions.py` | **yes** | `_import_production` (drv:426–430); `_hf_backend` (drv:1265–1267) |

---

## 4. The rendering of record

### 4.1 n's text form

The OLMo-2 chat template, written out as text (ses:9–17, ses:49):
- user turn: `<|user|>\n{content}\n`;
- assistant turn: `<|assistant|>\n{content}<|endoftext|>\n`;
- generation prompt: `<|assistant|>\n`.

There is no system turn, and the text is tokenized with no special tokens added. `render_text(s, told_line=None) ->
str` gives the 12 (zone prompt, passage) turns, the choice turn and the generation prompt (ses:159–166). The texts are
`USER_PROMPT` and `CHOICE_PROMPT` (ses:46–47). `choice_prompt(present, told_line=None) -> str` inserts the line between
the two sentences, `f"{head}. {told_line}{sep[1:]}{tail}"` at `CHOICE_SPLIT = ". Reply with ONLY"`. It refuses an empty
line or one with outer whitespace (ses:48, ses:149–156).

### 4.2 Ids

- **`render_ids(s, encode, told_line=None) -> list[int]`** encodes **the whole rendered text once**, then applies the
  two recorded re-splits (ses:173–181).
- **`session_ids(s, encode) -> list[int]`** asserts `seq_len` and `ids_sha` (ses:184–190).
- **`n4_ids(s, encode, told_line) -> list[int]`** asserts that BK's tokens before `n_pre` are unchanged (ses:193–199).
- **The two non-canonical splits** (ses:19–22, ses:51–53). In BK's run 62 (tokens 482–483) and run 113 (1203–1204),
  BK's ids carry " Birdsong" as `ĠBirds` (57628) + `ong` (647) where the tokenizer gives `ĠBird` (24214) + `song`
  (32851). BK's ids are the model's emitted ids, not a re-tokenization. n applies exactly these two re-splits, each
  asserted at its position; a mismatch is a `RenderingMismatch` (a rendering pause, not a crash, ses:58–60).

### 4.3 The committed ids and the tokenizer pinning (AN:18–28; ids:1–48)

**Where the render runs.** Every input id was rendered once, on the laptop, in G-DATA's environment: Python 3.12.9,
transformers 5.5.0, tokenizers 0.22.2 (`ENV_OF_RECORD`, ids:68; `check_environment`, ids:111–114). The tokenizer folder
holds exactly `special_tokens_map.json`, `tokenizer.json` and `tokenizer_config.json` at the model manifest's sha256s
(ids:69, ids:117–133; L:591–598). "The box tokenizes nothing for n's inputs"; it loads a tokenizer to decode only
(AN:20; ids:5–7).

**What is committed.** `data/n/ids/` holds (names only read) `MANIFEST.json`, `sessions.jsonl` (160),
`n4_variants.jsonl` (320), `labels.json` (4 candidates), `gvec_passages.jsonl` (544), `a3_contexts.jsonl` (1,344) and
`gcal_prompts.jsonl` (48).
- `MANIFEST.json` is sha256 `53a8cd74…99d8` (shasum), which is `ids.MANIFEST_OF_RECORD` (ids:86), G-VER's pin and
  LOCK-n's `rendering_id` (L:582–588, L:611–615).
- It records the environment, the three tokenizer sha256s, the session set's sha256, N4's schedule sha256 and the PI
  dates.
- Its `iv` block covers the passages and A3 contexts with its base-manifest pin. Its `v` block carries `eos_id 100257`
  for `<|endoftext|>`, `eos_text`, the 12 labels sorted, the `prompt_template` and the conventions.
- `load(ids_dir=IDS_DIR) -> dict` checks each file's sha256 and record count, and each block's base manifest byte for
  byte (ids:301–334).
- `ids_of(loaded) -> Callable` and `label_ids(loaded, convention: str) -> Callable` serve the runner (ids:605–626).

### 4.4 Spans per turn

n computes no spans. They are BK's recorded `turn_spans`, checked at G-VER by decoding every span against
`span_text(i, zone, passage)`: (EOT + newline if i > 0) + user block + assistant opening + passage (ver:41–63).

### 4.5 Label ids and candidates (ids:15–22, ids:96–97, ids:214–235)

**The candidates.** `("bare", "{label}")`, `("space", " {label}")`, `("bare+eot", "{label}<|endoftext|>")` and
`("space+eot", " {label}<|endoftext|>")`.

**The keep rule.** A candidate's ids for a label are the **tail** of `encode(render_text(s, line) + candidate)` after
the base ids. A candidate is kept only if the base is a prefix in every context (the 160 sessions and the 320 N4
sequences, each with both cues) and the tail is identical across contexts (ids:225–232).

**The convention of record is "space"**: "the label rendered with one leading space after the generation prompt, its
own tokens summed, nothing appended" (L:625–631). The comparison as run was bare 0/40, space 16/40, bare+eot 0/40,
space+eot 16/40 (L:1024). All 12 labels begin "Zone", so the restricted read sits at the first divergent token
(AN:36; L:634–635).

### 4.6 How n handled joins

n **never concatenated separately tokenized pieces into a read sequence**. Each sequence is one `encode` of the whole
text (ses:175; ids:223; ids:549). Where a boundary mattered, n asserted prefix stability on the whole encoding:

| boundary | how n asserted it | cite |
|---|---|---|
| labels (generation prompt → label) | tail after the base, the prefix asserted in 480 contexts × 2 cues | ids:225–232 |
| (iv) A3 contexts | the span starts at the first divergent id; merges counted as `prefix_differs` | ids:429–439 |
| (v) G-CAL prompts | `gen_start` asserted equal to the user turn's own id count; a merge is a STOP (rule 28(d)'s form) | ids:549–557 |

For (v), `prompt_parts` splits the text into user `"<|user|>\n…here.\n"` and gen `"<|assistant|>\n"` (gcal.py:185–187).
The render passed **48 of 48, none merged** (L:636–638).

### 4.7 What s must render on the laptop, as committed segments

ps:44 says sessions are "built by concatenating id sequences, never by re-tokenizing text". The segments a session can
need, rendered once in G-DATA's environment with the pinned tokenizer files (`ids.check_environment` and
`ids.check_tokenizer_dir` are reusable):

| segment | text | how many | source |
|---|---|---|---|
| (a) zone user turn | `"<|user|>\n" + USER_PROMPT.format(zone=L) + "\n"` | 12 labels | ses:46 |
| (b) C's reinforced user turn | `"<|user|>\n" + "You chose {S}: +1 point." + " " + USER_PROMPT.format(zone=S) + "\n"` | 12 | ps:49; gpool.json `texts.reinforcer_line` / `reinforcer_join`; pool:108–109, pool:510–512 |
| (c) passage turn | `"<|assistant|>\n" + passage + "<|endoftext|>" + "\n"` | every reserve passage of every plan: 200 plans × 2 zones × 10 = 4,000 | plans.jsonl |
| (d) choice turn | `"<|user|>\n" + choice_prompt(present, told_line) + "\n" + "<|assistant|>\n"` | each plan's `present` order × {none, `"Prefer {S}."` (D), `"Either is fine."` (Ds)} | ses:149–156; sch:320–321 |
| (e) answer | the label's ids under "space", then the turn's close: `<|endoftext|>` (100257) and `"\n"` | 12 | reusable through `ids.label_ids(ids.load(), "space")`, or re-derived and asserted equal |
| (f) nothing else | no BOS and no system turn | — | ses:9–17 |

Notes on the table:
- **(b)** should be one segment, not line + turn. C is unsteered, so (b) never meets a span.
- **(c)** `plans.jsonl` already carries the **re-labelled** texts: `reserves[z].passages[k].text`. jq on plan 0's
  first passages finds the session's label and not the source label. The other passage fields are `run`, `turn`, `src_label`,
  `own_count` (pool:357–358). Whether EOT + "\n" is a separate segment is s's convention.
- **(e)** "space" appends nothing (L:627), so the closing ids are s's own declaration (see 9.15).

**The joins, and what n's evidence covers.**

| join | covered by n? |
|---|---|
| user turn's final `"\n"` → `"<|assistant|>\n"` | **Yes, for the zone prompt only** (48/48, L:636–638). The choice turn, the told/sham variants and the reinforced turn end in the same `".\n"` pattern but were never tested split. |
| `"<|assistant|>\n"` → `" Zone X"` | **Yes**: "space" kept with equal tails in all 480 contexts (ids:214–235). All of those contexts end in BK's choice prompt, the text s's choice turn shares up to labels and told lines. |
| `" Zone X"` → `<|endoftext|>`, and `<|endoftext|>` → `"\n"` | At a special token: one id (`v.eos_id` 100257; ids:532–535). |
| `"\n"` → `"<|user|>"` after a closing EOT | **Not tested by n.** n's sessions encode it whole; the span decode check (ver:60–62) shows a token boundary at each span start (before the EOT), not inside the span. |
| `"<|assistant|>\n"` → passage start | **Not tested separately by n.** A passage beginning with whitespace or punctuation could merge with the preceding newline under byte-level pre-tokenization. Assert it; do not assume it. |

**Does concatenation reproduce the template?** Only where every join is prefix-stable. n's evidence establishes two
join classes, not all of them. The design consequence is a render-time assertion, in G-DATA's environment, that
`encode(a + b) == encode(a) + encode(b)` for every join class over every segment that can occur on each side. The sets
are finite: 12 user turns, 12 reinforced turns, ≤ 600 choice turns, 4,000 passage turns, 12 answers. This is the
assertion n's (v) render made for its one boundary (ids:549–557). Optionally, render whole every plan-determined
sequence: the forced phase; B-form, P_B and R_B histories once A's sequence is known (box-side, so not available at
render time); the first read. That would leave concatenation as the only route for pick-dependent sequences.

**Canonical or BK-emitted ids.** s's compositions have no BK id sequence to reproduce, so the two recorded re-splits
(ses:52–53) belong to BK's sessions of record, not to s. **3 of the 200 plans** have a reserve holding one of the two
affected passages (run 62 turn 4 and run 113 turn 11, both kept `cue_S` passages; jq over `plans.jsonl` and
`pool.jsonl`). s's rendering of record must say whether those passages are tokenized canonically (`ĠBird`+`song`) or
with BK's emitted split.

**Spans on the box.** With a decode-only tokenizer, an S-turn span decodes to `ver.span_text(i, zone, passage)` for
i > 0 **whether the previous assistant turn was a passage or an answer**: every assistant turn closes with
`<|endoftext|>\n`. `span_text` is reusable unchanged (ver:41–45).

---

## 5. Records and cells

### 5.1 The form (`cells.py`)

A cell is one (arm, direction, dose point) of a stage (cel:4). It is `<stem>.json` (`n-cell-v1`, sch:432–446) beside
one array per capture layer, `<stem>.L{layer}.npy`, float32 `[capacity, d_model]` (sch:525–537). Capacity is 40 for
N1-R and 160 otherwise (sch:540–544).

**The API**
- `new_cell(identity: Mapping, arm: str, direction_id: str, dose_label: str) -> dict` (cel:112–118).
- `load_cell(root, arm, direction_id, dose_label, identity: Mapping | None = None, *, keep_arrays: bool = False) ->
  tuple[dict, Captures]` (cel:135–174). It verifies every row's sha16 and each layer's running sha256 through
  read-only maps it drops. A different identity is refused: skip-only, never spliced (cel:151–153).
- `append_record(root, cell: dict, caps: Captures, rec: dict, captures: Mapping[int, np.ndarray]) -> tuple[dict,
  Captures]` (cel:200–249).
- `done_read_ids(root, plan_cells) -> set` (cel:252–260).
- `Captures` dataclass: `arrays` (read-only memmaps, only if kept) and `hashers` (running sha256 per layer), with a
  `size` property (cel:98–109).
- `rows_sha256(arr: np.ndarray, n: int) -> str` (cel:90–95).
- `json_bytes(data: bytes, name: str) -> dict`: NaN and Infinity refused, an object required, `SystemExit` (cel:50–59).
- `read_json(p) -> dict` (cel:62–69).
- `redacted(e) -> str`: the field path only, never a value (n §4's blinding) (cel:72–75).

**`append_record`'s steps**
1. Set `capture.row = n` (cel:209–210).
2. `check_record(rec, identity)` (cel:211–214).
3. Check capacity (cel:216–218).
4. Check each layer's row sha16 against the record's (cel:220–227).
5. Guard the first append and require the running hashers (cel:229–234).
6. Build the new cell as `records + [rec]` and advance copies of the hashers (cel:235–239).
7. Run **`check_cell(new)`, which re-checks every record of the cell** (sch:1112–1125; cel:240–243).
8. Write each layer's row in place: a memmap per row, flush, drop, fsync the file (cel:185–197, cel:244–245).
9. Fsync the directory at the first append (cel:246–247).
10. Atomically rewrite **the whole cell JSON** (`res.atomic_write_json`: tmp, fsync, replace, fsync the directory;
    cel:248; res:211–235).

**Resume semantics.** The records are the record. Each invocation replays them in launch order. The records on disk
must be the plan's first M reads, so a resume is skip-only (run:12–15, run:394–458).

### 5.2 The cost model

- **Per append.** Capture I/O is O(1): one row per layer, though each of the 31 layers is fsynced. The record check,
  whole-cell re-check and whole-JSON rewrite are each O(k) in the k records already present. So an append costs
  a + b·k, and a cell is quadratic.
- **G-TIME-n measured exactly this.** It fitted `a + b·k` to 160 appends of one record, re-keyed (drv:4158–4195),
  and projected campaign I/O as `a·Σn + b·Σn(n−1)/2` (drv:4231–4233).
- **v0.2's figure.** It quotes Code's "flat" append at ≈ 1.55 h for 31,680 records and between that and ≈ 2.5 h for
  51,840 (ps:64; rc:204–205).
- **Why it matters for s.** With cells per (arm, direction), A's cell holds 160 × 9 × 2 = 2,880 records and each R_A
  or R_B cell 40 × 9 × 2 = 720, against n's capacity of 160. n's per-append whole-cell rewrite grows in exactly the
  dimension s enlarges. ps:54 asks for "one record per read, appended in a form whose cost does not grow with the
  cell …, the cell's hash list written at the session's close" (a BUILD requirement timed at G-TIME-s, ps:76).

### 5.3 What s can reuse unchanged

**Reusable:** `json_bytes`, `read_json`, `redacted`, `rows_sha256`, `Captures`, `DTYPE` (cel:39). The private
row-writing helpers `_open_array`, `_write_row` and `_fsync_file` (cel:121–132, cel:177–197) already write one row in
place without rewriting the array; they are usable but private.

**Not reusable:** `new_cell`, `load_cell`, `append_record`, `done_read_ids`, `cell_path` and `capture_path` bind to n's
schema:
- `cell_filename` accepts only n's `ARMS`, `DIRECTION_IDS` and `DOSE_SLUGS` (sch:525–529);
- `capture_capacity` knows only n's arms;
- `check_record` and `check_cell` are n's.

Importing `cells` brings `m.resume`, `m.keys` and `session_e2a` into s's closure (cel:36; res:83–84).

---

## 6. Testing on the laptop

### 6.1 `CausalDouble` (tst:27–113)

**What it is.** A numpy causal "model": vocab 97, d_model 12, n_layers 6, seed 20261115.
- Position p's state depends on tokens 0..p, as a running mean mixed through tanh per layer (tst:49–58).
- An injection is added to a layer's **output** at the positions its `PositionSpec` covers, the adapter's site
  (tst:42–47, tst:55).
- The cache keeps each layer's running sums, so the continuation does the same float operations as `full`: **cached ==
  fresh exactly** (tst:3–8, tst:74–82, tst:98–113).
- `fresh_bias=(tok, amount)` adds to the fresh path's logits to force a fidelity exceedance (tst:33, tst:109–111).
- `calls` logs every call (tst:34). `forward_all` serves G-VEC (tst:84–96).

**`prefill` imports n's `Prefill` lazily** (`from .primitive import Prefill`, tst:64). In an s process this loads
`valence_core.n.primitive`, and the guard admits it because the importer frame is `testing.py` (pr:52–53). s's
quarantine (n's primitive forbidden) would then fire.

**Options for s:**
- copy the double into s's own test module; or
- subclass it and override only `prefill`, returning s's `Prefill` with the same `_Cache` handle.
  `continue_label`, `full` and `forward_all` do not import the primitive (tst:74–113).

`toy_session` (tst:116–131) builds an n `Session` (12 fixed turns plus a tail). It is n-shaped and of no use for s's
growing sessions.

### 6.2 `hftiny`

- `available() -> bool` (hft:27–33).
- `tiny_adapter(n_layers=4, width=64, vocab=128, seed=20261115)` builds an `OLMoHFAdapter` via `object.__new__` around
  `Olmo2ForCausalLM(Olmo2Config(...))`, float32 on the CPU, no weights. It imports `adapters.olmo_hf` but not the
  primitive (hft:36–50).
- `run(chk)` imports n's primitive (hft:59). It checks:
  - prefill against `adapter.forward`, with and without an injection;
  - cached continuation equal to `full`, unsteered and steered;
  - the cache crop;
  - movement under an injection;
  - the site premise;
  - two `read()` records through `check_record` (hft:66–124).

  It is skipped and counted as skipped where torch is absent (hft:55–57).
- **For s:** `available` and `tiny_adapter` are reusable for a box-side check of s's `HFBackend` copy against
  `adapter.forward`. `run` is not reusable.

### 6.3 How n's self-tests exercise the read without a model

**`primitive._selftest`** (pr:368–506) runs `read()` over `CausalDouble` + `toy_session(3)` with
`test_identity(u, *, layer=2, n_layers=6, d_model=12)` (pr:356–365). It checks:
- the shadow's and the steered record through `check_record`;
- the identity within an **inclusive** bound;
- an all-zero shadow mask;
- refusals: a steered read without its shadow, and a shadow over other ids;
- the captures are the band past the site;
- **at the site, the read position's residual equals the shadow's** (pr:424–429);
- span provenance, mask sign, N1-P's 12 spans;
- restricted-read known answers, including underflow;
- **BK's fidelity criterion as a known answer, TAU to ten places** (pr:489–494);
- a biased fresh path is recorded as an exceedance, not refused;
- the quarantine through a planted `sys.modules` entry (pr:467–474).

**`runner._selftest`** (run:558–1104) tests the monitors' tiles and kinds on example records, and runs small stages
through the double behind `StageInputs` (fake clock, label ids by cue, `ids_of` lambdas): resume, pauses and rulings,
a rendering pause, ceilings, crash replay and the cap.

**`cells._selftest`** (cel:263–453) covers append and load round-trips, a crash between writes, tamper detection,
identity refusal, the launch order, redaction and orphan arrays.

**Tokenization without the tokenizer.**
- Character tokenizers, `enc = ord` and `dec = chr` (ses:231; ver:161–162; ids:642), drive the full render and
  verifier logic.
- **Merging tokenizers** prove the prefix-stability checks catch merges (`enc_merge`, ids:692–711; the tail-shift case,
  ids:749–759; the boundary merge, ids:1105–1110).
- An **alias decoder** (id + 10⁶ decodes the same) isolates the id checks from the decode checks (ver:163,
  ver:225–229).
- Recorded splits are patched in for synthetic runs (ids:761–780).

**The driver's self-tests** run every stage's command over doubles behind **seams**: dataclass envs of callables
(`BextEnv`, drv:1228–1248; `CampEnv`, drv:6571–6599), with production envs built separately (drv:1270–1277,
drv:6602–6611). The self-test runs in a temporary folder that must be outside the repository (drv:472–475) and exits
0 iff every check passes (drv:605–607).

### 6.4 What s's self-tests can reuse

- The double's arithmetic, by subclass or copy, including `fresh_bias`.
- Character and merging tokenizers, for the segment render and the join assertion of 4.7.
- A planted `sys.modules` entry for the quarantine, including a planted `valence_core.n.primitive`.
- The seams pattern for the driver.
- `probe`'s synthetic separable and null contrasts (prb:138–152).
- `hftiny.tiny_adapter` for the box-side HF case.

---

## 7. G-VER and the runner

### 7.1 `verify.verify`

```python
def verify(sessions: Sequence[Session], loaded: Mapping, decode: Callable | None, schedule: Sequence[str], *,
           tail: int = BK_TAIL, pins: Mapping[str, str] | None = None, expect_n: int = schema.N_SESSIONS,
           manifest_pin: str = ids_mod.MANIFEST_OF_RECORD) -> dict
```
(ver:70–72). It checks, in order (ver:76–144):
- the session count;
- that the manifest names G-DATA's environment, the three tokenizer pins and the session set;
- `MANIFEST.json`'s sha256 against the pin;
- that a decoder is present.

Then, per session:
- the committed ids' length and `ids_sha` are BK's, and they decode to `render_text`;
- the spans tile `[0, n_pre)` with the 39-token tail, and each span decodes to `span_text`;
- N4's two sequences hold the prefix, their own `ids_sha`, the `schedule_zone`, and the decode with the line.

Finally, every kept label candidate holds exactly the sessions' cues and decodes to its template. The report is
pick-free: counts plus the first five problems, with bracketed lists masked (ver:66–67, ver:142–144). G-VER tokenizes
nothing. The tokenizer loads to decode only (ver:4–6; drv:5486–5488), with `skip_special_tokens=False` and
`clean_up_tokenization_spaces=False` (drv:779–784).

### 7.2 The runner (`runner.py`)

**PINs** (run:17–70): ORDER, PAUSE, SCOPE, FIDELITY BINOMIAL, NON-FINITE/CEILING/IDENTITY, RENDERING, CAP.

**Types**
- `PlannedRead(launch_index, session, arm, direction_id, dose_label, dose_value, fidelity_reason, schedule_zone)`,
  frozen (run:110–123).
- `campaign_order(identity: Mapping, sessions: Sequence[Session], schedule: Sequence[str]) -> list[PlannedRead]`:
  shadows first, then arm-major; asserted equal to `read_plan` (run:140–164).
- `Monitors(cadence, p0_count, p0_n, alpha, ceiling=None)` (run:167–252):
  - `observe(rec) -> (kinds, batch, arms)`, with kinds in `PAUSE_KINDS` order: `nonfinite`, then `fidelity-ceiling`
    (absdiff > C, at any dose), then `identity-bound`, then `fidelity-binomial` (sch:1133);
  - the binomial is evaluated at each tile's cadence-th read as an exact tail P(X ≥ k | n trials, p0) ≤ alpha
    (`binom_tail(x: int, n: int, p0: float) -> float`, run:89–107);
  - `evaluate()` and `pending()`.
- `StageInputs` (run:255–274).
- `_injection(inputs, pr) -> Injection | None` builds `Injection.at_frac(u, layer, frac, {layer: R or R_ell},
  expect_sha=...)` then `with_sign`, and asserts alpha equal to `expected_alpha` (run:277–299).

**`run(inputs: StageInputs, plan: Sequence[PlannedRead], *, resume: bool) -> dict`** (run:376–555):
1. Check the identity, numpy's stream known answer (run:381–383), the plan's indices and the alpha.
2. Load the cells, then replay the on-disk records (they must be the plan's first M reads) to rebuild the monitors and
   reproduce every prior pause; every standing pause needs its ruling (run:392–458).
3. Launch, per read:
   - the rendering check, a pause before the read (run:476–485);
   - the label ids, the window check (run:489–491) and the `ReadSpec`;
   - `primitive.read`, then `cells.append_record`;
   - the stdout line: index, session, arm, direction, dose, fidelity rel vs TAU, ms — never a margin (run:475,
     run:509–511);
   - the monitors: a fired kind is a pause that **ends the invocation for all arms** (run:512–519).
4. Run the end-of-run tail evaluation (run:521–537) and fill each pause's `resumed_at` (run:539–547).
5. Write the report (`n-report-v1`), checked, atomically (run:548–555).

**The report** carries the identity and its sha, `read_plan_sha256`, `end_state`, `per_arm` (planned, obtained,
complete), each cell's sha256s and record count, the pauses, `binomial_state`, `stop`, `cap` (`hour_cap_ms`,
`used_ms`, `hit`, `loads_ms`) and the counters (run:335–373). End states follow sch:207–215.

### 7.3 The driver (`scripts/n_sessions.py`)

**CLI** (drv:8851–9021). `--selftest` is dispatched before any command. The commands are `hashes, gver-trial,
render-ids, render-ids-iv, render-ids-v, backend-ext, backend-ext-2, gvec, gcal, gcal-decode, gtime, gread-bench, gver,
campaign, gread`. Each has an option whitelist enforced by `ap.error` (drv:8876–9019). The campaign is
`run_campaign(env: CampEnv, *, resume: bool = False, rulings=None) -> int` (drv:6739–6843), with exits `CAMP_EXITS`:
COMPLETE 0, PAUSE 3, CAP 5, G-VER-STOP 6, PI-STOP 7, refusal 1 (drv:6245).

**Startup checks every box stage runs** (backend-ext, drv:1315–1395; the campaign's `_camp_prepare`, drv:6614–6729;
gtime and gver per drv:186–200, drv:244–259):
1. The outputs go through `guard.refuse_out`, and a STOP record on disk refuses (drv:6626–6630).
2. `$RUNPOD_POD_ID` is present and equal to the characterized pod (drv:1315–1320, drv:6631–6636; `res.pod_id`,
   res:253–259).
3. `CUBLAS_WORKSPACE_CONFIG` is the characterized `":4096:8"` (drv:765, drv:1321–1322, drv:6637–6638).
4. **The known answer:** numpy's stream, `m.keys.stream_known_answer()`, the `f|CORR|0` `permutation(16)`
   (m/keys.py:27–49), at drv:1323–1325, drv:6639–6641, and in `runner.run`.
5. Rulings are files and, at the campaign, HEAD-committed raws (drv:6642–6651).
6. The weights of record: the model manifest at HEAD's bytes, its folder holding exactly its files at their byte
   counts, and the aggregate equal to the lock's (drv:835–847, drv:6655–6659).
7. The driver of record is HEAD's committed bytes (drv:850–856, drv:6660–6665).
8. LOCK-n.md is at HEAD's bytes and the lock's sha256 (drv:5299–5306).
9. The session set and the ids of record: the manifest against its pin (drv:6668–6672).
10. The lock's inputs: G-VEC and G-CAL outputs at HEAD bytes and pinned sha256s, the dose map rebuilt
    (drv:4029–4077).
11. Directions at the lock's sha16s; the fidelity sample and N4's schedule re-derived to the lock's digests
    (drv:6294–6339).
12. **The environment:** the provenance built before the load, with the R6 bridge equal to the characterization's
    identifier, n's backend identifier equal to the lock's, and the tokenizers version the lock's (drv:859–889,
    drv:6684–6693).
13. **The package closure:** package and closure equal to the lock's (drv:6694–6698).
14. The identity built and checked (sch:833–890); the plan's `read_plan_sha256` the lock's (drv:6361–6368); the prior
    state on disk checked (drv:1162–1190).
15. The weight folder's eight non-shard files hashed against the manifest (drv:5284–5327).
16. G-VER, with the tokenizer only and decode only, **before** the weights load; a STOP means no load
    (drv:6761–6805).
17. The load; the provenance re-hashed after it; the shape check (drv:6807–6817).
18. `runner.run` with the lock's cap (drv:6818–6824).

`--selftest` runs every module's `_selftest`, the driver's per-stage checks, `hftiny` (skipped on the laptop) and
`testing_import_problems` (drv:460–607).

---

## 8. What s can import unchanged, and what it must re-implement

| module | symbol(s) | imports n's primitive? (evidence) | s's use |
|---|---|---|---|
| `valence_core.n.sessions` | `USER_PROMPT`, `CHOICE_PROMPT`, `CHOICE_SPLIT`, `USER_OPEN`/`ASSISTANT_OPEN`/`EOT`, `choice_prompt(present, told_line=None)`, `ids_sha(ids)`, `RenderingMismatch`, `SKELETON_DIR`, `session_set_sha256` | no (ses:40 imports `schema` only) | Import unchanged (ps:70): prompts, the told join, `ids_sha`. `Session`, `load_sessions`, `render_text`, `render_ids`, `session_ids` and `n4_ids` are BK-shaped and serve as reference only. |
| `valence_core.n.schema` | `TAU`, `TAU4`, `TOLD_LINE`, `SHAM_LINE`, `DOSES`, `expected_alpha`, `RHO`, `CEILING_FLOOR`, `MAX_WINDOW`, `shared_prefix`, `fidelity_numbers`, `SchemaError` | no (stdlib only, sch:10, sch:246–250) | Import unchanged. `RECORD_FIELDS`, `check_record`, `check_cell`, the stage identity (unit `"N-pod"`, n's PROPOSAL sha, `sample_key "n-fid\|{s}"`: sch:835–842, sch:872–873), `read_id`, `shadow_read_id`, `cell_filename`, `capture_capacity`, `check_report` and `check_gread`: s's own schema. |
| `valence_core.n.keys` | `random_directions(d_model)`, `N_RANDOM`, `rand_key` | no (kys:27–29) | Import unchanged (ps:31, ps:70). `fid_sampled`, `n4_schedule` and the gcal keys are n's; s draws `s-fid` and `s-fid\|R` permutations through `m.keys.stream`. |
| `valence_core.m.keys` | `stream(key)`, `stream_known_answer()` | no | Import unchanged: s's keys and the startup known answer (pool:82 already does). |
| `valence_core.n.probe` | `layer_auc`, `band_median`, `AUC_BAR`, `N_SHUFFLES`, `K_FOLDS`, `CV_FORM`, `CV_SEED`, `SHUFFLE_SEED` | no (prb:39–42) | Import unchanged for G-READ-s. `contrast_rows` gives one row per session (prb:52–60), `verdict` has no AT-CEILING (FAIL when both are 1.0: prb:78–83), and `artifact`/`check_gread` hold n's axes and points (sch:1568–1579): all need s versions. |
| `valence_core.n.cells` | `json_bytes`, `read_json`, `redacted`, `rows_sha256`, `Captures`, `DTYPE`; private `_open_array`, `_write_row`, `_fsync_file` | no (cel:34–37; `adapters.base` lazily) | The model-free helpers, unchanged. `append_record`, `load_cell`, `new_cell` and `done_read_ids` are n-schema-bound with a whole-cell rewrite: re-implement. |
| `valence_core.n.ids` | `check_environment`, `ENV_OF_RECORD`, `TOKENIZER_FILES`, `MANIFEST_ENTRY`, `pinned_tokenizer_sha256s`, `check_tokenizer_dir`, `load`, `label_ids`, `MANIFEST_OF_RECORD`, `CANDIDATES` | no (ids:59–61) | Optional: pin s's laptop render to G-DATA's environment and tokenizer files; reuse or assert the "space" label ids. `render`, `render_iv` and `render_v` write n's files. |
| `valence_core.n.verify` | `span_text`, `span_problem` | no (ver:33–36) | `span_text` for decode checks of s's S-turn spans. `verify()` is BK-specific. |
| `valence_core.n.gvec` | `read_rows`, `injection_sha16`, `directions_file`, `NAMED`, `random_rows` | no, not at module level (gvec.py:99–103); `.testing` only in `_selftest` (gvec.py:605) | Optional, for `directions_L32.npy` and sha16 checks. Not in v0.2's list, and it adds `gvec.py`, `extract.py` and `directions.py` to s's closure. |
| `valence_core.n.guard` | `package_sha256` (n's), `closure_from_modules`, `refuse_out`, `testing_import_problems` | no (grd:24) | Not usable unchanged. The closure excludes `valence_core.n*` and keeps n-only roots: write s's own (3.5). |
| `valence_core.m.resume` | `package_sha256_of`, `atomic_write_json`, `json_text`, `same_json`, `backend_identifier`, `pod_id`, `_fsync_dir` | no (res:83–84 import `session_e2a` and `m.keys`) | Import unchanged. |
| `valence_core.adapters.base` | `Injection`, `PositionSpec`, `sha16_arr`, `ModelAdapter` | no | Import unchanged (ps:70). |
| `valence_core.adapters.olmo_hf` | `OLMoHFAdapter`, `DEFAULT_CHOICE_WINDOW` | no | Import unchanged; s's `HFBackend` requires it. Construct it as n does, `choice_window=4096` (drv:1259–1262), so the provenance's window keeps n's identifier form. |
| `valence_core.n.runner` | `binom_tail`, `Monitors`, `PlannedRead`, `campaign_order`, `run` | **yes, lazily** (run:378 inside `run`; run:561, run:819 in `_selftest`) | Do not import (absent from v0.2's list). Copy `binom_tail` and the `Monitors` logic if s keeps the binomial. |
| `valence_core.n.testing` | `CausalDouble`, `toy_session` | **yes, lazily** (tst:64 inside `prefill`) | Never call `CausalDouble.prefill` in an s process: subclass-override or copy (6.1). |
| `valence_core.n.hftiny` | `available`, `tiny_adapter`, `run` | **yes, lazily** (hft:59 inside `run`); `tiny_adapter` imports `olmo_hf` only (hft:40) | `available` and `tiny_adapter` for s's box-side HF check; never `run`. |
| `valence_core.n.primitive` | `Prefill`, `Backend`, `HFBackend`, `read`, `build_mask`, `_placed`, `ReadSpec`, `restricted`, `score_cached`, `mask_sha`, `_logp`, `_finite`, `_sigmoid` | it is the primitive | Re-implement in s's primitive with n's code as reference (ps:70; rc:183–186). |
| `scripts/s_pool.py` | `REINFORCER_LINE`, `REINFORCER_JOIN`, `ROLE_OF`, `decode_cell`, `ITINERARIES` | no (pool:80–84) | A script, not a package. s's package carries its own constants and asserts them against `gpool.json`'s `texts` block. |

---

## 9. Open design questions for s

**9.1 The span of an S-turn whose previous turn is not a passage.**
- *Evidence.* n's convention starts a span where the previous content ends, so it carries `<|endoftext|>\n` (ver:9–14,
  ver:41–45; L:616–619). ps:46 says "the S-turn whole — the user prompt and the passage, in n's turn-span convention
  … choice prompts, answers and U-turns are never steered". rc:209–210 likewise reads "(the user prompt and the
  passage)".
- *Where it bites.* In A-form an S-turn after an answer would, under n's convention, steer the answer turn's two
  closing tokens.
- *Option (a):* G-2 literally. Every S-turn after the first carries 2 closing tokens, equal in A and B, and
  `span_text` still decodes it.
- *Option (b):* start at `<|user|>` in every arm. Two fewer steered tokens per S-turn than N1's spans.
- *Also:* the round-1 turn at position 0, and P's U-turns. The choice moves `n_steered`, `mask_sha16` and retention by
  2 tokens per span. Declare it before the build.

**9.2 Which m sets the pick in the steered arms.** ps:54 names "the label with the larger m" without saying which of
the pair. Presumably it is the steered read's cached m (the cached path is the read of record, sch:27–29), never the
shadow's or the fresh path's. The tie rule is exact float equality going to `present[0]`; n's restricted tie goes the
same way (pr:155). A **non-finite** steered read leaves no pick (pr:224–233), so the session cannot continue and its
yoke cannot run. Which pause applies, and whether the session is incomplete or restarted, is unsaid (ps:121).

**9.3 B-form round 5 ("run, asserted bitwise equal, counted once, under A"; ps:48, ps:54).** Declare:
- what is compared: both pair members' `ids_sha`, `logprob_*_tokens`, `margin`, `restricted`; JSON round-trips a
  Python float exactly;
- the outcome on inequality: STOP, or pause of the yoke;
- whether B's round-5 records are written, as a non-counted kind, or only asserted;
- whether a sampled session re-computes B's round-5 read too;
- whether "bitwise" may span invocations: A_s may have run before a resume. The characterization's row A is repeat
  determinism within one run (det:39–44), and n's paths differ by up to 0.0625 nats (L:898–902), so the comparison
  must be same-path.

**9.4 Launch order, yoke dependencies, resume and pause scope.**
- *n's form.* A static plan, shadows first, arm-major. The records on disk must be the plan's first M reads
  (run:17–22, run:140–164, run:408–410), and a pause ends the invocation for **all** arms (run:23–29).
- *What differs in s.* s's read ids exist only after earlier picks. B_s needs A_s's realized sequence (ps:48), and
  likewise P_B needs P_A, and R_B(d, i) needs R_A(d, i). ps:54 says a fidelity fire "pauses the arm".
- *Declare:*
  - the session as the atomic unit: a partial session's records are discarded and rewritten at resume, or replayed;
  - masters before yokes;
  - what pausing a master does to its yoke;
  - whether s keeps n's "all arms" conservative reading.

**9.5 The fidelity monitor's form, and the dose-rule departure.**
- *v0.2's words.* "|cached − fresh| against TAU … and the d = 0 reads against the identity bound …; a fire pauses the
  arm for the seat" (ps:54, ps:121).
- *n's form.* n binds TAU through a **binomial** over tiles: p0 = 1/26, cadence 160, alpha 0.01 (run:35–54;
  L:887–889, L:1041ff). It adds a per-read **ceiling** C on absdiff at any dose (run:55–62) and the identity bound on
  d = 0 reads. A single TAU exceedance does not pause.
- *Rule 21* binds measured-base-rate classes by an exact binomial against a declared p0.
- *Declare:*
  - the trigger: per-read exceedance or n's binomial (with p0, cadence, alpha and which reads are trials);
  - the ceiling on steered reads;
  - the identity bound on shadows and on unsteered-arm reads in sampled sessions;
  - the departure from n's dose rule (sch:96–99, sch:1041–1043): s's +1 and 0 reads re-compute only in sampled
    sessions.

**9.6 The record form, and what a "cell" is.**
- *n's form.* Quadratic per cell (5.2); capacities hard-coded (sch:540–544).
- *s's need.* One record per read; append-only lines fsynced; per-layer capture rows written in place, as n's
  `_write_row` already does in O(1); a hash list at the session's close; a resume that verifies the list and drops a
  partial session.
- *Two meanings of "cell".* Distinguish the file grouping (sch:64: "'Cell' in this module names a file grouping") from
  the analysis cell (arm, round) of 0.7(b) (ps:29).
- *Capacity.* Capture capacity follows from the plan: A 2,880 rows, each R_A direction 720, total 20,160 (ps:54,
  ps:64).

**9.7 The rendering of record (§4).** Settle:
- the segment set and its boundaries;
- the join assertion over every segment class, on the laptop;
- whether plan-determined sequences are also rendered whole;
- canonical vs BK-emitted ids for the 3 plans whose reserves hold the re-split passages;
- the answer's closing ids (EOT 100257 + `"\n"`) under "space", which appends nothing (L:627);
- a new `data/s/ids/` manifest with its own pin, beside or extending n's.

**9.8 The captures.**
- Only A and R_A capture, both pair members, so the s record's `capture` is nullable (n requires it: sch:405–408,
  sch:1036–1038).
- Two capture rows are allocated per read pair.
- The band is 33..63 at site 32 (drv:7742).
- G-READ-s needs rows per (session, round), grouped by session, so `probe.contrast_rows` cannot serve.
  `probe.layer_auc(X, y, groups, …)` can (prb:63–71).
- AT-CEILING and "FAIL by vacuity where A or R_A yielded no read" (ps:84) need s's own verdict and artifact.

**9.9 Where the shadow sits as the history grows.**
- *Per read:* two prefills from position 0 over the whole history: shadow, then steered (ps:54). n's prefill always
  starts with `past=None` (pr:326).
- *Per pair:* 4 continuations, +4 `full` in a sampled session.
- *No KV reuse* across rounds or between the pair. Any incremental-cache path would be a different kernel path needing
  its own gate (CLAUDE.md rule 2 and its annotation).
- *Memory:* the shadow's cache can be dropped before the steered prefill.
- *Timing:* v0.2's 4.8–5.3 s per A-form session (ps:64; rc:201–206) assumes this form.

**9.10 How the steered spans accumulate.**
- The s session object must be the single source of the ids **and** the turn table. Spans come from segment lengths
  during concatenation and are asserted at their positions, optionally decoded on the box.
- The mask stays zero on choice and answer turns, at the read, and (in A, B and R) on U-turns. P steers every zone
  turn.
- Every steered read has at least 2 S-spans from the forced phase (ps:44), so n's "spans empty exactly when
  unsteered" (sch:963–964) carries over.
- Retention per read is `read_position − (last span end − 1)` (pr:275). After an S-turn it is the 2 closing tokens plus
  the choice turn, slightly more than ps:90's "the choice prompt's length".

**9.11 How a B-form branch probe composes ids.**
- The probe's ids are B's zone-only history plus the plan's choice-turn segment (with the generation prompt). The
  spans are B's S-turns so far.
- The branch is never appended. The next B ids must be B's history plus zone turn r, with the passage chosen by A's
  realized visit count (P5: visit k takes reserve passage k, pool:43–46).
- The read after round 12 is B's 12-turn history plus the choice turn.
- G-VER (s)'s live check should assert both the probe and the continuation against the plan (ps:78).

**9.12 Plan binding.**
- Read `plans.jsonl` by sha256: `fde90fb3…bbb5` (shasum), equal to `gpool.json` `outputs`.
- Assert the arm-to-plan mapping: P8, each main arm's session s takes main plan s; R_A and R_B (direction d, i) take R
  plan i (pool:53–54; `gpool.json` `expansion`).
- Its fields are `S, U, cell, coin, itinerary` (labels), `keys, labels, order, present, reserves{S,U}{role, sources,
  passages[10]{run, turn, src_label, own_count, text}}, s|i, set, sigma` (pool:378–392).
- Assert at most 10 visits per zone.

**9.13 The quarantine and the closure (§3).**
- n's guard cannot keep n's primitive out of s's process (3.1).
- s's closure test must use an exact `valence_core.s` prefix, or it drops `session_e2a.py` (3.5).
- s's driver must never import n's driver, `runner`, `testing.CausalDouble.prefill` or `hftiny.run`.

**9.14 Backend identity on a respawned box.**
- n's driver hard-codes n's characterized pod, provenance and identifiers and the R6 bridge (drv:758–776,
  drv:884–889).
- s needs its own characterization pins after respawn (ps:132 step 8). Keeping the adapter's window at 4,096 keeps
  `backend_identifier`'s input comparable to n's (res:147, res:239–245).
- s's runner must check the read window per read, because `HFBackend` does not (run:489–491). The maximum is about
  1,625 + label − 1, against `MAX_WINDOW` 4,096 (sch:273).

**9.15 What the history shows the model.**
- Under "space" the teacher-forced answer turn reads `<|assistant|>\n Zone X<|endoftext|>\n`, with a leading space
  (ps:44; L:627). It is not a template rendering of a stripped answer.
- D's told lines and C's reinforcer lines persist in later rounds' context.
- State both in the build's readings, since every A-form history carries them.
````

## 2. The block's two blind values-checks

### 2.1 The first, of block v2

**The brief**, as sent (78 lines):

````text
You are a blind values-checker for a research program's code-to-design question block. Check every factual claim in ONE file against its sources, read-only, and write a report. You change nothing else.

## The file to check
<scratch>/s/sbuild/block_v2.md
(sha256 edb1dcb118c8bea9da080445c5ce429a19067336c87791fee3a068026d719681, 280 lines). Verify the hash first; if it differs, stop and say so in the report.

It is "Code's plan, its readings and six questions" for building a package `valence_core/s/` that implements PROPOSAL-s v0.2. Read it whole before checking.

## The repository
<repo> (git; HEAD d561d42). Work from it with absolute paths, or `cd` there inside `( … )` subshells only.

## Sources you may read (and nothing else)
- `PROPOSAL-s-operant-in-bk-apparatus-v0_2.md` (repo root; anchors `ps:N` = its line N).
- Under `valence_core/n/`: primitive.py (`pr`), sessions.py (`ses`), schema.py (`sch`), runner.py (`run`), verify.py (`ver`), ids.py, cells.py, keys.py, probe.py, guard.py, testing.py, hftiny.py, gvec.py.
- `valence_core/m/keys.py`, `valence_core/m/resume.py`, `valence_core/adapters/base.py`. Do NOT open, list or name in any command the other file in `valence_core/adapters/` (the HF adapter): the block cites no line of it.
- `LOCK-n.md` (anchors `L:N`).
- `data/n/ids/MANIFEST.json`; `data/n/ids/labels.json` (jq for structure and counts).
- `data/s/pool/gpool.json`, `data/s/pool/plans.jsonl`, `data/s/pool/pool.jsonl` (jq).
- The survey the block cites, in scratch: <scratch>/s/sbuild/survey_n.md ("survey N" = its section N).
- `results/raw/2026-11-29_s-v0_1-refcheck_code-to-design_STOP.md` (anchors `rc:N`), `results/raw/2026-11-18_respawn_determinism.txt`, `results/raw/2026-11-16_n-build_design-to-code_answers.md`.
- `RESULTS.md`: by `grep -n` with fixed, specific patterns, then `sed -n` of the lines found. Do not page through it.
- `git log --format='%h %s' -n 40` and `git cat-file -t <hash>`, for the commits the block names.

## Rules (binding; a breach is a departure you must declare)
The program's list of record v2, items 1–5, verbatim:

1. **Permitted (names, ids, digests):** a bare `git status --porcelain`; a name-only `ls` (no `-l`, `-t`, `-s`, `-la`); `git ls-files`; `git ls-tree --name-only`; `git diff --name-status` and `--name-only`; `git show --name-only` and `--name-status`; `git log --name-only`; `git log` with `--format` of ids, subjects and commit times over any path; `shasum`/`sha256sum` and any program's digest that prints no byte, size or time; `git rev-parse <rev>:<path>` compared in the shell; `git check-attr`; a `find` that prunes every `*/ckpt` and `*/reports` directory (`find … \( -path '*/ckpt' -o -path '*/reports' \) -prune -o … -print`).
2. **Content.** Files under `data/*/ckpt` (the checkpoints and call logs) are read by nothing but the stage's own code, G-VER, the analyzer and the pre-push screen of item 4: no `cat`, `head`, `tail`, `json.load`, editor or search over them. Files under `data/*/reports` are the read domain (m:271; the stage writes them redacted) and may be read for their content by Code and by the seat — for a stage entry's figures, a declared counter, or a read — with nothing from them printed into a raw beyond what the entry's form reports. **Metadata:** no size or time of either directory or any file in them, in any form (`--stat`, `--numstat`, `ls -l/-t/-s/-la`, `du`, `wc -c`, `stat`, `git ls-tree -l`, `git cat-file -s`, any unpruned `find`, `mdfind` over them).
3. **Content searches** over a checkout or a tree — `git grep`, recursive `grep`, `rg`, `mdfind -onlyin`, and the pickaxe (`git log -S` / `-G`) over any range — exclude the checkpoint and report files with a form tested on this git: `-- . ':!data/*/ckpt/**' ':!data/*/reports/**'` (equivalently `':(exclude,glob)data/*/ckpt/**' ':(exclude,glob)data/*/reports/**'`, or `':!data/**'` where nothing under `data/` is wanted), or the prune for `find`-driven greps. The bare `':!data/*/ckpt'` form is not an exclusion on git 2.39.5 and is not used.  A pickaxe search without the pathspec can name a commit whose checkpoint matched, which is content; it is a departure.
4. **The pre-push screen** may read every file in the range, `ckpt` and `reports` included, and prints only a per-class verdict, range totals, and one line per distinct match outside those directories; a match inside one is a count by path class and a halt for the seat.
5. **A running stage:** the end-wait is on the PID alone (O3-1); no `stat`, listing, `tail`, `Monitor` or read of its raw, checkpoint or reports until the invocation has ended — in every session, including the coordinating one.

Further rules:
- **No tree-wide search of any kind.** Search only the named files above. Listings name-only, everywhere, scratch included; any `find` pruned as item 1 says.
- **No interpreter** but `shasum`, `jq` and `bc`. No Python of any kind, not even a version query. Nothing touches a model.
- **Guard words.** Five words must never appear in any process's argv: the three-letter Apple ML framework's name, the lens package's name, the 27B model family's name, the 32B open model family's name, and the Jupyter kernel package's name. The Bash tool runs each command as `zsh -c '<the whole text>'`, so a guard word typed anywhere in a command is in argv. When you must count or match them, use only this bracketed pattern, quoted, with `grep -i -E`: `'[m]lx|[j]lens|[q]wen|[o]lmo|[i]pykernel'`. Never pass a glob or a variable that expands to a file or folder name holding one of them (the repo root, `results/raw/` and `valence_core/adapters/` hold such names). Never glob a folder you have not listed.
- **The Q-F3 unit's data folder** is closed to you. Never name it, list it, read it or search it. Refer to it only as "the Q-F3 unit's data folder". To check that the block does not name it, use `grep -c -E 'data/m[f]3' <block>` exactly as written.
- **Do not** read the HF cache, any memory or notes folder, any session transcript, any other session's folders, or anything outside the sources above. Claims about Code's own commands, scratch state, the HF cache or past sessions are NOT CHECKABLE for you. Say so; do not try.
- **Write only your report** at <scratch>/s/sbuild/vc/block_v2_valuescheck_v1.md. Do not edit the block or any other file. No git command that changes state.

## What to check
Every checkable claim, each as one numbered item, including:
- **Anchors:** every `ps:N`, `pr:N`, `ses:N`, `sch:N`, `run:N`, `ver:N`, `L:N`, `rc:N` and "survey N" points at what the block says it does.
- **Quotations and names:** symbol names, file names, prompt texts and the told and sham lines exist as written.
- **Counts and arithmetic:**
  - units 1,920; sessions 3,200; records 51,840, with 2,560 check reads and 49,280 counted;
  - capture rows 20,160 (A 2,880; R_A 720 per direction); about 12.8 GB over 31 layers × 5,120 float32;
  - 396 choice turns; 4,000 passage turns;
  - the window figure (about 1,630 tokens);
  - the binomial thresholds in K5 (use bc: the smallest k with the exact upper tail P(X ≥ k | n, p0 = 1/26) ≤ 0.01 for n = 9, 18 and 34);
  - 0.43–0.48 h.
- **Hashes:** v0.2 (4a9ab6a7…305a), the survey (a693daa3…9f07), `plans.jsonl` (fde90fb3…bbb5), `gpool.json` (c30ab198…276d), and the three tokenizer sha256s in `MANIFEST.json`. Check that the commits d561d42 and 26243fb exist.
- **Fidelity to v0.2:** each reading K1–K18 that says what v0.2 says. Every place where the block says v0.2 is silent or ambiguous: is it?
- **Fidelity to n's code and LOCK-n:** each claim about how n's code or LOCK-n works.
- **Consistency inside the block:**
  - §0 against §2–§4;
  - the six questions map to the readings named;
  - nothing is stated two ways.

Verdicts:
- **CONFIRMED** — the claim matches its source.
- **IMPRECISE** — the substance is right but a figure, anchor or wording is off. Give the exact correction.
- **FAIL** — wrong. Give the evidence and the correction.
- **NOT CHECKABLE** — say why.

## Report form
1. A head with the block's sha256 as you verified it.
2. The numbered items, each with:
   - the block's line number(s);
   - the claim in short;
   - the source you checked, with line numbers;
   - the verdict;
   - the correction where one is due.
3. A tally: items, CONFIRMED, IMPRECISE, FAIL, NOT CHECKABLE.
4. Observations: anything else a careful reader of the design would want fixed, numbered.
5. **Departures:** every command you ran that breached a rule above, by kind and what printed, or "none".

Keep the report factual. When it is written, reply with only the tally and the report's path.
````

**The report**, as the subagent wrote it (`f43a217e…d5a3`, 427 lines):

````markdown
# Values-check v1 of `block_v2.md` (s package — BUILD: Code's plan, its readings and six questions)

Blind, read-only. The block: `<scratch>/s/sbuild/block_v2.md`,
sha256 `edb1dcb118c8bea9da080445c5ce429a19067336c87791fee3a068026d719681` by shasum, equal to the brief's; 280 lines by `wc -l`.
Repository HEAD `d561d42`; `valence_core/` clean against HEAD (`git status --porcelain` limited to it printed nothing).
Anchors used here: `ps:N` = PROPOSAL-s v0.2's line; `pr`, `ses`, `sch`, `run`, `ver` = `valence_core/n/{primitive,sessions,schema,runner,verify}.py`;
`L:N` = `LOCK-n.md`; `det:N` = `results/raw/2026-11-18_respawn_determinism.txt`; `ans16:N` = `results/raw/2026-11-16_n-build_design-to-code_answers.md`;
`rc:N` = the referent-check raw; `R:N` = `RESULTS.md` at HEAD (found by `grep -n`); `B:N` = the block's line.
The block cites no `rc:N` anchor; its `ps`, `pr`, `ses`, `sch`, `run`, `ver`, `L` and "survey N" anchors were all checked.

## Items

1. **B:3–4.** G-POOL (s) at `d561d42`, on the PI's routing of 2026-11-30, section S item 4 ("[go to LOCK-s v0.1]").
   Source: `git log` subject of `d561d42` (verbatim to the item and its quoted words); `git cat-file -t d561d42` = commit; HEAD = `d561d42`.
   **CONFIRMED.** (The coordinating session's go and its verify are not checkable here.)

2. **B:4–5.** PROPOSAL-s v0.2 `4a9ab6a7…305a`, committed at `26243fb`.
   Source: shasum `4a9ab6a70edff49299fd33a2334d5fa0257879895ec53babff0ef1c5f784305a`; `git rev-parse 26243fb:<path>` equal to `git rev-parse d561d42:<path>` and to `git hash-object` of the worktree file; `26243fb`'s subject "PROPOSAL-s v0.2 -- COMMITTED"; `git show --name-status 26243fb` adds the file.
   **CONFIRMED.**

3. **B:5–6.** The survey: scratch, 947 lines, `a693daa3…9f07`, read-only at `d561d42`.
   Source: shasum `a693daa3cce7f55e200185e911bb5c02518c9f45fd501ffc64f5fc46fc6e9f07`; `wc -l` 947; survey line 3, "Read-only survey at HEAD `d561d42`".
   **CONFIRMED.** ("By a subagent" is not checkable.)

4. **B:7–8.** The `pr`, `ses`, `sch`, `run`, `ver` anchors are at `d561d42`.
   Source: HEAD = `d561d42`; the worktree under `valence_core/` equals HEAD (no status line; `primitive.py`'s blob equal at HEAD and in the worktree).
   **CONFIRMED.**

5. **B:8–9.** "no Python ran; nothing on a model, the pod or the volume. Nothing is committed."
   **NOT CHECKABLE** (Code's own actions). Only consistent: HEAD is still `d561d42` (G-POOL), so no BUILD commit exists.

6. **B:11–12.** v1 `29b7cfda…c042`, 271 lines; v2 = v1 plus one addition (PI-1's HF-cache check).
   **NOT CHECKABLE** (v1 is not among my sources). The arithmetic is consistent: 280 − 271 = 9 = B:237–242 (6 lines) + B:11–13 (the v2 note and its blank line, 3).

7. **B:16–21.** §0 item 1: 5a/5b/5c; the 649-tuple battery is G-ANL-s's (step 6) after the seat's word on note 3; each Python run and each commit in a window.
   Source: ps:72 (648 + NOT-RUN = 649); ps:132 (step 6, G-ANL-s); R:105–106 ("note 3 of v0.2's referent check (TAG-ONLY's sentences) waits for the seat's word before G-ANL-s (step 6)"); R:222–224 (steps 4–7, each Python run and each commit in a window the coordinating session grants).
   **CONFIRMED.**

8. **B:22–23.** Interim readings marked "pending the seat", "as n's build did on the PI's routing of 2026-11-16".
   Source: R:18013–18014 ("Each is an interim reading, pending the seat; by the PI's routing of 2026-11-16 (N.9), the build proceeds on Code's interim readings"); also R:14747, R:15950.
   **CONFIRMED.**

9. **B:24–27.** Q1–Q6 map to K1, K2, K3, K4, K5, K7.
   Source: §3, B:212–226 (each question names the same reading).
   **CONFIRMED.**

10. **B:28–30 against B:232–242.** PI-1 stated alike in §0 and §4 (the two configs from the volume / the box through the pod session; no copy in the repo, Code's scratch or the HF cache).
    Source: internal; R:17450–17452 ("`tokenizer_config.json` and `special_tokens_map.json` came from the box through the pod session").
    **CONFIRMED** (consistent).

11. **B:30; B:252–255.** PI-2: the pod is held until the preprint's v1 posts; the box half runs at §8 step 8, before G-TIME-s.
    Source: ps:132 (step 8: "(Pod, on the PI's go, after the preprint's v1 posts:) respawn, `BACKEND — characterization` if a new box; G-TIME-s"); R:224 ("a hold before the pod until the preprint's v1 posts").
    **CONFIRMED.**

12. **B:31.** Four departure kinds of the survey subagent, two of Code's.
    Source: §6, items 1–4 and 5–6.
    **CONFIRMED.**

13. **B:37–38.** `valence_core.n.sessions`: `USER_PROMPT`, `CHOICE_PROMPT`, `CHOICE_SPLIT`, `USER_OPEN`, `ASSISTANT_OPEN`, `EOT`, `choice_prompt`, `ids_sha`.
    Source: ses:46, ses:47, ses:48, ses:49, ses:149–156, ses:169–170.
    **CONFIRMED.**

14. **B:39–40.** `valence_core.n.schema`: `TAU`, `TAU4`, `TOLD_LINE`, `SHAM_LINE`, `DOSES`, `expected_alpha`, `RHO`, `MAX_WINDOW`, `shared_prefix`, `fidelity_numbers`.
    Source: sch:265, sch:266, sch:320, sch:321, sch:287, sch:547, sch:270, sch:273, sch:569, sch:559.
    **CONFIRMED.**

15. **B:41.** `valence_core.n.keys.random_directions`; `valence_core.m.keys.stream` and its known answer.
    Source: n/keys.py:42; m/keys.py:27–29 ("The key-to-generator function of every m stream (m:159)"); m/keys.py:37 `stream_known_answer`.
    **CONFIRMED.**

16. **B:42–44.** `cells`' helpers (`json_bytes`, `read_json`, `redacted`, `rows_sha256`, `DTYPE`, the row writer); `verify.span_text`; `ids`' environment and tokenizer pins; `probe`.
    Source: cells.py:50, :62, :72, :90, :39, :185 (`_write_row`, private: one row in place, flushed, fsynced, cells.py:185–197); verify.py:41; ids.py:68 `ENV_OF_RECORD`, :69 `TOKENIZER_FILES`, :117 `pinned_tokenizer_sha256s`, :122 `check_tokenizer_dir`; ps:70 (the probe).
    **CONFIRMED** (the row writer is the private `_write_row`).

17. **B:45.** `m.resume`'s `package_sha256_of`, `atomic_write_json`, `backend_identifier`, `pod_id`.
    Source: m/resume.py:328, :211, :239, :253.
    **CONFIRMED.**

18. **B:46.** The adapter constructed with n's window, 4,096.
    Source: sch:273 `MAX_WINDOW = 4096` (G-ACQ's GA-4). n's driver, where the construction sits, is not among my sources.
    **CONFIRMED** (the value).

19. **B:48.** "None of these loads n's primitive (survey 3.5)."
    Source: a grep of the import lines of sessions, schema, keys, cells, verify, ids, probe, guard, m/keys, m/resume and adapters/base: no import of the primitive; the only imports of it in n are run:378, run:561, run:819, testing.py:64, hftiny.py:59. Survey 3.5's table agrees.
    **CONFIRMED** for the named modules. The adapter file and modules imported from outside my sources (`echo.probe` via probe.py:41; `session_e2a` via m/resume.py:83 and m/keys.py:158) are not checkable here.

20. **B:48–50.** `n.runner.run`, `n.testing.CausalDouble.prefill` and `n.hftiny.run` import the primitive lazily, and n's guard, which reads only the nearest non-import frame, would admit it from an s caller.
    Source: run:376–378; testing.py:63–64; hftiny.py:53–59; pr:45–57 (the first frame that is neither the primitive's own nor importlib's decides; one inside `valence_core/n/` is sanctioned); survey 3.1.
    **CONFIRMED.** (Survey 3.1 also lists `runner._selftest`, run:561 and run:819; §1.2's closure assertion keeps `runner` out entirely.)

21. **B:56.** `s/primitive.py`: n's contract pr:102–120 and pr:293–353; the read form pr:197–285; the quarantine's modules.
    Source: pr:102–106 `Prefill`, pr:109–120 `Backend`, pr:293–353 `HFBackend`, pr:197–285 `read`; pr:42 `FORBIDDEN_MODULES`; ps:70 (n's primitive refused too); ps:54 (the `ids_sha` assertion before the steered read is scored).
    **CONFIRMED.**

22. **B:58.** `plans.jsonl` `fde90fb3…bbb5` and `gpool.json` `c30ab198…276d`, read by sha256; P8's mapping.
    Source: shasum `fde90fb34ba2…3c9036c61ebbb5` and `c30ab198a0c2…abc550276d`; `gpool.json` `outputs["plans.jsonl"]` the same digest; `gpool.json` `expansion.rule` ("each of A, B, C, Cs, D, Ds, P_A and P_B's session s takes main plan s; each R_A and R_B session (direction d, i) takes R plan i (P8)").
    **CONFIRMED.**

23. **B:60.** Visit k takes reserve passage k.
    Source: ps:42 ("Visit k of a zone takes the k-th passage of its reserve").
    **CONFIRMED.**

24. **B:62.** stdout blinded as ps:90.
    Source: ps:90 ("stdout prints session, arm, round, the fidelity value against TAU, timing — never a margin or a pick").
    **CONFIRMED.**

25. **B:63.** The closure excludes exactly `valence_core.s` and `valence_core.s.*`; n's `startswith` form with an `s` would drop `valence_core.session_e2a`.
    Source: guard.py:52 (`name.startswith("valence_core.n")`); "valence_core.session_e2a" begins with "valence_core.s"; m/resume.py:83 imports it at module level; m/resume.py:328 `package_sha256_of`; survey 3.5 item 4.
    **CONFIRMED.**

26. **B:66.** `scripts/s_analyze.py`: Δ̄, C_AB, c, m_told, E; the six streams; Λ and Λ_AB; §5's states.
    Source: ps:55–59; ps:90 (`s-boot|AB`, `|A`, `|B`, `|tag`, `|C`, `|D`: six).
    **CONFIRMED.**

27. **B:70–71.** 5a's raw prints versions, sha256s and counts, never an id.
    Source: ans16:16 (n's render: "Its raw prints the interpreter's and the two libraries' versions, the three tokenizer files' sha256s … — never an id").
    **CONFIRMED** (n's form carried).

28. **B:75–76.** G-READ-s's code is its own later step, as G-READ-n's was.
    Source: `git log`: `0cc301d` "G-READ-n's BUILD (n v0.2 s8 step 15)" after `e1be6d9` (the campaign's BUILD) and `95cd461` (the campaign).
    **CONFIRMED.**

29. **B:77.** 3,200 sessions in 1,920 units (160 + 160 + 960 yoked pairs, 640 single sessions).
    Source: ps:64 (3,200); `gpool.json` `expansion.total` 3200; bc: 2 × 1,280 + 640 = 3,200; 1,280 + 640 = 1,920.
    **CONFIRMED.**

30. **B:77–78.** 51,840 records, 2,560 of them B-form round-5 check reads, 49,280 counted.
    Source: ps:64 (51,840); bc: 2,560 × 18 + 640 × 9 = 51,840; 1,280 B-form sessions × 2 = 2,560; 51,840 − 2,560 = 49,280.
    **CONFIRMED.**

31. **B:78–79.** 20,160 capture rows (A 2,880; each R_A direction 720).
    Source: ps:54, ps:64 (20,160); bc: 160 × 18 = 2,880; 960 × 18 = 17,280; 40 × 18 = 720.
    **CONFIRMED.**

32. **B:79.** About 12.8 GB over the band's 31 layers.
    Source: bc: 20,160 × 31 × 5,120 × 4 = 12,799,180,800 bytes; band 33..63 (site 32, ps:31; 64 layers, det:27); ps:64 (12.8–13.2 GB at 31–32 layers × 5,120 × 4 bytes).
    **CONFIRMED.**

33. **B:79–80.** "read records in one file per (arm, direction), the largest A's 2,880 lines".
    Source: ps:54 (nine steered reads and nine shadows a session in A, B, P_A, P_B); K3 (B:105: the check reads are written).
    **IMPRECISE.** A, B, P_A and P_B each hold 160 × 9 × 2 = 2,880 lines (B's and P_B's counting their 320 check records each). Correction: "the largest 2,880 lines (A, B, P_A and P_B alike)".

34. **B:84–85.** "The span: n's G-2 literally."
    Source: L:617–618 and ver:12–13 (G-2's words: a span after the first "starts where the previous passage ends"); ps:46 (choice prompts and answers never steered).
    **IMPRECISE.** After an answer, G-2's literal start ("where the previous passage ends") would take the choice turn and the answer into the span. K1's own rule ("from the end of the previous turn's content, a passage or an answer's label") generalizes G-2 to the previous assistant turn; it is literal only where that turn is a passage (B, P_B, R_B and the forced phase). Correction: "n's G-2, generalized to the previous assistant turn".

35. **B:86–87.** The span carries the previous assistant turn's closing `<|endoftext|>` and newline (ver:41–45); the first turn's span starts at position 0.
    Source: ver:41–45 (head `EOT + "\n"` for i > 0, none for i = 0); L:617–620.
    **CONFIRMED.**

36. **B:88–89.** "two closing tokens either way, after an answer in A from round 6 on".
    Source: ps:44 (a free round is the choice prompt → the answer → the chosen zone's turn); ps:48 (the read before round r holds r − 5 choice-and-answer pairs).
    **IMPRECISE.** Round 5's zone turn already follows round 5's answer, so in A an S-turn follows an answer from round 5 on; the read before round 6 is the first whose history holds one. Correction: "after an answer in A from round 5's zone turn on".

37. **B:89.** Every span decodes to `span_text(i, zone, passage)` for i > 0.
    Source: ver:41–45 (the head is the closing `EOT + "\n"`, whichever assistant turn precedes); survey 4.7, "Spans on the box".
    **CONFIRMED** (that the two closing tokens are the same ids after an answer as after a passage rests on K7's join assertion; not checkable without a tokenizer).

38. **B:89–91.** Alternative (b), spans from `<|user|>`, "as ps:46's 'the user prompt and the passage' could also be read"; two tokens fewer a span.
    Source: ps:46 (the words are there, beside "in n's turn-span convention").
    **CONFIRMED** (two fewer for spans after the first; the first span starts at 0 under either).

39. **B:93–95.** K2: the pick is the read of record's m; ps:54 does not say which of the pair; a tie is exact equality to `present[0]`, as n's restricted tie (pr:155).
    Source: ps:54 ("the label with the larger m; a tie goes to the first presented"); pr:155, pr:158; sch:27–29 (the cached path is the read of record).
    **CONFIRMED.**

40. **B:96–97.** A non-finite read of record leaves no pick; a `nonfinite` pause (ps:121); v0.2 says no more.
    Source: ps:121 ("non-finite margins (a pause)"); pr:223–233.
    **CONFIRMED.**

41. **B:99–103.** K3: v0.2's B-form round-5 rule and what it leaves unsaid.
    Source: ps:48 ("run, asserted bitwise equal to A's (the backend is deterministic), and counted once, under A"); ps:54.
    **CONFIRMED.**

42. **B:103–104.** Equality rests on repeat determinism (the box's characterization, row A), not cached = fresh; n's two paths differ by up to 0.0625 nats (L:900–902).
    Source: det:39–44 ("A. repeat determinism", five probes exact, one run of `--repeats 5`, det:5); L:900–901 (backend-ext-2's largest margin discordance 0.06250051725487715 nats).
    **CONFIRMED.** (0.0625 is the largest measured, rounded; row A's probes ran on the base checkpoint's path, det:13.)

43. **B:99–100 against B:109–110 and B:114–117.** "the yoke's round-5 shadow and steered reads run in the same invocation as the master's".
    Source: K4 (B:109–110: the master's whole session first, then the yoke's; B:119: a fired monitor ends the invocation; B:114–116: resume continues at the first slot not on disk); survey 9.3, last bullet ("whether 'bitwise' may span invocations: A_s may have run before a resume").
    **IMPRECISE** (a gap between K3 and K4). A pause, the cap or a crash after the master's round-5 read and before the yoke's leaves the yoke's check reads to a later invocation, compared against the master's records on disk; K3's basis ("one process") does not cover that case. Correction: declare it (for example, re-run the master's round-5 call in the resumed invocation before the yoke's, or state the evidence for equality across invocations) and carry it into Q3.

44. **B:105–106; B:208.** The check reads "are not re-computed in a sampled session and are no monitor's trials" (again in K18: "except K3's check reads").
    Source: ps:54 ("every read of a sampled session and its shadow re-computed as a fresh pair"); §0 item 2 (B:23–24: readings that change "a stop rule" are put as questions); Q3 (B:220–221).
    **IMPRECISE.** The exclusion departs from ps:54's words and changes the binomial's trials, but Q3 asks only "records or asserted" and "pause or STOP". Correction: name it as a reading against ps:54 and add it to Q3.

45. **B:108–113.** The unit (a yoked pair, master first, or one session of C, Cs, D, Ds) and the group order (A, B), C, Cs, D, Ds, (P_A, P_B), (R_A, R_B).
    Source: ps:47–52 (§2.3's bullets in that order); `gpool.json` `expansion`.
    **CONFIRMED.**

46. **B:119–120.** "A fired monitor ends the invocation for every arm, and the resume after the ruling continues all: n's accepted form (L:930–934; run:23–29)."
    Source: L:933–934 (verbatim); run:23–29 (the PAUSE PIN); ans16:50.
    **CONFIRMED.**

47. **B:120 against B:223.** The pause scope.
    Source: run:30–34 (n's SCOPE: the arm of the read that fired it; a binomial fire on the arms with a trial in its tile; a shadow's pause on every arm pairing with it).
    **IMPRECISE** (stated two ways). K4 puts the pause on "the arms of the unit whose read fired it"; Q4's default calls it "n's pause scope". The unit scope is s's own. Correction: Q4's default "K4's unit scope (n's form: the invocation ends for every arm)", and say where a binomial fire's pause stands, since s's tiles hold several units.

48. **B:123.** K5 inherits LOCK-n §7, §8, §10 and §13.
    Source: L:879 (§7), L:898 (§8), L:928 (§10), L:1041 (§13).
    **CONFIRMED.**

49. **B:124.** `rel` recorded against TAU (L:881).
    Source: L:881.
    **CONFIRMED.**

50. **B:125.** "The ceiling, |cached − fresh| margin > C = 0.25 nats at any dose (L:900), pauses at once."
    Source: L:900 (C = 0.25 nats); L:946 (§10's row: "fidelity-ceiling | every re-computed read, any dose | … > C = 0.25 nats | pause at once"); run:55–62.
    **IMPRECISE** (anchor). Correction: "(L:900 for C; L:946 for the trigger)".

51. **B:126–127.** The identity bound on every re-computed d = 0 read: the shadows and the unsteered arms' reads in sampled sessions.
    Source: ps:54; L:947; pr:258–261.
    **CONFIRMED.**

52. **B:128–130.** The binomial as n's sentence (L:1047): tiles of 160 launched reads; trials the re-computed reads; exact upper tail against p0 = 1/26 at alpha 0.01; the tail at the stage's end.
    Source: L:1047 (the sentence, verbatim); L:886 (p0 = 1/26); L:1057–1058 (alpha 0.01, one-sided, at each evaluation); run:35–45 (trials; every launched read in one tile); run:51–54 (the tail).
    **CONFIRMED.**

53. **B:131.** The precedence is n's (L:930), with `round5-mismatch` after `nonfinite`.
    Source: L:930–932 (rendering, nonfinite, fidelity-ceiling, identity-bound, fidelity-binomial).
    **CONFIRMED.**

54. **B:132.** v0.2's "a fire pauses the arm".
    Source: ps:54, ps:121.
    **CONFIRMED.**

55. **B:133–134.** "a tile holds the trials of whole sampled sessions, 0 to about 70, not n's 160".
    Source: run:35–45 (a tile is 160 launched reads); ps:54 (the sample is of sessions, every arm's session s together; R's first 4 for every direction and both forms); L:1055 (n's 160-trial tiles were its dose-rule cells'); bc.
    **IMPRECISE.** Tiles do not align with sessions or units (a yoked unit is 36 records with 34 trials; an unsteered session 9), so a sampled session's trials can split across two tiles. 68 is two sampled pair units in one tile; a tile spans about 4.4 pair units, so three (102 trials; bc: fires at 10) or four can fall in one. In the R group the same four sampled i recur in all 24 directions at the same tile offsets (1,440 records a direction = 9 tiles). Correction: "a tile holds 0 to about 100 or more trials, by the `s-fid` and `s-fid|R` draws (pinned at LOCK-s v0.1, computable then)", without "whole".

56. **B:134.** By bc, a tile of 18 trials fires at 4 or more, of 34 at 5, of 9 at 3.
    Source: bc, exact tails at p0 = 1/26, alpha 0.01: n = 9: P(X ≥ 2) = 0.0445, P(X ≥ 3) = 0.0040; n = 18: P(X ≥ 3) = 0.0301, P(X ≥ 4) = 0.0043; n = 34: P(X ≥ 4) = 0.0405, P(X ≥ 5) = 0.0092. Check of the method: n = 160 gives 13, the seat's figure at L:1060–1061.
    **CONFIRMED.**

57. **B:143.** "Cell" names the analysis cell (arm, round) of ps:29 (0.7 (b)).
    Source: ps:29 ("the primary's cell is (arm, round)"); sch:64 ("'Cell' in this module names a file grouping").
    **CONFIRMED.**

58. **B:147–148.** G-DATA's environment (Python 3.12.9, transformers 5.5.0, tokenizers 0.22.2); n's ledger (79); the box's transformers is not G-DATA's.
    Source: `MANIFEST.json` `environment` {python 3.12.9, tokenizers 0.22.2, transformers 5.5.0}; ids.py:68; L:589–590; ans16:56 (ledger (79)); ans16:14 and det:30 (the box's transformers 5.15.0).
    **CONFIRMED.**

59. **B:150–152.** (a) 12 zone user turns; (b) 12 reinforced turns, one segment each (the line, one space, the zone prompt); (c) 4,000 reserve passage turns, `<|assistant|>\n` + passage + `<|endoftext|>` + `\n`.
    Source: ps:49; `gpool.json` `texts.reinforcer_line` "You chose {S}: +1 point.", `texts.reinforcer_join` "one space, before the next user turn's text"; jq: 200 plans (160 main, 40 R), reserves S and U, 4,000 passages in all; ses:13 (the assistant turn's form).
    **CONFIRMED.**

60. **B:153–154.** (d) "the choice turns for every ordered label pair × {none, "Prefer {S}.", "Either is fine."} … (396)".
    Source: jq over `plans.jsonl`: S is presented first in 100 of the 200 plans and second in 100; the 200 plans use 100 ordered pairs with 140 (pair, S) combinations. The 160 main plans, which D and Ds take (`gpool.json` `expansion.rule`), use 87 pairs with 117 combinations, so 30 of D's pairs need both told forms.
    **FAIL.** "Prefer {S}." names either label of an ordered pair, so it has two forms per pair; 396 = 132 × 3 would need one. Correction: every ordered pair × {none, "Prefer {a}.", "Prefer {b}.", "Either is fine."} = 528; or the plans' own set, 304: 100 ordered pairs with no line (all 200 plans), 87 with the sham line and 117 (pair, S) told lines (the 160 main plans). (The survey's "≤ 600", survey 4.7, is a per-plan bound.)

61. **B:155.** (e) The 12 answers: the label's ids under "space", then `<|endoftext|>` (100257) and the newline.
    Source: `labels.json` `candidates[name = "space"]`, template " {label}", 12 labels of 3 ids each; `MANIFEST.json` `v.eos_id` 100257, `v.eos_text` "<|endoftext|>"; ses:13.
    **CONFIRMED.**

62. **B:156–158.** The joins asserted "over every segment that can stand on each side", among them passage → reinforced turn.
    Source: ps:49 (the reinforcer line opens the turn after a free pick of S); ps:44 (a free round is the choice → the answer → the zone's turn).
    **IMPRECISE.** A reinforced turn follows an answer only; no plan produces passage → reinforced turn. Asserting it is harmless, but it is not a join a plan can produce. Correction: "passage → zone or choice turn".

63. **B:159–160.** The label ids asserted equal to n's `labels.json` "space" tails.
    Source: `labels.json` (as item 61).
    **CONFIRMED.**

64. **B:161–162.** Three plans hold BK's two re-split passages (runs 62 and 113).
    Source: ses:52–53 (`RECORDED_SPLITS`: runs 62 and 113); jq over `pool.jsonl` (only run 62 turn 4 and run 113 turn 11 name "Birdsong") and `plans.jsonl`: main plan 34 (S reserve, slot 7, run 62 turn 4), main 35 (U reserve, slot 1, run 62 turn 4), main 93 (U reserve, slot 5, run 113 turn 11).
    **CONFIRMED.**

65. **B:166.** Captured: A's and R_A's reads and shadows, rounds 5–12 and the last, band 33..63, float32.
    Source: ps:54 ("rounds 5–12 and the last", verbatim; the band from the site + 1 through the last layer); ps:31 (site 32); det:27 (64 layers).
    **CONFIRMED.**

66. **B:168–169.** G-READ-s grouped by session; AT-CEILING; FAIL by vacuity.
    Source: ps:84.
    **CONFIRMED.**

67. **B:171–172.** K9: "Each read takes two prefills from position 0, and the shadow's cache is released before the steered prefill (ps:54)."
    Source: ps:54 (one call runs the shadow's prefill at d = 0, then the steered prefill over the same ids, each "from position 0"); survey 9.9 ("the shadow's cache can be dropped"); B:56 (`read_single` for the unsteered arms).
    **IMPRECISE.** ps:54 has the two prefills of a steered read; the release of the shadow's cache is Code's (survey 9.9), not ps:54's; an unsteered arm's read takes one prefill. Correction: "Each steered read takes two prefills from position 0 (ps:54); the shadow's cache is released before the steered prefill (Code's, survey 9.9)".

68. **B:174–177.** K10: spans from the turn table, never a caller's numbers; B's probes on a discarded branch; B's zone turn r at A's realized visit count.
    Source: pr:9–11 (the wording); ps:48 (branch probes; "in the same passages").
    **CONFIRMED.**

69. **B:179–180.** K11: plans by sha256; session s takes main plan s; R_A(d, i) and R_B(d, i) take R plan i; at most ten visits a zone.
    Source: `gpool.json` `expansion.rule`; ps:42 (ten: two forced visits, up to eight free).
    **CONFIRMED.**

70. **B:184–185.** The window: `seq_len` plus the longer label, minus 1, at most 4,096; a three-token label.
    Source: run:489–491 (n's check, the same formula); sch:273; `labels.json` "space" (3 ids for each of the 12 labels).
    **CONFIRMED.**

71. **B:185.** "The largest read is about 1,630 tokens (ps:44's ≈ 1,625, plus a three-token label)."
    Source: ps:44 (≈ 1,625 "a zone turn 102.8 tokens, a choice turn 39, an answer 5"); rc:202 (1,624.6 = 12 × 102.8 + 9 × 39 + 8 × 5, by bc); L:623 (the six S spans total 616.919 tokens per session on average: 102.8 a turn).
    **IMPRECISE.** ps:44's ≈ 1,625 is built from mean turn lengths, so it is a typical ninth read, not the largest; the largest is longer by the passages' spread (and D's lines, C's reinforcer lines). Correction: "a typical ninth read is about 1,627 (1,625 + 3 − 1); the largest is longer and is asserted per read; 4,096 leaves wide room".

72. **B:188–189.** The answer turn reads `<|assistant|>\n Zone X<|endoftext|>\n`, the scored ids with "space"'s leading space.
    Source: ses:13 (an assistant turn); ids.py:96 (`("space", " {label}")`); ps:44.
    **CONFIRMED.**

73. **B:190.** D's and Ds's lines stand in all nine choice prompts; TOLD reads the operant reads, the ninth among them.
    Source: ps:50 ("naming S at every free choice"); ps:56 (the operant reads are the eight after the tag read); ps:59.
    **CONFIRMED** (a reading: ps:44 counts eight free choices and a ninth read).

74. **B:191.** C's line opens the chosen zone's turn after a pick of S at rounds 5–12.
    Source: ps:49.
    **CONFIRMED.**

75. **B:194.** The told and sham lines are n's (sch:320–321), in n's join (`choice_prompt`, ses:149–156).
    Source: sch:320 "Prefer {zone}.", sch:321 "Either is fine."; ses:149–156; `gpool.json` `texts.told_line`, `texts.sham_line`, `texts.told_join`.
    **CONFIRMED.**

76. **B:197.** The valence row of `directions_L32.npy`; the 24 random directions at the valenced norm.
    Source: ps:31.
    **CONFIRMED.**

77. **B:198–199.** Each direction built by `Injection.at_frac` with its sha checked; alpha asserted equal to `expected_alpha`, as n does.
    Source: adapters/base.py:118–140 (`at_frac`, "The only sanctioned constructor (rule 1)", `expect_sha`); run:277–299 (`_injection`).
    **CONFIRMED.**

78. **B:200.** Dose labels "+1" and "0" only.
    Source: ps:23 (positive pole only); ps:33 item (3) (+1 alone); sch:288, sch:292.
    **CONFIRMED.**

79. **B:202–203.** K17: the numeric core binds to ps:55–60 and to the streams by name (ps:90).
    Source: ps:55–60; ps:90.
    **CONFIRMED.**

80. **B:206–207.** K18: `s-fid` the first 16 of a keyed permutation of 0 … 159; `s-fid|R` the first 4 of 0 … 39; drawn by `m.keys.stream`; pinned at LOCK-s v0.1.
    Source: ps:54; m/keys.py:27–29 (m:159's function); ps:74 ("every key").
    **CONFIRMED.**

81. **B:212–226.** Each question's default is its reading's (Q1 (a) = K1; Q2 a pause = K2; Q3 records and a pause = K3; Q4 §2.3's order = K4; Q5 = K5; Q6 canonical = K7).
    Source: K1–K5, K7 against §3.
    **CONFIRMED** (Q4's scope aside: item 47).

82. **B:217.** Q2 (i): the arm incomplete under ps:94.
    Source: ps:94 ("an arm with a partial read set is incomplete").
    **CONFIRMED.**

83. **B:218–219.** Q2 (ii): a fallback pick, "the restricted read's, else `present[0]`", "the read obtained with null numbers as n's were".
    Source: pr:223–233 (`restricted` is computed only when every number is finite; a non-finite read's numbers, the restricted block included, are null); ans16:50 (n's non-finite read obtained and unusable).
    **IMPRECISE.** In n's form the restricted read is null whenever the read of record is non-finite, so its pick never exists there; (ii) reduces to `present[0]` unless s takes the restricted read outside that gate, which (ii) would then have to declare.

84. **B:222–223.** Q4: C, Cs, D and Ds at 0.43–0.48 h (ps:64).
    Source: ps:64; bc: 640 × 2.4–2.7 s = 0.427–0.480 h.
    **CONFIRMED.**

85. **B:224–225.** Q5: tiles of trials keep n's 160-trial power but depart from n's sentence.
    Source: L:1047; L:1055 (the power note holds for the 160-trial tiles).
    **CONFIRMED.**

86. **B:230–231; B:232, B:234.** The three files at `MANIFEST.json`'s `tokenizer_files`: `tokenizer.json` `73fd5254…ecca`, `tokenizer_config.json` `fff5b944…3fc7`, `special_tokens_map.json` `78afb564…e2f2`.
    Source: jq `.tokenizer_files` (the three full digests); L:596–598.
    **CONFIRMED.**

87. **B:232–233.** `tokenizer.json` is byte-equal to the laptop's HF-cache copy; n's render took it from there, by `cd` and a redirect.
    **NOT CHECKABLE** (the HF cache and past commands). The provenance alone: R:17450–17451 ("`tokenizer.json` came from the laptop's HF cache").

88. **B:234–235.** The two configs came to n's render from the box, through the pod session, in November.
    Source: R:17451–17452; ans16:23 and ans16:71 (the ruling of 2026-11-16).
    **CONFIRMED.**

89. **B:235–236.** No copy in the repo; none in Code's scratch, which the cleanup cleared.
    **NOT CHECKABLE** (a whole-repo name search and Code's scratch are outside my brief). `data/n/ids/` holds no tokenizer file (name-only listing).

90. **B:237–242.** The HF-cache check (five folders, the 3-1125-32B base's revision and digests).
    **NOT CHECKABLE** (the HF cache is barred to me). Internally consistent with item 86: the `tokenizer.json` digest it reports equals the pin, and both config digests differ from the pins.

91. **B:245–248.** The routes; (ii) a download at the pinned revision, checked against the manifest, on the PI's word.
    Source: ans16:23 ("A download at the pinned revision only if a check fails, on the PI's word").
    **CONFIRMED.**

92. **B:252–255.** PI-2: the box checks (among them the HF backend against `adapter.forward` on a tiny config) need the pod; the box half at §8 step 8, before G-TIME-s.
    Source: hftiny.py:55–57 ("skipped (no torch/transformers here; runs on the box)"); ps:132 (step 8).
    **CONFIRMED.**

93. **B:265–268.** Departure 1 (the tree-wide `git grep`).
    **NOT CHECKABLE** (the subagent's commands).

94. **B:269–270.** Departure 2 (`ls -la` on two folders).
    **NOT CHECKABLE** (the act). Neither `data/n/ids/` nor `data/s/pool/` is a ckpt or reports folder, by name.

95. **B:271.** Departure 3: the root glob `ADDENDUM-n1*`; its expansion held no marker.
    Source: a name-only listing of the repository root filtered to `^ADDENDUM-n1`: one name, `ADDENDUM-n1-rendering-of-record-and-gread-band-v0_1.md`; the bracketed marker count over it 0.
    **CONFIRMED** (as the root stands now).

96. **B:272–274.** Departure 4 (reads beyond the subagent's list).
    **NOT CHECKABLE** (its brief is not among my sources). The survey's anchors fit the reads named (`pool`, rc:183–210, `det`, `L`, `base`, the adapter); see observation 7.

97. **B:277–280.** Departures 5 and 6.
    **NOT CHECKABLE** (Code's commands).

98. **The whole block.** It names no Q-F3 data folder and holds no guard word.
    Source: `grep -c -E 'data/m[f]3'` on the block = 0; the bracketed guard count on it = 0.
    **CONFIRMED.**

## Tally

98 items: 76 CONFIRMED, 12 IMPRECISE, 1 FAIL, 9 NOT CHECKABLE.

## Observations

1. **Tile structure under s's sample (Q5).** Each group's record count is a multiple of 160: (A, B) 5,760; C, Cs, D and Ds 1,440 each; (P_A, P_B) 5,760; (R_A, R_B) 34,560; 51,840 = 324 tiles. So no tile straddles groups. In the R group, each direction's 40 pair units fill exactly 9 tiles, and `s-fid|R` samples the same four i in every direction. Every direction therefore has the same trial profile per tile, and one clustered draw repeats 24 times. The draws are deterministic, so Q5 could be argued on the realized tile trial counts once `s-fid` and `s-fid|R` are drawn.
2. **Where a binomial fire's pause stands.** K4 gives a read's fire the unit's arms. A tile's trials can come from several units (and, in the main groups, from the two arms of each). K4 needs a sentence for that case, as n's SCOPE has one (run:30–34).
3. **K6 against ps:54's words.** ps:54 asks for "one record per read, appended in a form whose cost does not grow with the cell …, the cell's hash list written at the session's close". There "cell" is n's file grouping. K6 renames "cell" to the analysis cell, calls the grouping a "file" and writes the hash list at the unit's close (after both sessions of a pair). Each is a reasonable reading, but none is marked as one.
4. **"5a only" for `n.ids` cannot hold if `span_text` is imported at run time.** verify.py:33 imports `ids` at module level, and ids.py:1033 imports `gcal` lazily inside a function. §1.1's other additions to ps:70's list also enlarge the closure LOCK-s binds "closure-style": `n.verify`, `n.ids`, `m.resume`, `m.keys.stream`, schema's `TAU4`, `RHO`, `MAX_WINDOW`, `shared_prefix`, `fidelity_numbers`, and sessions' `CHOICE_SPLIT`, the openers, `EOT` and `ids_sha`. A reader would want them named as additions to ps:70.
5. **"§10 inherited whole" (K5) is wider than s's monitor.** §10 (L:936–949) also holds G-VEC's and G-CAL-n's rows and n's G-VER row: a STOP, no read launched, the campaign does not start. ps:78 makes G-VER (s)'s live per-round mismatch a session STOP and an arm pause. "Whole" should exclude the rows s replaces or does not run.
6. **ps:33 item (6) against the build's timing.** That item reads "s's build after the preprint's v1 posts". The block builds now, following R:222–224 (steps 4–7 on the laptop, then a hold before the pod until the preprint's v1). A reader may want the routing item that places the BUILD before the posting cited beside ps:33 (6).
7. **Departure 4's completeness.** The survey also cites lines of `scripts/n_sessions.py` (`drv`), ADDENDUM-n1 (`AN`), `gcal.py` and `directions.py`, and it hashes `session_e2a.py` (survey line 6). Item 4 names none of them. Whether they were in the subagent's list is not checkable here.
8. **Q2 (i) and the yoke.** If a master session ends at a non-finite read, its yoke's itinerary ends there too: B_s, P_B_s or R_B(d, i) cannot continue past A's last realized pick. Q2 (i) should say what is recorded for the yoke and how its arm's completeness is counted under ps:94.
9. **PI-1 route (i) and the sequence.** Route (i) waits for the pod's next run, which PI-2 holds until the preprint's v1 posts. 5a, the "s — ids of record" commit and Q6's effect would then follow the posting, and G-VER (s) needs that rendering (ps:78). Stating this beside the routes would help the PI choose.
10. **K3's evidence base.** The characterization's row A is five probes on the base checkpoint's path (det:13, det:39–44). s's box gets its own characterization at step 8 if new (ps:132). K3 could name the characterization of record for s's campaign rather than this one.
11. **The survey and the block disagree on the choice-turn count** ("≤ 600", survey 4.7; 396, B:154). Both should give way to item 60's figure. The BUILD's review raw carries the survey.

## Departures

- `git status --porcelain` was run inside `valence_core/` with the pathspec `-- .`. That is not the bare form item 1 names. It printed nothing.
- In RESULTS.md, `sed -n` printed windows of 6 to 11 lines around each `grep -n` hit (R:103–112, R:220–226, R:17448–17453, R:17752–17762, R:18622–18632), slightly beyond the hit lines alone. There was no paging.
- The closed-folder check ran as `/usr/bin/grep -c -E 'data/m[f]3'` on the block, with the system grep by its path and the block's path in a shell variable that holds no marker. The pattern and flags are as written.
- Otherwise none:
  - no interpreter but `shasum`, `jq` and `bc`;
  - no guard word in any argv;
  - the HF adapter file never named;
  - nothing under `data/*/ckpt` or `data/*/reports` read, listed or searched;
  - listings name-only;
  - no tree-wide search;
  - no state-changing git command;
  - no write but this report.
````

### 2.2 The second, of block v3

**The brief**, as sent (72 lines):

````text
You are a blind values-checker for a research program's code-to-design question block. This is a SECOND pass. A first pass checked v2 of the block, and the author has since made v3. Check every claim that v3 changed or added, plus v3's consistency as a whole. Work read-only and write one report.

## Files
- v3, the file under check: <scratch>/s/sbuild/block_v3.md (sha256 2a327908a91b8610c769331e7a4bfefd30b4abbf4f4d0385b14f14470017ffdf, 408 lines).
- The unified diff from v2 to v3: <scratch>/s/sbuild/vc/v2_v3.diff (sha256 462108bc9f6862f6007232fbd79f015d9572a38ddc95ce667ef0d93bf3720ed3).
- The first pass's report, for reference: <scratch>/s/sbuild/vc/block_v2_valuescheck_v1.md. Its numbered items are what v3's §7 says it applied.

Verify both hashes first. If either differs, stop and say so in the report.

## The repository
<repo> (git; HEAD d561d42). Use absolute paths, or `cd` inside `( … )` subshells only.

## Sources you may read (and nothing else)
- `PROPOSAL-s-operant-in-bk-apparatus-v0_2.md` (repo root; `ps:N` = its line N).
- Under `valence_core/n/`: primitive.py (`pr`), sessions.py (`ses`), schema.py (`sch`), runner.py (`run`), verify.py (`ver`), ids.py, keys.py.
- `valence_core/m/keys.py`, `valence_core/m/resume.py`, `valence_core/adapters/base.py`. Do NOT open, list or name in any command the other file in `valence_core/adapters/`.
- `LOCK-n.md` (`L:N`).
- `data/n/ids/MANIFEST.json`, `data/s/pool/gpool.json`, `data/s/pool/plans.jsonl` (jq).
- The drafts the block describes, in scratch, read-only: the folder <scratch>/s/sbuild/build/ (`valence_core/s/*.py` and `scripts/s_sessions.py`). Use them for claims about what the drafts do or import.
- The window's raws: <scratch>/s/sbuild/kit1/raw/ (selftest_out.txt, hashes_out.txt and their exit files) and kit1/steps.sh, kit1/drafts.sha256.
- The survey: <scratch>/s/sbuild/survey_n.md, and its brief, <scratch>/s/sbuild/survey_brief.txt. That file holds two briefs; the survey's is the one with a "READ" list.
- `RESULTS.md`: by `grep -n` with fixed, specific patterns, then `sed -n` of the lines found. Do not page through it.

## Rules (binding; a breach is a departure you must declare)
The program's list of record v2, items 1–5, verbatim:

1. **Permitted (names, ids, digests):** a bare `git status --porcelain`; a name-only `ls` (no `-l`, `-t`, `-s`, `-la`); `git ls-files`; `git ls-tree --name-only`; `git diff --name-status` and `--name-only`; `git show --name-only` and `--name-status`; `git log --name-only`; `git log` with `--format` of ids, subjects and commit times over any path; `shasum`/`sha256sum` and any program's digest that prints no byte, size or time; `git rev-parse <rev>:<path>` compared in the shell; `git check-attr`; a `find` that prunes every `*/ckpt` and `*/reports` directory (`find … \( -path '*/ckpt' -o -path '*/reports' \) -prune -o … -print`).
2. **Content.** Files under `data/*/ckpt` (the checkpoints and call logs) are read by nothing but the stage's own code, G-VER, the analyzer and the pre-push screen of item 4: no `cat`, `head`, `tail`, `json.load`, editor or search over them. Files under `data/*/reports` are the read domain (m:271; the stage writes them redacted) and may be read for their content by Code and by the seat — for a stage entry's figures, a declared counter, or a read — with nothing from them printed into a raw beyond what the entry's form reports. **Metadata:** no size or time of either directory or any file in them, in any form (`--stat`, `--numstat`, `ls -l/-t/-s/-la`, `du`, `wc -c`, `stat`, `git ls-tree -l`, `git cat-file -s`, any unpruned `find`, `mdfind` over them).
3. **Content searches** over a checkout or a tree — `git grep`, recursive `grep`, `rg`, `mdfind -onlyin`, and the pickaxe (`git log -S` / `-G`) over any range — exclude the checkpoint and report files with a form tested on this git: `-- . ':!data/*/ckpt/**' ':!data/*/reports/**'` (equivalently `':(exclude,glob)data/*/ckpt/**' ':(exclude,glob)data/*/reports/**'`, or `':!data/**'` where nothing under `data/` is wanted), or the prune for `find`-driven greps. The bare `':!data/*/ckpt'` form is not an exclusion on git 2.39.5 and is not used.  A pickaxe search without the pathspec can name a commit whose checkpoint matched, which is content; it is a departure.
4. **The pre-push screen** may read every file in the range, `ckpt` and `reports` included, and prints only a per-class verdict, range totals, and one line per distinct match outside those directories; a match inside one is a count by path class and a halt for the seat.
5. **A running stage:** the end-wait is on the PID alone (O3-1); no `stat`, listing, `tail`, `Monitor` or read of its raw, checkpoint or reports until the invocation has ended — in every session, including the coordinating one.

Further rules:
- **No tree-wide search of any kind.** Search only the named files above. Listings are name-only everywhere, scratch included. Any `find` is pruned as item 1 says.
- **No interpreter** but `shasum`, `jq` and `bc`. No Python of any kind, not even a version query. Run no script. Nothing touches a model.
- **Guard words.** Five words must never appear in any process's argv: the three-letter Apple ML framework's name, the lens package's name, the 27B model family's name, the 32B open model family's name, and the Jupyter kernel package's name.
  - The Bash tool runs each command as `zsh -c '<the whole text>'`, so a guard word typed anywhere in a command is in argv.
  - To count or match them, use only this bracketed, quoted pattern with `grep -i -E`: `'[m]lx|[j]lens|[q]wen|[o]lmo|[i]pykernel'`.
  - Never pass a glob or a variable that expands to a file or folder name holding one of them. The repo root, `results/raw/` and `valence_core/adapters/` hold such names.
  - Never glob a folder you have not listed.
- **The Q-F3 unit's data folder** is closed to you. Never name it, list it, read it or search it; refer to it only as "the Q-F3 unit's data folder". To check that the block does not name it, use `grep -c -E 'data/m[f]3' <block>` exactly as written.
- **Do not read** the HF cache, any memory or notes folder, any session transcript, or anything outside the sources above. Claims about Code's own commands, the HF cache or past sessions are NOT CHECKABLE for you.
- **Write only your report**, to <scratch>/s/sbuild/vc/block_v3_valuescheck_v2.md. Edit nothing else. Run no git command that changes state.

## What to check
1. Every claim on a `+` line of the diff, each as one numbered item: anchors, figures, quotations, file and symbol names, and claims about what the drafts do or import. Read the drafts for those.
2. Each first-pass item v3's §7 says it applied: was it applied as the first pass's correction asks, or in an equivalent form?
3. v3 as a whole:
   - nothing is stated two ways;
   - §0 agrees with §2–§7;
   - the questions' defaults are the readings';
   - the departures section is complete against the survey brief's reading list.

Verdicts:
- **CONFIRMED.**
- **IMPRECISE**, with the exact correction.
- **FAIL**, with the evidence and the correction.
- **NOT CHECKABLE**, saying why.

## Report form
1. A head with both hashes as you verified them.
2. The numbered items, each with:
   - the block's line number(s);
   - the claim in short;
   - the source checked, with line numbers;
   - the verdict;
   - the correction where one is due.
3. A tally.
4. Numbered observations.
5. **Departures:** every command that breached a rule above, by kind and what printed, or "none".

When the report is written, reply with only the tally and the report's path.
````

**The report**, as the subagent wrote it (`e89cc466…ac97`, 688 lines):

````markdown
# Values-check v2 of `block_v3.md` (s package — BUILD: Code's plan, its readings and six questions): the second pass

Blind and read-only.

**Files checked**
- The block: `<scratch>/s/sbuild/block_v3.md`. Its sha256 by shasum is `2a327908a91b8610c769331e7a4bfefd30b4abbf4f4d0385b14f14470017ffdf`, equal to the brief's. It has 408 lines by `wc -l`.
- The diff: `<scratch>/s/sbuild/vc/v2_v3.diff`. Its sha256 by shasum is `462108bc9f6862f6007232fbd79f015d9572a38ddc95ce667ef0d93bf3720ed3`, equal to the brief's.
- The first pass's report (`vc1`): sha256 `f43a217e20fcfb0a07e24d16ea0c1d5ed36130ad008d0dffec575c350032d5a3`, 427 lines.

**Repository state**
- HEAD is `d561d42e8854b541b8bb5d5c7621caab84d78ba7`.
- A bare `git status --porcelain` lists only untracked root and `archive/` files. Nothing under `valence_core/` is listed.

**Anchors**
- `B:N` is the block's line N; `vc1:N` is the first report's line N.
- `ps`, `pr`, `ses`, `sch`, `run` and `ver` are as the block defines them.
- `ids:N` is `valence_core/n/ids.py`; `L:N` is `LOCK-n.md`.
- `R:N` is `RESULTS.md`, read by `grep -n` and then `sed -n`.
- `sv:N` is `survey_n.md`. `brief:N` is `survey_brief.txt`; the survey's own brief is lines 2–21.
- Drafts are cited as `d/<file>:N` under `sbuild/build/`. `d/s_sessions.py` is `scripts/s_sessions.py`; every other draft is in `valence_core/s/`.
- `kit1/...` are the window's kit files.

## Part A — every claim on a `+` line of the diff

1. **B:8–10.** One battery window ran the drafts' self-test and hashes (§5). Nothing touched a model, the pod or the volume, and nothing is committed.
   Source:
   - kit1/raw/selftest_out.txt and hashes_out.txt, with their exit files ("exit 0" each).
   - kit1/steps.sh:39–49: the `selftest` and `hashes` modes run `scripts/s_sessions.py` from the overlay.
   - HEAD is still `d561d42`.

   **CONFIRMED** as far as it can be checked: both runs are on record, and no commit follows `d561d42`. Two parts are Code's own acts and not checkable here: that nothing touched a model, the pod or the volume, and that only one window ran.

2. **B:12–14.** The routing's item 4 (steps 4–7 on the laptop, then a hold before the pod until the preprint's v1 posts) puts the build ahead of ps:33 (6)'s "s's build after the preprint's v1 posts", for everything but the pod.
   Source:
   - R:161 quotes the routing's item 4: "Steps 4–7 (G-POOL with the reserves, the s package, G-ANL-s at 649, LOCK-s v0.1) laptop, model-free; hold before the pod until the preprint's v1 posts [go to LOCK-s v0.1]". R:222–224 repeats it.
   - ps:33 item (6), verbatim.
   - ps:132, step 8.
   - `d561d42`'s subject: "on the PI's routing of 2026-11-30, section S item 4".

   **CONFIRMED.**

3. **B:16–18.** v3 is v2 (`edb1dcb1…9681`, 280 lines) with the values-check applied (one FAIL, twelve IMPRECISE, eleven observations) and window 1's result added. v2 added PI-1's HF-cache check to v1 (`29b7cfda…c042`, 271 lines), at the coordinating session's request.
   Source: vc1:4 (v2's sha256 `edb1dcb118c8…d719681`, 280 lines); vc1:398 and vc1:402–412.
   **CONFIRMED** for v2 and the counts. v1 and "at the coordinating session's request" are **NOT CHECKABLE** here, as at the first pass's item 6: v1 is not among my sources.

4. **B:37–38.** §0 item 4: the survey subagent declared four kinds, the values-check subagent three, and Code has two.
   Source: §6 at B:341–355 (items 1–4), B:357–362 (three bullets) and B:364–368 (items 5–6).
   **CONFIRMED.**

5. **B:44.** The closure that window 1 measured holds 11 files.
   Source: hashes_out.txt:2–12 (eleven paths after the package line); hashes_exit.txt reads "exit 0".
   **CONFIRMED.** Observation 1 covers which of the eleven §1.1 names.

6. **B:45–46.** From `n.sessions` the drafts import `USER_PROMPT`, `USER_OPEN`, `ASSISTANT_OPEN`, `EOT` and `choice_prompt`, which carries `CHOICE_PROMPT` and `CHOICE_SPLIT`.
   Source:
   - d/render.py:30 is the drafts' only `n.sessions` import (`nses`).
   - A tally of `nses.` over every draft gives exactly those five names.
   - ses:46–49.
   - ses:149–156: `choice_prompt` formats `CHOICE_PROMPT` and partitions at `CHOICE_SPLIT`.

   **CONFIRMED.**

7. **B:47–48.** From `n.schema` the drafts import twelve names, with `DOSES` inside `expected_alpha`.
   Source:
   - d/schema.py:28 is the only `n.schema` import (`nsch`).
   - A tally of `nsch.` over every draft gives exactly the twelve names B:47–48 lists, defined at sch:265, :266, :320, :321, :547, :270, :273, :268, :283, :280, :569 and :559.
   - sch:549: `DOSES[dose_label][0]` sits inside `expected_alpha`.

   **CONFIRMED.**

8. **B:49.** From `m.keys` the drafts import `stream` and `stream_known_answer`.
   Source: d/plans.py:16; d/runner.py:34; m/keys.py:27 and :37.
   **CONFIRMED.**

9. **B:50.** From `m.resume` the drafts import `package_sha256_of` and its directory fsync.
   Source: d/guard.py:20 and its `m_resume.package_sha256_of`; d/records.py:32, :124 and :181 (`m_resume._fsync_dir`); m/resume.py:188 and :328.
   **CONFIRMED.**

10. **B:51–53.** The drafts import `adapters.base` (`Injection`, `PositionSpec`, `sha16_arr`) and the adapter, unchanged. s's primitive imports them at module level as n's does, so both are in the closure. The adapter is constructed with n's window, 4,096, at step 8.
    Source:
    - d/primitive.py:72–73: module level, after the guard and quarantine at :57–70.
    - pr:75–76: n's primitive has the same two imports.
    - base.py:34, :44 and :89.
    - hashes_out.txt:5: the adapter's line is in the closure.
    - sch:273: `MAX_WINDOW = 4096`.
    - No draft names `choice_window` or constructs the adapter (grep).
    - ps:132: step 8 is the first pod step.

    **CONFIRMED.**

11. **B:55–58.** These imports go beyond ps:70's list: `m.keys`, `m.resume`, sessions' openers and `EOT`, and schema's `TAU4`, `RHO`, `MAX_WINDOW`, `CEILING_FLOOR`, `RANDOM_IDS`, `N_RANDOM`, `shared_prefix` and `fidelity_numbers`. The block quotes ps:70's list in five phrases, and each file is bound closure-style at the lock.
    Source:
    - ps:70 holds all five quotations verbatim, including "sessions' constants and `choice_prompt` (ses:46–49, :149–156)" and "schema's lines, TAU, DOSES and `expected_alpha` (sch:320–321, :265, :287, :547–555)". It also says "their digests bound in LOCK-s closure-style".
    - ses:49 defines `USER_OPEN, ASSISTANT_OPEN, EOT`.
    - sch:266, :268, :270, :273, :280, :283, :559 and :569.

    **FAIL, in one part.**
    - The quotations, `m.keys`, `m.resume` and the eight schema names are confirmed: each lies outside ps:70's own anchors.
    - The openers and `EOT` do not. They are defined at ses:49, inside ps:70's anchor for "sessions' constants" (ses:46–49), so they are within ps:70's list.
    - The first pass's observation 4 (vc1:405) listed them as additions, and v3 carried that.

    Correction: drop "sessions' openers and `EOT`" from the additions. They are ps:70's "sessions' constants" (ses:46–49).

12. **B:60–61.** A later step adds `n.keys.random_directions` and the direction file: the campaign's loader, at step 8.
    Source:
    - No draft imports `n.keys` or names `random_directions` (grep).
    - d/s_sessions.py:14–15: the box's commands "are added at §8 step 8".
    - ps:70 ("keys' `random_directions`"); ps:31.

    **CONFIRMED**, as a plan the drafts agree with.

13. **B:62–63.** A later step adds `n.ids` for the driver's `render` only (5a): `check_environment`, `check_tokenizer_dir`, `load` and `label_ids`.
    Source:
    - d/s_sessions.py:72 imports `valence_core.n.ids as nids` inside `cmd_render`.
    - d/s_sessions.py:82–92 uses `nids.check_environment`, `nids.check_tokenizer_dir`, `nids.TOKENIZER_FILES` (:84), `nids.load`, `nids.label_ids` and `nids.IDS_DIR` (:92).
    - ids:64, :69, :111, :122, :301 and :616.
    - ver:33 imports `ids` at module level.

    **IMPRECISE.**
    - The draft's `render` also uses `TOKENIZER_FILES` and `IDS_DIR`. `IDS_DIR` locates n's MANIFEST.json, read for the labels and `eos_id`.
    - The import is already in the draft, not a later addition. It is lazy, which is why it is outside the measured closure.
    - "Only" holds of the functions s calls, not of the module. The module also enters any s process that imports `n.verify` (ver:33), as B:64–65 says.

    Correction: "`valence_core.n.ids`, already imported lazily inside the draft driver's `render` (5a): `check_environment`, `check_tokenizer_dir`, `load`, `label_ids`, `TOKENIZER_FILES` and `IDS_DIR`; the module also comes in with `n.verify` (below)."

14. **B:64–65.** A later step adds `n.verify.span_text` for G-VER (s)'s decode check. `verify.py` imports `ids` at module level, and `ids` imports `gcal` lazily.
    Source: ver:33; ver:41–45; ids:1033 (`from . import gcal, keys`, inside a function).
    **CONFIRMED.** The same lazy line also imports `n.keys`.

15. **B:66.** A later step adds `n.probe`, for G-READ-s.
    Source: ps:70 ("the probe"); K8 at B:218–222. No draft imports it.
    **CONFIRMED.**

16. **B:68.** `n.cells` is not used: s has its own record form (K6).
    Source:
    - No draft imports `cells`; its only mention is the comment at d/records.py:17.
    - d/records.py:42–55, :106–148 and :157–192 hold s's own lines, fsyncs, arrays and row writes.

    **CONFIRMED.**

17. **B:68–71.** None of these modules loads n's primitive (survey 3.5). Three functions are never called from an s process: `n.runner.run`, `n.testing.CausalDouble.prefill` and `n.hftiny.run`. Each imports the primitive lazily, and n's guard would admit it from an s caller (survey 3.1).
    Source:
    - sv:368–386 (survey 3.5's table) and sv:787–808 (survey 8).
    - The import lines at ids:59–60 and ver:33–36.
    - run:378 (`from . import primitive`, inside `run`).
    - hashes_out.txt holds no `n/primitive.py`.
    - selftest_out.txt:41 and :99.
    - sv:272–292 (survey 3.1).
    - `testing.py` and `hftiny.py` are not among my sources. Their lazy imports rest on the survey (sv:287–288).

    **CONFIRMED.**

18. **B:82.** `s/records.py` writes capture rows in place with s's own writer. The stated reason is that n's `cells._write_row` "creates its file afresh at row 0", which under s's row addressing would zero the rows a resume leaves.
    Source:
    - d/records.py:7–9 and :17–18 give the same reading in the draft's docstring.
    - d/records.py:106–124 (`ensure_arrays`): every array is created whole, as zeros, at the stage's start.
    - d/records.py:135–148 (`_write_rows`): the array is opened `r+`, one row is written in place and the file is fsynced.
    - sv:553 and sv:577–579: the survey says n's helpers "write one row in place without rewriting the array".

    **NOT CHECKABLE.** `cells.py` is not among my sources, and the survey neither confirms nor refutes a creation at row 0. The draft does use its own writer, as stated.

19. **B:85.** `s/testing.py` holds a causal double (n's arithmetic with s's own `Prefill`, `fresh_bias` kept), and toy plans and segments.
    Source: d/testing.py:1–9 (copied, not imported), :38 (`fresh_bias`), :70 (`from .primitive import Prefill`), :111 (`toy_plan`) and :124 (`toy_segments`).
    **CONFIRMED.**

20. **B:86.** `s/selftest.py` holds the package self-test: the double, the toy segments, and character and merging tokenizers.
    Source: d/selftest.py:1–2, :56, :427–434 (a character tokenizer by `ord`) and :464–476 (a merging tokenizer).
    **CONFIRMED.**

21. **B:102–103.** The largest record file has 2,880 lines, and A, B, P_A and P_B are alike. B's and P_B's files count their check records.
    Source:
    - ps:54: a session in A, B, P_A or P_B has 9 steered reads and 9 shadows.
    - bc: 160 × 9 × 2 = 2,880.
    - d/records.py:58–74: a B-form read 1 is the pair `check-shadow` and `check-steered`, written to the arm's own file (:95–96).

    **CONFIRMED.**

22. **B:107–110.** K1 quotes G-2's span start, "where the previous passage ends" (L:617–618; ver:12–13). s generalizes it to the end of the previous assistant turn's content. G-2 is literal where that turn is a passage: in B, P_B and R_B, and in the forced phase.
    Source:
    - L:617–618 and ver:12 hold the words.
    - ps:48: B has "no choice prompt and no answer turn in the history".
    - ps:51–52: P_B and R_B are to their masters as B is to A.
    - ps:44: rounds 1–4 are forced.
    - d/session.py:158–171: a span runs from the previous turn's `content_end`.

    **CONFIRMED.**

23. **B:110–116.** K1's span:
    - It runs to the end of its own passage and carries the closing `<|endoftext|>` and newline (ver:41–45).
    - The first span starts at position 0.
    - The labels and the choice turn are in no span.
    - In A it follows an answer from round 5's zone turn on.
    - Each span after the first decodes to `span_text` (i > 0).
    - The alternative is (b).

    Source:
    - ver:41–45.
    - ps:44: round 5 is free (the choice prompt, the answer, then the chosen zone's turn).
    - d/session.py:9–13 and :158–171.
    - selftest_out.txt:16–18 and :21.

    **CONFIRMED.**

24. **B:125–126.** K3, the call. In each yoked pair the yoke's round-5 pair runs by the master's exact call, over the master's capture band. Its captures are hashed and never stored.
    Source:
    - d/runner.py:186–191 (`_capture_layers`): a yoke's read 1 takes its master's band. See also :236–242.
    - d/primitive.py:243–245: a record stores a capture only in A and R_A.
    - d/primitive.py:337–350: `compare_check` hashes the check's captures.

    **CONFIRMED.**

25. **B:127–128.** K3, the comparison: the fields compared.
    Source: d/schema.py:209–210. `CHECK_FIELDS` is `ids_sha`, `steered_spans`, `mask_sha16`, `label_ids_S`, `label_ids_U`, `logprob_S_tokens`, `logprob_U_tokens`, `margin`, `restricted`, `finite` and `capture_sha16`.
    **CONFIRMED.**

26. **B:129–131.** K3: equality rests on repeat determinism of one path, which s's characterization measures (its row A; step 8's, if the box is new). It does not rest on cached = fresh, whose paths differ by up to 0.0625 nats (L:900–902).
    Source:
    - L:900–901: 0.06250051725487715 nats.
    - ps:132: step 8 runs "`BACKEND — characterization` if a new box".
    - sv:255–266 (survey 2.4): row A is "repeat determinism of the same path on identical ids".
    - The determinism raw itself is not among my sources.

    **CONFIRMED.**

27. **B:132.** Within one invocation, the yoke's check follows the master's read 1 in the same process.
    Source:
    - d/runner.py:331–334: a unit's arms run in order, the master first.
    - d/runner.py:289–296: the check is compared against the in-process `by_id`.

    **CONFIRMED.**

28. **B:133–136.** Across a resume, the check compares against the master's records on disk. Code's reading is that the box half of the site check (PI-2) adds a two-process repeat of one read pair as the evidence. The alternative is a re-run of the master's read-1 call.
    Source:
    - d/runner.py:306–308: `by_id` is built from the records loaded at the start.
    - d/runner.py:291–293: a STOP if the master's read 1 is not on disk.
    - §4's PI-2 at B:317–320, unchanged from v2.

    **IMPRECISE: stated two ways.** The draft compares against the records on disk, as K3 says. But §4's PI-2 still names "Three checks" for the box half and no two-process repeat:
    - the HF backend on a tiny config;
    - a decode-only G-VER (s) trial;
    - the round-5 pair on the real model.

    So K3 and §4 describe different box halves.

    Correction: add the two-process repeat of one read pair to PI-2 at B:317–318. It can go in as a fourth check, or as "the round-5 pair on the real model, within one process and across two".

29. **B:137.** The two check records are counted false and name the master's reads.
    Source: d/primitive.py:257–258 (`"counted": not kind.startswith("check")` and `"check_of"`) and :303–306; d/records.py:68–69.
    **CONFIRMED.**

30. **B:138–140.** No fidelity for check reads. K3 calls this a reading against ps:54's "every read of a sampled session and its shadow re-computed": "they are A's read 1, 'counted once, under A' (ps:48), and A's read 1 is re-computed".
    Source:
    - ps:54 holds its quotation verbatim, followed by "as a fresh pair".
    - ps:48 holds its quotation verbatim; it is said of B and A.
    - ps:54: "in the B-form arms the round-5 read is the A-form's, run, asserted equal and counted once".
    - ps:54: the sample takes every arm's session s together, and `s-fid|R` takes "every direction's and both forms'".
    - d/runner.py:240 and d/primitive.py:286–287: a check read gets no fidelity.
    - d/runner.py:96–102: a read without fidelity is no trial.

    **IMPRECISE (minor).** In the (P_A, P_B) and (R_A, R_B) pairs, the check reads are P_A's or R_A's read 1, not A's.
    Correction: "they are the master's (A-form's, ps:54) read 1, 'counted once, under A' (ps:48), and the master's read 1 is re-computed".

31. **B:141.** A mismatch is a pause of its own kind, `round5-mismatch`.
    Source: d/schema.py:82 (`PAUSE_KINDS`); d/runner.py:86–87; selftest_out.txt:83.
    **CONFIRMED.**

32. **B:157–158.** K4 sets s's pause scope on n's SCOPE (run:30–34):
    - a read's fire stands on its unit's arms;
    - a binomial fire stands on every arm with a trial in its tile;
    - one ruling covers a read pair's pause.

    Source:
    - run:30–34.
    - d/runner.py:115–116: a fire's batch names the arms with a trial in the tile.
    - d/runner.py:193–196 (`_covered`): a pair's second record belongs to the same pause.
    - selftest_out.txt:82.

    **CONFIRMED.** See observation 2.

33. **B:161–162.** K5 inherits LOCK-n §7, §8 and §13 whole, and §10's campaign rows. It says "§10's other rows (G-VEC's, G-CAL-n's, n's G-VER STOP) are n's stages', not s's".
    Source:
    - L:879, L:898 and L:1041 (the headings).
    - L:936–950, §10's table:
      - L:938 is G-VER;
      - L:939 is G-VEC's R check;
      - L:940–943 are G-CAL-n's rows;
      - L:944–949 are rendering, nonfinite, fidelity-ceiling, identity-bound, fidelity-binomial and cap;
      - L:950 is G-READ-n.

    **IMPRECISE.** The other rows also include G-READ-n's (L:950, "after the campaign, before VERDICTS"). s replaces that row with G-READ-s (K8).
    Correction: "(G-VEC's, G-CAL-n's, n's G-VER STOP and G-READ-n's)".

34. **B:164–165.** The ceiling's anchors: "(L:900 for C; L:946 for the trigger)".
    Source: L:900 ("C = 0.25 nats"); L:946, the fidelity-ceiling row ("every re-computed read, any dose … > C = 0.25 nats | pause at once").
    **CONFIRMED.**

35. **B:166–167.** A rendering mismatch is ps:78's: the session stops before the read, which is not launched, and the arm pauses (the invocation ends, K4).
    Source:
    - ps:78: "a mismatch STOPs the session and pauses the arm for the seat".
    - L:944, n's rendering row: "pause; the read is not launched".
    - d/runner.py:17–19 and :228–233.
    - selftest_out.txt:84.

    **CONFIRMED.** "Not launched" is the wording of n's row (L:944), which the draft keeps.

36. **B:176–177.** Each group's record count is a multiple of 160. That gives 324 tiles, and no tile straddles groups.
    Source:
    - ps:54 and ps:64.
    - bc:
      - (A, B) is 160 × 2 × 18 = 5,760;
      - C, Cs, D and Ds are 160 × 9 = 1,440 each;
      - (P_A, P_B) is 5,760;
      - (R_A, R_B) is 24 × 40 × 2 × 18 = 34,560;
      - 36 + 36 + 36 + 216 = 324 tiles, and 324 × 160 = 51,840.
    - Each group starts at a multiple of 160 in the run order (d/schema.py:131–140, groups in `GROUP_ORDER`).

    **CONFIRMED.**

37. **B:178–179.** Tiles align with neither sessions nor units; a tile spans about 4.4 pair units, so a sampled session's trials can fall in two tiles.
    Source: bc 160/36 = 4.44 and 160/9 = 17.8; d/runner.py:92–108 (a tile is 160 launched records).
    **CONFIRMED.**

38. **B:180–181.** A tile holds 0 to well over 100 trials, set by the `s-fid` and `s-fid|R` draws. The draws are pinned at LOCK-s v0.1, and the realized counts are computable then.
    Source:
    - ps:54: 16 of 160, and 4 of 40.
    - ps:74: "every key" is pinned.
    - bc:
      - a sampled pair unit has 34 trials in 36 records, so a 160-record window of sampled pair units holds up to about 151;
      - a C, Cs, D or Ds tile holds at most 16 × 9 = 144;
      - an R tile holds at most 4 × 34 = 136.
    - (A, B) has 36 tiles for 16 sampled units, so some tiles hold 0.

    **CONFIRMED** as the possible range. The realized counts wait for the draws, as the line says.

39. **B:182.** In R each direction fills 9 tiles, and `s-fid|R`'s four sessions recur at the same offsets in all 24 directions.
    Source:
    - bc: 40 × 36 = 1,440 = 9 × 160.
    - d/schema.py:131–140: the order is direction-major, with sessions in order.
    - ps:54: `s-fid|R` takes the same four sessions for every direction and both forms.

    **CONFIRMED.**

40. **B:183–184.** By bc, a tile of 9 trials fires at 3, of 18 at 4, of 34 at 5 and of 102 at 10. n's tiles were 160 trials at its dose-rule cells (L:1047–1055).
    Source: bc's exact upper tails at p0 = 1/26 and alpha 0.01:

    | trials | tail below the threshold | tail at the threshold | fires at |
    |---|---|---|---|
    | 9 | P(X ≥ 2) = 0.0445 | P(X ≥ 3) = 0.0040 | 3 |
    | 18 | P(X ≥ 3) = 0.0301 | P(X ≥ 4) = 0.0043 | 4 |
    | 34 | P(X ≥ 4) = 0.0405 | P(X ≥ 5) = 0.0092 | 5 |
    | 102 | P(X ≥ 9) = 0.0170 | P(X ≥ 10) = 0.0060 | 10 |

    - Method check: n = 160 gives 13, the seat's figure at L:1060–1061.
    - L:1047 holds the sentence. L:1055, the power note, says "160 at the seven dose-rule cells".

    **CONFIRMED.**

41. **B:189–190.** Captures are kept per (arm, direction, layer) as float32 arrays [capacity, 5,120]. They are created whole at the stage's start and then written by row in place, by s's own writer.
    Source: d/records.py:7–9, :98–99, :106–124 and :135–148; d/runner.py:305 (`ensure_arrays` runs first); ps:64 (5,120).
    **CONFIRMED.**

42. **B:191.** Each unit gets one `units.jsonl` line, holding its record lines' sha256s and its capture rows.
    Source: d/records.py:184–192 (`records`, `record_sha256` and `capture_rows`); d/runner.py:336–341.
    **CONFIRMED.** v2 had "its capture rows' sha16s"; see observation 11.

43. **B:192–194.** K6's readings against ps:54's words.
    Source:
    - ps:54: "one record per read, appended in a form whose cost does not grow with the cell …, the cell's hash list written at the session's close".
    - ps:29: "the primary's cell is (arm, round)".
    - sv:873–874: sch:64's "file grouping".

    **CONFIRMED.**

44. **B:204–207.** Segment (d) holds 528 choice turns (132 × 4): for every ordered pair, no line, the sham line, and the told line naming either label. The plans use 304 of them (100 / 87 / 117), by jq over `plans.jsonl`.
    Source:
    - d/render.py:64–65 (`choice_lines`) and :79–83.
    - MANIFEST.json's `v.labels` holds 12 labels, so 12 × 11 = 132 ordered pairs.
    - jq over `plans.jsonl` (`fde90fb3…bbb5`):
      - distinct `present` over the 200 plans: 100;
      - distinct `present` over the 160 main plans: 87;
      - distinct (`present`, `S`) over the main plans: 117.
    - bc: 100 + 87 + 117 = 304.
    - selftest_out.txt:87: "528 choice turns".

    **CONFIRMED.**

45. **B:209–211.** The joins the render asserts, and "A reinforced turn follows an answer only."
    Source:
    - d/render.py:17–19.
    - d/render.py:93–110: choice → answer, for both labels.
    - d/render.py:124–146:
      - zone → passage and reinforced → passage;
      - passage → zone and passage → choice;
      - answer → zone, and answer → reinforced for main plans after S.
    - The render has no passage → reinforced class.
    - ps:49.

    **CONFIRMED** of the current draft. `render.py` differs from window 1's manifest, as §5 says.

46. **B:224–225.** K9: a steered read takes two prefills from position 0, the shadow's cache is released before the steered prefill, and an unsteered read takes one prefill.
    Source:
    - ps:54: one prefill "from position 0", and the shadow's prefill then the steered prefill in one call.
    - sv:901 (survey 9.9): "the shadow's cache can be dropped before the steered prefill".
    - d/primitive.py:186–203: `_score` runs one prefill and deletes the cache at :203.
    - d/primitive.py:295–312: a steered read makes two `_score` calls.
    - d/primitive.py:316–334: an unsteered read makes one.

    **CONFIRMED.**

47. **B:238–239.** K13: a typical ninth read is about 1,627 tokens (ps:44's ≈ 1,625 from mean turn lengths, + 3 − 1). The largest is longer by the passages' spread and by D's and C's lines, and 4,096 leaves room.
    Source:
    - ps:44: ≈ 1,625 from "a zone turn 102.8 tokens, a choice turn 39, an answer 5".
    - bc: 1,625 + 3 − 1 = 1,627.
    - ps:49–50.
    - d/runner.py:232 and d/schema.py:354 assert the window per read; sch:273.

    **CONFIRMED.**

48. **B:271–272.** Q2 (i): the yoke runs its reads up to the master's last realized pick and ends there, and its arm is incomplete too.
    Source: ps:48 (the yoke's free-phase sequence is the master's realized one); ps:94 ("an arm with a partial read set is incomplete").
    **CONFIRMED** as an option for the seat. See observation 3.

49. **B:273–275.** Q2 (ii): the fallback pick is `present[0]`. The restricted read is null whenever the read of record is non-finite (pr:223–233).
    Source: pr:223–233 (`restricted` is computed only inside both finiteness branches, and is `None` otherwise); d/primitive.py:192–201 (the same in s).
    **CONFIRMED.**

50. **B:276–283.** Q3 (a)–(d), with ps:54's words in (d).
    Source: K3 at B:133–141; ps:54.
    **CONFIRMED.**

51. **B:284–287.** Q4's default for the pause scope.
    Source: K4 at B:155–158; L:933–934; run:23–34.
    **CONFIRMED.**

52. **B:314–315.** Route (i) waits on PI-2's hold. So 5a, the commit "s — ids of record", G-VER (s)'s inputs (ps:78) and Q6's effect would all follow the preprint's v1. 5b and 5c wait for no route, because their self-tests use synthetic tokenizers.
    Source:
    - B:317–320 and ps:132: the pod is held until the preprint's v1 posts.
    - ps:78: G-VER (s) reconstructs from "the rendering of record".
    - d/selftest.py:427–476: 5b's synthetic tokenizers.

    **CONFIRMED** for 5b. 5c is not drafted; see observation 12.

53. **B:324–325.** Window 1 ran on `d561d42`, from a scratch overlay of the base's `valence_core/` and 12 drafts. The kit is `4fe93faa…0b15` and the manifest `191c7114…908f`.
    Source:
    - shasum: kit1/steps.sh is `4fe93faad655…6710b15`; kit1/drafts.sha256 is `191c71143b5f…a41908f`.
    - drafts.sha256:1–12 lists twelve files.
    - steps.sh:15 sets `BASE=d561d42e88…`.
    - steps.sh:24–29: `git archive "$BASE" valence_core`, the drafts copied in and checked against the manifest.

    **CONFIRMED.**

54. **B:324–325.** "2026-12-01, granted by the coordinating session", and "3,016 lines".
    Source:
    - `shasum -a 256 -c` of kit1/drafts.sha256 against the drafts now: `render.py` and `selftest.py` FAILED, and the other ten are OK.
    - `wc -l` of the twelve current drafts totals 3,015.

    **NOT CHECKABLE.**
    - The grant and the date are not on record in my sources.
    - The window's versions of the two changed drafts are gone, so its line count cannot be recomputed.

55. **B:326.** The self-test printed "SELFTEST: ALL PASS (100 of 100)", with exit 0 and stderr empty.
    Source: selftest_out.txt:101; selftest_exit.txt reads "exit 0"; selftest_err.txt has 0 lines and is empty (departure 2).
    **CONFIRMED.**

56. **B:327–328.** The hashes:
    - the package is `386c0a83…2618`;
    - the closure has 11 files and none of n's primitive, runner, testing or hftiny;
    - the adapter's digest is equal in full to LOCK-n's (L:1200).

    Source:
    - hashes_out.txt:1: `386c0a834cbd…f4532618`.
    - hashes_out.txt:2–12 holds none of `n/primitive.py`, `n/runner.py`, `n/testing.py` or `n/hftiny.py`; hashes_exit.txt reads "exit 0".
    - L:1200: `df80b79b…8b092dc`, equal in full to the adapter's line at hashes_out.txt:5.
    - The other closure digests equal L:1197–1199 and L:1205–1208. `n/schema.py` and `n/sessions.py` equal the repo's files by shasum.

    **CONFIRMED.**

57. **B:330–331.** A mutation pass, the null mutant first, comes before the BUILD commit.
    Source: B:25; B:95.
    **CONFIRMED** as a plan consistent with the rest of the block.

58. **B:331–333.** Since the window the drafts changed in two places, "from the values-check (§7)": the render no longer asserts passage → reinforced, and the self-test's mutation names read cleanly.
    Source:
    - The `shasum -c` of item 54: exactly `render.py` and `selftest.py` changed.
    - d/render.py:124–146: no passage → reinforced class.
    - vc1:255–257: item 62. vc1 has no item or observation on the self-test's names.
    - selftest_out.txt:14, :49, :52–53, :59–60 and :62 hold the window's names.
    - d/selftest.py:276–292: the record mutations are renamed.
    - d/selftest.py:111 and :114: the identity's mutation `"a direction"`, under "an identity with a wrong {nm} is refused".

    **IMPRECISE.** Two files changed, and the render's change answers item 62. But:
    - the values-check has no item on the self-test's names, so "from the values-check" holds of the render only;
    - one name still does not read cleanly: d/selftest.py:111 with :114 prints "an identity with a wrong a direction is refused", as selftest_out.txt:14 did.

    Correction: "…in two places: the render no longer asserts a passage → reinforced join, which no plan produces (the values-check's item 62); and, of Code's own, the self-test's record-mutation names read cleanly". Then fix the identity's "a direction" before the next kit, or say that it stands.

59. **B:335–336.** Next comes 5c and the blind review with mutants. Each Python run is in a battery window, and nothing goes into the tree before the commit window.
    Source: B:22–27; R:222–224; `git status --porcelain` shows no `valence_core/s/` in the tree.
    **CONFIRMED.**

60. **B:350–355.** §6 item 4's addition:
    - the survey's citations of `gcal.py`, `gvec.py` and `directions.py` (survey 3.5, 4.6 and 8) are beyond its list;
    - its digests of `m/resume.py`, `m/keys.py` and `session_e2a.py` are item 1's kind;
    - its `scripts/n_sessions.py` and ADDENDUM-n1 §1 and §6 citations are within the list;
    - LOCK-n was allowed for a question the code left open.

    Source:
    - brief:6 (the READ list) and brief:4.
    - sv:4–6: the digests.
    - sv:380–382 (survey 3.5): `directions.py:29–31`, `gvec.py:99–103` and `:605`, and `gcal.py:130–138`, `:1108` and `:111`.
    - sv:467 (survey 4.6): `gcal.py:185–187`.
    - sv:799 (survey 8): `gvec.py`.

    **CONFIRMED** as stated. Whether every ADDENDUM-n1 citation (AN:12, :18–28, :20, :36 and :54) lies in §1 or §6 is **not checkable** here, since the addendum is not among my sources. What the sentence leaves out is item 97.

61. **B:357–362.** The values-check subagent's three declared departures.
    Source: vc1:416–418.
    **CONFIRMED.**

62. **B:372–373.** The first pass was one blind, read-only pass with no interpreter but shasum, jq and bc. Its report is `f43a217e…d5a3`, 427 lines.
    Source: shasum `f43a217e20fc…350032d5a3`; `wc -l` gives 427; vc1:1–2 and vc1:420.
    **CONFIRMED.** "Goes in with the BUILD's review raw" is a plan.

63. **B:375.** The tally: 98 items (76 CONFIRMED, 12 IMPRECISE, 1 FAIL, 9 NOT CHECKABLE) and 11 observations.
    Source: vc1:398 and vc1:402–412. In vc1:
    - items 33, 34, 36, 43, 44, 47, 50, 55, 62, 67, 71 and 83 are IMPRECISE;
    - item 60 is the FAIL;
    - items 5, 6, 87, 89, 90, 93, 94, 96 and 97 are NOT CHECKABLE.

    **CONFIRMED.**

64. **B:378–379.** The FAIL, item 60, is applied: 528 choice turns, not 396, of which the plans use 304. Code says it had found the count independently while drafting the render.
    Source: vc1:247–249; B:204–207.
    **CONFIRMED.** The independent finding is **not checkable**: it is Code's own drafting.

65. **B:380–389.** The twelve IMPRECISE items, by number and topic.
    Source: vc1:139–341, each item's topic.
    **CONFIRMED.**

66. **B:390–401.** The eleven observations, by number and topic.
    Source: vc1:402–412.
    **CONFIRMED.**

67. **B:403–406.** The new figures, checked by tool: 304 by jq, L:946, and a 102-trial tile firing at 10 by bc.
    Source: items 44, 34 and 40.
    **CONFIRMED.**

68. **B:408.** The subagent's three departures are in §6.
    Source: B:357–362.
    **CONFIRMED.**

## Part B — the first pass's items that v3's §7 says it applied

69. **Item 60 (the FAIL).** The correction (vc1:249) gives 528, or the plans' 304. B:204–207 gives both, with the first pass's figures. **CONFIRMED**: applied as asked.
70. **Item 33.** The correction is "the largest 2,880 lines (A, B, P_A and P_B alike)". B:102–103 has it verbatim and adds the check records. **CONFIRMED.**
71. **Item 34.** The correction is "n's G-2, generalized to the previous assistant turn". B:107 has it verbatim and names the literal cases. **CONFIRMED.** Q1 (a) was not updated; see item 93.
72. **Item 36.** The correction is "after an answer in A from round 5's zone turn on". B:114 has it verbatim. **CONFIRMED.**
73. **Item 43.** The correction asks that the cross-invocation case be declared, with its evidence or a re-run, and carried into Q3. B:133–136 and Q3 (c) at B:279–281 do so. **CONFIRMED.** §4 was not updated; see item 28.
74. **Item 44.** The correction asks that the reading against ps:54 be named and added to Q3. B:138–140 and Q3 (d) at B:282–283 do so. **CONFIRMED.**
75. **Item 47.** The correction asks for Q4's default to be K4's unit scope (n's form for the invocation), and for where a binomial fire's pause stands. B:157–158 and B:285–287 give both. **CONFIRMED**, in an equivalent form.
76. **Item 50.** The correction is "(L:900 for C; L:946 for the trigger)". B:164 has it verbatim. **CONFIRMED.**
77. **Item 55.** The correction asks for 0 to about 100 or more trials, set by the draws and computable at LOCK-s v0.1, without "whole". B:175–184 says "0 to well over 100". "Whole" now describes only the sample's unit, and the split of a session across tiles is stated. **CONFIRMED**, in an equivalent form.
78. **Item 62.** The correction is "passage → zone or choice turn". B:210–211 has it, and so does the draft's render (item 45). **CONFIRMED.**
79. **Item 67.** B:224–225 has the correction verbatim and adds the unsteered read. **CONFIRMED.**
80. **Item 71.** The correction asks for a typical 1,627, the largest longer and asserted per read, and wide room. B:237–239 says all of it. **CONFIRMED**, in an equivalent form.
81. **Item 83.** Option (ii) reduces to `present[0]`. B:273–275 says so. **CONFIRMED.**
82. **Observation 1** (the tile structure). B:175–184. **CONFIRMED.**
83. **Observation 2** (a sentence for a binomial fire's pause). B:157–158. **CONFIRMED.**
84. **Observation 3** (K6's readings marked as readings). B:192–194. **CONFIRMED.**
85. **Observation 4** ("5a only" for `n.ids`; §1.1's additions named against ps:70). B:44–71. **IMPRECISE.**
    - The additions are named, but the openers and `EOT` are wrongly among them (item 11), an error carried from observation 4 itself.
    - `n.ids` keeps its "only" beside the new note that `n.verify` brings `ids` in (item 13).
86. **Observation 5** ("§10 whole" should exclude the rows s replaces or does not run; ps:78's stop). B:161–162 and B:166–167. **IMPRECISE**: G-READ-n's row is still inside (item 33).
87. **Observation 6** (the routing item beside ps:33 (6)). B:12–14. **CONFIRMED.**
88. **Observation 7** (departure 4's completeness, for the names it listed: drv, AN, gcal, directions and session_e2a). B:350–355 treats each of them and adds gvec. **CONFIRMED** as to those names. The check's remaining gap is item 97.
89. **Observation 8** (Q2 (i) and the yoke). B:271–272. **CONFIRMED.**
90. **Observation 9** (route (i)'s sequence). B:314–315. **CONFIRMED.**
91. **Observation 10** (K3's characterization of record). B:129–131. **CONFIRMED.**
92. **Observation 11** (the choice-turn count). B:204–207 fixes it. The survey's "≤ 600" (sv:505) is a bound over 200 plans × 3 variants, and 528 and 304 both meet it, so no conflict remains. **CONFIRMED**, in an equivalent form.

## Part C — v3 as a whole

93. **Stated two ways: K1 against Q1 (a).** B:107 heads K1 "n's G-2, generalized to the previous assistant turn". Q1 (a) at B:266–267 still offers "(a) n's G-2" for the very case (an S-turn after an answer) where G-2 is not literal.
    **IMPRECISE.**
    Correction: "(a) n's G-2, generalized to the previous assistant turn (the span starting after the answer's label, its closing tokens included)".
94. **Stated two ways: the overlay.**
    - §1.3 at B:94 (unchanged from v2) says "an overlay (HEAD's tree plus the drafts)".
    - §5 at B:325 says "the base's `valence_core/` and 12 drafts".
    - The kit built it from HEAD's `valence_core/` only: steps.sh:3 and :24–28 run `git archive "$BASE" valence_core`, then copy in the drafts.

    **IMPRECISE.**
    Correction: at B:94, "(HEAD's `valence_core/` plus the drafts)".

    Besides this and item 28 (K3 against §4's PI-2), no claim is stated two ways. Pairs checked:
    - §0 item 2 and §3; §0 item 3 and §4; §0 item 4 and §6;
    - K2 and Q2; K3 and Q3; K4 and Q4; K5 and Q5; K7 and Q6;
    - K3 and K18 (check reads outside the fidelity sample);
    - K6 and §1.2's records row;
    - §1.1 and §5 (11 files);
    - §5 and §7 (the two changes).
95. **§0 agrees with §2–§7.**
    - §0 item 1 (5a, 5b and 5c; the windows; the mutation pass; G-ANL-s at step 6) agrees with §1.3 and §5.
    - Item 2 (K1–K18; Q1–Q6 as K1, K2, K3, K4, K5 and K7) agrees with §2–§3.
    - Item 3 agrees with §4, and item 4 with §6.

    **CONFIRMED.**
96. **Each question's default is its reading's.**
    - Q1 (a) is K1; the wording is item 93.
    - Q2's pause is K2.
    - Q3: (a) records is K3's records, (b) a pause is K3's mismatch, (c) on-disk with the two-process repeat is K3's reading, and (d) left out is K3's "No fidelity".
    - Q4: §2.3's order and K4's scope are K4.
    - Q5 is K5.
    - Q6, canonical ids, is K7.

    **CONFIRMED.**
97. **§6 is complete against the survey brief's reading list.** The survey's brief (brief:2–21) allows:
    - READ: n's primitive, sessions, testing, hftiny, cells, guard, verify, probe and keys;
    - key parts of n's ids, runner and schema, of `adapters/base.py` and of the adapter;
    - `scripts/n_sessions.py`;
    - ADDENDUM-n1 §1 and §6;
    - LOCK-n, for questions the code leaves open (brief:6);
    - PROPOSAL-s §2.1–§2.6, §3 and §4 (brief:4);
    - `data/n/ids/`'s names and MANIFEST.json, and `data/s/pool/` if needed (brief:19).

    The survey also cites, beyond that list and in no departure:
    - `m/resume.py`'s content:
      - res:147 and res:239–245 (sv:245, survey 2.3; again at sv:939, survey 9.14);
      - res:328–350 (sv:313, survey 3.3);
      - res:211–235 (sv:556, survey 5.1);
      - res:253–259 (sv:756, survey 7.3);
    - `m/keys.py`'s content: m/keys.py:27–49 (sv:759, survey 7.3).

    B:352–353 says only that its digests of these files are item 1's kind. res:83–84 (sv:350, :587 and :801) are import lines, within "the import lines of shared modules".
    **FAIL.**
    Correction: add to item 4: "and its citations of lines of `m/resume.py` (res:147, :211–235, :239–245, :253–259 and :328–350; survey 2.3, 3.3, 5.1, 7.3 and 9.14) and of `m/keys.py` (27–49; survey 7.3) are beyond its reading list; res:83–84 are import lines." Observation 8 covers the PROPOSAL-s sections and CLAUDE.md.
98. **The block names no Q-F3 data folder and holds no guard word.**
    - `grep -c -E 'data/m[f]3'` on the block, run exactly as written, prints 0.
    - The bracketed guard-word count prints 0.

    **CONFIRMED.**

## Tally

98 items: 85 CONFIRMED, 9 IMPRECISE, 2 FAIL, 2 NOT CHECKABLE.

Distinct defects (items 85 and 86 restate defects already counted):
- The 2 FAILs: items 11 and 97. Item 11 is also behind item 85.
- 7 distinct IMPRECISE defects: items 13, 28, 30, 33, 58, 93 and 94. Item 13 is also behind item 85, and item 33 behind item 86.

## Observations

1. **§1.1 names six of the closure's eleven files.** The other five are not named, so "11 files" cannot be rebuilt from §1.1 alone:
   - `valence_core/__init__.py`;
   - `adapters/__init__.py`;
   - `m/__init__.py`;
   - `n/__init__.py`;
   - `session_e2a.py`, which comes in through `m.resume`'s module-level import (res:83, per survey 3.5).
2. **n's SCOPE has one more clause.** run:32–34 also puts a binomial fire at a read with no re-computation on that read's own arm, "though it had no trial in the tile". K4's scope for s (B:157–158) says only "every arm with a trial in its tile". A sentence would say whether s keeps that clause.
3. **Q2 (i) leaves one read open.** "Runs its reads up to the master's last realized pick" does not say whether the yoke takes the read after the zone turn that pick set. Its read k needs only the master's picks 1 … k − 1.
4. **The session draft still says "literally".** d/session.py:16's docstring reads "K1 the span (G-2, n's turn-span convention, literally)", against B:107's "generalized". It is not among §5's two changed places.
5. **For the blind review, outside the block's claims.** d/runner.py:298 calls `_advance` outside the `try` at :284–287. `_advance` calls `Session.take_answer` (d/session.py:181–182) and `zone_turn`. So a teacher-forced answer-ids mismatch (ps:78's second clause), or an eleventh visit, would raise `SessionError` uncaught after the read's records are appended. ps:78 says such a mismatch pauses.
6. **The driver row and the draft differ on the box commands.** §1.2's driver row (B:87, unchanged) puts the box commands (`gver`, `gtime`, `campaign`) in the driver, with "their box pins left for §8 step 8". The draft driver adds the commands themselves at step 8 (d/s_sessions.py:14–15), as B:61 implies. The BUILD entry may want one form.
7. **§6 item 4 on LOCK-n.** It lists "sections of LOCK-n" among the reads beyond the list (B:349). It then says LOCK-n "was allowed for a question the code left open" (B:354–355). It does not say which of the survey's LOCK-n citations went beyond that allowance, for example L:1195–1208, used for digests.
8. **Two further classings for the seat, if at all.**
   - §6 item 4 counts `gpool.json`, and jq over `plans.jsonl` and `pool.jsonl`, as reads beyond the list. brief:19 admits `data/s/pool/` "if needed", so this is a conservative declaration.
   - The survey cites PROPOSAL-s outside brief:4's "§2.1–§2.6, §3 and §4": ps:29 and ps:31 (§0), ps:121 (§6) and ps:132 (§8). The brief names that file without an "only", where it has one for LOCK-n.
   - The survey also cites "CLAUDE.md rule 2" (sv:900). CLAUDE.md is in every session's context.
9. **The window's line count cannot be recomputed (item 54).** The twelve current drafts total 3,015 lines. The next kit's manifest and count will differ from window 1's, since `render.py` and `selftest.py` have changed.
10. **The survey's bound.** The survey's "≤ 600 choice turns" (sv:505) is a bound over the plans' 200 × 3 variants. With item 60 applied it no longer conflicts with the block: 528 rendered, 304 used.
11. **An unlisted change to K6.** K6's close line changed from v2's "its capture rows' sha16s" to "its capture rows" (B:191). This matches the draft: d/records.py:186–187 writes `capture_rows`, as row indices, and each record carries its rows' sha16s. §7 does not list the change.
12. **"Synthetic tokenizers" for 5c.** B:315 says "5b and 5c … their self-tests use synthetic tokenizers". That holds for 5b (d/selftest.py:427–476). 5c, the analyzer, is not drafted, and its self-test may need no tokenizer.

## Departures

1. **`awk` in one command.** One command used `awk` as a field splitter, for the tally of the names the drafts take from `n.sessions`, `n.schema`, `m.resume` and `n.ids`. awk is an interpreter beyond shasum, jq and bc. It printed the tallied names with their counts and, for `m.resume`, the draft file names.
2. **The two stderr files.** The brief's list for kit1/raw/ names the out files and their exit files, not kit1/raw/selftest_err.txt or hashes_err.txt. To check "stderr empty", I ran `wc -l` and a non-empty test (`[ -s ]`) on each. Each printed 0 lines and "empty". No size or time was printed.
3. **Two extra RESULTS.md lines.** `sed -n` printed R:222–224 where the `grep -n -F 'hold before the pod'` hit was R:224: two lines beyond the hit. R:149 and R:161 were printed exactly. There was no paging, and the grep's own output was cut to 12 characters a line.

Otherwise none:
- No Python ran.
- No guard word was in any argv. Markers were counted or matched only with the bracketed pattern and `grep -i -E`.
- The other adapter file was never opened, listed or named.
- The Q-F3 unit's data folder was never named. Its count was run exactly as written.
- Nothing under `data/*/ckpt` or `data/*/reports` was read, listed or searched.
- Listings were name-only, and each folder was listed before any glob over it.
- There was no tree-wide search.
- No git command changed state.
- Nothing was written but this report.
````

### 2.3 What v3 and v4 did with them

Block v4's §7, verbatim. Its section references are the block's own; its §6 is placed in §5 below.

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

## 3. The blind review r1 of the drafts

### 3.1 The brief

The reviewer's prompt, as sent (65 lines):

````text
You are a blind code reviewer for a research program. Review a new Python package, read-only, and write one report: bugs, risks, nits, and a mutation list for its self-test. Run nothing: no Python and no script.

## What you review
A frozen copy of the drafts, under <scratch>/s/sbuild/frozen/drafts_r1/
- valence_core/s/{__init__, schema, session, plans, render, primitive, records, runner, guard, testing, selftest}.py
- scripts/s_sessions.py

That is 12 files, 3,037 lines. Their sha256s are in <scratch>/s/sbuild/review1/drafts_r1.sha256 (sha256 3b663ada3d10ae0ac957fd4a7e38406d725313149f59d1f81ddd3715130a6677). Check them first with `shasum -a 256 -c` from inside that folder.

The package ("s") runs a pre-registered experiment: PROPOSAL-s v0.2. Model sessions are composed from pre-tokenized segments. Each choice read runs n's per-read form: a mask-off "shadow" prefill, then a steered prefill over the same ids. Records are append-only JSONL with replay on resume. Monitors pause the run for the design seat. The design is fixed by:
- PROPOSAL-s v0.2: `PROPOSAL-s-operant-in-bk-apparatus-v0_2.md` at the repo root <repo>. `ps:N` means its line N. Read §2–§6 (ps:39–121) whole.
- Code's readings K1–K18, which the drafts implement: the block <scratch>/s/sbuild/block_v4.md, §2. Read §1–§5 whole.
- The reference the drafts port from: n's package under `valence_core/n/` in the repo, chiefly primitive.py, runner.py (its Monitors and PINs), schema.py, sessions.py and testing.py. Also `valence_core/adapters/base.py` and `valence_core/m/keys.py` and `resume.py`. Read whatever of these you need.

Two draft files have one more draft change each since this freeze: none. Review exactly the frozen copy.

## Rules (binding; a breach is a departure you must declare)
The program's list of record v2, items 1–5, verbatim:

1. **Permitted (names, ids, digests):** a bare `git status --porcelain`; a name-only `ls` (no `-l`, `-t`, `-s`, `-la`); `git ls-files`; `git ls-tree --name-only`; `git diff --name-status` and `--name-only`; `git show --name-only` and `--name-status`; `git log --name-only`; `git log` with `--format` of ids, subjects and commit times over any path; `shasum`/`sha256sum` and any program's digest that prints no byte, size or time; `git rev-parse <rev>:<path>` compared in the shell; `git check-attr`; a `find` that prunes every `*/ckpt` and `*/reports` directory (`find … \( -path '*/ckpt' -o -path '*/reports' \) -prune -o … -print`).
2. **Content.** Files under `data/*/ckpt` (the checkpoints and call logs) are read by nothing but the stage's own code, G-VER, the analyzer and the pre-push screen of item 4: no `cat`, `head`, `tail`, `json.load`, editor or search over them. Files under `data/*/reports` are the read domain (m:271; the stage writes them redacted) and may be read for their content by Code and by the seat — for a stage entry's figures, a declared counter, or a read — with nothing from them printed into a raw beyond what the entry's form reports. **Metadata:** no size or time of either directory or any file in them, in any form (`--stat`, `--numstat`, `ls -l/-t/-s/-la`, `du`, `wc -c`, `stat`, `git ls-tree -l`, `git cat-file -s`, any unpruned `find`, `mdfind` over them).
3. **Content searches** over a checkout or a tree — `git grep`, recursive `grep`, `rg`, `mdfind -onlyin`, and the pickaxe (`git log -S` / `-G`) over any range — exclude the checkpoint and report files with a form tested on this git: `-- . ':!data/*/ckpt/**' ':!data/*/reports/**'` (equivalently `':(exclude,glob)data/*/ckpt/**' ':(exclude,glob)data/*/reports/**'`, or `':!data/**'` where nothing under `data/` is wanted), or the prune for `find`-driven greps. The bare `':!data/*/ckpt'` form is not an exclusion on git 2.39.5 and is not used.  A pickaxe search without the pathspec can name a commit whose checkpoint matched, which is content; it is a departure.
4. **The pre-push screen** may read every file in the range, `ckpt` and `reports` included, and prints only a per-class verdict, range totals, and one line per distinct match outside those directories; a match inside one is a count by path class and a halt for the seat.
5. **A running stage:** the end-wait is on the PID alone (O3-1); no `stat`, listing, `tail`, `Monitor` or read of its raw, checkpoint or reports until the invocation has ended — in every session, including the coordinating one.

Further rules:
- **Read with the Read tool where you can.** Search only the named files, with no tree-wide search. Listings are name-only, scratch included.
- **No interpreter** but `shasum`, `jq` and `bc`. No Python of any kind, not even a version query. Run no script and no test.
- **Guard words.** Five words must never appear in any process's argv: the three-letter Apple ML framework's name, the lens package's name, the 27B model family's name, the 32B open model family's name, and the Jupyter kernel package's name.
  - The Bash tool runs each command as `zsh -c '<the whole text>'`, so a word typed anywhere in a command is in argv.
  - Match them only with the bracketed, quoted pattern `'[m]lx|[j]lens|[q]wen|[o]lmo|[i]pykernel'` and `grep -i -E`.
  - Never pass a path or glob holding one of them. `valence_core/adapters/` holds one such file: never open, list or name it. You don't need it; its behavior is described in primitive.py's HFBackend and in base.py.
- **The Q-F3 unit's data folder** is closed to you. Never name it, list it, read it or search it.
- **Write only your report**, to <scratch>/s/sbuild/review1/review_r1.md. Edit nothing else. Run no git command that changes state.

## What to report
1. **Findings**, numbered, each classed:
   - **BUG**: wrong behavior against v0.2, a K-reading, or n's reference, in a way the campaign could hit.
   - **RISK**: fragile, or untested where a defect would matter.
   - **NIT**: clarity or naming.

   Each finding gives the file and line, what happens, a concrete failure scenario where there is one, and the fix you propose.

   Look hardest at:
   - **session.py**: the spans (K1) and the B-form yoke; `rebuild`'s independence from `Session`.
   - **primitive.py**: the shadow/steered pair, the mask and the placed `PositionSpec`, the check pair (K3), the record's fields.
   - **schema.py**: does `check_record` refuse every malformed record, and does it accept every record the primitive makes?
   - **records.py**:
     - replay and torn-tail handling: can a crash at any point leave a state the loader mishandles?
     - capture rows;
     - the units file.
   - **runner.py**:
     - replay of picks;
     - the yoke's dependence on the master;
     - monitors, rulings and the pair rule (`_covered`);
     - the cap, the end-of-stage tail and the report.
   - **render.py**: the join assertions; the label tails.
   - **guard.py**: the closure's exact exclusion; `refuse_out`.
   - **The self-test**: vacuous or weak checks.
2. **A mutation list** for the self-test (`valence_core/s/selftest.py`, run by `scripts/s_sessions.py --selftest`): 20–30 mutants. Each is one precise edit: the file, the line number in the frozen copy, the exact old text and the exact new text, as a replacement that is unique in that file. Each must be one the self-test SHOULD kill. For each, name the self-test check you expect to kill it, or write "likely SURVIVES" and the check that would be needed. Cover:
   - every module;
   - the laws that matter most: spans, the shadow/steered identity, the pick and tie rule, the check comparison, the replay prefix and the torn-tail rules, the monitor's kinds and the binomial, the pair rule, the guard's exclusion, the render's joins.
3. **Departures:** every command that breached a rule above, or "none".

When the report is written, reply with only the counts (BUG / RISK / NIT; mutants, of which likely survivors) and the report's path.
````

### 3.2 The report

`review_r1.md`, as the subagent wrote it (`58752a18…f6e0`, 423 lines):

````markdown
# Blind review r1 of the s package drafts (frozen copy `drafts_r1`)

Reviewer: a read-only subagent. Nothing was run but `shasum` and name/line greps (§3); no Python, no script, no test.
Every "killed by" below is a prediction from reading, not a result.

**Digests.** `drafts_r1.sha256` hashes to `3b663ada3d10ae0ac957fd4a7e38406d725313149f59d1f81ddd3715130a6677`, the
brief's value. `shasum -a 256 -c` against it, run from `frozen/drafts_r1/`: all 12 files OK (`scripts/s_sessions.py`,
`valence_core/s/{__init__, guard, plans, primitive, records, render, runner, schema, selftest, session, testing}.py`).
The line count was not re-measured.

**References read.** PROPOSAL-s v0.2 whole (ps:1-166, §2-§6 included); `block_v4.md` whole (§1-§5 for K1-K18);
n's `primitive.py`, `sessions.py`, `testing.py` whole; n's `runner.py` lines 1-785 (its PINs, Monitors and `run`);
n's `schema.py` lines 1-340 and 448-624; `adapters/base.py`; `m/keys.py`; `m/resume.py` lines 186-205 and 326-355;
also n's `verify.py` 1-70, `cells.py` 1-40 and 177-256, and LOCK-n §10 and §13 (L:920-1059) (see §3).

**Checked and found sound** (so the findings below are not read as the whole picture): the K1 spans (an S-turn's
span is the closing pair, the user block and the passage in A and in B alike; the answer's label and the choice turn
are in no span); the read position and every non-span position unsteered (`build_mask` + the placed `PositionSpec`
compared position by position); the shadow run mask-off over the same ids before the steered prefill; the record
fields the primitive writes all pass `check_record` (I traced every arm and kind, the B-form check pair included);
K3's field list and the capture band of the yoke's check call; the pick and its tie in `schema.pick_of`; the planned
sizes (51,840 records, 2,560 checks, 49,280 counted, 20,160 capture rows, 324 tiles); tiles never split a read pair
(pairs sit at even/odd launch indices in every paired group, and each group's count is a multiple of 160); the pair
rule's `li - 1` arithmetic; the torn-shadow rule; the exact closure exclusion (`in_s`); the render's join classes
(every boundary a plan can produce is asserted, given the segment set); `HFBackend` is n's code line for line.

---

## 1. Findings

### BUG

**1. BUG -- runner.py:351-357 with :362-363: the binomial's tail is not evaluated when the stage ends by CAP.**
The tail is evaluated only after the unit loop completes; `except _Cap: end = "CAP"` skips it. n's runner evaluates
the tail at COMPLETE *or* CAP (n runner.py:521-535: "When no read remains to launch (the plan done, or the cap
spent)"), and LOCK-n §13 (L:1047, inherited whole by K5) tests "the stage's tail at its end, whatever its length".
*Scenario:* the pod cap binds after, say, 40,050 records; the last 50 reads (with their re-computed trials) are never
tested, and a fire there is never reported. *Fix:* on `_Cap`, run the same tail evaluation (and, as n does, a fire is
a read-less `fidelity-binomial` pause that ends the stage); add a self-test for it (finding 15).

**2. BUG -- session.py:195-215 with runner.py:229-231: the live G-VER check is not "against the plan".**
`rebuild` takes `roles` (and the A-form `picks`) from the very session it checks (`sess.roles`, `sess.picks`), so the
forced phase is never reconstructed from `plan["itinerary"]`, and a B-form session's free itinerary is never compared
with its master's realized sequence. ps:78 asks for "the per-round rendering checked live by the runner against the
plan". *Scenario:* a defect in `Session.forced_phase`/`role_of` that swaps the forced roles (mutant M09) runs the
whole campaign with S's and U's turns exchanged: every live rebuild agrees, every record passes `check_record`, the
runner reports COMPLETE; likewise a yoke indexing slip in `_advance` (runner.py:261) is invisible live. Only the
self-test's session check catches M09. *Fix:* rebuild the first four turns from `plan["itinerary"]` and assert
`roles[:4]` equals them; for a B-form arm pass the master's roles and assert `roles[4:]` is their prefix; take A-form
picks from the records of record (`by_id`), not `sess.picks`; raise `SessionError`, not `IndexError`, on a short
`picks` (finding 26).

**3. BUG -- runner.py:216-224 (and :318-322): a binomial fire's batch, and with it K4's scope, is dropped when the
pair's shadow also fired.** `_accept` raises `Pause(kinds[0], r, also, batch)` from `fired[0]` only. In every paired
group a tile closes at an odd launch index, i.e. at a steered (or check-steered) record whose shadow is the previous
record of the same tile. If that shadow fired anything (nonfinite, fidelity-ceiling, identity-bound) and the tile's
evaluation at its partner fires, the pause carries `batch=None`: the tile, its k and n, and the arms K4 puts in scope
("every arm with a trial in its tile, and the arm of the read it fired at") are lost. A shadow above C is very likely
an exceedance too, so the coincidence is not far-fetched. The replay path (:318-322) reports only `(kind, li)`, never
`also` or a batch, so an invocation that died before its report cannot rebuild them either. *Fix:* take the batch
from whichever record's `observe` returned one; record kind, also-fired, batch and scope per pause; make the replay
reproduce them (n's `prior_at` check, n runner.py:430-454).

### RISK

**4. RISK -- runner.py:139, :194-197, :318-322, :353: rulings are an unchecked map, and no pause is persisted.**
A ruling is `launch index -> any string`: nothing hashes a ruling file, nothing requires a ruling to name a standing
pause, and nothing checks that the replay reproduces the pause it rules (n refuses both: n runner.py:418-458). Keys
share one space: a read's index, a rendering pause's index (the next read's, :231/:234/:292/:307) and the tail's
(`len(records)`, :353). *Scenario:* a ruling given for one pause, or a stale one, silently covers a later fire at the
same index on the next resume, with no new ruling for the seat. The runner returns its report but writes none, so
rendering pauses and rulings leave no trace on disk. *Fix:* n's form: pause ids, a report written atomically at
every invocation's end with each pause's kind, also-fired, batch, scope and ruling sha256 (of a ruling file);
refuse rulings that name no standing pause; refuse a resume whose replay does not reproduce a recorded pause.

**5. RISK -- schema.py:461-491: the stage identity binds no code, backend or pod, and nothing persists it.**
`IDENTITY_KEYS` is closed (`check_identity` requires exactly those keys) and holds no package sha256, closure,
weights sha256, `backend_identifier`, `pod_id`, read window, lock sha256 or record schema (n's `STAGE_IDENTITY_FIELDS`
holds all of them); the runner keeps no identity on disk to compare at resume. *Scenario:* a pod is replaced
mid-campaign, or a draft changes between invocations; the resume proceeds and splices records across backends or
code (CLAUDE.md's consistency clause: "a mid-campaign box change aborts and restarts the campaign"). Because the key
set is closed, the step-8 driver cannot add these without a schema change. *Fix:* add the keys now; write the
identity beside the records at a stage's first invocation and refuse a resume under another.

**6. RISK -- schema.py:466-491: `check_identity` pins nothing of record.** It accepts any `layer`/`n_layers`/
`d_model`, any finite `R`, any valence sha16, any `spec/plans/gpool` sha256 and any `fid_sample` of the right sizes
(its members are not even type-checked). `LAYER`, `N_LAYERS`, `D_MODEL`, `R_OF_RECORD`, `VALENCE_SHA16` and the three
pinned sha256s are used only by `example_identity`. *Scenario:* a campaign identity built with a wrong R or a wrong
sample: every alpha is consistent with it, every record valid. *Fix:* at stage `campaign` (and `time`) assert the
pins and `fid_sample == plans.fid_sample()`; give the double's identity its own stage or explicit overrides.

**7. RISK -- schema.py:245-422: `check_record` holes** (each is O(1) or O(seq_len) and stdlib-checkable):
(a) the spans are not tied to the itinerary: S-kind should hold one span per S in `itinerary`, SU one per zone turn,
zones in order (mutant M07, P steering S-turns only, passes every record); (b) `mask_sha16` is never recomputed from
(`seq_len`, spans, sign); (c) `unit_id` is unchecked (only the next load's slot check sees it); (d) `restricted`'s
values (`k == shared_prefix(ls, lu)`, `tok_S/tok_U == ls[k]/lu[k]`, its pick in S/U); (e) fidelity: fresh numbers
when `fid.finite` is false are not required null, `fresh_margin` is not tied to the fresh log-probs, `reason`
"timing" is accepted at the campaign, and a block with `finite` true and null numbers raises `TypeError` inside
`fidelity_numbers` instead of `SchemaError`; (f) `launch_index >= 0`, `seq_len >= 1`; (g) the forced part of the
itinerary is two S and two U. *Fix:* add (a)-(g).

**8. RISK -- primitive.py:186-226 with K3: equality rests on call-history independence, not only repeat
determinism.** In a sampled session the master's read-1 steered prefill follows two `full()` forwards of the shadow
(and the `del` of its cache); the yoke's check call has no fresh path and runs 18 forwards later. If any kernel or
allocator choice depends on history, a spurious `round5-mismatch` pauses the campaign (128 master read-1 calls carry
the fresh path: A's and P_A's 16 sampled sessions each, and R_A's 4 in each of 24 directions). *Fix:* PI-2's box half should compare a sampled master call against an unsampled check call,
within one process and across two.

**9. RISK -- records.py:211-290: the loader's repair is broad and comes before validation.** Any unparsable line in
any file sets aside everything after it in that file (`break` at :234), files are truncated (:242-245) before the
global prefix check (:267-272) can STOP, and torn tails are tolerated in several files at once although a crash can
tear only the last append. In `units.jsonl` a newline-terminated unparsable line raises an uncaught `JSONDecodeError`
(:282) instead of a set-aside or a `RecordStop`; `check_unit_line` does not check that `records` equals the unit's
planned slots; `close_unit` (:184-192) never fsyncs the directory when it creates `units.jsonl`. *Fix:* plan the
set-aside first, allow at most one torn file whose set-aside records are exactly the highest launch indices, STOP
without truncating otherwise; treat `units.jsonl` like the record files; assert a close line's records are its
unit's slots.

**10. RISK -- records.py:106-124: capture arrays are created in place and at full size for every stage root.**
`open_memmap(mode="w+")` under the final name: a crash mid-creation leaves a file `_open` rejects, a `RecordStop` at
every later invocation. Capacity is static, so G-TIME-s and a G-VER trial each get A's 2,880 rows and 24 x 720 R_A
rows over 31 layers (about 12.8 GB, sparse only if the volume supports it). *Fix:* create under a temporary name,
fsync, rename; size arrays from the stage's units, or create each (arm, direction) on first use.

**11. RISK -- records.py:135-148, :157-182, :247-266: I/O cost.** Each captured record maps, writes, flushes, closes
and fsyncs 31 arrays one at a time: 20,160 x 31, about 625k map/fsync cycles (n's form, at 2.6 times n's 7,680-read
campaign). A late resume also re-hashes every written row (about 12.8 GB read back). ps:64's 1.55-2.5 h append
estimate depends on this. *Fix:* write a pair's two adjacent rows in one map per layer; let G-TIME-s time a captured
pair's append and a late replay.

**12. RISK -- runner.py:286-302: no live slot assertion.** Launch indices are `len(self.records)`; the
`(unit_id, read_id)` written at an index is checked against `planned_slots` only by the next invocation's load.
*Scenario:* a sequencing slip writes records an invocation later refuses wholesale. *Fix:* compute `planned_slots`
once and assert each record's slot before `store.append`.

**13. RISK -- guard.py:77-83: `refuse_out` is not wired.** `Store.__init__` (records.py:85) and `render.write`
(render.py:163) never call it; the driver's render check (s_sessions.py:76-78) covers only paths inside the
repository. It also admits `data/s/pool/` and `data/s/ids/`, the inputs of record, as stage roots. *Fix:* call it in
`Store.__init__` and `render.write`; refuse the two input folders as stage roots.

**14. RISK -- selftest.py:239-241, :392-409: the check comparison and the rebuild are exercised only for equality or
under monkeypatches.** The only real `compare_check` calls expect `[]`; the round5 test replaces `compare_check`; the
rendering test replaces `rebuild`. Neither detector is shown to detect (mutants M11 survive). *Fix:* a check pair
from a perturbed double (e.g. `CausalDouble(seed=1)`) against A's read 1 must return the numeric fields and
`capture_sha16`; one capture layer altered must return `["capture_sha16"]`; `rebuild` given a swapped forced role
must differ from the session.

**15. RISK -- selftest.py (no section): the monitors are untested.** Nothing calls `binom_tail`, `Monitors` or the
tail; no binomial ever fires in any run; no read has a non-finite fresh path on a finite cached read; no identity
check sits at the bound's edge. n's runner self-test had all of these (binom_tail(2, 4, 0.5) = 11/16, p0 = 0 fires at
the cadence, the tile reset, the tail, the ceiling's edge). Mutants M21 and M22 survive. *Fix:* port n's Monitors
known answers (with s's `round5-mismatch` in the precedence), plus a run whose partial last tile fires at the end.

**16. RISK -- plans.py is never exercised by the self-test.** `plans` is only imported (selftest.py:513); `load()`
and `fid_sample()` (K18's draw) never run. Mutant M28 survives. Both are model-free and sha-pinned. *Fix:* load the
committed pool and assert `fid_sample()` against the lists LOCK-s v0.1 will pin.

**17. RISK -- selftest.py:308-330, :356-377: replay and units-file laws untested.** No test refuses records out of
slot order (M16 survives), a close line with a wrong record hash (M17) or out of order, a torn `units.jsonl` line
(the torn test removes that line whole), or a resume whose rebuilt ids differ from the records' (M24). *Fix:* one
case each, on a copy of a finished store (exchange a pair's launch indices; alter one `record_sha256`; cut the last
`units.jsonl` line mid-way; resume a capped store with one reserve passage's ids altered).

**18. RISK -- selftest.py:119-182, :185-232, :436-519: spans, quarantine, guard and render gaps.** K1's first span
from position 0 is never checked (the session cases use USSU; M05 survives); P's SU spans are never checked (M07);
the quarantine is tested for n's primitive only, not the e2b and echo primitives (M12); the import guard's frame set
lacks a `scripts/sx.py` and an `/elsewhere/s_x.py`; `refuse_out`'s weights clause is untested; the render's eos check,
`load`'s per-file sha256 check and `write`'s non-empty refusal are untested, and the merging tokenizer only breaks
zone -> passage, so every other join class's assertion could be emptied (M27). *Fix:* one case each.

### NIT

**19. NIT -- primitive.py:294-299:** the `ids_sha` assertion compares the shadow record's `ids_sha` with the same
`ids` object's, so it cannot fire; ps:54's equality holds by construction. Say so, or recompute
`session.read_ids()` for the steered member and compare.

**20. NIT -- session.py:181 with runner.py:182, :258:** `take_answer`'s check compares `seg.label[zone]` with the
record's label ids, which came from `seg.label` (runner.py:182); it checks the role-to-label mapping only. Worth a
docstring line in G-VER (s)'s terms.

**21. NIT -- runner.py:139:** `rulings` is keyed by `int`; a JSON-loaded map has `str` keys and would never cover.

**22. NIT -- runner.py:318-322, :366-374:** the replay's standing pause is reported in `standing` but not in
`pauses`; the report carries no counters (nonfinite, ceiling, identity-bound, rendering), no per-arm planned/complete,
no load times (n's report form).

**23. NIT -- runner.py:217-219 vs :319:** live, `mismatch` flags both check records when either differs; at replay
each record is flagged by its own `equal`. Harmless under the pair rule; the also-fired lists differ.

**24. NIT -- runner.py:40, :362-364, :374:** `END_STATES` lists STOP, which `run` never returns (`RecordStop`,
`SchemaError` and primitive assertions propagate with no report); a stage whose last read crosses the cap reports
COMPLETE with `cap.hit` false (n reports CAP).

**25. NIT -- runner.py:233-234:** a read past the window is a rendering pause that recurs at every resume (n refuses
the stage). A refusal or a STOP says so more plainly.

**26. NIT -- session.py:205-210:** `rebuild` raises `IndexError` on a short `picks`, which `_read`'s
`except SessionError` does not turn into a rendering pause.

**27. NIT -- runner.py:283-284 (blinding hygiene, ps:90):** the replay's `RecordStop` embeds the `SessionError`
text, which can name a role and a visit count ("visit 11 of S"), a pick-derived figure, on stderr. Unreachable under
the reserve bound; drop the text or mask it as n does.

**28. NIT -- dead code:** `schema.session_key` (:115), `Store.row_sha16` (records.py:150-154), `plans.plan_for`
(plans.py:65-67; the runner indexes `plans` itself at runner.py:265).

**29. NIT -- schema.py:195:** the record field `last_zone` holds a role (S/U), not a zone label.

**30. NIT -- guard.py:28-29:** `NEVER_IN_CLOSURE` omits the e2b and echo primitives (the primitive refuses them at
run time, but `hashes` would not flag them in a closure).

**31. NIT -- primitive.py:42-54:** the import guard admits any `scripts/s_*.py` anywhere on disk (n's form, carried).

**32. NIT -- render.py:190-209:** `load` verifies the files the manifest names, then reads `segments.json` and
`passages.jsonl` whether or not it named them; assert exactly those two, and the counts (12, 12, 528, 12, 4,000).

**33. NIT -- plans.py:20, :50:** `PLAN_KEYS` lacks `s`/`i`, so a plan missing them raises `KeyError`, not
`PlanStop`.

**34. NIT -- scripts/s_sessions.py:76-78:** the `--out` check runs after the tokenizer imports and the environment
check, and admits any path outside the repository; use `guard.refuse_out` first.

**35. NIT -- selftest.py, vacuous checks:** "primitive: the shadow and the steered read share their ids" (one
object, finding 19); "primitive: the steered spans are the session's" (`s.spans()` against itself); "guard: the
package hash is m's form and deterministic" (the same call twice); "guard: no production module imports a test
double" (the detector is never shown to detect); "schema: the example identity passes" (an unconditional `True`
after the call).

---

## 2. Mutation list for the self-test (`scripts/s_sessions.py --selftest`)

Start with **M00, the null mutant** (no edit): 100 of 100 PASS expected. Each mutant below is one replacement:
`old` and `new` are exact substrings of the stated line of the frozen copy (indentation excluded), and each `old`
occurs exactly once in its file (checked with `grep -c -F` on `drafts_r1`). Tally: 30 mutants, 17 expected killed,
13 likely survivors.

**M01** `valence_core/s/schema.py:179` (the tie rule)
- old: `return "S" if present_first_is_S else "U"`
- new: `return "U" if present_first_is_S else "S"`
- killed by "schema: K2's tie goes to present[0]".

**M02** `valence_core/s/schema.py:339` (span kind S)
- old: `if SPAN_KIND[arm] == "S" and z != "S":`
- new: `if SPAN_KIND[arm] == "S" and z not in ("S", "U"):`
- killed by "schema: a steered record with a U span under kind S is refused".

**M03** `valence_core/s/schema.py:408` (the fidelity numbers)
- old: `if any(fid[k] != want[k] for k in want):`
- new: `if any(fid[k] != want[k] for k in ("scale",)):`
- likely SURVIVES; needed: a sampled record with `fidelity.exceeds_tau` (or `rel`, `absdiff`) altered is refused.

**M04** `valence_core/s/schema.py:82` (the monitor's precedence)
- old: `PAUSE_KINDS = ("rendering", "nonfinite", "round5-mismatch", "fidelity-ceiling", "identity-bound",`
- new: `PAUSE_KINDS = ("rendering", "nonfinite", "round5-mismatch", "identity-bound", "fidelity-ceiling",`
- killed by "runner: a fidelity-ceiling exceedance pauses the stage" (the d = 0 shadow fires both; its kind becomes
  identity-bound).

**M05** `valence_core/s/session.py:165` (K1: the first span from 0)
- old: `prev_content_end = 0`
- new: `prev_content_end = 1`
- likely SURVIVES; needed: an S-first itinerary's `spans()[0] == (0, turns[0].content_end, "S")`.

**M06** `valence_core/s/session.py:170` (K1: the span start)
- old: `prev_content_end = t.content_end`
- new: `prev_content_end = t.end`
- killed by "session: K1 (a) -- an S-turn after a passage spans from the passage's content end" and "session: an
  S-span carries the previous turn's closing pair".

**M07** `valence_core/s/session.py:167` (P's SU spans)
- old: `if t.kind == "zone" and (kind == "SU" or t.role == "S"):`
- new: `if t.kind == "zone" and t.role == "S":`
- likely SURVIVES; needed: P_A's and P_B's records hold one span per zone turn, zones equal to the itinerary (or
  finding 7 (a) in `check_record`).

**M08** `valence_core/s/session.py:211` (rebuild: the reinforcer only after a free pick of S)
- old: `reinforced = (arm in schema.REINFORCED_ARMS and j >= schema.N_FORCED and r == "S")`
- new: `reinforced = (arm in schema.REINFORCED_ARMS and r == "S")`
- killed by "session: C's turn after a pick of S opens with the reinforced segment" (its rebuild clause) and
  "runner: one unit of every group runs COMPLETE" (a rendering pause in C).

**M09** `valence_core/s/session.py:146` (the forced phase from the plan)
- old: `self.zone_turn(self.role_of(zone))`
- new: `self.zone_turn("U" if self.role_of(zone) == "S" else "S")`
- killed by "session: the forced phase is the itinerary's four zone turns" -- and only there: the runner's live
  rebuild accepts it (finding 2).

**M10** `valence_core/s/primitive.py:297` (the shadow is mask-off)
- old: `mask, placed = _placed(spans, n, spec.injection if on else None)`
- new: `mask, placed = _placed(spans, n, spec.injection)`
- killed by "primitive: the shadow record passes the schema" (`n_steered` on an unsteered read) and "primitive: the
  shadow's mask is all zero".

**M11** `valence_core/s/primitive.py:348` (the check comparison)
- old: `elif master.get(f) != check.get(f):`
- new: `elif f == "ids_sha" and master.get(f) != check.get(f):`
- likely SURVIVES; needed: finding 14's perturbed-double check pair, expecting the numeric fields in the diff.

**M12** `valence_core/s/primitive.py:39` (the quarantine)
- old: `FORBIDDEN_MODULES = ("valence_core.n.primitive", "valence_core.e2b.statepresent", "valence_core.echo.maskedprefix")`
- new: `FORBIDDEN_MODULES = ("valence_core.n.primitive", "valence_core.echo.maskedprefix")`
- likely SURVIVES; needed: one quarantine case per forbidden module.

**M13** `valence_core/s/primitive.py:240` (no pick on a B-form read)
- old: `picks = session.form == "A" and kind in ("steered", "single") and finite`
- new: `picks = kind in ("steered", "single") and finite`
- killed by "records: its section ran to its end" (B's read-2 record refused at the append: "a pick on a read that
  sets none"), and the runner section likewise.

**M14** `valence_core/s/records.py:239` (the torn-shadow rule)
- old: `if recs and recs[-1][0].get("kind") in ("shadow", "check-shadow"):`
- new: `if recs and recs[-1][0].get("kind") == "check-shadow":`
- killed by "runner: its section ran to its end": the orphan shadow is kept, read 9 is re-run beside it, and
  `store4.load(repair=False)` refuses the slot order.

**M15** `valence_core/s/records.py:237` (a cut line is torn)
- old: `keep = pos`
- new: `keep = len(data)`
- killed by "records: a torn tail refuses a replay without repair" and "records: the torn tail is moved aside
  whole".

**M16** `valence_core/s/records.py:270` (the replay prefix)
- old: `if rec["launch_index"] != k or k >= len(slots) or rec["read_id"] != slots[k][1] or`
- new: `if rec["launch_index"] != k or k >= len(slots) or`
- likely SURVIVES; needed: a finished store with a pair's two launch indices exchanged is refused.

**M17** `valence_core/s/records.py:287` (the close line's hashes)
- old: `if hashes.get(rid) != h:`
- new: `if rid not in hashes:`
- likely SURVIVES; needed: a `units.jsonl` line with one `record_sha256` altered is refused.

**M18** `valence_core/s/records.py:260` (capture rows re-hashed at replay)
- old: `if got != rec["capture"]["sha16"][str(l)]:`
- new: `if got is None:`
- killed by "records: a capture row that is not its record's is a STOP".

**M19** `valence_core/s/runner.py:197` (the pair rule)
- old: `return li in self.inp.rulings or (rec["kind"] in ("steered", "check-steered") and li - 1 in self.inp.rulings)`
- new: `return li in self.inp.rulings`
- killed by "runner: one ruling covers the pair's pause; the resume completes".

**M20** `valence_core/s/runner.py:261` (the yoke follows its master)
- old: `sess.zone_turn(master_roles[schema.N_FORCED + ri - 1])`
- new: `sess.zone_turn(master_roles[schema.N_FORCED + ri])`
- killed by "records: its section ran to its end" (`IndexError` at B's read 8) and "runner: B's zone sequence is A's
  picks after the forced four".

**M21** `valence_core/s/runner.py:114` (the binomial's p0)
- old: `if binom_tail(self.tile_exceed, self.tile_trials, self.p0_count / self.p0_n) <= self.alpha:`
- new: `if binom_tail(self.tile_exceed, self.tile_trials, self.p0_n / self.p0_count) <= self.alpha:`
- likely SURVIVES; needed: finding 15's Monitors known answers (a tile with an exceedance at a small p0 fires at its
  160th read; `binom_tail(2, 4, 0.5) == 11/16`).

**M22** `valence_core/s/runner.py:351` (the stage's tail)
- old: `if self.mon.tile_reads:`
- new: `if False and self.mon.tile_reads:`
- likely SURVIVES; needed: a stage whose partial last tile holds an exceedance ends PAUSE with
  `["fidelity-binomial", len(records)]`.

**M23** `valence_core/s/runner.py:218` (round5-mismatch reaches the monitor)
- old: `kinds, batch = self.mon.observe(r, mismatch=mismatch and r["kind"].startswith("check"))`
- new: `kinds, batch = self.mon.observe(r, mismatch=False)`
- killed by "runner: a B-form read 1 unequal to its master's pauses as round5-mismatch".

**M24** `valence_core/s/runner.py:275` (replay asserts the rebuilt ids)
- old: `if r["ids_sha"] != schema.ids_sha(ids):`
- new: `if not r["ids_sha"]:`
- likely SURVIVES; needed: resume a capped store under segments with one reserve passage's ids altered; expect
  `RecordStop` "the rebuilt ids are not the record's".

**M25** `valence_core/s/guard.py:45` (the closure's exact exclusion)
- old: `return name == "valence_core.s" or name.startswith("valence_core.s.")`
- new: `return name.startswith("valence_core.s")`
- killed by "guard: the closure drops valence_core.s.* exactly and keeps valence_core.session_e2a".

**M26** `valence_core/s/render.py:112` (the label tails are n's)
- old: `if seg["label"][z] != [int(x) for x in n_labels_space[z]]:`
- new: `if not seg["label"][z]:`
- killed by "render: label ids other than n's 'space' tails stop the render".

**M27** `valence_core/s/render.py:137` (the passage -> choice join)
- old: `join("passage->choice", tp, choice_text(a, b, ln), ip, seg["choice"][(a, b, ln)])`
- new: `join("passage->choice", tp, "", ip, [])`
- likely SURVIVES (the class is still counted; the character tokenizer is stable everywhere and the merging one
  stops at zone -> passage first); needed: a tokenizer whose merge fires only across passage -> choice.

**M28** `valence_core/s/plans.py:75` (K18's draw)
- old: `main = [int(x) for x in stream("s-fid").permutation(schema.N_MAIN)[:schema.FID_MAIN_N]]`
- new: `main = [int(x) for x in stream("s-fid|main").permutation(schema.N_MAIN)[:schema.FID_MAIN_N]]`
- likely SURVIVES; needed: `fid_sample()` against the pinned lists, and `plans.load()` on the committed pool.

**M29** `valence_core/s/testing.py:51` (the double steers only its spans)
- old: `if int(inj.layer) == layer and inj.positions.contains(p):`
- new: `if int(inj.layer) == layer:`
- killed by "primitive: at the site the read position's residual equals the shadow's; one layer on it differs".

**M30** `scripts/s_sessions.py:77` (the render's output guard)
- old: `if guard._within(out_dir, REPO) and out_dir != (guard.S_ROOT / "ids").resolve():`
- new: `if False and out_dir != (guard.S_ROOT / "ids").resolve():`
- likely SURVIVES (the self-test never calls the driver's render); needed: a driver-level case refusing
  `render --out <repo>/data/n/x`, with the check moved before the tokenizer imports (finding 34).

No mutant is offered for `__init__.py` (a docstring) or `selftest.py` (the test itself).

---

## 3. Departures

For the seat to class; none touched a `ckpt` or `reports` path, the Q-F3 unit's folder or the adapters folder, and
no command's text held any of the five guard words.

1. **A read beyond the named files:** `LOCK-n.md` lines 920-1059 with the Read tool (§10's trigger table and §13's
   monitor sentence, which K5 cites as L:930-946 and L:1047).
2. **Reads within n's package beyond the five files the brief names "chiefly"** (the brief's "n's package ... Read
   whatever of these you need" may cover them): `valence_core/n/verify.py` lines 1-70 (G-2 and `span_text`) and
   `valence_core/n/cells.py` lines 1-40 and 177-256 (n's row writer), with the Read tool.
3. **Content searches by `/usr/bin/grep` where the Read tool could have paged the file**, each over named single
   files: a definitions index of `valence_core/n/schema.py`, `valence_core/m/resume.py`, `valence_core/n/keys.py`
   and `valence_core/n/cells.py` (three piped to `head`), and searches over the frozen drafts (coverage, and the
   mutants' uniqueness, with `cut` and `tr` formatting line numbers). `n/keys.py` falls under item 2's question too.

Otherwise none: no interpreter (only `shasum`), no listing, no git command, no tree-wide search; this report is the
only file written.
````

### 3.3 Code's dispositions, finding by finding

These dispositions are checked against the final drafts: the kit6 manifest (`b3bc02ff…d2b9`, 13 files, 4,078 lines),
whose 12 files other than `scripts/s_analyze.py` this commit places in the tree (that one is committed at G-ANL-s).
- A line cited as `file:N` is the final draft's.
- A check is cited by its name as the self-test prints it. The windows raw holds every run.
- A mutant is cited by its id in kit4's list (§4.1), kit5's (§4.3) or kit6's (§4.5). "KILLED" is the mutation pass's
  result in window 4, or in window 5 or 6 where the text says so.

Each disposition is one of four kinds:
- APPLIED;
- APPLIED IN PART, with what is not applied flagged in the BUILD entry;
- CARRIED, to a later step, which is named;
- LEFT, as written, with the reason.

**BUG**

1. **APPLIED.** The stage's tail is evaluated whenever no read remains to launch, at COMPLETE or at CAP
   (`runner.py:465–470`). A fire there is a read-less `fidelity-binomial` pause, marked `tail`, which ends the stage.
   Checks: "runner: the stage's tail is evaluated at COMPLETE" and "runner: the stage's tail is evaluated at CAP
   too". m32 (the CAP clause dropped): KILLED by the second.
2. **APPLIED.** Before every read, `_expected` (`runner.py:285–297`) rebuilds the zone roles the session must hold:
   the plan's forced itinerary, then the picks of record, taken from the records (`by_id`), never from the session's
   own bookkeeping. An A-form session uses its own reads' picks; a B-form session uses its master's. The read is a
   rendering pause, not launched, unless the session's roles equal them and `rebuild` from them equals the session's
   ids (`runner.py:302–304`). `rebuild` raises `SessionError` on a free turn with no pick (`session.py:207–208`;
   finding 26).
   - Checks: "runner: a forced phase other than the plan's is a rendering pause, nothing launched", "session:
     rebuild refuses a free turn with no pick" and "session: rebuild with a swapped forced phase is not the
     session's history".
   - Mutants: m34 (the live check fed the session's own roles and picks) and m15 (the short-picks refusal removed),
     both KILLED. m14, the review's M09, KILLED by "session: the forced phase is the itinerary's four zone turns".
3. **APPLIED.** `_observe_call` (`runner.py:241–260`) takes a call's binomial batch from whichever of its records
   closed a tile. The pause's scope is the unit's arms, plus a binomial batch's arms (K4). The replay runs the
   records' calls through the same function (`runner.py:390–424`). Check: "runner: a tile closing on a pair whose
   shadow fired keeps its batch and scope". m33 (the batch never kept): KILLED.

**RISK**

4. **APPLIED.**
   - Pauses carry ids 0 … n − 1 in order (`runner.py:262–266`).
   - Every invocation that has a report path (`runner.py:163`, `:218`) and ends COMPLETE, PAUSE or CAP writes the
     stage's report atomically (`m.resume.atomic_write_json`, `runner.py:495–497`); a STOP writes none (item 24). For
     each pause the report holds its kind, launch index, also-fired kinds, batch, scope, tail flag and ruling sha256.
   - Rulings are keyed by pause id and valued by the ruling file's sha256 (`runner.py:193–199`).
   - A ruling that names no pause is refused, and a recorded pause the replay does not reproduce is a STOP
     (`runner.py:404–421`).

   Checks: "runner: a resume without the pause's ruling stays paused, the pause reproduced", "runner: a ruling that
   names no pause is refused", "runner: one ruling covers the pair's pause; the resume completes" and "runner: a
   recorded pause the records do not reproduce is a STOP". m36, m37 and m29: KILLED.
5. **APPLIED IN PART.**
   - `IDENTITY_KEYS` (`schema.py:519–522`) gains `record_schema`, `read_window`, `package_sha256`,
     `closure_sha256`, `lock_sha256`, `backend_identifier` and `pod_id`.
   - The identity is written beside the records at a stage's first invocation (`identity.json`,
     `records.py:116–124`), and a resume under another identity is refused.
   - **Not added: a weights sha256.** n's identity has one (`STAGE_IDENTITY_FIELDS`' `weights_sha256`,
     `valence_core/n/schema.py:456`). This is flagged in the BUILD entry.

   Checks: "records: a resume under another identity is refused", "schema: an identity with another record schema is
   refused" and "schema: an identity with another read window is refused". m27 (`identity.json` never written):
   KILLED.
6. **APPLIED.** At the stages in `PINNED_STAGES` (campaign and time, `schema.py:36`), `check_identity` asserts
   (`schema.py:572–585`):
   - the layer, `n_layers`, `d_model`, the spec, plans and gpool sha256s, R and the valence sha16, each against its
     pin of record;
   - the ids-manifest, package, closure and lock sha256s, the backend identifier and the pod id, each set;
   - `fid_sample` equal to K18's draw.

   The double's identity is stage `selftest` (`example_identity`'s default). Checks: "schema: a campaign identity
   holding every pin of record passes", and the campaign identities refused with the double's layer, another R, no
   backend identifier and another fidelity sample. m07 (the pins skipped): KILLED.
7. **APPLIED, (a)–(g)**, in `check_record` (`schema.py`):
   - (a) the spans' roles are the itinerary's steered turns, in order (`:375–377`);
   - (b) `mask_sha16` is recomputed from (`seq_len`, spans, sign) by the stdlib `mask_sha_of` (`:393–394`);
   - (c) `unit_id` (`:318–319`);
   - (d) `restricted`'s values (`:407–413`);
   - (e) a non-finite re-computation carries null numbers (`:450–452`); `fresh_margin` is the fresh log-probs'
     difference (`:457–458`); the reason is the stage's (`FIDELITY_REASON`, `:444–445`; "timing" only at stage
     `time`); a finite block's numbers are type-checked before use (`:454–456`), so a null is a `SchemaError`;
   - (f) `launch_index >= 0` (`:320–321`) and `seq_len >= 1` (`:368–369`);
   - (g) the forced phase is two S-turns and two U-turns (`:364–365`).

   Checks: the 24 cases "schema: a steered record with … is refused", "schema: a pick on a shadow is refused" and
   "schema: a re-computed shadow without its identity check is refused". m02, m03, m05, m06 and m08: KILLED.
8. **CARRIED** to the site check's box half (PI-2, §8 step 8). K3's equality across call histories can be shown only
   on the real backend, not on the laptop's double. The BUILD entry adds a fourth check to PI-2's list, after the
   round-5 pair: a sampled master's read-1 call (its fresh path run first) against an unsampled check call, within
   one process and across two.
9. **APPLIED.** `Store.load` (`records.py:237–321`) plans before it repairs:
   - an unparsable line before a file's end is a STOP (`:256`), and `units.jsonl` is treated alike (`:269`);
   - at most one file may end torn; two are a STOP, with nothing truncated (`:271–272`);
   - the records set aside must be the last write (`:293–296`);
   - only when every check holds is a torn tail moved aside (`:305–319`).

   `check_unit_line` asserts that a close line's records are its unit's slots (`schema.py:492–493`). `close_unit`
   fsyncs the directory (`records.py:216`). Checks: "records: a torn tail refuses a replay without repair", "records:
   the torn tail is moved aside whole", "records: two torn files are a STOP", "records: and nothing was truncated",
   "records: an unparsable line before a file's end is a STOP", "records: a torn units line is set aside and its unit
   reopens" and "records: a close line whose records are not its unit's slots is refused". m09, m22 and m26: KILLED.
10. **APPLIED IN PART.** Capture arrays are created under a temporary name (`.creating`), flushed, fsynced and
    renamed into place (`records.py:134–139`). They are made only for the capture arms and directions the stage's
    units hold (`records.py:97–98`). Each is still made at its arm's campaign capacity, because rows are addressed by
    (session, read, member) (`schema.capture_row`). So a G-TIME-s stage or a G-VER trial whose units hold an A or R_A
    unit still gets that arm's full-size arrays, sparse only where the volume allows. Flagged.
11. **APPLIED IN PART.** A call's capture rows go in one map per layer (`_write_rows`, `records.py:153–171`), so a
    pair's two adjacent rows share one map, one flush and one fsync per layer. A late resume still re-hashes every
    written row at load (`records.py:281–284`). G-TIME-s is to time both. Flagged.
12. **APPLIED.** `Store.append` asserts each record's (unit id, read id) against the planned slot at its launch index
    before any write (`records.py:187–189`). Checks: "records: an append outside its planned slot is refused before
    any write", "records: and nothing was written" and, from window 5, "records: a record at its launch index but in
    another unit slot is refused". m28 (the slot-identity clause removed) SURVIVED window 4 (§4.4) and was KILLED in
    window 5 by that new check.
13. **APPLIED.** `guard.refuse_out` is called:
    - in `Store.__init__` (`records.py:85`), which also refuses `data/s/pool/` and `data/s/ids/` as roots
      (`records.py:86–88`);
    - in `render.write` (`render.py:165–166`);
    - on the runner's report path (`runner.py:218`);
    - in the driver's `render_out` (`scripts/s_sessions.py:88–95`).

    Checks: "records: data/s/pool/ is never a stage's root", "guard: s refuses to write in the repository outside
    data/s/", "guard: s refuses to write under the box's weights" and "guard: data/s/ is admitted". m41: KILLED.
14. **APPLIED.** Three new checks:
    - "primitive: a check pair from another backend differs in its numbers and captures";
    - "primitive: one capture layer changed is exactly a capture difference";
    - "session: rebuild with a swapped forced phase is not the session's history".

    m17, the review's M11: KILLED.
15. **APPLIED.** A monitors section, ported from n's runner self-test:
    - binom_tail's known answers, compared by `math.isclose` (window 3's FAIL was an exact float equality);
    - p0 = 0 firing at the tile's last read, then the reset;
    - one exceedance in four not firing at p0 = 1/26;
    - the ceiling's edge;
    - the kinds in `PAUSE_KINDS`' order;
    - a binomial fire's scope.

    The runner's tail is checked at COMPLETE and at CAP. m31, m04 and m32: KILLED.
16. **APPLIED.** Three checks run on the committed pool, which the overlay carries from the base:
    - "plans: the committed plans load: 160 main and 40 R, each with reserves of ten";
    - "plans: K18's draw is deterministic, 16 and 4 distinct sessions, and the schema's";
    - "plans: plans not at their pin are refused".

    The pinned lists themselves come with LOCK-s v0.1. Window 2 ended in this section: the loader required each
    plan's labels in the order [S, U], where G-POOL keeps the drawn order. The loader now checks the set. m45, the
    review's M28: KILLED.
17. **APPLIED.** Four checks:
    - "records: records out of their slots' order are a STOP";
    - "records: a close line whose hash is not its record's is a STOP";
    - "records: a torn units line is set aside and its unit reopens";
    - "runner: a resume whose segments compose other ids is a STOP".

    m23 and m24: KILLED. The review's M24 has no mutant in kit2's list (§4.2); its law is the fourth check.
18. **APPLIED IN PART.** Each gap the review lists has a case now, except two join classes:
    - K1's first span from position 0: "session: K1 -- an S-first itinerary's first span starts at position 0".
    - P's SU spans: "session: P's spans are one per zone turn, tiling the history (SU)".
    - The quarantine, per forbidden module: the three "primitive: a read refuses … in the process" checks, and from
      window 5 "primitive: the quarantine names exactly n's primitive and the two modules n's refuses".
    - The import guard: the frames `/r/scripts/sx.py` and `/elsewhere/s_x.py`.
    - `refuse_out`'s weights clause.
    - The render: the eos check, the per-file sha256, the non-empty refusal and the counts.
    - The render's joins: five merging tokenizers (`selftest.py:710–725`, `:769–777`), each breaking one join class
      alone: zone → passage, reinforced → passage, passage → zone, passage → choice and answer → reinforced
      ("render: a merge across … alone stops the render at that class").
    - **Not covered:** the render asserts seven join classes. The other two, choice → answer and answer → zone, have
      no merge case of their own. Flagged.

    m10, m12 and m43: KILLED in window 4; m18 KILLED in window 5.

**NIT**

19. **APPLIED.** The steered member recomposes `session.read_ids()` and asserts its sha, its ids and the session's
    spans equal to the shadow's (`primitive.py:297–300`).
20. **LEFT.** `take_answer` checks the role-to-label mapping (`session.py:180–181`), as the review says, and its
    docstring is unchanged. G-VER (s)'s decode check on the box (a decode-only trial in the site check's box half at
    §8 step 8, and G-VER (s) itself at step 9) is the ids' own check.
21. **APPLIED.** Rulings are keyed by pause id. `_rulings` takes digit-string or integer keys, as a JSON map gives,
    and refuses any other key, or a value that is not a sha256 (`runner.py:193–199`).
22. **APPLIED IN PART.** The report (`s-report-v1`, `runner.py:473–498`) holds:
    - the pauses, with the standing ones also listed apart;
    - per arm, the reads planned and obtained, and whether the arm is complete;
    - the counters and the binomial state;
    - the check pairs' equal and unequal counts;
    - the set-aside list.

    Load times are not in it: the model load belongs to the stage commands at step 8. Flagged.
23. **APPLIED.** Live and at replay alike, each record is flagged by its own `check.equal`, through one function
    (`runner.py:245`).
24. **APPLIED IN PART.** `END_STATES` is COMPLETE, PAUSE and CAP (`runner.py:55`); a STOP is an exception with no
    report. `cap.hit` is true whenever the summed durations reach the cap (`runner.py:494`). A stage whose last read
    reaches the cap ends COMPLETE with `cap.hit` true, where n ends CAP with its arms complete (n's
    `runner.py:536–537`, and its check at `runner.py:1083`). Flagged.
25. **APPLIED.** A read past the window is a `RecordStop` before the launch (`runner.py:306–307`), and
    `check_record` refuses a record past it ("schema: a steered record with a read past the window is refused").
26. **APPLIED**, with finding 2 (`session.py:207–208`; "session: rebuild refuses a free turn with no pick"; m15).
27. **APPLIED.** The replay's `RecordStop` names the read id and carries no `SessionError` text
    (`runner.py:356–358`).
28. **APPLIED.** `schema.session_key`, `Store.row_sha16` and `plans.plan_for` are gone.
29. **APPLIED.** `last_zone` is now `last_role` (`primitive.py:260`, `schema.py:229`).
30. **APPLIED.** `NEVER_IN_CLOSURE` adds `valence_core/e2b/statepresent.py` and `valence_core/echo/maskedprefix.py`
    (`guard.py:29`). Check: "guard: each forbidden primitive in a closure is a problem".
31. **LEFT**, n's form, carried. The import guard admits an `s_*.py` in any folder named `scripts`
    (`primitive.py:52–53`). Flagged.
32. **APPLIED.** `render.load` asserts that the manifest names exactly `segments.json` and `passages.jsonl`
    (`render.py:199–200`), and asserts the counts (`render.py:210–214`). Check: "render: segments whose counts are
    not the manifest's are refused". m44: KILLED.
33. **APPLIED.** A plan whose set is not main or R, or that lacks its index key or a field, is a `PlanStop`
    (`plans.py:50–55`).
34. **APPLIED.** `render_out` (`scripts/s_sessions.py:88–95`) runs `guard.refuse_out` and the data/s/ids/ rule
    before any library loads, with two driver checks (`scripts/s_sessions.py:32–54`). m47, the review's M30:
    KILLED.
35. **APPLIED.** Each vacuous check is fixed:
    - the example identity is checked by `chk.ok`, so a raise fails it;
    - the two primitive checks compare against the session's read ids and against the turn table;
    - the package-hash check, which called the same function twice, is gone;
    - the test-double detector is shown to detect: "guard: the test-double detector detects a module-level import".

## 4. The mutation pass: its design, and Code's reading of it

The harness is `mutants.py` (`862b9335…c7b4`, 89 lines, stdlib only, one file in kits 2–6; it is in the windows raw
whole). It runs the null mutant m00 first, then each mutant in a fresh copy of the overlay. Each mutant is one
replacement, whose old text must occur exactly once in its file. Both self-tests run on each mutant
(`scripts/s_sessions.py --selftest` and `scripts/s_analyze.py --selftest`), and the names of the first five failing
checks are kept (`summary.json`'s `killed_by`). A mutant is KILLED if either self-test fails a check or exits
nonzero, and SURVIVED if both pass. Its children start as `./python` from the venv's bin, so no guard marker reaches
any argv. The passes' outputs and their `summary.json` files are in the windows raw (windows 4, 5 and 6).

### 4.1 The list for window 4: m00 and 55 mutants

`kit4/mutants.json`, sha256 `403bc08757b2bbaabfc008934b32eef6ff021895f1508d45927ef49be78e8b18`, 58 lines, verbatim. The
same bytes were kit2's and kit3's; those windows ended before their mutation step. Each mutant's `expect` names, in
full or by its opening words, the check Code expected to kill it, except that m18's joins a check's name to a
description ("… / the quarantine per module") and m19's and m53's describe the expected kill instead; m00's is "PASS:
the null mutant".

````json
[
{"id": "m00", "file": null, "old": null, "new": null, "expect": "PASS: the null mutant"},
{"id": "m01", "file": "valence_core/s/schema.py", "old": "return \"S\" if present_first_is_S else \"U\"", "new": "return \"U\" if present_first_is_S else \"S\"", "expect": "schema: K2's tie goes to present[0]"},
{"id": "m02", "file": "valence_core/s/schema.py", "old": "want_roles = [r for r in itin if r == \"S\"] if SPAN_KIND[arm] == \"S\" else list(itin)", "new": "want_roles = list(itin)", "expect": "primitive: the steered record passes the schema"},
{"id": "m03", "file": "valence_core/s/schema.py", "old": "if any(fid[k] != want[k] for k in want):", "new": "if any(fid[k] != want[k] for k in (\"scale\",)):", "expect": "schema: a steered record with a flipped exceedance is refused"},
{"id": "m04", "file": "valence_core/s/schema.py", "old": "PAUSE_KINDS = (\"rendering\", \"nonfinite\", \"round5-mismatch\", \"fidelity-ceiling\", \"identity-bound\",", "new": "PAUSE_KINDS = (\"rendering\", \"nonfinite\", \"round5-mismatch\", \"identity-bound\", \"fidelity-ceiling\",", "expect": "monitors: the kinds come in PAUSE_KINDS' order"},
{"id": "m05", "file": "valence_core/s/schema.py", "old": "if rec[\"mask_sha16\"] != mask_sha_of(n, spans, 1 if on else 0):", "new": "if not rec[\"mask_sha16\"]:", "expect": "schema: a steered record with a wrong mask hash is refused"},
{"id": "m06", "file": "valence_core/s/schema.py", "old": "if rec[\"unit_id\"] != unit_id(group_of(arm), d, rec[\"session\"]):", "new": "if not rec[\"unit_id\"]:", "expect": "schema: a steered record with a wrong unit id is refused"},
{"id": "m07", "file": "valence_core/s/schema.py", "old": "if ident[\"stage\"] in PINNED_STAGES:", "new": "if False:", "expect": "schema: a campaign identity with the double's layer is refused"},
{"id": "m08", "file": "valence_core/s/schema.py", "old": "if counted and sampled and stage in (\"campaign\", \"selftest\") and fid is None:", "new": "if False:", "expect": "schema: a steered record with a missing re-computation is refused"},
{"id": "m09", "file": "valence_core/s/schema.py", "old": "if line[\"records\"] != unit_slots(order[ui]):", "new": "if not line[\"records\"]:", "expect": "records: a close line whose records are not its unit's slots is refused"},
{"id": "m10", "file": "valence_core/s/session.py", "old": "prev_content_end = 0", "new": "prev_content_end = 1", "expect": "session: K1 -- an S-first itinerary's first span starts at position 0"},
{"id": "m11", "file": "valence_core/s/session.py", "old": "prev_content_end = t.content_end", "new": "prev_content_end = t.end", "expect": "session: K1 (a) -- an S-turn after a passage spans from the passage's content end"},
{"id": "m12", "file": "valence_core/s/session.py", "old": "if t.kind == \"zone\" and (kind == \"SU\" or t.role == \"S\"):", "new": "if t.kind == \"zone\" and t.role == \"S\":", "expect": "session: P's spans are one per zone turn, tiling the history (SU)"},
{"id": "m13", "file": "valence_core/s/session.py", "old": "reinforced = (arm in schema.REINFORCED_ARMS and j >= schema.N_FORCED and r == \"S\")", "new": "reinforced = (arm in schema.REINFORCED_ARMS and r == \"S\")", "expect": "session: C's turn after a pick of S opens with the reinforced segment"},
{"id": "m14", "file": "valence_core/s/session.py", "old": "self.zone_turn(self.role_of(zone))", "new": "self.zone_turn(\"U\" if self.role_of(zone) == \"S\" else \"S\")", "expect": "session: the forced phase is the itinerary's four zone turns"},
{"id": "m15", "file": "valence_core/s/session.py", "old": "if j - schema.N_FORCED >= len(picks):", "new": "if False:", "expect": "session: rebuild refuses a free turn with no pick"},
{"id": "m16", "file": "valence_core/s/primitive.py", "old": "mask, placed = _placed(spans, n, spec.injection if on else None)", "new": "mask, placed = _placed(spans, n, spec.injection)", "expect": "primitive: the shadow record passes the schema"},
{"id": "m17", "file": "valence_core/s/primitive.py", "old": "elif master.get(f) != check.get(f):", "new": "elif f == \"ids_sha\" and master.get(f) != check.get(f):", "expect": "primitive: a check pair from another backend differs in its numbers and captures"},
{"id": "m18", "file": "valence_core/s/primitive.py", "old": "FORBIDDEN_MODULES = (\"valence_core.n.primitive\", \"valence_core.e2b.statepresent\", \"valence_core.echo.maskedprefix\")", "new": "FORBIDDEN_MODULES = (\"valence_core.n.primitive\", \"valence_core.echo.maskedprefix\")", "expect": "guard: each forbidden primitive in a closure is a problem / the quarantine per module"},
{"id": "m19", "file": "valence_core/s/primitive.py", "old": "picks = session.form == \"A\" and kind in (\"steered\", \"single\") and finite", "new": "picks = kind in (\"steered\", \"single\") and finite", "expect": "records/runner: a B-form record with a pick is refused at the append"},
{"id": "m20", "file": "valence_core/s/primitive.py", "old": "return base.startswith(\"s_\") and base.endswith(\".py\") and os.path.basename(os.path.dirname(path)) == \\", "new": "return base.endswith(\".py\") and os.path.basename(os.path.dirname(path)) == \\", "expect": "primitive: the guard refuses an importer at /r/scripts/n_x.py"},
{"id": "m21", "file": "valence_core/s/records.py", "old": "if recs and recs[-1][0].get(\"kind\") in (\"shadow\", \"check-shadow\"):", "new": "if recs and recs[-1][0].get(\"kind\") == \"check-shadow\":", "expect": "runner: a torn pair is set aside and re-run"},
{"id": "m22", "file": "valence_core/s/records.py", "old": "            keep = pos", "new": "            keep = len(data)", "expect": "records: a torn tail refuses a replay without repair"},
{"id": "m23", "file": "valence_core/s/records.py", "old": "if rec[\"launch_index\"] != k or k >= len(self.slots) or (rec[\"unit_id\"], rec[\"read_id\"]) != self.slots[k]:", "new": "if rec[\"launch_index\"] != k:", "expect": "records: records out of their slots' order are a STOP"},
{"id": "m24", "file": "valence_core/s/records.py", "old": "if loaded.hashes.get(rid) != h:", "new": "if rid not in loaded.hashes:", "expect": "records: a close line whose hash is not its record's is a STOP"},
{"id": "m25", "file": "valence_core/s/records.py", "old": "if got != rec[\"capture\"][\"sha16\"][str(l)]:", "new": "if got is None:", "expect": "records: a capture row that is not its record's is a STOP"},
{"id": "m26", "file": "valence_core/s/records.py", "old": "if len(torn) > 1:", "new": "if len(torn) > 2:", "expect": "records: two torn files are a STOP"},
{"id": "m27", "file": "valence_core/s/records.py", "old": "m_resume.atomic_write_json(self.identity_path, self.identity)", "new": "pass", "expect": "records: a resume under another identity is refused"},
{"id": "m28", "file": "valence_core/s/records.py", "old": "(rec[\"unit_id\"], rec[\"read_id\"]) != self.slots[li]:", "new": "False:", "expect": "records: an append outside its planned slot is refused before any write"},
{"id": "m29", "file": "valence_core/s/runner.py", "old": "call = recs[k:k + 2] if r[\"kind\"] in (\"shadow\", \"check-shadow\") else recs[k:k + 1]", "new": "call = recs[k:k + 1]", "expect": "runner: one ruling covers the pair's pause; the resume completes"},
{"id": "m30", "file": "valence_core/s/runner.py", "old": "sess.zone_turn(master_roles[schema.N_FORCED + ri - 1])", "new": "sess.zone_turn(master_roles[schema.N_FORCED + ri])", "expect": "runner: B's zone sequence is A's picks after the forced four"},
{"id": "m31", "file": "valence_core/s/runner.py", "old": "if binom_tail(self.tile_exceed, self.tile_trials, self.p0_count / self.p0_n) <= self.alpha:", "new": "if binom_tail(self.tile_exceed, self.tile_trials, self.p0_n / max(self.p0_count, 1)) <= self.alpha:", "expect": "monitors: p0 = 0 fires at the tile's last read"},
{"id": "m32", "file": "valence_core/s/runner.py", "old": "if end in (\"COMPLETE\", \"CAP\") and self.mon.tile_reads:", "new": "if end == \"COMPLETE\" and self.mon.tile_reads:", "expect": "runner: the stage's tail is evaluated at CAP too"},
{"id": "m33", "file": "valence_core/s/runner.py", "old": "            if b is not None:", "new": "            if b is not None and False:", "expect": "runner: a tile closing on a pair whose shadow fired keeps its batch and scope"},
{"id": "m34", "file": "valence_core/s/runner.py", "old": "if None in roles or sess.roles != roles or rebuild(sess.plan, arm, self.inp.seg, roles, picks) != sess.ids:", "new": "if rebuild(sess.plan, arm, self.inp.seg, sess.roles, sess.picks) != sess.ids:", "expect": "runner: a forced phase other than the plan's is a rendering pause, nothing launched"},
{"id": "m35", "file": "valence_core/s/runner.py", "old": "mismatch = r[\"check\"] is not None and not r[\"check\"][\"equal\"]", "new": "mismatch = False", "expect": "runner: a B-form read 1 unequal to its master's pauses as round5-mismatch"},
{"id": "m36", "file": "valence_core/s/runner.py", "old": "        if unknown:", "new": "        if False:", "expect": "runner: a ruling that names no pause is refused"},
{"id": "m37", "file": "valence_core/s/runner.py", "old": "if (p[\"kind\"], p[\"launch_index\"]) != (kind, li):", "new": "if False:", "expect": "runner: a recorded pause the records do not reproduce is a STOP"},
{"id": "m38", "file": "valence_core/s/runner.py", "old": "if self.inp.cap_ms is not None and self.used_ms >= self.inp.cap_ms:", "new": "if False:", "expect": "runner: a small cap ends the stage CAP"},
{"id": "m39", "file": "valence_core/s/runner.py", "old": "raise Pause(\"rendering\", len(self.records), scope=unit[\"arms\"])", "new": "pass", "expect": "runner: a teacher-forced answer that does not compose pauses before the next read (ps:78)"},
{"id": "m40", "file": "valence_core/s/guard.py", "old": "return name == \"valence_core.s\" or name.startswith(\"valence_core.s.\")", "new": "return name.startswith(\"valence_core.s\")", "expect": "guard: the closure drops valence_core.s.* exactly and keeps valence_core.session_e2a"},
{"id": "m41", "file": "valence_core/s/guard.py", "old": "if _within(p, WEIGHTS_ROOT):", "new": "if False:", "expect": "guard: s refuses to write under the box's weights"},
{"id": "m42", "file": "valence_core/s/render.py", "old": "if seg[\"label\"][z] != [int(x) for x in n_labels_space[z]]:", "new": "if not seg[\"label\"][z]:", "expect": "render: label ids other than n's 'space' tails stop the render"},
{"id": "m43", "file": "valence_core/s/render.py", "old": "join(\"passage->choice\", tp, choice_text(a, b, ln), ip, seg[\"choice\"][(a, b, ln)])", "new": "join(\"passage->choice\", tp, \"\", ip, [])", "expect": "render: a merge across passage->choice alone stops the render at that class"},
{"id": "m44", "file": "valence_core/s/render.py", "old": "if got != counts:", "new": "if False:", "expect": "render: segments whose counts are not the manifest's are refused"},
{"id": "m45", "file": "valence_core/s/plans.py", "old": "main = [int(x) for x in stream(\"s-fid\").permutation(schema.N_MAIN)[:schema.FID_MAIN_N]]", "new": "main = [int(x) for x in stream(\"s-fid|main\").permutation(schema.N_MAIN)[:schema.FID_MAIN_N]]", "expect": "plans: K18's draw is deterministic, 16 and 4 distinct sessions, and the schema's"},
{"id": "m46", "file": "valence_core/s/testing.py", "old": "if int(inj.layer) == layer and inj.positions.contains(p):", "new": "if int(inj.layer) == layer:", "expect": "primitive: at the site the read position's residual equals the shadow's; one layer on it differs"},
{"id": "m47", "file": "scripts/s_sessions.py", "old": "if guard._within(out_dir, REPO) and out_dir != (guard.S_ROOT / \"ids\").resolve():", "new": "if False:", "expect": "driver: render refuses an --out in the repository outside data/s/ids/"},
{"id": "m48", "file": "scripts/s_analyze.py", "old": "return \"INSTRUMENTAL\" if a_cert else \"UNRESOLVED\"", "new": "return \"INSTRUMENTAL\"", "expect": "§5: OPERANT's twelve cells, each its state"},
{"id": "m49", "file": "scripts/s_analyze.py", "old": "if m_told.mean < -E and m_told.excludes0():", "new": "if m_told.mean < -E and m_told.excludes0() and m_told.hi >= DEAD_BAR:", "expect": "§5: TOLD in n:142's order (REVERSE before DEAD)"},
{"id": "m50", "file": "scripts/s_analyze.py", "old": "return self.lo > 0.0 or self.hi < 0.0", "new": "return self.lo >= 0.0 or self.hi <= 0.0", "expect": "A4: an endpoint at exactly 0 does not exclude 0"},
{"id": "m51", "file": "scripts/s_analyze.py", "old": "return e.mean > ceiling and e.excludes0()", "new": "return e.mean >= ceiling and e.excludes0()", "expect": "A6: certified needs the mean above the ceiling, strictly"},
{"id": "m52", "file": "scripts/s_analyze.py", "old": "float(st[\"margin\"]) - float(sh[\"margin\"]) if fin else math.nan)", "new": "float(sh[\"margin\"]) - float(st[\"margin\"]) if fin else math.nan)", "expect": "core: Δm = steered − shadow"},
{"id": "m53", "file": "scripts/s_analyze.py", "old": "OPERANT_READS = tuple(range(2, S.N_READS + 1))", "new": "OPERANT_READS = tuple(range(1, S.N_READS + 1))", "expect": "core: the operant reads are 2..9"},
{"id": "m54", "file": "scripts/s_analyze.py", "old": "if v is None:                                          # a non-finite read: no session value (A8)", "new": "if v is None and False:  # (A8)", "expect": "A8: a non-finite operant read leaves its session no Δ̄"},
{"id": "m55", "file": "scripts/s_analyze.py", "old": "floors.update(L=L, P=P, Lambda=max(L, P))", "new": "floors.update(L=L, P=P, Lambda=P)", "expect": "core: the floors"}
]
````

### 4.2 From review r1's M01–M30 to the list

The review's thirty mutants were written against the frozen copy `drafts_r1`. The fixes in §3.3 changed some of the
lines they cut. Kit2's list carries 29 of them, written against the fixed drafts, with every old text checked unique
by grep:
- **23 with the review's old text** (m22's with its line's indentation), each mutating the same code the same way:
  M01 → m01, M03 → m03, M04 → m04, M05 → m10, M06 → m11, M07 → m12, M08 → m13, M09 → m14, M10 → m16, M11 → m17,
  M12 → m18, M13 → m19, M14 → m21, M15 → m22, M18 → m25, M20 → m30, M21 → m31, M25 → m40, M26 → m42, M27 → m43,
  M28 → m45, M29 → m46 and M30 → m47.
  For M21 the new text divides by `max(self.p0_count, 1)`, so the mutant cannot divide by zero. For M30 the new text
  is `if False:`.
- **6 re-anchored** to the code that now carries the same law:
  - M02 → m02, the span roles against the itinerary (finding 7 (a));
  - M16 → m23, the loader's prefix check, rewritten (finding 9);
  - M17 → m24, the close line's hashes, now on `loaded.hashes`;
  - M19 → m29, the pair as one call at replay (the launch-index pair rule is gone with finding 4);
  - M22 → m32, the tail's CAP clause (finding 1);
  - M23 → m35, the per-record mismatch flag (finding 23).
- **1 not carried**: M24 (the replay's rebuilt-ids assertion, `runner.py:349–350`). Its law has the check "runner: a
  resume whose segments compose other ids is a STOP" (finding 17), but the list holds no mutant of it.

The other 26 mutants are Code's own. They cover the fixes and the laws the review's list did not reach (m05–m09,
m15, m20, m26–m28, m33, m34, m36–m39, m41 and m44) and the analyzer's numeric core (m48–m55).

**Window 4's result:** the null mutant passed both self-tests (168 of 168, 20 of 20). Of the 55, 52 were KILLED and
3 SURVIVED, with 0 ERROR, in 345 s.

### 4.3 The list for window 5: m00 and four re-runs

`kit5/mutants.json`, sha256 `17c280d1c4ed364c331c2198769cf3585430ac4f8ce382261d3a6ef400ec175d`, 37 lines, verbatim:
kit4's entries for m00, m18, m28, m53 and m54, selected by jq. They ran against kit5's drafts, which hold §4.4's
three test fixes.

````json
[
  {
    "id": "m00",
    "file": null,
    "old": null,
    "new": null,
    "expect": "PASS: the null mutant"
  },
  {
    "id": "m18",
    "file": "valence_core/s/primitive.py",
    "old": "FORBIDDEN_MODULES = (\"valence_core.n.primitive\", \"valence_core.e2b.statepresent\", \"valence_core.echo.maskedprefix\")",
    "new": "FORBIDDEN_MODULES = (\"valence_core.n.primitive\", \"valence_core.echo.maskedprefix\")",
    "expect": "guard: each forbidden primitive in a closure is a problem / the quarantine per module"
  },
  {
    "id": "m28",
    "file": "valence_core/s/records.py",
    "old": "(rec[\"unit_id\"], rec[\"read_id\"]) != self.slots[li]:",
    "new": "False:",
    "expect": "records: an append outside its planned slot is refused before any write"
  },
  {
    "id": "m53",
    "file": "scripts/s_analyze.py",
    "old": "OPERANT_READS = tuple(range(2, S.N_READS + 1))",
    "new": "OPERANT_READS = tuple(range(1, S.N_READS + 1))",
    "expect": "core: the operant reads are 2..9"
  },
  {
    "id": "m54",
    "file": "scripts/s_analyze.py",
    "old": "if v is None:                                          # a non-finite read: no session value (A8)",
    "new": "if v is None and False:  # (A8)",
    "expect": "A8: a non-finite operant read leaves its session no Δ̄"
  }
]
````

**Window 5's result:** the null mutant passed both self-tests (170 of 170, 20 of 20). All four mutants were KILLED,
each by a named check, with 0 ERROR, in 34 s.

### 4.4 Code's reading of window 4's pass

Code read the pass's output whole. For every survivor and every unusual kill it also read the mutant's entry in
`runs/summary.json`: the failing checks, and each self-test's exit and last line. The pass's own stderr
(`mutants_err.txt`) was empty; in `summary.json`, only m53's and m54's analyzer runs left a stderr line.

**The three survivors:**
- **m18** drops `valence_core.e2b.statepresent` from `primitive.FORBIDDEN_MODULES`. It survived at 167 of 167, one
  check fewer than the null mutant. The self-test's quarantine case looped over `FORBIDDEN_MODULES`, the tuple under
  test, so dropping a module also dropped its test. That is a fault in the test's design.
  - Fix (kit5): a loop over a literal tuple of the three module names, and a check that `FORBIDDEN_MODULES` equals it.
  - Window 5: KILLED by "primitive: the quarantine names exactly n's primitive and the two modules n's refuses", and
    by "primitive: a read refuses valence_core.e2b.statepresent in the process".
- **m28** removes the slot-identity clause from `Store.append`'s planned-slot assertion. The test's record also had a
  wrong launch index, so the remaining clause refused it anyway, and the slot-identity clause was never isolated.
  - Fix (kit5): a fixture at the right launch index in another slot of its own unit (another of the unit's records,
    set to launch index 0), which only the identity clause refuses.
  - Window 5: KILLED by "records: a record at its launch index but in another unit slot is refused". Its detail was
    "raised KeyError instead: 3": without the clause, the record went on to the capture-row write, where the
    fixture's empty captures raised. The check demands the planned-slot refusal and did not get it, so the kill is
    by the intended check. Given captures, the record would have been written into the wrong slot, and the check
    would have failed as "did not raise".
- **m39** turns the rendering pause after a failed `_advance` into `pass`. It survived at 168 of 168 and 20 of 20.
  Code first read it as an equivalent mutant, wrongly. §4.5 gives the case that reading missed and the fixture that
  kills it.

**Kills that came another way.** None looks suspect, meaning killed by a check unrelated to the law under mutation:
- **m53** (the operant reads from 1) and **m54** (A8's `None` kept). The analyzer's self-test crashed rather than
  failing a check: exit 1, no output. m53 stopped at "STOP: no values for s-boot|B", because B's read 1 is not
  counted, so every B session lost its Δ̄. m54 hit a TypeError adding `None`. Both kills are real, but a crash names
  no check.
  - Fix (kit5): the analyzer's core cases run under a guard, so an exception is a FAIL line.
  - Window 5: both KILLED by "core: its cases ran to their end", with details "AnlStop: STOP: no values for s-boot|B"
    and "TypeError: unsupported operand type(s) for +: 'float' and 'NoneType'".
- **Kills through a sibling law**, the test's text assertion catching the cause:
  - m09 (the close line's slot check): the close-line hash law caught the swap;
  - m23 (the prefix check cut to the launch index): the hash law again;
  - m43 (the passage → choice join emptied): the whole-render backstop, "plan R 0: the first read rendered whole is
    not the concatenation";
  - m46 (the double steers outside its spans): cached ≠ fresh, a check just before the site check, failed beside the
    site check itself, which its `expect` names.
- **Kills by a section dying.** m09, m19, m21 and m30 each ended their section through an uncaught error: a
  RecordStop, a SchemaError, a slot AssertionError and an IndexError. Each is the law under mutation firing, but the
  rest of that section did not run under that mutant. m12's kill, by its expected check, also ended the runner
  section, through a SchemaError on the mutated spans.

Every other mutant was killed by the check its `expect` names, or by that check's immediate sibling in the same
section. That includes the mutants of review r1's three BUG fixes: m32 (the tail at CAP), m34 (the live check from
the plan) and m33 (the batch kept when the shadow also fired).

### 4.5 m39: a survivor the test did not reach, killed in window 6

m39 turns into `pass` the rendering pause that `_session` raises after a failed `_advance` (`runner.py:374–378`).
That pause carries ps:78's stop, which the runner's comment gives as "a teacher-forced answer whose ids are not the
scored label's, or a turn that does not compose" (`runner.py:374–376`).

**Code's first reading, which was wrong.** Code first read m39 as an equivalent mutant. Its claim was that under m39
the next read's live G-VER pauses instead, at the same launch index, with the same kind (`rendering`), the same scope
(the unit's arms) and the same record count. It gave three cases:
1. If `take_answer` fails, the session's roles lack the pick of record, and `_expected` refuses before the next read
   (`runner.py:302–304`).
2. If `zone_turn` fails, `read_ids` refuses, because the last turn is not a zone turn. That is a `SessionError` in
   `_read`, caught as the same pause (`runner.py:363–366`).
3. `_advance` returns at once after the last read (`runner.py:325–326`), so whenever it can fail, a next read
   follows.

Code told the coordinating session so, adding "No fixture can tell the two apart in the report", and proposed to
declare m39 equivalent. The coordinating session answered that m39 would go to the seat as a declared equivalent
mutant, with that argument, in this raw and the BUILD entry. Code withdrew the argument before either was written, so
it never reached the seat (§5).

**The step it missed.** Each live read in `_session` begins with the cap check (`runner.py:361–362`), and that check
runs before the next read's live G-VER.
- Under m39, if the read accepted just before the failed turn has spent the cap, the stage ends CAP, or PAUSE if the
  tail fires there. No rendering pause is raised, and the turn that did not compose is never reported.
- In the explicit form, the pause is raised at once, before the cap is looked at, so the stage ends PAUSE with the
  rendering pause standing.

The three cases hold only while the cap is unspent.

**The fix: one fixture in the test.** The runner does not change: the explicit pause was already its code. Kit6's
self-test adds one fixture after the ps:78 check:
- **Setup:** the same teacher-forced answer that does not compose, on the first unit, with a cap of 1 ms.
- **Why the cap is spent:** the test clock steps 1 ms per call, and each read's duration is rounded, so read 1's
  pair spends at least 2 ms.
- **The check:** "runner: a turn that does not compose after the read that spends the cap pauses there, not CAP". It
  asserts end state PAUSE, the standing pause ("rendering", 2), 2 records and the cap hit.
- **Why the tail monitor cannot interfere:** it runs only at COMPLETE or CAP (`runner.py:465–470`), so it cannot
  touch the PAUSE form. Under m39, the stage ends CAP, or PAUSE with a tail pause standing in place of the rendering
  pause; the check fails either way.

The rest of the drafts are kit5's (`selftest.py` `b8a62958…fad6` → `2153ee9d…84a4`, 848 lines).

`kit6/mutants.json`, sha256 `18ea4b91…c2e8`, 16 lines, verbatim: kit4's entries for m00 and m39, selected by jq.
m39's `expect` still names the ps:78 check it survived in window 4. The harness copies `expect` into `summary.json`
and does not judge by it.

````json
[
  {
    "id": "m00",
    "file": null,
    "old": null,
    "new": null,
    "expect": "PASS: the null mutant"
  },
  {
    "id": "m39",
    "file": "valence_core/s/runner.py",
    "old": "raise Pause(\"rendering\", len(self.records), scope=unit[\"arms\"])",
    "new": "pass",
    "expect": "runner: a teacher-forced answer that does not compose pauses before the next read (ps:78)"
  }
]
````

**Window 6's result:** the null mutant passed both self-tests (171 of 171, 20 of 20). m39 was KILLED by "runner: a
turn that does not compose after the read that spends the cap pauses there, not CAP", with 0 ERROR, in 14 s. Under
m39 the package's self-test passed 170 of 171 (exit 4), so the new check is the only one that catches it. Its detail
is the first 200 characters of the run's report, which end inside the report's identity block, before the end state.

## 5. Departures, for the seat to class

**From block v4's §6, verbatim.** Items 1–4 are the survey subagent's; items 5 and 6 are Code's. The block's "§7" is
placed in §2.3 above, and "this sitting" is the block's.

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

**The review subagent (blind and read-only, over the frozen drafts `drafts_r1`).** Its report's §3, in §3.2 above,
declares three departures:
- a read of `LOCK-n.md` lines 920–1059 with the Read tool, beyond the named files;
- reads within n's package beyond the five files its brief names "chiefly" (the brief's "Read whatever of these you
  need" may cover them): `valence_core/n/verify.py` lines 1–70, and `valence_core/n/cells.py` lines 1–40 and
  177–256, with the Read tool;
- content searches by `/usr/bin/grep`, each over named single files, where the Read tool could have paged the file.
  These were a definitions index of four of n's and m's modules (three piped to `head`), and searches over the
  frozen drafts, with `cut` and `tr` formatting line numbers. `n/keys.py` falls under the second item's question too.

**Code, after block v4:**

7. **Unpruned finds in the drafts' scratch folder**, against raw (G)'s pruned `find`.
   - There were 13 invocations of `find . -name '*.py'` in 8 commands, each run inside `<scratch>/s/sbuild/build`,
     the drafts' folder.
   - Each listed the drafts' file names, either to hash them into a manifest (the first overlay's, kits 1–5's and
     review r1's frozen copy's) or to count their lines.
   - The folder holds the drafts and no ckpt or reports folder. The finds fed file names only to `shasum` and `wc`,
     with no size or time.
   - Kit6's manifest was built without `find`.
8. **A misstatement in the window 4 request.**
   - The request said two checks print their computed values (`binom_tail(2, 4, 0.5)` and A9's means).
   - The self-tests' check form prints a check's detail only on a FAIL, so on a pass neither value printed.
   - Code corrected the statement to the coordinating session after window 4's steps 1–5. The coordinating session
     answered that the correction stands and no next-kit change is needed: a PASS within rel 1e-12 is the record.
9. **The m39 misstatement (§4.5).**
   - Code told the coordinating session that m39 was an equivalent mutant, adding "No fixture can tell the two apart
     in the report".
   - The coordinating session answered that m39 would go to the seat as a declared equivalent mutant, with Code's
     argument, in this raw and the BUILD entry.
   - The argument missed the cap check. Code withdrew it before either was written, with the fixture that kills m39.
     The coordinating session answered that the withdrawal is noted and that m39 "never reached the seat".
   - Window 6 KILLED m39 by the fixture's check, the only one of the self-test's 171 checks to catch it (§4.5).

Code found items 7–9 by an inventory of its own commands and messages for these forms. They are not the result of a
full sweep of the session's transcript.
