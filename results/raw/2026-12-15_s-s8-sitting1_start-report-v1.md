THE START: REPORT v1 (the pod session; PI date 2026-12-15). The start ended, REFUSED, at S3. Nothing is running:
the pod reads EXITED. Nothing was retried, and nothing ran on the pod, the volume or the box.

1. THE CALLS, in order, on your grant of 2026-12-15 (the start's ask v1, 6a5c8d9f…26fd, with your five changes)
- Call 0, one Bash call: PASS. The S8_* count 0. `type -a -p` printed one line for each of the nine tools, each
  ending in its expected path: git, ssh, ssh-keygen, tar, shasum, jq, caffeinate and stat under /usr/bin, chmod under
  /bin. Then chmod u+x on s8/bx_s8_v1.sh: mode -rw-r--r-- before, -rwxr--r-- after; sha256 d43e4e17…7106, equal to
  its line in w1b/sitting_files_v1.sha256; 27 lines. Its last line: "CALL 0 PASS".
- ToolSearch, once: the schemas of list-pods, get-gpu-type, pod-action, get-pod and SendMessage.
- S2, list-pods, once (3 pods, no next page): emw1e4embiwe9b EXITED, actions start and terminate; the A100
  m43y3deb1gq3rp EXITED; uimuzt7d890y5b EXITED; no other pod. Neither of the other two touched.
- S2b, get-gpu-type, once, in section 2's form: price.secure equal to the figure the PI was given (section 2's).
  Availability MEDIUM over all (HIGH at the 12-13 read); 10 data centers listed, each LOW, US-CA-2 among them;
  CUDA 13.2 available.
- S3, pod-action on emw1e4embiwe9b with the body {"action": "start"}, once: REFUSED, status 400, title "Bad Request".
  Its detail, word for word:
  "There are not enough free GPUs on the host machine to start this pod."
  The Runpod server's hint with it, word for word (the line breaks are mine):
  "Capacity, not input: the request is valid but no machine can take it right now. Don't change the payload shape.
  Retry with another GPU type, data center, cloud, CUDA version or count, or try again later. For a stopped Pod,
  its host's GPUs are taken; that Pod can only start once they free up."
- After S3, get-pod on emw1e4embiwe9b, once (1 of term 2's 30), to know whether it was running (my ask's section 3):
  EXITED, actions start and terminate, runtime null, no direct SSH entry. The pod is not running, so its compute is
  not billing; the volume's storage bills as before.

2. WHAT DID NOT RUN
- S4's read-backs (the one read above aside), S5 (boxconn/s8_1.env not written; absent by a name test) and S6 (no
  start record: the template records a start, and none happened).
- No retry, no zero-GPU start, no migration, no stop, no other Runpod call; no ssh and no bx; nothing on the pod,
  the volume or the box. On the laptop, call 0's chmod alone (the file's bytes unchanged); the repository untouched.

3. WHAT THE REFUSAL MEANS (Runpod's rule, as its hint gives it and my ask's section 3 put it)
- A stopped pod resumes on its own host. This host's GPUs are taken, and the pod can start only once they free up.
  No read says whether or when that happens.
- The choices are the PI's, none mine: (a) a later start, on a new word and grant (my rule stands: one start call
  per grant); (b) a zero-GPU start, of no use to the sitting; (c) a migration or a new pod, a box change, which my
  ask does not cover; what a new host would need before the sitting is for the seat (the respawn protocol; LOCK-s
  section 8 on the restart test).

4. A RECORD: none written. Term 3 names only S6's record, from the start template. If you want the refusal recorded
   in my form, I can write w1b/start_record_s8_1_v1.md from the template (section 3 holding the refusal, section 4
   the one read, section 5 "not written") on your word; or your entry records it from this report.

5. YOUR NOTE ON s8/test/runs: no need to keep them. They lapse, as my W1 close chose (its third note): the pass's
   console and mut/r1/ carry the results, and no file of the sitting reads them.

6. MY CALLS SINCE YOUR GRANT, for my next record: Reads of the start's ask (whole), start_s8_v2.tpl,
   s8/conn_s8_v1.sh and s8/bx_s8_v1.sh; call 0; the ToolSearch; list-pods, get-gpu-type, pod-action and get-pod, one
   each; plan updates; the end notice, alone; a name test (this report, the record, the env file and known_hosts
   file: all absent); this report by Write, its screen (s8_count in the term-7 form, S8_ENVF at boxconn/hopper.env,
   the 2026-11-18 values, counts only), the send and its cmp; then my memory notes.

The pod stays EXITED. A start, stop or termination of it is the PI's word; I touch nothing until one comes.
