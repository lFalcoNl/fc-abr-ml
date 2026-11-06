"""Run manifests (PIPELINE_SPEED A7): what a run of the pipeline was, so that rows are never mixed across runs.

A run is identified by its **identity**: everything that determines its rows. That covers the fcabr configuration
and the code/data/model tree sha (``fcabr.frozen.manifest``), the sha256 of every input file, the extra code files of
the experimental stack, the seed rule and the shard. ``run_key`` is the sha256 of the canonical identity. Each output
file gets a manifest next to it (``<output>.manifest.json``) with the identity, the run key, the commit, the
execution environment (torch threads and version, numpy, python) and, when the run finishes, the sha256 of the
output.

Resume rules:
* an output may be appended to only if its manifest has the same run key (``open_run`` refuses otherwise, so an
  f100 run can never append to g8c rows);
* a row is skipped on resume only if it carries the same ``run_key`` (``done_keys``).

Behaviour comes from the configuration, never from environment variables: ``refuse_stray_env`` stops a run when
any ``R15_*`` variable that could change behaviour is set. Data-location variables are allowed (``ALLOWED_ENV``),
because the inputs they name are pinned by sha256 in the identity.
"""

from __future__ import annotations

import hashlib
import json
import os
import platform
import subprocess
from collections.abc import Iterable, Mapping
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

import numpy as np

from fcabr.config import PACKAGE, canonical

ALLOWED_ENV = frozenset({"R15_SELNPZ", "R15_MAIN"})  # data locations; their files are pinned in the identity


def sha256_file(path: Path | str) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def refuse_stray_env(prefix: str = "R15_", allowed: Iterable[str] = ALLOWED_ENV) -> None:
    """Raise if a behaviour-changing ``prefix*`` environment variable is set."""
    stray = sorted(k for k in os.environ if k.startswith(prefix) and k not in set(allowed))
    if stray:
        raise RuntimeError(f"refusing to run with {stray} set: behaviour comes from the fcabr configuration only")


def git_commit(cwd: Path = PACKAGE) -> str:
    """HEAD of the repository holding ``cwd`` (with ``-dirty`` if tracked files differ)."""
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=cwd, capture_output=True, text=True, check=True).stdout
    dirty = subprocess.run(
        ["git", "status", "--porcelain", "--untracked-files=no"], cwd=cwd, capture_output=True, text=True
    )
    return head.strip() + ("-dirty" if dirty.stdout.strip() else "")


def execution_env() -> dict[str, Any]:
    """The numerical environment of this process (recorded, not part of the identity)."""
    import torch

    return {
        "torch_version": torch.__version__,
        "torch_threads": torch.get_num_threads(),
        "TORCH_THREADS": os.environ.get("TORCH_THREADS"),
        "OMP_NUM_THREADS": os.environ.get("OMP_NUM_THREADS"),
        "numpy_version": np.__version__,
        "python": platform.python_version(),
        "machine": platform.machine(),
    }


@dataclass(frozen=True)
class Identity:
    """Everything that determines a run's rows."""

    task: str  # e.g. "screen"
    config: str  # fcabr configuration name ("" if the run does not use fcabr)
    tree_sha256: str  # fcabr.frozen.manifest(config)["tree_sha256"] ("" if no config)
    inputs: Mapping[str, str]  # input path -> sha256
    code: Mapping[str, str]  # extra code files (e.g. the experimental stack) -> sha256
    seeds: str  # seed rule, e.g. "imod" or "0,1,2,3,4"
    shard: tuple[int, int]  # (k, n)
    params: Mapping[str, Any] = field(default_factory=dict)  # any other setting that changes rows

    def key(self) -> str:
        d = asdict(self)
        d["shard"] = list(self.shard)
        return hashlib.sha256(canonical(d).encode()).hexdigest()


def identity(
    task: str,
    config: str,
    inputs: Iterable[Path | str],
    code: Iterable[Path | str] = (),
    seeds: str = "",
    shard: tuple[int, int] = (0, 1),
    params: Mapping[str, Any] | None = None,
) -> Identity:
    """Build an identity, hashing the given files (and the fcabr tree of ``config``)."""
    tree = ""
    if config:
        from fcabr.variants.named import tree_sha256  # = frozen manifest tree for plain names, browser_risk hash for its variants

        tree = tree_sha256(config)
    return Identity(
        task=task,
        config=config,
        tree_sha256=tree,
        inputs={str(p): sha256_file(p) for p in sorted(map(str, inputs))},
        code={str(p): sha256_file(p) for p in sorted(map(str, code))},
        seeds=seeds,
        shard=shard,
        params=dict(params or {}),
    )


def manifest_path(output: Path) -> Path:
    return output.with_name(output.name + ".manifest.json")


def open_run(output: Path, ident: Identity) -> dict[str, Any]:
    """Start or resume writing ``output``; refuse if it belongs to another run. Returns the manifest."""
    mp, key = manifest_path(output), ident.key()
    if mp.exists():
        m: dict[str, Any] = json.loads(mp.read_text())
        if m["run_key"] != key:
            raise RuntimeError(f"{output} belongs to run {m['run_key'][:12]}, not {key[:12]}: write to a new output")
        return m
    if output.exists() and output.stat().st_size:
        raise RuntimeError(f"{output} has rows but no manifest: refusing to append")
    d = asdict(ident)
    d["shard"] = list(ident.shard)
    m = {"run_key": key, "identity": d, "commit": git_commit(), "env": execution_env(), "status": "running"}
    output.parent.mkdir(parents=True, exist_ok=True)
    mp.write_text(json.dumps(m, indent=1, sort_keys=True) + "\n")
    return m


def done_keys(output: Path, run_key: str, key_fields: tuple[str, ...] = ("i", "seed")) -> set[tuple[Any, ...]]:
    """Row keys already in ``output`` for this run (rows of another run are never counted)."""
    if not output.exists():
        return set()
    out = set()
    for line in output.read_text().splitlines():
        r = json.loads(line)
        if r.get("run_key") == run_key:
            out.add(tuple(r[f] for f in key_fields))
    return out


def close_run(output: Path) -> dict[str, Any]:
    """Record the finished output's sha256 in its manifest."""
    mp = manifest_path(output)
    m: dict[str, Any] = json.loads(mp.read_text())
    m.update(status="done", outputs={str(output): sha256_file(output)}, env_at_close=execution_env())
    mp.write_text(json.dumps(m, indent=1, sort_keys=True) + "\n")
    return m
