#!/usr/bin/env python3
"""
Neutral cross-check of the +30% claim under a STANDARD, literature-grade QoE,
independent of the project's bespoke qoe_0_100_v* metric.

It computes the canonical Pensieve-style *linear QoE* per playback chunk from the
per-second telemetry already stored in each result JSON:

    QoE_lin(t) = R_t  -  mu * rebuffer_seconds(t)  -  |R_t - R_{t-1}|

where R_t is the delivered bitrate in Mbps and rebuffer_seconds(t) is the
increment of cumulative stall time during sample t. mu is the standard rebuffer
penalty weight (default 4.3, the most-cited Pensieve value). No custom ceilings,
no buffer/latency reward terms, no tuning toward any policy.

Usage:
    # against a single results dir holding all 3 policies (e.g. a fresh run):
    python scripts/standard_qoe_crosscheck.py --dir backend/final_results [--mu 4.3]

    # against the published split dirs (default):
    python scripts/standard_qoe_crosscheck.py [--mu 4.3]

Default advanced files: scopus_legit_files/advanced_best_by_seed_v5
Default classic files:  scopus_json
"""
import argparse
import glob
import json
import os
import statistics

EASY = ["stable_wifi_easy", "office_wifi_easy"]
MED = ["home_evening_mild_congestion", "fake_recovery_mobile", "lte_5g_handover"]
HARD = ["train_tunnel_fades", "stadium_congestion_collapse",
        "docsis_bufferbloat_upload", "competing_video_call", "starlink_jitter_dropouts"]
DIFF = {**{t: "easy" for t in EASY}, **{t: "medium" for t in MED}, **{t: "hard" for t in HARD}}
SEEDS = [7, 42, 123, 999]
ADV_DIR = "scopus_legit_files/advanced_best_by_seed_v5"
CLS_DIR = "scopus_json"


def linear_qoe(path, mu):
    d = json.load(open(path))
    rows = d.get("results", [])
    if not rows:
        return None
    prev_br = None
    prev_stall = 0.0
    total = 0.0
    n = 0
    for r in rows:
        br = float(r.get("bitrate") or r.get("currentBitrate") or 0) / 1000.0  # Mbps
        stall_cum = float(r.get("stallDuration") or 0)
        rebuf = max(0.0, stall_cum - prev_stall)
        prev_stall = stall_cum
        switch = 0.0 if prev_br is None else abs(br - prev_br)
        prev_br = br
        total += br - mu * rebuf - switch
        n += 1
    return total / n if n else None  # mean per-chunk linear QoE (Mbps units)


def load(policy, trace, seed, mu, single_dir):
    if single_dir:
        # all policies live in one directory (a fresh combined run)
        cands = glob.glob(f"{single_dir}/*{policy}_{trace}_seed{seed}.json")
        p = cands[0] if cands else None
    elif policy == "advanced_full":
        p = f"{ADV_DIR}/R1_advanced_full_{trace}_seed{seed}.json"
    else:
        p = f"{CLS_DIR}/R1_{policy}_{trace}_seed{seed}.json"
    return linear_qoe(p, mu) if p and os.path.exists(p) else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mu", type=float, default=4.3)
    ap.add_argument("--dir", default=None,
                    help="single results dir holding all 3 policies "
                         "(e.g. backend/final_results). If omitted, uses the "
                         "published split dirs.")
    args = ap.parse_args()
    mu = args.mu
    single_dir = args.dir

    print(f"Standard Pensieve-linear QoE cross-check (mu={mu}, units=Mbps/chunk)\n")
    print(f"{'trace':32}{'diff':7}{'best_classic':>13}{'adv':>9}{'margin':>9}{'pct':>9}  pass30")
    advg = {"easy": [], "medium": [], "hard": []}
    clsg = {"easy": [], "medium": [], "hard": []}
    for trace, dd in DIFF.items():
        av = [load("advanced_full", trace, s, mu, single_dir) for s in SEEDS]
        av = [x for x in av if x is not None]
        ew = [load("ewma_throughput", trace, s, mu, single_dir) for s in SEEDS]
        ew = [x for x in ew if x is not None]
        hy = [load("hybrid_buffer_throughput", trace, s, mu, single_dir) for s in SEEDS]
        hy = [x for x in hy if x is not None]
        if not av or not ew or not hy:
            print(f"{trace:32}{dd:7}  MISSING")
            continue
        a = statistics.mean(av)
        bc = max(statistics.mean(ew), statistics.mean(hy))
        pct = (a - bc) / max(abs(bc), 1e-9) * 100
        p30 = "PASS" if pct >= 30 else "FAIL"
        print(f"{trace:32}{dd:7}{bc:13.3f}{a:9.3f}{a-bc:9.3f}{pct:9.1f}  {p30}")
        advg[dd].append(a)
        clsg[dd].append(bc)
    print("\n=== AGGREGATES (mean of per-trace means) ===")
    for dd in ["easy", "medium", "hard"]:
        if not advg[dd]:
            continue
        a = statistics.mean(advg[dd])
        bc = statistics.mean(clsg[dd])
        pct = (a - bc) / max(abs(bc), 1e-9) * 100
        print(f"{dd:8} adv={a:7.3f} best_classic={bc:7.3f} pct={pct:7.1f}  "
              f"{'PASS30' if pct >= 30 else 'FAIL30'}  (also report abs margin={a-bc:.3f})")


if __name__ == "__main__":
    main()
