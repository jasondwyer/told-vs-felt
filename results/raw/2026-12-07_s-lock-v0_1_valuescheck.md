# LOCK-s v0.1: the blind values-checks of the draft, the block and the rider window's raw (code → design)

*n-build, assembled in scratch by `lock/vc/build_vcraw_v2.sh` (no interpreter but `shasum`). Five blind
values-checks ran, each a subagent with no interpreter but `shasum` and `jq`; nothing ran on a model. L1-A (the
generated values and the form) and L1-B (the typed claims, the carry list and Code's readings) ran together on the
draft before the rider window, as frozen in `lock/vc/frozen_v1/`, whose manifest (`frozen_v1.sha256`,
`ae63ab9c…a6ed`) names 13 files: the draft (`7bbeb509…8880`, 1,234 lines; K18's draws and the planned sizes a
HOLE), the generator's five files, the two derivation scripts, the rider window's kit (four files) and its request.
L2-A (the draft's changes since, and Code's dispositions of L1) and L2-B (Code's block for the seat, and the rider
window's raw) ran together on everything since, as frozen in `lock/vc/frozen_v2/` (manifest `frozen_v2.sha256`,
`358888a1…37f3`, 39 files): the filled draft (`588987bf…699a`, 1,275 lines) with the generator's files, the
derivation scripts, the kit and the request; the window's folder (`W/raw`, eight files); the block as filled for L2
(its one HOLE L2's own counts), its source, its filler, Code's sweep of its transcript, its count of the tool
outputs that print the user's name, and the go message; the rider window's raw, its builder and the grant; the L1
reports, Code's dispositions, this raw's first builder and the reports' extractor; and the stand-in tests' two
scripts. L3 (every change since L2 in the draft, the block and the rider window's raw, and Code's dispositions of
L2) ran on what had changed, as frozen in `lock/vc/frozen_v3/` (manifest `frozen_v3.sha256`, `ab775a0d…e454`, 17
files), with `frozen_v2/` beside it as L2 had read it: the draft (`fc60841f…0303`, 1,281 lines) with the
generator's five files; the block as filled for L3 (its one bold HOLE L3's own counts), its source, its filler and
the HOLE's line; the rider window's raw (its v2) and its builder; L2's two reports and Code's dispositions; and two
new sources, the coordinating session's close check of the window and the run script of 5a's kit. The briefs, in
scratch: L1-A `cfca8778…5f09` (145 lines), L1-B `1a0f52b0…2d39` (116), L2-A `ec256ecc…7302` (123), L2-B
`45319d0a…6e6f` (130), L3 `aeea5b0c…48bc` (136). In the reports, "draft 1" is the draft as L1 read it and "draft
2" the draft as L2 read it; F1, F2 and F3 are the three frozen folders, `frozen_v1/` to `frozen_v3/` (L1's "F" is
F1). Every draft named is, in the draft's own words, Draft 1, the first draft for the seat's read, the name the
placed file carries.*

Each report is as returned, byte for byte and unwrapped. Each subagent returned its report as text between two
marker lines; Code wrote it out from the session's transcript with `jq` (`lock/vc/extract_report.sh`), two ways
that agree byte for byte: the hand-back's plain report field, and its message, in which the app indents each line
of the subagent's text by two spaces (taken off with `sed`). Left out, for each: the two marker lines and what lies
outside them: in the plain field, nothing, for any of the five (`lock/vc/outside.sh`); in the message, the app's
own lines around the subagent's text (an opening tag naming the subagent by its id, a line saying a hand-back
follows, the closing tag, and for L2-B and L3 a line before them and a note after). Code's dispositions follow the
reports: of L1's, made before L2, which checked them (two rewritten after L2 in L2-A's words, which L3 checked); of
L2's, made before L3, which checked them (six of those entries changed after L3, as V5 says); of L3's, after it,
unchecked. The draft placed for the seat is `665c9a5f…79fe`, 1,282 lines: the generator's output after L3's
dispositions, generated twice, byte for byte the same. Code's block and the rider window's raw, placed with it, are
likewise their versions after L3's dispositions.

## V1. Report `report_L1A`, as returned

# LOCK-s v0.1, draft 1: blind values-check L1-A (report v1)

38 items: 31 CONFIRMED, 7 IMPRECISE, 0 FAIL, 0 NOT CHECKABLE; 9 observations. Brief sha256 cfca8778…5f09.
Checked: F/draft.md (sha256 7bbeb509…8880, 1,234 lines) and F's tools, the 13 files of the frozen manifest
(frozen_v1.sha256, ae63ab9c…a6ed), against the repository at HEAD 87e8bcd.

## Items

1. The manifest (brief §1): `shasum -a 256 -c` from inside F. CONFIRMED: 13 of 13 OK, exit 0.
2. HEAD and tree: `git log --format=%H -n 1` printed the brief's full id of 87e8bcd; the bare porcelain status
   holds 34 lines, all `??`, and 0 others. CONFIRMED.
3. §1's table, rows 1–20 (draft 107–126: v2, rd6, rt6, c1, its routing, raw5, its routing, ans, its routing,
   bld, its routing, ref2, its routing, v4, pre, blk, blk6, ren, L, R): each path tracked (`git ls-files`
   prints it); its sha256 (`shasum -a 256 <`) equal in full; its `wc -l` equal; its commit equal to
   `git log --format=%h -n 1 -- <path>`; and `git hash-object` equal to `git rev-parse HEAD:<path>`.
   CONFIRMED, each row, every column. (20 rows, not 21: observation 1.)
4. §2's table (draft 137–142), six sha256s, each equal in full to its file; its third column: plans.jsonl =
   `PLANS_SHA256` (schema.py:49) and gpool.json's `outputs`; pool.jsonl and drop_list.json = their `outputs`
   entries; gpool.json = `GPOOL_SHA256` (:50); s_pool.py = `script_sha256`; v0.2 = `SPEC_SHA256` (:48).
   CONFIRMED, each (`shasum`, `jq`, `/usr/bin/grep -n` on schema.py).
5. The pins block's three sha256s (draft 146–148) against v0.2, plans.jsonl and gpool.json. CONFIRMED.
6. §3's table (draft 212–213): gvec.json's sha256 and directions_L32.npy's (by `shasum` only), equal in full;
   the npy's equals gvec's `files_sha256["directions_L32.npy"]`. CONFIRMED.
7. §7's table (draft 529–530): s_analyze.py, sha256, 4915 lines, 9e530fd; G-ANL-s.json, sha256, 250 lines,
   d38c004. CONFIRMED, each.
8. Draft 533, `code_forms_sha256` 6b9ef82e…698a: equal to the artifact's field and to `CODE_FORMS_SHA256`
   (s_analyze.py:582). CONFIRMED.
9. §9's ids of record (draft 820–822): MANIFEST.json, passages.jsonl, segments.json, each sha256 equal in
   full; each file's last commit 7d662bb (draft 816). CONFIRMED.
10. The 20 abbreviated sha256s, each against `cut -c1-8` … `cut -c61-64` of its file's sha256: draft 8 (rd6),
   10 (rt6), 29 (s_analyze.py, plans.jsonl, gpool.json: inside the seat's §3 block), 266 (m/keys.py), 836
   (selftest.py), 1228–1231 (schema.py, plans.py, session.py, runner.py, records.py, guard.py, selftest.py,
   s_sessions.py, s_pool.py, s_analyze.py, m/keys.py, n/schema.py, n/primitive.py). CONFIRMED, each. The
   draft's 63 full sha256s are items 3–9 and 21–23; none is unchecked.
11. Commits in prose: draft 777 (selftest.py 7d662bb), 888–889 (v0.2 26243fb, n/primitive.py 003ae7d,
   n/schema.py ef105f1), each by `git log --format=%h -n 1 -- <path>`; "both files are as they were at v0.2's
   commit": `git rev-parse 26243fb:<path>` equals `HEAD:<path>` for both; HEAD's id 87e8bcd (draft 11, 12
   twice, 69, 83, 84, 1228). CONFIRMED.
12. The 78 one-line blockquote quotations (every `>` line outside fences and outside item 14's blocks, the
   `basis` line 536 aside): each found character for character in its anchor's lines joined (each line's
   blanks trimmed, one space), first character on the anchor's first line, last on its last, once in the
   anchor and once in a window of three lines either side (`awk` index; the quote passed in the environment).
   Draft line and anchor: 22 v2:74; 35 rd6:71; 37 rd6:72; 42 rt6:12; 46 R:42–48; 153 ref2:48; 169 v2:42;
   219 L:697–698; 224 L:685–686; 241 v2:33; 243 v2:141; 271 v2:42; 277 v2:90; 297 ref2:48; 411 ans:17;
   415 raw5:35; 427 v2:54; 443 ans:14; 447 v2:46; 468 L:900–902; 481 ans:15; 485 ans:16; 489 ans:18;
   491 raw5:36; 496 L:1047; 503 raw5:23; 540 rd6:38; 557 v2:55; 561 v2:58; 565 v2:59; 569 v2:84;
   573 v2:86; 577 v2:94; 599 ans:39; 601 raw5:30; 603 c1:30; 618 ans:33; 620 ans:35; 624 rd6:39;
   660 raw5:37; 662 c1:25; 698 c1:18; 700 c1:19; 702 c1:20; 719 bld:35; 726 rd6:35; 728 rd6:36;
   730 rd6:37; 734 c1:26; 738 raw5:29; 742 bld:36; 749 raw5:27; 753 c1:34; 755 c1:35; 759 raw5:28;
   826 raw5:19; 830 bld:40; 832 bld:41; 834 bld:42; 839 ans:19; 845 bld:11; 860 bld:46; 864 v2:76;
   868 bld:37; 870 bld:38; 872 bld:39; 878 ref2:14; 880 ref2:15; 882 ref2:22; 884 ref2:68; 933 v2:125;
   937 v2:33; 945 ans:21; 1117 L:1234–1235; 1175 L:1135–1137; 1197 rd6:76; 1207 v2:80; 1218 v2:132.
   CONFIRMED, each. Five groups stand under one range anchor (c1:18–20, rd6:35–37, c1:34–35, bld:40–42,
   bld:37–39); each quotation in them is a whole line of its range, in order.
13. The 18 inline quotations in double quotes, same method: draft 1 "LOCK-s v0.1" (v0.2 §3, at v2:74; §3 is
   v2:66–87); 10 "Route as given" (rt6, no line: once in the file, at rt6:18); 39 the same (rt6:18); 273
   (v2:52); 441 (ans:14); 449 "(inherited)" (v2:74); 493–494 (Q5, ans:18); 506 (ans:17); 553 (v2:74); 732
   "LOCK-s v0.1 writes: …" (c1:26; the ellipsis stands for the sentence's rest); 740 (bld:36); 837 (ren:335);
   921 (v2:33); 926 (v2:132, the opening of its step 8); 947 (ans:12); 1167 (raw5:37 and c1:25, both); 1181
   (runner.py:159–160, first character on 159, last on 160); 1187 (ans:21). CONFIRMED, each.
14. The four `  > ` blocks: draft 26–31 = rd6:42–47; 546–551 = ans:37–42; 591–595 = ref2:16–20; 610–616 =
   ans:25–31. Every line carries the prefix (`  > `, or `  >` on a blank); with it removed, `cmp` of the
   `sed -n` ranges by process substitution: equal byte for byte. CONFIRMED, each.
15. The 31 fenced source blocks (of 35 fenced blocks; the other four, draft 327–330, 405–406, 422 and 1122,
   quote no source), each `cmp`-equal byte for byte to its anchor's lines: 145–148 schema.py:47–50;
   158–164 s_pool.py:43–49; 176–189 session.py:125–138; 197–203 s_pool.py:333–339; 249–261
   runner.py:205–217; 283–292 s_analyze.py:108–117; 304–312 plans.py:70–78; 316–320 schema.py:600–604;
   343–360 schema.py:82–99; 369–382 schema.py:67–80; 386–399 schema.py:574–587; 432–438
   schema.py:250–256; 456–463 schema.py:52–59; 473–476 schema.py:633–636; 511–520 runner.py:158–167;
   583–586 s_analyze.py:507–510; 629–634 s_analyze.py:304–309; 642–648 schema.py:39–45; 652–655
   runner.py:75–78; 667–674 schema.py:590–597; 680–693 schema.py:649–662; 707–714 runner.py:230–237;
   764–772 blk:197–205; 784–795 ren:538–549; 802–813 ren:353–364; 850–855 R:2384–2389; 892–903
   pr:109–120; 907–916 sch:547–556; 953–1110 v4:113–270; 1131–1136 s_analyze.py:2702–2707; 1140–1153
   s_analyze.py:2063–2076. CONFIRMED, each.
16. The `injections` block's anchor (block at draft 249–261): its bytes are runner.py:205–217 (item 15), but
   that anchor stands in the bullet before (draft 238), and the sentence introducing the block names other
   code: "`expected_alpha` (schema.py:259–260, through n's at sch:547–556, §11) is asserted for every
   direction at the stage's start (K16):" (draft 245–246). A reader takes the block for one of those.
   IMPRECISE. Proposed, draft 245–246: "`expected_alpha` (schema.py:259–260, through n's at sch:547–556,
   §11) is asserted for every direction at the stage's start (K16), in `injections` (runner.py:205–217):"
17. §3's random-direction table (draft 228–235): its 24 (direction, sha16) pairs, read down the first, second
   and third column pairs, equal gvec.json's `random_sha16` by `jq` in order, and L:702–708's 24 pairs in
   order (`cmp`, both). CONFIRMED.
18. gvec, by `jq`: `of_record.site` 32 = `LAYER` (schema.py:68) = draft 215; `of_record.R` 25.54500811131038
   = `R_OF_RECORD` (:72) = draft 215 and 374; `of_record.directions.valence` = `directions.sha16["32"].valence`
   = ba4da67fb717b5bb = `VALENCE_SHA16` (:73) = draft 216, 219, 375; `files_sha256["directions_L32.npy"]` =
   the file's sha256 = draft 213. CONFIRMED.
19. G-POOL, data/s/pool/gpool.json by `jq`: `status` PASS and `date` 2026-12-01 (draft 131); `outputs` (three)
   and `script_sha256` equal to the files' sha256s; `PLANS_SHA256`, `GPOOL_SHA256` and `SPEC_SHA256` equal
   to the files'; `versions.numpy` 2.5.1 (draft 334); `spec.sha256` v0.2's. CONFIRMED.
20. G-ANL-s, data/s/gates/G-ANL-s.json by `jq`: `verdict` PASS; `analyzer.sha256` = s_analyze.py's
   (a3708492…d593); `spec.sha256` = v0.2's; `code_forms_sha256` = `CODE_FORMS_SHA256`;
   `battery.checks_pass` 175 and `checks_total` 175 (and `battery.expected_checks` 175) = the analyzer's
   `EXPECTED_CHECKS = 175` (s_analyze.py:4808) = draft 532–533; `LOCK_LINE = "lock: LOCK-s v1.0"`
   (s_analyze.py:108) = draft 283 and 1125; `basis` = draft 536 byte for byte (`cmp`);
   `tuple_space.tuples` 649 = draft 554. CONFIRMED.
21. The package's digest (brief §1.E.1). m's PIN (valence_core/m/resume.py:328–350): over the folder's `*.py`,
   each "{rel path}\n{len}\n" then its bytes, the path relative to the repository, sorted by path; one
   sha256. F/derive/package.sh computes that form (C-order sort, `wc -c` count, `cat` bytes). Mine, typed
   afresh: the 11 files (`ls -A` lists nothing else; all tracked) through a `while read` loop over the
   `LC_ALL=C sort`ed glob, `printf` of path and `wc -c <` count, `cat <` bytes, into `shasum -a 256`:
   0fead8c7…4ad1, equal to draft 779, draft 802 and ren:353. CONFIRMED.
22. 5a's manifest (ren:538–549, 12 lines) and the closure (ren:354–364, 11 lines): each line's sha256 equal to
   its file at HEAD, every file hashed by redirection in a `while read -r h p` loop fed by `sed -n`, so no
   listed path reached a program's arguments; all 23 paths tracked (`git ls-files -- .` through
   `grep -F -x -f` on a process substitution). CONFIRMED.
23. The run order (brief §1.E.2). schema.py:82–163, with n's `RANDOM_IDS` (n/schema.py:283, rand_00 …
   rand_23): units by `GROUP_ORDER`, then direction, then session; `unit_id` is group|direction|session;
   `run_order_sha256` hashes `json.dumps` of the ids. F/derive/run_order.sh writes that byte string (", "
   between ids, each in double quotes, R direction-major). Mine, by one `jq -n -j` (the ids built from the
   order, `tojson` each, joined by ", ", bracketed) into `shasum`: 1,920 units (640 singles, 320 main pairs,
   960 R pairs), 36,220 bytes, ae70349b…e8e7, equal to draft 422 and the brief. Draft 417's 1,920 holds.
   CONFIRMED.
24. The template: `diff F/gen/lock.tmpl F/draft.md` gives 222 hunks, all changes: 36 replace one `{{B:id}}`
   line with exactly its block (items 14, 15 and 17, at the ranges checked there); 186 hold the other 231
   token lines, in each of which `awk` found the template's literal text around every token, unchanged and in
   order; the 315 values read one by one (sha256s, counts, commits, anchors, quotations, record values, HOLE
   texts). No other difference; no `{{` left; 802 − 36 + 468 = 1,234 lines. CONFIRMED.
25. §0's bullet, the tool's means (draft 69–70), "bash, awk, `jq` and `shasum`": gen.sh also runs git
   (`ls-files`, `log`, `status`), sed, grep, cut, sort and other text tools, and the two derive scripts.
   IMPRECISE. Proposed: "(`gen.sh`, Code's scratch: bash, awk, sed, `jq`, `shasum`, git and the shell's
   other text tools, no interpreter)".
26. The bullet's "every sha256, line count and commit" (draft 71–72): every sha256 (63 full, 20 abbreviated)
   and every line count is a token or block bytes (the template holds no literal hash), and the 27 file
   commits are tokens; HEAD's id 87e8bcd, at draft 11, 12 (twice), 69, 83, 84 and 1228, is typed (gen.sh
   asserts HEAD equal to its own literal). IMPRECISE. Proposed: "every sha256, line count and file's last
   commit, from the file's bytes at HEAD (each file tracked and clean there) and `git log` (HEAD's id typed,
   the tool asserting it);"
27. The bullet's "every quote" (draft 73–74): the tool places 82 quotations (the 78 blockquotes and the inline
   ones at draft 39, 273, 837 and 921), each with its start found once in the spec's line range and its
   anchor the lines where found; 14 inline quotations are typed (draft 1, 10, 441, 449, 493–494, 506, 553,
   732, 740, 926, 947, 1167, 1181, 1187), all correct (item 13). IMPRECISE. Proposed: "every blockquote and
   the inline quotations of rt6:18, v2:52, ren:335 and v2:33, each found once by the tool in the line range
   of its source, the anchor beside it being the lines where the tool found it (the other inline quotations
   are typed); and every block of lines, the file's bytes;"
28. The bullet's "every block of lines, the file's bytes" (draft 74): the 35 blocks come from blocks.spec by
   `awk` over the file's lines (the four blockquotes prefixed), the random table from gvec.json. CONFIRMED
   (items 14, 15, 17, 24).
29. The bullet's record values (draft 75–76), "each asserted equal to its pin in the code where one exists":
   gen.sh asserts gvec's site, R and valence sha16s and the npy entry; G-POOL's status, outputs, script and
   three pins; G-ANL-s's verdict, analyzer, spec and code forms. But it places `battery.checks_pass` and
   `checks_total` ("175 of 175", draft 533) without comparing them with `EXPECTED_CHECKS` (it greps the
   literal `EXPECTED_CHECKS = 175` apart), and two record fields are typed, not placed: G-POOL's
   `versions.numpy` (draft 334) and G-ANL-s's `tuple_space.tuples` with its PASS (draft 554). All equal the
   records (items 19–20). IMPRECISE. Proposed: add the two comparisons to gen.sh and place the two fields by
   `jq`; or write "the record values: gvec's, G-POOL's and G-ANL-s's fields (by `jq`), each asserted equal to
   its pin in the code where one exists (G-ANL-s's check counts placed as read; G-POOL's numpy version and
   G-ANL-s's tuple count typed);"
30. The bullet's derivations (draft 76–77), "each by a shell derivation, asserted equal to 5a's print and to
   the rider's": the package's digest is asserted equal to ren:353 only; the run order's sha256 to a literal
   in gen.sh (its line 164), and to the rider's print only after the rider window's after-check passes
   (gen.sh lines 168–170), which in draft 1 it has not. IMPRECISE. Proposed: "the package's digest in m's
   form by a shell derivation, asserted equal to 5a's print (ren:353); the run order's sha256 by a shell
   derivation, asserted equal to the value the tool declares and, once the rider window has run, to the
   rider's print (a HOLE here, §5);"
31. The bullet's manifest and closure (draft 77–78): gen.sh hashes ren:538–549 (12) and ren:354–364 (11)
   line by line at HEAD and asserts both counts. CONFIRMED (item 22).
32. The bullet's "K18's draws and the planned sizes, from the rider window's output (§4)" (draft 79): in
   draft 1 the tool placed HOLE texts (gen.sh lines 181–183); it fills them from the rider's output only
   after the window's after-check passes. IMPRECISE. Proposed: "K18's draws and the planned sizes: HOLEs in
   this draft, which the tool fills from the rider window's output once its after-check passes (§4, §5)."
33. Form: the widest line outside fences and `>` and `|` lines is 118 characters (draft 266; `LC_ALL=C awk`
   counting UTF-8 lead bytes, as the brief gives it); no tab; no two blank lines in a row outside fences; 70
   fence lines in 35 pairs, each opening a text-tagged fence; final newline; no trailing blank; no CR.
   CONFIRMED.
34. Hash forms in prose: 63 full sha256s and 20 abbreviations, all 8…4 (no other hex…hex form, no bare
   fragment of 8 to 63 hex); the 25 sha16s stand in their own full 16-hex form. CONFIRMED.
35. Residuals: no absolute local path, user or session name or id, agent, tool-call or task id, or email
   address (`/usr/bin/grep -E` over the draft); one H:M:S time form, inside the v2:125 quotation (draft 933;
   observation 4). CONFIRMED.
36. Guard words, by the bracketed and quoted pattern: 2 lines, draft 447 (the model family's name in the
   v2:46 quotation) and draft 806 (the adapter file's name in the closure block); content, allowed. CONFIRMED.
37. The rider's HOLEs: draft 323 and 327–330 (K18's draws: `fid_main`, `fid_R`, `fid_equal`, `numpy`), 402
   and 405–406 (the planned sizes: `planned per_arm`, `planned total`), 418 (the package's run-order print):
   each names the rider window as filler; F/kit/rider.py's eleven lines include each value (its lines 1, 3,
   4, 5, 8, 9 and 10: numpy, fid_main, fid_R, fid_equal, run_order_sha256, planned per_arm, planned total),
   and gen.sh's fill reads those very prefixes. Draft 97 defines the mark. CONFIRMED.
38. The step-8 HOLE (draft 721–723): `weights_sha256`, `cap_ms`, `backend_identifier` and `pod_id`, named as
   filled at step 8 in the campaign command's build (c1:19–20; bld:35); the rider prints none. CONFIRMED.

## Observations

1. The brief counts 21 rows in §1's table; it holds 20 (draft 107–126), all checked. None seems missing:
   every anchor prefix in Code's prose has a row or a §0 entry, save `m` (next).
2. Draft 266 uses `m:159` in Code's prose (271 and 277 quote v0.2; 317 is a block); §0's conventions define
   no `m:N`. Define it there, or write it out.
3. Blocks whose introducing paragraph names other lines after the block's own anchor: draft 171–173
   (schema.py:77), 192–194 (s_pool.py:141, :149), 279–280 (s_analyze.py:3143), 451–453 (n/schema.py:265;
   L:881), 132 (schema.py:649–654, then the §2 table). Each block's own anchor opens its paragraph, so they
   read; item 16 is the case where it does not.
4. Draft 933 (the v2:125 quotation) holds the Clock's end-of-day time in H:M:S form; it is v0.2's text, but a
   residual scan for clock times over the committed lock will match it.
5. F/gen/gen.sh line 35 spells the Q-F3 unit's name unbracketed in an exclusion pathspec, so it reached git's
   arguments when the tool ran; this check's rule 4 bars that form here. If the rule binds Code's tools too,
   bracket it in the glob. The draft is unaffected.
6. "SELFTEST: ALL PASS (245 of 245)" stands at ren:335 (the self-test's last line, the anchor) and again at
   ren:342, in the step's assertion; the anchor is exact, and the tool's range (330–336) held one.
7. F/derive/package.sh's bash glob skips dot-files; m's `Path.glob("*.py")` does not. valence_core/s holds
   none (`ls -A`), so the two agree at HEAD; a hidden `.py` there would part them.
8. Draft 402, "as `planned_records` prints them": the function returns a dict, and the rider prints its
   values (rider.py lines 45–48). Perhaps "`planned_records`'s values, as the rider prints them".
9. Beyond "the prose, the dates and the map" (draft 81), Code typed values: draft 131's PASS, 239's ρ = 0.3,
   334's numpy 2.5.1, 417's 1,920, 451's TAU, 532's 175, 554's PASS and 649. Each equals its source here
   (G-POOL's `status`; n's `RHO`, n/schema.py:270; `versions.numpy`; item 23; n/schema.py:265;
   `EXPECTED_CHECKS`; the artifact's `verdict` and `tuple_space.tuples`).

## Commands, by kind

- Integrity: `shasum -a 256 -c` (the manifest, from inside F); `shasum -a 256 <` on the brief, the draft, the
  manifest and each named file; every abbreviation by `cut -c1-8` and `cut -c61-64`.
- Git: `git log --format=%H -n 1`; the bare `git status --porcelain`; `git ls-files -- <path>`,
  `git ls-files -- valence_core/s` and `git ls-files -- .` (names only, the last filtered by `grep -F -x -f`);
  `git log --format=%h -n 1 -- <path>`; `git rev-parse HEAD:<path>` and `git rev-parse 26243fb:<path>`,
  compared in the shell; `git hash-object -- <path>`; `git log --format='%h %s' -n 1 26243fb`.
- Reads: the Read tool (the brief, the draft, gen.sh); `cat -n`, `sed -n` and `awk` line ranges on F's specs,
  template, scripts and kit files and on named repository files; `ls -A valence_core/s` (names); `jq` on
  gvec.json, gpool.json and G-ANL-s.json.
- Comparison: `diff` (template, draft) through `awk`; `cmp` with process substitution; `awk` quotation search
  with the quote in the environment; `/usr/bin/grep` on named files only.
- Derivation: one `while read` pipeline (the package's digest) and one `jq -n -j` pipeline (the run order),
  each into `shasum`. Report arithmetic by `jq -n`; shell arithmetic only for loop counters and spans inside
  commands.

Departures: none. Nothing written (no redirection into a file); no interpreter but `shasum` and `jq`; no
script of F run; no guard word or the unit's name in any argument (patterns bracketed and quoted, listed paths
only through pipes and redirections); no tree-wide content search; reads within §2; no output was diverted to
a file by the app.

## V2. Report `report_L1B`, as returned

# LOCK-s v0.1, draft 1: blind values-check L1-B (report v1)

Items 126: CONFIRMED 109, IMPRECISE 12, FAIL 1, NOT CHECKABLE 4; observations 16. Brief sha256 1a0f52b0…2d39.
Manifest 13 of 13 OK from inside F, at the start and at the end; HEAD and origin/main 87e8bcd. "Line N" is a line
of F/draft.md; my anchors are at HEAD 87e8bcd in the draft's own short forms; "obs." is an observation below.

## Items, by section

### Preamble (lines 1–16)
1. v0.2 §3's "LOCK-s v0.1", of record from §8 step 7 until v1.0 at §8 step 10 (lines 1, 3–4). CONFIRMED: v2:66
   (§3's heading), v2:74; v2:132 ("7. LOCK-s v0.1", "10. LOCK-s v1.0 with D_s").
2. Drafted by Code (the n-build session) for the seat's read in LOCK-m-F3 v1.0's manner, as rd6's §3 and §6 item 4
   have it (lines 6–8). CONFIRMED: rd6:42, rd6:71; the brief's opening names Code so.
3. It rests on rt6: the PI's line for item 5 and "Route as given" for items 1–4, 6 and 7 (lines 9–10). CONFIRMED:
   rt6:5 (items 1–4, 6 and 7 at the seat's defaults; item 8 "[yours]"), rt6:12, rt6:18.
4. The notes entry at 87e8bcd records the routing (R:24–250) (lines 10–11). CONFIRMED: R:24–249 the entry, R:250 its
   closing blank line, R:251 the next entry; the routing at R:35–40.
5. "that session's message of 2026-12-07 opened this draft once push #42 had put 87e8bcd on origin" (lines 11–12).
   NOT CHECKABLE: no repository source; RESULTS at HEAD records pushes through #41 and the push of 87e8bcd as
   "[yours]" (R:26–28); only Code's request (F/req/request_v1.md lines 1, 16) states the message, its date and #42.
   HEAD and origin/main are 87e8bcd (`git log --format=%H -n 1`, and of origin/main): CONFIRMED.
6. The seat reads the draft before Code commits it by path on the PI's routing, in a window the coordinating session
   checks (lines 12–13). CONFIRMED: rd6:71 ("the seat reads it before its commit"); R:74–76.
7. The commit carries the lock's entry and the rider window's raw (lines 13–14). CONFIRMED: v2:134 names the entry
   `LOCK-s v0.1`; F/req/request_v1.md line 71 plans the raw (not tracked at HEAD).
8. It carries "n-build's two close lines (the raw's item 7; §16)" (line 14). NOT CHECKABLE: rd6:76 names the lines and
   the entries they go on, not the commit that carries them; R:72–74 leaves "which commit carries them" to 5a's
   request, which is not in the repository. See obs. 8.
9. From that commit step 8 proceeds on the coordinating session's windows (lines 14–15). CONFIRMED: rt6:12.
10. "Draft 1, PI date 2026-12-07" (line 15). NOT CHECKABLE for the date: only F/req/request_v1.md line 1, Code's own,
    states it; "draft 1" matches the brief's title.
11. Nothing ran on a model; K18's draws come from one model-free window (lines 15–16). CONFIRMED: F/kit/rider.py loads
    no model (the package and numpy; it prints the draws, the run order and the planned sizes); it has not run.

### §0 (lines 18–98)
12. The labels of the quoted texts: v2:74 "the proposal's own list"; "The seat's §3"; "The routing block's items 4 and
    5"; the PI's line, and "for the rest of the block the PI wrote 'Route as given'"; the coordinating session's dated
    note (lines 20, 24, 33, 39–40, 44). CONFIRMED: v2:66, v2:74; rd6:42; rd6:68–79; rt6:9–18 (rt6:15: "Route the rest
    of the seat's read as given?"); R:42.
13. The map's lead: "v2:74's items first, in its order, then the rest of the seat's list" (line 48). IMPRECISE: §1 is
    neither; §2–§7 interleave the seat's items with v2:74's; §14–§18 are not the seat's list. Proposed: "- **The
    map.** §1 the documents of record; §2–§7 v2:74's items in its order, each with the seat's items beside it; §8–§13
    the rest of the seat's list; §14–§18 block v4's readings, the lock's line, Code's readings, how the stages cite
    this file and what follows:"
14. The map's eighteen entries (lines 49–68). CONFIRMED: each section exists and holds what its entry says (headings
    at lines 100, 128, 206, 264, 338, 449, 523, 637, 775, 841, 874, 919, 929, 941, 1113, 1156, 1201, 1214, 1225).
15. The generator's tools, "bash, awk, `jq` and `shasum`, no interpreter" (lines 69–70). IMPRECISE: gen.sh's head
    (its line 2) names git too, which it runs (its lines 32–36, 49), and it runs grep (103, 216), sed, cut, wc, tr,
    sort, tail and od. Proposed: "(`gen.sh`, Code's scratch: bash with awk, sed, grep, cut, wc, tr, sort, tail and od;
    `jq`; `shasum`, a Perl script allowed by name; and git; no other interpreter)".
16. Every sha256, line count and commit from the bytes at HEAD, each file tracked and clean, and `git log` (lines
    71–72). CONFIRMED: gen.sh lines 32–36 and 49.
17. Every quote found once in its source's range, its anchor the lines found; every block the file's bytes (lines
    73–74). CONFIRMED: gen.sh lines 7–12. See obs. 9.
18. The record values by `jq`, each asserted equal to its pin in the code where one exists (lines 75–76). CONFIRMED:
    gen.sh; the fields read here by `jq` equal the pins (schema.py:47–50, :68, :72–73; s_analyze.py:582).
19. "the package's digest in m's form and the run order's sha256, each by a shell derivation, asserted equal to 5a's
    print and to the rider's" (lines 76–78). IMPRECISE: the digest is asserted against ren:353 (gen.sh 141–143); the
    run order's against a fixed expected value (gen.sh 164) and against the rider's only once its after-check passed
    (gen.sh 168–170). Proposed: "the package's digest in m's form, by a shell derivation, asserted equal to 5a's
    print (ren:353); the run order's sha256, by a shell derivation, asserted equal to its expected value and, once
    the rider window has passed, to the rider's print (a HOLE in this draft); 5a's manifest and the closure, each line
    asserted equal to the file at HEAD;"
20. K18's draws and the planned sizes from the rider window's output (line 79). CONFIRMED: gen.sh 167–184.
21. "Code typed the prose, the dates and the map" (line 81). IMPRECISE: G-POOL's date (line 131) is the tool's
    (F/gen/lock.tmpl line 126, `{{V:gpool_date}}`). Proposed: "Code typed the prose, the dates (all but G-POOL's in
    §2, which the tool reads from `gpool.json`) and the map. The values-check checks them."
22. The anchor conventions: `path:N` at HEAD; `v2:N`; `R:N` at 87e8bcd; `L:N`; v2's `sch:N` and `pr:N` kept (lines
    83–86). CONFIRMED: v2:13. See obs. 1, 2, 13.
23. The seat's raws: short forms, dates and contents, newest first; rt6 the PI's routing of rd6 (lines 87–90).
    CONFIRMED: each file's head (lines 1–3); commit order by `git log --format=%h`: 02a9c16 (ref2) before aabcb47
    (bld), c06500f (c1) before 87e8bcd (rd6); rt6:1.
24. Code's blocks v4, pre, blk (of 2026-12-04, on commit R and D1, its v3), blk6, ren (lines 91–93). CONFIRMED: each
    file's head; raw5:3 names blk's version.
25. Code's files and their folders (lines 94–96). CONFIRMED: `git ls-files valence_core/s/` (eleven files, guard.py
    and selftest.py among them); scripts/s_pool.py, s_sessions.py and s_analyze.py at HEAD.
26. HOLE and "Code's reading" (lines 97–98). CONFIRMED: used so at lines 323, 402, 418, 721 and 508, 1127, 1158–1183.

### §1 (lines 100–126)
27. The table's scope, each file committed, its commit the last to touch the path (lines 102–103). CONFIRMED: gen.sh
    line 49; each "its routing" file's head routes the raw in the row above.
28. The short forms and paths (lines 107–126). CONFIRMED: each path tracked at HEAD; heads read.

### §2 (lines 128–204)
29. Heading anchors (v2:74; rd6:45) (line 128). CONFIRMED: v2:74's first items; rd6:45 ("Binds").
30. Each plan holds its two zones' reserves of ten, v2:42 (line 130). CONFIRMED.
31. G-POOL (s)'s record: PASS (line 131). CONFIRMED: `jq .status` of data/s/pool/gpool.json.
32. Each sha256 equals what its row names: a pin of a stage of record (schema.py:649–654) or a field of gpool.json
    (lines 131–142). CONFIRMED: schema.py:649–654; gpool.json's `outputs` (three files) and `script_sha256` by `jq`.
33. "The seat's 2.3, all accepted (ref2:48)" (line 151). CONFIRMED: ref2:48.
34. As built (session.py:125–138): passage k, k the visits from 0; an eleventh visit refused (`RESERVE`,
    schema.py:77); B's zone turn at A's realized visit count (K10, §14) (lines 171–173). CONFIRMED: the block;
    schema.py:77; K10 at line 1078; session.py:21.
35. P6's refusals as built, each a `need` raising `GateError` (s_pool.py:141, :149) (lines 192–194). CONFIRMED:
    s_pool.py:141 `class GateError`, :149 `def need`.

### §3 (lines 206–261)
36. The direction of record, the valence row of directions_L32.npy (K16, §14), from G-VEC's re-run of record (line
    208). CONFIRMED: K16 (line 1099); L:690.
