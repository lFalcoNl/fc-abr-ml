#!/usr/bin/env python3
"""Held-out standings and the pre-registered verdict, read from the committed reports.

For each candidate: per substrate, every controller's QoE (corrected metric, legacy alongside),
mean startup wait, total rebuffering, the paired Wilcoxon + BH-FDR comparison against each
baseline with episode wins, and the position against the corrected clairvoyant ceiling. Then
the pre-registered question, answered mechanically: is the candidate significantly ahead of the
BEST baseline on real held-out traces (BH-FDR adjusted p < 0.05)?
"""
import json
import sys
from pathlib import Path

LABEL = {"fcabr_full": "FC-ABR", "fcabr_safe": "certificate-only", "pensieve": "Pensieve",
         "comyco": "Comyco", "ewma": "EWMA", "bola": "BOLA", "robustmpc": "RobustMPC"}


def show(art: Path) -> dict:
    f = json.loads((art / "report_both.json").read_text())
    lg = json.loads((art / "report_both_legacy.json").read_text())
    verdict = {}
    print(f"\n{'#' * 96}\n{art.name}   [{f.get('metric', '?')}]\n{'#' * 96}")
    for sub in ("synthetic", "real"):
        d, dl = f[sub], lg[sub]
        legacy = {s["name"]: s["qoe_mu16"] for s in dl["summaries"]}
        st = d.get("startup_s_mean", {})
        rows = sorted(d["summaries"], key=lambda s: -s["qoe_mu16"])
        print(f"\n  {sub.upper()}  n = {d['n_sessions']}   corrected ceiling {d['ceiling_mu16']:.3f}")
        print(f"  {'#':>2} {'controller':>16} {'QoE corr':>9} {'QoE legacy':>10} {'startup s':>9} "
              f"{'rebuf s':>8} {'stall ep':>8}")
        for i, s in enumerate(rows, 1):
            print(f"  {i:>2} {LABEL[s['name']]:>16} {s['qoe_mu16']:9.3f} {legacy[s['name']]:10.3f} "
                  f"{st.get(s['name'], float('nan')):9.2f} {s['total_rebuffer_s']:8.1f} {s['stall_sessions']:8d}")
        ours = next(s for s in d["summaries"] if s["name"] == "fcabr_full")["qoe_mu16"]
        print(f"     FC-ABR is {ours / d['ceiling_mu16']:.1%} of the corrected ceiling "
              f"({d['ceiling_mu16'] - ours:+.3f} short)")
        print(f"\n  {'FC-ABR vs':>16} {'mean diff':>9} {'95% CI':>18} {'p_adj':>7} {'effect':>7} {'wins':>7} sig")
        for c in sorted(d["comparisons_mu16"], key=lambda c: -c["mean_diff"]):
            print(f"  {LABEL[c['baseline']]:>16} {c['mean_diff']:+9.3f} "
                  f"[{c['ci_low']:+.2f},{c['ci_high']:+.2f}]{'':>3} {c['p_adjusted']:7.4f} "
                  f"{c['rank_biserial']:+7.2f} {c['wins']:3d}/{c['n']:<3d} {'YES' if c['significant'] else 'no'}")
        base = [s for s in d["summaries"] if s["name"] not in ("fcabr_full",)]
        best = max(base, key=lambda s: s["qoe_mu16"])
        cmp_best = next(c for c in d["comparisons_mu16"] if c["baseline"] == best["name"])
        verdict[sub] = {"best_baseline": best["name"], "best_qoe": best["qoe_mu16"], "ours": ours,
                        "margin": ours - best["qoe_mu16"],
                        "margin_pct": (ours - best["qoe_mu16"]) / abs(best["qoe_mu16"]),
                        "p_adj": cmp_best["p_adjusted"], "significant_win":
                            bool(cmp_best["significant"] and cmp_best["mean_diff"] > 0),
                        "wins": f"{cmp_best['wins']}/{cmp_best['n']}"}
    for sub in ("synthetic", "real"):
        v = verdict[sub]
        kind = ("SIGNIFICANT WIN" if v["significant_win"] else
                ("not significant (tie)" if v["p_adj"] >= 0.05 else "SIGNIFICANT LOSS"))
        print(f"\n  VERDICT {sub}: vs best baseline {LABEL[v['best_baseline']]} {v['best_qoe']:.3f}: "
              f"FC-ABR {v['ours']:.3f}, margin {v['margin']:+.3f} ({100 * v['margin_pct']:+.1f}%), "
              f"p_adj {v['p_adj']:.4f}, won {v['wins']} -> {kind}")
    return verdict


if __name__ == "__main__":
    out = {a: show(Path(a)) for a in sys.argv[1:]}
    Path("artifacts/verdict_v7_v8.json").write_text(json.dumps(out, indent=2))
