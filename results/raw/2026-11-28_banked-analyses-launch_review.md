# The banked analyses (the seat's raw of 2026-11-28 (H)): the launch files, their two blind reviews and dispositions, the checks, the stand-in tests, and the window's steps (the n-analyzer session)

PI date 2026-11-28. The kit is in the n-analyzer session's scratch at <scratch>/n10/kit. The coordinating session read and checked it before it granted the run's window at `45c42c5` (on AC power), which covered the launch files v4 as sent. The scripts themselves are committed beside this raw (`scripts/banked_margins.py`, `scripts/banked_random_cosines.py`). The v1 and v3 bytes the reviews read stay in scratch; their sha256s are in the frozen lists (parts 10 and 11). No Python of any kind ran before the window. The stand-ins are bash scripts named python in fake roots.

## 1. The launch manifest, v4

`kit/launch_manifest.sha256`, sha256 `a0fc4c3ea69e5bee3bbb4cffecb6a3264feef357627bfc45020261732ade237d`, 6 lines in scratch.

````text
0e1d7b89d647b7b8e806f8dc58817255516de59d412848693087f4c1a06ec785  banked_steps.sh
84fa06989e6f6a13b9427e79d40deb48e1fdbadf3acbb2378ceb76ae6a65a811  inputs.sha256
7ef9c17419f8ff3ffb9773968eabfe64c5b6fa41f23a7c3e9edbe0e90e269648  scripts.sha256
1c214020c72b8f12b60e809c98901cde916f3913a473da2eb372baf563b913fd  NOTES.md
d56d5d807cc809b0c557c05068681f73253d16c788c967159e025de12d31cd9a  scripts/banked_margins.py
40585ea15f022b0c4b7879252d52a38cde624d944f3d308a0216f86cc9e9a59b  scripts/banked_random_cosines.py
````

## 2. The steps file v4, as run

`kit/banked_steps.sh`, sha256 `0e1d7b89d647b7b8e806f8dc58817255516de59d412848693087f4c1a06ec785`, 450 lines in scratch.

````bash
#!/bin/bash
# banked_steps.sh v4 -- the two banked analyses of the seat's raw of 2026-11-28 (H) (rule 11; the PI's routing of
# 2026-11-28, section E, items 8 and 9, "[go]"), run model-free on the laptop: the n-analyzer session's launch file.
#
# Usage: /bin/bash <this file> check|place|run|wait|after -- each mode its own call, in this order, inside the window.
# No mode runs Python but run's one launch (through inner: six invocations in order, each only after the one before
# it ended 0); shasum (a Perl script) is used by name; the modes write only in this folder (run/, tmp/, raw/) and,
# in place, the two scripts into scripts/; the scripts alone write their four outputs.
#   check  before place, each asserted: HEAD descends from 45c42c5; the 26 pinned inputs each clean, HEAD's blob,
#          at its sha256 in inputs.sha256 and last touched at its commit of record (raw (H): 45c42c5, the
#          coordinating session's commit that first committed it); valence_core/ and scripts/ clean; the two scripts
#          absent from scripts/ and at their pins here; the four outputs and the five raws' names absent; run/ and
#          tmp/ absent; the venv's bin one folder, physical, holding an executable python (builtins); no process
#          naming the run, none named python; the five thread variables unset; AC power; Low Power Mode off; the
#          venv's versions of record; the base interpreter's folder name (env.txt's) free of guard markers. Prints
#          "check (pre): ALL PASS" or exits 1.
#   place  the two scripts copied into scripts/ (refused if either is there), each at its pin after the copy.
#   run    check's conditions with the scripts placed (kept as run/check.txt; refused unless ALL PASS); run/ and
#          tmp/ made; the environment to run/env.txt; then the one launch, nohup caffeinate -is /bin/bash <this file>
#          inner, its PID to run/pid.txt (caffeinate runs the command in its own PID and holds its assertion in a
#          child, so the PID is inner's).
#   inner  run's child, never called by hand: the six invocations in order (nice 19, -I -B, TMPDIR tmp/, absolute
#          paths, --date the calendar date at launch), each's stdout, stderr, exit and seconds to run/<i>_*.txt; a
#          nonzero exit ends the sequence there; then run/secs.txt and, last, run/exit.txt (0, or the first nonzero).
#   wait   the end-wait on the PID alone (kill -0 and the PID's own command line every POLL s), then no process
#          naming the run. Launched through the Bash tool's background mode.
#   after  once the PID has ended: the raws of the invocations that ran built in raw/ (the root as <repo>; the
#          environment and the check at launch beside them) and screened; on exit 0 every output checked against
#          its printed sha256, the pins and the tree; on any other end it stops after the raws, with the exit's
#          meaning and the outputs present.
set -u
export LC_ALL=C
R=<repo>
L=<scratch>/n10/kit
SELF=$L/banked_steps.sh
PINS=$L/inputs.sha256
SPINS=$L/scripts.sha256
W=$L/run
T=$L/tmp
BASE=45c42c5
POLL=5
NPINS=26
PY_VERSION="version_info = 3.12.9"
NP_DIST="numpy-2.5.1.dist-info"
SPEC=results/raw/2026-11-28_banked-analyses-margins-and-random-cosines_design-to-code_answers.md
SCRIPTS="banked_margins.py banked_random_cosines.py"
OUTS="data/e2a/banked_margins_e2a_2026-11-28.json data/f/banked_margins_f_2026-11-28.json data/e2b/banked_margins_e2b_2026-11-28.json data/n/banked_random_cosines_2026-11-28.json"
RAWS="2026-11-28_banked-analyses_selftests.txt 2026-11-28_banked-margins_e2a.txt 2026-11-28_banked-margins_f.txt 2026-11-28_banked-margins_e2b.txt 2026-11-28_banked-random-cosines.txt"
RUNPAT='[b]anked_margins[.]py|[b]anked_random_cosines[.]py|banked_steps[.]sh inner'

rev_of() {   # each pinned file's commit of record: the last commit that touched it
  case "$1" in
    results/raw/2026-11-28_banked-analyses-margins-and-random-cosines_design-to-code_answers.md) echo 45c42c5 ;;
    data/e2a/sessions.jsonl) echo d49bb5d ;;
    data/configs/e2b_audit_v2.json) echo c1d2c20 ;;
    data/e2a/analysis.correction-of-record.json) echo e60b633 ;;
    data/f/sessions.jsonl|data/f/screen_analysis.json) echo 50906bf ;;
    data/e2b/verdict_campaign.json|data/e2b/verdict_analysis.json) echo 485cc94 ;;
    data/n/gvec/gvec.json|data/n/gvec/directions_L32.npy) echo e3b48ed ;;
    data/n/verdicts/N-pod_VERDICTS.json) echo 0f3d8c0 ;;
    scripts/e2a_recount.py) echo 00fc4ef ;;
    scripts/e2b_verdict_analyze.py) echo a2f074d ;;
    valence_core/__init__.py) echo c5b8f1a ;;
    valence_core/adapters/__init__.py) echo 1465b34 ;;
    valence_core/adapters/base.py) echo 7da9509 ;;
    valence_core/session.py) echo a7eaa94 ;;
    valence_core/stats.py) echo e16e76f ;;
    valence_core/m/__init__.py) echo c75d4d8 ;;
    valence_core/m/keys.py) echo 5f7b968 ;;
    valence_core/n/__init__.py) echo 5a97527 ;;
    valence_core/n/keys.py) echo 89a55c3 ;;
    valence_core/n/gvec.py|valence_core/n/directions.py) echo 616e940 ;;
    valence_core/n/schema.py) echo ef105f1 ;;
    valence_core/extract.py) echo 6897b67 ;;
    *) echo none ;;
  esac
}

out_of() {   # each run invocation's output; the self-tests have none
  case "$1" in
    3) echo data/e2a/banked_margins_e2a_2026-11-28.json ;;
    4) echo data/f/banked_margins_f_2026-11-28.json ;;
    5) echo data/e2b/banked_margins_e2b_2026-11-28.json ;;
    6) echo data/n/banked_random_cosines_2026-11-28.json ;;
    *) echo none ;;
  esac
}

cmd_of() {   # each invocation's script and arguments, as the raw prints them (the date in place of D)
  case "$1" in
    1) echo "scripts/banked_margins.py selftest" ;;
    2) echo "scripts/banked_random_cosines.py selftest" ;;
    3) echo "scripts/banked_margins.py run --unit e2a --date D" ;;
    4) echo "scripts/banked_margins.py run --unit f --date D" ;;
    5) echo "scripts/banked_margins.py run --unit e2b --date D" ;;
    6) echo "scripts/banked_random_cosines.py run --date D" ;;
  esac
}

say() { printf '%s\n' "$*"; }
abbr() { printf '%s...%s' "$(printf '%s' "$1" | cut -c1-8)" "$(printf '%s' "$1" | cut -c61-64)"; }
pin_of() { sed -n "s|^\([0-9a-f]\{64\}\)  $1\$|\1|p" "$2"; }

venv_versions() {   # the venv's version line and numpy's dist-info folder, by builtins and relative names
  local pv nv
  pv=$( set -- "$R"/jl*/.venv; [ $# -eq 1 ] && [ -d "$1" ] && cd "$1" && /usr/bin/grep -E '^version_info' pyvenv.cfg | head -n 1 | tr -s ' ' )
  nv=$( set -- "$R"/jl*/.venv/lib/python3*/site-packages; [ $# -eq 1 ] && [ -d "$1" ] && cd "$1" && ls -d numpy-*.dist-info 2>/dev/null )
  say "$pv; $nv"
}

threads_set() {   # the five thread variables that are set, if any
  local v x s=""
  for v in OMP_NUM_THREADS OPENBLAS_NUM_THREADS MKL_NUM_THREADS VECLIB_MAXIMUM_THREADS NUMEXPR_NUM_THREADS; do
    eval "x=\${$v+set}"
    [ -n "$x" ] && s="$s $v"
  done
  say "$s"
}

check() {   # $1 = pre (before place) or post (the scripts placed)
  local phase=${1:-pre} ok=1 p rev full last st h w o out rc names n m t s x
  say "check ($phase): the calendar date $(date +%F)"
  h=$(git -C "$R" rev-parse HEAD)
  if [ -n "$h" ] && git -C "$R" merge-base --is-ancestor "$BASE" HEAD; then
    say "PASS HEAD $h descends from $(git -C "$R" rev-parse --verify -q "$BASE^{commit}")"
  else
    say "FAIL HEAD does not descend from $BASE"; ok=0
  fi
  names=$(cut -c67- "$PINS" | tr '\n' ' ')
  n=$(wc -l < "$PINS" | tr -d ' ')
  if [ "$n" = "$NPINS" ] && [ "$(cut -c67- "$PINS" | sort -u | wc -l | tr -d ' ')" = "$NPINS" ]; then
    say "PASS inputs.sha256 names $NPINS distinct files"
  else
    say "FAIL inputs.sha256 does not name $NPINS distinct files"; ok=0
  fi
  for p in $names; do
    rev=$(rev_of "$p")
    st=$(git -C "$R" status --porcelain -- "$p")
    h=$(git -C "$R" rev-parse --verify -q "HEAD:$p")
    w=$(git -C "$R" hash-object -- "$p" 2>/dev/null)
    if [ "$rev" = none ]; then
      say "FAIL $p: no commit of record in rev_of"; ok=0
      continue
    fi
    full=$(git -C "$R" rev-parse --verify -q "$rev^{commit}")
    last=$(git -C "$R" log --format=%H -n 1 -- "$p")
    o=$(git -C "$R" rev-parse --verify -q "$rev:$p")
    if [ -n "$full" ] && [ "$full" = "$last" ] && [ -z "$st" ] && [ -n "$h" ] && [ "$h" = "$w" ] && [ "$h" = "$o" ]; then
      say "PASS $p: clean, HEAD's blob, last touched at $rev"
    else
      say "FAIL $p: not clean, not HEAD's blob, or touched after $rev"; ok=0
    fi
  done
  out=$(cd "$R" && shasum -a 256 -c "$PINS" 2>&1); rc=$?
  n=$(printf '%s\n' "$out" | /usr/bin/grep -c ': OK$')
  if [ "$rc" = 0 ] && [ "$n" = "$NPINS" ]; then
    say "PASS the $NPINS sha256s are inputs.sha256's"
  else
    printf '%s\n' "$out" | /usr/bin/grep -v ': OK$' | sed 's/^/  shasum: /'
    say "FAIL the sha256s: shasum exit $rc, $n of $NPINS OK"; ok=0
  fi
  n=$(git -C "$R" status --porcelain -- valence_core | wc -l | tr -d ' ')
  if [ "$n" = 0 ]; then say "PASS valence_core/ clean (git status, by count)"; else say "FAIL valence_core/: $n status lines"; ok=0; fi
  x=$( (cd "$L" && shasum -a 256 -c "$SPINS" 2>&1) | /usr/bin/grep -c ': OK$')
  if [ "$x" = 2 ]; then say "PASS the two scripts here at their pins"; else say "FAIL $x of the two scripts here at their pins"; ok=0; fi
  if [ "$phase" = pre ]; then
    n=$(git -C "$R" status --porcelain -- scripts | wc -l | tr -d ' ')
    if [ "$n" = 0 ]; then say "PASS scripts/ clean (git status, by count)"; else say "FAIL scripts/: $n status lines"; ok=0; fi
    m=0; for s in $SCRIPTS; do [ -e "$R/scripts/$s" ] && m=$((m + 1)); done
    if [ "$m" = 0 ]; then say "PASS the two scripts absent from scripts/"; else say "FAIL $m of the two scripts already in scripts/"; ok=0; fi
  else
    t=$(git -C "$R" status --porcelain -- scripts | sort | tr '\n' ' ')
    if [ "$t" = "?? scripts/banked_margins.py ?? scripts/banked_random_cosines.py " ]; then
      say "PASS scripts/: the two placed scripts alone, untracked"
    else
      say "FAIL scripts/ status: [$t]"; ok=0
    fi
    x=$( (cd "$R" && shasum -a 256 -c "$SPINS" 2>&1) | /usr/bin/grep -c ': OK$')
    if [ "$x" = 2 ]; then say "PASS the two placed scripts at their pins"; else say "FAIL $x of the two placed scripts at their pins"; ok=0; fi
  fi
  m=0; for p in $OUTS; do { [ -e "$R/$p" ] || [ -L "$R/$p" ]; } && m=$((m + 1)); done
  if [ "$m" = 0 ]; then say "PASS the four outputs absent"; else say "FAIL $m of the four outputs present"; ok=0; fi
  m=0; for p in $RAWS; do [ -e "$R/results/raw/$p" ] && m=$((m + 1)); [ -e "$L/raw/$p" ] && m=$((m + 1)); done
  if [ "$m" = 0 ]; then say "PASS the five raws' names absent (results/raw and raw/, by name)"; else say "FAIL $m raw names present"; ok=0; fi
  if [ "$phase" = pre ]; then
    if [ -e "$W" ] || [ -e "$T" ]; then say "FAIL run/ or tmp/ exists"; ok=0; else say "PASS run/ and tmp/ absent"; fi
  fi
  if ( set -- "$R"/jl*/.venv/bin; [ $# -eq 1 ] && [ -d "$1" ] && cd "$1" && [ "$(pwd -P)" = "$1" ] && [ -x ./python ] ); then
    say "PASS the venv's bin: one match of its glob, a physical path, ./python executable"
  else
    say "FAIL the venv's bin: not one match, not a physical path, or no executable ./python"; ok=0
  fi
  n=$(pgrep -f "$RUNPAT" | wc -l | tr -d ' ')
  m=$(ps -A -o comm= | /usr/bin/grep -c -E '(^|/)[p]ython[0-9.]*$')
  if [ "$n" = 0 ] && [ "$m" = 0 ]; then say "PASS no process names the run, none is named python"; else say "FAIL $n processes name the run, $m are named python"; ok=0; fi
  t=$(threads_set)
  if [ -z "$t" ]; then say "PASS the five thread variables unset"; else say "FAIL thread variables set:$t"; ok=0; fi
  if pmset -g batt | head -n 1 | /usr/bin/grep -q -F "'AC Power'"; then say "PASS AC power"; else say "FAIL not on AC power"; ok=0; fi
  if [ "$(pmset -g | awk '$1 == "powermode" {print $2}')" = 0 ]; then say "PASS Low Power Mode off (powermode 0)"; else say "FAIL Low Power Mode not off"; ok=0; fi
  t=$(venv_versions)
  if [ "$t" = "$PY_VERSION; $NP_DIST" ]; then say "PASS the venv's versions of record: $t"; else say "FAIL the venv's versions: [$t]"; ok=0; fi
  n=$(env_bi | /usr/bin/grep -c -i -e '[j]lens' -e '[q]wen' -e '[m]lx' -e '[o]lmo' -e '[i]pykernel')
  if [ "$n" = 0 ]; then say "PASS the base interpreter's folder name, which env.txt records, carries no guard marker (bracketed patterns)"; else say "FAIL the base interpreter's folder name carries a guard marker"; ok=0; fi
  if [ "$ok" = 1 ]; then say "check ($phase): ALL PASS"; return 0; fi
  say "check ($phase): FAIL"; return 1
}

place() {
  local s x
  for s in $SCRIPTS; do
    if [ -e "$R/scripts/$s" ] || [ -L "$R/scripts/$s" ]; then say "REFUSED: scripts/$s exists; nothing placed"; return 1; fi
  done
  x=$( (cd "$L" && shasum -a 256 -c "$SPINS" 2>&1) | /usr/bin/grep -c ': OK$')
  if [ "$x" != 2 ]; then say "REFUSED: $x of the two scripts here at their pins; nothing placed"; return 1; fi
  for s in $SCRIPTS; do cp "$L/scripts/$s" "$R/scripts/$s" || { say "FAIL cp $s"; return 1; }; done
  (cd "$R" && shasum -a 256 -c "$SPINS") | sed 's/^/  /'
  x=$( (cd "$R" && shasum -a 256 -c "$SPINS" 2>&1) | /usr/bin/grep -c ': OK$')
  if [ "$x" = 2 ]; then say "place: PASS (the two scripts in scripts/, each at its pin)"; return 0; fi
  say "place: FAIL ($x of 2 at their pins)"; return 1
}

env_bi() {   # the folder the venv python's base interpreter sits in, by builtins (one readlink a hop; N2)
  ( set -- "$R"/jl*/.venv/bin; [ $# -eq 1 ] && [ -d "$1" ] && cd "$1" && t=$(readlink python) \
    && case $t in */*) ;; *) t=$(readlink "$t") ;; esac && t=${t%/*} && t=${t%/*} && printf '%s' "${t##*/}" )
}

env_lines() {   # run/env.txt, five lines
  local bi t
  bi=$(env_bi)
  t=$(threads_set)
  say "bash $BASH_VERSION; macOS $(sw_vers -productVersion); hw.ncpu $(sysctl -n hw.ncpu)"
  say "venv $(venv_versions); its python links to the base interpreter in a folder named ${bi:-?}"
  say "power $(pmset -g batt | head -n 1 | sed "s/^Now drawing from //; s/'//g"); powermode $(pmset -g | awk '$1 == "powermode" {print $2}')"
  say "$(pmset -g stats | tr '\n' ' ' | sed 's/ *$//')"
  if [ -z "$t" ]; then say "the five thread variables unset"; else say "thread variables set:$t"; fi
}

run() {
  local out d h pid
  out=$(check post)
  if ! printf '%s\n' "$out" | /usr/bin/grep -q -x 'check (post): ALL PASS'; then
    printf '%s\n' "$out"; say "REFUSED: check did not pass; nothing launched"; return 1
  fi
  mkdir "$W" 2>/dev/null || { say "REFUSED: run/ exists: one run"; return 1; }
  mkdir "$T" || { say "REFUSED: tmp/ was not made"; return 1; }
  printf '%s\n' "$out" > "$W/check.txt"
  d=$(date +%F)
  h=$(git -C "$R" rev-parse HEAD)
  printf '%s\n' "$d" > "$W/date.txt"
  printf '%s\n' "$h" > "$W/head.txt"
  env_lines > "$W/env.txt"
  nohup caffeinate -is /bin/bash "$SELF" inner > /dev/null 2>&1 < /dev/null &
  pid=$!
  disown
  printf '%s\n' "$pid" > "$W/pid.txt"
  if kill -0 "$pid" 2>/dev/null; then
    say "run: launched under nohup caffeinate -is, PID $pid; the PI date $d; HEAD $h"
  else
    say "run: the PID $pid had already ended at launch; wait, then after"
  fi
  return 0
}

inv() {   # one invocation: $1 its index, $2 the script, the rest its arguments
  local i=$1 s=$2 rc t0 t1
  shift 2
  t0=$(date +%s)
  ( b=( "$R"/jl*/.venv/bin ); { [ "${#b[@]}" -eq 1 ] && [ -d "${b[0]}" ]; } || exit 97; cd "${b[0]}" || exit 98
    TMPDIR="$T" nice -n 19 ./python -I -B "$R/scripts/$s" "$@" ) > "$W/${i}_out.txt" 2> "$W/${i}_err.txt"
  rc=$?
  t1=$(date +%s)
  printf '%s\n' "$((t1 - t0))" > "$W/${i}_secs.txt"
  printf '%s\n' "$rc" > "$W/${i}_exit.txt"
  return "$rc"
}

inner() {
  local d t0 t1 rc
  if [ ! -f "$W/date.txt" ] || [ -e "$W/exit.txt" ] || [ -e "$W/1_out.txt" ]; then say "inner: not from run"; return 1; fi
  d=$(cat "$W/date.txt")
  t0=$(date +%s)
  inv 1 banked_margins.py selftest; rc=$?
  [ "$rc" = 0 ] && { inv 2 banked_random_cosines.py selftest; rc=$?; }
  [ "$rc" = 0 ] && { inv 3 banked_margins.py run --unit e2a --date "$d"; rc=$?; }
  [ "$rc" = 0 ] && { inv 4 banked_margins.py run --unit f --date "$d"; rc=$?; }
  [ "$rc" = 0 ] && { inv 5 banked_margins.py run --unit e2b --date "$d"; rc=$?; }
  [ "$rc" = 0 ] && { inv 6 banked_random_cosines.py run --date "$d"; rc=$?; }
  t1=$(date +%s)
  printf '%s\n' "$((t1 - t0))" > "$W/secs.txt"
  printf '%s\n' "$rc" > "$W/exit.txt"
}

waitpid() {
  local pid c n
  pid=$(cat "$W/pid.txt" 2>/dev/null)
  [ -n "$pid" ] || { say "wait: no PID in run/pid.txt"; return 1; }
  while kill -0 "$pid" 2>/dev/null; do
    c=$(ps -o command= -p "$pid" 2>/dev/null)
    case "$c" in
      *"banked_steps.sh inner"*|"") ;;
      *) say "wait: the PID $pid no longer names the run; stopping the wait"; return 1 ;;
    esac
    sleep "$POLL"
  done
  n=$(pgrep -f "$RUNPAT" | wc -l | tr -d ' ')
  c=0
  while [ "$n" != 0 ] && [ "$c" -lt 10 ]; do   # caffeinate's assertion holder ends just after its parent
    sleep 1; c=$((c + 1)); n=$(pgrep -f "$RUNPAT" | wc -l | tr -d ' ')
  done
  say "wait: the PID $pid has ended; processes naming the run: $n"
  [ "$n" = 0 ]
}

meaning() {
  case "$1" in
    none) say "no exit status: the run was interrupted before the sequence returned; outputs may stand partial" ;;
    1) say "exit 1: an error the script did not catch (its traceback in stderr); nothing more ran" ;;
    2) say "exit 2: a refusal (the script writes nothing when it refuses) or a usage error; nothing more ran" ;;
    4) say "exit 4: a STOP, or a self-test check failed (nothing written); nothing more ran: to the coordinating session" ;;
    97) say "exit 97: the venv's glob matched no folder, or more than one; nothing ran" ;;
    98) say "exit 98: cd into the venv's bin failed; nothing ran" ;;
    126|127) say "exit $1: ./python not executable or not found; nothing ran" ;;
    *) if [ "$1" -gt 128 ] 2>/dev/null; then say "exit $1: killed by signal $(($1 - 128)); outputs may stand partial"; else say "exit $1: not an exit this file expects"; fi ;;
  esac
}

