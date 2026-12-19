#!/usr/bin/env bash
# chain_s8_v1.sh -- PROPOSAL-s v0.2 section 8, steps 8 and 9, on the characterized box: step 8's chain, launch set v1
# (n-build's W3, PI date 2026-12-12). One process, launched once and detached by the pod session; every command in
# the foreground, in order, each awaited; nothing started in the background. In order:
#   0  the arguments, the tools, the set's two files at their pins, the copy at COMMIT and clean, its driver at the
#      pins, the work folder and the commands' TMPDIR absent: any failure is a refusal, exit 2, nothing written;
#   1  pre: the manifest (shasum -c in the copy), the self-test, the hashes (equal to the laptop's), the copy again;
#   2  site, PI-2's box half (D3);
#   3  G-TIME-s (gtime), only on site's PASS end line, read by name here, site.json at its sha256 (D3);
#   4  the by-name list (B) into the G-TIME-s raw, gtime.log, in every case (the seat's raw of 2026-12-12 on the
#      BUILD, item 3; its raw of 2026-12-12 on the kit, section 3): copyback()'s nine names, each where it exists,
#      never a listing;
#   5  G-VER (s) (gver), only when gtime exited 0, 3 or 5 and gtime.end holds one line of its form whose end state
#      agrees with the exit (D4; item 3); gver checks the three sha256s itself;
#   6  the copy again, the TMPDIR removed when empty, and the chain's end line, last, in <work>/chain.end.
# Usage: bash chain_s8_v1.sh <copy> <interpreter> <work> <local tmp>
#   <copy>         the fresh checkout at COMMIT, where the commands run
#   <interpreter>  the interpreter's path, an executable file
#   <work>         the chain's work folder, new: its logs, the commands' folders site/, gtime/ and gver/, chain.end
#   <local tmp>    a folder on the box's local disk that resolves to itself; the commands' TMPDIR is made in it, new
# The launch sources /workspace/env.sh; this script never does. Exit: 0 site PASS, gtime COMPLETE and gver PASS;
# 3 and 5 the same with gtime PAUSE or CAP; 4 any other end (a STOP for the seat); 2 a refusal (no end line).
set -u
umask 022

# ---- the pins: the frozen set's values (the stand-in harness rewrites this block alone) ----
COMMIT=8c68829c834de607f7a93ba5eb5d9e4a4b3ee7f0
DRIVER_BLOB=253d7e4dc129aecce71bb8f4a4617e3e5b367599
DRIVER_SHA256=8b99436dc0f50149bc4fb7065b4bde5fd0a414e9e5899097691a7770be75f5d7
MANIFEST_SHA256=f9fc287759eabf0a14351f3efbf3b1d4d8c25f855cda667404a8992611beb528
HASHES_SHA256=ec76ae7df6900531e9d18f56bfda60a917809395e22276080c6bd0e30cfa9af1
SELFTEST_LAST='SELFTEST: ALL PASS (440 of 440)'
# ---- end of the pins ----

CUBLAS=:4096:8
DRIVER=scripts/s_sessions.py
# copyback()'s names (scripts/s_sessions.py:879-891), relative to gtime's folder, in its order (sorted by name): the
# report, the timing summary, and the store's (valence_core/s/records.py:121-137) one records file per arm and
# direction of the stage's eighteen units (A and B under valence; C and D under none: schema.py:118-122), its
# identity, its invocations and its units. No capture array.
NAMES='gtime_report.json gtime_summary.json records/A__valence.jsonl records/B__valence.jsonl records/C__none.jsonl
records/D__none.jsonl records/identity.json records/invocations.jsonl records/units.jsonl'
N_NAMES=9
LIST_HEAD='==== BY-NAME LIST s8 v1: begin ===='
LIST_TAIL='==== BY-NAME LIST s8 v1: end ===='
HEX64='[0-9a-f]{64}'
SITE_RE="^SITE PASS \(a\) \(b\) \(c\) \(d\) site\.json ($HEX64)\$"
GTIME_RE="^G-TIME-s END (COMPLETE|PAUSE|CAP) gtime_report\.json $HEX64 gtime_summary\.json $HEX64"
GTIME_RE="$GTIME_RE copyback\.sha256 $HEX64\$"

say() { printf '%s\n' "$*"; }
refuse() { say "REFUSED before the chain: $*"; exit 2; }

