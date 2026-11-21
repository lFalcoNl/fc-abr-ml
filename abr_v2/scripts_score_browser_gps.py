#!/usr/bin/env python3
"""Score the audited real-player campaign on the 10 GPS scenarios (scripts_browser_campaign_gps.sh).

QoE is recomputed from the PLAYER's own measurements with the linear formula (mu = 16):
    QoE = mean delivered Mb/s - mu * stall_s / n_seg - sum |dq_target| / n_seg
Startup is NOT in it, by the testbed's design: the runner waits until the player has buffered,
then restarts the trace at second 0, so every controller is measured from the same filled buffer
(backend/experiments/researchRunner.js). The simulation numbers DO price startup; absolute values
are therefore not interchangeable with the simulator, rankings are compared instead.

Usage: PYTHONPATH=src python scripts_score_browser_gps.py <results_dir> <out_prefix>
"""
from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path

import numpy as np
from scipy import stats

SEG_S, MU = 4.004, 16.0
MU_LOG, R_MIN = 2.66, 200.0   # Pensieve's QoE_log weight; lowest rung (kbps)
ALGOS = ["fcabr_v22", "fcabr_safe", "ewma_sim", "bola_sim", "robust_mpc_sim", "pensieve_v12",
         "pensieve_v11", "comyco_v12"]
SIM_NAME = {"fcabr_v22": None, "fcabr_safe": "fcabr_safe", "ewma_sim": "ewma", "bola_sim": "bola",
            "robust_mpc_sim": "robustmpc", "pensieve_v12": "pensieve_v12", "pensieve_v11": "pensieve_v11",
            "comyco_v12": "comyco_v12"}


def episode(p: Path) -> dict | None:
    d = json.loads(p.read_text())
    s, ticks = d.get("summary") or {}, d.get("results") or []
    if not ticks:
        return None
    body = p.stem[3:]
    algo = max((a for a in ALGOS if body.startswith(a + "_")), key=len, default=None)
    if algo is None:
        return None
    seed = int(body.rsplit("seed", 1)[1])
    dur = float(s.get("duration_sec") or len(ticks))
    n_seg = max(1.0, dur / SEG_S)
    stall = float(s.get("total_stall_duration_s", 0.0) or 0.0)
    q = float(s.get("mean_delivered_bitrate", 0.0) or 0.0) / 1000.0
    swing, prev = 0.0, None
    for t in ticks:
        v = t.get("algorithm_target_bitrate")
        if v is None:
            continue
        v = float(v)
        if prev is not None and abs(v - prev) > 1.0:
            swing += abs(v - prev) / 1000.0
        prev = v
    lat = [float(t.get("inference_latency_ms") or 0) for t in ticks if float(t.get("inference_latency_ms") or 0) > 0]
    # Secondary metrics (BROWSER_PUBLICATION_RULE.md, amendment 1). Log QoE as in Pensieve (Mao et al.
    # 2017): quality log(R / R_min) per second of delivered bitrate, stall weight MU_LOG = 2.66, and
    # smoothness as |change of log target|, all per segment like the linear form.
    deliv = [float(t.get("delivered_bitrate") or 0) for t in ticks if float(t.get("delivered_bitrate") or 0) > 0]
    logq = float(np.mean([np.log(x / R_MIN) for x in deliv])) if deliv else 0.0
    lsw, lp = 0.0, None
    for t in ticks:
        v = t.get("algorithm_target_bitrate")
        if v is None or float(v) <= 0:
            continue
        v = float(np.log(float(v) / R_MIN))
        if lp is not None and abs(v - lp) > 1e-9:
            lsw += abs(v - lp)
        lp = v
    return {"algo": algo, "seed": seed, "level": seed + 1, "qoe": q - MU * stall / n_seg - swing / n_seg,
            "mbps": q, "stall_s": stall, "stall_events": int(s.get("total_stalls", 0) or 0),
            "switches": int(s.get("total_switches", 0) or 0), "smooth": swing / n_seg,
            "hls_fatal": int(s.get("hls_fatal_errors", 0) or 0), "samples": int(s.get("samples", len(ticks))),
            "mean_inference_ms": statistics.fmean(lat) if lat else 0.0,
            "log_qoe": logq - MU_LOG * stall / n_seg - lsw / n_seg,
            "rebuffer_ratio": stall / (stall + dur) if (stall + dur) > 0 else 0.0}


