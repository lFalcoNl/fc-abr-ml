"""Unit tests of the fcabr modules (no experimental stack needed)."""

from __future__ import annotations

import dataclasses
import hashlib
import itertools
import json
import math
from pathlib import Path

import numpy as np
import pytest

from fcabr.abandon import AbandonRule, TriggerNet, progress_features, session_context
from fcabr.adapters import BrowserSession, SimPolicy
from fcabr.config import DEFAULT_CONFIG, from_dict, load_config
from fcabr.controller import Controller
from fcabr.forecaster import N_FEATURES, TAUS, Calibration, quantile_curve, regime_label, session_features
from fcabr.media import load_media
from fcabr.objective import OBJECTIVES, build_objective
from fcabr.planner import pick
from fcabr.player_model import NO_LOCK, PlayerModel, decision_state, link_queue_kbit, with_abandon_cost
from fcabr.risk import RISK_MODELS, build_risk, scenario_kbps, scenario_rows, weighted_mean
from fcabr.state import Download, History, Observation
from fcabr.ttp import CapacityPath, deliver, median_kbps, transfer_time
from tests.conftest import TEST_CONFIG, config_param, needs_config


@pytest.fixture(scope="module")
def cfg():
    return load_config(TEST_CONFIG)


@pytest.fixture(scope="module")
def learned_cfg(cfg):
    """The default configuration with the learned abandonment rule (the default never abandons)."""
    return dataclasses.replace(cfg, abandon=dataclasses.replace(cfg.abandon, rule="learned"))


@pytest.fixture(scope="module")
def media():
    return load_media()


def history(n: int, kbps: float = 3000.0, size: float = 2000.0, rtt: float = 50.0) -> History:
    h = History()
    for _ in range(n):
        t = rtt / 1000 + size / kbps
        h.add(Download(size, t, rtt, size / t))
    return h


# ---- config ---------------------------------------------------------------------------------------------------------
def test_config_hash_and_roundtrip(cfg):
    assert len(cfg.sha256) == 64
    assert from_dict(cfg.to_dict()).sha256 == cfg.sha256
    assert math.isinf(cfg.abandon.guard_s)


def test_config_refuses_tampering(tmp_path):
    d = json.loads(TEST_CONFIG.read_text())
    d["objective"]["stall_price"] = 41.0
    p = tmp_path / "c.json"
    p.write_text(json.dumps(d))
    with pytest.raises(ValueError, match="sha256"):
        load_config(p)


def test_config_rejects_unknown_keys(cfg):
    d = cfg.to_dict()
    d["planner"]["lam"] = 1.0
    with pytest.raises(ValueError, match="expected keys"):
        from_dict(d)


# ---- media ----------------------------------------------------------------------------------------------------------
def test_media(media):
    assert media.n_rungs == 8 and media.n_encoded == 76 and media.segment_s == 2.0
    assert media.size_row(76) == media.size_row(0)
    row = media.size_row(3)
    assert all(a < b for a, b in itertools.pairwise(row))


# ---- ttp ------------------------------------------------------------------------------------------------------------
def test_deliver_constant_path():
    p = CapacityPath((1000.0,) * 10, 0.0)
    end, got, capped = deliver(p, 0.0, 2500.0, 0.1)
    assert end == pytest.approx(2.6) and got == pytest.approx(2500.0) and not capped
    end, got, _ = deliver(p, 0.0, 2500.0, 0.1, stop_at=1.0)
    assert end == 1.0 and got == pytest.approx(900.0)
    assert transfer_time(p, 0.0, 2500.0, 0.1)[0] == pytest.approx(2.6)


def test_path_is_periodic_and_capped():
    p = CapacityPath((100.0, 300.0), 0.0)
    assert p.at(0.5) == 100.0 and p.at(1.5) == 300.0 and p.at(2.5) == 100.0
    end, _, capped = deliver(CapacityPath((1.0,), 0.0), 0.0, 1e6, 0.0)
    assert capped and end == 600.0
    assert median_kbps(CapacityPath((1.0, 5.0, 3.0, 9.0), 0.0)) == 4.0


