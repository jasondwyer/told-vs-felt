# Blind check: disclosure_C_v_check.md (C in full, PI date 2026-11-16)

**The report file was not written.** The Write tool refuses report files from subagents ("Subagents should return findings as text"), so `c16/blind/report.md` does not exist. The report is returned whole here. My working extracts are in `c16/blind/`.

The note: `scratchpad/c16/disclosure_C_v_check.md`, sha256 d3a31740…4d01, 297 lines. Both match the brief. I changed nothing in the repository.

**How I checked.** I extracted every Bash tool_use from the main transcript and from the seven subagent files (each named one by one), filtered to 2026-11-16 at UTC−5, and numbered them in file order with `jq -n '[inputs…]'`. Main: 253 calls. Subagents: 20 / 33 / 70 / 117 / 37 / 30 / 48. I read every command whole, together with its tool result. Commands whose text holds a marker were found with jq `test($mk;"i")` on the bracketed pattern. I rebuilt each script as it stood at each run from the Write/Edit inputs and heredocs, and checked that every Edit succeeded. Windows come from the `<cross-session-message` records and this session's SendMessage inputs. Background runs were checked against their task notifications. Code was read with `git show <rev>:<path>` on marker-free paths only.

C = CONFIRMED, I = IMPRECISE, NC = NOT CHECKABLE. Times are UTC.

## Items

