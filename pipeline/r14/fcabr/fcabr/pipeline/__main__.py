"""One command line for the pipeline stages (PIPELINE_SPEED C2).

    python3 -I -m fcabr.pipeline screen --w3 ROOT --list d300 --config CONFIG [--shard K/N] [--out DIR] [--cache DIR]
    python3 -I -m fcabr.pipeline boot PLAN.json K N

Further stages (data, bank, train, calibrate, gate, compare, collect) are added here as they move into fcabr.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="python -m fcabr.pipeline")
    sub = ap.add_subparsers(dest="stage", required=True)
    sc = sub.add_parser("screen", help="a window list through an fcabr configuration, scored inline")
    sc.add_argument("--w3", type=Path, required=True, help="experimental stack root (<root>/pipeline/r14/w3)")
    sc.add_argument("--list", required=True, help="window list name of the stack (e.g. d300, sel)")
    sc.add_argument("--config", required=True, help="fcabr configuration name")
    sc.add_argument("--shard", default="0/1")
    sc.add_argument("--out", type=Path, default=Path("runs/fcabr"))
    sc.add_argument("--cache", type=Path, default=None)
    bt = sub.add_parser("boot", help="run a runner plan (preflight, stages, push)")
    bt.add_argument("plan")
    bt.add_argument("k")
    bt.add_argument("n")
    a = ap.parse_args(argv)
    if a.stage == "boot":
        from fcabr.pipeline.boot import main as boot_main

        return boot_main([a.plan, a.k, a.n])
    from fcabr.pipeline.screen import ScreenArgs, run

    k, n = (int(x) for x in a.shard.split("/"))
    w3 = a.w3 / "pipeline" / "r14" / "w3"
    counts = {"computed": 0, "hit": 0}
    for row in run(ScreenArgs(w3, a.list, a.config, (k, n), a.out, a.cache)):
        counts[row["cache"]] += 1
    print("SCREEN DONE", a.list, a.config, f"{k}/{n}", counts)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
