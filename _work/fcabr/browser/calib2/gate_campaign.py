#!/usr/bin/env python3
"""
DECISIVE gate: buffer-aware FC-ABR (calib2) vs trained Pensieve on the RESERVED
held-out seeds. Linear QoE identical to the committed scorer scripts/score_linear_qoe.py
(q(R)=target_bitrate/1000; QoE = mean_n q - mu*stall/N - mean_n|dq|; stall from
summary.stall_seconds), at mu=R_max (16) and mu=4.3.

Reads fresh fcabr / pensieve_trained / advanced_full from --camp and the 3 classics
(ewma_throughput, robust_mpc, bola_enhanced) from --classics (frozen campaign, same
testbed). Computes: per-scenario table (all controllers, both mu, stall, bitrate);
FC-ABR aggregate vs Pensieve (paired Wilcoxon + bootstrap CI); per-cell win/tie/loss;
FC-ABR certificate soundness (total + steady stall, violation rate); abundant-link
check. THE GATE: does FC-ABR Pareto-dominate Pensieve at mu=R_max on the reserved
held-out seeds -- aggregate QoE >= Pensieve AND total rebuffer <= Pensieve.

Usage: gate_campaign.py --camp DIR --classics DIR [--seeds 13,37,71,91] [--json OUT]
"""
import json, glob, os, argparse, statistics
import numpy as np
from scipy import stats

LADDER = [200, 400, 800, 1500, 3000, 6000, 10000, 16000]
R_MAX = LADDER[-1] / 1000.0
MU = {"R_max": R_MAX, "4.3": 4.3}
PROFILES = ["office_wifi_easy", "stable_wifi_easy", "fake_recovery_mobile",
            "home_evening_mild_congestion", "lte_5g_handover", "wifi_roam_congested_ap",
            "dsl_crosstalk_retrain", "stadium_congestion_collapse",
            "starlink_obstruction_cluster", "train_tunnel_fades"]
ABUNDANT = {"office_wifi_easy", "stable_wifi_easy"}
CLIFF = {"lte_5g_handover", "starlink_obstruction_cluster", "wifi_roam_congested_ap",
         "train_tunnel_fades", "stadium_congestion_collapse"}
HEAD = ["fcabr", "pensieve_trained", "advanced_full"]
CLASSICS = ["ewma_throughput", "robust_mpc", "bola_enhanced"]
TIE_EPS = 0.05


def linear_qoe(res, stall, mu):
    q = [(s.get("target_bitrate") or s.get("bitrate") or 0) / 1000.0 for s in res]
    n = len(q)
    if not n:
        return 0.0
    sm = sum(abs(q[i] - q[i - 1]) for i in range(1, n)) / n
    return sum(q) / n - mu * stall / n - sm


def steady_stall_split(res):
    """(#startup_events, #steady_events, steady_stall_seconds_est). Startup = stall
    that first appears at sample_time <= 10 s (buffer-fill), per score_smoke.py."""
    prev = 0
    su = sd = 0
    for r in res:
        st = r.get("stalls", 0) or 0
        if st > prev:
            if (r.get("sample_time_s") or 999) <= 10:
                su += 1
            else:
                sd += 1
        prev = st
    return su, sd


def load(path):
    d = json.load(open(path))
    s = d.get("summary", {})
    res = d.get("results", [])
    stall = s.get("stall_seconds", 0) or 0
    tsd = s.get("total_stall_duration_s", 0) or 0
    su, sd = steady_stall_split(res)
    return dict(
        stall=stall, tsd=tsd, n_stall=s.get("total_stalls", 0) or 0,
        targ=(s.get("mean_target_bitrate", 0) or 0) / 1000.0,
        deliv=(s.get("mean_bitrate", 0) or 0) / 1000.0,
        buf=s.get("mean_buffer", 0) or 0,
        su=su, sd=sd,
        qoe={k: linear_qoe(res, stall, m) for k, m in MU.items()},
    )


