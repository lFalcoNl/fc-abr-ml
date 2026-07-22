"""
evaluate_fcabr.py -- de-risk FC-ABR in the Ф1 chunk simulator BEFORE any browser
rebuild.

What it does
------------
1. CALIBRATION (training seeds {7,42,123} only -- eval seeds are forbidden and
   seed 999 is reserved for the head-to-head): sweep the LCB risk level delta and
   the horizon H, measuring for each configuration
      * LCB coverage         P(realised tp >= LCB in force)  -> target 1 - delta
      * violation rate       fraction of mid-play chunks where a CERTIFIED rung
                             actually stalled                -> must be <= delta
      * mean bitrate / rebuffer / QoE
   and pick a single (delta, H) that is sound (violation ~ 0) without being
   needlessly conservative.

2. HEADLINE (seed 999, UNSEEN offsets [17,41,73,101] -- byte-identical to
   Pensieve's own final gate, same env seed 4242): FC-ABR vs the trained
   Pensieve vs BOLA vs RobustMPC on the 10 profiles, scored with Pensieve's own
   linear QoE (q - 4.3*rebuf - |dq|). Prints the per-profile table, the
   aggregate, and the Pareto verdict (QoE >= Pensieve AND rebuffer <= Pensieve).
   Re-checks Pensieve's aggregate against the recorded gate as a harness sanity
   check.

3. SOUNDNESS: empirical certificate-violation rate on the headline set, and the
   delta sensitivity table.

No training seed other than {7,42,123} feeds calibration; the frozen (delta,H) is
then applied unchanged to seed 999. Nothing is committed.
"""

from __future__ import annotations

import argparse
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

from sim import (  # noqa: E402
    ChunkEnv, StateBuilder, load_traces, load_video_sizes, linear_qoe,
    VIDEO_BIT_RATE_KBPS, M_IN_K, A_DIM, SEGMENT_DURATION_S,
)
from baselines_sim import BolaSim, RobustMpcSim  # noqa: E402
from evaluate import TorchActorPolicy  # noqa: E402
from model import ActorNetwork  # noqa: E402

from certificate import FCABRPolicy  # noqa: E402

# Same difficulty labelling and unseen offsets as gate_final.py.
DIFFICULTY = {
    "stable_wifi_easy": "easy", "office_wifi_easy": "easy",
    "fake_recovery_mobile": "medium", "wifi_roam_congested_ap": "medium",
    "lte_5g_handover": "medium", "home_evening_mild_congestion": "medium",
    "stadium_congestion_collapse": "hard", "starlink_obstruction_cluster": "hard",
    "dsl_crosstalk_retrain": "hard", "train_tunnel_fades": "hard",
}
UNSEEN_OFFSETS = [17, 41, 73, 101]
SELECTION_OFFSETS = [0]
CALIB_SEEDS = (7, 42, 123)
HEADLINE_SEED = (999,)
REBUF_TOL = 1e-3          # a stall is counted above 1 ms of rebuffer


# --------------------------------------------------------------------------- #
# Instrumented episode driver (mirrors sim.run_episode, adds per-chunk records)
# --------------------------------------------------------------------------- #

def instrumented_episode(env: ChunkEnv, policy, trace_idx: int, start_ptr: int = 0) -> dict:
    env.reset(trace_idx=trace_idx, start_ptr=start_ptr)
    sb = StateBuilder()
    state = sb.reset()
    if hasattr(policy, "reset"):
        policy.reset()

    last_quality = 0
    total_reward = total_rebuf = total_bitrate = 0.0
    switches = 0
    per_chunk = []
    obs = {
        "delay": 0.0, "sleep": 0.0, "buffer": 0.0, "rebuf": 0.0,
        "chunk_size": 0.0,
        "next_chunk_sizes": env.video_sizes[:, 0].copy(),
        "end_of_video": False, "chunks_remaining": env.total_chunks,
    }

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
        realized_tp = (obs["chunk_size"] * 8.0 / obs["delay"]) if obs["delay"] > 0 else None
        per_chunk.append({
            "k": k,
            "quality": quality,
            "rebuf": float(obs["rebuf"]),
            "buffer_after": float(obs["buffer"]),
            "delay": float(obs["delay"]),
            "realized_tp_bps": float(realized_tp) if realized_tp is not None else None,
        })
        state = sb.update(quality, obs)
        last_quality = quality
        k += 1
        if obs["end_of_video"]:
            break

    n = len(per_chunk)
    out = {
        "reward_total": total_reward,
        "reward_per_chunk": total_reward / n,
        "rebuf_s": total_rebuf,
        "mean_bitrate_mbps": total_bitrate / n,
        "switches": switches,
        "chunks": n,
        "per_chunk": per_chunk,
    }
    # Attach the certificate decision log if this is FC-ABR.
    if hasattr(policy, "log"):
        out["cert_log"] = [dict(e) for e in policy.log]
    return out


