#!/usr/bin/env python3
"""Uncertainty of the healthy-link block-label AUCs (scripts_feasibility_v11b.py, cached arrays).

The healthy subset has only a handful of segment-scale fade onsets, so point AUCs mean little
without intervals. This counts positives and the ORIGINAL recordings they come from, and gives
a recording-clustered bootstrap CI for each pool and for the paired gain over level alone.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, ".")
from scripts_fade_predictability import auc, logreg  # noqa: E402
from scripts_feasibility_v11b import CACHE  # noqa: E402

from abr.data.real_traces import recording_of, train_val_suites  # noqa: E402
from abr.features.schema import FEATURE_NAMES  # noqa: E402


def main():
    otr, ova = train_val_suites(Path(".").resolve().parent)
    orig = {recording_of(w.name) for w in otr + ova}
    pools = {"original only": [], "+ new Norway": ["norway_3g_full"], "+ 5G": ["ireland_5g"],
             "+ all": ["norway_3g_full", "ireland_5g"]}
    out = {}
    for K in (3, 5):
        d = np.load(CACHE / f"K{K}_block.npz", allow_pickle=True); X, y, g = d["X"], d["y"], d["g"]
        tp = X[:, FEATURE_NAMES.index("throughput_kbps")]
        sub = tp >= 2000.0 / 18000.0
        src = np.array([x.split("/")[0] for x in g]); is_orig = np.isin(g, list(orig))
        recs = np.unique(g[is_orig]); np.random.default_rng(0).shuffle(recs)
        preds = {}
        for name, keep in pools.items():
            p = np.full(len(y), np.nan)
            for f in range(5):
                te = np.isin(g, recs[f::5]) & sub
                fit = ~np.isin(g, recs[f::5]) & sub & (is_orig | np.isin(src, keep))
                p[te] = logreg(X[fit], y[fit])(X[te])
            preds[name] = p
        preds["level alone"] = -tp
        m = is_orig & sub
        ym, gm = y[m], g[m]
        pos_recs = sorted(set(gm[ym == 1]))
        rng = np.random.default_rng(1); urec = np.unique(gm); boots = {k: [] for k in preds}; gain = []
        for _ in range(2000):
            pick = rng.choice(urec, len(urec))
            idx = np.concatenate([np.where(gm == r)[0] for r in pick])
            if not 0 < ym[idx].sum() < len(idx):
                continue
            vals = {k: auc(v[m][idx], ym[idx]) for k, v in preds.items()}
            for k in preds:
                boots[k].append(vals[k])
            gain.append(vals["+ all"] - vals["level alone"])
        ci = lambda a: [round(float(np.percentile(a, 2.5)), 3), round(float(np.percentile(a, 97.5)), 3)]  # noqa: E731
        out[f"K={K}"] = {"positives": int(ym.sum()), "decisions": int(m.sum()),
                         "recordings_with_positives": pos_recs,
                         "auc": {k: round(auc(v[m], ym), 3) for k, v in preds.items()},
                         "auc_ci95_cluster": {k: ci(b) for k, b in boots.items()},
                         "gain_all_minus_level_ci95": ci(gain),
                         "p_gain_le_0": round(float(np.mean(np.array(gain) <= 0)), 3)}
        print(f"K={K}", json.dumps(out[f"K={K}"]), flush=True)
    Path("evidence/data_v11/feasibility_healthy_ci.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
