#!/usr/bin/env python3
"""
FC-ABR calibration fitter (offline certificate replay + grid search).

Replays the buffer-reachability certificate at candidate (kappa, B_floor) over the
Round-A decision logs, driving the buffer with the REALIZED per-decision link
goodput (tp_meas of the following decision) and realized RTT. Because the cliffs
are link-limited, realized goodput is ~rung-independent, so this open-loop replay
predicts the closed-loop stall behaviour. SELF-CHECK: the replay at (kappa=1,
B_floor=0) must reproduce the ACTUAL Round-A stalls (that IS the config Round A ran)
-- if it does, the replay is trustworthy for other knobs. The chosen knobs are then
confirmed closed-loop (Round B + smoke).

Usage: python3 fit_calib.py <roundA_dir> <bundle.json> [--delta 0.20] [--json out.json]
"""
import sys, os, json, glob, argparse

def load_bundle(p):
    b=json.load(open(p)); return b["size_bits"], int(b["n_chunks"]), b["meta"]

def replay(dec, SIZE, NCH, SEG, BMAX, kappa, bfloor, maxup=7):
    """Replay certificate at (kappa,bfloor). Returns (stall_s, n_stall_events, chosen_rungs)."""
    A=len(SIZE)
    D=dec
    if not D: return 0.0,0,[]
    B=float(D[0].get("buffer_before") or 0.0)   # startup buffer
    stall=0.0; ev=0; rungs=[]; last=0
    eps=1e-9
    for k in range(len(D)):
        d=D[k]
        i=int(d.get("i") or (k+1))
        lcb_raw=d.get("bw_lcb_raw_mbps")          # Mb/s or None
        rtt_ub=float(d.get("rtt_ub_s") or 0.0)
        # certified safe set at candidate knobs (H=1)
        if lcb_raw is None or lcb_raw<=0:
            safe=[False]*A; safe[0]=True
        else:
            lcb_cal=kappa*lcb_raw*1e6             # bits/s
            safe=[False]*A
            for r in range(A):
                size=SIZE[r][i % NCH]
                dl=size/lcb_cal + rtt_ub
                safe[r]= (dl <= B - bfloor + eps)
        top=0
        for r in range(A-1,-1,-1):
            if safe[r]: top=r; break
        chosen=top
        if chosen>last+maxup: chosen=last+maxup
        chosen=max(0,min(A-1,chosen))
        rungs.append(chosen); last=chosen
        # realized download of the chosen rung, using next decision's realized goodput+rtt
        g = D[k+1].get("tp_meas_mbps") if k+1<len(D) else d.get("tp_meas_mbps")
        rtt_real = (D[k+1].get("rtt_meas_ms") if k+1<len(D) else d.get("rtt_meas_ms")) or 0.0
        g=float(g or 0.0); rtt_real=float(rtt_real)/1000.0
        if g<=0: g=0.05
        dl_real=SIZE[chosen][i % NCH]/(g*1e6)+rtt_real
        if dl_real > B + eps:
            stall+= (dl_real - B); ev+=1
            B=SEG
        else:
            B=min(BMAX, B-dl_real+SEG)
    return stall, ev, rungs

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("roundA"); ap.add_argument("bundle")
    ap.add_argument("--delta", type=float, default=0.20)
    ap.add_argument("--json", default=None)
    a=ap.parse_args()
    SIZE,NCH,meta=load_bundle(a.bundle)
    SEG=float(meta["segment_s"]); BMAX=float(meta["buffer_cap_s"])
    paths=sorted(glob.glob(os.path.join(a.roundA,"*.fcabr_dec.json")))
    if not paths: print("no sidecars in",a.roundA,file=sys.stderr); sys.exit(1)
    cells=[]
    for p in paths:
        dj=json.load(open(p))
        rp=p.replace(".fcabr_dec.json",".json")
        summ=json.load(open(rp)).get("summary",{}) if os.path.exists(rp) else {}
        cells.append((dj["profile"],dj["seed"],dj["decisions"],summ))
    # --- self-check: replay@(1,0) vs actual stalls ---
    print("=== SELF-CHECK replay@(kappa=1,B_floor=0) vs ACTUAL Round-A stalls ===")
    print(f"{'profile':30s} {'seed':>4s} {'replay_stall':>12s} {'actual_stall':>12s} {'replay_ev':>9s} {'act_ev':>6s}")
    tot_rep=0; tot_act=0
    for prof,seed,dec,summ in cells:
        s,ev,_=replay(dec,SIZE,NCH,SEG,BMAX,1.0,0.0)
        act=summ.get("total_stall_duration_s"); acte=summ.get("total_stalls")
        tot_rep+=s; tot_act+=(act or 0)
        print(f"{str(prof)[:30]:30s} {str(seed):>4s} {s:>12.2f} {str(round(act,2) if act is not None else '?'):>12s} {ev:>9d} {str(acte):>6s}")
    print(f"{'TOTAL':30s} {'':>4s} {tot_rep:>12.2f} {tot_act:>12.2f}")
    corr = "TRUSTWORTHY" if (tot_act<=0.01 and tot_rep<=0.5) or (tot_act>0 and 0.4<=tot_rep/max(tot_act,1e-9)<=2.5) else "CHECK (replay diverges from actual)"
    print(f"  replay/actual ratio = {tot_rep/max(tot_act,1e-9):.2f}  -> {corr}")
    # --- grid search ---
    kappas=[1.0,0.9,0.85,0.8,0.75,0.7,0.65,0.6,0.55,0.5]
    bfloors=[0,1,2,3,4,5,6,8,10]
    print("\n=== GRID: predicted stall EVENTS across training cliffs (reliable signal; rows=kappa, cols=B_floor) ===")
    hdr="kappa\\Bf " + " ".join(f"{bf:>6}" for bf in bfloors); print(hdr)
    egrid={}; grid={}; rgrid={}
    for kp in kappas:
        erow=[]
        for bf in bfloors:
            tote=0; tots=0.0; allr=[]
            for prof,seed,dec,summ in cells:
                s,ev,rr=replay(dec,SIZE,NCH,SEG,BMAX,kp,float(bf)); tote+=ev; tots+=s; allr+=rr
            egrid[(kp,bf)]=tote; grid[(kp,bf)]=tots
            rgrid[(kp,bf)]=(sum(allr)/len(allr) if allr else 0); erow.append(tote)
        print(f"{kp:>7.2f} " + " ".join(f"{v:>6d}" for v in erow))
    print("\n=== GRID: predicted total stall_s (UNDERESTIMATE ~ up to 10x; ranking only) ===")
    print(hdr)
    for kp in kappas:
        print(f"{kp:>7.2f} " + " ".join(f"{grid[(kp,bf)]:>6.1f}" for bf in bfloors))
    print("\n=== GRID: predicted MEAN chosen rung (0..7 quality proxy; abundant not included) ===")
    print(hdr)
    for kp in kappas:
        print(f"{kp:>7.2f} " + " ".join(f"{rgrid[(kp,bf)]:>6.2f}" for bf in bfloors))
    # recommend: because the replay UNDERESTIMATES stall severity, require ZERO predicted
    # events (not just low duration) with a 1-step margin, then pick the least aggressive
    # (highest kappa, then lowest B_floor, then highest mean rung).
    zero=[(kp,bf) for kp in kappas for bf in bfloors if egrid[(kp,bf)]==0]
    rec=None
    if zero:
        rec=sorted(zero,key=lambda kb:(-kb[0],kb[1],-rgrid[kb]))[0]
    print("\n=== RECOMMENDATION (ZERO predicted stall events, least aggressive) ===")
    if rec:
        print(f"  kappa={rec[0]}  B_floor={rec[1]}s  -> predicted events {egrid[rec]}, stall(underest) {grid[rec]:.2f}s, mean rung {rgrid[rec]:.2f}")
        print(f"  NOTE: replay underestimates severity -> confirm closed-loop; add margin if smoke still stalls.")
    else:
        beste=min(egrid,key=lambda k:egrid[k])
        print(f"  NO (kappa,bfloor) reaches 0 events. Best: kappa={beste[0]} B_floor={beste[1]} -> {egrid[beste]} events (residual = genuine capacity deficit)")
    if a.json:
        json.dump(dict(self_check=dict(replay_total=tot_rep,actual_total=tot_act),
                       grid_events={f"{k[0]}_{k[1]}":v for k,v in egrid.items()},
                       grid_stall={f"{k[0]}_{k[1]}":v for k,v in grid.items()},
                       grid_rung={f"{k[0]}_{k[1]}":v for k,v in rgrid.items()},
                       recommendation=rec), open(a.json,"w"), indent=2)
        print("wrote",a.json)

if __name__=="__main__": main()
