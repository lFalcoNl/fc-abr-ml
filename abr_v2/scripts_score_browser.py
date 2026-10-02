#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Score the real-player campaign, on the player's own measurements.

The claim boundary, which the write-up must repeat. This is a real browser: Chromium
with HLS.js, fetching real encoded segments over real HTTP, driven by the player's own
scheduler, with the controller's inference latency paid in the decision loop. What is
NOT real is the network: the conditions are REPLAYED from the measured Norway and
Belgium recordings through the testbed's trace layout. So this is a real player on
replayed real conditions, not a run on a live network.

On comparability. The trace-level tables report the linear QoE of Yin et al. over
SEGMENTS in a deterministic simulator. The player reports per-second telemetry and its
own 0 to 100 scores. Rather than quote the testbed's scores, which are a different
objective, this recomputes the linear QoE from the player's measured session
quantities: mean delivered bitrate for quality, the measured stall seconds for the
rebuffering term, and the summed magnitude of the controller's own rung changes for
the smoothness term, each divided by the segment count. That is the same formula on
measured inputs, and it is still NOT numerically interchangeable with the simulator
tables, because the substrate differs in encode sizes, player scheduling and startup.
Rankings may be compared; absolute values may not, and the papers say so.

Run: PYTHONPATH=src ../.venv-ml/bin/python scripts_score_browser.py [results-dir] [out.json]
"""
from __future__ import annotations

import json
import math
import statistics
import sys
from pathlib import Path

sys.path.insert(0, "src")
from abr.eval.stats import bh_fdr, compare  # noqa: E402

_SEG_S = 4.004
_MU = 16.0

_LABEL = {
    "fcabr_v22": "FC-ABR (proposed)", "fcabr_safe": "certificate-only (ablation)",
    "pensieve_trained": "Pensieve (trained)", "comyco_trained": "Comyco-style imitation",
    "ewma_throughput": "EWMA rate", "bola": "BOLA", "robust_mpc": "RobustMPC",
}


def _episode(path: Path) -> dict | None:
    """One run's measured quantities, or None if the run did not produce a session."""
    d = json.loads(path.read_text(encoding="utf-8"))
    s = d.get("summary") or {}
    ticks = d.get("results") or []
    if not ticks:
        return None
    name = path.stem                      # R1_<algo>_<profile>_seed<N>
    body = name[3:] if name.startswith("R1_") else name
    algo = next((a for a in _LABEL if body.startswith(a)), None)
    if algo is None:
        return None
    rest = body[len(algo) + 1:]
    seed = rest.rsplit("seed", 1)[-1]
    profile = rest.rsplit("_seed", 1)[0]

    dur = float(s.get("samples") or len(ticks))
    n_seg = max(1.0, dur / _SEG_S)
    stall_s = float(s.get("total_stall_duration_s", s.get("stall_seconds", 0.0)) or 0.0)
    mean_kbps = float(s.get("mean_delivered_bitrate", s.get("mean_bitrate", 0.0)) or 0.0)

    # smoothness: the magnitude of the controller's OWN rung changes, read off the
    # target series, so a controller is charged for what it asked for rather than for
    # what the network delivered.
    key = next((k for k in ("algorithm_target_bitrate", "target_bitrate", "targetBitrate",
                            "bitrate") if ticks and k in ticks[0]), None)
    swing = 0.0
    if key:
        prev = None
        for t in ticks:
            v = t.get(key)
            if v is None:
                continue
            v = float(v)
            if prev is not None and abs(v - prev) > 1.0:
                swing += abs(v - prev) / 1000.0
            prev = v

    # Inference latency is recorded per TICK but a decision happens once per segment, so
    # most ticks carry no inference and a quantile over the raw series is meaningless: it
    # produced a p95 BELOW the mean. Only the positive samples are inference events, and
    # both statistics are computed from them so they describe the same population. The
    # player's own summary mean is kept beside them as a cross-check.
    lat = [v for t in ticks
           for v in (float(t.get("inference_latency_ms") or t.get("inference") or 0.0),)
           if v > 0.0]
    mean_lat = statistics.fmean(lat) if lat else 0.0
    summary_lat = float(s.get("mean_inference_latency", s.get("avgInference", 0.0)) or 0.0)

    return {
        "algo": algo, "profile": profile, "seed": seed, "episode": f"{profile}#{seed}",
        "n_segments": n_seg,
        "mean_q_mbps": mean_kbps / 1000.0,
        "stall_s": stall_s,
        "stall_events": int(s.get("total_stalls", s.get("rebuffer_events", 0)) or 0),
        "switches": int(s.get("total_switches", s.get("bitrate_switch_count", 0)) or 0),
        "mean_abs_dq_mbps": swing / n_seg,
        "linear_qoe_mu16": mean_kbps / 1000.0 - _MU * (stall_s / n_seg) - (swing / n_seg),
        "mean_inference_ms": mean_lat,
        "p95_inference_ms": (statistics.quantiles(lat, n=20)[18] if len(lat) >= 20
                             else (max(lat) if lat else mean_lat)),
        "n_inference_samples": len(lat),
        "player_summary_mean_inference_ms": summary_lat,
        "testbed_qoe_0_100": float(s.get("qoe_0_100_v9_survival", s.get("mean_qoe", 0.0)) or 0.0),
    }


