#!/usr/bin/env python3
"""PREREG3 development tools (Puffer train/dev only; never the test split).

    cd abr_v2 && python ../pipeline/p3.py tune                                # baselines on Puffer dev
    cd abr_v2 && python ../pipeline/p3.py score <candidate.json> <tag> [prev_rows.json]
    cd abr_v2 && python ../pipeline/p3.py gate <rows.json> [prev_rows.json]

Rows: one per window {"name", "scenario", "m": {policy: metrics14}} with every baseline and ml_s0..ml_s4.
Outputs under pipeline/dev_runs/p3/<tag>/.
"""
from __future__ import annotations

import json
import os
import sys
from itertools import product
from pathlib import Path
from typing import Any

import numpy as np

from common import BASELINE_GRIDS, BASELINES, N_SEEDS, PIPE, assign_scenarios, baseline_roster, bh, \
    clustered_bootstrap, load_json, recording_of, verify_candidate
from metrics3 import DIRECTION, WIN_METRICS, metrics14

OUT = PIPE / "dev_runs" / "p3"
_S: dict = {}


def _init(pols_spec: dict, wins: list) -> None:
    import torch
    torch.set_num_threads(1)
    _S["spec"], _S["wins"], _S["pols"] = pols_spec, wins, None


def _pols() -> dict:
    if _S["pols"] is None:
        import scripts_real10_v4 as V4
        sp = _S["spec"]
        if sp["kind"] == "tune":
            pols = {}
            for b, grid in BASELINE_GRIDS.items():
                keys = list(grid)
                for vals in product(*(grid[k] for k in keys)) if keys else [()]:
                    pt = dict(zip(keys, vals))
                    pols[f"{b}|{json.dumps(pt, sort_keys=True)}"] = baseline_roster({b: pt} if pt else None)[b]
        else:
            pols = dict(baseline_roster(sp["params"]))
            for i, s in enumerate(sp["seeds"]):
                pols[f"ml_s{i}"] = V4.policy(f"ml_s{i}", s["spec"])
        _S["pols"] = pols
    return _S["pols"]


def _one(i: int) -> dict:
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    cfg = Config()
    w = _S["wins"][i]
    m = {k: metrics14(simulate(p, w, cfg.ladder, SimConfig(policy=cfg.policy))) for k, p in _pols().items()}
    if _S["spec"]["kind"] == "tune":
        m = {k: {"qoe_lin": v["qoe_lin"]} for k, v in m.items()}
    return {"name": w.name, "m": m}


def run(wins: list, spec: dict, part: Path, chunk: int = 100) -> list[dict]:
    """Score every window, resumable: finished chunks are appended to `part` (keyed by window position)."""
    from concurrent.futures import ProcessPoolExecutor
    workers = int(os.environ.get("WORKERS", str(os.cpu_count() or 2)))
    done: dict = {}
    if part.exists():
        for line in part.read_text().splitlines():
            if line.strip():
                e = json.loads(line)
                assert wins[e["i"]].name == e["row"]["name"]
                done[e["i"]] = e["row"]
    todo = [i for i in range(len(wins)) if i not in done]
    with part.open("a") as fh:
        for k in range(0, len(todo), chunk):
            idx = todo[k:k + chunk]
            with ProcessPoolExecutor(workers, initializer=_init, initargs=(spec, [wins[i] for i in idx])) as ex:
                for i, r in zip(idx, ex.map(_one, range(len(idx)), chunksize=1)):
                    fh.write(json.dumps({"i": i, "row": r}) + "\n")
                    done[i] = r
            fh.flush()
            print(f"[p3] {len(done)}/{len(wins)}", flush=True)
    return [done[i] for i in range(len(wins))]


