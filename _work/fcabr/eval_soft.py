"""FC-ABR 2.0 experiment 2A: sweep the rebuffer budget tau, held-out seed 999.
Pre-registration: _work/preregistration/p10_soft_certificate.md."""
from __future__ import annotations

import json
import os
import sys

import numpy as np
import torch

_HERE = os.path.dirname(os.path.abspath(__file__))
_PEN = os.path.join(os.path.dirname(_HERE), "scopus", "pensieve")
for _p in (_HERE, _PEN):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from sim import load_video_sizes, VIDEO_BIT_RATE_KBPS, M_IN_K  # noqa: E402
from model import ActorNetwork  # noqa: E402
from evaluate import TorchActorPolicy  # noqa: E402
from precursor_env import PrecursorEnv, load_precursor_traces  # noqa: E402
from precursor_certificate import PrecursorFCABRPolicy  # noqa: E402
from precursor_lcb import load_lcb, cqr_lower_offset  # noqa: E402
from train_precursor_lcb import collect, collection_policies, to_xy, COLLECT_OFFSETS  # noqa: E402
from evaluate_precursor import run, UNSEEN_OFFSETS  # noqa: E402
from soft_certificate import SoftPrecursorFCABRPolicy  # noqa: E402

DELTA = 0.20
TAUS = [0.0, 0.25, 0.5, 1.0, 2.0]


def qoe(eps, mu):
    out = []
    for ep in eps:
        pc = ep["per_chunk"]; t = 0.0; pq = 0
        for c in pc:
            q = VIDEO_BIT_RATE_KBPS[c["quality"]] / M_IN_K
            qp = VIDEO_BIT_RATE_KBPS[pq] / M_IN_K
            t += q - mu * c["rebuf"] - abs(q - qp); pq = c["quality"]
        out.append(t / len(pc))
    return float(np.mean(out))


def rb(eps):
    return float(np.mean([sum(c["rebuf"] for c in ep["per_chunk"]) for ep in eps]))


def mbps(eps):
    return float(np.mean([np.mean([VIDEO_BIT_RATE_KBPS[c["quality"]] / M_IN_K for c in ep["per_chunk"]]) for ep in eps]))


def main():
    vs = load_video_sizes()
    env_cal = PrecursorEnv(load_precursor_traces(allowed_seeds=(123,)), vs, random_start=False, seed=4242)
    rows = collect(env_cal, collection_policies(vs), COLLECT_OFFSETS, 5)
    Xp, yp = to_xy(rows, use_precursor=True)
    env = PrecursorEnv(load_precursor_traces(allowed_seeds=(999,)), vs, random_start=False, seed=4242)
    lcb = load_lcb(os.path.join(_HERE, "models", "lcb_precursor"), window=8)
    lcb.q = cqr_lower_offset(lcb.model, lcb.scaler, Xp, yp, DELTA)

    # sanity: tau=0 must equal the hard FC-ABR
    hard = run(env, PrecursorFCABRPolicy(vs, lcb, horizon=1, max_up=7), UNSEEN_OFFSETS)
    soft0 = run(env, SoftPrecursorFCABRPolicy(vs, lcb, horizon=1, max_up=7, tau=0.0), UNSEEN_OFFSETS)
    sanity = abs(qoe(hard, 16.0) - qoe(soft0, 16.0))
    print(f"SANITY tau=0 vs hard FC-ABR H1: |dQoE@16| = {sanity:.4f} (must be ~0)")

    actor = ActorNetwork()
    actor.load_state_dict(torch.load(os.path.join(_PEN, "actor.pt"), map_location="cpu"))
    actor.eval()
    pen = run(env, TorchActorPolicy(actor, True), UNSEEN_OFFSETS)
    print(f"Pensieve ref: QoE@16 {qoe(pen,16.0):.3f}  rebuf {rb(pen):.3f}  Mb/s {mbps(pen):.2f}")

    out = {"delta": DELTA, "taus": TAUS, "sanity_tau0_dqoe": sanity,
           "pensieve": {"qoe16": qoe(pen, 16.0), "rebuf_s": rb(pen), "mbps": mbps(pen)}, "sweep": {}}
    for H, mu_up in [(1, 7), (5, 3)]:
        print(f"\n--- soft certificate, H={H}, max_up={mu_up}, delta={DELTA} (seed 999, n=40) ---")
        print(f"{'tau':>5} {'QoE@16':>8} {'QoE@4.3':>8} {'rebuf_s':>8} {'Mb/s':>6} {'dQoE16_vs_tau0':>15}")
        base16 = None
        for tau in TAUS:
            eps = run(env, SoftPrecursorFCABRPolicy(vs, lcb, horizon=H, max_up=mu_up, tau=tau), UNSEEN_OFFSETS)
            q16 = qoe(eps, 16.0); q43 = qoe(eps, 4.3); r = rb(eps); m = mbps(eps)
            if base16 is None:
                base16 = q16
            print(f"{tau:>5.2f} {q16:>8.3f} {q43:>8.3f} {r:>8.3f} {m:>6.2f} {q16-base16:>15.3f}")
            out["sweep"][f"H{H}_tau{tau}"] = {"qoe16": round(q16, 4), "qoe43": round(q43, 4),
                                              "rebuf_s": round(r, 4), "mbps": round(m, 3),
                                              "dqoe16_vs_tau0": round(q16 - base16, 4)}
    with open(os.path.join(_HERE, "analysis", "soft_certificate_sweep.json"), "w") as fh:
        json.dump(out, fh, indent=2)
    print("\nwrote analysis/soft_certificate_sweep.json")


if __name__ == "__main__":
    main()
