#!/usr/bin/env python3
"""Evaluate the adopted "no weakness" criterion (evidence/real10/v4/CRITERION.md) on a dev rows.json.

Usage: PYTHONPATH=src python scripts_real10_v4_criterion.py evidence/real10/v4/dev/<run>/rows.json [OUT.md]
"""
import json
import sys

import numpy as np
from scipy.stats import wilcoxon

C = ["dashjs_throughput", "bola", "dashjs_dynamic", "bba0", "hlsjs", "festive", "robustmpc"]
QOE_VARIANTS = ["qoe_mu4.3", "qoe_mu50", "log_qoe", "p1203_o46", "qoe_sw2", "qoe_sw4"]
STALL = ["rebuffer_s", "stall_events", "any_stall", "longest_stall_s", "startup_s"]
TRADE = {"bitrate_mbps": 1, "switches": -1, "smoothness": -1, "oscillations": -1}
SIGN = {**{m: 1 for m in QOE_VARIANTS}, **{m: -1 for m in STALL}, **TRADE}


def val(r: dict, c: str, m: str) -> float:
    x = r["m"][c]
    if m == "qoe_sw2":
        return x["qoe"] - x["qoe_smooth_pen"]
    if m == "qoe_sw4":
        return x["qoe"] - 3 * x["qoe_smooth_pen"]
    return float(x[m])


def bh(ps: list[float]) -> list[float]:
    n = len(ps); order = np.argsort(ps); adj = np.empty(n); prev = 1.0
    for rank, i in reversed(list(enumerate(order, 1))):
        prev = min(prev, ps[i] * n / rank); adj[i] = prev
    return list(adj)


def worse_than(rows: list, v: str, m: str, comps: list[str]) -> list[str]:
    """Competitors against which variant v is significantly worse on metric m (BH over comps)."""
    ps, ds = [], []
    for c in comps:
        d = SIGN[m] * (np.array([val(r, v, m) for r in rows]) - np.array([val(r, c, m) for r in rows]))
        ds.append(d.mean())
        ps.append(1.0 if np.all(d == 0) else float(wilcoxon(d).pvalue))
    adj = bh(ps) if comps else []
    return [f"{c} ({ds[i]:+.3f}, p_adj {adj[i]:.2g})" for i, c in enumerate(comps) if adj[i] < 0.05 and ds[i] < 0]


def good_qoe(rows: list) -> list[str]:
    """Competitors whose pooled primary QoE is not significantly below the best competitor's."""
    mean = {c: np.mean([r["m"][c]["qoe"] for r in rows]) for c in C}
    best = max(C, key=mean.get)
    out = [best]
    for c in C:
        if c == best:
            continue
        d = np.array([r["m"][best]["qoe"] - r["m"][c]["qoe"] for r in rows])
        if not (wilcoxon(d).pvalue < 0.05 and d.mean() > 0):
            out.append(c)
    return out


def main() -> None:
    d = json.load(open(sys.argv[1]))
    parts = {"all": d["rows"],
             "irish4g": [r for r in d["rows"] if r["group"].startswith("ireland_4g:")],
             "v3pool": [r for r in d["rows"] if not r["group"].startswith("ireland_4g:")]}
    # competitors = every controller in the rows that is not a scored variant (the 7, plus Pensieve
    # when the run added it: CRITERION.md amendment 1)
    global C
    C = [n for n in d["rows"][0]["m"] if n not in d["specs"]]
    variants = [v for v in d["rows"][0]["m"] if v not in C]
    lines = [f"# No-weakness criterion (CRITERION.md) on {sys.argv[1]}\n"]
    summary = {}
    for part, rows in parts.items():
        gq = good_qoe(rows)
        lines += [f"\n## {part} (n={len(rows)}); good-QoE competitors for B: {', '.join(gq)}\n",
                  "| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |",
                  "|---|---|---|---|---|"]
        detail = []
        for v in variants:
            a1 = d["weak_spots"].get(part, {}).get(v, {}).get("fails", [])
            a2 = {m: w for m in QOE_VARIANTS if (w := worse_than(rows, v, m, C))}
            b = {m: w for m in STALL if (w := worse_than(rows, v, m, gq))}
            ok = not a1 and not a2 and not b
            summary.setdefault(v, {})[part] = ok
            lines.append(f"| {v} | {len(a1)} | {sum(map(len, a2.values()))} | {sum(map(len, b.values()))} | "
                         f"{'**PASS**' if ok else 'no'} |")
            c = {m: w for m in TRADE if (w := worse_than(rows, v, m, C))}
            others = [x for x in C if x not in gq]
            c.update({f"{m} (vs competitors below the best QoE)": w for m in STALL
                      if (w := worse_than(rows, v, m, others))})
            detail.append(f"\n### {part} / {v}\n" + "".join(f"* A1 {f}\n" for f in a1)
                          + "".join(f"* A2 {m} worse vs {', '.join(w)}\n" for m, w in a2.items())
                          + "".join(f"* B {m} worse vs {', '.join(w)}\n" for m, w in b.items())
                          + "".join(f"* C (trade-off) {m} worse vs {', '.join(w)}\n" for m, w in c.items()))
        lines += detail
    lines.append("\n## Overall: PASS on all three parts\n")
    lines += [f"* {v}: {'PASS' if all(s.values()) else 'no'} ({', '.join(p for p, ok in s.items() if ok) or 'none'})"
              for v, s in summary.items()]
    text = "\n".join(lines) + "\n"
    if len(sys.argv) > 2:
        open(sys.argv[2], "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
