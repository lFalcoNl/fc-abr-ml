"""
p5_slo_frontier.py -- OPUS_MAX_PLAN item P5 (sim part): the certificate risk knobs
(delta, H) as an operator SLO dial, characterized as a certified service-tier frontier.

Mechanism (pre-registered in _work/preregistration/p5_slo_frontier.md, section 0):
the PoC-2 PRECURSOR CQR trained head. delta retargets the conformal offset Q via
cqr_lower_offset on the SINGLE trained QuantileMLP -- NO retrain, no gradient step;
only the conformal quantile moves. This is the published FC-ABR mechanism and the one
P1's SLO corollary (delta = per-session stall-risk budget) is stated for. knobsweep.py
(PoC-1 empirical-quantile) is run verbatim separately as a transparency cross-check.

Grid (locked): delta in {0.01,0.02,0.05,0.10,0.20,0.30} x H in {1,2,3,5,8}, max_up=7,
window=8. Held-out read: seed 999, unseen offsets [17,41,73,101], n=40/cell. CQR
calibration on seed {123}, label = min goodput over the next H chunks (recomputed per H).

Metrics per cell: violation rate (coverage validity), marginal + horizon coverage,
QoE@mu=16 (R_max, primary) and QoE@mu=4.3 (paper ref), stall seconds (startup/mid),
delivered GB (egress, actual chunk bytes), encoded Mb/s, QoE@16-per-GB, switches.

Gate: empirical violation rate <= delta at EVERY cell (coverage validity). Full table
published; no tier selection after seeing results.
"""

from __future__ import annotations

import json
import os
import sys

import numpy as np
import torch

_HERE = os.path.dirname(os.path.abspath(__file__))
_FCABR = os.path.dirname(_HERE)
_PENSIEVE_DIR = os.path.join(os.path.dirname(_FCABR), "scopus", "pensieve")
for _p in (_FCABR, _PENSIEVE_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from sim import (load_video_sizes, StateBuilder, linear_qoe,  # noqa: E402
                 VIDEO_BIT_RATE_KBPS, M_IN_K)
from baselines_sim import BolaSim, RobustMpcSim  # noqa: E402
from evaluate import TorchActorPolicy  # noqa: E402
from model import ActorNetwork  # noqa: E402

from precursor_env import PrecursorEnv, load_precursor_traces  # noqa: E402
from precursor_certificate import PrecursorFCABRPolicy  # noqa: E402
from precursor_lcb import load_lcb, cqr_lower_offset, build_features, BPS_PER_MBPS  # noqa: E402
from train_precursor_lcb import (collect, collection_policies, to_xy,  # noqa: E402
                                 COLLECT_OFFSETS, WINDOW)
from evaluate_precursor import (cert_diag, per_trace, DIFFICULTY, CLIFFS,  # noqa: E402
                                UNSEEN_OFFSETS, REBUF_TOL)

R_MAX = float(max(VIDEO_BIT_RATE_KBPS)) / M_IN_K   # 16.0 Mb/s
MU_PRIMARY = R_MAX                                  # 16.0
MU_PAPER = 4.3

# ---- locked grid (see prereg) ----
DELTAS = [0.01, 0.02, 0.05, 0.10, 0.20, 0.30]
HORIZONS = [1, 2, 3, 5, 8]
MAX_UP = 7
# locked browser deltas (Phase-2, not run here)
BROWSER_TIERS = {"premium": 0.05, "standard": 0.10, "free": 0.30}
BROWSER_H = 5
BROWSER_MAX_UP = 3
GB = 8.0 * 1e9   # bits per GB (delivered bytes*8 / GB)


def episode_egress(env, policy, trace_idx, start_ptr=0):
    """Episode runner that ALSO records delivered chunk bytes (obs['chunk_size'])
    so we can compute per-session egress GB. Otherwise identical to
    evaluate_precursor.episode (byte-identical trajectory)."""
    env.reset(trace_idx=trace_idx, start_ptr=start_ptr)
    sb = StateBuilder()
    state = sb.reset()
    if hasattr(policy, "reset"):
        policy.reset()
    last_quality = 0
    total_reward = total_rebuf = total_bitrate = 0.0
    delivered_bytes = 0.0
    switches = 0
    per_chunk = []
    obs = {"delay": 0.0, "sleep": 0.0, "buffer": 0.0, "rebuf": 0.0,
           "chunk_size": 0.0, "next_chunk_sizes": env.video_sizes[:, 0].copy(),
           "end_of_video": False, "chunks_remaining": env.total_chunks}
    k = 0
    while True:
        quality = int(policy(state, obs, last_quality))
        obs = env.step(quality)
        total_reward += linear_qoe(quality, last_quality, obs["rebuf"])
        total_rebuf += obs["rebuf"]
        total_bitrate += VIDEO_BIT_RATE_KBPS[quality] / M_IN_K
        delivered_bytes += float(obs["chunk_size"])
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
           "chunks": n, "delivered_bytes": delivered_bytes, "per_chunk": per_chunk}
    if hasattr(policy, "log"):
        out["cert_log"] = [dict(e) for e in policy.log]
    return out


