s steps 8 and 9 -- W5, the write-up's commit, requested: the two entries at the Log's head (E2, sitting 1 on n's
box; E1, W3) and 66 raws, all under results/raw/, one commit by path, not pushed; on
979b258542dc0143fc94824c71e39b0dd1172664 (form A only).

S = /private/tmp/claude-[uid]/[the project's folder]/[n-build's session id]/scratchpad/s/sbuild, as my earlier
requests name it (this request names no identifier); W = S/step8/w5; E = S/step8/e. R = the repository. HEAD =
origin/main = 979b258; nothing staged or modified; 34 untracked paths (by tool, at this request). Since
W4 ended, Code has run no interpreter but shasum (a Perl script, allowed by name), and the values-check's two
subagents none outside their briefs; nothing on a model, the pod or the volume; nothing placed, staged, committed or
pushed. The kit's four scripts ran on stand-in repositories in W/standin, and the fill as a preview on R, read-only,
twice, the last from a copy in W/preview/k (the first's copy now in W/old/preview_v1/k), writing only there.

THE COMMIT (67 paths, 1 M and 66 A: W/commit/paths.txt and expected_status.txt)
- results/raw/, the 66 (W/commit/files.sha256, 5de434b4…787d): W3's 12 (the set's seven byte for byte, as W3
  sealed them; W3's windows raw; W3's request and report as sent; the two launch reviews); the sitting's 53 (the
  pod session's four records; the restart's 26: 19 s8-out files, five box-r1 files and the two end-wait consoles;
  the copy-back's 22, the held two left out; W4's windows raw); and the values-check, both reports whole with my
  dispositions (2026-12-19_s-s8-sitting1_valuescheck.md, 039ffae3…ef6a, 1,334 lines). None under data/; the seven
  BLIND records and the 31 VOLUME arrays are in no raw; gtime.log and gtime.err are out of this commit, unread.
- RESULTS.md: HEAD's lines 1-23, E2, E1, HEAD's line 24 on; no line of HEAD's removed.
- The message: W/commit/msg.txt (e0a7b564…f667; 9 lines, ASCII, no slash, the attribution last).

THE ENTRIES (W/commit/E2_vc.md, f1522093…161e, 336 lines; W/commit/E1_vc.md, 27a4c97a…5c81, 236 lines; each with
the values-check applied). The fill makes one value, the window's PI date, on each entry's line 1. Each names
979b258 as this commit's parent. Preview on 979b258, PI date 2026-12-19: E2_final.md 336 lines, E1_final.md
236 lines, RESULTS_new.md 932479e6…1ea4 (50,401 lines). Neither entry holds a line in the bold form of
G-TIME-s's cap (the fill refuses one), and neither holds LOCK-s v0.1's sha256: the driver's self-test reads
RESULTS.md for both.

