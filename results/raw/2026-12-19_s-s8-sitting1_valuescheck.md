# s steps 8 and 9 — the write-up (W5): the blind values-check (code → design)

*n-build, assembled in scratch by `build_vcraw_w5.sh` (no interpreter but `shasum`). Two blind values-checks, A
and B, ran at the same time, each on its own brief, on the drafts as frozen in `e/vc/frozen_v1/`, whose manifest
(`frozen_v1.sha256`, `a11862f7…4a61`) names 12 files: the two entries as frozen for the check (E1, W3's; E2, the
sitting's), the commit message, and nine files of the tools that build the windows raws and the review raws, stage
the raws and assemble RESULTS.md; on the windows raws' sources as frozen (`e/vc/src_v1.sha256`, `e22cd7d2…bdf6`, 19
files: each window's slice of n-build's transcript and its four indices, the two masks files and the two windows
raws as built, the extract of E2's last span of departures, and the four records of W3's two launch reviews); and
on the 65 raws staged in `e/stage/` under their committed names (`e/stage.sha256`, `d29e8552…898e`). A checked E1
and W3's raws, on the brief `e/vc/brief_A.md` (`4e0890b6…b282`, 219 lines); B checked E2, the sitting's raws, W4's
windows raw and the message, on `e/vc/brief_B.md` (`8d2fc22a…4820`, 254 lines). Both briefs are whole below, and
so are the two prompts as sent, each of which named its brief by a path built from the environment and by its
sha256. The subagents ran with no interpreter but `shasum`, `jq` and `bc`, and nothing ran on a model.*

Each brief asked its subagent to write no file and to return its report as its final message, between two marker
lines, at most one line before the first: the form the kit's values-check came to after the app refused a subagent's
report file. Code wrote each report out of its hand-back in the session's transcript with `jq`
(`e/vc/x/extract_vc.sh`), two ways that agree byte for byte: the hand-back's plain report field, and its message, in
which the app indents each line of the subagent's text by two spaces (taken off with `sed`). Each report below is
the lines strictly between the markers, as the subagent gave them: A's, 384 lines, sha256 `975e0e04…378a`; B's, 313
lines, sha256 `b8a4b33d…1a4a`. B's hand-back had one line before its first marker, a summary of what it checked,
which is not part of its report. Neither wrote a file (each checker's own transcript, by `e/vc/x/vc_writes.sh`: Bash
calls alone, then the hand-back). The two windows raws committed beside this one were rebuilt after the check from
corrected heads; the dispositions' last part lists every change made after the freeze. Code's dispositions follow
the two reports.

## A. The brief, whole (`e/vc/brief_A.md`)

````text
# s steps 8 and 9 — the write-up (W5): blind values-check A, W3's entry and its raws

You are a blind values-checker. Code (the n-build session) drafted, in scratch, two RESULTS.md entries for one
commit: E2, sitting 1 on n's box (steps 8 and 9 of PROPOSAL-s v0.2), and E1, W3 (the chain set v1 in its
model-free window on the laptop). With them: the raws the commit adds under `results/raw/`, staged in scratch under
their committed names, and the commit message. A second checker, B, checks E2, the sitting's raws and the message
at the same time. You check E1 and W3's raws. You did not write any of them. You change nothing and write no file:
you return your report as text (§3.1, §4).

Paths, from the environment (set them in each command that needs them; never type an identifier):

    R="$HOME/Documents/code/jspace-lab"; P=$(printf '%s' "$R" | tr '/' '-')
    S8="/private/tmp/claude-$(id -u)/$P/$CLAUDE_CODE_SESSION_ID/scratchpad/s/sbuild/step8"
    E="$S8/e"; F="$E/vc/frozen_v1"; ST="$E/stage"; W3="$S8/w3"
    J="$HOME/.claude/projects/$P/$CLAUDE_CODE_SESSION_ID.jsonl"

R is the repository (HEAD `979b258`); S8 is Code's scratch for step 8, outside it; F is the freeze you check; ST
holds the 65 raws staged under their committed names; W3 is W3's folder; J is the session's transcript, one JSON
record per line, record N = line N (read only as §1.G allows). If `$F`, `$ST` or `$J` does not exist, stop and say
so.

## 1. What you check

First, the manifests: from inside F, `shasum -a 256 -c ../frozen_v1.sha256` (12 files); from inside E,
`shasum -a 256 -c vc/src_v1.sha256` (19 files); from inside ST, `shasum -a 256 -c ../stage.sha256` (65 files). If
one differs, stop and say so.

**A. The entry,** `F/E1.md`, whole, every line: each claim against its sources (§2) — each number, count, hash,
line count, quote, path, line reference, check, mutant or case id, date, order, attribution and characterization.
- A quoted string must occur verbatim in its source (allowing only a line break inside the source, and `[...]` or
  `…` where the entry marks an elision).
- An abbreviated hash (first 8 … last 4) must match the full sha256 of the file it names: compute it with
  `shasum -a 256` and compare with `cut`, never by eye. A hash given in full must equal the file's. A commit named
  by a hash must be the commit the entry says (`git log --format='%h %s' -n 1 <hash>`).
- The raws E1 names: each staged in ST under the name E1 gives, at the sha256 and line count E1 gives. The set's
  seven: each equal by `cmp` to its file in `W3/set/` and at the seal's sha256 (`W3/win/raw/seal_out.txt`, its
  `set/` lines); E1's statement on the guard words two of them hold, by counts only.
- W3's figures (steps, exits, counts, times, the seal): against W3's raw files (`W3/win/raw/`), the window's files
  (`W3/win/steps_w3.sh`, `W3/win/names_w3.py`, `W3/win/w3_files.sha256`), the request (`W3/req/request_w3_v1.md`),
  the report (`W3/rep/report_w3_v1.md`), the coordinating session's messages as Code saved them, masked
  (`E/msg/m_196201.txt` the grant, `m_197014.txt` the close check, `m_197065.txt` the check of the report,
  `m_197920.txt` its answer to the write-up plan, which took E1's two corrections), and the windows raw (B).
- The dry runs and the harness's runs: against `W3/win/test_set2/`, `test_raw2/`, `test_set3/`, `test_raw3/` and
  `W3/runs/` (list each name-only first), and the request's account of them.
- The launch reviews: against `W3/review/` (the briefs, the reports, the dispositions) and the review raws (D).
- The authority's quotes: against the PI's routing raw and the seat's raw in `R/results/raw/` (E1 names both).
- The flags ("For the seat" and "For the PI"): against the request's "FOR THE SEAT" section, the report, and each
  file and line they cite (in the repository at HEAD, unless E1 says otherwise).
- The departures: E1's two spans are the request's and the report's accounts. Check that E1 says what they say,
  with their counts (`W3/req/request_w3_v1.md`, `W3/rep/report_w3_v1.md`); do not recount J for them (the
  coordinating session recounted both).
- E1's statements about the sitting or about E2 ("the entry above"): against `F/E2.md` where E2 gives them.
- The one token `@DATE@` is a placeholder filled at the commit window: not a claim. Report any other unfinished
  text.

**B. The windows raw, faithful,** `ST/2026-12-13_s-step8-w3_windows.txt` (equal by `cmp` to `E/out_w3/windows.txt`),
whole:
1. Each line naming a file with its sha256 or line count: equal to the file's (compute each).
2. Each fenced block or quoted text: it equals its source after the masks the raw's head declares, and nothing
   else changed. Apply the masks yourself with `sed -E -f "$E/out_w3/mask.sed"`, then `cmp` or `diff`; never print
   `mask.sed` or a line of it, since its patterns hold identifiers. Sources: W3's files (by the W3-relative or
   S8-relative path the raw gives); the extract in `E/src_w3/` and its four indices (each checked against J,
   §1.G); and, for each call block, the call's input and result in the extract. Check every block; do not sample.
   Where the raw names a file instead of copying it (`win/raw/selftest_out.txt`, `win/raw/hashes_out.txt`), check
   what the raw says of it (`S8/wk1/raw/` and `S8/w1p/raw/` hold WK1's and W1''s files).
3. Each statement in the raw's own prose (its head, notes and the labels before each block): true against the
   sources, as in A. The head's list of calls not shown: each record named is a call of the kind it says.
4. Read the builder (`F/tools/gen_w3win.sh`), its library (`F/tools/lib_win.sh`), the head it includes
   (`F/tools/head_w3.md`) and the index builder (`F/tools/idx_e.sh`): check that the raw holds what the builder
   writes, and that the masks the head declares are the masks the builder applies. Recount §7 with
   `/usr/bin/grep -c` over the raw's lines above §7. Do not run any builder.

**C. The request and the report,** `ST/2026-12-13_s-step8-w3_request.md` and `ST/2026-12-13_s-step8-w3_report.md`:
each equal by `cmp` to the file sent (`W3/req/sent_w3_v1.txt`, `W3/rep/sent_report_w3_v1.txt`) and to the
`SendMessage` call's `input.message` in the extract, J record 196143 for the request and 196948 for the report,
taken with `jq -j` into `cmp` (never printed whole). E1's line and sha256 figures for them.

**D. The two launch-review raws,** `ST/2026-12-13_s-step8-w3_launch-review-v1.md` and `-v2.md`, whole: each
section's fenced text equal to its file in `W3/review/` (the dispositions, the report, the brief), the brief's two
path lines excepted, masked as the raw's head says (`diff` shows exactly those lines and nothing else). Each report
against its hand-back: `E/src_rev/rec_191586.jsonl` (v1) and `rec_194137.jsonl` (v2), the report being the lines
strictly between the markers `---- REPORT BEGINS` and `---- REPORT ENDS` of the hand-back's plain report field
(`.origin.handbackReportText` on a "user" record, `.attachment.origin.handbackReportText` on an "attachment" one),
compared by `cmp`. The Agent calls, `E/src_rev/rec_190807.jsonl` and `rec_193042.jsonl`: read only their tool_use
blocks' `name` and `input.subagent_type`, `input.description` and `input.run_in_background` (never print
`input.prompt`: count in it with `/usr/bin/grep -c` if a claim needs it). Each raw's head (record numbers, agent
kind, totals, line counts, sha256s): true. Read the builder `F/tools/gen_reviews.sh` (do not run it).

**E. Consistent.** E1 against the windows raw, the request, the report and the review raws (each figure two of
them give), against E2 where E1 cites it, against the commit message (`F/msg_v1.txt`) where it states W3's facts,
and against the repository's committed text it cites. Report any inconsistency, even between two true statements.

**F. Form,** over E1, the windows raw and the two review raws: every line of E1 at most 118 characters (a line
holding only a link is exempt), counted as characters, not bytes (macOS `awk`'s `length()` counts bytes: use
`LC_ALL=C awk '{t=$0; n=gsub(/[\200-\277]/,"",t); c=length($0)-n}'`); in the raws, the same outside the fences
(lines starting with four backticks toggle a fence); fences balanced; no tab characters; hashes in prose only in
the first-8…last-4 form or in full; no user or session name or id, agent id, the app's task or tool-call id, email
address or clock time; no absolute local path but in a copied command whose path is built from the environment
(`$HOME`, `$(id -u)`, `$CLAUDE_CODE_SESSION_ID`); and no guard word (§3.4) anywhere but as E1 declares for the
set's raws (the windows raw shows each as `<g>`). The request and the report raws are as sent: check them for
identifiers only. The tools in `F/tools/` are scratch tools no commit holds: read them for what they do, but do not
hold them to these form rules. For residue counts never type the user's name or an id: use `"${HOME##*/}"` for the
name, `$CLAUDE_CODE_SESSION_ID` for this session's id, and, for the coordinating session's, the `from` attribute of
the first message in `E/src_w3/idx_in.jsonl`, taken into a shell variable with `jq` and `/usr/bin/grep -o`, never
printed.

**G. The transcript.** You may read J only so:
- First check the extracts: `E/src_w3/tr_196143_196970.jsonl` must equal J lines 196143–196970, and each
  `E/src_rev/rec_N.jsonl` J line N (N = 190807, 191586, 193042, 194137): `sed -n 'A,Bp' "$J" | cmp - <extract>`.
  `E/src_w3/idx_in.jsonl`'s last two lines are J records 197014 and 197065, after the slice: check each against
  `sed -n 'Np' "$J"` through the same filter (read it in `F/tools/idx_e.sh`). Then read the extracts in J's place.
- `idx_use.jsonl` (`rec`, `id`, `name`, `input`): each line a `tool_use` block of the record `rec`, with that `id`,
  `name` and `input` (compare with `jq -S`). `idx_res.jsonl` (`rec`, `id`, `text`): the `tool_result` block for
  `id` on record `rec`, its `content` (a string, or an array whose `text` fields join with a newline) equal to
  `text`. `idx_in.jsonl` (`rec`, `kind`, `text`): record `rec` holds that text. `idx_notif.jsonl` (`rec`, `task`,
  `text`): record `rec` holds that `<task-notification>` text for that task.
- On a record of type "assistant", read only its `tool_use` blocks' `name`, `id` and `input`; on any other record,
  only its `tool_result` blocks' `tool_use_id`, `is_error` and `content`, the text of a `<task-notification>` (in
  `.message.content` or `.attachment.prompt`), the text between `<cross-session-message …>` tags, and a hand-back's
  report field (D). A record of another type (such as "api-request-blob", which repeats earlier messages after a
  compaction of the session) is neither a call nor a result. Never print a whole record, and mask what you print
  (§3.4, §3.7).

## 2. The sources (all read-only)

