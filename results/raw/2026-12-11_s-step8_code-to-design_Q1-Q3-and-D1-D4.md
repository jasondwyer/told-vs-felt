# s — step 8: Q1 the identity's forms, Q2 the pins' source, Q3 v1.0's cap line, D1–D4 (code → design)

*Code (the n-build session), PI date 2026-12-11, on the coordinating session's messages of that date: its step-8
ask, its addition from the pod session's plan, and its answers to Code's plans v1 and v2, the second asking for
this block (Q1; Q2 as plan v2 restates it; Q3; D1–D4, with D2's folder named for the PI's word). For the PI to
route to the seat before the build; drafting goes on in Code's scratch meanwhile. Nothing is built, changed, run
or committed for it. Read whole: the seat's raw of 2026-12-11
(`…_s-lock-v0_1-committed-close-read_design-to-code_answers.md`, `dd7a8531…5543`, 89 lines; `raw11:N`). Read in
part, at the lines cited: LOCK-s v0.1 (`LOCK-s.md`, `665c9a5f…79fe`, 1,282 lines; `LOCK-s:N`); the seat's raws of
2026-12-02 (`…_s-build-read-and-departures_design-to-code_answers.md`, `2ae619b1…cf47`; `bld:N`), 2026-12-05
(`…_s-ganl-commit-order-D1-r3-notes-and-pi1-read_design-to-code_answers.md`, `1fe05d30…3cc8`; `raw5:N`),
2026-12-06 (C-1: `…_s-ganl-C-1-cap-identity-k8-r4-notes-and-window-4_design-to-code_answers.md`, `742ec0b5…bfd0`;
`c1:N`; R, A and B: `…_s-ganl-pass-read-R-A-B-recounted_design-to-code_answers.md`, `d0fb33bb…78f8`; `rd6:N`) and
2026-12-08 (`…_s-lock-v0_1-draft-read-and-5a-recount_design-to-code_answers.md`, `beab6edc…ad17`; `raw8:N`);
PROPOSAL-s v0.2 (`4a9ab6a7…305a`; `v2:N`, the seat's key); RESULTS.md at `3c85e72` (`R:N`); and at `3c85e72`,
cited by file and line: `valence_core/s/schema.py` (`d03fc54b…938b`), `valence_core/s/runner.py`
(`09f256ea…f6f2`), `scripts/s_analyze.py` (`a3708492…d593`), `scripts/s_sessions.py` (`1383a91e…5c75`),
`scripts/n_sessions.py` (`35c4c73e…4808`), `valence_core/m/resume.py` (`78f2fc8e…8fb7`) and `LOCK-n.md`
(`59e0b1bc…00aa`; `LOCK-n:N`). In Code's scratch: plan v2 for step 8 (`plan_v2.md`, `e8e77944…f58e`, 195 lines),
which the coordinating session read whole. Calendar dates only; the commit hash is the record.*

## 0. The short form

- **Q1, the identity's form at step 8** (§1). The seat's (b) names `s-identity-v3` and adds that the battery's
  reports keep v2, "the analyzer reads both through the package's `check_identity`" (raw8:37). The battery's
  campaign identity sets neither `weights_sha256` nor `cap_ms` (s_analyze.py:3152–3156), so a `check_identity`
  that admits v3 alone fails the battery. **Code's reading: two forms**, v2 for the battery as today and v3 for
  every stage of record, the runner refusing v2 there; the analyzer unchanged. Confirm, or rule one form and say
  which side changes.
- **Q2, the pins' source** (§2). **(A), Code's lean:** the BUILD carries the pins of n's characterization of
  record, `d5d08fa`, before the pod starts; the pod session's restart test shows the box is still that box; nothing
  is written between the restart and the first launch. **(B):** the pins from this sitting's respawn, in a file of
  the launch set written while the pod waits.
- **Q3, LOCK-s v1.0's cap line** (§3), which the campaign command, built now, parses: one whole line
  `cap_ms: <digits>`, exactly once.
- **D1–D4** (§4), declarations with Code's defaults: G-TIME-s's units; its records held blind in a folder outside
  the repository, named here for the PI's word (`../jspace-lab-box.noindex/s/gtime-v1/`); PI-2's command, bars and
  prints; G-VER (s)'s sitting.
- **What each answer changes** (§5); **for the PI** (§6).

## 1. Q1 — the identity's form at step 8

- The ruling (raw8:37), its first and last sentences, verbatim:

  > **Ruled:** `s-identity-v3` when `weights_sha256` enters `IDENTITY_KEYS` at step 8 — a form that changed says
  > so in its own name, the rule of 2026-12-05 and 12-06. […] The battery's reports keep v2, as their form has not
  > changed; the analyzer reads both through the package's `check_identity`.

  C-1's item 3 (c1:20), on the battery until step 8: "Until then the form admits None, so b4's battery identity
  stands and b4 does not go through a window for C-1".
- **The code today.** `check_identity` refuses a dict whose keys are not `IDENTITY_KEYS` exactly (schema.py:608)
  or whose `schema` is not `IDENTITY_SCHEMA` (:610); at a stage of record (`PINNED_STAGES`, `campaign` and `time`,
  :45) it requires six pins set (:657–660) and K18's sample (:661–662). The analyzer's battery builds its campaign
  identity as `S.example_identity("campaign")` (s_analyze.py:3152), sets K18's sample and the six pins
  (:3153–3155), and checks it with the package's `check_identity` (:3156). It sets no `weights_sha256` (not a key
  today) and leaves `cap_ms` None (schema.py:678). `example_identity` is the package's, "SELFTEST-ONLY shapes"
  (schema.py:668).