THE VALUES-CHECK (blind, read-only; one raw, whole: Code's head, then for each checker its brief, its prompt as
sent and its report, then Code's dispositions). Two checkers at once, each on its own brief: A on E1 and W3's
raws (E/vc/brief_A.md, 4e0890b6…b282, 219 lines), B on E2, the sitting's raws, W4's windows raw and the message
(E/vc/brief_B.md, 8d2fc22a…4820, 254 lines). Both read the drafts and tools as frozen in E/vc/frozen_v1/
(frozen_v1.sha256, a11862f7…4a61, 12 files), the windows raws' sources (src_v1.sha256, e22cd7d2…bdf6, 19 files)
and the 65 staged raws in E/stage/ (stage.sha256, d29e8552…898e). A: 89 items (76 CONFIRMED, 6 IMPRECISE, 3
FAIL, 4 NOT CHECKABLE) and 10 observations. B: 54 items (41 CONFIRMED, 10 IMPRECISE, 1 FAIL, 2 NOT CHECKABLE)
and 7 observations. Each returned its report as text between two marker lines; Code wrote each out of its
hand-back by jq, two ways equal byte for byte (extract_vc.sh): A's 384 lines (975e0e04…378a), B's 313
(b8a4b33d…1a4a). Neither wrote a file: their own transcripts hold Bash calls alone (A 142, B 172), then the
hand-back (vc_writes.sh). Every FAIL and IMPRECISE item is applied, each re-checked by Code at its source first,
B's 36, 44 and 45 in other words; of the NOT CHECKABLE items, Code checked A's 20, 49 and 83 and B's 28 at their
sources; A's observations 1, 2, 4–6 and 8–10 and B's 1, 3 and 6 are applied, the others answered; each in the
raw's dispositions.
A's 71 (FAIL) and 72 and B's 45 (FAIL) and 44 are in the two windows raws' heads (W3's: two transcript reads
described as other reads, and step 8's Read-tool call of its output left out; W4's: a Read of the memory log counted
as the report's, and the BUILD's four pins not each at its place). Both raws are rebuilt from corrected heads, W3's
d1b0282c…0c7d (3,318 lines), W4's 3efbcbb5…4126 (3,541 lines), each equal to its v1 by diff outside its head but for
one label in W3's §4 (A's observation 5); E/stage2/ is E/stage/ with those two replaced (stage2.sha256,
e2df4d38…849d), and the kit is built from it.
For you, A's observation 3: your close check of W3 (its message, whole in W3's windows raw, §4) reads "stderr 0
bytes in each of the five that keep one"; six of W3's steps keep an err file (selftest, hashes, names, standin and
both mutants), each 0 bytes (Code's check of w3/win/raw/ by name and wc -c). E1 does not repeat the figure. For the
seat, B's observation 2: gtime's summary gives ensure_ms 441 and ensure_projected_ms 3,088, where 441 scaled by its
campaign_arrays_nominal_bytes over its arrays.nominal_bytes is 3,086.99; presumably the unrounded measurement; E2
quotes the summary as the box wrote it.
Read by no blind check: the changes after the freeze, which the raw's dispositions list (the two rebuilt raws,
stage2, the re-wraps, E2's link to the raw); the raw's head and dispositions themselves; and W/commit's four scripts
and the kit's builders, which the dry runs exercise.

THE CALLS, each its own call, in order, each beginning with these two lines (R and W from the environment):
    R="$HOME/Documents/code/jspace-lab"; W="/private/tmp/claude-$(id -u)/$(printf '%s' "$R" | tr '/' '-')"
    W="$W/$CLAUDE_CODE_SESSION_ID/scratchpad/s/sbuild/step8/w5"
Any FAIL or nonzero exit ends the window, with nothing retried. No interpreter but shasum; nothing on a model,
the pod or the volume; no guard word and no interpreter's name in any call's text or in the scripts.
  1. bash "$W/commit/fill_w5.sh" <the grant's PI date, 2026-12-DD> <the base you grant on, its full hash>
     HEAD must be that base and 979b258; origin/main 979b258; paths.txt the 67 (RESULTS.md once, 66 names directly
     in results/raw/, none twice), each raw's name free at HEAD (git ls-tree --name-only); the kit's raws at
     files.sha256 (66 OK) and exactly the 66; the five raws Code built (built.txt: the two windows raws, the two
     launch reviews, the values-check) with no line over 118 outside their fences but a link alone, their fences
     closed, no tab. Each entry: @DATE@ once, on line 1, an entry's head; filled, no placeholder left, no line over
     118 but a link alone, no tab, no trailing space, a blank last line, no cap line. RESULTS_new.md from
     git show 979b258:RESULTS.md (line 22 the Log's heading, 23 blank, 24 an entry's head): lines 1-23, E2, E1,
     24 on; the count is the sum; diff deletes no line; each entry whole at its place (cmp). It writes only in
     W/commit. Expect "base <H>; origin/main <O>; date <D>", "E2_final.md <n> lines, E1_final.md <m> lines;
     RESULTS_new.md <k> lines", "FILL PASS".
  2. bash "$W/commit/place_w5.sh"
     HEAD is the fill's base; nothing staged or modified (a bare porcelain status, its untracked lines kept); the
     kit's raws verify; R's RESULTS.md is the one the fill built on (cmp); the 66 names free in the tree. Then it
     copies RESULTS_new.md (cmp) and the 66 raws (cp -n, each cmp-checked). After: RESULTS.md the one modified
     file, the untracked set the one before and the 66, nothing staged. Expect "placed: RESULTS.md and the 66
     raws; untracked before <u>", "PLACE PASS". It writes the 67 paths in R and its status files in W/commit. A
     failure after its first copy leaves what it placed: I report it and touch nothing without your word.
  3. bash "$W/commit/gate_w5.sh"
     HEAD is the fill's base; nothing staged before; git add --pathspec-from-file (the 67); the staged
     name-status is expected_status.txt (cmp); each staged blob is its source's (git rev-parse :<path> against
     git hash-object); the untracked set as before the placement (cmp); over git diff --cached, counts only, each
     0: the home folder's path, the user's name, its bracketed pieces, the uid's temporary folder, this session's
     id and its first part, a UUID, a session's local id and a call id. gitleaks over the staged changes (gitleaks
     git --pre-commit --staged --redact, its report as JSON in W/commit): exactly six findings, each accepted
     (FOR YOU, 1), nothing else. The message ASCII, no slash, no placeholder, line 2 blank, the attribution last.
     Expect the nine counts at 0, "gitleaks over the staged changes: exit 1, 6 findings, each a tokenizer file's
     sha256 (n's MANIFEST's), accepted", "staged: 67 paths, as expected_status.txt", "GATE PASS".
  4. git -C "$R" commit --cleanup=verbatim -F "$W/commit/msg.txt" (its exit read alone).
  5. bash "$W/commit/verify_w5.sh"
     The commit's one parent is the base; its name-status is expected_status.txt (cmp); each committed blob is its
     source's (git rev-parse <C>:<path> against git hash-object); the subject is the message's first line, and
     git log -1 --format=%B is the file and one newline (cmp, its copy written in W/commit); nothing staged or
     modified, the untracked set as before; origin/main as the fill recorded it, and not the commit. Expect
     "commit <C>", "VERIFY PASS".
