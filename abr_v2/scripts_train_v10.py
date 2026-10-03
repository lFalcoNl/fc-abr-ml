#!/usr/bin/env python3
"""v10: RL fine-tuning of v8's decision head, one seed per process. See V10_SELECTION_RULE.md."""
import json
import sys
from pathlib import Path

import torch

from abr.config import Config, policy_from_meta
from abr.data.real_traces import selected_train_val_suites as train_val_suites
from abr.data.scenarios import build_suite, build_training_suite
from abr.model.persistence import load_meta, load_network, save_checkpoint
from abr.training.rl_finetune import RLConfig, finetune


def main() -> None:
    seed, updates = int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 1500
    torch.set_num_threads(1)
    cfg = Config(); src = Path("artifacts/v8/model.pt"); out = Path("artifacts/v10"); out.mkdir(parents=True, exist_ok=True)
    meta = load_meta(src); net = load_network(src); pol = policy_from_meta(cfg.policy, meta)
    synth = build_training_suite(cfg.seeds.train, variants=4, duration_s=240,
                                 forbidden_seeds=cfg.seeds.all_forbidden_for_training)
    real, real_val = train_val_suites(Path(".").resolve().parent)
    val = build_suite(cfg.seeds.val, duration_s=240) + real_val
    print(f"[v10 seed{seed}] train {len(synth)} synthetic + {len(real)} real, val {len(val)}; "
          f"policy {dict(delta=pol.delta, max_up=pol.max_up, veto=pol.stall_veto_threshold, cold=pol.cold_start_model)}", flush=True)
    res = finetune(net.state_dict(), cfg.model, net.n_features, net.n_rungs, pol, synth + real, val,
                   RLConfig(updates=updates, seed=seed), log=lambda s: print(s, flush=True))
    m = dict(meta, parent="v8", method="A2C fine-tune of the decision head", rl_seed=seed,
             rl_best_update=res["best_update"], best_val_qoe=res["best_val_qoe"])
    save_checkpoint(out / f"seed{seed}.pt", res["state_dict"], cfg.model, net.n_features, net.n_rungs, meta=m)
    (out / f"seed{seed}_history.json").write_text(json.dumps(res["history"], indent=2))
    print(f"[v10 seed{seed}] saved: best update {res['best_update']} val_qoe={res['best_val_qoe']:.3f}", flush=True)


if __name__ == "__main__":
    main()
