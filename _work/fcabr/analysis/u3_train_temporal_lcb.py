"""
u3_train_temporal_lcb.py -- train + conformalize the TEMPORAL (GRU) LCB.

Held-out discipline (pre-registered p12_temporal_lcb.md):
  * GRU quantile head : trained on seeds {7, 42, 123}
  * CQR offset        : calibrated on seed {123}, delta = 0.2 (the eval delta,
                        exactly as eval_soft.py / p7_control_mu16.py)
  * seed {999}        : NEVER touched here (reserved for u3_gate.py)
  * eval seeds {8,29,47,61,13,37,71,91} : never loadable (loader leakage guard)

The head predicts the alpha = 0.1 quantile (same as models/lcb_precursor.json's
delta) of the SAME label the MLP uses: min effective channel goodput over the next
H = 5 chunks. Parity of the training rows with train_precursor_lcb.collect is proven
by assert (identical labels), so the GRU sees exactly the MLP's (decision, label) set.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_FCABR = os.path.dirname(_HERE)
_PEN = os.path.join(os.path.dirname(_FCABR), "scopus", "pensieve")
for _p in (_HERE, _FCABR, _PEN):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from sim import load_video_sizes  # noqa: E402
from precursor_env import PrecursorEnv, load_precursor_traces  # noqa: E402
from train_precursor_lcb import (collect, collection_policies, to_xy,  # noqa: E402
                                 COLLECT_OFFSETS, CLIFFS, EASY)

from u3_temporal_lcb import (  # noqa: E402
    collect_seq, seqs_labels, fit_gru_quantile, predict_gru,
    cqr_offset_from_preds, save_temporal_lcb,
)

HEAD_ALPHA = 0.1     # same quantile level as models/lcb_precursor.json ("delta":0.1)
EVAL_DELTA = 0.2     # CQR conformal delta used at the gate (eval_soft / p7)
LABEL_H = 5          # label horizon (min goodput over next 5), same as calibration


def coverage(pred_mbps, y, q, profiles, tag):
    lb = pred_mbps - q
    cov = (np.asarray(y) + 1e-9 >= lb)
    prof = np.asarray(profiles)

    def frac(mask):
        m = np.asarray(mask)
        return (float(cov[m].mean()) if m.any() else float("nan")), int(m.sum())

    allc, na = frac(np.ones(len(y), bool))
    cc, nc = frac(np.isin(prof, list(CLIFFS)))
    ec, ne = frac(np.isin(prof, list(EASY)))
    per = {}
    for p in sorted(set(prof.tolist())):
        c, nn = frac(prof == p)
        per[p] = {"coverage": c, "n": nn}
    return {"tag": tag, "overall": {"coverage": allc, "n": na},
            "cliffs": {"coverage": cc, "n": nc}, "easy": {"coverage": ec, "n": ne},
            "per_profile": per}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hidden", type=int, default=64)
    ap.add_argument("--layers", type=int, default=1)
    ap.add_argument("--epochs", type=int, default=300)
    ap.add_argument("--lr", type=float, default=3e-3)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--arch", default="gru", choices=["gru"])
    ap.add_argument("--out", default=os.path.join(_HERE, "models_u3", "temporal_lcb"))
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out), exist_ok=True)

    vs = load_video_sizes()
    # FIT on {7,42,123}; CALIBRATE on {123}. seed 999 not loaded here.
    env_fit = PrecursorEnv(load_precursor_traces(allowed_seeds=(7, 42, 123)), vs,
                           random_start=False, seed=4242)
    env_cal = PrecursorEnv(load_precursor_traces(allowed_seeds=(123,)), vs,
                           random_start=False, seed=4242)

    print("collecting fit rollouts {7,42,123} ...")
    t0 = time.time()
    rows_fit = collect_seq(env_fit, collection_policies(vs), COLLECT_OFFSETS, LABEL_H)
    print(f"  {len(rows_fit)} rows in {time.time()-t0:.1f}s")
    print("collecting calib rollouts {123} ...")
    rows_cal = collect_seq(env_cal, collection_policies(vs), COLLECT_OFFSETS, LABEL_H)
    print(f"  {len(rows_cal)} rows")

    # --- PARITY PROOF: identical (decision, label) set to the MLP's collect ----
    env_cal2 = PrecursorEnv(load_precursor_traces(allowed_seeds=(123,)), vs,
                            random_start=False, seed=4242)
    rows_cal_mlp = collect(env_cal2, collection_policies(vs), COLLECT_OFFSETS, LABEL_H)
    _, y_mlp = to_xy(rows_cal_mlp, True)
    _, y_seq = seqs_labels(rows_cal)
    assert len(y_mlp) == len(y_seq) and np.allclose(y_mlp, y_seq, atol=1e-12), \
        "collect_seq must reproduce the MLP's rows/labels exactly"
    print(f"  PARITY OK: {len(y_seq)} calib rows identical to train_precursor_lcb.collect")

    seqs_fit, y_fit = seqs_labels(rows_fit)
    seqs_cal, y_cal = seqs_labels(rows_cal)
    prof_fit = [r["profile"] for r in rows_fit]
    prof_cal = [r["profile"] for r in rows_cal]

    print(f"\n=== training GRU quantile head (alpha={HEAD_ALPHA}, hidden={args.hidden}, "
          f"layers={args.layers}, epochs={args.epochs}) ===")
    t0 = time.time()
    model, scaler = fit_gru_quantile(seqs_fit, y_fit, alpha=HEAD_ALPHA,
                                     hidden=args.hidden, layers=args.layers,
                                     epochs=args.epochs, lr=args.lr, seed=args.seed,
                                     verbose=True)
    print(f"  trained in {time.time()-t0:.1f}s")

    # CQR offset on {123} at the eval delta (0.2), exactly as the gate will.
    pred_cal = predict_gru(model, scaler, seqs_cal)
    q = cqr_offset_from_preds(pred_cal, y_cal, EVAL_DELTA)
    print(f"  CQR offset Q(delta={EVAL_DELTA}) = {q:.4f} Mb/s")

    cfg = {"arch": args.arch, "in_dim": 6, "head_alpha": HEAD_ALPHA,
           "eval_delta": EVAL_DELTA, "label_h": LABEL_H, "window": 8,
           "rtt_window": 4, "rtt_inflate": 1.0,
           "fit_seeds": [7, 42, 123], "cal_seeds": [123],
           "n_fit": len(rows_fit), "n_cal": len(rows_cal),
           "epochs": args.epochs, "lr": args.lr, "train_seed": args.seed}
    save_temporal_lcb(args.out, model, scaler, q, cfg)

    pred_fit = predict_gru(model, scaler, seqs_fit)
    cov_fit = coverage(pred_fit, y_fit, q, prof_fit, "fit{7,42,123}")
    cov_cal = coverage(pred_cal, y_cal, q, prof_cal, "cal{123}")
    report = {**cfg, "cqr_offset": q,
              "coverage_fit": cov_fit, "coverage_cal": cov_cal}
    json.dump(report, open(args.out + "_train_report.json", "w"), indent=2, default=float)

    print(f"  coverage fit{{7,42,123}}: all={cov_fit['overall']['coverage']:.3f} "
          f"cliffs={cov_fit['cliffs']['coverage']:.3f} easy={cov_fit['easy']['coverage']:.3f}")
    print(f"  coverage cal{{123}}:      all={cov_cal['overall']['coverage']:.3f} "
          f"cliffs={cov_cal['cliffs']['coverage']:.3f} easy={cov_cal['easy']['coverage']:.3f}")
    print("  per-cliff coverage (cal):")
    for p in sorted(CLIFFS):
        pc = cov_cal["per_profile"].get(p, {})
        print(f"    {p:<34} {pc.get('coverage', float('nan')):.3f}  (n={pc.get('n', 0)})")
    print(f"\nsaved GRU LCB -> {args.out}.*")
    print(f"wrote {args.out}_train_report.json")


if __name__ == "__main__":
    main()
