#!/usr/bin/env bash
# chain_s11_v3.sh -- PROPOSAL-s v0.2 section 8, step 11, on the characterized box: the campaign under LOCK-s v1.1,
# launch set v3 (n-build, drafted PI date 2026-12-28), sitting 2's set v2 in its v3 form with its own names (Code's
# plan of 2026-12-28, section 7). One process, launched once and detached by the pod session; every command in the
# foreground, in order, each awaited; nothing started in the background. In order:
#   0  the arguments, the tools, the set's two files at their pins, the copy at COMMIT and clean, its driver at the
#      pins, the campaign's two paths absent in it and at its HEAD, v1.0's archive at its HEAD (the aside before
#      v1.1's commit), the work folder and the commands' TMPDIR absent: any failure is a refusal, exit 2, nothing
#      written;
#   1  pre: the manifest (shasum -c in the copy), the self-test, the hashes (equal to the window's), the copy again,
#      and the lock, read by v1.1's part alone (its lines above v1.0's title line): LOCK-s.md at its pin, v1.0's
#      title line once, and in the part its one cap line, the PI's, its line "lock: LOCK-s v1.1" once, its 11 rule
#      lines, the package's, the closure's, the driver's and G-FID-s's readable report's sha256s each named whole
#      and the report's path named (LOCK-s v1.1; the driver's v11_part, cap_of_lock, rule_of_v11_lock, box_prepare);
#   2  the campaign, only on pre's PASS: no --out, its records at data/s/ckpt/campaign/ and its report at
#      data/s/reports/campaign.json, in the copy (scripts/s_sessions.py:30-35, :674-675);
#   3  the by-name lists, in every case: the list of record (the report and the store's 59 files) and the captures'
#      list (the 775 arrays), each name where it exists as a regular file, never a listing;
#   4  the copy clean outside the campaign's two paths, the TMPDIR removed when empty, and the chain's end line,
#      last, in <work>/chain.end.
# Usage: bash chain_s11_v3.sh <copy> <interpreter> <work> <local tmp>
#   <copy>         the fresh checkout at COMMIT, where the campaign runs and writes
#   <interpreter>  the interpreter's path, an executable file
#   <work>         the chain's work folder, new: its logs, its two lists, chain.end
#   <local tmp>    a folder on the box's local disk that resolves to itself; the commands' TMPDIR is made in it, new
# The launch sources /workspace/env.sh; this script never does. Exit: 0 the campaign COMPLETE; 3 and 5 the same with
# the campaign at PAUSE or CAP; 4 any other end (a STOP for the seat); 2 a refusal (no end line).
set -u
umask 022

# ---- the pins: the frozen set's values (the stand-in harness rewrites this block alone) ----
COMMIT=035726d0aaf65c52c2afb0e1da12758b7d901a48
DRIVER_BLOB=523f65cd7927fa82a0f6b23dfd87a1d6c19a5bf6
DRIVER_SHA256=27b0c6a1bc575057929bd4d71883590b22604904035d9a7605c6b7e590468da7
LOCK_SHA256=d741bba27444c26e2c85b851cc542ef5987e380d1b0268dcf4d21a42a8e43759
PACKAGE_SHA256=4c9baf41cdd24f41d5ce152af9d80cf9aaceb3c98dfd157ec76e49e6594ee6a4
CLOSURE_SHA256=287b112e5d2e07aa5cb47b4f1ed6ea6bf01fcbb8baf455fc2020b5832fad7d89
CAP_MS=28800000
MANIFEST_SHA256=1747c2b2d2a09480a72e7b50a56159d06bff7501f01b76478bda52ab746c20c1
HASHES_SHA256=fcf460c191b1770e353d1a82548509ea8077142eb971b8fc18a4450010717c7f
SELFTEST_LAST='SELFTEST: ALL PASS (721 of 721)'
# ---- end of the pins ----

