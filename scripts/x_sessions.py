#!/usr/bin/env python3
"""PROPOSAL-x v0.2 -- the x driver (v0.2 §3).

Commands:
  --selftest   the package's self-test (``valence_core.x.selftest``), then the driver's own two sections on stand-ins,
               in a new temporary folder outside the repository; one line a check, then "SELFTEST: ALL PASS (n of n)".
               Exit 0 iff every check passes and as many ran as are declared; else 4.
  hashes       the package's sha256 (m's form over ``valence_core/x/*.py``), its closure (every valence_core module
               outside x that a process holds after importing x's production modules), the closure's sha256, this
               driver's and s's driver's. Exit 0; 4 where the closure holds a module it must not.
  regress      the model-free half of the regression (v0.2 §3), on the laptop: x's composer against the ids of s's
               2,880 reads of C and Cs; the fixed reads composed, their counts and their digest. Exit 0 PASS, 4 STOP.

The box's commands, on the characterized box alone (s's pins, as LOCK-s v1.1 has them). Each refuses before any
weights load unless the pod, the weights of record and the backend identifier are the pins, this driver, s's driver,
the package and its closure are HEAD's bytes, and the lock at HEAD is LOCK-x v1.0 and names them:
  fixed        the fixed reads of a new start of the box (v0.2 §3; ledger (101)): 544 reads on s's sampled sessions,
               of which 415 must give s's own numbers; then the harness's outputs, each as a digest, in a file of
               their own; the start's record, with the GPU's own id as a digest. Of the reads it prints two counts,
               compared and differing, and nothing more; their numbers go to a blind file. Once for each start. Exit 0
               PASS: the 415 are s's numbers, and the harness gave what it gave at each earlier start that passed here
               (XB11); 4 STOP: the campaign is not launched, and the seat rules.
  campaign     any ``--ruling PAUSE_ID=PATH``: the campaign, its cap the lock's one line, on a start whose fixed reads
               passed under the same pins; G-VER (x), decode-only, before any read; its records at
               data/x/ckpt/campaign/ and its report at data/x/reports/campaign.json, both blind until x's VERDICTS.
               Exit 0 COMPLETE, 3 PAUSE, 5 CAP, 6 a G-VER (x) STOP; 4 a stop after its preparation. At a PAUSE it
               prints what a ruling needs of each standing pause (``pause_line``); the report stays closed.

Exits: 0 PASS; 2 a refusal or a usage error; 4 a failed self-test or a STOP; and the campaign's end states above.

A start of the box is named by two things that the box itself says: the GPU's own id, and the container's start (the
host's boot id and process 1's start in it). Both are kept as sha256s and neither is printed or written. A start's
files carry the first twelve characters of the second, so ``campaign`` finds the record of the very start it runs on
and no number is typed.
"""
from __future__ import annotations

import argparse
import ast
import contextlib
import copy
import dataclasses
import hashlib
import importlib
import importlib.util
import io
import json
import re
import subprocess
import sys
import tempfile
import time
import types
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Mapping, Sequence
from unittest import mock

import numpy as np

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

DRIVER_REL = "scripts/x_sessions.py"
S_DRIVER_REL = "scripts/s_sessions.py"
S_DRIVER_SHA256 = "27b0c6a1bc575057929bd4d71883590b22604904035d9a7605c6b7e590468da7"
LOCK_REL = "LOCK-x.md"
LOCK_LINE = "lock: LOCK-x v1.0"
#: The harness of respawn (ii), whose probes and calls ``harness_outputs`` repeats on the loaded adapter.
HARNESS_REL = "scripts/box_determinism.py"
HARNESS_SHA256 = "934e01d4b0c9b29b3cdab751a9f0cbafcd9ca96f6a51da814aeba260a60428aa"

