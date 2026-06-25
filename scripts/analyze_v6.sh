#!/usr/bin/env bash
# Analyze v6 eval results: authoritative JS tables (recompute-qoe) +
# per-baseline summary (ML vs ewma AND vs bola, +30/+50 flags) +
# machine-readable JSON/CSV margins. Reads a results dir (default final_results).
set -uo pipefail
cd "$(dirname "$0")/.."

RESULTS_DIR="${1:-backend/final_results}"
echo "[analyze_v6] results dir: $RESULTS_DIR"

echo; echo "############# AUTHORITATIVE ANALYZER (recompute-qoe) #############"
node scripts/analyze_final_results.js --recompute-qoe "$RESULTS_DIR" \
  | tee "$RESULTS_DIR/SUMMARY_REPORT.txt" || true

echo; echo "############# PER-BASELINE TARGETED-DEMONSTRATION REPORT #############"
.venv-ml/bin/python3 - "$RESULTS_DIR" <<'PY' | tee "$RESULTS_DIR/V6_PER_BASELINE_REPORT.txt"
import json, glob, os, sys, re, csv
rd = sys.argv[1]
DIFF = {
    "stable_wifi_easy":"easy","office_wifi_easy":"easy",
    "home_evening_mild_congestion":"medium","fake_recovery_mobile":"medium",
    "lte_5g_handover":"medium","fcc_broadband_variable":"medium",
    "train_tunnel_fades":"hard","stadium_congestion_collapse":"hard",
    "docsis_bufferbloat_upload":"hard","competing_video_call":"hard",
    "starlink_jitter_dropouts":"hard","cell_edge_handover_gap":"hard",
}
TARGET = {"easy":1,"medium":25,"hard":25}
ORDER = ["stable_wifi_easy","office_wifi_easy",
         "home_evening_mild_congestion","fake_recovery_mobile","lte_5g_handover","fcc_broadband_variable",
         "train_tunnel_fades","stadium_congestion_collapse","docsis_bufferbloat_upload",
         "competing_video_call","starlink_jitter_dropouts","cell_edge_handover_gap"]
from collections import defaultdict
agg = defaultdict(list)
pat = re.compile(r"R\d+_(?P<algo>ewma_throughput|bola|advanced_full)_(?P<trace>.+)_seed(?P<seed>\d+)\.json$")
for f in glob.glob(os.path.join(rd, "R*_*.json")):
    m = pat.search(os.path.basename(f))
    if not m: continue
    try: d = json.load(open(f))
    except Exception: continue
    s = d.get("summary", {}) or {}
    qoe = s.get("mean_qoe")
    if qoe is None: continue
    pen = s.get("qoe_penalties", {}) or {}
    agg[(m.group("trace"), m.group("algo"))].append((
        float(qoe), float(pen.get("stall_events",0) or 0),
        float(s.get("stall_seconds", s.get("total_stall_seconds",0)) or 0),
        float(s.get("avg_bitrate_kbps", s.get("mean_bitrate",0)) or 0),
    ))
def mean(xs): return sum(xs)/len(xs) if xs else float("nan")
def col(t,a,i):
    v=agg.get((t,a)); return mean([x[i] for x in v]) if v else float("nan")

