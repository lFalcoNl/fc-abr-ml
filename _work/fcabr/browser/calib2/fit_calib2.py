#!/usr/bin/env python3
"""
BUFFER-AWARE FC-ABR calibration fitter (offline certificate replay + param grid).

Same open-loop replay as calib/fit_calib.py, but the certificate's kappa and buffer
floor are made BUFFER-AWARE per tick:

    rSus       = highest rung the RAW (precursor-aware) LCB can deliver in <= 1 seg
                 (dl(r)=size(r)/LCB_raw + rtt <= SEG), interpolated -> [0, A-1]
    fLink      = clamp01( (rHi - rSus)/(rHi - rLo) )      # precursor / cliff term
    fBuf       = clamp01( (bHi - B)/(bHi - bLo) )         # narrow near-empty term
    f          = max(fLink, fBuf)                          # 1 at cold start (LCB None)
    kappa_eff  = 1 - (1 - kappaMin)*f
    bfloor_eff = bfloorMax * f

f is driven by the REPLAY's running buffer B (not the logged buffer) and the logged
RAW LCB, so it tracks the certificate the buffer-aware policy would actually run.

SELF-CHECK: at (kappaMin=1, bfloorMax=0) f is irrelevant -> must reproduce the sim
certificate's Round-A stalls (same as calib). The grid then reports predicted cliff
stall EVENTS (the reliable signal; the replay UNDERESTIMATES duration ~<=10x) over
the (rLo, rHi) link-band, at the fixed proven full-safety end (kappaMin, bfloorMax).

Usage: python3 fit_calib2.py <roundA_dir> <bundle.json> [--kmin 0.85] [--bfmax 5]
                             [--blo 1] [--bhi 3] [--json out.json]
Held-out: <roundA_dir> must be TRAINING seeds {7,42,123,999} only.
"""
import sys, os, json, glob, argparse

def load_bundle(p):
    b=json.load(open(p)); return b["size_bits"], int(b["n_chunks"]), b["meta"]

def clamp01(x): return 0.0 if x<0 else (1.0 if x>1 else x)

def sustainable_rung(sizes_now, lcb_bps, rtt):
    """Continuous highest rung with dl(r)=size/lcb+rtt <= SEG. lcb_bps<=0/None -> 0."""
    if lcb_bps is None or lcb_bps<=0: return 0.0
    A=len(sizes_now)
    def dl(r): return sizes_now[r]/lcb_bps + rtt
    r0=-1
    for r in range(A):
        if dl(r)<=SEG_G: r0=r
        else: break
    if r0<0: return 0.0
    if r0>=A-1: return float(A-1)
    dl0,dl1=dl(r0),dl(r0+1)
    frac=clamp01((SEG_G-dl0)/(dl1-dl0)) if dl1>dl0 else 0.0
    return r0+frac

