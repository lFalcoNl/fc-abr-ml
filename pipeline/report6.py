#!/usr/bin/env python3
"""Markdown tables for a finished PREREG6 or PREREG7 look, from its committed outputs only (never the trace windows).

    cd abr_v2 && python ../pipeline/report6.py <confirm6|test6> [h1] > ../pipeline/p6_runs/<kind>_h1/TABLES.md
    cd abr_v2 && python ../pipeline/report6.py test7 [h1] > ../pipeline/p7_runs/test7_h1/TABLES.md

Reads pipeline/p{6,7}_runs/<kind>_<tag>/result.json (written by gate6.py or gate7.py) and rows.jsonl. Prints:
  1. the registered tests (claim6.PREREG6_SPEC, or claim7's primary and secondary claims) for the 5-seed mean and
     each seed, against every comparator:
     test type, mean difference in the good direction, boundary, 95% interval, one-sided p, PASS/FAIL;
  2. descriptive means of every policy (QoE, the five stall metrics, startup, bitrate, switches);
  3. descriptive, not registered: the QoE difference split into quality, rebuffering, startup and smoothness.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

PIPE = Path(__file__).resolve().parent
LABEL = {"ttp_mpc": "TTP-MPC (Fugu approx., +startup rule)", "ttp_mpc6": "TTP-MPC6 (data-parity predictor)",
         "mpc": "MPC (+startup rule)", "pensieve_puffer": "Pensieve-Puffer"}
METRICS = ("qoe_lin", "rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled", "startup_s",
           "bitrate_mbps", "switches")
SEEDS = [f"ml_s{i}" for i in range(5)]


def _p(p: float) -> str:
    return "1e-4 (floor)" if p < 1.0001e-4 else f"{p:.4f}"


def registered(claim: dict) -> list[str]:
    comps = list(claim["spec"])
    out = []
    for unit, res in claim["units"].items():
        out += [f"\n### {'5-seed mean' if unit == 'mean' else unit}: {'PASS' if res['PASS'] else 'FAIL'}\n",
                "| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |",
                "|---|---|---|---|---|---|---|---|"]
        for c in comps:
            for m, t in res[c]["tests"].items():
                out.append(f"| {LABEL.get(c, c)} | {m} | {t['test']} | {t['mean_diff_good']:+.4f} | {t['boundary']:+.4f} | "
                           f"[{t['ci95'][0]:+.4f}, {t['ci95'][1]:+.4f}] | {_p(t['p'])} | {'PASS' if t['pass'] else 'FAIL'} |")
    return out


def descriptive(rows: list[dict], comps: list[str]) -> list[str]:
    val = {p: {m: np.array([r["m"][p][m] for r in rows]) for m in METRICS} for p in comps + SEEDS}
    val["ML 5-seed mean"] = {m: np.mean([val[s][m] for s in SEEDS], axis=0) for m in METRICS}
    out = ["\n## Descriptive means per window\n", "| policy | " + " | ".join(METRICS) + " |",
           "|---" * (len(METRICS) + 1) + "|"]
    for p in ["ML 5-seed mean", *SEEDS, *comps]:
        out.append(f"| {LABEL.get(p, p)} | " + " | ".join(f"{val[p][m].mean():.4f}" for m in METRICS) + " |")

    def terms(p: str) -> dict[str, float]:
        m = {k: np.array([r["m"][p][k] for r in rows]) for k in ("qoe_lin", "bitrate_mbps", "rebuffer_s", "startup_s",
                                                                 "switches", "switch_size_mbps")}
        return {"qoe": m["qoe_lin"].mean(), "quality": m["bitrate_mbps"].mean(), "rebuf": -16 * m["rebuffer_s"].mean() / 49,
                "startup": -16 * m["startup_s"].mean() / 49, "smooth": -(m["switches"] * m["switch_size_mbps"]).mean() / 49}
    out += ["\n## Descriptive (not registered): where the QoE difference comes from (5-seed mean minus comparator)\n",
            "Linear QoE = mean bitrate - 16 x (rebuffer + startup) / 49 - switches x mean switch size / 49.\n",
            "| comparator | QoE diff | quality | rebuffering | startup | smoothness | residual |", "|---|---|---|---|---|---|---|"]
    ml = {k: np.mean([terms(s)[k] for s in SEEDS]) for k in ("qoe", "quality", "rebuf", "startup", "smooth")}
    for c in comps:
        b = terms(c)
        d = {k: ml[k] - b[k] for k in ml}
        res = d["qoe"] - d["quality"] - d["rebuf"] - d["startup"] - d["smooth"]
        out.append(f"| {LABEL[c]} | {d['qoe']:+.4f} | {d['quality']:+.4f} | {d['rebuf']:+.4f} | {d['startup']:+.4f} | "
                   f"{d['smooth']:+.4f} | {res:+.4f} |")
    return out


def main() -> None:
    kind = sys.argv[1]
    tag = sys.argv[2] if len(sys.argv) > 2 else "h1"
    prereg = "PREREG7" if kind == "test7" else "PREREG6"
    d = PIPE / ("p7_runs" if prereg == "PREREG7" else "p6_runs") / f"{kind}_{tag}"
    res = json.loads((d / "result.json").read_text())
    claim = res["claim"]
    rows = [json.loads(x)["row"] for x in (d / "rows.jsonl").read_text().splitlines() if x.strip()]
    source = "claim7.PRIMARY (PREREG7.md)" if prereg == "PREREG7" else "claim6.PREREG6_SPEC (PREREG6.md section 3)"
    lines = [f"# {prereg} {kind}: {tag}\n",
             f"Windows: {claim['n_windows']}, recordings (clusters): {claim['n_recordings']}, bootstrap seed "
             f"{claim['bootstrap_seed']}. Claim: {source}.\n",
             f"**Overall PASS (every unit, comparator and test): {claim['PASS']}.** 5-seed mean only: "
             f"{claim['PASS_mean_only']}. Confirm bootstrap seed PASS: {res['confirm_PASS']}."]
    lines += ["\n## Registered tests"] + registered(claim)
    if "secondary" in claim:
        sec = claim["secondary"]
        lines += [f"\n## Secondary claim (claim7.SECONDARY, bootstrap seed {sec['bootstrap_seed']}): "
                  f"{'PASS' if sec['PASS'] else 'FAIL'} (5-seed mean only: {sec['PASS_mean_only']})"] + registered(sec)
    lines += descriptive(rows, list(claim["spec"]))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