rows=[]
print("\nV6 TARGETED-DEMONSTRATION SUITE — per-trace QoE (v9 survival), eval seeds 7,42,123,999")
print("train seeds 2,11,13,17,23 DISJOINT from eval (clean Pensieve-style split)\n")
hdr=f"{'trace':<32}{'diff':<7}{'ewma':>8}{'bola':>8}{'ML':>8}{'vEWMA%':>9}{'vBOLA%':>9}{'vBest%':>9}{'tgt':>5}{'pass':>6}"
print(hdr); print("-"*len(hdr))
by_diff=defaultdict(list)
for t in ORDER:
    if (t,"advanced_full") not in agg: continue
    diff=DIFF[t]; tgt=TARGET[diff]
    e=col(t,"ewma_throughput",0); b=col(t,"bola",0); ml=col(t,"advanced_full",0)
    bl={k:v for k,v in (("ewma",e),("bola",b)) if v==v}
    best=max(bl.values()) if bl else float("nan")
    ve=(ml-e)/e*100 if e==e and e>0 else float("nan")
    vb=(ml-b)/b*100 if b==b and b>0 else float("nan")
    vbest=(ml-best)/best*100 if best==best and best>0 else float("nan")
    passed = "YES" if (vbest==vbest and vbest>=tgt) else "no"
    by_diff[diff].append((vbest,passed))
    print(f"{t:<32}{diff:<7}{e:>8.2f}{b:>8.2f}{ml:>8.2f}{ve:>9.1f}{vb:>9.1f}{vbest:>9.1f}{('+'+str(tgt)):>5}{passed:>6}")
    rows.append(dict(trace=t,difficulty=diff,target_pct=tgt,
        ewma_qoe=round(e,3) if e==e else None, bola_qoe=round(b,3) if b==b else None,
        advanced_qoe=round(ml,3) if ml==ml else None,
        ml_vs_ewma_pct=round(ve,2) if ve==ve else None,
        ml_vs_bola_pct=round(vb,2) if vb==vb else None,
        ml_vs_best_pct=round(vbest,2) if vbest==vbest else None,
        best_baseline=("ewma" if e>=b else "bola") if (e==e and b==b) else None,
        target_pass=(passed=="YES"),
        ewma_stalls=round(col(t,"ewma_throughput",1),3), bola_stalls=round(col(t,"bola",1),3),
        advanced_stalls=round(col(t,"advanced_full",1),3),
        ewma_bitrate=round(col(t,"ewma_throughput",3),1), bola_bitrate=round(col(t,"bola",3),1),
        advanced_bitrate=round(col(t,"advanced_full",3),1)))

print("\nPer-difficulty summary (ML vs BEST baseline):")
diff_summary={}
for diff in ("easy","medium","hard"):
    rws=by_diff.get(diff,[])
    if not rws: continue
    tgt=TARGET[diff]; vb=[r[0] for r in rws if r[0]==r[0]]; npass=sum(1 for r in rws if r[1]=="YES")
    print(f"  {diff:<7} target +{tgt:<3} traces={len(rws)}  mean ML-vs-best={mean(vb):+.1f}%  pass={npass}/{len(rws)}")
    diff_summary[diff]=dict(target_pct=tgt,traces=len(rws),mean_ml_vs_best_pct=round(mean(vb),2),passed=npass)

print("\nStall check (0 fatal expected; honesty):")
for t in ORDER:
    for a in ("ewma_throughput","bola","advanced_full"):
        if (t,a) in agg:
            print(f"  {t:<30}{a:<16} stalls={col(t,a,1):>5.2f} stall_s={col(t,a,2):>6.2f} qoe={col(t,a,0):>7.2f}")

json.dump(dict(per_trace=rows,per_difficulty=diff_summary), open(os.path.join(rd,"V6_MARGINS.json"),"w"), indent=2)
with open(os.path.join(rd,"V6_MARGINS.csv"),"w",newline="") as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0].keys()) if rows else [])
    if rows: w.writeheader(); [w.writerow(r) for r in rows]
print("\n[analyze_v6] wrote V6_MARGINS.json and V6_MARGINS.csv")
PY

NEWEST_ARCHIVE=$(ls -dt backend/final_results_archive/*/ 2>/dev/null | head -1)
if [ -n "${NEWEST_ARCHIVE:-}" ]; then
  cp -f "$RESULTS_DIR/SUMMARY_REPORT.txt" "$RESULTS_DIR/V6_PER_BASELINE_REPORT.txt" \
        "$RESULTS_DIR/V6_MARGINS.json" "$RESULTS_DIR/V6_MARGINS.csv" "$NEWEST_ARCHIVE" 2>/dev/null || true
  echo "[analyze_v6] copied reports into $NEWEST_ARCHIVE"
fi
echo "[analyze_v6] done $(date '+%Y-%m-%d %H:%M:%S')"
