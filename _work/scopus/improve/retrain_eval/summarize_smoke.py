#!/usr/bin/env python3
"""Summarize the Ф8 retrained-model smoke: bitrate + stall + climb per (algo,profile)."""
import json, glob, os, sys

SMOKE_DIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "_smoke")
TIERS = {
    "office_wifi_easy": "easy", "stable_wifi_easy": "easy",
    "lte_5g_handover": "cliff", "starlink_obstruction_cluster": "cliff",
}

def g(s, *keys, default=None):
    for k in keys:
        if k in s and s[k] is not None:
            return s[k]
    return default

rows = []
for f in sorted(glob.glob(os.path.join(SMOKE_DIR, "*.json"))):
    try:
        d = json.load(open(f))
    except Exception as e:
        print(f"  !! parse fail {os.path.basename(f)}: {e}"); continue
    s = d.get("summary", {}) or {}
    m = d.get("metadata", {}) or {}
    algo = g(m, "algorithm") or g(s, "algorithm") or os.path.basename(f)
    prof = next((p for p in TIERS if p in os.path.basename(f)), "?")
    br_kbps = g(s, "mean_delivered_bitrate", "mean_bitrate", "avgBitrate", default=0) or 0
    stall_s = g(s, "total_stall_duration_s", "stall_seconds", "stallDuration", default=0) or 0
    n_stall = g(s, "total_stalls", "rebuffer_events", "stalls", default=0) or 0
    pct_top = g(s, "percent_time_at_top_bitrate", default=0) or 0
    switches = g(s, "total_switches", "switches", "bitrate_switch_count", default=0) or 0
    qoe_v9 = g(s, "qoe_0_100_v9_survival", "mean_qoe", default=None)
    thr = g(s, "mean_throughput", "avgThroughput", default=0) or 0
    buf = g(s, "mean_buffer", "avgBuffer", default=0) or 0
    thash = (g(m, "trace_hash", "traceHash") or "")[:12]
    rows.append(dict(tier=TIERS.get(prof, "?"), profile=prof, algo=algo,
                     br=br_kbps/1000.0, stall_s=stall_s, n_stall=n_stall,
                     pct_top=pct_top, sw=switches, qoe=qoe_v9, thr=thr/1000.0,
                     buf=buf, thash=thash, file=os.path.basename(f)))

order = {"easy": 0, "cliff": 1, "?": 2}
rows.sort(key=lambda r: (order[r["tier"]], r["profile"], r["algo"]))
print(f"{'tier':5} {'profile':30} {'algo':17} {'Mb/s':>6} {'stall_s':>8} {'#st':>4} {'%top':>6} {'sw':>4} {'qoeV9':>7} {'thr':>5} {'buf':>5} {'trace':>13}")
print("-"*130)
for r in rows:
    q = f"{r['qoe']:.1f}" if isinstance(r['qoe'], (int, float)) else "-"
    print(f"{r['tier']:5} {r['profile']:30} {r['algo']:17} {r['br']:6.2f} {r['stall_s']:8.2f} {r['n_stall']:4.0f} "
          f"{r['pct_top']:6.1f} {r['sw']:4.0f} {q:>7} {r['thr']:5.1f} {r['buf']:5.1f} {r['thash']:>13}")
print(f"\n{len(rows)} result files in {SMOKE_DIR}")
