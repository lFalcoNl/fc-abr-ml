#!/usr/bin/env python3
"""Attribute every decision where the learned controller departs from its ablation.

VALIDATION ONLY: synthetic val seeds plus the real validation windows carved from the
TRAINING recordings. Held-out data is not touched, so nothing learned here leaks into the
evaluation the papers report.

For each decision the controller makes, record what the ablation would have picked at the
same state (top of the classical certified set), what the learned bound certifies, what the
model's argmax picks inside that set, and whether the veto or the up-cap moved it. Then
classify each departure by which mechanism caused it.
"""
from __future__ import annotations

import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, "src")
from abr.config import Config  # noqa: E402
from abr.data.real_traces import train_val_suites  # noqa: E402
from abr.data.scenarios import build_suite  # noqa: E402
from abr.eval.metrics import linear_qoe  # noqa: E402
from abr.eval.simulator import SimConfig, simulate  # noqa: E402
from abr.model.persistence import load_meta, load_network  # noqa: E402
from abr.policy import neural as nm  # noqa: E402
from abr.policy.neural import NeuralPolicy  # noqa: E402
from dataclasses import replace  # noqa: E402


class Spy(NeuralPolicy):
    """NeuralPolicy that logs the intermediate quantities of every decision."""

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.log: list[dict] = []

    def decide(self, state):
        classical = self._safe_set(state, self._classical_lcb(state))
        rec = {"buf": state.buffer_s, "last": state.last_rung, "tp": state.throughput_kbps,
               "abl_top": classical[-1], "cls_lcb": self._classical_lcb(state)}
        out = super().decide(state)
        rec["final"] = out
        rec["safe_top"] = self.last_safe[-1]
        rec["learned_active"] = self.last_safe != classical
        if self._model is not None and state.features is not None:
            with torch.no_grad():
                o = self._model(torch.from_numpy(np.ascontiguousarray(state.features)).unsqueeze(0).float())
            lg = o.actor_logits.squeeze(0).numpy()
            rec["argmax"] = self._argmax_in_set(lg, self.last_safe)
            rec["vetoed"] = self._stall_veto(rec["argmax"], o.stall_risk.squeeze(0).numpy(), self.last_safe) != rec["argmax"]
        self.log.append(rec)
        return out


def cause(r: dict) -> str:
    if r["final"] == r["abl_top"]:
        return "same"
    if "argmax" not in r:
        return "warmup (no features yet)"
    if r["final"] > r["abl_top"]:
        return "higher than ablation"
    # lower than the ablation: which mechanism?
    if r["safe_top"] < r["abl_top"]:
        return "LOWER: learned bound shrank the safe set"
    if r["argmax"] < r["safe_top"]:
        return "LOWER: model argmax below top safe rung"
    if r.get("vetoed"):
        return "LOWER: stall veto"
    return "LOWER: up-cap (max_up)"


def main():
    art = Path(sys.argv[1] if len(sys.argv) > 1 else "artifacts/v6")
    cfg = Config()
    _, real_val = train_val_suites(Path(".").resolve().parent)
    syn_val = build_suite(cfg.seeds.val, duration_s=240)
    meta = load_meta(art / "model.pt")
    pol = replace(cfg.policy, stall_veto_threshold=float(meta["stall_veto_threshold"]),
                  max_up=int(meta["max_up"]), delta=float(meta["delta"]),
                  resid_window=int(meta["resid_window"]))
    net = load_network(art / "model.pt")
    mu = cfg.eval.mu_primary

    for label, suite in (("synthetic val", syn_val), ("real val", real_val)):
        causes = Counter(); qd = []
        per_cause_eps = defaultdict(float)
        for t in suite:
            spy = Spy(net, cfg.ladder, pol, name="fcabr_full")
            s_full = simulate(spy, t, cfg.ladder, SimConfig(policy=pol))
            s_abl = simulate(NeuralPolicy(None, cfg.ladder, pol, name="fcabr_safe"), t, cfg.ladder, SimConfig(policy=pol))
            d = linear_qoe(s_full, mu).qoe - linear_qoe(s_abl, mu).qoe
            qd.append((d, t.name))
            for r in spy.log:
                causes[cause(r)] += 1
        n = sum(causes.values())
        print(f"\n=== {label}: {len(suite)} episodes, {n} decisions ===")
        print(f"  learned - ablation QoE: mean {np.mean([x for x,_ in qd]):+.3f}, "
              f"won {sum(1 for x,_ in qd if x>0)}/{len(qd)}")
        for c, k in causes.most_common():
            print(f"   {k:6d} ({100*k/n:5.1f}%)  {c}")
        worst = sorted(qd)[:4]
        print("  worst episodes vs ablation:", ", ".join(f"{nm_.split('/')[-1][:28]} {x:+.2f}" for x, nm_ in worst))


if __name__ == "__main__":
    main()