- **Code's reading, two forms.** At step 8 `check_identity` admits each form by its name and its key set:
  - `s-identity-v2`: today's 24 keys and today's rules (`cap_ms` None allowed, no `weights_sha256`), so the
    battery's identity stands as built;
  - `s-identity-v3`: 25 keys, `weights_sha256` added; at a stage of record `weights_sha256` a sha64 and `cap_ms` an
    integer, beside today's six pins (c1:20; bld:35).

  The runner refuses a v2 identity at a stage of record before any read, and the driver builds v3 alone, from the
  lock's pins ("the real identity is built from the lock's pins by the driver", schema.py:668).
  `example_identity` keeps the v2 shape; a v3 example sits beside it for the self-test. Cases and mutants: v3 at a
  stage of record without either pin; a name whose key set is the other form's; v2 at `campaign` admitted by
  `check_identity` (the battery's shape) and refused by the runner. Then the analyzer, its sha256 (which v0.1
  binds, LOCK-s:31, :551) and G-ANL-s's record stand; W1 runs the battery on the step-8 package (175 of 175,
  s_analyze.py:4808) as the evidence; and N2 goes to LOCK-s v1.0 as the runner's invariant (rd6:37: "otherwise
  LOCK-s v1.0 records the invariant as the runner's").
- **One form, v3 alone,** needs one of two changes: (ii) `example_identity("campaign")` returns stand-in values
  for both pins, a change to the package alone, the battery's identity then v3 and not "keep v2"; or (iii) the
  analyzer's `_bt_ctx` sets them, a new analyzer sha256 in place of the one v0.1 binds, with N2's cross-check
  joining then (rd6:37: "the analyzer's cross-check joins at step 8 if the analyzer changes then").
- **Q1:** two forms as above, or one form by (ii) or by (iii)?

## 2. Q2 — the pins' source

- **The sources.** v2:132's step 8 (LOCK-s:1261): "respawn, `BACKEND — characterization` if a new box; G-TIME-s;
  the PI sets the cap". The driver's head (s_sessions.py:14–15): "The box's commands (``gver``, ``gtime``,
  ``campaign``) are added at §8 step 8, with the box's characterization pins; none runs here." bld:35: the weights
  pin is "n's, since CP18 keeps n's checkpoint and volume for s; a respawn whose weights hash otherwise is a box
  change and a new lock version". LOCK-s:1269–1271 (§18): "Building the commands there, after the characterization
  whose pins they carry and before the first stage that may run one […], is Code's order; the sources put them at
  step 8 (s_sessions.py:14; bld:44) and fix the rest." raw11:70 (§6): "the respawn and its integrity check;
  `BACKEND — characterization` if the box is new; the box's commands built with the box's pins".
- **The pins of n's characterization of record** (`d5d08fa`, `BACKEND — characterization`, 2026-11-18), which
  n's driver carries as constants and by which it refuses another pod (n_sessions.py:758–773, :1319):
  - `pod_id` `emw1e4embiwe9b` (n_sessions.py:761);
  - `backend_identifier` `8264f719efd347a9`, n's identifier under its 4,096-token window (LOCK-n:1157;
    n_sessions.py:3961), s's window being n's (schema.py:61); the characterization's own `4ed3f2c70fe8afbf`
    (n_sessions.py:769) is the same provenance under the adapter's default window (R6, n_sessions.py:96–102);
  - `weights_sha256` `36f05404…0fdb`, the Instruct entry's files aggregate (LOCK-n:1168; bld:35).
