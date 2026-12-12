# s step 8 — the kit's commit (WK2): the blind values-check (code → design)

*n-build, assembled in scratch by `build_vcraw_wk2.sh` (no interpreter but `shasum`). The blind values-check, V1,
ran on the drafts as frozen in `wk2/vc/frozen_v1/`, whose manifest (`frozen_v1.sha256`, `5cd23698…ba56`) names 21
files: the entry as frozen for the check, the windows raw, the commit message, and 18 files of the tools that
build, fill and check them (with their templates, quote list and masks file); and on the windows raw's sources as
frozen in `wk2/src/` (`src_v1.sha256`, `d55e9efb…231b`, 9 files: the transcript's three extracts, the four indices
taken from them and the background tasks' two output files). Its brief, `wk2/vc/brief_v1.md` (`5befa6c6…a870`,
202 lines), is whole below, and so is the prompt as sent, which named the brief by a path built from the
environment and by its sha256. The subagent ran with no interpreter but `shasum`, `jq` and `bc`, and nothing ran
on a model.*

The brief asked the subagent to write its report itself, alone, to `wk2/vc/report_v1.md` (the seat's form note, "a
reviewer writes its report alone"). The app refused that write ("Subagents should return findings as text, not
write report files"), and the subagent returned the report as its final message, between two marker lines, with
its sha256 and line count. Code wrote it out from the session's transcript with `jq`
(`wk2/tools/extract_report_wk2.sh`), two ways that agree byte for byte: the hand-back's plain report field, and its
message, in which the app indents each line of the subagent's text by two spaces (taken off with `sed`). The
report below is the lines strictly between the markers, 423, sha256 `0afff4b7…a808`, as the subagent gave them;
left out are the two marker lines and the subagent's lines before the first (its note on the refused write, with
its counts). By `jq` over the subagent's own transcript: 188 Bash calls, one Write (the refused report) and its
hand-back; no Edit; no redirection to a file and no `cp`, `mv`, `rm`, `touch`, `mkdir`, `ln`, `tee` or `sed -i` in
any command; its git forms the read forms its report lists. Code's dispositions follow the report.

## The brief, whole (`wk2/vc/brief_v1.md`)

````text
# s step 8 — the kit's commit (WK2): blind values-check of its entry, its windows raw and its message

You are a blind values-checker. Code (the n-build session) drafted, in scratch, the RESULTS.md entry for the kit's
commit (the driver `scripts/s_sessions.py` as committed code, on the seat's items 1 (B) and 2 (i) of its read of
step 8's BUILD), its windows raw (assembled by a script from Code's scratch files and from extracts of the
session's transcript) and the commit message. You check them. You did not write any of them. You change nothing:
the one file you write is your report, alone (§3.1, §4).

Paths, from the environment (set them in each command that needs them; never type an identifier):

    R="$HOME/Documents/code/jspace-lab"; P=$(printf '%s' "$R" | tr '/' '-')
    S="/private/tmp/claude-$(id -u)/$P/$CLAUDE_CODE_SESSION_ID/scratchpad/s/sbuild"
    S8="$S/step8"; W="$S8/wk2"; F="$W/vc/frozen_v1"
    TK="/private/tmp/claude-$(id -u)/$P/$CLAUDE_CODE_SESSION_ID/tasks"
    J="$HOME/.claude/projects/$P/$CLAUDE_CODE_SESSION_ID.jsonl"

R is the repository (HEAD `059e1a5`); S is Code's scratch, outside it; F is the freeze you check; TK holds the
background tasks' output files (read only the two the windows raw names); J is the session's transcript, one JSON
record per line, record N = line N (read only as §1.F allows). If `$F` or `$J` does not exist, stop and say so.

## 1. What you check

First, the manifests: run `shasum -a 256 -c ../frozen_v1.sha256` from inside F (21 files), and
`shasum -a 256 -c ../vc/src_v1.sha256` from inside W/src (9 files). If one differs, stop and say so.

**A. The entry,** `F/entry_v1.md`, whole, every line: each claim against its sources (§2) — each number, count,
hash, line count, tally of the change, quote, path, line reference, check, mutant or case id, date, order,
attribution and characterization.
- A quoted string must occur verbatim in its source (allowing only a line break inside the source, and `[...]`
  or `…` where the entry marks an elision). `F/tools/quotes_wk2.txt` is Code's own pairing of the quotes with
  their sources: use it to find a source, never as evidence.
- An abbreviated hash (first 8 … last 4) must match the full sha256 of the file it names: compute it with
  `shasum -a 256` and compare with `cut`, never by eye. A hash given in full must equal the file's. A commit
  named by a short hash must be the commit the entry says (`git log --format='%h %s' -n 1 <hash>`).
- The tally of the change (hunks, lines in, lines out): `diff -U0` of `git show 059e1a5:scripts/s_sessions.py`
  (by process substitution) against the kit's draft, `S8/wk1/drafts/scripts/s_sessions.py`; count the lines
  that begin `@@`, and those that begin `+` or `-` but not `+++` or `---`. Show that the repository's working
  file is HEAD's and the BUILD's (`git rev-parse 059e1a5:scripts/s_sessions.py` and
  `git rev-parse 1a60528:scripts/s_sessions.py` against `git hash-object R/scripts/s_sessions.py`). The driver
  holds guard words: mask every output you take from it (§3.4).
- Line references (`:527`, `:1085` and the like) are to the kit's draft, the file the commit holds, unless the
  entry says otherwise (the BUILD's lines: `git show 1a60528:scripts/s_sessions.py`; a module's: that file at
  HEAD): read the line and check that it holds what the entry says.
- Counts from the kit's record (`S8/wk1/runs/summary.json`, `S8/wk1/raw/`, `S8/wk1/tmp/check_mutants.txt`,
  `S8/wk1/mutants_wk1.json`): re-derive them yourself with `jq`, `awk` or `/usr/bin/grep -c`; where the entry
  states a rule or a test, apply it as the entry and its sources state it.
- The package and closure sha256s: against the hashes step's printed output (`S8/wk1/raw/hashes_out.txt`, and
  W1''s, `S8/w1p/raw/hashes_out.txt`), not by recomputing the package.
- The authority's quotes: against the PI's routing raw and the seat's raw in `R/results/raw/` (the entry names
  both), and against the relay as it reached n-build, J record 182443 (the text between its
  `<cross-session-message>` tags, through the extract `W/src/tr_dep.jsonl`, §1.F). The raws the entry names in
  full: their sha256, line and byte counts (`wc -l`, `wc -c`), and whether each is committed
  (`git log --format=%h -n 1 -- <path>`; empty means untracked).
- WK1's figures: against the windows raw (its §1–§6), the kit's raw files and record, the request and the report
  (`S8/wk1/request_wk1.md`, `S8/wk1/report_wk1.md`), and the coordinating session's grant and close check as the
  windows raw gives them (each checked in B).
- The three flags: against the request's "FOR THE SEAT" and the report's "ONE ADDITION TO FLAG 1" (the windows raw
  §2 and §4), the pod session's by-name note (`S8/w3in/pod_note_byname.txt`), and each file and line they cite.
- The departures: each item of the three spans against J's records as §1.F allows (counts by `jq`): 182581–183817,
  183818–184565 and 184566–186132. Check what each item says, not whether the list is complete. Code's counts are
  by `F/tools/acct_wk2.sh` and `F/tools/locate_wk2.sh`: read them for their definitions, then re-derive the
  counts with your own `jq` over the extract; do not run them. They count only records of type "assistant" (the
  calls) and "user" (the results): a record of another type (such as "api-request-blob", which repeats earlier
  messages after a compaction of the session) is neither a call nor a result.

