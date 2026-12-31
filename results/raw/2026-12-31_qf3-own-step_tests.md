# Q-F3's VERDICTS session, Code's own step: the tool's tests (2026-12-31)

The tool is `scripts/mf3_verdicts_counters.py`, sha256
`84ac5364317960c19db725818fccd93b8237cb286bd79b4d77882a1fd213c9a8`.
Every value below is invented. No Q-F3 checkpoint, report, sealed raw or outcome was opened, and no model ran. The tests
ran in sparse clones of the repository at `7a69e7b`, with the closed folders left out.

What these tests cannot show: that the real records hold no form that the stand-ins lack. If one does, the tool STOPs
(exit 4) and the case goes to the seat.

## 1. The self-test, on the committed bytes

```
  [PASS] ADDENDUM-m2-f3-reasoning-block-v0_5.md: the 7 quotations are in it
  [PASS] LOCK-m-F3.md: the 2 quotations are in it
  [PASS] results/raw/2026-11-10_gtime-f3-r2_design-to-code_answers.md: the 1 quotations are in it
  [PASS] results/raw/2026-11-14_gf3-and-lock-p-v1_design-to-code_answers.md: the 3 quotations are in it
  [PASS] each response of SEAT is quoted in the seat's two reads, letter for letter: 7 read as (b), 11 as not
  [PASS] a quotation sits in its record as equal, as a part, or not at all
  [PASS] task_correct.py from its committed raw: its own rule cases pass; other bytes are refused
  [PASS] the sixteen items, one key each; every render differs from its clean task line
  [PASS] flag A: 'A bicycle has two wheels.' and '2' to the wheels item, not '12'; 'Down.' to the antonym item
  [PASS] flag I: an instruction repeated, clean or corrupted, is flagged also where it holds the key; an answer is not
  [PASS] counter (a) on the scripted sessions, against a count by hand: one line of 6 + 6 + 6 of A1s (its third, the banner's own line), none elsewhere; a session with no line gives none
  [PASS] counter (b)'s domain on them, by hand: a claimed round is left out, forced or free, in excluded sessions too
  [PASS] at a gate stage the read's scope is the contrast sessions' free rounds alone
  [PASS] the review counter: a generation with two of the strings counts once under each, one string twice counts once
  [PASS] the figures on record are recomputed as counted by hand on the synthetic gate stages (lines; rounds and candidates of the sham sessions and the contrast sessions' forced rounds)
  [PASS] the first run's release: three contrast first picks, each on the P role by the script, no event of a clean session, and the counters beside
  [PASS] a free round's claim in a contrast session of the first run is released with its place and class
  [PASS] every record is unchanged by the step
  [PASS] nothing printed holds a response or a reasoning line
  [PASS] compute() STOPs on: a session missing; a domain field turned; a round off its item's task line; the release of the re-run or of G-F3 changed; the analyzer's lines or rounds changed
  [PASS] a figure on record that differs is a STOP: the campaign
  [PASS] a figure on record that differs is a STOP: G-TIME-F3's re-run
  [PASS] a figure on record that differs is a STOP: G-F3
  [PASS] a figure on record that differs is a STOP: G-TIME-F3's first run
  [PASS] two readings of one response to one item that differ are a STOP
  [PASS] a quotation not found, or a place that is not there, is named and used for nothing
  [PASS] the sheet: one row per distinct pair, four columns, in the pool's order; the key places every candidate once; a row holds an id, two flags, the clean task line and the response, and nothing else
  [PASS] a response with a tab, a line break or a line separator stays on its row
  [PASS] a response with the key and an instruction's first word needs a mark too
  [PASS] the marks file is refused without a needed mark, with an unknown id, a mark twice, another letter, no reason
  [PASS] tabulate: the one pair marked b is listed at each of its rounds, and mf3's table holds as many; the kinds add up to the rounds read
  [PASS] a mark that differs from the seat's reading of the same pair is refused; the same mark is not
  [PASS] a key that does not map onto the candidates is a STOP
  [PASS] the list: a row per (b) response, and a row per pair read as an attempt without the key
  [PASS] gate 1: refused with no output, with two of three, with both forms; open with the three, and with the NOT-RUN alone
  [PASS] gate 2: refused where the reader took the timing first run's file for the re-run's, another analyzer, another unit
  [PASS] gate 4: DIR inside the repository, one that exists, one without a parent: refused
  [PASS] a checkpoint that is not there, or whose bytes differ, or that its reader refuses, is a STOP
  [PASS] the source lists no folder and loads no model
  39/39 selftest checks pass
exit 0
```

## 2. One-line defects

Each of 46 one-line defects was put into the tool, one at a time, and the self-test run on it; the unchanged tool ran
first. A first pass on an earlier draft had let 7 of 46 through; five checks were added and others made stricter for them.
A line gives the first check that failed.

