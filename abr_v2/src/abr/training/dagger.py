"""DAgger: label the states the controller itself visits, not only the teacher's.

Why. Behaviour cloning trains on the teacher's trajectories and the certificate-greedy
ones, and on those the controller agrees with its teacher about 92 percent of the time.
On its OWN trajectory, measured on the validation suite, it agrees 64.5 percent of the
time: small errors move it into states neither rollout visited, where it has no
supervision, and the errors compound. The visible symptom is under-commitment on stable
links. With the buffer full, the teacher takes the top certified rung 80 percent of the
time and the controller 50 percent, so on calm links it loses to its own certificate-only
ablation, which simply takes the top rung.

The remedy is the standard one (Ross, Gordon and Bagnell, AISTATS 2011): roll out the
current learner, ask the teacher what it should have done at every state it reached,
aggregate, retrain. The Comyco-style baseline in this roster is already trained this way,
so the controller was the only learned model without it.

Data discipline is unchanged: rollouts run on TRAINING traces only, the teacher sees the
true future of those traces only, and every selection happens on the validation suite.
"""
from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from typing import Any

import numpy as np
import numpy.typing as npt

from abr.config import FeatureConfig, LadderConfig, ModelConfig, PolicyConfig
from abr.data.traces import Trace
from abr.eval.simulator import PlayerState, _index, build_state, n_segments_for, player_step
from abr.features.pipeline import FeatureExtractor
from abr.policy.lcb import ConformalLCB
from abr.training.dataset import Dataset, _emit_rawtick, _predictor_target
from abr.training.teacher import TeacherConfig, label_decision


def _require_teacher_config(tcfg: object) -> None:
    """Fail in the parent, at once and by name, if the teacher config is the wrong object.

    A TrainConfig passed here does not fail until a worker process reads tcfg.horizon, an
    entire DAgger round later, surfacing as an AttributeError inside concurrent.futures.
    """
    if not isinstance(tcfg, TeacherConfig):
        raise TypeError(f"teacher config must be a TeacherConfig, got {type(tcfg).__name__}")


_F32 = npt.NDArray[np.float32]
# per-trace rollout output: (inputs, teacher rungs, per-rung stall, predictor targets, safe masks, seed)
_Rollout = tuple[list[_F32], list[int], list[_F32], list[_F32], list[_F32], float]


@dataclass(frozen=True)
class _Job:
    trace: Trace
    state_dict: dict[str, Any]
    model_cfg: ModelConfig
    n_features: int
    n_rungs: int
    ladder: LadderConfig
    policy: PolicyConfig
    feat: FeatureConfig
    tcfg: TeacherConfig
    predictor_dims: int


def _rollout(job: _Job) -> _Rollout:
    """Run the learner on one training trace and label every visited state with the teacher."""
    import torch

    from abr.model.network import ABRNetwork
    from abr.policy.neural import NeuralPolicy

    torch.set_num_threads(1)
    net = ABRNetwork(job.model_cfg, job.n_features, job.n_rungs)
    net.load_state_dict(job.state_dict)
    learner = NeuralPolicy(net, job.ladder, job.policy, name="learner")
    learner.reset()
    t = job.trace
    ps = PlayerState(lcb=ConformalLCB(job.policy.step_delta))
    fx = FeatureExtractor(job.feat)
    xs: list[_F32] = []
    yr: list[int] = []
    ys: list[_F32] = []
    yp: list[_F32] = []
    ms: list[_F32] = []
    for _ in range(n_segments_for(t, job.ladder)):
        label = label_decision(ps, t, job.ladder, job.policy, job.tcfg)
        idx = _index(t, ps.t_s)
        state = build_state(ps, t.samples[idx], job.feat.window, fx.window_tensor())
        act = learner.decide(state)
        if fx.ready or job.policy.cold_start_model:
            xs.append(fx.window_tensor())
            yr.append(label.teacher_rung)
            ys.append(np.asarray(label.per_rung_stall, dtype=np.float32))
            yp.append(_predictor_target(label, job.ladder.buffer_cap_s, job.predictor_dims))
            m = np.zeros(job.ladder.n_rungs, dtype=np.float32)
            for r in label.safe_set:
                m[r] = 1.0
            ms.append(m)
        step = player_step(ps, t, job.ladder, act)
        fx.update(_emit_rawtick(ps, step.sample, step.measured_tp_kbps, step.bitrate_kbps,
                                step.download_time_s, job.ladder, act))
    return xs, yr, ys, yp, ms, float(t.seed)


