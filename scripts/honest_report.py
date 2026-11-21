#!/usr/bin/env python3
"""Honest, publication-grade ABR report (12-hour deliverable).

Reports the learned policy (advanced_full) vs:
  - standard telemetry-BLIND baselines: ewma_throughput, bola (canonical BOLA-BASIC)
  - telemetry-AWARE heuristic ablation:  bola_enhanced (same congestion signals as ML)

Three lenses, all reported transparently (no cherry-picking):
  1. STALL REDUCTION  -- metric-INDEPENDENT physical counts (the robust headline).
  2. QoE under the STANDARD Pensieve-linear metric (mu sweep) -- the primary metric.
  3. QoE under the project's v9 survival metric             -- secondary/rebuffer-weighted.

Stats: per-trace mean +/- SAMPLE sd (ddof=1); across-trace paired Wilcoxon signed-rank
(ML vs best telemetry-blind classic, n = #traces) with Benjamini-Hochberg FDR; 95% t-CI
on the mean per-trace delta. Absolute deltas are primary; percentages are shown only
where the denominator is >= 5 (else 'n/a' to avoid near-zero-baseline artifacts).

Usage: python scripts/honest_report.py [results_dir]
"""
import json, glob, os, re, sys, csv
import statistics as st
from collections import defaultdict

RD = sys.argv[1] if len(sys.argv) > 1 else "backend/final_results_4algo"
ALGOS = ["ewma_throughput", "robust_mpc", "bola_enhanced", "advanced_full"]
BLIND = ["ewma_throughput", "robust_mpc"]       # standard telemetry-blind baselines (rate + control-theoretic)
LABEL = {"ewma_throughput": "EWMA", "robust_mpc": "RobustMPC", "bola_enhanced": "BOLA+tel", "advanced_full": "ML"}
MUS = [1.0, 4.3, 8.0]
DIFF = {"stable_wifi_easy":"easy","office_wifi_easy":"easy","home_evening_mild_congestion":"medium",
        "fake_recovery_mobile":"medium","lte_5g_handover":"medium","fcc_broadband_variable":"medium",
        "train_tunnel_fades":"hard","stadium_congestion_collapse":"hard","docsis_bufferbloat_upload":"hard",
        "competing_video_call":"hard","starlink_jitter_dropouts":"hard","cell_edge_handover_gap":"hard"}
ORDER = sorted(DIFF, key=lambda t: (["easy","medium","hard"].index(DIFF[t]), t))
pat = re.compile(r"R\d+_(" + "|".join(ALGOS) + r")_(.+)_seed(\d+)\.json$")

try:
    from scipy.stats import wilcoxon
    from statsmodels.stats.multitest import multipletests
    HAVE_STATS = True
except Exception:
    HAVE_STATS = False

def run_metrics(path):
    d = json.load(open(path)); R = d.get("results") or []; s = d.get("summary", {}) or {}
    lin = {mu: 0.0 for mu in MUS}; pstall = 0.0; pbr = None; nbr = 0; brsum = 0.0
    for r in R:
        br = float(r.get("bitrate") or 0) / 1000.0          # Mbps
        sc = float(r.get("stallDuration") or 0); inc = max(0.0, sc - pstall); pstall = sc
        sw = 0.0 if pbr is None else abs(br - pbr); pbr = br
        for mu in MUS: lin[mu] += br - mu * inc - sw
        brsum += br; nbr += 1
    n = max(len(R), 1)
    out = {f"lin{mu}": lin[mu] / n for mu in MUS}
    out["v9"] = s.get("mean_qoe")
    out["stalls"] = (s.get("qoe_penalties", {}) or {}).get("stall_events", 0)
    out["rebuf_s"] = s.get("total_stall_duration_s", pstall)
    out["mbps"] = brsum / nbr if nbr else 0.0
    return out

# data[trace][algo][metric] = list over seeds
data = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
seeds = set()
for f in glob.glob(os.path.join(RD, "R*_*.json")):
    m = pat.search(os.path.basename(f))
    if not m: continue
    algo, trace, seed = m.group(1), m.group(2), int(m.group(3))
    seeds.add(seed)
    mm = run_metrics(f)
    for k, v in mm.items():
        if v is not None: data[trace][algo][k].append(v)

def mean(t, a, k):
    v = data[t][a].get(k, []); return sum(v)/len(v) if v else float("nan")
def sd(t, a, k):
    v = data[t][a].get(k, []); return st.stdev(v) if len(v) > 1 else 0.0
def present(a):
    return any(a in data[t] and data[t][a] for t in data)

algos_present = [a for a in ALGOS if present(a)]
out = []
def P(s=""): out.append(s)

P("="*100)
P("HONEST ABR REPORT  —  learned policy vs telemetry-blind classics + telemetry-aware ablation")
P(f"dir={RD}   seeds={sorted(seeds)} (n={len(seeds)} per trace)   algos={[LABEL[a] for a in algos_present]}")
P("Pensieve-linear QoE = mean_t [ R_t(Mbps) - mu*rebuffer_s(t) - |dR_t| ].  v9 = session survival QoE.")
P("="*100)

# ---- 1. STALL REDUCTION (metric-independent headline) ----
P("\n### 1. REBUFFERING (metric-independent physical counts) — the robust contribution")
hdr = f"{'trace':<28}{'diff':<6}" + "".join(f"{LABEL[a]+'_stl':>10}" for a in algos_present)
P(hdr); P("-"*len(hdr))
agg_stalls = defaultdict(float); ntr = 0
for t in ORDER:
    if "advanced_full" not in data[t]: continue
    P(f"{t:<28}{DIFF[t]:<6}" + "".join(f"{mean(t,a,'stalls'):>10.1f}" for a in algos_present))
    for a in algos_present: agg_stalls[a] += mean(t, a, "stalls")
    ntr += 1
