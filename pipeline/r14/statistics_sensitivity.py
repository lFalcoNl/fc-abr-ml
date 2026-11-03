#!/usr/bin/env python3
"""R14 statistics audit, proposed robustness tool: for every registered test of a look, the registered one-sided
percentile-bootstrap p (common.clustered_bootstrap, verbatim port) next to three reference tests of the same paired,
recording-clustered mean difference: the basic (centred) bootstrap p, a cluster sign-flip randomisation p (exact for the
paired design under the sharp null) and a cluster-robust t p. Read-only; new file (pipeline/r14, R14 audit).

    python pipeline/r14/statistics_sensitivity.py ROWS.jsonl --claim partb|r13 [--slot real|m] [--seed 9950]
        [--alpha 0.05] [--check LOOK.json]

ROWS.jsonl: rows {"name", <slot>: {policy: {metric: value}}} (RP9/RP10 rows: slot "real" or "sim"; simulator rows:
slot "m"); the ML is slot label "ml" (browser) or "ml_s0".."ml_s4" (simulator: each seed and their mean are units).
--check compares the registered column with a look file's "comparators" block (browser looks) and exits non-zero on a
mismatch. Example (RP9's burned week, reproduces look3.json exactly):
    python pipeline/r14/statistics_sensitivity.py pipeline/p9_runs/sealed_rp9/rows_look3.jsonl --claim partb \
        --seed 9950 --alpha 0.04518 --check pipeline/p9_runs/sealed_rp9/look3.json
"""
from __future__ import annotations

import argparse
import json
import sys

import numpy as np
from scipy.stats import t as tdist

BOOT = 10000
CLAIMS = {
    "partb": dict(comps=("ttp_mpc", "ttp_mpc6", "mpc", "robustmpc", "bola", "pensieve_puffer"),
                  sup=("qoe_lin", "rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled"),
                  ni={"startup_s": (0.10, 0.25), "bitrate_mbps": (0.02, 0.0)},
                  higher={"qoe_lin": True, "bitrate_mbps": True}),
    "r13": dict(comps=("fugu", "bba", "mpc", "robustmpc", "bola", "pensieve_puffer"),
                sup=("qoe_lin", "rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled", "p1203"),
                ni={"startup_s": (0.10, 0.25), "bitrate_mbps": (0.02, 0.0), "ssim_db": (0.0, 0.2)},
                higher={"qoe_lin": True, "bitrate_mbps": True, "ssim_qoe": True, "p1203": True, "ssim_db": True}),
}


def registered(diff: np.ndarray, clusters: list[str], ni_margin: float, alpha: float, seed: int):
    """Verbatim port of pipeline/common.py:230-244 (clustered_bootstrap); also returns the resampled means."""
    ids = sorted(set(clusters))
    idx = {c: np.flatnonzero(np.array(clusters) == c) for c in ids}
    sums = np.array([diff[idx[c]].sum() for c in ids])
    cnts = np.array([len(idx[c]) for c in ids])
    rng = np.random.default_rng(seed)
    pick = rng.integers(0, len(ids), size=(BOOT, len(ids)))
    means = sums[pick].sum(1) / cnts[pick].sum(1)
    obs = float(diff.mean())
    lo, hi = np.quantile(means, [alpha / 2, 1 - alpha / 2])
    p_sup = (1 + int(np.sum(means <= 0.0))) / (BOOT + 1)
    p_ni = (1 + int(np.sum(means <= -ni_margin))) / (BOOT + 1)
    return obs, float(lo), float(hi), p_sup, p_ni, means, sums, cnts


def references(obs: float, means: np.ndarray, sums: np.ndarray, cnts: np.ndarray, h0: float, seed: int) -> dict:
    """Basic bootstrap p, cluster sign-flip p and cluster-robust t p for H1: mean > h0 (h0 = 0 or -margin)."""
    g, n = len(sums), int(cnts.sum())
    p_basic = (1 + int(np.sum(means - obs >= obs - h0))) / (BOOT + 1)
    rng = np.random.default_rng(seed + 7)
    centred = sums - h0 * cnts
    stat = (rng.choice([-1.0, 1.0], size=(BOOT, g)) * centred).sum(1) / n
    p_flip = (1 + int(np.sum(stat >= centred.sum() / n))) / (BOOT + 1)
    e = sums - obs * cnts
    se = float(np.sqrt(g / (g - 1) * np.sum(e ** 2)) / n)
    p_t = float(tdist.sf((obs - h0) / se, g - 1)) if se > 0 else (0.0 if obs > h0 else 1.0)
    return {"p_basic": p_basic, "p_flip": p_flip, "p_t": p_t, "se_cluster": se, "n_clusters": g}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("rows")
    ap.add_argument("--claim", choices=sorted(CLAIMS), required=True)
    ap.add_argument("--slot", default="real")
    ap.add_argument("--ml", default="ml")
    ap.add_argument("--seed", type=int, default=9950)
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--check")
    a = ap.parse_args()
    c = CLAIMS[a.claim]
    rows = [json.loads(x) for x in open(a.rows) if x.strip()]
    cl = [r["name"].split("#")[0] for r in rows]
    check = json.load(open(a.check)) if a.check else None
    if check is not None and "real" in check:
        check = check["real"]
    bad = 0
    print(f"{len(rows)} windows, {len(set(cl))} recordings; seed {a.seed}; level {a.alpha}")
    print(f"{'comp':16s}{'metric':16s}{'diff':>10s}{'margin':>8s}{'p_reg':>8s}{'p_basic':>8s}{'p_flip':>8s}{'p_t':>8s}  "
          f"{'basic/reg':>9s}{'flip/reg':>9s} pass_reg pass_flip")
    for comp in c["comps"]:
        for m in c["sup"] + tuple(c["ni"]):
            ml = np.array([r[a.slot][a.ml][m] for r in rows])
            b = np.array([r[a.slot][comp][m] for r in rows])
            diff = (ml - b) if c["higher"].get(m) else (b - ml)
            margin = max(c["ni"][m][0] * abs(b.mean()), c["ni"][m][1]) if m in c["ni"] else 0.0
            obs, lo, hi, p_sup, p_ni, means, sums, cnts = registered(diff, cl, margin, a.alpha, a.seed)
            p_reg = p_ni if m in c["ni"] else p_sup
            ref = references(obs, means, sums, cnts, -margin, a.seed)
            if check is not None:
                reg = check["comparators"][comp]["tests"][m]
                dev = max(abs(reg["p"] - p_reg), abs(reg["diff"] - obs), abs(reg["ci"][0] - lo), abs(reg["ci"][1] - hi))
                bad += dev > 1e-9
            print(f"{comp:16s}{m:16s}{obs:+10.5f}{margin:8.4f}{p_reg:8.4f}{ref['p_basic']:8.4f}{ref['p_flip']:8.4f}"
                  f"{ref['p_t']:8.4f}  {ref['p_basic'] / p_reg:9.2f}{ref['p_flip'] / p_reg:9.2f} "
                  f"{str(p_reg < a.alpha and obs > -margin):>8s} {str(ref['p_flip'] < a.alpha and obs > -margin):>9s}")
    if check is not None:
        print(f"registered column vs {a.check}: {'OK, exact' if bad == 0 else f'{bad} MISMATCHES'}")
        sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
