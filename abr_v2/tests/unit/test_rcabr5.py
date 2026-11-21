"""abr.policy.rcabr5: z0 = Z0 reproduces RCABR; a different z0 starts there and changes the constraint level."""

from __future__ import annotations

import numpy as np

from abr.config import Config
from abr.policy.base import State
from abr.policy.rcabr import Z0, RCABR, RCABRConfig
from abr.policy.rcabr5 import RCABR5
from abr.policy.riskctl import CUM_GRID_S, TAUS


def _pred(feats, hist, lvl):  # type: ignore[no-untyped-def]
    """A forecast whose lower quantiles are well below the median: log relative capacity spread over TAUS."""
    spread = np.linspace(-1.2, 0.6, len(TAUS))[:, None]
    return np.repeat(spread, len(CUM_GRID_S), axis=1)


def _state() -> State:
    return State(buffer_s=8.0, last_rung=3, throughput_kbps=6000.0, throughput_history_kbps=(6000.0,) * 6,
                 rtt_ms=40.0, lcb_kbps=4000.0, playing=True, size_history_kbit=(24000.0,) * 6,
                 download_history_s=(2.0,) * 6,
                 sizes_ahead_kbit=tuple(tuple(float(r) * 4.004 for r in Config().ladder.bitrates_kbps) for _ in range(8)))


def _cfg() -> RCABRConfig:
    return RCABRConfig(alpha=0.005, eta=1e-9, horizon=3, startup_lowest=True)


def test_default_z0_reproduces_rcabr_and_reset_restores_it() -> None:
    lad = Config().ladder
    a, b = RCABR(_pred, lad, _cfg()), RCABR5(_pred, lad, _cfg())
    assert b.z == Z0 and a.decide(_state()) == b.decide(_state())
    b.z = 1.0
    b.reset()
    assert b.z == Z0


def test_z0_sets_the_starting_quantile_and_a_looser_constraint_never_lowers_the_rung() -> None:
    lad = Config().ladder
    tight, loose = RCABR5(_pred, lad, _cfg(), z0=2.0), RCABR5(_pred, lad, _cfg(), z0=9.0)
    assert tight.z == 2.0 and loose.z == 9.0
    assert loose.decide(_state()) >= tight.decide(_state())
