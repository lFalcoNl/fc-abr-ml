"""X3 screen statistics (LEDGER_X3.md section 2): paired variant - reference per window on a window set, pooled = 0.5 slow + 0.5 normal,
recording-clustered bootstrap within strata (B=2000, rng 31402).  Library + CLI:
  python3 -I score_x3.py validate            -> results/VALIDATION.md + validation.json (existing g8c K50 rows only)
  python3 -I score_x3.py screen REF VAR...   -> paired table on D300 (rows in $X3_OUT/rows/<tag>, rescored)"""
import glob
import json
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CAND = HERE.parent / "w3" / "cand15"
OUT = Path(os.environ.get("X3_OUT", "/home/user/x3out"))
VAL = OUT / "val"
MET = {"vmaf": "vmaf_mean", "reb": "rebuffer_ratio", "yin": "yin_qoe_bitrate"}
TAG = "main@53b0c107+v4lead0.33"
P40 = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2"
SEL = {w["i"]: w for w in json.loads((CAND / "lists" / "sel.json").read_text())["windows"]}


def rows(pattern):
    out = {}
    for f in glob.glob(pattern):
        for l in open(f):
            r = json.loads(l)
            assert r.get("metrics") == TAG, (f, r.get("metrics"))
            out[(r["i"], r.get("seed", SEL[r["i"]]["seed"]))] = r["m"]
    return out


def paired(var, ref, pick):
    """var/ref: {(i, seed): m}; pick: list of (i, seed) -> per-metric dict of diffs aligned with pick."""
    return {k: np.array([var[p][f] - ref[p][f] for p in pick]) for k, f in MET.items()}


def stat(diffs, wins, B=2000, seed=31402):
    """diffs: per-metric arrays aligned with wins (list of i). pooled 0.5/0.5 by stratum; clustered bootstrap by recording within strata."""
    st = np.array([SEL[i]["stratum"] == "slow" for i in wins])
    rec = np.array([SEL[i]["name"].split("#")[0] for i in wins])
    rng = np.random.default_rng(seed)
    res = {}
    groups = {}
    for s in (True, False):
        u = np.unique(rec[st == s])
        groups[s] = [np.flatnonzero((rec == r) & (st == s)) for r in u]
    draws = {s: rng.integers(0, len(groups[s]), (B, len(groups[s]))) for s in groups}
    for k, d in diffs.items():
        m = {s: d[st == s].mean() for s in (True, False)}
        sums = {s: np.array([d[g].sum() for g in groups[s]]) for s in groups}
        cnts = {s: np.array([len(g) for g in groups[s]]) for s in groups}
        bs = {s: sums[s][draws[s]].sum(1) / cnts[s][draws[s]].sum(1) for s in groups}
        pooled_b = 0.5 * bs[True] + 0.5 * bs[False]
        res[k] = {"pooled": 0.5 * m[True] + 0.5 * m[False], "slow": m[True], "normal": m[False], "se": float(pooled_b.std()),
                  "lo": float(np.percentile(pooled_b, 2.5)), "hi": float(np.percentile(pooled_b, 97.5)), "_b": pooled_b}
    return res


def S_of(r, kappa):
    b = r["vmaf"]["_b"] - kappa * r["reb"]["_b"]
    return {"S": r["vmaf"]["pooled"] - kappa * r["reb"]["pooled"], "lo": float(np.percentile(b, 2.5)), "hi": float(np.percentile(b, 97.5)), "se": float(b.std())}


def spearman(a, b):
    from scipy.stats import spearmanr
    return float(spearmanr(a, b).statistic)


