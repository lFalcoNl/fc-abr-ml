#!/usr/bin/env python3
"""
FC-ABR browser-calibration analyzer.

Reads fcabr result JSONs + their .fcabr_dec.json per-chunk decision-log sidecars
(emitted by calib/stack/researchRunner.js) and measures the BROWSER UNDERSHOOT of
the certificate's LCB and the realized buffer floor, then reports the calibration
levers (kappa via empirical throughput coverage; B_floor via the realized timing
penalty / buffer under-run).

Pairing: decision k selected a rung and fetched a chunk of `chosen_size_bits`; the
throughput that chunk ACTUALLY realized is observed at decision k+1 as
`tp_meas_mbps`. So decision k's LCB (bw_lcb_raw_mbps) is a 1-delta lower-bound
PREDICTION of tp_meas_mbps[k+1]. Coverage = P(tp_real >= LCB); should be >= 1-delta.

Realized download time (certificate's own model): dl_real = size/tp_real + rtt_real.
Certified dl (kappa=1): dl_cert = size/LCB + rtt_ub. timing_penalty = dl_real - dl_cert.
Realized buffer slack after the download = buffer_before - dl_real (<0 => under-ran).

Usage:
  python3 analyze_calib.py <dir_or_glob> [--delta 0.20] [--json out.json]
"""
import sys, os, json, glob, argparse, statistics as st

def q(xs, p):
    if not xs: return float("nan")
    ys = sorted(xs); n = len(ys)
    if n == 1: return ys[0]
    idx = p*(n-1); lo = int(idx); frac = idx-lo
    return ys[lo] if lo+1 >= n else ys[lo]*(1-frac)+ys[lo+1]*frac

def load_cells(paths):
    cells = []
    for dec_path in paths:
        try:
            dec = json.load(open(dec_path))
        except Exception as e:
            print(f"  skip {dec_path}: {e}", file=sys.stderr); continue
        res_path = dec_path.replace(".fcabr_dec.json", ".json")
        summ = {}
        if os.path.exists(res_path):
            try: summ = json.load(open(res_path)).get("summary", {})
            except Exception: summ = {}
        cells.append((dec_path, dec, summ))
    return cells

