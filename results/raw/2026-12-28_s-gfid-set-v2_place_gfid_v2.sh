#!/usr/bin/env bash
# place_gfid_v2.sh -- G-FID-s's close, launch set v2 (n-build, PI date 2026-12-28; sitting 2's placement in G-FID-s's
# form): in the close's commit window, the list of record's files placed into the repository from the staging
# folder, each by sha256, before the commit by path that precedes the pod's stop. It works by the list's names alone:
# it lists no folder, opens no file but the list (cp and shasum handle the rest: a copy and a digest), and never
# touches an array. In order, a refusal (exit 2) writing nothing:
#   the arguments; the list at the given sha256, its lines of shasum's form, its names among the set's 62, in C byte
#   order, each once, the three outputs and identity.json among them; the repository at the given HEAD; its
#   .gitattributes in the working tree byte for byte HEAD's and holding the store's -diff line whole (committed at
#   HEAD since sitting 2's set, so no local attribute file stands in for it); its info/attributes empty or absent,
#   and no .gitattributes staged; each target path absent and not ignored (the admits in place: .gitignore committed
#   or in the working tree), and each store file -diff by git check-attr in the working tree's view and in HEAD's
#   (--cached, the index's files alone, no system or global file): the two blind outputs, beside the records, among
#   them; the readable report (the seat's answers on the false pauses, §4) asks for no attribute; the staging folder
#   holding each name at the list's sha256 (shasum -a 256 -c in the staging folder, every line OK);
# then each file copied (cp, never -p) to its path, the two folders made where absent, and its sha256 checked; then
# git add --dry-run over the placed paths, with .gitignore when it differs from HEAD's, listing each once and nothing
# else. A failure after the first copy is a STOP (exit 4) naming the count placed; the window's report takes it up
# (nothing is removed here). It stages nothing and commits nothing: the commit is the window's next call.
# Usage: bash place_gfid_v2.sh <staging> <gfid_record.sha256> <its sha256> <repository> <HEAD>
# Exit: 0 PLACED; 4 STOP; 2 refused.
set -u
export LC_ALL=C
STORE=data/s/ckpt/gfid
OUTD=data/s/gfid
OUTS=("$OUTD/gfid_report.json" "$STORE/gfid_tables.json" "$STORE/gfid_stage.json")    # the END line's order
ATTR_LINE='/data/s/ckpt/** -diff'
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
HEX64='[0-9a-f]{64}'
LINE_RE="^($HEX64)  ([A-Za-z0-9_./]+)\$"

say() { printf '%s\n' "$*"; }
refuse() { say "PLACE gfid v2: REFUSED: $*"; exit 2; }
stop() { say "PLACE gfid v2: STOP: $*"; exit 4; }
sha_of() {
    local h rest
    [ -f "$1" ] && [ ! -L "$1" ] || return 1
    read -r h rest < <(shasum -a 256 -- "$1") || return 1
    [[ $h =~ ^$HEX64$ ]] || return 1
    printf '%s' "$h"
}

if [ "${BASH_VERSINFO[0]}" -lt 4 ] || { [ "${BASH_VERSINFO[0]}" -eq 4 ] && [ "${BASH_VERSINFO[1]}" -lt 4 ]; }; then
    refuse "bash 4.4 or later; this is $BASH_VERSION"
fi
[ "${#NAMES[@]}" = 62 ] || refuse "the names: ${#NAMES[@]}, not 62"
[ "$#" -eq 5 ] || refuse "five arguments, <staging> <gfid_record.sha256> <its sha256> <repository> <HEAD>; $# given"
STAGING=$1
LIST=$2
LIST_SHA=$3
REPO=$4
HEAD_WANT=$5
for t in git shasum cp mkdir cmp tr; do command -v "$t" > /dev/null 2>&1 || refuse "the tool $t is absent"; done
[ -d "$STAGING" ] && [ ! -L "$STAGING" ] || refuse "the staging folder is not a folder: $STAGING"
[ "$(sha_of "$LIST")" = "$LIST_SHA" ] || refuse "the list is not at $LIST_SHA: $LIST"
tr -d '\000' < "$LIST" | cmp -s - "$LIST" || refuse "the list holds a NUL byte"
[ ! -s "$LIST" ] || [ "$(tail -c 1 -- "$LIST" | wc -l | tr -d ' ')" = 1 ] \
    || refuse "the list's last line has no newline"
[ "$(git -C "$REPO" rev-parse --verify -q HEAD 2> /dev/null)" = "$HEAD_WANT" ] \
    || refuse "the repository's HEAD is not $HEAD_WANT: $REPO"
[ "$(git -C "$REPO" rev-parse --show-toplevel 2> /dev/null)" = "$(cd -P -- "$REPO" && pwd -P)" ] \
    || refuse "not the repository's top folder: $REPO"

declare -A at=()
i=0
for n in "${NAMES[@]}"; do at[$n]=$i; i=$((i + 1)); done
P=()
H=()
last=-1
k=0
while IFS= read -r L; do
    k=$((k + 1))
    [[ $L =~ $LINE_RE ]] || refuse "the list's line $k is off the form"
    j=${at[${BASH_REMATCH[2]}]-}
    [ -n "$j" ] || refuse "the list's line $k names a path off the 62"
    [ "$j" -gt "$last" ] || refuse "the list's line $k names a path twice, or out of C byte order"
    last=$j
    H+=("${BASH_REMATCH[1]}")
    P+=("${BASH_REMATCH[2]}")
