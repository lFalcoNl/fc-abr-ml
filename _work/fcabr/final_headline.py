"""
Final honest head-to-head on the HELD-OUT set (seed 999, unseen offsets
[17,41,73,101]) -- byte-identical to Pensieve's own gate. Shows both ends of the
FC-ABR frontier so the verdict rests on held-out data, not calibration.
"""
import os, sys, json
import numpy as np
_HERE = os.path.dirname(os.path.abspath(__file__))
_PEN = os.path.join(os.path.dirname(_HERE), "scopus", "pensieve")
for p in (_HERE, _PEN):
    if p not in sys.path: sys.path.insert(0, p)
import torch
from sim import ChunkEnv, load_traces, load_video_sizes
from certificate import FCABRPolicy
from baselines_sim import BolaSim, RobustMpcSim
from evaluate import TorchActorPolicy
from model import ActorNetwork
from evaluate_fcabr import (instrumented_episode, cert_diagnostics, agg,
                            per_trace_means, UNSEEN_OFFSETS, DIFFICULTY)

vs = load_video_sizes()
actor = ActorNetwork(); actor.load_state_dict(torch.load(os.path.join(_PEN, "actor.pt"), map_location="cpu")); actor.eval()
traces = load_traces(allowed_seeds=(999,))
env = ChunkEnv(traces, vs, random_start=False, seed=4242)

FC_CONFIGS = {
    "fcabr_default": dict(delta=0.1, horizon=5, window=8, method="quantile", max_up=1),
    "fcabr_quality": dict(delta=0.1, horizon=5, window=8, method="min", max_up=7),
    "fcabr_safe":    dict(delta=0.1, horizon=5, window=8, method="quantile", margin=0.6, max_up=7),
}

def run(pol):
    eps = []
    for i in range(len(env.traces)):
        for off in UNSEEN_OFFSETS:
            ep = instrumented_episode(env, pol, i, start_ptr=off)
            ep["trace"] = env.traces[i].name; ep["difficulty"] = DIFFICULTY.get(env.traces[i].name, "?")
            eps.append(ep)
    return eps

rosters = {}
for name, cfg in FC_CONFIGS.items():
    rosters[name] = run(FCABRPolicy(vs, **cfg))
rosters["pensieve"] = run(TorchActorPolicy(actor, True))
rosters["bola"] = run(BolaSim(buf_high_s=15.0))
rosters["robust_mpc"] = run(RobustMpcSim(vs, horizon=5))

def rebuf_by_diff(eps):
    out = {}
    for tier in ("easy", "medium", "hard"):
        sel = [e for e in eps if e["difficulty"] == tier]
        if sel: out[tier] = float(np.mean([e["rebuf_s"] for e in sel]))
    return out

print("=" * 96)
print("HELD-OUT HEADLINE  seed 999, unseen offsets [17,41,73,101], n=40/policy")
print("=" * 96)
print(f"{'policy':<16}{'QoE/chk':>9}{'rebuf s':>9}{'Mb/s':>7}{'sw':>6}"
      f"{'viol':>8}{'rbf easy':>9}{'rbf med':>8}{'rbf hard':>9}  Pareto>Pens")
pens_a = agg(rosters["pensieve"])
summary = {}
for name in ("pensieve", "fcabr_default", "fcabr_quality", "fcabr_safe", "bola", "robust_mpc"):
    eps = rosters[name]; a = agg(eps); bd = rebuf_by_diff(eps)
    viol = ""
    if name.startswith("fcabr"):
        d = cert_diagnostics(eps); viol = f"{d['violation_rate']:.3f}"
    pareto = ""
    if name.startswith("fcabr"):
        pareto = str(bool(a["reward_per_chunk"] >= pens_a["reward_per_chunk"]
                          and a["rebuf_s"] <= pens_a["rebuf_s"] + 1e-9))
    summary[name] = dict(agg=a, by_diff=bd, viol=viol, pareto=pareto)
    print(f"{name:<16}{a['reward_per_chunk']:>9.3f}{a['rebuf_s']:>9.2f}"
          f"{a['mean_bitrate_mbps']:>7.2f}{a['switches']:>6.1f}{viol:>8}"
          f"{bd.get('easy',0):>9.2f}{bd.get('medium',0):>8.2f}{bd.get('hard',0):>9.2f}   {pareto}")

# Per-trace QoE: FC-ABR quality-config vs Pensieve, count wins.
print("\nPer-trace QoE (fcabr_quality vs Pensieve):")
ptf = per_trace_means(rosters["fcabr_quality"]); ptp = per_trace_means(rosters["pensieve"])
wins = 0
for nm in sorted(ptf, key=lambda n: (DIFFICULTY.get(n, "?"), n)):
    w = ptf[nm]["reward_per_chunk"] >= ptp[nm]["reward_per_chunk"]
    wins += int(w)
    print(f"  {nm:<32}{ptf[nm]['difficulty']:>7}  fcabr {ptf[nm]['reward_per_chunk']:>6.2f}  "
          f"pensieve {ptp[nm]['reward_per_chunk']:>6.2f}   {'FC-ABR' if w else 'Pensieve'}")
print(f"  FC-ABR(quality) wins {wins}/10 traces on QoE")

json.dump(summary, open(os.path.join(_HERE, "final_headline_results.json"), "w"), indent=2, default=float)
print("\nwrote final_headline_results.json")
