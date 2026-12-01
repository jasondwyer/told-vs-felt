**Values-check of draft (A) and draft (B): 90 items: 79 CONFIRMED, 6 IMPRECISE, 0 FAIL, 5 NOT CHECKABLE; 11 observations.**

# PROPOSAL-s v0.2 commit: blind values-check of draft (A), the referent check, and draft (B), the entry "PROPOSAL-s v0.2 — COMMITTED"

*Blind check, PI date 2026-11-30: model-free and read-only. Draft (A) is Code's referent check of PROPOSAL-s v0.2, to be committed as `results/raw/2026-11-30_s-v0_2_referent-check.md`. Draft (B) is the RESULTS.md entry draft. Its placeholders `<NOTES>`, `<ROUTING30>`, `<R30SHA>` and `<RCSHA>` are skipped. "A:N" and "B:N" mean line N of the draft. Other anchors follow the drafts: `v2:N` is a line of PROPOSAL-s v0.2 and `v1:N` a line of v0.1. `rc:N` is a line of `results/raw/2026-11-29_s-v0_1-refcheck_code-to-design_STOP.md`. `pre:N` is a line of `results/raw/2026-11-28_s-v0_0-preread_code-to-design_STOP.md`. `R:N` is a line of RESULTS.md at `705fa7f`. "The relay" is the coordinating session's relay of the 2026-11-30 routing, whose lines 6–26 are the PI's message. Calendar dates only.*

*HEAD moved during the check. At the start HEAD was `e9ca222`, equal to origin/main. Another session then committed `a3d9f73` on it: RESULTS.md and five raws, the three untracked raws under `results/raw/` among them. At the end HEAD is `a3d9f73` and origin/main is still `e9ca222`. The delta-read claims were checked at `e9ca222` by git log, git show and git ls-tree at that commit. The untracked-tree counts changed with `a3d9f73`, so under the brief's rule 6 they are marked NOT CHECKABLE (items 12 and 85), each with what this check saw before and after that commit.*

## Items

**Draft (A)**

1. A:3–4. The check runs on the PI's routing of 2026-11-30, section S item 3 ("[go]"), relayed by the coordinating session. **CONFIRMED.** Relay line 13 ends "[go].".
2. A:4–5. v0.2 is `4a9ab6a7…305a`, 165 lines, 47,471 bytes, untracked at root. **CONFIRMED** by `shasum` with `cut`, `wc` (165 lines, 47471 bytes) and the porcelain's `??`.
3. A:5–6. The seat's answer is `ac870a85…c87b`, 94 lines, 17,739 bytes, untracked. **CONFIRMED**, checked as in item 2. It was untracked at routing and at the start of this check; `a3d9f73` committed it during the check.
4. A:7. Each file was re-hashed equal to the routing's sha256 and bytes. **CONFIRMED.** `grep -F` finds both full sha256s in relay lines 7–8, with the same lines and bytes.
5. A:8–9. rc is `88cd2bc1…88eb` and pre is `f221481a…0cdd`. **CONFIRMED** by `shasum` with `cut`.
6. A:7–11. The anchors are "as v0.2 has them", with `R:N` at `705fa7f`. **CONFIRMED** against v2:13.
7. A:11–13. Three process claims: the check was model-free with no Python; it was reported by message on the day; it is committed with v0.2 at step 3. **NOT CHECKABLE**, since these are process. B:80 lists the raw in the commit, which is consistent.
8. A:17–18. The claim: "Every §9 referent is equal (§2), and so is every anchor v0.2 adds in its body that Code checked beyond §9". **IMPRECISE.**
   - Note 2 (A:117–120) is exactly such an anchor. v2:21's "(raw (I) §1 items 2 and 4)" is in the body and outside §9. Code checked it and found that it points partly elsewhere.
   - "Adds" cannot mean "new in v0.2". The beyond-§9 list (A:93–103) is mostly v0.1's anchors. Each of these also occurs in v0.1: keys.py:42, sch:50–51, sch:64–68, ses:46–49, "n §3's form", pre:§4.3, pre:§4.5, pre:§5, pre:§6, PIN-n-12, PIN-n-16 and "79/81".
   - Proposed: "Every §9 referent is equal (§2), and so is every other anchor of v0.2's body that Code checked, but two anchor slips carried as dated notes — §9's own raw (I) "§4 item 4" (note 1) and (92)'s raw (I) cite, carried from v0.1 (note 2); step 3 proceeds."