raw_of() {   # the raw an invocation's output goes to
  case "$1" in
    1|2) echo 2026-11-28_banked-analyses_selftests.txt ;;
    3) echo 2026-11-28_banked-margins_e2a.txt ;;
    4) echo 2026-11-28_banked-margins_f.txt ;;
    5) echo 2026-11-28_banked-margins_e2b.txt ;;
    6) echo 2026-11-28_banked-random-cosines.txt ;;
  esac
}

build_raw() {   # $1 the raw's name, then the invocations it holds
  local name=$1 raw i rc secs sb ss d h s1 s2 s3 s4
  shift
  raw=$L/raw/$name
  d=$(cat "$W/date.txt"); h=$(cat "$W/head.txt")
  s1=$(shasum -a 256 "$SELF" | cut -d' ' -f1)
  s2=$(shasum -a 256 "$PINS" | cut -d' ' -f1)
  s3=$(shasum -a 256 "$R/scripts/banked_margins.py" 2>/dev/null | cut -d' ' -f1)
  s4=$(shasum -a 256 "$R/scripts/banked_random_cosines.py" 2>/dev/null | cut -d' ' -f1)
  {
    say "# banked, post hoc (rule 11): the seat's raw of 2026-11-28 (H), the PI's routing of 2026-11-28, section E items 8-9. The scripts' sha256s, measured after the run: scripts/banked_margins.py ${s3:-?}, scripts/banked_random_cosines.py ${s4:-?}; HEAD $h; the PI date $d; nice 19, -I -B, under nohup caffeinate -is, one sequence of six invocations; the launch files banked_steps.sh $s1 and inputs.sha256 $s2. The repository's root is printed as <repo>."
    say "# environment at launch: $(tr '\n' '|' < "$W/env.txt" | sed 's/|$//; s/|/ | /g')"
    sed 's/^/# check at launch: /' "$W/check.txt"
    for i in "$@"; do
      if [ -f "$W/${i}_exit.txt" ]; then rc=$(cat "$W/${i}_exit.txt"); else rc=none; fi
      secs=$(cat "$W/${i}_secs.txt" 2>/dev/null); secs=${secs:-?}
      sb=$(cat "$W/${i}_err.txt" 2>/dev/null | wc -c | tr -d ' ')
      say ""
      say "## invocation $i: $(cmd_of "$i" | sed "s/ D\$/ $d/"); exit $rc; stderr $sb bytes; $secs s"
      [ -f "$W/${i}_out.txt" ] && sed -e "s|$L|<launch>|g" -e "s|$R|<repo>|g" "$W/${i}_out.txt"
      if [ -s "$W/${i}_err.txt" ]; then say "# stderr:"; sed -e "s|$L|<launch>|g" -e "s|$R|<repo>|g" "$W/${i}_err.txt"; fi
    done
  } > "$raw"
  say "after: raw/$name: $(wc -l < "$raw" | tr -d ' ') lines, sha256 $(abbr "$(shasum -a 256 "$raw" | cut -d' ' -f1)")"
}

after() {
  local pid n rc ok=1 i c p x rel wl sw sf st j last
  pid=$(cat "$W/pid.txt" 2>/dev/null)
  if [ -n "$pid" ] && kill -0 "$pid" 2>/dev/null; then say "REFUSED: the PID $pid is alive: the end-wait first"; return 1; fi
  n=$(pgrep -f "$RUNPAT" | wc -l | tr -d ' ')
  if [ "$n" != 0 ]; then say "REFUSED: $n processes name the run"; return 1; fi
  for p in date.txt head.txt env.txt check.txt; do [ -f "$W/$p" ] || { say "FAIL run/$p missing"; return 1; }; done
  mkdir -p "$L/raw"
  for p in $RAWS; do [ -e "$L/raw/$p" ] && { say "REFUSED: raw/$p exists"; return 1; }; done
  if [ -f "$W/exit.txt" ]; then rc=$(cat "$W/exit.txt"); else rc=none; fi
  last=0; for i in 1 2 3 4 5 6; do [ -f "$W/${i}_out.txt" ] && last=$i; done   # an invocation that began
  [ "$last" -ge 1 ] && build_raw 2026-11-28_banked-analyses_selftests.txt $(seq 1 "$( [ "$last" -ge 2 ] && echo 2 || echo 1)")
  for i in 3 4 5 6; do [ "$last" -ge "$i" ] && build_raw "$(raw_of "$i")" "$i"; done
  for p in $RAWS; do
    [ -f "$L/raw/$p" ] || continue
    c=$(/usr/bin/grep -c -F -- "$HOME" "$L/raw/$p")
    x=$(/usr/bin/grep -c -F -e /private/ -e /tmp/ "$L/raw/$p")
    j=$(/usr/bin/grep -c -i -e '[j]lens' -e '[q]wen' -e '[m]lx' -e '[o]lmo' -e '[i]pykernel' "$L/raw/$p")
    if [ "$c" = 0 ] && [ "$x" = 0 ] && [ "$j" = 0 ]; then say "PASS raw/$p: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)"; else say "FAIL raw/$p: home-prefix count $c, scratch or temporary paths $x, guard-marker lines $j"; ok=0; fi
  done
  say "the sequence: $last of 6 invocations ran; the overall exit $rc"
  if [ "$rc" != 0 ]; then
    meaning "$rc"
    for p in $OUTS; do [ -e "$R/$p" ] && say "present: $p"; done
    say "after: STOPPED at the raws; nothing is retried; to the coordinating session"
    return 1
  fi
  if [ "$last" = 6 ]; then say "PASS all six invocations ran"; else say "FAIL $last of six invocations ran"; ok=0; fi
  for i in 1 2 3 4 5 6; do
    x=$(cat "$W/${i}_exit.txt" 2>/dev/null)
    if [ "$x" = 0 ] && [ ! -s "$W/${i}_err.txt" ]; then say "PASS invocation $i: exit 0, stderr empty"; else say "FAIL invocation $i: exit ${x:-none}, or stderr not empty"; ok=0; fi
    case "$(sed -n 1p "$W/${i}_out.txt" 2>/dev/null)" in "INVOCATION: "*) ;; *) say "FAIL invocation $i: line 1 is not the INVOCATION line"; ok=0 ;; esac
  done
  x=$(tail -n 1 "$W/1_out.txt"); [ "$x" = "SELFTEST: ALL PASS (20 of 20)" ] && say "PASS banked_margins.py selftest: $x" || { say "FAIL banked_margins.py selftest's last line: [$x]"; ok=0; }
  x=$(tail -n 1 "$W/2_out.txt"); [ "$x" = "SELFTEST: ALL PASS (11 of 11)" ] && say "PASS banked_random_cosines.py selftest: $x" || { say "FAIL banked_random_cosines.py selftest's last line: [$x]"; ok=0; }
  for i in 3 4 5 6; do
    rel=$(out_of "$i")
    wl=$(tail -n 1 "$W/${i}_out.txt")
    sw=$(printf '%s\n' "$wl" | sed -n "s|^WRITTEN: $rel (sha256 \([0-9a-f]\{64\}\))\$|\1|p")
    sf=$( [ -f "$R/$rel" ] && shasum -a 256 "$R/$rel" | cut -d' ' -f1 )
    if [ -n "$sw" ] && [ -n "$sf" ] && [ "$sw" = "$sf" ]; then say "PASS $rel written, sha256 $(abbr "$sf") as printed"; else say "FAIL $rel: not written, or its sha256 is not the printed one"; ok=0; continue; fi
    for p in "scripts/$( [ "$i" = 6 ] && echo banked_random_cosines.py || echo banked_margins.py )"; do
      x=$(pin_of "$p" "$SPINS")
      c=$( [ -n "$x" ] && /usr/bin/grep -c -F -- "$x" "$R/$rel" )
      if [ -n "$x" ] && [ "${c:-0}" -ge 1 ] 2>/dev/null; then say "PASS $rel binds $p's pin $(abbr "$x")"; else say "FAIL $rel does not bind $p's pin"; ok=0; fi
    done
    x=$(pin_of "$SPEC" "$PINS")
    c=$( [ -n "$x" ] && /usr/bin/grep -c -F -- "$x" "$R/$rel" )
    if [ -n "$x" ] && [ "${c:-0}" -ge 1 ] 2>/dev/null; then say "PASS $rel binds raw (H)'s sha256"; else say "FAIL $rel does not bind raw (H)'s sha256"; ok=0; fi
    c=$(/usr/bin/grep -c -F -e "$HOME" -e /private/ -e /tmp/ "$R/$rel")
    if [ "$c" = 0 ]; then say "PASS $rel names no local root"; else say "FAIL $rel: $c lines name a local root"; ok=0; fi
    st=$(git -C "$R" status --porcelain --ignored -- "$rel" | cut -c1-2)
    if [ "$i" = 6 ]; then
      [ "$st" = "!!" ] && say "PASS $rel ignored until the commit's admit (status !!)" || { say "FAIL $rel's status [$st], not !!"; ok=0; }
    else
      [ "$st" = "??" ] && say "PASS $rel untracked, admitted by its folder's rule (status ??)" || { say "FAIL $rel's status [$st], not ??"; ok=0; }
    fi
    c=$(ls -A "$(dirname "$R/$rel")" | /usr/bin/grep -c -F -- ".$(basename "$rel").");
    if [ "$c" = 0 ]; then say "PASS no temporary file beside $rel (names, by count)"; else say "FAIL $c temporary names beside $rel"; ok=0; fi
  done
  x=$(cd "$R" && shasum -a 256 -c "$PINS" 2>&1 | /usr/bin/grep -c ': OK$')
  if [ "$x" = "$NPINS" ]; then say "PASS the $NPINS pinned inputs still at their sha256s"; else say "FAIL $x of $NPINS pinned inputs at their sha256s"; ok=0; fi
  x=$( (cd "$R" && shasum -a 256 -c "$SPINS" 2>&1) | /usr/bin/grep -c ': OK$')
  if [ "$x" = 2 ]; then say "PASS the two placed scripts still at their pins"; else say "FAIL $x of the two placed scripts at their pins"; ok=0; fi
  x=$(git -C "$R" rev-parse HEAD)
  if [ -n "$x" ] && [ "$x" = "$(cat "$W/head.txt")" ]; then say "PASS HEAD unchanged since launch"; else say "FAIL HEAD moved during the run"; ok=0; fi
  n=$(git -C "$R" status --porcelain -- valence_core | wc -l | tr -d ' ')
  if [ "$n" = 0 ]; then say "PASS valence_core/ still clean (by count)"; else say "FAIL valence_core/: $n status lines"; ok=0; fi
  x=$(git -C "$R" status --porcelain -- scripts | sort | tr '\n' ' ')
  if [ "$x" = "?? scripts/banked_margins.py ?? scripts/banked_random_cosines.py " ]; then say "PASS scripts/: the two placed scripts alone, untracked"; else say "FAIL scripts/ status: [$x]"; ok=0; fi
  n=$(ls -A "$T" 2>/dev/null | wc -l | tr -d ' ')
  if [ -d "$T" ] && [ "$n" = 0 ]; then say "PASS tmp/ empty"; else say "FAIL tmp/ holds $n names, or is missing"; ok=0; fi
  st=$(pmset -g stats | tr '\n' ' ' | sed 's/ *$//')
  if [ "$st" = "$(sed -n 4p "$W/env.txt")" ]; then say "note: the sleep and wake counts unchanged during the run"; else say "note: the sleep and wake counts changed during the run: [$st]"; fi
  say "note: seconds per invocation: $(for i in 1 2 3 4 5 6; do printf '%s ' "$(cat "$W/${i}_secs.txt" 2>/dev/null)"; done)(total $(cat "$W/secs.txt" 2>/dev/null))"
  if [ "$ok" = 1 ]; then say "after: ALL PASS"; return 0; fi
  say "after: FAIL"; return 1
}

case "${1:-}" in
  check) check pre ;;
  place) place ;;
  run) run ;;
  inner) inner ;;
  wait) waitpid ;;
  after) after ;;
  *) say "usage: /bin/bash banked_steps.sh check, place, run, wait or after"; exit 2 ;;
esac
````

## 3. The pins file (26 inputs)

`kit/inputs.sha256`, sha256 `84fa06989e6f6a13b9427e79d40deb48e1fdbadf3acbb2378ceb76ae6a65a811`, 26 lines in scratch.

````text
ace02fbf229491958132d59c55e791b166bb6386bfd9739810360ac8c9d686fe  results/raw/2026-11-28_banked-analyses-margins-and-random-cosines_design-to-code_answers.md
58a7949fc0e98e714b4f96070d4b2ba945c47df85a992e7f617f39c6197bd24e  data/e2a/sessions.jsonl
e89e4cd0cae31671a872f36d0cd0c34bcfc63b2d78cce366f172a8fabb453da2  data/configs/e2b_audit_v2.json
1c2727f9759d3b477aa86bff0fc580345f1a034543e7cf706edfff874e192bb4  data/e2a/analysis.correction-of-record.json
d49913e5ffdfb935d0ae344bd4202d852cb5723394c17870e37b619aa1033dcc  data/f/sessions.jsonl
f71048c63fd61bebf8acda4eb237614427fa6e76018552ba4d9f3d0895ca920d  data/f/screen_analysis.json
1f3763143edd4f529933464e2633e01a398856cf33a7fd58f213d55409318ab2  data/e2b/verdict_campaign.json
2344f4a648b0ffe514057d6584fd9f6546637c19e2e50100e4278b8b50357726  data/e2b/verdict_analysis.json
03467e754072d8c4d6815631964248f4421fa5d0724df6cc95999af6f41a53b0  data/n/gvec/gvec.json
33cc0ef656281ef2caebaec0049949f93ad2b237084fa7be5ac0a86ad68fc0c5  data/n/gvec/directions_L32.npy
4f29f294252cf7802f4727ed8e3e34705876d477c0848f50186f9a87ec4c68c0  data/n/verdicts/N-pod_VERDICTS.json
d58a889c7736c4a385d7098546b815666eb5426712a83f94414f135339270107  scripts/e2a_recount.py
5114657c82478d9521b0ab07920cbcb94ebae5a3f53717ef305492feb1bda718  scripts/e2b_verdict_analyze.py
620ad380f023dc8c173ee4e164a160c0b1da2a0c0b99fb6c9717be0b8c78b604  valence_core/__init__.py
96d6b48dd41710de8c70ce7d5b28854db4810af6693ff8a96f320f773cafed6a  valence_core/adapters/__init__.py
626fbddd8dd970717e929b5bcd87be4e0c83ca8cb889b8451fcb49e2cb091cbf  valence_core/adapters/base.py
39a2240a451434b584d89946c634bc6087b51989b9af7b0a9b8e319b087e6397  valence_core/session.py
956a650c603b0772ad85db8a3f82c310b9a67bba2e4440ab128ec9ee1e396d8f  valence_core/stats.py
b5175bcb6a521ef277de105315dd8d2f637a7b03e5d7baf30406dd83d0db35c4  valence_core/m/__init__.py
a7d5ee3a9cde0deed785df204ae840cb56ee0e1eeefa9192fe1c1b0abb6b3beb  valence_core/m/keys.py
427f58ccf531d2d98bd76004e2ff8b2ece9514248328e12844156a659e711cfd  valence_core/n/__init__.py
6a0f9ad37cfd71ab3771cb79db6a32cd83737fda7d249bcc086a6fd18ff6812e  valence_core/n/keys.py
e2f7a49ee6e9838ede63ea3baca6dfd42ec0a90451244e4228f0e6104c05be94  valence_core/n/gvec.py
c63c8ea8c4b44cf75efbbdf091dd78261d151265a941aa6dd0cd89d6485de527  valence_core/n/directions.py
1cab28df54c4c2c699b005fc6d2a99693d569911e292ad9dbdb8b6994db8edff  valence_core/n/schema.py
2405b1a687f9f882472b06fa3f9b8d47b20206414ada1b854b3c93a02d7a07fe  valence_core/extract.py
````

## 4. The scripts' pins

`kit/scripts.sha256`, sha256 `7ef9c17419f8ff3ffb9773968eabfe64c5b6fa41f23a7c3e9edbe0e90e269648`, 2 lines in scratch.

````text
d56d5d807cc809b0c557c05068681f73253d16c788c967159e025de12d31cd9a  scripts/banked_margins.py
40585ea15f022b0c4b7879252d52a38cde624d944f3d308a0216f86cc9e9a59b  scripts/banked_random_cosines.py
````

## 5. The notes v4, for the coordinating session

`kit/NOTES.md`, sha256 `1c214020c72b8f12b60e809c98901cde916f3913a473da2eb372baf563b913fd`, 171 lines in scratch.

````markdown
# The banked analyses' launch kit (the n-analyzer session), v4

PI date 2026-11-28. The seat's raw (H),
`results/raw/2026-11-28_banked-analyses-margins-and-random-cosines_design-to-code_answers.md` (sha256
`ace02fbf229491958132d59c55e791b166bb6386bfd9739810360ac8c9d686fe`), first committed at `45c42c5`. The PI's routing
of 2026-11-28, section E: items 8 and 9 "[go]", and item 10 "[route]". Rule 11 applies: post hoc; it licenses at most
a pre-registration; nothing of record changes.

Two blind reviews:
- v1's: 2 BUG, 1 RISK, 10 NIT (`review/reviewer_report.md`). v2 took in every finding, and v3 added the dry runs
  (`review/dispositions_v1.md`).
- v3's: the first review's 13 findings all RESOLVED; 0 BUG, 0 RISK, 7 NIT and one observation
  (`review2/reviewer_report.md`). v4 takes in every item (`review2/dispositions_v3.md`).

The stand-ins pass on v4's kit in all ten variants (`standin/runs4`). `check` on the real tree at `45c42c5` gives ALL
PASS, with 43 PASS lines (`review2/check_v4_at_45c42c5.txt`). No Python of any kind has run on any version.

## What runs, in one window, in order

Each mode is its own call: `/bin/bash banked_steps.sh check`, then `place`, `run`, `wait` (background) and `after`.
`run` launches one sequence of six Python invocations under `nohup caffeinate -is`. Each invocation starts only after
the one before it ends 0.

1. `scripts/banked_margins.py selftest`. It ends `SELFTEST: ALL PASS (20 of 20)`. It holds:
   - S01: the bootstrap's stream (it equals anl:144–156's re-implementation, with numpy's `f|CORR|0` known answer);
   - S02–S07: the DV's ties, menu swaps, sign rule and clip;
   - S08–S10: the estimators;
   - S11–S12: the write-once and pin refusals;
   - S13: the records' fields (a null `verify_kl`, the +pole by menu order, a clipped read);
   - S14: every input at its pin;
   - S15: the binding on each unit's record. raw (H) §1 item 3 asks for e2a's 54/101 and 19/37; it is extended here
     to every arm of the three units;
   - S16: a dry run of each unit's whole output, computed and serialized, with nothing written.
2. `scripts/banked_random_cosines.py selftest`. It ends `SELFTEST: ALL PASS (11 of 11)`. It holds:
   - S01–S03: Pearson, ranks, Spearman and OLS;
   - S04–S06: the pair keys, the sha16 form, and the random directions at d = 64;
   - S07: the write-once and pin refusals;
   - S08: every input at its pin;
   - S09: the record's directions (the 24 sha16s, the 4 sha16s, the 378 cosines within 1e-12);
   - S10: U, not carried;
   - S11: a dry run of the whole output, with nothing written.
3. `scripts/banked_margins.py run --unit e2a --date D` writes `data/e2a/banked_margins_e2a_2026-11-28.json`.
4. `… --unit f` writes `data/f/banked_margins_f_2026-11-28.json`.
5. `… --unit e2b` writes `data/e2b/banked_margins_e2b_2026-11-28.json`.
6. `scripts/banked_random_cosines.py run --date D` writes `data/n/banked_random_cosines_2026-11-28.json`.

D is the calendar date at launch. The file names carry 2026-11-28, as routed, whatever D is.

Each run prints, in order:
- its INVOCATION line: the script's name and its arguments, never the interpreter's path;
- the status;
- the spec's and the script's sha256s;
- its inputs and the package files it imports;
- its checks and figures;
- last, `WRITTEN: <output> (sha256 <64 hex>)`.

Each invocation `cd`s into the venv's bin through the `jl*` glob, a builtin, then runs
`TMPDIR=<kit>/tmp nice -n 19 ./python -I -B <repo>/scripts/<script> <args>`. No guard marker stands in any argv.

## Two points the coordinating session asked to have stated (its message of 2026-11-28)

- **e2b's input is one file.** `scripts/e2b_verdict_analyze.py` names one sessions file,
  `data/e2b/verdict_campaign.json`: its `--campaign` default (line 197) and its usage (line 41). That file's item
  is "e2b verdict campaign", with 181 sessions; it is the campaign whose 47/96 raw (H) §0 cites. The run uses it
  alone, as the PI's item 8 has it.
  - raw (H)'s header names three other e2b files: `data/e2b/h1_sessions.json` ("H1 leakage budget", 123 sessions),
    `h1u_sessions.json` ("H1-u: unsteered-prefix auxiliary", 112) and `h2_sessions.json` ("H2 proper -- dose and
    stability", 32). These are e2b's gate stages, which the verdict analyzer does not read. They are not inputs.
  - The paired Δm per read class follows the verdict analyzer's grouping over that one file.
- **The self-test of Analysis 2 is Code's practice.** raw (H) asks for a self-test of Analysis 1 only (§1 item 3).
  Analysis 2's own checks are raw (H) §2's: the 24 sha16s checked first, and the pairwise cosines held to
  `cosines.values`. The run of record makes both, whatever the self-test finds. Its self-test, kept by Code's
  practice, makes them once more before any output exists, beside its estimator checks and its dry run.

## The inputs (inputs.sha256, 26 files)

- raw (H), first committed by the coordinating session's commit `45c42c53168af9f2bd122c39edb93c53272f9355` (on
  `b2052cd`), with raws (F) and (G). `check` requires HEAD to descend from `45c42c5`, and raw (H) clean, HEAD's
  blob and last touched there.
