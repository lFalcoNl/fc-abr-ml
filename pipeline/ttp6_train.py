#!/usr/bin/env python3
"""TTP-MPC's predictor retrained on the same TRAIN windows as the RC-ABR 6 forecaster (PREREG6 fairness step).

    cd abr_v2 && python ../pipeline/ttp6_train.py

PREREG4's TTP (ttp4_s0.npz) was trained on TRAIN hash positions 0..1699 (1700..1999 validation). The RC-ABR 6
forecaster's bank uses positions 0..5999. This runs the locked PREREG4 trainer (ttp4_train.main, same behaviours,
features, network, loss and early stopping) unchanged, only on positions 0..5399 (5400..5999 validation). It
writes pipeline/p6_models/ttp6_s0.npz and ttp6_s0_meta.json. PREREG4's files are not touched.
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))

import ttp4_train  # noqa: E402

N_WIN, N_TRAIN = 6000, 5400


def main() -> None:
    tmp = PIPE / "p6_models" / "_ttp6_tmp"
    ttp4_train.N_WIN, ttp4_train.N_TRAIN, ttp4_train.OUT = N_WIN, N_TRAIN, tmp
    ttp4_train.main()
    for src, dst in (("ttp4_s0.npz", "ttp6_s0.npz"), ("ttp4_s0_meta.json", "ttp6_s0_meta.json")):
        shutil.move(str(tmp / src), str(PIPE / "p6_models" / dst))
    tmp.rmdir()
    print(f"[ttp6] wrote {PIPE / 'p6_models' / 'ttp6_s0.npz'}", flush=True)


if __name__ == "__main__":
    main()
