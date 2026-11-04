"""Round 5 runner (dev-train only; even positions). Resumable.
    (stage 1/2 for the grid: add "play" before running; not implemented until the go: grid.json variants r1-r6 are in defs())
    nice -n 19 python3 -I run5.py check --ids p1 p2 ... [--workers 3]   -> check/<id>_s0.jsonl (150 hard + 150 all windows)
    python3 -I run5.py dry     python3 -I run5.py gzip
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
sys.path.insert(0, str(HERE.parent / "round4"))
import r5common as R  # noqa: E402

C = R.C
CHK = HERE / "check"
_S: dict[str, Any] = {}


def defs() -> list[dict[str, Any]]:
    import build_grid5
    return build_grid5.build() + build_grid5.build(defs=build_grid5.GRID_DEFS)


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
    spec = v["specs"][f"ml_s{seed}"]
    p._S["pols"][arm] = (R.build_ml(spec, v["variant"]), None)


def _one(task):
    split, i, arms = task
    w = C.window(split, i)
    out = {}
    for a in arms:
        policy(a)
        out[a] = _S["pilot"].play_window(a, w)
    return {"split": split, "i": i, "res": out}


def done_keys(p: Path) -> set:
    if not p.exists() or not p.read_text().strip():
        return set()
    return {(e["split"], e["i"]) for e in map(json.loads, p.read_text().splitlines()) if e.get("m")}


def run(arms, strata, out: Path, workers: int) -> None:
    from concurrent.futures import ProcessPoolExecutor
    out.mkdir(exist_ok=True)
    smp = json.loads(C.SAMPLE.read_text())
    cells = [(s, i) for st in strata for s, i in smp[st]]
    done = {a: done_keys(out / f"{a}.jsonl") for a in arms}
    tasks = [(s, i, [a for a in arms if (s, i) not in done[a]]) for s, i in cells]
    tasks = [t for t in tasks if t[2]]
    print(f"[r5] {len(arms)} arms, {len(tasks)} cells with work", flush=True)
    fhs = {a: (out / f"{a}.jsonl").open("a") for a in arms}
    t0 = time.time()
    with ProcessPoolExecutor(workers, initializer=_init) as ex:
        for j, r in enumerate(ex.map(_one, tasks, chunksize=1)):
            for a, v in r["res"].items():
                fhs[a].write(json.dumps({"split": r["split"], "i": r["i"], **v}) + "\n")
                fhs[a].flush()
            if j % 10 == 0:
                print(f"[r5] {j + 1}/{len(tasks)} {time.time() - t0:.0f}s", flush=True)
    print("[r5] done", flush=True)


def dry() -> None:
    _init()
    for v in defs():
        policy(f"{v['id']}_s0")
        print("built", v["id"], flush=True)


def gz() -> None:
    for p in sorted(CHK.glob("*.jsonl")):
        with p.open("rb") as f, gzip.open(str(p) + ".gz", "wb") as o:
            o.write(f.read())
        p.unlink()
        print("gzipped", p.name)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["check", "dry", "gzip"])
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--ids", nargs="*", default=[])
    a = ap.parse_args()
    if a.cmd == "check":
        run([f"{i}_s0" for i in a.ids], ("all", "hard"), CHK, a.workers)
    else:
        {"dry": dry, "gzip": gz}[a.cmd]()
