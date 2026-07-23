#!/usr/bin/env python3
"""P2: zero-compute distributional / tail / cloud-egress rescoring of the frozen
campaigns. Reads ONLY frozen evidence, writes ONLY into _work/fcabr/analysis/.

Scope, metrics, and field-semantics verdict are fixed in
_work/preregistration/p2_distributional_egress.md (written before this ran).

Per-session linear QoE replicates scripts/score_linear_qoe.py linear_qoe()
EXACTLY: q = target_bitrate/1000 (fallback bitrate), utility - mu*stall/N - smooth.
"""
import json, glob, os, sys, statistics as st
from collections import defaultdict

ROOT = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming"
BROWSER = os.path.join(ROOT, "_work/fcabr/browser/calib2/campaign_results")
ISO = os.path.join(ROOT, "backend/heldout_isolated")
ISO_EXT = os.path.join(ROOT, "backend/heldout_isolated_ext")
OUTDIR = os.path.join(ROOT, "_work/fcabr/analysis/results")
os.makedirs(OUTDIR, exist_ok=True)

MU_PRIMARY, MU_SENS = 16.0, 4.3


def linear_qoe(results, stall_seconds, mu):
    q = [(s.get("target_bitrate") or s.get("bitrate") or 0) / 1000.0 for s in results]
    n = len(q)
    if n == 0:
        return 0.0
    smooth = sum(abs(q[i] - q[i - 1]) for i in range(1, n)) / n
    return sum(q) / n - mu * stall_seconds / n - smooth


def load_sessions(folders):
    """Return {algo: [session_dict,...]} across the given folders."""
    out = defaultdict(list)
    for folder in folders:
        for f in sorted(glob.glob(os.path.join(folder, "*.json"))):
            if f.endswith(".fcabr_dec.json"):
                continue
            try:
                d = json.load(open(f))
            except Exception:
                continue
            m = d.get("metadata", {})
            s = d.get("summary", {})
            res = d.get("results")
            algo = m.get("algo") or m.get("algorithm")
            prof = m.get("profile")
            if not algo or not prof or not res:
                continue
            stall = s.get("stall_seconds", 0) or 0
            mdb = s.get("mean_delivered_bitrate", 0) or 0
            dur = s.get("duration_sec", 0) or 0
            # distinct rendered-segment count (caveated context metric)
            sns = set()
            for r in res:
                fd = r.get("lastFragmentDebug")
                if isinstance(fd, dict) and fd.get("sn") is not None:
                    sns.add(fd["sn"])
            out[algo].append({
                "file": os.path.basename(f),
                "profile": prof,
                "seed": m.get("seed"),
                "n": len(res),
                "qoe16": linear_qoe(res, stall, MU_PRIMARY),
                "qoe43": linear_qoe(res, stall, MU_SENS),
                "stall_s": stall,
                "stall_events": s.get("total_stalls", 0) or 0,
                "switches": s.get("switches", 0) or 0,
                "delivered_kbps": mdb,
                "target_kbps": s.get("mean_target_bitrate", 0) or 0,
                "duration_s": dur,
                "egress_gb": mdb * dur / 8.0 / 1e6,
                "n_seg_rendered": len(sns),
            })
    return out


def pct(vals, p):
    """Linear-interpolated percentile; deterministic."""
    if not vals:
        return None
    xs = sorted(vals)
    if len(xs) == 1:
        return xs[0]
    k = (len(xs) - 1) * (p / 100.0)
    lo = int(k)
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)