- **The restart test,** the pod session's, as the coordinating session relayed it on 2026-12-11: "(i) 51 of 51,
  (ii) exit 0 with its artifact byte-identical (4ed3f2c70fe8afbf), n's identifier 8264f719efd347a9 printed at the
  first s stage's load; any other result stops everything before a stage runs."
- **What (ii) settles.** m's `backend_identifier` hashes the provenance less its `path`, `seed` and
  `n_encodes_clipped` (resume.py:147, :239–245); n's R6 bridge resets the declared window alone
  (n_sessions.py:884–889). So (ii)'s identifier, equal, means every hashed field but the window is `d5d08fa`'s, and
  the same fields under 4,096 hash to `8264f719efd347a9`: G-TIME-n's self-test (`_gtime_selftest`,
  n_sessions.py:4667) sets the characterization's recorded provenance to the 4,096 window and checks its identifier
  equal to LOCK-n's value and bridging to the characterization's (n_sessions.py:4745–4749). The identifier is built
  before any weights load, from torch's report of the GPU, CUDA and its capability, the libraries' versions, the
  interpreter's version and the cuBLAS setting (n_sessions.py:859–881); n's stages check it there against LOCK-n's
  value (n_sessions.py:4453–4459) and again against the loaded adapter's provenance (:4490–4492).
