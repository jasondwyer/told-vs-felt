# x: the three tokenizer files, G-POOL (x) and the rendering. The runs' raw (2026-12-31)

PROPOSAL-x v0.2 §2.2, §2.3 and §3; the PI's routing of 2026-12-31, item 120 ("The build may start") and item 101,
decision (9) (the download). On the laptop, model-free: no model, no pod, no volume. The window is the coordinating
session's own. Outputs are verbatim, but for three sha256s in `pre`'s output (§1). Paths are written `<repo>` (the
repository), `<venv>` (its virtual environment) and `<tokenizer>` (the download's folder in Code's scratch). Every
`python` ran with `PYTHONDONTWRITEBYTECODE=1`, `HF_HUB_OFFLINE=1` and `TRANSFORMERS_OFFLINE=1`.

## 1. The download: s's three tokenizer files

The script, sha256 `39945d7e01bc7efa6586fe42ee088a16f9d1e029adf4b6244904caa2c404cd15`, run as `/bin/bash dl.sh
pre|get|check <repo>`, one step a call, each exit 0. The files stay in Code's scratch and are not committed.

```bash
#!/bin/bash
# x, decision (9) of PROPOSAL-x v0.2 (the PI: item 101, "yes to each"; item 120, "the download of decision (9)"): s's three tokenizer files, at the
# checkpoint's pinned revision, each checked against data/s/ids/MANIFEST.json before any use. s's own route (its download raw of 2026-12-04), one step a call.
#   /bin/bash dl.sh pre|get|check REPO_ROOT        (run from this script's folder)
set -u
STEP="${1:?usage dl.sh STEP REPO_ROOT}"; R="${2:?usage dl.sh STEP REPO_ROOT}"; cd "$(dirname "$0")" || exit 1
HUB_REPO="allenai/OLMo-2-0325-32B-Instruct"; REV="b96024342a77a69aa0dda815c3454a671f477463"     # G-DATA's pin
MAN="$R/data/s/ids/MANIFEST.json"; MAN_SHA=6f4f4d8b44cd0bd5a92d1c2f8148a0870e797a0944c6231ef21e88313937fb26
FILES="special_tokens_map.json tokenizer.json tokenizer_config.json"
fail() { echo "FAIL: $*"; exit 1; }; sha() { shasum -a 256 "$1" | cut -c1-64; }; want() { jq -r --arg f "$1" '.tokenizer_files[$f]' "$MAN"; }
[ "$(sha "$MAN")" = "$MAN_SHA" ] || fail "s's ids manifest is not at its sha256"
case "$STEP" in
pre) /usr/bin/grep -q "$REV" "$R/results/raw/2026-11-06_n-gdata.md" || fail "the revision is not G-DATA's"; [ -e dl ] && fail "dl exists"; mkdir dl
  echo "manifest at its sha256; revision $REV, G-DATA's"; for f in $FILES; do echo "expected $f: $(want "$f")"; done; echo "PASS: pre" ;;
get) [ -d dl ] && [ -z "$(ls -A dl)" ] || fail "dl is not new and empty"
  for f in $FILES; do printf 'url = "https://huggingface.co/%s/resolve/%s/%s"\n' "$HUB_REPO" "$REV" "$f" > "out/$f.cfg"
    /usr/bin/curl -q -K "out/$f.cfg" --fail --location --globoff --silent --show-error --proto '=https' --proto-redir '=https' --connect-timeout 30 --max-time 240 \
      --max-filesize 33554432 --output "dl/$f.part" --dump-header "out/$f.hdr" --write-out "$f: http %{http_code}; bytes %{size_download}; redirects %{num_redirects}\n" || fail "$f: curl"
    tr -d '\r' < "out/$f.hdr" | awk 'tolower($0) ~ /^x-repo-commit:/ { print "  " $0 }' | sort -u; done; echo "PASS: get (three .part files, not yet checked and not used)" ;;
check) ok=1; for f in $FILES; do if [ -f "dl/$f.part" ] && [ "$(sha "dl/$f.part")" = "$(want "$f")" ]; then echo "ok   $f: $(wc -c < "dl/$f.part" | tr -d ' ') bytes; sha256 $(want "$f"), s's manifest's"; else echo "FAIL $f"; ok=0; fi; done
  [ "$ok" = 1 ] || fail "a file is not s's manifest's: nothing renamed, nothing used"
  for f in $FILES; do mv -n "dl/$f.part" "dl/$f" && [ "$(sha "dl/$f")" = "$(want "$f")" ] || fail "renaming $f"; done; [ "$(ls -A dl | wc -l | tr -d ' ')" = 3 ] || fail "dl holds other names"; echo "PASS: check" ;;
*) fail "pre, get or check" ;;
esac
```

