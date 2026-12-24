# WORKFLOW.md — what the rules protect, the seats, the channels, and what was cut (v2.0)

*jspace-lab, PI date 2026-12-23. Written by the design seat on the PI's request ("Let's talk about slimming down our rules and process baggage. What can go? Let's axe everything that doesn't truly matter"; on the seat's cut list, "Aligned on all points. Make the change"), placed untracked at root as `WORKFLOW-v2_0.md`, committed by path by Code as `WORKFLOW.md` on the PI's routing, v1.0 to `archive/`. It replaces v1.0 whole. It changes no scientific rule: CLAUDE.md's live constraints and every committed pre-registration govern where they speak; where this document and a pre-registration differ, the pre-registration governs. What it cuts is form.*

## What changed from v1.0

1. **The four protections are named (§1), and a rule that protects none of them is not a rule.** Everything below follows from that test.
2. **Departure accounting is cut** (§4): no session lists its tool calls against "the forms"; the seat classes nothing it was not sent. Four things are departures; nothing else is.
3. **The form notes are cut:** patterns bracketed, prune anyway, names only everywhere, identifiers bracketed or from the environment, no times in output, output caps stated, the file tools for the memory folder, a reviewer writes its report alone, every `cd` counted. The commit gate's automated screen (§3.3) is the hygiene control, and the only one.
4. **Windows are for the box, commits of record and blind data** (§5). Model-free laptop work needs none.
5. **One blind values-check per entry of record** (§6); none for notes commits, relays, placements or window reports. Code's referent check of the seat's documents stays.
6. **Notes entries are at most 20 lines** beside the routing raw (§7); no relay logs, no transcript record numbers, no close lines; the held sweeps are closed.
7. **RESULTS.md is cited by commit hash and bullet head**; line anchors only in raws, locks and proposals (§7). The `R:N` convention is retired.
8. **The seat's raw loses its fixed header and placement sentence** (§7); the ledger is for errors that reached a pre-registration or a verdict.
9. **No calendar clock in a proposal** (§9). The PI's amendment of 2026-12-23 retires N-lap's Clock and Macar-blind, keeps Q-F3's `POSTING v1` seal with a revisit date, and states that the paper's dates are the PI's goals, never rules of record.
10. **Routing: decisions are the PI's; reads that carry none go from the seat to Code directly** (§8). **Pushes are the default** after each commit's gate; the PI holds one by saying so.
11. **The list of record v2** (`results/raw/2026-11-10_list-of-record-v2_design-to-code_answers.md`): its items 1–5 stand, restated as one sentence (§3.2); its items 6–9 are retired. No v3 is owed.
12. **Handoffs are halved** (§7). The seat's documents owed under v1.0 that this version makes moot: WORKFLOW.md v1.1, the list of record v3.

## §1 The four protections

Every rule of the lab protects one of four things:

- **Provenance.** The proposal, the analyzer and the lock are committed before the data; a criterion is never touched by an outcome; the commit hash is the record.
- **Blinding.** No one reads a pick-bearing artifact before a unit's VERDICTS.
- **The public repository's hygiene.** No secret, local path, address, port or blind byte lands in a commit.
- **The laptop.** One model run at a time.

A rule earns its place only if breaking it could change a verdict, show someone a pick before VERDICTS, put a secret or a blind byte in a public commit, or lose the record. Everything else is form, and form is not enforced, accounted for or classed.

## §2 The seats

**The PI** (Jason) decides and routes. His words are the record wherever a seat quotes them, verbatim, in an entry or a raw. He never commits and never edits a file of the repository; he runs no model and reads no pick-bearing artifact before a unit's VERDICTS (PROPOSAL-m m:318).

**The design seat** (Claude, in the Sentieum lab project; one thread at a time, handed on by `claude/HANDOFF-<PI date>-<topic>.md`): theory, pre-registrations, adjudication, synthesis. It reads the repository directly over the device bridge, never a relay; it writes proposals and addenda, the contents of locks, answer raws and handoffs; it drops every file untracked at the path where it will be committed and never commits; it never edits a committed file — a correction is a dated note or the next raw, a changed document a new version.

**Code** (Claude Code: one master session the PI routes through, and the per-track sessions it hands work to) builds, runs, values-checks, writes RESULTS.md entries and its blocks to the seat, and commits by path at its step — the seat's files among them, each re-hashed against the sha256 the seat named. Code adjudicates nothing: a fired gate, a pause, a departure or a question goes to the seat.

## §3 The protections, as rules

1. **Provenance.** Proposals and addenda live at root, one version at a time, superseded versions to `archive/` at the commit of the new one; a STOPPED document gets a new version with a "what changed" list. Locks are re-issued above the prior version's text kept verbatim and never edited after their commit; what happens to a locked unit afterwards is a dated note, a RESULTS.md entry. Git history is never rewritten; a wrong commit is followed by a correcting one. Counters are declared before runs and frozen in form at their first report (rule 23); post hoc observations license pre-registrations, never verdicts (rule 11); the repository, not any machine, is the record (rule 27).
2. **Blinding.** Before a unit's VERDICTS or NOT-RUN record, no session — Code's, its subagents', the coordinating session's, the seat's, the PI — lists, opens, hashes, searches, prints or names in an argv a blind path: `data/*/ckpt`, `data/*/reports`, the blind folder beside the repository and its staging folder, and a sealed unit's raws; the stage's own code, G-VER, the analyzer and the commit gate's screen are the exceptions. A stage's stdout prints no read's value (the printer masks the fidelity field); a running stage's end-wait is on its PID alone; reads before VERDICTS follow m:271 (sham sessions redacted as the stage reports them, contrast sessions' forced rounds only, picks never). This is the list of record v2's items 1–5 in one sentence.
3. **The public repository's hygiene.** The commit gate runs on every commit: the screen of the staged diff for the identifier classes (local paths, the user's name, session ids, addresses, ports), gitleaks, the home-folder count; the scrub of a raw for local paths, addresses and ports before it is placed; `-diff` on every store under `data/*/ckpt`; the pre-push screen. A commit that fails the gate is not made. Nothing else polices text: not argv, not scratch, not tool output.
4. **The laptop.** One model run at a time, announced to the coordinating session before it starts. Nothing else.

