"""Forecaster training (training/capacity.py): the optional cell weights of the pinball loss."""

from __future__ import annotations

import numpy as np
import torch

from abr.policy.riskctl import CUM_GRID_S, TAUS
from abr.training.capacity import cell_weights, pinball


def test_no_weights_is_the_plain_pinball_loss() -> None:
    assert cell_weights(None, None) is None
    g = torch.Generator().manual_seed(0)
    pred = torch.randn(8, len(TAUS) * len(CUM_GRID_S), generator=g)
    y = torch.randn(8, len(CUM_GRID_S), generator=g)
    ones = torch.ones(len(TAUS), len(CUM_GRID_S))
    assert torch.allclose(pinball(pred, y), pinball(pred, y, ones))


def test_weights_have_mean_one_and_follow_the_outer_product() -> None:
    tw = np.linspace(2.0, 1.0, len(TAUS))
    sw = np.ones(len(CUM_GRID_S))
    w = cell_weights(tw, sw)
    assert w is not None
    assert abs(float(w.mean()) - 1.0) < 1e-6
    assert float(w[0, 0]) > float(w[-1, 0])
    np.testing.assert_allclose(w[:, 0].numpy() / w[0, 0].item(), tw / tw[0], rtol=1e-6)
