"""Descriptive re-score of the R14 E1 cells under the owner's new smoothness cell (coordinator 17:39Z): the SWITCH PART of |dSSIM| (stage0.split; STAGE0_R15.md).
Per cell (SEL 1200 imod K76 f100, runs/sel_v2imod_f100k76) the paired advantage (comparator - ML; positive = ML smoother) vs Fugu (mode c) and RobustMPC,
pooled 0.5 slow + 0.5 normal, recording-clustered bootstrap (B 2000, seed 14): est, 95% CI, z.  No decision.   python3 -I e1_switch.py"""
import glob
import json
from pathlib import Path

import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import stage0 as S0

HERE = Path(__file__).resolve().parent
V = [v["name"] for v in json.loads((HERE / "variants15_e1.json").read_text())["variants"]]
ss = S0.SM.load()["ssim"]["ssim_db"]


def sw(pat):
    out = {}
    for f in glob.glob(str(HERE / "runs" / pat)):
        for line in open(f):
            r = json.loads(line)
            out[r["i"]] = (S0.split(S0.v4_rungs(r), ss)[1], r["stratum"] == "slow", r["name"].split("#")[0])
    return out


comps = {"Fugu (mode c)": sw("sel_v2_x1ck76/released_fugu.s*"), "RobustMPC": sw("sel_v2k76imod/released_robustmpc.s*")}
ids = sorted(comps["RobustMPC"])
slow = np.array([comps["RobustMPC"][i][1] for i in ids])
recs = [comps["RobustMPC"][i][2] for i in ids]
ur = sorted(set(recs))
idx = np.array([ur.index(x) for x in recs])
rng = np.random.default_rng(14)
W = np.stack([np.bincount(rng.integers(0, len(ur), len(ur)), minlength=len(ur))[idx].astype(float) for _ in range(2000)])
pooled = lambda x, w: 0.5 * (w[..., slow] @ x[slow]) / w[..., slow].sum(-1) + 0.5 * (w[..., ~slow] @ x[~slow]) / w[..., ~slow].sum(-1)   # noqa: E731
L = ["# E1 cells under the new smoothness cell (|dSSIM| switch part), descriptive (f100, SEL 1200 imod K76)", "",
     "| cell | ML switch part (pooled) | adv vs Fugu: est [95% CI] z | adv vs RobustMPC: est [95% CI] z |", "|---|---|---|---|"]
for v in V:
    m = sw(f"sel_v2imod_f100k76/{v}.s*of32.jsonl")
    x_ml = np.array([m[i][0] for i in ids])
    cells = []
    for c in ("Fugu (mode c)", "RobustMPC"):
        d = np.array([comps[c][i][0] for i in ids]) - x_ml
        est, bs = pooled(d, np.ones(len(d))), pooled(d, W)
        lo, hi = np.percentile(bs, [2.5, 97.5])
        cells.append(f"{est:+.4f} [{lo:+.4f}, {hi:+.4f}] z {est / bs.std():.1f}")
    L.append(f"| {v.replace('srch_l', 'l').replace('_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever', '')} | {pooled(x_ml, np.ones(len(x_ml))):.4f} | " + " | ".join(cells) + " |")
txt = "\n".join(L) + "\n"
(HERE / "results" / "E1_SWITCHPART.md").write_text(txt)
print(txt)
