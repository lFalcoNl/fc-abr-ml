"""The collect stage: verify the shard outputs of one run and merge them into one rows file.

    python3 -m fcabr.pipeline collect --out MERGED.jsonl SHARD_OUTPUT [SHARD_OUTPUT ...] [--expect N] [--commit MSG]

Each shard output must have its manifest (``<output>.manifest.json``, fcabr.pipeline.manifest). The manifest must be
``done``; the output's sha256 must still be the recorded one; the shards must share one identity except for the
shard, and cover shards 0..N-1 exactly once. Every row must carry its shard's run key, and no window may appear
twice. The merged rows (sorted by window) go to ``--out``, with ``<out>.collect.json`` recording the shards, run keys
and sha256s. With ``--commit``, both are committed together (one commit per collected run).
"""

from __future__ import annotations

import json
import subprocess
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from fcabr.pipeline.manifest import manifest_path, sha256_file


def verify(outputs: Sequence[Path]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """The merged rows of the shard outputs, and the collection record; raises on any inconsistency."""
    mans = []
    for out in outputs:
        mp = manifest_path(out)
        if not mp.exists():
            raise RuntimeError(f"{out}: no manifest")
        m = json.loads(mp.read_text())
        if m.get("status") != "done":
            raise RuntimeError(f"{out}: run not finished ({m.get('status')})")
        if m["outputs"].get(str(out)) != sha256_file(out):
            raise RuntimeError(f"{out}: changed since its run finished")
        mans.append(m)
    idents = [{k: v for k, v in m["identity"].items() if k != "shard"} for m in mans]
    if any(i != idents[0] for i in idents):
        raise RuntimeError("shards come from different runs (identities differ beyond the shard)")
    shards = sorted(tuple(m["identity"]["shard"]) for m in mans)
    n = shards[0][1]
    if shards != [(k, n) for k in range(n)]:
        raise RuntimeError(f"shards {shards} do not cover 0..{n - 1} exactly once")
    rows: dict[int, dict[str, Any]] = {}
    for out, m in zip(outputs, mans, strict=True):
        for line in out.read_text().splitlines():
            r = json.loads(line)
            if r.get("run_key") != m["run_key"]:
                raise RuntimeError(f"{out}: a row of another run (window {r.get('i')})")
            if r["i"] in rows:
                raise RuntimeError(f"window {r['i']} appears twice")
            rows[r["i"]] = r
    record = {
        "identity": idents[0],
        "shards": [
            {
                "output": str(o),
                "shard": m["identity"]["shard"],
                "run_key": m["run_key"],
                "sha256": m["outputs"][str(o)],
                "commit": m["commit"],
            }
            for o, m in zip(outputs, mans, strict=True)
        ],
        "rows": len(rows),
    }
    return [rows[i] for i in sorted(rows)], record


def collect(outputs: Sequence[Path], out: Path, expect: int | None = None, commit: str | None = None) -> dict[str, Any]:
    rows, record = verify(outputs)
    if expect is not None and len(rows) != expect:
        raise RuntimeError(f"{len(rows)} rows, expected {expect}")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("".join(json.dumps(r) + "\n" for r in rows))
    record["merged"] = {str(out): sha256_file(out)}
    rec_path = out.with_name(out.name + ".collect.json")
    rec_path.write_text(json.dumps(record, indent=1, sort_keys=True) + "\n")
    if commit:
        subprocess.run(["git", "add", "-f", str(out), str(rec_path)], cwd=out.parent, check=True)
        subprocess.run(["git", "commit", "-q", "-m", commit], cwd=out.parent, check=True)
    return record