| # | Claim (short) | Verdict | Evidence |
|---|---|---|---|
| 1 | W1: `--selftest`, one at a time; holds #80 | C | Grant 07:23:11, release 07:23:26. Only #80 falls inside. |
| 2 | W2: the same, after review round 1; holds #89 | C | Request after #86 cites round 1. 07:39:11 to 07:39:24. Only #89 inside. |
| 3 | W3: after round 2; holds #95 | C | 08:04:13 to 08:04:24. Only #95 inside. |
| 4 | K1 (9464f61): none | C | 08:35:13 to 08:35:58 holds #100–#104. None puts a marker in an argv. |
| 5 | W4: pre-run check, then one run; holds #109, #111 | C | 13:27:43 to 13:29:07 holds #109, #110 and #111. #111 (background) completed 13:28:31. #110 holds no marker. |
| 6 | W5: one process; holds #195 | C | 17:52:36 to 17:52:52. |
| 7 | W6: runner, then self-test of record; holds #206, #208 | C | 18:21:38 to 18:22:20. #206 completed 18:21:49. #207 (no marker) also falls inside. |
| 8 | K2 (1ceebbf): none | C | #220–#225. The script runs #221 and #223 put no marker in any argv. |
| 9 | W7: counters step; holds #227 | C | Granted inside the 18:53:24 message ("Counters step window granted now"), released 18:53:40. #227 completed 18:53:29. #228 (no marker) also falls inside. |
| 10 | K3 (922d7a3): none | C | #232–#235. |
| 11 | K4 (679122e): #246, #248, #249, #251 | C | Holds #246–#251. #247 and #250 hold no marker. |
| 12 | No Python outside windows except #28 | C | Python runs only in #28 ×2; #80, #89, #95, #195, #206, #208; and through the #111 and #227 scripts. |
| 13 | No subagent marker command inside a window | C | No subagent command of any kind falls inside any window. |
| 14 | #28: two `python3 -c`, miniconda, loop of two, names its unit, before any request, declared "harmless" | C | Ran 05:35:00. #34's `which` gives the miniconda interpreter. The first request was at 05:38:43. 9464f61:RESULTS.md lines 93–99 hold the declaration. |
| 15 | Venv python: eight processes under `nice`, "each in its own window, as granted" | I | Eight is right and the windows are right. But W6 held two processes (#206, #208). |
| 16 | #111's argv names the unit, lock, decisions file, three checkpoints | C | run_dpo.zsh (Write after #45, never edited), lines 10–13. |
| 17 | #206: runner in-process, starts nothing | C | run_mutants.py has no subprocess; it execs the script source. |
| 18 | #227's argv names the three units | C | #226's heredoc. |
| 19 | #111's Python child via `production_env()` → `closure()`, lines 1836/1909 at 645bd3f | C | Path: `run_verdicts_p` (p_analyze:172) → `production_env()` → `closure()`. `closure()` is defined at 1828; its `subprocess.run` is at 1836; it is called at 1909. run.stdout line 1 shows that `sys.executable` is the venv path. |
| 20 | #111's git children "may name" the adapter file, the runner files or the unit's files | I | At 645bd3f, `main` runs `binding_problems(canonical=True)` (p_analyze:728) before dispatch. That runs `gcal.committed_problems()`, which calls `m_stages._committed` on every valence_core/m/*.py (18 files, both runner files among them) and on the adapter file. Each passing call runs `git cat-file -e`, `git ls-tree -z` and `git cat-file blob` with the path. The run exited 0, so **at least 9 git children with a marker in argv ran in W4**. That is certain, not "may". |
| 21 | Counters script: "its one child is gate 4's git rev-parse and hash-object on two paths (line 449 at 1ceebbf)", for #80, #89, #95, #195, #208, #227 and under #206 | I | At 1ceebbf only `run()` reaches gate 4 (line 641). Gate 4 starts **four** git processes (two commands × two marker-free paths), and does so in #227 only. In every `--selftest` run, the self-test's calls of `run()` stop at gate 1 (lines 937–946), so no child starts. At 9464f61 gate 4 covers one path. #195 ran an intermediate version (f148bf3f…) that is neither commit; rebuilt from the edits, it adds no process start. Run 1's version has no process start at all; run 2's adds the gate-4 helper. The conclusion holds: no child carries a marker. |
| 22 | None of the p or m functions it calls starts a process | C | Process-start sites at 1ceebbf: p/guard.py:271, p/stage.py:356, 3013, 3039, 3040, p/gshape.py:228, m/stages.py:397, m/guard.py:896. None is reached from the functions the script calls (module scan plus the bodies of the three call-log functions; not a full call graph). The exec'd task_correct script imports no subprocess. |
| 23 | 253 main calls, `#N` in file order | C | |
| 24 | Named files hold marker words | C | |
| 25 | §2.1: 74 by text | C | My test returns exactly the note's 74 ordinals. |
| 26–41 | #3; #19; #21; #25; #28; #29/#30; #34; #36; #38/#39; #44/#53; #45; #52; #64; #66; #67/#238; #71/#187 | C | Each count verified as written. |
| 42 | #74 "the decisions file built and checked"; jq 9, shasum 1 | I | The counts are right as written. But #74 built only the *expected* copy in scratch; the instruct session built the decisions file. Also, the && chain stopped at the first `jq -e .` (parse error), so `D` was never set. As run, only the two reads of the siblings' inputs carried a marker. |
| 43–46 | #75; #76; #77; #80/#89/#95/#195/#206/#208 | C | |
| 47 | #87, #88 jq 9 each | I | **Neither call ran.** Each result is the auto-mode classifier's "gave no verdict (error)" refusal, so no zsh or jq started and no argv existed. The same loop ran later as #200. The note counts 2 zsh and 18 jq for them without saying they never ran. |
| 48–66 | #200; #92/#97; #121; #122/#142/#169; #123/#141; #129; #130/#131; #132; #133/#134/#136; #135/#138/#160; #137; #143; #149; #150; #151; #153; #158; #159; #162 | C | |
| 67 | #165, #166 grep 3 each | C | Right as written. But in #165 zsh stopped at the `precheck*.out(N)` glob ("no matches found"), so its three greps never started; #166 re-ran them. |
| 68–77 | #174; #189; #226/#229; #241; #243; #244; #246; #248; #251; #252 | C | |
| 78 | #37 precheck v1: git 7, shasum 9, grep 5, jq 2, cmp 1 (branch-dependent) | C | As run, the `-f` test failed, so the cmp and the then-branch did not start. |
| 79 | #83 (v2), #106 and #109 (v3): git 9, shasum 9, grep 5, jq 1 each | C | v3 adds only an `export`. All three runs passed. |
| 80–82 | #111 python 1; #227 python 1; #249: shasum 7, grep 4, cmp 2, git 9 | C | |
| 83 | #154 glob: 11 marker names; grep 1 | C | #121's listing gives five: three campaign raws and two sibling run raws. HEAD at #154 was 645bd3f, whose tree holds the six 11-14 lock drafts; no commit up to 679122e touched an 11-14 raw. |
| 84–85 | Subagent totals and labels; 88 by text plus 6 by expansion | C | The text set equals my test exactly. |
| 86–156 | Every subagent bullet: a3986d#19; a1bdd6#3, 12, 24, 27, 30/32; a87d96#3, 27, 28/30, 29/31, 33, 41, 42, 43, 48, 50, 51, 52, 53, 59, 60, 62, 67; ae96fd#5, 9, 10/12/13/15/18/22/29, 11, 14/17/19/20/21/23/24/27/106, 16, 25/26, 28, 30, 33, 41, 42, 43, 44, 45, 46, 56, 57, 62, 68, 69, 78, 79, 80, 90, 93, 94, 98, 107, 108, 111; acf2b6#13/32, 21, 35; ab9709#13, 16, 20, 23; a17843#6, 7/8/29/43, 22, 24/42, 25, 26, 31, 32, 45, 46 | C | 71 items, all equal. a87d96#51/#52 were checked against the committed decisions input (blob 2952e05c = f8eac889…b5e2): prefixes 1, 2 and 4 hold the name; decisions 1–5 hold it whole. ab9709#20: run 2's stdout rebuilt at 58062a64…7591 gives 44 PASS names, of which 18 have 45-character prefixes naming a unit. |
| 157 | Subagents ran no Python | C | |
| 158–159 | Main other 171; the 12 script runs put no marker in any argv | C | All rebuilt scripts checked; markers appear only in print builtins or comments. |
| 160 | Main split 69 / 8 / 82 | NC | Depends on definitions. My parser gives 48 / 8 / 103; a raw-text screen gives 81 / 11 / 67. |
| 161 | Subagents other 261 | C | |
| 162 | Subagent split 87 / 10 / 164 | NC | My parser gives 49 / 13 / 199; a raw-text screen gives 92 / 14 / 155. |
| 163 | No git hooks | C | Only `*.sample` files; `core.hooksPath` is unset. |
| 164–166 | §5 totals as written; "#111's children not counted" | C | My recomputation is equal. |
| 167–170 | §6: the sibling raws were untracked then, later added in 9662468 (instruct) and 8a7cdf8 (sft); nine summed counts printed with `-h`; 679122e R:92 holds the sentence; "not exact" | C | |
| 171 | §7 limits | C | Each is a real limit; see observations 6 and 7. |
| 172 | No other marker command known | C | My completeness pass found none. |

(Rows 26–41, 43–46, 48–66, 68–77, 80–82, 84–85, 86–156, 158–159, 164–166 and 167–170 each group consecutive item numbers, one per bullet listed.)

## Completeness findings

No 2026-11-16 Bash command was missed, in the main session or in any subagent.
- Every unquoted glob was resolved: #5 and a17843#26 (valence_core/p, no marker names); #165 and ae96fd#63 (no match).
- Data-fed loops were checked against their data: the mutant `old` strings in acf2b6#34, ab9709#17 and #203 hold no marker.
- No classifier-refused call (a1bdd6#10, #11, #23) held a marker.

Marker-bearing **processes** the note does not count:
- #111's children: at least 1 Python child and **at least 9 git children** (item 20).
- `nice`: 8 invocations, each with the venv path in its arguments. The note folds them into "python" by process.

## Recomputed totals (§5)

| | Note | Mine, as written | Main, as run |
|---|---|---|---|
| Main zsh | 74 | 74 | 72 (−2: #87/#88) |
| jq | 103 | 103 | 77 (−18 #87/#88, −7 #74, −1 #37) |
| grep | 59 | 59 | 56 (−3 #165) |
| git | 59 | 59 | 59 |
| shasum | 52 | 52 | 50 (−1 #74, −1 #37) |
| cmp | 7 | 7 | 6 (−1 #37) |
| sed / wc / cp / cat | 7 / 3 / 3 / 1 | 7 / 3 / 3 / 1 | same |
| venv python / python3 | 8 / 2 | 8 / 2 | same |
| Subagent zsh | 88 | 88 | (all 94 subagent marker commands executed; && links not audited) |
| jq / grep / shasum / sed | 108 / 91 / 25 / 15 | same | |
| git / wc / cat / ls / cmp / awk | 6 / 4 / 3 / 3 / 1 / 1 | same | |

## Observations

1. The "as written" counts include work that never started: all of #87 and #88 (refused), #165's three greps (shell abort), seven of #74's nine jq and its shasum, and #37's branch. The note's rule names && links and branches only. It does not say so for #87, #88 or #165.
2. Item 20: the 9 git children naming the adapter file and both runner files could be counted as a lower bound, instead of "may".
3. Item 21: gate-4 git children run only in `run` mode. #195's version is a third version the note did not read; its limit names only runs 1 and 2.
4. `nice` (8) is folded into "python" by process. The stated rule counts program invocations.
5. §6 applies equally to 679122e's commit message, line 14: "No sibling unit's VERDICTS output or raw was opened."
6. §7, ae96fd#93: the limit can be closed. ae96fd#1 (13:49) and ae96fd#115 (14:14) both list the scratch draft named for the unit, before and after #93 (14:02).
7. §7, #154: an untracked 11-14 file would also be missed, since the 11-14 names come from the tracked tree.
8. §4 marks "(K1)" for #100–#102 only; #221 and #223 also ran in K2, #233 in K3 and #247 in K4. No count changes.
9. `closure()` is defined at line 1828; line 1836 is its `subprocess.run` call.

## Own departures

- **Three commands I sent held a marker word in their text.** Two used an upper-case variant inside a grep pattern (a constant's name). One used two variants plain inside a sed masking expression. The auto-mode classifier refused all three before they ran, so no process started and no argv held them. The text remains in my transcript's tool calls. I rewrote each without the word.
- Otherwise none. No marker word was in any command that ran. I globbed no marker-named folder and ran no interpreter beyond jq, awk, sed and bc. I set `GIT_OPTIONAL_LOCKS=0` on every git call, ran no whole-tree status, and made no repository write. My only files are in `c16/blind/`.
- Reads, disclosed for the seat:
  - the unit's own committed decisions input, by blob id at db2e821 (found with `git ls-tree db2e821 -- data/p/verdicts/`; the path was never passed);
  - this session's r1r2 self-test raw at 1ceebbf;
  - the sibling run raws' names only, from `git log --name-only`.
- A `git grep … -- valence_core/` printed lines from valence_core/mf3 code (not data/mf3). I opened no sibling output or run raw, no data/*/reports or ckpt, no Q-F3 raw and no memory file.

**Count:** 172 items: 165 CONFIRMED, 5 IMPRECISE (15, 20, 21, 42, 47), 0 FAIL, 2 NOT CHECKABLE (160, 162).