# --------------------------------------------------------------------------- #
# Soundness / coverage from a set of FC-ABR episodes
# --------------------------------------------------------------------------- #

def cert_diagnostics(episodes: list[dict]) -> dict:
    """Aggregate LCB coverage and certificate-violation rate over FC-ABR episodes.

    A VIOLATION is a mid-playback chunk (k >= 1) that stalled (rebuf > tol) while
    FC-ABR was -- by construction -- playing a certified-safe rung. COVERAGE is
    the fraction of decisions whose in-force LCB was actually a lower bound on the
    realised throughput. Startup chunk k = 0 (buffer starts empty) is excluded
    from both: its delay is unavoidable and common to every policy.
    """
    n_mid = viol = 0
    cov_ok = cov_tot = 0
    startup_rebuf = mid_rebuf = 0.0
    for ep in episodes:
        pc = ep["per_chunk"]
        log = {e["i"]: e for e in ep.get("cert_log", [])}
        for c in pc:
            k = c["k"]
            if k == 0:
                startup_rebuf += c["rebuf"]
                continue
            n_mid += 1
            if c["rebuf"] > REBUF_TOL:
                viol += 1
                mid_rebuf += c["rebuf"]
            lg = log.get(k)
            if lg and lg.get("tp_lcb_bps") and c["realized_tp_bps"]:
                cov_tot += 1
                if c["realized_tp_bps"] + 1e-6 >= lg["tp_lcb_bps"]:
                    cov_ok += 1
    return {
        "mid_chunks": n_mid,
        "violations": viol,
        "violation_rate": (viol / n_mid) if n_mid else 0.0,
        "coverage": (cov_ok / cov_tot) if cov_tot else float("nan"),
        "coverage_n": cov_tot,
        "startup_rebuf_total_s": startup_rebuf,
        "mid_rebuf_total_s": mid_rebuf,
    }


# --------------------------------------------------------------------------- #
# Sweeps
# --------------------------------------------------------------------------- #

def make_policies(actor, vs, fcabr_kwargs):
    return {
        "fcabr": FCABRPolicy(vs, **fcabr_kwargs),
        "pensieve": TorchActorPolicy(actor, deterministic=True),
        "bola": BolaSim(buf_high_s=15.0),          # best-tuned BOLA in this sim
        "robust_mpc": RobustMpcSim(vs, horizon=5),  # Yin et al. published horizon
    }


def sweep(env, policies, offsets):
    out = {name: [] for name in policies}
    for name, pol in policies.items():
        for i, tr in enumerate(env.traces):
            for off in offsets:
                ep = instrumented_episode(env, pol, i, start_ptr=off)
                ep["trace"] = tr.name
                ep["difficulty"] = DIFFICULTY.get(tr.name, "?")
                ep["offset"] = off
                out[name].append(ep)
    return out


def agg(records):
    return {
        "reward_per_chunk": float(np.mean([r["reward_per_chunk"] for r in records])),
        "rebuf_s": float(np.mean([r["rebuf_s"] for r in records])),
        "mean_bitrate_mbps": float(np.mean([r["mean_bitrate_mbps"] for r in records])),
        "switches": float(np.mean([r["switches"] for r in records])),
        "n": len(records),
    }


def per_trace_means(records):
    names = sorted({r["trace"] for r in records},
                   key=lambda n: (DIFFICULTY.get(n, "?"), n))
    out = {}
    for nm in names:
        sel = [r for r in records if r["trace"] == nm]
        out[nm] = {
            "difficulty": DIFFICULTY.get(nm, "?"),
            "reward_per_chunk": float(np.mean([r["reward_per_chunk"] for r in sel])),
            "rebuf_s": float(np.mean([r["rebuf_s"] for r in sel])),
            "mean_bitrate_mbps": float(np.mean([r["mean_bitrate_mbps"] for r in sel])),
            "switches": float(np.mean([r["switches"] for r in sel])),
        }
    return out


