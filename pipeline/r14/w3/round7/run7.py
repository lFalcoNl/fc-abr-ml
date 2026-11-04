"""Round 7 runner (dev-train, EVEN positions only; simulator v2). NOT to be run before the go.
    nice -n 19 python3 -I run7.py play --stage 1|2 [--workers 3]   rows -> runs/<arm>_s<seed>.jsonl ({"split","i","m","m50"}; resumable)
stage 1: 6 comparators (seed 0 slot) + ML g0,h2,k3,n1,n2,k3_nodp seed 0 on the 300 windows (all + hard). stage 2: selected7.json variant, seeds 1-4.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import arms7  # noqa: E402
import sim7  # noqa: E402

RUNS = HERE / "runs"
_A: dict[str, Any] = {}


def _init() -> None:
    sim7.init()
    _A.update(arms7.by_id())


def _one(task: tuple[str, int, list[tuple[str, int]]]) -> dict[str, Any]:
    split, i, items = task
    w = sim7.C.window(split, i)
    return {"split": split, "i": i, "res": {f"{a}_s{s}": sim7.play(_A[a], s, w) for a, s in items}}


def done(p: Path) -> set:
    if not p.exists() or not p.read_text().strip():
        return set()
    return {(e["split"], e["i"]) for e in map(json.loads, p.read_text().splitlines()) if e.get("m")}


def play(items: list[tuple[str, int]], workers: int) -> None:
    from concurrent.futures import ProcessPoolExecutor
    RUNS.mkdir(exist_ok=True)
    smp = json.loads(sim7.C.SAMPLE.read_text())
    cells = list(dict.fromkeys((s, i) for st in ("all", "hard") for s, i in smp[st]))
    dn = {f"{a}_s{s}": done(RUNS / f"{a}_s{s}.jsonl") for a, s in items}
    tasks = [(s, i, [(a, sd) for a, sd in items if (s, i) not in dn[f"{a}_s{sd}"]]) for s, i in cells]
    tasks = [t for t in tasks if t[2]]
    print(f"[r7] {len(items)} arms, {len(tasks)} cells with work", flush=True)
    fhs = {k: (RUNS / f"{k}.jsonl").open("a") for k in dn}
    t0 = time.time()
    with ProcessPoolExecutor(workers, initializer=_init) as ex:
        for j, r in enumerate(ex.map(_one, tasks, chunksize=1)):
            for k, v in r["res"].items():
                fhs[k].write(json.dumps({"split": r["split"], "i": r["i"], **v}) + "\n")
                fhs[k].flush()
            if j % 10 == 0:
                print(f"[r7] {j + 1}/{len(tasks)} {time.time() - t0:.0f}s", flush=True)
    print("[r7] done", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["play"])
    ap.add_argument("--stage", type=int, default=1)
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args()
    if a.stage == 1:
        items = [(c, 0) for c in arms7.COMPARATORS] + [(v, 0) for v in ("g0", "h2", "k3", "n1", "n2", "k3_nodp")]
    else:
        sel = json.loads((HERE / "selected7.json").read_text())["id"]
        items = [(sel, s) for s in range(1, 5)]
    play(items, a.workers)
