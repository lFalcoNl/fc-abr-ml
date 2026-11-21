#!/usr/bin/env python3
"""Score v9 multiplicative-survival QoE (the gate metric, read straight from
qoe_0_100_v9_survival in each session file). Compares ML (advanced_full) from a
given dir against best-of-3 banked classics (default backend/heldout_isolated),
multi-seed mean. Usage:
  score_v9.py --ml-dir backend/final_results [--classics-dir backend/heldout_isolated]
              [--profiles a,b,c] [--seeds 8,29,47,61]
ML results are taken from --ml-dir if present there, else from --classics-dir
(so a partial ML rerun is auto-merged with banked everything-else)."""
import json, glob, statistics, collections, argparse, os
CLS=["ewma_throughput","robust_mpc","bola_enhanced"]; ML="advanced_full"
NAME={"stable_wifi_easy":"Stable Wi-Fi","office_wifi_easy":"Office Wi-Fi","fake_recovery_mobile":"Fake-Recovery",
"home_evening_mild_congestion":"Evening Cong.","lte_5g_handover":"LTE/5G Handover","wifi_roam_congested_ap":"Wi-Fi Roam",
"dsl_crosstalk_retrain":"DSL Crosstalk","stadium_congestion_collapse":"Stadium","starlink_obstruction_cluster":"Starlink","train_tunnel_fades":"Train-Tunnel"}
TIER={"stable_wifi_easy":"easy","office_wifi_easy":"easy","fake_recovery_mobile":"med","home_evening_mild_congestion":"med",
"lte_5g_handover":"med","wifi_roam_congested_ap":"med","dsl_crosstalk_retrain":"hard","stadium_congestion_collapse":"hard",
"starlink_obstruction_cluster":"hard","train_tunnel_fades":"hard"}
ORDER=["stable_wifi_easy","office_wifi_easy","fake_recovery_mobile","home_evening_mild_congestion","lte_5g_handover",
"wifi_roam_congested_ap","dsl_crosstalk_retrain","stadium_congestion_collapse","starlink_obstruction_cluster","train_tunnel_fades"]

def load(folder, seeds):
    per=collections.defaultdict(lambda: collections.defaultdict(list))
    for f in glob.glob(f"{folder}/*.json"):
        try: d=json.load(open(f))
        except: continue
        m=d.get("metadata",{}); a=m.get("algo") or m.get("algorithm"); p=m.get("profile"); sd=m.get("seed")
        if a not in CLS+[ML] or not p: continue
        if seeds and sd not in seeds: continue
        v9=(d.get("summary",{}) or {}).get("qoe_0_100_v9_survival")
        if v9 is None: v9=(d.get("summary",{}) or {}).get("session_qoe")
        if v9 is not None: per[p][a].append((sd,v9))
    return per

ap=argparse.ArgumentParser()
ap.add_argument("--ml-dir", required=True)
ap.add_argument("--classics-dir", default="backend/heldout_isolated")
ap.add_argument("--profiles", default="")
ap.add_argument("--seeds", default="8,29,47,61")
a=ap.parse_args()
seeds=[int(x) for x in a.seeds.split(",") if x.strip()] if a.seeds else None
profs=[p for p in a.profiles.split(",") if p.strip()] or ORDER

mld=load(a.ml_dir, seeds); cld=load(a.classics_dir, seeds)
print(f"v9 0-100 (gate metric) | ML='{a.ml_dir}'  classics='{a.classics_dir}'  seeds={seeds}")
print(f"{'Scenario':<15}{'T':<5}{'EWMA':>7}{'MPC':>7}{'BOLA':>7}{'best3':>7}{'ML':>7}{'Δabs':>7}{'%Δ':>7}{'verdict':>9}{'n':>4}")
print("-"*82)
wins=ties=loss=0; deltas=[]
for p in [x for x in ORDER if x in profs]:
    cl={a_:[v for _,v in cld[p][a_]] for a_ in CLS if cld[p][a_]}
    if not cl or not all(a_ in cl for a_ in CLS):
        print(f"{NAME.get(p,p):<15}{TIER.get(p,'?'):<5}  (missing classics)"); continue
    mlsrc = mld[p][ML] if mld[p][ML] else cld[p][ML]
    if not mlsrc:
        print(f"{NAME.get(p,p):<15}{TIER.get(p,'?'):<5}  (missing ML)"); continue
    mlv=[v for _,v in mlsrc]; n=len(mlv)
    qo={a_:statistics.mean(cl[a_]) for a_ in CLS}; mlq=statistics.mean(mlv)
    best=max(CLS,key=lambda x:qo[x]); bq=qo[best]
    dab=mlq-bq; pd=dab/abs(bq)*100 if abs(bq)>1e-6 else float('inf')
    v = "WIN" if dab>0.3 else ("TIE" if dab>=-0.3 else "LOSS")
    wins+=v=="WIN"; ties+=v=="TIE"; loss+=v=="LOSS"; deltas.append(dab)
    print(f"{NAME.get(p,p):<15}{TIER.get(p,'?'):<5}{qo['ewma_throughput']:>7.1f}{qo['robust_mpc']:>7.1f}{qo['bola_enhanced']:>7.1f}{bq:>7.1f}{mlq:>7.1f}{dab:>+7.1f}{pd:>+6.0f}%{v:>9}{n:>4}")
print("-"*82)
ge0=wins+ties
print(f"\n>=best-of-3 (WIN+TIE, |Δ|<=0.3 = tie): {ge0}/{wins+ties+loss}  (WIN {wins}, TIE {ties}, LOSS {loss})")
if deltas: print(f"abs Δ: mean {statistics.mean(deltas):+.1f} pts, min {min(deltas):+.1f}, max {max(deltas):+.1f}")
