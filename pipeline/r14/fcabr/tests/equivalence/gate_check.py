"""Gate (C2) check: fcabr.pipeline.gate on W3's committed E1 rows reproduces W3's committed gate.json per cell.

    python3 tests/equivalence/gate_check.py [CELL ...]      -> results/GATE_CHECK.json
Cells, rows and the analysis14 ref follow gate14/e1_gate.sh (SEL 1200 imod K76 f100, mode-c Fugu, B 10000, seed 14050).
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from fcabr.analysis import scorer_at  # noqa: E402
from fcabr.pipeline.gate import gate, read_arm  # noqa: E402

W3 = Path("/home/user/w3/pipeline/r14/w3")
REF = "48258a57"  # main commit whose analysis14 (90f7ccbe) produced gate14/results_standin/f100_*/gate.json
SKIP = {"cand", "standin", "analysis14_ref", "analysis14_sha256", "mean_secs_per_window_per_arm"}


def arms(key: str) -> dict[str, str]:
    r = str(W3 / "cand15" / "runs")
    return {
        "ml": f"{r}/sel_v2imod_f100k76/{key}.s*of32.jsonl",
        "dashjs_throughput": f"{r}/sel_v2k76imod/dashjs_throughput.s*",
        "dashjs_bola": f"{r}/sel_v2k76imod/dashjs_bola.s*",
        "released_robustmpc": f"{r}/sel_v2k76imod/released_robustmpc.s*",
        "released_fugu": f"{r}/sel_v2_x1ck76/released_fugu.s*",
    }


def main() -> int:
    keys = [v["name"] for v in json.loads((W3 / "cand15" / "variants15_e1.json").read_text())["variants"]]
    a = scorer_at(REF)
    out = {}
    for key in keys:
        cell = "f100_" + re.sub(r"srch_l(\d+)_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_", r"l\1_", key)
        if len(sys.argv) > 1 and cell not in sys.argv[1:]:
            continue
        want = json.loads((W3 / "gate14" / "results_standin" / cell / "gate.json").read_text())
        got = json.loads(json.dumps(gate(a, {x: read_arm(p) for x, p in arms(key).items()}, want["seed"], want["B"])))
        diff = sorted(k for k in want if k not in SKIP and want[k] != got.get(k))
        out[cell] = {"identical": not diff, "differs": diff, "decision": got["decision"], "min_z": got["primary_min_z"]}
        print(cell, out[cell], flush=True)
    (HERE / "results" / "GATE_CHECK.json").write_text(
        json.dumps({"analysis14_ref": REF, "cells": out}, indent=1) + "\n"
    )
    return 0 if all(v["identical"] for v in out.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
