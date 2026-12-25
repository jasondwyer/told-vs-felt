THE POD STOP, 2026-12-24 (the campaign's sitting, PROPOSAL-s v0.2 section 8 step 11; LOCK-s v1.0 section 8): pod
emw1e4embiwe9b, n's box of record, sitting 2, stopped with no ask under the PI's message 5 once the close's commit had
landed. The pod session's record. Form: the pod session's kit, record/stop_s11_v2.tpl (sha256 f318b313...158c), in
sitting 1's stop record's sections.

1. THE WORD. Message 5, the PI's words (L:428-429), verbatim: "Yes, auto-stop the pod after a clean copy-back. Put it
   on record". The grant's item that quotes them, verbatim: "For the stop, message 5 (2026-12-18), quoted: "Yes,
   auto-stop the pod after a clean copy-back. Put it on record"." (the coordinating session's grant of 2026-12-24,
   its section THE PI'S WORD; its fifth number, EARLY_END_STOP: "message 5's auto-stop, once the close's commit has
   landed.").

2. THE CONDITIONS, as read (note:549-555; the seat's reading, sa:58), each with its evidence by name:
   - chain.end with exit 0, 3 or 5 and the campaign's END line: "CHAIN s11 v2 END: pre PASS; campaign 3 PAUSE; report
     664333629e4f3724d856cb7f04014431771a76ad4fc96b69bb863147a8d60ab3; list 6 of 60; captures 775 of 775; copy clean;
     exit 3"; chain_v2.exit "exit 3"; the campaign's END line in chain_v2_out.txt (campaign_s/back/, by the
     copy-back's read);
   - (a) read verified at both ends: "READ s11 v2: OK, 12 present of 12, 0 absent; the count 0"
     (campaign_s/out/read_v2.txt);
   - (b) stage verified at both ends: "STAGE s11 v2: OK, 6 of 6 at both ends" (campaign_s/out/stage_v2.txt);
   - (c) the screen at 0: "SCREEN s11 v2: 0" (campaign_s/out/screen_v2.txt); the join's EQUAL: "JOIN s11 v2: EQUAL:
     PAUSE; the report and identity.json at the campaign's own sha256s; 6 of the 60 names and 775 captures, each
     once, in C byte order; chain.end agrees" (campaign_s/out/join_v2.txt);
   - (d) at COMPLETE or CAP, captures verified at both ends (at a PAUSE, without it): the end is a PAUSE, so not
     asked for; the 775 arrays stay on the volume;
   - the close's commit landed: the coordinating session's message naming it (its message of 2026-12-24, "THE CLOSE'S
     COMMIT HAS LANDED: 7311dbcadfb81fd7ff840d4ee3f5912cd56079ec, one parent, 14973bf; pushed, and origin's main
     reads back at it."), then my check by tool before the stop: stop_conditions_v3.sh, every condition held: the
     commit's one parent is 14973bf, and HEAD and origin/main were both at it; outside the blind folders it holds 29
     paths (RESULTS.md changed, 28 raws added), my 16 raws among them, byte for byte, and the seat's block at
     d6d905f3...9f00. The 6 store files are the coordinating session's gate's (its message: the staged blobs equal
     the list's sha256s), not checked here.
   Every condition held; anything else would have held the pod RUNNING, a block for the PI.

3. THE STOP: a get-pod read just before it: status RUNNING, GPU use 0%, uptime 5444 s. Then pod-action on
   emw1e4embiwe9b with the body {"action": "stop"}, the one write. Its response: status EXITED; actions
   start, terminate. No terminate, restart, start or update; no other pod read or touched (uimuzt7d890y5b and
   m43y3deb1gq3rp among them).

4. AFTER THE STOP: get-pod read-backs until EXITED.
   - The first, at once: status EXITED; actions start, terminate;
   - the last: status EXITED; actions start, terminate; runtime null (2 read-backs).
   Runpod's documented meaning of EXITED (lookup-concept "pod"): "The pod is stopped. Compute is released and the
   volume disk is kept."

5. WHAT STAYS, unchanged by the stop: the network volume at /workspace, nothing removed (CP18's cleanup and any
   termination each wait for their own word): what the chain's record gives in its section 12, with the 775 arrays,
   the copy and the store there for the ruling; /workspace/respawn_2026-12-24_r1; the models folder's
   determinism_base.json as the restart test's (ii) wrote it; and everything the volume held before this sitting. The
   container disk is cleared by a stop: the ~/.bashrc hook with it, so a later start restores it (hook_s8_v1.sh).

6. THE CONNECTION FILES: boxconn/s8_2.env and boxconn/known_hosts_s8_2 stay in the pod session's scratch, unchanged; a
   later start gets its own pair. They are re-touched within every four days, by explicit path, against the
   scratch's midnight cleanup.

7. DEPARTURES (WORKFLOW v2.0 section 4's four kinds alone): one, of the first kind (a blind path named in an argv
   before VERDICTS), the pod session's: after the chain's record was sent, a trial of its stop-check script ran one
   git rev-parse <commit>:<path> with the first name of campaign_list.sha256 at 14973bf. The path does not exist at
   that commit: nothing was opened, hashed or printed. The step was removed (stop_conditions_v3.sh, the check of
   record, names no blind path), the coordinating session was told at once, and the close's entry declares it.