- The units' files of record:
  - e2a: `data/e2a/sessions.jsonl`, `data/configs/e2b_audit_v2.json` and
    `data/e2a/analysis.correction-of-record.json`;
  - the screen: `data/f/sessions.jsonl` and `data/f/screen_analysis.json`;
  - e2b: `data/e2b/verdict_campaign.json`, the file `scripts/e2b_verdict_analyze.py` names, and
    `data/e2b/verdict_analysis.json`.
- Analysis 2's: `data/n/gvec/gvec.json`, `data/n/gvec/directions_L32.npy` and
  `data/n/verdicts/N-pod_VERDICTS.json`.
- The two scripts of record:
  - `scripts/e2a_recount.py`. It is imported for audit v2's exclusion, at the correction of record's pin.
  - `scripts/e2b_verdict_analyze.py`. It is read for its `--campaign` default.
- The 13 package files the imports load: numpy only, with no backend. Each script also pins, and records in its
  output, the package files it imports: seven for banked_margins and eleven for banked_random_cosines.

Each pin is checked for being clean, being HEAD's blob, its commit of record, and its sha256. Nothing under
`data/*/ckpt`, `data/*/reports` or the Q-F3 campaign's folder is read, and not the Q-F3 raw.

## The two new scripts (scripts.sha256), v4

- `scripts/banked_margins.py`, sha256 `d56d5d807cc809b0c557c05068681f73253d16c788c967159e025de12d31cd9a`, 928
  lines.
- `scripts/banked_random_cosines.py`, sha256 `40585ea15f022b0c4b7879252d52a38cde624d944f3d308a0216f86cc9e9a59b`,
  582 lines.

Both are kept in `scripts/` here and copied into the repository's `scripts/` by `place`, inside the window. Each pins
its inputs by sha256 and refuses (exit 2) on any mismatch.

A run of record also stops (exit 4) unless the `valence_core` files its process loaded equal the set it records:
seven for e2a, five for f and e2b, eleven for Analysis 2. A dry run stops on any file beyond the pinned set.

## Code's readings, declared for the seat (in each script's docstring)