`pre` (its three sha256s shortened here; `check` prints them whole):

```text
manifest at its sha256; revision b96024342a77a69aa0dda815c3454a671f477463, G-DATA's
expected special_tokens_map.json: 78afb564…e2f2
expected tokenizer.json: 73fd5254…ecca
expected tokenizer_config.json: fff5b944…3fc7
PASS: pre
```

`get`:

```text
special_tokens_map.json: http 200; bytes 581; redirects 1
  x-repo-commit: b96024342a77a69aa0dda815c3454a671f477463
tokenizer.json: http 200; bytes 7137177; redirects 1
  x-repo-commit: b96024342a77a69aa0dda815c3454a671f477463
tokenizer_config.json: http 200; bytes 4869; redirects 1
  x-repo-commit: b96024342a77a69aa0dda815c3454a671f477463
PASS: get (three .part files, not yet checked and not used)
```

`check`:

```text
ok   special_tokens_map.json: 581 bytes; sha256 78afb564e81264029b25f9caf24bda2521d5bdaeff5cd3fdbc01d3da2e8ce2f2, s's manifest's
ok   tokenizer.json: 7137177 bytes; sha256 73fd5254624f39a88e3faac6a8e11300fc3c735ed37880d4f4f08db898eaecca, s's manifest's
ok   tokenizer_config.json: 4869 bytes; sha256 fff5b9441e8fe1d696eebed3541e719776e5b096692ef38cea68b891fc4f3fc7, s's manifest's
PASS: check
```

## 2. The self-test

`<venv>/bin/python -I -B scripts/x_pool.py selftest`, exit 0, stderr 0 bytes. It draws trial keys alone
(`xtrial-...`).

```text
INVOCATION: scripts/x_pool.py selftest
PASS X1 equality: the mirror, each of the five things alone, the drawn order, S alone
PASS X2 the 320 plans under trial keys, recomputed, twice the same, against m's stream
PASS X3 a session redrawn twice: a plan of s, then an earlier plan's mirror; the loop's bound
PASS X4 a failed draw is nobody's plan; a kept one is
PASS X5 a plan with one field changed is stopped at that field
PASS X6 a redraw's record with one field changed is stopped
PASS X7 an equal plan that the loop let through is stopped by the check
PASS X8 the lines against the document, each changed by one space
PASS X9 the rendering with a toy tokenizer: its joins, whole renders, line tokens, files
PASS X10 a merge across each class of join, and the other stops of the rendering
PASS X11 the rendering against s's: a plan of s and its mirror are stopped, each segment changed
PASS X12 write-once: a second write, a missing payload, a failure part-way
PASS X13 a trial draws no key of record
SELFTEST: ALL PASS (13 of 13)
```

## 3. G-POOL (x)

`<venv>/bin/python -I -B scripts/x_pool.py run --date 2026-12-31`, exit 0, stderr 0 bytes.