# ---- forecaster -----------------------------------------------------------------------------------------------------
def test_session_features():
    x, level = session_features(History())
    assert x.shape == (N_FEATURES,) and x.dtype == np.float32 and level == 1000.0
    x, level = session_features(history(12, kbps=3000.0))
    assert level == pytest.approx(3000.0, rel=1e-12)  # transfer time = download time - RTT
    assert np.all(x[:8] == 0.0)  # every goodput equals the level


def test_quantile_curve_identity_and_tails():
    table = np.sort(np.random.default_rng(0).normal(size=(len(TAUS), 3)), axis=0)
    u = np.repeat(TAUS[:, None], 3, axis=1)
    assert np.allclose(quantile_curve(table, u), table)
    lo = quantile_curve(table, np.full((1, 3), 1e-3))
    assert np.all(lo <= table[0])


def test_regime_label():
    assert regime_label([], 1500, 6000) == "normal"
    assert regime_label([8000.0] * 6, 1500, 6000) == "normal"
    assert regime_label([8000.0] * 6 + [1000.0] * 4, 1500, 6000) == "slow"
    assert regime_label([5000.0] * 3, 1500, 6000) == "slow"


def test_calibration_map_is_monotone(cfg):
    cal = Calibration(DEFAULT_CONFIG.parent.parent / "data" / cfg.forecast.calibration)
    t = np.sort(np.random.default_rng(1).normal(size=(len(TAUS), 12)), axis=0).astype(np.float32)
    for key in cal.maps:
        out = cal.apply(t, key)
        assert out.dtype == np.float32 and np.all(np.diff(out, axis=0) >= -1e-6)


# ---- abandonment ----------------------------------------------------------------------------------------------------
def make_rule(cfg, seed: int = 0, h: History | None = None) -> AbandonRule:
    hist = h if h is not None else history(10)
    return AbandonRule(
        cfg.abandon, TriggerNet(cfg.model_path("trigger", seed)), cfg.abandon.thresholds[seed], lambda: hist
    )


def test_progress_features_shape(learned_cfg):
    rule = make_rule(learned_cfg)
    ctx = rule.context()
    x = progress_features(2.0, 500.0, [200.0, 300.0], 4000.0, 300.0, 6.0, 2.0, 5, 8, ctx)
    assert x.shape == (rule.net.n_inputs,) and x.dtype == np.float32


def test_rule_never_checks_lowest_rung_or_startup(learned_cfg, media):
    rule = make_rule(learned_cfg)
    p = CapacityPath((50.0,) * 60, 0.0)
    sizes = media.size_row(5)
    assert not rule.fetch(p, 0.0, 0, sizes, 0.05, 2.0, 6.0, True).abandoned
    assert not rule.fetch(p, 0.0, 7, sizes, 0.05, 2.0, 6.0, False).abandoned


def test_rule_abandons_in_an_outage_and_refetches_lowest(learned_cfg, media):
    rule = make_rule(learned_cfg)
    p = CapacityPath((200.0,) * 60, 0.0)
    f = rule.fetch(p, 0.0, 7, media.size_row(5), 0.05, 2.0, 4.0, True)
    assert f.abandoned and f.rung == learned_cfg.abandon.refetch_rung and f.wasted_s >= 1.0


@pytest.mark.parametrize("kbps", [150.0, 600.0, 1500.0, 4000.0])
def test_stepwise_equals_whole_download(learned_cfg, media, kbps):
    """The browser form (start/check) and the simulator form (fetch) fire at the same second."""
    rule = make_rule(learned_cfg, 1)
    rng = np.random.default_rng(int(kbps))
    p = CapacityPath(tuple(float(x) for x in kbps * rng.lognormal(0, 0.6, 80)), 0.0)
    sizes, rtt = media.size_row(9), 0.08
    for rung in (3, 5, 7):
        f = rule.fetch(p, 0.0, rung, sizes, rtt, 2.0, 5.0, True)
        rule.start(rung, sizes, 2.0, 5.0, True)
        end, k, fired = deliver(p, 0.0, sizes[rung], rtt)[0], 1.0, None
        while k < end:
            if rule.check(k, deliver(p, 0.0, sizes[rung], rtt, stop_at=k)[1], rtt):
                fired = k
                break
            k += 1.0
        assert (fired is not None) == f.abandoned and (fired or 0.0) == f.wasted_s


def test_session_context_queue(cfg):
    ctx = session_context(history(5, kbps=100.0, size=100.0), cfg.abandon)
    assert ctx.stale_kbit == cfg.abandon.queue_fill * cfg.abandon.queue_min_kbit