def main() -> None:
    res_dir = Path(sys.argv[1] if len(sys.argv) > 1 else "../backend/final_results")
    out = Path(sys.argv[2] if len(sys.argv) > 2 else "artifacts/v6/browser_results.json")
    eps = [e for e in (_episode(p) for p in sorted(res_dir.glob("R1_*.json"))) if e]
    if not eps:
        raise SystemExit(f"no scorable runs under {res_dir}")

    by_algo: dict[str, list[dict]] = {}
    for e in eps:
        by_algo.setdefault(e["algo"], []).append(e)

    # Only episodes every controller completed, so the comparison is paired.
    common = set.intersection(*(set(e["episode"] for e in v) for v in by_algo.values()))
    print(f"real-player campaign: {len(eps)} runs, {len(by_algo)} controllers, "
          f"{len(common)} episodes completed by all of them")

    rows = []
    for algo, v in by_algo.items():
        sel = [e for e in v if e["episode"] in common]
        if not sel:
            continue
        rows.append({
            "algo": algo, "label": _LABEL[algo], "n_episodes": len(sel),
            "linear_qoe_mu16": statistics.fmean(e["linear_qoe_mu16"] for e in sel),
            "mean_q_mbps": statistics.fmean(e["mean_q_mbps"] for e in sel),
            "total_stall_s": sum(e["stall_s"] for e in sel),
            "stall_episodes": sum(1 for e in sel if e["stall_s"] > 0.05),
            "mean_switches": statistics.fmean(e["switches"] for e in sel),
            "mean_inference_ms": statistics.fmean(e["mean_inference_ms"] for e in sel),
            "p95_inference_ms": max(e["p95_inference_ms"] for e in sel),
            "player_summary_mean_inference_ms": statistics.fmean(
                e["player_summary_mean_inference_ms"] for e in sel),
            "inference_samples_per_episode": statistics.fmean(
                e["n_inference_samples"] for e in sel),
            "testbed_qoe_0_100": statistics.fmean(e["testbed_qoe_0_100"] for e in sel),
        })
    rows.sort(key=lambda r: -r["linear_qoe_mu16"])

    print(f"\n{'#':>2} {'controller':>28}{'linQoE@16':>11}{'Mb/s':>8}{'stall_s':>9}"
          f"{'stall_ep':>9}{'switches':>9}{'inf_ms':>8}{'p95_ms':>8}")
    for i, r in enumerate(rows, 1):
        print(f"{i:>2} {r['label']:>28}{r['linear_qoe_mu16']:11.3f}{r['mean_q_mbps']:8.2f}"
              f"{r['total_stall_s']:9.1f}{r['stall_episodes']:9d}{r['mean_switches']:9.1f}"
              f"{r['mean_inference_ms']:8.2f}{r['p95_inference_ms']:8.2f}")

    # paired differences against the proposed controller, per episode
    ours = {e["episode"]: e for e in by_algo.get("fcabr_v22", []) if e["episode"] in common}
    cmps = []
    raw = []
    medians: dict[str, float] = {}
    if ours:
        print(f"\n  FC-ABR vs each, paired over {len(ours)} episodes (linear QoE at mu = 16)")
        for algo, v in by_algo.items():
            if algo == "fcabr_v22":
                continue
            other = {e["episode"]: e for e in v if e["episode"] in common}
            d = [ours[k]["linear_qoe_mu16"] - other[k]["linear_qoe_mu16"]
                 for k in sorted(ours) if k in other]
            if not d:
                continue
            keys = [k for k in sorted(ours) if k in other]
            # The SAME paired protocol as the trace-level tables: Wilcoxon signed-rank,
            # bootstrap CI on the mean difference, rank-biserial effect size, and BH-FDR
            # over the family below. With 8 episodes the smallest attainable two-sided
            # Wilcoxon p is 2/256 = 0.0078, so only a near-unanimous sweep can clear it, and
            # the papers must say that rather than read a 5-of-8 split as a result.
            c = compare([ours[k]["linear_qoe_mu16"] for k in keys],
                        [other[k]["linear_qoe_mu16"] for k in keys], algo)
            raw.append(c)
            medians[algo] = statistics.median(d)
    for c in bh_fdr(raw):
        rec = {"baseline": c.baseline, "label": _LABEL[c.baseline], "n": c.n,
               "mean_diff": c.mean_diff, "median_diff": medians[c.baseline],
               "ci_low": c.ci_low, "ci_high": c.ci_high, "wilcoxon_p": c.wilcoxon_p,
               "p_adjusted": c.p_adjusted, "significant": c.significant,
               "rank_biserial": c.rank_biserial, "wins": c.wins}
        cmps.append(rec)
        print(f"    {rec['label']:>28} mean {rec['mean_diff']:+8.3f}  median {rec['median_diff']:+8.3f}"
              f"  CI [{rec['ci_low']:+.2f}, {rec['ci_high']:+.2f}]  p_adj {rec['p_adjusted']:.3f}"
              f"  won {rec['wins']}/{rec['n']}{'  SIGNIFICANT' if rec['significant'] else ''}")
    cmps.sort(key=lambda c: -c["mean_diff"])

    # Per-dataset split. The aggregate on a sample that is half abundant Belgium and half
    # scarce Norway hides the thing worth reporting: whether the learned layer earns its
    # place depends on the regime, and the two datasets ARE the two regimes here.
    by_ds: dict[str, dict[str, list[float]]] = {}
    for e in eps:
        if e["episode"] not in common:
            continue
        ds = "belgium" if "belgium" in e["profile"] else "norway"
        by_ds.setdefault(ds, {}).setdefault(e["algo"], []).append(e["linear_qoe_mu16"])
    split = {}
    for ds, algos in by_ds.items():
        rank = sorted(algos, key=lambda a: -statistics.fmean(algos[a]))
        split[ds] = {
            "n_episodes": len(next(iter(algos.values()))),
            "means": {a: statistics.fmean(v) for a, v in algos.items()},
            "ranking": rank,
            "ours_place": rank.index("fcabr_v22") + 1 if "fcabr_v22" in rank else None,
        }
        if "fcabr_v22" in algos and "fcabr_safe" in algos:
            split[ds]["vs_ablation"] = (statistics.fmean(algos["fcabr_v22"])
                                        - statistics.fmean(algos["fcabr_safe"]))
    print("\n  per-dataset, which is per-regime on this substrate")
    for ds in sorted(split):
        d = split[ds]
        print(f"    {ds:>8} ({d['n_episodes']} episodes): we place {d['ours_place']}/{len(d['ranking'])}"
              f", vs the ablation {d.get('vs_ablation', float('nan')):+.3f}")
        for a in d["ranking"]:
            print(f"        {_LABEL[a]:>28} {d['means'][a]:8.3f}")

    payload = {
        "substrate": "real_player_replayed_conditions",
        "per_dataset": split,
        "claim_boundary": (
            "Chromium with HLS.js fetching real encoded segments over real HTTP, driven by "
            "the player's own scheduler, with controller inference latency paid in the "
            "decision loop. Network conditions are REPLAYED from the measured Norway 3G and "
            "Belgium 4G recordings. Not a live network."
        ),
        "qoe_note": (
            "linear_qoe_mu16 is the Yin et al. linear QoE recomputed from the player's "
            "measured session quantities (mean delivered bitrate, measured stall seconds, "
            "and the summed magnitude of the controller's own rung changes, each per "
            "segment). Rankings are comparable with the simulator tables; absolute values "
            "are not, because encode sizes, player scheduling and startup differ."
        ),
        "mu": _MU, "segment_duration_s": _SEG_S,
        "n_runs": len(eps), "episodes_common_to_all": sorted(common),
        "summaries": rows, "comparisons_vs_fcabr": cmps,
        "per_episode": sorted(eps, key=lambda e: (e["algo"], e["episode"])),
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"\n  written to {out}")


if __name__ == "__main__":
    main()