Forms outside item 1's literal in the calls: git show 979b258:RESULTS.md into W/commit (call 1); cp into R, and
cmp of R's files against their sources (call 2); git add --pathspec-from-file, git rev-parse :<path> (the index
form), git hash-object of the sources, git diff --cached piped to counts, gitleaks over the staged changes, and
git show 979b258:data/n/ids/MANIFEST.json into W/commit with jq of its three tokenizer sha256s (call 3); git
commit (call 4); git log -1 --format=%B, and git hash-object (call 5). All else is item 1's (ids, subjects, names,
name-status, digests, rev:path pairs compared in the shell, a bare porcelain status kept as names), none on a
ckpt or reports path; no tree-wide content search (gitleaks reads the staged diff alone), so item 3's exclusion
has nothing to apply to in the calls; no network.

THE ORDER. Your notes commit comes after W5 (the plan's section 4). If any commit lands on 979b258 before the
grant, the fill refuses (HEAD is not 979b258), and I remake the entries' parent text, the kit and this request.
origin/main must stay 979b258 through the window: the fill refuses otherwise, and verify holds it. A word from the
seat or the PI that changes an entry, before the grant: the kit is remade and this request made anew; after the
commit: a correction comes as its own entry.

THE DRY RUNS (W/tools/standin_w5.sh, no interpreter). Stand-in repositories are in W/standin/: template2 has one
commit in 979b258's place, holding RESULTS.md, .gitignore and .gitattributes as 979b258 holds them and one raw,
origin/main at it, and one untracked file. Each scenario's kit is a copy of W/commit's scripts and inputs marked
STANDIN, its repository named by W5_STANDIN_REPO, which the scripts require for a stand-in kit. Run r6 used the kit
as listed below (W/standin/r6/, its logs W/tmp/r6_<scenario>.log). A ran the five calls, every exit 0, "VERIFY PASS"
(E2_final.md 336 lines, E1_final.md 236, RESULTS_new.md 50401; the nine counts 0; gitleaks's six findings accepted;
"staged: 67 paths, as expected_status.txt"). Sixteen refusals, each exit 1 at its call with its line after "FAIL: ",
nothing run after it:
- n1 the grant names another base (fill: "HEAD is not the base the grant names");
- n2 a child of the base (fill: "HEAD is not the entries' parent (979b258)");
- n3 origin/main on a side commit (fill: "origin/main is not the base");
- n4 the first raw's name taken in the tree after the fill (place:
  "results/raw/2026-12-13_s-s8-set-v1_chain_cmd_v1.txt exists");