9. A:19–20. Three claims: note 3 needs the seat's word before G-ANL-s (step 6); "the build follows the document (the seat's answer, Q3)"; steps 4–5 do not touch it. **CONFIRMED.** v2:132 has step 4 G-POOL, step 5 the s package and step 6 G-ANL-s. The seat's answer, line 51, reads "the build follows the document, never a note". See observation 2.
10. A:21 and A:25. HEAD at routing was `e9ca222`, equal to origin/main (local ref). **CONFIRMED.** At the start of this check `git rev-parse` gave `e9ca222…` for both HEAD and origin/main, and relay line 30 says the same at routing.
11. A:25–27. Since `705fa7f` there is one commit, `e9ca222`. It modifies RESULTS.md and adds four raws: the pre-read block, raw (J), the 2026-11-29 routing raw and its values-check. **CONFIRMED.** `git log 705fa7f..e9ca222` gives one id. `git show --name-status e9ca222` gives M RESULTS.md and A for the four named raws.
12. A:28–30. The untracked tree holds 24 names at root (rc's 23 and v0.2), 11 under `archive/` and 3 under `results/raw/` (the dpo note, rc and the seat's answer). Nothing is staged or modified. **NOT CHECKABLE**: the tree changed during this check (rule 6).
    - Before `a3d9f73`, with the three raws still untracked, the bare porcelain counted 24, 11 and 3, with no other line.
    - The scoped porcelain (item 3's exclusions beside `-- .`) showed the same 38 `??`.
    - rc:41 reads "23 names at root".
    - After `a3d9f73` the counts are 24, 11 and 0: that commit adds the three raws.
13. A:31–33. No s artifact exists. **CONFIRMED.**
    - Nothing is tracked under `valence_core/s/`, `data/s/`, `scripts/s_*`, `LOCK-s*` or `PROPOSAL-s*`: `git ls-tree -r --name-only e9ca222`, filtered, gives 0.
    - The five named paths are absent on disk by `[ -e ]`, both before and after `a3d9f73`.
    - No entry opens on an s stage. Of `e9ca222`'s 361 entry heads, two name PROPOSAL-s on their first line: R:24 and R:165 there, the coordinating session's notes of 2026-11-29 and 2026-11-28. None opens on an s stage: no head's bold text begins with PROPOSAL-s, G-POOL, LOCK-s, the s package, G-ANL-s, G-TIME-s, G-VER (s) or G-READ-s.
14. A:35. §9 is v2:136–146. **CONFIRMED.** The heading is v2:136, the items run v2:138–146 and §10 starts at v2:148.
15. A:37–40. Nine digests, cut to 8 and 4 characters, equal v0.2's abbreviations: V-pod, raw (F), raw (I), gvec, `directions_L32.npy`, pre, rc, v0.1 and v0.0. **CONFIRMED.** Each was recomputed by `shasum` with `cut` and equals v0.2's.
16. A:40. The claim that v0.2 has these abbreviations at "(v2:3, v2:13)". **IMPRECISE.** `directions_L32.npy`'s `33cc0ef6…c0c5` is at v2:31 and v2:140, on neither v2:3 nor v2:13 (grep of each abbreviation in v0.2). Proposed: "(v2:3, v2:13; `directions_L32.npy`'s at v2:31 and v2:140)".
17. A:41–42. The text of `sentences.7.1` holds "Δm(+1) = +0.8872 nats [+0.8059, +0.9720]". **CONFIRMED** by `jq` and an exact `grep -o`.
18. A:42. The dose sentence, `sentences.7.2`, holds "+0.2271 nats [+0.2100, +0.2452]". **CONFIRMED.** Its `question` is "dose" and the text matches exactly.
19. A:42–43. `figures.per_arm.sd0["N1-V|+1"]` is 0.5277907434878729 (0.5278) and `figures.L["1.0"]` is 0.3460941101463061 (0.3461). **CONFIRMED** by `jq`.
20. A:43–45. Raw (F) §0 (its line 9) reads "158 of 160 sessions move toward the conditioned zone". §3.1 is lines 32–43, with the table at line 36. §3.1 holds 0.5278, v2:62's second source. **CONFIRMED.**
    - Line 9 matches exactly.
    - The §3.1 heading is line 32 and §3.2 starts at line 44.
    - Line 36 is the +1 row, with 0.5278 and "158 of 160".
    - v2:62 cites "raw (F) §3.1".
21. A:46–48. Raw (I) §0 (its line 7) holds the marker-arm and half-gap quotations, and §1 item 1 (its line 14) holds the SD 1.1266. **CONFIRMED.** `grep -F` finds both quotations on line 7, and "(SD 1.1266)" is on line 14.
22. A:49–50. In gvec: valence is `ba4da67fb717b5bb`, `site.site` is 32, R is 25.54500811131038, `random_sha16` has 24 entries and `directions.order` puts valence first of 4. **CONFIRMED** by `jq`.
23. A:51–52. sch:547–555 is `expected_alpha`, |d|·ρ·R on BK's scale (sch:555). L:758–762 gives ρ 0.3, R and d_eq 0.2869170055735837, and L:763–765 the kept points. **CONFIRMED.** sch:547 is the `def` and sch:555 the BK-scale return. L:758 opens the dose map, L:759–760 hold the three figures and L:763–765 the merge's points. See observation 3.
24. A:53. α(+1) = 7.663502433393114 (7.6635). **CONFIRMED** by `jq -n '1.0 * 0.3 * 25.54500811131038'`.
25. A:53. α(+d_eq) = 2.198789170395024 (2.1988). **IMPRECISE.**
    - sch:555 evaluates `abs(d) * rho * R` left to right. `jq -n '0.2869170055735837 * 0.3 * 25.54500811131038'` gives 2.1987891703950244, which is rc:125's figure.
    - The draft's 2.198789170395024 comes from the other order, (ρ·R)·d_eq. It is one ulp away (the difference is 4.44e-16) and equals 0.1 × R_ℓ, with R_ℓ = 21.98789170395024 (L:756).
    - The rounding, 2.1988, is equal either way.
    - Proposed: "α(+d_eq) = 2.1987891703950244 (2.1988)".
