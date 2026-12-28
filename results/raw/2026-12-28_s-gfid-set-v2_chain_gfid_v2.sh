#!/usr/bin/env bash
# chain_gfid_v2.sh -- G-FID-s on the characterized box (the seat's answers of 2026-12-27, sections 3 and Q6-Q8, and
# its answers on the false pauses of that day): the stage gfid under LOCK-s v1.0 as committed, launch set v2
# (n-build, PI date 2026-12-28), sitting 2's set v2 (chain_s11_v2.sh) in G-FID-s's form. One process, launched once
# and detached by the pod session; every command in the foreground, in order, each awaited; nothing started in the
# background. In order:
#   0  the arguments (the list of record, spread), the tools, the set's two files at their pins, the copy at COMMIT
#      and clean, its driver at the pins, the list's file in the copy at its pin, the stage's records folder and its
#      three outputs absent in it, the work folder and the commands' TMPDIR absent: any failure is a refusal, exit 2,
#      nothing written;
#   1  pre: the manifest (shasum -c in the copy), the self-test, the hashes (equal to the set's), the copy again,
#      and the lock: LOCK-s.md at its pin, its line "lock: LOCK-s v1.0" once (the stage's cap is its own constant,
#      6,000,000 ms, never the lock's cap line; and v1.0 names sitting 2's package, which v1.1 re-measures, so the
#      chain asks for no name in it: the driver's own check at gfid is the pin alone);
#   2  gfid --list spread, only on pre's PASS: its records at data/s/ckpt/gfid/ with its tables and the runner's
#      stage report beside them (blind with them until s's VERDICTS), and its readable report at data/s/gfid/, in
#      the copy (scripts/s_sessions.py, GFID_ROOT and GFID_DIR);
#   3  the by-name lists, in every case: the list of record (the store's 59 files, the two blind outputs and the
#      readable report) and the captures' list (the 775 arrays), each name where it exists as a regular file, never
#      a listing;
#   4  the copy clean outside the stage's records folder and its readable report, the TMPDIR removed when empty, and
#      the chain's end line, last, in <work>/chain.end.
# Usage: bash chain_gfid_v2.sh <copy> <interpreter> <work> <local tmp> <list>
#   <copy>         the fresh checkout at COMMIT, where the stage runs and writes
#   <interpreter>  the interpreter's path, an executable file
#   <work>         the chain's work folder, new: its logs, its two lists, chain.end
#   <local tmp>    a folder on the box's local disk that resolves to itself; the commands' TMPDIR is made in it, new
#   <list>         spread: G-FID-s's list of record, named in the launch command
# The launch sources /workspace/env.sh; this script never does. Exit: 0 the stage COMPLETE; 3 and 5 the same with
# the stage at PAUSE or CAP; 4 any other end (a STOP for the seat); 2 a refusal (no end line).
set -u
umask 022

# ---- the pins: the frozen set's values (the stand-in harness rewrites this block alone) ----
COMMIT=49441931263e846de118faf93704fc6f20e6ecb6
DRIVER_BLOB=1249a77a0dd079ab24f791b55274581816b5d98a
DRIVER_SHA256=52e918f9713b8b83540a5b85362171f8a671c312a0578c2d991ac9b1ba72160c
LOCK_SHA256=bbfd3a7bfe426375672d5e5ab510e46a838bf16db91b6c506957c3f8a250a356
PACKAGE_SHA256=14b81969a69c0143e950060b3da0e82448699c47e1e1ba434c1e6b214177f726
CLOSURE_SHA256=287b112e5d2e07aa5cb47b4f1ed6ea6bf01fcbb8baf455fc2020b5832fad7d89
MANIFEST_SHA256=6b99bea749270b064ad9e4ab9fe4f0fbebe56f2d1eb552cea57b60dc14fe2d72
HASHES_SHA256=6b78cc57497f568881b1e9e29f907904f2a55e2a3933c7b0f3bba5da7f67aca9
SELFTEST_LAST='SELFTEST: ALL PASS (571 of 571)'
LIST_SPREAD_SHA256=0a12687d916d91cd20e17791401fed0b5198f24acd422b2bc738866abbd05bc1
# ---- end of the pins ----