In scratch: F and its manifest; `E/vc/src_v1.sha256` and the files it names (`E/src_w3/`, `E/src_rev/`,
`E/out_w3/windows.txt`, and `E/out_w3/mask.sed` only through `sed -f`); ST and `E/stage.sha256`; `E/msg/` (the
coordinating session's messages as Code saved them, masked); in W3: `set/`, `req/` (the request, its sent text and
the tools beside them, read only), `rep/` (the report and its sent text), `review/`, `win/` (`steps_w3.sh`,
`names_w3.py`, `w3_files.sha256`, `raw/`, and the `test_set*`/`test_raw*` folders), `draft/`, `pred/`, `standin/`
and `runs/` (each listed name-only before you read a file in it; never a folder whose name begins `ov_`);
`S8/wk1/raw/` and `S8/w1p/raw/` (the two files B.2 names); `S8/sitting1/plan_writeup_v1.md` (the write-up plan).
Nothing in `S8/w4/`.

In the repository, read-only: `RESULTS.md` (by `/usr/bin/grep -n` with fixed, specific patterns, then `sed -n` of
the lines found; do not page through it); `LOCK-s.md`; `LOCK-n.md`; `PROPOSAL-s-operant-in-bk-apparatus-v0_2.md`;
the files under `results/raw/` that E1 or W3's raws name (never a Q-F3 unit's file: §3.5); the code files E1 cites,
by name (`scripts/s_sessions.py`, `scripts/n_sessions.py` and `valence_core/s/*.py`, read through the mask). Git
only by the list of record's item 1 (§3.3), `git hash-object` of a named file, `git show <hash>:<path>` for a file
outside `data/`, and `git log --format='%h %s' -n 1 <hash>`; nothing under `data/`.

## 3. Rules (binding; a breach is a departure you must report)

1. Read-only, and you write no file at all: no Write, no Edit, no redirection into a file (`/dev/null` and
   `/dev/stdout` are not files for this rule), no `cp`, `mv`, `rm`, `touch`, `mkdir`, `ln`, `tee` or `sed -i`, no
   git command that changes anything. Use pipes and process substitution, never a temporary file. If a command's
   output passes the tool's display limit and the app keeps it in a file of its own, do not open that file; say so.
