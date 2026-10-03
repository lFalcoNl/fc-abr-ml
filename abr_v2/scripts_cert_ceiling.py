#!/usr/bin/env python3
"""Does the certificate cap us? Validation only.

Compares, on the real validation windows: the best baseline, the 10 percent target, the
unrestricted clairvoyant ceiling, and the CERTIFIED clairvoyant ceiling, the best score any
policy restricted to the causal certificate's safe set could reach with perfect foresight.
"""
import statistics, sys
from pathlib import Path
sys.path.insert(0, "src")
from abr.cli import _roster
from abr.config import Config
from abr.data.real_traces import train_val_suites
from abr.eval.ceiling import best_schedule
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import SimConfig, simulate

cfg = Config(); mu = cfg.eval.mu_primary; beam = int(sys.argv[1]) if len(sys.argv) > 1 else 32
roster = _roster(cfg, Path("artifacts/v6/model.pt"))
_, val = train_val_suites(Path(".").resolve().parent)
pens = statistics.fmean(linear_qoe(simulate(roster["pensieve"], t, cfg.ladder, SimConfig(policy=cfg.policy)), mu).qoe for t in val)
cert = [linear_qoe(best_schedule(t, cfg.ladder, cfg.policy, mu, beam, certified_only=True), mu).qoe for t in val]
free = [linear_qoe(best_schedule(t, cfg.ladder, cfg.policy, mu, beam), mu).qoe for t in val]
print(f"real validation, {len(val)} windows, beam {beam}")
print(f"   best baseline (Pensieve)        {pens:.3f}")
print(f"   10% target                      {pens*1.10:.3f}")
print(f"   CERTIFIED clairvoyant ceiling   {statistics.fmean(cert):.3f}")
print(f"   unrestricted clairvoyant        {statistics.fmean(free):.3f}")