37. gvec.json G-VEC's record; the npy file equal to gvec's `files_sha256` entry (lines 212–213). CONFIRMED: `jq`.
38. Site and R equal to `LAYER`, `R_OF_RECORD` (schema.py:68, :72); the valence sha16 to `VALENCE_SHA16`
    (schema.py:73) (lines 215–217). CONFIRMED.
39. The 24 random directions: gvec's `random_sha16`, the 24 LOCK-n §3 pins (L:702–708), drawn by n's
    `random_directions` (v2:70) (lines 221–222). CONFIRMED: 24 entries by `jq`; L:702–708 under L:655; v2:70 lists
    "keys' `random_directions`". See obs. 10.
40. The schema pins the valence sha16 alone; the identity carries all 25 (schema.py:622–625); the runner checks each
    sha16 before any read (runner.py:205–217) (lines 237–238). CONFIRMED: schema.py:73; 622–625 (the set, sha16 type
    only); `injections` runs in `__init__` (runner.py:238).
41. Every steered read at +1, α(+1) = ρ × R, ρ = 0.3 (line 239). CONFIRMED: n/schema.py:270, :287–288; sch:554–555.
42. `expected_alpha` (schema.py:259–260, through sch:547–556) asserted for every direction at the stage's start
    (lines 245–246). CONFIRMED: schema.py:259–260; runner.py:205–217, called at runner.py:238.

### §4 (lines 264–336)
43. Heading anchors (v2:74; rd6:45) (line 264). CONFIRMED.
44. The key function is m:159's, `valence_core/m/keys.py`, in the closure (line 266). CONFIRMED: m/keys.py:27–28
    ("(m:159)"); closure line 808. See obs. 1.
45. "Its known answer is asserted before any draw (`stream_known_answer`: plans.py:73–75; runner.py:232–234)" (lines
    266–267). FAIL: the runner calls `check_identity` first (runner.py:231), which at a stage of record draws K18's
    sample (schema.py:649, :661; the draw at :603–604, whose docstring at :601 leaves the known answer to the
    caller); the store does too (records.py:108). Proposed: "Its known answer is asserted in `fid_sample` before its
    draws (plans.py:73–75) and at the runner's start (runner.py:232–234), just after `check_identity`, which at a
    stage of record draws K18's sample to compare it (schema.py:661–662), as the store's call does (records.py:108)."
46. The plans' keys drawn once at G-POOL (s_pool.py:402–410), the plans read by sha256 and never drawn again (ref2:48)
    (lines 268–269). CONFIRMED: plans.py:31–43.
47. The random directions: n's `n-rand|{i}`, i = 0 … 23 (line 274). CONFIRMED: L:685–686; n/schema.py:283.
48. 4,000 resamples each (`B_BOOT`); `s-battery|{label}` (s_analyze.py:3143) names battery cases and draws nothing a
    stage reads (lines 279–280). CONFIRMED: s_analyze.py:110; :3142–3143, a sha256 of the label.
49. The fidelity keys (K18, v4:267–270) (line 295). CONFIRMED.
50. s-fid the first 16 of 0 … 159, s-fid|R the first 4 of 0 … 39, by `fid_sample` and by the same calls
    `fid_sample_of_record` (lines 299–301). CONFIRMED: schema.py:74, :80; plans.py:76–77; schema.py:603–604.
51. The rider raw, results/raw/2026-12-07_s-lock-v0_1_rider.md, committed with this lock (lines 323–324, 1234).
    CONFIRMED as planned: F/req/request_v1.md line 71; not tracked at HEAD.
52. `fid_main`, `fid_R`, `fid_equal` (lines 333–334). CONFIRMED: F/kit/rider.py.
53. G-POOL's record names numpy 2.5.1 (line 334). CONFIRMED: `jq .versions`.
54. A stage of record's identity must carry the draws (schema.py:661–662); the runner's first act is that check
    (runner.py:231), before any read (lines 334–336). CONFIRMED (at the stages of record: schema.py:45, :649).

### §5 (lines 338–447)
55. Heading anchors (v2:74; rd6:45–46) (line 338). CONFIRMED: the run order in rd6:45, K1's span in rd6:46.
56. The arms (v2:46–52) (line 340). CONFIRMED.
57. Nine reads a session; 18 records a session in a steered arm under each direction; the R arms' 40 sessions under
    each of the 24; 9 in C, Cs, D and Ds (lines 363–366). CONFIRMED: schema.py:76, `reads_per_session`,
    `directions_of`, `n_sessions`; `jq -n`: A, B, P_A, P_B 2,880 each; C, Cs, D, Ds 1,440; R_A, R_B 17,280; total
    51,840; checks 2,560; counted 49,280; capture rows 20,160: each the request's (F/req/request_v1.md lines 45–65).
    See obs. 3.
58. `GROUP_ORDER` is schema.py:92 (line 417). CONFIRMED.
59. 1,920 units (schema.py:150–163) (line 417). CONFIRMED: its docstring; `jq -n` 4·160 + 160 + 160 + 24·40 = 1,920.
60. They hash to the run_order_sha256 shown, by a shell derivation at HEAD (lines 417–418, 422). CONFIRMED:
    F/derive/run_order.sh builds schema.py's form (unit_id, schema.py:146–147; `json.dumps`, :150–163); my `jq`
    build of the 1,920 ids piped to `shasum` gives ae70349b…e8e7, the value shown and the request's.
61. The identity refuses any other (schema.py:637–638) (line 419). CONFIRMED.
62. "LOCK-s v0.1 writes K1's rule in these words" (line 441); "v2:46, which it reads" (line 445). CONFIRMED: ans:14.

### §6 (lines 449–520)
63. Heading anchors (v2:74, "(inherited)"; rd6:46) (line 449). CONFIRMED.
64. TAU = 0.017883544377937845 (n/schema.py:265; L:881) with its TAU/4 row; C = 0.25 nats for both; p0 = 1/26;
    α = 0.01; the tile of 160 in trials (lines 451–453). CONFIRMED: n/schema.py:265–268; L:881; schema.py:52–59.
65. `fidelity_rule` field for field (schema.py:633–636) (line 470). CONFIRMED: a dict equality.
66. Q5's "LOCK-s v0.1 declares the departure from L:1047's words with this reason" (lines 493–494). CONFIRMED: ans:18.
67. "the statistic, p0, α and the tail are n's" (lines 498–499). IMPRECISE: ans:18 has "p0 = 1/26, α = 0.01, the
    exact upper tail, as n's", but s's tail is the trials after the last closed tile, evaluated at COMPLETE or CAP in
    "finding 1's form"; n's is the reads since the last evaluation, at the stage's end (L:1047). Proposed: "s's tile
    is 160 trials (re-computed reads, both members of a pair), not 160 launched reads; the statistic, the exact upper
    tail against p0 = 1/26 at α = 0.01, is n's; the stage's tail, the trials after the last closed tile, is evaluated
    at COMPLETE or CAP (finding 1's form), as n's is at the stage's end."
68. "So this lock writes …; ans:17's … is dropped, as raw5:23 lets the lock" (lines 505–506). CONFIRMED: raw5:23,
    ans:17.
69. "As built (runner.py:158–167), an evaluation adds the firing read's arm to the tile's arms; … so the set is the
    lock's" (lines 506–508). IMPRECISE: the evaluation's set (runner.py:165) holds no unit's arms; the lock's set is
    the pause's scope, which joins the firing read's unit's arms (runner.py:287–289). Proposed: "As built, an
    evaluation adds the firing read's arm to the tile's arms (runner.py:158–167), and the pause's scope joins the
    firing read's unit's arms to them (runner.py:287–289); under Q5 that arm has a trial in the tile, so the scope is
    the lock's set (Code's reading; the docstring keeps n's words, §16 (f))."

### §7 (lines 523–635)
70. Heading anchors (v2:74; rd6:45–46) (line 523). CONFIRMED.
71. 9e530fd commit A, d38c004 commit B (lines 529–530). CONFIRMED: their subjects (`git log --format='%h %s'`).
72. `EXPECTED_CHECKS` 175; `CODE_FORMS_SHA256` equal to the artifact's; PASS, 175 of 175; the analyzer and v0.2 named
    by sha256 (lines 532–534). CONFIRMED: s_analyze.py:4808, :582; `jq` on data/s/gates/G-ANL-s.json.
73. pre:139–291 accepted on 2026-12-03 (ans:37); b4's (a)–(g) on 2026-12-06 (c1:35); accepted as declared, strikable
    until v1.0 (lines 542–544). CONFIRMED: ans:37; c1:35; rd6:38.
74. Every bar v0.2's; the analyzer computes them (G-ANL-s PASS, 649 tuples) (lines 553–554). CONFIRMED: `jq` (tuple
    space 649); v2:132 ("649 tuples"); ref2:20 ("648 + 1 = 649").
75. §5's grids and sentences, v2:92–118, by citation; the monitors' bars §6's (line 579). CONFIRMED: v2:92 to v2:117,
    v2:118 blank, v2:119 "## §6". See obs. 4.
76. (i)–(iii) note 3's, the seat's word of 2026-12-02 (line 589). CONFIRMED: ref2's date; ref2:16.
77. "(N6)" for raw5:30, "(r4's note 4)" for c1:30 (line 597). CONFIRMED: raw5:30; c1:28.
78. "So this lock writes (iv)'s condition in b4's words …" (lines 605–606). CONFIRMED: c1:30.
79. rd6:39, "commit A's declared list" (line 622). CONFIRMED.

### §8 (lines 637–773)
80. Heading anchors (rd6:45–46) (line 637). CONFIRMED.
81. "The runner reads it there and nowhere else" (line 704). CONFIRMED: runner.py:237; elsewhere only `self.cap_ms`
    (runner.py:431, :571–572).
82. HOLE filled at step 8: `weights_sha256`, `cap_ms`, `backend_identifier`, `pod_id`, in the campaign command's build
    (c1:19–20; bld:35) (lines 721–723). CONFIRMED.
83. The end states as built (runner.py:76–77); "LOCK-s v0.1 writes: …" (line 732). CONFIRMED: c1:26.
84. "LOCK-s v0.1 writes the end-state rule in these words" (line 740). CONFIRMED: bld:36.
85. "So this lock writes: …" (lines 744–746). CONFIRMED: c1:26, raw5:29, bld:36; rd6:46.
86. "kit8's readings and b4's, accepted" (line 751). CONFIRMED: c1:34–35.

### §9 (lines 775–839)
87. Heading anchors (rd6:45–46) (line 775). CONFIRMED.
88. The digest in m's form over valence_core/s/*.py, as `hashes` printed it (ren:353) and as the shell derivation
    gives it (lines 777–779). CONFIRMED: ren:353; F/derive/package.sh follows m/resume.py:328–350; gen.sh 141–143.
89. 5a's manifest: the package's eleven files and its driver (lines 780–781). CONFIRMED: `git ls-files` (eleven).
90. The closure, the package's digest first (line 798). CONFIRMED.
91. 5a added the two cases to selftest.py before the render of record ran (line 836). CONFIRMED: 7d662bb modifies
    selftest.py (`git show --name-status`); in ren the self-test call precedes the render's.

### §10 (lines 841–872)
92. Heading anchors (rd6:46) (line 841). CONFIRMED.
93. "as the BUILD's entry has it (R:2384–2389)" (line 847). CONFIRMED: that entry opens at R:2268.

### §11 (lines 874–917)
94. Heading; "(the notes)"; "(its routing block's item 2)" (lines 874–876). CONFIRMED: ref2:14, :15, :22; ref2:68.
95. "So this lock cites …" (lines 886–888). CONFIRMED: ref2:14, :15, :22, :68.
96. Both n files at HEAD as at v0.2's commit (lines 888–889). CONFIRMED: `git rev-parse` of 26243fb and HEAD, each
    path, compared in the shell.

### §12 (lines 919–927)
97. Heading anchors (rd6:46; rd6:72) (line 919). CONFIRMED.
98. The hold (lines 922–927). IMPRECISE: lifted; step 8 on the coordinating session's windows once the lock is
    committed; no posting gate; N-lap after Q-F3: rt6:12's, no more. But under "as the PI's word has it" the text adds
    PI-2's place (bld:11), the coordinating session's "Nothing moves on the pod" (R:48) and "the amendment gives the
    go" (no "go" in rt6:12). Proposed: "As the PI's word has it when this lock is drafted (rt6:12), **the hold is
    lifted**: step 8 (respawn, characterization if a new box, G-TIME-s, the cap) proceeds on the coordinating
    session's windows as soon as this lock is committed; no posting gate on PROPOSAL-s; N-lap after Q-F3 stands.
    Within step 8, PI-2's box half precedes G-TIME-s (bld:11; §10). The coordinating session's note adds that nothing
    moves on the pod before this lock's commit (R:48). v2:132's step 8 opens "(Pod, on the PI's go, after the
    preprint's v1 posts:)"; Code reads the amendment as that go, given at this lock's commit, with the posting clause
    lifted."

### §13 (lines 929–939)
99. Heading (rd6:47); "D_s is 2026-12-31; LOCK-s v1.0's committer date decides, by C7's convention" (lines 929, 939).
    CONFIRMED: v2:125.

### §14 (lines 941–1111)
100. Heading (ans:21) (line 941). CONFIRMED.
101. The six answers amend the readings they name (ans:12, "K1–K7 at v4:113–230"), with sections; D1 K4's scope, N2
     K3's re-run (lines 947–948). IMPRECISE: "(§6)" after "K5 by Q5" reads as K2–K5's, but Q4 is in §5 (line 411).
     Proposed: "K1 by Q1 and K4 by Q4 (§5), K2 by Q2, K3 by Q3 and K5 by Q5 (§6), and K7 by Q6 (§9)".
102. "Where a reading below and a ruling above differ, the ruling stands. The rest stand as read" (lines 948–949).
     CONFIRMED: ans:21.
103. block v4's bytes, its anchors its own (line 950). CONFIRMED.

### §15 (lines 1113–1154)
104. LOCK-n v0.1 wrote two lines, `lock: LOCK-n v0.1` and n's route line (L:1237–1240) (line 1119). CONFIRMED.
105. `verdicts` reads the lock the identity names and asks for `lock: LOCK-s v1.0` and its sha256; v0.1 not the
     campaign's lock; no route line, the direction pinned by its sha16; Code's reading (lines 1125–1128). CONFIRMED:
     s_analyze.py:108, :2063–2076, :2702–2707; schema.py:73.

### §16 (lines 1156–1199)
106. Code's readings for the seat; none changes a file; each strikable until v0.1's commit (line 1158). CONFIRMED:
     (a)–(f) propose and edit nothing now; (b)'s and (e)'s changes fall to step 8's build.
107. (a)'s premises (lines 1160–1165): `time` a stage of record (schema.py:45); `cap_ms` required from step 8 (c1:20);
     v2:76; v2:80; `cap_ms` a bound on summed `duration_ms` (schema.py:590–597's comment). CONFIRMED; marked; the
     other reading given. See obs. 12.
108. (b) (lines 1166–1169). IMPRECISE: premises true (bld:35; c1:20; raw5:37; c1:25; records.py:145–146) and marked,
     but the alternative in the seat's own list is omitted. Proposed, after "The seat's word decides the name.": "The
     other reading is rd6:45's, which names `s-identity-v2` as the form under which `weights_sha256` and `cap_ms` are
     required at a stage of record from step 8; the analyzer checks identities only through the package's
     `check_identity` (s_analyze.py:1491, :2690, :3156), so either name lands in the package alone."
109. (c), "PIN-n-26's form from v0.1 on" for one line (line 1170). IMPRECISE: L:1234–1235, quoted at line 1117, makes
     PIN-n-26's form two whole lines; the one-line form is the analyzer's `LOCK_LINE` (s_analyze.py:108). Proposed:
     "- **(c) One lock line** from v0.1 on, the whole-line form the analyzer asks of v1.0 (`LOCK_LINE`,
     s_analyze.py:108, whose comment calls it PIN-n-26's form), with no route line (§15). PIN-n-26's form in n is two
     whole lines (L:1234–1235); its second, n's route line, has nothing to name in s."
110. (d) (lines 1171–1177). IMPRECISE: `lock_sha256` is required at the stages of record, `campaign` and `time` only
     (schema.py:44–45, :657–660); G-VER (s)'s command comes at step 8 (s_sessions.py:14), so for it the premise is not
     at HEAD; n's G-VER record carried `pins.lock_sha256` (L:184–185). Proposed: "G-TIME-s's identity carries this
     file's committed sha256 as `lock_sha256`, required at a stage of record (`time` is one: schema.py:45, :657–660),
     as G-TIME-n ran under LOCK-n v0.1 (L:1135–1137); G-VER (s)'s command is built at step 8 (s_sessions.py:14), and
     its record carries the same sha256 if that build requires it, as n's G-VER record carried `pins.lock_sha256`
     (L:184–185):"
111. (e) (lines 1178–1180). CONFIRMED: N1 at step 8 (rd6:36); C-1 (c)'s case (c1:19); schema.py:661–662; the 24 random
     sha16s typed, not pinned (schema.py:622–625); marked.
112. (f) (lines 1181–1183). CONFIRMED: runner.py:159–160; raw5:23; the scope as in item 69. See obs. 6.
113. Closes: K1–K18's "pending the seat" (ans:21), §14 (line 1187). CONFIRMED.
114. Closes: the readings' standing (rd6:38), §7 (line 1188). CONFIRMED.
115. Closes: the corrected anchors (ref2:68), §11; P5, P6 and the fidelity keys (ref2:48), §2, §4 (line 1189).
     CONFIRMED.
116. Closes: PI-2's list (bld:11), §10; the end-state rule (bld:36), note 5 (c1:26), N5 (raw5:29), §8; the weights
     pin (bld:35; c1:20), §8 (lines 1190–1191). CONFIRMED.
117. Closes: D1 (raw5:23) and the departure (ans:18), §6; N4 (raw5:28), §8; (iv) (c1:30), §7; the run order (ans:17)
     and K1 (ans:14), §5 (lines 1192–1193). CONFIRMED.
118. Closes: the pod hold (rd6:72; rt6:12), §12; step 8 on the coordinating session's windows from this commit (line
     1194). CONFIRMED (§12's wording: item 98).
119. Closes: n-build's two close lines, "in this commit" (rd6:76) (lines 1195–1199). NOT CHECKABLE, as item 8; the
     lines' places (commit B's entry, the G-ANL-s read; commit R's, kit9's readings, N1 and N2) are rd6:76's. Obs. 8.

### §17 (lines 1201–1212)
120. "this file's committed sha256 is the lock of step 8's stages and of step 9's G-VER (s)" (lines 1203–1204).
     IMPRECISE: it states §16 (d), a reading, as fact; for G-VER (s) the premise is not at HEAD (item 110). Proposed:
     "- On Code's reading (§16 (d)), from its commit this file's committed sha256 is the lock of step 8's G-TIME-s and
     of step 9's G-VER (s): G-TIME-s's identity carries it as `lock_sha256`, and G-VER (s)'s record as step 8's build
     provides."
121. v1.0 supersedes it for the campaign (v2:80); the campaign's identity carries v1.0's sha256 and its cap is v1.0's
     (c1:19); `verdicts` refuses any other lock (lines 1205–1210). CONFIRMED: c1:19; s_analyze.py:2702–2707.
122. K18's draws and the run order the package's own, checked against the identity, neither read from this file (lines
     1211–1212). CONFIRMED at HEAD: schema.py:637–638, :661–662; no file of valence_core/s reads a lock. See obs. 15.

### §18 (lines 1214–1223)
123. "under the PI's amendment of §0.9 (6) (§12)" (line 1216). CONFIRMED: rt6:12.
124. The order from this lock's commit (lines 1220–1223). CONFIRMED against v2:132 (steps 8–10), bld:11 (PI-2 before
     G-TIME-s), c1:19 and rd6:36 (the campaign command at step 8). See obs. 14.

