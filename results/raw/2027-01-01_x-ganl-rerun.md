# x: G-ANL-x again, on the analyzer as text 1's paragraph changed it. The run's raw (2027-01-01)

PROPOSAL-x v0.2 §3, G-ANL-x; the PI's item 124 (the routing at `38a6aa4`): "and G-ANL-x again". The analyzer is
`scripts/x_analyze.py` at `d63363c`, `f66093619dcf85be87917ba146015fdde5cc9230ee429773a3577af734467be1`. What changed
in it, its battery, its mutation pass and its review are in that commit's raw,
`2027-01-01_x-text-1-paragraph-build.md`. Model-free, on the laptop. The window is the coordinating session's own.

## 1. The run

`data/x/gates/G-ANL-x.json` of `955c1af` (`667b8f7c62e5ce0c133330d5f587fdb59530edf4577ab8b4e0d70e29b15a631a`) went to
`data/x/gates/G-ANL-x.superseded-2027-01-01.json` by a plain `mv`, its bytes unchanged, since the analyzer writes an
output once and refuses to write other bytes over it. Then `<venv>/bin/python -B scripts/x_analyze.py ganl`, once, at
HEAD `d63363c`: exit 0, stderr 0 bytes. Its whole output is `2027-01-01_x-ganl-rerun_out.txt`, beside this raw. Its
last line:

```text
G-ANL-x PASS: G-ANL-x.json written, sha256 098d19576b9a1953dd2defdd3dd079647594a0e1470618189b2ffb987bc88f72
```

The script that did both, sha256 `ae292c2ae92f6c88310eb45881a43ea55632b34ea3c7a5ebad2d0e2cc272427f`, run once as
`runs_b.sh <repo> <runs> 2027-01-01`:

```bash
#!/opt/homebrew/bin/bash
# runs_b.sh REPO OUT DATE: G-ANL-x's run of record again. The artifact of record goes to its superseded name first (plain mv); then `ganl`, once.
set -u
REPO=$1; R=$2; DATE=$3; G=data/x/gates; OLD=$G/G-ANL-x.superseded-$DATE.json; WANT=667b8f7c62e5ce0c133330d5f587fdb59530edf4577ab8b4e0d70e29b15a631a
[ ! -e "$R" ] || { echo "the folder exists"; exit 2; }; cd "$REPO" || exit 2
[ "$(shasum -a 256 $G/G-ANL-x.json | cut -c1-64)" = $WANT ] && [ ! -e "$OLD" ] || { echo "the artifact is not 955c1af's, or the superseded name is taken"; exit 2; }
mkdir -p "$R"; git --no-optional-locks rev-parse HEAD > "$R/0_head.txt"; mv -n $G/G-ANL-x.json "$OLD" && [ ! -e $G/G-ANL-x.json ] || { echo "the move"; exit 1; }
PY="$HOME/Documents/code/jspace-lab/jlens-qwen36/.venv/bin/python"; export PYTHONDONTWRITEBYTECODE=1 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
"$PY" -B scripts/x_analyze.py ganl > "$R/1_ganl.out" 2> "$R/1_ganl.err"; echo $? > "$R/1_ganl.rc"
python3 -I -B "$(dirname "$0")/cmp_ganl.py" "$OLD" $G/G-ANL-x.json > "$R/2_cmp.out" 2> "$R/2_cmp.err"; echo $? > "$R/2_cmp.rc"
cat "$R"/*.rc; tail -n 1 "$R/1_ganl.out"; shasum -a 256 $G/G-ANL-x.json "$OLD"; cat "$R/2_cmp.out" "$R"/*.err
```

## 2. What differs from the superseded artifact

By the script below, sha256 `770c5fc0cbdacbc7c91c50ec42178ceb915cfc2c852591da1a9bcb3ef11dafed`, exit 0, stderr 0
bytes. The battery reaches the 56 things that it reached, and two more; the reading XA6 says which reads hold a value;
the artifact names the raw of text 1's paragraph beside the raw of the two texts; and of the files that it binds, the
analyzer and `valence_core/x/schema.py` have new bytes.

```python
"""What differs between two artifacts of G-ANL-x, value by value. Arguments: the superseded one, the new one. Reads only."""
import json, sys


def leaves(v, at=""):
    if isinstance(v, dict):
        for k in v: yield from leaves(v[k], f"{at}.{k}" if at else k)
    elif isinstance(v, list):
        for x in v: yield f"{at}[]", x                         # a list here is a set of names: compared without its order
    else: yield at, v


old, new = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:3])
a, b = set(leaves(old)), set(leaves(new))
print(f"values: {len(a)} in the superseded artifact, {len(b)} in the new one, {len(a & b)} the same")
for name, d in (("only in the superseded one", a - b), ("only in the new one", b - a)):
    print(f"{name}, {len(d)}:")
    for k, v in sorted(d, key=str): print(f"  {k}: {v}")
```

