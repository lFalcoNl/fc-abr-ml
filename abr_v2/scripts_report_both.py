#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One report covering BOTH substrates, with every claim scoped to its evidence.

Substrate A is the synthetic generator: ten scenarios that are parameter
triples of one AR(1)-plus-fade process, crossed with eight held-out seeds.
Substrate B is real measured traces: windows of the Norway/Telenor 3G and
Belgium 4G/LTE public datasets, split by recording.

They are reported side by side and never pooled. A result that holds on one and
not the other is printed as exactly that.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from abr.config import Config
from abr.data.real_traces import eval_suite as real_eval_suite
from abr.data.scenarios import build_suite
from abr.eval.ceiling import best_schedule
from abr.eval.harness import evaluate
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import SimConfig

sys.path.insert(0, "src")


def _ceiling(traces, cfg, mu, sessions_by_controller, beam=32) -> float:
    """Clairvoyant reference, made to dominate every controller it is compared with.

    Each controller's own schedule on a trace is offered to the search as a
    candidate, so the reference cannot be beaten by a policy in the roster. A
    reference a compared controller beats is not a reference, which is the defect
    the previous receding-horizon oracle had.
    """
    vals = []
    for t in traces:
        key = f"{t.name}#{t.seed}"                 # the SAME trace and seed, never a namesake
        also = [s[key] for s in sessions_by_controller if key in s]
        vals.append(linear_qoe(best_schedule(t, cfg.ladder, cfg.policy, mu, beam,
                                             also=also), mu).qoe)
    return sum(vals) / len(vals) if vals else float("nan")


def run(art: Path, cfg: Config, traces, label: str, mu: float, mu_s: float) -> dict:
    from abr.cli import _roster
    roster = _roster(cfg, art / "model.pt")
    method = "fcabr_full" if "fcabr_full" in roster else "fcabr_safe"
    rep = evaluate(roster, method, traces, cfg.ladder, SimConfig(policy=cfg.policy), mu, mu_s)
    _ = rep.method
    rows = sorted(rep.summaries, key=lambda s: -s.qoe_mu16)
    print(f"\n{'=' * 78}\n{label}  (n = {len(traces)} episodes per controller)\n{'=' * 78}")
    print(f"  {'controller':14s} {'QoE@16':>8s} {'QoE@4.3':>8s} {'Mb/s':>6s} "
          f"{'rebuf s':>9s} {'rebuf%':>7s}")
    for s in rows:
        print(f"  {s.name:14s} {s.qoe_mu16:8.3f} {s.qoe_mu4_3:8.3f} "
              f"{s.mean_bitrate_mbps:6.2f} {s.total_rebuffer_s:9.1f} {100 * s.rebuffer_ratio:6.2f}%")
    print(f"\n  paired Wilcoxon + BH-FDR against {method}, mu = {mu}:")
    print(f"  {'baseline':14s} {'mean dq':>9s} {'95% CI':>20s} {'p_adj':>9s} "
          f"{'effect':>7s} {'wins':>8s}  sig")
    for c in rep.comparisons_mu16:
        ci = f"[{c.ci_low:+.2f},{c.ci_high:+.2f}]"
        print(f"  {c.baseline:14s} {c.mean_diff:+9.3f} {ci:>20s} {c.p_adjusted:9.4f} "
              f"{c.rank_biserial:+7.2f} {c.wins:4d}/{c.n:<3d} "
              f"{'YES' if c.significant else 'no'}")
    # Keyed by scenario AND seed. Keyed by scenario alone, the 8 synthetic seeds of a scenario
    # collapsed to one arbitrary session, which the ceiling then offered as a candidate on
    # every seed of that scenario, scored with stalls recorded on a DIFFERENT trace.
    out_sessions = {name: {f"{s.scenario}#{s.seed}": s for s in sess}
                    for name, sess in rep.sessions.items()}
    import statistics as _st

    from abr.eval.metrics import linear_qoe as _lq
    startup = {name: _st.fmean(s.startup_s for s in sess) for name, sess in rep.sessions.items()}
    per_episode = {name: {f"{s.scenario}#{s.seed}": _lq(s, mu).qoe for s in sess}
                   for name, sess in rep.sessions.items()}
    print(f"\n  mean startup wait (s): " + ", ".join(f"{n} {v:.2f}" for n, v in
                                                  sorted(startup.items(), key=lambda kv: kv[1])))
    return {
        "substrate": label,
        "method": rep.method,
        "_sessions": out_sessions,
        "n_sessions": len(traces),
        "summaries": [vars(s) for s in rep.summaries],
        "comparisons_mu16": [vars(c) for c in rep.comparisons_mu16],
        "comparisons_mu4_3": [vars(c) for c in rep.comparisons_mu4_3],
        "startup_s_mean": startup,
        "per_episode_qoe_mu16": per_episode,
    }


def main() -> None:
    art = Path(sys.argv[1] if len(sys.argv) > 1 else "artifacts/v3_fair")
    repo = Path(__file__).resolve().parent.parent
    cfg = Config()
    out = {}
    synth = build_suite(cfg.seeds.eval, duration_s=240)
    out["synthetic"] = run(art, cfg, synth, "SUBSTRATE A: synthetic generator",
                           cfg.eval.mu_primary, cfg.eval.mu_sens)
    real = real_eval_suite(repo)
    out["real"] = run(art, cfg, real, "SUBSTRATE B: real measured traces "
                      "(Norway 3G + Belgium 4G)", cfg.eval.mu_primary, cfg.eval.mu_sens)
    print(f"\n{'=' * 78}\nclairvoyant ceiling, for headroom only\n{'=' * 78}")
    for name, traces in (("synthetic", synth), ("real", real)):
        c = _ceiling(traces, cfg, cfg.eval.mu_primary,
                     list(out[name].get("_sessions", {}).values()))
        # the headroom is reported against whichever controller this run evaluated,
        # so a run without a trained model still prints a usable ceiling comparison
        method = out[name]["method"]
        ours = [s for s in out[name]["summaries"] if s["name"] == method]
        got = ours[0]["qoe_mu16"] if ours else float("nan")
        out[name]["ceiling_mu16"] = c
        print(f"  {name:10s} ceiling {c:8.3f}   ours {got:8.3f}   headroom {c - got:+8.3f}")
    for v in out.values():
        v.pop("_sessions", None)          # schedules are not part of the report payload
    # REPORT_NAME lets the legacy (startup-blind) scoring be written beside the faithful one
    # instead of over it; the metric each file used is recorded inside it.
    import os

    from abr.config import STARTUP_PRICED
    name = os.environ.get("REPORT_NAME", "report_both.json")
    out["metric"] = ("faithful linear QoE (startup wait priced at mu)" if STARTUP_PRICED
                     else "legacy linear QoE (startup wait unpriced)")
    (art / name).write_text(json.dumps(out, indent=2, default=str))
    print(f"\nwritten to {art / name}  [{out['metric']}]")


if __name__ == "__main__":
    main()
