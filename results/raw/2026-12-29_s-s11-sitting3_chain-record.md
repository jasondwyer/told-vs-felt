THE CHAIN, 2026-12-30 (the campaign's sitting 3, PROPOSAL-s v0.2 section 8 step 11, under LOCK-s v1.1): the campaign's
chain v3 on pod emw1e4embiwe9b, n's box of record, start 4, from read 1 on a fresh store, after the restart test
passed (s11v3_s/run/restart_record_s11_v3.md, 13b6e81b...3904).
The pod session's record. Form: the pod session's kit, record/chain_s11_v3.tpl (sha256 e04ec156...5aad). Each value as
its step printed it, at its newest attempt (attempts after the first: none); no clock time, no address or
port, no line of any record. "The note" is launch set v3's; "v2's note", launch set v2's, whose sections 2, 3, 9 and
13 the note's section 6 keeps under v3's names.

1. SYNC (the bundle; ship_s11_v3.sh 4 sync; sync_box_s11_v3.sh):
   - the bundle: s8b/sync/s11_sync_v3.bundle, 2751529 bytes, sha256
     65834c3fe87bc9dca80a41400cd846eb97c97dac3d9456765c7693ea2009c76a on the laptop and
     65834c3fe87bc9dca80a41400cd846eb97c97dac3d9456765c7693ea2009c76a on the box; it requires <BASE>
     49441931263e846de118faf93704fc6f20e6ecb6 and holds
     refs/heads/main at MAIN 035726d0aaf65c52c2afb0e1da12758b7d901a48, 8 commits after <BASE>;
   - the ship: "SHIP OK: sync: 1 file(s) in /workspace/nsite/sync-s11-v3, sha256 equal at both ends and to the pins";
   - the box: "SYNC OK: refs/bundles/s11-sync-v3 at MAIN 035726d0aaf65c52c2afb0e1da12758b7d901a48, holding <MUST>;
     the checkout at <BOX> on main and clean, before and after"; refs/bundles/gfid-sync-v2 at
     49441931263e846de118faf93704fc6f20e6ecb6; refs/bundles/s11-sync-v3 at 035726d0aaf65c52c2afb0e1da12758b7d901a48;
     the
     checkout before: HEAD ad856f06cdbc58bc3c64bc4b23e47a2006c66cb0; refs/heads/main; status lines 0; after: HEAD
     ad856f06cdbc58bc3c64bc4b23e47a2006c66cb0; refs/heads/main; status lines 0.

2. COPY (make_copy_s11_v3.sh): "COPY OK: /workspace/nsite/copy-s11-035726d at <MUST>
   035726d0aaf65c52c2afb0e1da12758b7d901a48, sparse in n's patterns, clean four ways, the three globs matching
   nothing, the index's flags 2152 and 0, the driver at its pins, the store folder and the report absent"
   - /workspace available before 149783838720 and after 148690173952 bytes;
   - the index's flags under item 3's pathspec: 2152 tagged H, 0 others;
   - the store folder and the report: absent in the copy (test -e and test -L).

3. SET (ship_s11_v3.sh 4 set): the four files in /workspace/nsite/s11-set-v3/, sha256 equal at both ends and to the
   pins: chain_s11_v3.sh 967184db...ebe0, chain_manifest_v3.txt 1747c2b2...20c1, chain_hashes_v3.txt fcf460c1...7c7f,
   chain_cmd_v3.txt ec054bd3...0617.

4. PROBE (probe_s11_v3.sh; v2's note, section 3, and the note, section 6, its step-0 form asked on three open paths):
   git --version on the box: git version 2.43.0; run 1: exit 0, 0 line(s); run 2: exit 0, 1 line(s), "!!
   data/s/ckpt/stray.json";
   the step-0 form: data/s/gfid: 'tree'; scripts/s_sessions.py: 'blob'; data/s/no-such-name:
   'HEAD:data/s/no-such-name missing'; "PROBE OK: step 0's form answers tree, blob and missing as the wrapper waits
   for them; the end form: no line with the store and the report excluded; one line '!! data/s/ckpt/stray.json' with
   a stray; the probe's folder stays".
   The probe's folder stays (VOLUME), its OK record probe_ok_v3.txt where it passed.

5. PREFLIGHT (preflight_s11_v3.sh): the tools: the wrapper's twelve, setsid, nohup, ps, pgrep and nvidia-smi, each
   present; interpreter jobs: 0; s_sessions.py processes: 0; GPU compute apps: 0, nvidia-smi's exit 0; GPU memory
   used: 0 MiB; /tmp: type overlay; /tmp/s11-tmp-work-s11-v3: absent (test -e and test -L); available bytes:
   /workspace 147553517568, /tmp 32195645440; out-s11-v3 and work-s11-v3: absent; probe-s11-v3: present, its OK
   record in place; chain_s11_v3.sh: sha256 967184db3a5df1535a387aea211934574459bc8a48d86dde7d71c3757f8eebe0;
   chain_manifest_v3.txt: sha256 1747c2b2d2a09480a72e7b50a56159d06bff7501f01b76478bda52ab746c20c1;
   chain_hashes_v3.txt: sha256 fcf460c191b1770e353d1a82548509ea8077142eb971b8fc18a4450010717c7f; chain_cmd_v3.txt:
   sha256 ec054bd3c29835d425cb1ac573a515bae6d8a75ad07b66d98d83d037e33f0617; the interpreter: an executable file; the
   copy's HEAD: 035726d0aaf65c52c2afb0e1da12758b7d901a48; the store folder and the report: absent in the copy; the
   copy: clean in the wrapper's form; the three globs match nothing; the index's flags 2152 tagged H, 0 others; the
   driver: blob 523f65cd7927fa82a0f6b23dfd87a1d6c19a5bf6, sha256
   27b0c6a1bc575057929bd4d71883590b22604904035d9a7605c6b7e590468da7; the set's manifest in the copy: 44 of 44 lines
   OK; with env.sh: RUNPOD_POD_ID emw1e4embiwe9b; PID 1's elapsed seconds: 761; "PREFLIGHT OK: every check passed;
   nothing made".

6. LAUNCH (launch_s11_v3.sh):
   - the checks: out-s11-v3 and work-s11-v3: absent; s_sessions.py processes: 0; GPU compute apps: 0;
   - out-s11-v3 made (no -p); the command file's sha256
     ec054bd3c29835d425cb1ac573a515bae6d8a75ad07b66d98d83d037e33f0617 (the command itself is not shown);
   - PID 1094, written at once to probe-s11-v3/launch_pid_v3.txt; "LAUNCH: PID 1094 alive at +3 s (kill -0)"; ps: pid
     1094, group 1094, session 1094;
   - "LAUNCH OK: PID 1094 leads its own group and session".

7. END-WAIT (endwait_chain_s11_v3.sh 4 1094 <budget s> <n>; the grant's budget 122400 s; every
   180 s; the PID alone): wait 1, budget 122400 s: 175 checks, 0 without an answer, "ENDED: PID 1094 gone at check
   175 (31515 s)". The budget was not passed.

8. AFTER-RUN (after_run_s11_v3.sh 1094): PID 1094: gone (kill -0); interpreter jobs: 0; s_sessions.py processes: 0;
   GPU compute apps: 0; GPU memory used: 0 MiB; chain_v3.exit: exit 0; chain_v3_out.txt: 29 lines; chain.end:
   present; test -e /tmp/s11-tmp-work-s11-v3: exit 1; test -L /tmp/s11-tmp-work-s11-v3: exit 1; the copy in the
   wrapper's END form: 0 status line(s); the copy's index flags under item 3's pathspec: 2152 tagged H, 0 others;
   "AFTER-RUN CLEAR: no interpreter job, no s_sessions.py process and no GPU compute app".

9. THE CLOSE by mode (copyback_s11_v3.sh 4 <mode>, each its own call, each on its gates: read on the after-run's
   CLEAR, stage and screen on read's OK record, join on read's and stage's records and the screen's 0, count2 and
   captures on the join's EQUAL; v2's note, section 13).
   - (a) read: 12 present and 0 absent of the 12 READ names of the out and work folders
     (absent: none), each present one OK by shasum -c; the address and port 0;
   - (b) stage: the list of record 60 line(s), sha256
     41d93f82da8e01dba91bb37a0ba572bd42014cbe1b028e3c198c2ee1ee14bf16; "COPYBACK stage OK: the list of record's 60
     file(s) in the staging folder; 60 of 60 OK in the copy on the box, 60 of 60 OK here". The store's files are
     handled by the list alone and stay closed until s's VERDICTS;
   - (c) screen (flag 8's two counts on each file; the kit's own third on campaign.log): the screen of campaign.log:
     0 line(s) hold rel/TAU outside the masked form; 0 line(s) hold one of the five words followed by a number; 0
     line(s) in none of the stage's printed forms; the screen of campaign.err: 0 line(s) hold rel/TAU outside the
     masked form; 0 line(s) hold one of the five words followed by a number;
     "SCREEN 0: the screen and the count 0; campaign.log and campaign.err are READ"; join: "JOIN s11 v3: EQUAL:
     COMPLETE; the report and identity.json at the campaign's own sha256s; 60 of the 60 names and 775 captures, each
     once, in C byte order; chain.end agrees" (exit 0);
   - count2, the report alone: "COPYBACK count2 OK: the report at the list's digest in the staging folder and in
     back/; address 0 and port 0 in it";
   - (d) captures, in 25 parts of 31: the staging folder's disk: 328522551296 bytes available (df -k .); "COPYBACK
     captures OK: 775 of 775 OK in the copy on the box and, after the last part, 775 of 775 OK here, in the staging
     folder; pass 1, 0 failed try(s)"; the captures' list 775 line(s), sha256
     7e94d4702bdca95cc67f017eae88bb8a8f48a06b45836ce224ced987d640e8d3.

10. THE END LINES, verbatim:
   - chain.end: CHAIN s11 v3 END: pre PASS; campaign 0 COMPLETE; report 033ed9984752e2c37c02796a573c405613140265066c94fbbd754c4c9d770fd5; list 60 of 60; captures 775 of 775; copy clean; exit 0
   - chain_v3.exit: exit 0

11. THE PLACEMENT AND THE COMMIT (the coordinating session's, in its window): pending: the sitting's call 25.

12. WHAT STAYS on the box, nothing removed: s11-set-v3/, sync-s11-v3/ and refs/bundles/s11-sync-v3, the copy
   copy-s11-035726d/ with its store (the records and the arrays) and its report, probe-s11-v3/, out-s11-v3/ and
   work-s11-v3/; the commands' TMPDIR at the after-run check: test -e /tmp/s11-tmp-work-s11-v3: exit 1; test -L
   /tmp/s11-tmp-work-s11-v3: exit 1. The list of record (sha256
   41d93f82da8e01dba91bb37a0ba572bd42014cbe1b028e3c198c2ee1ee14bf16) and the captures' list (sha256
   7e94d4702bdca95cc67f017eae88bb8a8f48a06b45836ce224ced987d640e8d3) are the pins of the volume's files. Sitting 2's
   and G-FID-s's folders were not read, listed or
   touched.

13. DEPARTURES (WORKFLOW v2.0 section 4's four kinds alone): one, declared for the seat. What ran, on the laptop on
   2026-12-30 with HEAD at a898db6, while the close's raws were being named: `git ls-tree --name-only HEAD
   results/raw/`, its output into `head -n 0`. That folder also holds sealed units' raws, so the listing was wider
   than the rule allows. What printed: `head: illegal line count -- 0` alone; no name was shown or saved, and no file
   was opened. No other.
