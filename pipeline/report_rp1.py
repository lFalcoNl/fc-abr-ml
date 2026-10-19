#!/usr/bin/env python3
"""Markdown tables for the finished RP1 look, from its committed outputs only (never the trace windows).

    cd abr_v2 && python ../pipeline/report_rp1.py > ../pipeline/rp1_runs/TABLES.md

Reads pipeline/rp1_runs/result.json (written by gate_rp1.py) and rows.jsonl. Prints:
  1. the registered tests of claim_rp1 (primary, then secondary) in the real player;
  2. the same claim scored by the simulator on the same windows (sim-to-real agreement, not registered);
  3. descriptive means per window, real and simulated, plus browser hiccups and machine CPU per session.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from report6 import _p

PIPE = Path(__file__).resolve().parent
OUT = PIPE / "rp1_runs"
METRICS = ("qoe_lin", "rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled", "startup_s",
           "bitrate_mbps", "switches")


def tests(claim: dict) -> list[str]:
    u = claim["units"]["mean"]["ttp_mpc"]["tests"]
    out = ["| metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |",
           "|---|---|---|---|---|---|---|"]
    for m, t in u.items():
        out.append(f"| {m} | {t['test']} | {t['mean_diff_good']:+.4f} | {t['boundary']:+.4f} | "
                   f"[{t['ci95'][0]:+.4f}, {t['ci95'][1]:+.4f}] | {_p(t['p'])} | {'PASS' if t['pass'] else 'FAIL'} |")
    return out


def main() -> None:
    res = json.loads((OUT / "result.json").read_text())
    rows = [json.loads(x) for x in (OUT / "rows.jsonl").read_text().splitlines() if x.strip()]
    c, sim = res["claim"], res["same_windows_simulated"]
    lines = ["# RP1: real-player test of h1 against TTP-MPC (Fugu approximation)\n",
             f"Windows: {c['n_windows']}, recordings (clusters): {c['n_recordings']}, bootstrap seed {c['bootstrap_seed']}. "
             "Claim: claim_rp1 (PREREG_RP1.md section 3).\n",
             f"**Primary PASS: {c['PASS']}.** Confirm bootstrap seed PASS: {res['confirm_PASS']}. "
             f"Secondary (strict) PASS: {c['secondary']['PASS']}.",
             "\n## Primary (registered), real player\n", *tests(c),
             "\n## Secondary (registered, decides nothing): strict superiority, real player\n", *tests(c["secondary"]),
             "\n## Not registered: the primary claim scored by the simulator on the same windows\n",
             f"Simulated PASS: {sim['PASS']}.\n", *tests(sim),
             "\n## Descriptive means per window\n",
             "| source | policy | " + " | ".join(METRICS) + " |", "|---|---" + "|---" * len(METRICS) + "|"]
    for src in ("real", "sim"):
        for pol, label in (("ml", "ML (h1, seed i mod 5)"), ("ttp_mpc", "TTP-MPC")):
            lines.append(f"| {src} | {label} | " + " | ".join(
                f"{np.mean([r[src][pol][m] for r in rows]):.4f}" for m in METRICS) + " |")
    hic = {p: np.mean([r["hiccups"][p] for r in rows]) for p in ("ml", "ttp_mpc")}
    cpu = [v for r in rows for v in r["cpu_busy"].values()]
    lines += [f"\nBrowser hiccups per session: ML {hic['ml']:.3f}, TTP-MPC {hic['ttp_mpc']:.3f}. "
              f"Machine CPU per session: mean {np.mean(cpu):.2f}, max {np.max(cpu):.2f}."]
    print("\n".join(lines))


if __name__ == "__main__":
    main()
