"""RC-ABR v4 (policy/riskctl4.py): the defaults are v3 exactly; each session control only lowers risk."""

from __future__ import annotations

import numpy as np

from abr.config import Config
from abr.eval.simulator import SimConfig, simulate
from abr.hard_suite import DEV_SEEDS, hard_suite
from abr.policy.riskctl import CUM_GRID_S, TAUS
from abr.policy.riskctl3 import PlanCellRiskMPC, PlanConfig
from abr.policy.riskctl4 import SessionConfig, SessionRiskMPC

V3 = {"mode": "chance", "recourse": True, "branches": 5, "recourse_cells": ("calm", "low_level"), "sw_w": 1.5,
      "startup_lowest": True, "up_hold": 1, "terminal_rel": 0.2, "recal_eta": 0.05, "recal_gate": 0.05}


class _Spread:
    use_rtt = False

    def __call__(self, feats, hist, lvl):  # type: ignore[no-untyped-def]
        q = np.log(1.2) + 0.3 * (np.arange(len(TAUS)) - 7.0)
        return np.repeat(q[:, None], len(CUM_GRID_S), axis=1)


def _traces(n: int = 3):  # type: ignore[no-untyped-def]
    return [t for _, t in list(hard_suite(DEV_SEEDS[:1]))[:n]]


def _run(pol, tr):  # type: ignore[no-untyped-def]
    c = Config()
    return simulate(pol, tr, c.ladder, SimConfig(policy=c.policy))


def test_defaults_reproduce_v3() -> None:
    c = Config()
    for tr in _traces():
        a = _run(PlanCellRiskMPC(_Spread(), c.ladder, PlanConfig(**V3)), tr)
        b = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3)), tr)
        assert a.rungs == b.rungs


def test_clean_level_cap_never_raises_the_rate_while_clean() -> None:
    """Until the first stall, a lower level cap gives a lower or equal mean rung."""
    c = Config()
    for tr in _traces():
        a = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3)), tr)
        b = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, clean_z=4.0)), tr)
        assert np.mean(b.rungs[:10]) <= np.mean(a.rungs[:10]) + 1e-9


def test_onset_cost_lowers_plan_values_only_where_a_stall_starts() -> None:
    from abr.policy.base import State
    c = Config()
    rate = np.full(len(CUM_GRID_S), 900.0)
    st = State(buffer_s=7.0, last_rung=2, throughput_kbps=900.0, throughput_history_kbps=(900.0,) * 5,
               rtt_ms=45.0, lcb_kbps=800.0, playing=True)
    p0 = SessionRiskMPC(_Spread(), c.ladder, SessionConfig(mode="chance"))
    p1 = SessionRiskMPC(_Spread(), c.ladder, SessionConfig(mode="chance", event_w=5.0))
    v0, s0 = p0._rollout(rate, st, 3)
    v1, s1 = p1._rollout(rate, st, 3)
    assert np.allclose(s0, s1) and (s0 > 1e-6).any() and (s0 == 0).any()
    assert np.allclose(v0[s0 == 0], v1[s0 == 0])
    assert np.all(v1[s0 > 1e-6] <= v0[s0 > 1e-6] - 5.0 + 1e-9)


def test_clean_open_loop_matches_open_loop_on_a_stall_free_session() -> None:
    c = Config()
    for tr in _traces():
        a = SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**{**V3, "recourse": False}))
        sa = _run(a, tr)
        if any(a.losses):
            continue
        b = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, clean_open_loop=True)), tr)
        assert sa.rungs == b.rungs


def test_uniform_cell_caps_equal_the_global_cap() -> None:
    c = Config()
    for tr in _traces():
        a = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, clean_z=3.0)), tr)
        b = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, clean_z_cells=(3.0,) * 5)), tr)
        assert a.rungs == b.rungs


def test_new_controls_off_by_default_and_fast_free_lifts_the_cap() -> None:
    c = Config()
    for tr in _traces():
        a = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, clean_z=1.0)), tr)
        b = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, clean_z=1.0, stall_z=1e9, fast_free=0.0,
                                                                     low_sw_w=-1.0)), tr)
        assert a.rungs == b.rungs
        free = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, clean_z=1.0, fast_free=1e-9)), tr)
        plain = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3)), tr)
        assert free.rungs == plain.rungs        # a threshold every link passes lifts every cap