def gate3(rows: list[dict], alpha: float, seed: int = 0) -> dict[str, Any]:
    """PREREG3 section 3: 13 significant wins (BH) and startup non-inferior, vs the single best baseline."""
    clusters = [recording_of(r["name"]) for r in rows]
    means = {b: float(np.mean([r["m"][b]["qoe_lin"] for r in rows])) for b in BASELINES}
    best = max(means, key=lambda b: means[b])

    def arr(pol: str, key: str) -> np.ndarray:
        if pol == "ml":
            return np.array([np.mean([r["m"][f"ml_s{i}"][key] for i in range(N_SEEDS)]) for r in rows])
        return np.array([r["m"][pol][key] for r in rows])

    tests, pv = {}, []
    for k, key in enumerate(WIN_METRICS):
        good = DIRECTION[key] * (arr("ml", key) - arr(best, key))
        t = clustered_bootstrap(good, clusters, 0.0, 2 * alpha, seed + 1 + k)
        pv.append(t.p_sup)
        tests[key] = {"ml": round(float(arr("ml", key).mean()), 4), "best": round(float(arr(best, key).mean()), 4),
                      "good_diff": round(t.mean_diff, 4), "ci": [round(t.ci_low, 4), round(t.ci_high, 4)],
                      "p": round(t.p_sup, 5)}
    for key, a in zip(WIN_METRICS, bh(pv)):
        tests[key]["p_bh"] = round(a, 5)
        tests[key]["pass"] = bool(tests[key]["good_diff"] > 0 and a < alpha)
    bs = arr(best, "startup_s")
    margin = max(0.1 * float(bs.mean()), 0.25)
    t = clustered_bootstrap(-(arr("ml", "startup_s") - bs), clusters, margin, 2 * alpha, seed + 99)
    tests["startup_s"] = {"ml": round(float(arr("ml", "startup_s").mean()), 4), "best": round(float(bs.mean()), 4),
                          "good_diff": round(t.mean_diff, 4), "margin": round(margin, 4), "p_ni": round(t.p_ni, 5),
                          "pass": bool(t.mean_diff > -margin and t.p_ni < alpha)}
    wins = sum(tests[k]["pass"] for k in WIN_METRICS)
    scen = {}
    for s in sorted({r["scenario"] for r in rows}, key=lambda x: int(x[1:])):
        sel = [i for i, r in enumerate(rows) if r["scenario"] == s]
        scen[s] = {key: round(float(np.mean(DIRECTION[key] * (arr("ml", key)[sel] - arr(best, key)[sel]))), 4)
                   for key in DIRECTION}
    return {"alpha": alpha, "best_baseline": best, "baseline_qoe_lin": {b: round(v, 4) for b, v in means.items()},
            "n_windows": len(rows), "n_recordings": len(set(clusters)), "tests": tests,
            "metrics_won": f"{wins}/{len(WIN_METRICS)}", "startup_ni": tests["startup_s"]["pass"],
            "PASS": bool(wins == len(WIN_METRICS) and tests["startup_s"]["pass"]),
            "secondary_scenario_mean_good_diff": scen}


def vs_previous(rows: list[dict], prev: list[dict], seed: int = 0) -> dict:
    a = {r["name"]: np.mean([r["m"][f"ml_s{i}"]["qoe_lin"] for i in range(N_SEEDS)]) for r in rows}
    b = {r["name"]: np.mean([r["m"][f"ml_s{i}"]["qoe_lin"] for i in range(N_SEEDS)]) for r in prev}
    names = [r["name"] for r in rows if r["name"] in b]
    t = clustered_bootstrap(np.array([a[n] - b[n] for n in names]), [recording_of(n) for n in names], 0.0, 0.1, seed + 7)
    return {"mean_diff": round(t.mean_diff, 4), "ci": [round(t.ci_low, 4), round(t.ci_high, 4)],
            "p_sup": round(t.p_sup, 5), "beats_previous": bool(t.mean_diff > 0 and t.p_sup < 0.05)}


def _dev() -> list:
    from puffer import load
    return load("dev")


def main() -> None:
    a = sys.argv[1:]
    if a[:1] == ["tune"]:
        wins = _dev()
        out = OUT / "tune"
        out.mkdir(parents=True, exist_ok=True)
        rows = run(wins, {"kind": "tune"}, out / "partial.jsonl")
        keys = rows[0]["m"].keys()
        means = {k: float(np.mean([r["m"][k]["qoe_lin"] for r in rows])) for k in keys}
        best: dict = {}
        for k, m in sorted(means.items()):
            b, pt = k.split("|", 1)
            if b not in best or m > best[b][1] + 1e-12:
                best[b] = (json.loads(pt), m)
        res = {"n_dev_windows": len(wins), "dev_mean_qoe_lin": {k: round(v, 4) for k, v in means.items()},
               "baseline_params": {b: p for b, (p, _) in best.items() if p}}
        (out / "baseline_params.json").write_text(json.dumps(res, indent=1))
        (out / "partial.jsonl").unlink()
        print(json.dumps(res["baseline_params"], indent=1))
        return
    if a[:1] == ["score"] and len(a) >= 3:
        cand = load_json(a[1])
        verify_candidate(cand)
        params = load_json(OUT / "tune" / "baseline_params.json")["baseline_params"]
        wins = _dev()
        scen = assign_scenarios(wins)
        out = OUT / a[2]
        out.mkdir(parents=True, exist_ok=True)
        rows = run(wins, {"kind": "score", "params": params, "seeds": cand["seeds"]}, out / "partial.jsonl")
        for r in rows:
            r["scenario"] = scen[r["name"]]["scenario"]
        (out / "rows.json").write_text(json.dumps({"candidate": cand, "baseline_params": params, "rows": rows}))
        (out / "partial.jsonl").unlink()
        path, prev = out / "rows.json", (a[3] if len(a) > 3 else None)
    elif a[:1] == ["gate"] and len(a) >= 2:
        path, prev = Path(a[1]), (a[2] if len(a) > 2 else None)
    else:
        raise SystemExit(__doc__)
    rows = load_json(path)["rows"]
    g = gate3(rows, 0.05)
    if prev:
        g["vs_previous_best"] = vs_previous(rows, load_json(prev)["rows"])
    path.parent.joinpath("gate.json").write_text(json.dumps(g, indent=1))
    print(json.dumps({k: v for k, v in g.items() if k != "secondary_scenario_mean_good_diff"}, indent=1))


if __name__ == "__main__":
    main()
