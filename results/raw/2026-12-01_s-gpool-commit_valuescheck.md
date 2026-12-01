# Blind values-check of the G-POOL (s) commit drafts, v1

**103 items: 93 CONFIRMED, 4 IMPRECISE, 0 FAIL, 6 NOT CHECKABLE; 6 observations.**

Checked: draft (A), the RESULTS.md entry "G-POOL (s) — PASS" (74 lines, the last one empty); draft (B), the commit message (9 lines). Every claim was checked at its source, none sampled. Line numbers are the drafts' own. Scratch sources are named by their kit or scratch names (`kit/…`, `review/…`, `frozen/…`, `steps/…`, `relay_*.txt`); repository sources by repository-relative path. Hashes are abbreviated first 8 … last 4, cut by tool. No passage text from BK's files or from the outputs appears below.

## Items

### Draft (A)

1. **Entry date 2026-12-01** (A:1). CONFIRMED. The run's PI date (`steps/3_run.txt`), the raws' names, and `relay_window.txt` ("the calendar date is 2026-12-01, the raws' date").
2. **Title "G-POOL (s) — PASS"; anchors v0.2 §3 G-POOL and §8 step 4** (A:1). CONFIRMED. v0.2 line 68 ends "Entry `G-POOL (s)`"; §8 (line 132) has "4. G-POOL."; the run raw's line 36 is "G-POOL (s): PASS".
3. **"on the PI's routing of 2026-11-30, section S item 4 ("[go to LOCK-s v0.1]")"** (A:1–2). CONFIRMED. RESULTS.md at HEAD quotes the 2026-11-30 block's S section; its item 4 ends "[go to LOCK-s v0.1]". `relay_postrun.txt` has "item 4 ("[go to LOCK-s v0.1]")".
4. **`scripts/s_pool.py` "(new)"** (A:2). CONFIRMED. `git ls-files` and `git log` on the path print nothing.
5. **"ran once, model-free on the laptop's CPU"** (A:2). CONFIRMED.
   - One launch (`steps/3_run.txt`).
   - The script's imports (lines 65–84) are the standard library, numpy, `valence_core.m.keys`, and n's schema and sessions. `relay_window.txt`'s check found no process start in it.
   - The raws' environment line: macOS, hw.ncpu 14.
6. **"in the run's window the coordinating session granted on `26243fb`"** (A:2–3). CONFIRMED. `relay_window.txt`: "Window granted for G-POOL (s), PROPOSAL-s v0.2 §8 step 4, on HEAD 26243fb…".
7. **"two invocations, each exit 0 with stderr empty, 1 s in all"** (A:3). CONFIRMED.
   - The raws' invocation headers: "exit 0; stderr 0 bytes; 1 s" (selftest) and "exit 0; stderr 0 bytes; 0 s" (run).
   - `steps/5_after.txt`: "PASS invocation 1: exit 0, stderr empty", the same for invocation 2, and "seconds per invocation: 1 0 (total 1)".
8. **"Every count v0.2 pre-registers reproduces"** (A:4). CONFIRMED. v0.2 §2.1 (lines 41–42) and §9 (line 144), checked against gpool.json's counts, the run raw (lines 37–42) and a jq recount of the outputs (items 47–62). On the form of one figure, see item 55.
9. **"the 200 plans and their reserves are written once"** (A:4). CONFIRMED.
   - `plans.jsonl` has 200 lines holding 400 reserves.
   - The script writes all four outputs through a staging folder published by one rename (lines 605–641).
   - `steps/5_after.txt`: "data/s/ holds pool/ alone (no staging folder left; names)".
10. **"the four outputs at their printed sha256s"** (A:4–5). CONFIRMED. The run raw's four WRITTEN lines (43–46) equal each file's shasum; `steps/5_after.txt` has "written, sha256 … as printed" four times.
11. **"`after` printed ALL PASS"** (A:5). CONFIRMED. The last line of `steps/5_after.txt`.
12. **"No model ran, and nothing of the s package is built or locked by this commit"** (A:5–6). CONFIRMED.
    - `valence_core/` has no `s/` folder (name-only listing), and `git ls-files -- valence_core/s` counts 0.
    - The commit's paths (item 83) hold no LOCK-s file.
    - v0.2 §8 puts the package at step 5 and LOCK-s v0.1 at step 7.
13. **`26243fb4995179acd38e3cddd5b4de8bbd3ea2a2` "(PROPOSAL-s v0.2 — COMMITTED)"** (A:7–8). CONFIRMED. `git rev-parse HEAD` gives that hash. Its subject is "PROPOSAL-s v0.2 -- COMMITTED (s section 8 step 3), …".
14. **"went to origin's main with the coordinating session's `a3d9f73` as push #35 (`e9ca222..26243fb`)"** (A:8). CONFIRMED.
    - `relay_push35.txt`: "Push #35 is done … e9ca222..26243fb to origin's main".
    - `git log`: 26243fb's parent is a3d9f73, whose parent is e9ca222.
    - a3d9f73's subject begins "The coordinating session's notes …".
    - `refs/remotes/origin/main` is 26243fb.