## §4 Departures

A departure is exactly one of four things: a blind path listed, opened, hashed, searched, printed or named in an argv before VERDICTS; a model run outside a granted window; a write in the repository outside a window (an untracked placement at a file's final path is not one); blind bytes printed. A session declares it in its entry — what ran, what printed, the checkout's commit — and the seat rules; nothing is rewritten. Nothing else is a departure and nothing else is reported: not a `cd`, a listing in scratch, an identifier in a command, an output cap, a clock time in tool output, a text tool, a removal in scratch, a bracketed or unbracketed pattern. The seat classes nothing it was not sent.

## §5 Windows

A window — a request, the coordinating session's grant, the steps, the report — is required for three things: anything on the box or the pod; a commit of record (a proposal, an addendum, a lock, a gate's artifact, the campaign's records, VERDICTS); anything that reads blind data. Model-free laptop work in Code's own scratch — kits, self-tests, mutation passes, dry runs, launch reviews, the pod session's laptop preparation — needs no window: its outputs are committed with the entry that cites them, by sha256. A window's request and report are committed as raws when the window touched the box or blind data; otherwise the entry's figures suffice.

## §6 Values-checks and the referent check

One blind values-check per entry of record — a gate's artifact and its entry, a lock, the campaign's close, VERDICTS — read-only, by a subagent that writes no file; none for a notes commit, a relay, a placement, a window's report or the seat's reads. Code's referent check of every proposal, addendum and lock the seat writes (a STOP for the seat) stays as it is: it is where the seat's errors are caught. The seat recounts every figure of a gate's or a verdict's entry from the artifact before it rules.

## §7 The record

- **Entries of record** (a gate, a lock, a campaign's close, VERDICTS) are as before: dense, the figures, the sha256s, §4's departures if any.
- **A notes entry on a routing** is at most 20 lines: the raw routed (path, sha256), the PI's word, what ran, what is next — beside the routing raw with the PI's words verbatim, which is the authority. No relay logs, no transcript record numbers, no accounts of calls, no close lines. The sweeps held since `b2052cd` are closed.
- **Citation:** an entry by its commit hash and bullet head (`9b15b52`, E2, "(c) G-TIME-s"); line numbers only inside raws, locks and proposals, which do not move.
- **The seat's raw:** `results/raw/<PI date>_<topic>_design-to-code_answers.md`; a short head (what it answers, the HEAD read); the figures recounted; the rulings; the routing block last. Copies to the project (`claude/`) and the chat.
- **Code's block to the seat:** as v1.0 §4 — the short form, the reads in m:271's form, the declared items, the numbered questions; "Code adjudicates nothing".
- **The ledger** records an error of the seat's that reached a committed pre-registration or a verdict; a wording slip is a dated note in the next raw.
- **Handoffs** (`claude/HANDOFF-<PI date>-<topic>.md`, in the project, not the repository): the state in one paragraph, the documents of record with their hashes, the open items, the first actions. The raws are the territory.

## §8 Routing

Decisions are the PI's: a pod start (the hourly price stated first), a cap, a proposal, an addendum or a lock, an amendment of a pre-registration, anything that changes a design, and a hold on a push. The seat's routing block marks each such item **[decision]**, with the seat's default in brackets; the PI's word covers those items, "Route as given" taking the defaults. A raw whose block carries no [decision] item — every item a stand, an acceptance, a ruling within a lock's own terms, or inert — goes from the seat to the master Code session directly, the PI in the same chat, and Code proceeds on it; the PI may stop any item by saying so. The one paste block stays the form, and Code's output to the seat stays repo state only (v1.0 §2). **Pushes:** Code pushes after each commit's gate passes; the PI holds a push by saying "hold".

## §9 Dates

No calendar clock in a proposal: a unit is locked when its lock is committed, and an unlocked proposal is a registered intention and nothing more. The PI's own dates for writing and posting are goals he sets and moves; they are never rules of record and bind no session. **The PI's amendment of 2026-12-23** (his words on the seat's routing of that date are the record): N-lap's Clock, 2027-01-15 (PROPOSAL-n v0.2), is retired — N-lap runs when its lock is committed; Macar-blind is retired — the preprint cites Macar et al.; Q-F3's `POSTING v1` seal (ADDENDUM-m1) is kept and revisited on 2027-01-15 — if v1 has not posted by then, one addendum unseals Q-F3's VERDICTS and v1 reports them. Calendar dates only in documents; the commit hash is the timestamp.

## §10 How this document changes

A new version by the design seat, "what changed" at its head, placed untracked beside the old as `WORKFLOW-v2_N.md`, committed by path by Code as `WORKFLOW.md` on the PI's routing with its own entry, the superseded version to `archive/`. A drift found in practice is a dated note and a version, never an edit of a committed file.
