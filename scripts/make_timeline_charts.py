#!/usr/bin/env python3
"""Self-contained HTML+SVG timeline charts: delivered bitrate over time for
EWMA / BOLA / advanced, with offered bandwidth and stall shading. No deps."""
import json, glob, os, re, sys, html

RESULTS = sys.argv[1] if len(sys.argv) > 1 else "backend/final_results"
SEED    = sys.argv[2] if len(sys.argv) > 2 else "5"
OUT     = sys.argv[3] if len(sys.argv) > 3 else "backend/charts_v6/timeline_charts.html"

ALGOS = [("advanced_full","ML (advanced)","#1f77b4",3.0),
         ("robust_mpc","RobustMPC","#ff7f0e",1.6),
         ("ewma_throughput","EWMA","#d62728",1.6)]
LADDER = [707,1390,3937,7435]
# order: cliffs first (big wins), then medium, then boundary, then easy
ORDER = ["stadium_congestion_collapse","train_tunnel_fades","cell_edge_handover_gap",
         "competing_video_call","docsis_bufferbloat_upload","home_evening_mild_congestion",
         "fake_recovery_mobile","lte_5g_handover","starlink_jitter_dropouts",
         "fcc_broadband_variable","stable_wifi_easy","office_wifi_easy"]
DIFF = {"stable_wifi_easy":"easy","office_wifi_easy":"easy","home_evening_mild_congestion":"medium",
        "fake_recovery_mobile":"medium","lte_5g_handover":"medium","fcc_broadband_variable":"medium",
        "train_tunnel_fades":"hard","stadium_congestion_collapse":"hard","docsis_bufferbloat_upload":"hard",
        "competing_video_call":"hard","starlink_jitter_dropouts":"hard","cell_edge_handover_gap":"hard"}

def load(trace, algo):
    f = glob.glob(os.path.join(RESULTS, f"R*_{algo}_{trace}_seed{SEED}.json"))
    if not f: return None
    d = json.load(open(f[0])); R = d.get("results") or []
    s = d.get("summary") or {}
    series=[]; stalls=[]
    prev=0.0
    for r in R:
        t = r.get("sample_time_s", r.get("sample_index", 0))
        br = r.get("bitrate") or 0
        sd = float(r.get("stallDuration",0) or 0)
        series.append((float(t), float(br)))
        stalls.append(sd > prev + 1e-9); prev = max(prev, sd)
    bw = [(float(r.get("sample_time_s", r.get("sample_index",0))), float(r.get("traceBw") or 0)) for r in R]
    return dict(series=series, stalls=stalls, bw=bw,
                qoe=s.get("mean_qoe"), st=(s.get("qoe_penalties",{}) or {}).get("stall_events"))

# geometry
W,H = 940,300; ML,MR,MT,MB = 58,150,46,38
PW,PH = W-ML-MR, H-MT-MB
XMAX=120.0; YMAX=8200.0
def xm(t): return ML + (min(t,XMAX)/XMAX)*PW
def ym(v): return MT + PH - (min(v,YMAX)/YMAX)*PH

def steppath(series):
    if not series: return ""
    pts=[];
    for i,(t,v) in enumerate(series):
        x,y=xm(t),ym(v)
        if i==0: pts.append(f"M{x:.1f},{y:.1f}")
        else:
            px=xm(series[i-1][0])
            pts.append(f"L{x:.1f},{ym(series[i-1][1]):.1f} L{x:.1f},{y:.1f}")
    return " ".join(pts)

def bwarea(bw):
    if not bw: return ""
    p=[f"M{xm(bw[0][0]):.1f},{ym(0):.1f}"]
    for t,v in bw: p.append(f"L{xm(t):.1f},{ym(v):.1f}")
    p.append(f"L{xm(bw[-1][0]):.1f},{ym(0):.1f} Z")
    return " ".join(p)

