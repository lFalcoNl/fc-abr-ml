"""Tests for comparator14.py (fix_comparator_hardening.md).

    cd abr_v2 && FCABR_REPO=<repository> PYTHONPATH=src:../pipeline python -m pytest ../pipeline/r14/test_comparator14.py -q -p no:cacheprovider

Reads the repository (read-only), writes nothing.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import numpy as np
import pytest

os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import comparator14 as ch  # noqa: E402
import exp_comparator_hardening as ex  # noqa: E402


def test_stretch_identity_and_mean():
    rng = np.random.default_rng(0)
    p = np.zeros(21)
    p[:9] = rng.random(9)
    p /= p.sum()
    assert np.allclose(ch.stretch(p, 1.0), p)
    c = np.arange(21) * 0.5
    q = ch.stretch(p, 1.25)
    assert abs(q.sum() - 1) < 1e-12
    assert abs(q @ c - 1.25 * (p @ c)) < 1e-9                 # mean-preserving re-binning
    q2 = ch.stretch(p, 1.0, 0.3)
    assert abs(q2 @ c - (p @ c + 0.3)) < 1e-9
    t = np.zeros(21)
    t[20] = 1.0
    assert np.allclose(ch.stretch(t, 1.3), t)                  # the open tail stays


def test_fit_bias_recovers_stretch_and_shift():
    big = [(5000.0, 1.0, 1.28 * 1.0) for _ in range(40)]       # top bin: actual = 1.28 x predicted
    small = [(500.0, 0.2, 0.2 + 0.15) for _ in range(40)]      # small chunks: +0.15 s round trip
    few = [(3500.0, 1.0, 5.0) for _ in range(5)]               # too few chunks: left alone
    t = ch.fit_bias(big + small + few)
    assert t["stretch"][4] == pytest.approx(1.28)
    assert t["shift_s"][0] == pytest.approx(0.15) and t["stretch"][0] == 1.0
    assert t["stretch"][3] == 1.0 and t["shift_s"][3] == 0.0


def _policy(objective: str, mu: float | None = None, sw: float = 1.0):
    import metrics13
    from abr.config import Config
    from abr.policy.fugu13 import TTP13
    return ch.FuguObjective(TTP13.load(ch.MAIN / "pipeline/p13/fugu_ttp.json"), Config().ladder, metrics13.table(),
                            objective=objective, mu=mu, sw=sw)


def _prob(bins: list[int], h: int = 2):
    n_f = len(bins)
    prob = np.zeros((h, n_f, 21))
    for i in range(h):
        for f, b in enumerate(bins):
            prob[i, f, b] = 1.0
    return prob, np.zeros((h, n_f), dtype=bool)


def test_linear_dp_follows_the_price():
    """Rung f downloads in 0.5 x (2 f + 4) s with certainty; buffer 4 s. mu large -> a rung that does not stall; mu 0 -> the
    top rung; a huge switching price keeps the last rung."""
    from abr.config import Config
    lad = Config().ladder
    bins = [2 * f + 4 for f in range(lad.n_rungs)]
    q = np.asarray([[b / 1000.0] * 2 for b in lad.bitrates_kbps]).T          # (H=2, F)
    prob, ban = _prob(bins)
    cheap = _policy("linear", mu=0.0)
    dear = _policy("linear", mu=1000.0)
    assert cheap._dp(prob, ban, q, 8, None) == lad.n_rungs - 1
    r = dear._dp(prob, ban, q, 8, None)
    assert bins[r] * 0.5 <= 4.0 + 1e-9 or r == 0                              # buffer 4 s: no stall chosen at a stall price of 1000
    sticky = _policy("linear", mu=0.0, sw=1000.0)
    assert sticky._dp(prob, ban, q, 8, float(q[0][2])) == 2


def test_ssim_objective_is_fuguPolicy():
    """FuguObjective(ssim) is FuguPolicy: the same session on two hard RP9 windows (rungs, metrics)."""
    import r13
    import specs13
    pos = ex.spread_hard(500, 3000, 2)
    wins = ex.fast_windows(pos)
    tcp = specs13.tcp_stats()
    for w in wins:
        a = specs13.build(specs13.pool()["fugu"])
        b = ch.build14(ch.fugu_spec("ssim"))
        ma, mb = r13.play_one(a, w, tcp), r13.play_one(b, w, tcp)
        assert ma == mb


def test_fugulin_differs_from_fugu_and_prices_matter():
    import r13
    import specs13
    w = ex.fast_windows(ex.spread_hard(500, 3000, 1))[0]
    tcp = specs13.tcp_stats()
    m_ssim = r13.play_one(ch.build14(ch.fugu_spec("ssim")), w, tcp)
    m_lin = r13.play_one(ch.build14(ch.fugu_spec("linear", mu=16.0)), w, tcp)
    assert m_lin["bitrate_mbps"] > m_ssim["bitrate_mbps"]                      # the linear objective values bitrate more


def test_sendbuffer_caps_the_decision_buffer():
    from abr.policy.base import State

    class Probe:
        name = "probe"
        seen = None

        def reset(self):
            pass

        def decide(self, state):
            self.seen = state.buffer_s
            return 0

    inner = Probe()
    sb = ch.SendBuffer(inner)
    st = State(buffer_s=14.0, last_rung=0, throughput_kbps=1000.0, throughput_history_kbps=(), rtt_ms=50.0, lcb_kbps=0.0)
    sb.decide(st)
    from abr.config import Config
    lad = Config().ladder
    assert inner.seen == pytest.approx(lad.buffer_cap_s - lad.segment_duration_s)
    sb.decide(State(buffer_s=6.0, last_rung=0, throughput_kbps=1000.0, throughput_history_kbps=(), rtt_ms=50.0, lcb_kbps=0.0))
    assert inner.seen == 6.0
    sb.decide(State(buffer_s=14.0, last_rung=0, throughput_kbps=1.0, throughput_history_kbps=(), rtt_ms=50.0, lcb_kbps=0.0,
                    playing=False))
    assert inner.seen == 14.0                                                  # the startup fill is untouched


def test_trigger_arm_builds_and_names_resolve():
    pol = ch.build14(ch.from_name("trig14:fugulin:s0"))
    assert pol.fetch_rule is not None and hasattr(pol, "_hist")
    for name in ("fugu_own", "fugulin", "fugulin_mu32", "mpc_h8", "robustmpc_h8", "bola_bt12", "bba_send", "bola_send"):
        assert ch.build14(ch.from_name(name)) is not None