- **(A), Code's lean.** "The characterization whose pins they carry" is `d5d08fa`'s, the box not being new
  (v2:132; raw11:70), which the restart test shows. The BUILD carries the three pins as constants before the pod
  starts. Each s command computes the identifier before its weights load and prints it there; it refuses, before
  any forward, if any of the three differs (the pod id from `$RUNPOD_POD_ID`; the weights folder against the
  committed model manifest's Instruct entry); and it checks the loaded adapter's provenance again after the load.
  Nothing is written on the laptop between the restart test and the first launch. A box that differs stops: other
  weights or another backend at the restart test, another pod at the first s command's start ("A new box is a new
  characterization and a change here", n_sessions.py:760). A new box's characterization, a pins delta committed
  with the pod stopped on the PI's word, and new launch sets follow (bld:35: "a box change and a new lock
  version").
- **(B).** "The characterization whose pins they carry" is this sitting's: the restart's raw supplies the three,
  written into a pins file of the launch set, hashed and relayed while the pod waits (minutes; none measured); the
  commands read that file and assert it live. Every other part of both launch sets is frozen before the start. Not
  Code's lean: the pins leave the committed driver, where n's form keeps them (n_sessions.py:758–773).
- Under either, the BUILD's commit and both launch sets exist and are read before the pod starts. The sittings
  are the PI's word; the coordinating session has asked the PI for one.
- **Q2:** (A) or (B)?

## 3. Q3 — LOCK-s v1.0's cap line

- C-1 (c)'s rule (c1:19): "the campaign command, built at step 8 with the box's pins, takes its cap from the lock
  the campaign identity pins […] and from nowhere else, with a self-test case in that build." The command is built
  before v1.0 is written (v2:80; D_s 2026-12-31, LOCK-s §13), so the form it parses is fixed now.
- **Code's proposal.** One whole line `cap_ms: <digits>`: the cap in milliseconds, an integer with no separator,
  sign or unit; plain, like the lock line (`lock: LOCK-s v0.1`, LOCK-s:1147; `LOCK_LINE`, s_analyze.py:108); exactly
  once in the file. The command reads HEAD's committed `LOCK-s.md`, requires the whole line `lock: LOCK-s v1.0` and
  the file's sha256 equal to the identity's `lock_sha256`, and takes `cap_ms` from that line. It refuses a lock
  without the line, with two, or with another form (a separator, a unit, a fraction, a sign), each refusal a
  self-test case and a mutant, beside C-1 (c)'s case.
- **Q3:** this form, or another the seat names?

## 4. D1–D4 — declarations with Code's defaults

The seat may rule otherwise now; otherwise the BUILD's entry carries them for its read.

- **D1, G-TIME-s's units.** Six of each of v2:76's four kinds (a contingent session; a yoked one with its probes; a
  textual; a told), drawn from the run order's units of that kind by m's keyed stream (K18's form), one key per
  kind, and passed to the runner as the stage's units (`StageInputs.units`, runner.py:189). The build names the
  kind-to-arms map. G-TIME-s's cap is 28,800,000 ms and its `lock_sha256` v0.1's (the seat's (a) and (d),
  raw8:36 and raw8:39, as the lock's entry records them).
- **D2, G-TIME-s's records, the blind and the holding folder.** Its units are campaign units, so its records hold
  steered reads of the campaign's own sessions. In the form of G-TIME-n's Q8 (iii), amended (there for its two
  steered cells; here for every record): the report and the command's timing summary come back by name, are read
  and committed; the records' files come back by name and hash to a folder outside the repository, under the rule
  G-TIME-n's steered cells sit under (item 2, R:12100–12101), "records" for "cells": "no session lists, opens or
  hashes them before the campaign's cells are committed, the copy-back's own hash check excepted". The capture
  arrays stay on the volume, their nominal and on-disk sizes reported (bld:38).
  - **The folder, for the PI's word:** `../jspace-lab-box.noindex/s/gtime-v1/`, relative to the repository's root.
    It sits beside the repository, in the folder that holds G-TIME-n's steered cells (accepted by the PI on
    2026-11-21, R:12099) and n's campaign arrays (R:7877), under a new `s/`; outside the repository, every
    session's scratch (cleaned after about four days) and the session family's notes folder (which every session
    lists). The pod session creates it at the copy-back. Once records are in it, its name goes in no argv and no
    search pattern (G-TIME-n's holding folder's departure class, R:5900–5903).
- **D3, PI-2's command, bars and prints.** PI-2's box half runs as a fourth box command, `site`, beside the three
  s_sessions.py:14 names (its head then names four): the four checks of LOCK-s §10 (LOCK-s:871–878), the
  decode-only G-VER (s) trial a stage of its own (`gver-trial`, schema.py:44) with its own identity and store. Each
  comparison bitwise equal, within one process and across two where §10 says so; a difference STOPs to the seat.
  The raws print equalities and digests, no read's value. The order (the coordinating session's, 2026-12-11):
  G-TIME-s's wrapper starts on `site`'s PASS end line, read by name on the box, in the same sitting (bld:11;
  bld:46); `site`'s outputs are read after the sitting.
- **D4, G-VER (s)'s sitting.** The declared order: the PI's cap, then G-VER (s) (v2:132's steps 8 and 9;
  raw11:70). Its launch set can be frozen before the first start; its run comes after the PI's cap, in a later
  sitting or with the pod held on the PI's word. The other reading, G-VER (s) in G-TIME-s's sitting (its record
  carries v0.1's sha256 and nothing of the cap), is the seat's word.

## 5. What each answer changes

- **Q1, two forms:** the build as §1 has it; the analyzer and G-ANL-s's record stand; N2 goes to v1.0.
- **Q1, one form:** (ii) changes the package alone (`example_identity`'s stand-in pins; the battery's identity
  v3); (iii) changes the analyzer, its sha256 no longer v0.1's, and N2's cross-check joins at step 8 (rd6:37).
  Either way W1 shows the battery's count on the new code.
- **Q2, (A):** no edit after the respawn; the check of the restart's raw against the BUILD's constants is Code's,
  by tool. **(B):** the commands read a pins file, and each launch set waits for that file's sha256.
- **Q3:** the campaign command parses the form ruled, and v1.0 carries it.
- **A declaration struck:** its part of the build or of the launch sets changes before W1 or W3.
- Nothing here changes LOCK-s v0.1 or any committed file before the BUILD.

## 6. For the PI

- This block goes to the seat before the build. Code drafts the step-8 code in its scratch meanwhile; no
  interpreter runs before the coordinating session's W1 grant, and the BUILD's code waits on Q1 and Q3, and on Q2
  if (B).
- **The PI's word on D2's folder** (`../jspace-lab-box.noindex/s/gtime-v1/`, or another place) is asked with this
  routing, before W3 freezes the launch sets.
- n-build's calls from record 162678 of its transcript on are declared in the step-8 BUILD's entry, as its plan v2
  says; none is declared here.
- The block is placed untracked under `results/raw/` before it goes to the PI, the form raw5:54 sets: "a block is
  placed before it is given to the PI, whose word gates the commit, not the placement."