def summarize(sessions):
    q16 = [s["qoe16"] for s in sessions]
    q43 = [s["qoe43"] for s in sessions]
    stall = [s["stall_s"] for s in sessions]
    sw = [s["switches"] for s in sessions]
    eg = [s["egress_gb"] for s in sessions]
    dv = [s["delivered_kbps"] for s in sessions]
    tv = [s["target_kbps"] for s in sessions]
    qpg = [s["qoe16"] / s["egress_gb"] for s in sessions if s["egress_gb"] > 0]
    seg = [s["n_seg_rendered"] for s in sessions]
    ev = [s["stall_events"] for s in sessions]
    return {
        "n_sessions": len(sessions),
        # QoE tail lens
        "qoe16_mean": round(st.mean(q16), 3),
        "qoe16_median": round(st.median(q16), 3),
        "qoe16_p10": round(pct(q16, 10), 3),
        "qoe16_worst": round(min(q16), 3),
        "qoe43_mean": round(st.mean(q43), 3),
        "qoe43_median": round(st.median(q43), 3),
        "qoe43_p10": round(pct(q43, 10), 3),
        "qoe43_worst": round(min(q43), 3),
        # stall distribution
        "stall_mean": round(st.mean(stall), 3),
        "stall_median": round(st.median(stall), 3),
        "stall_p90": round(pct(stall, 90), 3),
        "stall_max": round(max(stall), 3),
        "stall_events_mean": round(st.mean(ev), 3),
        "frac_sessions_stall_gt1s": round(sum(1 for x in stall if x > 1.0) / len(stall), 3),
        # switching
        "switch_mean": round(st.mean(sw), 2),
        "switch_median": round(st.median(sw), 1),
        "switch_p90": round(pct(sw, 90), 1),
        "switch_max": round(max(sw), 1),
        # egress economics
        "delivered_kbps_mean": round(st.mean(dv), 1),
        "target_kbps_mean": round(st.mean(tv), 1),
        "egress_gb_mean": round(st.mean(eg), 4),
        "egress_gb_median": round(st.median(eg), 4),
        "egress_gb_total": round(sum(eg), 4),
        "qoe_per_gb_mean": round(st.mean(qpg), 2) if qpg else None,
        "qoe_per_gb_median": round(st.median(qpg), 2) if qpg else None,
        "n_seg_rendered_mean": round(st.mean(seg), 1),
    }


def per_scenario(sessions):
    by = defaultdict(list)
    for s in sessions:
        by[s["profile"]].append(s)
    out = {}
    for p, ss in sorted(by.items()):
        q16 = [s["qoe16"] for s in ss]
        out[p] = {
            "n": len(ss),
            "qoe16_mean": round(st.mean(q16), 3),
            "qoe16_worst": round(min(q16), 3),
            "stall_mean": round(st.mean(s["stall_s"] for s in ss), 3),
            "stall_max": round(max(s["stall_s"] for s in ss), 3),
            "delivered_kbps_mean": round(st.mean(s["delivered_kbps"] for s in ss), 1),
            "egress_gb_mean": round(st.mean(s["egress_gb"] for s in ss), 4),
        }
    return out


def compute_mu_star(fcabr_sessions, pens_sessions):
    """Smallest mu where pooled-mean fcabr QoE >= pooled-mean pensieve QoE, browser."""
    # rebuild QoE(mu) from stored per-session utility/stall/smooth components.
    # We already have qoe at 16 and 4.3; recompute exactly from components instead.
    def comp(s):
        # QoE(mu) = base - mu*stall/N ; base and stall/N recovered from two points
        # qoe16 = base - 16*ss ; qoe43 = base - 4.3*ss  -> solve
        # ss = stall/N
        ss = (s["qoe43"] - s["qoe16"]) / (16.0 - 4.3)
        base = s["qoe16"] + 16.0 * ss
        return base, ss
    fc = [comp(s) for s in fcabr_sessions]
    pn = [comp(s) for s in pens_sessions]

    def mean_qoe(comps, mu):
        return st.mean(b - mu * ss for b, ss in comps)
    grid = [round(x * 0.1, 1) for x in range(0, 1001)]  # 0..100 step 0.1
    mu_star = None
    for mu in grid:
        if mean_qoe(fc, mu) >= mean_qoe(pn, mu):
            mu_star = mu
            break
    return {
        "mu_star_browser": mu_star,
        "fcabr_mean_qoe_at_16": round(mean_qoe(fc, 16), 3),
        "pensieve_mean_qoe_at_16": round(mean_qoe(pn, 16), 3),
        "fcabr_mean_qoe_at_mu_star": round(mean_qoe(fc, mu_star), 3) if mu_star is not None else None,
        "pensieve_mean_qoe_at_mu_star": round(mean_qoe(pn, mu_star), 3) if mu_star is not None else None,
        "note": "Pooled over the full browser cohort (all scenarios, seeds {8,13,37,71,91}). "
                "mu_star = smallest mu on a 0..100 step-0.1 grid at which mean FC-ABR "
                "linear QoE overtakes mean trained-Pensieve linear QoE in the real browser.",
    }


