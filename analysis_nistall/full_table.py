#!/usr/bin/env python3
"""All 13 PREREG3 metrics + startup: P6 (5-seed mean, PRE-PARITY) vs tuned MPC, BOLA, Pensieve v12/ctrl13,
dash.js Throughput (EWMA) on Puffer dev (1500 windows, committed rows). W/T/L by recording-clustered
paired bootstrap (10,000), 95% CI of the difference in the metric's good direction. Startup: non-inferiority
with margin max(10% of the baseline mean, 0.25 s) (PREREG3 metric 14)."""
EXPLORATORY_BANNER = '> **EXPLORATORY, NOT EVIDENCE.** PREREG3-era Puffer dev numbers: about 20 candidates were scored on these same 1500 dev windows (selection-biased), under physics v3 with the defects of AUDIT_2026-10-16.md (RTT counted twice, oracle first decision, near-future RTT, unequal size information). Superseded by PREREG4.'
import json
from pathlib import Path
import numpy as np

M = [("Quality", "qoe_lin", "linear QoE", "Mb/s-equiv per segment", 1), ("Quality", "qoe_log", "log QoE", "per segment", 1),
     ("Quality", "qoe_hd", "HD QoE", "per segment", 1), ("Quality", "p1203", "P.1203 MOS (O46)", "1-5", 1),
     ("Quality", "top_share", "top-quality share", "fraction of segments at 10/16 Mb/s", 1),
     ("Stalls", "rebuffer_s", "rebuffer time", "s per session, excl. startup", -1),
     ("Stalls", "rebuffer_ratio", "rebuffer ratio", "fraction", -1), ("Stalls", "stall_count", "stall count", "per session", -1),
     ("Stalls", "longest_stall_s", "longest stall", "s", -1), ("Stalls", "stalled", "sessions stalled", "% of sessions", -1),
     ("Other", "bitrate_mbps", "mean bitrate", "Mb/s", 1), ("Other", "switches", "switch count", "per session", -1),
     ("Other", "switch_size_mbps", "switch size", "Mb/s per switch", -1), ("Startup", "startup_s", "startup delay", "s", -1)]
COLS = [("ML (P6)", None), ("tuned MPC", "mpc"), ("BOLA", "bola"), ("Pensieve v12", "pensieve_v12"),
        ("Pensieve ctrl13", "pensieve_ctrl13"), ("EWMA (dash.js Throughput)", "dashjs_throughput")]
B = 10000

def boot(d, cl):
    from abr.eval.clustered import replicate_means
    m = replicate_means(d, cl, B, 0)
    return np.quantile(m, 0.025), np.quantile(m, 0.975)

def fmt(key, v):
    if key == "stalled": return f"{100 * v:.1f}%"
    if key in ("rebuffer_ratio",): return f"{v:.4f}"
    if key in ("top_share",): return f"{v:.3f}"
    return f"{v:.3f}"

