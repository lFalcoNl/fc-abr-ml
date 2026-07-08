#!/usr/bin/env python3
"""Synthetic-suite goal check. IDENTICAL scoring logic to _work/scripts/goal_check.py
(R_MIN=200, MU=4.3, FARM_FLOOR=0.70, log-QoE win criterion + anti-farm guard); the
ONLY change is the results glob points at backend/final_results (where
run_research_from_zero.sh writes the synthetic multi-seed eval) instead of
backend/realsuite_results. Per-(profile,seed) advanced_full vs best-classic verdict.
DOES NOT modify the model, policy, or the canonical scorer."""
import json, glob, statistics, math, sys
from collections import defaultdict

R_MIN = 200.0       # lowest ladder rung (kbps) — log utility reference
MU = 4.3            # cited Yin/Pensieve rebuffer penalty (per second, per chunk)
FARM_FLOOR = 0.70   # ML bitrate must be >= 70% of best classic's (else = farming)

RESULTS_GLOB = sys.argv[1] if len(sys.argv) > 1 else 'backend/final_results/R1_*.json'

def per_algo(results, stall):
    brs = [float(r.get('target_bitrate') or r.get('bitrate') or 0) for r in results]
    brs = [b for b in brs if b > 0]
    if not brs:
        return None
    n = len(brs)
    mean_br = statistics.mean(brs)
    lin_util = mean_br / 1000.0
    lin_sw = sum(abs(brs[i] - brs[i-1]) for i in range(1, n)) / n / 1000.0
    lin_qoe = lin_util - MU * stall / n - lin_sw
    logs = [math.log(b / R_MIN) for b in brs]
    log_util = statistics.mean(logs)
    log_sw = sum(abs(logs[i] - logs[i-1]) for i in range(1, n)) / n
    log_qoe = log_util - MU * stall / n - log_sw
    return {'br': mean_br / 1000.0, 'stall': stall, 'lin': lin_qoe, 'log': log_qoe}

# key results by (profile, seed) so each seed is scored independently
res = defaultdict(dict)
for f in glob.glob(RESULTS_GLOB):
    try:
        d = json.load(open(f))
    except Exception:
        continue
    m = d.get('metadata', {}); s = d.get('summary', {})
    algo = m.get('algo') or m.get('algorithm')
    prof = m.get('profile')
    seed = m.get('seed')
    if not algo or not prof:
        continue
    a = per_algo(d.get('results', []), float(s.get('stall_seconds') or 0))
    if a:
        res[(prof, seed)][algo] = a

classics = ['ewma_throughput', 'bola', 'robust_mpc_tel']
print("%-32s %-5s %6s %5s %6s | %-14s %6s %5s %6s | %5s %s" % (
    'profile', 'seed', 'MLlog', 'MLst', 'MLbr', 'bestClassic', 'CLlog', 'CLst', 'CLbr', 'br%', 'verdict'))
win = 0; zerostall = 0; n = 0
for (prof, seed) in sorted(res, key=lambda x: (x[0], str(x[1]))):
    a = res[(prof, seed)]
    ml = a.get('advanced_full')
    present = [(c, a[c]) for c in classics if c in a]
    if not ml or not present:
        # record what is missing so failures are visible
        miss = []
        if not ml: miss.append('NO-ML')
        if not present: miss.append('NO-CLASSIC')
        print("%-32s %-5s  %s (algos present: %s)" % (
            prof, str(seed), '+'.join(miss), ','.join(sorted(a.keys())) or 'NONE'))
        continue
    n += 1
    best_name, best = max(present, key=lambda kv: kv[1]['log'])
    ratio = ml['br'] / best['br'] if best['br'] > 0 else 0
    qoe_ok = ml['log'] >= best['log'] - 0.02
    stall_ok = ml['stall'] <= best['stall'] + 0.1
    farm_ok = ratio >= FARM_FLOOR
    won = qoe_ok and stall_ok and farm_ok
    win += 1 if won else 0
    zerostall += 1 if ml['stall'] <= 0.01 else 0
    flags = []
    if not qoe_ok: flags.append('QoE<')
    if not stall_ok: flags.append('STALL>')
    if not farm_ok: flags.append('FARM-LOW')
    verdict = 'WIN' if won else ('+'.join(flags) or 'tie')
    print("%-32s %-5s %6.2f %5.1f %6.2f | %-14s %6.2f %5.1f %6.2f | %4.0f%% %s" % (
        prof, str(seed), ml['log'], ml['stall'], ml['br'],
        best_name, best['log'], best['stall'], best['br'], ratio * 100, verdict))
print()
print("SYNTHETIC WIN (log-QoE>=classic AND <=stall AND bitrate>=%d%% [not farmed]): %d/%d (%.0f%%) | ML 0-stall: %d/%d (%.0f%%)" % (
    int(FARM_FLOOR * 100), win, n, (100.0*win/n if n else 0), zerostall, n, (100.0*zerostall/n if n else 0)))
print("Scorer: log QoE R_min=%d mu=%.1f, anti-farm FARM_FLOOR=%.2f. Glob=%s" % (
    int(R_MIN), MU, FARM_FLOOR, RESULTS_GLOB))