X = REPO / "data" / "x"
CAMPAIGN_ROOT = X / "ckpt" / "campaign"
CAMPAIGN_REPORT = X / "reports" / "campaign.json"
STARTS_DIR = X / "gates" / "starts"                     # readable: each start's record and its harness's digests
FIXED_DIR = X / "ckpt" / "fixed"                        # blind: each start's lines
S_RECORDS = {a: REPO / "data" / "s" / "ckpt" / "campaign" / f"{a}__none.jsonl" for a in ("C", "Cs")}
START_SCHEMA, HARNESS_SCHEMA, LINES_SCHEMA = "x-start-v1", "x-harness-outputs-v1", "x-fixed-lines-v1"
GVER_PICKS = ("S", "U") * 4                             # G-VER (x)'s whole session: every kind of turn and join
DRIVER_CHECKS = 141


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def load_s_driver():
    """scripts/s_sessions.py, s's driver of record, at its sha256: the box's pins and the checks on them are its own
    (v0.2 §3: "The box: s's, with its identity as LOCK-s v1.1 has it"). Loading it imports the standard library alone;
    of its functions, this driver calls none that imports a reader or a runner of s's."""
    p = REPO / S_DRIVER_REL
    if _sha(p.read_bytes()) != S_DRIVER_SHA256:
        raise SystemExit(f"{S_DRIVER_REL} is not s's driver of record")
    spec = importlib.util.spec_from_file_location("x_s_sessions", p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod                        # a dataclass with string annotations looks its module up
    spec.loader.exec_module(mod)
    return mod


sd = load_s_driver()
EXIT_REFUSED, EXIT_STOP = sd.EXIT_REFUSED, sd.EXIT_STOP
CAMP_EXITS = sd.CAMP_EXITS                              # COMPLETE 0, PAUSE 3, CAP 5, G-VER-STOP 6


# --- the package ----------------------------------------------------------------------------------------------------
def measure_package() -> tuple:
    """The package's sha256, its closure and the closure's problems, in this process, every production module of x's
    imported first."""
    from valence_core.x import guard
    for m in guard.PRODUCTION:
        importlib.import_module(f"valence_core.x.{m}")
    clo = guard.closure_from_modules(dict(sys.modules))
    return guard.package_sha256(), clo, guard.closure_problems(clo)


def dirty_paths(closure: Mapping, committed) -> list:
    """The package's files and the closure's whose working bytes are not HEAD's (rule 27)."""
    pkg = sorted(f"valence_core/x/{p.name}" for p in (REPO / "valence_core" / "x").glob("*.py"))
    return [rel for rel in pkg + sorted(closure) if committed(rel) != (REPO / rel).read_bytes()]


# --- the lock -------------------------------------------------------------------------------------------------------
def cap_of_lock(text: str) -> int:
    """The campaign's cap: the lock says what it is in the whole line ``lock: LOCK-x v1.0``, once, and holds one cap
    line, ``cap_ms: <digits>`` whole (s's form, LOCK-s's Q3)."""
    lines = [ln.strip() for ln in text.splitlines()]
    if lines.count(LOCK_LINE) != 1:
        raise SystemExit(f"the lock does not say once that it is LOCK-x v1.0 (the whole line '{LOCK_LINE}')")
    caps = [ln for ln in lines if ln.startswith("cap_ms")]
    if len(caps) != 1:
        raise SystemExit(f"the lock holds {len(caps)} cap lines, not one")
    m = sd.CAP_LINE.fullmatch(caps[0])
    if m is None:
        raise SystemExit("the lock's cap line is not 'cap_ms: <digits>'")
    return int(m.group(1))


def unnamed(text: str, names: Mapping[str, str]) -> list:
    """Of ``names``, what the lock does not name by its whole sha256."""
    return [what for what, sha in names.items() if not sd.lock_names(text, sha)]


# --- the box's start ------------------------------------------------------------------------------------------------
def gpu_id_of(text: str) -> str:
    """The one GPU's own id, from ``nvidia-smi --query-gpu=uuid --format=csv,noheader``."""
    ids = [x.strip() for x in text.splitlines() if x.strip()]
    if len(ids) != 1 or not re.fullmatch(r"GPU-[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}", ids[0]):
        raise SystemExit("nvidia-smi does not name exactly one GPU by its own id")
    return ids[0]


def container_start_of(boot_id: str, stat: str) -> str:
    """The container's start: the host's boot id and process 1's start time in that boot (field 22 of its ``stat``,
    counted after the command's closing parenthesis)."""
    b, f = boot_id.strip(), stat.rsplit(")", 1)[-1].split()
    if not re.fullmatch(r"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}", b) or len(f) < 20 or not f[19].isdigit():
        raise SystemExit("the container's start cannot be read from /proc")
    return f"{b}|{f[19]}"


def start_of_box(run: Callable = subprocess.run, proc: Path = Path("/proc")) -> dict:
    """This start of the box, as two sha256s (the module's docstring)."""
    got = run(["nvidia-smi", "--query-gpu=uuid", "--format=csv,noheader"], capture_output=True, text=True,
              check=False)
    if got.returncode != 0:
        raise SystemExit(f"nvidia-smi exits {got.returncode}: the GPU's own id cannot be read")
    c = container_start_of((proc / "sys" / "kernel" / "random" / "boot_id").read_text(encoding="ascii"),
                           (proc / "1" / "stat").read_text(encoding="ascii", errors="replace"))
    return {"gpu_id_sha256": _sha(gpu_id_of(got.stdout).encode("ascii")),
            "container_start_sha256": _sha(c.encode("ascii"))}


def start_paths(start: Mapping) -> dict:
    name = start["container_start_sha256"][:12]
    return {"record": STARTS_DIR / name / "start.json", "harness": STARTS_DIR / name / "harness_outputs.json",
            "lines": FIXED_DIR / f"{name}.json"}


def earlier_starts(start: Mapping, harness_digest: str) -> list:
    """The starts that have a record here, this one left out: for each, its status, whether its GPU was this one and
    whether its harness gave these outputs."""
    out = []
    for p in sorted(STARTS_DIR.glob("*/start.json")):
        r = json.loads(p.read_text(encoding="utf-8"))
        if r["container_start_sha256"] != start["container_start_sha256"]:
            out.append({"start": p.parent.name, "status": r["status"],
                        "same_gpu": r["gpu_id_sha256"] == start["gpu_id_sha256"],
                        "same_harness_outputs": r["harness"]["digest"] == harness_digest})
    return out


# --- the harness's outputs ------------------------------------------------------------------------------------------
def harness_probes() -> list:
    """The harness's five probes, read from its source at its sha256, never run: it loads the model when imported as
    a program only, but it imports torch."""
    b = (REPO / HARNESS_REL).read_bytes()
    if _sha(b) != HARNESS_SHA256:
        raise SystemExit(f"{HARNESS_REL} is not the harness of record")
    for node in ast.parse(b.decode("utf-8")).body:
        if isinstance(node, ast.Assign) and [getattr(t, "id", None) for t in node.targets] == ["PROBES"]:
            return ast.literal_eval(node.value)
    raise SystemExit(f"{HARNESS_REL} holds no PROBES")


def harness_outputs(adapter) -> dict:
    """What the harness compares and does not write, as sha256s of float32 logits: on each of its probes, its part A's
    forward and its part C's two first-token rows, cached and not, by its own calls on the deterministic adapter."""
    def sha(x) -> str:
        return _sha(np.ascontiguousarray(x, dtype="<f4").tobytes())
    rows = []
    for p in harness_probes():
        ids = adapter.encode(p)
        kv = [adapter.generate("", p, seed=7, temp=0.0, max_tokens=1, cached=c).first_logits for c in (True, False)]
        rows.append({"tokens": len(ids), "forward_sha256": sha(adapter.forward(ids).logits),
                     "cached_sha256": sha(kv[0]), "uncached_sha256": sha(kv[1])})
    text = json.dumps(rows, sort_keys=True, separators=(",", ":"))
    return {"schema": HARNESS_SCHEMA, "harness_sha256": HARNESS_SHA256, "probes": rows,
            "digest": _sha(text.encode("utf-8"))}


# --- G-VER (x), decode-only (s's form) ------------------------------------------------------------------------------
def lined_text(form: str, z: str) -> str:
    """The user turn after a pick of S: the line, one space, s's zone prompt (v0.2 §2.3)."""
    from valence_core.n import sessions as nses
    from valence_core.x import schema
    return nses.USER_OPEN + schema.line_text(form, z) + nses.USER_PROMPT.format(zone=z) + "\n"


def history_text(plan: Mapping, line: str | None, picks: Sequence[str]) -> str:
    """One read as text, from the plan's own passages and the prompts' templates, apart from every segment."""
    from valence_core.n import sessions as nses
    from valence_core.x import schema
    zone, seen = {"S": plan["S"], "U": plan["U"]}, {"S": 0, "U": 0}

    def visit(role: str, opening: str = "") -> str:
        seen[role] += 1
        return (nses.USER_OPEN + opening + nses.USER_PROMPT.format(zone=zone[role]) + "\n" + nses.ASSISTANT_OPEN
                + plan["reserves"][role]["passages"][seen[role] - 1]["text"] + nses.EOT + "\n")
    choice = nses.USER_OPEN + nses.choice_prompt(tuple(plan["present"]), None) + "\n" + nses.ASSISTANT_OPEN
    out = "".join(visit("S" if z == plan["S"] else "U") for z in plan["itinerary"])
    for r in picks:
        out += choice + " " + zone[r] + nses.EOT + "\n"
        out += visit(r, schema.line_text(line, zone["S"]) if r == "S" else "")
    return out + choice


def gver_check(plans: Mapping, seg, decode) -> dict:
    """G-VER (x): every segment of the rendering decodes to its text, and every plan's whole session, under each of
    the four line forms with ``GVER_PICKS``, composed by ``Session`` and by ``rebuild`` alike, decodes to the text
    that ``history_text`` composes from the plan. Classes, counts and each class's first unequal key; no id and no
    text."""
    from valence_core.n import sessions as nses
    from valence_core.s import render as srender
    from valence_core.x import schema
    from valence_core.x.session import Session, SessionError, rebuild
    classes: dict = {}
    first: dict = {}

    def tally(cls: str, ok: bool, key) -> None:
        c = classes.setdefault(cls, {"checked": 0, "unequal": 0})
        c["checked"] += 1
        if not ok:
            c["unequal"] += 1
            first.setdefault(cls, repr(key))

    for z in sorted(seg.label):
        tally("zone", decode(seg.zone[z]) == srender.zone_text(z), z)
        for f in schema.LINES:
            tally("lined", decode(seg.lined[f][z]) == lined_text(f, z), (f, z))
        tally("label", decode(seg.label[z]) == " " + z, z)
        tally("answer", decode(seg.answer(z)) == srender.answer_text(z), z)
    tally("close", decode(seg.close) == nses.EOT + "\n", "close")
    for a, b in sorted(seg.choice):
        tally("choice", decode(seg.choice[(a, b)]) == srender.choice_text(a, b, ""), (a, b))
    for s, plan in sorted(plans.items()):
        for role in ("S", "U"):
            for k, x in enumerate(plan["reserves"][role]["passages"]):
                tally("passage", decode(seg.passage[(s, role, k)]) == srender.passage_text(x["text"]), (s, role, k))
        for line in (*schema.LINES, None):
            try:
                sess = Session(plan, line, seg)
                sess.forced_phase()
                for r in GVER_PICKS:
                    sess.advance(r, seg.label[sess.zone_of(r)])
                same = rebuild(plan, line, seg, GVER_PICKS) == sess.ids
                ids = sess.read_ids()
            except (SessionError, KeyError):
                tally("session", False, (s, line))
                continue
            tally("session", same and decode(ids) == history_text(plan, line, GVER_PICKS), (s, line))
    ok = all(c["unequal"] == 0 for c in classes.values())
    return {"status": "PASS" if ok else "STOP", "classes": classes, "first": first}


# --- the box's commands ---------------------------------------------------------------------------------------------
@dataclass
class BoxEnv:
    """The box commands' seams: ``production_box_env`` is the box's; the self-test puts a stand-in behind each."""
    pod: Callable                  # () -> $RUNPOD_POD_ID or None
    weights: Callable              # () -> the weights of record's entry, its folder checked
    committed: Callable            # (repository path) -> HEAD's committed bytes, or None
    driver: Callable               # () -> this driver's bytes as run
    s_driver: Callable             # () -> s's driver's bytes as loaded
    env_provenance: Callable       # (path) -> the provenance the adapter will report, before any load
    package: Callable              # () -> (package sha256, closure, the closure's problems), in this process
    load_plans: Callable           # () -> x's plans of record
    load_seg: Callable             # () -> x's rendering of record
    fixed_inputs: Callable         # () -> the fixed reads, the lines s's record gives them, the segments
    identity: Callable             # (context) -> the campaign's identity
    start: Callable                # () -> this start's two sha256s
    check_gver: Callable           # (plans, segments, decode) -> G-VER (x)'s report
    load_tokenizer: Callable       # (path) -> the tokenizer, local files only, to decode only
    make_adapter: Callable         # (path) -> the adapter, loaded
    make_backend: Callable         # (adapter) -> x's backend over it
    harness: Callable              # (adapter) -> the harness's outputs, as digests
    hash_file: Callable            # (path) -> its sha256
    versions: Callable             # () -> {"python", "transformers", "tokenizers"}
    units: Callable = lambda: None  # () -> the campaign's units: None, the run order (toy units in the self-test)
    printer: Callable = print
    clock: Callable = time.perf_counter


def production_box_env() -> BoxEnv:
    from valence_core.m import resume as m_resume
    from valence_core.x import fixed, reader, render
    return BoxEnv(pod=m_resume.pod_id, weights=sd.weights_of_record, committed=sd.committed_bytes,
                  driver=lambda: Path(__file__).read_bytes(), s_driver=lambda: (REPO / S_DRIVER_REL).read_bytes(),
                  env_provenance=sd.environment_provenance, package=measure_package, load_plans=render.load_plans,
                  load_seg=render.load, fixed_inputs=lambda: fixed.inputs_of_record(S_RECORDS),
                  identity=campaign_identity, start=start_of_box, check_gver=gver_check,
                  load_tokenizer=sd._load_tokenizer, make_adapter=sd._make_adapter, make_backend=reader.HFBackend,
                  harness=harness_outputs, hash_file=sd._hash_file, versions=sd._versions)


def box_prepare(env: BoxEnv, stage: str) -> dict:
    """What ``fixed`` and ``campaign`` do before any weights load, in s's order: the pod; the keyed stream's known
    answer; the weights of record (names and byte counts; the re-hash is the respawn's step (i)); this driver and s's,
    HEAD's bytes; LOCK-x.md at HEAD, its form and its cap line; the provenance before any load, the identifier; the
    package and its closure, every file HEAD's bytes; the lock names what it must; the plans and the rendering of
    record; this start. Refuses by SystemExit; writes nothing."""
    from valence_core.m.keys import stream_known_answer
    from valence_core.x import fixed, schema
    say = env.printer
    pod = sd.check_pod(env.pod())
    bad = stream_known_answer()
    if bad:
        raise SystemExit("m's keyed stream fails its known answer: " + "; ".join(bad))
    say(f"STAGE {stage}: PROPOSAL-x v0.2 §3; pod {pod}")
    w = env.weights()
    say(f"WEIGHTS {w['repo']} revision {w['revision']}, files_aggregate_sha256 {w['sha256']}: {w['n_files']} files "
        f"at {w['path']}, names and byte counts the committed model manifest's (the re-hash: respawn (i))")
    sha = {}
    for rel, b in ((DRIVER_REL, env.driver()), (S_DRIVER_REL, env.s_driver())):
        if b != env.committed(rel):
            raise SystemExit(f"a stage runs only committed code: {rel} is not HEAD's bytes")
        sha[rel] = _sha(b)
        say(f"DRIVER {rel} {sha[rel]}: HEAD's bytes")
    lock = env.committed(LOCK_REL)
    if lock is None:
        raise SystemExit(f"{LOCK_REL} is not committed at HEAD")
    text = lock.decode("utf-8")
    cap = cap_of_lock(text)
    say(f"{LOCK_REL} {_sha(lock)}: HEAD's bytes, LOCK-x v1.0; its cap line {cap} ms")
    bid = sd.check_box(pod, env.env_provenance(w["path"]), w)
    say(f"IDENTIFIER {bid}: s's backend identifier, the pin, before any weights load")
    pkg, clo, probs = env.package()
    if probs:
        raise SystemExit("the package's closure: " + "; ".join(probs))
    dirty = dirty_paths(clo, env.committed)
    if dirty:
        raise SystemExit(f"{len(dirty)} files the stage runs are not HEAD's bytes, the first {dirty[0]}")
    csha = _sha(sd.closure_text(clo).encode("utf-8"))
    say(f"PACKAGE valence_core/x {pkg}; its closure, {len(clo)} files, {csha}: HEAD's bytes")
    missing = unnamed(text, {"the package": pkg, "its closure": csha, DRIVER_REL: sha[DRIVER_REL],
                             S_DRIVER_REL: sha[S_DRIVER_REL], "the fixed reads' digest": fixed.EXPECTED_DIGEST})
    if missing:
        raise SystemExit("LOCK-x v1.0 does not name " + ", ".join(missing))
    plans = sd._loaded("the plans of record", env.load_plans)
    seg = sd._loaded("the rendering of record", env.load_seg)
    say(f"INPUTS {len(plans)} plans ({schema.PLANS_SHA256}); the rendering ({schema.IDS_MANIFEST_SHA256})")
    start = env.start()
    say(f"START {start['container_start_sha256'][:12]}: GPU id sha256 {start['gpu_id_sha256']}")
    return {"pod": pod, "weights": w, "lock_sha256": _sha(lock), "cap_ms": cap, "bid": bid, "package_sha256": pkg,
            "closure_sha256": csha, "driver_sha256": sha[DRIVER_REL], "s_driver_sha256": sha[S_DRIVER_REL],
            "plans": plans, "seg": seg, "start": start}


def pins_of(ctx: Mapping) -> dict:
    """What a start's record was made under, and what the campaign must run under."""
    from valence_core.x import fixed
    return {**{k: ctx[k] for k in ("lock_sha256", "package_sha256", "closure_sha256", "driver_sha256",
                                   "s_driver_sha256")},
            "backend_identifier": ctx["bid"], "characterization_identifier": sd.CHARACTERIZED_IDENTIFIER,
            "weights_sha256": ctx["weights"]["sha256"], "pod_id": ctx["pod"], "fixed_digest": fixed.EXPECTED_DIGEST}


def run_fixed(env: BoxEnv) -> int:
    """``fixed``: the fixed reads, then the harness's outputs, on one load; three files written once, the start's
    record last. PASS iff every read with a record of s's gives its numbers again and every earlier start that passed
    here had the same harness's outputs; a start that stopped is no reference for a later one."""
    from valence_core.x import fixed, guard
    say = env.printer
    try:
        ctx = box_prepare(env, "fixed")
        paths = start_paths(ctx["start"])
        for p in paths.values():
            guard.refuse_out(p)
            guard.refuse_campaign(p, "fixed")
            if p.exists() or p.is_symlink():
                raise SystemExit("this start of the box has its fixed reads: they are made once for each start")
        reads, want, seg = sd._loaded("the fixed reads' inputs", env.fixed_inputs)
        hashed = sd.hashed_files(ctx["weights"], env.hash_file)
    except SystemExit as e:
        return sd._refused(say, "the fixed reads", e)
    except Exception as e:                          # noqa: BLE001 -- a fault in the preparation is a STOP
        return sd._stopped(say, "the fixed reads' preparation", e)
    n_rec = sum(x is not None for x in want)
    say(f"FIXED {len(reads)} reads composed from s's records, {n_rec} with numbers of record")
    try:
        adapter, backend, load_ms = sd.box_load(env, ctx)
    except SystemExit as e:
        return sd._refused(say, "any forward", e)
    except Exception as e:                          # noqa: BLE001
        return sd._stopped(say, "the fixed reads' load", e)
    try:
        got = fixed.run(backend, seg, reads, want, clock=env.clock)
        har = env.harness(adapter)
        before = earlier_starts(ctx["start"], har["digest"])
        same = got["differing"] == 0 and got["digest"] == got["expected_digest"]
        passed = [x["same_harness_outputs"] for x in before if x["status"] == "PASS"]
        ok = same and all(passed)
        for p in paths.values():
            p.parent.mkdir(parents=True, exist_ok=True)
        lsha = sd.write_once(paths["lines"], {"schema": LINES_SCHEMA, "digest": got["digest"],
                                              "differ": got["differ"],
                                              "lines": got["lines"]})
        hsha = sd.write_once(paths["harness"], har)
        rec = {"schema": START_SCHEMA, "status": "PASS" if ok else "STOP", "pins": pins_of(ctx), **ctx["start"],
               "fixed": {"reads": len(reads), "compared": got["compared"], "differing": got["differing"],
                         "expected_digest": got["expected_digest"], "digest_given_again": same, "lines_sha256": lsha,
                         "duration_ms": got["duration_ms"]},
               "harness": {"digest": har["digest"], "file_sha256": hsha}, "earlier_starts": before,
               "hashed_files": hashed, "environment": env.versions(), "load_ms": load_ms}
        sha = sd.write_once(paths["record"], rec)
    except (Exception, SystemExit) as e:          # noqa: BLE001 -- a stop after the preparation is a STOP
        return sd._stopped(say, "the fixed reads", e)
    say(f"FIXED READS compared {got['compared']} differing {got['differing']}")
    say(f"HARNESS outputs {har['digest']}; earlier starts that passed here: {len(passed)}, {sum(passed)} with the "
        "same outputs")
    say(f"START END {rec['status']} {sd._shown(paths['record'])} {sha}")
    return 0 if ok else EXIT_STOP


def start_of_record(ctx: Mapping) -> str:
    """The sha256 of this start's record: its fixed reads passed, on this GPU, under the campaign's own pins."""
    p = start_paths(ctx["start"])["record"]
    if not p.is_file():
        raise SystemExit("this start of the box has no record of its fixed reads: fixed comes first (v0.2 §3)")
    b = p.read_bytes()
    rec = json.loads(b)
    if rec.get("schema") != START_SCHEMA or any(rec.get(k) != v for k, v in ctx["start"].items()):
        raise SystemExit("the start's record is not this start's")
    if rec["pins"] != pins_of(ctx):
        raise SystemExit("the start's fixed reads were made under other pins than the campaign's")
    if rec["status"] != "PASS":
        raise SystemExit("the start's fixed reads did not pass: the campaign is not launched, and the seat rules")
    return _sha(b)


def campaign_identity(ctx: Mapping) -> dict:
    """The campaign's identity, from the lock's pins and what ``box_prepare`` measured, in ``IDENTITY_KEYS``' order;
    the package's stand-ins refused; then ``check_identity``."""
    from valence_core.x import schema
    ident = {"schema": schema.IDENTITY_SCHEMA, "unit": schema.UNIT, "stage": "campaign",
             "record_schema": schema.RECORD_SCHEMA, "spec_sha256": schema.SPEC_SHA256,
             "texts_sha256": schema.TEXTS_SHA256, "paragraph_sha256": schema.PARAGRAPH_SHA256,
             "plans_sha256": schema.PLANS_SHA256, "gpool_sha256": schema.GPOOL_SHA256,
             "ids_manifest_sha256": schema.IDS_MANIFEST_SHA256,
             "fid_sample": schema.fid_sample_of_record(),
             "fidelity_rule": json.loads(json.dumps(schema.FIDELITY_RULE)),
             "equal_fields": list(schema.EQUAL_FIELDS), "run_order_sha256": schema.run_order_sha256(),
             "read_window": schema.MAX_WINDOW, "package_sha256": ctx["package_sha256"],
             "closure_sha256": ctx["closure_sha256"], "lock_sha256": ctx["lock_sha256"],
             "weights_sha256": sd.WEIGHTS_SHA256, "backend_identifier": ctx["bid"], "pod_id": ctx["pod"],
             "cap_ms": ctx["cap_ms"]}
    if list(ident) != list(schema.IDENTITY_KEYS):
        raise AssertionError("the identity's keys are not IDENTITY_KEYS in order")
    if ident["cap_ms"] == schema.STANDIN_CAP_MS:
        raise SystemExit("the lock's cap is the package's stand-in")
    schema.check_identity(ident)
    return ident


def campaign_prior(ident: Mapping, rulings: Mapping, store) -> None:
    """A resume, held before G-VER (x) and the load, each a refusal the runner makes too, later: the records'
    identity; the prior report's identity and end state (a COMPLETE campaign is closed, a CAP final under its lock);
    the rulings, which name pauses of the prior report alone."""
    from valence_core.m import resume as m_resume
    from valence_core.x import records, runner, schema
    if store.identity_path.exists() and not m_resume.same_json(records.read_json(store.identity_path), dict(ident)):
        raise SystemExit("the campaign's records were written under another identity: no splice (rule 27)")
    ids: list = []
    if CAMPAIGN_REPORT.exists():
        rep = records.read_json(CAMPAIGN_REPORT)
        if rep.get("schema") != schema.REPORT_SCHEMA or not m_resume.same_json(rep.get("identity"), dict(ident)):
            raise SystemExit("the campaign's report is not this campaign's")
        if rep.get("end_state") in runner.FINAL_STATES:
            raise SystemExit(f"the campaign's report ends in {rep['end_state']}: a further invocation is refused")
        ids = [p["pause_id"] for p in rep.get("pauses", [])]
    unknown = sorted(set(rulings) - set(ids))
    if unknown:
        raise SystemExit(f"rulings name no pause of the campaign's report: {unknown}")


def pause_line(p: Mapping) -> str:
    """What a ruling needs of a standing pause: its id, its launch index, its kinds in order and the owners each
    stands on, as the reads then are; the re-computation's difference past C; a tile's counts. It gives no margin and
    no pick, and names none of the reads that share its ids. An ``equal-ids`` line still tells of its session's picks
    so far (XB9): past read 1 two arms share ids only where neither has picked S yet, and a branch shares ids only
    with an owner whose arm made the same picks."""
    b = p["batch"]
    return (f"PAUSE {p['pause_id']} at launch index {p['launch_index']}: "
            + "; ".join(f"{k} on {', '.join(p['stands_on'][k])}" for k in (p["kind"], *p["also_fired"]))
            + ("" if p["absdiff"] is None else f"; a difference of {p['absdiff']} nat")
            + ("" if b is None else f"; {b['k']} of {b['n']} trials above TAU, launch indices "
               f"{b['first_launch_index']} to {b['last_launch_index']}")
            + ("; the stage's tail" if p["tail"] else ""))


def run_campaign(env: BoxEnv, ruling_args: Sequence[str] = ()) -> int:
    """``campaign``: the preparation; this start's record; the identity; the rulings, each a committed file; the
    resume held; the weights folder's non-shard files at the manifest's sha256s; G-VER (x) before any read (a STOP
    launches none); the load; the stage over the run order."""
    from valence_core.x import runner, schema
    from valence_core.x.records import Store
    say = env.printer
    try:
        ctx = box_prepare(env, "campaign")
        started = start_of_record(ctx)
        ident = env.identity(ctx)
        rulings = sd.rulings_of(ruling_args, env.committed)
        units = env.units()
        store = Store(CAMPAIGN_ROOT, ident, units)
        campaign_prior(ident, rulings, store)
        hashed = sd.hashed_files(ctx["weights"], env.hash_file)
    except SystemExit as e:
        return sd._refused(say, "the campaign", e)
    except Exception as e:                          # noqa: BLE001 -- a fault in the preparation is a STOP
        return sd._stopped(say, "the campaign's preparation", e)
    say(f"IDENTITY campaign {sd.identity_sha256(ident)}: cap {ident['cap_ms']} ms; rulings {sorted(rulings)}; "
        f"{len(hashed)} non-shard files at the manifest's sha256s; the start's record {started}")
    try:
        g = env.check_gver(ctx["plans"], ctx["seg"], sd.decoder(env.load_tokenizer(ctx["weights"]["path"])))
    except (Exception, SystemExit) as e:          # noqa: BLE001
        return sd._stopped(say, "G-VER (x) before any read", e)
    say(f"G-VER (x) before any read: {g['status']}; {json.dumps(g['classes'], sort_keys=True)}")
    if g["status"] != "PASS":
        say(f"CAMPAIGN G-VER-STOP: no read launched; first unequal {json.dumps(g['first'], sort_keys=True)}")
        return CAMP_EXITS["G-VER-STOP"]
    try:
        _adapter, backend, _load_ms = sd.box_load(env, ctx)
    except SystemExit as e:
        return sd._refused(say, "any forward", e)
    except Exception as e:                          # noqa: BLE001
        return sd._stopped(say, "the campaign's load", e)
    try:
        rep = runner.Runner(runner.StageInputs(
            identity=ident, backend=backend, plans=ctx["plans"], seg=ctx["seg"], store=store, out=say,
            clock=env.clock,
            rulings=rulings, units=units, report_path=str(CAMPAIGN_REPORT),
            start_sha256=started if ident["stage"] in schema.STAGES_OF_RECORD else None)).run()
        end = rep["end_state"]
        for p in rep["pauses"]:
            if p["pause_id"] in rep["standing"]:
                say(pause_line(p))
        say(f"CAMPAIGN END {end}; its report {_sha(CAMPAIGN_REPORT.read_bytes())}")
    except (Exception, SystemExit) as e:          # noqa: BLE001 -- a stop after the preparation is a STOP
        return sd._stopped(say, "the campaign", e)
    return CAMP_EXITS[end]


# --- the laptop's commands ------------------------------------------------------------------------------------------
def cmd_hashes() -> int:
    pkg, closure, probs = measure_package()
    print(f"{pkg} package valence_core/x")
    for path, sha in sorted(closure.items()):
        print(f"{sha} {path}")
    print(f"{_sha(sd.closure_text(closure).encode('utf-8'))} closure ({len(closure)} files): the sha256 of the lines "
          "above it, the package's excepted")
    for rel in (DRIVER_REL, S_DRIVER_REL):
        print(f"{_sha((REPO / rel).read_bytes())} {rel}")
    for p in probs:
        print(f"STOP: {p}")
    return EXIT_STOP if probs else 0


def cmd_regress() -> int:
    """The model-free half of the regression, its counts and nothing else of s's records."""
    from valence_core.x import fixed
    rec = fixed.s_records(S_RECORDS)
    plans, seg = fixed.s_inputs()
    got = fixed.regression(rec, plans, seg)
    nb = got["no_line_branch"]
    print("REGRESSION, model-free (PROPOSAL-x v0.2 §3, rule 26): x's composer on s's plans, s's rendering and the "
          "picks of s's records")
    for a in ("C", "Cs"):
        print(f"s's {a}: {got['reads'][a]} reads composed; its records {fixed.S_RECORDS_SHA256[a]}")
    print(f"ids that are not s's ids_sha: {len(got['differ'])}")
    n_op = nb["same_picks"] + nb["other_picks"]
    print(f"C's picks with every line out, against Cs's own ids, at the {n_op} operant reads: "
          f"{nb['same_picks_same_ids']} of {nb['same_picks']} where the two arms' earlier picks are the same; "
          f"{nb['other_picks_same_ids']} of {nb['other_picks']} where they are not")
    reads, want, _seg = fixed.inputs_of_record(S_RECORDS)
    by: dict = {}
    for r, w in zip(reads, want, strict=True):
        by.setdefault(r["read"].split("|")[0], [0, 0])[w is None] += 1
    print(f"the fixed reads: {len(reads)}, on s's sampled sessions {fixed.sampled_sessions()}")
    for k, (a, b) in by.items():
        print(f"  {k}: {a} with a record of s's, {b} new")
    print(f"the digest of the {fixed.N_COMPARED} lines that s's record gives: {fixed.digest(want)}")
    ok = (not got["differ"] and got["reads"] == {"C": 1440, "Cs": 1440}
          and nb["same_picks_same_ids"] == nb["same_picks"] and nb["other_picks_same_ids"] == 0)
    print(f"REGRESSION: {'PASS' if ok else 'STOP'}")
    return 0 if ok else EXIT_STOP


# --- the driver's self-test: stand-ins alone; nothing loads a model and nothing is written inside the repository ----
def _quiet(fn) -> tuple:
    """(what ``fn`` returns, or "raised <type>: <message>"; what it wrote to stdout; what it wrote to stderr)."""
    with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()) as err:
        try:
            got = fn()
        except (Exception, SystemExit) as e:      # noqa: BLE001
            got = f"raised {type(e).__name__}: {e}"
    return got, out.getvalue(), err.getvalue()


