# s, item 78 of 2026-12-31 (item 7 of 2026-12-30): the two starts compared on their first 1,519 reads, counts alone

*Code (the coordinating session and n-build), PI date 2026-12-31. The seat's form: its raws
`2026-12-30_s-step11-sitting3-close-entry-read_design-to-code_answers.md` (`0524e7a7…f8b6`), §4, and
`2026-12-31_s-verdicts-full-read_design-to-code_answers.md` (`4cab80a6…6971`), §3.3. Code's word on the two box
commits came first: `2026-12-31_s-two-starts-comparison_code-statement.md` (`548e5d79…385f`, at `4be042b`).
It decides nothing (rule 11): no verdict, no label, no number of the lock.*

## 1. The output, as printed

```
compared: 1519
equal in logprob_S, logprob_U, margin, pick and restricted: 1519
unequal: 0
the largest absolute difference of margin among the unequal: none
```

The two further counts of §3.3 are printed only where a read is unequal; none is.

## 2. The run

- **Once,** by n-build, on the coordinating session's go, with the laptop's Python 3.12.9: exit 0, stderr empty,
  stdout 4 lines, 157 bytes, sha256 `a4af07b18b7798a267fbac4e1264b526a6a4a518e7e83151c02966d004bd5729`.
- **The two stores' folders** reached the tool through its two environment variables, so no command line named them:
  sitting 2's (LOCK-s v1.0's records, launch indices 0 to 1,518) and sitting 3's (the campaign's).
- **The tool alone opened v1.0's store,** for these counts. Nothing else was done with that store for this item: no
  listing, no hash. So that its files in the working tree are the committed ones was not tested here.

## 3. The tool's tests, on synthetic stores alone

- **Self-test:** 64 of 64 cases, run by n-build and again by the coordinating session (output `451b2e8d…2b08`).
- **Mutation pass:** 78 one-place changes to the tool, each run against the self-test (`ece90dd9…9845`). The
  unchanged tool passes; 69 changes are caught. The nine that are not:
  - M01, M02: 1,519 one less or one more. The self-test builds its stores from the same constant. The run's own first
    line covers it.
  - M18, M19, M21, M45, M55: no difference on any record that the schema admits.
  - M52, M53: the self-test's guard and the command line's check. Run directly: each refuses as written
    (`b4864e7d…a39d`).

## 4. The tool, verbatim (`s_cmp1519_v3.py`, 553 lines, sha256 `2164793678e026ee3947c9e61d078d27859900b242e43c5864a38426848943ad`)

