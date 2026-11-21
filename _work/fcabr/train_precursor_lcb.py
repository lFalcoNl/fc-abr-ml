"""
train_precursor_lcb.py -- fit and conformalize the precursor-aware LCB on
TRAINING seeds only, and report train-vs-calibration coverage (overfitting check).

Held-out discipline
--------------------
  * MLP quantile head  : trained on seeds {7, 42}
  * CQR conformalization: calibrated on seed {123}
  * seed {999} is NOT touched here -- it is reserved for the head-to-head in
    evaluate_precursor.py (the PoC's protocol), so the eval seed's coverage is a
    genuine unseen-seed number.
  * the eight evaluation seeds are never loadable (leakage guard in the loader).

Data are collected by rolling out a DIVERSE, LCB-free policy set (BOLA, RobustMPC,
the PoC throughput-quantile FC-ABR, fixed rungs) so the (buffer, telemetry) state
space is covered without circular dependence on the model being fit. Every feature
is causal (telemetry of already-downloaded chunks); the label is the min realised
effective channel goodput over the next H chunks -- exactly the quantity the
certificate needs a lower bound on.
"""

from __future__ import annotations

import argparse
import json
import os
import sys

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_PENSIEVE_DIR = os.path.join(os.path.dirname(_HERE), "scopus", "pensieve")
for _p in (_HERE, _PENSIEVE_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from sim import StateBuilder, load_video_sizes, A_DIM  # noqa: E402
from baselines_sim import BolaSim, RobustMpcSim, FixedSim  # noqa: E402
from certificate import FCABRPolicy  # noqa: E402

from precursor_env import PrecursorEnv, load_precursor_traces  # noqa: E402
from precursor_lcb import (  # noqa: E402
    build_features, feature_names, fit_quantile_mlp, predict_mlp,
    cqr_lower_offset, feature_names as _fn, BPS_PER_MBPS, save_lcb,
)

CLIFFS = {"lte_5g_handover", "starlink_obstruction_cluster",
          "dsl_crosstalk_retrain", "train_tunnel_fades", "wifi_roam_congested_ap"}
EASY = {"office_wifi_easy", "stable_wifi_easy"}
COLLECT_OFFSETS = [0, 15, 30, 45, 60, 75, 90, 105]
WINDOW = 8


def collection_policies(vs):
    """LCB-free, diverse trajectories -- no dependence on the model being fit."""
    return [
        ("bola", BolaSim(buf_high_s=15.0)),
        ("mpc", RobustMpcSim(vs, horizon=5)),
        ("fcabr_q_d05", FCABRPolicy(vs, delta=0.05, horizon=5, method="quantile")),
        ("fcabr_q_d20", FCABRPolicy(vs, delta=0.20, horizon=5, method="quantile")),
        ("fcabr_min", FCABRPolicy(vs, method="min", horizon=5, max_up=7)),
        ("fix2", FixedSim(2)), ("fix4", FixedSim(4)), ("fix6", FixedSim(6)),
    ]


def collect(env, policies, offsets, h_label: int) -> list:
    """Roll out and return per-decision rows: full precursor feature vec + causal
    label = min effective channel goodput (Mb/s) over the next h_label chunks."""
    sb = StateBuilder()
    rows = []
    for pol_name, pol in policies:
        for ti, tr in enumerate(env.traces):
            for off in offsets:
                env.reset(trace_idx=ti, start_ptr=off)
                state = sb.reset()
                if hasattr(pol, "reset"):
                    pol.reset()
                last_quality = 0
                obs = {
                    "delay": 0.0, "sleep": 0.0, "buffer": 0.0, "rebuf": 0.0,
                    "chunk_size": 0.0,
                    "next_chunk_sizes": env.video_sizes[:, 0].copy(),
                    "end_of_video": False, "chunks_remaining": env.total_chunks,
                }
                hist = []
                g_seq = []
                pend = []  # (row_index_into_rows placeholder, chunk_k)
                local = []
                for k in range(env.total_chunks):
                    feat = build_features(hist, use_precursor=True)
                    quality = int(pol(state, obs, last_quality))
                    obs = env.step(quality)
                    tel = obs["tel"]
                    g_seq.append(tel["g_bps"] / BPS_PER_MBPS)  # Mb/s
                    if feat is not None:
                        local.append({"feat": feat, "k": k,
                                      "profile": tr.name, "seed": tr.seed})
                    hist.append(tel)
                    if len(hist) > WINDOW:
                        hist.pop(0)
                    state = sb.update(quality, obs)
                    last_quality = quality
                    if obs["end_of_video"]:
                        break
                # causal labels: min channel goodput over next h_label chunks
                for r in local:
                    k = r["k"]
                    if k + h_label <= len(g_seq):
                        r["label"] = float(np.min(g_seq[k:k + h_label]))
                        rows.append(r)
    return rows


def to_xy(rows, use_precursor: bool):
    n_thr = len(feature_names(False))
    X = np.array([r["feat"] if use_precursor else r["feat"][:n_thr] for r in rows],
                 dtype=np.float64)
    y = np.array([r["label"] for r in rows], dtype=np.float64)
    return X, y


def coverage_report(model, scaler, q, rows, use_precursor, tag):
    """Empirical coverage P(label >= conformal LCB) overall / cliffs / easy."""
    X, y = to_xy(rows, use_precursor)
    lb = predict_mlp(model, scaler, X) - q
    covered = (y + 1e-9 >= lb)

    def frac(mask):
        m = np.asarray(mask)
        return float(covered[m].mean()) if m.any() else float("nan"), int(m.sum())

    prof = np.array([r["profile"] for r in rows])
    all_cov, n_all = frac(np.ones(len(rows), bool))
    cliff_cov, n_cliff = frac(np.isin(prof, list(CLIFFS)))
    easy_cov, n_easy = frac(np.isin(prof, list(EASY)))
    per_prof = {}
    for p in sorted(set(prof)):
        c, nn = frac(prof == p)
        per_prof[p] = {"coverage": c, "n": nn}
    return {
        "tag": tag, "overall": {"coverage": all_cov, "n": n_all},
        "cliffs": {"coverage": cliff_cov, "n": n_cliff},
        "easy": {"coverage": easy_cov, "n": n_easy},
        "per_profile": per_prof,
    }


def train_one(rows_fit, rows_cal, use_precursor, delta, epochs, seed):
    Xtr, ytr = to_xy(rows_fit, use_precursor)
    model, scaler = fit_quantile_mlp(Xtr, ytr, alpha=delta, epochs=epochs, seed=seed)
    q = cqr_lower_offset(model, scaler, *to_xy(rows_cal, use_precursor), delta)
    return model, scaler, q


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--delta", type=float, default=0.1)
    ap.add_argument("--horizon", type=int, default=5)
    ap.add_argument("--epochs", type=int, default=400)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", default=os.path.join(_HERE, "models"))
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)

    vs = load_video_sizes()
    # fit on {7,42}; conformal-calibrate on {123}
    traces_fit = load_precursor_traces(allowed_seeds=(7, 42))
    traces_cal = load_precursor_traces(allowed_seeds=(123,))
    env_fit = PrecursorEnv(traces_fit, vs, random_start=False, seed=4242)
    env_cal = PrecursorEnv(traces_cal, vs, random_start=False, seed=4242)

    print("collecting rollouts (fit seeds {7,42}) ...")
    rows_fit = collect(env_fit, collection_policies(vs), COLLECT_OFFSETS, args.horizon)
    print(f"  {len(rows_fit)} rows")
    print("collecting rollouts (calib seed {123}) ...")
    rows_cal = collect(env_cal, collection_policies(vs), COLLECT_OFFSETS, args.horizon)
    print(f"  {len(rows_cal)} rows")

    report = {"delta": args.delta, "horizon": args.horizon,
              "n_fit": len(rows_fit), "n_cal": len(rows_cal),
              "fit_seeds": [7, 42], "cal_seeds": [123]}

    for tier in ("thr", "precursor"):
        use_prec = (tier == "precursor")
        print(f"\n=== training {tier} quantile head (alpha={args.delta}) ===")
        model, scaler, q = train_one(rows_fit, rows_cal, use_prec,
                                     args.delta, args.epochs, args.seed)
        cfg = {"use_precursor": use_prec, "hidden": [64, 64],
               "delta": args.delta, "horizon": args.horizon,
               "rtt_window": 4, "rtt_inflate": 1.0,
               "n_features": len(feature_names(use_prec))}
        save_lcb(os.path.join(args.out, f"lcb_{tier}"), model, scaler, q, cfg)

        cov_fit = coverage_report(model, scaler, q, rows_fit, use_prec, "fit{7,42}")
        cov_cal = coverage_report(model, scaler, q, rows_cal, use_prec, "cal{123}")
        report[tier] = {"cqr_offset": q, "coverage_fit": cov_fit,
                        "coverage_cal": cov_cal}
        print(f"  CQR offset Q = {q:.3f} Mb/s")
        print(f"  coverage  fit{{7,42}}: all={cov_fit['overall']['coverage']:.3f} "
              f"cliffs={cov_fit['cliffs']['coverage']:.3f} "
              f"easy={cov_fit['easy']['coverage']:.3f}")
        print(f"  coverage  cal{{123}}: all={cov_cal['overall']['coverage']:.3f} "
              f"cliffs={cov_cal['cliffs']['coverage']:.3f} "
              f"easy={cov_cal['easy']['coverage']:.3f}")
        print(f"  per-cliff coverage (cal):")
        for p in sorted(CLIFFS):
            pc = cov_cal["per_profile"].get(p, {})
            print(f"    {p:<34} {pc.get('coverage', float('nan')):.3f}  (n={pc.get('n', 0)})")

    json.dump(report, open(os.path.join(args.out, "train_report.json"), "w"),
              indent=2, default=float)
    print(f"\nwrote {os.path.join(args.out, 'train_report.json')}")
    print(f"saved LCB models to {args.out}/lcb_thr.*  and  {args.out}/lcb_precursor.*")


if __name__ == "__main__":
    main()
