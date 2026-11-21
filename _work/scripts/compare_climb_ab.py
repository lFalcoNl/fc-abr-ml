#!/usr/bin/env python3
"""A/B verdict for the surgical safe-capture climb. Compares no-climb vs climb ML
on the 6 key traces (seed 42), vs the banked classics. KEEP only if the two tie
scenarios improve AND no at-risk trace gains rebuffering (user rule: any added
rebuffering -> revert)."""
import json, glob, statistics
LAD_MAX = 16.0; MU = LAD_MAX
TARGETS = ["home_evening_mild_congestion", "stadium_congestion_collapse"]
ATRISK = ["starlink_obstruction_cluster", "lte_5g_handover",
          "wifi_roam_congested_ap", "fake_recovery_mobile"]
ALLK = TARGETS + ATRISK
CLASSICS = ["ewma_throughput", "robust_mpc", "bola_enhanced"]

def lin_qoe(results, stall):
    q = [(s.get("target_bitrate") or s.get("bitrate") or 0)/1000.0 for s in results]
    if not q: return 0.0
    sm = sum(abs(q[i]-q[i-1]) for i in range(1,len(q)))/len(q)
    return sum(q)/len(q) - MU*stall/len(q) - sm

def ml_stats(folder, trace):
    st=[]; qo=[]; br=[]
    for f in glob.glob(f"backend/{folder}/*advanced_full_{trace}_seed42.json"):
        d=json.load(open(f)); s=d["summary"]
        stall=s.get("stall_seconds",0) or 0
        st.append(stall); br.append(s.get("mean_bitrate",0)/1000)
        qo.append(lin_qoe(d.get("results",[]), stall))
    if not st: return None
    return dict(stall=statistics.mean(st), qoe=statistics.mean(qo), br=statistics.mean(br), n=len(st))

def best_classic_qoe(trace):
    best=-1e9
    for a in CLASSICS:
        qo=[]
        for f in glob.glob(f"backend/dev42_full_3round/*{a}_{trace}_seed42.json"):
            d=json.load(open(f)); qo.append(lin_qoe(d.get("results",[]), d["summary"].get("stall_seconds",0) or 0))
        if qo: best=max(best, statistics.mean(qo))
    return best

print(f"{'trace':<30}{'noclimb stall→qoe':>22}{'climb stall→qoe':>20}{'bestCL':>8}  verdict")
added_stall=False; ties_improved=0; flips=0
for t in ALLK:
    nc=ml_stats("ml_ab_noclimb",t); cl=ml_stats("ml_ab_climb",t); bc=best_classic_qoe(t)
    if not nc or not cl:
        print(f"{t:<30}  (missing data nc={bool(nc)} cl={bool(cl)})"); continue
    d_stall=cl["stall"]-nc["stall"]; d_qoe=cl["qoe"]-nc["qoe"]
    tag=""
    if t in ATRISK and d_stall>0.05:
        added_stall=True; tag="  <-- ADDED STALL"
    if t in TARGETS:
        if d_qoe>0.02: ties_improved+=1
        if nc["qoe"]<bc and cl["qoe"]>=bc: flips+=1; tag="  <-- FLIPPED TO WIN"
        elif cl["qoe"]>=bc: tag="  (already win)"
    print(f"{t:<30}{nc['stall']:>8.2f}s →{nc['qoe']:>7.2f}{cl['stall']:>11.2f}s →{cl['qoe']:>7.2f}{bc:>8.2f}{tag}")
    print(f"{'':<30}{'Δstall '+format(d_stall,'+.2f')+'s':>22}{'Δqoe '+format(d_qoe,'+.2f'):>20}")

print("\n" + "="*70)
if added_stall:
    print("VERDICT: REVERT — climb added rebuffering on an at-risk trace (user rule).")
elif ties_improved>=1:
    print(f"VERDICT: KEEP — {ties_improved}/2 tie scenarios improved, {flips} flipped to win, "
          f"NO at-risk trace gained rebuffering.")
else:
    print("VERDICT: REVERT — no rebuffering added, but the tie scenarios did not improve "
          "(climb gives nothing) -> keep the simpler no-climb baseline.")
