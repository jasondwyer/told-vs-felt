"""PROPOSAL-x -- the package's own guard, in s's form (``valence_core/s/guard.py``).

  * ``package_sha256`` -- m's form (``m.resume.package_sha256_of``) over ``valence_core/x/*.py``;
  * ``closure_from_modules`` -- {repo-relative path: sha256} for every ``valence_core`` module a process holds outside
    x (the exclusion is exact: ``valence_core.x`` and ``valence_core.x.*``);
  * ``closure_problems`` -- the closure holds no primitive that can steer, no other unit's runner and no test double;
  * ``refuse_out`` -- x writes inside the repository only under ``data/x/``, and never under the box's weights;
  * ``refuse_campaign`` -- a stage other than the campaign writes nothing under the campaign's store or the report
    class (``data/x/ckpt/campaign/``, ``data/x/reports/``), the path checked as written and as resolved; the two roots
    are built from ``X_ROOT`` and never resolved or touched themselves;
  * ``testing_import_problems`` -- no production module imports a test double at module level;
  * ``steering_problems`` -- no production module of x names an injection, a position mask, or the adapter's calls
    that take one (v0.2 §2.1: "No steering"): x cannot steer by construction, and this is the check of the
    construction.
"""
from __future__ import annotations

import ast
import hashlib
import os
from pathlib import Path

from ..m import resume as m_resume

REPO = Path(__file__).resolve().parents[2]
PACKAGE_DIR = Path(__file__).resolve().parent
X_ROOT = REPO / "data" / "x"
WEIGHTS_ROOT = Path("/workspace/models")
PRODUCTION = ("schema", "session", "render", "reader", "fidelity", "records", "runner", "fixed", "guard")
SELFTEST_ONLY = ("testing", "selftest")
NEVER_IN_CLOSURE = ("valence_core/s/primitive.py", "valence_core/s/runner.py", "valence_core/s/records.py",
                    "valence_core/s/testing.py", "valence_core/s/selftest.py", "valence_core/n/primitive.py",
                    "valence_core/n/runner.py", "valence_core/n/testing.py", "valence_core/n/hftiny.py",
                    "valence_core/e2b/statepresent.py", "valence_core/echo/maskedprefix.py")
STEERING_NAMES = ("Injection", "PositionSpec", "_make_hooks", "_delta_for", "forward_inject", "forward_capture",
                  "register_forward_hook", "register_forward_pre_hook", "injections", "injection")


class GuardStop(SystemExit):
    pass


def package_sha256() -> str:
    return m_resume.package_sha256_of(PACKAGE_DIR)


def sha256_file(p) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def in_x(name: str) -> bool:
    return name == "valence_core.x" or name.startswith("valence_core.x.")


def closure_from_modules(modules: dict) -> dict[str, str]:
    out = {}
    for name, mod in sorted(modules.items()):
        if not (name == "valence_core" or name.startswith("valence_core.")) or in_x(name):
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


def within(p: Path, root: Path) -> bool:
    try:
        p.relative_to(root)
        return True
    except ValueError:
        return False


def refuse_out(path) -> Path:
    p = Path(path).resolve()
    if within(p, WEIGHTS_ROOT):
        raise GuardStop(f"x writes nothing under {WEIGHTS_ROOT}")
    if within(p, REPO) and not within(p, X_ROOT.resolve()):
        raise GuardStop(f"x writes inside the repository only under data/x/, not {p}")
    return p


def campaign_roots() -> tuple[Path, ...]:
    """The campaign's store and the report class, each as ``X_ROOT`` is written (``os.path.abspath``) and as it
    resolves (``data/x`` itself is no blind path), never resolved below it."""
    out: list = []
    for s in (Path(os.path.abspath(X_ROOT)), X_ROOT.resolve()):
        for r in (s / "ckpt" / "campaign", s / "reports"):
            if r not in out:
                out.append(r)
    return tuple(out)


def refuse_campaign(path, stage: str) -> Path:
    """``path``, unless a stage other than ``campaign`` would write under the campaign's store or the report class."""
    p = Path(path)
    if stage == "campaign":
        return p
    for q in (Path(os.path.abspath(p)), p.resolve()):
        for root in campaign_roots():
            if within(q, root):
                what = "store" if root.name == "campaign" else "report class"
                raise GuardStop(f"stage {stage} writes nothing under the campaign's {what}")
    return p


def refuse_test_out(path) -> Path:
    p = Path(path).resolve()
    if within(p, REPO):
        raise GuardStop("a test output is never written inside the repository")
    return refuse_out(p)


def _tree(module: str) -> ast.Module:
    return ast.parse((PACKAGE_DIR / f"{module}.py").read_text(encoding="utf-8"))


def testing_import_problems() -> list[str]:
    probs = []
    for m in PRODUCTION:
        for node in _tree(m).body:
            names = []
            if isinstance(node, ast.ImportFrom):
                names = [node.module or ""] + [a.name for a in node.names]
            elif isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            probs += [f"{m}.py imports {nm} at module level" for nm in names
                      if any(nm == d or nm.endswith("." + d) for d in SELFTEST_ONLY)]
    return probs


def steering_names(tree: ast.AST) -> list[str]:
    """Every name, attribute, imported name, argument and keyword of ``tree`` among ``STEERING_NAMES``."""
    hits = []
    for node in ast.walk(tree):
        got = []
        if isinstance(node, ast.Name):
            got = [node.id]
        elif isinstance(node, ast.Attribute):
            got = [node.attr]
        elif isinstance(node, ast.alias):
            got = [node.name, node.asname or ""]
        elif isinstance(node, ast.arg):
            got = [node.arg]
        elif isinstance(node, ast.keyword):
            got = [node.arg or ""]
        hits += [g for g in got if g in STEERING_NAMES]
    return hits


def steering_problems() -> list[str]:
    return [f"{m}.py names {h}" for m in PRODUCTION for h in steering_names(_tree(m))]
