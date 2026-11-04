"""R14 W3 ladder14 pilot: r11c (5 seeds, unchanged nets) and the dev comparators on the real-media ladder, physics v5, rp9 windows.

    nice -n 19 python3 -I pilot.py play [--workers 3] [--n 200] [--arms a,b,...]     # resumable; rows in pilot/<arm>.jsonl
    python3 -I pilot.py smoke                                                         # 3 windows, timings
    python3 -I pilot.py summary                                                       # pilot/SUMMARY.md + summary.json

Rows: {"i", "name", "m": metrics14(session), "m50": metrics14(session, 50)}  (m50 = first 50 segments, the ~100-s session).
Arms: ml_s0..ml_s4 (cand13.specs('r11c')), dashjs_throughput, dashjs_bola (dashjs.py, with dash.js AbandonRequestsRule port),
robustmpc_vq (PROXY: Puffer's released RobustMPC with VMAF-derived 'SSIM', see ladder14.GAP_SSIM; descriptive only).
Fugu is NOT run (its SSIM input is undefined on this media).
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
import ladder14 as L  # noqa: E402

L.paths()
OUT = HERE / "pilot"
ML_ARMS = [f"ml_s{k}" for k in range(5)]
CMP_ARMS = ["dashjs_throughput", "dashjs_bola", "robustmpc_vq"]
ALL_ARMS = ML_ARMS + CMP_ARMS
VQ_DB_PER_VMAF = 0.2          # PROXY: ssim_db = 0.2 x VMAF (VMAF 100 -> 20 dB); ssim index = 1 - 10^(-db/10)
_S: dict[str, Any] = {}


def vq_tables() -> tuple[list[list[float]], list[list[int]]]:
    ssim = [[1.0 - 10.0 ** (-(VQ_DB_PER_VMAF * v) / 10.0) for v in row] for row in L.VMAF]
    res = [[int(x) for x in s.split("x")] for s in L.RESOLUTION]
    return ssim, res


def build(arm: str) -> tuple[Any, Any]:
    """(policy, fetch rule override or None)."""
    from abr.config import Config
    lad = Config().ladder
    if arm.startswith("ml_s"):
        import cand13
        import specs13
        return specs13.build(cand13.specs("r11c")[arm]), None
    if arm == "dashjs_throughput":
        import dashjs
        return dashjs.DashThroughput(lad).with_abandon(), None
    if arm == "dashjs_bola":
        import dashjs
        return dashjs.DashBola(lad).with_abandon(), None
    if arm == "robustmpc_vq":
        import released14 as rel
        rel.verify_vendor()
        c = rel.table()["comparators"]["robustmpc"]
        ssim, res = vq_tables()
        return rel.PufferArm("robustmpc_vq", c["abr_name"], dict(c["abr_config"]), lad, ssim, res), rel.fetch_none
    raise ValueError(arm)


def _init() -> None:
    import torch
    torch.set_num_threads(1)
    L.install()
    import r13  # noqa: F401  (registers the rp9 split via r11)
    import r9
    import specs13
    _S.update(r9=r9, tcp=specs13.tcp_stats(), pols={})


def _pol(arm: str) -> tuple[Any, Any]:
    if arm not in _S["pols"]:
        _S["pols"][arm] = build(arm)
    return _S["pols"][arm]


def play_window(arm: str, w: Any) -> dict[str, Any]:
    from p4 import sim_config
    from real_metrics import metrics14

    from abr.config import Config
    from abr.eval import abandon
    from abr.eval.abandon9 import use
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    pol, rule = _pol(arm)
    if arm == "robustmpc_vq":
        import released14 as rel
        rel.bind_sim(pol, w, _S["tcp"])
    base = getattr(pol, "fetch_rule", None) or rule or abandon.fetch_a1
    with use(penalized(base, 0.5)):
        s = simulate(pol, w, Config().ladder, sim_config(True))
    return {"m": metrics14(s), "m50": metrics14(s, 50)}


def _one(task: tuple[int, list[str]]) -> dict[str, Any]:
    i, arms = task
    w = _S["r9"].windows("rp9", [i])[0]
    out, secs = {}, {}
    for a in arms:
        t0 = time.perf_counter()
        out[a] = play_window(a, w)
        secs[a] = time.perf_counter() - t0
    return {"i": i, "name": w.name, "res": out, "secs": secs}


def done_set(path: Path) -> set[int]:
    return {json.loads(x)["i"] for x in path.read_text().splitlines() if x.strip()} if path.exists() else set()


def play(workers: int, n: int, arms: list[str]) -> None:
    from concurrent.futures import ProcessPoolExecutor
    OUT.mkdir(parents=True, exist_ok=True)
    pos = L.pilot_positions(n)
    done = {a: done_set(OUT / f"{a}.jsonl") for a in arms}
    tasks = [(i, [a for a in arms if i not in done[a]]) for i in pos]
    tasks = [t for t in tasks if t[1]]
    print(f"[pilot] {len(pos)} windows, {len(tasks)} with work, arms {arms}", flush=True)
    t0 = time.time()
    fhs = {a: (OUT / f"{a}.jsonl").open("a") for a in arms}
    with ProcessPoolExecutor(workers, initializer=_init) as ex:
        for j, r in enumerate(ex.map(_one, tasks, chunksize=2)):
            for a, v in r["res"].items():
                fhs[a].write(json.dumps({"i": r["i"], "name": r["name"], **v}) + "\n")
                fhs[a].flush()
            if j % 10 == 0:
                print(f"[pilot] {j + 1}/{len(tasks)} {time.time() - t0:.0f}s secs/arm {({a: round(s, 2) for a, s in r['secs'].items()})}",
                      flush=True)
    print("[pilot] done", flush=True)


def smoke() -> None:
    _init()
    pos = L.pilot_positions(3)
    for i in pos:
        r = _one((i, ALL_ARMS))
        for a in ALL_ARMS:
            m = r["res"][a]["m"]
            print(i, a, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in m.items()
                         if k in ("yin_qoe", "rebuffer_ratio", "vmaf_mean", "stall_count", "startup_s", "bitrate_kbps", "switches",
                                  "abandons", "p1203")}, f"{r['secs'][a]:.2f}s", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["play", "smoke", "summary"])
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--n", type=int, default=200)
    ap.add_argument("--arms", default=",".join(ALL_ARMS))
    a = ap.parse_args()
    if a.cmd == "play":
        play(a.workers, a.n, a.arms.split(","))
    elif a.cmd == "smoke":
        smoke()
    else:
        import summarize
        summarize.main()
