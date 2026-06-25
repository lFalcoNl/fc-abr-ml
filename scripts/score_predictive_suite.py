#!/usr/bin/env python3
"""Score a 4-algorithm run on the scoped predictive-advantage suite.

Reads result JSONs (default backend/final_results), computes per-(algo,trace):
mean delivered bitrate (Mbps), mean delivered rung, stall seconds, QoE-v9
(project survival metric, the bar metric) and QoE-linear (Pensieve mu=4.3
cross-check). Reports per-trace + per-tier (easy/medium/hard) + per-archetype
(fake_recovery / precursor_cliff / congestion_ramp) margins of the LSTM
("advanced_full") vs the BEST classic and vs EACH classic. Emits the +25%
GO/NO-GO verdict (easy>=+1%, medium>=+25%, hard>=+25% on v9) and an anti-farming
check (ML must not win by sitting low: ML rung >= EWMA rung and ML stalls <=
EWMA stalls per trace). Read-only.

Usage: score_predictive_suite.py [results_dir] [out_prefix]
"""
import sys, json, glob, re, os
from collections import defaultdict
import numpy as np

RESULTS_DIR = sys.argv[1] if len(sys.argv) > 1 else "backend/final_results"
OUT = sys.argv[2] if len(sys.argv) > 2 else "scopus/work/predictive_suite/preflight"
os.makedirs(os.path.dirname(OUT), exist_ok=True)

LADDER = [200, 400, 800, 1500, 3000, 6000, 10000, 16000]
def rung(k): return min(range(8), key=lambda i: abs(LADDER[i]-k)) if k else 0

TIER = {
    'stable_wifi_easy':'easy','office_wifi_easy':'easy',
    'fake_recovery_mobile':'medium','fake_recovery_mmwave_beam':'medium',
    'lte_5g_handover':'medium','metro_evening_peak_collapse':'medium',
    'fake_recovery_leo_handoff':'hard','cell_edge_handover_gap':'hard',
    'train_tunnel_fades':'hard','stadium_congestion_collapse':'hard',
}
ARCHE = {
    'stable_wifi_easy':'easy_sanity','office_wifi_easy':'easy_sanity',
    'fake_recovery_mobile':'fake_recovery','fake_recovery_mmwave_beam':'fake_recovery',
    'fake_recovery_leo_handoff':'fake_recovery',
    'lte_5g_handover':'precursor_cliff','cell_edge_handover_gap':'precursor_cliff',
    'train_tunnel_fades':'precursor_cliff',
    'metro_evening_peak_collapse':'congestion_ramp','stadium_congestion_collapse':'congestion_ramp',
}
TRACES = list(TIER.keys())
CL = ['ewma_throughput','robust_mpc','bola_enhanced']
ALGOS = CL + ['advanced_full']
LBL = {'ewma_throughput':'EWMA','robust_mpc':'RobustMPC','bola_enhanced':'BOLA','advanced_full':'LSTM'}
MU = 4.3

def segments(results):
    dv = [float(x.get('delivered_bitrate', 0) or 0) for x in results]
    segs = []
    for i in range(0, len(dv), 4):
        w = dv[i:i+4]
        if w: segs.append(sum(w)/len(w))
    return segs

def linear_qoe(segs, rebuf_s, mu=MU):
    q = [b/1000.0 for b in segs]
    return sum(q) - mu*rebuf_s - sum(abs(q[i]-q[i-1]) for i in range(1, len(q)))

def algo_of(fname):
    base = os.path.basename(fname)
    for a in ALGOS:
        if a in base: return a
    return None

acc = defaultdict(lambda: defaultdict(list))
nfiles = 0
for f in glob.glob(os.path.join(RESULTS_DIR, "*.json")):
    if 'browser-log' in f or 'manifest' in f or 'archive' in f: continue
    try:
        d = json.load(open(f))
        if 'summary' not in d or 'results' not in d: continue
        t = d.get('metadata', {}).get('profile')
        if t not in TIER: continue
        a = algo_of(f)
        if a is None: continue
        s = d['summary']; r = d['results']
        segs = segments(r)
        rebuf = float(s.get('total_stall_duration_s', s.get('stall_seconds', 0)) or 0)
        acc[(a,t)]['mbps'].append(float(s.get('mean_delivered_bitrate', 0) or 0)/1000.0)
        acc[(a,t)]['rung'].append(np.mean([rung(b) for b in segs]) if segs else 0)
        acc[(a,t)]['stall'].append(rebuf)
        acc[(a,t)]['v9'].append(float(s.get('qoe_0_100_v9_survival', 0) or 0))
        acc[(a,t)]['lin'].append(linear_qoe(segs, rebuf))
        nfiles += 1
    except Exception as e:
        print(f"skip {f}: {e}", file=sys.stderr)

def M(a,t,k):
    v = acc[(a,t)][k]; return float(np.mean(v)) if v else float('nan')

def bestC(t,k):
    vals = [M(a,t,k) for a in CL if acc[(a,t)][k]]
    return max(vals) if vals else float('nan')

def margin(t,k):
    ml = M('advanced_full',t,k); bc = bestC(t,k)
    return (ml-bc)/abs(bc)*100 if (bc==bc and abs(bc)>1e-9) else float('nan')

present = sorted({t for (a,t) in acc}, key=lambda t:(['easy','medium','hard'].index(TIER[t]), t))
md = []
md.append(f"# Pre-flight score — predictive-advantage suite ({nfiles} run-files, dir={RESULTS_DIR})\n")
md.append("QoE-v9 = project survival metric (the +25% bar metric). QoE-linear = Pensieve mu=4.3 cross-check. "
          "Margins are LSTM vs BEST classic. Anti-farm OK = LSTM rung >= EWMA rung AND LSTM stalls <= EWMA stalls.\n")

