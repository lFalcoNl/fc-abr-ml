#!/usr/bin/env python3
"""Hard-scenario comparison (HARD_SCENARIO_RULE.md): every controller on the 5 hard types, every metric
of abr.eval.extra_metrics, paired statistics.

Usage:
  PYTHONPATH=src python scripts_hard_report.py dev     <lock.json> <out.json>   # seeds 300..339, any time
  PYTHONPATH=src python scripts_hard_report.py confirm <lock.json> <out.json>   # seeds 400..439, ONCE

<lock.json> names the frozen controllers: {"ml": {"bank": ..., "cfg": {...}}, "ml_ablations": {...},
"pensieve": {"pensieve_hard": "artifacts/...pt", ...}, "sha256": {path: digest}}. For "confirm" every
listed file must match its digest, and an existing output is never overwritten (scored once).
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from pathlib import Path

import numpy as np
from scipy import stats

from abr.cli import _roster
from abr.config import Config
from abr.eval.extra_metrics import METRIC_TABLE, session_metrics
from abr.eval.simulator import SimConfig, simulate
from abr.hard_suite import CONFIRM_SEEDS, DEV_SEEDS, HARD_TYPES, hard_suite

ML = "lookahead_ml"
_G: dict = {}


def sha256(path: str) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _controllers(lock: dict) -> dict:
    import torch

    from abr.policy.lookahead import LookaheadConfig, LookaheadPolicy, WorldBank
    from abr.policy.pensieve import PensievePolicy, RttInputs
    from abr.training.pensieve_rl import load_pensieve

    torch.set_num_threads(1)
    cfg = Config()
    r = _roster(cfg, None)
    pols = {k: r[k] for k in ("ewma", "bola", "robustmpc", "fcabr_safe")}
    for name, path in {**lock.get("pensieve", {}), **lock.get("reference", {})}.items():
        net, _ = load_pensieve(path)
        pols[name] = PensievePolicy(net, cfg.ladder, name=name,
                                    extra_fn=RttInputs() if net.n_extra == RttInputs.n else None)
    banks: dict = {}
    for name, spec in [(lock["ml"].get("name", ML), lock["ml"])] + list(lock.get("ml_ablations", {}).items()):
        if spec.get("kind") == "riskctl":
            from abr.policy.riskctl import EmpiricalPredictor, NetPredictor, RiskConfig, RiskControlledMPC
            from abr.training.capacity import load_capacity
            pred = EmpiricalPredictor() if spec["net"] == "emp" else NetPredictor(load_capacity(spec["net"])[0])
            pols[name] = RiskControlledMPC(pred, cfg.ladder, replace(RiskConfig(), **spec["cfg"]), name=name)
            continue
        bank = banks.setdefault(spec["bank"], WorldBank.load(spec["bank"]))
        lc = replace(LookaheadConfig(), **{k: tuple(v) if isinstance(v, list) else v for k, v in spec["cfg"].items()})
        bn = spec.get("base_net")
        base = ([load_pensieve(b)[0] for b in bn] if isinstance(bn, list) else load_pensieve(bn)[0]) if bn else None
        pols[name] = LookaheadPolicy(bank, cfg.ladder, lc, name=name, base_net=base)
    return pols


def _init(lock: dict, seeds: tuple[int, ...], ceiling: bool) -> None:
    _G["suite"] = hard_suite(seeds)
    _G["pols"] = _controllers(lock)
    _G["ceiling"] = ceiling


def _ep(i: int) -> dict:
    cfg = Config()
    group, tr = _G["suite"][i]
    row: dict = {"group": group, "seed": tr.seed, "m": {}}
    for name, pol in _G["pols"].items():
        s = simulate(pol, tr, cfg.ladder, SimConfig(policy=cfg.policy))
        row["m"][name] = session_metrics(s, tr)
    if _G["ceiling"]:
        from abr.eval.ceiling import best_schedule
        from abr.eval.metrics import faithful_qoe
        ce = best_schedule(tr, cfg.ladder, cfg.policy, cfg.eval.mu_primary, 64)
        row["ceiling"] = max(faithful_qoe(ce, 16.0).qoe, max(m["qoe"] for m in row["m"].values()))
    return row


def bh(p: np.ndarray) -> np.ndarray:
    o = np.argsort(p)
    adj = np.empty(len(p))
    run = 1.0
    for i in range(len(p) - 1, -1, -1):
        run = min(run, p[o[i]] * len(p) / (i + 1))
        adj[o[i]] = run
    return adj


def report(rows: list[dict], ml: str, baselines: list[str], ablations: list[str],
           groups: tuple[str, ...] = HARD_TYPES, pooled_label: str = "all hard") -> str:
    def vals(name: str, key: str, group: str | None = None) -> np.ndarray:
        return np.asarray([r["m"][name].get(key, np.nan) for r in rows if group is None or r["group"] == group])

    names = baselines + [ml] + ablations
    counts = ", ".join(f"{g} {sum(r['group'] == g for r in rows)}" for g in groups)
    L = [f"Sessions: {len(rows)} over {len(groups)} groups ({counts}). "
         "Primary metric: faithful linear QoE, mu = 16, startup priced.\n"]

    # 1. primary metric per type
    L += ["## Primary metric: mean QoE per type (bold = best)\n",
          "| controller | " + " | ".join(groups) + " | " + pooled_label + " |", "|---|" + "---|" * (len(groups) + 1)]
    means = {n: {g: float(np.nanmean(vals(n, "qoe", g))) for g in groups} for n in names}
    for n in names:
        means[n]["all"] = float(np.mean([means[n][g] for g in groups]))
    best_in = {g: max(names, key=lambda n: means[n][g]) for g in list(groups) + ["all"]}
    for n in names:
        cells = [(f"**{means[n][g]:.3f}**" if best_in[g] == n else f"{means[n][g]:.3f}")
                 for g in list(groups) + ["all"]]
        L.append(f"| {n} | " + " | ".join(cells) + " |")
    if "ceiling" in rows[0]:
        ce = {g: float(np.mean([r["ceiling"] for r in rows if r["group"] == g])) for g in groups}
        L.append("| clairvoyant ceiling (beam 64) | " + " | ".join(f"{ce[g]:.3f}" for g in groups)
                 + f" | {np.mean(list(ce.values())):.3f} |")

    # 2. pre-declared tests: ML vs each baseline, pooled and per type (paired t-test, BH over all)
    tests = []
    for g in [None] + list(groups):
        for b in baselines:
            d = vals(ml, "qoe", g) - vals(b, "qoe", g)
            tests.append((g or pooled_label, b, float(d.mean()), float(stats.ttest_1samp(d, 0.0).pvalue),
                          float(stats.wilcoxon(d).pvalue) if np.any(d != 0) else 1.0, int((d > 0).sum()), len(d)))
    adj = bh(np.asarray([t[3] for t in tests]))
    adj_w = bh(np.asarray([t[4] for t in tests]))
    L += [f"\n## {ml} minus each baseline (paired over sessions; t-test, BH-FDR over all "
          f"{len(tests)} tests; Wilcoxon signed-rank as a check)\n",
          "| scope | baseline | diff | % of baseline | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |",
          "|---|---|---|---|---|---|---|---|"]
    verdict: dict[str, list[str]] = {}
    for (g, b, dm, _, _, won, n), pa, pw in zip(tests, adj, adj_w):
        base = means[b]["all" if g == pooled_label else g]
        pct = f"{100 * dm / abs(base):+.0f}%" if abs(base) > 0.05 else "n/a (base near 0)"
        v = "BETTER" if (dm > 0 and pa < 0.05) else ("WORSE" if (dm < 0 and pa < 0.05) else "tie")
        verdict.setdefault(g, []).append(v)
        L.append(f"| {g} | {b} | {dm:+.3f} | {pct} | {won}/{n} | {pa:.2g} | {pw:.2g} | {v} |")
    L.append("\nSignificantly better than every baseline: " + ", ".join(
        f"{g}: {'YES' if all(v == 'BETTER' for v in vs) else 'no'}" for g, vs in verdict.items()))

    # 3. every metric, pooled, with the paired comparison to the strongest baseline
    strongest = max(baselines, key=lambda n: means[n]["all"])
    sec = []
    for key, label, sign in METRIC_TABLE:
        if np.all(np.isnan(vals(ml, key))):
            continue
        d = vals(ml, key) - vals(strongest, key)
        p = float(stats.wilcoxon(d).pvalue) if np.any(d != 0) else 1.0
        sec.append((key, label, sign, float(np.nanmean(d)), p))
    sadj = bh(np.asarray([s[4] for s in sec]))
    L += [f"\n## All metrics, pooled over the hard set (means per session; last columns: {ml} vs the "
          f"strongest baseline {strongest}, Wilcoxon, BH over metrics)\n",
          "| metric | " + " | ".join(names) + f" | diff vs {strongest} | p_adj | |",
          "|---|" + "---|" * (len(names) + 3)]
    for (key, label, sign, dm, _), pa in zip(sec, sadj):
        cells = []
        for n in names:
            v = float(np.nanmean(vals(n, key)))
            cells.append(f"{100 * v:.1f}%" if key in ("any_stall", "hd_share", "top_share") else f"{v:.3f}")
        good = (dm * sign > 0)
        mark = ("better" if good else "worse") if pa < 0.05 else "tie"
        L.append(f"| {label} | " + " | ".join(cells) + f" | {dm:+.3f} | {pa:.2g} | {mark} |")
    return "\n".join(L)


def main() -> None:
    which, lock_path, out = sys.argv[1], sys.argv[2], sys.argv[3]
    lock = json.loads(Path(lock_path).read_text())
    seeds = DEV_SEEDS if which == "dev" else CONFIRM_SEEDS
    if which == "confirm":
        if Path(out).exists():
            sys.exit(f"{out} exists: the confirmation set is scored once")
        for path, digest in lock["sha256"].items():
            if sha256(path) != digest:
                sys.exit(f"{path} does not match the committed digest; refusing to score")
    ceiling = os.environ.get("CEILING", "1") == "1"
    t0 = time.time()
    n = len(hard_suite(seeds))
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "4")), initializer=_init,
                             initargs=(lock, seeds, ceiling)) as ex:
        rows = list(ex.map(_ep, range(n), chunksize=2))
    # learned controllers under "pensieve" are tested baselines (the original rule); under "reference"
    # they are reported next to the ML but are not part of the win test (only the ML may be learned)
    baselines = ["ewma", "bola", "robustmpc", "fcabr_safe"] + list(lock.get("pensieve", {}))
    ablations = list(lock.get("ml_ablations", {})) + list(lock.get("reference", {}))
    txt = report(rows, lock["ml"].get("name", ML), baselines, ablations)
    Path(out).write_text(json.dumps({"which": which, "seeds": list(seeds), "lock": lock, "rows": rows,
                                     "elapsed_s": time.time() - t0}, indent=0))
    Path(out.replace(".json", ".md")).write_text(f"# Hard-scenario comparison ({which})\n\n" + txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