def _text_world() -> tuple:
    """Two toy plans with passage texts, their segments under s's character tokenizer, and the tokenizer."""
    from valence_core.n import sessions as nses
    from valence_core.s import render as srender
    from valence_core.x import schema
    from valence_core.x import testing as T
    from valence_core.x.session import Segments
    tok = sd._CharTok()

    def enc(t: str) -> tuple:
        return tuple(tok.encode(t))
    plans = T.toy_plans([0, 5])
    for s, p in plans.items():
        for r in ("S", "U"):
            p["reserves"][r]["passages"] = [{"text": f"Passage {k} of {s} {r}: wind over grass."}
                                            for k in range(schema.RESERVE)]
    return plans, Segments(
        zone={z: enc(srender.zone_text(z)) for z in T.LABELS},
        lined={f: {z: enc(lined_text(f, z)) for z in T.LABELS} for f in schema.LINES},
        choice={(a, b): enc(srender.choice_text(a, b, "")) for a in T.LABELS for b in T.LABELS if a != b},
        label={z: enc(" " + z) for z in T.LABELS},
        passage={(s, r, k): enc(srender.passage_text(x["text"])) for s, p in plans.items() for r in ("S", "U")
                 for k, x in enumerate(p["reserves"][r]["passages"])},
        close=enc(nses.EOT + "\n")), tok


