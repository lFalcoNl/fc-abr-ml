"""Round 7 scoring = round 2's rule (grid_analyze2.table / score / md_table / boot) on round7/runs only. python3 -I analyze7.py [--stage 1|2]
stage 1: the six ML arms (seed 0); selected = max score among feasible (none feasible: max score overall) -> selected7.json. stage 2: selected, seeds 0-4."""
from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "round2"))
import grid_analyze2 as A  # noqa: E402

RES = HERE / "results"


def load(arm: str) -> dict:
    cands = [HERE / "runs" / f"{arm}.jsonl", HERE / "runs" / f"{arm}_s0.jsonl", HERE / "runs" / f"{arm}.jsonl.gz", HERE / "runs" / f"{arm}_s0.jsonl.gz"]
    for p in cands:
        if p.exists():
            with (gzip.open(p, "rt") if p.suffix == ".gz" else p.open()) as f:
                return {(e.get("split", "rp9"), e["i"]): e["m"] for e in map(json.loads, (x for x in f if x.strip())) if e.get("m")}
    return {}


A.load = load       # comparators are stored as runs/<comparator>_s0.jsonl; ML arms as runs/<id>_s<seed>.jsonl


def main() -> None:
    stage = int(sys.argv[sys.argv.index("--stage") + 1]) if "--stage" in sys.argv else 1
    smp = json.loads((A.R1 / "devtrain_sample.json").read_text())
    RES.mkdir(exist_ok=True)
    pool = ["g0", "h2", "k3", "n1", "n2", "k3_nodp"]
    seeds, vids = ([0], pool) if stage == 1 else ([0, 1, 2, 3, 4], [json.loads((HERE / "selected7.json").read_text())["id"]])
    allres, md = {}, [f"# Round 7 (simulator v2: 1-segment start), stage {stage} (dev-train, seeds {seeds})\n"]
    for vid in vids:
        t = A.table(vid, seeds, smp)
        sc, bad = A.score(t)
        allres[vid] = {"table": t, "score": sc, "bad_cells": bad}
        md.append(f"\n## {vid}: score (min z over scored cells) {sc:.3f}; losing cells: {bad or 'none'}\n")
        A.md_table(md, t, A.SCORED)
        md.append("\nDescriptive (not scored):\n")
        A.md_table(md, t, A.DESCR)
        md.append("\nOther metrics, ML mean (all / hard): " + "; ".join(f"{k} {t['all']['means'][k]:.4g} / {t['hard']['means'][k]:.4g}" for k in ("stall_count", "startup_s", "switches", "bitrate_kbps", "p1203")) + "\n")
    feas = [v for v in vids if not allres[v]["bad_cells"]]
    best = max(feas or vids, key=lambda v: -1e9 if np.isnan(allres[v]["score"]) else allres[v]["score"])
    md.append(f"\nSelected (max score among feasible; none feasible: max overall): {best}; feasible: {feas or 'none'}")
    (RES / f"grid7_stage{stage}.json").write_text(json.dumps({"selected": best, "feasible": feas, "res": allres}, indent=1))
    (RES / f"GRID7_stage{stage}.md").write_text("\n".join(md) + "\n")
    if stage == 1:
        (HERE / "selected7.json").write_text(json.dumps({"id": best}))
    print("\n".join(md))


if __name__ == "__main__":
    main()
