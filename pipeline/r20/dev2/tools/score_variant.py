#!/usr/bin/env python3
"""Scorer for simulator rows of a candidate arm: per-stratum means of the main metrics, and paired differences (candidate - reference) vs R19n and vs each
comparator, with a recording-clustered paired bootstrap CI.  Descriptive development tool (not the registered analysis14 gate).

  python3 score_variant.py CAND.jsonl [--name LABEL] [--half A|B|all] [--ref-dir DIR] [--refs r19n,dashjs_throughput,...] [--b 2000] [--seed 20]
                           [--metrics m1,m2] [--json OUT.json]

CAND.jsonl   rows written by run_variant.sh (one JSON per window; fields i, name, stratum, m{...}).  Globs / comma lists are accepted.
--half       A = even window ids (tuning half), B = odd ids (check half), all = every window present in CAND (default: all).
--ref-dir    directory with the reference rows; default /home/user/desc_work/sim (the committed R19 simulator rows, <key>.s*of4.jsonl); a directory
             written by run_variant.sh (<key>.jsonl) works too.
Only windows present in the candidate AND in the reference are used for a comparison (the count is printed).
Cluster = the recording (row name before '#'); bootstrap resamples recordings within the stratum (pooled: all recordings), B draws, percentile 95% CI;
p_worse = share of bootstrap means on the 'candidate worse' side.  'better' direction per metric is in METRICS.
"""
import argparse, glob, json, sys
import numpy as np

# name -> (row key in m or callable, +1 higher is better / -1 lower is better, print format)
METRICS = {
    "yin_qoe":        ("yin_qoe_bitrate", +1, "{:.1f}"),
    "vmaf_mean":      ("vmaf_mean", +1, "{:.2f}"),
    "vmaf_p5":        ("vmaf_p5", +1, "{:.2f}"),
    "bitrate_kbps":   ("delivered_bitrate_kbps", +1, "{:.1f}"),
    "stall_count":    ("stall_count", -1, "{:.3f}"),
    "stall_s":        ("stall_duration_s", -1, "{:.3f}"),
    "any_stall":      (lambda m: float(m["stall_count"] > 0), -1, "{:.4f}"),
    "rebuffer_ratio": ("rebuffer_ratio", -1, "{:.5f}"),
    "startup_s":      ("startup_time_s", -1, "{:.3f}"),
    "switches":       ("switch_count", -1, "{:.2f}"),
    "ssim_db_change": ("ssim_db_abs_change", -1, "{:.3f}"),
    "total_MB":       (lambda m: m["total_bytes"] / 1e6, -1, "{:.2f}"),
    "p1203":          ("p1203_o46", +1, "{:.3f}"),
}
TAILS = {"startup_s p99": ("startup_s", 99), "stall_s p99": ("stall_s", 99), "stall_s max": ("stall_s", 100), "vmaf_mean p1": ("vmaf_mean", 1)}
REFS = ["r19n", "dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu"]
STRATA = ["slow", "normal", "pooled"]


def load(spec, want=None):
    rows = {}
    for part in spec.split(","):
        for f in sorted(glob.glob(part)):
            for line in open(f):
                r = json.loads(line)
                if want is None or r["i"] in want:
                    rows[r["i"]] = r
    return rows


def load_ref(d, key, want):
    return load(f"{d}/{key}.s*of*.jsonl,{d}/{key}.jsonl", want)


def val(m, spec):
    return float(spec(m)) if callable(spec) else float(m[spec])


def table(rows, ids, names):
    return {n: np.array([val(rows[i]["m"], METRICS[n][0]) for i in ids]) for n in names}