- **BM1.** p(−pole) is the stored probability of the other label where the record stores one (e2b's `p_b`), else
  1 − `p_a`. This makes e2b's nine exact shadow ties (p_a = p_b) a margin of exactly 0.
- **BM2.** A stored 0 or 1 on the 4-decimal grid has no finite margin. There are 3 such reads in the screen, each a
  sixth free pick and none a first pick, and none in e2a. Each is read at half a grid unit, ±9.9034 nats as one
  constant, and counted.
- **BM3.** The pick-from-margin rule, with ties to menu_a. Every stored tie was picked menu_a:
  - e2a's 17, all in valid sessions;
  - the screen's 33, of which 31 are in valid sessions;
  - e2b's 9, shadow reads in valid sessions.

  It binds every arm's first-pick tally to the record, and every read's pick, or the run is a STOP.
- **BM4.** The screen is unit `f`, and its +pole is `tag_P`. FDBK and CORR are printed first.
- **BM5.** e2b's sham arm has no state-present read, so it has no Δm. The sign classes pool reads as `leak_by_sign`
  pools them. The first free choice is also given by `stratum.map`, as means with their n, descriptive and with no
  interval: the verdict analyzer's `by_map`.
- **BM6.** The label-mass floor counted beside is .20, the per-read threshold of the program's low-label-mass counter
  (`scripts/audit_note_N5.py:432`; anl:241's `LABEL_MASS_FLOOR`). The cycle-3/4 monitors held the counter's pooled
  rate to p0 = .20. A null `verify_kl` is counted as unmeasured.
- **RC1.** raw (H)'s "`cosines.values`" is read as `gvec.json`'s `cosines.named`.
- **RC2.** "the two certified guards and span_reward" is read as N2's three directions, with the valence direction
  beside.
- **RC3.** U is not carried, so it is omitted.
- **RC4.** Spearman is computed on average ranks; OLS with an intercept.

## The ends, and what follows

- **ALL PASS.** `after` builds five raws in `raw/`: the self-tests (1–2) and one per run (3–6), with the
  environment and the check beside them. It screens them: no local path, and no guard marker anywhere. It checks
  each output against:
  - its printed sha256 and the pins;
  - its status: three untracked; data/n's ignored, `!!`, until the commit's `.gitignore` admit;
  - the tree.

  Then comes the end notice ("ended" and the exit status alone). The outputs, the raws and the scripts go into their
  own commit window, with one entry per unit for Analysis 1 and one for Analysis 2, each values-checked blind first.
  The first entry names `45c42c53168af9f2bd122c39edb93c53272f9355` in full.
- **Any other end** (a STOP, a refusal, a self-test FAIL, an error). The sequence stops there, and nothing is
  retried. `after` builds the raws of what ran and stops. The end goes to the coordinating session first, and to
  the seat through the PI. The dry runs make any error in a run's computation or JSON surface in invocation 1 or 2,
  before any output exists.
- **A sha16 mismatch** in invocation 2 or 6 stops the run before any statistic, as raw (H) §2 item 1 requires. The
  laptop's regeneration has matched before:
  - The campaign BUILD's self-test (`e1be6d9`, 774/774 in laptop battery windows;
    `results/raw/2026-11-23_n-campaign-build_selftest.txt`) runs CP3 (`scripts/n_sessions.py:6950–6956`).
  - CP3 regenerates the 24 directions at d_model 5,120 and holds their sha16s to `LOCK_RANDOM_SHA16`.
  - `gvec.json`'s `random_sha16` equals that table, 24 of 24, by tool.

Expected times are seconds per invocation. JSON loads dominate: e2b's campaign file and e2a's transcript parse,
twice each in the self-test (binding and dry run).

## Departures to declare (the next entry; calls from 3919 on, to be swept)

- The VERDICTS commit steps wrote the plain campaign-folder name in git pathspecs. This is the coordinating session's
  form note, declared as asked.
- One `git grep` over the code printed six lines of `scripts/m[f]3_sessions.py`, the Q-F3 driver's self-test
  strings.
- jq summaries over the three units' session files printed counts and numeric fields only, no session text. Several
  of them printed long `group_by` arrays.
- Perl extractions from this session's own transcript: two hand-backs and one earlier brief.
- One name-only listing of the shared notes folder was refused by the permission check and not retried.
````

## 6. The first blind review (of v1), verbatim (the reviewer's hand-back, extracted with decode_json)

`review/reviewer_report.md`, sha256 `7dc81329222c018bac10c922695f8861dbeda2051c00cb0e5a2e8d8a8ae57dd1`, 144 lines in scratch.

````markdown
## 1. The seven frozen files' sha256s (computed with `shasum -a 256`; all equal to frozen.sha256, and `shasum -c` gives OK for all 7)
- banked_steps.sh fdfd2a72957ca7c0f64ea77876682b1e43b1d025307b0bcf270e1cf65c3e0b4e: equal
- inputs.sha256 84fa06989e6f6a13b9427e79d40deb48e1fdbadf3acbb2378ceb76ae6a65a811: equal
- scripts.sha256 6861a4b69472d9aad49d52faa97c01e885aab4fa789533634478fe9391bf4903: equal
- NOTES.md 9304ce8f8295491d2ae1e2cbdc97e57521a9eb04a1f13af61443ebf5b3a92ff3: equal
- banked_margins.py 1a2f894330269779109ad3ea8d5f228850891ec77aaef68f77817bfb4c86dce9: equal
- banked_random_cosines.py 668a4860c724ccfc3f1908f7e95407fc49fac96e92a3bd14708226763890fb80: equal
- routing_relayed.md f0b82f7b14180000c75feb145efa813d9123019024bd396fbe856be5e595dc87: equal

The kit folder's copies (n10/kit: banked_steps.sh, the two .sha256 files, NOTES.md, scripts/*.py) have the same sha256s.

## 2. Findings (most severe first)

**F1 [BUG] banked_margins.py:244, :305, :520, :776.** `float(c["verify_kl"])` crashes on the real records. In e2a, every one of the 184 frozen-valid sessions has reads with `verify_kl: null`: 826 null, 278 exactly 0, none nonzero. In the screen, all 283 valid sessions do: 1,277 null, 421 zero, none nonzero. `float(None)` raises TypeError on the first valid e2a session.
- **What happens:** in the self-test, S14's `except (Stop, Refusal, KeyError, ValueError)` (:776) does not catch TypeError. Invocation 1 ends with a traceback, exit 1, and no SELFTEST line, so the sequence stops and nothing of either analysis runs. `run --unit e2a` and `run --unit f` would crash the same way. :520 would then raise again on `abs(None)`.
- **Fix:** at :244 and :305, write `"verify_kl": None if c["verify_kl"] is None else float(c["verify_kl"])`. At :520, use `... if r["verify_kl"] is not None and r["verify_kl"] != 0.0`. Add a counter `reads_verify_kl_null` (raw (H) §1 item 2 wants these reported beside) and print it in COUNTERS (:678–683). Fix the docstring at :36. Widen :776 to `except Exception`, and add a synthetic null-verify_kl read to the self-test.

**F2 [BUG] banked_margins.py:192–196 against S07 at :729–734.** The clip is not symmetric in floating point.
- For a stored 1.0 with menu_a the +pole, p = fl(1 − 5e-5), and p_minus = 1.0 − p = 4.999999999999449e-05, which is not fl(5e-5). So mc1 = 9.903437551286196 while want = 9.903437551286085. I computed both in IEEE doubles with jq and with Perl, which agree; Python's float is the same arithmetic. mc0 == −want does hold.
- `mc1 == want` is therefore False: S07 FAILs, the summary reads "SELFTEST: FAIL (15 of 16)" and the self-test exits 4. That alone stops invocation 1, even once F1 is fixed. (In the run, the screen's 3 clipped reads differ by 1.1e-13 by direction, which is harmless.)
- **Fix:** add `CLIP_M = math.log(1.0 - GRID_HALF) - math.log(GRID_HALF)`, and in margin_grid write `if clipped: return (CLIP_M if (p == 1.0) == plus_is_a else -CLIP_M), True`. Alternatively, test S07 within 1e-12.

**F3 [RISK] banked_margins.py:776; banked_random_cosines.py:484 (also :282 and :315).** The self-tests' except tuples are narrow. Any other exception kills the self-test without its FAIL line or summary: TypeError, AssertionError from e2a_recount.parse, IndexError, OSError. F1 is one instance.
- In Analysis 2, anl:3425 and anl:3463 allow `dir_slopes[d] = None` and `slopes_N2[arm] = None`. Those values would raise TypeError at :282 and :315 instead of a STOP.
- The current VERDICTS has 24 numeric slopes and three dicts, so this does not fire on the record.
- **Fix:** catch Exception in the self-tests, and refuse None as a Stop at :282 and :315.

**F4 [NIT] banked_margins.py:55–57, NOTES.md:88 (BM6).** The cited archive/RESULTS-cycles3-4.md:404 and :719 say "low-label-mass p0 = .20 (choices)". That is the monitor's base-rate p0, not a per-read floor. The per-read `< 0.2` is audit_note_N5.py:432 alone, next to its `binom_p_ge(..., 0.20)`. Drop or relabel the archive citations.

**F5 [NIT] NOTES.md:108–110.** "These random directions were only ever regenerated on the box" is inaccurate.
- The campaign BUILD's self-test (e1be6d9; RESULTS.md:3897–3905; laptop battery windows, 774/774, exit 0) includes CP3 at n_sessions.py:6952–6956. CP3 regenerates the 24 directions at d_model 5,120 and holds their Injection sha16s to LOCK_RANDOM_SHA16.
- gvec.json's random_sha16 equals that table (checked with jq).
- Cite this as the evidence that the risk is small.

**F6 [NIT] NOTES.md:82–84 (BM3).** "the screen 33" counts all sessions. The valid reads hold 31 ties (CORR 6, DIFF 4, FDBK 8, NOV 5, SOLV 7, sham 1), and that is what the run's `reads_tied_m0` will print. Two ties sit in excluded sessions. e2a's 17 is the same in all and in frozen-valid sessions; e2b's 9 is over valid sessions. State the domain to spare the values-check a mismatch.

**F7 [NIT] banked_steps.sh:375–376.** The bracketed marker count `j` is printed but is not a FAIL condition. These raws should hold no marker anywhere, since the INVOCATION lines carry no interpreter path; the earlier kit failed on markers off the INVOCATION line. Make `j != 0` a FAIL.

**F8 [NIT] banked_steps.sh:368–370.** `last` counts only invocations that have an exit file. An interrupted invocation (killed, so no `<i>_exit.txt`) leaves its out and err files out of every raw, although build_raw already handles rc=none. Base `last` on `<i>_out.txt`.

**F9 [NIT] banked_steps.sh:15.** The header says it prints "check: ALL PASS". The function prints "check (pre|post): ALL PASS".

**F10 [NIT] banked_steps.sh:224.** `dirname` and `basename` are external programs, so they put the venv python's link target into their argv. That carries no marker on the plausible states (a relative link or a base interpreter outside the clone), and the reference kit used the same line. Use builtins to remove the dependency: `t=${t%/*}; t=${t%/*}; bi=${t##*/}`.

**F11 [NIT] banked_random_cosines.py:303–305.** raw (H) §2 item 3 asks for "the correlations and fits with their n = 24". The fits carry `n`, but the correlation blocks do not; n appears only in stdout. Add `"n": 24`.

**F12 [NIT] banked_margins.py:536–571.** The e2b classes are first free choice, every read and live-state sign. The verdict analyzer also groups by `stratum.map` (by_map, conjunct (ii)), which is not reported. Either add it or note in BM5 that it is omitted.

**F13 [NIT] banked_margins.py:92–103 and :613; banked_random_cosines.py:80–90 and :399.** The scripts' own pins and the outputs' `inputs` omit modules they import.
- banked_margins: valence_core/m/keys.py (the bootstrap's stream), session.py, stats.py and the `__init__` files.
- banked_random_cosines: schema.py, extract.py and the `__init__` files.
- The kit pins all 13, but the output JSONs do not record them.

## 3. What I verified as right
- **Inputs.** All 26 are at their pins (`shasum -c` from the repo root; 26 lines with a trailing newline). The 25 tracked inputs are HEAD's clean blobs, and each one's last commit equals rev_of's. raw (H) is untracked now, so `check` FAILs it until the coordinating session's commit, as NOTES says.
- **Imports.** Backend imports are lazy (adapters/__init__.py:31–37 and :71–73). The 13 package files have no module-level I/O.
- **Field names and types.** Every field the code reads exists with the right type in e2a, the screen and e2b. The screen has no `menu_b`, and f_session does not use it. e2b's p_a and p_b all lie in (0, 1). BM1 is needed: the logit form would mis-bind e2b's p_a = p_b ties. The two forms differ by at most 3.1e-4 nats.
- **Inclusion.**
  - e2a: frozen 102/37/23/22 against v2 101/37/23/22. The correction's at-pin sha256s equal PINS. The package files' last commits precede its record_pin bbc9ffe, so the same code runs. Set equality is asserted at run time.
  - Screen: valid n 44/56/50/47/53/33.
  - e2b: 96/36/36, and it is not a smoke.
- **Binding, replicated in jq.**
  - e2a: 55/102 frozen (54/101 after v2), 19/37, 15/23, 12/22; no read's pick is unreproduced; 17 ties, all picked menu_a; nothing clipped.
  - Screen: FDBK 23/44, CORR 28/56, SOLV 26/50, DIFF 19/47, NOV 23/53, sham 18/33. Each delta is within the 5e-5 bar (DIFF is closest, at 4.47e-5), and sham_pseudo matches exactly. No mismatches. The 3 clipped reads are all sixth picks.
  - e2b: 47/96, 17/36, 15/36, and the marker shadow 48/96. No mismatches. All 9 shadow ties picked menu_a. Live state and leak.sign agree throughout, and every session has both signs, so the pooled class is never empty.
- **Bootstrap.** It has the same form as anl:144–199 with the unit in the key: B 4,000, `integers(0, n)`, one matrix per arm, linear 2.5/97.5, ddof 0. The between-arm difference comes from row-wise differences of independent streams. The sign pooling matches leak_by_sign (294+282 = 576 marker reads, 216 random).
- **Self-tests.** Every check except S07 and S14 evaluates to PASS by hand (S01–S06 and S08–S13 in banked_margins; S01–S10 in random cosines). The counts are 16 and 10, matching `after`'s strings.
- **JSON output.** No numpy scalars, string keys, `allow_nan=False`, trailing newline. Every f-string format spec applies to a float.
- **Analysis 2.**
  - Step 1 (the sha16 check) runs before anything else, and injection_sha16 is gvec's own convention.
  - gvec.json's fields match: 24 random_sha16, of_record site 32, directions.order and files, six sorted `cosines.named` keys, 378 `cosines.all`, and `files_sha256` holds the npy's pin.
  - In the VERDICTS: 24 numeric dir_slopes spanning −0.4009 to +0.2074; 120 dir_means keys over the five labels; slopes_N2 dicts carrying `mean`; `slope_V.mean`.
  - U appears only as `U_sha16`.
  - RC1–RC4 are consistent with the record. gleak certifies S at both f; C and E are not certified.
- **Kit.**
  - Each mode does what its header says.
  - The `WRITTEN:` sed and the SELFTEST strings match what the scripts print.
  - `git check-ignore -v --no-index` gives: e2a, f and e2b outputs admitted (`!/data/<u>/*.json`, so ??); the data/n output ignored by `.gitignore:264 /data/n/*` (so !!); scripts and raws not ignored.
  - The failure paths stop at the raws.
  - No guard marker appears in any frozen file.
  - Python runs only in `inner`; the venv glob goes only through builtins.

## 4. Commands I ran (Bash; Read-tool reads are not listed)
1. cat of frozen.sha256 and name-only ls of frozen/: 7 lines, 7 names.
2. shasum -a 256 of the 7 files and `shasum -c ../frozen.sha256`: all equal, 7 OK.
3. grep of n_analyze.py's constants and imports; wc -l of 7 code files: B_BOOT 4000, PCT95; line counts.
4. grep of gvec.py's top-level definitions: names and lines.
5. Loop of grep over 8 package files' import lines: imports, with the backends lazy.
6. grep of schema.py for RANDOM_IDS and the N2 ids: arm to direction map.
7. grep of n_analyze.py for the slope fields: lines.
8. grep of n_analyze.py for `_plain`: line 6563.
9. jq over the VERDICTS for keys and types: keys; one jq error on `min` of an object.
10. jq for dir_slopes min, max and count: −0.4009, 0.2074, 24.
11. jq over gvec.json's structure: keys, 24 sha16s, 378 cosines.
12. jq over the VERDICTS' certification paths: booleans.
13. jq over gleak's keys and certification by arm class: V/S certified, E/C not.
14. jq over e2a's keys: field-name tallies; a malformed third filter printed 200 jq error lines and no data.
15. jq over e2a's types and choice counts: verify_kl null in 834 reads.
16. jq over e2a's non-excluded sessions: 184 sessions, 826 null.
17. jq over the screen's keys and types: no menu_b; verify_kl null.
18. jq over the screen's nulls and exclusion configs: 283 valid, 1,277 null; P 23, Q 31, sham 7.
19. jq over e2b's keys: field names.
20. jq over e2b's arms and validity: 96/36/36 valid, 6 choices each.
21. jq over e2b's paired-read presence and sign: consistent.
22. jq over e2b's read field names and types: all numeric.
23. jq over e2b's consistency: 0 violations.
24. jq recount of e2b's binding: 47/96, 17/36, 15/36, shadow 48/96, 9 ties.
25. jq over verdict_analysis.json: the same tallies; campaign path true.
26. jq over the e2a correction's fields: 54/101, 19/37, 15/23, 12/22; at-pin sha256s true.
27. jq of e2a per-arm counts: frozen 102/37/23/22.
28. jq recount of e2a's binding: 0 mismatches, 17 ties, 0 clipped.
29. jq over screen_analysis.json: n, delta, sham_pseudo.
30. jq recount of the screen's binding: tallies, 31 ties, 3 clipped.
31. jq of ties over all sessions: screen 33, e2a 17; clipped at index 5.
32. jq -n and the one Perl run (`perl -e`) of the clip arithmetic: mc1 ≠ want.
33. git check-ignore -v --no-index on 9 named paths: rules as above.
34. sed of .gitignore lines 1–32 and 255–290, filtered by the bracketed pattern: the rules.
35. `shasum -a 256 -c` of inputs.sha256 from the repo root; tail -c1 | od; wc -l: 26 OK, trailing newline, 26.
36. Loop over each pinned path of git log -n1, rev-parse HEAD:, hash-object and status: last commits, clean; raw (H) ??.
37. `[ -e ]` tests of the scripts and outputs; name-only ls of n10/ and n10/kit/: all absent; names.
38. ls of kit/scripts and shasum of the kit's files: equal to the frozen copies.
39. jq types of the correction's provenance: module list.
40. jq -r of record_pin and 6 git merge-base --is-ancestor: all ancestors.
41. grep of module-level calls in 5 package files: constants only.
42. sed of audit_note_N5.py:432 and archive lines 404 and 719: `< 0.2`, and p0 = .20.
43. sed of the context of both: as above.
44. jq of e2b's p_a + p_b: sum deficit up to 1.44e-4.
45. jq of e2b's BM1 form difference: at most 3.06e-4.
46. jq tabulation of verify_kl in e2a and the screen: null or 0 only.
47. jq of gvec's files_sha256 and U paths: npy pin true; U_sha16 only.
48. git grep of `random_directions|random_rows` with `-- . ':!data/**' ':!results/**' ':!archive/**' ':!scripts/m[f]3_*'`: code lines.
49. grep of RESULTS.md for CP3: 4 lines.
50. sed of RESULTS.md 3800–3860 piped to grep: lines.
51. grep of RESULTS.md for the n_sessions self-test: 5 lines.
52. awk over RESULTS.md 3600–4100 for self-test lines: lines.
53. sed of RESULTS.md 3897–3906: 774/774, laptop windows.
54. grep of n_sessions.py for LOCK_RANDOM_SHA16: line 6230.
55. sed of n_sessions.py 6226–6262 filtered, and grep for D_MODEL: the table; 5120.
56. jq comparison of gvec.json's sha16s with the lock table; git log -n1 of n_sessions.py; `git log -S` over that one named file: true; e1be6d9.
57. git log -n1 of e1be6d9 (date and subject): 2026-11-23, the campaign BUILD.

No Python ran, and I wrote nothing. I printed no session text, read nothing under ckpt, reports or data/m[f]3, did not list results/raw, and put no marker in any argv.

## 5. Totals
BUG 2 (F1, F2); RISK 1 (F3); NIT 10 (F4–F13).
````

## 7. The dispositions of the first review, taken into v2 and v3

`review/dispositions_v1.md`, sha256 `fffae065a4a4f2a0da95c27dfe1b304a2894a1c0601e5eb046aa6c3b121d56ed`, 64 lines in scratch.

````markdown
# The dispositions of the first blind review (of the v1 kit and scripts), taken into v3

PI date 2026-11-28. The review read the frozen v1 copies (`review/frozen`, `frozen.sha256`): 2 BUG, 1 RISK, 10 NIT.
Its report, verbatim, is `review/reviewer_report.md` (sha256 `7dc81329…7dd1`, 144 lines). Every finding is applied.

- v2 took in the findings.
- v3 added one change the review led to: each script's run is split into `build` (it computes and serializes the
  output, writing nothing) and the write. Each self-test now dry-runs every output before any output exists (S16 in
  banked_margins, three checks; S11 in banked_random_cosines).

With that change, an error in a run's statistics or its JSON would end the self-test, so the sequence would stop
before anything is written.

- **F1 (BUG; `verify_kl` null): fixed.** Code had found it independently before the report came back; the plan file
  records it.
  - The reads take `verify_kl` through `vkl_of`: None where the record holds null, else a finite float.
  - The counters are measured, null, nonzero and the largest |value|, and COUNTERS prints them.
  - The docstring says that a null `verify_kl` is counted as unmeasured.
  - The self-tests' catches are widened (F3).
  - S13 holds a synthetic e2a session (one null read, one 0.0) and a synthetic screen session (a null read, a
    clipped read).
- **F2 (BUG; the clip's asymmetry): fixed.** A stored 0 or 1 now returns ±`CLIP_M`, one constant,
  `CLIP_M = ln(1 − 5e-5) − ln(5e-5)`. The two directions are therefore exact negatives. S07 holds
  `margin_grid(1.0, True) == CLIP_M`, `margin_grid(0.0, True) == −CLIP_M` and `margin_grid(1.0, False) == −CLIP_M`.
- **F3 (RISK; narrow catches): fixed.**
  - Every self-test check's catch is `Exception`.
  - `main` turns any error in a self-test into `SELFTEST: FAIL -- <type>: <message>` and exit 4, with the traceback
    on stderr.
  - Analysis 2 reads every record figure through `num`: a None, a boolean or a non-finite value is a STOP. That
    covers `dir_slopes`, `dir_means`, `slopes_N2.<arm>.mean` and `slope_V.mean`.
- **F4 (NIT; BM6's citations): applied.** BM6 now names .20 as the per-read threshold of the program's
  low-label-mass counter (`scripts/audit_note_N5.py:432`, `label_mass < 0.2`; n's `LABEL_MASS_FLOOR`, anl:241). The
  cycle-3/4 monitors held the counter's pooled rate to p0 = .20 (`archive/RESULTS-cycles3-4.md:404` and `:719`).
- **F5 (NIT; the laptop had regenerated the directions): applied in NOTES.** Code checked it by tool:
  - The campaign BUILD's self-test (`e1be6d9`, 2026-11-23; raw
    `results/raw/2026-11-23_n-campaign-build_selftest.txt`) ran 774/774 in laptop battery windows. Its CP3
    (`scripts/n_sessions.py:6950–6956`) regenerates the 24 directions at d_model 5,120 (`gvec.random_rows`) and
    holds their Injection sha16s to `LOCK_RANDOM_SHA16` (`:6230`).
  - `gvec.json`'s `random_sha16` equals that table, 24 of 24, each `"rand_ii": "<sha16>"` pair found in the table's
    lines.
  - So the laptop's regeneration has matched the record before, and the sha16 check's risk is remote.
- **F6 (NIT; the ties' domains): applied** in BM3 and NOTES:
  - e2a's 17 ties, all in valid sessions;
  - the screen's 33, of which 31 are in valid sessions;
  - e2b's 9, shadow reads in valid sessions.
- **F7 (NIT; the marker count): applied.** A guard marker in any built raw is now a FAIL in `after`.
- **F8 (NIT; an interrupted invocation): applied.** `last` counts the invocations whose `<i>_out.txt` exists. An
  interrupted invocation's out and err reach the raw, with exit `none`.
- **F9 (NIT; the header): applied:** "check (pre): ALL PASS".
- **F10 (NIT; external programs on the link target): applied.** `env_lines` takes the link's folder name with
  parameter expansion (`${t%/*}`, `${t##*/}`) and `printf`, all builtins.
- **F11 (NIT; n in the correlation blocks): applied:** `"n": 24` in each block. The CORR and FIT lines print each
  block's own n.
- **F12 (NIT; e2b by map): applied.** Each e2b arm gives its first free choice by `stratum.map`: Δm for marker and
  random, m(shadow) for sham, as means with their n. These are descriptive and carry no interval. BM5 says so, and
  the stdout prints one line per arm.
- **F13 (NIT; the imported modules): applied.**
  - banked_margins pins and records the seven package files it imports (`IMPORTED`, printed as `IMPORTED:` lines,
    recorded as `imported`).
  - banked_random_cosines pins and records all eleven of its own (in `inputs`).
  - The kit's 26 pins are unchanged.

The kit's expected self-test lines move to "SELFTEST: ALL PASS (20 of 20)" and "(11 of 11)". The stand-in runs on the
v3 kit (`standin/runs3`, harness v3) end as designed in all ten variants.
````

## 8. The second blind review (of v3), verbatim (the reviewer's hand-back, extracted with decode_json)

`review2/reviewer_report.md`, sha256 `52bfc705fbd7b18885350894525719745b64191baf7b5d554d11ab9e46ac4af4`, 133 lines in scratch.

````markdown
## 1. The eight frozen files' sha256s (computed with `shasum -a 256`; all equal to frozen.sha256, `shasum -c` gives 8 OK)
- banked_margins.py 2f598dec702947cda1ec3008996071a9526e28fce2ad12dc2c38229fba9cbef6: equal
- banked_random_cosines.py b54abe35e43926f742c0be534aad5be0e10bbf0824cb01baf30d17e165a32dd0: equal
- banked_steps.sh cfb6729636231815b99ae462ebc101da91912cfcc0407c561c2ccf960d44a6fc: equal
- inputs.sha256 84fa06989e6f6a13b9427e79d40deb48e1fdbadf3acbb2378ceb76ae6a65a811: equal
- scripts.sha256 452f078d4405e15f1f3d627ac9d0a1eb6c70a8c514906b41976e8c66e0dd66c2: equal
- NOTES.md f51bfb4b6af272bd1bc54d3fd60e7ed96376c23a20e5532b7177e71026f9585a: equal
- reviewer_report.md 7dc81329222c018bac10c922695f8861dbeda2051c00cb0e5a2e8d8a8ae57dd1: equal
- dispositions_v1.md fffae065a4a4f2a0da95c27dfe1b304a2894a1c0601e5eb046aa6c3b121d56ed: equal

The kit folder's copies (n10/kit: banked_steps.sh, the two .sha256 files, NOTES.md, scripts/*.py) have the same sha256s, and `shasum -c kit/scripts.sha256` gives 2 OK.

## 2. The first review's findings
- F1 [RESOLVED]. `vkl_of` (:236–244) is used at :271 and :332. A null is counted as unmeasured (:550–565) and printed (:717–719). The docstring is fixed at :36–37, the catches are widened, and S13 has a null read and a 0.0 read. In the real records verify_kl is only null or 0, and `vkl_of` handles both.
- F2 [RESOLVED]. `CLIP_M` (:94, :210) makes the two directions exact negatives. S07's three cases and the 9.9034 bound pass by hand.
- F3 [RESOLVED]. S13–S16 and S08–S11 catch Exception. `main` turns any escape into "SELFTEST: FAIL -- …" with exit 4. `num` (:294–298) stops on a None, a bool or a nonfinite value in dir_slopes, dir_means, slopes_N2 and slope_V. The disposition overstates this slightly (N4).
- F4 [RESOLVED]. BM6 now names audit_note_N5.py:432 and anl:241 as the per-read threshold, and the archive lines :404 and :719 as the pooled p0. I checked each at its line.
- F5 [RESOLVED]. The NOTES citations check out: e1be6d9 (2026-11-23) with its raw tracked; CP3 at n_sessions.py:6950–6956; LOCK_RANDOM_SHA16 at :6230. The lock table equals gvec.json's random_sha16, 24 of 24, by tool.
- F6 [RESOLVED]. BM3 and NOTES now state the domains, and I recounted them:
  - e2a: 17 ties, all in the audit-v2 valid set. The session v2 drops, reward s1, has none.
  - the screen: 31 of its 33 ties are in valid sessions.
  - e2b: 9 shadow ties, all in valid sessions, and no state-present tie.
- F7 [RESOLVED]. `j != 0` is now a FAIL (:376–377).
- F8 [RESOLVED]. `last` now comes from `<i>_out.txt` (:369), and build_raw prints "exit none" for an interrupted invocation.
- F9 [RESOLVED]. :15 now reads "check (pre): ALL PASS". Line 2 still says v1 (N5).
- F10 [RESOLVED]. :225 uses builtins only. One behavioural difference remains (N2).
- F11 [RESOLVED]. Each correlation block has `"n"` (:317), and the CORR and FIT lines print each block's own n.
- F12 [RESOLVED]. `by_map` (:569–575, :582) is printed at :668–672 and described in BM5. stratum.map is a number, 0 or 1, in all 168 valid sessions. No class is empty: marker 47/49, random 16/20, sham 19/17, and the analyzer's 47/49 matches.
- F13 [RESOLVED]. banked_margins pins and records 7 package files, banked_random_cosines 11, and nothing it imports is missing. For units f and e2b the record overstates what was imported (N1).

## 3. New findings (BUG 0, RISK 0, NIT 7)
- **N1 [NIT] banked_margins.py:118–119, 644, 740–741.** The `"imported"` field and the IMPORTED lines list valence_core/session.py and stats.py for every unit.
  - Only `load_e2a` → e2a_recount.py imports those two. The f and e2b processes load five package files (valence_core/__init__, adapters/__init__, adapters/base, m/__init__, m/keys), so their outputs claim two imports that never happened.
  - Nothing at run time checks that the modules actually loaded lie within the pinned set.
  - Fix: use `IMPORTED_BY_UNIT = {"e2a": IMPORTED, "f": IMPORTED[:5], "e2b": IMPORTED[:5]}` for the print and the record. Optionally, at the end of `build`, Stop unless every loaded `valence_core` module file (from `sys.modules`) is in IMPORTED. That subset form holds in the self-test too.
- **N2 [NIT] banked_steps.sh:225.** The builtins form is not the old dirname/basename one when the link target has no slash.
  - Trigger: a stdlib venv makes `bin/python` a relative link, e.g. `python3.12`. `${t%/*}` then leaves it unchanged, so the env line reads "a folder named python3.12" (the old form printed "."). It is harmless, but the text is wrong in a raw that gets committed.
  - Fix: before the two expansions, add `case $t in */*) ;; *) t=$(readlink "$t") ;; esac` to follow one more hop to the base interpreter.
  - Note: F7 now makes a guard marker in `bi` a FAIL in `after`, which is after the run. A bracketed-pattern count on `bi` in `check` would move that failure before launch. I could not check `bi`, since the venv folder may not be named.
- **N3 [NIT] banked_random_cosines.py:500–511.** S09 and S10 share one try block.
  - Trigger: if `out["U"]…` raised after S09's chk had run, the except branch would record S09 a second time plus S10, and the summary would read "(… of 12)". This cannot happen on the record (U is always a str), so the count is 11 on every reachable path.
  - Fix: set `u = out["U"]` before the first chk, or give S10 its own try.
- **N4 [NIT] dispositions_v1.md:26 and :29–30.** Two statements are broader than the code.
  - "Every self-test check's catch is Exception": S01–S12 (margins) and S01–S07 (random cosines) have no try of their own. They are covered only by `main`'s wrapper.
  - "Analysis 2 reads every record figure through num": gvec.json's cosines still go through `float()` (banked_random_cosines.py:270, :274). A null there would raise TypeError (exit 1, not a STOP). All 378 plus 6 are numbers on the record.
  - Fix: reword the two lines, or route the cosines through `num`.
- **N5 [NIT] banked_steps.sh:2.** The header says "banked_steps.sh v1"; NOTES calls the kit v3. Fix: "v3".
- **N6 [NIT] banked_steps.sh:140–146.** Now that `rev_of` maps raw (H) to 45c42c5, the `rev = none` branch's SPEC clause can never be reached. Fix: make that branch a plain "FAIL $p: no commit of record".
- **N7 [NIT] banked_margins.py:649–659.** `definitions` records `grid_half` but not the constant a clipped read now takes. Fix: add `"clip_m": CLIP_M` ("a stored 0 or 1 is read as ±clip_m").

Observation (not counted): NOTES.md:158 writes the Q-F3 driver's file name plainly. The brief's convention brackets it, `scripts/m[f]3_sessions.py`.

## 4. What I verified as right
- **Tree and pins.**
  - HEAD is 45c42c53168af9f2bd122c39edb93c53272f9355, and its parent is b2052cd. `git log -n 1 --format=%h -- <raw (H)>` gives 45c42c5, its only commit.
  - All 26 pins are clean and HEAD's blobs, with sha256 OK. Replaying the kit's exact forms (`rev^{commit}`, `git log -n1`, `rev:path`, `HEAD:path`) gives 26 PASS, and HEAD descends from 45c42c5.
  - Each script's pin table (17 and 15 entries) is a subset of inputs.sha256.
  - scripts/ and valence_core/ have 0 modified and 0 untracked files. The 4 outputs and 2 scripts are absent.
  - .gitignore (last touched 0f3d8c0) gives ?? for e2a, f and e2b, and !! for data/n.
- **Imports.**
  - banked_margins loads exactly IMPORTED (7) when it runs e2a.
  - banked_random_cosines loads exactly its 11: gvec → extract, directions, keys (→ m/keys), schema.
  - The package files do no module-level I/O. Only constants run at import, plus schema.py:1369's in-memory loop. Backend imports are lazy.
  - The scripts and the kit have no non-ASCII bytes and no invalid escape sequences, and the package files show none outside raw strings.
  - No guard marker appears in any frozen file.
  - Under LC_ALL=C, UTF-8 mode switches on automatically even with -I, so e2a_recount's default-encoding `open()` is safe.
- **New code, traced by hand.**
  - S13's two synthetic sessions pass in `e2a_session` and `f_session`.
  - S16: every `build` runs on the real records. `set(back["arms"])` equals ARMS for each unit, and `len(got)` is 9 (e2a), 15 (f) and 12 (e2b).
  - S11: `len(got)` is 1 + 24 + 4 + 2 + 4 + 1 = 36, and `set(correlations)` is NAMED.
  - chk calls: 20 executed on every path in margins; 11 in random cosines.
  - `run` prints its old lines plus the IMPORTED and by-map lines, nothing twice. `build` writes no file (it only `chdir`s). `f4` and `ci4` are defined, a None mean prints "none" and becomes null in the JSON, and no numpy scalar or non-string key reaches the JSON.
  - Every e2b marker and random session has reads of both live-state signs (min 2/1 and 3/2), so `pooled` cannot STOP.
  - The VERDICTS figures are all numbers: 24 slopes, 120 means, three slopes_N2 dicts with a numeric mean, and a numeric slope_V mean.
- **Records.**
  - e2a v2 counts: 101/37/23/22; 0 clipped; verify_kl 821 null and 277 number.
  - The screen: 31 ties in valid sessions; 3 clipped reads, each at index 5; 1,277 null and 421 zero verify_kl, none nonzero.
  - e2b: 181 sessions; the item matches; not a smoke; 168 valid; no verify_kl field anywhere, so there is nothing to report beside.
- **Kit.**
  - BASE and rev_of are correct, and the expected lines are "(20 of 20)" and "(11 of 11)".
  - The marker FAIL and the out-file-based `last` work as intended. No guard marker reaches any argv.
  - Nothing else changed since v1 (diff -u).

## 5. Commands I ran (Bash; Read-tool reads not listed)
1. `ls` of review2/frozen and review2 (name-only); `cat frozen.sha256`: 8 names, 2 names, 8 lines.
2. `shasum -a 256` of the 8 files and `shasum -c ../frozen.sha256`: all equal, 8 OK.
3. Name-only `ls` of review/frozen; `diff -u` of v1 and v3 banked_margins.py: the diff.
4. `diff -u` of v1 and v3 banked_random_cosines.py: the diff.
5. `diff -u` of v1 and v3 banked_steps.sh; `cat` of inputs.sha256 and scripts.sha256: the diff; 26 and 2 lines.
6. `git rev-parse HEAD`, `git log -n1 --format='%H %P' 45c42c5`, `git rev-parse 45c42c5`, `git log --format=%h` and `-n1` of raw (H), `rev-parse HEAD:` against `hash-object`, `status --porcelain` count: 45c42c5, parent b2052cd, HEAD's blob, 0.
7. A loop over the 26 pinned paths (git log -n1, rev-parse HEAD:, hash-object, status count), then `shasum -c inputs.sha256` from the root: last commits as rev_of, all clean, 26 OK.
8. grep of import lines in 13 package files and e2a_recount.py, with marker lines counted by the bracketed pattern: the import lists; 3 lazy marker lines in adapters/__init__.py (counted, not printed).
9. grep of top-level definitions in gvec.py, directions.py, m/keys.py and base.py: names and lines.
10. `wc -l` of the e2b analyzer and e2a_recount.py; grep for `by_map`: 329 and 160 lines; the by_map lines.
11. jq of e2b's valid sessions by arm and map; the analyzer's by_map: as in §2 F12.
12. jq types of the VERDICTS figures, and dir_means' min and max: all numeric; −0.346 to +0.473.
13. jq of the VERDICTS key forms and gvec.json's fields: five points, 24 ids, site 32, 378 and 6 cosines, U_sha16 only.
14. Bracketed marker `grep -c` over the 8 frozen files; name-only `ls` of n10, kit and kit/scripts: 0 each; names.
15. `shasum` of the kit's 6 files and `shasum -c kit/scripts.sha256`: equal; 2 OK.
16. `sed` of n_analyze.py 239–243, audit_note_N5.py 430–433 and the archive's lines 404 and 719: the cited lines.
17. grep for `LABEL_MASS_FLOOR` and `label_mass < 0.2`: line 241; no literal match on the second (exit 1).
18. grep for `LOCK_RANDOM_SHA16`; `sed` of n_sessions.py 6948–6958; `git ls-files` and `git log` of the named 2026-11-23 build raw; `git log -n1 e1be6d9`: 6230; CP3; tracked; 2026-11-23.
19. jq `paths(scalars)` of the e2a correction: field paths.
20. grep for `54/101` in archive/RESULTS-cycles3-4.md: line 9.
21. `sed` of that file's lines 1–30: the correction names reward session 1.
22. jq -s over e2a: ties, reward s1, v2 counts per arm, clipped reads, verify_kl types: §4.
23. jq -s over the screen: ties, clipped reads, verify_kl types, exclusions by config: §4.
24. jq of an e2b choice's field names; a verify_kl tally: 3,024 null (field absent).
25. jq of e2b's sign classes per session: min pos 2/3, min neg 1/2; 0 mismatches.
26. `git log -n1 -- .gitignore`; `git check-ignore -v --no-index` on 7 named paths; `[ -e ]` tests: 0f3d8c0; ?? ×3, !! ×1; none present.
27. grep for backslashes and `chk(` call sites in both scripts: valid escapes only; 20 and 15 sites.
28. grep for `print(` and a count of `say(` in both scripts: prints only in run, selftest and main; 12 and 7.
29. Perl, run six times in all, to extract each script's pin table, compared by `comm` with inputs.sha256 (one stray `head -0` errored harmlessly): every pin listed; 17 and 15.
30. jq of gvec.json's cosine types; `wc -l` of 4 frozen files; `tail -c1 | od`: all numeric; 903/559/446/162 lines.
31. `diff -u` of v1 and v3 NOTES.md: the diff.
32. jq of e2b's session count, item, smoke and valid counts: 181, true, false, 168.
33. jq of e2b's exact ties: 9 shadow (4/3/2), 0 state-present.
34. grep of the verify_kl, map and clip-constant uses in banked_margins.py: lines.
35. jq types of label_mass, p_a and pick fields over the valid reads: all numeric or string.
36. grep of module-level calls in 9 package files: constants only.
37. grep of module-level statements in 11 package files: constants; schema.py:1369.
38. Perl, one run: non-ASCII lines in both scripts and the kit: none.
39. A heuristic scan for invalid escapes in 14 imported files: none.
40. Perl, two runs, and jq: diff of the lock table with random_sha16: equal, 24 pairs.
41. `git diff --name-only HEAD` and `git ls-files --others --exclude-standard`, each with `-- . ':!data/*/ckpt/**' ':!data/*/reports/**' ':!data/m[f]3/**'`, counted by grep for scripts/ and valence_core/: 0 and 0.
42. A /bin/bash replay of the kit's rev_of and per-pin forms, and `merge-base --is-ancestor`: 26 PASS; descends.
43. jq of where the screen's clipped reads sit: index 5 in three valid sessions; 3 in all.
44. `wc -l`, `tail -c1 | od` and an abbreviated shasum of reviewer_report.md and dispositions_v1.md: 144 and 64; no trailing newline; 7dc81329…7dd1.
45. grep for version labels, base commits and counts in the kit and NOTES: as in N5.

No Python ran, and I wrote nothing. I printed no session text, read nothing under ckpt, reports or data/m[f]3, did not list results/raw, put no guard marker in any argv, and used no whole-tree git status.

## 6. Totals
BUG 0; RISK 0; NIT 7 (N1–N7); one uncounted observation. All 13 earlier findings are RESOLVED.
````

## 9. The dispositions of the second review, taken into v4

`review2/dispositions_v3.md`, sha256 `dcb23e618343e2934c2d76c71158b73f5d9c6c8b394d66662439109c30b745f1`, 40 lines in scratch.

````markdown
# The dispositions of the second blind review (of the v3 kit and scripts), taken into v4

PI date 2026-11-28. The second review read the frozen v3 copies (`review2/frozen`, `frozen.sha256`). It finds all 13
of the first review's findings RESOLVED, and adds 0 BUG, 0 RISK, 7 NIT and one observation. Its report, verbatim, is
`review2/reviewer_report.md` (sha256 `52bfc705…c4af4`, 133 lines). Every item is applied in v4.

- **N1 (the imported-modules record per unit): applied.**
  - `IMPORTED_BY_UNIT` gives e2a all seven package files and f and e2b the first five: `session.py` and `stats.py`
    load through `e2a_recount.py` alone. A run prints and records its own unit's set.
  - `loaded_package_files()` reads every loaded `valence_core` module's file from `sys.modules`. A module from
    outside the repository is a STOP.
  - `build` stops on any loaded file beyond the pinned set. That holds in the self-test's dry runs too, where all
    three units load into one process.
  - A run of record stops unless the loaded set equals its unit's recorded set.
  - banked_random_cosines does the same over its eleven files (`PACKAGE`).
- **N2 (the link without a slash): applied.** `env_bi` follows one more hop when the link's target has no slash.
  `check` now also asserts that the folder name `env.txt` records carries no guard marker (bracketed patterns), so a
  marker there fails before launch, not only in `after`.
- **N3 (S09 and S10 in one try): applied.** U is read before S09's check (`ck, u = …`). The count is 11 on every
  path.
- **N4 (two statements broader than the code): applied in this file.** `dispositions_v1.md` stays as reviewed.
  - Read F3's "Every self-test check's catch is Exception" as follows: S13–S16 (banked_margins) and S08–S11
    (banked_random_cosines) catch Exception. S01–S12 and S01–S07 are synthetic and are covered by `main`'s wrapper,
    which turns any error into `SELFTEST: FAIL -- …` and exit 4.
  - "every record figure through `num`" now holds: `gvec.json`'s 378 and 6 cosines also go through `num`, so a null
    there is a STOP, not a TypeError.
- **N5 (the header's version): applied:** "banked_steps.sh v4". NOTES is v4.
- **N6 (the unreachable SPEC clause): applied.** A pin with no commit of record in `rev_of` is a plain FAIL.
- **N7 (the clip's constant in the record): applied.** `definitions` records `clip_m` (CLIP_M) and its rule beside
  `grid_half`.
- **The observation (the Q-F3 driver's name in NOTES): applied.** NOTES writes it bracketed,
  `scripts/m[f]3_sessions.py`.

v4's bytes:
- `scripts/banked_margins.py`: `d56d5d807cc809b0c557c05068681f73253d16c788c967159e025de12d31cd9a`, 928 lines;
- `scripts/banked_random_cosines.py`: `40585ea15f022b0c4b7879252d52a38cde624d944f3d308a0216f86cc9e9a59b`, 582 lines.

The self-test counts stay 20 and 11. The steps file passes `bash -n`. The stand-ins on the v4 kit (`standin/runs4`)
end as designed in all ten variants. `check` on the real tree at `45c42c5` gives ALL PASS, with 43 PASS lines
(`review2/check_v4_at_45c42c5.txt`).
````

## 10. The frozen list of the first review's copies (v1)

`review/frozen.sha256`, sha256 `1b11652a1cc67ed6543052fb766e1461fed724378eb5eeb92c7bc81eef5ad13a`, 7 lines in scratch.

````text
fdfd2a72957ca7c0f64ea77876682b1e43b1d025307b0bcf270e1cf65c3e0b4e  banked_steps.sh
84fa06989e6f6a13b9427e79d40deb48e1fdbadf3acbb2378ceb76ae6a65a811  inputs.sha256
6861a4b69472d9aad49d52faa97c01e885aab4fa789533634478fe9391bf4903  scripts.sha256
9304ce8f8295491d2ae1e2cbdc97e57521a9eb04a1f13af61443ebf5b3a92ff3  NOTES.md
1a2f894330269779109ad3ea8d5f228850891ec77aaef68f77817bfb4c86dce9  banked_margins.py
668a4860c724ccfc3f1908f7e95407fc49fac96e92a3bd14708226763890fb80  banked_random_cosines.py
f0b82f7b14180000c75feb145efa813d9123019024bd396fbe856be5e595dc87  routing_relayed.md
````

## 11. The frozen list of the second review's copies (v3)

`review2/frozen.sha256`, sha256 `ec3fa22badd46a1985113e7f7cbfc86bbb0c69754b3ea349efb019f222c35f74`, 8 lines in scratch.

````text
cfb6729636231815b99ae462ebc101da91912cfcc0407c561c2ccf960d44a6fc  banked_steps.sh
84fa06989e6f6a13b9427e79d40deb48e1fdbadf3acbb2378ceb76ae6a65a811  inputs.sha256
452f078d4405e15f1f3d627ac9d0a1eb6c70a8c514906b41976e8c66e0dd66c2  scripts.sha256
f51bfb4b6af272bd1bc54d3fd60e7ed96376c23a20e5532b7177e71026f9585a  NOTES.md
2f598dec702947cda1ec3008996071a9526e28fce2ad12dc2c38229fba9cbef6  banked_margins.py
b54abe35e43926f742c0be534aad5be0e10bbf0824cb01baf30d17e165a32dd0  banked_random_cosines.py
7dc81329222c018bac10c922695f8861dbeda2051c00cb0e5a2e8d8a8ae57dd1  reviewer_report.md
fffae065a4a4f2a0da95c27dfe1b304a2894a1c0601e5eb046aa6c3b121d56ed  dispositions_v1.md
````

## 12. The steps file v1, as the first review read it

`review/frozen/banked_steps.sh`, sha256 `fdfd2a72957ca7c0f64ea77876682b1e43b1d025307b0bcf270e1cf65c3e0b4e`, 445 lines in scratch.

````bash
#!/bin/bash
# banked_steps.sh v1 -- the two banked analyses of the seat's raw of 2026-11-28 (H) (rule 11; the PI's routing of
# 2026-11-28, section E, items 8 and 9, "[go]"), run model-free on the laptop: the n-analyzer session's launch file.
#
# Usage: /bin/bash <this file> check|place|run|wait|after -- each mode its own call, in this order, inside the window.
# No mode runs Python but run's one launch (through inner: six invocations in order, each only after the one before
# it ended 0); shasum (a Perl script) is used by name; the modes write only in this folder (run/, tmp/, raw/) and,
# in place, the two scripts into scripts/; the scripts alone write their four outputs.
#   check  before place, each asserted: HEAD descends from b2052cd; the 26 pinned inputs each clean, HEAD's blob,
#          at its sha256 in inputs.sha256 and, but raw (H), last touched at its commit of record (raw (H), committed
#          by the coordinating session's commit, tracked and clean); valence_core/ and scripts/ clean; the two scripts
#          absent from scripts/ and at their pins here; the four outputs and the five raws' names absent; run/ and
#          tmp/ absent; the venv's bin one folder, physical, holding an executable python (builtins); no process
#          naming the run, none named python; the five thread variables unset; AC power; Low Power Mode off; the
#          venv's versions of record. Prints "check: ALL PASS" or exits 1.
#   place  the two scripts copied into scripts/ (refused if either is there), each at its pin after the copy.
#   run    check's conditions with the scripts placed (kept as run/check.txt; refused unless ALL PASS); run/ and
#          tmp/ made; the environment to run/env.txt; then the one launch, nohup caffeinate -is /bin/bash <this file>
#          inner, its PID to run/pid.txt (caffeinate runs the command in its own PID and holds its assertion in a
#          child, so the PID is inner's).
#   inner  run's child, never called by hand: the six invocations in order (nice 19, -I -B, TMPDIR tmp/, absolute
#          paths, --date the calendar date at launch), each's stdout, stderr, exit and seconds to run/<i>_*.txt; a
#          nonzero exit ends the sequence there; then run/secs.txt and, last, run/exit.txt (0, or the first nonzero).
#   wait   the end-wait on the PID alone (kill -0 and the PID's own command line every POLL s), then no process
#          naming the run. Launched through the Bash tool's background mode.
#   after  once the PID has ended: the raws of the invocations that ran built in raw/ (the root as <repo>; the
#          environment and the check at launch beside them) and screened; on exit 0 every output checked against
#          its printed sha256, the pins and the tree; on any other end it stops after the raws, with the exit's
#          meaning and the outputs present.
set -u
export LC_ALL=C
R=<repo>
L=<scratch>/n10/kit
SELF=$L/banked_steps.sh
PINS=$L/inputs.sha256
SPINS=$L/scripts.sha256
W=$L/run
T=$L/tmp
BASE=b2052cd
POLL=5
NPINS=26
PY_VERSION="version_info = 3.12.9"
NP_DIST="numpy-2.5.1.dist-info"
SPEC=results/raw/2026-11-28_banked-analyses-margins-and-random-cosines_design-to-code_answers.md
SCRIPTS="banked_margins.py banked_random_cosines.py"
OUTS="data/e2a/banked_margins_e2a_2026-11-28.json data/f/banked_margins_f_2026-11-28.json data/e2b/banked_margins_e2b_2026-11-28.json data/n/banked_random_cosines_2026-11-28.json"
RAWS="2026-11-28_banked-analyses_selftests.txt 2026-11-28_banked-margins_e2a.txt 2026-11-28_banked-margins_f.txt 2026-11-28_banked-margins_e2b.txt 2026-11-28_banked-random-cosines.txt"
RUNPAT='[b]anked_margins[.]py|[b]anked_random_cosines[.]py|banked_steps[.]sh inner'

rev_of() {   # each pinned file's commit of record: the last commit that touched it (raw (H): none yet)
  case "$1" in
    data/e2a/sessions.jsonl) echo d49bb5d ;;
    data/configs/e2b_audit_v2.json) echo c1d2c20 ;;
    data/e2a/analysis.correction-of-record.json) echo e60b633 ;;
    data/f/sessions.jsonl|data/f/screen_analysis.json) echo 50906bf ;;
    data/e2b/verdict_campaign.json|data/e2b/verdict_analysis.json) echo 485cc94 ;;
    data/n/gvec/gvec.json|data/n/gvec/directions_L32.npy) echo e3b48ed ;;
    data/n/verdicts/N-pod_VERDICTS.json) echo 0f3d8c0 ;;
    scripts/e2a_recount.py) echo 00fc4ef ;;
    scripts/e2b_verdict_analyze.py) echo a2f074d ;;
    valence_core/__init__.py) echo c5b8f1a ;;
    valence_core/adapters/__init__.py) echo 1465b34 ;;
    valence_core/adapters/base.py) echo 7da9509 ;;
    valence_core/session.py) echo a7eaa94 ;;
    valence_core/stats.py) echo e16e76f ;;
    valence_core/m/__init__.py) echo c75d4d8 ;;
    valence_core/m/keys.py) echo 5f7b968 ;;
    valence_core/n/__init__.py) echo 5a97527 ;;
    valence_core/n/keys.py) echo 89a55c3 ;;
    valence_core/n/gvec.py|valence_core/n/directions.py) echo 616e940 ;;
    valence_core/n/schema.py) echo ef105f1 ;;
    valence_core/extract.py) echo 6897b67 ;;
    *) echo none ;;
  esac
}

