#!/usr/bin/env python3
"""GOAL CHECK v2 (user criterion, 2026-07-06).

WIN RULE, on the CITED linear QoE (source: Yin et al., "A Control-Theoretic
Approach for Dynamic Adaptive Video Streaming over HTTP", ACM SIGCOMM 2015 —
QoE = sum q(R_n) - mu*rebuffer - |q(R_{n+1})-q(R_n)|, q(R)=R in Mb/s, with the
rebuffering weight mu = R_max per Yin's own principle; also used by Mao et al.,
Pensieve, SIGCOMM 2017; per-second normalization applied uniformly):

  - EASY scenarios   : ML must be POSITIVE vs best-of-3 classics (any margin).
  - MEDIUM and HARD  : ML must be >= +25% vs the best classic.
  Per-scenario value = mean over eval seeds {8,29,47,61}.

Also prints mu=4.3 (Pensieve) sensitivity and the absolute deltas so
denominator-inflated percentages are visible (best classic < 1 Mb/s flagged).

Usage: goal_check_v2.py [results_dir]   (default backend/final_results)
"""
import json, glob, math, os, statistics, sys
from collections import defaultdict

LADDER_MAX = 16.0
MU = LADDER_MAX          # Yin: mu = R_max (primary, cited)
MU_SENS = 4.3            # Pensieve sensitivity
ML = "advanced_full"
ML_VARIANTS = {ML, "advanced_model_only"}
EASY = {"stable_wifi_easy", "office_wifi_easy"}

def tier(profile):
    return "easy" if profile in EASY or "easy" in profile else "med/hard"

def linear(results, stall, mu):
    q = [(r.get("target_bitrate") or r.get("bitrate") or 0) / 1000.0 for r in results]
    n = len(q)
    if not n:
        return 0.0
    sw = sum(abs(q[i] - q[i-1]) for i in range(1, n)) / n
    return sum(q) / n - mu * stall / n - sw

def main(folder):
    per = defaultdict(lambda: defaultdict(lambda: {"q": [], "q43": [], "st": [], "br": []}))
    algos = set()
    for f in glob.glob(os.path.join(folder, "*.json")):
        try:
            d = json.load(open(f))
        except Exception:
            continue
        m = d.get("metadata", {}); s = d.get("summary", {})
        a = m.get("algo") or m.get("algorithm"); p = m.get("profile")
        if not a or not p or not d.get("results"):
            continue
        algos.add(a)
        st = float(s.get("stall_seconds") or 0)
        per[p][a]["q"].append(linear(d["results"], st, MU))
        per[p][a]["q43"].append(linear(d["results"], st, MU_SENS))
        per[p][a]["st"].append(st)
        per[p][a]["br"].append(float(s.get("mean_target_bitrate") or s.get("avgBitrate") or 0) / 1000.0)
    classics = sorted(a for a in algos if a not in ML_VARIANTS)
    print(f"algos: ML={ML} vs classics={classics}   [{folder}]")
    print(f"{'scenario':<32} {'tier':<8} {'ML':>7} {'bestCL':>7} {'dAbs':>7} {'d%':>8} {'need':>6} {'flag':>7}  verdict")
    passes = 0; total = 0
    for p in sorted(per):
        a = per[p]
        if ML not in a or not any(c in a for c in classics):
            continue
        total += 1
        ml = statistics.mean(a[ML]["q"])
        cl = max(statistics.mean(a[c]["q"]) for c in classics if c in a)
        d = ml - cl
        pct = (d / abs(cl) * 100) if abs(cl) > 1e-9 else float("inf")
        t = tier(p)
        need = ">0%" if t == "easy" else ">=25%"
        ok = (d > 0) if t == "easy" else (pct >= 25.0)
        flag = "DEN<1" if cl < 1.0 else ""
        passes += ok
        print(f"{p:<32} {t:<8} {ml:>7.2f} {cl:>7.2f} {d:>+7.2f} {pct:>+7.1f}% {need:>6} {flag:>7}  {'PASS' if ok else 'FAIL'}")
    print(f"\nGOAL v2: {passes}/{total} pass  (easy>0, med/hard>=25%, cited Yin linear QoE mu=R_max)")
    # sensitivity line
    w43 = 0
    for p in sorted(per):
        a = per[p]
        if ML not in a:
            continue
        ml = statistics.mean(a[ML]["q43"])
        cl = max(statistics.mean(a[c]["q43"]) for c in classics if c in a)
        w43 += ml > cl
    print(f"(sensitivity mu=4.3: ML>best-classic in {w43}/{total} scenarios)")

if __name__ == "__main__":
    os.chdir("/Users/makohon/Desktop/PHD/AdaptiveMLStreaming")
    main(sys.argv[1] if len(sys.argv) > 1 else "backend/final_results")