CUBLAS=:4096:8
DRIVER=scripts/s_sessions.py
LOCK_REL=LOCK-s.md
LOCK_WHOLE='lock: LOCK-s v1.0'
STORE=data/s/ckpt/gfid
OUTD=data/s/gfid
LIST_DIR=data/s/gfid/set
# The three outputs in the END line's order: the readable report, then the tables and the runner's stage report,
# beside the records and blind with them (scripts/s_sessions.py, GFID_OUTPUTS and gfid_outputs)
OUTS=("$OUTD/gfid_report.json" "$STORE/gfid_tables.json" "$STORE/gfid_stage.json")
# The list of record: the store's names (valence_core/s/records.py) under the stage's root, one records file per arm
# and direction of the list's units (the list holds every arm and all 24 random directions: A, B, P_A, P_B under
# valence, C, Cs, D, Ds under none, R_A and R_B under each random direction), the two blind outputs, its identity,
# its invocations and its units, then the readable report; in C byte order. The captures' list: each capture arm's
# file (CAPTURE_ARMS) at each band layer, 33..63, in C byte order: the store makes every array, at the campaign's
# capacity, when it opens. No other name is ever hashed, copied or listed.
RANDS='00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23'
NAMES=()
for S_ in A__valence B__valence C__none Cs__none D__none Ds__none P_A__valence P_B__valence; do
    NAMES+=("$STORE/$S_.jsonl")
done
for A_ in R_A R_B; do
    for D_ in $RANDS; do NAMES+=("$STORE/${A_}__rand_$D_.jsonl"); done
done
NAMES+=("$STORE/gfid_stage.json" "$STORE/gfid_tables.json" "$STORE/identity.json" "$STORE/invocations.jsonl"
    "$STORE/units.jsonl" "$OUTD/gfid_report.json")
N_NAMES=62
CAPS=()
for S_ in A__valence $(for D_ in $RANDS; do printf 'R_A__rand_%s ' "$D_"; done); do
    for ((L_ = 33; L_ <= 63; L_++)); do CAPS+=("$STORE/$S_.L$L_.npy"); done
done
N_CAPS=775
HEX64='[0-9a-f]{64}'
END_RE="^G-FID-s END (COMPLETE|PAUSE|CAP) list (spread) ($HEX64) gfid_report\\.json ($HEX64)"
END_RE="$END_RE gfid_tables\\.json ($HEX64) gfid_stage\\.json ($HEX64)\$"

say() { printf '%s\n' "$*"; }
refuse() { say "REFUSED before the chain: $*"; exit 2; }

plain_path() {
    # absolute; letters, digits and _ . / - alone; no "//", no "/./", no "..", no trailing "/" or "/."
    [[ $1 =~ ^/[A-Za-z0-9_./-]+$ ]] || return 1
    case $1 in *//* | */ | *..* | */./* | */.) return 1 ;; esac
    return 0  # a plain path
}

sha_of() {
    # a regular file's sha256, or nothing
    local h rest
    [ -f "$1" ] && [ ! -L "$1" ] || return 1
    read -r h rest < <(shasum -a 256 -- "$1") || return 1
    [[ $h =~ ^$HEX64$ ]] || return 1
    printf '%s' "$h"
}

git_st() {
    # the copy's status, with the global excludes file off, no file-system monitor and no optional lock, over the
    # pathspec given; its output and its warnings. Status trusts the index's flags (sitting 1's note, section 2)
    git --no-optional-locks -c core.excludesFile=/dev/null -c core.fsmonitor=false -C "$COPY" \
        status --porcelain --ignored --untracked-files=all -- "$@" 2>&1
}

copy_clean() {
    # the whole copy: no line, exit 0
    local st
    st=$(git_st .) || return 1
    [ -z "$st" ]
}

copy_clean_end() {
    # the copy outside the stage's records folder (its two blind outputs inside it) and its readable report, each
    # excluded by pathspec and so never listed
    local ste
    ste=$(git_st . ":(exclude)$STORE" ":(exclude)${OUTS[0]}") || return 1
    [ -z "$ste" ]
}

