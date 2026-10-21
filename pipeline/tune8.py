#!/usr/bin/env python3
"""Equal-budget comparator tuning for PREREG8 (audit finding A3), on dev-select-6 (open data) by pooled linear QoE.

    cd abr_v2 && python ../pipeline/tune8.py play          # score every grid point (resumable)
    cd abr_v2 && python ../pipeline/tune8.py freeze        # write p8_runs/comparators8.json

Grids:
- TTP-MPC (fugu recipe), TTP-MPC6 (parity recipe), MPC and RobustMPC: horizon {3, 5, 8} x planning stall weight
  {16, 24, 32} x startup {lowest, own}; TTP-MPC and TTP-MPC6 each also with the predictor trained without rule A1
  (PREREG8_PLAN Amendment 1), the variant and setting with the higher pooled QoE chosen;
- BOLA: buffer target {6, 8, 10, 12, 15} s x startup {lowest, own};
- Pensieve-Puffer: no settings (each seed keeps its validation-selected checkpoint).
The learned comparators are tuned with their seed-0 networks; the chosen setting then applies to all 5 seeds.
"""
from __future__ import annotations

import json
import sys
from itertools import product
from pathlib import Path

import numpy as np

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))

import ml8  # noqa: E402

NETS = {"ttp_mpc": "pipeline/p8_models/ttp8_fugu_s0.npz", "ttp_mpc6": "pipeline/p8_models/ttp8_parity_s0.npz",
        "ttp_mpc_noa1": "pipeline/p8_models/ttp8_fugu_noa1_s0.npz",
        "ttp_mpc6_noa1": "pipeline/p8_models/ttp8_parity_noa1_s0.npz"}
VARIANTS = {"ttp_mpc": ("ttp_mpc", "ttp_mpc_noa1"), "ttp_mpc6": ("ttp_mpc6", "ttp_mpc6_noa1")}   # Amendment 1
OUT = ml8.RUNS / "comparators8.json"


def grid() -> dict[str, dict]:
    specs: dict[str, dict] = {}
    for name, (h, mu, st) in product(("ttp_mpc", "ttp_mpc6", "ttp_mpc_noa1", "ttp_mpc6_noa1", "mpc", "robustmpc"),
                                     product((3, 5, 8), (16.0, 24.0, 32.0), ("lowest", "own"))):
        spec = {"kind": "ttp_mpc8", "net": NETS[name]} if name in NETS else {"kind": f"{name}8"}
        specs[f"{name}|h{h}|mu{mu:g}|{st}"] = {**spec, "horizon": h, "mu": mu, "startup": st}
    for bt, st in product((6.0, 8.0, 10.0, 12.0, 15.0), ("lowest", "own")):
        specs[f"bola|bt{bt:g}|{st}"] = {"kind": "bola", "buffer_target_s": bt, "startup": st}
    return specs


def main() -> None:
    specs = grid()
    rows = ml8.play("dev6", list(range(1500)), specs, ml8.RUNS / "tune8" / "dev6_0_1500.jsonl")
    if sys.argv[1:] == ["freeze"]:
        pooled = {k: float(np.mean([r["m"][k]["qoe_lin"] for r in rows])) for k in specs}
        chosen = {}
        for name in ("ttp_mpc", "ttp_mpc6", "mpc", "robustmpc", "bola"):
            best = max((k for k in specs if k.split("|")[0] in VARIANTS.get(name, (name,))), key=lambda k: pooled[k])
            chosen[name] = {"label": best, "spec": specs[best], "pooled_qoe_lin": pooled[best]}
        OUT.write_text(json.dumps({"chosen": chosen, "pooled_qoe_lin": pooled,
                                   "rule": "max pooled linear QoE on dev-select-6 positions 0..1499"}, indent=1))
        for n, c in chosen.items():
            print(f"{n:10s} {c['label']:28s} QoE {c['pooled_qoe_lin']:.4f}")


if __name__ == "__main__":
    main()
