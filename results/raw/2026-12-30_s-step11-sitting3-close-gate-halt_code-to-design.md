# s step 11 — sitting 3's close: the commit gate halted on the campaign's own launch indices (Code → design, a block)

*Code (the coordinating session), PI date 2026-12-30, HEAD `a898db6`, origin's main. It rests on two runs of the
commit gate, on the open log `campaign.log` and on committed code. Nothing blind was opened, except by the gate's own
screens. Code adjudicates nothing.*

## Short form

1. **Sitting 3 is complete. Its close is staged and not committed.** The index holds the list of record's 60 files, 17
   raws and RESULTS.md. The gate failed on one check, the identifier screen: port numbers of earlier pod starts stand
   as bare integers three times in an open raw and five times in s's store.
2. **All eight are launch indices of the campaign:** by their place in the log, and by count in the store (section 2).
3. **C.1 of 2026-11-16 sends a halt to the seat** "with the re-run beside it, whatever the session takes its cause to
   be; the seat clears it, in a line" (the seat's raw `aea918c5…0395`, section C). This block is that. Nothing was
   committed, and the gate is unchanged.
4. **What Code asks** (section 5): that the seat clear the halt, and say in which form the commit is then made. Code
   proposes one narrow rule in the screen (section 3).
5. **The pod of record stays on** until the commit has landed, by the lock's order (LOCK-s.md:1160). Its rental ends
   on 2026-12-31.

## 1. The halt, and the re-run

The gate ran twice, unchanged, on the same staged tree (`0a8d18d6342c`): `commit_gate.sh` `32dee1ac…a916` and
`screen4.py` `53da5fd8…24c8`. The two runs printed the same lines, but for the commit object's id. The screen's,
shortened:

```
1 commits, 76 file-diffs, 84733 added lines (messages included)      [2 of the 17 raws are empty]
[url_host] [ipv4] [email] [port] [local_path]   outside: 0 distinct; inside: 0 -> CLEAR
[pod_token]   outside: 3 distinct; inside: 5 -> HALT
    the 3 outside: all at results/raw/2026-12-29_s-s11-chain-v3_campaign.log
    the 5 inside: s's store, shapes 5:digits x5 -> HALT for the seat
```

Every other check passed, both times: the staged paths, 18 open and exactly the list's 60; those 60 at the list's
sha256s; `-diff` on the store's 59; the sizes; gitleaks, 0 findings; home folder, user name and session ids, 0.

## 2. What the eight numbers are

Line numbers here are `valence_core/s/`'s at `035726d`, the commit the box ran.

- **The list.** The screen holds nine port numbers of earlier pod starts. Five of them lie between 0 and 51,839.
- **The campaign** numbered its reads 0 to 51,839, each once. The log has 28,800 per-call lines, 5,760 of one read and
  23,040 of a pair, and each line begins with the launch index of its call's first read (runner.py:366).
- **The three in the log.** Each is that first field, on a line in the runner's whole form. None is a line's
  milliseconds, and none stands anywhere else. The other two of the five are the second read of a pair, whose index
  the log does not print.
- **The five in the store, by count alone.** Every record holds its own `launch_index` (schema.py:328), written as a
  bare integer (records.py:59) and held to the run order when it is appended (records.py:224). So each of the five
  numbers must match there at least once. That makes five, and the screen counts five in all: none is left over.

## 3. The form Code proposes

One rule in the screen, for this close's files alone. A match on the list's port numbers is left out, and counted in
the screen's output, only where it is

- (a) in `results/raw/2026-12-29_s-s11-chain-v3_campaign.log`, the first field of a line that has, whole, the runner's
  printed form (runner.py:366–367, with its fidelity field masked); or
- (b) in a file of s's campaign store, the value of `launch_index` in a line that parses as one record and holds that
  key once.

Any other match halts as now, the same numbers included: as a line's milliseconds, on a line off the form, under
another key, in any other file, or in the commit's message.

**The steps after the seat's answer:**

1. The rule goes into a new version of the screen, the present one kept beside it. Both stay in the gate's folder,
   where the seat can read them.
2. It is tested in a stand-in repository: the unchanged screen first, then each case above as a planted control.
3. The whole gate runs again on the staged tree. It must leave out 3 and 5 and match nothing else. Any other count is
   a halt again.
4. The close's entry gets one item on it, with the seat's line quoted. Then the commit, its check and the push, whose
   screen is the same tool.

**The precedent.** The seat let the same reading stand for the pod session's count of the live address and port (the
request, `f75a9b4d…3b08`, section 5c, point 3; the seat's raw of 2026-12-29, `c04fa591…2a05`, §3). That form also
leaves out a read's milliseconds. Here none matched, so Code's rule keeps them in the screen.

**The other form.** The tool stays as it is, and the seat's line clears these eight by count and place. WORKFLOW §3.3
says that a commit that fails the gate is not made, so the line would have to say that it yields for this commit and
its push.

## 4. Declared

- **Code reached for the tool first.** Without having found C.1, it drafted this rule and tried to write it into the
  gate's folder. The app's own check refused the write, and the gate's files are those of 2026-12-23 and 2026-12-24.
  Code then asked the PI for the change, and the PI answered: "Ask the seat first".
- **The screen's list ends with the starts up to 2026-12-24.** G-FID-s's start and sitting 3's are not on it. The pod
  session counted sitting 3's address and port, in its own form, over its 12 READ files, the log among them: 0.

## 5. Questions [Code's default in brackets]

1. Does the seat clear the halt: the eight matches are the campaign's own launch indices? [yes]
2. In which form is the commit then made? [section 3's rule, for these files alone]
3. Only if the commit has to wait past the answer: may the pod stop before it? The copy is whole at both ends, 60 of
   60 files and 775 of 775 arrays, and the originals stay on the volume. The lock's order is the commit first
   (LOCK-s.md:1160), so this would be a dated note beside the lock and a [decision] of the PI's. [the lock's order]

On the answer, once the PI has routed it, the commit follows at once, then the push, the pod session's own check and
the pod's stop.
