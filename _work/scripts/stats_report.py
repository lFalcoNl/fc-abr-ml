#!/usr/bin/env python3
"""Defensible statistics for the ABR paper: advanced_full vs each classic.

Computes, on the cited Pensieve/Yin LOG QoE (R_min=200, mu=4.3) AND on stall
seconds, over BOTH suites:
  - REAL held-out  : backend/realsuite_results/R1_*.json   (keyed per profile)
  - SYNTHETIC multi : backend/final_results/*.json          (keyed per profile,seed)

For each classic baseline it reports:
  - n paired scenarios
  - mean(advanced_full - classic) log-QoE  with a 95% bootstrap CI
  - paired Wilcoxon signed-rank p-value (two-sided)
  - same for stall-seconds (lower is better)
and applies Benjamini-Hochberg FDR across the family of QoE tests.

Scoring is byte-identical to _work/scripts/goal_check.py so numbers agree.
NO fabrication: a scenario only enters a pairing if BOTH algos produced a
valid result file. Missing data is reported, never imputed.
"""
import json, glob, math, statistics, os, sys
from collections import defaultdict

R_MIN = 200.0
MU = 4.3
CLASSICS = ["ewma_throughput", "bola", "robust_mpc_tel"]
ML = "advanced_full"

try:
    import numpy as np
except Exception:
    print("ERROR: numpy required (use .venv-ml/bin/python3)"); sys.exit(1)
try:
    from scipy.stats import wilcoxon
    HAVE_SCIPY = True
except Exception:
    HAVE_SCIPY = False


def per_algo(results, stall):
    """log-QoE of the CHOSEN quality (target bitrate first), matching goal_check."""
    brs = [float(r.get('target_bitrate') or r.get('bitrate') or 0) for r in results]
    brs = [b for b in brs if b > 0]
    if not brs:
        return None
    n = len(brs)
    logs = [math.log(b / R_MIN) for b in brs]
    log_util = statistics.mean(logs)
    log_sw = sum(abs(logs[i] - logs[i-1]) for i in range(1, n)) / n
    log_qoe = log_util - MU * stall / n - log_sw
    return {'log': log_qoe, 'stall': float(stall), 'br': statistics.mean(brs) / 1000.0}


def load(glob_pat, key_fields):
    """Return {scenario_key: {algo: per_algo}} from a results glob."""
    res = defaultdict(dict)
    for f in glob.glob(glob_pat):
        try:
            d = json.load(open(f))
        except Exception:
            continue
        m = d.get('metadata', {}); s = d.get('summary', {})
        algo = m.get('algo') or m.get('algorithm')
        prof = m.get('profile')
        if not algo or not prof:
            continue
        seed = m.get('seed')
        key = prof if key_fields == ('profile',) else (prof, seed)
        a = per_algo(d.get('results', []), float(s.get('stall_seconds') or 0))
        if a:
            res[key][algo] = a
    return res


def bootstrap_ci(diffs, iters=10000, alpha=0.05, seed=12345):
    if len(diffs) < 2:
        return (float('nan'), float('nan'))
    rng = np.random.default_rng(seed)
    arr = np.asarray(diffs, float)
    boot = rng.choice(arr, size=(iters, len(arr)), replace=True).mean(axis=1)
    lo = float(np.percentile(boot, 100 * alpha / 2))
    hi = float(np.percentile(boot, 100 * (1 - alpha / 2)))
    return (lo, hi)


def paired(res, metric, higher_better=True):
    """Return {classic: dict(n, mean_diff, ci, p)} for ML vs each classic on metric."""
    out = {}
    for c in CLASSICS:
        adv, cls = [], []
        for key, a in sorted(res.items(), key=lambda kv: str(kv[0])):
            if ML in a and c in a:
                adv.append(a[ML][metric]); cls.append(a[c][metric])
        if not adv:
            out[c] = None
            continue
        diffs = [x - y for x, y in zip(adv, cls)]      # ML - classic
        mean_d = statistics.mean(diffs)
        ci = bootstrap_ci(diffs)
        p = float('nan')
        if HAVE_SCIPY and len(diffs) >= 1 and any(d != 0 for d in diffs):
            try:
                p = float(wilcoxon(adv, cls, zero_method='wilcox', correction=False,
                                   alternative='two-sided').pvalue)
            except Exception:
                p = float('nan')
        out[c] = {'n': len(diffs), 'mean_diff': mean_d, 'ci': ci, 'p': p,
                  'wins': sum(1 for d in diffs if (d > 0) == higher_better),
                  'med_adv': statistics.median(adv), 'med_cls': statistics.median(cls)}
    return out


