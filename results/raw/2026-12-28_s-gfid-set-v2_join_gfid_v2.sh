#!/usr/bin/env bash
# join_gfid_v2.sh -- the join of G-FID-s's chain, launch set v2 (n-build, PI date 2026-12-28; sitting 2's join in
# G-FID-s's form): on the laptop, after the copy-back and after the screen of gfid.log and gfid.err counted 0, the
# wrapper's list of record and its end line are held to the stage's own lines. The stage writes no copy-back list,
# so the driver's own digests are its two printed lines: the END line's three outputs' sha256s (and the list that
# ran) and the IDENTITY line's identity sha256, which is identity.json's (scripts/s_sessions.py, run_gfid). EQUAL
# when:
#   gfid.log holds exactly one IDENTITY line of the stage's form (the list spread, the stage's cap 6000000 ms) and
#   exactly one END line of its form (the list spread), the two naming the list at the same sha256;
#   the list of record holds lines of shasum's form, its names among the 62, in C byte order, each once; at COMPLETE
#   all 62; its three outputs' lines at the END line's sha256s and its identity.json line at the IDENTITY line's;
#   the captures' list holds the 775 names in C byte order, each once (the store makes every array when it opens, so
#   an END line means all 775);
#   chain.end is one line of its form: pre PASS; the stage's exit and state 0 COMPLETE, 3 PAUSE or 5 CAP, its state
#   the END line's; its list spread; its three outputs the END line's sha256s; the two counts the lists'; the copy
#   clean; the chain's exit the stage's.
# The list's pins are the wrapper's (its exit 0, 3 or 5 says it held the END line's list to them) and the driver's;
# the join holds the lines to each other. Anything else is a STOP to the seat (a refusal too), the copied files held
# as they are, unopened, nothing re-copied. With no END line in gfid.log there is no join: the list is the only list
# (sitting 2's rule); the join says so and exits 4. It reads the four files it is given, by path, and nothing else:
# it opens no file the lists name, prints no line of gfid.log (a line off its form is named by its count, never
# shown) and writes nothing. One line out. It runs in the C locale (its ranges are bytes) and refuses a bash older
# than 4.4. No file may hold a NUL byte; each ends in a newline.
# Usage: bash join_gfid_v2.sh <gfid.log> <gfid_record.sha256> <captures_list.sha256> <chain.end>
#   (the laptop's copies of the four READ files, bash 5)
# Exit: 0 EQUAL; 4 STOP; 2 refused (the bash, the arguments).
set -u
export LC_ALL=C
STORE=data/s/ckpt/gfid
OUTD=data/s/gfid
OUTS=("$OUTD/gfid_report.json" "$STORE/gfid_tables.json" "$STORE/gfid_stage.json")    # the END line's order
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
CAPS=()
for S_ in A__valence $(for D_ in $RANDS; do printf 'R_A__rand_%s ' "$D_"; done); do
    for ((L_ = 33; L_ <= 63; L_++)); do CAPS+=("$STORE/$S_.L$L_.npy"); done
done
HEX64='[0-9a-f]{64}'
LINE_RE="^($HEX64)  ([A-Za-z0-9_./]+)\$"
IDENT_RE="^IDENTITY gfid ($HEX64): list (spread) ($HEX64); cap 6000000 ms; [1-9][0-9]* units; [1-9][0-9]*"
IDENT_RE="$IDENT_RE non-shard files at the manifest's sha256s\$"
END_RE="^G-FID-s END (COMPLETE|PAUSE|CAP) list (spread) ($HEX64) gfid_report\\.json ($HEX64)"
END_RE="$END_RE gfid_tables\\.json ($HEX64) gfid_stage\\.json ($HEX64)\$"
CEND_RE="^CHAIN gfid v2 END: pre PASS; gfid ([035]) (COMPLETE|PAUSE|CAP); list (spread); report ($HEX64);"
CEND_RE="$CEND_RE tables ($HEX64); stage ($HEX64); record ([0-9]+) of 62; captures ([0-9]+) of 775;"
CEND_RE="$CEND_RE copy clean; exit ([035])\$"

