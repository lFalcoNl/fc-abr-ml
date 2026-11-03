#!/usr/bin/env python3
"""Import-graph coverage test for the FC-ABR lock scripts (AUDIT_PROMPT_R14.md section 5, stage 1).

A gate is only as reproducible as the set of files its lock covers. This tool walks the *static* import graph of a
gate script (python AST; repository modules only) and compares it with the union of the files the lock scripts
(lock6 ... lock_r13, optionally lock_r14) cover. Every repository ``.py`` file the gate can reach but no lock covers
is printed; the exit status is 1 if there is any.

What the walk follows (it over-approximates on purpose: a file that could run must be locked):

* ``import a.b``, ``from a.b import c`` (``c`` as a module too), relative imports, in module bodies AND inside
  functions, ``if``/``try`` blocks and ``TYPE_CHECKING`` blocks; package ``__init__.py`` files on the dotted path;
* ``sys.path.insert(i, X)`` / ``sys.path.append(X)`` anywhere in a reached file: ``X`` is evaluated statically
  (``Path(__file__).resolve().parent``, ``REPO / "abr_v2" / "src"``, ``str(...)``, ``os.path.join``, f-strings over known
  names ...) and becomes a search root for every module (global fixpoint, since the order of execution is unknown);
  an expression that cannot be evaluated is reported, and its string constants are tried under the repository root;
* ``importlib.import_module("m")`` / ``__import__("m")`` with a constant argument; a non-constant argument is
  reported as an unresolved dynamic import (``--strict-dynamic`` makes it fatal);
* script references: any string constant (docstrings excluded) holding a ``*.py`` path that exists in the repository
  (``subprocess``, ``multiprocessing``, kill-script marks, lock names in ``LOCKS``) is followed as a script;
* data references (json/pt/npz/...) are listed as information; ``--data`` makes the unlocked immutable ones count.

Limits (not verified by this static walk): modules imported through names built at run time, shell scripts that set
``PYTHONPATH``, files read by name from a config at run time. The dynamic audit (``leakage_dyn_imports.py``, an
audit-hook run of the real code path) remains the cross-check; this test is the cheap one that every ``lock_r14``
``write`` and ``check`` runs.

    python import_graph.py GATE [GATE ...] [--repo R] [--locks lock6,lock7,...] [--strict] [--data]
                           [--strict-dynamic] [--strict-ambiguous] [--prune IMPORTER::MODULE ...] [--json OUT] [--md OUT]
    python import_graph.py --self-test

GATE is a path (absolute, or relative to the repository root, or a bare name in <repo>/pipeline). Read-only: it
imports lock scripts to call their ``files()`` / ``digest()`` APIs and never writes bytecode into the repository.
"""
from __future__ import annotations

import ast
import importlib
import json
import os
import re
import sys
import tempfile
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True                     # never leave __pycache__ in a repository we only read

LOCK_CHAIN = ("lock6", "lock7", "lock8", "lock8d", "lock9", "lock_rp9", "lock_rp10", "lock_s11", "lock_r13")
DATA_EXT = r"json|jsonl|pt|npz|npy|csv|txt|html|js|sh|lock|md"
MUTABLE = re.compile(r"(TEST_LOOKS|LEDGER|rows\.jsonl|\.logs\.jsonl|\.log$|_runs/|/runs/|\.md$|__pycache__)")
PY_REF = re.compile(r"[\w./+-]+\.py\b")
DATA_REF = re.compile(rf"[\w./+-]+\.(?:{DATA_EXT})\b")


def find_repo(start: Path | None = None) -> Path:
    """The repository root: $FCABR_REPO, else the nearest ancestor of this file holding pipeline/lock_r13.py."""
    env = os.environ.get("FCABR_REPO")
    if env:
        return Path(env).resolve()
    for p in (start or Path(__file__).resolve()).parents:
        if (p / "pipeline" / "lock_r13.py").is_file():
            return p
    raise SystemExit("cannot find the repository root (no ancestor holds pipeline/lock_r13.py): pass --repo")


# ------------------------------------------------------------------------------ static evaluation of path expressions
class Unresolved(Exception):
    pass


