#!/usr/bin/env python3
"""Compare candidate families on TRAIN-select at equal QoE (the dev loop's gate before a dev look).

    python pipeline/frontier9.py c9 c9w [--caps ...] [--target 11.7993]

For each family (runs p8_runs/iter8/<prefix><cap x 1e5>/trainsel_0_1000.jsonl, from cal9.py) and each seed, the
cap where the seed's pooled QoE crosses the target (linear in log cap, as seedcal8) and every stall metric
interpolated at that cap; then the 5-seed means. TRAIN-select only: no dev data.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

RUNS = Path(__file__).resolve().parent / "p8_runs" / "iter8"
METRICS = ("qoe_lin", "rebuffer_s", "stall_count", "longest_stall_s", "stalled", "bitrate_mbps", "switches")


def table(prefix: str, caps: list[float]) -> dict[float, list[dict[str, float]]]:
    out = {}
    for cap in caps:
        d: dict[int, dict] = {}
        for line in (RUNS / f"{prefix}{int(round(cap * 100000))}" / "trainsel_0_1000.jsonl").read_text().splitlines():
            if line.strip():
                e = json.loads(line)
                d.setdefault(e["i"], {}).update(e["row"]["m"])
        out[cap] = [{m: float(np.mean([d[i][f"ml_s{k}"][m] for i in range(1000)])) for m in METRICS} for k in range(5)]
    return out


def at_target(t: dict[float, list[dict[str, float]]], k: int, target: float) -> dict[str, float]:
    caps = sorted(t)
    for a, b in zip(caps, caps[1:], strict=False):
        qa, qb = t[a][k]["qoe_lin"], t[b][k]["qoe_lin"]
        if min(qa, qb) <= target <= max(qa, qb) and qa != qb:
            w = (target - qa) / (qb - qa)
            res = {m: t[a][k][m] + w * (t[b][k][m] - t[a][k][m]) for m in METRICS}
            res["cap"] = math.exp(math.log(a) + w * (math.log(b) - math.log(a)))
            return res
    raise SystemExit(f"seed {k}: target QoE {target} outside the grid")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("families", nargs="+")
    ap.add_argument("--caps", default="0.0007,0.001,0.0013,0.00175,0.0023,0.003")
    ap.add_argument("--target", type=float, default=11.7993)
    a = ap.parse_args()
    caps = [float(c) for c in a.caps.split(",")]
    for fam in a.families:
        t = table(fam, caps)
        rows = [at_target(t, k, a.target) for k in range(5)]
        mean = {m: float(np.mean([r[m] for r in rows])) for m in (*METRICS, "cap")}
        print(f"{fam:6s} at QoE {a.target}: " + " ".join(f"{m} {mean[m]:.4f}" for m in (*METRICS[1:], "cap")))
        for k, r in enumerate(rows):
            print(f"   s{k}: " + " ".join(f"{m} {r[m]:.4f}" for m in (*METRICS[1:], "cap")))


if __name__ == "__main__":
    main()
