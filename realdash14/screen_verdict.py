#!/usr/bin/env python3
"""Registered pass rule of the R16 browser screen (DECISIONS 2026-11-06 14:40Z), from two screen_report.py outputs:
    python realdash14/screen_verdict.py PRIMARY/screen.json SECONDARY/screen.json [--secondary-group halfB]
A candidate PASSES only if (a) pooled primary candidate-R15 rebuffer 95% CI < 0, (b) pooled primary VMAF loss vs R15 <= 0.1, (c) its primary ML-Thr rebuffer advantage is not worse than R15's
(candidate-Thr minus R15-Thr <= 0 on the primary), (d) its secondary (calib300 half B) candidate-R15 rebuffer point estimate is not positive. Selection among passers: largest pooled primary gain. Killed candidates (default c1b, DECISIONS ed8c411c; override with --descriptive a,b) are printed as DESCRIPTIVE ONLY and never pass or win."""
import json, sys
P = json.load(open(sys.argv[1]))["groups"]["all"]; S = json.load(open(sys.argv[2]))["groups"]
sg = sys.argv[sys.argv.index("--secondary-group") + 1] if "--secondary-group" in sys.argv else "halfB"
DESC = set((sys.argv[sys.argv.index("--descriptive") + 1] if "--descriptive" in sys.argv else "c1b").split(","))   # DECISIONS ed8c411c: c1b killed by the registered sim VMAF rule -> descriptive only, no pass/fail, not eligible
rows = []
for L, d in P.items():
    if L in ("comparators", "r15") or not isinstance(d, dict): continue
    if L in DESC:
        a = d["rebuffer_ratio_minus_r15"]; v = d["vmaf_mean_minus_r15"]
        print(L, "DESCRIPTIVE ONLY (killed, not eligible): primary cand-R15 rebuffer %.5f CI [%.5f, %.5f], vmaf %.3f" % (a["mean"], *a["ci95"], v["mean"])); continue
    a = d["rebuffer_ratio_minus_r15"]; v = d["vmaf_mean_minus_r15"]
    thr_c, thr_r = d["rebuffer_ratio_minus_thr"]["mean"], P["r15"]["rebuffer_ratio_minus_thr"]["mean"]
    sec = S.get(sg, {}).get(L, {}).get("rebuffer_ratio_minus_r15")
    ok = {"a_ci_below_0": a["ci95"][1] < 0, "b_vmaf_loss_le_0.1": v["mean"] >= -0.1, "c_ml_thr_not_worse_than_r15": thr_c <= thr_r, "d_secondary_not_positive": (sec is not None and sec["mean"] <= 0)}
    rows.append((L, a["mean"], a["ci95"], v["mean"], thr_c, thr_r, sec["mean"] if sec else None, ok, all(ok.values())))
for r in rows: print(r[0], "primary cand-R15 %.5f CI [%.5f, %.5f]" % (r[1], *r[2]), "vmaf %.3f" % r[3], "ML-Thr %.5f (R15 %.5f)" % (r[4], r[5]), "sec %s" % (None if r[6] is None else round(r[6], 5)), r[7], "PASS" if r[8] else "FAIL")
pas = [r for r in rows if r[8]]
print("WINNER:", min(pas, key=lambda r: r[1])[0] if pas else "none (no candidate passes)")