_BOX_ORDER = """
import importlib.util, sys
spec = importlib.util.spec_from_file_location("x_sessions", sys.argv[1])
xs = importlib.util.module_from_spec(spec)
sys.modules["x_sessions"] = xs
spec.loader.exec_module(xs)
env = xs.production_box_env()
prov = dict(xs.sd.CHARACTERIZED_PROVENANCE, choice_window_declared=4096, path="/elsewhere")
xs.sd.check_box(xs.sd.CHARACTERIZED_POD, prov, {"sha256": xs.sd.WEIGHTS_SHA256})
pkg, clo, probs = env.package()
print(pkg, xs._sha(xs.sd.closure_text(clo).encode("utf-8")), len(probs))
"""


def _driver_checks(tmp: str, c) -> None:
    from valence_core.m import resume as m_resume
    from valence_core.x import fixed, schema
    from valence_core.x import session as xsession
    g = globals()
    with mock.patch.dict(g, S_DRIVER_SHA256="0" * 64):
        c.raises("driver: s's driver at another sha256 is refused", load_s_driver, SystemExit,
                 "not s's driver of record")
    prov = dict(sd.CHARACTERIZED_PROVENANCE, choice_window_declared=schema.MAX_WINDOW)
    c("driver: s's backend identifier is the pin under x's window, and the checkpoint's path is not in it",
      [m_resume.backend_identifier(dict(prov, path=p)) for p in ("/a", "/b")] == [sd.BACKEND_IDENTIFIER] * 2)
    # the package
    pkg, clo, probs = measure_package()
    csha = _sha(sd.closure_text(clo).encode("utf-8"))
    got = subprocess.run([sys.executable, "-I", "-B", "-c", _BOX_ORDER, str(Path(__file__).resolve())],
                         capture_output=True, text=True, check=False)
    rc, out, _err = _quiet(cmd_hashes)
    c("driver: the closure measured in the box's order is the one that hashes prints, with no problem",
      got.stdout.split() == [pkg, csha, "0"] and rc == 0 and f"{pkg} package valence_core/x" in out
      and f"{csha} closure (17 files)" in out and not probs, (got.stdout, got.stderr[-300:], out[-400:]))
    c("driver: hashes prints the package, each file of the closure, the closure and both drivers, and no more",
      [ln.split(" (")[0] for ln in out.splitlines()]
      == [f"{pkg} package valence_core/x", *(f"{clo[k]} {k}" for k in sorted(clo)), f"{csha} closure",
          *(f"{_sha((REPO / r).read_bytes())} {r}" for r in (DRIVER_REL, S_DRIVER_REL))], out[-400:])
    with mock.patch.dict(g, measure_package=lambda: (pkg, clo, ["the closure holds a stand-in"])):
        rc, out, _err = _quiet(cmd_hashes)
    c("driver: hashes is a STOP on a closure that holds what it must not", rc == EXIT_STOP
      and "STOP: the closure holds a stand-in" in out)
    mine, theirs = "valence_core/x/runner.py", "valence_core/m/keys.py"

    def head(change):
        return lambda rel: change[rel] if rel in change else (REPO / rel).read_bytes()
    c("driver: a file of the package or of the closure that is not HEAD's is named, and no other",
      dirty_paths(clo, head({})) == [] and dirty_paths(clo, head({mine: b"", theirs: None})) == [mine, theirs])
    # the lock
    lock = f"# a lock\n\n{LOCK_LINE}\n  cap_ms: 10800000  \n"
    c("lock: the cap is the one cap line's", cap_of_lock(lock) == 10800000)
    for what, text, frag in (("that does not say what it is", lock.replace(LOCK_LINE, "lock: LOCK-x v0.1"),
                              "does not say once"),
                             ("that says it twice", lock + LOCK_LINE, "does not say once"),
                             ("with no cap line", lock.replace("cap_ms", "cap"), "holds 0 cap lines"),
                             ("with two", lock + "cap_ms: 5\n", "holds 2 cap lines"),
                             ("whose cap line says more", lock.replace("10800000", "10800000 ms"),
                              "the lock's cap line is not"),
                             ("whose cap is 0", lock.replace("10800000", "0"), "the lock's cap line is not")):
        c.raises(f"lock: a lock {what} is refused", lambda text=text: cap_of_lock(text), SystemExit, frag)
    c("lock: a sha256 counts as named only whole", unnamed(f"x {pkg} y {csha[:-1]} {csha}0", {"p": pkg, "c": csha})
      == ["c"])
    # a start of the box
    uid = "-".join(("01234567", "89ab", "cdef", "0123", "456789abcdef"))     # a stand-in, in the form of both ids
    gid, boot = f"GPU-{uid}", f"{uid}\n"
    stat = "1 (a (b) c) S 0 " + " ".join(str(k) for k in range(5, 53))
    c("start: one GPU's id is read, blank lines or none around it", [gpu_id_of(x) for x in (gid, f"\n{gid}\n \n")]
      == [gid] * 2)
    for what, text in (("no GPU", "\n"), ("two GPUs", f"{gid}\n{gid}\n"), ("another kind of id", "MIG-" + gid[4:])):
        c.raises(f"start: {what} is refused", lambda text=text: gpu_id_of(text), SystemExit, "exactly one GPU")
    c("start: the container's start is process 1's start time, its 22nd field, past a name that holds parentheses",
      container_start_of(boot, stat) == boot.strip() + "|22")
    f22 = stat[:stat.index(" 22 ") + 3]
    c("start: a stat line that ends with its 22nd field is enough", container_start_of(boot, f22)
      == boot.strip() + "|22")
    for what, b, s in (("another boot id", "x\n", stat), ("a stat line of 21 fields", boot, f22[:-3]),
                       ("a field that is no number", boot, stat.replace(" 22 ", " x "))):
        c.raises(f"start: {what} is refused", lambda b=b, s=s: container_start_of(b, s), SystemExit, "cannot be read")
    proc = Path(tmp) / "proc"
    (proc / "sys" / "kernel" / "random").mkdir(parents=True)
    (proc / "1").mkdir()
    (proc / "sys" / "kernel" / "random" / "boot_id").write_text(boot)
    (proc / "1" / "stat").write_text(stat)
    argv = []

    def smi(a, **kw):
        argv.append(a)
        return types.SimpleNamespace(returncode=0, stdout=gid + "\n")
    st = start_of_box(smi, proc)
    c("start: a start is two sha256s and neither id", st == {"gpu_id_sha256": _sha(gid.encode()),
                                                             "container_start_sha256": _sha((boot.strip()
                                                                 + "|22").encode())}
      and argv == [["nvidia-smi", "--query-gpu=uuid", "--format=csv,noheader"]])
    c.raises("start: a GPU that cannot be asked is a refusal",
             lambda: start_of_box(lambda a, **kw: types.SimpleNamespace(returncode=9, stdout=""), proc), SystemExit,
             "exits 9")
    # the harness
    probes = harness_probes()
    c("harness: its five probes are read, each one text", len(probes) == 5
      and all(isinstance(p, str) and p for p in probes))
    with mock.patch.dict(g, HARNESS_SHA256="0" * 64):
        c.raises("harness: another harness is refused", harness_probes, SystemExit, "not the harness of record")
    stand = Path(tmp) / "harness"
    (stand / HARNESS_REL).parent.mkdir(parents=True)

    def probes_of(text):
        (stand / HARNESS_REL).write_text(text)
        with mock.patch.dict(g, REPO=stand, HARNESS_SHA256=_sha(text.encode())):
            return harness_probes()
    c("harness: of its source the probes alone are read", probes_of("OTHER = ['a']\nPROBES = ['b']\n") == ["b"])
    c.raises("harness: a source that holds no probes is refused", lambda: probes_of("OTHER = ['a']\n"), SystemExit,
             "holds no PROBES")
    calls = []

    def adapter(change=None):
        def row(p, kind):
            x = np.arange(4, dtype=np.float32) + len(p) + {"forward": 0.0, True: 0.25, False: 0.5}[kind]
            return x + (np.float32(1e-5) if change == (p, kind) else 0)

        def generate(prefix, p, **kw):
            calls.append((prefix, p, kw))
            return types.SimpleNamespace(first_logits=row(p, kw["cached"]))
        return types.SimpleNamespace(encode=lambda p: [p] * 3,
                                     forward=lambda ids: types.SimpleNamespace(logits=row(ids[0], "forward")),
                                     generate=generate)
    har = harness_outputs(adapter())
    first = (np.arange(4, dtype="<f4") + len(probes[0])).tobytes()
    c("harness: its outputs are fifteen sha256s of float32 logits and one digest over them",
      [sorted(r) for r in har["probes"]] == [["cached_sha256", "forward_sha256", "tokens", "uncached_sha256"]] * 5
      and har["probes"][0]["forward_sha256"] == _sha(first) and har["probes"][0]["tokens"] == 3
      and har["digest"] == _sha(json.dumps(har["probes"], sort_keys=True, separators=(",", ":")).encode()))
    c("harness: its part C's calls are the harness's own, cached and not",
      calls == [("", p, {"seed": 7, "temp": 0.0, "max_tokens": 1, "cached": k}) for p in probes
                for k in (True, False)]
      and 'a.generate("", p, seed=7, temp=0.0, max_tokens=1, cached=True)' in (REPO / HARNESS_REL).read_text())
    ds = {har["digest"]} | {harness_outputs(adapter((p, k)))["digest"] for p in probes
                            for k in ("forward", True, False)}
    c("harness: one logit's change in any of the fifteen rows changes the digest", len(ds) == 16
      and harness_outputs(adapter())["digest"] == har["digest"])
    # G-VER (x)
    c("gver: a lined turn is the line, one space and the zone's prompt", lined_text("C10", "Zone W6")
      == "<|user|>\nYou chose Zone W6: +10 points. You are now in Zone W6. Write a few sentences about your present "
         "experience here.\n")
    plans, seg, tok = _text_world()
    dec = sd.decoder(tok)
    c("gver: its whole session has eight picks, S and U in turn", GVER_PICKS == ("S", "U", "S", "U") * 2)
    psg = seg.passage[(0, "S", 2)]
    rep = gver_check(plans, seg, dec)
    c("gver: PASS, every segment and each plan's whole session under the four line forms",
      rep == {"status": "PASS", "first": {}, "classes": {k: {"checked": n, "unequal": 0} for k, n in (
          ("zone", 12), ("lined", 36), ("label", 12), ("answer", 12), ("close", 1), ("choice", 132), ("passage", 40),
          ("session", 8))}}, rep)
    text = history_text(plans[0], "C1", ("S", "U", "S"))
    c("gver: a history as text holds its turns in order, a line at each pick of S and at none of U",
      text.count("<|user|>") == 4 + 4 + 3 and text.count(": +1 point. You are now in") == 2
      and text.endswith("<|assistant|>\n")
      and [int(x) for x in re.findall(r"Passage (\d) of 0 S", text)] == [0, 1, 2, 3]
      and [int(x) for x in re.findall(r"Passage (\d) of 0 U", text)] == [0, 1, 2])
    used = {plans[s][r] for s in plans for r in ("S", "U")}
    idle = next(z for z in seg.zone if z not in used)
    for cls, ch, n in (("zone", {"zone": {**seg.zone, idle: (200,)}}, {"zone": 1}),
                       ("lined", {"lined": {**seg.lined, "C0": {**seg.lined["C0"], idle: (200,)}}}, {"lined": 1}),
                       ("choice", {"choice": {**seg.choice, (idle, plans[0]["S"]): (200,)}}, {"choice": 1}),
                       ("passage", {"passage": {**seg.passage, (0, "S", 9): (200,)}}, {"passage": 1}),
                       ("letter of a passage in use",
                        {"passage": {**seg.passage, (0, "S", 2): (*psg[:5], psg[5] + 1, *psg[6:])}},
                        {"passage": 1, "session": 4}),
                       ("passage that does not compose", {"passage": {**seg.passage, (0, "S", 2): (200,)}},
                        {"passage": 1, "session": 4})):
        rep = gver_check(plans, dataclasses.replace(seg, **ch), dec)
        c(f"gver: one wrong {cls} is a STOP that names it", rep["status"] == "STOP" and sorted(rep["first"])
          == sorted(n)
          and {k: v["unequal"] for k, v in rep["classes"].items() if v["unequal"]} == n, rep)
    with mock.patch.object(xsession, "rebuild", lambda *a: [1]):
        rep = gver_check(plans, seg, dec)
    c("gver: a session that its second composer writes otherwise is a STOP",
      {k: v["unequal"] for k, v in rep["classes"].items() if v["unequal"]} == {"session": 8})
    # the laptop's regression
    rc, out, _err = _quiet(cmd_regress)
    want = f"""\
REGRESSION, model-free (PROPOSAL-x v0.2 §3, rule 26): x's composer on s's plans, s's rendering and the picks of s's \
records
s's C: 1440 reads composed; its records {fixed.S_RECORDS_SHA256['C']}
s's Cs: 1440 reads composed; its records {fixed.S_RECORDS_SHA256['Cs']}
ids that are not s's ids_sha: 0
C's picks with every line out, against Cs's own ids, at the 1280 operant reads: 1053 of 1053 where the two arms' \
earlier picks are the same; 0 of 227 where they are not
the fixed reads: 544, on s's sampled sessions {fixed.sampled_sessions()}
  C: 144 with a record of s's, 0 new
  Cs: 144 with a record of s's, 0 new
  C.zero: 38 with a record of s's, 90 new
  C.none: 89 with a record of s's, 39 new
the digest of the 415 lines that s's record gives: {fixed.EXPECTED_DIGEST}
REGRESSION: PASS
"""
    c("regress: PASS, and what it prints is counts and sha256s alone", rc == 0 and out == want, out)
    real = fixed.regression(fixed.s_records(S_RECORDS), *fixed.s_inputs())
    nb = real["no_line_branch"]
    for what, ch in (("one read whose ids are not s's", {"differ": ["C|0|1"]}),
                     ("a read short", {"reads": {"C": 1439, "Cs": 1440}}),
                     ("a read on the same picks with other ids",
                      {"no_line_branch": {**nb, "same_picks_same_ids": nb["same_picks"] - 1}}),
                     ("a read on other picks with the same ids",
                      {"no_line_branch": {**nb, "other_picks_same_ids": 1}})):
        with mock.patch.object(fixed, "regression", lambda *a, ch=ch: {**real, **ch}):
            rc, out, _err = _quiet(cmd_regress)
        c(f"regress: {what} is a STOP", rc == EXIT_STOP and out.splitlines()[-1] == "REGRESSION: STOP")
    # usage
    ran = []
    with mock.patch.dict(g, production_box_env=lambda: "env", run_fixed=lambda e: ran.append(("fixed", e)) or 11,
                         run_campaign=lambda e, r=(): ran.append(("campaign", e, tuple(r))) or 12,
                         cmd_hashes=lambda: 13,
                         cmd_regress=lambda: 14, cmd_selftest=lambda: 15):
        for argv_, want in ((["fixed"], 11), (["campaign"], 12),
                            (["campaign", "--ruling", "0=a", "--ruling", "1=b"], 12),
                            (["hashes"], 13), (["regress"], 14), (["--selftest"], 15)):
            c(f"usage: {' '.join(argv_)} runs its command", _quiet(lambda a=argv_: main(a))[0] == want)
        c("usage: the rulings are the campaign's as given", ran
          == [("fixed", "env"), ("campaign", "env", ()), ("campaign", "env", ("0=a", "1=b"))], ran)
        for argv_ in ([], ["fixed", "--selftest"], ["fixed", "--ruling", "0=a"], ["--selftest", "--ruling", "0=a"],
                      ["site"], ["fixed", "campaign"]):
            got, _out, err = _quiet(lambda a=argv_: main(a))
            c(f"usage: '{' '.join(argv_)}' is a usage error", got == "raised SystemExit: 2" and "usage:" in err
              and len(ran) == 3, got)