say() { printf '%s\n' "$*"; }
refuse() { say "JOIN gfid v2: REFUSED: $*"; exit 2; }
stop() { say "JOIN gfid v2: STOP: $*"; exit 4; }

if [ "${BASH_VERSINFO[0]}" -lt 4 ] || { [ "${BASH_VERSINFO[0]}" -eq 4 ] && [ "${BASH_VERSINFO[1]}" -lt 4 ]; }; then
    refuse "bash 4.4 or later; this is $BASH_VERSION"
fi
[ "${#NAMES[@]}" = 62 ] && [ "${#CAPS[@]}" = 775 ] || refuse "the names: ${#NAMES[@]} and ${#CAPS[@]}, not 62 and 775"
[ "$#" -eq 4 ] || refuse "four arguments, <gfid.log> <gfid_record.sha256> <captures_list.sha256> <chain.end>;" \
    "$# given"
for f in "$1" "$2" "$3" "$4"; do
    [ -f "$f" ] && [ ! -L "$f" ] || refuse "not a regular file: $f"
done

# no NUL byte in any file: bash's read drops one, so a NUL would pass the checks below unseen; each ends in a newline
nul_free() { tr -d '\000' < "$1" | cmp -s - "$1"; }
ends_in_newline() { [ ! -s "$1" ] || [ "$(tail -c 1 -- "$1" | wc -l | tr -d ' ')" = 1 ]; }
for f in "$1" "$2" "$3" "$4"; do  # the bytes
    nul_free "$f" || stop "$(basename -- "$f") holds a NUL byte"
    ends_in_newline "$f" || stop "$(basename -- "$f")'s last line has no newline"
done

# gfid.log: its IDENTITY and END lines, counted; no line of it is ever printed
NI=0
NE=0
IDENT_H=
IDENT_LS=
END_S=
END_L=
END_LS=
END_H=()
while IFS= read -r L; do
    case $L in
    'IDENTITY gfid '*)
        NI=$((NI + 1))
        if [[ $L =~ $IDENT_RE ]]; then
            IDENT_H=${BASH_REMATCH[1]}; IDENT_LS=${BASH_REMATCH[3]}
        else
            IDENT_H=
        fi
        ;;
    'G-FID-s END '*)
        NE=$((NE + 1))
        if [[ $L =~ $END_RE ]]; then
            END_S=${BASH_REMATCH[1]}; END_L=${BASH_REMATCH[2]}; END_LS=${BASH_REMATCH[3]}
            END_H=("${BASH_REMATCH[4]}" "${BASH_REMATCH[5]}" "${BASH_REMATCH[6]}")    # OUTS' order
        else
            END_S=
        fi
        ;;
    esac
done < "$1"
[ "$NE" -gt 0 ] || stop "gfid.log holds no END line: no join (the list is the only list)"
[ "$NE" = 1 ] || stop "gfid.log holds $NE lines beginning 'G-FID-s END ', not one"
[ -n "$END_S" ] || stop "gfid.log's END line is off its form"
[ "$NI" = 1 ] || stop "gfid.log holds $NI lines beginning 'IDENTITY gfid ', not one"
[ -n "$IDENT_H" ] || stop "gfid.log's IDENTITY line is off its form (the list, the cap 6000000 ms)"
[ "$IDENT_LS" = "$END_LS" ] || stop "gfid.log's IDENTITY line names the list at another sha256 than its END line"

held_to_form() {
    # $1 a label, $2 the file, the rest the allowed names in order: each line "<64 hex>  <name>", the name among
    # them, in their order, each once. Sets HELD to the count; a line off the form is named by its number alone
    local label=$1 file=$2 last=-1 n=0 i L
    shift 2
    local -A at=()
    i=0
    for L in "$@"; do at[$L]=$i; i=$((i + 1)); done
    while IFS= read -r L; do  # the list's lines
        n=$((n + 1))
        [[ $L =~ $LINE_RE ]] || stop "$label: line $n is off the form"
        i=${at[${BASH_REMATCH[2]}]-}
        [ -n "$i" ] || stop "$label: line $n names a path off its names"
        [ "$i" -gt "$last" ] || stop "$label: line $n names a path twice, or out of C byte order"
        last=$i
    done < "$file"
    HELD=$n
}
held_to_form "gfid_record.sha256" "$2" "${NAMES[@]}"
K=$HELD
held_to_form "captures_list.sha256" "$3" "${CAPS[@]}"
M=$HELD

