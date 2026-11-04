"""Round 4 scoring/selection = round 2/3's rule and code, k3 as reference. python3 -I grid_analyze4.py [--stage 1|2]"""
from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "round3"))
import grid_analyze3  # noqa: E402,F401  (patches round 2's loader to also read round3/runs and round2/runs)
import grid_analyze2 as A  # noqa: E402

RES = HERE / "results"
_prev = A.load


def load(arm: str) -> dict:
    for p in (HERE / "runs" / f"{arm}.jsonl.gz", HERE / "runs" / f"{arm}.jsonl"):
        if p.exists():
            op = gzip.open(p, "rt") if p.suffix == ".gz" else p.open()
            with op as f:
                return {(e.get("split", "rp9"), e["i"]): e["m"] for e in map(json.loads, (x for x in f if x.strip())) if e.get("m")}
    return _prev(arm)


A.load = load


def gate_table(md: list[str], t: dict) -> None:
    """Extra reported tables (not in the score): rebuffer_ratio and startup_s, ML minus comparator, vs all 6 arms; lower is better for both.
    WIN = CI wholly < 0, LOSS = CI wholly > 0, else tie."""
    md.append("\nGate tables (reported, not scored; lower is better, WIN = CI wholly below 0, LOSS = wholly above):\n")
    md.append("| stratum | comparator | rebuffer_ratio diff [95% CI] | | startup_s diff [95% CI] | |\n|---|---|---|---|---|---|")
    for st in ("all", "hard"):
        for comp in [*A.SCORED, *A.DESCR]:
            cells = []
            for k in ("rebuffer_ratio", "startup_s"):
                d = t[st]["diffs"].get(f"{k}|{comp}")
                if not d:
                    cells += ["-", ""]
                    continue
                tag = "WIN" if d["hi"] < 0 else "LOSS" if d["lo"] > 0 else "tie"
                cells += [f"{d['mean']:.4g} [{d['lo']:.3g}, {d['hi']:.3g}]", tag]
            md.append(f"| {st} | {comp} | " + " | ".join(cells) + " |")


def main() -> None:
    grid = json.loads((HERE / "grid_v2.json").read_text())
    smp = json.loads((A.R1 / "devtrain_sample.json").read_text())
    stage = int(sys.argv[sys.argv.index("--stage") + 1]) if "--stage" in sys.argv else 1
    RES.mkdir(exist_ok=True)
    pool = [v["id"] for v in grid["variants"]]
    if stage == 1:
        seeds, vids = [0], ["k3", *pool]
    else:
        sel = json.loads((HERE / "selected4.json").read_text())["id"]
        seeds, vids = [0, 1, 2, 3, 4], ["k3", sel]
    allres, md = {}, [f"# Round 4 grid, stage {stage} (dev-train, seeds {seeds})\n"]
    for vid in vids:
        t = A.table(vid, seeds, smp)
        sc, bad = A.score(t)
        allres[vid] = {"table": t, "score": sc, "bad_cells": bad}
        md.append(f"\n## {vid}{' (reference)' if vid == 'k3' else ''}: score (min z over scored cells) {sc:.3f}; losing cells: {bad or 'none'}\n")
        A.md_table(md, t, A.SCORED)
        md.append("\nDescriptive (not scored):\n")
        A.md_table(md, t, A.DESCR)
        gate_table(md, t)
        md.append("\nOther metrics, ML mean (all / hard): " + "; ".join(f"{k} {t['all']['means'][k]:.4g} / {t['hard']['means'][k]:.4g}" for k in ("stall_count", "startup_s", "switches", "bitrate_kbps", "p1203")) + "\n")
    cand = [v for v in vids if v != "k3"] if stage == 1 else [vids[1]]
    feas = [v for v in cand if not allres[v]["bad_cells"]]
    best = max(feas or cand, key=lambda v: -1e9 if np.isnan(allres[v]["score"]) else allres[v]["score"])
    md.append(f"\nSelected (max score among feasible; if none feasible, max score overall): {best}; feasible: {feas or 'none'}")
    (RES / f"grid4_stage{stage}.json").write_text(json.dumps({"selected": best, "feasible": feas, "res": allres}, indent=1))
    (RES / f"GRID4_stage{stage}.md").write_text("\n".join(md) + "\n")
    if stage == 1:
        (HERE / "selected4.json").write_text(json.dumps({"id": best}))
    print("\n".join(md))


if __name__ == "__main__":
    main()
