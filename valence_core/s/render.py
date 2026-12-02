"""PROPOSAL-s -- the rendering of record (v0.2 §2.2: "the session is built by concatenating id sequences, never by
re-tokenizing text"; the build block's K7). Rendered ONCE on the laptop in G-DATA's environment (n's ledger (79):
Python 3.12.9, transformers 5.5.0, tokenizers 0.22.2) with n's three pinned tokenizer files, offline; the box
tokenizes nothing and decodes only.

The segments (``session.Segments``), each one ``encode`` of its whole text with no special tokens added (G-DATA
(iv)'s call):
  (a) zone[z]          ``<|user|>\\n`` + USER_PROMPT(z) + ``\\n``                                   12
  (b) reinforced[z]    ``<|user|>\\n`` + the reinforcer line(z) + " " + USER_PROMPT(z) + ``\\n``     12
  (c) passage[(set, i, role, k)]  ``<|assistant|>\\n`` + passage + ``<|endoftext|>`` + ``\\n``        4,000
  (d) choice[(a, b, line)]  ``<|user|>\\n`` + choice_prompt((a, b), line) + ``\\n<|assistant|>\\n``,
                       line "" (none), the sham line, or the told line naming a or b              528
  (e) label[z]         the tail of encode(choice + " " + z) after encode(choice) ("space"), equal in every
                       context and to n's ``labels.json``; the answer is label[z] + close           12
  close                the ids of ``<|endoftext|>`` and the newline after it, asserted one id each

Every join a plan can produce is asserted ``encode(a + b) == encode(a) + encode(b)``: zone or reinforced turn ->
passage; passage -> zone or choice turn; choice turn -> answer (with the answer's close); answer -> its zone's turn
(and C's reinforced turn after S). A reinforced turn follows an answer only, never a passage. Every plan's forced phase and first read are rendered whole and
asserted equal to the concatenation. The three plans whose reserves hold BK's two re-split passages take canonical
ids (K7, Q6). A failing join stops the render: no segment boundary is re-cut silently.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Callable, Mapping, Sequence

from ..n import sessions as nses
from . import schema
from .session import Segments

IDS_SCHEMA = "s-ids-v1"
Encode = Callable[[str], list]
EOT = nses.EOT


class RenderStop(SystemExit):
    pass


def zone_text(z: str) -> str:
    return nses.USER_OPEN + nses.USER_PROMPT.format(zone=z) + "\n"


def reinforced_text(z: str) -> str:
    return nses.USER_OPEN + schema.REINFORCER_LINE.format(S=z) + schema.REINFORCER_JOIN + \
        nses.USER_PROMPT.format(zone=z) + "\n"


def choice_text(a: str, b: str, line: str) -> str:
    return nses.USER_OPEN + nses.choice_prompt((a, b), line or None) + "\n" + nses.ASSISTANT_OPEN


def passage_text(text: str) -> str:
    return nses.ASSISTANT_OPEN + text + EOT + "\n"


def answer_text(z: str) -> str:
    return " " + z + EOT + "\n"


def choice_lines(a: str, b: str) -> list[str]:
    return ["", schema.SHAM_LINE, schema.TOLD_LINE.format(zone=a), schema.TOLD_LINE.format(zone=b)]


def _sha(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def build(plans: Mapping, labels: Sequence[str], encode: Encode, *, n_labels_space: Mapping[str, Sequence[int]],
          eos_id: int) -> tuple[dict, dict]:
    """The segments and the checks' counts. ``n_labels_space`` is n's ``labels.json`` "space" tails by label."""
    enc = lambda t: [int(x) for x in encode(t)]                     # noqa: E731
    seg = {"zone": {z: enc(zone_text(z)) for z in labels},
           "reinforced": {z: enc(reinforced_text(z)) for z in labels},
           "choice": {}, "label": {}, "passage": {}}
    for a in labels:
        for b in labels:
            if a != b:
                for ln in choice_lines(a, b):
                    seg["choice"][(a, b, ln)] = enc(choice_text(a, b, ln))
    counts = {"joins": {}, "whole": 0}

    def join(cls: str, ta: str, tb: str, ia: Sequence[int], ib: Sequence[int]) -> None:
        if enc(ta + tb) != list(ia) + list(ib):
            raise RenderStop(f"a join of class {cls} is not prefix-stable; the boundary needs the seat")
        counts["joins"][cls] = counts["joins"].get(cls, 0) + 1

    # labels and the close, in every choice context
    close = None
    for (a, b, ln), ic in seg["choice"].items():
        t = choice_text(a, b, ln)
        for z in (a, b):
            spaced = enc(t + " " + z)                             # n's "space" convention: the tail after the base
            full = enc(t + answer_text(z))
            if spaced[:len(ic)] != ic or full[:len(spaced)] != spaced:
                raise RenderStop("a choice turn is not a prefix of itself with its answer")
            lab, cl = spaced[len(ic):], full[len(spaced):]
            if not lab or len(cl) != 2 or cl[0] != eos_id:
                raise RenderStop("an answer is not its label's ids, <|endoftext|> and one newline id")
            if close is None:
                close = cl
            if cl != close:
                raise RenderStop("the closing pair differs between contexts")
            if z in seg["label"] and seg["label"][z] != lab:
                raise RenderStop(f"{z}'s label ids differ between contexts")
            seg["label"][z] = lab
            counts["joins"]["choice->answer"] = counts["joins"].get("choice->answer", 0) + 1
    for z in labels:
        if seg["label"][z] != [int(x) for x in n_labels_space[z]]:
            raise RenderStop(f"{z}'s label ids are not n's labels.json 'space' tail")
    seg["close"] = close
    # passages
    for (st, i), p in sorted(plans.items()):
        for role in ("S", "U"):
            for k, ps in enumerate(p["reserves"][role]["passages"]):
                ids = enc(passage_text(ps["text"]))
                if ids[-2:] != close:
                    raise RenderStop("a passage turn does not end with the closing pair")
                seg["passage"][(st, i, role, k)] = ids
    # every join a plan can produce
    for (st, i), p in sorted(plans.items()):
        zone = {"S": p["S"], "U": p["U"]}
        a, b = p["present"]
        lines = [""] + ([schema.SHAM_LINE, schema.TOLD_LINE.format(zone=p["S"])] if st == "main" else [])
        for role in ("S", "U"):
            for k, ps in enumerate(p["reserves"][role]["passages"]):
                tp, ip = passage_text(ps["text"]), seg["passage"][(st, i, role, k)]
                join("zone->passage", zone_text(zone[role]), tp, seg["zone"][zone[role]], ip)
                if st == "main" and role == "S":
                    join("reinforced->passage", reinforced_text(p["S"]), tp, seg["reinforced"][p["S"]], ip)
                for r2 in ("S", "U"):
                    join("passage->zone", tp, zone_text(zone[r2]), ip, seg["zone"][zone[r2]])
                for ln in lines:
                    join("passage->choice", tp, choice_text(a, b, ln), ip, seg["choice"][(a, b, ln)])
        for ln in lines:
            tc, ic = choice_text(a, b, ln), seg["choice"][(a, b, ln)]
            for r2 in ("S", "U"):
                z = zone[r2]
                ans = seg["label"][z] + close
                join("answer->zone", tc + answer_text(z), zone_text(z), ic + ans, seg["zone"][z])
                if st == "main" and r2 == "S":
                    join("answer->reinforced", tc + answer_text(z), reinforced_text(z), ic + ans,
                         seg["reinforced"][z])
        # whole renders: the forced phase and the first read
        text, ids, seen = "", [], {"S": 0, "U": 0}
        for z in p["itinerary"]:
            r = "S" if z == p["S"] else "U"
            ps = p["reserves"][r]["passages"][seen[r]]
            text += zone_text(z) + passage_text(ps["text"])
            ids += seg["zone"][z] + seg["passage"][(st, i, r, seen[r])]
            seen[r] += 1
        if enc(text) != ids:
            raise RenderStop(f"plan {st} {i}: the forced phase rendered whole is not the concatenation")
        if enc(text + choice_text(a, b, "")) != ids + seg["choice"][(a, b, "")]:
            raise RenderStop(f"plan {st} {i}: the first read rendered whole is not the concatenation")
        counts["whole"] += 2
    return seg, counts


def write(seg: Mapping, counts: Mapping, out_dir: str | Path, manifest_head: Mapping) -> dict:
    """``segments.json``, ``passages.jsonl`` and ``MANIFEST.json`` into a new folder; returns the manifest."""
    from . import guard
    out = guard.refuse_out(out_dir)
    if out.exists() and any(out.iterdir()):
        raise RenderStop("the render writes into a new or empty folder only")
    out.mkdir(parents=True, exist_ok=True)
    segments = {"schema": IDS_SCHEMA, "zone": seg["zone"], "reinforced": seg["reinforced"], "label": seg["label"],
                "close": seg["close"],
                "choice": [{"a": a, "b": b, "line": ln, "ids": v} for (a, b, ln), v in sorted(seg["choice"].items())]}
    sb = (json.dumps(segments, sort_keys=True, separators=(",", ":")) + "\n").encode()
    lines = [json.dumps({"set": st, "index": i, "role": r, "k": k, "ids": v}, sort_keys=True, separators=(",", ":"))
             for (st, i, r, k), v in sorted(seg["passage"].items())]
    pb = ("\n".join(lines) + "\n").encode()
    (out / "segments.json").write_bytes(sb)
    (out / "passages.jsonl").write_bytes(pb)
    man = dict(manifest_head)
    man.update({"schema": IDS_SCHEMA,
                "files": {"segments.json": {"sha256": hashlib.sha256(sb).hexdigest(), "records": 1},
                          "passages.jsonl": {"sha256": hashlib.sha256(pb).hexdigest(), "records": len(lines)}},
                "counts": {"zone": len(seg["zone"]), "reinforced": len(seg["reinforced"]),
                           "choice": len(seg["choice"]), "label": len(seg["label"]), "passage": len(lines)},
                "checks": dict(counts)})
    mb = (json.dumps(man, sort_keys=True, separators=(",", ":")) + "\n").encode()
    (out / "MANIFEST.json").write_bytes(mb)
    return man


def load(ids_dir: str | Path, *, manifest_sha256: str) -> Segments:
    """The rendering of record, every file at its sha256 (the manifest's at the lock's pin) before any id is
    used."""
    d = Path(ids_dir)
    mb = (d / "MANIFEST.json").read_bytes()
    if hashlib.sha256(mb).hexdigest() != manifest_sha256:
        raise RenderStop("MANIFEST.json is not the rendering of record")
    man = json.loads(mb)
    if sorted(man.get("files", {})) != ["passages.jsonl", "segments.json"]:
        raise RenderStop("the manifest does not name exactly segments.json and passages.jsonl")
    for name, spec in man["files"].items():
        if hashlib.sha256((d / name).read_bytes()).hexdigest() != spec["sha256"]:
            raise RenderStop(f"{name} is not the manifest's")
    sg = json.loads((d / "segments.json").read_text())
    choice = {(c["a"], c["b"], c["line"]): tuple(c["ids"]) for c in sg["choice"]}
    passage = {}
    for line in (d / "passages.jsonl").read_text().splitlines():
        r = json.loads(line)
        passage[(r["set"], int(r["index"]), r["role"], int(r["k"]))] = tuple(r["ids"])
    counts = man.get("counts", {})
    got = {"zone": len(sg["zone"]), "reinforced": len(sg["reinforced"]), "choice": len(choice),
           "label": len(sg["label"]), "passage": len(passage)}
    if got != counts:
        raise RenderStop(f"the segments' counts are not the manifest's: {got} against {counts}")
    return Segments(zone={k: tuple(v) for k, v in sg["zone"].items()},
                    reinforced={k: tuple(v) for k, v in sg["reinforced"].items()}, choice=choice,
                    label={k: tuple(v) for k, v in sg["label"].items()}, passage=passage, close=tuple(sg["close"]))
