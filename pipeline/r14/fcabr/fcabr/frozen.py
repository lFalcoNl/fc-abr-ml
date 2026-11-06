"""Frozen-candidate manifests: the sha256 of the code, configuration, data and models behind every decision."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from fcabr.config import CONFIGS, PACKAGE, forecaster_tag, load_config

FROZEN = PACKAGE / "frozen"
RETIRED_FORECASTERS = frozenset({"g8c"})  # retired for CONF (AUDIT_ML_R3 B1): never frozen


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def manifest(name: str) -> dict[str, Any]:
    """The manifest of configuration ``name`` as the tree stands now."""
    cfg_file = CONFIGS / f"{name}.json"
    cfg = load_config(cfg_file)  # checks the config's own hash and its pinned files
    code = {str(p.relative_to(PACKAGE)): _sha(p) for p in sorted(PACKAGE.glob("*.py"))}
    files = {rel: _sha(PACKAGE / rel) for rel in sorted(cfg.files_sha256)}
    files[f"configs/{name}.json"] = _sha(cfg_file)
    tree = hashlib.sha256("".join(f"{k} {v}\n" for k, v in sorted({**code, **files}.items())).encode()).hexdigest()
    return {
        "config": name,
        "config_sha256": cfg.sha256,
        "forecaster_tag": forecaster_tag(cfg),
        "code": code,
        "files": files,
        "tree_sha256": tree,
    }


def write(name: str) -> Path:
    tag = forecaster_tag(load_config(CONFIGS / f"{name}.json"))
    if tag in RETIRED_FORECASTERS:
        raise ValueError(f"{name}: forecaster {tag!r} is retired and cannot be frozen")
    FROZEN.mkdir(exist_ok=True)
    out = FROZEN / f"{name}.json"
    out.write_text(json.dumps(manifest(name), indent=1, sort_keys=True) + "\n")
    return out


def verify(name: str) -> list[str]:
    """Paths whose hash differs from the frozen manifest (empty = the tree is the frozen one)."""
    want = json.loads((FROZEN / f"{name}.json").read_text())
    got = manifest(name)
    bad = [k for k in ("config_sha256", "tree_sha256") if want[k] != got[k]]
    for part in ("code", "files"):
        keys = set(want[part]) | set(got[part])
        bad += sorted(k for k in keys if want[part].get(k) != got[part].get(k))
    return bad
