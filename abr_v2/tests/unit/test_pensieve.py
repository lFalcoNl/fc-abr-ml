"""Pensieve baseline tests: net shapes, policy protocol, checkpoint roundtrip, roster wiring."""

from __future__ import annotations

import torch

from abr.config import LadderConfig
from abr.data.scenarios import build_suite
from abr.eval.simulator import SimConfig, simulate
from abr.policy.base import Policy
from abr.policy.pensieve import K_HIST, PensieveNet, PensievePolicy
from abr.training.pensieve_rl import load_pensieve, save_pensieve

_LAD = LadderConfig()


def test_net_shapes() -> None:
    net = PensieveNet(_LAD.n_rungs)
    logits, value = net(torch.zeros(2, K_HIST), torch.zeros(2, K_HIST),
                        torch.zeros(2, _LAD.n_rungs), torch.zeros(2, 3))
    assert logits.shape == (2, _LAD.n_rungs)
    assert value.shape == (2,)


def test_policy_satisfies_protocol_and_runs_a_session() -> None:
    pol = PensievePolicy(PensieveNet(_LAD.n_rungs), _LAD)
    assert isinstance(pol, Policy)
    trace = build_suite((8,), duration_s=120)[0]
    sess = simulate(pol, trace, _LAD, SimConfig())
    assert sess.n_segments > 10
    assert all(0 <= r < _LAD.n_rungs for r in sess.rungs)


def test_checkpoint_roundtrip(tmp_path) -> None:
    net = PensieveNet(_LAD.n_rungs)
    save_pensieve(str(tmp_path / "p.pt"), net.state_dict(), _LAD.n_rungs, {"seed": 42.0})
    back, meta = load_pensieve(str(tmp_path / "p.pt"))
    assert meta["seed"] == 42.0
    x = (torch.zeros(1, K_HIST), torch.zeros(1, K_HIST), torch.zeros(1, _LAD.n_rungs), torch.zeros(1, 3))
    with torch.no_grad():
        a, _ = net.eval()(*x)
        b, _ = back(*x)
    assert torch.allclose(a, b)


def test_roster_includes_pensieve_when_checkpoint_present(tmp_path) -> None:
    from abr.cli import _roster
    from abr.config import Config

    net = PensieveNet(_LAD.n_rungs)
    save_pensieve(str(tmp_path / "pensieve.pt"), net.state_dict(), _LAD.n_rungs, {})
    roster = _roster(Config(), tmp_path / "model.pt")  # model.pt absent, pensieve.pt present
    assert "pensieve" in roster
    assert "fcabr_full" not in roster