- n5 RESULTS.md changed after the fill (place: "a staged or modified path");
- n6 a path staged before the gate (gate: "something is staged before the gate");
- n7 the home folder's path in a raw, its files.sha256 remade (gate: "an identifier class in the staged diff");
- n8 a slash in the message (gate: "a slash in the message");
- n9 a malformed PI date (fill: "give the window's PI date as 2026-12-DD");
- n10 the stand-in's repository variable without its base variable (fill: "a partial stand-in");
- n11 a stand-in kit without its repository (place: "a stand-in kit without a stand-in repository");
- n12 origin/main moved to the commit (verify: "origin/main moved");
- n13 the cap's bold form in E2 (fill: "E2: the entry holds the cap's bold form");
- n14 a placeholder in E1 (fill: "E1: a placeholder is left");
- n15 a token-shaped value in a raw, its files.sha256 remade (gate: "gitleaks's findings are not exactly the six
  tokenizer digests (exit 1; the report, redacted, in the kit)");
- n16 a line over 118 in a Code-built raw, its files.sha256 remade (fill:
  "results/raw/2026-12-13_s-step8-w3_launch-review-v1.md: lines over 118 outside the fences, or a fence left open
  (1 0)").
r6's logs equal r5's line for line but for A's stand-in commit (r5 ran on the kit before the dispositions' last
correction, now in W/old/commit_v1/); r1 to r4, on W/pre1/ (a kit built with stub inputs before the values-check),
are left as they were. The preview on R: the fill, run from a copy of it and its inputs in W/preview/k (no STANDIN
mark, no stand-in variable set), on 979b258 with PI date 2026-12-19, printed "base
979b258542dc0143fc94824c71e39b0dd1172664; origin/main 979b258542dc0143fc94824c71e39b0dd1172664; date 2026-12-19",
"E2_final.md 336 lines, E1_final.md 236 lines; RESULTS_new.md 50401 lines", "FILL PASS"; its three outputs equal by
cmp to Code's own build of them (the date by sed; HEAD's lines 1-23, E2, E1 and line 24 on, by sed and cat); R after
it: nothing staged or modified, the 34 untracked paths as before (a bare porcelain status before and after, equal).
The first preview, on r5's kit, is in W/old/preview_v1/.

FOR YOU, at the grant:
1. gitleaks. Over the staged changes it gives six findings, all of one class: the rule generic-api-key on line 1
   of the two G-VER records (2026-12-17_s-s8-chain-v1_gver-gver.json and its trial's,
   2026-12-17_s-s8-chain-v1_site-gver-trial-gver.json), each the sha256 of a tokenizer file under that file's
   name as its key (special_tokens_map.json, tokenizer.json, tokenizer_config.json): the generic rule matches the
   word in the key names. Each value equals n's tokenizer sha256 for that file in data/n/ids/MANIFEST.json at
   979b258. It is the class 5a's screen read in data/s/ids/MANIFEST.json, three findings with the same three
   digests, each found in n's manifest ("Digests, not keys"), and your pre-push check for 5a accepted exactly
   those three. The gate accepts exactly these six (rule, file, line and key, and each value against n's
   manifest) and refuses anything else. If you want the gate otherwise, say so before the grant and I remake it.
2. Precisions on what the commit holds, each stated in the entries: W4's two requests and its report are inside
   W4's windows raw (its §2 to §4), not raws of their own; W3's request and report go in as sent; the two windows
   raws are masked by their masks files (the counts in each raw's §7), and the two launch reviews mask their
   briefs' two path lines (<repo>, <scratch>); the set's manifest holds a guard word in two lines' paths and its
   hashes file in one, and 12 of the sitting's 52 raws hold the model's name, each byte for byte as sealed; the
   values-check ran as two blind checkers at once, A (E1 and W3's raws) and B (E2, the sitting's raws, W4's
   windows raw and the message), their reports in the one raw the plan names.

FOR THE SEAT: E2's "For the seat" items ride in the entry (the .gitignore finding with my proposal, under your
answer 6.4; the departure from n's form, 6.3; W4's five; flag 8 on gtime.log and gtime.err, held unread); nothing
in this commit applies them.