def validate():
    D = [w["i"] for w in json.loads((HERE / "lists" / "D300.json").read_text())["windows"]]
    full_ids = sorted(SEL)
    cells5 = sorted({Path(f).name.split(".sd")[0] for f in glob.glob(str(VAL / "sel_v2ms" / "*.sd*.jsonl"))})
    cells5 = [c for c in cells5 if c != P40 and len(glob.glob(str(VAL / "sel_v2ms" / f"{c}.sd*.jsonl"))) >= 5]
    ref = rows(str(VAL / "sel_v2ms" / f"{P40}.sd*.jsonl"))
    imod = [(i, i % 5) for i in full_ids]
    # kappa (LEDGER amendment A1): pick l40 vs l160, full SEL imod (the l80 point has dReb ~ 0 under imod, so the l80 slope is degenerate)
    l80 = rows(str(VAL / "sel_v2ms" / "srch_l160_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2.sd*.jsonl"))
    r80 = stat(paired(l80, ref, imod), full_ids)
    kappa = r80["vmaf"]["pooled"] / r80["reb"]["pooled"]           # > 0: VMAF given up per unit rebuffer removed along the frontier
    seen = {}
    out = {"kappa": kappa, "l80_vs_l40_full": {k: {x: v[x] for x in ("pooled", "slow", "normal", "se")} for k, v in r80.items()}, "cells": {}}
    for D_name, Dw in (("D300", D), ("D600", [w["i"] for w in json.loads((HERE / "lists" / "D600.json").read_text())["windows"]])):
        sub = [(i, i % 2) for i in Dw]
        for c in cells5:
            var = rows(str(VAL / "sel_v2ms" / f"{c}.sd*.jsonl"))
            if len(var) < 6000:
                continue
            sig = tuple(sorted((k, round(v["vmaf_mean"], 9)) for k, v in var.items()))
            if seen.setdefault(sig, c) != c:                    # identical rows under another name (alias): counted once
                continue
            f = stat(paired(var, ref, imod), full_ids)
            s = stat(paired(var, ref, sub), Dw)
            out["cells"].setdefault(c, {"group": "5seed"})
            out["cells"][c]["full"] = {**{k: {x: v[x] for x in ("pooled", "se")} for k, v in f.items()}, "S": {x: v for x, v in S_of(f, kappa).items()}}
            out["cells"][c][D_name] = {**{k: {x: v[x] for x in ("pooled", "se")} for k, v in s.items()}, "S": S_of(s, kappa)}
        # single-seed cells (rows' own list seed); reference = the pick at that seed
        for c in ["c0_gnone_q0"] + sorted({Path(f).name.split(".s")[0] for f in glob.glob(str(VAL / "sel_v2" / "d1_*.jsonl"))}):
            var = rows(str(VAL / "sel_v2" / f"{c}.s*.jsonl"))
            keys = [(i, SEL[i]["seed"]) for i in full_ids]
            assert all(k in var for k in keys), c
            f = stat(paired(var, ref, keys), full_ids)
            s = stat(paired(var, ref, [(i, SEL[i]["seed"]) for i in Dw]), Dw)
            out["cells"].setdefault(c, {"group": "1seed"})
            out["cells"][c]["full"] = {**{k: {x: v[x] for x in ("pooled", "se")} for k, v in f.items()}, "S": S_of(f, kappa)}
            out["cells"][c][D_name] = {**{k: {x: v[x] for x in ("pooled", "se")} for k, v in s.items()}, "S": S_of(s, kappa)}
    summ = {}
    for D_name in ("D300", "D600"):
        for grp in ("5seed", "1seed", "all"):
            cs = [c for c, v in out["cells"].items() if grp == "all" or v["group"] == grp]
            g = {}
            for k in ("S", "vmaf", "reb"):
                fv = [out["cells"][c]["full"][k]["S" if k == "S" else "pooled"] for c in cs]
                sv = [out["cells"][c][D_name][k]["S" if k == "S" else "pooled"] for c in cs]
                se = [out["cells"][c]["full"][k]["se"] for c in cs]
                strong = [j for j in range(len(cs)) if abs(fv[j]) >= 2 * se[j]]
                g[k] = {"spearman": spearman(fv, sv), "sign_agree": sum(np.sign(fv[j]) == np.sign(sv[j]) for j in strong), "n_strong": len(strong)}
            summ[f"{D_name}/{grp}"] = {"n": len(cs), **g}
    out["summary"] = summ
    p5 = summ["D300/5seed"]
    signs = sum(p5[k]["sign_agree"] for k in ("S", "vmaf", "reb")), sum(p5[k]["n_strong"] for k in ("S", "vmaf", "reb"))
    out["pass_D300"] = bool(p5["S"]["spearman"] >= 0.7 and (signs[1] == 0 or signs[0] / signs[1] >= 0.8))
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "validation.json").write_text(json.dumps(out, indent=1, default=float))
    L = [f"# X3 screen validation (existing g8c K50 rows; LEDGER_X3 section 2)\n", f"kappa = {kappa:.1f} VMAF per unit rebuffer ratio "
         f"(amendment A1: pick l160 - l40 full SEL imod: dVMAF {r80['vmaf']['pooled']:+.3f}, dReb {r80['reb']['pooled']:+.5f})\n",
         "| set/group | n | Spearman S | Spearman dVMAF | Spearman dReb | sign agree S / VMAF / Reb (strong cells) |", "|---|---|---|---|---|---|"]
    for k, g in summ.items():
        L.append(f"| {k} | {g['n']} | {g['S']['spearman']:.2f} | {g['vmaf']['spearman']:.2f} | {g['reb']['spearman']:.2f} | "
                 f"{g['S']['sign_agree']}/{g['S']['n_strong']} {g['vmaf']['sign_agree']}/{g['vmaf']['n_strong']} {g['reb']['sign_agree']}/{g['reb']['n_strong']} |")
    L += [f"\nPASS (D300, 5-seed group: Spearman S >= 0.7, sign agreement >= 80%): {out['pass_D300']}\n",
          "| cell | group | full S [95%] | D300 S [95%] | full dVMAF | D300 dVMAF | full dReb | D300 dReb |", "|---|---|---|---|---|---|---|---|"]
    for c, v in sorted(out["cells"].items(), key=lambda kv: -kv[1]["full"]["S"]["S"]):
        f, s = v["full"], v["D300"]
        L.append(f"| {c.replace(P40, 'pick').replace('srch_', '').replace('_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1', '')} | {v['group']} | "
                 f"{f['S']['S']:+.3f} [{f['S']['lo']:+.3f}, {f['S']['hi']:+.3f}] | {s['S']['S']:+.3f} [{s['S']['lo']:+.3f}, {s['S']['hi']:+.3f}] | "
                 f"{f['vmaf']['pooled']:+.3f} | {s['vmaf']['pooled']:+.3f} | {f['reb']['pooled']:+.5f} | {s['reb']['pooled']:+.5f} |")
    (HERE / "results" / "VALIDATION.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[:12]))


if __name__ == "__main__":
    {"validate": validate}[sys.argv[1]]()