def find(dirs, algo, prof, seed):
    for d in dirs:
        g = glob.glob(os.path.join(d, f"R*_{algo}_{prof}_seed{seed}.json"))
        g = [x for x in g if "fcabr_dec" not in x]
        if g:
            return load(g[0])
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--camp", required=True)
    ap.add_argument("--classics", required=True)
    ap.add_argument("--seeds", default="13,37,71,91")
    ap.add_argument("--json", default="")
    a = ap.parse_args()
    seeds = [int(x) for x in a.seeds.split(",")]
    camp = [a.camp]
    classic = [a.classics]

    # ---- collect per-cell ------------------------------------------------
    cells = {}   # (prof,seed) -> {algo: metrics}
    for pr in PROFILES:
        for sd in seeds:
            row = {}
            for algo in HEAD:
                m = find(camp, algo, pr, sd)
                if m:
                    row[algo] = m
            for algo in CLASSICS:
                m = find(classic, algo, pr, sd)
                if m:
                    row[algo] = m
            if row:
                cells[(pr, sd)] = row

    print(f"=== FC-ABR (buffer-aware calib2) vs Pensieve — RESERVED held-out seeds {seeds} ===")
    print(f"camp={a.camp}\nclassics={a.classics}\n")

    # ---- per-scenario table (mean over reserved seeds) -------------------
    ALLC = HEAD + CLASSICS
    print("per-scenario mean over reserved seeds  [QoE@16 | QoE@4.3 | stall_s | targ Mb/s]")
    hdr = f"{'profile':<30}" + "".join(f"{c[:11]:>13}" for c in ALLC)
    print(hdr)
    per_prof = {}
    for pr in PROFILES:
        present = [(pr, sd) for sd in seeds if (pr, sd) in cells]
        if not present:
            continue
        line = f"{pr:<30}"
        per_prof[pr] = {}
        for c in ALLC:
            rows = [cells[k][c] for k in present if c in cells[k]]
            if not rows:
                line += f"{'--':>13}"
                continue
            q16 = statistics.mean(r["qoe"]["R_max"] for r in rows)
            stl = statistics.mean(r["stall"] for r in rows)
            per_prof[pr][c] = dict(
                q16=q16, q43=statistics.mean(r["qoe"]["4.3"] for r in rows),
                stall=stl, targ=statistics.mean(r["targ"] for r in rows), n=len(rows))
            line += f"{q16:>6.2f}/{stl:>4.1f}s"
        print(line)

    # detailed 4-number rows for the headline pair
    print("\ndetailed (fcabr vs pensieve_trained), mean over reserved seeds:")
    print(f"{'profile':<30}{'fc_Q16':>8}{'pen_Q16':>8}{'dQ16':>7}{'fc_Q4.3':>8}{'pen_Q4.3':>8}"
          f"{'fc_stl':>7}{'pen_stl':>8}{'fc_targ':>8}")
    for pr in PROFILES:
        p = per_prof.get(pr, {})
        fc, pen = p.get("fcabr"), p.get("pensieve_trained")
        if not fc or not pen:
            continue
        print(f"{pr:<30}{fc['q16']:>8.2f}{pen['q16']:>8.2f}{fc['q16']-pen['q16']:>+7.2f}"
              f"{fc['q43']:>8.2f}{pen['q43']:>8.2f}{fc['stall']:>7.1f}{pen['stall']:>8.1f}{fc['targ']:>8.2f}")

    # ---- paired per-cell fcabr vs pensieve -------------------------------
    paired = [(k, cells[k]["fcabr"], cells[k]["pensieve_trained"])
              for k in cells if "fcabr" in cells[k] and "pensieve_trained" in cells[k]]
    report = {"seeds": seeds, "n_paired_cells": len(paired), "per_profile": {}, "gate": {}}
    for pr in per_prof:
        report["per_profile"][pr] = per_prof[pr]

    print(f"\n=== AGGREGATE FC-ABR vs Pensieve  (n={len(paired)} paired reserved cells) ===")
    for mkey in ["R_max", "4.3"]:
        fc = np.array([f["qoe"][mkey] for _, f, _ in paired])
        pen = np.array([p["qoe"][mkey] for _, _, p in paired])
        diff = fc - pen
        fc_mean, pen_mean = fc.mean(), pen.mean()
        # paired Wilcoxon
        try:
            w_stat, w_p = stats.wilcoxon(fc, pen, zero_method="wilcox")
        except ValueError:
            w_stat, w_p = float("nan"), 1.0
        # bootstrap CI on mean paired diff
        rng = np.random.default_rng(20260723)
        boot = np.array([rng.choice(diff, size=len(diff), replace=True).mean()
                         for _ in range(10000)])
        lo, hi = np.percentile(boot, [2.5, 97.5])
        wins = int((diff > TIE_EPS).sum())
        losses = int((diff < -TIE_EPS).sum())
        ties = len(diff) - wins - losses
        print(f"  mu={mkey:>5}: FC-ABR mean QoE = {fc_mean:6.3f}   Pensieve = {pen_mean:6.3f}   "
              f"dQoE = {fc_mean-pen_mean:+.3f}  [95% CI {lo:+.3f},{hi:+.3f}]")
        print(f"            Wilcoxon p = {w_p:.4g}   win/tie/loss (eps={TIE_EPS}) = "
              f"{wins}/{ties}/{losses}")
        report["gate"][mkey] = dict(
            fc_mean_qoe=round(fc_mean, 4), pen_mean_qoe=round(pen_mean, 4),
            dqoe=round(fc_mean - pen_mean, 4), ci95=[round(lo, 4), round(hi, 4)],
            wilcoxon_p=float(w_p), wins=wins, ties=ties, losses=losses)

    # ---- rebuffer totals + certificate soundness ------------------------
    fc_stall_tot = sum(f["stall"] for _, f, _ in paired)
    pen_stall_tot = sum(p["stall"] for _, _, p in paired)
    fc_tsd_tot = sum(f["tsd"] for _, f, _ in paired)
    fc_steady_cells = sum(1 for _, f, _ in paired if f["sd"] > 0)
    fc_anystall_cells = sum(1 for _, f, _ in paired if f["stall"] > 0.01)
    fc_startup_cells = sum(1 for _, f, _ in paired if f["su"] > 0)
    print(f"\n=== REBUFFER / certificate soundness (FC-ABR, {len(paired)} reserved cells) ===")
    print(f"  FC-ABR total stall_s      = {fc_stall_tot:.2f}   (Pensieve = {pen_stall_tot:.2f})")
    print(f"  FC-ABR total_stall_dur_s  = {fc_tsd_tot:.2f}")
    print(f"  cells with ANY stall      = {fc_anystall_cells}/{len(paired)}  "
          f"(startup-only cells={fc_startup_cells}, STEADY-stall cells={fc_steady_cells})")
    print(f"  steady-stall violation rate = {fc_steady_cells/max(1,len(paired))*100:.1f}%   "
          f"any-stall rate = {fc_anystall_cells/max(1,len(paired))*100:.1f}%")
    report["gate"]["rebuffer"] = dict(
        fc_total_stall_s=round(fc_stall_tot, 2), pen_total_stall_s=round(pen_stall_tot, 2),
        fc_total_stall_dur_s=round(fc_tsd_tot, 2),
        cells_any_stall=fc_anystall_cells, cells_steady_stall=fc_steady_cells,
        cells_startup_only=fc_startup_cells, n_cells=len(paired),
        steady_violation_rate=round(fc_steady_cells / max(1, len(paired)), 4))

    # ---- abundant-link check --------------------------------------------
    print(f"\n=== ABUNDANT-LINK check (FC-ABR holds top vs collapses), per reserved cell ===")
    ab = {}
    for pr in sorted(ABUNDANT):
        cellrows = [(sd, cells[(pr, sd)]["fcabr"]) for sd in seeds if (pr, sd) in cells and "fcabr" in cells[(pr, sd)]]
        ab[pr] = []
        for sd, f in cellrows:
            ab[pr].append(dict(seed=sd, targ=round(f["targ"], 2), q16=round(f["qoe"]["R_max"], 2), stall=round(f["stall"], 2)))
            print(f"  {pr:<20} seed{sd:<3} targ={f['targ']:5.2f} Mb/s  QoE@16={f['qoe']['R_max']:5.2f}  stall={f['stall']:.1f}s")
    report["gate"]["abundant"] = ab
    collapses = [(pr, r["seed"]) for pr in ab for r in ab[pr] if r["targ"] < 13.0 or r["stall"] > 0.5]
    print(f"  abundant collapses (targ<13 or stall>0.5): {collapses if collapses else 'NONE'}")

    # ---- THE GATE -------------------------------------------------------
    g16 = report["gate"]["R_max"]
    pareto = (g16["dqoe"] >= 0) and (fc_stall_tot <= pen_stall_tot + 1e-9)
    report["gate"]["pareto_dominates_at_Rmax"] = bool(pareto)
    report["gate"]["abundant_collapses"] = collapses
    print(f"\n=== GATE (reserved held-out seeds) ===")
    print(f"  Pareto-dominate Pensieve @ mu=R_max: QoE {g16['fc_mean_qoe']:.3f} >= {g16['pen_mean_qoe']:.3f} "
          f"({'YES' if g16['dqoe']>=0 else 'NO'})  AND  stall {fc_stall_tot:.2f} <= {pen_stall_tot:.2f} "
          f"({'YES' if fc_stall_tot<=pen_stall_tot+1e-9 else 'NO'})")
    print(f"  >>> PARETO-DOMINATES: {pareto}")
    print(f"  >>> abundant collapses: {len(collapses)}   steady-stall cells: {fc_steady_cells}")

    if a.json:
        json.dump(report, open(a.json, "w"), indent=2)
        print(f"\nwritten {a.json}")


if __name__ == "__main__":
    main()