THE KIT, full sha256s (W/kit_w5.sha256, 694b2dd3…c291; 53 files, paths under W, E's under ../e; shasum -a 256 -c
from W: 53 OK):
09cb3cc817a5bb73b3893bc7b971a22e677dfae952b5c11e345553c0000c199d  commit/fill_w5.sh
eb11779483724d8e293b61347820adfefd33dcd2d99ed869ddbade933f2457bb  commit/place_w5.sh
da6e39706830b1ca2a1ba09b128054a62aa6b1d6115c234d80149feca909d6c0  commit/gate_w5.sh
4b1cfc81ef52c88d88f5c3e729731a7e16fd72f08469d5a7d4abe775c625cdb4  commit/verify_w5.sh
f15220931e336ec257e87c4325c4b3173347fde0a2ef2f5c9c05ce942d4d161e  commit/E2_vc.md
27a4c97a69741231bf335892af5f84458dc8da6f6376d75e7f63950590a05c81  commit/E1_vc.md
e0a7b564f168298317358eda5d4f507445c363263f6f2c0219a0fda3ca89f667  commit/msg.txt
921ab4b2971dc821a780781e4178e9021a9da3814df71fec0253aea1052bd893  commit/paths.txt
d24f7dbbf1ceb66248b85946d2c75dd7fedaebdf7711262534580b9dbfbb7889  commit/expected_status.txt
5de434b462774dcb9186dd0c1147ebeec42b39417b578edae327108f3e8c787d  commit/files.sha256
3bb6dd5cfd632d3f79e59a6cb8e20aeabe0dba4ed78a7190ea1f02264cab51cb  commit/built.txt
5429cafa2459223479fbf542284c89048d8ef226ec0b4288cab0e60d440242ee  tools/build_kit_w5.sh
2df425f4bfbe35eeb74766eb87029e77ad029a15d95b1e9cc6d9453bb8ebc915  tools/standin_w5.sh
9ff11559580afd95fc7e2012a05d4503b9d95817bca6e501bf4b8389e3e6dfcb  tools/kit_list_w5.sh
abdd0b4a6a581cd3bcaccfba50d8ee875f83b9b73a826928d4398b2c78c7d45c  ../e/E2_draft.md
9c587f950b81adaa6916adcdf283d10500c85fc0b40874e93a2591bef0c8b71a  ../e/E1_v1.md
5a5353634e8fd6a989af72043da977d4a72b92eb8b915b6955899fca733cd333  ../e/msg_v1.txt
f15220931e336ec257e87c4325c4b3173347fde0a2ef2f5c9c05ce942d4d161e  ../e/E2_vc.md
27a4c97a69741231bf335892af5f84458dc8da6f6376d75e7f63950590a05c81  ../e/E1_vc.md
e0a7b564f168298317358eda5d4f507445c363263f6f2c0219a0fda3ca89f667  ../e/msg_vc.txt
d29e8552b546ce83cb8546cfd178e3995ada5f04e9a2f61d541923e25901898e  ../e/stage.sha256
e2df4d38a83655f899029e05e38e3afb32eb868d5b9dc9c33cdcfb286b9a849d  ../e/stage2.sha256
d0ecc515c95bc430004ac498a84f7a65282a2e580c56162e7bd0b4b52879fe57  ../e/tools/assemble_w5.sh
496649ea9d387ded06e442ea51dab1f889319d2cbbc3b5d7a0040cb35204c43b  ../e/tools/calls.jq
c128ae6eebb0290582f0223921a0e27f78d793f08b7f4753e1c61c54b670ed8e  ../e/tools/freeze_vc.sh
6a80c1c7a4148de30b533cf84725de6d5c556238e57ece61938389fa8e001dbc  ../e/tools/gen_reviews.sh
2176dea943575d13746007292247ad513746cf998dc737cbb4bd86de2214c2ad  ../e/tools/gen_w3win.sh
40d5e7fbf23ea6282bfc466c86085897979b4fa31e0d1aee56b7321696490364  ../e/tools/gen_w4win.sh
2602f6e71e2a13eb6ad8313b128fd544af036d60c5809e1e235c053d83d4c050  ../e/tools/head_w3.md
6eaf8547107497a5fa0561f778ccceb23c53b9f5905df22907f7fe7772ade934  ../e/tools/head_w4.md
6dc6b92f84ea4719585e75b73d32c00d1c84bfe591980e0935cf79309badab16  ../e/tools/idx_e.sh
96d161ece2d9ceb0eb7b4e77b6aa7f31fd40c2b2e7f341c6f3e9d7a94f94ed09  ../e/tools/lib_win.sh
65ebd995d7f93889ad9275ecf715bb0584137fbb0ef4350f092b94a64a45016f  ../e/tools/stage.sh
731ff6e98de427357add4968ccf5a1e48a5d93f2ca51a464dd1faf9e33fbddce  ../e/tools/build_w3win.sh
674ab9d53294f007ff9714f3726188ebe5cf1fdf480586d095978d69ce70bb97  ../e/tools/rewrap.sh
b6b25688b48682ee61606b2c458e4f5b1bfd25bec67c4a35846f48d6afd23ca0  ../e/tools/gen_w3win_v2.sh
5e2d4b422a7ff914ecc32ed86d719790bd55e0e747a64ee2e56c48ffe0a30a05  ../e/tools/gen_w4win_v2.sh
290efdba611714c692a848fbc7ab831a5bfc36f33734f0fc6fe4b275aa8d3e7d  ../e/tools/head_w3_v2.md
3640bd6cf7fbf107c3c188b13be6c19ddf0e2ec07b41f40b8a7e53e241b55a08  ../e/tools/head_w4_v2.md
4e0890b69f0243e03565b23af9aa6c4b75993254f981f5dd5d3021b23d6db282  ../e/vc/brief_A.md
8d2fc22a492cc521b6ae7cf789594f4c200bcc69a0e33f61195836e0c7004820  ../e/vc/brief_B.md
436b3538833129acac3d24df6dadc931d27ae6fead7838378d64365d33fb0714  ../e/vc/prompt_A.txt
2814714da9e38972ebb6bafdade2126c44a860e3e7b088d520d7ce4650fa41ef  ../e/vc/prompt_B.txt
a11862f775095895f27357c7f4b8baf8bb1d4aa32c79d1a92e9182441ff24a61  ../e/vc/frozen_v1.sha256
e22cd7d2160b15dae818aeb321df7a74746fc8164d561ca7b4face45fa4bbdf6  ../e/vc/src_v1.sha256
4d138342bd18df4057bce7fba35a13679ca3867bb8b383ee14c00302290a72ff  ../e/vc/x/head.md
975e0e04122e03f3ef3258bb5bf4d8ce839497a81fef67f8800df8f4417f378a  ../e/vc/x/report_A.md
b8a4b33d580cfabc4a075215a0b720d7be6365be0a515dcd90cfea09f84c1a4a  ../e/vc/x/report_B.md
5d21ce4d9905011717b53632c151239ee45b23cfe7e1a717df3566b26d057b36  ../e/vc/x/dispositions.md
a5c27bebb17cf1f80612de4276e8906724aa5c063bc9ad2d4c918ec02171546c  ../e/vc/x/build_vcraw_w5.sh
fed3c42620e08b05b16109a45f6897cebde531298f371910be35277e150bd33b  ../e/vc/x/extract_vc.sh
6acfe22dee7b09105acf6114afe86f2de7daeb5d07cda053939b43647ce6081f  ../e/vc/x/vc_writes.sh
039ffae38a57346dc1f458a044105fce84c5ce8ef011350d5d02f7452e0def6a  ../e/vc/x/2026-12-19_s-s8-sitting1_valuescheck.md