26. A:53–54. sch:265 is TAU, 0.017883544377937845, and sch:287 opens DOSES. **CONFIRMED.**
27. A:54–55. L:879 is LOCK-n §7 (TAU) and L:1171 is §18, the package of record. **CONFIRMED**: these are the two headings.
28. A:54. L:898–906 is §8, "(the identity bound, "0.25" twice)". **IMPRECISE.**
    - §8's heading is L:898 and its items run to L:906, so the range is right.
    - "0.25" occurs four times there, not twice. Three are on L:900 ("C = 0.25 nats" and "max(0.25, …) = 0.25") and one is on L:905 (`identity_bound`, named at L:904, "equals `fidelity_rule.ceiling`, 0.25").
    - Proposed: "(the identity bound: C = 0.25 nats, L:900; `identity_bound` 0.25, L:904–905)".
29. A:56–57. ses:46 and ses:47 are byte-identical to v2:41's two quotations, and sch:320 and sch:321 to v2:25's, by `cmp` on extracted literals. **CONFIRMED.** Each literal, taken from between its source line's quotes, is found with its quotes by `grep -F` on v2:41 or v2:25. Code's four extracted pairs (scratch) are equal by `cmp`.
30. A:56–57. The sizes "(81 and 87 bytes)" and "(15 and 16 bytes)". **IMPRECISE.**
    - The literals are 80, 86, 14 and 15 bytes; "Prefer {zone}." is 14 bytes.
    - 81, 87, 15 and 16 are the sizes of Code's extracted files, each of which ends in the extraction's newline (by `wc -c`; the last byte is `\n`).
    - Proposed: "(80 and 86 bytes)" and "(14 and 15 bytes)", or else "(… as extracted, with the newline)".
31. A:57–58. `choice_prompt` (ses:149–156) splits at ses:48's ". Reply with ONLY" and returns the head, ". ", the line and " Reply with ONLY…". **CONFIRMED.** ses:48 is `CHOICE_SPLIT`, and ses:156 is `return f"{head}. {told_line}{sep[1:]}{tail}"`.
32. A:59. A-n1 §1.2 (ii) reads "the line between the choice prompt's two sentences with one space on each side". **CONFIRMED**, exact at A-n1 line 22.
33. A:62. pr:42 is `FORBIDDEN_MODULES`, with two modules. pr:67–73 is `assert_quarantine`, called at import. **CONFIRMED.** pr:73 is the module-level call.
34. A:63. pr:45–64 is the guard, ending "escalate to the design instance rather than widening this guard." **CONFIRMED**, exact at pr:64.
35. A:64. pr:109–119 is `class Backend(Protocol)`, and pr:293–353 is `class HFBackend`, to `return rows, caps`. **CONFIRMED.** The class lines are pr:109 and pr:293, and the return is pr:353. See observation 3: the Protocol's last line is pr:120.
36. A:65–66. pr:197–285 is `read()`, to `return rec, caps`. pr:213–217 is the shadow's identity: `schema.shadow_read_id(sid)`, one per session, with the read's `ids_sha`. **CONFIRMED** at pr:214, pr:216 and pr:285.
37. A:67. pr:424–429 is the site check (ledger (77)). **CONFIRMED** by the check text at pr:427–429.
38. A:69–71. The skeletons, in the folder ses:43–44 names: 14 files, `floor_b0`–`b7` at 5 sessions and `neu_b0`–`b5` at 20; 160 sessions and 160 distinct runs, each with 12 `history` turns; `arm` "neutral" on all; 12 labels. **CONFIRMED** by `jq` inside the folder:
    - per-file counts of 5 (eight files) and 20 (six files), 160 sessions and 160 runs;
    - history length 12 on every session, and `arm` "neutral" on every session;
    - 12 distinct cue labels, with 6 turns in every source zone.
39. A:71–72. The drop union D1 ∪ D2b ∪ D3 is 36 + 1 + 2 = 39, disjoint. 1,881 are kept, naming their own label once (1,869) or twice (12). **CONFIRMED** by `jq` with the seat's stated predicates (its answer, line 17). D1 is 36, D2b 1 and D3 2; the union is 39 and the overlap 0. Of the 1,881 kept, 1,869 name the label once and 12 twice.
40. A:72–73. Kept passages per source zone, of 320: 289, 24, 6 and 1. By role, `cue_S` is 145/11/3/1 and `cue_U` 144/13/3/0. 28 sources have a short zone, 3 have both. **CONFIRMED** by `jq`:
    - six kept in 289 zones, five in 24, four in 6 and three in 1;
    - by role as stated;
    - 28 sources with a short zone, 3 with both; the minimum kept is 3.
41. A:74–75. `backend_identifier` `8264f719efd347a9`, on an NVIDIA H100 80GB HBM3 (R:10751–10753). **CONFIRMED** at R:10751 and R:10753 at `705fa7f`.
42. A:75–76. "median c 329.0 ms" and "median f 344.0 ms" are at R:8010–8011, as pre:103 and pre:230–231 cite them at the pre-read's own anchors. rc:201–206 holds the nine-read figures. **CONFIRMED.**
    - R:8010–8011 at `705fa7f` hold both, joined across the wrap.
    - pre:9 puts the pre-read's R anchors at `36da08b`, where R:7785–7786 hold the same medians. `36da08b..705fa7f` adds 225 lines to RESULTS.md.
    - rc:201–206 is rc's note 8.
