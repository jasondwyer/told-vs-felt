#!/usr/bin/env bash
# place_s11_v3.sh -- the campaign's close, launch set v3 version 4 (n-build, PI date 2026-12-29; version 3's script
# with the staging folder from the environment, its printed lines quiet and its copy resumable): in the close's
# commit window, the list of record's files placed into the repository from the staging folder, each by sha256,
# before the commit by path that precedes the pod's stop (v2:82; v2:132's step 11; LOCK-s v1.0 section 8, kept
# verbatim in v1.1). It works by the list's names alone: it lists no folder, opens no file but the list (cp, shasum
# and mv handle the rest: a copy, a digest and a rename), and never touches an array. The staging folder is the
# environment variable S3_STAGE, never an argument, with no default here. No line it prints holds the staging
# folder's path, the list's, the repository's or a store file's name: a file is named by its line number in the
# list, and the error text of cp, mkdir, mv, shasum and git is silenced, an exit code or a count printed instead.
# In order, a refusal (exit 2) writing nothing:
#   the arguments; S3_STAGE set, absolute, a folder and its own physical path (no link in it, no trailing slash, no
#   . or ..); the list's sha256 of its form and the list at it, its lines of shasum's form, its names among the
#   set's 60, in C byte order, each once, the report and the identity file among them; the repository at the given
#   HEAD; its .gitattributes in the working tree byte for byte HEAD's and holding the store's -diff line whole (set
#   v2's line, committed at 14973bf before sitting 2, so no local attribute file stands in for it; s11 review v1's
#   finding 1); its info/attributes empty or absent, and no .gitattributes staged (s11 review v2's finding 3); each
#   target absent, or a plain file at the list's sha256 (placed by an earlier run: counted, never copied again), and
#   not ignored (the admits in place: .gitignore committed or in the working tree); each target's temporary (its
#   name and .place-tmp, beside it) ignored by name, and absent or a plain file, never beside a placed target; each
#   store file -diff by git check-attr in the working tree's view and in HEAD's (--cached, the index's files alone,
#   no system or global file); no target in the index; the staging folder holding each name at the list's sha256
#   (shasum -a 256 -c in the staging folder, every line OK);
# then each target not yet placed: its folder made where absent, the file copied (cp -f, never -p) to its temporary,
# the temporary's sha256 checked, the temporary moved onto the target (mv -f, a rename within one folder) and the
# target's sha256 checked; so a cut copy never stands under a target's name, and a temporary a cut run left is
# overwritten; then no temporary left; then git add --dry-run over the list's paths, with .gitignore when it differs
# from HEAD's, listing each once and nothing else. A failure after the checks is a STOP (exit 4) naming the line and
# the count placed; nothing is removed here, and a run after a cut one finishes the job. It stages nothing and
# commits nothing: the commit is the window's next call.
# Usage: S3_STAGE=<the staging folder, absolute> bash place_s11_v3.sh <campaign_list.sha256> <its sha256>
#   <repository> <HEAD>
# Exit: 0 PLACED; 4 STOP; 2 refused.
set -u
export LC_ALL=C
CAMP=data/s/ckpt/campaign
REPORT=data/s/reports/campaign.json
ATTR_LINE='/data/s/ckpt/** -diff'
TMP_EXT=.place-tmp
RANDS='00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23'
NAMES=()
for S_ in A__valence B__valence C__none Cs__none D__none Ds__none P_A__valence P_B__valence; do
    NAMES+=("$CAMP/$S_.jsonl")
done
for A_ in R_A R_B; do
    for D_ in $RANDS; do NAMES+=("$CAMP/${A_}__rand_$D_.jsonl"); done
done
NAMES+=("$CAMP/identity.json" "$CAMP/invocations.jsonl" "$CAMP/units.jsonl" "$REPORT")
HEX64='[0-9a-f]{64}'
LINE_RE="^($HEX64)  ([A-Za-z0-9_./]+)\$"

say() { printf '%s\n' "$*"; }
refuse() { say "PLACE s11 v3: REFUSED: $*"; exit 2; }
stop() { say "PLACE s11 v3: STOP: $*"; exit 4; }
sha_of() {
    local h rest
    [ -f "$1" ] && [ ! -L "$1" ] || return 1
    read -r h rest < <(shasum -a 256 -- "$1" 2> /dev/null) || return 1
    [[ $h =~ ^$HEX64$ ]] || return 1
    printf '%s' "$h"
}

if [ "${BASH_VERSINFO[0]}" -lt 4 ] || { [ "${BASH_VERSINFO[0]}" -eq 4 ] && [ "${BASH_VERSINFO[1]}" -lt 4 ]; }; then
    refuse "bash 4.4 or later; this is $BASH_VERSION"