class PathEval:
    """Evaluate the small expression language the gates use to build sys.path entries, without running anything."""

    def __init__(self, file: Path, tree: ast.AST, cwd: Path,
                 foreign: Callable[[Path, str, int, str], Any] | None = None):
        self.file, self.cwd, self.foreign = file, cwd, foreign
        self.assigns: dict[str, list[ast.expr]] = {}
        self.imported: dict[str, tuple[str, int, str]] = {}               # local name -> (module, level, original)
        for n in ast.walk(tree):
            if isinstance(n, ast.Assign):
                for t in n.targets:
                    if isinstance(t, ast.Name):
                        self.assigns.setdefault(t.id, []).append(n.value)
            elif isinstance(n, ast.ImportFrom):
                for a in n.names:
                    self.imported[a.asname or a.name] = (n.module or "", n.level, a.name)
        self._busy: set[str] = set()

    def ev(self, n: ast.expr) -> Any:
        if isinstance(n, ast.Constant) and isinstance(n.value, str):
            return n.value
        if isinstance(n, ast.Name):
            if n.id == "__file__":
                return str(self.file)
            if n.id in self._busy:
                raise Unresolved(n.id)
            if n.id not in self.assigns:
                if n.id in self.imported and self.foreign:        # `from common import REPO`: evaluate it there
                    mod, level, orig = self.imported[n.id]
                    self._busy.add(n.id)
                    try:
                        return self.foreign(self.file, mod, level, orig)
                    finally:
                        self._busy.discard(n.id)
                raise Unresolved(n.id)
            self._busy.add(n.id)
            try:
                for v in self.assigns[n.id]:
                    try:
                        return self.ev(v)
                    except Unresolved:
                        continue
            finally:
                self._busy.discard(n.id)
            raise Unresolved(n.id)
        if isinstance(n, ast.JoinedStr):
            return "".join(self.ev(v.value if isinstance(v, ast.FormattedValue) else v) for v in n.values)
        if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Div, ast.Add)):
            a, b = self.ev(n.left), self.ev(n.right)
            return os.path.join(a, b) if isinstance(n.op, ast.Div) else a + b
        if isinstance(n, ast.Attribute):
            v = self.ev(n.value)
            if n.attr == "parent":
                return str(Path(v).parent)
            if n.attr in ("name", "stem"):
                return getattr(Path(v), n.attr)
            raise Unresolved(ast.unparse(n))
        if isinstance(n, ast.Subscript) and isinstance(n.value, ast.Attribute) and n.value.attr == "parents":
            idx = n.slice
            if isinstance(idx, ast.Constant) and isinstance(idx.value, int):
                return str(Path(self.ev(n.value.value)).parents[idx.value])
            raise Unresolved(ast.unparse(n))
        if isinstance(n, ast.Call):
            f = n.func
            name = f.attr if isinstance(f, ast.Attribute) else (f.id if isinstance(f, ast.Name) else "")
            full = ast.unparse(f)
            if name in ("resolve", "absolute", "expanduser", "as_posix", "realpath", "abspath") and isinstance(
                    f, ast.Attribute) and not n.args:
                return self.ev(f.value)
            if full in ("os.path.abspath", "os.path.realpath", "str", "os.fspath", "Path", "pathlib.Path",
                        "PurePath", "os.path.normpath") and len(n.args) == 1 and not n.keywords:
                return self.ev(n.args[0])
            if full in ("Path", "pathlib.Path", "PurePath", "os.path.join") and n.args:
                return os.path.join(*[self.ev(a) for a in n.args])
            if name == "joinpath" and isinstance(f, ast.Attribute):
                return os.path.join(self.ev(f.value), *[self.ev(a) for a in n.args])
            if full == "os.path.dirname" and len(n.args) == 1:
                return str(Path(self.ev(n.args[0])).parent)
            if full in ("os.getcwd", "Path.cwd", "pathlib.Path.cwd") and not n.args:
                return str(self.cwd)
        raise Unresolved(ast.unparse(n))

    def path(self, n: ast.expr) -> Path:
        p = Path(self.ev(n))
        return (p if p.is_absolute() else self.cwd / p).resolve()


def _consts(n: ast.AST) -> list[str]:
    return [c.value for c in ast.walk(n) if isinstance(c, ast.Constant) and isinstance(c.value, str)]