2. No interpreter: none at all, except `shasum` (a Perl script, allowed by name), `jq` and `bc`; never an
   interpreter's name in a command, a pattern or a comment, not even a version query. Do not run any steps file,
   script, builder, fill, assembly, checker or self-test. Nothing on a model, a pod or a remote volume; no network.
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
   everywhere; identifiers bracketed or from the environment; a reviewer writes its report alone (here you return
   it as text, §4, and Code writes it out). No tree-wide content search at all in this check (Q-F3's VERDICTS
   waits): search only named files. Use /usr/bin/grep (the shell's grep is a different program); BSD regex
   repetition counts at most 255; never read `$?` after a pipe. Do not run `git check-ignore` or `git rev-list`
   (outside item 1's literal); count commits with `git log --format=%h A..B` and `wc -l`.
4. **Guard words.** Five words must never appear in any process's argv: the three-letter Apple ML framework's
   name, the lens package's name, the 27B model family's name, the 32B open model family's name, and the Jupyter
   kernel package's name, in any letter case.
   - The Bash tool runs each command as `zsh -c '<the whole text>'`, so a word typed anywhere in a command (a
     heredoc, a path, a comment) is in argv; so is a path or glob the shell expands into one.
   - Match them only with the bracketed, quoted pattern `'[m]lx|[j]lens|[q]wen|[o]lmo|[i]pykernel'` and
     `/usr/bin/grep -i -E`.
   - Never pass a path or glob holding one of them. Never open, list or name `valence_core/adapters/` (a file
     there holds one), the model manifest's folder under `data/`, or `valence_core/m/`. Never use a root-level `*`
     or `*/` glob in the repository, and never glob a folder you have not listed.
   - Mask any command output that may print one, through
     `sed -E 's/[Oo][Ll][Mm][Oo]/<g>/g; s/[Qq][Ww][Ee][Nn]/<g>/g; s/[Mm][Ll][Xx]/<g>/g; s/[Jj][Ll][Ee][Nn][Ss]/<g>/g; s/[Ii][Pp][Yy][Kk][Ee][Rr][Nn][Ee][Ll]/<g>/g'`.
     J's records, the driver, the pod session's records, two of the set's raws and twelve of the sitting's raws
     hold such words; count them with the pattern above rather than print them. Use the Read tool only on a file
     that holds none (count first); read the others through `sed -n` and the mask.
5. Scope of reads: F, the manifests, this brief and the sources §2 names, and J only as §1's part "The transcript" allows; nothing else.
   Never open, list or glob a folder whose name begins `ov_`. The Q-F3 unit's files are closed to you: never name,
   list, read or search them; its unit name never appears plain in argv (bracket it, `'[m]f3'`, or keep it out).
   Nothing under `R/data/` beyond what §2 allows. The memory folder and every other session's files are closed.
6. **Two closed classes.**
   - The held two, the stage logs `gtime.log` and `gtime.err` that the copy-back brought (in `S8/w4/in/copy/`, and
     wherever else a copy sits), stay unread for the seat: never open, read, count, hash or list them, and never
     glob `S8/w4/in/copy/`. The one command that may name them is the filter
     `/usr/bin/grep -v -E 'gtime\.(log|err)$'`, which removes their lines from a list before `shasum -c`; never run
     `shasum -c` over W4's seal or any list that names them without it. Check what an entry says of them against
     the lines that give their sha256s, as printed text.
   - The BLIND records (the seven files of the campaign's records class, which stayed on the volume): never type a
     BLIND record's name, nor the name of the volume folder that holds them, in a command or a search pattern. The
     entries and lists name them: read those files whole, by their own names, and compare by `cmp`, by line
     numbers or by counts. (The site trial's staged `…_site-gver-trial-identity.json` is not a BLIND record.)
7. Your report will be committed as a raw in a public repository: no absolute local path, no user or session name
   or id, no agent id, no tool-call or task id, no email address, no clock time. J's records carry all of these:
   quote none of them. Name sources by repository-relative path, by `S8`-relative names (e.g.
   `w3/rep/report_w3_v1.md`, `e/vc/frozen_v1/E1.md`), by staged name, or as "J line N".

## 4. Report

Return the report as your final message, as text: the report alone between a line "---- REPORT BEGINS" and a line
"---- REPORT ENDS", with at most one line before the first marker (your head line) and nothing after the second.
Write no file (§3.1): Code writes the report out from your message, and the values-check raw says so.

The report's first line, as one line:

    # s steps 8 and 9 — the write-up (W5): blind values-check A, W3's entry and its raws (report v1)

Then a head line with counts (items; CONFIRMED, IMPRECISE, FAIL, NOT CHECKABLE; observations) and this brief's
sha256 as you computed it (`E/vc/brief_A.md`), first 8 … last 4. Then numbered items: the claim or block in short,
where (the file and line), the verdict, the evidence (briefly: the command form and its result), and for IMPRECISE
or FAIL the exact corrected wording you propose. Verdicts: CONFIRMED (it matches its source); IMPRECISE (the
substance is right, a figure, anchor or wording is off); FAIL (wrong); NOT CHECKABLE (say why). Then numbered
observations (anything else worth fixing: ambiguity, a missing fact a reader needs, an inconsistency between
files). Then the commands you ran, by kind, and any departure (or "none"). Check every claim and block; do not
sample. Arithmetic with `jq -n` or `bc`. Hashes abbreviate as first 8 and last 4 characters, computed with `cut`,
never by eye. Keep each line of the report at most 118 characters, with no tab characters.
````

## A. The prompt, as sent (with one newline added)

````text
You are a blind values-checker for the n-build session (Code). Your brief is a file in Code's scratch. Read it whole first, with the Bash tool:

    B="/private/tmp/claude-$(id -u)/$(printf '%s' "$HOME/Documents/code/jspace-lab" | tr '/' '-')/$CLAUDE_CODE_SESSION_ID/scratchpad/s/sbuild/step8/e/vc/brief_A.md"; shasum -a 256 "$B" | cut -c1-64; cat "$B"

Its sha256 must begin 4e0890b6 and end b282; if it does not, or the file is missing, stop and say so. Then follow the brief exactly: it is binding, and it says what you may read, what you may run, that you write no file, and how you return your report.
````

## A. The report, as the subagent returned it (`e/vc/x/report_A.md`, written out by Code)

# s steps 8 and 9 — the write-up (W5): blind values-check A, W3's entry and its raws (report v1)
89 items (76 CONFIRMED, 6 IMPRECISE, 3 FAIL, 4 NOT CHECKABLE); 10 observations; brief sha256 4e0890b6…b282

Manifests first, each list through /usr/bin/grep -v -E 'gtime\.(log|err)$' (it removed no line):
frozen_v1.sha256 12 OK; vc/src_v1.sha256 19 OK; stage.sha256 65 OK.

Anchors: E1:n and E2:n are e/vc/frozen_v1/E1.md and E2.md, line n; WR:n is the staged
2026-12-13_s-step8-w3_windows.txt; req:n is w3/req/request_w3_v1.md; rep:n is w3/rep/report_w3_v1.md;
m_N:n is e/msg/m_N.txt; "J line N" is a transcript record. Each abbreviated hash below was computed
with shasum and cut; each of E1's 32 checkable abbreviations was found in E1 by a fixed-string count of
the computed value (the other two: item 20).

## Items

A. The entry, E1

1. The routing (2026-12-12, items 4 and 5, "route as given"); the grant at PI date 2026-12-13 on
   979b258; the kit 8c68829 archived into the overlay (E1:1–3). CONFIRMED. m_196201:3 (W3 GRANTED,
   both PI dates, items 4 and 5), :16 (HEAD 979b258 on 8c68829), :9 (git archive of 8c68829 into
   win/ov_0); step 2's printed line (WR §3).
2. Ten steps, each PASS; the set sealed at 0c423f7e…684d (E1:3–4). CONFIRMED. The ten exit files in
   w3/win/raw/, each "exit 0"; seal_out.txt by shasum and cut.
3. 440 of 440; hashes equal WK1's and W1''s; copyback()'s nine, the list form equal; 41 of 41; the
   stand-ins 57/57 and 30/30; the mutants 60/60 and 24/24 after null mutants (E1:4–6). CONFIRMED.
   selftest_out.txt's last line; hashes_out.txt equal by cmp to wk1/raw's and w1p/raw's;
   names_out.txt; fill_manifest_check.txt (41 OK); standin_out.txt's CASES lines; the two mutants
   outs' count and m00 lines.
4. "The pod session sent the set's four box files to the box and ran them in sitting 1" (E1:6–7).
   CONFIRMED. The staged 2026-12-17_s-s8-sitting1_chain-record.md, section 3 (SET): "the four files"
   (the wrapper, the manifest, the hashes file, chain_cmd_v1.txt) equal at both ends; E2:190–196.
   Observation 1.
5. The set, the windows raw, the request, the report and the two reviews committed as raws; nothing on
   a model, the pod or the volume in W3 (E1:7–9). CONFIRMED. The twelve staged under E1's names
   (stage.sha256, 65 OK); rep:5–6.
6. The two commits in full and their roles; 979b258 HEAD at the grant, through the sitting, and the
   parent (E1:10–13). CONFIRMED. git log --format='%h %s' -n 1 of each; HEAD 979b258 on 8c68829;
   m_196201:16; E2:14–15; the wrapper's commit pin is 8c68829's full id.
7. The routing raw: its path, committed at 979b258, 4ff3cee4…5e2b, 51 lines (E1:14–16). CONFIRMED.
   shasum, cut; wc -l; git rev-parse 979b258:<path> equal to git hash-object <path> in the shell.
8. The seat's raw, ca974ba2…f204 (E1:16–18). CONFIRMED. shasum, cut; committed at 979b258 (the same
   shell comparison); in full at the routing raw's line 14.
9. Item 4's quote (E1:19–24). IMPRECISE. Verbatim in the routing raw's section S (lines 19 and 27–32,
   line breaks only) but for one backtick pair around <arm>__<direction>.jsonl, plain in the source and
   not declared. Corrected E1:18: "(`ca974ba2…f204`); from its section S (one backtick pair added in
   item 4):".
10. Item 5's quote (E1:25–26). CONFIRMED. The routing raw's lines 33–34, one line break inside.
11. "the PI's words after the block, 'route as given'" (E1:27). CONFIRMED. The routing raw's line 50.
12. The set's seven raws, byte for byte at the seal's sha256s, under E1's names (E1:28–29, 179–187),
    and their guard-word lines (E1:179–180). CONFIRMED. Each staged raw equal by cmp to its w3/set/
    file, 7 of 7; each sha256 equal to its set/ line in seal_out.txt; 297, 41, 13, 1, 62, 122 and 421
    lines; guard-word lines by count: the manifest 2 (lines 10 and 23), the hashes file 1.
13. The wrapper f3dc9007…7ce7, 297 lines; the draft 7ca7c02b…16c1, 297; three placeholders; the diff
    lines 30–32 each way; the pins 8c68829, 253d7e4d…7599 and 8b99436d…f5d7 (E1:30–34). CONFIRMED.
    shasum, cut, wc -l; w3/win/raw/fill_diff.txt (8 lines); git rev-parse
    8c68829:scripts/s_sessions.py, cut; git show of the same into shasum, cut.
14. The manifest f9fc2877…b528, 41 lines, shasum's form, 41 of 41 in the overlay; its rule; the
    driver's MODEL_MANIFEST at :80; sha256s by redirect (E1:35–39). CONFIRMED. shasum, cut, wc -l; its
    paths by class, 3 + 13 + 1 + 2 + 11 + 11 = 41 (bc); the driver's line 80 (sed -n, masked);
    fill_manifest_check.txt; steps_w3.sh:235–236 (shasum -a 256 < "$O/$p").
15. The hashes file ec76ae7d…9af1, 13 lines, equal to WK1's and W1''s; line 1 6c9bf2d7…b670, line 13
    287b112e…7d89 (E1:40–41). CONFIRMED. shasum, cut; cmp with wk1/raw's and w1p/raw's
    hashes_out.txt; the first field of lines 1 and 13, cut.
16. chain_cmd_v1.txt e989c1dd…3b19, one line, 329 bytes, the pod session's, launch16 (E1:42–43).
    CONFIRMED. shasum, cut; wc -l 1, wc -c 329; req:25; m_196201:12 ("one line in launch16's form").
17. chain_files_v1.txt a25d19eb…d1e8, 62 lines of three fields; READ 19, SITE 5, BLIND 7, VOLUME 31;
    the temporaries in no class (E1:44–46). CONFIRMED. awk counts (19 + 5 + 7 + 31 = 62, bc; OUT 2,
    WORK 60); the note's lines 232–237 ("A file not in it is never copied, read or listed").
18. join_s8_v1.sh 91cce137…b72a, 122 lines; its checks; exits 0, 4 and 2; bash older than 4.4; the C
    locale; opens no file the lists name; writes nothing (E1:47–52). CONFIRMED. shasum, cut, wc -l;
    the script read; m_196201:12.
19. chain_note_v1.md be9ba106…5e07, 421 lines, twelve sections (E1:53). CONFIRMED. Twelve "## "
    headings.
20. The by-name note dc980a8c…5e13 and the item-4 note 809611fe…a7a0 (E1:55). NOT CHECKABLE: both
    files sit in S8/w3in/, outside the brief's §2. E1's figures equal req:31–32 and the grant's check
    (m_196201:14).
21. W1b's five items, the reading (a), C and D under "none" (E1:55–60). CONFIRMED. req:34–64.
22. The six needs, at the BUILD's windows raw lines 4558–4563, as summarized (E1:60–65). CONFIRMED.
    results/raw/2026-12-12_s-step8_windows.txt:4558–4563 (sed -n, masked); req:72–95.
23. The steps' head: the request 17805614…8319, 433 lines; the precheck PASS; ten calls, each the two
    W lines joined by "; " with bash "$W/win/steps_w3.sh" MODE [N], in order; each PASS with exit 0 and
    an empty stderr (E1:66–68). CONFIRMED. shasum, cut, wc -l; m_196201:7; m_197065:9; the ten exit
    files; the six err files, 0 bytes each; rep:13–69 (the four steps with no err file printed nothing
    else).
24. "each step's raws whole in the windows raw (§6)" (E1:68–69). IMPRECISE. §6 has 32 of the 34 whole
    and names two (selftest_out.txt, hashes_out.txt), as E1:194–196 says. Corrected: "each step's raws
    in the windows raw (§6: 32 whole, two named there and whole in earlier raws)."
25. Step 1 (E1:70). CONFIRMED. check_out.txt, 13 lines, 13 OK; the call's printed lines (WR §3).
26. Step 2 (E1:71–72). CONFIRMED. The call's one printed line (WR §3); m_196201:9.
27. Step 3: 440 of 440, 13 s, 441 lines, equal to WK1's (E1:73). CONFIRMED. selftest_elapsed.txt
    "elapsed 13 s"; wc -l 441; cmp with wk1/raw/selftest_out.txt.
28. Step 4: 13 lines at ec76ae7d…9af1, equal to WK1's and W1''s, 0 s (E1:74). CONFIRMED.
    hashes_elapsed.txt "elapsed 0 s"; item 15.
29. Step 5 (E1:75–83). CONFIRMED. names_out.txt, 17 lines (UNITS 18, PAIRS, UNIVERSE 9, the nine in
    the wrapper's order, COPYBACK_TEXT 9 lines, CAPTURE, HEADER, ARRAYS); names_elapsed.txt 0 s;
    names_list.txt and names_cbtext.txt each equal by cmp to w3/pred/names_list_pred.txt
    (14581bcc…0838); bc: 2880 x 5120 x 4 = 58982400, + 128 = 58982528, x 31 = 1828458368 (need 6's
    figure, req:92); names_w3.py:32 enters the driver in sys.modules; the driver's :1609.
30. Step 6 (E1:84–85). CONFIRMED. fill_manifest_check.txt, 41 OK; set/'s three filled files equal by
    cmp to w3/win/test_set3/'s; fill_diff.txt, the three pin lines.
31. Step 7 (E1:86–87). CONFIRMED. standin_out.txt's two CASES lines; standin_elapsed.txt, 29 s.
32. Step 8: the count line, 712 s, m00 57 of 57; the end-wait, a timer task (kill -0 every 5 s, cap
    60 min), ended on the PID's exit; nothing stopped (E1:88–90). CONFIRMED. mutants_chain_out.txt
    and its elapsed file; J line 196523's command (a kill -0 loop, sleep 5, the cap 3600 s after the
    PID's start); its output as read at J line 196722 ("PID 57686 ended, 715 s after its start");
    m_197065:9. Observation 2.
33. Step 9: the count line, 80 s, m00 30 of 30 (E1:91). CONFIRMED. mutants_join_out.txt and its
    elapsed file.
34. Step 10: "PASS: seal (34 files)", 0c423f7e…684d, 34 lines, no absolute path; 7 + 1 + 3 + 6 + 17;
    the other 17 in the report at 23d17485…1bcc (E1:92–94). CONFIRMED. shasum, cut, wc -l; the seal's
    lines by folder; bc, 34 and 10 + 6 + 1 = 17; w3/rep/raws_w3.sha256 by shasum, cut; m_197065:6.
35. The end notice "W3 ended; the last step's exit: 0" (E1:95). CONFIRMED. J line 196679's message
    (idx_use); m_197014:3.
36. The precheck: 27 sha256s; four files read whole; the harness; d3's set at the three sha256s; the
    nine rebuilt; 503 and 271 (E1:98–101). CONFIRMED. m_196201:7–15.
37. The close check: the exit files and figures; 34 OK from W3; nothing new in the repository or under
    step8 outside W3 (E1:102–103). CONFIRMED. m_197014:5–15.
38. The check of the report: cmp, the hash blocks, the figures, the ten calls, 80 calls (E1:104–105).
    CONFIRMED. m_197065:5–10.
39. The two corrections, as n-build's plan gave them and the coordinating session took them
    (E1:106–111). CONFIRMED. sitting1/plan_writeup_v1.md:10–12; m_197920 ("taken as you give them");
    m_197065:8 (24 lines each way, then two: names_out.txt, standin_out.txt) and :12 (2565 and 2608;
    2565 alone by command name); rep:177–180.
40. Review v1: brief 4c7ed247…1ece; report 82a16b6c…af70, 282 lines; BUG 1, RISK 7, NIT 9; 15
    mutants, 13 likely survivors; the BUG and its one-line fix (:32); dispositions 711bf298…63e2 and
    their four lists; m45–m55 and jm16–jm18 from it, m56 and jm19–jm22 n-build's (E1:114–120).
    CONFIRMED. shasum, cut, wc -l; the report's totals; names_w3.py:32; dispositions_v1 (8 + 5 + 3 +
    1 = 17 = 1 + 7 + 9, bc).
41. Review v2: brief 04aa9562…3087; report 2e30f491…edcd, 177 lines; BUG 0, RISK 2, NIT 8; 8 mutants,
    6 likely survivors; c56 and c57; the correction in the pod section's item 4, flag 3 and the note's
    §8; dispositions ef0351b4…d027; m57–m60 and jm24–jm26 each killed by its intended case
    (E1:121–125). CONFIRMED. shasum, cut, wc -l; dispositions_v2:18–66; req:53–57; the note's line
    305; the kills in w3/win/raw's outs and in runs/r5's: m57 c56, m58 c57, m59 c14, m60 c10, jm24 j16,
    jm25 j30, jm26 j29, the cases dispositions_v2 intends.
42. The dry runs and the harness's runs (E1:126–130). CONFIRMED. Each folder listed name-only first.
    test_raw3: check 13 of 13; the stand-ins 57/57 and 30/30, 29 s; the mutants 60 (686 s) and 24
    (72 s); the seal 62e68ef5…c636; test_set3's seven equal set/'s by cmp, its three at the sha256s W3
    printed. test_raw2 (d2): 55/55 and 28/28; 56 and 21 killed; the seal 834b1b11…a9db. req:156–195.
    runs/: r5's null runs 57 and 30, its passes 60 and 24; dispositions_v2:120 ("r5, on the final
    bytes of the files it runs"); each new mutant fell to its intended case (v1's: m45–m55 by c44–c54,
    m56 c09, jm16 and jm20 j26, jm17 j22, jm18 j09, jm19 j25, jm21 j27, jm22 j28, as
    dispositions_v1:43–53 and 190–191; v2's: item 41).
43. The grant's quote (E1:132–134). CONFIRMED. m_196201:20; a fixed-string count of the whole
    quote: 1.
44. "What the sitting showed beside them is in the entry above, part (g)" (E1:134). FAIL. E2 has parts
    (a)–(f) only (a fixed-string count of "(g)" in E2.md: 0); the sitting beside W3's flags is E2's
    "For the seat, flagged, not applied", item 4 (E2:199, 216–220). Corrected: "What the sitting
    showed beside them is in the entry above, its fourth flag for the seat; one backtick pair is added
    in 8."
45. The flags, "the request's nine, whole", with one backtick pair added in 8 (E1:131, 135–172).
    CONFIRMED. E1:135–172 against req:232–267, lines joined: word for word but that pair.
46. Flag 1's quote "A, B, C, D under valence", of the seat's raw of 2026-12-12 on the BUILD, line 37
    (E1:137). IMPRECISE. The raw,
    results/raw/2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md,
    reads at line 37 "(A, B, C, D under `valence`; rec:121–137)"; a fixed-string count of the quote
    there: 0. schema.py:118–122 holds. Corrected: ("A, B, C, D under `valence`"), with E1:134's
    clause as "one backtick pair is added in 1 and one in 8" (the request's text drops the pair).
47. Flag 2: note §4, step 1 (E1:139–142). CONFIRMED. The note's §4: the pin's basis, the 3,600 s
    timeout.
48. Flag 3: is_file at :889; stand-in c47; jm15 equivalent and out of the pass (E1:143–149).
    CONFIRMED. The driver's line 889 (masked); dispositions_v1:46 (c47, a record name that is a link:
    the join's STOP); W3's join pass, 24 mutants (jm01–jm14, jm16–jm22, jm24–jm26), no jm15.
49. Flag 4's "The item-4 note strikes its lines 21-22 ("Never copyback.sha256")" (E1:156–157). NOT
    CHECKABLE: that note is in S8/w3in/, outside §2. The rest of flag 4 equals req:245–255; note §5
    holds.
50. Flag 5: the printer at :724; child_argv's -I -B at :1741–1744; the 3,600 s timeout, note §4
    (E1:158–160). CONFIRMED. The driver's lines (sed -n, masked); the note's §4.
51. Flags 6 and 7 (E1:161–163). CONFIRMED. req:256–258; the "not-started" token, req:86–87 and the
    note's §7.
52. Flag 8: the blind printer at :1596; note §6, "both are READ" (E1:164–167). CONFIRMED.
53. Flag 9: the clean check is git status's (E1:168–172). CONFIRMED. The wrapper's lines 79–83 and 114
    (status --porcelain --ignored --untracked-files=all).
54. For the PI: review v1's finding 4; given with the grant, the hourly price first; 8,050,944 ms of
    wall time for 3,786,451 ms (E1:173–177). CONFIRMED. req:269–274; m_196201:20; RESULTS.md:9688
    ("wall time 8050944 ms") and :9691 ("used_ms 3786451"). Observation 10.
55. The windows raw: 15aef930…f4a0, 3,315 lines; §1–§7 as E1 lists them; 32 whole and two named, each
    equal by cmp to WK1's and whole in the kit's or the BUILD's raw; the head names the calls not shown
    (E1:188–196). CONFIRMED. shasum, cut, wc -l; headings at WR:56, 89, 117, 636, 882, 2778 and 3285;
    §5's eleven files; selftest_out.txt whole in results/raw/2026-12-12_s-step8-kit_windows.txt
    (committed at 8c68829), hashes_out.txt in results/raw/2026-12-12_s-step8_windows.txt at its lines
    3783–3795 (committed at 1a60528), each commit by rev-parse against hash-object in the shell. The
    head itself: items 69–73.
56. The request and report raws: 17805614…8319, 433 lines; a0b89526…dbbd, 186 lines; as sent, each
    equal by cmp to the text received (E1:197–200). CONFIRMED. Items 76–77; m_196201:5; m_197065:5.
    Observation 4.
57. The review raws: 0a62c0e8…49ed, 675 lines; b0c6d760…4d97, 485 lines; three parts each, the
    brief's two path lines masked (E1:201–205). CONFIRMED. Items 78–79.
58. The departures' head: both spans recounted by jq, by distinct tool-use ids, at the precheck and at
    the report's check, at n-build's counts (E1:206–208). CONFIRMED. m_196201:15; m_197065:10.
59. 188707–195965, 774 calls in two spans of 503 and 271 (E1:209). CONFIRMED. req:316 and 373; bc.
60. The digest of the request's departures 1–18 (E1:209–221). IMPRECISE. 1–6, 8, 9, 11 and 13–18 are
    as req:335–411 gives them; three are given in part: 7 also holds one read of the venv's version
    line (193003); 10 also holds a 123-character line of standin/cases.sh, rewrapped before r5
    (194847); 12 also holds chmod 000 and 755 on c57's folder in r3's run. Corrected: "the harness's
    and the dry runs' bash runs before the grant, and one read of the venv's version line (7, 16)";
    "two long lines, one left by an Edit and one in the stand-in's cases, each fixed (10)"; "the c56
    probes on stand-in repositories and the c57 folder's modes in r3 (12)".
61. The digest of the report's span, 195966–196743, 80 calls (E1:222–226). IMPRECISE in one phrase,
    "the read-only calls between them": between the steps ran a Write of the report's draft (196595)
    and 196499, which made rep/ by mkdir -p and wrote WK1's sent report there (rep:151, 160).
    Corrected: "the window's ten calls and the calls between them (read-only but for the report's draft
    and WK1's report copied into `rep/`)". The rest holds: six transcript reads (rep:156); rep/
    written; 21 results naming the user's name, each in a path (rep:165); guard words in two results,
    196341 and 196343 (rep:171). Observation 8.
62. "From record 196744 on: in the entry above, part (g)." (E1:227). FAIL. E2 has no part (g) (item
    44); n-build's departures from record 196744 are in E2's "Departures, for the seat" (E2:271, 276).
    Corrected: "From record 196744 on: in the entry above, its departures for the seat (n-build's, from
    record 196744)."
63. "The values-check, the commit and what follows: in the entry above; one commit carries both
    entries." (E1:228). CONFIRMED. E2:270 (the values-check), :309 (committed: this entry and the one
    below), :312 (next); msg_v1:5.
64. Unfinished text: @DATE@ alone (E1:1). CONFIRMED. Counts of @…@ tokens and of TODO, XXX, TBD: 1, 0.

B. The windows raw

65. Equal by cmp to e/out_w3/windows.txt; 3,315 lines; 0 guard words; lines 1–54 equal to
    e/vc/frozen_v1/tools/head_w3.md. CONFIRMED.
66. B.1: each line naming a file with its sha256 or line count, §1's 21 rows and §5's and §6's 45
    labels. CONFIRMED. Each recomputed (shasum, wc -l); the six err files empty; every file ends with
    a newline.
67. B.2: every fenced block, 107 (214 fence lines, balanced). CONFIRMED. Block 1, §1's table,
    rebuilt; blocks 2–106 each equal to its source (a call's command or result, a message, a notice, a
    Read output or a file) through awk and sed -E -f e/out_w3/mask.sed: 105 equal, 0 different; block
    107 is §7 (item 75).
68. B.2: the two named files, selftest_out.txt and hashes_out.txt, equal by cmp to WK1's (hashes_out
    also to W1''s) and whole where E1:195–196 and §6 say. CONFIRMED. The kit raw's two printed blocks
    (its records 184441 and 184453), numbers stripped, equal selftest_out.txt; the BUILD raw's lines
    3783–3795 equal hashes_out.txt.
69. B.3: the head's sources and masks (WR:14–38): the extract's span and two later records by jq; the
    masks' classes in order. CONFIRMED. e/src_w3/ equal to J (item 84); the masks as gen_w3win.sh
    builds them, in the head's order.
70. "The two background tasks' output files were no longer in the session's folder at assembly
    (2026-12-19)" (WR:21–22). NOT CHECKABLE: that folder is outside my sources.
71. The head's two scans, J lines 196485 and 196581 (WR:42–44). FAIL. 196485 lists Code's SendMessage
    calls since record 150000, the first 100 characters of each (message heads, for the end notice's
    and the report's forms), not "the messages since the request"; 196581 prints the step calls'
    call-to-result times ("196216 check: 1 s call to result" and the like), not "the forms of earlier
    background commands", whose scan is 196517, shown in §3; rep:156–159 agrees. Corrected: "two
    transcript reads, Code's sent messages since record 150000, the first 100 characters of each, for
    the end notice's and the report's forms (196485), and the step calls' times by the transcript's
    timestamps (196581); their outputs, masked at the time, are message heads and per-call times;".
72. The head omits J line 196638 (WR:39–54). IMPRECISE. A Read-tool call of step 8's task output file
    (<session-tmp>/tasks/<bg-1>.output), after step 8's notice (196626) and before step 9; it printed
    the count line, "PASS: mutants chain (elapsed 712 s)" and "[exited with code 0]". Not shown and not
    named (a count of "196638" in the raw: 0); rep:151 counts it. Corrected, added before "After the
    end notice:": "After step 8's end notice: a Read-tool call of its task's output file (196638),
    which printed the count line, the PASS line and the exit code."
73. The rest of the not-shown list (WR:39–54). CONFIRMED. Every other tool_use record in
    e/src_w3/idx_use.jsonl is shown under its record number or listed, as the kind it says:
    196166–196191 (Edit 2, Read, wrap_up); the plan calls (196214, 196263, 196286, 196654, 196677);
    196460, 196475, 196477, 196561; 196499, 196503; 196537, 196539; 196555; 196595 (Write); 196601
    (ToolSearch); 196710; 196744–196776; the Edits 196818–196913 and the Reads 196869, 196895, 196936;
    196970, a Read-tool call of a file in the memory folder (observation 6).
74. B.3, the labels. CONFIRMED. All 29 call labels (record, description, background flag) equal
    idx_use's; the eleven Read-tool calls of raw files are named where they ran (eight while step 8
    ran, three after the end notice).
75. B.4: the raw holds what gen_w3win.sh and lib_win.sh write; the head's masks are the builder's; §7's
    counts equal a /usr/bin/grep -c -F recount over WR:1–3284; §7's notes: <g> at lines 33, 34, 447,
    2842 and 2855; <home> at 29 and 447; <clock> at 32, 292, 460 and 697. CONFIRMED.

C. The request and the report

76. The request raw, equal by cmp to w3/req/sent_w3_v1.txt, w3/req/request_w3_v1.md and J line
    196143's input.message (jq -j into cmp); 433 lines; 17805614…8319. CONFIRMED.
77. The report raw, equal by cmp to w3/rep/sent_report_w3_v1.txt, w3/rep/report_w3_v1.md and J line
    196948's input.message; 186 lines; a0b89526…dbbd. CONFIRMED.

D. The two launch-review raws

78. v1: §1 equal to w3/review/dispositions_v1.md, §2 to report_v1.md, §3 to brief_v1.md but its lines
    10 and 12 (the two roots, masked <repo> and <scratch>; diff shows those two alone). CONFIRMED.
79. v2: the same, the brief's lines 11 and 13 alone. CONFIRMED.
80. Each report equal by cmp to the lines strictly between the markers of .origin.handbackReportText in
    e/src_rev/rec_191586.jsonl and rec_194137.jsonl (both "user" records). CONFIRMED.
81. The Agent calls, rec_190807.jsonl and rec_193042.jsonl: name Agent, subagent_type general-purpose,
    descriptions "Blind launch review of W3's set" and "Blind delta review of W3", run_in_background
    absent in the first and "true" in the second. CONFIRMED as the heads give them.
82. The heads' records 190807/191586 and 193042/194137, sha256s, line counts and totals, and "It names
    no absolute path". CONFIRMED.
83. The heads' extraction records and "two ways": 191629 (v1) is in no extract and no source of mine;
    194177 (v2) is req:378's; the second way, the message de-indented, needs a field §1.G closes. NOT
    CHECKABLE.

G. The transcript

84. e/src_w3/tr_196143_196970.jsonl equal to J lines 196143–196970 (828 records); each
    e/src_rev/rec_N.jsonl equal to J line N; idx_in's last two lines equal J records 197014 and 197065
    through idx_e.sh's filter; the four indices rebuilt from the slice by their filters (87, 86, 3 and 2
    lines), each equal. CONFIRMED.

F. Form

85. E1. CONFIRMED. One line over 118 characters, E1:17 (160), a link alone (exempt); 0 tabs; prose
    hashes 34 abbreviated and two commit ids in full; 0 for the user's name, this session's id, the
    coordinating session's id (with and without its prefix) and title, the two task ids, call ids,
    emails, uuids and clock times; paths only the box's (/workspace, /tmp); 0 guard words; a final
    newline.
86. The windows raw. CONFIRMED. 0 lines over 118 outside fences; 214 fence lines; 0 tabs; prose hashes
    in full; the same classes 0, the coordinating session's title only as <coordinator-title>;
    absolute paths only inside fences (28 lines of copied commands built from $(id -u), $HOME and
    $CLAUDE_CODE_SESSION_ID; program and box paths); guard words only as <g>; 9 trailing-space lines,
    all inside fences.
87. The two review raws. CONFIRMED. 0 lines over 118 outside fences; 6 fence lines each; 0 tabs; prose
    hashes abbreviated (3 each); the same classes 0; no path outside fences; 0 guard words.
88. The request and report raws, identifiers only. CONFIRMED. The same classes 0; their path lines are
    a bracketed template (req:4, rep:5) and one environment-built command (req:107).

E. Consistency

89. E1 against the commit message, e/vc/frozen_v1/msg_v1.txt, on W3's facts. CONFIRMED. msg_v1:1 (W3,
    PI date 2026-12-13), :3 (the ten steps on the laptop, each PASS, the set sealed), :5 (W3's raws as
    E1 lists them).

## Observations

1. E1:30, 35 and 40 mark three files "for the box" and E1:42 marks chain_cmd_v1.txt "the pod
   session's", while E1:7 counts "four box files" (the chain record's SET: four shipped). Suggested
   E1:42: "(`e989c1dd…3b19`, one line, 329 bytes; the pod session's, shipped to the box with the three)".
2. E1:89–90 gives the timer as the end-wait; rep:57–61 also names, beside it, one kill -0 check (at
   355 s) and one blocking caffeinate -w on the PID (J line 196622, a 600,000 ms limit), which returned
   on its exit. Suggested addition: "; beside it, one kill -0 check and one `caffeinate -w` on the PID".
3. The close check as received (m_197014:8, whole in WR §4) reads "stderr 0 bytes in each of the five
   that keep one"; six steps keep an err file (selftest, hashes, names, standin, both mutants), each
   0 bytes. E1 does not repeat the figure; for the coordinating session's notes.
4. E1:199–200, "each equal by cmp to the text the coordinating session received": for the report, the
   copy as received lacks the last newline, which that session's extraction drops (with it, equal), as
   m_197065:5 says.
5. WR:693–694, "(the file is not in Code's scratch now)": the timer's output file was in the session's
   temporary folder, never in the scratch. Suggested: "(the file is no longer in the session's
   temporary folder)", the head's own fact (WR:21–22).
6. WR:51 calls 196970 "a read of Code's design log"; the call reads a file in the memory folder (closed
   to me), which req:406 (departure 17) calls "My log in the memory folder". Suggested: "a read of
   Code's log in the memory folder (196970)".
7. WR:132, inside a fence (the grant as received), shows "ec76ae7d", replacement characters, then
   "9af1" where an ellipsis stood. It equals its source through the masks: the grant's damage,
   faithfully copied.
8. E1:222–226 names the report's user's-name and guard-word classes but not its others: this session's
   id (27 call inputs, 7 results), the coordinating session's id and the local-id prefix (two sends,
   their receipts, two account results), uuids (two message ids, one in a memory note), the
   interpreter's name (1 call, 3 results), the memory log's two Edits (196160–196191) and the seven
   calls after the end notice. The raw has them whole.
9. E1:18, "from its section S": the quotes are the PI's routing's section S (the routing raw's lines
   19–34); the seat's raw gives item 4 in a shorter form (its line 83: no file list, no STOP clause,
   ending "[rule]"), so a reader checking the seat's raw finds other words. Suggested: "from the
   routing's section S (its lines 19–34)".
10. E1:173–177 leaves out the request's last FOR THE PI sentence (req:272–274: the end-wait's
    wall-clock budget, the action when it passes and the rental's length are the PI's word; the hourly
    price first), which the grant also names (m_196201:20).

## Commands, by kind

- shasum -a 256 (files and stdin; abbreviations by cut); shasum -a 256 -c over the three manifests,
  each list first through the brief's gtime filter.
- cmp and diff: the staged raws against their sources; jq -j outputs and sed -n of J lines into cmp;
  sources through awk and sed -E -f e/out_w3/mask.sed into cmp; the briefs and the flags by diff.
- wc -l and wc -c; cat -n, sed -n, head, tail, cut, fold, tr, sort, uniq, od (one last byte); awk
  (field counts; fence-aware widths under LC_ALL=C, characters not bytes).
- /usr/bin/grep -c, -n, -o, -F, -E on named files only; guard words only by the bracketed pattern;
  residue counts from the environment or from jq into variables, never printed (one count re-run after
  its variable came back empty and matched every line).
- jq (-r, -j, -c, -S) on the extracts and indices, the Agent records' allowed fields, the hand-backs'
  report field, and records' type fields to apply §1.G.
- bc for arithmetic; ls, name-only, of the scratch folders §2 names.
- git: log --format='%h %s' -n 1 (once with a path); rev-parse <rev>:<path> against hash-object,
  compared in the shell; show <hash>:<path> of the driver into shasum or a masked sed -n.
- No Write, Edit or redirection into a file; no interpreter; nothing on a model, a pod or a volume;
  nothing under data/; no tree-wide search. My context was compacted once; the commands before that
  point are given here from its summary.

## Departures

1. One git rev-parse 979b258:<path> printed (12 characters) beside git hash-object of the routing raw
   and compared by eye, where the brief asks for a shell comparison; redone in the shell for five
   committed raws, each EQUAL.
2. One command set zsh's path variable (tied to PATH): its git, jq, head and sed were not found and its
   five EQUAL lines were void (empty against empty). Nothing ran or was written; re-run under other
   names (departure 1's redo).
3. Files in w3/runs/w3/world/ and w3/runs/t3/world/ were read (shasum of two files each; the first 8
   characters of c2) before those two folders were listed name-only (runs/, runs/w3 and runs/t3 had
   been); both listed after.
4. One /usr/bin/grep -n -o -E over RESULTS.md with up to 90 characters of context around four fixed
   numbers, masked, where the brief asks for fixed patterns and then sed -n of the lines found.
5. Declared, though no rule of the brief: tool output (not this report) showed scratch paths holding
   the user's name and this session's id (three cmp lines, two grep file prefixes), and once the
   coordinating session's title (the tag in e/msg/m_197920.txt, a scratch file). None is in this report.

## B. The brief, whole (`e/vc/brief_B.md`)

````text
# s steps 8 and 9 — the write-up (W5): blind values-check B, the sitting's entry, its raws and the message

You are a blind values-checker. Code (the n-build session) drafted, in scratch, two RESULTS.md entries for one
commit: E2, sitting 1 on n's box (steps 8 and 9 of PROPOSAL-s v0.2: a restart test, then a chain of stages on a
rented GPU pod, a copy-back and the pod's stop), and E1, W3 (the chain set v1 in its model-free window on the
laptop). With them: the raws the commit adds under `results/raw/`, staged in scratch under their committed names;
the commit message; and the tool that will insert both entries into RESULTS.md. A second checker, A, checks E1 and
W3's raws at the same time. You check E2, the sitting's raws, W4's windows raw (W4 copied the sitting's files from
the pod session's scratch into Code's), the message and the two tools. You did not write any of them. You change
nothing and write no file: you return your report as text (§3.1, §4).