# ---- rollout --------------------------------------------------------------------------------------------------------
def model(cfg, media, kbps: float, rule: AbandonRule | None = None) -> PlayerModel:
    rule = rule or make_rule(cfg)
    path = CapacityPath((kbps,) * 128, 50.0)
    return PlayerModel(path, media, cfg.player, with_abandon_cost(rule.fetch, cfg.abandon))


def test_rollout_fills_to_target_without_stall(cfg, media):
    m = model(cfg, media, 50_000.0)
    s = decision_state(50, 1, 2.0, True, 2, [2], 0.0)
    for _ in range(12):
        s, step = m.advance(s, 2)
        assert step.stall_s == 0.0
    assert s.buf <= cfg.player.buffer_target_s + media.segment_s + 1e-9
    assert s.buf > cfg.player.buffer_target_s


def test_rollout_fastswitch_replaces_buffered_segments(cfg, media):
    m = model(cfg, media, 50_000.0)
    s = decision_state(50, 6, 10.0, True, 1, [1] * 6, 0.0)
    s2, _ = m.advance(s, 5)
    assert s2.nmax == 6 and s2.last_dl[6] == 5
    assert any(s2.last_dl[i] == 5 for i in range(6))  # some buffered segments re-requested at 5


def test_rollout_lock_refuses_increase(cfg, media):
    m = model(cfg, media, 50_000.0)
    s = decision_state(50, 3, 4.0, True, 1, [1, 1, 1], 5.0)
    assert s.abandon_until == 5.0
    s2, _ = m.advance(s, 6)
    assert s2.final[3] == 1
    assert decision_state(50, 3, 4.0, True, 1, [1, 1, 1], 0.0).abandon_until == NO_LOCK


def test_link_queue(cfg):
    assert link_queue_kbit(CapacityPath((1.0,) * 4, 0.0), cfg.abandon) == cfg.abandon.queue_min_kbit
    assert link_queue_kbit(CapacityPath((1e9,) * 4, 0.0), cfg.abandon) == cfg.abandon.queue_max_kbit


# ---- planner --------------------------------------------------------------------------------------------------------
def test_scenario_kbps_constant_rate():
    grid = np.asarray([1, 2, 4, 8.0])
    kbps = scenario_kbps(grid, np.full(4, 1234.0, np.float32), 20, 1.0)
    assert kbps.shape == (20,) and np.allclose(kbps, 1234.0)
    assert np.all(scenario_kbps(grid, np.zeros(4, np.float32), 20, 1.0) == 1.0)


def test_pick_and_combine():
    assert pick([1.0, 3.0, 3.0 + 1e-13, 2.0]) == 1
    assert scenario_rows((0.05, 0.2, 0.5)) == [2, 4, 7]
    v = np.asarray([[1.0, 2.0], [3.0, 4.0]])
    assert np.allclose(weighted_mean(v, (3.0, 1.0)), [1.5, 2.5])


# ---- controller and adapters ----------------------------------------------------------------------------------------
def run_browser(ctl: Controller, kbps: float, n: int = 20) -> list[int]:
    sess = BrowserSession(ctl)
    out, buf = [], 0.0
    for k in range(n):
        r = sess.decide(buf, k > 0)
        out.append(r)
        size = ctl.media.size_row(k)[r]
        t = 0.05 + size / kbps
        sess.record(r, size, t, t, 0.05)
        buf = min(12.0, max(0.0, buf - t) + 2.0)
    return out


def test_controller_decides_up_on_a_fast_link(cfg):
    ctl = Controller(cfg, 0)
    rungs = run_browser(ctl, 40_000.0)
    assert rungs[0] == cfg.player.first_rung and max(rungs) == 7 and len(ctl.log) == 19


def test_controller_is_deterministic_and_resets(cfg):
    a, b = Controller(cfg, 3), Controller(cfg, 3)
    assert run_browser(a, 2500.0) == run_browser(b, 2500.0) == run_browser(a, 2500.0)


def test_controller_k_validation(cfg):
    ctl = Controller(cfg, 0)
    d = Download(1000.0, 0.5, 50.0, 2200.0)
    with pytest.raises(ValueError):
        ctl.decide(Observation(3, 2.0, True, 2, d))
    with pytest.raises(ValueError):
        ctl.decide(Observation(1, 2.0, True, 2, None))


