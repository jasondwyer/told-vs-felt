THE POD STOP, 2026-12-28 (G-FID-s, the calibration run; the PI's routing of 2026-12-27, items 6 to 17, as that
evening's routing amends it): pod emw1e4embiwe9b, n's box of record, start 3, stopped with no ask under the PI's
message 5 once the close's commit had landed. The pod session's record. Form: the pod session's kit,
record/stop_gfid_v2.tpl (sha256 b5259de6...1d41), in sitting 2's stop record's sections.

1. THE WORD. Message 5, the PI's words (LOCK-s v1.0, lines 428-429), verbatim: "Yes, auto-stop the pod after a clean
   copy-back. Put it on record". The grant's item that quotes them, verbatim: "For the stop, message 5 (2026-12-18;
   LOCK-s v1.0, lines 428-429): "Yes, auto-stop the pod after a clean copy-back. Put it on record"." (the
   coordinating session's grant of 2026-12-28, its item 1; its item 5: "The stop on my message that the close's
   commit has landed."). The PI's answer of 2026-12-28, typed in the pod session ("Start the pod"), covers this stop
   too: the question it answered ended "and stop it when done?", and the list beside it gave the stop after a clean
   copy-back and the close's commit (the start record, section 1).

2. THE CONDITIONS, as read (the set's note, section 13, its item 8), each with its evidence by name:
   - chain.end with exit 0, 3 or 5 and the stage's END line: "CHAIN gfid v2 END: pre PASS; gfid 0 COMPLETE; list
     spread; report 5c08e1fc37a163cda7a05fb45b20767a4ee6f2d330a22380db92f35c91ad198c; tables
     71083f7a435ebc45037ffabdd04719189e6888a676affecb8cf2336a7a0d293a; stage
     c0c0ed81f7462d5a07eb370315991da509e248695d957c1d08ac7c936cd4af30; record 62 of 62; captures 775 of 775; copy
     clean; exit 0"; chain_gfid_v2.exit "exit 0"; the stage's END line in chain_gfid_v2_out.txt (gfid_s/back/, by the
     copy-back's read);
   - (a) read verified at both ends: "READ gfid v2: OK, 12 present of 12, 0 absent; the count 0"
     (gfid_s/out/read_v2.txt);
   - (b) stage verified at both ends: "STAGE gfid v2: OK, 62 of 62 at both ends" (gfid_s/out/stage_v2.txt);
   - (c) the screen at 0: "SCREEN gfid v2: 0" (gfid_s/out/screen_v2.txt); the join's EQUAL: "JOIN gfid v2: EQUAL:
     COMPLETE, list spread; the three outputs and identity.json at the stage's own sha256s; 62 of the 62 names and
     775 captures, each once, in C byte order; chain.end agrees" (gfid_s/out/join_v2.txt);
   - no captures' copy at any end (the seat's Q7, D2): the arrays stay on the volume, named by captures_list.sha256;
   - the close's commit landed: the coordinating session's message naming it (its message of 2026-12-28, "G-FID-s's
     close has landed and is pushed.", with "commit 86779dbdbbbc0640ed3973c6a414f22424a0b8a8, parent
     c97b879500ed97af977f1c150c8d6ddbd894c417, on origin/main"), then my check by tool: stop_conditions_gfid_v2.sh,
     every condition held: the commit: 86779dbdbbbc0640ed3973c6a414f22424a0b8a8, its one parent c97b879, on HEAD
     86779dbdbbbc0640ed3973c6a414f22424a0b8a8; origin/main 86779dbdbbbc0640ed3973c6a414f22424a0b8a8; its paths
     outside the blind folders: 19 (RESULTS.md changed, 17 raws added); the report at my copy's bytes; my 16 raws
     among them, byte for byte. The store's files are the coordinating session's gate's (its message: "19 open paths
     (RESULTS.md, the readable report, 17 raws) and 61 under the store" and "the placement 62 of 62"), not checked
     here.
   Every condition held; anything else would have held the pod RUNNING, a block for the PI.

3. THE STOP: a get-pod read just before it: status RUNNING, GPU use 0%, uptime 9852 s. Then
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
   /workspace/respawn_2026-12-28_r1; the models folder's determinism_base.json as the restart test's (ii) wrote it;
   and everything the volume held before this start. The container disk is cleared by a stop: the ~/.bashrc hook with
   it, so a later start restores it (hook_s8_v1.sh).

6. THE CONNECTION FILES: boxconn/s8_3.env and boxconn/known_hosts_s8_3 stay in the pod session's scratch, unchanged; a
   later start gets its own pair. They are re-touched within every four days, by explicit path, against the
   scratch's midnight cleanup.

7. DEPARTURES (WORKFLOW v2.0 section 4's four kinds alone): none.