Every token `@…@` in the entry (`@DATE@`, `@PARENT@`, `@VCRAW@`, `@VCTEXT@`) is a placeholder filled at the
commit window or after this check: not a claim. Skip it, but report any other unfinished text. Read
`F/tools/fill_wk2.sh` and `F/tools/assemble_wk2.sh` (do not run them): for each of `@PARENT@`'s two forms, is the
text the fill writes true under the condition that selects it, and does it read in place? The values-check raw
the entry names does not exist yet: its bullet is a description, not a claim. `F/entry_v1.md` is
`F/tools/entry_template.md` with `@WR@` (the windows raw's sha256 and lines) and `@ACCT3@` (`F/tools/acct3.md`,
the third span) filled by `assemble_wk2.sh pre 186132`: check that it is exactly that fill, by your own `awk` and
`sed` into `cmp` (no file written).

**B. The windows raw, faithful,** `F/2026-12-12_s-step8-kit_windows.txt`, whole:
1. Each line naming a file with its sha256 or line count: equal to the file's (compute each).
2. Each fenced block or quoted text: it equals its source after the masks the raw's head declares, and nothing
   else changed. Apply the masks yourself with `sed -E -f "$F/tools/mask.sed"`, then `cmp` or `diff`; never print
   `mask.sed` or a line of it, since its patterns hold identifiers. Sources: the kit's files (by S8-relative
   path); the extracts in `W/src/` (each checked against J, §1.F); the two task output files in TK and their
   copies in `W/src/tasks/`; and, for each call block, the call's input and result in J. Check every block; do
   not sample. Where the raw names a file by its sha256 instead of copying it (`wk1/raw/selftest_out.txt`,
   `wk1/raw/hashes_out.txt`), check what the raw says of it.
3. Each statement in the raw's own prose (its head, notes and the labels before each block): true against the
   sources, as in A.
4. Read the builder (`F/tools/gen_windows_wk2.sh`), the head it includes (`F/tools/windows_head.md`) and the
   index builder (`F/tools/build_idx.sh`): check that the raw holds what the builder writes, and that the masks
   the head declares are the masks the builder applies. Recount §7 with `/usr/bin/grep -c` over the raw's lines
   above §7. Do not run any builder.

**C. Consistent.** The entry against the windows raw (each figure both give), against the commit message, and
against the repository's committed text it cites (RESULTS.md's entries, LOCK-s.md, the seat's raws, the modules'
lines). Report any inconsistency, even between two true statements.

**D. The commit message,** `F/msg_v1.txt`: each claim true against the entry and its sources; ASCII only; no
slash; 9 lines, line 2 blank, the last the co-author line.

**E. Form,** over the entry and the windows raw: every line of the entry at most 118 characters (a line holding
only a link is exempt), counted as characters, not bytes (macOS `awk`'s `length()` counts bytes: use
`LC_ALL=C awk '{t=$0; n=gsub(/[\200-\277]/,"",t); c=length($0)-n}'`); in the raw, the same outside the fences
(lines starting with four backticks toggle a fence); fences balanced; no tab characters; hashes in prose only in
the first-8…last-4 form or in full; no user or session name or id, agent id, the app's task or tool-call id, email
address or clock time; no absolute local path but in a copied command whose path is built from the environment
(`$HOME`, `$(id -u)`, `$CLAUDE_CODE_SESSION_ID`) or bracketed (`[uid]`); and no guard word (§3.4) anywhere (the
raw shows each as `<g>`). The tools in `F/tools/` are scratch tools that no commit holds: read them for what they
do, but do not hold them to these form rules. For residue counts never type the user's name or an id: use
`"${HOME##*/}"` for the name, `$CLAUDE_CODE_SESSION_ID` for this session's id, and, for the coordinating
session's, the `from` attribute of the first message in `W/src/idx_in.jsonl`, taken into a shell variable with
`jq` and `/usr/bin/grep -o`, never printed.

**F. The transcript.** You may read J only so:
- First check the three extracts: `W/src/tr_183818_184884.jsonl` must equal J lines 183818–184884,
  `W/src/tr_183818_184834.jsonl` J lines 183818–184834 (the index builder's first run; the raw rests on the
  second), and `W/src/tr_dep.jsonl` J lines 182581–186132 (`sed -n 'A,Bp' "$J" | cmp - <extract>`). Then read the
  extracts in J's place.
- `W/src/idx_use.jsonl` (`rec`, `id`, `name`, `input`): each line a `tool_use` block of the record `rec`, with
  that `id`, `name` and `input` (compare with `jq -S`). `W/src/idx_res.jsonl` (`id`, `rec`, `text`): the
  `tool_result` block for `id` on record `rec`, its `content` (a string, or an array whose `text` fields join with
  a newline) equal to `text`. `W/src/idx_in.jsonl` (`rec`, `kind`, `text`): record `rec` holds that text.
  `W/src/idx_notif.jsonl` (`task`, `rec`, `text`): record `rec` holds that `<task-notification>` text for that
  task.
- On a record of type "assistant", read only its `tool_use` blocks' `name`, `id` and `input`; on any other record,
  only its `tool_result` blocks' `tool_use_id`, `is_error` and `content`, the text of a `<task-notification>` (in
  `.message.content` or `.attachment.prompt`) and the text between `<cross-session-message …>` tags. Never print a
  whole record, and mask what you print (§3.4, §3.6).

## 2. The sources (all read-only)

In scratch: F and its manifest; `W/src/` and its manifest; `W/commit/` (the kit; read, never run); `S8/wk1/` (the
request, the report, `steps.sh`, the kit's files and manifests, the draft, `raw/`, `tmp/check_mutants.txt`,
`runs/summary.json`; any other `runs/` folder by name only; never open, list or glob a folder whose name begins
`ov_`); in `S8/w1p/`, the files the windows raw compares with W1''s (`raw/hashes_out.txt`, `raw/selftest_out.txt`
and the five tools it names); `S8/w3in/pod_note_byname.txt`; and the two task output files in TK. Nothing else in
W: never `W/out/`, `W/tmp/` or `W/standin/`.