def test_lock_mirror_after_abandonment(cfg):
    ctl = Controller(cfg, 0)
    d = Download(2000.0, 1.0, 50.0, 2100.0)
    r = ctl.decide(Observation(1, 2.0, True, 2, d))
    assert not ctl.log[-1].in_lock
    ctl.decide(Observation(2, 2.5, True, 0, Download(150.0, 3.0, 50.0, 150.0)))
    assert ctl.log[-1].in_lock == (r > 0)


def test_sim_policy_refuses_legacy_clamped_traces(cfg):
    pol = SimPolicy(Controller(cfg, 0))
    trace = dataclasses.make_dataclass("T", ["samples", "tick_s"])((), 1.0)
    with pytest.raises(ValueError):
        pol.fetch_rule(trace, 0.0, 1, [1.0] * 8, 0.05, 2.0, 4.0, True, False)


def test_level_bins_key():
    cal = Calibration(DEFAULT_CONFIG.parent.parent / "data" / "calibration_g8c_bins.json")
    lo, hi = cal.level_bins
    assert set(cal.maps) == {"b0", "b1", "b2"}
    assert cal.level_key(lo - 1.0) == "b0" and cal.level_key(lo) == "b1" and cal.level_key(hi + 1.0) == "b2"
    with pytest.raises(ValueError):
        Calibration(DEFAULT_CONFIG.parent.parent / "data" / "calibration_g8c_cond.json").level_key(1000.0)


@pytest.mark.parametrize(
    "name", [config_param(n) for n in sorted(p.stem for p in DEFAULT_CONFIG.parent.glob("*.json"))]
)
def test_every_shipped_config_loads(name):
    c = load_config(DEFAULT_CONFIG.parent / f"{name}.json")
    ctl = Controller(c, 0)
    assert run_browser(ctl, 3000.0, 6)[0] == c.player.first_rung


def test_never_rule_completes_every_request(cfg, media):
    never = dataclasses.replace(cfg, abandon=dataclasses.replace(cfg.abandon, rule="never"))
    rule = make_rule(never)
    p = CapacityPath((200.0,) * 60, 0.0)
    f = rule.fetch(p, 0.0, 7, media.size_row(5), 0.05, 2.0, 4.0, True)
    assert not f.abandoned and f.rung == 7
    rule.start(7, media.size_row(5), 2.0, 4.0, True)
    assert not any(rule.check(float(k), 100.0 * k, 0.05) for k in range(1, 30))


def test_jump_widens_the_continuation(cfg, media):
    from fcabr.planner import Search

    s = decision_state(50, 4, 6.0, True, 3, [3] * 4, 0.0)
    one = dataclasses.replace(cfg.planner, horizon=1, jump=1)  # one continuation step: the max over a superset
    obj = build_objective(cfg.objective)
    v1 = Search(model(cfg, media, 8000.0), one, obj).values(s)
    v2 = Search(model(cfg, media, 8000.0), dataclasses.replace(one, jump=2), obj).values(s)
    assert all(b >= a for a, b in zip(v1, v2, strict=True)) and v1 != v2


@dataclasses.dataclass
class _WireDownload:  # realplayer13/control.Download
    rung: int
    size_kbit: float
    fetch_s: float
    final_s: float
    rtt_ms: float
    abandoned: bool = False


def run_decider(sess, kbps: float, n: int) -> tuple[list[int], int, list[float]]:
    """A browser session the way W1's decider drives it: /decide per segment, /progress per second."""
    from fcabr.adapters import DeciderSession

    assert isinstance(sess, DeciderSession) and sess.rule == "ml"
    probs: list[float] = []
    orig = sess.abandon.net.prob

    def logged(x):  # realdash14/decider14.handle: logs p[0] of every trigger evaluation
        p = orig(x)
        probs.append(float(p[0]))
        return p

    sess.abandon.net.prob = logged
    media, rungs, checks, buf = sess.policy.media, [], 0, 0.0
    for k in range(n):
        r = sess.decide(buf, k > 0)
        rungs.append(r)
        size = media.size_row(k)[r]
        t = 0.05 + size / kbps
        if sess.checking:
            for sec in range(1, int(t) + 1):
                checks += 1
                sess.check(float(sec), min(size, kbps * (sec - 0.05)), 0.05, buf)
        sess.record(_WireDownload(r, size, t, t, 50.0))
        buf = min(12.0, max(0.0, buf - t) + 2.0)
    return rungs, checks, probs


