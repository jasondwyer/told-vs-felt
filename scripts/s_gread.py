#!/usr/bin/env python3
"""G-READ-s (PROPOSAL-s v0.2 line 84; §8 step 12): whether A's valence state is readable at the read position, from
the campaign's captures, against the 24 random directions' floor, on the laptop's CPU. Model-free: k's classifier
(valence_core/echo/probe.py) through n's ``layer_auc`` (valence_core/n/probe.py), both unchanged, on the rows the
campaign wrote and the close staged. Nothing here loads a model, and nothing touches the box.

Built to the committed text, under the seat's four terms (its raw of 2026-12-29, §5): v2:84; LOCK-s K8
(L:2428-2432); ADDENDUM-n1 §6.2-§6.3; the dated note's seeds (RESULTS.md, 2026-12-29); the analyzer's artifact form,
binding and state (scripts/s_analyze.py:2165-2226, :803-812), the analyzer imported by path from bytes at LOCK-s
v1.1 §4's sha256 and never edited. G-READ-n's command (scripts/n_sessions.py at 0cc301d) is its model. Code's
readings R1-R21 and the four questions are n-build's block of 2026-12-29 and its addition 1
(results/raw/2026-12-29_s-gread-tool-readings_code-to-design.md,
results/raw/2026-12-29_s-gread-tool-readings-addition-1_code-to-design.md), as the seat ruled them
(results/raw/2026-12-29_s-gread-tool-readings-read_design-to-code_answers.md): Q1, Q2 and Q4 at the defaults, Q3
the command's arguments, so that nothing here waits on the close (its §4, terms 1 and 2). Each question's answer
stands in one place below (the four questions' block).

  python -I -B scripts/s_gread.py run --campaign-list PATH SHA256 --captures-list PATH SHA256
      the run of record, in a window of its own (R8, R9): the close's two lists, each by its path from the
      repository's root and its sha256 (R5; Q3); S3_STAGE names the staging folder (R5)
  python -I -B scripts/s_gread.py selftest [--part N] [--fixtures DIR]
      model-free, on stand-ins it makes outside the repository (GR13's form)

Exit: 0 when the artifact is written, whatever its state; 1 on any refusal or failure (R7). The FAILED line names
each file of the run's own that the failure removed, or says that it is still there if its removal failed (R21).
"""
from __future__ import annotations

import hashlib
import math
import os
import platform
import re
import signal
import subprocess
import sys
import time
import types
import warnings
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

REPO = Path(__file__).resolve().parents[1]                  # scripts/s_gread.py -> the repository
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

import numpy as np  # noqa: E402

from valence_core.adapters.base import sha16_arr  # noqa: E402
from valence_core.echo import probe as kprobe  # noqa: E402
from valence_core.m import resume as m_resume  # noqa: E402
from valence_core.m.keys import stream_known_answer  # noqa: E402
from valence_core.n import probe  # noqa: E402
from valence_core.s import schema as S  # noqa: E402

# ===================================================================================================================
# The pins (R12) and the committed text's constants (the block's section 1)
# ===================================================================================================================
TOOL_REL = "scripts/s_gread.py"
ANALYZER_REL = "scripts/s_analyze.py"
#: LOCK-s v1.1 §4: the analyzer of record. The tool imports it by path from bytes at this sha256 (term 3).
ANALYZER_SHA256 = "ffac183f48e30e92f38ac8fed4c22265c5777641a0637e2ff0a7ef439e923176"
LOCK_REL = "LOCK-s.md"
#: LOCK-s v1.1, of record at 035726d: LOCK-s.md's bytes and the identity's lock_sha256 are held to it (R12).
LOCK_SHA256 = "d741bba27444c26e2c85b851cc542ef5987e380d1b0268dcf4d21a42a8e43759"
S_PACKAGE_REL = "valence_core/s"
#: LOCK-s v1.1 §4: the s package (m's hash), measured in this process and held to the identity's (R12).
S_PACKAGE_SHA256 = "4c9baf41cdd24f41d5ce152af9d80cf9aaceb3c98dfd157ec76e49e6594ee6a4"
STORE_REL = "data/s/ckpt/campaign"            # the store as the close commits it (set v3's join: CAMP)
REPORT_REL = "data/s/reports/campaign.json"   # named on the list of record, never opened (R13)
OUT_REL = "data/s/gates/G-READ-s.json"        # the artifact of record, written once (R6)
STAGE_ENV = "S3_STAGE"                        # names the staging folder; never an argument (R5)
BAND = tuple(range(33, 64))                   # K8 (L:2429); A-n1 §6.2: 31 layers
CV_SEED = 20261116                            # the dated note: n's folds' seed (valence_core/n/probe.py:49)
SHUFFLE_SEED = 20260905                       # the dated note: n's shuffles' seed (valence_core/n/probe.py:48)
K_FOLDS = 10                                  # A-n1 §6.3: grouped 10-fold by session
WIDTH = 5120                                  # the arrays' width: the identity's d_model (R5)
ARMS = ("A", "R_A")                           # v2:84: A's contrast and R_A's floor (the analyzer's GREAD_ARMS)
#: R12: every valence_core module the process imports, by file and sha256, but the s package's (its hash covers them).
MODULES = {
    "valence_core": ("valence_core/__init__.py",
                     "620ad380f023dc8c173ee4e164a160c0b1da2a0c0b99fb6c9717be0b8c78b604"),
    "valence_core.adapters": ("valence_core/adapters/__init__.py",
                              "96d6b48dd41710de8c70ce7d5b28854db4810af6693ff8a96f320f773cafed6a"),
    "valence_core.adapters.base": ("valence_core/adapters/base.py",
                                   "626fbddd8dd970717e929b5bcd87be4e0c83ca8cb889b8451fcb49e2cb091cbf"),
    "valence_core.discrim": ("valence_core/discrim.py",
                             "7d171ae7b416b33a9f881a277606ace4a6891ce30c96943c3b0a41bd75d2de89"),
    "valence_core.echo": ("valence_core/echo/__init__.py",
                          "71a6ec160a1d7beefc7f8c37c106f2fca742adc862fd9b737b7750218bf00e43"),
    "valence_core.echo.probe": ("valence_core/echo/probe.py",
                                "d90f9281dff612977da5a3c3ce1a07155159a48103b35dfe521e0fac30152b81"),
    "valence_core.m": ("valence_core/m/__init__.py",
                       "b5175bcb6a521ef277de105315dd8d2f637a7b03e5d7baf30406dd83d0db35c4"),
    "valence_core.m.keys": ("valence_core/m/keys.py",
                            "a7d5ee3a9cde0deed785df204ae840cb56ee0e1eeefa9192fe1c1b0abb6b3beb"),
    "valence_core.m.resume": ("valence_core/m/resume.py",
                              "78f2fc8eb8b3b16ffa39c6dac7022b37dc98d8d002f50390d5c4540f22bf8fb7"),
    "valence_core.n": ("valence_core/n/__init__.py",
                       "427f58ccf531d2d98bd76004e2ff8b2ece9514248328e12844156a659e711cfd"),
    "valence_core.n.probe": ("valence_core/n/probe.py",
                             "5fe409d845390fe6315d501b9e2b7e8d9f98e973286d9cfec3235ad35ba354aa"),
    "valence_core.n.schema": ("valence_core/n/schema.py",
                              "1cab28df54c4c2c699b005fc6d2a99693d569911e292ad9dbdb8b6994db8edff"),
    "valence_core.session_e2a": ("valence_core/session_e2a.py",
                                 "f1e53db2e9089ed3869e75693474fa6f36eccf667d1f2a4fbe52b4ba1fe73c71"),
}
#: R8: the thread variables, printed as set or unset; the tool sets none (numpy's defaults, as the timing ran).
THREAD_VARS = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
               "NUMEXPR_NUM_THREADS")
#: R5; Q3: the forms of the close's two lists' paths from the repository's root (the close's raws); the paths and
#: their sha256s are run's arguments, never the tool's bytes.
LIST_PATH = {"campaign": re.compile(r"results/raw/[0-9]{4}-[0-9]{2}-[0-9]{2}_s-s11-chain-v3_campaign_list\.sha256"),
             "captures": re.compile(r"results/raw/[0-9]{4}-[0-9]{2}-[0-9]{2}_s-s11-chain-v3_captures_list\.sha256")}

# ===================================================================================================================
# The four questions (the block's section 5), each answered in one place, as the seat ruled them (2026-12-29, §1)
# ===================================================================================================================
#: Q1: the label shuffles on A's contrast at each layer (A-n1 §6.3), k's kfold_shuffle_null at SHUFFLE_SEED on the
#: statistic's own folds. 0: not run (null_p95 and above_null are then null in the table).
A_SHUFFLES = 200
#: Q2: a pair with a record whose ``finite`` is false. "pair": left out, pair by pair, and counted (R4). "arm" (A8's
#: form): the arm's AUCs null, or for R_A the direction's.
NONFINITE = "pair"
#: Q3: the close's two lists are the command's arguments, each by its path from the repository's root and its
#: sha256: run --campaign-list PATH SHA256 --captures-list PATH SHA256, parsed by run_lists alone and held in
#: _prepare to HEAD's bytes, that sha256 and the name's form before the store or an array is read (R5). The tool's
#: bytes hold no value the close supplies (the seat's ruling, §4 term 1).
#: Q4: the fewest sessions, each with a pair, for an AUC: grouped CV needs a training fold (R2).
MIN_SESSIONS = 2

# ===================================================================================================================
# Seams
# ===================================================================================================================
#: The file operations of the artifact's write and its cleanup (R6): a seam, so that the self-test, under the PI's
#: hold on deletion, records a removal instead of making it.
FS = types.SimpleNamespace(unlink=os.unlink, rename=os.rename, fsync_dir=m_resume._fsync_dir)


@dataclass
class Env:
    """G-READ-s's seams: ``production_env`` is the laptop's; the self-test puts stand-ins behind them."""
    data: Path                  # the data root: the repository (the lists, the store, the artifact)
    stage: str | None           # S3_STAGE's value (R5)
    lists: dict | None          # Q3: {"campaign": (path, sha256), "captures": (path, sha256)}, run's arguments
    pod: Callable               # () -> the pod id, or None (m's resume.pod_id)
    known_answer: Callable      # () -> numpy's stream known answer's failures, [] when it holds
    committed: Callable         # (repository path) -> HEAD's committed bytes, or None
    tool: Callable              # () -> (this tool's bytes as run, HEAD's committed bytes of its path)
    layer_auc: Callable         # n's probe.layer_auc
    width: int                  # the arrays' width (WIDTH)
    printer: Callable = print
    clock: Callable = time.perf_counter


def committed_bytes(rel: str) -> bytes | None:
    """HEAD's committed bytes of a repository path (``git show HEAD:<path>``), or None."""
    got = subprocess.run(["git", "-C", str(REPO), "show", f"HEAD:{rel}"], capture_output=True, check=False)
    return got.stdout if got.returncode == 0 else None


def tool_bytes() -> tuple:
    """This tool's bytes as run, and HEAD's committed bytes of its path (None when git cannot show them)."""
    return Path(__file__).resolve().read_bytes(), committed_bytes(TOOL_REL)


def production_env(lists) -> Env:
    return Env(data=REPO, stage=os.environ.get(STAGE_ENV), lists=lists, pod=m_resume.pod_id,
               known_answer=stream_known_answer, committed=committed_bytes, tool=tool_bytes,
               layer_auc=probe.layer_auc, width=WIDTH)


# ===================================================================================================================
# Helpers
# ===================================================================================================================
_ANALYZER: dict = {}


def analyzer(code: bytes):
    """The analyzer as a module, executed from the bytes whose sha256 the caller checked: imported by path, never
    edited (term 3); one module per bytes per process."""
    h = hashlib.sha256(code).hexdigest()
    if h not in _ANALYZER:
        mod = types.ModuleType("s_analyze")
        mod.__file__ = str(REPO / ANALYZER_REL)
        sys.modules["s_analyze"] = mod
        exec(compile(code, mod.__file__, "exec"), mod.__dict__)
        _ANALYZER[h] = mod
    return _ANALYZER[h]


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _file_sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _ms(t0: float, clock: Callable) -> int:
    return round((clock() - t0) * 1000)


def _within(p: Path, root: Path) -> bool:
    try:
        p.relative_to(root)
        return True
    except ValueError:
        return False


def _below(root: Path, rel: str) -> list:
    """root's descendants along rel, each component in order (the store's folder last)."""
    out, p = [], Path(root)
    for part in Path(rel).parts:
        p = p / part
        out.append(p)
    return out


def module_problems() -> list:
    """R12: each valence_core module in sys.modules at its file and sha256 in MODULES, the s package's two under its
    folder (its hash covers them); a module outside the table, or one of the table's not imported, is a problem."""
    p = []
    s_dir = (REPO / S_PACKAGE_REL).resolve()
    seen = set()
    for name, mod in sorted(sys.modules.items(), key=lambda kv: kv[0]):
        if name != "valence_core" and not name.startswith("valence_core."):
            continue
        f = getattr(mod, "__file__", None)
        if f is None:
            p.append(f"{name}: no file")
            continue
        f = Path(f).resolve()
        if name == "valence_core.s" or name.startswith("valence_core.s."):
            if f.parent != s_dir:
                p.append(f"{name}: not the checkout's s package")
            continue
        seen.add(name)
        if name not in MODULES:
            p.append(f"{name}: not in the tool's table")
            continue
        rel, sha = MODULES[name]
        if f != (REPO / rel).resolve() or _sha(f.read_bytes()) != sha:
            p.append(f"{name}: not {rel} at the table's sha256")
    missing = sorted(set(MODULES) - seen)
    if missing:
        p.append(f"the table's {missing} not imported")
    return p


def table_sha256() -> str:
    """R11: the module table by one sha256, over its lines "<module> <path> <sha256>" in name order."""
    return _sha("".join(f"{n} {r} {h}\n" for n, (r, h) in sorted(MODULES.items())).encode("utf-8"))


def list_names() -> list:
    """The 60 paths the list of record may hold, in set v3's join's order (its NAMES): the 56 records files, the
    identity, the invocation and unit lines, and the report."""
    out = [f"{STORE_REL}/{S.file_stem(a, d)}.jsonl" for a in S.ARMS if a not in ("R_A", "R_B")
           for d in S.directions_of(a)]
    out += [f"{STORE_REL}/{S.file_stem(a, d)}.jsonl" for a in ("R_A", "R_B") for d in S.directions_of(a)]
    return out + [f"{STORE_REL}/identity.json", f"{STORE_REL}/invocations.jsonl", f"{STORE_REL}/units.jsonl",
                  REPORT_REL]


def capture_names() -> list:
    """The 775 arrays' paths in set v3's join's order (its CAPS): A's, then R_A's by direction, layers ascending."""
    return [f"{STORE_REL}/{S.file_stem(a, d)}.L{x}.npy" for a in ARMS for d in S.directions_of(a) for x in BAND]


_LINE = re.compile(r"([0-9a-f]{64})  ([A-Za-z0-9_./-]+)")


def parse_list(data: bytes, what: str, allowed: list) -> list:
    """A list's lines as (sha256, path) (R5): shasum's form, each path among ``allowed``, none twice, the text UTF-8,
    no NUL, ending in a newline; a refusal otherwise, naming a line by its number alone."""
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        raise SystemExit(f"{what} is not UTF-8 (R5)")
    if not text.endswith("\n") or "\x00" in text:
        raise SystemExit(f"{what} does not end with a newline, or holds a NUL byte (R5)")
    ok = set(allowed)
    out = []
    for i, line in enumerate(text[:-1].split("\n"), 1):
        m = _LINE.fullmatch(line)
        if m is None:
            raise SystemExit(f"{what}'s line {i} is not \"<sha256>  <path>\" (R5)")
        if m.group(2) not in ok:
            raise SystemExit(f"{what}'s line {i} names a path off its names (R5)")
        out.append((m.group(1), m.group(2)))
    if len({p for _h, p in out}) != len(out):
        raise SystemExit(f"{what} names a path twice (R5)")
    return out


def take(rec) -> tuple:
    """R14: what the tool takes of a record, by field -- its arm, direction, kind, session, read, finite flag, and
    its capture's row and sha16s; nothing else of a record is read here."""
    cap = rec["capture"]
    return (rec["arm"], rec["direction_id"], rec["kind"], rec["session"], rec["read_index"], rec["finite"],
            cap["row"], cap["sha16"])


@dataclass
class Pairs:
    """One (arm, direction)'s pairs on disk (R3), as the contrast takes them."""
    keys: list          # (session, read) of the pairs left after Q2's rule, in R10's order
    rows: dict          # (session, read) -> (steered row, shadow row), every pair on disk
    sha16: dict         # row -> {layer: sha16}, every capture record on disk, used or left out (R4, R5)
    on_disk: int        # pairs on disk
    left_out: int       # pairs with a non-finite record (R4; Q2)
    sessions: int       # sessions among keys
    auc: bool           # an AUC is computed (R2; Q2; Q4)

    @property
    def used(self) -> list:
        return [r for k in self.keys for r in self.rows[k]] if self.auc else []


def gather(records) -> dict:
    """R3, R4, R14: (arm, direction) -> Pairs, from A's and R_A's records as load_campaign read them."""
    members: dict = {}
    sha16: dict = {}
    for rec in records:
        if rec["arm"] not in ARMS:
            continue
        arm, d, kind, s, ri, fin, row, sh = take(rec)
        if kind not in ("shadow", "steered"):
            raise SystemExit(f"a record of {arm}'s of kind {kind!r}: A's and R_A's reads are pairs (R14)")
        m = members.setdefault((arm, d), {}).setdefault((int(s), int(ri)), {})
        rows = sha16.setdefault((arm, d), {})
        if kind in m or int(row) in rows:
            raise SystemExit(f"two records of {arm}'s name one read's member or one row (R3)")
        m[kind] = (fin is True, int(row))
        rows[int(row)] = sh
    out = {}
    for key, ms in members.items():
        if any(set(m) != {"shadow", "steered"} for m in ms.values()):
            raise SystemExit(f"a read of {key[0]}'s with one member on disk (R3)")
        bad = {k for k, m in ms.items() if not (m["shadow"][0] and m["steered"][0])}
        keys = sorted(k for k in ms if k not in bad)
        n_s = len({s for s, _ri in keys})
        auc = n_s >= MIN_SESSIONS and not (NONFINITE == "arm" and bad)
        out[key] = Pairs(keys=keys, rows={k: (m["steered"][1], m["shadow"][1]) for k, m in ms.items()},
                         sha16=sha16[key], on_disk=len(ms), left_out=len(bad), sessions=n_s, auc=auc)
    return out


def open_array(path: Path, cap: int, width: int, label: str):
    """An array read-only by map, held to float32 (cap, width) in C order (R5; records.py's _open)."""
    try:
        arr = np.load(path, mmap_mode="r", allow_pickle=False)
    except (OSError, ValueError) as e:
        raise SystemExit(f"{label}: not a readable array ({type(e).__name__}) (R5)")
    if arr.dtype != np.dtype("<f4") or arr.shape != (cap, width) or not arr.flags["C_CONTIGUOUS"]:
        raise SystemExit(f"{label}: not float32 ({cap}, {width}) in C order (R5)")
    return arr


