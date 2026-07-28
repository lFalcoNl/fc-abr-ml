"""Unit tests for the ABR policy network: shapes, output ranges, determinism, size."""

from __future__ import annotations

import torch

from abr.config import ModelConfig
from abr.features.schema import N_FEATURES
from abr.model.network import ABRNetwork, ModelOutput

_N_RUNGS = 8
_WINDOW = 10


def _net() -> ABRNetwork:
    return ABRNetwork(ModelConfig(), n_features=N_FEATURES, n_rungs=_N_RUNGS)


def test_forward_shapes() -> None:
    net = _net().eval()
    x = torch.zeros(4, _WINDOW, N_FEATURES)
    out = net(x)
    assert isinstance(out, ModelOutput)
    assert out.actor_logits.shape == (4, _N_RUNGS)
    assert out.stall_risk.shape == (4, _N_RUNGS)
    assert out.predictor.shape == (4, ModelConfig().predictor_dims)


def test_output_ranges() -> None:
    net = _net().eval()
    x = torch.randn(8, _WINDOW, N_FEATURES)
    out = net(x)
    # stall risk is a probability
    assert float(out.stall_risk.min()) >= 0.0 and float(out.stall_risk.max()) <= 1.0
    # predictor last two dims are probabilities
    prob = out.predictor[:, -2:]
    assert float(prob.min()) >= 0.0 and float(prob.max()) <= 1.0
    # actor logits softmax to a valid distribution
    probs = torch.softmax(out.actor_logits, dim=1)
    assert torch.allclose(probs.sum(dim=1), torch.ones(8), atol=1e-5)


def test_determinism_under_seed() -> None:
    torch.manual_seed(0)
    a = _net().eval()
    torch.manual_seed(0)
    b = _net().eval()
    x = torch.randn(2, _WINDOW, N_FEATURES)
    with torch.no_grad():
        oa, ob = a(x), b(x)
    assert torch.allclose(oa.actor_logits, ob.actor_logits)
    assert torch.allclose(oa.stall_risk, ob.stall_risk)


def test_parameter_budget_is_small() -> None:
    # a browser-deployable policy: keep it near 1M, well under 3M
    n = _net().num_parameters()
    assert 300_000 < n < 3_000_000, f"unexpected parameter count {n}"


def test_gradients_flow() -> None:
    net = _net().train()
    x = torch.randn(3, _WINDOW, N_FEATURES)
    out = net(x)
    loss = out.actor_logits.sum() + out.stall_risk.sum() + out.predictor.sum()
    loss.backward()
    grads = [p.grad for p in net.parameters() if p.requires_grad]
    assert all(g is not None for g in grads)
    assert any(float(g.abs().sum()) > 0 for g in grads)