def main() -> None:
    res, prefix = Path(sys.argv[1]), Path(sys.argv[2])
    eps = [e for e in (episode(p) for p in sorted(res.glob("R1_*_real_gps_seed*.json"))) if e]
    by = {(e["algo"], e["level"]): e for e in eps}
    algos = [a for a in ALGOS if any(k[0] == a for k in by)]
    levels = sorted({e["level"] for e in eps})
    complete = [L for L in levels if all((a, L) in by for a in algos)]
    sc = {s["level"]: s for s in json.loads(Path("evidence/gps_scenarios/scenarios.json").read_text())["scenarios"]}
    L = [f"# Audited real-player campaign: {len(eps)} runs, {len(algos)} controllers, "
         f"{len(complete)}/{len(levels)} scenarios complete for every controller\n",
         "QoE from the player's own measurements (mu 16, startup excluded by testbed design).\n",
         "| L | scenario | " + " | ".join(algos) + " | best |", "|---|---|" + "---|" * (len(algos) + 1)]
    for lv in complete:
        r = {a: by[(a, lv)]["qoe"] for a in algos}
        L.append(f"| {lv} | {sc[lv]['network']} {sc[lv]['mode']} | " + " | ".join(f"{r[a]:.2f}" for a in algos)
                 + f" | {max(r, key=r.get)} |")
    L += ["", "| controller | mean QoE | Mb/s | stall s (total) | sessions with a stall | switches | HLS fatal | mean inference ms |",
          "|---|---|---|---|---|---|---|---|"]
    summary = {}
    for a in algos:
        E = [by[(a, lv)] for lv in complete]
        summary[a] = {k: float(np.mean([e[k] for e in E])) for k in ("qoe", "mbps", "switches", "mean_inference_ms")}
        summary[a].update(stall_total=float(sum(e["stall_s"] for e in E)),
                          stalled=int(sum(e["stall_s"] > 0.05 for e in E)), fatal=int(sum(e["hls_fatal"] for e in E)))
        s = summary[a]
        L.append(f"| {a} | {s['qoe']:.3f} | {s['mbps']:.2f} | {s['stall_total']:.1f} | {s['stalled']}/{len(E)} | "
                 f"{s['switches']:.1f} | {s['fatal']} | {s['mean_inference_ms']:.2f} |")
    if "fcabr_v22" in algos and len(complete) >= 5:
        L += ["", "Ours (fcabr_v22) vs each, paired over scenarios (Wilcoxon signed-rank; n = scenarios):",
              "| baseline | mean diff | scenarios won | p |", "|---|---|---|---|"]
        for b in algos:
            if b == "fcabr_v22":
                continue
            d = np.array([by[("fcabr_v22", lv)]["qoe"] - by[(b, lv)]["qoe"] for lv in complete])
            p = float(stats.wilcoxon(d).pvalue) if np.any(d != 0) else 1.0
            L.append(f"| {b} | {d.mean():+.3f} | {int((d > 0).sum())}/{len(d)} | {p:.3g} |")
    sim = Path("evidence/v12/test_scoring_1.json")
    if sim.exists():
        rows = {r["name"]: r for r in json.loads(sim.read_text())["rows"]}
        ranks = []
        for lv in complete:
            w = sc[lv]["window"]
            r = next((v for n, v in rows.items() if n.replace("/Static/", "/").replace("/Driving/", "/") == w), None)
            pairs = [(by[(a, lv)]["qoe"], r["q"][SIM_NAME[a]]) for a in algos if r and SIM_NAME[a] in (r or {}).get("q", {})]
            if len(pairs) >= 4:
                rho = stats.spearmanr([x for x, _ in pairs], [y for _, y in pairs]).statistic
                ranks.append((lv, rho))
        if ranks:
            L += ["", "Browser vs simulation ranking agreement per scenario (Spearman rho over the shared "
                      "baselines; simulation = test_scoring_1, fixed physics):",
                  " ".join(f"L{lv}: {rho:+.2f}" for lv, rho in ranks),
                  f"mean rho {np.mean([r for _, r in ranks]):+.2f}"]
    txt = "\n".join(L)
    prefix.with_suffix(".md").write_text(txt + "\n")
    prefix.with_suffix(".json").write_text(json.dumps({"episodes": eps, "summary": summary,
                                                       "complete_levels": complete}, indent=1))
    print(txt)


if __name__ == "__main__":
    main()
