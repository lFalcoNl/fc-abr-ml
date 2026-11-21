#!/usr/bin/env python3
"""Multi-seed scorer: per-scenario MEAN QoE-v9 over seeds, ML best-of-3 margin,
+10% flag (medium/hard; easy=non-negative). Read-only.
Usage: score_multiseed.py <dir> [out_prefix] [tier_json]"""
import sys, json, glob, re, os
from collections import defaultdict
import numpy as np
DIR=sys.argv[1] if len(sys.argv)>1 else "backend/final_results_v9_multiseed"
OUT=sys.argv[2] if len(sys.argv)>2 else "scopus/work/predictive_suite/multiseed"
os.makedirs(os.path.dirname(OUT),exist_ok=True)
# default tier map (old suite + any throughput-trap replacements added later)
TIER=json.loads(sys.argv[3]) if len(sys.argv)>3 else {
 'stable_wifi_easy':'easy','office_wifi_easy':'easy',
 'fake_recovery_mobile':'medium','home_evening_mild_congestion':'medium','lte_5g_handover':'medium',
 'stadium_congestion_collapse':'hard','train_tunnel_fades':'hard','docsis_bufferbloat_upload':'hard',
 'competing_video_call':'hard','starlink_jitter_dropouts':'hard'}
CL=['ewma_throughput','robust_mpc','bola_enhanced']; ALGOS=CL+['advanced_full']
LBL={'ewma_throughput':'EWMA','robust_mpc':'MPC','bola_enhanced':'BOLA','advanced_full':'ML'}
pat=re.compile(r"R\d+_("+"|".join(ALGOS)+r")_(.+)_seed(\d+)\.json$")
q=defaultdict(lambda: defaultdict(list)); stall=defaultdict(list); seeds=set()
for f in glob.glob(os.path.join(DIR,"*.json")):
    m=pat.search(os.path.basename(f))
    if not m: continue
    a,t,sd=m.groups()
    if t not in TIER: continue
    seeds.add(sd)
    s=json.load(open(f))['summary']
    q[(a,t)][sd]=s.get('qoe_0_100_v9_survival',0)
    stall[a].append(1 if float(s.get('total_stall_duration_s',s.get('stall_seconds',0)) or 0)>0 else 0)
def M(a,t):
    v=[q[(a,t)][sd] for sd in q[(a,t)]]; return float(np.mean(v)) if v else float('nan')
def ns(t): return len(q[('advanced_full',t)])
present=sorted({t for (a,t) in q}, key=lambda t:(['easy','medium','hard'].index(TIER[t]),t))
md=[f"# Multi-seed mean QoE-v9 (seeds={sorted(seeds)}, dir={os.path.basename(DIR)})\n",
    "Bar: medium/hard ML vs best-of-3 >= +10%; easy non-negative.\n",
    "| Scenario | Tier | n | EWMA | MPC | BOLA | ML | vsEWMA | vsMPC | vsBOLA | **vsBest** | +10%? |",
    "|---|---|---|---|---|---|---|---|---|---|---|---|"]
def mg(ml,c): return (ml-c)/abs(c)*100 if abs(c)>1e-9 else float('nan')
passes=[]; fails=[]
for t in present:
    e,mp,b,ml=M('ewma_throughput',t),M('robust_mpc',t),M('bola_enhanced',t),M('advanced_full',t)
    bc=max(e,mp,b); d=mg(ml,bc)
    if TIER[t]=='easy': flag='ok' if d>=-1 else 'NEG'
    else:
        ok=d>=10.0; flag='PASS' if ok else 'FAIL'; (passes if ok else fails).append((t,round(d,1)))
    md.append(f"| {t} | {TIER[t]} | {ns(t)} | {e:.1f} | {mp:.1f} | {b:.1f} | {ml:.1f} | {mg(ml,e):+.0f} | {mg(ml,mp):+.0f} | {mg(ml,b):+.0f} | **{d:+.1f}** | {flag} |")
md.append("")
mh=[t for t in present if TIER[t] in ('medium','hard')]
md.append(f"## medium/hard: {len(passes)}/{len(mh)} clear +10% vs best-of-3\n")
md.append(f"- PASS: {passes}")
md.append(f"- FAIL: {fails}")
md.append(f"\n## stall-run-rate: "+' · '.join(f"{LBL[a]} {100*np.mean(stall[a]):.0f}%" for a in ALGOS if stall[a]))
text="\n".join(md); open(OUT+".md","w").write(text)
json.dump({'seeds':sorted(seeds),'pass':passes,'fail':fails,
  'per':{t:{LBL[a]:round(M(a,t),1) for a in ALGOS} for t in present}}, open(OUT+".json","w"),indent=2)
print(text); print(f"\nWROTE {OUT}.md/.json")