15. **"on the PI's item 10 "[push]" of the routing of 2026-11-30"** (A:8–9). CONFIRMED.
    - `relay_push35.txt`: "on item 10's "[push]"".
    - a3d9f73's body, on the routing of PI date 2026-11-30: "Not pushed at commit: item 10 ("[push]", where the seat's block has "[yours]") pushes it after the verify and the screen".
    - 26243fb's entry: "item 10's push ("[push]") is the coordinating session's".
16. **"after its verify (VERIFY PASS), the screen of `e9ca222..26243fb` (six classes CLEAR, gitleaks 0) and the two-commit pre-push"** (A:9–10). CONFIRMED. `relay_push35.txt`: "VERIFY PASS"; "six classes CLEAR, and gitleaks 0 findings. The two-commit pre-push passed."
17. **"read back by `ls-remote`, the tracking ref and HEAD, all `26243fb`, behind and ahead 0 and 0 (the coordinating session's report)"** (A:10–11). CONFIRMED. `relay_push35.txt`: "read back with ls-remote, the tracking ref and HEAD all 26243fb and behind/ahead 0 0".
18. **"n-build checked it on its side: HEAD and origin/main (local ref) `26243fb`, 0 and 0"** (A:11–12). CONFIRMED as a state; the act is not attested.
    - My own read: HEAD and `refs/remotes/origin/main` are both 26243fb4995179acd38e3cddd5b4de8bbd3ea2a2.
    - `git rev-list --left-right --count HEAD...refs/remotes/origin/main` gives 0 0.
    - n-build's own check is not among the sources.
19. **"The launch files v3, in Code's scratch, under the manifest `d1d5924c…26ac` (6 files)"** (A:14). CONFIRMED.
    - `kit/launch_manifest.sha256` hashes to d1d5924c…26ac and has 6 lines.
    - `shasum -a 256 -c` from the kit gives 6 of 6 OK.
    - `relay_window.txt` gives the same.
20. **The files listed after "(6 files):"** (A:14–17). IMPRECISE. The list names five files: `gpool_steps.sh`, `inputs.sha256`, `skeletons.sha256`, `scripts.sha256` and `NOTES.md`. The manifest's sixth line is `scripts/s_pool.py` (c44bd05e…2945), and `relay_window.txt` counts it among the six ("scripts/s_pool.py 915"). Proposed: "(6 files): `gpool_steps.sh` (`a21b0cc8…7276`, 454 lines), `inputs.sha256` (`67f21de3…be12`, 9 pins: the spec and the eight package files the script loads), `skeletons.sha256` (`a4cb99c1…1f8a`, BK's 14 files by name), `scripts.sha256` (`2f3ee2b6…200d`), `NOTES.md` (`d49b11ce…a4ce`, 130 lines) and the script, `scripts/s_pool.py` (`c44bd05e…2945`, 915 lines)."
21. **`gpool_steps.sh` (`a21b0cc8…7276`, 454 lines)** (A:14–15). CONFIRMED. The manifest line verifies OK; `wc -l` gives 454.
22. **`inputs.sha256` (`67f21de3…be12`, "9 pins: the spec and the eight package files the script loads")** (A:15–16). CONFIRMED.
    - Its 9 lines: the spec, plus `valence_core/__init__.py`, `adapters/__init__.py`, `adapters/base.py`, `m/__init__.py`, `m/keys.py`, `n/__init__.py`, `n/sessions.py` and `n/schema.py`.
    - gpool.json's `package_files` (the modules the run loaded) are the same eight at the same sha256s (diff).
23. **`skeletons.sha256` (`a4cb99c1…1f8a`, "BK's 14 files by name")** (A:16). CONFIRMED.
    - 14 lines, by name only.
    - Equal to gpool.json's `skeleton_files` (diff).
    - `shasum -a 256 -c` inside BK's folder gives 14 OK.
24. **`scripts.sha256` (`2f3ee2b6…200d`)** (A:16). CONFIRMED. The manifest line verifies OK.
25. **`NOTES.md` (`d49b11ce…a4ce`, 130 lines)** (A:17). CONFIRMED. The manifest line verifies OK; `wc -l` gives 130.
26. **"The coordinating session checked them by tool before it granted the window"** (A:17–18). CONFIRMED. `relay_window.txt`, under "What I checked by tool first:", has the manifest, `shasum -c` 6 of 6, each file's sha256 and line count, and a whole read of the steps file and the notes.
27. **"Two blind reviews came before the request: v1, BUG 0, RISK 3, NIT 12; v2, BUG 0, RISK 0, NIT 7, with v1's 15 items all FIXED"** (A:19–20). CONFIRMED.
    - `review/review_v1.md` line 1: "BUG 0, RISK 3, NIT 12".
    - `review/review_v2.md` line 1: "BUG 0, RISK 0, NIT 7". Its line 27: "All fifteen of review v1's items are applied, and applied correctly". Each of the fifteen is headed FIXED (lines 39–129).
    - `kit/NOTES.md` lines 5–6: v3, the kit the window covered, applies review v2.
