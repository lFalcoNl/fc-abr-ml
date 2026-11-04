"""Round 8 scoring. python3 -I analyze8.py -> results/ROUND8.md, results/round8.json.
Strata: all (150), hard (150), overall (300, descriptive). ML-minus-comparator paired diff per window, 95% recording-clustered paired bootstrap
(pipeline/common.py recording_of; 4000 resamples of recordings, seed 14). WIN/tie/LOSS from the CI vs 0 using the metric's better-direction.
Selection score (round 2): min over {all,hard} x 4 scored comparators x 3 primaries of sign*mean/sd (sd = window-level sd of the diff).
Feasible = no primary/secondary cell (startup excluded) of the strata all/hard with CI wholly on the comparator side."""
from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from common import recording_of  # noqa: E402

SCORED = ["dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu"]
DESCR = ["released_bba", "released_mpc"]
VIDS = ["g0", "h2", "k3", "n2"]
PRIM = {"yin_qoe": +1, "rebuffer_ratio": -1, "vmaf_mean": +1}
SEC = {"stall_count": -1, "stall_s": -1, "bitrate_kbps": +1, "switches": -1, "p1203": +1, "yin_qoe_vmaf": +1, "worst_stall_s": -1,
       "worst_segment_bitrate_kbps": +1, "worst_switch_step_rungs": -1, "worst_segment_vmaf": +1, "stall_s_p90": -1, "stall_s_p99": -1}
B = 4000


def load(arm):
    out = {}
    with gzip.open(HERE / "runs" / f"{arm}.jsonl.gz", "rt") as f:
        for l in f:
            r = json.loads(l); out[(r["split"], r["i"])] = r
    return out


def val(r, k):
    if k.startswith("stall_s_p"):
        return r["m"]["stall_s"]
    return r["m"].get(k)


def stat(k, x):
    if k == "stall_s_p90": return float(np.percentile(x, 90))
    if k == "stall_s_p99": return float(np.percentile(x, 99))
    return float(np.mean(x))


