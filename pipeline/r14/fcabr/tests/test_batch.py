"""The vectorised search (fcabr.batch_search) against the scalar search (fcabr.planner.Search): bit-identical values."""

from __future__ import annotations

import dataclasses

import numpy as np
import pytest

from fcabr.abandon import build_abandon
from fcabr.batch_search import BatchSearch, _transfer
from fcabr.config import CONFIGS, load_config
from fcabr.controller import Controller
from fcabr.media import load_media
from fcabr.objective import build_objective
from fcabr.planner import Search
from fcabr.player_model import PlayerModel, decision_state, with_abandon_cost
from fcabr.state import History
from fcabr.ttp import CapacityPath, deliver, transfer_time
from tests.conftest import needs_config

TRAJ = CONFIGS / "srch_abm_rqbins1_never_j2_k76_f100_traj16.json"


needs_traj = needs_config(TRAJ.stem)  # f100 weights and the N1' trajectory pool are not published


@pytest.fixture(scope="module")
def cfg():
    return load_config(TRAJ)


B3 = CONFIGS / "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126.json"


def scalar_values(cfg, media, paths, rtt, s, fast_switch=True, table=None):
    h = History()
    rule = build_abandon(cfg, 0, lambda: h)
    fetch = with_abandon_cost(lambda *a: rule.fetch(*a), cfg.abandon)
    obj = build_objective(cfg.objective)
    models = [PlayerModel(CapacityPath(tuple(float(x) for x in p), rtt), media, cfg.player, fetch) for p in paths]
    return np.asarray([Search(m, cfg.planner, obj, fast_switch, table).values(s) for m in models], float)


@needs_traj
@pytest.mark.parametrize("seed", range(6))
def test_batch_equals_scalar(cfg, seed):
    media, rng = load_media(), np.random.default_rng(seed)
    bs = BatchSearch(media, cfg.player, cfg.planner, cfg.objective)
    n_seg = cfg.player.n_segments
    for trial in range(3):
        k = int(rng.integers(1, n_seg - 1))
        last = int(rng.integers(0, 8))
        rungs = [int(x) for x in rng.integers(0, 8, k)]
        rungs[-1] = last
        lock = float(rng.choice([0.0, rng.uniform(0, 10)]))
        s = decision_state(n_seg, k, float(rng.uniform(0, 30)), True, last, rungs, lock)
        base = rng.lognormal(np.log(rng.choice([300, 1500, 5000, 20000])), 1.0, (4, 1))
        paths = np.maximum(base * rng.lognormal(0, 0.8, (4, 128)), 1.0)
        if trial == 0:
            paths[:, 3:40] = 1.0  # an outage: long, capped transfers
        rtt = float(rng.uniform(20, 300))
        assert np.array_equal(bs.values(paths, rtt, s), scalar_values(cfg, media, paths, rtt, s))


@pytest.mark.parametrize("seed", range(6))
@pytest.mark.parametrize("fast_switch", [True, False])
def test_batch_equals_scalar_with_the_r15_levers(seed, fast_switch):
    """N3 (first request without fastSwitch), N3c-B/B2 kbit prices, N8 rollout switch cost: bit-identical."""
    from fcabr.config import PACKAGE
    from fcabr.planner import SwitchTable

    cfg = load_config(B3)
    media, rng = load_media(), np.random.default_rng(100 + seed)
    table = SwitchTable(PACKAGE / "data" / cfg.planner.switch_table)
    bs = BatchSearch(media, cfg.player, cfg.planner, cfg.objective, table)
    n_seg = cfg.player.n_segments
    for trial in range(3):
        k = int(rng.integers(1, n_seg - 1))
        last = int(rng.integers(0, 8))
        rungs = [int(x) for x in rng.integers(0, 8, k)]
        rungs[-1] = last
        lock = float(rng.choice([0.0, rng.uniform(0, 10)]))
        s = decision_state(n_seg, k, float(rng.uniform(0, 30)), True, last, rungs, lock)
        base = rng.lognormal(np.log(rng.choice([300, 1500, 5000, 20000])), 1.0, (3, 1))
        paths = np.maximum(base * rng.lognormal(0, 0.8, (3, 128)), 1.0)
        if trial == 0:
            paths[:, 3:40] = 1.0
        rtt = float(rng.uniform(20, 300))
        got = bs.values(paths, rtt, s, fast_switch)
        assert np.array_equal(got, scalar_values(cfg, media, paths, rtt, s, fast_switch, table))


def test_batch_engine_r15_candidate_inside_the_controller():
    """N3c-B3 with planner.engine batch: same rungs, fastSwitch settings and values as the scalar engine."""
    from tests.test_units import run_browser

    cfg = load_config(B3)
    a = Controller(dataclasses.replace(cfg, planner=dataclasses.replace(cfg.planner, engine="batch")), 2)
    b = Controller(cfg, 2)
    assert run_browser(a, 3000.0, 25) == run_browser(b, 3000.0, 25)
    assert [(x.values, x.combined, x.fast_switch, x.n_replaced) for x in a.log] == [
        (x.values, x.combined, x.fast_switch, x.n_replaced) for x in b.log
    ]


@needs_traj
def test_batch_engine_is_bit_identical_inside_the_controller(cfg):
    """Same decisions and values with planner.engine batch and scalar (trajectory paths, 16 per decision)."""
    from tests.test_units import run_browser

    a = Controller(cfg, 1)
    b = Controller(dataclasses.replace(cfg, planner=dataclasses.replace(cfg.planner, engine="scalar")), 1)
    assert run_browser(a, 2200.0, 12) == run_browser(b, 2200.0, 12)
    assert [x.values for x in a.log] == [x.values for x in b.log]


def test_transfer_matches_ttp():
    rng = np.random.default_rng(7)
    kbps = np.maximum(rng.lognormal(6, 2, (3, 128)), 1.0)
    kbps[1, 10:] = 1.0
    t0 = rng.uniform(0, 50, 30)
    size = rng.uniform(100, 20000, 30)
    pidx = rng.integers(0, 3, 30)
    d_new = _transfer(kbps, pidx, t0, size, 0.08, True)
    d_rep = _transfer(kbps, pidx, t0, size, 0.08, False)
    for i in range(30):
        path = CapacityPath(tuple(kbps[pidx[i]]), 0.0)
        end, _, _ = deliver(path, t0[i], size[i], 0.08)
        assert d_new[i] == end - t0[i]
        assert d_rep[i] == transfer_time(path, t0[i], size[i], 0.08)[0]


@needs_traj
def test_batch_engine_refuses_unsupported_configs(cfg):
    from fcabr.config import from_dict

    d = cfg.to_dict()
    d["abandon"]["rule"] = "learned"
    with pytest.raises(ValueError, match="batch"):
        from_dict(d)
