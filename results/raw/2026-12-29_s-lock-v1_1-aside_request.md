# s step 11 — v1.0's campaign records set aside before LOCK-s v1.1's commit: the window's request (Code)

*Code (the coordinating session), PI date 2026-12-29. The window of LOCK-s v1.1 §6 and §13, on the PI's word on v1.1's
commit (`results/raw/2026-12-29_s-lock-v1_1-draft-3-read_pi-routing.md`, sha256 `f866aeeb…04bf`), the seat's ruling of
2026-12-26, §4.4 (`c1897765…c85f`), its note of 2026-12-28 under Q4 (f) (`50e163eb…90c0`) and its answers of
2026-12-29 (`0b473666…9aaa`). Model-free, on the laptop. The first command reads and moves blind data, under WORKFLOW
v2.0 §3.2's exception for the stage's own code; so does the second, which the seat's Q1 of 2026-12-29 puts there.*

## 1. The commands

In the repository, HEAD = `5fe8627`, nothing staged and no tracked file changed, each once, in this order:

1. From its root, with the interpreter every s self-test ran on (jlens-qwen36's):

   ```text
   <python> -I -B scripts/s_sessions.py aside
   ```

   Its folder names and its list's name are the driver's own constants (`ASIDE_STORE`, `ASIDE_REPORT`,
   s_sessions.py:149–150; `V10_LIST_REL`, :147): no path is typed.
2. Step 0 of launch set v3, on a throwaway commit of the index as the first command left it, in a scratch repository
   that reads this one's objects:

   ```text
   step0_run.sh <chain_s11_v3.src.sh> <the repository> <a new scratch folder>
   ```

   It takes lines 59–64 and 213–218 of the set's file (version 4's, `fc524e8c…9ee9`; the lines are byte for byte those
   of `8ce16061…c83b`, the file the block's Q1 named) by line number and runs them as they stand: `git cat-file
   --batch-check='%(objecttype)'`, four paths on stdin. The commit's four answers go in the entry.

## 2. What they read

- `aside`: the driver, HEAD's bytes, or it refuses; v1.0's list of record, an open raw committed at `7311dbc`
  (`bf2c1bb7…70b3`, 6 lines), or it refuses; HEAD's tree and the index, whole, filtered in memory to v1.0's store and
  report; the six blobs' bytes and the six files' in the working tree, each held to the list's sha256. No other closed
  file is opened.
- Step 0: the type of the object at four named paths. No blob, no id, no listing.

## 3. What they print and write

- `aside`: six lines `ASIDE BLOB i of 6`, each a mode and a blob id, no path; then the end line, which begins `ASIDE 6
  of 6 EQUAL to the list of record` (exit 0). A refusal: one line, nothing moved (exit 2). A stop in the move: one
  line with its cause, no path (exit 4). It renames the store's folder and the report to their archive names in the
  working tree and makes the same six moves in the index, modes and blob ids kept. It commits nothing.
- Step 0: one line, no path. It writes in its scratch folder alone, which is deleted after.

## 4. The code, by sha256

```text
27b0c6a1bc575057929bd4d71883590b22604904035d9a7605c6b7e590468da7  scripts/s_sessions.py
fc524e8c8893acd4e5bb17a45f1e07caa03675fe1eab249823a1a59a89229ee9  chain_s11_v3.src.sh (set v3, version 4; scratch)
ea3dd6e1c2eea965813299ba23351c733f9c1d922b495ac9c16b4bfbdc82bc1a  step0_run.sh (the coordinating session's; scratch)
```

## 5. What each outcome means

- `aside`'s end line, exit 0, and step 0's four answers as its lines require: LOCK-s v1.1's commit follows at once, in
  the same sitting, holding the moves. The gate holds the staged moves to the list of record (old name, new name,
  mode, blob id, the blob's sha256) and prints counts alone. Until that commit stands Code makes no other commit, no
  stash and no reset.
- A refusal of `aside`: nothing moved. The window ends and its line is reported.
- A stop in `aside`, or step 0 refused: Code touches nothing more and reports the line to the PI.
- There is no command that moves the records back. So the rest of the commit is ready before the first command: its
  text, its message and its files have passed the same gate on a clone that holds no closed folder.

## 6. The window's report

A raw beside this one: the commands as run, HEAD, the code's sha256s at the run, every line printed and the exits. The
entry holds `aside`'s lines too, and step 0's outcome in one line.