DEPARTURES, declared: Code's, records 203513 to 207803 of its transcript, the span E2 gives to this request (the
values-check and its freeze, through the kit's hash list); by acct_w3.sh and by-result scans, masked, counts and
record numbers only. 383 calls: Bash 285, Edit 58, Write 21, Read 14, Agent 2 (A and B, 204209 and 204210),
update_plan 2, wrap_up 1. Every write is in scratch; nothing in the memory folder but one Read (its note on refused
subagent report files, 203725); one Read of a committed raw in R, the kit's values-check raw, for its form (203735).
No command named an interpreter or a guard word; no bare cd, no rm.
- Outside item 1's literal, on R: the two templates for the dry runs, git show of 979b258's RESULTS.md (204446),
  then of its RESULTS.md, .gitignore and .gitattributes (template2, 204982), into W/standin; in each dry-run
  scenario that reached the gate's gitleaks step, the gate's git show 979b258:data/n/ids/MANIFEST.json into the
  stand-in kit, read by jq for the three tokenizer sha256s (the form call 3 names); git log -1 --format=%B of
  8c68829 and 1a60528, masked, printing each line's number, length and text (203777); git show
  <rev>:scripts/s_sessions.py piped to shasum for 1a60528 and 8c68829, twice, zsh taking the first call's "$c:s" as
  a modifier, so that it hashed empty input (205611, 205618; B's item 16); a porcelain status with a pathspec
  (206379), and one of RESULTS.md piped to a count, with git hash-object of R's RESULTS.md and of template2's copy
  against git rev-parse 979b258:RESULTS.md (207142); and the two previews' fill (207379, on r5's kit; 207575, on the
  kit as listed), each git show 979b258:RESULTS.md into the preview's folder with git log of ids and git ls-tree
  --name-only, and a bare porcelain status before and after, piped to counts.
