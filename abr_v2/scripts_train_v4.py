#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Train the v4 controller on BOTH substrates: synthetic scenarios and real traces.

Three changes against v2.2, each aimed at measured headroom rather than at the
number:

1. The quantile head is trained on the HORIZON MINIMUM goodput, the quantity the
   certificate's premise is actually about. v2.2 trained it on the next
   segment's throughput, which on these traces is routinely an order of
   magnitude larger (10261 vs 480 kbit/s at one sampled decision), so the bound
   was far too loose for a rung held across the whole horizon.
2. The quantile head's loss weight rises from 0.26 to 0.9. It sets the
   controller's legal ceiling yet was the most down-weighted head in the model.
3. Training traces mix the synthetic scenarios with REAL measured traces, from
   recordings disjoint from the real-trace evaluation set. v2.2 saw only the
   synthetic generator and transferred to real traces catastrophically.

Everything else, including the post-training validation sweeps of the veto,
the smoothness cap and delta, is identical to ``abr.cli train``.

Usage: PYTHONPATH=src python scripts_train_v3.py <artifacts-dir> [epochs]
"""
from __future__ import annotations

import json
import sys
import time
from dataclasses import replace
from pathlib import Path

from abr.config import Config
from abr.data.real_traces import train_suite as real_train_suite
from abr.data.scenarios import build_suite, build_training_suite
from abr.model.network import ABRNetwork
from abr.model.persistence import save_checkpoint
from abr.training.dataset import build_dataset
from abr.training.loop import train
from abr.training.select import best_delta, best_max_up


def main() -> None:
    art = Path(sys.argv[1] if len(sys.argv) > 1 else "artifacts/v4")
    epochs = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    art.mkdir(parents=True, exist_ok=True)
    repo = Path(__file__).resolve().parent.parent
    cfg = Config()
    train_cfg = replace(cfg.train, epochs=epochs, predictor_coef=0.9)

    synth = build_training_suite(cfg.seeds.train, variants=4, duration_s=240,
                                 forbidden_seeds=cfg.seeds.all_forbidden_for_training)
    real = real_train_suite(repo)
    val_traces = build_suite(cfg.seeds.val, duration_s=240)
    print(f"[v4] traces: {len(synth)} synthetic + {len(real)} real", flush=True)

    t0 = time.time()
    train_ds = build_dataset(synth + real, cfg.ladder, cfg.policy, cfg.features,
                             predictor_dims=cfg.model.predictor_dims)
    val_ds = build_dataset(val_traces, cfg.ladder, cfg.policy, cfg.features,
                           predictor_dims=cfg.model.predictor_dims)
    print(f"[v4] dataset {len(train_ds)} train / {len(val_ds)} val decisions "
          f"({time.time() - t0:.0f}s)", flush=True)

    result = train([], val_traces, train_cfg, cfg.model, cfg.ladder, cfg.policy,
                   mu=cfg.eval.mu_primary, train_ds=train_ds, val_ds=val_ds)

    net = ABRNetwork(result.model_cfg, result.n_features, result.n_rungs)
    net.load_state_dict(result.state_dict)
    sweep_pol = replace(cfg.policy, stall_veto_threshold=result.stall_veto_threshold)
    max_up, max_up_val = best_max_up(net, val_traces, cfg.ladder, sweep_pol, cfg.eval.mu_primary)
    delta, delta_val = best_delta(net, val_traces, cfg.ladder,
                                  replace(sweep_pol, max_up=max_up), cfg.eval.mu_primary)
    meta = {"best_epoch": result.best_epoch, "best_val_qoe": result.best_val_qoe,
            "best_val_rank_acc": result.best_val_rank_acc,
            "stall_veto_threshold": result.stall_veto_threshold,
            "max_up": max_up, "max_up_val_qoe": max_up_val,
            "delta": delta, "delta_val_qoe": delta_val,
            "n_synthetic_traces": len(synth), "n_real_traces": len(real),
            "predictor_coef": train_cfg.predictor_coef,
            "quantile_target": "horizon_minimum"}
    save_checkpoint(art / "model.pt", result.state_dict, result.model_cfg,
                    result.n_features, result.n_rungs, meta=meta)
    with open(art / "train_meta.json", "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=2, default=str)
    print(f"[v4] best_epoch={result.best_epoch} val_qoe={result.best_val_qoe:.3f} "
          f"veto={result.stall_veto_threshold:.2f} max_up={max_up} delta={delta:.2f} "
          f"total {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
