# The dpo VERDICTS session: C in full, PI date 2026-11-16 (each command, its window, its expansions)

For the coordinating session to route: the PI's routing of 2026-11-30, section M, item 6 ("yes"); the seat's raw of
2026-11-30, §4 item 3. Nothing here is applied, and nothing in the repository was changed. It completes C of this
session's note of 2026-11-29 (`19d8f101…02ea`), which gave counts only. Written on 2026-11-30 and 2026-12-01; §8
gives its blind check and what was applied from it.

**Form.** By class, with no marker word plain (the form note). The names used below:
- *the unit* is the dpo unit; *named for the unit* is a path whose name holds the unit's name: its two outputs and its
  decisions file under data/p/verdicts, its p reports, reads files and checkpoints, m's NOT-RUN record for it, its
  campaign raw, run raw and values-check raw, and the scratch draft of its decisions file;
- *p's lock* is the unit's LOCK-p file and *the three locks* are the three units';
- PROPOSAL-p's, ADDENDUM-p1's and ADDENDUM-m1's files, *the adapter file* and *m's two runner files* each hold a
  marker word in their names;
- *the venv's python* is the external repository's venv interpreter, called by path; its folder name holds two marker
  words;
- *the family's name* is a stage, arm, constant or heading label that names the model family.

**Method.** The record is this session's transcript and its seven subagents' transcripts, read by jq. A command is one
Bash call, numbered in transcript order among the calls of the PI date (the laptop's local date, UTC−5): `#N` in the
main transcript (253 calls), `<id>#N` in a subagent's (§3). For every command I read its text and its expansions
(globs, loops, variables, substitutions). For each script it ran, I read the script as it stood at that run, rebuilt
from the transcript's Write and Edit calls or its heredoc. For each Python program, I read the code paths that start a
process. The Bash tool runs a call as `zsh -c '<text>'`, so a marker word in a call's text is in that zsh's argv
("zsh" below).

**Counts are as written:** one per program invocation whose arguments hold a marker word, with loops multiplied by
their iterations. A link of an `&&` chain, a branch, or a whole call that the tool refused before it ran is counted
whether or not it ran. Where the output shows that a part did not run, the line says so, and §5 also gives the main
session's totals as run.

## 1. The windows, and the Python processes in them

The windows, rebuilt from the messages both ways (each from the coordinating session's grant to this session's
release):

| window | granted for | commands in it with a marker in argv |
|---|---|---|
| W1 | the counters script's `--selftest`, one invocation at a time | #80 |
| W2 | the same, after review round 1 | #89 |
| W3 | the same, after review round 2 | #95 |
| K1 | the commit window of `9464f61` | none |
| W4 | the dpo `verdicts` run: the pre-run check, then one invocation | #109 (the check, shell only), #111 |
| W5 | the self-test of the R1/R2 edit, one process | #195 |
| W6 | two processes in turn: the mutant runner, then the self-test of record | #206, #208 |
| K2 | the commit window of `1ceebbf` | none |
| W7 | the counters step, one process | #227 |
| K3 | the commit window of `922d7a3` | none |
| K4 | the commit window of `679122e` | #246, #248, #249, #251 |

No Python ran outside these windows except #28's two processes. No subagent command with a marker in argv ran inside a
window.

- **#28: two `python3 -c` processes**, the miniconda python3 (not the venv), in a loop over two units. Each read one
  of m's NOT-RUN records (the sft unit's and the instruct unit's), and each `-c` text names its unit. **No window:**
  they ran before any window was asked for. Declared in `9464f61`'s entry ("harmless", the coordinating session).
- **The venv's python, eight processes.** Each was started as `nice -n 19` with the venv's path among its arguments,
  and nice then exec'd the interpreter in the same process: eight nice argvs and eight python argvs, one process each.
  Each ran in a window as granted; W6 held two, in turn:
  - #80 (W1), #89 (W2), #95 (W3): the counters script's `--selftest`, runs 1–3;
  - #111 (W4), by `run_dpo.zsh`: the one `verdicts` invocation, whose argv names the unit, p's lock, the decisions
    file and the three checkpoints;
  - #195 (W5): the self-test of the R1/R2 edit;
  - #206 (W6): the mutant runner (`run_mutants.py`, in scratch), which runs each mutant in-process and starts nothing;
  - #208 (W6): the self-test of record;
  - #227 (W7), by `run_counters.zsh`: the one counters step, whose argv names the three units.
- **Their child processes.** These are not shell expansions. They are listed because a child started by
  `sys.executable` carries the venv's path in its command line.
  - #111 (W4), by the code at its pin (`645bd3f`):
    - m's `production_env()` computes the import closure in a child started as `sys.executable -I -B -c …`
      (`scripts/m_analyze.py`: `closure()` is defined at line 1828, its `subprocess.run` is at line 1836, and it is
      called at line 1909). So at least one Python child with the venv's path ran inside W4.
    - Before the dispatch, p's `binding_problems(canonical=True)` calls `gcal.committed_problems()`, which checks
      every file of m's package (both runner files among them) and the adapter file with `m_stages._committed`. Each
      check that passes runs three git children with the path (`cat-file -e`, `ls-tree -z`, `cat-file blob`), and
      the run exited 0. So at least nine git children with a marker word in argv ran inside W4.
    - **Not counted beyond these:** m's verdicts path was not traced call by call.
  - The counters script: at `1ceebbf` only `run()` reaches gate 4 (line 641), whose `git rev-parse` and
    `git hash-object` on two paths that hold no marker start four git processes (line 449). That happened in #227
    only. In the `--selftest` runs (#80, #89, #95, #195 and #208, and in-process under #206), by the blind check's
    reading (lines 937–946 at `1ceebbf`), the self-test's calls of `run()` stop at gate 1, so no child starts. None of
    the p or m functions it calls starts a process. By the blind check (§8), which also rebuilt the versions that runs
    1 and 2 and #195 ran, none of them adds a process that carries a marker.

## 2. The main session: 82 commands with a marker in argv

74 by their text (§2.1), 7 by a script they ran (§2.2) and 1 by a glob (§2.3). "—" is outside any window.

### 2.1 By their text: 74 commands, each with zsh and the programs named

- #3 (—): wc of eight files, among them p's lock, PROPOSAL-p's file and ADDENDUM-p1's file. wc 1
- #19 (—): git check-ignore of three paths named for the unit, and git check-attr of one. git 2
- #21 (—): cat of m's NOT-RUN record for the unit. cat 1
- #25 (—): shasum of p's lock and of PROPOSAL-p's, ADDENDUM-p1's and ADDENDUM-m1's files; a scoped git status naming
  the adapter file, p's lock, PROPOSAL-p's file and ADDENDUM-m1's file. shasum 1, git 1
- #28 (—, Python, §1): the two `python3 -c`, and a sed of ADDENDUM-m1's file. python3 2, sed 1
- #29, #30 (—): grep of RESULTS.md for m's NOT-RUN heading, which names the three units. grep 1 each
- #34 (—): grep of the campaign copy-back raw for the unit's name. grep 1
- #36 (—): jq with m's validator rules over the scratch decisions draft (named for the unit; the filter names the
  units), and jq of m's NOT-RUN record for the unit and of the draft. jq 3
- #38, #39 (—): jq of the unit's campaign p-report. jq 1 each
- #44, #53 (—): jq of the unit's campaign report. jq 1 each
- #45 (—): wc and sed of the unit's campaign raw. wc 1, sed 1
- #52 (—): grep of RESULTS.md for G-F0m's heading (the family's name). grep 1
- #64 (—): jq of the unit's time and qual p-reports, in a loop of two. jq 2
- #66 (—): grep of m's two runner files, and grep over `valence_core/m/*.py`, whose glob includes both. grep 2
- #67, #238 (—): sed of a runner file. sed 1 each
- #71, #187 (—): jq of the unit's three p-reports, in a loop. jq 3 each
- #74 (—): the expected decisions built in scratch, and the decisions file (built by the instruct session) checked;
  the jq -n filter and the path name the unit, and a loop reads the two siblings' inputs. jq 9, shasum 1 as written.
  As run, the `&&` chain stopped at its first jq (a parse error), so only the loop's two reads of the siblings' inputs
  held a name: jq 2. #75 re-ran its first part.
- #75 (—): the expected decisions rebuilt (the jq -n filter names the unit). jq 1
- #76 (—): the decisions file checked (#74's second half). shasum 1, jq 8
- #77 (—): shasum and a scoped git status of the decisions file (its wc reads by redirection). shasum 1, git 1
- #80 (W1), #89 (W2), #95 (W3), #195 (W5), #206 (W6), #208 (W6): the venv's python (§1). python 1 each
- #87, #88 (—): jq over the nine p-reports (three units × three stages), each refused by the tool before it ran (its
  auto-mode check gave no verdict), so no process started. jq 9 each as written; none as run.
