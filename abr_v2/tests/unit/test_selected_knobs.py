"""Validation-selected knobs must reach both the evaluation roster and the serve contract."""

from __future__ import annotations

from dataclasses import replace

from abr.config import SELECTED_KNOBS, Config, PolicyConfig, policy_from_meta
from abr.data.traces import synth_trace
from abr.eval.simulator import SimConfig, simulate
from abr.policy.neural import NeuralPolicy


def test_every_selected_knob_is_applied() -> None:
    meta = {"stall_veto_threshold": 0.4, "max_up": 2, "delta": 0.3, "resid_window": 20,
            "bound_mode": "own", "horizon_budget": True, "cold_start_model": True}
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


def test_cold_start_model_decides_the_first_segment() -> None:
    """Knob off: the first decision is the certified fallback. On: it is the model's."""
    import numpy as np
    import torch

    from abr.eval.simulator import PlayerState, build_state
    from abr.model.network import ABRNetwork
    from abr.policy.lcb import ConformalLCB

    cfg = Config()
    net = ABRNetwork(cfg.model, 34, cfg.ladder.n_rungs)
    real_forward = net.forward

    def prefers_lowest(x):                      # stub: actor strongly prefers rung 0
        out = real_forward(x)
        logits = torch.full_like(out.actor_logits, -10.0)
        logits[..., 0] = 10.0
        return out._replace(actor_logits=logits, stall_risk=torch.zeros_like(out.stall_risk))
    net.forward = prefers_lowest

    t = synth_trace("fiber", 5)
    ps = PlayerState(lcb=ConformalLCB(cfg.policy.step_delta))
    first = build_state(ps, t.samples[0], cfg.features.window,
                        np.zeros((cfg.features.window, 34), dtype=np.float32))
    off = NeuralPolicy(net, cfg.ladder, cfg.policy, "off")
    on = NeuralPolicy(net, cfg.ladder, replace(cfg.policy, cold_start_model=True), "on")
    fallback = off.decide(first)
    assert fallback == off.last_safe[-1], "knob off must take the top certified rung"
    assert on.decide(first) == on.last_safe[0], "knob on must follow the model"
    assert fallback > 0, "the test needs a link where the two differ"
