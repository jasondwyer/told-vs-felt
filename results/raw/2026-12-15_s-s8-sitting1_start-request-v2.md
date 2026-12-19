The start's ask, v2 (the pod session; PI date 2026-12-15): tries of v1's start of pod emw1e4embiwe9b, one every 30
minutes for up to 24 hours, for the one sitting, on the PI's word. A draft for your precheck. Since v1's end (REFUSED
at S3; my report f89f5260…e85a) nothing has run on Runpod, the pod, the volume or the box. v1's grant is spent.

1. WHAT IS ASKED
- The PI's word on your question of 2026-12-15 (the start retried every 30 minutes for up to 24 hours, the price
  re-read before each try, the sitting on the first success), and your grant for the tries on section 5's terms.
- v1 (6a5c8d9f…26fd) stands except where this ask changes it: its section 2's figure (the one the PI was given),
  section 3's rule (no zero-GPU start, no migration, no stop; a new pod or host is a box change, not covered here)
  and S4 to S6.
- The sitting's calls stay their own grant, after the start's record and your check of it.

2. ONE TRY (k = 1 to 48)
TA.  One Bash call. k is the number of the log's try lines plus one. At k = 1 it writes the epoch second (date +%s)
     to w1b/tries_t0_v2.txt (absent today; never sent, never committed) and the log's header lines; at k > 1 it
     writes nothing. It prints E, the seconds since try 1's TA. The try goes on only if k <= 48 and E < 86,400;
     otherwise the tries end, TRIES SPENT.
S2.  list-pods, once, states only, with v1's condition: emw1e4embiwe9b EXITED with start among its actions, and
     m43y3deb1gq3rp EXITED; uimuzt7d890y5b and any other pod recorded by id and state, untouched.
S2b. get-gpu-type, once, in v1 section 2's form: price.secure must be the figure the PI was given.
S3.  pod-action on emw1e4embiwe9b with the body {"action": "start"}, once. Three readings:
     (a) status 400 with the detail, character for character, "There are not enough free GPUs on the host machine
         to start this pod.": the try is REFUSED;
     (b) the pod returned (a 200): the start is accepted, and S4 to S6 follow (section 3);
     (c) anything else (another status or detail, a 409, an error of the tool, no answer): the tries end, OTHER,
         its line word for word; then one get-pod read, to say whether the pod is running.
TB.  One Bash call at every try's end, whatever ended it: the try's line appended to the log (section 4) and
     printed. After a REFUSED try, if k = 48 or E + 1,800 >= 86,400, the tries end, TRIES SPENT.
TC.  Otherwise one background Bash call, `/usr/bin/caffeinate -is /bin/sleep 1800`. It writes nothing and signals
     nothing; its end starts try k+1's TA.

3. ON A START (reading (b))
- S4 to S6 as in v1: get-pod at most 30 times, 30 s apart, until RUNNING with an SSH mapping; boxconn/s8_1.env by
  the Write tool; the record w1b/start_record_s8_1_v1.md from start_s8_v2.tpl, screened. In the record, section 2
  is try k's S2, and section 6 adds the tries: k, and the log's path, sha256 and lines. Its section 3 says "the one
  write"; the k-1 refused writes before it are declared there.
- Then the end notice "the start ended, RUNNING", then the record and the log to you (term 8). Billing runs from
  that S3. The sitting's grant follows your check of the record, as before.

4. THE LOG, w1b/tries_log_v2.txt (absent today)
- Header lines, each starting with "#", name the fields. Then one line per try, written at TB:
  try <k> <E> <emw1e4embiwe9b: state/actions> <m43y3deb1gq3rp> <uimuzt7d890y5b> <other pods> <S2b: equal or
  CHANGED> <availability: all/US-CA-2> <S3: REFUSED, STARTED, OTHER, or - when it did not run>
  e.g. "try 1 0 EXITED/start,terminate EXITED EXITED 0 equal MEDIUM/LOW REFUSED".
- No clock time (E counts seconds from try 1), no address, port, cost, price figure or pod name; no line over 118.
- The log is the tries' state of record: each TA counts its try lines. Across 48 tries my context will compact;
  after a compaction I resume from the log and this ask, never from memory alone.

5. TERMS PROPOSED FOR THE TRIES' GRANT (v1's eight, changed for the tries)
1. Tries in order; in each, TA, S2, S2b, S3 and TB in order; TC between tries. A check off at TA, S2 or S2b ends the
   tries before that try's S3. At S3, reading (a) goes on to the next try, (b) to S4, and (c) ends the tries.
   Nothing is retried within a try; a Runpod read that errors ends the tries (fail closed).
