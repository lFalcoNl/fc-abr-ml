"""Step B runner (dev-train only: even positions of devtrain_sample.json). NOT to be run before the grid is logged (grid.json).

    nice -n 19 python3 -I grid_run.py play --stage 1|2 [--workers 3]     rows -> runs/<arm>.jsonl (resumable, keyed split:i)
    python3 -I grid_run.py dry                                           builds every policy of grid.json, no simulation
Arms: <vid>_s<seed> (ML variants of grid.json), dashjs_throughput, dashjs_bola, robustmpc_vq (descriptive).
stage 1: every variant, seed 0, + comparators. stage 2: the selected variant and g0, seeds 1..4.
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
import r1common as C  # noqa: E402

RUNS = HERE / "runs"
CMP = ["dashjs_throughput", "dashjs_bola", "robustmpc_vq"]
_S: dict[str, Any] = {}


def grid() -> dict[str, Any]:
    return json.loads((HERE / "grid.json").read_text())


def _init() -> None:
    C.init()
    import pilot
    pilot._S.update(r9=C._W["r9"], tcp=C._W["tcp"], pols={})
    _S["pilot"] = pilot
    _S["g"] = {v["id"]: v for v in grid()["variants"]}


def policy(arm: str) -> None:
    p = _S["pilot"]
    if arm in p._S["pols"]:
        return
    if arm in CMP:
        p._S["pols"][arm] = p.build(arm)
        return
    vid, seed = arm.rsplit("_s", 1)
    v = _S["g"][vid]
    spec = C.ml_specs(v["overrides"], seeds=(int(seed),))[f"ml_s{seed}"]
    if "price_scale" in v:
        spec["stall_price"] = spec["stall_price"] * v["price_scale"]
    p._S["pols"][arm] = (C.build_ml(spec, v.get("variant")), None)


def _one(task: tuple[str, int, list[str]]) -> dict[str, Any]:
    split, i, arms = task
    w = C.window(split, i)
    out = {}
    for a in arms:
        policy(a)
        out[a] = _S["pilot"].play_window(a, w)
    return {"split": split, "i": i, "res": out}


def arms_for(stage: int) -> list[str]:
    g = grid()
    if stage == 1:
        return [f"{v['id']}_s0" for v in g["variants"]] + CMP
    sel = json.loads((HERE / "selected.json").read_text())["id"]
    return [f"{v}_s{s}" for v in ("g0", sel) if v != "g0" or True for s in range(1, 5)]


def play(stage: int, workers: int) -> None:
    from concurrent.futures import ProcessPoolExecutor
    RUNS.mkdir(exist_ok=True)
    smp = json.loads(C.SAMPLE.read_text())
    cells = [(s, i, st) for st in ("all", "hard") for s, i in smp[st]]
    arms = list(dict.fromkeys(arms_for(stage)))
    done = {a: set() for a in arms}
    for a in arms:
        p = RUNS / f"{a}.jsonl"
        if p.exists():
            done[a] = {(e["split"], e["i"]) for e in map(json.loads, p.read_text().splitlines() if p.read_text().strip() else [])}
    tasks = [(s, i, [a for a in arms if (s, i) not in done[a]]) for s, i, _ in cells]
    tasks = [t for t in tasks if t[2]]
    print(f"[grid] stage {stage}: {len(arms)} arms, {len(tasks)} cells with work", flush=True)
    fhs = {a: (RUNS / f"{a}.jsonl").open("a") for a in arms}
    t0 = time.time()
    with ProcessPoolExecutor(workers, initializer=_init) as ex:
        for j, r in enumerate(ex.map(_one, tasks, chunksize=1)):
            for a, v in r["res"].items():
                fhs[a].write(json.dumps({"split": r["split"], "i": r["i"], **v}) + "\n")
                fhs[a].flush()
            if j % 10 == 0:
                print(f"[grid] {j + 1}/{len(tasks)} {time.time() - t0:.0f}s", flush=True)
    print("[grid] done", flush=True)


def dry() -> None:
    _init()
    for v in grid()["variants"]:
        policy(f"{v['id']}_s0")
        print("built", v["id"], type(_S["pilot"]._S["pols"][f"{v['id']}_s0"][0]).__name__)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["play", "dry"])
    ap.add_argument("--stage", type=int, default=1)
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args()
    play(a.stage, a.workers) if a.cmd == "play" else dry()