CUBLAS=:4096:8
DRIVER=scripts/s_sessions.py
LOCK_REL=LOCK-s.md
CAP_WHOLE="cap_ms: $CAP_MS"
LOCK_WHOLE='lock: LOCK-s v1.1'
# v1.0's title line, the first line of LOCK-s v1.0 as committed (valence_core/s/fidelity.py:58-59, V10_TITLE), in
# its UTF-8 bytes; v1.1's part is the text above it
V10_TITLE=$'# LOCK-s.md \xe2\x80\x94 v1.0 (PROPOSAL-s\'s lock for the campaign, unit s; '
V10_TITLE+=$'PROPOSAL-s v0.2 \xc2\xa73 "LOCK-s v1.0", \xc2\xa78 step 10)'
# the rule's lines in v1.1's part: the branch's eight keys and the three groups' (fidelity.py:313-354, rule_of_lock)
N_RULE=11
# G-FID-s's readable report of record (the close of G-FID-s, 86779db), which v1.1's part names (the driver's
# GFID_REPORT_REL and GFID_REPORT_SHA256, rule_of_v11_lock, scripts/s_sessions.py:140-141, :812-840)
GFID_REPORT_REL=data/s/gfid/gfid_report.json
GFID_REPORT_SHA256=5c08e1fc37a163cda7a05fb45b20767a4ee6f2d330a22380db92f35c91ad198c
CAMP=data/s/ckpt/campaign
REPORT=data/s/reports/campaign.json
# v1.0's campaign as the aside leaves it before v1.1's commit (the driver's ASIDE_STORE and ASIDE_REPORT); held
# present at the copy's HEAD, asked of git on stdin, its type alone read: never listed, opened, hashed or printed
ARCH_STORE=data/s/ckpt/campaign_v1_0
ARCH_REPORT=data/s/reports/campaign_v1_0.json
# The list of record: the store's names (valence_core/s/records.py:127-143) under the campaign's root, one records
# file per arm and direction of the 1,920 units (schema.py:156-160; A, B, P_A, P_B under valence, C, Cs, D, Ds under
# none, R_A and R_B under each random direction: schema.py:120-123), its identity, its invocations and its units,
# then the report; in C byte order. The captures' list: each capture arm's file (CAPTURE_ARMS, schema.py:127) at each
# band layer, 33..63 (BAND, schema.py:108), in C byte order. No other name is ever hashed, copied or listed.
RANDS='00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23'
NAMES=()
for S_ in A__valence B__valence C__none Cs__none D__none Ds__none P_A__valence P_B__valence; do
    NAMES+=("$CAMP/$S_.jsonl")
done
for A_ in R_A R_B; do
    for D_ in $RANDS; do NAMES+=("$CAMP/${A_}__rand_$D_.jsonl"); done
done
NAMES+=("$CAMP/identity.json" "$CAMP/invocations.jsonl" "$CAMP/units.jsonl" "$REPORT")
N_NAMES=60
CAPS=()
for S_ in A__valence $(for D_ in $RANDS; do printf 'R_A__rand_%s ' "$D_"; done); do
    for ((L_ = 33; L_ <= 63; L_++)); do CAPS+=("$CAMP/$S_.L$L_.npy"); done
done
N_CAPS=775
HEX64='[0-9a-f]{64}'
END_RE="^CAMPAIGN END (COMPLETE|PAUSE|CAP) data/s/reports/campaign\.json ($HEX64)\$"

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
    # pathspec given; its output and its warnings. Status trusts the index's flags (v1's note, section 2)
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
    # the copy outside the campaign's root and its report, each excluded by pathspec and so never listed
    local ste
    ste=$(git_st . ":(exclude)$CAMP" ":(exclude)$REPORT") || return 1
    [ -z "$ste" ]
}

