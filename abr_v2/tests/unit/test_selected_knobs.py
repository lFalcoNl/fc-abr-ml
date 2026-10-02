"""Validation-selected knobs must reach both the evaluation roster and the serve contract."""

from __future__ import annotations

from dataclasses import replace

from abr.config import Config, PolicyConfig, SELECTED_KNOBS, policy_from_meta
from abr.data.traces import synth_trace
from abr.eval.simulator import SimConfig, simulate
from abr.policy.neural import NeuralPolicy


def test_every_selected_knob_is_applied() -> None:
    meta = {"stall_veto_threshold": 0.4, "max_up": 2, "delta": 0.3, "resid_window": 20,
            "bound_mode": "own", "horizon_budget": True}
    assert {k for k, _ in SELECTED_KNOBS} == set(meta), "a selected knob has no reader"
    p = policy_from_meta(PolicyConfig(), meta)
    for k, v in meta.items():
        assert getattr(p, k) == v, f"{k} was not applied"


def test_contract_derives_from_the_checkpoint_policy(tmp_path) -> None:
    """step_delta must follow the checkpoint's delta, not the config default."""
    import json

    from abr.export.contract import write_feature_contract

    cfg = Config()
    out = write_feature_contract(tmp_path / "c.json", checkpoint_meta={
        "delta": 0.3, "resid_window": 20, "bound_mode": "own", "horizon_budget": False},
        ladder=cfg.ladder, feature=cfg.features, model=cfg.model, policy=cfg.policy)
    s = json.loads(out.read_text())["safety"]
    assert s["delta"] == 0.3 and s["step_delta"] == 0.3
    assert s["resid_window"] == 20 and s["bound_mode"] == "own"


def test_own_bound_reproduces_the_simulator() -> None:
    cfg = Config()
    for name in ("wifi_home", "cellular_tunnel"):
        t = synth_trace(name, 5)
        a = simulate(NeuralPolicy(None, cfg.ladder, cfg.policy, "a"), t, cfg.ladder,
                     SimConfig(policy=cfg.policy))
        b = simulate(NeuralPolicy(None, cfg.ladder, replace(cfg.policy, bound_mode="own"), "b"),
                     t, cfg.ladder, SimConfig(policy=cfg.policy))
        assert a.rungs == b.rungs
