# G-ANL-s's re-run: the blind values-check of its entry. PI date 2026-12-29.

*By a subagent of Code's, read-only, given the entry, its sources and no view of what is right; it wrote no file. It
read the entry's draft filled with a rehearsal's output (63 lines, `ae861e57…0d38`), before the window. Three things
in it were stand-ins, named as such: the lock's commit id, the PI's words with their raw, and the sentence on this
check. The report is whole below, its scratch paths shortened and its lines wrapped. Its "log" is the window script's
printed output in that rehearsal; its line numbers of the entry are that draft's.*

## 1. The checker's report

CHECKED: 90 claims; FINDINGS: 10

No figure, hash, quotation or line citation in the entry is wrong. Six findings are loose, four cosmetic. Entry as
read: ae861e57…0d38, 63 lines.

Short names
- entry, log = entry.md and ganl.log in <Code's scratch>/ganl/reh_keep/
- ganl.out, masked, raw = the files in reh_keep/ganl_out/
- LOCK = <Code's scratch>/lock/final/LOCK-s.md
- G = <n-build's scratch>/s/sbuild/v11/ganl2
- script = G/ganl2_window_v1.sh
- anl = <repo>/scripts/s_analyze.py
- seat29, seat06 = the seat's raws of 2026-12-29 and 2026-12-06 named in the brief
- Other paths are in <repo>.

(2) FINDINGS

1. L17-18, loose. Entry: `check` found "nothing changed or staged under the paths the run reads or writes".
   Source: the script tests six paths: data/s/gates, .gitignore, scripts, valence_core, the proposal and LOCK-s.md
   (script:34, 55-56). The battery also opens data/s/gfid/gfid_report.json (anl:1435, 4226) and hashes every file in
   data/s/gfid, data/s/ids and data/s/pool (anl:5400-5405). None of those is tested. The entry repeats the script's
   own comment (script:5-6).
   Fix: name the six paths.

2. L25-27, loose. Entry: the inputs, "each committed and clean at `1c2889e`", with G-FID-s's readable report among
   them.
   Source: no step asserts that for the report. What holds it is the analyzer's pin: RD-GFID passes only at
   5c08e1fc…198c (anl:1438-1439, 4226). I found the report committed and clean at 5fe8627, so nothing false follows
   there.
   Fix: say the pin holds it, or add it to the check.

3. L28-30, loose. Entry: the hook "refuses any touch of a path there".
   Source: it wraps eleven named calls and compares path strings (anl:5345-5350, 5367-5370). mkdir, link and unlink
   are not wrapped, and write_once uses all three (anl:2693-2702).
   The hook is also not in force during the walk, which runs before and after it (anl:5506, 5508, 5526). So "the only
   refusals" says nothing about the walk. The walk rests on its own pruning (anl:5402), which reads right. The
   rehearsal clones, by the entry's own account holding no closed folder, did not exercise that pruning.
   Fix: "refuses a path there at each of the eleven calls it wraps".

4. L35, loose. Entry: "57 leaves before and after, none added or removed".
   Source: true only if a list counts as one leaf (coverage_ids, gq2, gq3). Counting list items gives 222 and 249,
   with 27 added. The log's earlier entry states the convention: "a list of strings counted as one leaf"
   (RESULTS.md:766).
   Fix: state it here too.

5. L46-47, loose. Entry: `basis`, "whose string the seat let stand as written on 2026-12-06".
   Source: that ruling was on the old artifact: "the artifact stands as written" (seat06:38), since "no run is
   repeated for a string no check reads" (seat06:8). The new artifact repeats the string ("on the PI's routing of
   2026-12-02 … pending the seat") over six readings rewritten since. I found no ruling on that in seat29 or in v1.1's
   part of LOCK.
   Fix: "let stand in the old artifact", and say what the string says.

6. L55-56, loose. Entry: the coordinating session's rehearsal ran "on the lock's commit in its full form".
   Source: it ran in a rehearsal clone (ganl.out:1), so on a stand-in commit. As worded it contradicts L2, where
   `ganl` "ran once" at the lock's commit.
   Fix: "on a stand-in of the lock's commit in its full form".

7. L15-16, cosmetic. Entry: "each asserted, each PASS".
   Source: check, admit, move and after print PASS. `run` prints "exit 0, 50 s" (log:5), and its exit and stderr are
   asserted under `after` (script:96-98).

8. L45, cosmetic. "Unchanged:" names 14 of the 43 unchanged leaves. It omits the other 21 readings, four paths,
   schema, stage, unit and verdict. "Among the unchanged" would do.

9. L53-55, cosmetic. It reads as one n-build clone with one stand-in commit. There were two:
   - ec51925: an earlier script's canonical run, then the `--out` run (G/reh1/log.txt:6; G/reh1/out2/ganl.out:1, 205).
     reh1/log.txt does not record the `--out` run.
   - 6dbd111: the window's script, then the ten cases (G/reh2/window_log.txt:1).

