#!/usr/bin/env python3
"""One training cycle of the loop: new forecasters on the TRAIN recordings only, then a candidate file.

    cd abr_v2 && python ../pipeline/train_cycle.py <cycle.json>

cycle.json:
  {"tag": "dg1",                                  # model files evidence/real10/models/<tag>_s<seed>.pt
   "name": "c3_dagger2",                          # candidate name -> pipeline/candidates/<name>.json
   "description": "...",
   "base_candidate": "pipeline/candidates/c1_ow05_ff12.json",   # baseline_params and spec template
   "cfg": {...},                                  # controller cfg overrides for the new candidate
   "dagger": [{"candidate": "...json", "cfg": {...}}],          # deployed controllers added as behaviours
   "seeds": 5, "ensemble": 5, "first_seed": 100, "epochs": 24, "hidden": 256,
   "tau_w": [...], "s_w": [...],                  # optional pinball weights per quantile / horizon (TAUS, CUM_GRID_S)
   "puffer_train": 2000,                           # optional: add the first N Puffer TRAIN windows (PREREG3 hash order)
   "bank_max": 1200000}                            # optional: train on a fixed seeded subsample of the bank

Bank: the onpbig behaviours (RobustMPC, BOLA, EWMA, the rc_s0 on-policy controller) plus each "dagger"
controller (its seed-0 spec with its cfg), run on the 95 real10 TRAIN recordings (PREREG section 1), plus Puffer TRAIN windows if asked
(PREREG3). No dev or test window is read. Every finished net is saved at once; a rerun skips nets already on disk (resumable).
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from common import ABR, PIPE, load_json

MODELS = ABR / "evidence" / "real10" / "models"


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _bank_part(args: tuple[list, list]) -> tuple[np.ndarray, np.ndarray]:
    import torch
    import scripts_real10 as V1
    import scripts_real10_v4 as V4
    from abr.config import Config
    from abr.policy.classics import BOLAPolicy, EWMAPolicy, RobustMPCPolicy
    from abr.policy.lookahead import build_bank
    torch.set_num_threads(1)
    traces, dagger_specs = args
    cfg = Config()
    beh = [RobustMPCPolicy(cfg.ladder, horizon=cfg.policy.horizon, mu=16.0), BOLAPolicy(cfg.ladder),
           EWMAPolicy(cfg.ladder),
           V1.ml_policy("onpolicy", {"net": "evidence/real10/models/rc_s0.pt", "use_rtt": False,
                                     "cfg": {"mode": "chance", "alpha": 0.03, "z0": 14.0}})]
    beh += [V4.policy(f"dagger{i}", s) for i, s in enumerate(dagger_specs)]
    b = build_bank(traces, cfg.ladder, beh, True)
    return b.x, b.fut


def _train_one(args: tuple) -> str:
    import torch
    from abr.training.capacity import save_capacity, train_capacity
    torch.set_num_threads(1)
    x, fut, seed, epochs, hidden, path, tau_w, s_w = args
    net, meta = train_capacity(x, fut, epochs=epochs, seed=seed, block=500, hidden=hidden, tau_w=tau_w, s_w=s_w,
                               log=lambda s: print(f"[{Path(path).stem}] {s}", flush=True))
    save_capacity(path, net, meta)
    return path


def main() -> None:
    c = load_json(sys.argv[1])
    workers = int(os.environ.get("WORKERS", "4"))
    base = load_json(PIPE.parent / c["base_candidate"])
    n_seeds, ens, s0 = int(c.get("seeds", 5)), int(c.get("ensemble", 5)), int(c.get("first_seed", 100))
    paths = [[MODELS / f"{c['tag']}_s{s0 + i * ens + j}.pt" for j in range(ens)] for i in range(n_seeds)]
    todo = [(i, j) for i in range(n_seeds) for j in range(ens) if not paths[i][j].exists()]
    t0 = time.time()
    if todo:
        import scripts_real10 as V1
        scen, splits = V1.load_split()
        train = [t for s in scen for t in splits[s["key"]]["train"]]
        if int(c.get("puffer_train", 0)) > 0:          # PREREG3: a fixed sample of Puffer TRAIN windows
            from puffer_train import load_sample
            train = train + load_sample(int(c["puffer_train"]))
        dspecs = []
        for d in c.get("dagger", []):
            sp = load_json(PIPE.parent / d["candidate"])["seeds"][0]["spec"]
            dspecs.append({**sp, "cfg": {**sp["cfg"], **d.get("cfg", {})}})
        bank = PIPE / "dev_runs" / "train" / f"bank_{c['tag']}.npz"
        bank.parent.mkdir(parents=True, exist_ok=True)
        if bank.exists():
            z = np.load(bank)
            x, fut = z["x"], z["fut"]
        else:
            with ProcessPoolExecutor(workers) as ex:
                parts = list(ex.map(_bank_part, [(train[i::workers], dspecs) for i in range(workers)]))
            x = np.concatenate([p[0] for p in parts]).astype(np.float32)[:, :9]
            fut = np.concatenate([p[1] for p in parts]).astype(np.float32)
            np.savez(bank, x=x, fut=fut)
        bank_max = int(c.get("bank_max", 0))
        if bank_max and x.shape[0] > bank_max:      # a fixed, seeded subsample of the situations (training cost)
            keep = np.sort(np.random.default_rng(int(hashlib.sha256(c["tag"].encode()).hexdigest()[:8], 16))
                           .choice(x.shape[0], size=bank_max, replace=False))
            x, fut = x[keep], fut[keep]
            print(f"[cycle {c['tag']}] bank subsampled to {bank_max} situations", flush=True)
        print(f"[cycle {c['tag']}] {len(train)} train recordings, bank {x.shape[0]} situations, "
              f"{len(dspecs)} dagger behaviours, {time.time() - t0:.0f}s", flush=True)
        jobs = [(x, fut, s0 + i * ens + j, int(c.get("epochs", 24)), int(c.get("hidden", 256)), str(paths[i][j]),
                 c.get("tau_w"), c.get("s_w")) for i, j in todo]
        with ProcessPoolExecutor(workers) as ex:
            for p in ex.map(_train_one, jobs):
                print(f"[cycle {c['tag']}] saved {p} at {time.time() - t0:.0f}s", flush=True)
    seeds = []
    for i in range(n_seeds):
        rel = [str(p.relative_to(ABR)) for p in paths[i]]
        spec = json.loads(json.dumps(base["seeds"][0]["spec"]))
        spec["net"] = rel
        spec["cfg"].update(c.get("cfg", {}))
        seeds.append({"forecaster_set": f"{c['tag']}_{i}", "checkpoints": {r: _sha(ABR / r) for r in rel}, "spec": spec})
    cand = {"name": c["name"], "description": c["description"], "seeds": seeds,
            "baseline_params": base["baseline_params"], "commit": "FILL_AT_COMMIT"}
    out = PIPE / "candidates" / f"{c['name']}.json"
    out.write_text(json.dumps(cand, indent=1))
    print(f"[cycle {c['tag']}] candidate {out}", flush=True)


if __name__ == "__main__":
    main()
