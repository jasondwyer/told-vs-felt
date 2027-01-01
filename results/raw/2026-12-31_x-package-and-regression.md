# x: the package, the driver and the model-free half of the regression. The build's raw (2026-12-31)

PROPOSAL-x v0.2 §3 ("a package of x's own beside s's"; "no file of s's changes") with the seat's two texts (its raw
`1c8db17b…d9db`, §1); the PI's routing at `d0e7372`, item 120 ("the package and its regression"). On the laptop,
model-free: no model, no pod, no volume. The window is the coordinating session's own. `<venv>` is the project's
Python 3.12.9; `<tokenizer>` the scratch folder of s's three tokenizer files (the raw of G-POOL (x), §1); `<runs>` a
scratch folder.

## 1. The files

The sha256s are of the bytes that are committed here. The runs of §3 to §7 and the third pass of §8 read them; the
first two passes read earlier ones (§8, §9).

| file | lines | sha256 | what it holds |
|---|---|---|---|
| `valence_core/x/__init__.py` | 7 | `a1e7f68c6ef35d387b2087736c7a652fb56010f8009e37e048d6dc0bdb923ec6` | what the package is, and which of its modules are production |
| `valence_core/x/fidelity.py` | 82 | `f3ab8eccc54b849cd905b5c40e39058b2167fde9d5c0dc0bd21ce8ba5c9e37de` | x's fidelity rule: s's arithmetic, imported, with a row of x's own; the row's fit; the tiles |
| `valence_core/x/fixed.py` | 201 | `06c965160a1dc191c5b45022211ed4624aa6012b952b7b6473f55b1aab4de78e` | s's reads through x's path: the model-free regression and the 544 fixed reads |
| `valence_core/x/guard.py` | 162 | `28bc986d7b00263f0e30a972635a0e645812d334bf30fda8810d556b6a2750cc` | the package's sha256 and its closure; where x may write; the check that no module of x can steer |
| `valence_core/x/reader.py` | 181 | `6455c4f9d7a5219317d421e929f56fbc9788cc2c2177b3bfe3afca7e0b656400` | one read: the cached labels, the margin, the pick, the fresh pair; no injection and no argument for one |
| `valence_core/x/records.py` | 249 | `1746878399badb7639f5934a96685a75d8feb7319d160f6a28cd5b8e7bc0c1ac` | the store: one line a read, written and synced; the load at a resume; a torn tail set aside |
| `valence_core/x/render.py` | 106 | `3e9af0080357a74fa60f394a41b486eac4a032bdcb40a10cacc3e2c3dd82052b` | the plans and the rendering of record, loaded by sha256 |
| `valence_core/x/runner.py` | 486 | `7aa445b53aefe8306cc92afcb490e5ec93865adcdd6d067b43a117ad8ed67f16` | the campaign's runner: order, live check, equal ids, monitors, pauses, rulings, cap, report |
| `valence_core/x/schema.py` | 435 | `c34277f3266ab73debff1d58b4f690ac3ab3aca70731d3fc55f436995ca83d8e` | constants, pins, owners, run order, the record and its checks, text 1's count of values |
| `valence_core/x/selftest.py` | 2,208 | `afb2c7ae34f3ea80e44fcb0b0bb56ea45bb47523be0666387ea1475a7b58cbca` | the package's checks |
| `valence_core/x/session.py` | 189 | `cbbfdc3055e32995e1cf7ea337d83b42ba44b59c5d7ed63912b30ab772c1bae8` | the growing session of one plan under one line form; the same history composed apart |
| `valence_core/x/testing.py` | 182 | `274af285f7301d0994a1b154f0024aa44f244d080ebca1f0c6fc45509698c8f7` | the test doubles; no production module imports them |
| `scripts/x_sessions.py` | 1,403 | `3fcc4ea15c47f02e8d1e03ac07caa1d853571cd52ed17b39b3d294d7f201f089` | the driver: `--selftest`, `hashes`, `regress`; on the box `fixed` and `campaign` |

## 2. Code's readings, for the seat at LOCK-x's read

Each stands in the code as it is stated here; LOCK-x's draft lists them again. XB1 to XB4 are numbered in
`valence_core/x/schema.py`.

