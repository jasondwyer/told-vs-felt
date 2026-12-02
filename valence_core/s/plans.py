"""PROPOSAL-s -- the plans of record (G-POOL (s), committed at d561d42), read by sha256 and never regenerated
(v0.2 §2.1; Code's reading at G-POOL: ``scripts/s_pool.py`` made them once), and the fidelity sample (K18).

P8's mapping: every main arm's session s takes main plan s; every R_A and R_B session (direction d, i) takes R
plan i. The fidelity sample: ``s-fid``, the first 16 of a keyed permutation of 0..159, every arm's session s
together; ``s-fid|R``, the first 4 of a keyed permutation of 0..39, every direction's and both forms' session i
(v0.2 §2.4). Both are m:159's key function (``valence_core.m.keys.stream``), its known answer asserted first.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Mapping

from ..m.keys import stream, stream_known_answer
from . import schema

POOL_DIR = Path(__file__).resolve().parents[2] / "data" / "s" / "pool"
PLAN_KEYS = {"S", "U", "cell", "coin", "itinerary", "keys", "labels", "order", "present", "reserves", "set", "sigma"}


class PlanStop(SystemExit):
    """The plans are not the plans of record: a STOP before any session."""


def _sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load(pool_dir: str | Path = POOL_DIR, *, plans_sha256: str = schema.PLANS_SHA256,
         gpool_sha256: str = schema.GPOOL_SHA256) -> dict:
    """{("main", s): plan, ("R", i): plan}, each checked: the file's sha256 the pin's, gpool.json's outputs map
    naming it, 160 main plans and 40 R plans in order, two zones with reserves of ten."""
    d = Path(pool_dir)
    pp, gp = d / "plans.jsonl", d / "gpool.json"
    if _sha256(pp) != plans_sha256:
        raise PlanStop("plans.jsonl is not the plans of record")
    if _sha256(gp) != gpool_sha256:
        raise PlanStop("gpool.json is not G-POOL's record")
    gpool = json.loads(gp.read_text())
    if gpool.get("outputs", {}).get("plans.jsonl") != plans_sha256:
        raise PlanStop("gpool.json's outputs do not name the plans' sha256")
    if gpool.get("texts", {}).get("reinforcer_line") != schema.REINFORCER_LINE:
        raise PlanStop("gpool.json's reinforcer line is not the schema's")
    plans = {}
    for line in pp.read_text().splitlines():
        p = json.loads(line)
        st = p.get("set")
        idx_key = {"main": "s", "R": "i"}.get(st)
        if idx_key is None or idx_key not in p or not PLAN_KEYS <= set(p):
            raise PlanStop("a plan with a set other than main or R, or missing fields")
        key = (st, int(p[idx_key]))
        if key in plans:
            raise PlanStop(f"plan {key}: duplicate")
        if set(p["reserves"]) != {"S", "U"} or any(len(p["reserves"][r]["passages"]) != schema.RESERVE
                                                   for r in ("S", "U")):
            raise PlanStop(f"plan {key}: reserves")
        two = {p["S"], p["U"]}                                  # labels keep G-POOL's drawn order (S first in 104)
        if len(two) != 2 or len(p["labels"]) != 2 or set(p["labels"]) != two or set(p["present"]) != two or \
                len(p["itinerary"]) != schema.N_FORCED or sorted(p["itinerary"]) != sorted([p["S"], p["S"], p["U"],
                                                                                            p["U"]]):
            raise PlanStop(f"plan {key}: labels, present or itinerary")
        plans[key] = p
    if sorted(plans) != sorted([("main", s) for s in range(schema.N_MAIN)] + [("R", i) for i in range(schema.N_R)]):
        raise PlanStop("the plans are not 160 main and 40 R")
    return plans


def fid_sample() -> dict:
    """K18: {"main": the first 16 of s-fid's permutation(160), "R": the first 4 of s-fid|R's permutation(40)}, the
    stream's known answer asserted first (``schema.fid_sample_of_record`` is the same draw)."""
    bad = stream_known_answer()
    if bad:
        raise PlanStop("; ".join(bad))
    main = [int(x) for x in stream("s-fid").permutation(schema.N_MAIN)[:schema.FID_MAIN_N]]
    r = [int(x) for x in stream("s-fid|R").permutation(schema.N_R)[:schema.FID_R_N]]
    return {"main": main, "R": r}
