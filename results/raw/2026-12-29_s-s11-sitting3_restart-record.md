THE RESTART TEST, 2026-12-29 (the campaign's sitting 3, PROPOSAL-s v0.2 section 8 step 11, under LOCK-s v1.1): the
respawn and the restart test on pod emw1e4embiwe9b, n's box of record, start 4, the sitting's gate (set v2's note,
section 3, which v3's section 6 keeps: "the restart test is the sitting's gate"), as run by the pod session on the
sitting's grant (the coordinating session's message of 2026-12-29, its file at sha256 3bb37879...7f0b, and the PI's
"Start the pod", typed in the pod session):
the probe, the state check, the hook and the preflight, respawn (i) INTEGRITY and (ii) BACKEND in
/workspace/respawn_2026-12-29_r1, the byte-identity test, and the copy-back. A restart passes with
(i) 51/51, (ii) exit 0 and the artifact byte-identical to the committed data/olmo/determinism_base_h100-sxm.json; that
keeps the backend. Anything but (i) PASS and (ii) IDENTICAL is an incident (stop, touch nothing, escalate), and the
line is not launched (the same section). No pod address or port in this file (each step's out and err counted 0);
the network volume's host and id are never read. No look was taken while (i) or (ii) ran: each end-wait was on the PID
alone. Form: the pod session's kit, record/respawn_s11_v3.tpl (sha256 d357c4b5...bc4a), in sitting 2's restart
record's
sections; the step names carry start 4's suffix (s8/out/ holds the earlier starts'). Each value is as its step's
newest attempt printed it; attempts after the first: none.

RESULT: PASS ((i) exit=0 with its PASS line, 51 of 51 files over 5 checkpoints; (ii) exit=0, the artifact IDENTICAL
to the committed copy).

1. FILES. W1's toolkit in the pod session's scratch s8/, each script's sha256 printed by the step wrapper before it
   ran (step_s8_v3.sh 206ff981...655b; bx_s8_v3.sh 3dc23274...0970; conn_s8_v3.sh 3dd86fe1...43d5):
   - the box scripts, fed on stdin: probe_s8_v1.sh cb809460...42d5; state_s8_v1.sh a735e79c...d028; hook_s8_v1.sh
     f217e42e...30c1; preflight_s8_v1.sh fb318b2b...0628; respawn_i_s8_v1.sh 10f1a3c9...e136; endwait_s8_v1.sh
     4fe86143...bce9; respawn_ii_s8_v1.sh c09fef02...ad56; ident_s8_v1.sh d50947f8...04a1;
   - the laptop scripts: hostkey_s8_v3.sh 949016a8...6a5d; copyback_respawn_s8_v3.sh 2d92f1f0...80b0;
   - each equal to its line in the sitting's table (sitting_files_s11_v3.sha256, 39 lines, each OK by shasum -c
     before the start).

2. THE BOX, BEFORE (each step: stdout verbatim in s8/out/<step>_out.txt, its stderr in <step>_err.txt):
   - probe-4 (probe_s8_v1.sh): the interpreter 3.12.3; torch 2.8.0+cu128 | built for CUDA 12.8; probe exit=0; driver
     595.112.07, CUDA 13.2; one NVIDIA H100 80GB HBM3; remapped rows 0 correctable, 0 uncorrectable -- "PROBE OK: the
     probe exited 0; cuda available; one device" (exit 0)
   - hostkey (hostkey_s8_v3.sh 4, the laptop): bits 256, fingerprint
     SHA256:KhROMOtR4AsXTbn8Ys+q84Gw8K5MEGbuoy5LYo/6IQM, type (ED25519); equal to the 2026-11-18 key
     (known_hosts_hopper): no; equal to start 1's key (known_hosts_s8_1): no; equal to start 2's key
     (known_hosts_s8_2): no; equal to start 3's key (known_hosts_s8_3): no
   - state-4 (state_s8_v1.sh respawn_2026-12-29_r1): the pod: the container's own RUNPOD_POD_ID and env.sh's are both
     emw1e4embiwe9b; the container: PID 1's elapsed time 52 s; GPU: no interpreter job, no compute app, memory used 0
     MiB; mounts: /tmp of type overlay (local); /workspace of type nfs4 (the network volume); the respawn folder:
     /workspace/respawn_2026-12-29_r1 absent (test ! -e and test ! -L) -- "STATE OK: the same pod in both forms, the
     box idle, /tmp local and /workspace the network volume, the folder name free" (exit 0)
   - hook-4 (hook_s8_v1.sh): (absent before restore) then "103:source /workspace/env.sh"; an interactive shell:
     pod=emw1e4embiwe9b cublas=:4096:8 -- "HOOK OK: the line once in the bashrc; an interactive shell sources env.sh"
     (exit 0)
   - preflight-4 (preflight_s8_v1.sh, the four blob ids 66174d4087d6de67f229b41c2f487a362a71cf72,
     db80f1f47fea3471ecb9fbcc779b1f96b5a8d11e, e086b7b200ecf2b02a048eb3606737d2f7460e4a,
     ba65a8601d6fb65e32dd83746a17b05bcd6ed840, taken as at sitting 2's call 5):
     interpreter jobs: 0; GPU compute apps: 0; pod=emw1e4embiwe9b cublas=:4096:8; env.sh sha16 f5174faa745eca6e;
     bashrc hook lines: 1; NVIDIA H100 80GB HBM3, 595.112.07, 0 MiB, 81559 MiB, 0 %; box HEAD
     ad856f06cdbc58bc3c64bc4b23e47a2006c66cb0, branch: main, status lines (the bare form): 0; refs/bundles/n-site16
     78cd6eb4192e802475b8b7c78ac27e67068623c2; the four ids equal at the box checkout's HEAD; the artifact before
     (ii) at 1dd9199f...d3c1; the volume: 140G available of 466G -- "PREFLIGHT OK: every check above holds" (exit 0)

3. RESPAWN (i) INTEGRITY (respawn-i-4: respawn_i_s8_v1.sh respawn_2026-12-29_r1): "LAUNCHED (i): PID 421, folder
   /workspace/respawn_2026-12-29_r1". The end-wait (endwait-i-4:
   endwait_s8_v1.sh wait 421 respawn_2026-12-29_r1 i): "ENDED (PID 421 gone)"; integrity.exit: exit=0.