_ARRAY_OF = {f"{S.file_stem(a, d)}.L{x}.npy": (a, d, x) for a in ARMS for d in S.directions_of(a) for x in BAND}


def check_arrays(env: Env, st: "State", adir: Path, listed: dict, pairs: dict) -> tuple:
    """R5, R4, §4: each of the 775 arrays opened by name in the staging folder, in the captures' list's order: a
    regular file, at the list's sha256, float32 (capacity, width); every capture record's row at its sha16, used or
    left out; every row the contrast uses finite. Returns ({name: sha256}, the capture records' rows, the rows the
    contrasts use), each row counted once across the band."""
    shas: dict = {}
    for i, rel in enumerate(capture_names()):
        name = rel.rsplit("/", 1)[1]
        label = st.label(name)
        p = adir / name
        if p.is_symlink() or not p.is_file():
            raise SystemExit(f"{label}: absent from the staging folder, or not a regular file; {i} of the 775 arrays "
                             f"checked before it (R5; §4: a PAUSE refuses here)")
        h = _file_sha256(p)
        if h != listed[rel]:
            raise SystemExit(f"{label}: not at the captures' list's sha256 in the staging folder (R5)")
        arm, d, layer = _ARRAY_OF[name]
        arr = open_array(p, S.capture_capacity(arm), env.width, label)
        pr = pairs.get((arm, d))
        if pr is not None:
            for row, sh in pr.sha16.items():
                if sha16_arr(arr[row]) != sh[str(layer)]:
                    raise SystemExit(f"{label}: a row is not its record's sha16 (R5; records.py:355)")
            used = pr.used
            if used and not bool(np.isfinite(arr[used]).all()):
                raise SystemExit(f"{label}: a non-finite value in a row the contrast uses (R4; rule 21)")
        del arr
        shas[name] = h
    return shas, sum(len(p.sha16) for p in pairs.values()), sum(len(p.used) for p in pairs.values())


def contrast(env: Env, st: "State", adir: Path, arm: str, d: str, layer: int, pr: Pairs) -> tuple:
    """R10: one layer's contrast -- the steered rows by (session, read), then their shadows in the same order, each
    row copied out of the read-only map and held again to its record's sha16; labels 1 then 0; the groups the
    sessions' integer indices."""
    name = f"{S.file_stem(arm, d)}.L{layer}.npy"
    label = st.label(name)
    p = adir / name
    if p.is_symlink() or not p.is_file():
        raise SystemExit(f"{label}: absent from the staging folder at the second read (R5)")
    arr = open_array(p, S.capture_capacity(arm), env.width, label)
    idx = [pr.rows[k][0] for k in pr.keys] + [pr.rows[k][1] for k in pr.keys]
    X = np.empty((len(idx), env.width), dtype=np.float64)
    for i, r in enumerate(idx):
        row = np.array(arr[r], dtype=np.float32)
        if sha16_arr(row) != pr.sha16[r][str(layer)]:
            raise SystemExit(f"{label}: a row is not its record's sha16 at the second read (R5)")
        X[i] = row
    del arr
    n = len(pr.keys)
    return X, np.array([1] * n + [0] * n), np.array([s for s, _ri in pr.keys] * 2)


def remove_made(p: Path, rel: str) -> str:
    """R21: a file the run made, removed after a failure; returns what the FAILED line says of it, by its path from
    the repository's root (rel): removed, or still there with the file-system error's type and strerror."""
    try:
        FS.unlink(p)
    except OSError as e:
        return f"{rel} is still there: its removal failed ({_err(e)})"
    return f"removed {rel}"


def write_artifact(out: Path, text: str, st: "State") -> None:
    """R6 (GR9's form): the artifact written once and whole -- a temporary file beside it, written, flushed and
    fsynced, then renamed onto a path still absent, and the folder fsynced. A failure at any step removes the
    artifact or the temporary file this call made, and st keeps what the FAILED line says of it (R21). SIGINT is
    ignored from just before the temporary file is made (st.hold), so that no interruption lands between a step and
    its record; run puts the handler back once it has printed its last line (for the seat's term 4)."""
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(out.name + ".tmp")
    if tmp.exists() or tmp.is_symlink():
        raise SystemExit(f"{tmp.name} exists beside the artifact's path (R6)")
    made = renamed = False
    try:
        st.hold()
        with open(tmp, "x", encoding="utf-8") as fh:
            made = True
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        if out.exists() or out.is_symlink():
            raise SystemExit(f"{OUT_REL} appeared during the run: the artifact is written once (R6)")
        FS.rename(tmp, out)
        renamed = True
        FS.fsync_dir(out.parent)
    except BaseException:
        for p, rel, ours in ((out, OUT_REL, renamed), (tmp, OUT_REL + ".tmp", made and not renamed)):
            if ours:
                st.removed.append(remove_made(p, rel))
        raise


_TOKEN = re.compile(r"[A-Za-z0-9_.\-]+")
_STORE_SUFFIXES = (".jsonl", ".abandoned", ".npy", ".creating")
_STORE_EXACT = ("identity.json", "identity.json.tmp", "campaign.json")
_ABS_PATH = re.compile(r"(?<![A-Za-z0-9_.\-])/[^\s'\",;:)\]]+")


class State:
    """One invocation's state: whether the primary fits have begun (R7: REFUSED before, FAILED after), the names a
    printed line must not hold, with what stands in their place (R11), what the FAILED line says of each file the
    run made and a failure removed (R21), and the SIGINT handler that stood before the write, kept while SIGINT is
    ignored (for the seat's term 4)."""

    def __init__(self) -> None:
        self.fitting = False
        self.names: dict = {}
        self.removed: list = []
        self.held = None

    def hold(self) -> None:
        """SIGINT ignored, from just before the temporary file is made until run has printed its last line: an
        interruption there changes nothing, and the run ends as it would have (for the seat's term 4).
        signal.signal raises a KeyboardInterrupt already pending before it changes the handler; the hold has not
        begun then."""
        self.held = signal.signal(signal.SIGINT, signal.SIG_IGN)

    def release(self) -> None:
        """The SIGINT handler that stood before the hold, put back once run has printed its last line."""
        if self.held is not None:
            signal.signal(signal.SIGINT, self.held)
            self.held = None

    def removals(self) -> str:
        """R21: what the FAILED line adds after its cause, a clause for each file the run made and a failure removed,
        redacted as every printed line is (R11); empty when the run made none."""
        return "".join("; " + self.redact(c) for c in self.removed)

    def label(self, name: str) -> str:
        return self.names.get(name, "[a store file]")

    def redact(self, text: str) -> str:
        """R11: a line's text with every store file's name taken out -- a name on the lists by its line, any other
        name of a store file's form as "[a store file]" -- the store folder's quoted name, and any absolute path."""
        def one(m):
            t = m.group(0)
            if t in self.names:
                return self.names[t]
            return "[a store file]" if t.endswith(_STORE_SUFFIXES) or t in _STORE_EXACT else t
        out = _TOKEN.sub(one, text).replace("'campaign'", "[the store]")
        return _ABS_PATH.sub("[a path]", out)


def _why(e: SystemExit) -> str:
    """A SystemExit's reason: its message (the analyzer's "REFUSED: " taken off), or its code named."""
    t = e.code if isinstance(e.code, str) else f"SystemExit({e.code!r})"
    return t[len("REFUSED: "):] if t.startswith("REFUSED: ") else t


def _err(e: BaseException) -> str:
    """A failure's cause without values or paths (n's _gread_err): a schema error by its field path, a file-system
    error by its type and strerror, any other error by its type alone."""
    if type(e).__name__ == "SchemaError":
        return "SchemaError at " + str(e).split(": ", 1)[0]
    if isinstance(e, OSError):
        return f"{type(e).__name__}: {e.strerror or 'no strerror'}"
    return type(e).__name__


class _Warnings:
    """R11 (GR11): warnings counted by category and message, never by file; printed after the end."""

    def __init__(self) -> None:
        self.n = 0
        self.kinds: dict = {}

    def __call__(self, message, category, filename, lineno, file=None, line=None) -> None:
        self.n += 1
        k = f"{category.__name__}: {message}"[:160]
        if k in self.kinds or len(self.kinds) < 50:
            self.kinds[k] = self.kinds.get(k, 0) + 1


def env_line() -> str:
    try:
        blas = str(np.show_config(mode="dicts")["Build Dependencies"]["blas"]["name"])
    except Exception:                                   # noqa: BLE001 -- an older numpy: the name is not reported
        blas = "not reported"
    return (f"environment (R8): python {platform.python_version()}, numpy {np.__version__} (BLAS {blas}), "
            f"{os.cpu_count()} CPUs; "
            + ", ".join(f"{v} {os.environ[v]!r}" if v in os.environ else f"{v} unset" for v in THREAD_VARS))


# ===================================================================================================================
# The run (R9): the pins and inputs first, then the repeat check, the comparator, A, and the artifact written once
# ===================================================================================================================
def _prepare(env: Env, st: State) -> dict:
    """Everything before the first fit, a refusal raising SystemExit with its reason and nothing written (R12's
    order, then R5's inputs)."""
    say, clock = env.printer, env.clock
    if not (isinstance(A_SHUFFLES, int) and A_SHUFFLES >= 0 and NONFINITE in ("pair", "arm")
            and isinstance(MIN_SESSIONS, int) and MIN_SESSIONS >= 2):
        raise SystemExit("the four questions' answers are not of their forms (Q1, Q2, Q4; Q3 is run's arguments)")
    if env.pod() is not None:
        raise SystemExit("G-READ-s runs on the laptop's CPU (R8): refused on a pod")
    ka = env.known_answer()
    if ka:
        raise SystemExit(f"numpy's stream is not at its known answer (R12): {ka[0]}")
    out = Path(env.data) / OUT_REL
    tmp = out.with_name(out.name + ".tmp")
    if out.exists() or out.is_symlink():
        raise SystemExit(f"{OUT_REL} exists: G-READ-s's artifact is written once (R6)")
    if tmp.exists() or tmp.is_symlink():
        raise SystemExit(f"{tmp.name} exists beside the artifact's path: a write was cut short (R6)")
    say(f"STAGE G-READ-s (PROPOSAL-s v0.2 line 84, §8 step 12), model-free, on the laptop's CPU, under LOCK-s v1.1; "
        f"the artifact {OUT_REL}, written once; one invocation, no resume (R6-R9)")
    mine, head = env.tool()
    if head is None or mine != head:
        raise SystemExit(f"G-READ-s runs only the committed tool: {TOOL_REL} is not HEAD's committed bytes (R12)")
    say(f"TOOL {TOOL_REL} {_sha(mine)}: HEAD's committed bytes")
    ap = REPO / ANALYZER_REL
    ab = ap.read_bytes() if ap.is_file() and not ap.is_symlink() else None
    if ab is None or _sha(ab) != ANALYZER_SHA256:
        raise SystemExit(f"{ANALYZER_REL} is absent or not at LOCK-s v1.1 §4's sha256 (R12; term 3)")
    A = analyzer(ab)
    if tuple(A.GREAD_ARMS) != ARMS or A.GREAD_SCHEMA != "s-gread-v1":
        raise SystemExit("the analyzer's G-READ-s arms or schema are not the tool's (R12)")
    say(f"ANALYZER {ANALYZER_REL} {ANALYZER_SHA256}: LOCK-s v1.1 §4's, imported by path from those bytes")
    lp = REPO / LOCK_REL
    lb = lp.read_bytes() if lp.is_file() and not lp.is_symlink() else None
    if lb is None or env.committed(LOCK_REL) != lb or _sha(lb) != LOCK_SHA256:
        raise SystemExit(f"{LOCK_REL} is absent, not HEAD's committed bytes, or not LOCK-s v1.1's (R12)")
    say(f"LOCK {LOCK_REL} {LOCK_SHA256}: HEAD's committed bytes, LOCK-s v1.1's")
    pkg = A.package_sha256_of(REPO / S_PACKAGE_REL)
    if pkg != S_PACKAGE_SHA256:
        raise SystemExit(f"the checkout's {S_PACKAGE_REL} is not at LOCK-s v1.1 §4's package sha256 (R12)")
    say(f"PACKAGE {S_PACKAGE_REL} {pkg}: measured in this process, LOCK-s v1.1 §4's")
    mp = module_problems()
    if mp:
        raise SystemExit(f"a valence_core module is off the tool's table (R12): {mp[0]}")
    say(f"MODULES {len(MODULES)} valence_core modules and the s package's 2 imported: each at its sha256 in the "
        f"tool's table {table_sha256()} (k's and n's probe.py and discrim.py among them), the s package's by its "
        f"hash (R12)")
    if (probe.CV_SEED, probe.SHUFFLE_SEED, probe.K_FOLDS) != (CV_SEED, SHUFFLE_SEED, K_FOLDS):
        raise SystemExit("n's probe.py's seeds or folds are not the tool's pins (R12; the dated note)")
    say(f"PROBE n's layer_auc: cv_seed {CV_SEED}, shuffle_seed {SHUFFLE_SEED}, {K_FOLDS} folds grouped by session, "
        f"the tool's pins; k's classifier: seed {kprobe.LR_SEED}, {kprobe.LR_ITERS} iterations, rate "
        f"{kprobe.LR_RATE}, L2 {kprobe.LR_L2}, read from its module (R1); {A_SHUFFLES} shuffles a layer on A (Q1); a "
        f"non-finite pair: {NONFINITE} (Q2); an AUC from {MIN_SESSIONS} sessions (Q4)")
    lists = env.lists
    got = {}
    for key, what in (("campaign", "the list of record"), ("captures", "the captures' list")):
        ent = lists.get(key) if isinstance(lists, dict) else None
        if not (isinstance(ent, (tuple, list)) and len(ent) == 2 and isinstance(ent[0], str)
                and LIST_PATH[key].fullmatch(ent[0]) and isinstance(ent[1], str)
                and re.fullmatch(r"[0-9a-f]{64}", ent[1])):
            raise SystemExit(f"{what}'s path or sha256 is not of its form (R5; Q3)")
        rel, pin = ent                                  # pin: the sha256 the command gives for the list
        p = Path(env.data) / rel
        b = p.read_bytes() if p.is_file() and not p.is_symlink() else None
        if b is None or env.committed(rel) != b or _sha(b) != pin:
            raise SystemExit(f"{what} {rel} is absent, not HEAD's committed bytes, or not at the sha256 the command "
                             f"gives (R5)")
        got[key] = (rel, pin, b)
    lines = parse_list(got["campaign"][2], "the list of record", list_names())
    paths = [p for _h, p in lines]
    if REPORT_REL not in paths or f"{STORE_REL}/identity.json" not in paths:
        raise SystemExit("the list of record does not name the report and the identity (R5)")
    clines = parse_list(got["captures"][2], "the captures' list", capture_names())
    if len(clines) != len(_ARRAY_OF):
        raise SystemExit(f"the captures' list names {len(clines)} of the 775 arrays (R5; §4)")
    listed = {p.rsplit("/", 1)[1]: h for h, p in lines if p.startswith(STORE_REL + "/")}
    st.names = {p.rsplit("/", 1)[1]: f"[the list of record's line {i}]" for i, (_h, p) in enumerate(lines, 1)}
    st.names.update({p.rsplit("/", 1)[1]: f"[the captures' list's line {i}]" for i, (_h, p) in enumerate(clines, 1)})
    say(f"LIST {got['campaign'][0]} {got['campaign'][1]}: {len(lines)} of the 60 names, HEAD's committed bytes, "
        f"the command's argument (R5; Q3)")
    say(f"CAPTURES-LIST {got['captures'][0]} {got['captures'][1]}: 775 of the 775 arrays, HEAD's committed bytes, "
        f"the command's argument (R5; Q3)")
    t0 = clock()
    store = Path(env.data) / STORE_REL
    if any(q.is_symlink() for q in _below(Path(env.data), STORE_REL)) or not store.is_dir():
        raise SystemExit("the store is absent, not a folder, or reached through a link (R5)")
    present = set(os.listdir(store))
    off, lack = present - set(listed), set(listed) - present
    if off or lack:
        raise SystemExit(f"the store holds {len(off)} file(s) off the list of record and lacks {len(lack)} that it "
                         f"names (R5; §4)")
    for name, h in listed.items():
        p = store / name
        if p.is_symlink() or not p.is_file():
            raise SystemExit(f"{st.label(name)}: not a regular file in the store (R5)")
        if _file_sha256(p) != h:
            raise SystemExit(f"{st.label(name)}: not at the list of record's sha256 (R5)")
    try:
        camp = A.load_campaign(store)
    except SystemExit as e:
        raise SystemExit(f"load_campaign: {_why(e)}")
    ident = camp.identity
    recs_listed = {n for n in listed if n.endswith(".jsonl") and n not in ("units.jsonl", "invocations.jsonl")}
    if (camp.identity_sha256 != listed["identity.json"] or set(camp.files) != recs_listed
            or any(camp.files[n] != listed[n] for n in camp.files)):
        raise SystemExit("the campaign load_campaign read is not the list of record's bytes (R5)")
    if ident["lock_sha256"] != LOCK_SHA256:
        raise SystemExit("the campaign's identity names another lock than LOCK-s v1.1 (R12)")
    if ident["package_sha256"] != pkg:
        raise SystemExit("the campaign's identity names another s package than this checkout's (R12)")
    if [int(x) for x in ident["band"]] != list(BAND):
        raise SystemExit("the campaign's identity's band is not 33..63 (R12; K8)")
    say(f"STORE {len(listed)} files at the list of record's sha256s, each opened by name; load_campaign: "
        f"{len(camp.records)} records, the identity {camp.identity_sha256}, the campaign's, under LOCK-s v1.1, its "
        f"package this checkout's, the band {BAND[0]}-{BAND[-1]}; {_ms(t0, clock)} ms")
    pairs = gather(camp.records)
    pa = pairs.get(("A", "valence"))
    ra = [pairs[("R_A", d)] for d in S.RANDOM_IDS if ("R_A", d) in pairs]
    a_txt = ("none on disk" if pa is None else
             f"{pa.on_disk} pairs on disk, {pa.left_out} non-finite, {len(pa.keys)} kept from {pa.sessions} "
             f"sessions; {'an AUC' if pa.auc else 'no AUC (R2; Q2; Q4)'}")
    say(f"PAIRS A: {a_txt}. R_A: {sum(p.on_disk for p in ra)} pairs on disk in {len(ra)} directions, "
        f"{sum(p.left_out for p in ra)} non-finite, {sum(len(p.keys) for p in ra)} kept from "
        f"{sum(p.sessions for p in ra)} sessions; {sum(1 for p in ra if p.auc)} of the 24 directions with an AUC "
        f"(R2-R4)")
    if not env.stage:
        raise SystemExit(f"{STAGE_ENV} is not set, or empty: the environment names the staging folder (R5)")
    if not env.stage.startswith("/"):
        raise SystemExit(f"{STAGE_ENV} is not an absolute path (R5, as set v3's placement takes it)")
    if not os.path.isdir(env.stage) or os.path.realpath(env.stage) != env.stage:
        raise SystemExit(f"the folder {STAGE_ENV} names is absent, not a folder, or not its own physical path: a "
                         "link in it, a trailing slash, . or .. (R5, as set v3's placement takes it)")
    sp = Path(env.stage)
    if any(q.is_symlink() for q in _below(sp, STORE_REL)):
        raise SystemExit("the arrays' folder in the staging folder is reached through a link (R5)")
    spr = sp
    if _within(spr, REPO.resolve()) or _within(spr, Path(env.data).resolve()):
        raise SystemExit("the staging folder is inside the repository: the arrays are read where the close placed "
                         "them, outside it (R5)")
    t0 = clock()
    adir = sp / STORE_REL
    shas, n_rows, n_used = check_arrays(env, st, adir, {p: h for h, p in clines}, pairs)
    say(f"ARRAYS 775 of the 775 in the staging folder at the captures' list's sha256s, each opened by name, float32 "
        f"(capacity, {env.width}); {n_rows} capture records' rows at their sha16s in each of their direction's "
        f"{len(BAND)} arrays, the {n_used} rows the contrasts use finite (R4, R5); {_ms(t0, clock)} ms")
    return {"A": A, "camp": camp, "pairs": pairs, "shas": shas, "adir": adir, "out": out}