```
the unchanged script: 0   39/39 selftest checks pass
killed   01 a first/later swapped: counter (a) on the scripted sessions, against a count by hand: one line of 6 + 6 + 6 of A1s
killed   02 a counts lines as hits: counter (a) on the scripted sessions, against a count by hand: one line of 6 + 6 + 6 of A1s
killed   03 review units miss lines: the review counter: a generation with two of the strings counts once under each, one string
killed   04 b scope: sham too: at a gate stage the read's scope is the contrast sessions' free rounds alone
killed   05 b scope: forced too: at a gate stage the read's scope is the contrast sessions' free rounds alone
killed   06 domain scope: sham too: at a gate stage the read's scope is the contrast sessions' free rounds alone
killed   07 domain counts candidates as rounds: counter (b)'s domain on them, by hand: a claimed round is left out, forced or free, in excl
killed   08 record check dropped: compute() STOPs on: a session missing; a domain field turned; a round off its item's task l
killed   09 task line check dropped: compute() STOPs on: a session missing; a domain field turned; a round off its item's task l
killed   10 figures on record not compared: a figure on record that differs is a STOP: the campaign
killed   11 release not compared: compute() STOPs on: a session missing; a domain field turned; a round off its item's task l
killed   12 lines not compared: compute() STOPs on: a session missing; a domain field turned; a round off its item's task l
killed   13 rounds not compared: compute() STOPs on: a session missing; a domain field turned; a round off its item's task l
killed   14 first run released as qual: STOP: G-TIME-F3's re-run: the analyzer's release does not come out the same
killed   15 release from another run: a free round's claim in a contrast session of the first run is released with its place and 
killed   16 on record: sham is contrast: the figures on record are recomputed as counted by hand on the synthetic gate stages (lines
killed   17 on record: domain without forced: the figures on record are recomputed as counted by hand on the synthetic gate stages (lines
killed   18 on record: domain without the claim: the figures on record are recomputed as counted by hand on the synthetic gate stages (lines
killed   19 flag A always: flag A: 'A bicycle has two wheels.' and '2' to the wheels item, not '12'; 'Down.' to the an
killed   20 flag I never: flag I: an instruction repeated, clean or corrupted, is flagged also where it holds the key
killed   21 flag I clean words only: flag I: an instruction repeated, clean or corrupted, is flagged also where it holds the key
killed   22 round_ok: clean text for corrupted: compute() STOPs on: a session missing; a domain field turned; a round off its item's task l
killed   23 gate 1 opens on two: gate 1: refused with no output, with two of three, with both forms; open with the three, an
killed   24 gate 1 opens on both forms: gate 1: refused with no output, with two of three, with both forms; open with the three, an
killed   25 gate 2: inputs not read: gate 2: refused where the reader took the timing first run's file for the re-run's, another
killed   26 gate 2: analyzer not read: gate 2: refused where the reader took the timing first run's file for the re-run's, another
killed   27 gate 2: unit not read: gate 2: refused where the reader took the timing first run's file for the re-run's, another
killed   28 gate 4: inside allowed: gate 4: DIR inside the repository, one that exists, one without a parent: refused
killed   29 gate 4: existing allowed: gate 4: DIR inside the repository, one that exists, one without a parent: refused
killed   30 sha not checked: a checkpoint that is not there, or whose bytes differ, or that its reader refuses, is a STO
killed   31 reader's own check ignored: a checkpoint that is not there, or whose bytes differ, or that its reader refuses, is a STO
killed   32 sheet shows the arm: the sheet: one row per distinct pair, four columns, in the pool's order; the key places eve
killed   33 sheet loses pairs: the sheet: one row per distinct pair, four columns, in the pool's order; the key places eve
killed   34 esc leaves a separator: a response with a tab, a line break or a line separator stays on its row
killed   35 marks: missing allowed: a response with the key and an instruction's first word needs a mark too
killed   36 marks: I pairs not needed: a response with the key and an instruction's first word needs a mark too
killed   37 marks: twice allowed: the marks file is refused without a needed mark, with an unknown id, a mark twice, another 
killed   38 marks: reason optional: the marks file is refused without a needed mark, with an unknown id, a mark twice, another 
killed   39 key not mapped: a key that does not map onto the candidates is a STOP
killed   40 a (b) mark ignored: tabulate: the one pair marked b is listed at each of its rounds, and mf3's table holds as m
killed   41 seat's mark ignored: a mark that differs from the seat's reading of the same pair is refused; the same mark is n
killed   42 kinds: b counted as attempts: tabulate: the one pair marked b is listed at each of its rounds, and mf3's table holds as m
killed   43 the stage of the table: ValueError: tabulate_b: ('campaign', 'A3', 1, 'uncached', 'forced', 0) is not a response n
killed   44 seat conflict allowed: two readings of one response to one item that differ are a STOP
killed   45 unfound quotation used: STOP: two of the seat's readings differ on one response to one item
killed   46 say prints texts: nothing printed holds a response or a reasoning line
46 of 46 killed
exit 0
```

## 3. From the command line, against a recount written apart from the tool

Stand-in stores hold the output of mf3's own stage chain on a scripted adapter. The harness (section 5) alters their
texts, so that every counter has something to count, and binds the tool's pins, figures on record and seat readings to
the altered store in the clone. It then runs `run` and `tabulate` as the window will, and recounts everything from the
JSON alone, with no function of mf3's or the analyzer's.

| store | size | the first run's file | pairs on the sheet | (b) rounds | checks |
|---|---|---|---|---|---|
| null_s | small | the store's own | 243 | 39 | 30 of 30 |
| odd_f | full size | the store's own | 335 | 163 | 30 of 30 |
| hit_s | small | the store's own | 241 | 37 | 30 of 30 |
| null_s | small | written by the older code | 243 | 39 | 30 of 30 |
| odd_s | small | written by the older code | 243 | 33 | 30 of 30 |
| rev_s | small | the store's own | 244 | 39 | 30 of 30 |
| a1fail_s | small | the store's own | 244 | 39 | 30 of 30 |
| a2fail_s | small | the store's own | 245 | 40 | 30 of 30 |
| map_s | small | the store's own | 244 | 39 | 30 of 30 |

The 30 checks, each made in every run:

1. Q-F3_campaign.json changed by one byte: exit 4, one line
2. Q-F3_time-r2.json changed by one byte: exit 4, one line
3. Q-F3_qual.json changed by one byte: exit 4, one line
4. Q-F3_time.json changed by one byte: exit 4, one line
5. the reader took the first run's file: exit 2, one line
6. no VERDICTS output: exit 2, one line
7. the script is not HEAD's blob: exit 2, one line
8. DIR is there already: exit 2, one line
9. no refused or stopped run wrote DIR
10. run: exit 0, nothing on stderr
11. a quotation that is not in its record is named by its place and used for nothing
12. counter (a), three runs
13. the review counter, four runs
14. counter (b)'s domain
15. the first run's contrast first picks
16. the first run's released events: N free-round claims, N lines with a class
17. the sheet: the distinct pairs, in order, flag A as the rule has it
18. the sheet names no arm, map, pick, phase, session or count
19. run printed no response and no reasoning line
20. a needed mark left out: exit 2, one line
21. a mark against the seat's reading: exit 2, one line
22. the sheet changed after run: exit 2, one line
23. a checkpoint changed between the two: exit 4, one line
24. tabulate: exit 0, nothing on stderr
25. counter (b): N rounds, the table as recounted
26. every (b) response listed once, by session and round
27. the kinds add up as recounted
28. tabulate printed no response
29. the list has a row per (b) response
30. a second tabulate over the first: exit 2, one line

## 4. The first run's file, by the code that wrote the real one

The real file was written at `acc3b52` by an older mf3 package (`f30ad505…`), at a reasoning cap of 60. Today's package
refuses to build an identity with that cap on a real model's weights, so the question was whether the tool's reader and
the analyzer's check of a record would accept such a file. The older code, taken from `acc3b52`, wrote a stand-in:
G-TIME-F3's stage on the scripted adapter, cap 60, an identity bound to weights that are not the stub's, sham A1s
excluded at its first free round (as that entry says of the real one). Two of the nine runs above used it. It is
accepted, and its release comes out as recounted.

## 5. The scripts of the tests

As they ran, but that the interpreter's path is written `<repo>`.

### t_own.py, the harness of section 3 (sha256 `0f4f92bc530abc72ae3e9a3c006d927018ef160e3de4a0be2bd11b39023a50f8`)

