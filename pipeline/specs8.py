#!/usr/bin/env python3
"""PREREG8 spec files: the final comparator roster (tuned settings, 5 seeds where learned) and ML candidates.

    python pipeline/specs8.py comparators                    # -> p8_specs/comparators8_final.json
    python pipeline/specs8.py ml <name> <ml spec json>       # -> p8_specs/ml_<name>.json (ml_s0..ml_s4)

The comparators: TTP-MPC (fugu-recipe predictor sets 0..4), TTP-MPC6 (parity-recipe sets 0..4), each in the label
variant chosen by tuning (A1 or no-A1, Amendment 1), MPC, RobustMPC,
BOLA at the settings frozen by ``tune8.py freeze`` (p8_runs/comparators8.json), and Pensieve-Puffer seeds 0..4.
An ML spec is a roster8 spec whose "seeds" list gives each seed's {"net_path", "ttp_net"}; the rest are settings.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PIPE = Path(__file__).resolve().parent
SPECS = PIPE / "p8_specs"


P4_SINGLE = ("pipeline/p4_models/ttp4_s0.npz", "pipeline/p6_models/ttp6_s0.npz")   # single earlier checkpoints
PENSIEVE_P4 = "pipeline/p4_models/pensieve_puffer_s42.pt"


def comparators() -> dict[str, dict]:
    frozen = json.loads((PIPE / "p8_runs" / "comparators8.json").read_text())
    out: dict[str, dict] = {}
    for name, c in frozen["chosen"].items():
        if "net" in c["spec"] and c["spec"]["net"] not in P4_SINGLE:   # seed k uses set k of the tuned recipe
            for k in range(5):
                out[f"{name}_s{k}"] = {**c["spec"], "net": c["spec"]["net"].replace("_s0.npz", f"_s{k}.npz")}
        else:
            out[name] = c["spec"]
    if frozen.get("pensieve") == "p4":                                  # Amendment 2
        out["pensieve_puffer"] = {"kind": "pensieve", "net": PENSIEVE_P4}
    else:
        for k in range(5):
            out[f"pensieve_puffer_s{k}"] = {"kind": "pensieve", "net": f"pipeline/p8_models/pensieve8_s{k}.pt"}
    return out


def ml(spec: dict) -> dict[str, dict]:
    seeds = spec.pop("seeds")
    return {f"ml_s{k}": {**spec, **s} for k, s in enumerate(seeds)}


def main() -> None:
    if sys.argv[1] == "comparators":
        (SPECS / "comparators8_final.json").write_text(json.dumps(comparators(), indent=1))
    elif sys.argv[1] == "ml":
        (SPECS / f"ml_{sys.argv[2]}.json").write_text(json.dumps(ml(json.loads(Path(sys.argv[3]).read_text())), indent=1))


if __name__ == "__main__":
    main()
