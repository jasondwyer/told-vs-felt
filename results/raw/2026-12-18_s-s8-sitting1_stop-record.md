THE POD STOP, 2026-12-18 (sitting 1 of PROPOSAL-s steps 8 and 9, v0.2 §8; D4): pod emw1e4embiwe9b (jspace-olmo-n),
n's box of record, stopped on the PI's word as relayed (the coordinating session's grant). The pod session's record.
Form: the pod session's W1b, record/stop_s8_v2.tpl (sha256 fbbc2a8b…b26c); the 2026-11-25 stop record's form.

1. THE WORD. The PI's word in the coordinating session's thread, PI date 2026-12-18, relayed whole by its grant of
   call 23 ("THE STOP GRANTED"), the PI's answer to its question, "Should the pod session stop pod emw1e4embiwe9b
   now?"; its words, verbatim:
   "Yes"
   The stop item, verbatim (my sitting request v1, lines 143 to 146): "23. The stop at the chain's end, on the PI's
   word (item 9; @@EARLY_END_STOP@@ for an early end): pod-action `{"action": "stop"}` on emw1e4embiwe9b and two
   get-pod read-backs, their status fields alone; its record from `s8b/record/stop_s8_v2.tpl` (fbbc2a8b…b26c; its
   lines 1 and 11 name the pod by its marker-word name), as `w1b/stop_record_s8_1_v1.md`, to you by path and
   sha256."

2. BEFORE THE STOP: one get-pod read through the Runpod MCP server (a read of Runpod's control plane; nothing ran on
   the box):
   - id emw1e4embiwe9b, name jspace-olmo-n; status RUNNING; actions stop, restart, terminate; locked false;
   - cloud SECURE, data center US-CA-2; gpu NVIDIA H100 80GB HBM3, count 1;
   - image runpod/pytorch:1.0.2-cu1281-torch280-ubuntu2404; container disk 30 GB; one network mount, at /workspace
     (the volume; its id left out);
   - the runtime: cpu util 0, gpu util 0, gpu memory util 0.
   Nothing ran on the box after the copy-back's verify: the pod session's last call to reach the box was call 19
   (blind), at record 56955 of its transcript (the copy-back script reaches the box in its read and blind modes
   alone); calls 20 and 21, the verify (join and count2), ran on the laptop alone; and no later command of the pod
   session ran bx or ssh (a jq scan of its Bash commands after call 21 finds the two words only in the search
   patterns of this record's own checks).

3. THE STOP: pod-action on emw1e4embiwe9b with the body {"action": "stop"}, the one write. Its response: status
   EXITED; actions start, terminate. No terminate, restart, start or update; no other pod read or touched
   (uimuzt7d890y5b and m43y3deb1gq3rp among them).

4. AFTER THE STOP: two fresh get-pod reads.
   - The first, at once: status EXITED; actions start, terminate; runtime null and the ssh block's direct entry
     null, as in the stop's response already; id, name, gpu, image, container disk, mount and data center as before.
   - The second, later: status EXITED; actions start, terminate; runtime null; the ssh block's direct
     entry null; the rest as before.
   Runpod's documented meaning of EXITED (lookup-concept "pod"): "The pod is stopped. Compute is released and the
   volume disk is kept."

5. WHAT STAYS, unchanged by the stop: the network volume at /workspace, nothing removed (CP18's cleanup and any
   termination each wait for their own word): in /workspace/nsite/, this sitting's s8-set-v1/, sync-s8-v1/ (with
   refs/bundles/s8-sync-v1 in the box checkout, HEAD ad856f0 at the sync), the copy copy-s8-8c68829/, out-s8-v1/ and
   work-s8-v1/ with its VOLUME names (the capture arrays, never copied); /workspace/respawn_2026-12-17_r1; every
   earlier stage's folders, as their records list them; the models, env.sh and the venv. The container disk is
   cleared by a stop (container-disk.what-survives): the ~/.bashrc hook with it, so a later start restores it
   (hook_s8_v1.sh). The volume's pin is the list of record (the by-name note): work-s8-v1/gtime/copyback.sha256,
   sha256 3c23669091bd1167be8e21802c8d842256fa078241be1cdc7827e977c7221b50, 9 lines.

6. THE CONNECTION FILES: boxconn/s8_1.env and boxconn/known_hosts_s8_1 stay in the pod session's scratch,
   unchanged; a later start gets its own pair (sitting 2). They are re-touched within every four days, by
   explicit path, against the scratch's midnight cleanup.

7. DEPARTURES AND DECLARATIONS, for the seat to class:
   - the reads' fields are shown selectively: the address and ports, the volume's id, the env (one ssh public key),
     the cost figure, and every clock time are left out, by the standing rules;
   - fields outside this form are not shown either; the ssh block's proxy entry (Runpod's proxy host, with a user
     name built on the pod's id) stayed filled in the three reads and the stop's response, and is left out with
     the address and ports;
   - the read before the stop (section 2) ran on the coordinating session's answer to the gap between call 23's
     text (two read-backs, after the stop) and this template, which my stop's ask named: its grant's item 2, "The
     gap, settled: the template's section 2 read is granted too.";
   - the cost field held the same figure in the three reads and in the stop's response, where Runpod's rule
     pod.cost-is-compute-only says it reads 0.0 when EXITED (as at 2026-11-25); the figure is not shown;
   - the stop's response already read runtime null and the ssh block's direct entry null (at 2026-11-25 both
     lagged to the second read-back); both read-backs read EXITED, the second as the grant's item 4 asks;
   - the second read-back came later, after this record's checks of the 2026-11-25 record's form, the request, the
     chain record and the copy-back script; no clock time is kept;
   - no read-guide or lookup-concept call at this stop: section 4's quote and section 5's rule name are this
     template's, from the 2026-11-25 stop's reads;
   - the read before the stop gave an uptime of 86645 s, past the sitting grant's RENTAL_LENGTH (24 h from the
     start); the sitting's end came well within it (COPIED BACK; the chain record and the stop's ask sent), so its
     "report and ask" did not arise; the stop then waited on the PI's word, as the request's term 2 gives;
   - section 1's quote of the stop item holds the request's own placeholder for an early end, verbatim: the one
     placeholder this record's screen counts;
   - the record names the pod by its marker-word name on its lines 1 and 17, the template's lines 1 and 11
     (section 1's quote moved the second down six lines); it goes to the coordinating session by path and sha256;
   - my calls after record 57041 of my transcript (the chain record's listing), counted by jq through this
     section's listing (record 58036): Bash 39, Read 17, Edit 13, plan updates 11, Write 5, SendMessage 4,
     wrap-ups 2, ToolSearch 1; on Runpod, get-pod 3 and pod-action 1 (this stop's). They hold the chain record's
     last fill, its screen, message, send and cmp; the stop's ask (its Write, screen, send and cmp) and the end
     notice (its send, and a check that it went once, exact); the re-touch of 2026-12-17 (its harvest, script,
     run under caffeinate -is, console read, line, screen, send and cmp, declared in its line); my memory notes;
     this template's pin, the four Runpod calls, the copy-back script's lines, the jq listings of my transcript
     for this record, and its copy and fills. After the listing: this section's Edits, two line breaks, the screen
     and verbatim checks, the path-and-hash message (its Write, screen, send and cmp) and my memory notes. No ssh
     or bx; nothing on the box;
   - lines longer than 118 once filled are broken at word boundaries, the template's words in order; so are two of
     the template's own lines, 9 and 38 (120 and 119 characters), here lines 15 and 54.
