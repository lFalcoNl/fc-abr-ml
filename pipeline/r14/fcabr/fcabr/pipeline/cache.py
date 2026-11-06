"""Content-addressed row cache (PIPELINE_SPEED A9): a row is computed once per content, whatever run asks for it.

The key of a row is the sha256 of everything that determines it:

* the run identity without the shard (:class:`fcabr.pipeline.manifest.Identity`): fcabr configuration and tree sha,
  input and code sha256, seed rule, other parameters such as levers, forecaster/rq files and planning horizon;
* the window: list name, set, position, name, and the sha256 of the trace samples actually simulated;
* the seed (instance) of the session.

Rows live as ``<root>/<key[:2]>/<key>.json``. ``get`` returns a stored row only when its recorded key matches, and
``put`` refuses to overwrite a different row under the same key, so a stale or colliding cache entry cannot be
served silently.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping, Sequence
from dataclasses import asdict
from pathlib import Path
from typing import Any

import numpy as np

from fcabr.config import canonical
from fcabr.pipeline.manifest import Identity


def trace_sha256(kbps: Sequence[float], rtt_ms: Sequence[float]) -> str:
    """sha256 of a trace's per-tick capacity and RTT (float64, little endian)."""
    a = np.ascontiguousarray(np.asarray([kbps, rtt_ms], dtype="<f8"))
    return hashlib.sha256(a.tobytes()).hexdigest()


def row_key(ident: Identity, window: Mapping[str, Any], trace_sha: str, seed: int, list_name: str) -> str:
    d = asdict(ident)
    d.pop("shard")  # the shard does not change a row
    win = {"list": list_name, "set": window["set"], "pos": int(window["pos"]), "name": window["name"]}
    return hashlib.sha256(
        canonical({"run": d, "window": win, "trace": trace_sha, "seed": int(seed)}).encode()
    ).hexdigest()


class RowCache:
    def __init__(self, root: Path) -> None:
        self.root = root

    def _path(self, key: str) -> Path:
        return self.root / key[:2] / f"{key}.json"

    def get(self, key: str) -> dict[str, Any] | None:
        p = self._path(key)
        if not p.exists():
            return None
        d = json.loads(p.read_text())
        if d.get("key") != key:
            raise RuntimeError(f"cache entry {p} holds key {d.get('key')}")
        row: dict[str, Any] = d["row"]
        return row

    def put(self, key: str, row: Mapping[str, Any]) -> None:
        p = self._path(key)
        body = {"key": key, "row": dict(row)}
        if p.exists():
            if json.loads(p.read_text()) != json.loads(json.dumps(body)):
                raise RuntimeError(f"cache entry {key} exists with a different row (incomplete key?)")
            return
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(".tmp")
        tmp.write_text(json.dumps(body, sort_keys=True))
        tmp.replace(p)