28. **"Every finding is applied"** (A:20). CONFIRMED.
    - v1's fifteen: by review v2's verdicts.
    - v2's seven NITs, each found in v3:
      - NIT 1: the raw names derive from `RAWDATE` (steps file lines 54, 331–336), and a missing raw is a FAIL (line 379).
      - NIT 2: S5 pins P3 against m's stream (script lines 788–800), and `check_plans` asserts the plan total and the cell and source keys (lines 426, 442–443).
      - NIT 3: Refusal's docstring (script line 146); the exits' meanings (steps file lines 320, 322 and 327); a failed run's `after` lists `data/s/`'s names (line 389).
      - NIT 4: `run` takes the date first (lines 247–248).
      - NIT 5: `mkdir` and `mkdtemp` sit inside the `try` (script lines 615–617).
      - NIT 6: the notes are narrowed (`kit/NOTES.md` lines 27 and 54–55).
      - NIT 7: S3's printed name (script line 870; selftest raw line 38).
29. **"Kits v1 and v2 stay frozen in scratch, their sha256s in the launch-review raw"** (A:20–21). CONFIRMED.
    - `frozen/v1.sha256` and `frozen/v2.sha256` equal the raw's §8 (its lines 1435–1440 and 1446–1451) by diff.
    - v2's list equals the six hashes review v2 records for the kit it read: 4c49d220…ceda, 67f21de3…be12, a4cb99c1…1f8a, 5e2a0759…b673, bef34ddb…4d9a and c30463cf…3edb.
    - `frozen/v1/` and `frozen/v2/` are present by name. Their bytes were not digested, because they are outside the brief's scope.
30. **"A dry `check` … ran on the live repository at v2 and at v3"** (A:21). CONFIRMED against Code's own record: `kit/NOTES.md` lines 7–8 and the launch-review raw's line 17. No dry-check output is among the sources.
31. **"(read-only; no interpreter)"** (A:21). IMPRECISE.
    - `check` runs `shasum`, a Perl script, by name: the steps file's header (lines 6–7) says so, and `check` calls `shasum -a 256 -c` (lines 105, 150, 174).
    - The kit's notes say "(read-only; no Python)".
    - This repository's form for the same fact is "no interpreter but `shasum`" (26243fb's entry).
    - Proposed: "A dry `check` (read-only; no interpreter but `shasum`) ran on the live repository at v2 and at v3, and the window request disclosed it". Alternatively "(read-only; no Python)", as the notes have it.
32. **"and the window request disclosed it"** (A:21–22). NOT CHECKABLE. The window request is not among the sources. `kit/NOTES.md` (lines 7–8) discloses the dry checks, and `relay_window.txt` says the coordinating session read NOTES.md whole before granting.
33. **"The steps, each its own call: the manifest verify (6 of 6); `check` ("check (pre): ALL PASS"); `place` (PASS)"** (A:23). CONFIRMED.
    - `steps/0_manifest.txt`: six OK lines.
    - `steps/1_check.txt`: its last line.
    - `steps/2_place.txt`: "place: PASS (the script in scripts/, at its pin)".
    - The raw's §7 says each step was its own call.
34. **"`run`, one launch under `nohup caffeinate -is`, PID 17209, HEAD `26243fb`, the PI date 2026-12-01"** (A:24). CONFIRMED. `steps/3_run.txt`.
35. **"`wait`, in the background on the PID alone (exit 0)"** (A:24–25). CONFIRMED.
    - `steps/4_wait.txt`: "wait: the PID 17209 has ended; processes naming the run: 0", and the background task's exit line, code 0.
    - The steps file's `waitpid` (lines 297–316) polls `kill -0` on the PID and its command line, then counts processes naming the run.
    - `relay_window.txt`: "The wait is on the PID alone".
36. **The end notice ("G-POOL (s): ended, exit status 0") "to the coordinating session in a message of its own"** (A:25–26). CONFIRMED against the raw's §7 (its lines 1380–1384), the only source that holds it. Its form is the one `relay_window.txt` asks for ("ended" and the exit status).
37. **"`after` ("after: ALL PASS"), whose verdict closed the window"** (A:26). CONFIRMED.
    - The last line of `steps/5_after.txt`.
    - `relay_window.txt`: send the end notice, "then after's verdict. The window closes on that report."
38. **"each `nice -n 19 ./python -I -B` from the venv's bin (Python 3.12.9, numpy 2.5.1)"** (A:27). CONFIRMED.
    - The steps file's line 277, run from the venv's bin (line 276).
    - The raws' environment line: "version_info = 3.12.9; numpy-2.5.1.dist-info".
    - gpool.json's `versions`: python 3.12.9, numpy 2.5.1.
