# s step 11 — v1.0's campaign records set aside before LOCK-s v1.1's commit: the window's report (Code)

*Code (the coordinating session), PI date 2026-12-29. The window of the request beside this raw
(`2026-12-29_s-lock-v1_1-aside_request.md`, `c62f08ca…aa10`), run by the coordinating session on the PI's word on
v1.1's commit (`results/raw/2026-12-29_s-lock-v1_1-draft-3-read_pi-routing.md`, `f866aeeb…04bf`). Two commands, each
run once, model-free, on the laptop; written before the commit that holds it.*

## 1. `aside`: the outcome, whole

```text
ASIDE BLOB 1 of 6 100644 ca6730dd52b4eac770a56e797553c01c9a256a45
ASIDE BLOB 2 of 6 100644 f4a17893ae7bc11d85d9d624f0c4e742f35f9854
ASIDE BLOB 3 of 6 100644 70fbbe1654313a2e0e270f5fb0f82a38ba96c6c9
ASIDE BLOB 4 of 6 100644 cb6fab8bc8a2dcd6e74090d0eb8128ccdc522f25
ASIDE BLOB 5 of 6 100644 23d83066913289f6d790f4c06c47993d457d3929
ASIDE BLOB 6 of 6 100644 acc7df9e1dc5b61ce32212bee4727d35976cea92
ASIDE 6 of 6 EQUAL to the list of record (sha256 bf2c1bb7acce150a3dbc9af409b67fd81d9808268417dfa6ebe7197684fe70b3):
  moved in the index, blob ids and modes kept, and in the working tree; nothing committed
```

Exit 0; on stderr, nothing. The end line is printed on one line; here it is wrapped, its words unchanged. By the
request's §5: v1.0's store and report stand under their archive names in the index and in the working tree, each file
at the list of record's sha256, modes and blob ids kept.

## 2. Step 0 of launch set v3: the outcome

```text
STEP0 4 of 4 as the lines require: the campaign's two paths missing, the archive's a tree and a blob
```

Exit 0. The wrapper's own lines, run on a throwaway commit of the index as `aside` left it. The commit this raw goes
in has that index's closed paths: its other files are open ones.

## 3. The commands as run

```text
<python> -I -B scripts/s_sessions.py aside
<bash> step0_run.sh <chain_s11_v3.src.sh> <the repository> <a new scratch folder>
```

`<python>` is the project's interpreter, the venv every s self-test ran on (jlens-qwen36's); the first ran from the
repository's root. The second's folder was new, in Code's scratch outside the repository, and was deleted after.

## 4. HEAD and the code at the run

```text
HEAD 5fe8627, before and after both; tracked open files changed or staged: 0 before
27b0c6a1bc575057929bd4d71883590b22604904035d9a7605c6b7e590468da7  scripts/s_sessions.py
fc524e8c8893acd4e5bb17a45f1e07caa03675fe1eab249823a1a59a89229ee9  chain_s11_v3.src.sh (set v3, version 4; scratch)
ea3dd6e1c2eea965813299ba23351c733f9c1d922b495ac9c16b4bfbdc82bc1a  step0_run.sh (scratch)
```

`aside` itself refuses unless the driver is HEAD's bytes and v1.0's list of record is committed at HEAD.

## 5. Nothing else

Code named no closed path in any command. No closed file was opened, listed or hashed but by `aside`'s own code, and
nothing of one was printed. No other command ran in the window before the commit's own steps.
