#!/usr/bin/env python3
"""The full roster on the VALIDATION suite, for model decisions that must not see held-out data.

Same roster, same scorer and same paired statistics as the report, on synthetic validation
seeds plus the real validation windows carved from the training recordings.
"""
from __future__ import annotations

import statistics
import sys
from pathlib import Path

sys.path.insert(0, "src")
from abr.cli import _roster  # noqa: E402
from abr.config import Config  # noqa: E402
from abr.data.real_traces import train_val_suites  # noqa: E402
from abr.data.scenarios import build_suite  # noqa: E402
from abr.eval.metrics import linear_qoe  # noqa: E402
from abr.eval.simulator import SimConfig, simulate  # noqa: E402
from abr.eval.stats import bh_fdr, compare  # noqa: E402


def main() -> None:
    model = Path(sys.argv[1] if len(sys.argv) > 1 else "artifacts/v6/model.pt")
    cfg = Config()
    roster = _roster(cfg, model)
    _, real_val = train_val_suites(Path(".").resolve().parent)
    for sname, suite in (("synthetic val", build_suite(cfg.seeds.val, duration_s=240)),
                         ("real val", real_val)):
        q = {n: [linear_qoe(simulate(p, t, cfg.ladder, SimConfig(policy=cfg.policy)),
                            cfg.eval.mu_primary).qoe for t in suite] for n, p in roster.items()}
        ours = q["fcabr_full"]
        cmps = {c.baseline: c for c in bh_fdr([compare(ours, q[n], n) for n in q if n != "fcabr_full"])}
        print(f"\n=== {sname}, {len(suite)} episodes  [{model}]")
        for i, n in enumerate(sorted(q, key=lambda k: -statistics.fmean(q[k])), 1):
            c = cmps.get(n)
            extra = (f"  ours {c.mean_diff:+.3f} p_adj {c.p_adjusted:.3f} won {c.wins}/{c.n}"
                     f"{' *' if c.significant else ''}") if c else "  <- ours"
            print(f"  {i}. {n:>11} {statistics.fmean(q[n]):7.3f}{extra}", flush=True)


if __name__ == "__main__":
    main()