39. **"reached by a builtin `cd` through a glob, with `TMPDIR` the kit's `tmp/`"** (A:27–28). CONFIRMED. Steps file lines 276–277: the bin from an array glob, a builtin `cd` into it, and `TMPDIR="$T"`, where `T=$L/tmp` (line 42).
40. **`selftest` ("SELFTEST: ALL PASS (9 of 9)") and `run --date 2026-12-01` ("G-POOL (s): PASS")** (A:28–29). CONFIRMED. The selftest raw's line 45; the run raw's lines 34–36.
41. **The selftest raw: `2fcfb358…6a31`, 45 lines** (A:31). CONFIRMED by shasum and `wc -l`. It also equals the digest `after` printed.
42. **The run raw: `1534d2d7…e596`, 46 lines** (A:32). CONFIRMED by shasum and `wc -l`. It also equals the digest `after` printed.
43. **"each with the environment and the check at launch beside its stdout"** (A:32–33). CONFIRMED. In each raw, line 2 is the environment at launch and lines 3–32 are the check at launch, before the invocation's stdout.
44. **The launch-review raw: `d3eb9993…944b`, 1,452 lines** (A:34–35). CONFIRMED by shasum and `wc -l`.
45. **"the kit v3, both reviews verbatim, the window's steps as they printed and the frozen kits' sha256s"** (A:35). CONFIRMED, each by diff:
    - §1 (raw lines 26–31) equals `kit/launch_manifest.sha256`.
    - §2 (raw lines 39–492) equals `kit/gpool_steps.sh`, except its two root lines, printed as `<repo>` and `<scratch>` as the raw's head says.
    - §3 equals the three pin files.
    - §4 (raw lines 547–676) equals `kit/NOTES.md`.
    - §5 (raw lines 684–933) equals `review/review_v1.md`, and §6 (raw lines 941–1305) equals `review/review_v2.md`.
    - §7 equals `steps/0`–`5`. The two harness lines are left out, as the raw's head declares: 0_manifest's working-directory note and 4_wait's exit line.
    - §8 equals the frozen lists.
46. **"BK's set is n's set of record (P10): the 14 files `schema.BK_CELLS`"** (A:36). CONFIRMED.
    - `valence_core/n/schema.py` line 277: `BK_CELLS` is floor_b0–b7 then neu_b0–b5, 14 names.
    - The script's P10 (lines 58–61) and `skeleton_files()` (lines 165–172).
47. **"5 sessions in each `floor_b` file and 20 in each `neu_b` file"** (A:36–37). CONFIRMED. jq inside BK's folder: floor_b0–b7 hold 5 sessions each and neu_b0–b5 hold 20 each. v0.2 §9 (line 144) has the same.
48. **"the set's sha256 `be50011a…ba84` (`schema.SESSION_SET_SHA256`)"** (A:37). CONFIRMED.
    - `schema.py` line 262.
    - gpool.json's `skeleton_set_sha256`.
    - The 14 files concatenated in `BK_CELLS` order hash to be50011a…ba84. n's `session_set_sha256` (sessions.py lines 98–102) hashes them in the same name order.
49. **"each run its index"** (A:37–38). CONFIRMED. jq inside the folder: runs 0–159, consecutive in name-then-line order.
50. **"1,920 passages"** (A:38). CONFIRMED. `pool.jsonl` has 1,920 lines over 160 runs, in 320 zones of 6 passages each; gpool.json's `counts.passages` is 1920.
51. **"dropped D1 36, D2b 1, D3 2, 39 in all, disjoint"** (A:38). CONFIRMED.
    - jq over `pool.jsonl`: D1 36, D2b 1, D3 2, and 39 not kept. No passage is in two classes, and `kept` equals "no flag" on all 1,920.
    - `drop_list.json`: the same counts in 39 entries, whose ids equal the pool's not-kept ids (diff).
52. **"1,881 kept, naming their own label once (1,869) or twice (12)"** (A:38–39). CONFIRMED. jq: kept passages with an own count of 1 number 1,869, with 2 number 12, and with any other count 0.
53. **"Kept per source zone 289/24/6/1"** (A:39). CONFIRMED. jq over the 320 (run, role) zones: 289 keep 6, 24 keep 5, 6 keep 4 and 1 keeps 3.
54. **"by role `cue_S` 145/11/3/1"** (A:39). CONFIRMED by jq; gpool.json and the run raw agree.
55. **"`cue_U` 144/13/3"** (A:39). IMPRECISE.
    - The data give 144 zones at 6, 13 at 5, 3 at 4 and none at 3.
    - v0.2 pre-registers the figure as "144/13/3/0" in §2.1 (line 42) and §9 (line 144), and the kit's notes (line 53) do the same.
    - Written as "144/13/3", the slots no longer line up with "289/24/6/1" beside it.
    - Proposed: "by role `cue_S` 145/11/3/1 and `cue_U` 144/13/3/0".
56. **"28 sources with a short zone, 3 with both"** (A:39–40). CONFIRMED. jq: 28 runs have a zone under 6, and 3 have both. gpool.json agrees.
57. **"160 main plans, 20 a cell, each factor 80/80"** (A:41). CONFIRMED. jq over `plans.jsonl`: 160 main plans with s = 0…159, 8 cells × 20, and order, coin and itinerary each 80/80.
58. **"R's 40, 5 a cell, each factor 20/20"** (A:41). CONFIRMED. jq: 40 R plans with i = 0…39, 8 cells × 5, and each factor 20/20.
59. **"Every reserve holds ten distinct passages of its zone's role"** (A:41–42). CONFIRMED.
    - jq: 400 reserves of 10 passages each, all distinct within a reserve, and the two reserves of every plan disjoint.
    - All 4,000 passages are kept in `pool.jsonl` and carry the reserve's role.
    - The roles follow the coin: under cue_S->S, S takes cue_S and U takes cue_U; cue_S->U is the reverse.