out_of() {   # each run invocation's output; the self-tests have none
  case "$1" in
    3) echo data/e2a/banked_margins_e2a_2026-11-28.json ;;
    4) echo data/f/banked_margins_f_2026-11-28.json ;;
    5) echo data/e2b/banked_margins_e2b_2026-11-28.json ;;
    6) echo data/n/banked_random_cosines_2026-11-28.json ;;
    *) echo none ;;
  esac
}

cmd_of() {   # each invocation's script and arguments, as the raw prints them (the date in place of D)
  case "$1" in
    1) echo "scripts/banked_margins.py selftest" ;;
    2) echo "scripts/banked_random_cosines.py selftest" ;;
    3) echo "scripts/banked_margins.py run --unit e2a --date D" ;;
    4) echo "scripts/banked_margins.py run --unit f --date D" ;;
    5) echo "scripts/banked_margins.py run --unit e2b --date D" ;;
    6) echo "scripts/banked_random_cosines.py run --date D" ;;
  esac
}

say() { printf '%s\n' "$*"; }
abbr() { printf '%s...%s' "$(printf '%s' "$1" | cut -c1-8)" "$(printf '%s' "$1" | cut -c61-64)"; }
pin_of() { sed -n "s|^\([0-9a-f]\{64\}\)  $1\$|\1|p" "$2"; }

venv_versions() {   # the venv's version line and numpy's dist-info folder, by builtins and relative names
  local pv nv
  pv=$( set -- "$R"/jl*/.venv; [ $# -eq 1 ] && [ -d "$1" ] && cd "$1" && /usr/bin/grep -E '^version_info' pyvenv.cfg | head -n 1 | tr -s ' ' )
  nv=$( set -- "$R"/jl*/.venv/lib/python3*/site-packages; [ $# -eq 1 ] && [ -d "$1" ] && cd "$1" && ls -d numpy-*.dist-info 2>/dev/null )
  say "$pv; $nv"
}

threads_set() {   # the five thread variables that are set, if any
  local v x s=""
  for v in OMP_NUM_THREADS OPENBLAS_NUM_THREADS MKL_NUM_THREADS VECLIB_MAXIMUM_THREADS NUMEXPR_NUM_THREADS; do
    eval "x=\${$v+set}"
    [ -n "$x" ] && s="$s $v"
  done
  say "$s"
}

check() {   # $1 = pre (before place) or post (the scripts placed)
  local phase=${1:-pre} ok=1 p rev full last st h w o out rc names n m t s x
  say "check ($phase): the calendar date $(date +%F)"
  h=$(git -C "$R" rev-parse HEAD)
  if [ -n "$h" ] && git -C "$R" merge-base --is-ancestor "$BASE" HEAD; then
    say "PASS HEAD $h descends from $(git -C "$R" rev-parse --verify -q "$BASE^{commit}")"
  else
    say "FAIL HEAD does not descend from $BASE"; ok=0
  fi
  names=$(cut -c67- "$PINS" | tr '\n' ' ')
  n=$(wc -l < "$PINS" | tr -d ' ')
  if [ "$n" = "$NPINS" ] && [ "$(cut -c67- "$PINS" | sort -u | wc -l | tr -d ' ')" = "$NPINS" ]; then
    say "PASS inputs.sha256 names $NPINS distinct files"
  else
    say "FAIL inputs.sha256 does not name $NPINS distinct files"; ok=0
  fi
  for p in $names; do
    rev=$(rev_of "$p")
    st=$(git -C "$R" status --porcelain -- "$p")
    h=$(git -C "$R" rev-parse --verify -q "HEAD:$p")
    w=$(git -C "$R" hash-object -- "$p" 2>/dev/null)
    if [ "$rev" = none ]; then
      if [ "$p" = "$SPEC" ] && [ -z "$st" ] && [ -n "$h" ] && [ "$h" = "$w" ]; then
        say "PASS $p: tracked, clean, HEAD's blob (committed by $(git -C "$R" log --format=%h -n 1 -- "$p"))"
      else
        say "FAIL $p: not tracked, not clean, or not HEAD's blob"; ok=0
      fi
      continue
    fi
    full=$(git -C "$R" rev-parse --verify -q "$rev^{commit}")
    last=$(git -C "$R" log --format=%H -n 1 -- "$p")
    o=$(git -C "$R" rev-parse --verify -q "$rev:$p")
    if [ -n "$full" ] && [ "$full" = "$last" ] && [ -z "$st" ] && [ -n "$h" ] && [ "$h" = "$w" ] && [ "$h" = "$o" ]; then
      say "PASS $p: clean, HEAD's blob, last touched at $rev"
    else
      say "FAIL $p: not clean, not HEAD's blob, or touched after $rev"; ok=0
    fi
  done
  out=$(cd "$R" && shasum -a 256 -c "$PINS" 2>&1); rc=$?
  n=$(printf '%s\n' "$out" | /usr/bin/grep -c ': OK$')
  if [ "$rc" = 0 ] && [ "$n" = "$NPINS" ]; then
    say "PASS the $NPINS sha256s are inputs.sha256's"
  else
    printf '%s\n' "$out" | /usr/bin/grep -v ': OK$' | sed 's/^/  shasum: /'
    say "FAIL the sha256s: shasum exit $rc, $n of $NPINS OK"; ok=0
  fi
  n=$(git -C "$R" status --porcelain -- valence_core | wc -l | tr -d ' ')
  if [ "$n" = 0 ]; then say "PASS valence_core/ clean (git status, by count)"; else say "FAIL valence_core/: $n status lines"; ok=0; fi
  x=$( (cd "$L" && shasum -a 256 -c "$SPINS" 2>&1) | /usr/bin/grep -c ': OK$')
  if [ "$x" = 2 ]; then say "PASS the two scripts here at their pins"; else say "FAIL $x of the two scripts here at their pins"; ok=0; fi
  if [ "$phase" = pre ]; then
    n=$(git -C "$R" status --porcelain -- scripts | wc -l | tr -d ' ')
    if [ "$n" = 0 ]; then say "PASS scripts/ clean (git status, by count)"; else say "FAIL scripts/: $n status lines"; ok=0; fi
    m=0; for s in $SCRIPTS; do [ -e "$R/scripts/$s" ] && m=$((m + 1)); done
    if [ "$m" = 0 ]; then say "PASS the two scripts absent from scripts/"; else say "FAIL $m of the two scripts already in scripts/"; ok=0; fi
  else
    t=$(git -C "$R" status --porcelain -- scripts | sort | tr '\n' ' ')
    if [ "$t" = "?? scripts/banked_margins.py ?? scripts/banked_random_cosines.py " ]; then
      say "PASS scripts/: the two placed scripts alone, untracked"
    else
      say "FAIL scripts/ status: [$t]"; ok=0
    fi
    x=$( (cd "$R" && shasum -a 256 -c "$SPINS" 2>&1) | /usr/bin/grep -c ': OK$')
    if [ "$x" = 2 ]; then say "PASS the two placed scripts at their pins"; else say "FAIL $x of the two placed scripts at their pins"; ok=0; fi
  fi
  m=0; for p in $OUTS; do { [ -e "$R/$p" ] || [ -L "$R/$p" ]; } && m=$((m + 1)); done
  if [ "$m" = 0 ]; then say "PASS the four outputs absent"; else say "FAIL $m of the four outputs present"; ok=0; fi
  m=0; for p in $RAWS; do [ -e "$R/results/raw/$p" ] && m=$((m + 1)); [ -e "$L/raw/$p" ] && m=$((m + 1)); done
  if [ "$m" = 0 ]; then say "PASS the five raws' names absent (results/raw and raw/, by name)"; else say "FAIL $m raw names present"; ok=0; fi
  if [ "$phase" = pre ]; then
    if [ -e "$W" ] || [ -e "$T" ]; then say "FAIL run/ or tmp/ exists"; ok=0; else say "PASS run/ and tmp/ absent"; fi
  fi
  if ( set -- "$R"/jl*/.venv/bin; [ $# -eq 1 ] && [ -d "$1" ] && cd "$1" && [ "$(pwd -P)" = "$1" ] && [ -x ./python ] ); then
    say "PASS the venv's bin: one match of its glob, a physical path, ./python executable"
  else
    say "FAIL the venv's bin: not one match, not a physical path, or no executable ./python"; ok=0
  fi
  n=$(pgrep -f "$RUNPAT" | wc -l | tr -d ' ')
  m=$(ps -A -o comm= | /usr/bin/grep -c -E '(^|/)[p]ython[0-9.]*$')
  if [ "$n" = 0 ] && [ "$m" = 0 ]; then say "PASS no process names the run, none is named python"; else say "FAIL $n processes name the run, $m are named python"; ok=0; fi
  t=$(threads_set)
  if [ -z "$t" ]; then say "PASS the five thread variables unset"; else say "FAIL thread variables set:$t"; ok=0; fi
  if pmset -g batt | head -n 1 | /usr/bin/grep -q -F "'AC Power'"; then say "PASS AC power"; else say "FAIL not on AC power"; ok=0; fi
  if [ "$(pmset -g | awk '$1 == "powermode" {print $2}')" = 0 ]; then say "PASS Low Power Mode off (powermode 0)"; else say "FAIL Low Power Mode not off"; ok=0; fi
  t=$(venv_versions)
  if [ "$t" = "$PY_VERSION; $NP_DIST" ]; then say "PASS the venv's versions of record: $t"; else say "FAIL the venv's versions: [$t]"; ok=0; fi
  if [ "$ok" = 1 ]; then say "check ($phase): ALL PASS"; return 0; fi
  say "check ($phase): FAIL"; return 1
}

place() {
  local s x
  for s in $SCRIPTS; do
    if [ -e "$R/scripts/$s" ] || [ -L "$R/scripts/$s" ]; then say "REFUSED: scripts/$s exists; nothing placed"; return 1; fi
  done
  x=$( (cd "$L" && shasum -a 256 -c "$SPINS" 2>&1) | /usr/bin/grep -c ': OK$')
  if [ "$x" != 2 ]; then say "REFUSED: $x of the two scripts here at their pins; nothing placed"; return 1; fi
  for s in $SCRIPTS; do cp "$L/scripts/$s" "$R/scripts/$s" || { say "FAIL cp $s"; return 1; }; done
  (cd "$R" && shasum -a 256 -c "$SPINS") | sed 's/^/  /'
  x=$( (cd "$R" && shasum -a 256 -c "$SPINS" 2>&1) | /usr/bin/grep -c ': OK$')
  if [ "$x" = 2 ]; then say "place: PASS (the two scripts in scripts/, each at its pin)"; return 0; fi
  say "place: FAIL ($x of 2 at their pins)"; return 1
}

env_lines() {   # run/env.txt, five lines
  local bi t
  bi=$( set -- "$R"/jl*/.venv/bin; [ $# -eq 1 ] && [ -d "$1" ] && cd "$1" && t=$(readlink python) && basename "$(dirname "$(dirname "$t")")" )
  t=$(threads_set)
  say "bash $BASH_VERSION; macOS $(sw_vers -productVersion); hw.ncpu $(sysctl -n hw.ncpu)"
  say "venv $(venv_versions); its python links to the base interpreter in a folder named ${bi:-?}"
  say "power $(pmset -g batt | head -n 1 | sed "s/^Now drawing from //; s/'//g"); powermode $(pmset -g | awk '$1 == "powermode" {print $2}')"
  say "$(pmset -g stats | tr '\n' ' ' | sed 's/ *$//')"
  if [ -z "$t" ]; then say "the five thread variables unset"; else say "thread variables set:$t"; fi
}

run() {
  local out d h pid
  out=$(check post)
  if ! printf '%s\n' "$out" | /usr/bin/grep -q -x 'check (post): ALL PASS'; then
    printf '%s\n' "$out"; say "REFUSED: check did not pass; nothing launched"; return 1
  fi
  mkdir "$W" 2>/dev/null || { say "REFUSED: run/ exists: one run"; return 1; }
  mkdir "$T" || { say "REFUSED: tmp/ was not made"; return 1; }
  printf '%s\n' "$out" > "$W/check.txt"
  d=$(date +%F)
  h=$(git -C "$R" rev-parse HEAD)
  printf '%s\n' "$d" > "$W/date.txt"
  printf '%s\n' "$h" > "$W/head.txt"
  env_lines > "$W/env.txt"
  nohup caffeinate -is /bin/bash "$SELF" inner > /dev/null 2>&1 < /dev/null &
  pid=$!
  disown
  printf '%s\n' "$pid" > "$W/pid.txt"
  if kill -0 "$pid" 2>/dev/null; then
    say "run: launched under nohup caffeinate -is, PID $pid; the PI date $d; HEAD $h"
  else
    say "run: the PID $pid had already ended at launch; wait, then after"
  fi
  return 0
}

inv() {   # one invocation: $1 its index, $2 the script, the rest its arguments
  local i=$1 s=$2 rc t0 t1
  shift 2
  t0=$(date +%s)
  ( b=( "$R"/jl*/.venv/bin ); { [ "${#b[@]}" -eq 1 ] && [ -d "${b[0]}" ]; } || exit 97; cd "${b[0]}" || exit 98
    TMPDIR="$T" nice -n 19 ./python -I -B "$R/scripts/$s" "$@" ) > "$W/${i}_out.txt" 2> "$W/${i}_err.txt"
  rc=$?
  t1=$(date +%s)
  printf '%s\n' "$((t1 - t0))" > "$W/${i}_secs.txt"
  printf '%s\n' "$rc" > "$W/${i}_exit.txt"
  return "$rc"
}

inner() {
  local d t0 t1 rc
  if [ ! -f "$W/date.txt" ] || [ -e "$W/exit.txt" ] || [ -e "$W/1_out.txt" ]; then say "inner: not from run"; return 1; fi
  d=$(cat "$W/date.txt")
  t0=$(date +%s)
  inv 1 banked_margins.py selftest; rc=$?
  [ "$rc" = 0 ] && { inv 2 banked_random_cosines.py selftest; rc=$?; }
  [ "$rc" = 0 ] && { inv 3 banked_margins.py run --unit e2a --date "$d"; rc=$?; }
  [ "$rc" = 0 ] && { inv 4 banked_margins.py run --unit f --date "$d"; rc=$?; }
  [ "$rc" = 0 ] && { inv 5 banked_margins.py run --unit e2b --date "$d"; rc=$?; }
  [ "$rc" = 0 ] && { inv 6 banked_random_cosines.py run --date "$d"; rc=$?; }
  t1=$(date +%s)
  printf '%s\n' "$((t1 - t0))" > "$W/secs.txt"
  printf '%s\n' "$rc" > "$W/exit.txt"
}

waitpid() {
  local pid c n
  pid=$(cat "$W/pid.txt" 2>/dev/null)
  [ -n "$pid" ] || { say "wait: no PID in run/pid.txt"; return 1; }
  while kill -0 "$pid" 2>/dev/null; do
    c=$(ps -o command= -p "$pid" 2>/dev/null)
    case "$c" in
      *"banked_steps.sh inner"*|"") ;;
      *) say "wait: the PID $pid no longer names the run; stopping the wait"; return 1 ;;
    esac
    sleep "$POLL"
  done
  n=$(pgrep -f "$RUNPAT" | wc -l | tr -d ' ')
  c=0
  while [ "$n" != 0 ] && [ "$c" -lt 10 ]; do   # caffeinate's assertion holder ends just after its parent
    sleep 1; c=$((c + 1)); n=$(pgrep -f "$RUNPAT" | wc -l | tr -d ' ')
  done
  say "wait: the PID $pid has ended; processes naming the run: $n"
  [ "$n" = 0 ]
}

meaning() {
  case "$1" in
    none) say "no exit status: the run was interrupted before the sequence returned; outputs may stand partial" ;;
    1) say "exit 1: an error the script did not catch (its traceback in stderr); nothing more ran" ;;
    2) say "exit 2: a refusal (the script writes nothing when it refuses) or a usage error; nothing more ran" ;;
    4) say "exit 4: a STOP, or a self-test check failed (nothing written); nothing more ran: to the coordinating session" ;;
    97) say "exit 97: the venv's glob matched no folder, or more than one; nothing ran" ;;
    98) say "exit 98: cd into the venv's bin failed; nothing ran" ;;
    126|127) say "exit $1: ./python not executable or not found; nothing ran" ;;
    *) if [ "$1" -gt 128 ] 2>/dev/null; then say "exit $1: killed by signal $(($1 - 128)); outputs may stand partial"; else say "exit $1: not an exit this file expects"; fi ;;
  esac
}