4. RESPAWN (ii) BACKEND (respawn-ii-4: respawn_ii_s8_v1.sh respawn_2026-12-29_r1): "before:
   1dd9199fb58c2d8e3f4a1830cd2d8345ae0db77e2d8629fe410288ed9955d3c1"; "LAUNCHED (ii): PID 474, folder
   /workspace/respawn_2026-12-29_r1". The
   end-wait (endwait-ii-4: endwait_s8_v1.sh wait 474 respawn_2026-12-29_r1 ii): "ENDED (PID 474 gone)";
   determinism.exit: exit=0.

5. THE BYTE-IDENTITY TEST (ident-4: ident_s8_v1.sh 1dd9199fb58c2d8e3f4a1830cd2d8345ae0db77e2d8629fe410288ed9955d3c1):
   the artifact: /workspace/models/determinism_base.json, 2819 bytes, sha256
   1dd9199fb58c2d8e3f4a1830cd2d8345ae0db77e2d8629fe410288ed9955d3c1
   sha256: equal to the expected 1dd9199fb58c2d8e3f4a1830cd2d8345ae0db77e2d8629fe410288ed9955d3c1
   cmp against the checkout's data/olmo/determinism_base_h100-sxm.json: equal
   -- "IDENTICAL" (exit 0)

6. COPIED BACK by copyback_respawn_s8_v3.sh (2d92f1f0...80b0) into s8/box_respawn_2026-12-29_r1/, by explicit name,
   each file's sha256
   equal at the box and here:
   identical 39eca68c0e4f7e4d6939d32e75671feef9ed48e8182c10df59dec245d88b4d35 integrity.txt
   identical 19eaf43821a7660ec323a87c8457bf74823beb296c39f5e01aa8a683aa50f061 integrity.exit
   identical 3881a50c921158c09cd2e36131492d27a2dc7c73b311523cd2e19b6f205bcab9 determinism.txt
   identical 19eaf43821a7660ec323a87c8457bf74823beb296c39f5e01aa8a683aa50f061 determinism.exit
   identical 1dd9199fb58c2d8e3f4a1830cd2d8345ae0db77e2d8629fe410288ed9955d3c1 determinism_base.new.json
   -- "COPYBACK OK: five files back, identical at both ends; the RESTART TEST lines above hold" (exit 0)

7. THE RESTART TEST'S FIVE CHECKS (each value from the output named):
   - the pod id: emw1e4embiwe9b (state-4: the container's own RUNPOD_POD_ID and env.sh's), against emw1e4embiwe9b;
   - (i): exit=0; its PASS line present; ok lines 51 of the manifest's 51 over 5 entries (the copy-back);
   - n's entry (its key matched exactly by a bracketed pattern): ok lines 22 of its n_files 22;
     files_aggregate_sha256 36f05404dc39ec1759e711f560dc41dcb155f10c0230b671ded9b597fc830fdb, against its pin
     36f05404dc39ec1759e711f560dc41dcb155f10c0230b671ded9b597fc830fdb (the copy-back, from the manifest's blob
     66174d4087d6de67f229b41c2f487a362a71cf72);
   - (ii): exit=0; the artifact's sha256 1dd9199fb58c2d8e3f4a1830cd2d8345ae0db77e2d8629fe410288ed9955d3c1; cmp
     against the checkout's committed copy equal
     (ident-4: IDENTICAL); so the identifier is 4ed3f2c70fe8afbf by byte identity; the copy's provenance block,
     verbatim (jq -c): {"adapter":"olmo-hf","path":"/workspace/models/base","dtype":"bfloat16","backend":"torch/cuda","device":"cuda","gpu":"NVIDIA H100 80GB HBM3","cuda":"12.8","capability":[9,0],"deterministic":true,"cublas_workspace_config":":4096:8","seed":20260818,"choice_window_declared":8192,"n_layers":64,"library_versions":{"torch":"2.8.0+cu128","transformers":"5.15.0","accelerate":"1.14.0","safetensors":"0.8.0","huggingface_hub":"1.28.0","numpy":"2.1.2"},"python":"3.12.3"}
   - THE GATE: PASS ((i) PASS and (ii) IDENTICAL: the sitting goes on to call 9; anything else: an incident,
     nothing further started). LOCK-s v1.1's section 8, of the ledger's (90): "a restart under the respawn protocol's
     two PASSes is one session", so sitting 3 runs on G-FID-s's pod session.

8. LEFT ON THE BOX, nothing removed: /workspace/respawn_2026-12-29_r1 (integrity.txt, integrity.exit, determinism.txt,
   determinism.exit, determinism_base.before.json, determinism_base.new.json); the models folder's
   determinism_base.json as (ii) wrote it; the hook's line in /root/.bashrc (on the container disk).

9. DEPARTURES (WORKFLOW v2.0 section 4's four kinds alone): none.
