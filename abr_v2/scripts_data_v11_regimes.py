#!/usr/bin/env python3
"""Regime census of the real-trace data: original split vs the 2026-10-03 expansion.

Pure data statistics, no controller. Per group: recordings, hours, 240 s windows, median
goodput, share of seconds below the lowest rung (200 kbit/s) and above the top rung
(16 Mbit/s), fade onsets per hour (goodput falls from >= 200 to < 200 kbit/s and stays there
>= 3 s), and collapses from a healthy level per hour (>= 2 Mbit/s to < 200 kbit/s within
10 s), the event class the v10 study found causally unpredictable. Per-second dips of one or
two seconds barely matter to a player fetching 4 s segments, so the same two quantities are
also given at segment scale, on the mean goodput of consecutive 4 s blocks: the share of
blocks below the lowest rung (a block the player cannot fetch in real time at ANY rung), and
segment collapses per hour (a block below 200 kbit/s right after two blocks >= 2 Mbit/s).

Usage: PYTHONPATH=src ../.venv-ml/bin/python scripts_data_v11_regimes.py [out.json]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from abr.config import Config
from abr.data.real_traces import (EXTRA_DATASETS, expanded_train_val_suites, eval_suite,
                                  recording_of, train_val_suites)

FLOOR, TOP, HEALTHY = 200.0, 16000.0, 2000.0


def census(windows) -> dict:
    bw = [np.array([s.bandwidth_kbps for s in w.samples]) for w in windows]
    allbw = np.concatenate(bw) if bw else np.zeros(1)
    hours = allbw.size / 3600.0
    onsets = collapses = 0
    for b in bw:
        below = b < FLOOR
        for i in range(1, len(b) - 2):
            if below[i] and not below[i - 1] and below[i:i + 3].all():
                onsets += 1
            if b[i - 1] >= HEALTHY and (b[i:i + 10] < FLOOR).any() and (b[max(0, i - 10):i] >= HEALTHY).all():
                collapses += 1
    seg_below = seg_total = seg_coll = 0
    for b in bw:
        m = b[: len(b) // 4 * 4].reshape(-1, 4).mean(1)
        seg_total += m.size
        seg_below += int((m < FLOOR).sum())
        seg_coll += int(sum(1 for j in range(2, m.size) if m[j] < FLOOR and m[j - 1] >= HEALTHY and m[j - 2] >= HEALTHY))
    return {"recordings": len({recording_of(w.name) for w in windows}), "windows": len(windows),
            "hours": round(hours, 2), "median_mbps": round(float(np.median(allbw)) / 1000, 2),
            "pct_below_lowest_rung": round(100 * float((allbw < FLOOR).mean()), 2),
            "pct_above_top_rung": round(100 * float((allbw >= TOP).mean()), 2),
            "fade_onsets_per_h": round(onsets / max(hours, 1e-9), 1),
            "healthy_collapses_per_h": round(collapses / max(hours, 1e-9), 1),
            "pct_4s_blocks_below_rung": round(100 * seg_below / max(seg_total, 1), 2),
            "seg_collapses_per_h": round(seg_coll / max(hours, 1e-9), 1),
            "windows_with_floor_time": int(sum((b < FLOOR).any() for b in bw))}


def main() -> None:
    _ = Config()
    repo = Path(".").resolve().parent
    btr, bva = train_val_suites(repo)
    etr, eva = expanded_train_val_suites(repo)
    ev = eval_suite(repo)
    old = {w.name for w in btr + bva}
    new_tr = [w for w in etr if w.name not in old]
    new_va = [w for w in eva if w.name not in old]
    groups = {"eval (held-out, unchanged)": ev, "original train": btr, "original val": bva}
    for ds in EXTRA_DATASETS:
        groups[f"NEW {ds.key} train"] = [w for w in new_tr if w.name.startswith(ds.key + "/")]
        groups[f"NEW {ds.key} val"] = [w for w in new_va if w.name.startswith(ds.key + "/")]
    groups["expanded train (total)"] = etr
    groups["expanded val (total)"] = eva
    out = {k: census(v) for k, v in groups.items()}
    cols = list(next(iter(out.values())))
    print(f"{'group':<30}" + "".join(f"{c[:11]:>12}" for c in cols))
    for k, v in out.items():
        print(f"{k:<30}" + "".join(f"{v[c]:>12}" for c in cols))
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
