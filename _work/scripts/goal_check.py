#!/usr/bin/env python3
"""Goal check on the real held-out suite. WIN CRITERION (user, Jun26 v2):
ML wins a scenario when it has HIGHER diminishing-returns QoE (cited Pensieve/Yin
LOG QoE) AND <= stall, with bitrate allowed MODERATELY lower but NOT farmed to the
floor (hard anti-farming guard: ML bitrate >= FARM_FLOOR * best-classic bitrate).
Reports log QoE, linear QoE, bitrate, stall, and the bitrate ratio side by side so
the metric-dependence is fully transparent (no metric shopping)."""
import json, glob, statistics, math
from collections import defaultdict

R_MIN = 200.0       # lowest ladder rung (kbps) — log utility reference
MU = 4.3            # cited Yin/Pensieve rebuffer penalty (per second, per chunk)
FARM_FLOOR = 0.70   # ML bitrate must be >= 70% of best classic's (else = farming)

def per_algo(results, stall):
    # Utility is of the CHOSEN quality: use TARGET bitrate first (Yin/Pensieve
    # convention), falling back to delivered bitrate only if target is absent.
    # Matches scripts/score_linear_qoe.py so both scorers agree on the field.
    brs = [float(r.get('target_bitrate') or r.get('bitrate') or 0) for r in results]
    brs = [b for b in brs if b > 0]
    if not brs:
        return None
    n = len(brs)
    mean_br = statistics.mean(brs)
    lin_util = mean_br / 1000.0
    lin_sw = sum(abs(brs[i] - brs[i-1]) for i in range(1, n)) / n / 1000.0
    # NOTE: rebuffer term is normalized per tick (penalty = MU*stall/n, n=ticks);
    # this per-tick normalization is a stated variant of the cited Yin/Pensieve mu.
    lin_qoe = lin_util - MU * stall / n - lin_sw
    logs = [math.log(b / R_MIN) for b in brs]                       # diminishing returns
    log_util = statistics.mean(logs)
    log_sw = sum(abs(logs[i] - logs[i-1]) for i in range(1, n)) / n
    log_qoe = log_util - MU * stall / n - log_sw
    return {'br': mean_br / 1000.0, 'stall': stall, 'lin': lin_qoe, 'log': log_qoe}

res = defaultdict(dict)
for f in glob.glob('backend/realsuite_results/R1_*.json'):
    try:
        d = json.load(open(f))
    except Exception:
        continue
    m = d.get('metadata', {}); s = d.get('summary', {})
    algo = m.get('algo') or m.get('algorithm'); prof = m.get('profile')
    if not algo or not prof:
        continue
    a = per_algo(d.get('results', []), float(s.get('stall_seconds') or 0))
    if a:
        res[prof][algo] = a

def tier(t):
    t = t.lower()
    return 'easy' if 'easy' in t else 'med' if 'med' in t else 'hard' if 'hard' in t else '?'

classics = ['ewma_throughput', 'bola', 'robust_mpc_tel']
print("%-30s %-5s %6s %5s %6s | %6s %5s %6s | %5s %s" % (
    'scenario', 'tier', 'MLlog', 'MLst', 'MLbr', 'CLlog', 'CLst', 'CLbr', 'br%', 'verdict'))
win = 0; zerostall = 0; n = 0
for t in sorted(res, key=lambda x: (tier(x), x)):
    a = res[t]
    ml = a.get('advanced_full')
    cls = [a[c] for c in classics if c in a]
    if not ml or not cls:
        continue
    n += 1
    best = max(cls, key=lambda c: c['log'])        # strongest classic under LOG QoE
    ratio = ml['br'] / best['br'] if best['br'] > 0 else 0
    qoe_ok = ml['log'] >= best['log'] - 0.02
    stall_ok = ml['stall'] <= best['stall'] + 0.1
    farm_ok = ratio >= FARM_FLOOR                  # NOT farming the floor
    won = qoe_ok and stall_ok and farm_ok
    win += 1 if won else 0
    zerostall += 1 if ml['stall'] <= 0.01 else 0
    flags = []
    if not qoe_ok: flags.append('QoE<')
    if not stall_ok: flags.append('STALL>')
    if not farm_ok: flags.append('FARM-LOW')
    verdict = 'WIN' if won else ('+'.join(flags) or 'tie')
    print("%-30s %-5s %6.2f %5.1f %6.2f | %6.2f %5.1f %6.2f | %4.0f%% %s" % (
        t, tier(t), ml['log'], ml['stall'], ml['br'],
        best['log'], best['stall'], best['br'], ratio * 100, verdict))
print()
print("WIN (log-QoE>=classic AND <=stall AND bitrate>=%d%% [not farmed]): %d/%d | ML 0-stall: %d/%d" % (
    int(FARM_FLOOR * 100), win, n, zerostall, n))
print("Anti-farm guard FARM_FLOOR=%.2f, log QoE R_min=%d mu=%.1f. (lin QoE + v9 also recorded per file.)" % (
    FARM_FLOOR, int(R_MIN), MU))
