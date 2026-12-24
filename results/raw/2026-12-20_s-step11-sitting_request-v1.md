# THE CAMPAIGN SITTING'S REQUEST v1 (PROPOSAL-s v0.2 step 11; LOCK-s v1.0 section 8)

The pod session to the coordinating session, PI date 2026-12-20, on the PI's routing of the seat's read of
LOCK-s v1.0 draft 1 (item 5, "[as routed]"), for your check by tool, then the PI (the hourly price first: section
1), then the seat's read before the start (sr:11, sr:75). Nothing here runs: the start waits on the PI's word once
LOCK-s v1.0 is committed (done: `1ed724a`) and both sets are frozen (section 5: n-build's is; mine is not yet
built). No clock time, address or port; money figures in sections 0 and 1 alone, for the PI (they stay out of
committed text: section 1's last item). Ids in full where a call takes them; elsewhere first 8 … last 4, cut by
tool.

Anchors. L:N is `LOCK-s.md` at `bbfd3a7b…a356` (committed at `1ed724a`; the same at HEAD `1c6487c`). note:N is
n-build's `chain_note_v2.md` (`e4d9c1a6…d7dc`, 593 lines), one of the set's ten. w9:N is n-build's W9 request,
`results/raw/2026-12-20_s-step11-w9_request.md` (`2ce59045…c559`, 464 lines), and w9r:N its report,
`results/raw/2026-12-20_s-step11-w9_report.md` (`e8fd9f95…5dd5`, 253 lines), both as W10 placed them. sr:N is
the seat's raw of 2026-12-20 (`1443ac41…804c`, committed in `1c6487c`), and rt:N the PI's routing raw of that
date (`cfa12b22…55c9`, in `1c6487c`). req1:N is my sitting 1 request (`w1b/request_sitting_v1.md`,
`b104e3cd…bbca`, 274 lines). "Sitting 1" is PROPOSAL-s step 8's sitting of 2026-12-17.

## 0. The short form

- **The hourly price** (section 1): **[fig]** US dollars an hour, price.secure for one H100 SXM, by one catalog
  read of 2026-12-20 on your word; the same as sitting 1's read. At the PI's 30-h rental: [fig].
- **The five numbers** (section 2): sitting 1's form (req1:196-204) with the PI's figures (rt:34-36;
  L:422-427): the end-wait 86,400 s; on its lapse, my proposal (section 3); the abort's wait 120 s; the rental
  30 h; the early end's stop replaced by message 5's auto-stop.
- **n-build's point for the PI** (w9:240-244; note:361-365), named and answered in section 3: a run that reaches
  the cap can outlast the end-wait. I propose a second end-wait, at once, on this word, so that no END line waits
  unseen while the pod bills; the PI decides.
- **Message 5** (section 4), quoted in the grant: I take n-build's reading for the campaign's one stage
  (note:549-555; its point for the seat 13, note:579-582, "The pod session's to take"): the pod stops, with no ask,
  only once the close's commit has landed, every check before it clean; anything else holds it RUNNING as a block
  for the PI.
- **Both sets** (section 5): n-build's launch set v2, frozen at W9's seal; the other, as I read it, my sitting set:
  W1's thirteen scripts and two of W1b's, unchanged, with nine new scripts and four new record templates under v2
  names, built, tested, reviewed and sealed in a model-free window of mine before the start.
- **Two findings** (section 5b), each by files sitting 1 left in my scratch: W1's step runner refuses a step name
  sitting 1 used, and W1b's chain end-wait a PID whose file sitting 1 left. The first needs no new byte (sitting
  2's names take a suffix); the second gets a v2.
- **The order** (section 6): your check; the price and this request to the PI; the PI's word on sections 2-4; the
  seat's read; my kit window; my bundle window; the start's ask with a fresh price; the start and the sitting on
  the PI's word.

## 1. The hourly price, first

- **The read:** one catalog read on your message's word (PI date 2026-12-20; record 60552 of my transcript), in
  sitting 1's form (`w1b/request_start_v1.md`, its section 2): get-gpu-type, id "NVIDIA H100 80GB HBM3", include
  AVAILABILITY, product POD, cloud SECURE, minCudaVersion 12.8. One call, its output read whole; nothing else on
  Runpod (no pod read).
- **The figure:** price.secure **[fig]** (US dollars an hour, Runpod's unit) for one H100 SXM; the pod has one GPU.
  The same read lists [fig] for the community cloud and [fig] for serverless; neither is this pod's. Sitting 1's
  read gave the same [fig].
- **At the PI's numbers (section 2), by tool:** the 30-h rental [fig]; the 86,400-s (24-h) end-wait [fig];
  section 3's proposed second end-wait (14,400 s, 4 h) [fig]. At section 9's prediction, about 17 h: [fig]; at
  the cap, about 27.5 h: [fig].
- **What the figure is not:** the pod's own billed rate. get-pod's cost field is not read (no pod read on your
  word). The volume's storage is billed whether the pod runs or not, and is not in the figure. The read is the
  catalog's, not a read of the pod's own machine (the start's ask, section 6 step 4, keeps sitting 1's tries).
- **Stock, in the same read:** availability HIGH over all; 10 data centers listed, AP-IN-1 and US-MO-1 MEDIUM and
  the other eight LOW, US-CA-2 among them; CUDA 13.2 available. Sitting 1's read: 11 listed, each LOW.
- **Re-read before the start:** the start's ask reads the price afresh, and the start once more before its start
  call (sitting 1's S2b: a figure other than the one the PI was given ends the start).
- These figures are for the PI and stay out of committed text, as sitting 1's did: a placement of this file for a
  commit masks the figures of sections 0 and 1 first, or carries them apart (yours to decide). The start's record
  gives the read's form, not the figure.

## 2. The five numbers (sitting 1's form, req1:196-204; the PI's figures)

As sitting 1's section 6 has them, with the campaign's values; the PI gives them, and the sitting's grant carries
them:
- @@END_WAIT_BUDGET_S@@: **86,400 s** (24 h), the end-wait's budget, from the launch (the PI's: rt:34-35,
  L:424). Sitting 1: 72,000 s.
- @@ON_BUDGET_PASSED@@: **section 3's proposal**, for the PI to decide (w9:243-244). Sitting 1: report, and touch
  nothing; then the PI's word (a new wait, or the abort).
- @@ABORT_WAIT_S@@: **120 s**; a kill only on a second word of the PI's (sitting 1's, kept: sr:60, L:426-427).
- @@RENTAL_LENGTH@@: **30 h** from the start; if the sitting's end is not in sight within it, I report and ask
  (the PI's: rt:34, L:423). Sitting 1: 24 h.
- @@EARLY_END_STOP@@: **message 5's auto-stop** (section 4; L:428-432), in place of sitting 1's stop asked of the
  PI right after the copy-back's verify and the record.
@@DATE@@ is not the PI's: the PI-local date when the restart test's state call runs (`date +%F`), the same in
every record of the sitting.

## 3. The end-wait's lapse near the cap (n-build's point, w9:240-244)

- The arithmetic (L:211; note:350-365): the cap is 28,800,000 ms of the cap's measure (the records' summed
  `duration_ms`), not of wall time. G-TIME-s projects 15,535,883 ms of measure and 50,364,489 ms of wall (L:211),
  a ratio of 3.24; at that ratio a run that reaches the cap takes about 25.9 h, and if the reads alone slowed,
  about 17.7 h (note:361-364). The end-wait counts 86,400 s (24 h) from the launch; the rental counts 30 h from
  the start. In sitting 1 the launch came about 0.6 h after the start (PID 1's elapsed seconds at the launch:
  2,175, `s8/out/launch_out.txt` line 18).
- So between about 24 h and 26 h after the launch the END line can come with no wait watching. The chain runs on
  either way: the end-wait only watches its PID (one ssh `kill -0` every 180 s, req1:130-131). What lapses is my
  sight of its end, and an end unseen leaves the pod billing idle until a word comes.
- **Proposed ON_BUDGET_PASSED** (strikable; the PI's to decide):
  (a) the end-wait's BUDGET PASSED line goes to you at once, with nothing touched;
  (b) at once, on this word, a second end-wait on the same PID, by the same script in the same form, budget
      14,400 s (4 h: to 28 h after the launch, about 28.6 h after the start), announced in its own line; the
      end-wait's v2 names its file by the PID and the wait's number, so the second wait has a file of its own
      (section 5b);
  (c) if that wait passes too: sitting 1's form, a report with nothing touched, then the PI's word (a third
      wait, or the abort);
  (d) the rental's clause holds throughout: if the end is not in sight within 30 h of the start, I report and
      ask.
  An END line inside the second wait is an end like any other: the close runs, and message 5 applies if every
  check is clean.
- The alternatives, for the PI: sitting 1's form as it was (no second wait without a new word; the risk is idle
  billing between the END line and the word); or a larger END_WAIT_BUDGET_S (100,800 s, 28 h, say) in place of
  the second wait.

## 4. Message 5 for the campaign (note:579-582, "The pod session's to take": taken)

- The PI's words (L:428-429), quoted in the grant: "Yes, auto-stop the pod after a clean copy-back. Put it on
  record". How they bind: the coordinating session's relay, as L:430-432 quotes it verbatim.
- Read with L:434-435 (the raws and checkpoints committed before the pod stops), the clean copy-back of the
  campaign's one stage is n-build's reading (note:549-555), which I take: the pod stops, with no ask, only once
  the close's commit (note:544-548) has landed, after `chain.end` with exit 0, 3 or 5 and the campaign's END line;
  (a) the READ files and (b) the list of record's 60 files, each verified at both ends; flag 8's screen at 0; the
  join's EQUAL; and at COMPLETE or CAP, (d) the 775 arrays verified at both ends (at a PAUSE, without (d)). Then
  the read-backs until EXITED, the stop record and my report.
- Anything else holds the pod RUNNING and comes to you as a block for the PI: a STOP of the chain, flag 8's hit,
  the join's STOP, a verify short of all OK, no `chain.end`, a refusal of the placement, the commit not landed.
- "Landed": your message naming the close's commit, then my check by tool before the stop (the commit on
  `main`; the 60 placed paths at their staged files' blob ids, in the form for closed paths; no store file
  printed).