lock_check() {
    # LOCK-s.md in the copy: at its pin; v1.0's title line exactly once, whole; and in v1.1's part alone, its lines
    # above that line: LOCK_WHOLE exactly once; exactly one line that, stripped, begins "cap_ms", and it is
    # CAP_WHOLE; N_RULE lines that, stripped, begin "fidelity_rule"; the package's, the closure's, the driver's and
    # G-FID-s's readable report's sha256s each named whole, no letter or digit on either side, and the report's path
    # named. These are the driver's conditions on the lock before any load (v11_part and cap_of_lock,
    # scripts/s_sessions.py:165-199; lock_form_of, :784-797; rule_of_v11_lock, :812-840; box_prepare's names,
    # :1038-1041; fidelity.py's lock_part and rule_of_lock, :296-354), which read the part alone: v1.0's text below
    # the title line holds v1.0's lock line, its cap line and its names, and none of them counts here. The strip is
    # the shell's [:space:] class and a line the newline's; the driver's are the interpreter's strip and splitlines.
    # On the pinned bytes they agree: no line begins with other white space before cap_ms, fidelity_rule or the
    # title, and no other line break is there
    local L s h part=1 n_title=0 n_cap=0 n_capw=0 n_lock=0 n_rule=0 PART=
    LOCK_WHY=
    [ "$(sha_of "$COPY/$LOCK_REL")" = "$LOCK_SHA256" ] || { LOCK_WHY="$LOCK_REL is not at $LOCK_SHA256"; return 1; }
    while IFS= read -r L || [ -n "$L" ]; do
        s=${L#"${L%%[![:space:]]*}"}
        s=${s%"${s##*[![:space:]]}"}
        if [ "$s" = "$V10_TITLE" ]; then
            n_title=$((n_title + 1))
            part=0
            continue
        fi
        [ "$part" = 1 ] || continue  # below the title: v1.0's text
        PART+=$L$'\n'
        case $s in cap_ms*) n_cap=$((n_cap + 1)) ;; esac
        case $s in fidelity_rule*) n_rule=$((n_rule + 1)) ;; esac
        [ "$s" = "$CAP_WHOLE" ] && n_capw=$((n_capw + 1))
        [ "$s" = "$LOCK_WHOLE" ] && n_lock=$((n_lock + 1))
    done < "$COPY/$LOCK_REL"
    LOCK_SAID="v1.0's title line $n_title time(s); in v1.1's part $n_cap cap line(s), $n_capw of them '$CAP_WHOLE';"
    LOCK_SAID="$LOCK_SAID '$LOCK_WHOLE' $n_lock time(s); $n_rule rule line(s)"
    [ "$n_title" = 1 ] && [ "$n_cap" = 1 ] && [ "$n_capw" = 1 ] && [ "$n_lock" = 1 ] && [ "$n_rule" = "$N_RULE" ] \
        || { LOCK_WHY="$LOCK_SAID"; return 1; }
    for h in "$PACKAGE_SHA256" "$CLOSURE_SHA256" "$DRIVER_SHA256" "$GFID_REPORT_SHA256"; do
        printf '%s' "$PART" | LC_ALL=C grep -q -E "(^|[^0-9A-Za-z])$h([^0-9A-Za-z]|\$)" \
            || { LOCK_WHY="its part does not name $h whole"; return 1; }
    done
    printf '%s' "$PART" | LC_ALL=C grep -q -F -e "$GFID_REPORT_REL" \
        || { LOCK_WHY="its part does not name $GFID_REPORT_REL"; return 1; }
    return 0  # the lock
}

# ---- 0: the arguments, the tools, the set, the copy; a refusal writes nothing ----
[ "${#NAMES[@]}" = "$N_NAMES" ] && [ "${#CAPS[@]}" = "$N_CAPS" ] \
    || refuse "the names: ${#NAMES[@]} and ${#CAPS[@]}, not $N_NAMES and $N_CAPS"
[[ $CAP_MS =~ ^[1-9][0-9]*$ ]] || refuse "the cap pin is not a positive integer of milliseconds: $CAP_MS"
[ "$#" -eq 4 ] || refuse "four arguments, <copy> <interpreter> <work> <local tmp>; $# given"
COPY=$1
INTERP=$2
WORK=$3
LTMP=$4
for a in "$COPY" "$INTERP" "$WORK" "$LTMP"; do
    plain_path "$a" || refuse "an argument off the grammar (absolute; letters, digits, _ . / -): $a"
done
for t in git shasum cmp grep head tail wc tr mkdir rmdir dirname basename; do
    command -v "$t" > /dev/null 2>&1 || refuse "the tool $t is absent"
done
SET_DIR=$(cd -P -- "$(dirname -- "$0")" && pwd -P) || refuse "this script's folder does not resolve"
MANIFEST=$SET_DIR/chain_manifest_v3.txt
HASHES=$SET_DIR/chain_hashes_v3.txt
[ "$(sha_of "$MANIFEST")" = "$MANIFEST_SHA256" ] \
    || refuse "chain_manifest_v3.txt beside this script is not at its pin"
[ "$(sha_of "$HASHES")" = "$HASHES_SHA256" ] \
    || refuse "chain_hashes_v3.txt beside this script is not at its pin"
read -r H1 R1 < <(head -n 1 -- "$HASHES")
read -r H2 R2 < <(tail -n 1 -- "$HASHES")
[ "$H1" = "$PACKAGE_SHA256" ] && [ "$R1" = "package valence_core/s" ] && [ "$H2" = "$CLOSURE_SHA256" ] \
    && [ "${R2%% *}" = closure ] || refuse "chain_hashes_v3.txt does not carry the pinned package and closure"
