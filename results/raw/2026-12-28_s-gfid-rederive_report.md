# s step 11 — G-FID-s's report re-derived by LOCK-s v1.1's module: the window's report (Code → coordinating session)

*Code (n-build), PI date 2026-12-28. The window of the request beside this raw
(`2026-12-28_s-gfid-rederive_request.md`), on the coordinating session's grant ("The window for the re-derivation is
granted: one run of gfid-rederive, on the laptop, at the BUILD commit a1a2186.", PI date 2026-12-28). One run,
model-free, on the laptop.*

## 1. The outcome

```text
EQUAL
```

Exit 0: the one line as printed, nothing on stderr. By the request's §5: the readable report that v1.1's module
re-derives from G-FID-s's records is the committed report's bytes, and the tables it re-derives are the committed
tables' bytes.

## 2. The command as run

From the repository's root, once:

```text
<python> -I -B scripts/s_sessions.py gfid-rederive --out <v11>/rd_out1/gfid_report_rederived.json
```

`<python>` is the project's interpreter, the venv every s self-test ran on (jlens-qwen36's); `<v11>` is a folder of
Code's scratch on the laptop, outside the repository. `rd_out1` was made empty for the run; the command created
`<FILE>` in it. Its stdout and stderr went to two files in scratch and its exit to a third: stdout held the one line,
stderr nothing.

## 3. HEAD and the code at the run

Measured from the repository's root just before the run; HEAD and the tracked files again after it:

```text
HEAD a1a21869d6bf0a602c28a030727065d53d8a681c, before and after the run; tracked files changed: 0, before and after
fb702bf202358714f6238e23f36707e59e20c64aeeed81bdcfce9282dd04db04  valence_core/s/fidelity.py
d931682add98a9e57cc3416c8e10c71650097596a857801586d3fc93119748b3  valence_core/s/gfid.py
4c9baf41cdd24f41d5ce152af9d80cf9aaceb3c98dfd157ec76e49e6594ee6a4  the package valence_core/s, by guard's own function
27b0c6a1bc575057929bd4d71883590b22604904035d9a7605c6b7e590468da7  scripts/s_sessions.py
```

The three files by `shasum -a 256`; the package by `<python> -I -B scripts/s_sessions.py hashes`, whose 13 lines are
byte-equal to the BUILD's raw `2026-12-28_s-v1_1-package_hashes.txt` (the closure's sha256, `287b112e…7d89`, with
them). Each of the four is the request's §4. The command itself refuses unless the driver, the package and its closure
are HEAD's bytes.

## 4. Nothing else

Code named no closed path in any command, and listed, opened, hashed or printed none; the command's own code read its
inputs (the request's §2) and printed its one line. While it ran, Code looked only at the process table (`pgrep`, no
path). `<FILE>` was not opened, hashed or listed, and nothing of it is here: on `EQUAL` it is the committed report's
bytes, by the command's comparison. Nothing was written in the repository: the command writes only `<FILE>`, outside
it, and no tracked file changed. No other run.
