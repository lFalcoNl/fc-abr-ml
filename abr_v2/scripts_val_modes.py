#!/usr/bin/env python3
"""Compare controller variants on the VALIDATION suite only (never held-out data).

Synthetic val seeds plus the real validation windows carved from the training
recordings. Each variant is reported against the certificate-only ablation and against
the v6 configuration, and split stable-vs-impaired, because the losses being chased are
concentrated on the stable links.
"""
from __future__ import annotations

import statistics
import sys
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, "src")
from abr.config import Config  # noqa: E402
from abr.data.real_traces import train_val_suites  # noqa: E402
from abr.data.scenarios import build_suite  # noqa: E402
from abr.eval.metrics import linear_qoe  # noqa: E402
from abr.eval.simulator import SimConfig, simulate  # noqa: E402
from abr.model.persistence import load_meta, load_network  # noqa: E402
from abr.policy.neural import NeuralPolicy  # noqa: E402

STABLE = ("fiber", "lte_good", "wifi_home", "throttled", "cable")


def run(model_path: str, variants: dict[str, dict]):
    cfg = Config(); art = Path(model_path)
    meta = load_meta(art)
    base = replace(cfg.policy, stall_veto_threshold=float(meta["stall_veto_threshold"]),
                   max_up=int(meta["max_up"]), delta=float(meta["delta"]),
                   resid_window=int(meta["resid_window"]))
    net = load_network(art)
    _, real_val = train_val_suites(Path(".").resolve().parent)
    suites = {"synthetic": build_suite(cfg.seeds.val, duration_s=240), "real": real_val}
    mu = cfg.eval.mu_primary
    for sname, suite in suites.items():
        abl = {t.name + str(t.seed): linear_qoe(simulate(NeuralPolicy(None, cfg.ladder, base, "a"), t, cfg.ladder,
                                                         SimConfig(policy=base)), mu).qoe for t in suite}
        print(f"\n=== {sname} validation ({len(suite)} episodes); ablation mean {statistics.fmean(abl.values()):.3f}")
        for vname, over in variants.items():
            pol = replace(base, **over)
            q = {t.name + str(t.seed): linear_qoe(simulate(NeuralPolicy(net, cfg.ladder, pol, "f"), t, cfg.ladder,
                                                           SimConfig(policy=base)), mu).qoe for t in suite}
            d = {k: q[k] - abl[k] for k in q}
            line = f"  {vname:<22} mean {statistics.fmean(q.values()):7.3f}  vs ablation {statistics.fmean(d.values()):+.3f} (won {sum(v>0 for v in d.values())}/{len(d)})"
            if sname == "synthetic":
                st = [v for k, v in d.items() if k.startswith(STABLE)]
                im = [v for k, v in d.items() if not k.startswith(STABLE)]
                line += f"   stable {statistics.fmean(st):+.3f}  impaired {statistics.fmean(im):+.3f}"
            print(line, flush=True)


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else "artifacts/v6/model.pt",
        {"v6 as shipped (sim)": {}, "own bound": {"bound_mode": "own"},
         "union of bounds": {"bound_mode": "union"}})
