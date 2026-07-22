"""
headline_precursor.py -- comprehensive HELD-OUT result (seed 999, unseen offsets)
for the precursor-aware FC-ABR: the horizon x delta frontier, the training-frozen
headline config, per-profile detail, and the precursor-vs-throughput ablation.

delta is retargeted via CQR from the single trained head (marginal coverage 1-delta
holds for any target); the calibration set is seed {123} only. The head-to-head
config (delta,H,max_up) was frozen on TRAINING seeds by select_precursor.py; here
it is applied unchanged to the untouched seed 999.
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

from sim import load_video_sizes  # noqa: E402
from baselines_sim import BolaSim, RobustMpcSim  # noqa: E402
from evaluate import TorchActorPolicy  # noqa: E402
from model import ActorNetwork  # noqa: E402

from precursor_env import PrecursorEnv, load_precursor_traces  # noqa: E402
from precursor_certificate import PrecursorFCABRPolicy  # noqa: E402
from precursor_lcb import load_lcb, cqr_lower_offset  # noqa: E402
from train_precursor_lcb import collect, collection_policies, to_xy, COLLECT_OFFSETS  # noqa: E402
from evaluate_precursor import (episode, cert_diag, agg, per_trace, run,  # noqa: E402
                                DIFFICULTY, CLIFFS, UNSEEN_OFFSETS,
                                cliff_coverage_by_profile)

# training-frozen headline (from select_precursor.py: max QoE s.t. feasible)
HEADLINE = dict(delta=0.30, horizon=1, max_up=7)
# strong multi-step-guarantee operating point (0 mid-play violations on training)
GUARANTEE = dict(delta=0.20, horizon=5, max_up=3)


def retarget(lcb, Xcal, ycal, delta):
    lcb.q = cqr_lower_offset(lcb.model, lcb.scaler, Xcal, ycal, delta)
    return lcb


def main():
    vs = load_video_sizes()
    actor = ActorNetwork()
    actor.load_state_dict(torch.load(os.path.join(_PENSIEVE_DIR, "actor.pt"), map_location="cpu"))
    actor.eval()

    # calibration data (seed 123) for CQR retargeting
    env_cal = PrecursorEnv(load_precursor_traces(allowed_seeds=(123,)), vs,
                           random_start=False, seed=4242)
    rows_cal = collect(env_cal, collection_policies(vs), COLLECT_OFFSETS, 5)
    Xp, yp = to_xy(rows_cal, use_precursor=True)
    Xt, yt = to_xy(rows_cal, use_precursor=False)

    # held-out env: seed 999 (never seen by the LCB)
    env = PrecursorEnv(load_precursor_traces(allowed_seeds=(999,)), vs,
                       random_start=False, seed=4242)

    lcb_p = load_lcb(os.path.join(_HERE, "models", "lcb_precursor"), window=8)
    lcb_t = load_lcb(os.path.join(_HERE, "models", "lcb_thr"), window=8)

    # ---- references (once) ----
    pens = run(env, TorchActorPolicy(actor, True), UNSEEN_OFFSETS)
    bola = run(env, BolaSim(buf_high_s=15.0), UNSEEN_OFFSETS)
    mpc = run(env, RobustMpcSim(vs, horizon=5), UNSEEN_OFFSETS)
    A_pens, A_bola, A_mpc = agg(pens), agg(bola), agg(mpc)

    print("=" * 92)
    print(f"HELD-OUT (seed 999, offsets {UNSEEN_OFFSETS}, n=40/policy) -- reference policies")
    print("=" * 92)
    for nm, a in (("pensieve", A_pens), ("bola", A_bola), ("robust_mpc", A_mpc)):
        print(f"  {nm:<12} QoE={a['reward_per_chunk']:.3f}  rebuf={a['rebuf_s']:.2f}s  "
              f"Mb/s={a['mean_bitrate_mbps']:.2f}  sw={a['switches']:.1f}")

    # ---- precursor frontier: delta x H (max_up=7) ----
    print("\n" + "=" * 92)
    print("PRECURSOR-LCB CERTIFICATE FRONTIER on held-out seed 999 (max_up=7)")
    print("  (Pensieve QoE {:.3f} / rebuf {:.2f}s / {:.2f} Mb/s)".format(
        A_pens["reward_per_chunk"], A_pens["rebuf_s"], A_pens["mean_bitrate_mbps"]))
    print("=" * 92)
    print(f"{'delta':>6}{'H':>3}{'QoE':>8}{'rebuf':>8}{'Mb/s':>7}{'viol':>7}{'cov':>7}"
          f"{'hcov':>7}{'wins/10':>9}{'cliffW/5':>9}  Pareto>Pens")
    frontier = []
    for delta in (0.10, 0.20, 0.30):
        retarget(lcb_p, Xp, yp, delta)
        for H in (1, 2, 3, 5):
            pol = PrecursorFCABRPolicy(vs, lcb_p, horizon=H, max_up=7)
            eps = run(env, pol, UNSEEN_OFFSETS)
            a = agg(eps)
            d = cert_diag(eps, H)
            ptf = per_trace(eps)
            ptp = per_trace(pens)
            wins = sum(int(ptf[n]["reward_per_chunk"] >= ptp[n]["reward_per_chunk"]) for n in ptf)
            cwins = sum(int(ptf[n]["reward_per_chunk"] >= ptp[n]["reward_per_chunk"])
                        for n in ptf if n in CLIFFS)
            par = bool(a["reward_per_chunk"] >= A_pens["reward_per_chunk"]
                       and a["rebuf_s"] <= A_pens["rebuf_s"] + 1e-9)
            frontier.append({"delta": delta, "H": H, **a, "viol": d["violation_rate"],
                             "cov": d["coverage"], "hcov": d["horizon_coverage"],
                             "wins": wins, "cliff_wins": cwins, "pareto": par})
            print(f"{delta:>6.2f}{H:>3}{a['reward_per_chunk']:>8.3f}{a['rebuf_s']:>8.2f}"
                  f"{a['mean_bitrate_mbps']:>7.2f}{d['violation_rate']:>7.3f}"
                  f"{d['coverage']:>7.3f}{d['horizon_coverage']:>7.3f}{wins:>9}{cwins:>9}   {par}")

    # ---- frozen headline config + per-profile + ablation ----
    def full(cfg, lcb, X, y, tag):
        retarget(lcb, X, y, cfg["delta"])
        pol = PrecursorFCABRPolicy(vs, lcb, horizon=cfg["horizon"], max_up=cfg["max_up"])
        eps = run(env, pol, UNSEEN_OFFSETS)
        return eps, agg(eps), cert_diag(eps, cfg["horizon"])

    print("\n" + "=" * 92)
    print(f"FROZEN HEADLINE (training-selected): precursor {HEADLINE}")
    print("=" * 92)
    eps_h, a_h, d_h = full(HEADLINE, lcb_p, Xp, yp, "headline")
    eps_g, a_g, d_g = full(GUARANTEE, lcb_p, Xp, yp, "guarantee")
    # throughput-only ablation at BOTH configs
    eps_ht, a_ht, d_ht = full(HEADLINE, lcb_t, Xt, yt, "headline_thr")
    eps_gt, a_gt, d_gt = full(GUARANTEE, lcb_t, Xt, yt, "guarantee_thr")

    print(f"  {'config':<26}{'QoE':>8}{'rebuf':>8}{'Mb/s':>7}{'viol':>7}{'cov':>7}")
    for tag, a, d in (("precursor "+str(HEADLINE), a_h, d_h),
                      ("thr-only  "+str(HEADLINE), a_ht, d_ht),
                      ("precursor "+str(GUARANTEE), a_g, d_g),
                      ("thr-only  "+str(GUARANTEE), a_gt, d_gt)):
        print(f"  {tag:<26}{a['reward_per_chunk']:>8.3f}{a['rebuf_s']:>8.2f}"
              f"{a['mean_bitrate_mbps']:>7.2f}{d['violation_rate']:>7.3f}{d['coverage']:>7.3f}")

    print(f"\n  Per-profile: precursor headline {HEADLINE} vs Pensieve")
    print(f"  {'trace':<32}{'diff':>7}{'FC QoE/Mbps/rbf':>20}{'Pens QoE/Mbps/rbf':>21}  win")
    ptf, ptp = per_trace(eps_h), per_trace(pens)
    wins = cwins = 0
    for nm in sorted(ptf, key=lambda n: (DIFFICULTY.get(n, "?"), n)):
        a, b = ptf[nm], ptp[nm]
        w = a["reward_per_chunk"] >= b["reward_per_chunk"]
        wins += int(w); cwins += int(w and nm in CLIFFS)
        print(f"  {nm:<32}{a['difficulty']:>7}"
              f"{a['reward_per_chunk']:>7.2f}{a['mean_bitrate_mbps']:>6.2f}{a['rebuf_s']:>6.2f}"
              f"{b['reward_per_chunk']:>9.2f}{b['mean_bitrate_mbps']:>6.2f}{b['rebuf_s']:>6.2f}"
              f"   {'FC-ABR' if w else 'Pensieve'}")
    print(f"  wins {wins}/10 ({cwins}/5 cliffs)")

    print("\n  Per-cliff coverage / violation: precursor vs thr-only (headline config)")
    cc_p = cliff_coverage_by_profile([e for e in eps_h if e["trace"] in CLIFFS], HEADLINE["horizon"])
    cc_t = cliff_coverage_by_profile([e for e in eps_ht if e["trace"] in CLIFFS], HEADLINE["horizon"])
    print(f"  {'cliff':<34}{'prec cov':>9}{'prec viol':>10}{'thr cov':>9}{'thr viol':>9}")
    for nm in sorted(CLIFFS):
        p, t = cc_p.get(nm, {}), cc_t.get(nm, {})
        print(f"  {nm:<34}{p.get('coverage', float('nan')):>9.3f}{p.get('violation_rate', float('nan')):>10.3f}"
              f"{t.get('coverage', float('nan')):>9.3f}{t.get('violation_rate', float('nan')):>9.3f}")

    # harness sanity
    gate = json.load(open(os.path.join(_PENSIEVE_DIR, "gate_final.json")))
    rec = gate["unseen"]["aggregate"]["pensieve_trained"]["reward_per_chunk"]
    match = abs(rec - A_pens["reward_per_chunk"]) < 1e-6
    print(f"\n  HARNESS SANITY: reproduced Pensieve {A_pens['reward_per_chunk']:.6f} vs "
          f"recorded {rec:.6f} -> {'MATCH' if match else 'MISMATCH'}")

    out = {
        "references": {"pensieve": A_pens, "bola": A_bola, "robust_mpc": A_mpc},
        "frontier": frontier,
        "headline_cfg": HEADLINE, "guarantee_cfg": GUARANTEE,
        "headline": {"precursor": {"agg": a_h, "diag": d_h},
                     "thr": {"agg": a_ht, "diag": d_ht},
                     "per_profile": {"fcabr": ptf, "pensieve": ptp},
                     "wins": wins, "cliff_wins": cwins},
        "guarantee": {"precursor": {"agg": a_g, "diag": d_g},
                      "thr": {"agg": a_gt, "diag": d_gt}},
        "cliff_coverage_headline": {"precursor": cc_p, "thr": cc_t},
        "harness_sanity": {"recorded": rec, "reproduced": A_pens["reward_per_chunk"], "match": match},
    }
    json.dump(out, open(os.path.join(_HERE, "poc2_results.json"), "w"), indent=2, default=float)
    print("\nwrote poc2_results.json")


if __name__ == "__main__":
    main()