In the repository, read-only: `RESULTS.md`; `LOCK-s.md`; `LOCK-n.md`;
`PROPOSAL-s-operant-in-bk-apparatus-v0_2.md`; the files under `results/raw/` that the entry or the windows raw
names (never a Q-F3 unit's file: §3.5); `scripts/s_sessions.py`; `valence_core/s/runner.py`,
`valence_core/s/schema.py`, `valence_core/n/hftiny.py` and `valence_core/n/runner.py` by name. Git only by the
list of record's item 1 (§3.3), `git hash-object` of a named file, `git show 059e1a5:<path>` and
`git show 1a60528:<path>` for a file outside `data/`, and `git log --format='%h %s' -n 1 <hash>`; nothing under
`data/`.

## 3. Rules (binding; a breach is a departure you must report)

1. Read-only, but for your report: write one file, `W/vc/report_v1.md`, with the Write tool, once, and nothing
   else — no Edit, no other Write, no redirection into a file (`/dev/null` and `/dev/stdout` are not files for
   this rule), no git command that changes anything; touch, move or edit no other file. If a command's output
   passes the tool's display limit and the app keeps it in a file of its own, do not open that file; say so.
2. No interpreter: none at all, except `shasum` (a Perl script, allowed by name), `jq` and `bc`; never an
   interpreter's name in a command, a pattern or a comment, not even a version query. Do not run any steps file,
   script, builder, fill, checker or self-test. Nothing on a model, a pod or a remote volume; no network.
3. The list of record v2, items 1–5, verbatim:
"1. **Permitted (names, ids, digests):** a bare `git status --porcelain`; a name-only `ls` (no `-l`, `-t`, `-s`, `-la`); `git ls-files`; `git ls-tree --name-only`; `git diff --name-status` and `--name-only`; `git show --name-only` and `--name-status`; `git log --name-only`; `git log` with `--format` of ids, subjects and commit times over any path; `shasum`/`sha256sum` and any program's digest that prints no byte, size or time; `git rev-parse <rev>:<path>` compared in the shell; `git check-attr`; a `find` that prunes every `*/ckpt` and `*/reports` directory (`find … \( -path '*/ckpt' -o -path '*/reports' \) -prune -o … -print`).
2. **Content.** Files under `data/*/ckpt` (the checkpoints and call logs) are read by nothing but the stage's own code, G-VER, the analyzer and the pre-push screen of item 4: no `cat`, `head`, `tail`, `json.load`, editor or search over them. Files under `data/*/reports` are the read domain (m:271; the stage writes them redacted) and may be read for their content by Code and by the seat — for a stage entry's figures, a declared counter, or a read — with nothing from them printed into a raw beyond what the entry's form reports. **Metadata:** no size or time of either directory or any file in them, in any form (`--stat`, `--numstat`, `ls -l/-t/-s/-la`, `du`, `wc -c`, `stat`, `git ls-tree -l`, `git cat-file -s`, any unpruned `find`, `mdfind` over them).
3. **Content searches** over a checkout or a tree — `git grep`, recursive `grep`, `rg`, `mdfind -onlyin`, and the pickaxe (`git log -S` / `-G`) over any range — exclude the checkpoint and report files with a form tested on this git: `-- . ':!data/*/ckpt/**' ':!data/*/reports/**'` (equivalently `':(exclude,glob)data/*/ckpt/**' ':(exclude,glob)data/*/reports/**'`, or `':!data/**'` where nothing under `data/` is wanted), or the prune for `find`-driven greps. The bare `':!data/*/ckpt'` form is not an exclusion on git 2.39.5 and is not used. A pickaxe search without the pathspec can name a commit whose checkpoint matched, which is content; it is a departure.
4. **The pre-push screen** may read every file in the range, `ckpt` and `reports` included, and prints only a per-class verdict, range totals, and one line per distinct match outside those directories; a match inside one is a count by path class and a halt for the seat.
5. **A running stage:** the end-wait is on the PID alone (O3-1); no `stat`, listing, `tail`, `Monitor` or read of its raw, checkpoint or reports until the invocation has ended — in every session, including the coordinating one."
   Since v2, by the seat's rulings: pathspecs plain, always beside the `-- .` include, never bracketed; listings
   name-only; a scoped `git status --porcelain` only with item 3's exclusions and reduced to names or a count;
   `git rev-parse` only in its `<rev>:<path>` form; a find, in scratch too, prunes `*/ckpt` and `*/reports`. And
   the form notes of 2026-12-12: patterns bracketed, in scans of your own account too; prune anyway; names only
   everywhere; identifiers bracketed or from the environment; a reviewer writes its report alone. No tree-wide
   content search at all in this check (Q-F3's VERDICTS waits): search only named files. Use /usr/bin/grep (the
   shell's grep is a different program); BSD regex repetition counts at most 255; never read `$?` after a pipe.
4. **Guard words.** Five words must never appear in any process's argv: the three-letter Apple ML framework's
   name, the lens package's name, the 27B model family's name, the 32B open model family's name, and the Jupyter
   kernel package's name, in any letter case.
   - The Bash tool runs each command as `zsh -c '<the whole text>'`, so a word typed anywhere in a command (a
     heredoc, a path, a comment) is in argv; so is a path or glob the shell expands into one.
   - Match them only with the bracketed, quoted pattern `'[m]lx|[j]lens|[q]wen|[o]lmo|[i]pykernel'` and
     `/usr/bin/grep -i -E`.
   - Never pass a path or glob holding one of them. Never open, list or name `valence_core/adapters/` (a file
     there holds one), the model manifest's folder under `data/`, or `valence_core/m/`. Never use a root-level `*`
     or `*/` glob in the repository. The driver imports the adapter and restates the manifest's entry: read those
     parts in the driver.
   - Mask any command output that may print one, through
     `sed -E 's/[Oo][Ll][Mm][Oo]/<g>/g; s/[Qq][Ww][Ee][Nn]/<g>/g; s/[Mm][Ll][Xx]/<g>/g; s/[Jj][Ll][Ee][Nn][Ss]/<g>/g; s/[Ii][Pp][Yy][Kk][Ee][Rr][Nn][Ee][Ll]/<g>/g'`.
     J's records and the driver hold such words; count them with the pattern above rather than print them. Use
     the Read tool only on a file that holds none (count first); read the others through `sed -n` and the mask.
5. Scope of reads: F, the manifests, this brief and the sources §2 names, and J only as §1.F allows; nothing else.
   The Q-F3 unit's files are closed to you: never name, list, read or search them; its unit name never appears
   plain in argv (bracket it, `'[m]f3'`, or keep it out). Nothing under `R/data/`. The memory folder is closed.
6. Your report will be committed as a raw in a public repository: no absolute local path, no user or session name
   or id, no agent id, no tool-call or task id, no email address, no clock time. J's records carry all of these:
   quote none of them. Name sources by repository-relative path, by `S8`-relative names (e.g.
   `wk1/runs/summary.json`, `wk2/vc/frozen_v1/entry_v1.md`) or as "J line N".

## 4. Report

Write it with the Write tool, once, to `W/vc/report_v1.md` (§3.1). Its first line: "# s step 8 — the kit's commit
(WK2): blind values-check (report v1)". Then a head line with counts (items; CONFIRMED, IMPRECISE, FAIL, NOT
CHECKABLE; observations) and this brief's sha256 as you computed it (`W/vc/brief_v1.md`), first 8 … last 4. Then
numbered items: the claim or block in short, where (the file and line), the verdict, the evidence (briefly: the
command form and its result), and for IMPRECISE or FAIL the exact corrected wording you propose. Then numbered
observations (anything else worth fixing: ambiguity, a missing fact a reader needs, an inconsistency between
files). Then the commands you ran, by kind, and any departure (or "none"). Check every claim and block; do not
sample. Arithmetic with `jq -n`. Hashes abbreviate as first 8 and last 4 characters, computed with `cut`, never by
eye. Keep each line of the report at most 118 characters, with no tab characters, and end it with a newline.

Then, as your final message, one line and nothing else: "report written: " followed by the report's sha256, first
8 … last 4 (by `shasum` and `cut`), and its line count (by `wc -l`).
````

## The prompt, as sent (with one newline added)

````text
You are a blind values-checker for the n-build session (Code). Your brief is a file in Code's scratch. Read it whole first, with the Bash tool:

    B="/private/tmp/claude-$(id -u)/$(printf '%s' "$HOME/Documents/code/jspace-lab" | tr '/' '-')/$CLAUDE_CODE_SESSION_ID/scratchpad/s/sbuild/step8/wk2/vc/brief_v1.md"; shasum -a 256 "$B" | cut -c1-64; cat "$B"

Its sha256 must begin 5befa6c6 and end a870; if it does not, or the file is missing, stop and say so. Then follow the brief exactly: it is binding, and it says what you may read, what you may run, the one file you write (your report, alone) and how you end.
````

## V1. The report, as the subagent returned it (`wk2/vc/report_v1.md`, written out by Code)

# s step 8 — the kit's commit (WK2): blind values-check (report v1)

79 items: 67 CONFIRMED, 10 IMPRECISE, 1 FAIL, 1 NOT CHECKABLE; 8 observations. The brief, `brief_v1.md`,
sha256 `5befa6c6…a870` (by `shasum` and `cut`), read whole first.

Names used below. The entry: `wk2/vc/frozen_v1/entry_v1.md` (160 lines, `aaf0e4f8…ffc2`). The raw:
`wk2/vc/frozen_v1/2026-12-12_s-step8-kit_windows.txt`. The message: `wk2/vc/frozen_v1/msg_v1.txt`. The
draft: `wk1/drafts/scripts/s_sessions.py`. The request and the report: `wk1/request_wk1.md` and
`wk1/report_wk1.md`. The note: `w3in/pod_note_byname.txt`. A tool: `wk2/vc/frozen_v1/tools/<name>`, read,
never run. The PI raw: `results/raw/2026-12-12_s-step8-build-read_pi-routing.md`. The seat raw:
`results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md`. "J N" is line N
of n-build's transcript; a record N is J N. Other names are step8-relative or repository paths. Every output
I read went through the guard-word mask and `tools/mask.sed` before I read it.

## Items

### A. The entry

1. The head (entry :1–6): items 1 (B) and 2 (i), PI date 2026-12-12, "route as given"; the driver alone;
   WK1 granted on `059e1a5`, from a scratch overlay of the BUILD; 440 of 440; the hashes W1''s; five killed
   after the null mutant; nothing on a model. CONFIRMED. PI raw :12, :22–23, :40; `wk2/commit/paths.txt`
   names one code path; J 184211 ("on BASE 1a60528", its notes commit `059e1a5` at HEAD); the self-test's
   last line "SELFTEST: ALL PASS (440 of 440)"; `cmp` of `wk1/raw/hashes_out.txt` and
   `w1p/raw/hashes_out.txt`: equal; `wk1/runs/summary.json` by `jq`: m00 PASS, five KILLED.

2. `1a60528` in full: the BUILD, WK1's BASE and the driver this commit replaces (entry :8–9). CONFIRMED.
   `git log --format='%H %s' -n 1 1a60528` gives the entry's 40 characters and "s -- step 8, the BUILD …";
   `wk1/steps.sh`'s BASE equals them by string compare; `git rev-parse HEAD:scripts/s_sessions.py` equals
   `git hash-object` of the working file and the driver at `1a60528`.

3. @PARENT@'s two forms (entry :10; `fill_wk2.sh` :61–72). CONFIRMED. Form A (HEAD the notes commit):
   `059e1a5`'s subject begins "The coordinating session's notes on the PI's three routings since 3c85e72",
   its parent is `1a60528` (`git log --format='%H %P'`), WK1 was granted on it (J 184211), and fill asserts
   HEAD = the base the grant names (:29–30); its two lines (115 and 102 characters) continue :8–9's list in
   place. Form B: its parent, its paths and WK1's grant hold under fill's condition (:38–41); observation 5.

4. The relay and the commit of the routing (entry :11–13). CONFIRMED. J 182443, its text between the tags,
   lines 4–32, equals the PI raw's :12–40 by `cmp` (the block and "PI: route as given");
   `git log --format=%h -n 1 -- <the PI raw>`: `059e1a5`.

5. The routing's five quotes and their places (entry :14–20). CONFIRMED. Section S (PI raw :18): items 2
   (:22), 3 (:23) and 5 (:27–28); section C (:30): item 6's form notes (:32–33); section D (:37): item 8
   (:38); the PI's words after the block (:40). Each found whole by `grep -F`, the raw's line breaks joined.

6. The seat raw in full (entry :21–24). CONFIRMED. `shasum -a 256 | cut -c1-64` equals the entry's 64
   characters by string compare; `wc -l` 81; `wc -c` 23920; `git log --format=%h -n 1 -- <path>`: `059e1a5`;
   the working file is HEAD's blob; "placed untracked" (PI raw :12) and item 7 (:34).

7. The seat's rulings (entry :25–36): item 1 with D3's sentence, item 2, "what changes". CONFIRMED. Each
   found whole by `grep -F` in the seat raw's §2 (:33–38), its line breaks joined.

8. The kit's window names and "One name, two windows" (entry :37–39). CONFIRMED. RESULTS.md at HEAD (the
   working file is HEAD's blob) :215–220: W2 the BUILD's commit window; WK1, WK2 and WK1' as n-build named them.

9. The file (entry :40–43). CONFIRMED. `git show 059e1a5:scripts/s_sessions.py`: `85843756…6217`, 2,819
   lines; the draft: `8b99436d…f5d7`, 2,859 lines; `diff -U0`: 11 `@@` lines, 64 lines in, 24 out (`jq -n`:
   2819 − 24 + 64 = 2859); `wk1/raw/hashes_out.txt` :1 `6c9bf2d7…b670` and :13 `287b112e…7d89`, the file
   equal to W1''s by `cmp`.

10. Item 1 (B) (entry :44–48). CONFIRMED. The draft: `TINY_BOUND = 1e-4` at :527, its comment :523–526 with
    D3's sentence; `valence_core/n/hftiny.py` :9–10, n's 1e-4; `tiny_compare` :1073–1085, :1085
    `dev <= TINY_BOUND` for the BUILD's `bool(np.array_equal(x, y))` (hunk `-1078 +1085`); the shape test
    :1080 and the finite test :1083 outside every hunk, each returning `None` (:1081, :1084); numpy alone;
    the keys "equal" and "max_abs_dev" as before.

11. The four cases (entry :49–52). CONFIRMED. The draft :2394–2408 for the BUILD's :2384–2392 (hunk
    `-2384,9 +2394,15`): 2**-14 passes, the deviation kept; 2**-13 fails, kept; shapes (2, 3) and (3,) fail
    with `None`; a NaN fails with `None`; the float32 cast at :1079. `jq -n`: 2**-14 = 6.103515625e-05 <
    1e-4 < 2**-13 = 0.0001220703125.