lock_check() {
    # LOCK-s.md in the copy: at its pin, and LOCK_WHOLE exactly once (the driver's box_prepare at gfid asks the pin
    # alone: LOCK-s v1.0 as committed, the seat's Q8). The strip is the shell's [:space:] class and its line the
    # newline's; the line check is the chain's guard against a mis-filled pin
    local L s n_lock=0
    LOCK_WHY=
    [ "$(sha_of "$COPY/$LOCK_REL")" = "$LOCK_SHA256" ] || { LOCK_WHY="$LOCK_REL is not at $LOCK_SHA256"; return 1; }
    while IFS= read -r L || [ -n "$L" ]; do
        s=${L#"${L%%[![:space:]]*}"}
        s=${s%"${s##*[![:space:]]}"}
        [ "$s" = "$LOCK_WHOLE" ] && n_lock=$((n_lock + 1))
    done < "$COPY/$LOCK_REL"
    LOCK_SAID="'$LOCK_WHOLE' $n_lock time(s)"
    [ "$n_lock" = 1 ] || { LOCK_WHY="$LOCK_SAID"; return 1; }
    return 0  # the lock
}

# ---- 0: the arguments, the tools, the set, the copy; a refusal writes nothing ----
[ "${#NAMES[@]}" = "$N_NAMES" ] && [ "${#CAPS[@]}" = "$N_CAPS" ] \
    || refuse "the names: ${#NAMES[@]} and ${#CAPS[@]}, not $N_NAMES and $N_CAPS"
[ "$#" -eq 5 ] || refuse "five arguments, <copy> <interpreter> <work> <local tmp> <list>; $# given"
COPY=$1
INTERP=$2
WORK=$3
LTMP=$4
LIST=$5
case $LIST in
spread) LIST_SHA=$LIST_SPREAD_SHA256 ;;
*) refuse "the list is spread, G-FID-s's list of record; given: $LIST" ;;
esac
LIST_REL=$LIST_DIR/units_$LIST.json
for a in "$COPY" "$INTERP" "$WORK" "$LTMP"; do
    plain_path "$a" || refuse "an argument off the grammar (absolute; letters, digits, _ . / -): $a"
done
for t in git shasum cmp grep head tail wc tr mkdir rmdir dirname basename; do
    command -v "$t" > /dev/null 2>&1 || refuse "the tool $t is absent"
done
SET_DIR=$(cd -P -- "$(dirname -- "$0")" && pwd -P) || refuse "this script's folder does not resolve"
MANIFEST=$SET_DIR/chain_manifest_gfid_v2.txt
HASHES=$SET_DIR/chain_hashes_gfid_v2.txt
[ "$(sha_of "$MANIFEST")" = "$MANIFEST_SHA256" ] \
    || refuse "chain_manifest_gfid_v2.txt beside this script is not at its pin"
[ "$(sha_of "$HASHES")" = "$HASHES_SHA256" ] \
    || refuse "chain_hashes_gfid_v2.txt beside this script is not at its pin"
read -r H1 R1 < <(head -n 1 -- "$HASHES")
read -r H2 R2 < <(tail -n 1 -- "$HASHES")
[ "$H1" = "$PACKAGE_SHA256" ] && [ "$R1" = "package valence_core/s" ] && [ "$H2" = "$CLOSURE_SHA256" ] \
    && [ "${R2%% *}" = closure ] || refuse "chain_hashes_gfid_v2.txt does not carry the pinned package and closure"
[ -f "$INTERP" ] && [ -x "$INTERP" ] || refuse "the interpreter is not an executable file: $INTERP"
[ -d "$COPY" ] && [ ! -L "$COPY" ] || refuse "the copy is not a folder: $COPY"
HEAD_ID=$(git -C "$COPY" rev-parse --verify -q HEAD 2> /dev/null) || refuse "the copy has no HEAD: $COPY"
[ "$HEAD_ID" = "$COMMIT" ] || refuse "the copy's HEAD is $HEAD_ID, not $COMMIT"
BLOB_ID=$(git -C "$COPY" rev-parse --verify -q "HEAD:$DRIVER" 2> /dev/null) \
    || refuse "the copy has no $DRIVER at HEAD"
[ "$BLOB_ID" = "$DRIVER_BLOB" ] || refuse "the copy's $DRIVER at HEAD is blob $BLOB_ID, not $DRIVER_BLOB"
[ "$(sha_of "$COPY/$DRIVER")" = "$DRIVER_SHA256" ] || refuse "the copy's $DRIVER is not at $DRIVER_SHA256"
[ "$(sha_of "$COPY/$LIST_REL")" = "$LIST_SHA" ] || refuse "the copy's $LIST_REL is not at $LIST_SHA"
for p in "$STORE" "${OUTS[0]}"; do  # the store's folder (the two blind outputs are in it) and the readable report
    [ ! -e "$COPY/$p" ] && [ ! -L "$COPY/$p" ] || refuse "the copy holds $p: G-FID-s runs once, from read 1"