def main():
    rows = json.loads(Path("pipeline/dev_runs/p3/P6/rows.json").read_text())["rows"]
    seeds = [k for k in rows[0]["m"] if k.startswith("ml_s")]
    cl = [r["name"].split("#")[0] for r in rows]
    ml = {key: np.array([np.mean([r["m"][s][key] for s in seeds]) for r in rows]) for _, key, *_ in M}
    base = {b: {key: np.array([r["m"][b][key] for r in rows]) for _, key, *_ in M} for _, b in COLS if b}
    L = [EXPLORATORY_BANNER + "\n\n" + "# Puffer dev, 1500 windows (PREREG3 committed rows): ML = P6, 5-seed mean, PRE-PARITY\n",
         "PRE-PARITY: P6 planned with each rung's REAL next-segment size; the baselines plan with nominal sizes "
         "(PREREG3 parity audit). These numbers are NOT claimable. Marks on baseline cells: the ML vs that "
         "baseline, 95% recording-clustered bootstrap CI of the difference in the good direction: W = ML "
         "significantly better, T = tie (CI spans 0), L = ML significantly worse; startup uses non-inferiority "
         "(NI = non-inferior, margin max(10%, 0.25 s)). ** = best value in the row.\n",
         "| group | metric (unit, direction) | " + " | ".join(c for c, _ in COLS) + " |", "|---|---|" + "---|" * len(COLS)]
    summary = {b: {"W": 0, "T": 0, "L": 0} for _, b in COLS if b}
    for grp, key, name, unit, sign in M:
        vals = [ml[key].mean()] + [base[b][key].mean() for _, b in COLS if b]
        best = int(np.argmax([sign * v for v in vals]))
        cells = []
        for i, ((_, b), v) in enumerate(zip(COLS, vals)):
            txt = fmt(key, v)
            if b:
                lo, hi = boot(sign * (ml[key] - base[b][key]), cl)
                if key == "startup_s":
                    marg = max(0.1 * base[b][key].mean(), 0.25)
                    mark = "W" if lo > 0 else ("NI" if lo > -marg else "L")
                else:
                    mark = "W" if lo > 0 else ("L" if hi < 0 else "T")
                    summary[b][mark] += 1
                txt += f" ({mark})"
            cells.append(f"**{txt}**" if i == best else txt)
        L.append(f"| {grp} | {name} ({unit}; {'higher' if sign > 0 else 'lower'} better) | " + " | ".join(cells) + " |")
    L += ["", "ML vs each baseline over the 13 metrics (startup excluded): " +
          "; ".join(f"{c}: {summary[b]['W']} W / {summary[b]['T']} T / {summary[b]['L']} L" for c, b in COLS if b)]
    # one-seed PARITY planner P16 (ledger, 2026-10-15T20:46): difference vs tuned MPC on the same 1500 dev windows
    d16 = {"qoe_lin": 0.314, "qoe_log": 0.033, "qoe_hd": 0.016, "p1203": 0.094, "top_share": -0.0007, "rebuffer_s": 1.189,
           "rebuffer_ratio": 0.0055, "stall_count": 0.635, "longest_stall_s": 0.462, "stalled": 0.072,
           "bitrate_mbps": -0.043, "switches": -0.005, "switch_size_mbps": -0.356, "startup_s": 0.048}
    verdict = {"qoe_lin": "W", "qoe_log": "W", "p1203": "W", "rebuffer_s": "W", "rebuffer_ratio": "W", "stall_count": "W",
               "longest_stall_s": "W", "stalled": "W", "qoe_hd": "T", "top_share": "T", "switches": "T",
               "bitrate_mbps": "L", "switch_size_mbps": "L", "startup_s": "better (NI)"}
    L += ["", "# PARITY, ONE SEED: P16_p7par (P7's controller with nominal sizes + MPC first decision), seed 0 only\n",
          "From the cloud ledger (2026-10-15T20:46:12Z): per-metric difference vs tuned MPC on the same 1500 dev "
          "windows, in the good direction; P16 value = MPC value + difference (sign by direction). One seed: a "
          "development diagnostic, not a 5-seed result. W/T/L as reported by the cloud run (its own per-metric "
          "test vs MPC only).\n", "| group | metric (unit, direction) | ML parity P16 (seed 0) | tuned MPC | difference (good direction) | vs MPC |",
          "|---|---|---|---|---|---|"]
    for grp, key, name, unit, sign in M:
        mv = base["mpc"][key].mean(); p16 = mv + sign * d16[key]
        L.append(f"| {grp} | {name} ({unit}; {'higher' if sign > 0 else 'lower'} better) | {fmt(key, p16)} | {fmt(key, mv)} | "
                 f"{(f'{100 * d16[key]:+.1f} pp') if key == 'stalled' else f'{d16[key]:+.4f}'} | {verdict[key]} |")
    text = "\n".join(L) + "\n"
    Path("analysis_nistall/full_table.md").write_text(text)
    print(text)

main()
