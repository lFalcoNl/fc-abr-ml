#!/usr/bin/env python3
"""Per-seed calibration of the stall-classifier cap on TRAIN-select (ledger rule P8-BOLA-seedcal-rule).

    python pipeline/seedcal8.py   # reads p8_runs/iter8/cal*/trainsel_0_1000.jsonl; writes p8_specs/cand_bcal.json and
                                  # p8_runs/iter8/seedcal8.json

For each ML seed, pooled linear QoE on TRAIN-select positions 0..999 (train6 8000..8999) at every cap of the grid.
Target: the 5-seed mean QoE at the common cap 0.00175. Each seed's cap is where its QoE-vs-log(cap) curve crosses the
target (linear interpolation between the bracketing grid caps; clamped to the grid). The candidate is bk1 with these
per-seed caps. No dev6 or devcheck data is read.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
RUNS = PIPE / "p8_runs" / "iter8"
CAPS = (0.001, 0.0013, 0.00175, 0.0023, 0.003, 0.004)
REF = 0.00175


def qoe(cap: float, prefix: str = "cal", key: str = "stall_cap") -> list[float]:
    from cal9 import run_name
    path = RUNS / run_name(prefix, cap, key) / "trainsel_0_1000.jsonl"
    d: dict[int, dict] = {}
    for e in (json.loads(x) for x in path.read_text().splitlines() if x.strip()):
        d.setdefault(e["i"], {}).update(e["row"]["m"])
    if len(d) != 1000:
        raise SystemExit(f"{path}: {len(d)} windows, expected 1000")
    return [float(np.mean([d[i][f"ml_s{k}"]["qoe_lin"] for i in range(1000)])) for k in range(5)]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prefix", default="cal", help="run prefix: cal (bk1 family) or cbr (bk1 + buffer_ratio 0.35)")
    ap.add_argument("--caps", default=",".join(str(c) for c in CAPS))
    ap.add_argument("--target", type=float, default=0.0, help="target QoE (default: the 5-seed mean at cap REF)")
    ap.add_argument("--base", default="cand_bk1.json")
    ap.add_argument("--set", default="", help="extra settings, e.g. buffer_ratio=0.35")
    ap.add_argument("--out", default="cand_bcal.json")
    ap.add_argument("--key", default="stall_cap", help="the setting calibrated per seed (default the classifier cap)")
    a = ap.parse_args()
    caps_grid = tuple(float(c) for c in a.caps.split(","))
    table = {c: qoe(c, a.prefix, a.key) for c in caps_grid}
    target = a.target or float(np.mean(table[REF]))
    caps = []
    for k in range(5):
        xs = [math.log(c) for c in caps_grid]
        ys = [table[c][k] for c in caps_grid]
        cap = caps_grid[0] if target <= ys[0] else caps_grid[-1]
        for j in range(len(caps_grid) - 1):
            lo, hi = sorted((ys[j], ys[j + 1]))
            if lo <= target <= hi and ys[j] != ys[j + 1]:
                t = (target - ys[j]) / (ys[j + 1] - ys[j])
                cap = math.exp(xs[j] + t * (xs[j + 1] - xs[j]))
                break
        caps.append(round(cap, 6) if a.key == "stall_cap" else round(cap, 3))
        print(f"seed {k}: QoE by cap " + " ".join(f"{c:g}:{table[c][k]:.4f}" for c in caps_grid) + f" -> cap {cap:.6f}")
    print(f"target QoE {target:.4f}")
    spec = json.loads((PIPE / "p8_specs" / a.base).read_text())
    for kv in filter(None, a.set.split(",")):
        key, val = kv.split("=")
        spec[key] = float(val)
    for k, s in enumerate(spec["seeds"]):
        s[a.key] = caps[k]
    (PIPE / "p8_specs" / a.out).write_text(json.dumps(spec, indent=1))
    (RUNS / f"seedcal8_{a.prefix}.json").write_text(json.dumps({"rule": "P8-BOLA-seedcal-rule", "key": a.key,
                                                                "target_trainsel_qoe": target, "caps": caps,
                                                                "table": {str(c): v for c, v in table.items()}},
                                                               indent=1))


if __name__ == "__main__":
    main()