done
copy_clean || refuse "the copy is not clean (status --porcelain --ignored --untracked-files=all): $COPY"
[ -d "$LTMP" ] && [ ! -L "$LTMP" ] || refuse "the local tmp is not a folder: $LTMP"
[ "$(cd -P -- "$LTMP" && pwd -P)" = "$LTMP" ] || refuse "the local tmp does not resolve to itself: $LTMP"
RUN_TMP=$LTMP/gfid-tmp-$(basename -- "$WORK")
[ ! -e "$WORK" ] && [ ! -L "$WORK" ] || refuse "the work folder exists: $WORK"
[ ! -e "$RUN_TMP" ] && [ ! -L "$RUN_TMP" ] || refuse "the commands' TMPDIR exists: $RUN_TMP"
[ -d "$(dirname -- "$WORK")" ] || refuse "the work folder's parent is not a folder: $WORK"
mkdir -- "$WORK" 2> /dev/null || refuse "mkdir of the work folder failed: $WORK"
if ! mkdir -- "$RUN_TMP" 2> /dev/null; then
    rmdir -- "$WORK"
    refuse "mkdir of the commands' TMPDIR failed: $RUN_TMP"
fi

say "chain gfid v2: the list $LIST; the work folder $WORK, new; the commands' TMPDIR $RUN_TMP, new, on the local disk"
say "== 0 the set and the copy"
say "chain_manifest_gfid_v2.txt: sha256 $MANIFEST_SHA256, as pinned"
say "chain_hashes_gfid_v2.txt: sha256 $HASHES_SHA256, as pinned; the package $PACKAGE_SHA256, the closure" \
    "$CLOSURE_SHA256"
say "$(git --version)"
say "the copy: HEAD $HEAD_ID; $DRIVER blob $BLOB_ID, sha256 $DRIVER_SHA256, as pinned; $LIST_REL at $LIST_SHA," \
    "as pinned; $STORE and the three outputs absent; clean"
say "RUNPOD_POD_ID: ${RUNPOD_POD_ID-<unset>} (the stage checks it)"
say "CUBLAS_WORKSPACE_CONFIG before this script: ${CUBLAS_WORKSPACE_CONFIG-<unset>}; exported now as $CUBLAS"
export CUBLAS_WORKSPACE_CONFIG=$CUBLAS
export TMPDIR=$RUN_TMP

PRE=PASS
GFID_E=not-started
STATE=none
END_OK=0
OUT_H=(absent absent absent)
LIST_K=0
LIST_BAD=0
CAPS_K=0
CAPS_BAD=0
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
if [ "$PRE" = PASS ]; then  # 2 the self-test
    say "== 2 the self-test (TMPDIR on the local disk)"
    run_cmd selftest --selftest
    LAST=$(tail -n 1 -- "$WORK/selftest.log")
    if [ "$RC" -eq 0 ] && [ "$LAST" = "$SELFTEST_LAST" ]; then
        say "selftest: $LAST, as predicted"
    else
        PRE=STOP  # the self-test
        say "STOP in the chain: the self-test: exit $RC; its last line: $LAST"
    fi
fi
if [ "$PRE" = PASS ]; then  # 3 hashes
    say "== 3 hashes, against the set's (cmp)"
    run_cmd hashes hashes
    if [ "$RC" -eq 0 ] && cmp -s -- "$WORK/hashes.log" "$HASHES"; then
        say "hashes: equal to the set's"
    else
        PRE=STOP  # hashes
        say "STOP in the chain: hashes: exit $RC; its output is not the set's"
    fi
fi
if [ "$PRE" = PASS ]; then  # the copy again
    if copy_clean; then
        say "the copy after the self-test and hashes: clean"
    else
        PRE=STOP  # the copy
        say "STOP in the chain: the copy is not clean after the self-test and hashes"
    fi
fi
if [ "$PRE" = PASS ]; then  # 4 the lock
    say "== 4 the lock: $LOCK_REL in the copy (LOCK-s v1.0 as committed, the seat's Q8)"
    if lock_check; then
        say "the lock: sha256 $LOCK_SHA256, as pinned; $LOCK_SAID"
    else
        PRE=STOP  # the lock
        say "STOP in the chain: the lock: $LOCK_WHY"
    fi
fi