def run_egress(env, policy, offsets):
    eps = []
    for i, tr in enumerate(env.traces):
        for off in offsets:
            ep = episode_egress(env, policy, i, start_ptr=off)
            ep["trace"] = tr.name
            ep["difficulty"] = DIFFICULTY.get(tr.name, "?")
            eps.append(ep)
    return eps


def qoe_at_mu(eps, mu):
    """Aggregate per-chunk QoE q(Mb/s) - mu*rebuf - |dq|, recomputed (no re-sim)."""
    vals = []
    for ep in eps:
        tot = 0.0
        prevq = 0
        for c in ep["per_chunk"]:
            q = VIDEO_BIT_RATE_KBPS[c["quality"]] / M_IN_K
            qp = VIDEO_BIT_RATE_KBPS[prevq] / M_IN_K
            tot += q - mu * c["rebuf"] - abs(q - qp)
            prevq = c["quality"]
        vals.append(tot / len(ep["per_chunk"]))
    return float(np.mean(vals))


def egress_stats(eps):
    gb = np.array([e["delivered_bytes"] * 8.0 / GB for e in eps])
    return {"delivered_gb_mean": float(gb.mean()),
            "delivered_gb_total": float(gb.sum())}


def agg_full(eps):
    return {"rebuf_s": float(np.mean([e["rebuf_s"] for e in eps])),
            "mean_bitrate_mbps": float(np.mean([e["mean_bitrate_mbps"] for e in eps])),
            "switches": float(np.mean([e["switches"] for e in eps])),
            "n": len(eps)}


def collect_cal_labels(env_cal, policies, offsets, horizons):
    """Roll out the calibration set ONCE, capturing each decision's causal feature
    vector and the forward goodput tail, then derive the min-over-next-H label for
    every H in `horizons`. Returns {H: (X, y)}. The trained MLP is never touched."""
    sb = StateBuilder()
    rows = []  # each: feat, k, g_seq_ref(index), profile
    seqs = []
    for pol_name, pol in policies:
        for ti, tr in enumerate(env_cal.traces):
            for off in offsets:
                env_cal.reset(trace_idx=ti, start_ptr=off)
                state = sb.reset()
                if hasattr(pol, "reset"):
                    pol.reset()
                last_quality = 0
                obs = {"delay": 0.0, "sleep": 0.0, "buffer": 0.0, "rebuf": 0.0,
                       "chunk_size": 0.0,
                       "next_chunk_sizes": env_cal.video_sizes[:, 0].copy(),
                       "end_of_video": False, "chunks_remaining": env_cal.total_chunks}
                hist = []
                g_seq = []
                local = []
                for k in range(env_cal.total_chunks):
                    feat = build_features(hist, use_precursor=True)
                    quality = int(pol(state, obs, last_quality))
                    obs = env_cal.step(quality)
                    tel = obs["tel"]
                    g_seq.append(tel["g_bps"] / BPS_PER_MBPS)
                    if feat is not None:
                        local.append({"feat": feat, "k": k})
                    hist.append(tel)
                    if len(hist) > WINDOW:
                        hist.pop(0)
                    state = sb.update(quality, obs)
                    last_quality = quality
                    if obs["end_of_video"]:
                        break
                seq_idx = len(seqs)
                seqs.append(np.asarray(g_seq, dtype=np.float64))
                for r in local:
                    r["seq"] = seq_idx
                    rows.append(r)
    out = {}
    for H in horizons:
        X, y = [], []
        for r in rows:
            g = seqs[r["seq"]]
            k = r["k"]
            if k + H <= len(g):
                X.append(r["feat"])
                y.append(float(np.min(g[k:k + H])))
        out[H] = (np.asarray(X, dtype=np.float64), np.asarray(y, dtype=np.float64))
    return out


