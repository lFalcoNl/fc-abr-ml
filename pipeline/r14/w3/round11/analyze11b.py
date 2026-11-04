"""Round 11 part 1: round-8 rule on ml_q4 (round9 rows), ml_q4n, ml_t4 (round10 rows), ml_t4n. python3 -I analyze11.py -> results/ROUND11.md, round11.json"""
from __future__ import annotations
import gzip, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "round8"))
import analyze8 as A  # noqa: E402
R8 = A.HERE


def load(arm):
    for d in (HERE, HERE.parent / "round10", HERE.parent / "round9", R8):
        p = d / "runs" / f"{arm}.jsonl.gz"
        if p.exists():
            return {(r["split"], r["i"]): r for r in map(json.loads, gzip.open(p, "rt"))}
    raise FileNotFoundError(arm)


A.load = load
A.VIDS = ["t4"] + [f"u{i}" for i in range(1, 13)]
A.HERE = HERE
A.main()
o = json.load(open(HERE / "results" / "round8.json"))
(HERE / "results" / "round8.json").rename(HERE / "results" / "round11b.json")
(HERE / "results" / "ROUND8.md").rename(HERE / "results" / "ROUND11B.md")