done < "$LIST"
N=${#P[@]}
[ "$N" -gt 0 ] || refuse "the list names nothing"
for n in "${OUTS[@]}" "$STORE/identity.json"; do  # the three outputs and the identity, written at any end
    case " ${P[*]} " in *" $n "*) ;; *) refuse "the list names no ${n##*/}" ;; esac
done
GA_H=$(git -C "$REPO" rev-parse -q --verify HEAD:.gitattributes 2> /dev/null)
GA_W=$(git -C "$REPO" hash-object --no-filters -- .gitattributes 2> /dev/null)
[ -n "$GA_H" ] && [ "$GA_W" = "$GA_H" ] \
    || refuse ".gitattributes is not as committed at HEAD (the store's -diff line is committed before the placement)"
/usr/bin/grep -q -x -F -e "$ATTR_LINE" -- "$REPO/.gitattributes" 2> /dev/null \
    || refuse "HEAD's .gitattributes does not hold the line '$ATTR_LINE' whole"
GA_I=$(git -C "$REPO" rev-parse --git-path info/attributes 2> /dev/null) || refuse "git rev-parse --git-path failed"
case $GA_I in /*) ;; *) GA_I=$REPO/$GA_I ;; esac
[ ! -s "$GA_I" ] || refuse "the repository's info/attributes is not empty (a local attribute file no clone carries)"
git -C "$REPO" diff --cached --quiet HEAD -- ':(glob)**/.gitattributes' 2> /dev/null
RC=$?  # the staged check's
[ "$RC" != 1 ] || refuse "a .gitattributes is staged (the index's must be HEAD's)"
[ "$RC" = 0 ] || refuse "git diff --cached failed (exit $RC) on the .gitattributes files"
for ((i = 0; i < N; i++)); do  # each target
    [ ! -e "$REPO/${P[$i]}" ] && [ ! -L "$REPO/${P[$i]}" ] || refuse "the target exists: ${P[$i]}"
    git -C "$REPO" check-ignore -q -- "${P[$i]}" 2> /dev/null
    RC=$?
    [ "$RC" != 0 ] || refuse "the target is ignored (the admits?): ${P[$i]}"
    [ "$RC" = 1 ] || refuse "git check-ignore failed (exit $RC) on ${P[$i]}"
    if [[ ${P[$i]} == "$STORE"/* ]]; then  # a store file: -diff by .gitattributes
        [ "$(git -C "$REPO" check-attr diff -- "${P[$i]}" 2> /dev/null)" = "${P[$i]}: diff: unset" ] \
            || refuse "the target would render in a diff (no -diff for it in .gitattributes): ${P[$i]}"
        [ "$(GIT_ATTR_NOSYSTEM=1 git -C "$REPO" -c core.attributesFile=/dev/null check-attr --cached diff \
            -- "${P[$i]}" 2> /dev/null)" = "${P[$i]}: diff: unset" ] \
            || refuse "the target would render in a clone of HEAD (no -diff for it in HEAD's attributes): ${P[$i]}"
    fi
done
LIST_ABS=$(cd -P -- "$(dirname -- "$LIST")" && pwd -P)/$(basename -- "$LIST")
CHK=$( (cd -- "$STAGING" && shasum -a 256 -c -- "$LIST_ABS") 2>&1)
RC=$?  # the staging check's
NOK=$(printf '%s\n' "$CHK" | /usr/bin/grep -c ': OK$')
[ "$RC" = 0 ] && [ "$NOK" = "$N" ] || refuse "the staging folder against the list: exit $RC, $NOK of $N OK"
say "PLACE gfid v2: the list $LIST_SHA, $N names; the staging folder $N of $N OK; each target absent, none ignored," \
    "each store file -diff here and at HEAD"

placed=0
for ((i = 0; i < N; i++)); do  # each copy
    d=$(dirname -- "${P[$i]}")
    [ -d "$REPO/$d" ] || mkdir -p -- "$REPO/$d" || stop "mkdir of $d failed; $placed of $N placed"
    cp -- "$STAGING/${P[$i]}" "$REPO/${P[$i]}" || stop "cp of ${P[$i]} failed; $placed of $N placed"
    [ "$(sha_of "$REPO/${P[$i]}")" = "${H[$i]}" ] || stop "${P[$i]} placed off its sha256; $placed of $N placed"
    placed=$((placed + 1))
done
ADD=("${P[@]}")
if ! git -C "$REPO" diff --quiet HEAD -- .gitignore; then ADD+=(.gitignore); fi
DRY=$(git -C "$REPO" add --dry-run -- "${ADD[@]}" 2>&1)
RC=$?  # the dry run's
GOT=$(printf '%s\n' "$DRY" | sort)
WANT=$(for p in "${ADD[@]}"; do printf "add '%s'\n" "$p"; done | sort)
[ "$RC" = 0 ] && [ "$GOT" = "$WANT" ] \
    || stop "git add --dry-run: exit $RC, not each placed path once; $placed of $N placed"
say "PLACE gfid v2: PLACED $placed of $N files at the list's sha256s; git add --dry-run lists each once" \
    "($([ "${#ADD[@]}" -gt "$N" ] && echo 'with .gitignore' || echo '.gitignore unchanged')), nothing else"
exit 0
