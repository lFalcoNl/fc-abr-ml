#!/usr/bin/env python3
"""Full audit table of the frozen c2 controller on its two PREREG4 looks, from the committed rows (no simulation).

    cd abr_v2 && python ../pipeline/audit_prereg4.py

For the dev-confirm look (1,500 windows) and the single sealed test (3,000 windows): the registered tests of
PREREG4 section 6, recomputed independently of the gate code, for the 5-seed mean (the registered unit) and for
each of the 5 seeds on its own, against every comparator of the frozen near-best set (TTP-MPC, Pensieve-Puffer,
MPC) and, as a secondary result that is not part of the claim, BOLA.
  * QoE linear non-inferior:   mean(ML - B) > -0.02 x |mean B|
  * five stall metrics superior: rebuffer time, rebuffer ratio, stall count, longest stall, stalled share (B - ML > 0)
  * startup non-inferior:       mean(B - ML) > -max(10% of mean B, 0.25 s)
One-sided recording-clustered paired bootstrap, 10,000 resamples, p = (1 + #{<= boundary}) / 10,001, alpha 0.05;
the 95% CI is the two-sided 2.5/97.5 percentile interval. The claim is the intersection of all tests.
Writes pipeline/p4_runs/audit_c2.json and prints the markdown that is saved as SEALED_AUDIT_c2.md.
"""
from __future__ import annotations

import gzip
import json
from pathlib import Path

import numpy as np

from common import REPO, clustered_bootstrap, recording_of

LOOKS = {"dev-confirm": REPO / "pipeline/p4_runs/dev-confirm_c2", "sealed test": REPO / "pipeline/p4_runs/test_c2"}
CLAIM = ["ttp_mpc", "pensieve_puffer", "mpc"]
STALL = ["rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled"]
ALPHA = 0.05


def load(p: Path) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for line in gzip.open(p, "rt"):
        e = json.loads(line)
        out[e["row"]["name"]] = e["row"]["m"]
    return out


def tests(ml: dict[str, np.ndarray], b: dict[str, np.ndarray], cl: list[str], seed: int) -> dict[str, dict]:
    out = {}
    plan = [("qoe_lin_NI", "qoe_lin", ml["qoe_lin"] - b["qoe_lin"], 0.02 * abs(b["qoe_lin"].mean()))]
    plan += [(f"{m}_sup", m, b[m] - ml[m], 0.0) for m in STALL]
    plan += [("startup_NI", "startup_s", b["startup_s"] - ml["startup_s"], max(0.10 * b["startup_s"].mean(), 0.25))]
    for k, (name, _, diff, margin) in enumerate(plan):
        t = clustered_bootstrap(diff, cl, margin, ALPHA, seed + k)
        p = t.p_ni if name.endswith("NI") else t.p_sup
        ok = bool(p < ALPHA and (diff.mean() > -margin if name.endswith("NI") else diff.mean() > 0))
        out[name] = {"mean_diff_good": float(diff.mean()), "boundary": -margin if name.endswith("NI") else 0.0,
                     "ci95": [float(t.ci_low), float(t.ci_high)], "p": float(p), "pass": ok}
    return out


def main() -> None:
    cols = ["qoe_lin", "startup_s"] + STALL
    report: dict = {}
    md = ["# Audit of the frozen c2 controller (PREREG4), recomputed from the committed per-window rows", ""]
    for look, d in LOOKS.items():
        ml, base = load(d / "ml.jsonl.gz"), load(d / "baselines.jsonl.gz")
        names = sorted(set(ml) & set(base))
        cl = [recording_of(n) for n in names]
        seeds = sorted({k for r in ml.values() for k in r if k.startswith("ml_s")})
        per = {s: {m: np.array([ml[n][s][m] for n in names]) for m in cols} for s in seeds}
        pooled = {m: np.mean([per[s][m] for s in seeds], axis=0) for m in cols}
        comps = CLAIM + ["bola"]
        bm = {c: {m: np.array([base[n][c][m] for n in names]) for m in cols} for c in comps}
        md += [f"## {look}: {len(names)} windows, {len(set(cl))} recordings, ML seeds {len(seeds)}", "",
               "| controller | QoE linear | rebuffer s | rebuffer ratio | stall count | longest stall s | stalled share | startup s |",
               "|---|---|---|---|---|---|---|---|"]
        for nm, v in [("ML (5-seed mean)", pooled)] + [(s, per[s]) for s in seeds] + [(c, bm[c]) for c in comps]:
            md.append(f"| {nm} | " + " | ".join(f"{v[m].mean():.4f}" for m in ["qoe_lin"] + STALL + ["startup_s"]) + " |")
        md.append("")
        report[look] = {}
        for label, mlv, seed0 in [("5-seed mean (registered unit)", pooled, 4000)] + [(s, per[s], 4100 + 100 * i) for i, s in enumerate(seeds)]:
            md += [f"### {look}, {label}", "", "| comparator | test | ML better by | 95% CI | boundary | p | verdict |", "|---|---|---|---|---|---|---|"]
            report[look][label] = {}
            for c in comps:
                t = tests(mlv, bm[c], cl, seed0 + 10 * comps.index(c))
                allok = all(x["pass"] for x in t.values())
                report[look][label][c] = {"tests": t, "all_pass": allok}
                tag = "" if c in CLAIM else " (secondary, not part of the claim)"
                for name, x in t.items():
                    md.append(f"| {c}{tag} | {name} | {x['mean_diff_good']:+.4f} | [{x['ci95'][0]:+.4f}, {x['ci95'][1]:+.4f}] | {x['boundary']:+.4f} | {x['p']:.4f} | {'PASS' if x['pass'] else 'FAIL'} |")
                md.append(f"| **{c}** | **all 7** | | | | | **{'PASS' if allok else 'FAIL'}** |")
            claim_ok = all(report[look][label][c]["all_pass"] for c in CLAIM)
            report[look][label]["CLAIM"] = claim_ok
            md += ["", f"**Registered claim ({', '.join(CLAIM)}): {'PASS' if claim_ok else 'FAIL'}**", ""]
    (REPO / "pipeline/p4_runs/audit_c2.json").write_text(json.dumps(report, indent=1))
    print("\n".join(md))


if __name__ == "__main__":
    main()
