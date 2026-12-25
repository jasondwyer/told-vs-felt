THE POD START, 2026-12-24 (the campaign's sitting, PROPOSAL-s v0.2 section 8 step 11; LOCK-s v1.0 section 8): pod
emw1e4embiwe9b, n's box of record, started on the PI's word ("Start it"), sitting 2. The pod session's record.
Form: the pod session's kit, record/start_s11_v2.tpl (sha256 b3f3a1f4...23e3), in sitting 1's start record's sections.

1. THE WORD. The PI's answer, PI date 2026-12-24, relayed by the coordinating session with its grant of the start and
the sitting (calls S2 to 26 of the frozen call list, kit/sitting/sitting_calls_s11_v2.md, b554e595...af6e; filled
copy 20fde101...caf4, 104 lines), to its question, quoted here without its figure: "Shall I make and push the admits'
commit, have the pod session start pod emw1e4embiwe9b at [the figure] an hour and run the s campaign, then commit and
push its records and have the pod stopped? Answer "start it" or "not yet"."; its words, verbatim:
   "Start it"
   The hourly price was stated to the PI before the word, from a fresh Runpod read (the coordinating session's, read
   again by it on 2026-12-24, unchanged); the figure is not
   shown here (no figure in committed text). The sitting's five numbers, as the grant quotes them:
   - the end-wait's budget: 100800 s, one wait;
   - on its lapse: sitting 1's form: the BUDGET PASSED line to the coordinating session at once, nothing touched,
     then the PI's word (a new wait, or the abort);
   - the abort's wait: 120 s;
   - the rental: 30 h from the start; if the sitting's end is not in sight within it, a report to the coordinating
     session and an ask;
   - the stop: message 5's auto-stop, once the close's commit has landed.
   Message 5, the PI's words (L:428-429), as the grant quotes them (its section 1): "Yes, auto-stop the pod after a
   clean copy-back. Put it on record".

2. BEFORE THE START: one list-pods read through the Runpod MCP server (a read of Runpod's control plane; nothing ran on
   any box). States only:
   - emw1e4embiwe9b: status EXITED; actions start, terminate;
   - m43y3deb1gq3rp (the A100): status EXITED, not touched;
   - uimuzt7d890y5b: status EXITED, not touched;
   - other pods in the list: none (three pods in all; no next page).
   The price re-read before the start call, in the tries' form (one get-gpu-type read, the H100 80GB HBM3 on the
   secure cloud, availability HIGH over all and LOW in US-CA-2): equal to the figure the PI
   was given (the figure is not shown; a figure other than the PI's ends the start).

3. THE START: pod-action on emw1e4embiwe9b with the body {"action": "start"}, the one write. Its response: status
   RUNNING; actions stop, restart, terminate (try 1 of at most 48; the tries' log a14b68f0...58d3, 7 lines). No stop,
   terminate, restart or update; no other pod read or touched.

4. AFTER THE START: 1 fresh get-pod read(s). Each, by its fields:
   - read-back 1: status RUNNING; gpu NVIDIA H100 80GB HBM3, count 1; image
     runpod/pytorch:1.0.2-cu1281-torch280-ubuntu2404; one network mount,
     at /workspace (the volume; its id left out); data center US-CA-2; an SSH mapping present: yes;
   - read-back 2: none made; read-back 1 met the condition (RUNNING with an SSH mapping).
   The address, the ports, the volume's id, the env, the cost figure and every clock time in the reads are left out.

5. THE CONNECTION FILES, in the pod session's scratch (never copied, never committed):
   - boxconn/s8_2.env, written with the Write tool from read-back 1's address and port; its values never
     printed;
   - boxconn/known_hosts_s8_2, made by ssh at the first connect (accept-new: trust on first use); hostkey_s8_v1.sh's
     record of it: pending: the sitting's call 2
   - the address and port counted in this record: address 0, port 0 (0 expected).

6. DEPARTURES (WORKFLOW v2.0 section 4's four kinds alone): none.
