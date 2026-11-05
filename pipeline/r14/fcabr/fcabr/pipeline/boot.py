"""Runner boot (PIPELINE_SPEED A5): one command that turns a runner session into a finished, pushed shard.

    python3 -I -m fcabr.pipeline.boot PLAN.json K N          (or tools/runner_boot.sh PLAN.json K N)

A plan (JSON) names the work of one shard. The runner:

1. **preflight**: free disk >= ``min_free_gb``; the listed modules import; every pinned file has its sha256;
2. **stages**: runs each stage's command with ``{k}``/``{n}`` filled in. A stage that finished before is skipped
   when its marker (``<state>/<stage>.k<K>of<N>.done``) records the same command and its outputs still have the
   recorded sha256, so a restarted runner resumes where it stopped;
3. **push**: commits the outputs and a ``DONE.k<K>of<N>.json`` marker (stage list, output sha256, timings) to the
   plan's branch, retrying with backoff. The coordinator polls ``git ls-remote`` for ``DONE`` markers and resubmits
   missing shards; :func:`plan_shards` chooses the shard count from measured timings.

Plan::

    {"name": "screen-pick-d300", "branch": "r15-runner-screen", "state_dir": "runs/state", "min_free_gb": 3,
     "imports": ["numpy", "torch", "fcabr"], "files_sha256": {"path": "sha"},
     "stages": [{"name": "screen", "cmd": "python3 -I run_screen.py ... --shard {k}/{n}",
                 "outputs": ["runs/x.s{k}of{n}.jsonl"]}],
     "push": ["runs/x.s{k}of{n}.jsonl"]}
"""

from __future__ import annotations

import importlib
import json
import math
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from fcabr.pipeline.manifest import sha256_file


@dataclass(frozen=True)
class Stage:
    name: str
    cmd: str
    outputs: tuple[str, ...]


@dataclass(frozen=True)
class Plan:
    name: str
    branch: str
    state_dir: str
    min_free_gb: float
    imports: tuple[str, ...]
    files_sha256: dict[str, str]
    stages: tuple[Stage, ...]
    push: tuple[str, ...]

    @staticmethod
    def load(path: Path) -> Plan:
        d = json.loads(path.read_text())
        return Plan(
            name=d["name"],
            branch=d["branch"],
            state_dir=d.get("state_dir", "runs/state"),
            min_free_gb=float(d.get("min_free_gb", 3.0)),
            imports=tuple(d.get("imports", ())),
            files_sha256=dict(d.get("files_sha256", {})),
            stages=tuple(Stage(s["name"], s["cmd"], tuple(s.get("outputs", ()))) for s in d["stages"]),
            push=tuple(d.get("push", ())),
        )


def plan_shards(n_items: int, s_per_item: float, setup_s: float, target_wall_s: float, max_shards: int = 32) -> int:
    """Fewest shards whose wall time (setup + items x s / shards) meets the target (at most ``max_shards``)."""
    work = n_items * s_per_item
    if target_wall_s <= setup_s:
        return max_shards
    return max(1, min(max_shards, math.ceil(work / (target_wall_s - setup_s))))


def preflight(plan: Plan, root: Path) -> list[str]:
    """Problems that stop the run (empty = go)."""
    bad = []
    free = shutil.disk_usage(root).free / 1e9
    if free < plan.min_free_gb:
        bad.append(f"free disk {free:.1f} GB < {plan.min_free_gb} GB")
    for mod in plan.imports:
        try:
            importlib.import_module(mod)
        except Exception as e:
            bad.append(f"import {mod}: {e!r}")
    for rel, want in plan.files_sha256.items():
        p = root / rel
        if not p.exists():
            bad.append(f"missing {rel}")
        elif sha256_file(p) != want:
            bad.append(f"sha256 {rel} differs from the plan")
    return bad


def _fill(s: str, k: int, n: int) -> str:
    return s.replace("{k}", str(k)).replace("{n}", str(n))


def _marker(plan: Plan, root: Path, stage: Stage, k: int, n: int) -> Path:
    return root / plan.state_dir / f"{stage.name}.k{k}of{n}.done"


def stage_done(plan: Plan, root: Path, stage: Stage, k: int, n: int) -> bool:
    m = _marker(plan, root, stage, k, n)
    if not m.exists():
        return False
    d = json.loads(m.read_text())
    if d["cmd"] != _fill(stage.cmd, k, n):
        return False
    return all((root / o).exists() and sha256_file(root / o) == h for o, h in d["outputs"].items())


def run_stages(plan: Plan, root: Path, k: int, n: int) -> list[dict[str, Any]]:
    """Run (or skip, if done) every stage; returns their records."""
    out = []
    for st in plan.stages:
        if stage_done(plan, root, st, k, n):
            out.append(json.loads(_marker(plan, root, st, k, n).read_text()) | {"skipped": True})
            continue
        t0 = time.time()
        cmd = _fill(st.cmd, k, n)
        subprocess.run(cmd, shell=True, cwd=root, check=True)
        rec = {
            "stage": st.name,
            "cmd": cmd,
            "seconds": round(time.time() - t0, 1),
            "outputs": {o: sha256_file(root / o) for o in (_fill(x, k, n) for x in st.outputs)},
        }
        m = _marker(plan, root, st, k, n)
        m.parent.mkdir(parents=True, exist_ok=True)
        m.write_text(json.dumps(rec, indent=1, sort_keys=True) + "\n")
        out.append(rec)
    return out


def push(plan: Plan, root: Path, k: int, n: int, records: list[dict[str, Any]], tries: int = 5) -> Path:
    """Commit the outputs and the DONE marker to the plan's branch; push with backoff (2, 4, 8, 16 s)."""
    done = root / plan.state_dir / f"DONE.k{k}of{n}.json"
    done.write_text(
        json.dumps({"plan": plan.name, "shard": [k, n], "stages": records}, indent=1, sort_keys=True) + "\n"
    )
    paths = [_fill(p, k, n) for p in plan.push] + [str(done.relative_to(root))]

    def git(*a: str) -> None:
        subprocess.run(["git", *a], cwd=root, check=True)

    git("checkout", "-B", plan.branch)
    git("add", "-f", *paths)
    git("commit", "-q", "-m", f"{plan.name}: shard {k} of {n} done")
    for i in range(tries):
        if subprocess.run(["git", "push", "-q", "-u", "origin", plan.branch], cwd=root).returncode == 0:
            return done
        time.sleep(2 ** (i + 1))
    raise RuntimeError(f"push to {plan.branch} failed {tries} times")


def main(argv: list[str]) -> int:
    path, k, n = Path(argv[0]), int(argv[1]), int(argv[2])
    plan, root = Plan.load(path), Path.cwd()
    bad = preflight(plan, root)
    if bad:
        print("PREFLIGHT FAILED", *bad, sep="\n  ", file=sys.stderr)
        return 2
    recs = run_stages(plan, root, k, n)
    done = push(plan, root, k, n, recs)
    print("DONE", done)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