- #200 (—): the same loop, run. jq 9
- #92, #97 (—): the self-test raw composed by heredoc (the text names the family and the venv's path). zsh only
- #121 (—): wc of ADDENDUM-p1's file, PROPOSAL-p's file, p's lock and two other files. wc 1
- #122, #142, #169 (—): grep of PROPOSAL-p's file (#122) or of p's lock (#142, #169). grep 1 each
- #123, #141 (—): sed of PROPOSAL-p's file. sed 1 each
- #129 (—): shasum and jq of the unit's two outputs, in a loop. shasum 2, jq 2
- #130, #131 (—): jq of the unit's VERDICTS output, five reads. jq 5 each
- #132 (—): the same, three reads. jq 3
- #133, #134, #136 (—): jq of the outputs, two reads. jq 2 each
- #135, #138, #160 (—): jq of an output (#135, #138) or of the unit's campaign p-report (#160). jq 1 each
- #137 (—): jq of the unit's secondary output, four reads. jq 4
- #143 (—): grep of RESULTS.md for the gate stages' headings (the family's name). grep 1
- #149 (—): jq of the unit's three reports, in a loop. jq 3
- #150 (—): jq of two of the unit's reports (the filter names the sham arm's template). jq 2
- #151 (—): grep whose pattern names an L0 row of the family. grep 1
- #153 (—): grep of the unit's campaign raw, twice. grep 2
- #158 (—): build_runraw.zsh, written by heredoc (its text names the unit) and run; inside it, only print builtins
  hold the name. zsh only
