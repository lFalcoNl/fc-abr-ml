#!/usr/bin/env python3
"""Per-scenario synthetic detail for the locked model, so per-scenario claims are traceable.

report_both.json keeps aggregates and session-level win counts. The manuscripts also make
per-scenario claims ("10 of 10 scenarios against BOLA"), and those cannot be checked
against an aggregate, so they are recomputed here from the same checkpoint and the same
held-out seeds. Evaluation only; nothing is tuned.
"""
from __future__ import annotations

import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, "src")

from abr.cli import _roster  # noqa: E402
from abr.config import Config  # noqa: E402
from abr.data.scenarios import build_suite  # noqa: E402
from abr.eval.metrics import linear_qoe  # noqa: E402
from abr.eval.simulator import SimConfig, simulate  # noqa: E402


def main() -> None:
    art = Path(sys.argv[1] if len(sys.argv) > 1 else "artifacts/v6")
    cfg = Config()
    traces = build_suite(cfg.seeds.eval, duration_s=240)
    roster = _roster(cfg, art / "model.pt")
    mu = cfg.eval.mu_primary
    per: dict[str, dict[str, float]] = {}
    for name, pol in roster.items():
        per[name] = {}
        for t in traces:
            s = simulate(pol, t, cfg.ladder, SimConfig(policy=cfg.policy))
            per[name][f"{t.name}#{t.seed}"] = linear_qoe(s, mu).qoe
        print(f"  {name:>12} mean {statistics.fmean(per[name].values()):8.3f}", flush=True)

    ours = per["fcabr_full"]
    scen = defaultdict(list)
    for k in ours:
        scen[k.split("#")[0]].append(k)

    out = {"mu": mu, "n_episodes": len(ours), "scenarios": sorted(scen),
           "per_episode": per, "per_scenario_wins": {}}
    print(f"\n  per-scenario wins for FC-ABR over {len(scen)} scenarios "
          f"(a scenario is won when our mean over its 8 seeds is higher)")
    for name in per:
        if name == "fcabr_full":
            continue
        won = sum(1 for s, ks in scen.items()
                  if statistics.fmean(ours[k] for k in ks)
                  > statistics.fmean(per[name][k] for k in ks))
        out["per_scenario_wins"][name] = {"won": won, "of": len(scen)}
        print(f"    vs {name:>12}: {won}/{len(scen)}")
    (art / "per_scenario_synth.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"\n  written to {art / 'per_scenario_synth.json'}")


if __name__ == "__main__":
    main()
