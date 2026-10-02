#!/usr/bin/env python3
"""Validation-only probe: does spending delta over the horizon fix the premise?

The measurement that motivated the change said the deployed bound is calibrated
per step (0.781 synthetic, 0.812 real, target 0.80) while the lemma needs the
premise to hold across all H segments. This checks the correction on its own
terms, on VALIDATION traces only, so the decision to run v7 is made without
touching held-out data.

Reports, per configuration: the share of decisions whose H-step premise actually
held, and the validation QoE that share costs. A correction that raised coverage
to the stated level and left QoE alone would be free; a correction that raised
coverage and cost QoE is the real trade, and validation is where it gets settled.
"""
from __future__ import annotations

import sys
from dataclasses import replace
from pathlib import Path

from abr.config import Config
from abr.data.real_traces import train_val_suites
from abr.data.scenarios import build_suite
from abr.eval.metrics import aggregate_qoe
from abr.eval.simulator import SimConfig, simulate
from abr.model.persistence import load_meta, load_network
from abr.policy.conformal import min_calibration
from abr.policy.neural import NeuralPolicy


def horizon_coverage(policy: NeuralPolicy, trace, ladder, pol_cfg, horizon: int):
    """(held, total) decisions whose H-segment premise held, measured exactly.

    The premise is tested against what the player actually measured while fetching
    each segment, not against the trace's per-second samples. That distinction is
    not cosmetic: the drain calculation the safe set is built from depends on each
    segment's EFFECTIVE throughput over its download, so a single bad second inside
    an otherwise healthy segment does not invalidate it. Testing the per-sample
    minimum would fail the premise on fades the certificate actually survives, and
    would overstate the defect.

    Both series are read off the policy's own state, so there is no alignment
    guesswork: at decision n the state carries the bound the certificate used, and
    at decision n+1 it carries the throughput realised fetching segment n.
    """
    lcbs: list[float] = []
    measured: list[float] = []
    orig = policy.decide

    def spy(state):
        lcbs.append(state.lcb_kbps if state.lcb_kbps > 0.0 else float("nan"))
        measured.append(state.throughput_kbps)
        return orig(state)

    policy.decide = spy  # type: ignore[method-assign]
    try:
        simulate(policy, trace, ladder, SimConfig(policy=pol_cfg))
    finally:
        policy.decide = orig  # type: ignore[method-assign]

    # measured[n + 1] is the throughput realised fetching segment n, so the window the
    # certificate assumed at decision n is measured[n + 1 : n + 1 + horizon].
    held = total = 0
    for n, lcb in enumerate(lcbs):
        if lcb != lcb:  # uncalibrated: the certificate made no claim here
            continue
        window = [m for m in measured[n + 1: n + 1 + horizon] if m > 0.0]
        if len(window) < horizon:  # incomplete window at the tail
            continue
        total += 1
        if min(window) >= lcb:
            held += 1
    return held, total


def main() -> None:
    ckpt = Path(sys.argv[1] if len(sys.argv) > 1 else "artifacts/v5/model.pt")
    cfg = Config()
    repo = Path(__file__).resolve().parent.parent
    _, real_val = train_val_suites(repo)
    val = build_suite(cfg.seeds.val, duration_s=240) + real_val
    net, meta = load_network(ckpt), load_meta(ckpt)
    base = replace(cfg.policy, stall_veto_threshold=float(meta.get("stall_veto_threshold", 0.95)),
                   max_up=int(meta.get("max_up", 3)), delta=float(meta.get("delta", 0.2)),
                   resid_window=int(meta.get("resid_window", 50)))
    print(f"probe {ckpt}  val={len(val)} traces ({len(real_val)} real)  H={base.horizon}")
    print(f"{'config':>26}{'step_delta':>11}{'min_resid':>10}{'horizon_cov':>13}{'val_QoE':>10}")

    configs = [("per-step (v1..v6)", replace(base, horizon_budget=False))]
    for d in (0.20, 0.30, 0.40, 0.50):
        c = replace(base, horizon_budget=True, delta=d)
        need = min_calibration(c.step_delta)
        if base.resid_window >= need:
            configs.append((f"horizon budget d={d:.2f}", c))

    for name, pol_cfg in configs:
        pol = NeuralPolicy(net, cfg.ladder, pol_cfg, name="neural")
        sessions = [simulate(pol, t, cfg.ladder, SimConfig(policy=pol_cfg)) for t in val]
        q = aggregate_qoe(sessions, cfg.eval.mu_primary)
        held = tot = 0
        for t in val:
            p2 = NeuralPolicy(net, cfg.ladder, pol_cfg, name="neural")
            h, n = horizon_coverage(p2, t, cfg.ladder, pol_cfg, pol_cfg.horizon)
            held += h; tot += n
        cov = held / tot if tot else float("nan")
        need = min_calibration(pol_cfg.step_delta)
        print(f"{name:>26}{pol_cfg.step_delta:11.3f}{need:10d}{cov:13.3f}{q:10.3f}"
              f"   (target >= {1 - pol_cfg.delta:.2f})", flush=True)


if __name__ == "__main__":
    main()