- #159 (—): the run raw (named for the unit) placed: cp, cmp, shasum and a scoped git status. cp 1, cmp 1, shasum 1,
  git 1
- #162 (—): jq of the secondary output, five reads (the filters name the arms). jq 5
- #165 (—): grep of p's lock, three times. grep 3 as written; none as run, because zsh stopped at an earlier glob
  that matched nothing, before the greps.
- #166 (—): the same greps, re-run. grep 3
- #174 (—): the run raw replaced: shasum twice, cp and cmp. shasum 2, cp 1, cmp 1
- #189 (—): grep over 14 package files, in a loop, whose import pattern names one marker word as a module. grep 14
- #226, #229 (—): run_counters.zsh written by heredoc and a memory note appended (#226); the counters raw composed by
  print builtins (#229). Both texts name the venv's path and the units. zsh only
- #241 (—): an entry check in which one grep took a quote naming two units as its pattern. grep 1
- #243 (—): build_entries_vc.zsh, written by heredoc (a comment names the values-check raw) and run; inside it, none.
  zsh only
- #244 (—): the commit message, written by heredoc (it names the unit), and a cmp of the run raw. cmp 1
- #246 (K4): a scoped git status naming four paths named for the unit, and cp and cmp of the values-check raw. git 1,
  cp 1, cmp 1
- #248 (K4): git add of the commit's five paths, four of them named for the unit. git 1
- #251 (K4): the post-commit check: git rev-parse and git hash-object over those four paths, and a scoped git status.
  git 9
- #252 (—): a memory note appended, and a sed -i of the memory index with a replacement naming the arm. sed 1

### 2.2 By a script they ran: 7 commands whose zsh text holds no marker

- #37 (—): precheck_dpo.zsh, its first version. git 7, shasum 9, grep 5, jq 2, cmp 1 as written. As run, its `-f`
  test failed, so the cmp and the then-branch's jq and shasum did not start: shasum 8, jq 1, cmp 0.
- #83, #106 (—) and #109 (W4, before #111): precheck_dpo.zsh, its second and third versions. git 9, shasum 9, grep 5,
  jq 1 each. That is: a scoped git status naming the unit's files; shasum of p's lock, of PROPOSAL-p's, ADDENDUM-m1's
  and ADDENDUM-p1's files and of the campaign checkpoint; per checkpoint, git hash-object, git rev-parse and shasum;
  grep of p's lock for five digests; git and shasum of the decisions file; and a jq of it whose filter names the
  units.
- #111 (W4): run_dpo.zsh, the `verdicts` invocation (§1). python 1
- #227 (W7): run_counters.zsh, the counters step (§1). python 1
- #249 (K4): precommit_dpo.zsh, over the commit's four paths named for the unit. shasum 7, grep 4, cmp 2, git 9

### 2.3 By a glob: 1 command

- #154 (—): grep -o over `results/raw/2026-11-1[456]_*.txt` and `…*.md`. By #121's listing (the same sitting, before
  it) and the tracked tree, the glob matched 11 names holding a marker word: the three units' campaign raws, two
  sibling VERDICTS run raws (then untracked), and the six lock drafts of 2026-11-14. grep 1

