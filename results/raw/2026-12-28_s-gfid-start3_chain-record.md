THE CHAIN, 2026-12-28 (G-FID-s, the calibration run; the PI's routing of 2026-12-27, items 6 to 17, as that evening's
routing amends it): the chain gfid v2 on pod emw1e4embiwe9b, n's box of record, start 3, after the restart test passed
(gfid_s/run/restart_record_gfid_v2.md, e84e1f8d...bbfa), on the list spread.
The pod session's record. Form: the pod session's kit, record/chain_gfid_v2.tpl (sha256 b21f3100...789e). Each value
as its step printed it; no clock time, no address or port, no line of any record.

1. SYNC (the bundle; ship_gfid_v2.sh 3 sync; sync_box_gfid_v2.sh):
   - the bundle: s8b/sync/gfid_sync_v2.bundle, 1309496 bytes, sha256
     fa1e5033d7b757e3f8c477d1c832c2412762f4b5e6b51db7c4a127d7c6838026 on the laptop and
     fa1e5033d7b757e3f8c477d1c832c2412762f4b5e6b51db7c4a127d7c6838026 on the box; it requires <BASE>
     1c6487c78c79c5e82fae437f5d83434f189acb32 and holds refs/heads/main at MAIN
     49441931263e846de118faf93704fc6f20e6ecb6, 10 commits after <BASE>;
   - the ship: "SHIP OK: sync: 1 file(s) in /workspace/nsite/sync-gfid-v2, sha256 equal at both ends and to the pins";
   - the box: "SYNC OK: refs/bundles/gfid-sync-v2 at MAIN 49441931263e846de118faf93704fc6f20e6ecb6, holding <MUST>;
     the checkout at <BOX> on main and clean, before and after"; refs/bundles/s11-sync-v2 at
     1c6487c78c79c5e82fae437f5d83434f189acb32; refs/bundles/gfid-sync-v2 at 49441931263e846de118faf93704fc6f20e6ecb6;
     the checkout before: HEAD ad856f06cdbc58bc3c64bc4b23e47a2006c66cb0; refs/heads/main; status lines 0; after: HEAD
     ad856f06cdbc58bc3c64bc4b23e47a2006c66cb0; refs/heads/main; status lines 0.

2. COPY (make_copy_gfid_v2.sh): "COPY OK: /workspace/nsite/copy-gfid-4944193 at <MUST>
   49441931263e846de118faf93704fc6f20e6ecb6, sparse in n's patterns, clean four ways, the three globs matching
   nothing, the index's flags 2098 and 0, the driver at its pins, the store folder and the report absent"
   - /workspace available before 153337462784 and after 152346558464 bytes;
   - the index's flags under item 3's pathspec: 2098 tagged H, 0 others;
   - the store folder and the report: absent in the copy (test -e and test -L).

3. SET (ship_gfid_v2.sh 3 set spread): the four files in /workspace/nsite/gfid-set-v2/, sha256 equal at both ends
   and to the pins: chain_gfid_v2.sh a5030d30...9769, chain_manifest_gfid_v2.txt 6b99bea7...2d72,
   chain_hashes_gfid_v2.txt 6b78cc57...aca9, chain_cmd_gfid_spread_v2.txt 7f6227c6...cd12.

4. PROBE (probe_gfid_v2.sh; the note, section 3): git --version on the box: git version 2.43.0; run 1: exit 0, 0
   line(s); run 2: exit 0, 1 line(s), "!! data/s/gfid/stray.json"; "PROBE OK: the end form on the box's git: no line
   with the store and the report excluded; one line '!! data/s/gfid/stray.json' with a stray; the probe's folder
   stays". The probe's folder stays (VOLUME), its OK record probe_ok_v2.txt where it passed.

5. PREFLIGHT (preflight_gfid_v2.sh spread): the list: spread; interpreter jobs: 0; s_sessions.py processes: 0; GPU
   compute apps: 0; GPU memory used: 0 MiB; /tmp: type overlay; /tmp/gfid-tmp-work-gfid-v2: absent (test -e and test
   -L); available bytes: /workspace 151124967424, /tmp 32195645440; out-gfid-v2 and work-gfid-v2: absent;
   probe-gfid-v2: present, its OK record in place; chain_gfid_v2.sh: sha256
   a5030d30128861ee98b2e757f01f8031f3bf1ef5acded56593803dd789e89769; chain_manifest_gfid_v2.txt: sha256
   6b99bea749270b064ad9e4ab9fe4f0fbebe56f2d1eb552cea57b60dc14fe2d72; chain_hashes_gfid_v2.txt: sha256
   6b78cc57497f568881b1e9e29f907904f2a55e2a3933c7b0f3bba5da7f67aca9; chain_cmd_gfid_spread_v2.txt: sha256
   7f6227c648372a8829fce666d293ad01bbefb3b70d410c38646de4a103e5cd12; the tools: the wrapper's twelve, setsid, nohup
   and ps, each present; the interpreter: an executable file; the copy's HEAD:
   49441931263e846de118faf93704fc6f20e6ecb6; the store folder and the report: absent in the copy; the copy: clean in
   the wrapper's form; the three globs match nothing; the index's flags 2098 tagged H, 0 others; the driver: blob
   1249a77a0dd079ab24f791b55274581816b5d98a, sha256 52e918f9713b8b83540a5b85362171f8a671c312a0578c2d991ac9b1ba72160c;
   data/s/gfid/set/units_spread.json: sha256 0a12687d916d91cd20e17791401fed0b5198f24acd422b2bc738866abbd05bc1; with
   env.sh: RUNPOD_POD_ID emw1e4embiwe9b; PID 1's elapsed seconds: 977; "PREFLIGHT OK: every check passed; nothing
   made".

