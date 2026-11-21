#!/usr/bin/env python3
"""
Confirm the BUFFER-AWARE mechanism from the calib2 decision sidecars: per profile,
report the per-tick safety strength f = max(fLink,fBuf) and the effective knobs it
produced, split by phase, so a GO is explained by the mechanism (abundant -> f~0 ->
sim-faithful; cliff -> f~1 -> global-cal), not just by the outcome numbers.

Usage: python3 analyze_calib2.py <dir_with_.fcabr_dec.json> [--seed 8]
"""
import json, glob, os, sys, argparse, statistics as st

TIER={"office_wifi_easy":"abundant","stable_wifi_easy":"abundant",
      "lte_5g_handover":"cliff","starlink_obstruction_cluster":"cliff"}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("dir"); ap.add_argument("--seed",default="8")
    a=ap.parse_args()
    paths=sorted(glob.glob(os.path.join(a.dir,f"*_seed{a.seed}.fcabr_dec.json")))
    if not paths: print("no sidecars in",a.dir); sys.exit(1)
    print(f"=== buffer-aware mechanism (seed {a.seed}) — per-tick f and effective knobs ===")
    print(f"{'tier':9}{'profile':30}{'ticks':>6}{'meanF':>7}{'medF':>6}{'meanKeff':>9}{'meanBFeff':>10}{'%f<.05':>8}{'%f>.95':>8}{'meanRung':>9}")
    print("-"*106)
    for p in paths:
        d=json.load(open(p)); prof=d["profile"]; D=d["decisions"]
        F=[x.get("f_safe") for x in D if x.get("f_safe") is not None]
        if not F: print(f"{prof}: no f_safe (bufAware off?)"); continue
        K=[x["kappa"] for x in D]; BF=[x["b_floor_s"] for x in D]; RG=[x["chosen"] for x in D]
        tier=TIER.get(prof,"?")
        loF=sum(1 for v in F if v<0.05)/len(F); hiF=sum(1 for v in F if v>0.95)/len(F)
        print(f"{tier:9}{prof:30}{len(D):6d}{st.mean(F):7.2f}{st.median(F):6.2f}{st.mean(K):9.3f}{st.mean(BF):10.2f}{loF*100:7.0f}%{hiF*100:7.0f}%{st.mean(RG):9.2f}")
    print("\n  abundant expect: meanF~0, meanKeff~1.0, meanBFeff~0, high %f<.05 (sim-faithful -> top rung)")
    print("  cliff    expect: meanF~1, meanKeff~0.85, meanBFeff~5, high %f>.95 (global-cal -> 0 stall)")

if __name__=="__main__": main()
