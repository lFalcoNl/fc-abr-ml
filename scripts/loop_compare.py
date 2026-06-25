#!/usr/bin/env python3
"""Loop comparison: per-trace ML-vs-best-classic delta under THREE metrics
(QoE v10 comprehensive-survival, v9 survival, Pensieve-linear mu=4.3), flagging any
negative trace. Advanced read from --adv dir (fresh), baselines from --base dir (reused).
Usage: python scripts/loop_compare.py [--adv backend/final_results] [--base backend/results_final_4algo]"""
import json, glob, re, sys, math
sys.path.insert(0, "scripts")
from playback_experience_score import pes_from_records, quality_curve
from collections import defaultdict

ADV = "backend/final_results"; BASE = "backend/results_final_4algo"
a = sys.argv
if "--adv" in a: ADV = a[a.index("--adv")+1]
if "--base" in a: BASE = a[a.index("--base")+1]
DIFF={"stable_wifi_easy":"easy","office_wifi_easy":"easy","home_evening_mild_congestion":"medium","fake_recovery_mobile":"medium","lte_5g_handover":"medium","fcc_broadband_variable":"medium","train_tunnel_fades":"hard","stadium_congestion_collapse":"hard","docsis_bufferbloat_upload":"hard","competing_video_call":"hard","starlink_jitter_dropouts":"hard","cell_edge_handover_gap":"hard"}
ORDER=sorted(DIFF,key=lambda t:(["easy","medium","hard"].index(DIFF[t]),t))
BASELINES=["ewma_throughput","robust_mpc","bola_enhanced"]

def v9(records, s):
    n=len(records) or 1; q=0.0; pstall=0.0
    for r in records:
        q += quality_curve((r.get("bitrate") or 0)/1000.0)
        pstall=max(pstall, float(r.get("stallDuration") or 0))
    meanQ=q/n
    stalls=(s.get("qoe_penalties",{}) or {}).get("stall_events",0) or 0
    tot=s.get("total_stall_duration_s",pstall) or 0; dur=s.get("duration_sec") or max(1,n)
    surv=math.exp(-8.0*tot/max(dur,1))*math.exp(-0.04*stalls)
    sw=(s.get("total_switches",(s.get("qoe_penalties",{}) or {}).get("switches",0)) or 0)/max(dur/60.0,1e-6)
    return max(0,min(100,100*meanQ*surv-min(15,sw*1.5)))

def lin(records, mu=4.3):
    tot=0.0; pst=0.0; pbr=None; n=len(records) or 1
    for r in records:
        br=(r.get("bitrate") or 0)/1000.0; sc=float(r.get("stallDuration") or 0); inc=max(0,sc-pst); pst=sc
        sw=0 if pbr is None else abs(br-pbr); pbr=br
        tot+=br-mu*inc-sw
    return tot/n

def load(d, algo, trace):
    out=[]
    for f in glob.glob(f"{d}/R*_{algo}_{trace}_seed*.json"):
        j=json.load(open(f)); R=j.get("results") or []; s=j.get("summary",{})
        out.append((pes_from_records(R,s)[0], v9(R,s), lin(R)))
    return out
def mean(xs,i): xs=[x[i] for x in xs]; return sum(xs)/len(xs) if xs else float("nan")

print(f"{'trace':<28}{'diff':<6}{'QoEv10 Δ%':>11}{'v9 Δ%':>9}   flag")
print("-"*70)
agg=defaultdict(lambda:[0.0,0.0,0,0.0,0.0])  # tier -> [ml_pes,best_pes,n, ml_v9,best_v9]
neg=[]
for t in ORDER:
    adv=load(ADV,"advanced_full",t)
    if not adv: continue
    ml=(mean(adv,0),mean(adv,1),mean(adv,2))
    bp=bv=bl=-1e9
    for b in BASELINES:
        bb=load(BASE,b,t)
        if bb: bp=max(bp,mean(bb,0)); bv=max(bv,mean(bb,1)); bl=max(bl,mean(bb,2))
    d_pes=(ml[0]-bp)/abs(bp)*100 if bp>0 else float('nan')
    d_v9 =(ml[1]-bv)/abs(bv)*100 if bv>0 else float('nan')
    d_lin=(ml[2]-bl)/abs(bl)*100 if abs(bl)>1e-6 else float('nan')
    flag="" if d_pes>0 else "  <-- NEGATIVE (QoE v10)"
    if d_pes<=0: neg.append(t)
    print(f"{t:<28}{DIFF[t]:<6}{d_pes:>+10.1f}%{d_v9:>+8.0f}%{flag}")
    a=agg[DIFF[t]]; a[0]+=ml[0]; a[1]+=bp; a[2]+=1; a[3]+=ml[1]; a[4]+=bv
print("-"*78)
for tier in ("easy","medium","hard"):
    a=agg[tier]
    if a[2]: print(f"{tier:<8} QoEv10 ML {a[0]/a[2]:.1f} vs best {a[1]/a[2]:.1f} = {(a[0]-a[1])/a[1]*100:+.1f}%   | v9 {(a[3]-a[4])/a[4]*100:+.1f}%")
print(f"\nNEGATIVE traces under QoE v10: {neg if neg else 'NONE — all positive'}")
print("GOAL: all positive AND medium/hard >= +20%")
