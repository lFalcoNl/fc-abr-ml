#!/usr/bin/env python3
"""Equal-budget comparator tuning for PREREG8 (audit finding A3), on dev-select-6 (open data) by pooled linear QoE.

    cd abr_v2 && python ../pipeline/tune8.py play          # score every grid point (resumable)
    cd abr_v2 && python ../pipeline/tune8.py freeze        # write p8_runs/comparators8.json

Grids:
- TTP-MPC (fugu recipe), TTP-MPC6 (parity recipe), MPC and RobustMPC: horizon {3, 5, 8} x planning stall weight
  {16, 24, 32} x startup {lowest, own}; TTP-MPC and TTP-MPC6 each also with the predictor trained without rule A1
  (PREREG8_PLAN Amendment 1) and TTP-MPC with PREREG4's predictor (Amendment 2), the variant and setting with the
  highest pooled QoE chosen;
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
        "ttp_mpc6_noa1": "pipeline/p8_models/ttp8_parity_noa1_s0.npz",
        "ttp_mpc_p4": "pipeline/p4_models/ttp4_s0.npz", "ttp_mpc6_p6": "pipeline/p6_models/ttp6_s0.npz"}
# Amendments 1 and 2: each TTP comparator is its best label variant (A1, no-A1, PREREG4's single predictor)
VARIANTS = {"ttp_mpc": ("ttp_mpc", "ttp_mpc_noa1", "ttp_mpc_p4"), "ttp_mpc6": ("ttp_mpc6", "ttp_mpc6_noa1", "ttp_mpc6_p6")}
OUT = ml8.RUNS / "comparators8.json"


def grid() -> dict[str, dict]:
    specs: dict[str, dict] = {}
    for name, (h, mu, st) in product(("ttp_mpc", "ttp_mpc6", "ttp_mpc_noa1", "ttp_mpc6_noa1", "ttp_mpc_p4",
                                      "ttp_mpc6_p6", "mpc", "robustmpc"),
                                     product((3, 5, 8), (16.0, 24.0, 32.0), ("lowest", "own"))):
        spec = {"kind": "ttp_mpc8", "net": NETS[name]} if name in NETS else {"kind": f"{name}8"}
        specs[f"{name}|h{h}|mu{mu:g}|{st}"] = {**spec, "horizon": h, "mu": mu, "startup": st}
    for bt, st in product((6.0, 8.0, 10.0, 12.0, 15.0), ("lowest", "own")):
        specs[f"bola|bt{bt:g}|{st}"] = {"kind": "bola", "buffer_target_s": bt, "startup": st}
    for k in range(5):                                                     # Amendment 2: Pensieve variants
        specs[f"pensieve8|s{k}"] = {"kind": "pensieve", "net": f"pipeline/p8_models/pensieve8_s{k}.pt"}
    specs["pensieve_p4"] = {"kind": "pensieve", "net": "pipeline/p4_models/pensieve_puffer_s42.pt"}
    return specs


# grid points scored in separate run files as variants were added (each under 100 MB for the repository)
EXTRA = ("tune8n", "tune8p", "tune8q", "tune8r", "tune8s", "tune8t")


def rows_scored(specs: dict[str, dict]) -> list[dict]:
    """Every grid point's dev6 rows: the extra run files merged with the main one, the rest played (resumable)."""
    done: dict[int, dict] = {}
    for run in EXTRA:
        path = ml8.RUNS / run / "dev6_0_1500.jsonl"
        if path.exists():
            for e in (json.loads(x) for x in path.read_text().splitlines() if x.strip()):
                done.setdefault(e["i"], {"name": e["row"]["name"], "m": {}})["m"].update(e["row"]["m"])
    rest = {k: v for k, v in specs.items() if any(k not in done.get(i, {"m": {}})["m"] for i in range(1500))}
    main_rows = ml8.play("dev6", list(range(1500)), rest, ml8.RUNS / "tune8" / "dev6_0_1500.jsonl") if rest else []
    for i, r in enumerate(main_rows):
        done.setdefault(i, {"name": r["name"], "m": {}})["m"].update({k: r["m"][k] for k in rest})
    return [done[i] for i in range(1500)]


def main() -> None:
    specs = grid()
    rows = rows_scored(specs)
    if sys.argv[1:] == ["freeze"]:
        pooled = {k: float(np.mean([r["m"][k]["qoe_lin"] for r in rows])) for k in specs}
        chosen = {}
        for name in ("ttp_mpc", "ttp_mpc6", "mpc", "robustmpc", "bola"):
            best = max((k for k in specs if k.split("|")[0] in VARIANTS.get(name, (name,))), key=lambda k: pooled[k])
            chosen[name] = {"label": best, "spec": specs[best], "pooled_qoe_lin": pooled[best]}
        p8 = float(np.mean([pooled[f"pensieve8|s{k}"] for k in range(5)]))
        pensieve = "p4" if pooled["pensieve_p4"] > p8 else "p8"
        print(f"pensieve   5-seed retrained {p8:.4f} vs PREREG4 checkpoint {pooled['pensieve_p4']:.4f}: {pensieve}")
        OUT.write_text(json.dumps({"chosen": chosen, "pensieve": pensieve, "pooled_qoe_lin": pooled,
                                   "rule": "max pooled linear QoE on dev-select-6 positions 0..1499"}, indent=1))
        for n, c in chosen.items():
            print(f"{n:10s} {c['label']:28s} QoE {c['pooled_qoe_lin']:.4f}")


if __name__ == "__main__":
    main()