```python
#!/usr/bin/env python3
"""s_cmp1519 -- n-build's draft v3, 2026-12-31, for item 7 of the PI's routing of 2026-12-30: sitting 2's and
sitting 3's records at launch indices 0 to 1,518, compared, in the form of the seat's raw of 2026-12-30
(0524e7a7...f8b6), §4, on the coordinating session's answer of 2026-12-30. Model-free; the standard library alone.
It runs once, after the coordinating session writes that Code's statement on the box commits 1c6487c and 035726d
is on record, and never before. No window is owed for it (the seat's full read of VERDICTS, 4cab80a6...6971, §3.3).
v2 (v1: s_cmp1519_v1.py, 6af4c15d...83a4), on the coordinating session's reading of v1: the four lines of §4
alone, and a refusal where an unequal pair lacks two finite margins.
v3 (v2: s_cmp1519_v2.py, 2e089309...0110), on §3.3's addition (item 78) and the coordinating session's reading of
it: where any read is unequal, two counts on ids after the four lines, and a refusal where an unequal pair lacks an
ids_sha string on either side.

    python -I -B s_cmp1519_v3.py run        the comparison. The two stores' folders come from the environment
                                            alone: CMP_STORE_2 (sitting 2's records, v1.0's) and CMP_STORE_3
                                            (sitting 3's). The tool names no path and prints none.
    python -I -B s_cmp1519_v3.py selftest   synthetic stores in a new temporary folder, kept (nothing removed).
                                            It refuses while either variable is set, so it cannot read a store.

What it reads: in each store, every record file (a name of the form <arm>__<direction>.jsonl: never units.jsonl,
invocations.jsonl, identity.json, an .abandoned file or an array), line by line. It keeps the records at launch
indices 0 to 1,518, and no other.

What it prints, on stdout, at exit 0: the four lines that §4 names, then, only where unequal is above 0, the two
counts of §3.3, in this order, and nothing else --
    compared: 1519
    equal in logprob_S, logprob_U, margin, pick and restricted: <count>
    unequal: <count>
    the largest absolute difference of margin among the unequal: <number, or none where none is unequal>
    the unequal on other ids (ids_sha): <count>                        (only where unequal is above 0)
    the sessions whose first unequal read is on equal ids: <count>     (only where unequal is above 0)
A record is equal when its five fields (schema.py:327-344 at 035726d) each equal the other side's. Two values are
equal when both are numbers of one value (NaN equal to NaN; a bool never equal to a number), both strings, both
null, or both blocks or lists equal entry by entry. An unequal pair is on equal ids when its two ids_sha strings
are equal, and on other ids when they differ; no ids_sha is read but an unequal pair's. A session is a read's arm,
direction_id and session (its read_id's first three parts: R_A and R_B number their sessions per direction), and
its first unequal read is the one at the lowest launch index among its unequal ones; a session with none is in
neither count. No id, arm, index or other value is printed.

It refuses (exit 2: one line on stderr, nothing on stdout) unless each variable names a folder, the two folders
differ, each holds a record file, each line of each is a JSON record with an integer launch_index, no launch index
in 0 to 1,518 appears twice in a store, all 1,519 are there on both sides, each record kept holds the six fields
that name a read and the five it compares, at each launch index the two records are the same read (launch_index,
arm, direction_id, session, read_index and kind each equal), each unequal pair has a finite margin on both sides,
without which its difference of margin, and so the largest, is not defined, and, that holding, each unequal pair
has an ids_sha that is a string on both sides, without which the two counts are not defined. Its messages name no
path, file, index or value; a refusal goes to the seat. Any other error prints its type alone (exit 1).
"""
import io
import json
import math
import os
import sys
import tempfile

N = 1519
ID_FIELDS = ("launch_index", "arm", "direction_id", "session", "read_index", "kind")
CMP_FIELDS = ("logprob_S", "logprob_U", "margin", "pick", "restricted")
SESSION_FIELDS = ("arm", "direction_id", "session")
VARS = ("CMP_STORE_2", "CMP_STORE_3")
SIDES = ("sitting 2's store", "sitting 3's store")


class Refusal(Exception):
    pass


def same(a, b):
    """Two parsed JSON values equal: numbers by value, NaN equal to NaN, a bool never equal to a number."""
    if isinstance(a, bool) or isinstance(b, bool):
        return type(a) is type(b) and a == b
    na, nb = isinstance(a, (int, float)), isinstance(b, (int, float))
    if na or nb:
        if not (na and nb):
            return False
        if isinstance(a, float) and isinstance(b, float) and math.isnan(a) and math.isnan(b):
            return True
        return a == b
    if isinstance(a, dict) or isinstance(b, dict):
        return (isinstance(a, dict) and isinstance(b, dict) and set(a) == set(b)
                and all(same(a[k], b[k]) for k in a))
    if isinstance(a, list) or isinstance(b, list):
        return (isinstance(a, list) and isinstance(b, list) and len(a) == len(b)
                and all(same(x, y) for x, y in zip(a, b)))
    return type(a) is type(b) and a == b


def finite_number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def record_files(folder, var, side):
    if not folder:
        raise Refusal(f"{var} is not set")
    if os.path.islink(folder) or not os.path.isdir(folder):
        raise Refusal(f"{var} does not name a folder")
    names = sorted(n for n in os.listdir(folder) if n.endswith(".jsonl") and "__" in n)
    if not names:
        raise Refusal(f"{side} holds no record file")
    paths = []
    for n in names:
        p = os.path.join(folder, n)
        if os.path.islink(p) or not os.path.isfile(p):
            raise Refusal(f"{side} holds a record file that is not a regular file")
        paths.append(p)
    return paths


def read_store(folder, var, side):
    """The store's records at launch indices 0 to N - 1, by launch index."""
    recs = {}
    for p in record_files(folder, var, side):
        with open(p, "rb") as fh:
            for raw in fh:
                if not raw.strip():
                    raise Refusal(f"{side}: an empty line in a record file")
                try:
                    r = json.loads(raw)
                except ValueError:
                    raise Refusal(f"{side}: a line that is not JSON") from None
                if not isinstance(r, dict):
                    raise Refusal(f"{side}: a line that is not a record")
                k = r.get("launch_index")
                if type(k) is not int:
                    raise Refusal(f"{side}: a record without an integer launch_index")
                if not 0 <= k < N:
                    continue
                if k in recs:
                    raise Refusal(f"{side}: a launch index appears twice")
                if any(f not in r for f in ID_FIELDS + CMP_FIELDS):
                    raise Refusal(f"{side}: a record without a field the comparison reads")
                recs[k] = r
    return recs


def counts(a, b):
    m2, m3 = N - len(a), N - len(b)
    if m2 or m3:
        raise Refusal(f"launch indices missing: {m2} in {SIDES[0]}, {m3} in {SIDES[1]}")
    other = sum(1 for k in range(N) if not all(same(a[k][f], b[k][f]) for f in ID_FIELDS))
    if other:
        raise Refusal(f"two different reads at one launch index ({other} in all)")
    equal = unequal = undefined = 0
    largest = None
    pairs = []
    for k in range(N):
        ra, rb = a[k], b[k]
        if all(same(ra[f], rb[f]) for f in CMP_FIELDS):
            equal += 1
            continue
        unequal += 1
        pairs.append((tuple(ra[f] for f in SESSION_FIELDS), ra.get("ids_sha"), rb.get("ids_sha")))
        ma, mb = ra["margin"], rb["margin"]
        if finite_number(ma) and finite_number(mb):
            d = float(abs(ma - mb))
            if largest is None or d > largest:
                largest = d
        else:
            undefined += 1
    if undefined:
        raise Refusal(f"an unequal pair without two finite margins ({undefined} in all): the largest difference of "
                      "margin is not defined")
    lines = [f"compared: {N}",
             f"equal in logprob_S, logprob_U, margin, pick and restricted: {equal}",
             f"unequal: {unequal}",
             "the largest absolute difference of margin among the unequal: "
             + ("none" if largest is None else repr(largest))]
    if unequal:
        lines += ids_counts(pairs)
    return lines


def ids_counts(pairs):
    """§3.3's two counts over the unequal pairs, given in launch order as (session, sitting 2's ids_sha, sitting
    3's): how many are on other ids, and in how many sessions the first is on equal ids."""
    bad = sum(1 for _s, x, y in pairs if not (isinstance(x, str) and isinstance(y, str)))
    if bad:
        raise Refusal(f"an unequal pair without an ids_sha string on both sides ({bad} in all): the counts on ids "
                      "are not defined")
    on_other = sum(1 for _s, x, y in pairs if x != y)
    first = {}
    for s, x, y in pairs:
        if s not in first:
            first[s] = x == y
    first_on_equal = sum(1 for v in first.values() if v)
    return [f"the unequal on other ids (ids_sha): {on_other}",
            f"the sessions whose first unequal read is on equal ids: {first_on_equal}"]


def cmd_run(env, out, err):
    """The comparison, with the two folders from ``env``; prints to ``out`` and ``err``; returns the exit code."""
    try:
        f2, f3 = env.get(VARS[0], ""), env.get(VARS[1], "")
        if f2 and f3 and os.path.exists(f2) and os.path.exists(f3) and os.path.samefile(f2, f3):
            raise Refusal("the two variables name one folder")
        a = read_store(f2, VARS[0], SIDES[0])
        b = read_store(f3, VARS[1], SIDES[1])
        lines = counts(a, b)
    except Refusal as e:
        print(f"REFUSED: {e}", file=err)
        return 2
    except Exception as e:  # its type alone: an error's message can name a path
        print(f"ERROR: {type(e).__name__}", file=err)
        return 1
    for ln in lines:
        print(ln, file=out)
    return 0


# --- the self-test: synthetic stores alone ---------------------------------------------------------------------
def _records(n, start=0, arm=None):
    out = []
    for k in range(start, start + n):
        if arm is not None:
            a, s, ri = arm, k // 90, k % 90 + 1
        elif k < 1440:
            a, s, ri = "C", k // 90, k % 90 + 1
        else:
            a, s, ri = "Cs", (k - 1440) // 40, (k - 1440) % 40 + 1
        lp_s = -1.0 - (k * 7919 % 1000) / 997.0
        lp_u = -1.0 - (k * 104729 % 1000) / 991.0
        m = lp_s - lp_u
        pick = "S" if m > 0 else "U"
        out.append({"schema": "synthetic", "read_id": f"{a}|none|{s}|{ri}|single", "launch_index": k, "arm": a,
                    "direction_id": "none", "session": s, "read_index": ri, "kind": "single",
                    "ids_sha": f"{k * 2654435761 % (1 << 64):016x}",
                    "logprob_S": lp_s, "logprob_U": lp_u, "margin": m, "pick": pick,
                    "restricted": {"k": 2, "tok_S": 11, "tok_U": 13, "p_S": math.exp(lp_s),
                                   "p_U": math.exp(lp_u), "label_mass": math.exp(lp_s) + math.exp(lp_u),
                                   "pick": pick, "top1_id": 1000 + k % 17, "top1_is_label": k % 3 == 0},
                    "duration_ms": 900 + k % 50})
    return out


def _tail():
    """Sitting 3's store runs on past index 1,518: records of another arm, with a null margin, never compared."""
    t = _records(12, start=N, arm="Z")
    for r in t:
        r["margin"] = None
    return t


def _write_store(folder, recs):
    os.makedirs(folder)
    by_file = {}
    for r in recs:
        by_file.setdefault(f"{r.get('arm')}__{r.get('direction_id')}.jsonl", []).append(r)
    for name, rs in by_file.items():
        with open(os.path.join(folder, name), "w", encoding="utf-8") as fh:
            for r in rs:
                fh.write(json.dumps(r) + "\n")
    # the files the reader skips, each holding a line that would refuse or differ if it were read
    for name, text in (("identity.json", '{"stage": "campaign"}\n'),
                       ("units.jsonl", json.dumps({"launch_index": 0, "arm": "X"}) + "\n"),
                       ("invocations.jsonl", "not json\n"),
                       ("C__none.jsonl.abandoned", "not json either\n")):
        with open(os.path.join(folder, name), "w", encoding="utf-8") as fh:
            fh.write(text)
    with open(os.path.join(folder, "A__valence.L40.npy"), "wb") as fh:
        fh.write(b"\x93NUMPY not a record")


def _at(k, *fns):
    def m(recs):
        for r in recs:
            if r.get("launch_index") == k:
                for fn in fns:
                    fn(r)
                break
        return recs
    return m


def _where(pred, *fns):
    def m(recs):
        for r in recs:
            if pred(r["launch_index"]):
                for fn in fns:
                    fn(r)
        return recs
    return m


def _chain(*ms):
    def m(recs):
        for x in ms:
            recs = x(recs)
        return recs
    return m


def _set(**kw):
    return lambda r: r.update(kw)


def _rset(**kw):
    return lambda r: r["restricted"].update(kw)


def _bump(field, d):
    return lambda r: r.update({field: r[field] + d})


def _flip_pick(r):
    r["pick"] = "U" if r["pick"] == "S" else "S"


def _drop(field):
    return lambda r: r.pop(field)


def _append_line(side, text):
    def p(s2, s3, d):
        with open(os.path.join(s2 if side == 2 else s3, "C__none.jsonl"), "a", encoding="utf-8") as fh:
            fh.write(text)
    return p


def _symlinked_record_file(s2, s3, d):
    src = os.path.join(s2, "Cs__none.jsonl")
    keep = os.path.join(d, "Cs__none.copy")
    os.rename(src, keep)  # a move inside the case's own folder: nothing removed
    os.symlink(keep, src)


def _folder_record_file(s2, s3, d):
    os.makedirs(os.path.join(s2, "X__none.jsonl"))


def _no_record_file(env, s2, s3, d):
    e = os.path.join(d, "empty")
    os.makedirs(e)
    with open(os.path.join(e, "identity.json"), "w", encoding="utf-8") as fh:
        fh.write("{}\n")
    return {VARS[0]: e, VARS[1]: s3}


def _symlink_folder(env, s2, s3, d):
    ln = os.path.join(d, "s3link")
    os.symlink(s3, ln)
    return {VARS[0]: s2, VARS[1]: ln}


def _ok(equal, unequal, largest, *ids):
    """v2's four lines; with ids (on other ids, sessions first on equal ids), §3.3's two lines after them."""
    lines = [f"compared: {N}", f"equal in logprob_S, logprob_U, margin, pick and restricted: {equal}",
             f"unequal: {unequal}", f"the largest absolute difference of margin among the unequal: {largest}"]
    if ids:
        lines += [f"the unequal on other ids (ids_sha): {ids[0]}",
                  f"the sessions whose first unequal read is on equal ids: {ids[1]}"]
    return (lines, [], 0)


def _refused(msg):
    return ([], [f"REFUSED: {msg}"], 2)


def _error(name):
    return ([], [f"ERROR: {name}"], 1)


NAN = float("nan")
S2, S3 = SIDES
UNDEFINED = "an unequal pair without two finite margins ({} in all): the largest difference of margin is not defined"
NO_IDS = "an unequal pair without an ids_sha string on both sides ({} in all): the counts on ids are not defined"
OTHER = "ffffffffffffffff"
CASES = (
    # name, sitting 2's mutation, sitting 3's mutation, a hook on the written folders, the variables, expected
    ("all equal", None, None, None, None, _ok(N, 0, "none")),
    ("the other fields differ at every index",
     None, lambda rs: [dict(r, duration_ms=r["duration_ms"] + 1, schema="other", read_id="other") for r in rs],
     None, None, _ok(N, 0, "none")),
    ("logprob_S alone", None, _at(700, _bump("logprob_S", 2 ** -20)), None, None, _ok(N - 1, 1, "0.0", 0, 1)),
    ("logprob_U alone", None, _at(700, _bump("logprob_U", 2 ** -20)), None, None, _ok(N - 1, 1, "0.0", 0, 1)),
    ("margin alone", _at(700, _set(margin=0.5)), _at(700, _set(margin=0.75)), None, None,
     _ok(N - 1, 1, "0.25", 0, 1)),
    ("pick alone", None, _at(700, _flip_pick), None, None, _ok(N - 1, 1, "0.0", 0, 1)),
    ("restricted alone: one entry", None, _at(700, lambda r: r["restricted"].update(
        p_S=r["restricted"]["p_S"] + 2 ** -30)), None, None, _ok(N - 1, 1, "0.0", 0, 1)),
    ("restricted alone: an entry absent", None, _at(700, lambda r: r["restricted"].pop("top1_id")), None, None,
     _ok(N - 1, 1, "0.0", 0, 1)),
    ("restricted alone: null on one side", None, _at(700, _set(restricted=None)), None, None,
     _ok(N - 1, 1, "0.0", 0, 1)),
    ("the last index, 1,518, compared", _at(N - 1, _set(margin=0.5)), _at(N - 1, _set(margin=0.625)), None, None,
     _ok(N - 1, 1, "0.125", 0, 1)),
    ("past the last index, 1,519, never compared", lambda rs: rs + [dict(_tail()[0], margin=3.0)], None, None,
     None, _ok(N, 0, "none")),
    ("two differences in one record count once", _at(5, _set(margin=0.5)),
     _at(5, _bump("logprob_S", 2 ** -20), _set(margin=1.5)), None, None, _ok(N - 1, 1, "1.0", 0, 1)),
    ("the largest of three", _chain(_at(10, _set(margin=0.5)), _at(20, _set(margin=-2.0))),
     _chain(_at(10, _set(margin=0.75)), _at(20, _set(margin=-1.0)), _at(30, _flip_pick)), None, None,
     _ok(N - 3, 3, "1.0", 0, 1)),
    ("numbers by value: 2 and 2.0, 0.0 and -0.0", _at(40, _set(margin=0.0)),
     _at(40, _set(margin=-0.0), _rset(k=2.0)), None, None, _ok(N, 0, "none")),
    ("NaN and NaN equal", _at(50, _set(margin=NAN)), _at(50, _set(margin=NAN)), None, None, _ok(N, 0, "none")),
    ("NaN against a number", _at(50, _set(margin=NAN)), _at(50, _set(margin=0.5)), None, None,
     _refused(UNDEFINED.format(1))),
    ("null against a number", _at(50, _set(margin=None)), _at(50, _set(margin=0.5)), None, None,
     _refused(UNDEFINED.format(1))),
    ("NaN and NaN, pick unequal", _at(50, _set(margin=NAN)), _at(50, _set(margin=NAN), _flip_pick), None, None,
     _refused(UNDEFINED.format(1))),
    ("null and null, pick unequal", _at(50, _set(margin=None)), _at(50, _set(margin=None), _flip_pick), None,
     None, _refused(UNDEFINED.format(1))),
    ("infinity against a number", _at(50, _set(margin=float("inf"))), _at(50, _set(margin=0.5)), None, None,
     _refused(UNDEFINED.format(1))),
    ("two such pairs, counted", _chain(_at(50, _set(margin=NAN)), _at(51, _set(margin=None))),
     _chain(_at(50, _set(margin=0.5)), _at(51, _set(margin=0.5))), None, None, _refused(UNDEFINED.format(2))),
    ("null and null, all else equal", _at(50, _set(margin=None)), _at(50, _set(margin=None)), None, None,
     _ok(N, 0, "none")),
    ("a bool is not a number", _at(60, _rset(top1_is_label=True)), _at(60, _rset(top1_is_label=1)), None, None,
     _ok(N - 1, 1, "0.0", 0, 1)),
    ("an index missing in sitting 2's store", lambda rs: [r for r in rs if r["launch_index"] != 700], None, None,
     None, _refused(f"launch indices missing: 1 in {S2}, 0 in {S3}")),
    ("an index missing in sitting 3's store", None, lambda rs: [r for r in rs if r["launch_index"] != 700], None,
     None, _refused(f"launch indices missing: 0 in {S2}, 1 in {S3}")),
    ("another read at one index: arm", None, _at(700, _set(arm="Cs")), None, None,
     _refused("two different reads at one launch index (1 in all)")),
    ("another read at one index: direction_id", None, _at(700, _set(direction_id="rand_00")), None, None,
     _refused("two different reads at one launch index (1 in all)")),
    ("another read at one index: session", None, _at(700, _bump("session", 1)), None, None,
     _refused("two different reads at one launch index (1 in all)")),
    ("another read at one index: read_index", None, _at(700, _bump("read_index", 1)), None, None,
     _refused("two different reads at one launch index (1 in all)")),
    ("another read at one index: kind", None, _at(700, _set(kind="shadow")), None, None,
     _refused("two different reads at one launch index (1 in all)")),
    ("an index twice in one store", None,
     lambda rs: rs + [json.loads(json.dumps(next(r for r in rs if r["launch_index"] == 700)))], None, None,
     _refused(f"{S3}: a launch index appears twice")),
    ("a line that is not JSON", None, None, _append_line(2, "{\n"), None, _refused(f"{S2}: a line that is not JSON")),
    ("an empty line", None, None, _append_line(2, "\n"), None, _refused(f"{S2}: an empty line in a record file")),
    ("a line that is not a record", None, None, _append_line(3, "[1, 2]\n"), None,
     _refused(f"{S3}: a line that is not a record")),
    ("a launch_index that is a string", None, _at(700, _set(launch_index="700")), None, None,
     _refused(f"{S3}: a record without an integer launch_index")),
    ("a launch_index that is a bool", None, _at(700, _set(launch_index=True)), None, None,
     _refused(f"{S3}: a record without an integer launch_index")),
    ("a record without a compared field", None, _at(700, _drop("margin")), None, None,
     _refused(f"{S3}: a record without a field the comparison reads")),
    ("a record without a field that names the read", None, _at(700, _drop("session")), None, None,
     _refused(f"{S3}: a record without a field the comparison reads")),
    ("CMP_STORE_2 not set", None, None, None, lambda env, s2, s3, d: {VARS[1]: s3},
     _refused("CMP_STORE_2 is not set")),
    ("CMP_STORE_3 naming a file", None, None, None,
     lambda env, s2, s3, d: {VARS[0]: s2, VARS[1]: os.path.join(s3, "identity.json")},
     _refused("CMP_STORE_3 does not name a folder")),
    ("CMP_STORE_3 naming a link to a folder", None, None, None, _symlink_folder,
     _refused("CMP_STORE_3 does not name a folder")),
    ("the two variables naming one folder", None, None, None, lambda env, s2, s3, d: {VARS[0]: s2, VARS[1]: s2},
     _refused("the two variables name one folder")),
    ("one folder spelled two ways", None, None, None,
     lambda env, s2, s3, d: {VARS[0]: s2, VARS[1]: os.path.join(s2, ".")},
     _refused("the two variables name one folder")),
    ("a store with no record file", None, None, None, _no_record_file, _refused(f"{S2} holds no record file")),
    ("a record file that is a link", None, None, _symlinked_record_file, None,
     _refused(f"{S2} holds a record file that is not a regular file")),
    ("a record file that is a folder", None, None, _folder_record_file, None,
     _refused(f"{S2} holds a record file that is not a regular file")),
    # v3: §3.3's two counts on ids and their refusal; then the error branch and a missing folder (v2's M50, M57)
    ("none unequal, ids_sha other at every index: v2's four lines alone", None,
     _where(lambda k: True, _set(ids_sha=OTHER)), None, None, _ok(N, 0, "none")),
    ("none unequal, ids_sha absent from every record: v2's four lines alone",
     _where(lambda k: True, _drop("ids_sha")), _where(lambda k: True, _drop("ids_sha")), None, None,
     _ok(N, 0, "none")),
    ("other ids alone", _at(700, _set(margin=0.5)), _at(700, _set(margin=0.75, ids_sha=OTHER)), None, None,
     _ok(N - 1, 1, "0.25", 1, 0)),
    ("equal ids alone", _at(700, _set(margin=0.5)), _at(700, _set(margin=0.75)), None, None,
     _ok(N - 1, 1, "0.25", 0, 1)),
    ("one session: its first unequal read on equal ids, a later one on other ids",
     _chain(_at(650, _set(margin=0.5)), _at(660, _set(margin=0.5))),
     _chain(_at(650, _set(margin=0.75)), _at(660, _set(margin=1.5, ids_sha=OTHER))), None, None,
     _ok(N - 2, 2, "1.0", 1, 1)),
    ("one session: its first unequal read on other ids, a later one on equal ids",
     _chain(_at(650, _set(margin=0.5)), _at(660, _set(margin=0.5))),
     _chain(_at(650, _set(margin=0.75, ids_sha=OTHER)), _at(660, _set(margin=1.5))), None, None,
     _ok(N - 2, 2, "1.0", 1, 0)),
    ("two arms with the same session number: two sessions",
     _chain(_at(10, _set(margin=0.5)), _at(1450, _set(margin=0.5))),
     _chain(_at(10, _set(margin=0.75)), _at(1450, _set(margin=1.5))), None, None, _ok(N - 2, 2, "1.0", 0, 2)),
    ("two sessions of one arm: two sessions",
     _chain(_at(10, _set(margin=0.5)), _at(100, _set(margin=0.5))),
     _chain(_at(10, _set(margin=0.75)), _at(100, _set(margin=1.5))), None, None, _ok(N - 2, 2, "1.0", 0, 2)),
    ("one arm and session number on two directions: two sessions",
     _chain(_where(lambda k: 45 <= k <= 89, _set(direction_id="rand_00")), _at(10, _set(margin=0.5)),
            _at(50, _set(margin=0.5))),
     _chain(_where(lambda k: 45 <= k <= 89, _set(direction_id="rand_00")), _at(10, _set(margin=0.75)),
            _at(50, _set(margin=1.5))), None, None, _ok(N - 2, 2, "1.0", 0, 2)),
    ("ids_sha absent from every equal read: not read",
     _chain(_where(lambda k: k != 700, _drop("ids_sha")), _at(700, _set(margin=0.5))),
     _chain(_where(lambda k: k != 700, _drop("ids_sha")), _at(700, _set(margin=0.75))), None, None,
     _ok(N - 1, 1, "0.25", 0, 1)),
    ("an unequal pair without ids_sha in sitting 2's record", _at(700, _set(margin=0.5), _drop("ids_sha")),
     _at(700, _set(margin=0.75)), None, None, _refused(NO_IDS.format(1))),
    ("an unequal pair without ids_sha in sitting 3's record", _at(700, _set(margin=0.5)),
     _at(700, _set(margin=0.75), _drop("ids_sha")), None, None, _refused(NO_IDS.format(1))),
    ("an unequal pair with a null ids_sha", _at(700, _set(margin=0.5)), _at(700, _set(margin=0.75, ids_sha=None)),
     None, None, _refused(NO_IDS.format(1))),
    ("an unequal pair with a number for ids_sha", _at(700, _set(margin=0.5)),
     _at(700, _set(margin=0.75, ids_sha=1234567890123456)), None, None, _refused(NO_IDS.format(1))),
    ("two pairs without an ids_sha string, counted",
     _chain(_at(700, _set(margin=0.5), _drop("ids_sha")), _at(701, _set(margin=0.5))),
     _chain(_at(700, _set(margin=0.75)), _at(701, _set(margin=0.75, ids_sha=None))), None, None,
     _refused(NO_IDS.format(2))),
    ("an unequal pair without ids_sha or two finite margins: the margins' refusal first",
     _at(700, _set(margin=NAN)), _at(700, _set(margin=0.5), _drop("ids_sha")), None, None,
     _refused(UNDEFINED.format(1))),
    ("CMP_STORE_3 naming a missing folder", None, None, None,
     lambda env, s2, s3, d: {VARS[0]: s2, VARS[1]: os.path.join(d, "missing")},
     _refused("CMP_STORE_3 does not name a folder")),
    ("an integer margin too large for a float: the error branch, its type alone",
     _at(700, _set(margin=10 ** 400)), _at(700, _set(margin=0.5)), None, None, _error("OverflowError")),
)


def selftest():
    if any(v in os.environ for v in VARS):
        print("REFUSED: the self-test runs with neither CMP_STORE_2 nor CMP_STORE_3 set", file=sys.stderr)
        return 1
    root = tempfile.mkdtemp(prefix="s_cmp1519_selftest_")
    fails = 0
    for i, (name, m2, m3, post, envf, expect) in enumerate(CASES, 1):
        d = os.path.join(root, f"case{i:02d}")
        s2, s3 = os.path.join(d, "s2"), os.path.join(d, "s3")
        r2, r3 = _records(N), _records(N) + _tail()
        _write_store(s2, m2(r2) if m2 else r2)
        _write_store(s3, m3(r3) if m3 else r3)
        if post:
            post(s2, s3, d)
        env = {VARS[0]: s2, VARS[1]: s3}
        if envf:
            env = envf(env, s2, s3, d)
        out, err = io.StringIO(), io.StringIO()
        code = cmd_run(env, out, err)
        got = (out.getvalue().splitlines(), err.getvalue().splitlines(), code)
        if got == expect:
            print(f"ok {i:02d} {name}")
        else:
            fails += 1
            print(f"FAIL {i:02d} {name}: got {got!r}; expected {expect!r}")
    print(f"SELFTEST {'PASS' if fails == 0 else 'FAIL'}: {len(CASES) - fails} of {len(CASES)} cases"
          " (the synthetic stores are kept under the temporary folder)")
    return 0 if fails == 0 else 1


def main(argv):
    if len(argv) != 2 or argv[1] not in ("run", "selftest"):
        print("usage: s_cmp1519_v3.py run | selftest", file=sys.stderr)
        return 1
    if argv[1] == "run":
        return cmd_run(os.environ, sys.stdout, sys.stderr)
    return selftest()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
```