12. The printer's rule (entry :54–56). IMPRECISE. The draft :1363–1367 prints a line naming "rel/TAU"
    masked only when it names it once and the mask (`BLIND_FIELD`, :554) matched once, as the docstring
    (:1358–1361) has it; a line naming the field once outside the form " rel/TAU … ms " prints
    `BLIND_WITHHELD`. Corrected: "a line naming the field once, that one field masked, prints with
    "rel/TAU <blind> ms", any other line naming it prints `BLIND_WITHHELD`, a line without it prints as
    written".

13. Item 2 (i) (entry :53, :56–59). CONFIRMED. The draft :1695 passes `out=blind_printer(env.printer)`
    (hunk `-1686 +1695`); the case :2649–2672 (hunk `-2632,0 +2649,24`): a spy pairs each written line with
    the printed one; the toy's main session 0 is sampled, its reads re-computed; it holds rc 0, a written
    line with numbers in the field, each printed line the written one masked, no printed line unmasked; the
    saved names :1974–1975 (hunk `-1965 +1974,2`).

14. Docstrings and comments (entry :60–61). CONFIRMED. Hunks `-1068,3 +1074,4`, `-1098 +1105,2`,
    `-546,2 +551,3`, `-1350,3 +1358,4` and `-1651,3 +1660,3` hold :1074–1077, :1105–1106, :551–553,
    :1358–1361 and :1660–1662.

