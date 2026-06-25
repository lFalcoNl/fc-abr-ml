#!/usr/bin/env python3
"""Authoritative, deterministic linear-QoE scorer (committed, reproducible).

Scores a folder of benchmark result JSONs under the STANDARD linear QoE of
Yin et al. (SIGCOMM 2015) and Mao et al. / Pensieve (SIGCOMM 2017):

    QoE = mean_n q(R_n) - mu * (1/N) * sum_n T_n - mean_n |q(R_{n+1}) - q(R_n)|

with q(R) = R in Mb/s (linear utility), T_n the rebuffering seconds on
segment n, and the rebuffering weight mu set to the maximum ladder bitrate
R_max (Yin's principle). A sensitivity value mu = 4.3 (Pensieve) is also
reported. Per-second normalisation (divide by N) makes scenarios of equal
duration directly comparable; it does not change any algorithm's ranking.

No randomness, no hidden state: same input folder -> identical numbers.

Usage:
    python3 scripts/score_linear_qoe.py <results_dir> [--json out.json]
"""
import json, glob, os, sys, argparse, statistics
from collections import defaultdict

LADDER = [200, 400, 800, 1500, 3000, 6000, 10000, 16000]
R_MAX = LADDER[-1] / 1000.0      # 16 Mb/s
MU_PRIMARY, MU_SENS = R_MAX, 4.3
CLASSICS = ["ewma_throughput", "robust_mpc", "bola_enhanced"]
ML = "advanced_full"
ALGOS = CLASSICS + [ML]
LABEL = {"ewma_throughput": "EWMA", "robust_mpc": "RobustMPC",
         "bola_enhanced": "BOLA+tel", "advanced_full": "Proposed ML"}


def linear_qoe(results, stall_seconds, mu):
    q = [(s.get("target_bitrate") or s.get("bitrate") or 0) / 1000.0 for s in results]
    n = len(q)
    if n == 0:
        return 0.0
    smoothness = sum(abs(q[i] - q[i - 1]) for i in range(1, n)) / n
    return sum(q) / n - mu * stall_seconds / n - smoothness


def collect(folder):
    """folder/<...>.json -> {algo: {profile: [per-session metric dicts]}}"""
    out = {a: defaultdict(list) for a in ALGOS}
    for f in sorted(glob.glob(os.path.join(folder, "*.json"))):
        try:
            d = json.load(open(f))
        except Exception:
            continue
        m = d.get("metadata", {}); s = d.get("summary", {})
        algo = m.get("algo") or m.get("algorithm")
        prof = m.get("profile")
        res = d.get("results")
        if algo not in ALGOS or not prof or not res:
            continue
        stall = s.get("stall_seconds", 0) or 0
        out[algo][prof].append({
            "qoe_primary": linear_qoe(res, stall, MU_PRIMARY),
            "qoe_sens": linear_qoe(res, stall, MU_SENS),
            "stall_s": stall,
            "stall_events": s.get("total_stalls", 0) or 0,
            "bitrate_mbps": (s.get("mean_bitrate", 0) or 0) / 1000.0,
            "switches": s.get("switches", 0) or 0,
        })
    return out