fi
[ "${#NAMES[@]}" = 60 ] || refuse "the names: ${#NAMES[@]}, not 60"
[ "$#" -eq 4 ] || refuse "four arguments, <campaign_list.sha256> <its sha256> <repository> <HEAD>; $# given"
LIST=$1
LIST_SHA=$2
REPO=$3
HEAD_WANT=$4
for t in git shasum cp mv mkdir cmp tr; do command -v "$t" > /dev/null 2>&1 || refuse "the tool $t is absent"; done
[ -n "${S3_STAGE-}" ] || refuse "S3_STAGE is unset or empty (the staging folder, an absolute path)"
case $S3_STAGE in /*) ;; *) refuse "S3_STAGE is not an absolute path" ;; esac
[ -d "$S3_STAGE" ] || refuse "S3_STAGE is not a folder"
[ "$(cd -P -- "$S3_STAGE" 2> /dev/null && pwd -P)" = "$S3_STAGE" ] \
    || refuse "S3_STAGE does not resolve to itself (cd -P fails, or a link in it, a trailing slash, . or ..)"
STAGING=$S3_STAGE
[[ $LIST_SHA =~ ^$HEX64$ ]] || refuse "the list's sha256 is not sixty-four lowercase hex"
[ "$(sha_of "$LIST")" = "$LIST_SHA" ] || refuse "the list is not at $LIST_SHA"
{ tr -d '\000' < "$LIST" | cmp -s - "$LIST"; } 2> /dev/null || refuse "the list holds a NUL byte"
[ ! -s "$LIST" ] || [ "$(tail -c 1 -- "$LIST" 2> /dev/null | wc -l | tr -d ' ')" = 1 ] \
    || refuse "the list's last line has no newline"
[ "$(git -C "$REPO" rev-parse --verify -q HEAD 2> /dev/null)" = "$HEAD_WANT" ] \
    || refuse "the repository's HEAD is not $HEAD_WANT"
[ "$(git -C "$REPO" rev-parse --show-toplevel 2> /dev/null)" = "$(cd -P -- "$REPO" 2> /dev/null && pwd -P)" ] \
    || refuse "not the repository's top folder"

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
    [ -n "$j" ] || refuse "the list's line $k names a path off the 60"
    [ "$j" -gt "$last" ] || refuse "the list's line $k names a path twice, or out of C byte order"
    last=$j
    H+=("${BASH_REMATCH[1]}")
    P+=("${BASH_REMATCH[2]}")
done < "$LIST"
N=${#P[@]}
[ "$N" -gt 0 ] || refuse "the list names nothing"
case " ${P[*]} " in *" $REPORT "*) ;; *) refuse "the list does not name the report (the 60's last name)" ;; esac
case " ${P[*]} " in
*" $CAMP/identity.json "*) ;;
*) refuse "the list does not name the identity file (the 60's 57th name)" ;;
esac
GA_H=$(git -C "$REPO" rev-parse -q --verify HEAD:.gitattributes 2> /dev/null)
GA_W=$(git -C "$REPO" hash-object --no-filters -- .gitattributes 2> /dev/null)
[ -n "$GA_H" ] && [ "$GA_W" = "$GA_H" ] \
    || refuse ".gitattributes is not as committed at HEAD (the store's -diff line is committed before the placement)"
/usr/bin/grep -q -x -F -e "$ATTR_LINE" -- "$REPO/.gitattributes" 2> /dev/null \
    || refuse "HEAD's .gitattributes does not hold the store's -diff line whole"
GA_I=$(git -C "$REPO" rev-parse --git-path info/attributes 2> /dev/null) || refuse "git rev-parse --git-path failed"
case $GA_I in /*) ;; *) GA_I=$REPO/$GA_I ;; esac
[ ! -s "$GA_I" ] || refuse "the repository's info/attributes is not empty (a local attribute file no clone carries)"
git -C "$REPO" diff --cached --quiet HEAD -- ':(glob)**/.gitattributes' 2> /dev/null
RC=$?  # the staged check's
[ "$RC" != 1 ] || refuse "a .gitattributes is staged (the index's must be HEAD's)"
[ "$RC" = 0 ] || refuse "git diff --cached failed (exit $RC) on the .gitattributes files"
DONE=()
already=0
for ((i = 0; i < N; i++)); do  # each target
    k=$((i + 1))
    T=$REPO/${P[$i]}
    if [ -e "$T" ] || [ -L "$T" ]; then  # placed by an earlier run, or a refusal
        [ "$(sha_of "$T")" = "${H[$i]}" ] || refuse "line $k: the target stands, not a plain file at its sha256"
        DONE[$i]=1
        already=$((already + 1))
    fi
    git -C "$REPO" check-ignore -q -- "${P[$i]}" 2> /dev/null
    RC=$?
    [ "$RC" != 0 ] || refuse "line $k: the target is ignored (the admits?)"
    [ "$RC" = 1 ] || refuse "line $k: git check-ignore failed (exit $RC)"
    git -C "$REPO" check-ignore -q -- "${P[$i]}$TMP_EXT" 2> /dev/null
    RC=$?
    [ "$RC" = 0 ] || refuse "line $k: its temporary's name is not ignored (git check-ignore exit $RC)"
    if [ -e "$T$TMP_EXT" ] || [ -L "$T$TMP_EXT" ]; then  # left by a cut run
        [ -z "${DONE[$i]-}" ] || refuse "line $k: the target is placed and a temporary stands beside it"
        [ -f "$T$TMP_EXT" ] && [ ! -L "$T$TMP_EXT" ] || refuse "line $k: its temporary stands, not a plain file"
    fi
    if [[ ${P[$i]} == "$CAMP"/* ]]; then  # a store file: -diff by .gitattributes
        [ "$(git -C "$REPO" check-attr diff -- "${P[$i]}" 2> /dev/null)" = "${P[$i]}: diff: unset" ] \
            || refuse "line $k: the target would render in a diff (no -diff for it in .gitattributes)"
        [ "$(GIT_ATTR_NOSYSTEM=1 git -C "$REPO" -c core.attributesFile=/dev/null check-attr --cached diff \
            -- "${P[$i]}" 2> /dev/null)" = "${P[$i]}: diff: unset" ] \
            || refuse "line $k: the target would render in a clone of HEAD (no -diff for it in HEAD's attributes)"
    fi
done
TRK=$(git -C "$REPO" ls-files -- "${P[@]}" 2> /dev/null)
RC=$?  # the index check's
[ "$RC" = 0 ] || refuse "git ls-files failed (exit $RC) on the list's paths"
[ -z "$TRK" ] || refuse "a target is in the index (staged, or committed at HEAD): the commit follows the placement"
LIST_ABS=$(cd -P -- "$(dirname -- "$LIST")" 2> /dev/null && pwd -P)/$(basename -- "$LIST")
CHK=$( (cd -- "$STAGING" && shasum -a 256 -c -- "$LIST_ABS") 2>&1)
RC=$?  # the staging check's
NOK=$(printf '%s\n' "$CHK" | /usr/bin/grep -c ': OK$')
[ "$RC" = 0 ] && [ "$NOK" = "$N" ] || refuse "the staging folder against the list: exit $RC, $NOK of $N OK"
say "PLACE s11 v3: the list $LIST_SHA, $N names; the staging folder $N of $N OK; each target absent or at its" \
    "sha256 ($already so), none ignored, none in the index; each temporary's name ignored; each store file -diff" \
    "here and at HEAD"

placed=$already
for ((i = 0; i < N; i++)); do  # each copy not yet placed
    [ -z "${DONE[$i]-}" ] || continue
    k=$((i + 1))  # its line in the list
    T=$REPO/${P[$i]}
    d=$(dirname -- "${P[$i]}")
    if [ ! -d "$REPO/$d" ]; then
        mkdir -p -- "$REPO/$d" 2> /dev/null
        RC=$?
        [ "$RC" = 0 ] || stop "line $k: mkdir of its folder failed (exit $RC); $placed of $N placed"
    fi
    cp -f -- "$STAGING/${P[$i]}" "$T$TMP_EXT" 2> /dev/null
    RC=$?
    [ "$RC" = 0 ] || stop "line $k: cp to its temporary failed (exit $RC); $placed of $N placed"
    [ "$(sha_of "$T$TMP_EXT")" = "${H[$i]}" ] || stop "line $k: its temporary is off its sha256; $placed of $N placed"
    mv -f -- "$T$TMP_EXT" "$T" 2> /dev/null
    RC=$?
    [ "$RC" = 0 ] || stop "line $k: mv onto the target failed (exit $RC); $placed of $N placed"
    [ "$(sha_of "$T")" = "${H[$i]}" ] \
        || stop "line $k: the target is off its sha256 after the move; $placed of $N placed"
    placed=$((placed + 1))
done
for ((i = 0; i < N; i++)); do  # no temporary left
    [ ! -e "$REPO/${P[$i]}$TMP_EXT" ] && [ ! -L "$REPO/${P[$i]}$TMP_EXT" ] \
        || stop "line $((i + 1)): its temporary is left; $placed of $N placed"
done
ADD=("${P[@]}")
if ! git -C "$REPO" diff --quiet HEAD -- .gitignore 2> /dev/null; then ADD+=(.gitignore); fi
DRY=$(git -C "$REPO" add --dry-run -- "${ADD[@]}" 2>&1)
RC=$?  # the dry run's
GOT=$(printf '%s\n' "$DRY" | sort)
WANT=$(for p in "${ADD[@]}"; do printf "add '%s'\n" "$p"; done | sort)
[ "$RC" = 0 ] && [ "$GOT" = "$WANT" ] \
    || stop "git add --dry-run: exit $RC, not each placed path once; $placed of $N placed"
say "PLACE s11 v3: PLACED $placed of $N files at the list's sha256s ($already before, $((placed - already)) now);" \
    "git add --dry-run lists each once" \
    "($([ "${#ADD[@]}" -gt "$N" ] && echo 'with .gitignore' || echo '.gitignore unchanged')), nothing else"
exit 0
