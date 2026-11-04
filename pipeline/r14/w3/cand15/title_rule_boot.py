"""Title-rule test (LEDGER 488475f3), SEL only.  Recording-clustered paired bootstrap (analysis14 Boot, B=10000, seed 14050, same resamples for every statistic) of
anchor minus ablated cell on (a) the VMAF-vs-Fugu advantage, (b) the rebuffer-vs-BOLA advantage (raw and browser-calibrated BOLA), (c) the minimum one-sided z over the 12
primaries.  One-sided: H1 = anchor better (difference > 0); p = (1 + #{boot diff <= 0}) / (B + 1) (analysis14's convention).
  python3 -I title_rule_boot.py [--rows sel_v2] [--b 10000]  ->  results/sel_v2/title_rule_boot.json
(c) statistic T = min_k adv_k / se_k over the 12 primary tests, with se_k FIXED per (cell, test) = sd of that cell's own bootstrap distribution of the advantage (the same
resamples); T is recomputed on every resample from the resampled advantage means.  (margins: none in the 12-superiority family.)"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "gate14"), str(HERE)]
import score_screen as SS  # noqa: E402
import screen as S  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--rows", default="sel_v2")
ap.add_argument("--b", type=int, default=10000)
ap.add_argument("--seed", type=int, default=14050)
a = ap.parse_args()
S.set_list("sel")
A, sha = SS.SG.load_analysis("origin/main", SS.OUT)
SS.ROWS_V2, SS.SCORING = a.rows, "onscreen_tw"
by = SS.load_rows("sel")
ANCH = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2"
CELLS = [ANCH, ANCH + "_abhm", ANCH + "_abhmsp", ANCH + "_aba1", ANCH + "_aball"]
need = CELLS + SS.COMPS
ids = sorted(i for i, d in by.items() if all(k in d for k in need))
print(len(ids), "windows complete", flush=True)
rat = SS.browser_ratios()
INV = {v: k for k, v in SS.ARM_MAP.items()}


def col(key, metric, cal=False):
    out = []
    for i in ids:
        r = by[i][key]
        if cal and key in rat:
            r = SS.calibrate_row(r, rat[key])
        v = r["m"]["primary"].get(metric) if metric in A.PRIMARY else None
        if v is None:
            v = r["m"][metric]
        out.append(float(v))
    return np.array(out)


rec = [str(by[i][ANCH]["name"]).split("#")[0] for i in ids]
boot = A.Boot(rec, a.b, a.seed)
tests = A.default_tests()


def adv_all(key, cal):
    """12 per-window advantage vectors (positive = cell better), test order of default_tests."""
    return [A.advantage(col(key, t["metric"]), col(INV[t["comparator"]], t["metric"], cal), t["metric"]) for t in tests]


def named(t):
    return f"{t['comparator']}:{t['metric']}"


out = {"analysis14_sha256": sha, "B": a.b, "seed": a.seed, "n_windows": len(ids), "n_recordings": boot.k, "rows": a.rows, "variants": {}}
for cal in (False, True):
    adv = {k: adv_all(k, cal) for k in CELLS}
    # bootstrap distributions of the 12 advantage means per cell (same resamples throughout)
    bm = {k: boot.means_many(adv[k]) for k in CELLS}
    se = {k: [float(np.std(b, ddof=1)) for b in bm[k]] for k in CELLS}
    T = {k: np.min(np.stack([bm[k][j] / se[k][j] for j in range(12)]), axis=0) for k in CELLS}
    T0 = {k: min(float(np.mean(adv[k][j])) / se[k][j] for j in range(12)) for k in CELLS}
    iv = [j for j, t in enumerate(tests) if named(t) == "fugu:vmaf_mean"][0]
    ib = [j for j, t in enumerate(tests) if named(t) == "dashjs_bola:rebuffer_ratio"][0]
    res = {"calibrated_comparators": cal}
    for k in CELLS:
        e = {"advantage_vmaf_vs_fugu": float(np.mean(adv[k][iv])), "advantage_rebuffer_vs_bola": float(np.mean(adv[k][ib])),
             "z_bootstrap_sd": {named(t): float(np.mean(adv[k][j])) / se[k][j] for j, t in enumerate(tests)}, "min_z_bootstrap_sd": T0[k]}
        res[k] = e
    diffs = {}
    for k in CELLS[1:]:
        d = {}
        # (a) VMAF vs Fugu, (b) rebuffer vs BOLA: per-window paired difference anchor - cell (positive = anchor better)
        for lab, j in (("a_vmaf_vs_fugu", iv), ("b_rebuffer_vs_bola", ib)):
            x = adv[ANCH][j] - adv[k][j]
            bd = bm[ANCH][j] - bm[k][j]                   # same resamples, linear: identical to boot.means(x)
            lo, hi = A._ci(bd)
            d[lab] = {"diff": float(x.mean()), "ci95": [lo, hi], "lower90_one_sided": float(np.quantile(bd, 0.05)),
                      "p_one_sided": (1 + int(np.sum(bd <= 0.0))) / (a.b + 1), "significant_0.05": bool((1 + int(np.sum(bd <= 0.0))) / (a.b + 1) < 0.05),
                      "frac_windows_anchor_better": float(np.mean(x > 0)), "frac_windows_cell_better": float(np.mean(x < 0))}
        td = T[ANCH] - T[k]
        lo, hi = A._ci(td)
        p = (1 + int(np.sum(td <= 0.0))) / (a.b + 1)
        d["c_min_z"] = {"diff": T0[ANCH] - T0[k], "ci95": [lo, hi], "p_one_sided": p, "significant_0.05": bool(p < 0.05)}
        # all 12 tests, descriptive (not part of the rule)
        d["all12_diff"] = {named(t): {"diff": float((adv[ANCH][j] - adv[k][j]).mean()),
                                      "p_one_sided": (1 + int(np.sum((bm[ANCH][j] - bm[k][j]) <= 0.0))) / (a.b + 1)} for j, t in enumerate(tests)}
        diffs[k] = d
    res["anchor_minus_cell"] = diffs
    out["variants"]["cal" if cal else "raw"] = res
(Path(HERE / "results" / a.rows / "title_rule_boot.json")).write_text(json.dumps(out, indent=1))
for m, res in out["variants"].items():
    for k, d in res["anchor_minus_cell"].items():
        print(m, k.replace(ANCH, "ANCH"), {l: (round(v["diff"], 5), round(v["p_one_sided"], 4)) for l, v in d.items() if l != "all12_diff"})
