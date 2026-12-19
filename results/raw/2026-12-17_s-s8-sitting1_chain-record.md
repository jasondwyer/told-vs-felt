THE CHAIN, 2026-12-17 (sitting 1 of PROPOSAL-s steps 8 and 9, v0.2 §8; D4): step 8's chain on pod emw1e4embiwe9b,
n's box of record, after the restart test passed (w1b/restart_record_s8_1_v1.md, 63e3d27e…4dc3). The pod
session's record. Form: the pod session's
W1b, record/chain_s8_v1.tpl (sha256 fcd67bf3…fc7e). Each value as its step printed it; no clock time, no address or
port, no line of any record.

1. SYNC (the bundle window's bundle_s8_v1.sh; ship_s8_v1.sh 1 sync; sync_box_s8_v1.sh):
   - the bundle: sync/s8_sync_v1.bundle, 12158246 bytes, sha256
     1cc4e10d256b7ff0f4a07d669d457cd26e9f5899918132438557d326068ac83c on the laptop and
     1cc4e10d256b7ff0f4a07d669d457cd26e9f5899918132438557d326068ac83c on the box; it requires <BASE>
     78cd6eb4192e802475b8b7c78ac27e67068623c2 and holds
     refs/heads/main at MAIN 979b258542dc0143fc94824c71e39b0dd1172664, 36 commits after <BASE>;
   - the ship: "SHIP OK: sync: 1 file(s) in /workspace/nsite/sync-s8-v1, sha256 equal at both ends and to the pins";
   - the box: "SYNC OK: refs/bundles/s8-sync-v1 at MAIN 979b258542dc0143fc94824c71e39b0dd1172664, holding <MUST>; the
     checkout at <BOX> on main and clean, before and after"; refs/bundles/s8-sync-v1 at
     979b258542dc0143fc94824c71e39b0dd1172664; the checkout before: HEAD ad856f06cdbc58bc3c64bc4b23e47a2006c66cb0;
     refs/heads/main; status lines 0;
     after: HEAD ad856f06cdbc58bc3c64bc4b23e47a2006c66cb0; refs/heads/main; status lines 0.

2. COPY (make_copy_s8_v1.sh): "COPY OK: /workspace/nsite/copy-s8-8c68829 at <MUST>
   8c68829c834de607f7a93ba5eb5d9e4a4b3ee7f0, sparse in n's patterns, clean four ways, the three globs matching
   nothing, the index's flags 1914 and 0, the driver at its pins" (the driver scripts/s_sessions.py: blob
   253d7e4dc129aecce71bb8f4a4617e3e5b367599, sha256 8b99436d…f5d7)
   - /workspace available before 156744286208 and after 155663204352 bytes;
   - the index's flags under item 3's pathspec: 1914 tagged H, 0 others.

3. SET (ship_s8_v1.sh 1 set): the four files in /workspace/nsite/s8-set-v1/, sha256 equal at both ends and to
   the pins: chain_s8_v1.sh f3dc9007…7ce7, chain_manifest_v1.txt f9fc2877…b528, chain_hashes_v1.txt
   ec76ae7d…9af1 and chain_cmd_v1.txt e989c1dd…3b19 (as the ship printed them, first 8 … last 4).