Its output:

```text
values: 97 in the superseded artifact, 101 in the new one, 92 the same
only in the superseded one, 5:
  analyzer.sha256: 31e29910a4677a743c15d6b59a236165f1689fd973fe51e45063efb7822b81cc
  battery.checks: 139
  battery.checks_pass: 139
  read.valence_core/x/schema.py: c34277f3266ab73debff1d58b4f690ac3ab3aca70731d3fc55f436995ca83d8e
  readings.XA6: usable, by owner: every planned read on record; each finite; no difference on equal ids standing on it, by text 1 over every read on record; no unruled pause standing on it. An unruled ``equal-ids`` pause stands where its difference then stands, any other on the owners that the report gives it. A fidelity re-computation that is not finite is no read of record: it pauses its arm, and once that pause is ruled it takes nothing from the arm.
only in the new one, 9:
  analyzer.sha256: f66093619dcf85be87917ba146015fdde5cc9230ee429773a3577af734467be1
  battery.checks: 149
  battery.checks_pass: 149
  battery.reached[]: run:not-finite
  battery.reached[]: text1:not-finite-records
  paragraph.path: results/raw/2027-01-01_x-lock-v1_0-draft-1_design-to-code_answers.md
  paragraph.sha256: d88817647796ea033e5c2d9e1af31bf9f8e03971d4e8013267caf799cec1436b
  read.valence_core/x/schema.py: e9d31b29dd16e8e57a3d5518ceb34baca8dcb660f675772c6d7efc57bbe6ceb7
  readings.XA6: usable, by owner: every planned read on record; each finite; no difference on equal ids standing on it, by text 1 over every finite read on record, since a read that is not finite holds no value; no unruled pause standing on it. An unruled ``equal-ids`` pause stands where its difference then stands, any other on the owners that the report gives it. A fidelity re-computation that is not finite is no read of record: it pauses its arm, its read keeps its value, and once that pause is ruled it takes nothing from the arm.
```

## 3. The values-check: what its subagent was handed, and what it found

One subagent of a type that cannot edit files, its model Opus, started by another Code session, whose live context
held no message typed by the PI. It was handed the brief, less its last newline (the file's sha256 is
`63cfcbc45f066ce90f6d0abc086e84f5598fd8b294e21f0d9cf526f1eeb94a9b`), and of the app's own: one line recorded in that
session, its author not established, that Claude "was answered or interrupted"; a reminder on how to hand its report
back; the date and its model's name; the working folders, the shared notes folder among them; the lists of tools and
skills, and the connectors' instructions. No typed message of the PI's, no memory index, no CLAUDE.md, no git status.
The brief names the closed places. None of its 54 commands and reads opens one; three name the two closed folders,
each time to leave them out of a git listing. It wrote no file.

It read the entry's draft, this raw without this section, the run's files, the two artifacts and the files that they
name. Its count: 92 statements, 46 in the entry and 46 in the raw, of which 78 hold, one did not hold as things stood,
two hold in part, and 11 it could not check from the files.

- **Did not hold yet:** the superseded artifact's admit in `.gitignore`. The commit adds that line, and the entry now
  says so.
- **Held in part, each put right:** (1) The entry said that the battery still reaches everything that it reached, and
  after a colon named 41 of the 56 things. It now says "among them", with v0.2's words for the sentences' forms, and
  that one old check is gone, which the count alone did not show. (2) §1 gave the command, which the run's files do
  not hold; the script that ran it now stands there.
- **Read more sharply by a stranger than it was meant, and changed:** "no read of x has been made yet", which no file
  can show; the seat's rows, which are five; and "No pod start is in this", which is item 134's sentence.
- **Could not be checked:** that the gate ran once; the machine; whose the window was, and that there are no
  departures; that the move was a plain `mv`; and what this commit and LOCK-x's draft 2 will hold.
- **Made again by the check, with code of its own or in memory:** every sha256; the superseded artifact's bytes
  against `955c1af`'s; the new artifact, byte for byte, from the analyzer at HEAD; the whole battery, whose lines are
  the run's; every value in which the two artifacts differ; the 13 tuples, from v0.2's rules; and the script's output
  in §2.

After the check the two texts changed as above. The artifacts and the run's files are what it read.
