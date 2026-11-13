#!/usr/bin/env python3
"""Bitwise identity of realdash14/fcabr_accel.transfer with fcabr.batch_search._transfer (the original, unmodified).
Random batches over many shapes, plus adversarial cases: transfers that end exactly on a tick boundary, sizes equal to running capacity
sums, start times on integers, tiny capacities (long transfers through many 16-tick chunks and around the 240-tick wrap), sizes that hit
MAX_DOWNLOAD_S (capped and uncapped results), zero sizes.  PASS = every output identical bit for bit (int64 view).
    cd abr_v2 && PYTHONPATH=src:../pipeline:../pipeline/r14 python3 ../realdash14/tests/test_fcabr_accel.py"""
import sys
from pathlib import Path

import numpy as np

KIT = Path(__file__).resolve().parents[2]
for p in (KIT / "pipeline" / "r14" / "fcabr", KIT / "realdash14"):
    sys.path.insert(0, str(p))
import fcabr.batch_search as bs  # noqa: E402

ORIG = bs._transfer
import fcabr_accel  # noqa: E402

fcabr_accel.install()
NEW = fcabr_accel.transfer


def same(a, b):
    return a.shape == b.shape and np.array_equal(a.view(np.int64), b.view(np.int64))


def main():
    rng = np.random.default_rng(12345)
    n_cases = n_el = 0
    for trial in range(400):
        n_paths, n_ticks = int(rng.integers(1, 6)), int(rng.choice([60, 120, 240]))
        kb = rng.uniform(1.0, 12000.0, size=(n_paths, n_ticks))
        mode = trial % 6
        if mode == 1:
            kb = np.round(kb)                                              # integer capacities: exact sums and boundaries
        if mode == 2:
            kb[:, rng.integers(0, n_ticks, size=n_ticks // 2)] = rng.uniform(1e-9, 1e-3, size=n_ticks // 2)
        if mode == 3:
            kb[:] = 1e-6                                                   # everything hits MAX_DOWNLOAD_S
        m = int(rng.integers(1, 400))
        pid = rng.integers(0, n_paths, size=m)
        t0 = rng.uniform(0.0, 400.0, size=m)
        if mode in (1, 4):
            t0 = np.floor(t0) - 0.04                                       # start + rtt lands on an integer tick
        sz = rng.uniform(0.0, 80000.0, size=m)
        if mode == 4:                                                      # sizes equal to capacity sums from the start tick
            k = rng.integers(1, 30, size=m)
            sz = np.array([kb[pid[e], (int(t0[e] + 0.04) + np.arange(k[e])) % n_ticks].sum() for e in range(m)])
        if mode == 5:
            sz[: m // 4] = 0.0
        for capped_end in (True, False):
            a, b = ORIG(kb, pid, t0, sz, 0.04, capped_end), NEW(kb, pid, t0, sz, 0.04, capped_end)
            if not same(a, b):
                bad = np.flatnonzero(a.view(np.int64) != b.view(np.int64))
                print("MISMATCH trial", trial, "mode", mode, "capped_end", capped_end, "elements", bad[:5], a[bad[:3]], b[bad[:3]])
                sys.exit(1)
            n_cases += 1
            n_el += m
    print(f"FCABR_ACCEL_IDENTITY_OK {n_cases} batches, {n_el} elements, bitwise equal")


if __name__ == "__main__":
    main()
