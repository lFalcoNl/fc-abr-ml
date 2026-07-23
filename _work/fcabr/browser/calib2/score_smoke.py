#!/usr/bin/env python3
"""
Score the calibrated FC-ABR smoke (seed 8) at mu=R_max and compare BEFORE (dev-4
baseline fcabr, kappa=1) vs AFTER (calibrated fcabr, kappa/B_floor). Linear QoE is
computed identically to summarize_fcabr.py / scripts/score_linear_qoe.py:
    QoE = mean_n q(R_n) - mu*stall_seconds/N - mean_n |q(R_{n+1})-q(R_n)|,  q=target_bitrate/1000
plus a startup(<=10s)-vs-steady stall split for fcabr.

Usage: python3 score_smoke.py <smoke_dir> <dev4_dir> [--mu 16.0]
"""
import json, glob, os, sys, argparse

PROFS=["office_wifi_easy","stable_wifi_easy","lte_5g_handover","starlink_obstruction_cluster"]
TIER={"office_wifi_easy":"abundant","stable_wifi_easy":"abundant",
      "lte_5g_handover":"cliff","starlink_obstruction_cluster":"cliff"}

def lq(res, stall, mu):
    q=[(r.get("target_bitrate") or r.get("bitrate") or 0)/1000.0 for r in res]; n=len(q)
    if not n: return 0.0
    sm=sum(abs(q[i]-q[i-1]) for i in range(1,n))/n
    return sum(q)/n - mu*stall/n - sm

def stall_split(res):
    prev=0; su=0; sd=0
    for r in res:
        st=r.get("stalls",0) or 0
        if st>prev:
            if (r.get("sample_time_s") or 999)<=10: su+=1
            else: sd+=1
        prev=st
    return su,sd

def load(f):
    d=json.load(open(f)); s=d["summary"]; res=d["results"]
    return dict(br=(s.get("mean_bitrate",0) or 0)/1000.0,
                stall=s.get("total_stall_duration_s",0) or 0,
                nst=s.get("total_stalls",0) or 0, res=res)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("smoke"); ap.add_argument("dev4")
    ap.add_argument("--mu", type=float, default=16.0); a=ap.parse_args()
    mu=a.mu
    print(f"=== FC-ABR calibrated smoke (seed 8) vs dev-4 baseline, mu={mu} (R_max) ===\n")
    print(f"{'tier':9}{'profile':30}{'algo/variant':22}{'Mb/s':>6}{'stall':>7}{'#st':>4}{'st/sd':>6}{'QoE@mu':>8}")
    print("-"*95)
    rows={}
    for p in PROFS:
        # AFTER: calibrated fcabr
        fc=glob.glob(os.path.join(a.smoke,f"R1_fcabr_{p}_seed8.json"))
        if fc:
            d=load(fc[0]); su,sd=stall_split(d["res"]); qo=lq(d["res"],d["stall"],mu)
            rows[(p,"cal")]=dict(**d,su=su,sd=sd,qoe=qo)
            print(f"{TIER[p]:9}{p:30}{'fcabr CALIBRATED':22}{d['br']:6.2f}{d['stall']:7.2f}{d['nst']:4.0f}{su:3.0f}/{sd:<2.0f}{qo:8.2f}")
        # BEFORE: dev-4 baseline fcabr (kappa=1)
        bf=os.path.join(a.dev4,f"R1_fcabr_{p}_seed8.json")
        if os.path.exists(bf):
            d=load(bf); su,sd=stall_split(d["res"]); qo=lq(d["res"],d["stall"],mu)
            rows[(p,"base")]=dict(**d,su=su,sd=sd,qoe=qo)
            print(f"{'':9}{'':30}{'fcabr dev-4 (k=1)':22}{d['br']:6.2f}{d['stall']:7.2f}{d['nst']:4.0f}{su:3.0f}/{sd:<2.0f}{qo:8.2f}")
        # reference: pensieve + best classic (dev-4 seed8)
        for a2 in ["pensieve_trained","ewma_throughput","robust_mpc","bola_enhanced"]:
            rf=os.path.join(a.dev4,f"R1_{a2}_{p}_seed8.json")
            if os.path.exists(rf):
                d=load(rf); qo=lq(d["res"],d["stall"],mu); rows[(p,a2)]=dict(**d,qoe=qo)
        print()
    # aggregate + verdict signals
    print("=== SUMMARY (calibrated fcabr vs dev-4 baseline fcabr, seed 8) ===")
    print(f"{'profile':30}{'cal_Mb/s':>9}{'cal_stall':>10}{'cal_QoE':>8}{'base_stall':>11}{'base_QoE':>9}{'dQoE':>7}")
    agg_cal=0; agg_base=0; nc=0
    cliffs_zero=True; abundant_ok=True
    for p in PROFS:
        c=rows.get((p,"cal")); b=rows.get((p,"base"))
        if not c: continue
        dq=c["qoe"]-(b["qoe"] if b else 0); nc+=1; agg_cal+=c["qoe"]; agg_base+=(b["qoe"] if b else 0)
        print(f"{p:30}{c['br']:9.2f}{c['stall']:10.2f}{c['qoe']:8.2f}{(b['stall'] if b else 0):11.2f}{(b['qoe'] if b else 0):9.2f}{dq:7.2f}")
        if TIER[p]=="cliff" and c["sd"]>0: cliffs_zero=False       # steady (non-startup) stall remains
        if TIER[p]=="abundant" and (c["br"]<13.0 or c["stall"]>0.5): abundant_ok=False
    print(f"\n  calibrated mean QoE@{mu} = {agg_cal/nc:.2f}   baseline mean = {agg_base/nc:.2f}   (n={nc})")
    print(f"  cliffs 0 steady-stall: {cliffs_zero}   abundant preserved (>=13 Mb/s, 0 stall): {abundant_ok}")
    print(f"  >>> {'GO' if (cliffs_zero and abundant_ok) else 'NO-GO / needs review'}")

if __name__=="__main__": main()
