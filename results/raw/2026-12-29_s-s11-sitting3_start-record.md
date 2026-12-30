THE POD START, 2026-12-29 (the campaign's sitting 3, PROPOSAL-s v0.2 section 8 step 11, under LOCK-s v1.1): pod
emw1e4embiwe9b, n's box of record, started on the PI's word ("Start the pod"), start 4. The pod session's record.
Form: the pod session's kit, record/start_s11_v3.tpl (sha256 ab32977a...822c), in sitting 2's start record's sections.

1. THE WORD. PI date 2026-12-29, typed in the pod session in answer to its question there; the coordinating session
   read both in that session's transcript and quotes them in its grant of the start and the sitting (the calls of the
   filled call list, b51318d4...2523, 187 lines); its words, verbatim:
   "Start the pod"
   The question it answers, its figure left out: "Start the H100 pod for sitting 3 at [the figure] an hour, with
   retries and the automatic stop?".
   It covers the start, its tries if no GPU is free (one every 30 minutes, for up to 24 hours), and the stop after a
   clean copy-back and the
   close's commit.
   The hourly price was stated to the PI before the word, from a fresh Runpod read (the pod session's catalog read of
   2026-12-29, before its question); the figure is not
   shown here (no figure in committed text). The sitting's numbers, as the grant quotes them:
   - the end-wait's budget: 122400 s, one wait, counted from the launch;
   - on its lapse: the BUDGET PASSED line to the coordinating session at once, nothing touched, then the PI's word (a
     new wait, or the abort);
   - the abort's wait: 120 s;
   - the rental: 38 h from the start; a report and an ask if no end is in sight within it.
   Message 5, the PI's words (LOCK-s.md at the commit the box runs, lines 1154-1155), as the grant quotes them
   (its item 1): "Yes, auto-stop the pod after a clean copy-back. Put it on record".

2. BEFORE THE START: one list-pods read through the Runpod MCP server (a read of Runpod's control plane; nothing ran
   on any box). States only:
   - emw1e4embiwe9b: status EXITED; actions start, terminate;
   - m43y3deb1gq3rp (the A100): status EXITED, not touched;
   - uimuzt7d890y5b: status EXITED, not touched;
   - other pods in the list: none (three pods in all; no next page). The read was made before the first try.
   The price re-read before the start call, in the tries' form (one get-gpu-type read before each try, the H100 80GB
   HBM3 on the secure cloud; before the accepted one, availability HIGH over all and LOW in US-CA-2): equal to the
   figure the PI
   was given (the figure is not shown; a figure other than the PI's ends the start).

3. THE START: pod-action on emw1e4embiwe9b with the body {"action": "start"}, the one write. Its response: status
   RUNNING; actions stop, restart, terminate. Calls refused before it: four (tries 1 to 4), each for want of a free
   GPU on the pod's host (status 400); try 5 was accepted. No stop, terminate,
   restart or update; no other pod read or touched.

4. AFTER THE START: 1 fresh get-pod read(s). Each, by its fields:
   - read-back 1: status RUNNING; gpu NVIDIA H100 80GB HBM3, count 1; image
     runpod/pytorch:1.0.2-cu1281-torch280-ubuntu2404; one network
     mount, at /workspace (the volume; its id left out); data center US-CA-2; an SSH mapping present: yes;
   - later read-backs: none made; read-back 1 met the condition (RUNNING with an SSH mapping).
   The address, the ports, the volume's id, the env, the cost figure and every clock time in the reads are left out.

5. THE CONNECTION FILES, in the pod session's scratch (never copied, never committed):
   - boxconn/s8_4.env, written with the Write tool from read-back 1's address and port; its values never
     printed;
   - boxconn/known_hosts_s8_4, not there yet: ssh makes it at the first connect, the sitting's call 1 (accept-new:
     trust on first use), and hostkey_s8_v3.sh's record of it stands in the restart record, section 2;
   - the address and port counted in this record: address 0, port 0 (0 expected).

6. DEPARTURES (WORKFLOW v2.0 section 4's four kinds alone): none.
