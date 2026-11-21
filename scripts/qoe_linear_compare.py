#!/usr/bin/env python3
"""Read-only metric comparison on the held-out JSONs: canonical Pensieve LINEAR QoE
vs the project v9 multiplicative-survival QoE, uniform across all 4 algorithms.

Linear QoE (Mao et al., "Neural Adaptive Video Streaming with Pensieve", SIGCOMM 2017;
also Yin et al. MPC, SIGCOMM 2015): over N chunks,
    QoE = SUM_n q(R_n) - mu * SUM_n T_n - SUM_n |q(R_n) - q(R_{n-1})|
with the LINEAR quality q(R)=R (Mbps), rebuffer penalty mu, smoothness coef 1.0.
Pensieve's published mu = 4.3 (= their max bitrate 4300 kbps). We report mu=4.3 as the
primary and mu in {8,16} as robustness (16 = our ladder's max bitrate, the "mu = max
bitrate" convention). Coefficients are the published standard, NOT tuned; applied
identically to EWMA/RobustMPC/BOLA/LSTM. v9 is read from each run's summary.
Chunks = 30 four-second segments (all runs are 120 s).
"""
import sys, json, glob, re, os, csv
from collections import defaultdict
import numpy as np

DIR = open("/tmp/phenom_dir_heldout5.txt").read().strip()
OUT = os.path.join("/Users/makohon/Desktop/PHD/AdaptiveMLStreaming", "scopus", "work", "qoe_linear_compare")
os.makedirs(OUT, exist_ok=True)
LADDER = [200,400,800,1500,3000,6000,10000,16000]
def rung(k): return min(range(8), key=lambda i: abs(LADDER[i]-k)) if k else 0
TIER = {'stable_wifi_easy':'easy','office_wifi_easy':'easy','home_evening_mild_congestion':'medium',
 'fake_recovery_mobile':'medium','lte_5g_handover':'medium','train_tunnel_fades':'hard',
 'stadium_congestion_collapse':'hard','docsis_bufferbloat_upload':'hard','competing_video_call':'hard',
 'starlink_jitter_dropouts':'hard'}
CL = ['ewma_throughput','robust_mpc','bola_enhanced']; ALGOS = CL+['advanced_full']
LBL = {'ewma_throughput':'EWMA','robust_mpc':'RobustMPC','bola_enhanced':'BOLA','advanced_full':'LSTM'}
PAT = re.compile(r"R\d+_("+"|".join(ALGOS)+r")_(.+)_seed(\d+)\.json$")
MU_PRIMARY = 4.3
MU_SWEEP = [4.3, 8.0, 16.0]

def segments(results):
    dv = [float(x.get('delivered_bitrate',0) or 0) for x in results]
    segs = []
    for i in range(0, len(dv), 4):
        w = dv[i:i+4]
        if w: segs.append(sum(w)/len(w))
    return segs

def linear_qoe(segs, rebuf_s, mu):
    q = [b/1000.0 for b in segs]                      # Mbps
    quality = sum(q)
    smooth = sum(abs(q[i]-q[i-1]) for i in range(1, len(q)))
    return quality - mu*rebuf_s - smooth

# per (algo,trace) -> lists over seeds
acc = defaultdict(lambda: defaultdict(list))
for f in glob.glob(os.path.join(DIR, "R*_*.json")):
    if 'browser-log' in f: continue
    m = PAT.search(os.path.basename(f))
    if not m: continue
    a, t = m.group(1), m.group(2)
    if t not in TIER: continue
    try:
        d = json.load(open(f)); s = d['summary']; r = d['results']
        segs = segments(r)
        rebuf = float(s.get('total_stall_duration_s', s.get('stall_seconds',0)) or 0)
        acc[(a,t)]['mbps'].append(float(s.get('mean_delivered_bitrate',0) or 0)/1000.0)
        acc[(a,t)]['rung'].append(np.mean([rung(b) for b in segs]) if segs else 0)
        acc[(a,t)]['stall'].append(rebuf)
        acc[(a,t)]['v9'].append(float(s.get('qoe_0_100_v9_survival',0) or 0))
        for mu in MU_SWEEP:
            acc[(a,t)]['lin%.1f'%mu].append(linear_qoe(segs, rebuf, mu))
    except Exception:
        pass

def M(a,t,k): v=acc[(a,t)][k]; return float(np.mean(v)) if v else float('nan')
traces = sorted(TIER, key=lambda t:(['easy','medium','hard'].index(TIER[t]),t))
linkey = 'lin%.1f'%MU_PRIMARY