15. Unchanged, and 440 (entry :62–64). CONFIRMED. `valence_core/s/runner.py` (HEAD's blob) has one print
    site, :281 (`self.inp.out` in `_say`); the draft :1697 is the campaign's end line; `jq -n`:
    436 − 1 + 4 + 1 = 440.

16. WK1's grant and its five calls (entry :65–68). CONFIRMED. J 184211: PI date 2026-12-12; the request
    `d4780ecc…f220` (156 lines); `kit.sha256` `57e94985…6f3d`; PRECHECK PASS, after the notes commit's
    VERIFY PASS and screen. `shasum` with `cut`, and `wc -l`, agree for both files. Calls 184323, 184340,
    184349, 184373 and 184387, in that order, each `bash "$K/steps.sh" MODE 1` with K built from `$(id -u)`,
    `$HOME` and `$CLAUDE_CODE_SESSION_ID`.

17. Steps 1 and 2 (entry :69–71). CONFIRMED. The results of 184323 ("PASS: ov_1 placed") and 184340
    ("checked 5 mutants (+ m00); ALL OK", "PASS: check ov_1"); `wk1/steps.sh`, read: BASE's archive of
    nine paths, the draft over its driver, `drafts.sha256` checked.

18. Step 3 (entry :72–74). CONFIRMED. 184349's result: "SELFTEST: ALL PASS (440 of 440)", exit 0, 13 s;
    `raw/selftest_err.txt` 0 bytes; `raw/selftest_out.txt` 441 lines, `3376e2d4…cf61`; its lines by
    section 271, 3 and 166 (`jq -n`: 440); the four (a) cases at :395–398 and the printer's case at :432 by
    `grep -n`.

19. Step 4 (entry :75–76). CONFIRMED. 184373 and 184379: exit 0; 13 lines; "cmp: EQUAL to W1''s
    hashes_out".

20. Step 5 and the kills (entry :77–82). CONFIRMED. The first task's output file and `raw/mutants_*.txt`:
    the line as quoted, exit 0, 79 s, err 0 bytes. `wk1/runs/summary.json` by `jq`: each kill n_fail 1, its
    first kept FAIL its expect, its tail "SELFTEST: 1 FAILED (439 of 440 passed)". `wk1/mutants_wk1.spec`
    and `wk1/tmp/check_mutants.txt`: k1a :1085, k1b :527 (1e-3), k1c :1080, k1d :1083, k2a :1695.

21. The end-wait's time (entry :83). IMPRECISE. The timer (184409) measured from t0, the pass's start (4 s
    by ps's elapsed time before 184403's "now"), and printed "pid … gone, 80 s after t0" (the second task's
    output); it started after 184403, so 80 s is after the pass's start, not its own. The report (:22–23)
    and the raw say "after t0". Corrected: "The end-wait on the pass's PID, a timer task with a 20 min cap,
    ended on the PID's exit, 80 s after t0, the pass's start by ps's elapsed time; nothing was stopped."

22. The cap and "nothing was stopped" (entry :83–84). CONFIRMED. 184409's command: `kill -0` every 5 s and
    a 1200 s cap that prints and exits; no Monitor or TaskStop call in 183818–186132 (`jq` over tool names).

23. The close check's terms (entry :84–86). IMPRECISE. J 184690 has "ov_1 equals my own rebuild of the
    overlay (diff -rq, 0 differences)", the rebuild being its own archive of BASE with the draft over it
    (J 184211); the rest holds (the laptop, the raws, "My recount of the expects … with my own jq").
    Corrected: "the overlay against its own rebuild".

24. The flags' route (entry :87–89). CONFIRMED. J 184211: "WK1 runs on Code's defaults", "I give the flags
    to the PI for the seat now"; J 184090, its item 3: "carry them in WK2's entry and its windows raw,
    unless the PI routes them sooner".

25. Flag 1, s's side (entry :90–93). CONFIRMED. The quote is the seat raw's item 2. `valence_core/s/runner.py`
    :276–282 (`_say`, the one line), :305–308 (`_new_pause`: id, kind, launch index, also-fired, batch,
    scope, tail, ruling) and :130–162 (a fire's values stay in the record; a binomial's batch in the pause).

26. n's runner's lines (entry :93–94). IMPRECISE. `valence_core/n/runner.py` :483 (with :475's head) and
    :517 print a read; :532 prints "PAUSE fidelity-binomial at the run's end", no read. Corrected: "and n's
    runner printed the kind and the read (for the binomial, "at the run's end"), with no bound and no value".

27. A fidelity ceiling's fired value (entry :96–97; the request :97–98 has the same words). IMPRECISE.
    `valence_core/s/runner.py` :137–140 fires `fidelity-ceiling` on the record's `absdiff`, or a re-run's
    `margin_absdiff`, above the ceiling (`valence_core/s/schema.py` :55, 0.25 nats), not on `rel/TAU`; the
    printer masks `rel/TAU` (runner :279–282; the draft :554). Corrected: "and a fidelity ceiling's fired
    value is the record's `absdiff` (or a re-run's `margin_absdiff`) against the ceiling, a number of the
    fidelity record whose `rel` the printer masks".

28. "the pod session's (b)" (entry :98–99; the message :5, item 71). IMPRECISE. The note (59 lines,
    `dc980a8c…5e13`) holds no "(b)"; the label is the coordinating session's (J 184090: "(b) its section 3,
    fourth bullet, gtime_report.json's class"), on the note's :50–51. Corrected: "With it, the coordinating
    session's (b) on the pod session's by-name note (its section 3, fourth bullet):".

29. The rest of flag 1 (entry :99–101). CONFIRMED. The seat raw :37 (item 3): `gver` starts on exit 0, 3 or
    5 with `gtime.end`; `gtime_report.json` among the records copied back blind. The draft's PAUSE exit is 3.
    The report :78–84: the pause in the report alone; (b) to the seat before W3 unless the PI routes it.

30. Flag 2 (entry :102–103). CONFIRMED. The draft :1074–1085: "equal" within the bound for (a); (b)–(d)
    unchanged; the deviation's form unchanged.

31. Flag 3 (entry :104–105). CONFIRMED. `wk1/mutants_wk1.json`: m00, k1a–k1d, k2a; k1b–k1d one per
    remaining (a) case; `jq -n`: neither 2**-14 nor 2**-13 equals 1e-4, so "<" and "<=" agree on the cases.

32. The windows raw's description (entry :107–115). CONFIRMED. `e1f7d45c…e692` and 1,763 lines; its §1–§7
    at raw :46, :87, :371, :1149, :1382, :1626 and :1741, as listed; its sources and masks as
    `gen_windows_wk2.sh` and `build_idx.sh` read; the BUILD's windows raw
    (`results/raw/2026-12-12_s-step8_windows.txt`, at `1a60528`) labels `w1p/raw/hashes_out.txt` with
    `ec76ae7d…9af1` at :3780, `wk1/raw/hashes_out.txt`'s sha256, and its :3783–3795 equal that file by `cmp`.

33. The values-check raw's description (entry :116–118; @VCRAW@ skipped). CONFIRMED as a description:
    `assemble_wk2.sh` :43–47 copies it under `results/raw/` and lists it in `paths.txt`.

34. The departures' head (entry :121–123). CONFIRMED. RESULTS.md :1017 and :1054 end the close line's
    account at 182580; `acct_wk2.sh` and `locate_wk2.sh` head themselves `acct.sh` and `locate.sh` and print
    counts and record numbers; the request :123–139 and the report :53–76 declare the first two spans.

35. Span 182581–183817, its calls and its `cd`s (entry :124). CONFIRMED. `jq` over `wk2/src/tr_dep.jsonl`:
    124 calls (Bash 79, Edit 24, Read 13, Write 3, update_plan 3, SendMessage 1, ToolSearch 1; `jq -n` 124);
    bare `cd` at 183051 and 183350 by the account's test, each result "Shell cwd was reset to <repo>".

36. "183051 printed W1''s `steps.sh` …" (entry :125–126). FAIL. 183051 is `cd "$SB/step8"` and a listing:
    84 result lines, the home path and the user's name only in the reset line, no scratch path, no session
    id. The print is 183064 (a loop over `w1p/` files, `steps.sh` among them, through the guard-word mask
    alone): its "=== steps.sh" part holds the `R=` and `B=` lines naming the repository root and the scratch
    root, so the home path, the user's name and the session id. Corrected: "183064 printed W1''s
    `steps.sh` masked for guard words only, …", the rest as written. Observation 2.

37. The scoped status (entry :126–128). CONFIRMED. 183179's command:
    `git -C "$R" status --porcelain -- scripts/s_sessions.py`.

38. Thirty results naming the user (entry :128). CONFIRMED. `jq` over the span's "user" results (text parts
    joined), the name from `${HOME##*/}`: 30; with the name's path forms removed: 0.

39. The two scans, the dry run, the eleven reads (entry :128–130). CONFIRMED. 182587 and 182601 hold
    `/\/memory\//` in `awk` patterns; 183473 runs `steps.sh` place 0 (its `git archive`); the transcript is
    read at 182581, 182587, 182635, 182641, 182689, 183483, 183496, 183501, 183507, 183520 and 183526.