10. L61, cosmetic. "Nothing else is in this commit: `.gitignore`, the two artifacts, …" can be read as a list of what
    is left out. "In this commit, and nothing else: …" is clear.

Note, not a finding: the entry calls the old artifact superseded but never says the new one is now the artifact of
record, which is what LOCK:334-337 turns on.

(3) FOUND RIGHT (a line may hold more than one figure)

Header, L1-5
1. v1.1 §4 and §13 both speak of this re-run: LOCK:333-337, 717
2. PROPOSAL-s v0.2 §3 has "G-ANL-s": the proposal:72 (§3 is 66-87)
3. one `ganl` run at HEAD 1c2889e (stand-in id, same in log and raw): log:1, 5; raw:1
4. battery 202/202: ganl.out:204; new JSON
5. 189 coverage ids, each reached: ganl.out:202; 189 counted in the JSON
6. artifact byte-equal to the rehearsal's: G/declared/G-ANL-s.json hashes to the value in log:6
7. masked stdout byte-equal: masked and G/declared's copy are both 2d8adb80…e544
8. the old artifact is d38c004's: git show; its blob hashes to 5b8de892…c9b6
9. `git mv` to the dated name before the run: script:85, 90; log:4-5

Headline, L6-8
10. last line word for word: ganl.out:205
11. the sha256 in it is the artifact's, whole: hashed
12. 10,425 B, 277 lines: wc
13. exit 0, stderr empty, 50 s: log:5; ganl.err is 0 B

Authority, L9-14
14. §4 quotation (the ellipsis skips the sha256): LOCK:335-337
15. §13 quotation (bold dropped): LOCK:717
16. 0b473666…9aaa: hashed
17. item 9 quotation: seat29:194

Run, L15-24
18. script 49ca8cf6…e84b: hashed
19. one call, five steps in the order given: script:4-14
20. HEAD is the lock's commit: script:53; log:1
21. LOCK-s.md d741bba2…3759: hashed; script:54; seat29:17
22. old artifact alone in data/s/gates/ at 5b8de892…c9b6: script:57-58; the same in the repository now
23. analyzer ffac183f…3176: hashed; script:60
24. its ten bound files committed and clean: script:35-37, 61-64; the same ten as BOUND_RELS; clean at 5fe8627
25. 13 *.py, all tracked: script:65-67; counted 13 and 13
26. canonical, no `--out`: script:90; ganl.out:1, 205
27. from the repository's root: script:90
28. the project's interpreter: ganl.out:1 (jlens-qwen36/.venv)
29. `-I -B`, nice 19: script:90
30. TMPDIR new: script:71, 90
31. stdout and artifact as declared: script:99-103
32. the two names alone, old bytes under the dated one: script:105-107; log:7
33. status lines as declared: script:108-110; log:8-10
34. TMPDIR empty, HEAD unchanged: script:114-115

Inputs, L25-30
35. the analyzer is a1a2186's: last commit on the path; its blob hashes to ffac183f…3176
36. BOUND_RELS at 2795-2797, ten files: opened, counted
37. 4a9ab6a7…305a: hashed
38. 14349fd8…2617: hashed
39. 13 modules give 4c9baf41…e6a4: recomputed in the form at anl:1409-1425
40. 5c08e1fc…198c: hashed
41. the walk drops the three folders before it descends: anl:5396-5406
42. the hook bars those folders, data/mf3 and results/raw: anl:5331-5342 (its reach is finding 3)
43. nine probes, nothing else refused: ganl.out:200; anl:5448-5468

Output, L31-34
44. 205 lines: counted
45. INVOCATION line, 202 [PASS], no [FAIL], PASS line: counted
46. the summary after two spaces: ganl.out:204
47. raw ae645c7a…733a, 206 lines: hashed, counted
48. its header names the commit, and its lines 2-206 are the masked stdout byte for byte: cmp

Artifact, L35-47
49. s-ganl-v1: both JSONs
50. old one 5b8de892…c9b6, 9,303 B, 250 lines: hashed, wc
51. none added or removed, 14 changed, a list as one leaf: computed; 2+3+1+2+6
52. the analyzer's two forms, a3708492…d593 to ffac183f…3176: sha16 and sha256; the old is 9e530fd's file
53. three counts, 175 to 202: both JSONs
54. coverage 162 to 189, 27 added, none removed: computed
55. MON- 12, NUM- 5, IN-LOCK- 4, RP-R1- 2, RP-TAIL- 2, RD-GFID, STR-NO-S-RUNTIME: counted, sum 27
56. package ae7b4132…be0a to 4c9baf41…e6a4: the old one recomputed at 15ddd59
57. schema d03fc54b…938b to 14349fd8…2617: the old one is 15ddd59's file
58. six readings changed, A9, Q5, R1, R4, R5, R6: compared, 27 readings in each
59. the spec's and n's schema's hashes unchanged: compared
60. code_forms_sha256 6b9ef82e…698a unchanged: compared
61. 649 tuples, 1,756 evaluations unchanged: compared
62. the tuples' and the reachability's fields unchanged: compared
63. `basis` unchanged: compared
64. d0fb33bb…78f8, line 38, PI date 2026-12-06: hashed, opened (its scope is finding 5)