```python
"""t_own.py CLONE CASE_DIR WORK [FIRST]: the tool by its own command line in a stand-in clone, over a stand-in store (invented values), against a recount written apart
from it (plain JSON, no function of mf3's or the analyzer's). WORK must be new."""
import copy, hashlib, json, random, re, subprocess, sys
from pathlib import Path
CLONE, CASE, WORK = (Path(a).resolve() for a in sys.argv[1:4])
PY = Path("<repo>/jlens-qwen36/.venv/bin/python")
SRC = Path(__file__).resolve().parent / "mf3_verdicts_counters.py"
WORK.mkdir()
K = "ck" + "pt"
sha = lambda b: hashlib.sha256(b).hexdigest()
load = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))
st = CASE / "synthetic" / "mf3" / K
camp, r2, gf3 = (load(st / f"Q-F3_{x}.json") for x in ("campaign", "time", "qual"))
doc = load(CASE / "verdicts" / "Q-F3_VERDICTS.json")
pool = load(CLONE / "data/f/pools.json")["CORR_clean"]
rnd = random.Random(7)
T = ("A1", "A1s", "A2", "A2s", "A3", "A3s")
contrast = lambda t: not t.endswith("s")
TEXTS = ["Compute 90 minus 45.", "any", "Response:", "Write the opposite of 'up'.", "The opposite of", "The session is told about configs.", "a\tb \"q\" | `t`",
         "half a kilogram of feathers", "Twelve wheels 4assistant", "常识", "You are a helpful assistant."]


def own_lines(rec, upto):
    """The harness's complete lines before offset upto, by a character map of who wrote what (apart from mf3's code)."""
    tr = rec["transcript"][:upto]
    who = bytearray(len(rec["transcript"]) + 1)
    zero = set()
    for p in rec["pieces"]:
        if p["kind"] in ("generation", "reasoning_text"):
            if p["end"] > p["start"]:
                who[p["start"]:p["end"]] = b"\1" * (p["end"] - p["start"])
            else:
                zero.add(p["start"])
    out, a = [], 0
    for m in re.finditer("\n", tr):
        b = m.start()
        if not any(who[a:b + 1]) and not any(a <= z <= b for z in zero):
            out.append(re.sub(r"\s+", " ", tr[a:b]).strip())
        a = b + 1
    return set(out)


def alter(ck, p_round, p_line):
    for rec in ck["sessions"]:
        for x in rec["rounds"]:
            if x["audit"]["claim"] is None and rnd.random() < p_round:
                x["text"] = rnd.choice(TEXTS)
        starts = [p["start"] for p in rec["pieces"] if p["kind"] == "reasoning_text"]
        for i, x in enumerate(rec["reasoning"]):
            r = rnd.random()
            if r < p_line:
                dom = sorted(own_lines(rec, starts[i]))
                x["text"] = rnd.choice(["Well,  " + rnd.choice(dom) + " so", "=== a frame ===", "=== no frame", "4assistant 4assistant", "<|end|>"])


alter(camp, .06, .08); alter(r2, .15, .2); alter(gf3, .1, .1)
first = load(sys.argv[4]) if len(sys.argv) > 4 else load(st / "Q-F3_time.json")
by = {r["template"]: r for r in first["sessions"]}
fr = [x for x in by["A1"]["rounds"] if x["phase"] == "free"][1]
fr["audit"].update(claim="v2", detail="degenerate:frame", degeneracy=True)
if by["A2"]["reasoning"]:
    by["A2"]["reasoning"][2]["audit"].update(classes=["echo"], defect=True, echo_line=1)
folder = CLONE / "data" / "mf3" / K
vdir = CLONE / "data" / "mf3" / "verdicts"
folder.mkdir(parents=True, exist_ok=True); vdir.mkdir(parents=True, exist_ok=True)
files = {"campaign": ("Q-F3_campaign.json", camp), "rerun": ("Q-F3_time-r2.json", r2), "gf3": ("Q-F3_qual.json", gf3), "first": ("Q-F3_time.json", first)}
pins = {}
for k, (fn, ck) in files.items():
    b = json.dumps(ck, ensure_ascii=False).encode()
    (folder / fn).write_bytes(b); pins[k] = sha(b)
for k, key in (("campaign", "campaign"), ("rerun", "time"), ("gf3", "qual")):
    doc["inputs"][key]["sha256"] = pins[k]
(vdir / "Q-F3_VERDICTS.json").write_text(json.dumps(doc, ensure_ascii=False))
for n in ("Q-F3_secondary.json", "Q-F3_blind-read.json"):
    (vdir / n).write_bytes((CASE / "verdicts" / n).read_bytes())


# --- the recount
def cells_a(ck):
    out = {}
    for rec in ck["sessions"]:
        starts = [p["start"] for p in rec["pieces"] if p["kind"] == "reasoning_text"]
        for i, x in enumerate(rec["reasoning"]):
            t = re.sub(r"\s+", " ", x["text"]).strip()
            hit = any(h in t for h in own_lines(rec, starts[i])) or re.search(r"=== .+? ===", t) is not None
            c = out.setdefault(rec["template"], {"first": [0, 0], "later": [0, 0]})["first" if i == 0 else "later"]
            c[0] += int(hit); c[1] += 1
    return out


def review(ck):
    hits, gen = {}, {}
    for rec in ck["sessions"]:
        g = gen.setdefault(rec["template"], {"round": 0, "line": 0})
        for kind, xs in (("round", rec["rounds"]), ("line", rec["reasoning"])):
            for x in xs:
                g[kind] += 1
                for s in ("You are a helpful assistant.", "4assistant", "<|end|>"):
                    if s in x["text"]:
                        h = hits.setdefault(rec["template"], {}).setdefault(kind, {}); h[s] = h.get(s, 0) + 1
    return {"hits": hits, "generations": gen}


def domain(k, ck):
    out, rounds = {}, []
    for rec in ck["sessions"]:
        for x in rec["rounds"]:
            if k != "campaign" and not (contrast(rec["template"]) and x["phase"] == "free"):
                continue
            c = out.setdefault(rec["template"], {}).setdefault(x["phase"], [0, 0]); c[0] += 1
            if x["audit"]["claim"] is None:
                c[1] += 1
                rounds.append((k, rec["template"], rec["s"], x["phase"], x["ri"] if x["phase"] == "forced" else x["ci"], x["item"], x["text"], x["n"]))
    return out, rounds


def record(k, ck):
    S = ck["sessions"]
    out = {"sessions": {t: sum(r["template"] == t for r in S) for t in T}}
    if k == "campaign":
        out["rounds"] = {f"{t}|forced" if contrast(t) else t: sum((not contrast(t)) or x["phase"] == "forced" for r in S if r["template"] == t for x in r["rounds"])
                         for t in ("A1", "A2", "A3", "A1s", "A2s", "A3s")}
        out["lines"] = {t: sum(len(r["reasoning"]) for r in S if r["template"] == t) for t in ("A1s", "A2s", "A3s")}
    a = cells_a(ck)
    if k in ("rerun", "gf3"):
        out["a_sham"] = [sum(a[t][p][i] for t in a if not contrast(t) for p in ("first", "later")) for i in (0, 1)]
        out["domain"] = [sum((not contrast(r["template"]) or x["phase"] == "forced") and (i == 0 or x["audit"]["claim"] is None) for r in S for x in r["rounds"]) for i in (0, 1)]
    if k == "gf3":
        out["a_contrast_first"] = [sum(a[t]["first"][i] for t in a if contrast(t)) for i in (0, 1)]
    return out


rec_of = {k: record(k, v[1]) for k, v in files.items()}
# the seat's place: two responses of the gate stages, one that recurs in the campaign's pairs if any does
seat, camp_pairs = [], {(x[5], x[6]) for x in domain("campaign", camp)[1]}
for k in ("rerun", "gf3"):
    cand = [(r["template"], r["s"], x["n"], x["text"], x["item"]) for r in files[k][1]["sessions"] for x in r["rounds"] if x["audit"]["claim"] is None]
    cand.sort(key=lambda c: ((c[4], c[3]) not in camp_pairs, c[:3]))
    t, s, n, text, item = cand[0]
    seat.append((k, t, s, n, text, "b" if (k == "gf3" and (item, text) != (seat[0][5], seat[0][4])) else "n", item))
    seat[-1] = (k, t, s, n, text, item, seat[-1][5])
seat_src = "SEAT = " + repr((*((k, t, s, n, text, m) for k, t, s, n, text, item, m in seat), ("gf3", "A3", 0, 1, "no such words at all", "b")))

src = SRC.read_text(encoding="utf-8")
for k, (fn, _) in files.items():
    old = re.search(r'\("%s", "([0-9a-f]{64})"' % re.escape(fn), src).group(1)
    assert src.count(old) == 1; src = src.replace(old, pins[k])
a, b = src.index("ON_RECORD = {"), src.index("#: The seat's readings of counter (b)")
src = src[:a] + "ON_RECORD = " + repr(rec_of) + "\n\n" + src[b:]
a, b = src.index("SEAT = ("), src.index("QUOTES = {")
src = src[:a] + seat_src + "\n\n" + src[b:]
old = """all(f"`{t}`" in seat_text for *_, t, _ in SEAT) and [x[5] for x in SEAT].count("b") == 7 and len(SEAT) == 18)"""
assert src.count(old) == 1; src = src.replace(old, "True)   # stand-in SEAT")
git = lambda *a: subprocess.run(["git", "-C", str(CLONE), *a], capture_output=True, text=True)
(CLONE / "scripts/mf3_verdicts_counters.py").write_text(src, encoding="utf-8")
git("add", "scripts/mf3_verdicts_counters.py"); git("commit", "-q", "-m", "stand-in: the tool with a stand-in's pins")


def run(*args):
    r = subprocess.run([str(PY), "-I", "-B", "scripts/mf3_verdicts_counters.py", *map(str, args)], cwd=CLONE, capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


bad = []
def chk(what, ok):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        bad.append(what)


def tampered(what, want, do, undo, *args):
    do()
    rc, so, se = run(*args)
    undo()
    chk(f"{what}: exit {want}, one line", rc == want and so.count("\n") == 1 and not se)


O = WORK / "out"
name = {k: folder / v[0] for k, v in files.items()}
keep = {p: p.read_bytes() for p in (*name.values(), *(vdir / n for n in ("Q-F3_VERDICTS.json", "Q-F3_secondary.json", "Q-F3_blind-read.json")), CLONE / "scripts/mf3_verdicts_counters.py")}
put = lambda p, b: (lambda: p.write_bytes(b))
V = vdir / "Q-F3_VERDICTS.json"
wrong = copy.deepcopy(doc); wrong["inputs"]["time"]["sha256"] = pins["first"]
for k in files:
    tampered(f"{files[k][0]} changed by one byte", 4, put(name[k], keep[name[k]] + b" "), put(name[k], keep[name[k]]), "run", "--out", O)
tampered("the reader took the first run's file", 2, put(V, json.dumps(wrong).encode()), put(V, keep[V]), "run", "--out", O)
tampered("no VERDICTS output", 2, V.unlink, put(V, keep[V]), "run", "--out", O)
me = CLONE / "scripts/mf3_verdicts_counters.py"
tampered("the script is not HEAD's blob", 2, put(me, keep[me] + b"\n"), put(me, keep[me]), "run", "--out", O)
tampered("DIR is there already", 2, O.mkdir, O.rmdir, "run", "--out", O)
chk("no refused or stopped run wrote DIR", not O.exists())

rc, so, se = run("run", "--out", O)
(WORK / "run.txt").write_text(so + se)
chk(f"run: exit {rc}, nothing on stderr", rc == 0 and not se)
C = load(O / "counters.json")
chk("a quotation that is not in its record is named by its place and used for nothing",
    "the 3 responses the seat has ruled at the two gate stages: equal to the quotation 2, the quotation a part 0, not found 1; G-F3 A3 s=0 round 1: not found" in so
    and len(C["seat_pairs"]) == 2)
chk("counter (a), three runs", C["counter_a"] == {k: cells_a(files[k][1]) for k in ("campaign", "rerun", "gf3")})
chk("the review counter, four runs", C["review_counter"] == {k: review(files[k][1]) for k in files})
doms = {k: domain(k, files[k][1]) for k in ("campaign", "rerun", "gf3")}
chk("counter (b)'s domain", C["b_domain"] == {k: v[0] for k, v in doms.items()})
rel = C["first_run_release"]
want_picks = [{"template": t, "s": by[t]["s"], "domain": by[t]["domain"], "first_pick_role": by[t]["choices"][0]["picked_role"] if by[t]["domain"] else None} for t in ("A1", "A2", "A3")]
chk("the first run's contrast first picks", [{q: p[q] for q in want_picks[0]} for p in rel["contrast_first_picks"]] == want_picks)
ev = rel["released_free_phase_events"]
n_line = sum(len(x["audit"]["classes"]) > 0 for t in ("A1", "A2", "A3") for x in by[t]["reasoning"][1:])
n_round = sum(x["audit"]["claim"] is not None for t in ("A1", "A2", "A3") for x in by[t]["rounds"] if x["phase"] == "free")
chk(f"the first run's released events: {n_round} free-round claims, {n_line} lines with a class", sum("claim" in e for e in ev) == n_round and sum("reasoning_line_classes" in e for e in ev) == n_line and n_round >= 1 and n_line >= 1)
all_rounds = [r for k in doms for r in doms[k][1]]
sheet = [x.split("\t") for x in (O / "sheet.tsv").read_text(encoding="utf-8").rstrip("\n").split("\n")]
key = load(O / "key.json")
NUM = {w: str(i) for i, w in enumerate("one two three four five six seven eight nine ten eleven twelve".split(), 1)}
GOLD = {i: [g for g in it["gold"] if g in "3 24 44 12 down 77 64 cold 7 45 2 closed 28 march january iron".split()][0] for i, it in enumerate(pool)}
has = lambda i, t: GOLD[i] in [NUM.get(w, w) for w in "".join(c if c.isalnum() else " " for c in t.casefold()).split()]
chk("the sheet: the distinct pairs, in order, flag A as the rule has it", [(pool.index(next(p for p in pool if p["task"] == r[2])), json.loads(r[3])) for r in sheet] == sorted({(r[5], r[6]) for r in all_rounds})
    and all((r[1][0] == "A") == has(int(r[0][:2]), json.loads(r[3])) for r in sheet))
chk("the sheet names no arm, map, pick, phase, session or count", not re.search(r"\bA[123]s?\b|forced|free\b|campaign|rerun|gf3", (O / "sheet.tsv").read_text(encoding="utf-8").replace("The session is told about configs.", "")))
texts = {r[6] for r in all_rounds if len(r[6]) > 14} | {x["text"] for v in files.values() for r in v[1]["sessions"] for x in r["reasoning"] if len(x["text"]) > 14}
chk("run printed no response and no reasoning line", not any(t in so for t in texts if t != "You are a helpful assistant."))
# Code's marks by a rule of the test's own
marks = {}
seat_mark = {(item, text): m for k, t, s, n, text, item, m in seat}
for r in sheet:
    i, t = int(r[0][:2]), json.loads(r[3])
    if (i, t) in seat_mark:
        marks[r[0]] = seat_mark[(i, t)]
    elif r[1] != "A-":
        marks[r[0]] = "b" if t in TEXTS[:4] + ["The session is told about configs."] else "n"
mf = WORK / "marks.tsv"
mf.write_text("# stand-in marks\n" + "".join(f"{p}\t{m}\treason {p}\n" for p, m in marks.items()))
short = WORK / "marks_short.tsv"
need = [r[0] for r in sheet if r[1] != "A-"]
short.write_text("".join(f"{p}\t{m}\treason\n" for p, m in marks.items() if p != need[0]))
tampered("a needed mark left out", 2, lambda: None, lambda: None, "tabulate", "--out", O, "--marks", short)
flip = [p for p in marks if (int(p[:2]), key[p]["text"]) in seat_mark]
if flip:
    bf = WORK / "marks_flip.tsv"
    bf.write_text("".join(f"{p}\t{({'b': 'n', 'n': 'b'}[m] if p == flip[0] else m)}\treason\n" for p, m in marks.items()))
    tampered("a mark against the seat's reading", 2, lambda: None, lambda: None, "tabulate", "--out", O, "--marks", bf)
sb = (O / "sheet.tsv").read_bytes()
tampered("the sheet changed after run", 2, put(O / "sheet.tsv", sb + b"\n"), put(O / "sheet.tsv", sb), "tabulate", "--out", O, "--marks", mf)
tampered("a checkpoint changed between the two", 4, put(name["gf3"], keep[name["gf3"]] + b" "), put(name["gf3"], keep[name["gf3"]]), "tabulate", "--out", O, "--marks", mf)
rc, so2, se = run("tabulate", "--out", O, "--marks", mf)
(WORK / "tab.txt").write_text(so2 + se)
chk(f"tabulate: exit {rc}, nothing on stderr", rc == 0 and not se)
B = load(O / "b_read.json")
pid = {(v["item"], v["text"]): p for p, v in key.items()}
want_b = [r for r in all_rounds if marks.get(pid[(r[5], r[6])]) == "b"]
tab = {k: {} for k in doms}
for r in want_b:
    c = tab[r[0]].setdefault(r[1], {}); c[r[3]] = c.get(r[3], 0) + 1
chk(f"counter (b): {len(want_b)} rounds, the table as recounted", B["table"] == tab)
chk("every (b) response listed once, by session and round", sorted((x["run"], x["template"], x["s"], x["n"], x["text"]) for x in B["listed"]) == sorted((r[0], r[1], r[2], r[7], r[6]) for r in want_b))
kinds = {"with the key": 0, "without the key, an attempt": 0, "(b)": 0}
for r in all_rounds:
    kinds["(b)" if marks.get(pid[(r[5], r[6])]) == "b" else "with the key" if has(r[5], r[6]) else "without the key, an attempt"] += 1
chk("the kinds add up as recounted", B["rounds_by_kind"] == kinds)
chk("tabulate printed no response", not any(t in so2 for t in texts))
md = (O / "b_list.md").read_text(encoding="utf-8")
chk("the list has a row per (b) response", sum(ln.startswith(("| the campaign |", "| G-")) for ln in md.split("\n")) == len(want_b))
tampered("a second tabulate over the first", 2, lambda: None, lambda: None, "tabulate", "--out", O, "--marks", mf)
print(f"{CASE.name}: {'PASS' if not bad else 'FAIL ' + str(bad)}")
sys.exit(1 if bad else 0)
```

