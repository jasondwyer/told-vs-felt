#!/usr/bin/env bash
# join_s8_v1.sh -- the join (a) of step 8's chain, launch set v1 (n-build's W3, PI date 2026-12-12; the seat's raw of
# 2026-12-12 on the kit, section 3): on an end state (gtime.end came back, whatever its form: the pod session's
# "gtime.end there"), after the copy-back by copyback.sha256, the wrapper's by-name list in the G-TIME-s raw is
# compared with copyback.sha256 by name and sha256. EQUAL when the two hold the same names, in copyback()'s order,
# each once and at the same sha256; anything else is a STOP to the seat (a refusal too), the copied files held as
# they are, unopened, nothing re-copied. It reads the two files
# it is given, by path, and nothing else: it opens no file the lists name and writes nothing. One line out. It runs
# in the C locale (its ranges are bytes) and refuses a bash older than 4.4 (review v1's finding 13). Neither file may
# hold a NUL byte, and the list's tail line is the raw's last line (review v1's finding 12; n-build's word).
# Usage: bash join_s8_v1.sh <gtime.log> <copyback.sha256>   (the laptop's copies of the two READ files, bash 5)
# Exit: 0 EQUAL; 4 STOP; 2 refused (the bash, the arguments).
set -u
export LC_ALL=C
NAMES='gtime_report.json gtime_summary.json records/A__valence.jsonl records/B__valence.jsonl records/C__none.jsonl
records/D__none.jsonl records/identity.json records/invocations.jsonl records/units.jsonl'
LIST_HEAD='==== BY-NAME LIST s8 v1: begin ===='
LIST_TAIL='==== BY-NAME LIST s8 v1: end ===='
LINE_RE='^([0-9a-f]{64})  ([A-Za-z0-9_./]+)$'

say() { printf '%s\n' "$*"; }
refuse() { say "JOIN s8 v1: REFUSED: $*"; exit 2; }
stop() { say "JOIN s8 v1: STOP: $*"; exit 4; }

if [ "${BASH_VERSINFO[0]}" -lt 4 ] || { [ "${BASH_VERSINFO[0]}" -eq 4 ] && [ "${BASH_VERSINFO[1]}" -lt 4 ]; }; then
    refuse "bash 4.4 or later; this is $BASH_VERSION"
fi
[ "$#" -eq 2 ] || refuse "two arguments, <gtime.log> <copyback.sha256>; $# given"
for f in "$1" "$2"; do
    [ -f "$f" ] && [ ! -L "$f" ] || refuse "not a regular file: $f"
done

# no NUL byte in either file: bash's read drops one, so a NUL would pass the checks below unseen
nul_free() { tr -d '\000' < "$1" | cmp -s - "$1"; }
nul_free "$1" || stop "the G-TIME-s raw holds a NUL byte"
nul_free "$2" || stop "copyback.sha256 holds a NUL byte"
ends_in_newline() { [ ! -s "$1" ] || [ "$(tail -c 1 -- "$1" | wc -l | tr -d ' ')" = 1 ]; }
ends_in_newline "$1" || stop "the G-TIME-s raw's last line has no newline"
ends_in_newline "$2" || stop "copyback.sha256's last line has no newline"

# the block: the lines between the one head line and the one tail line, the head first, nothing after the tail
NH=0
NT=0
INB=0
AFTER=0
BLOCK=()
while IFS= read -r L; do
    if [ "$L" = "$LIST_HEAD" ]; then
        NH=$((NH + 1))
        INB=1
        continue
    fi
    if [ "$L" = "$LIST_TAIL" ]; then
        NT=$((NT + 1))
        [ "$INB" = 1 ] || stop "the list's tail line before its head line"
        INB=0
        continue
    fi
    if [ "$INB" = 1 ]; then BLOCK+=("$L"); elif [ "$NT" -gt 0 ]; then AFTER=$((AFTER + 1)); fi
done < "$1"
[ "$NH" = 1 ] && [ "$NT" = 1 ] || stop "the list's head and tail lines: $NH and $NT, not one each"
[ "$AFTER" = 0 ] || stop "the G-TIME-s raw: $AFTER line(s) after the list's tail line"
CB=()
while IFS= read -r L; do CB+=("$L"); done < "$2"

index_of() {
    local i=0 n
    for n in $NAMES; do
        if [ "$n" = "$1" ]; then printf '%s' "$i"; return 0; fi
        i=$((i + 1))
    done
    return 1
}

held_to_form() {
    # $1 the list's label, the rest its lines: each "<64 hex>  <name>", the name one of copyback()'s nine, the names
    # in copyback()'s order, each once
    local label=$1 last=-1 L i
    shift
    for L in "$@"; do
        [[ $L =~ $LINE_RE ]] || stop "$label: a line off the form: $L"
        i=$(index_of "${BASH_REMATCH[2]}") || stop "$label: a name off copyback()'s nine: ${BASH_REMATCH[2]}"
        [ "$i" -gt "$last" ] || stop "$label: a name twice, or out of copyback()'s order: ${BASH_REMATCH[2]}"
        last=$i
    done
}
held_to_form "the list" "${BLOCK[@]}"
held_to_form "copyback.sha256" "${CB[@]}"
[ "${#CB[@]}" -gt 0 ] || stop "copyback.sha256 names nothing"

digest_in() {
    # $1 a name, the rest a list's lines: the name's sha256 there, or nothing
    local name=$1 L
    shift
    for L in "$@"; do
        if [[ $L =~ $LINE_RE ]] && [ "${BASH_REMATCH[2]}" = "$name" ]; then
            printf '%s' "${BASH_REMATCH[1]}"
            return 0
        fi
    done
    return 0
}

K=0
DIFF=
for n in $NAMES; do
    a=$(digest_in "$n" "${BLOCK[@]}")
    b=$(digest_in "$n" "${CB[@]}")
    if [ -n "$a" ] && [ -n "$b" ]; then
        if [ "$a" = "$b" ]; then K=$((K + 1)); else DIFF="$DIFF; a sha256 differs: $n"; fi
    elif [ -n "$a" ]; then
        DIFF="$DIFF; a name in the list alone: $n"
    elif [ -n "$b" ]; then
        DIFF="$DIFF; a name in copyback.sha256 alone: $n"
    fi
done
[ -z "$DIFF" ] || stop "${DIFF#; }"
# with the checks above passed, the block's lines are copyback.sha256's lines, so this cannot fail: a guard against
# a weakened check (review v1's finding 12; jm17 and jm18 are killed through it)
printf '%s\n' "${BLOCK[@]}" | cmp -s - "$2" || stop "the block and copyback.sha256 are not equal byte for byte"
say "JOIN s8 v1: EQUAL: $K names, each at one sha256 in both lists, the block equal to copyback.sha256 byte for byte"
exit 0