def replay(dec, SIZE, NCH, SEG, BMAX, kmin, bfmax, rlo, rhi, blo, bhi, maxup=7):
    """Buffer-aware replay. Returns (stall_s, n_events, chosen_rungs, f_trace)."""
    A=len(SIZE); D=dec
    if not D: return 0.0,0,[],[]
    B=float(D[0].get("buffer_before") or 0.0)
    stall=0.0; ev=0; rungs=[]; ftr=[]; last=0; eps=1e-9
    for k in range(len(D)):
        d=D[k]
        i=int(d.get("i") or (k+1))
        lcb_raw=d.get("bw_lcb_raw_mbps")                     # Mb/s | None
        rtt_ub=float(d.get("rtt_ub_s") or 0.0)
        sizes_now=[SIZE[r][i % NCH] for r in range(A)]
        # ---- buffer-aware f from RAW LCB and the REPLAY buffer B ----
        if lcb_raw is None or lcb_raw<=0:
            f=1.0; lcb_bps=None
        else:
            lcb_bps=lcb_raw*1e6
            rsus=sustainable_rung(sizes_now, lcb_bps, rtt_ub)
            flink=clamp01((rhi-rsus)/max(1e-9,(rhi-rlo)))
            fbuf =clamp01((bhi-B)/max(1e-9,(bhi-blo)))
            f=max(flink,fbuf)
        ftr.append(f)
        kappa_eff=1.0-(1.0-kmin)*f
        bfloor_eff=bfmax*f
        # ---- certified safe set (H=1) at the effective knobs ----
        if lcb_bps is None:
            safe=[False]*A; safe[0]=True
        else:
            lcb_cal=kappa_eff*lcb_bps
            safe=[ (sizes_now[r]/lcb_cal + rtt_ub) <= (B - bfloor_eff + eps) for r in range(A) ]
        top=0
        for r in range(A-1,-1,-1):
            if safe[r]: top=r; break
        chosen=min(A-1, max(0, min(top, last+maxup)))
        rungs.append(chosen); last=chosen
        # ---- realized download of chosen rung (next tick's realized goodput+rtt) ----
        g=D[k+1].get("tp_meas_mbps") if k+1<len(D) else d.get("tp_meas_mbps")
        rtt_real=(D[k+1].get("rtt_meas_ms") if k+1<len(D) else d.get("rtt_meas_ms")) or 0.0
        g=float(g or 0.0); rtt_real=float(rtt_real)/1000.0
        if g<=0: g=0.05
        dl_real=SIZE[chosen][i % NCH]/(g*1e6)+rtt_real
        if dl_real > B+eps:
            stall+=(dl_real-B); ev+=1; B=SEG
        else:
            B=min(BMAX, B-dl_real+SEG)
    return stall, ev, rungs, ftr