# ---------- CSV ----------
with open(os.path.join(OUT,'qoe_linear_pertrace.csv'),'w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['trace','tier','algo','mean_bitrate_mbps','mean_rung','stall_s','qoe_linear_mu4.3','qoe_v9'])
    for t in traces:
        for a in ALGOS:
            w.writerow([t,TIER[t],LBL[a],'%.2f'%M(a,t,'mbps'),'%.2f'%M(a,t,'rung'),'%.2f'%M(a,t,'stall'),
                        '%.1f'%M(a,t,linkey),'%.2f'%M(a,t,'v9')])

md=[]
md.append('# Linear (Pensieve) QoE vs v9 — held-out (aggressive model, seeds 8/29/47/61, 4 algos)\n')
md.append('Linear QoE = SUM(R_n Mbps) − μ·rebuffer_s − SUM|ΔR_n|, μ=4.3 (Pensieve standard, Mao et al. SIGCOMM 2017), '
          '30×4s chunks. v9 = multiplicative-survival (project metric). Same formula for every algorithm; μ not tuned.\n')

# ---------- Table A: per-trace per-algo ----------
md.append('## A. Per-trace, per-algorithm\n')
md.append('| Trace | Tier | Algo | Bitrate (Mbps) | Mean rung | Stall (s) | QoE-linear (μ=4.3) | QoE-v9 |')
md.append('|---|---|---|---|---|---|---|---|')
for t in traces:
    for a in ALGOS:
        md.append('| %s | %s | %s | %.2f | %.1f | %.2f | %.1f | %.1f |'%(
            t, TIER[t], LBL[a], M(a,t,'mbps'), M(a,t,'rung'), M(a,t,'stall'), M(a,t,linkey), M(a,t,'v9')))
    md.append('')

# ---------- Table B: ML margin vs best classic under both ----------
md.append('## B. LSTM vs best classic — margin under BOTH metrics (+25% flags)\n')
md.append('| Trace | Tier | ML Mbps / bestC Mbps | Δ% LINEAR | Δ% v9 | +25% linear? | +25% v9? |')
md.append('|---|---|---|---|---|---|---|')
def margin(t, key):
    ml=M('advanced_full',t,key); cl=[M(a,t,key) for a in CL]; bc=max(cl)
    return (ml-bc)/abs(bc)*100 if abs(bc)>1e-9 else float('nan'), ml, bc
tier_lin=defaultdict(lambda:[[],[]]); tier_v9=defaultdict(lambda:[[],[]])
for t in traces:
    dl,mll,bcl = margin(t, linkey); dv,mlv,bcv = margin(t,'v9')
    mlb=M('advanced_full',t,'mbps'); bcb=max(M(a,t,'mbps') for a in CL)
    bar = 1.0 if TIER[t]=='easy' else 25.0
    md.append('| %s | %s | %.2f / %.2f | %+.1f%% | %+.1f%% | %s | %s |'%(
        t,TIER[t],mlb,bcb,dl,dv, 'YES' if dl>=bar else 'no', 'YES' if dv>=bar else 'no'))
    tier_lin[TIER[t]][0].append(M('advanced_full',t,linkey)); tier_lin[TIER[t]][1].append(max(M(a,t,linkey) for a in CL))
    tier_v9[TIER[t]][0].append(mlv); tier_v9[TIER[t]][1].append(bcv)
md.append('')

# ---------- Table C: tier means under both ----------
md.append('## C. Tier means — LSTM vs best classic, both metrics\n')
md.append('| Tier | QoE-linear ML | QoE-linear bestC | Δ% linear | bar | QoE-v9 ML | QoE-v9 bestC | Δ% v9 | bar |')
md.append('|---|---|---|---|---|---|---|---|---|')
for tier in ('easy','medium','hard'):
    mll=np.mean(tier_lin[tier][0]); bcl=np.mean(tier_lin[tier][1]); dl=(mll-bcl)/abs(bcl)*100
    mlv=np.mean(tier_v9[tier][0]); bcv=np.mean(tier_v9[tier][1]); dv=(mlv-bcv)/abs(bcv)*100
    bar='+1%' if tier=='easy' else '+25%'
    md.append('| %s | %.1f | %.1f | %+.1f%% | %s | %.2f | %.2f | %+.1f%% | %s |'%(
        tier,mll,bcl,dl,('PASS' if (dl>=1 if tier=='easy' else dl>=25) else 'fail'),
        mlv,bcv,dv,bar))
md.append('')

# ---------- Robustness: tier margin vs mu ----------
md.append('## D. Robustness — LSTM tier-mean margin vs rebuffer weight μ (linear)\n')
md.append('| Tier | μ=4.3 (Pensieve) | μ=8 | μ=16 (=max rung) | v9 |')
md.append('|---|---|---|---|---|')
def tier_margin_mu(tier, key):
    ml=[M('advanced_full',t,key) for t in traces if TIER[t]==tier]
    bc=[max(M(a,t,key) for a in CL) for t in traces if TIER[t]==tier]
    return (np.mean(ml)-np.mean(bc))/abs(np.mean(bc))*100
for tier in ('easy','medium','hard'):
    row=[ '%+.1f%%'%tier_margin_mu(tier,'lin%.1f'%mu) for mu in MU_SWEEP ]
    row.append('%+.1f%%'%tier_margin_mu(tier,'v9'))
    md.append('| %s | %s |'%(tier,' | '.join(row)))
md.append('')

# stall-run-rate
md.append('## Stall-run-rate (any stall, n=40)\n')
sr={}
for a in ALGOS:
    runs=[1 if v>0 else 0 for t in traces for v in acc[(a,t)]['stall']]
    sr[a]=100*np.mean(runs) if runs else 0
md.append(' · '.join('%s %.1f%%'%(LBL[a],sr[a]) for a in ALGOS)+'\n')

open(os.path.join(OUT,'qoe_linear_compare.md'),'w').write('\n'.join(md))
json.dump({'per_trace':{t:{LBL[a]:{'mbps':round(M(a,t,'mbps'),2),'rung':round(M(a,t,'rung'),2),
    'stall_s':round(M(a,t,'stall'),2),'qoe_linear_mu4.3':round(M(a,t,linkey),1),'qoe_v9':round(M(a,t,'v9'),2)}
    for a in ALGOS} for t in traces}}, open(os.path.join(OUT,'qoe_linear_compare.json'),'w'), indent=2)
print('\n'.join(md))
print('\nWROTE:', os.path.join(OUT,'qoe_linear_compare.md'),'| .csv | .json')