Supersession, L48-52
65. the form of 82c3c44: git show; RESULTS.md:29383-29384 ("Before the run", `git mv`)
66. the form of 5c2efc7: git show, two dated names; RESULTS.md:765-766, 819 (these say "moved to", not `git mv`)
67. the new line's text, after the artifact's admit, at 452: ganl_out/gitignore.new:451-452; log:3
68. +1 −0: diff against HEAD's .gitignore
69. the move needs no admit: G/reh1/log.txt:10-15 (the `git mv` dry run exits 0 while the name is still ignored)
70. `git add` needs no `-f`: log:10 (`??`); ganl_commit.sh:23 uses none

Rehearsals, L53-56
71. n-build's at 5fe8627 with a stand-in commit of v1.1's bytes: G/mkclone_v2.sh:12-13, 26-27; G/reh1/log.txt:6
72. the window's script PASS: G/reh2/window_log.txt:12
73. the `--out` run gave the same artifact: G/reh1/out2/G-ANL-s.json, hashed
74. ten cases, each refused before any write: G/reh2/cases_log.txt:1-11; G/cases_v1.sh:21-25
75. n-build's clones held no closed folder: G/mkclone_v2.sh:24-25; G/reh1/log.txt:2-3
76. deleted after: the three clone paths named in the INVOCATION lines are absent
77. the coordinating session's: PASS, same bytes: log:6, 12

Rest, L58-62
78. WORKFLOW §4 is the departures' section: WORKFLOW.md:46-48
79. the three "Next" items are item 9's: seat29:194-196
80. push by default after the gate: WORKFLOW.md:70

(4) COULD NOT CHECK
- The three stand-ins, as the brief says: the lock's commit id, the PI's word with its raw, the values-check sentence.
- "Right after the lock's commit", "once", and "nothing ran on a model, the pod or the volume": one log shows one run,
  and ganl.out:198 shows only that the battery loads no model library.
- That the coordinating session's clone was sparse, held no closed folder and carried the lock's commit in full: the
  log does not say, and the clone is gone.
- G-FID-s's report committed and clean at the lock's commit: checked at 5fe8627 only.
- L51-52 and L61-62, the staging, the commit's contents and the push: still to come. ganl_commit.sh takes its path
  list from a status.txt that is not in the folder.
- "Departures: none": these sources cannot show it.

Beyond the files you named I opened, by path:
- in the brief's folder: ganl_commit.sh and reh_keep/hashcheck.txt
- in G: rehearse_v1.sh, sparse_patterns_v1.txt, and the files under declared/, reh1/ and reh2/
- in the repository: WORKFLOW.md, and RESULTS.md at other lines, with a search of that one file
- I did not open entry.tpl.md, known.txt, fill_ganl.py or msg.txt.

I wrote no file, ran none of the scripts, and named, listed or opened no closed folder.

## 2. What Code did with each finding

All ten are right; each was verified at its source and taken. None changes a figure.

1. The entry names the six paths the script tests.
2. G-FID-s's report is said to be held by the analyzer's own pin (RD-GFID), no longer "committed and clean" with the
   rest.
3. The hook is described by what it wraps: a path refused at each of eleven calls, during the battery. The walk, which
   runs outside the hook, is said to rest on its own pruning.
4. The convention is stated: a list counted as one leaf.
5. `basis` has a bullet of its own, for the seat: the string stands word for word, the seat's ruling of 2026-12-06 was
   on the old artifact, six readings beside it now have v1.1's words, and Code's reading that the ruling covers the
   new artifact is the seat's to strike.
6. The coordinating session's rehearsal is said to be on a stand-in of the lock's commit.
7. What each step printed is said as it was: four PASS lines, and `run`'s exit 0.
8. "Among the unchanged".
9. n-build's two clones are told apart.
10. The last bullet begins "In this commit, and nothing else".

The checker's note is taken too: the headline says the new artifact is the artifact of record from this commit. What
it could not check is filled by tool at the window from the script's output and the PI's own message (`fill_ganl.py`,
scratch), and the commit's paths are held by the commit gate. "Departures: none" is Code's own statement.
