#!/usr/bin/env python3
"""Score the all-3-fail suite: per-scenario ML margin vs EACH classic and vs
best-of-3, with a +15% flag on every medium/hard scenario. Read-only.
Usage: score_all3fail.py <results_dir> [out_prefix]"""
import sys, json, glob, re, os
from collections import defaultdict
import numpy as np

DIR = sys.argv[1] if len(sys.argv) > 1 else "backend/final_results"
OUT = sys.argv[2] if len(sys.argv) > 2 else "scopus/work/predictive_suite/all3fail"
os.makedirs(os.path.dirname(OUT), exist_ok=True)
LADDER = [200,400,800,1500,3000,6000,10000,16000]
def rung(k): return min(range(8), key=lambda i: abs(LADDER[i]-k)) if k else 0
TIER = {'stable_wifi_easy':'easy','office_wifi_easy':'easy',
 'fake_recovery_mobile':'medium','slow_start_overshoot':'medium','competing_flow_buildup':'medium','wifi_interference_sawtooth':'medium',
 'stadium_congestion_collapse':'hard','bufferbloat_blind_cliff':'hard','scheduler_starvation_cliff':'hard','deep_tunnel_blackout':'hard'}
ARCHE = {'stable_wifi_easy':'easy_sanity','office_wifi_easy':'easy_sanity',
 'fake_recovery_mobile':'throughput_trap','slow_start_overshoot':'throughput_trap',
 'competing_flow_buildup':'telemetry_blind_cliff','bufferbloat_blind_cliff':'telemetry_blind_cliff',
 'scheduler_starvation_cliff':'telemetry_blind_cliff','deep_tunnel_blackout':'telemetry_blind_cliff',
 'wifi_interference_sawtooth':'oscillation','stadium_congestion_collapse':'congestion_collapse'}
CL=['ewma_throughput','robust_mpc','bola_enhanced']; ALGOS=CL+['advanced_full']
LBL={'ewma_throughput':'EWMA','robust_mpc':'MPC','bola_enhanced':'BOLA','advanced_full':'ML'}
pat=re.compile(r"R\d+_("+"|".join(ALGOS)+r")_(.+)_seed(\d+)\.json$")
q=defaultdict(lambda: defaultdict(list)); stall=defaultdict(lambda: defaultdict(list)); seeds=set()
for f in glob.glob(os.path.join(DIR,"*.json")):
    m=pat.search(os.path.basename(f))
    if not m: continue
    a,t,sd=m.group(1),m.group(2),m.group(3)
    if t not in TIER: continue
    seeds.add(sd)
    d=json.load(open(f)); s=d['summary']
    q[(a,t)]['v9'].append(float(s.get('qoe_0_100_v9_survival',0) or 0))
    q[(a,t)]['br'].append(float(s.get('mean_delivered_bitrate',0) or 0))
    q[(a,t)]['sw'].append(float(s.get('total_switches',0) or 0))
    stall[(a,t)].setdefault('s',[]).append(1 if float(s.get('total_stall_duration_s',s.get('stall_seconds',0)) or 0)>0 else 0)
def Q(a,t,k='v9'): v=q[(a,t)][k]; return float(np.mean(v)) if v else float('nan')
def mg(ml,c): return (ml-c)/abs(c)*100 if abs(c)>1e-9 else float('nan')
present=sorted({t for (a,t) in q}, key=lambda t:(['easy','medium','hard'].index(TIER[t]),ARCHE[t],t))
md=[]
md.append(f"# All-3-fail suite — per-scenario QoE-v9 (seeds={sorted(seeds)}, PRELIMINARY 1-seed)\n")
md.append(f"dir={DIR}. Goal: ML beats best-of-3 by >=15% on EVERY medium/hard scenario.\n")
md.append("| Scenario | Tier | Archetype | EWMA | MPC | BOLA | ML | vsEWMA | vsMPC | vsBOLA | **vsBest** | +15%? |")
md.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
allpass=True; fails=[]
for t in present:
    e,mp,b,ml=Q('ewma_throughput',t),Q('robust_mpc',t),Q('bola_enhanced',t),Q('advanced_full',t)
    bc=max(e,mp,b); d=mg(ml,bc)
    flag=''
    if TIER[t] in ('medium','hard'):
        ok=d>=15.0
        flag='✅' if ok else '❌'
        if not ok: allpass=False; fails.append((t,d))
    md.append(f"| {t} | {TIER[t]} | {ARCHE[t]} | {e:.1f} | {mp:.1f} | {b:.1f} | {ml:.1f} | {mg(ml,e):+.0f} | {mg(ml,mp):+.0f} | {mg(ml,b):+.0f} | **{d:+.1f}** | {flag} |")
md.append("")
# tier + archetype means
md.append("## Tier & archetype means (ML vs best-of-3)\n")
md.append("| Group | ML | bestC | Δ%vBest |")
md.append("|---|---|---|---|")
for tier in ('easy','medium','hard'):
    mem=[t for t in present if TIER[t]==tier]
    if not mem: continue
    ml=np.mean([Q('advanced_full',t) for t in mem]); bc=np.mean([max(Q('ewma_throughput',t),Q('robust_mpc',t),Q('bola_enhanced',t)) for t in mem])
    md.append(f"| tier:{tier} | {ml:.1f} | {bc:.1f} | {mg(ml,bc):+.1f} |")
for fam in ('throughput_trap','telemetry_blind_cliff','oscillation','congestion_collapse'):
    mem=[t for t in present if ARCHE[t]==fam]
    if not mem: continue
    ml=np.mean([Q('advanced_full',t) for t in mem]); bc=np.mean([max(Q('ewma_throughput',t),Q('robust_mpc',t),Q('bola_enhanced',t)) for t in mem])
    md.append(f"| arch:{fam} | {ml:.1f} | {bc:.1f} | {mg(ml,bc):+.1f} |")
md.append("")
# stall rates
md.append("## Stall-run-rate per algorithm\n")
sr={}
for a in ALGOS:
    runs=[v for t in present for v in stall[(a,t)].get('s',[])]
    sr[a]=100*np.mean(runs) if runs else 0
md.append(' · '.join(f"{LBL[a]} {sr[a]:.0f}%" for a in ALGOS))
md.append("")
md.append(f"## VERDICT: {'ALL medium/hard clear +15% vs best-of-3 ✅' if allpass else 'NOT YET — '+', '.join(f'{t} ({d:+.1f}%)' for t,d in fails)}")
text="\n".join(md)
open(OUT+".md","w").write(text)
json.dump({'pass':allpass,'fails':[(t,round(d,1)) for t,d in fails],
  'per_scenario':{t:{LBL[a]:round(Q(a,t),1) for a in ALGOS} for t in present}}, open(OUT+".json","w"), indent=2)
print(text); print(f"\nWROTE {OUT}.md/.json")
