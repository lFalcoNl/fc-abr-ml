"""Agreement report: learner at its own visited states on FRESH recordings (learner rows: a = played rung, y = oracle rung there).  python3 -I report.py"""
import glob, json, sys
from pathlib import Path
import numpy as np
sys.path[:0] = [str(Path(__file__).resolve().parent)]
from label import DATA
out = {}
for f in sorted(glob.glob(str(DATA / "learner_r*_lam*_d*.s*.jsonl"))):
    tag = Path(f).name.split(".s")[0]
    for l in open(f):
        r = json.loads(l)
        o = out.setdefault((tag, r["stratum"]), [[], []]); o[0] += r["a"]; o[1] += r["y"]
for (tag, st), (a, y) in sorted(out.items()):
    a, y = np.array(a), np.array(y)
    print(f"{tag:28s} {st:7s} n={len(y):6d} top1={np.mean(a == y):.3f} mean|diff|={np.mean(np.abs(a - y)):.3f} within1={np.mean(np.abs(a - y) <= 1):.3f}")