def collect_on_policy(traces: list[Trace], state_dict: dict[str, Any], model_cfg: ModelConfig, n_features: int,
                      n_rungs: int, ladder: LadderConfig, policy: PolicyConfig,
                      feat: FeatureConfig, tcfg: TeacherConfig | None = None,
                      predictor_dims: int = 9, workers: int | None = None) -> Dataset:
    """One DAgger round of data: the learner's own states, labelled by the teacher."""
    tcfg = tcfg or TeacherConfig()
    _require_teacher_config(tcfg)
    workers = workers or max(1, (os.cpu_count() or 2) - 1)
    sd = {k: v.detach().cpu() for k, v in state_dict.items()}
    jobs = [_Job(t, sd, model_cfg, n_features, n_rungs, ladder, policy, feat, tcfg,
                 predictor_dims) for t in traces]
    xs: list[_F32] = []
    yr: list[int] = []
    ys: list[_F32] = []
    yp: list[_F32] = []
    ms: list[_F32] = []
    seeds: list[float] = []
    with ProcessPoolExecutor(max_workers=workers) as ex:
        for bx, br, bs, bp, bm, seed in ex.map(_rollout, jobs, chunksize=4):
            xs += bx
            yr += br
            ys += bs
            yp += bp
            ms += bm
            seeds += [seed] * len(bx)
    return Dataset(
        x=np.stack(xs).astype(np.float32), y_rung=np.asarray(yr, dtype=np.int64),
        y_stall=np.stack(ys).astype(np.float32), y_pred=np.stack(yp).astype(np.float32),
        safe_mask=np.stack(ms).astype(np.float32), seeds=np.asarray(seeds, dtype=np.float32))


def _bc_job(
    args: tuple[Trace, LadderConfig, PolicyConfig, FeatureConfig, TeacherConfig, tuple[str, ...], int],
) -> _Rollout:
    """Behaviour-cloning rollouts of one trace under a given teacher (worker side)."""
    trace, ladder, policy, feat, tcfg, behaviors, predictor_dims = args
    from abr.training.dataset import _rollout_trace

    xs: list[_F32] = []
    yr: list[int] = []
    ys: list[_F32] = []
    yp: list[_F32] = []
    ms: list[_F32] = []
    for b in behaviors:
        bx, br, bs, bp, bm = _rollout_trace(trace, ladder, policy, feat, tcfg, b, predictor_dims)
        xs += bx
        yr += br
        ys += bs
        yp += bp
        ms += bm
    return xs, yr, ys, yp, ms, float(trace.seed)


def build_dataset_parallel(traces: list[Trace], ladder: LadderConfig, policy: PolicyConfig,
                           feat: FeatureConfig, tcfg: TeacherConfig,
                           behaviors: tuple[str, ...] = ("teacher", "greedy"),
                           predictor_dims: int = 9, workers: int | None = None) -> Dataset:
    """build_dataset, across processes and under an explicit teacher.

    Identical labels to the serial builder for the same teacher; it exists because a longer
    teacher horizon multiplies the labelling cost and the serial build already took six
    minutes at five segments.
    """
    _require_teacher_config(tcfg)
    workers = workers or max(1, (os.cpu_count() or 2) - 1)
    jobs = [(t, ladder, policy, feat, tcfg, behaviors, predictor_dims) for t in traces]
    xs: list[_F32] = []
    yr: list[int] = []
    ys: list[_F32] = []
    yp: list[_F32] = []
    ms: list[_F32] = []
    seeds: list[float] = []
    with ProcessPoolExecutor(max_workers=workers) as ex:
        for bx, br, bs, bp, bm, seed in ex.map(_bc_job, jobs, chunksize=4):
            xs += bx
            yr += br
            ys += bs
            yp += bp
            ms += bm
            seeds += [seed] * len(bx)
    return Dataset(
        x=np.stack(xs).astype(np.float32), y_rung=np.asarray(yr, dtype=np.int64),
        y_stall=np.stack(ys).astype(np.float32), y_pred=np.stack(yp).astype(np.float32),
        safe_mask=np.stack(ms).astype(np.float32), seeds=np.asarray(seeds, dtype=np.float32))