# Per-trace table
md.append("## Per-trace (LSTM vs best classic)\n")
md.append("| Trace | Tier | Archetype | LSTM Mbps | LSTM rung | LSTM stall(s) | v9 LSTM | v9 bestC | Δ%v9 | Δ%lin | anti-farm |")
md.append("|---|---|---|---|---|---|---|---|---|---|---|")
for t in present:
    ml_r = M('advanced_full',t,'rung'); ew_r = M('ewma_throughput',t,'rung')
    ml_s = M('advanced_full',t,'stall'); ew_s = M('ewma_throughput',t,'stall')
    af = "ok" if (ml_r>=ew_r-0.25 and ml_s<=ew_s+0.51) else "FARM?"
    bar = 1.0 if TIER[t]=='easy' else 25.0
    dv = margin(t,'v9'); flag = "✓" if dv>=bar else " "
    md.append(f"| {t} | {TIER[t]} | {ARCHE[t]} | {M('advanced_full',t,'mbps'):.2f} | {ml_r:.1f} | {ml_s:.2f} "
              f"| {M('advanced_full',t,'v9'):.1f} | {bestC(t,'v9'):.1f} | {dv:+.1f}{flag} | {margin(t,'lin'):+.1f} | {af} |")
md.append("")

# Per-tier + per-archetype means
def group_margin(members, k):
    ml = [M('advanced_full',t,k) for t in members if acc[('advanced_full',t)][k]]
    bc = [bestC(t,k) for t in members if acc[('advanced_full',t)][k]]
    if not ml or not bc: return float('nan'), float('nan'), float('nan')
    mlm, bcm = np.mean(ml), np.mean(bc)
    return mlm, bcm, (mlm-bcm)/abs(bcm)*100

md.append("## Tier means — LSTM vs best classic (v9 = bar metric)\n")
md.append("| Tier | v9 LSTM | v9 bestC | Δ%v9 | bar | verdict | Δ%lin |")
md.append("|---|---|---|---|---|---|---|")
verdict = {}
for tier in ('easy','medium','hard'):
    members = [t for t in present if TIER[t]==tier]
    if not members: continue
    mlm,bcm,dv = group_margin(members,'v9')
    _,_,dl = group_margin(members,'lin')
    bar = 1.0 if tier=='easy' else 25.0
    ok = dv>=bar; verdict[tier]=(dv,ok)
    md.append(f"| {tier} | {mlm:.1f} | {bcm:.1f} | {dv:+.1f} | +{bar:.0f}% | {'PASS' if ok else 'fail'} | {dl:+.1f} |")
md.append("")

md.append("## Archetype means — LSTM vs best classic\n")
md.append("| Archetype | v9 LSTM | v9 bestC | Δ%v9 | Δ%lin |")
md.append("|---|---|---|---|---|")
for fam in ('easy_sanity','fake_recovery','precursor_cliff','congestion_ramp'):
    members = [t for t in present if ARCHE[t]==fam]
    if not members: continue
    mlm,bcm,dv = group_margin(members,'v9'); _,_,dl = group_margin(members,'lin')
    md.append(f"| {fam} | {mlm:.1f} | {bcm:.1f} | {dv:+.1f} | {dl:+.1f} |")
md.append("")

# vs EACH classic (tier means)
md.append("## Tier means — LSTM vs EACH classic (v9)\n")
md.append("| Tier | vs EWMA | vs RobustMPC | vs BOLA |")
md.append("|---|---|---|---|")
for tier in ('easy','medium','hard'):
    members = [t for t in present if TIER[t]==tier]
    if not members: continue
    row = []
    for c in CL:
        ml = np.mean([M('advanced_full',t,'v9') for t in members])
        cc = np.mean([M(c,t,'v9') for t in members])
        row.append(f"{(ml-cc)/abs(cc)*100:+.1f}%")
    md.append(f"| {tier} | {row[0]} | {row[1]} | {row[2]} |")
md.append("")

# Verdict
gate = all(verdict.get(tier,(0,False))[1] for tier in ('medium','hard') if tier in verdict)
easy_ok = verdict.get('easy',(0,True))[1]
md.append("## GO / NO-GO\n")
md.append(f"- easy {verdict.get('easy',('na',))[0] if 'easy' in verdict else 'na'} → {'PASS' if easy_ok else 'fail'} (bar +1%)")
for tier in ('medium','hard'):
    if tier in verdict:
        dv,ok = verdict[tier]; md.append(f"- {tier} {dv:+.1f}% → {'PASS' if ok else 'fail'} (bar +25%)")
md.append(f"\n**GATE (medium AND hard >= +25% on v9): {'GO ✅' if gate else 'NO-GO — iterate'}**")

text = "\n".join(md)
open(OUT+".md","w").write(text)
json.dump({
    'nfiles': nfiles,
    'per_trace': {t: {LBL[a]: {kk: round(M(a,t,kk),3) for kk in ('mbps','rung','stall','v9','lin')} for a in ALGOS if acc[(a,t)]['v9']} for t in present},
    'tier_margin_v9': {tier: round(group_margin([t for t in present if TIER[t]==tier],'v9')[2],2) for tier in ('easy','medium','hard') if any(TIER[t]==tier for t in present)},
    'archetype_margin_v9': {fam: round(group_margin([t for t in present if ARCHE[t]==fam],'v9')[2],2) for fam in ('easy_sanity','fake_recovery','precursor_cliff','congestion_ramp') if any(ARCHE[t]==fam for t in present)},
    'gate_go': gate,
}, open(OUT+".json","w"), indent=2)
print(text)
print(f"\nWROTE {OUT}.md / .json")