60. **"closes within two sources (317 main, 80 R) or three (3 main), never four"** (A:42–43). CONFIRMED.
    - The run raw, lines 39–40, and gpool.json's `reserves_by_sources_used`.
    - jq: main has 317 reserves at two sources and 3 at three; R has 80 at two; none use one source or four.
61. **"Every plan's fields, recomputed by the gate from the keys, the cells' decode, the coin and the pool, are equal"** (A:43–44). CONFIRMED. The run raw's line 41; the script's `check_plans` (lines 415–491).
62. **"The 3,200 sessions share the 200 plans (P8: 1,280 + 1,920)"** (A:44). CONFIRMED.
    - P8 (script lines 53–54): 8 × 160 = 1,280, and 2 × 24 × 40 = 1,920.
    - gpool.json's `expansion`: 1280, 1920 and 3200.
    - The run raw's line 42: "3200 sessions on 200 plans".
63. **The outputs under `data/s/pool/`, "admitted by `.gitignore`'s new block (the four named one by one; the run's staging folder and anything else under `data/s/` stay ignored)"** (A:45–46). CONFIRMED.
    - `git diff --name-only` names `.gitignore` alone.
    - Its diff adds 13 lines after the old last line: a blank, four comment lines and eight patterns.
    - `git check-ignore -v --no-index`: the four outputs match the negations at lines 443–446. Untracked names directly under `data/s/` (a `.pool.*` folder included) match `/data/s/*` (line 440). Other names under `data/s/pool/` match `/data/s/pool/*` (line 442).
64. **`pool.jsonl` (`69d9a373…93a2`, 1,920 lines)** (A:46). CONFIRMED by shasum and `wc -l`.
65. **`drop_list.json` (`84c25d5d…7dd1`, 401 lines)** (A:47). CONFIRMED by shasum and `wc -l`.
66. **`plans.jsonl` (`fde90fb3…bbb5`, 200 lines)** (A:47). CONFIRMED by shasum and `wc -l`.
67. **`gpool.json` (`c30ab198…276d`, 143 lines)** (A:48). CONFIRMED by shasum and `wc -l`.
68. **"`gpool.json` binds the spec (`4a9ab6a7…305a`)"** (A:48). CONFIRMED. `spec.sha256` equals the spec's shasum.
69. **"the script (`c44bd05e…2945`, 915 lines)"** (A:48–49). CONFIRMED. `script_sha256` equals the shasum of `scripts/s_pool.py`, which has 915 lines by `wc -l`.
70. **"the 14 skeleton files by name under `valence_core.n.sessions.SKELETON_DIR`"** (A:49). CONFIRMED.
    - gpool.json: `inputs.skeleton_dir` is that string, and `skeleton_files` holds the 14 by name, equal to `kit/skeletons.sha256`.
    - `sessions.py` line 43 defines `SKELETON_DIR`.
71. **"the eight package files the run loaded"** (A:49–50). CONFIRMED. `package_files` holds 8, gathered from the run's loaded modules (script lines 589–602), and equal to `kit/inputs.sha256`'s eight.
72. **"the three data outputs' sha256s and the versions"** (A:50). CONFIRMED. `outputs` holds the three, each equal to its file's shasum; `versions` gives python 3.12.9 and numpy 2.5.1.
73. **Heading "Code's readings, for the seat (the script's docstring, P1–P10)"** (A:51). IMPRECISE.
    - The docstring holds P1–P10 alone (script lines 29–61) and has no word on the fidelity sample or on where G-POOL's code lives.
    - Those two readings, the heading's first and third bullets, are in the kit's notes (`kit/NOTES.md` lines 86–97; the launch-review raw §4, lines 630–643).
    - Proposed: "**Code's readings, for the seat** (P1–P10 in the script's docstring; the other two in the kit's notes, the launch-review raw §4):".
74. **"v0.2 §3 lists "the plan and reserves" in the step-5 package, but G-POOL writes the plans"** (A:52–53). CONFIRMED.
    - v0.2 line 70, the s package: "… the plan and reserves, the reinforcer and told lines, the record form …". §8 item 5 is its BUILD.
    - v0.2 line 68, G-POOL: "the session plans for all 3,200 sessions … written and hashed".
75. **"Code's reading: `scripts/s_pool.py` makes them once, here; the step-5 package reads `plans.jsonl` by its sha256 (LOCK-s v0.1 binds it) and never regenerates it"** (A:53–54). CONFIRMED in substance.
    - `kit/NOTES.md` lines 86–89: the package "reads `data/s/pool/plans.jsonl` by its sha256 (LOCK-s v0.1 binds it) and does not regenerate it. Plans are made once".
    - v0.2 line 74: LOCK-s v0.1 binds "The plans' hash (reserves included)".
