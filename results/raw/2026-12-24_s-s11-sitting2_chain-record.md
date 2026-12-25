THE CHAIN, 2026-12-24 (the campaign's sitting, PROPOSAL-s v0.2 section 8 step 11; LOCK-s v1.0 section 8): the
campaign's chain v2 on pod emw1e4embiwe9b, n's box of record, sitting 2, after the restart test passed
(campaign_s/run/restart_record_s11_v1.md, 06f78221...6e54).
The pod session's record. Form: the pod session's kit, record/chain_s11_v2.tpl (sha256 4fd4f2c8...9c8a). Each value
as its
step printed it; no clock time, no address or port, no line of any record.

1. SYNC (the bundle; ship_s11_v2.sh 2 sync; sync_box_s11_v2.sh):
   - the bundle: s8b/sync/s11_sync_v2.bundle, 802038 bytes, sha256
     42135c2efccb402e4baf78e013469f4899f42d8a3a7d7a5218b2d7d036c9b4d5 on the laptop and
     42135c2efccb402e4baf78e013469f4899f42d8a3a7d7a5218b2d7d036c9b4d5 on the box; it requires <BASE>
     979b258542dc0143fc94824c71e39b0dd1172664 and holds
     refs/heads/main at MAIN 1c6487c78c79c5e82fae437f5d83434f189acb32, 7 commits after <BASE>;
   - the ship: "SHIP OK: sync: 1 file(s) in /workspace/nsite/sync-s11-v2, sha256 equal at both ends and to the pins";
   - the box: "SYNC OK: refs/bundles/s11-sync-v2 at MAIN 1c6487c78c79c5e82fae437f5d83434f189acb32, holding <MUST>;
     the checkout at <BOX> on main and clean, before and after"; refs/bundles/s8-sync-v1 at
     979b258542dc0143fc94824c71e39b0dd1172664; refs/bundles/s11-sync-v2 at 1c6487c78c79c5e82fae437f5d83434f189acb32;
     the
     checkout before: HEAD ad856f06cdbc58bc3c64bc4b23e47a2006c66cb0; refs/heads/main; status lines 0; after: HEAD
     ad856f06cdbc58bc3c64bc4b23e47a2006c66cb0; refs/heads/main; status lines 0.

2. COPY (make_copy_s11_v2.sh): "COPY OK: /workspace/nsite/copy-s11-1c6487c at <MUST>
   1c6487c78c79c5e82fae437f5d83434f189acb32, sparse in n's patterns, clean four ways, the three globs matching
   nothing, the index's flags 2017 and 0, the driver at its pins, the store folder and the report absent"
   - /workspace available before 155565686784 and after 154624065536 bytes;
   - the index's flags under item 3's pathspec: 2017 tagged H, 0 others;
   - the store folder and the report: absent in the copy (test -e and test -L).

3. SET (ship_s11_v2.sh 2 set): the four files in /workspace/nsite/s11-set-v2/, sha256 equal at both ends and to the
   pins: chain_s11_v2.sh 9aab6774...568a, chain_manifest_v2.txt 9a225996...4b8a, chain_hashes_v2.txt ec76ae7d...9af1,
   chain_cmd_v2.txt ec94f745...8be9.

4. PROBE (probe_s11_v2.sh; note:93-103): git --version on the box: git version 2.43.0; run 1: exit 0, 0 line(s); run
   2:
   exit 0, 1 line(s), "!! data/s/ckpt/stray.json"; "PROBE OK: the end form on the box's git: no line with the store
   and the report excluded; one line '!! data/s/ckpt/stray.json' with a stray; the probe's folder stays". The probe's
   folder stays (VOLUME), its OK record probe_ok_v2.txt where it passed.

5. PREFLIGHT (preflight_s11_v2.sh): interpreter jobs: 0; s_sessions.py processes: 0; GPU compute apps: 0; GPU memory
   used: 0 MiB; /tmp: type overlay; /tmp/s11-tmp-work-s11-v2: absent (test -e and test -L); available bytes:
   /workspace 153344802816, /tmp 32195645440; out-s11-v2 and work-s11-v2: absent; probe-s11-v2: present, its OK
   record in place; chain_s11_v2.sh: sha256 9aab6774fbe3d17d8c776c4c625eec41f2c0ecb235fb9571302630ed7e21568a;
   chain_manifest_v2.txt: sha256 9a2259962d5de14c2aa6a47920a338ade64c82a6f3ec71ef3e04bb89a2cc4b8a;
   chain_hashes_v2.txt: sha256 ec76ae7df6900531e9d18f56bfda60a917809395e22276080c6bd0e30cfa9af1; chain_cmd_v2.txt:
   sha256 ec94f745169d53a5dce5b4e4ab28e40194f63a93f81edf24d88b16f3bc7a8be9; the tools: the wrapper's twelve, setsid,
   nohup and ps, each present; the interpreter: an executable file; the copy's HEAD:
   1c6487c78c79c5e82fae437f5d83434f189acb32; the store folder and the report: absent in the copy; the copy: clean in
   the wrapper's form; the three globs match nothing; the index's flags 2017 tagged H, 0 others; the driver: blob
   253d7e4dc129aecce71bb8f4a4617e3e5b367599, sha256 8b99436dc0f50149bc4fb7065b4bde5fd0a414e9e5899097691a7770be75f5d7;
   with env.sh: RUNPOD_POD_ID emw1e4embiwe9b; PID 1's elapsed seconds: 939; "PREFLIGHT OK: every check passed;
   nothing made".

6. LAUNCH (launch_s11_v2.sh):
   - the checks: out-s11-v2 and work-s11-v2: absent; s_sessions.py processes: 0; GPU compute apps: 0;
   - out-s11-v2 made (no -p); the command file's sha256
     ec94f745169d53a5dce5b4e4ab28e40194f63a93f81edf24d88b16f3bc7a8be9 (the command itself is not shown);
   - PID 1081; "LAUNCH: PID 1081 alive at +3 s (kill -0)"; ps: pid 1081, group 1081, session 1081;
   - "LAUNCH OK: PID 1081 leads its own group and session".

7. END-WAIT (endwait_chain_s11_v2.sh 2 1081 100800 1; every 180 s; the PID alone): "ENDED: PID 1081 gone at check 5
   (725 s)"
   (5 checks, 0 without an answer). The budget was not passed.

8. AFTER-RUN (after_run_s11_v2.sh 1081): PID 1081: gone (kill -0); interpreter jobs: 0; s_sessions.py processes: 0;
   GPU compute apps: 0; GPU memory used: 0 MiB; chain_v2.exit: exit 3; chain_v2_out.txt: 29 lines; chain.end:
   present; test -e /tmp/s11-tmp-work-s11-v2: exit 1; test -L /tmp/s11-tmp-work-s11-v2: exit 1; the copy in the
   wrapper's END form: 0 status line(s); the copy's index flags under item 3's pathspec: 2017 tagged H, 0 others;
   "AFTER-RUN CLEAR: no interpreter job, no s_sessions.py process and no GPU compute app".

9. THE CLOSE by mode (copyback_s11_v2.sh 2 <mode>, each its own call, each on its gates: read on the after-run's
   CLEAR, stage and screen on read's OK record, join on read's and stage's records and the screen's 0; note:504-523).
   The verify at both ends in (b) and (d) is the design the seat's read of 2026-12-21 accepted (its flag 5), which the
   PI's routing of 2026-12-23 keeps as given.
   - (a) read: 12 present and 0 absent of the 12 READ names of the out and work folders
     (absent: none), each present one OK by shasum -c; the address and port 0;
   - (b) stage: the list of record 6 line(s), sha256
     bf2c1bb7acce150a3dbc9af409b67fd81d9808268417dfa6ebe7197684fe70b3; "COPYBACK stage OK: the list of record's 6
     file(s) in the staging folder; 6 of 6 OK in the copy on the box, 6 of 6 OK here";
   - (c) screen: the screen of campaign.log: 0 line(s) hold rel/TAU outside the masked form; 0 line(s) hold one of
     the five words followed by a number; the screen of campaign.err: 0 line(s) hold rel/TAU outside the masked form;
     0 line(s) hold one of the five words followed by a number; "SCREEN 0: the screen and the count 0; campaign.log
     and campaign.err are READ"; join: "JOIN s11 v2: EQUAL: PAUSE; the report and identity.json at the campaign's own
     sha256s; 6 of the 60 names and 775 captures, each once, in C byte order; chain.end agrees" (exit 0);
   - count2: "COPYBACK count2 OK: the report at the list's digest in the staging folder and in back/campaign.json;
     address 0 and port 0 in it";
   - (d) captures: the floor not read; not run (or why not: the end is a PAUSE: the arrays stay on the volume).

10. THE END LINES, verbatim:
   - chain.end: CHAIN s11 v2 END: pre PASS; campaign 3 PAUSE; report 664333629e4f3724d856cb7f04014431771a76ad4fc96b69bb863147a8d60ab3; list 6 of 60; captures 775 of 775; copy clean; exit 3
   - chain_v2.exit: exit 3

11. THE PLACEMENT AND THE COMMIT (the coordinating session's, in its window): pending: the sitting's call 25.

12. WHAT STAYS on the box, nothing removed: s11-set-v2/, sync-s11-v2/ and refs/bundles/s11-sync-v2, the copy
   copy-s11-1c6487c/ with its store and report, probe-s11-v2/, out-s11-v2/, and work-s11-v2/; the commands' TMPDIR at
   the after-run check: test -e /tmp/s11-tmp-work-s11-v2: exit 1; test -L /tmp/s11-tmp-work-s11-v2: exit 1. The
   list of record above (sha256 bf2c1bb7acce150a3dbc9af409b67fd81d9808268417dfa6ebe7197684fe70b3) and the captures'
   list (sha256 f3ef4a2c95925faa5ceaa2e5faeeab4e60c9eaf18772751d61519a52a6251a8d) are the pins of the
   volume's files.

13. DEPARTURES (WORKFLOW v2.0 section 4's four kinds alone): none.
