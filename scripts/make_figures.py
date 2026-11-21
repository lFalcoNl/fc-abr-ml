#!/usr/bin/env python3
"""Self-contained HTML+SVG figures for the honest ABR report (no matplotlib).
Reads <dir>/HONEST_REPORT.json. Renders:
  Fig 1: mean rebuffering (stall events) per algorithm  -> the headline stability result
  Fig 2: per-trace v9 QoE delta (ML - best telemetry-blind), signed
  Fig 3: metric crossover -- mean ML-vs-best delta vs Pensieve-linear mu (1.0/4.3/8.0)
Usage: python scripts/make_figures.py [dir]
"""
import json, os, sys
RD = sys.argv[1] if len(sys.argv) > 1 else "backend/results_dev_4algo"
D = json.load(open(os.path.join(RD, "HONEST_REPORT.json")))
rows = D["rows"]; seeds = D["seeds"]
ALGOS = [("ewma_throughput","EWMA","#7f7f7f"),("robust_mpc","RobustMPC","#ff7f0e"),
         ("bola_enhanced","BOLA+tel","#2ca02c"),("advanced_full","ML","#1f77b4")]
def mean(key):
    v=[r[key] for r in rows if r.get(key) is not None]; return sum(v)/len(v) if v else 0

def bar_fig(title, vals, colors, ymax, unit):
    W,H,ML,MB,MT=560,260,60,46,40; PW,PH=W-ML-40,H-MT-MB
    s=[f'<svg width="{W}" height="{H}" style="font-family:system-ui;background:#fff">']
    s.append(f'<text x="{W/2}" y="22" font-size="14" font-weight="bold" text-anchor="middle">{title}</text>')
    n=len(vals); bw=PW/n*0.6
    for i,(lbl,v,c) in enumerate(vals):
        x=ML+PW*(i+0.5)/n-bw/2; h=PH*min(v,ymax)/ymax; y=MT+PH-h
        s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{bw:.0f}" height="{h:.0f}" fill="{c}"/>')
        s.append(f'<text x="{x+bw/2:.0f}" y="{y-5:.0f}" font-size="12" font-weight="bold" text-anchor="middle" fill="{c}">{v:.1f}</text>')
        s.append(f'<text x="{x+bw/2:.0f}" y="{MT+PH+16:.0f}" font-size="11" text-anchor="middle">{lbl}</text>')
    s.append(f'<line x1="{ML}" y1="{MT+PH}" x2="{ML+PW}" y2="{MT+PH}" stroke="#333"/>')
    s.append(f'<text x="14" y="{MT+PH/2}" font-size="11" fill="#666" transform="rotate(-90 14 {MT+PH/2})" text-anchor="middle">{unit}</text>')
    s.append('</svg>'); return ''.join(s)

# Fig 1: mean stalls per algo
stalls=[(lbl, mean(f"{a}_stalls"), c) for a,lbl,c in ALGOS]
smax=max(v for _,v,_ in stalls)*1.2
fig1=bar_fig(f"Mean rebuffering events per trace (lower=better) — held-out seeds {seeds}", stalls, None, smax, "stall events")

# Fig 2: per-trace v9 delta (ML - best blind)
def best_blind(r,key): return max(r.get(f"ewma_throughput_{key}",0), r.get(f"robust_mpc_{key}",0))
W,H,ML2,MB2,MT2=900,320,210,70,40; PW,PH=W-ML2-30,H-MT2-MB2
deltas=[(r["trace"], r.get("advanced_full_v9",0)-best_blind(r,"v9")) for r in rows]
amax=max(abs(d) for _,d in deltas) or 1
s2=[f'<svg width="{W}" height="{H}" style="font-family:system-ui;background:#fff">']
s2.append(f'<text x="{W/2}" y="22" font-size="14" font-weight="bold" text-anchor="middle">Per-trace QoE delta: ML − best telemetry-blind classic (v9 rebuffer-weighted)</text>')
zx=ML2+PW/2
for i,(t,d) in enumerate(deltas):
    y=MT2+PH*(i+0.5)/len(deltas); w=PW/2*min(abs(d),amax)/amax
    col="#1f77b4" if d>=0 else "#d62728"; x=zx if d>=0 else zx-w
    s2.append(f'<rect x="{x:.0f}" y="{y-8:.0f}" width="{w:.0f}" height="16" fill="{col}"/>')
    s2.append(f'<text x="{ML2-6}" y="{y+4:.0f}" font-size="10" text-anchor="end">{t}</text>')
    s2.append(f'<text x="{(zx+w+4) if d>=0 else (zx-w-4):.0f}" y="{y+4:.0f}" font-size="10" fill="{col}" text-anchor="{"start" if d>=0 else "end"}">{d:+.1f}</text>')