76. **"Every keyed draw is a `permutation` of the keyed stream, the one primitive m's known answer guards (P3)"** (A:55). CONFIRMED. The docstring's P3 (line 33): "the one primitive ``stream_known_answer`` guards", from `valence_core.m.keys` (line 82).
77. **The P1, P2 and P4–P10 glosses** (A:55–58). CONFIRMED against the docstring (lines 30–61):
    - P1: a source is BK's run.
    - P2: the 12 labels in sorted order.
    - P4: the bitwise decode.
    - P5: "within at most four sources".
    - P6: the re-labelling.
    - P7: the regex.
    - P8: the expansion.
    - P9: the reinforcer's join by one space, and the told and sham lines in n's join.
    - P10: the set of record.
78. **"The fidelity sample (`s-fid`, `s-fid|R`, §2.4) is left to the package's stage, from its keys"** (A:59). CONFIRMED.
    - `kit/NOTES.md` lines 96–97.
    - v0.2 §2.4 (line 54) names `s-fid` and `s-fid|R`.
    - §3's G-POOL list (line 68) does not name the fidelity sample.
79. **"The review v1 subagent declared three: (a) … (b) … (c) …"** (A:60–64). CONFIRMED. `review/review_v1.md` lines 244–250:
    - (a) a command whose root-level `*/` would have put the clone folder's marker-bearing name in `ls`'s argv, refused by the app's permission check before it ran;
    - (b) `ls results/raw` piped to a fixed-string count of the two raw names, which printed 0, beyond its one permitted raw;
    - (c) existence probes of `data/s/` (`ls -d`, `git ls-files`, `git check-ignore -v`), outside its `data/` scope, with the folder absent.
80. **"The review v2 subagent declared none"** (A:63–64). CONFIRMED. `review/review_v2.md` lines 358–360: "None.", followed by three for-the-record notes.
81. **"Code knows of none of its own"** (A:64). NOT CHECKABLE: a self-report. No departure is visible in the step outputs or the raws.
82. **"Still open: note 3 of v0.2's referent check (TAG-ONLY's sentences) waits for the seat's word before G-ANL-s (step 6)"** (A:65–66). CONFIRMED.
    - RESULTS.md at HEAD, 26243fb's entry, note 3: "For the seat's word before G-ANL-s (step 6)".
    - 26243fb's body.
    - `relay_push35.txt`: "Note 3 waits for the seat before G-ANL-s (step 6)".
83. **"Committed by path: `scripts/s_pool.py`, the four outputs, `.gitignore`, the three raws and this entry"** (A:67). CONFIRMED as the planned list; the staged set does not exist yet.
    - It matches the commit `relay_window.txt` names: "the script, the four outputs, the admit lines, the two raws, the launch-review raw and the entry".
    - It matches `kit/NOTES.md`'s "After the run".
84. **"The commit-time count of the home-folder prefix over the staged diff is 0"** (A:67–68). NOT CHECKABLE before staging. A pre-check counted 0 home-prefix lines in each of the nine working-tree files the commit would stage, and in draft (A).
85. **"Nothing ran on a model, the pod or the volume"** (A:68–69). CONFIRMED.
    - The script imports no model code (item 5).
    - The steps file's only Python is the two local invocations, and it starts no remote process.
    - No pod or remote-volume path appears in the kit.
86. **"Next: step 5, `s package — BUILD` (v0.2 §3: the s primitive with its own guard and quarantine, n's backend contract re-implemented, the adapter unchanged)"** (A:70–71). CONFIRMED.
    - v0.2 line 70: "an s primitive with its own import guard and its own quarantine pairing … re-implementing n's backend contract … and the adapter unchanged", and "entry `s package — BUILD`".
    - §8 item 5 (line 132).
87. **"then G-ANL-s at 649 tuples once the seat has answered note 3"** (A:71). CONFIRMED.
    - v0.2 line 72: "648 tuples + NOT-RUN = 649". §8 item 6.
    - The routing's S item 4: "G-ANL-s at 649".
    - Note 3: item 82.
88. **"then LOCK-s v0.1: each Python run and each commit in a window the coordinating session grants"** (A:72). CONFIRMED. v0.2 §8 item 7; `relay_push35.txt`: "Each Python run and each commit goes in a window I grant".
89. **"then a hold before the pod until the preprint's v1 posts"** (A:72–73). CONFIRMED.
    - v0.2 §8 item 8: "(Pod, on the PI's go, after the preprint's v1 posts:)".
    - The routing's S item 4.
    - `relay_push35.txt`.
90. **"Not pushed."** (A:73). NOT CHECKABLE: it is the state at commit. Today HEAD equals `refs/remotes/origin/main` (26243fb), and nothing is committed.
91. **The entry's form** (A:1–74). CONFIRMED.
    - It follows the form of the head entry of RESULTS.md at HEAD: a dated top bullet with a bold head, then bold-headed sub-bullets.
    - Its links are repository-relative under `results/raw/`.
    - Its abbreviations are first 8 … last 4, each re-cut above.
    - It names no local root, and its source ends with an empty line.

### Draft (B)