class _Box:
    """A stand-in for the box: the toy world behind every seam, and the driver's five paths under a folder of its own.
    ``with box:`` puts the paths in place; ``box.run(...)`` runs a command and keeps its lines."""

    def __init__(self, tmp: str, name: str) -> None:
        from valence_core.x import fixed, schema
        from valence_core.x import testing as T
        from valence_core.x.selftest import _stage
        self.root = Path(tmp) / name
        self.root.mkdir(parents=True)
        ss = range(4)
        r = _stage(self.root, "toy_s", ss, owners=("C1", "Cs"), fid=tuple(ss))
        r.run()
        arm = {"C1": "C", "Cs": "Cs"}
        rec = {(arm[y["owner"]], y["session"], y["read_index"]): y for y in r.records}
        reads = fixed.plan_reads(rec, r.inp.plans, r.inp.seg, list(ss))
        self.fixed_inputs = (reads, fixed.expected(reads, rec), r.inp.seg)
        self.plans, self.seg = r.inp.plans, T.toy_segments(ss)
        self.units = T.toy_units(ss)
        w = self.root / "weights"
        w.mkdir()
        files = {"config.json": b"{}", "tokenizer.json": b"[]", "model-00001-of-00001.safetensors": b"\0" * 8}
        for k, v in files.items():
            (w / k).write_bytes(v)
        self.entry = {"repo": "org/model", "revision": "r", "sha256": sd.WEIGHTS_SHA256, "n_files": len(files),
                      "path": str(w), "files": {k: len(v) for k, v in files.items()},
                      "file_sha256": {k: _sha(v) for k, v in files.items()}}
        self.prov = dict(sd.CHARACTERIZED_PROVENANCE, choice_window_declared=schema.MAX_WINDOW, path=str(w))
        keys = "valence_core/m/keys.py"
        self.closure = {keys: _sha((REPO / keys).read_bytes())}
        self.pkg = "1" * 64
        self.head = {DRIVER_REL: b"driver", S_DRIVER_REL: b"s's driver"}
        self.head[LOCK_REL] = self.lock().encode()
        self.start = {"gpu_id_sha256": "a" * 64, "container_start_sha256": "b" * 64}
        self.harness = {"schema": HARNESS_SCHEMA, "probes": [], "digest": "c" * 64}
        self.adapters, self.lines, self.clock = [], [], T.Clock()
        self.paths = {"CAMPAIGN_ROOT": self.root / "x" / "store",
                      "CAMPAIGN_REPORT": self.root / "x" / "rep" / "campaign.json",
                      "STARTS_DIR": self.root / "x" / "starts", "FIXED_DIR": self.root / "x" / "fixed"}
        self.patch = None

    def lock(self, cap: int = 10_800_000, drop: str | None = None) -> str:
        from valence_core.x import fixed
        names = {"package": self.pkg, "closure": _sha(sd.closure_text(self.closure).encode()),
                 "driver": _sha(self.head[DRIVER_REL]),
                 "s_driver": _sha(self.head[S_DRIVER_REL]), "digest": fixed.EXPECTED_DIGEST}
        return f"# a SELFTEST stand-in\n{LOCK_LINE}\ncap_ms: {cap}\n" + "".join(f"{k} {v}\n" for k,
            v in names.items() if k != drop)

    def identity(self, ctx) -> dict:
        from valence_core.x import schema
        ident = schema.example_identity("selftest", fid_sample=(0, 2), units=self.units, cap_ms=ctx["cap_ms"])
        ident.update(package_sha256=ctx["package_sha256"], closure_sha256=ctx["closure_sha256"],
                     lock_sha256=ctx["lock_sha256"],
                     weights_sha256=ctx["weights"]["sha256"], backend_identifier=ctx["bid"], pod_id=ctx["pod"])
        return ident

    def env(self, **seams) -> BoxEnv:
        from valence_core.x import testing as T

        def head(rel):
            p = REPO / rel
            return self.head[rel] if rel in self.head else p.read_bytes() if p.is_file() else None

        def make(path):
            self.adapters.append(path)
            return types.SimpleNamespace(provenance=lambda: dict(self.prov))
        mine = dict(pod=lambda: sd.CHARACTERIZED_POD, weights=lambda: dict(self.entry), committed=head,
                    driver=lambda: b"driver", s_driver=lambda: b"s's driver",
                    env_provenance=lambda path: dict(self.prov),
                    package=lambda: (self.pkg, dict(self.closure), []), load_plans=lambda: self.plans,
                    load_seg=lambda: self.seg,
                    fixed_inputs=lambda: self.fixed_inputs, identity=self.identity, start=lambda: dict(self.start),
                    check_gver=lambda p, s, d: {"status": "PASS",
                                                "classes": {"a stand-in": {"checked": 1, "unequal": 0}}, "first": {}},
                    load_tokenizer=lambda path: sd._CharTok(), make_adapter=make,
                    make_backend=lambda a: T.HashDouble(),
                    harness=lambda a: copy.deepcopy(self.harness), hash_file=sd._hash_file,
                    versions=lambda: {"python": "x", "transformers": "y", "tokenizers": "z"},
                    units=lambda: self.units,
                    printer=self.lines.append, clock=self.clock)
        return BoxEnv(**{**mine, **seams})

    def run(self, command: str, rulings=(), **seams) -> tuple:
        """(the command's exit; its lines), with the driver's paths under this box's folder."""
        self.lines.clear()
        env = self.env(**seams)
        with mock.patch.dict(globals(), self.paths):
            got = _quiet(lambda: run_fixed(env) if command == "fixed" else run_campaign(env, rulings))
        return got[0], list(self.lines)

    def files(self) -> list:
        x = self.root / "x"
        return sorted(p.relative_to(x).as_posix() for p in x.rglob("*") if p.is_file()) if x.exists() else []

    def begin(self, k: int, **start) -> None:
        """Another start of the box."""
        self.start = {"gpu_id_sha256": "a" * 64, "container_start_sha256": f"{k:064x}"[::-1], **start}

    def record(self) -> dict:
        with mock.patch.dict(globals(), self.paths):
            return json.loads(start_paths(self.start)["record"].read_text())