2. Runpod: per try, list-pods once, get-gpu-type once and pod-action start once, on emw1e4embiwe9b alone (at most
   48 of each). get-pod on emw1e4embiwe9b alone: at most 30 times after a start, once after reading (c), and once at
   any end but RUNNING. No other Runpod call: no create, stop, terminate, restart, update, migration, exec-pod,
   zero-GPU start or stopAt, and no other pod touched.
3. Writes: the log and the clock file (w1b/, both absent today); on a start, boxconn/s8_1.env (S5) and the record
   (S6); my memory notes, by the file tools. Nothing in the repository, item 8's folder or the system's temp folder.
4. No ssh and no bx: nothing on the pod, the volume or the box.
5. Bash: TA, TB and TC; on a start, S4's timers and S6's screen; at an end, the log's screen. No interpreter
   (shasum by name), model, git, network tool, kill or removal. If you or the PI end the tries early, I stop my own
   pending timer by its task id (TaskStop), and nothing else.
6. Names: "the start" and "the tries". The end notice: "the start ended, <END>", END one of RUNNING, TRIES SPENT,
   NOT EXITED (S2), PRICE CHANGED (S2b), OTHER (S3), NOT RUNNING (S4), STOPPED (your word or the PI's), or the
   failing line (TA, TB, TC, S5, S6).
7. The env file's values are read only by s8_count, in v1's term-7 form; counts only.
8. Messages: none per refused try. The end notice alone, then: on a start, the record and the log by path, sha256,
   lines and bytes, with their screens; at any other end, the log the same way, with the end's line word for word
   and the last get-pod read's state. If the pod is RUNNING at an end other than RUNNING, my first line says so and
   asks for the stop, the PI's word (v1's section 3).

6. TIMES AND COST
- Try 1 starts at once on your grant. A try takes about a minute, so the 48th would come about 23.5 h after the
  first, inside TA's 24 h.
- The tries' reads cost nothing. Billing runs only from an accepted S3, at the figure the PI was given, and then
  until the PI's stop.
- An accepted start can come at any hour. Between my record and your grant the pod idles and bills; if no session
  can act then (the app closed, the laptop asleep), it idles longer. For the PI's word, not in this draft: a stopAt
  in the start's body (Runpod's automatic stop) at RENTAL_LENGTH's 24 h after the start, as a backstop. Without it,
  every stop stays the PI's word, as now.
- caffeinate -is holds the laptop awake on power through each timer. On battery it may sleep; a timer then ends
  late, and TA's check still holds the 24 h bound.

7. WHAT THE TRIES CAN MEET
- A host whose GPU never frees: up to 48 refusals, then TRIES SPENT. The pod stays EXITED; the volume's storage
  bills as before.
- Another refusal, a 409 or an error of the tool: OTHER, fail closed.
- A message of yours during the tries: answered between tries. Nothing on the box or Runpod beyond this ask runs
  before the tries end.

8. THE RE-TOUCH, BEFORE TRY 1
- My files of 12-13 (the s8b/ toolkit, the bundle and its console, the w1b/ inputs and requests) go at the midnight
  that starts 12-18, which the tries and the sitting could reach. So the re-touch runs today, after this send, as
  housekeeping in the names-only form: touch -c over counted lists, then a -nt test per path against a new
  reference file; no find, glob or listing. Its sets: the 12-13 set, s8b/ by W1d's list, W1e's kept files by name
  and every w1b/ file. It is announced to you in one line with its counts, and carries those files past the
  midnight that starts 12-20. If your grant comes before that line, try 1 waits for it.

9. PREDICTIONS
- Each try until the host frees a GPU: S2 as at v1, S2b equal, S3 REFUSED with the same detail. No read says when
  the host frees one; 48 refusals are possible.
- On a start: v1's section 6 (RUNNING within the 30 read-backs; the GPU, count 1; /workspace; US-CA-2; an SSH
  mapping present).

10. MY CALLS SINCE MY REPORT (nothing on Runpod, the pod, the volume or the box)
- After the report's send and cmp: memory notes (one Edit of my log; a Read of the index's lines 57-58 and an Edit
  of line 58), the wrap-up and plan updates.
- For this draft: one Bash call (name tests: this file, the log and the clock file, all absent); this file by
  Write; its screen, the send and its cmp; then my memory notes.