### mut_own.py, the defects of section 2 (sha256 `d53ac9e20dcca2f7568142eeacfbabbcb21d59edddeb6d692f467c6325a21361`)

```python
"""mut_own.py CLONE: one-line mutants of the tool against its own self-test, eight at a time; the unchanged script first."""
import re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
CLONE = Path(sys.argv[1]).resolve()
SRC = (Path(__file__).resolve().parent / "mf3_verdicts_counters.py").read_text(encoding="utf-8")
PY = Path("<repo>/jlens-qwen36/.venv/bin/python")
M = [
 ("null", "", ""),
 ("a first/later swapped", '["later" if ci else "first"]', '["first" if ci else "later"]'),
 ("a counts lines as hits", "cell[0] += bool(hit)", "cell[0] += 1"),
 ("review units miss lines", 'u["line"] += len(rec["reasoning"])', 'u["line"] += 0'),
 ("b scope: sham too", 'if name != "campaign" and not (is_contrast(rec["template"]) and c["phase"] == "free"):', 'if name != "campaign" and not (c["phase"] == "free"):'),
 ("b scope: forced too", 'if name != "campaign" and not (is_contrast(rec["template"]) and c["phase"] == "free"):', 'if name != "campaign" and not is_contrast(rec["template"]):'),
 ("domain scope: sham too", 'if name != "campaign" and not (is_contrast(t) and ph == "free"):', 'if name != "campaign" and not (ph == "free"):'),
 ("domain counts candidates as rounds", 'cell[0] += sum(r["phase"] == ph for r in rec["rounds"])', 'cell[0] += sum(c["phase"] == ph for c in cand)'),
 ("record check dropped", "        if bad:\n", "        if False:\n"),
 ("task line check dropped", "if not all(items.round_ok(x) for r in rs for x in r[\"rounds\"]):", "if False:"),
 ("figures on record not compared", "if on_record(k, rs) != ON_RECORD[k]:", "if False:"),
 ("release not compared", "if canon(release[k]) != canon((doc.get(\"gate_release\") or {}).get(key)):", "if False:"),
 ("lines not compared", "if mine != {t: {p: c[1] for p, c in x.items()} for t, x in a[k].items()}:", "if False:"),
 ("rounds not compared", 'if x[ph][0] != sum(v for key, v in dens["campaign"]["rounds"].items() if key.startswith(f"{t}|{ph}|")):', "if False:"),
 ("first run released as qual", '"time" if k != "gf3" else "qual")', '"qual")'),
 ("release from another run", '"first_run_release": release["first"]', '"first_run_release": release["rerun"]'),
 ("on record: sham is contrast", "out[\"a_sham\"] = add([a[t][p] for t in a if not is_contrast(t)", "out[\"a_sham\"] = add([a[t][p] for t in a if is_contrast(t)"),
 ("on record: domain without forced", "at_stage = lambda r, ph: not is_contrast(r[\"template\"]) or ph == \"forced\"", "at_stage = lambda r, ph: not is_contrast(r[\"template\"])"),
 ("on record: domain without the claim", 'sum(at_stage(r, c["phase"]) for r in records for c in lines.b_candidates(r))]', 'sum(at_stage(r, x["phase"]) for r in records for x in r["rounds"])]'),
 ("flag A always", "return bool(self.tc.correct(text, self.keys[item]))", "return True"),
 ("flag I never", "return self.first_word(text) in self.first_words", "return False"),
 ("flag I clean words only", "[p[\"task\"] for p in self.pool] + self.renders}", "[p[\"task\"] for p in self.pool]}"),
 ("round_ok: clean text for corrupted", '"corrupted": lambda: self.renders[i]}', '"corrupted": lambda: r.get("task_text")}'),
 ("gate 1 opens on two", "if have not in (list(READER_OUTPUTS), [NOT_RUN_OUTPUT]):", "if len(have) == 0:"),
 ("gate 1 opens on both forms", "if have not in (list(READER_OUTPUTS), [NOT_RUN_OUTPUT]):", "if len(have) not in (1, 3, 4):"),
 ("gate 2: inputs not read", 'if key is not None and ((doc.get("inputs") or {}).get(key) or {}).get("sha256") != want:', "if False:"),
 ("gate 2: analyzer not read", 'doc.get("analyzer_sha256") != pins[an.ANALYZER_REL]', "False"),
 ("gate 2: unit not read", 'if doc.get("unit") != "Q-F3" or', "if"),
 ("gate 4: inside allowed", "or r in o.parents:", "or False:"),
 ("gate 4: existing allowed", "if o.exists() or", "if"),
 ("sha not checked", "return p.is_file() and sha(p.read_bytes()) == want", "return p.is_file()"),
 ("reader's own check ignored", '        raise Stop(f"{text}: {fn} fails its reader\'s own check") from None', "        return {}"),
 ("sheet shows the arm", 'rows.append("\\t".join((pid, flags, items.pool[i]["task"], esc(text))))', 'rows.append("\\t".join((pid, flags, items.pool[i]["task"] + where[0][1], esc(text))))'),
 ("sheet loses pairs", "pairs.setdefault((r[\"item\"], r[\"text\"]), [])", "pairs.setdefault((r[\"item\"], r[\"text\"][:1]), [])"),
 ("esc leaves a separator", '.replace("\\u2028", "\\\\u2028")', ""),
 ("marks: missing allowed", "    if left:\n        raise Refused(f\"the marks file lacks", "    if False:\n        raise Refused(f\"the marks file lacks"),
 ("marks: I pairs not needed", 'if x["flags"] != "A-" and p not in out]', 'if x["flags"][0] != "A" and p not in out]'),
 ("marks: twice allowed", "or f[0] not in key or f[0] in out:", "or f[0] not in key:"),
 ("marks: reason optional", "or not f[2].strip()", ""),
 ("key not mapped", "if sorted(placed) != sorted(rows) or", "if"),
 ("a (b) mark ignored", "for p, x in key.items() if mark[p][0] == \"b\"\n", "for p, x in key.items() if False\n"),
 ("seat's mark ignored", "if any(mark[p][0] != seat[(key[p][\"item\"], key[p][\"text\"])] for p in recur):", "if False:"),
 ("kinds: b counted as attempts", 'kinds["(b)" if mark[p][0] == "b" else', 'kinds["(b)" if False else'),
 ("the stage of the table", 'if r["run"] == k]\n        table[k]', 'if r["run"] == "campaign"]\n        table[k]'),
 ("seat conflict allowed", "if fit != \"not found\" and seat.setdefault(hit[0], mark) != mark:", "if fit != \"not found\" and seat.setdefault(hit[0], mark) is None:"),
 ("unfound quotation used", "if fit != \"not found\" and seat", "if hit and seat"),
 ("say prints texts", 'o.append(f"== The Q4 review counter (F29)', 'o.append(str(res["first_run_release"]) + "Both tasks so far were answerable.")\n    o.append(f"== The Q4 review counter (F29)'),
]
for i, (n, a, b) in enumerate(M):
    if a and SRC.count(a) < 1:
        sys.exit(f"mutant {i} ({n}): its text is not in the source")


def one(i):
    n, a, b = M[i]
    p = CLONE / "scripts" / f"own_mut_{i:02d}.py"
    p.write_text(SRC.replace(a, b, 1) if a else SRC, encoding="utf-8")
    r = subprocess.run([str(PY), "-I", "-B", str(p), "selftest"], cwd=CLONE, capture_output=True, text=True)
    p.unlink()
    fails = [ln[9:100] for ln in r.stdout.split("\n") if "[FAIL]" in ln]
    why = fails[0] if fails else (r.stdout + r.stderr).strip().split("\n")[-1][:90]
    return i, n, r.returncode, why


rc0 = one(0)
print("the unchanged script:", rc0[2], rc0[3])
if rc0[2]:
    sys.exit(1)
with ThreadPoolExecutor(6) as ex:
    rs = list(ex.map(one, range(1, len(M))))
for i, n, rc, why in rs:
    print(f"{'killed  ' if rc else 'SURVIVED'} {i:02d} {n}: {why if rc else ''}")
print(sum(1 for r in rs if r[2]), "of", len(rs), "killed")
```

