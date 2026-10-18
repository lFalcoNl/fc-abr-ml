#!/usr/bin/env python3
"""The ML's own transmission-time predictors for the hybrid RC-ABR 6, one per ML seed (PREREG6).

    cd abr_v2 && python ../pipeline/ml6_ttp.py [--bank-ranges 0:8000,10000:30000]

The hybrid DP mixes the capacity forecast with a transmission-time predictor. The ML must not borrow a
comparator's network (TTP-MPC6 uses ttp6_s0.npz), so this trains five independent sets, seeds 1..5, with the
locked PREREG4/Fugu-approximation recipe:
- data: the forecaster's bank windows of train6, generated once by ttp4_train.gen;
- network and loss: fugu_train.train_step, the same as TTP-MPC6's;
- seeds: step i of ML seed k uses 100 k + i, so no set shares an initialisation or batch order with TTP-MPC6
  (seed i).

Writes pipeline/p6_models/ml_ttp_s{1..5}.npz and ml_ttp.json. TRAIN-select (8000..9999) is never used.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np

PIPE = Path(__file__).resolve().parent
REPO = PIPE.parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(REPO / "abr_v2" / "src"))
sys.path.insert(0, str(REPO / "analysis_nistall"))

import puffer4  # noqa: E402
import puffer6  # noqa: E402
import ttp4_train  # noqa: E402

N_SETS = 5


def main() -> None:
    from fugu_train import train_step
    from abr.policy.ttp_mpc import H_MAX
    ap = argparse.ArgumentParser()
    ap.add_argument("--bank-ranges", default="0:8000,10000:30000")
    a = ap.parse_args()
    positions = [p for r in a.bank_ranges.split(",") for p in range(*(int(x) for x in r.split(":")))]
    if set(positions) & set(range(8000, 10000)):
        raise SystemExit("TRAIN-select positions 8000..9999 may not be trained on")
    orig = puffer4.load
    puffer4.load = lambda split, idx=None: (puffer6.load("train6", [positions[i] for i in idx]) if split == "train"
                                           else orig(split, idx))
    t0 = time.time()
    workers = int(os.environ.get("WORKERS", "4"))
    n_tr = int(0.9 * len(positions))
    tr, va = ttp4_train.gen(list(range(n_tr)), workers), ttp4_train.gen(list(range(n_tr, len(positions))), workers)
    print(f"[ml6_ttp] examples ready ({time.time() - t0:.0f}s)", flush=True)
    allx = np.concatenate([tr[i][0] for i in tr])
    mu, sd = allx.mean(0), allx.std(0) + 1e-6
    del allx
    out: dict[str, Any] = {"windows": f"train6 positions {a.bank_ranges}; first 90% train, last 10% validate",
                           "sets": []}
    for k in range(1, N_SETS + 1):
        save: dict[str, Any] = {"mu": mu.astype(np.float32), "sd": sd.astype(np.float32), "n_steps": H_MAX, "n_layers": 3}
        ces = {}
        for i in range(1, H_MAX + 1):
            w, b, ce = train_step(tr[i][0], tr[i][1], va[i][0], va[i][1], mu, sd, 100 * k + i,
                                  lambda s, i=i, k=k: print(f"[ml6_ttp s{k} step {i}] {s}", flush=True))
            for j in range(3):
                save[f"w{i - 1}_{j}"], save[f"b{i - 1}_{j}"] = w[j], b[j]
            ces[f"step{i}"] = round(ce, 4)
        path = PIPE / "p6_models" / f"ml_ttp_s{k}.npz"
        np.savez(path, **save)
        out["sets"].append({"seed": k, "net": str(path.relative_to(REPO)),
                            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "val_ce": ces})
        print(f"[ml6_ttp] set {k} written ({time.time() - t0:.0f}s)", flush=True)
    (PIPE / "p6_models" / "ml_ttp.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