92. **Subject** (B:1). CONFIRMED. The same anchors and routing item as items 2–3, in 26243fb's ASCII subject form ("--", "section").
93. **"The pool gate ran once, model-free on the laptop, in the run's window the coordinating session granted on 26243fb: the script's self-test (9 of 9) and its run, each exit 0 with stderr empty"** (B:3). CONFIRMED. Items 5–7 and 40.
94. **"Every count v0.2 pre-registers reproduces (1,920 passages; 39 dropped, 36 + 1 + 2; 1,881 kept; per source zone 289, 24, 6 and 1)"** (B:3). CONFIRMED. v0.2 §9 (line 144) has "the drop 36 + 1 + 2 = 39, the pool 1,881 … 289/24/6/1". The recount is in items 50–53.
95. **"BK's set is n's set of record"** (B:3). CONFIRMED. Items 46–49.
96. **"the 200 plans (160 main, 40 for the random-direction floor) with their reserves of ten are written once, every plan's fields recomputed equal"** (B:3). CONFIRMED. v0.2 §2.3 (line 52): "R — random-direction floor, two forms … one shared set of 40 floor sessions of their own". The rest is in items 9 and 57–61.
97. **"The launch's checks printed ALL PASS before and after"** (B:3). CONFIRMED.
    - `steps/1_check.txt`: "check (pre): ALL PASS".
    - Line 32 of both raws, the check at launch: "check (post): ALL PASS".
    - `steps/5_after.txt`: "after: ALL PASS".
98. **"Committed by path: the script; its four outputs (the pool, the drop list, the plans and the gate's record), admitted by a new block in the ignore file that names each; the self-test's and the run's raws; the launch-review raw (the kit, both blind reviews verbatim with their dispositions in the notes, the window's steps as they printed); and RESULTS.md, the entry at the Log's head"** (B:5). CONFIRMED.
    - The docstring (line 18) calls gpool.json "the gate's record".
    - The ignore-file block: item 63. The raw's contents: item 45.
    - Both reviews' dispositions are in the notes (raw §4, lines 645–670).
    - The commit is as planned: item 83.