## 3. The subagents: 94 commands with a marker in argv, and no Python

88 by their text, 6 by an expansion (marked). None ran in a window. By subagent, in the order they ran:

**a3986d, the counters script's first blind code review** (20 commands):
- #19: grep over 13 files in a loop, among them m's two runner files. grep 2

**a1bdd6, its second blind code review** (33 commands):
- #3: wc of ten files, among them a runner file. wc 1
- #12: git log of the sft unit's three p-reports. git 1
- #24: grep of p's lock, then grep of each of the three locks, twice. grep 7
- #27 (glob): grep over `valence_core/m/*.py`, which includes both runner files. grep 1
- #30, #32: grep whose pattern names the family's constants. grep 1 each

**a87d96, the blind values-check of the counters commit's texts** (70 commands):
- #3: shasum of nine files, among them the three units' decisions files. shasum 1
- #27: grep of each of the three locks. grep 3
- #28, #30: grep of p's lock. grep 2 (#28), grep 1 (#30)
- #29, #31: sed of p's lock. sed 1 each
- #33: shasum of six reads files named for the units (two stages × three units). shasum 6
- #41: grep of a listing for the unit's name. grep 1
- #42: jq over nine p-reports, two per file. jq 18
- #43: jq over six p-reports, three per file. jq 18
- #48: `test -x` of the venv's python (a builtin). zsh only
- #50: jq of the decisions file, four reads. jq 4
- #51: jq of the decisions file twice, and a loop of greps whose pattern is each decision's first 60 characters (three
  of the six name the family). jq 2, grep 3
- #52: jq of the decisions file, and a loop of greps whose pattern is each decision whole, twice (five of the six name
  the family). jq 1, grep 10
- #53: ls of `PROPOSAL-p*` (the glob gives PROPOSAL-p's file), and grep of PROPOSAL-p's file. ls 1, grep 1
- #59: git log of the decisions file, and a scoped git status naming the three locks. git 2
- #60 (glob): ls of `valence_core/m/*.py` (both runner files), and cat of each file in a loop. ls 1, cat 2
- #62: three greps whose quote names G-F0m's stage (the family's name). grep 3
- #67: jq of the decisions file (the filter names the unit). jq 1

**ae96fd, the blind values-check of the unit's entries, pass 1** (117 commands):
- #5: shasum and cmp of the run raw. shasum 1, cmp 1
- #9: shasum of the unit's two outputs and decisions file, and jq of each output. shasum 1, jq 2
- #10, #12, #13, #15, #18, #22, #29: jq of an output. jq 1 each
- #11: jq of the VERDICTS output, and a sed whose expression names the unit. jq 1, sed 1
- #14, #17, #19, #20, #21, #23, #24, #27, #106: jq of the outputs or the decisions file, two reads. jq 2 each
- #16: jq of the VERDICTS output, three reads. jq 3
- #25, #26: jq of the secondary output, three reads (the filters name an arm). jq 3 each
- #28: jq of the decisions file, in a loop of six. jq 6
- #30: shasum of 20 files in a loop, 14 of them named for a unit or holding a marker word in their names. shasum 14
- #33: git rev-parse and git log of the decisions file. git 2
- #41: wc and grep of PROPOSAL-p's file. wc 1, grep 1
- #42: sed of PROPOSAL-p's file, in a loop of seven. sed 7
- #43: wc and cat of ADDENDUM-p1's file. wc 1, cat 1
- #44: sed of PROPOSAL-p's file. sed 1
- #45: wc and grep of p's lock, then more greps of it, among them a loop over five digests. wc 1, grep 8
- #46: grep and sed of p's lock. grep 1, sed 1
- #56: grep of the unit's campaign raw and of its run raw, and grep of the copy-back raw for the unit's campaign
  checkpoint. grep 3