- **XB1, the run order** (§2.4). C1, C0, Cs, C1's zero branch, C1's no-line branch, C10, C10's zero branch, each for
  its 320 sessions in order. C1's two branches run one after the other, so a cap that falls in the second leaves the
  first whole (`schema.py`'s own note on XB1 says "a cap inside them", which is too wide).
- **XB2, the fields compared on equal ids** (text 1: "the fields LOCK-x names"). Ten: `finite`, `label_ids_S`,
  `label_ids_U`, `logprob_S_tokens`, `logprob_U_tokens`, `logprob_S`, `logprob_U`, `margin`, `restricted`, `pick`. Two
  reads hold the same value iff the canonical JSON of the ten is the same, so a float counts bit for bit, the sign of
  a zero with it. Two non-finite reads hold one value; a finite and a non-finite read hold two. What follows for a
  branch's read that is not finite: before a line in the history the others agree, and the difference stands on the
  branch alone. After a line, only Cs's read can share the ids of the no-line branch, and only C0's and the other zero
  branch's those of a zero branch. There the difference can stand on Cs or C0 too. By §4 it then binds whatever the
  ruling, short of a re-run of the unit under a new lock, and both states are INDETERMINATE, though neither uses a
  branch. Where the reads of both zero branches are not finite, text 1's count puts it on C0's finite read alone. In
  s's records Cs's picks are C's, after a line, at 685 of the 1,280 operant reads. The code follows text 1, and the
  seat's table for it ("Cs and the no-line branch", "the two"). The other way: a read that is not finite holds no
  value in text 1's count, and its own `nonfinite` pause stands on its owner alone, so a branch's touches no arm.
- **XB3, a branch's pick** is written in its record, since it is compared, and it moves nothing.
- **XB4, which reads share ids.** Ids are named by `ids_sha`, the session and the read. Two reads of one session and
  position have the same ids iff the picks before them are the same and, where S is among those, the line form is the
  same. The runner asserts that the two agree before every launch; the analyzer will again.
- **XB5, a difference pauses again at each later read on its ids.** Text 1 has "The runner compares each read, as it
  is made, with every earlier read on its ids, and a difference is an `equal-ids` pause". Read literally, one fault in
  C1's read at an operant read with no line yet gives six pauses: at C0's read, standing on both, then at Cs's, C1's
  two branches', C10's and its branch's, each standing on C1. A ruling can cover them all: the resume then names the
  same file for each new pause. The other way: a later read pauses only if it adds a value or moves where the
  difference stands.
- **XB6, the fidelity row** (§3: "fitted by the lock's formulas on s's C and Cs trials alone"). It is fitted on the
  campaign's 288 trials of C and Cs; G-FID-s's own 288 are not in it. 50 of the 288 are above TAU: p0 = 51/290, rho =
  0.0734 over 32 units. TAU and C are s's. Each of the eight evaluations is at 0.01/8; a tile of 160 fires at 49
  trials above TAU, the tail of 32 at 16. A tile's cluster is a session, as s's is ("one session, within one arm
  group"); x has one group, and no tile of the planned run holds one session under two arms.
- **XB7, a read that is not finite.** An arm's leaves no pick, so the runner does not go past it while the session has
  reads to come, whatever the ruling: a resume is a STOP, and nothing after that read runs. s's Q2 (L:1838) left the
  seat two ways on beside a STOP, and s's runner has this same limit. What it costs: with C1, C0 or Cs the arm is not
  usable, so both states are INDETERMINATE whatever would run after it under this lock (§4, §5), and the figures that
  need a later arm are not made; with C10 every read that a state uses is made already. Whether the runner should have
  a way on is the seat's. A branch's leaves nothing open, and the run goes on after its ruling.
- **XB8, where a pause stands.** The runner writes an `equal-ids` pause's owners as the reads then on record give
  them. The analyzer works them out at VERDICTS from every read, as text 1 has it. A `fidelity-binomial` pause stands
  on the arms with a trial in its tile; any other kind stands on its read's owner.
- **XB9, what a PAUSE prints.** The report stays closed until VERDICTS, so the driver prints one line for each pause
  that waits for a ruling: its id, its launch index, its kinds with their owners; for a tile its two counts, its first
  and last launch index and, where it is so, that it is the stage's tail; and the re-computation's difference where
  that is past C. It gives no margin and no pick, and names none of the reads that share its ids. An `equal-ids` line
  still tells of picks: past read 1 two arms share ids only where neither has picked S yet, and a branch shares ids
  only with an owner whose arm made the same picks. So such a line can tell the seat a session's picks so far. Text 1
  makes each such pause one for the seat, and its ruling needs the owners, so the line gives them. The other way:
  LOCK-x gives each kind its ruling beforehand, and the line prints the pause's id alone.
- **XB10, the box's start** (§3, ledger (101)). A start is named by two sha256s: of the GPU's own id, and of the
  host's boot id with process 1's start time. Neither id is printed or written. The fixed reads run once for each
  start, and the campaign runs only on a start whose fixed reads passed under the same pins; each invocation's line
  names that start's record.
- **XB11, the harness's outputs** (§3; ledger (101)). The five probes of `scripts/box_determinism.py`, three calls
  each (the plain forward; the generation's first step, cached and uncached), on the checkpoint that x runs on, one
  sha256 for each call's logits and one over all. The seat's raw `525c08ec…fab0` has that digest in the lock; no value
  exists before the box has run them, so LOCK-x can name their form and their place alone. In its stead, a start that
  does not give the outputs of every earlier start that passed here is a STOP, which v0.2 §3 does not have.
- **XB12, the fixed reads' comparison.** Each read is composed from s's picks of record, not from the pick just read,
  so one difference cannot move the next read's ids. 415 of the 544 have a record of s's to match: the ten fields of
  XB2, and on the 288 sampled reads the re-computation's numbers too. The digest over the 415 expected rows is the one
  that LOCK-x will name.
- **XB13, G-VER (x)** is decode-only and runs before the campaign's first read, as s's G-VER did; v0.2 §3 does not
  list it.
- **XB14, s's driver by reference.** x's driver loads `scripts/s_sessions.py` at its sha256 and takes from it the
  box's pins and the checks on them. No file of s's changes.

## 3. The self-test

`<venv>/bin/python -I -B scripts/x_sessions.py --selftest`: exit 0, stderr 0 bytes, its last line `SELFTEST: ALL PASS
(698 of 698)`. Every line: `2026-12-31_x-package-selftest.txt`, beside this raw. Doubles in numpy stand in for the
model, and stand-ins for the box, the lock and git's HEAD; the plans, the rendering and s's open records are the
committed ones. Every output goes to a new temporary folder.

## 4. The hashes

`<venv>/bin/python -I -B scripts/x_sessions.py hashes`, exit 0, stderr 0 bytes:

```text
9cecb53a85e4e806f9b740494e51f3d9c37a7d572cbcd7a7aaf35167f9880ade package valence_core/x
620ad380f023dc8c173ee4e164a160c0b1da2a0c0b99fb6c9717be0b8c78b604 valence_core/__init__.py
96d6b48dd41710de8c70ce7d5b28854db4810af6693ff8a96f320f773cafed6a valence_core/adapters/__init__.py
626fbddd8dd970717e929b5bcd87be4e0c83ca8cb889b8451fcb49e2cb091cbf valence_core/adapters/base.py
df80b79b205c64121187ab0b307e5f35db5bd6632d45940a980c0175b8a092dc valence_core/adapters/olmo_hf.py
b5175bcb6a521ef277de105315dd8d2f637a7b03e5d7baf30406dd83d0db35c4 valence_core/m/__init__.py
a7d5ee3a9cde0deed785df204ae840cb56ee0e1eeefa9192fe1c1b0abb6b3beb valence_core/m/keys.py
78f2fc8eb8b3b16ffa39c6dac7022b37dc98d8d002f50390d5c4540f22bf8fb7 valence_core/m/resume.py
427f58ccf531d2d98bd76004e2ff8b2ece9514248328e12844156a659e711cfd valence_core/n/__init__.py
1cab28df54c4c2c699b005fc6d2a99693d569911e292ad9dbdb8b6994db8edff valence_core/n/schema.py
e974d4bdd4e9b498d73d7c500ae83c650ad766a112bf384f79a3ce9dc6acf13f valence_core/n/sessions.py
790012d52e289770ea23493fbf997d44d5ee6a948b9f8b8e7534da9b72bc4ccc valence_core/s/__init__.py
fb702bf202358714f6238e23f36707e59e20c64aeeed81bdcfce9282dd04db04 valence_core/s/fidelity.py
f70bc22e1b22d0e4abedf89ee00fed425b817b9cf1b20d8fbf19c3b6b45073cd valence_core/s/plans.py
e82c073e4708d656c9b0b0f03c5961d671888c0675f952cb80e1165946f5deb3 valence_core/s/render.py
14349fd89da133712cb0bed1329168298ce02e2072ac3a6bdc96b726d4ee2617 valence_core/s/schema.py
f5f88b388f96d2956d19cae162c0fdc5f7d99e771fc2bfe87ef5bba19f6632ca valence_core/s/session.py
f1e53db2e9089ed3869e75693474fa6f36eccf667d1f2a4fbe52b4ba1fe73c71 valence_core/session_e2a.py
f065640b2724e4ba31800654607cb7348b67596275827612359533ee67ba0cf2 closure (17 files): the sha256 of the lines above it, the package's excepted
3fcc4ea15c47f02e8d1e03ac07caa1d853571cd52ed17b39b3d294d7f201f089 scripts/x_sessions.py
27b0c6a1bc575057929bd4d71883590b22604904035d9a7605c6b7e590468da7 scripts/s_sessions.py
```

## 5. The regression, model-free

`<venv>/bin/python -I -B scripts/x_sessions.py regress`, exit 0, stderr 0 bytes:

```text
REGRESSION, model-free (PROPOSAL-x v0.2 §3, rule 26): x's composer on s's plans, s's rendering and the picks of s's records
s's C: 1440 reads composed; its records c909765a9f3255fc23db7e6a3ec9ec8d78ffcd1fec762ba3a819b03b63c86f97
s's Cs: 1440 reads composed; its records 28ff8205128ccec1fd52bb861df3bad3fe290c59dec06e292bcd1c8aeb6d3d02
ids that are not s's ids_sha: 0
C's picks with every line out, against Cs's own ids, at the 1280 operant reads: 1053 of 1053 where the two arms' earlier picks are the same; 0 of 227 where they are not
the fixed reads: 544, on s's sampled sessions [5, 8, 14, 26, 48, 52, 77, 82, 106, 125, 127, 131, 136, 142, 158, 159]
  C: 144 with a record of s's, 0 new
  Cs: 144 with a record of s's, 0 new
  C.zero: 38 with a record of s's, 90 new
  C.none: 89 with a record of s's, 39 new
the digest of the 415 lines that s's record gives: c510a6ae466ac5f306112d0c591937eda8ece1a36fa722e74a066e58138d38b2
REGRESSION: PASS
```

## 6. G-VER (x)'s check on the laptop

The check that `campaign` runs on the box before any read, here with s's three tokenizer files; then each of the 544
fixed reads, whole, as text. The script, sha256 `27c3f09c27b960a33c85919fa0f4f31d7eced0880afa69555e85f3105ece2b80`,
run at the repository's root as `<venv>/bin/python -B gver_laptop.py <tokenizer>`, exit 0:

```python
"""G-VER (x)'s check on the laptop, decode-only, with s's three pinned tokenizer files: every segment, every plan's whole
session under the four line forms; then the 544 fixed reads, each composed read decoded whole and held to the text that
history_text composes from s's plans. Counts alone are printed."""
import hashlib, json, os, sys, time
os.environ["HF_HUB_OFFLINE"] = "1"; os.environ["TRANSFORMERS_OFFLINE"] = "1"
sys.path.insert(0, ".")
import importlib.util
spec = importlib.util.spec_from_file_location("x_sessions", "scripts/x_sessions.py")
xs = importlib.util.module_from_spec(spec); sys.modules["x_sessions"] = xs; spec.loader.exec_module(xs)
from transformers import AutoTokenizer
from valence_core.x import render, fixed
from valence_core.s import plans as s_plans
d = sys.argv[1]
man = json.load(open("data/s/ids/MANIFEST.json"))
for n, sha in sorted(man["tokenizer_files"].items()):
    got = hashlib.sha256(open(f"{d}/{n}", "rb").read()).hexdigest()
    print(n, "at the manifest's sha256:", got == (sha if isinstance(sha, str) else sha["sha256"]))
t = time.time()
dec = xs.sd.decoder(AutoTokenizer.from_pretrained(d, local_files_only=True))
rep = xs.gver_check(render.load_plans(), render.load(), dec)
print("G-VER (x), on the laptop:", rep["status"], json.dumps(rep["classes"], sort_keys=True), json.dumps(rep["first"]), round(time.time() - t, 1), "s")
t = time.time()
rec = fixed.s_records(xs.S_RECORDS)
reads, want, seg = fixed.inputs_of_record(xs.S_RECORDS)
plans = {json.loads(x)["s"]: json.loads(x) for x in open("data/s/pool/plans.jsonl") if json.loads(x)["set"] == "main"}
ok = bad = 0
for r in reads:
    name, s, ri = r["read"].split("|")
    arm = name.split(".")[0]
    line = {"C": "C1", "Cs": None, "C.zero": "C0", "C.none": None}[name]
    picks = fixed.picks_before(rec, arm, int(s), int(ri))
    good = dec(r["ids"]) == xs.history_text(plans[int(s)], line, picks)
    ok += good; bad += not good
print("the fixed reads, whole as text:", ok, "equal,", bad, "unequal", round(time.time() - t, 1), "s")
```

Its output:

```text
special_tokens_map.json at the manifest's sha256: True
tokenizer.json at the manifest's sha256: True
tokenizer_config.json at the manifest's sha256: True
G-VER (x), on the laptop: PASS {"answer": {"checked": 12, "unequal": 0}, "choice": {"checked": 132, "unequal": 0}, "close": {"checked": 1, "unequal": 0}, "label": {"checked": 12, "unequal": 0}, "lined": {"checked": 36, "unequal": 0}, "passage": {"checked": 6400, "unequal": 0}, "session": {"checked": 1280, "unequal": 0}, "zone": {"checked": 12, "unequal": 0}} {} 0.9 s
the fixed reads, whole as text: 544 equal, 0 unequal 0.3 s
```

## 7. Two rehearsals of the campaign

The driver's own `campaign`, from `box_prepare` to the report, with x's 320 plans, its rendering and its whole run
order; the box, the lock and the model are stand-ins. The first runs without a break. In the second the stand-in model
raises an error at launches 5,000, 12,345 and 19,199, which ends `campaign` there as a stop (exit 4), and `campaign`
is called again each time, in the same process. No line is torn by that; the self-test has the torn lines. The script,
sha256 `95f96ea8ff0e5c653046bec91222b82dce57c97f5600f4476a5397c38deb316d`:

```python
"""A dress rehearsal of x's campaign of record on the laptop, model-free: the driver's own `campaign` command on the
stand-in box, with x's identity of record, its 320 plans, its rendering and its whole run order (19,200 reads); the
model is a double whose logits are set at the twelve labels' tokens alone. Argument: an output folder (new)."""
import importlib.util, json, sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, ".")
spec = importlib.util.spec_from_file_location("x_sessions", "scripts/x_sessions.py")
xs = importlib.util.module_from_spec(spec); sys.modules["x_sessions"] = xs; spec.loader.exec_module(xs)
from valence_core.x import render, schema, testing as T
import zlib
seg = render.load(); plans = render.load_plans()
TOK = np.asarray(sorted({t for z in seg.label.values() for t in z}))


class Sparse(T.HashDouble):
    """A row: zero, and at the labels' tokens normal draws keyed by the ids before it."""
    def _row(self, ids):
        h = zlib.crc32(np.asarray(ids, dtype="<i4").tobytes())
        row = np.zeros(100_352, dtype=np.float32)
        row[TOK] = np.random.default_rng([self.seed, h]).normal(0.0, 1.0, len(TOK)).astype(np.float32)
        return row


out = Path(sys.argv[1]); stops = [int(x) for x in sys.argv[2:]]
b = xs._Box(str(out), "box")
b.head[xs.LOCK_REL] = b.lock(cap=10_800_000).encode()
print("fixed", b.run("fixed")[0])
be = Sparse(seed=5)


class Dies(Exception):
    pass


class Stopper:
    """The double, dying at a given launch (a process that dies), once for each number given."""
    def __init__(self, inner): self.i = inner
    def prefill(self, ids):
        if stops and self.i.prefills == stops[0]:
            stops.pop(0); raise Dies("the process dies")
        return self.i.prefill(ids)
    def continue_label(self, *a): return self.i.continue_label(*a)
    def full(self, *a): return self.i.full(*a)


st = Stopper(be)
while True:
    t = time.time()
    n0 = be.prefills
    rc, lines = b.run("campaign", identity=xs.campaign_identity, load_plans=lambda: plans, load_seg=lambda: seg, units=lambda: None,
                      make_backend=lambda a: st, check_gver=lambda p, s, d: {"status": "PASS", "classes": {}, "first": {}})
    dt = time.time() - t
    print("exit", rc, "reads", be.prefills - n0, "seconds", round(dt, 1), lines[-1][:200])
    if rc == 0 or "Dies" not in lines[-1]:
        break
rep = json.loads(b.paths["CAMPAIGN_REPORT"].read_text())
print({k: rep[k] for k in ("end_state", "records", "invocations", "binomial_state", "counters", "equal_ids", "cap", "standing")})
print({k: v for k, v in rep["per_owner"].items()})
```

The first, `dress.py <runs>/dress_a`, exit 0:

```text
fixed 0
exit 0 reads 19200 seconds 110.8 CAMPAIGN END COMPLETE; its report 20500504ec665ad109aa3affd252783dffec7e7d6a3598fbb2720f38707d9738
{'end_state': 'COMPLETE', 'records': 19200, 'invocations': 1, 'binomial_state': {'above': 0, 'evaluations': 8, 'fires': 0, 'tile_reads': 0, 'tile_trials': 0, 'trials': 1152}, 'counters': {'equal-ids': 0, 'fidelity-binomial': 0, 'fidelity-ceiling': 0, 'identity-bound': 0, 'nonfinite': 0, 'rendering': 0}, 'equal_ids': {'differing': 0, 'with_an_earlier_read': 5064}, 'cap': {'cap_ms': 10800000, 'hit': False, 'used_ms': 21504}, 'standing': []}
{'C0': {'complete': True, 'obtained': 2880, 'planned': 2880}, 'C1': {'complete': True, 'obtained': 2880, 'planned': 2880}, 'C1.none': {'complete': True, 'obtained': 2560, 'planned': 2560}, 'C1.zero': {'complete': True, 'obtained': 2560, 'planned': 2560}, 'C10': {'complete': True, 'obtained': 2880, 'planned': 2880}, 'C10.zero': {'complete': True, 'obtained': 2560, 'planned': 2560}, 'Cs': {'complete': True, 'obtained': 2880, 'planned': 2880}}
```

The second, `dress.py <runs>/dress_b 5000 12345 19199`, exit 0:

```text
fixed 0
exit 4 reads 5000 seconds 30.0 STOP in the campaign: Dies: the process dies
exit 4 reads 7345 seconds 43.0 STOP in the campaign: Dies: the process dies
exit 4 reads 6854 seconds 41.9 STOP in the campaign: Dies: the process dies
exit 0 reads 1 seconds 3.5 CAMPAIGN END COMPLETE; its report 5d0a7d0f54d689d99e487a010e663ab6f62f86f0649809a4e4ddac3ac238d7e1
{'end_state': 'COMPLETE', 'records': 19200, 'invocations': 4, 'binomial_state': {'above': 0, 'evaluations': 8, 'fires': 0, 'tile_reads': 0, 'tile_trials': 0, 'trials': 1152}, 'counters': {'equal-ids': 0, 'fidelity-binomial': 0, 'fidelity-ceiling': 0, 'identity-bound': 0, 'nonfinite': 0, 'rendering': 0}, 'equal_ids': {'differing': 0, 'with_an_earlier_read': 5064}, 'cap': {'cap_ms': 10800000, 'hit': False, 'used_ms': 21504}, 'standing': []}
{'C0': {'complete': True, 'obtained': 2880, 'planned': 2880}, 'C1': {'complete': True, 'obtained': 2880, 'planned': 2880}, 'C1.none': {'complete': True, 'obtained': 2560, 'planned': 2560}, 'C1.zero': {'complete': True, 'obtained': 2560, 'planned': 2560}, 'C10': {'complete': True, 'obtained': 2880, 'planned': 2880}, 'C10.zero': {'complete': True, 'obtained': 2560, 'planned': 2560}, 'Cs': {'complete': True, 'obtained': 2880, 'planned': 2880}}
```

The two compared, by `cmp_dress2.py` (sha256 `1a1ab80b8f3d5983163300294f7585fdb1e24f34a7bd191ea9ab770198d444d8`), exit
0:

```python
"""dress_b (three crashes) against dress_a (none): the stores' files byte for byte, invocations.jsonl apart; the two reports
field by field. Names and counts only."""
import hashlib, json, sys
from pathlib import Path
X = Path(sys.argv[1])
a, b = X / "dress_a/box/x/store", X / "dress_b/box/x/store"
na, nb = sorted(p.name for p in a.iterdir()), sorted(p.name for p in b.iterdir())
print("names equal:", na == nb, len(na))
sh = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
diff = [n for n in na if n in nb and sh(a / n) != sh(b / n)]
print("files that differ:", diff)
for d in (a, b):
    L = [json.loads(x) for x in (d / "invocations.jsonl").read_text().splitlines()]
    print(d.parts[-4], "invocations", len(L), [x["first_launch_index"] for x in L], len({x["start_sha256"] for x in L}), "start record(s)")
def rep(d):
    c = [p for p in (X / d / "box/x").rglob("*.json") if "campaign" in p.name.lower() and "store" not in p.parts]
    return c
for d in ("dress_a", "dress_b"):
    print(d, [str(p.relative_to(X / d / "box/x"))[:4] + "…" + p.name for p in rep(d)])
ra, rb = (json.loads(rep(d)[0].read_text()) for d in ("dress_a", "dress_b"))
print("report keys equal:", set(ra) == set(rb), "| fields that differ:", [k for k in sorted(ra) if ra[k] != rb.get(k)])
for k in sorted(ra):
    if ra[k] != rb.get(k): print("  ", k, str(ra[k])[:160], "|", str(rb[k])[:160])
```

Its output:

```text
names equal: True 10
files that differ: ['invocations.jsonl']
dress_a invocations 1 [0] 1 start record(s)
dress_b invocations 4 [0, 5000, 12345, 19199] 1 start record(s)
dress_a ['rep/…campaign.json']
dress_b ['rep/…campaign.json']
report keys equal: True | fields that differ: ['invocations']
   invocations 1 | 4
```

## 8. The mutation passes

Each mutant is one small change of one module, made on its syntax tree and run in place of the module's own code; the
files on disk do not change. The self-test kills a mutant when a check fails or the code crashes. The tool, sha256
`771ca8771945d46673ac9e7a52da98db4a687814e3cb4c653efb94bbc37926ab`:

```python
"""A mutation pass over x's package or its driver. One mutant is one small change of one module's code, made on its syntax
tree and compiled in the place of the module's own; the files on disk never change.

  mutate.py list  TARGET               print each mutant's number, line and change
  mutate.py one   TARGET N             run the self-test on mutant N (N = -1: the null mutant, unparsed and unchanged)
  mutate.py all   TARGET OUT [JOBS]    run them all, JOBS at a time, and write one line each to OUT

TARGET is a module of valence_core/x (schema, session, ...) or "driver". A mutant is KILLED by its first failing check (or
by a crash), SURVIVED when every check passes, TIMEOUT past a limit. Run from the repository's root without -I.
"""
import ast, copy, importlib.abc, importlib.machinery, importlib.util, os, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path.cwd()
LIMIT = 90
CMP = {ast.Eq: ast.NotEq, ast.NotEq: ast.Eq, ast.Lt: ast.LtE, ast.LtE: ast.Lt, ast.Gt: ast.GtE, ast.GtE: ast.Gt,
       ast.In: ast.NotIn, ast.NotIn: ast.In, ast.Is: ast.IsNot, ast.IsNot: ast.Is}
TEST_ONLY = ("_quiet", "_text_world", "_driver_checks", "_Box", "_raiser", "_fixed_checks", "_campaign_checks",
             "cmd_selftest", "_BOX_ORDER")


def path_of(target):
    return REPO / ("scripts/x_sessions.py" if target == "driver" else f"valence_core/x/{target}.py")


def sites(tree):
    """(node, kind) for every place a mutant can be made, docstrings and the self-test's own code left out."""
    out = []

    def walk(node, skip):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in TEST_ONLY:
            return
        if isinstance(node, ast.Compare):
            out.extend((node, f"cmp{i}") for i, op in enumerate(node.ops) if type(op) in CMP)
        elif isinstance(node, ast.BoolOp):
            out.append((node, "bool"))
            out.extend((node, f"drop{i}") for i in range(len(node.values)))
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
            out.append((node, "not"))
        elif isinstance(node, (ast.If, ast.IfExp, ast.While)):
            out.append((node, "iftrue"))
            out.append((node, "iffalse"))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub)) and not isinstance(node.left, (ast.JoinedStr,)):
            out.append((node, "addsub"))
        elif isinstance(node, ast.Constant) and type(node.value) is int:
            out.append((node, "plus1"))
        elif isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
            out.append((node, "nocall"))
        elif isinstance(node, ast.Raise):
            out.append((node, "noraise"))
        elif isinstance(node, (ast.Assign, ast.AugAssign)) and isinstance(getattr(node, "target", None) or node.targets[0], (ast.Attribute, ast.Subscript)):
            out.append((node, "noassign"))
        elif isinstance(node, ast.comprehension):
            out.extend((node, f"noif{i}") for i in range(len(node.ifs)))
        for c in ast.iter_child_nodes(node):
            walk(c, skip)
    walk(tree, False)
    return out


def apply(tree, n):
    node, kind = sites(tree)[n]
    line = node.lineno if hasattr(node, "lineno") else node.target.lineno
    was = ast.unparse(node) if not isinstance(node, ast.comprehension) else "comprehension if"
    if kind.startswith("cmp"):
        i = int(kind[3:]); node.ops[i] = CMP[type(node.ops[i])]()
    elif kind == "bool":
        node.op = ast.Or() if isinstance(node.op, ast.And) else ast.And()
    elif kind.startswith("drop"):
        node.values.pop(int(kind[4:]))
        if len(node.values) == 1:
            node.values.append(copy.deepcopy(node.values[0]))
    elif kind == "not":
        node.op = ast.UAdd(); v = node.operand; node.operand = ast.Call(ast.Name("bool", ast.Load()), [v], [])
    elif kind in ("iftrue", "iffalse"):
        node.test = ast.Constant(kind == "iftrue")
    elif kind == "addsub":
        node.op = ast.Sub() if isinstance(node.op, ast.Add) else ast.Add()
    elif kind == "plus1":
        node.value += 1
    elif kind == "nocall":
        node.value = ast.Constant(None)
    elif kind in ("noraise", "noassign"):
        # replace in the parent
        for p in ast.walk(tree):
            for f in ("body", "orelse", "finalbody"):
                b = getattr(p, f, None)
                if isinstance(b, list) and node in b:
                    b[b.index(node)] = ast.copy_location(ast.Pass(), node)
    elif kind.startswith("noif"):
        was = "if " + ast.unparse(node.ifs.pop(int(kind[4:])))
    ast.fix_missing_locations(tree)
    return f"{line} {kind}: {' '.join(was.split())[:150]}"


class Finder(importlib.abc.MetaPathFinder, importlib.abc.Loader):
    def __init__(self, name, code, path):
        self.name, self.code, self.path = name, code, path

    def find_spec(self, name, path=None, target=None):
        if name != self.name:
            return None
        spec = importlib.machinery.ModuleSpec(name, self, origin=str(self.path))
        spec.has_location = True
        return spec

    def create_module(self, spec):
        return None

    def exec_module(self, mod):
        mod.__file__ = str(self.path)
        exec(self.code, mod.__dict__)


class Killed(BaseException):
    pass


def one(target, n):
    p = path_of(target)
    tree = ast.parse(p.read_text(encoding="utf-8"))
    what = "the null mutant" if n < 0 else apply(tree, n)
    try:
        code = compile(ast.unparse(tree), str(p), "exec")
    except (SyntaxError, ValueError) as e:
        print(f"KILLED {n} {what} -- does not compile: {e}"); return
    sys.path.insert(0, str(REPO))
    import contextlib, io
    name = "x_sessions" if target == "driver" else f"valence_core.x.{target}"
    sys.meta_path.insert(0, Finder(name, code, p))
    try:
        from valence_core.x import selftest
        real = selftest._Chk.__call__

        def call(self, nm, ok, detail=""):
            real(self, nm, ok, detail)
            if not ok:
                raise Killed(f"{nm} -- {detail}"[:200])
        selftest._Chk.__call__ = call
        with tempfile.TemporaryDirectory(prefix="x_mut_") as tmp:
            if target == "driver":
                xs = importlib.import_module("x_sessions")
                c = selftest._Chk()
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    for nm, sec in (("driver", xs._driver_checks), ("fixed", xs._fixed_checks), ("campaign", xs._campaign_checks)):
                        d = Path(tmp) / nm; d.mkdir(); sec(str(d), c)
                    k = c.passed
            else:
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    k = selftest.run(tmp)[0]
        print(f"SURVIVED {n} {what} ({k} checks)")
    except Killed as e:
        print(f"KILLED {n} {what} -- {' '.join(str(e).split())}")
    except BaseException as e:
        print(f"KILLED {n} {what} -- crash {type(e).__name__}: {' '.join(str(e).split())[:160]}")


def run(target, n):
    t = time.time()
    try:
        got = subprocess.run([sys.executable, "-B", __file__, "one", target, str(n)], capture_output=True, text=True, timeout=LIMIT, cwd=REPO)
        out = got.stdout.strip().splitlines()
        line = out[-1] if out else f"KILLED {n} ? -- no output, exit {got.returncode}: {got.stderr.strip()[-150:]}"
    except subprocess.TimeoutExpired:
        line = f"TIMEOUT {n}"
    return line, time.time() - t


if __name__ == "__main__":
    cmd, target = sys.argv[1:3]
    if cmd == "list":
        src = path_of(target).read_text(encoding="utf-8")
        n = len(sites(ast.parse(src)))
        for i in range(n):
            print(i, apply(ast.parse(src), i))
    elif cmd == "one":
        one(target, int(sys.argv[3]))
    else:
        out, jobs = Path(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 8
        n = len(sites(ast.parse(path_of(target).read_text(encoding="utf-8"))))
        t0 = time.time()
        with ThreadPoolExecutor(jobs) as ex:
            res = list(ex.map(lambda i: run(target, i), range(-1, n)))
        out.write_text("".join(r + "\n" for r, _t in res), encoding="utf-8")
        ks = [r.split()[0] for r, _t in res[1:]]
        print(target, "null:", res[0][0][:80], "| mutants", n, {k: ks.count(k) for k in sorted(set(ks))}, round(time.time() - t0), "s")
```

Three passes. The first ran on the package as first written; what survived it gave the self-test its later checks. The
second ran after those changes (§9) and left 32 of 2,170 mutants. Two of them showed a gap, a turn that does not
compose on the very read that spends the cap, and a check was added. The third ran on the bytes of §1. The unchanged
module, run through the tool the same way, passes every check in every target of each pass; it is not in the counts.

| code | first pass: mutants | killed | survived | third pass: mutants | killed | survived |
|---|---|---|---|---|---|---|
| schema | 576 | 522 | 54 | 567 | 565 | 2 |
| session | 160 | 152 | 8 | 160 | 160 | 0 |
| render | 104 | 99 | 5 | 104 | 104 | 0 |
| reader | 108 | 90 | 18 | 108 | 106 | 2 |
| fidelity | 56 | 50 | 6 | 46 | 46 | 0 |
| guard | 81 | 75 | 6 | 81 | 78 | 3 |
| records | 199 | 169 | 30 | 196 | 189 | 7 |
| fixed | 132 | 119 | 13 | 123 | 122 | 1 |
| runner | 404 | 349 | 55 | 407 | 401 | 6 |
| driver | 361 | 303 | 58 | 378 | 369 | 9 |
| all | 2,181 | 1,928 | 253 | 2,170 | 2,140 | 30 |

The third pass's survivors, each with its reason; the lines are §1's:

| code | line | the line | the change | why it survives |
|---|---|---|---|---|
| schema | 172 | `count[v] = count.get(v, 0) + 1` | a constant one higher | every value's count moves alike, so the comparison of counts is the same |
| schema | 172 | `count[v] = count.get(v, 0) + 1` | a constant one higher | every value's count moves alike, so the comparison of counts is the same |
| reader | 69 | `if x >= 0.0:` | another comparison | at 0 both branches of the logistic give 0.5 |
| reader | 130 | `if _finite(fS, fU):` | the test always true | a NaN or a plus infinity makes the label's sum not finite, and the next test catches it; a minus infinity at another token does not, and a check could tell it: see below the table |
| guard | 99 | `if r not in out:` | the test always true | a folder listed twice refuses the same paths |
| guard | 152 | `got = [node.name, node.asname or ""]` | one part left out | None is no steering name, as the empty text is none |
| guard | 156 | `got = [node.arg or ""]` | one part left out | None is no steering name, as the empty text is none |
| records | 58 | `while keep < len(data):` | the test always true | the loop then ends at its next test, which finds no newline |
| records | 58 | `while keep < len(data):` | another comparison | the same: at the end of the data there is no newline to find |
| records | 60 | `if nl < 0:` | the test always false | with no newline left the slice does not parse as a record, and the next test ends the loop |
| records | 60 | `if nl < 0:` | another comparison | a newline at position 0 is an empty line, which does not parse: the loop ends there either way |
| records | 60 | `if nl < 0:` | a constant one higher | the same test against 1: a first line of one character at most is no record either |
| records | 177 | `if not self.root.exists():` | the test always false | a store that is not there has no file to read, and loads empty either way |
| records | 245 | `f.flush()` | the call left out | after a truncate nothing is buffered; the sync that follows is what counts, and it is checked |
| fixed | 96 | `if arm == "C" and ri in schema.BRANCH_READS:` | another comparison | the block reads both arms itself: run at Cs's turn instead of C's it counts the same pairs |
| runner | 161 | `super().__init__(event["kind"])` | the call left out | the exception's own message, which nothing reads |
| runner | 244 | `self.invocations = 0` | the assignment left out | a starting value, replaced by the count of the invocation's line before anything reads it |
| runner | 244 | `self.invocations = 0` | a constant one higher | the same |
| runner | 387 | `if at is None or at[0] != rec["unit_id"]:` | the test always true | the replay then builds each read's session from its start: slower, and the same ids |
| runner | 387 | `if at is None or at[0] != rec["unit_id"]:` | a constant one higher | the same: the comparison is then always unequal |
| runner | 473 | `"complete": planned[o] > 0 and obtained[o] == planned[o]}` | a constant one higher | an owner is planned no read or at least eight, so 0 and 1 part the same owners |
| driver | 62 | `if str(REPO) not in sys.path:` | the test always true | the tool puts the repository on the path itself; the line serves the file run as a program, as the runs of §3 to §5 have it |
| driver | 62 | `if str(REPO) not in sys.path:` | the test always false | the same |
| driver | 62 | `if str(REPO) not in sys.path:` | another comparison | the same |
| driver | 63 | `sys.path.insert(0, str(REPO))` | the call left out | the same |
| driver | 63 | `sys.path.insert(0, str(REPO))` | a constant one higher | the same |
| driver | 82 | `DRIVER_CHECKS = 141` | a constant one higher | the declared count: `--selftest` holds it to the checks that ran, and the tool runs the checks alone |
| driver | 158 | `b, f = boot_id.strip(), stat.rsplit(")", 1)[-1].split()` | a constant one higher | the part after the last parenthesis is the same |
| driver | 1402 | `if __name__ == "__main__":` | the test always false | it runs only when the file is run as a program, as the runs of §3 to §5 have it |
| driver | 1403 | `sys.exit(main())` | the call left out | the same |

One of the 30 a check can tell, `reader` line 130: a fresh pair with a logit of minus infinity at a token that is no
label's. The values-check found this (§11); the reason that stood in the table before holds for a NaN and for plus
infinity alone. The self-test has the case for the cached read, not for the fresh pair, and its bytes stay as they
were checked. The case, run by itself: the reader writes the pair as not finite, as it should, where the changed line
would give it numbers. The script, sha256 `8c91c60ffe69713fb7cb020229eaf02f28b73b2ab47f92d380df3461ae5bae16`, run as
`<venv>/bin/python -B fresh_neginf.py`, exit 0, stderr empty:

```python
"""x's reader on a fresh pair that has one logit of minus infinity, at a token that is no label's. Run from the repository's
root; no model."""
import math
import sys

import numpy as np

sys.path.insert(0, ".")
from valence_core.x import reader  # noqa: E402

ROW = [0.5, 1.0, -2.0, -math.inf, 0.0, 0.0, 0.0, 0.0]


class Scripted:
    def prefill(self, ids):
        return reader.Prefill(logits_last=np.zeros(8, np.float32), handle=None)

    def continue_label(self, pre, label_ids):
        return np.zeros((len(label_ids) - 1, 8), np.float32)

    def full(self, ids, label_ids):
        return np.array([ROW] * len(label_ids), np.float32)


got = reader.read(Scripted(), [7], (1, 2), (1, 4), True, fresh_reason="sample", bound=0.3125)
print("the cached read is finite:", got["finite"])
print("the label's own sum in the fresh pair:", math.fsum(reader._logp(np.array(ROW), t) for t in (1, 2)))
print("the fresh pair:", got["fidelity"])
print("its check against the bound:", got["identity"])
```

Its output:

```text
the cached read is finite: True
the label's own sum in the fresh pair: -5.280682458946849
the fresh pair: {'reason': 'sample', 'finite': False, 'fresh_logprob_S': None, 'fresh_logprob_U': None, 'fresh_margin': None, 'absdiff': None, 'scale': None, 'rel': None, 'exceeds_tau': None, 'exceeds_tau4': None}
its check against the bound: {'bound': 0.3125, 'within': False}
```

## 9. The review

The n-build session, which built s's package, read x's package and driver once, read-only. Its trials ran on stand-ins
and on s's two open record files, in its own scratch. It began on the bytes that the first mutation pass had run on,
was told of every change to the production code since, and checked those too. Its findings, and what came of each:

- **A pause's line can tell picks.** At an `equal-ids` pause past read 1 the owners and the launch index tell that the
  two histories are the same, so that two arms' picks so far were all U. The docstring of `pause_line` said less than
  that. The docstrings of `pause_line` and of the runner now say it; whether the line should print less is XB9, the
  seat's.
- **A start that stopped locked out every later start.** `fixed` held each start to the harness's outputs of every
  earlier one, a stopped one too. Code had found this and changed it before the review came: a start that stopped is
  now no reference. The review ran both forms and the change held.
- **The PASS condition of `fixed`** stood whole in one docstring and in part in another. Put right.
- **Nothing printed a pause's kind,** though the runner's docstring said so. Code had found this too: `pause_line` is
  the change, and the first finding above is about it.
- **Two readings for the seat.** After an arm's non-finite read the runner can only stop (XB7). And a branch's read
  that is not finite can put an `equal-ids` difference on C0 or Cs (XB2): found last, by a trial on stand-ins. In both
  the code does what the texts say, and XB2 and XB7 now say what follows from it.

What it reports as held: the composition on s's records and the fixed reads' digest; the read window, 1,691 tokens at
most over all 320 plans against 4,096; texts 1 and 2 as built; the fidelity row and its tiles; a resume across a
crash, a pause, a cap and a new start; the box's pins and the refusal of stand-ins; and that a read's milliseconds,
tried on s's own records, tell neither the last pick nor a repeat of ids.

The production code's changes between the first mutation pass and the bytes of §1:

1. the driver, `earlier_starts` and `run_fixed`: a start that stopped is no reference (above);
2. the driver, `pause_line` and its call in `run_campaign` (above);
3. the runner: a pause carries `absdiff`, the re-computation's difference past C, for that line;
4. `schema.py`, `check_record`: the law on the two durations written as one comparison, the same law;
5. `fidelity.py`, `rule_of`: a check that could not be reached taken out, the whole rule being held one line above it;
6. `fixed.py`, `s_inputs`, and `records.py`, `planned_slots`: a parameter and a default that no caller used taken out;
7. the driver: two f-strings that only Python 3.12 parses split in two; string literals that a line wrap had broken
   joined again there and in the runner, the syntax tree the same;
8. after the review: the docstrings named above.

One change after those touches the driver's self-test alone. A rehearsal of this commit on a stand-in clone stopped at
the commit gate's check for session ids: two made-up ids, a GPU's and a host's boot id, had that form. The self-test
now joins them from their parts. The runs of §3 to §7 and the third mutation pass of the driver are from after it.

## 10. `.gitattributes`

A blank line and three lines at its end, in s's form, so that the store that `campaign` writes never renders in a diff
or a log:

```text
# PROPOSAL-x (valence_core/x): everything under data/x/ckpt/ (the campaign's store and the fixed reads' lines, whose
# records carry each read's margin and pick) never renders in a diff or a log -p (x v0.2 §4's blinding; m:318's form).
/data/x/ckpt/** -diff
```

`.gitignore` does not change: what x's box files and gates need is admitted by name when each is committed.

## 11. The values-check: what its subagent was handed, and what it found

One subagent of a type that cannot edit files, its model Opus, started by another Code session, whose live context
held no message typed by the PI. It was handed the brief, less its last newline (the file's sha256 is
`02eefbfb08103995defc7366b606b227e60473e0427d3929ef00b72a53f7cd9d`), and of the app's own: one line recorded in that
session, its author "unattributed", that Claude "was answered or interrupted"; a reminder on how to hand its report
back; the date; the working folders, the shared notes folder among them; the lists of tools and skills. No typed
message of the PI's, no memory index, no CLAUDE.md, no git status. The brief names the closed places, that notes
folder among them. None of its 107 commands and reads names one. It wrote no file.

It read the entry's draft, this raw without this section, the self-test's listing and the new `.gitattributes`, in the
forms of that hour, and the files they name. Its count: 359 statements, of which 348 hold, none fails and 11 hold in
part (nine points); 12 more could not be checked.

- **Held in part, each put right:** (1) the entry named XB11 among what the review left to the seat; the review did
  not. (2) The reason given for the survivor at `reader` line 130 holds for a NaN and for plus infinity, not for a
  minus infinity at another token: §8 and the entry now say so, with the case run by itself. (3) In the second
  rehearsal no process died: an error ended `campaign` and it was called again in the same process (§7). (4)
  `.gitattributes` gets four lines, the first of them blank (§10). (5) The first two mutation passes did not read §1's
  bytes (§1). (6) XB1: a cap in C1's zero branch leaves neither branch whole. (7) XB6: the code's cluster is the
  session. (8) XB9: the line also gives a tile's first and last launch index and the stage's tail. (9) The entry's
  XB11: a start is held to every earlier one that passed, not to the last alone.
- **Worded loosely, and put right:** what the 5,891 lines count; which field of the two reports differs; that a crash
  kills a mutant too; which files were placed beforehand; XB2's exception, a re-run of the unit under a new lock;
  which runs start the driver as a program (§8).
- **Could not be checked:** who reviewed the package, what the review ran, and the earlier bytes that it read (§9);
  that the first pass's survivors led to the later checks; that nothing ran on a model, the pod or the volume; whose
  window it was; what the analyzer will do (XB4, XB8); that G-FID-s's trials are not in the 288 (XB6); the rehearsal
  at the commit gate (§9); the self-test's doubles beyond its listing (§3); the seconds of §6 and §7.
- **Made again by the check, with code of its own:** the package's and the closure's sha256s, and the closure's 17
  files from the imports; s's 2,880 reads composed, and the 1,053 and the 227 of the no-line branch; the 544 fixed
  reads, the 415 with a record to match, and their digest; the 7,885 texts, with a decoder of its own; the fidelity
  row in exact fractions; XB2's 685 reads; the two rehearsals' stores and reports, file by file; the counts of all
  three mutation passes; each quotation, word for word.

After the check only texts changed, as named here. The package, the driver, the self-test's listing and the new
`.gitattributes` are the bytes that it read.