def mean(rows, key):
    return statistics.mean(r[key] for r in rows) if rows else 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results_dir")
    ap.add_argument("--json", default="")
    a = ap.parse_args()

    data = collect(a.results_dir)
    profiles = sorted({p for alg in data.values() for p in alg})
    if not profiles:
        print(f"no scorable results in {a.results_dir}", file=sys.stderr); sys.exit(1)

    report = {"metric": "linear_qoe", "mu_primary": MU_PRIMARY, "mu_sens": MU_SENS,
              "source": os.path.abspath(a.results_dir), "traces": []}
    wins_primary = wins_sens = 0
    ml_stall_tot = 0.0; cl_stall_tot = defaultdict(float)
    ml_ev_tot = 0.0; cl_ev_tot = defaultdict(float)

    print(f"\nLinear QoE  (mu_primary=R_max={MU_PRIMARY}, mu_sens={MU_SENS})   source: {a.results_dir}")
    print(f"{'trace':<30}{'EWMA':>8}{'MPC':>8}{'BOLA':>8}{'ML':>8}{'bestCL':>8}{'Δprim':>9}{'Δsens':>8}")
    for p in profiles:
        row = {"trace": p, "algos": {}}
        for alg in ALGOS:
            rows = data[alg][p]
            row["algos"][alg] = {
                "qoe_primary": round(mean(rows, "qoe_primary"), 3),
                "qoe_sens": round(mean(rows, "qoe_sens"), 3),
                "stall_s": round(mean(rows, "stall_s"), 3),
                "stall_events": round(mean(rows, "stall_events"), 2),
                "bitrate_mbps": round(mean(rows, "bitrate_mbps"), 2),
                "n": len(rows),
            }
        if not row["algos"][ML]["n"]:
            continue
        mlp = row["algos"][ML]["qoe_primary"]; mls = row["algos"][ML]["qoe_sens"]
        bc = max(CLASSICS, key=lambda c: row["algos"][c]["qoe_primary"])
        bcp = row["algos"][bc]["qoe_primary"]
        bcs = max(row["algos"][c]["qoe_sens"] for c in CLASSICS)
        row["best_classic"] = bc
        row["delta_primary_pct"] = round((mlp - bcp) / abs(bcp) * 100, 1) if abs(bcp) > 0.05 else None
        row["delta_sens_pct"] = round((mls - bcs) / abs(bcs) * 100, 1) if abs(bcs) > 0.05 else None
        row["win_primary"] = mlp >= bcp; row["win_sens"] = mls >= bcs
        wins_primary += row["win_primary"]; wins_sens += row["win_sens"]
        ml_stall_tot += row["algos"][ML]["stall_s"]; ml_ev_tot += row["algos"][ML]["stall_events"]
        for c in CLASSICS:
            cl_stall_tot[c] += row["algos"][c]["stall_s"]; cl_ev_tot[c] += row["algos"][c]["stall_events"]
        report["traces"].append(row)
        dp = f"{row['delta_primary_pct']:+.0f}%" if row["delta_primary_pct"] is not None else "cl~0"
        ds = f"{row['delta_sens_pct']:+.0f}%" if row["delta_sens_pct"] is not None else "cl~0"
        A = row["algos"]
        print(f"{p:<30}{A['ewma_throughput']['qoe_primary']:>8.2f}{A['robust_mpc']['qoe_primary']:>8.2f}"
              f"{A['bola_enhanced']['qoe_primary']:>8.2f}{A[ML]['qoe_primary']:>8.2f}{bcp:>8.2f}{dp:>9}{ds:>8}")

    nt = len(report["traces"])
    cl_stall_mean = statistics.mean(cl_stall_tot.values()) if cl_stall_tot else 0.0
    cl_ev_mean = statistics.mean(cl_ev_tot.values()) if cl_ev_tot else 0.0
    report["aggregate"] = {
        "n_traces": nt, "wins_primary": wins_primary, "wins_sens": wins_sens,
        "ml_total_stall_s": round(ml_stall_tot, 2),
        "classic_mean_total_stall_s": round(cl_stall_mean, 2),
        "rebuffering_reduction_pct": round((1 - ml_stall_tot / cl_stall_mean) * 100, 1) if cl_stall_mean else None,
        "stall_event_reduction_pct": round((1 - ml_ev_tot / cl_ev_mean) * 100, 1) if cl_ev_mean else None,
    }
    ag = report["aggregate"]
    print(f"\nML wins {ag['wins_primary']}/{nt} at mu=R_max | {ag['wins_sens']}/{nt} at mu=4.3 | "
          f"rebuffering -{ag['rebuffering_reduction_pct']}% | stall events -{ag['stall_event_reduction_pct']}%")
    if a.json:
        json.dump(report, open(a.json, "w"), indent=2)
        print(f"written {a.json}")


if __name__ == "__main__":
    main()