40. Span 183818–184565 (entry :131–134). CONFIRMED. 77 calls (Bash 37, update_plan 12, Read 12, Edit 8,
    ToolSearch 3, SendMessage 2, wrap_up 2, Write 1; `jq -n` 77); six transcript reads; one `find` (184537)
    over the scratch root for `acct*.sh` and `locate*.sh`, pruning ckpt, reports, `ov_*`, `ova_*`, runs and
    tmp; 13 results naming the user, none outside a path; the file tools on the request (183857, 183877,
    183900, 184281), `steps.sh` (184283), `NOTES.md` (184061, 184063, 184169) and the memory folder;
    ToolSearch "select:Monitor,TaskStop" at 184434.

41. Span 184566–186132's tally (entry :135). CONFIRMED. 156 calls: Bash 86, Edit 29, Write 16, Read 14,
    update_plan 9, SendMessage 1, wrap_up 1 (`jq -n` 156).

42. The report's calls, the memory folder, scratch (entry :136–139). CONFIRMED. 184591 (the sha256 list),
    184605 (Write), 184619 (checks), 184625 (SendMessage), 184641 (check); `NOTES.md` by Edit twice; Edit 3
    and Read 3 in the memory folder; every other Write, Edit and Read path in scratch.

43. `git rev-parse --short` (entry :139–140). IMPRECISE. 184577 runs it on HEAD and on origin/main; 184733
    on HEAD alone. Corrected: "`git rev-parse --short` of HEAD and origin/main (184577) and of HEAD
    (184733)".

44. The other forms outside item 1 (entry :140–143). CONFIRMED. 185462 rev-parses `059e1a5`, `1a60528` and
    `3c85e72`; 185088, 185201 and 185228 `git show 1a60528:` the BUILD's windows raw; 185483 writes HEAD's
    driver to `sbuild/tmp_head_driver.txt` in its first branch, so its `||` branch (the `wk2/tmp/` copy)
    never ran; 185496 prints "the stray copy in sbuild/ equals HEAD's driver"; no `rm` in the span.

45. The stand-in tool (entry :143–146). CONFIRMED. `standin_wk2.sh` :26–35 holds the six `git show`s as
    listed; `init`, `add`, `commit`, `update-ref` and `commit-tree` act on the template or a scenario's copy
    (:18, :24–38, :61–90); `place_wk2.sh`, `gate_wk2.sh` and `verify_wk2.sh` (:11–12) and `fill_wk2.sh`
    (:17–20) take the stand-in from `WK2_STANDIN_REPO` and refuse a stand-in kit without it. The repository
    now: HEAD `059e1a5`, nothing staged (`git diff --cached --name-only`).

46. Fifty-eight results naming the user (entry :146–147). CONFIRMED. As item 38: 58; outside a path 0.

47. The coordinating session's id and title in results (entry :147–150). IMPRECISE. The id (read from
    `wk2/src/idx_in.jsonl` into a variable, never printed) is in the results of 184625, 184808, 184834 and
    184987; the title is in those of 184625, 184808 and 184987, not of 184987 alone. Corrected: "…: a view
    of W2's windows-raw builder with its mask lines (184808) and the builder's `bash -x` trace (184987),
    each also printing that session's title, the index build's listing of the messages (184834), and the
    app's receipt for the report's message (184625), which names the title too".

48. The errors printing the scratch path (entry :150–151). CONFIRMED. 184955 and 185003: the builder fails,
    then the leak scan's `grep` finds no raw; 184967: the trace's redirect into a missing folder; the scratch
    root in 13, 12 and 2 result lines.

49. Thirty reads; no interpreter, guard word, bare `cd`, `rm` or `find` (entry :151–153). CONFIRMED. The
    account's classes by `jq` over the span: 30, 0, 0, 0 (the `cd`s of 184591 and 185299 sit in
    subshells), 0, 0; `find` only as pattern text at 185984 (observation 4).

50. Committed by path (entry :154). CONFIRMED. `wk2/commit/paths.txt`: the driver, the two raws and
    RESULTS.md; `expected_status.txt`: M, A, A, M; `assemble_wk2.sh` :45–47.

51. The commit-time count (entry :154–155; the message :7). NOT CHECKABLE: a count at a commit not yet
    made. `gate_wk2.sh` :28–44 fails closed on each class (the home path, the user's name and its bracketed
    pieces, the uid's temporary folder, the session id and its first part, a UUID, a session's local id, a
    call id); over the frozen entry, raw and message each class counts 0 now (item 77).

52. Next (entry :156–159). CONFIRMED. PI raw :27–28 (item 5) and :38 (item 8, "[yours]"); origin/main at
    `3c85e72` (`git log --format=%h -n 1 origin/main`), so a push carries `1a60528` and `059e1a5`; the seat
    raw :11 and :59 (W3's sets frozen before the sitting); the note :44–53 (its section 3) and :55 (W1b
    asked once W3's sets are frozen).

53. The entry as its template filled (the brief's §1.A). CONFIRMED. `entry_template.md` with @ACCT3@ from
    `acct3.md` by my own `awk` and @WR@ ("`e1f7d45c…e692`, 1,763 lines") by `sed`, into `cmp -` with the
    entry: equal; `assemble_wk2.sh` :33–34 fills them so; no file written.

54. Unfinished text in the entry. CONFIRMED. @DATE@, @PARENT@, @VCRAW@ and @VCTEXT@ once each; no other
    `@…@`, no TODO-like word, no doubled word.

### B. The windows raw

55. Its sha256 and size. CONFIRMED. `e1f7d45c…e692`, 1,763 lines, 131,363 bytes; equal by `cmp` to
    `wk2/commit/files/results/raw/2026-12-12_s-step8-kit_windows.txt`, whose sha256 `files.sha256` lists.

56. The head (raw :1–45). CONFIRMED. Equal by `cmp` to `windows_head.md` with @LAST@ = 184884, masked.

57. The masks (raw :20–31). CONFIRMED. `mask.sed` (17 lines) equals my own rebuild from the environment,
    `wk2/src/idx_in.jsonl` and `idx_notif.jsonl` by `cmp` (nothing printed); the head names its sixteen
    kinds, the coordinating session's id in two forms.

58. §1 (raw :46–85). CONFIRMED. The 28 files' sha256s and lines regenerated, equal by `diff`; the five
    tools equal to `w1p/`'s by `cmp`; `wk1/raw/hashes_out.txt` equal to `w1p/raw/hashes_out.txt`.

59. The call blocks. CONFIRMED. 20 calls (184323, 184340, 184349, 184357, 184373, 184379, 184387, 184403,
    184409, 184441, 184453, 184467, 184473, 184481, 184500, 184529, 184537, 184591, 184619, 184641): each
    command and result equal to the transcript's after the masks (`jq` into `sed -E -f` into `diff`); the
    descriptions and background flags as labelled.

60. Messages, notices, task outputs. CONFIRMED. Sent: 183925 (27 lines), 184519 (1), 184625 (88; equal by
    `cmp` to the report); received, between the tags: 184090 (74), 184211 (27), 184690 (10); the notices
    184491 and 184494; the two output files (6 and 3 lines) equal to `wk2/src/tasks/`'s copies and to the
    session's task files.

61. Whole files (§2, §5, §6). CONFIRMED. The request, `steps.sh`, `kit.sha256`, `drafts.sha256`,
    `mutants_wk1.spec`, `mutants_wk1.json`, `raws_wk1.sha256`, `raw/mutants_out.txt`,
    `tmp/check_mutants.txt` and `runs/summary.json` equal; each label's sha256 and lines by `shasum` with
    `cut`, and `wc -l`; the exit and elapsed block equal; `summary.json`'s missing final newline declared
    (raw :1669–1670).

62. §6's self-test text (raw :1628–1633). CONFIRMED. The three err files 0 bytes; 184441 without its first
    line and 184453, numbers stripped, equal `raw/selftest_out.txt` (441 lines) by `cmp`.

63. §7 (raw :1741–1763). CONFIRMED. Recounted with `grep -c` over raw :1–1740: equal by `diff`.

64. The labels and prose of §2–§6. CONFIRMED. Records, line counts, descriptions, "run in the background",
    "(lines 1-215)", "(lines 216-441)", "6 lines" and "3 lines", and the §5 labels.

65. "two reads of Code's design log and of W1''s folder" (raw :34–35). IMPRECISE. 184303 read the design
    log and listed `wk1/`; 184307 read it and listed `w1p/` and `w1p/raw/`. Corrected: "two reads of Code's
    design log, with listings of the kit's folder and of W1''s folder, before step 1 (records 184303 and
    184307)".

66. The other calls not shown (raw :35–40). CONFIRMED. 184415 and 184428 read `kills_v2.sh`; 184434 and
    184506 are ToolSearch; 184551 printed the account tools' text (three lines with the user's name in
    bracketed pieces; its two other lines naming the user are a path); 184557, 184571 and 184577 the
    account; 184605 the report's Write.

