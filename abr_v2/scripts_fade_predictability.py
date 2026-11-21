#!/usr/bin/env python3
"""Is a deep fade predictable from CAUSAL signals on real traces? Train+val recordings only.

Event: the delivered bandwidth drops below the lowest rung within the next K segments, at a
decision where the last measured goodput was still above it (the onset of a fade, not its
continuation). The label reads the future; every feature is causal (decision-time only).

Evaluated by 5-fold cross-validation GROUPED BY RECORDING over the 30 training and validation
recordings; the 18 held-out recordings are never read. Model: L2 logistic regression; AUC by
the rank statistic.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, "src")
from abr.cli import _roster  # noqa: E402
from abr.config import Config  # noqa: E402
from abr.data.real_traces import train_val_suites  # noqa: E402
from abr.eval.simulator import PlayerState, build_state, n_segments_for, player_step  # noqa: E402
from abr.features.pipeline import FeatureExtractor  # noqa: E402
from abr.features.schema import FEATURE_NAMES  # noqa: E402
from abr.policy.lcb import ConformalLCB  # noqa: E402
from abr.training.dataset import _emit_rawtick  # noqa: E402

LONG = ["segs_since_floor", "frac_below_floor", "session_min_rel", "session_p10_rel",
        "drop_vs_session_median", "downswitches_last5"]


def long_memory(tps: list[float], rungs: list[int], floor: float) -> list[float]:
    if not tps:
        return [1.0, 0.0, 1.0, 1.0, 0.0, 0.0]
    arr = np.asarray(tps); med = float(np.median(arr)) or 1.0
    below = np.where(arr < floor)[0]
    since = (len(arr) - 1 - below[-1]) if len(below) else len(arr) + 20
    down = sum(1 for a, b in zip(rungs[-6:], rungs[-5:]) if b < a)
    return [min(since, 60) / 60.0, float((arr < floor).mean()), float(arr.min() / med),
            float(np.percentile(arr, 10) / med), float(1.0 - arr[-1] / med), down / 5.0]


def collect(K: int, suite=None, label: str = "min"):
    """``suite`` defaults to the original train+val windows; pass a list to analyse others.

    ``label`` "min" (the v10 study): any SECOND in the next K segments below the floor.
    "block": the mean goodput of some SEGMENT-length block in the next K segments below it,
    i.e. a dip long enough that no rung could be fetched in real time; one-second blips do
    not count.
    """
    cfg = Config(); repo = Path(".").resolve().parent
    if suite is None:
        tr, va = train_val_suites(repo)
    else:
        tr, va = list(suite), []
    pol = _roster(cfg, Path("artifacts/v8/model.pt"))["fcabr_full"]
    floor = float(min(cfg.ladder.bitrates_kbps))
    X, y, g = [], [], []
    for t in tr + va:
        rec = t.name.split("#")[0]
        ps = PlayerState(lcb=ConformalLCB(cfg.policy.step_delta)); fx = FeatureExtractor(cfg.features)
        pol.reset(); tps, rungs = [], []
        for _ in range(n_segments_for(t, cfg.ladder)):
            idx = min(len(t.samples) - 1, int(ps.t_s / t.tick_s))
            state = build_state(ps, t.samples[idx], cfg.features.window, fx.window_tensor())
            if tps and tps[-1] >= floor:
                seg_ticks = int(cfg.ladder.segment_duration_s / t.tick_s)
                fut = [s.bandwidth_kbps for s in t.samples[idx: idx + K * seg_ticks]]
                if len(fut) >= K * seg_ticks:
                    X.append(list(fx.current_row()) + long_memory(tps, rungs, floor))
                    if label == "block":
                        blocks = [sum(fut[j:j + seg_ticks]) / seg_ticks for j in range(0, len(fut), seg_ticks)]
                        y.append(1.0 if min(blocks) < floor else 0.0)
                    else:
                        y.append(1.0 if min(fut) < floor else 0.0)
                    g.append(rec)
            act = pol.decide(state)
            step = player_step(ps, t, cfg.ladder, act)
            tps.append(step.measured_tp_kbps); rungs.append(act)
            fx.update(_emit_rawtick(ps, step.sample, step.measured_tp_kbps, step.bitrate_kbps,
                                    step.download_time_s, cfg.ladder, act))
    return np.asarray(X, float), np.asarray(y), np.asarray(g)


def auc(score, y):
    order = np.argsort(score); ranks = np.empty(len(score)); ranks[order] = np.arange(1, len(score) + 1)
    pos = y == 1; n1, n0 = pos.sum(), (~pos).sum()
    return float((ranks[pos].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)) if n1 and n0 else float("nan")


def logreg(X, y, l2=1.0, iters=400, lr=0.1):
    mu, sd = X.mean(0), X.std(0) + 1e-9; Z = (X - mu) / sd
    w = np.zeros(Z.shape[1]); b = 0.0
    for _ in range(iters):
        p = 1 / (1 + np.exp(-(Z @ w + b)))
        w -= lr * (Z.T @ (p - y) / len(y) + l2 * w / len(y)); b -= lr * float((p - y).mean())
    return lambda Xn: 1 / (1 + np.exp(-(((Xn - mu) / sd) @ w + b)))


def grouped_cv_auc(X, y, g, folds=5, seed=0):
    recs = np.unique(g); rng = np.random.default_rng(seed); rng.shuffle(recs)
    pred = np.zeros(len(y))
    for f in range(folds):
        te = np.isin(g, recs[f::folds])
        pred[te] = logreg(X[~te], y[~te])(X[te])
    return auc(pred, y)


def main():
    names = list(FEATURE_NAMES) + LONG
    for K in (3, 5, 10):
        X, y, g = collect(K)
        base = list(range(len(FEATURE_NAMES))); longi = list(range(len(FEATURE_NAMES), len(names)))
        thr_only = [i for i, n in enumerate(names) if not n.startswith(("rtt", "queue", "jitter", "packet", "loss", "cross"))]
        print(f"\nK = {K} segments ahead: {len(y)} decisions, {int(y.sum())} fade onsets ({100 * y.mean():.1f}%), "
              f"{len(np.unique(g))} recordings")
        for label, cols in (("existing 34 features", base), ("long-memory only", longi),
                            ("existing + long-memory", base + longi), ("throughput-side only, all", thr_only)):
            print(f"   grouped-CV AUC  {label:<28} {grouped_cv_auc(X[:, cols], y, g):.3f}")
        singles = sorted(((abs(auc(X[:, i], y) - 0.5) + 0.5, names[i], auc(X[:, i], y)) for i in range(len(names))), reverse=True)[:6]
        print("   strongest single signals: " + ", ".join(f"{n} {a:.2f}" for _, n, a in singles))


if __name__ == "__main__":
    main()
