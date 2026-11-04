"""Paired window-bootstrap (2000 resamples, seed 15) of the binding gate quantity: slow-stratum (oracle slow VMAF - Fugu raw slow VMAF), 150 windows; plus exact distances.  python3 -I boot_fixed.py"""
import json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import glob
O = HERE.parent; W3 = O.parent
def load(p):
    d = {}
    for f in sorted(glob.glob(p)):
        for l in open(f):
            r = json.loads(l); d.setdefault(r["key"], {})[r["i"]] = r
    return d
comp = load(str(W3 / "cand15/runs/sel_v2/released_fugu.s*.jsonl"))["released_fugu"]
o = load(str(HERE / "runs/*.jsonl"))
sub = json.loads((O / "lists/subB.json").read_text())["slow"]
rng = np.random.default_rng(15)
idx = rng.integers(0, len(sub), (2000, len(sub)))
out = {}
for k in sorted(o):
    d = np.array([o[k][i]["m"]["vmaf_mean"] - comp[i]["m"]["vmaf_mean"] for i in sub])
    bs = d[idx].mean(1)
    out[k] = {"mean_adv_vs_fugu": float(d.mean()), "ci95": [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], "p_ge_0.5": float((bs >= 0.5).mean())}
    print(k, f"adv {d.mean():+.3f}  CI [{out[k]['ci95'][0]:+.3f}, {out[k]['ci95'][1]:+.3f}]  P(adv>=0.5)={out[k]['p_ge_0.5']:.2f}")
(HERE / "BOOT_FIXED.json").write_text(json.dumps(out, indent=1))