def _docstrings(tree: ast.AST) -> set[int]:
    ids: set[int] = set()
    for n in ast.walk(tree):
        if isinstance(n, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and n.body:
            b = n.body[0]
            if isinstance(b, ast.Expr) and isinstance(b.value, ast.Constant) and isinstance(b.value.value, str):
                ids.add(id(b.value))
    return ids


# ------------------------------------------------------------------------------------------------------ the walk
@dataclass
class Graph:
    repo: Path
    entry: Path
    reached: dict[Path, tuple[str, str]] = field(default_factory=dict)        # file -> (importer:line, kind)
    roots: dict[Path, str] = field(default_factory=dict)                      # search root -> why
    ambiguous: list[tuple[str, str, list[str]]] = field(default_factory=list)  # (importer:line, module, candidates)
    dynamic: list[str] = field(default_factory=list)                          # unresolved dynamic imports
    bad_syspath: list[str] = field(default_factory=list)                      # sys.path expressions not evaluated
    data_refs: dict[Path, str] = field(default_factory=dict)
    parse_fail: list[str] = field(default_factory=list)
    pruned: list[str] = field(default_factory=list)

    def rel(self, p: Path) -> str:
        return p.relative_to(self.repo).as_posix()

    def files(self) -> list[str]:
        return sorted(self.rel(p) for p in self.reached)


def _under(repo: Path, p: Path) -> bool:
    try:
        p.relative_to(repo)
    except ValueError:
        return False
    return "__pycache__" not in p.parts


def resolve_dotted(dotted: str, roots: Iterable[Path]) -> dict[Path, list[Path]]:
    """For each root in which the first component of ``dotted`` exists: the files python would execute (package
    ``__init__.py`` files along the path and the final module), stopping where the path leaves the module tree."""
    out: dict[Path, list[Path]] = {}
    parts = dotted.split(".") if dotted else []
    for root in roots:
        cur, hit, ok = root, [], False
        for i, c in enumerate(parts):
            if (cur / c).is_dir():
                if (cur / c / "__init__.py").is_file():
                    hit.append(cur / c / "__init__.py")
                cur, ok = cur / c, True
            elif (cur / f"{c}.py").is_file():
                hit.append(cur / f"{c}.py")
                ok = True
                break
            else:
                break
        if ok and hit:
            out[root] = hit
    return out


def walk(entry: Path, repo: Path, cwd: Path | None = None, extra_roots: Iterable[Path] = (),
         prune: Iterable[str] = ()) -> Graph:
    """Static walk from ``entry`` (a script run as ``python entry`` with ``cwd``; sys.path[0] is its directory).

    ``prune`` holds ``"<importer rel path>::<module or script name>"`` entries: that import (or script reference) in
    that file is declared not executed on the gate's code path and is not followed. ``"<file>::syspath:<text>"``
    declares a ``sys.path`` edit whose argument contains ``<text>`` as not executed (no search root is added). Each use is listed in the report.
    """
    entry, repo = entry.resolve(), repo.resolve()
    cwd = (cwd or repo / "abr_v2").resolve()
    g = Graph(repo, entry)
    pruned = set(prune)
    g.roots[entry.parent] = "script directory (sys.path[0])"
    for r in extra_roots:
        g.roots[Path(r).resolve()] = "--root"
    g.reached[entry] = ("(entry)", "entry")
    parsed: dict[Path, tuple[ast.AST, PathEval, set[int]]] = {}
    isfile_cache: dict[Path, bool] = {}
    resolved_cache: dict[tuple[str, tuple[Path, ...]], dict[Path, list[Path]]] = {}

    def isfile(p: Path) -> bool:
        if p not in isfile_cache:
            isfile_cache[p] = p.is_file()
        return isfile_cache[p]

    def foreign(cur: Path, mod: str, level: int, orig: str) -> Any:
        """Value of ``orig`` in the module that ``from mod import orig`` (inside ``cur``) names."""
        cands = resolve_dotted(mod, [cur.parent if level else r for r in ([cur.parent] if level else list(g.roots))])
        for hits in cands.values():
            tgt = hits[-1]
            if tgt.name != "__init__.py" or len(hits) == 1:
                load(tgt)
                pe = parsed[tgt][1]
                return pe.ev(ast.Name(id=orig, ctx=ast.Load()))
        raise Unresolved(orig)

    def load(f: Path) -> None:
        if f in parsed:
            return
        try:
            tree = ast.parse(f.read_text())
        except (SyntaxError, UnicodeDecodeError, OSError) as e:
            g.parse_fail.append(f"{g.rel(f)}: {e}")
            tree = ast.parse("")
        parsed[f] = (tree, PathEval(f, tree, cwd, foreign), _docstrings(tree))

    def add(f: Path, by: str, kind: str) -> None:
        if f not in g.reached and _under(repo, f) and isfile(f):
            g.reached[f] = (by, kind)

    def scan(f: Path) -> None:
        """Collect the sys.path roots a reached file adds (every reached file is assumed to run)."""
        tree, pe, _ = parsed[f]
        for n in ast.walk(tree):
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in ("insert", "append") \
                    and ast.unparse(n.func.value) == "sys.path":
                arg = n.args[-1] if n.args else None
                if arg is None:
                    continue
                where = f"{g.rel(f)}:{n.lineno}"
                skip = [k for k in pruned if k.startswith(f"{g.rel(f)}::syspath:") and
                        k.split("::syspath:", 1)[1] in ast.unparse(arg)]
                if skip:                                   # declared: this sys.path edit is in a function the gate never calls
                    g.pruned.append(f"{where}: sys.path {ast.unparse(arg)}")
                    continue
                try:
                    g.roots.setdefault(pe.path(arg), f"sys.path at {where}")
                except Unresolved as e:
                    g.bad_syspath.append(f"{where}: {ast.unparse(arg)}  (unresolved: {e})")
                    for c in _consts(arg):
                        cand = (repo / c).resolve()
                        if c and cand.is_dir():
                            g.roots.setdefault(cand, f"heuristic from {where}")

    def dotted_files(dotted: str, level: int, f: Path) -> dict[Path, list[Path]]:
        if level:
            base = f.parent
            for _ in range(level - 1):
                base = base.parent
            return resolve_dotted(dotted, [base])
        key = (dotted, tuple(g.roots))
        if key not in resolved_cache:
            resolved_cache[key] = resolve_dotted(dotted, list(g.roots))
        return resolved_cache[key]

    def imports(f: Path) -> None:
        tree, pe, docs = parsed[f]
        rel = g.rel(f)
        for n in ast.walk(tree):
            mods: list[tuple[str, int, list[str]]] = []
            if isinstance(n, ast.Import):
                mods += [(a.name, 0, []) for a in n.names]
            elif isinstance(n, ast.ImportFrom):
                mods.append((n.module or "", n.level, [a.name for a in n.names if a.name != "*"]))
            elif isinstance(n, ast.Call):
                fn = ast.unparse(n.func)
                if fn in ("importlib.import_module", "__import__", "import_module") and n.args:
                    a0 = n.args[0]
                    if isinstance(a0, ast.Constant) and isinstance(a0.value, str):
                        mods.append((a0.value, 0, []))
                    else:
                        g.dynamic.append(f"{rel}:{n.lineno}: {ast.unparse(n)[:90]}")
            for mod, level, subs in mods:
                where = f"{rel}:{n.lineno}"
                if f"{rel}::{mod}" in pruned or f"{rel}::{mod.split('.')[0]}" in pruned:
                    g.pruned.append(f"{where}: {mod}")
                    continue
                for dotted in [mod] + [f"{mod}.{s}" if mod else s for s in subs]:
                    found = dotted_files(dotted, level, f)
                    files = {x for hits in found.values() for x in hits}
                    if not level and len({tuple(h) for h in found.values()}) > 1 and dotted == mod:
                        g.ambiguous.append((where, dotted, sorted({g.rel(x) for x in files if _under(repo, x)})))
                    for x in sorted(files):
                        add(x, where, "import")
        # script and data references in string constants (docstrings excluded; lock scripts only list files)
        bases = [f.parent, repo, cwd, *g.roots]
        for c in ast.walk(tree):
            if isinstance(c, ast.Constant) and isinstance(c.value, str) and id(c) not in docs and len(c.value) < 400:
                if not f.name.startswith("lock"):
                    for tok in PY_REF.findall(c.value):
                        if f"{rel}::{tok}" in pruned:
                            continue
                        for b in bases:
                            p = (b / tok).resolve()
                            if isfile(p) and _under(repo, p):
                                add(p, f"{rel}:{c.lineno}", "script-ref")
                                break                      # a relative script name resolves against the first base only
                for tok in DATA_REF.findall(c.value):
                    for b in bases:
                        p = (b / tok).resolve()
                        if isfile(p) and _under(repo, p) and p not in g.data_refs:
                            g.data_refs[p] = f"{rel}:{c.lineno}"
        # path expressions (REPO / "data" / "table.json") that evaluate to an existing repository file
        for c in ast.walk(tree):
            if isinstance(c, ast.BinOp) and isinstance(c.op, ast.Div):
                try:
                    p = pe.path(c)
                except Exception:                          # an expression we cannot evaluate
                    continue
                if isfile(p) and _under(repo, p):
                    if p.suffix == ".py":
                        if f"{rel}::{p.name}" not in pruned and not f.name.startswith("lock"):
                            add(p, f"{rel}:{c.lineno}", "script-ref")
                    elif re.fullmatch(DATA_EXT, p.suffix[1:]) and p not in g.data_refs:
                        g.data_refs[p] = f"{rel}:{c.lineno}"

    seen_at: dict[Path, int] = {}
    while True:                                     # fixpoint: a new sys.path root can resolve earlier imports
        before = (len(g.reached), len(g.roots))
        for f in list(g.reached):
            if f not in seen_at:
                load(f)
                scan(f)
        for f in list(g.reached):
            if seen_at.get(f) != len(g.roots):
                seen_at[f] = len(g.roots)
                imports(f)
        if (len(g.reached), len(g.roots)) == before:
            break
    g.ambiguous = [(a, b, list(c)) for a, b, c in sorted({(a, b, tuple(c)) for a, b, c in g.ambiguous})]
    g.pruned = sorted(set(g.pruned))
    g.parse_fail = sorted(set(g.parse_fail))
    g.dynamic = sorted(set(g.dynamic))
    g.bad_syspath = sorted(set(g.bad_syspath))
    return g


# ------------------------------------------------------------------------------------------------- lock coverage
def load_lock_files(repo: Path, names: Iterable[str]) -> dict[str, set[str]]:
    """{lock script: set of covered repo-relative paths}, from each script's files() (digest() keys if no files())."""
    repo = repo.resolve()
    pipe = str(repo / "pipeline")
    added = pipe not in sys.path
    if added:
        sys.path.insert(0, pipe)
    out: dict[str, set[str]] = {}
    try:
        for name in names:
            if not (repo / "pipeline" / f"{name}.py").is_file():
                out[name] = set()
                continue
            mod = importlib.import_module(name)         # the walker's own dynamic import (declared in lock_r14.DYNAMIC_OK)
            if Path(mod.__file__).resolve().parent != repo / "pipeline":
                raise SystemExit(f"{name} was imported from {mod.__file__}, not from {repo}/pipeline: refusing")
            if hasattr(mod, "files"):
                out[name] = {str(x) for x in mod.files()}
            else:
                out[name] = {str(k) for k in mod.digest() if "*" not in str(k)}
    finally:
        if added:
            sys.path.remove(pipe)
    return out


def gate_locks(gate: Path) -> list[str]:
    """Lock scripts a gate declares in ``LOCKS = (...)`` (the ones it actually runs ``check`` on), else []."""
    try:
        tree = ast.parse(gate.read_text())
    except (OSError, SyntaxError):
        return []
    for n in ast.walk(tree):
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "LOCKS" for t in n.targets):
            return [c.removesuffix(".py") for c in _consts(n.value)]
    return []


