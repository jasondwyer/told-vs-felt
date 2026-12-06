# s package — commit R: the blind values-checks of the entry and its raws (code → design)

*n-build, assembled in scratch by `build_vcraw.sh` (no interpreter but `shasum`). The first blind values-check,
R1, ran on the drafts as frozen in `cw/r/vc/frozen_v1/`, whose manifest (`frozen_v1.sha256`, `f440fd25…84ac`)
names 10 files: commit R's RESULTS.md entry, its windows and review raws, and the seven tools that build, fill and
check them. The second, R2, ran after Code's dispositions of R1, on the files as frozen in `cw/r/vc/frozen_v2/`,
whose manifest (`frozen_v2.sha256`, `3aeed8ad…eca2`) names 20 files: the first freeze's ten as then changed (the
entry draft now under `parts/`), and ten more: this raw as then built; its head, Code's dispositions and R1's
report; the filled entry, the summary that fills it and the commit message; and the three tools that extract,
assemble and fill. R2 checked every change since the first freeze. Each subagent ran with no interpreter but
`shasum` and `jq`, and nothing ran on a model.*

Each report is as returned, byte for byte and unwrapped. Each subagent returned its report as text between two
marker lines; Code wrote each out from the session's transcript with `jq` (`cw/vc/extract_report.sh`), two ways
that agree byte for byte: the hand-back's plain report field, and its message, in which the app indents each line
of the subagent's text by two spaces (taken off with `sed`). Left out: the two marker lines and what lies outside
them. In R1's plain field, before the first marker, a note of the app's (the text matched a pattern it treats as
an envelope tag, and it stored each such tag with its `<` as `<\`) and a blank line; in R1's message, also the
app's sender line, the wrapper's opening tag and its hand-back note before the first marker, and the closing tag,
a blank line and a note of the app's after the last. In R2's message, the wrapper's opening tag and its hand-back
note before the first marker, and the closing tag after the last; R2's plain field holds nothing outside them.
The tag in R1's note is the one its item 11 quotes; it reads `<\task-notification>` in both fields and is kept
so. R2's report writes that stored form itself (its items 43 and 44), and no note of the app's precedes it.
Code's dispositions follow the reports.

## R1. Report `report_R_v1`, as returned

# s package — commit R: blind values-check (report v1)

Items: 61 (CONFIRMED 41, IMPRECISE 10, FAIL 3, NOT CHECKABLE 7); observations: 15.

Names (S-relative): F = `cw/r/vc/frozen_v1/`; E = `F/entry_s1.md`; W = `F/2026-12-06_s-r_windows.txt`;
V = `F/2026-12-06_s-r_review.md`. "J line N" is line N of the session's transcript. "The stretch" is Code's Bash
calls in J from kit9's report to the call that froze this draft (J line 140055): 347 calls. Masks were applied as
the raws' heads declare, by `sed`; comparisons by `cmp`, `diff -u` or `jq`; hashes by `shasum -a 256`, abbreviated
by `cut`; sums by `jq -n`.

## Items

### The manifest and the raws

1. The manifest (`cw/r/vc/frozen_v1.sha256`, 10 files). CONFIRMED. `shasum -a 256 -c` from inside F: 10 OK.
2. W §1, the files table (W:36-124, 87 rows): each sha256 and line count. CONFIRMED. `shasum -a 256` and `wc -l` of
   each named file, compared with its row by `cut`: 87 of 87 equal.
3. W §2, window 3 (W:128-1208): 37 blocks, with their labels' hashes and line counts. CONFIRMED. Each block cut by
   `sed -n`, its source (scratch file, `cw/r/x/` extract or `cw/msgs/` message) masked by `sed`, then `cmp`: 37 equal.
4. W §3, window 4 (W:1210-2442): 37 blocks. CONFIRMED. As item 3: 37 equal.
5. W §4, kit9's window (W:2444-3984): 43 blocks. CONFIRMED (W:3543's form is item 9). As item 3: 43 equal.
6. W §5-§7 (W:3986-8544): 25 blocks (steps files, harnesses, checkers, manifests, kit raws, the three
   `runs/summary.json` whole, the kill reading). CONFIRMED. 25 equal; the three `summary.json` lack a final newline
   (`tail -c1`) and are closed with one, as §6 says.
7. W's own counts: the tails (187, 118, 154 and 258 lines) and the messages' line counts. CONFIRMED (`wc -l`).
8. W's eight blocks of background tasks' output files (W:500-507, 877-884, 900-903, 1701-1707, 2100-2106,
   2123-2126, 3505-3511, 3561-3565). NOT CHECKABLE: their sources are the app's task files, outside §2's sources
   and J's allowed reads.
9. W:3543 (form): a tool result printed whole holds the coordinating session's title (a session name, quoted after
   `<session-id>`) and the app's `message_id`, a UUID, both unmasked (`grep -c`: the title once in W, one UUID on the
   line). FAIL. Fix: mask both in `build_windows.sh` (e.g. `<session-title>`, `<message-id>`) and add them to W's
   head among the masks.
10. V, every block (§1 V:23-1434, §2 V:1436-4037, §3 V:4039-4352, §4 V:4354-6744), with its label's hash and line
    count. CONFIRMED. As item 3; §3's kit8 -> kit9 diff equals `diff -u --label` of the two kits' drafts with the
    header times dropped; primitive.py and testing.py equal by `cmp`; the reviewed bytes' sha256s equal those of
    `kit8/review/as_reviewed/`.
11. V's end-notice labels, V:337 and V:1532 ("the text between the wrapper tags, which name the sender"), and V's
    head, V:10-11 ("The app's end notices are as they arrived."). IMPRECISE: the two lines dropped are the
    `<\task-notification>` tags, which name no sender. Fix V:337 to "### 1.3 The app's end notice (9 lines; the text
    between its task-notification tags):", V:1532 likewise with "2.3", and V:10-11 to "The app's end notices are as
    they arrived, shown without their two tag lines."
12. The extracts against J (§1.E): `cw/r/x/calls.jsonl` and `results.jsonl` (30 and 30), each equal as JSON to its
    record's `input` or `content`; `cw/r/x/notices/` (7), each equal to one record's notification text;
    `cw/msgs/*.raw.txt` (9, at §1.E's timestamps) and `*.sent.txt` (8, by first line), each equal to its record's
    field plus a final newline; `cw/r/rv/`'s two briefs, hand-backs and notices. CONFIRMED. (`cw/msgs/` also holds
    `k9check_push40.raw.txt`, not in §1.E's table; neither raw, builder nor E names it: `grep`, 0.)
13. The builders (`F/tools/build_windows.sh`, `build_review.sh`) and the other tools in `F/tools/` (`notices.sh`,
    `fill_raws.sh`, `len118.sh`, `scan.sh`, `wrap118.awk`), read, not run: each raw holds what its builder writes,
    and the heads' masks are the builders'. CONFIRMED (observations 2-5 and 15).
14. The raws' form: W's 302 fence lines and V's 50 balanced; no tab; outside fences no line over 118 characters
    (the brief's `awk`); hashes in prose in the two allowed forms; guard words only on W:791, 808, 2011, 2028, 3185
    and V:57, as declared; V's four clock-like strings (V:1159, 1163, 3449, 3453) are Python slices. CONFIRMED but
    for item 9.

### The entry

15. E:1-6, the head: the package moves `b2443156…86ab` -> `ae7b4132…be0a`; three windows; self-tests whole at 199,
    229 and 243; every mutant killed, the null mutant first; nothing on a model, the pod or the volume. CONFIRMED.
    The calls' outputs ("ALL PASS (199 of 199)", "(229 of 229)", "(243 of 243)"; "0 SURVIVED, 0 ERROR", m00 PASS
    first); `jq` over the 30 window calls: none names ssh, scp, rsync, the volume or the pod.
16. E:7-9, `c06500f` in full and its parent `c1617c4`. CONFIRMED (`git log --format`).
17. E:8-9, "on which the commit window was granted". NOT CHECKABLE: `cw/msgs/k9_close.raw.txt` l.16 asks for the
    commit window's request; no grant is among the sources.
18. E:11-19, the 12-03 routing, items 1-3. CONFIRMED: verbatim in
    `results/raw/2026-12-03_s-v4-and-ganl-answers_pi-routing.md`; `e76befcb…82e2` (shasum, cut); `10eebba`
    (`git log --format=%h -n 1 -- <path>`).
19. E:20-28, the 12-05 routing, items 1, 4 (its two `[...]` elisions), 5 and 7. CONFIRMED: verbatim in
    `results/raw/2026-12-05_s-ganl-commit-order-answers_pi-routing.md`; `6b9098a6…5680`; `c1617c4`.
20. E:29-37, the 12-06 routing, items 1, 2 and 6. CONFIRMED: verbatim in
    `results/raw/2026-12-06_s-ganl-C-1-answers_pi-routing.md`; `45951c14…b9b1`; `c06500f`.
21. E:38-39, the coordinating session's message. CONFIRMED: verbatim at `cw/msgs/k9_close.raw.txt` l.16
    (observation 14).
22. E:40-55, the two seat raws and two blocks. CONFIRMED: each full sha256 equals `shasum -a 256`; 82 and 21,147,
    388 and 29,460, 69 and 16,846, 285 and 23,205 by `wc -l` and `wc -c`; committed at `c1617c4`, `c1617c4`,
    `c06500f`, `c06500f` (`git log --format=%h -n 1 -- <path>`).
23. E:56-64, the files. CONFIRMED: `git ls-files valence_core/s`, 11 modules; for each of the six,
    `git rev-parse HEAD:<path>` = `git hash-object` of the working file = `git rev-parse f4cb744:<path>`; kit9's
    drafts' sha256s (cut) and lines; `diff` against the repository's: +18 -6, +116 -17, +128 -50, +103 -26,
    +405 -34, +5 -1 (lines beginning + or -, not +++ or ---).
24. E:66-67, the package sha256s "as the hashes step prints it". CONFIRMED: `ae7b4132…be0a` in full is line 1 of
    kit9's hashes output in call 28's extract and in W §4; `b2443156…86ab` is f4cb744's as RESULTS.md's BUILD entry
    gives it (observation 6).
25. E:69-78, kit7. CONFIRMED, at the level of identifiers and docstrings: the seat's 12-03 raw §1 items 3-5 are
    Q3-Q5; kit7's drafts hold `RERUN_KINDS` (schema.py:90), counted false (:364), `cross_process_equal` and
    `margin_absdiff` (:283), `GROUP_ORDER` as quoted (:87), `TILE = 160` (:54); in runner.py the re-run first in the
    check's call and append (:12, :359-361), four records (:450), `round5-mismatch` and `fidelity-ceiling` above C
    (:115-120), `per_arm` without re-runs and `cross_process` beside `checks` (:532-548), the tail at COMPLETE or
    CAP with an open tile (:518); 199 (W §2) and the BUILD's 171 (RESULTS.md).
26. E:79-84, kit8. CONFIRMED: the seat's 12-05 raw §3 (r3's notes) and §4 (four amendments); kit8's drafts hold
    `begin_invocation` (records.py:252-276: before any read, fsynced, `invocation`, `first_launch_index`,
    `resumed`; runner.py:504), the report's count (runner.py:552), N5's CAP refusal (runner.py:449-451),
    `tile_unit` (schema.py:631, :671), `s-read-v2` (schema.py:39), `s-report-v2` (runner.py:71); 229 (W §3);
    against kit7 +24 -3, +17 -3, +60 -4, +154 -24, primitive.py and testing.py equal by `cmp`.
27. E:85-93, kit9. CONFIRMED: the seat's 12-06 raw §1 (C-1) and §2 (k8's notes 4 and 5); schema.py:42, :597,
    :647-648 and runner.py:77, :237, :454-458 hold what E says; `StageInputs` has no cap field; 243 = 229 + 7 + 2 +
    2 + 3 by check name; against kit8 +8 -3, +17 -10, +1 -1 (a docstring line), +69 -16.
28. E:94 and E:97-107, window 3. CONFIRMED: PI date 2026-12-03 and `10eebba` (w3_grant, block v3); "checked 73
    mutants (+ m00); ALL OK"; "ALL PASS (199 of 199)", exit 0, 9 s; `04a3919f…5cdc` and 11 files; "73 KILLED, 0
    SURVIVED, 0 ERROR of 73", 532 s; by `jq` on `kit7/runs/summary.json`: 58, then 3 (m29 third; m46 and r05
    second), 9 crashes (the seven named, m19, m30), 3 others (m09, m18, m39); m31's slip (window 3's request l.119,
    w3_grant l.27, the report).
29. E:95-96, overlay7_1 "(the base's `valence_core/` and PROPOSAL-s v0.2 by `git archive`, kit7's six drafts over
    them)". FAIL: `kit7/steps.sh` l.3-4 and l.33-40 archive the base's `valence_core`, `data/s/pool` and
    `scripts/s_sessions.py`, then copy the drafts over `valence_core/s/`; no PROPOSAL-s. E's words are window 3's
    request on kit3's overlay (W:281), not kit7's (W:251). Fix: "(the base's `valence_core/`, `data/s/pool/` and
    `scripts/s_sessions.py` by `git archive`, kit7's six drafts over `valence_core/s/`):".
30. E:108-116, window 4. CONFIRMED but for item 31: PI date 2026-12-06 and `c1617c4` (w4_grant, the C-1 block);
    `overlay8_3`; "checked 102 mutants (+ m00); ALL OK"; "229 of 229", 9 s; `192fcf33…2cf1`; "102 KILLED, 0
    SURVIVED, 0 ERROR of 102", 792 s; 84, 6 and 12 by `jq` on `kit8/runs/summary.json`.
31. E:113-115, the 6 "in each window 3's first FAIL for the same mutant". IMPRECISE: r05's first FAIL in window 4
    is window 3's check re-worded ("the resume after the cap completes" in kit7's record, "the resume after a crash
    completes" in kit8's), as window 4's report says. Fix: "(m09, m18, m29, m39, m46, r05; r05's re-worded, its
    resume now a crash, not a cap);".
32. E:117-128, kit9's window. CONFIRMED: PI date 2026-12-06 and `c1617c4` (k9_grant); the steps' printed lines;
    `ae7b4132…be0a` and the closure's 11 files equal window 4's (`diff`); "175/175 …", 33 s; "107 KILLED, 0
    SURVIVED, 0 ERROR of 107", 843 s; by `jq`: 89 = 84 + 5 (c01-c05), 6 each window 4's killer, 12 crashes equal;
    102 carried = 88 + 5 (m04, m29, m35, m39, r16) + 9.
33. E:128-131, the nine that differ. IMPRECISE: by `jq` on kit8's and kit9's `runs/summary.json`, m27 (1 -> 4
    FAILs), m32 (1 -> 2), i13 (3 -> 4), i28 (3 -> 4) and i16 (2 -> 3) add FAILs in the record; m38 and r07 keep 3
    (m38's second FAIL has another message and its third is another check; r07's third, a crash, has another
    message); m13 (7 -> 9) and m31 (6 -> 7) add past the five kept. Fix: "9 differ, each read against kit9's
    changes: m27, m32, i13, i28 and i16, whose added FAILs are in the record; m38 and r07, with as many FAILs as in
    window 4, m38's second with another message and its third another check, r07's third, a crash, with another
    message; and m13 and m31, whose added FAILs lie past the five the pass keeps (argued from the code and the
    counts, not settled)."
34. E:132-137, the grant: item 6 of the 12-06 routing, PRECHECK PASS, (a)-(c) as given. CONFIRMED against
    `cw/msgs/k9_grant.raw.txt` l.4 and l.13-15 (observation 1).
35. E:137-141, the correction. IMPRECISE: `cw/msgs/k9_correction.raw.txt` l.3 reads "It ran no interpreter but
    shasum and jq", capital I; its other three quotes (l.3, l.5) and the tool differences (the kit's name, the
    docstring date, `mchk9`) are as E says. Fix: open the first quote "It ran no interpreter but shasum and jq"; the
    rest unchanged.
36. E:142-144, the window's form. CONFIRMED: steps 3 and 5 ran as foreground calls where kit9's request says
    "Background."; step 6 in the background; the guard loop (W:3444-3448): `pgrep`, no file, a check every 20 s, a
    stop at 2,400 s; the end notice "kit9 window ended, exit 0" (W:3537; `cw/msgs/k9_end.sent.txt`).
37. E:144-146, the two turn-end relays. NOT CHECKABLE: they precede the stretch §1.E opens; consistent with kit9's
    report §4 item 8.
38. E:147-156, the reviews. CONFIRMED against V: kit7's 0 defects, null predicted to pass, no survivor; D1 ruled
    (the seat's 12-05 raw §2), D2, D3, N1, O1-O3; the report file refused, the hand-back whole; k8's 0 defects, M-1
    on r24, 7 notes, C-1; kit9 unreviewed by the grant's (b).
39. E:157-174, the readings, N1 and N2. CONFIRMED: the seat's 12-05 raw §4 and 12-06 raw §4 headings; kit9's
    (1)-(7) as `kit9/request_k9.md` l.60-74; N1 and N2 as its l.167-176.
40. E:103-104, m19 and m30, "whose record shows the same crash" (the BUILD's kit4). NOT CHECKABLE: kit4's record is
    outside §2's sources.
41. W:2441, "No close-check message came for window 4". NOT CHECKABLE: an absence; the routing quote in the same
    sentence is verbatim (12-06 routing, item 5).
42. W:6-7, "commit A's raw points to them". NOT CHECKABLE: commit A is not yet made.
43. E:175-199, the two close lines. CONFIRMED: the brackets of items 1-10 (12-05) and 1-8 (12-06) and both PI lines
    verbatim in the routing raws; the sittings, hashes and commits as item 22; "Item 3 leaves b4 unchanged": the
    12-06 routing's item 3 is "[rule as raw §3]", and the seat's 12-06 raw §3 reads "No change to b4."
44. E:200-211, the two raws. CONFIRMED: `434acb98…8419`, 8,545 lines; `1b23f346…b814`, 6,745 lines (shasum, cut,
    `wc -l`); contents as listed (observation 8).
45. E:214-217, the masks. IMPRECISE: W does not drop diff header times (V does) and masks the time of day in its
    long listing (W:526-531); messages as received, hand-backs and V's end notices lose their two wrapper lines; a
    file lacking a final newline gains one (the builders' `received`, `notimes`, `body`). Fix: "Each raw was
    assembled in Code's scratch with no Python. Each masks the repository's root, Code's scratch, the session's
    temporary folder, the venv's folder, the home folder, the user's name in a long listing, the calls', tasks',
    sessions' and subagents' ids; the windows raw also masks the time of day in its long listing, and the review
    raw drops the file times from the diffs' header lines; messages as received, hand-backs and the review raw's
    end notices are shown without their two wrapper lines, and a file lacking a final newline is closed with one;
    nothing else in a copied file changes."
46. E:217-219, the guard-word lines. CONFIRMED: W:791, 808, 2011, 2028, 3185 (the adapter file in the hashes
    steps); V:57 (kit7's brief); the BUILD's raws: 5 such lines in its windows raw; in its review raw a brief's line
    (l.78) listing all five.
47. E:221-223, the list's frame. CONFIRMED where checkable: kit9's report §4 and the C-1 block's §6 hold earlier
    departures; commit A's and B's entries are not yet written.
48. E:224-226, departure 1, "read by `jq` and `sed -n`". IMPRECISE: `grep -n` also read the transcript (J lines
    136523, 136534, 136710, 136832, 136907, 136962, 136967, 136978, 137229) and `wc -l` counted it (J line 136345).
    Fix: "This session's transcript read by `jq`, `sed -n` and `grep -n`, its lines counted by `wc -l` (the window
    calls, …".
49. E:226-228, departure 1, "with masked commands, […] two outputs printed the transcript's own path". FAIL: seven
    outputs in the stretch print it, the home folder unmasked: five in the commands they list (J lines 136426,
    136517, 136651, 139340, 139389), one in a script's text (J line 137844), one in a brief's text (J line 139996).
    Fix: "with commands, timestamps holding clock times and sizes in tool output; seven outputs printed the
    transcript's own path, the home folder unmasked (five in the commands they listed, one in a script's text, one
    in a brief's text)."
50. E:228-229, departure 1, the extracts. IMPRECISE: three extracts hold transcript lines whole, each after its line
    number (`wc -l`; `cut -d: -f2- | jq -c type`): `cw/r/x/notice_hits.txt` 29, `cw/r/x/sendmsg_lines.txt` 484,
    `cw/r/rv/hits.txt` 39 (written at J lines 136832, 136907, 137229); `cw/msgs/post_k9_bash.tsv` holds 289
    commands. Fix: "The extracts are kept in Code's scratch: three hold transcript lines whole (29, 484 and 39), and
    one the 289 commands."
51. E:230-232, departure 2, the long listings. IMPRECISE: as stated for the transcript (J lines 136345, 139333), the
    two owner-column listings (J lines 136805, 136989) and the tasks folder (J line 136928); but five more calls
    list eleven scratch folders through `awk`: size and name (J lines 137301, 137668, 137688: 1, 1 and 4 folders),
    size, date and name (J line 137555: 4), date, time of day and name (J line 137789: 1). Fix: "… of the session's
    tasks folder (filtered by `awk` to size and name), and, in five more calls, of eleven scratch folders filtered by
    `awk`: to size and name (three calls), to size, date and name (one), and to date, time of day and name (one)."
52. E:233-234, departure 3. IMPRECISE: J line 136180 is the one `cd` into the memory folder; its `wc -l` and
    `grep -n -E` read one named memory file. Fix: "with `wc` and `grep` over one named memory file".
53. E:235-236, departure 4. CONFIRMED: `git show --name-status` at J lines 136271 (b6ea27f, 1641948, f4cb744) and
    136572 (c06500f, c1617c4, 10eebba); no ckpt or reports path in either output (`awk`, 0).
54. E:237-239, departure 5. CONFIRMED: J line 136539 (an unquoted `set -- $pair` under zsh: nine empty files,
    "<name> <date…>.raw.txt", 0 lines each); J line 136550 (`ls -1`, one `rm --` over a glob matching the nine,
    `ls -1`). The first listing shows the nine and the other file, the second the other file alone.
55. E:240-244, departure 6. CONFIRMED: `rm -f --` of W's earlier build before its rebuild (J line 137198); `rm -f`
    of a temporary file, in the call that appends `rm -rf "$X/tmp" && mkdir "$X/tmp"` to the r3x rebuild script and
    runs it once (J line 138249); `sed -i` turns that line into `mkdir -p` (J line 138264); `rm -f` of a wrap test's
    output (J line 138769); a `grep` whose pattern holds `rm`, refused by the app's safety check (J line 139409; its
    result, J line 139410, an error).
56. E:245-249, departure 7. CONFIRMED: J line 139477, two `grep -rl` in one call; its result (J line 139484) holds
    the first search's ten names, then the app's note that the call passed its 120 s timeout and went to the
    background; that task's output ends "[killed]" after the ten (read at J line 139566). The pruned finds: J line
    139498 (read at J line 139552: twelve masked paths and "277 ckpt or reports folders") and J line 139614 ("0
    under the build folder"). Raw (G)'s §1 item 4 is its l.17, which holds "Form note: prune anyway"; raw (G) is
    `results/raw/2026-11-28_held-notes-and-observations-classing_design-to-code_answers.md`. The `TaskStop` call is
    not a Bash record, so §1.E leaves it unread; the "[killed]" tail agrees with it.
57. E:250-251, departure 8. CONFIRMED: J line 137283, `sed -E` (masks only) over `cw/r/rv/k7_brief.txt` and
    `k8_brief.txt`, cut at 250 characters; its output's line 28 lists the five words; no Bash command in the stretch
    holds a guard word plain (`awk`, bracketed patterns: 0) (observation 10).
58. E:252-253, departure 9. CONFIRMED: J line 137174 (`git grep -c -i -E` with a bracketed pattern over
    `results/raw/2026-12-0*` and RESULTS.md: counts) and J line 137288 (the five bracketed words over the BUILD's two
    raws, counts; then the lines naming them in words) (observation 11).
59. E:254-255, committed by path; the home-folder count 0; nothing on a model, the pod or the volume. NOT CHECKABLE:
    at the commit, not yet made; no Bash command in the stretch names ssh, scp, rsync, the volume or the pod.
60. E:256-258, "Next". CONFIRMED: as the 12-06 routing's item 6, the seat's 12-05 raw (Q-5a (a)),
    `cw/msgs/k9_close.raw.txt` l.16, and `aabcb47`'s subject ("the two join-class merge cases in 5a's commit").
61. E's form. IMPRECISE: E:21 is 130 characters, a link between "(" and ")," and so not a line holding only a link
    (E:12, 118, and E:30, 112, have the same shape within the bar); every other line is at most 118 or a link alone
    (E:43, 46, 50, 53); no tab; the only `[[…]]` tokens are the three placeholders (E:212, E:220); no path, id, email
    or clock time; hex runs of 7 or 8 (ids, abbreviations), 40 (`c06500f` in full) and 64 (full sha256s). Fix: as
    E:42-45 do, put the link alone on E:21 and its hash and commit after it: "    - 2026-12-05" / "      [`…`](…)"
    / "      (`6b9098a6…5680`, at `c1617c4`), section S: …" (observation 15).

## Observations

1. E:133, "three terms for this entry": k9_grant introduces them as "Your three questions:" (l.12); (a) and (c) say
   what goes in R's entry, (b) does not. Suggest "with its answers to Code's three questions, two for this entry:".
2. W:10 and E:204, "by each call's id" / "by the call's id": the steps and the sent messages were so taken; the
   received messages by their enqueue timestamps, and the end notices by task id, then line number
   (`cw/r/x/notices.sh`).
3. `build_windows.sh`'s `<user>` mask replaces the user's name wherever whitespace bounds it, not only in a long
   listing (in W it occurs only in the listing, W:526-531); E and W's head say "in a long listing".
4. `build_windows.sh` sets NONL in `body()`, which runs inside `{ … } | awk` (a subshell), so its stdout line "files
   closed with a newline they lack:" prints " none" whatever happens; no raw line rests on it (W §6 states the three
   files itself). The run at J line 137205, before the pipe was added, printed the three.
5. Both builders call the live `cw/wrap118.awk`, not `F/tools/wrap118.awk`; the two are equal now (shasum), but a
   rebuild after an edit to the live copy would change silently.
6. `b2443156…86ab` (E:3, E:66) is printed by the BUILD's hashes step in `results/raw/2026-12-02_s-build_windows.txt`
   (l.2321, l.2329), not in this commit's W; a pointer would let a reader find it.
7. E:91 counts "the seat's `tailcap` case, 3", while reading (5) at E:163-164 calls its third check Code's addition.
   Suggest "the `tailcap` case, 3 (the seat's two and Code's third, reading (5))".
8. E:211, "the three mutation lists and their sources": kit9's source, `kit9/src/build_mutants.sh`, is in W §5, as
   V:4358 says.
9. With departure 1: the output at J line 136524 printed 40 transcript record heads, cut at 160 characters, holding
   the session's id 17 times; the item names timestamps and sizes but not this.
10. With departure 8: the output at J line 139996 printed a values-check brief whole (`ganl/ckit/vc/brief_D.md`),
    whose rule 4 lists the five guard words: a second print of that class.
11. With departure 9: four more `git grep` calls in the stretch, none with a guard-word pattern: J lines 137657,
    137728 and 137823 searched RESULTS.md and the whole of `results/raw/` (which holds 44 files named for the Q-F3
    unit, by `git ls-files`), and J line 139552 a glob of raws. Whether any read one the Q-F3 rule keeps out is the
    seat's to say.
12. With departure 7: J line 139465 ran one more recursive `grep -rl`, over the build folder, printing two names.
13. W:2064, "with the 40-minute stop": the Monitor's `timeout_ms` is 1,800,000 (30 min; the app: "expires in 30m"),
    shorter than its command's 2,380 s stop, so that stop could not print; the pass ended at 792 s.
14. E:34-39: the routing's item 6 ends "as the coordinating session's message of 2026-12-06 has them"; E:38 then
    quotes "The coordinating session's message of 2026-12-06, after kit9's window". By §1.E's table that message
    (`k9_close`) follows the routing (`routing_1206`), so it is not the one item 6 names, though a reader may take
    it so. Suggest "The coordinating session's close message on kit9's window, of the same day:".
15. `F/tools/len118.sh` l.7 marks as link-only a line with "(" before the link and any of ",;.)" after it, so its
    count passes E:21, which the brief's rule ("a line holding only a link") does not exempt (item 61).

## Commands run, by kind

- Hashes: `shasum -a 256` (with `-c` on the manifest, from inside F; once on `kit9/drafts.sha256` from `kit9/`,
  whose overlay-relative paths opened nothing), abbreviated by `cut`.
- The transcript, as §1.E allows: `/usr/bin/grep -n -F '<id>' J | cut -d: -f1`, then `sed -n` of those lines into
  `jq`; `jq` selections on `.type`, `.timestamp`, `.operation` and the `tool_use` blocks' `name`, `id` and `input`
  and the `tool_result` blocks' fields; for the departures, `jq -n` passes over the Bash inputs and results from
  kit9's report on, through `sed` masking the scratch root and the home folder, filtered by `awk`.
- Records and extracts: `jq` over `cw/r/x/`, `cw/msgs/`, `cw/r/rv/` and the kits' `runs/summary.json` and
  `mutants.json`; `jq -n` for every sum.
- Text, over named files only: `/usr/bin/grep`, `sed -n`, `awk`, `cut`, `tr`, `sort`, `uniq`, `wc`, `head`, `tail`,
  `fold`, `cmp`, `diff -u`, `cat`, `printf`, `echo`, `time`.
- Git, read-only: `git log --format` (ids, subjects), `git rev-parse <rev>:<path>`, `git hash-object`,
  `git ls-files` (names).
- Name-only `ls` of source folders in the scratch (no overlay folder); the Read tool on F's files, this brief,
  kit9's report and request, and the routing and seat raws.

## Departures

1. One transcript lookup (a per-line `sed -n` loop) passed the tool's 120 s limit; the app moved it to the
   background, its output in a task file of its own, which I did not open; I stopped it with `TaskStop` and redid
   the lookup in one pass.
2. One command was refused by the app's safety check (a nested command substitution; no removal in it); nothing in
   it ran; I re-sent it as a plain if/else.
3. I printed the first 200 characters of each of `cw/r/rv/hits.txt`'s 39 lines: 39 transcript record heads, beyond
   the fields §1.E allows.
4. I parsed the three whole-line extracts (`cw/r/x/notice_hits.txt`, `cw/r/x/sendmsg_lines.txt`,
   `cw/r/rv/hits.txt`) with `jq -c type`, printing only counts: transcript records read as whole objects.
Not departures: my tool output (never this report) showed clock times, ids, the user's name and the coordinating
session's title where J's fields and the scratch files hold them; I read `cw/wrap118.awk` (hash only; a tool the
builders call), raw (G) and the seat's 12-03 raw (cited by E), and `k9check_push40.raw.txt` (in `cw/msgs/`).

## R2. Report `report_R2_v1`, as returned

# s package — commit R: blind values-check R2, the changes since R1 (report v1)

Items: 55 (CONFIRMED 40, IMPRECISE 13, FAIL 1, NOT CHECKABLE 1); observations: 7. Brief sha256 `4ca6f1c5…3892`.

Names (S-relative): F1 = `cw/r/vc/frozen_v1/`, F2 = `cw/r/vc/frozen_v2/`. E = `F2/entry_final.md` (its lines
1–237 and 239–251 are `F2/parts/entry_s1.md`'s, and its lines from 267 that file's from 253); E1 = `F1/entry_s1.md`.
W, V and VC = F2's windows, review and values-check raws; D = `F2/vc/dispositions.md`; RP = `F2/vc/report_R_v1.md`
(R1's report); BW and BR = `F2/tools/build_windows.sh` and `build_review.sh`. "J line N" is line N of the session's
transcript. Masks by `sed`; comparisons by `cmp` or `diff`; hashes by `shasum -a 256`, cut by `cut`; sums by
`jq -n`. Hunks, every one read: E1 against `F2/parts/entry_s1.md` 20, W 5, V 7, BW 9, BR 6; the fill 3.

## Items

### The freezes and the tools

1. The manifests. CONFIRMED: `shasum -a 256 -c` from inside F1, 10 OK; from inside F2, 20 OK.
2. The seven tools, F1 against F2. CONFIRMED: `fill_raws.sh`, `len118.sh`, `notices.sh`, `scan.sh` and
   `wrap118.awk` equal (`cmp`); BW and BR changed (items 31–32). The live raws (`cw/r/out/`), parts
   (`cw/r/parts/`), values-check files (`cw/r/vc/`, `cw/r/vc/out/`), `cw/vc/`'s two tools and `cw/vc_fill.sh`
   equal F2's copies (`cmp`).

### The entry's changes (A), by E's lines

3. E:11–13, 20–22 and 29–31, the routing links (RP item 61). CONFIRMED: each link alone on its line, its hash and
   commit after it, as D:32–34 says; by the strict rule only E:21, 43, 46, 50 and 53 pass 118 characters (128,
   186, 126, 194, 128), each a link alone (`LC_ALL=C awk`). Each date line also gained a comma that RP's sketch
   lacks; D says "applied", not "as proposed" (item 48).
4. E:38–39 (observation 14). CONFIRMED: RP's wording verbatim; the quote is in `cw/msgs/k9_close.raw.txt`
   (l.16; `grep -c -F`, 1), the close message on kit9's window, of the same day.
5. E:66–67 (observation 6). CONFIRMED: `results/raw/2026-12-02_s-build_windows.txt` lines 2321 and 2329 print the
   BUILD's package sha256 that E abbreviates.
6. E:92–94 (observation 7). CONFIRMED: the seat's 12-06 raw (E:50's link), its l.18, gives the `tailcap` case two
   checks; the third is Code's, reading (5) (`kit9/request_k9.md` l.71–72); `kit9/drafts/valence_core/s/selftest.py`
   l.1042–1059 holds the three.
7. E:96–97 (RP item 29). CONFIRMED: RP's wording verbatim; `kit7/steps.sh` l.33 and l.40 archive the base's
   `valence_core`, `data/s/pool` and `scripts/s_sessions.py` and copy the drafts over `valence_core/s/`.
8. E:115–116 (RP item 31). CONFIRMED, in other words, as D:28 gives them: r05's first FAIL reads "the resume after
   the cap completes" in kit7's `runs/summary.json` and "the resume after a crash completes" in kit8's (`jq`).
9. E:119–120, kit9's overlays (Code's own reading under RP item 29, D:23–27). CONFIRMED: `kit9/steps.sh` l.4–9
   and l.54–67: `overlay9_1` in `overlay7_1`'s form; `overlay9a_1` the base's `valence_core/` and PROPOSAL-s v0.2
   by `git archive`, the drafts over `valence_core/s/`, and b4 as `scripts/s_analyze.py`.
10. E:132–135 (RP item 33). CONFIRMED: RP's wording verbatim; by `jq` over kit8's and kit9's `runs/summary.json`,
    m27 1→4, m32 1→2, i13 3→4, i28 3→4 and i16 2→3 FAILs; m38 and r07 3 each, as described; m13 7→9 and m31 6→7,
    their kept five differing only by the identity's form name.
11. E:137–145 (observation 1, RP item 35). CONFIRMED: `cw/msgs/k9_grant.raw.txt` l.12 "Your three questions:", (a)
    and (c) naming R's entry, (b) not; "It" as `cw/msgs/k9_correction.raw.txt` l.3 has it (RP's wording).
12. E:151–171, a new sub-bullet, "Kit9's report's §4, recorded here for the seat". FAIL: nothing accounts for it.
    No disposition answers it, and D's closing item (D:55–58), Code's own change after the check, does not name
    it; nor does the bullet's account of what changed after the check (E:264–265), so a reader takes it for
    checked by R1. Its content, against W:3916–3961 (the report's §4, as E says) and
    `cw/msgs/k9check_push40.raw.txt`: the quote verbatim (its l.12; `grep -c -F`, 1), "by tool (PASS)" (l.3);
    notes (1)–(9) a faithful paraphrase but for item 13 and observation 2. Fix: the wordings of items 40 and 51.
13. E:160–162, "the windows raw carries them scrubbed". IMPRECISE: "them" takes in the work file
    (`kit9/tmp/k8_norm.json`), which W does not carry (named once, W:3931, inside the report); W carries the two
    raws, masked (W:3228, `<venv>`; `runs/summary.json` whole in its §6). Fix: "(4) two of kit9's raws (the
    battery's INVOCATION line and `runs/summary.json`'s r16 entry) and one work file (not carried here) hold the
    user's name in a path, once each; the windows raw carries the two raws scrubbed, by window 4's method."
14. E:226 and E:233, the rebuilt raws. CONFIRMED: W `1f084e7b…e3d2`, 8,547 lines; V `27419e59…7a62`, 6,744 lines
    (`shasum`, `cut`, `wc -l`), as D:6–7 gives them.
15. E:228–232 (observation 2). CONFIRMED: the steps and the messages as sent by the call's id, and the messages as
    received at their timestamps, as RP observation 2 found; the end notices by the task's id (observation 4).
16. E:237 (observation 8). CONFIRMED: kit9's list is built by `kit9/src/build_mutants.sh`, whole in W §5, as
    V:4357 says.
17. E:240–251, the raws' bullet (RP item 45, item 9's masks, and Code's own sentence on E1's observation 4).
    IMPRECISE: "masks the venv's folder, the user's name and the time of day in its long listing" puts the
    venv's folder in the long listing; W's only `<venv>` outside its head is W:3228, the battery's INVOCATION
    line (`grep -n`). The rest holds: each head's masks (items 31–32); the wrapper and tag lines; the newline
    closing; the shortened forms only at W:1041, 2288 and 3707 and V:38, 40, 41, 57 and 108, W:1225 and V:1558
    naming the folder in prose; the guard-word lines W:793, 810, 2013, 2030 and 3187 and V:58. Fix: "The windows
    raw also masks the venv's folder (in the battery's INVOCATION line), the user's name and the time of day in its
    long listing, and the coordinating session's title and a message's id in one printed tool result;".
18. E:268–270, the departures' head. IMPRECISE: no disposition answers the change from E1's "no blind check has
    swept that stretch"; and R1 read the stretch's Bash calls and their results (RP l.6–7; RP item 56: the
    `TaskStop` call "is not a Bash record"), not all its calls. Fix: "those Code knows of, with the values-check's
    additions; that check read the stretch's Bash calls and their outputs, and no second blind check has, so this
    list claims no completeness;", with D's closing item naming the change (item 40).
19. E:271–278 (RP items 48–50, observation 9). CONFIRMED: RP's wordings verbatim; `grep -n` (e.g. J line 136523)
    and `wc -l` (J line 136345); J line 136524's 40 record heads, cut at 160, the session's id 17 times; the
    seven outputs printing the transcript's path (J lines 136426, 136517, 136651, 139340 and 139389 in their
    commands, 137844 in a script's text, 139996 in a brief's); `cw/r/x/notice_hits.txt` 29,
    `cw/r/x/sendmsg_lines.txt` 484 and `cw/r/rv/hits.txt` 39 whole lines, `cw/msgs/post_k9_bash.tsv` 289 commands.
20. E:280–284 (RP items 51 and 52). CONFIRMED: RP's wordings verbatim; J lines 137301, 137668 and 137688 (1, 1 and
    4 folders, size and name), 137555 (4, size, date and name) and 137789 (1, date, time of day and name); J line
    136180, one named memory file.
21. E:295–299 (observation 12). CONFIRMED: J line 139465, one `grep -rl` over the build folder, two names; J line
    139477, two searches, ten names, then the app's timeout note (J line 139484).
22. E:300–301 (observation 10). CONFIRMED: J lines 139995–139996, the brief printed whole (189 lines), its rule 4
    the one line listing the five words.
23. E:304–310 (observation 11), the tenth departure. CONFIRMED: J lines 137657 (one search), 137728 (one) and
    137823 (two), each a `git grep` over HEAD's RESULTS.md and `results/raw`, cut by `head`; their results (J
    lines 137664, 137729, 137824) and J line 139552's (`git grep -l` over a "(G)" glob; J line 139553) hold no
    line naming that unit (bracketed counts, 0); `git ls-files -- results/raw`: 1,186 files, 44 named for that
    unit, none whose name holds "(G)"; raw (G) l.20 holds form note (b) as E gives it.

### The raws' changes and their builders (A)

24. W:10–11 (observation 2; BW l.128–129). CONFIRMED, as item 15.
25. W:19–22 and W:3545 (RP item 9, observation 3). CONFIRMED: BW l.29–30 add `<session-title>` and `<message-id>`;
    W:3545 holds both; W holds neither the title nor a message's UUID (`grep -c`, 0 each); `<user>` only at
    W:528–533 and in the head (W:20).
26. W:22–23 and V:9, "(the first names the sending session)" and "(the first names the subagent)" (BW l.140–141,
    BR l.62). IMPRECISE: true (the opening wrapper line names the sender, the closing tag no one: `head -n 1` and
    `tail -n 1` of `cw/msgs/k9_grant.raw.txt`, `k9_close.raw.txt`, `cw/r/rv/k7_handback.txt` and
    `k8_handback.txt`), but no disposition answers it: D:19–20 calls V:9–12 "the head's sentence as proposed",
    and RP proposed V:10–11 only. Fix: D's closing item names it (item 40).
27. W:28–31, the "Not shown" note (BW l.146–149). IMPRECISE: true (`ganl/report_w3.md` declares no such calls;
    `ganl/report_w4.md` l.132 points to the C-1 block's §6, l.241–265 of
    `results/raw/2026-12-06_s-ganl_code-to-design_C-1-and-window-4.md`; kit9's at W:3916–3961), but no
    disposition answers it. Fix: D's closing item names it (item 40).
28. W:2066–2067 (observation 13; BW l.216). CONFIRMED: W:2072, the command's stop at 2,380 s; W:2078,
    `timeout_ms: 1800000`.
29. V:10–12 and V:64, 338, 1485 and 1533 (RP item 11). CONFIRMED: RP's wording with "the text" dropped, as D:19–22
    says (V:64 is 115 characters, 124 with it); the notices' dropped lines are their task-notification tags; BR
    l.46–49, 79–80 and 88–89.
30. V:1920 and V:2480, two diff labels each on one line (BR l.42, its "\nlines." joined). IMPRECISE: true (75 and
    79 characters), but no disposition answers it. Fix: D's closing item names it (item 40).
31. BW, nine hunks. CONFIRMED: F1's l.20 removed and l.33–35 and 285 (observation 4: the names go to standard
    error, which the brace group does not redirect, so W's bytes do not depend on them); l.28–30 (item 9);
    l.128–129 (observation 2); l.137–143 (item 9, observation 3, item 26); l.146–149 (item 27); l.216 (observation
    13). W:1–32 equal the heredoc (l.119–150); W's head lists the twelve kinds of mask mask() applies (l.22–30).
    Observation 1.
32. BR, six hunks. CONFIRMED: l.46–49, 79–80 and 88–89 (item 11); l.62–64 (item 11, item 26); l.42 (item 30).
    V:1–23 equal the heredoc (l.54–75) but for `wrap118.awk`'s wrap of l.64 (152 characters). Observation 5.

### The dispositions (B)

33. D:3–4, each finding re-checked at its source. NOT CHECKABLE: Code's calls after F1, which §1.G does not open.
34. D:5–9. CONFIRMED: E1 `87d7e90e…bc45`, 258 lines; F1's W `434acb98…8419`, 8,545 lines; F1's V
    `1b23f346…b814`, 6,745 lines; the rebuilt raws as item 14; outside the fences no line of W or V over 118
    characters and no tab (`awk`, `grep`); the guard-word lines as item 17 (the brief's bracketed pattern).
35. D:11–15, RP items 8, 17, 37, 40, 41, 42 and 59, no change. CONFIRMED: no hunk touches E1:8–9, 103–104,
    144–146 or 254–255, W:6–7 or 2441 (F1's), or the eight task-output blocks; the reasons are RP's; BW l.91 reads
    the task files from the session's temporary folder.
36. D:16–34, RP items 9, 11, 29, 31, 33, 35, 45, 48–52 and 61. CONFIRMED: each statement holds against its hunks
    (items 3, 7–11, 17, 19–20, 25 and 29); D:19–20's "as proposed (V lines 9–12)" is item 26's.
37. D, the findings' verdicts. IMPRECISE: D gives them for the NOT CHECKABLE group and items 9 and 29, but for
    none of the IMPRECISE items (11, 31, 33, 35, 45, 48, 50–52 and 61), nor for item 49, a FAIL inside "Items
    48–52". Fix: "**Items 48 and 50–52 (IMPRECISE) and 49 (FAIL):** applied as proposed (…)", and "(IMPRECISE)"
    after "Item 11", "Item 31", "Items 33 and 35", "Item 45" and "Item 61".
38. D:35–53, observations 1–15. CONFIRMED: each has a disposition; each "applied" is a hunk above (items 4–6, 11,
    15–16, 19, 21–25, 28 and 31); 5: the live `cw/wrap118.awk` equals F2's (`cmp`; departure 2); 15: `len118.sh`
    unchanged (`cmp`).
39. D:54, the check's four departures. CONFIRMED: RP's departures 1–4, carried at E:261–264.
40. D:55–58, Code's own change after the check. IMPRECISE: true as stated (E:246–248; item 17), but it is one of
    six; the others are items 12, 18, 26, 27 and 30. Fix: "- **After the check, Code's own:** (1) on values-check
    E1's observation 4 (commit A's), [D:55–58 as it stands]; (2) kit9's report's §4, recorded for the seat in the
    kit9 window bullet, as the coordinating session's message on its check of the report asked
    (`cw/msgs/k9check_push40.raw.txt` l.12); (3) the departures' head, re-worded for this check; (4) W's "Not
    shown" note (W lines 28–31); (5) both heads' notes that the first wrapper line names the sender (W lines
    22–23, V line 9); (6) two diff labels each on one line (`build_review.sh` l.42; V lines 1920 and 2480)."

### The values-check raw (C)

41. C.1, VC's structure. CONFIRMED: VC l.1–14 equal `F2/vc/head.md`; l.15 and l.17 blank; l.16 "## R1. Report
    `report_R_v1`, as returned"; l.18–308 equal RP; l.309 blank; l.310–367 equal D; 367 lines (`sed -n`, `cmp`).
42. C.2, the extraction. CONFIRMED: J line 142942 is of type "user"; the lines strictly between the first BEGINS
    and the last ENDS of `.origin.handbackReportText`, and of `.message.content` through `sed -E 's/^  //'`, each
    equal RP (`cmp`, by process substitution); RP 291 lines.
43. C.3, VC's head but "Left out". CONFIRMED: `frozen_v1.sha256` `f440fd25…84ac`, 10 files as named; the report
    byte for byte; the two ways agree, the message's 291 report lines each indented by two spaces; the app's note
    on the tags; `<\task-notification>` kept, once in each field (RP item 11's line). R1's conduct as RP states it.
44. C.3, "Left out: the lines before the first marker (a note of the app's …) and the two marker lines".
    IMPRECISE: the plain field has 2 lines before the first marker (the note, a blank line) and none after the
    last; the message has 5 before (the app's sender line, the wrapper's opening tag, its hand-back note, the
    indented note, an indented blank) and 3 after (the closing tag, a blank line, an app note). Fix: "Left out:
    the lines outside the two markers (in the plain field, a note of the app's: … `<\`, and a blank line; in the
    message, also the app's sender line, the wrapper's opening tag and its hand-back note before the first marker,
    and the closing tag, a blank line and an app note after the last) and the two marker lines."
45. C.4, the tools. CONFIRMED: `build_vcraw.sh` l.38–42 writes the head, "\n## R1. …\n\n", the report, "\n" and
    the dispositions, and asserts each part's place by `cmp` (l.43–55); `extract_report.sh` l.29–43 cuts strictly
    between the first BEGINS and the last ENDS, de-indents the message by `sed -E 's/^  //'`, compares the two by
    `cmp` and keeps the plain cut; `cw/vc/`'s copies equal F2's (`cmp`).

### The entry's values-check bullet (D)

46. The fill. IMPRECISE: `diff F2/parts/entry_s1.md E` shows the three fills — l.238 `e8833fef…dce0` (VC's
    sha256 by `shasum` and `cut`) and 367 (`wc -l`), and l.252 replaced by `F2/parts/vc_summary.md` whole
    (E:252–266, `diff`) — and a fourth change, an empty last line (301a316), which `vc_fill.sh` writes by design
    (l.5, l.29–33; l.25 the 8…4 form by `cut`, l.27 the whole line). Fix: end `F2/parts/entry_s1.md` with its
    blank line, so that the fill changes the placeholders alone; or add to D: "The fill also ends the entry with
    one blank line (`vc_fill.sh` l.29–33)."
47. E:252–258, the check's frame, counts and three FAILs. CONFIRMED: one subagent, 10 files; 61 items, CONFIRMED
    41, IMPRECISE 10, FAIL 3 and NOT CHECKABLE 7 (`awk` over RP's verdicts; `jq -n '41+10+3+7'`, 61); 15
    observations; the three FAILs as RP items 9, 29 and 49.
48. E:258–259, "seven as proposed". IMPRECISE: six (33, 35, 48, 50, 51 and 52) are RP's wordings verbatim; item 61
    D gives as "applied", its form given to all three routing lines, each date line with a comma RP's sketch
    lacks. Fix: "The ten IMPRECISE items applied, six as proposed, item 61 with its form given to all three
    routing lines, item 31 in other words, …".
49. E:259–260, "the NOT CHECKABLE items rest on this commit window, not yet made, or on files outside the check's
    sources". IMPRECISE: true of 17, 42 and 59 and of 8 and 40; item 37 rests on turns before the stretch, and
    item 41 on an absence (D:13–15). Fix: "the NOT CHECKABLE items rest on this commit window, not yet made (17,
    42, 59), on files outside the check's sources (8, 40), on turns before the stretch it read (37), or on an
    absence (41)."
50. E:260–264, the observations' dispositions and the check's departures. CONFIRMED: as D:35–54.
51. E:264–265, "After the check, … the raws' bullet gained its sentence on the shortened forms left as written".
    IMPRECISE: true, but one of item 40's six changes. Fix: "After the check, Code recorded kit9's report's §4 for
    the seat (the kit9 window's last sub-bullet), re-worded the departures' head, the windows raw's "Not shown"
    note and both raws' wrapper notes, put two of the review raw's labels on one line each, and, on commit A's
    values-check E1's observation 4, gave the raws' bullet its sentence on the shortened forms left as written."

### The commit message (E) and form (F)

52. `F2/parts/msg.txt`. CONFIRMED: 7 lines, the last the co-author line; ASCII only and no slash (`grep -c`, 0
    each); each claim matches E (the subject E:1–2; the kits, their topics and counts E:70–94; the hashes E:3; the
    window and `c06500f` in full E:5–9 and 38–39; the raws E:225–239; the rest E:267–315). The grant itself is
    not yet checkable, as RP item 17.
53. E's form. CONFIRMED: 316 lines; over 118 characters only item 3's five links; no tab; hashes in prose in the
    8…4 form (21) or in full (five sha256s and `c06500f`'s id); no local path, id, email, clock time or guard word
    (`grep -c`, the brief's bracketed pattern, 0).
54. The raws' changed lines and fences. CONFIRMED: W's 302 fence lines and V's 50 balanced; the changed lines at
    most 116 characters outside the fences; W:3545, a copied tool result inside a fence, 509 characters (552 in
    F1), as R1's brief read the rule (outside fences); no tab.
55. VC's head and dispositions. CONFIRMED: widest lines 114 and 115; no tab; six hashes, each 8…4; in the whole
    raw no local path (`/usr/bin/grep` twice, a program, in RP), id, email, clock time or guard word (`grep -c`, 0).

## Observations

1. BW l.102 still labels each message as received "the text between the cross-session-message tags, which name
   the sender" (six labels: W:329, 1161–1162, 1501, 2710, 2739 and 3967–3968), where W's head now says the first
   names the sending session. Suggest "the first naming the sender".
2. E:154–155, note (1)'s "the carried kills are 100", beside E:130's "Of the 102 carried kills": kit9's list
   carries 103 of kit8's entries, 101 equal (m00 and 100 mutants) and 2 changed, i15 and m38 (`jq` over the two
   `mutants.json`); note (1) counts the equal ones. Suggest "the kills whose entries equal kit8's are 100 (i15's
   and m38's changed), and all kept their first FAILs (…)".
3. E:237, "two of their sources": V holds four source files, two for each of kit7's and kit8's lists (V §4.1,
   §4.2, §4.4 and §4.5). Suggest "the three mutation lists and the sources of two (kit7's and kit8's `src/` files;
   kit9's, a script, is in the windows raw's §5)".
4. W:10–11 and E:230, "the end notices by the task's id": `notices.sh` takes each at a fixed J line number and
   asserts its task id once in it (l.14–15); RP observation 2 had "by task id, then line number".
5. BR's mask() (l.20–24) applies the venv and user expressions, which V's head does not list; they match nothing
   in V (`<venv>` 0, `<user>` 0), so V is as its head says.
6. E:151–153: the quoted message stands in no raw (its text and file name in W, V, RP and D: `grep -c`, 0), and it
   states no date: the next message in `cw/msgs/k9check_push40.raw.txt` (push #40) states 2026-12-06. W could
   carry it with the other messages as received. I checked the quote against that file only: §1.G opens no J
   record for it.
7. If this report joins VC, VC's head ("One blind values-check ran on the drafts as frozen in
   `cw/r/vc/frozen_v1/`"), E:238–239's hash and line count, E:252's "one subagent" and `msg.txt` l.5's "one blind
   values-check" change with it.

## Commands run, by kind

- Hashes: `shasum -a 256` (with `-c` from inside F1 and F2), abbreviated by `cut`.
- The transcript: `sed -n` of J line 142942 into `jq` (`.type` and the hand-back's two fields); for changed lines
  resting on them, the stretch's Bash inputs and results by `jq`, printed with the scratch root and the home folder
  masked; `/usr/bin/grep -n -F '<id>' J | cut -d: -f1` to find a call's result.
- Files: `cmp`, `diff`, `sed -n`, `LC_ALL=C awk`, `/usr/bin/grep`, `cut`, `tr`, `sort`, `uniq`, `wc -l`, `head`,
  `tail`, `cat -n`, `fold`, `od`, `printf`; `jq` over `cw/r/x/`, `cw/msgs/` and the kits' `runs/summary.json` and
  `mutants.json`; `jq -n` for sums.
- Git, read-only: `git ls-files -- results/raw`; `git rev-parse --short HEAD`.
- Name-only `ls` of source folders in scratch (F1 and F2 also with `-R`; no overlay folder listed); the Read tool
  on this brief, R1's brief, D, RP, E, BW, BR and `build_vcraw.sh`.

## Departures

1. `git rev-parse --short HEAD`, not among item 1's forms (`<rev>:<path>`).
2. `cmp` of the live `cw/wrap118.awk` against F2's copy, a file outside §2's sources (for D's observation 5).
3. One `/usr/bin/grep -rn -F` over `cw/msgs/`: a recursive search without the prune (a flat folder, no `ckpt` or
   `reports` in it).
Not departures: my tool output (never this report) showed ids, the user's name, the coordinating session's title,
a temporary path and clock times where J's fields and the scratch files hold them; no output passed the display
limit.

## Code's dispositions

### Report R1, the entry and its raws

Each finding was re-checked at its source before it was applied: the raws and their builders by reading, the
kits' files and records by `jq`, `cmp` and `diff`, the message files by `grep`, and, for what only it records, the
session's transcript (`jq`). The report's line numbers are the freeze's (E, the entry draft `87d7e90e…bc45`, 258
lines; W `434acb98…8419`, 8,545 lines; V `1b23f346…b814`, 6,745 lines); those below are the raws as rebuilt (W
`1f084e7b…e3d2`, 8,547 lines; V `27419e59…7a62`, 6,744 lines), and the entry's changes are named by its bullets.
Outside the fences no line of either raw passes 118 characters; neither holds a tab or a residue (`cw/scan.sh`),
and the guard-word lines are the declared six (W 793, 810, 2013, 2030 and 3187; V 58).

- **Items 8, 17, 37, 40, 41, 42 and 59 (NOT CHECKABLE):** no change. Item 8: the builder copies the eight output
  files from where the app wrote them, in the session's temporary folder, outside the check's sources; each
  block's label gives its count. Items 17, 42 and 59 rest on the commit window, not yet granted or made; item 37
  on turns before the stretch the check read; item 40 on kit4's record, outside its sources; item 41 is an
  absence, its quote confirmed.
- **Item 9 (FAIL):** applied: `build_windows.sh` masks the coordinating session's title (`<session-title>`) and a
  message's id (`<message-id>`), and W's head lists both (W lines 19–20). The printed tool result (W line 3545)
  holds both masks; W holds neither the title nor a message's id (`grep -c`, 0 each).
- **Item 11 (IMPRECISE):** applied, with "between its task-notification tags" in the two notices' labels (V lines
  338 and 1533) and the head's sentence as proposed (V lines 9–12). The two hand-backs' labels say "between the
  wrapper tags, the first naming the subagent" (V lines 64 and 1485); "the text" is dropped from all four, so that
  V's §1.2 label stays within 118 characters.
- **Item 29 (FAIL):** applied as proposed (the window 3 bullet). Code's own reading of `kit9/steps.sh` (its
  lines 4–9 and 54–67) found the same slip in the kit9 window bullet: `overlay9_1` holds the base's
  `valence_core/`, `data/s/pool/` and `scripts/s_sessions.py`, `overlay9a_1` the base's `valence_core/` and
  PROPOSAL-s v0.2 with b4 as `scripts/s_analyze.py`, each with kit9's drafts over `valence_core/s/`; the bullet
  now says so.
- **Item 31 (IMPRECISE):** applied, as "r05's re-worded, the resume now after a crash, not a cap" (the window 4
  bullet).
- **Items 33 and 35 (IMPRECISE):** applied as proposed (the kit9 window bullet; the grant's sub-bullet).
- **Item 45 (IMPRECISE):** applied, re-cast to the masks each raw's head lists, item 9's two among them (the raws'
  bullet).
- **Items 48 and 50–52 (IMPRECISE) and 49 (FAIL):** applied as proposed (items 48–50 in the first departure, 51 in
  the second, 52 in the third).
- **Item 61 (IMPRECISE):** applied: the 2026-12-05 routing raw's link is alone on its line, its hash and commit
  after it, and the 2026-12-03 and 2026-12-06 routing raws' lines take the same form. Read by the strict rule, no
  line of the entry passes 118 characters but the five that hold a link alone.
- **Observations:**
  - 1: applied: "with its answers to Code's three questions ((a) and (c) for this entry)"; the correction "left the
    answers unchanged".
  - 2: applied: W's head (W lines 10–11) and the raws' bullet say how each kind was taken.
  - 3: applied: W's head says the user's name occurs here only in the long listing's owner column (W lines
    20–21); the mask stays as it is.
  - 4: applied: the builder names each file it closes with a newline on standard error as it copies it (the three
    `summary.json`); the raw's bytes do not depend on it.
  - 5: no change: the live copy and the freeze's are equal (`cmp`); the next freeze takes the live copy.
  - 6: applied: a pointer to the BUILD's windows raw, its lines 2321 and 2329 (the files bullet).
  - 7: applied, as "the `tailcap` case, 3: the seat's two checks and Code's third, reading (5)" (the kit9 bullet).
  - 8: applied: "the three mutation lists and two of their sources (kit9's, a script, is in the windows raw's §5)".
  - 9, 10 and 12: applied, in the first, eighth and seventh departures.
  - 11: applied, as a departure of its own after the ninth, for the seat. The three calls' outputs were re-read
    from the transcript: none holds a line naming the unit (bracketed counts, 0). The fourth call's glob matches
    no tracked file (`git ls-files`, 0).
  - 13: applied: W's label names the Monitor's own 30-minute timeout as the shorter (W lines 2066–2067).
  - 14: applied as proposed (the authority's last sub-bullet).
  - 15: no change to the tool; the entry is read by the strict rule, as for item 61.
- **Departures:** the check's four, as its report gives them; the entry's values-check bullet carries them.
- **After the check, Code's own:** (1) on values-check E1's observation 4 (commit A's), the raws' bullet now says
  that the shortened forms of Code's scratch root that requests, briefs and reports wrote are left as written (W
  lines 1041, 2288 and 3707; V lines 38–57, kit7's brief, and 108, its reviewer's report), no raw changed, and W
  line 1225 and V line 1558 name the scratch folder in prose; (2) kit9's report's §4, recorded for the seat in the
  kit9 window bullet, as the coordinating session's message on its check of the report has it (that message whole
  in W since R2, after the close check); (3) the departures' head, re-worded for this check; (4) W's "Not shown"
  note (W lines 28–31); (5) both heads' notes that the first wrapper line names the sender (W lines 22–23, V line
  9); (6) two diff labels each on one line (`build_review.sh` line 42; V lines 1920 and 2480).

### Report R2, the changes since R1

Each finding was re-checked at its source before it was applied: the entry, the builders and the message files
by reading, the kits' records by `jq`, and the raws by `diff`. R2's line numbers are the second freeze's
(`cw/r/vc/frozen_v2/`: E, the filled entry `d666bcfc…6a32`, 316 lines; W and V as rebuilt after R1, above; VC,
this raw as then built, `e8833fef…dce0`, 367 lines). Rebuilt after this check: W, `596d2e83…11ea`, 8,563 lines,
its head's lines 11–12 and six labels re-worded in place and the coordinating session's message on its check of
kit9's report added after the close check (W lines 3988–4003), so that no line before 3988 moved; V is unchanged.
No blind check has read the changes below.

- **Item 33 (NOT CHECKABLE):** no change: a claim about Code's process.
- **Item 12 (FAIL):** applied, by items 40 and 51: R1's closing item and the values-checks' bullet name the kit9
  window bullet's record of kit9's report's §4 among Code's own changes after R1.
- **Items 13 and 17 (IMPRECISE):** applied as proposed (the kit9 window bullet's note 4; the raws' bullet).
- **Item 18 (IMPRECISE):** applied in other words, for two checks: "with that check's additions; it read the
  stretch's Bash calls and their outputs, and no second blind check has read them" (the departures' head); R1's
  closing item names the change (item 40).
- **Items 26, 27 and 30 (IMPRECISE):** applied as proposed: R1's closing item names each (item 40).
- **Item 37 (IMPRECISE):** applied as proposed: R1's section gives each item's verdict.
- **Item 40 (IMPRECISE):** applied in other words: the six changes, the second pointing to the coordinating
  session's message as W now carries it (observation 6), where the proposal pointed to Code's scratch file, with
  "has it" for "asked".
- **Item 44 (IMPRECISE):** applied in other words: this raw's head names what each extraction leaves out, for
  both reports.
- **Item 46 (IMPRECISE):** applied, its first form: the entry's draft ends with its blank line, so that the fill
  changes the three placeholders alone.
- **Items 48 and 49 (IMPRECISE):** applied as proposed (the values-checks' bullet).
- **Item 51 (IMPRECISE):** applied as proposed, with "After R1" for "After the check" (the values-checks' bullet).
- **Observations:**
  - 1: applied: each label of a message as received says "the first naming the sender" (W lines 329, 1161–1162,
    1501, 2710, 2739 and 3967–3968, and 3988–3989).
  - 2: applied as suggested (the kit9 window bullet's note 1).
  - 3: applied as suggested (the raws' bullet).
  - 4: applied in other words: "the end notices by line, each checked for its task's id" (W lines 10–12; the raws'
    bullet).
  - 5: no change: those two masks match nothing in V, so V is as its head says.
  - 6: applied: W carries the coordinating session's message on its check of kit9's report, as it arrived (W lines
    3988–4003); the kit9 window bullet and the raws' bullet say so.
  - 7: applied: this raw's head, the raws' bullet, the values-checks' bullet and the commit message name both
    checks.
- **After the check, Code's own:** R1's dispositions now open with a heading of their own, as R2's do.
- **Departures:** R2's three, as its report gives them; the values-checks' bullet carries them.
