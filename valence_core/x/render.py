"""PROPOSAL-x -- the rendering and the plans of record, loaded by sha256 and never made again (G-POOL (x) and the
rendering, committed at 2d9ccde; ``scripts/x_pool.py`` made them once). The box tokenizes nothing.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from . import schema
from .session import Segments

IDS_SCHEMA = "x-ids-v1"
DATA = Path(__file__).resolve().parents[2] / "data" / "x"
IDS_DIR, POOL_DIR = DATA / "ids", DATA / "pool"
PLAN_KEYS = {"S", "U", "cell", "coin", "itinerary", "keys", "labels", "order", "present", "reserves", "s", "set",
             "sigma"}
N_LABELS = 12


class RenderStop(SystemExit):
    """The rendering or the plans are not those of record: a STOP before any session."""


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def load(ids_dir: str | Path = IDS_DIR, *, manifest_sha256: str = schema.IDS_MANIFEST_SHA256) -> Segments:
    """The rendering of record: the manifest at its pin, both files at the manifest's sha256s, the counts."""
    d = Path(ids_dir)
    mb = (d / "MANIFEST.json").read_bytes()
    if _sha(mb) != manifest_sha256:
        raise RenderStop("MANIFEST.json is not the rendering of record")
    man = json.loads(mb)
    if man.get("schema") != IDS_SCHEMA or sorted(man.get("files", {})) != ["passages.jsonl", "segments.json"]:
        raise RenderStop("the manifest's schema, or it does not name exactly segments.json and passages.jsonl")
    blob = {}
    for name, spec in man["files"].items():
        blob[name] = (d / name).read_bytes()
        if _sha(blob[name]) != spec["sha256"]:
            raise RenderStop(f"{name} is not the manifest's")
    sg = json.loads(blob["segments.json"])
    choice = {(c["a"], c["b"]): tuple(c["ids"]) for c in sg["choice"]}
    passage = {}
    for line in blob["passages.jsonl"].decode("utf-8").splitlines():
        r = json.loads(line)
        passage[(int(r["index"]), r["role"], int(r["k"]))] = tuple(r["ids"])
    got = {"zone": len(sg["zone"]), "lined": {k: len(v) for k, v in sg["lined"].items()}, "choice": len(choice),
           "label": len(sg["label"]), "passage": len(passage)}
    want = {"zone": N_LABELS, "lined": {k: N_LABELS for k in schema.LINES}, "choice": N_LABELS * (N_LABELS - 1),
            "label": N_LABELS, "passage": schema.N_SESSIONS * 2 * schema.RESERVE}
    if got != want or got != man.get("counts"):
        raise RenderStop(f"the segments' counts are not the manifest's and the design's: {got}")
    return Segments(zone={k: tuple(v) for k, v in sg["zone"].items()},
                    lined={f: {k: tuple(v) for k, v in m.items()} for f, m in sg["lined"].items()}, choice=choice,
                    label={k: tuple(v) for k, v in sg["label"].items()}, passage=passage, close=tuple(sg["close"]))


def load_plans(pool_dir: str | Path = POOL_DIR, *, plans_sha256: str = schema.PLANS_SHA256,
               gpool_sha256: str = schema.GPOOL_SHA256) -> dict:
    """{s: plan}, each checked: both files at their pins, gpool.json naming the plans and holding x's three lines, 320
    plans in order, two zones with reserves of ten; sessions s and s + 160 on one source (v0.2 §2.2)."""
    d = Path(pool_dir)
    pb, gb = (d / "plans.jsonl").read_bytes(), (d / "gpool.json").read_bytes()
    if _sha(pb) != plans_sha256:
        raise RenderStop("plans.jsonl is not the plans of record")
    if _sha(gb) != gpool_sha256:
        raise RenderStop("gpool.json is not G-POOL (x)'s record")
    gpool = json.loads(gb)
    if gpool.get("status") != "PASS" or gpool.get("outputs", {}).get("plans.jsonl") != plans_sha256:
        raise RenderStop("gpool.json is not a PASS naming the plans' sha256")
    lines = gpool.get("lines", {}).get("lines", {})
    if {f: v.get("template") for f, v in lines.items()} != dict(schema.LINES) or \
            any(v.get("sha256") != _sha(v["template"].encode("utf-8")) for v in lines.values()):
        raise RenderStop("gpool.json's lines are not the schema's")
    return plans_of(pb.decode("utf-8"))


def plans_of(text: str) -> dict:
    plans = {}
    for line in text.splitlines():
        p = json.loads(line)
        if set(p) != PLAN_KEYS or p["set"] != "main" or int(p["s"]) != len(plans):
            raise RenderStop(f"plan {len(plans)}: its fields, set or place")
        two = {p["S"], p["U"]}
        if len(two) != 2 or set(p["labels"]) != two or len(p["present"]) != 2 or set(p["present"]) != two or \
                sorted(p["itinerary"]) != sorted([p["S"], p["S"], p["U"], p["U"]]):
            raise RenderStop(f"plan {len(plans)}: labels, present or itinerary")
        if set(p["reserves"]) != {"S", "U"} or any(len(p["reserves"][r]["passages"]) != schema.RESERVE
                                                   for r in ("S", "U")):
            raise RenderStop(f"plan {len(plans)}: reserves")
        plans[len(plans)] = p
    if len(plans) != schema.N_SESSIONS:
        raise RenderStop(f"{len(plans)} plans, not {schema.N_SESSIONS}")
    for s in range(schema.N_SOURCES):
        if source(plans[s]) != source(plans[s + schema.N_SOURCES]):
            raise RenderStop(f"sessions {s} and {s + schema.N_SOURCES} do not share their primary source")
    if len({source(plans[s]) for s in range(schema.N_SOURCES)}) != schema.N_SOURCES:
        raise RenderStop("the walk's first pass does not visit each source once")
    return plans


def source(plan: dict) -> int:
    """The plan's primary source, the walk's value at its position."""
    return int(plan["sigma"])
