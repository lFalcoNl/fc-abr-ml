"""R14 T1 stage 3: simulator check (physics v5, r13.play_one) of the T1 candidate on rp9 (burned) vs the R13 pool,
5 seeds, claim13.sim_target; r11c and the pool rows are D3's committed rows (exp_comparator_hardening full,
rows_rp9.tgz: full_ml_s0..4 = r11c, pool_<c>), positions 500..2999 minus the windows of r10b_obs and r11c_pilot
(the offline data).  A parity check first replays r11c on a few windows and must match D3's rows exactly.

  cd /home/user/fc-abr/abr_v2 && nohup setsid nice -n 19 python3 -I .../t1_sim.py play --workers 3 &   (resumable)
  python3 -I .../t1_sim.py score
"""
from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
MAIN = Path("/home/user/fc-abr")
for p in (str(MAIN / "abr_v2" / "src"), str(MAIN / "pipeline")):
    if p not in sys.path:
        sys.path.insert(0, p)
import numpy as np  # noqa: E402

OUT = HERE / "results" / "sim"
D3 = HERE / "d3rows" / "rp9"
POOL = ("fugu", "bba", "mpc", "robustmpc", "bola", "pensieve_puffer")
SPEC = MAIN.parent / "fc-abr-ml" / "pipeline" / "p14_specs" / "cand_r14t1.json"
_S: dict[str, Any] = {}


def positions() -> list[int]:
    ex = set()
    for t in ("r10b_obs", "r11c_pilot"):
        ex |= set(json.loads((MAIN / "realplayer11" / "runs" / f"{t}.indices.json").read_text()))
    return [i for i in range(500, 3000) if i not in ex]


def cand_specs() -> dict[str, Any]:
    import cand13
    c = json.loads(SPEC.read_text())
    a = c["abandon11"]
    out = {}
    for k, v in cand13.specs("r11c").items():
        s = json.loads(json.dumps(v))
        s["abandon"] = ["learned11", [float(a["thr_scale"]), float(a["margin_s"]), float(a["fill"]),
                                      float(a["guard_s"]), float(a["min_k"]), float(a["steady_min_k"]),
                                      int(a["persist"])]]
        out[k] = s
    return out


def _init(items: list[tuple[str, Any]]) -> None:
    import logging

    import torch
    torch.set_num_threads(1)
    import r9
    import r13
    import specs13
    for n in list(logging.root.manager.loggerDict) + ["p1203Pq", "itu_p1203"]:
        if "p1203" in n.lower():
            logging.getLogger(n).setLevel(logging.ERROR)
    _S.update(pols={k: specs13.build(v) for k, v in items}, tcp=specs13.tcp_stats(), r13=r13, r9=r9)


def _one(i: int) -> dict[str, Any]:
    w = _S["r9"].windows("rp9", [i])[0]
    return {"i": i, "name": w.name, "m": {k: _S["r13"].play_one(p, w, _S["tcp"]) for k, p in _S["pols"].items()}}


def d3(lab: str) -> dict[int, Any]:
    return {e["i"]: e for e in (json.loads(x) for x in (D3 / f"{lab}.jsonl").read_text().splitlines() if x.strip())}


def parity(n: int = 4) -> None:
    import cand13
    ref = d3("full_ml_s0")
    pos = [i for i in positions() if i % 5 == 0][:n]
    _init([("ml_s0", cand13.specs("r11c")["ml_s0"])])
    worst = 0.0
    for i in pos:
        m = _one(i)["m"]["ml_s0"]
        worst = max(worst, max(abs(m[k] - ref[i]["m"][k]) for k in ("qoe_lin", "rebuffer_s", "p1203", "abandons")))
    print(f"[parity] r11c ml_s0 vs D3 rows on {pos}: max |diff| {worst:.2e}", flush=True)
    if worst > 1e-6:
        raise SystemExit("parity failed: this machine does not reproduce D3's r11c rows")


