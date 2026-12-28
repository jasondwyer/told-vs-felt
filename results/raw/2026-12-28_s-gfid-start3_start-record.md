THE POD START, 2026-12-28 (G-FID-s, the calibration run; the PI's routing of 2026-12-27, items 6 to 17, as that
evening's routing amends it): pod emw1e4embiwe9b, n's box of record, started on the PI's word ("Start the pod"), start
3. The pod session's record. Form: the pod session's kit, record/start_gfid_v2.tpl (sha256 76e3a6b1...1776), in
sitting 2's start record's sections.

1. THE WORD. Two messages of the PI, PI date 2026-12-28. The first, relayed by the coordinating session with its
   grant of the start and the sitting (calls S2 to 25 of the filled call list, c6b25f91...e85a, 120 lines) and
   committed at c97b879 (results/raw/2026-12-28_working-paper-seat-read_pi-routing.md), came after its question,
   quoted here without its figure: "Do you want me to have the pod session start pod emw1e4embiwe9b at [the figure]
   an hour and run G-FID-s, then commit and push its records and have the pod stopped? If no GPU is free, it would
   try every 30 minutes for up to 24 hours. Answer "start it" or "not yet"."; the PI's words: "If you are waiting on
   my go ahead for anything ready to go with no blockers please proceed in parallel as long as it doesn't disrupt the
   current work ongoing". The start call made on it was refused by the pod session's own app (its auto mode) before
   it reached Runpod, and changed nothing. So the pod session asked the PI itself, its figure left out here: "Start
   pod emw1e4embiwe9b at [the figure] an hour for the G-FID-s run, and stop it when done?", with what a yes covers
   listed beside it (the start; the tries, if no GPU is free; the stop, after a clean copy-back and the close's
   commit). The second message is the PI's answer, typed in the pod session; its words, verbatim:
   "Start the pod"
   The hourly price was stated to the PI before the word, from a fresh Runpod read (the pod session's of 2026-12-28,
   given to the PI by the coordinating session and again in the pod session's question); the figure is not
   shown here (no figure in committed text). The list, and the sitting's numbers as the grant quotes them:
   - the list: spread, the list of record (the evening's routing, item 1), its file data/s/gfid/set/units_spread.json
     at sha256 0a12687d916d91cd20e17791401fed0b5198f24acd422b2bc738866abbd05bc1;
   - the end-wait's budget: 21600 s, one wait;
   - on its lapse: the BUDGET PASSED line to the coordinating session at once, nothing touched, then the PI's word (a
     new wait, or the abort);
   - the abort's wait: 120 s;
   - the rental: 9 h from the start; if the sitting's end is not in sight within it, a report to the coordinating
     session and an ask.
   Message 5, the PI's words (LOCK-s v1.0, lines 428-429), as the grant quotes them (its section 1): "Yes, auto-stop
   the pod after a clean copy-back. Put it on record".

2. BEFORE THE START: one list-pods read through the Runpod MCP server (a read of Runpod's control plane; nothing ran
   on any box). States only:
   - emw1e4embiwe9b: status EXITED; actions start, terminate;
   - m43y3deb1gq3rp (the A100): status EXITED, not touched;
   - uimuzt7d890y5b: status EXITED, not touched;
   - other pods in the list: none (three pods in all; no next page). This read and the price re-read were each made
     twice, before the refused call (section 1) and again before the accepted one, with the same result both times.
   The price re-read before the start call, in the tries' form (one get-gpu-type read, the H100 80GB HBM3 on the
   secure cloud, availability HIGH over all and LOW in US-CA-2): equal to the figure the PI
   was given (the figure is not shown; a figure other than the PI's ends the start).

3. THE START: pod-action on emw1e4embiwe9b with the body {"action": "start"}, the one write. Its response: status
   RUNNING; actions stop, restart, terminate (accepted at the first call that reached Runpod; no further try was
   needed). No stop, terminate, restart or update; no other pod read or touched.

4. AFTER THE START: 1 fresh get-pod read(s). Each, by its fields:
   - read-back 1: status RUNNING; gpu NVIDIA H100 80GB HBM3, count 1; image
     runpod/pytorch:1.0.2-cu1281-torch280-ubuntu2404; one network
     mount, at /workspace (the volume; its id left out); data center US-CA-2; an SSH mapping present: yes;
   - read-back 2: none made; read-back 1 met the condition (RUNNING with an SSH mapping).
   The address, the ports, the volume's id, the env, the cost figure and every clock time in the reads are left out.

5. THE CONNECTION FILES, in the pod session's scratch (never copied, never committed):
   - boxconn/s8_3.env, written with the Write tool from read-back 1's address and port; its values never
     printed;
   - boxconn/known_hosts_s8_3, made by ssh at the first connect (accept-new: trust on first use); hostkey_s8_v2.sh's
     record of it: bits 256, fingerprint SHA256:OxJOyWu/7yJLlkRPUXDVuEMSiNvuQfP+o24QfZ2NBkw, type (ED25519); equal to
     the 2026-11-18 key (known_hosts_hopper): no; equal to start 1's key (known_hosts_s8_1): no; equal to start 2's
     key (known_hosts_s8_2): no;
   - the address and port counted in this record: address 0, port 0 (0 expected).

6. DEPARTURES (WORKFLOW v2.0 section 4's four kinds alone): none.