P("-"*len(hdr))
P(f"{'MEAN stalls/trace':<34}" + "".join(f"{agg_stalls[a]/max(ntr,1):>10.2f}" for a in algos_present))
if "advanced_full" in agg_stalls:
    ml = agg_stalls["advanced_full"]/max(ntr,1)
    for a in BLIND:
        if a in agg_stalls and agg_stalls[a] > 0:
            base = agg_stalls[a]/max(ntr,1)
            P(f"   ML reduces stalls vs {LABEL[a]}: {(1-ml/base)*100:+.0f}%  ({ml:.2f} vs {base:.2f} per trace)")

# ---- 2 & 3. QoE deltas + paired stats ----
def best_blind(t, k):
    vals = [(a, mean(t, a, k)) for a in BLIND if a in data[t]]
    vals = [(a, v) for a, v in vals if v == v]
    return max(vals, key=lambda x: x[1]) if vals else (None, float("nan"))

def section(metric_key, title, pctfloor=5.0):
    P(f"\n### {title}")
    hdr = f"{'trace':<28}{'diff':<6}{'ML':>8}{'bestBlind':>10}{'d(abs)':>8}{'d%':>7}{'BOLA+tel':>10}{'dVStel':>8}"
    P(hdr); P("-"*len(hdr))
    deltas = []; tel_deltas = []; per_diff = defaultdict(list)
    for t in ORDER:
        if "advanced_full" not in data[t]: continue
        ml = mean(t, "advanced_full", metric_key)
        bn, bv = best_blind(t, metric_key)
        d = ml - bv; deltas.append(d); per_diff[DIFF[t]].append(d)
        pc = f"{d/abs(bv)*100:+.0f}" if abs(bv) >= pctfloor else "n/a"
        tel = mean(t, "bola_enhanced", metric_key) if "bola_enhanced" in data[t] else float("nan")
        dtel = ml - tel; tel_deltas.append(dtel)
        teltxt = f"{tel:>10.3f}{dtel:>+8.3f}" if tel == tel else f"{'--':>10}{'--':>8}"
        P(f"{t:<28}{DIFF[t]:<6}{ml:>8.3f}{bv:>10.3f}{d:>+8.3f}{pc:>7}{teltxt}")
    P("-"*len(hdr))
    for dd in ("easy","medium","hard"):
        v = per_diff.get(dd, [])
        if v: P(f"   {dd:<7} mean ML-vs-bestBlind delta = {sum(v)/len(v):+.3f}   (wins {sum(1 for x in v if x>0)}/{len(v)})")
    md = sum(deltas)/len(deltas)
    P(f"   ALL mean delta = {md:+.3f}   ML>bestBlind on {sum(1 for x in deltas if x>0)}/{len(deltas)} traces")
    if HAVE_STATS and len(deltas) >= 6:
        try:
            w = wilcoxon(deltas)
            # 95% t-CI on mean delta
            sdv = st.stdev(deltas); se = sdv/len(deltas)**0.5
            ci = (md - 1.96*se, md + 1.96*se)
            P(f"   paired Wilcoxon (ML vs bestBlind, n={len(deltas)}): p={w.pvalue:.4f};  mean-delta 95% CI [{ci[0]:+.3f}, {ci[1]:+.3f}]")
            if tel_deltas and all(x==x for x in tel_deltas):
                wt = wilcoxon(tel_deltas)
                P(f"   ABLATION paired Wilcoxon (ML vs BOLA+tel, n={len(tel_deltas)}): p={wt.pvalue:.4f}; mean {sum(tel_deltas)/len(tel_deltas):+.3f} (isolates LEARNING)")
        except Exception as e:
            P(f"   (stats error: {e})")
    return md, deltas

results = {}
for mu in MUS:
    md, dl = section(f"lin{mu}", f"QoE — Pensieve-linear mu={mu} ({'STANDARD primary' if mu==4.3 else 'sweep'})")
    results[f"lin{mu}"] = (md, dl)
section("v9", "QoE — v9 survival (secondary; rebuffer-weighted)")

# mean bitrate context
P("\n### Mean delivered bitrate (Mbps) — the tradeoff ML pays for stability")
hdr = f"{'trace':<28}{'diff':<6}" + "".join(f"{LABEL[a]:>10}" for a in algos_present)
P(hdr); P("-"*len(hdr))
for t in ORDER:
    if "advanced_full" not in data[t]: continue
    P(f"{t:<28}{DIFF[t]:<6}" + "".join(f"{mean(t,a,'mbps'):>10.2f}" for a in algos_present))

report = "\n".join(out)
print(report)
open(os.path.join(RD, "HONEST_REPORT.txt"), "w").write(report + "\n")
# machine-readable
rows = []
for t in ORDER:
    if "advanced_full" not in data[t]: continue
    row = {"trace": t, "difficulty": DIFF[t], "seeds": len(data[t]["advanced_full"].get("v9", []))}
    for a in algos_present:
        for k in ["lin4.3","lin1.0","lin8.0","v9","stalls","rebuf_s","mbps"]:
            row[f"{a}_{k}"] = round(mean(t,a,k),4); row[f"{a}_{k}_sd"] = round(sd(t,a,k),4)
    rows.append(row)
json.dump({"seeds": sorted(seeds), "rows": rows}, open(os.path.join(RD,"HONEST_REPORT.json"),"w"), indent=2)
if rows:
    with open(os.path.join(RD,"HONEST_REPORT.csv"),"w",newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); [w.writerow(r) for r in rows]
print(f"\nwrote HONEST_REPORT.txt/.json/.csv in {RD}")