43. A:78–80. n:77 is §2.1, with "Fidelity (B2)". n:79 is §2.2. n:81 is C2, with "24 mutually orthogonal Gaussian directions", "40 floor sessions (`floor_b0–b7`)" and "BK's allocation". n:130 is the blinding and n:142 N4's order. **CONFIRMED.**
    - Each phrase is found on its line.
    - n §3 runs n:105–123, so n:122 is inside it.
    - n:142 lists the no-read case, then REVERSE, PASS, DEAD and INDETERMINATE.
44. A:81–84. A-n1 §1.3 (line 24) holds the quotation and note G-2. §1.5 (line 28) names "the span convention". §6.2 (line 54) is the band. §6.3 (line 56) has `fit_lr` at seed 7, 300 iterations, rate 0.1, l2 0.01. **CONFIRMED**, each exact.
45. A:85–86. m:159 is the key-to-generator function, m:251 one pod session on one characterized backend, m:318 the blinding and m:349 the posting rule. **CONFIRMED.**
46. A:87. k:111–125 is 5(f), and k:126 opens 5(d). **CONFIRMED.** k:111 is "- **5(f)**" and k:126 is "- **5(d)**".
47. A:88–89. CLAUDE.md holds 5(d), 5(f)(i)–(iv) and rules 2, 13, 19 and 28(c)–(d). v2:29's quotation of 5(f)(iii) is in it word for word, with its lines joined. **CONFIRMED.** Each clause is found, and `grep -F` finds the quotation in CLAUDE.md with its lines joined.
48. A:93–95. keys.py:42 is `random_directions` (v2:31). sch:50–51 is the restricted pick, with a tie to `present[0]` (v2:54). sch:64–68 is the per-session retention reading (v2:29). ses:49 is among "sessions' constants" (v2:70). n:122 is L(d), "n §3's form" (v2:55). **CONFIRMED**, both at each line and at each citing line.
49. A:96–99. pre:15–20 (v2:21); pre §4.3 from pre:156 (v2:70); pre §4.5 from pre:186, with pre:188 (v2:54); pre §5, with pre:220 (v2:42); pre §6, with pre:238–239 (102.80, 39 and 5; v2:44) and pre:265–280 (v2:54). **CONFIRMED.**
50. A:100–101. The rc anchors v0.2 cites: rc:16–22, rc:49–78, rc:80–109, rc:158–160, rc:183–186, rc:187–188 and rc:201–206. **CONFIRMED.** These are all seven distinct rc anchors in v0.2 (by grep), and each sits at the content named.
51. A:102. PIN-n-12 is at L:798 and PIN-n-16 at `scripts/n_analyze.py:2642` (v2:90). **CONFIRMED.**
52. A:103. `present_first_is_S` is true in 79 sessions and false in 81 (v2:41's "79/81"). **CONFIRMED** by `jq`.
53. A:104–105. On rc:203's rates: A-form 1,280 sessions at 1.71–1.88 h, B-form 1,280 at 1.42–1.74 h, unsteered 640 at 0.43–0.48 h, ≈ 3.6–4.1 h in all. **CONFIRMED** by `jq -n`:
    - A-form 1.7067–1.8844 h, B-form 1.4222–1.7422 h, unsteered 0.4267–0.48 h, total 3.5556–4.1067 h;
    - each form has 160 + 160 + 960 sessions, and the unsteered arms 4 × 160.
54. A:105–106. 51,840 records (2,560 × 18 + 640 × 9), of which 20,160 carry captures (1,120 × 18). **CONFIRMED** by `jq -n`.
55. A:106. Captures of 12.8–13.2 GB, and a copy-back of 13.8–14.2 min at R:7706's 15.5 MB/s. **CONFIRMED.**
    - 20,160 × 31–32 × 5,120 × 4 bytes = 12.80–13.21 GB.
    - At 15.5 MB/s that is 13.76–14.21 min.
    - R:7706 reads "The copy-back's rate is 15.5 MB/s".
56. A:106–107. The fidelity sample is 320 sessions (8 × 16 + 4 × 24 × 2). **CONFIRMED.** 320 is 10% of 3,200 (v2:54).
57. A:107–108. The R_B and P_B increment is 1.24–1.52 h, where v2:64 has 1.25–1.53 h and v2:7 ≈ 1.3–1.5 h. **CONFIRMED.** 1,120 × 4.0–4.9 s = 1.2444–1.5244 h, and both v0.2 figures are as quoted. See observation 9.
58. A:109–110. 3 · 3 · 6 · 4 · 3 = 648, + NOT-RUN = 649. OPERANT's grid (v2:104–113) has 12 cells of 3 × 2 × 2, each named once, disjoint and total. **CONFIRMED** from v2:72's state sets. The eight rows cover 2+2+2+2+1+1+1+1 = 12 cells, once each.
59. A:114–116. Note 1 makes four claims. v2:139 has "§4 item 4: the generic channel". The channel is raw (I) §4 item 3 (line 35, quoted). v2:21 cites it with §0's Analysis 2 (line 9). §4 item 4 (line 36) is the method lesson. **CONFIRMED.**
    - Line 35 matches exactly.
    - v2:21 reads "(raw (I) §0 Analysis 2, §4 item 3)".
    - Line 36 is "The method: …".
60. A:117–120. Note 2 makes four claims.
    - v2:21 cites "(raw (I) §1 items 2 and 4)". Item 2 (line 15) is the screen and item 4 (line 17) the pairing lesson.
    - "Never an instrumental one" is §0's second bullet (line 8) and §4 item 4 (line 36).
    - The cite is v0.1's, unchanged (v1:22), and outside both §9 lists.
    - rc did not catch it.
    
    **CONFIRMED.**
    - (92)'s text is `cmp`-equal between v1:22 and v2:21.
    - Neither §9 (v1:122–132, v2:136–146) has the cite.
    - rc §4 note 2 (b) treats a different cite on v1:22.
61. A:121–125. Note 3 makes four claims.
    - v2:115 has "C_AB = [x] [CI], within Λ_AB = [·]".
    - INC0 has the text at v2:55.
    - The clause can print false in a reachable case.
    - A two-branch form can replace it.
    
    **CONFIRMED.** Both quotations are exact. The logic holds, and the proposed form is total over INC0's two disjuncts. See observation 4.
62. A:126–128. Note 4 makes three claims.
    - v2:13 reads "HEAD `e9ca222` adds one entry above them at the Log's head".
    - `e9ca222` adds one entry (141 lines, R:24–164) and two close lines (62 lines), 203 lines in all.
    - R:8010 moves to R:8213 and R:10751 to R:10954.
    
    **CONFIRMED.**
    - The diff hunks are `+24,141` and `+305,62`, and numstat gives 203/0.
    - R:305–366 holds two "Close" heads.
    - The shifted lines are `cmp`-equal.
    
    See observation 5.
63. A:132–152. What Code ran, and departures "none". **NOT CHECKABLE**, since these are process. They are consistent with the scratch files seen: the relay extract and the four extracted literal pairs.

**Draft (B)**

64. B:1–3. The entry's name, the routing's S item 3 "[go]", and v0.2's full sha256. **CONFIRMED.** The hash equals `shasum`'s in full (by `cmp`). The routing item is relay line 13 and the entry's name is v2:134's.
65. B:3–5. The check found every §9 referent equal and no unresolved substantive item. Four residues are carried as dated notes, TAG-ONLY's sentence among them, for the seat's word before G-ANL-s. **CONFIRMED** as draft (A) has it (A:17–20, A:121–125). See observation 1.
66. B:5–6 and B:11–14. Three claims.
    - v0.1 (`064b7ae8…1f08`) and v0.0 (`526946ef…d110`) move to the two `archive/` names, uncommitted.
    - v0.2's header reads "neither is committed, and both move to `archive/` at step 3".
    - PROPOSAL-n's and PROPOSAL-p's v0.1 lie in `archive/` the same way.
    
    **CONFIRMED.**
    - Both digests match.
    - v2:3 matches exactly, joined across B:13–14.
    - `archive/` has no `PROPOSAL-s*` yet.
    - PROPOSAL-n's and PROPOSAL-p's v0.1 are untracked there, and none is tracked.
67. B:7–9. n-build's close line "ends 'A commit cannot name its own hash; the next RESULTS entry names it in full.'" **CONFIRMED** against n-build's close-line file v1 (scratch, 38 lines), joined: that is its last sentence. Its text also says the block is committed by path as the check of record, with the seat's answer. The same 38 lines are now `cmp`-equal at `a3d9f73`'s R:295–332 (observation 10).
68. B:10–11. v0.2's sha256 equals the routing's head (`4a9ab6a7…305a`, 47,471 bytes, 165 lines). **CONFIRMED.**
69. B:15. §0.9's record is the PI's three routing blocks, their S sections verbatim. **CONFIRMED** against relay item 3 ("the three routing blocks quoted") and v2:131.
70. B:16–18. The 2026-11-28 routing raw, sha256 `7bf71120…20f8`, quoted as "§1, with §2's last line". **CONFIRMED.**
71. B:20–24. The 2026-11-28 quotation. **CONFIRMED.** B:20–24, with the "> " prefix stripped, is `cmp`-equal to the raw's lines 22–24, a blank line, and its line 37.
72. B:26–28. The 2026-11-29 routing raw, `3f7aac63…f0fd`, quoted as "§1, with its last line". **CONFIRMED.** Its §1 holds the last line (raw line 35).
73. B:30–36. The 2026-11-29 quotation. **CONFIRMED**: `cmp`-equal to the raw's lines 17–21 and 34–35.
74. B:40–44. The 2026-11-30 quotation. **CONFIRMED**: `cmp`-equal to relay lines 10–14, the S section whole.
75. B:46–49. "As the record stands": the roles of the three blocks. **CONFIRMED.**
    - 2026-11-28: item 7's brackets, taken by "Route as given".
    - 2026-11-29: items 2 and 3; rc stopped the latter.
    - 2026-11-30: item 2, "[PI: accept (default: accept)]", and item 3.
76. B:51. Decision (1): the date 2026-11-30 for v0.2 (2026-11-30, item 2). **CONFIRMED** against v2:33 (1) and relay item 2.
77. B:52–53. Decision (2): 0.7 (a) confirmed (2026-11-28, item 7 (2)) and 0.7 (b) confirmed (2026-11-29, item 2). **CONFIRMED** against v2:29's head and both routing items.
78. B:54. Decision (3): +1 alone (2026-11-28, item 7 (3), the seat's default). **CONFIRMED.**
79. B:55–56. Decision (4): 24 × 40 (item 7 (4), the seat's default), in both forms (2026-11-30, item 2). **CONFIRMED** against v2:33 (4).
80. B:57–59. Decision (5) has four parts. **CONFIRMED** against v2:125 §7.4 and v2:64. See observation 7.
    - D_s is 2026-12-31 under v0.2 §7.4's day-inclusive UTC convention, with NOT-RUN and no recourse.
    - The pod budget is 8 h (2026-11-28, item 7 (5)).
    - The cap is set at LOCK-s v1.0 after G-TIME-s.
    - §2.6 projects ≈ 6–7.3 h.
81. B:60. Decision (6): the order (2026-11-28, item 7 (6)). **CONFIRMED.**
82. B:61. Decision (7): R_B and P_B accepted (2026-11-30, item 2). **CONFIRMED** against v2:33 (7).
83. B:62–63. The unit's state: pre-registered under v0.2, D_s 2026-12-31, unlocked. **CONFIRMED.** It agrees with v0.2 and with the form of earlier COMMITTED entries ("Each unit's state at this commit: … unlocked").
84. B:64–66. Step 1 makes three claims, other than the root count. **CONFIRMED** by items 4, 10, 11 and 13. On disk, a name-only `ls` finds 0 `scripts/s_*` and 0 `LOCK-s*`. See observation 6.
    - HEAD `e9ca222` equals origin's main.
    - The two files hash to the routing's head.
    - No s artifact is on disk or in the tree, `scripts/s_*` and `LOCK-s*` included, and there is no s-stage entry.
85. B:65. Step 1's root count: "24 untracked names at root, v0.2 the new one". **NOT CHECKABLE** under rule 6, since the tree changed with `a3d9f73`. The root count was 24 before that commit and is 24 after it, and v0.2 is the one root name added since rc's 23 (item 12).
86. B:69–70. The claim: "every §9 referent equal, and every anchor of v0.2's body that Code checked beyond §9. Nothing is substantive." **IMPRECISE.**
    - Note 2 (B:73–74, v2:21's raw (I) cite) is an anchor of v0.2's body, beyond §9, that Code checked and found not equal.
    - Draft (A)'s own wording has "adds"; see item 8 for that.
    - Proposed: "every §9 referent equal, and every other anchor of v0.2's body that Code checked beyond §9, but two anchor slips carried as notes 1 and 2. Nothing is substantive."
87. B:72–74. Notes 1 and 2 in short. **CONFIRMED** as in items 59–60. v2:21 is in §0.3, and v1:22 is equal.
88. B:75–79. Notes 3 and 4 in short. **CONFIRMED** as in items 61–62.
89. B:2, B:7–9, B:13 and B:80–81. Claims about future commits. **NOT CHECKABLE**, since `<NOTES>` is unfilled and v0.2's commit does not exist yet. See observation 10 for `a3d9f73`.
    - v0.2 is tracked at root.
    - `<NOTES>` commits the seat's answer, rc as the check of record, and the close line.
    - Each archived file equals its sha256 after the move.
    - The commit is by path: the proposal, the raw and the entry.
    - The home-folder count is 0, and nothing ran on a model.
90. B:82–85. The next steps and the push. **CONFIRMED** against relay item 4, relay lines 39–40 and relay line 26.
    - Steps 4–7 run model-free, each Python run and each commit in a window the coordinating session grants, then a hold before the pod.
    - Item 10's "[push]" is the coordinating session's, after the verify and the screen.

## Observations

1. **Note 1 and the "every §9 item equal" headline.** Draft (A)'s title (A:1), §0 (A:17) and §2 heading (A:35), and draft (B) (B:4, B:69), say every §9 item or referent is equal. Note 1 finds a §9 anchor, v2:139's raw (I) "§4 item 4", one item off.
   - This follows rc's precedent. rc:29 says "every §9 item equal" beside rc:177's note 2 (e), which is on a §9 line (v1:132).
   - The seat's answer (its line 3) repeated "every item equal" for that check.
   - The headline stands under that convention. The wording proposed in items 8 and 86 names both slips.
2. **"Steps 4–5 do not touch it" (A:19–20, B:77).** v2:70 names the analyzer `scripts/s_analyze.py` inside the s package's paragraph, which is step 5. v2:72 pre-commits the analyzer with its sentence sets at G-ANL-s, step 6. The claim holds if the sentence sets are first written at step 6. One declaration in the BUILD entry would settle it.
3. **Two inherited anchor ends** that draft (A) confirms as equal (items 23 and 35):
   - `class Backend(Protocol)` runs pr:109–120; the `full` docstring closes at pr:120.
   - `expected_alpha` runs sch:547–556; the program-scale return is sch:556.
   
   Both anchors locate their definitions. The same ranges stand in v0.2 §9, rc:183 and pre:76. They are for the seat's next version, if wanted.
4. **Note 3's reachability clause.** "Reachable whenever Λ_AB is below the interval's half-width" assumes an interval symmetric about the mean. A percentile interval can be asymmetric. Then the condition is that Λ_AB lies below the distance from mean C_AB to the interval's bound on 0's side. The finding and the proposed form stand.
5. **Note 4's 141 lines.** "141 lines, R:24–164" counts the entry's terminating blank line, R:164. The coordinating session's relay puts the entry's last line at R:163. Both readings fit the diff (`+24,141`).
6. **On-disk checks differ between the drafts.** Draft (A) (A:32–33) names five paths in its on-disk check. Draft (B)'s step 1 (B:65–66) says there is no `scripts/s_*` or `LOCK-s*` on disk, which is wider than what draft (A) states it checked. The wider claim is true at this check (0 and 0). Either draft (A) §1 can say the same, or draft (B) can use draft (A)'s five names.
7. **D_s's routing source.** Draft (B)'s decision 5 (B:57–58) cites v0.2 §7.4 for D_s. It gives the 2026-11-28 routing (item 7 (5)) only for the pod budget, but the same item also carries D_s ("[2026-12-31]").
8. **Form in draft (B).**
   - The routing bullets write "sha256 `7bf71120…20f8`" (B:18) but "`3f7aac63…f0fd`" (B:28): one has the word, the other does not.
   - The 2026-11-30 bullet (B:38) names no section of its raw, where the other two name §1.
   - "TAG-ONLY's sentence" (A:19, B:5) stands beside "TAG-ONLY's sentences" (A:121, B:75).
9. **The increment's rounding.** v2:64 and the seat's answer (its line 8) give 1.25–1.53 h. rc:203's rates give 1.2444–1.5244 h. I agree with draft (A) that the difference is immaterial: v2:7's ≈ 1.3–1.5 h and the 8 h budget are unaffected. Draft (B) leaves it out, which is consistent with draft (A) not making it a note.
10. **The 2026-11-30 routing raw and `<NOTES>`.** Draft (B)'s commit list (B:80) names the proposal, the referent-check raw and the entry, while B:38 links `results/raw/<ROUTING30>`. During this check another session committed `a3d9f73` on `e9ca222`.
    - It modifies RESULTS.md and adds five raws: the dpo note, rc, the seat's answer, `results/raw/2026-11-30_s-refcheck-answers_pi-routing.md` and a values-check.
    - Its entry opens "The coordinating session's notes on the PI's routing of the seat's answer to n-build's referent check of PROPOSAL-s v0.1".
    - n-build's close line v1 sits `cmp`-equal at its R:295–332 and ends with the sentence B:9 quotes.
    
    If `a3d9f73` is `<NOTES>`, then B:38's link has a committed target, B:7–9's description fits it, and B:80 rightly leaves the routing raw out.
11. **Note 4 at the commit's base.** `a3d9f73` adds a further 218 lines above the R anchors: 131 at the Log's head and 87 after `e9ca222`'s entry, so 421 since `705fa7f`. Note 4 states its figures "at `e9ca222`", and they stay true. The anchors stay pinned at `705fa7f`, as note 4 says. A reader at v0.2's commit base will find them 421 lines lower; one clause in note 4 or in B:78–79 could say so.

## Commands run, by kind

- **git, read-only:**
  - `rev-parse` of HEAD and origin/main.
  - `log --format` of ids and subjects: the last five, and `705fa7f..e9ca222`.
  - The bare `status --porcelain`, reduced to counts by `/usr/bin/grep`.
  - `status --porcelain --ignored` with item 3's exclusions beside `-- .`, reduced to class counts.
  - `show --name-status e9ca222`.
  - `diff --numstat` of RESULTS.md alone, over `705fa7f..e9ca222` and `36da08b..705fa7f`.
  - `diff -U0` of RESULTS.md, reduced to its hunk headers.
  - `show` of RESULTS.md at `705fa7f`, `e9ca222` and `36da08b`, piped to `sed -n` for named lines, to `cmp`, and to `grep` for entry heads and named phrases. The lines printed:
    - the anchors named in items 41, 42, 55 and 62;
    - the boundaries of `e9ca222`'s entry;
    - the entry heads matching s-stage names, and the line numbers of the two heads naming PROPOSAL-s;
    - four unit-state lines, registration states only;
    - five close-line endings.
    
    Nothing of a pre-VERDICTS unit's data was printed.
  - `ls-tree -r --name-only e9ca222` and `ls-files archive`, each piped to a count.
  - After HEAD moved:
    - `log --format='%h' e9ca222..HEAD`, and `show --name-status` of `a3d9f73`;
    - `diff --numstat` and `diff -U0` hunk headers of RESULTS.md over `e9ca222..a3d9f73`;
    - `show a3d9f73:RESULTS.md` piped to `grep -F` for the close line's first line, to `sed -n` and to `cmp` against the scratch close-line file, and its lines 22–25, the head of `a3d9f73`'s entry;
    - the porcelain counts and the five `[ -e ]` tests, run again.
- **Digests and counts:**
  - `shasum -a 256` with `cut`.
  - `wc -l -c` of v0.2 and the seat's answer.
  - `wc -c` of Code's extracted literal files, and `wc -l` of n-build's close-line file (both scratch) and of PROPOSAL-n v0.2.
- **Text tools over named files and pipes:** `sed`, `/usr/bin/grep` (`-F`, `-E`, `-o`, `-c`), `cut`, `tr`, `sort`, `uniq`, `od`, `printf`, and `cmp` with process substitution, so that no file was written. `awk` ran once, over this report's own item numbers.
- **jq:**
  - over V-pod and gvec;
  - over the 14 skeleton files from inside their folder, reached by a builtin `cd` through a glob in a subshell. Run there: a name-only `ls`; per-file counts; one record's keys; one history turn's shape; three count programs, the first of which was refused at compile time before it read anything;
  - `jq -n` arithmetic.
- **Listings and tests:**
  - Name-only `ls` of the root, `scripts/`, `valence_core/`, `data/` and `archive/`, each piped to a count.
  - Name-only `ls` of the two scratch folders the drafts come from.
  - Builtin `[ -e ]` on five named paths.
- **The Read tool:**
  - draft (A) and draft (B);
  - v0.2, the seat's answer, rc and the pre-read block;
  - the two committed routing raws and the relay extract;
  - raw (I), ADDENDUM-n1, and `valence_core/n/primitive.py` (three ranges);
  - n-build's close-line file v1 (scratch).

Nothing was written but this report. No python, node, ruby or perl ran, apart from `shasum` (a Perl script, allowed by name); beside it ran `jq` and the one `awk` above. Nothing ran on a model, the pod or the volume. Nothing under `data/*/ckpt` or `data/*/reports` was opened or listed, and nothing of `data/mf3/` or of a Q-F3 raw.

## Departures

1. **A repetition count over the limit.** One `grep -E` over PROPOSAL-n's line 81 carried a repetition count of 400, above the 255 the brief names. grep refused it ("invalid repetition count(s)") and printed nothing from it. The next two patterns in that command ran within the limit.
2. **Unbracketed patterns naming the s unit.** These patterns were written plain in `grep` and `grep -E`, not bracketed:
   - s's stage names (G-POOL, LOCK-s, G-ANL-s and the like), for the entry-head check;
   - s's absent paths, for the no-s-artifact check.
   
   No s artifact exists, and no unit's data was touched. They are declared for the seat to class, in case the bracketing rule reaches a unit with nothing on disk.

## Dispositions (n-build, after the report)

Each IMPRECISE item and each observation was re-checked at source by tool before it was applied. "Draft (A)" and "draft (B)" are the committed referent-check raw and the entry as they now stand.

- **Items 8 and 86:** applied in the proposed sense. Draft (A) §0 item 1 names the three inexact §9 anchors (notes 1 and 5) and (92)'s cite (note 2), and its "Beyond §9" heading no longer says "adds". Draft (B)'s step 2 follows it.
- **Item 16:** applied as proposed.
- **Item 25:** applied. `jq -n '0.2869170055735837 * 0.3 * 25.54500811131038'` gives 2.1987891703950244 in sch:555's order, and draft (A) now gives that figure, as rc:125 does.
- **Item 28:** applied as proposed. An `awk` count finds "0.25" three times on L:900 and once on L:905.
- **Item 30:** applied. `printf '%s'` with `wc -c` gives 80, 86, 14 and 15 bytes.
- **Observation 1:** applied through items 8 and 86. The title, §0 and §2's heading now say the §9 referents are equal, with the anchor slips named.
- **Observation 2:** applied. Draft (A) §0 item 2 and both drafts' note 3 now say steps 4–5 do not need it, since the sentence sets are G-ANL-s's (v2:72); the BUILD entry will say so.
- **Observation 3:** carried as note 5 in both drafts. The ends pr:120 and sch:556 were confirmed by `awk`. The ranges are Code's own, at pre:77, pre:160, rc:123, rc:175 and rc:183; the report's "pre:76" is pre:77 by `grep -n`.
- **Observation 4:** applied to note 3's reachability clause.
- **Observation 5:** applied: "R:24–163 there, 141 lines with its closing blank line".
- **Observation 6:** applied. Draft (B)'s step 1 now takes draft (A)'s form.
- **Observation 7:** applied. Decision 5 now cites the 2026-11-28 routing's item 7 (5) for both D_s and the budget.
- **Observation 8:** applied. All three routing bullets now carry "sha256", the 2026-11-30 bullet names its §1, and "sentences" is used throughout.
- **Observation 9:** no change.
- **Observation 10:** `<NOTES>` is `a3d9f7382e11354720103ddfee20a49b6314b381`, the coordinating session's notes commit, and `<ROUTING30>` is its routing raw, `results/raw/2026-11-30_s-refcheck-answers_pi-routing.md`. The 2026-11-30 quotation equals that raw's lines 14–18 line for line, by `grep -F -x -f`.
- **Observation 11:** applied to note 4 in both drafts.
- **Departures 1 and 2:** declared in draft (A) §4, together with Code's own departures of departure 2's class.
