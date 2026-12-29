# s step 11 — G-FID-s's report re-derived by LOCK-s v1.1's module: the window's request (Code → coordinating session)

*Code (n-build), PI date 2026-12-28. The window the seat's Q3 (a) asks for (its answers `50e163eb…90c0`, §2 Q3 and
§6 item 4), after the PI's routing and LOCK-s v1.1's BUILD commit `a1a2186`, on the coordinating session's grant
("The window for the re-derivation is granted: one run of gfid-rederive, on the laptop, at the BUILD commit
a1a2186.", PI date 2026-12-28). Model-free, on the laptop. It reads blind data (WORKFLOW v2.0 §5), under §3.2's
exception for the stage's own code.*

## 1. The command

In the repository at the BUILD commit's checkout, HEAD = `a1a21869d6bf0a602c28a030727065d53d8a681c`, its tracked
files as committed, from its root:

```text
python -I -B scripts/s_sessions.py gfid-rederive --out <FILE>
```

The interpreter is the venv every s self-test ran on (jlens-qwen36's). `<FILE>` is a new file in an existing scratch
folder outside the repository, named in the window's report. Nothing else runs in the window.

## 2. What it reads

- The driver, the package and its closure at HEAD's bytes, or it refuses.
- G-FID-s's readable report, `data/s/gfid/gfid_report.json`, HEAD's bytes at `5c08e1fc…198c`, or it refuses.
- G-FID-s's list of record, the chain's, committed at `86779db`; the spread list at its pin, and its 192 units.
- By that list, from the working tree: the 56 records files the units name, the stage report and the tables, each
  held to the list's sha256 before anything is written, the records parsed as the store parses them (a torn tail
  refused). Nothing else under the closed folders is read, and none is listed.

## 3. What it prints and writes

- One line: the bare word `EQUAL` (exit 0) or `DIFFERS` (exit 4), and nothing else (term 2).
- A refusal: one line, `REFUSED before the re-derivation: ` and its cause, with no count and no path (exit 2);
  nothing written. A stop: one line, `STOP in gfid-rederive: ` and the exception's type alone (exit 4).
- One file, `<FILE>`: the re-derived readable report, created exclusively, read back and compared byte for byte
  with the committed report. The tables are compared in memory and never written. Nothing is written in the
  repository.

## 4. The code, by sha256 (term 3)

```text
fb702bf202358714f6238e23f36707e59e20c64aeeed81bdcfce9282dd04db04  valence_core/s/fidelity.py
d931682add98a9e57cc3416c8e10c71650097596a857801586d3fc93119748b3  valence_core/s/gfid.py
4c9baf41cdd24f41d5ce152af9d80cf9aaceb3c98dfd157ec76e49e6594ee6a4  the package valence_core/s, by guard's own function
27b0c6a1bc575057929bd4d71883590b22604904035d9a7605c6b7e590468da7  scripts/s_sessions.py
```

The window's report names these as measured at the run. v1.1's commit holds those bytes; if the module changes
afterwards, the comparison runs again.

## 5. What each outcome means

- `EQUAL`: the readable report that v1.1's module re-derives from the records is the committed report's bytes, and
  the blind tables it re-derives are the committed tables' bytes. The tables are more than the seat asked for: the
  one word covers both, and a difference in either prints `DIFFERS`.
- `DIFFERS`: a STOP (term 4). A block to the seat; `<FILE>` stays unopened; no lock text.
- A refusal or a stop: no outcome. Reported as printed; the window ends.

## 6. The window's report

A raw beside this one, committed: the command as run, HEAD, the four sha256s at the run, the one line and the exit;
nothing of `<FILE>` (on `EQUAL` it is the committed report's bytes, by the comparison; on `DIFFERS` it stays
unopened).
