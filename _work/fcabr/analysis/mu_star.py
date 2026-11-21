"""
mu_star.py -- P1(c) / shared with P2(c): the price-of-guarantee crossover pair.

mu*_sim   : rebuffer weight at which FC-ABR(H1 headline) overtakes trained Pensieve
            in the SIMULATOR (seed 999). Read from the frozen metric_sensitivity mu-sweep
            (metric_sensitivity_mu16.txt), exact linear interpolation between the two
            bracketing grid points, plus the coarse grid threshold.
mu*_browser: same crossover in the real BROWSER, computed from the frozen calib2 campaign
            sessions on the reserved held-out seeds {13,37,71,91}, ALL 10 profiles, using
            the committed linear-QoE formula. No new runs.

Reads only frozen files. Writes _work/fcabr/analysis/results/mu_star.json.
"""
from __future__ import annotations
import json, os, glob, statistics

_HERE = os.path.dirname(os.path.abspath(__file__))
_FCABR = os.path.dirname(_HERE)
_CAMP = os.path.join(_FCABR, "browser", "calib2", "campaign_results")

RESERVED = {13, 37, 71, 91}
PROFILES = ["office_wifi_easy", "stable_wifi_easy", "fake_recovery_mobile",
            "home_evening_mild_congestion", "lte_5g_handover", "wifi_roam_congested_ap",
            "dsl_crosstalk_retrain", "stadium_congestion_collapse",
            "starlink_obstruction_cluster", "train_tunnel_fades"]


# ---------- sim crossover from the frozen mu-sweep ------------------------- #
# frozen rows of metric_sensitivity_mu16.txt (seed 999, headline H1 vs Pensieve)
SIM_SWEEP = [  # (mu, fcabr_H1, pensieve)
    (4.3, 4.849, 5.182), (6.0, 4.804, 5.054), (8.0, 4.752, 4.903),
    (10.0, 4.699, 4.753), (12.0, 4.646, 4.602), (15.0, 4.567, 4.376),
    (16.0, 4.541, 4.301), (20.0, 4.435, 3.999),
]


def sim_mu_star():
    grid = None
    exact = None
    for (m0, f0, p0), (m1, f1, p1) in zip(SIM_SWEEP, SIM_SWEEP[1:]):
        d0, d1 = f0 - p0, f1 - p1  # fcabr - pensieve
        if d0 < 0 <= d1:  # sign change (pensieve leads -> fcabr leads)
            grid = m1
            # linear interpolation of the crossover of (fcabr-pensieve)=0
            exact = m0 + (m1 - m0) * (-d0) / (d1 - d0)
            break
    return {"mu_star_sim_grid": grid, "mu_star_sim_exact": round(exact, 3) if exact else None,
            "bracket": [SIM_SWEEP[SIM_SWEEP.index((10.0, 4.699, 4.753))],
                        SIM_SWEEP[SIM_SWEEP.index((12.0, 4.646, 4.602))]]}


# ---------- browser crossover from frozen campaign sessions ---------------- #
def linear_qoe_terms(res, stall):
    """Return (bitrate_minus_smooth, stall_per_tick) so QoE(mu)=term0 - mu*term1.
    Matches scripts/score_linear_qoe.py exactly."""
    q = [(s.get("target_bitrate") or s.get("bitrate") or 0) / 1000.0 for s in res]
    n = len(q)
    if n == 0:
        return 0.0, 0.0
    smoothness = sum(abs(q[i] - q[i - 1]) for i in range(1, n)) / n
    return sum(q) / n - smoothness, stall / n


def load_algo_terms(algo):
    """Per-profile mean of (C_session, D_session) over reserved seeds. Returns
    dict profile -> (C_bar, D_bar, n) and the overall unweighted-over-profiles (C, D)."""
    per_prof = {}
    for pr in PROFILES:
        Cs, Ds = [], []
        for sd in sorted(RESERVED):
            fs = glob.glob(os.path.join(_CAMP, f"R*_{algo}_{pr}_seed{sd}.json"))
            fs = [x for x in fs if "fcabr_dec" not in x]
            if not fs:
                continue
            d = json.load(open(fs[0]))
            stall = d.get("summary", {}).get("stall_seconds", 0) or 0
            C, D = linear_qoe_terms(d.get("results", []), stall)
            Cs.append(C); Ds.append(D)
        if Cs:
            per_prof[pr] = (statistics.mean(Cs), statistics.mean(Ds), len(Cs))
    C = statistics.mean(v[0] for v in per_prof.values())
    D = statistics.mean(v[1] for v in per_prof.values())
    return per_prof, C, D


def browser_mu_star():
    _, C_fc, D_fc = load_algo_terms("fcabr")
    _, C_pen, D_pen = load_algo_terms("pensieve_trained")
    # QoE_fc(mu)=C_fc - mu*D_fc ; QoE_pen(mu)=C_pen - mu*D_pen ; solve equal
    denom = D_pen - D_fc
    mu_star = (C_pen - C_fc) / denom if denom != 0 else None
    # verification: reproduce frozen score_heldout aggregate at mu=16
    q_fc_16 = C_fc - 16.0 * D_fc
    q_pen_16 = C_pen - 16.0 * D_pen
    return {
        "mu_star_browser": round(mu_star, 3) if mu_star else None,
        "coeffs": {"fcabr": {"C": round(C_fc, 6), "D": round(D_fc, 6)},
                   "pensieve_trained": {"C": round(C_pen, 6), "D": round(D_pen, 6)}},
        "verify_at_mu16": {
            "fcabr_qoe16_reconstructed": round(q_fc_16, 3),
            "fcabr_qoe16_frozen_score_heldout": 3.878,
            "pensieve_qoe16_reconstructed": round(q_pen_16, 3),
            "pensieve_qoe16_frozen_score_heldout": 5.120,
            "fcabr_residual": round(abs(q_fc_16 - 3.878), 4),
            "pensieve_residual": round(abs(q_pen_16 - 5.120), 4),
            "reproduces_frozen": abs(q_fc_16 - 3.878) < 0.01 and abs(q_pen_16 - 5.120) < 0.01,
        },
    }


def main():
    out = {"sim": sim_mu_star(), "browser": browser_mu_star(),
           "seeds": {"sim": 999, "browser_reserved": sorted(RESERVED)},
           "note": "mu*_sim = crossover of FC-ABR(H1 headline) and Pensieve mean linear "
                   "QoE in the simulator; mu*_browser = same in the real browser. The gap "
                   "mu*_browser - mu*_sim is the metric-space price of the guarantee."}
    os.makedirs(os.path.join(_HERE, "results"), exist_ok=True)
    p = os.path.join(_HERE, "results", "mu_star.json")
    json.dump(out, open(p, "w"), indent=2)
    print(json.dumps(out, indent=2))
    print("wrote", p)


if __name__ == "__main__":
    main()