@dataclass
class Report:
    gate: str
    graph: Graph
    covered: set[str]
    uncovered: list[str]
    unchecked_only: list[str]
    data_unlocked: list[str]
    lines: list[str]
    dynamic_open: list[str] = field(default_factory=list)      # unresolved dynamic imports not declared in dynamic_ok
    dynamic_exempt: list[str] = field(default_factory=list)    # ... declared in dynamic_ok (file, line, reason)
    data_exempt: list[str] = field(default_factory=list)       # unlocked data refs declared in data_ok


def _is_covered(path: str, covered: set[str]) -> bool:
    """Covered by name, or under a wildcard entry such as ``realplayer/media/*`` (a digest of a whole directory)."""
    return path in covered or any(c.endswith("/*") and path.startswith(c[:-1]) for c in covered)


def check_graph(gate: Path, repo: Path, covered_by: dict[str, set[str]], *, strict: bool = False, data: bool = False,
                strict_dynamic: bool = False, prune: Iterable[str] = (), extra_roots: Iterable[Path] = (),
                cwd: Path | None = None, dynamic_ok: Iterable[tuple[str, int, str]] = (),
                data_ok: dict[str, str] | None = None, strict_ambiguous: bool = False) -> tuple[int, Report]:
    """Walk ``gate``; return (exit status, report). ``covered_by`` maps a lock name to the files it covers.

    ``dynamic_ok`` holds declared, justified exemptions ``(repo-relative file, line, reason)`` for an unresolved dynamic
    import (an exemption that matches nothing is itself reported, so a stale list cannot hide a new site);
    ``data_ok`` maps an unlocked data file to the reason it is not read on the gate's path;
    ``strict_ambiguous`` makes a module name found under two search roots fatal.
    """
    g = walk(gate, repo, cwd=cwd, extra_roots=extra_roots, prune=prune)
    covered = set().union(*covered_by.values()) if covered_by else set()
    ok_sites = {f"{f}:{ln}": why for f, ln, why in dynamic_ok}
    dyn_open = [d for d in g.dynamic if d.rsplit(": ", 1)[0] not in ok_sites and
                not any(d.startswith(k + ":") for k in ok_sites)]
    dyn_exempt = [f"{d}   [declared: {ok_sites[k]}]" for d in g.dynamic for k in ok_sites if d.startswith(k + ":")]
    dyn_stale = [k for k in ok_sites if not any(d.startswith(k + ":") for d in g.dynamic)]
    files = g.files()
    uncovered = [f for f in files if not _is_covered(f, covered)]
    checked = [x for x in gate_locks(gate) if x in covered_by]
    own = set().union(*(covered_by[x] for x in checked)) if checked else covered
    unchecked_only = [f for f in files if f in covered and f not in own]
    data_rel = {g.rel(p): w for p, w in g.data_refs.items()}
    data_ok = data_ok or {}
    data_all = [d for d in sorted(data_rel) if not _is_covered(d, covered) and not MUTABLE.search(d)]
    data_unlocked = [d for d in data_all if d not in data_ok]
    data_exempt = [f"{d}   [declared: {data_ok[d]}]" for d in data_all if d in data_ok]
    L: list[str] = []
    L.append(f"== {g.rel(gate.resolve()) if _under(g.repo, gate.resolve()) else gate}: {len(files)} repository .py "
             f"files reachable (import / sys.path / script reference) ==")
    for f in files:
        by, kind = g.reached[g.repo / f]
        tag = "OK       " if f in covered else "UNCOVERED"
        locks = ",".join(k for k, v in covered_by.items() if f in v) or "-"
        L.append(f"  {tag} {f}   <- {by} [{kind}] locks={locks}")
    L.append(f"\n== search roots ({len(g.roots)}) ==")
    L += [f"  {g.rel(r) if _under(g.repo, r) else r}   ({w})" for r, w in sorted(g.roots.items(), key=str)]
    if g.ambiguous:
        L.append(f"\n== ambiguous module names (same dotted name under several roots; all candidates followed) ==")
        L += [f"  {w}: {m} -> {', '.join(c)}" for w, m, c in g.ambiguous]
    for title, items in (("sys.path expressions that could not be evaluated", g.bad_syspath),
                         ("unresolved dynamic imports (non-constant argument), NOT declared", dyn_open),
                         ("unresolved dynamic imports declared in DYNAMIC_OK (justified exemptions)", dyn_exempt),
                         ("DYNAMIC_OK entries that match no dynamic import (stale; counted)", dyn_stale),
                         ("files that did not parse", g.parse_fail),
                         ("pruned imports (declared not executed; justify each in the lock)", g.pruned)):
        if items:
            L.append(f"\n== {title} ==")
            L += [f"  {x}" for x in items]
    L.append(f"\n== data files referenced by string constant, immutable, covered by no lock "
             f"({'COUNTED' if data else 'information only'}): {len(data_unlocked)} ==")
    L += [f"  {d}   <- {data_rel[d]}" for d in data_unlocked]
    if data_exempt:
        L.append(f"  declared not read on the gate's path (data_ok): {len(data_exempt)}")
        L += [f"    {d}" for d in data_exempt]
    if gate_locks(gate):
        L.append(f"\n== covered only by locks the gate does not run (LOCKS = {gate_locks(gate)}): "
                 f"{len(unchecked_only)} {'(COUNTED, --strict)' if strict else '(information)'} ==")
        L += [f"  {f}" for f in unchecked_only]
    bad = list(uncovered)
    if strict:
        bad += unchecked_only
    if data:
        bad += data_unlocked
    if strict_dynamic:
        bad += dyn_open + dyn_stale
    if strict_ambiguous:
        bad += [f"ambiguous {m}" for _, m, _ in g.ambiguous]
    L.append(f"\n== UNCOVERED modules (in the gate's import graph, in no lock): {len(uncovered)} ==")
    L += [f"  {f}   <- {g.reached[g.repo / f][0]}" for f in uncovered]
    L.append("RESULT: " + ("FAIL - the lock does not cover the gate's import graph" if bad else "OK - every reachable "
                                                                                            "module is covered"))
    return (1 if bad else 0), Report(g.rel(gate.resolve()) if _under(g.repo, gate.resolve()) else str(gate), g,
                                     covered, uncovered, unchecked_only, data_unlocked, L, dyn_open + dyn_stale,
                                     dyn_exempt, data_exempt)