def test_stall_cap_only_acts_after_a_stall() -> None:
    c = Config()
    for tr in _traces():
        pol = SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, stall_z=-12.0))
        s = _run(pol, tr)
        ref = SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3))
        r = _run(ref, tr)
        if not any(ref.losses):
            assert s.rungs == r.rungs


def test_unarmed_session_is_the_uncapped_planner_and_triggers_arm_it() -> None:
    """With an arming trigger, an unarmed session plays exactly the uncapped planner; triggers arm it."""
    from abr.policy.base import State
    c = Config()
    capped = dict(V3, clean_z=1.0, stall_z=1.0)
    for tr in _traces():
        a = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3)), tr)
        # a trigger that never fires (buffer below 0.001 s while playing, a 1000x drop) = the uncapped planner
        b = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**capped, arm_buf=1e-3, arm_drop=1e-3)), tr)
        # identical up to and including the first segment that stalls (a stall arms the caps)
        k = next((i for i, x in enumerate(b.rebuffer_s) if x > 0 and i > 0), len(b.rungs) - 1)
        assert a.rungs[:k + 1] == b.rungs[:k + 1]
    p = SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**capped, arm_drop=0.5))
    p.reset()
    assert not p._is_armed()
    st = State(buffer_s=10.0, last_rung=3, throughput_kbps=400.0, throughput_history_kbps=(2000.0, 400.0),
               rtt_ms=45.0, lcb_kbps=300.0, playing=True)
    p.decide(st)
    assert p._is_armed()
    q = SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**capped, arm_buf=4.0))
    q.reset()
    q.decide(State(buffer_s=3.0, last_rung=3, throughput_kbps=2000.0, throughput_history_kbps=(2000.0, 2000.0),
                   rtt_ms=45.0, lcb_kbps=1500.0, playing=True))
    assert q._is_armed()


def test_no_trigger_means_armed_from_the_start() -> None:
    c = Config()
    for tr in _traces():
        a = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, clean_z=1.0)), tr)
        b = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, clean_z=1.0, armed_terminal_rel=-1.0)), tr)
        assert a.rungs == b.rungs


def test_slow_free_lifts_the_caps_on_slow_links() -> None:
    """On a link slower than slow_free, a capped session plays exactly as the uncapped planner."""
    c = Config()
    for tr in _traces():
        slow = max(s.bandwidth_kbps for s in tr.samples) / 1000.0 + 1.0     # every rate is "slow"
        a = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3)), tr)
        b = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, clean_z=1.0, stall_z=1.0,
                                                                     slow_free=slow)), tr)
        assert a.rungs[1:] == b.rungs[1:]


def test_recovery_plays_the_lowest_rung_after_a_stall_until_the_buffer_refills() -> None:
    c = Config()
    for tr in _traces():
        s = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, recover_buf=6.0)), tr)
        for i in range(2, len(s.rungs)):
            if s.rebuffer_s[i - 1] > 0 and s.buffer_before_s and s.buffer_before_s[i] < 6.0 - 1e-6:
                assert s.rungs[i] == 0


def test_rtt_corrected_band_sees_a_fast_link_behind_small_segments() -> None:
    """800 kbit fetched in 0.057 s at 45 ms RTT measures 14 Mb/s; the link itself runs at about 66 Mb/s."""
    from abr.policy.base import State
    c = Config()
    st = State(buffer_s=8.0, last_rung=0, throughput_kbps=14000.0, throughput_history_kbps=(14000.0,),
               rtt_ms=45.0, lcb_kbps=12000.0, playing=True)
    plain = SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, clean_z=1.0, fast_free=1.3, band_window=0))
    plain.reset()
    plain.decide(st)
    assert not plain._fast
    corr = SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, clean_z=1.0, fast_free=1.3, band_window=0,
                                                              band_rtt_correct=True))
    corr.reset()
    corr._own_sizes = [800.0]     # the policy's previous decision fetched 800 kbit
    corr._n_dec = 1
    corr.decide(st)
    assert corr._fast


def test_outage_marks_the_session_and_overrides_the_band() -> None:
    from abr.policy.base import State
    c = Config()
    p = SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, clean_z=1.0, slow_free=5.0, band_window=0,
                                                           outage_kbps=300.0, outage_z=0.0))
    p.reset()
    p.decide(State(buffer_s=8.0, last_rung=1, throughput_kbps=1000.0, throughput_history_kbps=(1000.0,),
                   rtt_ms=45.0, lcb_kbps=800.0, playing=True))
    assert p._free() and not p._outage            # slow link: released
    p.decide(State(buffer_s=8.0, last_rung=1, throughput_kbps=100.0, throughput_history_kbps=(1000.0, 100.0),
                   rtt_ms=45.0, lcb_kbps=80.0, playing=True))
    assert p._outage and not p._free()            # an outage was measured: the caps apply again