99. **"which names 26243fb4995179acd38e3cddd5b4de8bbd3ea2a2 in full, records push #35, and carries Code's readings P1-P10 and the reviews' departures for the seat"** (B:5). CONFIRMED against draft (A): lines 7–12 (the hash and push #35), lines 51–59 (the readings) and lines 60–64 (the departures).
100. **"The commit-time count of the home-folder prefix over the staged diff is 0"** (B:7). NOT CHECKABLE before staging. See item 84.
101. **"Nothing ran on a model, the pod or the volume"** (B:7). CONFIRMED. See item 85.
102. **"Not pushed."** (B:7). NOT CHECKABLE: the state at commit. See item 90.
103. **The trailer and the message's form** (B:9). CONFIRMED. The Co-Authored-By trailer is character for character 26243fb's. Draft (B) is ASCII throughout: 0 lines with a non-ASCII byte.

## Observations

1. Review v1 records its departure (a) as "a near-departure", since no process received a marker. Draft (A)'s "declared three" matches the review's list of three. If the seat should see the difference: "(a) one command … refused by the app before it ran (recorded there as a near-departure)".
2. The launch-review raw's head (its line 17) has the same "(read-only; no interpreter; nothing written)" wording as item 31. The notes the raw carries (its line 553) say "no Python". If item 31 is applied, the raw's line is Code's to align or to leave as written.
3. The launch-review raw holds two lines with the two literal path prefixes that `after`'s screen counts as scratch or temporary paths (its lines 419 and 445).
   - They are the steps file's own screen patterns (`kit/gpool_steps.sh` lines 381 and 407), not local roots. The raw's home-prefix count is 0.
   - `after`'s screen covered only the two run raws. A commit-time scan of the launch-review raw for scratch or temporary paths will therefore count these two lines.
4. Draft (A) line 23 lists the end notice among "The steps, each its own call". The notice was a message, not a call, and the raw's §7 gives it a heading of its own. Optional.
5. Draft (B)'s "Committed by path" names the ignore file only inside "admitted by a new block in the ignore file". Draft (A) line 67 lists `.gitignore` among the paths. Optional.
6. Draft (A) line 54's "never regenerates it" is a shade stronger than the notes' "does not regenerate it". The substance is the same.

## Commands run, by kind

- **The Read tool:**
  - drafts (A) and (B);
  - `relay_push35.txt`, `relay_window.txt` and `relay_postrun.txt`;
  - `kit/gpool_steps.sh` and `kit/NOTES.md`;
  - `review/review_v1.md` and `review/review_v2.md`;
  - `scripts/s_pool.py`;
  - `results/raw/2026-12-01_s-gpool_selftest.txt` and `…_run.txt`, whole;
  - `…_launch-review.md`, lines 1–40, 490–549, 668–689, 924–943 and 1296–1453 (the rest was compared by diff);
  - PROPOSAL-s v0.2, lines 39–88 and 127–147;
  - `valence_core/n/sessions.py`, lines 40–119.
- **git, read-only:**
  - `rev-parse` of HEAD and `refs/remotes/origin/main`;
  - `rev-list --left-right --count HEAD...refs/remotes/origin/main`;
  - `log --format` of ids and parents (six commits), and of a3d9f73's subject;
  - the bodies of 26243fb and a3d9f73;
  - `show HEAD:RESULTS.md`, its first 140 lines;
  - `diff --name-only` and `diff -- .gitignore`;
  - `check-ignore -v --no-index`;
  - `ls-files` and `log --format=%h` on `scripts/s_pool.py`;
  - `ls-files -- valence_core/s`, as a count.
- **`shasum -a 256`:**
  - `-c` on `kit/launch_manifest.sha256`, from the kit;
  - `-c` on `kit/skeletons.sha256`, inside BK's folder, reduced to a count of OK lines;
  - digests of the manifest, the files the commit would stage, the spec, the two reviews and the two frozen lists;
  - one digest of BK's 14 files concatenated in `BK_CELLS` order.
- **jq:**
  - `gpool.json`, with its label strings deleted before printing;
  - `pool.jsonl`, `drop_list.json` and `plans.jsonl`, reduced to counts, keys and ids;
  - `.run` of the 14 skeleton files, inside their folder;
  - `jq -n` for every sum in this report.
- **`/usr/bin/grep`:**
  - heading lines of the launch-review raw and of v0.2;
  - definition lines in `schema.py` and `sessions.py`;
  - `-c` counts over the files the commit would stage, and over the drafts: of the home prefix (as `$HOME`), of `after`'s two scratch and temporary path prefixes, and of the guard markers by bracketed, quoted patterns;
  - the script, for fidelity and package-location words;
  - draft (B), for non-ASCII bytes (`LC_ALL=C`);
  - a3d9f73's body, for its item-10 clause;
  - this report, for markers, local roots, address signs, times and ids, by count.
- **Other:**
  - `diff` over `sed -n` line ranges (process substitution), and one `cmp`;
  - `cat` of the six step outputs and the kit's sha256 lists;
  - name-only `ls`;
  - `wc -l`, `cut`, `tr`, `sed`, `printf`, and `tail -c 4 | od -c` on the drafts' last bytes.
- BK's skeleton folder was reached only in rule 4's form: a subshell with a builtin `cd` through the folder glob. Inside it ran `shasum -c`, `jq` and `cat | shasum`, with the 14 file names written out in `BK_CELLS` order in place of the `*.sessions.jsonl` glob. It printed one count, per-file run summaries and one digest.
- No python, node, ruby or perl was run beyond `shasum`. No guard marker appeared in any command's text, path or expanded glob. Nothing ran on a model, a pod or a remote volume, and nothing used the network. Nothing was written except this report.

## Departures

1. **Name-only listings beyond the named files:**
   - the scratch G-POOL folder's top level;
   - the commit folder;
   - the kit's `raw/`, `run/` and `tmp/` subfolders.

   Names only. Nothing in them was opened or digested, except as item 2 of this list says.
2. **One `cmp` of a file the brief does not name:** the commit folder's copy of the launch-review raw, against `results/raw/2026-12-01_s-gpool_launch-review.md`. It printed equality only, and no item above rests on it.
3. **One `git check-ignore -v --no-index` call:** over the four outputs and three names that do not exist, two of them under `data/s/` outside `data/s/pool/`. This is pattern evaluation only, though git may test a name for a folder. Nothing under `data/` was opened, listed or searched. It printed `.gitignore` line numbers and the names given.
4. **A name-only `ls valence_core` and a `git ls-files -- valence_core/s` count (0),** for item 12. `valence_core/`, beyond `n/schema.py` and `n/sessions.py`, is not among the named sources.
5. **Two Edit-tool changes to this report before this final version,** where the brief names the Write tool. They were wording only: they took two literal path prefixes out of observation 3 and the commands list. The report was then rewritten whole with the Write tool. No other file was touched.

Nothing else departed from the rules.

## Dispositions (n-build, after the report)

Each IMPRECISE item and each observation was re-checked at source before it was applied. "Draft (A)" is the entry as committed; the report's line numbers are its draft's.

- **Item 20:** applied. The manifest's list now names its sixth file, `scripts/s_pool.py` (`c44bd05e…2945`, 915 lines).
- **Item 31:** applied as proposed: "(read-only; no interpreter but `shasum`)". Observation 2 is applied in the same words in the launch-review raw's head.
- **Item 55:** applied as proposed: `cue_U` 144/13/3/0.
- **Item 73:** applied as proposed. The readings' heading now gives P1–P10 to the script's docstring and the other two readings to the kit's notes (the launch-review raw §4).
- **The six NOT CHECKABLE items** need no change. The commit-time home-prefix count is counted again over the staged diff before the commit.
- **Observation 1:** applied. Departure (a) now reads "recorded there as a near-departure".
- **Observation 2:** applied (with item 31).
- **Observation 3:** applied. The launch-review raw's head now says that two lines of its §2 hold the scratch and temporary path prefixes as `after`'s own screen patterns, not local roots. The window request names them for the screen.
- **Observation 4:** applied. The end notice now stands apart from the steps that were calls.
- **Observation 5:** left as written. The message names no path, by the coordinating session's rule, and the ignore file stays named by its role.
- **Observation 6:** applied: "does not regenerate it", the notes' words.
- **The report's five departures** are declared in draft (A)'s departures, for the seat.
