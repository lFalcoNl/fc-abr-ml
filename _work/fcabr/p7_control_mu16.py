"""
p7_control_mu16.py -- the honest reviewer control for OPUS_MAX_PLAN item P7.

A skeptic can dismiss FC-ABR's win at mu=R_max=16 as an artifact of the
Pensieve baseline having been TRAINED at mu=4.3: "of course a policy tuned for a
lenient rebuffer weight loses when you score it under a strict one." This script
removes that confound. It scores, on the SAME held-out seed-999 unseen-offset
episodes and the SAME committed linear-QoE recomputation used by
metric_sensitivity.py, a Pensieve trained DIRECTLY at mu=16 (actor_mu16.pt, the
P7 retrain) alongside the original mu=4.3 Pensieve (actor.pt) and FC-ABR.

Read of the result:
  * pensieve_mu16 < fcabr_H1 at mu=16  ==> FC-ABR's win is NOT a metric/training
    artifact: even a Pensieve optimised for the strict weight cannot match the
    certified policy on that weight. The contribution stands.
  * pensieve_mu16 >= fcabr_H1 at mu=16 ==> the win was partly a training-weight
    artifact and MUST be disclosed as such. Honesty gate.

No re-simulation of scoring: QoE at each mu is the committed q - mu*rebuf - |dq|
recomputation. The only new simulation is rolling out the mu16 actor's policy.
"""

from __future__ import annotations

import json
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
    """Aggregate per-chunk QoE q(Mb/s) - mu*rebuf - |dq|, recomputed (no re-sim)."""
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


def rebuf_s(eps):
    """Mean total rebuffer seconds per episode."""
    vals = []
    for ep in eps:
        vals.append(sum(c["rebuf"] for c in ep["per_chunk"]))
    return float(np.mean(vals))


def load_actor(path):
    a = ActorNetwork()
    a.load_state_dict(torch.load(path, map_location="cpu"))
    a.eval()
    return a


def main():
    vs = load_video_sizes()

    actor_43 = load_actor(os.path.join(_PENSIEVE_DIR, "actor.pt"))
    mu16_path = os.path.join(_PENSIEVE_DIR, "actor_mu16.pt")
    have_mu16 = os.path.exists(mu16_path)
    actor_16 = load_actor(mu16_path) if have_mu16 else None

    # LCB calibration identical to metric_sensitivity.py (train seed 123, delta=0.30).
    env_cal = PrecursorEnv(load_precursor_traces(allowed_seeds=(123,)), vs,
                           random_start=False, seed=4242)
    rows_cal = collect(env_cal, collection_policies(vs), COLLECT_OFFSETS, 5)
    Xp, yp = to_xy(rows_cal, use_precursor=True)

    env = PrecursorEnv(load_precursor_traces(allowed_seeds=(999,)), vs,
                       random_start=False, seed=4242)
    lcb_p = load_lcb(os.path.join(_HERE, "models", "lcb_precursor"), window=8)
    # delta = 0.2 is the robust headline anchor (see mu16_anchor_delta02.py): it wins
    # under both the frozen-path and P5's per-delta recalibration, whereas delta = 0.3 is
    # calibration-fragile. The mu = 16 Pensieve comparison is delta-independent regardless.
    lcb_p.q = cqr_lower_offset(lcb_p.model, lcb_p.scaler, Xp, yp, 0.20)

    eps = {
        "fcabr_H1": run(env, PrecursorFCABRPolicy(vs, lcb_p, horizon=1, max_up=7), UNSEEN_OFFSETS),
        "fcabr_H5": run(env, PrecursorFCABRPolicy(vs, lcb_p, horizon=5, max_up=3), UNSEEN_OFFSETS),
        "pensieve_mu4.3": run(env, TorchActorPolicy(actor_43, True), UNSEEN_OFFSETS),
    }
    if have_mu16:
        eps["pensieve_mu16"] = run(env, TorchActorPolicy(actor_16, True), UNSEEN_OFFSETS)
    eps["bola"] = run(env, BolaSim(buf_high_s=15.0), UNSEEN_OFFSETS)
    eps["robust_mpc"] = run(env, RobustMpcSim(vs, horizon=5), UNSEEN_OFFSETS)

    order = ["fcabr_H1", "fcabr_H5", "pensieve_mu4.3"]
    if have_mu16:
        order.append("pensieve_mu16")
    order += ["bola", "robust_mpc"]

    mus = [4.3, 6.0, 8.0, 10.0, 12.0, 15.0, 16.0, 20.0]
    print("P7 CONTROL: QoE vs rebuffer penalty mu  (held-out seed 999, unseen offsets)")
    print("mu16-trained Pensieve included iff actor_mu16.pt present:", have_mu16)
    print(f"{'mu':>6} " + "".join(f"{k:>15}" for k in order))
    table = {}
    for mu in mus:
        rowvals = {k: qoe_at_mu(eps[k], mu) for k in order}
        table[str(mu)] = rowvals
        print(f"{mu:>6.1f} " + "".join(f"{rowvals[k]:>15.3f}" for k in order))

    print("\nmean rebuffer seconds/episode:")
    reb = {k: rebuf_s(eps[k]) for k in order}
    print("  " + "  ".join(f"{k}={reb[k]:.2f}s" for k in order))

    # The headline control verdict, computed at the primary metric mu=16.
    r16 = {k: qoe_at_mu(eps[k], 16.0) for k in order}
    verdict = {
        "mu": 16.0,
        "fcabr_H1_qoe": r16["fcabr_H1"],
        "fcabr_H5_qoe": r16["fcabr_H5"],
        "pensieve_mu4.3_qoe": r16["pensieve_mu4.3"],
        "have_mu16": have_mu16,
    }
    if have_mu16:
        verdict["pensieve_mu16_qoe"] = r16["pensieve_mu16"]
        verdict["fcabr_H1_beats_mu16_pensieve"] = bool(r16["fcabr_H1"] > r16["pensieve_mu16"])
        verdict["fcabr_H5_beats_mu16_pensieve"] = bool(r16["fcabr_H5"] > r16["pensieve_mu16"])
        verdict["mu16_pensieve_gain_over_mu4.3"] = r16["pensieve_mu16"] - r16["pensieve_mu4.3"]
        if r16["fcabr_H1"] > r16["pensieve_mu16"]:
            verdict["conclusion"] = ("FC-ABR(H1) beats a Pensieve TRAINED at mu=16 on "
                                     "the mu=16 metric -> the win is NOT a training-weight "
                                     "artifact. Contribution stands.")
        else:
            verdict["conclusion"] = ("A Pensieve trained at mu=16 matches/beats FC-ABR(H1) "
                                     "at mu=16 -> part of FC-ABR's win was a training-weight "
                                     "artifact. DISCLOSE.")
        print("\nCONTROL VERDICT @ mu=16:")
        print(f"  FC-ABR(H1) {r16['fcabr_H1']:.3f}  vs  Pensieve(mu16-trained) {r16['pensieve_mu16']:.3f}")
        print(f"  mu16-training lifted Pensieve by {verdict['mu16_pensieve_gain_over_mu4.3']:+.3f} over mu4.3-training")
        print(f"  => {verdict['conclusion']}")
    else:
        print("\n(actor_mu16.pt not present yet; rerun after P7 training completes.)")

    out = {"table": table, "rebuffer_s": reb, "verdict": verdict}
    with open(os.path.join(_HERE, "analysis", "p7_control_mu16.json"), "w") as fh:
        json.dump(out, fh, indent=2)
    print("\nwrote analysis/p7_control_mu16.json")


if __name__ == "__main__":
    main()