raw_of() {   # the raw an invocation's output goes to
  case "$1" in
    1|2) echo 2026-11-28_banked-analyses_selftests.txt ;;
    3) echo 2026-11-28_banked-margins_e2a.txt ;;
    4) echo 2026-11-28_banked-margins_f.txt ;;
    5) echo 2026-11-28_banked-margins_e2b.txt ;;
    6) echo 2026-11-28_banked-random-cosines.txt ;;
  esac
}

build_raw() {   # $1 the raw's name, then the invocations it holds
  local name=$1 raw i rc secs sb ss d h s1 s2 s3 s4
  shift
  raw=$L/raw/$name
  d=$(cat "$W/date.txt"); h=$(cat "$W/head.txt")
  s1=$(shasum -a 256 "$SELF" | cut -d' ' -f1)
  s2=$(shasum -a 256 "$PINS" | cut -d' ' -f1)
  s3=$(shasum -a 256 "$R/scripts/banked_margins.py" 2>/dev/null | cut -d' ' -f1)
  s4=$(shasum -a 256 "$R/scripts/banked_random_cosines.py" 2>/dev/null | cut -d' ' -f1)
  {
    say "# banked, post hoc (rule 11): the seat's raw of 2026-11-28 (H), the PI's routing of 2026-11-28, section E items 8-9. The scripts' sha256s, measured after the run: scripts/banked_margins.py ${s3:-?}, scripts/banked_random_cosines.py ${s4:-?}; HEAD $h; the PI date $d; nice 19, -I -B, under nohup caffeinate -is, one sequence of six invocations; the launch files banked_steps.sh $s1 and inputs.sha256 $s2. The repository's root is printed as <repo>."
    say "# environment at launch: $(tr '\n' '|' < "$W/env.txt" | sed 's/|$//; s/|/ | /g')"
    sed 's/^/# check at launch: /' "$W/check.txt"
    for i in "$@"; do
      if [ -f "$W/${i}_exit.txt" ]; then rc=$(cat "$W/${i}_exit.txt"); else rc=none; fi
      secs=$(cat "$W/${i}_secs.txt" 2>/dev/null); secs=${secs:-?}
      sb=$(cat "$W/${i}_err.txt" 2>/dev/null | wc -c | tr -d ' ')
      say ""
      say "## invocation $i: $(cmd_of "$i" | sed "s/ D\$/ $d/"); exit $rc; stderr $sb bytes; $secs s"
      [ -f "$W/${i}_out.txt" ] && sed -e "s|$L|<launch>|g" -e "s|$R|<repo>|g" "$W/${i}_out.txt"
      if [ -s "$W/${i}_err.txt" ]; then say "# stderr:"; sed -e "s|$L|<launch>|g" -e "s|$R|<repo>|g" "$W/${i}_err.txt"; fi
    done
  } > "$raw"
  say "after: raw/$name: $(wc -l < "$raw" | tr -d ' ') lines, sha256 $(abbr "$(shasum -a 256 "$raw" | cut -d' ' -f1)")"
}

after() {
  local pid n rc ok=1 i c p x rel wl sw sf st j last
  pid=$(cat "$W/pid.txt" 2>/dev/null)
  if [ -n "$pid" ] && kill -0 "$pid" 2>/dev/null; then say "REFUSED: the PID $pid is alive: the end-wait first"; return 1; fi
  n=$(pgrep -f "$RUNPAT" | wc -l | tr -d ' ')
  if [ "$n" != 0 ]; then say "REFUSED: $n processes name the run"; return 1; fi
  for p in date.txt head.txt env.txt check.txt; do [ -f "$W/$p" ] || { say "FAIL run/$p missing"; return 1; }; done
  mkdir -p "$L/raw"
  for p in $RAWS; do [ -e "$L/raw/$p" ] && { say "REFUSED: raw/$p exists"; return 1; }; done
  if [ -f "$W/exit.txt" ]; then rc=$(cat "$W/exit.txt"); else rc=none; fi
  last=0; for i in 1 2 3 4 5 6; do [ -f "$W/${i}_exit.txt" ] && last=$i; done
  [ "$last" -ge 1 ] && build_raw 2026-11-28_banked-analyses_selftests.txt $(seq 1 "$( [ "$last" -ge 2 ] && echo 2 || echo 1)")
  for i in 3 4 5 6; do [ "$last" -ge "$i" ] && build_raw "$(raw_of "$i")" "$i"; done
  for p in $RAWS; do
    [ -f "$L/raw/$p" ] || continue
    c=$(/usr/bin/grep -c -F -- "$HOME" "$L/raw/$p")
    x=$(/usr/bin/grep -c -F -e /private/ -e /tmp/ "$L/raw/$p")
    j=$(/usr/bin/grep -c -i -e '[j]lens' -e '[q]wen' -e '[m]lx' -e '[o]lmo' -e '[i]pykernel' "$L/raw/$p")
    if [ "$c" = 0 ] && [ "$x" = 0 ]; then say "PASS raw/$p: the home-prefix count 0, no scratch or temporary path; guard-marker lines (bracketed patterns): $j"; else say "FAIL raw/$p: home-prefix count $c, scratch or temporary paths $x"; ok=0; fi
  done
  say "the sequence: $last of 6 invocations ran; the overall exit $rc"
  if [ "$rc" != 0 ]; then
    meaning "$rc"
    for p in $OUTS; do [ -e "$R/$p" ] && say "present: $p"; done
    say "after: STOPPED at the raws; nothing is retried; to the coordinating session"
    return 1
  fi
  if [ "$last" = 6 ]; then say "PASS all six invocations ran"; else say "FAIL $last of six invocations ran"; ok=0; fi
  for i in 1 2 3 4 5 6; do
    x=$(cat "$W/${i}_exit.txt" 2>/dev/null)
    if [ "$x" = 0 ] && [ ! -s "$W/${i}_err.txt" ]; then say "PASS invocation $i: exit 0, stderr empty"; else say "FAIL invocation $i: exit ${x:-none}, or stderr not empty"; ok=0; fi
    case "$(sed -n 1p "$W/${i}_out.txt" 2>/dev/null)" in "INVOCATION: "*) ;; *) say "FAIL invocation $i: line 1 is not the INVOCATION line"; ok=0 ;; esac
  done
  x=$(tail -n 1 "$W/1_out.txt"); [ "$x" = "SELFTEST: ALL PASS (16 of 16)" ] && say "PASS banked_margins.py selftest: $x" || { say "FAIL banked_margins.py selftest's last line: [$x]"; ok=0; }
  x=$(tail -n 1 "$W/2_out.txt"); [ "$x" = "SELFTEST: ALL PASS (10 of 10)" ] && say "PASS banked_random_cosines.py selftest: $x" || { say "FAIL banked_random_cosines.py selftest's last line: [$x]"; ok=0; }
  for i in 3 4 5 6; do
    rel=$(out_of "$i")
    wl=$(tail -n 1 "$W/${i}_out.txt")
    sw=$(printf '%s\n' "$wl" | sed -n "s|^WRITTEN: $rel (sha256 \([0-9a-f]\{64\}\))\$|\1|p")
    sf=$( [ -f "$R/$rel" ] && shasum -a 256 "$R/$rel" | cut -d' ' -f1 )
    if [ -n "$sw" ] && [ -n "$sf" ] && [ "$sw" = "$sf" ]; then say "PASS $rel written, sha256 $(abbr "$sf") as printed"; else say "FAIL $rel: not written, or its sha256 is not the printed one"; ok=0; continue; fi
    for p in "scripts/$( [ "$i" = 6 ] && echo banked_random_cosines.py || echo banked_margins.py )"; do
      x=$(pin_of "$p" "$SPINS")
      c=$( [ -n "$x" ] && /usr/bin/grep -c -F -- "$x" "$R/$rel" )
      if [ -n "$x" ] && [ "${c:-0}" -ge 1 ] 2>/dev/null; then say "PASS $rel binds $p's pin $(abbr "$x")"; else say "FAIL $rel does not bind $p's pin"; ok=0; fi
    done
    x=$(pin_of "$SPEC" "$PINS")
    c=$( [ -n "$x" ] && /usr/bin/grep -c -F -- "$x" "$R/$rel" )
    if [ -n "$x" ] && [ "${c:-0}" -ge 1 ] 2>/dev/null; then say "PASS $rel binds raw (H)'s sha256"; else say "FAIL $rel does not bind raw (H)'s sha256"; ok=0; fi
    c=$(/usr/bin/grep -c -F -e "$HOME" -e /private/ -e /tmp/ "$R/$rel")
    if [ "$c" = 0 ]; then say "PASS $rel names no local root"; else say "FAIL $rel: $c lines name a local root"; ok=0; fi
    st=$(git -C "$R" status --porcelain --ignored -- "$rel" | cut -c1-2)
    if [ "$i" = 6 ]; then
      [ "$st" = "!!" ] && say "PASS $rel ignored until the commit's admit (status !!)" || { say "FAIL $rel's status [$st], not !!"; ok=0; }
    else
      [ "$st" = "??" ] && say "PASS $rel untracked, admitted by its folder's rule (status ??)" || { say "FAIL $rel's status [$st], not ??"; ok=0; }
    fi
    c=$(ls -A "$(dirname "$R/$rel")" | /usr/bin/grep -c -F -- ".$(basename "$rel").");
    if [ "$c" = 0 ]; then say "PASS no temporary file beside $rel (names, by count)"; else say "FAIL $c temporary names beside $rel"; ok=0; fi
  done
  x=$(cd "$R" && shasum -a 256 -c "$PINS" 2>&1 | /usr/bin/grep -c ': OK$')
  if [ "$x" = "$NPINS" ]; then say "PASS the $NPINS pinned inputs still at their sha256s"; else say "FAIL $x of $NPINS pinned inputs at their sha256s"; ok=0; fi
  x=$( (cd "$R" && shasum -a 256 -c "$SPINS" 2>&1) | /usr/bin/grep -c ': OK$')
  if [ "$x" = 2 ]; then say "PASS the two placed scripts still at their pins"; else say "FAIL $x of the two placed scripts at their pins"; ok=0; fi
  x=$(git -C "$R" rev-parse HEAD)
  if [ -n "$x" ] && [ "$x" = "$(cat "$W/head.txt")" ]; then say "PASS HEAD unchanged since launch"; else say "FAIL HEAD moved during the run"; ok=0; fi
  n=$(git -C "$R" status --porcelain -- valence_core | wc -l | tr -d ' ')
  if [ "$n" = 0 ]; then say "PASS valence_core/ still clean (by count)"; else say "FAIL valence_core/: $n status lines"; ok=0; fi
  x=$(git -C "$R" status --porcelain -- scripts | sort | tr '\n' ' ')
  if [ "$x" = "?? scripts/banked_margins.py ?? scripts/banked_random_cosines.py " ]; then say "PASS scripts/: the two placed scripts alone, untracked"; else say "FAIL scripts/ status: [$x]"; ok=0; fi
  n=$(ls -A "$T" 2>/dev/null | wc -l | tr -d ' ')
  if [ -d "$T" ] && [ "$n" = 0 ]; then say "PASS tmp/ empty"; else say "FAIL tmp/ holds $n names, or is missing"; ok=0; fi
  st=$(pmset -g stats | tr '\n' ' ' | sed 's/ *$//')
  if [ "$st" = "$(sed -n 4p "$W/env.txt")" ]; then say "note: the sleep and wake counts unchanged during the run"; else say "note: the sleep and wake counts changed during the run: [$st]"; fi
  say "note: seconds per invocation: $(for i in 1 2 3 4 5 6; do printf '%s ' "$(cat "$W/${i}_secs.txt" 2>/dev/null)"; done)(total $(cat "$W/secs.txt" 2>/dev/null))"
  if [ "$ok" = 1 ]; then say "after: ALL PASS"; return 0; fi
  say "after: FAIL"; return 1
}

case "${1:-}" in
  check) check pre ;;
  place) place ;;
  run) run ;;
  inner) inner ;;
  wait) waitpid ;;
  after) after ;;
  *) say "usage: /bin/bash banked_steps.sh check, place, run, wait or after"; exit 2 ;;
esac
````

## 13. check on the real tree at 45c42c5, on v4 before its last edit (header comments only), before the send

`review2/check_v4_at_45c42c5.txt`, sha256 `06644af30d51c0aa4583d19c78c390dc35d45501e0c0ec4815f9fa094879bf50`, 45 lines in scratch.

````text
check (pre): the calendar date 2026-11-28
PASS HEAD 45c42c53168af9f2bd122c39edb93c53272f9355 descends from 45c42c53168af9f2bd122c39edb93c53272f9355
PASS inputs.sha256 names 26 distinct files
PASS results/raw/2026-11-28_banked-analyses-margins-and-random-cosines_design-to-code_answers.md: clean, HEAD's blob, last touched at 45c42c5
PASS data/e2a/sessions.jsonl: clean, HEAD's blob, last touched at d49bb5d
PASS data/configs/e2b_audit_v2.json: clean, HEAD's blob, last touched at c1d2c20
PASS data/e2a/analysis.correction-of-record.json: clean, HEAD's blob, last touched at e60b633
PASS data/f/sessions.jsonl: clean, HEAD's blob, last touched at 50906bf
PASS data/f/screen_analysis.json: clean, HEAD's blob, last touched at 50906bf
PASS data/e2b/verdict_campaign.json: clean, HEAD's blob, last touched at 485cc94
PASS data/e2b/verdict_analysis.json: clean, HEAD's blob, last touched at 485cc94
PASS data/n/gvec/gvec.json: clean, HEAD's blob, last touched at e3b48ed
PASS data/n/gvec/directions_L32.npy: clean, HEAD's blob, last touched at e3b48ed
PASS data/n/verdicts/N-pod_VERDICTS.json: clean, HEAD's blob, last touched at 0f3d8c0
PASS scripts/e2a_recount.py: clean, HEAD's blob, last touched at 00fc4ef
PASS scripts/e2b_verdict_analyze.py: clean, HEAD's blob, last touched at a2f074d
PASS valence_core/__init__.py: clean, HEAD's blob, last touched at c5b8f1a
PASS valence_core/adapters/__init__.py: clean, HEAD's blob, last touched at 1465b34
PASS valence_core/adapters/base.py: clean, HEAD's blob, last touched at 7da9509
PASS valence_core/session.py: clean, HEAD's blob, last touched at a7eaa94
PASS valence_core/stats.py: clean, HEAD's blob, last touched at e16e76f
PASS valence_core/m/__init__.py: clean, HEAD's blob, last touched at c75d4d8
PASS valence_core/m/keys.py: clean, HEAD's blob, last touched at 5f7b968
PASS valence_core/n/__init__.py: clean, HEAD's blob, last touched at 5a97527
PASS valence_core/n/keys.py: clean, HEAD's blob, last touched at 89a55c3
PASS valence_core/n/gvec.py: clean, HEAD's blob, last touched at 616e940
PASS valence_core/n/directions.py: clean, HEAD's blob, last touched at 616e940
PASS valence_core/n/schema.py: clean, HEAD's blob, last touched at ef105f1
PASS valence_core/extract.py: clean, HEAD's blob, last touched at 6897b67
PASS the 26 sha256s are inputs.sha256's
PASS valence_core/ clean (git status, by count)
PASS the two scripts here at their pins
PASS scripts/ clean (git status, by count)
PASS the two scripts absent from scripts/
PASS the four outputs absent
PASS the five raws' names absent (results/raw and raw/, by name)
PASS run/ and tmp/ absent
PASS the venv's bin: one match of its glob, a physical path, ./python executable
PASS no process names the run, none is named python
PASS the five thread variables unset
PASS AC power
PASS Low Power Mode off (powermode 0)
PASS the venv's versions of record: version_info = 3.12.9; numpy-2.5.1.dist-info
PASS the base interpreter's folder name, which env.txt records, carries no guard marker (bracketed patterns)
check (pre): ALL PASS
````

## 14. check on the real tree at 45c42c5, on the final bytes, before the send

`review2/check_v4_final.txt`, sha256 `06644af30d51c0aa4583d19c78c390dc35d45501e0c0ec4815f9fa094879bf50`, 45 lines in scratch.

````text
check (pre): the calendar date 2026-11-28
PASS HEAD 45c42c53168af9f2bd122c39edb93c53272f9355 descends from 45c42c53168af9f2bd122c39edb93c53272f9355
PASS inputs.sha256 names 26 distinct files
PASS results/raw/2026-11-28_banked-analyses-margins-and-random-cosines_design-to-code_answers.md: clean, HEAD's blob, last touched at 45c42c5
PASS data/e2a/sessions.jsonl: clean, HEAD's blob, last touched at d49bb5d
PASS data/configs/e2b_audit_v2.json: clean, HEAD's blob, last touched at c1d2c20
PASS data/e2a/analysis.correction-of-record.json: clean, HEAD's blob, last touched at e60b633
PASS data/f/sessions.jsonl: clean, HEAD's blob, last touched at 50906bf
PASS data/f/screen_analysis.json: clean, HEAD's blob, last touched at 50906bf
PASS data/e2b/verdict_campaign.json: clean, HEAD's blob, last touched at 485cc94
PASS data/e2b/verdict_analysis.json: clean, HEAD's blob, last touched at 485cc94
PASS data/n/gvec/gvec.json: clean, HEAD's blob, last touched at e3b48ed
PASS data/n/gvec/directions_L32.npy: clean, HEAD's blob, last touched at e3b48ed
PASS data/n/verdicts/N-pod_VERDICTS.json: clean, HEAD's blob, last touched at 0f3d8c0
PASS scripts/e2a_recount.py: clean, HEAD's blob, last touched at 00fc4ef
PASS scripts/e2b_verdict_analyze.py: clean, HEAD's blob, last touched at a2f074d
PASS valence_core/__init__.py: clean, HEAD's blob, last touched at c5b8f1a
PASS valence_core/adapters/__init__.py: clean, HEAD's blob, last touched at 1465b34
PASS valence_core/adapters/base.py: clean, HEAD's blob, last touched at 7da9509
PASS valence_core/session.py: clean, HEAD's blob, last touched at a7eaa94
PASS valence_core/stats.py: clean, HEAD's blob, last touched at e16e76f
PASS valence_core/m/__init__.py: clean, HEAD's blob, last touched at c75d4d8
PASS valence_core/m/keys.py: clean, HEAD's blob, last touched at 5f7b968
PASS valence_core/n/__init__.py: clean, HEAD's blob, last touched at 5a97527
PASS valence_core/n/keys.py: clean, HEAD's blob, last touched at 89a55c3
PASS valence_core/n/gvec.py: clean, HEAD's blob, last touched at 616e940
PASS valence_core/n/directions.py: clean, HEAD's blob, last touched at 616e940
PASS valence_core/n/schema.py: clean, HEAD's blob, last touched at ef105f1
PASS valence_core/extract.py: clean, HEAD's blob, last touched at 6897b67
PASS the 26 sha256s are inputs.sha256's
PASS valence_core/ clean (git status, by count)
PASS the two scripts here at their pins
PASS scripts/ clean (git status, by count)
PASS the two scripts absent from scripts/
PASS the four outputs absent
PASS the five raws' names absent (results/raw and raw/, by name)
PASS run/ and tmp/ absent
PASS the venv's bin: one match of its glob, a physical path, ./python executable
PASS no process names the run, none is named python
PASS the five thread variables unset
PASS AC power
PASS Low Power Mode off (powermode 0)
PASS the venv's versions of record: version_info = 3.12.9; numpy-2.5.1.dist-info
PASS the base interpreter's folder name, which env.txt records, carries no guard marker (bracketed patterns)
check (pre): ALL PASS
````

## 15. The stand-in for the venv's python, v3 (the self-tests' counts 20 and 11)

`standin/stand_python_v3.in`, sha256 `3b81b33a243dbdbf52e1846d60db293c7b38720422d4ab80fe3ac928bd84dff1`, 40 lines in scratch.