# --------------------------------------------------------------------------- #
# Calibration on training seeds
# --------------------------------------------------------------------------- #

def calibrate(actor, vs, deltas, horizons, window, method):
    traces = load_traces(allowed_seeds=CALIB_SEEDS)
    env = ChunkEnv(traces, vs, random_start=False, seed=4242)
    rows = []
    for H in horizons:
        for d in deltas:
            pol = FCABRPolicy(vs, delta=d, window=window, horizon=H, method=method)
            eps = []
            for i in range(len(env.traces)):
                for off in SELECTION_OFFSETS + UNSEEN_OFFSETS:
                    eps.append(instrumented_episode(env, pol, i, start_ptr=off))
            a = agg(eps)
            diag = cert_diagnostics(eps)
            rows.append({
                "delta": d, "horizon": H,
                "coverage": diag["coverage"],
                "violation_rate": diag["violation_rate"],
                "violations": diag["violations"], "mid_chunks": diag["mid_chunks"],
                "reward_per_chunk": a["reward_per_chunk"],
                "rebuf_s": a["rebuf_s"],
                "mean_bitrate_mbps": a["mean_bitrate_mbps"],
                "switches": a["switches"],
            })
    return rows


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ckpt", default=os.path.join(_PENSIEVE_DIR, "actor.pt"))
    ap.add_argument("--window", type=int, default=8)
    ap.add_argument("--method", default="quantile", choices=["quantile", "mean_std", "min"])
    ap.add_argument("--delta", type=float, default=0.1, help="frozen delta for the headline")
    ap.add_argument("--horizon", type=int, default=5, help="frozen H for the headline")
    ap.add_argument("--no-smooth", action="store_true")
    ap.add_argument("--out", default=os.path.join(_HERE, "poc_results.json"))
    args = ap.parse_args()

    vs = load_video_sizes()
    actor = ActorNetwork()
    actor.load_state_dict(torch.load(args.ckpt, map_location="cpu"))
    actor.eval()

    report = {"ckpt": os.path.basename(args.ckpt), "window": args.window,
              "method": args.method, "smooth": not args.no_smooth}

    # ---- 1. Calibration on training seeds {7,42,123} -------------------------
    deltas = [0.02, 0.05, 0.1, 0.2]
    horizons = [3, 5, 8]
    print("=" * 78)
    print("CALIBRATION  (training seeds {7,42,123}, offsets 0/17/41/73/101)")
    print(f"  LCB = {args.method}, window K = {args.window}")
    print("=" * 78)
    calib = calibrate(actor, vs, deltas, horizons, args.window, args.method)
    report["calibration"] = calib
    print(f"{'H':>3}{'delta':>7}{'coverage':>10}{'viol_rate':>11}"
          f"{'viol/mid':>11}{'QoE/chk':>9}{'rebuf s':>9}{'Mb/s':>7}{'sw':>6}")
    for r in calib:
        print(f"{r['horizon']:>3}{r['delta']:>7.2f}{r['coverage']:>10.3f}"
              f"{r['violation_rate']:>11.4f}"
              f"{(str(r['violations'])+'/'+str(r['mid_chunks'])):>11}"
              f"{r['reward_per_chunk']:>9.3f}{r['rebuf_s']:>9.2f}"
              f"{r['mean_bitrate_mbps']:>7.2f}{r['switches']:>6.1f}")

    # ---- 2. Headline on seed 999 unseen offsets ------------------------------
    fcabr_kwargs = dict(delta=args.delta, window=args.window,
                        horizon=args.horizon, method=args.method,
                        smooth=not args.no_smooth)
    report["frozen_config"] = {**fcabr_kwargs}

    traces999 = load_traces(allowed_seeds=HEADLINE_SEED)
    env999 = ChunkEnv(traces999, vs, random_start=False, seed=4242)

    for tag, offsets in (("selection", SELECTION_OFFSETS), ("unseen", UNSEEN_OFFSETS)):
        policies = make_policies(actor, vs, fcabr_kwargs)
        recs = sweep(env999, policies, offsets)
        block = {
            "offsets": offsets,
            "aggregate": {k: agg(v) for k, v in recs.items()},
            "per_trace": {k: per_trace_means(v) for k, v in recs.items()},
        }
        diag = cert_diagnostics(recs["fcabr"])
        block["fcabr_soundness"] = diag

        # Pareto verdict FC-ABR vs Pensieve.
        f, p = block["aggregate"]["fcabr"], block["aggregate"]["pensieve"]
        block["pareto"] = {
            "fcabr_qoe": f["reward_per_chunk"], "pensieve_qoe": p["reward_per_chunk"],
            "fcabr_rebuf": f["rebuf_s"], "pensieve_rebuf": p["rebuf_s"],
            "qoe_ge": f["reward_per_chunk"] >= p["reward_per_chunk"],
            "rebuf_le": f["rebuf_s"] <= p["rebuf_s"] + 1e-9,
            "pareto_dominates": bool(f["reward_per_chunk"] >= p["reward_per_chunk"]
                                     and f["rebuf_s"] <= p["rebuf_s"] + 1e-9),
        }
        report[tag] = block

        print("\n" + "=" * 78)
        print(f"{tag.upper()}  (seed 999, offsets {offsets})  n={block['aggregate']['fcabr']['n']}")
        print("=" * 78)
        print(f"{'policy':<12}{'QoE/chunk':>11}{'rebuf s':>10}{'Mb/s':>8}{'switch':>8}")
        for k in ("fcabr", "pensieve", "bola", "robust_mpc"):
            v = block["aggregate"][k]
            print(f"{k:<12}{v['reward_per_chunk']:>11.3f}{v['rebuf_s']:>10.2f}"
                  f"{v['mean_bitrate_mbps']:>8.2f}{v['switches']:>8.1f}")
        pv = block["pareto"]
        print(f"\n  FC-ABR vs Pensieve: QoE {pv['fcabr_qoe']:.3f} vs {pv['pensieve_qoe']:.3f} "
              f"({'>=' if pv['qoe_ge'] else '<'}),  "
              f"rebuf {pv['fcabr_rebuf']:.2f}s vs {pv['pensieve_rebuf']:.2f}s "
              f"({'<=' if pv['rebuf_le'] else '>'})")
        print(f"  PARETO-DOMINATES PENSIEVE: {pv['pareto_dominates']}")
        print(f"  FC-ABR soundness: coverage={diag['coverage']:.3f} "
              f"violation_rate={diag['violation_rate']:.4f} "
              f"({diag['violations']}/{diag['mid_chunks']} mid-play chunks), "
              f"startup_rebuf={diag['startup_rebuf_total_s']:.2f}s "
              f"mid_rebuf={diag['mid_rebuf_total_s']:.2f}s")

        if tag == "unseen":
            print(f"\n  {'trace':<30}{'diff':>7}"
                  f"{'FCABR':>19}{'Pensieve':>19}")
            print(f"  {'':<30}{'':>7}{'QoE  Mb/s  rbf':>19}{'QoE  Mb/s  rbf':>19}")
            pt_f = block["per_trace"]["fcabr"]
            pt_p = block["per_trace"]["pensieve"]
            for nm in sorted(pt_f, key=lambda n: (DIFFICULTY.get(n, "?"), n)):
                a, b = pt_f[nm], pt_p[nm]
                print(f"  {nm:<30}{a['difficulty']:>7}"
                      f"{a['reward_per_chunk']:>7.2f}{a['mean_bitrate_mbps']:>6.2f}"
                      f"{a['rebuf_s']:>6.2f}"
                      f"{b['reward_per_chunk']:>8.2f}{b['mean_bitrate_mbps']:>6.2f}"
                      f"{b['rebuf_s']:>6.2f}")

    # ---- 3. Harness sanity vs recorded Pensieve gate -------------------------
    gate_path = os.path.join(_PENSIEVE_DIR, "gate_final.json")
    if os.path.exists(gate_path):
        g = json.load(open(gate_path))
        rec = g["unseen"]["aggregate"]["pensieve_trained"]["reward_per_chunk"]
        mine = report["unseen"]["aggregate"]["pensieve"]["reward_per_chunk"]
        report["harness_sanity"] = {
            "recorded_pensieve_unseen_qoe": rec,
            "reproduced_pensieve_unseen_qoe": mine,
            "match": abs(rec - mine) < 1e-6,
        }
        print("\n" + "=" * 78)
        print(f"HARNESS SANITY: reproduced Pensieve unseen QoE {mine:.6f} "
              f"vs recorded gate {rec:.6f}  -> {'MATCH' if abs(rec-mine)<1e-6 else 'MISMATCH'}")

    with open(args.out, "w") as fh:
        json.dump(report, fh, indent=2)
    print(f"\nwrote {args.out}")


if __name__ == "__main__":
    main()