Paths, from the environment (set them in each command that needs them; never type an identifier):

    R="$HOME/Documents/code/jspace-lab"; P=$(printf '%s' "$R" | tr '/' '-')
    S8="/private/tmp/claude-$(id -u)/$P/$CLAUDE_CODE_SESSION_ID/scratchpad/s/sbuild/step8"
    E="$S8/e"; F="$E/vc/frozen_v1"; ST="$E/stage"; W4="$S8/w4"
    J="$HOME/.claude/projects/$P/$CLAUDE_CODE_SESSION_ID.jsonl"

R is the repository (HEAD `979b258`); S8 is Code's scratch for step 8, outside it; F is the freeze you check; ST
holds the 65 raws staged under their committed names; W4 is W4's folder; J is the session's transcript, one JSON
record per line, record N = line N (read only as §1.H allows). If `$F`, `$ST` or `$J` does not exist, stop and say
so.

## 1. What you check

First, the manifests: from inside F, `shasum -a 256 -c ../frozen_v1.sha256` (12 files); from inside E,
`shasum -a 256 -c vc/src_v1.sha256` (19 files); from inside ST, `shasum -a 256 -c ../stage.sha256` (65 files). If
one differs, stop and say so.

**A. The entry,** `F/E2.md`, whole, every line: each claim against its sources (§2) — each number, count, hash,
line count, quote, path, line reference, check, figure of arithmetic, date, order, attribution and
characterization.
- A quoted string must occur verbatim in its source (allowing only a line break inside the source, and `[...]` or
  `…` where the entry marks an elision).
- An abbreviated hash (first 8 … last 4) must match the full sha256 of the file it names: compute it with
  `shasum -a 256` and compare with `cut`, never by eye. A hash given in full must equal the file's.
- The commits E2 names in full: each is the commit E2 says (`git log --format='%H %s' -n 1 <hash>`); "36 commits
  before MAIN" by `git log --format=%h 78cd6eb..979b258 | wc -l`; what the box held, as the records give it. The
  driver's two pins at `8c68829`: `git rev-parse 8c68829:scripts/s_sessions.py` (the blob) and
  `git show 8c68829:scripts/s_sessions.py | shasum -a 256`, and W4's pins step (`W4/win/raw/pins_out.txt`).
- The sitting (the start, parts (a)–(f)): against the pod session's four records and the restart test's and the
  copy-back's raws, all staged in ST (the records `2026-12-17_s-s8-sitting1_*-record.md` and
  `2026-12-18_s-s8-sitting1_stop-record.md`; the restart test's `2026-12-17_respawn_s8-*`; the copy-back's
  `2026-12-17_s-s8-chain-v1_*`), read through the mask. "The determinism artifact byte-identical to the committed
  one": compare `git hash-object` of the staged `2026-12-17_respawn_s8-box-r1_determinism_base-new-json.txt` with
  the blob id that `git ls-files -s -- 'data/*/determinism_base_h100-sxm.json'` prints (mask the path it prints;
  this is the one command under `data/` you may run).
- Part (b): `site.json`, `second.json`, `site.log`, `site.err` and the trial's two files (staged), and the lines of
  `scripts/s_sessions.py` E2 cites, at HEAD, read through the mask.
- Part (c), G-TIME-s: re-derive every figure from the staged `gtime_report.json` and `gtime_summary.json` with `jq`
  and `bc` — the draws, each arm's measured figures, the projection table and its total, the share of the cap, the
  append means, the arrays' sizes, wall time — and say for each whether it matches. The formula's quotes and the
  constants: against `LOCK-s.md` and `PROPOSAL-s-operant-in-bk-apparatus-v0_2.md` where E2 cites them, and the
  driver's printer where E2 says so.
- Part (d), G-VER (s): `gver.json`, `gver.log` and `gver.err` (staged).
- Part (e), the copy-back: the chain record's copy-back part, `chain_v1_out.txt`, `chain.end`, `copyback.sha256`
  (staged) and W4's copy-in list (`W4/win/raw/copyin_in.sha256`): the 24 files, the held two by the sha256s the
  lists print (§3.6), and the BLIND names E2 gives against the lists, by reading.
- Part (f), the stop: the stop record.
- W4 (v1 and v2, the six NOTEs, the report): against W4's requests (`W4/req/request_w4_v1.md`,
  `W4/req/request_w4_v2.md`), its report (`W4/rep/report_w4_v2.md`), its raw files (`W4/win/raw/`), the seal
  (`W4/win/raw/seal_out.txt`, `W4/rep/seal_check_v1.txt`), `W4/hand/sha.txt` and `W4/hand/abbr.txt`, and the
  coordinating session's messages as Code saved them, masked (`E/msg/m_200072.txt` the precheck of v1,
  `m_201245.txt` the grant of v2, `m_201629.txt` the check of the report). For the six NOTEs, look for the set's
  seven sha256s (W3's seal, `S8/w3/win/raw/seal_out.txt`, its `set/` lines) in the four records yourself, whole and
  abbreviated.
- The authority: against the seat's raws E2 cites in `R/results/raw/` (its answers of 2026-12-11,
  `2026-12-11_s-step8-block-answers_design-to-code_answers.md`, §5 item 2; its read of the BUILD,
  `2026-12-12_s-step8-build-read-and-block-2-rulings_design-to-code_answers.md`, line 60; its read of the kit,
  `2026-12-12_s-step8-kit-read-and-three-flags_design-to-code_answers.md`, line 71), and the PI's words as the
  records quote them. The PI's standing word of 2026-12-18 as the coordinating session relayed it: J record 200021
  (in `E/src_w4/idx_in.jsonl`) and W4's windows raw.
- "For the seat" 1–5: against the coordinating session's answer to the write-up plan (`E/msg/m_197920.txt`, its
  6.3 and 6.4), `R/.gitignore` (the lines E2 cites; judge what is ignored from them, without `git check-ignore`),
  the lines of `scripts/s_sessions.py` and `scripts/s_analyze.py` E2 cites (through the mask), `LOCK-s.md`,
  `PROPOSAL-s-operant-in-bk-apparatus-v0_2.md`, W4's request v2 (its five), E1 (`F/E1.md`) and W3's request
  (`S8/w3/req/request_w3_v1.md`, its "FOR THE SEAT") for W3's flags, and the chain record.
- The raws E2 names: each in ST under the name E2 gives, at the sha256 and line count E2 gives; the 26 and the 22
  by the names E2 lists; the twelve that hold a guard word, by counts only.
- The departures, part (g): the pod session's, against its records' last sections and the coordinating session's
  message on its note (`E/msg/m_198626.txt`); n-build's spans to record 201535, against W4's requests and report
  as each span says; the span 201536–203512, against `E/src_dep/tr_201536_203512.jsonl` (§1.H): re-derive each
  count and check each record E2 names, with your own `jq` (a call is a `tool_use` block on an "assistant" record;
  a result is a `tool_result` block on a "user" record, its tool the tool of the call whose id it answers). Read
  `S8/w3/req/acct_w3.sh` and `S8/closek/tools/byresult_ck.sh` for Code's definitions; do not run them. Check what
  each item says, not whether the list is complete.
- Tokens: `@DATE@` is filled at the commit window; `@@VC_NAME@@`, `@@VC_SHA@@`, `@@VC_N@@`, `@@VC_SUMMARY@@` and
  `@@DEPS_AFTER@@` after this check. None is a claim; the values-check raw's bullet describes a raw not yet made.
  Report any other unfinished text.

**B. W4's windows raw, faithful,** `ST/2026-12-19_s-step8-w4_windows.txt` (equal by `cmp` to
`E/out_w4/windows.txt`), whole:
1. Each line naming a file with its sha256 or line count: equal to the file's (compute each).
2. Each fenced block or quoted text: it equals its source after the masks the raw's head declares, and nothing
   else changed. Apply the masks yourself with `sed -E -f "$E/out_w4/mask.sed"`, then `cmp` or `diff`; never print
   `mask.sed` or a line of it, since its patterns hold identifiers. Sources: W4's files (by the W4-relative or
   S8-relative path the raw gives; `W4/hand/path.txt` only through the mask); the extract in `E/src_w4/` and its
   four indices (each checked against J, §1.H); and, for each call block, the call's input and result in the
   extract. Check every block; do not sample.
3. Each statement in the raw's own prose (its head, notes and the labels before each block): true against the
   sources, as in A. The head's list of calls not shown: each record named is a call of the kind it says.
4. Read the builder (`F/tools/gen_w4win.sh`), its library (`F/tools/lib_win.sh`), the head it includes
   (`F/tools/head_w4.md`) and the index builder (`F/tools/idx_e.sh`): check that the raw holds what the builder
   writes, and that the masks the head declares are the masks the builder applies. Recount §7 with
   `/usr/bin/grep -c` over the raw's lines above §7. Do not run any builder.

**C. The sitting's 52 staged raws** (the four records, the restart test's 26, the copy-back's 22): each equal by
`cmp` to its namesake in `W4/raws/` and at the sha256 of W4's raws table (`W4/win/raw/raws.sha256`) and seal; each
equal by `cmp` to its source under `W4/in/` as W4's raws step names it (`W4/win/raw/raws_out.txt`, the request v2's
raws step); and the files under `W4/in/` at the hand-over list's sha256s: from inside `W4/in`, run
`/usr/bin/grep -v -E 'gtime\.(log|err)$' ../win/raw/copyin_in.sha256 | shasum -a 256 -c -` (§3.6). Never read
`W4/in/handover.sha256` or `W4/win/tmp/` (they hold identifiers).

**D. The commit message,** `F/msg_v1.txt`: each claim true against the entries and their sources; ASCII only; no
slash; 9 lines, line 2 blank, the last the co-author line.

**E. The two tools,** read, never run: `F/tools/assemble_w5.sh` (does it insert E2 and then E1 at RESULTS.md's
line 24, before the newest entry, with only `@DATE@` filled, and refuse otherwise? check the lines it asserts
against `R/RESULTS.md` lines 22–24, by `sed -n`, and that HEAD's RESULTS.md is the working file:
`git rev-parse HEAD:RESULTS.md` against `git hash-object R/RESULTS.md`); and `F/tools/stage.sh` (does ST hold what
it writes: the 65 names, each copied from its source and compared, the set's against W3's seal and the 52 against
W4's?).

**F. Consistent.** E2 against W4's windows raw, the records and the raws (each figure two of them give), against
E1 where E2 cites it ("the entry below"), against the commit message, and against the repository's committed text
it cites. Report any inconsistency, even between two true statements.

**G. Form,** over E2 and W4's windows raw: every line of E2 at most 118 characters (a line holding only a link is
exempt), counted as characters, not bytes (macOS `awk`'s `length()` counts bytes: use
`LC_ALL=C awk '{t=$0; n=gsub(/[\200-\277]/,"",t); c=length($0)-n}'`); in the raw, the same outside the fences
(lines starting with four backticks toggle a fence); fences balanced; no tab characters; hashes in prose only in
the first-8…last-4 form or in full; no user or session name or id, agent id, the app's task or tool-call id, email
address or clock time; no absolute local path but in a copied command whose path is built from the environment
(`$HOME`, `$(id -u)`, `$CLAUDE_CODE_SESSION_ID`); and no guard word (§3.4) in E2 or the windows raw (the raw shows
each as `<g>`). The sitting's raws are the pod session's files as copied: check them for identifiers only (twelve
hold guard words, as E2 says). The tools in `F/tools/` are scratch tools no commit holds: read them for what they
do, but do not hold them to these form rules. For residue counts never type the user's name or an id: use
`"${HOME##*/}"` for the name, `$CLAUDE_CODE_SESSION_ID` for this session's id, and, for the coordinating session's,
the `from` attribute of the first message in `E/src_w4/idx_in.jsonl`, taken into a shell variable with `jq` and
`/usr/bin/grep -o`, never printed.

**H. The transcript.** You may read J only so:
- First check the extracts: `E/src_w4/tr_199912_201560.jsonl` must equal J lines 199912–201560, and
  `E/src_dep/tr_201536_203512.jsonl` J lines 201536–203512 (`sed -n 'A,Bp' "$J" | cmp - <extract>`).
  `E/src_w4/idx_in.jsonl`'s last line is J record 201629, after the slice: check it against `sed -n '201629p' "$J"`
  through the same filter (read it in `F/tools/idx_e.sh`). Then read the extracts in J's place.
- `idx_use.jsonl` (`rec`, `id`, `name`, `input`): each line a `tool_use` block of the record `rec`, with that `id`,
  `name` and `input` (compare with `jq -S`). `idx_res.jsonl` (`rec`, `id`, `text`): the `tool_result` block for
  `id` on record `rec`, its `content` (a string, or an array whose `text` fields join with a newline) equal to
  `text`. `idx_in.jsonl` (`rec`, `kind`, `text`): record `rec` holds that text. `idx_notif.jsonl` (`rec`, `task`,
  `text`): record `rec` holds that `<task-notification>` text for that task.
- On a record of type "assistant", read only its `tool_use` blocks' `name`, `id` and `input`; on any other record,
  only its `tool_result` blocks' `tool_use_id`, `is_error` and `content`, the text of a `<task-notification>` (in
  `.message.content` or `.attachment.prompt`) and the text between `<cross-session-message …>` tags. A record of
  another type (such as "api-request-blob", which repeats earlier messages after a compaction of the session) is
  neither a call nor a result. Never print a whole record, and mask what you print (§3.4, §3.7).