67. `wk1/raw/hashes_out.txt` and W1''s tools (raw :41–44). CONFIRMED. W1''s file by `cmp`, whole in the
    BUILD's windows raw, whose head (:32–34) declares the line naming an adapter file (observation 3); the
    five tools whole in its §6 (three under `w1/` names, :4836–4954; the mutation harness and `kills_v2.sh`,
    :5120–5249), each block equal by `cmp` to `w1p/`'s file; the mutation list and spec in §5.

### C. Consistency

68. The entry, the raw, the message and RESULTS.md at HEAD. CONFIRMED but for items 21, 23, 28 and 71.
    RESULTS.md :259 (the request `d4780ecc…f220`, 156 lines), :264–266 (the flags' route) and :268–271 (flag
    1 restated with (b)'s consequence) agree with the entry; the message's facts are the entry's.

### D. The message

69. Its form. CONFIRMED. 9 lines; line 2 empty; no byte outside space to tilde (`LC_ALL=C` `grep -c
    '[^ -~]'`: 0); no slash (0); the last line the co-author line the gate requires; equal by `cmp` to
    `msg_template.txt` with @ACCTEND@ = 186132 and to `wk2/commit/msg.txt`.

70. Lines 1 and 3. CONFIRMED. The subject is the entry's head; TINY_BOUND = 1e-4 and four cases; the
    printer masking its field as <blind>, fail-closed, with a case; (b)-(d) bitwise; the pause lines, the
    runner, its report, the package and the closure unchanged; WK1 granted on 059e1a5 over an overlay of
    1a60528; 440 of 440; W1''s hashes; 5 killed of 5 after the null mutant (items 1 and 9–20).

71. Line 5's flags. IMPRECISE. "carries the seat's three flags": the flags are Code's, for the seat (entry
    :87; J 184211, "Your FOR THE SEAT flags"), and "(b)" as in item 28. Corrected (ASCII, no slash):
    "carries Code's three flags for the seat (the pause lines, with the coordinating session's (b) on the
    by-name note; site.json's key; the mutants beyond one)".

72. Line 5's rest. CONFIRMED. The four paths (item 50); the raw's contents as listed (items 55–67); the
    entry at the Log's head (`fill_wk2.sh` :87–91: after RESULTS.md's "## Log — Phase 2" at :22 and the
    blank :23), naming the parent and `1a60528` in full; departures through record 186132.

73. Line 7: "Nothing ran on a model, the pod or the volume. Not pushed." CONFIRMED. The spans' tools are
    Bash, Edit, Read, Write, update_plan, SendMessage, ToolSearch and wrap_up; `steps.sh`'s modes are the
    model-free self-test, hashes and mutation pass; origin/main is `3c85e72`. The count: item 51.

### E. Form

74. The entry's lines. CONFIRMED. By the brief's `awk`: one line over 118 characters, :22 (172), a link
    alone, exempt; no tab; no trailing space.

75. The raw's lines. CONFIRMED. Outside fences the widest is 116; 132 fence lines, 66 blocks, balanced; no
    tab.

76. Hashes in prose. CONFIRMED. The entry: sha256s as first 8 … last 4 (eight distinct) or in full (one);
    commits as 7 characters, `1a60528`'s full id once. The raw outside fences: 8 … 4 forms and eleven full
    sha256s in labels.

77. Residue. CONFIRMED. Over the entry, the raw and the message: 0 lines for the home path, the user's name
    (plain, bracketed pieces, letters spaced), the uid's temporary folder, the session id and its first
    part, a UUID, a session's local id, a call id, the coordinating session's id (both forms) and title, and
    a guard word; an email only in the message's co-author line; absolute-path text only in 20 fenced lines
    (commands building paths from the environment, one `grep` pattern, two bracketed forms at raw :137 and
    :1262); no clock time (the raw's two ps elapsed times, 4 s and 76 s, in fences; epoch seconds masked).

### F. The transcript

78. The extracts and manifests. CONFIRMED. `tr_183818_184884.jsonl`, `tr_183818_184834.jsonl` and
    `tr_dep.jsonl` equal by `cmp` to J's lines 183818–184884, 183818–184834 and 182581–186132 (3,552
    lines); `frozen_v1.sha256`: 21 OK; `src_v1.sha256`: 9 OK.

79. The indices. CONFIRMED. `idx_use.jsonl` (110), `idx_res.jsonl` (109: "user" records, text parts joined
    as `build_idx.sh` joins them), `idx_in.jsonl` (3: 184090, 184211, 184690) and `idx_notif.jsonl` (2:
    184491, 184494) equal my own `jq` rebuild from the extract (`jq -S -c`, `diff`).

## Observations

1. The brief checks the relay at J 182443 "through the extract", but `tr_dep.jsonl` starts at 182581; I
   read J 182443 itself, its text between the tags alone (departure 1).
2. The request :127 names the same record, 183051, for the `steps.sh` print (item 36); the raw's §2 copies
   the request faithfully and needs no change; the request went as sent.
3. Raw :42–43, "where its closure line, which names an adapter …": the line naming that file is
   `hashes_out.txt` :5, one of the closure's eleven file lines, while the entry (:75–76) calls :13 "the
   closure"; "where a line of its closure, which names …" would not read as :13.
4. `locate_wk2.sh`'s find class matches pattern text in 185984's command (a `jq` scan of Code's own
   account), not a command; the entry's "no `find`" holds for commands.
5. @PARENT@'s form B says "the coordinating session's commit"; `fill_wk2.sh` checks its parent and its
   paths (:38–41), not its author; "(RESULTS.md and `results/raw/` only)" holds as "at most".
6. 184500's command types the two background tasks' ids (their folder from the environment); the raw masks
   them as `<bg-1>` and `<bg-2>`; the form notes ask identifiers bracketed or from the environment; the
   entry's departures do not name it (completeness not judged).
7. Raw :1633 ends "checked at assembly. Whole:" and the next line is `wk1/raw/mutants_out.txt`'s label with
   its own colon; "Whole:" reads as dangling.
8. The "(b)" is named three ways: the pod session's (entry :98, message :5), the by-name note's (raw :34;
   the report :74 and :78, copied at raw :1335), and "its (b)" in RESULTS.md :268–269; J 184090 sets it.

## Commands, by kind

- Shell tools in the Bash tool: `shasum -a 256` (and `-c` on the two manifests), `cut`, `wc`, `cmp`,
  `diff`, `sed`, `awk`, `jq` (`-n` for arithmetic), `grep` (by its full system path), `head`, `tail`,
  `sort`, `uniq`, `tr`, `fold`, `paste`, `cat -n`, `printf`, `echo`, `id -u`, `ls` (names only).
