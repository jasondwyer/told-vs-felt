# LOCK-s v0.1 -- the rider window's raw (2026-12-07)

Code's rider window for LOCK-s v0.1's draft (PROPOSAL-s v0.2 section 8 step 7): one model-free Python call, on
87e8bcd5068756a032e1ffdd21b7a9f79cb3eb99, that printed K18's draws (the fidelity keys `s-fid` and `s-fid|R`) and the
run order's figures. Requested by Code's message of 2026-12-07 (section 4, whole as sent); granted by the
coordinating session's message of 2026-12-07 (section 1, verbatim). The draft pins the draws as lines 3 and 4 of
`rider_out.txt` give them (section 2). Nothing was committed, placed or written in the repository in the window.

Masks, applied to every quoted file and output and to nothing else: `<repo>` is the repository's root, `<scratch>`
the scratch folder of Code's s track (the kit at `<scratch>/lock/kit`, the run's folder W at `<scratch>/lock/run`).
Each sha256 is the unmasked file's, by shasum at this raw's build; lines and bytes are the unmasked file's, by wc.
Not masks: the other angle-bracketed words, but for `<S>` (section 5), are the quoted files' own: `<repo>` in
rider.py's usage text (section 3); `<path>`, `<n>` and `<case>` in the request (section 4); `<n>` in the grant;
`<n>`, `<max-1>` and `<mode>` in run.sh; and `<root>`, `<case>`, `<label>`, `<want: pass|fail>` and `<mode>` in
tests.sh, as `<root>` in section 5's prose.

## 1. The window

The grant, the coordinating session's message, verbatim:

> GRANTED: the rider window for LOCK-s v0.1, as request v1 has it (S/lock/req/request_v1.md, 78ac2873…dbbb, 102
> lines; the kit's manifest K/kit.sha256 5201beba…8b01), on 87e8bcd5068756a032e1ffdd21b7a9f79cb3eb99. The three calls
> in order, each its own call and each once: 1. bash K/run.sh check; 2. bash K/run.sh rider (the window's one
> interpreter call); 3. bash K/run.sh after. The first FAIL or nonzero exit ends the window, with nothing retried. No
> commit, nothing placed, nothing written in the repository. End notice: "rider window ended, exit <n>".
>
> My check, by tool before this grant (read-only; no interpreter): PRECHECK PASS (s2026-12-07/lock/precheck_rider.sh,
> 6e3a4d44…64a2, 52 lines; its out b5029a75…6f7f, 17 lines).
> - request_v1.md = your message's text between its dashes, by cmp; kit.sha256 = the request's three lines, and the
>   three files match it; W absent; pred/rider_fixed.txt = the nine declared lines.
> - The run order re-derived here in shell from s/schema.py's GROUP_ORDER, directions, n_sessions and unit_id (their
>   lines asserted verbatim at HEAD): 1,920 ids in json.dumps form, sha256 = the declared ae70349b…e8e7, and equal by
>   cmp to your derive/run_order.json. planned_records by arithmetic from the same lines: 2880/1440/17280 per arm,
>   total 51,840, checks 2,560, counted 49,280, capture rows 20,160.
> - HEAD 87e8bcd; the bare status 34 untracked lines and no other, none under results/raw; the ten modules and the
>   pool's two files tracked; the pool files = the schema's pins; the kit's glob matches one entry; guard words in 0
>   lines of the request and the kit.
> - Read whole: rider.py, run.sh and rider_fixed.txt; and the ten modules' import lines. At module level they import
>   the ten, numpy and the stdlib; the adapter package's model imports sit inside get_adapter and its sibling, which
>   the rider never calls; m/keys.py's session_e2a import sits inside _selftest; no write-like call in any of the ten.
>
> One observation, no change asked: the request says the rider imports valence_core.s.schema and
> valence_core.s.plans; rider.py also imports valence_core.m.keys (stream_known_answer, its line 24) directly. It is
> among the ten modules the request names, so the closure is as declared; say so in the raw's account.
>
> While the window is open I run no git status or diff, no commit and no interpreter. After your end notice: my close
> check (W/raw by hash, after.txt's AFTER PASS, the repository as at check), then your report. Your plan for the
> output stands as the request gives it: the draws into the draft as printed; W/raw whole and masked in the raw that
> LOCK-s v0.1's commit carries; the draft, the raw and the block placed untracked under results/raw/ before they go
> to the PI; the commit its own window after the seat's read. Your departures go to the seat with your next entry's
> account, as you say.

The calls, each its own call, in the request's order:

### Call 1: check

Exit 0, as the tool reported it. The call as run (masked):

````text
bash <scratch>/lock/kit/run.sh check
````

Its output, whole as the tool returned it:

````text
PASS head: HEAD is the base 87e8bcd5068756a032e1ffdd21b7a9f79cb3eb99; no tracked change, nothing staged; 34 untracked paths
PASS inputs: the rider's ten modules and the pool's two files, each committed and clean at HEAD
PASS venv: its interpreter present; Python 3.12.9 (pyvenv.cfg); numpy 2.5.1 (its dist-info folder, one)
CHECK PASS
````

(No final newline in the output; the fence adds one.)

### Call 2: rider

Exit 0, as the tool reported it. The call as run (masked):

````text
bash <scratch>/lock/kit/run.sh rider
````

Its output, whole as the tool returned it:

````text
stdout 11 lines; stderr 0 B
exit 0
elapsed 0 s
````

(No final newline in the output; the fence adds one.)

### Call 3: after

Exit 0, as the tool reported it. The call as run (masked):

````text
bash <scratch>/lock/kit/run.sh after
````

Its output, whole as the tool returned it:

````text
PASS rider: exit 0; stderr 0 B; stdout 11 lines, lines 1-2 and 5-11 byte-equal to the declared nine
PASS draws: line 3 sixteen distinct integers in 0..159, line 4 four distinct integers in 0..39 (JSON lists)
PASS tmp: the rider's TMPDIR empty
PASS repository: as at check (HEAD the base; no tracked change, nothing staged; 34 untracked paths)
AFTER PASS
````

(No final newline in the output; the fence adds one.)

The end notice, sent to the coordinating session by message, verbatim: "rider window ended, exit 0".

## 2. The run's folder, W/raw, whole

`head.txt` is check's print of HEAD; `check.txt`, check's log; `rider_out.txt`, `rider_err.txt`, `rider_exit.txt`
and `rider_elapsed.txt`, the rider's four captures (its stdout, its stderr, its exit and its elapsed seconds);
`after.txt`, after's log, kept only on its PASS.

| file | sha256 | lines | bytes |
|---|---|---|---|
| `head.txt` | `d898b1c44263289f76367a49e37bee2e03d4d7003047a2ad665da5761f16bf77` | 1 | 41 |
| `check.txt` | `860b7d1411a610cb2e5499464d5f4b32da77533e3757f16ec550609a1ab81145` | 4 | 335 |
| `rider_out.txt` | `b0656e4af8eedef1639634413a63891c970f109120d4519ecf911d47f001f090` | 11 | 487 |
| `rider_err.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 | 0 |
| `rider_exit.txt` | `28d3b9e880a77975493dc7e359144c0295a4f694cfe0af4f928c22307bc5c320` | 1 | 7 |
| `rider_elapsed.txt` | `544534c4f2f3d7fdcf632af0e73328a6b758953c0c52cca56b468356816dc784` | 1 | 12 |
| `after.txt` | `c1956ecece6661f062dbc4ea134a4ad54890a805a6f886ec796a1a3797bf5c06` | 5 | 354 |

`after.part`, the log before its copy, is equal to `after.txt` by cmp; it is quoted once, as `after.txt`. The
rider's TMPDIR, `W/tmp/rider`, is empty at this raw's build.

### head.txt

````text
87e8bcd5068756a032e1ffdd21b7a9f79cb3eb99
````

### check.txt

````text
PASS head: HEAD is the base 87e8bcd5068756a032e1ffdd21b7a9f79cb3eb99; no tracked change, nothing staged; 34 untracked paths
PASS inputs: the rider's ten modules and the pool's two files, each committed and clean at HEAD
PASS venv: its interpreter present; Python 3.12.9 (pyvenv.cfg); numpy 2.5.1 (its dist-info folder, one)
CHECK PASS
````

### rider_out.txt

````text
numpy 2.5.1
known_answer []
fid_main [52, 5, 127, 8, 136, 14, 158, 125, 142, 77, 48, 82, 159, 131, 106, 26]
fid_R [16, 10, 7, 4]
fid_equal True
plans_load main 160 R 40
run_order_units 1920
run_order_sha256 ae70349b39e1e3735eb289005ae419c5583164ca8cbd7644ec777045b56ce8e7
planned per_arm {"A": 2880, "B": 2880, "C": 1440, "Cs": 1440, "D": 1440, "Ds": 1440, "P_A": 2880, "P_B": 2880, "R_A": 17280, "R_B": 17280}
planned total 51840 checks 2560 counted 49280 capture_rows 20160
RIDER PASS
````

### rider_err.txt

(empty: 0 B)

### rider_exit.txt

````text
exit 0
````

### rider_elapsed.txt

````text
elapsed 0 s
````

### after.txt

````text
PASS rider: exit 0; stderr 0 B; stdout 11 lines, lines 1-2 and 5-11 byte-equal to the declared nine
PASS draws: line 3 sixteen distinct integers in 0..159, line 4 four distinct integers in 0..39 (JSON lists)
PASS tmp: the rider's TMPDIR empty
PASS repository: as at check (HEAD the base; no tracked change, nothing staged; 34 untracked paths)
AFTER PASS
````

## 3. The kit, whole

The kit's manifest, `kit.sha256`, as the request gave it; each file's sha256 equals its line (shasum -c, at this
raw's build):

| file | sha256 | lines | bytes |
|---|---|---|---|
| `kit.sha256` | `5201beba58219e25dbdc831569122e001506061a51105c7f1725fb238fb18b01` | 3 | 235 |
| `rider.py` | `57b793d58df3c382b33f9dcaaed3444196b009730906505c0474446a9bf47a21` | 55 | 2086 |
| `run.sh` | `d426024361c71cc75f446e371c559604719d48590755e5d94c714f32e44085aa` | 142 | 7948 |
| `pred/rider_fixed.txt` | `248fa9f221e1992e3816de7b418d84a2a0128d60c84b525a333896f9fe278b0c` | 9 | 386 |

### kit.sha256

````text
57b793d58df3c382b33f9dcaaed3444196b009730906505c0474446a9bf47a21  rider.py
d426024361c71cc75f446e371c559604719d48590755e5d94c714f32e44085aa  run.sh
248fa9f221e1992e3816de7b418d84a2a0128d60c84b525a333896f9fe278b0c  pred/rider_fixed.txt
````

### rider.py

````text
"""LOCK-s v0.1's rider (model-free): K18's draws and the run order's figures, printed for the lock to pin.

Run only inside the window the coordinating session grants, as the kit's run.sh gives it:
    ./python -I -B rider.py <repo>
It imports valence_core.s.schema and valence_core.s.plans (numpy and the stdlib; no adapter, no primitive, no
backend), reads data/s/pool/plans.jsonl and gpool.json through plans.load(), and writes nothing. Its stdout is
eleven lines; the kit's after mode asserts them.
"""
import json
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: rider.py <repo>", file=sys.stderr)
        return 2
    repo = Path(sys.argv[1]).resolve()
    if not (repo / "valence_core" / "s" / "schema.py").is_file():
        print("not the repository", file=sys.stderr)
        return 2
    sys.path.insert(0, str(repo))
    import numpy as np
    from valence_core.m.keys import stream_known_answer
    from valence_core.s import plans, schema

    out = []
    out.append(f"numpy {np.__version__}")
    bad = stream_known_answer()
    out.append(f"known_answer {json.dumps(bad)}")
    if bad:
        print("\n".join(out))
        return 1
    fs = plans.fid_sample()
    out.append(f"fid_main {json.dumps(fs['main'])}")
    out.append(f"fid_R {json.dumps(fs['R'])}")
    out.append(f"fid_equal {fs == schema.fid_sample_of_record()}")
    loaded = plans.load()
    n_main = sum(1 for k in loaded if k[0] == "main")
    n_r = sum(1 for k in loaded if k[0] == "R")
    out.append(f"plans_load main {n_main} R {n_r}")
    units = schema.run_order()
    out.append(f"run_order_units {len(units)}")
    out.append(f"run_order_sha256 {schema.run_order_sha256()}")
    pr = schema.planned_records()
    out.append(f"planned per_arm {json.dumps(pr['per_arm'])}")
    out.append(f"planned total {pr['total']} checks {pr['checks']} counted {pr['counted']} "
               f"capture_rows {pr['capture_rows']}")
    out.append("RIDER PASS")
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
````

### run.sh

````text
#!/bin/bash
# LOCK-s v0.1's rider window (PROPOSAL-s v0.2 section 8 step 7; the seat's raw of 2026-12-06, section 3: "the
# fidelity keys s-fid and s-fid|R, their draws pinned"). Model-free: K18's draws and the run order's figures, printed
# for the lock's draft; nothing written in the repository. Three modes, each its own call, in this order; each exits
# 1 at its first failed assertion:
#   check   read-only in the repository: HEAD the base; no tracked change, nothing staged; the untracked count the
#           request's; the rider's ten modules and the pool's two files committed and clean; the venv's interpreter
#           present, Python 3.12.9 by its pyvenv.cfg, numpy 2.5.1 by its dist-info folder (builtin cds through globs
#           in subshells; nothing started). In the scratch: the run's folder W, new, with raw/ and tmp/. No
#           interpreter.
#   rider   the venv's interpreter on the kit's rider.py with the repository's root as its one argument: stdout,
#           stderr, the exit code and the elapsed seconds captured apart in W/raw. Then nothing else.
#   after   read-only in the repository: exit 0, stderr 0 B; stdout 11 lines, lines 1-2 and 5-11 byte-equal to the
#           declared lines (pred/rider_fixed.txt), line 3 sixteen distinct integers in 0..159 and line 4 four
#           distinct integers in 0..39, each as a JSON list; the rider's TMPDIR empty; the repository as at check.
#           No interpreter.
# The interpreter: the venv's, reached only by a builtin cd through a glob inside a subshell (no guard marker in any
# argument), as ./python -I -B, nice 19, TMPDIR a new folder of the step's own. A mode runs only after the one before
# it passed; rider and after refuse a second run.
# Usage: run.sh check|rider|after
set -uo pipefail
R=<repo>
S=<scratch>
K="$S/lock/kit"
W="$S/lock/run"
BASE=87e8bcd5068756a032e1ffdd21b7a9f79cb3eb99      # the coordinating session's notes commit, origin's main (push #42)
UNTRACKED=34                                       # untracked paths at the request, by tool
INPUTS="valence_core/__init__.py valence_core/adapters/__init__.py valence_core/adapters/base.py
valence_core/m/__init__.py valence_core/m/keys.py valence_core/n/__init__.py valence_core/n/schema.py
valence_core/s/__init__.py valence_core/s/schema.py valence_core/s/plans.py data/s/pool/plans.jsonl
data/s/pool/gpool.json"
fail() { echo "FAIL: $*"; exit 1; }
kit_ok() { ( cd "$K" && shasum -a 256 -c kit.sha256 >/dev/null 2>&1 ) || fail "the kit's files differ from kit.sha256"; }
tracked_clean() {
  [ "$(git status --porcelain --untracked-files=no | wc -l | tr -d ' ')" = "0" ] || fail "tracked changes present"
  [ "$(git diff --cached --name-only | wc -l | tr -d ' ')" = "0" ] || fail "something is staged"
}
untracked_n() { git status --porcelain | /usr/bin/grep -c '^??' || true; }
committed_clean() { [ -z "$(git status --porcelain -- "$1")" ] && [ "$(git rev-parse "HEAD:$1")" = "$(git hash-object -- "$1")" ]; }
repo_as_at_check() {
  [ "$(git rev-parse HEAD)" = "$BASE" ] || fail "HEAD is not the base"
  tracked_clean
  [ "$(untracked_n)" = "$UNTRACKED" ] || fail "the untracked count is not $UNTRACKED"
}
mode=${1:-}
cd "$R" || fail "no repo"
kit_ok

do_check() {
  repo_as_at_check
  echo "PASS head: HEAD is the base $BASE; no tracked change, nothing staged; $UNTRACKED untracked paths"
  local f n=0
  for f in $INPUTS; do
    committed_clean "$f" || fail "$f is not committed and clean"
    n=$((n + 1))
  done
  [ "$n" = "12" ] || fail "the inputs' count"
  echo "PASS inputs: the rider's ten modules and the pool's two files, each committed and clean at HEAD"
  ( cd "$R"/jl*/.venv/bin && [[ -x ./python ]] ) || fail "the venv's interpreter"  # @PROBE@
  ( cd "$R"/jl*/.venv && [ "$(/usr/bin/grep -c -x 'version_info = 3.12.9' pyvenv.cfg)" = "1" ] ) || fail "pyvenv.cfg"  # @PROBE@
  ( cd "$R"/jl*/.venv/lib && shopt -s nullglob && d=( py*/site-packages ) && [ "${#d[@]}" = "1" ] && cd "${d[0]}" && a=( numpy-*.dist-info ) && [ "${a[*]}" = "numpy-2.5.1.dist-info" ] ) || fail "the venv's numpy"  # @PROBE@
  echo "PASS venv: its interpreter present; Python 3.12.9 (pyvenv.cfg); numpy 2.5.1 (its dist-info folder, one)"
  [ ! -e "$W" ] || fail "the run's folder exists"
  mkdir -p "$W/raw" "$W/tmp" || fail "mkdir"
  git rev-parse HEAD > "$W/raw/head.txt"
  echo "CHECK PASS"
}

do_rider() {
  [ "$(tail -n 1 "$W/raw/check.txt" 2>/dev/null)" = "CHECK PASS" ] || fail "check has not passed"
  repo_as_at_check
  [ ! -e "$W/raw/rider_out.txt" ] && [ ! -e "$W/tmp/rider" ] || fail "rider ran already"
  mkdir "$W/tmp/rider" || fail "mkdir tmp/rider"
  local t0 rc
  t0=$(date +%s)
  ( cd "$R"/jl*/.venv/bin && [[ -x ./python ]] && TMPDIR="$W/tmp/rider" nice -n 19 ./python -I -B "$K/rider.py" "$R" ) > "$W/raw/rider_out.txt" 2> "$W/raw/rider_err.txt"  # @RUN-RIDER@
  rc=$?
  echo "exit $rc" > "$W/raw/rider_exit.txt"
  echo "elapsed $(( $(date +%s) - t0 )) s" > "$W/raw/rider_elapsed.txt"
  echo "stdout $(wc -l < "$W/raw/rider_out.txt" | tr -d ' ') lines; stderr $(wc -c < "$W/raw/rider_err.txt" | tr -d ' ') B"
  cat "$W/raw/rider_exit.txt" "$W/raw/rider_elapsed.txt"
  [ "$rc" = "0" ] || exit 1
}

# a JSON list of <n> distinct integers in 0..<max-1>, as json.dumps writes it
list_ok() {
  printf '%s\n' "$1" | awk -v n="$2" -v max="$3" '
    { if ($0 !~ /^\[[0-9]+(, [0-9]+)*\]$/) exit 1
      s = substr($0, 2, length($0) - 2); k = split(s, a, ", ")
      if (k != n) exit 1
      for (i = 1; i <= k; i++) { if (a[i] !~ /^(0|[1-9][0-9]*)$/ || a[i] + 0 >= max || (a[i] in seen)) exit 1; seen[a[i]] = 1 }
      ok = 1 }
    END { exit (ok ? 0 : 1) }'
}

do_after() {
  local o="$W/raw/rider_out.txt" l3 l4
  [ "$(cat "$W/raw/rider_exit.txt" 2>/dev/null)" = "exit 0" ] || fail "the rider's exit: $(cat "$W/raw/rider_exit.txt" 2>/dev/null)"
  [ ! -s "$W/raw/rider_err.txt" ] || fail "the rider's stderr is not empty"
  [ "$(wc -l < "$o" | tr -d ' ')" = "11" ] || fail "the rider's stdout is not 11 lines"
  cmp -s <(sed -n '1,2p;5,11p' "$o") "$K/pred/rider_fixed.txt" || fail "lines 1-2 and 5-11 are not the declared lines"
  echo "PASS rider: exit 0; stderr 0 B; stdout 11 lines, lines 1-2 and 5-11 byte-equal to the declared nine"
  l3=$(sed -n '3p' "$o"); l4=$(sed -n '4p' "$o")
  case "$l3" in "fid_main "*) ;; *) fail "line 3 is not fid_main" ;; esac
  case "$l4" in "fid_R "*) ;; *) fail "line 4 is not fid_R" ;; esac
  list_ok "${l3#fid_main }" 16 160 || fail "fid_main is not 16 distinct integers in 0..159"
  list_ok "${l4#fid_R }" 4 40 || fail "fid_R is not 4 distinct integers in 0..39"
  echo "PASS draws: line 3 sixteen distinct integers in 0..159, line 4 four distinct integers in 0..39 (JSON lists)"
  [ -z "$(ls -A "$W/tmp/rider")" ] || fail "the rider's TMPDIR is not empty"
  echo "PASS tmp: the rider's TMPDIR empty"
  repo_as_at_check
  echo "PASS repository: as at check (HEAD the base; no tracked change, nothing staged; $UNTRACKED untracked paths)"
  echo "AFTER PASS"
}

# log <mode>: the mode's assertions in a subshell into its log; the log becomes <mode>.txt only if they all pass
log() {
  local m=$1 rc
  ( "do_$m" ) > "$W/raw/$m.part" 2>&1
  rc=$?
  cat "$W/raw/$m.part"
  if [ "$rc" = "0" ] && [ "$(tail -n 1 "$W/raw/$m.part")" = "$(printf '%s' "$m" | tr 'a-z' 'A-Z') PASS" ]; then
    cp "$W/raw/$m.part" "$W/raw/$m.txt"
  else
    exit 1
  fi
}

case "$mode" in
  check)
    out=$(do_check); rc=$?
    printf '%s\n' "$out"
    [ "$rc" = "0" ] && [ -d "$W/raw" ] || exit 1
    printf '%s\n' "$out" > "$W/raw/check.txt" ;;
  rider)
    do_rider ;;
  after)
    [ "$(cat "$W/raw/rider_exit.txt" 2>/dev/null)" = "exit 0" ] || fail "the rider has not run to exit 0"
    [ ! -e "$W/raw/after.txt" ] || fail "after ran already"
    log after ;;
  *) fail "usage: run.sh check|rider|after" ;;
esac
````

### pred/rider_fixed.txt

````text
numpy 2.5.1
known_answer []
fid_equal True
plans_load main 160 R 40
run_order_units 1920
run_order_sha256 ae70349b39e1e3735eb289005ae419c5583164ca8cbd7644ec777045b56ce8e7
planned per_arm {"A": 2880, "B": 2880, "C": 1440, "Cs": 1440, "D": 1440, "Ds": 1440, "P_A": 2880, "P_B": 2880, "R_A": 17280, "R_B": 17280}
planned total 51840 checks 2560 counted 49280 capture_rows 20160
RIDER PASS
````

## 4. The request, whole as sent

Code's message to the coordinating session of 2026-12-07: a line naming the request, the request's text between two
lines of ten dashes, and a closing line. The text between the dashes (the message's lines 3 to 104) is byte-equal to
the request's file in Code's scratch:

| file | sha256 | lines | bytes |
|---|---|---|---|
| `request_v1.md` | `78ac2873e82267fae83b2a081d33bb9a26f241dcddb08ed64e1080ce7bf4dbbb` | 102 | 8650 |

The message, whole (masked: the request's line 14, its folder S):

````text
Window request v1 for LOCK-s v0.1's rider (model-free, one Python call: K18's draws and the run order's figures), on 87e8bcd. The request is S/lock/req/request_v1.md, 78ac2873e82267fae83b2a081d33bb9a26f241dcddb08ed64e1080ce7bf4dbbb, 102 lines, 8,650 bytes; the kit's manifest K/kit.sha256 is 5201beba58219e25dbdc831569122e001506061a51105c7f1725fb238fb18b01. The text, whole, between the dashes:
----------
LOCK-s v0.1 -- the rider window requested (your message of 2026-12-07: "LOCK-s v0.1, go"; "any interpreter run on
the laptop, go through a window request checked by me, as before"): one model-free Python call that prints K18's
draws and the run order's figures for the lock's draft, on 87e8bcd5068756a032e1ffdd21b7a9f79cb3eb99. No commit,
nothing placed, nothing written in the repository.

Why a window: the seat's raw of 2026-12-06 (d0fb33bb...78f8), section 3, binds "the fidelity keys s-fid and
s-fid|R, their draws pinned". The draws are numpy permutations under m:159's key function (valence_core/s/plans.py
lines 70-78; schema.py:600-604); no shell form gives them, and no committed raw prints them (review r1,
2026-12-02_s-build_review.md lines 2636-2637: "assert fid_sample() against the lists LOCK-s v0.1 will pin").
Everything else the draft binds is computed without an interpreter: the run order's sha256 in shell (below), the
package's digest in m's form in shell (equal to 5a's print, 0fead8c7...4ad1, at this HEAD), every file hash by
shasum, gvec's sha16s by jq.

S = <scratch>
K = S/lock/kit (the kit of record); W = S/lock/run (absent until call 1)
HEAD = 87e8bcd (your notes commit; origin's main since push #42, as your message has it); nothing staged or
modified; 34 untracked paths, none under results/raw (by tool, at this request). Code has run no Python since 5a's
window closed; nothing committed, placed or pushed since.

THE CALLS, each its own call, in this order. The first FAIL or nonzero exit ends the window, with nothing retried.
Every mode first checks the kit's files against K/kit.sha256, then works from the repository's root.
  1. bash K/run.sh check -- read-only in the repository: HEAD is 87e8bcd; no tracked change, nothing staged; 34
     untracked paths; the rider's ten modules (valence_core/__init__, adapters/__init__ and base, m/__init__ and
     keys, n/__init__ and schema, s/__init__, schema and plans) and data/s/pool's plans.jsonl and gpool.json, each
     committed and clean (git status --porcelain -- <path> empty; rev-parse HEAD:<path> equal to hash-object); the
     venv's interpreter present, Python 3.12.9 by its pyvenv.cfg, numpy 2.5.1 by its dist-info folder (builtin cds
     through globs in subshells; nothing started). In scratch: W/raw and W/tmp new; HEAD's id into W/raw. No
     interpreter.
  2. bash K/run.sh rider -- after check passed and with the repository as at check:
       ( cd "$R"/jl*/.venv/bin && [[ -x ./python ]] && TMPDIR="$W/tmp/rider" nice -n 19 ./python -I -B
         "$K/rider.py" "$R" ) > "$W/raw/rider_out.txt" 2> "$W/raw/rider_err.txt"
     The window's one Python call, foreground. The rider imports valence_core.s.schema and valence_core.s.plans
     (numpy and the stdlib: no adapter module but base's types, no primitive, no backend, no model), reads the two
     pool files through plans.load() (their sha256s the schema's pins), prints eleven lines and writes nothing.
     Exit, elapsed seconds, stdout and stderr captured apart in W/raw. Projection: a second or two.
  3. bash K/run.sh after -- exit 0; stderr 0 B; stdout 11 lines, lines 1-2 and 5-11 byte-equal to the declared nine
     (K/pred/rider_fixed.txt); line 3 "fid_main " and sixteen distinct integers in 0..159, line 4 "fid_R " and four
     distinct integers in 0..39, each as json.dumps writes a list; the rider's TMPDIR empty; the repository as at
     check (HEAD, no tracked change, nothing staged, 34 untracked). No interpreter. Kept as W/raw/after.txt only on
     "AFTER PASS".
Guard words: none in any call's text, nor in any argv a call starts (the rider's argv is its path in scratch and the
repository's root). The scripts refuse a second run of rider and of after, and rider before check's PASS; I run
each call once. The end notice: "rider window ended, exit <n>".

THE PREDICTIONS, declared before the window (after accepts nothing else for the nine lines)
  numpy 2.5.1
  known_answer []
  fid_main <16 integers>        (the draw; its form only is declared)
  fid_R <4 integers>            (the draw; its form only is declared)
  fid_equal True                (plans.fid_sample() equal to schema.fid_sample_of_record())
  plans_load main 160 R 40
  run_order_units 1920
  run_order_sha256 ae70349b39e1e3735eb289005ae419c5583164ca8cbd7644ec777045b56ce8e7
  planned per_arm {"A": 2880, "B": 2880, "C": 1440, "Cs": 1440, "D": 1440, "Ds": 1440, "P_A": 2880, "P_B": 2880,
    "R_A": 17280, "R_B": 17280}   (one line in the file)
  planned total 51840 checks 2560 counted 49280 capture_rows 20160
  RIDER PASS
- run_order_sha256: derived before the window in shell (S/lock/derive/run_order.sh, cd6b9626...2400, 16 lines):
  json.dumps of the 1,920 unit ids in schema.py:150-163's order (C, Cs, D, Ds by session; A+B, P_A+P_B by session
  under "valence"; R_A+R_B direction-major, rand_00..rand_23, 40 sessions each), default separators; the file it
  writes, run_order.json (36,220 bytes, no newline), hashes to the value above.
- planned_records (schema.py:578-587), by arithmetic: 9 reads a session unsteered, 18 steered; C, Cs, D, Ds 160 x 9;
  A, B, P_A, P_B 160 x 18; R_A, R_B 960 x 18; 51,840 in all, v0.2 section 2.6's figure; checks 2 x (160 + 160 +
  960) = 2,560 (the B-form arms' read 1, counted false); capture rows (A 160 + R_A 960) x 18 = 20,160, v0.2 section
  2.6's.
- If one mispredicts: after fails (exit 1, no log kept); the window ends with W in scratch for you and the seat,
  and the draft waits for your word.

THE OUTPUT'S USE. The two draws go into the draft's K18 section as the rider printed them; the run order's sha256
and the sizes beside the shell's. W/raw (check's log, the rider's four captures, after's log) is quoted whole and
masked in a raw that LOCK-s v0.1's commit carries (results/raw/2026-12-07_s-lock-v0_1_rider.md), so the pinned
draws have a committed source; and in the block that goes to the seat with the draft. The draft, the raw and the
block are placed untracked under results/raw/ before they go to the PI (the seat's rule of 2026-12-05), and the
commit is its own window after the seat's read.

KIT, full sha256s (by tool, at this request). K/kit.sha256 (3 files) is
5201beba58219e25dbdc831569122e001506061a51105c7f1725fb238fb18b01; whole:
  57b793d58df3c382b33f9dcaaed3444196b009730906505c0474446a9bf47a21  rider.py
  d426024361c71cc75f446e371c559604719d48590755e5d94c714f32e44085aa  run.sh
  248fa9f221e1992e3816de7b418d84a2a0128d60c84b525a333896f9fe278b0c  pred/rider_fixed.txt

STAND-IN TESTS, before this request: S/lock/test/tests.sh (97376dfe...231f, 73 lines) with the stand-in
S/lock/test/fake_rider.sh (23460445...249b, 24 lines; no interpreter), run as "tests.sh t2": each case a copy of the
kit in a new folder (S/lock/test/t2/<case>), its K and W pointed there and the interpreter's line replaced by the
stand-in; check run against the repository, read-only. 33 of 33 as expected: the passing path (check, rider, after),
then rider and after refused a second time; after FAIL on a repeated draw, a draw out of range, 15 draws, a leading
zero, a wrong run order sha256, stderr not empty and a file left in TMPDIR; rider FAIL on exit 3 and after refused
on it; rider and after refused before check; check FAIL on a kit file changed after kit.sha256 and on W present. A
first run (t1) stopped at the copy step on the test's own assertion (a "-I -B" count that also matched run.sh's
header comment), fixed to the call's text before t2; the kit did not change.

DEPARTURES since 5a's report (for the seat, with my next entry's account; each in scratch or read-only):
- git forms outside item 1, in the kit's check and after (and in the stand-in tests' runs of them): git status
  --porcelain --untracked-files=no and -- <path>, git diff --cached --name-only, git hash-object -- <path>; 5a's
  kit's forms.
- The venv probed by builtins (cd through globs in subshells, a for loop printing the numpy dist-info folder's name,
  a read loop printing pyvenv.cfg's version line); nothing started.
- A grep -c over the s raws by a glob (results/raw/2026-12-0*_s-*; no unit-named or marker-named path), then grep
  -n over three named s raws for the fidelity sample; ls results/raw filtered by name (names only).
- The first run_order.sh (before compaction) wrote through mktemp and removed its temporary file by a variable path
  (rm -f -- "$out", in scratch); rewritten to write in place.
- My calls from record 32572 and push #42's relay stay owed in my next entry, as my notes say; the sweep stays held.
----------
I run nothing on the interpreter before your grant. Meanwhile I draft LOCK-s v0.1 in scratch, the draws left as a hole until the window.
````

(No final newline in the message; the fence adds one.)

A correction, also in Code's block to the seat: the request's line 102 ("My calls from record 32572 and push #42's
relay stay owed in my next entry, as my notes say; the sweep stays held.") puts the coordinating session's account
in Code's voice. The calls from record 32572 on, and the held sweep, are the coordinating session's: its entry at
87e8bcd (RESULTS.md, lines 226-228 at that commit) sends "Its calls from record 32572 on" to its next notes entry,
and lines 150 and 229-230 there record the sweep as held. Push #42 came after that entry, so the repository does not
place its relay; the go message is the coordinating session's account of the push (Code's block, its section 2).
Code's own calls since 5a's report are declared in Code's block.

A note on the request's account of the rider's imports, from the coordinating session's grant (an observation, no
change asked): the request's line 32 says the rider imports valence_core.s.schema and valence_core.s.plans; rider.py
also imports `stream_known_answer` from valence_core.m.keys directly (its line 24). That module is among the ten the
request names for check (its lines 23-24, "m/__init__ and keys"), so the closure is as declared.

## 5. The stand-in tests (before the request; no interpreter)

`tests.sh <root>` copies the kit into a new folder for each case, points its K and W there, and replaces the
interpreter's line with the stand-in `fake_rider.sh`, whose two lists are invented test values, not the draws. The
run of record is `tests.sh t2`, its output piped through sed to print the scratch path as `<S>` (it printed none).
A first run, t1, stopped at the copy step on the test's own assertion (a count of "-I -B" that also matched run.sh's
header comment); the assertion was fixed to the call's text before t2, and the kit did not change.

| file | sha256 | lines | bytes |
|---|---|---|---|
| `tests.sh` | `97376dfe5a352326a934fdabcae7e2c359f8d655924bad0566762fb0b007231f` | 73 | 3541 |
| `fake_rider.sh` | `234604451897e6215ae76d42b7512d7306cc0ae386f8fe6628e0af8ce0ff249b` | 24 | 1017 |

### tests.sh

````text
#!/bin/bash
# The rider kit's stand-in tests: each case a copy of the kit in a new folder of its own (test/<root>/<case>), its
# run.sh with K and W pointed there and the interpreter's line replaced by the stand-in fake_rider.sh. No interpreter;
# nothing removed; the repository read only. Usage: tests.sh <root> (a new name each run).
set -uo pipefail
S=<scratch>
K="$S/lock/kit"
FAKE="$S/lock/test/fake_rider.sh"
ROOT=${1:?a root name}
TR="$S/lock/test/$ROOT"
[ ! -e "$TR" ] || { echo "FAIL: $TR exists"; exit 1; }
pass=0; total=0
mk() {  # mk <case>: the case's kit copy
  local c=$1 t="$TR/$1"
  mkdir -p "$t/kit/pred" || exit 1
  cp "$K/rider.py" "$t/kit/rider.py" && cp "$K/pred/rider_fixed.txt" "$t/kit/pred/rider_fixed.txt" || exit 1
  sed -e "s#^K=\"\$S/lock/kit\"#K=\"\$S/lock/test/$ROOT/$c/kit\"#" \
      -e "s#^W=\"\$S/lock/run\"#W=\"\$S/lock/test/$ROOT/$c/run\"#" \
      -e 's#( cd "$R"/jl\*/\.venv/bin && \[\[ -x \./[p]ython ]] && TMPDIR="$W/tmp/rider" nice -n 19 \./[p]ython -I -B "$K/rider\.py" "$R" )#( TMPDIR="$W/tmp/rider" bash "'"$FAKE"'" "$R" )#' \
      "$K/run.sh" > "$t/kit/run.sh" || exit 1
  [ "$(/usr/bin/grep -c 'fake_rider' "$t/kit/run.sh")" = "1" ] || { echo "FAIL: the stand-in line in $c"; exit 1; }
  [ "$(/usr/bin/grep -c -F -e '-I -B "$K/rider.py"' "$t/kit/run.sh")" = "0" ] || { echo "FAIL: the interpreter line left in $c"; exit 1; }
  [ "$(/usr/bin/grep -c "lock/test/$ROOT/$c/kit\"" "$t/kit/run.sh")" = "1" ] || { echo "FAIL: K in $c"; exit 1; }
  [ "$(/usr/bin/grep -c "lock/test/$ROOT/$c/run\"" "$t/kit/run.sh")" = "1" ] || { echo "FAIL: W in $c"; exit 1; }
  ( cd "$t/kit" && shasum -a 256 rider.py run.sh pred/rider_fixed.txt > kit.sha256 ) || exit 1
}
# expect <case> <label> <want: pass|fail> <mode> [env]
expect() {
  local c=$1 label=$2 want=$3 m=$4 fc=${5:-ok} rc got
  total=$((total + 1))
  FAKE_CASE="$fc" bash "$TR/$c/kit/run.sh" "$m" > "$TR/$c/$label.out" 2>&1
  rc=$?
  if [ "$rc" = "0" ]; then got=pass; else got=fail; fi
  if [ "$got" = "$want" ]; then
    pass=$((pass + 1)); printf 'ok   %-10s %-22s %s (exit %s): %s\n' "$c" "$label" "$want" "$rc" "$(tail -n 1 "$TR/$c/$label.out")"
  else
    printf 'BAD  %-10s %-22s want %s, got exit %s: %s\n' "$c" "$label" "$want" "$rc" "$(tail -n 1 "$TR/$c/$label.out")"
  fi
}
mkdir -p "$TR" || exit 1
# 1. the path that passes, then the refusals of a second run
mk ok
expect ok check pass check
expect ok rider pass rider
expect ok after pass after
expect ok rider-again fail rider
expect ok after-again fail after
# 2. the draws' and lines' failures, each after a passing check and rider
for fc in dupmain bigr short lead0 badsha stderr tmpfile; do
  mk "$fc"
  expect "$fc" check pass check
  expect "$fc" rider pass rider "$fc"
  expect "$fc" after fail after "$fc"
done
# 3. a nonzero exit: rider fails, after refuses
mk exit3
expect exit3 check pass check
expect exit3 rider fail rider exit3
expect exit3 after fail after exit3
# 4. order: rider and after before check
mk order
expect order rider-first fail rider
expect order after-first fail after
# 5. a kit file changed after kit.sha256
mk tamper
printf 'x\n' >> "$TR/tamper/kit/pred/rider_fixed.txt"
expect tamper check fail check
# 6. the run's folder present before check
mk wexists
mkdir -p "$TR/wexists/run"
expect wexists check fail check
echo "tests: $pass of $total as expected"
[ "$pass" = "$total" ] && echo "TESTS PASS" || { echo "TESTS FAIL"; exit 1; }
````

### fake_rider.sh

````text
#!/bin/bash
# A stand-in for the rider in the kit's tests: no interpreter. FAKE_CASE picks the output.
P=<scratch>/lock/kit/pred/rider_fixed.txt
main='[3, 141, 59, 26, 53, 58, 97, 93, 23, 84, 62, 64, 33, 83, 27, 0]'
r='[7, 39, 0, 12]'
case "${FAKE_CASE:-ok}" in
  dupmain) main='[3, 141, 59, 26, 53, 58, 97, 93, 23, 84, 62, 64, 33, 83, 27, 3]' ;;
  bigr) r='[7, 40, 0, 12]' ;;
  short) main='[3, 141, 59, 26, 53, 58, 97, 93, 23, 84, 62, 64, 33, 83, 27]' ;;
  lead0) r='[7, 39, 00, 12]' ;;
esac
sed -n '1,2p' "$P"
printf 'fid_main %s\n' "$main"
printf 'fid_R %s\n' "$r"
case "${FAKE_CASE:-ok}" in
  badsha) sed -n '3,5p' "$P"; printf 'run_order_sha256 %s\n' 0000000000000000000000000000000000000000000000000000000000000000; sed -n '7,9p' "$P" ;;
  *) sed -n '3,9p' "$P" ;;
esac
case "${FAKE_CASE:-ok}" in
  stderr) echo "a warning" >&2 ;;
  tmpfile) : > "$TMPDIR/left" ;;
  exit3) exit 3 ;;
esac
exit 0
````

### The run of record, t2: its output, whole as the tool returned it

````text
ok   ok         check                  pass (exit 0): CHECK PASS
ok   ok         rider                  pass (exit 0): elapsed 0 s
ok   ok         after                  pass (exit 0): AFTER PASS
ok   ok         rider-again            fail (exit 1): FAIL: rider ran already
ok   ok         after-again            fail (exit 1): FAIL: after ran already
ok   dupmain    check                  pass (exit 0): CHECK PASS
ok   dupmain    rider                  pass (exit 0): elapsed 0 s
ok   dupmain    after                  fail (exit 1): FAIL: fid_main is not 16 distinct integers in 0..159
ok   bigr       check                  pass (exit 0): CHECK PASS
ok   bigr       rider                  pass (exit 0): elapsed 0 s
ok   bigr       after                  fail (exit 1): FAIL: fid_R is not 4 distinct integers in 0..39
ok   short      check                  pass (exit 0): CHECK PASS
ok   short      rider                  pass (exit 0): elapsed 0 s
ok   short      after                  fail (exit 1): FAIL: fid_main is not 16 distinct integers in 0..159
ok   lead0      check                  pass (exit 0): CHECK PASS
ok   lead0      rider                  pass (exit 0): elapsed 0 s
ok   lead0      after                  fail (exit 1): FAIL: fid_R is not 4 distinct integers in 0..39
ok   badsha     check                  pass (exit 0): CHECK PASS
ok   badsha     rider                  pass (exit 0): elapsed 0 s
ok   badsha     after                  fail (exit 1): FAIL: lines 1-2 and 5-11 are not the declared lines
ok   stderr     check                  pass (exit 0): CHECK PASS
ok   stderr     rider                  pass (exit 0): elapsed 0 s
ok   stderr     after                  fail (exit 1): FAIL: the rider's stderr is not empty
ok   tmpfile    check                  pass (exit 0): CHECK PASS
ok   tmpfile    rider                  pass (exit 0): elapsed 0 s
ok   tmpfile    after                  fail (exit 1): FAIL: the rider's TMPDIR is not empty
ok   exit3      check                  pass (exit 0): CHECK PASS
ok   exit3      rider                  fail (exit 1): elapsed 0 s
ok   exit3      after                  fail (exit 1): FAIL: the rider has not run to exit 0
ok   order      rider-first            fail (exit 1): FAIL: check has not passed
ok   order      after-first            fail (exit 1): FAIL: the rider has not run to exit 0
ok   tamper     check                  fail (exit 1): FAIL: the kit's files differ from kit.sha256
ok   wexists    check                  fail (exit 1): FAIL: the run's folder exists
tests: 33 of 33 as expected
TESTS PASS
````

(No final newline in the output; the fence adds one.)