4. LAUNCH (launch_s8_v1.sh):
   - the checks: interpreter jobs 0; s_sessions.py processes 0; GPU compute apps 0; GPU memory used 0 MiB; /tmp of
     type overlay; /tmp/s8-tmp-work-s8-v1 absent (test -e and test -L); available bytes /workspace 155639087104,
     /tmp 32195645440; out-s8-v1 and work-s8-v1 absent; the four set files at the sha256 of section 3 (printed
     whole); the tools (the wrapper's eleven, setsid, nohup and ps) each present; the interpreter an executable
     file; the copy's HEAD 8c68829c834de607f7a93ba5eb5d9e4a4b3ee7f0; the copy clean in the wrapper's form, the
     three globs matching nothing, the index's flags 1914 tagged H and 0 others; with env.sh, RUNPOD_POD_ID
     emw1e4embiwe9b;
   - out-s8-v1 made (no -p); the command file's sha256
     e989c1dd2a62165aa445b3b8b92826e4963a596e2f3fc61609c23472950a3b19 (the command itself is not shown);
   - PID 1002; "LAUNCH: PID 1002 alive at +3 s (kill -0)"; ps: pid 1002, group 1002, session 1002; PID 1's elapsed
     seconds 2175;
   - "LAUNCH OK: PID 1002 leads its own group and session".

5. END-WAIT (endwait_chain_s8_v1.sh 1 1002 72000; every 180 s; the PID alone):
   "ENDED: PID 1002 gone at check 4 (545 s)", after checks 1 to 3 ALIVE (2, 183 and 364 s)
   (4 checks, 0 without an answer).

6. AFTER-RUN (after_run_chain_s8_v1.sh 1002): "PID 1002: gone (kill -0)"; interpreter jobs 0; s_sessions.py
   processes 0; GPU compute apps 0; GPU memory used 0 MiB; "chain_v1.exit: exit 0"; chain_v1_out.txt: 31 lines;
   chain.end: present; test -e and test -L of /tmp/s8-tmp-work-s8-v1: exit 1 each; the copy in the wrapper's
   form: 0 status lines; the copy's three globs: each matches nothing; the copy's index flags under item 3's
   pathspec: 1914 tagged H, 0 others; "AFTER-RUN CLEAR: no interpreter job, no s_sessions.py process and no GPU
   compute app".

7. COPY-BACK by class (copyback_chain_s8_v1.sh 1 <mode>, each its own call):
   - read: 24 present and 0 absent of the 24 READ and SITE names, each present one OK by
     shasum -c; the screen (flag 8) 0 lines (0 of them the printer's withheld-line form); the address and port 0
     in each of the 22 copies counted (the report and the summary at count2); "COPYBACK read OK: 24 present of
     24, 0 absent; the screen 0; the count 0";
   - list: the list of record, copyback.sha256, gtime.end having come back (the kit raw's section 3): 9 lines
     (BLIND 7, READ 2),
     sha256 3c23669091bd1167be8e21802c8d842256fa078241be1cdc7827e977c7221b50 (equal to the copyback.sha256 that
     G-TIME-s's end line names);
   - mkdir8: "COPYBACK mkdir8 OK: s/ and s/gtime-v1/ made in ../jspace-lab-box.noindex/, each new, no -p", in the
     grant that names it, while the folder was empty;
   - blind: BLIND 7 of 7 OK by shasum -c, into item 8's folder, unopened;
   - join: "JOIN s8 v1: EQUAL: 9 names, each at one sha256 in both lists, the block equal to copyback.sha256 byte
     for byte" (exit 0);
   - count2: "COPYBACK count2 OK: 2 file(s) at the list's digests; address 0 and port 0 in each".

8. THE END LINES, verbatim:
   - chain.end: CHAIN s8 v1 END: pre PASS; site 0 site.end 35f4051707fc518e704fcce82bd4b43317174a097ec533c04bf5b7f85e241175; gtime 0 gtime.end b980ef512b6d68ef59b1a18508a3b38a80f92bc2b4931c5c81e083f7a95ce667; list 9 of 9; gver 0 gver.json 4f41aaf0f0903cf9bf7cd6042653196b8d32afa5a1fc741aab3d78493bdd34b1
   - chain_v1.exit: exit 0

9. WHAT STAYS on the box, nothing removed: s8-set-v1/, sync-s8-v1/ and refs/bundles/s8-sync-v1, the copy
   copy-s8-8c68829/, out-s8-v1/, and work-s8-v1/ with its VOLUME names (the capture arrays, never copied);
   the commands' TMPDIR, /tmp/s8-tmp-work-s8-v1, removed by the chain itself ("the commands' TMPDIR removed,
   empty") and absent at the after-run check; /workspace/respawn_2026-12-17_r1 and the hook's line, as the
   restart record's section 8 gives them. The list of record above (sha256
   3c23669091bd1167be8e21802c8d842256fa078241be1cdc7827e977c7221b50) is the pin of the volume's records.

10. DEPARTURES AND DECLARATIONS, for the seat to class:
   - the line-156 range (the coordinating session's precheck finding, carried by its grant of the sitting): my
     sitting request v1's line 156 says "W1b's 12 (seal lines 1-5 and 7-16)". The table holds seal lines 1-5,
     7-12 and 16; lines 13-15 (the entry drafts) are not in it, and no call reads them. The count is right; the
     range is not. No v2 of the request, as the coordinating session answered;
   - the request's section 9, its three items, as it gives them: (1) records 54541, 54590 and 54598 of my
     transcript ran grep -o -E with bounded windows (70, 150 and 100 characters) over jq's extract of my Bash
     commands, not over the file, and 54598 counted forms by a grep -o -E with an alternation over the same
     extract; each ended at once; 54541 and 54598 printed fragments of my own earlier commands, 54590 nothing.
     (2) 54551 printed my bundle-window command and one of the request's commands from my transcript (cut at
     300 characters), and 54638 listed my commands' first characters: both with the home path and my session's
     id unmasked; 54541's fragments held the start of my scratch root. Output only, in no message. (3) 54463
     read two scratch files' modes by stat -f %Sp (no time), and 54449 tested eight scripts by test -x;
   - my calls after record 54714 of my transcript, counted by jq through this section's listing: Bash 72, Edit
     48, Read 41, plan updates 29, Write 11, wrap-ups 10, SendMessage 10, ToolSearch 5; on Runpod, list-pods 2,
     get-gpu-type 2, pod-action 2 (the refused start of 2026-12-15 and the start of 2026-12-17) and get-pod 2.
     Where each span is declared: the request's own finishing calls (a line count, a Read of its last lines, the
     Edits of its section 9, its screen, its send at record 54807, the cmp and my memory notes) here, since its
     section 9 sent them to the start record, which did not carry them; the start of 2026-12-15 in my start
     report v1 (section 6); the ask v2's calls in its section 10; the re-touch in its line; the tries and the
     start in the start record (section 6) and my report v2 (section 4); calls 1 to 8 and 8r in the restart
     record (section 9); the rest in the next item;
   - my calls after 8r: Bash: the restart notice's screen and cmp, and a table lookup of the paths of calls 9 to
     21's scripts; calls 9 to 13 and 15 to 21, each its own call; the re-touch check before call 13 (a date, no
     clock time: the budget could not reach 2026-12-19, so no touch ran); one echo call announcing call 14, then
     call 14 in the background under caffeinate -is, end-waited on its own task alone; the launch notice's screen
     and cmp; the end-wait file's read after its count; the end notice's screen and cmp; this record's inputs
     (the two templates' and the bundle's hashes, the copy-back script's lines naming the end files, the list of
     record's hash, the end files' facts, the identifier's lines in site.log, site.err and gtime.log, and three
     jq listings of my transcript); this record's screen. Reads: the task outputs of 6b, 6d and 14, the copy-back
     script's lines 1-62, this template, chain_v1_out.txt and chain_files_v1.txt. Writes: the three notices and
     this record. SendMessage: the restart notice, the launch notice and call 14's end notice; one ToolSearch
     (SendMessage's schema). Edits: my memory notes. No ssh or bx outside the calls; nothing on Runpod;
   - the listings for this section printed every user-text line of my transcript holding "156" (ids masked
     before a cut at 400 characters), lines of older tracks among them, and my sends' first 60 characters:
     output only, in no message;
   - n's identifier at the first s load, which the restart record (section 7) left to this record: site.log's
     line 5, verbatim: "IDENTIFIER 8264f719efd347a9: s's backend identifier, the pin, before any weights load (R6's
     bridge to the characterization's 4ed3f2c70fe8afbf)"; its line 11: "LOAD 22870 ms; the loaded adapter's
     provenance hashes to 8264f719efd347a9, as before the load". site.log names it 4 times (two loads), gtime.log
     twice;
   - the chain's stages, from chain_v1_out.txt (31 lines, read whole): the manifest 41 of 41 OK; the self-test
     ALL PASS (440 of 440), 21 s; the hashes equal to the laptop's; site exit 0, 95 s, SITE PASS (a) (b) (c) (d);
     G-TIME-s exit 0, 324 s, END COMPLETE; the list 9 of 9; G-VER (s) exit 0, 20 s, PASS; the copy clean at the
     end; the commands' TMPDIR removed, empty. The chain ended between 364 s and 545 s after the launch;
   - item 8's folder: s/ and s/gtime-v1/ were absent before call 18, and each was made new there (the
     template's "while the folder was empty"). After call 19, no argv and no search pattern of mine named a
     record or the folder (D2); call 20 read only the READ copies;
   - verbatim step lines are quoted; the chain.end line (287 characters) stands whole on one line, over 118;
     other lines longer than 118 once filled are broken at a word boundary, the template's words in order; the
     end-wait's checks are added inside its fill.