# ---- 2: the stage ----
if [ "$PRE" = PASS ]; then  # 5 the stage
    say "== 5 G-FID-s: gfid --list $LIST, in the copy, $STORE/ with its two blind outputs and $OUTD/'s report"
    run_cmd gfid gfid --list "$LIST"
    GFID_E=$RC
    N_END=0
    END_LINE=
    while IFS= read -r EL || [ -n "$EL" ]; do
        case $EL in 'G-FID-s END '*) N_END=$((N_END + 1)); END_LINE=$EL ;; esac
    done < "$WORK/gfid.log"
    E_LSHA=
    E_H=()
    if [ "$N_END" = 1 ] && [[ $END_LINE =~ $END_RE ]]; then  # its form names the list spread, the one list
        STATE=${BASH_REMATCH[1]}
        E_LSHA=${BASH_REMATCH[3]}
        # the END line's order is OUTS': report, tables, stage
        E_H=("${BASH_REMATCH[4]}" "${BASH_REMATCH[5]}" "${BASH_REMATCH[6]}")
    fi
    for i in 0 1 2; do
        if H=$(sha_of "$COPY/${OUTS[$i]}"); then OUT_H[$i]=$H; fi
    done
    case "$GFID_E:$STATE" in
    0:COMPLETE | 3:PAUSE | 5:CAP)
        WHY=
        [ "$E_LSHA" = "$LIST_SHA" ] || WHY="$WHY; its list sha256 is $E_LSHA, not $LIST_SHA"
        for i in 0 1 2; do
            [ "${E_H[$i]}" = "${OUT_H[$i]}" ] \
                || WHY="$WHY; it names ${E_H[$i]} for ${OUTS[$i]##*/}; the file is ${OUT_H[$i]}"
        done
        if [ -z "$WHY" ]; then
            END_OK=1
            say "gfid: its END line, the list $LIST and the three outputs at their sha256s: $END_LINE"
        else
            say "STOP in the chain: the stage's END line: ${WHY#; }"
        fi
        ;;
    *:none)
        say "STOP in the chain: the stage: exit $GFID_E; $N_END line(s) beginning 'G-FID-s END ', none of its" \
            "form"
        ;;
    *)
        say "STOP in the chain: the stage: exit $GFID_E; an END line of its form, end state $STATE, not exit" \
            "${GFID_E}'s"
        ;;
    esac
fi

# ---- 3: the lists, in every case ----
say "== 6 the lists, each name where it exists, never a listing: the list of record's $N_NAMES, the captures'" \
    "$N_CAPS"
RECL=$WORK/gfid_record.sha256
CAPL=$WORK/captures_list.sha256
: > "$RECL"
: > "$CAPL"
for NAME in "${NAMES[@]}"; do
    if [ -f "$COPY/$NAME" ] && [ ! -L "$COPY/$NAME" ]; then
        if (cd -- "$COPY" && shasum -a 256 -- "$NAME") >> "$RECL"; then
            LIST_K=$((LIST_K + 1))
        else
            LIST_BAD=1
            say "STOP in the chain: the list of record: shasum failed on $NAME"
        fi
    fi
done
say "the list of record: $LIST_K of $N_NAMES names"
for CAPN in "${CAPS[@]}"; do
    if [ -f "$COPY/$CAPN" ] && [ ! -L "$COPY/$CAPN" ]; then
        if (cd -- "$COPY" && shasum -a 256 -- "$CAPN") >> "$CAPL"; then
            CAPS_K=$((CAPS_K + 1))
        else
            CAPS_BAD=1
            say "STOP in the chain: the captures' list: shasum failed on $CAPN"
        fi
    fi
done
say "the captures' list: $CAPS_K of $N_CAPS names"

# ---- 4: the end ----
say "== 7 the end"
if copy_clean_end; then
    say "the copy at the end, outside $STORE and ${OUTS[0]}: clean"
else
    END_CLEAN=0
    say "STOP in the chain: the copy at the end is not clean outside $STORE and ${OUTS[0]}"
fi
if rmdir -- "$RUN_TMP" 2> /dev/null; then
    say "the commands' TMPDIR removed, empty"
else
    say "the commands' TMPDIR left as it is: not empty"
fi
CODE=4
if [ "$PRE" = PASS ] && [ "$LIST_BAD" = 0 ] && [ "$CAPS_BAD" = 0 ] && [ "$END_CLEAN" = 1 ] && [ "$END_OK" = 1 ]; then
    case "$GFID_E:$STATE" in  # the exit
    0:COMPLETE) CODE=0 ;;
    3:PAUSE) CODE=3 ;;
    5:CAP) CODE=5 ;;
    esac
fi
CLEAN_WORD=clean
[ "$END_CLEAN" = 1 ] || CLEAN_WORD='NOT clean'
END="CHAIN gfid v2 END: pre $PRE; gfid $GFID_E $STATE; list $LIST; report ${OUT_H[0]}; tables ${OUT_H[1]};"
END="$END stage ${OUT_H[2]}; record $LIST_K of $N_NAMES; captures $CAPS_K of $N_CAPS;"
END="$END copy $CLEAN_WORD; exit $CODE"
printf '%s\n' "$END" > "$WORK/chain.end"
say "$END"
exit "$CODE"
