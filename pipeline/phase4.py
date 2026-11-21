#!/usr/bin/env python3
"""PREREG4 Phase 4 / loop evaluation of one candidate on dev-select under the confirmatory physics (A1).

    cd abr_v2 && python ../pipeline/phase4.py <candidate tag>     # needs p4_runs/p0ab and p4_runs/ml_<tag>_ab

Writes p4_runs/ml_<tag>_ab/phase4.json and .md:
* the PRIMARY gate (Amendment P4-1): comparator by rule within TTP-MPC / Pensieve-Puffer / BOLA, with the
  add-back of any dropped baseline within 2% of the bar, and the section 6 claim (intersection-union, 95% CIs);
* every claim component against each primary baseline (secondary: the claim is against the near-best set only);
* an appendix of all 12 baselines' means (labelled non-primary);
* the dev-select selection ledger: every candidate ever scored on dev-select (selection-bias tracking).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from p4 import BASELINES4, OUT, PRIMARY, STALL_METRICS, claim, load_rows, ml_values, primary_comparator

KEYS = ["qoe_lin", *STALL_METRICS, "bitrate_mbps", "switches", "startup_s", "abandons"]


def main() -> None:
    tag = sys.argv[1]
    d = OUT / f"ml_{tag}_ab"
    rows = load_rows([OUT / "p0ab" / "baselines.jsonl", d / "ml.jsonl"])
    pooled = {b: float(np.mean([r["m"][b]["qoe_lin"] for r in rows])) for b in BASELINES4}
    comp = primary_comparator(pooled)
    gate = claim(rows, comp["near_best"])
    per_primary = {b: claim(rows, [b])["against"][b] for b in PRIMARY}
    ml_mean = {k: float(np.mean(ml_values(rows, k))) for k in KEYS}
    base_mean = {b: {k: float(np.mean([r["m"][b][k] for r in rows])) for k in KEYS} for b in BASELINES4}
    seeds = {f"ml_s{i}": {k: float(np.mean([r["m"][f"ml_s{i}"][k] for r in rows])) for k in ("qoe_lin", "rebuffer_s", "stalled")}
             for i in range(5)}
    ledger = sorted(p.parent.name for p in OUT.glob("ml_*/ml.jsonl"))
    res = {"candidate": tag, "comparator": comp, "gate": gate, "per_primary": per_primary, "ml": ml_mean,
           "ml_seeds": seeds, "baselines": base_mean, "dev_select_candidates_scored": ledger,
           "note": "dev-select is the selection set; only dev-confirm and the sealed test are evidence"}
    (d / "phase4.json").write_text(json.dumps(res, indent=1))

    def mark(t: dict) -> str:
        return "W" if t["pass"] else ("L" if t["ci95"][1] < t["boundary"] else "T")

    L = [f"# Phase 4 / loop: candidate {tag} on dev-select (1500 windows, physics v4 + A1, 5 seeds)\n",
         "> dev-select is the selection set (" + str(len(ledger)) + " candidate runs scored on it so far: "
         + ", ".join(ledger) + "). Not evidence; dev-confirm and the sealed test are.\n",
         f"Primary comparator by rule: **{comp['best']}**; near-best set {comp['near_best']}; added back: {comp['added_back'] or 'none'}.\n",
         f"## PREREG4 gate: **{'PASS' if gate['PASS'] else 'FAIL'}**\n",
         "| component vs " + ", ".join(comp["near_best"]) + " | ML minus B (good direction) | boundary | 95% CI | p | pass |",
         "|---|---|---|---|---|---|"]
    for b, a in gate["against"].items():
        for k, t in a["tests"].items():
            L.append(f"| {b}: {k} | {t['mean_diff_good']:+.4f} | {t['boundary']:+.4f} | [{t['ci95'][0]:+.4f}, {t['ci95'][1]:+.4f}] | {t['p']} | {t['pass']} |")
    L += ["", "## Against each primary baseline (W better, T tie, L worse; secondary for non-comparators)\n",
          "| baseline | " + " | ".join(k.replace("_sup", "").replace("_NI", " NI") for k in next(iter(per_primary.values()))["tests"]) + " |",
          "|---|" + "---|" * len(next(iter(per_primary.values()))["tests"])]
    for b, a in per_primary.items():
        L.append(f"| {b} | " + " | ".join(mark(t) for t in a["tests"].values()) + " |")
    L += ["", "## Means (ML = per-window mean over 5 seeds)\n", "| controller | " + " | ".join(KEYS) + " |",
          "|---|" + "---|" * len(KEYS), "| **ML " + tag + "** | " + " | ".join(f"{ml_mean[k]:.4f}" for k in KEYS) + " |"]
    for b in PRIMARY:
        L.append(f"| {b} (primary) | " + " | ".join(f"{base_mean[b][k]:.4f}" for k in KEYS) + " |")
    L += ["", "### Appendix (non-primary, Amendment P4-1): the other baselines on dev-select\n",
          "| controller | " + " | ".join(KEYS) + " |", "|---|" + "---|" * len(KEYS)]
    for b in sorted((b for b in BASELINES4 if b not in PRIMARY), key=lambda b: -base_mean[b]["qoe_lin"]):
        L.append(f"| {b} | " + " | ".join(f"{base_mean[b][k]:.4f}" for k in KEYS) + " |")
    L += ["", "Seed spread: " + ", ".join(f"{s} QoE {v['qoe_lin']:.3f} rebuf {v['rebuffer_s']:.3f} stalled {100 * v['stalled']:.1f}%"
                                         for s, v in seeds.items())]
    (d / "phase4.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