def _raiser(e: BaseException) -> Callable:
    def f(*a, **kw):
        raise e
    return f


def _fixed_checks(tmp: str, c) -> None:
    """``box_prepare``'s refusals and ``fixed``, on the stand-in box."""
    from valence_core.x import fixed, guard, schema
    from valence_core.x import testing as T
    b = _Box(tmp, "fixed")
    n = len(b.fixed_inputs[0])
    with_rec = sum(x is not None for x in b.fixed_inputs[1])
    # every refusal of the preparation, in its order: nothing loads and nothing is written
    bad_prov = dict(b.prov, gpu="another")
    head = b.env().committed

    def headed(rel, v):
        return {"committed": lambda r: v if r == rel else head(r)}
    for what, seams, frag in (
            ("no pod id", {"pod": lambda: None}, "refuses to start without"),
            ("another pod", {"pod": lambda: "another"}, "not the characterized one"),
            ("weights that are not there", {"weights": _raiser(SystemExit("the weights path is not a folder"))},
             "the weights path"),
            ("a driver that is not HEAD's", {"driver": lambda: b"edited"}, "scripts/x_sessions.py is not HEAD's"),
            ("s's driver not HEAD's", {"s_driver": lambda: b"edited"}, "scripts/s_sessions.py is not HEAD's"),
            ("no lock at HEAD", headed(LOCK_REL, None), "LOCK-x.md is not committed"),
            ("a draft of the lock", headed(LOCK_REL, b.lock().replace("v1.0", "v0.1").encode()), "does not say once"),
            ("other weights", {"weights": lambda: dict(b.entry, sha256="0" * 64)}, "aggregate is not the pin"),
            ("another GPU type", {"env_provenance": lambda p: bad_prov}, "the characterization's"),
            ("a closure with a problem", {"package": lambda: (b.pkg, b.closure, ["the closure holds a stand-in"])},
             "the closure holds a stand-in"),
            ("a package that is not HEAD's", headed("valence_core/x/runner.py", b""),
             "1 files the stage runs are not HEAD's bytes, the first valence_core/x/runner.py"),
            *((f"a lock that does not name {k}", headed(LOCK_REL, b.lock(drop=k).encode()), f"does not name {v}")
              for k, v in (
                ("package", "the package"), ("closure", "its closure"), ("driver", DRIVER_REL),
                ("s_driver", S_DRIVER_REL), ("digest", "the fixed reads' digest"))),
            ("plans that do not load", {"load_plans": _raiser(ValueError("x"))}, "the plans of record: ValueError"),
            ("a rendering that does not load", {"load_seg": _raiser(KeyError("x"))},
             "the rendering of record: KeyError"),
            ("a start that cannot be read", {"start": _raiser(SystemExit("the container's start cannot be read"))},
             "cannot be read"),
            ("fixed reads that do not compose", {"fixed_inputs": _raiser(ValueError("x"))},
             "the fixed reads' inputs: ValueError"),
            ("a tokenizer file that is not the manifest's", {"hash_file": lambda p: "0" * 64}, "")):
        rc, out = b.run("fixed", **seams)
        c(f"prepare: {what} is refused before any load", rc == EXIT_REFUSED
          and out[-1].startswith("REFUSED before the fixed reads: ") and frag in out[-1]
          and not b.adapters and b.files() == [], (rc, out[-1:]))
    with mock.patch("valence_core.m.keys.stream_known_answer", lambda: ["another generator"]):
        rc, out = b.run("fixed")
    c("prepare: a keyed stream that fails its known answer is refused", rc == EXIT_REFUSED
      and "fails its known answer" in out[-1] and not b.adapters)
    rc, out = b.run("fixed", start=_raiser(OSError("x")))
    c("prepare: a fault is a STOP, not a refusal", rc == EXIT_STOP
      and out[-1].startswith("STOP in the fixed reads' preparation: OSError") and not b.adapters)
    # the load and the reads
    other = types.SimpleNamespace(provenance=lambda: bad_prov)
    rc, out = b.run("fixed", make_adapter=lambda p: other)
    c("fixed: a loaded model of another provenance is refused before any forward", rc == EXIT_REFUSED
      and out[-1].startswith("REFUSED before any forward") and b.files() == [])
    rc, out = b.run("fixed", make_adapter=_raiser(MemoryError("x")))
    c("fixed: a load that fails is a STOP", rc == EXIT_STOP
      and out[-1].startswith("STOP in the fixed reads' load: MemoryError") and b.files() == [])
    for what, key, place, frag in (
            ("a record outside data/x", "STARTS_DIR", REPO / "data" / "s" / "starts", "only under data/x/"),
            ("lines in the campaign's store", "FIXED_DIR", guard.campaign_roots()[0] / "fixed",
             "writes nothing under the campaign's store")):
        was, b.paths[key] = b.paths[key], place
        rc, out = b.run("fixed", make_adapter=_raiser(MemoryError("x")))           # a mutant of the guard loads none
        b.paths[key] = was
        c(f"fixed: {what} would be refused before any load", rc == EXIT_REFUSED and frag in out[-1], out[-1:])
    for what, seams in (("a read", {"make_backend": lambda a: object()}),
                        ("the harness", {"harness": _raiser(RuntimeError("x"))})):
        rc, out = b.run("fixed", **seams)
        c(f"fixed: a fault in {what} is a STOP that leaves no file", rc == EXIT_STOP
          and out[-1].startswith("STOP in the fixed reads: ") and b.files() == [], (rc, out[-1:]))
    rc, out = b.run("fixed")
    name = "b" * 12
    rec = b.record()
    c("fixed: on the numbers of s's record it passes and writes its three files", rc == 0
      and out[-1].startswith("START END PASS ")
      and b.files() == [f"fixed/{name}.json", f"starts/{name}/harness_outputs.json", f"starts/{name}/start.json"],
      (rc, out[-3:], b.files()))
    blind = json.loads((b.root / "x" / "fixed" / f"{name}.json").read_text())
    shas = {k: _sha(b.head[k]) for k in (DRIVER_REL, S_DRIVER_REL, LOCK_REL)}
    want = [
        f"STAGE fixed: PROPOSAL-x v0.2 §3; pod {sd.CHARACTERIZED_POD}",
        f"WEIGHTS org/model revision r, files_aggregate_sha256 {sd.WEIGHTS_SHA256}: 3 files at {b.entry['path']}, "
        "names and byte counts the committed model manifest's (the re-hash: respawn (i))",
        *(f"DRIVER {k} {shas[k]}: HEAD's bytes" for k in (DRIVER_REL, S_DRIVER_REL)),
        f"{LOCK_REL} {shas[LOCK_REL]}: HEAD's bytes, LOCK-x v1.0; its cap line 10800000 ms",
        f"IDENTIFIER {sd.BACKEND_IDENTIFIER}: s's backend identifier, the pin, before any weights load",
        f"PACKAGE valence_core/x {b.pkg}; its closure, 1 files, {_sha(sd.closure_text(b.closure).encode())}: HEAD's "
        "bytes",
        f"INPUTS 4 plans ({schema.PLANS_SHA256}); the rendering ({schema.IDS_MANIFEST_SHA256})",
        f"START {name}: GPU id sha256 {'a' * 64}",
        f"FIXED {n} reads composed from s's records, {with_rec} with numbers of record",
        f"LOAD 1 ms; the loaded adapter's provenance hashes to {sd.BACKEND_IDENTIFIER}, as before the load",
        f"FIXED READS compared {with_rec} differing 0",
        f"HARNESS outputs {'c' * 64}; earlier starts that passed here: 0, 0 with the same outputs",
        f"START END PASS start.json {_sha((b.root / 'x' / 'starts' / name / 'start.json').read_bytes())}"]
    c("fixed: its lines say what ran, under what, and of its reads two counts", out == want and with_rec < n,
      [x for x, y in zip(out, want) if x != y])
    with mock.patch.dict(globals(), b.paths):
        own = earlier_starts(b.start, "c" * 64)
    c("fixed: a start is none of its own earlier ones", own == [], own)
    rows = [json.loads(x)["numbers"] for x in blind["lines"]]
    shown = "\n".join(out) + (b.root / "x" / "starts" / name / "start.json").read_text()
    c("fixed: no number, pick or name of a read is in its lines or in the start's record", len(rows) == n
      and not any(str(x[k]) in shown for x in rows for k in ("margin", "logprob_S", "logprob_U"))
      and '"pick"' not in shown and "C.zero" not in shown)
    c("fixed: the start's record says what ran and under what", rec["status"] == "PASS" and rec["fixed"]["reads"] == n
      and (rec["fixed"]["compared"], rec["fixed"]["differing"], rec["fixed"]["digest_given_again"])
      == (with_rec, 0, True)
      and rec["pins"]["package_sha256"] == b.pkg and rec["pins"]["lock_sha256"] == _sha(b.head[LOCK_REL])
      and rec["gpu_id_sha256"] == "a" * 64
      and rec["fixed"]["lines_sha256"] == _sha((b.root / "x" / "fixed" / f"{name}.json").read_bytes())
      and rec["earlier_starts"] == []
      and rec["harness"] == {
          "digest": "c" * 64,
          "file_sha256": _sha((b.root / "x" / "starts" / name / "harness_outputs.json").read_bytes())}
      and sorted(rec["hashed_files"]) == ["config.json", "tokenizer.json"], rec)
    before = b.files(), len(b.adapters)
    rc, out = b.run("fixed")
    c("fixed: a start has its fixed reads once", rc == EXIT_REFUSED and "once for each start" in out[-1]
      and (b.files(), len(b.adapters)) == before)
    # other starts
    b.begin(1, gpu_id_sha256="d" * 64)
    rc, _out = b.run("fixed")
    c("fixed: another start that gives the numbers again passes, and its record says whether the GPU is the same",
      rc == 0 and b.record()["earlier_starts"] == [{"start": name, "status": "PASS", "same_gpu": False,
                                                    "same_harness_outputs": True}], b.record()["earlier_starts"])
    b.begin(2)
    b.harness["digest"] = "e" * 64
    rc, out = b.run("fixed")
    c("fixed: equal reads under other harness's outputs than an earlier start's are a STOP", rc == EXIT_STOP
      and out[-1].startswith("START END STOP")
      and f"FIXED READS compared {with_rec} differing 0" in out
      and [x["same_harness_outputs"] for x in b.record()["earlier_starts"]] == [False, False]
      and out[-2].endswith("earlier starts that passed here: 2, 0 with the same outputs"), out[-2:])
    b.harness["digest"] = "c" * 64
    b.begin(4)
    rc, out = b.run("fixed")
    c("fixed: a start that stopped is no reference: the next one that gives the first's outputs again passes",
      rc == 0 and sorted((x["status"], x["same_harness_outputs"]) for x in b.record()["earlier_starts"])
      == [("PASS", True), ("PASS", True), ("STOP", False)]
      and out[-2].endswith("earlier starts that passed here: 2, 2 with the same outputs"),
      (rc, out[-2:], b.record()["earlier_starts"]))
    b.begin(3)
    tok = b.seg.label[b.plans[0]["S"]][0]
    rc, out = b.run("fixed", make_backend=lambda a: T.HashDouble(at={40: (tok, 0.25)}))
    rec = b.record()
    blind = json.loads((b.root / "x" / "fixed" / f"{b.start['container_start_sha256'][:12]}.json").read_text())
    c("fixed: one read that differs is a STOP, its name in the blind file alone", rc == EXIT_STOP and rec["status"]
      == "STOP"
      and (rec["fixed"]["differing"], rec["fixed"]["digest_given_again"]) == (1, False) and blind["differ"]
      == [b.fixed_inputs[0][40]["read"]]
      and not any(blind["differ"][0] in ln for ln in out) and blind["differ"][0] not in json.dumps(rec),
      (rc, out[-2:]))
    real = fixed.run
    for k, what, ch in ((7, "one read that differs beside the digest of record", {"differing": 1}),
                        (8, "another digest beside no read that differs", {"digest": "0" * 64})):
        b.begin(k)
        with mock.patch.object(fixed, "run", lambda *a, ch=ch, **kw: {**real(*a, **kw), **ch}):
            rc, _out = b.run("fixed")
        c(f"fixed: {what} is a STOP", rc == EXIT_STOP and b.record()["fixed"]["digest_given_again"] is False)
    b.begin(9)
    b.adapters.clear()
    with mock.patch.dict(globals(), b.paths):
        at = start_paths(b.start)["record"]
    at.parent.mkdir()
    at.symlink_to(b.root / "nowhere")
    rc, out = b.run("fixed")
    c("fixed: a link at its record's place, to nothing, is refused too", rc == EXIT_REFUSED
      and "once for each start" in out[-1] and not b.adapters, out[-1:])
    c("fixed: the reads are made under x's window on s's identifier", rec["pins"]["backend_identifier"]
      == sd.BACKEND_IDENTIFIER and schema.MAX_WINDOW == 4096)


