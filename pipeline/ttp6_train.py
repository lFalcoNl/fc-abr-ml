#!/usr/bin/env python3
"""TTP-MPC's predictor retrained on the same TRAIN windows as the RC-ABR 6 forecaster (PREREG6 data parity).

    cd abr_v2 && python ../pipeline/ttp6_train.py [--bank-ranges 0:8000,10000:30000]

PREREG4's TTP (ttp4_s0.npz) was trained on 2000 TRAIN windows (positions 0..1699, 1700..1999 validation). This
runs the locked PREREG4 trainer (ttp4_train.main: same behaviours, features, network, loss and early stopping)
unchanged, on the forecaster's bank positions of the train6 split (puffer6, a superset of PREREG4's TRAIN in the
same hash order). The first 90% of the positions train and the last 10% validate. TRAIN-select (8000..9999) is
never used. Writes pipeline/p6_models/ttp6_s0.npz and ttp6_s0_meta.json; PREREG4's files are not touched.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))

import puffer4  # noqa: E402
import puffer6  # noqa: E402
import ttp4_train  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bank-ranges", default="0:8000,10000:30000")
    a = ap.parse_args()
    ranges = [[int(x) for x in r.split(":")] for r in a.bank_ranges.split(",")]
    positions = [p for lo, hi in ranges for p in range(lo, hi)]
    if set(positions) & set(range(8000, 10000)):
        raise SystemExit("TRAIN-select positions 8000..9999 may not be trained on")
    # the trainer indexes windows 0..N_WIN-1 through puffer4.load("train", idx): map them onto the bank positions of
    # train6. Forked workers inherit the patched loader.
    orig = puffer4.load
    puffer4.load = lambda split, idx=None: (puffer6.load("train6", [positions[i] for i in idx]) if split == "train"
                                           else orig(split, idx))
    tmp = PIPE / "p6_models" / "_ttp6_tmp"
    ttp4_train.N_WIN, ttp4_train.N_TRAIN, ttp4_train.OUT = len(positions), int(0.9 * len(positions)), tmp
    ttp4_train.main()
    meta_path = tmp / "ttp4_s0_meta.json"
    meta = json.loads(meta_path.read_text())
    meta["windows"] = (f"train6 positions {a.bank_ranges} (the RC-ABR 6 forecaster's bank); first 90% train, "
                       "last 10% validate")
    meta_path.write_text(json.dumps(meta, indent=1))
    for src, dst in (("ttp4_s0.npz", "ttp6_s0.npz"), ("ttp4_s0_meta.json", "ttp6_s0_meta.json")):
        shutil.move(str(tmp / src), str(PIPE / "p6_models" / dst))
    tmp.rmdir()
    print(f"[ttp6] wrote {PIPE / 'p6_models' / 'ttp6_s0.npz'}", flush=True)


if __name__ == "__main__":
    main()
