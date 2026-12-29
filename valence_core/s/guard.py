"""PROPOSAL-s -- the package's own guard (v0.2 §3: "their digests bound in LOCK-s closure-style, as n's were on
m's"; the survey's 3.5).

  * ``package_sha256`` -- m's form (``m.resume.package_sha256_of``) over ``valence_core/s/*.py``;
  * ``closure_from_modules`` -- {repo-relative path: sha256} for every ``valence_core`` module a process holds,
    outside s. The exclusion is EXACT: ``valence_core.s`` and ``valence_core.s.*``; n's form
    (``startswith("valence_core.n")``) with an ``s`` would also drop ``valence_core.session_e2a``, which m's resume
    module imports and n's lock binds;
  * ``closure_problems`` -- the closure holds none of n's primitive, runner, testing or hftiny (each imports n's
    primitive, or is a test double);
  * ``refuse_out`` -- s writes inside the repository only under ``data/s/``, and never under the box's weights;
  * ``refuse_campaign`` -- a stage other than the campaign writes nothing under the campaign's store or its report
    class (``data/s/ckpt/campaign/``, ``data/s/reports/``; G-FID-s's hold lines, 2026-12-27), the path checked as
    written and as resolved; the two roots are built from ``S_ROOT`` and never resolved or touched themselves;
    and no stage, the campaign included, writes under v1.0's archive (``data/s/ckpt/campaign_v1_0/``,
    ``data/s/reports/campaign_v1_0.json``: LOCK-s v1.1, the driver's ``aside``), built and checked the same way;
  * ``testing_import_problems`` -- no production module imports a test double at module level.
"""
from __future__ import annotations

import ast
import hashlib
import os
from pathlib import Path

from ..m import resume as m_resume

REPO = Path(__file__).resolve().parents[2]
PACKAGE_DIR = Path(__file__).resolve().parent
S_ROOT = REPO / "data" / "s"
WEIGHTS_ROOT = Path("/workspace/models")
PRODUCTION = ("schema", "session", "plans", "render", "primitive", "records", "runner", "guard", "gfid",
              "fidelity")
SELFTEST_ONLY = ("testing", "selftest")
NEVER_IN_CLOSURE = ("valence_core/n/primitive.py", "valence_core/n/runner.py", "valence_core/n/testing.py",
                    "valence_core/n/hftiny.py", "valence_core/e2b/statepresent.py", "valence_core/echo/maskedprefix.py")


class GuardStop(SystemExit):
    pass


def package_sha256() -> str:
    return m_resume.package_sha256_of(PACKAGE_DIR)


def sha256_file(p: Path) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def in_s(name: str) -> bool:
    return name == "valence_core.s" or name.startswith("valence_core.s.")


def closure_from_modules(modules: dict) -> dict[str, str]:
    out = {}
    for name, mod in sorted(modules.items()):
        if not (name == "valence_core" or name.startswith("valence_core.")) or in_s(name):
            continue
        f = getattr(mod, "__file__", None)
        if not f:
            continue
        p = Path(f).resolve()
        try:
            rel = p.relative_to(REPO).as_posix()
        except ValueError:
            raise GuardStop(f"{name} is imported from outside the repository")
        out[rel] = sha256_file(p)
    return out


def closure_problems(closure: dict) -> list[str]:
    return [f"the closure holds {p}" for p in NEVER_IN_CLOSURE if p in closure]


def _within(p: Path, root: Path) -> bool:
    try:
        p.relative_to(root)
        return True
    except ValueError:
        return False


def refuse_out(path) -> Path:
    p = Path(path).resolve()
    if _within(p, WEIGHTS_ROOT):
        raise GuardStop(f"s writes nothing under {WEIGHTS_ROOT}")
    if _within(p, REPO) and not _within(p, S_ROOT.resolve()):
        raise GuardStop(f"s writes inside the repository only under data/s/, not {p}")
    return p


def campaign_roots() -> tuple[Path, ...]:
    """The campaign's store and its report class, each as ``S_ROOT`` is written (``os.path.abspath``) and as it
    resolves (``data/s`` itself is no blind path), never resolved below it: no check here touches a blind path's
    metadata."""
    out: list = []
    for s in (Path(os.path.abspath(S_ROOT)), S_ROOT.resolve()):
        for r in (s / "ckpt" / "campaign", s / "reports"):
            if r not in out:
                out.append(r)
    return tuple(out)


def archive_roots() -> tuple[Path, ...]:
    """v1.0's archive (LOCK-s v1.1; the driver's ``aside`` puts v1.0's store and report there), each path as
    ``S_ROOT`` is written and as it resolves, never resolved below it (``campaign_roots``' form)."""
    out: list = []
    for s in (Path(os.path.abspath(S_ROOT)), S_ROOT.resolve()):
        for r in (s / "ckpt" / "campaign_v1_0", s / "reports" / "campaign_v1_0.json"):
            if r not in out:
                out.append(r)
    return tuple(out)


def refuse_campaign(path, stage: str) -> Path:
    """``path`` unless it is under v1.0's archive (any stage, the campaign included), or a stage other than
    ``campaign`` would write under the campaign's store or report class: the path as written (lexically,
    ``os.path.abspath``) and as resolved (a link planted at the path, or above it, is followed by ``resolve``; the
    roots themselves are never resolved below ``S_ROOT``), each against both forms of the roots."""
    p = Path(path)
    for q in (Path(os.path.abspath(p)), p.resolve()):
        for root in archive_roots():
            if _within(q, root):
                raise GuardStop(f"stage {stage} writes nothing under v1.0's archive (LOCK-s v1.1)")
    if stage == "campaign":
        return p
    for q in (Path(os.path.abspath(p)), p.resolve()):
        for root in campaign_roots():
            if _within(q, root):
                what = "store, data/s/ckpt/campaign/" if root.name == "campaign" else "report class, data/s/reports/"
                raise GuardStop(f"stage {stage} writes nothing under the campaign's {what}")
    return p


def refuse_test_out(path) -> Path:
    p = Path(path).resolve()
    if _within(p, REPO):
        raise GuardStop("a test output is never written inside the repository")
    return refuse_out(p)


def testing_import_problems() -> list[str]:
    probs = []
    for m in PRODUCTION:
        tree = ast.parse((PACKAGE_DIR / f"{m}.py").read_text(encoding="utf-8"))
        for node in tree.body:
            names = []
            if isinstance(node, ast.ImportFrom):
                names = [node.module or ""] + [a.name for a in node.names]
            elif isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            for nm in names:
                if any(nm == d or nm.endswith("." + d) for d in SELFTEST_ONLY):
                    probs.append(f"{m}.py imports {nm} at module level")
    return probs
