THE POD STOP, 2026-12-30 (the campaign's sitting 3, PROPOSAL-s v0.2 section 8 step 11, under LOCK-s v1.1): pod
emw1e4embiwe9b, n's box of record, start 4, stopped with no further ask under the PI's message 5 once the close's
commit had landed. The pod session's record. Form: the pod session's kit, record/stop_s11_v3.tpl (sha256
cad528ad...73e7), in sitting 2's stop record's sections.

1. THE WORD. Message 5, the PI's words (LOCK-s.md at the commit the box ran, lines 1154-1155), verbatim: "Yes,
   auto-stop the pod after a clean copy-back. Put it on record". The grant's item that quotes them, verbatim:
   "For the stop, message 5 (PI date 2026-12-18; LOCK-s v1.1, lines 1154-1155): "Yes, auto-stop the pod after a clean
   copy-back. Put it on record"." (the coordinating session's grant of 2026-12-29, its item 1; its item 5: "The stop
   on my message that the close's commit has landed.").
   The PI's answer to the start's question covers this stop too (the start record, section 1).

2. THE CONDITIONS, as read (set v2's note, section 13, its item 8, which v3's section 6 keeps), each with its evidence
   by name:
   - chain.end with exit 0, 3 or 5 and the campaign's END line: "CHAIN s11 v3 END: pre PASS; campaign 0 COMPLETE;
     report 033ed9984752e2c37c02796a573c405613140265066c94fbbd754c4c9d770fd5; list 60 of 60; captures 775 of 775;
     copy clean; exit 0"; chain_v3.exit "exit 0"; the campaign's END line in chain_v3_out.txt (s11v3_s/back/, by the
     copy-back's read);
   - (a) read verified at both ends: "READ s11 v3: OK, 12 present of 12, 0 absent; the count 0"
     (s11v3_s/out/read_v3.txt);
   - (b) stage verified at both ends: "STAGE s11 v3: OK, 60 of 60 at both ends" (s11v3_s/out/stage_v3.txt);
   - (c) the screen at 0: "SCREEN s11 v3: 0" (s11v3_s/out/screen_v3.txt); the join's EQUAL: "JOIN s11 v3: EQUAL:
     COMPLETE; the report and identity.json at the campaign's own sha256s; 60 of the 60 names and 775 captures, each
     once, in C byte order; chain.end agrees" (s11v3_s/out/join_v3.txt);
   - (d) at COMPLETE or CAP, the captures verified at both ends (at a PAUSE, without it): "CAPTURES s11 v3: OK, 775
     of 775 in the staging folder; pass 1, 0 failed try(s)" (s11v3_s/out/captures_v3.txt); 775 of 775 OK in the copy
     on the box too;
   - the close's commit landed: the coordinating session's message naming it (its message of 2026-12-30, "The close
     of sitting 3 has landed on origin's main: commit 36dc62975245f66427724d5467309ee551465620.", with "its parent:
     a898db60de83f840dcae8090a80295bfdecddf7f"), then my check
     by tool: stop_conditions_s11_v3.sh, every condition held: the commit: 36dc62975245f66427724d5467309ee551465620,
     its one parent a898db6, on HEAD 36dc62975245f66427724d5467309ee551465620; origin/main
     36dc62975245f66427724d5467309ee551465620 holds it; its paths outside the blind folders: 18 (RESULTS.md changed,
     17 raws added); my 16 raws among them, byte for byte; the list of record: 60 line(s), 60 file(s) placed by the
     coordinating session's count. The store's files and the report are the coordinating session's gate's (its
     message: "the list of record's files the commit holds: 60 (of 60; the list at
     41d93f82da8e01dba91bb37a0ba572bd42014cbe1b028e3c198c2ee1ee14bf16)" and "The gate passed on tree e04808360904"),
     not opened here.
   Every condition held; anything else would have held the pod RUNNING, a block for the PI.

3. THE STOP: a get-pod read just before it: status RUNNING, GPU use 0%, uptime 59606 s. Then
   pod-action on emw1e4embiwe9b with the body {"action": "stop"}, the one write. Its response: status EXITED;
   actions start, terminate. No terminate, restart, start or update; no other pod read or touched (uimuzt7d890y5b and
   m43y3deb1gq3rp among them).

4. AFTER THE STOP: get-pod read-backs until EXITED.
   - The first, at once: status EXITED; actions start, terminate;
   - the last: status EXITED; actions start, terminate; runtime null (2 read-backs).
   Runpod's documented meaning of EXITED (lookup-concept "pod"): "The pod is stopped. Compute is released and the
   volume disk is kept."

5. WHAT STAYS, unchanged by the stop: the network volume at /workspace, nothing removed (CP18's cleanup and any
   termination each wait for their own word): what the chain's record gives in its section 12;
   /workspace/respawn_2026-12-29_r1; the models folder's determinism_base.json as the restart test's (ii) wrote it;
   and everything the volume held before this start. The container disk is cleared by a stop: the ~/.bashrc
   hook with it, so a later start restores it (hook_s8_v1.sh).

6. THE CONNECTION FILES: boxconn/s8_4.env and boxconn/known_hosts_s8_4 stay in the pod session's scratch, unchanged; a
   later start gets its own pair. They are re-touched within every four days, by explicit path, against the
   scratch's midnight cleanup.

7. DEPARTURES (WORKFLOW v2.0 section 4's four kinds alone): none.
