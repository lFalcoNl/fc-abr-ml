"""
metric_robustness.py -- how stall-aware must the QoE metric be before FC-ABR
overtakes each browser baseline? Sensitivity analysis on the decisive held-out
campaign, reported ALONGSIDE the primary linear QoE (not a replacement).

Reuses the committed scorer's linear_qoe verbatim, so mu=4.3 and mu=16 reproduce
the published numbers exactly. Adds: the full mu-sweep (mu is the stall weight),
parameter-free stall metrics (rebuffer ratio, stall frequency), and a log-utility
lens. Every controller and scenario is included. See preregistration
p9_metric_robustness.md.
"""

from __future__ import annotations

import json
import math
import os
import statistics
import sys
from collections import defaultdict

_ROOT = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming"
sys.path.insert(0, os.path.join(_ROOT, "scripts"))
from score_linear_qoe import linear_qoe, R_MAX  # noqa: E402  reuse committed scorer

CAMPAIGN = os.path.join(_ROOT, "_work/fcabr/browser/calib2/score_heldout")
MU_GRID = [4.3, 8.0, 12.0, 16.0, 20.0, 25.0, 30.0, 40.0]
R_MIN_KBPS = 200.0
DURATION_S = 120.0


def log_qoe(results, stall_seconds, mu):
    """Yin 2015 log-utility variant: q(R) = log(R/R_min). mu in log-utility units."""
    q = [math.log((s.get("target_bitrate") or s.get("bitrate") or R_MIN_KBPS) / R_MIN_KBPS)
         for s in results]
    n = len(q)
    if n == 0:
        return 0.0
    smooth = sum(abs(q[i] - q[i - 1]) for i in range(1, n)) / n
    return sum(q) / n - mu * stall_seconds / n - smooth


def session_metrics(path):
    d = json.load(open(path))
    res = d.get("results")
    s = d.get("summary", {})
    if not res:
        return None
    stall = s.get("stall_seconds", 0) or 0
    events = s.get("total_stalls", 0) or 0
    play_time = res[-1].get("videoTime", 0) or 0  # final media position
    lin = {mu: linear_qoe(res, stall, mu) for mu in MU_GRID}
    logq = {mu: log_qoe(res, stall, mu) for mu in MU_GRID}
    reb_ratio = stall / (stall + play_time) if (stall + play_time) > 0 else 0.0
    stall_freq = events / (DURATION_S / 60.0)
    return {"lin": lin, "log": logq, "rebuf_ratio": reb_ratio, "stall_freq": stall_freq,
            "stall_s": stall}


def label(fn):
    # R1_<algo>_<profile>_seed<seed>.json ; algo may contain underscores
    base = fn[3:].rsplit("_seed", 1)[0]
    return base


def main():
    files = [f for f in os.listdir(CAMPAIGN) if f.endswith(".json") and f.startswith("R1_")]
    # algo is the leading token(s) before the profile; recover via known profiles
    PROFILES = ["office_wifi_easy", "stable_wifi_easy", "home_evening_mild_congestion",
                "fake_recovery_mobile", "lte_5g_handover", "wifi_roam_congested_ap",
                "stadium_congestion_collapse", "starlink_obstruction_cluster",
                "dsl_crosstalk_retrain", "train_tunnel_fades"]
    per_algo = defaultdict(list)
    for fn in files:
        stem = fn[3:].rsplit("_seed", 1)[0]
        prof = next((p for p in PROFILES if stem.endswith(p)), None)
        if not prof:
            continue
        algo = stem[: -(len(prof) + 1)]
        m = session_metrics(os.path.join(CAMPAIGN, fn))
        if m:
            per_algo[algo].append(m)

    algos = sorted(per_algo, key=lambda a: -statistics.mean(x["lin"][16.0] for x in per_algo[a]))
    n_by = {a: len(per_algo[a]) for a in algos}

    def agg(a, f):
        return statistics.mean(f(x) for x in per_algo[a])

    print(f"sessions per controller: {n_by}\n")
    print("LINEAR QoE vs stall weight mu  (browser held-out {13,37,71,91}, n per controller above)")
    hdr = f"{'controller':22s} " + " ".join(f"mu{int(mu) if mu==int(mu) else mu:>5}" for mu in MU_GRID)
    print(hdr)
    for a in algos:
        row = " ".join(f"{agg(a, lambda x: x['lin'][mu]):>7.2f}" for mu in MU_GRID)
        print(f"{a:22s} {row}")

    # crossover: smallest mu at which fcabr's mean linear QoE >= each competitor's
    fc = "fcabr"
    print("\nSmallest mu where FC-ABR mean linear QoE overtakes each competitor (browser):")
    fc_by_mu = {mu: agg(fc, lambda x: x["lin"][mu]) for mu in MU_GRID}
    for a in algos:
        if a == fc:
            continue
        a_by_mu = {mu: agg(a, lambda x: x["lin"][mu]) for mu in MU_GRID}
        cross = next((mu for mu in MU_GRID if fc_by_mu[mu] >= a_by_mu[mu]), None)
        print(f"  vs {a:22s}: {'mu >= '+str(cross) if cross else 'never within tested range (<= 40)'}")

    print("\nParameter-free stall metrics (lower is better), browser held-out:")
    print(f"{'controller':22s} {'rebuf_ratio':>12s} {'stalls/min':>11s} {'total_stall_s':>13s}")
    for a in algos:
        print(f"{a:22s} {agg(a, lambda x: x['rebuf_ratio']):>12.4f} "
              f"{agg(a, lambda x: x['stall_freq']):>11.3f} {agg(a, lambda x: x['stall_s']):>13.2f}")

    print("\nLOG-utility QoE vs mu (secondary lens, log-utility units):")
    print(hdr)
    for a in algos:
        row = " ".join(f"{agg(a, lambda x: x['log'][mu]):>7.2f}" for mu in MU_GRID)
        print(f"{a:22s} {row}")

    out = {
        "source": CAMPAIGN, "n_by_controller": n_by, "mu_grid": MU_GRID,
        "linear_qoe": {a: {str(mu): round(agg(a, lambda x: x["lin"][mu]), 4) for mu in MU_GRID} for a in algos},
        "log_qoe": {a: {str(mu): round(agg(a, lambda x: x["log"][mu]), 4) for mu in MU_GRID} for a in algos},
        "rebuf_ratio": {a: round(agg(a, lambda x: x["rebuf_ratio"]), 4) for a in algos},
        "stall_freq_per_min": {a: round(agg(a, lambda x: x["stall_freq"]), 4) for a in algos},
        "total_stall_s": {a: round(agg(a, lambda x: x["stall_s"]), 2) for a in algos},
    }
    with open(os.path.join(os.path.dirname(__file__), "metric_robustness.json"), "w") as fh:
        json.dump(out, fh, indent=2)
    print("\nwrote metric_robustness.json")


if __name__ == "__main__":
    main()
