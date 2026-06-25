#!/usr/bin/env python3
"""Score ML (a given folder) vs banked classics under the STANDARD Pensieve/Yin
linear QoE: QoE = mean(bitrate_Mbps) - mu*stall/N - mean|delta bitrate|.
Usage: score_linear_qoe.py <ml_folder> [mu]"""
import json, glob, statistics, sys
from collections import defaultdict

ML_DIR = sys.argv[1] if len(sys.argv) > 1 else "backend/ml_only_all10_v2"
MU = float(sys.argv[2]) if len(sys.argv) > 2 else 4.3
CL_DIR = "backend/dev42_full_3round"
ROOT = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming"
import os; os.chdir(ROOT)
TIER = {"stable_wifi_easy":"easy","office_wifi_easy":"easy","fake_recovery_mobile":"med",
        "home_evening_mild_congestion":"med","lte_5g_handover":"med","wifi_roam_congested_ap":"med",
        "dsl_crosstalk_retrain":"hard","stadium_congestion_collapse":"hard",
        "starlink_obstruction_cluster":"hard","train_tunnel_fades":"hard"}

def lin_qoe(results, stall):
    q = [(s.get("target_bitrate") or s.get("bitrate") or 0)/1000.0 for s in results]
    if not q: return 0.0
    sm = sum(abs(q[i]-q[i-1]) for i in range(1, len(q)))/len(q)
    return sum(q)/len(q) - MU*stall/len(q) - sm

def collect(folder, algo):
    acc = defaultdict(list)
    for f in glob.glob(f"{folder}/*.json"):
        try: d = json.load(open(f))
        except: continue
        m = d.get("metadata", {}); s = d.get("summary", {})
        a = m.get("algo") or m.get("algorithm"); p = m.get("profile")
        if a == algo and p and d.get("results"):
            acc[p].append(lin_qoe(d["results"], s.get("stall_seconds", 0) or 0))
    return {p: statistics.mean(v) for p, v in acc.items() if v}

ml = collect(ML_DIR, "advanced_full")
cl = {a: collect(CL_DIR, a) for a in ["ewma_throughput", "robust_mpc", "bola_enhanced"]}
print(f"=== LINEAR QoE (Pensieve/Yin, mu={MU}) | ML={ML_DIR} ===")
print(f"{'trace':<28}{'tier':<5}{'ML':>7}{'bestCL':>8}{'Δ%':>7}  flag")
wins = 0; tot = 0; td = defaultdict(list)
for t in sorted(ml, key=lambda x: (TIER.get(x,'z'), x)):
    bc = max(cl[a].get(t, -99) for a in cl); mlq = ml[t]
    d = (mlq-bc)/abs(bc)*100 if bc else 0
    tot += 1; w = mlq >= bc; wins += w
    td[TIER.get(t,'?')].append(d)
    print(f"{t:<28}{TIER.get(t,'?'):<5}{mlq:>7.2f}{bc:>8.2f}{d:>+6.0f}%  {'win' if w else 'LOSS'}")
print(f"\nML wins {wins}/{tot} | tier mean Δ: " +
      " ".join(f"{k} {statistics.mean(v):+.0f}%" for k, v in td.items()))
PY = None