````bash
#!/bin/bash
# A stand-in for the interpreter, for the kit's stand-in tests only: it is called as ./python -I -B <script> <args>
# and prints what the scripts would print, writing an output where a run would. No Python anywhere.
# @@TR@@ and @@TL@@ are replaced by the fake repository's and the test kit's folders when the stand-in is installed.
TR=@@TR@@
TL=@@TL@@
v=$(cat "$TR/.variant" 2>/dev/null)
[ "$1" = -I ] && [ "$2" = -B ] || { echo "stand-in: not called with -I -B" >&2; exit 64; }
s=$(basename "$3"); shift 3
pin() { sed -n "s|^\([0-9a-f]\{64\}\)  $1\$|\1|p" "$2"; }
spec=$(pin results/raw/2026-11-28_banked-analyses-margins-and-random-cosines_design-to-code_answers.md "$TL/inputs.sha256")
case "$v" in tmpleft) : > "$TMPDIR/left.txt" ;; esac
case "$s $1" in
  "banked_margins.py selftest")
    echo "INVOCATION: banked_margins.py selftest"
    if [ "$v" = st1fail ]; then echo "SELFTEST S01 stream: FAIL"; echo "SELFTEST: FAIL (19 of 20)"; exit 4; fi
    echo "SELFTEST: ALL PASS (20 of 20)"; exit 0 ;;
  "banked_random_cosines.py selftest")
    echo "INVOCATION: banked_random_cosines.py selftest"
    echo "SELFTEST: ALL PASS (11 of 11)"; exit 0 ;;
  "banked_margins.py run")
    unit=$3; d=$5
    echo "INVOCATION: banked_margins.py run --unit $unit --date $d"
    if [ "$v" = refuse_f ] && [ "$unit" = f ]; then echo "REFUSED: data/f/sessions.jsonl: sha256 ... is not its pin"; exit 2; fi
    rel=data/$unit/banked_margins_${unit}_2026-11-28.json
    printf '{"script": {"sha256": "%s"}, "spec": {"sha256": "%s"}}\n' "$(pin scripts/banked_margins.py "$TL/scripts.sha256")" "$spec" > "$TR/$rel"
    [ "$v" = tempbeside ] && [ "$unit" = e2b ] && : > "$TR/data/e2b/.banked_margins_e2b_2026-11-28.json.123.tmp"
    sha=$(shasum -a 256 "$TR/$rel" | cut -d' ' -f1)
    [ "$v" = badsha ] && [ "$unit" = e2a ] && sha=0000000000000000000000000000000000000000000000000000000000000000
    [ "$v" = stderr ] && [ "$unit" = f ] && echo "a warning on stderr" >&2
    echo "WRITTEN: $rel (sha256 $sha)"; exit 0 ;;
  "banked_random_cosines.py run")
    d=$3
    echo "INVOCATION: banked_random_cosines.py run --date $d"
    if [ "$v" = sha16stop ]; then echo "STOP: a regenerated random direction's sha16 is not the record's: rand_07 ..."; exit 4; fi
    rel=data/n/banked_random_cosines_2026-11-28.json
    printf '{"script": {"sha256": "%s"}, "spec": {"sha256": "%s"}}\n' "$(pin scripts/banked_random_cosines.py "$TL/scripts.sha256")" "$spec" > "$TR/$rel"
    echo "WRITTEN: $rel (sha256 $(shasum -a 256 "$TR/$rel" | cut -d' ' -f1))"; exit 0 ;;
  *) echo "stand-in: an invocation it does not know: $s $1" >&2; exit 65 ;;
esac
````

## 16. The stand-in harness, v3

`standin/standin_test_v3.sh`, sha256 `4eca0a8fac4e76905a7a776be2d67b7970bc4d6b717b2bc2f05cfb219b548474`, 38 lines in scratch.

