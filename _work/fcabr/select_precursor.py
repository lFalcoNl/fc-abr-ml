"""
select_precursor.py -- pick (delta, max_up, horizon) on TRAINING seeds only.

The precursor MLP (fit {7,42}) and CQR calibration data ({123}) are frozen; this
sweeps the RISK/POLICY knobs and scores them on the training traces at the same
unseen phase offsets [17,41,73,101] used for the head-to-head (different SEED, so
seed 999 stays untouched). delta is retargeted via CQR from the single trained
head (CQR guarantees marginal coverage 1-delta for any target). The winner is the
config with the highest aggregate QoE subject to rebuffer <= Pensieve and
violation-rate <= delta -- then RE-TRAINED at that delta for the frozen headline.
"""

from __future__ import annotations

import json
import os
import sys

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_PENSIEVE_DIR = os.path.join(os.path.dirname(_HERE), "scopus", "pensieve")
for _p in (_HERE, _PENSIEVE_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import torch  # noqa: E402
from sim import load_video_sizes  # noqa: E402
from baselines_sim import BolaSim, RobustMpcSim  # noqa: E402
from evaluate import TorchActorPolicy  # noqa: E402
from model import ActorNetwork  # noqa: E402

from precursor_env import PrecursorEnv, load_precursor_traces  # noqa: E402
from precursor_certificate import PrecursorFCABRPolicy  # noqa: E402
from precursor_lcb import load_lcb, cqr_lower_offset  # noqa: E402
from train_precursor_lcb import collect, collection_policies, to_xy, COLLECT_OFFSETS  # noqa: E402
from evaluate_precursor import episode, cert_diag, agg, run, DIFFICULTY, CLIFFS, UNSEEN_OFFSETS  # noqa: E402

DELTAS = [0.10, 0.20, 0.30]
MAX_UPS = [3, 7]
HORIZONS = [1, 2, 3, 4, 5]


def main():
    vs = load_video_sizes()
    # calibration data for CQR retargeting (seed 123, precursor tier)
    traces_cal = load_precursor_traces(allowed_seeds=(123,))
    env_cal = PrecursorEnv(traces_cal, vs, random_start=False, seed=4242)
    rows_cal = collect(env_cal, collection_policies(vs), COLLECT_OFFSETS, 5)
    Xcal, ycal = to_xy(rows_cal, use_precursor=True)

    # selection env: training seeds {7,42,123}, unseen offsets
    traces_sel = load_precursor_traces(allowed_seeds=(7, 42, 123))
    env = PrecursorEnv(traces_sel, vs, random_start=False, seed=4242)

    actor = ActorNetwork()
    actor.load_state_dict(torch.load(os.path.join(_PENSIEVE_DIR, "actor.pt"), map_location="cpu"))
    actor.eval()
    pens = agg(run(env, TorchActorPolicy(actor, True), UNSEEN_OFFSETS))
    print(f"Pensieve on training seeds (offsets {UNSEEN_OFFSETS}): "
          f"QoE={pens['reward_per_chunk']:.3f} rebuf={pens['rebuf_s']:.2f}s Mb/s={pens['mean_bitrate_mbps']:.2f}")

    base = load_lcb(os.path.join(_HERE, "models", "lcb_precursor"), window=8)

    print(f"\n{'delta':>6}{'max_up':>7}{'H':>3}{'QoE':>8}{'rebuf':>8}{'Mb/s':>7}"
          f"{'viol':>7}{'cov':>7}  feasible(rebuf<=Pens & viol<=delta)")
    results = []
    for H in HORIZONS:
        for d in DELTAS:
            q = cqr_lower_offset(base.model, base.scaler, Xcal, ycal, d)
            for mu in MAX_UPS:
                base.q = q
                pol = PrecursorFCABRPolicy(vs, base, horizon=H, max_up=mu)
                eps = run(env, pol, UNSEEN_OFFSETS)
                a = agg(eps)
                diag = cert_diag(eps, H)
                feasible = (a["rebuf_s"] <= pens["rebuf_s"] + 1e-9
                            and diag["violation_rate"] <= d + 1e-9)
                results.append({"delta": d, "max_up": mu, "horizon": H,
                                "qoe": a["reward_per_chunk"], "rebuf": a["rebuf_s"],
                                "mbps": a["mean_bitrate_mbps"],
                                "viol": diag["violation_rate"], "cov": diag["coverage"],
                                "feasible": feasible})
                print(f"{d:>6.2f}{mu:>7}{H:>3}{a['reward_per_chunk']:>8.3f}{a['rebuf_s']:>8.2f}"
                      f"{a['mean_bitrate_mbps']:>7.2f}{diag['violation_rate']:>7.3f}"
                      f"{diag['coverage']:>7.3f}   {feasible}")

    feas = [r for r in results if r["feasible"]]
    pool = feas if feas else results
    best = max(pool, key=lambda r: r["qoe"])
    print(f"\nBEST (max QoE s.t. rebuf<=Pens & viol<=delta): "
          f"delta={best['delta']} max_up={best['max_up']} H={best['horizon']} "
          f"-> QoE={best['qoe']:.3f} rebuf={best['rebuf']:.2f} Mb/s={best['mbps']:.2f} "
          f"viol={best['viol']:.3f}  (Pensieve QoE {pens['reward_per_chunk']:.3f})")
    json.dump({"pensieve_train": pens, "grid": results, "best": best},
              open(os.path.join(_HERE, "select_results.json"), "w"), indent=2, default=float)
    print("wrote select_results.json")


if __name__ == "__main__":
    main()