def main():
    smp = json.loads((HERE.parent / "round1/devtrain_sample.json").read_text())
    arms = {a: load(a) for a in SCORED + DESCR + [f"ml_{v}" for v in VIDS]}
    strata = {"all": [tuple(c) for c in smp["all"]], "hard": [tuple(c) for c in smp["hard"]]}
    strata["overall"] = list(dict.fromkeys(strata["all"] + strata["hard"]))
    allm = list(PRIM) + list(SEC) + ["startup_s"]
    out = {"means": {}, "cells": {}, "n": {s: len(c) for s, c in strata.items()}}
    # per-arm means
    for a, rows in arms.items():
        out["means"][a] = {}
        for st, cs in strata.items():
            d = {}
            for k in allm:
                x = np.array([val(rows[c], k) if val(rows[c], k) is not None else np.nan for c in cs], float)
                d[k] = stat(k, x[~np.isnan(x)]) if (~np.isnan(x)).any() else float("nan")
            out["means"][a][st] = d
    # cells
    for vid in VIDS:
        ml = arms[f"ml_{vid}"]
        for st, cs in strata.items():
            recs = np.array([recording_of(ml[c]["name"]) for c in cs])
            ur, inv = np.unique(recs, return_inverse=True)
            rng = np.random.default_rng(14)
            draws = rng.integers(0, len(ur), (B, len(ur)))                 # same recording resamples for every cell of this stratum
            members = [np.where(inv == j)[0] for j in range(len(ur))]
            for comp in SCORED + DESCR:
                cm = arms[comp]
                for k in list(PRIM) + list(SEC):
                    a = np.array([val(ml[c], k) if val(ml[c], k) is not None else np.nan for c in cs], float)
                    b = np.array([val(cm[c], k) if val(cm[c], k) is not None else np.nan for c in cs], float)
                    ok = ~(np.isnan(a) | np.isnan(b))
                    if not ok.any():
                        continue
                    sgn = {**PRIM, **SEC}[k]
                    d = a - b
                    if k.startswith("stall_s_p"):
                        est = stat(k, a[ok]) - stat(k, b[ok])
                        bs = np.empty(B)
                        for t in range(B):
                            idx = np.concatenate([members[j] for j in draws[t]]); idx = idx[ok[idx]]
                            bs[t] = stat(k, a[idx]) - stat(k, b[idx])
                        sd = float("nan")
                    else:
                        est = float(d[ok].mean())
                        s = np.array([d[m][ok[m]].sum() for m in members]); n = np.array([ok[m].sum() for m in members], float)
                        bs = s[draws].sum(1) / n[draws].sum(1)
                        sd = float(d[ok].std(ddof=1))
                    lo, hi = float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))
                    mark = "WIN" if (sgn * lo > 0 if sgn > 0 else hi < 0) else "LOSS" if (hi < 0 if sgn > 0 else lo > 0) else "tie"
                    if sgn < 0 and lo > 0: mark = "LOSS"
                    out["cells"][f"{vid}|{st}|{comp}|{k}"] = {"mean": est, "lo": lo, "hi": hi, "sd": sd, "mark": mark,
                                                              "z": (sgn * est / sd) if sd and sd > 0 else None}
    # selection / feasibility
    out["variants"] = {}
    for vid in VIDS:
        zs, bad, primbad = [], [], []
        for st in ("all", "hard"):
            for comp in SCORED:
                for k in list(PRIM) + list(SEC):
                    c = out["cells"].get(f"{vid}|{st}|{comp}|{k}")
                    if c is None: continue
                    if k in PRIM and c["z"] is not None: zs.append(c["z"])
                    if c["mark"] == "LOSS": (bad.append(f"{st}/{comp}/{k}")); k in PRIM and primbad.append(f"{st}/{comp}/{k}")
        out["variants"][vid] = {"score": min(zs), "loss_cells": bad, "primary_loss_cells": primbad, "feasible": not bad}
    feas = [v for v in VIDS if out["variants"][v]["feasible"]]
    best = max(feas or VIDS, key=lambda v: out["variants"][v]["score"])
    out["best"], out["feasible"] = best, feas
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "round8.json").write_text(json.dumps(out, indent=1))
    # markdown
    md = ["# Round 8 re-baseline on sim14 (dev-train even positions; n all %d, hard %d, overall %d)\n" % tuple(out["n"].values())]
    md.append("## Per-arm means\n| arm | stratum | " + " | ".join(allm) + " |\n|---|---|" + "---|" * len(allm))
    for a in arms:
        for st in strata:
            md.append(f"| {a} | {st} | " + " | ".join(f"{out['means'][a][st][k]:.4g}" for k in allm) + " |")
    md.append("\n## Variants\n| variant | score (min z) | feasible | LOSS cells |\n|---|---|---|---|")
    for v in VIDS:
        r = out["variants"][v]; md.append(f"| {v} | {r['score']:.3f} | {r['feasible']} | {', '.join(r['loss_cells']) or 'none'} |")
    md.append(f"\nBest (max score among feasible, else overall): {best}; feasible: {feas or 'none'}\n")
    for vid in VIDS:
        md.append(f"\n## Cells {vid} (ML minus comparator, 95% CI, mark)\n| stratum | comparator | metric | diff [CI] | mark |\n|---|---|---|---|---|")
        for st in strata:
            for comp in SCORED + DESCR:
                for k in list(PRIM) + list(SEC):
                    c = out["cells"].get(f"{vid}|{st}|{comp}|{k}")
                    if c: md.append(f"| {st} | {comp} | {k} | {c['mean']:.4g} [{c['lo']:.4g}, {c['hi']:.4g}] | {c['mark']} |")
    (HERE / "results" / "ROUND8.md").write_text("\n".join(md) + "\n")
    print("\n".join(md[:70]))


if __name__ == "__main__":
    main()