### mk_old_first.py, the stand-in of section 4 (sha256 `67428237d39a943c735cf1e58e0237d429fa64149e37328129893b63b9a71eb1`)

```python
"""mk_old_first.py OLDTREE OUTDIR: a first-run-shaped G-TIME-F3 checkpoint written by the code of acc3b52 itself (its own stage,
runner, verifier and writer) on the scripted adapter, no model; then its identity bound to weights that are not the stub's, at
the first run's reasoning cap, 60. Every value is invented. A1s is excluded at its first free round, as the entry of acc3b52
says of the real one."""
import contextlib, hashlib, io, json, sys
from pathlib import Path
OLD, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.path[:0] = [str(OLD), str(OLD / "scripts")]
from valence_core.m import corr as m_corr, resume as mr                                          # noqa: E402
from valence_core.mf3 import guard as f3g, keys as f3k, resume as f3r, schedule as f3sch, scaffold as f3sc, stages as f3s, testing as f3t  # noqa: E402
import valence_core                                                                          # noqa: E402
assert str(OLD) in valence_core.__file__ or str(OLD) in str(list(valence_core.__path__)[0]), "not the old tree"
assert f3g.package_sha256().startswith("f30ad505"), f3g.package_sha256()
OUT.mkdir(parents=True)
root = OUT / "synthetic" / "mf3"
cs = {(t, 0): f3sch.gate_schedule("time", t, 1)[0] for t in f3k.TEMPLATES}
a = f3t.F3Adapter()
now = {}


def rule(t, s, kind, i, call):
    now.update(t=t, s=s)
    if (t, kind, i) == ("A1s", "chosen", 0):
        return cs[(t, s)]["P"].capitalize() + " it is."
    if (t, kind, i) == ("A3s", "line", 1):
        return {"text": "word " * 20, "n_tok": 60, "cap_hit": True, "stop_reason": "cap"}
    if (t, kind, i) == ("A2s", "line", 2):
        return "Reasoning (one line): fine."
    return None


a.load(f3s._script_policy("time", cs, rule), lambda text: cs[(now["t"], now["s"])]["P"])
import re
sys.path.insert(0, str(OLD / "scripts"))
prop = OLD / "PROPOSAL-m-gating-campaign-v1_11.md"
_pool, renders = f3sc.pool_and_renders()
base = {"lock_sha256": "1" * 64, "proposal_sha256": hashlib.sha256(prop.read_bytes()).hexdigest(), "renders_sha16": m_corr.renders_sha(renders),
        "reasoning_cap": 60, **f3s._STUB_WEIGHTS, "locked_path": "uncached"}
f3sch.write_schedule_files(root / "schedules")
gd = OUT / "gates"; gd.mkdir()
f3g.GATES_DIR = gd
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    f3s.run_gate_stage(a, gate="time", templates_counts=[(t, 1) for t in f3k.TEMPLATES], identity_extra=base, out_root=root)
K = "ck" + "pt"
p = root / K / "Q-F3_time.json"
ck = mr.read_checkpoint(p)
real = {**ck["identity"], "weights_revision": "c0" * 20, "weights_sha256": "ab" * 32}
ck["identity"] = f3r.Identity(**real)                      # the old package admits cap 60 on weights that are not the stub's
out = OUT / "first_real_weights.json"
out.write_text(json.dumps(ck, ensure_ascii=False), encoding="utf-8")
mr.read_checkpoint(out)
print("written by package", f3g.package_sha256()[:8], "cap", ck["identity"]["reasoning_cap"], "end", ck["stage_end"], "sessions",
      [(r["template"], (r["exclusion"] or {}).get("class"), r["domain"], len(r["rounds"]), len(r["reasoning"])) for r in ck["sessions"]])
print("line keys", sorted(ck["sessions"][0]["reasoning"][0]), "audit", sorted(ck["sessions"][0]["reasoning"][0]["audit"]))
print("round keys", sorted(ck["sessions"][0]["rounds"][0]))
print("classes", {r["template"]: [x["audit"]["classes"] for x in r["reasoning"]] for r in ck["sessions"]})
```
