#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Independent recomputation of the headline table and its statistics.

Read-only. Recomputes linear QoE from the raw session records using the
paper's own definition, written here from the paper rather than imported from
the project, then re-runs the paired tests at two levels of aggregation:

  session level  - the paper's analysis, 80 paired sessions
  scenario level - 10 scenario means, treating the scenario rather than the
                   session as the independent unit, because the 8 seeds inside
                   a scenario are re-randomisations of one parameter setting

Run: .venv-ml/bin/python3 audit/reviewer_2026-09-30/diag_stats_recheck.py
"""
import json

import numpy as np
from scipy import stats

S = "_work/scopus/deliverables/supplementary"
BR = (200, 400, 800, 1500, 3000, 6000, 10000, 16000)
BASELINES = ("pensieve", "robustmpc", "ewma", "bola", "comyco", "fcabr_safe")


def linear_qoe(session, mu):
    q = [BR[r] / 1000.0 for r in session["rungs"]]
    n = len(q)
    quality = sum(q) / n
    stall = mu * sum(session["rebuffer_s"]) / n
    smooth = sum(abs(q[i] - q[i - 1]) for i in range(1, n)) / n
    return quality - stall - smooth


def main():
    sess = json.load(open(f"{S}/sessions_v22.json"))
    rep = json.load(open(f"{S}/report_final_v22.json"))

    print("A. headline table, recomputed from raw sessions")
    ok = True
    for s in rep["summaries"]:
        mine = np.mean([linear_qoe(x, 16.0) for x in sess[s["name"]]])
        d = abs(mine - s["qoe_mu16"])
        ok &= d < 1e-6
        print(f"   {s['name']:12s} paper {s['qoe_mu16']:9.4f}  mine {mine:9.4f}  |diff| {d:.1e}")
    print(f"   all rows agree to 1e-6: {ok}\n")

    def keyed(name, mu=16.0):
        return {(x["scenario"], x["seed"]): linear_qoe(x, mu) for x in sess[name]}

    ours = keyed("fcabr_full")
    print("B. paired tests at two levels of aggregation")
    print(f"   {'baseline':12s} {'mean diff':>10s} {'session p':>11s} {'scenario p':>12s} {'won':>7s}")
    for b in BASELINES:
        o = keyed(b)
        ks = sorted(set(ours) & set(o))
        d = np.array([ours[k] - o[k] for k in ks])
        by_scen = {}
        for k in ks:
            by_scen.setdefault(k[0], []).append(ours[k] - o[k])
        dm = np.array([np.mean(v) for v in by_scen.values()])
        print(f"   {b:12s} {d.mean():+10.3f} {stats.wilcoxon(d).pvalue:11.2e} "
              f"{stats.wilcoxon(dm).pvalue:12.4f} {int((dm > 0).sum()):4d}/{len(dm)}")
    print("\n   Wilcoxon at n=10 has a floor of p=0.002.")


if __name__ == "__main__":
    main()
