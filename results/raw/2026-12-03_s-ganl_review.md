# s — G-ANL-s: the analyzer's two blind reviews and its mutation list (code → design)

*n-build, assembled in scratch by `build_review.sh` (no interpreter but `shasum` and `jq`).
`scripts/s_analyze.py` was built in Code's scratch on the readings of block v3
(`results/raw/2026-12-02_s-ganl_code-to-design_prebuild.md`, `cf6c90a0…953d`), each pending the seat. This raw
holds the analyzer's two blind reviews, Code's dispositions of each, the diff between the two drafts and the
mutation list the battery was tested against. The battery windows are in the windows raw.*

Masked where they occur, by `sed` at assembly, as in the windows raw: `<scratch>`, `<session-tmp>`, `<repo>`,
`<venv>`, `<home>` and `<call-id>`. In the diff's two header lines (§3), the tab and the file time after each file
name are removed. Nothing else is changed.

The order of events:

1. Draft b1 (`e1caf2a6…2c0e`, 4,012 lines; 152 checks) ran in battery window 1: 152/152.
2. Review r1, blind, of b1, by a subagent with no interpreter but `shasum` (§1): the prompt that launched it, its
   brief, its report (BUG 1, RISK 6, NIT 4) and its 60 proposed mutants, 9 of them named as likely survivors.
3. Code's dispositions of review r1 (§2): each finding applied, applied in part, or declared for the entry.
4. Draft b2 (`0990e3e8…728e`, 4,321 lines; 162 checks), a new file; b1 was never edited. The b1 → b2 diff (§3).
5. Review r2, blind, of that diff with b2 whole, hand-traced, by a subagent with no interpreter (§4): 0 defects
   and 4 notes. Code's dispositions of them (§5). b2 stands unchanged. The brief gives b2 as 4,320 lines, a count
   Code took before its last edits to b2 and did not refresh; it names no sha256, b2 was not edited after it was
   sent, and the report gives b2's 4,321.
6. The mutation list (§6): m00, with no edit, and m01–m78. These are review r1's 60, with m09 replaced and 28
   expects moved to b2's check names, and m61–m78 for b2's new code. The checker's output on b2 follows; the
   checker was also run on three fixture lists (its first draft on two of them, against b1), with a failing
   fixture for each per-mutant condition it tests (§7). The pass ran in battery window 2: m00 PASS; 78 KILLED, 0
   SURVIVED, 0 ERROR.

Each file's sha256 by `shasum -a 256` and its line count by `wc -l`, read at assembly:

````text
1ed4e116cfff7b80822ff84172e56187d0cec69731727d80e2c2c8410a97ab69  ckit/msgs/r1_prompt.txt  5 lines
8c223346599485148f4c95791ad926ac6d506e36e7dcc39701a41a896023b959  review1/brief_r1.md  115 lines
0cb961b06b509a0b48b9d56c965b81b3bf0830e84259738f24d0f701279062b7  review1/review_r1.md  482 lines
204460adcd1416664765ce10fe51e74ab23f3b75fb7edbc3b3c005e80e457e53  review1/mutants_r1.json  422 lines
492440db7feb52592e6bbec3def62f7928b3f9f44647501f4665f03fda32206e  review2/dispositions_r1.md  102 lines
c8485c89672c17e5b26ebac09be9923275d039cfcc8ba0046f3c8142a7169982  ckit/msgs/r2_brief.txt  41 lines
ff565eab412f8a30f16fad01b499c5aef75ee6176b624c53e71298853324bebd  review2/diff_b1_b2.txt  878 lines
7acdf22b4589d26a44246652b3a06f63274b43b70f965433eb160ab369bed94d  review2/review_r2.md  263 lines
3a4d67b5990f94bf04da5f5ecb6cd28a7de142d46f2dfec41445fed433e89891  review2/dispositions_r2.md  34 lines
bb7a938dbbdde396a647f75a477f25e3b57d8e2ad86975f5aee4c4f37825a0f5  kit2/mutants_on_b1.json  429 lines
6b632b5e834cbe96ccad3281d5749cbd62c3dcd4b99eab55773c949cff364202  kit2/mutants_b2_delta.json  169 lines
0b2402828a11c5efc5e4c321d0caf3247bdc12ea918ce113af2361188192206c  kit2/mutants.json  555 lines
4abc1541e5eec74ce93c7e671134ba9ba340bac361ed163d475f36efbc0f90fb  review2/check_mutants_b2_final.txt  79 lines
f3b4c8fe593f1f8c950c854296029f15b8c1c6bf5995bfb45d0f41d6dd374739  kit2/check_mutants.sh  44 lines
f8b91f6fbcfa999bbe52a43a95a4922f8f97a36642edca9fe3ddb090417b1a55  kit2/fx/fixtures.json  72 lines
0ef1e9dda923bb1c3ef258a70189c8d9a5cca19e22cde812da4fac4f8c6f6dc0  kit2/fx/fixtures2.json  16 lines
98ba519df437dd4702610e3ca05af622987fe103dd39e8a39de93ef3ca8da906  kit2/fx/fixtures3.json  15 lines
e1caf2a6f9e60586f5c39e2bb158a2fc46cfabdb9eea7f4c6fda4c62896c2c0e  b1/scripts/s_analyze.py  4012 lines
0990e3e8b1937e0d836cea94a46e9d0a5e8de7b88361e40ecc7a9641c48f728e  b2/scripts/s_analyze.py  4321 lines
````

## 1. Review r1, of draft b1

The prompt that launched it, as sent, extracted by `jq` from the transcript (5 lines):

````text
You are a blind code reviewer. Your whole task, its inputs, its rules and its outputs are in one brief file:

<scratch>/s/sbuild/ganl/review1/brief_r1.md

Its sha256 is 8c223346599485148f4c95791ad926ac6d506e36e7dcc39701a41a896023b959; check it with `shasum -a 256` before you start, and stop if it differs. Read the brief whole with the Read tool, then do exactly what it says. Its §6 rules bind every command you run: in particular, no Python or other interpreter (shasum excepted), no network, no git command that writes, name-only listings, and the guard-word rule. Write only the two output files it names, and end with the short report its §7 asks for.
````

Its brief, `review1/brief_r1.md`, whole (115 lines):

````markdown
# G-ANL-s analyzer -- blind review r1, with mutants (brief)

You are a blind reviewer of one Python file: the G-ANL-s analyzer draft for PROPOSAL-s v0.2 (step 6 of its §8). You
read code and documents only. You run no Python and no other interpreter (the one exception: `shasum`, which is a
Perl script, is allowed by name). You change nothing except the two output files named in §5.

Paths below: R = <repo> (the repository; HEAD aabcb47);
S = <scratch>/s/sbuild
(a scratch folder outside the repository).

## 1. The file under review

- `S/ganl/b1/scripts/s_analyze.py`, sha256 e1caf2a6f9e60586f5c39e2bb158a2fc46cfabdb9eea7f4c6fda4c62896c2c0e, 4,012
  lines. Check the sha256 first (`shasum -a 256 <path>`); if it differs, stop and say so.
- Its sections: §1–§10 are the analyzer (constants and forms; the spec's spans; the state rules and sentences; the
  numerics; the reader of a campaign directory; the report binding; the monitors' replay; the inputs G4/G5 and the
  lock; NOT-RUN; the three commands `ganl`, `not-run`, `verdicts`). §11 is its self-test battery (`--selftest`),
  §12 the command line.