def analyze(cells, delta):
    per_cell = []
    all_ratio=[]; all_gap=[]; all_cov=[]; all_pen=[]; all_slack=[]
    bind_ratio=[]  # ratios on binding (low-buffer) decisions
    for dec_path, dec, summ in cells:
        D = dec.get("decisions", [])
        prof = dec.get("profile"); seed = dec.get("seed")
        ratios=[]; gaps=[]; covs=[]; pens=[]; slacks=[]; under=0; paired=0
        for k in range(len(D)-1):
            a=D[k]; b=D[k+1]
            lcb=a.get("bw_lcb_raw_mbps")
            if lcb is None or lcb<=0: continue           # cold start (rung 0)
            tp=b.get("tp_meas_mbps")
            if tp is None or tp<=0: continue
            paired+=1
            ratio=tp/lcb; gap=tp-lcb
            ratios.append(ratio); gaps.append(gap); covs.append(1.0 if tp>=lcb else 0.0)
            all_ratio.append(ratio); all_gap.append(gap); all_cov.append(covs[-1])
            # realized vs certified download time (certificate model terms)
            size=a.get("chosen_size_bits"); buf=a.get("buffer_before")
            rtt_next=(b.get("rtt_meas_ms") or 0)/1000.0
            rtt_ub=a.get("rtt_ub_s") or 0.0
            if size and size>0:
                dl_real=size/(tp*1e6)+rtt_next
                dl_cert=size/(lcb*1e6)+rtt_ub
                pen=dl_real-dl_cert; pens.append(pen); all_pen.append(pen)
                if buf is not None:
                    slack=buf-dl_real; slacks.append(slack); all_slack.append(slack)
                    if slack<0: under+=1
            if buf is not None and buf<6.0:              # binding, low-buffer decisions
                bind_ratio.append(ratio)
        row=dict(profile=prof, seed=seed, n_dec=len(D), paired=paired,
                 coverage=(sum(covs)/len(covs) if covs else float('nan')),
                 ratio_p_delta=q(ratios,delta), ratio_med=q(ratios,0.5),
                 gap_med=q(gaps,0.5), gap_p_delta=q(gaps,delta),
                 pen_med=q(pens,0.5), pen_p90=q(pens,0.9), pen_max=(max(pens) if pens else float('nan')),
                 slack_min=(min(slacks) if slacks else float('nan')),
                 underran=under,
                 stall_s=summ.get("total_stall_duration_s"),
                 stall_ev=summ.get("total_stalls"),
                 min_buf=None, mean_buf=summ.get("mean_buffer"),
                 pct_buf_lt2=summ.get("percent_time_buffer_below_2s"),
                 knobs=dec.get("knobs"))
        per_cell.append(row)
    agg=dict(
        n_cells=len(per_cell),
        total_paired=len(all_ratio),
        coverage_at_kappa1=(sum(all_cov)/len(all_cov) if all_cov else float('nan')),
        target_coverage=1-delta,
        ratio_p_delta=q(all_ratio,delta),         # <- kappa (coverage method)
        ratio_p10=q(all_ratio,0.10), ratio_p05=q(all_ratio,0.05),
        ratio_med=q(all_ratio,0.5), ratio_p25=q(all_ratio,0.25),
        gap_med_mbps=q(all_gap,0.5), gap_p_delta_mbps=q(all_gap,delta),
        pen_med_s=q(all_pen,0.5), pen_p90_s=q(all_pen,0.9), pen_p99_s=q(all_pen,0.99),
        slack_min_s=(min(all_slack) if all_slack else float('nan')),
        slack_p05_s=q(all_slack,0.05), slack_p01_s=q(all_slack,0.01),
        bind_coverage_ratio_p_delta=q(bind_ratio,delta) if bind_ratio else float('nan'),
        n_binding=len(bind_ratio),
    )
    # kappa recommendation = delta-quantile of realized/LCB ratio, clamped to (0,1]
    kappa=agg["ratio_p_delta"]
    agg["kappa_recommended"]=min(1.0, max(0.05, kappa)) if kappa==kappa else float('nan')
    return per_cell, agg

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--delta", type=float, default=0.20)
    ap.add_argument("--json", default=None)
    a=ap.parse_args()
    if os.path.isdir(a.path):
        paths=sorted(glob.glob(os.path.join(a.path,"*.fcabr_dec.json")))
    else:
        paths=sorted(glob.glob(a.path))
    if not paths:
        print("no .fcabr_dec.json found at",a.path,file=sys.stderr); sys.exit(1)
    cells=load_cells(paths)
    per_cell,agg=analyze(cells,a.delta)
    print(f"=== FC-ABR browser calibration analysis (delta={a.delta}, target cov={1-a.delta:.2f}) ===")
    print(f"{'profile':30s} {'seed':>4s} {'pair':>4s} {'cov':>5s} {'ratioQd':>7s} {'ratioMed':>8s} {'penMed_s':>8s} {'pen90_s':>7s} {'slkMin':>6s} {'undr':>4s} {'stall_s':>7s}")
    for r in per_cell:
        print(f"{str(r['profile'])[:30]:30s} {str(r['seed']):>4s} {r['paired']:>4d} {r['coverage']:>5.2f} "
              f"{r['ratio_p_delta']:>7.3f} {r['ratio_med']:>8.3f} {r['pen_med']:>8.3f} {r['pen_p90']:>7.3f} "
              f"{r['slack_min']:>6.2f} {r['underran']:>4d} {str(round(r['stall_s'],2) if r['stall_s'] is not None else '?'):>7s}")
    print("\n=== AGGREGATE (training cliffs) ===")
    for k,v in agg.items():
        if isinstance(v,float): print(f"  {k:32s} {v:.4f}")
        else: print(f"  {k:32s} {v}")
    print(f"\n  >>> kappa (deflate LCB to restore {1-a.delta:.0%} coverage): {agg['kappa_recommended']:.3f}")
    print(f"  >>> LCB coverage at kappa=1 (browser): {agg['coverage_at_kappa1']:.3f}  (sim target {1-a.delta:.2f})")
    print(f"  >>> median realized download-time penalty vs certified: {agg['pen_med_s']:.3f}s  (p90 {agg['pen_p90_s']:.3f}s)")
    print(f"  >>> worst realized buffer slack (min over cliffs): {agg['slack_min_s']:.2f}s  (p05 {agg['slack_p05_s']:.2f}s)")
    if a.json:
        json.dump(dict(delta=a.delta, aggregate=agg, per_cell=per_cell), open(a.json,"w"), indent=2)
        print("\nwrote",a.json)

if __name__=="__main__":
    main()
