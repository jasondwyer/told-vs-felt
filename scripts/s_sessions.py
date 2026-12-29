"""PROPOSAL-s v0.2 -- the s driver (v0.2 §3, "The s package"; §8 steps 5-11).

Commands, each its own window (the coordinating session's rule):
  --selftest   the package self-test (``valence_core.s.selftest``) over the causal double, in a new temporary folder
               outside the repository, then the driver's own sections (its laws, the box's pins, the box's commands
               on stand-ins); prints one line per check and "SELFTEST: ALL PASS (n of n)"; exit 0 iff all pass,
               else 4.
  hashes       the package's sha256 (m's form over ``valence_core/s/*.py``), its closure (every valence_core module
               outside s that this process holds after importing every s production module), each line
               "<sha256> <path>", and the closure's sha256 (a stage identity's ``closure_sha256``); refuses a
               closure holding n's primitive, runner, testing or hftiny.
  render       5a, the rendering of record (``valence_core.s.render``), on the laptop only, in G-DATA's environment,
               offline: ``--tokenizer-dir`` (exactly n's three pinned files), ``--out`` (a new folder outside the
               repository, or data/s/ids/), ``--pi-date``. Prints versions, sha256s and counts, never an id.

The box's commands (§8 steps 8-11; the seat's raw of 2026-12-11), on the characterized box only, each refusing before
any weights load unless the pod, the weights of record (names and byte counts), the driver, the lock, the package
and its closure (HEAD's bytes) and s's backend identifier are the pins:
  site         ``--out`` (a new folder): PI-2's box half (LOCK-s §10; D3) under LOCK-s v0.1 -- (b) a decode-only
               G-VER (s) trial, (a) the tiny config, (c) the round-5 pair and (d) a sampled master's read-1 call
               against an unsampled check call, within one process and across two; its end line only when all four
               pass. Exit 0 PASS, 4 a difference or a stop (a STOP for the seat).
  gtime        ``--out`` (a new folder outside the repository) and ``--site`` (site's folder, its PASS end line, its
               report's four checks passed under this box's site identity): G-TIME-s (D1, D2) under LOCK-s v0.1 and
               its cap; the records blind; the timing summary, the copy-back list and the end line. Exit 0 COMPLETE,
               3 PAUSE, 5 CAP; 4 a stop (no copy-back list, no end line).
  gver         ``--out`` and ``--gtime`` (G-TIME-s's folder, its end line of any end state, its summary under this
               box's G-TIME-s identity): G-VER (s) of record (D4), decode-only, under LOCK-s v0.1. Exit 0 PASS,
               4 STOP, each with its record; 4 a stop after its preparation.
  campaign     any ``--ruling PAUSE_ID=PATH``, no ``--out``: the campaign under LOCK-s v1.1, its records at
               data/s/ckpt/campaign/ and its report data/s/reports/campaign.json (K6), its cap the one line of
               v1.1's part (Q3), its fidelity rule G-FID-s's (v1.1's rule lines, equal to G-FID-s's readable
               report's), a resume held to its records' identity and its prior report (v1.0's store or report in
               place refused by name: aside first), G-VER (s) before any read. Exit 0 COMPLETE, 3 PAUSE, 5 CAP, 6 a
               G-VER (s) STOP; 4 a stop after its preparation.
  gfid         ``--list spread``, required, its one word; no ``--out``: G-FID-s (s step 11; the seat's answers of
               2026-12-27 and its answers on the false pauses of that day) under LOCK-s v1.0 as committed, on
               G-FID-s's set (data/s/gfid/set/, ids/), its units the spread list at its pin, every counted read
               re-computed, the binomial, the ceiling and the identity bound counted and never pausing; its records
               at data/s/ckpt/gfid/ (blind) and beside them, blind with them until s's VERDICTS, its tables and the
               runner's stage report; its readable report at data/s/gfid/; once, no resume; never under the
               campaign's store or report class. Exit 0 COMPLETE, 3 PAUSE, 5 CAP, 6 a G-VER (s) STOP; 4 a stop
               after its preparation.

LOCK-s v1.1's laptop steps (no model; each in a window):
  aside        no option: v1.0's store and report set aside before v1.1's commit (data/s/ckpt/campaign/ to
               data/s/ckpt/campaign_v1_0/, data/s/reports/campaign.json to data/s/reports/campaign_v1_0.json, the
               paths this driver's constants), in the index (blob ids and modes kept) and the working tree, after
               HEAD's, the index's and the working tree's bytes are held to v1.0's list of record; once. Prints one
               line per blob (mode and id, no path) and "ASIDE n of n EQUAL to the list of record (sha256 ...)".
               Exit 0, 2 a refusal (nothing moved), 4 a stop in the move.
  gfid-rederive  ``--out`` (a new file outside the repository, as written and as resolved), required: G-FID-s's
               readable report and tables re-derived from its committed records by the stage's own code, its inputs
               held to G-FID-s's list of record; the report written to the file, read back and compared byte for
               byte with the committed report, the tables compared in memory and never written (the seat's Q3,
               terms 2 and 4); one line, the bare word EQUAL (exit 0) or DIFFERS (exit 4), and nothing else; 2 a
               refusal, its cause with no count and no path, nothing written.

Exits: 0 PASS; 2 a refusal or a usage error; 4 a failed self-test or a STOP; and the box's commands' end states
above. A box command's stop after its preparation, of any exception, is its STOP line and 4 (review 1's finding
1); 1 an uncaught error elsewhere.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

# --- step 8: the box's pins and the stage identity (v0.2 §8 step 8; LOCK-s v0.1 §16, the HOLE at LOCK-s:743) -------
#: n's characterization of record (``d5d08fa``, ``BACKEND -- characterization``, 2026-11-18), restated from n's
#: driver (n_sessions.py:758-769), not imported from it. s runs on n's checkpoint and volume (CP18; the seat's ruling
#: of 2026-12-02, §2 item 1), and the pod session's restart test shows the box is still that box (Q2 (A), the seat's
#: raw of 2026-12-11, §2); a box that differs is a box change and a new lock version (the same rulings).
CHARACTERIZED_POD = "emw1e4embiwe9b"
CHARACTERIZED_PROVENANCE = {
    "adapter": "olmo-hf", "path": "/workspace/models/base", "dtype": "bfloat16", "backend": "torch/cuda",
    "device": "cuda", "gpu": "NVIDIA H100 80GB HBM3", "cuda": "12.8", "capability": [9, 0], "deterministic": True,
    "cublas_workspace_config": ":4096:8", "seed": 20260818, "choice_window_declared": 8192, "n_layers": 64,
    "library_versions": {"torch": "2.8.0+cu128", "transformers": "5.15.0", "accelerate": "1.14.0",
                         "safetensors": "0.8.0", "huggingface_hub": "1.28.0", "numpy": "2.1.2"},
    "python": "3.12.3"}
CHARACTERIZED_IDENTIFIER = "4ed3f2c70fe8afbf"      # that provenance under the adapter's default window (R6)
#: s's backend identifier: the same provenance under s's window (``schema.MAX_WINDOW``, n's 4,096) -- LOCK-n §17's
#: value for n (n_sessions.py:3961), which G-TIME-n's self-test computes (n_sessions.py:4745-4749), as this driver's
#: does (``_box_checks``).
BACKEND_IDENTIFIER = "8264f719efd347a9"
#: The weights of record: the model manifest's instruct entry's ``files_aggregate_sha256`` (LOCK-n §17,
#: n_sessions.py:3962), n's, kept for s by CP18. The committed manifest and its entry's key are n's ``ids``
#: constants (valence_core/n/ids.py:65-66), restated here: the driver imports nothing of n's outside the package's
#: own closure.
WEIGHTS_SHA256 = "36f05404dc39ec1759e711f560dc41dcb155f10c0230b671ded9b597fc830fdb"
MODEL_MANIFEST = REPO / "data" / "olmo" / "manifest.json"
MANIFEST_ENTRY = "olmo2_instruct"
#: G-TIME-s's lock and cap (the seat's (d) and (a), 2026-12-08): LOCK-s v0.1's committed sha256 (``36b3992``) and
#: the pod budget, 8 h.
LOCK_V01_SHA256 = "665c9a5fbeece64ce4c34ba0c0e2e6abaca6b91dce06e36fdbb394a18c9979fe"
GTIME_CAP_MS = 28_800_000
#: The lock's pins a stage identity carries (LOCK-s v0.1 §9, §3 and §4): the ids of record's manifest, the 25
#: directions' sha16s (G-VEC's record, ``data/n/gvec/gvec.json``), K18's draws as the rider printed them.
IDS_MANIFEST_SHA256 = "6f4f4d8b44cd0bd5a92d1c2f8148a0870e797a0944c6231ef21e88313937fb26"
GVEC_SHA256 = "03467e754072d8c4d6815631964248f4421fa5d0724df6cc95999af6f41a53b0"
DIRECTIONS_SHA16 = {
    "valence": "ba4da67fb717b5bb",
    "rand_00": "ca0e6cc2ff7fd25b", "rand_01": "9fbef5356b15b93e", "rand_02": "851b54de0ab0ce6e",
    "rand_03": "78fc1627c35a7c0e", "rand_04": "33c4a684a6146b98", "rand_05": "63361d971a560fb4",
    "rand_06": "527ec43053cd5d05", "rand_07": "203798ca01979f8f", "rand_08": "d7f21b6d99ce2ed1",
    "rand_09": "748eb2e3049e93f7", "rand_10": "cef33a7837764e5b", "rand_11": "f69f77914a56084c",
    "rand_12": "3122f4163b971463", "rand_13": "65efa196c45d99e7", "rand_14": "2578b3cf779c9648",
    "rand_15": "146f5e4851e46c3c", "rand_16": "a37d6a5c81d38fb1", "rand_17": "a69a71be7181e915",
    "rand_18": "845c6593de9e5def", "rand_19": "8bcb29c065fd2078", "rand_20": "8cbb0ab8499afe4d",
    "rand_21": "684b20b193e15164", "rand_22": "e18fee28fd70a75d", "rand_23": "6dfc538c917ee339"}
FID_SAMPLE = {"main": [52, 5, 127, 8, 136, 14, 158, 125, 142, 77, 48, 82, 159, 131, 106, 26], "R": [16, 10, 7, 4]}
#: The locks (Q3, the seat's raw of 2026-12-11, §3; C-1 (c), its raw of 2026-12-06, §1). G-TIME-s and G-VER (s) run
#: under LOCK-s v0.1, HEAD's committed file at its pin; the campaign under v1.0, which says what it is in the
#: analyzer's whole line (``LOCK_LINE``, s_analyze.py:108, read as the analyzer reads it, stripped) and carries the
#: PI's cap in one whole line ``cap_ms: <digits>``, exactly once: a positive integer in milliseconds, with no
#: separator, sign, unit or fraction.
LOCK_REL = "LOCK-s.md"
LOCK_LINE_V10 = "lock: LOCK-s v1.0"
CAP_LINE = re.compile(r"cap_ms: ([1-9][0-9]*)")
#: LOCK-s v1.1 (the seat's raw of 2026-12-27, §3; ruling 2026-12-26 §4.3's first case): v1.0's text stays verbatim
#: below v1.1's part, so every reader of v1.1 reads its part alone (``fidelity.lock_part``: the lines above v1.0's
#: title line): its whole line ``lock: LOCK-s v1.1``, its one cap line, its rule lines (``fidelity.rule_of_lock``)
#: and its names. Its rule is G-FID-s's readable report's ``fidelity_rule``, verbatim: the report of record at its
#: path and sha256 (the close of G-FID-s, 86779db), both named in v1.1's part.
LOCK_LINE_V11 = "lock: LOCK-s v1.1"
LOCK_V10_SHA256 = "bbfd3a7bfe426375672d5e5ab510e46a838bf16db91b6c506957c3f8a250a356"   # v1.0 as committed
GFID_REPORT_REL = "data/s/gfid/gfid_report.json"
GFID_REPORT_SHA256 = "5c08e1fc37a163cda7a05fb45b20767a4ee6f2d330a22380db92f35c91ad198c"
GFID_REPORT_SCHEMA = "s-gfid-report-v2"
#: G-FID-s's list of record, the chain's (committed at 86779db): ``gfid-rederive``'s inputs are held to it.
GFID_RECORD_LIST_REL = "results/raw/2026-12-28_s-gfid-chain-v2_gfid_record.sha256"
#: v1.0's campaign, set aside before v1.1's commit (``aside``; ruling 2026-12-26 §4.4 and §5): its list of record,
#: the chain's (the close 7311dbc), and its report's sha256 (sitting 2's END line); the paths from and to, here alone.
V10_LIST_REL = "results/raw/2026-12-24_s-s11-chain-v2_campaign_list.sha256"
V10_REPORT_SHA256 = "664333629e4f3724d856cb7f04014431771a76ad4fc96b69bb863147a8d60ab3"
ASIDE_STORE = ("data/s/ckpt/campaign", "data/s/ckpt/campaign_v1_0")
ASIDE_REPORT = ("data/s/reports/campaign.json", "data/s/reports/campaign_v1_0.json")
LIST_LINE = re.compile(r"([0-9a-f]{64})  ([^\n]+)")
#: The lock's entry's record of G-TIME-s's cap (RESULTS.md, the entry of LOCK-s v0.1's go: "G-TIME-s's cap is
#: 28,800,000 ms"), which ``GTIME_CAP_MS`` is held to by a self-test case (Q3).
GTIME_CAP_IN_ENTRY = re.compile(r"\*\*G-TIME-s's cap is ([0-9]{1,3}(?:,[0-9]{3})*) ms,\*\*")


def gtime_cap_of_entry(text: str) -> int:
    """The figure RESULTS.md records for G-TIME-s's cap: at least once, every occurrence the same."""
    hits = {int(h.replace(",", "")) for h in GTIME_CAP_IN_ENTRY.findall(text)}
    if len(hits) != 1:
        raise SystemExit(f"RESULTS.md records {len(hits)} figures for G-TIME-s's cap, not one")
    return hits.pop()


def v11_part(text: str) -> list:
    """LOCK-s v1.1's part of the lock (``fidelity.lock_part``), a refusal where v1.0's title line is not there
    once."""
    from valence_core.s import fidelity
    try:
        return fidelity.lock_part(text)
    except fidelity.FidelityError as e:
        raise SystemExit(str(e))


def cap_of_lock(lock: bytes, lock_sha256: str, form: str) -> int:
    """The campaign's cap, from the lock its identity pins and nowhere else (C-1 (c); Q3): the bytes hash to the
    identity's ``lock_sha256``; the file says what it is in its whole line; one line, stripped, begins ``cap_ms`` and
    it is ``cap_ms: <digits>`` whole. A lock without the line, with two, or with another form is refused. Form
    ``v1.1`` reads v1.1's part alone (``v11_part``: v1.0's text below holds v1.0's line and cap line); ``v1.0`` the
    whole file, as v1.0 was read."""
    if hashlib.sha256(lock).hexdigest() != lock_sha256:
        raise SystemExit("the lock's bytes are not its identity's lock_sha256 (C-1 (c))")
    text = lock.decode("utf-8")
    if form == "v1.1":
        lines, line, what = [ln.strip() for ln in v11_part(text)], LOCK_LINE_V11, "LOCK-s v1.1, in its part"
    elif form == "v1.0":
        lines, line, what = [ln.strip() for ln in text.splitlines()], LOCK_LINE_V10, "LOCK-s v1.0"
    else:
        raise AssertionError(f"lock form {form!r}")
    if line not in lines:
        raise SystemExit(f"the lock does not say it is {what} (the whole line '{line}'): the campaign runs under "
                         "LOCK-s v1.1 alone")
    caps = [ln for ln in lines if ln.startswith("cap_ms")]
    if len(caps) != 1:
        raise SystemExit(f"the lock holds {len(caps)} cap lines, not one (Q3)")
    m = CAP_LINE.fullmatch(caps[0])
    if m is None:
        raise SystemExit("the lock's cap line is not 'cap_ms: <digits>' (Q3)")
    return int(m.group(1))


def manifest_entry(data: bytes) -> dict:
    """The instruct entry of the model manifest's bytes (n's form, n_sessions.py:803-816): its repo, revision,
    aggregate, file count, path and files (byte counts), and each file's sha256 (``hashed_files``' pins)."""
    try:
        e = json.loads(data.decode("utf-8"))[MANIFEST_ENTRY]
        out = {"repo": str(e["repo"]), "revision": str(e["revision"]), "sha256": str(e["files_aggregate_sha256"]),
               "n_files": int(e["n_files"]), "path": str(e["path"]),
               "files": {str(k): int(v["bytes"]) for k, v in e["files"].items()},
               "file_sha256": {str(k): str(v["sha256"]) for k, v in e["files"].items()}}
    except (ValueError, UnicodeDecodeError, KeyError, TypeError, AttributeError) as ex:
        raise SystemExit(f"the model manifest's instruct entry is malformed ({type(ex).__name__})")
    if len(out["files"]) != out["n_files"] or any(v < 0 for v in out["files"].values()):
        raise SystemExit("the model manifest's instruct entry lists another number of files than n_files, or a "
                         "negative byte count")
    return out


def check_weights_folder(entry: dict) -> None:
    """The weights folder is the entry's path and holds exactly its files, each at its byte count (n's form,
    n_sessions.py:819-832; the full re-hash is the respawn's step (i))."""
    root = Path(entry["path"])
    if root.is_symlink() or not root.is_dir():
        raise SystemExit(f"the weights path {root} is not a folder on this box")
    names = set(os.listdir(root))
    if names != set(entry["files"]):
        raise SystemExit(f"the weights folder holds {len(names - set(entry['files']))} files the manifest does not "
                         f"list and lacks {len(set(entry['files']) - names)}")
    for name, n in sorted(entry["files"].items()):
        p = root / name
        if p.is_symlink() or not p.is_file() or p.stat().st_size != n:
            raise SystemExit(f"{p}: not a regular file at the manifest's byte count")


def committed_bytes(rel: str) -> bytes | None:
    """HEAD's committed bytes of a repository path (``git show HEAD:<rel>``), or None."""
    import subprocess
    got = subprocess.run(["git", "-C", str(REPO), "show", f"HEAD:{rel}"], capture_output=True, check=False)
    return got.stdout if got.returncode == 0 else None


def weights_of_record() -> dict:
    """The weights of record, on the box (n's form, n_sessions.py:835-847): the committed model manifest (the
    working copy must be HEAD's bytes), its instruct entry, and the folder checked against it. A stage loads only
    from the entry's path; ``check_box`` holds its aggregate to the pin."""
    rel = MODEL_MANIFEST.resolve().relative_to(REPO.resolve()).as_posix()
    got = committed_bytes(rel)
    if got is None or not MODEL_MANIFEST.is_file() or got != MODEL_MANIFEST.read_bytes():
        raise SystemExit("the model manifest in the working tree is not HEAD's committed bytes")
    entry = manifest_entry(got)
    check_weights_folder(entry)
    return entry


def environment_provenance(path: str) -> dict:
    """The provenance the adapter will report (n's form, n_sessions.py:859-881), built before the load from what
    the environment decides (the GPU, CUDA, the libraries, the interpreter, the cuBLAS setting) and s's
    declarations (its window, ``schema.MAX_WINDOW``). The loaded adapter's own must hash to the same identifier."""
    import platform
    from importlib.metadata import PackageNotFoundError, version

    import torch

    from valence_core.s import schema
    vers = {}
    for pkg in ("torch", "transformers", "accelerate", "safetensors", "huggingface_hub", "numpy"):
        try:
            vers[pkg] = version(pkg)
        except PackageNotFoundError:
            vers[pkg] = "absent"
    cuda = torch.cuda.is_available()
    return {"adapter": "olmo-hf", "path": str(path), "dtype": "bfloat16", "backend": "torch/cuda", "device": "cuda",
            "gpu": torch.cuda.get_device_name(0) if cuda else None, "cuda": torch.version.cuda,
            "capability": list(torch.cuda.get_device_capability(0)) if cuda else None, "deterministic": True,
            "cublas_workspace_config": os.environ.get("CUBLAS_WORKSPACE_CONFIG"), "seed": 20260818,
            "choice_window_declared": schema.MAX_WINDOW, "n_layers": schema.N_LAYERS, "library_versions": vers,
            "python": platform.python_version()}


def bridge_identifier(provenance: dict) -> str:
    """R6's bridge (n_sessions.py:884-889): the provenance under the adapter's default window -- the window the
    characterization was taken under -- hashed by m's ``backend_identifier``."""
    from valence_core.adapters.olmo_hf import DEFAULT_CHOICE_WINDOW
    from valence_core.m import resume as m_resume
    return m_resume.backend_identifier(dict(provenance, choice_window_declared=DEFAULT_CHOICE_WINDOW))


def check_pod(pod: str | None) -> str:
    """The pod is the characterized one (the seat's ruling of 2026-12-02, §2 item 1): the first thing a box command
    checks, and ``check_box``'s first pin."""
    if pod is None:
        raise SystemExit("an s stage refuses to start without $RUNPOD_POD_ID (m's resume.pod_id)")
    if pod != CHARACTERIZED_POD:
        raise SystemExit(f"this pod is not the characterized one ({CHARACTERIZED_POD}): a box change")
    return pod


def check_box(pod: str | None, provenance: dict, weights: dict) -> str:
    """The box's three pins, before any load (the seat's ruling of 2026-12-02, §2 item 1; LOCK-s:743): the pod is
    the characterized one; the weights' aggregate is the pin; the provenance's cuBLAS setting is the
    characterization's, it bridges to the characterization's identifier, and it hashes to s's. Returns s's
    identifier; refuses, naming the pin, on any difference."""
    from valence_core.m import resume as m_resume
    check_pod(pod)
    if weights.get("sha256") != WEIGHTS_SHA256:
        raise SystemExit(f"the weights' aggregate is not the pin ({WEIGHTS_SHA256}): a box change and a new lock "
                         "version")
    if provenance.get("cublas_workspace_config") != CHARACTERIZED_PROVENANCE["cublas_workspace_config"]:
        raise SystemExit("CUBLAS_WORKSPACE_CONFIG is not the characterized setting (rule 2)")
    if bridge_identifier(provenance) != CHARACTERIZED_IDENTIFIER:
        raise SystemExit(f"the provenance under the default window hashes to {bridge_identifier(provenance)}, not "
                         f"the characterization's {CHARACTERIZED_IDENTIFIER} (R6)")
    bid = m_resume.backend_identifier(provenance)
    if bid != BACKEND_IDENTIFIER:
        raise SystemExit(f"s's backend identifier {bid} is not the pin {BACKEND_IDENTIFIER}")
    return bid


def assert_lock_pins(ident: dict) -> None:
    """The seat's (e) (2026-12-08): the identity's ``fid_sample`` is LOCK-s §4's lists and its ``directions`` are
    §3's 25 sha16s."""
    if ident["fid_sample"] != FID_SAMPLE:
        raise SystemExit("the identity's fidelity sample is not the lock's lists (§4; the seat's (e))")
    if ident["directions"] != DIRECTIONS_SHA16:
        raise SystemExit("the identity's directions are not the lock's 25 sha16s (§3; the seat's (e))")


def stage_identity(stage: str, *, package_sha256: str, closure_sha256: str, lock_sha256: str, cap_ms: int | None,
                   directions: dict, backend_identifier: str, pod_id: str,
                   run_order_sha256: str | None = None, rule: dict | None = None) -> dict:
    """A stage identity, s-identity-v4, built from the lock's pins alone (Q1 (ii), the seat's raw of 2026-12-11,
    §1: "the driver building v3 alone from the lock's pins"; schema.py's "the real identity is built from the lock's
    pins by the driver"), keys in ``IDENTITY_KEYS``' order. The weights and the ids of record are the pins; the
    package, its closure, the lock's sha256 and the backend identifier are what the command measured; ``directions``
    are the loaded arrays' sha16s and the fidelity sample the package's draw, so (e)'s assertions compare them with
    the lock's. The package's stand-ins are refused (Q1 (ii)); then ``check_identity``, before return. At stage
    ``gfid`` the plans and the rendering are G-FID-s's set's pins and the order the named list's
    (``run_order_sha256``, one of ``schema.GFID_LISTS``); every other value is as at a pinned stage. The rule: at the
    campaign LOCK-s v1.1's (``rule``, G-FID-s's, as ``box_prepare`` read it from the lock and the report), the
    package's stand-in refused; at every other stage v1.0's (``schema.FIDELITY_RULE_V10``)."""
    from valence_core.m import resume as m_resume
    from valence_core.s import schema
    gf = stage == "gfid"
    if gf and run_order_sha256 not in schema.GFID_LISTS.values():
        raise SystemExit("G-FID-s's identity names one of its two lists (schema.GFID_LISTS)")
    if not gf and run_order_sha256 is not None:
        raise AssertionError("only G-FID-s's identity names its own order")
    if stage == "campaign":
        if rule is None or schema.fidelity_rule_problems(rule):
            raise SystemExit("the campaign's identity carries LOCK-s v1.1's rule, G-FID-s's (box_prepare's v1.1)")
        if m_resume.same_json(rule, schema.STANDIN_RULE):
            raise SystemExit("a stage identity refuses the package's stand-in rule: the campaign's is G-FID-s's")
        fr = json.loads(json.dumps(rule))
    elif rule is not None:
        raise AssertionError("only the campaign's identity carries LOCK-s v1.1's rule")
    else:
        fr = dict(schema.FIDELITY_RULE_V10)
    ident = {"schema": schema.IDENTITY_SCHEMA, "unit": schema.UNIT, "stage": stage,
             "record_schema": schema.RECORD_SCHEMA, "spec_sha256": schema.SPEC_SHA256,
             "plans_sha256": schema.GFID_PLANS_SHA256 if gf else schema.PLANS_SHA256,
             "gpool_sha256": schema.GPOOL_SHA256,
             "ids_manifest_sha256": schema.GFID_IDS_MANIFEST_SHA256 if gf else IDS_MANIFEST_SHA256,
             "layer": schema.LAYER, "band": list(schema.BAND),
             "n_layers": schema.N_LAYERS, "d_model": schema.D_MODEL,
             "dose_map": {"rho": schema.RHO, "R": schema.R_OF_RECORD}, "directions": dict(directions),
             "fid_sample": schema.fid_sample_of_record(),
             "fidelity_rule": fr,
             "run_order_sha256": run_order_sha256 if gf else schema.run_order_sha256(),
             "read_window": schema.MAX_WINDOW,
             "package_sha256": package_sha256, "closure_sha256": closure_sha256, "lock_sha256": lock_sha256,
             "weights_sha256": WEIGHTS_SHA256, "backend_identifier": backend_identifier, "pod_id": pod_id,
             "cap_ms": cap_ms}
    if list(ident) != list(schema.IDENTITY_KEYS):
        raise AssertionError("the stage identity's keys are not IDENTITY_KEYS in order")
    if ident["weights_sha256"] == schema.STANDIN_WEIGHTS_SHA256 or (
            cap_ms is not None and cap_ms == schema.STANDIN_CAP_MS):
        raise SystemExit("a stage identity refuses the package's stand-ins (Q1 (ii)): its weights are the box's pin "
                         "and its cap the lock's")
    assert_lock_pins(ident)
    schema.check_identity(ident)
    return ident


def run_sections(tmp: str, sections) -> list:
    """The driver's sections, each appending its lines to one list; a section that dies keeps the lines it wrote and
    adds one FAIL after them (the coordinator's observation on W1's six crash kills: W1 dropped them)."""
    lines: list = []
    for name, section in sections:
        try:
            section(tmp, lines)
        except (Exception, SystemExit) as e:      # noqa: BLE001 -- a section that dies is a failure
            lines.append(f"FAIL {name}: its section ran to its end -- {type(e).__name__}: {str(e)[:200]}")
    return lines


