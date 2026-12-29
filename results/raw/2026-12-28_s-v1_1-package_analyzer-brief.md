# LOCK-s v1.1: the forms the analyzer reads (n-build, scratch, PI date 2026-12-28)

What the package fixes for the analyzer: names, keys, record fields and the lock's lines. The rule's words are the
seat's (raw 12-27a §3, raw 12-27b §2 Q4 and §3); §4 below holds Code's readings of them, as the accepted plan has them.

## 1. The identity (schema.py in the overlay: `S`)
- `S.IDENTITY_SCHEMA` is "s-identity-v4"; IDENTITY_KEYS unchanged. At stage "campaign" the identity's
  `fidelity_rule` is v1.1's form: `S.fidelity_rule_problems(fr) == []`, which `S.check_identity` enforces there. v1.0's
  eight-key form (`S.FIDELITY_RULE_V10`) is refused at campaign by name.
- v1.1's rule as G-FID-s's readable report carries it (the real one; the rel branch):
  {"tau": 0.017883544377937845, "tolerance_unit": "rel", "ceiling": 0.3125, "identity_bound": 0.3125,
   "alpha": 0.0003225806451612903, "alpha_exact": "1/3100", "tile": 160, "tile_unit": "trials",
   "groups": {"unsteered": {"p0_count": 79, "p0_n": 578, "rho": 0.0608},
              "valence": {"p0_count": 88, "p0_n": 1090, "rho": 0.0587},
              "random": {"p0_count": 229, "p0_n": 3266, "rho": 0.0413}}}
- The nats branch carries `tau_abs` (a float on the 1/128 lattice) in `tau`'s place, first, and tolerance_unit "nats".
- `S.example_identity("campaign", ..., rule=fr)` builds a campaign identity carrying `fr`; with no rule it carries
  `S.STANDIN_RULE` (rel, C 0.25, every group p0 1/26 and rho 0.0), which the runner and the driver refuse at a real
  campaign. The battery should build its campaign identities with the real rule above (read from the report, §5).

## 2. The records (unchanged: RECORD_SCHEMA "s-read-v2")
- A trial is a record whose `fidelity` block is not None. Fields the monitor reads: `rec["finite"]`,
  `rec["fidelity"]["finite"]`, `["absdiff"]` (float or None), `["scale"]` (float or None), `rec["arm"]`,
  `rec["session"]` (int), `rec["launch_index"]`, `rec["kind"]`, `rec["unit_id"]`, `rec["check"]` (None or a dict; a
  re-run's `margin_absdiff`, float or None) and `rec["identity"]` (None or {"bound", "within"}).
- `identity.bound` is the identity's `fidelity_rule.identity_bound`; `within` is RAW: absdiff is not None and
  absdiff <= bound (the record's schema computes it so). The v1.1 pause does not read `within` (§4 (c)).
- `fidelity.exceeds_tau` and `exceeds_tau4` stay n's raw flags (raw rel > TAU, raw rel > TAU/4). The v1.1 monitor
  never reads them. A9's TAU/4 row keeps reading `exceeds_tau4` raw (the seat's Q2, at Code's default): mark in a
  comment the lines that would change if the seat rules the row onto levels.

## 3. The runner's report
- REPORT_SCHEMA "s-report-v3"; REPORT_KEYS, PAUSE_KEYS and BATCH_KEYS unchanged.
- `binomial_state` under v1.1: exactly {"trials", "above", "evaluations", "fires", "tile_reads", "tile_trials"} in
  that order ("above", the trials above the branch's tolerance, replaces v1.0's "exceed_tau").
- A fire's batch: first and last launch index of the tile's trials, "k" its trials above, "n" its trials, "arms" its
  arms with the firing read's arm (v1.0's); the pause's scope and also_fired as v1.0's.

## 4. Code's readings of the seat's words (the plan the coordinating session accepted)
- (a) A level is L = floor(Fraction(absdiff) * 128 + 1/2), an integer (half-up at the tie (2L+1)/256); its value
  L/128 nat. Fractions of floats are their exact binary values.
- (b) rel: a trial is above iff rec["finite"] and fidelity["finite"] and absdiff is not None and
  Fraction(L, 128) > Fraction(tau) * Fraction(scale). nats: the same with Fraction(L, 128) > Fraction(tau_abs).
  A non-finite trial (or absdiff None) is a trial of its cluster and never above.
- (c) c = ceiling * 128, an integer. `fidelity-ceiling` iff a trial's level > c, or the record's check block has
  margin_absdiff not None with level(margin_absdiff) > c (a re-run is no trial, as v1.0). `identity-bound` iff the
  record has an identity block and (its fidelity absdiff is None or level(absdiff) > c). A raw absdiff in the open
  band (C, C + 1/256) fires nothing; at exactly C + 1/256 the level rounds up to c + 1 and fires.
- (d) A tile's cluster: (arm group, plan set, session); unsteered {C, Cs, D, Ds}, valence {A, B, P_A, P_B}, random
  {R_A, R_B}; plan set "R" for R_A and R_B, "main" otherwise; session rec["session"].
- (e) p0_g = Fraction(p0_count, p0_n); rho_g the four-decimal number exactly (0.0608 is Fraction(608, 10000));
  alpha = Fraction(alpha_exact) = 1/3100; "fires iff P(K >= k) <= alpha" compared exactly in Fractions.
- (f) Each cluster's pmf per raw 12-27b §3 "The tile" (BetaBinomial(m; a, b); Binomial when rho = 0; the two-point
  law when rho = 1); K the convolution over the tile's clusters; k the tile's trials above.
