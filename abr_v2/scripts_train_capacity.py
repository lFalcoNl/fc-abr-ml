#!/usr/bin/env python3
"""Train the capacity forecaster of the risk-controlled ABR on a TRAINING world bank.

Usage: PYTHONPATH=src python scripts_train_capacity.py <bank.npz> <out.pt>   Env: EPOCHS (12), SEED (0)
"""
from __future__ import annotations

import os
import sys
import time

import numpy as np
import torch

from abr.training.capacity import save_capacity, train_capacity


def main() -> None:
    """Fit and save."""
    bank, out = sys.argv[1], sys.argv[2]
    torch.set_num_threads(int(os.environ.get("THREADS", "4")))
    d = np.load(bank)
    t0 = time.time()
    net, meta = train_capacity(d["x"].astype(np.float32), d["fut"].astype(np.float32),
                               epochs=int(os.environ.get("EPOCHS", "12")), seed=int(os.environ.get("SEED", "0")),
                               log=lambda s: print(s, flush=True))
    meta.update(bank=bank, elapsed_s=time.time() - t0)
    save_capacity(out, net, meta)
    print(f"[capacity] -> {out} ({time.time() - t0:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
