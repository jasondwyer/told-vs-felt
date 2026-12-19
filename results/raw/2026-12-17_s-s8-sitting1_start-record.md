THE POD START, 2026-12-17 (sitting 1 of PROPOSAL-s steps 8 and 9, v0.2 §8; D4): pod emw1e4embiwe9b (jspace-olmo-n),
n's box of record, started on the PI's word (section 1). The pod session's record. Form: the pod session's W1b,
record/start_s8_v2.tpl (sha256 700a2af7…c5df); the 2026-11-25 stop record's sections, turned for a start.

1. THE WORD. The PI's answer, PI date 2026-12-17, relayed verbatim by the coordinating session with its grant of
   the tries (the start's ask v2, w1b/request_start_v2.md, 13385dbe…426c, on its terms 1 to 8), to its question
   of 2026-12-15, which it quotes as: should you start retrying the start of pod emw1e4embiwe9b every 30 minutes
   for up to 24 hours, and run the sitting as soon as a start succeeds? "Yes (optionally naming a safety-net stop
   time), or not now." The PI named no stop time: no stopAt in the start's body. The question followed the start's
   first word, "Yes clear to GO. Push whatever you have" (PI date 2026-12-15), whose one start call was refused at
   S3 (my report f89f5260…e85a); its words, verbatim:
   "Yes"
   The hourly price was stated to the PI before the word, from a fresh Runpod read (PI date 2026-12-13, the start's
   ask v1, section 2; re-read at try 1's S2b, equal); the figure is not
   shown here (no figure in committed text).
   The sitting's scope (the PI's routing of 2026-12-11, item 9; the block raw's section 5, item 2), verbatim: "one pod
   start on the PI's word, the hourly price stated to the PI first (R:173–175), covering the restart test, `site`,
   G-TIME-s, G-VER (s), the copy-back and the stop at its end, on the coordinating session's window; nothing else on
   the pod without the PI's word."

2. BEFORE THE START: one list-pods read through the Runpod MCP server (a read of Runpod's control plane; nothing ran
   on any box). States only:
   - emw1e4embiwe9b (jspace-olmo-n): status EXITED; actions start, terminate;
   - m43y3deb1gq3rp (the A100): status EXITED, not touched;
   - uimuzt7d890y5b: status EXITED, not touched;
   - other pods in the list: none (three pods in all; no next page).

3. THE START: pod-action on emw1e4embiwe9b with the body {"action": "start"}, the one write. Its response: status
   RUNNING; actions stop, restart, terminate. No stop, terminate, restart or update; no other pod read or touched.

4. AFTER THE START: 1 fresh get-pod read(s). Each, by its fields:
   - read-back 1: status RUNNING; gpu NVIDIA H100 80GB HBM3, count 1; image
     runpod/pytorch:1.0.2-cu1281-torch280-ubuntu2404; one network mount,
     at /workspace (the volume; its id left out); data center US-CA-2; an SSH mapping present: yes;
   - read-back 2: none made; read-back 1 met S4's condition (RUNNING with an SSH mapping), of at most 30.
   The address, the ports (the runtime's port list and the ssh block's entries), the volume's id, the env (one ssh
   public key), the cost figure and every clock time in the reads are left out, by the standing rules.

5. THE CONNECTION FILES, in the pod session's scratch (never copied, never committed):
   - boxconn/s8_1.env, written with the Write tool from read-back 1's address and port; its values never
     printed;
   - boxconn/known_hosts_s8_1, made by ssh at the first connect (accept-new: trust on first use); hostkey_s8_v1.sh's
     record of it: pending: the sitting's call 2
   - the address and port counted in this record: address 0, port 0 (0 expected).

6. DEPARTURES AND DECLARATIONS, for the seat to class:
   - the reads' fields are shown selectively (section 4's list), by the standing rules;
   - the tries (the ask v2, section 3): the start came at try 1 of at most 48. The log, w1b/tries_log_v2.txt:
     sha256 017a91bd…629e, 7 lines (6 header lines and try 1's line), 676 bytes; its screen: every count 0, and
     s8_count with S8_ENVF at boxconn/s8_1.env: address 0, port 0. It ran before this record was written, to give
     it the log's figures. The clock file, w1b/tries_t0_v2.txt, is never sent or committed;
   - section 2 is try 1's S2. Try 1's S2b, the catalog read in the ask v1's section 2 form, read price.secure
     equal to the figure the PI was given (not shown); availability HIGH over all; 11 data centers listed, each
     LOW, US-CA-2 among them; CUDA 13.2;
   - section 3's write is the tries' one write: k - 1 = 0 refused writes before it. The start's first grant (PI
     date 2026-12-15) made one start call, refused at S3 (400, "There are not enough free GPUs on the host machine
     to start this pod."; my report f89f5260…e85a). No Runpod write between that refusal and try 1's S3;
   - an observation, not adjudicated: the start's response and read-back 1 give the gpu block's memory and
     vcpuCount as 287 and 18, where try 1's S2 (the pod EXITED) gave 251 and 16; the gpu, count, image, mount,
     data center and pod id are unchanged. No read says whether the host machine is the same; the sitting's
     restart test is the gate (the block raw, section 2);
   - billing runs from section 3's write, at the figure the PI was given; no stopAt; every stop is the PI's word;
   - the template's form: a line longer than 118 characters, once filled, is broken at a word boundary, the
     template's words in order (section 2's first line too, 119 characters as the template has it); section 4's
     read-back 2 bullet reads "none made" (read-back 1 met S4's condition); section 1's route spans lines;
   - my calls after the coordinating session's grant of the tries: Reads of the ask v2, the ask v1 and this
     template; one ToolSearch (four Runpod schemas); Bash: TA, TB, the log's screen and this record's screen;
     Runpod: try 1's list-pods, get-gpu-type and pod-action start, then one get-pod (read-back 1); the Write
     tool: boxconn/s8_1.env (S5) and this record (S6); plan updates. No ssh and no bx: nothing on the pod, the
     volume or the box;
   - the scratch re-touch of PI date 2026-12-15 ran in the background with no cap line and no timer (declared in
     its line; checked inert by the coordinating session).
