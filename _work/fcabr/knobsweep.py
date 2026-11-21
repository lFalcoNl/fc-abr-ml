"""
Knob sweep to separate FIXABLE from FUNDAMENTAL FC-ABR failure modes.

Explored ONLY on calibration seeds {7,42,123}; the two most defensible configs
are then run once on seed 999 unseen offsets for an honest final read.

Knobs:
  max_up  : per-chunk up-shift cap (1 = smooth ramp; 7 = unbounded).
  margin  : multiplicative safety factor on the LCB (a crude conservatism dial).
  method  : 'quantile' vs 'min' (window-minimum LCB).
"""
import os, sys, json
import numpy as np
_HERE = os.path.dirname(os.path.abspath(__file__))
_PEN = os.path.join(os.path.dirname(_HERE), "scopus", "pensieve")
for p in (_HERE, _PEN):
    if p not in sys.path: sys.path.insert(0, p)
from sim import ChunkEnv, load_traces, load_video_sizes
from certificate import FCABRPolicy
from evaluate_fcabr import (instrumented_episode, cert_diagnostics, agg,
                            SELECTION_OFFSETS, UNSEEN_OFFSETS, DIFFICULTY)

vs = load_video_sizes()

CONFIGS = {
    "A default (d.1 H5 up1)":       dict(delta=0.1, horizon=5, window=8, method="quantile", max_up=1, smooth=True),
    "B no up-cap (d.1 H5 up7)":     dict(delta=0.1, horizon=5, window=8, method="quantile", max_up=7, smooth=True),
    "C margin .6 (H5 up7)":         dict(delta=0.1, horizon=5, window=8, method="quantile", margin=0.6, max_up=7, smooth=True),
    "D margin .4 (H5 up7)":         dict(delta=0.1, horizon=5, window=8, method="quantile", margin=0.4, max_up=7, smooth=True),
    "E min-LCB (H5 up7)":           dict(delta=0.1, horizon=5, window=8, method="min", max_up=7, smooth=True),
    "F min-LCB margin.6 H8 up7":    dict(delta=0.1, horizon=8, window=8, method="min", margin=0.6, max_up=7, smooth=True),
    "G min-LCB margin.4 H8 up7":    dict(delta=0.1, horizon=8, window=8, method="min", margin=0.4, max_up=7, smooth=True),
}


def run_on(seeds, offsets, cfg):
    traces = load_traces(allowed_seeds=seeds)
    env = ChunkEnv(traces, vs, random_start=False, seed=4242)
    pol = FCABRPolicy(vs, **cfg)
    eps = []
    for i in range(len(env.traces)):
        for off in offsets:
            ep = instrumented_episode(env, pol, i, start_ptr=off)
            ep["trace"] = env.traces[i].name
            eps.append(ep)
    a = agg(eps); d = cert_diagnostics(eps)
    # per-difficulty rebuffer to see WHERE the stalls are
    by_diff = {}
    for tier in ("easy", "medium", "hard"):
        sel = [e for e in eps if DIFFICULTY.get(e["trace"]) == tier]
        if sel:
            by_diff[tier] = float(np.mean([e["rebuf_s"] for e in sel]))
    return a, d, by_diff


print("=" * 104)
print("KNOB SWEEP on calibration seeds {7,42,123}  (offsets 0/17/41/73/101, n=50/config)")
print("=" * 104)
print(f"{'config':<28}{'QoE/chk':>9}{'rebuf s':>9}{'Mb/s':>7}{'sw':>6}"
      f"{'viol_rate':>11}{'cover':>7}{'rbf easy/med/hard':>22}")
results = {}
for name, cfg in CONFIGS.items():
    a, d, bd = run_on((7, 42, 123), SELECTION_OFFSETS + UNSEEN_OFFSETS, cfg)
    results[name] = dict(agg=a, diag=d, by_diff=bd, cfg=cfg)
    print(f"{name:<28}{a['reward_per_chunk']:>9.3f}{a['rebuf_s']:>9.2f}"
          f"{a['mean_bitrate_mbps']:>7.2f}{a['switches']:>6.1f}"
          f"{d['violation_rate']:>11.4f}{d['coverage']:>7.3f}"
          f"{bd.get('easy',0):>7.2f}{bd.get('medium',0):>7.2f}{bd.get('hard',0):>7.2f}")

# Pensieve reference on the same calibration seeds for context.
import torch
from model import ActorNetwork
from evaluate import TorchActorPolicy
actor = ActorNetwork(); actor.load_state_dict(torch.load(os.path.join(_PEN, "actor.pt"), map_location="cpu")); actor.eval()
traces = load_traces(allowed_seeds=(7, 42, 123))
env = ChunkEnv(traces, vs, random_start=False, seed=4242)
pens = []
for i in range(len(env.traces)):
    for off in SELECTION_OFFSETS + UNSEEN_OFFSETS:
        pens.append(instrumented_episode(env, TorchActorPolicy(actor, True), i, start_ptr=off))
pa = agg(pens)
print("-" * 104)
print(f"{'Pensieve (reference)':<28}{pa['reward_per_chunk']:>9.3f}{pa['rebuf_s']:>9.2f}"
      f"{pa['mean_bitrate_mbps']:>7.2f}{pa['switches']:>6.1f}")

json.dump({k: {kk: vv for kk, vv in v.items() if kk != 'cfg'} for k, v in results.items()},
          open(os.path.join(_HERE, "knobsweep_results.json"), "w"), indent=2, default=float)
print("\nwrote knobsweep_results.json")
