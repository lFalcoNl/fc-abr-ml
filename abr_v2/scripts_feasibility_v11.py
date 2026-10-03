#!/usr/bin/env python3
"""Feasibility of the 'more real data' path: does more data make deep fades predictable?

Training and validation recordings only; the 18 held-out recordings are never read (the
expanded split raises if any expansion recording equals one of them). Same event, features,
model and grouped-by-recording CV as scripts_fade_predictability.py (v10 study).

Two questions:
 1. Expanded pool: grouped-CV AUC of fade onset over all 120 train+val recordings, overall
    and restricted to decisions made from a healthy link (last goodput >= 2 Mbit/s), the
    regime behind the held-out stall losses.
 2. Data scaling, the decisive one: for each ORIGINAL recording, predict its fade onsets with
    a model fit (a) on the other original recordings only, and (b) on those PLUS every
    expansion recording. Same test decisions, same folds; if (b) does not beat (a), the
    added data does not buy causal foresight on the kind of traces the evaluation contains.

Usage: PYTHONPATH=src ../.venv-ml/bin/python scripts_feasibility_v11.py [out.json]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, ".")
from scripts_fade_predictability import LONG, auc, collect, logreg  # noqa: E402

from abr.data.real_traces import expanded_train_val_suites, recording_of, train_val_suites  # noqa: E402
from abr.features.schema import FEATURE_NAMES  # noqa: E402

# features are clip(raw / scale); throughput_kbps has scale 18000, so 2 Mbit/s reads 2000/18000
HEALTHY_KBPS, TP_SCALE = 2000.0, 18000.0


def boot_ci(pred, y, n=1000, seed=0):
    rng = np.random.default_rng(seed); vals = []
    for _ in range(n):
        i = rng.integers(0, len(y), len(y))
        if 0 < y[i].sum() < len(i):
            vals.append(auc(pred[i], y[i]))
    return [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))]


def main() -> None:
    repo = Path(".").resolve().parent
    tr, va = expanded_train_val_suites(repo)
    otr, ova = train_val_suites(repo)
    orig_recs = {recording_of(w.name) for w in otr + ova}
    cols = list(range(len(FEATURE_NAMES) + len(LONG)))
    out = {}
    for K in (3, 5):
        X, y, g = collect(K, tr + va)
        g = np.array([recording_of(x) for x in g])
        tp_i = FEATURE_NAMES.index("throughput_kbps")
        is_orig = np.isin(g, list(orig_recs))
        recs = np.unique(g[is_orig]); rng = np.random.default_rng(0); rng.shuffle(recs)
        pa = np.full(len(y), np.nan); pb = np.full(len(y), np.nan); pall = np.zeros(len(y))
        allrecs = np.unique(g); rng2 = np.random.default_rng(0); rng2.shuffle(allrecs)
        for f in range(5):
            te = np.isin(g, recs[f::5])
            pa[te] = logreg(X[~te & is_orig][:, cols], y[~te & is_orig])(X[te][:, cols])
            pb[te] = logreg(X[~te][:, cols], y[~te])(X[te][:, cols])
            te2 = np.isin(g, allrecs[f::5])
            pall[te2] = logreg(X[~te2][:, cols], y[~te2])(X[te2][:, cols])
        m = is_orig
        res = {"decisions": int(len(y)), "onsets": int(y.sum()), "recordings": int(len(np.unique(g))),
               "expanded_pool_auc": auc(pall, y), "expanded_pool_auc_ci": boot_ci(pall, y),
               "orig_test_auc_trained_on_orig": auc(pa[m], y[m]),
               "orig_test_auc_trained_on_orig_ci": boot_ci(pa[m], y[m]),
               "orig_test_auc_trained_on_expanded": auc(pb[m], y[m]),
               "orig_test_auc_trained_on_expanded_ci": boot_ci(pb[m], y[m]),
               "throughput_level_alone_auc": auc(-X[:, tp_i], y),
               "throughput_feature": FEATURE_NAMES[tp_i]}
        # healthy-link subset: the last measured goodput was >= 2 Mbit/s (v10 definition)
        h = X[:, tp_i] >= HEALTHY_KBPS / TP_SCALE
        res["healthy_subset_onsets"] = int(y[h].sum())
        res["healthy_subset_expanded_pool_auc"] = auc(pall[h], y[h]) if 0 < y[h].sum() < h.sum() else None
        hm = h & m
        res["healthy_orig_auc_trained_on_orig"] = auc(pa[hm], y[hm]) if 0 < y[hm].sum() < hm.sum() else None
        res["healthy_orig_auc_trained_on_expanded"] = auc(pb[hm], y[hm]) if 0 < y[hm].sum() < hm.sum() else None
        out[f"K={K}"] = res
        print(f"K={K}: " + json.dumps(res, default=float), flush=True)
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(json.dumps(out, indent=2, default=float))


if __name__ == "__main__":
    main()