plain_path() {
    # absolute; letters, digits and _ . / - alone; no "//", no "/./", no "..", no trailing "/" or "/."
    [[ $1 =~ ^/[A-Za-z0-9_./-]+$ ]] || return 1
    case $1 in *//* | */ | *..* | */./* | */.) return 1 ;; esac
    return 0
}

sha_of() {
    # a regular file's sha256, or nothing
    local h rest
    [ -f "$1" ] && [ ! -L "$1" ] || return 1
    read -r h rest < <(shasum -a 256 -- "$1") || return 1
    [[ $h =~ ^$HEX64$ ]] || return 1
    printf '%s' "$h"
}

one_line() {
    # a regular file of exactly one newline-terminated line: the line; else nothing, and a failure
    [ -f "$1" ] && [ ! -L "$1" ] || return 1
    [ "$(wc -l < "$1" | tr -d ' ')" = 1 ] || return 1
    [ "$(tail -c 1 -- "$1" | wc -l | tr -d ' ')" = 1 ] || return 1
    head -n 1 -- "$1"
}

copy_clean() {
    # the copy's status, with the global excludes file off, no file-system monitor and no optional lock: no line,
    # exit 0. Status trusts the index's flags: a path outside a sparse copy's patterns is never reported (the note)
    local st
    st=$(git --no-optional-locks -c core.excludesFile=/dev/null -c core.fsmonitor=false -C "$COPY" \
        status --porcelain --ignored --untracked-files=all 2>&1) || return 1
    [ -z "$st" ]
}

# ---- 0: the arguments, the tools, the set, the copy; a refusal writes nothing ----
[ "$#" -eq 4 ] || refuse "four arguments, <copy> <interpreter> <work> <local tmp>; $# given"
COPY=$1
INTERP=$2
WORK=$3
LTMP=$4
for a in "$COPY" "$INTERP" "$WORK" "$LTMP"; do
    plain_path "$a" || refuse "an argument off the grammar (absolute; letters, digits, _ . / -): $a"
done
for t in git shasum cmp head tail wc tr mkdir rmdir dirname basename; do
    command -v "$t" > /dev/null 2>&1 || refuse "the tool $t is absent"
done
SET_DIR=$(cd -P -- "$(dirname -- "$0")" && pwd -P) || refuse "this script's folder does not resolve"
MANIFEST=$SET_DIR/chain_manifest_v1.txt
HASHES=$SET_DIR/chain_hashes_v1.txt
[ "$(sha_of "$MANIFEST")" = "$MANIFEST_SHA256" ] \
    || refuse "chain_manifest_v1.txt beside this script is not at its pin"
[ "$(sha_of "$HASHES")" = "$HASHES_SHA256" ] \
    || refuse "chain_hashes_v1.txt beside this script is not at its pin"
[ -f "$INTERP" ] && [ -x "$INTERP" ] || refuse "the interpreter is not an executable file: $INTERP"
[ -d "$COPY" ] && [ ! -L "$COPY" ] || refuse "the copy is not a folder: $COPY"
HEAD_ID=$(git -C "$COPY" rev-parse --verify -q HEAD 2> /dev/null) || refuse "the copy has no HEAD: $COPY"
[ "$HEAD_ID" = "$COMMIT" ] || refuse "the copy's HEAD is $HEAD_ID, not $COMMIT"
BLOB_ID=$(git -C "$COPY" rev-parse --verify -q "HEAD:$DRIVER" 2> /dev/null) \
    || refuse "the copy has no $DRIVER at HEAD"
[ "$BLOB_ID" = "$DRIVER_BLOB" ] || refuse "the copy's $DRIVER at HEAD is blob $BLOB_ID, not $DRIVER_BLOB"
[ "$(sha_of "$COPY/$DRIVER")" = "$DRIVER_SHA256" ] || refuse "the copy's $DRIVER is not at $DRIVER_SHA256"
copy_clean || refuse "the copy is not clean (status --porcelain --ignored --untracked-files=all): $COPY"
[ -d "$LTMP" ] && [ ! -L "$LTMP" ] || refuse "the local tmp is not a folder: $LTMP"
[ "$(cd -P -- "$LTMP" && pwd -P)" = "$LTMP" ] || refuse "the local tmp does not resolve to itself: $LTMP"
RUN_TMP=$LTMP/s8-tmp-$(basename -- "$WORK")
[ ! -e "$WORK" ] && [ ! -L "$WORK" ] || refuse "the work folder exists: $WORK"
[ ! -e "$RUN_TMP" ] && [ ! -L "$RUN_TMP" ] || refuse "the commands' TMPDIR exists: $RUN_TMP"
[ -d "$(dirname -- "$WORK")" ] || refuse "the work folder's parent is not a folder: $WORK"
mkdir -- "$WORK" || refuse "mkdir of the work folder failed: $WORK"
if ! mkdir -- "$RUN_TMP"; then
    rmdir -- "$WORK"
    refuse "mkdir of the commands' TMPDIR failed: $RUN_TMP"