- (g) The tile: `fidelity_rule.tile` (160) trials in launch order, evaluated at its last trial; the tail at the end,
  once, where the open tile holds a trial, as v1.0's replay (`tail=`); the tail-pause check in report_problems on
  the same rule.

## 5. G-FID-s's readable report and LOCK-s v1.1's file
- The report: `data/s/gfid/gfid_report.json` (committed; in the overlay), sha256
  5c08e1fc37a163cda7a05fb45b20767a4ee6f2d330a22380db92f35c91ad198c, schema "s-gfid-report-v2", state "COMPLETE",
  its `fidelity_rule` the dict of §1, its `branch.selected` equal to the rule's tolerance_unit. Read it by those
  named fields only.
- The lock: v1.1's part is the text above v1.0's title line, which the file holds exactly once (stripped equality):
  # LOCK-s.md — v1.0 (PROPOSAL-s's lock for the campaign, unit s; PROPOSAL-s v0.2 §3 "LOCK-s v1.0", §8 step 10)
  Below that line is v1.0's text verbatim: it holds the whole lines "lock: LOCK-s v1.0" and "cap_ms: 28800000" and
  names sitting 2's hashes, so every read of the lock reads v1.1's part only. v1.1's part holds the whole line
  "lock: LOCK-s v1.1", names the analyzer's sha256 (lock_names' form), names the report by path and sha256, and
  holds the rule's lines in a text fence, one stripped line per key; for the real rule:
  fidelity_rule.tau: 0.017883544377937845
  fidelity_rule.tolerance_unit: rel
  fidelity_rule.ceiling: 0.3125
  fidelity_rule.identity_bound: 0.3125
  fidelity_rule.alpha: 0.0003225806451612903
  fidelity_rule.alpha_exact: 1/3100
  fidelity_rule.tile: 160
  fidelity_rule.tile_unit: trials
  fidelity_rule.groups.unsteered: p0_count 79 p0_n 578 rho 0.0608
  fidelity_rule.groups.valence: p0_count 88 p0_n 1090 rho 0.0587
  fidelity_rule.groups.random: p0_count 229 p0_n 3266 rho 0.0413
- The lines' form: every stripped line of v1.1's part that begins "fidelity_rule" is `fidelity_rule.<key>: <value>`;
  keys: the branch's tolerance (tau for rel, tau_abs for nats), tolerance_unit (rel or nats), ceiling,
  identity_bound, alpha, alpha_exact (1/3100), tile (an integer), tile_unit (trials), and groups.unsteered,
  groups.valence, groups.random as "p0_count <int> p0_n <int> rho <d.dddd>". Floats are written as Python's repr of
  the float (repr round-trips). Each key once; the branch's keys and no others; the dict built must pass
  `S.fidelity_rule_problems`. A line beginning "fidelity_rule" in no such form, a key twice, a key missing and the
  other branch's key are each refused.