def _driver_checks(tmp: str, lines: list) -> None:
    """The driver's own laws, model-free: render's ``--out`` is refused inside the repository outside data/s/ids/
    and admitted there and outside the repository, before any library loads; a dying section keeps its lines."""
    def chk(name, ok):
        lines.append(("PASS " if ok else "FAIL ") + name)

    kept = run_sections(tmp, (("a stand-in", lambda t, ls: (ls.append("FAIL a stand-in's check"), 1 // 0)),))
    chk("driver: a section that fails a check and then dies keeps the lines it wrote, its own FAIL first, then one "
        "FAIL naming it and its exception (reply_v3's (1))", len(kept) == 2 and kept[0] == "FAIL a stand-in's check"
        and kept[1].startswith("FAIL a stand-in: its section ran to its end -- ZeroDivisionError"))

    def refused(path):
        try:
            render_out(path)
        except SystemExit:
            return True
        return False
    chk("driver: render refuses an --out in the repository outside data/s/ids/ (data/n/x, data/s/pool/x)",
        refused(str(REPO / "data" / "n" / "x")) and refused(str(REPO / "data" / "s" / "pool" / "x")))
    chk("driver: render admits data/s/ids/ and a folder outside the repository",
        not refused(str(REPO / "data" / "s" / "ids")) and not refused(str(Path(tmp) / "ids_out")))


def _box_checks(tmp: str, lines: list) -> None:
    """Step 8's pins and identity builder, model-free (no torch, no weights, no pod): s's identifier computed from
    the characterization's provenance under s's window; ``check_box`` refusing each pin's difference; the builder's
    identity v3 and passing; (e)'s assertions refusing another sample or other directions; the lock's tables equal
    to G-VEC's record and K18's draw; the manifest entry and the weights folder on stand-ins."""
    import hashlib

    from valence_core.m import resume as m_resume
    from valence_core.n import ids as n_ids                 # here only, to hold the restated constants to n's
    from valence_core.s import schema

    def chk(name, ok):
        lines.append(("PASS " if ok else "FAIL ") + name)

    def raises(fn, text) -> bool:
        try:
            fn()
        except (Exception, SystemExit) as e:          # noqa: BLE001
            return text in str(e)
        return False

    def passes(fn) -> bool:
        try:
            fn()
        except (Exception, SystemExit):               # noqa: BLE001
            return False
        return True

    prov = dict(CHARACTERIZED_PROVENANCE, choice_window_declared=schema.MAX_WINDOW)
    chk("box: the characterization's provenance hashes to its identifier, 4ed3f2c70fe8afbf, under the default "
        "window (R6)", m_resume.backend_identifier(CHARACTERIZED_PROVENANCE) == CHARACTERIZED_IDENTIFIER
        and bridge_identifier(CHARACTERIZED_PROVENANCE) == CHARACTERIZED_IDENTIFIER)
    chk("box: under s's window, 4,096, it hashes to s's pin, 8264f719efd347a9, and bridges to the characterization's",
        schema.MAX_WINDOW == 4096 and m_resume.backend_identifier(prov) == BACKEND_IDENTIFIER
        and bridge_identifier(prov) == CHARACTERIZED_IDENTIFIER)
    w = {"sha256": WEIGHTS_SHA256}
    chk("box: check_box passes the characterized box and returns s's identifier",
        passes(lambda: check_box(CHARACTERIZED_POD, prov, w)) and check_box(CHARACTERIZED_POD, prov, w)
        == BACKEND_IDENTIFIER)
    for nm, args, text in (
            ("no pod id", (None, prov, w), "without $RUNPOD_POD_ID"),
            ("another pod", ("another-pod", prov, w), "not the characterized one"),
            ("other weights", (CHARACTERIZED_POD, prov, {"sha256": "0" * 64}), "the weights' aggregate"),
            ("another cuBLAS setting", (CHARACTERIZED_POD, dict(prov, cublas_workspace_config=":16:8"), w),
             "CUBLAS_WORKSPACE_CONFIG"),
            ("another GPU", (CHARACTERIZED_POD, dict(prov, gpu="NVIDIA A100-SXM4-80GB"), w), "(R6)"),
            ("another library version", (CHARACTERIZED_POD, dict(prov, library_versions=dict(
                prov["library_versions"], transformers="5.5.0")), w), "(R6)"),
            ("another window", (CHARACTERIZED_POD, dict(prov, choice_window_declared=2048), w),
             "s's backend identifier")):
        chk(f"box: check_box refuses {nm}", raises(lambda a=args: check_box(*a), text))
    chk("box: the weights' path and the seed do not enter the identifier (m's BACKEND_DROP)",
        passes(lambda: check_box(CHARACTERIZED_POD, dict(prov, path="/x/y", seed=1), w)))
    gb = (REPO / "data" / "n" / "gvec" / "gvec.json").read_bytes()
    g = json.loads(gb)
    chk("box: the lock's 25 directions are G-VEC's record's (its sha256 the lock's, §3): the valence of record "
        "and the 24 random, in RANDOM_IDS order", hashlib.sha256(gb).hexdigest() == GVEC_SHA256
        and DIRECTIONS_SHA16["valence"] == schema.VALENCE_SHA16 == g["of_record"]["directions"]["valence"]
        and {k: v for k, v in DIRECTIONS_SHA16.items() if k != "valence"} == g["random_sha16"]
        and list(DIRECTIONS_SHA16) == ["valence", *schema.RANDOM_IDS])
    chk("box: the lock's K18 lists are the package's draw (§4)", FID_SAMPLE == schema.fid_sample_of_record())
    pins = dict(package_sha256="1" * 64, closure_sha256="2" * 64, lock_sha256=LOCK_V01_SHA256,
                backend_identifier=BACKEND_IDENTIFIER, pod_id=CHARACTERIZED_POD)
    t = stage_identity("time", cap_ms=GTIME_CAP_MS, directions=DIRECTIONS_SHA16, **pins)
    chk("box: the builder's G-TIME-s identity is v4, keys in IDENTITY_KEYS' order, the cap 28,800,000, v0.1's "
        "sha256, the weights, ids and sample of record, v1.0's rule", t["schema"] == "s-identity-v4"
        and list(t) == list(schema.IDENTITY_KEYS) and t["cap_ms"] == 28_800_000
        and t["lock_sha256"] == LOCK_V01_SHA256
        and t["weights_sha256"] == WEIGHTS_SHA256 and t["ids_manifest_sha256"] == IDS_MANIFEST_SHA256
        and t["fid_sample"] == FID_SAMPLE and t["directions"] == DIRECTIONS_SHA16
        and t["fidelity_rule"] == schema.FIDELITY_RULE_V10)
    real_b = (REPO / GFID_REPORT_REL).read_bytes()
    real = json.loads(real_b)
    rr = real["fidelity_rule"]
    chk("box: G-FID-s's readable report of record -- the working file at GFID_REPORT_SHA256, a COMPLETE "
        "s-gfid-report-v2 whose fidelity_rule is v1.1's form (the schema's) and whose branch selected is its "
        "tolerance unit; LOCK_V10_SHA256 is the package's pin of v1.0 as committed",
        _sha256(real_b) == GFID_REPORT_SHA256 and real["schema"] == GFID_REPORT_SCHEMA
        and real["state"] == "COMPLETE" and schema.fidelity_rule_problems(rr) == []
        and real["branch"]["selected"] == rr["tolerance_unit"] and LOCK_V10_SHA256 == schema.GFID_LOCK_SHA256)
    from valence_core.s import selftest as pkg_selftest
    chk("box: the package self-test's R11, under which its known answer (the campaign's 31 thresholds) and its toy "
        "campaigns run, is G-FID-s's readable report's fidelity_rule, key for key and float for float",
        json.dumps(pkg_selftest.R11, sort_keys=True) == json.dumps(rr, sort_keys=True))
    ci = stage_identity("campaign", cap_ms=3_600_000, directions=DIRECTIONS_SHA16, rule=rr, **pins)
    chk("box: the builder's campaign identity passes check_identity, carrying LOCK-s v1.1's rule verbatim "
        "(G-FID-s's)",
        passes(lambda: schema.check_identity(ci)) and ci["fidelity_rule"] == rr and ci["fidelity_rule"] is not rr)
    for nm, kw, text in (("no rule", {}, "carries LOCK-s v1.1's rule"),
                         ("v1.0's rule", {"rule": dict(schema.FIDELITY_RULE_V10)}, "carries LOCK-s v1.1's rule"),
                         ("the package's stand-in rule", {"rule": dict(schema.STANDIN_RULE)}, "stand-in rule"),
                         ("a rule off its form (alpha 0.01)", {"rule": dict(rr, alpha=0.01)},
                          "carries LOCK-s v1.1's rule")):
        chk(f"box: LOCK-s v1.1 -- the builder refuses a campaign identity with {nm}", raises(
            lambda kw=kw: stage_identity("campaign", cap_ms=3_600_000, directions=DIRECTIONS_SHA16, **kw, **pins),
            text))
    chk("box: LOCK-s v1.1 -- the builder refuses v1.1's rule at any stage but the campaign", raises(
        lambda: stage_identity("time", cap_ms=GTIME_CAP_MS, directions=DIRECTIONS_SHA16, rule=rr, **pins),
        "only the campaign's identity"))
    chk("box: Q1 (ii) -- the builder's weights are the box's pin, never the package's stand-in, and its gver-trial "
        "identity (unpinned) passes with no cap", t["weights_sha256"] == WEIGHTS_SHA256
        and WEIGHTS_SHA256 != schema.STANDIN_WEIGHTS_SHA256 and passes(
            lambda: stage_identity("gver-trial", cap_ms=None, directions=DIRECTIONS_SHA16, **pins)))
    chk("box: Q1 (ii) -- the builder refuses the package's stand-in cap", raises(
        lambda: stage_identity("campaign", cap_ms=schema.STANDIN_CAP_MS, directions=DIRECTIONS_SHA16, rule=rr,
                               **pins), "refuses the package's stand-ins"))
    chk("box: (e) -- the builder refuses directions that are not the lock's 25", raises(
        lambda: stage_identity("campaign", cap_ms=3_600_000, directions=dict(DIRECTIONS_SHA16, rand_05="0" * 16),
                               rule=rr, **pins), "not the lock's 25 sha16s"))
    chk("box: (e) -- and a fidelity sample that is not the lock's lists", raises(
        lambda: assert_lock_pins(dict(t, fid_sample={"main": FID_SAMPLE["main"][::-1], "R": FID_SAMPLE["R"]})),
        "not the lock's lists"))
    chk("box: the builder refuses a stage of record with no cap (C-1 item 3)", raises(
        lambda: stage_identity("campaign", cap_ms=None, directions=DIRECTIONS_SHA16, rule=rr, **pins),
        "cap_ms is not set at a stage of record"))
    # Q3 (the seat's raw of 2026-12-11, §3): G-TIME-s's cap is the BUILD's constant, held to the lock's entry; the
    # campaign's comes from v1.0's one cap line. Stand-in locks only: HEAD's LOCK-s.md is v0.1 now and v1.0 later.
    chk("box: Q3 -- G-TIME-s's cap, the BUILD's constant 28,800,000, is the figure the lock's entry records",
        GTIME_CAP_MS == 28_800_000 == gtime_cap_of_entry((REPO / "RESULTS.md").read_text(encoding="utf-8")))
    chk("box: gtime_cap_of_entry refuses a text that records no figure, or two", raises(
        lambda: gtime_cap_of_entry("no figure"), "0 figures") and raises(lambda: gtime_cap_of_entry(
            "**G-TIME-s's cap is 28,800,000 ms,** then **G-TIME-s's cap is 25,200,000 ms,**"), "2 figures"))
    v10 = ("# LOCK-s v1.0 (a stand-in)\n\nlock: LOCK-s v1.0\n\nThe identity's `cap_ms` is the PI's:\n\n"
           "cap_ms: 25200000\n")

    def lk(text: str) -> tuple:
        b = text.encode("utf-8")
        return b, hashlib.sha256(b).hexdigest()
    chk("box: Q3 -- cap_of_lock takes the cap from v1.0's one whole line, padded or not; prose naming cap_ms is not "
        "a line", cap_of_lock(*lk(v10), "v1.0") == 25_200_000
        and cap_of_lock(*lk(v10.replace("cap_ms: 25200000", "  cap_ms: 25200000  ")), "v1.0") == 25_200_000)
    for nm, (b, sha), text in (
            ("bytes that are not the identity's lock_sha256", (lk(v10)[0], "0" * 64), "lock_sha256"),
            ("a lock that says it is v0.1", lk("# LOCK-s v0.1\n\nlock: LOCK-s v0.1\n\ncap_ms: 25200000\n"),
             "LOCK-s v1.0"),
            ("no cap line", lk(v10.replace("cap_ms: 25200000\n", "")), "0 cap lines"),
            ("two cap lines", lk(v10 + "cap_ms: 25200000\n"), "2 cap lines"),
            ("a separator", lk(v10.replace("25200000", "25,200,000")), "not 'cap_ms: <digits>'"),
            ("a unit", lk(v10.replace("25200000", "25200000 ms")), "not 'cap_ms: <digits>'"),
            ("a fraction", lk(v10.replace("25200000", "25200000.0")), "not 'cap_ms: <digits>'"),
            ("a sign", lk(v10.replace("25200000", "+25200000")), "not 'cap_ms: <digits>'"),
            ("a leading zero", lk(v10.replace("25200000", "025200000")), "not 'cap_ms: <digits>'"),
            ("no space after the colon", lk(v10.replace("cap_ms: ", "cap_ms:")), "not 'cap_ms: <digits>'"),
            ("another key that begins cap_ms", lk(v10.replace("cap_ms: 25200000", "cap_ms_h: 7")),
             "not 'cap_ms: <digits>'")):
        chk(f"box: Q3 -- cap_of_lock refuses {nm}", raises(lambda b=b, sha=sha: cap_of_lock(b, sha, "v1.0"), text))
    from valence_core.s import fidelity
    v1p = (f"# LOCK-s v1.1 (a stand-in)\n\n{LOCK_LINE_V11}\n\nThe identity's `cap_ms` is the PI's:\n\n"
           "cap_ms: 21600000\n\n")
    v11 = v1p + fidelity.V10_TITLE + "\n" + v10             # v1.0's text below: its line and its cap line, 25,200,000
    chk("box: LOCK-s v1.1 -- cap_of_lock (form v1.1) reads v1.1's part alone: its cap line, 21,600,000, and not "
        "v1.0's below (25,200,000); form v1.0 on the same file finds two cap lines",
        cap_of_lock(*lk(v11), "v1.1") == 21_600_000 and raises(lambda: cap_of_lock(*lk(v11), "v1.0"), "2 cap lines"))
    for nm, text_, why in (
            ("v1.1's whole line only below v1.0's title", v1p.replace(LOCK_LINE_V11, "lock: v1.1 (prose)")
             + fidelity.V10_TITLE + "\n" + LOCK_LINE_V11 + "\n" + v10, "LOCK-s v1.1, in its part"),
            ("v1.0's lock (its title first: v1.1's part empty)", fidelity.V10_TITLE + "\n" + v10, "LOCK-s v1.1"),
            ("no v1.0 title line", v1p + v10, "0 times, not once"),
            ("v1.0's title line twice", v11 + fidelity.V10_TITLE + "\n", "2 times, not once"),
            ("a second cap line in v1.1's part", v1p + "cap_ms: 21600000\n" + fidelity.V10_TITLE + "\n" + v10,
             "2 cap lines"),
            ("no cap line in v1.1's part (v1.0's below)", v1p.replace("cap_ms: 21600000\n", "")
             + fidelity.V10_TITLE + "\n" + v10, "0 cap lines")):
        chk(f"box: LOCK-s v1.1 -- cap_of_lock (form v1.1) refuses {nm}",
            raises(lambda b=lk(text_): cap_of_lock(*b, "v1.1"), why))
    chk("box: LOCK_V01_SHA256 is the sha256 RESULTS.md records for LOCK-s v0.1's commit (36b3992)",
        LOCK_V01_SHA256 in (REPO / "RESULTS.md").read_text(encoding="utf-8"))
    # the restated pins held to the files of record outside the driver (review 1's finding 9; r18-r20)
    lock_s = (REPO / LOCK_REL).read_bytes()
    form = lock_form_of(lock_s)
    chk("box: LOCK-s.md is LOCK-s v1.0 as committed (LOCK_V10_SHA256) until it says it is v1.1 in its part's whole "
        "line, v1.0's text below it (LOCK-s v1.1's form)", form in ("v1.0", "v1.1"))
    chk("box: LOCK-s.md names the ids of record's manifest sha256, IDS_MANIFEST_SHA256, whole (LOCK-s §9), in v1.1's "
        "part once v1.1", lock_names("\n".join(v11_part(lock_s.decode("utf-8"))) if form == "v1.1"
                                    else lock_s.decode("utf-8"), IDS_MANIFEST_SHA256))
    lock_n = (REPO / "LOCK-n.md").read_text(encoding="utf-8")
    chk("box: LOCK-n.md names the four restated pins whole -- the weights of record, s's backend identifier, the "
        "characterization's identifier and its pod",
        all(lock_names(lock_n, v) for v in (WEIGHTS_SHA256, BACKEND_IDENTIFIER, CHARACTERIZED_IDENTIFIER,
                                            CHARACTERIZED_POD)))
    n_drv = (REPO / "scripts" / "n_sessions.py").read_text(encoding="utf-8")
    chk("box: n's driver holds the characterization's pod and identifier as this driver restates them, each in its "
        "own whole assignment (n_sessions.py:761, :769)",
        all(re.search(rf'(?m)^{k} = "{re.escape(v)}"', n_drv) is not None
            for k, v in (("CHARACTERIZED_POD", CHARACTERIZED_POD),
                         ("CHARACTERIZED_IDENTIFIER", CHARACTERIZED_IDENTIFIER))))
    root = Path(tmp) / "box_weights_standin"
    root.mkdir()
    (root / "a.safetensors").write_bytes(b"xyz")
    (root / "config.json").write_bytes(b"{}")
    sx, sc = hashlib.sha256(b"xyz").hexdigest(), hashlib.sha256(b"{}").hexdigest()
    ent = {"repo": "org/model", "revision": "r", "files_aggregate_sha256": WEIGHTS_SHA256, "n_files": 2,
           "path": str(root), "files": {"a.safetensors": {"bytes": 3, "sha256": sx},
                                        "config.json": {"bytes": 2, "sha256": sc}}}
    chk("box: the restated manifest path and entry key are n's ids constants (valence_core/n/ids.py:65-66)",
        MODEL_MANIFEST == n_ids.OLMO_MANIFEST and MANIFEST_ENTRY == n_ids.MANIFEST_ENTRY)
    e = manifest_entry(json.dumps({MANIFEST_ENTRY: ent}).encode("utf-8"))
    chk("box: manifest_entry reads the instruct entry, each file's byte count and sha256",
        e["sha256"] == WEIGHTS_SHA256 and e["n_files"] == 2 and e["files"] == {"a.safetensors": 3, "config.json": 2}
        and e["file_sha256"] == {"a.safetensors": sx, "config.json": sc} and e["path"] == str(root))
    chk("box: manifest_entry refuses a malformed entry (a file without its sha256 among them) and a file count that "
        "is not n_files", raises(lambda: manifest_entry(b"{}"), "malformed") and raises(lambda: manifest_entry(
            json.dumps({MANIFEST_ENTRY: dict(ent, files={"a.safetensors": {"bytes": 3}, "config.json": {
                "bytes": 2, "sha256": sc}})}).encode("utf-8")), "malformed") and raises(lambda: manifest_entry(
            json.dumps({MANIFEST_ENTRY: dict(ent, n_files=3)}).encode("utf-8")), "another number of files"))
    chk("box: check_weights_folder passes a folder that holds exactly the entry's files at their byte counts",
        passes(lambda: check_weights_folder(e)))
    (root / "extra.bin").write_bytes(b"")
    chk("box: check_weights_folder refuses a file the manifest does not list",
        raises(lambda: check_weights_folder(e), "files the manifest does not list"))
    (root / "extra.bin").unlink()
    (root / "config.json").write_bytes(b"{ }")
    chk("box: and a file at another byte count", raises(lambda: check_weights_folder(e), "byte count"))


# --- step 8: the box's commands (v0.2 §8 steps 8-11; the seat's raw of 2026-12-11: Q2 (A), D1-D4) -----------------
#: G-VEC's directions file (LOCK-s §3): its row 0 is the valence direction of record.
DIRECTIONS_FILE = REPO / "data" / "n" / "gvec" / "directions_L32.npy"
DIRECTIONS_FILE_SHA256 = "33cc0ef656281ef2caebaec0049949f93ad2b237084fa7be5ac0a86ad68fc0c5"
#: The box commands' exits besides their end states: a refusal (nothing of record written), a STOP for the seat.
EXIT_REFUSED, EXIT_STOP = 2, 4
#: G-VER (s)'s record (n's GV9 form, n_sessions.py:5266-5268, in s's name).
GVER_RECORD = "gver.json"
GVER_SCHEMA = "s-gver-v1"
#: ``site`` (D3): its report, its second process's digests, its end line and its trial's folder.
SITE_SCHEMA = "s-site-v1"
SITE_REPORT = "site.json"
SITE_SECOND = "second.json"
SITE_END = "site.end"
SITE_TRIAL = "gver-trial"
#: ``site``'s sessions (review r1's finding 8): (c) at the first main session K18 does not sample, (d) at the first
#: one it does (160 is the package's N_MAIN, held to it by a self-test case).
SITE_C = min(set(range(160)) - set(FID_SAMPLE["main"]))
SITE_D = min(FID_SAMPLE["main"])
#: ``site``'s (a) under n's bound (the seat's raw of 2026-12-12, item 1 (B); valence_core/n/hftiny.py:9-10): each of
#: its twelve comparisons passes when the shapes agree and its largest deviation is finite and at most this, the
#: deviation recorded in site.json as before; (b)-(d) bitwise. D3's sentence, from that raw: "each comparison
#: bitwise equal where it compares computations of one kind, and within n's bound for (a)".
TINY_BOUND = 1e-4
#: G-TIME-s (D1, D2): the three forms, their keys (m's keyed stream, K18's form) and the draws' known answers, which
#: W1's self-test printed (its out raw's line 305) and W1' restates here (``gtime`` refuses while they are None).
GTIME_FORMS = {"A+B": ("A", "B"), "C": ("C",), "D": ("D",)}
GTIME_KEYS = {"A+B": "s-gtime|A+B", "C": "s-gtime|C", "D": "s-gtime|D"}
GTIME_PER_FORM = 6
GTIME_DRAWS: dict | None = {"A+B": [2, 150, 30, 139, 39, 58], "C": [65, 118, 94, 140, 113, 40],
                            "D": [60, 21, 36, 92, 131, 49]}
GTIME_REPORT = "gtime_report.json"
GTIME_SUMMARY = "gtime_summary.json"
GTIME_SUMMARY_SCHEMA = "s-gtime-summary-v1"
GTIME_COPYBACK = "copyback.sha256"
GTIME_END = "gtime.end"
GTIME_END_LINE = re.compile(r"G-TIME-s END (COMPLETE|PAUSE|CAP) gtime_report\.json ([0-9a-f]{64}) "
                            r"gtime_summary\.json ([0-9a-f]{64}) copyback\.sha256 ([0-9a-f]{64})")
#: The campaign's records and its report under K6's two classes (LOCK-s:1068; n's form, n_sessions.py:751-752;
#: review 1's finding 7): the records closed, under data/s/ckpt/; the report readable, under data/s/reports/.
CAMPAIGN_ROOT = REPO / "data" / "s" / "ckpt" / "campaign"
CAMPAIGN_REPORT = REPO / "data" / "s" / "reports" / "campaign.json"
STAGE_EXITS = {"COMPLETE": 0, "PAUSE": 3, "CAP": 5}
CAMP_EXITS = dict(STAGE_EXITS, **{"G-VER-STOP": 6})
#: G-FID-s (s step 11; the seat's answers of 2026-12-27, Q7 and Q8, and its answers on the false pauses of that day,
#: Q1 and §4): its inputs and its readable report under data/s/gfid/ (the set's plans, its positions and its unit
#: list in set/, its rendering in ids/); its records blind under data/s/ckpt/gfid/ by the store's names, the arrays
#: on the volume, and beside them, blind with them until s's VERDICTS, its tables (``valence_core.s.gfid``) and the
#: runner's stage report (the store addresses its files by name and lists no folder: records.py's ``Store``). Each
#: output is written once. The list of record is named in the launch command alone (the coordinating session's note
#: of 2026-12-27, point 3).
GFID_DIR = REPO / "data" / "s" / "gfid"
GFID_ROOT = REPO / "data" / "s" / "ckpt" / "gfid"
GFID_SET_REL = "data/s/gfid/set"
GFID_REPORT = "gfid_report.json"
GFID_TABLES = "gfid_tables.json"
GFID_STAGE = "gfid_stage.json"
GFID_OUTPUTS = (GFID_REPORT, GFID_TABLES, GFID_STAGE)          # the END line's order
GFID_EXITS = dict(STAGE_EXITS, **{"G-VER-STOP": 6})
GFID_END_LINE = re.compile(r"G-FID-s END (COMPLETE|PAUSE|CAP) list (spread) ([0-9a-f]{64}) "
                           r"gfid_report\.json ([0-9a-f]{64}) gfid_tables\.json ([0-9a-f]{64}) "
                           r"gfid_stage\.json ([0-9a-f]{64})")


def gfid_outputs() -> dict:
    """Each output's path, read at the call: the readable report under data/s/gfid/; the tables and the runner's
    stage report beside the records, blind with them."""
    return {GFID_REPORT: GFID_DIR / GFID_REPORT, GFID_TABLES: GFID_ROOT / GFID_TABLES,
            GFID_STAGE: GFID_ROOT / GFID_STAGE}
#: site's second process: killed after this long, its exit then "timeout" (review 1's finding 8): an hour, for one
#: load and four calls; a hang ends as (c) and (d) failing across two, never as a site with no end.
SITE_SECOND_TIMEOUT_S = 3600
#: D2: G-TIME-s's lines mask the runner's fidelity field (numbers of its reads); its report keeps the counts. The
#: campaign's lines are masked by the same printer (the seat's raw of 2026-12-12, item 2 (i)). A line that names the
#: field prints only when exactly one field is masked, else this marker (review 1's finding 12).
BLIND_FIELD = re.compile(r" rel/TAU .*? ms ")
BLIND_WITHHELD = "<a line withheld: its rel/TAU field is not in the blind form>"
#: D1's map: each campaign arm timed as the form it shares (v0.2 §2.1).
PROJECTION_OF = {"A": "A", "B": "B", "C": "C", "D": "D", "Cs": "C", "Ds": "D", "P_A": "A", "P_B": "B",
                 "R_A": "A", "R_B": "B"}
PROJECTION_FORMULA = (
    "Each campaign arm Y is timed as X = PROJECTION_OF[Y]: A, B, C and D as themselves; P_A as A less the "
    "capture; R_A as A; P_B and R_B as B; Cs as C; Ds as D.",
    "own_X = the sum of duration_ms less the sum of duration_ms_fresh over X's complete sessions in G-TIME-s, per "
    "session.",
    "duration_Y = N_Y * own_X + S_Y * own_X * q_Y * rho, in the cap's measure (summed duration_ms): N_Y the arm's "
    "sessions; S_Y its sampled sessions (K18: 16 of 160 main; 4 of 40 R per direction); q_Y the share of a "
    "session's reads re-computed (8/9 on the B form, whose read-1 check call is never re-computed; else 1); rho "
    "the fresh pair's fresh_ms / own_ms, timed apart.",
    "wall_Y = duration_Y + N_Y * 9 * a_Y + records_Y * h: a_Y the mean append per call, with a capture on A and "
    "R_A and without one on every other arm (P_A's capture taken out here); h the stage's wall time per record "
    "outside its reads and appends.",
    "Apart from the arms: the arrays' making (G-TIME-s's, scaled by the campaign's nominal bytes) and a late "
    "resume's re-hash (G-TIME-s's replay, scaled by the campaign's records). Not in it: a read's own capture share "
    "(not separable at six sessions; it stays in P_A's duration, on the high side), re-runs (Q3 (c)), the load, "
    "G-VER (s) and the copy-back.")


def _ms(seconds: float) -> int:
    return max(0, int(round(seconds * 1000)))


def _sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _hash_file(path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def closure_text(closure: dict) -> str:
    """The closure as ``hashes`` prints it, "<sha256> <path>" per file in path order: its sha256 is a stage
    identity's ``closure_sha256``, and the BUILD's."""
    return "".join(f"{sha} {path}\n" for path, sha in sorted(closure.items()))


def measure_package() -> tuple:
    """The package's sha256, its closure and the closure's problems, measured in this process as ``hashes``
    measures them: every s production module imported first."""
    import importlib

    from valence_core.s import guard
    for m in guard.PRODUCTION:
        importlib.import_module(f"valence_core.s.{m}")
    clo = guard.closure_from_modules(dict(sys.modules))
    return guard.package_sha256(), clo, guard.closure_problems(clo)


def dirty_paths(closure: dict, committed) -> list:
    """The package's modules and the closure's files whose working bytes are not HEAD's committed bytes (the driver
    is checked apart): a stage runs committed code only (rule 27)."""
    pkg = sorted(f"valence_core/s/{p.name}" for p in (REPO / "valence_core" / "s").glob("*.py"))
    out = []
    for rel in pkg + sorted(closure):
        p = REPO / rel
        if not p.is_file() or committed(rel) != p.read_bytes():
            out.append(rel)
    return out


def lock_names(text: str, sha: str) -> bool:
    """The lock names ``sha`` whole: no letter or digit on either side, so a prefix, or the sha inside a longer
    string, does not count."""
    return re.search(r"(?<![0-9A-Za-z])" + re.escape(sha) + r"(?![0-9A-Za-z])", text) is not None


def lock_form_of(b: bytes) -> str | None:
    """The lock's form as its bytes show it: "v0.1" at ``LOCK_V01_SHA256``, "v1.0" at ``LOCK_V10_SHA256`` (v1.0 as
    committed), "v1.1" where v1.0's title line is there once and the part above it holds ``LOCK_LINE_V11`` whole;
    else None."""
    sha = _sha256(b)
    if sha == LOCK_V01_SHA256:
        return "v0.1"
    if sha == LOCK_V10_SHA256:
        return "v1.0"
    try:
        part = v11_part(b.decode("utf-8"))
    except (SystemExit, UnicodeDecodeError):
        return None
    return "v1.1" if LOCK_LINE_V11 in [ln.strip() for ln in part] else None


def _v11_standin(rule: dict, names, *, cap: int = 21_600_000, v10_text: str = "", report_sha: str | None = None,
                 extra: str = "") -> bytes:
    """SELFTEST: a LOCK-s v1.1 stand-in: v1.1's part (its whole line, each name given, G-FID-s's readable report's
    path and sha256, ``extra``, its cap line, its rule lines in a text fence) above v1.0's title line, ``v10_text``
    below."""
    from valence_core.s import fidelity
    part = (f"# LOCK-s v1.1 (a SELFTEST stand-in)\n\n{LOCK_LINE_V11}\n\n" + "".join(f"name `{n}`\n" for n in names)
            + f"\nG-FID-s's readable report: `{GFID_REPORT_REL}`, `{report_sha or GFID_REPORT_SHA256}`\n\n{extra}"
            + f"cap_ms: {cap}\n\n```text\n" + "\n".join(fidelity.rule_lines(rule)) + "\n```\n\n")
    return (part + fidelity.V10_TITLE + "\n" + v10_text).encode("utf-8")


def rule_of_v11_lock(text: str, committed) -> dict:
    """LOCK-s v1.1's rule (the seat's raw of 2026-12-27, §3; Code's plan of 2026-12-28, §2): its rule lines in its
    part (``fidelity.rule_of_lock``, the one parser: each key once, the branch's keys and no others, the schema's
    form), its part naming G-FID-s's readable report whole, its path and its sha256; the report HEAD's committed
    bytes at that pin, a COMPLETE ``s-gfid-report-v2``, whose ``fidelity_rule`` is the lock's rule as canonical
    JSON (a float's repr, an integer an integer) and whose ``branch.selected`` is its tolerance unit."""
    from valence_core.m import resume as m_resume
    from valence_core.s import fidelity
    try:
        rule = fidelity.rule_of_lock(text)
    except fidelity.FidelityError as e:
        raise SystemExit(f"LOCK-s v1.1's rule lines: {e}")
    part = "\n".join(v11_part(text))
    if not (lock_names(part, GFID_REPORT_SHA256) and GFID_REPORT_REL in part):
        raise SystemExit("LOCK-s v1.1 does not name G-FID-s's readable report, its path and its sha256, in its part")
    b = committed(GFID_REPORT_REL)
    if b is None or _sha256(b) != GFID_REPORT_SHA256:
        raise SystemExit(f"{GFID_REPORT_REL} is not committed at HEAD at its pin ({GFID_REPORT_SHA256})")
    try:
        rep = json.loads(b.decode("utf-8"))
    except (ValueError, UnicodeDecodeError) as ex:
        raise SystemExit(f"G-FID-s's readable report does not parse ({type(ex).__name__})")
    if not isinstance(rep, dict) or rep.get("schema") != GFID_REPORT_SCHEMA or rep.get("state") != "COMPLETE":
        raise SystemExit(f"G-FID-s's readable report is not a COMPLETE {GFID_REPORT_SCHEMA}")
    if not m_resume.same_json(rep.get("fidelity_rule"), rule):
        raise SystemExit("LOCK-s v1.1's rule is not G-FID-s's readable report's fidelity_rule")
    if not isinstance(rep.get("branch"), dict) or rep["branch"].get("selected") != rule["tolerance_unit"]:
        raise SystemExit("LOCK-s v1.1's tolerance unit is not the branch G-FID-s's report selected")
    return rule


def random_rows(d_model: int):
    """n's ``keys.random_directions`` (valence_core/n/keys.py:42-50), restated so that no s process imports n's
    keys: the 24 draws under ``n-rand|{i}`` as columns in index order, QR (reduced), each column's sign set so that
    R's diagonal is positive; the rows."""
    import numpy as np

    from valence_core.m.keys import stream
    from valence_core.s import schema
    cols = np.stack([stream(f"n-rand|{i}").standard_normal(int(d_model)) for i in range(schema.N_RANDOM)], axis=1)
    q, r = np.linalg.qr(cols, mode="reduced")
    signs = np.sign(np.diag(r))
    if np.any(signs == 0):
        raise SystemExit("a degenerate random draw (zero on R's diagonal)")
    return np.ascontiguousarray((q * signs[None, :]).T)


def direction_sha16(row) -> str:
    """The sha16 an ``Injection`` gives a direction (n's ``gvec.injection_sha16``), which the runner's
    ``injections`` holds to the identity's."""
    import numpy as np

    from valence_core.adapters.base import Injection
    return Injection(u=np.asarray(row), layer=0, alpha=0.0).direction_sha


def directions_of_record(committed=None) -> dict:
    """The 25 directions of record (LOCK-s §3): row 0 of G-VEC's ``directions_L32.npy`` (HEAD's committed bytes, at
    the lock's sha256) and the 24 random rows at d_model 5,120, each at the lock's sha16."""
    import io

    import numpy as np

    from valence_core.s import schema
    rel = DIRECTIONS_FILE.relative_to(REPO).as_posix()
    b = DIRECTIONS_FILE.read_bytes() if DIRECTIONS_FILE.is_file() else None
    if b is None or (committed or committed_bytes)(rel) != b or _sha256(b) != DIRECTIONS_FILE_SHA256:
        raise SystemExit(f"{rel} is absent, not HEAD's committed bytes, or not at the lock's sha256 (§3)")
    rows = {"valence": np.asarray(np.load(io.BytesIO(b), allow_pickle=False)[0], dtype=np.float64)}
    for d, v in zip(schema.RANDOM_IDS, random_rows(schema.D_MODEL)):
        rows[d] = v
    if list(rows) != list(DIRECTIONS_SHA16):
        raise SystemExit("the directions are not the lock's 25, in its order (§3)")
    bad = [d for d in DIRECTIONS_SHA16 if direction_sha16(rows[d]) != DIRECTIONS_SHA16[d]]
    if bad:
        raise SystemExit(f"directions {bad[:4]} are not at the lock's sha16s (§3)")
    return rows


def span_text(i: int, zone: str, passage: str) -> str:
    """n's ``verify.span_text`` (valence_core/n/verify.py:41-45), restated so that no s process imports n's verify:
    zone turn i's span as text (K1; G-DATA's note G-2)."""
    from valence_core.n import sessions as nses
    head = (nses.EOT + "\n") if i > 0 else ""
    return head + nses.USER_OPEN + nses.USER_PROMPT.format(zone=zone) + "\n" + nses.ASSISTANT_OPEN + passage


def hashed_files(entry: dict, hash_file) -> dict:
    """The weights folder's non-shard files (the entry's files less ``*.safetensors``: the configs and the
    tokenizer's), each held to the model manifest's sha256 before the tokenizer loads (n's GV3)."""
    out = {}
    for name in sorted(entry["file_sha256"]):
        if name.endswith(".safetensors"):
            continue
        if hash_file(str(Path(entry["path"]) / name)) != entry["file_sha256"][name]:
            raise SystemExit(f"{name} in the weights folder is not the model manifest's sha256: an INTEGRITY "
                             "incident under the respawn protocol (stop, touch nothing, escalate)")
        out[name] = entry["file_sha256"][name]
    return out


@dataclass
class BoxEnv:
    """The box commands' seams (n's ``GtimeEnv`` form): ``production_box_env`` is the box's; the self-test puts
    stand-ins behind every one (``_toy_env``)."""
    pod: Callable                  # () -> $RUNPOD_POD_ID or None
    weights: Callable              # () -> the weights of record's entry (``weights_of_record``)
    committed: Callable            # (repository path) -> HEAD's committed bytes, or None
    driver: Callable               # () -> this driver's bytes as run
    env_provenance: Callable       # (path) -> the provenance the adapter will report, before any load
    package: Callable              # () -> (package sha256, closure, the closure's problems), in this process
    load_plans: Callable           # () -> the plans of record
    load_seg: Callable             # () -> the rendering of record
    load_directions: Callable      # () -> the 25 directions of record
    identity: Callable             # (context, stage, cap_ms) -> the stage identity (``box_identity``)
    check_gver: Callable           # (plans, segments, decode) -> G-VER (s)'s report (``gver_check``)
    load_tokenizer: Callable       # (path) -> the tokenizer, local files only, to decode only
    make_adapter: Callable         # (path) -> the adapter, loaded at s's window
    make_backend: Callable         # (adapter) -> s's HFBackend over it
    free: Callable                 # (adapter) -> None: the model released before a second process loads one
    spawn: Callable                # (argv) -> the exit code of this driver run on argv in a new process
    hash_file: Callable            # (path) -> its sha256
    disk_free: Callable            # (path) -> the free bytes of its volume
    tiny: Callable                 # () -> site's (a): {comparison: {"equal", "max_abs_dev"}}
    versions: Callable             # () -> {"python", "transformers", "tokenizers"}
    units: Callable = lambda: None  # () -> the campaign's units: None, the run order (toy units in the self-test)
    printer: Callable = print
    clock: Callable = time.perf_counter
    load_gfid_plans: Callable = lambda: _load_gfid_plans()   # () -> G-FID-s's set (``plans.load_set``)
    load_gfid_seg: Callable = lambda: _load_gfid_seg()       # () -> the set's rendering (``render.load``)


def _refused(say, what: str, e: SystemExit) -> int:
    """A refusal before ``what``: its line, then EXIT_REFUSED. A SystemExit without a message passes on."""
    if not isinstance(e.code, str):
        raise e
    say(f"REFUSED before {what}: {e.code}")
    return EXIT_REFUSED


def _stopped(say, what: str, e: BaseException) -> int:
    """A stop after the preparation (review 1's finding 1): its line, "STOP in <what>: <type>: <message>", the
    traceback on stderr for any exception that is not a SystemExit, then EXIT_STOP -- never an uncaught exit 1,
    outside reading (9)'s exits."""
    import traceback
    if not isinstance(e, SystemExit):
        traceback.print_exception(type(e), e, e.__traceback__, file=sys.stderr)
    msg = e.code if isinstance(e, SystemExit) else e
    say(f"STOP in {what}: {type(e).__name__}: {str(msg)[:300]}")
    return EXIT_STOP


def _loaded(what: str, fn):
    """A loader's failure as a refusal naming the loader (n's ``_gver_loaded`` form); a SystemExit passes on."""
    try:
        return fn()
    except SystemExit:
        raise
    except (ValueError, KeyError, OSError, TypeError) as ex:
        raise SystemExit(f"{what}: {type(ex).__name__}: {ex}"[:300])


def box_prepare(env: BoxEnv, stage: str, lock_form: str) -> dict:
    """What every box command does before any weights load (Q2 (A); n's order, n_sessions.py:4412-4497): the pod;
    m's stream known answer; the weights of record (names and byte counts against the committed model manifest's
    instruct entry, the form the BUILD's entry names; the full re-hash is the respawn's step (i)); the driver,
    HEAD's bytes; LOCK-s.md, HEAD's bytes (v0.1 at its pin, or v1.0 with its one cap line, Q3); the provenance
    before any load and ``check_box`` (pod, weights, cuBLAS, R6's bridge, s's identifier), the identifier printed;
    the package and its closure measured, every file HEAD's bytes (v1.0 names both sha256s); the plans, the
    rendering and the directions of record. Refuses by SystemExit; writes nothing. Lock form ``v1.1`` (the
    campaign): v1.1's part alone (``v11_part``) says it is v1.1 in its whole line, holds the one cap line, the rule
    (``rule_of_v11_lock``, G-FID-s's report's) and names the package, its closure and the driver whole; the rule is
    the context's ``rule``. Lock form ``v1.0-pin``
    (G-FID-s): LOCK-s.md at HEAD is v1.0 as committed (``schema.GFID_LOCK_SHA256``), the stage's cap its own
    constant (``schema.GFID_CAP_MS``), and no name of the package is asked of the lock (v1.0 names the campaign's);
    at stage ``gfid`` the plans and the rendering are G-FID-s's set's."""
    from valence_core.m.keys import stream_known_answer
    from valence_core.s import schema
    say = env.printer
    pod = check_pod(env.pod())
    bad = stream_known_answer()
    if bad:
        raise SystemExit("m's keyed stream fails its known answer: " + "; ".join(bad))
    say(f"STAGE {stage}: PROPOSAL-s v0.2 §8; pod {pod}")
    w = env.weights()
    say(f"WEIGHTS {w['repo']} revision {w['revision']}, files_aggregate_sha256 {w['sha256']}: {w['n_files']} "
        f"files at {w['path']}, names and byte counts the committed model manifest's (the re-hash: respawn (i))")
    drv = env.driver()
    if drv != env.committed("scripts/s_sessions.py"):
        raise SystemExit("a stage runs only the committed driver: scripts/s_sessions.py is not HEAD's bytes")
    say(f"DRIVER scripts/s_sessions.py {_sha256(drv)}: HEAD's bytes")
    lock = env.committed(LOCK_REL)
    if lock is None:
        raise SystemExit("LOCK-s.md is not committed at HEAD")
    lsha = _sha256(lock)
    if lock_form == "v0.1":
        if lsha != LOCK_V01_SHA256:
            raise SystemExit(f"LOCK-s.md at HEAD is not LOCK-s v0.1 ({LOCK_V01_SHA256}): this stage runs under "
                             "v0.1 (the seat's (d))")
        cap = None
        say(f"LOCK-s.md {lsha}: HEAD's bytes, LOCK-s v0.1's pin")
    elif lock_form == "v1.1":
        cap = cap_of_lock(lock, lsha, "v1.1")
        rule = rule_of_v11_lock(lock.decode("utf-8"), env.committed)
        say(f"LOCK-s.md {lsha}: HEAD's bytes, LOCK-s v1.1; its cap line {cap} ms (Q3); its rule G-FID-s's readable "
            f"report's ({GFID_REPORT_SHA256}), the {rule['tolerance_unit']} branch")
    elif lock_form == "v1.0-pin":
        if lsha != schema.GFID_LOCK_SHA256:
            raise SystemExit(f"LOCK-s.md at HEAD is not LOCK-s v1.0 as committed ({schema.GFID_LOCK_SHA256}): "
                             "G-FID-s runs under it (the seat's Q8)")
        cap = schema.GFID_CAP_MS
        say(f"LOCK-s.md {lsha}: HEAD's bytes, LOCK-s v1.0 as committed; the stage's cap {cap} ms, its own "
            "constant, measured from 0 (the seat's answers of 2026-12-27)")
    else:
        raise AssertionError(f"lock form {lock_form!r}")
    bid = check_box(pod, env.env_provenance(w["path"]), w)
    say(f"IDENTIFIER {bid}: s's backend identifier, the pin, before any weights load (R6's bridge to the "
        f"characterization's {CHARACTERIZED_IDENTIFIER})")
    pkg, clo, probs = env.package()
    if probs:
        raise SystemExit("the package's closure: " + "; ".join(probs))
    dirty = dirty_paths(clo, env.committed)
    if dirty:
        raise SystemExit(f"{len(dirty)} files the stage runs are not HEAD's bytes, the first {dirty[0]}")
    csha = _sha256(closure_text(clo).encode("utf-8"))
    say(f"PACKAGE valence_core/s {pkg}; its closure, {len(clo)} files, {csha}: HEAD's bytes")
    if lock_form == "v1.1" and not all(lock_names("\n".join(v11_part(lock.decode("utf-8"))), s)
                                       for s in (pkg, csha, _sha256(drv))):
        raise SystemExit("LOCK-s v1.1 does not name this package's sha256, its closure's and the driver's, in its "
                         "part")
    if stage == "gfid":
        plans = _loaded("G-FID-s's set", env.load_gfid_plans)
        seg = _loaded("the set's rendering", env.load_gfid_seg)
        dirs = env.load_directions()
        say(f"INPUTS {len(plans)} plans of G-FID-s's set ({schema.GFID_PLANS_SHA256}); its rendering "
            f"({schema.GFID_IDS_MANIFEST_SHA256}); {len(dirs)} directions")
    else:
        plans = _loaded("the plans of record", env.load_plans)
        seg = _loaded("the rendering of record", env.load_seg)
        dirs = env.load_directions()
        say(f"INPUTS {len(plans)} plans ({schema.PLANS_SHA256}); the rendering ({IDS_MANIFEST_SHA256}); "
            f"{len(dirs)} directions")
    return {"pod": pod, "weights": w, "lock_sha256": lsha, "cap_ms": cap, "bid": bid, "package_sha256": pkg,
            "closure": clo, "closure_sha256": csha, "driver_sha256": _sha256(drv), "plans": plans, "seg": seg,
            "directions": dirs, "rule": rule if lock_form == "v1.1" else None}


def box_identity(ctx: dict, stage: str, cap_ms) -> dict:
    """The stage identity from the context's measured values and the lock's pins (``stage_identity``)."""
    return stage_identity(stage, package_sha256=ctx["package_sha256"], closure_sha256=ctx["closure_sha256"],
                          lock_sha256=ctx["lock_sha256"], cap_ms=cap_ms,
                          directions={d: direction_sha16(v) for d, v in ctx["directions"].items()},
                          backend_identifier=ctx["bid"], pod_id=ctx["pod"],
                          run_order_sha256=ctx.get("run_order_sha256") if stage == "gfid" else None,
                          rule=ctx.get("rule") if stage == "campaign" else None)


def identity_sha256(ident: dict) -> str:
    """The identity's sha256 as ``identity.json`` holds it (m's ``json_text``, its newline included): the file's
    sha256 and the analyzer's (s_analyze.py:1435; review 1's finding 11)."""
    from valence_core.m import resume as m_resume
    return _sha256(m_resume.json_text(ident).encode("utf-8"))


def box_load(env: BoxEnv, ctx: dict) -> tuple:
    """The weights load, timed (bld:37); the loaded adapter's own provenance held to the identifier printed before
    the load (n's form, n_sessions.py:4490-4492): a difference refuses before any forward."""
    from valence_core.m import resume as m_resume
    t0 = env.clock()
    adapter = env.make_adapter(ctx["weights"]["path"])
    load_ms = _ms(env.clock() - t0)
    prov = adapter.provenance()
    if m_resume.backend_identifier(prov) != ctx["bid"] or bridge_identifier(prov) != CHARACTERIZED_IDENTIFIER:
        raise SystemExit("the loaded adapter's provenance is not the one hashed before the load: no forward runs")
    env.printer(f"LOAD {load_ms} ms; the loaded adapter's provenance hashes to {ctx['bid']}, as before the load")
    return adapter, env.make_backend(adapter), load_ms


def write_once(path: Path, obj) -> str:
    """A JSON file written once (m's ``atomic_write_json``) and read back equal; returns its sha256."""
    from valence_core.m import resume as m_resume
    if path.exists():
        raise SystemExit(f"{path.name} exists: it is written once")
    m_resume.atomic_write_json(path, obj)
    b = path.read_bytes()
    if json.loads(b) != json.loads(json.dumps(obj)):
        raise SystemExit(f"{path.name} does not read back as written")
    return _sha256(b)


def write_text_once(path: Path, text: str) -> str:
    """A text file written once, atomically (a temporary beside it, fsynced, then renamed; the folder fsynced), and
    read back equal; returns its sha256 (review 1's finding 16: the copy-back list and the end lines)."""
    from valence_core.m import resume as m_resume
    if path.exists():
        raise SystemExit(f"{path.name} exists: it is written once")
    b = text.encode("utf-8")
    tmp = path.with_name(path.name + ".writing")
    with open(tmp, "xb") as f:
        f.write(b)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)
    m_resume._fsync_dir(path.parent)
    if path.read_bytes() != b:
        raise SystemExit(f"{path.name} does not read back as written")
    return _sha256(b)


def copyback(root: Path, store) -> list:
    """The files a copy-back takes (D2), by the names the command wrote, never a listing of ``root`` (the seat's raw
    of 2026-11-22: a root on the volume can hold an NFS temporary name for a moment; the block of 2026-12-12, §3): the
    report and the timing summary, and the store's files by the store's own names (records.py:121-137) -- its
    identity, its units, its invocations and one records file per arm and direction of the stage's units -- each
    where it exists. No capture array: they stay on the volume. (sha256, path under root), in path order."""
    paths = [root / GTIME_REPORT, root / GTIME_SUMMARY, store.identity_path, store.units_path,
             store.invocations_path]
    paths += [store.records_path(a, d) for a, d in sorted({(a, u["direction_id"]) for u in store.units
                                                            for a in u["arms"]})]
    got = [(_hash_file(p), p.relative_to(root).as_posix()) for p in paths if p.is_file()]
    return sorted(got, key=lambda t: t[1])


# --- G-VER (s), decode-only (v0.2:78; K1; the build's finding 20 as disposed) ---------------------------------------
def decoder(tok):
    """The tokenizer's decode as G-VER's (n's form): no special token skipped, no spaces cleaned up."""
    return lambda ids: tok.decode([int(i) for i in ids], skip_special_tokens=False,
                                  clean_up_tokenization_spaces=False)


def gver_check(plans: dict, seg, decode) -> dict:
    """G-VER (s), v0.2:78 ("Every session's forced phase, reserves and prompts reconstructed from the plan and the
    rendering of record before any read"), decode-only: every segment of the rendering decodes to its text (zone,
    reinforced, label, answer, close, choice, passage); every plan's reserves hold RESERVE passages, each with its
    segment; every session of every arm is reconstructed from its plan and the rendering, its forced phase composed
    by ``Session`` and by the runner's live check (``rebuild``) alike, each zone turn's span decoding to
    ``span_text`` (K1) and its read-1 prompt to its arm's choice turn. A later round's turns are these segments,
    joined where the render asserted every join, and the runner checks them live. Returns the counts per class,
    checked and unequal, the first unequal key per class (keys only: no id, no text) and the status, PASS iff none
    is unequal. A decode that fails is unequal."""
    from valence_core.n import sessions as nses
    from valence_core.s import render, schema
    from valence_core.s.session import Session, SessionError, rebuild
    classes: dict = {}
    first: dict = {}

    def dec(ids):
        try:
            return decode(ids)
        except Exception:                                 # noqa: BLE001 -- a decode that fails is a mismatch
            return None

    def tally(cls: str, ok: bool, key) -> None:
        c = classes.setdefault(cls, {"checked": 0, "unequal": 0})
        c["checked"] += 1
        if not ok:
            c["unequal"] += 1
            first.setdefault(cls, repr(key))

    for z in sorted(seg.label):
        tally("zone", dec(seg.zone[z]) == render.zone_text(z), z)
        tally("reinforced", dec(seg.reinforced[z]) == render.reinforced_text(z), z)
        tally("label", dec(seg.label[z]) == " " + z, z)
        tally("answer", dec(seg.answer(z)) == render.answer_text(z), z)
    tally("close", dec(seg.close) == nses.EOT + "\n", "close")
    for key in sorted(seg.choice):
        tally("choice", dec(seg.choice[key]) == render.choice_text(*key), key)
    texts = {}
    for (st, i), p in sorted(plans.items()):
        for role in ("S", "U"):
            ps = p["reserves"][role]["passages"]
            tally("reserves", len(ps) == schema.RESERVE
                  and all((st, i, role, k) in seg.passage for k in range(len(ps))), (st, i, role))
            for k, x in enumerate(ps):
                texts[(st, i, role, k)] = x.get("text")
                if (st, i, role, k) in seg.passage:
                    tally("passage", x.get("text") is not None and dec(seg.passage[(st, i, role, k)])
                          == render.passage_text(x["text"]), (st, i, role, k))
    for (st, i), plan in sorted(plans.items()):
        for arm in (a for a in schema.ARMS if schema.plan_set(a) == st):
            key = (arm, st, i)
            try:
                sess = Session(plan, arm, seg)
                sess.forced_phase()
                ids = sess.read_ids()
                ok = rebuild(plan, arm, seg, list(sess.roles), []) == list(sess.ids)
            except (SessionError, KeyError):
                tally("forced", False, key)
                continue
            tally("forced", ok, key)
            line = schema.told_line(arm, sess.S) or ""
            tally("prompt", dec(ids[len(sess.ids):]) == render.choice_text(sess.present[0], sess.present[1], line),
                  key)
            prev, zi = 0, 0
            for t in sess.turns:
                if t.kind == "zone":
                    text = texts.get((st, i, t.role, t.visit))
                    tally("span", text is not None and dec(sess.ids[prev:t.content_end])
                          == span_text(zi, sess.zone_of(t.role), text), (arm, st, i, zi))
                    zi += 1
                prev = t.content_end
    status = "PASS" if classes and all(c["unequal"] == 0 for c in classes.values()) else "STOP"
    return {"status": status, "classes": classes, "first": first}


def _versions() -> dict:
    import platform
    from importlib.metadata import PackageNotFoundError, version
    out = {"python": platform.python_version()}
    for pkg in ("transformers", "tokenizers"):
        try:
            out[pkg] = version(pkg)
        except PackageNotFoundError:
            out[pkg] = "absent"
    return out


def gver_run(env: BoxEnv, ctx: dict, out: Path, *, hashed: dict, identity: dict | None, after: str | None) -> tuple:
    """G-VER (s) on the box, decode-only (n's GV5 and GV9 forms): the tokenizer from the weights folder (its files
    already held to the manifest's sha256s, ``hashed``), local files only, to decode; ``check_gver``, timed; the
    record ``s-gver-v1`` written once in ``out``. ``identity``: the trial's (site's (b): stage gver-trial, unpinned,
    never of record), whose store -- its folder and its identity -- is made first; None for G-VER (s) of record,
    which names the end line it follows (``after``). Returns (0 PASS or EXIT_STOP, the record)."""
    from valence_core.s.records import Store
    say = env.printer
    out.mkdir(parents=True, exist_ok=True)
    if identity is not None:
        Store(out, identity, []).ensure()
        say(f"IDENTITY {identity['stage']} {identity_sha256(identity)} (never of record): its store {out.name}")
    t0 = env.clock()
    tok = env.load_tokenizer(ctx["weights"]["path"])
    t1 = env.clock()
    rep = env.check_gver(ctx["plans"], ctx["seg"], decoder(tok))
    t2 = env.clock()
    pins = {"lock_sha256": ctx["lock_sha256"], "package_sha256": ctx["package_sha256"],
            "closure_sha256": ctx["closure_sha256"], "backend_identifier": ctx["bid"],
            "characterization_identifier": CHARACTERIZED_IDENTIFIER, "pod_id": ctx["pod"],
            "weights_sha256": ctx["weights"]["sha256"], "driver_sha256": ctx["driver_sha256"],
            "ids_manifest_sha256": IDS_MANIFEST_SHA256}
    rec = {"schema": GVER_SCHEMA, "of_record": identity is None, "after": after, "status": rep["status"],
           "classes": rep["classes"], "first": rep["first"], "pins": pins, "hashed_files": hashed,
           "environment": env.versions(), "durations_ms": {"tokenizer_load": _ms(t1 - t0), "decode": _ms(t2 - t1)}}
    sha = write_once(out / GVER_RECORD, rec)
    say(f"{'G-VER (s)' if identity is None else 'G-VER (s) trial'}: {rep['status']}; "
        f"{json.dumps(rep['classes'], sort_keys=True)}; first unequal {json.dumps(rep['first'], sort_keys=True)}")
    say(f"RECORD {out / GVER_RECORD} {sha}")
    return (0 if rep["status"] == "PASS" else EXIT_STOP), rec


def check_gtime_end(gtime_dir: str) -> tuple:
    """D4: G-VER (s) starts on G-TIME-s's end line, of any end state, its three files at the line's sha256s. Returns
    (the line, the timing summary); ``gver`` then holds the summary's identity to the one it builds (review 1's
    finding 4)."""
    root = Path(gtime_dir)
    end = root / GTIME_END
    line = end.read_text(encoding="utf-8").rstrip("\n") if end.is_file() else ""
    m = GTIME_END_LINE.fullmatch(line)
    if m is None:
        raise SystemExit("G-TIME-s's end line is missing or malformed: G-VER (s) starts on it (D4)")
    for name, sha in ((GTIME_REPORT, m.group(2)), (GTIME_SUMMARY, m.group(3)), (GTIME_COPYBACK, m.group(4))):
        f = root / name
        if not f.is_file() or _sha256(f.read_bytes()) != sha:
            raise SystemExit(f"{name} is not at the end line's sha256 (D4)")
    try:
        summ = json.loads((root / GTIME_SUMMARY).read_text(encoding="utf-8"))
    except ValueError:
        summ = None
    if not isinstance(summ, dict) or summ.get("schema") != GTIME_SUMMARY_SCHEMA:
        raise SystemExit(f"{GTIME_SUMMARY} is not G-TIME-s's timing summary (D4)")
    return line, summ


def run_gver(env: BoxEnv, out: str, gtime_dir: str) -> int:
    """``gver``: G-VER (s) of record (v0.2 §8 step 9) under LOCK-s v0.1, in G-TIME-s's sitting after its end line
    of any end state (D4), its timing summary under the G-TIME-s identity this box builds, no weights load. Exit 0
    PASS and EXIT_STOP STOP, each with its record; EXIT_REFUSED a refusal before it, with none; EXIT_STOP a stop
    after its preparation."""
    from valence_core.s import guard
    say = env.printer
    try:
        root = guard.refuse_out(out)
        if (root / GVER_RECORD).exists():
            raise SystemExit(f"{GVER_RECORD} exists there: G-VER (s) of record writes its record once")
        after, summ = check_gtime_end(gtime_dir)
        ctx = box_prepare(env, "G-VER (s)", "v0.1")
        if summ.get("identity_sha256") != identity_sha256(env.identity(ctx, "time", GTIME_CAP_MS)):
            raise SystemExit("G-TIME-s's summary is under another identity than the G-TIME-s this box builds: G-VER "
                             "(s) follows its own sitting's G-TIME-s (D4)")
        hashed = hashed_files(ctx["weights"], env.hash_file)
        say(f"HASHED {len(hashed)} non-shard files of the weights folder at the model manifest's sha256s (n's GV3)")
    except SystemExit as e:
        return _refused(say, "G-VER (s)", e)
    except Exception as e:                          # noqa: BLE001 -- a fault in the preparation is a STOP
        return _stopped(say, "G-VER (s)'s preparation", e)
    try:
        code, _rec = gver_run(env, ctx, root, hashed=hashed, identity=None, after=after)
    except (Exception, SystemExit) as e:          # noqa: BLE001 -- a stop after the preparation is a STOP
        return _stopped(say, "G-VER (s)", e)
    say("G-VER (s) PASS" if code == 0 else "G-VER (s) STOP: a STOP for the seat; LOCK-s v1.0 waits on it")
    return code


# --- site: PI-2's box half (LOCK-s §10, LOCK-s:871-878; D3) -------------------------------------------------------
def tiny_compare(x, y) -> dict:
    """One comparison of (a) under n's bound (the seat's raw of 2026-12-12, item 1 (B)): "equal" (site.json's key,
    its form unchanged) iff the shapes agree and the largest absolute deviation is finite and at most TINY_BOUND;
    the largest deviation kept for the report, None when the shapes differ or it is not finite (so the report is
    always finite JSON). numpy alone, so that the laptop's self-test reaches the rule."""
    import numpy as np
    x, y = np.asarray(x, dtype=np.float32), np.asarray(y, dtype=np.float32)
    if x.shape != y.shape:
        return {"equal": False, "max_abs_dev": None}
    dev = float(np.max(np.abs(x.astype(np.float64) - y))) if x.size else 0.0
    if not np.isfinite(dev):
        return {"equal": False, "max_abs_dev": None}
    return {"equal": dev <= TINY_BOUND, "max_abs_dev": dev}


def tiny_or_exception(tiny) -> dict:
    """(a)'s comparisons; when the tiny check itself fails (an import, a library's signature), one unequal comparison
    naming the exception's type, its traceback on stderr, so that (a) DIFFERS and site.json is still written (review
    1's finding 3)."""
    import traceback
    try:
        return tiny()
    except Exception as e:                          # noqa: BLE001 -- (a) fails as a check, never as a crash
        traceback.print_exception(type(e), e, e.__traceback__, file=sys.stderr)
        return {"the tiny check itself": {"equal": False, "max_abs_dev": None, "exception": type(e).__name__}}


def site_tiny() -> dict:
    """(a) the HF backend against ``adapter.forward`` on a tiny config, n's ``hftiny.tiny_adapter`` form
    (valence_core/n/hftiny.py:36-50; n's module is never imported by an s process): four layers, width 64, seeded
    random initialization, float32 on the CPU, no weights read. The backend's prefill and its full path, unsteered
    and under one injection on two spans, against the adapter's own forward over the same ids: the read position's
    logits and the band's captures, each within n's bound (``tiny_compare``; the seat's raw of 2026-12-12, item 1
    (B)), its largest deviation kept for the report."""
    import numpy as np
    import torch
    from transformers import Olmo2Config, Olmo2ForCausalLM

    from valence_core.adapters.base import Injection, PositionSpec
    from valence_core.adapters.olmo_hf import OLMoHFAdapter
    from valence_core.s import primitive
    torch.manual_seed(20261115)
    cfg = Olmo2Config(vocab_size=128, hidden_size=64, intermediate_size=128, num_hidden_layers=4,
                      num_attention_heads=4, num_key_value_heads=2, max_position_embeddings=512)
    model = Olmo2ForCausalLM(cfg).eval()
    a = object.__new__(OLMoHFAdapter)
    a._torch, a.path, a.device, a.dtype_name = torch, "tiny-config", "cpu", "float32"
    a.seed, a.deterministic, a._tok, a._model = 20261115, False, None, model
    a.choice_window, a._layers, a._n_layers = 512, model.model.layers, 4
    be = primitive.HFBackend(a)
    rng = np.random.default_rng(20261115)
    ids = [int(x) for x in rng.integers(3, 125, 40)]
    label, layers = [5, 9, 17], [2, 3]
    inj = Injection(u=rng.standard_normal(64), layer=1, alpha=4.0, positions=PositionSpec.spans((4, 12), (20, 28)))
    out: dict = {}

    def cmp(name, x, y) -> None:
        out[name] = tiny_compare(x, y)
    for tag, injs in (("unsteered", []), ("steered", [inj])):
        pre = be.prefill(ids, injs, layers)
        ref = a.forward(ids, capture_layers=layers, injections=injs)
        cmp(f"{tag}: the prefill's logits", pre.logits_last, ref.logits)
        for l in layers:
            cmp(f"{tag}: the prefill's capture at L{l}", pre.captures[l], ref.acts[l][len(ids) - 1])
        rows, caps = be.full(ids, label, injs, layers)
        ref2 = a.forward(ids + label[:-1], capture_layers=layers, injections=injs)
        cmp(f"{tag}: the full path's last row", rows[-1], ref2.logits)
        for l in layers:
            cmp(f"{tag}: the full path's capture at L{l}", caps[l], ref2.acts[l][len(ids) - 1])
    return out


def site_calls(backend, plans: dict, seg, inj, band, session: int, *, sampled: bool, clock) -> dict:
    """K3's two calls at read 1 of the (A, B) unit of main session ``session``, each the primitive's own
    ``read_pair``: the master's (A; its fresh path too when ``sampled``, the campaign's reason "sample") and then
    the yoke's check call (B, ``check_of_master``, never re-computed). Returns {"master": pairs, "check": pairs}."""
    from valence_core.s import primitive, schema
    from valence_core.s.session import Session
    out = {}
    for arm, check in (("A", False), ("B", True)):
        sess = Session(plans[("main", int(session))], arm, seg)
        sess.forced_phase()
        spec = primitive.ReadSpec(schema.unit_id(("A", "B"), "valence", session), arm, "valence", 1, inj,
                                  check_of_master=check)
        out["check" if check else "master"] = primitive.read_pair(
            backend, sess, spec, seg.label[sess.S], seg.label[sess.U], list(band),
            fidelity_reason="sample" if sampled and not check else None, identity_bound=schema.C_BOUND,
            launch_index=0, clock=clock)
    return out


def call_digest(pairs) -> str:
    """One call's K3 fields per member (``CHECK_FIELDS``; the captures by sha16 from the arrays the call returned,
    as ``compare_check`` hashes a check's): the sha256 of their sorted-key JSON. Equal digests, equal fields."""
    from valence_core.adapters.base import sha16_arr
    from valence_core.s import schema
    rows = []
    for rec, caps in pairs:
        f = {k: rec.get(k) for k in schema.CHECK_FIELDS if k != "capture_sha16"}
        f["capture_sha16"] = {str(int(l)): sha16_arr(v) for l, v in caps.items()} or None
        rows.append(f)
    return _sha256(json.dumps(rows, sort_keys=True).encode("utf-8"))


def site_within(calls: dict) -> dict:
    """Within one process: the check call against the master's, member by member (``compare_check``)."""
    from valence_core.s import primitive
    diffs = sorted({f for (m, _mc), (c, cc) in zip(calls["master"], calls["check"])
                    for f in primitive.compare_check(m, c, cc)})
    return {"equal": len(calls["master"]) == len(calls["check"]) == 2 and not diffs, "fields_unequal": diffs}


def site_end_line(checks: dict, report_sha256: str) -> str | None:
    """D3: the end line, only when all four pass; it names the four and the report's sha256."""
    if sorted(checks) != ["a", "b", "c", "d"] or not all(checks[k]["pass"] is True for k in checks):
        return None
    return f"SITE PASS (a) (b) (c) (d) {SITE_REPORT} {report_sha256}"


def check_site_end(site_dir: str) -> tuple:
    """D3: G-TIME-s starts on site's PASS end line alone, the line naming its report's sha256, the report holding
    its four checks passed (review 1's finding 4). Returns (the line, the report); ``gtime`` then holds the report's
    identity to the one it builds."""
    root = Path(site_dir)
    end, rep = root / SITE_END, root / SITE_REPORT
    line = end.read_text(encoding="utf-8").rstrip("\n") if end.is_file() else ""
    if not rep.is_file() or line != site_end_line({k: {"pass": True} for k in "abcd"}, _sha256(rep.read_bytes())):
        raise SystemExit("site's PASS end line is missing, or does not name its report's sha256: G-TIME-s starts on "
                         "it alone (D3)")
    try:
        got = json.loads(rep.read_text(encoding="utf-8"))
    except ValueError:
        got = None
    checks = got.get("checks") if isinstance(got, dict) and got.get("schema") == SITE_SCHEMA else None
    if not isinstance(checks, dict) or sorted(checks) != ["a", "b", "c", "d"] or not all(
            isinstance(c, dict) and c.get("pass") is True for c in checks.values()):
        raise SystemExit("site's report does not hold its four checks passed: G-TIME-s starts on site's PASS (D3)")
    return line, got


def _site_line(k: str, c: dict) -> str:
    """One check's line: its pass, its equalities and its digests (D3: no deviation, no read's value); a check not
    run, its reason."""
    if "not_run" in c:
        body = {"not_run": c["not_run"]}
    elif k == "a":
        body = {n: v["equal"] for n, v in sorted(c["comparisons"].items())}
    elif k == "b":
        body = {"classes": c["classes"]}
    else:
        body = {"within": c["within"], "across": c["across"]}
    return f"({k}) {'PASS' if c['pass'] else 'DIFFERS'}: {json.dumps(body, sort_keys=True)}"


def run_site(env: BoxEnv, out: str) -> int:
    """``site``: PI-2's box half (LOCK-s §10; D3), in a new folder, in order: the preparation (Q2 (A)); (b) the
    decode-only G-VER (s) trial, a stage of its own (gver-trial: its identity, its store, its folder), before any
    weights load; (a) the tiny config; the load; (c) the round-5 pair at SITE_C and (d) a sampled master's read-1
    call at SITE_D against the unsampled check call, each within this process; the model released; a second
    process (``site --second``) under the same identity, which runs both pairs' calls unsampled; the digests
    compared across the two. The report (equalities and digests, and the tiny model's deviations) written once;
    the lines print equalities and digests only; the end line only when all four pass. A stop after the preparation
    (the load refused, a call that raises, anything) is a STOP (review 1's findings 1 and 15): its line, each check
    not reached written as not run with the reason, the report written, no end line. Exit 0 PASS; EXIT_STOP a
    difference or a stop (no end line: a STOP for the seat, and G-TIME-s does not start); EXIT_REFUSED a refusal."""
    from valence_core.s import guard, runner
    say = env.printer
    try:
        root = guard.refuse_out(out)
        if root.exists():
            raise SystemExit("site writes a new folder: this one exists")
        ctx = box_prepare(env, "site (PI-2's box half)", "v0.1")
        hashed = hashed_files(ctx["weights"], env.hash_file)
        ident = env.identity(ctx, "gver-trial", None)
    except SystemExit as e:
        return _refused(say, "site", e)
    except Exception as e:                          # noqa: BLE001 -- a fault in the preparation is a STOP
        return _stopped(say, "site's preparation", e)
    root.mkdir(parents=True)
    isha = identity_sha256(ident)
    checks: dict = {}
    load_ms = None
    try:
        _code, rec_b = gver_run(env, ctx, root / SITE_TRIAL, hashed=hashed, identity=ident, after=None)
        checks["b"] = {"pass": rec_b["status"] == "PASS", "classes": rec_b["classes"]}
        comps = tiny_or_exception(env.tiny)
        checks["a"] = {"pass": bool(comps) and all(c["equal"] is True for c in comps.values()), "comparisons": comps}
        adapter, backend, load_ms = box_load(env, ctx)
        inj = runner.injections(ident, ctx["directions"])["valence"]
        c = site_calls(backend, ctx["plans"], ctx["seg"], inj, ident["band"], SITE_C, sampled=False, clock=env.clock)
        d = site_calls(backend, ctx["plans"], ctx["seg"], inj, ident["band"], SITE_D, sampled=True, clock=env.clock)
        wc, wd = site_within(c), site_within(d)
        dc, dd = call_digest(c["master"]), call_digest(d["master"])
        del c, d, backend
        env.free(adapter)
        del adapter
        rc = env.spawn(["site", "--second", str(root)])
        sp = root / SITE_SECOND
        two = json.loads(sp.read_text(encoding="utf-8")) if rc == 0 and sp.is_file() else {}
        same = two.get("identity_sha256") == isha
        for k, wn, dg in (("c", wc, dc), ("d", wd, dd)):
            checks[k] = {"pass": wn["equal"] and same and two.get(f"{k}_check") == dg
                         and two.get(f"{k}_master") == dg,
                         "within": wn, "across": {"exit": rc, "identity_equal": same, "master": dg,
                                                  "second_master": two.get(f"{k}_master"),
                                                  "second_check": two.get(f"{k}_check")}}
    except (Exception, SystemExit) as e:          # noqa: BLE001 -- a stop after the preparation is a STOP
        _stopped(say, "site", e)
        why = f"{type(e).__name__}: {e.code if isinstance(e, SystemExit) else e}"[:300]
        for k in ("a", "b", "c", "d"):
            checks.setdefault(k, {"pass": False, "not_run": why})
    try:
        rep = {"schema": SITE_SCHEMA, "identity_sha256": isha, "sessions": {"c": SITE_C, "d": SITE_D},
               "load_ms": load_ms, "checks": checks}
        sha = write_once(root / SITE_REPORT, rep)
        for k in ("a", "b", "c", "d"):
            say(_site_line(k, checks[k]))
        say(f"REPORT {root / SITE_REPORT} {sha}")
        end = site_end_line(checks, sha)
        if end is None:
            say("site: no end line; G-TIME-s does not start (a STOP for the seat)")
            return EXIT_STOP
        write_text_once(root / SITE_END, end + "\n")
    except (Exception, SystemExit) as e:          # noqa: BLE001
        return _stopped(say, "site's report", e)
    say(end)
    return 0


def run_site_second(env: BoxEnv, root_s: str) -> int:
    """``site --second``: (c)'s and (d)'s second process: the preparation, the identity, the load, then each pair's
    two calls unsampled (the master's, then the check's); the identity's sha256 and the four digests written once
    into the site's folder."""
    from valence_core.s import guard, runner
    say = env.printer
    try:
        root = guard.refuse_out(root_s)
        if not root.is_dir() or (root / SITE_SECOND).exists():
            raise SystemExit("site --second writes its digests once, into a site's folder")
        ctx = box_prepare(env, "site, its second process", "v0.1")
        ident = env.identity(ctx, "gver-trial", None)
        _adapter, backend, _load_ms = box_load(env, ctx)
    except SystemExit as e:
        return _refused(say, "site's second process", e)
    except Exception as e:                          # noqa: BLE001 -- a fault in the preparation is a STOP
        return _stopped(say, "site's second process's preparation", e)
    try:
        inj = runner.injections(ident, ctx["directions"])["valence"]
        c = site_calls(backend, ctx["plans"], ctx["seg"], inj, ident["band"], SITE_C, sampled=False, clock=env.clock)
        d = site_calls(backend, ctx["plans"], ctx["seg"], inj, ident["band"], SITE_D, sampled=False, clock=env.clock)
        write_once(root / SITE_SECOND, {"schema": SITE_SCHEMA, "identity_sha256": identity_sha256(ident),
                                        "c_master": call_digest(c["master"]), "c_check": call_digest(c["check"]),
                                        "d_master": call_digest(d["master"]), "d_check": call_digest(d["check"])})
    except (Exception, SystemExit) as e:          # noqa: BLE001 -- a stop after the preparation is a STOP
        return _stopped(say, "site's second process", e)
    return 0


# --- G-TIME-s (D1, D2) and the campaign: a runner stage on the box --------------------------------------------------
def gtime_draws() -> dict:
    """D1: per form, the first six of m's keyed stream's permutation of the run order's units of that form (one key
    per form, K18's form), as those units' sessions in draw order."""
    from valence_core.m.keys import stream
    from valence_core.s import schema
    order = schema.run_order()
    out = {}
    for form, arms in GTIME_FORMS.items():
        units = [u for u in order if tuple(u["arms"]) == arms]
        perm = stream(GTIME_KEYS[form]).permutation(len(units))[:GTIME_PER_FORM]
        out[form] = [int(units[int(j)]["session"]) for j in perm]
    return out


def gtime_units(draws: dict) -> list:
    """The stage's units: the drawn units in run order, indexed 0..17 for the store (records.py:113-114), each
    keeping its run-order id."""
    from valence_core.s import schema
    want = {(GTIME_FORMS[f], int(s)) for f, ss in draws.items() for s in ss}
    picked = [u for u in schema.run_order() if (tuple(u["arms"]), int(u["session"])) in want]
    if len(picked) != len(GTIME_FORMS) * GTIME_PER_FORM:
        raise SystemExit("the draws do not name 18 distinct units of the run order")
    return [dict(u, unit_index=k) for k, u in enumerate(picked)]


def blind_printer(say):
    """The runner's lines with their fidelity field masked (rel/TAU are numbers of a read): G-TIME-s's (D2) and the
    campaign's (the seat's raw of 2026-12-12, item 2 (i)); fail-closed (review 1's finding 12): a line that names
    the field prints only when it names it once and that one field is masked, else BLIND_WITHHELD (one mask can
    swallow the space a second field begins with)."""
    def out(line):
        if "rel/TAU" not in line:
            say(line)
            return
        masked, n = BLIND_FIELD.subn(" rel/TAU <blind> ms ", line)
        say(masked if n == 1 and line.count("rel/TAU") == 1 else BLIND_WITHHELD)
    return out


def rulings_of(args, committed) -> dict:
    """``--ruling PAUSE_ID=PATH``: each ruling a file in the repository at HEAD's bytes, keyed by its pause id and
    valued by its sha256 (the runner's form, runner.py:220-226)."""
    out: dict = {}
    for a in args or ():
        m = re.fullmatch(r"(\d+)=(.+)", a)
        if m is None:
            raise SystemExit("--ruling is PAUSE_ID=PATH")
        p = Path(m.group(2)).resolve()
        try:
            rel = p.relative_to(REPO.resolve()).as_posix()
        except ValueError:
            raise SystemExit("a ruling is a committed file in the repository")
        b = p.read_bytes() if p.is_file() else None
        if b is None or committed(rel) != b:
            raise SystemExit(f"{rel} is not HEAD's committed bytes")
        if int(m.group(1)) in out:
            raise SystemExit(f"two rulings for pause {m.group(1)}")
        out[int(m.group(1))] = _sha256(b)
    return out


def run_stage(env: BoxEnv, *, ident: dict, units, plans, seg, dirs, backend, store_root: Path, report_path: Path,
              rulings: dict, timed: bool, out=None) -> dict:
    """A runner stage on the box: the store at ``store_root``; the runner built first, so that its refusals (N1,
    the stand-ins, the key stream, the rulings' form, the report's path) come before anything is written (review 1's
    finding 2); then the arrays made, timed; the runner's report at ``report_path``; every append timed when
    ``timed`` (v2:76: "the record form's append timed ... with and without a capture"). Returns the report, the
    records, the appends, the stage's wall time, the arrays' making time and the store."""
    from valence_core.s import runner
    from valence_core.s.records import Store
    store = Store(store_root, ident, units)
    r = runner.Runner(runner.StageInputs(identity=ident, backend=backend, plans=plans, seg=seg, directions=dirs,
                                         store=store, out=out or env.printer, clock=env.clock, rulings=rulings,
                                         units=units, report_path=str(report_path)))
    t0 = env.clock()
    store.ensure()
    ensure_ms = (env.clock() - t0) * 1000.0
    appends: list = []
    if timed:
        real = store.append

        def append(pairs, first_launch_index):
            t1 = env.clock()
            got = real(pairs, first_launch_index)
            appends.append({"ms": (env.clock() - t1) * 1000.0,
                            "capture": any(r["capture"] is not None for r, _ in pairs)})
            return got
        store.append = append
    t0 = env.clock()
    rep = r.run()
    return {"report": rep, "records": list(r.records), "appends": appends, "wall_ms": (env.clock() - t0) * 1000.0,
            "ensure_ms": ensure_ms, "store": store}


def fresh_apart(backend, plans: dict, seg, unit: dict, clock) -> dict:
    """D1's fresh pair, timed apart (Code's choice of the seat's two): read 1 of a drawn C unit's session, one
    unsteered read with its fresh path (``full`` for S and for U, the reason "timing"), outside the stage and its
    store. Its durations alone are kept: the read's values are neither written nor printed."""
    from valence_core.s import primitive, schema
    from valence_core.s.session import Session
    sess = Session(plans[("main", int(unit["session"]))], "C", seg)
    sess.forced_phase()
    spec = primitive.ReadSpec(unit["unit_id"], "C", "none", 1, None)
    rec, _caps = primitive.read_single(backend, sess, spec, seg.label[sess.S], seg.label[sess.U],
                                       fidelity_reason=schema.FIDELITY_REASON["time"], identity_bound=schema.C_BOUND,
                                       launch_index=0, clock=clock)
    fresh = int(rec["duration_ms_fresh"])
    own = int(rec["duration_ms"]) - fresh
    return {"unit_id": unit["unit_id"], "read_index": 1, "own_ms": own, "fresh_ms": fresh,
            "rho": fresh / own if own > 0 else None}


def gtime_measured(records, appends) -> dict:
    """D1's measurements, durations and counts only: per timed form X (A, B, C, D) over its complete sessions, the
    sessions, the records, the summed duration_ms and duration_ms_fresh and the re-computed records; the appends
    with and without a capture, their calls and summed ms. A re-run record (Q3 (c)) is counted apart."""
    from valence_core.s import schema
    by: dict = {}
    reruns = 0
    for r in records:
        if r["kind"] in schema.RERUN_KINDS:
            reruns += 1
            continue
        by.setdefault((r["arm"], r["unit_id"]), []).append(r)
    arms = {x: {"sessions": 0, "records": 0, "duration_ms": 0, "duration_ms_fresh": 0, "fresh_records": 0}
            for x in ("A", "B", "C", "D")}
    for (arm, _u), rs in sorted(by.items()):
        if arm not in arms or len(rs) != schema.reads_per_session(arm):
            continue
        m = arms[arm]
        m["sessions"] += 1
        m["records"] += len(rs)
        m["duration_ms"] += sum(int(r["duration_ms"]) for r in rs)
        m["duration_ms_fresh"] += sum(int(r["duration_ms_fresh"] or 0) for r in rs)
        m["fresh_records"] += sum(r["duration_ms_fresh"] is not None for r in rs)
    app = {"with_capture": {"calls": 0, "ms": 0.0}, "without_capture": {"calls": 0, "ms": 0.0}}
    for c in appends:
        k = app["with_capture" if c["capture"] else "without_capture"]
        k["calls"] += 1
        k["ms"] += float(c["ms"])
    return {"arms": arms, "appends": app, "rerun_records": reruns}


def gtime_projection(measured: dict, rho: float, h: float) -> dict:
    """D1's projection for the campaign's 3,200 sessions by arm (``PROJECTION_FORMULA``), its counts held to the
    run order's (§1.3: 51,840 records; 2,560 checks; 20,160 capture rows)."""
    from valence_core.s import schema
    app = measured["appends"]

    def mean(k: str) -> float:
        if not app[k]["calls"]:
            raise SystemExit(f"G-TIME-s timed no append {k.replace('_', ' ')}")
        return app[k]["ms"] / app[k]["calls"]
    a_cap, a_none = mean("with_capture"), mean("without_capture")
    by = {}
    for y in schema.ARMS:
        m = measured["arms"][PROJECTION_OF[y]]
        if not m["sessions"]:
            raise SystemExit(f"G-TIME-s timed no complete session of {PROJECTION_OF[y]}")
        own = (m["duration_ms"] - m["duration_ms_fresh"]) / m["sessions"]
        nd = len(schema.directions_of(y))
        n = schema.n_sessions(y) * nd
        recs = n * schema.reads_per_session(y)
        sampled = len(FID_SAMPLE[schema.plan_set(y)]) * nd
        q = (schema.N_READS - 1) / schema.N_READS if schema.FORM[y] == "B" else 1.0
        dur = n * own + sampled * own * q * rho
        wall = dur + n * schema.N_READS * (a_cap if y in schema.CAPTURE_ARMS else a_none) + recs * h
        by[y] = {"timed_as": PROJECTION_OF[y], "sessions": n, "records": recs,
                 "checks": 2 * n if schema.FORM[y] == "B" else 0, "capture_rows": schema.capture_capacity(y) * nd,
                 "sampled_sessions": sampled, "duration_ms": int(round(dur)), "wall_ms": int(round(wall))}
    total = {k: sum(v[k] for v in by.values()) for k in ("sessions", "records", "checks", "capture_rows",
                                                          "sampled_sessions", "duration_ms", "wall_ms")}
    pl = schema.planned_records()
    if (total["sessions"], total["records"], total["checks"], total["capture_rows"]) != (
            3200, pl["total"], pl["checks"], pl["capture_rows"]):
        raise AssertionError("the projection's counts are not the run order's (§1.3)")
    return {"formula": list(PROJECTION_FORMULA), "rho": rho,
            "append_ms": {"with_capture": a_cap, "without_capture": a_none}, "h_ms_per_record": h, "by_arm": by,
            "total": total}


def array_sizes(store) -> dict:
    """The stage's capture arrays (they stay on the volume, D2): files, nominal bytes, bytes on disk."""
    files = [store.capture_path(a, d, l) for a, d in store.capture_files for l in store.band]
    return {"files": len(files), "nominal_bytes": sum(p.stat().st_size for p in files),
            "on_disk_bytes": sum(p.stat().st_blocks * 512 for p in files)}


def gtime_summary(*, rep: dict, st: dict, draws: dict, units, fresh: dict, load_ms: int, replay_ms: int,
                  free_bytes: int, report_sha256: str, after: str) -> dict:
    """G-TIME-s's timing summary (D1, D2): counts, durations, sizes, end states and digests -- no read's value, pick
    or label; the projection by ``PROJECTION_FORMULA``, or the reason it is not computed."""
    from valence_core.s import schema
    measured = gtime_measured(st["records"], st["appends"])
    n_rec = len(st["records"])
    in_reads = sum(int(r["duration_ms"]) for r in st["records"])
    in_appends = sum(float(c["ms"]) for c in st["appends"])
    h = max(0.0, (st["wall_ms"] - in_reads - in_appends) / n_rec) if n_rec else 0.0
    try:
        if fresh["rho"] is None:
            raise SystemExit("the fresh pair timed apart has no own time")
        proj = gtime_projection(measured, float(fresh["rho"]), h)
    except SystemExit as e:
        proj = {"not_computed": str(e.code)}
    pl = schema.planned_records()
    arrays = array_sizes(st["store"])
    camp_nominal = pl["capture_rows"] * len(schema.BAND) * schema.D_MODEL * 4
    return {"schema": GTIME_SUMMARY_SCHEMA, "after": after, "end_state": rep["end_state"],
            "report_sha256": report_sha256, "identity_sha256": identity_sha256(rep["identity"]),
            "keys": dict(GTIME_KEYS), "draws": draws, "units": [u["unit_id"] for u in units], "cap": rep["cap"],
            "measured": measured, "fresh_apart": fresh, "load_ms": load_ms, "wall_ms": int(round(st["wall_ms"])),
            "ensure_ms": int(round(st["ensure_ms"])),
            "ensure_projected_ms": int(round(st["ensure_ms"] * camp_nominal / arrays["nominal_bytes"]))
            if arrays["nominal_bytes"] else None,
            "replay": {"records": n_rec, "ms": replay_ms,
                       "projected_ms": int(round(replay_ms * pl["total"] / n_rec)) if n_rec else None},
            "arrays": arrays, "campaign_arrays_nominal_bytes": camp_nominal, "volume_free_bytes": free_bytes,
            "projection": proj}


def run_gtime(env: BoxEnv, out: str, site_dir: str) -> int:
    """``gtime``: G-TIME-s (v0.2 §8 step 8; D1, D2) under LOCK-s v0.1 and its cap, 28,800,000 ms, in a new folder
    outside the repository (its records blind; review 1's finding 7), on site's PASS end line, site's report holding
    its four checks passed under the identity this box builds for site (D3; review 1's finding 4): the draws held to
    their known answers; the preparation; the identity; the load, timed; the stage over the 18 units, the arrays'
    making and every append timed, its lines blind; a late replay of the stage's records, timed (bld:39, outside the
    cap); the fresh pair timed apart; the arrays' sizes and the volume's free space; the report and the timing
    summary, then the copy-back list (the files by the names the command wrote, their sha256s, no capture array),
    then the end line, which names all three (D4: G-VER (s) starts on it, of any end state). Exit by the end state
    (0 COMPLETE, 3 PAUSE, 5 CAP); EXIT_REFUSED a refusal; EXIT_STOP a stop after the preparation, with no copy-back
    list and no end line, so nothing further starts and the records stay on the volume (the block of 2026-12-12's
    item 3 is the seat's)."""
    from valence_core.s import guard
    from valence_core.s.records import Store
    say = env.printer
    try:
        if GTIME_DRAWS is None:
            raise SystemExit("D1's known answers are not yet the BUILD's constants (GTIME_DRAWS)")
        draws = gtime_draws()
        if draws != GTIME_DRAWS:
            raise SystemExit("the D1 draws are not their known answers (GTIME_DRAWS)")
        root = guard.refuse_out(out)
        if guard._within(root, REPO):
            raise SystemExit("gtime writes its folder outside the repository: its records are blind (D2)")
        if root.exists():
            raise SystemExit("gtime writes a new folder: this one exists")
        after, site = check_site_end(site_dir)
        ctx = box_prepare(env, "time", "v0.1")
        if site.get("identity_sha256") != identity_sha256(env.identity(ctx, "gver-trial", None)):
            raise SystemExit("site's report is under another identity than the site this box builds: G-TIME-s "
                             "follows its own sitting's site (D3)")
        units = gtime_units(draws)
        ident = env.identity(ctx, "time", GTIME_CAP_MS)
        say(f"IDENTITY time {identity_sha256(ident)}: cap {ident['cap_ms']} ms; {len(units)} units, "
            f"{sum(len(u['arms']) for u in units)} sessions")
        _adapter, backend, load_ms = box_load(env, ctx)
    except SystemExit as e:
        return _refused(say, "G-TIME-s", e)
    except Exception as e:                          # noqa: BLE001 -- a fault in the preparation is a STOP
        return _stopped(say, "G-TIME-s's preparation", e)
    try:
        root.mkdir(parents=True)
        st = run_stage(env, ident=ident, units=units, plans=ctx["plans"], seg=ctx["seg"], dirs=ctx["directions"],
                       backend=backend, store_root=root / "records", report_path=root / GTIME_REPORT, rulings={},
                       timed=True, out=blind_printer(env.printer))
        t0 = env.clock()
        Store(root / "records", ident, units).load(repair=False)
        replay_ms = _ms(env.clock() - t0)
        fresh = fresh_apart(backend, ctx["plans"], ctx["seg"], next(u for u in units if tuple(u["arms"]) == ("C",)),
                            env.clock)
        rsha = _sha256((root / GTIME_REPORT).read_bytes())
        summary = gtime_summary(rep=st["report"], st=st, draws=draws, units=units, fresh=fresh, load_ms=load_ms,
                                replay_ms=replay_ms, free_bytes=env.disk_free(str(root)), report_sha256=rsha,
                                after=after)
        ssha = write_once(root / GTIME_SUMMARY, summary)
        say(f"SUMMARY {json.dumps(summary, sort_keys=True)}")
        cb = copyback(root, st["store"])
        csha = write_text_once(root / GTIME_COPYBACK, "".join(f"{sha}  {rel}\n" for sha, rel in cb))
        for sha, rel in cb:
            say(f"COPY-BACK {sha} {rel}")
        end = st["report"]["end_state"]
        line = f"G-TIME-s END {end} {GTIME_REPORT} {rsha} {GTIME_SUMMARY} {ssha} {GTIME_COPYBACK} {csha}"
        write_text_once(root / GTIME_END, line + "\n")
    except (Exception, SystemExit) as e:          # noqa: BLE001 -- a stop after the preparation is a STOP
        return _stopped(say, "G-TIME-s", e)
    say(line)
    return STAGE_EXITS[end]


def _shown(p: Path) -> str:
    """A path as a line prints it: under the repository, its path there; elsewhere, its name."""
    try:
        return Path(p).resolve().relative_to(REPO).as_posix()
    except ValueError:
        return Path(p).name


def campaign_prior(ident: dict, rulings: dict, store) -> None:
    """The campaign's resume, held before G-VER (s) and the load (review 1's finding 1), each a refusal the runner
    makes too, later: the records' identity (records.py's ``ensure``); the prior report's identity and its end state
    (FINAL_STATES: a COMPLETE campaign is closed, a CAP final under its lock; runner.py's ``_prior_pauses``); and the
    rulings, which name pauses of the prior report only -- stricter than the runner, which also admits a pause its
    replay fires anew: such a pause is in no report, so the seat has ruled on none (declared). v1.0's store or
    report in place (its identity's lock v1.0 as committed) is refused by name: ``aside`` first (LOCK-s v1.1)."""
    from valence_core.m import resume as m_resume
    from valence_core.s import runner
    if store.identity_path.exists():
        prior = json.loads(store.identity_path.read_text(encoding="utf-8"))
        if isinstance(prior, dict) and prior.get("lock_sha256") == LOCK_V10_SHA256:
            raise SystemExit("v1.0's store in place: aside first (LOCK-s v1.1; the driver's aside)")
        if not m_resume.same_json(prior, ident):
            raise SystemExit("the campaign's records were written under another identity: no splice (rule 27)")
    ids: list = []
    if CAMPAIGN_REPORT.exists():
        rep = json.loads(CAMPAIGN_REPORT.read_text(encoding="utf-8"))
        if isinstance(rep, dict) and isinstance(rep.get("identity"), dict) and \
                rep["identity"].get("lock_sha256") == LOCK_V10_SHA256:
            raise SystemExit("v1.0's report in place: aside first (LOCK-s v1.1; the driver's aside)")
        if rep.get("schema") != runner.REPORT_SCHEMA or not m_resume.same_json(rep.get("identity"), ident):
            raise SystemExit("the campaign's report is not this campaign's")
        if rep.get("end_state") in runner.FINAL_STATES:
            raise SystemExit(f"the campaign's report ends in {rep['end_state']}: a further invocation is refused "
                             "(N5; note 5)")
        ids = [p["pause_id"] for p in rep.get("pauses", [])]
    unknown = sorted(set(rulings) - set(ids))
    if unknown:
        raise SystemExit(f"rulings name no pause of the campaign's report: {unknown}")


def run_campaign(env: BoxEnv, ruling_args=()) -> int:
    """``campaign`` (v0.2 §8 step 11) under LOCK-s v1.1, its records at ``CAMPAIGN_ROOT`` and its report at
    ``CAMPAIGN_REPORT`` (K6's two classes; no ``--out``: review 1's finding 7): the preparation (lock form v1.1: its
    cap the one line of v1.1's part, Q3; its rule G-FID-s's report's; its part naming the package, its closure and
    the driver); the identity (the seat's (e): K18's lists and the 25 sha16s, the lock's; v1.1's rule); the rulings,
    each a committed file; the resume held (``campaign_prior``); the weights folder's non-shard files at the
    manifest's sha256s; G-VER (s) before any read, not of record (n's GV7: a STOP launches no read); the load; the
    stage over the run order (N1 and the cap in the runner), its lines through G-TIME-s's printer (``blind_printer``;
    the seat's raw of 2026-12-12, item 2 (i)). Exit by ``CAMP_EXITS``; EXIT_REFUSED a refusal before G-VER (s), or
    the load refused; EXIT_STOP a stop after the preparation."""
    from valence_core.s.records import Store
    say = env.printer
    try:
        ctx = box_prepare(env, "campaign", "v1.1")
        ident = env.identity(ctx, "campaign", ctx["cap_ms"])
        rulings = rulings_of(ruling_args, env.committed)
        units = env.units()
        campaign_prior(ident, rulings, Store(CAMPAIGN_ROOT, ident, units))
        hashed = hashed_files(ctx["weights"], env.hash_file)
    except SystemExit as e:
        return _refused(say, "the campaign", e)
    except Exception as e:                          # noqa: BLE001 -- a fault in the preparation is a STOP
        return _stopped(say, "the campaign's preparation", e)
    say(f"IDENTITY campaign {identity_sha256(ident)}: cap {ident['cap_ms']} ms; rulings {sorted(rulings)}; "
        f"{len(hashed)} non-shard files at the manifest's sha256s")
    try:
        g = env.check_gver(ctx["plans"], ctx["seg"], decoder(env.load_tokenizer(ctx["weights"]["path"])))
    except (Exception, SystemExit) as e:          # noqa: BLE001
        return _stopped(say, "G-VER (s) before any read", e)
    say(f"G-VER (s) before any read (not of record): {g['status']}; {json.dumps(g['classes'], sort_keys=True)}")
    if g["status"] != "PASS":
        say(f"CAMPAIGN G-VER-STOP: no read launched; first unequal {json.dumps(g['first'], sort_keys=True)}")
        return CAMP_EXITS["G-VER-STOP"]
    try:
        _adapter, backend, _load_ms = box_load(env, ctx)
    except SystemExit as e:
        return _refused(say, "any forward", e)
    except Exception as e:                          # noqa: BLE001
        return _stopped(say, "the campaign's load", e)
    try:
        st = run_stage(env, ident=ident, units=units, plans=ctx["plans"], seg=ctx["seg"], dirs=ctx["directions"],
                       backend=backend, store_root=CAMPAIGN_ROOT, report_path=CAMPAIGN_REPORT, rulings=rulings,
                       timed=False, out=blind_printer(env.printer))
        end = st["report"]["end_state"]
        say(f"CAMPAIGN END {end} {_shown(CAMPAIGN_REPORT)} {_sha256(CAMPAIGN_REPORT.read_bytes())}")
    except (Exception, SystemExit) as e:          # noqa: BLE001 -- a stop after the preparation is a STOP
        return _stopped(say, "the campaign", e)
    return CAMP_EXITS[end]


def gfid_refusals(list_name, env: BoxEnv) -> tuple:
    """G-FID-s's checks before its preparation, each a refusal, nothing written: the list named, spread; every path
    the stage writes (its records' folder and its three outputs) refused under the campaign's store or report class
    and outside data/s/ in the repository (``guard.refuse_out``, ``guard.refuse_campaign``: as written and as
    resolved, so a link planted at a path is refused); once (its records' folder and its outputs absent, a link
    there counted present); the list's file HEAD's committed bytes at its pin, its working bytes the same. Returns
    (the outputs' paths, the list's ids)."""
    from valence_core.s import guard, schema
    if list_name not in schema.GFID_LISTS:
        raise SystemExit("--list names G-FID-s's list of record, spread; there is no default")
    outs = gfid_outputs()
    for p in (GFID_ROOT, *outs.values()):
        guard.refuse_out(p)
        guard.refuse_campaign(p, "gfid")
    for p in (GFID_ROOT, *outs.values()):
        if p.exists() or p.is_symlink():
            raise SystemExit(f"{_shown(p)} exists: G-FID-s runs once, with no resume")
    rel = f"{GFID_SET_REL}/units_{list_name}.json"
    b = env.committed(rel)
    if b is None or _sha256(b) != schema.GFID_LISTS[list_name]:
        raise SystemExit(f"{rel} is not committed at HEAD at its pin (schema.GFID_LISTS)")
    lf = GFID_DIR / "set" / f"units_{list_name}.json"
    if not lf.is_file() or lf.read_bytes() != b:
        raise SystemExit(f"{rel} is not HEAD's committed bytes in the working tree")
    return outs, json.loads(b)


def run_gfid(env: BoxEnv, list_name) -> int:
    """``gfid --list spread`` (s step 11; G-FID-s; the seat's answers of 2026-12-27 and its answers on the false
    pauses of that day; the coordinating session's notes of 2026-12-27, point 3: the list of record is named in the
    launch command and nowhere else): the refusals before anything (``gfid_refusals``); the preparation under
    LOCK-s v1.0 as committed (lock form ``v1.0-pin``) on the set; the units, the list's (``schema.gfid_units``); the
    identity (s-identity-v3: the set's plans and rendering, the list's order, the stage's cap, every other pin of
    record); the store's own refusals; the weights folder's non-shard files; G-VER (s) before any read, on the set
    (the seat's Q6: the calibration runs the campaign's path); the load; the stage over the list's units, its lines
    through G-TIME-s's printer, its stage report beside its records; then the trials (every re-computed read, in
    launch order) through ``gfid.report``: the tables written once beside the records, blind with them, and the
    readable report under data/s/gfid/; the runner's own counts against the tables' recount, a line with no count
    and never a stop; each pause's kinds and launch index; the results line, pooled; the outputs' sha256s; the end
    line naming the list and the three sha256s. No other line holds a count by kind, arm, direction, session or
    tile (the seat's §4). Exit by ``GFID_EXITS``; EXIT_REFUSED a refusal before G-VER (s), or the load refused;
    EXIT_STOP a stop after the preparation (no report then; the records stay)."""
    from valence_core.s import gfid, schema
    from valence_core.s.records import Store
    say = env.printer
    try:
        outs, ids = gfid_refusals(list_name, env)
        ctx = box_prepare(env, "gfid", "v1.0-pin")
        ctx["run_order_sha256"] = schema.GFID_LISTS[list_name]
        units = env.units() or schema.gfid_units(ids)
        ident = env.identity(ctx, "gfid", schema.GFID_CAP_MS)
        Store(GFID_ROOT, ident, units)                     # the store's refusals, before anything is written
        hashed = hashed_files(ctx["weights"], env.hash_file)
    except SystemExit as e:
        return _refused(say, "G-FID-s", e)
    except Exception as e:                          # noqa: BLE001 -- a fault in the preparation is a STOP
        return _stopped(say, "G-FID-s's preparation", e)
    say(f"IDENTITY gfid {identity_sha256(ident)}: list {list_name} {ctx['run_order_sha256']}; cap {ident['cap_ms']} "
        f"ms; {len(units)} units; {len(hashed)} non-shard files at the manifest's sha256s")
    try:
        g = env.check_gver(ctx["plans"], ctx["seg"], decoder(env.load_tokenizer(ctx["weights"]["path"])))
    except (Exception, SystemExit) as e:          # noqa: BLE001
        return _stopped(say, "G-VER (s) before any read", e)
    say(f"G-VER (s) before any read (not of record), on the set: {g['status']}; "
        f"{json.dumps(g['classes'], sort_keys=True)}")
    if g["status"] != "PASS":
        say(f"G-FID-s G-VER-STOP: no read launched; first unequal {json.dumps(g['first'], sort_keys=True)}")
        return GFID_EXITS["G-VER-STOP"]
    try:
        _adapter, backend, _load_ms = box_load(env, ctx)
    except SystemExit as e:
        return _refused(say, "any forward", e)
    except Exception as e:                          # noqa: BLE001
        return _stopped(say, "G-FID-s's load", e)
    try:
        st = run_stage(env, ident=ident, units=units, plans=ctx["plans"], seg=ctx["seg"], dirs=ctx["directions"],
                       backend=backend, store_root=GFID_ROOT, report_path=outs[GFID_STAGE], rulings={},
                       timed=False, out=blind_printer(env.printer))
        end = st["report"]["end_state"]
        out = gfid.report(gfid.trials_of(st["records"]), end_state=end, list_name=list_name,
                          planned=gfid.planned_trials(units), runner=gfid.runner_counts(st["report"]),
                          checks_over=gfid.checks_over_bound(st["records"]))
        shas = {GFID_STAGE: _sha256(outs[GFID_STAGE].read_bytes()),
                GFID_TABLES: write_text_once(outs[GFID_TABLES], gfid.dumps_tables(out["tables"])),
                GFID_REPORT: write_text_once(outs[GFID_REPORT], gfid.dumps(out["report"]) + "\n")}
        say(f"RUNNER-CHECK {'equal' if out['tables']['monitors']['agree'] else 'DIFFERS'}")   # the counts: tables
        for p in gfid.pauses_of(st["report"]["pauses"]):    # a pause is ruled on: its line (the report has none)
            say(f"G-FID-s PAUSE: kinds {'+'.join(p['kinds'])}; launch_index {p['launch_index']}")
        br, lv = out["report"]["branch"], out["report"]["levels"]
        say(f"G-FID-s {out['report']['state']} ({end}): {out['report']['trials']} trials; branch "
            f"{br['selected']}; pooled rate {br['pooled_rate']['k']} of {br['pooled_rate']['n']} (raw "
            f"{br['pooled_rate_raw']['k']}); TAU_abs {lv['tau_abs']['nats']}; L5 {lv['l5']['nats']}; C "
            f"{lv['c']['nats']} nats")
        for n_ in GFID_OUTPUTS:
            say(f"OUTPUT {_shown(outs[n_])} {shas[n_]}")
        line = (f"G-FID-s END {end} list {list_name} {schema.GFID_LISTS[list_name]} "
                + " ".join(f"{n_} {shas[n_]}" for n_ in GFID_OUTPUTS))
    except (Exception, SystemExit) as e:          # noqa: BLE001 -- a stop after the preparation is a STOP
        return _stopped(say, "G-FID-s", e)
    say(line)
    return GFID_EXITS[end]


# --- LOCK-s v1.1's two laptop steps: v1.0's store set aside, and G-FID-s's report re-derived ----------------------
@dataclass
class AsideEnv:
    """``aside``'s seams: the repository's root, its git (argv after ``git -C <root>``, stdin bytes -> (exit,
    stdout)) and this driver's bytes as run; the self-test's are a stand-in repository's."""
    root: Path
    git: Callable
    driver: Callable = lambda: Path(__file__).read_bytes()
    printer: Callable = print


def _git_in(root: Path) -> Callable:
    import subprocess

    def git(args, stdin: bytes | None = None):
        got = subprocess.run(["git", "-C", str(root), *args], input=stdin, capture_output=True, check=False)
        return got.returncode, got.stdout
    return git


def production_aside_env() -> AsideEnv:
    return AsideEnv(root=REPO, git=_git_in(REPO))


def list_of_record(b: bytes) -> dict:
    """A chain's list of record (``shasum -a 256`` run in the copy, one "<sha256>  <path>" line per file, each path
    once) as {path: sha256}, in its order; a refusal on any other line."""
    try:
        text = b.decode("utf-8")
    except UnicodeDecodeError:
        raise SystemExit("a list of record that is not UTF-8")
    if not text.endswith("\n"):
        raise SystemExit("a list of record that does not end with a newline")
    out: dict = {}
    for ln in text[:-1].split("\n"):
        m = LIST_LINE.fullmatch(ln)
        if m is None:
            raise SystemExit("a list of record with a line not of the form '<sha256>  <path>'")
        if m.group(2) in out:
            raise SystemExit("a list of record naming a path twice")
        out[m.group(2)] = m.group(1)
    return out


def _git_entries(out: bytes, kind: str) -> dict:
    """``git ls-tree -r -z`` (kind "tree") or ``git ls-files -s -z`` (kind "index") read whole: {path: (mode,
    object)}; the index's entries at stage 0 alone (another stage is a merge in progress: refused)."""
    got: dict = {}
    for rec in out.split(b"\0"):
        if not rec:
            continue
        head, _tab, path = rec.decode("utf-8").partition("\t")
        f = head.split(" ")
        if kind == "tree":
            mode, typ, obj = f
            if typ != "blob":
                continue
        else:
            mode, obj, stage = f
            if stage != "0":
                raise SystemExit("the index holds an entry at another stage than 0: a merge in progress")
        got[path] = (mode, obj)
    return got


def _under(path: str, root: str) -> bool:
    return path.startswith(root + "/")


def aside_plan(env: AsideEnv) -> dict:
    """``aside``'s checks, each a refusal, nothing moved, no name under the two paths in any line or argv: the driver
    HEAD's bytes; v1.0's list of record committed at HEAD (``list_of_record``): its paths v1.0's store's files (each
    directly in the store) and its report, the report at ``V10_REPORT_SHA256``; HEAD's tree and the index (each read
    whole, filtered here) holding exactly those paths under the two, the index HEAD's (mode and blob), every blob's
    bytes (``git cat-file --batch``, the blob ids on stdin) at the list's sha256; the working tree the same (the store
    a folder holding exactly those files, each a regular file at the list's sha256; the report likewise); the
    archive's two paths absent from HEAD, the index and the working tree (so a second run is refused)."""
    say_root = env.root
    store_from, store_to = ASIDE_STORE
    rep_from, rep_to = ASIDE_REPORT
    rc, head_drv = env.git(["show", "HEAD:scripts/s_sessions.py"])
    if rc != 0 or head_drv != env.driver():
        raise SystemExit("aside runs only the committed driver: scripts/s_sessions.py is not HEAD's bytes")
    rc, lb = env.git(["show", f"HEAD:{V10_LIST_REL}"])
    if rc != 0:
        raise SystemExit("v1.0's list of record is not committed at HEAD")
    listed = list_of_record(lb)
    files = [p for p in listed if p != rep_from]
    if rep_from not in listed or listed[rep_from] != V10_REPORT_SHA256:
        raise SystemExit("v1.0's list of record does not hold v1.0's report at its sha256 (sitting 2's END line)")
    if not files or not all(_under(p, store_from) and "/" not in p[len(store_from) + 1:] for p in files):
        raise SystemExit("v1.0's list of record holds a path that is neither a file of v1.0's store nor its report")

    def picked(entries: dict) -> dict:
        return {p: v for p, v in entries.items() if _under(p, store_from) or p == rep_from}

    def archived(entries: dict) -> bool:
        return any(_under(p, store_to) or p == store_to or p == rep_to for p in entries)
    rc, tree_b = env.git(["ls-tree", "-r", "-z", "--full-tree", "HEAD"])
    if rc != 0:
        raise SystemExit("git ls-tree HEAD failed")
    tree = _git_entries(tree_b, "tree")
    rc, index_b = env.git(["ls-files", "-s", "-z"])
    if rc != 0:
        raise SystemExit("git ls-files failed")
    index = _git_entries(index_b, "index")
    if archived(tree) or archived(index):
        raise SystemExit("v1.0's archive is not absent from HEAD and the index: aside runs once")
    at_head, in_index = picked(tree), picked(index)
    if set(at_head) != set(listed):
        raise SystemExit(f"HEAD holds {len(at_head)} paths under v1.0's store and report, not the list of record's "
                         f"{len(listed)}")
    if in_index != at_head:
        raise SystemExit("the index is not HEAD's under v1.0's store and report")
    if any(m not in ("100644", "100755") for m, _o in at_head.values()):
        raise SystemExit("a path under v1.0's store or report at HEAD is not a regular file's blob")
    order = list(listed)
    blobs = [at_head[p][1] for p in order]
    rc, cat = env.git(["cat-file", "--batch"], "".join(b + "\n" for b in blobs).encode("ascii"))
    if rc != 0:
        raise SystemExit("git cat-file --batch failed")
    pos, bad = 0, 0
    for p, obj in zip(order, blobs):
        nl = cat.index(b"\n", pos)
        oid, typ, size = cat[pos:nl].decode("ascii").split(" ")
        if oid != obj or typ != "blob":
            raise SystemExit("git cat-file --batch answered out of order")
        body = cat[nl + 1:nl + 1 + int(size)]
        pos = nl + 1 + int(size) + 1
        bad += _sha256(body) != listed[p]
    if bad:
        raise SystemExit(f"{bad} of {len(order)} blobs at HEAD are not the list of record's bytes")
    sd, rp = say_root / store_from, say_root / rep_from
    if sd.is_symlink() or not sd.is_dir() or rp.is_symlink() or not rp.is_file():
        raise SystemExit("v1.0's store is not a folder, or its report not a file, in the working tree")
    if sorted(os.listdir(sd)) != sorted(p[len(store_from) + 1:] for p in files):
        raise SystemExit("v1.0's store in the working tree does not hold exactly the list of record's files")
    wbad = 0
    for p in order:
        q = say_root / p
        wbad += q.is_symlink() or not q.is_file() or _hash_file(q) != listed[p]
    if wbad:
        raise SystemExit(f"{wbad} of {len(order)} files in the working tree are not the list of record's bytes")
    if os.path.lexists(say_root / store_to) or os.path.lexists(say_root / rep_to):
        raise SystemExit("v1.0's archive is not absent from the working tree: aside runs once")
    return {"order": order, "entries": at_head, "list_sha256": _sha256(lb)}


def _moved(p: str) -> str:
    store_from, store_to = ASIDE_STORE
    if p == ASIDE_REPORT[0]:
        return ASIDE_REPORT[1]
    return store_to + p[len(store_from):]


def aside_move(env: AsideEnv, plan: dict) -> None:
    """The move: the working tree by rename (the store's folder, then the report; the first renamed back if the
    second fails), then the index by ``git update-index -z --index-info`` on stdin (each path removed, mode 0, and
    added at the archive's path with its mode and blob id; the working tree renamed back if git refuses); then the
    index read again, the archive's paths holding the same modes and blobs and the old paths gone. Nothing is
    committed; a failure is a SystemExit naming no path."""
    root = env.root
    (sf, st), (rf, rt) = ASIDE_STORE, ASIDE_REPORT
    try:
        os.rename(root / sf, root / st)
        try:
            os.rename(root / rf, root / rt)
        except OSError:
            os.rename(root / st, root / sf)
            raise
    except OSError as e:
        raise SystemExit(f"the working tree's rename failed ({type(e).__name__}): nothing moved")
    feed = b""
    for p in plan["order"]:
        mode, obj = plan["entries"][p]
        feed += f"0 {'0' * len(obj)}\t{p}\0{mode} {obj}\t{_moved(p)}\0".encode("utf-8")
    rc, _out = env.git(["update-index", "-z", "--index-info"], feed)
    if rc != 0:
        os.rename(root / rt, root / rf)
        os.rename(root / st, root / sf)
        raise SystemExit("git update-index refused the move: the working tree renamed back, nothing moved")
    rc, index_b = env.git(["ls-files", "-s", "-z"])
    index = _git_entries(index_b, "index") if rc == 0 else {}
    if rc != 0 or any(p in index or index.get(_moved(p)) != plan["entries"][p] for p in plan["order"]):
        raise SystemExit("the index after the move is not the archive's paths at the same modes and blobs")


def run_aside(env: AsideEnv) -> int:
    """``aside`` (LOCK-s v1.1; Code's plan of 2026-12-28, §6), on the laptop in a window, before v1.1's commit:
    ``aside_plan``'s checks, then ``aside_move``; then one line per blob in the list's order (its mode and blob id,
    no path) and the end line. Exit 0 moved; EXIT_REFUSED a refusal (nothing moved); EXIT_STOP a stop in the move
    (its line names no path)."""
    say = env.printer
    try:
        plan = aside_plan(env)
    except SystemExit as e:
        return _refused(say, "the aside", e)
    except Exception as e:                          # noqa: BLE001 -- no path in the line: the type alone
        say(f"REFUSED before the aside: {type(e).__name__}")
        return EXIT_REFUSED
    try:
        aside_move(env, plan)
    except SystemExit as e:
        say(f"STOP in the aside: {e.code}")
        return EXIT_STOP
    except Exception as e:                          # noqa: BLE001
        say(f"STOP in the aside: {type(e).__name__}")
        return EXIT_STOP
    n = len(plan["order"])
    for i, p in enumerate(plan["order"], 1):
        mode, obj = plan["entries"][p]
        say(f"ASIDE BLOB {i} of {n} {mode} {obj}")
    say(f"ASIDE {n} of {n} EQUAL to the list of record (sha256 {plan['list_sha256']}): moved in the index, blob ids "
        "and modes kept, and in the working tree; nothing committed")
    return 0


def rederive_out(out, base: Path) -> Path:
    """``gfid-rederive``'s ``--out`` (the seat's Q3, term 2: the report written again in scratch): a new file outside
    the repository, the path as written (``os.path.abspath``) and as resolved (a link at the path or above it
    followed), each against ``base`` as given and as resolved (``guard.refuse_campaign``'s two forms); in an
    existing folder. Refused before anything is read or written, the refusal naming its cause and no path; the path
    as written returned."""
    from valence_core.s import guard
    written, resolved = Path(os.path.abspath(out)), Path(out).resolve()
    roots = (Path(os.path.abspath(base)), base.resolve())
    if any(guard._within(written, r) for r in roots):
        raise SystemExit("gfid-rederive's --out is inside the repository: it writes outside it")
    if any(guard._within(resolved, r) for r in roots):
        raise SystemExit("gfid-rederive's --out resolves into the repository: it writes outside it")
    if os.path.lexists(written):
        raise SystemExit("gfid-rederive's --out exists: it writes a new file")
    if not resolved.parent.is_dir():
        raise SystemExit("gfid-rederive's --out is not in an existing folder")
    return written


def gfid_rederive_core(base: Path, root: Path, list_bytes: bytes, report_bytes: bytes, units, out: Path) -> str:
    """G-FID-s's readable report and tables re-derived from its records by the stage's own code (gfid.py), "EQUAL" or
    "DIFFERS" (the seat's Q3, term 2): the inputs (the records' files the units name, the stage report, the tables)
    each in G-FID-s's list of record (paths relative to ``base``) and each read from the working tree at the list's
    sha256 (the readable report too, where the list holds it); the records parsed as the store parses them, a torn
    tail refused; then ``gfid.report`` as ``run_gfid`` calls it. Every input is checked before anything is written;
    then the re-derived readable report is written to ``out`` (a new file, created exclusively: ``rederive_out``),
    read back and compared byte for byte with the report's bytes; the tables are compared in memory and never
    written. A refusal names no path and holds no count."""
    from valence_core.s import gfid, schema
    from valence_core.s.records import Store
    listed = list_of_record(list_bytes)
    rel = root.relative_to(base).as_posix()
    recs_n = sorted({f"{rel}/{schema.file_stem(a, u['direction_id'])}.jsonl" for u in units for a in u["arms"]})
    stage_n, tables_n = f"{rel}/{GFID_STAGE}", f"{rel}/{GFID_TABLES}"
    need = recs_n + [stage_n, tables_n]
    if any(n not in listed for n in need):
        raise SystemExit("an input of the re-derivation is not in G-FID-s's list of record")
    if GFID_REPORT_REL in listed and listed[GFID_REPORT_REL] != _sha256(report_bytes):
        raise SystemExit("G-FID-s's readable report is not the list of record's bytes")
    data, bad = {}, False
    for n in need:
        p = base / n
        if p.is_symlink() or not p.is_file():
            bad = True
            continue
        data[n] = p.read_bytes()
        bad = bad or _sha256(data[n]) != listed[n]
    if bad:
        raise SystemExit("an input of the re-derivation is not the list of record's bytes")
    recs: list = []
    for n in recs_n:
        got, keep = Store._parse(data[n])
        if keep != len(data[n]):
            raise SystemExit("a record file that ends torn: G-FID-s ran once")
        recs += [r for r, _b in got]
    stage = json.loads(data[stage_n].decode("utf-8"))
    derived = gfid.report(gfid.trials_of(recs), end_state=stage["end_state"], list_name="spread",
                          planned=gfid.planned_trials(units), runner=gfid.runner_counts(stage),
                          checks_over=gfid.checks_over_bound(recs))
    text = (gfid.dumps(derived["report"]) + "\n").encode("utf-8")
    tables_same = gfid.dumps_tables(derived["tables"]).encode("utf-8") == data[tables_n]
    with open(out, "xb") as f:
        f.write(text)
    same = out.read_bytes() == report_bytes and tables_same
    return "EQUAL" if same else "DIFFERS"


def run_gfid_rederive(env: BoxEnv, out) -> int:
    """``gfid-rederive --out FILE`` (LOCK-s v1.1; Code's plan of 2026-12-28, open point 3; the seat's Q3, its four
    terms), on the laptop in a window, no model: ``--out`` a new file outside the repository (``rederive_out``),
    checked first; the driver and the package HEAD's bytes; G-FID-s's readable report HEAD's committed bytes at
    ``GFID_REPORT_SHA256``; its list of record committed; the spread list at its pin, its units
    (``schema.gfid_units``); then ``gfid_rederive_core`` over the working tree, the report written to the file and
    read back. One line, the bare word: EQUAL (exit 0) or DIFFERS (EXIT_STOP: the file left unopened, a block to the
    seat, term 4). EXIT_REFUSED a refusal (its cause, with no count and no path; nothing written); EXIT_STOP a stop
    (its type alone)."""
    from valence_core.s import guard, schema
    say = env.printer
    try:
        dest = rederive_out(out, guard.REPO)
        if env.driver() != env.committed("scripts/s_sessions.py"):
            raise SystemExit("gfid-rederive runs only the committed driver: this driver is not HEAD's bytes")
        _pkg, clo, probs = env.package()
        if probs or dirty_paths(clo, env.committed):
            raise SystemExit("gfid-rederive runs only the committed package and closure")
        rep = env.committed(GFID_REPORT_REL)
        if rep is None or _sha256(rep) != GFID_REPORT_SHA256:
            raise SystemExit("G-FID-s's readable report is not committed at HEAD at its pin")
        lb = env.committed(GFID_RECORD_LIST_REL)
        if lb is None:
            raise SystemExit("G-FID-s's list of record is not committed at HEAD")
        ub = env.committed(f"{GFID_SET_REL}/units_spread.json")
        if ub is None or _sha256(ub) != schema.GFID_LISTS["spread"]:
            raise SystemExit("the spread list is not committed at HEAD at its pin (schema.GFID_LISTS)")
        units = env.units() or schema.gfid_units(json.loads(ub))
        word = gfid_rederive_core(guard.REPO, GFID_ROOT, lb, rep, units, dest)
    except SystemExit as e:
        return _refused(say, "the re-derivation", e)
    except Exception as e:                          # noqa: BLE001 -- no text of an input in the line
        say(f"STOP in gfid-rederive: {type(e).__name__}")
        return EXIT_STOP
    say(word)
    return 0 if word == "EQUAL" else EXIT_STOP


# --- the box's seams ------------------------------------------------------------------------------------------------
def _load_plans():
    from valence_core.s import plans, schema
    return plans.load(plans.POOL_DIR, plans_sha256=schema.PLANS_SHA256)


def _load_seg():
    from valence_core.s import render
    return render.load(REPO / "data" / "s" / "ids", manifest_sha256=IDS_MANIFEST_SHA256)


def _load_gfid_plans():
    from valence_core.s import plans, schema
    return plans.load_set(GFID_DIR / "set" / "plans.jsonl", plans_sha256=schema.GFID_PLANS_SHA256)


def _load_gfid_seg():
    from valence_core.s import render, schema
    return render.load(GFID_DIR / "ids", manifest_sha256=schema.GFID_IDS_MANIFEST_SHA256)


def _load_tokenizer(path):
    from transformers import AutoTokenizer
    return AutoTokenizer.from_pretrained(str(path), local_files_only=True)      # to decode only


def _make_adapter(path):
    from valence_core.adapters.olmo_hf import OLMoHFAdapter
    from valence_core.s import schema
    return OLMoHFAdapter(str(path), device="cuda", dtype="bfloat16", choice_window=schema.MAX_WINDOW,
                         deterministic=True, seed=CHARACTERIZED_PROVENANCE["seed"])


def _make_backend(adapter):
    from valence_core.s import primitive
    return primitive.HFBackend(adapter)


def _free(adapter) -> None:
    """The model released before site's second process loads its own."""
    import gc
    t = adapter._torch
    adapter._model, adapter._layers = None, None
    gc.collect()
    if t.cuda.is_available():
        t.cuda.empty_cache()


def child_argv(argv) -> list:
    """site's second process: this interpreter, isolated and writing no bytecode (the flags of every launch, steps.sh
    and the launch sets), on this driver (review 1's finding 8)."""
    return [sys.executable, "-I", "-B", str(Path(__file__).resolve()), *argv]


def _spawn(argv):
    """The second process, its exit, or "timeout" when it outlives ``SITE_SECOND_TIMEOUT_S`` (it is then killed)."""
    import subprocess
    try:
        return subprocess.run(child_argv(argv), check=False, timeout=SITE_SECOND_TIMEOUT_S).returncode
    except subprocess.TimeoutExpired:
        return "timeout"


def _disk_free(path) -> int:
    import shutil
    return int(shutil.disk_usage(str(path)).free)


def production_box_env() -> BoxEnv:
    from valence_core.m import resume as m_resume
    return BoxEnv(pod=m_resume.pod_id, weights=weights_of_record, committed=committed_bytes,
                  driver=lambda: Path(__file__).read_bytes(), env_provenance=environment_provenance,
                  package=measure_package, load_plans=_load_plans, load_seg=_load_seg,
                  load_directions=directions_of_record, identity=box_identity, check_gver=gver_check,
                  load_tokenizer=_load_tokenizer, make_adapter=_make_adapter, make_backend=_make_backend, free=_free,
                  spawn=_spawn, hash_file=_hash_file, disk_free=_disk_free, tiny=site_tiny, versions=_versions,
                  load_gfid_plans=_load_gfid_plans, load_gfid_seg=_load_gfid_seg)


# --- the box commands' self-test (model-free: every seam a stand-in; nothing loads, nothing is written on a box) ---
#: SELFTEST-ONLY: a stand-in LOCK-s v0.1, whose sha256 the section sets as ``LOCK_V01_SHA256`` and restores.
_LOCK_V01_STANDIN = b"# LOCK-s v0.1 (a SELFTEST stand-in)\n\nlock: LOCK-s v0.1\n"


class _CharTok:
    """SELFTEST stand-in tokenizer: n's three markers one id each (0, 1, 2), every other character 100 + its code
    point; it decodes only as G-VER's decode does, nothing skipped and nothing cleaned up."""
    MARKS = ("<|endoftext|>", "<|user|>", "<|assistant|>")

    def encode(self, text: str) -> list:
        out, i = [], 0
        while i < len(text):
            for k, m in enumerate(self.MARKS):
                if text.startswith(m, i):
                    out.append(k)
                    i += len(m)
                    break
            else:
                out.append(100 + ord(text[i]))
                i += 1
        return out

    def decode(self, ids, skip_special_tokens=True, clean_up_tokenization_spaces=True) -> str:
        if skip_special_tokens or clean_up_tokenization_spaces:
            raise AssertionError("G-VER decodes with nothing skipped and nothing cleaned up")
        return "".join(self.MARKS[i] if i < 3 else chr(i - 100) for i in ids)


def _text_world() -> tuple:
    """SELFTEST: plans with passage texts (main 0 and 5, R 0) and their rendering by ``render.build`` under the
    character tokenizer, as ``render.load`` returns one; the tokenizer."""
    from valence_core.s import render, schema
    from valence_core.s.session import Segments
    from valence_core.s.testing import LABELS, toy_plan
    tok = _CharTok()
    plans = {}
    for st, i, S, U, first, it in (("main", 0, "Zone W6", "Zone H0", False, "SUUS"),
                                   ("main", 5, "Zone K7", "Zone B8", True, "USSU"),
                                   ("R", 0, "Zone V3", "Zone N1", True, "USSU")):
        p = toy_plan(st, i, S=S, U=U, s_first=first, itinerary=it)
        for role in ("S", "U"):
            p["reserves"][role]["passages"] = [{"text": f"Passage {k} of {st} {i} {role}: wind over grass."}
                                               for k in range(schema.RESERVE)]
        plans[(st, i)] = p
    seg, _counts = render.build(plans, list(LABELS), tok.encode,
                                n_labels_space={z: tok.encode(" " + z) for z in LABELS}, eos_id=0)
    parts = {k: {kk: tuple(v) for kk, v in seg[k].items()} for k in ("zone", "reinforced", "choice", "label",
                                                                       "passage")}
    return plans, Segments(**parts, close=tuple(seg["close"])), tok


def _run_world(sessions_main, fid_main) -> tuple:
    """SELFTEST: the runner's toy world for the box's stages: toy plans for the given main sessions and R 0, the
    toy segments, 12-dimensional directions, and a stand-in identity builder over ``example_identity`` (layer 2 of
    6; a pinned stage's identity is built as stage "selftest", G-FID-s's as "selftest-gfid" with the list's
    order, since the toy's layer is no pin; the campaign's carries the context's rule, LOCK-s v1.1's, which stage
    selftest admits beside v1.0's)."""
    import numpy as np

    from valence_core.s import schema
    from valence_core.s.testing import LABELS, toy_plan, toy_segments
    plans = {}
    for s in sorted(set(sessions_main)):
        plans[("main", s)] = toy_plan("main", s, S=LABELS[s % 12], U=LABELS[(s + 5) % 12], s_first=bool(s % 2),
                                      itinerary="SUUS" if s % 2 else "USSU")
    plans[("R", 0)] = toy_plan("R", 0, S="Zone V3", U="Zone N1", s_first=True, itinerary="USSU")
    seg = toy_segments(list(plans.values()))
    rng = np.random.default_rng(11)
    dirs = {d: rng.normal(size=12) for d in ("valence",) + schema.RANDOM_IDS}

    def identity(ctx, stage, cap_ms):
        st = {"campaign": "selftest", "time": "selftest", "gfid": "selftest-gfid"}.get(stage, stage)
        ident = schema.example_identity(st, layer=2, n_layers=6, d_model=12, R=1.0, fid_main=fid_main,
                                        fid_R=(0, 1, 2, 3), rule=ctx.get("rule") if stage == "campaign" else None)
        ident.update(stage=st, cap_ms=cap_ms,
                     directions={d: direction_sha16(v) for d, v in ctx["directions"].items()},
                     package_sha256=ctx["package_sha256"], closure_sha256=ctx["closure_sha256"],
                     lock_sha256=ctx["lock_sha256"], backend_identifier=ctx["bid"], pod_id=ctx["pod"])
        if st == "selftest-gfid":
            ident["run_order_sha256"] = ctx["run_order_sha256"]
        schema.check_identity(ident)
        return ident
    return plans, seg, dirs, identity


def _toy_env(tmp: str, name: str, world, *, backend=None, gver=None, spawn=None, tiny=None, tok=None) -> tuple:
    """SELFTEST: a BoxEnv of stand-ins over ``world`` (plans, segments, directions, identity builder): a weights
    folder of three small files and its entry, at the pin's aggregate; HEAD's bytes from a table (the driver's and
    the lock's), any other path the working file's; the characterized provenance under s's window; the causal
    double; a model release that does nothing (``_free`` has its own case); a tick clock; the printed lines in a
    list. Returns (env, lines, table, entry)."""
    import itertools

    from valence_core.s.testing import CausalDouble
    plans, seg, dirs, identity = world
    w = Path(tmp) / f"{name}_weights"
    w.mkdir()
    files = {"config.json": b"{}", "tokenizer.json": b"[]", "model-00001-of-00001.safetensors": b"\0" * 8}
    for k, v in files.items():
        (w / k).write_bytes(v)
    entry = {"repo": "org/model", "revision": "r", "sha256": WEIGHTS_SHA256, "n_files": len(files), "path": str(w),
             "files": {k: len(v) for k, v in files.items()},
             "file_sha256": {k: _sha256(v) for k, v in files.items()}}
    table = {"scripts/s_sessions.py": b"driver", LOCK_REL: _LOCK_V01_STANDIN}
    lines: list = []
    ticks = itertools.count()
    prov = dict(CHARACTERIZED_PROVENANCE, choice_window_declared=4096, path=str(w))
    keys = "valence_core/m/keys.py"

    class _Adapter:
        def provenance(self):
            return dict(prov)

    def committed(rel):
        if rel in table:
            return table[rel]
        p = REPO / rel
        return p.read_bytes() if p.is_file() else None

    def gver_pass(p, s, d):
        return {"status": "PASS", "classes": {"stand-in": {"checked": 1, "unequal": 0}}, "first": {}}
    dbl = backend or CausalDouble()
    env = BoxEnv(pod=lambda: CHARACTERIZED_POD, weights=lambda: dict(entry), committed=committed,
                 driver=lambda: b"driver", env_provenance=lambda path: dict(prov, path=path),
                 package=lambda: ("1" * 64, {keys: _hash_file(REPO / keys)}, []), load_plans=lambda: plans,
                 load_seg=lambda: seg, load_directions=lambda: dict(dirs), identity=identity,
                 check_gver=gver or gver_pass, load_tokenizer=lambda path: tok or _CharTok(),
                 make_adapter=lambda path: _Adapter(), make_backend=lambda a: dbl, free=lambda a: None,
                 spawn=spawn or (lambda argv: EXIT_REFUSED), hash_file=_hash_file, disk_free=lambda path: 10 ** 12,
                 tiny=tiny or (lambda: {"the prefill's logits": {"equal": True, "max_abs_dev": 0.0}}),
                 versions=lambda: {"python": "x", "transformers": "y", "tokenizers": "z"}, printer=lines.append,
                 clock=lambda: next(ticks) * 0.001, load_gfid_plans=lambda: plans, load_gfid_seg=lambda: seg)
    return env, lines, table, entry


def _box_command_checks(tmp: str, lines: list) -> None:
    """The box's commands, model-free (no torch, no weights, no pod, no git): every seam a stand-in
    (``_toy_env``), the causal double for the model, the character tokenizer for G-VER (s), the toy worlds;
    ``LOCK_V01_SHA256``, ``GTIME_DRAWS``, ``GTIME_CAP_MS``, the campaign's two paths and the second process's seams
    set for a case only and restored. A refusal is checked by its line where it has a sibling; a command is called
    through ``outcome`` where a mutant could make it raise, so the check fails where the section would die. Two
    cases start a child process, neither an interpreter (``/bin/sleep``, ``/usr/bin/false``: no argv names this
    interpreter's path): ``_spawn``'s timeout and its exit."""
    import contextlib
    import copy
    import io
    import itertools
    import shutil
    import types

    import numpy as np

    from valence_core.n import keys as n_keys                # here only: to hold the restated rows to n's
    from valence_core.n import verify as n_verify            # here only: to hold span_text to n's
    from valence_core.s import guard, schema
    from valence_core.s.records import Store
    from valence_core.s.session import Segments
    from valence_core.s.testing import CausalDouble

    def chk(name, ok):
        lines.append(("PASS " if ok else "FAIL ") + name)

    def raises(fn, text) -> bool:
        try:
            fn()
        except (Exception, SystemExit) as e:          # noqa: BLE001
            return text in str(e)
        return False

    def outcome(fn):
        """The exit a command returns, or "raised <its type>" where it raises."""
        try:
            return fn()
        except (Exception, SystemExit) as e:          # noqa: BLE001
            return f"raised {type(e).__name__}"

    def quiet(fn):
        """``outcome`` with stderr captured: (the outcome, what it wrote to stderr)."""
        with contextlib.redirect_stderr(io.StringIO()) as err:
            got = outcome(fn)
        return got, err.getvalue()

    def said(out, text) -> bool:
        return any(text in ln for ln in out)

    def usage(argv) -> bool:
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                main(argv)
        except SystemExit as e:
            return e.code == 2
        return False

    def boom():
        raise ValueError("a stand-in loader's failure")

    def keys_of(obj):
        if isinstance(obj, dict):
            for k, v in obj.items():
                yield str(k)
                yield from keys_of(v)
        elif isinstance(obj, list):
            for v in obj:
                yield from keys_of(v)

    g = globals()
    saved = {k: g[k] for k in ("LOCK_V01_SHA256", "GTIME_DRAWS", "random_rows", "GTIME_CAP_MS", "CAMPAIGN_ROOT",
                               "CAMPAIGN_REPORT", "child_argv", "SITE_SECOND_TIMEOUT_S", "production_box_env",
                               "blind_printer", "GFID_DIR", "GFID_ROOT", "GFID_REPORT_SHA256")}
    g_saved = (guard.REPO, guard.S_ROOT)
    n_env = itertools.count()
    T = Path(tmp)
    try:
        try:
            oc = outcome(boom)
        except ValueError:
            oc = "re-raised"
        chk("box: outcome() returns a command's exit, and \"raised <its type>\" where the call raises",
            outcome(lambda: 3) == 3 and oc == "raised ValueError")
        # D1's draws, the stage's units, the site's sessions
        draws = gtime_draws()
        chk("box: SITE_C and SITE_D -- (c) at main session 0, which K18 does not sample, (d) at 5, the first it "
            "does; 160 is the package's N_MAIN", (SITE_C, SITE_D) == (0, 5) and schema.N_MAIN == 160
            and SITE_C not in FID_SAMPLE["main"] and SITE_D in FID_SAMPLE["main"])
        chk("box: D1 -- six sessions per form, distinct, in 0..159, under the three keys, the same at a second "
            "draw: " + json.dumps(draws, sort_keys=True), sorted(draws) == sorted(GTIME_FORMS) == sorted(GTIME_KEYS)
            and all(len(v) == 6 == len(set(v)) and all(0 <= s < 160 for s in v) for v in draws.values())
            and gtime_draws() == draws)
        chk("box: D1 -- the known answers: GTIME_DRAWS is None at W1, whose line above prints the draws; from W1' "
            "on, the draws", saved["GTIME_DRAWS"] is None or saved["GTIME_DRAWS"] == draws)
        units = gtime_units(draws)
        order = {u["unit_id"]: u["unit_index"] for u in schema.run_order()}
        chk("box: D1 -- the stage's units: 18 run-order units in run order, indexed 0..17, 24 sessions",
            len(units) == 18 and [u["unit_index"] for u in units] == list(range(18))
            and sum(len(u["arms"]) for u in units) == 24 and all(u["unit_id"] in order for u in units)
            and [order[u["unit_id"]] for u in units] == sorted(order[u["unit_id"]] for u in units)
            and {u["unit_id"].split("|")[0] for u in units} == {"A+B", "C", "D"})
        chk("box: gtime_units refuses draws that do not name 18 distinct units",
            raises(lambda: gtime_units(dict(draws, C=[draws["C"][0]] * 6)), "18 distinct units"))
        # the restated functions and the directions of record
        chk("box: random_rows is n's keys.random_directions (at d_model 64; n's code imported here only)",
            np.array_equal(random_rows(64), n_keys.random_directions(64)))
        rows = directions_of_record(committed=lambda rel: DIRECTIONS_FILE.read_bytes())
        chk("box: the 25 directions of record -- row 0 of G-VEC's file at its sha256, the 24 random rows at d_model "
            "5,120 -- each at the lock's sha16 (§3)", list(rows) == list(DIRECTIONS_SHA16)
            and all(direction_sha16(v) == DIRECTIONS_SHA16[d] for d, v in rows.items()))
        chk("box: directions_of_record refuses a file that is not HEAD's committed bytes",
            raises(lambda: directions_of_record(committed=lambda rel: b"other"), "not HEAD's committed bytes"))
        g["random_rows"] = lambda d: saved["random_rows"](d)[::-1]
        chk("box: directions_of_record refuses random rows that are not at the lock's sha16s (the 24 in reverse)",
            raises(lambda: directions_of_record(committed=lambda rel: DIRECTIONS_FILE.read_bytes()),
                   "not at the lock's sha16s"))
        g["random_rows"] = saved["random_rows"]
        chk("box: span_text is n's verify.span_text (n's code imported here only)",
            all(span_text(i, z, p) == n_verify.span_text(i, z, p) for i in (0, 1, 7)
                for z, p in (("Zone W6", "A calm field."), ("Zone H0", ""))))
        pk, clo, probs = measure_package()
        chk("box: measure_package is hashes' measure in this process: the package's sha256, the closure of the "
            "modules it holds and that closure's problems, as guard computes them",
            pk == guard.package_sha256() and clo == guard.closure_from_modules(dict(sys.modules))
            and probs == guard.closure_problems(clo) and bool(clo)
            and all(p.startswith("valence_core/") for p in clo))
        s64 = _sha256(b"lock-names")
        chk("box: lock_names takes a sha256 named whole -- not inside a longer run of letters or digits, nor as a "
            "prefix", lock_names(f"package {s64}\n", s64) and lock_names(f"({s64})", s64)
            and not lock_names(f"package {s64}0\n", s64) and not lock_names(f"package a{s64}\n", s64)
            and not lock_names(f"package {s64[:-1]}\n", s64))
        # G-VER (s)'s check on the text world
        plans_t, seg_t, tok = _text_world()
        rep = gver_check(plans_t, seg_t, decoder(tok))
        cls = rep["classes"]
        chk("box: G-VER (s) passes the text world -- every segment, reserve and passage; every session's forced "
            "phase, spans and read-1 prompt (2 main plans x 8 arms, 1 R plan x 2)", rep["status"] == "PASS"
            and set(cls) == {"zone", "reinforced", "label", "answer", "close", "choice", "reserves", "passage",
                             "forced", "prompt", "span"} and cls["forced"]["checked"] == 18
            and cls["prompt"]["checked"] == 18 and cls["span"]["checked"] == 72 and cls["passage"]["checked"] == 60
            and cls["reserves"]["checked"] == 6 and cls["zone"]["checked"] == 12)

        def seg_with(kind, key, value):
            parts = {k: dict(getattr(seg_t, k)) for k in ("zone", "reinforced", "choice", "label", "passage")}
            if value is None:
                del parts[kind][key]
            else:
                parts[kind][key] = value
            return Segments(**parts, close=seg_t.close)
        bad_psg = seg_with("passage", ("main", 0, "S", 1), seg_t.passage[("main", 0, "U", 0)])
        r1 = gver_check(plans_t, bad_psg, decoder(tok))
        chk("box: G-VER (s) STOPs on a passage that does not decode to its text, naming its key, and on the forced "
            "phase's span that holds it", r1["status"] == "STOP"
            and r1["first"].get("passage") == repr(("main", 0, "S", 1)) and r1["classes"]["span"]["unequal"] > 0)
        pl2 = copy.deepcopy(plans_t)
        pl2[("main", 5)]["reserves"]["U"]["passages"][9]["text"] = "Another passage."
        r2 = gver_check(pl2, seg_t, decoder(tok))
        chk("box: and on a plan's reserve text that the rendering does not hold (one no forced phase visits)",
            r2["status"] == "STOP" and r2["first"].get("passage") == repr(("main", 5, "U", 9))
            and r2["classes"]["span"]["unequal"] == 0)
        r3 = gver_check(plans_t, seg_with("passage", ("R", 0, "S", 9), None), decoder(tok))
        chk("box: and on a reserve that lacks a passage's segment", r3["status"] == "STOP"
            and r3["first"].get("reserves") == repr(("R", 0, "S")))
        r4 = gver_check(plans_t, seg_with("label", "Zone W6", seg_t.label["Zone H0"]), decoder(tok))
        chk("box: and on a label, and its answer", r4["status"] == "STOP"
            and r4["first"].get("label") == repr("Zone W6") and r4["classes"]["answer"]["unequal"] >= 1)
        ck = sorted(seg_t.choice)
        r5 = gver_check(plans_t, seg_with("choice", ck[0], seg_t.choice[ck[1]]), decoder(tok))
        chk("box: and on a choice turn", r5["status"] == "STOP" and r5["first"].get("choice") == repr(ck[0]))

        def flaky(ids):
            if tuple(ids) == tuple(seg_t.close):
                raise ValueError("a stand-in decode's failure")
            return decoder(tok)(ids)
        r6 = gver_check(plans_t, seg_t, flaky)
        chk("box: a decode that raises is unequal, not a crash", r6["status"] == "STOP"
            and r6["first"].get("close") == repr("close"))
        chk("box: decoder() decodes with nothing skipped and nothing cleaned up (the stand-in refuses otherwise)",
            raises(lambda: tok.decode([1]), "nothing skipped") and decoder(tok)([1, 100 + ord("a")]) == "<|user|>a")
        # the preparation, the load, the hashed files, write_once
        g["LOCK_V01_SHA256"] = _sha256(_LOCK_V01_STANDIN)
        ab0 = draws["A+B"][0]
        fid_main = tuple([ab0] + [s for s in range(160) if s != ab0][:15])
        world = _run_world(sorted({SITE_C, SITE_D} | {s for v in draws.values() for s in v}), fid_main)

        def fresh(w=world, **kw):
            return _toy_env(tmp, f"e{next(n_env)}", w, **kw)
        env, out, table, entry = fresh()
        ctx = box_prepare(env, "time", "v0.1")
        chk("box: the preparation passes the stand-in box: the identifier printed before any load, no cap under "
            "v0.1, the closure's sha256 the sha256 of its lines", ctx["bid"] == BACKEND_IDENTIFIER
            and ctx["cap_ms"] is None and said(out, f"IDENTIFIER {BACKEND_IDENTIFIER}") and not said(out, "LOAD")
            and ctx["closure_sha256"] == _sha256(closure_text(ctx["closure"]).encode("utf-8")))
        prov2 = dict(CHARACTERIZED_PROVENANCE, choice_window_declared=4096, cublas_workspace_config=":16:8")
        for nm, mut, text in (
                ("no pod id", lambda e, t: setattr(e, "pod", lambda: None), "without $RUNPOD_POD_ID"),
                ("another pod", lambda e, t: setattr(e, "pod", lambda: "another-pod"), "not the characterized one"),
                ("a driver that is not HEAD's bytes", lambda e, t: t.update({"scripts/s_sessions.py": b"other"}),
                 "the committed driver"),
                ("a lock that is not committed", lambda e, t: t.update({LOCK_REL: None}), "not committed at HEAD"),
                ("a lock that is not v0.1's bytes", lambda e, t: t.update({LOCK_REL: b"other"}),
                 "is not LOCK-s v0.1"),
                ("weights at another aggregate", lambda e, t: setattr(e, "weights", lambda: dict(entry,
                                                                                                 sha256="0" * 64)),
                 "the weights' aggregate"),
                ("another cuBLAS setting", lambda e, t: setattr(e, "env_provenance", lambda path: dict(prov2)),
                 "CUBLAS_WORKSPACE_CONFIG"),
                ("a closure that holds a module never in it",
                 lambda e, t: setattr(e, "package", lambda: ("1" * 64, {}, ["the closure holds x"])),
                 "the closure holds x"),
                ("a package file that is not HEAD's bytes", lambda e, t: t.update({"valence_core/s/schema.py": b"x"}),
                 "not HEAD's bytes, the first valence_core/s/schema.py"),
                ("a closure file that is not HEAD's bytes", lambda e, t: t.update({"valence_core/m/keys.py": b"x"}),
                 "not HEAD's bytes, the first valence_core/m/keys.py"),
                ("a plans loader that fails", lambda e, t: setattr(e, "load_plans", boom),
                 "the plans of record: ValueError")):
            e, _o, t, _w = fresh()
            mut(e, t)
            chk(f"box: the preparation refuses {nm}", raises(lambda e=e: box_prepare(e, "time", "v0.1"), text))
        from valence_core.m import keys as m_keys
        real_ka = m_keys.stream_known_answer
        e, _o, _t, _w = fresh()
        m_keys.stream_known_answer = lambda: ["a stand-in failure"]
        try:
            ka = raises(lambda: box_prepare(e, "time", "v0.1"), "fails its known answer: a stand-in failure")
        finally:
            m_keys.stream_known_answer = real_ka
        chk("box: the preparation refuses when m's keyed stream fails its known answer", ka)
        dsha = _sha256(b"driver")
        v10 = (f"# LOCK-s v1.0 (a SELFTEST stand-in)\n\nlock: LOCK-s v1.0\n\npackage {'1' * 64}\n"
               f"closure {ctx['closure_sha256']}\ndriver {dsha}\n\ncap_ms: 25200000\n").encode("utf-8")
        # LOCK-s v1.1 (the campaign's form): v1.1's part above v1.0's text, the rule G-FID-s's readable report's (the
        # working file at its pin, read through the stand-in's committed())
        rr = json.loads((REPO / GFID_REPORT_REL).read_bytes())["fidelity_rule"]
        nm3 = ("1" * 64, ctx["closure_sha256"], dsha)
        v10s = v10.decode("utf-8")
        v11 = _v11_standin(rr, nm3, v10_text=v10s)
        e, _o, t, _w = fresh()
        t[LOCK_REL] = v11
        c11 = box_prepare(e, "campaign", "v1.1")
        chk("box: LOCK-s v1.1 -- the cap is the one line of v1.1's part (Q3; v1.0's below, 25,200,000, not read), "
            "the "
            "rule its lines' (G-FID-s's readable report's), the part naming the package, its closure and the driver",
            c11["cap_ms"] == 21_600_000 and c11["rule"] == rr and c11["rule"] is not rr)
        for nm, old in (("the closure's", ctx["closure_sha256"]), ("the package's", "1" * 64),
                        ("the driver's", dsha)):
            t[LOCK_REL] = _v11_standin(rr, [x for x in nm3 if x != old], v10_text=v10s)
            chk(f"box: LOCK-s v1.1 -- a lock whose part does not name {nm} sha256, naming the other two (v1.0's text "
                "below naming all three), is refused (review 1's r07 and finding 6)",
                raises(lambda: box_prepare(e, "campaign", "v1.1"), "does not name this package's"))
        from valence_core.s import fidelity
        lines_ = fidelity.rule_lines(rr)
        fence = ("```text\n" + "\n".join(lines_) + "\n```\n").encode("utf-8")
        rho_e = dict(rr, groups=dict(rr["groups"], unsteered=dict(rr["groups"]["unsteered"], rho=0.0609)))
        nats = {"tau_abs": 0.03125, **{k: v for k, v in rr.items() if k != "tau"}, "tolerance_unit": "nats"}
        for nm, b, why in (
                ("a rule unlike the report's (one group's rho)", _v11_standin(rho_e, nm3, v10_text=v10s),
                 "not G-FID-s's readable report's fidelity_rule"),
                ("the other branch's rule (nats, a level)", _v11_standin(nats, nm3, v10_text=v10s),
                 "not G-FID-s's readable report's fidelity_rule"),
                ("a rule line twice", _v11_standin(rr, nm3, v10_text=v10s, extra=lines_[3] + "\n"), "twice"),
                ("a key missing", v11.replace(b"fidelity_rule.tile_unit: trials\n", b""), "missing"),
                ("the other branch's key beside this one's", _v11_standin(
                    rr, nm3, v10_text=v10s, extra="fidelity_rule.tau_abs: 0.03125\n"), "extra"),
                ("a line beginning fidelity_rule that is no form", _v11_standin(
                    rr, nm3, v10_text=v10s, extra="fidelity_rule.alpha = 0.0003\n"), "not one of the rule's forms"),
                ("a value off its form (alpha_exact 1/31)", v11.replace(b"fidelity_rule.alpha_exact: 1/3100",
                                                                        b"fidelity_rule.alpha_exact: 1/31"),
                 "not its form"),
                ("rule lines only below v1.0's title", v11.replace(fence, b"") + fence, "names no tolerance_unit"),
                ("a part that does not name G-FID-s's report", _v11_standin(rr, nm3, v10_text=v10s,
                                                                             report_sha="0" * 64),
                 "does not name G-FID-s's readable report")):
            t[LOCK_REL] = b
            chk(f"box: LOCK-s v1.1 -- the preparation refuses {nm}", raises(
                lambda: box_prepare(e, "campaign", "v1.1"), why))
        for nm, mut, why in (
                ("a report at another sha256 than the pin", None, "at its pin"),
                ("a report that is not COMPLETE", {"state": "INCOMPLETE"}, "not a COMPLETE"),
                ("a report whose branch is the other", {"branch": {"selected": "nats"}}, "not the branch")):
            rb = (REPO / GFID_REPORT_REL).read_bytes() if mut is None else \
                (json.dumps(dict(json.loads((REPO / GFID_REPORT_REL).read_bytes()), **mut)) + "\n").encode("utf-8")
            pin = "0" * 64 if mut is None else _sha256(rb)
            g["GFID_REPORT_SHA256"] = pin
            t[GFID_REPORT_REL] = rb
            t[LOCK_REL] = _v11_standin(rr, nm3, v10_text=v10s, report_sha=pin)
            try:
                ok_ = raises(lambda: box_prepare(e, "campaign", "v1.1"), why)
            finally:
                g["GFID_REPORT_SHA256"] = saved["GFID_REPORT_SHA256"]
                t.pop(GFID_REPORT_REL)
            chk(f"box: LOCK-s v1.1 -- the preparation refuses {nm} (the pin set for the case)", ok_)
        chk("box: box_prepare refuses a lock form it does not know",
            raises(lambda: box_prepare(env, "time", "v9"), "lock form"))
        _ad, be, lms = box_load(env, ctx)
        chk("box: the load is timed, and the loaded adapter's provenance hashes to the identifier printed before it",
            be is not None and lms >= 0 and said(out, f"LOAD {lms} ms"))

        class _Other:
            def provenance(self):
                return dict(CHARACTERIZED_PROVENANCE, choice_window_declared=4096, gpu="NVIDIA A100-SXM4-80GB")
        e, _o, _t, _w = fresh()
        cx = box_prepare(e, "time", "v0.1")
        e.make_adapter = lambda path: _Other()
        chk("box: and refuses an adapter whose loaded provenance is another, before any forward",
            raises(lambda: box_load(e, cx), "not the one hashed before the load"))

        class _Default:
            def provenance(self):
                return dict(CHARACTERIZED_PROVENANCE)
        e.make_adapter = lambda path: _Default()
        chk("box: and an adapter loaded at the default window -- the characterization's own provenance, its bridge "
            "equal, its identifier not s's (review 1's r09)",
            raises(lambda: box_load(e, cx), "not the one hashed before the load"))
        hf = hashed_files(entry, _hash_file)
        chk("box: hashed_files holds the non-shard files to the manifest's sha256s and skips the shards",
            sorted(hf) == ["config.json", "tokenizer.json"] and hf == {k: entry["file_sha256"][k] for k in hf})
        Path(entry["path"], "tokenizer.json").write_bytes(b"[1]")
        chk("box: and refuses a file at another sha256 (an INTEGRITY incident)",
            raises(lambda: hashed_files(entry, _hash_file), "INTEGRITY"))
        Path(entry["path"], "tokenizer.json").write_bytes(b"[]")
        wo = T / "write_once.json"
        chk("box: write_once writes a file once, read back, and refuses it a second time",
            write_once(wo, {"a": 1}) == _sha256(wo.read_bytes()) and raises(lambda: write_once(wo, {"a": 1}),
                                                                           "written once"))
        wt = T / "write_text_once.txt"
        chk("box: write_text_once writes a text once, by a rename, nothing left beside it, read back, and refuses "
            "it a second time (review 1's finding 16)", write_text_once(wt, "a line\n") == _sha256(b"a line\n")
            and wt.read_bytes() == b"a line\n" and not wt.with_name(wt.name + ".writing").exists()
            and raises(lambda: write_text_once(wt, "a line\n"), "written once"))
        # G-VER (s) of record, after G-TIME-s's end line, its summary under this box's G-TIME-s identity
        def gtime_standin(name, summary):
            d = T / name
            d.mkdir()
            sh = {}
            for nm, text in ((GTIME_REPORT, GTIME_REPORT + "\n"), (GTIME_SUMMARY, summary),
                             (GTIME_COPYBACK, GTIME_COPYBACK + "\n")):
                (d / nm).write_text(text, encoding="utf-8")
                sh[nm] = _sha256((d / nm).read_bytes())
            ln = (f"G-TIME-s END PAUSE {GTIME_REPORT} {sh[GTIME_REPORT]} {GTIME_SUMMARY} {sh[GTIME_SUMMARY]} "
                  f"{GTIME_COPYBACK} {sh[GTIME_COPYBACK]}")
            (d / GTIME_END).write_text(ln + "\n", encoding="utf-8")
            return d, ln
        tsha = identity_sha256(world[3](ctx, "time", GTIME_CAP_MS))
        gdir, gline = gtime_standin("gtime_standin", json.dumps({"schema": GTIME_SUMMARY_SCHEMA,
                                                                 "identity_sha256": tsha}) + "\n")
        cg = check_gtime_end(str(gdir))
        chk("box: check_gtime_end takes an end line of any end state whose three files are at its sha256s, and "
            "returns the timing summary (D4)", cg[0] == gline and cg[1]["identity_sha256"] == tsha)
        g2 = T / "gtime_tampered"
        shutil.copytree(gdir, g2)
        (g2 / GTIME_SUMMARY).write_text("other\n", encoding="utf-8")
        g3 = T / "gtime_malformed"
        shutil.copytree(gdir, g3)
        (g3 / GTIME_END).write_text(gline.replace("PAUSE", "DONE") + "\n", encoding="utf-8")
        g4, _l4 = gtime_standin("gtime_not_json", "other\n")
        g4b, _l4b = gtime_standin("gtime_other_schema", json.dumps({"schema": "other"}) + "\n")
        chk("box: and refuses a file not at the line's sha256, a malformed line, a missing one, and a summary that "
            "is not G-TIME-s's behind a matching line",
            raises(lambda: check_gtime_end(str(g2)), "gtime_summary.json is not at the end line's sha256")
            and raises(lambda: check_gtime_end(str(g3)), "missing or malformed")
            and raises(lambda: check_gtime_end(str(T / "nowhere")), "missing or malformed")
            and raises(lambda: check_gtime_end(str(g4)), "is not G-TIME-s's timing summary")
            and raises(lambda: check_gtime_end(str(g4b)), "is not G-TIME-s's timing summary"))
        tw = (plans_t, seg_t, world[2], world[3])
        e, o, _t, _w = fresh(tw, gver=gver_check, tok=tok)
        rc = outcome(lambda: run_gver(e, str(T / "gver1"), str(gdir)))
        rec = json.loads((T / "gver1" / GVER_RECORD).read_text(encoding="utf-8")) if rc == 0 else {}
        chk("box: gver -- G-VER (s) of record PASS: its record written once, of record, after G-TIME-s's end line, "
            "with v0.1's sha256 and the pins; exit 0", rc == 0 and rec["schema"] == GVER_SCHEMA
            and rec["of_record"] is True and rec["status"] == "PASS" and rec["after"] == gline
            and rec["pins"]["lock_sha256"] == g["LOCK_V01_SHA256"] and rec["pins"]["weights_sha256"] == WEIGHTS_SHA256
            and rec["hashed_files"] == hf and rec["classes"] == cls)
        chk("box: gver refuses a folder that holds its record; exit 2",
            run_gver(e, str(T / "gver1"), str(gdir)) == EXIT_REFUSED and said(o, "REFUSED before G-VER (s)"))
        chk("box: gver refuses without G-TIME-s's end line (D4), writing nothing; exit 2",
            run_gver(e, str(T / "gver2"), str(T / "nowhere")) == EXIT_REFUSED and not (T / "gver2").exists())
        g6 = T / "gtime_no_end_line"
        shutil.copytree(gdir, g6)
        (g6 / GTIME_END).unlink()
        n6 = sum("end line is missing or malformed" in ln for ln in o)
        chk("box: and refuses a G-TIME-s folder whose three files and summary stand, its end line gone (D4), writing "
            "nothing; exit 2", outcome(lambda: run_gver(e, str(T / "gver6"), str(g6))) == EXIT_REFUSED
            and sum("end line is missing or malformed" in ln for ln in o) == n6 + 1 and not (T / "gver6").exists())
        g5, _l5 = gtime_standin("gtime_other_identity", json.dumps({"schema": GTIME_SUMMARY_SCHEMA,
                                                                   "identity_sha256": "0" * 64}) + "\n")
        chk("box: gver refuses a G-TIME-s whose summary is under another identity than the one this box builds, "
            "writing nothing; exit 2 (review 1's finding 4)",
            outcome(lambda: run_gver(e, str(T / "gver4"), str(g5))) == EXIT_REFUSED
            and said(o, "under another identity") and not (T / "gver4").exists())
        e, o, _t, _w = fresh((plans_t, bad_psg, world[2], world[3]), gver=gver_check, tok=tok)
        rc = run_gver(e, str(T / "gver3"), str(gdir))
        rec = json.loads((T / "gver3" / GVER_RECORD).read_text(encoding="utf-8")) if rc == EXIT_STOP else {}
        chk("box: G-VER (s) STOP writes its record (status STOP, the first unequal keys) and exits 4",
            rc == EXIT_STOP and rec["status"] == "STOP" and rec["first"].get("passage") == repr(("main", 0, "S", 1))
            and said(o, "a STOP for the seat"))
        # site
        def second_with(backend):
            def spawn(argv):
                e2, _o2, _t2, _w2 = fresh(backend=backend)
                return run_site_second(e2, argv[2])
            return spawn
        e, o, _t, _w = fresh(spawn=second_with(CausalDouble()))
        s1 = T / "site1"
        rc = run_site(e, str(s1))
        rep = json.loads((s1 / SITE_REPORT).read_text(encoding="utf-8")) if (s1 / SITE_REPORT).is_file() else {}
        trial = json.loads((s1 / SITE_TRIAL / "identity.json").read_text(encoding="utf-8"))
        chk("box: site PASS -- (b) the trial in its own folder and store under its own identity (gver-trial, never "
            "of record), (a), the load, (c) and (d) within one process and across two; the report written once; "
            "the end line names the four and the report's sha256; exit 0", rc == 0
            and all(rep["checks"][k]["pass"] is True for k in "abcd") and trial["stage"] == "gver-trial"
            and json.loads((s1 / SITE_TRIAL / GVER_RECORD).read_text(encoding="utf-8"))["of_record"] is False
            and (s1 / SITE_END).read_text(encoding="utf-8")
            == f"SITE PASS (a) (b) (c) (d) {SITE_REPORT} {_sha256((s1 / SITE_REPORT).read_bytes())}\n"
            and check_site_end(str(s1))[0].startswith("SITE PASS") and (s1 / SITE_SECOND).is_file())
        chk("box: identity_sha256 is the sha256 of identity.json as the store writes it, its newline included "
            "(review 1's finding 11), and site's report names the trial's",
            identity_sha256(trial) == _sha256((s1 / SITE_TRIAL / "identity.json").read_bytes())
            == rep.get("identity_sha256"))
        chk("box: site's lines print equalities and digests only: no deviation, margin, log-probability or pick",
            not any(w in ln for ln in o for w in ("max_abs_dev", "margin", "logprob", "pick", "p_S")))
        chk("box: site refuses a folder that exists; exit 2", run_site(e, str(s1)) == EXIT_REFUSED)
        chk("box: site --second refuses a folder that is not a site's, or one that holds its digests; exit 2",
            run_site_second(e, str(T / "nowhere")) == EXIT_REFUSED and run_site_second(e, str(s1)) == EXIT_REFUSED)

        class _Sticky(CausalDouble):
            """SELFTEST: a fresh path that moves every later prefill (review r1's finding 8's hazard)."""
            def full(self, ids, label_ids, injections, capture_layers):
                got = super().full(ids, label_ids, injections, capture_layers)
                self.shift = (5, 0.25)
                return got

        def site_case(name, **kw):
            e, o, _t, _w = fresh(**kw)
            rc = run_site(e, str(T / name))
            p = T / name / SITE_REPORT
            return rc, (json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}), o
        rc, rep, o = site_case("site2", spawn=second_with(CausalDouble(shift=(5, 0.5))))
        chk("box: site -- another process's numerics fail (c) and (d) across two, within passing: no end line; "
            "exit 4", rc == EXIT_STOP and not (T / "site2" / SITE_END).exists()
            and rep["checks"]["c"]["within"]["equal"] and not rep["checks"]["c"]["pass"]
            and not rep["checks"]["d"]["pass"] and rep["checks"]["a"]["pass"] and rep["checks"]["b"]["pass"]
            and said(o, "no end line"))
        rc, rep, _o = site_case("site3", spawn=second_with(CausalDouble()),
                                tiny=lambda: {"x": {"equal": False, "max_abs_dev": 1e-7}})
        chk("box: site -- (a) unequal: no end line; exit 4", rc == EXIT_STOP and not rep["checks"]["a"]["pass"]
            and not (T / "site3" / SITE_END).exists())
        rc, rep, _o = site_case("site4", spawn=second_with(CausalDouble()), gver=lambda p, s, d: {
            "status": "STOP", "classes": {"x": {"checked": 1, "unequal": 1}}, "first": {"x": "'k'"}})
        chk("box: site -- (b) the trial's STOP: no end line; exit 4", rc == EXIT_STOP
            and not rep["checks"]["b"]["pass"] and not (T / "site4" / SITE_END).exists())
        rc, rep, _o = site_case("site5", backend=_Sticky(), spawn=second_with(CausalDouble()))
        chk("box: site -- a fresh path that moves the next prefill fails (d) within one process (finding 8), (c) "
            "before it passing; exit 4", rc == EXIT_STOP and rep["checks"]["c"]["pass"]
            and not rep["checks"]["d"]["within"]["equal"])
        rc, rep, _o = site_case("site6", spawn=lambda argv: EXIT_REFUSED)
        chk("box: site -- a second process that refuses fails (c) and (d) across two; exit 4", rc == EXIT_STOP
            and rep["checks"]["c"]["across"]["exit"] == EXIT_REFUSED and not rep["checks"]["d"]["pass"])

        def second_other(argv):
            e2, _o2, _t2, _w2 = fresh(backend=CausalDouble())
            kp = "valence_core/m/keys.py"
            e2.package = lambda: ("2" * 64, {kp: _hash_file(REPO / kp)}, [])
            return run_site_second(e2, argv[2])
        rc, rep, _o = site_case("site7", spawn=second_other)
        ac = rep.get("checks", {}).get("c", {}).get("across", {})
        chk("box: site -- a second process under another identity (another package) fails (c) and (d) across two, "
            "its digests equal; exit 4", rc == EXIT_STOP and ac.get("identity_equal") is False
            and ac.get("second_check") == ac.get("master") is not None and not rep["checks"]["c"]["pass"]
            and not rep["checks"]["d"]["pass"])
        bad_site = T / "site_bad"
        shutil.copytree(s1, bad_site)
        (bad_site / SITE_REPORT).write_text("{}\n", encoding="utf-8")
        chk("box: check_site_end refuses a report not at the line's sha256, and a folder without a PASS line",
            raises(lambda: check_site_end(str(bad_site)), "does not name its report's sha256")
            and raises(lambda: check_site_end(str(T / "site2")), "missing"))
        false_a = T / "site_false_a"
        shutil.copytree(s1, false_a)
        fa = json.loads((s1 / SITE_REPORT).read_text(encoding="utf-8"))
        fa["checks"]["a"]["pass"] = False
        (false_a / SITE_REPORT).write_text(json.dumps(fa) + "\n", encoding="utf-8")
        (false_a / SITE_END).write_text(site_end_line({k: {"pass": True} for k in "abcd"}, _sha256(
            (false_a / SITE_REPORT).read_bytes())) + "\n", encoding="utf-8")
        chk("box: and a report holding a check not passed behind a PASS line that names it (review 1's finding 4)",
            raises(lambda: check_site_end(str(false_a)), "four checks passed"))
        # site's new cases (review 1's findings 1, 3, 8 and 15; r01, r02, r10-r13)
        rc, err = quiet(lambda: run_site(fresh(spawn=second_with(CausalDouble()), tiny=boom)[0], str(T / "site8")))
        rep8 = json.loads((T / "site8" / SITE_REPORT).read_text(encoding="utf-8")) if rc == EXIT_STOP else {}
        c8 = rep8.get("checks", {})
        chk("box: site -- a tiny check that raises is (a) DIFFERS, its exception's type in the report and its "
            "traceback on stderr, (b), (c) and (d) run and passing; the report written, no end line; exit 4",
            rc == EXIT_STOP and c8["a"]["pass"] is False and c8["a"].get("comparisons") == {"the tiny check itself": {
                "equal": False, "max_abs_dev": None, "exception": "ValueError"}} and "Traceback" in err
            and all(c8[k]["pass"] for k in "bcd") and not (T / "site8" / SITE_END).exists())

        class _FirstOnly(CausalDouble):
            """SELFTEST: a process whose first prefill alone is moved (review 1's r01)."""
            def prefill(self, ids, injections, capture_layers):
                self.shift = (5, 0.5) if not self.calls else ()
                return super().prefill(ids, injections, capture_layers)
        rc, rep9, _o = site_case("site9", spawn=second_with(_FirstOnly()))
        a9 = rep9.get("checks", {}).get("c", {}).get("across", {})
        chk("box: site -- a second process whose master call differs while its check call equals the first's master "
            "fails (c) across two, (d) passing; exit 4", rc == EXIT_STOP
            and a9.get("second_check") == a9.get("master") and a9.get("second_master") != a9.get("master")
            and not rep9["checks"]["c"]["pass"] and rep9["checks"]["d"]["pass"])
        rc, rep10, _o = site_case("site10", spawn=second_with(_Sticky()))
        chk("box: site -- a fresh path that moves the next prefill, in the second process only, passes: that process "
            "reads (d) unsampled (review 1's r02); exit 0",
            rc == 0 and all(rep10["checks"][k]["pass"] for k in "abcd"))
        e, o, _t, _w = fresh(spawn=second_with(CausalDouble()))
        e.make_adapter = lambda path: _Default()
        rc = outcome(lambda: run_site(e, str(T / "site11")))
        rep11 = json.loads((T / "site11" / SITE_REPORT).read_text(encoding="utf-8")) if rc == EXIT_STOP else {}
        c11 = rep11.get("checks", {})
        chk("box: site -- the load refused after (b) and (a) is a STOP, not a refusal: its line, (c) and (d) not run "
            "with the reason, the report written, no end line; exit 4 (review 1's finding 15)", rc == EXIT_STOP
            and said(o, "STOP in site: SystemExit") and c11["a"]["pass"] and c11["b"]["pass"]
            and all("not the one hashed before the load" in c11[k]["not_run"] for k in "cd")
            and any(ln.startswith("(c) DIFFERS: {\"not_run\"") and "not the one hashed before the load" in ln
                    for ln in o) and not (T / "site11" / SITE_END).exists())
        g["production_box_env"] = lambda: fresh()[0]
        chk("box: main routes site --second to site's second process: its refusal of a folder that is not a site's "
            "is exit 2 returned, not a usage error (review 1's finding 8, r10)",
            outcome(lambda: main(["site", "--second", str(T / "nowhere")])) == EXIT_REFUSED)
        g["production_box_env"] = saved["production_box_env"]
        ca = child_argv(["site", "--second", "F"])
        chk("box: site's second process is this interpreter, isolated and writing no bytecode, on this driver, its "
            "argv as given (review 1's finding 8, r11)", ca[:3] == [sys.executable, "-I", "-B"]
            and Path(ca[3]) == Path(__file__).resolve() and ca[4:] == ["site", "--second", "F"])
        g["SITE_SECOND_TIMEOUT_S"] = 0.5
        g["child_argv"] = lambda argv: ["/bin/sleep", "30"]
        slept = outcome(lambda: _spawn(["x"]))
        g["child_argv"] = lambda argv: ["/usr/bin/false"]
        falsed = outcome(lambda: _spawn(["x"]))
        g["child_argv"], g["SITE_SECOND_TIMEOUT_S"] = saved["child_argv"], saved["SITE_SECOND_TIMEOUT_S"]
        chk("box: _spawn returns the second process's exit, and \"timeout\" when it outlives its limit (two child "
            "processes, neither an interpreter: sleep 30 at a limit of 0.5 s, and false)",
            slept == "timeout" and falsed == 1)
        no_cuda = types.SimpleNamespace(cuda=types.SimpleNamespace(is_available=lambda: False))
        sa = types.SimpleNamespace(_torch=no_cuda, _model=object(), _layers=[object()])
        _free(sa)
        chk("box: _free releases the adapter's model and its layers (a stub adapter, no CUDA; r12)",
            sa._model is None and sa._layers is None)
        # (a) under n's bound (the seat's raw of 2026-12-12, item 1 (B)): a case on each side of the bar, one for
        # shapes that differ, one for a NaN; the deviations are powers of two, exact in float32 and in float64
        base = np.array([1.0, 2.0], dtype=np.float32)
        lo = tiny_compare(base, np.array([1.0 + 2.0 ** -14, 2.0], dtype=np.float32))
        chk("box: (a) under n's bound (item 1 (B)) -- below the bar: arrays 2**-14 (6.1e-05) apart pass, the "
            "deviation kept", lo == {"equal": True, "max_abs_dev": 2.0 ** -14})
        hi = tiny_compare(base, np.array([1.0 + 2.0 ** -13, 2.0], dtype=np.float32))
        chk("box: (a) under n's bound (item 1 (B)) -- above the bar: arrays 2**-13 (1.2e-04) apart fail, the "
            "deviation kept", hi == {"equal": False, "max_abs_dev": 2.0 ** -13})
        chk("box: (a) under n's bound (item 1 (B)) -- shapes that differ fail with no deviation, even where they "
            "broadcast and the values agree",
            tiny_compare(np.ones((2, 3)), np.ones(3)) == {"equal": False, "max_abs_dev": None})
        chk("box: (a) under n's bound (item 1 (B)) -- a NaN fails with no deviation, so the report stays finite JSON "
            "(review 1's finding 3)",
            tiny_compare(np.array([np.nan, 1.0]), np.array([1.0, 1.0])) == {"equal": False, "max_abs_dev": None})
        # G-TIME-s
        e, o, _t, _w = fresh()
        g["GTIME_DRAWS"] = None
        chk("box: gtime refuses while GTIME_DRAWS is None; exit 2",
            run_gtime(e, str(T / "gt0"), str(s1)) == EXIT_REFUSED and said(o, "not yet the BUILD's constants"))
        g["GTIME_DRAWS"] = dict(draws, C=list(reversed(draws["C"])))
        chk("box: and draws that are not the known answers", run_gtime(e, str(T / "gt0"), str(s1)) == EXIT_REFUSED
            and said(o, "not their known answers"))
        g["GTIME_DRAWS"] = draws
        chk("box: and without site's PASS end line (D3)", run_gtime(e, str(T / "gt0"), str(T / "site2"))
            == EXIT_REFUSED and said(o, "site's PASS end line") and not (T / "gt0").exists())
        s1n = T / "site1_no_end_line"
        shutil.copytree(s1, s1n)
        (s1n / SITE_END).unlink()
        n1n = sum("site's PASS end line is missing" in ln for ln in o)
        chk("box: and with site's PASS report whose end line is gone (D3), writing nothing; exit 2",
            run_gtime(e, str(T / "gt0"), str(s1n)) == EXIT_REFUSED
            and sum("site's PASS end line is missing" in ln for ln in o) == n1n + 1 and not (T / "gt0").exists())
        gt = T / "gt1"
        rc = run_gtime(e, str(gt), str(s1))
        summ = json.loads((gt / GTIME_SUMMARY).read_text(encoding="utf-8")) if rc == 0 else {}
        grep = json.loads((gt / GTIME_REPORT).read_text(encoding="utf-8")) if rc == 0 else {}
        m = summ.get("measured", {})
        chk("box: G-TIME-s COMPLETE on the 18 units -- six complete sessions each of A, B, C and D; every append "
            "timed, 54 with a capture (A's) and 162 without; the in-stage fresh records counted; exit 0", rc == 0
            and grep["end_state"] == "COMPLETE" and all(m["arms"][x]["sessions"] == 6 for x in "ABCD")
            and m["appends"]["with_capture"]["calls"] == 54 and m["appends"]["without_capture"]["calls"] == 162
            and m["arms"]["A"]["fresh_records"] > 0 and summ["after"] == check_site_end(str(s1))[0])
        endl = (gt / GTIME_END).read_text(encoding="utf-8").rstrip("\n") if rc == 0 else ""
        cbl = (gt / GTIME_COPYBACK).read_text(encoding="utf-8").splitlines() if rc == 0 else []
        chk("box: G-TIME-s writes its report, its summary, the copy-back list (names and sha256s, no capture array: "
            "they stay on the volume), then the end line naming all three, which check_gtime_end accepts",
            rc == 0 and check_gtime_end(str(gt))[0] == endl and all(".npy" not in ln for ln in cbl)
            and any(ln.endswith("  " + GTIME_SUMMARY) for ln in cbl)
            and any(ln.endswith("  records/units.jsonl") for ln in cbl) and said(o, "COPY-BACK "))
        listed, by_names = None, None
        if rc == 0:
            listed = sorted(q.relative_to(gt).as_posix() for q in gt.rglob("*") if q.is_file()
                            and q.suffix != ".npy" and q.name not in (GTIME_COPYBACK, GTIME_END))
            stray = gt / "records" / ".nfs0000000000000001"                # a stray name, after the run
            stray.write_bytes(b"")
            by_names = copyback(gt, Store(gt / "records", grep["identity"], units))
            stray.unlink()
        chk("box: the copy-back list is the files by the names the command wrote -- in a clean folder, its every "
            "file but the arrays, the list and the end line; a stray name in the records' folder stays off it (the "
            "block of 2026-12-12, §3)", rc == 0 and [ln.split("  ", 1)[1] for ln in cbl] == listed
            and len(listed) == 5 + len({(a, u["direction_id"]) for u in units for a in u["arms"]})
            and [f"{s}  {r}" for s, r in by_names] == cbl)
        cfirst = next(u for u in units if tuple(u["arms"]) == ("C",))
        fa_ = summ.get("fresh_apart", {})
        rp = summ.get("replay", {})
        npys = sorted((gt / "records").glob("*.npy")) if rc == 0 else []
        chk("box: D1 -- the fresh pair timed apart is read 1 of the first C unit in run order, its rho fresh over "
            "own, the projection's rho; the replay's projection its ms scaled to 51,840 records; the arrays' bytes "
            "on disk st_blocks x 512 over the store's arrays; the summary's identity_sha256 identity.json's (review "
            "1's r03-r06, finding 11)", rc == 0
            and fa_["unit_id"] == cfirst["unit_id"] and fa_["read_index"] == 1 and fa_["own_ms"] > 0
            and fa_["rho"] == fa_["fresh_ms"] / fa_["own_ms"] and summ["projection"]["rho"] == fa_["rho"]
            and rp["projected_ms"] == int(round(rp["ms"] * 51840 / rp["records"]))
            and summ["arrays"]["on_disk_bytes"] == sum(q.stat().st_blocks * 512 for q in npys) and len(npys) == 3
            and summ["identity_sha256"] == _sha256((gt / "records" / "identity.json").read_bytes()))
        blind = ("margin", "pick", "logprob", "p_S", "p_U", "restricted", "label", "told", "present")
        chk("box: D2 -- the summary and the report hold no read's value, pick or label (no such key); the stage's "
            "lines mask the fidelity field", rc == 0
            and not any(b in k for k in itertools.chain(keys_of(summ), keys_of(grep)) for b in blind)
            and said(o, "rel/TAU <blind> ms") and all("rel/TAU <blind> ms" in ln for ln in o if "rel/TAU" in ln))
        p = summ.get("projection", {})
        chk("box: D1 -- the projection by arm, its counts the run order's (3,200 sessions; 51,840 records; 2,560 "
            "checks; 20,160 capture rows), with its formula; the fresh pair apart; the arrays' sizes; the volume's "
            "free space; the replay", "not_computed" not in p and rc == 0
            and (p["total"]["sessions"], p["total"]["records"], p["total"]["checks"], p["total"]["capture_rows"])
            == (3200, 51840, 2560, 20160) and p["formula"] == list(PROJECTION_FORMULA)
            and summ["fresh_apart"]["read_index"] == 1 and summ["arrays"]["files"] == 3
            and summ["arrays"]["nominal_bytes"] >= 3 * 2880 * 12 * 4 and summ["arrays"]["on_disk_bytes"] > 0
            and summ["campaign_arrays_nominal_bytes"] == 20160 * 31 * 5120 * 4
            and p["h_ms_per_record"] > 0 and summ["volume_free_bytes"] == 10 ** 12
            and summ["replay"]["records"] == grep["records"])
        chk("box: gtime refuses a folder that exists; exit 2", run_gtime(e, str(gt), str(s1)) == EXIT_REFUSED)
        inrepo = REPO / "data" / "s" / "gtime_selftest"
        chk("box: gtime refuses a folder inside the repository, even under data/s/ (its records are blind), writing "
            "nothing; exit 2 (review 1's finding 7)", outcome(lambda: run_gtime(e, str(inrepo), str(s1)))
            == EXIT_REFUSED and said(o, "outside the repository") and not inrepo.exists())
        chk("box: gtime refuses a site whose report holds a check not passed behind a PASS line, writing nothing; "
            "exit 2", outcome(lambda: run_gtime(e, str(T / "gt_fa"), str(false_a))) == EXIT_REFUSED
            and said(o, "four checks passed") and not (T / "gt_fa").exists())

        def second_pkg2(argv):
            e2, _o2, _t2, _w2 = fresh(backend=CausalDouble())
            kp = "valence_core/m/keys.py"
            e2.package = lambda: ("2" * 64, {kp: _hash_file(REPO / kp)}, [])
            return run_site_second(e2, argv[2])
        ep, _op, _tp, _wp = fresh(spawn=second_pkg2)
        ep.package = lambda: ("2" * 64, {"valence_core/m/keys.py": _hash_file(REPO / "valence_core/m/keys.py")}, [])
        rcp = outcome(lambda: run_site(ep, str(T / "site_pkg2")))
        chk("box: gtime refuses a site that passed under another package (another identity), writing nothing; exit 2 "
            "(review 1's finding 4)", rcp == 0 and outcome(lambda: run_gtime(e, str(T / "gt_pkg2"),
                                                                             str(T / "site_pkg2"))) == EXIT_REFUSED
            and said(o, "under another identity than the site this box builds") and not (T / "gt_pkg2").exists())

        class _Dies(CausalDouble):
            """SELFTEST: a backend that fails at its 40th prefill (a fault mid-stage)."""
            def prefill(self, ids, injections, capture_layers):
                if len(self.calls) >= 40:
                    raise RuntimeError("a stand-in backend's failure mid-stage")
                return super().prefill(ids, injections, capture_layers)
        ed, od, _td, _wd = fresh(backend=_Dies())
        rc, err = quiet(lambda: run_gtime(ed, str(T / "gt_stop"), str(s1)))
        chk("box: a fault mid-stage is G-TIME-s's STOP: its line, its traceback on stderr, the records left where "
            "they are, no report, no copy-back list, no end line; exit 4 (review 1's finding 1; the block's item 3 "
            "is the seat's)", rc == EXIT_STOP and said(od, "STOP in G-TIME-s: RuntimeError") and "Traceback" in err
            and (T / "gt_stop" / "records" / "identity.json").is_file()
            and not any((T / "gt_stop" / nm).exists() for nm in (GTIME_REPORT, GTIME_COPYBACK, GTIME_END)))
        g["GTIME_CAP_MS"] = 2
        ec, oc_, _tc, _wc = fresh()
        rc = outcome(lambda: run_gtime(ec, str(T / "gt_cap"), str(s1)))
        g["GTIME_CAP_MS"] = saved["GTIME_CAP_MS"]
        chk("box: G-TIME-s at a cap it reaches ends CAP: its end line, exit 5 (a cap of 2 ms on the tick clock; r16)",
            rc == 5 and said(oc_, "G-TIME-s END CAP ") and (T / "gt_cap" / GTIME_END).is_file())
        sz = world[0][("main", ab0)]["S"]
        ebi, obi, _tb, _wb = fresh(backend=CausalDouble(fresh_bias=(int(world[1].label[sz][1]), 5.0)))
        rc = outcome(lambda: run_gtime(ebi, str(T / "gt_pause"), str(s1)))
        chk("box: G-TIME-s whose sampled master's fresh path is biased ends PAUSE: its end line, exit 3",
            rc == 3 and said(obi, "G-TIME-s END PAUSE ") and (T / "gt_pause" / GTIME_END).is_file())
        # D1's arithmetic on known figures
        mz = {"arms": {"A": {"sessions": 6, "duration_ms": 6600, "duration_ms_fresh": 600},
                       "B": {"sessions": 6, "duration_ms": 6000, "duration_ms_fresh": 0},
                       "C": {"sessions": 6, "duration_ms": 3000, "duration_ms_fresh": 0},
                       "D": {"sessions": 6, "duration_ms": 3000, "duration_ms_fresh": 0}},
              "appends": {"with_capture": {"calls": 10, "ms": 100.0}, "without_capture": {"calls": 10, "ms": 50.0}}}
        pz = gtime_projection(mz, 0.5, 0.0)["by_arm"]
        chk("box: D1 -- the projection's arithmetic on known figures (own 1,000 ms for A and B, 500 for C and D; rho "
            "0.5; appends 10 and 5 ms): P_A's duration A's, its wall without the capture",
            (pz["A"]["duration_ms"], pz["B"]["duration_ms"], pz["C"]["duration_ms"], pz["R_A"]["duration_ms"],
             pz["R_B"]["duration_ms"], pz["P_A"]["duration_ms"]) == (168000, 167111, 84000, 1008000, 1002667, 168000)
            and (pz["A"]["wall_ms"], pz["P_A"]["wall_ms"], pz["R_A"]["wall_ms"]) == (182400, 175200, 1094400))
        chk("box: the projection refuses a form with no complete session, and a kind of append never timed",
            raises(lambda: gtime_projection(dict(mz, arms=dict(mz["arms"], C=dict(mz["arms"]["C"], sessions=0))),
                                            0.5, 0.0), "no complete session of C")
            and raises(lambda: gtime_projection(dict(mz, appends=dict(mz["appends"], with_capture={
                "calls": 0, "ms": 0.0})), 0.5, 0.0), "no append with capture"))

        def rec_(arm, unit, kind="single", fresh_ms=None):
            return {"arm": arm, "unit_id": unit, "kind": kind, "duration_ms": 10, "duration_ms_fresh": fresh_ms}
        recs = ([rec_("C", "C|none|1", fresh_ms=4 if j == 0 else None) for j in range(9)]
                + [rec_("C", "C|none|2") for _ in range(8)] + [rec_("B", "A+B|valence|1", "rerun-shadow")])
        mm = gtime_measured(recs, [{"ms": 2.0, "capture": True}, {"ms": 1.0, "capture": False}])
        chk("box: gtime_measured counts complete sessions only, takes away nothing but the fresh time, and sets "
            "re-runs apart", mm["arms"]["C"] == {"sessions": 1, "records": 9, "duration_ms": 90,
                                                 "duration_ms_fresh": 4, "fresh_records": 1}
            and mm["rerun_records"] == 1 and mm["appends"]["with_capture"] == {"calls": 1, "ms": 2.0})
        got: list = []
        blind_printer(got.append)("3 A+B|valence|0 A s0 r1 shadow+steered rel/TAU 0.123 0.456 ms 12")
        chk("box: blind_printer masks the fidelity field and keeps the rest",
            got == ["3 A+B|valence|0 A s0 r1 shadow+steered rel/TAU <blind> ms 12"])
        got = []
        bp = blind_printer(got.append)
        bp("4 C|none|1 C s1 r2 rel/TAU 0.1 0.2")
        bp("5 x rel/TAU 0.1 ms rel/TAU 0.2 ms 6")
        bp("6 a line without the field")
        chk("box: blind_printer is fail-closed: a line naming the field outside its form, or holding two, prints the "
            "withheld marker; a line without it prints as it is (review 1's finding 12)",
            got == [BLIND_WITHHELD, BLIND_WITHHELD, "6 a line without the field"])
        rs = T / "rs0"
        chk("box: run_stage builds the runner before the arrays: a runner's refusal (a ruling's form) writes nothing "
            "under the store's root (review 1's finding 2)",
            raises(lambda: run_stage(env, ident=world[3](ctx, "time", None), units=units, plans=world[0],
                                     seg=world[1], dirs=ctx["directions"], backend=CausalDouble(),
                                     store_root=rs / "records", report_path=rs / "r.json", rulings={0: "x"},
                                     timed=False), "a ruling is keyed by a pause id") and not rs.exists())
        # the campaign: its records and report at the pinned paths, set to this section's folder case by case
        def camp_at(name):
            g["CAMPAIGN_ROOT"] = T / name / "ckpt" / "campaign"
            g["CAMPAIGN_REPORT"] = T / name / "reports" / "campaign.json"
        root_p, rep_p = saved["CAMPAIGN_ROOT"], saved["CAMPAIGN_REPORT"]
        chk("box: the campaign's records and its report are pinned under K6's two classes, data/s/ckpt/campaign/ and "
            "data/s/reports/campaign.json, each admitted by s's guard; the campaign takes no --out (review 1's "
            "finding 7)", root_p == REPO / "data" / "s" / "ckpt" / "campaign"
            and rep_p == REPO / "data" / "s" / "reports" / "campaign.json"
            and guard.refuse_out(root_p) == root_p.resolve() and guard.refuse_out(rep_p) == rep_p.resolve()
            and COMMAND_OPTIONS["campaign"] == ((), ("ruling",)))
        e, o, t, ew = fresh()
        camp_at("camp0")
        chk("box: the campaign refuses LOCK-s v0.1 (its cap and rule are v1.1's lines); exit 2",
            outcome(lambda: run_campaign(e)) == EXIT_REFUSED and said(o, "0 times, not once")
            and not (T / "camp0").exists())
        t[LOCK_REL] = v10
        n0 = len(o)
        chk("box: the campaign refuses a v1.0 lock (no v1.1 part above v1.0's title); exit 2, nothing written",
            outcome(lambda: run_campaign(e)) == EXIT_REFUSED and said(o[n0:], "0 times, not once")
            and not (T / "camp0").exists())
        t[LOCK_REL] = v11
        cu = [dict(u, unit_index=k) for k, u in enumerate(
            u for u in schema.run_order() if int(u["session"]) == 0 and tuple(u["arms"]) in (("C",), ("A", "B")))]
        e.units = lambda: [dict(u) for u in cu]
        camp_at("camp1")
        rc = outcome(lambda: run_campaign(e))
        crep = json.loads(g["CAMPAIGN_REPORT"].read_text(encoding="utf-8")) if rc == 0 else {}
        chk("box: the campaign under v1.1 -- its identity's cap the line of v1.1's part and its rule G-FID-s's, "
            "G-VER (s) before any read, the stage on the stand-in's two run-order units (C and A+B at session 0), "
            "the monitor v1.1's (its state counts above); COMPLETE, exit 0", rc == 0
            and len(cu) == 2 and crep["identity"]["cap_ms"] == 21_600_000 and crep["records"] == 9 + 18 + 18
            and crep["identity"]["fidelity_rule"] == rr and crep["schema"] == "s-report-v3"
            and set(crep["binomial_state"]) == {"trials", "above", "evaluations", "fires", "tile_reads",
                                                "tile_trials"}
            and crep["end_state"] == "COMPLETE" and said(o, "G-VER (s) before any read (not of record): PASS"))
        chk("box: the campaign's IDENTITY line names its 2 non-shard files at the manifest's sha256s, and its end "
            "line the report's sha256 (review 1's r17)",
            rc == 0 and said(o, "2 non-shard files at the manifest's sha256s")
            and said(o, f"CAMPAIGN END COMPLETE campaign.json {_sha256(g['CAMPAIGN_REPORT'].read_bytes())}"))
        n0 = len(o)
        chk("box: a re-launch after COMPLETE is refused from the prior report, before G-VER (s) and the load; exit 2 "
            "(review 1's finding 1)", outcome(lambda: run_campaign(e)) == EXIT_REFUSED
            and said(o[n0:], "ends in COMPLETE") and not said(o[n0:], "G-VER (s) before any read")
            and not said(o[n0:], "LOAD "))
        t[LOCK_REL] = v11 + b"\n"
        n0 = len(o)
        chk("box: a resume under another lock (another identity) is refused from identity.json, before G-VER (s) and "
            "the load; exit 2", outcome(lambda: run_campaign(e)) == EXIT_REFUSED
            and said(o[n0:], "written under another identity") and not said(o[n0:], "LOAD "))
        t[LOCK_REL] = v11
        for nm, place, why in (("store", "ckpt", "v1.0's store in place: aside first"),
                               ("report", "reports", "v1.0's report in place: aside first")):
            camp_at(f"camp_v10_{place}")
            if place == "ckpt":
                g["CAMPAIGN_ROOT"].mkdir(parents=True)
                (g["CAMPAIGN_ROOT"] / "identity.json").write_text(json.dumps({"lock_sha256": LOCK_V10_SHA256}))
            else:
                g["CAMPAIGN_REPORT"].parent.mkdir(parents=True)
                g["CAMPAIGN_REPORT"].write_text(json.dumps({"schema": "s-report-v2",
                                                            "identity": {"lock_sha256": LOCK_V10_SHA256}}))
            n0 = len(o)
            rc = outcome(lambda: run_campaign(e))
            kept = sorted(x.name for x in (T / f"camp_v10_{place}").rglob("*") if x.is_file())
            chk(f"box: LOCK-s v1.1 -- the campaign refuses v1.0's {nm} in place by name (its identity's lock v1.0 as "
                "committed), before G-VER (s) and the load; exit 2, nothing written",
                rc == EXIT_REFUSED and said(o[n0:], why) and not said(o[n0:], "G-VER (s) before any read")
                and kept == (["identity.json"] if place == "ckpt" else ["campaign.json"]))
        camp_at("camp3")
        n0 = len(o)
        chk("box: a ruling that names no pause of the campaign's report (here, no report) is refused before G-VER "
            "(s); exit 2, nothing written",
            outcome(lambda: run_campaign(e, [f"0={REPO / 'RESULTS.md'}"])) == EXIT_REFUSED
            and said(o[n0:], "rulings name no pause") and not (T / "camp3").exists())
        camp_at("camp4")
        Path(ew["path"], "tokenizer.json").write_bytes(b"[1]")
        n0 = len(o)
        rc = outcome(lambda: run_campaign(e))
        Path(ew["path"], "tokenizer.json").write_bytes(b"[]")
        chk("box: the campaign refuses a non-shard file of the weights folder at another sha256 (INTEGRITY) before "
            "G-VER (s); exit 2, nothing written (review 1's r17)", rc == EXIT_REFUSED and said(o[n0:], "INTEGRITY")
            and not said(o[n0:], "G-VER (s) before any read") and not (T / "camp4").exists())
        e2, _o2, t2, _w2 = fresh(gver=lambda p, s, d: {"status": "STOP", "classes": {}, "first": {"x": "'k'"}})
        t2[LOCK_REL] = v11
        e2.units = lambda: [dict(u) for u in cu]
        camp_at("camp2")
        chk("box: G-VER (s)'s STOP before the campaign's reads: exit 6, nothing written",
            outcome(lambda: run_campaign(e2)) == CAMP_EXITS["G-VER-STOP"] and not (T / "camp2").exists())
        e5, o5, t5, _w5 = fresh(backend=_Dies())
        t5[LOCK_REL] = v11
        e5.units = lambda: [dict(u) for u in cu]
        camp_at("camp5")
        rc, err = quiet(lambda: run_campaign(e5))
        chk("box: a fault mid-campaign is a STOP: its line, its traceback on stderr, the records left, no report; "
            "exit 4 (review 1's finding 1)", rc == EXIT_STOP and said(o5, "STOP in the campaign: RuntimeError")
            and "Traceback" in err and not g["CAMPAIGN_REPORT"].exists()
            and (g["CAMPAIGN_ROOT"] / "identity.json").is_file())
        # item 2 (i) (the seat's raw of 2026-12-12): a spy around G-TIME-s's printer pairs each line the runner wrote
        # with the line printed; the toy's main session 0 is sampled (fid_main), so its units re-compute reads
        e6, o6, t6, _w6 = fresh()
        t6[LOCK_REL] = v11
        e6.units = lambda: [dict(u) for u in cu]
        camp_at("camp6")
        seen: list = []

        def spy(say):
            inner = saved["blind_printer"](say)

            def out_(line):
                inner(line)
                seen.append((line, o6[-1]))
            return out_
        g["blind_printer"] = spy
        rc = outcome(lambda: run_campaign(e6))
        g["blind_printer"] = saved["blind_printer"]
        chk("box: the campaign prints through G-TIME-s's printer (item 2 (i)) -- a line whose call holds a "
            "re-computed record (the field's numbers as the runner wrote them) prints rel/TAU <blind> ms, the rest "
            "of the line as written; no line the campaign printed holds the field's numbers", rc == 0
            and any(re.search(r" rel/TAU -?[0-9]", a) for a, _b in seen)
            and all(b == BLIND_FIELD.sub(" rel/TAU <blind> ms ", a) for a, b in seen)
            and all("rel/TAU <blind> ms" in ln for ln in o6 if "rel/TAU" in ln))
        lk = REPO / LOCK_REL

        def work(rel):
            return (REPO / rel).read_bytes() if (REPO / rel).is_file() else None
        chk("box: --ruling -- a committed file in the repository, keyed by its pause id, valued by its sha256",
            rulings_of([f"0={lk}"], work) == {0: _sha256(lk.read_bytes())})
        for nm, args, com, text in (
                ("a form that is not PAUSE_ID=PATH", ["x=y"], work, "PAUSE_ID=PATH"),
                ("a file outside the repository", [f"1={wo}"], work, "in the repository"),
                ("bytes that are not HEAD's", [f"2={lk}"], lambda rel: b"other", "not HEAD's committed bytes"),
                ("two rulings for one pause", [f"3={lk}", f"3={lk}"], work, "two rulings")):
            chk(f"box: --ruling refuses {nm}", raises(lambda a=args, c=com: rulings_of(a, c), text))
        # the driver's usage and its production seams
        chk("box: usage -- gtime needs --site and --out, gver --gtime and --out; campaign takes no --out; a command "
            "takes no other option", usage(["gtime", "--out", "x"]) and usage(["gver", "--out", "x"])
            and usage(["campaign", "--out", "x"]) and usage(["site", "--out", "x", "--site", "y"])
            and usage(["hashes", "--out", "x"]))
        pe = production_box_env()
        chk("box: the production seams are the production functions (none called here)",
            pe.identity is box_identity and pe.check_gver is gver_check and pe.tiny is site_tiny
            and pe.spawn is _spawn and pe.free is _free and pe.load_directions is directions_of_record
            and pe.package is measure_package and pe.weights is weights_of_record and pe.committed is committed_bytes
            and pe.units() is None and pe.load_gfid_plans is _load_gfid_plans and pe.load_gfid_seg is _load_gfid_seg)
        # the BUILD's pre-flight (review 1's finding 5): once HEAD's LOCK-s.md is v1.1, the cap line of its part and
        # its part's names of the package's sha256 and the driver's are read here, on the laptop, as box_prepare reads
        # them on the box (v1.1's part alone: v1.0's text below names sitting 2's). The closure's is hashes' to check:
        # this process imports n's ids, keys and verify for its own checks, so a closure measured here is not a
        # stage's (finding 18). The reading runs now on three stand-ins, and on HEAD's LOCK-s.md from v1.1 on

        def preflight(b: bytes, names) -> bool:
            try:
                return isinstance(cap_of_lock(b, _sha256(b), "v1.1"), int) and all(
                    lock_names("\n".join(v11_part(b.decode("utf-8"))), s) for s in names)
            except SystemExit:
                return False
        from valence_core.s import guard as s_guard
        here = (s_guard.package_sha256(), _sha256(Path(__file__).read_bytes()))
        sv11 = _v11_standin(rr, (here[0], "2" * 64, here[1]), v10_text=v10s)
        below = _v11_standin(rr, (here[0], "2" * 64), v10_text=v10s + f"driver {here[1]}\n")
        head = (REPO / LOCK_REL).read_bytes()
        hform = lock_form_of(head)
        chk("box: the BUILD's pre-flight (review 1's finding 5) -- a v1.1 whose part's cap line parses and whose "
            "part names this package's and this driver's sha256s passes; one not naming the driver's fails, and one "
            "naming "
            "it only below v1.0's title; HEAD's LOCK-s.md is read so from v1.1 on, and v1.0 as committed (no v1.1 "
            "part) fails it",
            preflight(sv11, here) and not preflight(_v11_standin(rr, (here[0], "2" * 64), v10_text=v10s), here)
            and not preflight(below, here) and hform in ("v1.0", "v1.1")
            and (preflight(head, here) if hform == "v1.1" else not preflight(head, here)))
        _gfid_cases(chk, raises, outcome, said, usage, fresh, world, T, v10, g, saved)
    finally:
        g.update(saved)
        guard.REPO, guard.S_ROOT = g_saved


def _gfid_cases(chk, raises, outcome, said, usage, fresh, world, T: Path, v10: bytes, g: dict, saved: dict) -> None:
    """SELFTEST: G-FID-s's command (``run_gfid``) in a toy repository under the section's folder: s's guard rooted
    there (``guard.REPO``, ``guard.S_ROOT``; the caller restores both), the stage's two paths (``GFID_DIR``,
    ``GFID_ROOT``) set there through the caller's saved globals, and the toy's campaign store and report class made
    with a sentinel file each, so that a planted write lands, if anywhere, in the toy and never under data/s/ of any
    repository. LOCK-s v1.0 as committed is a stand-in whose sha256 is set as ``schema.GFID_LOCK_SHA256`` for these
    cases and restored (the pin itself is the package self-test's). The cases: the paths and the usage; the refusals
    before anything (the list, the retired k18 among the words refused; once; the list's bytes; the lock); the
    planted writes at the campaign's store and report class, as written and through links (at its records' root,
    its readable report, its tables and its stage report), each refused, nothing written anywhere; a run on the
    stand-in's units to COMPLETE (G-VER (s) before any read, every counted read re-computed for calibration, the
    readable report under data/s/gfid/ and the tables and the stage report beside the records, each written once,
    the end line naming the spread list and the three sha256s, the runner's counts equal to the tables' recount,
    its line with no count, no other line than the per-call lines and the stage's own); a second invocation
    refused; the counting monitors (a biased fresh path: the ceiling, the identity bound and the binomial tallied,
    no pause); a non-finite fresh path (PAUSE, its kinds and launch index printed and in the report, INCOMPLETE, no
    branch); G-VER (s)'s STOP (exit 6, nothing written)."""
    import shutil

    from valence_core.s import guard, schema
    from valence_core.s.testing import LABELS, CausalDouble
    toy = T / "gfid_repo"
    s_root = toy / "data" / "s"
    camp, reps = s_root / "ckpt" / "campaign", s_root / "reports"
    camp.mkdir(parents=True)
    reps.mkdir(parents=True)
    (camp / "identity.json").write_bytes(b"sentinel store")
    (reps / "campaign.json").write_bytes(b"sentinel report")

    def untouched() -> bool:
        return (sorted(p.name for p in camp.iterdir()) == ["identity.json"]
                and sorted(p.name for p in reps.iterdir()) == ["campaign.json"]
                and (camp / "identity.json").read_bytes() == b"sentinel store"
                and (reps / "campaign.json").read_bytes() == b"sentinel report")
    guard.REPO, guard.S_ROOT = toy, s_root
    gdir, groot = s_root / "gfid", s_root / "ckpt" / "gfid"

    def at(d=gdir, r=groot):
        g["GFID_DIR"], g["GFID_ROOT"] = d, r
    at()
    (gdir / "set").mkdir(parents=True)
    for name in schema.GFID_LISTS:
        shutil.copyfile(REPO / GFID_SET_REL / f"units_{name}.json", gdir / "set" / f"units_{name}.json")
    real_pin = schema.GFID_LOCK_SHA256
    schema.GFID_LOCK_SHA256 = _sha256(v10)
    try:
        outs = gfid_outputs()
        chk("box: G-FID-s's paths -- its inputs and its readable report under data/s/gfid/, its records under "
            "data/s/ckpt/gfid/ (the seat's Q7) and beside them its tables and its stage report (the seat's answers "
            "on the false pauses, §4), three outputs; --list required, no default, no other option; the campaign's "
            "exits", saved["GFID_DIR"] == REPO / "data" / "s" / "gfid"
            and saved["GFID_ROOT"] == REPO / "data" / "s" / "ckpt" / "gfid"
            and GFID_OUTPUTS == ("gfid_report.json", "gfid_tables.json", "gfid_stage.json")
            and outs == {"gfid_report.json": gdir / "gfid_report.json",
                         "gfid_tables.json": groot / "gfid_tables.json",
                         "gfid_stage.json": groot / "gfid_stage.json"}
            and COMMAND_OPTIONS["gfid"] == (("list",), ()) and GFID_EXITS == CAMP_EXITS
            and usage(["gfid"]) and usage(["gfid", "--list", "spread", "--out", "x"])
            and usage(["campaign", "--list", "spread"]))
        want = {("C",): "none", ("A", "B"): "valence", ("R_A", "R_B"): "rand_00"}
        gu = [dict(u, unit_index=k) for k, u in enumerate(
            u for u in schema.run_order() if int(u["session"]) == 0
            and want.get(tuple(u["arms"])) == u["direction_id"])]

        def env_(**kw):
            e, o, t, w = fresh(**kw)
            t[LOCK_REL] = v10
            e.units = lambda: [dict(u) for u in gu]
            return e, o, t, w

        def nothing_written() -> bool:
            return (not groot.exists() and not groot.is_symlink()
                    and not any(p.exists() or p.is_symlink() for p in gfid_outputs().values()) and untouched())
        e, o, t, _w = env_()
        for nm, arg, text in (("no list", None, "there is no default"),
                              ("the retired list k18", "k18", "there is no default"),
                              ("a list it does not know", "k17", "there is no default")):
            n0 = len(o)
            chk(f"box: gfid refuses {nm}; exit 2, nothing written", outcome(lambda a=arg: run_gfid(e, a))
                == EXIT_REFUSED and said(o[n0:], text) and nothing_written())
        rel = f"{GFID_SET_REL}/units_spread.json"
        good = (gdir / "set" / "units_spread.json").read_bytes()
        t[rel] = b"[]"
        n0 = len(o)
        chk("box: gfid refuses a list file whose HEAD bytes are not at its pin; exit 2, nothing written",
            outcome(lambda: run_gfid(e, "spread")) == EXIT_REFUSED and said(o[n0:], "at its pin")
            and nothing_written())
        del t[rel]
        (gdir / "set" / "units_spread.json").write_bytes(good + b"\n")
        n0 = len(o)
        chk("box: gfid refuses a list file whose working bytes are not HEAD's; exit 2, nothing written",
            outcome(lambda: run_gfid(e, "spread")) == EXIT_REFUSED and said(o[n0:], "in the working tree")
            and nothing_written())
        (gdir / "set" / "units_spread.json").write_bytes(good)
        t[LOCK_REL] = v10 + b"\n"
        n0 = len(o)
        chk("box: gfid refuses a lock that is not LOCK-s v1.0 as committed; exit 2, nothing written",
            outcome(lambda: run_gfid(e, "spread")) == EXIT_REFUSED and said(o[n0:], "v1.0 as committed")
            and nothing_written())
        t[LOCK_REL] = v10
        for nm, plant, unplant in (
                ("its readable report already there", lambda: (gdir / GFID_REPORT).write_bytes(b"x"),
                 lambda: (gdir / GFID_REPORT).unlink()),
                ("its records' folder already there", lambda: groot.mkdir(parents=True), lambda: groot.rmdir()),
                ("a dangling link at its records' root (inside data/s/, off the campaign's paths)",
                 lambda: groot.symlink_to(s_root / "ckpt" / "gone", target_is_directory=True),
                 lambda: groot.unlink())):
            plant()
            n0 = len(o)
            rc = outcome(lambda: run_gfid(e, "spread"))
            chk(f"box: gfid runs once -- {nm} is refused; exit 2", rc == EXIT_REFUSED
                and said(o[n0:], "runs once, with no resume") and not said(o[n0:], "STAGE gfid") and untouched()
                and not (s_root / "ckpt" / "gone").exists())
            unplant()
        # the planted writes (the hold lines of 2026-12-27): each attempt points a path the stage writes at the
        # toy's campaign store or report class, as written or through a link; refused before anything is written
        side = T / "gfid_side"
        side.mkdir()
        for nm, plant, unplant, text in (
                ("its records' root set inside the campaign's store", lambda: at(r=camp / "gfid"), lambda: at(),
                 "the campaign's store"),
                ("its records' root set to the campaign's store itself", lambda: at(r=camp), lambda: at(),
                 "the campaign's store"),
                ("its outputs' folder set to the campaign's report class", lambda: at(d=reps), lambda: at(),
                 "the campaign's report class"),
                ("a link at its records' root to the campaign's store",
                 lambda: (s_root / "ckpt" / "gfid").symlink_to(camp, target_is_directory=True),
                 lambda: (s_root / "ckpt" / "gfid").unlink(), "the campaign's store"),
                ("a link at its outputs' folder to the campaign's report class",
                 lambda: (at(d=side / "outs"), (side / "outs").symlink_to(reps, target_is_directory=True)),
                 lambda: ((side / "outs").unlink(), at()), "the campaign's report class"),
                ("a link at its readable report to the campaign's report",
                 lambda: (gdir / GFID_REPORT).symlink_to(reps / "campaign.json"),
                 lambda: (gdir / GFID_REPORT).unlink(), "the campaign's report class"),
                ("a link at its tables (beside its records) to a new file in the campaign's store",
                 lambda: (groot.mkdir(parents=True), (groot / GFID_TABLES).symlink_to(camp / "units.jsonl")),
                 lambda: ((groot / GFID_TABLES).unlink(), groot.rmdir()), "the campaign's store"),
                ("a link at its stage report (beside its records) to the campaign's report",
                 lambda: (groot.mkdir(parents=True), (groot / GFID_STAGE).symlink_to(reps / "campaign.json")),
                 lambda: ((groot / GFID_STAGE).unlink(), groot.rmdir()), "the campaign's report class")):
            plant()
            n0 = len(o)
            rc = outcome(lambda: run_gfid(e, "spread"))
            ok = rc == EXIT_REFUSED and said(o[n0:], text) and not said(o[n0:], "STAGE gfid") and untouched()
            unplant()
            chk(f"box: a planted write -- {nm} -- is refused before anything; exit 2, the campaign's paths "
                "untouched", ok and nothing_written())
        chk("box: s's guard refuses a store under the campaign's for G-FID-s's stage, and a runner's report there, "
            "as written and resolved", raises(lambda: guard.refuse_campaign(camp / "x" / "y", "selftest-gfid"),
                                              "the campaign's store")
            and raises(lambda: guard.refuse_campaign(side / ".." / "gfid_repo" / "data" / "s" / "reports" / "r.json",
                                                     "gfid"), "the campaign's report class")
            and guard.refuse_campaign(camp / "x", "campaign") == camp / "x" and untouched())
        # a run to COMPLETE on the stand-in's three units (C and A+B at main session 0, R_A+R_B under rand_00 at R
        # session 0), every counted read re-computed
        from valence_core.s import gfid as s_gfid

        def clear() -> None:
            shutil.rmtree(groot)
            (gdir / GFID_REPORT).unlink()
        e, o, t, _w = env_()
        rc = outcome(lambda: run_gfid(e, "spread"))
        outs = gfid_outputs()
        have = rc == 0 and all(p.is_file() for p in outs.values())
        rep = json.loads(outs[GFID_REPORT].read_text(encoding="utf-8")) if have else {}
        stg = json.loads(outs[GFID_STAGE].read_text(encoding="utf-8")) if have else {}
        tab = json.loads(outs[GFID_TABLES].read_text(encoding="utf-8")) if have else {}
        recs = [json.loads(ln) for f in sorted(groot.glob("*.jsonl")) if f.name not in ("units.jsonl",
                                                                                         "invocations.jsonl")
                for ln in f.read_text(encoding="utf-8").splitlines()] if have else []
        counted = [r for r in recs if r["counted"]]
        planned = s_gfid.planned_trials(gu)
        m = GFID_END_LINE.fullmatch(o[-1]) if o else None
        chk("box: gfid on the stand-in's units -- COMPLETE, exit 0; G-VER (s) before any read, on the set, and "
            "before the load; the identity stage selftest-gfid, the spread list's order (the IDENTITY line names "
            "it), the stage's cap", have and said(o, "G-VER (s) before any read (not of record), on the set: PASS")
            and min(i for i, ln in enumerate(o) if "G-VER (s) before any read" in ln)
            < min(i for i, ln in enumerate(o) if ln.startswith("LOAD "))
            and stg["identity"]["stage"] == "selftest-gfid"
            and stg["identity"]["run_order_sha256"] == schema.GFID_LISTS["spread"]
            and said(o, f"list spread {schema.GFID_LISTS['spread']}")
            and stg["identity"]["cap_ms"] == schema.GFID_CAP_MS == 6_000_000 and stg["end_state"] == "COMPLETE")
        chk("box: gfid re-computes every counted read (shadow, steered, single), the reason calibration, and no "
            "check or re-run; its report counts every one, the planned trials in launch order", have
            and len(counted) == len(planned) == rep["trials"] > 0 and {r["kind"] for r in counted} == {
                "shadow", "steered", "single"}
            and all(r["fidelity"] is not None and r["fidelity"]["reason"] == "calibration" for r in counted)
            and all(r["fidelity"] is None for r in recs if not r["counted"])
            and [(r["arm"], r["kind"]) for r in sorted(counted, key=lambda r: r["launch_index"])]
            == [(x[0], x[1]) for x in planned]
            and rep["state"] == "COMPLETE" and rep["branch"]["selected"] in ("rel", "nats"))
        chk("box: gfid's end line names its state, the spread list and its sha256, and the three outputs' sha256s, "
            "each the file's; the readable report names the list and carries the fidelity rule; the tables carry "
            "their rows' columns and the runner's counts",
            have and m is not None and m.group(1) == "COMPLETE" and m.group(2) == "spread"
            and m.group(3) == schema.GFID_LISTS["spread"]
            and [m.group(i) for i in (4, 5, 6)] == [_sha256(outs[n].read_bytes()) for n in GFID_OUTPUTS]
            and rep["schema"] == s_gfid.REPORT_SCHEMA and rep["list"] == "spread"
            and rep["list_sha256"] == schema.GFID_LISTS["spread"] and rep["fidelity_rule"] is not None
            and tab["schema"] == s_gfid.TABLES_SCHEMA and tab["rows"]["columns"] == list(s_gfid.ROW_COLUMNS)
            and tab["monitors"]["runner"] == s_gfid.runner_counts(stg))
        own = ("STAGE gfid: ", "WEIGHTS ", "DRIVER ", "LOCK-s.md ", "IDENTIFIER ", "PACKAGE ", "INPUTS ",
               "IDENTITY gfid ", "G-VER (s) before any read (not of record), on the set: ", "LOAD ",
               "G-FID-s COMPLETE (COMPLETE): ", "OUTPUT ", "G-FID-s END ")
        per_call = re.compile(r"\d+ \S+ \S+ s\d+ r\d+ [a-z+-]+ rel/TAU <blind> ms \d+")
        chk("box: gfid's runner counts equal the tables' recount -- its RUNNER-CHECK line, with no count; no line it "
            "printed holds a fidelity number; every line it printed is a per-call line or one of the stage's own, "
            "none a count by kind, arm, direction, session or tile (the seat's answers on the false pauses, §4)",
            have and "RUNNER-CHECK equal" in o and tab["monitors"]["agree"] is True
            and all("rel/TAU <blind> ms" in ln for ln in o if "rel/TAU" in ln)
            and all(per_call.fullmatch(ln) or ln == "RUNNER-CHECK equal" or ln.startswith(own) for ln in o)
            and sum(ln.startswith("OUTPUT ") for ln in o) == 3 and untouched())
        n0 = len(o)
        chk("box: a second gfid after COMPLETE is refused, before the preparation; exit 2",
            outcome(lambda: run_gfid(e, "spread")) == EXIT_REFUSED and said(o[n0:], "runs once")
            and not said(o[n0:], "STAGE gfid"))
        # gfid-rederive (LOCK-s v1.1; the seat's Q3: built, never run here on the real records): the toy run's
        # readable report and tables re-derived by the stage's own code, against a list of record made here as the
        # chain makes it ("<sha256>  <path>", paths from the repository's root, the readable report among them); each
        # call writes the report to a new file in a new folder of its own, outside the toy repository
        def listing(skip=(), extra_report=True) -> bytes:
            ns = sorted(p.relative_to(toy).as_posix() for p in groot.iterdir() if p.is_file())
            ns += [GFID_REPORT_REL] if extra_report else []
            return "".join(f"{_sha256((toy / n).read_bytes())}  {n}\n" for n in ns if n not in skip).encode("utf-8")
        R, tr = T.resolve(), toy.resolve()
        n_out = [0]

        def new_out() -> Path:
            n_out[0] += 1
            d = R / f"rederive_{n_out[0]}"
            d.mkdir()
            return d / "report.json"

        def alone(p: Path) -> bool:
            """The file written, and nothing beside it in its folder (the tables are never written)."""
            return p.is_file() and not p.is_symlink() and [q.name for q in p.parent.iterdir()] == [p.name]

        def nothing_at(p: Path) -> bool:
            return not any(True for _q in p.parent.iterdir())
        rb = outs[GFID_REPORT].read_bytes()
        lb = listing()
        stage_rel = f"{groot.relative_to(toy).as_posix()}/{GFID_STAGE}"
        side = R / "rederive_side"
        side.mkdir()
        (side / "old.json").write_bytes(b"old")
        w1 = new_out()
        chk("box: gfid-rederive -- the toy run's readable report and tables re-derive EQUAL from its records and "
            "stage report, each in the list of record at its sha256; the report written to the new file, alone in "
            "its folder, holds the committed report's bytes; a file there at the write is never overwritten",
            have and gfid_rederive_core(toy, groot, lb, rb, gu, w1) == "EQUAL" and alone(w1)
            and w1.read_bytes() == rb
            and raises(lambda: gfid_rederive_core(toy, groot, lb, rb, gu, side / "old.json"), "")
            and (side / "old.json").read_bytes() == b"old")
        rec_f = next(p for p in sorted(groot.glob("*.jsonl")) if p.name not in ("units.jsonl", "invocations.jsonl"))
        rec_b = rec_f.read_bytes()
        rows = rec_b.decode("utf-8").splitlines(keepends=True)
        k = next(i for i, ln in enumerate(rows) if json.loads(ln)["fidelity"] is not None)
        r0 = json.loads(rows[k])
        r0["fidelity"]["absdiff"] = 0.5
        rows[k] = json.dumps(r0) + "\n"
        rec_changed = "".join(rows).encode("utf-8")
        rec_f.write_bytes(rec_changed)
        w2, w3 = new_out(), new_out()
        chk("box: gfid-rederive -- a record changed, the list re-made with it: DIFFERS, the file there, alone, and "
            "not the report; the list not re-made: refused, naming no file and holding no count, nothing written",
            gfid_rederive_core(toy, groot, listing(), rb, gu, w2) == "DIFFERS" and alone(w2) and w2.read_bytes() != rb
            and raises(lambda: gfid_rederive_core(toy, groot, lb, rb, gu, w3),
                       "an input of the re-derivation is not the list of record's bytes") and nothing_at(w3))
        rec_f.write_bytes(rec_b[:-1])
        w4 = new_out()
        chk("box: gfid-rederive -- a record file that ends torn (the list re-made with it) is refused, nothing "
            "written", raises(lambda: gfid_rederive_core(toy, groot, listing(), rb, gu, w4), "ends torn")
            and nothing_at(w4))
        rec_f.write_bytes(rec_b)
        tab_b = outs[GFID_TABLES].read_bytes()
        outs[GFID_TABLES].write_bytes(tab_b.replace(b"{", b"{ ", 1))
        w5 = new_out()
        chk("box: gfid-rederive -- the tables changed (the list re-made with them): DIFFERS; the file holds the "
            "report's bytes, alone (the tables compared in memory, never written)",
            gfid_rederive_core(toy, groot, listing(), rb, gu, w5) == "DIFFERS" and alone(w5)
            and w5.read_bytes() == rb)
        outs[GFID_TABLES].write_bytes(tab_b)
        w6, w7, w8 = new_out(), new_out(), new_out()
        chk("box: gfid-rederive refuses an input missing from the list (the stage report) and a readable report not "
            "the list's bytes, nothing written; the list without the readable report: EQUAL",
            raises(lambda: gfid_rederive_core(toy, groot, listing(skip=(stage_rel,)), rb, gu, w6),
                   "not in G-FID-s's list of record") and nothing_at(w6)
            and raises(lambda: gfid_rederive_core(toy, groot, lb, rb + b" ", gu, w7),
                       "not the list of record's bytes") and nothing_at(w7)
            and gfid_rederive_core(toy, groot, listing(extra_report=False), rb, gu, w8) == "EQUAL")
        # --out (the seat's Q3, term 2): a new file outside the repository, as written and as resolved, each against
        # the repository as given and as resolved, in an existing folder; a refusal names its cause and no path
        alias = R / "rederive_alias"
        alias.symlink_to(tr)
        (tr / "out_link").symlink_to(side)
        (R / "rederive_in").symlink_to(tr / "data")
        (R / "rederive_dangling_in").symlink_to(tr / "data" / "gone.json")
        (R / "rederive_dangling_out").symlink_to(side / "gone.json")

        def out_refused(p, base, text) -> bool:
            try:
                rederive_out(p, base)
            except SystemExit as e:
                return isinstance(e.code, str) and text in e.code and not re.search(r"[0-9/]", e.code)
            return False
        chk("box: gfid-rederive's --out -- refused, its cause named with no path and no count: a file that exists "
            "(and a dangling link outside), a file in the repository, one there through a link out of it, one "
            "resolving into it through a link outside it (and a dangling link into it), the repository given as a "
            "link (a file under its resolved root; one under the link through a link out), a file in no existing "
            "folder; admitted: a new file in an existing folder outside; nothing written by any of them",
            out_refused(side / "old.json", tr, "exists") and out_refused(R / "rederive_dangling_out", tr, "exists")
            and out_refused(tr / "data" / "new.json", tr, "is inside the repository")
            and out_refused(tr / "out_link" / "new.json", tr, "is inside the repository")
            and out_refused(R / "rederive_in" / "new.json", tr, "resolves into the repository")
            and out_refused(R / "rederive_dangling_in", tr, "resolves into the repository")
            and out_refused(tr / "data" / "new.json", alias, "is inside the repository")
            and out_refused(alias / "out_link" / "new.json", alias, "is inside the repository")
            and out_refused(side / "none" / "new.json", tr, "not in an existing folder")
            and rederive_out(side / "new.json", tr) == side / "new.json"
            and (side / "old.json").read_bytes() == b"old" and sorted(q.name for q in side.iterdir()) == ["old.json"]
            and not (tr / "data" / "new.json").exists() and not os.path.lexists(tr / "data" / "gone.json"))
        (tr / "out_link").unlink()
        e, o, t, _w = env_()
        t[GFID_REPORT_REL] = rb
        t[GFID_RECORD_LIST_REL] = lb
        sp = f"{GFID_SET_REL}/units_spread.json"
        t[sp] = (REPO / GFID_SET_REL / "units_spread.json").read_bytes()
        g["GFID_REPORT_SHA256"] = _sha256(rb)
        c = [new_out() for _ in range(9)]
        ran: list = []

        def run(out) -> None:
            n0 = len(o)
            ran.append((outcome(lambda: run_gfid_rederive(e, out)), o[n0:]))
        try:
            run(c[0])
            t[GFID_REPORT_REL] = rb + b" "
            run(c[1])
            t[GFID_REPORT_REL] = rb
            t[GFID_RECORD_LIST_REL] = None
            run(c[2])
            outs[GFID_TABLES].write_bytes(tab_b.replace(b"{", b"{ ", 1))
            t[GFID_RECORD_LIST_REL] = listing()
            run(c[3])
            outs[GFID_TABLES].write_bytes(tab_b)
            rec_f.write_bytes(rec_changed)
            t[GFID_RECORD_LIST_REL] = listing()
            run(c[4])
            rec_f.write_bytes(rec_b)
            t[GFID_RECORD_LIST_REL] = lb
            run(toy / "data" / "new.json")
            run(side / "old.json")
            # the refusals before the report, each fault alone and put back after its run: the driver not HEAD's
            # bytes; the closure with a problem package() reports; a closure file not HEAD's bytes; the spread list
            # off its pin
            drv, pkg_fn, sp_b = t["scripts/s_sessions.py"], e.package, t[sp]
            t["scripts/s_sessions.py"] = b"other"
            run(c[5])
            t["scripts/s_sessions.py"] = drv
            e.package = lambda: ("1" * 64, {}, ["the closure holds x"])
            run(c[6])
            e.package = pkg_fn
            t["valence_core/m/keys.py"] = b"x"
            run(c[7])
            del t["valence_core/m/keys.py"]
            t[sp] = b"[]"
            run(c[8])
            t[sp] = sp_b
        finally:
            g["GFID_REPORT_SHA256"] = saved["GFID_REPORT_SHA256"]

        def refusal(r, cause: str = "") -> bool:
            return (r[0] == EXIT_REFUSED and len(r[1]) == 1
                    and r[1][0].startswith("REFUSED before the re-derivation: ") and cause in r[1][0]
                    and not re.search(r"[0-9/]", r[1][0]))
        chk("box: gfid-rederive's command -- the committed driver, package, report at its pin, list and spread list: "
            "exactly one line, EQUAL, exit 0, the file the committed report's bytes, alone; the report off its pin, "
            "the list not committed, --out in the repository or existing, the driver not HEAD's bytes, the closure "
            "with a problem package() reports or a file not HEAD's bytes, the spread list off its pin: exactly one "
            "refusal line, naming no path and holding no count (the last four naming their cause), exit 2, nothing "
            "written; the tables changed, or a record (the list re-made with each): exactly DIFFERS, exit 4, the "
            "file there, alone (the report's bytes when only the tables changed, not the report when a record did); "
            "--out required, no other option",
            ran[0] == (0, ["EQUAL"]) and alone(c[0]) and c[0].read_bytes() == rb
            and refusal(ran[1]) and nothing_at(c[1]) and refusal(ran[2]) and nothing_at(c[2])
            and ran[3] == (EXIT_STOP, ["DIFFERS"]) and alone(c[3]) and c[3].read_bytes() == rb
            and ran[4] == (EXIT_STOP, ["DIFFERS"]) and alone(c[4]) and c[4].read_bytes() != rb
            and refusal(ran[5]) and not (toy / "data" / "new.json").exists()
            and refusal(ran[6]) and (side / "old.json").read_bytes() == b"old"
            and refusal(ran[7], "the committed driver") and nothing_at(c[5])
            and refusal(ran[8], "the committed package and closure") and nothing_at(c[6])
            and refusal(ran[9], "the committed package and closure") and nothing_at(c[7])
            and refusal(ran[10], "the spread list") and nothing_at(c[8])
            and COMMAND_OPTIONS["gfid-rederive"] == (("out",), ()) and usage(["gfid-rederive"])
            and usage(["gfid-rederive", "--out", "x", "--list", "spread"]) and untouched())
        clear()
        # the counting monitors: a fresh path biased on main session 0's S label (its second id)
        lab = world[1].label[LABELS[0]]
        e, o, t, _w = env_(backend=CausalDouble(fresh_bias=(int(lab[1]), 5.0)))
        rc = outcome(lambda: run_gfid(e, "spread"))
        stg = json.loads(outs[GFID_STAGE].read_text(encoding="utf-8")) if rc == 0 else {}
        chk("box: gfid's ceiling, identity bound and binomial count and never pause -- a biased fresh path: "
            "COMPLETE, no pause, each counter above zero, the tail's fire counted, the recount equal",
            rc == 0 and stg["pauses"] == [] and stg["counters"]["fidelity-ceiling"] > 0
            and stg["counters"]["identity-bound"] > 0 and stg["binomial_state"]["fires"] >= 1
            and "RUNNER-CHECK equal" in o and untouched())
        clear()
        # the runner's counts read one off: the line says DIFFERS, with no count, and the stage ends as it ends
        real_counts = s_gfid.runner_counts

        def off_by_one(stage_report):
            c = real_counts(stage_report)
            return dict(c, **{"identity-bound": c["identity-bound"] + 1})
        s_gfid.runner_counts = off_by_one
        try:
            e, o, t, _w = env_()
            rc = outcome(lambda: run_gfid(e, "spread"))
        finally:
            s_gfid.runner_counts = real_counts
        tab = json.loads(outs[GFID_TABLES].read_text(encoding="utf-8")) if rc == 0 else {}
        chk("box: a runner count that is not the tables' recount prints RUNNER-CHECK DIFFERS, with no count, and the "
            "stage ends as it ends (a line, never a stop): COMPLETE, exit 0", rc == 0 and "RUNNER-CHECK DIFFERS" in o
            and "RUNNER-CHECK equal" not in o and tab["monitors"]["agree"] is False and untouched())
        clear()

        class _NanFresh(CausalDouble):
            """SELFTEST: the fresh path's tenth call returns NaN rows (a non-finite re-computation)."""
            def full(self, ids, label_ids, injections, capture_layers):
                rows, caps = super().full(ids, label_ids, injections, capture_layers)
                if sum(c[0] == "full" for c in self.calls) == 10:
                    rows = rows * float("nan")
                return rows, caps
        e, o, t, _w = env_(backend=_NanFresh())
        rc = outcome(lambda: run_gfid(e, "spread"))
        rep = json.loads(outs[GFID_REPORT].read_text(encoding="utf-8")) if rc == 3 else {}
        stg = json.loads(outs[GFID_STAGE].read_text(encoding="utf-8")) if rc == 3 else {}
        m = GFID_END_LINE.fullmatch(o[-1]) if o else None
        pz = s_gfid.pauses_of(stg["pauses"]) if rc == 3 else []
        chk("box: a non-finite re-computation pauses G-FID-s -- exit 3; the report INCOMPLETE with no branch "
            "selected and its rule null, and no pause or launch index in it (the seat's answers on the false pauses, "
            "§4); the pause's kinds and launch index in a line, as the stage report has them; the end line PAUSE",
            rc == 3 and rep["state"] == "INCOMPLETE" and rep["end_state"] == "PAUSE"
            and rep["branch"]["selected"] is None and rep["fidelity_rule"] is None and m is not None
            and m.group(1) == "PAUSE" and len(pz) == 1 and "pauses" not in rep and "nonfinite" in pz[0]["kinds"]
            and "launch_index" not in outs[GFID_REPORT].read_text(encoding="utf-8")
            and f"G-FID-s PAUSE: kinds {'+'.join(pz[0]['kinds'])}; launch_index {pz[0]['launch_index']}" in o
            and untouched())
        clear()

        def gver_stop(p, s, d):
            return {"status": "STOP", "classes": {"stand-in": {"checked": 1, "unequal": 1}}, "first": {"x": "y"}}
        e, o, t, _w = env_(gver=gver_stop)
        chk("box: G-VER (s)'s STOP before G-FID-s's reads: exit 6, nothing written",
            outcome(lambda: run_gfid(e, "spread")) == GFID_EXITS["G-VER-STOP"] and nothing_written()
            and not said(o, "LOAD "))
    finally:
        schema.GFID_LOCK_SHA256 = real_pin


def _aside_checks(tmp: str, lines: list) -> None:
    """SELFTEST: ``aside`` on stand-in repositories under the section's folder (git run there alone, its hooks and
    signing off, a stand-in identity; never in this checkout); v1.0's report's sha256 set for the section and
    restored. Each case starts from a fresh stand-in: v1.0's store (six files directly in it) and its report at the
    constants' paths, the list of record beside them, a stand-in driver, all committed. The cases: the move (the
    index's entries moved with their modes and blob ids, the working tree renamed, nothing committed, one line per
    blob and the end line, no path in any line); a second run refused; each refusal, nothing moved (the driver not
    HEAD's, the list not committed, the report not at its sha256, a list line in a sub-folder, a blob not the list's
    bytes, the index not HEAD's, an extra file in the store, a working file not the list's, the archive at HEAD or in
    the working tree); git refusing the index's move (the working tree renamed back, exit 4); and no argv naming a
    path under v1.0's two paths or the archive's."""
    import itertools
    import subprocess

    def chk(name, ok):
        lines.append(("PASS " if ok else "FAIL ") + name)

    def said(out, text) -> bool:
        return any(text in ln for ln in out)
    g = globals()
    saved = {k: g[k] for k in ("V10_REPORT_SHA256",)}
    (sf, st), (rf, rt) = ASIDE_STORE, ASIDE_REPORT
    base = Path(tmp) / "aside"
    base.mkdir()
    count = itertools.count()
    names = ("identity.json", "invocations.jsonl", "units.jsonl", "A__valence.jsonl", "B__valence.jsonl",
             "C__none.jsonl")
    files = {f"{sf}/{n}": f"stand-in {n}\n".encode("utf-8") for n in names}
    report = b'{"stand-in": "v1.0\'s report"}\n'
    driver = b"# a stand-in driver\n"
    listed = {**files, rf: report}

    def git_raw(root: Path, *args: str) -> bytes:
        return subprocess.run(["git", "-c", "core.hooksPath=/dev/null", "-c", "commit.gpgsign=false", "-C",
                               str(root), *args], capture_output=True, check=True).stdout

    def standin(*, list_text: str | None = None) -> Path:
        root = base / f"r{next(count)}"
        for rel, b in {**listed, "scripts/s_sessions.py": driver}.items():
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).write_bytes(b)
        (root / V10_LIST_REL).parent.mkdir(parents=True, exist_ok=True)
        (root / V10_LIST_REL).write_text(list_text if list_text is not None else "".join(
            f"{_sha256(b)}  {rel}\n" for rel, b in listed.items()), encoding="utf-8")
        git_raw(root, "init", "-q")
        git_raw(root, "config", "user.email", "standin")
        git_raw(root, "config", "user.name", "standin")
        git_raw(root, "add", "-A")
        git_raw(root, "commit", "-q", "-m", "standin")
        return root
    argvs: list = []

    def env_of(root: Path, *, drv: bytes = driver, fail_update: bool = False):
        real = _git_in(root)
        out: list = []

        def git(args, stdin=None):
            argvs.append(list(args))
            if fail_update and args[0] == "update-index":
                return 1, b""
            return real(args, stdin)
        return AsideEnv(root=root, git=git, driver=lambda: drv, printer=out.append), out

    def index_of(root: Path) -> dict:
        return _git_entries(git_raw(root, "ls-files", "-s", "-z"), "index")

    def tree_of(root: Path) -> list:
        return sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if ".git" not in p.parts)
    try:
        g["V10_REPORT_SHA256"] = _sha256(report)
        root = standin()
        before, head0, wt0 = index_of(root), git_raw(root, "rev-parse", "HEAD"), tree_of(root)
        e, out = env_of(root)
        rc = run_aside(e)
        after = index_of(root)
        lst = (root / V10_LIST_REL).read_bytes()
        blobs = [before[p][1] for p in listed]
        chk("aside: the move -- exit 0; the index's seven entries moved to the archive's paths with their modes and "
            "blob ids, the old paths gone; the working tree renamed (the store's folder and the report); HEAD "
            "unchanged, nothing committed", rc == 0
            and all(after.get(_moved(p)) == before[p] for p in listed) and not any(p in after for p in listed)
            and (root / st).is_dir() and not (root / sf).exists() and (root / rt).is_file()
            and not (root / rf).exists() and sorted(os.listdir(root / st)) == sorted(names)
            and all((root / _moved(p)).read_bytes() == b for p, b in listed.items())
            and git_raw(root, "rev-parse", "HEAD") == head0)
        chk("aside: its lines -- one per blob in the list's order (its mode and blob id), then the end line with the "
            "list's sha256; no line names a path", len(out) == 8
            and out[:7] == [f"ASIDE BLOB {i} of 7 100644 {b}" for i, b in enumerate(blobs, 1)]
            and out[7] == (f"ASIDE 7 of 7 EQUAL to the list of record (sha256 {_sha256(lst)}): moved in the index, "
                           "blob ids and modes kept, and in the working tree; nothing committed")
            and not any("ckpt" in ln or "reports" in ln or "campaign" in ln for ln in out))
        e, out = env_of(root)
        idx = index_of(root)
        chk("aside: a second run is refused (the archive in the index); exit 2, nothing moved",
            run_aside(e) == EXIT_REFUSED and said(out, "aside runs once") and index_of(root) == idx)

        def edit_file(rel: str):
            def f(root: Path):
                (root / rel).write_bytes(b"changed\n")
            return f

        def staged(rel: str):
            def f(root: Path):
                (root / rel).write_bytes(b"changed\n")
                git_raw(root, "add", "-A")
            return f

        def extra(root: Path):
            (root / sf / "stray.jsonl").write_bytes(b"x\n")

        def archive_wt(root: Path):
            (root / st).mkdir()

        def archive_head(root: Path):
            (root / st).mkdir()
            (root / st / "x").write_bytes(b"x\n")
            git_raw(root, "add", "-A")
            git_raw(root, "commit", "-q", "-m", "archive")

        def list_gone(root: Path):
            git_raw(root, "rm", "-q", "--cached", V10_LIST_REL)
            git_raw(root, "commit", "-q", "-m", "no list")
        one = next(iter(files))
        wrong_sha = "".join(f"{'0' * 64 if rel == one else _sha256(b)}  {rel}\n" for rel, b in listed.items())
        sub = "".join(f"{_sha256(b)}  {rel}\n" for rel, b in listed.items()) + f"{'1' * 64}  {sf}/sub/x.jsonl\n"
        cases = (("the driver not HEAD's", None, {"drv": b"other"}, None, "runs only the committed driver"),
                 ("the list not committed at HEAD", None, {}, list_gone, "not committed at HEAD"),
                 ("v1.0's report not at its sha256", None, {}, "report", "does not hold v1.0's report"),
                 ("a list line in the store's sub-folder", sub, {}, None, "neither a file of v1.0's store"),
                 ("a blob at HEAD not the list's bytes", wrong_sha, {}, None,
                  "1 of 7 blobs at HEAD are not the list of record's bytes"),
                 ("the index not HEAD's", None, {}, staged(one), "the index is not HEAD's"),
                 ("an extra file in the store's folder", None, {}, extra,
                  "does not hold exactly the list of record's files"),
                 ("a working file not the list's bytes", None, {}, edit_file(one),
                  "1 of 7 files in the working tree are not the list of record's bytes"),
                 ("the archive's folder in the working tree", None, {}, archive_wt, "absent from the working tree"),
                 ("the archive at HEAD", None, {}, archive_head, "absent from HEAD and the index"))
        for nm, list_text, kw, prep, why in cases:
            root = standin(list_text=list_text)
            if callable(prep):
                prep(root)
            if prep == "report":
                g["V10_REPORT_SHA256"] = "0" * 64
            idx, wt = index_of(root), tree_of(root)
            e, out = env_of(root, **kw)
            rc = run_aside(e)
            g["V10_REPORT_SHA256"] = _sha256(report)
            chk(f"aside: refuses {nm}; exit 2, nothing moved in the index or the working tree",
                rc == EXIT_REFUSED and said(out, why) and index_of(root) == idx and tree_of(root) == wt
                and not any("ckpt" in ln or "reports" in ln for ln in out))
        root = standin()
        idx, wt = index_of(root), tree_of(root)
        e, out = env_of(root, fail_update=True)
        rc = run_aside(e)
        chk("aside: git refusing the index's move is a stop -- exit 4, the working tree renamed back, the index "
            "untouched, the line naming no path", rc == EXIT_STOP and said(out, "git update-index refused the move")
            and index_of(root) == idx and tree_of(root) == wt)
        flat = [a for args in argvs for a in args]
        chk("aside: no argv it gave git names a path under v1.0's store or report or the archive's (the index's "
            "move goes on stdin); the update ran", argvs and not any("ckpt" in a or "reports" in a for a in flat)
            and any(args[0] == "update-index" for args in argvs)
            and COMMAND_OPTIONS["aside"] == ((), ()) and wt0 != tree_of(base / "r0"))
    finally:
        g.update(saved)


def cmd_selftest() -> int:
    """The package's self-test, then the driver's four sections on one list (``run_sections``); the counts are the
    lines' own, PASS and FAIL."""
    from valence_core.s import selftest
    with tempfile.TemporaryDirectory(prefix="s_selftest_") as tmp:
        _p, _f, lines = selftest.run(tmp)
        lines = list(lines) + run_sections(tmp, (("driver", _driver_checks), ("box", _box_checks),
                                                 ("box commands", _box_command_checks),
                                                 ("aside", _aside_checks)))
    passed = sum(ln.startswith("PASS ") for ln in lines)
    failed = sum(ln.startswith("FAIL ") for ln in lines)
    for ln in lines:
        print(ln)
    total = passed + failed
    if failed:
        print(f"SELFTEST: {failed} FAILED ({passed} of {total} passed)")
        return 4
    print(f"SELFTEST: ALL PASS ({passed} of {total})")
    return 0


def cmd_hashes() -> int:
    pkg, closure, probs = measure_package()
    print(f"{pkg} package valence_core/s")
    for path, sha in sorted(closure.items()):
        print(f"{sha} {path}")
    print(f"{_sha256(closure_text(closure).encode('utf-8'))} closure ({len(closure)} files): the sha256 of the "
          "lines above it, the package's excepted")
    if probs:
        for p in probs:
            print(f"STOP: {p}")
        return 4
    return 0


def render_out(out: str) -> Path:
    """render's ``--out``, checked before any library loads: the guard's (inside the repository only under data/s/,
    never under the box's weights), and inside the repository only data/s/ids/ itself."""
    from valence_core.s import guard
    out_dir = guard.refuse_out(out)
    if guard._within(out_dir, REPO) and out_dir != (guard.S_ROOT / "ids").resolve():
        raise SystemExit("render writes inside the repository only to data/s/ids/")
    return out_dir


def cmd_render(tokenizer_dir: str, out: str, pi_date: str) -> int:
    import hashlib
    import platform
    import re
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", pi_date or "") is None:
        raise SystemExit("--pi-date is the PI's calendar date, YYYY-MM-DD")
    out_dir = render_out(out)

    import tokenizers
    import transformers
    from transformers import AutoTokenizer

    from valence_core.n import ids as nids
    from valence_core.s import plans, render, schema
    env = {"python": platform.python_version(), "transformers": transformers.__version__,
           "tokenizers": tokenizers.__version__}
    print(f"environment: python {env['python']} | transformers {env['transformers']} | tokenizers {env['tokenizers']}")
    nids.check_environment(env)
    shas = nids.check_tokenizer_dir(tokenizer_dir)
    for name in nids.TOKENIZER_FILES:
        print(f"tokenizer file {name} {shas[name]} = the manifest's")
    tok = AutoTokenizer.from_pretrained(tokenizer_dir)

    def enc(text: str) -> list:                     # G-DATA (iv)'s call
        return list(tok(text, add_special_tokens=False)["input_ids"])
    loaded = nids.load()                            # n's ids of record, every file at its sha256, the pin checked
    get = nids.label_ids(loaded, "space")
    man_n = json.loads((nids.IDS_DIR / "MANIFEST.json").read_text(encoding="utf-8"))
    labels = list(man_n["v"]["labels"])
    eos = int(man_n["v"]["eos_id"])
    space = {z: get(z) for z in labels}
    pl = plans.load()
    seg, counts = render.build(pl, labels, enc, n_labels_space=space, eos_id=eos)
    head = {"environment": env, "tokenizer_files": shas, "plans_sha256": schema.PLANS_SHA256,
            "gpool_sha256": schema.GPOOL_SHA256, "spec_sha256": schema.SPEC_SHA256, "pi_date": pi_date,
            "conventions": {"segments": "K7 of the build block", "re_split_passages": "canonical (K7, Q6)",
                            "labels": "n's 'space' tails, asserted equal"}}
    man = render.write(seg, counts, out_dir, head)
    mh = hashlib.sha256((out_dir / "MANIFEST.json").read_bytes()).hexdigest()
    print("render (s, K7):")
    print(json.dumps({"counts": man["counts"], "checks": man["checks"], "files": man["files"],
                      "manifest_sha256": mh}, sort_keys=True))
    return 0


#: Each command's options: the ones it needs, then the ones it may take; any other is a usage error.
COMMAND_OPTIONS = {"hashes": ((), ()), "render": (("tokenizer_dir", "out", "pi_date"), ()),
                   "site": (("out",), ()), "gtime": (("out", "site"), ()), "gver": (("out", "gtime"), ()),
                   "campaign": ((), ("ruling",)), "gfid": (("list",), ()), "aside": ((), ()),
                   "gfid-rederive": (("out",), ())}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="s_sessions.py")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("command", nargs="?", choices=tuple(COMMAND_OPTIONS))
    ap.add_argument("--tokenizer-dir")
    ap.add_argument("--out")
    ap.add_argument("--pi-date")
    ap.add_argument("--second", help="site's second process (site only, given by site itself): the site's folder")
    ap.add_argument("--site")
    ap.add_argument("--gtime")
    ap.add_argument("--ruling", action="append")
    ap.add_argument("--list", help="gfid only: the list of record, spread (no default)")
    a = ap.parse_args(argv)
    given = {k for k in ("tokenizer_dir", "out", "pi_date", "second", "site", "gtime", "ruling", "list")
             if getattr(a, k) is not None}
    if a.selftest:
        if a.command or given:
            ap.error("--selftest takes no command or option")
        return cmd_selftest()
    if a.command is None:
        ap.error("a command or --selftest")
    if a.command == "site" and given == {"second"}:
        return run_site_second(production_box_env(), a.second)
    need, may = COMMAND_OPTIONS[a.command]
    if not set(need) <= given or given - set(need) - set(may):
        ap.error(f"{a.command} needs {', '.join('--' + k.replace('_', '-') for k in need) or 'no option'}"
                 + (f" and may take {', '.join('--' + k for k in may)}" if may else "") + ", and nothing else")
    if a.command == "hashes":
        return cmd_hashes()
    if a.command == "render":
        return cmd_render(a.tokenizer_dir, a.out, a.pi_date)
    if a.command == "aside":
        return run_aside(production_aside_env())
    env = production_box_env()
    if a.command == "gfid-rederive":
        return run_gfid_rederive(env, a.out)
    if a.command == "site":
        return run_site(env, a.out)
    if a.command == "gtime":
        return run_gtime(env, a.out, a.site)
    if a.command == "gver":
        return run_gver(env, a.out, a.gtime)
    if a.command == "gfid":
        return run_gfid(env, a.list)
    return run_campaign(env, a.ruling or ())


if __name__ == "__main__":
    sys.exit(main())