def test_full_76_segment_browser_session(cfg):
    from fcabr.adapters import DeciderSession

    assert cfg.player.n_segments == 76
    sess = DeciderSession(Controller(cfg, 2))
    rungs, checks, _ = run_decider(sess, 1800.0, 76)
    assert len(rungs) == 76 and sess.policy.k == 76 and checks > 0
    with pytest.raises(ValueError, match="76 segments"):
        sess.decide(4.0, True)


def test_decider_probability_log_with_the_learned_rule(learned_cfg):
    from fcabr.adapters import DeciderSession

    sess = DeciderSession(Controller(learned_cfg, 0))
    _, checks, probs = run_decider(sess, 900.0, 30)
    assert checks > 0 and probs and all(0.0 <= p <= 1.0 for p in probs)
    assert sess.abandon.refetch == learned_cfg.abandon.refetch_rung


def test_forecaster_and_calibration_must_belong_together(cfg, tmp_path, monkeypatch):
    import fcabr.config as C  # noqa: N812

    data = tmp_path / "data"
    data.mkdir()
    d = json.loads((C.PACKAGE / "data" / cfg.forecast.calibration).read_text())
    d["forecaster_tag"] = "other"
    (data / cfg.forecast.calibration).write_text(json.dumps(d))
    (tmp_path / "models").symlink_to(C.PACKAGE / "models")
    monkeypatch.setattr(C, "PACKAGE", tmp_path)
    with pytest.raises(ValueError, match="calibration map for 'other'"):
        C.forecaster_tag(cfg)


@needs_config("srch_abm_rqbins1_never_j2_k76")
def test_freeze_refuses_the_retired_forecaster():
    from fcabr.frozen import RETIRED_FORECASTERS, write

    assert "g8c" in RETIRED_FORECASTERS
    with pytest.raises(ValueError, match="retired"):
        write("srch_abm_rqbins1_never_j2_k76")


def test_risk_registry(cfg):
    assert set(RISK_MODELS) == {"quantile_paths", "trajectory_paths"}
    risk = build_risk(cfg.risk)
    with pytest.raises(ValueError, match=r"risk\.model"):
        build_risk(dataclasses.replace(cfg.risk, model="nope"))
    ctl = Controller(cfg, 0)
    run_browser(ctl, 2500.0, 4)
    fc = ctl.forecaster.forecast(ctl.history)
    paths = risk.scenarios(fc)
    assert len(paths) == len(cfg.risk.quantiles) and all(len(p) == cfg.risk.scenario_s for p in paths)
    means = [float(p.mean()) for p in paths]  # quantile paths, lowest first
    assert means == sorted(means)


def test_objective_registry(cfg, media):
    assert set(OBJECTIVES) == {"vmaf_stall"}
    with pytest.raises(ValueError, match=r"objective\.model"):
        build_objective(dataclasses.replace(cfg.objective, model="nope"))
    obj, m = build_objective(cfg.objective), model(cfg, media, 8000.0)
    s = decision_state(cfg.player.n_segments, 4, 6.0, True, 3, [3] * 4, 0.0)
    shown = m.shown_vmaf(s, 1)
    assert obj.path_value(m, s, 1, 0.5) == shown - cfg.objective.stall_price * 0.5
    assert obj.score(m, s, 10.0) == 10.0 + cfg.objective.terminal_value_per_s * min(6.0, cfg.objective.terminal_cap_s)


def test_single_scorer_is_mains_analysis14():
    from fcabr.analysis import SCORER, pinned_sha256, scorer

    assert hashlib.sha256(SCORER.read_bytes()).hexdigest() == pinned_sha256()
    mod = scorer()
    assert hasattr(mod, "__file__") and Path(mod.__file__) == SCORER


# ---- R15 N3 / N3c -------------------------------------------------------------------------------------------------
N3C = "srch_abm_rqbins1_never_j2_k76_f100_fs_swk5.15"


