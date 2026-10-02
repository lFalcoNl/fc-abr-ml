"""Tests for the training pipeline: teacher soundness, dataset integrity, loop convergence + selection."""

from __future__ import annotations

import numpy as np
import torch

from abr.config import LadderConfig, ModelConfig, PolicyConfig, TrainConfig
from abr.data.scenarios import build_suite
from abr.data.traces import synth_trace
from abr.eval.simulator import PlayerState
from abr.features.schema import N_FEATURES
from abr.model.network import ABRNetwork
from abr.policy.lcb import ConformalLCB
from abr.policy.safety import certified_safe_set
from abr.training.dataset import build_dataset
from abr.training.loop import train
from abr.training.teacher import TeacherConfig, label_decision

_LAD = LadderConfig()
_POL = PolicyConfig()


def _fresh_player(trace, ladder, steps: int = 4):
    """Advance a player a few greedy-safe steps so it is in a realistic mid-session state."""
    from abr.eval.simulator import player_step
    ps = PlayerState(lcb=ConformalLCB(_POL.delta))
    for _ in range(steps):
        safe = certified_safe_set(ps.buffer_s, ps.lcb.lcb(), trace.samples[0].rtt_ms, ladder, _POL)
        player_step(ps, trace, ladder, max(safe))
    return ps


# --------------------------- teacher --------------------------- #

def test_teacher_rung_is_always_certified_safe() -> None:
    trace = synth_trace("cellular_tunnel", 7, duration_s=160, mean_kbps=4000.0, fade_prob=0.12)
    ps = _fresh_player(trace, _LAD)
    label = label_decision(ps, trace, _LAD, _POL, TeacherConfig())
    assert label.teacher_rung in label.safe_set


def test_teacher_is_deterministic() -> None:
    trace = synth_trace("wifi_roaming", 42, duration_s=160)
    a = label_decision(_fresh_player(trace, _LAD), trace, _LAD, _POL, TeacherConfig())
    b = label_decision(_fresh_player(trace, _LAD), trace, _LAD, _POL, TeacherConfig())
    assert a.teacher_rung == b.teacher_rung
    assert a.per_rung_stall == b.per_rung_stall


def test_teacher_sometimes_declines_the_top_safe_rung() -> None:
    # over a fade-heavy trace the anticipatory teacher must step below top-of-safe at least once
    trace = synth_trace("cellular_tunnel", 123, duration_s=320, mean_kbps=4000.0, fade_prob=0.15)
    ds = build_dataset([trace], _LAD, _POL, behaviors=("greedy",))
    declined = [ds.y_rung[i] < int(np.max(np.where(ds.safe_mask[i] > 0))) for i in range(len(ds))]
    assert any(declined), "teacher never anticipated (never stepped below top-safe) on a fade trace"


# --------------------------- dataset --------------------------- #

def test_dataset_shapes_and_provenance() -> None:
    traces = build_suite((7,), duration_s=120)[:2]
    ds = build_dataset(traces, _LAD, _POL, predictor_dims=9)
    assert ds.x.shape[1:] == (10, N_FEATURES)  # schema is append-only; never hardcode the width
    assert ds.y_stall.shape[1] == _LAD.n_rungs
    assert ds.y_pred.shape[1] == 9
    assert len(ds) == ds.x.shape[0] == ds.y_rung.shape[0]
    assert set(np.unique(ds.seeds).tolist()) == {7.0}  # only the train seed appears


def test_dataset_teacher_rung_is_inside_its_safe_mask() -> None:
    ds = build_dataset(build_suite((42,), duration_s=120)[:2], _LAD, _POL)
    for i in range(len(ds)):
        assert ds.safe_mask[i, ds.y_rung[i]] == 1.0


