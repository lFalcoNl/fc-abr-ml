"""
metric_sensitivity.py -- is FC-ABR's loss to Pensieve a MECHANISM ceiling or a
METRIC artifact? Sweep the rebuffer penalty mu_rebuf and find where the
never-stall precursor certificate overtakes the stall-trading Pensieve.

The paper's linear QoE (Mao/Yin) uses mu=4.3 Mb/s per rebuffer-second. Under that
weight a policy is rewarded for eating small stalls to hold bitrate. The
certificate refuses. We recompute the SAME held-out episodes' aggregate QoE for a
range of mu (bitrate and smoothness terms unchanged) -- no re-simulation, just
re-scoring -- to locate the crossover.
"""

from __future__ import annotations

import os
import sys

import numpy as np
import torch

_HERE = os.path.dirname(os.path.abspath(__file__))
_PENSIEVE_DIR = os.path.join(os.path.dirname(_HERE), "scopus", "pensieve")
for _p in (_HERE, _PENSIEVE_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from sim import load_video_sizes, VIDEO_BIT_RATE_KBPS, M_IN_K  # noqa: E402
from baselines_sim import BolaSim, RobustMpcSim  # noqa: E402
from evaluate import TorchActorPolicy  # noqa: E402
from model import ActorNetwork  # noqa: E402

from precursor_env import PrecursorEnv, load_precursor_traces  # noqa: E402
from precursor_certificate import PrecursorFCABRPolicy  # noqa: E402
from precursor_lcb import load_lcb, cqr_lower_offset  # noqa: E402
from train_precursor_lcb import collect, collection_policies, to_xy, COLLECT_OFFSETS  # noqa: E402
from evaluate_precursor import episode, run, UNSEEN_OFFSETS  # noqa: E402


def qoe_at_mu(eps, mu):
    """Aggregate per-chunk QoE with q(Mb/s) - mu*rebuf - |dq|, recomputed."""
    vals = []
    for ep in eps:
        pc = ep["per_chunk"]
        tot = 0.0
        prevq = 0
        for c in pc:
            q = VIDEO_BIT_RATE_KBPS[c["quality"]] / M_IN_K
            qp = VIDEO_BIT_RATE_KBPS[prevq] / M_IN_K
            tot += q - mu * c["rebuf"] - abs(q - qp)
            prevq = c["quality"]
        vals.append(tot / len(pc))
    return float(np.mean(vals))


def main():
    vs = load_video_sizes()
    actor = ActorNetwork()
    actor.load_state_dict(torch.load(os.path.join(_PENSIEVE_DIR, "actor.pt"), map_location="cpu"))
    actor.eval()

    env_cal = PrecursorEnv(load_precursor_traces(allowed_seeds=(123,)), vs,
                           random_start=False, seed=4242)
    rows_cal = collect(env_cal, collection_policies(vs), COLLECT_OFFSETS, 5)
    Xp, yp = to_xy(rows_cal, use_precursor=True)

    env = PrecursorEnv(load_precursor_traces(allowed_seeds=(999,)), vs,
                       random_start=False, seed=4242)
    lcb_p = load_lcb(os.path.join(_HERE, "models", "lcb_precursor"), window=8)
    lcb_p.q = cqr_lower_offset(lcb_p.model, lcb_p.scaler, Xp, yp, 0.30)

    eps = {
        "fcabr_H1": run(env, PrecursorFCABRPolicy(vs, lcb_p, horizon=1, max_up=7), UNSEEN_OFFSETS),
        "fcabr_H5": run(env, PrecursorFCABRPolicy(vs, lcb_p, horizon=5, max_up=3), UNSEEN_OFFSETS),
        "pensieve": run(env, TorchActorPolicy(actor, True), UNSEEN_OFFSETS),
        "bola": run(env, BolaSim(buf_high_s=15.0), UNSEEN_OFFSETS),
        "robust_mpc": run(env, RobustMpcSim(vs, horizon=5), UNSEEN_OFFSETS),
    }

    mus = [4.3, 6.0, 8.0, 10.0, 12.0, 15.0, 16.0, 20.0]
    print("QoE vs rebuffer penalty mu  (held-out seed 999, unseen offsets)")
    print(f"{'mu':>6} " + "".join(f"{k:>13}" for k in eps))
    cross_h1 = cross_h5 = None
    for mu in mus:
        row = {k: qoe_at_mu(v, mu) for k, v in eps.items()}
        print(f"{mu:>6.1f} " + "".join(f"{row[k]:>13.3f}" for k in eps))
        if cross_h1 is None and row["fcabr_H1"] >= row["pensieve"]:
            cross_h1 = mu
        if cross_h5 is None and row["fcabr_H5"] >= row["pensieve"]:
            cross_h5 = mu
    print(f"\n  paper metric mu=4.3: Pensieve leads.")
    print(f"  FC-ABR(H1) overtakes Pensieve at mu >= {cross_h1}")
    print(f"  FC-ABR(H5, hard guarantee) overtakes Pensieve at mu >= {cross_h5}")


if __name__ == "__main__":
    main()