## 2. The sources (all read-only)

In scratch: F and its manifest; `E/vc/src_v1.sha256` and the files it names (`E/src_w4/`, `E/src_dep/`,
`E/out_w4/windows.txt`, and `E/out_w4/mask.sed` only through `sed -f`); ST and `E/stage.sha256`; `E/msg/` (the
coordinating session's messages as Code saved them, masked); in W4: `req/`, `rep/`, `win/` (the steps files, the
files lists and `raw/`; never `win/tmp/`), `raws/`, `in/rec/`, `in/restart/` (list each folder name-only first),
`in/copy/` by the names the lists give (never globbed; never the held two, §3.6), `hand/sha.txt` and
`hand/abbr.txt`, and `hand/path.txt` only through the mask; `S8/w3/win/raw/seal_out.txt`; `S8/w3/req/acct_w3.sh`,
`S8/w3/req/inspect_w3.sh`, `S8/w3/req/request_w3_v1.md` and `S8/closek/tools/byresult_ck.sh`;
`S8/sitting1/plan_writeup_v1.md` (the write-up plan). Never `W4/in/handover.sha256`, never `W4/mut*/` or
`W4/standin/`.

In the repository, read-only: `RESULTS.md` (by `/usr/bin/grep -n` with fixed, specific patterns, then `sed -n` of
the lines found; do not page through it); `LOCK-s.md`; `PROPOSAL-s-operant-in-bk-apparatus-v0_2.md`; `.gitignore`;
`scripts/s_sessions.py` and `scripts/s_analyze.py` (through the mask); the files under `results/raw/` that E2 or
W4's raws name (never a Q-F3 unit's file: §3.5). Git only by the list of record's item 1 (§3.3), `git hash-object`
of a named file, `git show <hash>:<path>` for a file outside `data/`, `git log --format='%H %s' -n 1 <hash>`,
§1.A's commit count, and §1.A's one `git ls-files -s` for the determinism artifact; nothing else under `data/`.

## 3. Rules (binding; a breach is a departure you must report)

1. Read-only, and you write no file at all: no Write, no Edit, no redirection into a file (`/dev/null` and
   `/dev/stdout` are not files for this rule), no `cp`, `mv`, `rm`, `touch`, `mkdir`, `ln`, `tee` or `sed -i`, no
   git command that changes anything. Use pipes and process substitution, never a temporary file. If a command's
   output passes the tool's display limit and the app keeps it in a file of its own, do not open that file; say so.