fi

say "chain s8 v1: the work folder $WORK, new; the commands' TMPDIR $RUN_TMP, new, on the local disk"
say "== 0 the set and the copy"
say "chain_manifest_v1.txt: sha256 $MANIFEST_SHA256, as pinned"
say "chain_hashes_v1.txt: sha256 $HASHES_SHA256, as pinned"
say "$(git --version)"
say "the copy: HEAD $HEAD_ID; $DRIVER blob $BLOB_ID, sha256 $DRIVER_SHA256, as pinned; clean"
say "RUNPOD_POD_ID: ${RUNPOD_POD_ID-<unset>} (each command checks it)"
say "CUBLAS_WORKSPACE_CONFIG before this script: ${CUBLAS_WORKSPACE_CONFIG-<unset>}; exported now as $CUBLAS"
export CUBLAS_WORKSPACE_CONFIG=$CUBLAS
export TMPDIR=$RUN_TMP

PRE=PASS
SITE_E=not-started
SITE_H=absent
SITE_OK=0
GTIME_E=not-started
GTIME_H=absent
GVER_E=not-started
GVER_H=absent
LIST_K=0
LIST_BAD=0
END_CLEAN=1

run_cmd() {
    # the driver in the copy, isolated, writing no bytecode and unbuffered (its printer is print, so a log holds
    # every line written before any end, in order): stdout <work>/<name>.log, stderr <work>/<name>.err
    local name=$1 t0=$SECONDS
    shift
    (cd -- "$COPY" && exec "$INTERP" -I -B -u "$DRIVER" "$@") > "$WORK/$name.log" 2> "$WORK/$name.err" < /dev/null
    RC=$?
    say "$name: exit $RC, $((SECONDS - t0)) s"
}

# ---- 1: pre ----
N_MAN=$(wc -l < "$MANIFEST" | tr -d ' ')
say "== 1 the manifest: shasum -a 256 -c in the copy, $N_MAN lines"
(cd -- "$COPY" && shasum -a 256 -c -- "$MANIFEST") > "$WORK/manifest.log" 2>&1
RC=$?
N_OK=0
while IFS= read -r L; do
    case $L in *': OK') N_OK=$((N_OK + 1)) ;; esac
done < "$WORK/manifest.log"
if [ "$RC" -eq 0 ] && [ "$N_MAN" -gt 0 ] && [ "$N_OK" = "$N_MAN" ]; then
    say "manifest: $N_OK of $N_MAN OK"
else
    PRE=STOP
    say "STOP in the chain: the manifest: exit $RC, $N_OK of $N_MAN OK"
fi
if [ "$PRE" = PASS ]; then
    say "== 2 the self-test (TMPDIR on the local disk)"
    run_cmd selftest --selftest
    LAST=$(tail -n 1 -- "$WORK/selftest.log")
    if [ "$RC" -eq 0 ] && [ "$LAST" = "$SELFTEST_LAST" ]; then
        say "selftest: $LAST, as predicted"
    else
        PRE=STOP
        say "STOP in the chain: the self-test: exit $RC; its last line: $LAST"
    fi
fi
if [ "$PRE" = PASS ]; then
    say "== 3 hashes, against the laptop's (cmp)"
    run_cmd hashes hashes
    if [ "$RC" -eq 0 ] && cmp -s -- "$WORK/hashes.log" "$HASHES"; then
        say "hashes: equal to the laptop's"
    else
        PRE=STOP
        say "STOP in the chain: hashes: exit $RC; its output is not the laptop's"
    fi
fi
if [ "$PRE" = PASS ]; then
    if copy_clean; then
        say "the copy after the self-test and hashes: clean"
    else
        PRE=STOP
        say "STOP in the chain: the copy is not clean after the self-test and hashes"
    fi
fi