digest_in() {
    # $1 a name, $2 a list file: the name's sha256 there, or nothing
    local L
    while IFS= read -r L; do  # the name's line
        if [[ $L =~ $LINE_RE ]] && [ "${BASH_REMATCH[2]}" = "$1" ]; then
            printf '%s' "${BASH_REMATCH[1]}"
            return 0
        fi
    done < "$2"
    return 0
}
DIFF=
for i in 0 1 2; do  # the three outputs
    OH=$(digest_in "${OUTS[$i]}" "$2")
    if [ -z "$OH" ]; then
        DIFF="$DIFF; the list names no ${OUTS[$i]##*/}"
    elif [ "$OH" != "${END_H[$i]}" ]; then
        DIFF="$DIFF; the list's ${OUTS[$i]##*/} sha256 is not the END line's"
    fi
done
IH=$(digest_in "$STORE/identity.json" "$2")
[ -n "$IH" ] || DIFF="$DIFF; the list names no identity.json"
[ -z "$IH" ] || [ "$IH" = "$IDENT_H" ] || DIFF="$DIFF; the list's identity.json sha256 is not the IDENTITY line's"
[ "$END_S" != COMPLETE ] || [ "$K" = 62 ] || DIFF="$DIFF; COMPLETE with $K of the 62 names"
[ "$M" = 775 ] || DIFF="$DIFF; the captures' list holds $M names, not 775"

# chain.end: one line of its form, agreeing with the rest
NC=0
CL=
while IFS= read -r L; do NC=$((NC + 1)); CL=$L; done < "$4"
[ "$NC" = 1 ] || DIFF="$DIFF; chain.end holds $NC lines, not one"
if [ "$NC" = 1 ]; then
    if [[ $CL =~ $CEND_RE ]]; then
        CE=${BASH_REMATCH[1]}
        CS=${BASH_REMATCH[2]}
        CH=("${BASH_REMATCH[4]}" "${BASH_REMATCH[5]}" "${BASH_REMATCH[6]}")
        CK=${BASH_REMATCH[7]}
        CM=${BASH_REMATCH[8]}
        CX=${BASH_REMATCH[9]}
        case "$CE:$CS" in
        0:COMPLETE | 3:PAUSE | 5:CAP) ;;
        *) DIFF="$DIFF; chain.end's exit $CE with state $CS" ;;
        esac
        [ "$CS" = "$END_S" ] || DIFF="$DIFF; chain.end's state is not the END line's"
        for i in 0 1 2; do
            [ "${CH[$i]}" = "${END_H[$i]}" ] || DIFF="$DIFF; chain.end's ${OUTS[$i]##*/} is not the END line's sha256"
        done
        [ "$CK" = "$K" ] || DIFF="$DIFF; chain.end's record count $CK, the list's $K"
        [ "$CM" = "$M" ] || DIFF="$DIFF; chain.end's captures count $CM, the captures' list's $M"
        [ "$CX" = "$CE" ] || DIFF="$DIFF; chain.end's exit $CX is not the stage's $CE"
    else
        DIFF="$DIFF; chain.end is off its form (pre PASS, a final or PAUSE state, the three outputs, the copy"
        DIFF="$DIFF clean, exit 0, 3 or 5)"
    fi
fi
[ -z "$DIFF" ] || stop "${DIFF#; }"
say "JOIN gfid v2: EQUAL: $END_S, list $END_L; the three outputs and identity.json at the stage's own sha256s; $K" \
    "of the 62 names and 775 captures, each once, in C byte order; chain.end agrees"
exit 0
