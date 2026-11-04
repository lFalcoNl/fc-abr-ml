"""Round 3 runner (dev-train only). NOT to be run before grid_v2.json is logged, except `check` (cheap lever check, hard windows, seed 0).

    nice -n 19 python3 -I grid_run3.py check --ids k1 k2 k4 [--workers 3]   -> check/<id>_s0.jsonl (150 hard windows)
    nice -n 19 python3 -I grid_run3.py play --stage 1|2 [--workers 3]       -> runs/<arm>.jsonl (resumable)
    python3 -I grid_run3.py dry | gzip
stage 1: all variants of grid_v2.json, seed 0. stage 2: the selected variant (selected4.json) seeds 1..4. k3 rows reused from round3/runs.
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
sys.path.insert(0, str(HERE))
import r4common as R  # noqa: E402

C = R.C
RUNS, CHK = HERE / "runs", HERE / "check"
_S: dict[str, Any] = {}


def grid() -> dict[str, Any]:
    return json.loads((HERE / "grid_v2.json").read_text())


def defs() -> list[dict[str, Any]]:
    import build_grid4
    if "check" in sys.argv or not (HERE / "grid_v2.json").exists():
        return build_grid4.build()                       # all definitions (levers + checks), no grid file needed
    return json.loads((HERE / "grid_v2.json").read_text())["variants"]


def _init() -> None:
    C.init()
    import pilot
    pilot._S.update(r9=C._W["r9"], tcp=C._W["tcp"], pols={})
    _S["pilot"] = pilot
    _S["g"] = {v["id"]: v for v in defs()}


def policy(arm: str) -> None:
    p = _S["pilot"]
    if arm in p._S["pols"]:
        return
    vid, seed = arm.rsplit("_s", 1)
    v = _S["g"][vid]
    spec = C.ml_specs(v["overrides"], seeds=(int(seed),))[f"ml_s{seed}"]
    spec["stall_price"] = spec["stall_price"] * v["price_scale"]
    assert json.dumps(spec, sort_keys=True) == json.dumps(v["specs"][f"ml_s{seed}"], sort_keys=True), arm
    p._S["pols"][arm] = (R.build_ml(spec, v["variant"]), None)


def _one(task: tuple[str, int, list[str]]) -> dict[str, Any]:
    split, i, arms = task
    w = C.window(split, i)
    out = {}
    for a in arms:
        policy(a)
        out[a] = _S["pilot"].play_window(a, w)
    return {"split": split, "i": i, "res": out}


def done_keys(p: Path) -> set[tuple[str, int]]:
    if not p.exists() or not p.read_text().strip():
        return set()
    return {(e["split"], e["i"]) for e in map(json.loads, p.read_text().splitlines()) if e.get("m")}


def run(arms: list[str], strata: tuple[str, ...], out: Path, workers: int) -> None:
    from concurrent.futures import ProcessPoolExecutor
    out.mkdir(exist_ok=True)
    smp = json.loads(C.SAMPLE.read_text())
    cells = [(s, i) for st in strata for s, i in smp[st]]
    done = {a: done_keys(out / f"{a}.jsonl") for a in arms}
    tasks = [(s, i, [a for a in arms if (s, i) not in done[a]]) for s, i in cells]
    tasks = [t for t in tasks if t[2]]
    print(f"[grid4] {len(arms)} arms, {len(tasks)} cells with work", flush=True)
    fhs = {a: (out / f"{a}.jsonl").open("a") for a in arms}
    t0 = time.time()
    with ProcessPoolExecutor(workers, initializer=_init) as ex:
        for j, r in enumerate(ex.map(_one, tasks, chunksize=1)):
            for a, v in r["res"].items():
                fhs[a].write(json.dumps({"split": r["split"], "i": r["i"], **v}) + "\n")
                fhs[a].flush()
            if j % 10 == 0:
                print(f"[grid4] {j + 1}/{len(tasks)} {time.time() - t0:.0f}s", flush=True)
    print("[grid4] done", flush=True)


def dry() -> None:
    _init()
    for v in defs():
        policy(f"{v['id']}_s0")
        print("built", v["id"], flush=True)


def gz() -> None:
    for d in (RUNS, CHK):
        for p in sorted(d.glob("*.jsonl")):
            with p.open("rb") as f, gzip.open(str(p) + ".gz", "wb") as o:
                o.write(f.read())
            p.unlink()
            print("gzipped", p.name)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["play", "check", "dry", "gzip"])
    ap.add_argument("--stage", type=int, default=1)
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--both", action="store_true")
    ap.add_argument("--ids", nargs="*", default=[])
    a = ap.parse_args()
    if a.cmd == "check":
        run([f"{i}_s0" for i in a.ids], ("all", "hard") if a.both else ("hard",), CHK, a.workers)
    elif a.cmd == "play":
        arms = [f"{v['id']}_s0" for v in defs()] if a.stage == 1 else [f"{json.loads((HERE / 'selected4.json').read_text())['id']}_s{s}" for s in range(1, 5)]
        run(arms, ("all", "hard"), RUNS, a.workers)
    else:
        {"dry": dry, "gzip": gz}[a.cmd]()