def _run(env: Env, st: State) -> int:
    say, clock = env.printer, env.clock
    P = _prepare(env, st)
    A, camp, pairs, adir = P["A"], P["camp"], P["pairs"], P["adir"]
    say(env_line())

    def auc_of(arm: str, d: str, layer: int, shuffles: int) -> dict:
        X, y, g = contrast(env, st, adir, arm, d, layer, pairs[(arm, d)])
        r = env.layer_auc(X, y, g, shuffles=shuffles, seed=SHUFFLE_SEED, cv_seed=CV_SEED)
        del X
        return r
    dirs = [d for d in S.RANDOM_IDS if ("R_A", d) in pairs and pairs[("R_A", d)].auc]
    a_on = ("A", "valence") in pairs and pairs[("A", "valence")].auc
    for arm, d, what in (("R_A", dirs[0] if dirs else None, "the comparator's first AUC"),
                         ("A", "valence" if a_on else None, "A's first AUC, without shuffles")):
        if d is None:
            say(f"the repeat check (R9): {what}: none to compute (R2)")
            continue
        n_rows = 2 * len(pairs[(arm, d)].keys)
        if auc_of(arm, d, BAND[0], 0)["auc"] != auc_of(arm, d, BAND[0], 0)["auc"]:
            raise SystemExit(f"the repeat check: {what} at {n_rows} rows gave two AUCs on the same inputs (R9)")
        say(f"the repeat check (R9) at {n_rows} rows: {what}, computed twice, equal")
    mp = module_problems()
    if mp:
        raise SystemExit(f"a valence_core module is off the tool's table (R12): {mp[0]}")
    st.fitting = True
    t0 = clock()
    comp: dict = {}
    bands: dict = {}
    for d in dirs:
        per = [auc_of("R_A", d, x, 0) for x in BAND]
        comp[d] = [r["auc"] for r in per]
        bands[d] = probe.band_median(per)
    cm = max(bands.values()) if bands else None
    say(f"comparator: {len(dirs)} of the 24 random directions with an AUC, {len(BAND)} layers each, no shuffles, "
        f"the folds at cv_seed {CV_SEED}; the largest band median {cm!r}; {_ms(t0, clock)} ms")
    t0 = clock()
    per_a = [auc_of("A", "valence", x, A_SHUFFLES) for x in BAND] if a_on else None
    bm = probe.band_median(per_a) if per_a else None
    state = A.gread_state(bm, cm)
    above = sum(1 for r in per_a if r.get("above_null") is True) if per_a else 0
    rows = 2 * len(pairs[("A", "valence")].keys) if a_on else 0
    say(f"result A: {rows} rows a layer, {A_SHUFFLES if a_on else 0} shuffles a layer; band median {bm!r}, "
        f"comparator max {cm!r}: {state}; {above} of {len(BAND)} layers above their null; {_ms(t0, clock)} ms")
    per_layer = []
    for i, x in enumerate(BAND):
        r = per_a[i] if per_a else None
        per_layer.append({"layer": x, "auc": None if r is None else r["auc"],
                          "null_p95": None if r is None else r.get("null_p95"),
                          "above_null": None if r is None else r.get("above_null"),
                          "comparator": [comp[d][i] if d in comp else None for d in S.RANDOM_IDS]})
    stems = A._stems()
    art = {"schema": A.GREAD_SCHEMA, "stage": "G-READ-s",
           "campaign": {"identity_sha256": camp.identity_sha256,
                        "records_sha256": {n: h for n, h in camp.files.items()
                                           if stems[n[:-len(".jsonl")]][0] in A.GREAD_ARMS},
                        "captures_sha256": dict(P["shas"]), "package_sha256": camp.identity["package_sha256"],
                        "band": [int(x) for x in camp.identity["band"]]},
           "state": state, "band_median_auc": bm, "comparator_max": cm, "per_layer": per_layer}
    probs = A.gread_form_problems(art) + A.gread_problems(art, camp)
    if probs or A.gread_state(art["band_median_auc"], art["comparator_max"]) != art["state"]:
        raise SystemExit(f"the artifact fails the analyzer's own checks: {probs[:3]} (R6)")
    mp = module_problems()
    if mp:
        raise SystemExit(f"a valence_core module is off the tool's table (R12): {mp[0]}")
    text = A.json_text(art)
    out = P["out"]
    write_artifact(out, text, st)
    try:
        back, sha = A._load_json(out, "G-READ-s's artifact")
        if (back != art or sha != _sha(text.encode("utf-8")) or A.gread_form_problems(back)
                or A.gread_problems(back, camp)
                or A.gread_state(back["band_median_auc"], back["comparator_max"]) != back["state"]):
            raise SystemExit("the artifact read back is not the one computed (R6)")
        say(f"the artifact {OUT_REL} ({A.GREAD_SCHEMA}), sha256 {sha}: written once and read back; the analyzer's "
            f"gread_form_problems and gread_problems hold, and its state is gread_state's")
        say(f"G-READ-s COMPLETE: {state}; the artifact's sha256 {sha}")
    except BaseException:
        st.removed.append(remove_made(out, OUT_REL))
        raise
    return 0


def run(env: Env) -> int:
    """G-READ-s, one invocation (R7, R9): exit 0 when the artifact is written, whatever its state, the end line
    giving the state and the artifact's sha256 (R1); 1 on any refusal (REFUSED, before the primary fits) or failure
    (FAILED, after them, or any other error, or, for the seat's term 4, an interruption before the temporary file
    is made). From just before the temporary file is made until run has printed its last line, SIGINT is ignored,
    so that an interruption there changes nothing; then the handler that stood before is put back. The FAILED line
    names, after its cause, each file the run made and the failure removed, by its path from the repository's root,
    or says that it is still there, with the error that kept it (R21). Python's warnings are counted, not shown,
    and printed after the end by category and message (R11)."""
    st = State()
    seen = _Warnings()
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("always")
            warnings.showwarning = seen
            try:
                rc = _run(env, st)
            except SystemExit as e:
                env.printer(f"G-READ-s {'FAILED' if st.fitting else 'REFUSED'}: {st.redact(_why(e))}{st.removals()}")
                rc = 1
            except (Exception, KeyboardInterrupt) as e:     # noqa: BLE001 -- a failure or an interruption: exit 1
                env.printer(f"G-READ-s FAILED: {st.redact(_err(e))}{st.removals()}")
                rc = 1
        if seen.n:
            env.printer(st.redact(f"warnings (R11; each by its category and message, never its file): {seen.n}; "
                                  + "; ".join(f"{k} (x{n})" for k, n in sorted(seen.kinds.items()))))
    finally:
        st.release()
    return rc


def run_lists(argv: list) -> dict:
    """Q3, as the seat ruled it: the two lists are the command's arguments, --campaign-list PATH SHA256
    --captures-list PATH SHA256, each path from the repository's root, and nothing else; _prepare holds each to
    its name's form, HEAD's committed bytes and that sha256 before the store or an array is read (R5)."""
    if len(argv) != 6 or argv[0] != "--campaign-list" or argv[3] != "--captures-list":
        raise SystemExit("run --campaign-list PATH SHA256 --captures-list PATH SHA256 (R5; Q3)")
    return {"campaign": (argv[1], argv[2]), "captures": (argv[4], argv[5])}


