#!/usr/bin/env python3
"""Markdown tables for a finished PREREG5 look, from its committed outputs only (never the trace windows).

    cd abr_v2 && python ../pipeline/report5.py <dev-confirm5|test5|dev_select> [c2r] > ../pipeline/p4_runs/p5/<kind>_c2r/TABLES.md

Reads pipeline/p4_runs/p5/<kind>_<tag>/result.json (the registered claim, written by gate5.py or ml5.py score) and
rows.jsonl (per-window metrics). Prints:
  1. the registered tests: for each unit (5-seed mean, ml_s0..ml_s4) and comparator, the mean difference in the good
     direction, its boundary, the 95% interval and the one-sided p of the recording-clustered paired bootstrap
     (10,000 resamples), and PASS/FAIL, exactly as stored in result.json;
  2. descriptive means of every policy (QoE, the five stall metrics, startup, bitrate, switches);
  3. descriptive, NOT registered: bitrate and switches differences (5-seed mean minus comparator) with a two-sided
     95% interval from the same clustered bootstrap.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
from common import clustered_bootstrap, recording_of  # noqa: E402

COMPARATORS = ("ttp_mpc", "mpc", "pensieve_puffer")
LABEL = {"ttp_mpc": "TTP-MPC (+startup rule)", "mpc": "MPC (+startup rule)", "pensieve_puffer": "Pensieve-Puffer"}
TESTS = ("qoe_lin", "rebuffer_s_sup", "rebuffer_ratio_sup", "stall_count_sup", "longest_stall_s_sup", "stalled_sup",
         "startup_NI")
METRICS = ("qoe_lin", "rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled", "startup_s",
           "bitrate_mbps", "switches")
SEEDS = [f"ml_s{i}" for i in range(5)]


def _p(p: float) -> str:
    return "1e-4 (floor)" if p < 1.0001e-4 else f"{p:.4f}"


def registered(claim: dict) -> list[str]:
    out = []
    for unit, res in claim["units"].items():
        out += [f"\n### Unit: {'5-seed mean' if unit == 'mean' else unit} ({'PASS' if res['PASS'] else 'FAIL'})\n",
                "| comparator | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |",
                "|---|---|---|---|---|---|---|"]
        for c in COMPARATORS:
            tests = res[c]["tests"]
            for name in TESTS:
                key = next(k for k in tests if k.startswith(name))
                t = tests[key]
                out.append(f"| {LABEL[c]} | {key} | {t['mean_diff_good']:+.4f} | {t['boundary']:+.4f} | "
                           f"[{t['ci95'][0]:+.4f}, {t['ci95'][1]:+.4f}] | {_p(t['p'])} | {'PASS' if t['pass'] else 'FAIL'} |")
    return out


def descriptive(rows: list[dict]) -> list[str]:
    pols = list(COMPARATORS) + SEEDS
    val = {p: {m: np.array([r["m"][p][m] for r in rows]) for m in METRICS} for p in pols}
    val["ML 5-seed mean"] = {m: np.mean([val[s][m] for s in SEEDS], axis=0) for m in METRICS}
    out = ["\n## Descriptive means per window\n", "| policy | " + " | ".join(METRICS) + " |",
           "|---" * (len(METRICS) + 1) + "|"]
    for p in ["ML 5-seed mean", *SEEDS, *COMPARATORS]:
        out.append(f"| {LABEL.get(p, p)} | " + " | ".join(f"{val[p][m].mean():.4f}" for m in METRICS) + " |")
    cl = [recording_of(r["name"]) for r in rows]
    out += ["\n## Descriptive (not registered): bitrate and switches, 5-seed mean minus comparator\n",
            "Two-sided 95% interval of the recording-clustered paired bootstrap (10,000 resamples).\n",
            "| comparator | metric | mean diff | 95% CI |", "|---|---|---|---|"]
    for ci, c in enumerate(COMPARATORS):
        for mi, m in enumerate(("bitrate_mbps", "switches")):
            d = val["ML 5-seed mean"][m] - val[c][m]
            t = clustered_bootstrap(d, cl, 0.0, 0.05, 9000 + 10 * ci + mi)
            out.append(f"| {LABEL[c]} | {m} | {d.mean():+.4f} | [{t.ci_low:+.4f}, {t.ci_high:+.4f}] |")
    out += ["\n## Descriptive (not registered): where the QoE difference comes from (5-seed mean minus comparator)\n",
            "Linear QoE per window = mean bitrate - 16 x (rebuffer + startup) / 49 - switches x mean switch size / 49 "
            "(49 segments; `residual` is what these terms leave unexplained).\n",
            "| comparator | QoE diff | quality (bitrate) | rebuffering | startup | smoothness | residual |",
            "|---|---|---|---|---|---|---|"]
    for c in COMPARATORS:
        def terms(p: str) -> dict[str, float]:
            m = {k: np.array([r["m"][p][k] for r in rows]) for k in ("qoe_lin", "bitrate_mbps", "rebuffer_s",
                                                                   "startup_s", "switches", "switch_size_mbps")}
            return {"qoe": m["qoe_lin"].mean(), "quality": m["bitrate_mbps"].mean(),
                    "rebuf": -16 * m["rebuffer_s"].mean() / 49, "startup": -16 * m["startup_s"].mean() / 49,
                    "smooth": -(m["switches"] * m["switch_size_mbps"]).mean() / 49}
        ml = {k: np.mean([terms(s)[k] for s in SEEDS]) for k in ("qoe", "quality", "rebuf", "startup", "smooth")}
        b = terms(c)
        d = {k: ml[k] - b[k] for k in ml}
        res = d["qoe"] - d["quality"] - d["rebuf"] - d["startup"] - d["smooth"]
        out.append(f"| {LABEL[c]} | {d['qoe']:+.4f} | {d['quality']:+.4f} | {d['rebuf']:+.4f} | {d['startup']:+.4f} | "
                   f"{d['smooth']:+.4f} | {res:+.4f} |")
    return out


def main() -> None:
    kind = sys.argv[1]
    tag = sys.argv[2] if len(sys.argv) > 2 else "c2r"
    d = PIPE / "p4_runs" / "p5" / f"{kind}_{tag}"
    res = json.loads((d / "result.json").read_text())
    claim = res.get("claim", res)
    rows = [json.loads(x)["row"] for x in (d / "rows.jsonl").read_text().splitlines() if x.strip()]
    lines = [f"# PREREG5 {kind}: {tag}\n",
             f"Windows: {claim['n_windows']}, recordings (clusters): {claim['n_recordings']}, "
             f"bootstrap seed {claim['bootstrap_seed']}. QoE mode: {json.dumps(claim['qoe_mode'])}.\n",
             f"**Overall PASS (every unit, comparator and test): {claim['PASS']}.** "
             f"5-seed mean only: {claim['PASS_mean_only']}."
             + (f" Confirm bootstrap seed PASS: {res['confirm_PASS']}." if "confirm_PASS" in res else "")]
    lines += ["\n## Registered tests"] + registered(claim) + descriptive(rows)
    print("\n".join(lines))


if __name__ == "__main__":
    main()