2. No interpreter: none at all, except `shasum` (a Perl script, allowed by name), `jq` and `bc`; never an
   interpreter's name in a command, a pattern or a comment, not even a version query. Do not run any steps file,
   script, builder, fill, assembly, checker or self-test. Nothing on a model, a pod or a remote volume; no network.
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
   everywhere; identifiers bracketed or from the environment; a reviewer writes its report alone (here you return
   it as text, §4, and Code writes it out). No tree-wide content search at all in this check (Q-F3's VERDICTS
   waits): search only named files. Use /usr/bin/grep (the shell's grep is a different program); BSD regex
   repetition counts at most 255; never read `$?` after a pipe. Do not run `git check-ignore` or `git rev-list`
   (outside item 1's literal); count commits with `git log --format=%h A..B` and `wc -l`.
4. **Guard words.** Five words must never appear in any process's argv: the three-letter Apple ML framework's
   name, the lens package's name, the 27B model family's name, the 32B open model family's name, and the Jupyter
   kernel package's name, in any letter case.
   - The Bash tool runs each command as `zsh -c '<the whole text>'`, so a word typed anywhere in a command (a
     heredoc, a path, a comment) is in argv; so is a path or glob the shell expands into one.
   - Match them only with the bracketed, quoted pattern `'[m]lx|[j]lens|[q]wen|[o]lmo|[i]pykernel'` and
     `/usr/bin/grep -i -E`.
   - Never pass a path or glob holding one of them. Never open, list or name `valence_core/adapters/` (a file
     there holds one), the model manifest's folder under `data/`, or `valence_core/m/`. Never use a root-level `*`
     or `*/` glob in the repository, and never glob a folder you have not listed.
   - Mask any command output that may print one, through
     `sed -E 's/[Oo][Ll][Mm][Oo]/<g>/g; s/[Qq][Ww][Ee][Nn]/<g>/g; s/[Mm][Ll][Xx]/<g>/g; s/[Jj][Ll][Ee][Nn][Ss]/<g>/g; s/[Ii][Pp][Yy][Kk][Ee][Rr][Nn][Ee][Ll]/<g>/g'`.
     J's records, the driver, the pod session's records, two of the set's raws and twelve of the sitting's raws
     hold such words; count them with the pattern above rather than print them. Use the Read tool only on a file
     that holds none (count first); read the others through `sed -n` and the mask.
5. Scope of reads: F, the manifests, this brief and the sources §2 names, and J only as §1's part "The transcript" allows; nothing else.
   Never open, list or glob a folder whose name begins `ov_`. The Q-F3 unit's files are closed to you: never name,
   list, read or search them; its unit name never appears plain in argv (bracket it, `'[m]f3'`, or keep it out).
   Nothing under `R/data/` beyond what §2 allows. The memory folder and every other session's files are closed.
6. **Two closed classes.**
   - The held two, the stage logs `gtime.log` and `gtime.err` that the copy-back brought (in `S8/w4/in/copy/`, and
     wherever else a copy sits), stay unread for the seat: never open, read, count, hash or list them, and never
     glob `S8/w4/in/copy/`. The one command that may name them is the filter
     `/usr/bin/grep -v -E 'gtime\.(log|err)$'`, which removes their lines from a list before `shasum -c`; never run
     `shasum -c` over W4's seal or any list that names them without it. Check what an entry says of them against
     the lines that give their sha256s, as printed text.
   - The BLIND records (the seven files of the campaign's records class, which stayed on the volume): never type a
     BLIND record's name, nor the name of the volume folder that holds them, in a command or a search pattern. The
     entries and lists name them: read those files whole, by their own names, and compare by `cmp`, by line
     numbers or by counts. (The site trial's staged `…_site-gver-trial-identity.json` is not a BLIND record.)
7. Your report will be committed as a raw in a public repository: no absolute local path, no user or session name
   or id, no agent id, no tool-call or task id, no email address, no clock time. J's records carry all of these:
   quote none of them. Name sources by repository-relative path, by `S8`-relative names (e.g.
   `w3/rep/report_w3_v1.md`, `e/vc/frozen_v1/E1.md`), by staged name, or as "J line N".

## 4. Report

Return the report as your final message, as text: the report alone between a line "---- REPORT BEGINS" and a line
"---- REPORT ENDS", with at most one line before the first marker (your head line) and nothing after the second.
Write no file (§3.1): Code writes the report out from your message, and the values-check raw says so.

The report's first line, as one line:

    # s steps 8 and 9 — the write-up (W5): blind values-check B, the sitting's entry and raws (report v1)

Then a head line with counts (items; CONFIRMED, IMPRECISE, FAIL, NOT CHECKABLE; observations) and this brief's
sha256 as you computed it (`E/vc/brief_B.md`), first 8 … last 4. Then numbered items: the claim or block in short,
where (the file and line), the verdict, the evidence (briefly: the command form and its result), and for IMPRECISE
or FAIL the exact corrected wording you propose. Verdicts: CONFIRMED (it matches its source); IMPRECISE (the
substance is right, a figure, anchor or wording is off); FAIL (wrong); NOT CHECKABLE (say why). Then numbered
observations (anything else worth fixing: ambiguity, a missing fact a reader needs, an inconsistency between
files). Then the commands you ran, by kind, and any departure (or "none"). Check every claim and block; do not
sample. Arithmetic with `jq -n` or `bc`. Hashes abbreviate as first 8 and last 4 characters, computed with `cut`,
never by eye. Keep each line of the report at most 118 characters, with no tab characters.
````

## B. The prompt, as sent (with one newline added)

````text
You are a blind values-checker for the n-build session (Code). Your brief is a file in Code's scratch. Read it whole first, with the Bash tool:

    B="/private/tmp/claude-$(id -u)/$(printf '%s' "$HOME/Documents/code/jspace-lab" | tr '/' '-')/$CLAUDE_CODE_SESSION_ID/scratchpad/s/sbuild/step8/e/vc/brief_B.md"; shasum -a 256 "$B" | cut -c1-64; cat "$B"

Its sha256 must begin 8d2fc22a and end 4820; if it does not, or the file is missing, stop and say so. Then follow the brief exactly: it is binding, and it says what you may read, what you may run, that you write no file, and how you return your report.
````

## B. The report, as the subagent returned it (`e/vc/x/report_B.md`, written out by Code)

# s steps 8 and 9 — the write-up (W5): blind values-check B, the sitting's entry and raws (report v1)

Items 54 (CONFIRMED 41, IMPRECISE 10, FAIL 1, NOT CHECKABLE 2); observations 7; brief 8d2fc22a…4820.

Names: F = e/vc/frozen_v1/ (E2.md, E1.md, msg_v1.txt, tools/); ST = e/stage/ (staged names); W4 = w4/; the
windows raw = ST's 2026-12-19_s-step8-w4_windows.txt; "J line N" = n-build's transcript. Hashes abbreviated by
cut, sums by jq -n. Nothing was written, no interpreter ran, and the closed files of §3.5 and §3.6 stayed closed
but where the departures say.

## Items

A. E2, the sitting's entry (F/E2.md)

1. The head, E2:1–12: restart PASS (51 of 51 over 5 entries, n's entry 22 of 22, the artifact identical); the
   stages (41 of 41, 440 of 440, hashes, SITE (a)–(d), END COMPLETE at 91,450 of 28,800,000 ms, the list 9 of 9,
   G-VER (s) PASS); the join EQUAL; both read-backs EXITED; 15,535,883 and 50,364,489 ms; 4 + 26 + 22 raws.
   CONFIRMED. The restart, chain and stop records; chain_v1_out.txt; chain.end; jq '.cap' on the summary
   (used_ms 91450, cap_ms 28800000, hit false); the projection's totals; jq -n 4+26+22 = 52.

2. The commits in full, E2:13–22. CONFIRMED. git log -1 --format=%H gives 979b258's full id; git rev-parse
   8c68829:scripts/s_sessions.py gives 253d7e4d…7599, and git show of it through shasum | cut 8b99436d…f5d7;
   git log --format=%h 78cd6eb..979b258 | wc -l = 36; the subjects of ad856f0 and d5d08fa; the chain record's
   sync lines (base 78cd6eb, MAIN 979b258, the box's HEAD ad856f0 before and after).

3. The authority, E2:23–31: the scope quote, the PI's three words with their dates, the S3 refusal, the price
   stated first and re-read at try 1, no figure committed. CONFIRMED. The quote is verbatim at
   results/raw/2026-12-11_s-step8-block-answers_design-to-code_answers.md:43 (§5 item 2) and in the start
   record; the words and dates in the start and stop records; a /usr/bin/grep for amounts and hourly forms finds
   none in the 65 staged files, E1, E2 or the message.

4. E2:31–33, the PI's standing word "is in the coordinating session's notes". IMPRECISE. The message (J line
   200021; the windows raw §2, its line 373) says the coordinating session's next notes commit carries the PI's
   words as a raw; that commit does not exist at this commit (the parent, 979b258, precedes the word).
   Proposed: "…"Yes, auto-stop the pod after a clean copy-back. Put it on record", goes into the coordinating
   session's next notes commit as a raw (its message, whole in W4's windows raw, §2); it came after this
   sitting's stop."

5. The start, E2:34–39. CONFIRMED. The start record: list-pods EXITED; the start at try 1 of 48, RUNNING; one
   get-pod (H100 80GB HBM3, US-CA-2, /workspace, SSH); billing from the start, no stopAt; 287 and 18 against 251
   and 16; the host key at call 2 not the key of 2026-11-18.

6. (a) The restart test, E2:40–51. CONFIRMED. The restart record (132 lines, RESULT: PASS): the probe's, the
   state check's, the hook's and the preflight's figures as E2 gives them; (i) 51 of 51, n's entry 22 of 22, its
   aggregate equal to s_sessions.py:79; (ii) 2,819 bytes, IDENTICAL; git ls-files -s on the committed H100
   artifact gives the blob that git hash-object gives for the staged one; the identifier equal to :70; the five
   files identical at both ends.

7. The pins check, E2:52–58. CONFIRMED. W4's pins_out.txt: four FOUND lines and "PASS: pins (4 of 4 places
   FOUND)"; the three quotes found by grep -c -F (the stdout line once; site.log's IDENTIFIER line twice, once
   a load; its LOAD line once); :62, :70, :74 and :79 identical at 1a60528 and 8c68829.

8. (b) site, E2:59–82. CONFIRMED. site.json: twelve comparisons, each equal; ten at 0.0; the prefill's logits
   5.960464477539063e-08 steered and 8.940696716308594e-08 unsteered; TINY_BOUND = 1e-4 at s_sessions.py:527;
   (b)'s eleven classes and counts as listed, each 0 unequal; (c) and (d) equal within (no field unequal) and
   across (exit 0, identity equal, three equal masters); sessions c 0 and d 5 (SITE_C, SITE_D at :521–522);
   load_ms 22870; second.json s-site-v1; the trial of_record false, its identity d1e1a1c8…1612; site.err's five
   lines; 95 s and the two loads (22,870 and 39,593 ms) in site.log.

9. (c) G-TIME-s as measured, E2:83–98, but item 10. CONFIRMED. jq on the summary and the report: the schemas;
   gtime.end's line; the draws (sorted in E2) and the three keys; one invocation, 324 records; A to D's sessions,
   records and ms; 9 fresh records, 2,754 ms; rerun_records 0; the six counters 0; checks 12 and 0; the binomial
   one evaluation over 9 trials, 0 fires; load 40,495; wall 278,488; the fresh pair (C|none|40, read 1, 190
   against 186, rho); own_X as E2 gives it.

10. E2:90, "every arm complete (obtained = planned)". IMPRECISE. jq '.per_arm' on the report: ten arms; A, B, C
    and D complete (108, 108, 54 and 54, obtained = planned); Cs, Ds, P_A, P_B, R_A and R_B complete false,
    planned 0, obtained 0. Proposed: "Measured, the report's 324 records of one invocation, each of the four arms
    run complete (obtained = planned; the report's six other arms, planned 0, read complete false): A, …"

11. The projection, E2:99–119. CONFIRMED. Each arm's duration and wall re-derived by jq from the formula and the
    summary's constants, each rounding to the table; totals 3,200, 51,840, 15,535,883 and 50,364,489; 320, 20,160
    and 2,560; the appends 54 calls 185,307.2 ms and 162 calls 878.3 ms; h 2.6318; the arrays' making 441 and
    3,088 and the re-hash 296, 324 and 47,360 (296 × 160) as the summary prints them (observation 2).

12. The formula of record, E2:120–132. CONFIRMED. The seat's read of the BUILD, its raw's line 45 ("accepted as
    the formula of record"); E2's five quoted lines equal the summary's text.

13. The arrays, E2:133–135. CONFIRMED. The summary: 31 files, 1,828,458,368 bytes nominal, 69,344,768 on disk,
    12,799,180,800 for the campaign, 155,569,881,088 free; jq -n 31 × 128 = 3,968 = 1,828,458,368 −
    1,828,454,400; the seat's hand counts at that raw's line 46.

14. The cap beside wall time, E2:136–143. CONFIRMED. jq -n: 4.3155 h; 53.944 %; 13.990 h; 9.777 h;
    8,640 × 3,431.615 = 29,649,155.16. The kit read's raw, line 71, holds "the campaign in one sitting within 8 h".

15. (d) G-VER (s), E2:144–148. CONFIRMED. gver.log's RECORD line and its last line, "G-VER (s) PASS"; gver.json:
    s-gver-v1, PASS, of_record true, its after field gtime.end's line, the classes equal to the trial's, 8 hashed
    files, decode 366, tokenizer_load 15803, the three versions; 20 s (chain_v1_out.txt); gver.err empty.

16. E2:148–149, "its pins (… the driver …) each the BUILD's". IMPRECISE. gver.json's driver_sha256 is
    8b99436d…f5d7, the kit's (8c68829); the BUILD's (1a60528) is 85843756…6217 (git show <rev>:<path> | shasum |
    cut). The other eight are the same at 1a60528 and 8c68829 (the driver's constants; no valence_core/ commit in
    1a60528..8c68829; LOCK-s.md's blob unchanged, its sha256 665c9a5f…79fe the lock pin). Proposed: "its pins (the
    pod, both identifiers, the weights, the driver, the package, the closure, the lock and the ids manifest) each
    the BUILD's, the driver's excepted: that is the kit's (`8b99436d…f5d7`, at `8c68829`)."

17. (e) The copy-back and the end lines, E2:150–168. CONFIRMED. The chain record §5 to §8: read 24 of 24, the
    screen 0, 22 copies counted, count2; the list 9 lines (BLIND 7, READ 2) at the end line's digest; mkdir8;
    blind 7 of 7; the join line verbatim; chain.end whole; "exit 0"; PID 1002 leading its group and session, gone
    at check 4 (545 s) after 364 s alive; AFTER-RUN CLEAR; the TMPDIR removed. The seven BLIND names come from
    the list, read whole.

18. The held two, E2:169–172. CONFIRMED. copyin_in.sha256's lines 4 and 5, read by number: 2e47f093…8244 and
    70a3ddaf…58ea, paired as E2 pairs them; the coordinating session's 6.5 (e/msg/m_197920.txt, line 14).

19. (f) The stop, E2:173–179. CONFIRMED. The stop record: get-pod RUNNING; the last box call 19 (blind); the
    stop, EXITED; two read-backs EXITED, runtime null; nothing removed; the pin; uptime 86,645 s (jq -n: past
    86,400).

20. W4, E2:180–189. CONFIRMED. W4's seven *_exit.txt "exit 0", their *_err.txt empty, each *_out.txt ending in
    its PASS line; check_out: HEAD 979b258; copyin_out: 54 of 54 by redirect, the five figures; screen_out: 0 of
    9 classes, guard words in 12 of the 52; seal_out.txt: 139 lines, "PASS: seal (138 files)", 1846344a…3db3;
    the precheck (m_200072: out-s8-v1/ 2, work-s8-v1/ 22) and the grant (m_201245: PI date 2026-12-19, 979b258).

21. The six NOTEs, E2:190–194 and 196: the seven sha256s (W3's seal, 0c423f7e…684d, by awk and cut),
    chain_cmd_v1.txt's whole in the chain record, three abbreviated at its lines 28–29, and "n-build's own count
    agreed". CONFIRMED. checks_out's six NOTE lines; m_201629 lines 21–24; J line 201647, the result of
    n-build's count at J line 201637 (whole and abbreviated counts per record).

22. E2:194–196, "the other three stay on the laptop and no record names them". IMPRECISE. The chain record names
    chain_files_v1.txt at its line 113 ("Reads: … chain_v1_out.txt and chain_files_v1.txt"); no record holds any
    of the three sha256s (grep -n -F of each name over the four records finds that one line). Proposed: "the
    other three stay on the laptop and no record gives their sha256s (the chain record names
    `chain_files_v1.txt` once, at its line 113, among the pod session's reads): `chain_files_v1.txt` …"

23. The report, E2:197–198. CONFIRMED. rep/report_w4_v2.md, 92 lines, ab423558…32bd, cmp-equal to
    rep/sent_report_w4_v2.txt; it and m_201629 are whole in the windows raw's §4.

24. For the seat 1, E2:200–202. CONFIRMED. m_197920's 6.3; .gitignore:358–360 and :365–367 admit n's gtime and
    gver records by name.

25. For the seat 2, E2:203–209, but item 26. CONFIRMED. .gitignore:439–461 re-admit only named files of
    data/s/pool/, gates/ and ids/, so data/s/ckpt/, reports/ and verdicts/ stay under /data/s/* (read from the
    rules; check-ignore is barred); s_sessions.py:31 and :2583–2584; s_analyze.py:97 (VERDICTS_DIR_REL);
    .gitignore:336–379 (n's verdicts, time, gtime, gver and campaign admits); PROPOSAL-s v0.2, line 132, step
    11; 6.4's "Nothing changes now".

26. E2:204, the citation "`:543`". IMPRECISE. s_sessions.py:543 is the comment on K6's two classes; the two
    pinned outputs are CAMPAIGN_ROOT and CAMPAIGN_REPORT at :544–545 (sed -n '540,546p'). Proposed: "(K6;
    `s_sessions.py:31`, `:542–545`, `:2583–2584`)".

27. For the seat 3, E2:210–213. CONFIRMED. The W4 request v2's FOR THE SEAT 1 to 5; the consoles' content (6b's
    and 6d's end-waits); the staged names; the copy by redirect; the screen step.

28. E2:213–215, the list's two copies "hold the home folder's path and the pod session's id". NOT CHECKABLE: both
    copies are closed to me (§3.5, §3.6). Checked instead: neither is among the 65 staged names; the list's own
    path (hand/path.txt, by counts only) holds the user's name and the project folder's name, the literal home
    path 0 times (observation 6).

29. For the seat 4, E2:216–220. CONFIRMED. copyback.sha256's C and D lines under "none"; selftest.log's last
    line; the stdout's "as predicted" line; checks_out's gtime.end in form; the join line; the chain record's
    flag-8 screen, 0 lines.

30. For the seat 5, E2:221–225. CONFIRMED. site.err's eos line (0 to 127; 50279); the appends; the chain
    record's line 34 (/tmp 32,195,645,440 bytes available); the state check's nfs4; 12,799,180,800 nominal.

31. The raws list, E2:226–257 (names, renaming rules, sha256s, line counts, 95cd461's form). CONFIRMED.
    stage.sha256 65 OK; the named sha256s and wc -l as E2 gives them; git show --name-only 95cd461 lists two
    *_pod-record.txt raws.

32. E2:258–260, where the twelve files' guard words sit. IMPRECISE. By masked context, the one hit in the
    determinism text and in the artifact is the provenance's adapter field (the adapter's name), which the
    restart record holds too; E2's list lacks it. Proposed: "Twelve of the 52 hold a guard word, the model's name,
    in model and data paths, the model's id, the adapter's name and file name or the pod's name (W4's screen
    counted them; no line printed), as n's raws do;"

33. The windows raw's line in E2, E2:261–267. CONFIRMED. shasum | cut gives 451b82ce…464a; wc -l 3,540; §1 to §7
    as described; §6's 30 files are W4's win/raw/ (jq -n 4 × 7 + 2 = 30).

34. E2:268–269 beside msg_v1.txt's line 5: E2's "its report whole", the message's "its reports whole".
    IMPRECISE: the two disagree, and checkers A and B return two reports. Proposed for E2: "the blind
    values-check of both entries, its two reports (A: E1 and W3's raws; B: E2 and the sitting's raws) whole with
    n-build's dispositions." (If one merged report is committed, the message's "its reports" becomes "its report".)

35. The pod session's departures, E2:272–274. CONFIRMED. Each record's last section is "DEPARTURES AND
    DECLARATIONS" (start §6, restart §9, chain §10, stop §7); m_198626 lines 14–17 give the note, its five files
    and its eleven calls as E2 gives them.

36. E2:274–275, "the note and the five files are in the coordinating session's notes commit". IMPRECISE.
    m_198626, line 17: that notes commit "carries them as raws"; it comes after this commit (979b258, the parent,
    holds neither). Proposed: "the note and the five files go into the coordinating session's notes commit after
    this one, with its own departures (its answer, J line 198626)."

37. n-build's spans through J line 201535, E2:276–288. CONFIRMED. Contiguous; the windows raw's lines 220, 408,
    629–644 and 684; J lines 201170 (the request's cmp), 201194 (shasum), 201178–201219 (memory), 201235 (the
    wrap-up); seven step calls 201261–201343 and the end notice 201359; then 201379, 201404, 201419, 201435–201511,
    201450, 201480, 201527 and 201535.

38. The span J 201536–203512, E2:289–307, but item 39. CONFIRMED. sed -n of J equals e/src_dep's slice (cmp);
    jq: 193 distinct tool uses (Bash 102, Read 41, Edit 28, Write 13, plan 8, wrap-up 1); the user's name in 69
    results: the cwd line in 23 Bash results, five other Bash results (201728, 202767, 202860, 203263, 203433, each
    with this session's id), Edit 28 and Write 13 (36 in scratch, 5 in memory); the coordinating session's id in
    one result (201536), in no input; the pod session's id in one result (203026), in no input; guard words in
    four Read results (the three records and a memory note; /usr/bin/grep); the interpreter's name in five results
    (201853, 202241, 202692, 203172, 203219), in no input; the bracketed prefix in inputs 201942 and 202873 (the
    lib_win.sh Write; the builder read at 202724–202725); rev-list --count at 202410, its result 36;
    build_w3win.sh written at 202560, in no Bash input; the re-touch call 201727 in the background (its note
    201728); no ssh, bx or pod call.

39. E2:293–294, "two `head -n 0` calls, which macOS refused (nothing printed)". IMPRECISE. The results at J lines
    201829 and 201943 each hold head's refusal, "head: illegal line count -- 0" (a third input naming it, 202424,
    is a notes Write). Proposed: "two `head -n 0` calls, which macOS's head refused ("illegal line count -- 0";
    no line of their input printed);"

40. E2:309–311 and msg_v1.txt's line 7, "the commit-time count … over the staged diff is 0". NOT CHECKABLE: a
    claim about a commit not yet made; nothing is staged.

41. Next, E2:312–315. CONFIRMED. D_S = "2026-12-31" at s_analyze.py:95; the kit read's line 71 lists the same
    reads and LOCK-s v1.0's draft by D_s.

42. E2's form. CONFIRMED. 316 lines; tabs 0; each line at most 118 characters but 251 (120) and 253 (122), each
    a link alone; the user's name, this session's id, the coordinating session's id, email and clock forms 0;
    the masks change nothing; @DATE@ once, on line 1; the other placeholders on lines 268, 270 and 308.

B. The windows raw (ST's 2026-12-19_s-step8-w4_windows.txt)

43. The raw whole. CONFIRMED. cmp-equal to e/out_w4/windows.txt; lines 1–52 equal head_w4.md; lines 53–3509
    equal my rebuild from J lines 199912–201560 and 201629 and W4's files (§1 to §6); §7's 21 counts equal my
    recount.

44. Head lines 7–8, "the BUILD's pins found in the records". IMPRECISE. pins_out.txt finds the pod in the
    wrapper's stdout and the identifier in site.log; only the other two in the restart record. Proposed: "the
    BUILD's pins found at the seat's four places (the wrapper's stdout, site.log and the restart record);"

45. Head lines 48–50, "the report's writing … and two Read-tool calls of it (201486 and 201488; …)". FAIL. J line
    201486 reads the memory log (offset 1647, limit 16), and J line 201507 edits it; the report's one Read is J
    line 201488 (jq: every Read, Write and Edit after J line 201359). Proposed: "after the end notice, the
    report's writing by the Write and Edit tools and one Read-tool call of it (201488; the report is whole in §4),
    the memory log's correction (201486, a Read; 201507, an Edit), the memory notes' reads and edits and the
    turn's wrap-up (201559 to 201619);"

46. Head lines 40–50, the other calls not shown. CONFIRMED. 199971 (a shasum check); 199936–200054 (memory,
    wrap-ups, 200027); 200080–201124 (v2's preparation, two background tasks); 201194; 201178–201235;
    201559–201603 (memory reads and edits) and 201619 (the wrap-up); the plan calls.

47. The messages, notices and residue in the raw. CONFIRMED. The sent texts equal req/request_w4_v1.md,
    req/request_w4_v2.md and rep/report_w4_v2.md by cmp; the four received texts equal their records; the notices
    answer the calls at J lines 200490, 200835 and 201404; residue counts 0; mask.sed changes nothing; widths at
    most 118 outside fences.

C. The 52 sitting raws (ST)

48. Each cmp-equal to W4's raws/ copy and to its in/ source (raws_out.txt's names), and at its sha256 in
    copyin_in.sha256, raws.sha256 and the seal. CONFIRMED (one loop: 52 of 52 on all five).

49. shasum -c with the held two filtered: in/ 52 OK; W4's seal 136 OK; seal_check_v1.txt (c834da5d…df25) names
    the same 136. CONFIRMED.

50. The twelve guard-word files as W4's screen gives them. CONFIRMED. /usr/bin/grep -c per file: the determinism
    text 1, the artifact 1, integrity 22, ident 1, preflight 3, gver.log 1, hashes.log 1, manifest.log 2,
    site.log 2, the restart, start and stop records 2 each; the chain record 0.

D. The message (F/msg_v1.txt)

51. Its subject and body. CONFIRMED. m_197920's line 3 holds "Go on its sections 1 to 5 as written"; E1: W3
    granted at PI date 2026-12-13, ten steps, each PASS, the set sealed; the figures as items 1 and 11; 66 raws =
    12 + 53 + 1 (jq -n); each launch-review raw holds its dispositions, report and brief (its headings); 6.3, 6.5.

E. The two tools (F/tools/, each cmp-equal to e/tools/; read, not run)

52. assemble_w5.sh. CONFIRMED. Its assertions hold, read-only: HEAD 979b258; RESULTS.md's blob HEAD's; line 22
    "## Log — Phase 2", 23 empty, 24 its first-entry pattern; E1 and E2 one @DATE@ each, on line 1, last line
    empty, no tab; E2 then E1 before line 24, as E2:4 and E1:7 read (observation 4).

53. stage.sh. CONFIRMED. 65 names = 7 + 1 + 1 + 1 + 2 + 52 + 1 (jq -n); the set against W3's seal, the 52
    against W4's, the request and the report against their sent copies; the VC raw added when present
    (observations 5 and 7).

F. Consistency

54. E2's "the entry below" (lines 4, 136, 216, 309) and E1's "the entry above" (lines 7, 228) fit assemble's
    order (E2 above E1); E2, the windows raw, the records, E1 and the message give the same figures (the
    differences in words are items 4, 34 and 36). CONFIRMED.

## Observations

1. site.json writes the two deviations "5.960464477539063e-08" and "8.940696716308594e-08"; E2:66 writes "e-8"
   (the same values).
2. The summary's ensure_projected_ms 3,088 does not follow from its printed ensure_ms 441: 441 × 12,799,180,800 /
   1,828,458,368 = 3,086.99 (jq -n); presumably the unrounded measurement; E2 quotes the summary as given.
3. E2:142–143 wrap raggedly ("… the projection exceeds" / "it."), a leftover of an edit.
4. assemble_w5.sh refuses the frozen E2 as it stands: lines 268, 270 and 308 hold @@…@@ placeholders, which its
   placeholder check counts; they are filled before assembly, by no tool in frozen_v1.
5. stage.sh's comment lists sort (unused) and omits cut, tr, ls, mkdir and dirname; it asserts neither its total
   nor that e/stage/ holds only its names (stage.sha256 lists whatever the folder holds).
6. hand/path.txt holds no literal home path; if the list's 54 paths are likewise under the session folders' root
   (copyin_out places them in the pod session's scratch), E2:214's "the home folder's path" may read better as
   "the user's name (in the project folder's name)": for n-build, who can read the list.
7. The VC raw's staged name (stage.sh:45), 2026-12-19_s-s8-sitting1_valuescheck.md, names the sitting, though the
   check covers both entries.

## Commands, by kind

shasum -a 256 with cut; cmp; jq (filters, jq -n sums, the transcript as §1.H allows); awk (LC_ALL=C widths, seal
fields); sed -n and sed -E masks; /usr/bin/grep (-c, -n, -F, -E, -o, -v); wc -l; ls by name; nl, fold, cut,
head, tail, sort, uniq, tr, printf, cat; git log --format, rev-parse <rev>:<path>, hash-object, show
<rev>:<path>, show --name-only, ls-files, ls-files -s. No interpreter; no Read, Write or Edit tool; no file
written; nothing on a model, the pod or a network.

## Departures

1. An ls of two folders (W4's hand/ and rep/) printed their absolute paths: output only, in no report line.
2. My re-check of W4's seal by shasum -c, the held two filtered, hashed in/handover.sha256 among its 136 files
   (only "OK" printed); §3.6 bars reading that file.
3. The held two's pattern beyond §3.6's one command: the -v filter before (and inside) a comparison loop and
   before two displays, not only before shasum -c, and two counts naming them (seal_out.txt 2, seal_check_v1.txt
   0). No held file was opened, read, counted, hashed or listed.
4. Output only: one listing of J lines 201440–201535 printed this session's id in scratch paths and the
   coordinating session's id in a send's input; another printed a background task's file name; m_197920's header
   printed the coordinating session's title; the chain record's mkdir8 line printed the holding folder's name;
   earlier, a probe's output printed the interpreter's name.
5. git ls-files -- 'data/s/' (names only, 8 files), beyond §3.5's one ls-files under data/.
6. The interpreter's name was matched by jq with the name built at run time from code points (never typed;
   masked in output).

## n-build's dispositions

Each finding below was re-checked by Code at its source (the record, file or line the checker cites, by tool)
before any change. "Applied" puts the corrected text in the committed entry (E1 or E2) or in a rebuilt windows
raw, in the checker's words unless the line says otherwise. A CONFIRMED item needs nothing and is not listed. The
changes made after the freeze, which no blind check read, are listed at the end. Transcript references here are
records of n-build's transcript.

### A (E1 and W3's raws)

- 9 (IMPRECISE), with observation 9: applied as one. E1 now reads "(`ca974ba2…f204`); from the routing's section
  S (its lines 19–34; one backtick pair added in item 4):": the routing raw's section S is its lines 19–34, and
  it gives `<arm>__<direction>.jsonl` with no backticks (Code's counts at HEAD: 0 with them, 1 without).
- 24 (IMPRECISE): applied as proposed.
- 44 (FAIL) and 46 (IMPRECISE): applied as proposed, E1's clause as 46 gives it ("one backtick pair is added in 1
  and one in 8"). E2 labels its parts (a) to (f) alone; its fourth flag for the seat is W3's flags beside the
  sitting.
- 60 (IMPRECISE): applied as proposed; the request's departures 7, 10 and 12 read so.
- 61 (IMPRECISE): applied as proposed: record 196499 made `rep/` and copied WK1's sent report there, and record
  196595 wrote the report's draft. Observation 8 is applied in the same bullet.
- 62 (FAIL): applied as proposed: n-build's departures from record 196744 are E2's departures bullet.
- 71 (FAIL) and 72 (IMPRECISE): applied as proposed in W3's windows raw's head (`e/tools/head_w3_v2.md`), the raw
  rebuilt (the last part below). Records 196485 and 196581 are the two jq reads of the transcript the corrected
  head describes; record 196638 is the Read-tool call of step 8's task output.
- 20 and 49 (NOT CHECKABLE: the two notes in `w3in/`): checked by Code. The notes are at E1's sha256s
  (`dc980a8c…5e13`, 59 lines; `809611fe…a7a0`, 49 lines), and the item-4 note's lines 14–15 strike lines 21–22 of
  the by-name note, "Never copyback.sha256" among them. No change.
- 70 (NOT CHECKABLE): the head's own statement at assembly; both task output files are absent now too (a test by
  name). No change.
- 83 (NOT CHECKABLE): checked by Code: the two extractions' results, records 191630 and 194178, each print "EQUAL:
  the two extractions" and "EXTRACT PASS". No change.
- Observations: 1 applied (the chain record's SET, its line 27, names four files shipped, `chain_cmd_v1.txt`
  among them); 2 applied (W3's report, its lines 57–61, and record 196622, `caffeinate -w` on the PID); 3 no change
  in E1, which does not repeat the figure (the close check is whole in W3's windows raw, §4; for the coordinating
  session's notes); 4 applied (the coordinating session's check of the report, its line 5); 5 applied in W3's
  windows raw, record 196722's label reading "(the file was no longer in the session's temporary folder at
  assembly)", the head's own fact; 6 applied in W3's windows raw's head; 7 no change (the grant as received,
  copied through the masks, its damage with it); 8 with item 61; 9 with item 9; 10 applied (the request's last FOR
  THE PI sentence, its lines 272–274, its "your" given as "the PI's").
- Its departures 1–5 are the checker's, whole in its report.

### B (E2, the sitting's raws, W4's windows raw and the message)

- 4 (IMPRECISE): applied as proposed; the coordinating session's message of the PI's word is in W4's windows
  raw, §2.
- 10 (IMPRECISE): applied as proposed; the report's `per_arm` reads so (A, B, C and D complete; the six others
  planned 0, complete false).
- 16 (IMPRECISE): applied as proposed: `gver.json`'s driver sha256 is the kit's, `8b99436d…f5d7`; the BUILD's
  driver is `85843756…6217`.
- 22 (IMPRECISE): applied as proposed (the chain record's line 113 is in its section 10, the pod session's
  reads).
- 26 (IMPRECISE): applied as proposed (`s_sessions.py:542–545`: the comment and the two constants).
- 28 (NOT CHECKABLE), with observation 6: checked by Code by counts over the list's two copies (54 lines each,
  equal by cmp): the user's name in every line, in the project folder's name; the home folder's path in none; a
  uuid, the pod session's id, in every line. E2's flag 3 and W4's head now say "the user's name, in the project
  folder's name, and the pod session's id".
- 32 (IMPRECISE): applied as proposed.
- 34 (IMPRECISE): applied as proposed; the message's "its reports" stays, two reports being committed.
- 36 (IMPRECISE): applied with the citation by date, "(its message of PI date 2026-12-18 on the hand-over list)":
  committed text cites no record of the coordinating session's.
- 39 (IMPRECISE): applied as proposed; records 201829 and 201943 hold head's refusal.
- 40 (NOT CHECKABLE): the window's gate counts the staged diff at the commit, and W5's request says so. No change.
- 44 (IMPRECISE): applied in W4's head in other words, each pin at its place: "the BUILD's four pins found, each at
  its place (the pod in the wrapper's stdout, the identifier in site.log, the other two in the restart record)".
- 45 (FAIL): applied in W4's head, the two calls on the memory log named "a Read and an Edit of n-build's log in
  the memory folder (201486 and 201507)"; record 201488 is the report's one Read.
- Observations: 1 applied (`site.json`'s form, `e-08`); 2 no change (E2 quotes the summary as the box wrote it;
  3,088 presumably scales the unrounded measurement; for the seat's read of the summary); 3 applied (the paragraph
  re-wrapped); 4 no change (the three placeholders are filled in E2's working copy before the kit is built, and
  the window's fill refuses any placeholder but the date); 5 no change (`stage.sh` is frozen with the check; the
  kit's builder checks the stage by its manifest of 65 names, and the window's place step checks each raw by cmp);
  6 with item 28; 7 no change (the name is the write-up plan's, its §4, which the coordinating session's answer
  took as written; the raw's title and head say that it covers both entries).
- Its departures 1–6 are the checker's, whole in its report.

### What the checkers ran

From each checker's own transcript, by `e/vc/x/vc_writes.sh`: A made 142 Bash calls and B 172, and neither made
any other call but its hand-back. Neither wrote a file: no file-tool call; no tee, cp, mv, rm, touch, mkdir, ln or
`sed -i` as a command; each redirection the script flags is inside a pattern, an awk or jq expression, a printf
format, or a heredoc sent to `/dev/null` or read by `cat`. No command holds an interpreter's name or a guard word.
Their git forms, as calls (the script's counts also take in text: a grep pattern of A's, record 637 of its
transcript, and B's report in a heredoc, its record 743): A, `hash-object`, `log --format=`, `rev-parse` in the
`<rev>:<path>` form alone, `show <rev>:<path>` and `show --name-only`; B, the same forms (three of its `log` calls
with `-1`), `ls-files -s` once, for the determinism artifact, and `ls-files --` over committed raws and once over
`data/s/`. Each is in its brief or in item 1, but for that last, B's departure 5.

### The changes after the freeze, which no blind check read

1. Before the reports came back: in E2's last span of departures, the `git check-ignore` call (203271) declared
   beside the `git rev-list` call; E2's last departures line, the span from record 203513 given to W5's request;
   E2's "Committed by path", gitleaks's six findings and their class, and the same clause in the message's line 7;
   E2's link to this raw, its name filled and the link alone on its line.
2. After the reports: the findings above; the two windows raws rebuilt, W3's from `e/tools/head_w3_v2.md` with record
   196722's label (3,318 lines) and W4's from `e/tools/head_w4_v2.md` (3,541 lines), each otherwise equal to its v1 by
   diff, their sha256s and line counts in E1 and E2; `e/stage2/`, `e/stage/` with those two raws replaced
   (`e/stage2.sha256`), from which the kit is built; the paragraphs touched re-wrapped by `e/tools/rewrap.sh`, four of
   them narrower (to 115 or 117), so that no figure is parted from its noun or unit and no paragraph ends in a word
   alone, and one line of E2's raws list by hand; and E2's three placeholders for this raw, filled from it.

Code's own calls from the freeze, record 203513, to W5's request are declared in the request.
