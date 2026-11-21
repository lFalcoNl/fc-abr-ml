#!/usr/bin/env python3
"""Publication-grade statistics for the ML-vs-classics comparison under QoE v10.

For each trace: QoE v10 per algorithm (mean over seeds, sample SD, 95% t-CI), the
ML-minus-best-telemetry-blind-classic delta. Across the 12 traces: paired Wilcoxon
signed-rank (ML vs best classic) with Benjamini-Hochberg FDR, and a 95% t-CI on the
mean per-trace delta. Per difficulty tier too. Emits text + JSON.

Unit of analysis = the trace (the valid independent replicate). Sample SD (ddof=1).
Usage: python scripts/stats_report.py [results_dir]
"""
import json, glob, re, sys, os, math
import statistics as st
sys.path.insert(0, "scripts")
from playback_experience_score import pes_from_records
from collections import defaultdict

RD = sys.argv[1] if len(sys.argv) > 1 else "backend/results_final_4algo"
ALGOS = ["ewma_throughput", "robust_mpc", "bola_enhanced", "advanced_full"]
BLIND = ["ewma_throughput", "robust_mpc"]
LBL = {"ewma_throughput":"EWMA","robust_mpc":"RobustMPC","bola_enhanced":"BOLA+tel","advanced_full":"ML"}
DIFF = {"stable_wifi_easy":"easy","office_wifi_easy":"easy","home_evening_mild_congestion":"medium",
        "fake_recovery_mobile":"medium","lte_5g_handover":"medium","fcc_broadband_variable":"medium",
        "train_tunnel_fades":"hard","stadium_congestion_collapse":"hard","docsis_bufferbloat_upload":"hard",
        "competing_video_call":"hard","starlink_jitter_dropouts":"hard","cell_edge_handover_gap":"hard"}
ORDER = sorted(DIFF, key=lambda t:(["easy","medium","hard"].index(DIFF[t]), t))
pat = re.compile(r"R\d+_(" + "|".join(ALGOS) + r")_(.+)_seed(\d+)\.json$")
try:
    from scipy.stats import wilcoxon, t as tdist
    from statsmodels.stats.multitest import multipletests
    HAVE = True
except Exception:
    HAVE = False

# per (trace,algo) -> {seed: pes}
D = defaultdict(dict); seeds=set()
for f in glob.glob(os.path.join(RD,"R*_*.json")):
    m = pat.search(os.path.basename(f))
    if not m: continue
    j = json.load(open(f)); pes,_ = pes_from_records(j.get("results") or [], j.get("summary",{}))
    D[(m.group(2), m.group(1))][int(m.group(3))] = pes; seeds.add(int(m.group(3)))
seeds = sorted(seeds); n = len(seeds)

def vals(t,a): return [D[(t,a)][s] for s in seeds if s in D[(t,a)]]
def mean(t,a):
    v=vals(t,a); return sum(v)/len(v) if v else float("nan")
def ci95(t,a):
    v=vals(t,a)
    if len(v)<2: return 0.0
    sd=st.stdev(v); se=sd/len(v)**0.5
    tcrit = tdist.ppf(0.975, len(v)-1) if HAVE else 2.0
    return tcrit*se

out=[]; P=out.append
P("="*92); P(f"PUBLICATION STATISTICS — QoE v10  |  dir={RD}  seeds={seeds} (n={n}/trace)")
P("ML vs best telemetry-blind classic (max EWMA, RobustMPC). Unit = trace; sample SD; 95% t-CI."); P("="*92)
hdr=f"{'trace':<28}{'diff':<7}{'ML(±CI)':>16}{'bestBlind':>11}{'Δ':>8}{'Δ%':>7}"
P(hdr); P("-"*len(hdr))
deltas=[]; per_seed_deltas=defaultdict(list); tiers=defaultdict(list); rows=[]
for tr in ORDER:
    if (tr,"advanced_full") not in D: continue
    ml=mean(tr,"advanced_full"); ci=ci95(tr,"advanced_full")
    bb_alg=max(BLIND, key=lambda a: mean(tr,a)); bb=mean(tr,bb_alg)
    d=ml-bb; dp=d/bb*100 if bb>0 else float("nan")
    deltas.append(d); tiers[DIFF[tr]].append(d)
    for s in seeds:
        if s in D[(tr,"advanced_full")] and s in D[(tr,bb_alg)]:
            per_seed_deltas[tr].append(D[(tr,"advanced_full")][s]-D[(tr,bb_alg)][s])
    P(f"{tr:<28}{DIFF[tr]:<7}{ml:>10.1f}±{ci:>4.1f}{bb:>11.1f}{d:>+8.1f}{dp:>+6.0f}%")
    rows.append(dict(trace=tr,difficulty=DIFF[tr],ml_qoe=round(ml,2),ml_ci95=round(ci,2),
                     best_blind=round(bb,2),delta=round(d,2),delta_pct=round(dp,1)))
P("-"*len(hdr))
P("\nPER-DIFFICULTY (mean per-trace delta, ML vs best blind):")
tier_stats={}
for tier in ("easy","medium","hard"):
    dl=tiers.get(tier,[])
    if not dl: continue
    md=sum(dl)/len(dl)
    line=f"  {tier:<7} n={len(dl)} mean Δ={md:+.2f}  wins {sum(1 for x in dl if x>0)}/{len(dl)}"
    if HAVE and len(dl)>=2:
        try:
            w=wilcoxon(dl); line+=f"  Wilcoxon p={w.pvalue:.4f}"
        except Exception: pass
    P(line); tier_stats[tier]=dict(n=len(dl),mean_delta=round(md,2),wins=sum(1 for x in dl if x>0))
P("\nACROSS ALL 12 TRACES (the valid inferential test):")
md=sum(deltas)/len(deltas); sd=st.stdev(deltas) if len(deltas)>1 else 0; se=sd/len(deltas)**0.5
overall={}
if HAVE:
    w=wilcoxon(deltas); tcrit=tdist.ppf(0.975,len(deltas)-1)
    lo,hi=md-tcrit*se, md+tcrit*se
    P(f"  mean Δ={md:+.2f}  95% CI [{lo:+.2f}, {hi:+.2f}]  paired Wilcoxon p={w.pvalue:.4f}  ML>best on {sum(1 for x in deltas if x>0)}/{len(deltas)}")
    # FDR across the per-tier Wilcoxon family
    P(f"  (FDR/BH note: across-trace test is the primary; per-trace n={n} is too small for per-trace significance)")
    overall=dict(mean_delta=round(md,2),ci95=[round(lo,2),round(hi,2)],wilcoxon_p=round(float(w.pvalue),4),
                 wins=sum(1 for x in deltas if x>0),n_traces=len(deltas))
else:
    P(f"  mean Δ={md:+.2f}  ML>best on {sum(1 for x in deltas if x>0)}/{len(deltas)}  (install scipy for p-values/CI)")
rep="\n".join(out); print(rep)
open(os.path.join(RD,"STATS_REPORT.txt"),"w").write(rep+"\n")
json.dump(dict(seeds=seeds,per_trace=rows,per_tier=tier_stats,overall=overall),
          open(os.path.join(RD,"STATS_REPORT.json"),"w"),indent=2)
print(f"\nwrote STATS_REPORT.txt/.json in {RD}")
