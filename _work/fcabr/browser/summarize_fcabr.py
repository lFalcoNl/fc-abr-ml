#!/usr/bin/env python3
"""Summarize the FC-ABR browser smoke: per (algo,profile) bitrate + stall + linear
QoE at mu=R_max(16) and mu=4.3, plus a STARTUP-vs-STEADY stall breakdown for fcabr
(distinguishes a cold-start transient from a mid-stream certificate failure).

Linear QoE is computed identically to scripts/score_linear_qoe.py:
    QoE = mean_n q(R_n) - mu*(1/N)*sum_n T_n - mean_n |q(R_{n+1})-q(R_n)|
with q(R)=target_bitrate/1000 (Mb/s), T = summary.stall_seconds, N = #samples.
"""
import json, glob, os, sys

SMOKE_DIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "_smoke")
TIERS = {"office_wifi_easy": "abundant", "stable_wifi_easy": "abundant",
         "lte_5g_handover": "cliff", "starlink_obstruction_cluster": "cliff"}
LADDER = [200, 400, 800, 1500, 3000, 6000, 10000, 16000]
R_MAX = 16.0
STARTUP_S = 10  # samples with sample_time_s <= this count as startup

def g(s, *keys, default=None):
    for k in keys:
        if k in s and s[k] is not None:
            return s[k]
    return default

def linear_qoe(results, stall_seconds, mu):
    q = [(r.get("target_bitrate") or r.get("bitrate") or 0) / 1000.0 for r in results]
    n = len(q)
    if n == 0:
        return 0.0
    sm = sum(abs(q[i] - q[i-1]) for i in range(1, n)) / n
    return sum(q) / n - mu * stall_seconds / n - sm

def stall_onsets(results):
    """Return list of (sample_time_s, buffer, throughput, target) at each stall increment."""
    prev = 0; ons = []
    for r in results:
        st = r.get("stalls", 0) or 0
        if st > prev:
            ons.append((r.get("sample_time_s"), r.get("buffer"), r.get("throughput"),
                        r.get("target_bitrate")))
        prev = st
    return ons

rows = []
for f in sorted(glob.glob(os.path.join(SMOKE_DIR, "*.json"))):
    try:
        d = json.load(open(f))
    except Exception as e:
        print(f"  !! parse fail {os.path.basename(f)}: {e}"); continue
    s = d.get("summary", {}) or {}
    m = d.get("metadata", {}) or {}
    res = d.get("results", []) or []
    algo = g(m, "algo", "algorithm") or "?"
    prof = next((p for p in TIERS if p in os.path.basename(f)), "?")
    stall_s = g(s, "stall_seconds", "total_stall_duration_s", default=0) or 0
    n_stall = g(s, "total_stalls", "rebuffer_events", default=0) or 0
    br = (g(s, "mean_bitrate", "mean_delivered_bitrate", "avgBitrate", default=0) or 0) / 1000.0
    tgt = (g(s, "mean_target_bitrate", default=0) or 0) / 1000.0
    pct_top = g(s, "percent_time_at_top_bitrate", default=0) or 0
    sw = g(s, "total_switches", "switches", default=0) or 0
    ons = stall_onsets(res)
    startup_stalls = sum(1 for o in ons if (o[0] or 999) <= STARTUP_S)
    steady_stalls = len(ons) - startup_stalls
    rows.append(dict(tier=TIERS.get(prof, "?"), profile=prof, algo=algo,
                     br=br, tgt=tgt, stall_s=stall_s, n_stall=n_stall, pct_top=pct_top, sw=sw,
                     qoe16=linear_qoe(res, stall_s, R_MAX), qoe43=linear_qoe(res, stall_s, 4.3),
                     onsets=ons, startup_stalls=startup_stalls, steady_stalls=steady_stalls,
                     file=os.path.basename(f)))

order = {"abundant": 0, "cliff": 1, "?": 2}
rows.sort(key=lambda r: (order[r["tier"]], r["profile"], r["algo"]))
print(f"{'tier':9} {'profile':30} {'algo':16} {'Mb/s':>6} {'tgt':>5} {'stall':>6} {'#st':>3} "
      f"{'%top':>5} {'sw':>3} {'QoE@16':>7} {'QoE@4.3':>8} {'st/sd':>6}")
print("-"*118)
for r in rows:
    print(f"{r['tier']:9} {r['profile']:30} {r['algo']:16} {r['br']:6.2f} {r['tgt']:5.1f} "
          f"{r['stall_s']:6.2f} {r['n_stall']:3.0f} {r['pct_top']:5.1f} {r['sw']:3.0f} "
          f"{r['qoe16']:7.2f} {r['qoe43']:8.2f} {r['startup_stalls']:2.0f}/{r['steady_stalls']:<3.0f}")
print()
for r in rows:
    if r["algo"] == "fcabr" and r["onsets"]:
        os_ = ", ".join(f"t={o[0]}s buf={o[1]:.2f} tp={o[2]} tgt={o[3]}" for o in r["onsets"][:6])
        print(f"  fcabr stall onsets [{r['profile']}]: {os_}")
print(f"\n{len(rows)} result files in {SMOKE_DIR}")