def play(workers: int) -> None:
    parity()
    pos = positions()
    specs = cand_specs()
    OUT.mkdir(parents=True, exist_ok=True)
    for k in range(5):
        lab = f"ml_s{k}"
        path = OUT / f"t1_{lab}.jsonl"
        done = {json.loads(x)["i"] for x in path.read_text().splitlines() if x.strip()} if path.exists() else set()
        todo = [i for i in pos if i not in done]
        if not todo:
            continue
        from concurrent.futures import ProcessPoolExecutor
        t0 = time.time()
        with ProcessPoolExecutor(workers, initializer=_init, initargs=([(lab, specs[lab])],)) as ex, \
                path.open("a") as fh:
            for n, r in enumerate(ex.map(_one, todo, chunksize=4)):
                fh.write(json.dumps({"i": r["i"], "name": r["name"], "m": r["m"][lab]}) + "\n")
                fh.flush()
                if n % 200 == 0:
                    print(f"[sim] {lab} {n + 1}/{len(todo)} {time.time() - t0:.0f}s", flush=True)
        print(f"[sim] {lab} done", flush=True)


def score() -> dict[str, Any]:
    import claim13
    pos = positions()
    labs_b = [f"full_ml_s{k}" for k in range(5)]
    labs_n = [f"t1_ml_s{k}" for k in range(5)]
    got = {lab: d3(lab) for lab in labs_b} | {f"pool_{c}": d3(f"pool_{c}") for c in POOL}
    for k in range(5):
        p = OUT / f"t1_ml_s{k}.jsonl"
        got[f"t1_ml_s{k}"] = {e["i"]: e for e in (json.loads(x) for x in p.read_text().splitlines() if x.strip())}
    miss = {lab: sum(i not in d for i in pos) for lab, d in got.items()}
    if any(miss.values()):
        raise SystemExit(f"missing rows: {miss}")
    rows = [{"name": got["pool_bba"][i]["name"], "m": {lab: got[lab][i]["m"] for lab in got}} for i in pos]
    comps = {f"pool_{c}": f"pool_{c}" for c in POOL}
    res = {arm: claim13.sim_target(rows, labs, comps, claim13.SEED_DECIDE)
           for arm, labs in (("r11c", labs_b), ("t1", labs_n))}
    lost, gained, rows_out = [], [], []
    ub, un = res["r11c"]["units"], res["t1"]["units"]
    for u in ub:
        for c in ub[u]["comparators"]:
            for m, v in ub[u]["comparators"][c]["tests"].items():
                w = un[u]["comparators"][c]["tests"][m]
                if v["pass"] and not w["pass"]:
                    lost.append((u, c, m, v["diff"], w["diff"], w["p"]))
                if w["pass"] and not v["pass"]:
                    gained.append((u, c, m, v["diff"], w["diff"], w["p"]))
                if u == "mean":
                    rows_out.append((c, m, round(v["diff"], 5), round(v["p"], 4), round(w["diff"], 5), round(w["p"], 4)))
    means = {arm: {m: float(np.mean([np.mean([r["m"][lab][m] for lab in labs]) for r in rows]))
                   for m in ("qoe_lin", "rebuffer_s", "stall_count", "stalled", "bitrate_mbps", "p1203", "abandons")}
             for arm, labs in (("r11c", labs_b), ("t1", labs_n))}
    lost_mean = [x for x in lost if x[0] == "mean"]
    out = {"n_windows": len(rows), "passed": {a: (r["passed"], r["of"]) for a, r in res.items()},
           "lost_any_unit": lost, "gained_any_unit": gained, "lost_mean_unit": lost_mean,
           "crit3_pass": not lost_mean, "means_5seed": means, "mean_unit_tests (comp, metric, r11c diff, p, t1 diff, p)":
               rows_out}
    (HERE / "results" / "sim_score.json").write_text(json.dumps(out, indent=1, default=str))
    print(json.dumps({k: out[k] for k in ("n_windows", "passed", "lost_mean_unit", "crit3_pass", "means_5seed")},
                     indent=1, default=str))
    return out


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "play":
        play(int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else 3)
    elif cmd == "parity":
        parity()
    else:
        score()