### Sources (lines 1225–1234)
125. Code at HEAD: the short names and their files (lines 1228–1231). CONFIRMED: each at HEAD (lines 94–96's folders).
126. Records: §2, §3, §7 and §9 hold what the line says (lines 1232–1233). CONFIRMED.

## B. The carry list (item: section, draft lines: verdict)

v2:74, split by its commas:
- V1 the plans' hash (reserves included): §2, 130–149: CONFIRMED.
- V2 the pool's and drop list's: §2, 138–139: CONFIRMED.
- V3 the direction's and random directions' sha16s: §3, 208–238: CONFIRMED.
- V4 the dose: §3, 239–261: CONFIRMED.
- V5 every key: §4, 266–336: CONFIRMED (K18's draws a HOLE until the rider window).
- V6 the arms and read sets: §5, 340–407: CONFIRMED (the planned sizes a HOLE; their arithmetic, item 57).
- V7 the tie rule: §5, 425–439: CONFIRMED.
- V8 TAU and the identity bound (inherited): §6, 451–477: CONFIRMED.
- V9 the analyzer's hash: §7, 525–536: CONFIRMED.
- V10 every bar (Λ's and Λ_AB's definitions): §7, 553–579: CONFIRMED.

rd6:45 "Binds", split by its semicolons (the run order's inner semicolon kept inside its parentheses):
- B1 the analyzer: §7, 529: CONFIRMED.
- B2 plans.jsonl and gpool.json, with P5's runner rule and P6's three refusals: §2, 130–204: CONFIRMED.
- B3 the fidelity keys s-fid and s-fid|R, their draws pinned: §4, 295–336: CONFIRMED (the pin a HOLE, 323–331).
- B4 the package at the lock (with 5a's two cases) and the ids' manifest: §9, 777–823: CONFIRMED.
- B5 the run order (its groups; run_order_sha256): §5, 409–423: CONFIRMED (the package's own print a HOLE).
- B6 the identity's form s-identity-v2 with cap_ms (None until step 8), weights_sha256 and cap_ms required at a stage
  of record from step 8 with the box's pins: §8, 639–723: CONFIRMED; §16 (b) reads against its name (item 108).
- B7 the record and report forms s-read-v2, s-report-v2: §8, 639–662: CONFIRMED.
- B8 the readings' standing (item 4 above): §7, 538–551: CONFIRMED.

rd6:46 "Rules written", split by its semicolons (those inside parentheses kept with their item):
- R1 K1's span: §5, 441–447: CONFIRMED.
- R2 Q2's pause: §6, 479–481: CONFIRMED.
- R3 Q3's check: §6, 483–485: CONFIRMED.
- R4 Q5's tiles of 160 trials, the tail at COMPLETE or CAP, p0, α, declared against L:1047 with Q5's reason: §6,
  487–500: CONFIRMED (the declaration's wording: item 67).
- R5 D1's scope: §6, 501–508: CONFIRMED (the "as built" sentence: item 69).
- R6 N2's invocation lines and the re-run law both ways: §8, 747–755: CONFIRMED.
- R7 N4's two forms of binomial_state: §8, 757–773: CONFIRMED.
- R8 the end states that refuse a further invocation, COMPLETE and CAP, PAUSE resuming on a ruling: §8, 732–734,
  744–746: CONFIRMED.
- R9 a CAP final under its lock, a continuation a new lock version with the tail final: §8, 736–738, 744–746:
  CONFIRMED.
- R10 the cap the identity's, read nowhere else, and at step 8 the lock's through the campaign command (C-1 (c)): §8,
  696–715: CONFIRMED.
- R11 a stage whose last read reaches the cap ending COMPLETE with cap.hit true: §8, 740–746: CONFIRMED.
- R12 the INC0 clauses (i)–(iv), (iv) in b4's words: §7, 580–606: CONFIRMED.
- R13 W1's three amended sentences, GQ2 (a), GQ3 (b) in one form: §7, 607–620: CONFIRMED.
- R14 the TAU/4 row in arm_status's words: §7, 622–635: CONFIRMED.
- R15 the corrected anchors of notes 1, 2 and 5: §11, 874–917: CONFIRMED.
- R16 PI-2's four checks, the box half's PASS before G-TIME-s: §10, 843–860: CONFIRMED.
- R17 capture arrays at campaign capacity and the late-resume re-hash, each timed at G-TIME-s: §10, 866–872:
  CONFIRMED.
- R18 the import guard's and take_answer's forms as built: §9, 828–834: CONFIRMED.
- R19 the two join classes' cases at 5a: §9, 828–830, 836: CONFIRMED.
- R20 the pod hold's status as the PI's word has it when the lock is drafted: §0, 33–46; §12, 919–927: IMPRECISE,
  carried with the same meaning, but §12 says more than the PI's line (item 98).

rd6:47 "The Clock": D_s 2026-12-31, LOCK-s v1.0's committer date, C7's convention (v2 §7.4): §13, 929–939:
CONFIRMED.

The map (§0): the lead IMPRECISE (item 13); the eighteen entries CONFIRMED (item 14).
§16's "What v0.1's commit closes": items 113–118 CONFIRMED, item 119 NOT CHECKABLE. No FAIL in B.

## Observations
1. `m:N` (line 266; in quotations at lines 271, 277) is not defined in §0; v2:13 has "`m:N` = PROPOSAL-m v1.11". Add:
   "`m:N` keeps v2's meaning, PROPOSAL-m v1.11's line (v2:13)."
2. Quoted raws' short forms that differ from §0's: rd6's `R:N` is RESULTS.md at d38c004 (rd6:3; lines 540, 624,
   726–730); c1's `R:N` is at c1617c4 and its `blk:N` is blk6 (c1:3; lines 698–702, 734); raw5's `blk:N` is blk
   (raw5:3); v2's `R:N` is at 705fa7f (v2:13). Lines 92–93 cover this in general; naming them stops a reader taking
   them at 87e8bcd.
3. Read sets (lines 363–366): in the B-form arms read 1's pair is the check pair, inside the 18 (`read_kinds`,
   schema.py:166–171; `checks` counted within `total`, :584–587); a re-run pair is outside the plan (`record_kinds`,
   :185–190). Suggest: "in the B-form arms read 1's pair is the check pair (K3; Q3, §6), within the 18, and a resume
   adds a re-run pair outside the plan (N2, §8)".
4. Line 579: §5's sentences are amended by W1, GQ2, GQ3 and the INC0 clauses (lines 580–620); add "as amended below".
   v2:118 is blank (§5 is v2:92–117).
5. For the seat (the code fact behind item 45; this check asks no change): at a stage of record `check_identity` draws
   K18's sample in the runner and in the store (runner.py:231; records.py:108) before the runner's known-answer
   assertion (runner.py:232–234), though `fid_sample_of_record` leaves that answer to its caller (schema.py:601).
6. §16 (f) names only runner.py:159–160; the module docstring (runner.py:33–34: "the arms with a trial in the tile,
   and the firing read's, for a binomial fire") and selftest.py:721's case label keep the same words of n.
7. The closes list (lines 1187–1199) omits items whose sources also give them to this lock: rd6:35 (kit9's readings,
   "each LOCK-s v0.1's to pin": §8), rd6:39 (`arm_status`'s words: §7), c1:7 and c1:55 (C-1 (b) and (c), "LOCK-s v0.1
   writes both", "all three": §8), raw5:19 (the ids' manifest, the analyzer's sha256, the package: §7, §9), bld:37–42
   and bld:46 (§9, §10). List them, or call the list a selection.
8. R:73: the relay asked that each of n-build's close lines name the seat's raw in full (path and full sha256); §16
   does not carry it, and the commit's reader needs it.
9. Four blocks are rendered as quotations, each line prefixed "  > " (lines 26–31, 546–551, 591–595, 610–616);
   "every block of lines, the file's bytes" (line 74) holds after the prefix.
10. v2:31 is the direct anchor for the 24 random directions ("N-pod's 24 (`keys.random_directions`,
    `valence_core/n/keys.py:42`; sha16s in `gvec.random_sha16`)"); v2:70 lists the import. Cite v2:31 at line 222.
11. The HOLEs (lines 327–330, 405–406, 418) must fill before the commit; gen.sh fills them only when the rider
    window's after-check ends "AFTER PASS" (gen.sh 168–184). Items 57 and 60 already confirm the run order's value
    and the planned sizes' arithmetic independently.
12. §16 (a): v2:33 (5)'s "pod budget **8 h**" is a source-given outer bound the reading could cite for G-TIME-s's own
    cap; c1:20's reason, "since the cap is set then (v2:76, v2:132 step 8)", is the premise it turns on.
13. `L:N` (line 85): LOCK-n.md holds v1.0's sections, then v0.1's text from L:537 ("## §0. What v0.1 carries"); the
    draft's L anchors (L:685–708, :881, :900–902, :1047, :1135–1137, :1234–1240) are in v0.1's text, and "LOCK-n §3"
    (line 221) is v0.1's §3 (L:655). Say so in §0.
14. §18 (lines 1220–1223) puts the campaign command's build before G-TIME-s, Code's order: the sources fix PI-2's PASS
    before G-TIME-s (bld:11) and steps 8, 9, 10 in turn (v2:132). G-TIME-s and G-VER (s) need their own commands,
    also built at step 8 (s_sessions.py:14: gver, gtime, campaign), which §18 does not name.
15. §17's "reads neither from this file" (line 1212) holds at HEAD, but schema.py:668 says the real identity "is built
    from the lock's pins by the driver" (step 8): if that driver takes `fid_sample` or `run_order_sha256` from this
    file, the package's checks compare its own draws with the lock's text, as (e) proposes; say which.
16. Tooling, not a claim of the draft: F/derive/run_order.sh writes ./run_order.json beside itself (its lines 3, 5,
    14), so a regeneration from F writes a file into the frozen folder that its 13-file manifest does not list.

## Commands, by kind
- shasum: the manifest from inside F (`shasum -a 256 -c`), 13 OK at the start and at the end; the brief's sha256,
  abbreviated by `cut`; a `jq`-built run order piped to `shasum -a 256 | cut -c1-64`, compared in the shell.
- git, list of record item 1 only: `git log --format=%H -n 1` (HEAD and origin/main); `git log --format='%h %s'`;
  `git log --format=%h` with grep -n (commit order); `git log --format=%h -n 1 -- <path>`; `git rev-parse
  <rev>:<path>` compared in the shell; `git ls-files <path>`; `git show --name-status` of 7d662bb.
- Reads: the Read tool on the brief, F/draft.md (whole) and F's other files; `sed -n`, `awk` line ranges and
  `cat -n` on named repository files; RESULTS.md by ranges, but for the two searches below.
- Searches: grep (the system's BSD grep) on named files only: F's files, the seat's raws, rt6, ren, v0.2, LOCK-n.md,
  RESULTS.md ranges, and named package and script files (one glob, valence_core/s/*.py: the eleven files §9 names).
- jq: fields of data/n/gvec/gvec.json, data/s/pool/gpool.json, data/s/gates/G-ANL-s.json, data/s/ids/MANIFEST.json;
  `jq -n` for the arithmetic of E; `jq -R` on this report's text for its line widths.
- Also `wc`, `cut`, `fold`, `tr`, `sort`, `uniq`. No interpreter beyond `shasum` and `jq`; no script, generator,
  checker or self-test run; nothing written; no model, pod, remote volume or network. No output passed the display
  limit.

## Departures
1. Two searches over the whole of RESULTS.md, against §2's "by line ranges (`sed -n`), never whole": its entry heads
   (`^- 2026-12-0[12] — `, printed cut to 140 characters) and the run order's sha256 (no match). A named file, not a
   tree-wide search; inert.
2. Line ranges of RESULTS.md were also printed with `awk` NR ranges as well as `sed -n`: the same bytes by range;
   inert.

## V3. Report `report_L2A`, as returned

# LOCK-s v0.1, draft 2: blind values-check L2-A (report v1)
Items 76: CONFIRMED 65, IMPRECISE 7, FAIL 0, NOT CHECKABLE 4; observations 14. Brief sha256 ec256ecc…7302.

Draft 1 is `F1/draft.md` (1,234 lines, 7bbeb509…8880); draft 2 is `F2/draft.md` (1,275 lines, 588987bf…699a). A
bare number is a line of draft 2, "d1 N" a line of draft 1; anchors are the draft's own short forms at HEAD 87e8bcd;
"obs." is an observation below; "item N" of L1-A or L1-B is that report's numbering.

## A. The hunks

The draft (`diff F1/draft.md F2/draft.md`), 33 hunks: draft 1 lines → draft 2 lines, kind, what it applies.

- D1 11–16 → 11–17: (ii) L1-B item 5 (the block named; "Draft 1" kept: obs. 13).
- D2 48 → 49–51: (ii) L1-B item 13.
- D3 69–74 → 72–79: (ii) L1-A items 25, 26, 27; L1-B item 15; L1-B obs. 9; R:48 in the list, from L1-B item 98.
- D4 76–79 → 81–88: (ii) L1-A items 29, 30, 32 and obs. 9; L1-B item 19; with (i), the filled branch's two texts.
- D5 81 → 90–91: (ii) L1-A obs. 9; L1-B item 21.
- D6 85–86 → 95–97: (ii) L1-B obs. 13 and obs. 1.
- D7 92–93 → 103–106: (ii) L1-B obs. 2.
- D8 222 → 235: (ii) L1-B obs. 10.
- D9 239 → 252–253: (ii) L1-A obs. 9 (RHO's line cited).
- D10 246 → 260: (ii) L1-A item 16.
- D11 266–267 → 280–283: (ii) L1-A obs. 2; L1-B item 45.
- D12 323 → 339: (i), the HOLE text dropped.
- D13 327–330 → 343–346: (i), K18's draws, `fid_equal` and numpy.
- D14 365–366 → 381–383: (ii) L1-B obs. 3.
- D15 402 → 419: (ii) L1-A obs. 8; with (i), the HOLE text dropped.
- D16 405–406 → 422–423: (i), the planned sizes.
- D17 418 → 435: (i), the package's run-order print.
- D18 498–500 → 515–518: (ii) L1-B item 67.
- D19 506–508 → 524–527: (ii) L1-B item 69.
- D20 579 → 598: (ii) L1-B obs. 4.
- D21 923–927 → 942–948: (ii) L1-B item 98 (carry list R20).
- D22 947–949 → 968–971: (ii) L1-B item 101.
- D23 1163–1165 → 1185–1188: (ii) L1-B obs. 12.
- D24 1169–1173 → 1192–1201: (ii) L1-B items 108, 109 and 110.
- D25 1177 → 1205–1207: (ii) L1-B item 110.
- D26 1181–1183 → 1211–1214: (ii) L1-B obs. 6; the heading's rename is named by none (obs. 9).
- D27 1188 → 1219–1220: (ii) L1-B obs. 7.
- D28 1190–1191 → 1222–1225: (ii) L1-B obs. 7.
- D29 1195 → 1229–1230: (ii) L1-B items 8 and 119.
- D30 1199 → 1234–1235: (ii) L1-B obs. 8.
- D31 1203–1204 → 1239–1241: (ii) L1-B item 120.
- D32 1211–1212 → 1248–1251: (ii) L1-B obs. 15.
- D33 1220–1223 → 1259–1264: (ii) L1-B obs. 14.

No hunk is of kind (iii) or (iv).

The template (`diff` of the two `gen/lock.tmpl`), 36 hunks:
- T1–T7 (11,16c11,17 … 87,88c98,101) → D1–D7; T9–T13 (189c202, 197c210,211, 204c218, 212,213c226,229,
  248c264) → D8–D12, T13 moving `{{V:rider_state}}` out of its parentheses; T15 (273,274c289,291) → D14; T16
  (284c301) → D15; T19 (364,366c381,384) → D18; T20 (372,374c390,393) → D19; T23 (431c450) → D20; T24–T36
  (666,670c685,691 … 788,791c827,832) → D21–D33.
- Six token changes with no visible effect, each placing a value draft 1 typed (L1-A item 29, obs. 9): T8 126c139
  (`gpool_status`), T14 259c275 (`gpool_numpy`), T17 299c316 (`run_order_units`), T18 327,328c344,345 (`tau`,
  `tau_line`), T21 389c408 (`expected_checks`), T22 406c425 (`ganl_verdict`, `ganl_tuples`).
- D13, D16 and D17 have no template hunk: only their tokens' values changed (the fill).

The specs: `hashes.spec` and `blocks.spec` unchanged; `quotes.spec` 33a34, `r_nomove` (RESULTS.md 48–48), placed at
946 (D21; L1-B item 98).

`gen.sh`, 14 hunks: G1 34c34, the clean check in the bare porcelain form (named by none: obs. 1); G2 38a39,
`commas` (L1-A obs. 9); G3 125c126,127, G-POOL's status and numpy by `jq` (item 29, obs. 9); G4 136c138,142,
`EXPECTED_CHECKS` parsed and three battery fields asserted equal to it (item 29); G5 138,139c144,146, the verdict,
`expected_checks` and the tuple count (item 29, obs. 9); G6 140a148,155, `TAU` and `RHO` with their lines (obs. 9)
and no hidden `.py` (obs. 7); G7 163c178,181 and G8 165c183,184, the run order's units and sha256 asserted (item 30,
obs. 9); G9 170a190,191, the rider's units against the shell's (item 30); G10–G13 (177c198, 178a200,202, 182c206,
183a208,210), the two branches' texts (items 30, 32); G14 224,225c251,253, the residual pattern (named by none:
obs. 2). G1 and G14 change no byte of the draft.

## Items

### Integrity
1. The manifests. CONFIRMED: `shasum -a 256 -c` of `frozen_v1.sha256` inside F1, 13 of 13 OK, and of
   `frozen_v2.sha256` inside F2, 39 of 39 OK; exit 0 each, at the start and at the end.
2. HEAD and the tree. CONFIRMED: `git log --format=%H -n 1` prints the brief's full id of 87e8bcd; the bare porcelain
   status, its `??` lines dropped by /usr/bin/grep, holds no tracked change.

### A. Every change
3. The draft's 33 hunks, each of kind (i) or (ii), as listed. CONFIRMED.
4. The template's 36 hunks: 30 account for draft hunks, 6 are token changes with no visible effect. CONFIRMED: at
   the six places (144, 350, 434, 468–469, 551, 573; d1 131, 334, 417, 451–452, 532, 554) the bytes are draft 1's.
5. The template walked onto draft 2. CONFIRMED: 843 template lines; 36 block tokens give 468 lines; 561 lines equal
   and 246 token lines each equal to its values in place; 0 mismatches (561 + 246 + 468 = 1,275).
6. The specs' change. CONFIRMED: one line, quotes.spec line 34; R:48 holds its text once.
7. `gen.sh`'s 14 hunks, as listed. CONFIRMED (G1 and G14: obs. 1, 2).

### B. The dispositions: L1-A
8. Item 16, applied as proposed, the anchor generated. 260. CONFIRMED: L1-A's words; lock.tmpl:218 has
   `{{A:inj}}`, and `blocks.spec`'s `inj` is runner.py 205–217, the block's own span.
9. Item 25, "applied as proposed". 72–73. IMPRECISE: draft 2 has the wording given under L1-B's item 15 ("…; no
   interpreter but `shasum`, a Perl script allowed by name"), not L1-A's proposed "…, `shasum`, git and the shell's
   other text tools, no interpreter"; the change itself is in draft 2. Proposed, in dispositions.md: "- **Item 25**
   (the tool's means): applied, in the wording given under L1-B's item 15: "bash, awk, sed, `jq`, git and the
   shell's other text tools; no interpreter but `shasum`, a Perl script allowed by name"."
10. Item 26, applied as proposed. 74–75. CONFIRMED: L1-A's words; gen.sh:32–33 assert HEAD equal to `BASE` (:21).
11. Item 27, given as "four inline quotations (rt6:18, v2:52, ren:335, v2:33)". 76. IMPRECISE: draft 2 says five,
    with R:48 (L1-B's item 98), and five is right (item 72). Proposed, in dispositions.md: "- **Item 27** (the typed
    inline quotations): applied, the quotations the tool places named by their anchors, five with L1-B's item 98:
    "every blockquote and five inline quotations (rt6:18, v2:52, ren:335, v2:33, R:48), … (the other inline
    quotations are typed)"."
12. Item 29, applied by the tool in the first form. 80–81. CONFIRMED: gen.sh:138 (`EXPECTED_CHECKS` once), :139 (its
    value), :140–142 (`checks_pass`, `checks_total`, `expected_checks` each equal to it); :126–127, :144 and :146
    place the status, numpy, verdict and tuple count by `jq`.
13. Item 30, the two derivations stated apart. 83–85. CONFIRMED: gen.sh:156–158 (the digest against ren:353);
    :179–184 (units and sha256 against 1920 and ae70349b…e8e7, the values `F2/req/request_v1.md` lines 52–53
    declare); :188–191 (the rider's sha256 and units against the shell's).
14. Item 32, the bullet from the tool's state. 87–88. CONFIRMED: the filled branch's text (gen.sh:201–202), chosen
    by `after.txt`'s last line (:187); the HOLE branch's text at :209–210.
15. Item 32's stand-in run ("`lock/test/t3/`: GEN PASS, and only the rider's lines changed"). NOT CHECKABLE: F2
    holds no such folder (`F2/test` holds `fake_rider.sh` and `tests.sh`, which has no t3 mode), and no script
    runs here.
16. Obs. 1, nothing to apply. CONFIRMED: §1's table has 20 rows (119–138).
17. Obs. 2, "m's `stream`". 280. CONFIRMED: plans.py:16 imports `stream` from m/keys.py (`def stream`,
    m/keys.py:27); `m:N` stands only at 287 and 293 (quotations of v2) and 333 (a code block).
18. Obs. 3, no change. CONFIRMED: the observation itself has each block's own anchor opening its paragraph.
19. Obs. 4, kept. CONFIRMED: draft 2's one time-of-day form is at 954, inside the v2:125 blockquote, whose words
    v2:125 holds once; block.md lines 264–266 name it for the seat.
20. Obs. 5, no change, on raw (J) §1 item 1. NOT CHECKABLE: raw (J) is outside this check's sources. The brief's
    rule 3 gives the seat's form ("pathspecs plain, always beside the `-- .` include, never bracketed"), which
    gen.sh:35 follows.
21. Obs. 6, no change. CONFIRMED: ren:335, once in ren:330–336 (quotes.spec `ren_st`).
22. Obs. 7, applied in the generator. CONFIRMED: gen.sh:155; `ls -A valence_core/s` lists 11 `.py` files and no
    hidden file.
23. Obs. 8. 419. CONFIRMED: the words given; schema.py:587 returns a dict, and rider.py:45–48 print its values.
24. Obs. 9, the eight values placed by the tool. CONFIRMED: `gpool_status` (lock.tmpl:139), `gpool_numpy` (:275),
    `rho` and `rho_line` (:210), `tau` and `tau_line` (:344–345), `run_order_units` (:316), `expected_checks`
    (:408), `ganl_verdict` and `ganl_tuples` (:425); the draft's bytes there are draft 1's but for 252's added
    "(n's `RHO`, n/schema.py:270)", which is true (`RHO = 0.3` there); the bullet's sentence is in Code's words,
    with L1-B item 21's clause.

### B. The dispositions: L1-B
25. Item 5, the block named. 11–12. CONFIRMED: carried (its "whole": item 59).
26. Items 8 and 119. 1229–1230. CONFIRMED: carried; R:72–74 has the relay ask "that 5a's request say which commit
    carries them" (the request's words: item 62).
27. Item 10, no change. CONFIRMED: block.md line 3 gives "PI date 2026-12-07".
28. Item 13, as proposed. 49–51. CONFIRMED: L1-B's words, and true: §1 at 113; §2–§7 (141–655) v2:74's items in
    its order with the seat's beside them; §8–§13 (656–961) the rest; §14–§18 (962–1265) as named.
29. Item 15, in the words Code gives. 72–73. CONFIRMED: the words given; the reason holds: what else gen.sh runs
    (grep, cut, tr, wc, tail, sort, uniq, od, ls, printf) is the shell's text tools.
30. Item 19, by L1-A's item 30. CONFIRMED (item 13).
31. Item 21, in the newer wording. 90–91. CONFIRMED: `gpool_date` is the template's one date token (lock.tmpl:139).
32. Item 45 (FAIL), as proposed, `stream_known_answer` named once; true at HEAD. 280–283. CONFIRMED: L1-B's words
    and the name; plans.py:70–76 (`fid_sample` asserts the answer at :73–75, then draws); runner.py:231 calls
    `check_identity` and :232–234 assert the answer; schema.py:649 opens the stage-of-record block and :661–662
    compare the sample with `fid_sample_of_record()`, which draws (:602–604) and leaves the answer to its caller
    (:601); records.py:108 is the store's call. The disposition's four line facts hold.
33. Item 67, as proposed. 515–518. CONFIRMED: L1-B's words; ans:18 (the stage's tail "evaluated at COMPLETE or CAP
    (finding 1's form …)"; "p0 = 1/26, α = 0.01, the exact upper tail, as n's"); L:1047 (n's tail at the end).
34. Item 69, as proposed. 524–527. CONFIRMED: L1-B's words; runner.py:165 adds `at_arm` to the tile's arms, and
    :287–289 join `unit_arms` to the batch's.
35. Item 98 and carry list R20, as proposed, the sentence quoted by the tool. 942–948. CONFIRMED: L1-B's words;
    rt6:12 (lifted; step 8's parenthesis; the windows; no posting gate; N-lap after Q-F3); bld:11 (PI-2's PASS
    before G-TIME-s); R:48's sentence placed by quotes.spec line 34; v2:132 opens "8. (Pod, on the PI's go, after
    the preprint's v1 posts:)"; Code's reading marked.
36. Item 101, as proposed. 968–971. CONFIRMED: Q1 (460) and Q4 (428) in §5; Q2, Q3 and Q5 (498, 502, 506) in §6;
    Q6 (858) in §9.
37. Item 108, as proposed. 1192–1195. CONFIRMED: rd6:45 names `s-identity-v2` with `weights_sha256` and `cap_ms`
    required at a stage of record from step 8; s_analyze.py:1491, :2690 and :3156 call `S.check_identity`.
38. Item 109, as proposed. 1196–1198. CONFIRMED: s_analyze.py:108 and its comment; L:1234–1235 ("two whole
    lines"), the two in the fence at L:1237–1240.
39. Item 110, as proposed, in two sentences around the quotation. 1199–1201, 1205–1207. CONFIRMED: schema.py:45,
    :657–660; L:1135–1137; s_sessions.py:14; L:184–185 (G-VER's record carries `pins.lock_sha256`).
40. Item 120, as proposed. 1239–1241. CONFIRMED: L1-B's words; marked as Code's reading.
41. Obs. 1. 96–97. CONFIRMED: v2:13 defines `m:N` as PROPOSAL-m v1.11's line, beside `sch:N` and `pr:N`.
42. Obs. 2. 104–106. CONFIRMED: rd6:3 (its R at d38c004), c1:3 (R at c1617c4; its `blk` = blk6), raw5:3 (R at
    10eebba; its `blk` = blk), v2:13 (R at 705fa7f). See obs. 8.
43. Obs. 3, as suggested. 381–383. CONFIRMED: L1-B's words; schema.py:166–171 (`read_kinds`: the check pair at a
    B-form read 1), :185–190 (`record_kinds`: the re-run pair, "which no static slot holds"), :584–587 (the checks
    counted inside the total).
44. Obs. 4. 598. CONFIRMED: v2:92–117 is §5; v2:118 is blank; §6 opens at v2:119.
45. Obs. 5. CONFIRMED: the draft's part is item 32's sentence; block.md lines 259–263 carry the code fact and Code's
    reading for the seat (their words are L2-B's).
46. Obs. 6. 1211–1214. CONFIRMED: carried, both places named (their wording: item 61).
47. Obs. 7. 1219–1225. CONFIRMED: each source holds what is listed: rd6:35 (kit9's seven readings); rd6:39
    (`arm_status`'s words "are LOCK-s v0.1's for the TAU/4 row"); c1:7 ("LOCK-s v0.1 writes both"); c1:55 ("writes
    all three"); raw5:19 (LOCK-s v0.1 "binds the ids' manifest, the analyzer's sha256 and the package as it then
    stands"); bld:37–39 (G-TIME-s records the load, reports the arrays, times the re-hash); bld:40–42 (the cases,
    the guard, `take_answer`); bld:46 (PI-2's fourth check); each with a section that carries it. See obs. 10.
48. Obs. 8. 1234–1235. CONFIRMED: R:72–74.
49. Obs. 9. 78–79. CONFIRMED: `blocks.spec` gives `rd6_s3`, `ref2_n3`, `ans_w` and `ans_24` the `>` prefix.
50. Obs. 10. 235. CONFIRMED: v2:31 names N-pod's 24 random directions.
51. Obs. 11, filled. CONFIRMED (items 65–69).
52. Obs. 12. 1185–1187. CONFIRMED: v2:33's (5) has "the pod budget **8 h**" and "the cap itself is set at LOCK-s
    v1.0 after G-TIME-s", which the typed quotation gives exactly.
53. Obs. 13, in the disposition's words. 95–96. CONFIRMED as carried (against LOCK-n.md: item 60).
54. Obs. 14. 1259–1264. CONFIRMED as carried: v2:132's steps 8–10; bld:11; s_sessions.py:14 names `gver`, `gtime`
    and `campaign` (the order's last sentence: item 64).
55. Obs. 15. 1248–1251. CONFIRMED as carried: schema.py:668 (the refusals' sentence: item 63).
56. Obs. 16, no change. CONFIRMED: the brief's rule 2; gen.sh:23 runs `S/lock/derive`'s copy, not F2's;
    `F2/raw/grant_body.txt` lines 11–13 record the `cmp` with derive/run_order.json.
57. Departures 1 and 2, noted. CONFIRMED: as L1-B classed them.
58. Coverage. CONFIRMED: every finding not CONFIRMED and every observation of both reports is disposed of, and the
    heads' counts hold (L1-A 31 of 38 CONFIRMED; L1-B 109 of 126; the carry list 38 of 39, R20 with item 98).

### C. The changed typed claims, by section
Where each changed claim is checked: the preamble, items 25 and 59 (obs. 13, 14); §0, the map 28, the generated
bullet 9–14, 29–31 and 70–75, the conventions 41, 42, 53 and 60; §3, items 50, 24 and 8; §4, 17 and 32 (and 65,
68); §5, 43, 23, 66, 67 and 68; §6, 33 and 34; §7, 44; §12, 35; §14, 36; §16, (a) 52, (b) 37, (c) 38, (d) 39, (f) 46
and 61 (obs. 9), the closes 47 (obs. 10), the close lines 26, 48 and 62; §17, 40, 55 and 63; §18, 54 and 64 (obs.
11, 12). The claims not settled there:

59. "(whole in Code's block, `results/raw/2026-12-07_s-lock-v0_1_code-to-design.md`)". 11–12. NOT CHECKABLE:
    `F2/block/block.md` line 27 gives the message "whole, verbatim", but the message is in no source here and the
    path is not yet in the repository (the block is L2-B's).
60. "`L:N` LOCK-n.md's (the file holds v1.0's sections, then v0.1's text from L:537 on; "LOCK-n §3" is v0.1's §3,
    L:655)". 95–96. IMPRECISE: v1.0 is L:1–395; v0.1's text opens at its title, L:396, with its status and
    conventions to L:536; L:537 is v0.1's §0, and L:655 its §3. Proposed: "`L:N` LOCK-n.md's (the file holds v1.0's
    sections, L:1–395, then v0.1's text from its title at L:396, its §0 at L:537; "LOCK-n §3" is v0.1's §3,
    L:655)".
61. (f), "the module's docstring (runner.py:33–34) and a self-test case's label (selftest.py:721) keep the same
    words". 1212–1213. IMPRECISE: neither holds "the arm of the read it fired at"; runner.py:33–34 has "the arms
    with a trial in the tile, and the firing read's, for a binomial fire", selftest.py:721 "a binomial fire's scope
    holds the arms with a trial and the firing read's": the clause runner.py:159–160 calls n's SCOPE's, in other
    words. Proposed: "the module's docstring (runner.py:33–34) and a self-test case's label (selftest.py:721) keep
    the same clause in their own words ("and the firing read's")."
62. "that request (2026-12-06, Code's message; not in the repository) named this one". 1229–1230. NOT CHECKABLE:
    R:123–131 records the request's third version and its grant on 2026-12-06, not its words.
63. "an identity whose draws or run order differed from the package's would be refused (schema.py:637–638,
    :661–662), which (e)'s assertions would catch earlier, at the command's build (§16 (e))". 1250–1251. IMPRECISE:
    the run order is checked at every stage (schema.py:637–638), the draws only at a stage of record (inside :649's
    block, :661–662; `PINNED_STAGES` is campaign and time, :45); (e)'s two assertions are the campaign command's and
    hold its draws and directions, not the run order. Proposed: "At step 8 the driver builds the real identity from
    the lock's pins (schema.py:668): one whose run order differed from the package's is refused at any stage
    (schema.py:637–638), and one whose draws differed, at a stage of record (schema.py:649, :661–662); for the
    campaign, (e)'s assertion would catch the draws earlier, at the command's build (§16 (e))."
64. "Building the campaign's command at that point is Code's order; the sources fix the rest." 1263–1264.
    IMPRECISE: the sources put the three commands at step 8 with the box's characterization pins
    (s_sessions.py:14–15; bld:44) and PI-2's PASS before G-TIME-s (bld:11); none puts a build after PI-2's box half,
    or `gver`'s before G-TIME-s; only `gtime`'s before G-TIME-s follows (G-TIME-s runs through its command, bld:37).
    Proposed: "Building the three commands at that point, after PI-2's box half and before G-TIME-s, is Code's order
    (the sources put them at step 8, s_sessions.py:14, and G-TIME-s needs `gtime`); the sources fix the rest."

### D. The fill
65. K18's two lists (343–344) against `F2/run/raw/rider_out.txt` lines 3 and 4. CONFIRMED: equal byte for byte,
    order kept; `fid_equal True` (345) is line 5, `numpy 2.5.1` (346) line 1.
66. The planned sizes (422–423) against lines 9 and 10. CONFIRMED: equal byte for byte; draft 2 states them nowhere
    else (a search for each figure); block v4's group counts (1046–1047) agree (their sum 51,840 = 324 tiles of 160).
67. The run order's units (434, "1,920") and sha256 (439) against lines 7 and 8. CONFIRMED.
68. Where the values came from: 87–88 (read once the after-check had passed), 85 ("to the rider's print"), 339 ("as
    the rider printed them"), 419 ("as the rider prints them"), 435 ("the package's own function printed the
    same"). CONFIRMED: `after.txt` ends "AFTER PASS", `check.txt` "CHECK PASS", `rider_out.txt` "RIDER PASS",
    `rider_exit.txt` "exit 0", and `rider_err.txt` is empty; gen.sh:187 (the condition), :188–191 (the asserts),
    :192–197 (the reads, by prefix), :198–202 (the filled texts); rider.py:44 prints `schema.run_order_sha256()`.
    `RUNRAW` (gen.sh:22) is `S/lock/run/raw`, not F2's copy (obs. 4).
69. HOLEs left. CONFIRMED: two, 110 (the convention's) and 740 (step 8's `weights_sha256`, `cap_ms`,
    `backend_identifier` and `pod_id`), none of which the rider prints.

### E. The generator's account (§0, 72–91)
70. Clause 1, the means (72–73). CONFIRMED: gen.sh is bash; it runs awk, sed, `jq`, git, `shasum`, grep, cut, tr,
    wc, tail, sort, uniq, od, ls and printf, and the two derive scripts (bash: git, cat, cut, tr, wc, printf,
    `shasum`); no other interpreter; HEAD asserted (gen.sh:32–33). See obs. 3.
71. Clause 2 (74–75). CONFIRMED: gen.sh:44–54 (per file: tracked, `shasum`, `wc -l`, `git log -1 --format=%h`); the
    tree clean at :34. See obs. 5.
72. Clause 3, the quotations and blocks (76–79). CONFIRMED: five Q tokens not behind `>` (lock.tmpl 35, 235, 624,
    683, 689: `rt6_rest`, `v2_rkeys`, `ren_st`, `v2_hold`, `r_nomove`), whose spec ranges are rt6 18, v2 52, ren
    330–336 (found at 335), v2 33 and R 48, the clause's five anchors; 78 behind `>`; 83 in all, quotes.spec's 83
    entries; the start found once in its range and the anchor where found (gen.sh:60–80); 35 blocks from
    blocks.spec (gen.sh:85–95), four set behind `>`. See obs. 6.
73. Clause 4, the record values (80–82). CONFIRMED: gen.sh:100–146 (each field by `jq`, against its pin where the
    code has one) and :148–152 (`TAU`, `RHO`: each counted once, its value and line). See obs. 7.
74. Clause 6, the manifest and the closure (86). CONFIRMED: gen.sh:160–176 (ren:538–549, 12 lines; ren:354–364, 11;
    each line's sha256 against the file at HEAD).
75. "Code typed the prose, with the counts and constants it states inline, the dates (all but G-POOL's in §2, …)
    and the map." 90–91. IMPRECISE: read whole, "the counts and constants it states inline" takes in 1,920, `TAU`,
    ρ, 175, 649, PASS and numpy 2.5.1, which clauses 4 and 5 give to the tool. Proposed: "Code typed the prose, with
    the other counts and constants it states inline, the dates (all but G-POOL's in §2, which the tool reads from
    `gpool.json`) and the map."
76. The output's checks, on draft 2. CONFIRMED: widest line 117 characters (1234) outside fences, quotations, tables
    and link lines, by UTF-8 lead bytes; no tab; no double blank line outside fences; 70 fence lines in 35 pairs,
    each opened `text` and closed; a final newline; no CR or trailing blank; residual scan, no match; the guard
    words only in content (464, 825). These are the kinds of check gen.sh runs on its output (from its line 242).
Clauses 5 and 7 are items 13, 14 and 68.

## Observations

1. G1 (gen.sh:34): the clean check now uses the list of record's bare `git status --porcelain`, its `??` lines
   dropped by grep; the same test as before; no disposition names it, and it changes no byte of the draft.
2. G14 (gen.sh:251–253): the residual pattern is bracketed, widened (an id-shaped hex run, an e-mail form) and made
   case-blind; no disposition names it, and draft 2 passes it. But it spells the user name and two session ids'
   fragments with only their first character bracketed (F1's copy spells them plain): a raw that quotes `gen.sh`
   whole (block.md line 170: "whole in the values-check raw") carries them readable, and the same pattern does not
   match its own bracketed text. Mask them in the copy the raw quotes, or build the pattern from pieces at run time.
3. gen.sh's header (lines 2–3, 16) is narrower than §0's account: "bash, awk, jq, shasum and git …; no
   interpreter", and the rider window "fills K18's draws" (it fills the planned sizes too). The raw will quote it.
4. `RUNRAW` and `DERIVE` (gen.sh:22–23) name `S/lock/run/raw` and `S/lock/derive`, not F2's copies: draft 2's values
   equal `F2/run/raw` (items 65–67), and that the live folders equal the frozen ones is outside this check's
   sources. A regeneration from F2 reads the live folders.
5. Clause 2's "every sha256" is wider than the hashes loop: `code_forms_sha256` (by `jq`, clause 4), the package's
   digest and `run_order_sha256` (derivations, clause 5) do not come from a file's bytes. Perhaps "every file's
   sha256".
6. Clause 3: one blockquote, 555 (G-ANL-s's `basis` string; lock.tmpl:412 `{{V:ganl_basis}}`), is a record field
   placed by `jq`, not found in a source's line range. And "v2:33" in the clause names §12's generated quotation
   (940), while §16 (a)'s new v2:33 quotation (1186–1187) is typed; "v2:33 (§12)" would say which.
7. Clause 4: the tuple count is placed by `jq` with only its form checked (gen.sh:146); the analyzer holds 649 as
   literals (s_analyze.py:1039, :4105), not a named pin. If "its pin in the code" takes in such literals, a
   comparison is owed; if not, none.
8. The quoted short forms (104–106) name rd6's, c1's, raw5's and v2's, but LOCK-n's quotations keep their own:
   R:6987–6988 at 1139 (RESULTS.md at LOCK-n's time) and schema.py:453 at 1203 (n's schema). Perhaps "the quoted
   text's own short forms stand", with LOCK-n's named.
9. D26 renames (f)'s heading ("A docstring's words." to "n's words kept in the code's text."), which no disposition
   names; it follows L1-B obs. 6's change and changes no meaning.
10. The closes' "The forms as built, the two join classes' cases, the import guard and `take_answer` (bld:40–42)"
    (1223) reads as four things; the sources have three (bld:40 the cases, bld:41 the guard, bld:42 `take_answer`),
    and "the forms as built" are the guard's and `take_answer`'s (rd6:46; carry list R18). Perhaps "The two join
    classes' cases, and the import guard's and `take_answer`'s forms as built (bld:40–42): §9."
11. §10 lists "a decode-only G-VER (s) trial" among PI-2's box-half checks (R:2384–2389), and `STAGES` holds
    `gver-trial` (schema.py:44); §18 builds `gver` after PI-2's box half. If the trial runs through that command,
    the order inverts; say which.
12. §18's "built with the step-8 pins" (1261–1262) is not defined: 740's step-8 pins include `cap_ms` (the PI's
    cap), which comes after G-TIME-s in §18's own order, and c1:19 has the campaign command take its cap from the
    lock (v1.0), not at its build. Say which pins each build carries.
13. Two numberings: this check's brief calls the 1,275-line file draft 2 (L1 checked draft 1, 7bbeb509…8880), while
    the file says "Draft 1, PI date 2026-12-07" (16), Code's block names it `…_draft-1.md` (block.md line 126) and
    keeps "draft 2" for a later amendment (its line 207). The values-check raw will carry both; say there which is
    which, or write "Draft 2" here.
14. The preamble's list of what the commit carries (14–15) omits the block it now cites (12), and the draft and
    values-check raws, which block.md lines 201–204 put in the same commit (Code's Q3 for the seat); if the seat
    takes that reading, the list could name them.

## Commands, by kind
- Read tool: the brief (whole, first); `F2/vc/dispositions.md`; both L1 reports (Read and `sed -n`); `F2/draft.md`
  (ranges); `F2/gen/gen.sh`, `F2/gen/quotes.spec`, `F2/kit/rider.py`, `F2/req/request_v1.md`.
- shasum: `-c` of each manifest from inside F1 and F2, at the start and at the end; digests of the brief, the drafts
  and the dispositions file, abbreviated with `cut` (one recomputation also by awk's `substr`, the same value).
- git, the list of record's item 1 only: `git log --format=%H -n 1`; the bare `git status --porcelain`, piped to
  /usr/bin/grep.
- diff: the two drafts, and each of F1/gen's five files against F2/gen's, with awk and grep to select hunks.
- Reads of named files: `sed -n` and `cat -n` ranges of the repository files the draft names (the package's files,
  `m/keys.py`, `n/schema.py`, `scripts/s_sessions.py` and `scripts/s_analyze.py`, LOCK-n.md, v0.2, rd6, rt6, c1,
  raw5, ans, bld, ren); RESULTS.md by `sed -n` ranges only (one /usr/bin/grep over a range's output); F2's block,
  raw, req, kit, test, derive and run files.
- jq: fields of `data/s/pool/gpool.json` and `data/s/gates/G-ANL-s.json`.
- Listings, name-only: `ls -A` of `valence_core/s` and of F2's folders.
- Text tools: /usr/bin/grep on named files only (guard-word patterns bracketed and quoted); awk (widths by lead
  bytes, blank lines, fences, the template walk, token counts; and this report's widths, from stdin); `wc -l`;
  `wc -c` of one scratch file and of a string; cut, tr, sort, uniq, od, tail, printf.
- No interpreter but `shasum` and `jq`; no script, generator, checker or self-test run; nothing written; no model,
  pod, remote volume or network; no output passed the display limit.

## Departures
None.

## V4. Report `report_L2B`, as returned

# LOCK-s v0.1: blind values-check L2-B (report v1)

140 items: 119 CONFIRMED, 6 IMPRECISE, 1 FAIL, 14 NOT CHECKABLE; 12 observations. Brief sha256 45319d0a…6e6f.

Checked: `F2/block/block.md` (4caafeeb…4b9e, 274 lines), `F2/raw/rider.md` (24a8163c…34d2, 721 lines) and the
fill, against `F2/draft.md` (588987bf…699a, 1,275 lines), `F2/run/raw`, `F2/kit`, `F2/req`, `F2/test`,
`F2/gen`, `F2/derive`, `F2/vc`, the sweep and counts files, F1 and the repository at HEAD. Manifests: 39 of 39
OK from inside F2 and 13 of 13 OK from inside F1, at the start and at the end; HEAD and origin/main `87e8bcd`
(the full id the brief gives). "Block N", "raw N" and "sweep N" are lines of `F2/block/block.md`,
`F2/raw/rider.md` and `F2/block/sweep_153271.txt`; rd6, rt6, raw5, c1, v2, ren, L and R are the draft's §1
short forms; "draft N" is a line of `F2/draft.md`.

## A. The block

Header (block 1–12)

1. Title; "n-build's raw, PI date 2026-12-07" (block 1, 3). CONFIRMED: the brief (line 3) names Code as the
   n-build session; the go message dates the PI's "Push both" 2026-12-07 (block 31).
2. rd6 by path, full sha256 and commit; its routing block's item 4 at rd6:71 (block 3–5). CONFIRMED: the file's
   `shasum` equals the full value; `git log --format=%h -n 1 -- <path>` gives `87e8bcd`; rd6:71 is item 4.
3. The quotation of item 4 (block 5–7). CONFIRMED: word for word at rd6:71.
4. The PI's own line for item 5, "Route as given" for the rest (rt6) (block 7). CONFIRMED: rt6:12 (the PI's
   amendment of v0.2 §0.9 (6)) and rt6:18.
5. The go opened the draft once push #42 had put `87e8bcd` on origin (block 8). CONFIRMED: `F2/block/go_body.txt`,
   its first line ("Push #42 is done … d38c004..87e8bcd") and its last paragraph.
6. The four files placed untracked under `results/raw/` before the PI, by raw5:54, its words quoted (block 8–11).
   CONFIRMED: the quoted words are at raw5:54 (`grep -F`). The placement is a later step, not checked here.
7. Nothing committed or pushed; Code stops for the seat and the PI (block 11–12). CONFIRMED as of this check: HEAD
   and origin/main are `87e8bcd`; the block, the draft and the raw are scratch files.
8. Calendar dates only; the short forms are the draft's §0 and §1 (block 12). CONFIRMED: no clock time in the block
   (a scan: 0); each short form the block uses is defined at draft 104–111 or 113–139.

§1 (block 14–23)

9. Two commits on origin since push #42 (`d38c004..87e8bcd`, the PI's "Push both", 2026-12-07) (block 16).
   CONFIRMED: `git log --format=%h -n 3` gives 87e8bcd, 7d662bb, d38c004; go_body lines 1, 3 and 5.
10. `7d662bb`, n-build's 5a: the two join-class merge cases on commit R's `selftest.py`, 245 of 245, the render of
    record (`data/s/ids/`; ren) (block 20). CONFIRMED: its subject; `git show --name-only` names three files under
    `data/s/ids/`, ren and `valence_core/s/selftest.py`; R:123 gives the window as n-build's.
11. `87e8bcd`, the coordinating session's notes, committing rd6 and rt6 unchanged, with the dated note on v0.2
    §0.9 (6), rd6's item 5 (block 21). CONFIRMED: its subject; `git show --name-only` names RESULTS.md, rd6, rt6
    and the notes values-check raw (observation 7); the note at R:42–48; rd6:72 is item 5.
12. HEAD is `87e8bcd`, origin's main (block 23). CONFIRMED: `git log --format=%H -n 1`, at HEAD and at origin/main.

§2 (block 25–122)

13. The go, whole and verbatim (block 27–35). CONFIRMED: block 29–35 less the "  > " prefixes equals go_body.txt
    (7 lines, no final newline); `diff`, none.
14. The dates of the go, the request and the grant, 2026-12-07 (block 27, 41, 44). NOT CHECKABLE: the messages are
    in the transcript; consistent (the go dates the PI's word 2026-12-07; the request's line 1, raw 442, cites
    "your message of 2026-12-07").
15. rd6:45's words "the fidelity keys `s-fid` and `s-fid|R`, their draws pinned" (block 37). CONFIRMED: rd6:45.
16. The draws: the first 16 of `s-fid`'s permutation of 160 and the first 4 of `s-fid|R`'s of 40, numpy streams
    under m's key function (plans.py:70–78; schema.py:600–604) (block 37–39). CONFIRMED: plans.py:71 and 76–77;
    schema.py:602–604, `stream` imported from m's keys module.
17. "no shell form gives them, and no committed raw prints them" (block 39–40). NOT CHECKABLE: the first is a
    reading; the second needs a tree-wide content search, barred in this check.
18. "The draft computes everything else without an interpreter (§3 below)" (block 40). IMPRECISE: the generator
    also takes `fid_equal`, the numpy version and the planned sizes from `rider_out.txt` (gen.sh lines 194–197), as
    block 165–166 says of the sizes; each of those lines was declared before the window and byte-checked by after.
    Corrected: "The draft computes everything else without an interpreter, but for the lines it takes from the
    same print, each as the request declared it: `fid_equal`, the numpy version and the planned sizes (§3 below)."
19. The request: Code's message; one model-free Python call on `87e8bcd`, the second of check, rider and after;
    eleven lines declared, the draws by form only; `request_v1.md`, 102 lines, 78ac2873…dbbb; whole in the raw's §4
    (block 41–43). CONFIRMED: request lines 20–34 and 45–68; `wc` and `shasum` of `F2/req/request_v1.md`;
    raw 442–543.
20. The grant: as request v1 has it, after PRECHECK PASS, one observation and no change asked (rider.py imports
    `stream_known_answer` from `valence_core.m.keys`, its line 24; a module among the ten; the closure as
    declared) (block 44–47). CONFIRMED: grant_body.txt (raw 17–24, 38–40); rider.py line 24; request lines 23–24.
21. The grant verbatim in the raw's §1; the raw's §4 gives the account the grant asked for (block 47–48).
    CONFIRMED: items 109 and 129.
22. The calls: each its own and once, on `87e8bcd`; check CHECK PASS, exit 0; rider exit 0 (stdout 11 lines,
    stderr 0 B, 0 s); after AFTER PASS, exit 0, the repository as at check (block 49–50). CONFIRMED: sweep 354–356,
    one call each, in order; check.txt, rider_out.txt (11 lines), rider_err.txt (0 bytes), rider_exit.txt,
    rider_elapsed.txt, after.txt (line 4, last line); run.sh keeps check.txt and after.txt only at exit 0 (its lines
    120–126, 130–134).
23. The end notice "rider window ended, exit 0" (block 50–51). NOT CHECKABLE: a message; sweep 358 is one
    SendMessage right after the three calls, its text not shown; the grant fixes the form (raw 21).
24. W/raw whole, as the request's "THE OUTPUT'S USE" has it: HEAD's print, check's log, the rider's four captures,
    after's log kept only on its PASS (block 52–54). CONFIRMED: request lines 69–72; run.sh lines 65, 76–79,
    120–126 and 134; `F2/run/raw` holds these seven files and `after.part`.
25. Masked, the mask changing nothing; `after.part` equal to `after.txt` by `cmp` and not repeated (block 54–55).
    CONFIRMED: `cmp` of the two, equal; items 136–137.
26. `head.txt`: 1 line, 41 bytes, sha256, content (block 57–61). CONFIRMED: `wc -l`, `wc -c`, `shasum` (the full
    value) and the content (`diff`).
27. `check.txt`: 4 lines, 335 bytes, sha256, content (block 63–70). CONFIRMED, the same way.
28. `rider_out.txt`: 11 lines, 487 bytes, sha256, content (block 72–86). CONFIRMED, the same way.
29. `rider_err.txt`: empty, 0 lines, 0 bytes, sha256 (block 88). CONFIRMED: the empty file's digest.
30. `rider_exit.txt`: 1 line, 7 bytes, sha256, content (block 90–94). CONFIRMED.
31. `rider_elapsed.txt`: 1 line, 12 bytes, sha256, content (block 96–100). CONFIRMED.
32. `after.txt`: 5 lines, 354 bytes, sha256, content (block 102–110). CONFIRMED; items 26–32 follow the order of
    fill_block.sh's loop (its line 28).
33. K18's draws as the draft's §4 pins them, sixteen distinct in 0..159 and four in 0..39 (block 112–113).
    CONFIRMED: rider_out lines 3–4 (16 distinct, largest 159; 4 distinct, largest 16); after.txt line 2; draft §4.
34. `fid_equal True`: `fid_sample()` equals `fid_sample_of_record()` (block 113). CONFIRMED: rider.py lines 34, 37.
35. Lines 1–2 and 5–11 byte-equal to the nine declared (block 113–114). CONFIRMED: `cmp` with
    `pred/rider_fixed.txt`, equal; after.txt line 1.
36. The units, 1,920, and the sha256 equal the shell derivation's; the generator asserts both (block 114–115).
    CONFIRMED: gen.sh lines 179–191.
37. 51,840 and 20,160 are v2:64's figures (§2.6) (block 115–116). CONFIRMED: both at v2:64, the §2.6 paragraph.
38. The rest as the request predicted and the pre-check re-derived (block 116–118). CONFIRMED: rider_out lines
    9–10 equal `pred/rider_fixed.txt` lines 7–8; the grant (raw 29–30); 4 × 2,880 + 4 × 1,440 + 2 × 17,280 =
    51,840, and 51,840 − 2,560 = 49,280.
39. The raw: its name, 721 lines, 38150 bytes, sha256; what it quotes, masked; t2 33 of 33 (block 119–122).
    CONFIRMED: `wc` and `shasum` of `F2/raw/rider.md`; its §§1–5 (C). The name is the placement's, still to come.

§3 (block 124–180)

40. The draft: its name, 1275 lines, 105109 bytes, sha256, byte-identical to the `LOCK-s.md` the commit would place
    (block 126–127). CONFIRMED: `wc` and `shasum` of `F2/draft.md`; the placement is Q3's plan (block 202–203);
    the name: observation 5.
41. §0 quotes v2:74 and the seat's §3 whole and maps them (block 128). CONFIRMED: draft 23 equals v2:74 and draft
    27–32 equal rd6:42–47 (rd6's §3, its heading to its last line), by `cmp`; the map follows in §0.
42. The map's 21 rows (block 130–152). CONFIRMED: each row's item and section as draft §0's map has them; each
    section's heading (draft 141–950) fits its row.
43. §14 to §18 (block 154–155). CONFIRMED: draft headings at 962, 1135, 1178, 1237 and 1253.
44. A generator in scratch: `gen.sh`, a template, three specs; bash, awk, sed, `jq`, git, text tools; no
    interpreter but `shasum` (block 156–157). CONFIRMED: `F2/gen` (gen.sh, lock.tmpl, hashes.spec, quotes.spec,
    blocks.spec).
45. Sha256s, line counts and last commits from the bytes at HEAD (tracked, clean) and `git log`; HEAD's id typed
    and asserted (block 157–159). CONFIRMED: gen.sh lines 32–36 and 50.
46. Every blockquote and five inline quotations found once in range, the anchor where the tool found it; the other
    inline quotations typed (block 159–160). CONFIRMED: lock.tmpl places all 83 quotes.spec entries, 78 as
    blockquote lines and 5 inline (rt6_rest, v2_rkeys, ren_st, v2_hold, r_nomove); gen.sh lines 60–80 fail a start
    missing or repeated in the range and record the lines where it was found.
47. Every block of lines from the file's bytes (block 160–161). CONFIRMED: blocks.spec and gen.sh.
48. gvec's, G-POOL's and G-ANL-s's fields by `jq`, equal to the code's pins where they exist; the check counts equal
    to `EXPECTED_CHECKS` (block 161–162). CONFIRMED: gen.sh (G-POOL at its lines 120–129).
49. n's `TAU` and `RHO` from their lines (block 162). CONFIRMED: gen.sh reads them from n's schema.py.
50. The package's digest by a shell derivation, equal to 5a's print (block 162–163). CONFIRMED: derive/package.sh
    and gen.sh; equal to ren:353.
51. The run order's units and sha256 by a shell derivation, equal to the declared values and to the rider's print
    (block 163–164). CONFIRMED: gen.sh lines 179–191.
52. 5a's manifest and the closure, each line equal to the file at HEAD (block 164–165). CONFIRMED: gen.sh
    (ren:538–549, 12 lines; ren:354–364, 11 lines).
53. K18's draws and the planned sizes from the rider's stdout once after passed (block 165–166). IMPRECISE: gen.sh
    lines 187–197 take `fid_equal` and the numpy version from the same print too.
    Corrected: "and K18's draws, `fid_equal`, the numpy version and the planned sizes, from the rider's stdout
    once the after-check passed."
54. The checks on the output (block 166–168). CONFIRMED: each is in gen.sh (two more are not listed: observation 6).
55. A second run gives the same bytes, on draft 1 and on the filled draft (block 168–169). NOT CHECKABLE: the sweep
    shows the `cmp` commands (sweep 224, 469, 471), not their results.
56. Code typed the prose, the inline counts and constants, the dates but G-POOL's, and the map (block 169–170).
    CONFIRMED: gen.sh fills one date, G-POOL's (`jq -r '.date'`, its line 126); the rest is lock.tmpl's text.
57. The generator, template, specs and two derivation scripts whole in the values-check raw (block 170). NOT
    CHECKABLE: that raw is built after this check; build_vcraw.sh's tool list names exactly these seven files.
58. Subagents with no interpreter but `shasum` and `jq`; reports whole in the values-check raw with dispositions
    (block 171–172). CONFIRMED: sweep 162–163 (two Agent calls); report_L1A.md line 224, report_L1B.md line 428;
    build_vcraw.sh takes both reports byte for byte and the dispositions.
59. L1-A on the generated values and the form, on draft 1 before the fill: 38 items, 31, 7, 0, 0; 9 observations
    (block 173–174). CONFIRMED: report_L1A.md line 3; dispositions line 3; it checked `F1/draft.md`
    (7bbeb509…8880, 1,234 lines), whose rider values are HOLEs (its lines 323–330, 402–406, 418).
60. L1-B on the typed claims, the carry list and the readings: 126 items, 109, 12, 1, 4; 16 observations; no FAIL
    in the carry list; the FAIL, item 45, corrected (block 175–178). CONFIRMED: report_L1B.md line 3; dispositions
    line 54; its section B, the carry list, ends "No FAIL in B." (line 369); item 45 (line 117); draft 280–283.
61. L2's slot, the block's one HOLE (block 179–180). CONFIRMED: the block's only `**HOLE**`.

§4 (block 182–207)

62. Q1 (block 184). CONFIRMED: a question; its object is the file of block 126–127.
63. Q2's frame: §16's readings, none adjudicated, each strikable until v0.1's commit (block 185). CONFIRMED: draft
    1180, and 110–111 ("not a ruling").
64. (a) (block 186–189) says no more than §16 (a) (draft 1182–1188). CONFIRMED. Premises: v2:33 (5), "the pod
    budget **8 h**"; `PINNED_STAGES = ("campaign", "time")` at schema.py:45.
65. (b) (block 190–192), against §16 (b) (draft 1189–1195). CONFIRMED. Premises: "a form that changed says so in
    its own name" at raw5:37 (amendment 2) and c1:25 (note 4); rd6:45 names `s-identity-v2`.
66. (c) (block 193–194), against §16 (c) (draft 1196–1198). CONFIRMED. Premises: `LOCK_LINE` at s_analyze.py:108,
    commented "PIN-n-26's form"; L:1234–1235 ("two whole lines"); n's route line at L:1239.
67. (d) (block 195–196), against §16 (d) (draft 1199–1207). CONFIRMED. Premises: L:1135–1137 (G-TIME-n under
    LOCK-n v0.1); L:184–185 (G-VER's record carries `pins.lock_sha256`).
68. (e) (block 197–198), against §16 (e) (draft 1208–1210). CONFIRMED.
69. (f) (block 199–200), against §16 (f) (draft 1211–1214). CONFIRMED. Premises: runner.py:159–160
    (`Monitors.evaluate`'s docstring), runner.py:33–34 (the module's docstring), selftest.py:721 (a case's label).
70. Q3: one commit after the seat's read and the PI's word, in a window the coordinating session checks; its
    contents; the other reading, LOCK-m-F3's two commits; an amendment makes a draft 2 (block 201–207).
    CONFIRMED: raw5:54; go_body's last paragraph ("Its commit … go through a window request checked by me");
    draft 1229–1235 (n-build's two close lines, each naming the seat's raw by path and full sha256; R:72–74);
    LOCK-m-F3 v1.0's draft raw last committed at `81a40b4`, `LOCK-m-F3.md` at `a89a4fa`.

§6 (block 250–266)

71. The pod hold lifted (draft §12); nothing on the pod before v0.1's commit; from it, step 8 on the coordinating
    session's windows (block 252–253). CONFIRMED: rt6:12; draft 938–949 (R:48's words); go_body's last paragraph.
72. The HOLEs that stay, step 8's four pins, in the campaign command's build (draft §8) (block 254–255).
    CONFIRMED: draft 740–742, the draft's one HOLE mark besides its convention line (110).
73. What v0.1's commit closes is §16's list (block 256). CONFIRMED: draft 1216–1235.
74. The draws are the package's own; a stage reads neither from the lock (draft §17) (block 257–258). CONFIRMED:
    draft 1248–1251.
75. The known answer's order (block 259–263). CONFIRMED: runner.py:231 calls `check_identity` before 232–234; at a
    stage of record `check_identity` compares with `fid_sample_of_record()` (schema.py:649, 661); records.py:108;
    schema.py:601 leaves the answer to the caller; draft 280–283; L1-B's item 45 and observation 5. The last
    sentence is Code's reading, marked as such.
76. One time of day in the draft, in §13's quotation of v2:125, kept verbatim; Code's own text holds none (block
    264–266). CONFIRMED: a time-of-day scan of `F2/draft.md` matches line 954 alone, that quotation; L1-A's item
    35 and observation 4.

§7 (block 268–274)

77. The order after the seat's answer (block 270–274). CONFIRMED: draft §18 (1259–1264), the same steps in order;
    "(e)'s two assertions if the seat takes them" follows §16 (e); D_s 2026-12-31 (draft 954, 958; v2:125).

## B. The block's departures (§5, block 209–248)

78. Declared in the request, its lines 92–101, whole in the raw's §4 (block 211–214). CONFIRMED: request lines
    92–101 name each class as the block lists it; raw 442–543.
79. The request's line 102, quoted (block 215–216). CONFIRMED: equal to request line 102, its "- " aside.
80. The calls from record 32572 on and the held sweep are the coordinating session's (block 216–218). CONFIRMED:
    its entry at `87e8bcd` (R:24–250): R:226–228 send "Its calls from record 32572 on" to its next notes entry;
    R:150 and R:229–230 hold its sweep.
81. The anchor "R:227–228" (block 217). IMPRECISE: the quotation's first word, "Its", ends R:226; the held sweep
    is on other lines.
    Corrected: "(its entry at `87e8bcd`, R:226–228: "Its calls from record 32572 on … go to its next notes
    entry"; the held sweep, R:150 and R:229–230)"
82. The sweep from the record after the request's to its own call, 502 tool calls (block 219–220). CONFIRMED: 502
    lines of three fields, records ascending from 153283 to 157394; the request's record is 153270
    (build_rider.sh line 14); sweep 502 is the sweep's run; the tools sum to 502 (286 Bash, 123 Edit, 63 Read,
    14 Write, 7 update_plan, 4 ReadNotifications, 2 Agent, 1 SendMessage, 1 ToolSearch, 1 wrap_up).
83. `git status --porcelain --untracked-files=no` once by hand (block 221). CONFIRMED: sweep 8 alone.
84. The same form inside the generator's sixth run, the bare form filtered from its seventh (block 221–222).
    CONFIRMED: run 6 (sweep 154) used the gen.sh frozen at sweep 157 with no edit between, its line 34 holding the
    form; edits at sweep 221–222 precede run 7 (sweep 224); line 34 of `F2/gen/gen.sh` runs the bare form, its
    output filtered by `grep -v '^??'`.
85. The same form inside each of runs 1–5 (block 221–222). NOT CHECKABLE: gen.sh was written at sweep 67 and
    edited at 68–74, 81, 82, 85, 120 and 127, around runs 1–5 (sweep 88, 122, 125, 128, 137); the edits' content
    is not in the sweep.
86. `git log --format='%h %ad' --date=short -- <path>` over v2, n's schema.py and primitive.py, author dates (block
    222–224). CONFIRMED: sweep 35. Every other git form typed by hand is in item 1 (sweep 8's other two, 14, 22,
    210, 227).
87. Seven bare `cd`s, five of them visible (block 225–227). CONFIRMED: sweep 78, 80, 82 and 86 (into the draft's
    scratch folder) and 211 (into the repository); the `cd`s at sweep 157, 210 and 227 are in subshells.
88. The four's parenthetical (block 225–226). IMPRECISE: sweep 78 is a `sed -i` of quotes.spec; 80 an `od -c` of a
    blocks.spec line; 82 `sed -i` of blocks.spec and of a comment line in gen.sh; 86 two `printf`s appending to
    blocks.spec and to quotes.spec.
    Corrected: "four into the draft's scratch folder (`sed -i` edits of `quotes.spec`, of `blocks.spec` and of a
    comment line in `gen.sh`; an `od -c` of a spec line; two `printf`s appending to `blocks.spec` and
    `quotes.spec`)"
89. One into the repository's root before a `wc` and a `grep` on absolute paths (block 226–227). CONFIRMED: sweep
    211.
90. Two at the head of the commands reading LOCK-n.md, v0.2 and RESULTS.md, dropped by the transcript (block
    227–230). NOT CHECKABLE: sweep 497–498 read those files by relative paths with no `cd` in their text, as the
    block says.
91. The memory folder reached twice by Bash, no marker word (block 231–233). CONFIRMED: sweep 142 (`ls` piped to
    `grep` for three names) and 318 (`wc -l` of one file by its path).
92. The transcript read in 34 commands (block 234). CONFIRMED: the 34 sweep lines whose text sets `J` (164–170,
    178, 179, 183–185, 187, 188, 194, 201, 228–230, 248, 252–254, 260, 348, 349, 366–368, 375, 462, 474, 475,
    477); sweep 244, 245 and 247 name `$J` only in patterns over the sweep file.
93. The sweep, 3 runs (block 234–235). CONFIRMED: sweep 239, 460, 502.
94. The rider raw's builder, 5 runs (block 235). FAIL: the sweep shows 4 runs (sweep 195, 198, 206, 372); sweep
    194, 198 and 205 also hold `bash -n` syntax checks of it, which neither run it nor read the transcript.
    Corrected: "(the sweep, 3 runs; the rider raw's builder, 4; the reports' extractor, 2)"
95. The reports' extractor, 2 runs (block 235). CONFIRMED: sweep 261, 376.
96. The programs: `wc`, `grep -n`, `sed -n`, `tail`, `awk`, `seq`, `jq` (block 235–236). CONFIRMED: in the 34 the
    transcript is opened by `grep`, `sed`, `tail` and `wc`, their output piped to `awk`, `seq` and `jq` (and
    `cut`).
97. Five reads over the whole tail with no prefilter (block 236). CONFIRMED: `tail -n +153271 "$J" | jq` at sweep
    167–170 and 248, the tail beginning at the record after the request's.
98. Extracts written unmasked into scratch (block 236–238). IMPRECISE: the four named are there (sweep 183 and
    185, the request; 229–230, the go; 194, a tool id; 368, the grant), as are the builder's records and the
    extractor's two hand-back forms; but sweep 253 also wrote transcript line numbers into `.touch_lines.txt`
    (rd6:58 counts such line numbers among the extracts), and the hand-back forms are the extractor's. The
    contents are not checkable here.
    Corrected: "Extracts written unmasked into scratch: the request as sent, the go message whole, a tool id, the
    grant whole and, once, transcript line numbers (`.touch_lines.txt`); and, by the rider raw's builder and the
    reports' extractor, the records and outputs the builder quotes and the reports' two hand-back forms."
99. Prints: 197 outputs; 137 the file tools' (135 scratch, 2 memory); 12 naming the transcript's or the memory
    folder's path (block 239–242). CONFIRMED: the counts file, 4 + 12 + 6 + 159 + 10 + 4 + 2 = 197; 135 + 2 =
    137; 6 + 4 + 2 = 12 (the 4: observation 3).
100. The other outputs' classes; "tool ids, the coordinating session's id and prefixes of record uuids" (block
     240–243). NOT CHECKABLE: the counts file gives path classes only.
101. One `find` unpruned, in scratch, names only (block 244–245). CONFIRMED: sweep 303, the same command with
     `"$S"` for `<scratch>`; the other three (sweep 157, 255, 327) prune.
102. Otherwise: no interpreter or its name, no guard word, no `rm`, nothing written, staged or committed in the
     repository (block 246–248). CONFIRMED: scans of all 502 lines find none of these, no git write and no
     redirection into the repository; the file tools touch it by 3 Reads only (sweep 190, 212, 214).

## C. The rider window's raw

103. Header: the window for LOCK-s v0.1's draft (v0.2 §8 step 7), one model-free Python call on `87e8bcd`, the
     draws and the run order's figures (raw 3–5). CONFIRMED: v2:132 (step 7, LOCK-s v0.1); run.sh line 76;
     rider_out.txt.
104. The request's and the grant's date, 2026-12-07 (raw 5–6). NOT CHECKABLE, as item 14.
105. The draft pins the draws as rider_out lines 3–4 give them (raw 6–7). CONFIRMED: draft §4's lists.
106. Nothing committed, placed or written in the repository in the window (raw 7). CONFIRMED: after.txt line 4
     (34 untracked paths, no tracked change, as at check); no other call between sweep 354 and 356.
107. The masks `<repo>` and `<scratch>`, on quoted files and outputs only (raw 9–10), and the masking throughout.
     CONFIRMED: `<scratch>` at raw 56, 75, 93, 291, 455, 582, 657 and `<repo>` at 290, consistently; a residual
     scan finds no absolute path, user name, session, tool, agent or task id, email or clock time; raw 565's `<S>`
     names the t2 sed's mask; `<repo>` at raw 212, 224 and `<path>` at 466, 535 are the files' own text
     (observation 4).
108. Each sha256, line and byte count is the unmasked file's (raw 11). CONFIRMED: the four tables match F2's files
     by `shasum` and `wc`, the masked ones included (run.sh, request_v1.md, tests.sh, fake_rider.sh).
109. The grant, verbatim (raw 15–47). CONFIRMED: raw 17–47 less the "> " prefixes equals grant_body.txt (31
     lines); `diff`, none.
110. The calls' text and order (raw 49, 56, 75, 93). CONFIRMED: sweep 354–356, the same commands with `<S>` for
     `<scratch>`.
111. Each exit "as the tool reported it", each output "whole as the tool returned it", the missing final newlines
     (raw 53, 59, 68, 72, 78, 86, 90, 96, 106). NOT CHECKABLE: the transcript; consistent with run.sh and W/raw.
112. Call 1's output (raw 62–65). CONFIRMED: equal to check.txt.
113. Call 2's output (raw 81–83). CONFIRMED: run.sh lines 80–81 print these lines; rider_out 11 lines, rider_err
     0 bytes, rider_exit.txt, rider_elapsed.txt.
114. Call 3's output (raw 99–103). CONFIRMED: equal to after.txt.
115. The end notice, verbatim (raw 108). NOT CHECKABLE, as item 23.
116. §2's roles of the seven files (raw 112–114). CONFIRMED: run.sh lines 65, 76–79, 120–126 and 134.
117. §2's table (raw 116–124). CONFIRMED: the seven sha256s, line and byte counts.
118. `after.part` equal to `after.txt`, quoted once (raw 126). CONFIRMED: `cmp`; one section, `after.txt`.
119. `W/tmp/rider` empty at the raw's build (raw 126–127). NOT CHECKABLE: F2 holds no `W/tmp`; build_rider.sh
     line 53 asserts it (a test an absent folder passes too); after.txt line 3 shows it empty at after.
120. §2's seven sections (raw 129–184). CONFIRMED: each equal to its file; `rider_err.txt` "(empty: 0 B)".
121. §3: `kit.sha256` as the request gave it, each file equal to its line (raw 188–189). CONFIRMED: `shasum -c`
     inside `F2/kit`, OK; the grant's pre-check (raw 25).
122. §3's table (raw 191–196). CONFIRMED.
123. §3's four files, whole (raw 198–425). CONFIRMED: equal to `F2/kit`'s files but run.sh lines 22–23 (`<repo>`,
     `<scratch>`).
124. §4's frame: a naming line, the request between two lines of ten dashes (the message's lines 3–104), a closing
     line (raw 429–431). CONFIRMED: raw 440; 441 and 544, ten dashes each; 442–543; 545.
125. §4's table (raw 433–435). CONFIRMED.
126. The message whole, masked at the request's line 14 (raw 437–546). CONFIRMED: raw 442–543 equal
     request_v1.md but line 14 ("S = <scratch>"); "as sent" rests on build_rider.sh's assertion against the
     transcript's record.
127. The correction of line 102, its quotation and substance (raw 550–554). CONFIRMED, as items 79–80.
128. Its anchor, "RESULTS.md, lines 227-228 at that commit" (raw 553). IMPRECISE: "Its" ends line 226.
     Corrected: "its entry at 87e8bcd (RESULTS.md, lines 226-228 at that commit) sends "Its calls from record
     32572 on" to its next notes entry."
129. The note on the imports (raw 556–559). CONFIRMED: request line 32; rider.py line 24; request lines 23–24
     ("m/__init__ and keys").
130. §5: tests.sh copies the kit per case, points K and W there and puts `fake_rider.sh` in the interpreter's
     line, whose two lists are invented, not the draws (raw 563–564). CONFIRMED: tests.sh lines 13–26 (`mk`);
     fake_rider.sh lines 4–5.
131. The run of record, `tests.sh t2`, piped through sed to print the scratch path as `<S>`, printing none (raw
     565). NOT CHECKABLE: the call precedes the sweep's span; the output (raw 684–718) holds no `<S>`.
132. t1 stopped on a count of "-I -B" that also matched run.sh's header comment, fixed to the call's text before
     t2, the kit unchanged (raw 566–567). NOT CHECKABLE: no source here shows t1; consistent: run.sh lines 18 (a
     comment) and 76 hold "-I -B"; tests.sh line 22 counts the call's text; the kit matches the request's
     manifest.
133. §5's table (raw 569–572). CONFIRMED.
134. tests.sh and fake_rider.sh, whole (raw 576–679). CONFIRMED: equal to `F2/test`'s files but tests.sh line 6
     and fake_rider.sh line 3, masked.
135. The t2 tally, 33 of 33 as expected, TESTS PASS (raw 683–718). CONFIRMED: tests.sh defines 33 cases (12
     `expect` calls outside its loop, 3 in a loop over 7 cases); the 33 output lines are all "ok", in that order,
     each with the want its case declares.

## D. The fill

136. fill_block.sh lists each W/raw file whole, masked, the mask asserted to change nothing (block 52–55).
     CONFIRMED: its lines 23 and 28–42 (the seven files in the block's order; `cmp` of masked against plain; the
     file printed whole; the empty file as a sentence, line 35).
137. `after.part` asserted equal to `after.txt`, and not repeated (block 54–55). CONFIRMED: its line 17 (`cmp -s`)
     and line 16 (after.txt's last line AFTER PASS); `after.part` is not in the loop.
138. `block-1.src.md` and `block.md` differ only at the fills. CONFIRMED: `diff` hunks 57c57 and 58a59,111 (the
     listing, block 57–111), 66c119, 69c122, 73,74c126,127 and 127c180, at the source's six tokens (its lines 57,
     66, 69, 73, 74, 127).
139. The filled values are the draft's and the raw's (block 119, 122, 126–127). CONFIRMED: `wc` and `shasum`:
     1275, 105109, 588987bf…699a; 721, 38150, 24a8163c…34d2.
140. The L2 slot holds the one-line HOLE text (block 180). CONFIRMED: sweep 488 writes it to l2_hold.txt;
     fill_block.sh lines 18–19 and 51–57.

## Observations

1. The tasks folder: sweep 317 (`wc -l`, `wc -c` and `tail -c 1500` of a background task's output file in the
   app's temporary folder) and 346 (`wc -l` of it) are not in §5; rd6:58 classed "the app's tasks folder counted"
   for commit B, and here the file was also read.
2. The notes folder: sweep 477 also lists by `ls` an app folder under the home folder's Library (a session-notes
   folder), outside the repository and scratch; not in §5.
3. The counts file puts 4 of the 197 outputs in no path class; block 239's "local paths with the user's name in
   197 outputs" reads as all 197 printing a path, which the file does not show for those 4.
4. Placeholders that are not masks: `<repo>` at raw 212 and 224 is rider.py's own usage text (its lines 4 and 16),
   and `<path>` at raw 466 and 535 the request's own (its lines 25 and 94), while raw 9 names `<repo>` as a mask.
   A sentence in raw 9–11 would prevent a misreading.
5. The draft's name: block 126 places `F2/draft.md` (1,275 lines) as `…_draft-1.md`, while L1's reports call
   `F1/draft.md` (7bbeb509…8880, 1,234 lines) "draft 1", the brief calls F2's file "draft 2", and Q3 keeps
   "draft 2" for an amendment; block 168 and 173 use "draft 1" for the unfilled file. Both sha256s beside the
   name would settle which file "draft 1" is.
6. The output checks (block 166–168) leave out two that gen.sh and fill_block.sh run (no template token left; no
   tab) and part of their residual set (agent ids, email addresses).
7. `87e8bcd`'s row (block 21) omits the notes values-check raw that commit also carries.
8. Style: block 119 and 126 give "38150 bytes" and "105109 bytes" as the fill prints them; the block's prose
   elsewhere writes thousands with commas (1,920; 51,840).
9. The correction of request line 102 (block 215–218; raw 550–554) leaves "push #42's relay" unplaced: push #42
   postdates `87e8bcd`, so the repository cannot place it; the go (block 29–33) is the coordinating session's
   account of that push.
10. "The two raws" (block 179): the values-check raw is built after L2 and is not checked by it; L2-A checks the
    draft's changes, L2-B this block and the rider window's raw. Naming them would rule out the other reading.
11. `kit/run.sh` also runs `git rev-parse HEAD` (its lines 41 and 65), outside item 1's `git rev-parse
    <rev>:<path>`; the request's departures (its lines 93–95) name the kit's other forms and "5a's kit's forms",
    which may or may not cover it. For the seat.
12. The sweep file is not masked for the app's temporary folder or the projects folder: sweep 142, 317, 318 and
    346 hold the user's name in those paths, and 317 and 346 a session id. Harmless in scratch; it should not
    travel as it is.

## Commands, by kind

- Integrity: `shasum -a 256 -c` of both manifests from inside F2 and F1, at the start and at the end, and of
  `F2/kit/kit.sha256`; `shasum -a 256` of named files, abbreviated by `cut`.
- Git (item 1 and the brief's forms): `git log --format=%H -n 1` (HEAD, origin/main); `git log --format=%h` and
  `--format='%h %s'` with `-n`, over named paths; `git show --name-only --format=` of `87e8bcd` and `7d662bb`.
- Reads: the Read tool on the brief, the block, the raw, parts of the draft, the sweep file, the dispositions and
  rd6; `sed -n`, `awk`, `cut`, `wc`, `cat -e`, `od -c`, `head`, `tail`, `fold`, `sort`, `uniq`, `tr` on named
  files in F2, F1 and the repository; RESULTS.md by line ranges; nothing under `data/`.
- Comparisons and searches: `diff` and `cmp` with process substitution; `/usr/bin/grep` on named files only;
  name-only `ls` of F2's folders; this report's widths counted by `wc -m` from a heredoc, nothing written.
- No interpreter but `shasum`; no script, generator or test run; no network.

## Departures

One form note: RESULTS.md was once read by `awk` with a line range (lines 22–320, unindented lines printed)
where the brief names `sed -n`; nothing outside that range was printed. Otherwise none: nothing written, no git
command that changes anything, no guard word or the Q-F3 unit's name in any argv, no root-level glob, no
tree-wide search, no transcript read; no app-kept output file was opened.

## V5. Report `report_L3`, as returned

# LOCK-s v0.1: blind values-check L3 (report v1)

112 items: 94 CONFIRMED, 8 IMPRECISE, 1 FAIL, 9 NOT CHECKABLE; 9 observations. Brief sha256 aeea5b0c…48bc.

Checked: `F3/draft.md` (fc60841f…0303, 1,281 lines) against `F2/draft.md` (588987bf…699a, 1,275 lines);
`F3/block/block.md` (e8946b66…3ed5, 305 lines) against `F2/block/block.md` (4caafeeb…4b9e, 274 lines);
`F3/raw/rider.md` (78ed873a…5ccb, 725 lines) against `F2/raw/rider.md` (24a8163c…34d2, 721 lines); `F3/gen`, the
builders, the fillers and `F3/vc/dispositions.md` (876cd9c2…5a0f) against F2's. Manifests: 17 of 17 OK inside F3
and 39 of 39 OK inside F2, at the start and at the end; `git log --format=%H -n 1` prints the brief's full id of
87e8bcd at both. "Draft N", "block N" and "raw N" are lines of the F3 files unless marked F2; "sweep N" is a line
of `F2/block/sweep_153271.txt`; anchors are the draft's short forms at HEAD. D1–D13 are the draft's hunks, K1–K19
the block's, C1–C2 the raw's (items 1, 19, 42).

## A. The draft's changes

1. `diff F2/draft.md F3/draft.md`: 13 hunks, each applying what V3 or V4 names (F2 lines → F3 lines): D1 14 →
   14–15 (V3 obs. 14); D2 74 → 75 (V3 obs. 5); D3 76–79 → 77–80 (V3 obs. 6); D4 81–82 → 82–83 (V3 obs. 7); D5 87–88
   → 88–89 (V4 item 53); D6 90–91 → 91–92 (V3 item 75); D7 95–97 → 96–98 (V3 item 60); D8 106 → 107–108 (V3 obs.
   8); D9 740–742 → 742–744 (V3 obs. 12); D10 1213–1214 → 1215–1216 (V3 item 61); D11 1223 → 1225 (V3 obs. 10); D12
   1250–1251 → 1252–1254 (V3 item 63); D13 1261–1264 → 1264–1270 (V3 item 64, obs. 11, 12). Each does what its
   disposition says (items 2–14); no hunk is of a kind no disposition names. CONFIRMED.
2. D1, what the commit carries, "as Code's block reads it for the seat" (draft 14–16). CONFIRMED: L2-A obs. 14's
   ask; block 216–222 (Q3) reads one commit with the draft, the block, the rider window's raw, the values-check
   raw, the lock's entry and the two close lines.
3. D2, "every file's sha256, line count and last commit" (draft 75). CONFIRMED: gen.sh 44–56 (per tracked file:
   `shasum`, `wc -l`, `git log -1 --format=%h`); HEAD asserted at 34–35, no tracked change at 36.
4. D3, "every blockquote but one (§7's `basis`, a record field placed by `jq`)" and "v2:33 in §12" (draft 77–80).
   CONFIRMED: the template's 79 lines opening `>` are 78 `{{Q:…}}` lines and one `{{V:ganl_basis}}` (lock.tmpl
   414 → draft 557, inside §7, 544–657), filled by `jq -r '.basis'` (gen.sh 146); `{{Q:v2_hold}}` (spec: v2,
   33–33) stands at draft 942, inside §12 (940–951); rt6:18, v2:52, ren:335 and R:48 each hold their quotation's
   words (`sed -n`, `grep -c -F`: 1 each). See obs. 3.
5. D4, the tuple count "to the analyzer's literal" (draft 82). CONFIRMED: gen.sh 148–151 requires exactly one line
   of `scripts/s_analyze.py` holding `art["tuple_space"] == {"tuples": <tu>, "evaluations": `; at HEAD that is
   line 4105 alone (a battery check on `ganl_artifact`'s output), and `jq` gives the artifact's `tuple_space` as
   649 tuples and 1756 evaluations.
6. D5, "K18's draws, `fid_equal`, the numpy version and the planned sizes, from the rider window's output" (draft
   88–89). CONFIRMED: gen.sh 206–207 (the filled branch's two texts); 197–202 read the six values by prefix;
   lock.tmpl 270–273 and 306–307 place them in §4 and §5.
7. D6, "the other counts and constants" (draft 91). CONFIRMED: L2-A item 75's proposed words, verbatim.
8. D7, `L:N` (draft 96–98). CONFIRMED: L2-A item 60's proposed words, verbatim; LOCK-n.md line 1 is v1.0's title,
   395 a blank, 396 "# LOCK-n v0.1 — …", 537 "## §0. What v0.1 carries", 655 "## §3. The directions' shas and
   route".
9. D8, LOCK-n's own short forms (draft 107–108). CONFIRMED: L:504 "`R:N` — `RESULTS.md` at `1641948`"; L:533 puts
   `schema.py` under `valence_core/n/`; the draft's LOCK-n quotations use them (draft 1141 "R:6987–6988", draft
   1205 "schema.py:453").
10. D9, the HOLE line (draft 742–744). CONFIRMED: s_sessions.py:14–15 (the box's commands `gver`, `gtime`,
    `campaign` "are added at §8 step 8, with the box's characterization pins"); bld:35 (`weights_sha256` at step 8,
    "with the box's other pins (`backend_identifier`, `pod_id`)"); c1:20 (`cap_ms` required from step 8, "since the
    cap is set then"); c1:19 (the campaign command takes its cap from the lock its identity pins, LOCK-s v1.0).
11. D10, (f)'s clause (draft 1215–1216). CONFIRMED: L2-A item 61's proposed words, verbatim; runner.py:33–34 "the
    arms with a trial in the tile, and the firing read's, for a binomial fire"; selftest.py:721 "… holds the arms
    with a trial and the firing read's"; runner.py:159–160 and raw5:23 as the unchanged text cites them. See obs. 1.
12. D11, the closes' list (draft 1225). CONFIRMED: L2-A obs. 10's words, verbatim; bld:40 (the two cases), bld:41
    (the import guard, accepted as built), bld:42 (`take_answer`, accepted).
13. D12, §17's refusals (draft 1251–1254). CONFIRMED: L2-A item 63's proposed words, verbatim; schema.py:637–638
    (the run order, outside the stage-of-record block), :649 (`if ident["stage"] in PINNED_STAGES`), :661–662 (the
    sample against `fid_sample_of_record()`), :668 (the real identity built by the driver); §16 (e) at draft
    1210–1212. See obs. 8.
14. D13, §18's order (draft 1264–1270). CONFIRMED: s_sessions.py:14–15; §8 (draft 742–744); c1:19; §10's list
    (draft 873, "a decode-only G-VER (s) trial"); schema.py:44 (`STAGES` holds "gver-trial"); §16 (a); bld:37 (the
    load belongs to step 8's stage commands, G-TIME-s's entry recording it from the command's timing); bld:44 ("The
    box stages' commands come at step 8"); bld:11 (PI-2's PASS precedes G-TIME-s). V3 item 64's quoted sentence
    equals draft 1268–1270.
15. The template: 12 hunks (lock.tmpl 14–15, 70, 72–75, 77–78, 86–87, 91–93, 102–103, 540–542, 783–784, 793,
    820–822, 832–838), each equal by `diff` to its draft hunk (D1–D4, D6–D13; 72–75 once its five `{{A:…}}` tokens
    are put, line by line); D5 has none (gen.sh's text). The three specs are unchanged. CONFIRMED.
16. gen.sh's header (gen.sh 2–4, 17–18; V3 obs. 3). IMPRECISE: the means are §0's (without §0's gloss on
    `shasum`), and 17–18 name the rider's four values; but "It places the draft's file sha256s, its blockquotes but
    one, five inline quotations, its blocks of lines and its record values; Code types the rest" leaves out the line
    counts and last commits (`{{L:…}}`, `{{C:…}}`; gen.sh 51–54) and the two derivations' values (`package`,
    `run_order_sha`, `run_order_units`; gen.sh 161–189), which §0 gives the tool and "the rest" then gives Code.
    Proposed, header lines 3–4: "tools; no interpreter but shasum. It places the draft's file sha256s, line counts
    and last commits, its blockquotes but one, five inline quotations, its blocks of lines, its record values and the
    two derivations' values; Code types the rest (the draft's §0 says which)."
17. gen.sh 149–151, the tuple count's assertion. CONFIRMED: a check only (`fail` unless the count is 1); it puts
    nothing in the draft.
18. gen.sh's other hunks change no other byte. CONFIRMED: 206–207 are D5's text; 214–215 (the HOLE branch) are not
    taken (`F2/run/raw/after.txt` ends "AFTER PASS"; the draft holds no "HOLE (the rider window)"); the header
    hunks are comments.

## B. The block's changes

19. `diff F2/block/block.md F3/block/block.md`: 19 hunks (F2 → F3): K1 21 → 21 (V4 obs. 7); K2 39–40 → 39–41 (V4
    items 17, 18); K3 51 → 52–54 (V4's head: the close check); K4 119 → 122 and K5 122 → 125 (the fill; V4 obs. 8's
    commas); K6 126–127 → 129–133 (the fill; V4 obs. 5); K7 157–170 → 163–178 (V3 obs. 5–7 and item 75; V4 item
    53, obs. 5, 6; one clause named by none, item 86); K8 173–174 → 181–182 (V4 obs. 5); K9 179 → 187–192 and K10
    → 195–196 (V4 obs. 10; F2's slot line 180 stands as 193); K11 199–200 → 214–215 (V3 item 61); K12 214 →
    229–231 (V4 obs. 11); K13 217–218 → 234–237 (V4 item 81, obs. 9); K14 225–228 → 244–248 (V4 item 88); K15 →
    254–258 (V4 obs. 1, 2); K16 235 → 260 (V4 item 94); K17 237–243 → 262–270 (V4 item 98, obs. 3); K18 → 284–287
    (V3 item 64; V4's head); K19 271–274 → 302–305 (V3 item 64). CONFIRMED.
20. K1, `87e8bcd`'s row adds "the notes' values-check raw" (block 21). CONFIRMED: `git show --name-only` of
    87e8bcd lists RESULTS.md, rd6, rt6 and `results/raw/2026-12-06_s-ganl-pass-read-notes_valuescheck.md`.
21. K2, "which no shell form gives"; "but for the lines it takes from the same print, each as the request declared
    it: `fid_equal`, the numpy version and the planned sizes" (block 39–41). CONFIRMED: L2-B item 18's words,
    verbatim; item 17's clause struck; `F2/kit/pred/rider_fixed.txt` lines 1, 3, 7, 8 and the request's lines 46,
    50, 54–56 declare those lines, and `after.txt` line 1 checks them byte for byte.
22. K3, the close check (block 52–54). CONFIRMED: `F3/block/closecheck_body.txt` 1–18: "CLOSE CHECK PASS", the
    window "is closed", "by tool after your end notice (read-only; no interpreter)", W's raw/ by sha256 (each equal
    to the block's listing) and by content, "The draws as printed", "The kit unchanged", "The repository as at
    check".
23. K6's naming (block 131–133). CONFIRMED: draft 17 "Draft 1"; `F2/vc/report_L1A.md` line 4 (7bbeb509…8880, 1,234
    lines) and both L1 titles' "draft 1"; L2-A's title "draft 2" and its line 4 (588987bf…699a, 1,275 lines).
24. K7, §3's account of the generator (block 162–177) against `F3/gen/gen.sh` and draft 73–92. CONFIRMED, clause by
    clause: the means; files' sha256s, line counts and last commits (gen.sh 44–56), HEAD typed and asserted (23,
    34–35); every blockquote but `basis` (146) and five inline quotations found once in range (60–83); the blocks
    (85–98); the `jq` fields against the code's pins (102–147), the tuple count against the literal (148–151), the
    check counts against `EXPECTED_CHECKS` (140–144); `TAU` and `RHO` (153–157); the package (159–164); manifest 12
    and closure 11 (165–181); the run order against the declared values and the rider's print (183–196); the
    rider's four values (192–207); the output checks, token, tab, width, residual (local path forms, the user name,
    session, tool and agent ids, an e-mail form), double blank, fences, final newline (248–264); "the other counts
    and constants" as draft 91.
25. "A second run gives the same bytes (`cmp`, on each draft)" (block 176). NOT CHECKABLE: a run's result. See
    obs. 7.
26. "… are whole in the values-check raw, as they generated this file" (block 177–178). NOT CHECKABLE: that raw is
    built after this check (the clause is new: item 86).
27. K8, "on the pre-fill draft" (block 181). CONFIRMED: L2-B obs. 5's ask.
28. K9, L2-A's and L2-B's scopes and counts, and the L3 line (block 187–193). CONFIRMED: the scopes as the two
    reports' titles and sections read; the counts, item 112; L2-B's one FAIL is its item 94 (four runs).
29. K10, "The values-check raw itself, built after the checks, is checked by none of them" (block 195). CONFIRMED:
    L2-B obs. 10; this check's brief scopes the draft, the block and the rider window's raw.
30. K11, Q2 (f) (block 214–215) against draft §16 (f) (1213–1216). CONFIRMED: no more than the draft says (n's
    words at runner.py:159–160; the clause in their own words at runner.py:33–34 and selftest.py:721; no change);
    its head word "clause" differs from the draft's (obs. 1).
31. K12, `git rev-parse HEAD` in the kit (block 229–231). CONFIRMED: `F2/kit/run.sh` 41 and 65 (its line 39's
    `rev-parse "HEAD:$1"` is item 1's form); the request's lines 93–95 name the other forms and "5a's kit's forms";
    `F3/5a/run.sh` holds `git rev-parse HEAD` at 40, 86 and 123 (and 161, 254, 258, 263).
32. K13, the request's line 102 corrected (block 234–237). CONFIRMED: L2-B item 81's words; R:226 ends "Its",
    R:227–228 "calls from record 32572 on, … go to its next notes entry"; R:150 "not a sweep, which stays held,
    below"; R:229–230 "Held again for a later notes entry …"; all inside the entry at R:24–249; push #42 pushed
    87e8bcd itself (the go, block 29).
33. K14, the four `cd`s (block 244–246). CONFIRMED: L2-B item 88's words; sweep 78 (`sed -i` of quotes.spec), 80
    (`od -c` of a blocks.spec line), 82 (`sed -i` of blocks.spec and of a gen.sh comment line), 86 (two `printf`s
    appending to blocks.spec and quotes.spec).
34. K15, the tasks folder (block 254–256). IMPRECISE: sweep 317 and 346 alone name that folder; rd6:58 classes "the
    app's tasks folder counted" among commit B's departures; sweep 162–163 are the span's only Agent calls, both
    values-checks ("while it ran" rests on timing the sweep does not show); but 317 runs `tail -c 1500 … | tr -c
    '[:print:]\n' '?' | tail -n 12`, which prints the last 12 lines of those bytes, not all 1,500. Proposed: "… its
    lines and bytes counted and the last 12 lines of its last 1,500 bytes printed (non-printing bytes replaced),
    then its lines counted again; …"
35. K15, the session-notes folder (block 257–258). CONFIRMED: sweep 477 alone names it, a plain `ls` of a folder
    under the home folder's Library; "for this group of sessions" is Code's description.
36. K16, the rider raw's builder, 4 runs (block 260). CONFIRMED: sweep 195, 198, 206 and 372 run it; the `bash -n`
    at 194, 198 and 205 only parse it.
37. K17, the extracts (block 261–264). CONFIRMED: L2-B item 98's words; sweep 183 and 185 (the request), 229–230
    (the go), 194 (a tool id), 368 (the grant), 253 (`.touch_lines.txt`).
38. K17, the prints (block 265–270). CONFIRMED: `F2/block/toolout_153271_157394.txt`: 4 + 12 + 6 + 159 + 10 + 4 + 2
    = 197; 197 − 4 = 193 in a path class; 135 + 2 = 137 file-tool results; 6 + 4 + 2 = 12 naming the transcript or
    the memory folder; 4 in no class.
39. K18, §6's bullet on the box's commands (block 284–287). CONFIRMED against draft 742–744 and 1264–1270: the three
    box pins; the cap from v1.0's lock (c1:19); the builds after the characterization and before PI-2's box half
    (L2-A obs. 11). See obs. 2.
40. §6's unchanged "The HOLEs that stay … filled in the campaign command's build (the draft's §8)" (block 281–282),
    touched by D9. IMPRECISE: the draft's §8 now has the box's pins build the box's commands and `cap_ms` taken by
    the campaign's command from v1.0's lock, not filled at its build; block 284–285 says the same. Proposed: "**The
    HOLEs that stay** are step 8's: `weights_sha256`, `backend_identifier` and `pod_id`, the box's pins, with which
    the box's commands are built, and `cap_ms`, the PI's cap, which the campaign's command takes from v1.0's lock
    (the draft's §8)."
41. K19, §7 (block 301–305) against draft §18. CONFIRMED: the same steps in the same order (the builds before PI-2's
    box half; the cap from the lock); D_s 2026-12-31 (§13); "(e)'s two assertions" as §16 (e).

## C. The raw's changes

42. `diff F2/raw/rider.md F3/raw/rider.md`: C1 11a → 12–13 (V4 obs. 4); C2 553–554 → 555–558 (V4 item 128, obs.
    9). `diff` of the builders: the same two texts (105a106,107; 181,182c183,186), a scan with brackets taken out
    (215a220,222) and its count in the final assertion (217c224); nothing else. CONFIRMED.
43. C1: `<repo>` in rider.py's usage text and `<path>` in the request are those files' own words (raw 12–13).
    CONFIRMED: `F2/kit/rider.py` 4 and 16 (raw 214, 226); `F2/req/request_v1.md` 25 and 94 (raw 468, 537).
44. Is every other placeholder in the raw a mask it names? IMPRECISE (the note is incomplete): `<S>` is one (raw
    569, the t2 run's sed mask); but beside `<repo>` and `<scratch>` (raw 9–10) and C1's two, the raw holds, as the
    quoted files' own words, none named in the note: `<n>` (the grant, raw 23; run.sh, 355; the request, 486),
    `<max-1>` and `<mode>` (run.sh, 355, 386), `<case>` (the request, 527; tests.sh, 582, 593, 607), `<label>`,
    `<want: pass|fail>` and `<mode>` (tests.sh, 607) and `<root>` (tests.sh, 582, 584; section 5's prose at 567
    quotes its usage). F2's unmasked files hold each: the request 43, 84; run.sh 85, 116; tests.sh 2, 4, 13, 27.
    Proposed, raw 12–13: "Not masks: the other angle-bracketed words, but for `<S>` (section 5), are the quoted
    files' own: `<repo>` in rider.py's usage text (section 3); `<path>`, `<n>` and `<case>` in the request (section
    4); `<n>` in the grant; `<n>`, `<max-1>` and `<mode>` in run.sh; `<root>`, `<case>`, `<label>`, `<want: …>` and
    `<mode>` in tests.sh, as `<root>` in section 5's prose."
45. C2 (raw 552–558). CONFIRMED: L2-B item 128's words ("lines 226-228"); R:150 and R:229–230 as item 32; "the go
    message … (Code's block, its section 2)": block 27–35. The held-sweep clause goes beyond item 128's proposal
    (obs. 5); its wording: obs. 4.
46. The builder's new scan (build_rider_v2.sh 220–222, 224). CONFIRMED: `tr -d '\133\135'` drops both brackets
    before a case-blind count of six identifying words, required 0; the same pipeline over `F3/raw/rider.md`,
    `F3/block/block.md`, `F3/draft.md` and `F3/block/block-2.src.md` counts 0 each. See obs. 6.

## D. Code's dispositions

47. `diff` of the two dispositions files: V1's items 25 and 27 changed (lines 11–12, 15–17); V3 and V4 added
    (lines 120–228); nothing else. CONFIRMED.
48. V1 item 25 = L2-A item 9's proposed entry, verbatim; draft 73–74 hold the quoted words. CONFIRMED.
49. V1 item 27 = L2-A item 11's proposed entry, verbatim (the clause it quotes changed later, as V3 says).
    CONFIRMED.
50. V3's head: 65 others CONFIRMED; L2-A's 11 not CONFIRMED (IMPRECISE 9, 11, 60, 61, 63, 64, 75; NOT CHECKABLE
    15, 20, 59, 62) and its 14 observations each disposed of; `fc60841f…0303`, 1,281 lines. CONFIRMED.
51. V3's head, "generated twice, byte for byte the same". NOT CHECKABLE: runs.
52. V3 items 9 and 11. CONFIRMED: items 48, 49.
53. V3 item 15, the folder stays in Code's scratch. NOT CHECKABLE: outside F3 and F2 (neither manifest lists it).
54. V3 item 20, raw (J) committed. CONFIRMED: `git log --format=%h -n 1 -- <its path>` gives `e9ca222`; L2-A item
    20 names it outside its sources.
55. V3 item 59. CONFIRMED: L2-B item 13 (the go, by `diff` against `go_body.txt`).
56. V3 item 60. CONFIRMED: item 8.
57. V3 item 61. CONFIRMED: item 11; block 214–215 hold the two quoted fragments.
58. V3 item 62, no change. CONFIRMED: draft 1231–1232 as in F2.
59. V3 item 63. CONFIRMED: item 13.
60. V3 item 64. CONFIRMED: item 14 (not as proposed, which the entry does not claim); block 302–305 and 284–287.
61. V3 item 75. CONFIRMED: item 7; block 176–177.
62. V3 obs. 1, no change. CONFIRMED: gen.sh 36 (the bare porcelain, `??` dropped), as in F2; a check only.
63. V3 obs. 2, the two builders' bracket-free scans. CONFIRMED: build_rider_v2.sh 220–224; fill_block_v2.sh 73–75.
64. V3 obs. 2, the values-check raw's builder (its masked copy of gen.sh, its scan). NOT CHECKABLE: not in F3.
65. V3 obs. 3, "it names the means as the draft's §0 does, what the tool places, and the rider's four values".
    IMPRECISE: as item 16, its list of what the tool places is narrower than §0's. Proposed: fix the header as
    item 16 proposes; or "applied in part: it names the means and the rider's four values, and part of what the
    tool places".
66. V3 obs. 4, the live files equal the frozen ones, 10 of 10. NOT CHECKABLE: live folders; the 10 are F2's eight
    `run/raw` files and the two derive scripts, as its manifest lists.
67. V3 obs. 5. CONFIRMED: item 3; block 163–164.
68. V3 obs. 6. CONFIRMED: item 4; block 165.
69. V3 obs. 7. CONFIRMED: items 5, 17.
70. V3 obs. 8. CONFIRMED: item 9.
71. V3 obs. 9, no change. CONFIRMED: draft 1213's heading as in F2 (obs. 1).
72. V3 obs. 10. CONFIRMED: item 12.
73. V3 obs. 11. CONFIRMED: item 14 (`gver-trial`; the builds before PI-2's box half).
74. V3 obs. 12. CONFIRMED: items 10, 14.
75. V3 obs. 13, Code's block says which file each "draft 1" and "draft 2" is. CONFIRMED: item 23.
76. V3 obs. 13, "this raw's head" (the values-check raw's). NOT CHECKABLE: not built.
77. V3 obs. 14. CONFIRMED: item 2; the quoted words verbatim at draft 14–16.
78. V4's head: 119 others CONFIRMED; L2-B's 21 not CONFIRMED (IMPRECISE 18, 53, 81, 88, 98, 128; FAIL 94; NOT
    CHECKABLE 14, 17, 23, 55, 57, 85, 90, 100, 104, 111, 115, 119, 131, 132) and its 12 observations each disposed
    of. CONFIRMED.
79. V4's head, the raw's v2 "(725 lines, `78ed873a…6ccb`)" (dispositions line 184). FAIL: `shasum -a 256` of
    `F3/raw/rider.md` cut to its last four gives `5ccb` (78ed873a…5ccb); block 125's full value is right.
    Proposed: "(725 lines, `78ed873a…5ccb`)".
80. V4's head, two additions no finding asked for. CONFIRMED: K3 and K18.
81. V4 items 14, 23, 104, 111, 115. CONFIRMED: closecheck_body.txt 4–5 (the end notice, one record in its
    transcript); the rest is the transcript's (not checkable here).
82. V4 item 17. CONFIRMED: item 21.
83. V4 item 18. CONFIRMED: item 21.
84. V4 item 53. CONFIRMED: block 172–173 verbatim; draft 88–89; gen.sh 17–18.
85. V4 item 55, two runs equal by `cmp`. NOT CHECKABLE: runs; their files are outside F3 and F2.
86. V4 item 57, "no change". IMPRECISE: the sentence gained ", as they generated this file" (block 178), which no
    disposition names; the whole-file assertion holds in `F2/vc/build_vcraw.sh` (its line 81, `cmp` against the
    masked file), the current builder not in F3. Proposed: "no change but a clause: the block now says the files
    are whole there "as they generated this file"; its builder asserts each file whole, masked."
87. V4 item 81. CONFIRMED: item 32.
88. V4 items 85, 90, 100, 131, 132, no change. CONFIRMED: the text they read (block 240–243, 246–250, 269–270;
    raw 567–569) unchanged but for K14's re-wrap.
89. V4 item 88. CONFIRMED: item 33.
90. V4 item 94. CONFIRMED: item 36.
91. V4 item 98. CONFIRMED: item 37.
92. V4 item 119. CONFIRMED: closecheck_body.txt 6 ("tmp/rider/, a folder and empty"); its `ls -A` is Code's.
93. V4 item 128. CONFIRMED: item 45.
94. V4 obs. 1. CONFIRMED: the bullet exists (its wording: item 34).
95. V4 obs. 2. CONFIRMED: item 35.
96. V4 obs. 3. CONFIRMED: item 38; the quoted words at block 265–269.
97. V4 obs. 4. CONFIRMED: item 43, verbatim (its scope: item 44).
98. V4 obs. 5, "the block's own "draft 1" for the pre-fill file became "the pre-fill draft"". IMPRECISE: at
    block 181 it did; at block 176, F2's "on draft 1 and on the filled draft" became "on each draft". Proposed:
    "… became "the pre-fill draft" in L1-A's line, and "on each draft" in the second run's sentence."
99. V4 obs. 6. CONFIRMED: block 173–175 verbatim.
100. V4 obs. 7. CONFIRMED: item 20.
101. V4 obs. 8. CONFIRMED: fill_block_v2.sh 23, 49–50; block 122 and 129.
102. V4 obs. 9, the quoted sentence, "in the block and in the raw's v2". IMPRECISE: the block has it verbatim
     (block 236–237); the raw has "the go message is the coordinating session's account of the push (Code's
     block, its section 2)" (raw 556–557). Proposed: "applied, in the block: "… the go (§2) is the coordinating
     session's account of the push."; in the raw's v2: "… the go message is the coordinating session's account
     of the push (Code's block, its section 2).""
103. V4 obs. 10. CONFIRMED: items 28, 29.
104. V4 obs. 11. CONFIRMED: item 31.
105. V4 obs. 12, "no raw quotes it". NOT CHECKABLE: the values-check raw is not built; the block and the rider
     raw hold none of the sweep's lines or masks (`/usr/bin/grep`, 0 each).

## E. The fill

106. `diff` of the fillers: v2 adds thousands commas (23, 49–50), the L3 slot (13, 16, 19–20, 51, 53, 59), the
     scan with brackets taken out (73–75) and the report counts' assertion (76–95: each count line read in either
     order, the four verdicts summed to the items, the joined block searched for the typed line), as its header
     (2–9), V3 obs. 2 and V4 obs. 8 say. CONFIRMED.
107. `diff F3/block/block-2.src.md F3/block/block.md`: 60c60 and 61a62,114 (the W/raw listing), 69c122 and 72c125
     (the raw's), 76,77c129,130 (the draft's), 140c193 (the L3 slot): only at the source's six tokens. CONFIRMED.
108. The W/raw listing (block 60–114) against `F2/run/raw`: each header's lines, bytes and full sha256, and each
     fenced content (`diff`), equal; `rider_err.txt` empty with the empty file's digest. CONFIRMED.
109. The raw's values (block 122, 125): 725 lines, 38,495 bytes, the full sha256 of `F3/raw/rider.md`. CONFIRMED.
110. The draft's values (block 129–130): 1,281 lines, 106,141 bytes, the full sha256 of `F3/draft.md`.
     CONFIRMED.
111. The L3 slot (block 193): `F3/block/l3_hold.txt`'s one line, with the source's period. CONFIRMED.
112. §3's four count lines (block 181–190) against the reports' heads: L1-A 38, 31, 7, 0, 0; 9 (its line 3); L1-B
     126, 109, 12, 1, 4; 16 (line 3); L2-A 76, 65, 7, 0, 4; 14 (line 2); L2-B 140, 119, 6, 1, 14; 12 (line 3).
     CONFIRMED.

## Observations

1. Draft 1213's heading "(f) n's words kept in the code's text." now reads against its own body (two of the three
   keep the clause "in their own words") and against the block's Q2 (f), "n's clause kept in the code's text".
   Perhaps "(f) n's clause kept in the code's text."
2. Block 287's "the sources fix step 8, not the order within it" can be read as the sources fixing no order inside
   step 8, while v2:132 and bld:11 fix part of it and draft 1270 says they "fix the rest". Perhaps "the sources
   put the builds at step 8, not where within it".
3. Draft 77–80: "every blockquote but one" also counts the four blocks set as quotations, which are taken whole by
   line range, not "found once" by a start string; the clause's end names them. Perhaps "every blockquote but one
   (…) outside the four blocks below".
4. Raw 556's "lines 150 and 229-230 there hold the sweep" can read as holding the sweep's text. Perhaps "record
   the sweep as held".
5. Raw 556's held-sweep clause is item 81's correction carried into the raw; V4 item 128 names only item 128's
   words and obs. 9's sentence.
6. `F3/raw/build_rider_v2.sh` line 2 still calls itself "build_rider.sh", while the filler's v2 names itself.
7. Block 176's "on each draft" is vaguer than F2's "on draft 1 and on the filled draft": with V4 item 55, the
   drafts are the pre-fill one, L2's and this one; naming them would say which.
8. Draft 1250–1251's unchanged "a stage checks them against its identity" (and block 288–289) now sits before D12,
   which checks the draws only at a stage of record. Perhaps add "(the draws at a stage of record)".
9. gen.sh's unchanged line 9 gives the hashes spec's tokens as `{{H:id}}`, `{{h:id}}` and `{{L:id}}`, not
   `{{C:id}}`, the last commit (gen.sh 52, 237), which the template uses 27 times. Perhaps add "{{C:id}} last
   commit" to it.

## Commands, by kind

- Read tool: the brief (whole, first); both manifests; `F3/vc/dispositions.md`; both L2 reports; `F3/draft.md`
  (ranges); `F3/gen/gen.sh`; `F3/block/block.md`; `F3/block/closecheck_body.txt`; `F3/block/fill_block_v2.sh`;
  `F2/block/toolout_153271_157394.txt`; `F3/raw/rider.md` (ranges).
- shasum: `-c` of each manifest from inside F3 and F2, at the start and at the end; digests of the brief, the
  drafts, the raws, the blocks, the dispositions and four tool files, abbreviated by `cut`.
- git: `git log --format=%H -n 1` (start and end); the bare `git status --porcelain`, piped to /usr/bin/grep -v
  '^??'; `git show --name-only --format= 87e8bcd`; `git log --format=%h -n 1 -- <raw (J)'s path>`.
- diff: the drafts; F2/gen's five files against F3/gen's; the blocks; the raws; the builders; the fillers; the
  dispositions; the block's source against the block; with process substitution, template hunks against draft
  hunks and the block's listing against `F2/run/raw`.
- Named repository files by `sed -n` (one `awk` line range of schema.py): LOCK-n.md; `scripts/s_sessions.py`,
  `scripts/s_analyze.py`; `valence_core/s/schema.py`, `runner.py`, `selftest.py`; v2's lines 33 and 52; rt6, rd6,
  raw5, c1, bld, ren (one line); RESULTS.md by `sed -n` lines only (22–24, 48, 149–151, 224–231, 249–252).
- jq: `data/s/gates/G-ANL-s.json` (`.tuple_space`), `data/s/pool/gpool.json` (`.versions.numpy`).
- Text tools on named files in F3, F2, the manifests and the repository: /usr/bin/grep (no guard word, no unit
  name), awk (the sweep's fields, template and token counts, the raw's and F2's placeholders, the manifest's
  names, widths by lead bytes; this report's widths from a heredoc), sed, cut, tr, wc, head, cat, fold, echo,
  printf; `cd` into the repository, F3, F2 and their folders.
- No interpreter but `shasum` and `jq`; no script, generator, builder, filler or self-test run; nothing written
  (redirections to /dev/null only); no model, pod, remote volume or network; no output passed the display limit.

## Departures

None. A form note: one `diff` first ran with two bare file names in the session's starting folder (the
repository's root), where neither exists; it read nothing and printed nothing (its errors to /dev/null).

## Code's dispositions

### Report V1, L1-A: the generated values and the form, on draft 1 (`7bbeb509…8880`)

Items 1–15, 17–24, 28, 31 and 33–38, CONFIRMED: nothing to apply. Each IMPRECISE item and each observation, with
what Code did. "Applied" means the template or the generator changed and the draft was regenerated; the changes are
L2's to check.

- **Item 16** (the `injections` block's anchor): applied as proposed, the anchor generated (`A:inj`, the block's own
  span): "… at the stage's start (K16), in `injections` (runner.py:205–217):".
- **Item 25** (the tool's means): applied, in the wording given under L1-B's item 15: "bash, awk, sed, `jq`, git and
  the shell's other text tools; no interpreter but `shasum`, a Perl script allowed by name".
- **Item 26** (HEAD's id typed): applied as proposed: "every sha256, line count and file's last commit, … and
  `git log` (HEAD's id typed, the tool asserting it)".
- **Item 27** (the typed inline quotations): applied, the quotations the tool places named by their anchors, five
  with L1-B's item 98: "every blockquote and five inline quotations (rt6:18, v2:52, ren:335, v2:33, R:48), … (the
  other inline quotations are typed)".
- **Item 29** (the record values): applied by the tool, the proposal's first form. The generator now parses the
  analyzer's `EXPECTED_CHECKS` from its one line (no literal) and asserts the artifact's `battery.checks_pass`,
  `checks_total` and `expected_checks` equal to it; it places G-POOL's `versions.numpy`, G-ANL-s's `verdict` and
  `tuple_space.tuples` by `jq`. The bullet says the check counts are asserted equal to `EXPECTED_CHECKS`.
- **Item 30** (the two derivations): applied, the two stated apart: the package's digest asserted equal to 5a's print
  (ren:353); the run order's units and sha256 asserted equal to the values the rider window's request declared, and
  to the rider's print once the window has run (a generated clause: before the fill it says the rider's print is a
  hole). The generator now also asserts the rider's `run_order_units` equal to the shell's count.
- **Item 32** (K18's draws and the planned sizes): applied, the bullet generated from the tool's state: before the
  fill, each a hole filled from the rider window's output once its after-check passes; after it, "from the rider
  window's output, read by the tool once the window's after-check had passed (§4, §5)". The fill was run once on
  the stand-in run's folder (invented draws; `lock/test/t3/`): GEN PASS, and only the rider's lines changed.
- **Observation 1** (21 rows in the brief, 20 in §1's table): the brief's count was Code's error; the table is
  complete. Nothing to apply.
- **Observation 2** (`m:159` undefined in §0): applied: "m:159's" became "m's `stream`", the function plans.py
  imports from `valence_core/m/keys.py` (plans.py:16); no `m:N` short form is left in Code's prose.
- **Observation 3** (anchors after a block's own): no change; each block's own anchor opens its paragraph.
- **Observation 4** (a clock time in the v2:125 quotation): kept. It is v0.2's own definition of the Clock, quoted
  verbatim ("the day inclusive to 23:59:59 UTC"); the convention against clock times binds Code's own text. The
  block names it for the seat.
- **Observation 5** (the unit's name plain in the generator's exclusion pathspec): no change. Pathspecs are written
  plain beside `-- .` by raw (J) §1 item 1 (`results/raw/2026-11-29_s-preread_design-to-code_answers.md`, the
  seat's resolution of 2026-11-29: "brackets are for grep and class patterns, never for pathspecs"). The
  checker's brief barred the name from its own commands, a stricter rule for the check.
- **Observation 6** (ren:335 and ren:342): no change; the anchor is exact.
- **Observation 7** (a hidden `.py` would part m's glob from the shell's): applied in the generator, which now
  asserts that `valence_core/s` holds no hidden `.py` before the derivation; it holds none.
- **Observation 8** ("as `planned_records` prints them"): applied: "`planned_records`'s values, as the rider prints
  them".
- **Observation 9** (values Code typed): applied by the tool for all eight named: G-POOL's status (§2) and numpy
  version (§4), n's `RHO` with its line (§3, now cited as n/schema.py:270) and `TAU` with its line (§6), the run
  order's unit count from the shell derivation (§5), `EXPECTED_CHECKS` (§7), and G-ANL-s's verdict and tuple count
  (§7). Each regenerated equal to the value draft 1 typed. The bullet's last sentence now reads "Code typed the
  prose, with the counts and constants it states inline, the dates and the map." (L1-B's item 21 then names
  G-POOL's date apart.)

### Report V2, L1-B: the typed claims, the carry list and Code's readings, on draft 1 (`7bbeb509…8880`)

The other 109 items CONFIRMED, and 38 of the carry list's 39 entries: nothing to apply. Each finding not
CONFIRMED, each observation and the departures, with what Code did. The changes are in the template, with one
quotation added to the generator's spec (item 98); the draft was regenerated after the rider window's fill, and L2
checks every change.

- **Item 5** (NOT CHECKABLE: the coordinating session's message of 2026-12-07 and push #42): the message is not in
  the repository. Code's block, which the lock's commit carries, quotes it whole (its §2), and the preamble now
  names the block: "(whole in Code's block, `results/raw/2026-12-07_s-lock-v0_1_code-to-design.md`)".
- **Items 8 and 119** (NOT CHECKABLE: the commit that carries n-build's two close lines): R:72–74 left that commit
  to 5a's window request, which named LOCK-s v0.1's ("LOCK-s v0.1's commit carries them, not 5a's": Code's request
  of 2026-12-06, version 3, the one granted; not in the repository). §16 now says so beside rd6:76's quotation.
- **Item 10** (NOT CHECKABLE: the draft's date): no change; the date is Code's, as its block's header gives it.
- **Item 13** (the map's lead): applied as proposed.
- **Item 15** (the tool's means): applied in the wording of L1-A's item 25, with `shasum` named as the briefs'
  rule names it: "bash, awk, sed, `jq`, git and the shell's other text tools; no interpreter but `shasum`, a Perl
  script allowed by name". The list of every text tool is not adopted; "the shell's other text tools" covers them.
- **Item 19** (the derivations): applied by L1-A's item 30, the same correction: the run order's values asserted
  equal to those the rider window's request declared and, after the fill, to the rider's print.
- **Item 21** (G-POOL's date is the tool's): applied as proposed, in the bullet's newer wording: "the dates (all
  but G-POOL's in §2, which the tool reads from `gpool.json`)".
- **Item 45** (FAIL: the known answer before any draw): applied as proposed, `stream_known_answer` named once.
  Code confirmed the order by line: runner.py:231 calls `check_identity` and runner.py:232 `stream_known_answer`;
  schema.py:661 draws through `fid_sample_of_record` at a stage of record; records.py:108 calls `check_identity`.
  The code fact goes to the seat in Code's block (observation 5).
- **Item 67** (n's tail): applied as proposed.
- **Item 69** (the scope as built): applied as proposed.
- **Item 98, and the carry list's R20** (§12 says more than the PI's line): applied as proposed, the coordinating
  session's sentence quoted by the tool (a new quotation in the spec, R:48).
- **Item 101** (§14's section references): applied as proposed.
- **Item 108** ((b)'s other reading): applied as proposed.
- **Item 109** ((c) and PIN-n-26's form): applied as proposed.
- **Item 110** ((d)'s premises): applied as proposed, in two sentences around the L:1135–1137 quotation:
  G-TIME-s's before it, G-VER (s)'s after it.
- **Item 120** (§17's first bullet): applied as proposed.
- **Observation 1** (`m:N`): applied; §0 gives v2's `m:N` beside its `sch:N` and `pr:N` (v2:13). Code's own prose
  holds no `m:N` since L1-A's observation 2.
- **Observation 2** (the quoted raws' short forms): applied, a bullet in §0 naming rd6's, c1's, raw5's and v2's,
  each from the raw's own head; raw5's `R:N`, at `10eebba`, added.
- **Observation 3** (the read sets): applied as suggested.
- **Observation 4** (v2:92–118): applied: "v2:92–117, by citation, as amended below".
- **Observation 5** (for the seat): in the draft, item 45's sentence; in Code's block, the code fact for the seat,
  with Code's reading that the order loses no check.
- **Observation 6** (n's words elsewhere in the code): applied; (f) names the module's docstring (runner.py:33–34)
  and the self-test case's label (selftest.py:721).
- **Observation 7** (the closes list): applied; the list now carries rd6:35, rd6:39, c1:7 and c1:55, raw5:19,
  bld:37–42 and bld:46, each with the section that carries it.
- **Observation 8** (the close lines name the seat's raw in full, R:72–74): applied in §16.
- **Observation 9** (four blocks set as quotations): applied in §0's bullet.
- **Observation 10** (v2:31): applied: "(v2:31; v2:70)".
- **Observation 11** (the rider's HOLEs): filled. The rider window was granted and ended on 2026-12-07, exit 0, and
  the tool filled K18's draws and the planned sizes from its output once the after-check had passed.
- **Observation 12** (v2:33's pod budget): applied in (a), "within the pod budget of 8 h (v2:33 (5))", with
  v2:33's sentence on the cap quoted.
- **Observation 13** (`L:N`): applied in §0 (v1.0's sections, then v0.1's text from L:537 on; "LOCK-n §3" is
  v0.1's §3, L:655).
- **Observation 14** (§18's order): applied; §18 names the box's three commands (s_sessions.py:14) and says which
  part of the order is Code's.
- **Observation 15** (the identity built by step 8's driver): applied; §17's last bullet says what an identity
  built from the lock's text meets (schema.py:668; the refusals at schema.py:637–638 and :661–662).
- **Observation 16** (`run_order.sh` writes beside itself): no change. The checkers run no script (their briefs'
  rule 2); the generator runs the copy in `lock/derive/`, where `run_order.json` lies, the file the coordinating
  session compared by `cmp` in its pre-check of the rider window.
- **Departures 1 and 2** (two searches over the whole of RESULTS.md; line ranges by `awk` besides `sed -n`):
  noted, as the report classes them.

### Report V3, L2-A: the draft's changes since L1 and Code's dispositions of L1, on the filled draft (`588987bf…699a`)

The other 65 items CONFIRMED: nothing to apply. Each finding not CONFIRMED and each observation, with what Code did
after L2. The changes are in the template and the generator; the draft was then generated twice, byte for byte the
same (`fc60841f…0303`, 1,281 lines), and L3 checks every change.

- **Items 9 and 11** (V1's items 25 and 27 misdescribed): applied in L2-A's words, in V1 above. The clause of item
  27 changed again after L2 (observation 6 below).
- **Item 15** (NOT CHECKABLE: the stand-in fill run in `lock/test/t3/`): no change; the folder stays in Code's
  scratch, outside the frozen sets.
- **Item 20** (NOT CHECKABLE: raw (J)): no change; raw (J) is committed
  (`results/raw/2026-11-29_s-preread_design-to-code_answers.md`), outside L2-A's sources.
- **Item 59** (NOT CHECKABLE: the go message whole in Code's block): no change; L2-B checked the block's quotation
  against the message (its item 13).
- **Item 60** (`L:N`): applied as proposed. LOCK-n.md's v0.1 opens with its title at L:396, its §0 at L:537 and its
  §3 at L:655 (`sed -n`).
- **Item 61** ((f)'s "the same words"): applied as proposed. Code's block's Q2 (f) follows: "n's clause kept in the
  code's text: … in n's words; … in their own".
- **Item 62** (NOT CHECKABLE: 5a's request of 2026-12-06): no change; the request is a message, not in the
  repository, as the draft says.
- **Item 63** (§17's refusals): applied as proposed.
- **Item 64** (§18's order): applied with observations 11 and 12. §18 now builds the three commands after the
  characterization and before PI-2's box half, says which pins they carry and where the campaign's cap comes from,
  and marks the order as Code's: "Building the commands there, after the characterization whose pins they carry and
  before the first stage that may run one (the trial, if through `gver`; G-TIME-s, through `gtime`, bld:37), is
  Code's order; the sources put them at step 8 (s_sessions.py:14; bld:44) and fix the rest." Code's block's §7
  follows, and its §6 names the order for the seat.
- **Item 75** ("the counts and constants it states inline"): applied as proposed ("the other counts and
  constants"); Code's block's §3 follows.
- **Observation 1** (the clean check in the bare form): no change. After L1 the generator's clean check took the
  list of record's bare `git status --porcelain` (item 1), its `??` lines dropped; it changes no byte of the draft.
- **Observation 2** (the residual pattern readable in a quoted copy): applied in the values-check raw's builder,
  whose copy of `gen.sh` masks the pattern's identifying words (the app's temporary root, the user name and two
  session ids) as it masks `<scratch>` and `<repo>`, the sha256 staying the unmasked file's. Each raw's builder now
  also scans with every bracket taken out (`build_rider_v2.sh`, `fill_block_v2.sh`, the values-check raw's builder).
- **Observation 3** (the generator's header): applied in part: it names the means and the rider's four values, and
  part of what the tool places (the rest after L3: V5, item 16).
- **Observation 4** (`RUNRAW` and `DERIVE` name the live folders): no change. By sha256 the live files equal the
  frozen copies, 10 of 10 (`run/raw`'s eight, `package.sh`, `run_order.sh`).
- **Observation 5** ("every sha256"): applied: "every file's sha256, line count and last commit"; Code's block's §3
  follows.
- **Observation 6** (the `basis` blockquote; the two v2:33 quotations): applied: "every blockquote but one (§7's
  `basis`, a record field placed by `jq`)" and "v2:33 in §12"; Code's block's §3 follows.
- **Observation 7** (the tuple count's pin): applied in the generator, which now asserts the count equal to the
  analyzer's literal (`art["tuple_space"] == {"tuples": 649, …}`, once in `s_analyze.py`); the clause names it.
- **Observation 8** (LOCK-n's quotations): applied in §0: "LOCK-n's quotations keep LOCK-n's own: its `R:N` is
  RESULTS.md at `1641948` (L:504), its `schema.py` n's (L:533)."
- **Observation 9** ((f)'s heading): no change; the rename followed L1-B's observation 6.
- **Observation 10** (the closes' list): applied as suggested.
- **Observation 11** (PI-2's trial and `gver`): applied with item 64.
- **Observation 12** ("the step-8 pins"): applied in §8's HOLE line and in §18. The commands are built with the
  box's pins, `weights_sha256`, `backend_identifier` and `pod_id` (s_sessions.py:14–15; bld:35); `cap_ms`, the PI's
  cap (c1:20), the campaign's command takes from the lock its identity pins, v1.0's (c1:19).
- **Observation 13** (two numberings): no change in the draft, Draft 1 in its own words. Code's block (§3) and this
  raw's head say which file each report's "draft 1" and "draft 2" is.
- **Observation 14** (what the commit carries): applied in the preamble: "the commit carries the lock's entry, the
  rider window's raw (§4), Code's block, this draft's raw and the values-check raw (one commit, as Code's block
  reads it for the seat), and n-build's two close lines".

### Report V4, L2-B: Code's block (as filled for L2), its departures, the rider window's raw and the fill

The other 119 items CONFIRMED: nothing to apply. Each finding not CONFIRMED and each observation, with what Code did
after L2. The block's changes are in its new source (`block-2.src.md`) and filler (`fill_block_v2.sh`); the rider
window's raw is rebuilt by `build_rider_v2.sh` as its v2 (725 lines, `78ed873a…5ccb`). L3 checks every change. The
block also gained two things no finding asked for: the coordinating session's close check of the window (§2), and
the commands' order for the seat (§6, from L2-A's item 64).

- **Items 14, 23, 104, 111 and 115** (NOT CHECKABLE: the messages' dates, the exits as reported, the end notice):
  no change; they are in the transcript. The close check found the end notice in its own transcript.
- **Item 17** (NOT CHECKABLE: "no committed raw prints them"): struck; the window's reason stands on the shell:
  "which no shell form gives".
- **Item 18** ("everything else without an interpreter"): applied as proposed.
- **Item 53** (the rider's values): applied as proposed, in the block and in the draft's §0 (the generator's clause
  and its header).
- **Item 55** (NOT CHECKABLE: a second run): no change. After L2 the generator ran twice on this draft (`out22.md`,
  `out23.md`), equal by `cmp`.
- **Item 57** (NOT CHECKABLE: the generator's files whole in the values-check raw): no change but a clause: the block
  now says the files are whole there "as they generated this file"; its builder asserts each file whole, masked.
- **Item 81** (the anchor R:227–228): applied as proposed.
- **Items 85, 90, 100, 131 and 132** (NOT CHECKABLE: transcript-borne): no change.
- **Item 88** (the four `cd`s): applied as proposed.
- **Item 94** (FAIL: the builder's runs): applied as proposed: four runs; the `bash -n` checks neither ran it nor
  read the transcript.
- **Item 98** (the extracts): applied as proposed.
- **Item 119** (NOT CHECKABLE: `W/tmp/rider` empty): no change. It is a folder with no entry (`ls -A`), as the
  close check found it.
- **Item 128** (the raw's anchor): applied as proposed, in the raw's v2, which also carries item 81's correction, the
  held sweep at R:150 and R:229–230 (L3's observation 5).
- **Observation 1** (the tasks folder): applied, a bullet in §5.
- **Observation 2** (the session-notes folder): applied, a bullet in §5.
- **Observation 3** (4 of 197 in no path class): applied: "the user's name in 197 outputs, 193 of them in a local
  path of the repository, the scratch, the transcript or the memory folder: … and 4 print the name outside those
  four places".
- **Observation 4** (placeholders that are not masks): applied in the raw's v2: "Not masks: `<repo>` in rider.py's
  usage text (section 3) and `<path>` in the request (section 4) are those files' own words."
- **Observation 5** (the draft's name): applied in §3: the file is Draft 1 in its own words, with the sha256s of the
  drafts L1 and L2 read beside the reports' "draft 1" and L2-A's "draft 2"; the block's own "draft 1" for the
  pre-fill file became "the pre-fill draft" in L1-A's line, and "on each draft" in the second run's sentence.
- **Observation 6** (the output checks): applied: "no template token left; no tab; …; no residual (local paths, the
  user name, session, tool and agent ids, email addresses)".
- **Observation 7** (`87e8bcd`'s row): applied.
- **Observation 8** (thousands commas): applied in the filler.
- **Observation 9** (push #42's relay): applied, in the block: "… the go (§2) is the coordinating session's account
  of the push."; in the raw's v2: "… the go message is the coordinating session's account of the push (Code's block,
  its section 2)."
- **Observation 10** ("the two raws"): applied: L2-A and L2-B named apart, L3's scope named, and "The values-check
  raw itself, built after the checks, is checked by none of them."
- **Observation 11** (`git rev-parse HEAD` in the kit): applied in §5, for the seat. 5a's kit's `run.sh` ran the
  same form (its lines 40, 86 and 123, among others; Code's scratch).
- **Observation 12** (the sweep file unmasked): no change; it stays in Code's scratch, and no raw quotes it.

### Report V5, L3: every change since L2 and Code's dispositions of L2, on the draft L3 read (`fc60841f…0303`)

The other 94 items CONFIRMED: nothing to apply. Each finding not CONFIRMED and each observation, with what Code did
after L3; none of it is checked. The draft's changes are in the template and the generator; the draft was then
generated twice, byte for byte the same (`665c9a5f…79fe`, 1,282 lines). The block's are in its new source
(`block-3.src.md`), filled by `fill_block_v2.sh` with L3's counts; the rider window's raw is rebuilt by
`build_rider_v3.sh` as its v3 (727 lines, `38551bdf…2283`). Six entries above, of V3 and V4, changed after L3: five
rewritten in L3's words and one completed, each named below.

- **Item 16** (the generator's header): applied as proposed: "It places the draft's file sha256s, line counts and
  last commits, its blockquotes but one, five inline quotations, its blocks of lines, its record values and the two
  derivations' values; Code types the rest (the draft's §0 says which)."
- **Items 25, 51 and 85** (NOT CHECKABLE: a second run): no change. In Code's scratch each draft named has two
  outputs equal by sha256: the pre-fill draft (`out6.md`, `out7.md`), the filled draft L2 read (`out18.md`,
  `out19.md`), the draft L3 read (`out22.md`, `out23.md`) and this one (`out24.md`, `out25.md`). Code's block now
  names the four (observation 7).
- **Items 26 and 64** (NOT CHECKABLE: the values-check raw and its builder): no change; both are made after L3. The
  builder (`build_vcraw_v2.sh`, Code's scratch) puts the generator's files whole in section T, each asserted whole
  as masked; it adds the mask `<ids>` for the six bracketed words of `gen.sh`'s residual pattern, named in section
  T's preface, and scans every part, and the whole raw, with the brackets taken out.
- **Item 34** (the tasks folder): applied as proposed.
- **Item 40** (the HOLEs that stay): applied as proposed.
- **Item 44** (the masks note): applied as proposed in the raw's v3, with `<want: pass|fail>` whole and an "and"
  before tests.sh's words.
- **Item 53** (NOT CHECKABLE: the folder stays in scratch): no change.
- **Item 65** (V3's observation 3): V3's entry rewritten in L3's words, "applied in part"; item 16 completes it.
- **Item 66** (NOT CHECKABLE: the live files equal the frozen ones): no change. Run again after L3: by sha256 the
  live files equal `frozen_v2`'s copies, 10 of 10.
- **Item 76** (NOT CHECKABLE: this raw's head): no change; written after L3, it names each frozen set and each draft
  the checks read.
- **Item 79** (FAIL: V4's abbreviation of the raw's v2 sha256): V4's head corrected in L3's words, "(725 lines,
  `78ed873a…5ccb`)". Code typed the last four by eye where the form is `cut`.
- **Item 86** (V4's item 57): V4's entry rewritten in L3's words.
- **Item 98** (V4's observation 5): V4's entry rewritten in L3's words; "on each draft" changed again after L3
  (observation 7).
- **Item 102** (V4's observation 9): V4's entry rewritten in L3's words.
- **Item 105** (NOT CHECKABLE: "no raw quotes it"): no change. The values-check raw quotes none of the sweep's lines
  whole; the reports name its lines by number and quote short fragments of a few of its commands, with no path or id.
- **Observation 1** ((f)'s heading): applied: "(f) n's clause kept in the code's text."
- **Observation 2** (the order within step 8): applied as suggested: "the sources put the builds at step 8, not
  where within it".
- **Observation 3** (the four blocks set as quotations): applied in the draft's §0 ("every blockquote but one (…)
  outside the four blocks of lines set as quotations") and in Code's block's §3.
- **Observation 4** ("hold the sweep"): applied in the raw's v3: "record the sweep as held".
- **Observation 5** (V4's item 128): V4's entry completed: the raw also carries item 81's correction.
- **Observation 6** (the builder's name): applied in the raw's builder, v3, which names itself.
- **Observation 7** ("on each draft"): applied: "on the pre-fill draft, the filled draft L2 read, the draft L3 read
  and this one".
- **Observation 8** (the draws at a stage of record): applied in the draft's §17 and in Code's block's §6: "(the
  draws at a stage of record)".
- **Observation 9** (the hashes spec's tokens): applied: the generator's comment now names the last-commit token
  beside the other three.

## T. The generator's files, whole

As they generated the draft of record, masked and nothing else changed: `<scratch>`, Code's scratch folder for the
s track; `<repo>`, the repository's root; `<ids>`, the six bracketed words at the head of `gen.sh`'s residual
pattern (`RESID`): the user's account name, the temporary folder's per-user name, and the first and last parts of
two session ids, which its scan refuses. Each sha256, line count and byte count is the unmasked file's.

| file | sha256 | lines | bytes |
|---|---|---|---|
| `draft/gen.sh` | `72e4b40e4c55af92e6fec2c62eecaf5ef5c2772550af4d7f66f302c28a872203` | 268 | 17705 |
| `draft/lock.tmpl` | `cb6483857c07ed5bf35e5c374446a424546bc16c875da79824a1b682a799539c` | 850 | 36166 |
| `draft/hashes.spec` | `cb77ef95bd6be6c2dd18a461c80eb88533c902eeea1821fa1debd6cc189d6e8b` | 44 | 2261 |
| `draft/quotes.spec` | `9748cf7df1a13d956dd9287894f35719361f6476a787b5a0f6f9a45a0c6e52c7` | 84 | 12989 |
| `draft/blocks.spec` | `12b36a9e10bfbf63a04b3b4f7c3c6fddc6e0fd5447ffc3e4ee589407cc4908d1` | 36 | 2434 |
| `derive/package.sh` | `eeaa90062a8912a867e614544a14368dc52ef918f99781440bfc006793559f7c` | 14 | 702 |
| `derive/run_order.sh` | `cd6b962622f12fdf9eb304bfe5f47c5d86904549e6c3b89920c81970d2c12400` | 16 | 858 |

### draft/gen.sh

````text
#!/bin/bash
# gen.sh -- LOCK-s v0.1's generator (Code's scratch). Model-free: bash, awk, sed, jq, git and the shell's other text
# tools; no interpreter but shasum. It places the draft's file sha256s, line counts and last commits, its blockquotes
# but one, five inline quotations, its blocks of lines, its record values and the two derivations' values; Code types
# the rest (the draft's §0 says which).
#
#   gen.sh <draft-dir> <template> <out>
#
# Spec files in <draft-dir> (fields split by " ⟫ "; no field empty):
#   hashes.spec  id ⟫ repo-relative path                      -> {{H:id}} sha256, {{h:id}} first8…last4, {{L:id}} lines,
#                {{C:id}} last commit
#   quotes.spec  id ⟫ path ⟫ from ⟫ to ⟫ start ⟫ end          -> {{Q:id}} the text from the first occurrence of
#                start through the first end after it, over lines from..to joined by one space with each line's
#                leading and trailing blanks dropped; start must occur once in the range; end "=" = start alone.
#                {{A:id}} is the quote's own line span, "a" or "a–b".
#   blocks.spec  id ⟫ path ⟫ from ⟫ to ⟫ prefix ("_" a space) -> {{B:id}} alone on a line: lines from..to verbatim,
#                each prefixed (prefix "-" for none; a blank line takes the prefix with its trailing blanks dropped).
# Derived values ({{V:id}}) and derived blocks are computed below from committed records.
# The rider window's output, when its after-check passed, fills K18's draws, fid_equal, the numpy version and the
# planned sizes; until then they are HOLEs.
set -uo pipefail
export LC_ALL=C
D=${1:?draft dir}; T=${2:?template}; O=${3:?out}
R=<repo>
BASE=87e8bcd5068756a032e1ffdd21b7a9f79cb3eb99
RUNRAW=<scratch>/lock/run/raw
DERIVE=<scratch>/lock/derive
SEP=' ⟫ '
fail() { echo "GEN FAIL: $*"; exit 1; }
[ -e "$O" ] && fail "the output exists: $O"
W=$(mktemp -d "$D/work.XXXXXX") || fail "mktemp"
mkdir "$W/Q" "$W/B" || fail "mkdir"
: > "$W/H.tsv"; : > "$W/V.tsv"; : > "$W/A.tsv"

# --- the repository: HEAD of record, no tracked change, the tracked list --------------------------------------------
head=$(cd "$R" && git log --format=%H -1) || fail "git log"
[ "$head" = "$BASE" ] || fail "HEAD is $head, not $BASE"
[ -z "$(cd "$R" && git status --porcelain | /usr/bin/grep -v '^??')" ] || fail "tracked changes"   # item 1's bare form
(cd "$R" && git ls-files -- . ':!data/*/ckpt/**' ':!data/*/reports/**' ':!results/raw/*mf3*') > "$W/tracked.txt" \
  || fail "git ls-files"
tracked() { P="$1" awk 'BEGIN { p = ENVIRON["P"] } $0 == p { f = 1 } END { exit !f }' "$W/tracked.txt"; }
val() { printf '%s\t%s\n' "$1" "$2" >> "$W/V.tsv"; }
commas() { printf '%s\n' "$1" | sed -e ':a' -e 's/^\([0-9][0-9]*\)\([0-9]\{3\}\)/\1,\2/' -e 'ta'; }
spec() { awk -v FS="$SEP" -v OFS='\t' 'NF > 0 && $0 !~ /^#/ { $1 = $1; print }' "$1"; }

# --- hashes ----------------------------------------------------------------------------------------------------------
n=0
while IFS=$'\t' read -r id p; do
  [ -n "$id" ] && [ -n "$p" ] || fail "hashes.spec: a short line"
  tracked "$p" || fail "not tracked: $id"
  [ -f "$R/$p" ] || fail "no file: $id"
  h=$(shasum -a 256 < "$R/$p" | cut -c1-64)
  l=$(wc -l < "$R/$p" | tr -d ' ')
  c=$(cd "$R" && git log -1 --format=%h -- "$p") || fail "git log of $id"
  [ -n "$c" ] || fail "no commit for $id"
  printf '%s\t%s\t%s\t%s\t%s\n' "$id" "$h" "${h:0:8}…${h:60:4}" "$l" "$c" >> "$W/H.tsv"
  n=$((n + 1))
done < <(spec "$D/hashes.spec")
echo "hashes $n"
H() { awk -F'\t' -v k="$1" '$1 == k { print $2 }' "$W/H.tsv"; }

# --- quotes ----------------------------------------------------------------------------------------------------------
n=0
while IFS=$'\t' read -r id p from to s e; do
  [ -n "$e" ] || fail "quotes.spec: a short line at $id"
  tracked "$p" || fail "quote $id: not tracked"
  QF="$from" QT="$to" QS="$s" QE="$e" QO="$W/Q/$id" QA="$W/Q/$id.a" awk '
    BEGIN { F = ENVIRON["QF"] + 0; T = ENVIRON["QT"] + 0; s = ENVIRON["QS"]; e = ENVIRON["QE"]; n = 0; j = "" }
    NR >= F && NR <= T { x = $0; sub(/^[ \t]+/, "", x); sub(/[ \t]+$/, "", x)
      if (n > 0) j = j " "; n++; off[n] = length(j) + 1; ln[n] = NR; j = j x }
    END {
      if (n != T - F + 1 || n < 1) { print "RANGE"; exit 2 }
      i = index(j, s); if (i == 0) { print "NOSTART"; exit 3 }
      if (index(substr(j, i + 1), s) > 0) { print "DUPSTART"; exit 4 }
      if (e == "=") q = s
      else { k = index(substr(j, i + length(s)), e); if (k == 0) { print "NOEND"; exit 5 }
             q = substr(j, i, length(s) + k - 1 + length(e)) }
      last = i + length(q) - 1; a = 0; b = 0
      for (m = 1; m <= n; m++) { if (off[m] <= i) a = ln[m]; if (off[m] <= last) b = ln[m] }
      printf "%s", q > ENVIRON["QO"]; printf "%d\t%d\n", a, b > ENVIRON["QA"] }' "$R/$p" \
    || fail "quote $id: $(cat "$W/Q/$id" 2>/dev/null)"
  printf '%s\t%s\n' "$id" "$(cat "$W/Q/$id.a")" >> "$W/A.tsv"
  n=$((n + 1))
done < <(spec "$D/quotes.spec")
echo "quotes $n"

# --- blocks ----------------------------------------------------------------------------------------------------------
n=0
while IFS=$'\t' read -r id p from to pre; do
  [ -n "$pre" ] || fail "blocks.spec: a short line at $id"
  tracked "$p" || fail "block $id: not tracked"
  [ "$pre" = "-" ] && pre=""
  pre=${pre//_/ }
  PF=$pre awk -v F="$from" -v T="$to" 'BEGIN { pf = ENVIRON["PF"]; bp = pf; sub(/[ \t]+$/, "", bp) }
    NR >= F && NR <= T { c++; if ($0 == "") print bp; else print pf $0 }
    END { if (c != T - F + 1) exit 2 }' "$R/$p" > "$W/B/$id" || fail "block $id: range"
  printf '%s\t%s\t%s\n' "$id" "$from" "$to" >> "$W/A.tsv"
  n=$((n + 1))
done < <(spec "$D/blocks.spec")
echo "blocks $n"
[ -z "$(cut -f1 "$W/A.tsv" | sort | uniq -d)" ] || fail "an id names both a quote and a block, or twice"

# --- derived values --------------------------------------------------------------------------------------------------
g="$R/data/n/gvec/gvec.json"
tracked data/n/gvec/gvec.json || fail "gvec not tracked"
site=$(jq -r '.of_record.site' "$g"); gR=$(jq -r '.of_record.R' "$g"); v16=$(jq -r '.of_record.directions.valence' "$g")
[ "$site" = 32 ] || fail "gvec site"
/usr/bin/grep -q -x 'LAYER = 32' "$R/valence_core/s/schema.py" || fail "LAYER"
/usr/bin/grep -q -x "R_OF_RECORD = $gR" "$R/valence_core/s/schema.py" || fail "R_OF_RECORD vs gvec R $gR"
/usr/bin/grep -q -x "VALENCE_SHA16 = \"$v16\"" "$R/valence_core/s/schema.py" || fail "VALENCE_SHA16 vs gvec"
[ "$(jq -r '.directions.sha16["32"].valence' "$g")" = "$v16" ] || fail "gvec's two valence sha16s"
[ "$(jq -r '.files_sha256["directions_L32.npy"]' "$g")" = "$(H npy)" ] || fail "directions_L32.npy vs gvec"
val gvec_site "$site"; val gvec_R "$gR"; val val16 "$v16"
[ "$(jq -r '.random_sha16 | length' "$g")" = 24 ] || fail "24 random sha16s"
[ "$(jq -r '.random_sha16 | keys | join(",")' "$g")" = "$(printf 'rand_%02d,' $(seq 0 23) | sed 's/,$//')" ] \
  || fail "random ids"
jq -r '.random_sha16 | to_entries | map("\(.key) `\(.value)`") | .[]' "$g" > "$W/rand.txt"
awk '{ r[NR] = $0 } END { if (NR != 24) exit 2
  print "| direction | sha16 | direction | sha16 | direction | sha16 |"; print "|---|---|---|---|---|---|"
  for (i = 1; i <= 8; i++) { split(r[i], a, " "); split(r[i + 8], b, " "); split(r[i + 16], c, " ")
    printf "| %s | %s | %s | %s | %s | %s |\n", a[1], a[2], b[1], b[2], c[1], c[2] } }' "$W/rand.txt" \
  > "$W/B/rand_table" || fail "random table"

p="$R/data/s/pool/gpool.json"
[ "$(jq -r '.status' "$p")" = PASS ] || fail "gpool status"
[ "$(jq -r '.outputs["plans.jsonl"]' "$p")" = "$(H plans)" ] || fail "gpool plans"
[ "$(jq -r '.outputs["pool.jsonl"]' "$p")" = "$(H pool)" ] || fail "gpool pool"
[ "$(jq -r '.outputs["drop_list.json"]' "$p")" = "$(H drop)" ] || fail "gpool drop list"
[ "$(jq -r '.script_sha256' "$p")" = "$(H s_pool)" ] || fail "gpool script"
val gpool_date "$(jq -r '.date' "$p")"; val gpool_status "$(jq -r '.status' "$p")"
gnp=$(jq -r '.versions.numpy' "$p"); [[ "$gnp" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || fail "gpool numpy"; val gpool_numpy "$gnp"
/usr/bin/grep -q -x "PLANS_SHA256 = \"$(H plans)\"" "$R/valence_core/s/schema.py" || fail "PLANS_SHA256"
/usr/bin/grep -q -x "GPOOL_SHA256 = \"$(H gpool)\"" "$R/valence_core/s/schema.py" || fail "GPOOL_SHA256"
/usr/bin/grep -q -x "SPEC_SHA256 = \"$(H v2)\"" "$R/valence_core/s/schema.py" || fail "SPEC_SHA256"

a="$R/data/s/gates/G-ANL-s.json"
[ "$(jq -r '.verdict' "$a")" = PASS ] || fail "G-ANL-s verdict"
[ "$(jq -r '.analyzer.sha256' "$a")" = "$(H anl)" ] || fail "G-ANL-s analyzer"
[ "$(jq -r '.spec.sha256' "$a")" = "$(H v2)" ] || fail "G-ANL-s spec"
cf=$(jq -r '.code_forms_sha256' "$a")
/usr/bin/grep -q -x "CODE_FORMS_SHA256 = \"$cf\"" "$R/scripts/s_analyze.py" || fail "CODE_FORMS_SHA256"
[ "$(/usr/bin/grep -c -E '^EXPECTED_CHECKS = [0-9]+$' "$R/scripts/s_analyze.py")" = 1 ] || fail "EXPECTED_CHECKS, once"
ec=$(sed -n 's/^EXPECTED_CHECKS = \([0-9][0-9]*\)$/\1/p' "$R/scripts/s_analyze.py")
for k in checks_pass checks_total expected_checks; do
  [ "$(jq -r ".battery.$k" "$a")" = "$ec" ] || fail "G-ANL-s battery.$k vs EXPECTED_CHECKS $ec"
done
/usr/bin/grep -q -F 'LOCK_LINE = "lock: LOCK-s v1.0"' "$R/scripts/s_analyze.py" || fail "LOCK_LINE"
val ganl_verdict "$(jq -r '.verdict' "$a")"; val code_forms "$cf"; val ganl_basis "$(jq -r '.basis' "$a")"
val ganl_checks "$(jq -r '"\(.battery.checks_pass) of \(.battery.checks_total)"' "$a")"; val expected_checks "$ec"
tu=$(jq -r '.tuple_space.tuples' "$a"); [[ "$tu" =~ ^[0-9]+$ ]] || fail "G-ANL-s tuples"; val ganl_tuples "$tu"
# the tuple count has no named pin: the analyzer asserts its artifact's count as a literal, once
[ "$(/usr/bin/grep -c -F "art[\"tuple_space\"] == {\"tuples\": $tu, \"evaluations\": " "$R/scripts/s_analyze.py")" = 1 ] \
  || fail "G-ANL-s tuples vs the analyzer's literal"

# n's TAU and RHO, each once in n's schema, with its line
ns="$R/valence_core/n/schema.py"; tracked valence_core/n/schema.py || fail "n's schema not tracked"
for k in TAU RHO; do [ "$(/usr/bin/grep -c -E "^$k = [0-9.]+\$" "$ns")" = 1 ] || fail "n's $k, once"; done
val tau "$(sed -n 's/^TAU = \([0-9.]*\)$/\1/p' "$ns")"; val tau_line "$(/usr/bin/grep -n -E '^TAU = ' "$ns" | cut -d: -f1)"
val rho "$(sed -n 's/^RHO = \([0-9.]*\)$/\1/p' "$ns")"; val rho_line "$(/usr/bin/grep -n -E '^RHO = ' "$ns" | cut -d: -f1)"

# m's glob reads every *.py, a hidden one too; package.sh's shell glob does not: none may exist
[ "$(ls -A "$R/valence_core/s" | /usr/bin/grep -c -E '^\..*\.py$')" = 0 ] || fail "a hidden .py in valence_core/s"
pk=$(bash "$DERIVE/package.sh") || fail "package.sh"
[ "$(sed -n '353p' "$R/results/raw/2026-12-06_s-ids_render.md")" = "$pk package valence_core/s" ] \
  || fail "the package digest vs 5a's print"
val package "$pk"
# 5a's manifest (the render raw's appendix): each line's sha256 equals the file's at HEAD
m=0
while read -r h0 p0; do
  p0=${p0#./}; tracked "$p0" || fail "manifest path not tracked"
  [ "$(shasum -a 256 < "$R/$p0" | cut -c1-64)" = "$h0" ] || fail "manifest line $((m + 1)) differs"
  m=$((m + 1))
done < <(sed -n '538,549p' "$R/results/raw/2026-12-06_s-ids_render.md")
[ "$m" = 12 ] || fail "manifest lines $m"
# the closure as 5a's hashes printed it: each line's sha256 equals the file's at HEAD
m=0
while read -r h0 p0; do
  tracked "$p0" || fail "closure path not tracked"
  [ "$(shasum -a 256 < "$R/$p0" | cut -c1-64)" = "$h0" ] || fail "closure line $((m + 1)) differs"
  m=$((m + 1))
done < <(sed -n '354,364p' "$R/results/raw/2026-12-06_s-ids_render.md")
[ "$m" = 11 ] || fail "closure lines $m"
echo "package, manifest 12, closure 11: equal at HEAD"

# the run order: units and sha256 by the shell derivation, the sha256 and the count the request declared
rox=$(bash "$DERIVE/run_order.sh") || fail "run_order.sh"
ro=$(printf '%s\n' "$rox" | awk '$1 == "run_order_sha256" { print $2 }')
rou=$(printf '%s\n' "$rox" | awk '$1 == "units" { print $2 }')
[ "$ro" = ae70349b39e1e3735eb289005ae419c5583164ca8cbd7644ec777045b56ce8e7 ] || fail "run order sha256 $ro"
[ "$rou" = 1920 ] || fail "run order units $rou"
val run_order_sha "$ro"; val run_order_units "$(commas "$rou")"

# --- K18's draws and the planned sizes: the rider window's output, once its after-check passed -----------------------
if [ -f "$RUNRAW/after.txt" ] && [ "$(tail -n 1 "$RUNRAW/after.txt")" = "AFTER PASS" ]; then
  ro2=$(awk '$1 == "run_order_sha256" { print $2 }' "$RUNRAW/rider_out.txt")
  [ "$ro2" = "$ro" ] || fail "the rider's run order sha256 differs from the shell's"
  [ "$(awk '$1 == "run_order_units" { print $2 }' "$RUNRAW/rider_out.txt")" = "$rou" ] \
    || fail "the rider's run order units differ from the shell's"
  val fid_main "$(sed -n 's/^fid_main //p' "$RUNRAW/rider_out.txt")"
  val fid_R "$(sed -n 's/^fid_R //p' "$RUNRAW/rider_out.txt")"
  val fid_equal "$(sed -n 's/^fid_equal //p' "$RUNRAW/rider_out.txt")"
  val numpy "$(sed -n 's/^numpy //p' "$RUNRAW/rider_out.txt")"
  val planned_per_arm "$(sed -n 's/^planned per_arm //p' "$RUNRAW/rider_out.txt")"
  val planned_total "$(sed -n 's/^planned total //p' "$RUNRAW/rider_out.txt")"
  val rider_state ""
  val rider_ro "the package's own function printed the same in the rider window"
  val gen_ro_rider " and to the rider's print (§5)"
  val gen_rider_a "K18's draws, \`fid_equal\`, the numpy version and the planned sizes, from the rider window's output, read by"
  val gen_rider_b "the tool once the window's after-check had passed (§4, §5)."
  echo "rider: filled"
else
  for k in fid_main fid_R fid_equal numpy planned_per_arm planned_total; do val "$k" "HOLE (the rider window)"; done
  val rider_state " (**HOLE**: the rider window has not run)"
  val rider_ro "**HOLE**: the package's own print, from the rider window"
  val gen_ro_rider "; the rider's print is a **HOLE** (§5)"
  val gen_rider_a "K18's draws, \`fid_equal\`, the numpy version and the planned sizes: each a **HOLE** in this draft, filled"
  val gen_rider_b "by the tool from the rider window's output once its after-check passes (§4, §5)."
  echo "rider: HOLE"
fi

# --- substitute ------------------------------------------------------------------------------------------------------
GW=$W awk '
  BEGIN { W = ENVIRON["GW"]
    while ((getline l < (W "/H.tsv")) > 0) { split(l, f, "\t"); H[f[1]] = f[2]; HS[f[1]] = f[3]; HL[f[1]] = f[4]
      HC[f[1]] = f[5] }
    while ((getline l < (W "/V.tsv")) > 0) { p = index(l, "\t"); V[substr(l, 1, p - 1)] = substr(l, p + 1) }
    while ((getline l < (W "/A.tsv")) > 0) { split(l, f, "\t"); A[f[1]] = (f[2] == f[3]) ? f[2] : f[2] "\342\200\223" f[3] } }
  /^ *[{][{]B:[A-Za-z0-9_.-]+[}][}] *$/ { id = $0; sub(/^ *[{][{]B:/, "", id); sub(/[}][}] *$/, "", id)
    fn = W "/B/" id; c = 0; while ((getline l < fn) > 0) { print l; c++ }; close(fn)
    if (c == 0) { print "GEN FAIL: block " id " at line " NR > "/dev/stderr"; bad = 1 }; next }
  { line = $0; out = ""
    while ((p = index(line, "{{")) > 0) {
      q = index(substr(line, p), "}}"); if (q == 0) break
      tok = substr(line, p + 2, q - 3); c2 = index(tok, ":"); t = substr(tok, 1, c2 - 1); id = substr(tok, c2 + 1)
      val = ""; ok = 1
      if (t == "H") { if (id in H) val = H[id]; else ok = 0 }
      else if (t == "h") { if (id in H) val = HS[id]; else ok = 0 }
      else if (t == "L") { if (id in H) val = HL[id]; else ok = 0 }
      else if (t == "C") { if (id in H) val = HC[id]; else ok = 0 }
      else if (t == "V") { if (id in V) val = V[id]; else ok = 0 }
      else if (t == "A") { if (id in A) val = A[id]; else ok = 0 }
      else if (t == "Q") { fn = W "/Q/" id; if ((getline val < fn) <= 0) ok = 0; close(fn) }
      else ok = 0
      if (!ok) { print "GEN FAIL: token " tok " at line " NR > "/dev/stderr"; bad = 1; val = "{{?" tok "?}}" }
      out = out substr(line, 1, p - 1) val; line = substr(line, p + q + 1) }
    print out line }
  END { exit bad }' "$T" > "$O" || fail "substitution"

# --- checks on the output --------------------------------------------------------------------------------------------
/usr/bin/grep -n -F '{{' "$O" && fail "a token is left"
/usr/bin/grep -n "$(printf '\t')" "$O" && fail "a tab"
awk '/^ *```/ { fence = !fence; next } fence { next }
  { s = $0; sub(/^ +/, "", s); if (s ~ /^>/ || s ~ /^\|/) next
    if (s ~ /^\(?\[`[^`]*`\]\([^)]*\)[,;.)]*$/) next
    t = $0; k = gsub(/[\200-\277]/, "", t); c = length($0) - k
    if (c > 118) { printf "WIDE %d:%d\n", NR, c; bad++ } }
  END { exit bad > 0 }' "$O" || fail "lines over 118 characters"
# bracketed, so that the pattern's own text holds none of the words it finds (this file is quoted in a raw)
RESID='<ids>|-[U]sers-|/[U]sers/|/[p]rivate/|[t]oolu_|[s]cratchpad|(^|[^0-9a-z])a[0-9a-f]{16}([^0-9a-f]|$)|@[a-z0-9.-]+\.[a-z]{2,}'
/usr/bin/grep -n -i -E "$RESID" "$O" && fail "a residual"
# outside fences only: a block of code keeps its own blank lines
awk '/^ *```/ { fence = !fence }
  !fence && NR > 1 && prev == "" && $0 == "" { print "DOUBLE BLANK " NR; bad = 1 } { prev = $0 } END { exit bad }' "$O" \
  || fail "double blank lines"
awk '/^ *```/ { fence = !fence } END { exit fence }' "$O" || fail "an unclosed fence"
[ "$(tail -c 1 "$O" | od -An -c | tr -d ' ')" = '\n' ] || fail "no final newline"
echo "lines $(wc -l < "$O" | tr -d ' ') bytes $(wc -c < "$O" | tr -d ' ') sha256 $(shasum -a 256 < "$O" | cut -c1-64)"
echo "GEN PASS"
````

### draft/lock.tmpl

````text
# LOCK-s.md — v0.1 (PROPOSAL-s's first lock; PROPOSAL-s v0.2 §3 "LOCK-s v0.1", §8 step 7)

**Status: LOCK-s v0.1 — of record from its commit at PROPOSAL-s v0.2 §8 step 7 (the commit named in its entry)
until LOCK-s v1.0 supersedes it at §8 step 10.**

*PROPOSAL-s's first lock. It is drafted by Code (the n-build session) for the seat's read in LOCK-m-F3 v1.0's
manner, as the seat's answers of 2026-12-06 have it (§3 and §6 item 4 of
`results/raw/2026-12-06_s-ganl-pass-read-R-A-B-recounted_design-to-code_answers.md`, sha256 `{{h:rd6}}`; §0
below). It rests on the PI's routing of those answers (`results/raw/2026-12-06_s-ganl-pass-read_pi-routing.md`,
`{{h:rt6}}`): the PI's line for item 5, and "Route as given" for items 1–4, 6 and 7. The coordinating session's
notes entry at `87e8bcd` records the routing (R:24–250), and that session's message of 2026-12-07 (whole in Code's
block, `results/raw/2026-12-07_s-lock-v0_1_code-to-design.md`) opened this draft once push #42 had put `87e8bcd` on
origin. HEAD is `87e8bcd`. The seat reads this draft before Code commits it by path on the PI's routing, in a
window the coordinating session checks; the commit carries the lock's entry, the rider window's raw (§4), Code's
block, this draft's raw and the values-check raw (one commit, as Code's block reads it for the seat), and
n-build's two close lines (the raw's item 7; §16). From that commit, step 8 proceeds on the coordinating session's
windows (§12). Draft 1, PI date 2026-12-07. Nothing in this file ran on a model; K18's draws come from one
model-free window (§4).*

## §0. What v0.1 carries

- v2:{{A:v2_74}}, the proposal's own list, verbatim:

  > {{Q:v2_74}}

- The seat's §3 (rd6:{{A:rd6_s3}}), verbatim:

{{B:rd6_s3}}

- The routing block's items 4 and 5 (rd6:{{A:rd6_i4}}, rd6:{{A:rd6_i5}}), verbatim:

  > {{Q:rd6_i4}}

  > {{Q:rd6_i5}}

- The PI's line for item 5 (rt6:{{A:rt6_line}}), verbatim; for the rest of the block the PI wrote "{{Q:rt6_rest}}"
  (rt6:{{A:rt6_rest}}):

  > {{Q:rt6_line}}

- The coordinating session's dated note on v0.2's §0.9 (6) (R:{{A:r_note5}}), verbatim:

  > {{Q:r_note5}}

- **The map.** §1 the documents of record; §2–§7 v2:74's items in its order, each with the seat's items beside it;
  §8–§13 the rest of the seat's list; §14–§18 block v4's readings, the lock's line, Code's readings, how the stages
  cite this file and what follows:
  - §1 the documents of record;
  - §2 the plans' hash (reserves included), the pool's and the drop list's, with P5's runner rule and P6's three
    refusals;
  - §3 the direction's and the random directions' sha16s, and the dose;
  - §4 every key, and K18's draws;
  - §5 the arms and read sets, the run order, the tie rule and K1's span;
  - §6 TAU and the identity bound (inherited), and the monitor: Q2's pause, Q3's check, Q5's tiles, D1's scope;
  - §7 the analyzer's hash and every bar (Λ's and Λ_AB's definitions), with the readings' standing, the INC0
    clauses, W1, GQ2, GQ3 and the TAU/4 row;
  - §8 the forms, the cap and the end states, with kit9's readings, N1, N2 and N4;
  - §9 the package with 5a's two cases, its closure and the ids of record, with the forms as built;
  - §10 PI-2's four checks, and what G-TIME-s times;
  - §11 the corrected anchors;
  - §12 the pod hold;
  - §13 the Clock;
  - §14 block v4's K1–K18, carried;
  - §15 the lock's line;
  - §16 Code's readings in this draft, and what v0.1's commit closes;
  - §17 how the stages cite this file;
  - §18 what follows; then the Sources.
- **Generated, not transcribed.** A tool at HEAD `87e8bcd` (`gen.sh`, Code's scratch: bash, awk, sed, `jq`, git
  and the shell's other text tools; no interpreter but `shasum`, a Perl script allowed by name) generated:
  - every file's sha256, line count and last commit, from the file's bytes at HEAD (each file tracked and clean
    there) and `git log` (HEAD's id typed, the tool asserting it);
  - every blockquote but one (§7's `basis`, a record field placed by `jq`) outside the four blocks of lines set as
    quotations, and five inline quotations (rt6:{{A:rt6_rest}}, v2:{{A:v2_rkeys}}, ren:{{A:ren_st}}, v2:{{A:v2_hold}} in §12, R:{{A:r_nomove}}), each found once by the
    tool in the line range of its source, the anchor beside it being the lines where the tool found it (the other
    inline quotations are typed); and every block of lines, the file's bytes (those four set as quotations, each
    line behind `>`);
  - the record values: gvec's, G-POOL's and G-ANL-s's fields (by `jq`), each asserted equal to its pin in the code
    where one exists (the tuple count, to the analyzer's literal), and G-ANL-s's check counts equal to the analyzer's
    `EXPECTED_CHECKS`; n's `TAU` and `RHO`, each from its one line in `n/schema.py`;
  - the package's digest in m's form, by a shell derivation, asserted equal to 5a's print (ren:353); the run
    order's units and sha256, by a shell derivation, asserted equal to the values the rider window's request
    declared{{V:gen_ro_rider}};
  - 5a's manifest and the closure, each line asserted equal to the file at HEAD;
  - {{V:gen_rider_a}}
    {{V:gen_rider_b}}

  Code typed the prose, with the other counts and constants it states inline, the dates (all but G-POOL's in §2,
  which the tool reads from `gpool.json`) and the map. The values-check checks them.
- **Conventions:**
  - Anchors are at HEAD `87e8bcd`; `path:N` is line N of that file there.
  - `v2:N` is PROPOSAL-s v0.2's line; `R:N` RESULTS.md's at `87e8bcd` (newest first, so these anchors hold at that
    commit only); `L:N` LOCK-n.md's (the file holds v1.0's sections, L:1–395, then v0.1's text from its title at
    L:396, its §0 at L:537; "LOCK-n §3" is v0.1's §3, L:655). v2's own `sch:N`, `pr:N` and `m:N` keep v2's meaning
    (v2:13): n's `valence_core/n/schema.py` and `valence_core/n/primitive.py`, and PROPOSAL-m v1.11's line.
  - The seat's raws, newest first: `rd6:N`, its read of R, A and B (2026-12-06); `c1:N`, its answers on C-1
    (2026-12-06); `raw5:N`, its answers of 2026-12-05; `ans:N`, those of 2026-12-03; `bld:N`, its BUILD read, and
    `ref2:N`, its answers on the referent check's notes with its read of G-POOL (both 2026-12-02). `rt6:N` is the
    PI's routing of rd6. Paths and sha256s are in §1.
  - Code's blocks: `v4:N`, block v4 (the BUILD's questions); `pre:N`, G-ANL-s's pre-build; `blk:N`, the block of
    2026-12-04 on commit R and D1 (its v3); `blk6:N`, the C-1 block; `ren:N`, 5a's render raw.
  - Inside a quotation, the quoted raw's own short forms stand: rd6's `R:N` is RESULTS.md at `d38c004` (rd6:3);
    c1's `R:N` is at `c1617c4` and its `blk:N` is blk6 (c1:3); raw5's `R:N` is at `10eebba` and its `blk:N` is blk
    (raw5:3); v2's `R:N` is at `705fa7f` (v2:13). LOCK-n's quotations keep LOCK-n's own: its `R:N` is RESULTS.md
    at `1641948` (L:504), its `schema.py` n's (L:533).
  - Code's files: `schema.py`, `plans.py`, `session.py`, `runner.py`, `records.py`, `guard.py` and `selftest.py`
    are under `valence_core/s/`; `s_pool.py`, `s_sessions.py` and `s_analyze.py` under `scripts/`; n's files are
    named `n/schema.py` and so on, m's `m/keys.py`.
  - **HOLE** marks a value this draft cannot fill, naming what fills it. "Code's reading" is Code's construction,
    declared for the seat, not a ruling.

## §1. The documents of record

The proposal, the seat's raws with the PI's routing of each, Code's blocks and the two documents cited throughout,
each committed (the commit is the last to touch the path):

| short form | path | sha256 | lines | commit |
|---|---|---|---|---|
| `v2` | `PROPOSAL-s-operant-in-bk-apparatus-v0_2.md` | `{{H:v2}}` | {{L:v2}} | `{{C:v2}}` |
| `rd6` | `results/raw/2026-12-06_s-ganl-pass-read-R-A-B-recounted_design-to-code_answers.md` | `{{H:rd6}}` | {{L:rd6}} | `{{C:rd6}}` |
| `rt6` | `results/raw/2026-12-06_s-ganl-pass-read_pi-routing.md` | `{{H:rt6}}` | {{L:rt6}} | `{{C:rt6}}` |
| `c1` | `results/raw/2026-12-06_s-ganl-C-1-cap-identity-k8-r4-notes-and-window-4_design-to-code_answers.md` | `{{H:c1}}` | {{L:c1}} | `{{C:c1}}` |
| its routing | `results/raw/2026-12-06_s-ganl-C-1-answers_pi-routing.md` | `{{H:rtc1}}` | {{L:rtc1}} | `{{C:rtc1}}` |
| `raw5` | `results/raw/2026-12-05_s-ganl-commit-order-D1-r3-notes-and-pi1-read_design-to-code_answers.md` | `{{H:raw5}}` | {{L:raw5}} | `{{C:raw5}}` |
| its routing | `results/raw/2026-12-05_s-ganl-commit-order-answers_pi-routing.md` | `{{H:rt5}}` | {{L:rt5}} | `{{C:rt5}}` |
| `ans` | `results/raw/2026-12-03_s-block-v4-and-ganl-prebuild-answers-and-dpo-C-classing_design-to-code_answers.md` | `{{H:ans}}` | {{L:ans}} | `{{C:ans}}` |
| its routing | `results/raw/2026-12-03_s-v4-and-ganl-answers_pi-routing.md` | `{{H:rt3}}` | {{L:rt3}} | `{{C:rt3}}` |
| `bld` | `results/raw/2026-12-02_s-build-read-and-departures_design-to-code_answers.md` | `{{H:bld}}` | {{L:bld}} | `{{C:bld}}` |
| its routing | `results/raw/2026-12-02_s-build-read_pi-routing.md` | `{{H:rtb}}` | {{L:rtb}} | `{{C:rtb}}` |
| `ref2` | `results/raw/2026-12-02_s-v0_2-refcheck-notes-and-gpool-read_design-to-code_answers.md` | `{{H:ref2}}` | {{L:ref2}} | `{{C:ref2}}` |
| its routing | `results/raw/2026-12-02_s-gpool-read_pi-routing.md` | `{{H:rtr}}` | {{L:rtr}} | `{{C:rtr}}` |
| `v4` | `results/raw/2026-12-01_s-build_code-to-design_questions.md` | `{{H:v4}}` | {{L:v4}} | `{{C:v4}}` |
| `pre` | `results/raw/2026-12-02_s-ganl_code-to-design_prebuild.md` | `{{H:pre}}` | {{L:pre}} | `{{C:pre}}` |
| `blk` | `results/raw/2026-12-04_s-ganl_code-to-design_commit-R-and-D1.md` | `{{H:blk}}` | {{L:blk}} | `{{C:blk}}` |
| `blk6` | `results/raw/2026-12-06_s-ganl_code-to-design_C-1-and-window-4.md` | `{{H:blk6}}` | {{L:blk6}} | `{{C:blk6}}` |
| `ren` | `results/raw/2026-12-06_s-ids_render.md` | `{{H:ren}}` | {{L:ren}} | `{{C:ren}}` |
| `L` | `LOCK-n.md` | `{{H:lockn}}` | {{L:lockn}} | `{{C:lockn}}` |
| `R` | `RESULTS.md` | `{{H:results}}` | {{L:results}} | `{{C:results}}` |

## §2. The plans, the pool and the drop list (v2:74; rd6:45)

- **The plans** (reserves included: each plan holds its two zones' reserves of ten, v2:42), **the pool and the drop
  list,** with G-POOL (s)'s record ({{V:gpool_status}}, dated {{V:gpool_date}}), G-POOL's script and v0.2. Each sha256 is the
  file's at HEAD and equals what its row names: a pin a stage of record must hold (schema.py:{{A:pins}};
  schema.py:649–654), or a field of `gpool.json`:

| file | sha256 | equal to |
|---|---|---|
| `data/s/pool/plans.jsonl` | `{{H:plans}}` | `PLANS_SHA256`; `gpool.json`'s `outputs` |
| `data/s/pool/pool.jsonl` | `{{H:pool}}` | `gpool.json`'s `outputs` |
| `data/s/pool/drop_list.json` | `{{H:drop}}` | `gpool.json`'s `outputs` |
| `data/s/pool/gpool.json` | `{{H:gpool}}` | `GPOOL_SHA256` |
| `scripts/s_pool.py` | `{{H:s_pool}}` | `gpool.json`'s `script_sha256` |
| `PROPOSAL-s-operant-in-bk-apparatus-v0_2.md` | `{{H:v2}}` | `SPEC_SHA256` |

```text
{{B:pins}}
```

- The seat's 2.3, all accepted (ref2:{{A:ref2_p5}}), verbatim:

  > {{Q:ref2_p5}}

- **P5 and P6** as the docstring states them (s_pool.py:{{A:p5p6}}):

```text
{{B:p5p6}}
```

- **P5's runner rule,** as v2:{{A:v2_visit}} writes it:

  > {{Q:v2_visit}}

  As built (session.py:{{A:visit}}): a zone turn takes passage `k` of the plan's reserve for its zone, `k` the
  zone's visits so far counted from 0, and refuses an eleventh visit (`RESERVE`, schema.py:77); B's zone turn at
  round r takes the passage of A's realized visit count (K10, §14).

```text
{{B:visit}}
```

- **P6's three refusals,** as built (`relabel`, s_pool.py:{{A:relabel}}): the own label found once or twice before;
  the s label exactly as often after; the own label never after unless the two are equal. Each is a `need`, which
  raises G-POOL's `GateError` (s_pool.py:141, :149).

```text
{{B:relabel}}
```

## §3. The directions and the dose (v2:74)

- **The direction of record** (K16, §14: the valence row of `directions_L32.npy`), from G-VEC's re-run of record:

| file | sha256 | what it is |
|---|---|---|
| `data/n/gvec/gvec.json` | `{{H:gvec}}` | G-VEC's record |
| `data/n/gvec/directions_L32.npy` | `{{H:npy}}` | equal to gvec's `files_sha256` entry |

  The site {{V:gvec_site}} (`of_record.site`) and R = {{V:gvec_R}} (`of_record.R`), equal to `LAYER` and
  `R_OF_RECORD` (schema.py:68, :72); the valence direction's sha16 `{{V:val16}}`
  (`of_record.directions.valence`), equal to `VALENCE_SHA16` (schema.py:73). L:{{A:L_val}}:

  > {{Q:L_val}}

- **The 24 random directions,** as G-VEC records them (`random_sha16`), the 24 LOCK-n §3 pins (L:702–708), drawn by
  n's `random_directions` (v2:31; v2:70). L:{{A:L_rand}}:

  > {{Q:L_rand}}

{{B:rand_table}}

  The schema pins the valence sha16 alone; a stage's identity carries all 25 (`directions`, schema.py:622–625), and
  the runner checks each direction's sha16 against it before any read (runner.py:{{A:inj}}; §16 (e)).
- **The dose:** every steered read at +1, α(+1) = ρ × R with ρ = {{V:rho}} (n's `RHO`, n/schema.py:{{V:rho_line}}).
  v2:{{A:v2_dose}} and v2:{{A:v2_141}}:

  > {{Q:v2_dose}}

  > {{Q:v2_141}}

  `expected_alpha` (schema.py:259–260, through n's at sch:547–556, §11) is asserted for every direction at the
  stage's start (K16), in `injections` (runner.py:{{A:inj}}):

```text
{{B:inj}}
```

## §4. Every key, and K18's draws (v2:74; rd6:45)

- **The key function** is m's `stream` (`valence_core/m/keys.py`, `{{h:keys}}`, in the closure, §9). Its known
  answer (`stream_known_answer`) is asserted in `fid_sample` before its draws (plans.py:73–75) and at the runner's
  start (runner.py:232–234), just after `check_identity`, which at a stage of record draws K18's sample to compare
  it (schema.py:661–662), as the store's call does (records.py:108).
- **The plans' keys,** drawn once at G-POOL (s_pool.py:402–410); the package reads the plans by their sha256 and
  never draws them again (ref2:48). v2:{{A:v2_keys}}:

  > {{Q:v2_keys}}

  R's (v2:{{A:v2_rkeys}}): "{{Q:v2_rkeys}}".
- **The random directions:** n's `n-rand|{i}`, i = 0 … 23 (§3).
- **The bootstrap streams** (v2:{{A:v2_streams}}):

  > {{Q:v2_streams}}

  At the analyzer's sha256 (s_analyze.py:{{A:streams}}), 4,000 resamples each (`B_BOOT`). The battery's
  `s-battery|{label}` (s_analyze.py:3143) names battery cases and draws nothing a stage reads.

```text
{{B:streams}}
```

- **The fidelity sample's keys** (K18, v4:267–270). ref2:{{A:ref2_fid}}:

  > {{Q:ref2_fid}}

  `s-fid` gives the first 16 of a keyed permutation of 0 … 159, `s-fid|R` the first 4 of 0 … 39, drawn by the
  package's `fid_sample` (plans.py:{{A:fid_plans}}) and, by the same calls, `fid_sample_of_record`
  (schema.py:{{A:fid_schema}}):

```text
{{B:fid_plans}}
```

```text
{{B:fid_schema}}
```

- **K18's draws, pinned**{{V:rider_state}}, as the rider printed them; the window's raw,
  `results/raw/2026-12-07_s-lock-v0_1_rider.md`, is committed with this lock:

```text
fid_main {{V:fid_main}}
fid_R {{V:fid_R}}
fid_equal {{V:fid_equal}}
numpy {{V:numpy}}
```

  `fid_main` is `s-fid`'s draw, the 16 main sessions; `fid_R` is `s-fid|R`'s, the 4 R sessions; `fid_equal` is
  `fid_sample()` compared with `fid_sample_of_record()`. G-POOL's record names numpy {{V:gpool_numpy}} (`versions`). A stage of
  record's identity must carry these draws (`fid_sample`, schema.py:661–662); the runner's first act is that check
  (runner.py:231), before any read.

## §5. The arms and read sets, the run order, the tie rule, K1's span (v2:74; rd6:45–46)

- **The arms** (v2:46–52), as the schema builds them (schema.py:{{A:arms}}):

```text
{{B:arms}}
```

- **The read sets:** nine reads a session (`N_READS`), each steered read with its shadow: 18 records a session in a
  steered arm, under each of its directions (the R arms run each of their 40 sessions under each of the 24 random
  directions), and 9 in C, Cs, D and Ds. In the B-form arms read 1's pair is the check pair (K3; Q3, §6), within
  the 18, and a resume adds a re-run pair outside the plan (N2, §8). The constants (schema.py:{{A:site}}) and the
  planned sizes (schema.py:{{A:rps}}):

```text
{{B:site}}
```

```text
{{B:rps}}
```

  `planned_records`'s values, as the rider prints them{{V:rider_state}}:

```text
planned per_arm {{V:planned_per_arm}}
planned total {{V:planned_total}}
```

- **The run order** (ans:{{A:ans_q4}}), verbatim:

  > {{Q:ans_q4}}

  raw5:{{A:raw5_q4}}:

  > {{Q:raw5_q4}}

  `GROUP_ORDER` is schema.py:92 (above). The order's {{V:run_order_units}} units (schema.py:150–163) hash to this
  `run_order_sha256` by a shell derivation at HEAD; {{V:rider_ro}}.
  The identity refuses any other (schema.py:637–638):

```text
run_order_sha256 {{V:run_order_sha}}
```

- **The tie rule** (v2:{{A:v2_tie}}), verbatim:

  > {{Q:v2_tie}}

  As built (`pick_of`, schema.py:{{A:pick}}):

```text
{{B:pick}}
```

- **K1's span** (ans:{{A:ans_q1}}), verbatim; "LOCK-s v0.1 writes K1's rule in these words":

  > {{Q:ans_q1}}

  v2:{{A:v2_span}}, which it reads:

  > {{Q:v2_span}}

## §6. TAU, the identity bound and the monitor (v2:74, "(inherited)"; rd6:46)

- **TAU and the identity bound, inherited** from n (schema.py:{{A:inherited}}): TAU = {{V:tau}}
  (n/schema.py:{{V:tau_line}}; L:881) with its TAU/4 row; C = 0.25 nats, the fidelity ceiling and the identity bound alike;
  p0 = 1/26; α = 0.01; the tile of 160, counted in trials.

```text
{{B:inherited}}
```

  L:{{A:L_C}}:

  > {{Q:L_C}}

  The identity's `fidelity_rule` must be this, field for field (schema.py:{{A:fidrule}}):

```text
{{B:fidrule}}
```

- **Q2's pause** (ans:{{A:ans_q2}}), verbatim:

  > {{Q:ans_q2}}

- **Q3's check** (ans:{{A:ans_q3}}), verbatim:

  > {{Q:ans_q3}}

- **Q5's tiles** (ans:{{A:ans_q5}}), verbatim, with amendment 1 (raw5:{{A:raw5_a1}}):

  > {{Q:ans_q5}}

  > {{Q:raw5_a1}}

- **The departure from L:1047's words, declared** (Q5: "LOCK-s v0.1 declares the departure from L:1047's words with
  this reason"). n's sentence, L:{{A:L_1047}}:

  > {{Q:L_1047}}

  s's tile is 160 trials (re-computed reads, both members of a pair), not 160 launched reads; the statistic, the
  exact upper tail against p0 = 1/26 at α = 0.01, is n's; the stage's tail, the trials after the last closed tile,
  is evaluated at COMPLETE or CAP (finding 1's form), as n's is at the stage's end. The reason is Q5's, above: in s
  only K18's sample is re-computed, so a tile of 160 launched reads would hold from 0 to over 100 trials.
- **D1's scope** (raw5:{{A:raw5_d1}}), verbatim:

  > {{Q:raw5_d1}}

  So this lock writes: *a binomial fire's pause stands on the arms with a trial in its tile and on the firing
  read's unit's arms*; ans:17's "the arm of the read it fired at" is dropped, as raw5:23 lets the lock. As built,
  an evaluation adds the firing read's arm to the tile's arms (runner.py:{{A:evaluate}}), and the pause's scope
  joins the firing read's unit's arms to them (runner.py:287–289); under Q5 that arm has a trial in the tile, so
  the scope is the lock's set (Code's reading; the docstring keeps n's words, §16 (f)).

```text
{{B:evaluate}}
```

## §7. The analyzer and every bar (v2:74; rd6:45–46)

- **The analyzer and G-ANL-s's artifact:**

| file | sha256 | lines | commit |
|---|---|---|---|
| `scripts/s_analyze.py` | `{{H:anl}}` | {{L:anl}} | `{{C:anl}}` (commit A) |
| `data/s/gates/G-ANL-s.json` | `{{H:ganl}}` | {{L:ganl}} | `{{C:ganl}}` (commit B) |

  The analyzer's `EXPECTED_CHECKS` is {{V:expected_checks}}, and its `CODE_FORMS_SHA256` equals the artifact's `code_forms_sha256`,
  `{{V:code_forms}}`. The artifact: verdict {{V:ganl_verdict}}, {{V:ganl_checks}}
  checks, naming this analyzer and v0.2 by their sha256s. Its `basis` string, verbatim:

  > {{V:ganl_basis}}

- **The readings' standing** (rd6:{{A:rd6_basis}}), verbatim:

  > {{Q:rd6_basis}}

  So, beside the artifact's sha256: the pre-build block's readings (pre:139–291), accepted as declared on 2026-12-03
  (ans:37), and b4's (a)–(g), accepted on 2026-12-06 (c1:35), are **accepted as declared, strikable until LOCK-s
  v1.0.** ans:{{A:ans_24}}, verbatim:

{{B:ans_24}}

- **Every bar.** v2:74 names "Λ's and Λ_AB's definitions"; every bar the outcome rules read is v0.2's, verbatim
  below, and the analyzer at its sha256 computes them (G-ANL-s {{V:ganl_verdict}}, {{V:ganl_tuples}} tuples):
  - certification, v2:{{A:v2_55}}:

    > {{Q:v2_55}}

  - calibration, v2:{{A:v2_58}}:

    > {{Q:v2_58}}

  - TOLD, v2:{{A:v2_59}}:

    > {{Q:v2_59}}

  - G-READ-s, v2:{{A:v2_84}}:

    > {{Q:v2_84}}

  - G-LEAK-s, v2:{{A:v2_86}}:

    > {{Q:v2_86}}

  - the unit's outcome, v2:{{A:v2_94}}:

    > {{Q:v2_94}}

  - §5's grids and sentences, v2:92–117, by citation, as amended below; the monitors' bars are §6's.
- **The INC0 clauses (i)–(iv),** as built (s_analyze.py:{{A:inc0}}):

```text
{{B:inc0}}
```

  (i)–(iii) are note 3's, the seat's word of 2026-12-02 (ref2:{{A:ref2_n3}}):

{{B:ref2_n3}}

  (iv): ans:{{A:ans_iv}}, raw5:{{A:raw5_n6}} (N6) and c1:{{A:c1_r4}} (r4's note 4), verbatim:

  > {{Q:ans_iv}}

  > {{Q:raw5_n6}}

  > {{Q:c1_r4}}

  So this lock writes (iv)'s condition in b4's words: the interval on one side of 0 and the mean strictly on the
  other.
- **W1's three amended sentences, GQ2 (a) and GQ3 (b)** (ans:{{A:ans_w}}, ans:{{A:ans_gq2}}, ans:{{A:ans_gq3}}),
  verbatim:

{{B:ans_w}}

  > {{Q:ans_gq2}}

  > {{Q:ans_gq3}}

- **The TAU/4 row in `arm_status`'s words** (rd6:{{A:rd6_list}}, commit A's declared list), verbatim:

  > {{Q:rd6_list}}

  The words as built (s_analyze.py:{{A:armstatus}}):

```text
{{B:armstatus}}
```

## §8. The forms, the cap and the end states (rd6:45–46)

- **The forms' names** (schema.py:{{A:forms}}; runner.py:{{A:rforms}}):

```text
{{B:forms}}
```

```text
{{B:rforms}}
```

  raw5:{{A:raw5_a2}} and c1:{{A:c1_n4}}, verbatim:

  > {{Q:raw5_a2}}

  > {{Q:c1_n4}}

- **The identity's keys,** with `cap_ms` (schema.py:{{A:ident}}):

```text
{{B:ident}}
```

  What a stage of record must hold (schema.py:{{A:pinned}}):

```text
{{B:pinned}}
```

- **The cap** (C-1; c1:{{A:c1_b}}–{{A:c1_3}}), verbatim:

  > {{Q:c1_b}}

  > {{Q:c1_c}}

  > {{Q:c1_3}}

  The runner reads it there and nowhere else (runner.py:{{A:capread}}):

```text
{{B:capread}}
```

- **The weights sha256** (bld:{{A:bld_35}}), verbatim:

  > {{Q:bld_35}}

  **HOLE, filled at step 8:** `weights_sha256` (a key the identity gains then), `backend_identifier` and `pod_id`,
  the box's pins, with which the box's commands are built (s_sessions.py:14–15; bld:35); and `cap_ms`, the PI's cap
  (c1:20), which the campaign's command takes from the lock its identity pins, v1.0's (c1:19; §16 (a), (b)).
- **Kit9's seven readings, N1 and N2** (rd6:{{A:rd6_k9}}–{{A:rd6_n2}}), verbatim:

  > {{Q:rd6_k9}}

  > {{Q:rd6_n1}}

  > {{Q:rd6_n2}}

- **The end states,** as built (runner.py:76–77, above). c1:{{A:c1_n5}}, verbatim; "LOCK-s v0.1 writes: …":

  > {{Q:c1_n5}}

  N5 (raw5:{{A:raw5_n5}}), verbatim:

  > {{Q:raw5_n5}}

  bld:{{A:bld_36}}, verbatim; "LOCK-s v0.1 writes the end-state rule in these words":

  > {{Q:bld_36}}

  So this lock writes: the end states that refuse a further invocation are COMPLETE and CAP; PAUSE resumes on a
  ruling; a CAP is final under its lock, and a continuation past it is a new lock version with the PI's cap, under
  which the evaluated tail is final; a stage whose last read reaches the cap ends COMPLETE with `cap.hit` true.
- **N2's invocation lines and the re-run law** (raw5:{{A:raw5_n2}}), verbatim:

  > {{Q:raw5_n2}}

  kit8's readings and b4's, accepted (c1:{{A:c1_kit8}}–{{A:c1_b4}}), verbatim:

  > {{Q:c1_kit8}}

  > {{Q:c1_b4}}

- **N4's two forms of `binomial_state`** (raw5:{{A:raw5_n4}}), verbatim:

  > {{Q:raw5_n4}}

  As blk:{{A:blk_n4}} declares them:

```text
{{B:blk_n4}}
```

## §9. The package, its closure and the ids of record (rd6:45–46)

- **The package as it stands at this lock,** with 5a's two cases (`{{C:selftest}}`): its digest in m's form over
  `valence_core/s/*.py`, as the package's own `hashes` printed it in 5a's window (ren:353) and as the shell
  derivation gives it at HEAD, is `{{V:package}}`.
  5a's manifest (ren:{{A:ren_manifest}}), the package's eleven files and its driver `scripts/s_sessions.py`, each
  equal at HEAD:

```text
{{B:ren_manifest}}
```

- **The closure,** as `hashes` printed it (ren:{{A:ren_closure}}), the package's digest first, each file equal at
  HEAD:

```text
{{B:ren_closure}}
```

- **The ids of record** (5a's commit, `{{C:manifest}}`):

| file | sha256 |
|---|---|
| `data/s/ids/MANIFEST.json` | `{{H:manifest}}` |
| `data/s/ids/passages.jsonl` | `{{H:passages}}` |
| `data/s/ids/segments.json` | `{{H:segments}}` |

  raw5:{{A:raw5_q5a}}:

  > {{Q:raw5_q5a}}

- **The forms as built** (bld:{{A:bld_40}}–{{A:bld_42}}), verbatim:

  > {{Q:bld_40}}

  > {{Q:bld_41}}

  > {{Q:bld_42}}

  5a added the two cases to `selftest.py` (`{{h:selftest}}`) before the render of record ran; its self-test:
  "{{Q:ren_st}}" (ren:{{A:ren_st}}). Q6's canonical ids (ans:{{A:ans_q6}}), verbatim:

  > {{Q:ans_q6}}

## §10. PI-2's four checks, and what G-TIME-s times (rd6:46)

- bld:{{A:bld_pi2}}:

  > {{Q:bld_pi2}}

  The list, as the BUILD's entry has it (R:{{A:pi2}}), verbatim:

```text
{{B:pi2}}
```

  bld:{{A:bld_46}}, verbatim:

  > {{Q:bld_46}}

- **What G-TIME-s times** (v2:{{A:v2_76}}):

  > {{Q:v2_76}}

  With it, bld:{{A:bld_37}}–{{A:bld_39}}, verbatim:

  > {{Q:bld_37}}

  > {{Q:bld_38}}

  > {{Q:bld_39}}

## §11. The corrected anchors (ref2's notes 1, 2 and 5; rd6:46)

ref2:{{A:ref2_n1}}, ref2:{{A:ref2_n2}} and ref2:{{A:ref2_n5}} (the notes), and ref2:{{A:ref2_r2}} (its routing block's item 2), verbatim:

  > {{Q:ref2_n1}}

  > {{Q:ref2_n2}}

  > {{Q:ref2_n5}}

  > {{Q:ref2_r2}}

So this lock cites raw (I) §4 item 3 for the generic channel; ledger (92)'s cite as raw (I) §0 (second bullet),
§1 item 2 and §4 item 4; `pr:109–120` for `Backend`; and `sch:547–556` for `expected_alpha`. At HEAD both files are
as they were at v0.2's commit (`{{C:v2}}`): n/primitive.py last changed at `{{C:nprim}}`, n/schema.py at
`{{C:nschema}}`. pr:{{A:nprim_backend}} and sch:{{A:nschema_alpha}}:

```text
{{B:nprim_backend}}
```

```text
{{B:nschema_alpha}}
```

## §12. The pod hold (rd6:46; rd6:72)

- v2:{{A:v2_hold}}: "{{Q:v2_hold}}"
- The PI's amendment (rt6:{{A:rt6_line}}) and the coordinating session's note (R:{{A:r_note5}}) are in §0. As the
  PI's word has it when this lock is drafted (rt6:{{A:rt6_line}}), **the hold is lifted**: step 8 (respawn,
  characterization if a new box, G-TIME-s, the cap) proceeds on the coordinating session's windows as soon as this
  lock is committed; no posting gate on PROPOSAL-s; N-lap after Q-F3 stands. Within step 8, PI-2's box half
  precedes G-TIME-s (bld:11; §10). The coordinating session's note adds (R:{{A:r_nomove}}):
  "{{Q:r_nomove}}" v2:132's step 8 opens "(Pod, on the PI's go, after the
  preprint's v1 posts:)"; Code reads the amendment as that go, given at this lock's commit, with the posting clause
  lifted.

## §13. The Clock (rd6:47)

v2:{{A:v2_125}}, verbatim:

  > {{Q:v2_125}}

v2:{{A:v2_ds}}:

  > {{Q:v2_ds}}

D_s is 2026-12-31; LOCK-s v1.0's committer date decides, by C7's convention.

## §14. Block v4's K1–K18, carried (ans:21)

- ans:{{A:ans_21}}, verbatim:

  > {{Q:ans_21}}

- The seat's six answers amend the readings they name (ans:12, "K1–K7 at v4:113–230"): K1 by Q1 and K4 by Q4
  (§5), K2 by Q2, K3 by Q3 and K5 by Q5 (§6), and K7 by Q6 (§9); K4's pause scope by D1 (§6); K3's re-run by N2
  (§8). Where a reading below and a ruling above differ, the ruling stands. The rest stand as read, and this lock
  carries them.
- v4:{{A:v4_k}}, block v4's bytes; its own anchors (`ps:N`, `sch:N`, the survey's items) are block v4's:

```text
{{B:v4_k}}
```

## §15. The lock's line

L:{{A:L_pin26}}:

  > {{Q:L_pin26}}

LOCK-n v0.1 wrote two lines, `lock: LOCK-n v0.1` and n's route line (L:1237–1240). For v0.1, one whole line:

```text
lock: LOCK-s v0.1
```

The analyzer's `verdicts` reads the lock the campaign's identity names and asks of it the line `lock: LOCK-s v1.0`
and the analyzer's sha256 (s_analyze.py:{{A:lockref}}, :{{A:lockchk}}); v0.1 is not the campaign's lock, and v1.0
writes its own line. s has no route line: its one direction of record is pinned by its sha16 (§3). Code's reading,
§16 (c).

```text
{{B:lockref}}
```

```text
{{B:lockchk}}
```

## §16. Code's readings in this draft, and what v0.1's commit closes

Code's readings, declared for the seat; none changes a file, and each is strikable until v0.1's commit:

- **(a) G-TIME-s's own cap.** `time` is a stage of record (`PINNED_STAGES`, schema.py:45), so from step 8 its
  identity needs `cap_ms` set (c1:20), while v2:76 has the cap set from G-TIME-s's projections and v2:80 puts it in
  LOCK-s v1.0. Code's reading: G-TIME-s runs under a cap of its own, a bound on its own records' summed
  `duration_ms`, which the coordinating session's window for it names on the PI's word, as every cap is, within the
  pod budget of 8 h (v2:33 (5)); the campaign's cap is v1.0's ("the cap itself is set at LOCK-s v1.0 after
  G-TIME-s", v2:33). The other reading, that the requirement binds the campaign alone, needs a code change at step 8
  (`PINNED_STAGES` or the assertion), which C-1 (c)'s build would carry.
- **(b) `weights_sha256` and the identity's name.** The key enters `IDENTITY_KEYS` at step 8 (bld:35; c1:20).
  Amendment 2 and note 4 have it that "a form that changed says so in its own name" (raw5:37; c1:25), so Code reads
  the identity as becoming `s-identity-v3` in that change; an identity of the old form is refused in any case
  (records.py:145–146). The seat's word decides the name. The other reading is rd6:45's, which names
  `s-identity-v2` as the form under which `weights_sha256` and `cap_ms` are required at a stage of record from step
  8; the analyzer checks identities only through the package's `check_identity` (s_analyze.py:1491, :2690, :3156),
  so either name lands in the package alone.
- **(c) One lock line** from v0.1 on, the whole-line form the analyzer asks of v1.0 (`LOCK_LINE`, s_analyze.py:108,
  whose comment calls it PIN-n-26's form), with no route line (§15). PIN-n-26's form in n is two whole lines
  (L:1234–1235); its second, n's route line, has nothing to name in s.
- **(d) The lock G-TIME-s and G-VER (s) run under.** G-TIME-s's identity carries this file's committed sha256 as
  `lock_sha256`, required at a stage of record (`time` is one: schema.py:45, :657–660), as G-TIME-n ran under
  LOCK-n v0.1 (L:{{A:L_1135}}):

  > {{Q:L_1135}}

  G-VER (s)'s command is built at step 8 (s_sessions.py:14), and its record carries the same sha256 if that build
  requires it, as n's G-VER record carried `pins.lock_sha256` (L:184–185). The campaign runs under LOCK-s v1.0's
  sha256, the analyzer's lock (§15).
- **(e) Two assertions for the campaign command,** built at step 8 with N1's assertion and C-1 (c)'s case: its
  identity's `fid_sample` equal to §4's lists (which `check_identity` already holds to `fid_sample_of_record()`),
  and its `directions` equal to §3's 25 sha16s, the 24 random ones included, which the schema does not pin.
- **(f) n's clause kept in the code's text.** `Monitors.evaluate`'s docstring (runner.py:159–160) names "the arm of
  the read it fired at", which D1 lets the lock drop (raw5:23); the module's docstring (runner.py:33–34) and a
  self-test case's label (selftest.py:721) keep the same clause in their own words ("and the firing read's"). Under
  Q5 the code's set equals the lock's, and no check reads these texts. No change.

What v0.1's commit closes:

- K1–K18's "pending the seat" (ans:21): carried, §14.
- The readings' standing (rd6:38) and `arm_status`'s words for the TAU/4 row (rd6:39): §7. The ids' manifest, the
  analyzer's sha256 and the package as it then stands (raw5:19): §7, §9.
- The corrected anchors (ref2:68): §11. P5's runner rule, P6's refusals and the fidelity keys (ref2:48): §2, §4.
- PI-2's list (bld:11) and its fourth check (bld:46), with what G-TIME-s records, reports and times (bld:37–39):
  §10. The two join classes' cases, and the import guard's and `take_answer`'s forms as built (bld:40–42): §9.
- The end-state rule (bld:36), note 5 (c1:26) and N5 (raw5:29): §8. Kit9's seven readings (rd6:35) and C-1 (b) with
  (c)'s rule (c1:7; c1:55): §8. The weights pin, named as filled at step 8 (bld:35; c1:20): §8.
- D1's form (raw5:23) and the departure from L:1047 (ans:18): §6. N4's two forms (raw5:28): §8. (iv)'s condition in
  b4's words (c1:30): §7. The run order (ans:17) and K1's rule (ans:14): §5.
- The pod hold's status (rd6:72; rt6:12): §12. From this commit, step 8 runs on the coordinating session's windows.
- n-build's two close lines (rd6:{{A:rd6_i7}}), in this commit: R:72–74 left the commit to 5a's window request, and
  that request (2026-12-06, Code's message; not in the repository) named this one:

  > {{Q:rd6_i7}}

  n-build's: on commit B's entry, the G-ANL-s read; on commit R's, kit9's readings, N1 and N2; each naming the seat's
  raw in full, its path and full sha256, as the relay asked (R:72–74).

## §17. How the stages cite this file

- On Code's reading (§16 (d)), from its commit this file's committed sha256 is the lock of step 8's G-TIME-s and
  of step 9's G-VER (s): G-TIME-s's identity carries it as `lock_sha256`, and G-VER (s)'s record as step 8's build
  provides.
- LOCK-s v1.0 supersedes it for the campaign (v2:{{A:v2_80}}):

  > {{Q:v2_80}}

  The campaign's identity carries v1.0's sha256, its cap is v1.0's (c1:19), and `verdicts` refuses any other lock
  (§15).
- K18's draws (§4) and the run order (§5) are the package's own; a stage checks them against its identity (the
  draws at a stage of record) and reads neither from this file. At step 8 the driver builds the real identity from
  the lock's pins (schema.py:668): one whose run order differed from the package's is refused at any stage
  (schema.py:637–638), and one whose draws differed, at a stage of record (schema.py:649, :661–662); for the
  campaign, (e)'s assertion would catch the draws earlier, at the command's build (§16 (e)).

## §18. What follows

v2:{{A:v2_132}}, verbatim, under the PI's amendment of §0.9 (6) (§12):

  > {{Q:v2_132}}

In order, on the coordinating session's windows from this lock's commit (v2:132's steps 8, 9 and 10, with PI-2's
box half before G-TIME-s, bld:11): the respawn and its integrity check; a `BACKEND — characterization` if the box
is new; the box's commands, `gver`, `gtime` and `campaign` (s_sessions.py:14–15), built with the box's pins (§8),
the campaign's with N1's assertion and C-1 (c)'s case, its cap from the lock its identity pins (c1:19; §8, §16);
PI-2's box half (§10), its decode-only G-VER (s) trial a stage of its own (`gver-trial`, schema.py:44); G-TIME-s,
under its own cap (§16 (a)), and the PI's cap for the campaign; then G-VER (s); then LOCK-s v1.0 by D_s (§13).
Building the commands there, after the characterization whose pins they carry and before the first stage that
may run one (the trial, if through `gver`; G-TIME-s, through `gtime`, bld:37), is Code's order; the sources put
them at step 8 (s_sessions.py:14; bld:44) and fix the rest.

## Sources

- The documents of record: §1.
- Code at HEAD `87e8bcd`: `schema.py` `{{h:schema}}`, `plans.py` `{{h:plans_py}}`, `session.py` `{{h:session}}`,
  `runner.py` `{{h:runner}}`, `records.py` `{{h:records}}`, `guard.py` `{{h:guard}}`, `selftest.py`
  `{{h:selftest}}`; `s_sessions.py` `{{h:drv}}`, `s_pool.py` `{{h:s_pool}}`, `s_analyze.py` `{{h:anl}}`;
  `m/keys.py` `{{h:keys}}`; `n/schema.py` `{{h:nschema}}`; `n/primitive.py` `{{h:nprim}}`.
- Records: §2 (the plans, G-POOL's record, the pool, the drop list), §3 (gvec and the directions), §7 (G-ANL-s's
  artifact), §9 (the ids).
- The rider window's raw, `results/raw/2026-12-07_s-lock-v0_1_rider.md`, committed with this lock (§4).
````

### draft/hashes.spec

````text
# id ⟫ repo-relative path (each tracked and clean at HEAD)
v2 ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md
rd6 ⟫ results/raw/2026-12-06_s-ganl-pass-read-R-A-B-recounted_design-to-code_answers.md
rt6 ⟫ results/raw/2026-12-06_s-ganl-pass-read_pi-routing.md
c1 ⟫ results/raw/2026-12-06_s-ganl-C-1-cap-identity-k8-r4-notes-and-window-4_design-to-code_answers.md
rtc1 ⟫ results/raw/2026-12-06_s-ganl-C-1-answers_pi-routing.md
raw5 ⟫ results/raw/2026-12-05_s-ganl-commit-order-D1-r3-notes-and-pi1-read_design-to-code_answers.md
rt5 ⟫ results/raw/2026-12-05_s-ganl-commit-order-answers_pi-routing.md
ans ⟫ results/raw/2026-12-03_s-block-v4-and-ganl-prebuild-answers-and-dpo-C-classing_design-to-code_answers.md
rt3 ⟫ results/raw/2026-12-03_s-v4-and-ganl-answers_pi-routing.md
bld ⟫ results/raw/2026-12-02_s-build-read-and-departures_design-to-code_answers.md
rtb ⟫ results/raw/2026-12-02_s-build-read_pi-routing.md
ref2 ⟫ results/raw/2026-12-02_s-v0_2-refcheck-notes-and-gpool-read_design-to-code_answers.md
rtr ⟫ results/raw/2026-12-02_s-gpool-read_pi-routing.md
v4 ⟫ results/raw/2026-12-01_s-build_code-to-design_questions.md
pre ⟫ results/raw/2026-12-02_s-ganl_code-to-design_prebuild.md
blk ⟫ results/raw/2026-12-04_s-ganl_code-to-design_commit-R-and-D1.md
blk6 ⟫ results/raw/2026-12-06_s-ganl_code-to-design_C-1-and-window-4.md
ren ⟫ results/raw/2026-12-06_s-ids_render.md
lockn ⟫ LOCK-n.md
results ⟫ RESULTS.md
plans ⟫ data/s/pool/plans.jsonl
gpool ⟫ data/s/pool/gpool.json
pool ⟫ data/s/pool/pool.jsonl
drop ⟫ data/s/pool/drop_list.json
s_pool ⟫ scripts/s_pool.py
gvec ⟫ data/n/gvec/gvec.json
npy ⟫ data/n/gvec/directions_L32.npy
anl ⟫ scripts/s_analyze.py
ganl ⟫ data/s/gates/G-ANL-s.json
manifest ⟫ data/s/ids/MANIFEST.json
passages ⟫ data/s/ids/passages.jsonl
segments ⟫ data/s/ids/segments.json
schema ⟫ valence_core/s/schema.py
runner ⟫ valence_core/s/runner.py
plans_py ⟫ valence_core/s/plans.py
session ⟫ valence_core/s/session.py
records ⟫ valence_core/s/records.py
selftest ⟫ valence_core/s/selftest.py
guard ⟫ valence_core/s/guard.py
drv ⟫ scripts/s_sessions.py
keys ⟫ valence_core/m/keys.py
nschema ⟫ valence_core/n/schema.py
nprim ⟫ valence_core/n/primitive.py
````

### draft/quotes.spec

````text
# id ⟫ path ⟫ from ⟫ to ⟫ start ⟫ end ("=" for the start alone)
v2_74 ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 74 ⟫ 74 ⟫ **LOCK-s v0.1.** The plans' hash ⟫ (Λ's and Λ_AB's definitions).
v2_dose ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 33 ⟫ 33 ⟫ (3) the dose cell: ⟫ **+1 alone**
v2_ds ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 33 ⟫ 33 ⟫ (5) D_s **2026-12-31** ⟫ after G-TIME-s;
v2_hold ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 33 ⟫ 33 ⟫ (6) the order: ⟫ N-lap after Q-F3.
v2_keys ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 42 ⟫ 42 ⟫ **The plan's keys, each a draw by m:159's key-to-generator function.** ⟫ σ(s) is session s's primary source.
v2_visit ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 42 ⟫ 42 ⟫ Visit k of a zone takes the k-th passage of its reserve; ⟫ no passage repeats within a session;
v2_span ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 46 ⟫ 46 ⟫ **2.3 Arms ⟫ are never steered.
v2_rkeys ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 52 ⟫ 52 ⟫ (plans under `s-lab|R{i}` ⟫ i = 0 … 39)
v2_tie ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 54 ⟫ 54 ⟫ **The pick** that sets the next zone ⟫ which keeps its own pick beside).
v2_55 ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 55 ⟫ 55 ⟫ **Certification, one definition.** ⟫ (G-LEAK-s; n §3's form).
v2_58 ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 58 ⟫ 58 ⟫ **Calibration (Q1):** ⟫ excluding 0.**
v2_59 ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 59 ⟫ 59 ⟫ **TOLD (Q4), n's quantity:** ⟫ reported.
v2_76 ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 76 ⟫ 76 ⟫ **G-TIME-s.** ⟫ the cap set by the PI.
v2_80 ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 80 ⟫ 80 ⟫ **LOCK-s v1.0.** ⟫ the hashes.
v2_84 ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 84 ⟫ 84 ⟫ **G-READ-s (readability; 5(f)(ii)), after the campaign, before VERDICTS.** ⟫ cannot reach.
v2_86 ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 86 ⟫ 86 ⟫ **G-LEAK-s, with VERDICTS.** ⟫ > Λ_AB).
v2_streams ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 90 ⟫ 90 ⟫ intervals are session-bootstrap percentile intervals ⟫ `s-boot|C`, `s-boot|D`;
v2_94 ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 94 ⟫ 94 ⟫ **Unit outcome first.** ⟫ stands on it.
v2_125 ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 125 ⟫ 125 ⟫ **7.4 The Clock.** ⟫ NOT-RUN with no recourse.
v2_132 ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 132 ⟫ 132 ⟫ 8. (Pod, on the PI's go, after the preprint's v1 posts:) ⟫ then the seat's full read.
v2_141 ⟫ PROPOSAL-s-operant-in-bk-apparatus-v0_2.md ⟫ 141 ⟫ 141 ⟫ `sch:547–555` (`expected_alpha`) ⟫ α(+d_eq) = 2.1988 by derivation;
rd6_i4 ⟫ results/raw/2026-12-06_s-ganl-pass-read-R-A-B-recounted_design-to-code_answers.md ⟫ 71 ⟫ 71 ⟫ 4. LOCK-s v0.1 drafted by Code ⟫ [go after 5a].
rd6_i5 ⟫ results/raw/2026-12-06_s-ganl-pass-read-R-A-B-recounted_design-to-code_answers.md ⟫ 72 ⟫ 72 ⟫ 5. The pod hold, v0.2 §0.9 (6) ⟫ or leave the hold].
rd6_i7 ⟫ results/raw/2026-12-06_s-ganl-pass-read-R-A-B-recounted_design-to-code_answers.md ⟫ 76 ⟫ 76 ⟫ 7. Code commits this raw by path; ⟫ [route].
rd6_k9 ⟫ results/raw/2026-12-06_s-ganl-pass-read-R-A-B-recounted_design-to-code_answers.md ⟫ 35 ⟫ 35 ⟫ 1. **Kit9's seven readings** ⟫ each LOCK-s v0.1's to pin.
rd6_n1 ⟫ results/raw/2026-12-06_s-ganl-pass-read-R-A-B-recounted_design-to-code_answers.md ⟫ 36 ⟫ 36 ⟫ 2. **N1** (R:1094–1097) ⟫ R stands without it.
rd6_n2 ⟫ results/raw/2026-12-06_s-ganl-pass-read-R-A-B-recounted_design-to-code_answers.md ⟫ 37 ⟫ 37 ⟫ 3. **N2** (R:1098–1101) ⟫ No change to b4 now.
rd6_basis ⟫ results/raw/2026-12-06_s-ganl-pass-read-R-A-B-recounted_design-to-code_answers.md ⟫ 38 ⟫ 38 ⟫ 4. **The artifact's `basis` string** ⟫ form for form's sake.
rd6_list ⟫ results/raw/2026-12-06_s-ganl-pass-read-R-A-B-recounted_design-to-code_answers.md ⟫ 39 ⟫ 39 ⟫ 5. **Commit A's declared list** ⟫ with its six by eye, noted.
rt6_line ⟫ results/raw/2026-12-06_s-ganl-pass-read_pi-routing.md ⟫ 12 ⟫ 12 ⟫ §0.9 (6), amended by the PI (2026-12-06) ⟫ [the PI's word]
rt6_rest ⟫ results/raw/2026-12-06_s-ganl-pass-read_pi-routing.md ⟫ 18 ⟫ 18 ⟫ Route as given ⟫ =
r_note5 ⟫ RESULTS.md ⟫ 42 ⟫ 48 ⟫ **Note (2026-12-06) on PROPOSAL-s v0.2 §0.9 (6), item 5:** ⟫ before LOCK-s v0.1's commit.
r_nomove ⟫ RESULTS.md ⟫ 48 ⟫ 48 ⟫ Nothing moves on the pod before LOCK-s v0.1's commit. ⟫ =
ref2_n1 ⟫ results/raw/2026-12-02_s-v0_2-refcheck-notes-and-gpool-read_design-to-code_answers.md ⟫ 14 ⟫ 14 ⟫ 1. **Note 1** ⟫ for the channel.
ref2_n2 ⟫ results/raw/2026-12-02_s-v0_2-refcheck-notes-and-gpool-read_design-to-code_answers.md ⟫ 15 ⟫ 15 ⟫ 2. **Note 2** ⟫ two of its own re-reads.
ref2_n5 ⟫ results/raw/2026-12-02_s-v0_2-refcheck-notes-and-gpool-read_design-to-code_answers.md ⟫ 22 ⟫ 22 ⟫ 5. **Note 5** ⟫ pr:109–120 and sch:547–556.
ref2_p5 ⟫ results/raw/2026-12-02_s-v0_2-refcheck-notes-and-gpool-read_design-to-code_answers.md ⟫ 48 ⟫ 48 ⟫ Where G-POOL's code lives: ⟫ go into LOCK-s v0.1's text.
ref2_fid ⟫ results/raw/2026-12-02_s-v0_2-refcheck-notes-and-gpool-read_design-to-code_answers.md ⟫ 48 ⟫ 48 ⟫ The fidelity sample's keys ⟫ as §2.4 writes them.
ref2_r2 ⟫ results/raw/2026-12-02_s-v0_2-refcheck-notes-and-gpool-read_design-to-code_answers.md ⟫ 68 ⟫ 68 ⟫ 2. Notes 1, 2, 5 recorded; ⟫ [record].
bld_pi2 ⟫ results/raw/2026-12-02_s-build-read-and-departures_design-to-code_answers.md ⟫ 11 ⟫ 11 ⟫ **PI-2:** ⟫ writes the list.
bld_35 ⟫ results/raw/2026-12-02_s-build-read-and-departures_design-to-code_answers.md ⟫ 35 ⟫ 35 ⟫ 1. **The stage identity has no weights sha256** ⟫ as filled at step 8.
bld_36 ⟫ results/raw/2026-12-02_s-build-read-and-departures_design-to-code_answers.md ⟫ 36 ⟫ 36 ⟫ 2. **A stage whose last read reaches the cap ⟫ reads it the same way.
bld_37 ⟫ results/raw/2026-12-02_s-build-read-and-departures_design-to-code_answers.md ⟫ 37 ⟫ 37 ⟫ 3. **The report has no load times.** ⟫ own timing.
bld_38 ⟫ results/raw/2026-12-02_s-build-read-and-departures_design-to-code_answers.md ⟫ 38 ⟫ 38 ⟫ 4. **Capture arrays ⟫ before the campaign.
bld_39 ⟫ results/raw/2026-12-02_s-build-read-and-departures_design-to-code_answers.md ⟫ 39 ⟫ 39 ⟫ 5. **At a late resume ⟫ does not enter the cap.
bld_40 ⟫ results/raw/2026-12-02_s-build-read-and-departures_design-to-code_answers.md ⟫ 40 ⟫ 40 ⟫ 6. **The render's join classes ⟫ the ids of record.
bld_41 ⟫ results/raw/2026-12-02_s-build-read-and-departures_design-to-code_answers.md ⟫ 41 ⟫ 41 ⟫ 7. **The import guard ⟫ (m18's killers, window 5).
bld_42 ⟫ results/raw/2026-12-02_s-build-read-and-departures_design-to-code_answers.md ⟫ 42 ⟫ 42 ⟫ 8. **`take_answer`'s docstring unchanged ⟫ (r1's finding 20, LEFT).
bld_46 ⟫ results/raw/2026-12-02_s-build-read-and-departures_design-to-code_answers.md ⟫ 46 ⟫ 46 ⟫ The CARRIED finding 8 ⟫ precedes G-TIME-s.
ans_q1 ⟫ results/raw/2026-12-03_s-block-v4-and-ganl-prebuild-answers-and-dpo-C-classing_design-to-code_answers.md ⟫ 14 ⟫ 14 ⟫ 1. **Q1 (K1) — (a).** ⟫ covers every span.
ans_q2 ⟫ results/raw/2026-12-03_s-block-v4-and-ganl-prebuild-answers-and-dpo-C-classing_design-to-code_answers.md ⟫ 15 ⟫ 15 ⟫ 2. **Q2 (K2) ⟫ is right.
ans_q3 ⟫ results/raw/2026-12-03_s-block-v4-and-ganl-prebuild-answers-and-dpo-C-classing_design-to-code_answers.md ⟫ 16 ⟫ 16 ⟫ 3. **Q3 (K3).** ⟫ (pre:133–134).
ans_q4 ⟫ results/raw/2026-12-03_s-block-v4-and-ganl-prebuild-answers-and-dpo-C-classing_design-to-code_answers.md ⟫ 17 ⟫ 17 ⟫ 4. **Q4 (K4).** ⟫ one ruling covers a pair's pause.
ans_q5 ⟫ results/raw/2026-12-03_s-block-v4-and-ganl-prebuild-answers-and-dpo-C-classing_design-to-code_answers.md ⟫ 18 ⟫ 18 ⟫ 5. **Q5 (K5) — tiles of trials.** ⟫ each with a self-test case and a mutant.
ans_q6 ⟫ results/raw/2026-12-03_s-block-v4-and-ganl-prebuild-answers-and-dpo-C-classing_design-to-code_answers.md ⟫ 19 ⟫ 19 ⟫ 6. **Q6 (K7) — canonical ids.** ⟫ the decode equals the text either way.
ans_21 ⟫ results/raw/2026-12-03_s-block-v4-and-ganl-prebuild-answers-and-dpo-C-classing_design-to-code_answers.md ⟫ 21 ⟫ 21 ⟫ K1–K18 otherwise stand as read ⟫ is corrected by item 5 alone.
ans_gq2 ⟫ results/raw/2026-12-03_s-block-v4-and-ganl-prebuild-answers-and-dpo-C-classing_design-to-code_answers.md ⟫ 33 ⟫ 33 ⟫ **2.2 GQ2 — (a).** ⟫ by the same rule (A.3).
ans_gq3 ⟫ results/raw/2026-12-03_s-block-v4-and-ganl-prebuild-answers-and-dpo-C-classing_design-to-code_answers.md ⟫ 35 ⟫ 35 ⟫ **2.3 GQ3 — (b), one form over the grid** ⟫ the label still prints (W4).
ans_iv ⟫ results/raw/2026-12-03_s-block-v4-and-ganl-prebuild-answers-and-dpo-C-classing_design-to-code_answers.md ⟫ 39 ⟫ 39 ⟫ **INC0's fourth configuration** ⟫ every cell named before any sentence.
raw5_q5a ⟫ results/raw/2026-12-05_s-ganl-commit-order-D1-r3-notes-and-pi1-read_design-to-code_answers.md ⟫ 19 ⟫ 19 ⟫ §8's order (step 5 before step 6) ⟫ the package as it then stands.
raw5_d1 ⟫ results/raw/2026-12-05_s-ganl-commit-order-D1-r3-notes-and-pi1-read_design-to-code_answers.md ⟫ 23 ⟫ 23 ⟫ The code holds a binomial fire's pause ⟫ and the lock may drop it.
raw5_n2 ⟫ results/raw/2026-12-05_s-ganl-commit-order-D1-r3-notes-and-pi1-read_design-to-code_answers.md ⟫ 27 ⟫ 27 ⟫ **N2 — (b), complete.** ⟫ is that boundary's index.
raw5_n4 ⟫ results/raw/2026-12-05_s-ganl-commit-order-D1-r3-notes-and-pi1-read_design-to-code_answers.md ⟫ 28 ⟫ 28 ⟫ **N4 — (a).** ⟫ (blk:197–205).
raw5_n5 ⟫ results/raw/2026-12-05_s-ganl-commit-order-D1-r3-notes-and-pi1-read_design-to-code_answers.md ⟫ 29 ⟫ 29 ⟫ **N5 — a CAP is final under its lock.** ⟫ under this lock.
raw5_n6 ⟫ results/raw/2026-12-05_s-ganl-commit-order-D1-r3-notes-and-pi1-read_design-to-code_answers.md ⟫ 30 ⟫ 30 ⟫ **N6 — (b).** ⟫ evaluations stand.
raw5_q4 ⟫ results/raw/2026-12-05_s-ganl-commit-order-D1-r3-notes-and-pi1-read_design-to-code_answers.md ⟫ 35 ⟫ 35 ⟫ **Q4:** `GROUP_ORDER` as ruled ⟫ the old order — accepted.
raw5_a1 ⟫ results/raw/2026-12-05_s-ganl-commit-order-D1-r3-notes-and-pi1-read_design-to-code_answers.md ⟫ 36 ⟫ 36 ⟫ **Amendment 1:** ⟫ (blk:250–251).
raw5_a2 ⟫ results/raw/2026-12-05_s-ganl-commit-order-D1-r3-notes-and-pi1-read_design-to-code_answers.md ⟫ 37 ⟫ 37 ⟫ **Amendment 2:** ⟫ says so in its own name.
c1_b ⟫ results/raw/2026-12-06_s-ganl-C-1-cap-identity-k8-r4-notes-and-window-4_design-to-code_answers.md ⟫ 18 ⟫ 18 ⟫ 1. **(b)** `cap_ms` is an identity key ⟫ and a mutant.
c1_c ⟫ results/raw/2026-12-06_s-ganl-C-1-cap-identity-k8-r4-notes-and-window-4_design-to-code_answers.md ⟫ 19 ⟫ 19 ⟫ 2. **(c)'s rule, for the command:** ⟫ needs both (blk:106–107).
c1_3 ⟫ results/raw/2026-12-06_s-ganl-C-1-cap-identity-k8-r4-notes-and-window-4_design-to-code_answers.md ⟫ 20 ⟫ 20 ⟫ 3. **Required at a stage of record from step 8, not now.** ⟫ with the weights sha256.
c1_n4 ⟫ results/raw/2026-12-06_s-ganl-C-1-cap-identity-k8-r4-notes-and-window-4_design-to-code_answers.md ⟫ 25 ⟫ 25 ⟫ **Note 4 — `s-identity-v2`,** ⟫ (`records.py:145–146`, `:305–306`).
c1_n5 ⟫ results/raw/2026-12-06_s-ganl-C-1-cap-identity-k8-r4-notes-and-window-4_design-to-code_answers.md ⟫ 26 ⟫ 26 ⟫ **Note 5 — a COMPLETE stage is closed.** ⟫ PAUSE resumes on a ruling.
c1_r4 ⟫ results/raw/2026-12-06_s-ganl-C-1-cap-identity-k8-r4-notes-and-window-4_design-to-code_answers.md ⟫ 30 ⟫ 30 ⟫ (iv) prints where the interval lies above 0 ⟫ the mean strictly on the other.
c1_kit8 ⟫ results/raw/2026-12-06_s-ganl-C-1-cap-identity-k8-r4-notes-and-window-4_design-to-code_answers.md ⟫ 34 ⟫ 34 ⟫ **kit8:** ⟫ — Accepted.
c1_b4 ⟫ results/raw/2026-12-06_s-ganl-C-1-cap-identity-k8-r4-notes-and-window-4_design-to-code_answers.md ⟫ 35 ⟫ 35 ⟫ **b4:** ⟫ — Accepted.
L_rand ⟫ LOCK-n.md ⟫ 685 ⟫ 686 ⟫ **The 24 random directions** (n:81 ⟫ at its dose.
L_val ⟫ LOCK-n.md ⟫ 697 ⟫ 698 ⟫ **The valence direction of record** ⟫ `of_record.directions.valence`).
L_C ⟫ LOCK-n.md ⟫ 900 ⟫ 902 ⟫ **C = 0.25 nats** ⟫ "stated in LOCK-n v0.1".
L_1047 ⟫ LOCK-n.md ⟫ 1047 ⟫ 1047 ⟫ n §2.1's "cadence every 160 reads" ⟫ at alpha 0.01.
L_1135 ⟫ LOCK-n.md ⟫ 1135 ⟫ 1137 ⟫ LOCK-n v0.1 comes at §8 step 10 ⟫ "Projections, the cap" (n:120).
L_pin26 ⟫ LOCK-n.md ⟫ 1234 ⟫ 1235 ⟫ PIN-n-26 (R:6987–6988 ⟫ the lock's form from v0.1 on."
ren_st ⟫ results/raw/2026-12-06_s-ids_render.md ⟫ 330 ⟫ 336 ⟫ SELFTEST: ALL PASS (245 of 245) ⟫ =
````

### draft/blocks.spec

````text
# id ⟫ path ⟫ from ⟫ to ⟫ prefix ("-" for none)
rd6_s3 ⟫ results/raw/2026-12-06_s-ganl-pass-read-R-A-B-recounted_design-to-code_answers.md ⟫ 42 ⟫ 47 ⟫ __>_
ref2_n3 ⟫ results/raw/2026-12-02_s-v0_2-refcheck-notes-and-gpool-read_design-to-code_answers.md ⟫ 16 ⟫ 20 ⟫ __>_
ans_w ⟫ results/raw/2026-12-03_s-block-v4-and-ganl-prebuild-answers-and-dpo-C-classing_design-to-code_answers.md ⟫ 25 ⟫ 31 ⟫ __>_
ans_24 ⟫ results/raw/2026-12-03_s-block-v4-and-ganl-prebuild-answers-and-dpo-C-classing_design-to-code_answers.md ⟫ 37 ⟫ 42 ⟫ __>_
pi2 ⟫ RESULTS.md ⟫ 2384 ⟫ 2389 ⟫ -
blk_n4 ⟫ results/raw/2026-12-04_s-ganl_code-to-design_commit-R-and-D1.md ⟫ 197 ⟫ 205 ⟫ -
v4_k ⟫ results/raw/2026-12-01_s-build_code-to-design_questions.md ⟫ 113 ⟫ 270 ⟫ -
ren_closure ⟫ results/raw/2026-12-06_s-ids_render.md ⟫ 353 ⟫ 364 ⟫ -
ren_manifest ⟫ results/raw/2026-12-06_s-ids_render.md ⟫ 538 ⟫ 549 ⟫ -
p5p6 ⟫ scripts/s_pool.py ⟫ 43 ⟫ 49 ⟫ -
relabel ⟫ scripts/s_pool.py ⟫ 333 ⟫ 339 ⟫ -
visit ⟫ valence_core/s/session.py ⟫ 125 ⟫ 138 ⟫ -
fid_plans ⟫ valence_core/s/plans.py ⟫ 70 ⟫ 78 ⟫ -
fid_schema ⟫ valence_core/s/schema.py ⟫ 600 ⟫ 604 ⟫ -
forms ⟫ valence_core/s/schema.py ⟫ 39 ⟫ 45 ⟫ -
pins ⟫ valence_core/s/schema.py ⟫ 47 ⟫ 50 ⟫ -
inherited ⟫ valence_core/s/schema.py ⟫ 52 ⟫ 59 ⟫ -
site ⟫ valence_core/s/schema.py ⟫ 67 ⟫ 80 ⟫ -
arms ⟫ valence_core/s/schema.py ⟫ 82 ⟫ 99 ⟫ -
pick ⟫ valence_core/s/schema.py ⟫ 250 ⟫ 256 ⟫ -
rps ⟫ valence_core/s/schema.py ⟫ 574 ⟫ 587 ⟫ -
ident ⟫ valence_core/s/schema.py ⟫ 590 ⟫ 597 ⟫ -
fidrule ⟫ valence_core/s/schema.py ⟫ 633 ⟫ 636 ⟫ -
pinned ⟫ valence_core/s/schema.py ⟫ 649 ⟫ 662 ⟫ -
rforms ⟫ valence_core/s/runner.py ⟫ 75 ⟫ 78 ⟫ -
evaluate ⟫ valence_core/s/runner.py ⟫ 158 ⟫ 167 ⟫ -
inj ⟫ valence_core/s/runner.py ⟫ 205 ⟫ 217 ⟫ -
capread ⟫ valence_core/s/runner.py ⟫ 230 ⟫ 237 ⟫ -
streams ⟫ scripts/s_analyze.py ⟫ 108 ⟫ 117 ⟫ -
armstatus ⟫ scripts/s_analyze.py ⟫ 304 ⟫ 309 ⟫ -
inc0 ⟫ scripts/s_analyze.py ⟫ 507 ⟫ 510 ⟫ -
lockchk ⟫ scripts/s_analyze.py ⟫ 2063 ⟫ 2076 ⟫ -
lockref ⟫ scripts/s_analyze.py ⟫ 2702 ⟫ 2707 ⟫ -
nprim_backend ⟫ valence_core/n/primitive.py ⟫ 109 ⟫ 120 ⟫ -
nschema_alpha ⟫ valence_core/n/schema.py ⟫ 547 ⟫ 556 ⟫ -
````

### derive/package.sh

````text
#!/bin/bash
# The package's sha256 by m's PIN (valence_core/m/resume.py:328-350), in shell: over valence_core/s/*.py sorted by
# the path relative to the repository (C order), each file "{rel}\n{len}\n" then its bytes. Reads the working tree
# only after the bare porcelain status shows no tracked change. No interpreter.
set -euo pipefail
R=<repo>
cd "$R"
[ "$(git status --porcelain | /usr/bin/grep -c -v '^??' || true)" = "0" ] || { echo "FAIL: tracked changes"; exit 1; }
{
  for f in $(cd "$R" && printf '%s\n' valence_core/s/*.py | LC_ALL=C sort); do
    printf '%s\n%s\n' "$f" "$(wc -c < "$f" | tr -d ' ')"
    cat "$f"
  done
} | shasum -a 256 | cut -c1-64
````

### derive/run_order.sh

````text
#!/bin/bash
# run_order_sha256's shell derivation (schema.py:150-163): json.dumps of the unit ids in launch order, default
# separators (", "), each id in double quotes; sha256 of its UTF-8 bytes. No interpreter. Writes ./run_order.json.
set -euo pipefail
cd "$(dirname "$0")"
{
  printf '['
  first=1
  emit() { if [ "$first" = 1 ]; then first=0; else printf ', '; fi; printf '"%s"' "$1"; }
  for g in C Cs D Ds; do for s in $(seq 0 159); do emit "$g|none|$s"; done; done
  for g in A+B P_A+P_B; do for s in $(seq 0 159); do emit "$g|valence|$s"; done; done
  for i in $(seq 0 23); do d=$(printf 'rand_%02d' "$i"); for s in $(seq 0 39); do emit "R_A+R_B|$d|$s"; done; done
  printf ']'
} > run_order.json
printf 'units %s\n' "$(( $(tr -cd ',' < run_order.json | wc -c) + 1 ))"
printf 'run_order_sha256 %s\n' "$(shasum -a 256 < run_order.json | cut -c1-64)"
````
