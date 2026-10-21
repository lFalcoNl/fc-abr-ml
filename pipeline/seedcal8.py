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

import json
import math
from pathlib import Path

import numpy as np

PIPE = Path(__file__).resolve().parent
RUNS = PIPE / "p8_runs" / "iter8"
CAPS = (0.001, 0.0013, 0.00175, 0.0023, 0.003, 0.004)
REF = 0.00175


def qoe(cap: float) -> list[float]:
    path = RUNS / f"cal{int(round(cap * 100000))}" / "trainsel_0_1000.jsonl"
    d: dict[int, dict] = {}
    for e in (json.loads(x) for x in path.read_text().splitlines() if x.strip()):
        d.setdefault(e["i"], {}).update(e["row"]["m"])
    if len(d) != 1000:
        raise SystemExit(f"{path}: {len(d)} windows, expected 1000")
    return [float(np.mean([d[i][f"ml_s{k}"]["qoe_lin"] for i in range(1000)])) for k in range(5)]


def main() -> None:
    table = {c: qoe(c) for c in CAPS}
    target = float(np.mean(table[REF]))
    caps = []
    for k in range(5):
        xs = [math.log(c) for c in CAPS]
        ys = [table[c][k] for c in CAPS]
        cap = CAPS[0] if target <= ys[0] else CAPS[-1]
        for j in range(len(CAPS) - 1):
            lo, hi = sorted((ys[j], ys[j + 1]))
            if lo <= target <= hi and ys[j] != ys[j + 1]:
                t = (target - ys[j]) / (ys[j + 1] - ys[j])
                cap = math.exp(xs[j] + t * (xs[j + 1] - xs[j]))
                break
        caps.append(round(cap, 6))
        print(f"seed {k}: QoE by cap " + " ".join(f"{c:g}:{table[c][k]:.4f}" for c in CAPS) + f" -> cap {cap:.6f}")
    print(f"target QoE {target:.4f} (5-seed mean at cap {REF})")
    spec = json.loads((PIPE / "p8_specs" / "cand_bk1.json").read_text())
    for k, s in enumerate(spec["seeds"]):
        s["stall_cap"] = caps[k]
    (PIPE / "p8_specs" / "cand_bcal.json").write_text(json.dumps(spec, indent=1))
    (RUNS / "seedcal8.json").write_text(json.dumps({"rule": "P8-BOLA-seedcal-rule", "target_trainsel_qoe": target,
                                                    "caps": caps, "table": {str(c): v for c, v in table.items()}},
                                                   indent=1))


if __name__ == "__main__":
    main()