6. LAUNCH (launch_gfid_v2.sh spread):
   - the checks: out-gfid-v2 and work-gfid-v2: absent; s_sessions.py processes: 0; GPU compute apps: 0;
   - out-gfid-v2 made (no -p); the command file's sha256
     7f6227c648372a8829fce666d293ad01bbefb3b70d410c38646de4a103e5cd12 (the command itself is not shown);
   - PID 1082; "LAUNCH: PID 1082 alive at +3 s (kill -0)"; ps: pid 1082, group 1082, session 1082;
   - "LAUNCH OK: PID 1082 leads its own group and session".

7. END-WAIT (endwait_chain_gfid_v2.sh 3 1082 21600 1; every 180 s; the PID alone): "ENDED: PID 1082 gone at check 44
   (7790 s)" (44 checks, 0 without an answer). The budget was not passed.

8. AFTER-RUN (after_run_gfid_v2.sh 1082): PID 1082: gone (kill -0); interpreter jobs: 0; s_sessions.py processes: 0;
   GPU compute apps: 0; GPU memory used: 0 MiB; chain_gfid_v2.exit: exit 0; chain_gfid_v2_out.txt: 29 lines;
   chain.end: present; test -e /tmp/gfid-tmp-work-gfid-v2: exit 1; test -L /tmp/gfid-tmp-work-gfid-v2: exit 1; the
   copy in the wrapper's END form: 0 status line(s); the copy's index flags under item 3's pathspec: 2098 tagged H, 0
   others; "AFTER-RUN CLEAR: no interpreter job, no s_sessions.py process and no GPU compute app".

9. THE CLOSE by mode (copyback_gfid_v2.sh 3 <mode>, each its own call, each on its gates: read on the after-run's
   CLEAR, stage and screen on read's OK record, join on read's and stage's records and the screen's 0; the note,
   section 13). The verify at both ends in (b) is sitting 2's.
   - (a) read: 12 present and 0 absent of the 12 READ names of the out and work folders (absent: none), each present
     one OK by shasum -c; the address and port 0;
   - (b) stage: the list of record 62 line(s), sha256
     0e5c485e28a3b96c6ffea87815999b4a134fa7905b1d100f6012dc7dfe55f6bf; "COPYBACK stage OK: the list of record's 62
     file(s) in the staging folder; 62 of 62 OK in the copy on the box, 62 of 62 OK here". The stage's two blind
     outputs (its tables and its own stage report) are in the store with the records, in the staging folder by name,
     size and sha256 alone, closed until s's VERDICTS;
   - (c) screen (flag 8's two counts on each file; the kit's own third on gfid.log): the screen of gfid.log: 0
     line(s) hold rel/TAU outside the masked form; 0 line(s) hold one of the five words followed by a number; 0
     line(s) in none of the stage's printed forms; the screen of gfid.err: 0 line(s) hold rel/TAU outside the masked
     form; 0 line(s) hold one of the five words followed by a number;
     "SCREEN 0: the screen and the count 0; gfid.log and gfid.err are READ"; join: "JOIN gfid v2: EQUAL: COMPLETE,
     list spread; the three outputs and identity.json at the stage's own sha256s; 62 of the 62 names and 775
     captures, each once, in C byte order; chain.end agrees" (exit 0);
   - count2, the report alone (the one readable output): "COPYBACK count2 OK: the report at the list's digest in the
     staging folder and in back/; address 0 and port 0 in it";
   - the captures: not copied, at any end (the seat's Q7, D2); they stay on the volume, named by captures_list.sha256
     (775 line(s), sha256 7203bedbcd6d89cd57e3322b1b2624f65d9045ff5ececfd244d463c9b043db24).

10. THE END LINES, verbatim:
   - chain.end: CHAIN gfid v2 END: pre PASS; gfid 0 COMPLETE; list spread; report 5c08e1fc37a163cda7a05fb45b20767a4ee6f2d330a22380db92f35c91ad198c; tables 71083f7a435ebc45037ffabdd04719189e6888a676affecb8cf2336a7a0d293a; stage c0c0ed81f7462d5a07eb370315991da509e248695d957c1d08ac7c936cd4af30; record 62 of 62; captures 775 of 775; copy clean; exit 0
   - chain_gfid_v2.exit: exit 0

11. THE PLACEMENT AND THE COMMIT (the coordinating session's, in its window): pending: the sitting's call 24.

12. WHAT STAYS on the box, nothing removed: gfid-set-v2/, sync-gfid-v2/ and refs/bundles/gfid-sync-v2, the copy
   copy-gfid-4944193/ with its store (the records, the arrays and the two blind outputs) and its report,
   probe-gfid-v2/, out-gfid-v2/ and work-gfid-v2/; the commands' TMPDIR at the after-run check: test -e
   /tmp/gfid-tmp-work-gfid-v2: exit 1; test -L /tmp/gfid-tmp-work-gfid-v2: exit 1. The list of record above (sha256
   0e5c485e28a3b96c6ffea87815999b4a134fa7905b1d100f6012dc7dfe55f6bf) and the captures' list are the pins of the
   volume's files. Sitting 2's folders were not read, listed or touched.

13. DEPARTURES (WORKFLOW v2.0 section 4's four kinds alone): none in the sitting; the pod session's two commands of
   2026-12-27, before the sitting, that held the store folder's name are declared in the package's entry (RESULTS.md
   at 4944193, its item "Declared (WORKFLOW §4)", which counts "the pod session two").