def main():
    vs = load_video_sizes()
    actor = ActorNetwork()
    actor.load_state_dict(torch.load(os.path.join(_PENSIEVE_DIR, "actor.pt"), map_location="cpu"))
    actor.eval()

    # calibration labels per H (single rollout collection, seed 123) -- precursor + thr
    env_cal = PrecursorEnv(load_precursor_traces(allowed_seeds=(123,)), vs,
                           random_start=False, seed=4242)
    pols_cal = collection_policies(vs)
    print("collecting CQR calibration rollouts on seed {123} (once) ...")
    cal_prec = collect_cal_labels(env_cal, pols_cal, COLLECT_OFFSETS, HORIZONS)
    # thr-only uses the first 9 features
    n_thr = 9
    cal_thr = {H: (X[:, :n_thr], y) for H, (X, y) in cal_prec.items()}
    for H in HORIZONS:
        print(f"  H={H}: {len(cal_prec[H][1])} calibration rows")

    # held-out env: seed 999
    env = PrecursorEnv(load_precursor_traces(allowed_seeds=(999,)), vs,
                       random_start=False, seed=4242)
    lcb_p = load_lcb(os.path.join(_FCABR, "models", "lcb_precursor"), window=8)
    lcb_t = load_lcb(os.path.join(_FCABR, "models", "lcb_thr"), window=8)

    # ---- reference policies (once) ----
    print("running reference policies on held-out seed 999 ...")
    refs = {}
    for nm, pol in (("pensieve", TorchActorPolicy(actor, True)),
                    ("bola", BolaSim(buf_high_s=15.0)),
                    ("robust_mpc", RobustMpcSim(vs, horizon=5))):
        eps = run_egress(env, pol, UNSEEN_OFFSETS)
        refs[nm] = {**agg_full(eps),
                    "qoe_mu16": qoe_at_mu(eps, MU_PRIMARY),
                    "qoe_mu4p3": qoe_at_mu(eps, MU_PAPER),
                    **egress_stats(eps)}
    pens = refs["pensieve"]

    # ---- the frontier: precursor head, delta x H ----
    def sweep(lcb, cal, tag):
        rows = []
        for delta in DELTAS:
            for H in HORIZONS:
                X, y = cal[H]
                lcb.q = cqr_lower_offset(lcb.model, lcb.scaler, X, y, delta)
                pol = PrecursorFCABRPolicy(vs, lcb, horizon=H, max_up=MAX_UP)
                eps = run_egress(env, pol, UNSEEN_OFFSETS)
                a = agg_full(eps)
                d = cert_diag(eps, H)
                es = egress_stats(eps)
                q16 = qoe_at_mu(eps, MU_PRIMARY)
                q43 = qoe_at_mu(eps, MU_PAPER)
                ptf = per_trace(eps)
                ptp_ref = None  # computed below against pensieve per-trace
                gb = es["delivered_gb_mean"]
                rows.append({
                    "delta": delta, "H": H, "cqr_offset_mbps": float(lcb.q),
                    "qoe_mu16": q16, "qoe_mu4p3": q43,
                    "rebuf_s": a["rebuf_s"],
                    "startup_rebuf_s": d["startup_rebuf_s"], "mid_rebuf_s": d["mid_rebuf_s"],
                    "mean_bitrate_mbps": a["mean_bitrate_mbps"],
                    "delivered_gb_mean": gb,
                    "qoe16_per_gb": (q16 / gb) if gb > 0 else float("nan"),
                    "switches": a["switches"],
                    "violation_rate": d["violation_rate"], "violations": d["violations"],
                    "mid_chunks": d["mid_chunks"],
                    "coverage": d["coverage"], "horizon_coverage": d["horizon_coverage"],
                    "coverage_valid": bool(d["violation_rate"] <= delta + 1e-12),
                    "n": a["n"],
                })
        return rows

    print("sweeping precursor head over delta x H ...")
    frontier = sweep(lcb_p, cal_prec, "precursor")
    print("sweeping thr-only head over delta x H (ablation) ...")
    frontier_thr = sweep(lcb_t, cal_thr, "thr")

    # gate: coverage validity at every cell
    gate_fail = [r for r in frontier if not r["coverage_valid"]]
    gate_fail_thr = [r for r in frontier_thr if not r["coverage_valid"]]

    # locked browser-tier sim projection (same head, H=5, max_up=3) for the catalog
    tier_rows = {}
    for tname, dv in BROWSER_TIERS.items():
        X, y = cal_prec[BROWSER_H]
        lcb_p.q = cqr_lower_offset(lcb_p.model, lcb_p.scaler, X, y, dv)
        pol = PrecursorFCABRPolicy(vs, lcb_p, horizon=BROWSER_H, max_up=BROWSER_MAX_UP)
        eps = run_egress(env, pol, UNSEEN_OFFSETS)
        a = agg_full(eps); d = cert_diag(eps, BROWSER_H); es = egress_stats(eps)
        tier_rows[tname] = {
            "delta": dv, "H": BROWSER_H, "max_up": BROWSER_MAX_UP,
            "cqr_offset_mbps": float(lcb_p.q),
            "qoe_mu16": qoe_at_mu(eps, MU_PRIMARY), "qoe_mu4p3": qoe_at_mu(eps, MU_PAPER),
            "rebuf_s": a["rebuf_s"], "mean_bitrate_mbps": a["mean_bitrate_mbps"],
            "delivered_gb_mean": es["delivered_gb_mean"],
            "violation_rate": d["violation_rate"], "coverage": d["coverage"],
            "horizon_coverage": d["horizon_coverage"],
            "coverage_valid": bool(d["violation_rate"] <= dv + 1e-12),
            "n": a["n"],
        }

    out = {
        "grid": {"deltas": DELTAS, "horizons": HORIZONS, "max_up": MAX_UP, "window": 8},
        "mu_primary": MU_PRIMARY, "mu_paper": MU_PAPER,
        "seed": 999, "offsets": UNSEEN_OFFSETS,
        "references": refs,
        "frontier_precursor": frontier,
        "frontier_thr": frontier_thr,
        "browser_tiers_locked": {"deltas": BROWSER_TIERS, "H": BROWSER_H,
                                 "max_up": BROWSER_MAX_UP,
                                 "reserved_seeds": [13, 37, 71, 91]},
        "browser_tier_sim_projection": tier_rows,
        "gate": {"coverage_valid_all_precursor": len(gate_fail) == 0,
                 "failing_cells_precursor": [(r["delta"], r["H"], r["violation_rate"])
                                             for r in gate_fail],
                 "coverage_valid_all_thr": len(gate_fail_thr) == 0,
                 "failing_cells_thr": [(r["delta"], r["H"], r["violation_rate"])
                                       for r in gate_fail_thr]},
    }

    # harness sanity
    gate = json.load(open(os.path.join(_PENSIEVE_DIR, "gate_final.json")))
    rec = gate["unseen"]["aggregate"]["pensieve_trained"]["reward_per_chunk"]
    out["harness_sanity"] = {"recorded_pensieve_qoe4p3": rec,
                             "reproduced_pensieve_qoe4p3": refs["pensieve"]["qoe_mu4p3"],
                             "match": abs(rec - refs["pensieve"]["qoe_mu4p3"]) < 1e-6}

    os.makedirs(os.path.join(_HERE, "results"), exist_ok=True)
    outpath = os.path.join(_HERE, "results", "p5_slo_frontier.json")
    json.dump(out, open(outpath, "w"), indent=2, default=float)

    # ---- console report ----
    print("\n" + "=" * 108)
    print(f"P5 SLO FRONTIER -- precursor CQR head, held-out seed 999, n=40/cell "
          f"(mu_primary=R_max={MU_PRIMARY})")
    print("=" * 108)
    print(f"  Pensieve ref: QoE@16={pens['qoe_mu16']:.3f} QoE@4.3={pens['qoe_mu4p3']:.3f} "
          f"rebuf={pens['rebuf_s']:.2f}s Mb/s={pens['mean_bitrate_mbps']:.2f} "
          f"egress={pens['delivered_gb_mean']:.3f}GB")
    print(f"{'delta':>6}{'H':>3}{'Qoe@16':>8}{'Qoe@4.3':>8}{'rebuf':>7}{'Mb/s':>6}"
          f"{'GB':>6}{'Q16/GB':>7}{'viol':>7}{'cov':>6}{'hcov':>6}{'valid':>6}")
    for r in frontier:
        print(f"{r['delta']:>6.2f}{r['H']:>3}{r['qoe_mu16']:>8.3f}{r['qoe_mu4p3']:>8.3f}"
              f"{r['rebuf_s']:>7.2f}{r['mean_bitrate_mbps']:>6.2f}{r['delivered_gb_mean']:>6.3f}"
              f"{r['qoe16_per_gb']:>7.3f}{r['violation_rate']:>7.4f}{r['coverage']:>6.3f}"
              f"{r['horizon_coverage']:>6.3f}{('OK' if r['coverage_valid'] else 'FAIL'):>6}")
    print(f"\n  COVERAGE-VALIDITY GATE (precursor): "
          f"{'PASS (all cells viol<=delta)' if not gate_fail else 'FAIL: ' + str(out['gate']['failing_cells_precursor'])}")
    print(f"  COVERAGE-VALIDITY GATE (thr-only ):  "
          f"{'PASS' if not gate_fail_thr else 'FAIL: ' + str(out['gate']['failing_cells_thr'])}")
    print(f"  HARNESS SANITY: {'MATCH' if out['harness_sanity']['match'] else 'MISMATCH'} "
          f"(Pensieve QoE@4.3 {refs['pensieve']['qoe_mu4p3']:.6f} vs recorded {rec:.6f})")

    print("\n  LOCKED BROWSER-TIER sim projection (H=5, max_up=3):")
    print(f"  {'tier':<10}{'delta':>7}{'Qoe@16':>8}{'rebuf':>7}{'Mb/s':>6}{'GB':>6}{'viol':>7}{'valid':>6}")
    for tname in ("premium", "standard", "free"):
        t = tier_rows[tname]
        print(f"  {tname:<10}{t['delta']:>7.2f}{t['qoe_mu16']:>8.3f}{t['rebuf_s']:>7.2f}"
              f"{t['mean_bitrate_mbps']:>6.2f}{t['delivered_gb_mean']:>6.3f}"
              f"{t['violation_rate']:>7.4f}{('OK' if t['coverage_valid'] else 'FAIL'):>6}")

    print(f"\nwrote {outpath}")


if __name__ == "__main__":
    main()