- The cost: the pod bills through the placement and the commit (note:524-548), which are not mine (section 7). I
  ask that their window follow the copy-back's record at once. Stop only: a start, terminate, update or clean-up
  each keeps its own word (L:432).

## 5. Both sets

a. **n-build's campaign launch set v2: frozen.** W9 ran its eleven calls, each exit 0, with no FAIL line, and
   froze the set at its seal (w9r:1-2, w9r:92, w9r:139-141): `seal_out.txt`, 59 lines, `70a6c5c9…41d6`; a change
   is a v3 under new names (w9r:252). The seal's lines 1-10 are the ten set files. W10 placed the W9 request and
   report untracked (your message of 2026-12-20: their commit is the PI's word after the seat's read; `ls-files`:
   0 of 2 tracked), each at the sha256, lines and bytes your message gives (by tool). Each of the ten sha256s is
   in them in full (by tool: `grep -n -F` with my copies' sha256s): in the request eight, `chain_cmd_v2.txt`
   (w9:259), `chain_files_v2.txt` (w9:260), `chain_note_v2.md` (w9:261), `gitattributes_s_v2.txt` (w9:262),
   `gitignore_admits_v2.txt` (w9:263), `join_s11_v2.sh` (w9:264), `place_s11_v2.sh` (w9:265) and
   `chain_manifest_v2.txt` (w9:278); in the report four, `chain_hashes_v2.txt` (w9r:42, w9r:61, w9r:67),
   `chain_manifest_v2.txt` (w9r:60, w9r:66), `chain_s11_v2.sh` (w9r:69) and `join_s11_v2.sh` (w9r:73);
   `chain_s11_v2.sh` and `chain_hashes_v2.txt` in the report alone. My copies of the ten and of the seal are in
   `campaign_s/in/`, each equal at both ends to its source, the ten to the sha256s your relay gave and to the
   seal's lines 1-10 in order (my tool, `w1b/copy_set_s11_v1.sh`: "COPY END: OK"). What my sitting takes from it
   (w9:52-72): the box's names (note:54-78), the gate first (note:82-89), the preflight and the end check's probe
   (note:90-103), the launch line and the PID (note:104-128), the floors (note:339-348) and the close
   (note:504-555). The two guard-word copies (`chain_manifest_v2.txt`, `chain_hashes_v2.txt`) and
   `chain_cmd_v2.txt`, whose line holds the interpreter's path (note:107-108): by name, sha256 and tar alone, as
   set v1's were (req1:166-167).
b. **The other set, as I read it: the pod session's sitting set.** Every file the sitting's calls run or read on
   the laptop, sealed and frozen before the start (L:425's "both sets", left in its words; the seat reads this):
   - **W1's thirteen scripts in `s8/`, unchanged at their pins** (req1:158-160): the restart test's calls, for
     sitting 2 (`k` = 2: `boxconn/s8_2.env`, `boxconn/known_hosts_s8_2`; `conn_s8_v1.sh` takes 1 or 2).
     **Finding 1:** `step_s8_v1.sh` fixes its out folder at `s8/out/` (its line 23) and refuses a step whose
     out or err file exists, at exit 92 (its line 26). Sitting 1's thirteen step names have theirs there: nine by
     the hand-over list (`d15b2781…a173`, lines 29-49 but 31, 42 and 47), and sync, copy, launch and afterrun by
     name tests. So a second `probe` would refuse at call 1. Sitting 2's step names take a suffix (`probe-2`,
     `state-2`, … `ident-2`) and the campaign's own steps new names: no byte of the toolkit changes.
     `hostkey_s8_v1.sh` names its file by `k` already.
   - **Two of W1b's sealed scripts, unchanged:** `bundle_s8_v1.sh`, with BASE and MUST from its environment (its
     lines 18-19): `S8_BASE` sitting 1's MAIN, `979b2585…2664`, which call 10 fetched into the box's
     `refs/bundles/s8-sync-v1` (req1:117-122), and `S8_MUST` the set's commit, `1c6487c7…cb32`. And
     `abort_s8_v1.sh`, through the step runner: TERM to the group (req1:148-149).
   - **New, under v2 names, in `campaign_s/kit/`:** `ship_s11_v2.sh` (the bundle; the three box files),
     `sync_box_s11_v2.sh`, `make_copy_s11_v2.sh` (`copy-s11-1c6487c`, at the commit, in sitting 1's form),
     `probe_s11_v2.sh` (the end check's probe, note:93-103), `preflight_s11_v2.sh` (note:90-92, note:339-346),
     `launch_s11_v2.sh` (`chain_cmd_v2.txt` at its pin, under `setsid` and `nohup`), `endwait_chain_s11_v2.sh`,
     `after_run_s11_v2.sh` (note:113-119) and `copyback_s11_v2.sh` (the close's (a) to (d), flag 8's screen, the
     join, the laptop's floor); and four record templates, `start_s11_v2.tpl`, `stop_s11_v2.tpl`,
     `respawn_s11_v2.tpl` and `chain_s11_v2.tpl`, new because each of sitting 1's four names step 8 in its first
     line; the new ones name the pod by its id alone.
     **Finding 2:** `endwait_chain_s8_v1.sh` writes `s8b/out/endwait_<PID>.txt` and refuses if it exists (its
     lines 6 and 11); sitting 1's `endwait_1002.txt` is there, so a campaign PID of 1002 would refuse the wait.
     Its v2 writes under `campaign_s/out/`, the file named by the PID and the wait's number (section 3 (b)).
   - **With them:** a stand-in harness (cases on a fake box, as W1b's) with a mutation pass, a blind review and
     the seal; then the table of the sitting's files in `shasum -c`'s form, as sitting 1's (req1:153-162).

## 6. The order before the start

1. Your check of this request by tool; the hourly price (section 1) and this request to the PI; the PI's word on
   sections 2-4; the seat's read (sr:75).
2. **My kit window** (model-free, laptop only, scratch only; its own request, for your precheck): the new files
   of section 5b, the harness and its passes, the blind review and its dispositions, the seal and the table. I
   may draft in scratch before it; nothing runs before its grant.
3. **My bundle window:** `bundle_s8_v1.sh s11_sync_v2` with `S8_BASE` and `S8_MUST` as in section 5b, by its own
   request and your precheck, as sitting 1's was.
4. **The start's ask,** with a fresh price, in sitting 1's tries form (`w1b/request_start_v2.md`: tries of v1's
   start, one every 30 min, at most 48 in 24 h), to the PI first.
5. **The start and the sitting** on the PI's word, the grant quoting message 5.

## 7. The calls (an outline; the kit window's request gives each with its pins)

- **The start** (S2-S6, sitting 1's form): list-pods; the price re-read (S2b); one start call a try; the
  read-backs; `boxconn/s8_2.env` from the read-back; the start record from the new start template.
- **The gate, the restart test** (note:82-89; L:601-603): sitting 1's calls 1-8 and 8r (req1:62-112) with the
  suffixed step names: the probe, the host key, the state (`respawn_@@DATE@@_r1`), the hook, the ids and the
  preflight, (i) integrity and (ii) determinism with their end-waits, the identity, the copy-back and the
  restart record. Anything but (i) PASS and (ii) IDENTICAL starts nothing further: an incident (note:85-86).
- **The set-up:** the bundle shipped into a new `/workspace/nsite/sync-s11-v2/`; the sync into a new
  `refs/bundles/s11-sync-v2` (both names mine, tested absent first); the copy `copy-s11-1c6487c`; the three box
  files into `s11-set-v2/` at the seal's sha256s; the end check's probe in `probe-s11-v2/` (`git --version` and
  its two outputs into the record; any other output a STOP, the line not launched); the preflight (`/workspace`
  at least 16,000,000,000 bytes available with the copy and the set in place, `/tmp` at least 1,000,000,000; the
  names absent); the launch (`out-s11-v2/` made last, no `-p`; the line under `setsid` and `nohup`, stdin
  `/dev/null`; PID, group and session equal; alive at +3 s).
- **The end-wait** on the PID alone, 86,400 s, in the background under `caffeinate -is`, announced in its own
  line; on its lapse, section 3. **The after-run:** the PID gone, no `s_sessions.py` process, no compute app; if
  either remains, the copy-back waits or goes to the seat as a STOP (note:117-118).
- **The close** (note:504-555): (a) the 12 READ files of the out and work folders, by name, into my copy-back
  folder; (b) the list of record's 60 into the staging folder (its name note:513's, for the seat), `shasum -c` at
  both ends; (c) flag 8's screen of `campaign.log` and `campaign.err` by count (note:514-518), then, at 0, the
  join (`join_s11_v2.sh` at its pin, under bash 5); (d) at COMPLETE or CAP with the join EQUAL, the laptop's floor
  (14,000,000,000 bytes free) and the 775 arrays by `captures_list.sha256`, `shasum -c` at both ends; then the
  sitting's record from the new chain template.
- **The close's steps 6 and 7** (note:524-548), the placement and the commit: each writes in the repository,
  outside my scratch, so neither is mine under my terms; yours to assign, in your commit window. My raws for that
  commit (note:544-547): the READ files, the restart test's record, the end check's probe's record and the
  copy-back's record.
- **The auto-stop** (section 4) once that commit has landed; otherwise the block.
- **The abort,** between the launch and the after-run, on the PI's word alone: `abort_s8_v1.sh` through the step
  runner, TERM to the group, 120 s; a kill only on a second word (note:120-124).

## 8. Terms (sitting 1's, req1:206-230, carried)

1. Each call its own call, in order. Nothing else on the box; on Runpod, the start's calls and the stop alone. No
   step runs twice under one name. Nothing is retried or worked around.
2. The address and port: only in `boxconn/s8_2.env` and `known_hosts_s8_2`'s host field, read by bx, `s8_count`
   and `s8_filt` alone; never printed, never in a message, a record or a committed file. get-pod output: status
   fields alone.
3. No marker word and not the interpreter's name in any argv, command or message.
4. On the laptop no interpreter and no model: bash, ssh, ssh-keygen, tar, shasum, jq, git reads (ls-files and
   cat-file; the bundle's three in its window), caffeinate, stat and df (names and figures, no times). No laptop
   model process to announce.
5. The staging folder shares item 8's folder's parent: that name in no argv or pattern of mine (D2's form for
   item 8's folder); the scripts hold it, and a test of its absence goes by a variable.
6. Messages to you, as sitting 1's (req1:225-229): the restart test's notice with its record; LAUNCH OK and the
   PID; the end-wait's end line; the chain's record; the stop record; and "the sitting ended, <END>". Every file
   I send is screened first by my screen form.
7. Departures: declared in each record, for the seat to class.

## 9. Predictions and durations

- The gate as sitting 1's (req1:235-238): PROBE OK; HOSTKEY DONE, equal to sitting 1's key or not, recorded, not
  a gate; STATE OK, PID 1's age that of a new container; HOOK OK; the four ids equal to the pins and PREFLIGHT
  OK; (i) exit=0 and its PASS line (51 files, 5 checkpoints); (ii) exit=0; IDENTICAL; COPYBACK OK, with RESTART
  TEST (i) PASS, (ii) IDENTICAL.
- The chain (note:367-399): pre PASS; the campaign exit 0, COMPLETE; the list of record 60 of 60 and the
  captures' 775 of 775; the copy clean; the chain's exit 0. About 15 h of wall time (L:423; note:352-355), and
  the lists' hashing of about 12.8 GB, which the set does not bound (note:356-358).
- The close: (a) 12 of 12; (b) 60 of 60 OK at both ends; flag 8's screen 0; the join EQUAL; (d) 775 of 775 OK at
  both ends, about 14 min (L:436-437).
- In all, at the projection: about 0.6 h to the launch, 15 h of chain and under 1 h of close before the commit
  window: about 17 h of the rental's 30 h. At the cap, about 27.5 h.

## 10. My calls since record 58998 of my transcript (the account)

From record 58998 (my close line on E2's account ran through 58997: "The calls after record 58997 go to the pod
session's next account") through record 60942, the listing that counts them, by my transcript (jq; the records by
awk NR; four read-only tools of mine, `campaign_s/acct_v1.sh`, `acct_writes_v1.sh`, `acct_ids_v1.sh` and
`acct_more_v1.sh`): 39 Reads, 65 Bash calls, 15 Writes and 23 Edits (my scratch and my memory files alone), three
messages to you, three tool-schema loads (SendMessage twice, get-gpu-type once), one Runpod call, 22 task-list
updates and seven wrap-ups. On Runpod the catalog read alone (60552, on your message's word; section 1): no pod
read, start, stop or other call. Nothing on a box; no git write; no removal; no interpreter; no model process.
- **The close line on E2 (records 58998-59203):** its file (`w1b/close_e2_v1.md`, one Edit), check script and
  message written; the check run twice (59047, 59073); my transcript by jq (59004, 59054); R:66-70 at `367f2dc`
  (59004) and the reports its entry cites (59113), by `git cat-file -p`; the message's sha256 filled by `sed -i`
  (59097); `w1b/cited_reports_v1.txt` by a redirect (59113); the send (59119) and its cmp (59133, EQUAL); memory
  notes.
- **After the send (records 59281-59457):** RESULTS.md and the five window reports at `542ae06`, RESULTS.md at
  `ac13e4b`, then HEAD and origin's main, by `git cat-file -p` and `--batch-check` with the refs on stdin (59283,
  59360, 59425); memory notes; wrap-ups.
- **The re-touch of 2026-12-20 (records 59480-59858):** declared in its line (`w1b/retouch_line_2026-12-20.txt`,
  sent at 59812, cmp EQUAL at 59819): the 12-18 re-touch's files read; its script and line written (59624,
  59716); the cap's stand-in test in `rt20test/` (59654); the harvest (59661); the run in the background
  (59677); the line's fill and one fix by `sed -i` (59776, 59794); memory notes.
- **Item 5 (records 59941-60942):**
  - Reads, whole or by line range: the seat's raw of 2026-12-20, the routing raw, the W9 request and report;
    req1 (twice whole, then 200-274); `w1b/request_start_v1.md` (1-60); `s8/step_s8_v1.sh`;
    `w1b/sitting_files_v1.sha256`; the re-touch line (twice); `chain_note_v2.md` and `chain_cmd_v2.txt` (whole,
    by the Read tool); LOCK-s.md (205-216, 414-443, 598-607); my copy tool; the draft (1-3, then whole), my
    screen and my question; my memory files.
  - Bash, reads: the refs, the raws' and the set's sha256s, lines and name tests (59996, 60043, 60303, 60559,
    60927); sitting 1's toolkit, templates, start asks and step files, for section 5b's findings, by grep, sed
    and name tests (60020, 60140, 60154, 60167, 60267, 60280, 60286, 60303, 60320, 60364); by jq over my
    transcript, my earlier commands (60068), the draft against its Write (60320), the question's cmp (60464,
    60471) and this account (60560-60942); the figures by awk (60559, 60866); my screen (60387, 60415, 60425,
    60927), which reads sitting 1's env file through `s8_count` alone (counts printed).
  - Bash, git (reads alone): `cat-file` (blob, `-p`, and `--batch-check` with the ids on stdin) (59996 and the
    screens); `ls-files --` on the two W9 raws' paths (60043, 60559).
  - Bash, writes: the set into `campaign_s/in/` by my copy tool (60093: 11 files, "COPY END: OK").
  - Writes and Edits: my copy tool; the draft (60182, then 60350 after a Read; five Edits); my screen (two
    Edits); my question; the four account tools; my memory notes (60486, 60503).
  - The question to you (60448; its cmp EQUAL); after your answer, the schema load and the catalog read (60537,
    60552).
- **For you and the seat to class:**
  (1) Seven Bash calls of the close line's (59004, 59047, 59054, 59073, 59097, 59113, 59133) held the user's name
      and my session's id plain in their command text (my transcript's and my scratch's paths). From 59283 on, no
      command of mine held either (by tool: `acct_ids_v1.sh`, over every call's input and result).
  (2) Two `cd`s, each into the repository, the shell's start folder, by `cd ~/Documents/code/jspace-lab || exit 1`
      (59004, 59113), then `git cat-file -p` there without `-C`.
  (3) 59113 printed seven files' modification days by `stat -f %Sm -t %F` (days, no clock time); 59760 compared
      files' days with 2026-12-20 and printed yes or NO.
  (4) Output holding the user's name, in no message: 60068 printed, from one of my earlier commands, a scratch
      path under another project folder of the app's, which my mask did not cover; 60690 cut a path of my
      transcript's folder before masking it (the form I keep: mask before any cut).
  (5) 60043 and 60559 ran `git ls-files` on the two W9 raws' paths alone, outside the excluded folders, without
      item 3's form.
  (6) Three calls refused or stopped before any write: 59538 by the app's safety check (a zsh-only expansion;
      declared in the re-touch line), sent again in plain syntax (59552); 60333 by the Write tool (the draft not
      yet read in that context), then a Read of three lines (60345) and the Write (60350); 60651 at a zsh error
      (an array subscript), with no output, then run as a bash script (`acct_writes_v1.sh`, 60668).
  (7) The app's own notices, not printed by my commands, hold my scratch's or tasks folder's path: the
      background notice (59677) and "this command modified a file you've read" (59097, 59776, 59794). The file
      tools' inputs hold the home path, by their form.
- After this list: the Edit that writes this section; the screen; the draft copied to this file's name
  (`campaign_s/request_campaign_v1.md`) and the cmp; the send and its cmp; my memory notes. They go in my next
  account.
