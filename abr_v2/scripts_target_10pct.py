#!/usr/bin/env python3
"""The 10-percent target, measured honestly, on VALIDATION data only.

Target (author's directive): beat the BEST competitor by at least 10 percent wherever a
10 percent win is physically possible.

Definitions, fixed here so they cannot drift toward whatever number comes out:
* margin = (ours - best baseline) / |best baseline|, against the single best of the six
  baselines on that suite, never an average of them;
* assessed per SUITE (synthetic validation, real validation), where mean QoE sits near 4 to
  5; per-scenario percentages are printed as diagnostics only, because several scenarios
  score near zero and a percentage of a near-zero number is not a measurement;
* "possible" means the clairvoyant ceiling on that suite clears 1.10 x the best baseline.
  If it does not, the suite is reported as a measured ceiling, not as a miss.

Usage: PYTHONPATH=src ../.venv-ml/bin/python scripts_target_10pct.py <model.pt> [beam]
"""
from __future__ import annotations

import statistics
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, "src")
from abr.cli import _roster  # noqa: E402
from abr.config import Config  # noqa: E402
from abr.data.real_traces import train_val_suites  # noqa: E402
from abr.data.scenarios import build_suite  # noqa: E402
from abr.eval.ceiling import best_schedule  # noqa: E402
from abr.eval.metrics import linear_qoe  # noqa: E402
from abr.eval.simulator import SimConfig, simulate  # noqa: E402

BASELINES = ("ewma", "bola", "robustmpc", "pensieve", "comyco", "fcabr_safe")


def main() -> None:
    model = Path(sys.argv[1])
    beam = int(sys.argv[2]) if len(sys.argv) > 2 else 32
    cfg = Config(); mu = cfg.eval.mu_primary
    roster = _roster(cfg, model)
    _, real_val = train_val_suites(Path(".").resolve().parent)
    print(f"model {model}   (validation only; held-out untouched)")
    for sname, suite in (("synthetic val", build_suite(cfg.seeds.val, duration_s=240)),
                         ("real val", real_val)):
        sess = {n: {t.name + f"#{t.seed}": simulate(p, t, cfg.ladder, SimConfig(policy=cfg.policy))
                    for t in suite} for n, p in roster.items()}
        q = {n: {k: linear_qoe(s, mu).qoe for k, s in v.items()} for n, v in sess.items()}
        ceil = {}
        for t in suite:
            k = t.name + f"#{t.seed}"
            ceil[k] = linear_qoe(best_schedule(t, cfg.ladder, cfg.policy, mu, beam,
                                               also=[sess[n][k] for n in sess]), mu).qoe
        means = {n: statistics.fmean(v.values()) for n, v in q.items()}
        best_b = max(BASELINES, key=lambda b: means[b])
        ours, bb, c = means["fcabr_full"], means[best_b], statistics.fmean(ceil.values())
        margin = (ours - bb) / abs(bb)
        possible = c >= bb + 0.10 * abs(bb)
        status = ("MET" if margin >= 0.10 else "NOT MET") if possible else "CEILING (10% not physically possible)"
        print(f"\n=== {sname}: {len(suite)} episodes")
        print(f"   ours {ours:.3f} | best baseline {best_b} {bb:.3f} | margin {100*margin:+.1f}% "
              f"| ceiling {c:.3f} (needs {bb + 0.10*abs(bb):.3f}) -> {status}")
        if margin < 0.10 and possible:
            print(f"   gap to target: {bb + 0.10*abs(bb) - ours:+.3f} QoE")
        # diagnostics per scenario / dataset
        groups = defaultdict(list)
        for k in q["fcabr_full"]:
            g = k.split("/")[0] if "/" in k else k.split("#")[0]
            groups[g].append(k)
        for g, ks in sorted(groups.items()):
            m = {n: statistics.fmean(q[n][k] for k in ks) for n in q}
            b = max(BASELINES, key=lambda x: m[x])
            cg = statistics.fmean(ceil[k] for k in ks)
            print(f"     {g:>18}: ours {m['fcabr_full']:7.3f}  best {b:>10} {m[b]:7.3f}  "
                  f"diff {m['fcabr_full'] - m[b]:+6.3f}  ceiling {cg:7.3f}", flush=True)


if __name__ == "__main__":
    main()