def test_band_start_free_releases_the_first_decisions() -> None:
    from abr.policy.base import State
    c = Config()
    p = SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, clean_z=1.0, slow_free=2.0, band_window=0,
                                                           band_start_free=2))
    p.reset()
    st = State(buffer_s=8.0, last_rung=1, throughput_kbps=5000.0, throughput_history_kbps=(5000.0,),
               rtt_ms=45.0, lcb_kbps=4000.0, playing=True)
    p.decide(st)
    assert p._free()
    p.decide(st)
    p.decide(st)
    assert not p._free()


def test_band_uses_the_whole_session_not_the_state_window() -> None:
    """The state carries 10 measurements; the band median over a session must see all of them."""
    c = Config()
    for tr in _traces(1):
        p = SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, clean_z=1.0, fast_free=1.3, band_window=0))
        s = _run(p, tr)
        assert len(p._sess_rates) == len(s.rungs) - 1


def test_drain_guard_only_lowers_the_rung() -> None:
    c = Config()
    for tr in _traces():
        a = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, band_window=0)), tr)
        b = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, band_window=0, floor_q=0.1)), tr)
        # the guard acts on the decision it is given; along the run it can only keep rungs lower or equal on average
        assert np.mean(b.rungs) <= np.mean(a.rungs) + 1e-9


def test_few_switch_family() -> None:
    from abr.policy.riskctl4 import few_switch_sequences
    s = few_switch_sequences(8, 10, 2, 2)
    assert s.shape[1] == 10
    assert (np.count_nonzero(np.diff(s, axis=1), axis=1) <= 2).all()
    assert (np.abs(np.diff(s, axis=1)) <= 2).all()
    assert len({tuple(x) for x in s}) == len(s)
    c = Config()
    p = SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**{**V3, "horizon": 10}, few_switch=2))
    assert p._seqs.shape[1] == 10
    for tr in _traces(1):
        _run(p, tr)        # runs end to end


def test_log_quality_term_adds_only_the_concave_bonus() -> None:
    """q_log_w adds q_log_w * ln(q / q_lowest) per planned segment and nothing else (0: unchanged)."""
    from abr.policy.base import State
    c = Config()
    rate = np.full(len(CUM_GRID_S), 3000.0)
    st = State(buffer_s=7.0, last_rung=2, throughput_kbps=3000.0, throughput_history_kbps=(3000.0,) * 5,
               rtt_ms=45.0, lcb_kbps=2500.0, playing=True)
    p0 = SessionRiskMPC(_Spread(), c.ladder, SessionConfig(mode="chance"))
    p1 = SessionRiskMPC(_Spread(), c.ladder, SessionConfig(mode="chance", q_log_w=0.7))
    v0, s0 = p0._rollout(rate, st, 3)
    v1, s1 = p1._rollout(rate, st, 3)
    q = p0._q[p0._seqs]
    np.testing.assert_allclose(v1 - v0, 0.7 * np.log(q / p0._q[0]).sum(axis=1))
    np.testing.assert_allclose(s1, s0)
    assert SessionConfig().q_log_w == 0.0


def test_cvar_weights_default_to_the_plain_expectation_and_move_mass_to_the_tail() -> None:
    from abr.policy.riskctl import scenario_weights
    base = np.diff(np.concatenate([[0.0], (TAUS[1:] + TAUS[:-1]) / 2, [1.0]]))
    np.testing.assert_allclose(scenario_weights(SessionConfig()), base)
    w = scenario_weights(SessionConfig(cvar_w=0.5, cvar_beta=0.1))
    assert abs(w.sum() - 1.0) < 1e-12
    assert w[TAUS <= 0.1].sum() > base[TAUS <= 0.1].sum()
    w1 = scenario_weights(SessionConfig(cvar_w=1.0, cvar_beta=0.1))
    assert w1[TAUS > 0.1].sum() == 0.0


def test_cvar_off_reproduces_the_controller() -> None:
    c = Config()
    for tr in _traces(2):
        a = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3)), tr)
        b = _run(SessionRiskMPC(_Spread(), c.ladder, SessionConfig(**V3, cvar_w=0.0, cvar_beta=0.1)), tr)
        assert a.rungs == b.rungs