def main():
    global SEG_G
    ap=argparse.ArgumentParser()
    ap.add_argument("roundA"); ap.add_argument("bundle")
    ap.add_argument("--kmin", type=float, default=0.85)
    ap.add_argument("--bfmax", type=float, default=5.0)
    ap.add_argument("--blo", type=float, default=1.0)
    ap.add_argument("--bhi", type=float, default=3.0)
    ap.add_argument("--json", default=None)
    a=ap.parse_args()
    SIZE,NCH,meta=load_bundle(a.bundle)
    SEG=float(meta["segment_s"]); BMAX=float(meta["buffer_cap_s"]); SEG_G=SEG
    paths=sorted(glob.glob(os.path.join(a.roundA,"*.fcabr_dec.json")))
    if not paths: print("no sidecars in",a.roundA,file=sys.stderr); sys.exit(1)
    cells=[]
    for p in paths:
        dj=json.load(open(p))
        rp=p.replace(".fcabr_dec.json",".json")
        summ=json.load(open(rp)).get("summary",{}) if os.path.exists(rp) else {}
        cells.append((dj["profile"],dj["seed"],dj["decisions"],summ))
    seeds=sorted({str(s) for _,s,_,_ in cells})
    print(f"=== buffer-aware fit :: {len(cells)} cliff cells, seeds {seeds} (TRAINING) ===")
    print(f"    full-safety end kappaMin={a.kmin} bfloorMax={a.bfmax} ; fBuf band [{a.blo},{a.bhi}]")

    # --- self-check: at (kmin=1,bfmax=0) f is inert -> sim certificate; must match Round A ---
    print("\n-- SELF-CHECK replay@(kappaMin=1,bfloorMax=0) [f inert] vs ACTUAL Round-A --")
    tot_rep=0; tot_act=0
    for prof,seed,dec,summ in cells:
        # kmin=1, bfmax=0 -> kappa_eff=1, bfloor_eff=0 regardless of f -> sim certificate
        s,ev,_,_=replay(dec,SIZE,NCH,SEG,BMAX,1.0,0.0,4.0,6.0,a.blo,a.bhi)
        act=summ.get("total_stall_duration_s") or 0
        tot_rep+=s; tot_act+=act
    ratio=tot_rep/max(tot_act,1e-9)
    print(f"   replay_total={tot_rep:.1f}s  actual_total={tot_act:.1f}s  ratio={ratio:.2f}  "
          f"-> {'TRUSTWORTHY(ranking)' if 0.4<=ratio<=2.5 else 'CHECK'}")

    # --- grid over the link band (rLo,rHi) at the proven full-safety end ---
    rlo_grid=[3.0,3.5,4.0,4.5]
    rhi_grid=[5.5,6.0,6.5]
    print("\n=== predicted cliff stall EVENTS (minus per-cell startup) — rows=rLo, cols=rHi ===")
    n_start=len(cells)  # 1 unavoidable startup event per cell (buffer starts at ~0)
    hdr="rLo\\rHi " + " ".join(f"{rh:>6}" for rh in rhi_grid); print(hdr)
    best=None; res={}
    for rlo in rlo_grid:
        row=[]
        for rhi in rhi_grid:
            if rhi<=rlo: row.append(None); continue
            tote=0; tots=0.0; allr=[]; allf=[]
            for prof,seed,dec,summ in cells:
                s,ev,rr,ftr=replay(dec,SIZE,NCH,SEG,BMAX,a.kmin,a.bfmax,rlo,rhi,a.blo,a.bhi)
                tote+=ev; tots+=s; allr+=rr; allf+=ftr
            net=max(0,tote-n_start)
            res[(rlo,rhi)]=dict(events=tote,net=net,stall=tots,
                                mean_rung=sum(allr)/len(allr) if allr else 0,
                                mean_f=sum(allf)/len(allf) if allf else 0)
            row.append(net)
            # prefer 0 net events, then LOWEST mean f (least deflation = mildest on abundant)
            key=(net, res[(rlo,rhi)]["mean_f"])
            if net==0 and (best is None or key<best[1]):
                best=((rlo,rhi),key)
        print(f"{rlo:>6.1f} " + " ".join((f"{v:>6d}" if isinstance(v,int) else f"{'':>6}") for v in row))

    print("\n=== mean chosen rung on cliffs (quality proxy) — rows=rLo, cols=rHi ===")
    print(hdr)
    for rlo in rlo_grid:
        print(f"{rlo:>6.1f} " + " ".join((f"{res[(rlo,rh)]['mean_rung']:>6.2f}" if (rlo,rh) in res else f"{'':>6}") for rh in rhi_grid))
    print("\n=== mean per-tick f on cliffs (higher=more deflation applied) — rows=rLo, cols=rHi ===")
    print(hdr)
    for rlo in rlo_grid:
        print(f"{rlo:>6.1f} " + " ".join((f"{res[(rlo,rh)]['mean_f']:>6.2f}" if (rlo,rh) in res else f"{'':>6}") for rh in rhi_grid))

    print("\n=== RECOMMENDATION (0 net cliff events, then mildest deflation) ===")
    if best:
        (rlo,rhi)=best[0]; r=res[best[0]]
        print(f"  rLo={rlo} rHi={rhi}  -> net cliff events {r['net']} (raw {r['events']}, {n_start} startup), "
              f"replay stall(underest) {r['stall']:.1f}s, cliff mean rung {r['mean_rung']:.2f}, mean f {r['mean_f']:.2f}")
        print("  NOTE: replay UNDERESTIMATES stall duration -> confirm closed-loop; on the cliffs")
        print("        f->1 so this reproduces the proven global-cal; abundant f->0 (sim-faithful).")
    else:
        print("  NO (rLo,rHi) reaches 0 net cliff events at this (kappaMin,bfloorMax).")
    if a.json:
        json.dump(dict(kmin=a.kmin,bfmax=a.bfmax,blo=a.blo,bhi=a.bhi,
                       self_check=dict(replay=tot_rep,actual=tot_act,ratio=ratio),
                       grid={f"{k[0]}_{k[1]}":v for k,v in res.items()},
                       recommend=list(best[0]) if best else None),
                  open(a.json,"w"), indent=2)
        print("wrote",a.json)

if __name__=="__main__": main()
