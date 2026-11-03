"""Compact stage-1 table from results/grid_stage1.json -> results/STAGE1_TABLE.md (diff [CI] (z) per variant/stratum/comparator)."""
import json
from pathlib import Path
H = Path(__file__).resolve().parent
r = json.loads((H / "results/grid_stage1.json").read_text())["res"]
out = ["| variant | stratum | comp | Yin diff [CI] (z) | VMAF diff [CI] (z) | rebuf-ratio diff [CI] (z) |", "|---|---|---|---|---|---|"]
for v, x in r.items():
    for st in ("all", "hard"):
        for c, cn in (("dashjs_throughput", "thr"), ("dashjs_bola", "bola")):
            cells = []
            for k in ("yin_qoe", "vmaf_mean", "rebuffer_ratio"):
                d = x["table"][st]["diffs"][f"{k}|{c}"]
                z = d["mean"] / d["sd"] if d["sd"] > 0 else float("nan")
                cells.append(f"{d['mean']:.4g} [{d['lo']:.4g},{d['hi']:.4g}] ({z:.2f})")
            out.append(f"| {v} | {st} | {cn} | " + " | ".join(cells) + " |")
(H / "results/STAGE1_TABLE.md").write_text("\n".join(out) + "\n")
