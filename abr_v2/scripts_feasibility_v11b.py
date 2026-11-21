#!/usr/bin/env python3
"""Ablation of the data-scaling test: WHICH added data helps or hurts fade foresight.

Follow-up to scripts_feasibility_v11.py, which found that adding every expansion recording
LOWERED the AUC on the original recordings (0.786 -> 0.560 at K=3). Here the training pool is
varied (original only; + new Norway; + 5G; + all) while the test decisions stay the ORIGINAL
30 train/val recordings under identical grouped folds. Two labels: "min" (v10: any second
below the floor) and "block" (a 4 s block mean below the floor, which is what stalls a
player). Healthy subset (last goodput >= 2 Mbit/s) is fit WITHIN the subset, as in v10.
Held-out recordings are never read.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, ".")
from scripts_fade_predictability import auc, collect, logreg  # noqa: E402

from abr.data.real_traces import expanded_train_val_suites, recording_of, train_val_suites  # noqa: E402
from abr.features.schema import FEATURE_NAMES  # noqa: E402

CACHE = Path("artifacts/feasibility_v11b")


def arrays(K, label, suite):
    f = CACHE / f"K{K}_{label}.npz"
    if f.exists():
        d = np.load(f, allow_pickle=True); return d["X"], d["y"], d["g"]
    X, y, g = collect(K, suite, label=label)
    g = np.array([recording_of(x) for x in g])
    CACHE.mkdir(parents=True, exist_ok=True); np.savez(f, X=X, y=y, g=g)
    return X, y, g


def run(X, y, g, orig, pools, subset):
    src = np.array([x.split("/")[0] for x in g])
    is_orig = np.isin(g, list(orig))
    recs = np.unique(g[is_orig]); np.random.default_rng(0).shuffle(recs)
    out = {}
    for name, keep in pools.items():
        pred = np.full(len(y), np.nan)
        for f in range(5):
            te = np.isin(g, recs[f::5]) & subset
            fit = ~np.isin(g, recs[f::5]) & subset & (is_orig | np.isin(src, keep))
            pred[te] = logreg(X[fit], y[fit])(X[te])
        m = is_orig & subset
        out[name] = {"auc": round(auc(pred[m], y[m]), 3),
                     "fit_onset_rate": round(float(y[subset & (is_orig | np.isin(src, keep))].mean()), 3)}
    out["test_decisions"] = int(m.sum()); out["test_onset_rate"] = round(float(y[m].mean()), 3)
    tp = X[m, FEATURE_NAMES.index("throughput_kbps")]
    out["level_alone_auc"] = round(auc(-tp, y[m]), 3)
    return out


def main():
    repo = Path(".").resolve().parent
    tr, va = expanded_train_val_suites(repo); otr, ova = train_val_suites(repo)
    orig = {recording_of(w.name) for w in otr + ova}
    pools = {"original only": [], "+ new Norway": ["norway_3g_full"], "+ 5G": ["ireland_5g"],
             "+ all": ["norway_3g_full", "ireland_5g"]}
    res = {}
    for label in ("min", "block"):
        for K in (3, 5):
            X, y, g = arrays(K, label, tr + va)
            tp = X[:, FEATURE_NAMES.index("throughput_kbps")]
            for sub_name, sub in (("all decisions", np.ones(len(y), bool)),
                                  ("healthy (>= 2 Mbit/s)", tp >= 2000.0 / 18000.0)):
                key = f"label={label} K={K} {sub_name}"
                res[key] = run(X, y, g, orig, pools, sub)
                print(key, json.dumps(res[key]), flush=True)
    Path(sys.argv[1] if len(sys.argv) > 1 else "evidence/data_v11/feasibility_ablation.json").write_text(
        json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
