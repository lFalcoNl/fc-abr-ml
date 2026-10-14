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