[ -f "$INTERP" ] && [ -x "$INTERP" ] || refuse "the interpreter is not an executable file: $INTERP"
[ -d "$COPY" ] && [ ! -L "$COPY" ] || refuse "the copy is not a folder: $COPY"
HEAD_ID=$(git -C "$COPY" rev-parse --verify -q HEAD 2> /dev/null) || refuse "the copy has no HEAD: $COPY"
[ "$HEAD_ID" = "$COMMIT" ] || refuse "the copy's HEAD is $HEAD_ID, not $COMMIT"
BLOB_ID=$(git -C "$COPY" rev-parse --verify -q "HEAD:$DRIVER" 2> /dev/null) \
    || refuse "the copy has no $DRIVER at HEAD"
[ "$BLOB_ID" = "$DRIVER_BLOB" ] || refuse "the copy's $DRIVER at HEAD is blob $BLOB_ID, not $DRIVER_BLOB"
[ "$(sha_of "$COPY/$DRIVER")" = "$DRIVER_SHA256" ] || refuse "the copy's $DRIVER is not at $DRIVER_SHA256"
for p in "$CAMP" "$REPORT"; do
    [ ! -e "$COPY/$p" ] && [ ! -L "$COPY/$p" ] || refuse "the copy holds $p: a start is a fresh campaign"
done
# the copy's HEAD. The copy is sparse, its working tree without data/s/ckpt/ and data/s/reports/, so the loop above
# cannot see a store or a report that HEAD holds there, and neither can the campaign's own resume check, which reads
# the working tree: the campaign's two paths are held absent at HEAD, and v1.0's archive present, a folder and a
# file, as the aside leaves them before v1.1's commit. Each path goes to git on stdin, never in an argv; git's
# answer, the object's type or "missing", is compared here and never printed
head_type() { printf 'HEAD:%s\n' "$1" | git -C "$COPY" cat-file --batch-check='%(objecttype)' 2> /dev/null; }
[ "$(head_type "$CAMP")" = "HEAD:$CAMP missing" ] || refuse "the copy's HEAD holds $CAMP: v1.0's store, aside first"
[ "$(head_type "$REPORT")" = "HEAD:$REPORT missing" ] \
    || refuse "the copy's HEAD holds $REPORT: v1.0's report, aside first"
[ "$(head_type "$ARCH_STORE")" = tree ] || refuse "the copy's HEAD holds no folder $ARCH_STORE: the aside not made"
[ "$(head_type "$ARCH_REPORT")" = blob ] || refuse "the copy's HEAD holds no file $ARCH_REPORT: the aside not made"
copy_clean || refuse "the copy is not clean (status --porcelain --ignored --untracked-files=all): $COPY"
[ -d "$LTMP" ] && [ ! -L "$LTMP" ] || refuse "the local tmp is not a folder: $LTMP"
[ "$(cd -P -- "$LTMP" && pwd -P)" = "$LTMP" ] || refuse "the local tmp does not resolve to itself: $LTMP"
RUN_TMP=$LTMP/s11-tmp-$(basename -- "$WORK")
[ ! -e "$WORK" ] && [ ! -L "$WORK" ] || refuse "the work folder exists: $WORK"
[ ! -e "$RUN_TMP" ] && [ ! -L "$RUN_TMP" ] || refuse "the commands' TMPDIR exists: $RUN_TMP"
[ -d "$(dirname -- "$WORK")" ] || refuse "the work folder's parent is not a folder: $WORK"
mkdir -- "$WORK" 2> /dev/null || refuse "mkdir of the work folder failed: $WORK"
if ! mkdir -- "$RUN_TMP" 2> /dev/null; then
    rmdir -- "$WORK"
    refuse "mkdir of the commands' TMPDIR failed: $RUN_TMP"
fi

say "chain s11 v3: the work folder $WORK, new; the commands' TMPDIR $RUN_TMP, new, on the local disk"
say "== 0 the set and the copy"
say "chain_manifest_v3.txt: sha256 $MANIFEST_SHA256, as pinned"
say "chain_hashes_v3.txt: sha256 $HASHES_SHA256, as pinned; the package $PACKAGE_SHA256, the closure $CLOSURE_SHA256"
say "$(git --version)"
say "the copy: HEAD $HEAD_ID; $DRIVER blob $BLOB_ID, sha256 $DRIVER_SHA256, as pinned; $CAMP and $REPORT" \
    "absent, in it and at HEAD; v1.0's archive at HEAD; clean"
say "RUNPOD_POD_ID: ${RUNPOD_POD_ID-<unset>} (the campaign checks it)"
say "CUBLAS_WORKSPACE_CONFIG before this script: ${CUBLAS_WORKSPACE_CONFIG-<unset>}; exported now as $CUBLAS"
export CUBLAS_WORKSPACE_CONFIG=$CUBLAS
export TMPDIR=$RUN_TMP