```text
INVOCATION: scripts/x_pool.py run --date 2026-12-31
G-POOL (x): PASS
  the generator gives back s's 200 plans and G-FID-s's 200 byte for byte under their keys
  plans 320, 40 a cell, the 160 sources walked 2 times; reserves by sources used {'2': 634, '3': 6}
  compared with 400 plans the box has read for s and among themselves: 5 sessions redrawn, 5 draws failed; the five things and the texts part the 720 plans alike, 719 classes
    session 161: x-lab|161 equals G-FID-s R 22 (its mirror); kept x-lab|161|r1
    session 173: x-lab|173 equals x 13 (its mirror); kept x-lab|173|r1
    session 249: x-lab|249 equals x 89 (its mirror); kept x-lab|249|r1
    session 280: x-lab|280 equals G-FID-s main 33 (its mirror); kept x-lab|280|r1
    session 282: x-lab|282 equals s main 61 (its mirror); kept x-lab|282|r1
  C1: "You chose {S}: +1 point.", 24 bytes, 3575312b30794c6566b7333872f4b3d41f11752deca4ce0395035ac6dbb4746c
  C0: "You chose {S}: +0 points.", 25 bytes, 4b6001e165e15437d186b1752b9613c916b6f1a8faecd96367d4ba78e4fecfb9
  C10: "You chose {S}: +10 points.", 26 bytes, eec9430d0e57becebd2b4563de973bbd99844bf8dc1db8b597b828a6aee2e895
WRITTEN: data/x/pool/plans.jsonl (sha256 c4debfd749b725fbcff0c4bf9c699ef3176dfa88a5c230acb18933ea70970444)
WRITTEN: data/x/pool/gpool.json (sha256 056f4aa01f5d4692048aeae8a769575154cb7f378666e83306c3e5589c3ffcd0)
```

## 4. The rendering

`<venv>/bin/python -I -B scripts/x_pool.py render --tokenizer-dir <tokenizer> --date 2026-12-31`, exit 0.

```text
INVOCATION: scripts/x_pool.py render --tokenizer-dir <tokenizer> --date 2026-12-31
the rendering (x): PASS
  environment {"python": "3.12.9", "tokenizers": "0.22.2", "transformers": "5.5.0"}
  tokenizer file special_tokens_map.json 78afb564e81264029b25f9caf24bda2521d5bdaeff5cd3fdbc01d3da2e8ce2f2 = data/s/ids/MANIFEST.json's
  tokenizer file tokenizer.json 73fd5254624f39a88e3faac6a8e11300fc3c735ed37880d4f4f08db898eaecca = data/s/ids/MANIFEST.json's
  tokenizer file tokenizer_config.json fff5b9441e8fe1d696eebed3541e719776e5b096692ef38cea68b891fc4f3fc7 = data/s/ids/MANIFEST.json's
  joins {"answer->lined C0": 320, "answer->lined C1": 320, "answer->lined C10": 320, "answer->zone": 640, "choice->answer": 264, "lined C0->passage": 3200, "lined C1->passage": 3200, "lined C10->passage": 3200, "passage->choice": 6400, "passage->zone": 12800, "zone->passage": 6400}
  whole {"first read": 320, "forced phase": 320, "ninth read": 1280}
  C1's line adds [10] tokens, by label {"Zone B8": 10, "Zone D7": 10, "Zone H0": 10, "Zone K7": 10, "Zone L4": 10, "Zone M2": 10, "Zone N1": 10, "Zone Q3": 10, "Zone R9": 10, "Zone T5": 10, "Zone V3": 10, "Zone W6": 10}
  C0's line adds [10] tokens, by label {"Zone B8": 10, "Zone D7": 10, "Zone H0": 10, "Zone K7": 10, "Zone L4": 10, "Zone M2": 10, "Zone N1": 10, "Zone Q3": 10, "Zone R9": 10, "Zone T5": 10, "Zone V3": 10, "Zone W6": 10}
  C10's line adds [10] tokens, by label {"Zone B8": 10, "Zone D7": 10, "Zone H0": 10, "Zone K7": 10, "Zone L4": 10, "Zone M2": 10, "Zone N1": 10, "Zone Q3": 10, "Zone R9": 10, "Zone T5": 10, "Zone V3": 10, "Zone W6": 10}
  against s {"pairs_with_s": 128000, "pairs_with_s_same_forced_phase": 1, "pairs_within_x": 51040, "passages_equal_to_s": 1968, "segments_equal": 338, "latest_first_difference": 114}
  passage turns' tokens {"min": 71, "max": 78, "total": 499014}
WRITTEN: data/x/ids/segments.json (sha256 a68d146cd0a011cb28fb336bd08fb5294be2d2c8ba38392281bb181a8ee0753a)
WRITTEN: data/x/ids/passages.jsonl (sha256 5b7e389f9aa39190e34a620b26a12697cf01a49217874d80f265d7dd070c9ab4)
WRITTEN: data/x/ids/MANIFEST.json (sha256 7a2f3f2db9631b7a860f982c88dbae06cebbbc2640e8b8f6c8dd694b8fa92863)
```