def test_rollout_fastswitch_off_requests_only_the_new_segment(cfg, media):
    m = model(cfg, media, 50_000.0)
    s = decision_state(50, 6, 10.0, True, 1, [1] * 6, 0.0)
    s2, _ = m.advance(s, 5, fast_switch=False)
    assert s2.nmax == 6 and s2.last_dl[6] == 5 and s2.last_dl[:6] == (1,) * 6


def test_choose_fast_switch_and_switch_cost():
    from fcabr.planner import choose

    on, off = np.array([1.0, 3.0, 2.0]), np.array([1.0, 3.0, 2.5])
    assert choose(on)[:2] == (1, True)
    assert choose(on, on.copy())[:2] == (1, True)  # ties: fastSwitch on
    r, fs, final = choose(on, off, np.array([0.0, 1.0, 0.0]))
    assert (r, fs) == (2, False) and final.tolist() == [1.0, 2.0, 2.5]


def test_switch_table(cfg):
    from fcabr.config import PACKAGE
    from fcabr.planner import SwitchTable

    t = SwitchTable(PACKAGE / "data" / "ssim_table.json")
    d = t.switch_db(3, 5)
    assert d[3] == 0.0 and d.shape == (8,) and (d >= 0).all()
    assert d[0] == abs(t.db[0, 5] - t.db[3, 4])
    assert t.switch_db(3, 5 + t.db.shape[1]).tolist() == d.tolist()  # index modulo the table


@needs_config(N3C)
def test_off_levers_keep_the_config_hash(cfg):
    d = cfg.to_dict()
    assert "fast_switch_action" not in d["planner"] and from_dict(d).sha256 == cfg.sha256
    n3c = load_config(Path(DEFAULT_CONFIG).with_name(f"{N3C}.json"))
    p = n3c.to_dict()["planner"]
    assert p["fast_switch_action"] and p["switch_cost_per_db"] == 5.15 and p["switch_table"] == "ssim_table.json"
    assert "data/ssim_table.json" in n3c.files_sha256
    with pytest.raises(ValueError):
        from_dict({**n3c.to_dict(), "planner": {**p, "switch_table": ""}})


@needs_config(N3C)
def test_n3c_controller_and_browser_fast_switch():
    from fcabr.adapters import DeciderSession

    n3c = load_config(Path(DEFAULT_CONFIG).with_name(f"{N3C}.json"))
    ctl = Controller(n3c, 0)
    sess = DeciderSession(ctl)
    assert sess.fast_switch  # segment 0
    rungs, _, _ = run_decider(sess, 40_000.0, 30)
    assert max(rungs) == 7 and sess.fast_switch == ctl.last_fast_switch == ctl.log[-1].fast_switch
    for e in ctl.log:  # no replacement recorded for a request with fastSwitch off
        assert e.fast_switch or e.n_replaced == 0
    assert SimPolicy(ctl).last_fast_switch == ctl.last_fast_switch


def test_step_counts_replacement_and_total_kbit(cfg, media):
    m = model(cfg, media, 50_000.0)
    s = decision_state(50, 6, 10.0, True, 1, [1] * 6, 0.0)
    s2, st = m.advance(s, 5)
    n_rep = sum(s2.last_dl[i] == 5 for i in range(6))
    assert n_rep >= 1 and st.redo_kbit > 0 and st.total_kbit == st.redo_kbit + media.size_row(6)[5]
    _, st_off = m.advance(s, 5, fast_switch=False)
    assert st_off.redo_kbit == 0.0 and st_off.total_kbit == media.size_row(6)[5]


def test_n8_config_and_browser_session(cfg):
    from fcabr.adapters import DeciderSession
    from fcabr.config import PlannerConfig

    n8 = load_config(
        Path(DEFAULT_CONFIG).with_name("srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr.json")
    )
    assert n8.planner.switch_cost_in_rollout and n8.objective.redownload_price_per_kbit == 0.000529
    assert (
        set(PlannerConfig.OPTIONAL) <= set(n8.to_dict()["planner"])
        and "total_kbit_price" not in n8.to_dict()["objective"]
    )
    with pytest.raises(ValueError):  # the rollout switch cost needs a kappa
        p = {**n8.to_dict()["planner"], "switch_cost_per_db": 0.0, "switch_table": ""}
        from_dict({**n8.to_dict(), "planner": p})
    rungs, _, _ = run_decider(DeciderSession(Controller(n8, 0)), 8_000.0, 30)
    assert len(rungs) == 30
