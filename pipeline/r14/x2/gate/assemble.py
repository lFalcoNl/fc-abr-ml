"""Assemble a score_gate14 stand-in input for one ML cell on SEL 1200 (imod), with W3's comparator rows exactly as in W3's plumb_k76 preview:
dashjs_throughput = runs/sel_v2, dashjs_bola = runs/sel_v2bf (fixed BOLA), released_robustmpc = runs/sel_v2k76, released_fugu = runs/sel_v2_x1ck76 (mode-c, K76).
ml = the given rows (V4-rescored, one row per SEL window).  Rows get "slow" from "stratum".  Writes gate14/results_standin/<cand>/<arm>.jsonl.gz.
  python3 -I assemble.py CAND ML_GLOB"""
import glob
import gzip
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W3 = HERE.parent.parent / "w3"
RUNS = W3 / "cand15" / "runs"
TAG = "main@53b0c107+v4lead0.33"
ARMS = {"dashjs_throughput": "sel_v2/dashjs_throughput.s*of*.jsonl", "dashjs_bola": "sel_v2bf/dashjs_bola.s*of*.jsonl",
        "released_robustmpc": "sel_v2k76/released_robustmpc.s*of*.jsonl", "released_fugu": "sel_v2_x1ck76/released_fugu.s*of*.jsonl"}


def load(pattern, imod=False):
    out = {}
    for f in glob.glob(str(pattern)):
        for l in open(f):
            if not l.strip():
                continue
            r = json.loads(l)
            assert r.get("metrics") == TAG, f
            if imod and "seed" in r and r["seed"] != r["i"] % 5:
                continue
            r["slow"] = r["stratum"] == "slow"
            out[r["i"]] = r
    return out


def main():
    cand, ml = sys.argv[1], sys.argv[2]
    d = W3 / "gate14" / "results_standin" / cand
    d.mkdir(parents=True, exist_ok=True)
    sets = {"ml": load(ml if ml.startswith("/") else RUNS / ml, imod=True)}
    for arm, p in ARMS.items():
        sets[arm] = load(RUNS / p)
    for arm, rows in sets.items():
        assert len(rows) == 1200, (arm, len(rows))
        with gzip.open(d / f"{arm}.jsonl.gz", "wt") as fh:
            for i in sorted(rows):
                fh.write(json.dumps(rows[i]) + "\n")
    print("assembled", cand, {a: len(r) for a, r in sets.items()})


main()
