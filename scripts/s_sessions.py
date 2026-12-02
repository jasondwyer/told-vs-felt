"""PROPOSAL-s v0.2 -- the s driver (v0.2 §3, "The s package"; §8 steps 5-11).

Commands, each its own window (the coordinating session's rule):
  --selftest   the package self-test (``valence_core.s.selftest``) over the causal double, in a new temporary folder
               outside the repository; prints one line per check and "SELFTEST: ALL PASS (n of n)"; exit 0 iff all
               pass, else 4.
  hashes       the package's sha256 (m's form over ``valence_core/s/*.py``) and its closure (every valence_core
               module outside s that this process holds after importing every s production module), each line
               "<sha256> <path>"; refuses a closure holding n's primitive, runner, testing or hftiny.
  render       5a, the rendering of record (``valence_core.s.render``), on the laptop only, in G-DATA's environment,
               offline: ``--tokenizer-dir`` (exactly n's three pinned files), ``--out`` (a new folder outside the
               repository, or data/s/ids/), ``--pi-date``. Prints versions, sha256s and counts, never an id.

The box's commands (``gver``, ``gtime``, ``campaign``) are added at §8 step 8, with the box's characterization
pins; none runs here.

Exits: 0 PASS; 2 a refusal or a usage error; 4 a failed self-test or a STOP; 1 an uncaught error.
"""
from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))


def _driver_checks(tmp: str) -> tuple[int, int, list]:
    """The driver's own laws, model-free: render's ``--out`` is refused inside the repository outside data/s/ids/
    and admitted there and outside the repository, before any library loads."""
    lines, passed, failed = [], 0, 0

    def chk(name, ok):
        nonlocal passed, failed
        lines.append(("PASS " if ok else "FAIL ") + name)
        passed, failed = passed + bool(ok), failed + (not ok)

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
    return passed, failed, lines


def cmd_selftest() -> int:
    from valence_core.s import selftest
    with tempfile.TemporaryDirectory(prefix="s_selftest_") as tmp:
        passed, failed, lines = selftest.run(tmp)
        p2, f2, l2 = _driver_checks(tmp)
        passed, failed, lines = passed + p2, failed + f2, lines + l2
    for ln in lines:
        print(ln)
    total = passed + failed
    if failed:
        print(f"SELFTEST: {failed} FAILED ({passed} of {total} passed)")
        return 4
    print(f"SELFTEST: ALL PASS ({passed} of {total})")
    return 0


def cmd_hashes() -> int:
    from valence_core.s import guard
    import importlib
    for m in guard.PRODUCTION:
        importlib.import_module(f"valence_core.s.{m}")
    closure = guard.closure_from_modules(dict(sys.modules))
    probs = guard.closure_problems(closure)
    print(f"{guard.package_sha256()} package valence_core/s")
    for path, sha in sorted(closure.items()):
        print(f"{sha} {path}")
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


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="s_sessions.py")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("command", nargs="?", choices=("hashes", "render"))
    ap.add_argument("--tokenizer-dir")
    ap.add_argument("--out")
    ap.add_argument("--pi-date")
    a = ap.parse_args(argv)
    if a.selftest:
        if a.command or a.tokenizer_dir or a.out or a.pi_date:
            ap.error("--selftest takes no command or option")
        return cmd_selftest()
    if a.command == "hashes":
        if a.tokenizer_dir or a.out or a.pi_date:
            ap.error("hashes takes no option")
        return cmd_hashes()
    if a.command == "render":
        if not (a.tokenizer_dir and a.out and a.pi_date):
            ap.error("render needs --tokenizer-dir, --out and --pi-date")
        return cmd_render(a.tokenizer_dir, a.out, a.pi_date)
    ap.error("a command or --selftest")
    return 2


if __name__ == "__main__":
    sys.exit(main())
