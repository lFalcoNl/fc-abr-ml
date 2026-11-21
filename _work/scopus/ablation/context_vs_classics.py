#!/usr/bin/env python3
"""Scopus Ф4 — SECONDARY, CROSS-RUN context for the architecture ablation.

Two questions the primary paired ablation cannot answer on its own:

  (1) TESTBED DRIFT. The frozen paper evidence was produced on 2026-06-23; the
      ablation arms were re-run on 2026-07-20 on the same host from an image
      built FROM the frozen image. Comparing FRESH advanced_full against FROZEN
      advanced_full on the same (profile, seed) cells measures how much the
      closed-loop browser testbed drifts between campaigns. This is a caveat
      quantifier, not a result.

  (2) CLASSICS CONTEXT. How much of the published controller's margin over the
      best classical baseline survives when the causal safety layer is removed?
      The classics are only available from the FROZEN run, so this comparison
      mixes campaigns and is therefore INDICATIVE ONLY, bounded by the drift
      measured in (1).

Reads the frozen evidence directories READ-ONLY. Writes nothing into them.
"""
import json, glob, os, sys, argparse, statistics
from collections import defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from score_linear_qoe import linear_qoe, MU_PRIMARY, MU_SENS

FULL, ONLY = "advanced_full", "advanced_model_only"
FROZEN_DIRS = [os.path.join(ROOT, "backend", "heldout_isolated"),
               os.path.join(ROOT, "backend", "heldout_isolated_ext")]


def load(folders):
    out = {}
    for folder in folders:
        for f in sorted(glob.glob(os.path.join(folder, "*.json"))):
            try:
                d = json.load(open(f))
            except Exception:
                continue
            m, s, res = d.get("metadata", {}), d.get("summary", {}), d.get("results")
            algo, prof, seed = (m.get("algo") or m.get("algorithm")), m.get("profile"), m.get("seed")
            if not (algo and prof and res) or seed is None:
                continue
            stall = s.get("stall_seconds", 0) or 0
            out[(prof, int(seed), algo)] = {
                "qoe_primary": linear_qoe(res, stall, MU_PRIMARY),
                "qoe_sens": linear_qoe(res, stall, MU_SENS),
                "stall_s": stall,
                "stall_events": s.get("total_stalls", 0) or 0,
            }
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results_dir")
    ap.add_argument("--json", default="")
    a = ap.parse_args()

    fresh = load([a.results_dir])
    frozen = load(FROZEN_DIRS)
    classics = sorted({k[2] for k in frozen} - {FULL, ONLY})
    profiles = sorted({k[0] for k in fresh})
    seeds = sorted({k[1] for k in fresh})
    rep = {"classics": classics, "profiles": profiles, "seeds": seeds,
           "drift": {}, "context": [], "note": "cross-run; indicative only"}

    # ---- (1) drift: fresh advanced_full vs frozen advanced_full, paired ----
    dp, ds, dst = [], [], []
    for p in profiles:
        for s in seeds:
            f, z = fresh.get((p, s, FULL)), frozen.get((p, s, FULL))
            if f and z:
                dp.append(f["qoe_primary"] - z["qoe_primary"])
                ds.append(f["qoe_sens"] - z["qoe_sens"])
                dst.append(f["stall_s"] - z["stall_s"])
    if dp:
        rep["drift"] = {
            "n_cells": len(dp),
            "mean_delta_qoe_primary": round(statistics.mean(dp), 4),
            "mean_delta_qoe_sens": round(statistics.mean(ds), 4),
            "mean_delta_stall_s": round(statistics.mean(dst), 4),
            "max_abs_delta_qoe_primary": round(max(abs(x) for x in dp), 4),
        }
        print(f"\nTESTBED DRIFT (fresh advanced_full - frozen advanced_full), n={len(dp)} cells")
        print(f"  mean Δ QoE @Rmax : {rep['drift']['mean_delta_qoe_primary']:+.3f} Mb/s")
        print(f"  mean Δ QoE @4.3  : {rep['drift']['mean_delta_qoe_sens']:+.3f} Mb/s")
        print(f"  mean Δ stall s   : {rep['drift']['mean_delta_stall_s']:+.3f}")
        print(f"  max |Δ| @Rmax    : {rep['drift']['max_abs_delta_qoe_primary']:.3f} Mb/s")

    # ---- (2) classics context, per scenario ----
    print(f"\nCLASSICS CONTEXT (frozen classics vs fresh arms) — INDICATIVE, cross-run")
    print("  'beats best classic?' is the meaningful summary. A percentage of margin")
    print("  'retained' is NOT reported: the margins are small and change sign, so the")
    print("  ratio explodes (e.g. +1473%, -282%) and would be an artefact, not a result.")
    hdr = (f"{'scenario':<32}{'bestClassic':>12}{'frozenFull':>12}{'freshFull':>11}"
           f"{'freshOnly':>11}{'full>cl':>9}{'only>cl':>9}")
    print(hdr); print("-" * len(hdr))
    for p in profiles:
        cl_means = {}
        for c in classics:
            vals = [frozen[(p, s, c)]["qoe_primary"] for s in seeds if (p, s, c) in frozen]
            if vals:
                cl_means[c] = statistics.mean(vals)
        if not cl_means:
            continue
        bc = max(cl_means, key=cl_means.get)
        bcv = cl_means[bc]
        zf = [frozen[(p, s, FULL)]["qoe_primary"] for s in seeds if (p, s, FULL) in frozen]
        ff = [fresh[(p, s, FULL)]["qoe_primary"] for s in seeds if (p, s, FULL) in fresh]
        fo = [fresh[(p, s, ONLY)]["qoe_primary"] for s in seeds if (p, s, ONLY) in fresh]
        if not (ff and fo):
            continue
        ffm, fom = statistics.mean(ff), statistics.mean(fo)
        zfm = statistics.mean(zf) if zf else float("nan")
        marg_full = ffm - bcv
        marg_only = fom - bcv
        rep["context"].append({
            "profile": p, "best_classic": bc, "best_classic_qoe": round(bcv, 3),
            "frozen_full_qoe": round(zfm, 3), "fresh_full_qoe": round(ffm, 3),
            "fresh_model_only_qoe": round(fom, 3),
            "margin_full_over_best_classic": round(marg_full, 3),
            "margin_model_only_over_best_classic": round(marg_only, 3),
            "full_beats_best_classic": bool(marg_full > 0),
            "model_only_beats_best_classic": bool(marg_only > 0),
        })
        print(f"{p:<32}{bcv:>12.2f}{zfm:>12.2f}{ffm:>11.2f}{fom:>11.2f}"
              f"{('yes' if marg_full > 0 else 'NO'):>9}{('yes' if marg_only > 0 else 'NO'):>9}")

    nf = sum(1 for c in rep["context"] if c["full_beats_best_classic"])
    no = sum(1 for c in rep["context"] if c["model_only_beats_best_classic"])
    nt = len(rep["context"])
    rep["summary"] = {"n_scenarios": nt, "full_beats_best_classic": nf,
                      "model_only_beats_best_classic": no}
    print(f"\nbeats best classical baseline (mu=R_max): "
          f"advanced_full {nf}/{nt}   advanced_model_only {no}/{nt}")

    if a.json:
        json.dump(rep, open(a.json, "w"), indent=2)
        print(f"\nwritten {a.json}")


if __name__ == "__main__":
    main()
