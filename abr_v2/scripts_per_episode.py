#!/usr/bin/env python3
"""Per-episode real-trace detail, and an independent recomputation of the aggregate.

The committed report keeps only aggregates, so two questions it cannot answer are
answered here: whether the single episode that carried the v4 real-trace deficit
(norway_3g/metro#1, at -41.45 QoE against Pensieve) has moved, and whether the
aggregate reproduces when recomputed in a fresh process from the saved checkpoint.

Evaluation only. No knob is chosen here and nothing is tuned; this reruns the
evaluation already performed and keeps the detail the report discards.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, "src")

from abr.cli import _roster  # noqa: E402
from abr.config import Config  # noqa: E402
from abr.data.real_traces import eval_suite as real_eval_suite  # noqa: E402
from abr.eval.metrics import linear_qoe  # noqa: E402
from abr.eval.simulator import SimConfig, simulate  # noqa: E402


def main() -> None:
    art = Path(sys.argv[1] if len(sys.argv) > 1 else "artifacts/v6")
    cfg = Config()
    repo = Path(__file__).resolve().parent.parent
    traces = real_eval_suite(repo)
    roster = _roster(cfg, art / "model.pt")
    mu = cfg.eval.mu_primary
    want = ("fcabr_full", "pensieve", "ewma")
    per: dict[str, dict[str, float]] = {}
    for name in want:
        pol = roster.get(name)
        if pol is None:
            print(f"  (roster has no {name}; have {sorted(roster)})")
            continue
        per[name] = {}
        for t in traces:
            s = simulate(pol, t, cfg.ladder, SimConfig(policy=cfg.policy))
            per[name][t.name] = linear_qoe(s, mu).qoe

    print(f"real eval suite: {len(traces)} episodes, controllers {sorted(per)}")
    for name, d in per.items():
        vals = list(d.values())
        print(f"  {name:>12} mean {sum(vals) / len(vals):8.3f}   (report aggregate for comparison)")

    if "fcabr_full" in per and "pensieve" in per:
        a, b = per["fcabr_full"], per["pensieve"]
        diffs = sorted(((a[k] - b[k], k) for k in a), key=lambda x: x[0])
        print("\n  worst 6 episodes against Pensieve")
        for d, k in diffs[:6]:
            print(f"    {k:>34} {d:+9.3f}   ours {a[k]:8.3f}  pensieve {b[k]:8.3f}")
        print("  best 4")
        for d, k in diffs[-4:]:
            print(f"    {k:>34} {d:+9.3f}   ours {a[k]:8.3f}  pensieve {b[k]:8.3f}")
        wins = sum(1 for d, _ in diffs if d > 0)
        med = diffs[len(diffs) // 2][0]
        mean = sum(d for d, _ in diffs) / len(diffs)
        print(f"\n  mean diff {mean:+.3f}   median diff {med:+.3f}   we win {wins}/{len(diffs)}")
        worst_d, worst_k = diffs[0]
        rest = [d for d, _ in diffs[1:]]
        print(f"  excluding the single worst episode ({worst_k}, {worst_d:+.3f}): "
              f"mean {sum(rest) / len(rest):+.3f}")

    out = Path(art) / "per_episode_real.json"
    out.write_text(json.dumps(per, indent=2), encoding="utf-8")
    print(f"\n  written to {out}")


if __name__ == "__main__":
    main()