- git, read forms: `git log --format=…` (ids, subjects, parents; `-n 1`; `-- <path>`); `git rev-parse
  HEAD:<path>`; `git hash-object`; `git show <rev>:scripts/s_sessions.py` (the driver at a named commit);
  `git diff --cached --name-only`.
- The Write tool once, for this report: refused (departure 7); no Edit. No interpreter; no script, steps
  file, builder, fill, checker or self-test run; nothing on a model, a pod or a volume; no network. No output
  of mine was kept in a file by the app.

## Departures

1. J 182443 read directly, outside `tr_dep.jsonl` (observation 1), its text between the tags alone.
2. A names-only `ls` of `wk2/` (naming `out/`, `tmp/` and `standin/`, none opened) and of `wk2/vc/`
   (naming two earlier briefs and a stub, none opened).
3. `cmp` of three files in `wk2/tools/` with their frozen copies (equal): that folder is not among the
   brief's §2 sources.
4. In my console only, nothing here: a two-folder `ls`, two `cmp` mismatch lines and one `jq` error printed
   the scratch path whole; a `grep` of the BUILD's windows raw for "adapter" printed three list lines naming
   files in the package's adapter folder (guard word masked; nothing opened or listed).
5. `cd` before some commands (the frozen and `src/` folders for the two `shasum -c`; the repository root),
   some in the main shell.
6. One `grep -E` with a repetition count over 255 failed and printed nothing else; re-run under the limit.
7. The Write tool refused this report's file ("Subagents should return findings as text, not write report
   files"), so `wk2/vc/report_v1.md` was not written; this report goes back whole as my final message, its
   sha256 and lines taken by `shasum`, `cut` and `wc -l` over the text from a heredoc, no file written.

## Code's dispositions

Each finding was re-checked at its source before it was applied: the entry, the windows raw and the message by
reading; the draft and the two runners at their lines; the transcript by `jq` over its records, masked. The
report's line numbers are the freeze's (the entry `aaf0e4f8…ffc2`, 160 lines; the windows raw `e1f7d45c…e692`,
1,763 lines); the entry's changes are named by its bullets.

- **Item 36 (FAIL):** applied as proposed (the first span): 183051 is the bare `cd` into `step8/` with name-only
  listings (84 lines; the user's name only in the app's reset line, no session id); 183064 is the loop over W1''s
  files that printed `steps.sh` masked for guard words only (its "=== steps.sh" part from its line 11; the user's
  name on two lines, the session's id on one). WK1's request (its line 127) names 183051 too; it went as sent, and
  the windows raw copies it (observation 2).
- **Item 51 (NOT CHECKABLE):** no change: the count is made at the commit by the gate (call 3, each class 0 or the
  window ends) and read again after it.
- **Item 12 (IMPRECISE):** applied as proposed (item 2 (i)'s bullet): the draft's :1366–1367 print the masked line
  only when `BLIND_FIELD` matched once and the line names "rel/TAU" once. The entry's quote check no longer holds
  WK1's request's wording of the rule (`quotes_wk2.txt`, its quote 17, dropped); the request went as sent.
- **Item 21 (IMPRECISE):** applied as proposed (WK1's steps bullet): the timer (184409) took t0 as 184403's printed
  time less the pass's 4 s of elapsed time by `ps`.
- **Item 23 (IMPRECISE):** applied as proposed (WK1's steps bullet): 184690 has "my own rebuild of the overlay".
- **Item 26 (IMPRECISE):** applied as proposed (flag 1): `valence_core/n/runner.py` :483 and :517 print the kind
  and the read; :532 prints "PAUSE fidelity-binomial at the run's end".
- **Item 27 (IMPRECISE):** applied as proposed (flag 1): `valence_core/s/runner.py` :137–140 fire
  `fidelity-ceiling` on the fidelity record's `absdiff`, or the check's `margin_absdiff`, above the ceiling
  (`C_BOUND`, 0.25 nats, `valence_core/s/schema.py:55`); the per-call line prints the record's `rel` over `TAU`
  (:279–282), the one field the printer masks (the draft :1363–1365: a line without "rel/TAU" prints as written).
  The flag's question stands; its premise changes: a pause line printing a ceiling's fired value would print a
  number of the read that the printer does not mask. WK1's request (its lines 97–98) has the old words and went as
  sent, and the coordinating session gave the flags to the PI from it; Code's report does not repeat them.
- **Item 28 (IMPRECISE):** applied as proposed (flag 1), and in the message (item 71) and the windows raw's head
  (observation 8): record 184090, its line 7, sets the label, "(b) its section 3, fourth bullet,
  gtime_report.json's class"; the note's section 3 (its lines 44–53) holds that bullet at 50–51, unlabelled.
- **Item 43 (IMPRECISE):** applied as proposed (the third span): 184733 runs `git rev-parse --short HEAD` alone.
- **Item 47 (IMPRECISE):** applied as proposed (the third span). By `jq` over the four results, counts only: the
  coordinating session's id on one line each of 184625, 184808 and 184987 and on three of 184834; its title on one
  line each of 184625, 184808 and 184987, on none of 184834.
- **Item 65 (IMPRECISE):** applied as proposed (the windows raw's head): 184303 listed `wk1/`; 184307 listed `w1p/`
  and `w1p/raw/`.
- **Item 71 (IMPRECISE):** applied as proposed (the message's line 5), ASCII and without a slash.
- **Observations.** 1, no change (the relay, 182443, lies before the departures' extract; the brief's wording).
  2, no change (item 36; WK1's request went as sent). 3, applied (the windows raw's head: "where a line of its
  closure, which names …"). 4, no change (the entry's "no `find`" is about commands; 185984's is pattern text in a
  `jq` scan of Code's account). 5, no change (the fill refuses any base but the one the grant names; "only" reads
  as "at most"). 6, applied (the second span): 184500's command typed the two background tasks' ids, in their
  output files' paths, where the form notes ask identifiers bracketed or from the environment; the windows raw
  masks them. 7, applied (the windows raw's §6: "The other raw files follow, each whole."). 8, applied where Code's
  text carries the label (the entry's flag 1, the message, the windows raw's head); the copied texts keep theirs.
- **V1's departures** are its report's seven. Code's screen of the subagent's own transcript (the head above)
  finds no write but the refused one.

After V1, and read by no blind check:

- The coordinating session's check of WK1's report (Code's record 186636: PASS, with one addition, ten calls the
  second span's account left out) and its two corrections to that check (record 186809: 183879 one write in Code's
  scratch, the other nine read-only; 184551's five lines naming the user, twice in a path and three of bracketed
  patterns alone), which it asked to stand beside the check: whole in the windows raw's §4, as W2's raw holds the
  check of W1''s report. The raw is rebuilt from `wk2/src2/` (`build_idx_v2.sh`: the same slice and indices, equal
  by `cmp` to `wk2/src/`'s, with the two messages added to the arrivals) and is now `fe2fa0c2…2c93`, 1,800 lines:
  its head (the two records; items 65 and observation 3; 184551's description completed with the transcript path),
  §4 and §6 (observation 7) changed, its §7 counts unchanged.
- In the entry: the second span's ten calls in the coordinating session's words, as Code checked them at their
  records (183879's write in scratch; 183872's count in `valence_core/n/hftiny.py`), 184551's bracketed patterns
  and 184500 (observation 6); the WK1's steps bullet's last sentence (the check of the report); flag 1's last
  sentence (the coordinating session checked (b)'s citations and gave it to the PI with the flag); the raws
  bullet's §4; the departures' head, which names WK2's request for Code's calls after the third span. In the
  message: line 5's list of the windows raw.
- The entry's quote check: 22 quotes, each found once in its source and in the entry (quote 17 dropped, item 12).