def boot(diff, clusters, b, rng):
    """mean, 95% CI and P(mean<0), P(mean>0) of the paired differences under a cluster bootstrap."""
    u, inv = np.unique(clusters, return_inverse=True)
    s = np.bincount(inv, weights=diff, minlength=len(u))
    c = np.bincount(inv, minlength=len(u)).astype(float)
    ix = rng.integers(0, len(u), size=(b, len(u)))
    means = s[ix].sum(1) / c[ix].sum(1)
    lo, hi = np.percentile(means, [2.5, 97.5])
    return float(diff.mean()), float(lo), float(hi), float((means < 0).mean()), float((means > 0).mean()), len(u)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cand")
    ap.add_argument("--name", default=None)
    ap.add_argument("--half", default="all", choices=["A", "B", "all"])
    ap.add_argument("--ref-dir", default="/home/user/desc_work/sim")
    ap.add_argument("--refs", default=",".join(REFS))
    ap.add_argument("--b", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=20)
    ap.add_argument("--metrics", default=",".join(METRICS))
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    names = a.metrics.split(",")
    cand = load(a.cand)
    if a.half != "all":
        cand = {i: r for i, r in cand.items() if i % 2 == (0 if a.half == "A" else 1)}
    assert cand, "no candidate rows"
    label = a.name or next(iter(cand.values()))["key"]
    ids_all = sorted(cand)
    out = {"candidate": label, "half": a.half, "n": len(ids_all), "b": a.b, "seed": a.seed, "levels": {}, "tails": {}, "paired": {}}
    arms = {label: cand}
    for k in a.refs.split(","):
        r = load_ref(a.ref_dir, k, set(ids_all))
        if r:
            arms[k] = r
        else:
            print(f"(no reference rows for {k} in {a.ref_dir})")
    print(f"candidate {label}: {len(ids_all)} windows (half {a.half}); slow {sum(cand[i]['stratum'] == 'slow' for i in ids_all)}, "
          f"normal {sum(cand[i]['stratum'] == 'normal' for i in ids_all)}; bootstrap B={a.b} seed={a.seed}, clusters = recordings")
    # ---- levels
    for st in STRATA:
        print(f"\n== MEANS, stratum {st} ==")
        print(f"{'metric':<16}" + "".join(f"{k[:18]:>20}" for k in arms))
        lv = {}
        for k, rows in arms.items():
            ids = [i for i in ids_all if i in rows and (st == "pooled" or cand[i]["stratum"] == st)]
            t = table(rows, ids, list(METRICS))
            lv[k] = {"n": len(ids), **{n: float(t[n].mean()) if ids else None for n in METRICS}}
            out["tails"].setdefault(st, {})[k] = {tn: float(np.percentile(t[m], q)) if ids else None for tn, (m, q) in TAILS.items()}
        out["levels"][st] = lv
        print(f"{'n windows':<16}" + "".join(f"{lv[k]['n']:>20d}" for k in arms))
        for n in names:
            print(f"{n:<16}" + "".join(f"{METRICS[n][2].format(lv[k][n]) if lv[k][n] is not None else '-':>20}" for k in arms))
        for tn in TAILS:
            print(f"{tn:<16}" + "".join(f"{out['tails'][st][k][tn]:>20.3f}" if out['tails'][st][k][tn] is not None else f"{'-':>20}" for k in arms))
    # ---- paired differences
    rng = np.random.default_rng(a.seed)
    for k, rows in arms.items():
        if k == label:
            continue
        out["paired"][k] = {}
        for st in STRATA:
            ids = [i for i in ids_all if i in rows and (st == "pooled" or cand[i]["stratum"] == st)]
            if not ids:
                continue
            tc, tr = table(cand, ids, names), table(rows, ids, names)
            cl = np.array([cand[i]["name"].split("#")[0] for i in ids])
            print(f"\n== PAIRED {label} - {k}, stratum {st}: {len(ids)} windows, {len(set(cl))} recordings ==")
            print(f"{'metric':<16}{'ref mean':>12}{'diff':>12}{'95% CI low':>12}{'high':>12}{'rel %':>9}{'p_worse':>9}  verdict")
            res = {}
            for n in names:
                d = tc[n] - tr[n]
                m, lo, hi, pneg, ppos, nc = boot(d, cl, a.b, rng)
                sign = METRICS[n][1]
                p_worse = pneg if sign > 0 else ppos
                ref = float(tr[n].mean())
                rel = 100 * m / ref if abs(ref) > 1e-12 else float("nan")
                verdict = "=" if lo <= 0 <= hi else ("BETTER" if (m > 0) == (sign > 0) else "WORSE")
                res[n] = {"ref_mean": ref, "diff": m, "ci_lo": lo, "ci_hi": hi, "rel_pct": rel, "p_worse": p_worse, "verdict": verdict}
                f = METRICS[n][2]
                print(f"{n:<16}{f.format(ref):>12}{f.format(m):>12}{f.format(lo):>12}{f.format(hi):>12}{rel:>9.2f}{p_worse:>9.3f}  {verdict}")
            out["paired"][k][st] = {"n": len(ids), "recordings": len(set(cl)), "metrics": res}
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1)
        print("\nwrote", a.json)


if __name__ == "__main__":
    main()