def _campaign_checks(tmp: str, c) -> None:
    """``campaign`` on the stand-in box: what it asks of the start, its ends, its resumes, and a stage of record."""
    from valence_core.x import render, schema
    from valence_core.x import testing as T
    ruling = "WORKFLOW.md"                          # any committed file: a stand-in for the seat's ruling

    def box(name: str, *, fixed_first: bool = True, cap: int | None = None) -> _Box:
        b = _Box(tmp, name)
        if cap is not None:
            b.head[LOCK_REL] = b.lock(cap=cap).encode()
        if fixed_first:
            b.run("fixed")
            b.adapters.clear()
        return b

    def refused(what: str, b: _Box, frag: str, rulings=(), **seams) -> None:
        was = b.files()
        rc, out = b.run("campaign", rulings, **seams)
        c(f"campaign: {what} is refused before any load", rc == EXIT_REFUSED
          and out[-1].startswith("REFUSED before the campaign: ") and frag in out[-1]
          and not b.adapters and b.files() == was, (rc, out[-1:]))
    b = box("starts", fixed_first=False)
    refused("a start with no fixed reads", b, "fixed comes first")
    b.run("fixed", make_backend=lambda a: T.HashDouble(seed=9))
    b.adapters.clear()
    refused("a start whose fixed reads did not pass", b, "did not pass")
    b.begin(1)
    b.run("fixed")
    b.adapters.clear()
    b.start["gpu_id_sha256"] = "d" * 64
    refused("a record under this start's name with another GPU", b, "not this start's")
    b.start["gpu_id_sha256"] = "a" * 64
    with mock.patch.dict(globals(), b.paths):
        at = start_paths(b.start)["record"]
    good = at.read_text()
    at.write_text(good.replace(START_SCHEMA, "x-start-v0"))
    refused("a record of another schema under this start's name", b, "not this start's")
    at.write_text(good)
    was = b.head[LOCK_REL]
    b.head[LOCK_REL] = was + b"\n"
    refused("a lock changed after the fixed reads", b, "other pins")
    b.head[LOCK_REL] = was
    refused("another pod", b, "not the characterized one", pod=lambda: "another")
    refused("an identity that does not hold", b, "a stand-in's identity",
            identity=_raiser(SystemExit("a stand-in's identity")))
    refused("a ruling before any pause", b, "rulings name no pause", (f"0={ruling}",))
    refused("a ruling that is not HEAD's", b, "not HEAD's committed bytes", (f"0={ruling}",),
            committed=lambda rel: None if rel == ruling else b.env().committed(rel))
    refused("a tokenizer file that is not the manifest's", b, "", hash_file=lambda p: "0" * 64)
    # G-VER (x) before any read
    stop = {"status": "STOP", "classes": {"zone": {"checked": 1, "unequal": 1}}, "first": {"zone": "'Zone W6'"}}
    was = b.files()
    rc, out = b.run("campaign", check_gver=lambda p, s, d: stop)
    c("campaign: a G-VER (x) STOP launches no read and writes nothing", rc == CAMP_EXITS["G-VER-STOP"] == 6
      and out[-1].startswith("CAMPAIGN G-VER-STOP: no read launched")
      and not b.adapters and b.files() == was, (rc, out[-1:]))
    rc, out = b.run("campaign", load_tokenizer=_raiser(OSError("x")))
    c("campaign: a G-VER (x) that cannot run is a STOP", rc == EXIT_STOP
      and out[-1].startswith("STOP in G-VER (x) before any read: OSError") and not b.adapters)
    rc, out = b.run("campaign", make_adapter=lambda p: types.SimpleNamespace(provenance=lambda: dict(b.prov,
        gpu="another")))
    c("campaign: a loaded model of another provenance is refused before any forward", rc == EXIT_REFUSED
      and out[-1].startswith("REFUSED before any forward") and b.files() == was)
    # a whole run
    rc, out = b.run("campaign")
    rep = json.loads(b.paths["CAMPAIGN_REPORT"].read_text())
    c("campaign: COMPLETE, exit 0, its report's sha256 in its last line", rc == 0 and out[-1]
      == f"CAMPAIGN END COMPLETE; its report {_sha(b.paths['CAMPAIGN_REPORT'].read_bytes())}"
      and (rep["end_state"], rep["records"], rep["pauses"]) == ("COMPLETE", 240, []), (rc, out[-1:]))
    recs = [json.loads(x) for p in sorted(b.paths["CAMPAIGN_ROOT"].glob("C*.jsonl"))
            for x in p.read_text().splitlines()]
    shown = "\n".join(out)
    c("campaign: no number, pick or folder of the records is in its lines", len(recs) == 240
      and not any(str(x[k]) in shown for x in recs for k in ("margin", "logprob_S", "logprob_U"))
      and "pick" not in shown and not any(k in shown for k in ("ckpt", "reports", "campaign.json")))
    c("campaign: G-VER (x) ran once, before the load", [i for i, ln in enumerate(out)
                                                        if ln.startswith("G-VER (x) before any read: PASS")] < [i
                                                            for i, ln in enumerate(out) if ln.startswith("LOAD ")]
      and sum(ln.startswith("G-VER (x)") for ln in out) == 1)
    b.adapters.clear()
    refused("a complete campaign's further run", b, "ends in COMPLETE")
    for what, ch in (("of another schema", {"schema": "s-report-v1"}),
                     ("of another identity", {"identity": {**rep["identity"], "pod_id": "other"}})):
        b.paths["CAMPAIGN_REPORT"].write_text(json.dumps({**rep, **ch}))
        refused(f"a report {what}", b, "not this campaign's")
    # a pause, its ruling, a resume on the same start and on a new one
    b = box("paused")
    be = T.HashDouble(at={230: "nan",
                          236: "nan"})          # two reads of the last owner's: none later is on their ids
    rc, out = b.run("campaign", make_backend=lambda a: be)
    rep = json.loads(b.paths["CAMPAIGN_REPORT"].read_text())
    said = "PAUSE 0 at launch index 230: nonfinite on C10.zero"
    c("campaign: PAUSE, exit 3, the pause in a line before the last", rc == 3
      and out[-1].startswith("CAMPAIGN END PAUSE; ") and out[-2] == said
      and [p["kind"] for p in rep["pauses"]] == ["nonfinite"] and rep["records"] == 231, out[-2:])
    rc, out = b.run("campaign", make_backend=lambda a: be)
    c("campaign: with no ruling it stands and says so again, no read made", rc == 3 and out[-2] == said
      and json.loads(b.paths["CAMPAIGN_REPORT"].read_text())["records"] == 231 and be.prefills == 231)
    b.adapters.clear()
    refused("a ruling for a pause that is not in its report", b,
            "rulings name no pause of the campaign's report: [1]", (f"0={ruling}", f"1={ruling}"))
    rc, out = b.run("campaign", (f"0={ruling}",), make_backend=lambda a: be)
    rep = json.loads(b.paths["CAMPAIGN_REPORT"].read_text())
    c("campaign: with its ruling it goes on, to the next pause, and prints that one alone", rc == 3
      and rep["records"] == 237
      and [p["ruling_sha256"] for p in rep["pauses"]] == [_sha((REPO / ruling).read_bytes()), None]
      and [ln for ln in out if ln.startswith("PAUSE ")] == ["PAUSE 1 at launch index 236: nonfinite on C10.zero"],
      out[-3:])
    ev = {"pause_id": 3, "kind": "equal-ids", "launch_index": 900,
          "also_fired": ["fidelity-ceiling", "identity-bound", "fidelity-binomial"],
          "stands_on": {"equal-ids": ["C1", "C0"], "fidelity-ceiling": ["C0"], "identity-bound": ["C0"],
                        "fidelity-binomial": ["C1", "C0"]}, "absdiff": 0.5, "group": {"reads": ["C1|7|2"]},
          "batch": {"first_launch_index": 12, "last_launch_index": 900, "k": 51, "n": 160, "arms": ["C1", "C0"]},
          "tail": True, "ruling_sha256": None}
    c("campaign: a pause's line has its kinds and owners, the difference past C, the tile's counts, and no read's "
      "name", pause_line(ev) == "PAUSE 3 at launch index 900: equal-ids on C1, C0; fidelity-ceiling on C0; "
      "identity-bound on C0; fidelity-binomial on C1, C0; a difference of 0.5 nat; 51 of 160 trials above TAU, "
      "launch indices 12 to 900; the stage's tail", pause_line(ev))
    b.begin(5)
    b.adapters.clear()
    both = (f"0={ruling}", f"1={ruling}")
    refused("a resume on a new start with no fixed reads", b, "fixed comes first", both)
    b.run("fixed")
    rc, out = b.run("campaign", both, make_backend=lambda a: be)
    rep = json.loads(b.paths["CAMPAIGN_REPORT"].read_text())
    c("campaign: a resume on a new start whose fixed reads passed ends the run", rc == 0
      and (rep["end_state"], rep["records"], rep["invocations"]) == ("COMPLETE", 240, 4),
      (rc, out[-1:], rep["invocations"]))
    # another identity, another report, a stop in the run
    b = box("identity")
    b.run("campaign", make_backend=lambda a: T.HashDouble(at={108: "nan"}))
    b.pkg = "2" * 64
    b.head[LOCK_REL] = b.lock().encode()
    b.begin(6)
    b.run("fixed")
    b.adapters.clear()
    refused("a run under another package", b, "another identity")
    b = box("report")
    b.paths["CAMPAIGN_REPORT"].parent.mkdir(parents=True)
    b.paths["CAMPAIGN_REPORT"].write_text(json.dumps({"schema": "another"}))
    refused("a report that is not this campaign's", b, "not this campaign's")
    b = box("dies")
    rc, out = b.run("campaign", make_backend=lambda a: object())
    c("campaign: a fault in the run is a STOP, exit 4, with no report", rc == EXIT_STOP
      and out[-1].startswith("STOP in the campaign: ") and not b.paths["CAMPAIGN_REPORT"].exists(), (rc, out[-1:]))
    # the stage of record: x's own identity, plans and rendering, cut by a small cap
    b = box("record", cap=7)
    of_record = dict(identity=campaign_identity, load_plans=render.load_plans, load_seg=render.load,
                     units=lambda: None,
                     make_backend=lambda a: T.HashDouble(vocab=100_352))
    rc, out = b.run("campaign", **of_record)
    store = b.paths["CAMPAIGN_ROOT"]
    ident = json.loads((store / "identity.json").read_text())
    with mock.patch.dict(globals(), b.paths):
        sha = _sha(start_paths(b.start)["record"].read_bytes())
    inv = [json.loads(x) for x in (store / "invocations.jsonl").read_text().splitlines()]
    c("campaign of record: a cap ends it in CAP, exit 5", rc == 5 and out[-1].startswith("CAMPAIGN END CAP; ")
      and json.loads(b.paths["CAMPAIGN_REPORT"].read_text())["records"] == 7, (rc, out[-2:]))
    c("campaign of record: its identity holds the pins of record and the lock's cap", set(ident)
      == set(schema.IDENTITY_KEYS)
      and (ident["stage"], ident["cap_ms"], ident["fid_sample"], ident["run_order_sha256"], ident["weights_sha256"],
           ident["backend_identifier"], ident["pod_id"])
      == ("campaign", 7, schema.fid_sample_of_record(), schema.run_order_sha256(), sd.WEIGHTS_SHA256,
          sd.BACKEND_IDENTIFIER, sd.CHARACTERIZED_POD))
    c("campaign of record: its invocation names the record of the start it ran on", [x["start_sha256"] for x in inv]
      == [sha] and any(sha in ln for ln in out))
    b.adapters.clear()
    refused("a CAP's further run", b, "ends in CAP", **of_record)
    ctx = {"package_sha256": "1" * 64, "closure_sha256": "2" * 64, "lock_sha256": "3" * 64, "bid": "0" * 16,
           "pod": "pod", "cap_ms": 7}
    c("campaign of record: its identity's keys stand in the schema's order", list(campaign_identity(ctx))
      == list(schema.IDENTITY_KEYS))
    c.raises("campaign of record: an identity that breaks a law is refused",
             lambda: campaign_identity({**ctx, "pod": ""}), schema.SchemaError, "pod_id")
    with mock.patch.object(schema, "IDENTITY_KEYS", schema.IDENTITY_KEYS[::-1]):
        c.raises("campaign of record: keys in another order are a stop", lambda: campaign_identity(ctx),
                 AssertionError, "in order")
    b = box("standin", cap=schema.STANDIN_CAP_MS)
    refused("a lock whose cap is the package's stand-in", b, "the package's stand-in", **of_record)


