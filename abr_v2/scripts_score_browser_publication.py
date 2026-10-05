#!/usr/bin/env python3
"""Score the PUBLICATION real-player campaign (BROWSER_PUBLICATION_RULE.md).

Per run: QoE recomputed from the player's own measurements (mu 16; startup excluded by testbed
design), as in scripts_score_browser_gps.episode. Per recording: mean over rounds. Primary: ours vs
each baseline, per-recording paired difference, networks (3G / 4G / 5G) weighted equally, one-sample
t-test over recordings of the weighted difference, BH-FDR over the 7 baselines. Also: run health
(240 samples, no fatal HLS error), run-to-run noise (round 1 vs round 2), per-network means.
Secondary (amendments 1 and 2): log QoE, stall events, any-stall share, rebuffer ratio, P.1203 O46.

Usage: PYTHONPATH=src python scripts_score_browser_publication.py <results_dir> <manifest.json> <out_prefix>
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

sys.argv_ = sys.argv
from scripts_p1203 import o46  # noqa: E402
from scripts_score_browser_gps import ALGOS, episode  # noqa: E402

OURS = "fcabr_v22"


def main() -> None:
    res, man, prefix = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    meta = {m["seed"]: m for m in json.loads(man.read_text())}
    runs = []
    for p in sorted(res.glob("R*_*_real_pub_seed*.json")):
        e = episode(p)
        if e:
            e["round"] = int(p.stem.split("_", 1)[0][1:])
            e["p1203"] = o46(json.loads(p.read_text()).get("results") or [])
            e.update(network=meta[e["seed"]]["network"], recording=meta[e["seed"]]["recording"])
            runs.append(e)
    healthy = [e for e in runs if e["samples"] == 240 and e["hls_fatal"] == 0]
    by = defaultdict(list)
    for e in healthy:
        by[(e["algo"], e["seed"])].append(e)
    algos = [a for a in ALGOS if any(k[0] == a for k in by)]
    seeds = sorted({s for _, s in by})
    full = [s for s in seeds if all((a, s) in by for a in algos)]
    q = {(a, s): float(np.mean([e["qoe"] for e in by[(a, s)]])) for a in algos for s in full}
    nets = sorted({meta[s]["network"] for s in full})
    L = [f"# Publication real-player campaign: {len(runs)} runs ({len(healthy)} healthy), "
         f"{len(algos)} controllers, {len(full)}/{len(seeds)} recordings complete\n",
         "QoE from the player's own measurements (mu 16; startup excluded by testbed design); "
         "rounds averaged per recording.\n",
         "| controller | primary (networks equal) | " + " | ".join(nets) + " | Mb/s | stall s / run | runs with a stall |",
         "|---|---|" + "---|" * len(nets) + "---|---|---|"]
    gm = {}
    for a in algos:
        per = [np.mean([q[(a, s)] for s in full if meta[s]["network"] == n]) for n in nets]
        gm[a] = float(np.mean(per))
        E = [e for e in healthy if e["algo"] == a and e["seed"] in full]
        L.append(f"| {a} | {gm[a]:.3f} | " + " | ".join(f"{x:.3f}" for x in per)
                 + f" | {np.mean([e['mbps'] for e in E]):.2f} | {np.mean([e['stall_s'] for e in E]):.2f} | "
                 f"{sum(e['stall_s'] > 0.05 for e in E)}/{len(E)} |")
    if OURS in algos:
        n_net = {n: sum(meta[s]["network"] == n for s in full) for n in nets}
        L += ["", f"{OURS} vs each baseline (per-recording paired, networks weighted equally, BH over baselines):",
              "| baseline | diff | % | recordings won | p | p_adj |", "|---|---|---|---|---|---|"]
        rows, ps = [], []
        for b in algos:
            if b == OURS:
                continue
            d = np.array([q[(OURS, s)] - q[(b, s)] for s in full])
            w = np.array([1.0 / (len(nets) * n_net[meta[s]["network"]]) for s in full])
            z = d * w * len(d)
            p = float(stats.ttest_1samp(z, 0.0).pvalue)
            rows.append((b, float(z.mean()), 100 * float(z.mean()) / abs(gm[b]) if gm[b] else float("nan"),
                         int((d > 0).sum()), len(d)))
            ps.append(p)
        o = np.argsort(ps)
        adj = np.empty(len(ps))
        run = 1.0
        for i in range(len(ps) - 1, -1, -1):
            run = min(run, ps[o[i]] * len(ps) / (i + 1))
            adj[o[i]] = run
        for (b, m, pct, won, n), p, pa in zip(rows, ps, adj):
            L.append(f"| {b} | {m:+.3f} | {pct:+.1f}% | {won}/{n} | {p:.3g} | {pa:.3g} |")
        best = max((a for a in algos if a != OURS), key=gm.get)
        L.append(f"\nbest baseline (primary): {best} {gm[best]:.3f}; ours {gm[OURS]:.3f}")
    # ---- secondary metrics (amendment 1): reported for every controller, ours vs each paired by
    # recording with networks weighted equally, BH within each metric over the 7 baselines
    if OURS in algos:
        n_net = {n: sum(meta[s]["network"] == n for s in full) for n in nets}
        SEC = [("log_qoe", "log QoE (Pensieve QoE_log, mu 2.66)", +1), ("stall_events", "stall events per run", -1),
               ("any_stall", "share of runs with a stall", -1), ("rebuffer_ratio", "rebuffer ratio", -1),
               ("p1203", "ITU-T P.1203 mode 0 overall MOS O46 (amendment 2)", +1)]
        for key, label, sign in SEC:
            v = {(a, s): float(np.mean([(e["stall_s"] > 0.05) if key == "any_stall" else e[key] for e in by[(a, s)]]))
                 for a in algos for s in full}
            gmv = {a: float(np.mean([np.mean([v[(a, s)] for s in full if meta[s]["network"] == n]) for n in nets]))
                   for a in algos}
            L += ["", f"Secondary: {label} ({'higher' if sign > 0 else 'lower'} is better), networks equal:",
                  "| controller | value |", "|---|---|"] + [f"| {a} | {gmv[a]:.4f} |" for a in algos]
            ps, rows = [], []
            for b2 in algos:
                if b2 == OURS:
                    continue
                d = np.array([sign * (v[(OURS, s)] - v[(b2, s)]) for s in full])
                w = np.array([1.0 / (len(nets) * n_net[meta[s]["network"]]) for s in full])
                z = d * w * len(d)
                ps.append(float(stats.ttest_1samp(z, 0.0).pvalue) if np.any(z != 0) else 1.0)
                rows.append((b2, float(z.mean()), int((d > 0).sum()), int((d < 0).sum())))
            o = np.argsort(ps); adj = np.empty(len(ps)); run = 1.0
            for i in range(len(ps) - 1, -1, -1):
                run = min(run, ps[o[i]] * len(ps) / (i + 1)); adj[o[i]] = run
            L += [f"ours better (+) / worse (-) than each, BH within this metric:",
                  "| baseline | advantage | recordings better / worse | p_adj |", "|---|---|---|---|"]
            L += [f"| {b2} | {m:+.4f} | {w_}/{l_} | {pa:.3g} |" for (b2, m, w_, l_), pa in zip(rows, adj)]
    rr = [(by[k][0]["qoe"], by[k][1]["qoe"]) for k in by if len(by[k]) >= 2]
    if rr:
        diff = np.array([x - y for x, y in rr])
        L.append(f"\nRun-to-run noise (round 1 vs round 2, {len(rr)} pairs): mean |diff| "
                 f"{np.mean(np.abs(diff)):.3f}, SD {diff.std(ddof=1):.3f}")
    bad = [e for e in runs if e not in healthy]
    names = ", ".join("%s s%d r%d" % (e["algo"], e["seed"], e["round"]) for e in bad[:10])
    L.append(f"Unhealthy runs excluded: {len(bad)}" + (f" ({names})" if bad else ""))
    try:
        from importlib.metadata import version
        p1203_version = version("itu-p1203")
    except Exception:  # noqa: BLE001
        p1203_version = "unknown"
    L.append(f"P.1203: itu-p1203 {p1203_version}")
    txt = "\n".join(L)
    prefix.with_suffix(".md").write_text(txt + "\n")
    prefix.with_suffix(".json").write_text(json.dumps({"runs": runs, "primary": gm, "complete": full,
                                                       "itu_p1203_version": p1203_version}, indent=1))
    print(txt)


if __name__ == "__main__":
    main()