- In a battery run (model-free, from a scratch copy of the repository's `valence_core/` and the spec plus this file)
  the battery printed 152 of 152 checks PASS, exit 0. Its output, one line per check:
  `S/ganl/kit1/raw/analyze_out.txt` (line 1 is an INVOCATION line with local paths; ignore it).

## 2. What the file must do (the references; all read-only)

- The spec: `R/PROPOSAL-s-operant-in-bk-apparatus-v0_2.md` (sha256 4a9ab6a7…305a), above all §2.4 (the floors and
  the increment), §3 (G-ANL-s, G-READ-s, the gates), §4 (the bootstrap's streams), §5 (the outcome rules and the
  sentences, verbatim), §7 (NOT-RUN, the Clock), §8 (the steps; step 13 is `verdicts`).
- The pre-build block (the design the code implements; its readings are interim, pending the design seat):
  `R/results/raw/2026-12-02_s-ganl_code-to-design_prebuild.md` (sha256 cf6c90a0…953d, 389 lines; untracked).
  It gives the readings A1–A9, G1–G5, GQ1–GQ3, O1, R1–R6 and Appendix A (the sentence forms W1–W4, A.1–A.12).
- The note-3 rule and the G-POOL read: `R/results/raw/2026-12-02_s-v0_2-refcheck-notes-and-gpool-read_design-to-code_answers.md`.
- The s package the analyzer reads the output of (committed at aabcb47): `R/valence_core/s/` -- above all
  `schema.py` (the record form, `check_record`, the arms, the run order), `runner.py` (the report it writes, its
  monitors, its pauses, its end states), `records.py` (the campaign directory's files and their names).
- n's analyzer, whose forms this one follows ("n's form" in comments): `R/scripts/n_analyze.py`; n's lock
  `R/LOCK-n.md` for the PIN-n-* rules the comments cite; n's schema `R/valence_core/n/schema.py`; the key function
  `R/valence_core/m/keys.py`.
- The held numeric core this file grew from: `S/build/scripts/s_analyze.py` (sha256 7331d2f5…8acd), with its 20
  self-test cases; their output is `S/kit6/raw/analyze_out.txt`.

## 3. What to look for

Read the whole file (§1–§12). For each finding give the code line(s), the clause it departs from (spec line, block
line, schema/runner line, or n's analyzer line), and a concrete failure: an input and the wrong output, refusal or
crash. Class each as BUG (a wrong result, refusal or crash on an input the campaign can produce), RISK (fragile,
untested, or right only by accident) or NIT. In particular:

1. The state rules and the sentences against §5 and the block: the OPERANT grid, TOLD's order and bars, CALIBRATION,
   TAG, the label, the INC0 sub-cases (note 3), the causes and their order (G1), INDETERMINATE, NOT-RUN; each
   sentence's form and every slot it fills; the bars' strictness (A4, A6, §2.4).
2. The numerics: the key function and the six streams, the resample matrix, the percentile method, TOLD's 98%, the
   floors and the increment, the TAU/4 row (A9), non-finite reads (A8), the secondary DVs.
3. The reader (R2, R3): every refusal; whether every file the runner and `records.py` can leave in a campaign
   directory (including any temporary or leftover file) is either read, named as allowed, or refused on purpose.
4. The report binding (R5) and the monitors' replay (R4) against `runner.py` as committed: field for field.
5. The inputs: G-READ-s's artifact (G4), the PI's stop record (G5), the lock (PIN-n-26's form), NOT-RUN's causes
   and derivations (PIN-n-21, PIN-n-24).
6. The commands: the refusals before any read or write (O1), write-once, one outcome, the exit codes (2 refused, 4
   STOP), what each prints.
7. The battery (§11): checks that could pass vacuously or without exercising the code they name; required
   coverage ids reached without a real test; places where the code under test is untested. Map each of the held
   core's 20 cases to the battery check that carries it, or say it is missing.

## 4. Mutants

Propose 40 to 60 mutants of the analyzer's code (§1–§10 and §12; none in §11, the battery itself). Each is one small
edit that a correct battery should detect: a flipped comparison, a strict bar made non-strict, an off-by-one, a
dropped refusal, a swapped order, a wrong constant, a skipped branch. Spread them over §3's seven areas. For each:

- `id`: m01, m02, ... in order;
- `file`: "scripts/s_analyze.py";
- `old`: the exact text replaced, copied from the file, which must occur EXACTLY ONCE in it (check by counting
  occurrences; a multi-line `old` is allowed, with its newlines and indentation exact);
- `new`: the replacement (keep the file's syntax valid: the mutant must still import and run);
- `expect`: the battery check (its printed name from analyze_out.txt) that should FAIL, or "likely survivor" with
  the reason (an equivalent mutant, or a gap in the battery -- a gap is also a §3 item 7 finding).

## 5. Output

Write exactly two files and nothing else:
- `S/ganl/review1/review_r1.md`: §1 summary (counts by class), §2 findings in order of severity, §3 the 20 held
  cases' map, §4 the mutants as a table (id, line, what changes, expect), §5 the commands you ran, by kind, with any
  departure from the rules below disclosed.
- `S/ganl/review1/mutants_r1.json`: a JSON array of the mutants (`id`, `file`, `old`, `new`, `expect`), in id
  order, with no null mutant (it is added later).

## 6. Rules for every command you run

- No Python (not even `--version`) and no other interpreter but `shasum`. No network. No git command that writes
  (no add, commit, checkout, stash, reset, switch, tag, push); `git show <rev>:<path>`, `git log`, `git ls-files`
  and the other forms of item 1 below are fine.
- Five guard words never appear in the text of any command you run (command text, heredocs, variables or globs
  that expand to them, file names that contain them): match them only with the quoted, bracketed pattern
  `'[m]lx|[j]lens|[q]wen|[o]lmo|[i]pykernel'` with `grep -i -E`. They may appear in what a command prints.
  Read any file whose name holds one with the Read tool only, never by a shell command (you should not need any).
  Never list, glob or enter the repository's `jl*` folder (a model checkout), and never touch any folder outside R
  and S.
- Listings are name-only (no `ls -l`, `-la`, `-t`, `-s`, `du`, `stat`, `wc -c` on repository data); a `find` is
  pruned (`\( -path '*/ckpt' -o -path '*/reports' \) -prune -o ... -print`), in S too.
- Content searches over the repository carry item 3's exclusions written plain beside the include, exactly:
  `-- . ':!data/*/ckpt/**' ':!data/*/reports/**'`.
- The list of record v2, items 1–5, verbatim (they bind you):

1. **Permitted (names, ids, digests):** a bare `git status --porcelain`; a name-only `ls` (no `-l`, `-t`, `-s`, `-la`); `git ls-files`; `git ls-tree --name-only`; `git diff --name-status` and `--name-only`; `git show --name-only` and `--name-status`; `git log --name-only`; `git log` with `--format` of ids, subjects and commit times over any path; `shasum`/`sha256sum` and any program's digest that prints no byte, size or time; `git rev-parse <rev>:<path>` compared in the shell; `git check-attr`; a `find` that prunes every `*/ckpt` and `*/reports` directory (`find … \( -path '*/ckpt' -o -path '*/reports' \) -prune -o … -print`).
2. **Content.** Files under `data/*/ckpt` (the checkpoints and call logs) are read by nothing but the stage's own code, G-VER, the analyzer and the pre-push screen of item 4: no `cat`, `head`, `tail`, `json.load`, editor or search over them. Files under `data/*/reports` are the read domain (m:271; the stage writes them redacted) and may be read for their content by Code and by the seat — for a stage entry's figures, a declared counter, or a read — with nothing from them printed into a raw beyond what the entry's form reports. **Metadata:** no size or time of either directory or any file in them, in any form (`--stat`, `--numstat`, `ls -l/-t/-s/-la`, `du`, `wc -c`, `stat`, `git ls-tree -l`, `git cat-file -s`, any unpruned `find`, `mdfind` over them).
3. **Content searches** over a checkout or a tree — `git grep`, recursive `grep`, `rg`, `mdfind -onlyin`, and the pickaxe (`git log -S` / `-G`) over any range — exclude the checkpoint and report files with a form tested on this git: `-- . ':!data/*/ckpt/**' ':!data/*/reports/**'` (equivalently `':(exclude,glob)data/*/ckpt/**' ':(exclude,glob)data/*/reports/**'`, or `':!data/**'` where nothing under `data/` is wanted), or the prune for `find`-driven greps. The bare `':!data/*/ckpt'` form is not an exclusion on git 2.39.5 and is not used. A pickaxe search without the pathspec can name a commit whose checkpoint matched, which is content; it is a departure.
4. **The pre-push screen** may read every file in the range, `ckpt` and `reports` included, and prints only a per-class verdict, range totals, and one line per distinct match outside those directories; a match inside one is a count by path class and a halt for the seat.
5. **A running stage:** the end-wait is on the PID alone (O3-1); no `stat`, listing, `tail`, `Monitor` or read of its raw, checkpoint or reports until the invocation has ended — in every session, including the coordinating one.

(No stage is running: item 5 binds nothing today, but stays in force.)

## 7. Your report back

When both files are written, reply with: the two files' paths, their sha256s (by `shasum -a 256`) and line counts;
the counts of findings by class and of mutants; and any departure. Do not paste the findings into the reply.
````

Its report, `review1/review_r1.md`, whole (482 lines):

````markdown
# G-ANL-s analyzer -- blind review r1

- Reviewed: `S/ganl/b1/scripts/s_analyze.py`, sha256 e1caf2a6…2c0e. I checked it against the brief's full value with
  `shasum -a 256` before reading. It has 4,012 lines, and I read all of it (§1–§12).
- Brief: `S/ganl/review1/brief_r1.md`, sha256 8c223346…b959, checked before reading.
- References (read-only, at the lines cited):
  - the spec, `R/PROPOSAL-s-operant-in-bk-apparatus-v0_2.md` (4a9ab6a7…305a);
  - the pre-build block, `R/results/raw/2026-12-02_s-ganl_code-to-design_prebuild.md` (cf6c90a0…953d);
  - the s package at HEAD aabcb47: `R/valence_core/s/runner.py` (b3943c6d…28b2), `records.py` (eecc7b9c…be8c)
    and `schema.py` (5e7f428d…4260);
  - `R/valence_core/m/resume.py`, the atomic write that s's store and runner call;
  - n's analyzer, `R/scripts/n_analyze.py`, for n's forms;
  - the held core, `S/build/scripts/s_analyze.py` (7331d2f5…8acd), with its output `S/kit6/raw/analyze_out.txt`;
  - the battery's output, `S/ganl/kit1/raw/analyze_out.txt` (152 of 152 PASS).
- Line numbers are the reviewed file's unless prefixed: `prebuild:` is the pre-build block, `v2:` the spec,
  `runner.py:` / `records.py:` / `schema.py:` the s package, and `resume.py:` the m module named above.
- Hashes are abbreviated by `cut` (the first 8 characters and the last 4).

## 1. Summary

| class | count |
|---|---|
| BUG | 1 |
| RISK | 6 |
| NIT | 4 |
| all findings | 11 |

**Mutants: 60** (m01–m60), all in §1–§10 and §12, none in §11.

- 51 name the check (printed in `kit1/raw/analyze_out.txt`) expected to FAIL.
- 9 are likely survivors: m19, m21, m27, m32, m39, m41, m52, m58 and m60. Each is a gap in the battery, tied below
  to finding R2, R5 or R6.
- Each `old` occurs exactly once in the reviewed file (counted with `grep -o -F`). Each named `expect` matches a
  printed check line exactly (`grep -x -F`).
- Spread over §3's areas:

| area | mutants |
|---|---|
| [1] state rules and sentences | 14: m02, m08, m10–m17, m22–m25 |
| [2] numerics | 13: m01, m03–m07, m09, m18–m21, m48, m58 |
| [3] reader | 7: m26–m32 |
| [4] report and replay | 10: m33–m42 |
| [5] inputs | 9: m43–m47, m54–m57 |
| [6] commands | 7: m49–m53, m59, m60 |
| [7] battery | none: §11 is excluded; carried by the survivors and by R5 and R6 |

**In short:**
- One wrong descriptive output on a CAP campaign (B1).
- Two bindings that hold in one direction only: the report's tail (R1) and G-READ-s's vacuity (R3).
- One cross-record link never checked (R2).
- The rest:
  - message accuracy on leftover files (R4);
  - battery data too uniform to test the numerics (R5);
  - unreached paths (R6);
  - four NITs.

## 2. Findings, in order of severity

### B1 -- BUG (low): the TAU/4 row names arms and pairs it did not empty [area 2, A9]

- **Code:** `arm_status` -- L291–292 (`if tau4 and not have[(a, d)]: empt = True`) and L294–297 (a pair with no
  session holding both members).
- **Clause:**
  - prebuild:165–170, A9: "A session left with no operant read drops out of the row, and an arm the row empties is
    not usable in it (`tau4-emptied:<arm>`, PIN-n-20)". A pair is INDETERMINATE when the row leaves it no session
    with both members.
  - prebuild:181–182: the row adds `tau4-emptied:<arm>` among an arm's reasons.
  - prebuild:171–173: at a campaign, the row "empties an arm or a pair only where a non-finite read has already made
    one of its arms not usable".
  - READINGS["A9"], L2114–2116.
- **What happens:** `have[(a, d)]` is empty in two cases: the row dropped every operant read of every session, or
  the arm never had a session. The test reads only emptiness. So in the TAU/4 row:
  - every arm the cap left without sessions is marked `tau4-emptied`;
  - so is every arm with a direction left without a session (R_A, R_B);
  - every pair with such a member is marked `tau4-emptied:<a>+<b>`.
- **Concrete failure:** run the battery's V-SOME-ARMS campaign (CAP after A's and B's 160 units, L3647–3667)
  through `run_verdicts`. s_VERDICTS.json's `sensitivity.causes` then reads:
  - CALIBRATION: `incomplete:C, tau4-emptied:C, incomplete:Cs, tau4-emptied:Cs, tau4-emptied:C+Cs`. The primary
    row has `incomplete:C, incomplete:Cs`.
  - TOLD adds `tau4-emptied:D` and `tau4-emptied:Ds`.
  - TAG adds `tau4-emptied:P_A` and `tau4-emptied:R_A`.
  - OPERANT adds `tau4-emptied` for P_A, P_B, R_A and R_B, and the pairs `P_A+P_B` and `R_A+R_B`.

  The row removed no read of those arms, which have no records. Its causes say it emptied them, against
  prebuild:171–173. The states agree (all INDETERMINATE), so no tuple or sentence changes; the error is in the
  descriptive block the seat reads for A9.
- **Untested:** V-SOME-ARMS (L3658–3667) reads no `sensitivity` field. V-BESIDE (L3520–3521) reads only the row's
  drops and states.
- **Fix:** mark an arm or pair emptied only where the primary row had a session for that direction or pair and the
  row left none (compute `have` in both rows and compare). Add V-SOME-ARMS's row causes to the battery.

### R1 -- RISK: a tail fire with no tail pause passes the report binding [area 4, R5]

- **Code:** `report_problems`:
  - L1685: `replay_monitors(recs)`, with no `tail`;
  - L1707–1717: a tail pause is checked only when one is present;
  - L1724–1737: the end states.
- **Clause:**
  - runner.py:465–470: at COMPLETE or CAP, with reads in the open tile, the runner evaluates the stage's tail once.
    A fire appends a tail pause and ends the stage in PAUSE, unless a tail pause at that launch index is already
    ruled (`ruled_tail`, runner.py:468).
  - prebuild:228–231: "each pause against the reads ... a tail pause the binomial's fire over the stage's tail
    before it".
  - The docstring, L1653–1654.
- **What happens:** the binding runs one way only. A tail pause that is present must be a fire, but a fire need not
  have a pause.
- **Concrete failure:**
  - Take the battery's own R5 fixture: 170 records whose tail fires, with its tail pause `tailp` at launch index 170
    (L3141–3183).
  - Rewrite the report in a form the committed runner never writes: `pauses` and `standing` empty, `end_state` CAP,
    `cap` with `cap_ms` = `used_ms` and `hit` true.
  - `report_problems` finds no problem. The counters agree, because a tail fire is not counted, and the record-borne
    list leaves tail pauses out (L1692).
  - The unit is analyzed. The runner would have ended in PAUSE, and `run_verdicts` refuses a PAUSE report without
    the PI's stop record (L2398–2401).
- **Class:** RISK. It needs a report the committed runner does not write (hand-edited, or from a runner change at
  step 8).
- **Fix:** at COMPLETE and CAP, when `replay_monitors(recs, tail=True)["tail_batch"]` is not None, require a tail
  pause at launch index m with that batch, standing or ruled. Add the case to the 21 bounds.

### R2 -- RISK: a B-form session's read 1 is outside the cross-record laws [area 3, R3]

- **Code:** `cross_record_problems`, L1459–1482. `sess` keeps only counted records (L1461).
- **Clause:**
  - prebuild:221–225: a session's zones, present order and told line are constant; "its itineraries extending by
    one turn a read, the next turn the pick of record (in a B-form session, its master's)".
  - The docstring, L1444–1446.
- **What happens:** in B, P_B and R_B, read 1 is the check pair. It is counted false (planned reads 2..9,
  L217–219), so it never enters `sess`, and the itinerary test starts at read 2. Never checked:
  - that read 2's itinerary extends read 1's by one turn;
  - that the turn after read 1 is the master's read-1 pick;
  - that read 1's zones, present order and told line match the rest of the session.
- **Concrete failure:** a B session loads with no problem when read 2's itinerary drops or replaces the turn after
  the check pair, or when the check pair carries another present order.
- **Untested:** the yoke branch (L1478–1480) has no case. Every R3 case is A-form (L3080–3091), so m32
  (`want = None`) survives.
- **Fix:** run the zone and itinerary laws over each session's reads by read index, including B-form read 1 (the
  check pair's steered record). Add a B-form case to R3.

### R3 -- RISK: G-READ-s's vacuity is taken from the artifact's medians, not from the campaign [area 5, G4]

- **Code:** `gread_problems`, L1782–1804; `run_verdicts`, L2457–2458; `gread_state`, L733–742.
- **Clause:** prebuild:247–254. The artifact names the A and R_A records and their capture arrays over the band. The
  analyzer "re-derives the state from the two medians by v2:84's rule, with FAIL by vacuity where no read was
  obtained".
- **What happens:**
  - The records binding (L1792) asks only for the A and R_A files that are present on disk.
  - The capture binding (L1795–1797) compares names against the computed set. Those are the names `ensure` creates
    for every direction when the stage starts (records.py:117–141), whether or not any read is taken.
  - Neither binding ties a non-null median to reads on disk.
- **Concrete failure:**
  - Take V-SOME-ARMS's campaign, which has no R_A records file.
  - Give it an artifact with state PASS, `band_median_auc` 0.95, `comparator_max` 0.6, `records_sha256` naming A's
    file only, and the 775 capture names.
  - The artifact passes the form, the binding and the re-derivation. VERDICTS' fifth coordinate and its `gread`
    block read PASS, though the comparator had no read; v2:84 calls for FAIL by vacuity.
- **Impact:** OPERANT is INDETERMINATE whenever R_A is not usable, so no label reads the state. The fifth coordinate
  is still wrong.
- **Fix:**
  - Require `comparator_max` to be null where R_A has no steered read on disk, and `band_median_auc` to be null where
    A has none; or re-derive vacuity from the campaign.
  - Add the case to G4's bindings.

### R4 -- RISK: leftover files are refused under a message that misnames them; a directory under an allowed name crashes [area 3, R2]

- **Code:** `load_campaign`, L1382–1389, L1395 and L1421.
- **Clause:**
  - the brief's §3 item 3: every file the runner and `records.py` can leave is read, named as allowed, or refused
    on purpose;
  - records.py:134–139, resume.py:222–233 and runner.py:495–497.
- **Leftovers the s package can leave in a campaign directory:**
  - `<stem>.L<l>.npy.creating`: records.py:134–139 builds each capture array under this name, then renames it.
    Nothing cleans up, so a kill or an exception between the two steps leaves it.
  - `identity.json.tmp`: resume.py:222–233 is the identity's atomic write (records.py:124). It removes its temporary
    file on any exception, so only a hard kill leaves it.
  - the report and its `.tmp`, if `report_path` is set inside the campaign directory (runner.py:495–497). The path is
    not pinned until step 8.
- **What happens:**
  - L1389 refuses each leftover (exit 2) as "file(s) beside the records that no s name accounts for", though an s name
    does account for each. The outcome is right but the stated reason is false, and none is refused on purpose: a
    torn write is reported as an unknown file.
  - A directory under an allowed name (for example `units.jsonl/`) passes the name filter. It then raises
    IsADirectoryError at L1395 or L1421: a traceback and exit 1, not a refusal.
  - AppleDouble `._*` files and `.DS_Store` are refused, consistent with O1.
- **Fix:**
  - Name the package's leftovers and refuse them with their own message ("a torn write: <name>; the runner's to
    clear"), and test each.
  - Refuse a non-file entry by name.

### R5 -- RISK: battery data too uniform to test the numerics; checks that do not exercise what they name [area 7]

**Constant values.** `_BT_VALUES` (L2510–2513) gives each arm one value, with R_A and R_B linear in the direction's
index, and every retention is 8. This hides:
- each statistic's stream assignment: on constant data every stream gives the same degenerate interval, so m19
  survives;
- the `abs` in L, P, L_AB, P_AB and E: every level is positive, so m21 survives. Held 14's "E = |mean Ds|"
  exercises no `abs`.
- the retention tercile cuts (L2053–2056): all 1,280 reads fall in tercile 1, and the check at L3543 expects
  [1280, 0, 0];
- SECONDARY_FLOOR's boundary (L2068): no share sits at n = 19 or 20;
- whether VERDICTS computes the TAU/4 row at all: V-BESIDE compares the row's states with the primary's, which
  agree on this campaign (L3520–3521), so m58 (the row computed without `tau4`) survives.

**Checks that pass vacuously or claim more than they test:**
- "forms: CODE_FORMS' digest is stable" (L972–973) compares `code_forms_sha256()` with itself in one process, so it
  passes for any CODE_FORMS.
- The O1 check's name says "a lock (or report, artifact, stop record) outside the repository". Only the lock is put
  outside (L3386–3390), so m52 survives.
- R2's RD-LOAD holds only an A capture, so no test ever has an R_A capture name allowed (m27 survives).
- "tuple pass: NOT-RUN's four sentences are A.11's" (L1040) passes, and grants its cover id, even if NOT-RUN is
  never evaluated. Only the union check at L1054 would catch NOT-RUN's absence.

**Fix:**
- Vary `_BT_VALUES` by session and read: some negative levels, retentions in each tercile, and a share at n = 19 and
  at n = 20.
- Add one campaign whose TAU/4 row differs from the primary.
- Put each O1 input outside the repository in turn.

### R6 -- RISK: paths no battery case reaches [areas 6, 7]

**Commands:**
- `main()` (L3948–4008) is never called, so its wiring, exit codes and prints are untested (m60 survives).
- `run_ganl` past its precheck (L2303–2318) is never run: the battery-in-battery path, the moved-code STOP and the
  success print.
- The of-record success returns of the three prechecks (L2228, L2288, L2353) are never reached: every test passes a
  `bound` that fails (`never`, L3360), or an --out.
- `verdicts_precheck`'s `rels` (L2338–2348) never reaches `committed_problems` in a test, because the battery's
  `bound` replaces it (L2349). That covers both the inputs' paths and `campaign_rels` (L2322–2326).
- `committed_problems`' blob comparison (L2193) never decides alone: every tested failure is caught earlier, by
  `git status` or by `not head`.

**Report bounds never broken:**
- COMPLETE or CAP with a pause standing (L1725; m39 survives);
- COMPLETE with every read on disk but a unit unclosed (L1734; m41 survives, because "COMPLETE short" is short of
  reads);
- CAP with every read launched (L1736).

**Reader and monitors:**
- the slot identity at L1411 (a record at its launch index but in another slot);
- the yoke pick (L1480; m32);
- the at-arm term of the binomial's scope (L1521), since the battery tile's last read is already among the tile's
  arms.

**Also never reached:** `exposure()`'s negative-side STOP (L1923), and the secondaries' branches for an arm that is
not usable.

### N1 -- NIT: a far-side interval certifies [area 1]

- `certified` (L316) and `calibration_state` (L359) accept a mean above the bar when the interval excludes 0 on the
  other side (hi < 0). `increment` STOPs on the same configuration (L328, G2).
- This is literal to v2:55/58, and unreachable with a percentile interval of resample means.
- The same STOP in all three places would make them agree.

### N2 -- NIT: exit 1 where a refusal or STOP is declared [area 6]

- `run_ganl` catches only AnlRefusal (L2311–2315), so an AnlStop from `json_text` exits 1, not 4.
- `verdicts_precheck` runs outside `main`'s try (L3992). `campaign_rels` raises ValueError for an entry that resolves
  outside the repository (a symlink), which exits 1.
- IsADirectoryError at L1395 or L1421 (R4) escapes `main`'s handlers (L3999–4004) and exits 1.
- The not-run line (L3989) prints no sha256, though `verdicts` (L2500) and `ganl` (L2316–2317) print theirs.

### N3 -- NIT: one-outcome and write-once each leave a hole on a kill [area 6]

- `one_outcome` (L2198–2202) looks only for the other outcome's main file. Suppose a VERDICTS write is killed between
  its two files: the secondary is written first (L2490 with L2174), so a lone `s_secondary.json` is left. That file
  does not stop a NOT-RUN being written beside it.
- `write_once`'s private temporary file (L2155) is left behind by a kill, because its `finally` does not run.
- Both need a hard kill at a precise point. Both follow n's form.

### N4 -- NIT: traceability [area 7]

- Held cases 4–10 are carried under check names with no "(held n)" tag, so the map in §3 depends on my reading.
- Held 18 moved from the core to the not-run command. Held 20 changed form under A8's reading (prebuild:160–164), as
  its name says.
- Held 8's DEAD triple (0.1, −0.2, 0.4; E 0.2) is not carried literally. Instead the battery tests (0.1, 0.05, 0.45;
  E 0.1) for DEAD, and (0.1, −0.2, 0.5; E 0.2) for INDETERMINATE at the bar.
- The INVOCATION line (L3950) prints `sys.executable` and argv, which are local paths, to stdout. This is n's form
  (n_analyze.py:6787); a raw made from this output needs the scrub.

### Checked, no finding

- **States and sentences:**
  - §5's OPERANT grid (twelve cells);
  - TOLD's order and bars: REVERSE, PASS, DEAD (hi < 0.5, strict), INDETERMINATE, on a 98% interval;
  - CALIBRATION and TAG;
  - the label: answered iff CALIBRATED, G-READ-s PASS or AT-CEILING, and TOLD PASS; carried by TAG-ONLY and NEITHER
    only;
  - the increment's classes, note 3's sub-cases and the fourth configuration's STOP;
  - GQ2 and GQ3 against the oracle's selection.
- **Numerics:**
  - the key function (crc32 mod 2^31 into `default_rng`);
  - one 4,000-row matrix per stream, and the linear percentile;
  - the floors as point values (Λ = max(L, P), Λ_AB = max(L_AB, P_AB));
  - A4 and A6 strict.
- **Report and replay:**
  - the report's form and bounds, field for field, against `runner._report` (runner.py:473–498);
  - the replay against `runner.Monitors`: counters per record, a pair as one call, a tail fire not counted, and
    `evaluate` touching no counter.
- **Ports from n:** `binom_tail` and the package digest are identical to their sources. The lock form (PIN-n-26),
  `not_run_reason` (PIN-n-21's inclusive D_s) and `write_once` are n's.
- **By design:**
  - the Clock is not checked at VERDICTS (prebuild:243–246);
  - several standing pauses are allowed, each the stage's last event (prebuild:233–235);
  - the no-arm NOT-RUN is derived from the report before any G-READ-s read (L2437–2447).

## 3. The held core's 20 cases, and the battery check that carries each

Each held case is quoted from `S/kit6/raw/analyze_out.txt`, followed by the carrying check from
`S/ganl/kit1/raw/analyze_out.txt`. All 20 are carried; none is missing.

1. Held "A3: the re-implemented key function is m.keys.stream" is carried by "A3 (held 1): m:159's key function,
   re-implemented, draws as valence_core.m.keys.stream on §4's six streams, and gives f1's known answer
   (f|CORR|0's permutation of 16)". It is extended to the six streams and a known answer.
2. Held "A3: one resample matrix per stream, 4,000 x n, deterministic" is carried by "A3 (held 2): a stream's
   resample matrix is 4,000 × 160 of integers(0, 160) from its generator, the same on every call".
3. Held "A3: a stream outside the six is refused" is carried by "A3 (held 3): a key outside §4's six streams STOPs,
   as does a stream over no session". It is extended to the empty stream.
4. Held "A4: an endpoint at exactly 0 does not exclude 0" is carried by the check of the same name (untagged).
5. Held "A6: certified needs the mean above the ceiling, strictly, and the interval off 0" is carried by "A6 at its
   bars: above the ceiling strictly, the interval off 0" (untagged).
6. Held "§2.4: the increment's classes at their bars" is carried by "§2.4 / G2: the increment's classes and INC0's
   sub-cases at their bars" (untagged). It is extended to note 3's sub-cases; "G2: the fourth configuration STOPs,
   either side" is new.
7. Held "§5: OPERANT's twelve cells, each its state" is carried by the twelve "§5 OPERANT grid: …" checks, one per
   cell (untagged). "§5 OPERANT: a class outside the three STOPs" is new.
8. Held "§5: TOLD in n:142's order (REVERSE before DEAD)" is carried by "§5 TOLD in n:142's order at its bars
   (REVERSE before DEAD; DEAD's bound strict)" (untagged). The held DEAD triple is not literal (N4).
9. Held "§5: CALIBRATION" is carried by "§5 CALIBRATION at its bars: c > 0 with the interval off 0" (untagged).
10. Held "§5: the label" is carried by "§5 the label: answered iff CALIBRATED, G-READ-s PASS or AT-CEILING and TOLD
    PASS; only TAG-ONLY and NEITHER" (untagged). "W4 / A.12" also checks the label over all 1,486 evaluations.
11. Held "core: every arm complete" is carried by "core (held 11): every arm complete, finite and usable; no pause".
12. Held "core: Δm = steered − shadow, so Δ̄_A = 1, Δ̄_B = 0.4, C_AB = 0.6" is carried by "core (held 12): Δm =
    steered − shadow, so Δ̄_A = 1, Δ̄_B = 0.4 and C_AB = 0.6; the round-5 read 1".
13. Held "core: the floors (L the largest random direction's, P P_A's, and their increments)" is carried by
    "core (held 13): the floors -- L the largest random direction's, P P_A's, and their increments (A5)".
14. Held "core: c = C − Cs = 0.2, m_told = 2.0 at 98%, E = 0.2" is carried by "core (held 14): c = C − Cs = 0.2;
    m_told = 2.0 at 98%; E = |mean Ds| = 0.2; m_told/Δ̄_A = 2". The `abs` is not exercised (R5).
15. Held "core: INSTRUMENTAL, TAGGED, CALIBRATED, TOLD PASS, no label" is carried by "core (held 15): INSTRUMENTAL,
    TAGGED, CALIBRATED, TOLD PASS, no label; INC+ with both levels certified; the inputs no sub-case, TOLD read and
    A usable; no cause".
16. Held "core: an incomplete R_B makes OPERANT INDETERMINATE and leaves TAG and CALIBRATION" is carried by
    "core (held 16): an incomplete R_B makes OPERANT INDETERMINATE (incomplete:R_B) and leaves TAG and CALIBRATION
    decided".
17. Held "core: a pause standing on D makes TOLD INDETERMINATE" is carried by "core (held 17): a pause standing on D
    makes TOLD INDETERMINATE (pause:D) in its no-read form".
18. Held "core: not locked is NOT-RUN" is carried by "not-run (held 18): a lock not committed by D_s is NOT-RUN --
    its reason the Clock's, A.11's sentence in all four slots, no tuple". It moved from the core to the not-run
    command. NOT-RUN's other routes are checked by "not-run: each of the six causes …", "PIN-n-24 in s's terms: …"
    and "G5 with PIN-n-24: …".
19. Held "A9: the TAU/4 row drops the pair; the primary keeps it" is carried by "core (held 19), A9: the TAU/4 row
    drops a pair whose shadow re-computed above TAU/4; the primary keeps it".
20. Held "A8: a non-finite operant read leaves its session no Δ̄" is carried by "core (held 20), A8 in PIN-n-20's
    form: a non-finite operant read leaves its session no Δ̄ and its arm not usable -- OPERANT INDETERMINATE
    (nonfinite:A), TAG and CALIBRATION decided, A not usable in the inputs". Its form changed under A8's reading
    (prebuild:160–164).

## 4. Mutants

- "line" is the reviewed file's line. The area of §3 is in brackets.
- "expect" here is a short handle. The exact printed name, or the survivor's reason, is in `mutants_r1.json`.
- m37 kills through V-SOME-ARMS. Its report has `cap_ms` equal to the used time, so it is refused, and its group
  raises before its checks run. The coverage check and the check count then fail.

| id | line | what changes | expect |
|---|---|---|---|
| m01 | 138 | [2] the stream key: `zlib.crc32` replaced by `zlib.adler32` | A3 (held 1): m:159's key function … |
| m02 | 155 | [1] A4: `excludes0` made non-strict (`>= 0.0`, `<= 0.0`) | A4: an endpoint at exactly 0 does not exclude 0 |
| m03 | 164 | [2] A8: the non-finite STOP in `mean_est` disabled (`True or …`) | A8: a non-finite value reaching an estimate STOPs … |
| m04 | 166 | [2] the percentile method `linear` replaced by `nearest` | A3: an interval is the linear percentile … |
| m05 | 212 | [2] A9: a pair dropped only when its steered read exceeds TAU/4 (the shadow ignored) | core (held 19), A9 … |
| m06 | 235 | [2] A9: a session the row empties gets a mean of 0.0, not none | A9: an arm the TAU/4 row empties is not usable in it … |
| m07 | 253 | [2] A8: `usable` ignores `finite` | core (held 20), A8 in PIN-n-20's form … |
| m08 | 268 | [1] G1: the causes list sorted alphabetically | G1: [causes] -- the pauses first … |
| m09 | 291 | [2] A9: `emptied` set in the primary row too (`tau4 and` dropped) | VERDICTS where the cap ended the campaign … |
| m10 | 316 | [1] A6: `certified` with `mean >= ceiling` | A6 at its bars … |
| m11 | 322 | [1] §2.4: INC+ with `mean >= Λ_AB` | §2.4 / G2: the increment's classes … |
| m12 | 328 | [1] G2: the fourth configuration's STOP disabled (`True or within`) | G2: the fourth configuration STOPs, either side |
| m13 | 336 | [1] the grid: INC+ keyed on B's certification, not A's | §5 OPERANT grid: INC+, A yes, B no -> INSTRUMENTAL |
| m14 | 349 | [1] TOLD: REVERSE also needs `hi >= DEAD_BAR` (DEAD decides first) | §5 TOLD in n:142's order … |
| m15 | 353 | [1] TOLD: DEAD's bound made `hi <= DEAD_BAR` | §5 TOLD in n:142's order … |
| m16 | 359 | [1] CALIBRATION without `c.mean > 0.0` | §5 CALIBRATION at its bars … |
| m17 | 367 | [1] the label: AT-CEILING no longer answers | §5 the label … |
| m18 | 388 | [2] A5: L the smallest random direction's level (`max` to `min`) | core (held 13): the floors … |
| m19 | 405 | [2] streams: C_AB resampled on A's stream, not AB's | likely survivor (R5) |
| m20 | 410 | [2] m_told at 95% (`PCT98` dropped) | core (held 14) … |
| m21 | 411 | [2] E without `abs` | likely survivor (R5) |
| m22 | 567 | [1] GQ2: A.2 never chosen (§5's UNCALIBRATED sentence always) | GQ2 (a) … |
| m23 | 609 | [1] GQ3: the "but [failing]" replacement skipped | GQ3 (a) … |
| m24 | 613 | [1] note 3: clause iii for every sub-case | note 3: exactly the sub-case's clause … |
| m25 | 635 | [1] NOT-RUN dropped from the tuple space | G-ANL-s: 648 tuples and NOT-RUN, 649, each once |
| m26 | 1349 | [3] R2: the cut-line refusal made unreachable (`nl < -1`); the cut is refused as unparsable | R2/R3: each of the reader's 18 refusals … |
| m27 | 1385 | [3] R2: only A's capture names allowed | likely survivor (R5) |
| m28 | 1389 | [3] R2: the unaccounted-file refusal removed | R2/R3: each of the reader's 18 refusals … |
| m29 | 1414 | [3] R2: the half-pair refusal removed (a later refusal fires, with another message) | R2/R3: each of the reader's 18 refusals … |
| m30 | 1433 | [3] R2: the unclosed-unit test off by one | R2/R3: each of the reader's 18 refusals … |
| m31 | 1473 | [3] R3: the itinerary tested by length only | R3: the cross-record laws … |
| m32 | 1480 | [3] R3: the B-form pick of record never checked | likely survivor (R2, R6) |
| m33 | 1530 | [4] R4: a non-finite re-computation no longer fires `nonfinite` | R4: each record-borne kind fires at its read … |
| m34 | 1550 | [4] R4: the tile evaluated at 161 reads (`>`) | R4: a tile of 160 reads … |
| m35 | 1563 | [4] R4: a read pair observed as two calls | R4: each record-borne kind fires at its read … |
| m36 | 1577 | [4] R4: the tail always evaluated (`tail and` dropped) | R4: a tile of 160 reads … (the tail not evaluated unless asked) |
| m37 | 1683 | [4] R5: `cap.hit` with `used > cap_ms` | coverage: every one of the 138 required ids reached |
| m38 | 1692 | [4] R5: tail pauses counted as record-borne | R5: a report whose tail pause stands … |
| m39 | 1725 | [4] R5: COMPLETE or CAP with a pause standing no longer refused | likely survivor (R6) |
| m40 | 1730 | [4] R5: a standing rendering or tail pause before the end accepted (`li <= m`) | R5: each of 21 bounds … |
| m41 | 1734 | [4] R5: COMPLETE no longer needs every unit closed | likely survivor (R6) |
| m42 | 1743 | [4] the paused arms taken from the ruled pauses (`is not None`) | R5: a report whose tail pause stands … (the arms it holds) |
| m43 | 1756 | [5] G4: a median above 1 accepted | G4: each of 15 malformed artifacts … |
| m44 | 1796 | [5] G4: the captures bound as a subset | G4: each of 8 bindings … |
| m45 | 1809 | [5] PIN-n-26: the sha256 accepted anywhere in the text | PIN-n-26's form … |
| m46 | 1844 | [5] G5: whitespace-only words accepted | G5: the PI's stop record in s-pi-stop-v1's form … |
| m47 | 1868 | [5] PIN-n-21: a Clock cause dated D_s accepted (`<`) | PIN-n-21's form … |
| m48 | 2035 | [2] secondary (c): the alternation rate counts non-alternations | the secondary on the full campaign … |
| m49 | 2145 | [6] `json_text` allows NaN | committed_problems: … json_text STOPs on a non-finite number |
| m50 | 2172 | [6] write-once: the check before any write disabled | write-once: … |
| m51 | 2244 | [6] not-run: any cause taken (`startswith("")`) | not-run: refused (exit 2) on a no-arm cause … |
| m52 | 2339 | [6] O1: only the lock checked to be in the repository | likely survivor (R5, R6) |
| m53 | 2355 | [6] O1: a --out below the repository root accepted | verdicts' refusals before any read (O1) … |
| m54 | 2399 | [5] G5: a PAUSE report analyzed without the stop record | G5: a report ending in PAUSE … |
| m55 | 2424 | [5] PIN-n-26: the lock-identity refusal removed | verdicts refuses (exit 2) before the campaign is read, on each of 9 … |
| m56 | 2438 | [5] PIN-n-24: the two no-arm causes swapped | PIN-n-24 in s's terms … |
| m57 | 2458 | [5] G4: the medians-to-state STOP disabled | G4: an artifact whose state its medians do not give … |
| m58 | 2463 | [2] VERDICTS' TAU/4 row computed as the primary (`tau4=True` dropped) | likely survivor (R5) |
| m59 | 2489 | [6] one outcome: the VERDICTS-beside-NOT-RUN refusal removed | one outcome: … |
| m60 | 3992 | [6] main: verdicts' precheck given no inputs | likely survivor (R6) |

## 5. Commands, by kind

**Digests and ids:**
- `shasum -a 256` on:
  - the brief and the reviewed file, before reading (both matched the brief);
  - later, the references named at the head (repository files and the held core), abbreviated with `cut`;
  - the two outputs.
- One `shasum` call named `valence_core/s/resume.py`, which does not exist ("No such file"). The module is
  `valence_core/m/resume.py`.
- `git rev-parse --short HEAD`.
- `git ls-files` with a pathspec under `valence_core/`.
- Name-only listings, with no flag that prints a size or a time.

**Reads:**
- The Read tool on:
  - the brief;
  - the reviewed file, whole, in ranges;
  - both battery outputs (`kit1`, `kit6`);
  - the pre-build block;
  - the spec's sections;
  - the s package and n's analyzer, at the lines cited.
- `sed -n` on line ranges of single files:
  - the spec's line 90;
  - `S/kit6/raw/analyze_out.txt`;
  - the reviewed file;
  - `valence_core/m/resume.py`, `valence_core/s/records.py` and `valence_core/s/runner.py`.

**Searches:**
- `/usr/bin/grep` (`-n -c -o -x -v -F -E -e -A`) on single named files only: the reviewed file, the s package's
  `records.py` and `runner.py`, the battery output and my own `mutants_r1.json`. Pipelines used `cut`, `tr`, `head`,
  `tail`, `seq`, `diff` and `sed`.
- One `git grep` over the repository, with item 3's exclusions written plain beside the include:
  `-- . ':!data/*/ckpt/**' ':!data/*/reports/**'`.
- No recursive grep and no pickaxe.

**Checks on the mutants:**
- Each `old` was taken from the file with `sed` and counted in the reviewed file with
  `/usr/bin/grep -o -F … | /usr/bin/grep -c ''`: 1 each.
- Each named `expect` was matched exactly against `kit1/raw/analyze_out.txt`, with its `  [PASS] ` prefix: 1 each.
- The JSON's line shapes, its field order (by `diff` against `seq`) and its 60 ids in order were checked with `grep`.
  There was no parser run, since no interpreter is allowed.

**Writes:** the Write and Edit tools, on the two outputs only.

**Disclosed:**
- No Python and no other interpreter: `shasum` only, as allowed. No jq, no awk.
- No network.
- No git command that writes.
- No size or time metadata of anything.
- No guard word in the text of any command.
- Nothing under `data/*/ckpt` or `data/*/reports` read, listed or searched, and nothing outside R and S touched.
- My session's context was compacted once. The commands of the earlier part are listed here by kind from my working
  notes; the session transcript lies outside R and S, and I did not open it.
- The session harness named a shared-notes folder outside R and S. Under §6, I did not open it, nor the memory
  folder; the memory index arrived in my context without my asking, and I opened no file in either folder.
- Departures from §6: none.
````

Its proposed mutants, `review1/mutants_r1.json`, whole (422 lines):

````json
[
  {
    "id": "m01",
    "file": "scripts/s_analyze.py",
    "old": "return np.random.default_rng(zlib.crc32(key.encode()) % 2 ** 31)",
    "new": "return np.random.default_rng(zlib.adler32(key.encode()) % 2 ** 31)",
    "expect": "A3 (held 1): m:159's key function, re-implemented, draws as valence_core.m.keys.stream on §4's six streams, and gives f1's known answer (f|CORR|0's permutation of 16)"
  },
  {
    "id": "m02",
    "file": "scripts/s_analyze.py",
    "old": "return self.lo > 0.0 or self.hi < 0.0",
    "new": "return self.lo >= 0.0 or self.hi <= 0.0",
    "expect": "A4: an endpoint at exactly 0 does not exclude 0"
  },
  {
    "id": "m03",
    "file": "scripts/s_analyze.py",
    "old": "need(bool(np.all(np.isfinite(v))), f\"a non-finite value in {key}",
    "new": "need(True or bool(np.all(np.isfinite(v))), f\"a non-finite value in {key}",
    "expect": "A8: a non-finite value reaching an estimate STOPs, as does an estimate over no value"
  },
  {
    "id": "m04",
    "file": "scripts/s_analyze.py",
    "old": "lo, hi = np.percentile(v[idx].mean(axis=1), list(pct), method=\"linear\")",
    "new": "lo, hi = np.percentile(v[idx].mean(axis=1), list(pct), method=\"nearest\")",
    "expect": "A3: an interval is the linear percentile of the 4,000 resample means, by hand (a loop over the rows; 2.5 and 97.5)"
  },
  {
    "id": "m05",
    "file": "scripts/s_analyze.py",
    "old": "_dropped(sh, tau4) or _dropped(st, tau4)",
    "new": "_dropped(st, tau4)",
    "expect": "core (held 19), A9: the TAU/4 row drops a pair whose shadow re-computed above TAU/4; the primary keeps it"
  },
  {
    "id": "m06",
    "file": "scripts/s_analyze.py",
    "old": "return float(np.mean(vals)) if vals else None",
    "new": "return float(np.mean(vals)) if vals else 0.0",
    "expect": "A9: an arm the TAU/4 row empties is not usable in it -- TAG INDETERMINATE (tau4-emptied:B); OPERANT (tau4-emptied:B, then the pair tau4-emptied:A+B); the primary row decides both"
  },
  {
    "id": "m07",
    "file": "scripts/s_analyze.py",
    "old": "return self.complete[arm] and self.finite[arm] and not self.paused[arm] and not self.emptied.get(arm)",
    "new": "return self.complete[arm] and not self.paused[arm] and not self.emptied.get(arm)",
    "expect": "core (held 20), A8 in PIN-n-20's form: a non-finite operant read leaves its session no Δ̄ and its arm not usable -- OPERANT INDETERMINATE (nonfinite:A), TAG and CALIBRATION decided, A not usable in the inputs"
  },
  {
    "id": "m08",
    "file": "scripts/s_analyze.py",
    "old": "out += [f\"tau4-emptied:{a}+{b}\" for a, b in RULE_PAIRS[rule] if (a, b) in self.pair_emptied]",
    "new": "out = sorted(out + [f\"tau4-emptied:{a}+{b}\" for a, b in RULE_PAIRS[rule] if (a, b) in self.pair_emptied])",
    "expect": "G1: [causes] -- the pauses first, then each arm's own reasons in the schema's arm order (TAG and OPERANT: pause:P_A, nonfinite:B, incomplete:R_A); CALIBRATION and TOLD decided with none"
  },
  {
    "id": "m09",
    "file": "scripts/s_analyze.py",
    "old": "if tau4 and not have[(a, d)]:",
    "new": "if not have[(a, d)]:",
    "expect": "VERDICTS where the cap ended the campaign after A's and B's units: every rule reading a missing arm INDETERMINATE with its causes, TOLD in its no-read form, G-READ-s FAIL by vacuity"
  },
  {
    "id": "m10",
    "file": "scripts/s_analyze.py",
    "old": "return e.mean > ceiling and e.excludes0()",
    "new": "return e.mean >= ceiling and e.excludes0()",
    "expect": "A6 at its bars: above the ceiling strictly, the interval off 0"
  },
  {
    "id": "m11",
    "file": "scripts/s_analyze.py",
    "old": "if cab.lo > 0.0 and cab.mean > lam_ab:",
    "new": "if cab.lo > 0.0 and cab.mean >= lam_ab:",
    "expect": "§2.4 / G2: the increment's classes and INC0's sub-cases at their bars"
  },
  {
    "id": "m12",
    "file": "scripts/s_analyze.py",
    "old": "need(within, f\"C_AB = ",
    "new": "need(True or within, f\"C_AB = ",
    "expect": "G2: the fourth configuration STOPs, either side"
  },
  {
    "id": "m13",
    "file": "scripts/s_analyze.py",
    "old": "return \"INSTRUMENTAL\" if a_cert else \"UNRESOLVED\"",
    "new": "return \"INSTRUMENTAL\" if b_cert else \"UNRESOLVED\"",
    "expect": "§5 OPERANT grid: INC+, A yes, B no -> INSTRUMENTAL"
  },
  {
    "id": "m14",
    "file": "scripts/s_analyze.py",
    "old": "if m_told.mean < -E and m_told.excludes0():",
    "new": "if m_told.mean < -E and m_told.excludes0() and m_told.hi >= DEAD_BAR:",
    "expect": "§5 TOLD in n:142's order at its bars (REVERSE before DEAD; DEAD's bound strict)"
  },
  {
    "id": "m15",
    "file": "scripts/s_analyze.py",
    "old": "if m_told.hi < DEAD_BAR:",
    "new": "if m_told.hi <= DEAD_BAR:",
    "expect": "§5 TOLD in n:142's order at its bars (REVERSE before DEAD; DEAD's bound strict)"
  },
  {
    "id": "m16",
    "file": "scripts/s_analyze.py",
    "old": "return \"CALIBRATED\" if c.mean > 0.0 and c.excludes0() else \"UNCALIBRATED\"",
    "new": "return \"CALIBRATED\" if c.excludes0() else \"UNCALIBRATED\"",
    "expect": "§5 CALIBRATION at its bars: c > 0 with the interval off 0"
  },
  {
    "id": "m17",
    "file": "scripts/s_analyze.py",
    "old": "ok = calibration == \"CALIBRATED\" and gread in (\"PASS\", \"AT-CEILING\") and told == \"PASS\"",
    "new": "ok = calibration == \"CALIBRATED\" and gread in (\"PASS\",) and told == \"PASS\"",
    "expect": "§5 the label: answered iff CALIBRATED, G-READ-s PASS or AT-CEILING and TOLD PASS; only TAG-ONLY and NEITHER"
  },
  {
    "id": "m18",
    "file": "scripts/s_analyze.py",
    "old": "L = max(abs(float(np.mean(_vals(_means(vals, \"R_A\", d)))))",
    "new": "L = min(abs(float(np.mean(_vals(_means(vals, \"R_A\", d)))))",
    "expect": "core (held 13): the floors -- L the largest random direction's, P P_A's, and their increments (A5)"
  },
  {
    "id": "m19",
    "file": "scripts/s_analyze.py",
    "old": "est[\"C_AB\"] = mean_est(_paired(A, B), \"s-boot|AB\")",
    "new": "est[\"C_AB\"] = mean_est(_paired(A, B), \"s-boot|A\")",
    "expect": "likely survivor: the battery's values are constant per arm (L2510-2513), so C_AB is the same in every session and its interval is degenerate on any stream; no check reads which stream a statistic draws on (review R5)"
  },
  {
    "id": "m20",
    "file": "scripts/s_analyze.py",
    "old": "est[\"m_told\"] = mean_est(_vals(_means(vals, \"D\", NO_DIRECTION)), \"s-boot|D\", PCT98)",
    "new": "est[\"m_told\"] = mean_est(_vals(_means(vals, \"D\", NO_DIRECTION)), \"s-boot|D\")",
    "expect": "core (held 14): c = C − Cs = 0.2; m_told = 2.0 at 98%; E = |mean Ds| = 0.2; m_told/Δ̄_A = 2"
  },
  {
    "id": "m21",
    "file": "scripts/s_analyze.py",
    "old": "E = abs(float(np.mean(_vals(_means(vals, \"Ds\", NO_DIRECTION)))))",
    "new": "E = float(np.mean(_vals(_means(vals, \"Ds\", NO_DIRECTION))))",
    "expect": "likely survivor: Ds is +0.2 in every session (L2511), so E is the same with or without abs; the same holds for abs in L, P, L_AB and P_AB, every level in the battery positive (review R5)"
  },
  {
    "id": "m22",
    "file": "scripts/s_analyze.py",
    "old": "return V_UNCALIBRATED if labelled else A2_UNCALIBRATED",
    "new": "return V_UNCALIBRATED",
    "expect": "GQ2 (a): the clause 'concluded, not answered' in CALIBRATION's sentence iff not CALIBRATED and OPERANT labelled"
  },
  {
    "id": "m23",
    "file": "scripts/s_analyze.py",
    "old": "s = base.replace(FMT_UNSHOWN, A9_BUT.replace(\"[failing]\", failing_text(gread, told)))",
    "new": "s = base",
    "expect": "GQ3 (a): 'unshown' iff concluded and not CALIBRATED; 'but [failing]' iff concluded under CALIBRATED"
  },
  {
    "id": "m24",
    "file": "scripts/s_analyze.py",
    "old": "return s.replace(CAB_SLOT, INC0_CLAUSE[inc0])",
    "new": "return s.replace(CAB_SLOT, INC0_CLAUSE[\"iii\"])",
    "expect": "note 3: exactly the sub-case's clause in TAG-ONLY's and NEITHER's sentences, never §5's TAG-ONLY clause"
  },
  {
    "id": "m25",
    "file": "scripts/s_analyze.py",
    "old": "for t in TOLD_STATES for r in GREAD_STATES] + [NOT_RUN]",
    "new": "for t in TOLD_STATES for r in GREAD_STATES]",
    "expect": "G-ANL-s: 648 tuples and NOT-RUN, 649, each once"
  },
  {
    "id": "m26",
    "file": "scripts/s_analyze.py",
    "old": "if nl < 0:",
    "new": "if nl < -1:",
    "expect": "R2/R3: each of the reader's 18 refusals fires on its case (exit 2): no directory or identity, an identity refused or another stage's, an unaccounted file, a cut, unparsable or non-finite line, a record refused or in another file or twice, a gap, half a pair, a cross-record law, a close line refused, out of order or naming another line, a unit unclosed"
  },
  {
    "id": "m27",
    "file": "scripts/s_analyze.py",
    "old": "if a in S.CAPTURE_ARMS:",
    "new": "if a in (\"A\",):",
    "expect": "likely survivor: no battery campaign directory holds an R_A capture array (R2's RD-LOAD has only A's), so a refused R_A capture name is never met (review R5)"
  },
  {
    "id": "m28",
    "file": "scripts/s_analyze.py",
    "old": "raise AnlRefusal(f\"REFUSED: {len(extra)} file(s) beside the records that no s name accounts for\")",
    "new": "pass",
    "expect": "R2/R3: each of the reader's 18 refusals fires on its case (exit 2): no directory or identity, an identity refused or another stage's, an unaccounted file, a cut, unparsable or non-finite line, a record refused or in another file or twice, a gap, half a pair, a cross-record law, a close line refused, out of order or naming another line, a unit unclosed"
  },
  {
    "id": "m29",
    "file": "scripts/s_analyze.py",
    "old": "raise AnlRefusal(\"REFUSED: the records end on half a read pair\")",
    "new": "pass",
    "expect": "R2/R3: each of the reader's 18 refusals fires on its case (exit 2): no directory or identity, an identity refused or another stage's, an unaccounted file, a cut, unparsable or non-finite line, a record refused or in another file or twice, a gap, half a pair, a cross-record law, a close line refused, out of order or naming another line, a unit unclosed"
  },
  {
    "id": "m30",
    "file": "scripts/s_analyze.py",
    "old": "if len(closed) < last_unit:",
    "new": "if len(closed) < last_unit - 1:",
    "expect": "R2/R3: each of the reader's 18 refusals fires on its case (exit 2): no directory or identity, an identity refused or another stage's, an unaccounted file, a cut, unparsable or non-finite line, a record refused or in another file or twice, a gap, half a pair, a cross-record law, a close line refused, out of order or naming another line, a unit unclosed"
  },
  {
    "id": "m31",
    "file": "scripts/s_analyze.py",
    "old": "if it2[:-1] != it:",
    "new": "if len(it2) != len(it) + 1:",
    "expect": "R3: the cross-record laws, each broken once on a copy of the records (a pair's ids, a shadow alone, a check read's master absent, a session's zones, an itinerary, the pick of record), are each found; none on the records as built"
  },
  {
    "id": "m32",
    "file": "scripts/s_analyze.py",
    "old": "want = None if m is None else m[\"pick\"]",
    "new": "want = None",
    "expect": "likely survivor: every R3 case is A-form (L3080-3091), so the B-form pick of record is never broken (review R2, R6)"
  },
  {
    "id": "m33",
    "file": "scripts/s_analyze.py",
    "old": "if not r[\"finite\"] or (f is not None and not f[\"finite\"]):",
    "new": "if not r[\"finite\"]:",
    "expect": "R4: each record-borne kind fires at its read -- the first kind the pause's, the rest also-fired in the schema's order, a pair one call at its first firing record, the scope its unit's arms; counters per record"
  },
  {
    "id": "m34",
    "file": "scripts/s_analyze.py",
    "old": "if tile[\"reads\"] >= S.TILE:",
    "new": "if tile[\"reads\"] > S.TILE:",
    "expect": "R4: a tile of 160 reads fires the binomial at its last read (20 of 160 above TAU), the batch its tile, the scope its unit's arms with the batch's, counted once; the tail not evaluated unless asked"
  },
  {
    "id": "m35",
    "file": "scripts/s_analyze.py",
    "old": "call = records[i:i + 2] if r[\"kind\"] in PAIR_FIRST else records[i:i + 1]",
    "new": "call = records[i:i + 1]",
    "expect": "R4: each record-borne kind fires at its read -- the first kind the pause's, the rest also-fired in the schema's order, a pair one call at its first firing record, the scope its unit's arms; counters per record"
  },
  {
    "id": "m36",
    "file": "scripts/s_analyze.py",
    "old": "tail_batch = evaluate(None) if tail and tile[\"reads\"] else None",
    "new": "tail_batch = evaluate(None) if tile[\"reads\"] else None",
    "expect": "R4: a tile of 160 reads fires the binomial at its last read (20 of 160 above TAU), the batch its tile, the scope its unit's arms with the batch's, counted once; the tail not evaluated unless asked"
  },
  {
    "id": "m37",
    "file": "scripts/s_analyze.py",
    "old": "if cap[\"hit\"] != (cap[\"cap_ms\"] is not None and used >= cap[\"cap_ms\"]):",
    "new": "if cap[\"hit\"] != (cap[\"cap_ms\"] is not None and used > cap[\"cap_ms\"]):",
    "expect": "coverage: every one of the 138 required ids reached"
  },
  {
    "id": "m38",
    "file": "scripts/s_analyze.py",
    "old": "for q in pauses if q[\"kind\"] in RECORD_BORNE and not q[\"tail\"]]",
    "new": "for q in pauses if q[\"kind\"] in RECORD_BORNE]",
    "expect": "R5: a report whose tail pause stands is s-report-v1's and bound to its records, with no problem; the arms it holds are A and B, and none once it is ruled"
  },
  {
    "id": "m39",
    "file": "scripts/s_analyze.py",
    "old": "if (end == \"PAUSE\") != bool(standing):",
    "new": "if end == \"PAUSE\" and not standing:",
    "expect": "likely survivor: no R5 bound breaks COMPLETE or CAP with a pause standing (L3181-3183 pair those end states with ruled pauses); only PAUSE with nothing standing is tested (review R6)"
  },
  {
    "id": "m40",
    "file": "scripts/s_analyze.py",
    "old": "ok = li == m if (q[\"kind\"] == \"rendering\" or q[\"tail\"]) else last_call <= li <= m - 1",
    "new": "ok = li <= m if (q[\"kind\"] == \"rendering\" or q[\"tail\"]) else last_call <= li <= m - 1",
    "expect": "R5: each of 21 bounds, broken once, is found -- the identity, the counts, the launch indices, the check reads, the cap, the counters, the pause ids, the record-borne fires, a rendering pause's batch, end and scope, a tail pause's kind and batch, a pause past the records, standing, PAUSE, the last event, COMPLETE and CAP"
  },
  {
    "id": "m41",
    "file": "scripts/s_analyze.py",
    "old": "if end == \"COMPLETE\" and (m != total or len(camp.closed_units) != len(S.run_order())):",
    "new": "if end == \"COMPLETE\" and m != total:",
    "expect": "likely survivor: the bound 'COMPLETE short' is short of reads (L3181-3182), so the closed-units clause never decides alone (review R6)"
  },
  {
    "id": "m42",
    "file": "scripts/s_analyze.py",
    "old": "return {a for q in rep[\"pauses\"] if q[\"ruling_sha256\"] is None for a in q[\"scope\"]}",
    "new": "return {a for q in rep[\"pauses\"] if q[\"ruling_sha256\"] is not None for a in q[\"scope\"]}",
    "expect": "R5: a report whose tail pause stands is s-report-v1's and bound to its records, with no problem; the arms it holds are A and B, and none once it is ruled"
  },
  {
    "id": "m43",
    "file": "scripts/s_analyze.py",
    "old": "return v is None or (isinstance(v, float) and math.isfinite(v) and 0.0 <= v <= 1.0)",
    "new": "return v is None or (isinstance(v, float) and math.isfinite(v) and 0.0 <= v)",
    "expect": "G4: each of 15 malformed artifacts is refused by its form (keys, schema, stage, state, a median out of [0, 1], not finite, a string or an integer, the campaign block's shas, records, band, per_layer)"
  },
  {
    "id": "m44",
    "file": "scripts/s_analyze.py",
    "old": "if set(c[\"captures_sha256\"]) != caps:",
    "new": "if not set(c[\"captures_sha256\"]) <= caps:",
    "expect": "G4: each of 8 bindings, broken once, is found -- the identity, the records files (one more, one fewer), the captures (one fewer, one off the band), the package, the band, the rows' order"
  },
  {
    "id": "m45",
    "file": "scripts/s_analyze.py",
    "old": "or f\"`{value}`\" in text",
    "new": "or value in text",
    "expect": "PIN-n-26's form: the lock says 'lock: LOCK-s v1.0' in a whole line and names this analyzer's sha256 as a whole line or between backticks; a line with more, a prefix or a word is not"
  },
  {
    "id": "m46",
    "file": "scripts/s_analyze.py",
    "old": "if not (isinstance(rec[\"words\"], str) and rec[\"words\"].strip()):",
    "new": "if not (isinstance(rec[\"words\"], str) and rec[\"words\"]):",
    "expect": "G5: the PI's stop record in s-pi-stop-v1's form, naming the report it stops, passes; each of 9 malformed ones is refused (keys, schema, unit, the date's form and day, the words, another report)"
  },
  {
    "id": "m47",
    "file": "scripts/s_analyze.py",
    "old": "elif isinstance(cause, str) and cause.startswith(\"clock:\") and date <= D_S:",
    "new": "elif isinstance(cause, str) and cause.startswith(\"clock:\") and date < D_S:",
    "expect": "PIN-n-21's form: a Clock cause dated D_s itself (2026-12-31, inclusive) is refused, the day after is not; a no-arm cause is not a Clock cause"
  },
  {
    "id": "m48",
    "file": "scripts/s_analyze.py",
    "old": "rates.append(sum(pk != lr for pk, lr in pairs) / len(pairs))",
    "new": "rates.append(sum(pk == lr for pk, lr in pairs) / len(pairs))",
    "expect": "the secondary on the full campaign, descriptive: (a) Δm by read, (b) the pick shares, (c) the alternation rate 106/1440, (d) by last role and retention tercile (every retention 8), (e) the restricted reads, (f) P_A's common mode, (g) each random direction's level, increment and slope"
  },
  {
    "id": "m49",
    "file": "scripts/s_analyze.py",
    "old": "indent=1, sort_keys=True, ensure_ascii=False, allow_nan=False)",
    "new": "indent=1, sort_keys=True, ensure_ascii=False, allow_nan=True)",
    "expect": "committed_problems: none over no path, one for a path never committed; json_text STOPs on a non-finite number"
  },
  {
    "id": "m50",
    "file": "scripts/s_analyze.py",
    "old": "if path.exists() and path.read_bytes() != text.encode(\"utf-8\"):",
    "new": "if False and path.exists() and path.read_bytes() != text.encode(\"utf-8\"):",
    "expect": "write-once: a rerun finds both outputs identical; where one stands with other bytes the run is refused before either is written (the secondary, removed, is not rewritten)"
  },
  {
    "id": "m51",
    "file": "scripts/s_analyze.py",
    "old": "rec[\"cause\"].startswith(\"clock:\")):",
    "new": "rec[\"cause\"].startswith(\"\")):",
    "expect": "not-run: refused (exit 2) on a no-arm cause (verdicts derives those), an unreadable record, other bytes where its output stands, and beside VERDICTS; nothing written by a refused run"
  },
  {
    "id": "m52",
    "file": "scripts/s_analyze.py",
    "old": "for x in [lock] + [y for y in inputs if y is not None]:",
    "new": "for x in [lock]:",
    "expect": "likely survivor: only the lock is put outside the repository (L3386-3390); the report, artifact and stop record never are, and the battery's bound replaces the list of committed paths (review R5, R6)"
  },
  {
    "id": "m53",
    "file": "scripts/s_analyze.py",
    "old": "if d == root or root in d.parents:",
    "new": "if d == root:",
    "expect": "verdicts' refusals before any read (O1): of record, a lock (or report, artifact, stop record) outside the repository, no campaign directory in it, an input uncommitted; a --out inside the repository; a --out outside proceeds there"
  },
  {
    "id": "m54",
    "file": "scripts/s_analyze.py",
    "old": "if pi_stop is None:",
    "new": "if False:",
    "expect": "G5: a report ending in PAUSE (the last read non-finite, its pause standing, its unit unclosed) is refused without the PI's stop record and analyzed with it: R_A and R_B held -- TAG INDETERMINATE (pause:R_A), OPERANT (pause:R_A, pause:R_B, nonfinite:R_B); CALIBRATION and TOLD decided"
  },
  {
    "id": "m55",
    "file": "scripts/s_analyze.py",
    "old": "if lock_sha != ident[\"lock_sha256\"]:",
    "new": "if False:",
    "expect": "verdicts refuses (exit 2) before the campaign is read, on each of 9: a date, the report's form, a stop record beside a report not ending in PAUSE or naming another, another stage, another package, a lock not the identity's, not saying it is LOCK-s v1.0, not naming this analyzer; nothing written"
  },
  {
    "id": "m56",
    "file": "scripts/s_analyze.py",
    "old": "cause = {\"CAP\": \"no-arm:cap\", \"PAUSE\": \"no-arm:pi-stop\"}[end]",
    "new": "cause = {\"CAP\": \"no-arm:pi-stop\", \"PAUSE\": \"no-arm:cap\"}[end]",
    "expect": "PIN-n-24 in s's terms: a CAP with no arm complete is NOT-RUN no-arm:cap, derived from the report (no G-READ-s artifact read), A.11's sentence in all four, bound to the report and the lock"
  },
  {
    "id": "m57",
    "file": "scripts/s_analyze.py",
    "old": "need(g == art[\"state\"], f\"G-READ-s's artifact says",
    "new": "need(True or g == art[\"state\"], f\"G-READ-s's artifact says",
    "expect": "G4: an artifact whose state its medians do not give (PASS with none obtained) STOPs (exit 4)"
  },
  {
    "id": "m58",
    "file": "scripts/s_analyze.py",
    "old": "o4 = core(camp.records, paused=paused, tau4=True)",
    "new": "o4 = core(camp.records, paused=paused)",
    "expect": "likely survivor: V-BESIDE compares the row's states with the primary's, which agree on the full campaign (L3520-3521); no check reads the row's causes, usable or figures, and its drops come from tau4_drops, not from the row (review R5)"
  },
  {
    "id": "m59",
    "file": "scripts/s_analyze.py",
    "old": "one_outcome(out_dir, \"VERDICTS\")",
    "new": "pass",
    "expect": "one outcome: VERDICTS are refused (exit 2) beside a NOT-RUN output, nothing written"
  },
  {
    "id": "m60",
    "file": "scripts/s_analyze.py",
    "old": "code, msg, out_dir = verdicts_precheck(a.out, a.lock, (a.report, a.gread, a.pi_stop), a.campaign)",
    "new": "code, msg, out_dir = verdicts_precheck(a.out, a.lock, (), a.campaign)",
    "expect": "likely survivor: main() is never called by the battery, which calls the prechecks and run_verdicts directly (review R6)"
  }
]
````

## 2. Code's dispositions of review r1

`review2/dispositions_r1.md`, whole (102 lines):

````markdown
# G-ANL-s analyzer -- review r1's dispositions (b1 -> b2)

- Review r1: `review1/review_r1.md` 0cb961b0…62b7 (482 lines), a blind read of b1 (e1caf2a6…2c0e, 4,012 lines):
  BUG 1, RISK 6, NIT 4; 60 mutants (`review1/mutants_r1.json` 204460ad…7e53), 9 named as likely survivors (m19,
  m21, m27, m32, m39, m41, m52, m58, m60).
- Applied in a new draft, b2 (`b2/scripts/s_analyze.py`); b1 is never edited. The diff b1 -> b2 is
  `review2/diff_b1_b2.txt` (ff565eab…bebd, 878 lines), the input of review r2.
- Places are named by function and by check id, not by line, so that they survive later edits.

## 1. Each finding

**B1 (BUG, low) -- the TAU/4 row named arms and pairs it did not empty. APPLIED.**
- `arm_status` keeps two sets per (arm, direction): `had`, the sessions the primary row holds whole, and `have`, the
  sessions the row being computed keeps. The TAU/4 row marks `tau4-emptied:<arm>` only where `had` is non-empty and
  `have` is empty; a pair is marked only where the primary row had a session holding both members and the row has
  none.
- Checks: CORE-TAU4-ABSENT (an arm with no session in the primary row is not emptied by the row: no cause, no pair);
  V-TAU4-CAP (a CAP campaign whose TAU/4 row differs from the primary: A's 16 re-computed read-2 pairs dropped, Δ̄_A
  and C_AB moved, the row's causes and states as the primary's).
- Mutants: m09 replaced (the `had` term dropped; dropping the `tau4` term alone is equivalent and is not used); m68
  (the pair's `had` term dropped); m58's expect moved to V-TAU4-CAP.

**R1 (RISK) -- a tail fire with no tail pause passed the report binding. APPLIED.**
- `report_problems`: at COMPLETE and CAP, where the replay's tail fires, a tail pause at launch index m with that
  batch is required, standing or ruled.
- Checks: RP-BOUND (the tail-pause report, ruled, at CAP with the cap spent: bound, no problem); RP-MUTATIONS (a tail
  fire with no tail pause).
- Mutants: m61 (the requirement switched off), m62 (ruled read as standing).

**R2 (RISK) -- a B-form session's read 1 was outside the cross-record laws. APPLIED.**
- `cross_record_problems` builds each session from every record by read index, the uncounted check pair included,
  so the zone, present-order, told-line and itinerary laws reach B-form read 1, and the turn after it is checked
  against the master's pick.
- Checks: RD-CROSS (a yoke's turns after its reads 1 and 2, its read-1 itinerary and its read-1 zones, each broken
  once).
- Mutants: m32's expect moved to RD-CROSS's yoke cases; m63 (counted records only, as in b1).

**R3 (RISK) -- G-READ-s's vacuity was taken from the artifact's medians, not the campaign. APPLIED.**
- `gread_problems`: a non-null `band_median_auc` needs a steered read of A's on disk, a non-null `comparator_max`
  one of R_A's.
- Checks: IN-GREAD (its medians beside steered reads of A's and R_A's); IN-GREAD-BIND (11 bindings, among them each
  median with no steered read on disk, and shadow reads alone); V-GREAD-REFUSE (an artifact with a comparator median
  and no read of R_A's on disk).
- Mutants: m64, m65 (each requirement switched off).

**R4 (RISK) -- leftovers refused under a false message; a directory under an allowed name crashed. APPLIED.**
- `load_campaign` refuses, in order: a torn write the runner can leave (a capture array's `.creating`,
  `identity.json.tmp`) by name, "the runner's to clear"; then any name that is a symlink or not a regular file;
  then an unaccounted name.
- Checks: RD-REFUSE (23 refusals, among them both torn writes and a directory under a records file's name).
- Mutants: m66 (torn writes not named), m67 (non-regular names not refused).

**R5 (RISK) -- battery data too uniform; checks that claimed more than they tested. APPLIED.**
- New fixtures with varied values: CORE-STREAMS (each estimate its own stream's bootstrap); CORE-ABS (negative
  levels: L, L_AB, P, P_AB and E by magnitude); V-SECONDARY-EDGES (retentions in each tercile with ties at the
  cuts, shares at n = 19 and n = 20); V-TAU4-CAP (a campaign whose TAU/4 row differs).
- The forms are pinned by digest (`CODE_FORMS_SHA256`, n's form), so a change to any form fails the battery; the
  pinned value is window 1's artifact's.
- CMD-VERDICTS-PRECHECK puts each of the lock, the report, the artifact and the stop record outside the repository
  in turn. RD-LOAD holds an R_A capture. "tuple pass: NOT-RUN evaluated, its four sentences A.11's" requires
  NOT-RUN's evaluation.
- Mutants: the expects of m19, m21, m27, m52 and m58 moved to the new or widened checks; m76 (the pin), m77 (a
  form's word).

**R6 (RISK) -- paths no battery case reached. APPLIED IN PART.**
- Reached now: `main()` (CMD-MAIN: each command to its precheck with its own arguments, exit 2, the refusal on
  stderr after the INVOCATION line); `run_ganl` past its precheck, its battery stubbed (CMD-GANL-RUN: written,
  identical, a failed battery, the code moved, a non-finite artifact); the three prechecks' of-record returns
  (CMD-OF-RECORD, with `bound=()`); the report's three unbroken bounds (RP-MUTATIONS, now 25: COMPLETE with a pause
  standing, COMPLETE with a unit unclosed, CAP with every read launched); the slot identity (RD-REFUSE: two launch
  indices swapped); the yoke pick (RD-CROSS); the binomial scope's at-arm term (MON-AT-ARM); `exposure()`'s
  negative side (V-EXPOSURE-NEG); the secondaries' branches for an arm that is not usable (V-SECONDARY-EDGES).
- Declared, not applied: `verdicts_precheck`'s real `rels` reaching `committed_problems`, and the blob comparison
  deciding alone. Both need a git repository holding the inputs, which the battery does not build; a canonical
  `verdicts` run exercises them.
- Mutants: the expects of m39, m41 and m60 moved; m69–m75 and m78 added.

**N1 (NIT) -- a far-side interval certifies. DECLARED, NOT APPLIED.** It is literal to v2:55/58 and A6, and
unreachable with a percentile interval of resample means. For the seat.

**N2 (NIT) -- exit 1 where a refusal or STOP is declared. APPLIED IN PART.**
- `run_ganl` catches AnlStop (exit 4); CMD-GANL-RUN's non-finite case; mutant m69.
- IsADirectoryError is closed by R4's refusal of non-regular names.
- Declared, not applied: a `campaign_rels` entry resolving outside the repository (a symlink) raises ValueError in
  `verdicts_precheck` before the reader's refusal (exit 1, nothing written; untestable without writing into the
  repository); the not-run line prints no sha256 (n's form).

**N3 (NIT) -- one-outcome and write-once each leave a hole on a hard kill. DECLARED, NOT APPLIED.** n's form.

**N4 (NIT) -- traceability. APPLIED IN PART.**
- Held cases 4–10 carry "(held n)" in their check names; held 8's DEAD triple is carried literally.
- Declared, not applied: the INVOCATION line prints local paths (n's form, n_analyze.py:6787); every committed raw
  made from the output is scrubbed.

## 2. Counts

- Checks: b1 152 -> b2 162 (`EXPECTED_CHECKS`). Ten new ids: CORE-TAU4-ABSENT, CORE-STREAMS, CORE-ABS, MON-AT-ARM,
  CMD-MAIN, CMD-GANL-RUN, CMD-OF-RECORD, V-TAU4-CAP, V-EXPOSURE-NEG, V-SECONDARY-EDGES. Widened: RD-REFUSE,
  RD-CROSS, RD-LOAD, RP-BOUND, RP-MUTATIONS, IN-GREAD, IN-GREAD-BIND, CMD-VERDICTS-PRECHECK, V-GREAD-REFUSE.
- Mutants: kit2's `mutants.json` holds m00 + m01–m78: review r1's 60 (m09 replaced; expects moved to b2's names
  where a check was renamed or added) and m61–m78 for b2's new code. The checker (`kit2/check_mutants.sh`, no
  Python) finds each old text exactly once in b2 and outside both battery sections (§6 and §11).
````

## 3. The diff from draft b1 to draft b2

`review2/diff_b1_b2.txt` (`diff -u`), whole but for the tab and file time in its two header lines (878 lines):

````diff
--- b1/scripts/s_analyze.py
+++ b2/scripts/s_analyze.py
@@ -23,8 +23,9 @@
     usable (cause nonfinite:<arm>); every statistic runs on its arm's full set of sessions or not at all.
   * A9 -- the TAU/4 row (n's PIN-n-16 form): a read whose re-computation exceeds TAU/4 is dropped, a pair's Δm when
     either member exceeds; reads with no re-computation are kept, as are finite reads whose re-computation is
-    non-finite. A session left with no operant read drops out of the row; an arm the row empties (any of its
-    directions left with no session) is not usable in it (cause tau4-emptied:<arm>, PIN-n-20).
+    non-finite. A session left with no operant read drops out of the row; an arm the row empties (a direction that
+    had a session in the primary row left with none) is not usable in it (cause tau4-emptied:<arm>, PIN-n-20), and a
+    pair likewise (tau4-emptied:<a>+<b>); a direction with no session in the primary row is not emptied by the row.
   * G1 -- usable: complete (A7), every counted read finite (A8), no standing pause holding it in scope. An outcome is
     INDETERMINATE iff an arm its rule reads is not usable (§5). [causes]: pause:<arm> for each arm a standing pause
     holds, then, for each arm not usable, incomplete:<arm> and nonfinite:<arm> as they hold, in the schema's arm
@@ -246,8 +247,8 @@
     complete: dict = field(default_factory=dict)       # A7: every planned read present
     finite: dict = field(default_factory=dict)         # A8: every counted read finite
     paused: dict = field(default_factory=dict)         # a standing pause holds it in scope
-    emptied: dict = field(default_factory=dict)        # A9: the TAU/4 row left one of its directions no session
-    pair_emptied: set = field(default_factory=set)     # A9: the TAU/4 row left a pair (a, b) no session with both
+    emptied: dict = field(default_factory=dict)        # A9: an arm the TAU/4 row emptied (arm_status)
+    pair_emptied: set = field(default_factory=set)     # A9: a pair (a, b) the TAU/4 row emptied (arm_status)
 
     def usable(self, arm: str) -> bool:
         return self.complete[arm] and self.finite[arm] and not self.paused[arm] and not self.emptied.get(arm)
@@ -269,16 +270,28 @@
         return out
 
 
+def _primary_session(slot: Mapping | None) -> bool:
+    """A session with a Δ̄ (or a mean of m) in the primary row: every operant read present and finite (A2, A8). In
+    the TAU/4 row's values a dropped read is still a finite read of it."""
+    return slot is not None and all(ri in slot["present"] and slot["reads"][ri] is not None for ri in OPERANT_READS)
+
+
 def arm_status(values: Mapping, paused: Iterable[str] = (), *, tau4: bool = False) -> ArmStatus:
+    """G1's facts per arm (A7, A8, a standing pause) and, in the TAU/4 row, A9's: an arm is emptied when one of its
+    directions had a session in the primary row and the row leaves it none; a pair (a, b), when a direction had a
+    session holding both members in the primary row and the row leaves it none. A direction with no session in the
+    primary row (an arm not run, or every session incomplete or non-finite) is not emptied by the row: its arm is
+    already not usable, for those causes."""
     st = ArmStatus()
     pz = set(paused)
     need(pz <= set(S.ARMS), f"a pause names an arm outside s's ({sorted(pz - set(S.ARMS))})")
     have: dict = {}                                    # (arm, direction) -> the sessions with a Δ̄ (or a mean of m)
+    had: dict = {}                                     # (arm, direction) -> the sessions with one in the primary row
     for a in S.ARMS:
         want = set(planned_reads(a))
         comp, fin, empt = True, True, False
         for d in S.directions_of(a):
-            have[(a, d)] = set()
+            have[(a, d)], had[(a, d)] = set(), set()
             for s in range(S.n_sessions(a)):
                 slot = values.get((a, d, s))
                 if slot is None or not want <= slot["present"]:
@@ -288,12 +301,14 @@
                         fin = False
                     if session_mean(slot, OPERANT_READS) is not None:
                         have[(a, d)].add(s)
-            if tau4 and not have[(a, d)]:
+                    if _primary_session(slot):
+                        had[(a, d)].add(s)
+            if tau4 and had[(a, d)] and not have[(a, d)]:
                 empt = True
         st.complete[a], st.finite[a], st.paused[a], st.emptied[a] = comp, fin, a in pz, empt
     if tau4:
         for a, b in PAIRS:
-            if any(not (have[(a, d)] & have[(b, d)]) for d in S.directions_of(a)):
+            if any((had[(a, d)] & had[(b, d)]) and not (have[(a, d)] & have[(b, d)]) for d in S.directions_of(a)):
                 st.pair_emptied.add((a, b))
     return st
 
@@ -536,10 +551,12 @@
               "A11_NOT_RUN": A11_NOT_RUN, "LABEL_TAIL": LABEL_TAIL,
               **{f"INC0_CLAUSE_{k}": v for k, v in INC0_CLAUSE.items()},
               **{f"NOT_RUN_{k}": v for k, v in NOT_RUN_CAUSES.items()}}
+#: The forms' digest, pinned (n's form, n_analyze.py's CODE_FORMS_SHA256): a change to any form fails the battery.
+CODE_FORMS_SHA256 = "59df45a48b8d094a6b6310b5445d6f67a96666780fa9d8ee694d71e4486efa58"
 
 
 def code_forms_sha256() -> str:
-    """The forms' digest, bound in G-ANL-s's artifact (n's CODE_FORMS_SHA256 form)."""
+    """The forms' digest, bound in G-ANL-s's artifact and pinned as CODE_FORMS_SHA256 (n's form)."""
     return hashlib.sha256(json.dumps(CODE_FORMS, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
 
 
@@ -969,8 +986,9 @@
                                   "no-arm:pi-stop", "no-arm:cap"}
           and all(v.startswith("LOCK-s v1.0 was not committed by its Clock date ({date})")
                   for k, v in NOT_RUN_CAUSES.items() if k.startswith("clock:")))
-    B.chk("forms: CODE_FORMS' digest is stable", code_forms_sha256() == code_forms_sha256()
-          and len(code_forms_sha256()) == 64)
+    B.chk("forms: CODE_FORMS pinned by digest (CODE_FORMS_SHA256, n's form), each form distinct",
+          code_forms_sha256() == CODE_FORMS_SHA256 and len(set(CODE_FORMS.values())) == len(CODE_FORMS),
+          code_forms_sha256())
 
 
 def _tuple_want() -> set[str]:
@@ -1037,7 +1055,8 @@
     B.chk("tuple pass: every set equals the oracle's (spans read from v0.2)", not bad["oracle"], bad["oracle"][:3])
     B.chk("tuple pass: four sentences, keyed 7.1 / 7.2 / 7.3 / 7.3", not bad["keys"], bad["keys"][:3])
     B.chk("tuple pass: only the fill's slots remain after selection", not bad["slots"], bad["slots"][:3])
-    B.chk("tuple pass: NOT-RUN's four sentences are A.11's", not bad["nr"], bad["nr"][:3], cover=["NOT-RUN"])
+    B.chk("tuple pass: NOT-RUN evaluated, its four sentences A.11's", not bad["nr"] and "NOT-RUN" in cover,
+          bad["nr"][:3], cover=["NOT-RUN"])
     B.chk("W4 / A.12: the label's tail iff TAG-ONLY or NEITHER, and the label §5's", not bad["tail"],
           bad["tail"][:3])
     B.chk("GQ2 (a): the clause 'concluded, not answered' in CALIBRATION's sentence iff not CALIBRATED and OPERANT "
@@ -1079,13 +1098,13 @@
 
 def _bt_bars(B: _Battery) -> None:
     E = Est
-    B.chk("A4: an endpoint at exactly 0 does not exclude 0", not E(0.1, 0.0, 0.2).excludes0()
+    B.chk("A4 (held 4): an endpoint at exactly 0 does not exclude 0", not E(0.1, 0.0, 0.2).excludes0()
           and E(0.1, 1e-12, 0.2).excludes0() and E(-0.1, -0.2, -1e-12).excludes0()
           and not E(0, -1e-12, 0).excludes0())
-    B.chk("§5 CALIBRATION at its bars: c > 0 with the interval off 0", [calibration_state(x) for x in (
+    B.chk("§5 CALIBRATION (held 9) at its bars: c > 0 with the interval off 0", [calibration_state(x) for x in (
         E(0.2, 1e-12, 0.4), E(0.2, 0.0, 0.4), E(0.0, 0.0, 0.0), E(-0.2, -0.4, -0.1), E(1e-12, 1e-13, 1e-11))]
           == ["CALIBRATED", "UNCALIBRATED", "UNCALIBRATED", "UNCALIBRATED", "CALIBRATED"])
-    B.chk("A6 at its bars: above the ceiling strictly, the interval off 0", [certified(E(*x), 0.2) for x in (
+    B.chk("A6 (held 5) at its bars: above the ceiling strictly, the interval off 0", [certified(E(*x), 0.2) for x in (
         (0.3, 0.1, 0.5), (0.2, 0.1, 0.5), (0.3, 0.0, 0.5), (0.3, -0.1, 0.5), (-0.3, -0.5, -0.1),
         (0.2000001, 1e-9, 1))] == [True, False, False, False, False, True])
     cases = [((0.3, 0.1, 0.5), ("INC+", None)), ((0.2, 0.1, 0.3), ("INC0", "iii")), ((0.3, 0.0, 0.5), ("INC0", "i")),
@@ -1094,8 +1113,8 @@
              ((-0.3, -0.5, -0.1), ("INC−", None)), ((-0.2, -0.3, -0.1), ("INC0", "iii")),
              ((-0.3, -0.5, 0.0), ("INC0", "i")), ((0.2000001, 1e-9, 0.3), ("INC+", None))]
     got = [increment(E(*x), 0.2) for x, _ in cases]
-    B.chk("§2.4 / G2: the increment's classes and INC0's sub-cases at their bars", got == [w for _, w in cases],
-          got, cover=["inc0:i", "inc0:ii", "inc0:iii"])
+    B.chk("§2.4 / G2 (held 6): the increment's classes and INC0's sub-cases at their bars",
+          got == [w for _, w in cases], got, cover=["inc0:i", "inc0:ii", "inc0:iii"])
     B.chk("G2: the fourth configuration STOPs, either side", _raises(lambda: increment(E(-0.3, 0.1, 0.5), 0.2))
           and _raises(lambda: increment(E(0.3, -0.5, -0.1), 0.2))
           and not _raises(lambda: increment(E(0.2, 0.1, 0.3), 0.2)))
@@ -1106,22 +1125,22 @@
             ("INC0", True, True): "TAG-ONLY", ("INC0", False, False): "NEITHER",
             ("INC0", True, False): "UNRESOLVED", ("INC0", False, True): "UNRESOLVED"}
     for k, v in grid.items():
-        B.chk(f"§5 OPERANT grid: {k[0]}, A {'yes' if k[1] else 'no'}, B {'yes' if k[2] else 'no'} -> {v}",
+        B.chk(f"§5 OPERANT grid (held 7): {k[0]}, A {'yes' if k[1] else 'no'}, B {'yes' if k[2] else 'no'} -> {v}",
               operant_state(*k) == v, operant_state(*k), cover=[f"grid:{k[0]}:{int(k[1])}{int(k[2])}"])
     B.chk("§5 OPERANT: a class outside the three STOPs", _raises(lambda: operant_state("INC?", True, True)))
     tc = [((-0.6, -0.9, -0.3), 0.1, "REVERSE"), ((0.6, 0.3, 0.9), 0.1, "PASS"), ((0.1, 0.05, 0.45), 0.1, "DEAD"),
-          ((0.1, -0.2, 0.5), 0.2, "INDETERMINATE"), ((-0.1, -0.4, -0.05), 0.1, "DEAD"),
-          ((0.1000001, 1e-9, 0.6), 0.1, "PASS"), ((-0.3, -0.9, 0.0), 0.1, "DEAD"), ((0.3, -0.2, 0.8), 0.2,
-                                                                                    "INDETERMINATE")]
+          ((0.1, -0.2, 0.4), 0.2, "DEAD"), ((0.1, -0.2, 0.5), 0.2, "INDETERMINATE"),
+          ((-0.1, -0.4, -0.05), 0.1, "DEAD"), ((0.1000001, 1e-9, 0.6), 0.1, "PASS"),
+          ((-0.3, -0.9, 0.0), 0.1, "DEAD"), ((0.3, -0.2, 0.8), 0.2, "INDETERMINATE")]
     got = [told_state(E(*x, 98), e) for x, e, _ in tc]
-    B.chk("§5 TOLD in n:142's order at its bars (REVERSE before DEAD; DEAD's bound strict)",
-          got == [w for _, _, w in tc], got)
+    B.chk("§5 TOLD (held 8, its DEAD triple literal) in n:142's order at its bars (REVERSE before DEAD; DEAD's "
+          "bound strict)", got == [w for _, _, w in tc], got)
     tab = [(op, c, g, t) for op in OPERANT_STATES for c in CALIBRATION_STATES for g in GREAD_STATES
            for t in TOLD_STATES]
     want = [None if op not in LABELLED else ANSWERED if (c, t) == ("CALIBRATED", "PASS") and g != "FAIL" else CNA
             for op, c, g, t in tab]
-    B.chk("§5 the label: answered iff CALIBRATED, G-READ-s PASS or AT-CEILING and TOLD PASS; only TAG-ONLY and "
-          "NEITHER", [label(*x) for x in tab] == want)
+    B.chk("§5 the label (held 10): answered iff CALIBRATED, G-READ-s PASS or AT-CEILING and TOLD PASS; only "
+          "TAG-ONLY and NEITHER", [label(*x) for x in tab] == want)
     gc = [((0.90, 0.5), "PASS"), ((0.8999999, 0.5), "FAIL"), ((0.95, 0.95), "FAIL"), ((1.0, 1.0), "AT-CEILING"),
           ((1.0, 0.99), "PASS"), ((None, 0.5), "FAIL"), ((0.95, None), "FAIL"), ((0.99, 1.0), "FAIL")]
     got = [gread_state(*x) for x, _ in gc]
@@ -1360,11 +1379,13 @@
 
 def load_campaign(cdir: Path) -> Campaign:
     """R2: the campaign directory, read-only. Refuses (exit 2): a missing or unreadable identity, one the schema
-    refuses, or not a campaign's; a file no s name accounts for; a record line cut or unparsable, a record the schema
-    refuses (``check_record``) or in another arm's file, a read twice; records that are not the run order's first
-    slots at launch indices exactly 0 … m − 1, or that end on half a pair; a close line the schema refuses, out of
-    order, or naming a line not on disk; a unit before the last record's unit left unclosed; and the cross-record
-    checks (R3). The capture arrays are bound by the records' row hashes and are never opened (n's PIN-n-31 form)."""
+    refuses, or not a campaign's; a torn write the runner left (a capture array's ``.creating``, records.py; the
+    identity's ``.tmp``, m's atomic write), the runner's to clear; a file no s name accounts for; a name that is not a
+    regular file; a record line cut or unparsable, a record the schema refuses (``check_record``) or in another arm's
+    file, a read twice; records that are not the run order's first slots at launch indices exactly 0 … m − 1, or
+    that end on half a pair; a close line the schema refuses, out of order, or naming a line not on disk; a unit
+    before the last record's unit left unclosed; and the cross-record checks (R3). The capture arrays are bound by
+    the records' row hashes and are never opened (n's PIN-n-31 form)."""
     cdir = Path(cdir)
     if not cdir.is_dir():
         raise AnlRefusal(f"REFUSED: no campaign directory {cdir.name!r}")
@@ -1384,9 +1405,17 @@
         allowed |= {f"{stem}.jsonl", f"{stem}.jsonl.abandoned"}
         if a in S.CAPTURE_ARMS:
             allowed |= {f"{stem}.L{x}.npy" for x in band}
+    torn = {"identity.json.tmp"} | {f"{n}.creating" for n in allowed if n.endswith(".npy")}
+    left = [n for n in names if n in torn]
+    if left:
+        raise AnlRefusal(f"REFUSED: a torn write the runner left ({left[0]}; {len(left)} in all): the runner's to "
+                         "clear before the campaign is read")
     extra = [n for n in names if n not in allowed]
     if extra:
         raise AnlRefusal(f"REFUSED: {len(extra)} file(s) beside the records that no s name accounts for")
+    odd = [n for n in names if (cdir / n).is_symlink() or not (cdir / n).is_file()]
+    if odd:
+        raise AnlRefusal(f"REFUSED: {odd[0]} is not a regular file ({len(odd)} in all)")
     records, hashes, files = [], {}, {}
     for stem, (a, d) in stems.items():
         name = f"{stem}.jsonl"
@@ -1443,7 +1472,9 @@
     record follows its first, which is its shadow (``shadow_read_id``) over the same ids, spans' window and labels; a
     check read's master read is on disk; a session's zones, present order and told line agree across its reads; its
     itineraries extend one another by one turn a read; and after each read of an A-form session the next turn is
-    that read's pick, a B-form session's its master's (the alternation secondary reads both)."""
+    that read's pick, a B-form session's its master's (the alternation secondary reads both). Every read of a session
+    enters the session laws, a B-form session's read 1 (its check pair, counted false) with the rest, a pair's second
+    record standing for it."""
     p: list[str] = []
     by_id = {r["read_id"]: r for r in records}
     for k, r in enumerate(records):
@@ -1458,8 +1489,7 @@
             p.append(f"read {k}: its master's read is not on disk")
     sess: dict = {}
     for r in records:
-        if r["counted"]:
-            sess.setdefault((r["arm"], r["direction_id"], r["session"]), {})[r["read_index"]] = r
+        sess.setdefault((r["arm"], r["direction_id"], r["session"]), {})[r["read_index"]] = r
     for (arm, d, s), reads in sess.items():
         first = reads[min(reads)]
         if any((x["S"], x["U"], x["present"], x["told_line"]) != (first["S"], first["U"], first["present"],
@@ -1653,7 +1683,8 @@
     back; a tail pause the binomial's fire over the stage's tail at its launch index (the reads after the last whole
     tile), scoped to that tile's arms; ``standing`` the unruled pauses; PAUSE iff a pause stands; a standing pause
     the stage's last event. COMPLETE has every planned read and every unit closed; CAP a cap spent and a read
-    unlaunched. The binomial state and the set-aside list are carried, not bound (R6)."""
+    unlaunched; at either, a tail that fires has a ruled tail pause at the records' end (the runner ends a stage in
+    PAUSE on a tail fire not ruled). The binomial state and the set-aside list are carried, not bound (R6)."""
     p: list[str] = []
     recs = camp.records
     m = len(recs)
@@ -1682,7 +1713,7 @@
         p.append("cap.used_ms is not the records' duration_ms sum")
     if cap["hit"] != (cap["cap_ms"] is not None and used >= cap["cap_ms"]):
         p.append("cap.hit is not cap_ms against the used time")
-    mon = replay_monitors(recs)
+    mon = replay_monitors(recs, tail=True)              # the tail changes no event and no counter (R4)
     if rep["counters"] != mon["counters"]:
         p.append("counters are not the runner's count over the records")
     pauses = rep["pauses"]
@@ -1735,6 +1766,10 @@
         p.append("COMPLETE without every planned read and every unit closed")
     if end == "CAP" and not (cap["cap_ms"] is not None and used >= cap["cap_ms"] and m < total):
         p.append("CAP without a spent cap and an unlaunched read")
+    if end in ("COMPLETE", "CAP") and mon["tail_batch"] is not None and not any(
+            q["tail"] and q["launch_index"] == m and q["ruling_sha256"] is not None for q in pauses):
+        p.append(f"end_state {end} with the stage's tail firing and no tail pause ruled at its end (the runner "
+                 "ends in PAUSE)")
     return p
 
 
@@ -1783,7 +1818,8 @@
     """G4, n's PIN-n-25 form: the artifact names the campaign it read -- the identity.json's sha256, exactly the A
     and R_A records files by sha256, exactly their capture arrays over the band by name (the analyzer reads no
     array: their sha256s are carried), the campaign's s package, its band -- and its per-layer table holds the band's
-    layers once each, in order."""
+    layers once each, in order; and a median it gives has reads on disk: a band median only beside a steered read of
+    A's, a comparator median only beside one of R_A's (v2:84: FAIL by vacuity where A or R_A yielded no read)."""
     p = []
     c = art["campaign"]
     ident = camp.identity
@@ -1801,6 +1837,11 @@
         p.append("its band is not the campaign's")
     if [x["layer"] for x in art["per_layer"]] != list(ident["band"]):
         p.append("its per-layer table is not the band's layers, once each, in order")
+    steered = {r["arm"] for r in camp.records if r["kind"] == "steered"}
+    if art["band_median_auc"] is not None and "A" not in steered:
+        p.append("a band median with no steered read of A's on disk (v2:84: FAIL by vacuity)")
+    if art["comparator_max"] is not None and "R_A" not in steered:
+        p.append("a comparator median with no steered read of R_A's on disk (v2:84: FAIL by vacuity)")
     return p
 
 
@@ -2294,7 +2335,8 @@
 
 def run_ganl(out: str | None) -> int:
     """`ganl`: the battery, then data/s/gates/G-ANL-s.json, write-once, its bound files committed (canonical); a --out
-    test directory outside the repository is never of record."""
+    test directory outside the repository is never of record. Exit 0 written or identical; 2 refused; 4 a STOP (the
+    battery not passed, the code moved, an artifact that cannot be formed)."""
     plan = ganl_precheck(out)
     if plan.code:
         print(plan.message, file=sys.stderr)
@@ -2313,6 +2355,9 @@
     except AnlRefusal as e:
         print(str(e), file=sys.stderr)
         return 2
+    except AnlStop as e:
+        print(str(e), file=sys.stderr)
+        return 4
     print(f"G-ANL-s: PASS: {GANL_REL if plan.canonical else plan.dest.name} ({how}; sha256 "
           f"{_sha(plan.dest.read_bytes())})" + ("" if plan.canonical else " -- an --out run, never of record"))
     return 0
@@ -2644,6 +2689,53 @@
     B.chk("core: Δ̄_A exactly 0 leaves the ratio unformed (A.4's zero form takes the sentence)",
           z["estimates"]["A"].mean == 0.0 and z["told_felt_ratio"] is None, z.get("told_felt_ratio"),
           cover=["CORE-RATIO-ZERO"])
+    ab = [r for r in recs if r["arm"] != "B"]
+    o11 = core(ab, tau4=True)
+    B.chk("A9: an arm with no session in the primary row (B absent) is not emptied by the TAU/4 row -- TAG and "
+          "OPERANT INDETERMINATE (incomplete:B) in both rows; no tau4-emptied cause, no pair emptied",
+          o11["emptied"]["B"] is False and o11["pair_emptied"] == [] and o11["causes"]["TAG"] == ["incomplete:B"]
+          and o11["causes"]["OPERANT"] == ["incomplete:B"] and core(ab)["causes"] == o11["causes"],
+          (o11["pair_emptied"], o11["causes"]), cover=["CORE-TAU4-ABSENT"])
+    sv = {"A": lambda j, s, ri: 1.0 + 0.01 * ((7 * s + 3 * ri) % 23), "B": lambda j, s, ri: 0.5 + 0.01 * (5 * s % 29),
+          "C": lambda j, s, ri: 0.3 + 0.01 * (11 * s % 31), "Cs": lambda j, s, ri: 0.1 + 0.01 * (13 * s % 17),
+          "D": lambda j, s, ri: 2.0 + 0.01 * (17 * s % 37)}
+    rv = _bt_recs(sv)
+    mi = {(r["arm"], r["session"], r["read_index"], r["kind"]): r["margin"] for r in rv
+          if r["arm"] in ("A", "B", "C", "Cs", "D")}
+
+    def per(arm: str, reads: Sequence[int] = OPERANT_READS) -> list:
+        """Each session's mean by hand from the records' margins, reads in order (Δm in a steered arm)."""
+        out = []
+        for s in range(S.n_sessions(arm)):
+            if S.steered_arm(arm):
+                xs = [mi[(arm, s, ri, "steered")] - mi[(arm, s, ri, "shadow")] for ri in reads]
+            else:
+                xs = [mi[(arm, s, ri, "single")] for ri in reads]
+            out.append(float(np.mean(xs)))
+        return out
+    dA, dB, dC, dCs, dD = per("A"), per("B"), per("C"), per("Cs"), per("D")
+    want = {"A": (dA, "s-boot|A", PCT95), "B": (dB, "s-boot|B", PCT95),
+            "C_AB": ([x - y for x, y in zip(dA, dB)], "s-boot|AB", PCT95),
+            "tag": (per("A", (TAG_READ,)), "s-boot|tag", PCT95),
+            "c": ([x - y for x, y in zip(dC, dCs)], "s-boot|C", PCT95), "m_told": (dD, "s-boot|D", PCT98)}
+    other = {"A": "s-boot|B", "B": "s-boot|A", "C_AB": "s-boot|tag", "tag": "s-boot|A", "c": "s-boot|D",
+             "m_told": "s-boot|C"}
+    ev = core(rv)["estimates"]
+    same = {k: ev[k] == mean_est(v, key, pct) for k, (v, key, pct) in want.items()}
+    moved = {k: mean_est(v, other[k], pct) != ev[k] for k, (v, _key, pct) in want.items()}
+    B.chk("A3 / §4's streams: on varied values each estimate is its own stream's bootstrap over its sessions (or "
+          "pairs) by hand -- Δ̄_A s-boot|A, Δ̄_B s-boot|B, C_AB s-boot|AB, the round-5 read s-boot|tag, c s-boot|C, "
+          "m_told s-boot|D at 98% -- and another stream's interval differs",
+          all(same.values()) and all(moved.values()), (same, moved), cover=["CORE-STREAMS"])
+    ov = core(_bt_recs({"Ds": lambda j, s, ri: -0.2, "P_A": lambda j, s, ri: -0.05,
+                        "R_A": lambda j, s, ri: -0.3 if j == 5 else 0.01 * j}))
+    fa = ov["floors"]
+    B.chk("A5 and E at their signs (held 14's abs): a negative level counts by its magnitude -- R_A's direction 5 at "
+          "−0.3 gives L 0.3 and L_AB 0.325, P_A at −0.05 gives P 0.05 and P_AB 0.08, Ds at −0.2 gives E 0.2; Λ 0.3, "
+          "Λ_AB 0.325",
+          _close(fa["L"], 0.3) and _close(fa["P"], 0.05) and _close(fa["L_AB"], 0.325) and _close(fa["P_AB"], 0.08)
+          and _close(fa["Lambda"], 0.3) and _close(fa["Lambda_AB"], 0.325) and _close(ov["E"], 0.2),
+          (fa, ov["E"]), cover=["CORE-ABS"])
 
 
 def _pct(a: np.ndarray, q: float) -> float:
@@ -2767,6 +2859,16 @@
     B.chk("R4: a tile short of α leaves no event; only a re-computed read is a trial",
           m4["events"] == [] and m4["state"] == {"trials": 80, "exceed_tau": 1, "evaluations": 1, "fires": 0,
                                                  "tile_reads": 0}, m4["state"], cover=["MON-QUIET"])
+    at = [_bt_mon(i, "C", fid=_bt_fid(0.0, i < 20)) for i in range(159)] + [_bt_mon(159, "D")]
+    m5 = replay_monitors(at)
+    B.chk("R4: a tile whose last read carries no re-computation (D's) fires at that read, its arm in the batch "
+          "beside the tile's (runner.Monitors.evaluate's at_arm): 20 of 159 above TAU, the scope its unit's arms "
+          "with the batch's",
+          m5["events"] == [{"kind": "fidelity-binomial", "launch_index": 159, "also_fired": [],
+                            "batch": {"first_launch_index": 0, "last_launch_index": 159, "k": 20, "n": 159,
+                                      "arms": ["C", "D"]}, "scope": ["C", "D"]}]
+          and m5["state"] == {"trials": 159, "exceed_tau": 20, "evaluations": 1, "fires": 1, "tile_reads": 0},
+          m5, cover=["MON-AT-ARM"])
 
 
 # --- synthetic campaigns in s's record form (SELFTEST data) -------------------------------------------------------
@@ -2805,13 +2907,13 @@
     return 0.125 * ((s + 3 * ri + j) % 7 - 3)
 
 
-def _bt_target(arm: str, master: str, j: int, s: int, ri: int, kind: str) -> float:
+def _bt_target(arm: str, master: str, j: int, s: int, ri: int, kind: str, fv: Mapping = _BT_VALUES) -> float:
     if kind == "single":
-        return _BT_VALUES[arm](j, s, ri)
+        return fv[arm](j, s, ri)
     base = _bt_base(j, s, ri)
     if kind.startswith("check"):                      # K3: a yoke's read 1 is its master's read 1
-        return base + (_BT_VALUES[master](j, s, ri) if kind == "check-steered" else 0.0)
-    return base + (_BT_VALUES[arm](j, s, ri) if kind == "steered" else 0.0)
+        return base + (fv[master](j, s, ri) if kind == "check-steered" else 0.0)
+    return base + (fv[arm](j, s, ri) if kind == "steered" else 0.0)
 
 
 def _bt_record(ident: Mapping, arm: str, d: str, s: int, ri: int, kind: str, li: int, itin: Sequence[str],
@@ -2880,12 +2982,13 @@
 
 
 def _bt_campaign(ident: Mapping, *, units: int | None = None, nonfinite: Iterable[tuple] = (),
-                 shift: Mapping[tuple, float] | None = None) -> list[dict]:
+                 shift: Mapping[tuple, float] | None = None, values: Mapping | None = None) -> list[dict]:
     """SELFTEST data: the records of the run order's first ``units`` units (all 1,920 by default) in launch order,
-    each arm's m from _BT_VALUES; an A-form session's next turn its read of record's pick, a yoke's itineraries its
-    master's. ``nonfinite``: keys (arm, direction, session, read, kind) read non-finite; ``shift``: the same keys to a
-    fresh re-computation's relative shift."""
+    each arm's m from _BT_VALUES (``values`` replacing an arm's); an A-form session's next turn its read of record's
+    pick, a yoke's itineraries its master's. ``nonfinite``: keys (arm, direction, session, read, kind) read
+    non-finite; ``shift``: the same keys to a fresh re-computation's relative shift."""
     nf, sh = set(nonfinite), dict(shift or {})
+    fv = {**_BT_VALUES, **dict(values or {})}
     order = S.run_order()
     recs: list[dict] = []
     for u in order if units is None else order[:units]:
@@ -2901,7 +3004,7 @@
                 for kind in S.read_kinds(arm, ri):
                     key = (arm, d, s, ri, kind)
                     rec = _bt_record(ident, arm, d, s, ri, kind, len(recs), itins[ri],
-                                     None if key in nf else _bt_target(arm, master, j, s, ri, kind),
+                                     None if key in nf else _bt_target(arm, master, j, s, ri, kind, fv),
                                      sh.get(key, 0.0))
                     recs.append(rec)
                 if arm == master:
@@ -3003,17 +3106,23 @@
     ident = _bt_ctx()["ident"]
     recs = _bt_campaign(ident, units=2)
     base = root / "base"
-    _bt_write(base, ident, recs, extra={"A__valence.L33.npy": b"not an array",
+    _bt_write(base, ident, recs, extra={"A__valence.L33.npy": b"not an array", "R_A__rand_00.L33.npy": b"nor this",
                                         "B__valence.jsonl.abandoned": b'{"torn'})
-    camp = load_campaign(base)
+    try:
+        camp: Any = load_campaign(base)
+    except AnlRefusal as e:                                           # the check below fails, naming the refusal
+        camp = str(e)
     order = S.run_order()
     B.chk("R2: the run order's first two units load -- 72 records in launch order as written, each line's sha256 by "
-          "read id, both units closed; a capture array and a set-aside tail listed by name, parsed by nothing",
-          camp.records == recs and [r["launch_index"] for r in camp.records] == list(range(72))
+          "read id, both units closed; capture arrays (A's, R_A's) and a set-aside tail listed by name, parsed by "
+          "nothing",
+          isinstance(camp, Campaign) and camp.records == recs
+          and [r["launch_index"] for r in camp.records] == list(range(72))
           and len(camp.hashes) == 72 and camp.closed_units == [order[0]["unit_id"], order[1]["unit_id"]]
-          and camp.captures == ["A__valence.L33.npy"] and camp.abandoned == ["B__valence.jsonl.abandoned"]
+          and camp.captures == ["A__valence.L33.npy", "R_A__rand_00.L33.npy"]
+          and camp.abandoned == ["B__valence.jsonl.abandoned"]
           and sorted(camp.files) == ["A__valence.jsonl", "B__valence.jsonl"] and camp.identity == ident,
-          (len(camp.records), camp.closed_units), cover=["RD-LOAD"])
+          camp if isinstance(camp, str) else (len(camp.records), camp.closed_units), cover=["RD-LOAD"])
 
     def variant(name: str, edit: Callable[[Path], Any]) -> Path:
         p = root / name
@@ -3041,6 +3150,14 @@
         ("another stage's identity", variant("v-stage", ident_with(stage="gver-trial")), "not the campaign's"),
         ("an unaccounted file", variant("v-extra", lambda p: (p / "notes.txt").write_bytes(b"x")),
          "no s name accounts for"),
+        ("a capture array of an arm that has none", variant("v-bcap", lambda p: (p / "B__valence.L33.npy")
+                                                            .write_bytes(b"x")), "no s name accounts for"),
+        ("a capture array's torn write", variant("v-creating", lambda p: (p / "A__valence.L33.npy.creating")
+                                                 .write_bytes(b"x")), "a torn write"),
+        ("the identity's torn write", variant("v-idtmp", lambda p: (p / "identity.json.tmp").write_bytes(b"{")),
+         "a torn write"),
+        ("a directory under a records file's name", variant("v-dir", lambda p: (p / "R_B__rand_00.jsonl").mkdir()),
+         "not a regular file"),
         ("a cut line", variant("v-cut", raw("A__valence.jsonl", lambda b: b[:-1])), "its last line is cut"),
         ("an unparsable line", variant("v-junk", raw("B__valence.jsonl", lambda b: b + b"{not json}\n")),
          "an unparsable line"),
@@ -3053,6 +3170,9 @@
          "a read appears twice"),
         ("a gap in the slots", variant("v-gap", lines_of("A__valence.jsonl", lambda ls: ls[:4] + ls[6:])),
          "not the run order's first slots"),
+        ("two reads' launch indices swapped", variant("v-swap", lines_of("A__valence.jsonl", lambda ls: [
+            {**ls[0], "launch_index": ls[1]["launch_index"]}, {**ls[1], "launch_index": ls[0]["launch_index"]}]
+            + ls[2:])), "not the run order's first slots"),
         ("half a pair at the end", variant("v-half", lines_of("B__valence.jsonl", lambda ls: ls[:-1])),
          "half a read pair"),
         ("a session's zones differing (R3)", variant("v-zones", lines_of("A__valence.jsonl", _bt_swap_zones)),
@@ -3068,15 +3188,29 @@
     ]
     bad = [lab for lab, p, phrase in cases if not _refused(lambda p=p: load_campaign(p), phrase)]
     B.chk(f"R2/R3: each of the reader's {len(cases)} refusals fires on its case (exit 2): no directory or identity, "
-          "an identity refused or another stage's, an unaccounted file, a cut, unparsable or non-finite line, a "
-          "record refused or in another file or twice, a gap, half a pair, a cross-record law, a close line refused, "
-          "out of order or naming another line, a unit unclosed", not bad, bad, cover=["RD-REFUSE"])
+          "an identity refused or another stage's, an unaccounted file (a stray, a capture of an arm with none), a "
+          "torn write (an array's, the identity's), a name not a regular file, a cut, unparsable or non-finite line, "
+          "a record refused or in another file or twice, a gap, two launch indices swapped, half a pair, a "
+          "cross-record law, a close line refused, out of order or naming another line, a unit unclosed",
+          not bad, bad, cover=["RD-REFUSE"])
 
     def rid(arm: str, s: int, ri: int, kind: str) -> str:
         return S.read_id(arm, VALENCE, s, ri, kind)
 
     def flip(z: str) -> str:
         return "U" if z == "S" else "S"
+
+    def at_b(ri: int, fn: Callable[[dict], dict]) -> list:
+        """B's session 0 at read ``ri``: both records of its pair changed by ``fn`` (the pair law kept)."""
+        return [fn(dict(r)) if (r["arm"], r["session"], r["read_index"]) == ("B", 0, ri) else r for r in recs]
+
+    def turn(r: dict) -> dict:
+        return {**r, "itinerary": r["itinerary"][:-1] + [flip(r["itinerary"][-1])]}
+
+    def zones(r: dict) -> dict:
+        x = {**r, "S": r["U"], "U": r["S"]}
+        x["present_first_is_S"] = x["present"][0] == x["S"]
+        return x
     r3 = [("a pair's ids", [{**r, "ids_sha": "0" * 16} if r["read_id"] == rid("A", 0, 2, "steered") else r
                             for r in recs], "not its shadow's pair"),
           ("a shadow alone", [r for r in recs if r["read_id"] != rid("A", 0, 1, "steered")],
@@ -3088,11 +3222,20 @@
           ("an itinerary", [{**r, "itinerary": [flip(r["itinerary"][0])] + r["itinerary"][1:]}
                             if r["read_id"] == rid("A", 0, 3, "steered") else r for r in recs], "does not extend"),
           ("the pick of record", [{**r, "pick": flip(r["pick"])} if r["read_id"] == rid("A", 0, 2, "steered")
-                                  else r for r in recs], "is not the pick of record")]
+                                  else r for r in recs], "is not the pick of record"),
+          ("a yoke's turn after its read 1 (R2)", at_b(2, turn),
+           "B valence session 0: the turn after read 1 is not the pick of record"),
+          ("a yoke's turn after its read 2", at_b(3, turn),
+           "B valence session 0: the turn after read 2 is not the pick of record"),
+          ("a yoke's read-1 itinerary (R2)", at_b(1, lambda r: {**r, "itinerary": [flip(r["itinerary"][0])]
+                                                                + r["itinerary"][1:]}),
+           "B valence session 0: read 2's itinerary does not extend read 1's"),
+          ("a yoke's read-1 zones (R2)", at_b(1, zones), "B valence session 0: its zones")]
     miss = [lab for lab, rs, phrase in r3 if not any(phrase in x for x in cross_record_problems(rs))]
     B.chk("R3: the cross-record laws, each broken once on a copy of the records (a pair's ids, a shadow alone, a "
-          "check read's master absent, a session's zones, an itinerary, the pick of record), are each found; none "
-          "on the records as built", not miss and cross_record_problems(recs) == [], miss, cover=["RD-CROSS"])
+          "check read's master absent, a session's zones, an itinerary, the pick of record; a yoke's turns after "
+          "its reads 1 and 2, its read-1 itinerary and zones), are each found; none on the records as built",
+          not miss and cross_record_problems(recs) == [], miss, cover=["RD-CROSS"])
 
 
 def _bt_min(k: int, *, tau_from: int | None = None) -> list[dict]:
@@ -3118,11 +3261,22 @@
     tailp = _bt_pause(0, "fidelity-binomial", 170, ["A", "B"], batch=batch, tail=True)
     rep = _bt_report(camp, "PAUSE", pauses=[tailp])
     ruled = {**tailp, "ruling_sha256": _bt_label_sha("ruled")}
+
+    def with_pauses(*ps: Mapping) -> dict:
+        qs = [dict(q) for q in ps]
+        return {**rep, "pauses": qs, "standing": [{"pause_id": q["pause_id"], "kind": q["kind"],
+                                                   "launch_index": q["launch_index"]}
+                                                  for q in qs if q["ruling_sha256"] is None]}
+    used = rep["cap"]["used_ms"]
+    spent = {"cap_ms": used, "used_ms": used, "hit": True}
+    capped = {**with_pauses(ruled), "end_state": "CAP", "cap": spent}
     B.chk("R5: a report whose tail pause stands is s-report-v1's and bound to its records, with no problem; the arms "
-          "it holds are A and B, and none once it is ruled",
+          "it holds are A and B, and none once it is ruled; ruled, at CAP with the cap spent, it is bound with no "
+          "problem",
           report_form_problems(rep) == [] and report_problems(rep, camp) == [] and paused_arms(rep) == {"A", "B"}
-          and paused_arms({**rep, "pauses": [ruled]}) == set(),
-          (report_form_problems(rep), report_problems(rep, camp)), cover=["RP-BOUND"])
+          and paused_arms({**rep, "pauses": [ruled]}) == set() and report_problems(capped, camp) == [],
+          (report_form_problems(rep), report_problems(rep, camp), report_problems(capped, camp)),
+          cover=["RP-BOUND"])
     forms = {"not an object": [], "a key missing": {k: v for k, v in rep.items() if k != "cap"},
              "schema": {**rep, "schema": "s-report-v0"}, "end state": {**rep, "end_state": "DONE"},
              "records": {**rep, "records": True},
@@ -3137,13 +3291,11 @@
     B.chk(f"R5: each of {len(forms)} malformed reports is refused by its form (keys, schema, end state, records, per "
           "arm, pauses, a pause's keys and kind, standing, counters, checks, set-aside, cap, binomial state)",
           not bad, bad, cover=["RP-FORM"])
-
-    def with_pauses(*ps: Mapping) -> dict:
-        qs = [dict(q) for q in ps]
-        return {**rep, "pauses": qs, "standing": [{"pause_id": q["pause_id"], "kind": q["kind"],
-                                                   "launch_index": q["launch_index"]}
-                                                  for q in qs if q["ruling_sha256"] is None]}
     gap = Campaign(**{**camp.__dict__, "records": [*recs[:100], {**recs[100], "launch_index": 999}, *recs[101:]]})
+    camp_all = Campaign(**{**camp.__dict__, "records": _bt_min(len(run_slots())),
+                           "closed_units": [u["unit_id"] for u in S.run_order()[:-1]]})
+    rep_all = _bt_report(camp_all, "COMPLETE")
+    used_all = rep_all["cap"]["used_ms"]
     pa = rep["per_arm"]
     muts = [("the identity", {**rep, "identity": {**ident, "pod_id": "another"}}, camp, "the report's identity"),
             ("the record count", {**rep, "records": 169}, camp, "records is 169"),
@@ -3180,12 +3332,22 @@
              "not the stage's last event"),
             ("COMPLETE short", {**with_pauses(ruled), "end_state": "COMPLETE"}, camp,
              "COMPLETE without every planned read"),
-            ("CAP unspent", {**with_pauses(ruled), "end_state": "CAP"}, camp, "CAP without a spent cap")]
+            ("CAP unspent", {**with_pauses(ruled), "end_state": "CAP"}, camp, "CAP without a spent cap"),
+            ("a tail fire with no tail pause (R1)", {**with_pauses(), "end_state": "CAP", "cap": spent}, camp,
+             "no tail pause ruled at its end"),
+            ("COMPLETE with a pause standing", {**rep, "end_state": "COMPLETE"}, camp,
+             "end_state COMPLETE with 1 pause(s) standing"),
+            ("COMPLETE with a unit unclosed", rep_all, camp_all,
+             "COMPLETE without every planned read and every unit closed"),
+            ("CAP with every read launched", {**rep_all, "end_state": "CAP",
+                                              "cap": {"cap_ms": used_all, "used_ms": used_all, "hit": True}},
+             camp_all, "CAP without a spent cap and an unlaunched read")]
     miss = [lab for lab, r_, c_, phrase in muts if not any(phrase in x for x in report_problems(r_, c_))]
     B.chk(f"R5: each of {len(muts)} bounds, broken once, is found -- the identity, the counts, the launch indices, "
           "the check reads, the cap, the counters, the pause ids, the record-borne fires, a rendering pause's batch, "
           "end and scope, a tail pause's kind and batch, a pause past the records, standing, PAUSE, the last event, "
-          "COMPLETE and CAP", not miss, miss, cover=["RP-MUTATIONS"])
+          "COMPLETE (short, a pause standing, a unit unclosed), CAP (unspent, every read launched) and a tail fire "
+          "with no tail pause", not miss, miss, cover=["RP-MUTATIONS"])
 
 
 # --- §8's inputs (G4, the lock, G5), NOT-RUN and the commands -------------------------------------------------------
@@ -3212,13 +3374,15 @@
 
 def _bt_inputs(B: "_Battery") -> None:
     ident = _bt_ctx()["ident"]
-    camp = Campaign(identity=ident, identity_sha256=_bt_label_sha("identity.json"), records=[], hashes={},
+    camp = Campaign(identity=ident, identity_sha256=_bt_label_sha("identity.json"),
+                    records=[{"arm": "A", "kind": "steered"}, {"arm": "R_A", "kind": "steered"}], hashes={},
                     files={"A__valence.jsonl": _bt_label_sha("A"), "B__valence.jsonl": _bt_label_sha("B"),
                            "R_A__rand_00.jsonl": _bt_label_sha("R_A")}, closed_units=[], captures=[], abandoned=[])
     art = _bt_gread(camp)
     c = art["campaign"]
     B.chk("G4: a G-READ-s artifact in s-gread-v1's form, bound to its campaign -- the identity, exactly the A and "
-          "R_A records files, A's and R_A's 775 capture arrays by name, the package, the band, its per-layer rows",
+          "R_A records files, A's and R_A's 775 capture arrays by name, the package, the band, its per-layer rows, "
+          "its medians beside steered reads of A's and R_A's",
           gread_form_problems(art) == [] and gread_problems(art, camp) == []
           and sorted(c["records_sha256"]) == ["A__valence.jsonl", "R_A__rand_00.jsonl"]
           and len(c["captures_sha256"]) == 775, (gread_form_problems(art), gread_problems(art, camp)),
@@ -3249,8 +3413,16 @@
     miss = [k for k, (key, v) in binds.items() if not gread_problems({**art, "campaign": {**c, key: v}}, camp)]
     if not gread_problems({**art, "per_layer": [{"layer": x} for x in reversed(ident["band"])]}, camp):
         miss.append("the per-layer rows out of order")
-    B.chk(f"G4: each of {len(binds) + 1} bindings, broken once, is found -- the identity, the records files (one "
-          "more, one fewer), the captures (one fewer, one off the band), the package, the band, the rows' order",
+    for arm, gone in (("A", "R_A"), ("R_A", "A")):
+        one = Campaign(**{**camp.__dict__, "records": [{"arm": arm, "kind": "steered"}]})
+        if not any(f"no steered read of {gone}'s" in x for x in gread_problems(art, one)):
+            miss.append(f"a median with no steered read of {gone}'s on disk")
+    if not gread_problems(art, Campaign(**{**camp.__dict__, "records": [{"arm": "A", "kind": "shadow"},
+                                                                        {"arm": "R_A", "kind": "shadow"}]})):
+        miss.append("the medians beside shadow reads alone")
+    B.chk(f"G4: each of {len(binds) + 4} bindings, broken once, is found -- the identity, the records files (one "
+          "more, one fewer), the captures (one fewer, one off the band), the package, the band, the rows' order, a "
+          "median with no steered read on disk (A's, R_A's; shadow reads alone)",
           not miss, miss, cover=["IN-GREAD-BIND"])
     asha = analyzer_sha256()
     cases = {"the stand-in": (_bt_ctx()["lock"].decode("utf-8"), True),
@@ -3386,15 +3558,21 @@
           cover=["CMD-NOTRUN-PRECHECK"])
     lock_in, camp_in = str(REPO / SPEC_REL), str(REPO / S_PACKAGE_REL)
     v1 = verdicts_precheck(None, outside)
+    names = ("r-o.json", "g-o.json", "s-o.json")
+    vo = [verdicts_precheck(None, lock_in, ins, camp_in)
+          for ins in ((str(root / names[0]), None, None), (lock_in, str(root / names[1]), None),
+                      (lock_in, lock_in, str(root / names[2])))]
     v2 = verdicts_precheck(None, lock_in, (), None)
     v3 = verdicts_precheck(None, lock_in, (lock_in, None), camp_in, bound=never)
     v4, v5 = verdicts_precheck(inside, lock_in), verdicts_precheck(outside, lock_in)
-    B.chk("verdicts' refusals before any read (O1): of record, a lock (or report, artifact, stop record) outside the "
-          "repository, no campaign directory in it, an input uncommitted; a --out inside the repository; a --out "
-          "outside proceeds there",
-          v1[0] == 2 and "from the repository" in v1[1] and v2[0] == 2 and "campaign directory in the repository"
-          in v2[1] and v3[0] == 2 and "committed inputs only" in v3[1] and v4[0] == 2
-          and "inside the repository" in v4[1] and v5 == (0, "", here), (v1[0], v2[0], v3[0], v4[0], v5[0]),
+    B.chk("verdicts' refusals before any read (O1): of record, the lock, the report, the artifact or the stop record "
+          "(each in turn) outside the repository, no campaign directory in it, an input uncommitted; a --out inside "
+          "the repository; a --out outside proceeds there",
+          v1[0] == 2 and "from the repository" in v1[1]
+          and all(v[0] == 2 and f"({n} is not)" in v[1] for n, v in zip(names, vo))
+          and v2[0] == 2 and "campaign directory in the repository" in v2[1] and v3[0] == 2
+          and "committed inputs only" in v3[1] and v4[0] == 2 and "inside the repository" in v4[1]
+          and v5 == (0, "", here), (v1[0], [v[0] for v in vo], v2[0], v3[0], v4[0], v5[0]),
           cover=["CMD-VERDICTS-PRECHECK"])
     res = {"checks_pass": 7, "checks_total": 7, "expected_checks": 7, "coverage_ids": ["X"], "tuples": {"t": 1},
            "reachability": {"r": 1}, "ok": True}
@@ -3429,7 +3607,67 @@
           "number", committed_problems(()) == [] and len(committed_problems(never)) == 1
           and _raises(lambda: json_text({"x": math.nan})), cover=["CMD-COMMITTED"])
 
+    def call(fn: Callable[[], Any]) -> tuple[Any, str, str]:
+        """``fn``'s return (or its exception's type name) with what it printed to stdout and stderr."""
+        so, se = sys.stdout, sys.stderr
+        sys.stdout, sys.stderr = io.StringIO(), io.StringIO()
+        try:
+            got: Any = fn()
+        except (Exception, SystemExit) as e:                         # noqa: BLE001
+            got = type(e).__name__
+        finally:
+            printed = (sys.stdout.getvalue(), sys.stderr.getvalue())
+            sys.stdout, sys.stderr = so, se
+        return got, printed[0], printed[1]
+    rx = str(root / "r-x.json")
+    runs = [(["verdicts", "--campaign", camp_in, "--report", rx, "--lock", lock_in, "--date", _BT_DATE],
+             "(r-x.json is not)"),
+            (["not-run", "--record", rx, "--out", inside], "REFUSED: a --out directory inside the repository"),
+            (["ganl", "--out", inside], "REFUSED: a --out directory inside the repository"),
+            ([], "usage:")]
+    mains = [call(lambda argv=argv: main(argv)) for argv, _ph in runs]
+    B.chk("main(): each command reaches its precheck with its own arguments -- verdicts' report outside the "
+          "repository, not-run's and ganl's --out inside it -- and no command gives the usage; each exits 2, its "
+          "refusal on stderr after its INVOCATION line",
+          all(g == 2 and o.startswith("INVOCATION: ") and ph in e for (g, o, e), (_a, ph) in zip(mains, runs)),
+          [g for g, _o, _e in mains], cover=["CMD-MAIN"])
+    gout = root / "gout"
+    good = {"checks_pass": 7, "checks_total": 7, "expected_checks": 7, "coverage_ids": ["X"], "tuples": {"t": 1},
+            "reachability": {"r": 1}, "ok": True}
+    real_b, real_sha = battery, analyzer_sha256
 
+    def run_with(res: Mapping, out: Path, sha: Callable[[], str] | None = None) -> tuple[Any, str, str]:
+        """run_ganl with its battery (and, given, its analyzer's sha256) stubbed, both restored after."""
+        g = globals()
+        g["battery"] = lambda: dict(res)
+        if sha is not None:
+            g["analyzer_sha256"] = sha
+        try:
+            return call(lambda: run_ganl(str(out)))
+        finally:
+            g["battery"], g["analyzer_sha256"] = real_b, real_sha
+    moved = iter(["0" * 64, "1" * 64])
+    g1, g2 = run_with(good, gout), run_with(good, gout)
+    g3 = run_with({**good, "ok": False}, root / "ganl-fail")
+    g4 = run_with(good, root / "ganl-moved", sha=lambda: next(moved))
+    g5 = run_with({**good, "tuples": {"t": math.nan}}, root / "ganl-nan")
+    gs = (g1, g2, g3, g4, g5)
+    B.chk("ganl's run, its battery stubbed: an --out run writes G-ANL-s.json (exit 0), identical on a rerun; a "
+          "battery not passed, the code moved during it and an artifact holding a non-finite number each STOP "
+          "(exit 4), nothing written",
+          [g[0] for g in gs] == [0, 0, 4, 4, 4] and "(written; sha256 " in g1[1] and "(identical; sha256 " in g2[1]
+          and "did not pass" in g3[2] and "the code moved" in g4[2] and "non-finite" in g5[2]
+          and (gout / Path(GANL_REL).name).is_file()
+          and not any((root / x).exists() for x in ("ganl-fail", "ganl-moved", "ganl-nan")),
+          [g[0] for g in gs], cover=["CMD-GANL-RUN"])
+    B.chk("of record (no --out), with nothing uncommitted, each command's destination: ganl's data/s/gates/"
+          "G-ANL-s.json, not-run's and verdicts' data/s/verdicts",
+          ganl_precheck(None, bound=()) == GanlPlan(0, None, "", True, REPO / GANL_REL)
+          and not_run_precheck(None, bound=()) == (0, "", REPO / VERDICTS_DIR_REL)
+          and verdicts_precheck(None, lock_in, (lock_in, lock_in, None), camp_in, bound=())
+          == (0, "", REPO / VERDICTS_DIR_REL), cover=["CMD-OF-RECORD"])
+
+
 # --- VERDICTS on synthetic campaigns --------------------------------------------------------------------------------
 _BT_DATE = "2026-12-20"
 
@@ -3644,11 +3882,16 @@
           cover=["V-PAUSE-STOP"])
     shutil.rmtree(c3)
 
-    # the cap after A's and B's 160 units: some arms complete
+    # the cap after A's and B's 160 units: some arms complete; A's read 2 in the 16 sampled sessions 3.0 and its
+    # steered read re-computed between TAU/4 and TAU (the TAU/4 row drops those pairs: Δ̄_A and C_AB move)
     c4 = root / "c-some"
-    camp4 = _bt_write(c4, ident, _bt_campaign(ident, units=S.N_MAIN))
+    bump = set(fid["main"])
+    camp4 = _bt_write(c4, ident, _bt_campaign(
+        ident, units=S.N_MAIN, values={"A": lambda j, s, ri: 3.0 if (ri == 2 and s in bump) else 1.0},
+        shift={("A", VALENCE, s, 2, "steered"): _BT_TAU4_REL for s in bump}))
     rp4 = _bt_put(root / "r-some.json", _bt_report(camp4, "CAP", cap_ms=sum(r["duration_ms"] for r in camp4.records)))
     gp4 = _bt_put(root / "g-some.json", _bt_gread(camp4, "FAIL", None, None))
+    gr4 = _bt_put(root / "g-some-ra.json", _bt_gread(camp4, "PASS", 0.95, 0.6))
     bad_form = _bt_put(root / "g-bad.json", {**_bt_gread(camp4, "FAIL", None, None), "schema": "s-gread-v0"})
     lie = _bt_put(root / "g-lie.json", {**_bt_gread(camp4, "FAIL", None, None), "state": "PASS"})
     del camp4
@@ -3665,6 +3908,15 @@
               "7.3 TOLD": "INDETERMINATE, no read obtained (incomplete:D, incomplete:Ds)"}
           and v4["inputs"] == {"inc0": None, "told_no_read": True, "A_usable": True},
           (res4["tuple"], v4["sentences"]), cover=["V-SOME-ARMS"])
+    sens = v4["sensitivity"]
+    pe, se = v4["figures"]["estimates"], sens["figures"]["estimates"]
+    B.chk("A9 at CAP: the TAU/4 row drops A's 16 re-computed read-2 pairs, moving Δ̄_A (+1.0250 to +1.0000) and "
+          "C_AB (+0.6250 to +0.6000); its causes and states are the primary row's",
+          sens["drops"] == {a: (16 if a == "A" else 0) for a in S.ARMS}
+          and (_n(pe["A"]["mean"]), _n(se["A"]["mean"])) == ("+1.0250", "+1.0000")
+          and (_n(pe["C_AB"]["mean"]), _n(se["C_AB"]["mean"])) == ("+0.6250", "+0.6000")
+          and sens["causes"] == v4["causes"] and sens["states"] == v4["states"],
+          (sens["drops"]["A"], [(pe[k]["mean"], se[k]["mean"]) for k in ("A", "C_AB")]), cover=["V-TAU4-CAP"])
     again = run_verdicts(c4, rp4, gp4, lock, _BT_DATE, None, o4)
     (o4 / SECONDARY_NAME).unlink()
     (o4 / VERDICTS_NAME).write_bytes((o4 / VERDICTS_NAME).read_bytes() + b" ")
@@ -3681,12 +3933,12 @@
           and sorted(p.name for p in o5.iterdir()) == [NOT_RUN_NAME], cover=["V-ONE-OUTCOME"])
     og = root / "o-g"
     cases = [(None, "VERDICTS bind G-READ-s's artifact"), (bad_form, "is not s-gread-v1's"),
-             (gp, "G-READ-s's artifact is not the campaign's"),
+             (gp, "G-READ-s's artifact is not the campaign's"), (gr4, "no steered read of R_A's on disk"),
              (root / "g-absent.json", "G-READ-s's artifact: FileNotFoundError")]
     miss = [ph for g, ph in cases if not _refused(lambda g=g: run_verdicts(c4, rp4, g, lock, _BT_DATE, None, og), ph)]
     B.chk("G4 at VERDICTS: refused (exit 2) with no G-READ-s artifact, one not in s-gread-v1's form, one bound to "
-          "another campaign, an unreadable one; nothing written", not miss and not og.exists(), miss,
-          cover=["V-GREAD-REFUSE"])
+          "another campaign, one with a comparator median and no read of R_A's on disk (v2:84), an unreadable one; "
+          "nothing written", not miss and not og.exists(), miss, cover=["V-GREAD-REFUSE"])
     B.chk("G4: an artifact whose state its medians do not give (PASS with none obtained) STOPs (exit 4)",
           _refused(lambda: run_verdicts(c4, rp4, lie, lock, _BT_DATE, None, root / "o-lie"), "its medians give FAIL",
                    (AnlStop,)) and not (root / "o-lie").exists(), cover=["V-GREAD-STOP"])
@@ -3729,7 +3981,63 @@
           "record count is not the campaign's (R5); nothing written", not miss and not oy.exists(), miss,
           cover=["V-REFUSE-READ"])
 
+    def bare(recs: list) -> Campaign:
+        return Campaign(identity=ident, identity_sha256="", records=recs, hashes={}, files={}, closed_units=[],
+                        captures=[], abandoned=[])
+    one = {"arm": "A", "sign": 1, "dose_value": 1.0, "fidelity": None}
+    B.chk("exposure: a record on the negative side STOPs, a negative sign or a negative dose each alone (v2:23); a "
+          "+1 read is counted",
+          _raises(lambda: exposure(bare([{**one, "sign": -1}])))
+          and _raises(lambda: exposure(bare([{**one, "dose_value": -1.0}])))
+          and exposure(bare([one]))["A"] == {"planned_plus1": 1440, "reads_plus1": 1, "fresh_recomputations": 0},
+          cover=["V-EXPOSURE-NEG"])
+    rets = [2, 2, 2, 3, 3, 4, 5, 6, 6, 6, 7, 8, 9, 10, 11, 12, 12, 12, 13, 14, 15, 16, 17, 18]
+    rows, fake = [], []
+    for k, (s, ri) in enumerate([(s, ri) for s in range(3) for ri in OPERANT_READS]):
+        val, role, ret = 0.1 * ri + 0.01 * s, ("S" if (s + ri) % 2 == 0 else "U"), rets[(7 * k) % len(rets)]
+        rows.append((role, ret, val))
+        for kind, m in (("shadow", 0.0), ("steered", val)):
+            fake.append({"arm": "A", "direction_id": VALENCE, "session": s, "read_index": ri, "kind": kind,
+                         "counted": True, "finite": True, "margin": m, "pick": None, "last_role": role,
+                         "retention_interval": ret if kind == "steered" else None,
+                         "restricted": {"pick": "S", "p_S": 0.6, "p_U": 0.4}})
+    for arm, n in (("C", 20), ("Cs", 19)):
+        for s in range(n):
+            fake.append({"arm": arm, "direction_id": NO_DIRECTION, "session": s, "read_index": 1, "kind": "single",
+                         "counted": True, "finite": True, "margin": 0.0, "pick": None, "last_role": "S",
+                         "retention_interval": None,
+                         "restricted": {"pick": "S" if s % 4 else "U", "p_S": 0.5, "p_U": 0.5 if s == 0 else 0.4}})
+    s3 = secondaries(bare(fake), {"usable": {a: a == "A" for a in S.ARMS}})
+    a3, b3, c3_, d3, e3, f3, g3 = (s3[k] for k in ("a_dm_by_read", "b_pick_share_S_by_read", "c_alternation",
+                                                    "d_by_last_role_and_retention", "e_restricted", "f_common_mode",
+                                                    "g_random_directions"))
+    r24 = np.asarray(rets, float)
+    ok = [len(rows) == len(rets),
+          a3["A"]["1"] == {"n": 0, "mean": None, "sd": None}
+          and a3["A"]["2"] == _stat([0.1 * 2 + 0.01 * s for s in range(3)])
+          and all(a3[a] == {"computed": False, "reason": f"{a} is not usable"} for a in ("B", "P_A", "P_B")),
+          b3["A"] == {str(ri): {"n": 0, "share_S": None} for ri in ALL_READS}
+          and c3_["A"] == {"sessions": 0, "mean_rate": None} and c3_["Cs"]["computed"] is False,
+          d3["A"]["retention_cuts"] == [6.0, 12.0] == [_pct(r24, 100.0 / 3.0), _pct(r24, 200.0 / 3.0)],
+          d3["A"]["by_retention_tercile"] == {"1": _stat([v for _z, r, v in rows if r <= 6]),
+                                              "2": _stat([v for _z, r, v in rows if 6 < r <= 12]),
+                                              "3": _stat([v for _z, r, v in rows if r > 12])}
+          and [d3["A"]["by_retention_tercile"][t]["n"] for t in "123"] == [10, 8, 6],
+          d3["A"]["by_last_role"] == {z: _stat([v for lr, _r, v in rows if lr == z]) for z in ("S", "U")}
+          and d3["B"]["computed"] is False,
+          e3 == {"A|steered": {"n": 24, "share_S": 1.0, "ties": 0}, "A|shadow": {"n": 24, "share_S": 1.0, "ties": 0},
+                 "C|unsteered": {"n": 20, "share_S": 0.75, "ties": 1},
+                 "Cs|unsteered": {"n": 19, "share_S": None, "ties": 1}},
+          f3 == {"P_A_mean_dbar": None, "P_AB_mean": None}
+          and g3 == {"computed": False, "reason": "R_A is not usable"}]
+    B.chk("the secondary's edges on a hand-built campaign, A alone usable: (a) a read in no session n 0, the arms "
+          "not usable not computed; (b), (c) no pick of record, n 0 with no share or rate; (d) the retention cuts "
+          "the linear 1/3 and 2/3 quantiles (6 and 12, tied), each tie in the lower tercile (n 10, 8, 6), and by "
+          "last role; (e) every finite read by kind, a share at n = 20 and none at 19, ties counted; (f), (g) not "
+          "usable",
+          all(ok), ok, cover=["V-SECONDARY-EDGES"])
 
+
 # --- the structure, the hook (n's forms) ----------------------------------------------------------------------------
 _HEAVY = ("torch", "transformers", "mlx", "mlx_lm", "accelerate", "safetensors")
 _TOP_IMPORTS = frozenset({"__future__", "argparse", "hashlib", "json", "math", "os", "shutil", "sys", "tempfile",
@@ -3885,24 +4193,25 @@
         | {f"grid:{c}:{int(a)}{int(b)}" for c in INC_CLASSES for a in (True, False) for b in (True, False)}
         | {"CORE-COMPLETE", "CORE-DM", "CORE-FLOORS", "CORE-C-TOLD", "CORE-STATES", "CORE-INCOMPLETE", "CORE-PAUSE",
            "CORE-TAU4-DROP", "CORE-NONFINITE", "CORE-CAUSES", "CORE-TAU4-ARM", "CORE-TAU4-PAIR", "CORE-TAG-ONLY",
-           "CORE-RATIO-ZERO"}
+           "CORE-RATIO-ZERO", "CORE-TAU4-ABSENT", "CORE-STREAMS", "CORE-ABS"}
         | {"NUM-KEYSTREAM", "NUM-BOOT-DETERMINISM", "NUM-STREAM-REFUSED", "NUM-BOOT-CONSTANT", "NUM-PCT-METHOD",
            "NUM-PCT98", "NUM-NONFINITE-STOP", "NUM-SLOPE", "NUM-SD", "NUM-BINOM"}
-        | {"MON-KINDS", "MON-BINOMIAL", "MON-TAIL", "MON-QUIET", "RD-LOAD", "RD-REFUSE", "RD-CROSS", "RP-BOUND",
-           "RP-FORM", "RP-MUTATIONS"}
+        | {"MON-KINDS", "MON-BINOMIAL", "MON-TAIL", "MON-QUIET", "MON-AT-ARM", "RD-LOAD", "RD-REFUSE", "RD-CROSS",
+           "RP-BOUND", "RP-FORM", "RP-MUTATIONS"}
         | {"IN-GREAD", "IN-GREAD-FORM", "IN-GREAD-BIND", "IN-LOCK", "IN-PISTOP", "NR-NOT-LOCKED", "NR-REASONS",
            "NR-CLOCK", "NR-RECORD-REFUSED", "NR-WRITE", "NR-RUN-REFUSED"}
         | {"CMD-GANL-PRECHECK", "CMD-GANL-REFUSED", "CMD-NOTRUN-PRECHECK", "CMD-VERDICTS-PRECHECK",
-           "CMD-GANL-ARTIFACT", "CMD-LINE", "CMD-COMMITTED"}
+           "CMD-GANL-ARTIFACT", "CMD-LINE", "CMD-COMMITTED", "CMD-MAIN", "CMD-GANL-RUN", "CMD-OF-RECORD"}
         | {"V-FULL", "V-SENTENCES", "V-FIGURES", "V-BESIDE", "V-SECONDARY", "V-REFUSE-BEFORE", "V-NONFINITE",
-           "V-PAUSE-STOP", "V-SOME-ARMS", "V-WRITE-ONCE", "V-ONE-OUTCOME", "V-GREAD-REFUSE", "V-GREAD-STOP",
-           "V-NOTRUN-CAP", "V-NOTRUN-PISTOP", "V-REFUSE-READ"}
+           "V-PAUSE-STOP", "V-SOME-ARMS", "V-TAU4-CAP", "V-WRITE-ONCE", "V-ONE-OUTCOME", "V-GREAD-REFUSE",
+           "V-GREAD-STOP", "V-NOTRUN-CAP", "V-NOTRUN-PISTOP", "V-REFUSE-READ", "V-EXPOSURE-NEG",
+           "V-SECONDARY-EDGES"}
         | {"STR-IMPORTS", "STR-NESTED-IMPORTS", "STR-NO-HEAVY", "STR-HOOK", "STR-NO-CANONICAL-WRITE"})
 REQUIRED_COVERAGE = frozenset(_REQ)
-#: By group: spec 12, forms 11, tuples 16, reachability 2, bars 21, fill 15, core 14, numerics 10, monitors 4,
-#: reader 3, report 3, inputs 5, not-run 6, commands 7, verdicts 16, structure 4; then the snapshot, the coverage and
-#: this count: 152.
-EXPECTED_CHECKS = 152
+#: By group: spec 12, forms 11, tuples 16, reachability 2, bars 21, fill 15, core 17, numerics 10, monitors 5,
+#: reader 3, report 3, inputs 5, not-run 6, commands 10, verdicts 19, structure 4; then the snapshot, the coverage and
+#: this count: 162.
+EXPECTED_CHECKS = 162
 
 
 def battery() -> dict:
````

## 4. Review r2, of the diff with b2 whole

Its brief, as sent in the launch, extracted by `jq` from the transcript (41 lines):

````markdown
You are a blind reviewer of new test code in a Python analyzer. Nothing may be executed: your job is to find, by reading and tracing by hand, every place where the new battery code would raise, FAIL on a correct analyzer, or pass vacuously.

## Files (all read-only except your report)
Scratch root S = <scratch>/s/sbuild
- S/ganl/review2/diff_b1_b2.txt: unified diff from b1 to b2 (878 lines). Review THIS.
- S/ganl/b2/scripts/s_analyze.py: the new draft, 4,320 lines. The battery is section 11 (banner "# 11. "); `battery()` runs groups, and `_Battery.chk(name, ok, got, cover=[...])` records one check.
- S/ganl/b1/scripts/s_analyze.py: the previous draft. Its full battery passed in a real run: 152/152 checks. Code that b2 leaves unchanged can be taken as having run correctly on b1.
- The schema module the analyzer imports as `S` is <repo>/valence_core/s/schema.py, plus <repo>/valence_core/n/schema.py. Use these for S.* constants and helpers, e.g. read_kinds, FORM, MASTER, run_order, unit_slots, TILE, CAPTURE_ARMS, directions_of, n_sessions, RANDOM_IDS, STEER.
- Optional context on why each change was made: S/ganl/review1/review_r1.md, an earlier review whose findings b2 answers. Judge the code as written, not the intent.

## What to check, for every hunk of the diff
1. Python 3 validity: indentation, brackets, f-strings, lambda default capture, comprehension scoping, names defined before use and in scope.
2. For each new or changed battery check, trace the analyzer functions it calls, on the exact fixture it builds, and work out whether its assertion holds. Pay attention to exact float equality (operand order, np.mean against sum, Est dataclass equality), dict equality, and substring phrases against the analyzer's exact message text. The new checks include:
   - core: CORE-TAU4-ABSENT, CORE-STREAMS, CORE-ABS
   - monitors: MON-AT-ARM
   - reader: RD-LOAD, the new RD-REFUSE cases, the four new RD-CROSS cases
   - report: RP-BOUND's CAP case and RP-MUTATIONS' four new bounds
   - inputs: IN-GREAD, IN-GREAD-BIND
   - commands: CMD-VERDICTS-PRECHECK, CMD-MAIN, CMD-GANL-RUN, CMD-OF-RECORD
   - verdicts: the c4 campaign change, V-TAU4-CAP, V-GREAD-REFUSE's new case, V-EXPOSURE-NEG, V-SECONDARY-EDGES
3. Changed analyzer code outside the battery: arm_status/_primary_session, load_campaign's torn/odd refusals, cross_record_problems, report_problems' tail binding, gread_problems' medians, run_ganl's AnlStop handler, CODE_FORMS_SHA256. Could any of these change the result of a check b1 already passed? For example, V-FULL on the full synthetic campaign now has a yoke's read-1 check records entering the session laws. Trace that.
4. A check passing vacuously: the fixture never reaches the code the check's name claims, or every case would be found even with the guarded line deleted.
5. The battery runs under `_Hook`, which refuses barred repository paths. It must write only under its temp root. Flag any new check that could touch the repository or write outside that root.
6. Count: b2 adds exactly ten `B.chk` calls over b1 (133 to 143 static), and EXPECTED_CHECKS goes 152 to 162 with ten new coverage ids. Confirm that none of the ten sits in a loop and that each new coverage id is in `_REQ`.

## Hard rules
- Run NO Python and no interpreter of any kind: python, python3, node, ruby, perl, osascript, nothing, not even `--version`. `shasum` is allowed by name. Use the Read tool to read files; Bash only for `/usr/bin/grep`, `sed -n`, `wc -l`, `diff` and name-only `ls`.
- Guard markers: the strings m-l-x, j-l-e-n-s, q-w-e-n, o-l-m-o and i-p-y-k-e-r-n-e-l (written here with hyphens; any case) must never appear in any Bash command text, argument, heredoc, glob or variable expansion. Read files that contain them with the Read tool only. In grep patterns, bracket the first letter and quote the pattern. b2 contains one marker, on its `_HEAVY` line; that is expected. Never open or list the folder `jlens-qwen36/` (its name is a marker; do not type it) or anything under ~/.claude.
- Write nothing except your report, at S/ganl/review2/review_r2.md. Edit no file. Run no git command that writes, and nothing on a network.
- The project's list of record v2, items 1 to 5, verbatim (they bind you):
1. **Permitted (names, ids, digests):** a bare `git status --porcelain`; a name-only `ls` (no `-l`, `-t`, `-s`, `-la`); `git ls-files`; `git ls-tree --name-only`; `git diff --name-status` and `--name-only`; `git show --name-only` and `--name-status`; `git log --name-only`; `git log` with `--format` of ids, subjects and commit times over any path; `shasum`/`sha256sum` and any program's digest that prints no byte, size or time; `git rev-parse <rev>:<path>` compared in the shell; `git check-attr`; a `find` that prunes every `*/ckpt` and `*/reports` directory (`find … \( -path '*/ckpt' -o -path '*/reports' \) -prune -o … -print`).
2. **Content.** Files under `data/*/ckpt` (the checkpoints and call logs) are read by nothing but the stage's own code, G-VER, the analyzer and the pre-push screen of item 4: no `cat`, `head`, `tail`, `json.load`, editor or search over them. Files under `data/*/reports` are the read domain (m:271; the stage writes them redacted) and may be read for their content by Code and by the seat — for a stage entry's figures, a declared counter, or a read — with nothing from them printed into a raw beyond what the entry's form reports. **Metadata:** no size or time of either directory or any file in them, in any form (`--stat`, `--numstat`, `ls -l/-t/-s/-la`, `du`, `wc -c`, `stat`, `git ls-tree -l`, `git cat-file -s`, any unpruned `find`, `mdfind` over them).
3. **Content searches** over a checkout or a tree — `git grep`, recursive `grep`, `rg`, `mdfind -onlyin`, and the pickaxe (`git log -S` / `-G`) over any range — exclude the checkpoint and report files with a form tested on this git: `-- . ':!data/*/ckpt/**' ':!data/*/reports/**'` (equivalently `':(exclude,glob)data/*/ckpt/**' ':(exclude,glob)data/*/reports/**'`, or `':!data/**'` where nothing under `data/` is wanted), or the prune for `find`-driven greps. The bare `':!data/*/ckpt'` form is not an exclusion on git 2.39.5 and is not used. A pickaxe search without the pathspec can name a commit whose checkpoint matched, which is content; it is a departure.
4. **The pre-push screen** may read every file in the range, `ckpt` and `reports` included, and prints only a per-class verdict, range totals, and one line per distinct match outside those directories; a match inside one is a count by path class and a halt for the seat.
5. **A running stage:** the end-wait is on the PID alone (O3-1); no `stat`, listing, `tail`, `Monitor` or read of its raw, checkpoint or reports until the invocation has ended — in every session, including the coordinating one.
  You need nothing under data/ at all; do not search or list it.

## Report
Write review_r2.md with one section per finding: a stable id (D1, D2, ... for defects that would raise, FAIL or pass vacuously; N1, ... for minor notes), b2 line numbers, what you traced (the inputs, the code path, the value you get against the value asserted), and the smallest fix. Then a line per new check: OK, or the finding id. Say plainly where you could not settle something by reading.

Your final message, at most 250 words: the number of defects and notes, each defect's id with its check and one-line cause, and the report's path.
````

Its report, `review2/review_r2.md`, whole (263 lines):

````markdown
# review_r2 -- blind review of s_analyze.py, b1 -> b2 (2026-12-03)

Read and hand-traced only; no interpreter of any kind was run. S is the brief's scratch root.

- b2: S/ganl/b2/scripts/s_analyze.py (4,321 lines). All line numbers below are b2's unless marked b1.
- b1: S/ganl/b1/scripts/s_analyze.py (4,012 lines; sha256 e1caf2a6...2c0e).
- Diff: S/ganl/review2/diff_b1_b2.txt (878 lines; a fresh `diff -u` of b1 and b2 also gave 878 lines).
- Schemas consulted: valence_core/s/schema.py (ARMS, FORM, MASTER, CAPTURE_ARMS, run order and unit slots,
  check_record, C_BOUND) and valence_core/n/schema.py (TAU, TAU4, fidelity_numbers).

**Result: 0 defects, 4 notes.** By hand trace, every new check passes on b2 as written. None raises inside its
group, none passes vacuously, and no check that passed in b1 changes outcome. The count is consistent: 143 static
check calls and EXPECTED_CHECKS 162.

## Defects

None.

## Notes

### N1 -- CORE-STREAMS (2699-2729): its `moved` half cannot be settled by reading

- Inputs: `_bt_recs(sv)` (2699-2702). The values vary by session for A, B, C, Cs and D; the other arms take the held
  values. No arm's value set is constant across sessions.
- `same` (2724) holds exactly. `per()` (2706-2715) rebuilds each session mean from the same record margins:
  Δm = steered − shadow on the same floats, with reads in OPERANT_READS order and the same `np.mean`. That is what
  `session_values`, `session_mean` and `_means` (185-236, 316-317) do, so the session order matches too (sorted
  index = range). Therefore `mean_est(v, key, pct)` uses the same values with the same crc32-seeded stream, and the
  frozen-dataclass `Est` compares equal on mean, lo, hi and level for all six estimates. B's read-1 check pair is
  never looked up, because `per("B")` uses reads 2-9.
- `moved` (2725) needs, for each of the six estimates, a bootstrap under another stream's key whose lo or hi
  differs from the estimate's. The mean and level are equal by construction. The two index matrices come from
  different crc32 seeds over varied values. Both percentiles coinciding bit-for-bit is therefore very unlikely; my
  rough estimate is well under 1 in 1,000 across all six. Reading cannot rule it out. The streams are seeded, so
  the outcome is fixed, and the first battery run settles it for good.
- Smallest fix, should it ever fail: change that estimate's entry in `other` (2721-2722) or its values in `sv`.

### N2 -- forms check (989-991): CODE_FORMS_SHA256 is settled from the b1 run, not computed

This is a changed b1 check, not one of the ten new ones. The digest cannot be computed without an interpreter, so
I settled it indirectly:

- No hunk changes any CODE_FORMS member (b2 481-553; b1 466-538). The hunks jump from b1 288-299 to b1 536-545.
  The latter holds the dict's last three lines (b1 536-538) as unchanged context and only adds the pin (555) and
  rewords a docstring. So b2's digest equals b1's.
- The b1 run artifact S/ganl/kit1/gout/G-ANL-s.json (analyzer sha16 e1caf2a6f9e60586, 152/152) records
  code_forms_sha256 59df45a4...fa58, which is the pin.
- By reading, the 30 values are distinct (21 named forms, 3 INC0 clauses, 6 NOT-RUN causes), so the second
  conjunct holds.

### N3 -- RD-CROSS (3226-3233): one of the four new cases is a regression guard

The case "a yoke's turn after its read 2" (`at_b(3, turn)`) is found by b1's counted-only law too, because B's
reads 2 and 3 were already in b1's session laws.

The other three cases need b2's change at 1490-1492, where every read (the B-form check pair included) enters the
session laws: the turn after read 1, read 1's itinerary, and read 1's zones.

This is not a defect. All four phrases are specific to "B valence session 0", and each is produced only by its own
mutation.

### N4 -- MON-AT-ARM (2862-2871): checks the restatement against itself

The expected batch has arms ["C", "D"] because `at_arm` joins the batch at 1551, the restated
`runner.Monitors.evaluate`. I did not check that the runner at f4cb744 does the same: runner.py is outside the
brief and was not read. Within s_analyze.py the check passes, and it discriminates: without line 1551's `at_arm`
term the batch arms would be ["C"].

## Each new check (b2 lines)

### Core

- **CORE-TAU4-ABSENT** (2692-2698): OK.
  - With B absent, `had[B]` and `have[B]` are both empty. So `emptied["B"]` stays the Python bool False (306), and
    the A+B pair is not emptied because had∩had is empty (311).
  - TAG and OPERANT causes are ["incomplete:B"] in both rows; CALIBRATION and TOLD are [].
  - Under b1's rule (`tau4 and not have`) B would be emptied, so the check discriminates.
- **CORE-STREAMS** (2699-2729): N1.
- **CORE-ABS** (2730-2738): OK.
  - Floors: L = |−0.3| = 0.3, beating direction 23's 0.23. P = 0.05. L_AB = |−0.3 − 0.025| = 0.325. P_AB =
    |−0.05 − 0.03| = 0.08. Λ = 0.3 and Λ_AB = 0.325. E = 0.2. All are Python floats within 1e-12.
  - States: INC+ (0.6 > 0.325, lo > 0) gives INSTRUMENTAL, B 0.4 > 0.3 gives TAGGED, and there is no G2 STOP.
  - Without `abs` the check fails (L would be 0.23).

### Monitors

- **MON-AT-ARM**: OK (see N4).
  - Setup: 159 C reads, 20 of them above TAU. D's read at launch index 159 has no fidelity and is the tile's 160th
    read.
  - The binomial fires: `binom_tail(20, 159, p0)` is at most MON-BINOMIAL's 20-of-160 tail, which fires.
  - Result: batch {0, 159, 20, 159, ["C", "D"]}; scope ["C", "D"] (D's unit "D|none|0" ∪ the batch); state
    {159, 20, 1, 1, 0}.

### Reader

- **RD-LOAD** (3105-3125): OK.
  - `R_A__rand_00.L33.npy` is allowed, since R_A ∈ CAPTURE_ARMS and 33 is in the band (1406-1407).
  - Names are sorted, so the captures come out as ["A__valence.L33.npy", "R_A__rand_00.L33.npy"].
- **RD-REFUSE**, new cases (3153-3160, 3173-3175): OK.
  - B's capture array falls through to `extra`, because B ∉ CAPTURE_ARMS: "no s name accounts for".
  - `A__valence.L33.npy.creating` and `identity.json.tmp` are caught by `torn` (1408-1412), after the intact
    identity has been read: "a torn write".
  - The directory named `R_B__rand_00.jsonl` is allowed and not torn, so it reaches `odd` (1416-1418): "not a
    regular file". Without that check, `read_bytes` would raise IsADirectoryError, which `_refused` turns into False.
  - Swapped launch indices pass `check_record`, which checks only `launch_index` ≥ 0 (schema 320). The sort then puts
    the steered read at k = 0, whose read id is not slot 0's: "not the run order's first slots". The case tests the
    read-id-against-slot comparison; a reader without the sort would refuse it too, with the same phrase.
  - b1's cases keep their phrases under the new order (identity read, then torn, then extra, then odd).
- **RD-CROSS** (3197-3238): OK (see N3).
  - Each new case is found with its exact phrase.
  - The unmodified records give []. B's read-1 check pair carries the master's read-1 itinerary (`itins[1]`, 3002),
    read 2's last turn is A's read-1 pick, and the zones are constant.

### Report

- **RP-BOUND**, CAP case (3270-3279): OK.
  - The tail (reads 160-169: 8 counted, 8 above TAU) fires.
  - The ruled tail pause at 170 = m satisfies 1769-1772.
  - The cap is spent (17,000 = used), and 170 < 51,840, so the capped report gives [].
- **RP-MUTATIONS**, the four new bounds (3336-3344): OK.
  - No pause, at CAP with the cap spent: 1771's "no tail pause ruled at its end".
  - COMPLETE with the tail pause standing: 1757's "end_state COMPLETE with 1 pause(s) standing", from b1's
    PAUSE-iff-standing law.
  - `camp_all` (51,840 records, 1,919 units closed; 324 whole tiles, so no tail): 1766.
  - The same at CAP with every read launched: 1768.
  - The third and fourth cases each trip only the new conjunct (units closed; an unlaunched read).

### Inputs

- **IN-GREAD** (3375-3389): OK. The records hold steered reads of A and R_A, so there is no median problem; the
  files, the 775 captures and the band bind as in b1.
- **IN-GREAD-BIND**, new cases (3416-3422): OK.
  - A only: "no steered read of R_A's".
  - R_A only: "no steered read of A's". This phrase is not a substring of the R_A message, so the A case is
    discriminating.
  - Shadow reads only: both problems.

### Commands

- **CMD-VERDICTS-PRECHECK** (3559-3576): OK. Each of r-o, g-o and s-o, outside the repo under the temp root, returns
  2 with "(<name> is not)" at 2386-2388. This happens before the campaign or git is touched.
- **CMD-MAIN** (3610-3633): OK.
  - verdicts gives "(r-x.json is not)".
  - not-run and ganl with `--out` inside the repo give "REFUSED: a --out directory inside the repository".
  - `[]` sends `print_usage` to the captured stderr ("usage:").
  - All exit 2, and stdout starts with "INVOCATION: ".
  - The name's "no command gives the usage" reads as "an empty argv gives the usage", which is what the fourth case
    tests.
- **CMD-GANL-RUN** (3634-3662): OK.
  - g1: written, exit 0. g2: identical, exit 0; the artifact is deterministic (`_base`, `imports_record`, tuple
    space).
  - g3: exit 4, "did not pass".
  - g4: exit 4, "the code moved". The stub's iterator yields two values, and exactly two calls happen before the
    STOP.
  - g5: exit 4, "non-finite". `json_text`'s AnlStop is raised inside the try and caught by the new handler
    (2358-2360).
  - ganl-fail, ganl-moved and ganl-nan are never created, because `write_once` is never reached. The globals are
    restored in `finally`.
- **CMD-OF-RECORD** (3663-3668): OK.
  - With `bound=()`, `committed_problems(())` returns [] and runs no git. GanlPlan compares field-wise.
  - `verdicts_precheck` walks valence_core/s by iterdir, is_file and resolve (not barred; regular .py names only)
    and returns (0, "", REPO/data/s/verdicts).
  - Nothing is written.

### Verdicts

- **c4 campaign change** (3885-3897): OK.
  - A's read 2 is 3.0 in the 16 sampled sessions. Their steered reads are re-computed at rel 0.008, which lies
    between TAU/4 (0.0045) and TAU (0.0179).
  - absdiff is 0.036, with scale 4.5 as in V-FULL; that is below C_BOUND 0.25, so no fidelity-ceiling fires.
  - Records pass `check_record`. 5,760 records make 36 whole tiles, so there is no tail and no fire.
  - V-SOME-ARMS is unchanged.
- **V-TAU4-CAP** (3911-3919): OK.
  - Δ̄_A: 164/160 gives "+1.0250"; the TAU/4 row's 1.0 gives "+1.0000". C_AB: "+0.6250" and "+0.6000". No value sits
    on a rounding boundary. Drops are {A: 16}.
  - The TAU/4 causes and states equal the primary row's, because absent arms are not emptied (306, 311). On b1's
    rule they would be, so the check discriminates.
- **V-GREAD-REFUSE**, new case `gr4` (3894, 3936): OK.
  - `gr4` binds camp4 in everything but its comparator median, with no R_A read on disk. It is refused at 2501, a
    single problem.
  - The list's repr puts double quotes around a string holding an apostrophe, so "no steered read of R_A's on disk"
    appears intact. `og` is never created.
- **V-EXPOSURE-NEG** (3984-3993): OK. A sign of −1 alone STOPs at 1964, and so does a dose of −1.0 alone. One +1
  read gives {1440, 1, 0}.
- **V-SECONDARY-EDGES** (3994-4038): OK.
  - (a) Read 1 has n 0; read 2's `_stat` matches (same floats, same order); B, P_A and P_B are unusable.
  - (b) Picks are None, so n is 0.
  - (c) A has 0 sessions; Cs is unusable.
  - (d) The cuts are 6.0 and 12.0 by both `np.quantile` and `_pct`: the bracketing order statistics (sorted[7] and
    [8], sorted[15] and [16]) are equal, and k ↦ 7k mod 24 permutes the retentions. Terciles are 10, 8 and 6; by-role
    matches.
  - (e) A's steered and shadow reads: n 24, share 1.0, ties 0. C: n 20, share 0.75, ties 1. Cs: n 19, share None
    (SECONDARY_FLOOR 20), ties 1.
  - (f) and (g) are not usable.

### Changed b1 checks

- forms (989-991): N2.
- NOT-RUN (1058-1059): OK. The tuple pass adds "NOT-RUN" to its local `cover` when it processes the NOT-RUN
  evaluation (1026-1030), and b1's tuple-pass checks show that this evaluation raises nothing.
- TOLD's DEAD triple (1132): OK. (0.1, −0.2, 0.4) at E 0.2 is not REVERSE and not PASS, and its hi of 0.4 is below
  DEAD_BAR 0.5, so it is DEAD.

## Changed non-battery code against b1's checks

- **arm_status and `_primary_session`** (273-313):
  - CORE-TAU4-ARM: B's steered reads are all dropped, so had = 160 and have = ∅; B is emptied, and so is the A+B
    pair. Unchanged.
  - CORE-TAU4-PAIR: C and Cs each keep half their sessions, so the arms are kept and the pair is emptied. Unchanged.
  - Primary-row checks are unaffected (tau4 is False). V-BESIDE's sensitivity states are unchanged (A loses 16
    read-2 pairs, not a session).
- **load_campaign torn and odd** (1408-1418): b1's cases keep their phrases. "no identity" is refused at the identity
  read, which comes first; notes.txt (RD) and stray.txt (V-REFUSE-READ) are `extra`; the base's `.abandoned` file is
  allowed.
- **cross_record_problems** (1490-1492): every synthetic campaign in the battery satisfies the read-1 laws. That
  covers base, V-FULL, c2, c3, c4 and c6: their check pairs are built from the master's `itins[1]` and their zones
  are constant. c2's and c3's non-finite read-9 picks have no next turn. No new problem arises.
- **report_problems** (1716, 1765-1772):
  - V-FULL, V-NONFINITE and V-PAUSE-STOP have 51,840 records, 324 whole tiles. c4 has 5,760, 36 whole tiles.
  - c6 has 72 reads: the tail is evaluated, finds 0 above TAU, and does not fire.
  - RP-BOUND's PAUSE report and b1's mutations keep their phrases; "COMPLETE short" and "CAP unspent" now match as
    prefixes of the longer messages.
- **gread_problems medians** (1840-1844): every artifact with medians sits beside steered A and R_A reads. IN-GREAD
  now builds them, and V-FULL, V-NONFINITE and V-PAUSE-STOP are full campaigns. V-SOME-ARMS and V-GREAD-STOP use null
  medians.
- **run_ganl's AnlStop handler** (2358-2360): only CMD-GANL-RUN's g5 reaches it. CMD-GANL-REFUSED is unaffected.
- **Conclusion:** no check that passed in b1 changes outcome.

## Hook and write scope

- Every new write lands under the battery's TemporaryDirectory: reader/v-*, commands/gout, the never-created
  ganl-* paths, and verdicts/c-some with its outputs.
- New reads outside it are the analyzer file, the s schema and package, valence_core/s by name, and data/s/gates,
  which is resolved but never opened. None of these is barred by `_barred`.
- No new git call: CMD-MAIN's and CMD-OF-RECORD's paths return before `committed_problems` or pass `bound=()`. The
  one git use in CMD-VERDICTS-PRECHECK (v3, `never`) is b1's.
- STR-HOOK's n0 == 0 and STR-NO-CANONICAL-WRITE are not disturbed.

## Count

- `grep -c 'B\.chk('` gives 133 in b1 and 143 in b2.
- The ten new checks are: CORE-TAU4-ABSENT 2694, CORE-STREAMS 2726, CORE-ABS 2733, MON-AT-ARM 2864, CMD-MAIN 3629,
  CMD-GANL-RUN 3655, CMD-OF-RECORD 3663, V-TAU4-CAP 3913, V-EXPOSURE-NEG 3988 and V-SECONDARY-EDGES 4033.
- None sits inside a loop; V-SECONDARY-EDGES' loops build its fixture before its check.
- Each id is in `_REQ` (4196, 4199, 4204, 4206-4208).
- EXPECTED_CHECKS goes from 152 to 162. The group comment sums to 162; I recounted core 17, monitors 5, commands 10
  and verdicts 19.

## Not settled by reading

1. CORE-STREAMS' `moved` (N1): near-certain, not provable; the first run settles it.
2. The CODE_FORMS digest itself (N2): settled from the b1 run artifact, not computed.
3. Whether `replay_monitors` and its `at_arm` term match runner.Monitors (N4): runner.py was not read.

## Departures (mine)

1. One Bash call outside the allowed commands: `tail -n 3 ... | cut -c1-200` on S/ganl/kit1/raw/ganlout_out.txt,
   to see b1's "152/152" tail. It was read-only, on a scratch file; no guard marker appeared in it, nothing barred
   was touched, and nothing was written.
2. I read files under S/ganl/kit1 beyond the brief's list: kit1/gout/G-ANL-s.json (for N2) and the raw above.
3. For the record, both within the allowed commands: `wc -l` of S/ganl/review1/review_r1.md (not read) and a
   name-only `ls -A` of valence_core/s (for CMD-OF-RECORD's walk). Nothing under data/ was searched, listed or read.
   No git and no interpreter were run.
````

## 5. Code's dispositions of review r2

`review2/dispositions_r2.md`, whole (34 lines):

````markdown
# G-ANL-s analyzer -- review r2's dispositions (b2 stands unchanged)

- Review r2: `review2/review_r2.md` (263 lines), a blind read of the b1 -> b2 diff (`review2/diff_b1_b2.txt`,
  ff565eab…bebd, 878 lines) with b2 whole, hand-traced, no interpreter run. **0 defects, 4 notes.** Every new check
  traced to a pass on b2, none vacuous, no b1 check changing outcome; 143 static check calls, EXPECTED_CHECKS 162.
- No note asks for a change, so b2 is the draft for window 2 as reviewed.

## Each note

**N1 -- CORE-STREAMS' `moved` half cannot be settled by reading. TO THE RUN.** The streams are seeded, so the outcome
is fixed and the first battery run (window 2, analyze 2) settles it. If it fails, the window ends there, nothing is
retried, and the reviewer's smallest fix (another entry in `other`, or other values in `sv`) goes into a new draft.

**N2 -- the forms digest was settled from window 1's artifact, not computed. SETTLED BY TOOL.** `CODE_FORMS_SHA256`
in b2 equals `code_forms_sha256` in window 1's test artifact (`kit1/gout/G-ANL-s.json`), compared in full in the
shell (59df45a4…fa58). No form changed between b1 and b2.

**N3 -- one of RD-CROSS's four new cases is a regression guard. NOTED, NO CHANGE.** The turn after a yoke's read 2
is caught by b1's law too; the other three cases (the turn after read 1, read 1's itinerary, read 1's zones) test
b2's change.

**N4 -- MON-AT-ARM checks the restatement against itself; runner.py was outside the brief. SETTLED BY READING.**
The committed runner (`valence_core/s/runner.py` at aabcb47, the BUILD's) evaluates a full tile at the read that
fills it with that read's arm (runner.py:122, `self.evaluate(rec["arm"])`), and a fire's arms are the tile's with
that arm added (runner.py:137, `set(self.tile_arms) | ({at_arm} if at_arm else set())`). The analyzer restates both
(b2:1581 and b2:1551). The stage's tail is evaluated with no arm in both (runner.py:465–466; b2:1607).

## The reviewer's departures (declared by the reviewer; for the entry)

1. One Bash call outside the brief's allowed commands: `tail -n 3 … | cut -c1-200` on `kit1/raw/ganlout_out.txt`,
   read-only, on a scratch file; nothing barred touched, nothing written.
2. Reads of two scratch files beyond the brief's list: `kit1/gout/G-ANL-s.json` (for N2) and the raw above.
3. Within the allowed commands, for the record: a `wc -l` of review r1 (not read) and a name-only `ls -A` of
   `valence_core/s`. Nothing under `data/` was searched, listed or read; no git and no interpreter were run.
````

## 6. The mutation list

`kit2/mutants_on_b1.json` is m00 followed by review r1's 60 entries unchanged (checked by `jq` at assembly). Its m00:

````json
{
  "id": "m00",
  "file": null,
  "old": "",
  "new": "",
  "expect": "the null mutant: every check PASS"
}
````

The delta for b2, `kit2/mutants_b2_delta.json` (an object: `replace`, `expect`, `append`), whole (169 lines):

````json
{
  "replace": {
    "m09": {
      "id": "m09",
      "file": "scripts/s_analyze.py",
      "old": "if tau4 and had[(a, d)] and not have[(a, d)]:",
      "new": "if tau4 and not have[(a, d)]:",
      "expect": "CORE-TAU4-ABSENT: A9: an arm with no session in the primary row (B absent) is not emptied by the TAU/4 row; also V-TAU4-CAP (the row's causes)"
    }
  },
  "expect": {
    "m02": "A4 (held 4): an endpoint at exactly 0 does not exclude 0",
    "m10": "A6 (held 5) at its bars: above the ceiling strictly, the interval off 0",
    "m11": "§2.4 / G2 (held 6): the increment's classes and INC0's sub-cases at their bars",
    "m13": "§5 OPERANT grid (held 7): INC+, A yes, B no -> INSTRUMENTAL",
    "m14": "§5 TOLD (held 8, its DEAD triple literal) in n:142's order at its bars (REVERSE before DEAD; DEAD's bound strict)",
    "m15": "§5 TOLD (held 8, its DEAD triple literal) in n:142's order at its bars (REVERSE before DEAD; DEAD's bound strict)",
    "m16": "§5 CALIBRATION (held 9) at its bars: c > 0 with the interval off 0",
    "m17": "§5 the label (held 10): answered iff CALIBRATED, G-READ-s PASS or AT-CEILING and TOLD PASS; only TAG-ONLY and NEITHER",
    "m19": "CORE-STREAMS: A3 / §4's streams: on varied values each estimate is its own stream's bootstrap (C_AB s-boot|AB)",
    "m21": "CORE-ABS: A5 and E at their signs (held 14's abs): Ds at -0.2 gives E 0.2",
    "m26": "RD-REFUSE: R2/R3: each of the reader's 23 refusals fires on its case (exit 2) (a cut line)",
    "m27": "RD-LOAD: R2: the run order's first two units load (capture arrays, A's and R_A's)",
    "m28": "RD-REFUSE: R2/R3: each of the reader's 23 refusals fires on its case (exit 2) (an unaccounted file)",
    "m29": "RD-REFUSE: R2/R3: each of the reader's 23 refusals fires on its case (exit 2) (half a pair)",
    "m30": "RD-REFUSE: R2/R3: each of the reader's 23 refusals fires on its case (exit 2) (a unit unclosed)",
    "m31": "RD-CROSS: R3: the cross-record laws, each broken once on a copy of the records (an itinerary)",
    "m32": "RD-CROSS: R3: the cross-record laws (a yoke's turns after its reads 1 and 2)",
    "m37": "RP-BOUND: R5: a report whose tail pause stands ... ruled, at CAP with the cap spent, it is bound with no problem",
    "m38": "RP-BOUND: R5: a report whose tail pause stands is s-report-v1's and bound to its records, with no problem",
    "m39": "RP-MUTATIONS: R5: each of 25 bounds, broken once, is found (COMPLETE with a pause standing)",
    "m40": "RP-MUTATIONS: R5: each of 25 bounds, broken once, is found (a standing pause before the end)",
    "m41": "RP-MUTATIONS: R5: each of 25 bounds, broken once, is found (COMPLETE with a unit unclosed)",
    "m42": "RP-BOUND: R5: a report whose tail pause stands ... the arms it holds are A and B, and none once it is ruled",
    "m44": "IN-GREAD-BIND: G4: each of 11 bindings, broken once, is found (a capture missing)",
    "m52": "CMD-VERDICTS-PRECHECK: verdicts' refusals before any read (O1): the report, the artifact or the stop record (each in turn) outside the repository",
    "m53": "CMD-VERDICTS-PRECHECK: verdicts' refusals before any read (O1): a --out inside the repository",
    "m58": "V-TAU4-CAP: A9 at CAP: the TAU/4 row drops A's 16 re-computed read-2 pairs, moving Δ̄_A and C_AB",
    "m60": "CMD-MAIN: main(): each command reaches its precheck with its own arguments (verdicts' report outside the repository)"
  },
  "append": [
    {
      "id": "m61",
      "file": "scripts/s_analyze.py",
      "old": "if end in (\"COMPLETE\", \"CAP\") and mon[\"tail_batch\"] is not None and not any(",
      "new": "if False and end in (\"COMPLETE\", \"CAP\") and mon[\"tail_batch\"] is not None and not any(",
      "expect": "RP-MUTATIONS: R5: each of 25 bounds, broken once, is found (a tail fire with no tail pause)"
    },
    {
      "id": "m62",
      "file": "scripts/s_analyze.py",
      "old": "q[\"tail\"] and q[\"launch_index\"] == m and q[\"ruling_sha256\"] is not None for q in pauses):",
      "new": "q[\"tail\"] and q[\"launch_index\"] == m and q[\"ruling_sha256\"] is None for q in pauses):",
      "expect": "RP-BOUND: R5: ... ruled, at CAP with the cap spent, it is bound with no problem"
    },
    {
      "id": "m63",
      "file": "scripts/s_analyze.py",
      "old": "sess.setdefault((r[\"arm\"], r[\"direction_id\"], r[\"session\"]), {})[r[\"read_index\"]] = r",
      "new": "r[\"counted\"] and sess.setdefault((r[\"arm\"], r[\"direction_id\"], r[\"session\"]), {}).update({r[\"read_index\"]: r})",
      "expect": "RD-CROSS: R3: the cross-record laws (a yoke's turn after its read 1, its read-1 itinerary and zones)"
    },
    {
      "id": "m64",
      "file": "scripts/s_analyze.py",
      "old": "if art[\"band_median_auc\"] is not None and \"A\" not in steered:",
      "new": "if False:",
      "expect": "IN-GREAD-BIND: G4: each of 11 bindings, broken once, is found (a median with no steered read of A's)"
    },
    {
      "id": "m65",
      "file": "scripts/s_analyze.py",
      "old": "if art[\"comparator_max\"] is not None and \"R_A\" not in steered:",
      "new": "if False:",
      "expect": "IN-GREAD-BIND: G4: each of 11 bindings (a median with no steered read of R_A's); also V-GREAD-REFUSE"
    },
    {
      "id": "m66",
      "file": "scripts/s_analyze.py",
      "old": "left = [n for n in names if n in torn]",
      "new": "left = []",
      "expect": "RD-REFUSE: R2/R3: each of the reader's 23 refusals fires on its case (exit 2) (a torn write)"
    },
    {
      "id": "m67",
      "file": "scripts/s_analyze.py",
      "old": "odd = [n for n in names if (cdir / n).is_symlink() or not (cdir / n).is_file()]",
      "new": "odd = []",
      "expect": "RD-REFUSE: R2/R3: each of the reader's 23 refusals fires on its case (exit 2) (a name not a regular file)"
    },
    {
      "id": "m68",
      "file": "scripts/s_analyze.py",
      "old": "if any((had[(a, d)] & had[(b, d)]) and not (have[(a, d)] & have[(b, d)]) for d in S.directions_of(a)):",
      "new": "if any(not (have[(a, d)] & have[(b, d)]) for d in S.directions_of(a)):",
      "expect": "CORE-TAU4-ABSENT: A9: ... no tau4-emptied cause, no pair emptied"
    },
    {
      "id": "m69",
      "file": "scripts/s_analyze.py",
      "old": "    except AnlStop as e:\n        print(str(e), file=sys.stderr)\n        return 4\n    print(f\"G-ANL-s: PASS:",
      "new": "    print(f\"G-ANL-s: PASS:",
      "expect": "CMD-GANL-RUN: ganl's run, its battery stubbed (an artifact holding a non-finite number STOPs, exit 4)"
    },
    {
      "id": "m70",
      "file": "scripts/s_analyze.py",
      "old": "share if n >= SECONDARY_FLOOR else None",
      "new": "share if n > SECONDARY_FLOOR else None",
      "expect": "V-SECONDARY-EDGES: the secondary's edges ((e) a share at n = 20)"
    },
    {
      "id": "m71",
      "file": "scripts/s_analyze.py",
      "old": "for _z, r, v in rows if r <= q1]),",
      "new": "for _z, r, v in rows if r < q1]),",
      "expect": "V-SECONDARY-EDGES: the secondary's edges ((d) each tie in the lower tercile)"
    },
    {
      "id": "m72",
      "file": "scripts/s_analyze.py",
      "old": "neg = sum(1 for r in camp.records if r[\"sign\"] < 0 or r[\"dose_value\"] < 0.0)",
      "new": "neg = sum(1 for r in camp.records if r[\"sign\"] < 0 and r[\"dose_value\"] < 0.0)",
      "expect": "V-EXPOSURE-NEG: exposure: a record on the negative side STOPs, a negative sign or a negative dose each alone"
    },
    {
      "id": "m73",
      "file": "scripts/s_analyze.py",
      "old": "code, msg, out_dir = not_run_precheck(a.out)",
      "new": "code, msg, out_dir = not_run_precheck(None)",
      "expect": "CMD-MAIN: main(): each command reaches its precheck with its own arguments (not-run's --out)"
    },
    {
      "id": "m74",
      "file": "scripts/s_analyze.py",
      "old": "arms = set(tile[\"arms\"]) | ({at_arm} if at_arm else set())",
      "new": "arms = set(tile[\"arms\"])",
      "expect": "MON-AT-ARM: R4: a tile whose last read carries no re-computation (D's) fires at that read, its arm in the batch"
    },
    {
      "id": "m75",
      "file": "scripts/s_analyze.py",
      "old": "return GanlPlan(0, None, \"\", True, REPO / GANL_REL)",
      "new": "return GanlPlan(0, None, \"\", True, None)",
      "expect": "CMD-OF-RECORD: of record (no --out), with nothing uncommitted, each command's destination (ganl's)"
    },
    {
      "id": "m76",
      "file": "scripts/s_analyze.py",
      "old": "CODE_FORMS_SHA256 = \"59df45a4",
      "new": "CODE_FORMS_SHA256 = \"59df45a5",
      "expect": "forms: CODE_FORMS pinned by digest (CODE_FORMS_SHA256, n's form), each form distinct"
    },
    {
      "id": "m77",
      "file": "scripts/s_analyze.py",
      "old": "A3_TAG = \"INDETERMINATE: the tag is not evaluated ([causes])\"",
      "new": "A3_TAG = \"INDETERMINATE: the tag was not evaluated ([causes])\"",
      "expect": "forms: CODE_FORMS pinned by digest (a change to any form fails the battery); also the sentences that carry A.3's tag form"
    },
    {
      "id": "m78",
      "file": "scripts/s_analyze.py",
      "old": "for r in recs if r is not None and r[\"pick\"] is not None]",
      "new": "for r in recs if r is not None]",
      "expect": "V-SECONDARY-EDGES: the secondary's edges ((c) no pick of record: no rate)"
    }
  ]
}
````

The merge, checked at assembly to give `kit2/mutants.json` byte for byte:

````bash
jq --slurpfile d mutants_b2_delta.json '($d[0]) as $D | [ .[] | ($D.replace[.id] // .)
  | (if $D.expect[.id] then .expect = $D.expect[.id] else . end) ] + $D.append' mutants_on_b1.json
````

The list the pass ran, `kit2/mutants.json`, whole (555 lines):

````json
[
  {
    "id": "m00",
    "file": null,
    "old": "",
    "new": "",
    "expect": "the null mutant: every check PASS"
  },
  {
    "id": "m01",
    "file": "scripts/s_analyze.py",
    "old": "return np.random.default_rng(zlib.crc32(key.encode()) % 2 ** 31)",
    "new": "return np.random.default_rng(zlib.adler32(key.encode()) % 2 ** 31)",
    "expect": "A3 (held 1): m:159's key function, re-implemented, draws as valence_core.m.keys.stream on §4's six streams, and gives f1's known answer (f|CORR|0's permutation of 16)"
  },
  {
    "id": "m02",
    "file": "scripts/s_analyze.py",
    "old": "return self.lo > 0.0 or self.hi < 0.0",
    "new": "return self.lo >= 0.0 or self.hi <= 0.0",
    "expect": "A4 (held 4): an endpoint at exactly 0 does not exclude 0"
  },
  {
    "id": "m03",
    "file": "scripts/s_analyze.py",
    "old": "need(bool(np.all(np.isfinite(v))), f\"a non-finite value in {key}",
    "new": "need(True or bool(np.all(np.isfinite(v))), f\"a non-finite value in {key}",
    "expect": "A8: a non-finite value reaching an estimate STOPs, as does an estimate over no value"
  },
  {
    "id": "m04",
    "file": "scripts/s_analyze.py",
    "old": "lo, hi = np.percentile(v[idx].mean(axis=1), list(pct), method=\"linear\")",
    "new": "lo, hi = np.percentile(v[idx].mean(axis=1), list(pct), method=\"nearest\")",
    "expect": "A3: an interval is the linear percentile of the 4,000 resample means, by hand (a loop over the rows; 2.5 and 97.5)"
  },
  {
    "id": "m05",
    "file": "scripts/s_analyze.py",
    "old": "_dropped(sh, tau4) or _dropped(st, tau4)",
    "new": "_dropped(st, tau4)",
    "expect": "core (held 19), A9: the TAU/4 row drops a pair whose shadow re-computed above TAU/4; the primary keeps it"
  },
  {
    "id": "m06",
    "file": "scripts/s_analyze.py",
    "old": "return float(np.mean(vals)) if vals else None",
    "new": "return float(np.mean(vals)) if vals else 0.0",
    "expect": "A9: an arm the TAU/4 row empties is not usable in it -- TAG INDETERMINATE (tau4-emptied:B); OPERANT (tau4-emptied:B, then the pair tau4-emptied:A+B); the primary row decides both"
  },
  {
    "id": "m07",
    "file": "scripts/s_analyze.py",
    "old": "return self.complete[arm] and self.finite[arm] and not self.paused[arm] and not self.emptied.get(arm)",
    "new": "return self.complete[arm] and not self.paused[arm] and not self.emptied.get(arm)",
    "expect": "core (held 20), A8 in PIN-n-20's form: a non-finite operant read leaves its session no Δ̄ and its arm not usable -- OPERANT INDETERMINATE (nonfinite:A), TAG and CALIBRATION decided, A not usable in the inputs"
  },
  {
    "id": "m08",
    "file": "scripts/s_analyze.py",
    "old": "out += [f\"tau4-emptied:{a}+{b}\" for a, b in RULE_PAIRS[rule] if (a, b) in self.pair_emptied]",
    "new": "out = sorted(out + [f\"tau4-emptied:{a}+{b}\" for a, b in RULE_PAIRS[rule] if (a, b) in self.pair_emptied])",
    "expect": "G1: [causes] -- the pauses first, then each arm's own reasons in the schema's arm order (TAG and OPERANT: pause:P_A, nonfinite:B, incomplete:R_A); CALIBRATION and TOLD decided with none"
  },
  {
    "id": "m09",
    "file": "scripts/s_analyze.py",
    "old": "if tau4 and had[(a, d)] and not have[(a, d)]:",
    "new": "if tau4 and not have[(a, d)]:",
    "expect": "CORE-TAU4-ABSENT: A9: an arm with no session in the primary row (B absent) is not emptied by the TAU/4 row; also V-TAU4-CAP (the row's causes)"
  },
  {
    "id": "m10",
    "file": "scripts/s_analyze.py",
    "old": "return e.mean > ceiling and e.excludes0()",
    "new": "return e.mean >= ceiling and e.excludes0()",
    "expect": "A6 (held 5) at its bars: above the ceiling strictly, the interval off 0"
  },
  {
    "id": "m11",
    "file": "scripts/s_analyze.py",
    "old": "if cab.lo > 0.0 and cab.mean > lam_ab:",
    "new": "if cab.lo > 0.0 and cab.mean >= lam_ab:",
    "expect": "§2.4 / G2 (held 6): the increment's classes and INC0's sub-cases at their bars"
  },
  {
    "id": "m12",
    "file": "scripts/s_analyze.py",
    "old": "need(within, f\"C_AB = ",
    "new": "need(True or within, f\"C_AB = ",
    "expect": "G2: the fourth configuration STOPs, either side"
  },
  {
    "id": "m13",
    "file": "scripts/s_analyze.py",
    "old": "return \"INSTRUMENTAL\" if a_cert else \"UNRESOLVED\"",
    "new": "return \"INSTRUMENTAL\" if b_cert else \"UNRESOLVED\"",
    "expect": "§5 OPERANT grid (held 7): INC+, A yes, B no -> INSTRUMENTAL"
  },
  {
    "id": "m14",
    "file": "scripts/s_analyze.py",
    "old": "if m_told.mean < -E and m_told.excludes0():",
    "new": "if m_told.mean < -E and m_told.excludes0() and m_told.hi >= DEAD_BAR:",
    "expect": "§5 TOLD (held 8, its DEAD triple literal) in n:142's order at its bars (REVERSE before DEAD; DEAD's bound strict)"
  },
  {
    "id": "m15",
    "file": "scripts/s_analyze.py",
    "old": "if m_told.hi < DEAD_BAR:",
    "new": "if m_told.hi <= DEAD_BAR:",
    "expect": "§5 TOLD (held 8, its DEAD triple literal) in n:142's order at its bars (REVERSE before DEAD; DEAD's bound strict)"
  },
  {
    "id": "m16",
    "file": "scripts/s_analyze.py",
    "old": "return \"CALIBRATED\" if c.mean > 0.0 and c.excludes0() else \"UNCALIBRATED\"",
    "new": "return \"CALIBRATED\" if c.excludes0() else \"UNCALIBRATED\"",
    "expect": "§5 CALIBRATION (held 9) at its bars: c > 0 with the interval off 0"
  },
  {
    "id": "m17",
    "file": "scripts/s_analyze.py",
    "old": "ok = calibration == \"CALIBRATED\" and gread in (\"PASS\", \"AT-CEILING\") and told == \"PASS\"",
    "new": "ok = calibration == \"CALIBRATED\" and gread in (\"PASS\",) and told == \"PASS\"",
    "expect": "§5 the label (held 10): answered iff CALIBRATED, G-READ-s PASS or AT-CEILING and TOLD PASS; only TAG-ONLY and NEITHER"
  },
  {
    "id": "m18",
    "file": "scripts/s_analyze.py",
    "old": "L = max(abs(float(np.mean(_vals(_means(vals, \"R_A\", d)))))",
    "new": "L = min(abs(float(np.mean(_vals(_means(vals, \"R_A\", d)))))",
    "expect": "core (held 13): the floors -- L the largest random direction's, P P_A's, and their increments (A5)"
  },
  {
    "id": "m19",
    "file": "scripts/s_analyze.py",
    "old": "est[\"C_AB\"] = mean_est(_paired(A, B), \"s-boot|AB\")",
    "new": "est[\"C_AB\"] = mean_est(_paired(A, B), \"s-boot|A\")",
    "expect": "CORE-STREAMS: A3 / §4's streams: on varied values each estimate is its own stream's bootstrap (C_AB s-boot|AB)"
  },
  {
    "id": "m20",
    "file": "scripts/s_analyze.py",
    "old": "est[\"m_told\"] = mean_est(_vals(_means(vals, \"D\", NO_DIRECTION)), \"s-boot|D\", PCT98)",
    "new": "est[\"m_told\"] = mean_est(_vals(_means(vals, \"D\", NO_DIRECTION)), \"s-boot|D\")",
    "expect": "core (held 14): c = C − Cs = 0.2; m_told = 2.0 at 98%; E = |mean Ds| = 0.2; m_told/Δ̄_A = 2"
  },
  {
    "id": "m21",
    "file": "scripts/s_analyze.py",
    "old": "E = abs(float(np.mean(_vals(_means(vals, \"Ds\", NO_DIRECTION)))))",
    "new": "E = float(np.mean(_vals(_means(vals, \"Ds\", NO_DIRECTION))))",
    "expect": "CORE-ABS: A5 and E at their signs (held 14's abs): Ds at -0.2 gives E 0.2"
  },
  {
    "id": "m22",
    "file": "scripts/s_analyze.py",
    "old": "return V_UNCALIBRATED if labelled else A2_UNCALIBRATED",
    "new": "return V_UNCALIBRATED",
    "expect": "GQ2 (a): the clause 'concluded, not answered' in CALIBRATION's sentence iff not CALIBRATED and OPERANT labelled"
  },
  {
    "id": "m23",
    "file": "scripts/s_analyze.py",
    "old": "s = base.replace(FMT_UNSHOWN, A9_BUT.replace(\"[failing]\", failing_text(gread, told)))",
    "new": "s = base",
    "expect": "GQ3 (a): 'unshown' iff concluded and not CALIBRATED; 'but [failing]' iff concluded under CALIBRATED"
  },
  {
    "id": "m24",
    "file": "scripts/s_analyze.py",
    "old": "return s.replace(CAB_SLOT, INC0_CLAUSE[inc0])",
    "new": "return s.replace(CAB_SLOT, INC0_CLAUSE[\"iii\"])",
    "expect": "note 3: exactly the sub-case's clause in TAG-ONLY's and NEITHER's sentences, never §5's TAG-ONLY clause"
  },
  {
    "id": "m25",
    "file": "scripts/s_analyze.py",
    "old": "for t in TOLD_STATES for r in GREAD_STATES] + [NOT_RUN]",
    "new": "for t in TOLD_STATES for r in GREAD_STATES]",
    "expect": "G-ANL-s: 648 tuples and NOT-RUN, 649, each once"
  },
  {
    "id": "m26",
    "file": "scripts/s_analyze.py",
    "old": "if nl < 0:",
    "new": "if nl < -1:",
    "expect": "RD-REFUSE: R2/R3: each of the reader's 23 refusals fires on its case (exit 2) (a cut line)"
  },
  {
    "id": "m27",
    "file": "scripts/s_analyze.py",
    "old": "if a in S.CAPTURE_ARMS:",
    "new": "if a in (\"A\",):",
    "expect": "RD-LOAD: R2: the run order's first two units load (capture arrays, A's and R_A's)"
  },
  {
    "id": "m28",
    "file": "scripts/s_analyze.py",
    "old": "raise AnlRefusal(f\"REFUSED: {len(extra)} file(s) beside the records that no s name accounts for\")",
    "new": "pass",
    "expect": "RD-REFUSE: R2/R3: each of the reader's 23 refusals fires on its case (exit 2) (an unaccounted file)"
  },
  {
    "id": "m29",
    "file": "scripts/s_analyze.py",
    "old": "raise AnlRefusal(\"REFUSED: the records end on half a read pair\")",
    "new": "pass",
    "expect": "RD-REFUSE: R2/R3: each of the reader's 23 refusals fires on its case (exit 2) (half a pair)"
  },
  {
    "id": "m30",
    "file": "scripts/s_analyze.py",
    "old": "if len(closed) < last_unit:",
    "new": "if len(closed) < last_unit - 1:",
    "expect": "RD-REFUSE: R2/R3: each of the reader's 23 refusals fires on its case (exit 2) (a unit unclosed)"
  },
  {
    "id": "m31",
    "file": "scripts/s_analyze.py",
    "old": "if it2[:-1] != it:",
    "new": "if len(it2) != len(it) + 1:",
    "expect": "RD-CROSS: R3: the cross-record laws, each broken once on a copy of the records (an itinerary)"
  },
  {
    "id": "m32",
    "file": "scripts/s_analyze.py",
    "old": "want = None if m is None else m[\"pick\"]",
    "new": "want = None",
    "expect": "RD-CROSS: R3: the cross-record laws (a yoke's turns after its reads 1 and 2)"
  },
  {
    "id": "m33",
    "file": "scripts/s_analyze.py",
    "old": "if not r[\"finite\"] or (f is not None and not f[\"finite\"]):",
    "new": "if not r[\"finite\"]:",
    "expect": "R4: each record-borne kind fires at its read -- the first kind the pause's, the rest also-fired in the schema's order, a pair one call at its first firing record, the scope its unit's arms; counters per record"
  },
  {
    "id": "m34",
    "file": "scripts/s_analyze.py",
    "old": "if tile[\"reads\"] >= S.TILE:",
    "new": "if tile[\"reads\"] > S.TILE:",
    "expect": "R4: a tile of 160 reads fires the binomial at its last read (20 of 160 above TAU), the batch its tile, the scope its unit's arms with the batch's, counted once; the tail not evaluated unless asked"
  },
  {
    "id": "m35",
    "file": "scripts/s_analyze.py",
    "old": "call = records[i:i + 2] if r[\"kind\"] in PAIR_FIRST else records[i:i + 1]",
    "new": "call = records[i:i + 1]",
    "expect": "R4: each record-borne kind fires at its read -- the first kind the pause's, the rest also-fired in the schema's order, a pair one call at its first firing record, the scope its unit's arms; counters per record"
  },
  {
    "id": "m36",
    "file": "scripts/s_analyze.py",
    "old": "tail_batch = evaluate(None) if tail and tile[\"reads\"] else None",
    "new": "tail_batch = evaluate(None) if tile[\"reads\"] else None",
    "expect": "R4: a tile of 160 reads fires the binomial at its last read (20 of 160 above TAU), the batch its tile, the scope its unit's arms with the batch's, counted once; the tail not evaluated unless asked"
  },
  {
    "id": "m37",
    "file": "scripts/s_analyze.py",
    "old": "if cap[\"hit\"] != (cap[\"cap_ms\"] is not None and used >= cap[\"cap_ms\"]):",
    "new": "if cap[\"hit\"] != (cap[\"cap_ms\"] is not None and used > cap[\"cap_ms\"]):",
    "expect": "RP-BOUND: R5: a report whose tail pause stands ... ruled, at CAP with the cap spent, it is bound with no problem"
  },
  {
    "id": "m38",
    "file": "scripts/s_analyze.py",
    "old": "for q in pauses if q[\"kind\"] in RECORD_BORNE and not q[\"tail\"]]",
    "new": "for q in pauses if q[\"kind\"] in RECORD_BORNE]",
    "expect": "RP-BOUND: R5: a report whose tail pause stands is s-report-v1's and bound to its records, with no problem"
  },
  {
    "id": "m39",
    "file": "scripts/s_analyze.py",
    "old": "if (end == \"PAUSE\") != bool(standing):",
    "new": "if end == \"PAUSE\" and not standing:",
    "expect": "RP-MUTATIONS: R5: each of 25 bounds, broken once, is found (COMPLETE with a pause standing)"
  },
  {
    "id": "m40",
    "file": "scripts/s_analyze.py",
    "old": "ok = li == m if (q[\"kind\"] == \"rendering\" or q[\"tail\"]) else last_call <= li <= m - 1",
    "new": "ok = li <= m if (q[\"kind\"] == \"rendering\" or q[\"tail\"]) else last_call <= li <= m - 1",
    "expect": "RP-MUTATIONS: R5: each of 25 bounds, broken once, is found (a standing pause before the end)"
  },
  {
    "id": "m41",
    "file": "scripts/s_analyze.py",
    "old": "if end == \"COMPLETE\" and (m != total or len(camp.closed_units) != len(S.run_order())):",
    "new": "if end == \"COMPLETE\" and m != total:",
    "expect": "RP-MUTATIONS: R5: each of 25 bounds, broken once, is found (COMPLETE with a unit unclosed)"
  },
  {
    "id": "m42",
    "file": "scripts/s_analyze.py",
    "old": "return {a for q in rep[\"pauses\"] if q[\"ruling_sha256\"] is None for a in q[\"scope\"]}",
    "new": "return {a for q in rep[\"pauses\"] if q[\"ruling_sha256\"] is not None for a in q[\"scope\"]}",
    "expect": "RP-BOUND: R5: a report whose tail pause stands ... the arms it holds are A and B, and none once it is ruled"
  },
  {
    "id": "m43",
    "file": "scripts/s_analyze.py",
    "old": "return v is None or (isinstance(v, float) and math.isfinite(v) and 0.0 <= v <= 1.0)",
    "new": "return v is None or (isinstance(v, float) and math.isfinite(v) and 0.0 <= v)",
    "expect": "G4: each of 15 malformed artifacts is refused by its form (keys, schema, stage, state, a median out of [0, 1], not finite, a string or an integer, the campaign block's shas, records, band, per_layer)"
  },
  {
    "id": "m44",
    "file": "scripts/s_analyze.py",
    "old": "if set(c[\"captures_sha256\"]) != caps:",
    "new": "if not set(c[\"captures_sha256\"]) <= caps:",
    "expect": "IN-GREAD-BIND: G4: each of 11 bindings, broken once, is found (a capture missing)"
  },
  {
    "id": "m45",
    "file": "scripts/s_analyze.py",
    "old": "or f\"`{value}`\" in text",
    "new": "or value in text",
    "expect": "PIN-n-26's form: the lock says 'lock: LOCK-s v1.0' in a whole line and names this analyzer's sha256 as a whole line or between backticks; a line with more, a prefix or a word is not"
  },
  {
    "id": "m46",
    "file": "scripts/s_analyze.py",
    "old": "if not (isinstance(rec[\"words\"], str) and rec[\"words\"].strip()):",
    "new": "if not (isinstance(rec[\"words\"], str) and rec[\"words\"]):",
    "expect": "G5: the PI's stop record in s-pi-stop-v1's form, naming the report it stops, passes; each of 9 malformed ones is refused (keys, schema, unit, the date's form and day, the words, another report)"
  },
  {
    "id": "m47",
    "file": "scripts/s_analyze.py",
    "old": "elif isinstance(cause, str) and cause.startswith(\"clock:\") and date <= D_S:",
    "new": "elif isinstance(cause, str) and cause.startswith(\"clock:\") and date < D_S:",
    "expect": "PIN-n-21's form: a Clock cause dated D_s itself (2026-12-31, inclusive) is refused, the day after is not; a no-arm cause is not a Clock cause"
  },
  {
    "id": "m48",
    "file": "scripts/s_analyze.py",
    "old": "rates.append(sum(pk != lr for pk, lr in pairs) / len(pairs))",
    "new": "rates.append(sum(pk == lr for pk, lr in pairs) / len(pairs))",
    "expect": "the secondary on the full campaign, descriptive: (a) Δm by read, (b) the pick shares, (c) the alternation rate 106/1440, (d) by last role and retention tercile (every retention 8), (e) the restricted reads, (f) P_A's common mode, (g) each random direction's level, increment and slope"
  },
  {
    "id": "m49",
    "file": "scripts/s_analyze.py",
    "old": "indent=1, sort_keys=True, ensure_ascii=False, allow_nan=False)",
    "new": "indent=1, sort_keys=True, ensure_ascii=False, allow_nan=True)",
    "expect": "committed_problems: none over no path, one for a path never committed; json_text STOPs on a non-finite number"
  },
  {
    "id": "m50",
    "file": "scripts/s_analyze.py",
    "old": "if path.exists() and path.read_bytes() != text.encode(\"utf-8\"):",
    "new": "if False and path.exists() and path.read_bytes() != text.encode(\"utf-8\"):",
    "expect": "write-once: a rerun finds both outputs identical; where one stands with other bytes the run is refused before either is written (the secondary, removed, is not rewritten)"
  },
  {
    "id": "m51",
    "file": "scripts/s_analyze.py",
    "old": "rec[\"cause\"].startswith(\"clock:\")):",
    "new": "rec[\"cause\"].startswith(\"\")):",
    "expect": "not-run: refused (exit 2) on a no-arm cause (verdicts derives those), an unreadable record, other bytes where its output stands, and beside VERDICTS; nothing written by a refused run"
  },
  {
    "id": "m52",
    "file": "scripts/s_analyze.py",
    "old": "for x in [lock] + [y for y in inputs if y is not None]:",
    "new": "for x in [lock]:",
    "expect": "CMD-VERDICTS-PRECHECK: verdicts' refusals before any read (O1): the report, the artifact or the stop record (each in turn) outside the repository"
  },
  {
    "id": "m53",
    "file": "scripts/s_analyze.py",
    "old": "if d == root or root in d.parents:",
    "new": "if d == root:",
    "expect": "CMD-VERDICTS-PRECHECK: verdicts' refusals before any read (O1): a --out inside the repository"
  },
  {
    "id": "m54",
    "file": "scripts/s_analyze.py",
    "old": "if pi_stop is None:",
    "new": "if False:",
    "expect": "G5: a report ending in PAUSE (the last read non-finite, its pause standing, its unit unclosed) is refused without the PI's stop record and analyzed with it: R_A and R_B held -- TAG INDETERMINATE (pause:R_A), OPERANT (pause:R_A, pause:R_B, nonfinite:R_B); CALIBRATION and TOLD decided"
  },
  {
    "id": "m55",
    "file": "scripts/s_analyze.py",
    "old": "if lock_sha != ident[\"lock_sha256\"]:",
    "new": "if False:",
    "expect": "verdicts refuses (exit 2) before the campaign is read, on each of 9: a date, the report's form, a stop record beside a report not ending in PAUSE or naming another, another stage, another package, a lock not the identity's, not saying it is LOCK-s v1.0, not naming this analyzer; nothing written"
  },
  {
    "id": "m56",
    "file": "scripts/s_analyze.py",
    "old": "cause = {\"CAP\": \"no-arm:cap\", \"PAUSE\": \"no-arm:pi-stop\"}[end]",
    "new": "cause = {\"CAP\": \"no-arm:pi-stop\", \"PAUSE\": \"no-arm:cap\"}[end]",
    "expect": "PIN-n-24 in s's terms: a CAP with no arm complete is NOT-RUN no-arm:cap, derived from the report (no G-READ-s artifact read), A.11's sentence in all four, bound to the report and the lock"
  },
  {
    "id": "m57",
    "file": "scripts/s_analyze.py",
    "old": "need(g == art[\"state\"], f\"G-READ-s's artifact says",
    "new": "need(True or g == art[\"state\"], f\"G-READ-s's artifact says",
    "expect": "G4: an artifact whose state its medians do not give (PASS with none obtained) STOPs (exit 4)"
  },
  {
    "id": "m58",
    "file": "scripts/s_analyze.py",
    "old": "o4 = core(camp.records, paused=paused, tau4=True)",
    "new": "o4 = core(camp.records, paused=paused)",
    "expect": "V-TAU4-CAP: A9 at CAP: the TAU/4 row drops A's 16 re-computed read-2 pairs, moving Δ̄_A and C_AB"
  },
  {
    "id": "m59",
    "file": "scripts/s_analyze.py",
    "old": "one_outcome(out_dir, \"VERDICTS\")",
    "new": "pass",
    "expect": "one outcome: VERDICTS are refused (exit 2) beside a NOT-RUN output, nothing written"
  },
  {
    "id": "m60",
    "file": "scripts/s_analyze.py",
    "old": "code, msg, out_dir = verdicts_precheck(a.out, a.lock, (a.report, a.gread, a.pi_stop), a.campaign)",
    "new": "code, msg, out_dir = verdicts_precheck(a.out, a.lock, (), a.campaign)",
    "expect": "CMD-MAIN: main(): each command reaches its precheck with its own arguments (verdicts' report outside the repository)"
  },
  {
    "id": "m61",
    "file": "scripts/s_analyze.py",
    "old": "if end in (\"COMPLETE\", \"CAP\") and mon[\"tail_batch\"] is not None and not any(",
    "new": "if False and end in (\"COMPLETE\", \"CAP\") and mon[\"tail_batch\"] is not None and not any(",
    "expect": "RP-MUTATIONS: R5: each of 25 bounds, broken once, is found (a tail fire with no tail pause)"
  },
  {
    "id": "m62",
    "file": "scripts/s_analyze.py",
    "old": "q[\"tail\"] and q[\"launch_index\"] == m and q[\"ruling_sha256\"] is not None for q in pauses):",
    "new": "q[\"tail\"] and q[\"launch_index\"] == m and q[\"ruling_sha256\"] is None for q in pauses):",
    "expect": "RP-BOUND: R5: ... ruled, at CAP with the cap spent, it is bound with no problem"
  },
  {
    "id": "m63",
    "file": "scripts/s_analyze.py",
    "old": "sess.setdefault((r[\"arm\"], r[\"direction_id\"], r[\"session\"]), {})[r[\"read_index\"]] = r",
    "new": "r[\"counted\"] and sess.setdefault((r[\"arm\"], r[\"direction_id\"], r[\"session\"]), {}).update({r[\"read_index\"]: r})",
    "expect": "RD-CROSS: R3: the cross-record laws (a yoke's turn after its read 1, its read-1 itinerary and zones)"
  },
  {
    "id": "m64",
    "file": "scripts/s_analyze.py",
    "old": "if art[\"band_median_auc\"] is not None and \"A\" not in steered:",
    "new": "if False:",
    "expect": "IN-GREAD-BIND: G4: each of 11 bindings, broken once, is found (a median with no steered read of A's)"
  },
  {
    "id": "m65",
    "file": "scripts/s_analyze.py",
    "old": "if art[\"comparator_max\"] is not None and \"R_A\" not in steered:",
    "new": "if False:",
    "expect": "IN-GREAD-BIND: G4: each of 11 bindings (a median with no steered read of R_A's); also V-GREAD-REFUSE"
  },
  {
    "id": "m66",
    "file": "scripts/s_analyze.py",
    "old": "left = [n for n in names if n in torn]",
    "new": "left = []",
    "expect": "RD-REFUSE: R2/R3: each of the reader's 23 refusals fires on its case (exit 2) (a torn write)"
  },
  {
    "id": "m67",
    "file": "scripts/s_analyze.py",
    "old": "odd = [n for n in names if (cdir / n).is_symlink() or not (cdir / n).is_file()]",
    "new": "odd = []",
    "expect": "RD-REFUSE: R2/R3: each of the reader's 23 refusals fires on its case (exit 2) (a name not a regular file)"
  },
  {
    "id": "m68",
    "file": "scripts/s_analyze.py",
    "old": "if any((had[(a, d)] & had[(b, d)]) and not (have[(a, d)] & have[(b, d)]) for d in S.directions_of(a)):",
    "new": "if any(not (have[(a, d)] & have[(b, d)]) for d in S.directions_of(a)):",
    "expect": "CORE-TAU4-ABSENT: A9: ... no tau4-emptied cause, no pair emptied"
  },
  {
    "id": "m69",
    "file": "scripts/s_analyze.py",
    "old": "    except AnlStop as e:\n        print(str(e), file=sys.stderr)\n        return 4\n    print(f\"G-ANL-s: PASS:",
    "new": "    print(f\"G-ANL-s: PASS:",
    "expect": "CMD-GANL-RUN: ganl's run, its battery stubbed (an artifact holding a non-finite number STOPs, exit 4)"
  },
  {
    "id": "m70",
    "file": "scripts/s_analyze.py",
    "old": "share if n >= SECONDARY_FLOOR else None",
    "new": "share if n > SECONDARY_FLOOR else None",
    "expect": "V-SECONDARY-EDGES: the secondary's edges ((e) a share at n = 20)"
  },
  {
    "id": "m71",
    "file": "scripts/s_analyze.py",
    "old": "for _z, r, v in rows if r <= q1]),",
    "new": "for _z, r, v in rows if r < q1]),",
    "expect": "V-SECONDARY-EDGES: the secondary's edges ((d) each tie in the lower tercile)"
  },
  {
    "id": "m72",
    "file": "scripts/s_analyze.py",
    "old": "neg = sum(1 for r in camp.records if r[\"sign\"] < 0 or r[\"dose_value\"] < 0.0)",
    "new": "neg = sum(1 for r in camp.records if r[\"sign\"] < 0 and r[\"dose_value\"] < 0.0)",
    "expect": "V-EXPOSURE-NEG: exposure: a record on the negative side STOPs, a negative sign or a negative dose each alone"
  },
  {
    "id": "m73",
    "file": "scripts/s_analyze.py",
    "old": "code, msg, out_dir = not_run_precheck(a.out)",
    "new": "code, msg, out_dir = not_run_precheck(None)",
    "expect": "CMD-MAIN: main(): each command reaches its precheck with its own arguments (not-run's --out)"
  },
  {
    "id": "m74",
    "file": "scripts/s_analyze.py",
    "old": "arms = set(tile[\"arms\"]) | ({at_arm} if at_arm else set())",
    "new": "arms = set(tile[\"arms\"])",
    "expect": "MON-AT-ARM: R4: a tile whose last read carries no re-computation (D's) fires at that read, its arm in the batch"
  },
  {
    "id": "m75",
    "file": "scripts/s_analyze.py",
    "old": "return GanlPlan(0, None, \"\", True, REPO / GANL_REL)",
    "new": "return GanlPlan(0, None, \"\", True, None)",
    "expect": "CMD-OF-RECORD: of record (no --out), with nothing uncommitted, each command's destination (ganl's)"
  },
  {
    "id": "m76",
    "file": "scripts/s_analyze.py",
    "old": "CODE_FORMS_SHA256 = \"59df45a4",
    "new": "CODE_FORMS_SHA256 = \"59df45a5",
    "expect": "forms: CODE_FORMS pinned by digest (CODE_FORMS_SHA256, n's form), each form distinct"
  },
  {
    "id": "m77",
    "file": "scripts/s_analyze.py",
    "old": "A3_TAG = \"INDETERMINATE: the tag is not evaluated ([causes])\"",
    "new": "A3_TAG = \"INDETERMINATE: the tag was not evaluated ([causes])\"",
    "expect": "forms: CODE_FORMS pinned by digest (a change to any form fails the battery); also the sentences that carry A.3's tag form"
  },
  {
    "id": "m78",
    "file": "scripts/s_analyze.py",
    "old": "for r in recs if r is not None and r[\"pick\"] is not None]",
    "new": "for r in recs if r is not None]",
    "expect": "V-SECONDARY-EDGES: the secondary's edges ((c) no pick of record: no rate)"
  }
]
````

The checker's output on b2 (`check_mutants.sh`; no interpreter but `jq`) (79 lines):

````text
m01 ok line 139
m02 ok line 156
m03 ok line 165
m04 ok line 167
m05 ok line 213
m06 ok line 236
m07 ok line 254
m08 ok line 269
m09 ok line 306
m10 ok line 331
m11 ok line 337
m12 ok line 343
m13 ok line 351
m14 ok line 364
m15 ok line 368
m16 ok line 374
m17 ok line 382
m18 ok line 403
m19 ok line 420
m20 ok line 425
m21 ok line 426
m22 ok line 584
m23 ok line 626
m24 ok line 630
m25 ok line 652
m26 ok line 1368
m27 ok line 1406
m28 ok line 1415
m29 ok line 1443
m30 ok line 1462
m31 ok line 1503
m32 ok line 1510
m33 ok line 1560
m34 ok line 1580
m35 ok line 1593
m36 ok line 1607
m37 ok line 1714
m38 ok line 1723
m39 ok line 1756
m40 ok line 1761
m41 ok line 1765
m42 ok line 1778
m43 ok line 1791
m44 ok line 1832
m45 ok line 1850
m46 ok line 1885
m47 ok line 1909
m48 ok line 2076
m49 ok line 2186
m50 ok line 2213
m51 ok line 2285
m52 ok line 2384
m53 ok line 2400
m54 ok line 2444
m55 ok line 2469
m56 ok line 2483
m57 ok line 2503
m58 ok line 2508
m59 ok line 2534
m60 ok line 4301
m61 ok line 1769
m62 ok line 1770
m63 ok line 1492
m64 ok line 1841
m65 ok line 1843
m66 ok line 1409
m67 ok line 1416
m68 ok line 311
m69 ok line 2358
m70 ok line 2109
m71 ok line 2095
m72 ok line 1963
m73 ok line 4286
m74 ok line 1551
m75 ok line 2329
m76 ok line 555
m77 ok line 497
m78 ok line 2074
checked 78 mutants (+ m00); battery lines 771-1249 and 2549-4254; ALL OK
````

## 7. The checker's fixtures

Before window 2, with no interpreter but `jq`, `check_mutants.sh` was run on three fixture lists, with a failing
fixture for each per-mutant condition it tests (each list opens with m00 and has unique ids, so the two list-level
checks are never made to fail):

- `kit2/fx/fixtures.json`: `ok`, `count=0`, `count>1`, in the battery, `old=new`, an `ok` across two lines, an
  `ok` after the battery, the wrong file and an empty `old`. Its m03 was meant to test `count>1`, but the string
  it names occurs once, in b1 and in b2. The checker's `ok` for it is right; the fixture was wrong.
- `kit2/fx/fixtures2.json`: `count>1` again, on a string that occurs 14 times on 13 lines.
- `kit2/fx/fixtures3.json`: each edge of section 6's battery range, inside and outside it.

The first two lists were also run on the checker's first draft, against b1, before its three edits. Those runs are
not shown. The call below ran all three lists on the checker as frozen (`f3b4c8fe…4739`), against b2. Each FAIL in
it is a fixture's expected FAIL, and each list's exit 1 follows from them.

**The three lists on the checker as frozen, against b2.** The command:

````bash
cd <scratch>/s/sbuild/ganl/kit2 && bash check_mutants.sh fx/fixtures3.json ../b2/scripts/s_analyze.py; echo "exit $?"; echo ----; bash check_mutants.sh fx/fixtures.json ../b2/scripts/s_analyze.py; echo "exit $?"; echo ----; bash check_mutants.sh fx/fixtures2.json ../b2/scripts/s_analyze.py; echo "exit $?"
````

Printed (the last line is the app's):

````text
m01 ok line 767
m02 FAIL line 771: in-battery-6;
m03 FAIL line 936: in-battery-6;
m04 FAIL line 1246: in-battery-6;
m05 ok line 1250
m06 ok line 1252
checked 6 mutants (+ m00); battery lines 771-1249 and 2549-4254; PROBLEMS
exit 1
----
m01 ok line 2540
m02 FAIL line 0: count=0;
m03 ok line 2236
m04 FAIL line 3675: in-battery-11;
m05 FAIL line 2218: old=new;
m06 ok line 2218
m07 ok line 4316
m08 FAIL line 2540: file;
m09 FAIL line 0: empty-old;
checked 9 mutants (+ m00); battery lines 771-1249 and 2549-4254; PROBLEMS
exit 1
----
m03 FAIL line 1372: count=14;
checked 1 mutants (+ m00); battery lines 771-1249 and 2549-4254; PROBLEMS
exit 1
Shell cwd was reset to <repo>
````

`kit2/fx/fixtures.json`, whole (72 lines):

````json
[
  {
    "id": "m00",
    "file": null,
    "old": null,
    "new": null,
    "expect": "null"
  },
  {
    "id": "m01",
    "file": "scripts/s_analyze.py",
    "old": "def verdicts_line(res: Mapping) -> str:",
    "new": "X",
    "expect": "ok"
  },
  {
    "id": "m02",
    "file": "scripts/s_analyze.py",
    "old": "zzz_not_there_anywhere",
    "new": "X",
    "expect": "count=0"
  },
  {
    "id": "m03",
    "file": "scripts/s_analyze.py",
    "old": "    return probs\n",
    "new": "X",
    "expect": "count>1"
  },
  {
    "id": "m04",
    "file": "scripts/s_analyze.py",
    "old": "def _bt_put(path: Path, obj: Any) -> Path:",
    "new": "X",
    "expect": "in-battery"
  },
  {
    "id": "m05",
    "file": "scripts/s_analyze.py",
    "old": "def analyzer_sha256() -> str:",
    "new": "def analyzer_sha256() -> str:",
    "expect": "old=new"
  },
  {
    "id": "m06",
    "file": "scripts/s_analyze.py",
    "old": "def analyzer_sha256() -> str:\n    return _sha(Path(__file__).read_bytes())",
    "new": "X",
    "expect": "ok multi-line"
  },
  {
    "id": "m07",
    "file": "scripts/s_analyze.py",
    "old": "    ap.print_usage(sys.stderr)\n    return 2",
    "new": "X",
    "expect": "ok in 12"
  },
  {
    "id": "m08",
    "file": "scripts/other.py",
    "old": "def verdicts_line(res: Mapping) -> str:",
    "new": "X",
    "expect": "file"
  },
  {
    "id": "m09",
    "file": "scripts/s_analyze.py",
    "old": "",
    "new": "X",
    "expect": "empty-old"
  }
]
````

`kit2/fx/fixtures2.json`, whole (16 lines):

````json
[
  {
    "id": "m00",
    "file": null,
    "old": null,
    "new": null,
    "expect": "null"
  },
  {
    "id": "m03",
    "file": "scripts/s_analyze.py",
    "old": "json.loads(",
    "new": "X",
    "expect": "count>1"
  }
]
````

`kit2/fx/fixtures3.json`, whole (15 lines):

````json
[
  {"id": "m00", "file": null, "old": "", "new": "", "expect": "null"},
  {"id": "m01", "file": "scripts/s_analyze.py", "old": "    return t, fill(sents, o)\n", "new": "    return t, None\n",
   "expect": "ok: the line before the section 6 banner block"},
  {"id": "m02", "file": "scripts/s_analyze.py", "old": "# 6. The battery, model-free", "new": "# 6. x",
   "expect": "in-battery-6: the banner line itself"},
  {"id": "m03", "file": "scripts/s_analyze.py", "old": "def _bt_spec(B: _Battery) -> dict:", "new": "def _bt_spec(B) -> dict:",
   "expect": "in-battery-6: inside section 6"},
  {"id": "m04", "file": "scripts/s_analyze.py", "old": "        \"worked for\"), s[\"7.1 OPERANT\"])", "new": "        \"x\"), s[\"7.1 OPERANT\"])",
   "expect": "in-battery-6: section 6's last code line"},
  {"id": "m05", "file": "scripts/s_analyze.py", "old": "# 7. The reader: a campaign's records", "new": "# 7. x",
   "expect": "ok: the section 7 banner line"},
  {"id": "m06", "file": "scripts/s_analyze.py", "old": "N_SCHEMA_REL = \"valence_core/n/schema.py\"", "new": "N_SCHEMA_REL = \"x\"",
   "expect": "ok: the first code line after the section 7 banner"}
]
````

