"""The single scorer: main's ``pipeline/r14/w4/analysis14.py`` (the registered analysis), loaded from the repository by
path and refused unless its sha256 equals the one pinned in ``pipeline/r14/w4/HASHES14.json``.

fcabr keeps no copy of the analysis. Everything that scores rows (screens, gates, comparisons) calls ``scorer()``,
so a stale copy cannot be used by accident (PIPELINE_SPEED A11). ``scorer_at(ref)`` loads the analysis of another
commit from git (``git show REF:...``) with the same check against that commit's HASHES14.json, to reproduce a
result that was scored before main's analysis changed.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
from functools import cache
from pathlib import Path
from types import ModuleType

from fcabr.config import PACKAGE

W4 = PACKAGE.parents[1] / "w4"  # pipeline/r14/w4 in the same checkout
SCORER = W4 / "analysis14.py"
HASHES = W4 / "HASHES14.json"


def pinned_sha256() -> str:
    return str(json.loads(HASHES.read_text())["analysis14.py"])


@cache
def scorer() -> ModuleType:
    """main's analysis14, after checking its sha256 against HASHES14.json."""
    got = hashlib.sha256(SCORER.read_bytes()).hexdigest()
    want = pinned_sha256()
    if got != want:
        raise RuntimeError(f"{SCORER}: sha256 {got} != pinned {want} (HASHES14.json); merge main before scoring")
    spec = importlib.util.spec_from_file_location("analysis14", SCORER)
    if spec is None or spec.loader is None:
        raise ImportError(SCORER)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def _git(*args: str) -> bytes:
    return subprocess.run(["git", "-C", str(W4), *args], capture_output=True, check=True).stdout


@cache
def scorer_at(ref: str) -> ModuleType:
    """analysis14 as of git ``ref``, after checking its sha256 against HASHES14.json at the same ref."""
    src = _git("show", f"{ref}:pipeline/r14/w4/analysis14.py")
    want = json.loads(_git("show", f"{ref}:pipeline/r14/w4/HASHES14.json"))["analysis14.py"]
    got = hashlib.sha256(src).hexdigest()
    if got != want:
        raise RuntimeError(f"analysis14 at {ref}: sha256 {got} != HASHES14.json {want}")
    path = Path(tempfile.mkdtemp(prefix="analysis14_")) / f"analysis14_{got[:12]}.py"
    path.write_bytes(src)
    spec = importlib.util.spec_from_file_location(f"analysis14_{got[:12]}", path)
    if spec is None or spec.loader is None:
        raise ImportError(path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod
