#!/usr/bin/env python3
"""Dev-side evaluation of the research loop (train and dev data only; never a test window).

    python pipeline/dev_eval.py score <candidate.json> <tag> [prev_best_rows.json]   # run baselines + the candidate's seeds on dev
    python pipeline/dev_eval.py gate <rows.json> [prev_best_rows.json]
    python pipeline/dev_eval.py tune-baselines                                        # dev grid search, every baseline

tune-baselines scores every point of each baseline's pre-registered grid (common.BASELINE_GRIDS, full
product) on the dev pool and writes pipeline/dev_runs/tune/baseline_params.json: per baseline, the point
with the highest dev pool mean QoE. A candidate copies that dict into "baseline_params" before its look.

Dev scenarios use the SAME bandwidth-only band rule as the test (common.assign_scenarios) over the dev
pool. The dev gate is the section 1 criterion at ALPHA_DEV, plus "beats the previous best candidate on
dev" (pool mean of the seeds' mean QoE, clustered bootstrap, one-sided). Rows and a diagnosis by
environment and by scenario are written to pipeline/dev_runs/<tag>/.
"""
from __future__ import annotations

import json
import os
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from common import (ALPHA_DEV, N_SEEDS, PIPE, assign_scenarios, clustered_bootstrap, gate, load_json, recording_of,
                    score_windows, verify_candidate)


def dev_windows() -> list:
    """Dev windows from the raw data (v4 development pool + eb0711a pool), minus any train digest."""
    import scripts_real10_v4 as V4
    from abr.data.real_traces import recording_digest
    from scripts_score_gps_scenarios import _traces
    from common import ABR
    names = set(load_json(PIPE / "SPLITS.json")["dev"]["windows"])
    suite, _, _ = V4.dev_pool()
    pool = {w.name: w for _, w in suite}
    pool.update(_traces(ABR.parent))
    wins = [pool[n] for n in sorted(names) if n in pool]
    missing = sorted(names - set(pool))
    scen, splits = V4.V2.V1.load_split()
    train_d = set()
    for s in scen:
        for t in splits[s["key"]]["train"]:
            train_d.add(recording_digest(t))
    keep = [w for w in wins if recording_digest(w) not in train_d]
    print(f"dev windows: {len(keep)} used, {len(wins) - len(keep)} excluded (train digest), {len(missing)} not loaded")
    return keep


def env_of(name: str) -> str:
    p = name.split("/")
    return f"{p[0]}:{p[1].lower()}" if len(p) > 2 else p[0]


def diagnose(rows: list[dict], g: dict) -> str:
    """Where the seeds' mean loses to the best baseline on dev: by environment and by scenario, ranked by
    QoE lost (sum over windows)."""
    best = g["best_baseline"]
    lost = defaultdict(list)
    for r in rows:
        d = np.mean([r["q"][f"ml_s{i}"] for i in range(N_SEEDS)]) - r["q"][best]
        lost[("env", env_of(r["name"]))].append(d)
        lost[("scenario", r["scenario"])].append(d)
    lines = [f"| kind | group | windows | mean ML - {best} | QoE lost (sum of negatives) |", "|---|---|---|---|---|"]
    for (k, grp), v in sorted(lost.items(), key=lambda kv: sum(min(0, x) for x in kv[1])):
        lines.append(f"| {k} | {grp} | {len(v)} | {np.mean(v):+.3f} | {sum(min(0, x) for x in v):.2f} |")
    return "\n".join(lines)


def vs_previous(rows: list[dict], prev: list[dict]) -> dict:
    pm = {r["name"]: np.mean([r["q"][f"ml_s{i}"] for i in range(N_SEEDS)]) for r in prev}
    common = [r for r in rows if r["name"] in pm]
    d = np.array([np.mean([r["q"][f"ml_s{i}"] for i in range(N_SEEDS)]) - pm[r["name"]] for r in common])
    t = clustered_bootstrap(d, [recording_of(r["name"]) for r in common], 0.0, 2 * ALPHA_DEV, 7)
    return {"mean_diff": round(t.mean_diff, 4), "ci": [round(t.ci_low, 4), round(t.ci_high, 4)],
            "p_sup": round(t.p_sup, 5), "beats_previous": bool(t.mean_diff > 0 and t.p_sup < ALPHA_DEV)}


_T: dict = {}


def _tune_init(wins: list) -> None:
    import torch
    from itertools import product
    from common import BASELINE_GRIDS, baseline_roster
    torch.set_num_threads(1)
    pols = {}
    for b, grid in BASELINE_GRIDS.items():
        keys = list(grid)
        for vals in product(*(grid[k] for k in keys)) if keys else [()]:
            point = dict(zip(keys, vals))
            pols[(b, json.dumps(point, sort_keys=True))] = baseline_roster({b: point} if point else None)[b]
    _T["pols"], _T["wins"] = pols, wins


def _tune_one(i: int) -> dict:
    from abr.config import Config
    from abr.eval.simulator import SimConfig, simulate
    from common import qoe_of
    cfg = Config()
    w = _T["wins"][i]
    return {f"{b}|{pt}": qoe_of(simulate(pol, w, cfg.ladder, SimConfig(policy=cfg.policy)))
            for (b, pt), pol in _T["pols"].items()}


def tune_baselines() -> dict:
    from concurrent.futures import ProcessPoolExecutor
    wins = dev_windows()
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", str(os.cpu_count() or 2))), initializer=_tune_init,
                             initargs=(wins,)) as ex:
        per = list(ex.map(_tune_one, range(len(wins)), chunksize=1))
    means = {k: float(np.mean([r[k] for r in per])) for k in per[0]}
    best: dict = {}
    for k, m in sorted(means.items()):
        b, pt = k.split("|", 1)
        if b not in best or m > best[b][1] + 1e-12:
            best[b] = (json.loads(pt), m)
    out = PIPE / "dev_runs" / "tune"
    out.mkdir(parents=True, exist_ok=True)
    res = {"n_dev_windows": len(wins), "dev_pool_mean_qoe": {k: round(v, 4) for k, v in means.items()},
           "baseline_params": {b: p for b, (p, _) in best.items() if p}}
    (out / "baseline_params.json").write_text(json.dumps(res, indent=1))
    return res


def _score_resumable(wins: list, cand: dict, out: Path, chunk: int = 100) -> list[dict]:
    """score_windows over chunks of windows; each finished chunk is appended to out/partial.jsonl and a
    restart skips the windows already there (rows are per window, so the result is the same). Keyed by
    the window's position in ``wins``: the dev pool has repeated window names."""
    workers = int(os.environ.get("WORKERS", str(os.cpu_count() or 2)))
    part = out / "partial.jsonl"
    done: dict = {}
    if part.exists():
        for line in part.read_text().splitlines():
            if line.strip():
                e = json.loads(line)
                assert wins[e["i"]].name == e["row"]["name"], "partial.jsonl does not match the window order"
                done[e["i"]] = e["row"]
    todo = [i for i in range(len(wins)) if i not in done]
    print(f"score: {len(done)} of {len(wins)} windows already done, {len(todo)} to run", flush=True)
    with part.open("a") as fh:
        for k in range(0, len(todo), chunk):
            idx = todo[k:k + chunk]
            for i, r in zip(idx, score_windows([wins[i] for i in idx], cand, workers)):
                fh.write(json.dumps({"i": i, "row": r}) + "\n")
                done[i] = r
            fh.flush()
            print(f"score: {len(done)}/{len(wins)}", flush=True)
    rows = [done[i] for i in range(len(wins))]
    part.unlink()
    return rows


def main() -> None:
    if len(sys.argv) == 2 and sys.argv[1] == "tune-baselines":
        print(json.dumps(tune_baselines()["baseline_params"], indent=1))
        return
    if len(sys.argv) >= 4 and sys.argv[1] == "score":
        cand = load_json(sys.argv[2])
        verify_candidate(cand)
        out = PIPE / "dev_runs" / sys.argv[3]
        out.mkdir(parents=True, exist_ok=True)
        wins = dev_windows()
        scen = assign_scenarios(wins)
        rows = _score_resumable(wins, cand, out)
        for r in rows:
            r["scenario"], r["level"] = scen[r["name"]]["scenario"], scen[r["name"]]["level"]
        (out / "rows.json").write_text(json.dumps({"candidate": cand, "rows": rows}))
        path = out / "rows.json"
    elif len(sys.argv) >= 3 and sys.argv[1] == "gate":
        path = Path(sys.argv[2])
    else:
        raise SystemExit(__doc__)
    rows = load_json(path)["rows"]
    g = gate(rows, ALPHA_DEV)
    if len(sys.argv) >= 5 or (sys.argv[1] == "gate" and len(sys.argv) == 4):
        g["vs_previous_best"] = vs_previous(rows, load_json(sys.argv[-1])["rows"])
    path.parent.joinpath("gate.json").write_text(json.dumps(g, indent=1))
    print(json.dumps(g, indent=1))
    print(diagnose(rows, g))


if __name__ == "__main__":
    main()