- #57: grep whose pattern names p's lock. grep 1
- #62 (glob): grep over `valence_core/m/*.py`, which includes both runner files. grep 1
- #68: quotes naming G-TIME's and G-F0m's stages written to a pattern file by printf (a builtin), then grep -F -f.
  zsh only
- #69: grep of p's lock, twice (the patterns name the family's stages). grep 2
- #78: grep of a listing for the unit's name, and jq of the unit's qual report. grep 1, jq 1
- #79: jq of the unit's reports, four reads (the filter names the sham arm's template). jq 4
- #80: jq of the unit's two campaign reports, in a loop. jq 2
- #90: grep of ADDENDUM-m1's file. grep 1
- #93 (glob): grep -l over the scratch folder's `*`, which included the scratch decisions draft named for the unit
  (ae96fd#1's and ae96fd#115's outputs list it, before and after #93). grep 1
- #94: grep of p's analyzer whose pattern names the adapter file. grep 1
- #98: a scoped git status naming four paths named for the unit. git 1
- #107: sed of p's lock. sed 1
- #108: grep of the unit's campaign raw, twice. grep 2
- #111: grep of PROPOSAL-p's file, twice (one pattern names the unit's entry). grep 2

**acf2b6, the blind code review of the R1/R2 change, with mutants** (37 commands):
- #13, #32: grep of a runner file (#13's pattern also names the family). grep 1 each
- #21: two greps of the seat's raw; the first one's quote names G-TIME's and G-F0m's stages. grep 1
- #35: grep of p's stage module whose pattern names the sft unit's call log. grep 1

**ab9709, the blind values-check of the R1/R2 commit's texts** (30 commands):
- #13: jq over the nine p-reports, in a loop. jq 9
- #16: ls of the venv's python, by path. ls 1
- #20 (loop): one grep per name of the self-test's 44 PASS lines, each taking the name's first 45 characters as its
  pattern; 18 of these name a unit. grep 18
- #23: two greps of listings whose pattern names a runner file. grep 2

**a17843, the blind values-check of the unit's entries, pass 2** (48 commands):
- #6: jq and shasum of the VERDICTS output. jq 1, shasum 1
- #7, #8, #29, #43: jq of the VERDICTS output. jq 1 each
- #22 (glob): grep over `valence_core/m/*.py` and `valence_core/p/*.py`; the first glob includes both runner files.
  grep 1
- #24, #42: grep of four m files, among them a runner file (#24), or of the runner file (#42). grep 1 each
- #25: sed of a runner file. sed 1
- #26: grep over p's modules whose pattern names the family's runner. grep 1
- #31: shasum of PROPOSAL-p's file and PROPOSAL-m's, and grep of PROPOSAL-p's file. shasum 1, grep 1
- #32: sed of PROPOSAL-p's file. sed 1
- #45: awk of the counters raw whose program names the unit. awk 1
- #46: grep of m's stages module whose pattern names the family's session runner. grep 1

## 4. Checked, and no marker reached any argv

- **The main session's other 171 commands,** each read:
  - 12 are script runs whose scripts put no marker in any argv: #100, #101 and #102 (K1), #221 and #223 (K2), #233
    (K3), #247 (K4), and #173, #177, #212, #215 and #230 (outside any window);
  - in none of the other 159 does a glob, variable, loop or substitution put a marker word in an argv.
- **The subagents' other 261 commands,** each read: in none does a glob, variable, loop or substitution put a marker
  word in an argv.
- The repository has no git hooks, so `git commit` started nothing.

## 5. Totals, as written and as run

- **Main session, as written:** 74 zsh texts. Other programs: jq 103, grep 59, git 59, shasum 52, cmp 7, sed 7,
  wc 3, cp 3 and cat 1. Python: the venv's python 8 (W1 to W7, as §1; each first ran as nice, so nice 8) and python3
  2 (no window; declared).
- **Main session, as run:** 72 zsh texts; jq 77, grep 56, git 59, shasum 50, cmp 6, sed 7, wc 3, cp 3 and cat 1; the
  same Python. The differences are #87 and #88 (refused), #165's greps, #74's chain and #37's branch.
- **Subagents:** 88 zsh texts. Other programs: jq 108, grep 91, shasum 25, sed 15, git 6, wc 4, cat 3, ls 3, cmp 1
  and awk 1. No Python. All 94 commands ran; their `&&` links were not audited for runs.
- **#111's children:** at least 1 Python child and at least 9 git children with a marker word in argv, inside W4
  (§1). Any more are not counted.

## 6. An observation found in passing, outside the class (for the seat; not applied)

#154's glob matched two sibling VERDICTS run raws, which were then in the working tree, untracked: the instruct unit's
(committed later in `9662468`) and the sft unit's (in `8a7cdf8`). `grep -o -h` read them for root placeholders. Its
output was nine counts of placeholder forms, summed over every file it matched.

The dpo VERDICTS entry (`679122e`, R:92 there) says "Code has opened no sibling's VERDICTS output or VERDICTS raw",
and `679122e`'s commit message (its line 14) says "No sibling unit's VERDICTS output or raw was opened." By #154,
neither is exact for those two raws. What the command showed was those counts, and nothing of either unit.

## 7. Limits

- The counts are as written, with the main session's as-run totals beside them (§5). The subagents' `&&` links were
  not audited for runs.
- #111's children are counted only as lower bounds (§1).
- #154's matches are taken from #121's listing and the tracked tree. An untracked file of 2026-11-14, or a file placed
  between #121 and #154, would be missing from them.
- The versions of the counters script that runs 1 and 2 and #195 ran were rebuilt by the blind check, not by Code
  (§1).

Code knows of no other command of 2026-11-16 with a marker word in its argv, beyond #111's children not counted.

## 8. The blind check

A fresh subagent with no part in the drafting checked the draft (sha256 `d3a31740…4d01`, 297 lines) against the
transcripts and the repository. Its brief bound it to the same rules: no marker word in any argv; no interpreter but
jq, awk, sed and bc (shasum allowed by name); nothing under data/mf3; no checkpoint or report content; no sibling's
outputs or run raws; no Q-F3 raw; read-only.

Its report is the companion file `2026-12-01_dpo-session_C-full-disclosure_blind-check.md` (sha256 `42ea0a65…bfd1`,
115 lines), verbatim as it returned it. The Write tool refused the checker a report file, so Code saved the report
from its transcript. The report quotes UTC clock times from the transcript; this note gives none.

- **Result:** 172 items: 165 CONFIRMED, 5 IMPRECISE (15, 20, 21, 42, 47), 0 FAIL and 2 NOT CHECKABLE (160, 162).
  Nine observations. It found no missed command.
- **Applied:** items 15 (W6's two processes), 20 (#111's nine git children, as a lower bound), 21 (gate 4 only in
  #227), 42 (#74) and 47 (#87 and #88), each in the line it names, with Code's own check by tool of #37's, #74's,
  #87's, #88's and #165's results. Items 160 and 162 (§4's splits by kind, which depend on definitions): the splits
  are withdrawn. Observations 1 (as run), 2, 3, 4 (nice), 5 (the commit message, §6), 6 (ae96fd#93's match), 7 (§7),
  8 (§4's windows) and 9 (`closure()`'s lines): each applied where it points.
- **Its own departures:** three of its 113 Bash calls held a marker word in their text, as its report describes them.
  The tool's auto-mode classifier refused all three before they ran, so no process started; Code checked the three
  results by tool. Its reads are listed in its report.
- The edits after the check were checked by tool (form and counts), not by a second blind pass.