def main():
    browser = load_sessions([BROWSER])
    iso = load_sessions([ISO, ISO_EXT])

    report = {
        "metric": "linear_qoe (Yin/Pensieve), per-session; egress = delivered-bitrate integral",
        "mu_primary": MU_PRIMARY, "mu_sens": MU_SENS,
        "field_semantics": {
            "egress_metric": "mean_delivered_bitrate[kbps]*duration_sec/8/1e6 GB (verified consistent across all 6 controllers)",
            "loader_bytes_field": "lastLoaderDebug.totalBytes summation REJECTED: 1Hz undersampling + re-request/abandon double-count; not used",
            "qoe_utility": "target_bitrate (chosen rung), per committed scorer",
            "n_seg_rendered": "distinct lastFragmentDebug.sn, 1Hz-sampled near-lower-bound, context only",
        },
        "cohorts": {},
    }

    # BROWSER cohort
    bcoh = {}
    for algo in ["fcabr", "pensieve_trained", "advanced_full"]:
        if algo in browser:
            bcoh[algo] = {"summary": summarize(browser[algo]),
                          "per_scenario": per_scenario(browser[algo])}
    report["cohorts"]["browser_calib2"] = {
        "source": "_work/fcabr/browser/calib2/campaign_results (real HLS client, schema v4)",
        "seeds": "reserved {13,37,71,91} + extra office_wifi_easy seed 8",
        "controllers": bcoh,
    }

    # ISOLATED cohort
    icoh = {}
    for algo in ["advanced_full", "bola_enhanced", "ewma_throughput", "robust_mpc"]:
        if algo in iso:
            icoh[algo] = {"summary": summarize(iso[algo]),
                          "per_scenario": per_scenario(iso[algo])}
    report["cohorts"]["isolated"] = {
        "source": "backend/heldout_isolated + backend/heldout_isolated_ext (isolated Docker sim, schema v4)",
        "seeds": "held-out {8,29,47,61} + reserved {13,37,71,91}",
        "controllers": icoh,
    }

    out = os.path.join(OUTDIR, "p2_tail_egress.json")
    json.dump(report, open(out, "w"), indent=2)
    print("written", out)

    # mu_star (reuse P1's if present, else compute + save)
    mu_path = os.path.join(OUTDIR, "mu_star.json")
    if os.path.exists(mu_path):
        print("mu_star.json already exists (P1) - reused, not recomputed:", mu_path)
    else:
        mu = compute_mu_star(browser["fcabr"], browser["pensieve_trained"])
        # per-scenario mu_star too
        by_fc = defaultdict(list); by_pn = defaultdict(list)
        for s in browser["fcabr"]:
            by_fc[s["profile"]].append(s)
        for s in browser["pensieve_trained"]:
            by_pn[s["profile"]].append(s)
        per = {}
        for p in sorted(by_fc):
            if p in by_pn:
                per[p] = compute_mu_star(by_fc[p], by_pn[p])["mu_star_browser"]
        mu["per_scenario_mu_star"] = per
        mu["source"] = "computed by P2 (P1 had not produced mu_star.json)"
        json.dump(mu, open(mu_path, "w"), indent=2)
        print("written", mu_path)

    # console digest
    print("\n=== BROWSER cohort (real client) ===")
    for a, v in bcoh.items():
        s = v["summary"]
        print(f"{a:18s} n={s['n_sessions']:2d} QoE16 mean={s['qoe16_mean']:6.2f} "
              f"P10={s['qoe16_p10']:6.2f} worst={s['qoe16_worst']:7.2f} | "
              f"stall mean={s['stall_mean']:5.2f} P90={s['stall_p90']:5.2f} max={s['stall_max']:6.2f} | "
              f"egressGB={s['egress_gb_mean']:.4f} QoE/GB={s['qoe_per_gb_mean']}")
    print("\n=== ISOLATED cohort (sim) ===")
    for a, v in icoh.items():
        s = v["summary"]
        print(f"{a:18s} n={s['n_sessions']:2d} QoE16 mean={s['qoe16_mean']:6.2f} "
              f"P10={s['qoe16_p10']:6.2f} worst={s['qoe16_worst']:7.2f} | "
              f"stall mean={s['stall_mean']:5.2f} P90={s['stall_p90']:5.2f} max={s['stall_max']:6.2f} | "
              f"egressGB={s['egress_gb_mean']:.4f} QoE/GB={s['qoe_per_gb_mean']}")


if __name__ == "__main__":
    main()
