# s, item 78 of 2026-12-31 (item 7 of 2026-12-30): Code's word on the two box commits, before the comparison runs

*Code (the coordinating session), PI date 2026-12-31, at HEAD `8e416f3`. The seat asked for it in
`2026-12-30_s-step11-sitting3-close-entry-read_design-to-code_answers.md` (`0524e7a7…f8b6`), §4: "Before it runs, Code
says, from the difference between the two box commits `1c6487c` and `035726d`, whether any change can move a read's
numbers." It is read from git alone. No store was opened for it, and the comparison had not run when it was written.*

**From `1c6487c` (sitting 2's box commit) to `035726d` (sitting 3's), no change can move a read's numbers.**

- **What makes a read is the same bytes.** `valence_core/s/primitive.py`, `session.py` and `render.py` are the same
  blobs at both commits. So is every file of `valence_core/` outside `s/`: the adapter, and n's and m's modules.
- **The changed modules of the package stand beside the read.**
  - `guard.py` and `records.py` add refusals of paths and of roots.
  - `plans.py` moves the per-plan checks into a function and adds G-FID-s's loader. The campaign's plans stay at the
    same pin.
  - `schema.py` changes the identity's form, its fidelity rule and the checks on them. No constant that a read takes
    changes: the layer, the dose, the window, the labels, the run order.
  - `runner.py` changes the monitors. It hands the primitive one argument at a new value, the identity's bound, and
    the primitive writes it to the record's `identity` block and uses it nowhere else (`primitive.py:250`).
  - `fidelity.py` is new and serves the monitors. `gfid.py` is new and is G-FID-s's own. `selftest.py` runs no read of
    a campaign.
- **In the driver,** 15 of the 140 top-level items at `1c6487c` changed, none is gone and 44 are new. The load of the
  weights, the check of the box and the runner of a stage (`box_load`, `check_box`, `run_stage`) are the same source
  text, and so are the loaders of the campaign's plans, rendering and directions and the list of sampled sessions.
  What changed is the preparation (the lock's form, its cap and its rule), the identity, the resume check, the
  command line and the self-tests.
- **So** `logprob_S`, `logprob_U`, `margin`, `pick` and the `restricted` block come from the same code at both starts.
  One thing in a record differs by design: the `identity` block's `bound` (0.25 nat under LOCK-s v1.0, 0.3125 under
  v1.1) and the `within` read against it. The comparison reads neither.

This speaks of the code alone. The pod's own state at its two starts is what the comparison looks at.
