#!/usr/bin/env python3
"""Play an RC-ABR 9 family on TRAIN-select at a grid of one setting (rule P8-BOLA-seedcal-rule's input).

    cd abr_v2 && python ../pipeline/cal9.py cand9_bk1_9.json c9 [--caps 0.0007,0.001,0.0013,0.00175,0.0023,0.003]
    cd abr_v2 && python ../pipeline/cal9.py cand9_sp.json c9p --key stall_price --caps 500,1000,2000

For every value, all 5 seeds of p8_specs/<spec> with that setting (default: stall_cap) play TRAIN-select positions
0..999 (train6 8000..8999) into p8_runs/iter8/<run_name>/trainsel_0_1000.jsonl (resumable), the files
``seedcal8.py`` and ``frontier9.py`` read. No dev6 or devcheck data is read.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))

import ml8  # noqa: E402
import specs8  # noqa: E402

CAPS = "0.0007,0.001,0.0013,0.00175,0.0023,0.003"


def run_name(prefix: str, value: float, key: str = "stall_cap") -> str:
    """A cap as <prefix><cap x 1e5> (the PREREG8 names); any other setting as <prefix><value>."""
    return f"{prefix}{int(round(value * 100000))}" if key == "stall_cap" else f"{prefix}{value:g}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("prefix")
    ap.add_argument("--caps", default=CAPS, help="the grid of values")
    ap.add_argument("--key", default="stall_cap", help="the setting the grid is of")
    a = ap.parse_args()
    for cap in (float(c) for c in a.caps.split(",")):
        spec = json.loads((specs8.SPECS / a.spec).read_text())
        spec[a.key] = cap
        run = run_name(a.prefix, cap, a.key)
        ml8.play("trainsel", list(range(1000)), specs8.ml(spec), ml8.RUNS / "iter8" / run / "trainsel_0_1000.jsonl")
        print(f"[cal9] {run} done", flush=True)


if __name__ == "__main__":
    main()