- On the stand-ins only: gitleaks over their staged changes in the dry runs and once by hand (204471), and git
  check-ignore over the 66 names in template2, which holds 979b258's .gitignore (204982).
- Results naming the user's name: 114, each inside a path but one. The file tools' receipts for files in scratch
  (Edit 58, Write 21; the scratch path, this session's id in it); the Agent tool's receipts for A's and B's
  launches, each naming its agent id and its output file's path (204211, 204212); the app's line on the shell's
  folder reset (20); and 13 other Bash results: the app's notice of files changed that Code had read (203564,
  203803, 204170); a script's FAIL line naming E2's draft's full path (203855); two ls of two folders each (204667,
  204905); a diff's error naming a file's full path (206235); the app's lines on the two dry runs' background output
  files (207128, 207532); the app's notice that a find's output, about 1 MB, was saved to a file in the session's
  folder, which Code did not open (207596): the find (207595) listed the err files under w3/runs, the work folders
  of W3's own dry runs, with their byte sizes, where Code meant W3's window steps (w3/win/raw/, listed next); a
  listing of the span's file-tool paths that masked the scratch path and the home folder but not two task output
  files' paths (the uid, the user's name, this session's id) nor the memory note's (the user's name, in the project
  folder's name) (207637); and the one outside a path, a print of an earlier window's brief (ckit/briefs/vc2.txt),
  for its form, whose count patterns hold the user's name and its two pieces, the uid's folder, this session's id's
  first part, the call-id prefix and the interpreter's name (203712).
- Other results naming identifiers: the interpreter's name in two more prints of earlier briefs
  (ckit/briefs/vc1.txt, 203697; W3's launch review brief, w3/review/brief_v1.md, 204021, whose two path lines also
  hold the user's name and this session's id); this session's id in a Read of the memory folder's note (203726); the
  local-id prefix (8: 203514, 203520, 203763, 203879, 204297, 204674, 205953, 207245) and the call-id prefix (5:
  203712, 203763, 204297, 204674, 205953) as text, in prints of scripts' patterns, of E2's draft (which held it
  then) and of the account's class label, no id.
- Two Edits of E2's draft, before the freeze, the first adding a quoted script fragment with the literal local-id
  prefix (203533) and the second taking it out (203927); the entries and the 66 raws hold neither prefix.
- The slip: gen_w4win_v2.sh, a copy of gen_w4win.sh, ran before its output folder was changed (206221) and rewrote
  W4's frozen e/out_w4/ (its five files) from the v1 head. src_v1.sha256 verifies 19 OK after it (out_w4/windows.txt
  and mask.sed among its files) and out_w4/windows.txt equals the staged copy by cmp, so the rewrite was
  byte-identical where a record exists; its three intermediates (piece.txt, windows.body.txt, windows.pre.txt) are
  in no manifest. The generator was then edited and run into e/out_w4v2/ (206282).
- Two head -c 0 in one call, which macOS's head refused ("illegal byte count -- 0"), printing nothing of their input
  (206714).
- Patterns, not commands: git and rm in grep and jq patterns (204958, 205952, 206812, 206817, 206960, 206967,
  207416, 207435).
- Scratch beyond the kit, in no manifest: e/tmpw/ (the generators' and the builder's outputs, rewrap's test copies,
  the preview's rebuild, the builder's backup); W/old/ (the kit and preview before the dispositions' last
  correction); W/pre1/ (the stub kit of r1 to r4).
- The transcript read in 41 calls: 36 by jq or sed, 5 by scripts (extract_vc.sh 3, acct_w3.sh 1, and vc_writes.sh 1,
  on the two checkers' own transcripts).
After 207803: the account (acct_w3.sh, 203513 to 207803) and its checks, this request's paragraphs and fill (Write
in W/req, Bash), its checks and its sending.

AFTER: I report each call's printed lines and exit, the commit's hash and parent and verify's checks. Then your
verify and screen, and your notes commit (the pod session's note, its five departure files and eleven calls, with
your own departures); the push, the PI's word ("[yours]"); the seat's reads of both entries and their raws and its
word on flag 8. Then the campaign sitting's plan, which states the PI's auto-stop word as the PI gave it, and
LOCK-s v1.0's draft.