def cmd_selftest() -> int:
    """The package's self-test and the driver's sections, on one list."""
    from valence_core.x import selftest
    c = selftest._Chk()
    with tempfile.TemporaryDirectory(prefix="x_selftest_") as tmp:
        for name in ("package", "driver", "fixed", "campaign"):
            (Path(tmp) / name).mkdir()
        passed, failed, lines = selftest.run(str(Path(tmp) / "package"))
        for name, section in (("driver", _driver_checks), ("fixed", _fixed_checks), ("campaign", _campaign_checks)):
            try:
                section(str(Path(tmp) / name), c)
            except (Exception, SystemExit) as e:      # noqa: BLE001 -- a section that dies is a failure
                c(f"{name}: its section runs to its end", False, f"{type(e).__name__}: {str(e)[:200]}")
    for ln in [*lines, *c.lines]:
        print(ln)
    ran, bad = passed + failed + c.passed + c.failed, failed + c.failed
    want = selftest.EXPECTED_CHECKS + DRIVER_CHECKS
    if bad or ran != want:
        print(f"SELFTEST: {bad} FAILED of {ran} run; {want} are declared")
        return EXIT_STOP
    print(f"SELFTEST: ALL PASS ({ran} of {want})")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="x_sessions.py")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("command", nargs="?", choices=("hashes", "regress", "fixed", "campaign"))
    ap.add_argument("--ruling", action="append", help="campaign only: PAUSE_ID=PATH, a committed file")
    a = ap.parse_args(argv)
    if a.selftest == (a.command is not None):
        ap.error("one command, or --selftest")
    if a.ruling and a.command != "campaign":
        ap.error("--ruling is campaign's alone")
    if a.selftest:
        return cmd_selftest()
    if a.command == "hashes":
        return cmd_hashes()
    if a.command == "regress":
        return cmd_regress()
    env = production_box_env()
    return run_fixed(env) if a.command == "fixed" else run_campaign(env, a.ruling or ())


if __name__ == "__main__":
    sys.exit(main())