def chart(trace):
    data={a:load(trace,a) for a,_,_,_ in ALGOS}
    if not all(data.values()): return ""
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="font-family:system-ui,Arial;background:#fff">']
    # bandwidth area (from advanced's traceBw)
    s.append(f'<path d="{bwarea(data["advanced_full"]["bw"])}" fill="#e9eef3" stroke="#cfd8e3" stroke-width="0.8"/>')
    # ladder gridlines
    for b in LADDER:
        y=ym(b); s.append(f'<line x1="{ML}" y1="{y:.1f}" x2="{ML+PW}" y2="{y:.1f}" stroke="#eee" stroke-width="1"/>')
        s.append(f'<text x="{ML-6}" y="{y+3:.1f}" font-size="10" fill="#999" text-anchor="end">{b}</text>')
    # axes
    s.append(f'<line x1="{ML}" y1="{MT}" x2="{ML}" y2="{MT+PH}" stroke="#333"/>')
    s.append(f'<line x1="{ML}" y1="{MT+PH}" x2="{ML+PW}" y2="{MT+PH}" stroke="#333"/>')
    for tt in (0,30,60,90,120):
        x=xm(tt); s.append(f'<line x1="{x:.1f}" y1="{MT+PH}" x2="{x:.1f}" y2="{MT+PH+4}" stroke="#333"/>')
        s.append(f'<text x="{x:.1f}" y="{MT+PH+16}" font-size="10" fill="#666" text-anchor="middle">{tt}s</text>')
    s.append(f'<text x="14" y="{MT+PH/2}" font-size="11" fill="#444" transform="rotate(-90 14 {MT+PH/2})" text-anchor="middle">delivered kbps</text>')
    # stall strips (one row per algo at bottom inside plot)
    rowh=5
    for i,(a,name,col,_) in enumerate(ALGOS):
        yb=MT+PH-2-(i+1)*rowh
        for j,bad in enumerate(data[a]["stalls"]):
            if bad:
                x=xm(data[a]["series"][j][0])
                s.append(f'<rect x="{x:.1f}" y="{yb:.1f}" width="{PW/120:.1f}" height="{rowh-1}" fill="{col}" opacity="0.55"/>')
    # bitrate step lines
    for a,name,col,wid in ALGOS:
        s.append(f'<path d="{steppath(data[a]["series"])}" fill="none" stroke="{col}" stroke-width="{wid}" opacity="0.9"/>')
    # legend (right)
    lx=ML+PW+14; ly=MT+6
    s.append(f'<text x="{lx}" y="{ly}" font-size="11" font-weight="bold" fill="#333">QoE (v9)</text>')
    for k,(a,name,col,_) in enumerate(ALGOS):
        yy=ly+20+k*34
        s.append(f'<rect x="{lx}" y="{yy-9}" width="14" height="4" fill="{col}"/>')
        q=data[a]["qoe"]; st=data[a]["st"]
        s.append(f'<text x="{lx+20}" y="{yy-4}" font-size="11" fill="#333">{name}</text>')
        s.append(f'<text x="{lx+20}" y="{yy+9}" font-size="10" fill="#666">QoE {q:.1f} · {int(st)} stalls</text>')
    yb=ly+20+3*34+8
    s.append(f'<rect x="{lx}" y="{yb}" width="14" height="8" fill="#e9eef3" stroke="#cfd8e3"/>')
    s.append(f'<text x="{lx+20}" y="{yb+8}" font-size="10" fill="#888">offered bw</text>')
    s.append(f'<text x="{lx}" y="{yb+26}" font-size="9" fill="#bbb">stall ticks ▌ at bottom</text>')
    s.append('</svg>')
    adv=data["advanced_full"]["qoe"]; best=max(data["ewma_throughput"]["qoe"],data["robust_mpc"]["qoe"])
    marg=(adv-best)/best*100 if best>0 else float('nan')
    title=f'{trace}  [{DIFF[trace]}]  —  ML {adv:.1f} vs best-classic {best:.1f}  ({marg:+.1f}%)'
    return f'<h2 style="font-family:system-ui;margin:26px 0 4px;font-size:15px">{html.escape(title)}</h2>'+''.join(s)

avail=[t for t in ORDER if all(glob.glob(os.path.join(RESULTS,f"R*_{a}_{t}_seed{SEED}.json")) for a,_,_,_ in ALGOS)]
os.makedirs(os.path.dirname(OUT), exist_ok=True)
body="".join(chart(t) for t in avail)
open(OUT,"w").write(
 f'<!doctype html><meta charset=utf-8><title>ABR timeline charts (seed {SEED})</title>'
 f'<body style="max-width:1100px;margin:24px auto;font-family:system-ui;color:#222">'
 f'<h1 style="font-size:19px">ABR delivered-bitrate timelines — frozen learned policy vs EWMA vs canonical BOLA</h1>'
 f'<p style="color:#555;font-size:13px">Held-out seed {SEED} (never seen in training or policy tuning). '
 f'Lines = delivered rendition; shaded grey = offered bandwidth (clipped at 8.2 Mbps); '
 f'coloured ticks at the bottom = rebuffering for that algorithm. Ladder: 707/1390/3937/7435 kbps.</p>'
 f'{body}</body>')
print(f"wrote {OUT} with {len(avail)} scenarios: {avail}")
