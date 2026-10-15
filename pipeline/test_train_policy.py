"""Unit tests for train_policy.py (synthetic data only).

    cd abr_v2 && python -m pytest ../pipeline/test_train_policy.py -q
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))

from train_policy import ES, stage_bc  # noqa: E402


def test_es_climbs_a_smooth_objective() -> None:
    target = np.array([0.5, -1.0, 2.0])
    es = ES(np.zeros(3), sigma=0.1, lr=0.05, seed=0)
    f = lambda th: -float(np.sum((th - target) ** 2))  # noqa: E731
    start = f(es.theta)
    for _ in range(300):
        eps = es.ask(8)
        es.tell(eps, np.array([f(es.theta + es.sigma * e) for e in eps]),
                np.array([f(es.theta - es.sigma * e) for e in eps]))
    assert f(es.theta) > start + 4.0 and np.allclose(es.theta, target, atol=0.3)


def test_es_state_round_trip() -> None:
    a = ES(np.ones(4), 0.1, 0.05, seed=2)
    eps = a.ask(3)
    a.tell(eps, np.arange(3.0), -np.arange(3.0))
    b = ES(np.zeros(4), 0.1, 0.05, seed=9)
    b.load(a.state())
    assert np.array_equal(a.theta, b.theta) and np.array_equal(a.ask(2), b.ask(2))


def test_bc_flattening_matches_the_numpy_policy(tmp_path) -> None:  # type: ignore[no-untyped-def]
    from abr.policy.mlp_policy import MLPShape, forward
    rng = np.random.default_rng(0)
    x = rng.normal(size=(600, 6))
    y = (x[:, 0] > 0).astype(int) + 2 * (x[:, 1] > 0).astype(int)
    res = stage_bc(x, y, (6, 8, 4), {"epochs": 40, "lr": 0.01}, 0, tmp_path)
    layers = MLPShape((6, 8, 4)).unflatten(np.asarray(res["theta"]))
    pred = np.argmax(forward(layers, (x - np.asarray(res["mean"])) / np.asarray(res["scale"])), axis=1)
    assert res["val_accuracy"] > 0.85 and (pred == y).mean() > 0.85


def test_es_state_resumes_from_the_live_file_or_the_committed_snapshot(tmp_path) -> None:  # type: ignore[no-untyped-def]
    import json
    from train_policy import load_es_state
    assert load_es_state(tmp_path) is None
    (tmp_path / "es_checkpoint.json").write_text(json.dumps({"tag": "snapshot"}))
    assert load_es_state(tmp_path) == {"tag": "snapshot"}
    (tmp_path / "es_state.json").write_text(json.dumps({"tag": "live"}))
    assert load_es_state(tmp_path) == {"tag": "live"}
    (tmp_path / "es_state.json").write_text('{"tag": "li')          # a live file caught mid-write
    assert load_es_state(tmp_path) == {"tag": "snapshot"}


def test_write_atomic_replaces_the_whole_file(tmp_path) -> None:  # type: ignore[no-untyped-def]
    from train_policy import write_atomic
    f = tmp_path / "es_state.json"
    write_atomic(f, "first")
    write_atomic(f, "second")
    assert f.read_text() == "second" and not list(tmp_path.glob("*.tmp"))


def test_delegated_first_decision_is_the_mpc_baselines_choice() -> None:
    """The ML's pre-measurement decision equals the tuned plain-MPC baseline's at every initial estimate."""
    from abr.config import Config
    from abr.policy.base import State
    from abr.policy.mlp_policy import mpc_first_rule
    from common import MU, mpc_policy
    lad = Config().ladder
    rule = mpc_first_rule(lad, 5, MU)
    base = mpc_policy(lad, 5)
    seen = set()
    for c0 in np.geomspace(100.0, 200000.0, 60):
        st = State(buffer_s=0.0, last_rung=0, throughput_kbps=float(c0), throughput_history_kbps=(), rtt_ms=40.0,
                   lcb_kbps=0.0, playing=False)
        base.reset()
        r = rule(st)
        assert r == base.decide(st)
        seen.add(r)
    assert len(seen) >= 2                     # the comparison covered more than one first rung


def test_init_from_takes_the_best_es_centre_and_the_normalisation(tmp_path, monkeypatch) -> None:  # type: ignore[no-untyped-def]
    import json
    import pytest
    import train_policy
    from train_policy import init_from
    src = tmp_path / "pipeline" / "dev_runs" / "run" / "seed0"
    src.mkdir(parents=True)
    monkeypatch.setattr(train_policy, "PIPE", tmp_path / "pipeline")   # relative paths in the record
    shape = (3, 2)
    (src / "bc.json").write_text(json.dumps({"theta": [0.0] * 8, "mean": [1, 2, 3], "scale": [1, 1, 1],
                                             "val_accuracy": 0.9}))
    hist = [{"generation": g, "centre": c, "theta": [float(g)] * 8} for g, c in enumerate([0.1, 0.7, 0.4])]
    (src / "es_checkpoint.json").write_text(json.dumps({"es": {"history": hist}, "baseline_rows": []}))
    bc = init_from(src, shape)
    assert bc["theta"] == [1.0] * 8 and bc["mean"] == [1, 2, 3] and bc["init"]["generation"] == 1
    with pytest.raises(SystemExit):
        init_from(src, (4, 2))
