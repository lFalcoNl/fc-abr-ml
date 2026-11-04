"""Round 3 scoring/selection = round 2's rule and code (grid_analyze2), with h2 as reference. python3 -I grid_analyze3.py [--stage 1|2]"""
from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
R2 = HERE.parent / "round2"
sys.path.insert(0, str(R2))
import grid_analyze2 as A  # noqa: E402

RES = HERE / "results"


def load(arm: str) -> dict:
    for p in (HERE / "runs" / f"{arm}.jsonl.gz", HERE / "runs" / f"{arm}.jsonl", R2 / "runs" / f"{arm}.jsonl.gz"):
        if p.exists():
            op = gzip.open(p, "rt") if p.suffix == ".gz" else p.open()
            with op as f:
                return {(e.get("split", "rp9"), e["i"]): e["m"] for e in map(json.loads, (x for x in f if x.strip())) if e.get("m")}
    return _orig(arm)


_orig = A.load
A.load = load


def main() -> None:
    grid = json.loads((HERE / "grid.json").read_text())
    smp = json.loads((A.R1 / "devtrain_sample.json").read_text())
    stage = int(sys.argv[sys.argv.index("--stage") + 1]) if "--stage" in sys.argv else 1
    RES.mkdir(exist_ok=True)
    pool = [v["id"] for v in grid["variants"]]
    if stage == 1:
        seeds, vids = [0], ["h2", *pool]
    else:
        sel = json.loads((HERE / "selected3.json").read_text())["id"]
        seeds, vids = [0, 1, 2, 3, 4], ["h2", sel]
    allres, md = {}, [f"# Round 3 grid, stage {stage} (dev-train, seeds {seeds})\n"]
    for vid in vids:
        t = A.table(vid, seeds, smp)
        sc, bad = A.score(t)
        allres[vid] = {"table": t, "score": sc, "bad_cells": bad}
        md.append(f"\n## {vid}{' (reference)' if vid == 'h2' else ''}: score (min z over scored cells) {sc:.3f}; losing cells: {bad or 'none'}\n")
        A.md_table(md, t, A.SCORED)
        md.append("\nDescriptive (not scored):\n")
        A.md_table(md, t, A.DESCR)
        md.append("\nOther metrics, ML mean (all / hard): " + "; ".join(f"{k} {t['all']['means'][k]:.4g} / {t['hard']['means'][k]:.4g}" for k in ("stall_count", "startup_s", "switches", "bitrate_kbps", "p1203")) + "\n")
    cand = [v for v in vids if v != "h2"] if stage == 1 else [vids[1]]
    feas = [v for v in cand if not allres[v]["bad_cells"]]
    best = max(feas or cand, key=lambda v: -1e9 if np.isnan(allres[v]["score"]) else allres[v]["score"])
    md.append(f"\nSelected (max score among feasible; if none feasible, max score overall): {best}; feasible: {feas or 'none'}")
    (RES / f"grid3_stage{stage}.json").write_text(json.dumps({"selected": best, "feasible": feas, "res": allres}, indent=1))
    (RES / f"GRID3_stage{stage}.md").write_text("\n".join(md) + "\n")
    if stage == 1:
        (HERE / "selected3.json").write_text(json.dumps({"id": best}))
    print("\n".join(md))


if __name__ == "__main__":
    main()
