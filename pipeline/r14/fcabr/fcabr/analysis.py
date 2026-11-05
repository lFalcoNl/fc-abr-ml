"""The single scorer: main's ``pipeline/r14/w4/analysis14.py`` (the registered analysis), loaded from the repository by
path and refused unless its sha256 equals the one pinned in ``pipeline/r14/w4/HASHES14.json``.

fcabr keeps no copy of the analysis. Everything that scores rows (screens, gates, comparisons) calls ``scorer()``,
so a stale copy cannot be used by accident (PIPELINE_SPEED A11).
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
from functools import cache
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
    spec.loader.exec_module(mod)
    return mod
