#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Evaluate the roster on REAL measured traces, reusing the synthetic harness.

Substrate of record for this script is the real-trace suite: windows of the
Norway/Telenor 3G and Belgium 4G/LTE public datasets, split by recording so no
training recording contributes an evaluation window. Every number it prints is
scoped to that substrate and must be reported as such.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from abr.config import Config
from abr.eval.simulator import SimConfig
from abr.data.real_traces import eval_suite
from abr.eval.harness import evaluate, format_report

sys.path.insert(0, "src")


def main() -> None:
    art = Path(sys.argv[1] if len(sys.argv) > 1 else "artifacts/v22_s123")
    repo = Path(__file__).resolve().parent.parent
    cfg = Config()
    suite = eval_suite(repo)
    from abr.cli import _roster
    roster = _roster(cfg, art / "model.pt")
    method = "fcabr_full" if "fcabr_full" in roster else "fcabr_safe"
    report = evaluate(roster, method, suite, cfg.ladder, SimConfig(policy=cfg.policy),
                      cfg.eval.mu_primary, cfg.eval.mu_sens)
    text = format_report(report)
    (art / "report_real.txt").write_text(text)
    payload = {
        "substrate": "real_traces",
        "datasets": ["norway_3g (Riiser et al., MMSys 2013)",
                     "belgium_4g (van der Hooft et al., IEEE Comm. Letters 2016)"],
        "n_sessions": len(suite),
        "method": report.method,
        "summaries": [vars(s) for s in report.summaries],
        "comparisons_mu16": [vars(c) for c in report.comparisons_mu16],
        "comparisons_mu4_3": [vars(c) for c in report.comparisons_mu4_3],
    }
    (art / "report_real.json").write_text(json.dumps(payload, indent=2, default=str))
    print(text)


if __name__ == "__main__":
    main()