def test_dataset_predictor_targets_in_range() -> None:
    ds = build_dataset(build_suite((7,), duration_s=120)[:2], _LAD, _POL)
    assert np.all(ds.y_pred[:, -2:] >= 0.0) and np.all(ds.y_pred[:, -2:] <= 1.0)  # drop/recover are probs
    # Quantile dims 4..6 share the HORIZON-MINIMUM label, which is the quantity the
    # certificate's premise is about: it holds one rung for H segments and needs a lower
    # bound on the worst of them. They must agree with each other (tau, not the target,
    # differentiates them) and must never exceed dim 0, the next segment's throughput.
    assert all(np.allclose(ds.y_pred[:, d], ds.y_pred[:, 4]) for d in (5, 6))
    assert np.all(ds.y_pred[:, 4] <= ds.y_pred[:, 0] + 1e-6)
    assert np.any(ds.y_pred[:, 4] < ds.y_pred[:, 0] - 1e-6), (
        "the horizon minimum must actually differ from the next segment, "
        "or the quantile head is still learning the wrong quantity")
    assert np.all(np.isfinite(ds.y_pred))


def test_dataset_save_load_roundtrip(tmp_path) -> None:
    ds = build_dataset(build_suite((7,), duration_s=120)[:1], _LAD, _POL)
    p = tmp_path / "ds.npz"
    ds.save(p)
    from abr.training.dataset import Dataset
    back = Dataset.load(p)
    assert np.array_equal(back.x, ds.x) and np.array_equal(back.y_rung, ds.y_rung)


# --------------------------- loop --------------------------- #

def test_veto_sweep_is_selected_on_val_and_lies_in_the_grid() -> None:
    from abr.training.select import DEFAULT_VETO_GRID, best_veto, sweep_veto
    lad = _LAD
    net = ABRNetwork(ModelConfig(hidden=48, lstm_layers=1, trunk_mid=64), 32, lad.n_rungs)
    val_tr = [t for t in build_suite((5,), duration_s=120) if t.name in ("fiber", "cellular_tunnel")]
    table = sweep_veto(net, val_tr, lad, _POL, mu=16.0)
    assert [p.threshold for p in table] == list(DEFAULT_VETO_GRID)
    bv = best_veto(net, val_tr, lad, _POL, mu=16.0)
    assert bv.threshold in DEFAULT_VETO_GRID
    assert bv.val_qoe == max(p.val_qoe for p in table)


def test_training_returns_a_val_selected_veto_threshold() -> None:
    from abr.training.select import DEFAULT_VETO_GRID
    train_tr = [t for t in build_suite((7,), duration_s=120) if t.name in ("fiber", "cellular_tunnel")]
    val_tr = [t for t in build_suite((5,), duration_s=120) if t.name in ("fiber", "cellular_tunnel")]
    res = train(train_tr, val_tr, TrainConfig(epochs=4, batch_size=256, min_rank_acc_gate=0.0),
                ModelConfig(hidden=48, lstm_layers=1, trunk_mid=64), _LAD, sim_every=2)
    assert res.stall_veto_threshold in DEFAULT_VETO_GRID


def test_training_reduces_loss_and_returns_loadable_weights() -> None:
    lad = _LAD
    train_tr = [t for t in build_suite((7, 42), duration_s=120)
                if t.name in ("fiber", "cellular_tunnel", "wifi_roaming")]
    val_tr = [t for t in build_suite((5,), duration_s=120)
              if t.name in ("fiber", "cellular_tunnel", "wifi_roaming")]
    tcfg = TrainConfig(epochs=6, batch_size=256, min_rank_acc_gate=0.0)
    mcfg = ModelConfig(hidden=64, lstm_layers=1, trunk_mid=96)
    res = train(train_tr, val_tr, tcfg, mcfg, lad, sim_every=2)
    assert res.history[-1].train_loss < res.history[0].train_loss  # learning happened
    assert res.best_epoch >= 0
    # selected weights load cleanly into a fresh network of the recorded shape
    net = ABRNetwork(res.model_cfg, res.n_features, res.n_rungs)
    net.load_state_dict(res.state_dict)
    with torch.no_grad():
        out = net(torch.zeros(1, 10, res.n_features))
    assert out.actor_logits.shape == (1, res.n_rungs)