# --------------------------------------------------------------------------------------------------------- CLI
def _resolve_gate(arg: str, repo: Path) -> Path:
    for c in (Path(arg), repo / arg, repo / "pipeline" / arg):
        if c.is_file():
            return c.resolve()
    raise SystemExit(f"gate not found: {arg}")


def self_test() -> None:
    """Synthetic repository under a temp directory: every mechanism the walk claims, and the lock comparison."""
    with tempfile.TemporaryDirectory(prefix="ig_selftest_") as td:
        repo = Path(td).resolve()
        w = lambda p, s: (repo / p).parent.mkdir(parents=True, exist_ok=True) or (repo / p).write_text(s)   # noqa: E731
        w("pipeline/gate.py", '''"""gate. mentions ghost.py in a docstring only"""
import sys
from pathlib import Path
import mod_a
PIPE = Path(__file__).resolve().parent
REPO = PIPE.parent
def late():
    sys.path.insert(0, str(REPO / "lib"))
    import pkg.sub
    from pkg import sub2
    import importlib
    importlib.import_module("dynmod")
    sys.path.insert(0, str(REPO / "harness" / VERSION))     # unresolvable, constants tried under the repo
    from tool import play
    subprocess_args = [sys.executable, str(PIPE / "child.py"), "check"]
    cfg = REPO / "data" / "table.json"
    state = REPO / "pipeline" / "TEST_LOOKS.jsonl"
    return importlib.import_module(name)
''')
        w("pipeline/mod_a.py", "from . import mod_b\nimport mod_c\n")
        w("pipeline/mod_b.py", "x = 1\n")
        w("pipeline/mod_c.py", "import os\nif False:\n    import tail_mod\n")
        w("pipeline/tail_mod.py", "y = 1\n")
        w("pipeline/child.py", "print('child')\n")
        w("pipeline/unused.py", "z = 1\n")
        w("lib/pkg/__init__.py", "")
        w("lib/pkg/sub.py", "import deep\n")
        w("lib/pkg/sub2.py", "")
        w("lib/deep.py", "")
        w("lib/dynmod.py", "")
        w("lib/never.py", "")
        w("harness/tool.py", "def play(): pass\n")
        w("harness/extra.py", "")
        w("data/table.json", "{}")
        w("pipeline/TEST_LOOKS.jsonl", "")
        (repo / "abr_v2").mkdir()
        g = walk(repo / "pipeline" / "gate.py", repo)
        want = {"pipeline/gate.py", "pipeline/mod_a.py", "pipeline/mod_b.py", "pipeline/mod_c.py",
                "pipeline/tail_mod.py", "pipeline/child.py", "lib/pkg/__init__.py", "lib/pkg/sub.py",
                "lib/pkg/sub2.py", "lib/deep.py", "lib/dynmod.py", "harness/tool.py"}
        got = set(g.files())
        assert got == want, f"walk mismatch: missing {sorted(want - got)}, extra {sorted(got - want)}"
        assert any("name" in d for d in g.dynamic), g.dynamic              # importlib.import_module(name)
        assert any("VERSION" in d for d in g.bad_syspath), g.bad_syspath
        assert not any("data/table.json" == g.rel(p) and False for p in g.data_refs)
        rels = {g.rel(p) for p in g.data_refs}
        assert "data/table.json" in rels and "pipeline/TEST_LOOKS.jsonl" in rels, rels
        # coverage: lock A covers part, lock B the rest minus two files
        part = {"pipeline/gate.py", "pipeline/mod_a.py", "pipeline/mod_b.py", "pipeline/mod_c.py"}
        rc, rep = check_graph(repo / "pipeline" / "gate.py", repo, {"lockA": part})
        assert rc == 1 and set(rep.uncovered) == want - part, rep.uncovered
        rc, rep = check_graph(repo / "pipeline" / "gate.py", repo, {"lockA": part, "lockB": want - part})
        assert rc == 0 and not rep.uncovered, rep.uncovered
        assert "data/table.json" in rep.data_unlocked and "pipeline/TEST_LOOKS.jsonl" not in rep.data_unlocked
        rc, _ = check_graph(repo / "pipeline" / "gate.py", repo, {"lockA": part, "lockB": want - part}, data=True)
        assert rc == 1                                                    # data counted, table.json unlocked
        rc, _ = check_graph(repo / "pipeline" / "gate.py", repo, {"lockA": want}, strict_dynamic=True)
        assert rc == 1                                                    # unresolved dynamic import is fatal
        # prune: declare the (never executed) tail import
        g2 = walk(repo / "pipeline" / "gate.py", repo, prune=["pipeline/mod_c.py::tail_mod"])
        assert "pipeline/tail_mod.py" not in g2.files() and g2.pruned, (g2.files(), g2.pruned)
        # declared dynamic-import exemption (file, line, reason) and a stale one; data_ok; wildcard coverage
        ln = next(i for i, t in enumerate((repo / "pipeline/gate.py").read_text().splitlines(), 1) if "import_module(name)" in t)
        full = {"lockA": want | {"data/*"}}
        rc, rep_ = check_graph(repo / "pipeline" / "gate.py", repo, full, strict_dynamic=True,
                               dynamic_ok=[("pipeline/gate.py", ln, "test")])
        assert rc == 0 and not rep_.dynamic_open and len(rep_.dynamic_exempt) == 1, rep_.dynamic_open
        rc, rep_ = check_graph(repo / "pipeline" / "gate.py", repo, full, strict_dynamic=True,
                               dynamic_ok=[("pipeline/gate.py", ln + 1, "test")])
        assert rc == 1 and len(rep_.dynamic_open) == 2, rep_.dynamic_open                # wrong line: still open + stale
        rc, rep_ = check_graph(repo / "pipeline" / "gate.py", repo, {"lockA": want}, data=True,
                               dynamic_ok=[("pipeline/gate.py", ln, "t")], data_ok={"data/table.json": "not read"})
        assert rc == 0 and rep_.data_exempt, rep_.data_unlocked
        w("harness2/tool.py", "")
        rc, rep_ = check_graph(repo / "pipeline" / "gate.py", repo, {"lockA": want}, extra_roots=[repo / "harness2"],
                               strict_ambiguous=True)
        assert rc == 1 and rep_.graph.ambiguous, "two tool.py candidates must fail with strict_ambiguous"
        # the evaluator
        t = ast.parse("A = Path(__file__).resolve().parent.parent\nB = str(A / 'x' / 'y')\nC = f'{A}/z'\n"
                      "D = os.path.join(os.path.dirname(__file__), '..', 'q')\n")
        pe = PathEval(repo / "pipeline" / "gate.py", t, repo / "abr_v2")
        assert pe.path(ast.parse("B", mode="eval").body) == repo / "x" / "y"
        assert pe.path(ast.parse("C", mode="eval").body) == repo / "z"
        assert pe.path(ast.parse("D", mode="eval").body) == repo / "q"
    print("import_graph self-test OK")


