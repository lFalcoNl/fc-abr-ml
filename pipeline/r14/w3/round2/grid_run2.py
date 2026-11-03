"""Round 2 Step B runner (dev-train only: even positions of round 1's devtrain_sample.json). NOT to be run before grid.json is logged.

    nice -n 19 python3 -I grid_run2.py play --stage 1|2 [--workers 3]    rows -> runs/<arm>.jsonl (resumable, keyed split:i)
    python3 -I grid_run2.py dry                                          builds every variant's seed-0 policy, no simulation
    python3 -I grid_run2.py gzip                                         gzip runs/*.jsonl and delete the raw files
Arms: <vid>_s<seed>. Comparator rows and g8 rows are reused (read by grid_analyze2.py from round1/runs and released_l14/rows).
stage 1: h1..h8 seed 0. stage 2: the selected variant (selected2.json) seeds 1..4.
"""
from __future__ import annotations

import argparse
import gzip
import json
import sys
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "round1"))
import r1common as C  # noqa: E402

RUNS = HERE / "runs"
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
    vid, seed = arm.rsplit("_s", 1)
    v = _S["g"][vid]
    spec = C.ml_specs(v["overrides"], seeds=(int(seed),))[f"ml_s{seed}"]
    spec["stall_price"] = spec["stall_price"] * v["price_scale"]
    assert json.dumps(spec, sort_keys=True) == json.dumps(v["specs"][f"ml_s{seed}"], sort_keys=True), f"{arm}: rebuilt spec differs from grid.json"
    p._S["pols"][arm] = (C.build_ml(spec, v["variant"]), None)


def _one(task: tuple[str, int, list[str]]) -> dict[str, Any]:
    split, i, arms = task
    w = C.window(split, i)
    out = {}
    for a in arms:
        policy(a)
        out[a] = _S["pilot"].play_window(a, w)
    return {"split": split, "i": i, "res": out}


def arms_for(stage: int) -> list[str]:
    if stage == 1:
        return [f"{v['id']}_s0" for v in grid()["variants"]]
    sel = json.loads((HERE / "selected2.json").read_text())["id"]
    return [f"{sel}_s{s}" for s in range(1, 5)]


def done_keys(p: Path) -> set[tuple[str, int]]:
    if not p.exists() or not p.read_text().strip():
        return set()
    return {(e["split"], e["i"]) for e in map(json.loads, p.read_text().splitlines()) if e.get("m")}


def play(stage: int, workers: int) -> None:
    from concurrent.futures import ProcessPoolExecutor
    RUNS.mkdir(exist_ok=True)
    smp = json.loads(C.SAMPLE.read_text())
    cells = [(s, i) for st in ("all", "hard") for s, i in smp[st]]
    arms = list(dict.fromkeys(arms_for(stage)))
    done = {a: done_keys(RUNS / f"{a}.jsonl") for a in arms}
    tasks = [(s, i, [a for a in arms if (s, i) not in done[a]]) for s, i in cells]
    tasks = [t for t in tasks if t[2]]
    print(f"[grid2] stage {stage}: {len(arms)} arms, {len(tasks)} cells with work", flush=True)
    fhs = {a: (RUNS / f"{a}.jsonl").open("a") for a in arms}
    t0 = time.time()
    with ProcessPoolExecutor(workers, initializer=_init) as ex:
        for j, r in enumerate(ex.map(_one, tasks, chunksize=1)):
            for a, v in r["res"].items():
                fhs[a].write(json.dumps({"split": r["split"], "i": r["i"], **v}) + "\n")
                fhs[a].flush()
            if j % 10 == 0:
                print(f"[grid2] {j + 1}/{len(tasks)} {time.time() - t0:.0f}s", flush=True)
    print("[grid2] done", flush=True)


def dry() -> None:
    _init()
    for v in grid()["variants"]:
        policy(f"{v['id']}_s0")
        print("built", v["id"], type(_S["pilot"]._S["pols"][f"{v['id']}_s0"][0]).__name__, "spec matches grid.json", flush=True)


def gz() -> None:
    for p in sorted(RUNS.glob("*.jsonl")):
        with p.open("rb") as f, gzip.open(str(p) + ".gz", "wb") as o:
            o.write(f.read())
        p.unlink()
        print("gzipped", p.name)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["play", "dry", "gzip"])
    ap.add_argument("--stage", type=int, default=1)
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args()
    {"play": lambda: play(a.stage, a.workers), "dry": dry, "gzip": gz}[a.cmd]()