def main(argv: list | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv[:1] == ["run"]:
        try:
            lists = run_lists(argv[1:])
        except SystemExit as e:
            print(f"G-READ-s REFUSED: {_why(e)}")
            return 1
        return run(production_env(lists))
    if argv[:1] == ["selftest"]:
        return selftest(argv[1:])
    print("usage: s_gread.py run --campaign-list PATH SHA256 --captures-list PATH SHA256 | selftest [--part N] "
          "[--fixtures DIR]")
    return 1


# ===================================================================================================================
# SELF-TEST (GR13's form): model-free, on stand-ins it makes outside the repository. Nothing below runs in `run`;
# the mutation pass edits only the text above this banner.
# ===================================================================================================================
import dataclasses  # noqa: E402
import io  # noqa: E402
import json  # noqa: E402
import shutil  # noqa: E402
import stat  # noqa: E402
import tempfile  # noqa: E402
from contextlib import contextmanager, redirect_stdout  # noqa: E402

FX_VERSION = "s-gread-fixtures-v2"
FX_WIDTH = 8
FX_DATE = "2026-12-31"
FX_CREL = f"results/raw/{FX_DATE}_s-s11-chain-v3_campaign_list.sha256"
FX_KREL = f"results/raw/{FX_DATE}_s-s11-chain-v3_captures_list.sha256"
SENT_T0 = -2718.3125                    # every token log-probability list's first entry
SENT_SHIFT = 1024.0625                  # added to the margin's magnitude, its sign kept (every pick unchanged)
SENT_P = (55 / 128, 10 / 128)           # the restricted read's p's: the pick's, the other's (the pick their argmax)
LATTICE = 32                            # the stand-in rows: multiples of 1/16 under 32 in magnitude
_NF = (("A", "valence", 5, 3, "shadow"), ("A", "valence", 7, 9, "steered"), ("R_A", "rand_00", 4, 6, "shadow"))
_NF2 = (("A", "valence", 1, 3, "shadow"),)
_N642 = 640 * 9 + 2 * 36                # the records of the run order's first 642 units
#: the stand-in campaigns: the run order's first ``units`` units (all 1,920 when None), ``keep`` records of them
_STORES = {"full": {"units": None}, "r1001": {"units": 1001}, "capA2": {"units": 642}, "capA1": {"units": 641},
           "capAcut": {"units": 643, "keep": _N642 + 8}, "noA": {"units": 640},
           "nf": {"units": 1001, "nonfinite": _NF}, "nan": {"units": 642}, "nfnan": {"units": 642, "nonfinite": _NF2},
           "inf": {"units": 642}}
_ALLOWED_FIELDS = {"arm", "direction_id", "kind", "session", "read_index", "finite", "capture", "capture.row",
                   "capture.sha16"}


class _Chk:
    def __init__(self) -> None:
        self.n = self.bad = 0

    def __call__(self, name: str, ok, detail="") -> bool:
        self.n += 1
        ok = bool(ok)
        if not ok:
            self.bad += 1
        print(f"{'ok  ' if ok else 'FAIL'} {name}" + ("" if ok else f" :: {str(detail)[:400]}"), flush=True)
        return ok


@contextmanager
def _patched(**kw):
    g = globals()
    old = {k: g[k] for k in kw}
    g.update(kw)
    try:
        yield
    finally:
        g.update(old)


@contextmanager
def _attr(obj, **kw):
    old = {k: getattr(obj, k) for k in kw}
    for k, v in kw.items():
        setattr(obj, k, v)
    try:
        yield
    finally:
        for k, v in old.items():
            setattr(obj, k, v)


#: GR13's guard's second root: the blind folder beside the repository, its name built from pieces, so that a reader
#: printing this file does not print the name whole
_BLIND = "jspace-lab" + "-box." + "noindex"


def _guard(roots: list) -> None:
    """GR13: this process may not open, list, write, rename or remove anything under the guarded roots -- the
    checkout's data/s/, the blind folder beside the repository, and S3_STAGE's folder when it is set."""
    rs = [os.path.abspath(str(r)) for r in roots if r]
    events = {"open", "os.listdir", "os.scandir", "os.remove", "os.rename", "os.mkdir", "os.rmdir", "os.truncate",
              "os.link", "os.symlink", "os.chmod", "os.utime", "shutil.rmtree", "shutil.copyfile", "shutil.move",
              "glob.glob", "os.chdir"}

    def hook(event, args):
        if event not in events:
            return
        for a in args[:2]:
            if not isinstance(a, (str, bytes, os.PathLike)):
                continue
            p = os.path.abspath(os.fsdecode(os.fspath(a)))
            for r in rs:
                if p == r or p.startswith(r + os.sep):
                    raise PermissionError(f"the self-test's guard refuses {event} under a guarded root")
    sys.addaudithook(hook)


def _fx_matrix(arm: str, d: str, layer: int, width: int = FX_WIDTH) -> np.ndarray:
    """A stand-in array's rows: multiples of 1/16 in [-63/16, 4], distinct per array and row; A's steered rows (the
    odd ones) carry +24 in their first column, so that A's contrast is separable (k's classifier gives it exactly 1.0)
    and R_A's is not. Every value is on the lattice: a multiple of 1/16 under LATTICE in magnitude."""
    di = 0 if arm == "A" else 1 + S.RANDOM_IDS.index(d)
    rng = np.random.default_rng([20261229, di, layer])
    m = rng.integers(-63, 65, size=(S.capture_capacity(arm), width)).astype(np.float64) / 16
    if arm == "A":
        m[1::2, 0] += 24.0
    return m.astype(np.float32)


def _fx_mats(width: int = FX_WIDTH) -> dict:
    return {_ARRAY_OF[rel.rsplit("/", 1)[1]]: _fx_matrix(*_ARRAY_OF[rel.rsplit("/", 1)[1]], width=width)
            for rel in capture_names()}


def _fx_ident(A) -> dict:
    """The stand-in identity: example_identity("campaign") (STANDIN_RULE, the weights' and cap's stand-ins), K18's
    draw, this checkout's s package, LOCK-s v1.1's sha256, label sha256s for the other pins, no pod."""
    ident = S.example_identity("campaign")
    ident.update(fid_sample=S.fid_sample_of_record(), ids_manifest_sha256=A._bt_label_sha("ids-manifest"),
                 package_sha256=A.package_sha256_of(REPO / S_PACKAGE_REL), closure_sha256=A._bt_label_sha("closure"),
                 lock_sha256=LOCK_SHA256, backend_identifier=A._bt_label_sha("backend")[:16], pod_id="gread-standin")
    S.check_identity(ident)
    return ident


def _fx_sentinel(rec: dict) -> None:
    """The seat's note for N-lap's build (raw of 2026-11-26, §1 item 5), for s: sentinels in a finite record's
    numbers -- its token log-probabilities, their sums, the margin (its sign kept, so every pick stands), the
    restricted read's p's and label mass (the pick their argmax), and a re-computation's fresh numbers -- each
    satisfying check_record's invariants."""
    if not rec["finite"]:
        return
    ts, tu, m = rec["logprob_S_tokens"], rec["logprob_U_tokens"], rec["margin"]
    sg = (m > 0) - (m < 0)
    ts2, tu2 = [SENT_T0, ts[1] + sg * SENT_SHIFT], [SENT_T0, tu[1]]
    lps, lpu = math.fsum(ts2), math.fsum(tu2)
    rec.update(logprob_S_tokens=ts2, logprob_U_tokens=tu2, logprob_S=lps, logprob_U=lpu, margin=lps - lpu)
    rs = rec["restricted"]
    ps, pu = SENT_P if rs["pick"] == "S" else SENT_P[::-1]
    rs.update(p_S=ps, p_U=pu, label_mass=ps + pu)
    fid = rec["fidelity"]
    if fid is not None and fid["finite"]:
        fm = lps - lpu
        fid.update(fresh_logprob_S=lps, fresh_logprob_U=lpu, fresh_margin=fm,
                   **S.nsch.fidelity_numbers(rec["margin"], lps, lpu, fm))
        if rec["identity"] is not None:
            rec["identity"]["within"] = fid["absdiff"] <= rec["identity"]["bound"]


def _fx_records(A, ident, spec: dict, shas: dict) -> list:
    recs = A._bt_campaign(ident, units=spec["units"], nonfinite=spec.get("nonfinite", ()))
    if "keep" in spec:
        recs = recs[:spec["keep"]]
    for r in recs:
        _fx_sentinel(r)
        if r["capture"] is not None:
            a, d, row = r["arm"], r["direction_id"], r["capture"]["row"]
            r["capture"]["sha16"] = {str(x): shas[(a, d, x)][row] for x in BAND}
    return recs


def _fx_list(store: Path) -> bytes:
    lines = []
    for rel in list_names():
        if rel == REPORT_REL:
            lines.append(f"{_sha(b'the stand-in report')}  {rel}")
        elif (store / rel.rsplit("/", 1)[1]).is_file():
            lines.append(f"{_file_sha256(store / rel.rsplit('/', 1)[1])}  {rel}")
    return ("\n".join(lines) + "\n").encode("utf-8")


def _fx_klist(stage: Path) -> bytes:
    adir = stage / STORE_REL
    return "".join(f"{_file_sha256(adir / rel.rsplit('/', 1)[1])}  {rel}\n" for rel in capture_names()).encode()


def _fx_stage(dirp: Path, main: Path | None = None, mats: dict | None = None, *, drop=(), replace=None, link=()):
    """A staging folder: every array written from ``mats``, or main's by hard link but ``drop`` (left out),
    ``replace`` ({name: array}, written fresh) and ``link`` (symbolic links to main's)."""
    adir = dirp / STORE_REL
    adir.mkdir(parents=True)
    for rel in capture_names():
        n = rel.rsplit("/", 1)[1]
        if main is None:
            np.save(adir / n, mats[_ARRAY_OF[n]])
        elif n in drop:
            continue
        elif replace and n in replace:
            np.save(adir / n, replace[n])
        elif n in link:
            os.symlink(main / STORE_REL / n, adir / n)
        else:
            os.link(main / STORE_REL / n, adir / n)


def _fx_retouch(src: Path, dst: Path, edit: Callable) -> None:
    """A tampered store: src's files copied to dst, then ``edit(dst)``."""
    dst.mkdir(parents=True)
    for p in sorted(src.iterdir()):
        shutil.copyfile(p, dst / p.name)
    edit(dst)


def _fx_build(A, fx: Path, ident: dict, mats: dict) -> None:
    """The fixtures, built once into fx (nothing in them is ever removed): the stores, the staging folders, and
    each store's list of record and each staging folder's captures' list."""
    for sub in ("store", "stage", "lists", "runs"):
        (fx / sub).mkdir(parents=True)
    shas = {k: [sha16_arr(m[i]) for i in range(m.shape[0])] for k, m in mats.items()}
    # "nan": a NaN in a row the contrast uses (capA2's units; A's layer 40, session 1, read 2, steered); "nfnan": a
    # NaN in a row only a left-out pair holds (A's layer 50, session 1, read 3, its non-finite shadow). Each store's
    # records carry the NaN row's sha16, as the runner's would; the stage of the same name holds the NaN array.
    nan40 = mats[("A", "valence", 40)].copy()
    nan40[S.capture_row(1, 2, "steered"), 3] = np.nan
    nan50 = mats[("A", "valence", 50)].copy()
    nan50[S.capture_row(1, 3, "shadow"), 2] = np.nan
    # "inf": an inf in a row the contrast uses (the seat's ruling, §4 term 3; capA2's units; A's layer 45, session 0,
    # read 5, steered), built as "nan" is
    inf45 = mats[("A", "valence", 45)].copy()
    inf45[S.capture_row(0, 5, "steered"), 6] = np.inf
    nans = {"nan": (("A", "valence", 40), nan40), "nfnan": (("A", "valence", 50), nan50),
            "inf": (("A", "valence", 45), inf45)}
    for name, spec in _STORES.items():
        sh = shas
        if name in nans:
            key, m = nans[name]
            sh = {**shas, key: [sha16_arr(m[i]) for i in range(m.shape[0])]}
        A._bt_write(fx / "store" / name, ident, _fx_records(A, ident, spec, sh))
    _fx_stage(fx / "stage" / "main", mats=mats)
    main = fx / "stage" / "main"
    bad34 = mats[("A", "valence", 34)].copy()
    bad34[0, 0] += 1.0
    bad35 = mats[("A", "valence", 35)].copy()
    bad35[S.capture_row(0, 1, "shadow"), 1] += 1.0
    wide = np.zeros((720, FX_WIDTH + 1), dtype=np.float32)
    f64 = mats[("R_A", "rand_00", 33)].astype(np.float64)
    for name, kw in (("pause", {"drop": ("R_A__rand_05.L40.npy",)}), ("link", {"link": ("A__valence.L33.npy",)}),
                     ("badsha", {"replace": {"A__valence.L34.npy": bad34}}),
                     ("badrow", {"replace": {"A__valence.L35.npy": bad35}}),
                     ("wide", {"replace": {"R_A__rand_00.L33.npy": wide}}),
                     ("f64", {"replace": {"R_A__rand_00.L33.npy": f64}}),
                     ("nan", {"replace": {"A__valence.L40.npy": nan40}}),
                     ("nfnan", {"replace": {"A__valence.L50.npy": nan50}}),
                     ("inf", {"replace": {"A__valence.L45.npy": inf45}})):
        _fx_stage(fx / "stage" / name, main, **kw)
    base = fx / "store" / "capA2"

    def first_line(d: Path, n: str) -> bytes:
        return (d / n).read_bytes().split(b"\n", 1)[0] + b"\n"

    def ed_schema(d):
        lines = (d / "A__valence.jsonl").read_bytes().split(b"\n")
        r = json.loads(lines[0])
        r["margin"] = r["margin"] + 1.0
        lines[0] = A._bt_line(r)[:-1]
        (d / "A__valence.jsonl").write_bytes(b"\n".join(lines))

    def ed_ident(d, **kw):
        idt = json.loads((d / "identity.json").read_bytes())
        idt.update(kw)
        (d / "identity.json").write_bytes((json.dumps(idt, indent=1, sort_keys=True) + "\n").encode())

    def ed_units(d):
        lines = (d / "units.jsonl").read_bytes().split(b"\n")
        u = json.loads(lines[0])
        u["unit_index"] = 7
        lines[0] = A._bt_line(u)[:-1]
        (d / "units.jsonl").write_bytes(b"\n".join(lines))
    edits = {"t_schema": ed_schema,
             "t_other": lambda d: (d / "B__valence.jsonl").write_bytes(
                 (d / "B__valence.jsonl").read_bytes() + first_line(d, "A__valence.jsonl")),
             "t_twice": lambda d: (d / "A__valence.jsonl").write_bytes(
                 (d / "A__valence.jsonl").read_bytes() + first_line(d, "A__valence.jsonl")),
             "t_cut": lambda d: (d / "A__valence.jsonl").write_bytes((d / "A__valence.jsonl").read_bytes()[:-1]),
             "t_unparsable": lambda d: (d / "A__valence.jsonl").write_bytes(
                 (d / "A__valence.jsonl").read_bytes() + b"x\n"),
             "t_identity": lambda d: ed_ident(d, band=list(range(33, 63))),
             "t_units": ed_units,
             "t_invocations": lambda d: (d / "invocations.jsonl").write_bytes(b'{"schema": "x"}\n'),
             "t_lock": lambda d: ed_ident(d, lock_sha256="ab" * 32),
             "t_pkg": lambda d: ed_ident(d, package_sha256="cd" * 32)}
    for name, ed in edits.items():
        _fx_retouch(base, fx / "store" / name, ed)
    for p in sorted((fx / "store").iterdir()):
        (fx / "lists" / f"{p.name}.campaign").write_bytes(_fx_list(p))
    for p in sorted((fx / "stage").iterdir()):
        if p.name in ("main", "badrow", "wide", "f64", "nan", "nfnan", "inf"):
            (fx / "lists" / f"{p.name}.captures").write_bytes(_fx_klist(p))
    (fx / "FIXTURE.json").write_text(json.dumps({"version": FX_VERSION, "width": FX_WIDTH}) + "\n")


class _Fits:
    """n's probe.layer_auc's stand-in: each call held to the stand-in's expectation -- the rows from the arrays in
    R10's order, the labels, the groups, the settings, every value on the arrays' lattice (no sentinel) -- and a
    canned AUC returned; ``hook(i, X)`` runs first on call i."""

    def __init__(self, mats: dict, expect: list, canned: Callable, nul: Callable | None = None, hook=None):
        self.mats, self.expect, self.canned = mats, list(expect), canned
        self.nul = nul or (lambda x: 0.6)
        self.hook = hook
        self.calls: list = []
        self.bad: list = []

    def __call__(self, X, y, groups, *, shuffles, seed, cv_seed):
        i = len(self.calls)
        self.calls.append((tuple(X.shape), shuffles))
        if self.hook is not None:
            got = self.hook(i, X)
            if got is not None:
                return got
        if i >= len(self.expect):
            self.bad.append(f"call {i}: not expected")
            return {"auc": 0.5}
        arm, d, x, sh, keys = self.expect[i]
        rows = ([S.capture_row(s, ri, "steered") for s, ri in keys]
                + [S.capture_row(s, ri, "shadow") for s, ri in keys])
        want = self.mats[(arm, d, x)][rows].astype(np.float64)
        n = len(keys)
        if X.dtype != np.float64 or X.shape != want.shape or not np.array_equal(X, want):
            self.bad.append(f"call {i} ({arm} {d} {x}): X")
        if not np.array_equal(y, np.array([1] * n + [0] * n)):
            self.bad.append(f"call {i}: y")
        if groups.dtype.kind not in "iu" or not np.array_equal(groups, np.array([s for s, _ri in keys] * 2)):
            self.bad.append(f"call {i}: groups")
        if (shuffles, seed, cv_seed) != (sh, SHUFFLE_SEED, CV_SEED):
            self.bad.append(f"call {i}: settings {(shuffles, seed, cv_seed)}")
        if not (np.all(np.abs(X) < LATTICE) and np.array_equal(X * 16, np.round(X * 16))):
            self.bad.append(f"call {i}: a value off the arrays' lattice")
        a = self.canned(arm, d, x)
        out = {"auc": a}
        if shuffles:
            out["null_p95"] = self.nul(x)
            out["above_null"] = a > out["null_p95"]
        return out


def _canned(arm: str, d: str, x: int) -> float:
    return 0.9 + (x - 33) / 1000 if arm == "A" else 0.5 + S.RANDOM_IDS.index(d) / 100 + (x - 33) / 2000


def _nul(x: int) -> float:
    return 0.95 if x in (33, 34) else 0.6


def _all_keys(n: int) -> list:
    return [(s, ri) for s in range(n) for ri in range(1, 10)]


def _spec(store: str, policy: str = "pair", min_s: int = 2) -> dict:
    """The pairs each stand-in campaign gives the contrasts, from its construction alone: {"A": keys or absent,
    "R_A": {direction: keys}}."""
    full_r = {d: _all_keys(40) for d in S.RANDOM_IDS}
    r1001 = {"rand_00": _all_keys(40), "rand_01": [(0, ri) for ri in range(1, 10)]}
    a, r = {"full": (_all_keys(160), full_r), "r1001": (_all_keys(160), r1001), "capA2": (_all_keys(2), {}),
            "capA1": (_all_keys(1), {}), "capAcut": (_all_keys(2) + [(2, ri) for ri in range(1, 5)], {}),
            "noA": (None, {}), "nan": (_all_keys(2), {}), "nf": (_all_keys(160), r1001),
            "nfnan": (_all_keys(2), {}), "inf": (_all_keys(2), {})}[store]
    bad = {"nf": {"A": {(5, 3), (7, 9)}, "rand_00": {(4, 6)}}, "nfnan": {"A": {(1, 3)}}}.get(store, {})
    if bad and policy == "arm":
        a = None if "A" in bad else a
        r = {d: k for d, k in r.items() if d not in bad}
    elif bad:
        a = [k for k in a if k not in bad.get("A", set())]
        r = {d: [k for k in ks if k not in bad.get(d, set())] for d, ks in r.items()}
    out = {"R_A": {d: ks for d, ks in r.items() if len({s for s, _ri in ks}) >= min_s}}
    if a is not None and len({s for s, _ri in a}) >= min_s:
        out["A"] = a
    return out


def _expect(spec: dict, shuffles: int) -> list:
    """The fits' calls in order: the repeat check (the first comparator direction's layer 33 twice, then A's layer 33
    twice, no shuffles), the comparator (directions in order, layers ascending, no shuffles), A (layers ascending)."""
    dirs = [d for d in S.RANDOM_IDS if d in spec["R_A"]]
    a = spec.get("A")
    out = []
    if dirs:
        out += [("R_A", dirs[0], BAND[0], 0, spec["R_A"][dirs[0]])] * 2
    if a:
        out += [("A", "valence", BAND[0], 0, a)] * 2
    for d in dirs:
        out += [("R_A", d, x, 0, spec["R_A"][d]) for x in BAND]
    if a:
        out += [("A", "valence", x, shuffles, a) for x in BAND]
    return out


def _recount(doc: dict) -> tuple:
    """The seat's ruling, §4 term 3: the two medians and the state from an artifact's own table, by these lines alone
    -- no call to the tool's code, to n's band_median or to the analyzer's gread_state. A median of the 31 layers is
    the middle one of the sorted values, null where a layer has none; the comparator's is the largest of the 24
    directions' medians, null where none has one; the state is line 84's rule as gread_state words it."""
    def mid(vals: list):
        return None if any(v is None for v in vals) else sorted(vals)[len(vals) // 2]
    pl = doc["per_layer"]
    bm = mid([r["auc"] for r in pl])
    meds = [m for m in (mid([r["comparator"][j] for r in pl]) for j in range(24)) if m is not None]
    cm = max(meds) if meds else None
    if bm is None or cm is None:
        state = "FAIL"
    elif bm >= 0.9 and bm > cm:
        state = "PASS"
    elif bm == 1.0 and cm == 1.0:
        state = "AT-CEILING"
    else:
        state = "FAIL"
    return bm, cm, state


def _want_art(A, camp, caps: dict, spec: dict, canned: Callable, nul: Callable, shuffles: int) -> dict:
    """The artifact the stand-in should give, built from its construction and the canned AUCs alone (R1)."""
    a_on, dirs = "A" in spec, spec["R_A"]
    per = []
    for x in BAND:
        a = canned("A", "valence", x) if a_on else None
        p = nul(x) if a_on and shuffles else None
        per.append({"layer": x, "auc": a, "null_p95": p, "above_null": None if p is None else a > p,
                    "comparator": [canned("R_A", d, x) if d in dirs else None for d in S.RANDOM_IDS]})
    bm = float(np.median([canned("A", "valence", x) for x in BAND])) if a_on else None
    bands = [float(np.median([canned("R_A", d, x) for x in BAND])) for d in S.RANDOM_IDS if d in dirs]
    cm = max(bands) if bands else None
    return {"schema": "s-gread-v1", "stage": "G-READ-s",
            "campaign": {"identity_sha256": camp.identity_sha256,
                         "records_sha256": {n: h for n, h in camp.files.items() if n.startswith(("A__", "R_A__"))},
                         "captures_sha256": caps, "package_sha256": S_PACKAGE_SHA256, "band": list(BAND)},
            "state": A.gread_state(bm, cm), "band_median_auc": bm, "comparator_max": cm, "per_layer": per}


class _Rec(dict):
    """A record that logs each field read of it (R14's assertion), its capture block likewise."""

    def __init__(self, d, log: set, pre: str = "") -> None:
        super().__init__(d)
        self._log, self._pre = log, pre

    def __getitem__(self, k):
        self._log.add(self._pre + k)
        v = dict.__getitem__(self, k)
        if k == "capture" and isinstance(v, dict) and not self._pre:
            return _Rec(v, self._log, "capture.")
        return v

    def get(self, k, default=None):
        self._log.add(self._pre + k + "?")
        return dict.get(self, k, default)

    def __iter__(self):
        self._log.add(self._pre + "*iter")
        return dict.__iter__(self)

    def keys(self):
        self._log.add(self._pre + "*keys")
        return dict.keys(self)

    def items(self):
        self._log.add(self._pre + "*items")
        return dict.items(self)

    def values(self):
        self._log.add(self._pre + "*values")
        return dict.values(self)


_STORE_NAME_RE = re.compile(r"[A-Za-z0-9_]+__[A-Za-z0-9_]+\.(?:jsonl|L[0-9]+\.npy)|identity\.json|units\.jsonl|"
                            r"invocations\.jsonl|campaign\.json|'campaign'")
_FLOAT_RE = re.compile(r"-?[0-9]+\.[0-9]+(?:e[-+]?[0-9]+)?")


class _Ctx:
    """The self-test's state: the analyzer, the fixtures, the stand-in identity, the arrays' matrices, the
    removals the tool asked for (recorded, never made: the PI's hold), and the tool's own unlink as it binds it,
    kept before the recorder takes its place (R21)."""

    def __init__(self, A, fx: Path, ident: dict, mats: dict, unlink_of_record) -> None:
        self.A, self.fx, self.ident, self.mats = A, fx, ident, mats
        self.removed: list = []
        self.unlink_of_record = unlink_of_record
        self.n = 0
        self.tb = Path(__file__).resolve().read_bytes()
        self.session = Path(tempfile.mkdtemp(prefix="run-", dir=fx / "runs"))   # this process's runs, kept

    def fresh(self, what: str) -> Path:
        """A new folder name in this process's runs (not made)."""
        self.n += 1
        return self.session / f"{self.n:03d}-{what}"

    def klist(self, stg: str) -> bytes:
        src = {"pause": "main", "link": "main", "badsha": "main"}.get(stg, stg)
        return (self.fx / "lists" / f"{src}.captures").read_bytes()

    def root(self, store: str, stg: str = "main", *, clist: bytes | None = None, skip=(), extra=None) -> Path:
        """A fresh data root for one run: the two lists and the store's files by hard link (``skip`` left out,
        ``extra`` {name: bytes} added); the artifact's folder absent."""
        root = self.fresh(f"{store}-{stg}")
        (root / "results" / "raw").mkdir(parents=True)
        (root / FX_CREL).write_bytes(clist if clist is not None else (self.fx / "lists" / f"{store}.campaign")
                                     .read_bytes())
        (root / FX_KREL).write_bytes(self.klist(stg))
        sd = root / STORE_REL
        sd.mkdir(parents=True)
        for p in sorted((self.fx / "store" / store).iterdir()):
            if p.name not in skip:
                os.link(p, sd / p.name)
        for n, b in (extra or {}).items():
            (sd / n).write_bytes(b)
        return root

    def env(self, root: Path, stg: str, fits, out: list, **kw) -> Env:
        """The run's seams: the root's two lists as the command's arguments and as HEAD's bytes, LOCK-s.md's HEAD
        bytes this checkout's, the fixtures' staging folder ``stg``, no pod; ``kw`` replaces any of them."""
        cb, kb = (root / FX_CREL).read_bytes(), (root / FX_KREL).read_bytes()
        cmap = {LOCK_REL: (REPO / LOCK_REL).read_bytes(), FX_CREL: cb, FX_KREL: kb}
        e = Env(data=root, stage=str(self.fx / "stage" / stg),
                lists={"campaign": (FX_CREL, _sha(cb)), "captures": (FX_KREL, _sha(kb))}, pod=lambda: None,
                known_answer=stream_known_answer, committed=cmap.get, tool=lambda: (self.tb, self.tb),
                layer_auc=fits, width=FX_WIDTH, printer=out.append)
        for k, v in kw.items():
            setattr(e, k, v)
        return e

    def go(self, store: str, stg: str = "main", *, fits=None, spec=None, shuffles=None, root=None, **kw):
        """One run: (exit, stdout lines, the root, the fits' recorder)."""
        shuffles = A_SHUFFLES if shuffles is None else shuffles
        if fits is None:
            fits = _Fits(self.mats, _expect(spec if spec is not None else _spec(store), shuffles), _canned, _nul)
        out: list = []
        root = root or self.root(store, stg)
        rc = run(self.env(root, stg, fits, out, **kw))
        return rc, out, root, fits


def _sentinels(A, store: Path) -> set:
    """Every sentinel value the stand-in's records carry that the arrays' lattice cannot (R14's assertion)."""
    vals = set()
    for n in sorted(store.iterdir()):
        if not n.name.endswith(".jsonl") or n.name in ("units.jsonl", "invocations.jsonl"):
            continue
        for line in n.read_bytes().splitlines():
            r = json.loads(line)
            if not r["finite"]:
                continue
            vs = [r["margin"], r["logprob_S"], r["logprob_U"], *r["logprob_S_tokens"], *r["logprob_U_tokens"],
                  r["restricted"]["p_S"], r["restricted"]["p_U"], r["restricted"]["label_mass"]]
            if r["fidelity"] is not None and r["fidelity"]["finite"]:
                vs += [r["fidelity"][k] for k in ("fresh_logprob_S", "fresh_logprob_U", "fresh_margin", "scale")]
            vals.update(float(v) for v in vs if abs(v) >= LATTICE or v * 16 != round(v * 16))
    return vals


def _floats(text: str) -> set:
    return {float(t) for t in _FLOAT_RE.findall(text)}


def _clean(lines: list) -> bool:
    """R11: no store file's name, no store or report path, no absolute path in the printed lines."""
    t = "\n".join(lines)
    return (not _STORE_NAME_RE.search(t) and STORE_REL not in t and "data/s/reports" not in t
            and not re.search(r"(?<![A-Za-z0-9_.\-])/(?:private|Users|tmp|var|Volumes)/", t))


def _part1(chk: _Chk, c: _Ctx) -> None:
    """The pins, the forms, the four questions' defaults, the pure functions, k's classifier on separable data."""
    A = c.A
    chk("pins: the analyzer, LOCK-s.md and the s package are LOCK-s v1.1's (§4), read from this checkout",
        _sha((REPO / ANALYZER_REL).read_bytes()) == ANALYZER_SHA256 == "ffac183f48e30e92f38ac8fed4c22265c5777641a"
        "0637e2ff0a7ef439e923176" and _sha((REPO / LOCK_REL).read_bytes()) == LOCK_SHA256
        and A.package_sha256_of(REPO / S_PACKAGE_REL) == S_PACKAGE_SHA256)
    chk("pins: every valence_core module imported is at its sha256 in the table, the s package's under its folder; "
        "the table's 13 all imported", module_problems() == [] and len(MODULES) == 13, module_problems())
    chk("pins: n's seeds and folds (the dated note), the band (K8), the arms (the analyzer's), the width (the "
        "identity's d_model), k's shuffle count",
        (CV_SEED, SHUFFLE_SEED, K_FOLDS) == (probe.CV_SEED, probe.SHUFFLE_SEED, probe.K_FOLDS)
        == (20261116, 20260905, 10) and BAND == S.BAND == tuple(range(33, 64)) and ARMS == tuple(A.GREAD_ARMS)
        and WIDTH == S.D_MODEL == 5120 and probe.N_SHUFFLES == 200)
    tt = c.tb.decode("utf-8")
    top = tt[:tt.index("\n# SELF-TEST (GR13's form)")]
    chk("the four questions as the seat ruled them: 200 shuffles (Q1), a non-finite pair left out (Q2), the lists "
        "the command's arguments, no list's path or fill slot in the tool's bytes above the self-test (Q3), two "
        "sessions (Q4)", (A_SHUFFLES, NONFINITE, MIN_SESSIONS) == (200, "pair", 2)
        and not {"LISTS", "LISTS_FROM"} & set(globals()) and not any(r.search(top) for r in LIST_PATH.values()))
    pe = production_env(None)
    chk("production_env: the repository's root, S3_STAGE from the environment, n's layer_auc, m's pod_id, the known "
        "answer, git's HEAD bytes, the width 5120, print",
        pe.data == REPO and pe.stage == os.environ.get("S3_STAGE") and pe.layer_auc is probe.layer_auc
        and pe.pod is m_resume.pod_id and pe.known_answer is stream_known_answer and pe.committed is committed_bytes
        and pe.tool is tool_bytes and pe.width == 5120 and pe.printer is print and pe.lists is None)
    old = os.environ.get(STAGE_ENV)
    os.environ[STAGE_ENV] = "/standin/stage-named-by-the-environment"
    try:
        pe2 = production_env({"stand-in": True})
    finally:
        if old is None:
            del os.environ[STAGE_ENV]
        else:
            os.environ[STAGE_ENV] = old
    chk("production_env: S3_STAGE's value read from the environment when it is set, and the lists as given",
        pe2.stage == "/standin/stage-named-by-the-environment" and pe2.lists == {"stand-in": True}
        and os.environ.get(STAGE_ENV) == old, pe2.stage)
    chk("paths: the store, the report, the artifact, the staging variable; FS the os's own calls, its unlink as the "
        "tool binds it, before the self-test records removals in its place (R21)",
        (STORE_REL, REPORT_REL, OUT_REL, STAGE_ENV) == ("data/s/ckpt/campaign", "data/s/reports/campaign.json",
                                                       "data/s/gates/G-READ-s.json", "S3_STAGE")
        and A.GREAD_SCHEMA == "s-gread-v1" and FS.rename is os.rename and c.unlink_of_record is os.unlink)
    chk("GR13's guard: the blind folder beside the repository by its name built from pieces, the tool's own text "
        "never holding it whole", _BLIND.startswith("jspace-lab") and _BLIND.endswith(".noindex")
        and _BLIND.encode() not in c.tb and len(_BLIND) == 22)
    rands = [f"{i:02d}" for i in range(24)]
    names = [f"data/s/ckpt/campaign/{s}.jsonl" for s in ("A__valence", "B__valence", "C__none", "Cs__none",
                                                         "D__none", "Ds__none", "P_A__valence", "P_B__valence")]
    names += [f"data/s/ckpt/campaign/{a}__rand_{r}.jsonl" for a in ("R_A", "R_B") for r in rands]
    names += ["data/s/ckpt/campaign/identity.json", "data/s/ckpt/campaign/invocations.jsonl",
              "data/s/ckpt/campaign/units.jsonl", "data/s/reports/campaign.json"]
    caps = [f"data/s/ckpt/campaign/{s}.L{x}.npy" for s in ["A__valence"] + [f"R_A__rand_{r}" for r in rands]
            for x in range(33, 64)]
    chk("the names: set v3's join's 60 (NAMES) and 775 (CAPS), restated, in its order",
        list_names() == names and capture_names() == caps and len(set(caps)) == 775 == len(_ARRAY_OF))
    good = "".join(f"{'a' * 64}  {p}\n" for p in caps).encode()
    ok_list = parse_list(good, "x", caps)
    bad = [b"\xff\n", good[:-1], good + b"\x00\n", (("a" * 64) + " " + caps[0] + "\n").encode(),
           (("A" * 64) + "  " + caps[0] + "\n").encode(), (("a" * 64) + "  data/s/ckpt/campaign/x.npy\n").encode(),
           (2 * (("a" * 64) + "  " + caps[0] + "\n")).encode(), b"\n", b""]
    got = []
    for b in bad:
        try:
            parse_list(b, "the list", caps)
            got.append("no refusal")
        except SystemExit as e:
            got.append(str(e.code))
    chk("parse_list: shasum's form read; refused when not UTF-8, unterminated, with a NUL, one space, upper-case "
        "hex, a path off the names, a path twice, an empty line, or empty",
        len(ok_list) == 775 and all(g != "no refusal" for g in got) and "twice" in got[6]
        and "off its names" in got[5] and "UTF-8" in got[0] and "line 1" in got[3], got)
    chk("parse_list: each refusal by its own reason -- unterminated and empty by the newline, a NUL by the NUL, "
        "upper-case hex and an empty line by the line's form",
        all("does not end with a newline, or holds a NUL byte" in got[i] for i in (1, 2, 8))
        and all("line 1 is not" in got[i] for i in (3, 4, 7)), got)
    chk("the module table's sha256 (R11): over its lines \"<module> <path> <sha256>\" in name order, the value the "
        "build measured",
        table_sha256() == _sha("".join(f"{n} {MODULES[n][0]} {MODULES[n][1]}\n" for n in sorted(MODULES)).encode())
        == "bf097772a6c48f410dce45f304ff3d5c11c3558a6790382162857531285585cb", table_sha256())
    old = os.environ.get("OMP_NUM_THREADS")
    os.environ["OMP_NUM_THREADS"] = "3"
    try:
        el = env_line()
    finally:
        if old is None:
            del os.environ["OMP_NUM_THREADS"]
        else:
            os.environ["OMP_NUM_THREADS"] = old
    chk("the environment line (R8): python, numpy, the CPUs, a thread variable that is set by its value, the others "
        "as set or unset", el.startswith(f"environment (R8): python {platform.python_version()}, numpy "
                                         f"{np.__version__} (BLAS ") and f"{os.cpu_count()} CPUs; " in el
        and "OMP_NUM_THREADS '3'" in el and all((f"{v} unset" in el) == (v not in os.environ)
                                                 for v in THREAD_VARS[1:]), el)
    buf = io.StringIO()
    with redirect_stdout(buf):
        rcs = (main(["run", "extra"]), main(["other"]), main([]))
    mo = buf.getvalue().splitlines()
    chk("main: run without the two lists' four values refused (exit 1, a REFUSED line, nothing read); another "
        "command, or none, prints the usage (exit 1)",
        rcs == (1, 1, 1) and len(mo) == 3 and mo[0] == "G-READ-s REFUSED: run --campaign-list PATH SHA256 "
        "--captures-list PATH SHA256 (R5; Q3)" and mo[1] == mo[2] == "usage: s_gread.py run --campaign-list PATH "
        "SHA256 --captures-list PATH SHA256 | selftest [--part N] [--fixtures DIR]", (rcs, mo))
    probs = {}
    with _patched(MODULES={**MODULES, "valence_core.standin": ("valence_core/standin.py", "0" * 64)}):
        probs["a table module not imported"] = module_problems()
    with _patched(MODULES={**MODULES, "valence_core.discrim": ("valence_core/echo/probe.py",
                                                               MODULES["valence_core.discrim"][1])}):
        probs["a module's file not the table's"] = module_problems()
    planted = {"valence_core.s.standin": str(REPO / "valence_core" / "standin.py"), "valence_core.nofile": None,
               "valence_corex": None}
    for n, f in planted.items():
        m = types.ModuleType(n)
        if f is not None:
            m.__file__ = f
        sys.modules[n] = m
    try:
        probs["three planted modules"] = module_problems()
    finally:
        for n in planted:
            sys.modules.pop(n, None)
    chk("module_problems (R12): a table module not imported, a module whose file is not the table's, an s module "
        "outside the package, a valence_core module with no file; a module merely named like valence_core is not "
        "the package's",
        probs["a table module not imported"] == ["the table's ['valence_core.standin'] not imported"]
        and probs["a module's file not the table's"] == ["valence_core.discrim: not valence_core/echo/probe.py at "
                                                         "the table's sha256"]
        and probs["three planted modules"] == ["valence_core.nofile: no file", "valence_core.s.standin: not the "
                                               "checkout's s package"] and module_problems() == [], probs)
    good = ["--campaign-list", FX_CREL, "a" * 64, "--captures-list", FX_KREL, "b" * 64]
    r3 = run_lists(good)
    r4 = []
    for av in ([], good[:3], good[3:] + good[:3], good + ["--extra"], good[:3] + ["--captures"] + good[4:],
               good[:5]):
        try:
            run_lists(av)
            r4.append("no refusal")
        except SystemExit as e:
            r4.append(str(e.code))
    chk("Q3 (the seat's ruling): run takes the two lists as the command's arguments, --campaign-list PATH SHA256 "
        "--captures-list PATH SHA256, and nothing else: none, one list, the two in the other order, a seventh token, "
        "a flag misnamed, five tokens -- each refused",
        r3 == {"campaign": (FX_CREL, "a" * 64), "captures": (FX_KREL, "b" * 64)} and len(r4) == 6
        and all(x == "run --campaign-list PATH SHA256 --captures-list PATH SHA256 (R5; Q3)" for x in r4), (r3, r4))
    pa1 = gather(A.load_campaign(c.fx / "store" / "capA1").records).get(("A", "valence"))
    pa2 = gather(A.load_campaign(c.fx / "store" / "capA2").records).get(("A", "valence"))
    chk("R2 (the seat's ruling, §4 term 3) on gather alone: A at one session (capA1, 9 pairs) has no AUC, at two "
        "(capA2, 18 pairs) one: the floor is two",
        pa1 is not None and pa2 is not None and (pa1.sessions, len(pa1.keys), pa1.auc) == (1, 9, False)
        and (pa2.sessions, len(pa2.keys), pa2.auc) == (2, 18, True),
        (pa1 and (pa1.sessions, pa1.auc), pa2 and (pa2.sessions, pa2.auc)))
    env1 = Env(data=c.fx, stage=None, lists=None, pod=lambda: None, known_answer=lambda: [],
               committed=lambda rel: None, tool=lambda: (b"", b""), layer_auc=None, width=FX_WIDTH)
    X1, y1, g1 = contrast(env1, State(), c.fx / "stage" / "main" / STORE_REL, "A", "valence", BAND[0], pa2)
    chk("R10 (the seat's ruling, §4 term 3): the groups are the records' sessions as integers -- contrast on capA2's "
        "A at layer 33: an integer array, session 0's nine reads then session 1's, steered then shadow",
        g1.dtype.kind in "iu" and g1.tolist() == ([0] * 9 + [1] * 9) * 2 and y1.tolist() == [1] * 18 + [0] * 18
        and X1.shape == (36, FX_WIDTH), (str(g1.dtype), g1.tolist()[:4]))
    st = State()
    st.names = {"A__valence.jsonl": "[the list of record's line 1]"}
    chk("the redaction (R11): a listed name by its line; another store name, the quoted folder and an absolute path "
        "taken out; the artifact's own name and plain text kept",
        st.redact("REFUSED: A__valence.jsonl: x; R_A__rand_03.jsonl and A__valence.L33.npy.creating; 'campaign'; "
                  "identity.json /private/x/y; data/s/gates/G-READ-s.json")
        == "REFUSED: [the list of record's line 1]: x; [a store file] and [a store file]; [the store]; [a store "
           "file] [a path]; data/s/gates/G-READ-s.json")
    chk("the reasons' forms: the analyzer's REFUSED taken off; a code named; a schema error by its path; an OSError "
        "by its type and strerror, never its file",
        _why(SystemExit("REFUSED: x")) == "x" and _why(SystemExit(3)) == "SystemExit(3)"
        and _err(S.SchemaError("record a|b: margin")) == "SchemaError at record a|b"
        and _err(FileNotFoundError(2, "No such file or directory", "/private/x")) == "FileNotFoundError: No such "
        "file or directory" and _err(OSError("/private/x")) == "OSError: no strerror" and _err(KeyError("x"))
        == "KeyError")
    X = np.array([[1.0, 0.5], [2.0, -0.5], [1.5, 0.25], [3.0, 0.0], [-1.0, 0.5], [-2.0, -0.5], [-1.5, 0.25],
                  [-3.0, 0.0]])
    y, g = np.array([1, 1, 1, 1, 0, 0, 0, 0]), np.array([0, 1, 2, 3, 0, 1, 2, 3])
    r_a, r_b = probe.layer_auc(X, y, g, shuffles=0), probe.layer_auc(X, y, g, shuffles=0)
    r_c = probe.layer_auc(X, y, g, shuffles=3)
    chk("k's classifier through n's layer_auc on separable stand-in rows: exactly 1.0, twice equal; with shuffles, "
        "a float null_p95 and a bool above_null (the ceiling tie is exact)",
        r_a == r_b == {"auc": 1.0} and type(r_c["null_p95"]) is float and type(r_c["above_null"]) is bool, (r_a, r_c))
    chk("the state is the analyzer's gread_state: AT-CEILING at both 1.0; PASS at 1.0 over 0.99; FAIL at 0.99 under "
        "1.0, at equal medians below 1.0, at .899 over a lower comparator, and by vacuity",
        [A.gread_state(*v) for v in ((1.0, 1.0), (1.0, 0.99), (0.99, 1.0), (0.95, 0.95), (0.899, 0.5),
                                     (None, 0.5), (0.95, None))]
        == ["AT-CEILING", "PASS", "FAIL", "FAIL", "FAIL", "FAIL", "FAIL"])


def _art(root: Path) -> tuple:
    p = root / OUT_REL
    return (p.read_bytes() if p.is_file() else None), (root / (OUT_REL + ".tmp")).exists()


def _rels(paths: list, root: Path) -> list:
    """Paths by their place under a run's root, for a check's detail: no absolute path is printed."""
    return [str(Path(p).relative_to(root)) if _within(Path(p), root) else "[not under the run's root]" for p in paths]


def _caps(c: _Ctx, stage: str = "main") -> dict:
    return {p.rsplit("/", 1)[1]: h for h, p in parse_list(c.klist(stage), "k", capture_names())}


def _part2(chk: _Chk, c: _Ctx) -> None:
    """The complete stand-in campaign through the recorder: the inputs to every fit, the artifact against the one
    its construction gives, the analyzer's own checks, the printed lines, the sentinels, R14's fields; twice."""
    A = c.A
    log: set = set()
    real = A.load_campaign

    def logged(cdir):
        camp = real(cdir)
        camp.records = [_Rec(r, log) for r in camp.records]
        return camp
    with _attr(A, load_campaign=logged):
        rc, out, root, fits = c.go("full")
    art, tmp = _art(root)
    camp = A.load_campaign(c.fx / "store" / "full")
    want = _want_art(A, camp, _caps(c), _spec("full"), _canned, _nul, A_SHUFFLES)
    chk("complete: exit 0; the artifact is the one the stand-in's construction gives, byte for byte (R1, R6), and "
        "no temporary file is left", rc == 0 and art == A.json_text(want).encode() and not tmp, out[-3:])
    chk("complete: 779 fits -- the repeat check's 4, the comparator's 744, A's 31 -- each on the rows in R10's "
        "order, its labels and groups, n's seeds, A's at 200 shuffles, every value on the arrays' lattice",
        fits.bad == [] and len(fits.calls) == 779 and [s for _x, s in fits.calls[-31:]] == [200] * 31,
        fits.bad[:5])
    doc = json.loads(art) if art else {}
    chk("complete: the analyzer's own checks accept it on the campaign load_campaign reads: gread_form_problems, "
        "gread_problems, gread_state; PASS",
        art is not None and A.gread_form_problems(doc) == [] and A.gread_problems(doc, camp) == []
        and A.gread_state(doc["band_median_auc"], doc["comparator_max"]) == doc["state"] == "PASS")
    pl2 = doc.get("per_layer") or []
    cols = [[r["comparator"][j] for r in pl2] for j in range(24)] if pl2 else []
    meds = {sorted(v)[len(v) // 2] for v in cols if None not in v}
    chk("the seat's ruling, §4 term 3: the two medians and the state recomputed from the artifact's own table by the "
        "self-test's lines alone (no call to the tool's code, n's band_median or gread_state), on the complete "
        "stand-in's, whose 24 comparator directions' band medians differ (the largest is not the least)",
        len(meds) > 1 and _recount(doc) == (doc["band_median_auc"], doc["comparator_max"], doc["state"]),
        (len(meds), _recount(doc) if pl2 else None, doc.get("band_median_auc"), doc.get("comparator_max"),
         doc.get("state")))
    bm, cm = want["band_median_auc"], want["comparator_max"]
    heads = ["STAGE ", "TOOL ", "ANALYZER ", "LOCK ", "PACKAGE ", "MODULES ", "PROBE ", "LIST ", "CAPTURES-LIST ",
             "STORE ", "PAIRS ", "ARRAYS ", "environment (R8)", "the repeat check (R9) at 720 rows",
             "the repeat check (R9) at 2880 rows", "comparator: 24 of the 24",
             f"result A: 2880 rows a layer, 200 shuffles a layer; band median {bm!r}, comparator max {cm!r}: PASS",
             "the artifact data/s/gates/G-READ-s.json (s-gread-v1), sha256 " + (_sha(art) if art else "?"),
             "G-READ-s COMPLETE: PASS"]
    chk("complete: the printed lines are R11's, in order, and nothing else; the medians and the state are the "
        "construction's", len(out) == len(heads) and all(o.startswith(h) for o, h in zip(out, heads)), out)
    chk("the seat's ruling, §3 R1: the end line whole on the complete run -- its state, then the sha256 of the "
        "artifact's bytes on disk, which ties the artifact to the head's lines",
        art is not None and out[-1:] == [f"G-READ-s COMPLETE: PASS; the artifact's sha256 "
                                         f"{hashlib.sha256(art).hexdigest()}"], out[-1:])
    chk("the seat's ruling, §3 R1: the PROBE line whole -- n's settings, the tool's pins; k's classifier's own, read "
        "from its module: seed 7, 300 iterations, rate 0.1, L2 0.01; the four questions' answers",
        out[6:7] == ["PROBE n's layer_auc: cv_seed 20261116, shuffle_seed 20260905, 10 folds grouped by session, "
                     "the tool's pins; k's classifier: seed 7, 300 iterations, rate 0.1, L2 0.01, read from its "
                     "module (R1); 200 shuffles a layer on A (Q1); a non-finite pair: pair (Q2); an AUC from 2 "
                     "sessions (Q4)"], out[6:7])
    chk("complete: the head's counts -- the list of record's 59 names and the report's, the store's 59 files, A's "
        "1,440 pairs from 160 sessions, R_A's 8,640 in 24 directions, every capture record's row at its sha16, all "
        "775 arrays; the module table's sha256",
        "60 of the 60 names" in out[7] and "STORE 59 files" in out[9] and "51840 records" in out[9]
        and "A: 1440 pairs on disk, 0 non-finite, 1440 kept from 160 sessions; an AUC" in out[10]
        and "R_A: 8640 pairs on disk in 24 directions, 0 non-finite, 8640 kept from 960 sessions; 24 of the 24" in
        out[10] and "20160 capture records' rows" in out[11] and "the 20160 rows the contrasts use finite" in out[11]
        and f"the largest band median {cm!r}" in out[15] and "29 of 31 layers above their null" in out[16]
        and table_sha256() in out[5], out[5:17])
    sent = _sentinels(A, c.fx / "store" / "full")
    hits = (_floats("\n".join(out)) & sent, _floats(art.decode()) & sent if art else {"no artifact"})
    chk("R14: the stand-in's sentinels (margins, log-probabilities, the restricted read's p's, fresh numbers) are in "
        "its records, and none reaches the fits' inputs (the lattice check), stdout or the artifact",
        len(sent) >= 100 and hits == (set(), set()) and fits.bad == [], (len(sent), hits))
    chk("R14: of a record the tool reads its arm, direction, kind, session, read, finite flag, and capture's row and "
        "sha16s, and nothing else (the analyzer's binding check reads arm and kind)",
        log and log <= _ALLOWED_FIELDS and {"capture.row", "capture.sha16", "finite", "read_index"} <= log,
        sorted(log - _ALLOWED_FIELDS))
    chk("R11: no store file's name, no store or report path, no absolute path in what the run printed",
        _clean(out), [o for o in out if not _clean([o])])
    rc2, out2, root2, fits2 = c.go("full")
    art2, _t = _art(root2)
    chk("R9: a second run on the same stand-ins writes the same bytes (the artifact holds no time)",
        rc2 == 0 and art2 == art and fits2.bad == [])


def _part3(chk: _Chk, c: _Ctx) -> None:
    """k's classifier itself through the whole command, at both row counts: r1001's A (2,880 rows) and rand_00 (720),
    two runs, the same bytes; A's shuffles at 2 so their path runs."""
    A = c.A
    arts = []
    for _i in range(2):
        with _patched(A_SHUFFLES=2):
            rc, out, root, _f = c.go("r1001", fits=probe.layer_auc)
        arts.append((rc, _art(root)[0], out))
    doc = json.loads(arts[0][1]) if arts[0][1] else {}
    camp = A.load_campaign(c.fx / "store" / "r1001")
    chk("k's classifier through the command, twice on r1001: exit 0 both, the same bytes (R9), the analyzer's checks "
        "hold",
        arts[0][0] == arts[1][0] == 0 and arts[0][1] is not None and arts[0][1] == arts[1][1]
        and A.gread_form_problems(doc) == [] and A.gread_problems(doc, camp) == [], arts[0][2][-4:])
    pl = doc.get("per_layer", [])
    chk("k's classifier: A's rows separable in the stand-in (AUC 1.0 at every layer, so the band median is one "
        "layer's exact 1.0), rand_00 near chance, rand_01..23 null (one session: R2); A's nulls from 2 shuffles",
        pl and all(x["auc"] == 1.0 and type(x["null_p95"]) is float and type(x["above_null"]) is bool for x in pl)
        and all(x["comparator"][0] is not None and x["comparator"][0] < 0.8 and x["comparator"][1:] == [None] * 23
                for x in pl) and doc["band_median_auc"] == 1.0 and doc["state"] == "PASS", doc.get("state"))
    chk("the seat's ruling, §4 term 3: the two medians and the state recomputed from the artifact's own table by the "
        "self-test's lines alone (no call to the tool's code, n's band_median or gread_state), on k's classifier's "
        "own numbers", bool(pl) and _recount(doc) == (doc["band_median_auc"], doc["comparator_max"], doc["state"]),
        (_recount(doc) if pl else None, doc.get("band_median_auc"), doc.get("comparator_max")))


def _part4(chk: _Chk, c: _Ctx) -> None:
    """The campaign's ends: CAP at each place, PAUSE, a non-finite read under both answers of Q2, NaN and inf rows,
    the ceiling tie, and the other answers of Q1 and Q4."""
    A = c.A
    arts4: list = []

    def ok_run(store, stg="main", *, spec=None, shuffles=None, canned=_canned, nul=_nul, state=None, **kw):
        sp = spec if spec is not None else _spec(store)
        sh = A_SHUFFLES if shuffles is None else shuffles
        fits = _Fits(c.mats, _expect(sp, sh), canned, nul)
        rc, out, root, _f = c.go(store, stg, fits=fits, **kw)
        art, tmp = _art(root)
        if art is not None:
            arts4.append(json.loads(art))
        camp = A.load_campaign(c.fx / "store" / store)
        want = _want_art(A, camp, _caps(c, stg), sp, canned, nul, sh)
        good = (rc == 0 and art == A.json_text(want).encode() and not tmp and fits.bad == []
                and len(fits.calls) == len(_expect(sp, sh)) and _clean(out)
                and [o for o in out if o.startswith("G-READ-s COMPLETE: ")]
                == [f"G-READ-s COMPLETE: {json.loads(art)['state']}; the artifact's sha256 "
                    f"{hashlib.sha256(art).hexdigest()}"])
        if good and state is not None:
            good = json.loads(art)["state"] == state
        return good, out, (fits.bad[:3], out[-3:])
    g, out, d = ok_run("capA2", state="FAIL")
    chk("CAP in A at 2 sessions, R_A not reached: A's AUCs over its 36 pairs; the comparator null; FAIL by vacuity; "
        "the records' block names A's file alone, the captures all 775", g and "PAIRS A: 18 pairs on disk" in out[10]
        and "0 pairs on disk in 0 directions" in out[10], d)
    g_a2, out_a2 = g, out
    g, out, d = ok_run("capA1", state="FAIL")
    chk("CAP in A at 1 session: no AUC (R2), no fit at all; both medians null; FAIL by vacuity",
        g and "no AUC (R2; Q2; Q4)" in out[10] and "none to compute" in out[13] and "none to compute" in out[14], d)
    g_a1, out_a1 = g, out
    none_c = "the repeat check (R9): the comparator's first AUC: none to compute (R2)"
    chk("R9 (the seat's ruling, §4 term 3): where an arm has no AUC its repeat check is not run and its line says so "
        "-- capA2: the comparator's line 'none to compute', A's computed twice at 36 rows, no comparator fit; capA1: "
        "both lines 'none to compute', no fit at all",
        g_a2 and out_a2[13] == none_c and out_a2[14] == "the repeat check (R9) at 36 rows: A's first AUC, without "
        "shuffles, computed twice, equal" and g_a1 and out_a1[13] == none_c
        and out_a1[14] == "the repeat check (R9): A's first AUC, without shuffles: none to compute (R2)",
        (out_a2[13:15], out_a1[13:15]))
    g, out, d = ok_run("capAcut", state="FAIL")
    chk("CAP cutting a session: the cut session's 4 pairs are in A's contrast with the rest (R3)",
        g and "22 pairs on disk, 0 non-finite, 22 kept from 3 sessions" in out[10], d)
    g, out, d = ok_run("noA", state="FAIL")
    chk("CAP before A: no A or R_A file, both arms not reached: no fit; FAIL by vacuity; all 775 arrays still bound",
        g and "PAIRS A: none on disk" in out[10], d)
    g, out, d = ok_run("r1001", state="PASS")
    chk("CAP in R_A: rand_00 whole, rand_01 at one session (left out, R2), the rest not reached: the comparator is "
        "rand_00's alone", g and "1 of the 24 random directions with an AUC" in out[15], d)
    rc, out, root, fits = c.go("capA2", "pause")
    chk("PAUSE: the captures' list names an array the staging folder lacks: REFUSED at it, before any fit, by its "
        "line (R11), nothing written",
        rc == 1 and out[-1].startswith("G-READ-s REFUSED: [the captures' list's line 194]: absent from the "
        "staging folder") and "193 of the 775 arrays checked before it" in out[-1] and fits.calls == []
        and _art(root) == (None, False) and _clean(out), out[-1])
    g, out, d = ok_run("nf")
    chk("Q2 (pair): a non-finite read's pair left out, pair by pair, and counted; the others in the contrasts",
        g and "1440 pairs on disk, 2 non-finite, 1438 kept from 160 sessions; an AUC" in out[10]
        and "369 pairs on disk in 2 directions, 1 non-finite, 368 kept from 41 sessions; 1 of the 24" in out[10], d)
    chk("R4, R5: the ARRAYS line's counts on that store -- every capture record's row held to its sha16 (A's 2,880 "
        "and R_A's 738), and only the rows the contrasts use held finite (A's 1,438 kept pairs and rand_00's 359: "
        "rand_01's one session has no AUC)",
        g and "3618 capture records' rows" in out[11] and "the 3594 rows the contrasts use finite" in out[11],
        out[11])
    with _patched(NONFINITE="arm"):
        g, out, d = ok_run("nf", spec=_spec("nf", "arm"), state="FAIL")
    chk("Q2 (arm, A8's form): A's AUCs null and rand_00 out of the comparator: both medians null, FAIL by vacuity",
        g and "1438 kept from 160 sessions; no AUC (R2; Q2; Q4)" in out[10] and "0 of the 24 directions with an "
        "AUC" in out[10], d)
    g, out, d = ok_run("nfnan", "nfnan", state="FAIL")
    chk("R4: a NaN in a row only a left-out pair holds does not stop the run; the pair is left out and counted",
        g and "18 pairs on disk, 1 non-finite, 17 kept from 2 sessions" in out[10], d)
    rc, out, root, fits = c.go("nfnan", "main")
    chk("R4: a left-out pair's row off its record's sha16: REFUSED (its rows are still held to their records)",
        rc == 1 and "a row is not its record's sha16" in out[-1] and fits.calls == [] and _art(root) == (None, False),
        out[-1])
    rc, out, root, fits = c.go("nan", "nan")
    chk("R4: a NaN in a row the contrast uses: REFUSED before any fit (rule 21), nothing written",
        rc == 1 and "a non-finite value in a row the contrast uses" in out[-1] and fits.calls == []
        and _art(root) == (None, False), out[-1])
    rc, out, root, fits = c.go("inf", "inf")
    chk("R4 (the seat's ruling, §4 term 3): an inf in a row the contrast uses: REFUSED before any fit (rule 21), "
        "nothing written", rc == 1 and "a non-finite value in a row the contrast uses" in out[-1]
        and fits.calls == [] and _art(root) == (None, False), out[-1])

    def flat(a_val, c_val):
        return lambda arm, d, x: a_val if arm == "A" else c_val
    for a_val, c_val, state in ((1.0, 1.0, "AT-CEILING"), (1.0, 0.99, "PASS"), (0.99, 1.0, "FAIL"),
                                (0.95, 0.95, "FAIL")):
        g, out, d = ok_run("r1001", canned=flat(a_val, c_val), nul=lambda x: 0.5, state=state)
        chk(f"the ceiling tie, compared exactly: A {a_val} and the comparator {c_val} give {state} (gread_state)",
            g and f"band median {a_val!r}, comparator max {c_val!r}: {state}" in out[16], d)
    with _patched(A_SHUFFLES=0):
        g, out, d = ok_run("r1001", shuffles=0, state="PASS")
    chk("Q1 (not run): A's fits without shuffles; null_p95 and above_null null in the table", g, d)
    with _patched(MIN_SESSIONS=3):
        g, out, d = ok_run("capA2", spec=_spec("capA2", min_s=3), state="FAIL")
        g2, out2, d2 = ok_run("r1001", spec=_spec("r1001", min_s=3), state="PASS")
    chk("Q4 (three sessions): A at 2 sessions has no AUC; rand_00 at 40 keeps its own", g and g2, (d, d2))
    root = c.root("capA2")
    cb2, kb2 = (root / FX_CREL).read_bytes(), (root / FX_KREL).read_bytes()
    csha, ksha, nl = _sha(cb2), _sha(kb2), cb2.count(b"\n")
    lists = run_lists(["--campaign-list", FX_CREL, csha, "--captures-list", FX_KREL, ksha])
    rc, out, root, fits = c.go("capA2", root=root, lists=lists)
    chk("Q3 (the seat's ruling): the lists by the command's arguments, held to HEAD's bytes, their sha256s and their "
        "names' form; the head prints the four values (capA2's list names the files its store holds)",
        rc == 0 and out[7] == f"LIST {FX_CREL} {csha}: {nl} of the 60 names, HEAD's committed bytes, the command's "
        "argument (R5; Q3)" and out[8] == f"CAPTURES-LIST {FX_KREL} {ksha}: 775 of the 775 arrays, HEAD's committed "
        "bytes, the command's argument (R5; Q3)" and 0 < nl < 60 and fits.bad == [], out[7:9])
    rec = [(_recount(a), (a["band_median_auc"], a["comparator_max"], a["state"])) for a in arts4]
    chk("the seat's ruling, §4 term 3: the two medians and the state recomputed from each artifact's own table by "
        "the self-test's lines alone (no call to the tool's code, n's band_median or gread_state), on all 15 that "
        "part 4's runs write, PASS, FAIL and AT-CEILING among them",
        len(arts4) == 15 and {a["state"] for a in arts4} == {"AT-CEILING", "FAIL", "PASS"}
        and all(x == y for x, y in rec), (len(arts4), [x for x in rec if x[0] != x[1]][:3]))


def _part5(chk: _Chk, c: _Ctx) -> None:
    """Every refusal a tampered input can reach, before any fit and with nothing written; load_campaign's name-
    bearing refusals redacted, each form; the failures after the fits; a real SIGINT before the primary fits and
    during them, and from the write on, where it is ignored until run's last line and the handler that stood before
    is put back (for the seat's term 4); the write once and its cleanup."""
    A = c.A

    def refused(store="capA2", stg="main", phrase="", *, root=None, fits=None, n_calls=0, word="REFUSED", **kw):
        fits = fits or _Fits(c.mats, _expect(_spec(store) if store in ("capA2", "r1001") else _spec("capA2"),
                                             A_SHUFFLES), _canned, _nul)
        rc, out, root, f = c.go(store, stg, fits=fits, root=root, **kw)
        ok = (rc == 1 and out and out[-1].startswith(f"G-READ-s {word}: ") and phrase in out[-1]
              and len(f.calls) == n_calls and _art(root) == (None, False) and _clean(out))
        return ok, out[-1] if out else ""
    for name, kw, phrase in (
            ("a pod", {"pod": lambda: "standin-pod"}, "refused on a pod"),
            ("the stream's known answer", {"known_answer": lambda: ["stand-in failure"]}, "known answer"),
            ("the tool not HEAD's bytes", {"tool": lambda: (c.tb, c.tb + b"#")}, "not HEAD's committed bytes"),
            ("the tool not committed", {"tool": lambda: (c.tb, None)}, "not HEAD's committed bytes"),
            ("no lists given", {"lists": None}, "path or sha256 is not of its form"),
            ("the two lists given in each other's place",
             {"lists": {"campaign": (FX_KREL, "a" * 64), "captures": (FX_CREL, "a" * 64)}}, "not of its form"),
            ("the list of record's path off its form",
             {"lists": {"campaign": ("results/raw/x.sha256", "a" * 64), "captures": (FX_KREL, "a" * 64)}},
             "not of its form"),
            ("a list's sha256 off its form", {"lists": {"campaign": (FX_CREL, "A" * 64),
                                                        "captures": (FX_KREL, "a" * 64)}}, "not of its form"),
            ("the staging variable unset", {"stage": None}, "S3_STAGE is not set"),
            ("the staging folder absent", {"stage": str(c.fx / "no-such-folder")}, "absent, not a folder")):
        ok, last = refused(phrase=phrase, **kw)
        chk(f"REFUSED before any fit, nothing written: {name}", ok, last)
    root = c.root("capA2")
    (root / OUT_REL).parent.mkdir(parents=True)
    (root / OUT_REL).write_text("{}\n")
    rc, out, _r, f = c.go("capA2", root=root)
    chk("REFUSED: the artifact exists (written once, R6); it stays as it was", rc == 1 and "exists" in out[-1]
        and (root / OUT_REL).read_text() == "{}\n" and f.calls == [], out[-1])
    root = c.root("capA2")
    (root / OUT_REL).parent.mkdir(parents=True)
    (root / (OUT_REL + ".tmp")).write_text("x")
    rc, out, _r, f = c.go("capA2", root=root)
    chk("REFUSED: the artifact's temporary file exists (a write cut short, R6)", rc == 1 and "cut short" in out[-1]
        and f.calls == [], out[-1])
    for name, kw, phrase in (("the analyzer off its pin", {"ANALYZER_SHA256": "0" * 64}, "s_analyze.py is absent"),
                             ("LOCK-s.md off its pin", {"LOCK_SHA256": "0" * 64}, "LOCK-s.md is absent"),
                             ("the s package off its pin", {"S_PACKAGE_SHA256": "0" * 64}, "package sha256"),
                             ("a module off the table", {"MODULES": {**MODULES, "valence_core.discrim":
                                                                     ("valence_core/discrim.py", "0" * 64)}},
                              "valence_core.discrim: not"),
                             ("the seeds off n's", {"CV_SEED": 1}, "seeds or folds"),
                             ("a question's answer off its form", {"NONFINITE": "x"}, "four questions"),
                             ("Q4 under two sessions", {"MIN_SESSIONS": 1}, "four questions"),
                             ("Q1 a negative shuffle count", {"A_SHUFFLES": -1}, "four questions")):
        with _patched(**kw):
            ok, last = refused(phrase=phrase)
        chk(f"REFUSED before any fit: {name}", ok, last)
    for name, kw in (("arms", {"GREAD_ARMS": ("A", "R_B")}), ("schema", {"GREAD_SCHEMA": "s-gread-v0"})):
        with _attr(A, **kw):
            ok, last = refused(phrase="the analyzer's G-READ-s arms or schema are not the tool's")
        chk(f"REFUSED before any fit: the analyzer's G-READ-s {name} not the tool's", ok, last)
    root = c.root("capA2")
    os.rename(root / FX_CREL, root / "results" / "raw" / "the-list-itself")
    os.symlink(root / "results" / "raw" / "the-list-itself", root / FX_CREL)
    ok, last = refused(root=root, phrase="is absent, not HEAD's committed bytes, or not at the sha256 the command "
                       "gives")
    chk("REFUSED: the list of record reached through a link, its bytes at the given sha256 and HEAD's", ok, last)
    sys.modules["valence_core.standin"] = types.ModuleType("valence_core.standin")
    sys.modules["valence_core.standin"].__file__ = str(REPO / "valence_core" / "standin.py")
    try:
        ok, last = refused(phrase="valence_core.standin: not in the tool's table")
    finally:
        del sys.modules["valence_core.standin"]
    chk("REFUSED before any fit: a valence_core module imported that is not in the table", ok, last)
    root = c.root("capA2")
    ok, last = refused(root=root, committed=lambda rel: (REPO / LOCK_REL).read_bytes() + b"x" if rel == LOCK_REL
                       else (root / rel).read_bytes())
    chk("REFUSED: LOCK-s.md not HEAD's committed bytes", ok and "LOCK-s.md is absent" in last, last)
    cb = (c.fx / "lists" / "capA2.campaign").read_bytes()
    lines = cb.decode().splitlines(True)
    report_l = next(x for x in lines if x.endswith("campaign.json\n"))
    ident_l = next(x for x in lines if x.endswith("identity.json\n"))
    for name, data, phrase in (("one space", lines[0].replace("  ", " ", 1).encode() + b"".join(
                                    x.encode() for x in lines[1:]), "line 1 is not"),
                               ("a path off the names",
                                cb + ("a" * 64 + "  data/s/ckpt/campaign/zz.jsonl\n").encode(), "off its names"),
                               ("a path twice", cb + lines[0].encode(), "a path twice"),
                               ("no identity line", "".join(x for x in lines if x != ident_l).encode(),
                                "report and the identity"),
                               ("no report line", "".join(x for x in lines if x != report_l).encode(),
                                "report and the identity"),
                               ("unterminated", cb[:-1], "newline")):
        root = c.root("capA2", clist=data)
        ok, last = refused(root=root, phrase=phrase)
        chk(f"REFUSED: the list of record off its form ({name}), held to its sha256 and HEAD's bytes first", ok, last)
    root = c.root("capA2")
    sha = _sha((root / FX_CREL).read_bytes())
    for name, kw, phrase in (
            ("off the sha256 the command gives",
             {"lists": {"campaign": (FX_CREL, "0" * 64), "captures": (FX_KREL, _sha((root / FX_KREL).read_bytes()))}},
             "not at the sha256 the command gives"),
            ("not HEAD's bytes", {"committed": lambda rel: b"other" if rel == FX_CREL else
                                  (REPO / LOCK_REL).read_bytes() if rel == LOCK_REL else (root / rel).read_bytes()},
             "not HEAD's committed bytes"),
            ("absent", {"lists": {"campaign": (FX_CREL.replace(FX_DATE, "2026-01-01"), sha),
                                  "captures": (FX_KREL, _sha((root / FX_KREL).read_bytes()))}}, "is absent")):
        ok, last = refused(root=root, phrase=phrase, **kw)
        chk(f"REFUSED: the list of record {name}", ok, last)
    kb = (c.fx / "lists" / "main.captures").read_bytes()
    klines = kb.decode().splitlines(True)
    for name, data, phrase in (("774 names", "".join(klines[:-1]).encode(), "names 774 of the 775"),
                               ("a name twice", kb + klines[0].encode(), "a path twice"),
                               ("a path off the names", kb + ("a" * 64 + "  data/s/ckpt/campaign/x.npy\n").encode(),
                                "off its names")):
        root = c.root("capA2")
        (root / FX_KREL).write_bytes(data)
        ok, last = refused(root=root, phrase=phrase)
        chk(f"REFUSED: the captures' list off its form ({name})", ok, last)
    for name, kw, phrase in (("a file off the list", {"extra": {"stray.txt": b"x"}}, "1 file(s) off the list"),
                             ("a listed file absent", {"skip": ("units.jsonl",)}, "lacks 1 that it names")):
        root = c.root("capA2", **kw)
        ok, last = refused(root=root, phrase=phrase)
        chk(f"REFUSED: the store with {name}", ok, last)
    root = c.root("capA2", skip=("A__valence.jsonl",))
    (root / STORE_REL / "A__valence.jsonl").write_bytes((c.fx / "store" / "capA2" / "A__valence.jsonl").read_bytes()
                                                        + b"\n")
    ok, last = refused(root=root, phrase="[the list of record's line 1]: not at the list of record's sha256")
    chk("REFUSED: a store file off the list of record's sha256, named by its line (R11)", ok, last)
    root = c.root("capA2")
    os.rename(root / STORE_REL, root / "data" / "s" / "ckpt" / "moved")
    os.symlink(root / "data" / "s" / "ckpt" / "moved", root / STORE_REL)
    ok, last = refused(root=root, phrase="reached through a link")
    chk("REFUSED: the store reached through a link", ok, last)
    for store, phrase in (("t_schema", "load_campaign: [the list of record's line 1]: SchemaError at record "
                                       "A|valence|0|1|shadow"),
                          ("t_other", "load_campaign: [the list of record's line 2] holds another file's read"),
                          ("t_twice", "load_campaign: [the list of record's line 1]: a read appears twice"),
                          ("t_cut", "load_campaign: [the list of record's line 1]: its last line is cut"),
                          ("t_unparsable", "load_campaign: [the list of record's line 1]: an unparsable line"),
                          ("t_identity", "load_campaign: the campaign's [the list of record's line "),
                          ("t_units", "load_campaign: [the list of record's line "),
                          ("t_invocations", "load_campaign: [the list of record's line "),
                          ("t_lock", "another lock than LOCK-s v1.1"),
                          ("t_pkg", "another s package")):
        ok, last = refused(store, phrase=phrase)
        chk(f"REFUSED: {store[2:]}, load_campaign's or the identity's, with no store file's name (R11)", ok, last)
    root = c.root("capA2", skip=("units.jsonl",))
    os.link(c.fx / "store" / "capA2" / "units.jsonl", root / "the-units-itself")
    os.symlink(root / "the-units-itself", root / STORE_REL / "units.jsonl")
    ok, last = refused(root=root, phrase="[the list of record's line ")
    chk("REFUSED: a store file reached through a link, its bytes the list's, named by its line", ok
        and last.endswith(": not a regular file in the store (R5)"), last)

    def one_a(k, kind=None) -> int:
        return next(j for j, r in enumerate(k.records) if r["arm"] == "A" and kind in (None, r["kind"]))

    def recs(k, rs):
        return dataclasses.replace(k, records=rs)

    def a_kind(k):
        rs, i = list(k.records), one_a(k)
        rs[i] = {**rs[i], "kind": "sham"}
        return recs(k, rs)

    def a_row(k):
        rs = list(k.records)
        a = [j for j, r in enumerate(rs) if r["arm"] == "A"]
        i = a[0]
        j = next(x for x in a if rs[x]["kind"] != rs[i]["kind"] and rs[x]["session"] != rs[i]["session"])
        rs[j] = {**rs[j], "capture": {**rs[j]["capture"], "row": rs[i]["capture"]["row"]}}
        return recs(k, rs)

    def a_half(k):
        rs, i = list(k.records), one_a(k, "shadow")
        return recs(k, rs[:i] + rs[i + 1:])
    for name, edit, phrase in (
            ("the identity's sha256 not the list's", lambda k: dataclasses.replace(k, identity_sha256="0" * 64),
             "the campaign load_campaign read is not the list of record's bytes"),
            ("a records file's sha256 not the list's",
             lambda k: dataclasses.replace(k, files={n: "0" * 64 if i == 0 else h
                                                     for i, (n, h) in enumerate(k.files.items())}),
             "the campaign load_campaign read is not the list of record's bytes"),
            ("a records file the list names not read", lambda k: dataclasses.replace(k, files=dict(
                list(k.files.items())[1:])), "the campaign load_campaign read is not the list of record's bytes"),
            ("the identity's band not 33..63",
             lambda k: dataclasses.replace(k, identity={**k.identity, "band": list(range(32, 63))}),
             "the campaign's identity's band is not 33..63"),
            ("a record of A's of another kind", a_kind, "A's and R_A's reads are pairs"),
            ("two of A's records of two reads naming one row", a_row, "name one read's member or one row"),
            ("a read of A's with one member", a_half, "a read of A's with one member on disk")):
        real = A.load_campaign
        with _attr(A, load_campaign=lambda cdir, real=real, edit=edit: edit(real(cdir))):
            ok, last = refused(phrase=phrase)
        chk(f"REFUSED: {name}, on load_campaign's result edited (the tool's own check behind the analyzer's)", ok,
            last)
    base = c.fx / "store" / "capA2"
    msgs = {}

    def lc(cdir):
        try:
            A.load_campaign(cdir)
            return "no refusal"
        except SystemExit as e:
            return str(e.code)
    msgs["no folder"] = lc(c.fresh("absent") / "campaign")
    for name, files in (("torn", {"A__valence.L33.npy.creating": b""}), ("odd", {})):
        dd = c.fresh(name)
        dd.mkdir(parents=True)
        shutil.copyfile(base / "identity.json", dd / "identity.json")
        for n, b in files.items():
            (dd / n).write_bytes(b)
        if name == "odd":
            (dd / "A__valence.jsonl").mkdir()
        msgs[name] = lc(dd)
    for name in ("t_schema", "t_other", "t_twice", "t_cut", "t_unparsable", "t_identity", "t_units",
                 "t_invocations"):
        msgs[name] = lc(c.fx / "store" / name)
    st = State()
    st.names = {p.rsplit("/", 1)[1]: f"[the list of record's line {i}]" for i, (_h, p) in
                enumerate(parse_list((c.fx / "lists" / "capA2.campaign").read_bytes(), "l", list_names()), 1)}
    red = {k: st.redact(v) for k, v in msgs.items()}
    chk("load_campaign's name-bearing refusals, each form made on a folder of its own (no folder, torn, odd, a "
        "record's schema, another file's read, a read twice, a cut line, an unparsable line, identity.json, "
        "units.jsonl, invocations.jsonl): each names a store file, and none does once redacted",
        all(_STORE_NAME_RE.search(v) for v in msgs.values())
        and not any(_STORE_NAME_RE.search(v) for v in red.values())
        and all(v.startswith("REFUSED: ") for v in red.values()), red)

    def with_units(src: Path, name: str, edit) -> Path:
        """A store of its own: src's files by hard link but units.jsonl, written anew as ``edit`` gives its lines."""
        dd = c.fresh(name)
        dd.mkdir(parents=True)
        for p in sorted(src.iterdir()):
            if p.name != "units.jsonl":
                os.link(p, dd / p.name)
        lines = [json.loads(x) for x in (src / "units.jsonl").read_bytes().splitlines()]
        (dd / "units.jsonl").write_bytes(b"".join(A._bt_line(u) for u in edit(lines)))
        return dd

    def no_rr(line: dict) -> dict:
        keep = [i for i, x in enumerate(line["records"]) if x.split("|")[4] not in S.RERUN_KINDS]
        return {**line, "records": [line["records"][i] for i in keep],
                "record_sha256": [line["record_sha256"][i] for i in keep]}
    ident = json.loads((base / "identity.json").read_bytes())
    u640 = S.run_order()[640]["unit_id"]
    rr = c.fresh("u-rerun")
    with _attr(A, _BT_CTX={"lock": b"", "ident": ident, "cap": lambda: {str(x): "0" * 16 for x in BAND}}):
        A._bt_write(rr, ident, A._bt_campaign(ident, units=641, reruns={u640: 0.0}))
    rr_as_built = lc(rr)
    m3 = {"not the run order's prefix": lc(with_units(base, "u-prefix", lambda ls: ls[1:])),
          "not on disk as written": lc(with_units(base, "u-hash", lambda ls: [
              {**ls[0], "record_sha256": ["0" * 64] + ls[0]["record_sha256"][1:]}] + ls[1:])),
          "does not list the unit's records": lc(with_units(rr, "u-records",
                                                            lambda ls: ls[:640] + [no_rr(ls[640])]))}
    red3 = {k: st.redact(v) for k, v in m3.items()}
    chk("load_campaign's other three name-bearing refusals, units.jsonl's, each on a store of its own: close lines "
        "not the run order's prefix; a close line naming a line not on disk as written; a close line without its "
        "unit's re-run pair on disk (unit 640's, on a store the analyzer's battery writes, which loads as built): "
        "each names units.jsonl, and none does once redacted; with the eleven above, all fourteen",
        rr_as_built == "no refusal" and len(msgs) + len(m3) == 14 and all(k in v for k, v in m3.items())
        and all("units.jsonl" in v for v in m3.values())
        and not any(_STORE_NAME_RE.search(v) for v in red3.values())
        and all(v.startswith("REFUSED: ") for v in red3.values()), (rr_as_built, red3))
    for name, stg, phrase in (("an array reached by a link", "link", "absent from the staging folder"),
                              ("an array off its sha256", "badsha", "not at the captures' list's sha256"),
                              ("an array of another shape", "wide", "not float32 (720, 8)"),
                              ("an array of another dtype", "f64", "not float32 (720, 8)"),
                              ("a row off its record's sha16", "badrow", "a row is not its record's sha16")):
        ok, last = refused(stg=stg, phrase=phrase)
        chk(f"REFUSED before any fit: {name}, by its line on the captures' list (R11)", ok
            and "[the captures' list's line " in last, last)
    root = c.root("capA2")
    (root / "inside" / STORE_REL).mkdir(parents=True)
    ok, last = refused(root=root, phrase="inside the repository", stage=str(root / "inside"))
    chk("REFUSED: the staging folder inside the data root", ok, last)
    ok, last = refused(phrase="inside the repository", stage=str(REPO / "valence_core"))
    chk("REFUSED: the staging folder inside the checkout and outside the data root (a folder that exists; nothing "
        "written there)", ok, last)
    main = c.fx / "stage" / "main"
    link = c.fresh("stagelink")
    os.symlink(main, link)
    hop = c.fresh("stagehop")
    os.symlink(c.fx / "stage", hop)
    below = c.fresh("stagebelow")
    (below / "data" / "s").mkdir(parents=True)
    os.symlink(main / "data" / "s" / "ckpt", below / "data" / "s" / "ckpt")
    root = c.root("capA2")
    for name, where, phrase in (
            ("empty", "", "S3_STAGE is not set, or empty"),
            ("relative, inside the data root", "inside", "not an absolute path"),
            ("relative, climbing out of the data root to a whole staging folder", os.path.relpath(main, root),
             "not an absolute path"),
            ("with a trailing slash", f"{main}/", "not its own physical path"),
            ("with a . in it", f"{c.fx / 'stage'}/./main", "not its own physical path"),
            ("with a .. in it", f"{main}/../main", "not its own physical path"),
            ("a link to a whole staging folder", str(link), "not its own physical path"),
            ("under a link (a folder above it a link)", str(hop / "main"), "not its own physical path"),
            ("whole, its arrays' folder reached through a link", str(below), "reached through a link")):
        ok, last = refused(root=root, phrase=phrase, stage=where)
        chk(f"REFUSED before any fit, nothing written: S3_STAGE {name} (R5, as set v3's placement takes it)",
            ok, last)
    for name, n_bad in (("the comparator's first AUC at 720 rows", 1), ("A's first AUC at 2880 rows", 3)):
        def hook(i, X, n_bad=n_bad):
            return {"auc": 0.123} if i == n_bad else None
        sp = _spec("r1001")
        fits = _Fits(c.mats, _expect(sp, A_SHUFFLES), _canned, _nul, hook=hook)
        rc, out, root, f = c.go("r1001", fits=fits)
        chk(f"REFUSED: the repeat check (R9): {name} unequal on its second computation; nothing written",
            rc == 1 and out[-1].startswith("G-READ-s REFUSED: the repeat check") and len(f.calls) == n_bad + 1
            and _art(root) == (None, False), out[-1])

    def raise_at(k, exc):
        def hook(i, X):
            if i == k:
                raise exc
            return None
        return hook
    for name, hook, phrase in (("an OSError in a fit", raise_at(6, FileNotFoundError(2, "No such file or directory",
                                                                                       "/private/standin/x")),
                                "FileNotFoundError: No such file or directory"),
                               ("a NaN AUC", lambda i, X: {"auc": float("nan"), "null_p95": 0.5, "above_null": False}
                                if i >= 40 else None, "")):
        fits = _Fits(c.mats, _expect(_spec("r1001"), A_SHUFFLES), _canned, _nul, hook=hook)
        rc, out, root, f = c.go("r1001", fits=fits)
        chk(f"FAILED after the fits began, nothing written: {name}",
            rc == 1 and out[-1].startswith("G-READ-s FAILED: ") and phrase in out[-1] and _art(root) == (None, False)
            and _clean(out), out[-1])
    with _attr(A, gread_problems=lambda art, camp: ["stand-in problem"]):
        rc, out, root, f = c.go("capA2")
    chk("FAILED: the analyzer's binding check finds a problem; nothing written", rc == 1 and "stand-in problem" in
        out[-1] and out[-1].startswith("G-READ-s FAILED: ") and _art(root) == (None, False), out[-1])

    last_call = len(_expect(_spec("capA2"), A_SHUFFLES)) - 1
    gate = "data/s/gates/G-READ-s.json"           # R21's lines in the self-test's own words, not from OUT_REL
    kept = " is still there: its removal failed (PermissionError: Permission denied)"

    def appear_in(root):
        def appear(i, X):
            if i == last_call:
                p = root / OUT_REL
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text("{}\n")
            return None
        return _Fits(c.mats, _expect(_spec("capA2"), A_SHUFFLES), _canned, _nul, hook=appear)

    def no_unlink(p):
        raise PermissionError(13, "Permission denied")
    root = c.root("capA2")
    c.removed.clear()
    rc, out, _r, f = c.go("capA2", root=root, fits=appear_in(root))
    chk("FAILED: the artifact appears during the run: the temporary file removed (recorded under the hold) and named "
        "after the cause by its path from the repository's root, the whole line (R21); the file that appeared "
        "untouched", rc == 1 and out[-1] == f"G-READ-s FAILED: {gate} appeared during the run: the artifact is "
        f"written once (R6); removed {gate}.tmp" and c.removed == [root / (OUT_REL + ".tmp")]
        and (root / OUT_REL).read_text() == "{}\n", (out[-1], _rels(c.removed, root)))
    root = c.root("capA2")
    c.removed.clear()
    with _attr(FS, unlink=no_unlink):
        rc, out, _r, f = c.go("capA2", root=root, fits=appear_in(root))
    chk("FAILED: the artifact appears during the run and the temporary file's removal fails: the line says the file "
        "is still there, by its path, with the error's type and strerror, never as removed (R21); the file is there",
        rc == 1 and out[-1] == f"G-READ-s FAILED: {gate} appeared during the run: the artifact is written once "
        f"(R6); {gate}.tmp{kept}" and c.removed == [] and (root / (OUT_REL + ".tmp")).is_file()
        and (root / OUT_REL).read_text() == "{}\n", (out[-1], _rels(c.removed, root)))
    c.removed.clear()

    def bad_fsync(p):
        raise OSError(5, "Input/output error")
    with _attr(FS, fsync_dir=bad_fsync):
        rc, out, root, f = c.go("capA2")
    chk("FAILED: the folder's fsync after the rename fails: the artifact this run renamed removed (recorded) and "
        "named after the cause, the whole line (R21)", rc == 1 and out[-1] == "G-READ-s FAILED: OSError: "
        f"Input/output error; removed {gate}" and c.removed == [root / OUT_REL], (out[-1], _rels(c.removed, root)))
    c.removed.clear()
    with _attr(FS, fsync_dir=bad_fsync, unlink=no_unlink):
        rc, out, root, f = c.go("capA2")
    chk("FAILED: the folder's fsync fails and the artifact's removal fails: the line says it is still there, by its "
        "path, with the error's type and strerror, never as removed (R21); the file is there", rc == 1 and out[-1]
        == f"G-READ-s FAILED: OSError: Input/output error; {gate}{kept}" and c.removed == []
        and (root / OUT_REL).is_file(), (out[-1], _rels(c.removed, root)))
    c.removed.clear()
    real_load = A._load_json

    def other(p, what):
        return {"other": 1}, real_load(p, what)[1]
    with _attr(A, _load_json=other):
        rc, out, root, f = c.go("capA2")
    chk("FAILED: the artifact read back is not the one computed: removed (recorded) and named after the cause, the "
        "whole line (R21)", rc == 1 and out[-1] == "G-READ-s FAILED: the artifact read back is not the one computed "
        f"(R6); removed {gate}" and c.removed == [root / OUT_REL], (out[-1], _rels(c.removed, root)))
    c.removed.clear()
    with _attr(A, _load_json=other), _attr(FS, unlink=no_unlink):
        rc, out, root, f = c.go("capA2")
    chk("FAILED: the read-back differs and the artifact's removal fails: the line says it is still there, by its "
        "path, with the error's type and strerror, never as removed (R21); the file is there", rc == 1 and out[-1]
        == f"G-READ-s FAILED: the artifact read back is not the one computed (R6); {gate}{kept}"
        and c.removed == [] and (root / OUT_REL).is_file(), (out[-1], _rels(c.removed, root)))
    c.removed.clear()

    def sigint():
        """A real SIGINT, sent to this process (for the seat's term 4)."""
        os.kill(os.getpid(), signal.SIGINT)

    def sig_run(store, root, *, fits=None, rename=False, unlink=False):
        """One run with Python's own SIGINT handler put in place for it, since a background start inherits SIGINT
        ignored, and the handler that stood before put back after: a real SIGINT as the rename returns (rename) or
        as a removal's unlink returns (unlink; the removal recorded, the PI's hold), and after either one as each
        line is printed; any other in the fits' hook. An interruption that run lets through is caught here, so that
        the check fails, not the part. Returns the exit, the printed lines, and the handler that stands after run."""
        sent: list = []
        lines: list = []

        def printer(line):
            lines.append(line)
            if sent:
                sigint()
        real_rename = FS.rename

        def rename_sig(a, b):
            real_rename(a, b)
            sent.append("rename")
            sigint()

        def unlink_sig(p):
            c.removed.append(Path(p))
            sent.append("unlink")
            sigint()
        seams = {k: f for k, f, on in (("rename", rename_sig, rename), ("unlink", unlink_sig, unlink)) if on}
        before = signal.signal(signal.SIGINT, signal.default_int_handler)
        try:
            with _attr(FS, **seams):
                try:
                    rc, _o, _r, _f = c.go(store, root=root, fits=fits, printer=printer)
                except KeyboardInterrupt:
                    return None, lines + ["(the interruption reached the self-test: run let it through)"], None
            return rc, lines, signal.getsignal(signal.SIGINT)
        finally:
            signal.signal(signal.SIGINT, before)

    def interrupt_at(k):
        def hook(i, X):
            if i == k:
                sigint()
            return None
        return hook
    n_rep = 4                         # the complete stand-in's repeat check: its 4 fits come before the primary fits
    for k, where in ((n_rep - 1, "before the primary fits (the repeat check's last fit)"),
                     (n_rep, "during them (the comparator's first fit)")):
        root = c.root("full")
        fits = _Fits(c.mats, _expect(_spec("full"), A_SHUFFLES), _canned, _nul, hook=interrupt_at(k))
        rc, out, _h = sig_run("full", root, fits=fits)
        chk(f"for the seat's §4 term 4: a real SIGINT {where}, Python's own handler in place: FAILED, never "
            "REFUSED, the cause KeyboardInterrupt, the whole line, exit 1; nothing made, nothing removed",
            rc == 1 and out[-1] == "G-READ-s FAILED: KeyboardInterrupt" and len(fits.calls) == k + 1
            and sum(o.startswith("G-READ-s ") for o in out) == 1 and c.removed == [] and _art(root) == (None, False),
            (rc, out[-1:], len(fits.calls), _rels(c.removed, root)))
        c.removed.clear()

    def warned(i, X):
        if i == 0:
            warnings.warn("stand-in warning", RuntimeWarning)
        return None

    def ms_aside(lines):
        return [re.sub(r"[0-9]+ ms\b", "# ms", o) for o in lines]
    rc0, out0, root0, _f = c.go("capA2", fits=_Fits(c.mats, _expect(_spec("capA2"), A_SHUFFLES), _canned, _nul,
                                                   hook=warned))
    art0 = _art(root0)[0]
    root = c.root("capA2")
    rc, out, h_done = sig_run("capA2", root, rename=True,
                              fits=_Fits(c.mats, _expect(_spec("capA2"), A_SHUFFLES), _canned, _nul, hook=warned))
    art, tmp = _art(root)
    chk("for the seat's §4 term 4: a real SIGINT as the rename returns, and one as each line after it is "
        "printed, the last (the warnings line) among them, Python's own handler in place: each ignored, and the run "
        "ends as it would have -- exit 0, the lines of the same run uninterrupted (their ms aside) and its "
        "artifact's bytes, the end line with the artifact's sha256, no temporary file, nothing removed",
        rc == 0 and rc0 == 0 and art is not None and art == art0 and not tmp and c.removed == []
        and ms_aside(out) == ms_aside(out0) and len(out) > 2 and out[-1].startswith("warnings (R11")
        and out[-2] == f"G-READ-s COMPLETE: {json.loads(art)['state']}; the artifact's sha256 "
                       f"{hashlib.sha256(art).hexdigest()}", (rc, out[-2:], _rels(c.removed, root)))
    c.removed.clear()
    with _attr(FS, fsync_dir=bad_fsync):
        root1 = c.root("capA2")
        r1 = sig_run("capA2", root1, unlink=True)
        rem1 = list(c.removed)
    c.removed.clear()
    with _attr(A, _load_json=other):
        root2 = c.root("capA2")
        r2 = sig_run("capA2", root2, unlink=True)
        rem2 = list(c.removed)
    c.removed.clear()
    chk("for the seat's §3 R21 and §4 term 4: a real SIGINT as a removal's unlink returns, and one as each line "
        "after it is printed, Python's own handler in place, after a failure in the write (the folder's fsync) and "
        "after one in the read-back: each ignored; the FAILED line that failure's cause, then the artifact's removal "
        "(recorded) named by its path from the repository's root, the whole line, exit 1",
        r1[0] == 1 and r1[1][-1:] == [f"G-READ-s FAILED: OSError: Input/output error; removed {gate}"]
        and rem1 == [root1 / OUT_REL] and r2[0] == 1
        and r2[1][-1:] == [f"G-READ-s FAILED: the artifact read back is not the one computed (R6); removed {gate}"]
        and rem2 == [root2 / OUT_REL], (r1[0], r1[1][-1:], _rels(rem1, root1), r2[0], r2[1][-1:], _rels(rem2, root2)))
    before = signal.signal(signal.SIGINT, signal.SIG_IGN)
    try:
        rc3, _o3, _r3, _f3 = c.go("capA2")
        h_ign = signal.getsignal(signal.SIGINT)
    finally:
        signal.signal(signal.SIGINT, before)
    chk("for the seat's §4 term 4: after run, the SIGINT handler that stood before it is put back -- Python's "
        "own after the complete run and after both failures in the write above, SIG_IGN after a complete run begun "
        "with SIGINT ignored (the window's launch)",
        h_done is signal.default_int_handler and r1[2] is signal.default_int_handler
        and r2[2] is signal.default_int_handler and rc3 == 0 and h_ign == signal.SIG_IGN,
        (h_done, r1[2], r2[2], rc3, h_ign))

    def warn(i, X):
        warnings.warn("stand-in warning", RuntimeWarning)
        return None
    fits = _Fits(c.mats, _expect(_spec("capA2"), A_SHUFFLES), _canned, _nul, hook=warn)
    rc, out, root, f = c.go("capA2", fits=fits)
    n = len(_expect(_spec("capA2"), A_SHUFFLES))
    chk("R11: warnings counted, not shown, and printed after the end line by category and message",
        rc == 0 and out[-2].startswith("G-READ-s COMPLETE") and out[-1] == f"warnings (R11; each by its category and "
        f"message, never its file): {n}; RuntimeWarning: stand-in warning (x{n})", out[-2:])

    def warn2(i, X):
        if i == 0:
            warnings.warn("stand-in warning on A__valence.jsonl at /private/standin/x", RuntimeWarning)
        return None
    fits = _Fits(c.mats, _expect(_spec("capA2"), A_SHUFFLES), _canned, _nul, hook=warn2)
    rc, out, root, f = c.go("capA2", fits=fits)
    chk("R11: the warnings line redacted -- a store file's name by its line, an absolute path taken out",
        rc == 0 and out[-1] == "warnings (R11; each by its category and message, never its file): 1; RuntimeWarning: "
        "stand-in warning on [the list of record's line 1] at [a path] (x1)" and _clean(out), out[-1])
    fits = _Fits(c.mats, _expect(_spec("r1001"), A_SHUFFLES), _canned, _nul,
                 hook=raise_at(6, S.SchemaError("A__valence.jsonl: stand-in")))
    rc, out, root, f = c.go("r1001", fits=fits)
    chk("FAILED: a schema error naming a store file, printed by the file's line (R11)",
        rc == 1 and out[-1] == "G-READ-s FAILED: SchemaError at [the list of record's line 1]" and _clean(out)
        and _art(root) == (None, False), out[-1])
    for name, at, word, n_calls in (("after the repeat check, before the primary fits", 0, "REFUSED", 4),
                                    ("during the primary fits, before the write", None, "FAILED", None)):
        k = at if at is not None else len(_expect(_spec("r1001"), A_SHUFFLES)) - 1

        def plant(i, X, k=k):
            if i == k:
                m = types.ModuleType("valence_core.standin")
                m.__file__ = str(REPO / "valence_core" / "standin.py")
                sys.modules["valence_core.standin"] = m
            return None
        fits = _Fits(c.mats, _expect(_spec("r1001"), A_SHUFFLES), _canned, _nul, hook=plant)
        try:
            rc, out, root, f = c.go("r1001", fits=fits)
        finally:
            sys.modules.pop("valence_core.standin", None)
        chk(f"{word}: a valence_core module off the table imported {name} (R12's re-check); nothing written",
            rc == 1 and out[-1].startswith(f"G-READ-s {word}: a valence_core module is off the tool's table")
            and (n_calls is None or len(f.calls) == n_calls) and _art(root) == (None, False), out[-1])
    synced = []
    real_fsync = os.fsync

    def rec_fsync(fd):
        synced.append("file" if stat.S_ISREG(os.fstat(fd).st_mode) else "folder")
        return real_fsync(fd)
    with _attr(os, fsync=rec_fsync):
        rc, out, root, f = c.go("capA2")
    chk("R6: the temporary file fsynced before the rename and the folder after it, once each", rc == 0
        and synced == ["file", "folder"], synced)
    root = c.root("capA2")

    def tmp_appears(i, X):
        if i == last_call:
            p = root / (OUT_REL + ".tmp")
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("x")
        return None
    c.removed.clear()
    fits = _Fits(c.mats, _expect(_spec("capA2"), A_SHUFFLES), _canned, _nul, hook=tmp_appears)
    rc, out, _r, f = c.go("capA2", root=root, fits=fits)
    chk("FAILED: a temporary file appears beside the artifact's path during the run: no artifact, the file that "
        "appeared untouched, nothing removed, and the line the cause alone, the whole line (R21: the run made none)",
        rc == 1 and out[-1] == "G-READ-s FAILED: G-READ-s.json.tmp exists beside the artifact's path (R6)"
        and c.removed == [] and (root / (OUT_REL + ".tmp")).read_text() == "x" and not (root / OUT_REL).exists(),
        (out[-1], _rels(c.removed, root)))

    def stage_copy(what, skip=()):
        """A staging folder of this process's own: the fixtures' main arrays by hard link, ``skip`` left out."""
        sd = c.fresh(f"stage-{what}")
        ad = sd / STORE_REL
        ad.mkdir(parents=True)
        main_ad = c.fx / "stage" / "main" / STORE_REL
        for rel in capture_names():
            nm = rel.rsplit("/", 1)[1]
            if nm not in skip:
                os.link(main_ad / nm, ad / nm)
        return sd, ad, main_ad
    nm = "A__valence.L33.npy"
    sd, ad, main_ad = stage_copy("fortran", skip=(nm,))
    np.save(ad / nm, np.asfortranarray(np.load(main_ad / nm)))
    caps = {**_caps(c), nm: _file_sha256(ad / nm)}
    root = c.root("capA2")
    (root / FX_KREL).write_bytes("".join(f"{caps[p.rsplit('/', 1)[1]]}  {p}\n" for p in capture_names()).encode())
    ok, last = refused(root=root, phrase="[the captures' list's line 1]: not float32", stage=str(sd))
    chk("REFUSED before any fit: an array in Fortran order at its list's sha256, by its line (R5)", ok
        and last.endswith("in C order (R5)"), last)
    nm = "A__valence.L40.npy"
    for how, phrase in (("link", "absent from the staging folder at the second read"),
                        ("row", "a row is not its record's sha16 at the second read")):
        sd, ad, main_ad = stage_copy(f"second-{how}")

        def swap(i, X, how=how, ad=ad):
            if i == 4:
                os.rename(ad / nm, ad / (nm + ".aside"))
                if how == "link":
                    os.symlink(ad / (nm + ".aside"), ad / nm)
                else:
                    a = np.array(np.load(ad / (nm + ".aside")))
                    np.save(ad / nm, a + np.float32(1 / 16))
            return None
        fits = _Fits(c.mats, _expect(_spec("capA2"), A_SHUFFLES), _canned, _nul, hook=swap)
        rc, out, root, f = c.go("capA2", fits=fits, stage=str(sd))
        chk(f"FAILED: an array changed after its check ({how}), refused at its second read by its line; nothing "
            f"written", rc == 1 and out[-1].startswith("G-READ-s FAILED: [the captures' list's line ")
            and phrase in out[-1] and _art(root) == (None, False) and _clean(out), out[-1])
    nm = "R_A__rand_05.L40.npy"
    sd, ad, main_ad = stage_copy("first-link", skip=(nm,))
    os.link(main_ad / nm, sd / "the-array-itself")
    os.symlink(sd / "the-array-itself", ad / nm)
    k = 1 + [p.rsplit("/", 1)[1] for p in capture_names()].index(nm)
    ok, last = refused(phrase="or not a regular file", stage=str(sd))
    msg1 = f"[the captures' list's line {k}]: absent from the staging folder, or not a regular file"
    chk("REFUSED before any fit: an array at its list's bytes reached through a link (R_A's, layer 40), at the "
        "first pass and by its line, not left to a later read (R5; §4)", ok and msg1 in last, last)
    import pickle  # noqa: PLC0415 -- the self-test's alone
    nm = "A__valence.L33.npy"
    sd, ad, main_ad = stage_copy("pickled", skip=(nm,))
    (ad / nm).write_bytes(pickle.dumps(np.array(np.load(main_ad / nm)), protocol=4))
    caps = {**_caps(c), nm: _file_sha256(ad / nm)}
    root = c.root("capA2")
    (root / FX_KREL).write_bytes("".join(f"{caps[p.rsplit('/', 1)[1]]}  {p}\n" for p in capture_names()).encode())
    ok, last = refused(root=root, phrase="[the captures' list's line 1]: not a readable array (ValueError)",
                       stage=str(sd))
    chk("REFUSED before any fit: an array's bytes a pickle of the right float32 array, at its list's sha256, by its "
        "line: the map never unpickles (R5)", ok, last)


def selftest(argv: list) -> int:
    """G-READ-s's self-test (GR13's form): model-free, on stand-ins it makes outside the repository; a guard in the
    process refuses the checkout's data/s/, the blind folder beside the repository and S3_STAGE's folder, and the
    analyzer's G-FID-s report reader is trapped. --part N runs one part (1-5); --fixtures DIR builds the stand-ins
    there once and reuses them after; nothing it makes is ever removed (the PI's hold)."""
    parts, fx = [1, 2, 3, 4, 5], None
    i = 0
    while i < len(argv):
        if argv[i] == "--part" and i + 1 < len(argv):
            parts = [int(argv[i + 1])]
            i += 2
        elif argv[i] == "--fixtures" and i + 1 < len(argv):
            fx = Path(argv[i + 1]).resolve()
            i += 2
        else:
            print("usage: s_gread.py selftest [--part N] [--fixtures DIR]")
            return 1
    _guard([REPO / "data" / "s", REPO.parent / _BLIND, os.environ.get(STAGE_ENV)])
    ab = (REPO / ANALYZER_REL).read_bytes()
    if _sha(ab) != ANALYZER_SHA256:
        print("SELFTEST s_gread: the analyzer is not at its pin")
        return 1
    A = analyzer(ab)

    def trap(*a, **k):
        raise AssertionError("the self-test reached the analyzer's G-FID-s report reader")
    A.gfid_report_rule = trap
    A.imports_problems = trap
    unlink_of_record = FS.unlink                     # the tool's own binding (R21), before the hold's recorder
    FS.unlink = lambda p: ctx.removed.append(Path(p))
    t0 = time.perf_counter()
    if fx is None:
        fx = Path(tempfile.mkdtemp(prefix="s-gread-fx-")).resolve()   # physical, as a staging folder must be (R5)
    marker = fx / "FIXTURE.json"
    ident = None
    if marker.is_file():
        if json.loads(marker.read_text()) != {"version": FX_VERSION, "width": FX_WIDTH}:
            print("SELFTEST s_gread: the fixtures are another version's")
            return 1
    elif fx.exists() and any(fx.iterdir()):
        print("SELFTEST s_gread: the fixtures' folder is neither empty nor built")
        return 1
    mats = _fx_mats()
    probe_ident = None
    if not marker.is_file():
        probe_ident = _fx_ident(A)
        A._BT_CTX.update(lock=b"", ident=probe_ident, cap=lambda: {str(x): "0" * 16 for x in BAND})
        _fx_build(A, fx, probe_ident, mats)
    ident = probe_ident
    ctx = _Ctx(A, fx, ident, mats, unlink_of_record)
    print(f"SELFTEST s_gread: fixtures ready in {round(time.perf_counter() - t0, 1)} s (width {FX_WIDTH})",
          flush=True)
    chk = _Chk()
    for p in parts:
        t1 = time.perf_counter()
        {1: _part1, 2: _part2, 3: _part3, 4: _part4, 5: _part5}[p](chk, ctx)
        print(f"SELFTEST s_gread: part {p} in {round(time.perf_counter() - t1, 1)} s", flush=True)
    print(f"SELFTEST s_gread: {chk.n - chk.bad} of {chk.n} checks passed; parts {parts}; "
          f"{'PASS' if chk.bad == 0 else 'FAIL'}")
    return 0 if chk.bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
