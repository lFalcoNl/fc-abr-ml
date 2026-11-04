"""Round 9 lever check: round8's analysis (same bootstrap, seed 14, 4000, recording-clustered) on n2 (round8 rows) + the lever rows.
python3 -I analyze9.py [vid,...] -> results/ROUND9.md (all cell tables W/t/L), results/round9.json (cells, LOSS sets, removed/added vs n2)."""
from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "round8"))
import analyze8 as A  # noqa: E402

vids = (sys.argv[1] if len(sys.argv) > 1 else "sw2,sw4,r30,p05,c2,c2p,c2q").split(",")


R8 = A.HERE


def load(arm):
    for d in (HERE, R8):
        p = d / "runs" / f"{arm}.jsonl.gz"
        if p.exists():
            return {(r["split"], r["i"]): r for r in map(json.loads, gzip.open(p, "rt"))}
    raise FileNotFoundError(arm)


A.load = load
A.VIDS = ["n2", *vids]
A.HERE = HERE
A.main()
o = json.load(open(HERE / "results" / "round8.json"))
(HERE / "results" / "round8.json").rename(HERE / "results" / "round9.json")
(HERE / "results" / "ROUND8.md").rename(HERE / "results" / "ROUND9.md")
base = set(o["variants"]["n2"]["loss_cells"])
summ = {}
for v in vids:
    L = set(o["variants"][v]["loss_cells"])
    summ[v] = {"score": o["variants"][v]["score"], "n_loss": len(L), "removed": sorted(base - L), "added": sorted(L - base),
               "primary_loss": o["variants"][v]["primary_loss_cells"]}
o["lever_summary"] = summ
(HERE / "results" / "round9.json").write_text(json.dumps(o, indent=1))
print("n2 score", o["variants"]["n2"]["score"], "n_loss", len(base))
for v, s in summ.items():
    print(v, round(s["score"], 3), "nloss", s["n_loss"], "\n  removed", s["removed"], "\n  added", s["added"], "\n  primary", s["primary_loss"])