PRE=PASS
CAMP_E=not-started
STATE=none
END_H=
REPORT_H=absent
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
    say "== 3 hashes, against the window's (cmp)"
    run_cmd hashes hashes
    if [ "$RC" -eq 0 ] && cmp -s -- "$WORK/hashes.log" "$HASHES"; then
        say "hashes: equal to the window's"
    else
        PRE=STOP  # hashes
        say "STOP in the chain: hashes: exit $RC; its output is not the window's"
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
    say "== 4 the lock: $LOCK_REL in the copy, read by v1.1's part alone (LOCK-s v1.1)"
    if lock_check; then
        say "the lock: sha256 $LOCK_SHA256, as pinned; $LOCK_SAID; the package's, the closure's, the driver's and" \
            "G-FID-s's readable report's sha256s each named whole in the part, and the report's path"
    else
        PRE=STOP  # the lock
        say "STOP in the chain: the lock: $LOCK_WHY"
    fi
fi

# ---- 2: the campaign ----
if [ "$PRE" = PASS ]; then  # 5 the campaign
    say "== 5 the campaign under LOCK-s v1.1: no --out; in the copy, $CAMP/ and $REPORT"
    run_cmd campaign campaign
    CAMP_E=$RC
    N_END=0
    END_LINE=
    while IFS= read -r EL || [ -n "$EL" ]; do
        case $EL in 'CAMPAIGN END '*) N_END=$((N_END + 1)); END_LINE=$EL ;; esac
    done < "$WORK/campaign.log"
    if [ "$N_END" = 1 ] && [[ $END_LINE =~ $END_RE ]]; then
        STATE=${BASH_REMATCH[1]}
        END_H=${BASH_REMATCH[2]}
    fi
    if H=$(sha_of "$COPY/$REPORT"); then REPORT_H=$H; fi
    case "$CAMP_E:$STATE" in
    0:COMPLETE | 3:PAUSE | 5:CAP)
        if [ "$END_H" = "$REPORT_H" ]; then
            say "campaign: its END line, the report at its sha256: $END_LINE"
        else
            say "STOP in the chain: the campaign's END line names $END_H; the report is $REPORT_H"
        fi
        ;;
    *:none)
        say "STOP in the chain: the campaign: exit $CAMP_E; $N_END line(s) beginning 'CAMPAIGN END ', none of" \
            "its form"
        ;;
    *)
        say "STOP in the chain: the campaign: exit $CAMP_E; an END line of its form, end state $STATE, not exit" \
            "${CAMP_E}'s"
        ;;
    esac
fi

# ---- 3: the lists, in every case ----
say "== 6 the lists, each name where it exists, never a listing: the list of record's $N_NAMES, the captures'" \
    "$N_CAPS"
LIST=$WORK/campaign_list.sha256
CAPL=$WORK/captures_list.sha256
: > "$LIST"
: > "$CAPL"
for NAME in "${NAMES[@]}"; do
    if [ -f "$COPY/$NAME" ] && [ ! -L "$COPY/$NAME" ]; then
        if (cd -- "$COPY" && shasum -a 256 -- "$NAME") >> "$LIST"; then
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
    say "the copy at the end, outside $CAMP and $REPORT: clean"
else
    END_CLEAN=0
    say "STOP in the chain: the copy at the end is not clean outside $CAMP and $REPORT"
fi
if rmdir -- "$RUN_TMP" 2> /dev/null; then
    say "the commands' TMPDIR removed, empty"
else
    say "the commands' TMPDIR left as it is: not empty"
fi
CODE=4
if [ "$PRE" = PASS ] && [ "$LIST_BAD" = 0 ] && [ "$CAPS_BAD" = 0 ] && [ "$END_CLEAN" = 1 ] && [ -n "$END_H" ] \
    && [ "$END_H" = "$REPORT_H" ]; then
    case "$CAMP_E:$STATE" in  # the exit
    0:COMPLETE) CODE=0 ;;
    3:PAUSE) CODE=3 ;;
    5:CAP) CODE=5 ;;
    esac
fi
CLEAN_WORD=clean
[ "$END_CLEAN" = 1 ] || CLEAN_WORD='NOT clean'
END="CHAIN s11 v3 END: pre $PRE; campaign $CAMP_E $STATE; report $REPORT_H; list $LIST_K of $N_NAMES;"
END="$END captures $CAPS_K of $N_CAPS; copy $CLEAN_WORD; exit $CODE"
printf '%s\n' "$END" > "$WORK/chain.end"
say "$END"
exit "$CODE"