def main(argv: list[str]) -> int:
    if "--self-test" in argv:
        self_test()
        return 0
    opts: dict[str, Any] = {"repo": None, "locks": None, "json": None, "md": None, "prune": [], "root": []}
    flags = {"--strict": False, "--data": False, "--strict-dynamic": False, "--quiet": False,
             "--strict-ambiguous": False}
    gates: list[str] = []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in flags:
            flags[a] = True
        elif a in ("--repo", "--locks", "--json", "--md"):
            i += 1
            opts[a[2:]] = argv[i]
        elif a in ("--prune", "--root"):
            i += 1
            opts[a[2:]].append(argv[i])
        elif a.startswith("-"):
            raise SystemExit(__doc__)
        else:
            gates.append(a)
        i += 1
    if not gates:
        raise SystemExit(__doc__)
    repo = Path(opts["repo"]).resolve() if opts["repo"] else find_repo()
    lock_names = opts["locks"].split(",") if opts["locks"] else list(LOCK_CHAIN)
    covered_by = load_lock_files(repo, lock_names)
    missing = [k for k, v in covered_by.items() if not v]
    if missing:
        print(f"WARNING: lock scripts with no files (absent or empty): {missing}")
    status, out_json = 0, {}
    for gname in gates:
        gate = _resolve_gate(gname, repo)
        rc, rep = check_graph(gate, repo, covered_by, strict=flags["--strict"], data=flags["--data"],
                              strict_dynamic=flags["--strict-dynamic"], prune=opts["prune"],
                              strict_ambiguous=flags["--strict-ambiguous"],
                              extra_roots=[Path(r) for r in opts["root"]])
        status |= rc
        if not flags["--quiet"]:
            print("\n".join(rep.lines) + "\n")
        out_json[rep.gate] = {"reachable": rep.graph.files(), "uncovered": rep.uncovered,
                              "covered_by_unchecked_lock_only": rep.unchecked_only,
                              "data_unlocked": rep.data_unlocked, "ambiguous": rep.graph.ambiguous,
                              "dynamic": rep.graph.dynamic, "bad_syspath": rep.graph.bad_syspath,
                              "pruned": rep.graph.pruned}
    if opts["json"]:
        Path(opts["json"]).write_text(json.dumps(out_json, indent=1) + "\n")
    return status


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
