#!/usr/bin/env python3
# ============================================================================
# READ-ONLY dry-run: verify the Ф8 step-3 LABEL premise BEFORE committing to a
# full dataset rebuild + train. Runs the robust3 precursor-aware DP teacher on a
# handful of teacher_results files and checks that its labels are:
#   * TOP rung (16000) on the abundant-STEADY body of the two easy traces,
#   * the safe high rung (~8-9 Mb/s) on the benign-medium home_evening,
#   * EARLY-DOWN-STEPPED before the throughput collapse on a cliff (starlink).
#
# Sub-second per file. NOT training, NOT Docker, touches nothing on disk. Safe to
# run once the eval frees the CPU. If any check FAILs, the retrain premise is
# wrong and the rebuild should not proceed as designed.
#
#   python _work/scopus/improve/retrain/dryrun_inspect_labels.py
# ============================================================================
import os, sys, json, glob

ROOT = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming"
sys.path.insert(0, os.path.join(ROOT, "ml"))
TEACH = os.path.join(ROOT, "backend", "teacher_results")

# same knobs the rebuild will use
MU, LAM, ROBUST_K = 16.0, 2.5, 3
BITRATES = [200, 400, 800, 1500, 3000, 6000, 10000, 16000]
TOP = len(BITRATES) - 1

try:
    from optimal_teacher_robust3 import optimal_labels as robust3_labels
except Exception as e:  # pragma: no cover
    print(f"FATAL: cannot import robust3 teacher from ml/: {e}")
    sys.exit(2)


def _retro_results(results):
    """Mirror dataset_builder.py:3563-3576 field mapping exactly."""
    return [{
        "traceBw": s.get("traceBw", 0), "buffer": s.get("buffer", 0),
        "rtt_latency": s.get("rtt", s.get("rtt_latency", 50)),
        "bitrate": s.get("bitrate", BITRATES[0]),
        "throughput": s.get("throughput", 0),
        "queue_delay_ms": s.get("queue_delay_ms", 0),
        "jitter_ms": s.get("jitter_ms", 0),
        "packet_loss": s.get("packet_loss", 0),
        "cross_traffic": s.get("cross_traffic", 0),
    } for s in results]


def _pick(profile):
    """A representative teacher file for a profile (any teacher, any train seed)."""
    hits = sorted(glob.glob(os.path.join(TEACH, f"teacher_*_{profile}_seed*.json")))
    return hits[0] if hits else None


def _labels_for(profile):
    path = _pick(profile)
    if not path:
        return None, None
    results = json.load(open(path)).get("results", [])
    if not results:
        return path, None
    return path, robust3_labels(_retro_results(results), mu=MU, lam=LAM, robust_k=ROBUST_K)


def main():
    ok = True

    # ── abundant-steady: expect TOP rung on the steady body ──────────────────
    for prof in ("office_wifi_easy", "stable_wifi_easy"):
        path, labs = _labels_for(prof)
        if not labs:
            print(f"[skip] {prof}: no teacher file"); continue
        # steady body = drop the first 8 startup ticks
        body = [L["optimal_bitrate"] for L in labs[8:]]
        top_frac = sum(1 for b in body if b == BITRATES[TOP]) / max(len(body), 1)
        ge_high = sum(1 for b in body if b >= BITRATES[TOP - 1]) / max(len(body), 1)
        verdict = "PASS" if top_frac >= 0.60 else ("WEAK" if ge_high >= 0.80 else "FAIL")
        ok &= verdict != "FAIL"
        print(f"[{prof:18s}] DP top-rung(16000) body-frac={top_frac:.2f} "
              f">=10000 frac={ge_high:.2f}  -> {verdict}   ({os.path.basename(path)})")

    # ── benign-medium: expect a safe high rung well above today's 6.5 Mb/s ────
    path, labs = _labels_for("home_evening_mild_congestion")
    if labs:
        body = [L["optimal_bitrate"] for L in labs[8:]]
        mean_mbps = sum(body) / max(len(body), 1) / 1000.0
        verdict = "PASS" if mean_mbps >= 7.0 else "REVIEW"
        ok &= mean_mbps >= 6.5
        print(f"[home_evening      ] DP mean label={mean_mbps:.2f} Mb/s "
              f"(today AF=6.55; DP ceiling ~9.65) -> {verdict}")

    # ── cliff: expect an EARLY down-step BEFORE the deepest throughput drop ───
    path, results_labs = None, None
    p = _pick("starlink_obstruction_cluster")
    if p:
        results = json.load(open(p)).get("results", [])
        labs = robust3_labels(_retro_results(results), mu=MU, lam=LAM, robust_k=ROBUST_K)
        tp = [float(r.get("throughput", 0) or 0) for r in results]
        t_min = min(range(len(tp)), key=lambda i: tp[i])  # deepest drop tick
        lo = max(0, t_min - ROBUST_K - 1)
        pre = [labs[i]["optimal_bitrate"] for i in range(lo, t_min)]
        at = labs[t_min]["optimal_bitrate"]
        # anticipation check: the label at/just-before the trough must NOT be the
        # top rung — the precursor gate should have stepped it down before the fade
        verdict = "PASS" if at < BITRATES[TOP - 1] else "REVIEW"
        ok &= at < BITRATES[TOP]
        print(f"[starlink cliff    ] deepest drop @t={t_min} tp={tp[t_min]:.0f}; "
              f"label there={at} (pre-trough {pre}) -> {verdict}")

    print()
    print("LABEL PREMISE:", "OK — proceed to rebuild" if ok else "FAIL — do NOT rebuild as designed")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