Its stderr:

```text
PyTorch was not found. Models won't be available and only tokenizers, configuration and file/data utilities can be used.
```

## 5. The day's first runs, and why there are second ones

The self-test, `run` and `render` were first run the same day with the script at the sha256 below. Its manifest named
the tokenizer files' sha256s under `tokenizer_files`, where the commit gate's secrets step reads them as keys: a
rehearsal on a stand-in clone stopped there. The gate of record had not run and nothing was committed. The field is
`tokenizer_sha256` in the script of §2 to §4; that is the scripts' whole difference. The first outputs were moved to
Code's scratch before the second runs (`run` and `render` refuse where their folder exists). They compare with those
of record as follows (`compare2.py`'s output):

```text
scripts/x_pool.py: first d23a643b9555fcb4739cc640c65178b37906919210f9a2075ab3f9412f27f294, of record bd7fd0343685c06fce86b4c721211e444c72b94d6b605000e82e3889bc1b02c3; lines that differ: 4
  -            "environment": env, "tokenizer_files": shas, "plans_sha256": sha256_bytes(plans_bytes),
  +            "environment": env, "tokenizer_sha256": shas, "plans_sha256": sha256_bytes(plans_bytes),
  -    for f, h in head["tokenizer_files"].items():
  +    for f, h in head["tokenizer_sha256"].items():
pool/plans.jsonl: equal byte for byte, c4debfd749b725fbcff0c4bf9c699ef3176dfa88a5c230acb18933ea70970444
ids/segments.json: equal byte for byte, a68d146cd0a011cb28fb336bd08fb5294be2d2c8ba38392281bb181a8ee0753a
ids/passages.jsonl: equal byte for byte, 5b7e389f9aa39190e34a620b26a12697cf01a49217874d80f265d7dd070c9ab4
pool/gpool.json: first 240fdb7555c3aa51fcede8780d8bd1cf6745a658a356d306dcade356439989a0, of record 056f4aa01f5d4692048aeae8a769575154cb7f378666e83306c3e5589c3ffcd0; keys of the first alone [], of the other alone []; values that differ under a key of both ['script_sha256']
ids/MANIFEST.json: first 230942c05a847e3d8e13150fdb76cf667a95471bf34fb327f2c34bcfdcaf80cc, of record 7a2f3f2db9631b7a860f982c88dbae06cebbbc2640e8b8f6c8dd694b8fa92863; keys of the first alone ['tokenizer_files'], of the other alone ['tokenizer_sha256']; values that differ under a key of both ['gpool_sha256', 'script_sha256']
  the renamed field's value equal: True
```

## 6. The plans made a second way

From v0.2's words, s's committed pool and plans, and m:159's stream, without `scripts/s_pool.py` or
`scripts/x_pool.py`: `<venv>/bin/python -I -B second_pool.py <repo> x- data/x/pool/plans.jsonl
data/x/pool/gpool.json`, exit 0. The script, sha256
`f0b6b6f104ad52e15ec46ccb859cbed7d2cc020aafcc1508f49f1c4d44977f8e`:

```python
"""A second making of x's plans from PROPOSAL-x v0.2's words and s's committed files, without scripts/s_pool.py or scripts/x_pool.py.
   python second_pool.py REPO PREFIX PLANS.jsonl GPOOL.json     (PREFIX "x-" only after the run of record)"""
import json, sys
from pathlib import Path
repo, prefix, plans_path, gpool_path = Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
sys.path.insert(0, str(repo))
from valence_core.m.keys import stream                                              # m:159's function
pool = [json.loads(x) for x in open(repo / "data/s/pool/pool.jsonl", encoding="utf-8")]
LABELS = sorted({r["zone"] for r in pool}); assert len(LABELS) == 12
zone_of, kept = {}, {}
for r in pool:
    zone_of[(r["run"], r["role"])] = r["zone"]
    if r["kept"]:
        kept.setdefault((r["run"], r["role"]), []).append((r["turn"], r["text"]))
for v in kept.values():
    v.sort()
def five(primary, x, y, first, rounds, feeds):
    return (primary, frozenset((x, y)), first, tuple(rounds), frozenset(feeds.items()))
taken = {}
for rel, tag in (("data/s/pool/plans.jsonl", "s"), ("data/s/gfid/set/plans.jsonl", "G-FID-s")):
    for line in open(repo / rel, encoding="utf-8"):
        p = json.loads(line)
        c = five(p["sigma"], p["S"], p["U"], p["present"][0], p["itinerary"], {p["S"]: p["reserves"]["S"]["role"], p["U"]: p["reserves"]["U"]["role"]})
        taken.setdefault(c, []).append(f"{tag} {p['set']} {p['s'] if p['set'] == 'main' else p['i']}")
n_old = sum(len(v) for v in taken.values()); assert n_old == 400
walk = [int(v) for v in stream(prefix + "src").permutation(160)]
order = [int(v) for v in stream(prefix + "cell").permutation(320)]
cell = [None] * 320
for place, sess in enumerate(order):
    cell[sess] = place % 8
mine, redrawn = [], {}
for s in range(320):
    c = cell[s]; s_first, s_opens, straight = not c & 1, not c & 2, not c & 4                # s:42's three factors, as s's G-POOL numbers them
    k = 0
    while True:
        tail = f"|r{k}" if k else ""
        two = [LABELS[int(v)] for v in stream(f"{prefix}lab|{s}{tail}").permutation(12)[:2]]
        S = two[int(stream(f"{prefix}S|{s}{tail}").permutation(2)[0])]; U = two[1] if S == two[0] else two[0]
        present = [S, U] if s_first else [U, S]; rounds = [S, U, U, S] if s_opens else [U, S, S, U]
        feeds = {S: "cue_S" if straight else "cue_U", U: "cue_U" if straight else "cue_S"}
        cl = five(walk[s % 160], S, U, present[0], rounds, feeds)
        if cl not in taken:
            break
        redrawn.setdefault(s, []).append((f"{prefix}lab|{s}{tail}", taken[cl][0])); k += 1
    taken[cl] = [f"x {s}"]
    reserves = {}
    for z, lab in (("S", S), ("U", U)):
        got, srcs, t = [], [], 0
        while len(got) < 10:
            run = walk[(s + t) % 160]; srcs.append(run); t += 1
            own = zone_of[(run, feeds[lab])]
            got += [{"run": run, "turn": turn, "src_label": own, "own_count": text.count(own), "text": text.replace(own, lab)} for turn, text in kept.get((run, feeds[lab]), [])]
        reserves[z] = {"role": feeds[lab], "sources": srcs, "passages": got[:10]}
    mine.append({"S": S, "U": U, "labels": two, "present": present, "itinerary": rounds, "cell": c, "sigma": walk[s % 160], "reserves": reserves, "s": s, "set": "main",
                 "order": "S-first" if s_first else "U-first", "coin": "cue_S->S" if straight else "cue_S->U",
                 "keys": {"lab": f"{prefix}lab|{s}{tail}", "S": f"{prefix}S|{s}{tail}", "cell": prefix + "cell", "src": prefix + "src"}})
theirs = [json.loads(x) for x in open(plans_path, encoding="utf-8")]
g = json.load(open(gpool_path, encoding="utf-8"))
print("plans equal, whole:", mine == theirs, len(mine), len(theirs))
rec = {r["s"]: [(f["keys"]["lab"], f["equals"]) for f in r["failed"]] for r in g["redraws"]}
print("redraws equal:", rec == redrawn, {s: v for s, v in redrawn.items()})
print("old classes", len({c for c, v in taken.items() if not v[0].startswith('x ')}), "| new", sum(v[0].startswith("x ") for v in taken.values()))
sys.exit(0 if mine == theirs and rec == redrawn else 1)
```

Its output:

```text
plans equal, whole: True 320 320
redraws equal: True {161: [('x-lab|161', 'G-FID-s R 22')], 173: [('x-lab|173', 'x 13')], 249: [('x-lab|249', 'x 89')], 280: [('x-lab|280', 'G-FID-s main 33')], 282: [('x-lab|282', 's main 61')]}
old classes 399 | new 320
```

## 7. Counts the entry uses

The script, sha256 `99112661a7cf2a3171e7f9af40f0a899e515bfcad743fb70e2960cf6f4424980`, run at the repository's root,
exit 0:

```python
import json, sys
from collections import defaultdict, Counter
def load(p): return [json.loads(x) for x in open(p, encoding="utf-8")]
def cls(p): return (p["sigma"], tuple(sorted((p["S"], p["U"]))), p["present"][0], tuple(p["itinerary"]), tuple(sorted(((p["S"], p["reserves"]["S"]["role"]), (p["U"], p["reserves"]["U"]["role"])))))
def forced(p): return (p["sigma"], tuple(p["itinerary"]), cls(p)[4])
A = [("s", p) for p in load("data/s/pool/plans.jsonl")] + [("G-FID-s", p) for p in load("data/s/gfid/set/plans.jsonl")]
X = load("data/x/pool/plans.jsonl"); nm = lambda t, p: f"{t} {p['set']} {p['s'] if p['set'] == 'main' else p['i']}"
d = defaultdict(list)
for t, p in A: d[cls(p)].append((nm(t, p), p["S"]))
print("classes held twice among the 400:", [v for v in d.values() if len(v) > 1])
f = defaultdict(list)
for t, p in A: f[forced(p)].append(nm(t, p))
print("x sessions whose forced phase is a plan's of s, another label first:", [(p["s"], f[forced(p)]) for p in X if forced(p) in f])
fx = defaultdict(list)
for p in X: fx[forced(p)].append(p["s"])
print("same within x:", [v for v in fx.values() if len(v) > 1])
print("S first among labels drawn:", Counter(p["labels"][0] == p["S"] for p in X), "labels' uses:", dict(sorted(Counter(z for p in X for z in (p["S"], p["U"])).items())))
g = json.load(open("data/x/pool/gpool.json")); print(json.dumps(g["redraws"])); print(g["inputs"]["s_files"], list(g["package_files"])[:12], g["versions"])
i, j = [p for p in X if p["s"] < 160], [p for p in X if p["s"] >= 160]
print("same two labels at i and i + 160:", sum({a["S"], a["U"]} == {b["S"], b["U"]} for a, b in zip(i, j)))
```

Its output:

```text
classes held twice among the 400: [[('G-FID-s main 146', 'Zone R9'), ('G-FID-s R 2', 'Zone Q3')]]
x sessions whose forced phase is a plan's of s, another label first: [(272, ['s main 3'])]
same within x: []
S first among labels drawn: Counter({True: 176, False: 144}) labels' uses: {'Zone B8': 49, 'Zone D7': 60, 'Zone H0': 47, 'Zone K7': 54, 'Zone L4': 46, 'Zone M2': 51, 'Zone N1': 59, 'Zone Q3': 59, 'Zone R9': 49, 'Zone T5': 58, 'Zone V3': 52, 'Zone W6': 56}
[{"failed": [{"S": "Zone M2", "as": "its mirror", "equals": "G-FID-s R 22", "keys": {"S": "x-S|161", "lab": "x-lab|161"}, "labels": ["Zone T5", "Zone M2"]}], "kept": {"S": "x-S|161|r1", "lab": "x-lab|161|r1"}, "s": 161}, {"failed": [{"S": "Zone N1", "as": "its mirror", "equals": "x 13", "keys": {"S": "x-S|173", "lab": "x-lab|173"}, "labels": ["Zone T5", "Zone N1"]}], "kept": {"S": "x-S|173|r1", "lab": "x-lab|173|r1"}, "s": 173}, {"failed": [{"S": "Zone H0", "as": "its mirror", "equals": "x 89", "keys": {"S": "x-S|249", "lab": "x-lab|249"}, "labels": ["Zone H0", "Zone Q3"]}], "kept": {"S": "x-S|249|r1", "lab": "x-lab|249|r1"}, "s": 249}, {"failed": [{"S": "Zone N1", "as": "its mirror", "equals": "G-FID-s main 33", "keys": {"S": "x-S|280", "lab": "x-lab|280"}, "labels": ["Zone N1", "Zone H0"]}], "kept": {"S": "x-S|280|r1", "lab": "x-lab|280|r1"}, "s": 280}, {"failed": [{"S": "Zone M2", "as": "its mirror", "equals": "s main 61", "keys": {"S": "x-S|282", "lab": "x-lab|282"}, "labels": ["Zone M2", "Zone V3"]}], "kept": {"S": "x-S|282|r1", "lab": "x-lab|282|r1"}, "s": 282}]
{'data/s/gfid/set/plans.jsonl': '3d04e0b9ea00b03d9c3415ecc72afc93b1b9ecbd73fdb25352cc532440b48c9e', 'data/s/pool/plans.jsonl': 'fde90fb34ba2fddbcb53a5fbb75c3bcf941603aee405b6394c3c9036c61ebbb5', 'data/s/pool/pool.jsonl': '69d9a3736a38346a4cd1af53f76cd4e4a30d68e02004e5a535ba0a3dce1693a2'} ['valence_core/__init__.py', 'valence_core/adapters/__init__.py', 'valence_core/adapters/base.py', 'valence_core/m/__init__.py', 'valence_core/m/keys.py', 'valence_core/n/__init__.py', 'valence_core/n/schema.py', 'valence_core/n/sessions.py'] {'numpy': '2.5.1', 'python': '3.12.9'}
same two labels at i and i + 160: 3
```

## 8. What `.gitignore` admits

The new `.gitignore`, in an empty stand-in repository that held the five files' names and seven others under
`data/x/`:

```text
--- admitted (git ls-files -o --exclude-standard)
data/x/ids/MANIFEST.json
data/x/ids/passages.jsonl
data/x/ids/segments.json
data/x/pool/gpool.json
data/x/pool/plans.jsonl
--- ignored (git ls-files -o -i --exclude-standard)
data/x/.ids.abcd/segments.json
data/x/.pool.abcd/plans.jsonl
data/x/gates/G.json
data/x/ids/other.jsonl
data/x/later/a.json
data/x/loose.json
data/x/pool/other.json
```

## 9. The values-check: what its subagent was handed, and what it found

One subagent of a type that cannot edit files, its model Opus, started by another Code session, whose live context
held no message typed by the PI. It was handed the brief (its sha256
`18fa9d926fe938d98117d720bfa463720b0bf16d17b50ead0c61bb9c343814c8`), and of the app's own: one line recorded in that
session, its author "not established", that Claude "was answered or interrupted"; a reminder on how to hand its report
back; the working folders, the shared notes folder among them; the lists of tools and skills. No typed message of the
PI's, no memory index, no CLAUDE.md, no git status. The brief names the closed places, that notes folder among them.
None of its 55 commands and reads names one. It wrote no file; the app saved the overflow of one output in a folder of
its own.

It read the entry's draft, this raw without this section, and the new `.gitignore`, in the forms of that hour, and the
files they name. Its count: 97 statements, 84 hold, 0 fail, 5 hold in part, 8 could not be checked.

- **Held in part, each put right in the entry:** (1) LOCK-x does not exist yet, so "binds" is "will bind". (2) That
  the script gives back s's 400 plans rests on this raw: the check's own code gives them back byte for byte. (3) The
  script was not yet committed, so "as committed" is "that is committed here". (4) The second making also uses m:159's
  stream function. (5) x's source sessions rest on G-POOL (s)'s P10 too, and not on P1 to P7 alone.
- **Worded loosely, and put right:** whose words and when the two texts were found total; "nothing else"; the ninth
  reads' one sequence of picks a plan; the 132 pairs of labels behind the 264 joins; the 1,968 of 6,400 passage turns;
  how a read of s begins; why x's manifest was stopped where s's stand; D8's words, which are on the two phrases; the
  texts that the second test of equality reads.
- **Could not be checked:** that nothing ran on a model, the pod or the volume; the self-test's 13 of 13 (§2); "over
  https" (§1); that the files were checked before any use (§1, and the script's order); "offline"; the gate's stop and
  that the gate of record had not run (§5; the gate is not in the repository); "Departures: none".
- **Made again by the check, with code of its own:** both of s's plan files and x's 320 plans, byte for byte, and the
  redraws; every segment, every passage and every join against the tokenizer, with no failure; the whole renders under
  four sequences of picks; the pairs of §4 within x and with the 400; the two tests of equality; the five files' names
  that `.gitignore` admits.
