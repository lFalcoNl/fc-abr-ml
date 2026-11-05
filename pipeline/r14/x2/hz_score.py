"""Gate-2 screen statistic (X3's validated D300 estimator, LEDGER_X3 section 2 + amendment A1): paired cell - pick per window (pick = W3's runs/sel_v2ms rows at
instance i mod 2, V4-rescored), pooled 0.5 slow + 0.5 normal, recording-clustered bootstrap within strata (B = 2000, rng 31402).
S = dVMAF - 617 dReb (kappa frozen by X3).  Also dYin, deviations from the pick, latency.   python3 -I hz_score.py KEY[,KEY...]"""
import glob
import os
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CAND = HERE.parent / "w3" / "cand15"
P = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2"
TAG = "main@53b0c107+v4lead0.33"
KAPPA = 617.0
MET = {"vmaf": "vmaf_mean", "reb": "rebuffer_ratio", "yin": "yin_qoe_bitrate"}
SEL = {w["i"]: w for w in json.loads((CAND / "lists" / "sel.json").read_text())["windows"]}


def load(pattern):
    out = {}
    for f in glob.glob(str(pattern)):
        for l in open(f):
            r = json.loads(l)
            assert r.get("metrics") == TAG, f
            out[(r["i"], r["seed"])] = r
    return out


def main():
    ref = load(CAND / "runs" / "sel_v2ms" / f"{P}.sd*.jsonl")
    wins = [w["i"] for w in json.loads((HERE / "lists" / "D300.json").read_text())["windows"]]
    keys = [(i, i % 2) for i in wins]
    st = np.array([SEL[i]["stratum"] == "slow" for i in wins])
    rec = np.array([SEL[i]["name"].split("#")[0] for i in wins])
    rng = np.random.default_rng(31402)
    groups = {s: [np.flatnonzero((rec == r) & (st == s)) for r in np.unique(rec[st == s])] for s in (True, False)}
    draws = {s: rng.integers(0, len(groups[s]), (2000, len(groups[s]))) for s in groups}
    out = {}
    for key in sys.argv[1].split(","):
        var = load(CAND / "runs" / os.environ.get("X2_ROWS", "x2hz") / f"{key}.s*of*.jsonl")
        assert all(k in var for k in keys), (key, len(var))
        res, B = {}, {}
        for nm, f in MET.items():
            d = np.array([var[k]["m"][f] - ref[k]["m"][f] for k in keys])
            sums = {s: np.array([d[g].sum() for g in groups[s]]) for s in groups}
            cnts = {s: np.array([len(g) for g in groups[s]]) for s in groups}
            B[nm] = 0.5 * sums[True][draws[True]].sum(1) / cnts[True][draws[True]].sum(1) + 0.5 * sums[False][draws[False]].sum(1) / cnts[False][draws[False]].sum(1)
            res[nm] = {"pooled": float(0.5 * d[st].mean() + 0.5 * d[~st].mean()), "slow": float(d[st].mean()), "normal": float(d[~st].mean()),
                       "ci": [float(np.percentile(B[nm], 2.5)), float(np.percentile(B[nm], 97.5))]}
        Sb = B["vmaf"] - KAPPA * B["reb"]
        res["S"] = {"pooled": res["vmaf"]["pooled"] - KAPPA * res["reb"]["pooled"], "ci": [float(np.percentile(Sb, 2.5)), float(np.percentile(Sb, 97.5))]}
        res["dev_per_session"] = float(np.mean([var[k]["dev"] for k in keys]))
        res["lat_p99_max"] = float(max(var[k]["lat"][1] for k in keys)); res["lat_p99_median"] = float(np.median([var[k]["lat"][1] for k in keys]))
        res["kill"] = bool(res["S"]["pooled"] < 0)
        out[key] = res
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
