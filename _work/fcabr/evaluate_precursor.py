"""
evaluate_precursor.py -- held-out head-to-head for the PRECURSOR-aware FC-ABR.

Protocol == the PoC's (evaluate_fcabr.py / gate_final.py), eval seeds untouched:
  * seed 999 (a TRAIN seed the LCB was NOT fit on), UNSEEN offsets [17,41,73,101],
    n = 40 / policy, byte-identical episodes (PrecursorEnv reproduces ChunkEnv).
  * FC-ABR(precursor-LCB) vs the trained Pensieve vs BOLA vs RobustMPC, scored
    with Pensieve's own linear QoE.
  * Pareto verdict: QoE >= Pensieve AND rebuffer <= Pensieve.
  * Soundness on the cliffs: LCB coverage (realised >= LCB) and certificate
    violation rate (a certified rung that stalled) must be <= delta.
  * Ablation: THR-only-LCB vs PRECURSOR-LCB certificate -- isolates the
    cross-layer information gain.

Harness sanity: reproduces Pensieve's recorded gate QoE to the digit.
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

from sim import (StateBuilder, load_video_sizes, linear_qoe,  # noqa: E402
                 VIDEO_BIT_RATE_KBPS, M_IN_K)
from baselines_sim import BolaSim, RobustMpcSim  # noqa: E402
from evaluate import TorchActorPolicy  # noqa: E402
from model import ActorNetwork  # noqa: E402

from precursor_env import PrecursorEnv, load_precursor_traces  # noqa: E402
from precursor_certificate import PrecursorFCABRPolicy  # noqa: E402
from precursor_lcb import load_lcb  # noqa: E402

DIFFICULTY = {
    "stable_wifi_easy": "easy", "office_wifi_easy": "easy",
    "fake_recovery_mobile": "medium", "wifi_roam_congested_ap": "medium",
    "lte_5g_handover": "medium", "home_evening_mild_congestion": "medium",
    "stadium_congestion_collapse": "hard", "starlink_obstruction_cluster": "hard",
    "dsl_crosstalk_retrain": "hard", "train_tunnel_fades": "hard",
}
CLIFFS = {"lte_5g_handover", "starlink_obstruction_cluster",
          "dsl_crosstalk_retrain", "train_tunnel_fades", "wifi_roam_congested_ap"}
UNSEEN_OFFSETS = [17, 41, 73, 101]
REBUF_TOL = 1e-3


def episode(env, policy, trace_idx, start_ptr=0):
    env.reset(trace_idx=trace_idx, start_ptr=start_ptr)
    sb = StateBuilder()
    state = sb.reset()
    if hasattr(policy, "reset"):
        policy.reset()
    last_quality = 0
    total_reward = total_rebuf = total_bitrate = 0.0
    switches = 0
    per_chunk = []
    obs = {"delay": 0.0, "sleep": 0.0, "buffer": 0.0, "rebuf": 0.0,
           "chunk_size": 0.0, "next_chunk_sizes": env.video_sizes[:, 0].copy(),
           "end_of_video": False, "chunks_remaining": env.total_chunks}
    k = 0
    while True:
        quality = int(policy(state, obs, last_quality))
        obs = env.step(quality)
        r = linear_qoe(quality, last_quality, obs["rebuf"])
        total_reward += r
        total_rebuf += obs["rebuf"]
        total_bitrate += VIDEO_BIT_RATE_KBPS[quality] / M_IN_K
        if quality != last_quality:
            switches += 1
        g = obs["tel"]["g_bps"] if "tel" in obs else None
        per_chunk.append({"k": k, "quality": quality, "rebuf": float(obs["rebuf"]),
                          "buffer_after": float(obs["buffer"]),
                          "g_bps": float(g) if g is not None else None})
        state = sb.update(quality, obs)
        last_quality = quality
        k += 1
        if obs["end_of_video"]:
            break
    n = len(per_chunk)
    out = {"reward_per_chunk": total_reward / n, "rebuf_s": total_rebuf,
           "mean_bitrate_mbps": total_bitrate / n, "switches": switches,
           "chunks": n, "per_chunk": per_chunk}
    if hasattr(policy, "log"):
        out["cert_log"] = [dict(e) for e in policy.log]
    return out


def cert_diag(eps, horizon):
    """Coverage (next-chunk AND horizon-min) + certificate violation rate."""
    n_mid = viol = 0
    cov_ok = cov_tot = 0
    hcov_ok = hcov_tot = 0
    startup = mid = 0.0
    for ep in eps:
        pc = ep["per_chunk"]
        log = {e["i"]: e for e in ep.get("cert_log", [])}
        g = [c["g_bps"] for c in pc]
        for j, c in enumerate(pc):
            k = c["k"]
            if k == 0:
                startup += c["rebuf"]
                continue
            n_mid += 1
            if c["rebuf"] > REBUF_TOL:
                viol += 1
                mid += c["rebuf"]
            lg = log.get(k)
            lcb = lg.get("bw_lcb_bps") if lg else None
            if lcb and c["g_bps"]:
                cov_tot += 1
                if c["g_bps"] + 1e-6 >= lcb:
                    cov_ok += 1
                # horizon-min coverage: realised min over the next H chunks
                fut = [x for x in g[j:j + horizon] if x is not None]
                if fut:
                    hcov_tot += 1
                    if min(fut) + 1e-6 >= lcb:
                        hcov_ok += 1
    return {"mid_chunks": n_mid, "violations": viol,
            "violation_rate": (viol / n_mid) if n_mid else 0.0,
            "coverage": (cov_ok / cov_tot) if cov_tot else float("nan"),
            "coverage_n": cov_tot,
            "horizon_coverage": (hcov_ok / hcov_tot) if hcov_tot else float("nan"),
            "startup_rebuf_s": startup, "mid_rebuf_s": mid}


def agg(recs):
    return {"reward_per_chunk": float(np.mean([r["reward_per_chunk"] for r in recs])),
            "rebuf_s": float(np.mean([r["rebuf_s"] for r in recs])),
            "mean_bitrate_mbps": float(np.mean([r["mean_bitrate_mbps"] for r in recs])),
            "switches": float(np.mean([r["switches"] for r in recs])),
            "n": len(recs)}


def per_trace(recs):
    out = {}
    for nm in sorted({r["trace"] for r in recs},
                     key=lambda n: (DIFFICULTY.get(n, "?"), n)):
        sel = [r for r in recs if r["trace"] == nm]
        out[nm] = {"difficulty": DIFFICULTY.get(nm, "?"),
                   "reward_per_chunk": float(np.mean([r["reward_per_chunk"] for r in sel])),
                   "rebuf_s": float(np.mean([r["rebuf_s"] for r in sel])),
                   "mean_bitrate_mbps": float(np.mean([r["mean_bitrate_mbps"] for r in sel]))}
    return out


def run(env, policy, offsets):
    eps = []
    for i, tr in enumerate(env.traces):
        for off in offsets:
            ep = episode(env, policy, i, start_ptr=off)
            ep["trace"] = tr.name
            ep["difficulty"] = DIFFICULTY.get(tr.name, "?")
            eps.append(ep)
    return eps


def cliff_coverage_by_profile(eps, horizon):
    out = {}
    for nm in sorted({e["trace"] for e in eps}):
        sel = [e for e in eps if e["trace"] == nm]
        d = cert_diag(sel, horizon)
        out[nm] = {"coverage": d["coverage"], "horizon_coverage": d["horizon_coverage"],
                   "violation_rate": d["violation_rate"], "rebuf_mid_s": d["mid_rebuf_s"]}
    return out


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", default=os.path.join(_HERE, "models"))
    ap.add_argument("--delta", type=float, default=0.1)
    ap.add_argument("--horizon", type=int, default=5)
    ap.add_argument("--max_up", type=int, default=1)
    ap.add_argument("--out", default=os.path.join(_HERE, "poc2_results.json"))
    args = ap.parse_args()

    vs = load_video_sizes()
    actor = ActorNetwork()
    actor.load_state_dict(torch.load(os.path.join(_PENSIEVE_DIR, "actor.pt"), map_location="cpu"))
    actor.eval()

    traces = load_precursor_traces(allowed_seeds=(999,))
    env = PrecursorEnv(traces, vs, random_start=False, seed=4242)

    lcb_prec = load_lcb(os.path.join(args.models, "lcb_precursor"), window=8)
    lcb_thr = load_lcb(os.path.join(args.models, "lcb_thr"), window=8)

    fc_prec = PrecursorFCABRPolicy(vs, lcb_prec, horizon=args.horizon, max_up=args.max_up)
    fc_thr = PrecursorFCABRPolicy(vs, lcb_thr, horizon=args.horizon, max_up=args.max_up)

    rosters = {
        "fcabr_precursor": run(env, fc_prec, UNSEEN_OFFSETS),
        "fcabr_thr": run(env, fc_thr, UNSEEN_OFFSETS),
        "pensieve": run(env, TorchActorPolicy(actor, True), UNSEEN_OFFSETS),
        "bola": run(env, BolaSim(buf_high_s=15.0), UNSEEN_OFFSETS),
        "robust_mpc": run(env, RobustMpcSim(vs, horizon=5), UNSEEN_OFFSETS),
    }

    pens = agg(rosters["pensieve"])
    report = {"delta": args.delta, "horizon": args.horizon, "max_up": args.max_up,
              "offsets": UNSEEN_OFFSETS, "seed": 999}
    summary = {}
    print("=" * 104)
    print(f"HELD-OUT HEADLINE  seed 999, unseen offsets {UNSEEN_OFFSETS}, n=40/policy "
          f"(delta={args.delta}, H={args.horizon})")
    print("=" * 104)
    print(f"{'policy':<18}{'QoE/chk':>9}{'rebuf s':>9}{'Mb/s':>7}{'sw':>6}"
          f"{'cov':>7}{'hcov':>7}{'viol':>7}{'rbf E/M/H':>16}  Pareto>Pens")
    for name in ("pensieve", "fcabr_precursor", "fcabr_thr", "bola", "robust_mpc"):
        eps = rosters[name]
        a = agg(eps)
        bd = {t: float(np.mean([e["rebuf_s"] for e in eps if e["difficulty"] == t]))
              for t in ("easy", "medium", "hard")}
        cov = hcov = viol = None
        pareto = ""
        if name.startswith("fcabr"):
            d = cert_diag(eps, args.horizon)
            cov, hcov, viol = d["coverage"], d["horizon_coverage"], d["violation_rate"]
            pareto = str(bool(a["reward_per_chunk"] >= pens["reward_per_chunk"]
                              and a["rebuf_s"] <= pens["rebuf_s"] + 1e-9))
        summary[name] = {"agg": a, "by_diff": bd,
                         "coverage": cov, "horizon_coverage": hcov, "violation_rate": viol,
                         "pareto": pareto}
        cs = f"{cov:.3f}" if cov is not None else ""
        hs = f"{hcov:.3f}" if hcov is not None else ""
        vs_ = f"{viol:.3f}" if viol is not None else ""
        print(f"{name:<18}{a['reward_per_chunk']:>9.3f}{a['rebuf_s']:>9.2f}"
              f"{a['mean_bitrate_mbps']:>7.2f}{a['switches']:>6.1f}"
              f"{cs:>7}{hs:>7}{vs_:>7}"
              f"{bd['easy']:>5.2f}/{bd['medium']:.2f}/{bd['hard']:.2f}   {pareto}")

    # Per-trace: precursor FC-ABR vs Pensieve
    print("\nPer-trace: FC-ABR(precursor) vs Pensieve")
    print(f"  {'trace':<32}{'diff':>7}{'FCABR QoE/Mbps/rbf':>22}{'Pensieve QoE/Mbps/rbf':>24}  win")
    ptf = per_trace(rosters["fcabr_precursor"])
    ptp = per_trace(rosters["pensieve"])
    wins = 0
    cliff_wins = 0
    for nm in sorted(ptf, key=lambda n: (DIFFICULTY.get(n, "?"), n)):
        a, b = ptf[nm], ptp[nm]
        w = a["reward_per_chunk"] >= b["reward_per_chunk"]
        wins += int(w)
        if nm in CLIFFS:
            cliff_wins += int(w)
        print(f"  {nm:<32}{a['difficulty']:>7}"
              f"{a['reward_per_chunk']:>8.2f}{a['mean_bitrate_mbps']:>7.2f}{a['rebuf_s']:>6.2f}"
              f"{b['reward_per_chunk']:>10.2f}{b['mean_bitrate_mbps']:>7.2f}{b['rebuf_s']:>6.2f}"
              f"   {'FC-ABR' if w else 'Pensieve'}")
    print(f"  FC-ABR(precursor) wins {wins}/10 on QoE ({cliff_wins}/5 on the cliffs)")

    # Per-cliff soundness, precursor vs thr
    print("\nPer-cliff LCB coverage / certificate violation (precursor vs thr-only):")
    cc_prec = cliff_coverage_by_profile([e for e in rosters["fcabr_precursor"] if e["trace"] in CLIFFS], args.horizon)
    cc_thr = cliff_coverage_by_profile([e for e in rosters["fcabr_thr"] if e["trace"] in CLIFFS], args.horizon)
    print(f"  {'cliff':<34}{'prec cov':>9}{'prec viol':>10}{'thr cov':>9}{'thr viol':>9}")
    for nm in sorted(CLIFFS):
        p, t = cc_prec.get(nm, {}), cc_thr.get(nm, {})
        print(f"  {nm:<34}{p.get('coverage', float('nan')):>9.3f}"
              f"{p.get('violation_rate', float('nan')):>10.3f}"
              f"{t.get('coverage', float('nan')):>9.3f}{t.get('violation_rate', float('nan')):>9.3f}")

    report["summary"] = summary
    report["wins_vs_pensieve"] = wins
    report["cliff_wins_vs_pensieve"] = cliff_wins
    report["per_trace"] = {"fcabr_precursor": ptf, "pensieve": ptp,
                           "fcabr_thr": per_trace(rosters["fcabr_thr"]),
                           "bola": per_trace(rosters["bola"]),
                           "robust_mpc": per_trace(rosters["robust_mpc"])}
    report["cliff_coverage"] = {"precursor": cc_prec, "thr": cc_thr}

    # Aggregate Pareto verdict
    fp = summary["fcabr_precursor"]["agg"]
    report["pareto_precursor"] = {
        "fcabr_qoe": fp["reward_per_chunk"], "pensieve_qoe": pens["reward_per_chunk"],
        "fcabr_rebuf": fp["rebuf_s"], "pensieve_rebuf": pens["rebuf_s"],
        "qoe_ge": fp["reward_per_chunk"] >= pens["reward_per_chunk"],
        "rebuf_le": fp["rebuf_s"] <= pens["rebuf_s"] + 1e-9,
        "pareto_dominates": bool(fp["reward_per_chunk"] >= pens["reward_per_chunk"]
                                 and fp["rebuf_s"] <= pens["rebuf_s"] + 1e-9)}

    # Harness sanity vs recorded Pensieve gate
    gate_path = os.path.join(_PENSIEVE_DIR, "gate_final.json")
    if os.path.exists(gate_path):
        g = json.load(open(gate_path))
        rec = g["unseen"]["aggregate"]["pensieve_trained"]["reward_per_chunk"]
        report["harness_sanity"] = {"recorded": rec, "reproduced": pens["reward_per_chunk"],
                                    "match": abs(rec - pens["reward_per_chunk"]) < 1e-6}

    pv = report["pareto_precursor"]
    print("\n" + "=" * 104)
    print(f"AGGREGATE PARETO (precursor):  QoE {pv['fcabr_qoe']:.3f} vs Pensieve {pv['pensieve_qoe']:.3f} "
          f"({'>=' if pv['qoe_ge'] else '<'}),  rebuf {pv['fcabr_rebuf']:.2f}s vs {pv['pensieve_rebuf']:.2f}s "
          f"({'<=' if pv['rebuf_le'] else '>'})")
    print(f"  PARETO-DOMINATES PENSIEVE: {pv['pareto_dominates']}")
    if "harness_sanity" in report:
        hs = report["harness_sanity"]
        print(f"  HARNESS SANITY: reproduced Pensieve {hs['reproduced']:.6f} vs recorded "
              f"{hs['recorded']:.6f} -> {'MATCH' if hs['match'] else 'MISMATCH'}")

    json.dump(report, open(args.out, "w"), indent=2, default=float)
    print(f"\nwrote {args.out}")


if __name__ == "__main__":
    main()
