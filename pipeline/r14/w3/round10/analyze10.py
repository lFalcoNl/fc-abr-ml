"""Round 10: round-8 analysis rule with q4 as reference. python3 -I analyze10.py -> results/ROUND10.md, round10.json."""
from __future__ import annotations
import gzip, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "round8"))
import analyze8 as A  # noqa: E402
R8 = A.HERE
vids = (sys.argv[1] if len(sys.argv) > 1 else "sw48,sw96,p02,mu2,ld075").split(",")
OUT = sys.argv[2] if len(sys.argv) > 2 else "10"


def load(arm):
    for d in (HERE, HERE.parent / "round9", R8):
        p = d / "runs" / f"{arm}.jsonl.gz"
        if p.exists():
            return {(r["split"], r["i"]): r for r in map(json.loads, gzip.open(p, "rt"))}
    raise FileNotFoundError(arm)


A.load = load
A.VIDS = ["q4", *vids]
A.HERE = HERE
A.main()
o = json.load(open(HERE / "results" / "round8.json"))
(HERE / "results" / "round8.json").unlink()
(HERE / "results" / "ROUND8.md").rename(HERE / "results" / f"ROUND{OUT}.md")
base = set(o["variants"]["q4"]["loss_cells"])
o["lever_summary"] = {v: {"score": o["variants"][v]["score"], "n_loss": len(o["variants"][v]["loss_cells"]), "loss": o["variants"][v]["loss_cells"],
                          "removed": sorted(base - set(o["variants"][v]["loss_cells"])), "added": sorted(set(o["variants"][v]["loss_cells"]) - base)} for v in vids}
(HERE / "results" / f"round{OUT}.json").write_text(json.dumps(o, indent=1))
