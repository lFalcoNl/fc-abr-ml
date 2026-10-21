#!/usr/bin/env python3
"""Play one seed of an ML candidate on an open split (Part B screens), without the comparators.

    cd abr_v2 && python ../pipeline/screen8.py <name> --spec cand.json [--split dev6] [--seed 0]

Writes p8_runs/iter8/<name>/<split>_0_1500.jsonl (the file iter8.py reads, so a full run later reuses it) and
prints the seed's pooled metrics.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))

import ml8  # noqa: E402
import specs8  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--spec", required=True)
    ap.add_argument("--split", default="dev6", choices=ml8.OPEN_SPLITS)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    lab = f"ml_s{a.seed}"
    spec = {lab: specs8.ml(json.loads(Path(a.spec).read_text()))[lab]}
    rows = ml8.play(a.split, list(range(1500)), spec, ml8.RUNS / "iter8" / a.name / f"{a.split}_0_1500.jsonl")
    m = {k: float(np.mean([r["m"][lab][k] for r in rows])) for k in ml8.SUPERIOR + ("bitrate_mbps", "startup_s")}
    print(f"[screen8 {a.name} {a.split} s{a.seed}] " + " ".join(f"{k} {v:.4f}" for k, v in m.items()), flush=True)


if __name__ == "__main__":
    main()