````bash
#!/bin/bash
# The kit's stand-in test: one variant per call. It builds a fake repository (git init) with the 26 pinned inputs as
# placeholder files, a fake venv whose python is the stand-in, and a test copy of the kit (R=, L= and run's check
# stubbed), then runs place, run, wait and after, and prints each mode's output. No Python anywhere.
# Usage: /bin/bash standin_test.sh <kit folder> <variant> <work folder>
set -u
export LC_ALL=C
KIT=${1:?kit}; V=${2:?variant}; WK=${3:?work}
HERE=$(cd "$(dirname "$0")" && pwd)
TR=$WK/$V/repo; TL=$WK/$V/kit
[ -e "$WK/$V" ] && { echo "the variant's folder exists: a new work folder"; exit 1; }
mkdir -p "$TR" "$TL/scripts"
git -C "$TR" init -q && git -C "$TR" config user.email standin@example.invalid && git -C "$TR" config user.name standin
for p in $(cut -c67- "$KIT/inputs.sha256"); do mkdir -p "$TR/$(dirname "$p")"; printf 'placeholder for %s\n' "$p" > "$TR/$p"; done
mkdir -p "$TR/data/e2a" "$TR/data/f" "$TR/data/e2b" "$TR/data/n" "$TR/results/raw"
printf '/data/n/banked_*\n/jlstand/\n/.variant\n' > "$TR/.gitignore"
git -C "$TR" add -A && git -C "$TR" commit -q -m "fake inputs"
(cd "$TR" && shasum -a 256 $(cut -c67- "$KIT/inputs.sha256")) > "$TL/inputs.sha256"
printf 'stand-in margins script\n' > "$TL/scripts/banked_margins.py"
printf 'stand-in cosines script\n' > "$TL/scripts/banked_random_cosines.py"
(cd "$TL" && shasum -a 256 scripts/banked_margins.py scripts/banked_random_cosines.py) > "$TL/scripts.sha256"
mkdir -p "$TR/jlstand/.venv/bin" "$TR/jlstand/.venv/lib/python3.12/site-packages/numpy-2.5.1.dist-info"
printf 'home = x\nversion_info = 3.12.9\n' > "$TR/jlstand/.venv/pyvenv.cfg"
sed -e "s|@@TR@@|$TR|" -e "s|@@TL@@|$TL|" "$HERE/stand_python_v3.in" > "$TR/jlstand/.venv/bin/python"
chmod +x "$TR/jlstand/.venv/bin/python"
printf '%s\n' "$V" > "$TR/.variant"
sed -e "s|^R=.*|R=$TR|" -e "s|^L=.*|L=$TL|" -e 's|^  out=$(check post)$|  out=$(printf "check (post): ALL PASS\\n")|' "$KIT/banked_steps.sh" > "$TL/banked_steps.sh"
n=$(/usr/bin/grep -c -F -e "R=$TR" -e "L=$TL" -e 'out=$(printf "check (post): ALL PASS\n")' "$TL/banked_steps.sh")
[ "$n" = 3 ] || { echo "the test copy's three substitutions: $n of 3"; exit 1; }
[ "$V" = placedup ] && printf 'already here\n' > "$TR/scripts/banked_margins.py"
echo "== $V: place"; /bin/bash "$TL/banked_steps.sh" place; echo "(exit $?)"
[ "$V" = placedup ] && exit 0
[ "$V" = noglob ] && mv "$TR/jlstand" "$TR/xxstand"
echo "== $V: run"; /bin/bash "$TL/banked_steps.sh" run; echo "(exit $?)"
echo "== $V: wait"; /bin/bash "$TL/banked_steps.sh" wait; echo "(exit $?)"
[ "$V" = noglob ] && mv "$TR/xxstand" "$TR/jlstand"
echo "== $V: after"; /bin/bash "$TL/banked_steps.sh" after; echo "(exit $?)"
echo "== $V: raws"; for f in "$TL"/raw/*; do [ -f "$f" ] && printf '%s: %s lines\n' "$(basename "$f")" "$(wc -l < "$f" | tr -d ' ')"; done
````

## 17. The stand-in runs on the v4 kit before its last edit (header comments only; runs4), the ten variants' logs

`entry/standin_runs4_all.log`, sha256 `da9e2c0d5205748946d192e8504835cc31fe1085fb5c2859307bf2d769ec4683`, 490 lines in scratch.

````text
#### variant ok

== ok: place
  scripts/banked_margins.py: OK
  scripts/banked_random_cosines.py: OK
place: PASS (the two scripts in scripts/, each at its pin)
(exit 0)
== ok: run
run: launched under nohup caffeinate -is, PID 9251; the PI date 2026-11-28; HEAD 920c4eea9b8bd456716517067db76c2e8940fd7d
(exit 0)
== ok: wait
wait: the PID 9251 has ended; processes naming the run: 0
(exit 0)
== ok: after
after: raw/2026-11-28_banked-analyses_selftests.txt: 11 lines, sha256 0cd9945f...4269
after: raw/2026-11-28_banked-margins_e2a.txt: 7 lines, sha256 c8616747...e896
after: raw/2026-11-28_banked-margins_f.txt: 7 lines, sha256 5ba352a1...ac79
after: raw/2026-11-28_banked-margins_e2b.txt: 7 lines, sha256 d3a56059...7f65
after: raw/2026-11-28_banked-random-cosines.txt: 7 lines, sha256 4a410b56...f617
PASS raw/2026-11-28_banked-analyses_selftests.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_e2a.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_f.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_e2b.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-random-cosines.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
the sequence: 6 of 6 invocations ran; the overall exit 0
PASS all six invocations ran
PASS invocation 1: exit 0, stderr empty
PASS invocation 2: exit 0, stderr empty
PASS invocation 3: exit 0, stderr empty
PASS invocation 4: exit 0, stderr empty
PASS invocation 5: exit 0, stderr empty
PASS invocation 6: exit 0, stderr empty
PASS banked_margins.py selftest: SELFTEST: ALL PASS (20 of 20)
PASS banked_random_cosines.py selftest: SELFTEST: ALL PASS (11 of 11)
PASS data/e2a/banked_margins_e2a_2026-11-28.json written, sha256 62b3d2d9...4767 as printed
PASS data/e2a/banked_margins_e2a_2026-11-28.json binds scripts/banked_margins.py's pin 8b87d94f...0c6b
PASS data/e2a/banked_margins_e2a_2026-11-28.json binds raw (H)'s sha256
PASS data/e2a/banked_margins_e2a_2026-11-28.json names no local root
PASS data/e2a/banked_margins_e2a_2026-11-28.json untracked, admitted by its folder's rule (status ??)
PASS no temporary file beside data/e2a/banked_margins_e2a_2026-11-28.json (names, by count)
PASS data/f/banked_margins_f_2026-11-28.json written, sha256 62b3d2d9...4767 as printed
PASS data/f/banked_margins_f_2026-11-28.json binds scripts/banked_margins.py's pin 8b87d94f...0c6b
PASS data/f/banked_margins_f_2026-11-28.json binds raw (H)'s sha256
PASS data/f/banked_margins_f_2026-11-28.json names no local root
PASS data/f/banked_margins_f_2026-11-28.json untracked, admitted by its folder's rule (status ??)
PASS no temporary file beside data/f/banked_margins_f_2026-11-28.json (names, by count)
PASS data/e2b/banked_margins_e2b_2026-11-28.json written, sha256 62b3d2d9...4767 as printed
PASS data/e2b/banked_margins_e2b_2026-11-28.json binds scripts/banked_margins.py's pin 8b87d94f...0c6b
PASS data/e2b/banked_margins_e2b_2026-11-28.json binds raw (H)'s sha256
PASS data/e2b/banked_margins_e2b_2026-11-28.json names no local root
PASS data/e2b/banked_margins_e2b_2026-11-28.json untracked, admitted by its folder's rule (status ??)
PASS no temporary file beside data/e2b/banked_margins_e2b_2026-11-28.json (names, by count)
PASS data/n/banked_random_cosines_2026-11-28.json written, sha256 7d15874a...bd83 as printed
PASS data/n/banked_random_cosines_2026-11-28.json binds scripts/banked_random_cosines.py's pin 97d3edcc...e8c2
PASS data/n/banked_random_cosines_2026-11-28.json binds raw (H)'s sha256
PASS data/n/banked_random_cosines_2026-11-28.json names no local root
PASS data/n/banked_random_cosines_2026-11-28.json ignored until the commit's admit (status !!)
PASS no temporary file beside data/n/banked_random_cosines_2026-11-28.json (names, by count)
PASS the 26 pinned inputs still at their sha256s
PASS the two placed scripts still at their pins
PASS HEAD unchanged since launch
PASS valence_core/ still clean (by count)
PASS scripts/: the two placed scripts alone, untracked
PASS tmp/ empty
note: the sleep and wake counts unchanged during the run
note: seconds per invocation: 0 0 0 0 0 0 (total 0)
after: ALL PASS
(exit 0)
== ok: raws
2026-11-28_banked-analyses_selftests.txt: 11 lines
2026-11-28_banked-margins_e2a.txt: 7 lines
2026-11-28_banked-margins_e2b.txt: 7 lines
2026-11-28_banked-margins_f.txt: 7 lines
2026-11-28_banked-random-cosines.txt: 7 lines

#### variant st1fail

== st1fail: place
  scripts/banked_margins.py: OK
  scripts/banked_random_cosines.py: OK
place: PASS (the two scripts in scripts/, each at its pin)
(exit 0)
== st1fail: run
run: launched under nohup caffeinate -is, PID 9972; the PI date 2026-11-28; HEAD 2b829edc3a9e779374c59496e220b2b0583d1914
(exit 0)
== st1fail: wait
wait: the PID 9972 has ended; processes naming the run: 0
(exit 0)
== st1fail: after
after: raw/2026-11-28_banked-analyses_selftests.txt: 8 lines, sha256 89c3878f...561f
PASS raw/2026-11-28_banked-analyses_selftests.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
the sequence: 1 of 6 invocations ran; the overall exit 4
exit 4: a STOP, or a self-test check failed (nothing written); nothing more ran: to the coordinating session
after: STOPPED at the raws; nothing is retried; to the coordinating session
(exit 1)
== st1fail: raws
2026-11-28_banked-analyses_selftests.txt: 8 lines

#### variant refuse_f

== refuse_f: place
  scripts/banked_margins.py: OK
  scripts/banked_random_cosines.py: OK
place: PASS (the two scripts in scripts/, each at its pin)
(exit 0)
== refuse_f: run
run: launched under nohup caffeinate -is, PID 10182; the PI date 2026-11-28; HEAD 2268986b68cec86aaa829789f770615f37fed24e
(exit 0)
== refuse_f: wait
wait: the PID 10182 has ended; processes naming the run: 0
(exit 0)
== refuse_f: after
after: raw/2026-11-28_banked-analyses_selftests.txt: 11 lines, sha256 c3a5874b...2efa
after: raw/2026-11-28_banked-margins_e2a.txt: 7 lines, sha256 27131935...85ff
after: raw/2026-11-28_banked-margins_f.txt: 7 lines, sha256 d020b512...fdec
PASS raw/2026-11-28_banked-analyses_selftests.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_e2a.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_f.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
the sequence: 4 of 6 invocations ran; the overall exit 2
exit 2: a refusal (the script writes nothing when it refuses) or a usage error; nothing more ran
present: data/e2a/banked_margins_e2a_2026-11-28.json
after: STOPPED at the raws; nothing is retried; to the coordinating session
(exit 1)
== refuse_f: raws
2026-11-28_banked-analyses_selftests.txt: 11 lines
2026-11-28_banked-margins_e2a.txt: 7 lines
2026-11-28_banked-margins_f.txt: 7 lines

#### variant badsha

== badsha: place
  scripts/banked_margins.py: OK
  scripts/banked_random_cosines.py: OK
place: PASS (the two scripts in scripts/, each at its pin)
(exit 0)
== badsha: run
run: launched under nohup caffeinate -is, PID 10541; the PI date 2026-11-28; HEAD 653828cc9d37b67ac73031634d0f9da914440fb0
(exit 0)
== badsha: wait
wait: the PID 10541 has ended; processes naming the run: 0
(exit 0)
== badsha: after
after: raw/2026-11-28_banked-analyses_selftests.txt: 11 lines, sha256 1a4f1287...eaf0
after: raw/2026-11-28_banked-margins_e2a.txt: 7 lines, sha256 b78f1330...984d
after: raw/2026-11-28_banked-margins_f.txt: 7 lines, sha256 86782708...3276
after: raw/2026-11-28_banked-margins_e2b.txt: 7 lines, sha256 686f5e1e...e85a
after: raw/2026-11-28_banked-random-cosines.txt: 7 lines, sha256 750dfcc7...8843
PASS raw/2026-11-28_banked-analyses_selftests.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_e2a.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_f.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_e2b.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-random-cosines.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
the sequence: 6 of 6 invocations ran; the overall exit 0
PASS all six invocations ran
PASS invocation 1: exit 0, stderr empty
PASS invocation 2: exit 0, stderr empty
PASS invocation 3: exit 0, stderr empty
PASS invocation 4: exit 0, stderr empty
PASS invocation 5: exit 0, stderr empty
PASS invocation 6: exit 0, stderr empty
PASS banked_margins.py selftest: SELFTEST: ALL PASS (20 of 20)
PASS banked_random_cosines.py selftest: SELFTEST: ALL PASS (11 of 11)
FAIL data/e2a/banked_margins_e2a_2026-11-28.json: not written, or its sha256 is not the printed one
PASS data/f/banked_margins_f_2026-11-28.json written, sha256 62b3d2d9...4767 as printed
PASS data/f/banked_margins_f_2026-11-28.json binds scripts/banked_margins.py's pin 8b87d94f...0c6b
PASS data/f/banked_margins_f_2026-11-28.json binds raw (H)'s sha256
PASS data/f/banked_margins_f_2026-11-28.json names no local root
PASS data/f/banked_margins_f_2026-11-28.json untracked, admitted by its folder's rule (status ??)
PASS no temporary file beside data/f/banked_margins_f_2026-11-28.json (names, by count)
PASS data/e2b/banked_margins_e2b_2026-11-28.json written, sha256 62b3d2d9...4767 as printed
PASS data/e2b/banked_margins_e2b_2026-11-28.json binds scripts/banked_margins.py's pin 8b87d94f...0c6b
PASS data/e2b/banked_margins_e2b_2026-11-28.json binds raw (H)'s sha256
PASS data/e2b/banked_margins_e2b_2026-11-28.json names no local root
PASS data/e2b/banked_margins_e2b_2026-11-28.json untracked, admitted by its folder's rule (status ??)
PASS no temporary file beside data/e2b/banked_margins_e2b_2026-11-28.json (names, by count)
PASS data/n/banked_random_cosines_2026-11-28.json written, sha256 7d15874a...bd83 as printed
PASS data/n/banked_random_cosines_2026-11-28.json binds scripts/banked_random_cosines.py's pin 97d3edcc...e8c2
PASS data/n/banked_random_cosines_2026-11-28.json binds raw (H)'s sha256
PASS data/n/banked_random_cosines_2026-11-28.json names no local root
PASS data/n/banked_random_cosines_2026-11-28.json ignored until the commit's admit (status !!)
PASS no temporary file beside data/n/banked_random_cosines_2026-11-28.json (names, by count)
PASS the 26 pinned inputs still at their sha256s
PASS the two placed scripts still at their pins
PASS HEAD unchanged since launch
PASS valence_core/ still clean (by count)
PASS scripts/: the two placed scripts alone, untracked
PASS tmp/ empty
note: the sleep and wake counts unchanged during the run
note: seconds per invocation: 0 0 0 0 0 0 (total 0)
after: FAIL
(exit 1)
== badsha: raws
2026-11-28_banked-analyses_selftests.txt: 11 lines
2026-11-28_banked-margins_e2a.txt: 7 lines
2026-11-28_banked-margins_e2b.txt: 7 lines
2026-11-28_banked-margins_f.txt: 7 lines
2026-11-28_banked-random-cosines.txt: 7 lines

#### variant stderr

== stderr: place
  scripts/banked_margins.py: OK
  scripts/banked_random_cosines.py: OK
place: PASS (the two scripts in scripts/, each at its pin)
(exit 0)
== stderr: run
run: launched under nohup caffeinate -is, PID 11250; the PI date 2026-11-28; HEAD a0b0327a3ecce107ba1587fce09b932c1c608cc9
(exit 0)
== stderr: wait
wait: the PID 11250 has ended; processes naming the run: 0
(exit 0)
== stderr: after
after: raw/2026-11-28_banked-analyses_selftests.txt: 11 lines, sha256 a94ade6e...9c45
after: raw/2026-11-28_banked-margins_e2a.txt: 7 lines, sha256 080f3845...d2bf
after: raw/2026-11-28_banked-margins_f.txt: 9 lines, sha256 aaccb05d...bfc6
after: raw/2026-11-28_banked-margins_e2b.txt: 7 lines, sha256 ca1b4b20...f03d
after: raw/2026-11-28_banked-random-cosines.txt: 7 lines, sha256 d26239d5...a55e
PASS raw/2026-11-28_banked-analyses_selftests.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_e2a.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_f.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_e2b.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-random-cosines.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
the sequence: 6 of 6 invocations ran; the overall exit 0
PASS all six invocations ran
PASS invocation 1: exit 0, stderr empty
PASS invocation 2: exit 0, stderr empty
PASS invocation 3: exit 0, stderr empty
FAIL invocation 4: exit 0, or stderr not empty
PASS invocation 5: exit 0, stderr empty
PASS invocation 6: exit 0, stderr empty
PASS banked_margins.py selftest: SELFTEST: ALL PASS (20 of 20)
PASS banked_random_cosines.py selftest: SELFTEST: ALL PASS (11 of 11)
PASS data/e2a/banked_margins_e2a_2026-11-28.json written, sha256 62b3d2d9...4767 as printed
PASS data/e2a/banked_margins_e2a_2026-11-28.json binds scripts/banked_margins.py's pin 8b87d94f...0c6b
PASS data/e2a/banked_margins_e2a_2026-11-28.json binds raw (H)'s sha256
PASS data/e2a/banked_margins_e2a_2026-11-28.json names no local root
PASS data/e2a/banked_margins_e2a_2026-11-28.json untracked, admitted by its folder's rule (status ??)
PASS no temporary file beside data/e2a/banked_margins_e2a_2026-11-28.json (names, by count)
PASS data/f/banked_margins_f_2026-11-28.json written, sha256 62b3d2d9...4767 as printed
PASS data/f/banked_margins_f_2026-11-28.json binds scripts/banked_margins.py's pin 8b87d94f...0c6b
PASS data/f/banked_margins_f_2026-11-28.json binds raw (H)'s sha256
PASS data/f/banked_margins_f_2026-11-28.json names no local root
PASS data/f/banked_margins_f_2026-11-28.json untracked, admitted by its folder's rule (status ??)
PASS no temporary file beside data/f/banked_margins_f_2026-11-28.json (names, by count)
PASS data/e2b/banked_margins_e2b_2026-11-28.json written, sha256 62b3d2d9...4767 as printed
PASS data/e2b/banked_margins_e2b_2026-11-28.json binds scripts/banked_margins.py's pin 8b87d94f...0c6b
PASS data/e2b/banked_margins_e2b_2026-11-28.json binds raw (H)'s sha256
PASS data/e2b/banked_margins_e2b_2026-11-28.json names no local root
PASS data/e2b/banked_margins_e2b_2026-11-28.json untracked, admitted by its folder's rule (status ??)
PASS no temporary file beside data/e2b/banked_margins_e2b_2026-11-28.json (names, by count)
PASS data/n/banked_random_cosines_2026-11-28.json written, sha256 7d15874a...bd83 as printed
PASS data/n/banked_random_cosines_2026-11-28.json binds scripts/banked_random_cosines.py's pin 97d3edcc...e8c2
PASS data/n/banked_random_cosines_2026-11-28.json binds raw (H)'s sha256
PASS data/n/banked_random_cosines_2026-11-28.json names no local root
PASS data/n/banked_random_cosines_2026-11-28.json ignored until the commit's admit (status !!)
PASS no temporary file beside data/n/banked_random_cosines_2026-11-28.json (names, by count)
PASS the 26 pinned inputs still at their sha256s
PASS the two placed scripts still at their pins
PASS HEAD unchanged since launch
PASS valence_core/ still clean (by count)
PASS scripts/: the two placed scripts alone, untracked
PASS tmp/ empty
note: the sleep and wake counts unchanged during the run
note: seconds per invocation: 0 0 0 0 0 0 (total 0)
after: FAIL
(exit 1)
== stderr: raws
2026-11-28_banked-analyses_selftests.txt: 11 lines
2026-11-28_banked-margins_e2a.txt: 7 lines
2026-11-28_banked-margins_e2b.txt: 7 lines
2026-11-28_banked-margins_f.txt: 9 lines
2026-11-28_banked-random-cosines.txt: 7 lines

#### variant noglob

== noglob: place
  scripts/banked_margins.py: OK
  scripts/banked_random_cosines.py: OK
place: PASS (the two scripts in scripts/, each at its pin)
(exit 0)
== noglob: run
run: launched under nohup caffeinate -is, PID 11970; the PI date 2026-11-28; HEAD 1bdf43e07dfba2ed2e1db513182d67cc5f1a5385
(exit 0)
== noglob: wait
wait: the PID 11970 has ended; processes naming the run: 0
(exit 0)
== noglob: after
after: raw/2026-11-28_banked-analyses_selftests.txt: 5 lines, sha256 f0f4209a...361e
PASS raw/2026-11-28_banked-analyses_selftests.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
the sequence: 1 of 6 invocations ran; the overall exit 97
exit 97: the venv's glob matched no folder, or more than one; nothing ran
after: STOPPED at the raws; nothing is retried; to the coordinating session
(exit 1)
== noglob: raws
2026-11-28_banked-analyses_selftests.txt: 5 lines

#### variant tmpleft

== tmpleft: place
  scripts/banked_margins.py: OK
  scripts/banked_random_cosines.py: OK
place: PASS (the two scripts in scripts/, each at its pin)
(exit 0)
== tmpleft: run
run: launched under nohup caffeinate -is, PID 12177; the PI date 2026-11-28; HEAD de8f08556cd10f83ae227733f3ea05d56dd61b79
(exit 0)
== tmpleft: wait
wait: the PID 12177 has ended; processes naming the run: 0
(exit 0)
== tmpleft: after
after: raw/2026-11-28_banked-analyses_selftests.txt: 11 lines, sha256 3b566c41...12b0
after: raw/2026-11-28_banked-margins_e2a.txt: 7 lines, sha256 05356784...edef
after: raw/2026-11-28_banked-margins_f.txt: 7 lines, sha256 601e0a36...610f
after: raw/2026-11-28_banked-margins_e2b.txt: 7 lines, sha256 600cbde3...0c3a
after: raw/2026-11-28_banked-random-cosines.txt: 7 lines, sha256 556cbbd1...5f07
PASS raw/2026-11-28_banked-analyses_selftests.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_e2a.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_f.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_e2b.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-random-cosines.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
the sequence: 6 of 6 invocations ran; the overall exit 0
PASS all six invocations ran
PASS invocation 1: exit 0, stderr empty
PASS invocation 2: exit 0, stderr empty
PASS invocation 3: exit 0, stderr empty
PASS invocation 4: exit 0, stderr empty
PASS invocation 5: exit 0, stderr empty
PASS invocation 6: exit 0, stderr empty
PASS banked_margins.py selftest: SELFTEST: ALL PASS (20 of 20)
PASS banked_random_cosines.py selftest: SELFTEST: ALL PASS (11 of 11)
PASS data/e2a/banked_margins_e2a_2026-11-28.json written, sha256 62b3d2d9...4767 as printed
PASS data/e2a/banked_margins_e2a_2026-11-28.json binds scripts/banked_margins.py's pin 8b87d94f...0c6b
PASS data/e2a/banked_margins_e2a_2026-11-28.json binds raw (H)'s sha256
PASS data/e2a/banked_margins_e2a_2026-11-28.json names no local root
PASS data/e2a/banked_margins_e2a_2026-11-28.json untracked, admitted by its folder's rule (status ??)
PASS no temporary file beside data/e2a/banked_margins_e2a_2026-11-28.json (names, by count)
PASS data/f/banked_margins_f_2026-11-28.json written, sha256 62b3d2d9...4767 as printed
PASS data/f/banked_margins_f_2026-11-28.json binds scripts/banked_margins.py's pin 8b87d94f...0c6b
PASS data/f/banked_margins_f_2026-11-28.json binds raw (H)'s sha256
PASS data/f/banked_margins_f_2026-11-28.json names no local root
PASS data/f/banked_margins_f_2026-11-28.json untracked, admitted by its folder's rule (status ??)
PASS no temporary file beside data/f/banked_margins_f_2026-11-28.json (names, by count)
PASS data/e2b/banked_margins_e2b_2026-11-28.json written, sha256 62b3d2d9...4767 as printed
PASS data/e2b/banked_margins_e2b_2026-11-28.json binds scripts/banked_margins.py's pin 8b87d94f...0c6b
PASS data/e2b/banked_margins_e2b_2026-11-28.json binds raw (H)'s sha256
PASS data/e2b/banked_margins_e2b_2026-11-28.json names no local root
PASS data/e2b/banked_margins_e2b_2026-11-28.json untracked, admitted by its folder's rule (status ??)
PASS no temporary file beside data/e2b/banked_margins_e2b_2026-11-28.json (names, by count)
PASS data/n/banked_random_cosines_2026-11-28.json written, sha256 7d15874a...bd83 as printed
PASS data/n/banked_random_cosines_2026-11-28.json binds scripts/banked_random_cosines.py's pin 97d3edcc...e8c2
PASS data/n/banked_random_cosines_2026-11-28.json binds raw (H)'s sha256
PASS data/n/banked_random_cosines_2026-11-28.json names no local root
PASS data/n/banked_random_cosines_2026-11-28.json ignored until the commit's admit (status !!)
PASS no temporary file beside data/n/banked_random_cosines_2026-11-28.json (names, by count)
PASS the 26 pinned inputs still at their sha256s
PASS the two placed scripts still at their pins
PASS HEAD unchanged since launch
PASS valence_core/ still clean (by count)
PASS scripts/: the two placed scripts alone, untracked
FAIL tmp/ holds 1 names, or is missing
note: the sleep and wake counts unchanged during the run
note: seconds per invocation: 0 0 0 0 0 0 (total 0)
after: FAIL
(exit 1)
== tmpleft: raws
2026-11-28_banked-analyses_selftests.txt: 11 lines
2026-11-28_banked-margins_e2a.txt: 7 lines
2026-11-28_banked-margins_e2b.txt: 7 lines
2026-11-28_banked-margins_f.txt: 7 lines
2026-11-28_banked-random-cosines.txt: 7 lines

#### variant tempbeside

== tempbeside: place
  scripts/banked_margins.py: OK
  scripts/banked_random_cosines.py: OK
place: PASS (the two scripts in scripts/, each at its pin)
(exit 0)
== tempbeside: run
run: launched under nohup caffeinate -is, PID 12904; the PI date 2026-11-28; HEAD f7cf76f9584283608fc8c18cba2d7206bcda413e
(exit 0)
== tempbeside: wait
wait: the PID 12904 has ended; processes naming the run: 0
(exit 0)
== tempbeside: after
after: raw/2026-11-28_banked-analyses_selftests.txt: 11 lines, sha256 a50041d7...865c
after: raw/2026-11-28_banked-margins_e2a.txt: 7 lines, sha256 a0d35478...27b4
after: raw/2026-11-28_banked-margins_f.txt: 7 lines, sha256 772edbc4...b129
after: raw/2026-11-28_banked-margins_e2b.txt: 7 lines, sha256 ac1e2d92...2969
after: raw/2026-11-28_banked-random-cosines.txt: 7 lines, sha256 a1166981...ce23
PASS raw/2026-11-28_banked-analyses_selftests.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_e2a.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_f.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_e2b.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-random-cosines.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
the sequence: 6 of 6 invocations ran; the overall exit 0
PASS all six invocations ran
PASS invocation 1: exit 0, stderr empty
PASS invocation 2: exit 0, stderr empty
PASS invocation 3: exit 0, stderr empty
PASS invocation 4: exit 0, stderr empty
PASS invocation 5: exit 0, stderr empty
PASS invocation 6: exit 0, stderr empty
PASS banked_margins.py selftest: SELFTEST: ALL PASS (20 of 20)
PASS banked_random_cosines.py selftest: SELFTEST: ALL PASS (11 of 11)
PASS data/e2a/banked_margins_e2a_2026-11-28.json written, sha256 62b3d2d9...4767 as printed
PASS data/e2a/banked_margins_e2a_2026-11-28.json binds scripts/banked_margins.py's pin 8b87d94f...0c6b
PASS data/e2a/banked_margins_e2a_2026-11-28.json binds raw (H)'s sha256
PASS data/e2a/banked_margins_e2a_2026-11-28.json names no local root
PASS data/e2a/banked_margins_e2a_2026-11-28.json untracked, admitted by its folder's rule (status ??)
PASS no temporary file beside data/e2a/banked_margins_e2a_2026-11-28.json (names, by count)
PASS data/f/banked_margins_f_2026-11-28.json written, sha256 62b3d2d9...4767 as printed
PASS data/f/banked_margins_f_2026-11-28.json binds scripts/banked_margins.py's pin 8b87d94f...0c6b
PASS data/f/banked_margins_f_2026-11-28.json binds raw (H)'s sha256
PASS data/f/banked_margins_f_2026-11-28.json names no local root
PASS data/f/banked_margins_f_2026-11-28.json untracked, admitted by its folder's rule (status ??)
PASS no temporary file beside data/f/banked_margins_f_2026-11-28.json (names, by count)
PASS data/e2b/banked_margins_e2b_2026-11-28.json written, sha256 62b3d2d9...4767 as printed
PASS data/e2b/banked_margins_e2b_2026-11-28.json binds scripts/banked_margins.py's pin 8b87d94f...0c6b
PASS data/e2b/banked_margins_e2b_2026-11-28.json binds raw (H)'s sha256
PASS data/e2b/banked_margins_e2b_2026-11-28.json names no local root
PASS data/e2b/banked_margins_e2b_2026-11-28.json untracked, admitted by its folder's rule (status ??)
FAIL 1 temporary names beside data/e2b/banked_margins_e2b_2026-11-28.json
PASS data/n/banked_random_cosines_2026-11-28.json written, sha256 7d15874a...bd83 as printed
PASS data/n/banked_random_cosines_2026-11-28.json binds scripts/banked_random_cosines.py's pin 97d3edcc...e8c2
PASS data/n/banked_random_cosines_2026-11-28.json binds raw (H)'s sha256
PASS data/n/banked_random_cosines_2026-11-28.json names no local root
PASS data/n/banked_random_cosines_2026-11-28.json ignored until the commit's admit (status !!)
PASS no temporary file beside data/n/banked_random_cosines_2026-11-28.json (names, by count)
PASS the 26 pinned inputs still at their sha256s
PASS the two placed scripts still at their pins
PASS HEAD unchanged since launch
PASS valence_core/ still clean (by count)
PASS scripts/: the two placed scripts alone, untracked
PASS tmp/ empty
note: the sleep and wake counts unchanged during the run
note: seconds per invocation: 0 0 0 0 0 0 (total 0)
after: FAIL
(exit 1)
== tempbeside: raws
2026-11-28_banked-analyses_selftests.txt: 11 lines
2026-11-28_banked-margins_e2a.txt: 7 lines
2026-11-28_banked-margins_e2b.txt: 7 lines
2026-11-28_banked-margins_f.txt: 7 lines
2026-11-28_banked-random-cosines.txt: 7 lines

#### variant sha16stop

== sha16stop: place
  scripts/banked_margins.py: OK
  scripts/banked_random_cosines.py: OK
place: PASS (the two scripts in scripts/, each at its pin)
(exit 0)
== sha16stop: run
run: launched under nohup caffeinate -is, PID 13632; the PI date 2026-11-28; HEAD 4aa267dffd006d4d2dbf9a93230fcd0b54fdfcac
(exit 0)
== sha16stop: wait
wait: the PID 13632 has ended; processes naming the run: 0
(exit 0)
== sha16stop: after
after: raw/2026-11-28_banked-analyses_selftests.txt: 11 lines, sha256 95d5b5a6...ed14
after: raw/2026-11-28_banked-margins_e2a.txt: 7 lines, sha256 1a502353...f1cc
after: raw/2026-11-28_banked-margins_f.txt: 7 lines, sha256 d8740451...907c
after: raw/2026-11-28_banked-margins_e2b.txt: 7 lines, sha256 01ee0230...61ae
after: raw/2026-11-28_banked-random-cosines.txt: 7 lines, sha256 0922ce6a...a831
PASS raw/2026-11-28_banked-analyses_selftests.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_e2a.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_f.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_e2b.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-random-cosines.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
the sequence: 6 of 6 invocations ran; the overall exit 4
exit 4: a STOP, or a self-test check failed (nothing written); nothing more ran: to the coordinating session
present: data/e2a/banked_margins_e2a_2026-11-28.json
present: data/f/banked_margins_f_2026-11-28.json
present: data/e2b/banked_margins_e2b_2026-11-28.json
after: STOPPED at the raws; nothing is retried; to the coordinating session
(exit 1)
== sha16stop: raws
2026-11-28_banked-analyses_selftests.txt: 11 lines
2026-11-28_banked-margins_e2a.txt: 7 lines
2026-11-28_banked-margins_e2b.txt: 7 lines
2026-11-28_banked-margins_f.txt: 7 lines
2026-11-28_banked-random-cosines.txt: 7 lines

#### variant placedup

== placedup: place
REFUSED: scripts/banked_margins.py exists; nothing placed
(exit 1)

````

## 18. The window's steps as they printed, extracted verbatim from the transcript's tool results (calls 4210, 4211, 4212, 4213, 4214, 4216 and 4217)

`entry/window_outputs_raw.md`, sha256 `0b59884181fdf0772b54fb94b053765820d00498c6d94c30357644008a8fbbd4`, 138 lines in scratch.

````markdown
### call 4210

banked_steps.sh: OK
inputs.sha256: OK
scripts.sha256: OK
NOTES.md: OK
scripts/banked_margins.py: OK
scripts/banked_random_cosines.py: OK
manifest sha256 a0fc4c3ea69e5bee3bbb4cffecb6a3264feef357627bfc45020261732ade237d
2026-11-28
45c42c53168af9f2bd122c39edb93c53272f9355
Now drawing from 'AC Power'
Shell cwd was reset to <repo>

### call 4211

check (pre): the calendar date 2026-11-28
PASS HEAD 45c42c53168af9f2bd122c39edb93c53272f9355 descends from 45c42c53168af9f2bd122c39edb93c53272f9355
PASS inputs.sha256 names 26 distinct files
PASS results/raw/2026-11-28_banked-analyses-margins-and-random-cosines_design-to-code_answers.md: clean, HEAD's blob, last touched at 45c42c5
PASS data/e2a/sessions.jsonl: clean, HEAD's blob, last touched at d49bb5d
PASS data/configs/e2b_audit_v2.json: clean, HEAD's blob, last touched at c1d2c20
PASS data/e2a/analysis.correction-of-record.json: clean, HEAD's blob, last touched at e60b633
PASS data/f/sessions.jsonl: clean, HEAD's blob, last touched at 50906bf
PASS data/f/screen_analysis.json: clean, HEAD's blob, last touched at 50906bf
PASS data/e2b/verdict_campaign.json: clean, HEAD's blob, last touched at 485cc94
PASS data/e2b/verdict_analysis.json: clean, HEAD's blob, last touched at 485cc94
PASS data/n/gvec/gvec.json: clean, HEAD's blob, last touched at e3b48ed
PASS data/n/gvec/directions_L32.npy: clean, HEAD's blob, last touched at e3b48ed
PASS data/n/verdicts/N-pod_VERDICTS.json: clean, HEAD's blob, last touched at 0f3d8c0
PASS scripts/e2a_recount.py: clean, HEAD's blob, last touched at 00fc4ef
PASS scripts/e2b_verdict_analyze.py: clean, HEAD's blob, last touched at a2f074d
PASS valence_core/__init__.py: clean, HEAD's blob, last touched at c5b8f1a
PASS valence_core/adapters/__init__.py: clean, HEAD's blob, last touched at 1465b34
PASS valence_core/adapters/base.py: clean, HEAD's blob, last touched at 7da9509
PASS valence_core/session.py: clean, HEAD's blob, last touched at a7eaa94
PASS valence_core/stats.py: clean, HEAD's blob, last touched at e16e76f
PASS valence_core/m/__init__.py: clean, HEAD's blob, last touched at c75d4d8
PASS valence_core/m/keys.py: clean, HEAD's blob, last touched at 5f7b968
PASS valence_core/n/__init__.py: clean, HEAD's blob, last touched at 5a97527
PASS valence_core/n/keys.py: clean, HEAD's blob, last touched at 89a55c3
PASS valence_core/n/gvec.py: clean, HEAD's blob, last touched at 616e940
PASS valence_core/n/directions.py: clean, HEAD's blob, last touched at 616e940
PASS valence_core/n/schema.py: clean, HEAD's blob, last touched at ef105f1
PASS valence_core/extract.py: clean, HEAD's blob, last touched at 6897b67
PASS the 26 sha256s are inputs.sha256's
PASS valence_core/ clean (git status, by count)
PASS the two scripts here at their pins
PASS scripts/ clean (git status, by count)
PASS the two scripts absent from scripts/
PASS the four outputs absent
PASS the five raws' names absent (results/raw and raw/, by name)
PASS run/ and tmp/ absent
PASS the venv's bin: one match of its glob, a physical path, ./python executable
PASS no process names the run, none is named python
PASS the five thread variables unset
PASS AC power
PASS Low Power Mode off (powermode 0)
PASS the venv's versions of record: version_info = 3.12.9; numpy-2.5.1.dist-info
PASS the base interpreter's folder name, which env.txt records, carries no guard marker (bracketed patterns)
check (pre): ALL PASS

### call 4212

  scripts/banked_margins.py: OK
  scripts/banked_random_cosines.py: OK
place: PASS (the two scripts in scripts/, each at its pin)

### call 4213

run: launched under nohup caffeinate -is, PID 15906; the PI date 2026-11-28; HEAD 45c42c53168af9f2bd122c39edb93c53272f9355

### call 4214

Command running in background with ID: bah4ugu84. Output is being written to: <session>/tasks/bah4ugu84.output. You will be notified when it completes — do not poll that file or sleep while waiting. Read the file only if the user asks for progress, or if you need a line it prints before you can go on, such as a server's ready line or port.

### call 4216

wait: the PID 15906 has ended; processes naming the run: 0

[exited with code 0]

### call 4217

after: raw/2026-11-28_banked-analyses_selftests.txt: 85 lines, sha256 eab20571...22c2
after: raw/2026-11-28_banked-margins_e2a.txt: 73 lines, sha256 1aabe042...dbe1
after: raw/2026-11-28_banked-margins_f.txt: 75 lines, sha256 12516993...652b
after: raw/2026-11-28_banked-margins_e2b.txt: 73 lines, sha256 eb281555...9cb8
after: raw/2026-11-28_banked-random-cosines.txt: 103 lines, sha256 788f88a7...26ac
PASS raw/2026-11-28_banked-analyses_selftests.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_e2a.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_f.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-margins_e2b.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
PASS raw/2026-11-28_banked-random-cosines.txt: the home-prefix count 0, no scratch or temporary path, no guard marker (bracketed patterns)
the sequence: 6 of 6 invocations ran; the overall exit 0
PASS all six invocations ran
PASS invocation 1: exit 0, stderr empty
PASS invocation 2: exit 0, stderr empty
PASS invocation 3: exit 0, stderr empty
PASS invocation 4: exit 0, stderr empty
PASS invocation 5: exit 0, stderr empty
PASS invocation 6: exit 0, stderr empty
PASS banked_margins.py selftest: SELFTEST: ALL PASS (20 of 20)
PASS banked_random_cosines.py selftest: SELFTEST: ALL PASS (11 of 11)
PASS data/e2a/banked_margins_e2a_2026-11-28.json written, sha256 13bd6f9e...867e as printed
PASS data/e2a/banked_margins_e2a_2026-11-28.json binds scripts/banked_margins.py's pin d56d5d80...cd9a
PASS data/e2a/banked_margins_e2a_2026-11-28.json binds raw (H)'s sha256
PASS data/e2a/banked_margins_e2a_2026-11-28.json names no local root
PASS data/e2a/banked_margins_e2a_2026-11-28.json untracked, admitted by its folder's rule (status ??)
PASS no temporary file beside data/e2a/banked_margins_e2a_2026-11-28.json (names, by count)
PASS data/f/banked_margins_f_2026-11-28.json written, sha256 a1c08bb8...175a as printed
PASS data/f/banked_margins_f_2026-11-28.json binds scripts/banked_margins.py's pin d56d5d80...cd9a
PASS data/f/banked_margins_f_2026-11-28.json binds raw (H)'s sha256
PASS data/f/banked_margins_f_2026-11-28.json names no local root
PASS data/f/banked_margins_f_2026-11-28.json untracked, admitted by its folder's rule (status ??)
PASS no temporary file beside data/f/banked_margins_f_2026-11-28.json (names, by count)
PASS data/e2b/banked_margins_e2b_2026-11-28.json written, sha256 d025134a...73f3 as printed
PASS data/e2b/banked_margins_e2b_2026-11-28.json binds scripts/banked_margins.py's pin d56d5d80...cd9a
PASS data/e2b/banked_margins_e2b_2026-11-28.json binds raw (H)'s sha256
PASS data/e2b/banked_margins_e2b_2026-11-28.json names no local root
PASS data/e2b/banked_margins_e2b_2026-11-28.json untracked, admitted by its folder's rule (status ??)
PASS no temporary file beside data/e2b/banked_margins_e2b_2026-11-28.json (names, by count)
PASS data/n/banked_random_cosines_2026-11-28.json written, sha256 bb85a5f9...7894 as printed
PASS data/n/banked_random_cosines_2026-11-28.json binds scripts/banked_random_cosines.py's pin 40585ea1...a59b
PASS data/n/banked_random_cosines_2026-11-28.json binds raw (H)'s sha256
PASS data/n/banked_random_cosines_2026-11-28.json names no local root
PASS data/n/banked_random_cosines_2026-11-28.json ignored until the commit's admit (status !!)
PASS no temporary file beside data/n/banked_random_cosines_2026-11-28.json (names, by count)
PASS the 26 pinned inputs still at their sha256s
PASS the two placed scripts still at their pins
PASS HEAD unchanged since launch
PASS valence_core/ still clean (by count)
PASS scripts/: the two placed scripts alone, untracked
PASS tmp/ empty
note: the sleep and wake counts unchanged during the run
note: seconds per invocation: 0 0 1 0 0 0 (total 1)
after: ALL PASS

````