s2.append(f'<line x1="{zx}" y1="{MT2}" x2="{zx}" y2="{MT2+PH}" stroke="#333"/>')
s2.append(f'<text x="{zx}" y="{MT2+PH+18}" font-size="10" fill="#666" text-anchor="middle">0 (← ML worse | ML better →)</text>')
s2.append('</svg>'); fig2=''.join(s2)

# Fig 3: metric crossover (mean ML-vs-best delta vs mu)
mus=[("lin1.0","μ=1.0"),("lin4.3","μ=4.3 (std)"),("lin8.0","μ=8.0")]
pts=[(lbl, sum(r.get(f"advanced_full_{k}",0)-best_blind(r,k) for r in rows)/len(rows)) for k,lbl in mus]
W3,H3,ML3,MB3,MT3=560,260,60,46,40; PW3,PH3=W3-ML3-30,H3-MT3-MB3
vmin=min(p for _,p in pts+[("",0)]); vmax=max(p for _,p in pts+[("",0)]); rng=(vmax-vmin) or 1
def y3(v): return MT3+PH3-(v-vmin)/rng*PH3
s3=[f'<svg width="{W3}" height="{H3}" style="font-family:system-ui;background:#fff">']
s3.append(f'<text x="{W3/2}" y="22" font-size="13" font-weight="bold" text-anchor="middle">Metric crossover: mean ML−best delta vs rebuffer weight μ</text>')
s3.append(f'<line x1="{ML3}" y1="{y3(0):.0f}" x2="{ML3+PW3}" y2="{y3(0):.0f}" stroke="#bbb" stroke-dasharray="4"/>')
path=[]
for i,(lbl,v) in enumerate(pts):
    x=ML3+PW3*(i+0.5)/len(pts); y=y3(v); path.append(f"{x:.0f},{y:.0f}")
    col="#1f77b4" if v>=0 else "#d62728"
    s3.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="{col}"/>')
    s3.append(f'<text x="{x:.0f}" y="{y-8:.0f}" font-size="10" text-anchor="middle" fill="{col}">{v:+.2f}</text>')
    s3.append(f'<text x="{x:.0f}" y="{MT3+PH3+16:.0f}" font-size="10" text-anchor="middle">{lbl}</text>')
s3.append(f'<polyline points="{" ".join(path)}" fill="none" stroke="#888" stroke-width="1.5"/>')
s3.append(f'<text x="14" y="{MT3+PH3/2}" font-size="10" fill="#666" transform="rotate(-90 14 {MT3+PH3/2})" text-anchor="middle">QoE delta (Mbps/chunk)</text>')
s3.append('</svg>'); fig3=''.join(s3)

out=os.path.join(RD,"FIGURES.html")
open(out,"w").write(
 f'<!doctype html><meta charset=utf-8><title>ABR figures</title>'
 f'<body style="max-width:980px;margin:24px auto;font-family:system-ui;color:#222">'
 f'<h1 style="font-size:18px">Honest ABR result — figures (held-out seeds {seeds})</h1>'
 f'<div>{fig1}</div><p style="color:#555;font-size:13px">ML reduces rebuffering vs every baseline — the metric-independent headline.</p>'
 f'<div>{fig2}</div><p style="color:#555;font-size:13px">ML wins big on hard adversarial traces under rebuffer-weighted QoE; trades off on some medium traces.</p>'
 f'<div>{fig3}</div><p style="color:#555;font-size:13px">The net QoE advantage rises with the rebuffering penalty μ — ML is the stability-optimal choice for rebuffer-sensitive delivery.</p>'
 f'</body>')
print(f"wrote {out}")
