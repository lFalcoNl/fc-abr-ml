"""Build the imitation dataset: causal feature windows paired with the offline teacher's labels.

For every training trace we roll the simulator forward under two behavior policies and label each visited
state with the teacher (training/teacher.py): the teacher's own trajectory (the good-play distribution) and
the certificate-greedy trajectory (the aggressive states the model must learn to pull back from). Recording
both broadens state coverage without a learned policy in the loop, which is the honest, deterministic
alternative to full DAgger for this problem. Only the disjoint train seeds are ever used here; val and eval
seeds cannot enter the dataset (enforced by the caller via Seeds).

Each sample is (window features, teacher rung, per-rung stall targets, predictor targets, safe mask). The
arrays are model-ready and saved as a single compressed .npz.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import numpy.typing as npt

from abr.config import FeatureConfig, LadderConfig, PolicyConfig
from abr.data.traces import Trace, TraceSample, _stable_name_hash
from abr.eval.simulator import PlayerState, n_segments_for, next_segment_size, player_step
from abr.features.pipeline import FeatureExtractor
from abr.features.schema import N_FEATURES, RawTick
from abr.policy.lcb import ConformalLCB
from abr.training.teacher import TeacherConfig, TeacherLabel, label_decision

F32 = npt.NDArray[np.float32]
I64 = npt.NDArray[np.int64]

# predictor-target normalization scales: [tp_kbps, buffer_s, rtt_ms, pressure, q10, q20, q30]
# (drop/recover are already 0/1). Dim 0 regresses the NEXT segment's throughput (MSE); dims 4..6 are
# pinball-trained at tau = 0.1/0.2/0.3 on the HORIZON MINIMUM, because that is the quantity the
# certificate's premise is about: it holds one rung for H segments and needs a lower bound on the
# worst of them, not on the next one.
_PRED_SCALES = np.array([10000.0, 15.0, 200.0, 1.0, 10000.0, 10000.0, 10000.0], dtype=np.float32)


@dataclass(frozen=True)
class Dataset:
    """Model-ready imitation dataset."""

    x: F32              # (N, window, n_features) causal inputs
    y_rung: I64         # (N,) teacher rung (class label)
    y_stall: F32        # (N, n_rungs) per-rung stall indicator
    y_pred: F32         # (N, predictor_dims) predictor targets
    safe_mask: F32      # (N, n_rungs) 1.0 for certified-safe rungs, else 0.0
    seeds: F32          # (N,) originating seed (provenance / disjointness auditing)

    def __len__(self) -> int:
        return int(self.x.shape[0])

    def save(self, path: str | Path) -> None:
        """Persist as a single compressed .npz."""
        np.savez_compressed(
            path, x=self.x, y_rung=self.y_rung, y_stall=self.y_stall,
            y_pred=self.y_pred, safe_mask=self.safe_mask, seeds=self.seeds,
        )

    @staticmethod
    def load(path: str | Path) -> Dataset:
        """Load a dataset saved by :meth:`save`."""
        d = np.load(path)
        return Dataset(d["x"], d["y_rung"], d["y_stall"], d["y_pred"], d["safe_mask"], d["seeds"])

    @staticmethod
    def concat(parts: list[Dataset]) -> Dataset:
        """Concatenate datasets built independently (e.g. per-trace in parallel workers)."""
        parts = [p for p in parts if len(p) > 0]
        if not parts:
            raise ValueError("no non-empty dataset parts to concatenate")
        return Dataset(
            x=np.concatenate([p.x for p in parts]),
            y_rung=np.concatenate([p.y_rung for p in parts]),
            y_stall=np.concatenate([p.y_stall for p in parts]),
            y_pred=np.concatenate([p.y_pred for p in parts]),
            safe_mask=np.concatenate([p.safe_mask for p in parts]),
            seeds=np.concatenate([p.seeds for p in parts]),
        )


def _predictor_target(label: TeacherLabel, cap_s: float, predictor_dims: int) -> F32:
    pressure = max(0.0, 1.0 - label.next_buffer_s / cap_s)
    hmin = label.horizon_min_tp_kbps
    reg = np.array([label.next_tp_kbps, label.next_buffer_s, label.next_rtt_ms, pressure,
                    hmin, hmin, hmin], dtype=np.float32)
    reg = reg / _PRED_SCALES
    full = np.concatenate([reg, np.array([label.drop_soon, label.recover_soon], dtype=np.float32)])
    if predictor_dims >= full.shape[0]:
        out = np.zeros(predictor_dims, dtype=np.float32)
        out[: full.shape[0]] = full
        return out
    return full[:predictor_dims].astype(np.float32)


def _emit_rawtick(ps: PlayerState, sample: TraceSample, measured_tp: float, bitrate: float,
                  dl_s: float, ladder: LadderConfig | None = None,
                  rung: int = 0) -> RawTick:
    nsize, nratio = (next_segment_size(ps, ladder, rung) if ladder is not None
                     else (0.0, 1.0))
    return RawTick(
        next_size_kbit=nsize, next_size_ratio=nratio,
        throughput_kbps=measured_tp, buffer_s=ps.buffer_s, rtt_ms=sample.rtt_ms,
        queue_delay_ms=sample.queue_delay_ms, jitter_ms=sample.jitter_ms,
        packet_loss=sample.packet_loss, cross_traffic=sample.cross_traffic,
        bitrate_kbps=bitrate, download_time_s=dl_s, stall_events=ps.cum_stall_events,
        stall_duration_s=ps.cum_stall_s, switch_count=ps.cum_switches,
        time_since_switch_s=ps.time_since_switch_s, time_since_stall_s=ps.time_since_stall_s,
    )


def _rollout_trace(
    trace: Trace, ladder: LadderConfig, policy: PolicyConfig, feat: FeatureConfig, tcfg: TeacherConfig,
    behavior: str, predictor_dims: int,
) -> tuple[list[F32], list[int], list[F32], list[F32], list[F32]]:
    """One behavior rollout; label every visited state with the teacher. ``behavior`` in {teacher, greedy}."""
    extractor = FeatureExtractor(feat)
    ps = PlayerState(lcb=ConformalLCB(policy.step_delta))
    noise_rng = random.Random(_stable_name_hash(f"{trace.name}|{trace.seed}|noisy"))
    xs: list[F32] = []
    y_rung: list[int] = []
    y_stall: list[F32] = []
    y_pred: list[F32] = []
    masks: list[F32] = []
    for _ in range(n_segments_for(trace, ladder)):
        label = label_decision(ps, trace, ladder, policy, tcfg)
        if extractor.ready or getattr(policy, "cold_start_model", False):
            xs.append(extractor.window_tensor())
            y_rung.append(label.teacher_rung)
            y_stall.append(np.asarray(label.per_rung_stall, dtype=np.float32))
            y_pred.append(_predictor_target(label, ladder.buffer_cap_s, predictor_dims))
            mask = np.zeros(ladder.n_rungs, dtype=np.float32)
            for r in label.safe_set:
                mask[r] = 1.0
            masks.append(mask)
        if behavior == "teacher":
            act = label.teacher_rung
        elif behavior == "noisy":
            # exploration rollout for state coverage: mostly teacher, sometimes a random safe rung
            act = label.teacher_rung if noise_rng.random() < 0.7 else noise_rng.choice(label.safe_set)
        else:  # "greedy"
            act = max(label.safe_set)
        step = player_step(ps, trace, ladder, act)
        extractor.update(_emit_rawtick(ps, step.sample, step.measured_tp_kbps, step.bitrate_kbps,
                                       step.download_time_s, ladder, act))
    return xs, y_rung, y_stall, y_pred, masks


def build_dataset(
    traces: list[Trace],
    ladder: LadderConfig | None = None,
    policy: PolicyConfig | None = None,
    feat: FeatureConfig | None = None,
    tcfg: TeacherConfig | None = None,
    predictor_dims: int = 9,
    behaviors: tuple[str, ...] = ("teacher", "greedy"),
) -> Dataset:
    """Build the imitation dataset from training traces (both behavior distributions)."""
    ladder = ladder or LadderConfig()
    policy = policy or PolicyConfig()
    feat = feat or FeatureConfig()
    tcfg = tcfg or TeacherConfig()
    xs: list[F32] = []
    y_rung: list[int] = []
    y_stall: list[F32] = []
    y_pred: list[F32] = []
    masks: list[F32] = []
    seeds: list[float] = []
    for trace in traces:
        for behavior in behaviors:
            bx, br, bs, bp, bm = _rollout_trace(trace, ladder, policy, feat, tcfg, behavior, predictor_dims)
            xs.extend(bx)
            y_rung.extend(br)
            y_stall.extend(bs)
            y_pred.extend(bp)
            masks.extend(bm)
            seeds.extend([float(trace.seed)] * len(bx))
    if not xs:
        empty = np.zeros((0, feat.window, N_FEATURES), dtype=np.float32)
        return Dataset(empty, np.zeros(0, np.int64), np.zeros((0, ladder.n_rungs), np.float32),
                       np.zeros((0, predictor_dims), np.float32),
                       np.zeros((0, ladder.n_rungs), np.float32), np.zeros(0, np.float32))
    return Dataset(
        x=np.stack(xs).astype(np.float32),
        y_rung=np.asarray(y_rung, dtype=np.int64),
        y_stall=np.stack(y_stall).astype(np.float32),
        y_pred=np.stack(y_pred).astype(np.float32),
        safe_mask=np.stack(masks).astype(np.float32),
        seeds=np.asarray(seeds, dtype=np.float32),
    )