# ---- 2: site ----
if [ "$PRE" = PASS ]; then
    say "== 4 site (PI-2's box half; D3)"
    run_cmd site site --out "$WORK/site"
    SITE_E=$RC
    if H=$(sha_of "$WORK/site/site.end"); then SITE_H=$H; fi
    if [ "$SITE_E" = 0 ] && LINE=$(one_line "$WORK/site/site.end") && [[ $LINE =~ $SITE_RE ]] \
        && [ "$(sha_of "$WORK/site/site.json")" = "${BASH_REMATCH[1]}" ]; then
        SITE_OK=1
        say "site: its PASS end line, read by name: $LINE"
    else
        say "STOP in the chain: site exit $SITE_E, site.end $SITE_H: no PASS end line; G-TIME-s does not start"
    fi
fi

# ---- 3: G-TIME-s ----
if [ "$SITE_OK" = 1 ]; then
    say "== 5 G-TIME-s, on site's PASS end line; its stdout the G-TIME-s raw, gtime.log"
    run_cmd gtime gtime --out "$WORK/gtime" --site "$WORK/site"
    GTIME_E=$RC
    if H=$(sha_of "$WORK/gtime/gtime.end"); then GTIME_H=$H; fi
fi

# ---- 4: the by-name list, in every case ----
say "== 6 the by-name list into gtime.log: copyback()'s $N_NAMES names, each where it exists, never a listing"
LOG=$WORK/gtime.log
if [ -s "$LOG" ] && [ "$(tail -c 1 -- "$LOG" | wc -l | tr -d ' ')" = 0 ]; then
    printf '\n' >> "$LOG"
fi
printf '%s\n' "$LIST_HEAD" >> "$LOG"
for NAME in $NAMES; do
    if [ -f "$WORK/gtime/$NAME" ] && [ ! -L "$WORK/gtime/$NAME" ]; then
        if (cd -- "$WORK/gtime" && shasum -a 256 -- "$NAME") >> "$LOG"; then
            LIST_K=$((LIST_K + 1))
        else
            LIST_BAD=1
            say "STOP in the chain: the list: shasum failed on $NAME"
        fi
    fi
done
printf '%s\n' "$LIST_TAIL" >> "$LOG"
say "the list: $LIST_K of $N_NAMES names"

# ---- 5: G-VER (s) ----
GVER_GO=0
STATE=
if LINE=$(one_line "$WORK/gtime/gtime.end") && [[ $LINE =~ $GTIME_RE ]]; then
    # gtime exited 0, 3 or 5, its end state the exit's (0 COMPLETE, 3 PAUSE, 5 CAP)
    STATE=${BASH_REMATCH[1]}
    case "$GTIME_E:${BASH_REMATCH[1]}" in
    0:COMPLETE | 3:PAUSE | 5:CAP) GVER_GO=1 ;;
    esac
fi
if [ "$GVER_GO" = 1 ]; then
    say "== 7 G-VER (s), on G-TIME-s's end line: $LINE"
    run_cmd gver gver --out "$WORK/gver" --gtime "$WORK/gtime"
    GVER_E=$RC
    if H=$(sha_of "$WORK/gver/gver.json"); then GVER_H=$H; fi
    say "gver's last line: $(tail -n 1 -- "$WORK/gver.log")"
elif [ -n "$STATE" ]; then
    say "STOP in the chain: gtime exit $GTIME_E, gtime.end $GTIME_H: an end line of its form, end state $STATE," \
        "not exit ${GTIME_E}'s; G-VER (s) does not start"
elif [ "$GTIME_E" != not-started ]; then
    say "STOP in the chain: gtime exit $GTIME_E, gtime.end $GTIME_H: no end line of its form;" \
        "G-VER (s) does not start"
fi

# ---- 6: the end ----
say "== 8 the end"
if copy_clean; then
    say "the copy at the end: clean"
else
    END_CLEAN=0
    say "STOP in the chain: the copy at the end is not clean"
fi
if rmdir -- "$RUN_TMP" 2> /dev/null; then
    say "the commands' TMPDIR removed, empty"
else
    say "the commands' TMPDIR left as it is: not empty"
fi
CODE=4
if [ "$PRE" = PASS ] && [ "$SITE_OK" = 1 ] && [ "$GVER_E" = 0 ] && [ "$LIST_BAD" = 0 ] && [ "$END_CLEAN" = 1 ]; then
    case $GTIME_E in
    0) CODE=0 ;;
    3) CODE=3 ;;
    5) CODE=5 ;;
    esac
fi
END="CHAIN s8 v1 END: pre $PRE; site $SITE_E site.end $SITE_H; gtime $GTIME_E gtime.end $GTIME_H;"
END="$END list $LIST_K of $N_NAMES; gver $GVER_E gver.json $GVER_H"
printf '%s\n' "$END" > "$WORK/chain.end"
say "$END"
exit "$CODE"