def bh_fdr(pvals):
    """Benjamini-Hochberg adjusted p-values for a dict {name: p}."""
    items = [(k, v) for k, v in pvals.items() if v == v]   # drop nan
    m = len(items)
    if not m:
        return {}
    items.sort(key=lambda kv: kv[1])
    adj = {}
    prev = 1.0
    for i in range(m - 1, -1, -1):
        k, p = items[i]
        val = min(prev, p * m / (i + 1))
        adj[k] = val; prev = val
    return adj


def report(title, res):
    print("=" * 78)
    print(title)
    print("=" * 78)
    if not res:
        print("  (no results found)\n"); return
    nscen = len(res)
    print(f"  scenarios with data: {nscen}\n")
    qoe = paired(res, 'log', higher_better=True)
    stall = paired(res, 'stall', higher_better=False)   # ML wants <= stall
    pvals = {c: qoe[c]['p'] for c in CLASSICS if qoe[c]}
    adjp = bh_fdr(pvals)
    print("  LOG-QoE  (advanced_full - classic; positive => ML better)")
    print("  %-16s %3s %9s %18s %9s %9s %6s" % (
        "vs classic", "n", "mean dQoE", "95% CI", "p(Wilcox)", "p(BH-FDR)", "ML>cl"))
    for c in CLASSICS:
        r = qoe[c]
        if not r:
            print("  %-16s   no paired data" % c); continue
        ci = r['ci']
        print("  %-16s %3d %+9.3f   [%+.3f, %+.3f] %9s %9s %3d/%d" % (
            c, r['n'], r['mean_diff'], ci[0], ci[1],
            ("%.4f" % r['p']) if r['p'] == r['p'] else "n/a",
            ("%.4f" % adjp.get(c, float('nan'))) if adjp.get(c) == adjp.get(c) else "n/a",
            r['wins'], r['n']))
    print()
    print("  STALL seconds  (advanced_full - classic; NEGATIVE => ML fewer stalls)")
    print("  %-16s %3s %9s %18s %9s" % ("vs classic", "n", "mean dStall", "95% CI", "p(Wilcox)"))
    for c in CLASSICS:
        r = stall[c]
        if not r:
            print("  %-16s   no paired data" % c); continue
        ci = r['ci']
        print("  %-16s %3d %+9.3f   [%+.3f, %+.3f] %9s" % (
            c, r['n'], r['mean_diff'], ci[0], ci[1],
            ("%.4f" % r['p']) if r['p'] == r['p'] else "n/a"))
    print()


if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    os.chdir(root)
    if not HAVE_SCIPY:
        print("WARNING: scipy not installed — Wilcoxon p-values will be n/a.")
        print("         Install with: .venv-ml/bin/pip install scipy\n")
    real = load('backend/realsuite_results/R1_*.json', ('profile',))
    synth = load('backend/final_results/*.json', ('profile', 'seed'))
    report("REAL HELD-OUT SUITE (per-profile, n=10)", real)
    report("SYNTHETIC MULTI-SEED SUITE (per profile,seed)", synth)
    # combined
    combined = {}
    for k, v in real.items():
        combined[("real", k)] = v
    for k, v in synth.items():
        combined[("syn",) + (k if isinstance(k, tuple) else (k,))] = v
    report("COMBINED (real + synthetic, all paired scenarios)", combined)
    print("Notes: paired Wilcoxon signed-rank (two-sided); 95% CI = 10k-sample")
    print("bootstrap of the mean paired difference; BH-FDR across the 3 QoE tests")
    print("per suite. log-QoE = mean log(br/200) - 4.3*stall/n - mean|d log br|.")
