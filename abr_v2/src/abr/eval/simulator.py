"""Chunk-level ABR simulator: run any Policy on any Trace, produce a scorable Session.

A faithful, tick-accurate download model (bytes are delivered against the trace's per-second bandwidth,
not a single averaged rate), the standard convention of a startup-buffering phase before playback, and a
buffer capped at the ladder cap. Every controller in the roster runs on identical episodes through this one
simulator, which removes the audit's three-disjoint-substrates finding: there is a single decision surface.

The physics live in a small, cloneable :class:`PlayerState` plus one :func:`player_step` transition, so the
harness rollout and the offline teacher's lookahead share the exact same channel and buffer math (no
train/eval simulator skew). :func:`simulate` owns the causal feature window and hands the policy a
fully-populated :class:`State`.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field, replace

from abr.config import REAL_TIME_PLAYBACK, VIDEO_MARGIN_S, FeatureConfig, LadderConfig, PolicyConfig
from abr.data.traces import Trace, TraceSample
from abr.eval.metrics import Session
from abr.features.pipeline import FeatureExtractor
from abr.features.schema import RawTick
from abr.policy.base import F32Array, Policy, State
from abr.policy.lcb import ConformalLCB

_MAX_DOWNLOAD_S = 600.0  # hard cap so a pathological trace cannot spin forever


@dataclass(frozen=True)
class SimConfig:
    """Simulator physics not owned by the ladder (feature and LCB config live here for one call site)."""

    feature: FeatureConfig = FeatureConfig()
    policy: PolicyConfig = PolicyConfig()
    # "v3": the physics every result before PREREG4 was scored with (kept byte-identical for reproduction).
    # "v4" (PREREG4 section 3): the first segment is fetched at the lowest rung without consulting the policy,
    # the policy sees the RTT of the last completed download, and State carries the observed size and
    # download-time history plus the real sizes of the next segments at every rung.
    physics: str = "v3"
    # player abandonment rule A1 (PREREG4 section 3.6, abr.eval.abandon), identical for every controller; v4 only
    abandon: bool = False

    def __post_init__(self) -> None:
        if self.physics not in PHYSICS:
            raise ValueError(f"physics must be one of {PHYSICS}, got {self.physics!r}")
        if self.abandon and self.physics != "v4":
            raise ValueError("abandonment rule A1 is defined for physics v4 only")


PHYSICS = ("v3", "v4")
SIZES_AHEAD = 8     # segments of real sizes handed to policies under v4


@dataclass
class PlayerState:
    """The full mutable player state; cloneable so an offline lookahead can branch from any decision point."""

    buffer_s: float = 0.0
    t_s: float = 0.0
    last_rung: int = 0
    segment_index: int = 0      # which encoded segment comes next (real VBR sizes)
    playing: bool = False
    cum_stall_events: float = 0.0
    cum_stall_s: float = 0.0
    cum_switches: float = 0.0
    time_since_switch_s: float = 0.0
    time_since_stall_s: float = 0.0
    tp_history: list[float] = field(default_factory=list)
    lcb: ConformalLCB = field(default_factory=lambda: ConformalLCB(PolicyConfig().delta))
    size_history: list[float] = field(default_factory=list)     # kbit of each downloaded segment
    dl_history: list[float] = field(default_factory=list)       # download time of each segment, s
    last_rtt_ms: float = -1.0                                   # RTT charged on the last download (< 0: none yet)
    capped_downloads: int = 0
    abandons: int = 0

    def clone(self) -> PlayerState:
        """Independent deep copy (lists + LCB estimator) for branch-and-score lookaheads."""
        return replace(self, tp_history=list(self.tp_history), lcb=self.lcb.clone(),
                       size_history=list(self.size_history), dl_history=list(self.dl_history))


@dataclass(frozen=True)
class StepResult:
    """What one downloaded segment produced (for feature building and scoring)."""

    rebuffer_s: float
    measured_tp_kbps: float
    sample: TraceSample
    bitrate_kbps: float
    download_time_s: float
    rung: int = -1               # the rung delivered (differs from the requested one after an abandonment)
    abandoned: bool = False


def _download_time_s(trace: Trace, t_start_s: float, size_kbit: float, rtt_s: float) -> float:
    """Wall time to deliver ``size_kbit`` starting at ``t_start_s``, consuming per-second trace bandwidth."""
    return _download(trace, t_start_s, size_kbit, rtt_s)[0]


def _download(trace: Trace, t_start_s: float, size_kbit: float, rtt_s: float) -> tuple[float, bool]:
    """(wall time to deliver ``size_kbit`` from ``t_start_s``, whether the _MAX_DOWNLOAD_S cap ended it)."""
    remaining = size_kbit
    t = t_start_s + rtt_s
    while remaining > 1e-9:
        bw = _bandwidth(trace, t)  # kbps == kbit/s
        if bw <= 1e-9:
            t += trace.tick_s
            if t - t_start_s > _MAX_DOWNLOAD_S:
                return t - t_start_s, True
            continue
        tick_end = (int(t / trace.tick_s) + 1) * trace.tick_s
        dt_avail = max(1e-6, tick_end - t)
        delivered = bw * dt_avail
        if delivered >= remaining:
            t += remaining / bw
            remaining = 0.0
        else:
            remaining -= delivered
            t = tick_end
        if t - t_start_s > _MAX_DOWNLOAD_S:
            return t - t_start_s, True
    return t - t_start_s, False


def _index(trace: Trace, t_s: float) -> int:
    """Trace sample at wall time ``t_s``.

    Clamped to the last sample (legacy), or, under real-time playback, continuing from the
    start once the recording is exhausted.
    """
    i = max(0, int(t_s / trace.tick_s))
    n = len(trace.samples)
    return i % n if REAL_TIME_PLAYBACK else min(n - 1, i)


def _bandwidth(trace: Trace, t_s: float) -> float:
    return trace.samples[_index(trace, t_s)].bandwidth_kbps


def _sample_at(trace: Trace, t_s: float) -> TraceSample:
    return trace.samples[_index(trace, t_s)]


def player_step(ps: PlayerState, trace: Trace, ladder: LadderConfig, rung: int, abandon: bool = False) -> StepResult:
    """Apply one segment download at ``rung`` to ``ps`` in place; return the step's rebuffer and goodput.

    Physics (shared by the harness and the teacher): tick-accurate download, a startup-buffering phase that
    fills the buffer to the ladder threshold before playback, then playback where a download of ``dl``
    seconds drains ``dl`` seconds of buffer and rebuffers on underflow.
    """
    seg_s = ladder.segment_duration_s
    wait_s = 0.0
    if REAL_TIME_PLAYBACK and ps.playing and ps.buffer_s + seg_s > ladder.buffer_cap_s:
        # a full buffer: the player idles (playback continues, the buffer drains in real time)
        # until the next segment fits, exactly as Pensieve's released environment sleeps
        wait_s = ps.buffer_s + seg_s - ladder.buffer_cap_s
        ps.t_s += wait_s
        ps.buffer_s -= wait_s
        ps.time_since_switch_s += wait_s
        ps.time_since_stall_s += wait_s
    sample = _sample_at(trace, ps.t_s)
    if ladder.real_sizes and rung < len(ladder.real_sizes) and ladder.real_sizes[rung]:
        row = ladder.real_sizes[rung]
        size_kbit = row[ps.segment_index % len(row)]
    else:
        size_kbit = ladder.bitrates_kbps[rung] * seg_s
    abandoned = False
    if abandon:
        # rule A1: the player may give up the request and refetch lower; dl_s is the whole fetch (wasted time
        # included), the goodput is the delivered transfer's
        from abr.eval.abandon import fetch_a1
        row_sizes = [sizes_ahead(ps, ladder, 1)[0][r] for r in range(ladder.n_rungs)]
        f = fetch_a1(trace, ps.t_s, rung, row_sizes, sample.rtt_ms / 1000.0, seg_s, ps.buffer_s, ps.playing,
                     REAL_TIME_PLAYBACK)
        rung, abandoned, capped, dl_s = f.rung, f.abandoned, f.capped, f.time_s
        size_kbit = row_sizes[rung]
        measured_tp = size_kbit / f.final_dl_s if f.final_dl_s > 1e-9 else sample.bandwidth_kbps
        ps.abandons += int(abandoned)
    else:
        dl_s, capped = _download(trace, ps.t_s, size_kbit, sample.rtt_ms / 1000.0)
        measured_tp = size_kbit / dl_s if dl_s > 1e-9 else sample.bandwidth_kbps
    ps.capped_downloads += int(capped)
    ps.last_rtt_ms = sample.rtt_ms
    ps.size_history.append(size_kbit)
    ps.dl_history.append(dl_s)
    ps.t_s += dl_s

    if not ps.playing:
        rebuffer = 0.0
        ps.buffer_s = min(ladder.buffer_cap_s, ps.buffer_s + seg_s)
        if ps.buffer_s >= ladder.startup_buffer_s:
            ps.playing = True
    else:
        rebuffer = max(0.0, dl_s - ps.buffer_s)
        ps.buffer_s = min(ladder.buffer_cap_s, max(0.0, ps.buffer_s - dl_s) + seg_s)

    switched = rung != ps.last_rung
    ps.cum_switches += 1.0 if switched else 0.0
    ps.cum_stall_events += 1.0 if rebuffer > 1e-6 else 0.0
    ps.cum_stall_s += rebuffer
    ps.time_since_switch_s = 0.0 if switched else ps.time_since_switch_s + dl_s
    ps.time_since_stall_s = 0.0 if rebuffer > 1e-6 else ps.time_since_stall_s + dl_s
    ps.lcb.update(measured_tp)
    ps.tp_history.append(measured_tp)
    ps.last_rung = rung
    ps.segment_index += 1
    return StepResult(rebuffer, measured_tp, sample, float(ladder.bitrates_kbps[rung]), dl_s, rung, abandoned)


def next_segment_size(ps: PlayerState, ladder: LadderConfig, rung: int) -> tuple[float, float]:
    """Size in kbit of the segment the player will fetch next at ``rung``, and its nominal ratio.

    Under the nominal model both are the constant bitrate * duration and a ratio of 1,
    which carries no information; with the encode manifest loaded they are the real size
    and how much heavier it is than nominal. Download time is size over throughput, and
    the model previously saw only the throughput half.
    """
    nominal = ladder.bitrates_kbps[rung] * ladder.segment_duration_s
    if ladder.real_sizes and rung < len(ladder.real_sizes) and ladder.real_sizes[rung]:
        row = ladder.real_sizes[rung]
        size = row[ps.segment_index % len(row)]
        return size, (size / nominal if nominal > 0 else 1.0)
    return nominal, 1.0


def sizes_ahead(ps: PlayerState, ladder: LadderConfig, k: int = SIZES_AHEAD) -> tuple[tuple[float, ...], ...]:
    """Real sizes (kbit) of the next ``k`` segments at every rung (nominal where no manifest is loaded)."""
    out = []
    for j in range(k):
        row = []
        for r in range(ladder.n_rungs):
            if ladder.real_sizes and r < len(ladder.real_sizes) and ladder.real_sizes[r]:
                sz = ladder.real_sizes[r]
                row.append(float(sz[(ps.segment_index + j) % len(sz)]))
            else:
                row.append(float(ladder.bitrates_kbps[r] * ladder.segment_duration_s))
        out.append(tuple(row))
    return tuple(out)


def build_state(ps: PlayerState, sample: TraceSample, window: int, features: F32Array | None,
                physics: str = "v3", ladder: LadderConfig | None = None) -> State:
    """Assemble the causal :class:`State` a policy decides on, from the current player state.

    Under physics v4 the state holds only measured quantities: the last measured goodput (a v4 policy is never
    consulted before the first download), the last completed download's RTT, the observed size and
    download-time history, and the manifest's next segment sizes.
    """
    if physics == "v4":
        if not ps.tp_history or ladder is None:
            raise ValueError("physics v4: a policy is consulted only after the first download, with the ladder")
        return State(
            buffer_s=ps.buffer_s,
            last_rung=ps.last_rung,
            throughput_kbps=ps.tp_history[-1],
            throughput_history_kbps=tuple(ps.tp_history[-window:]),
            rtt_ms=ps.last_rtt_ms,
            lcb_kbps=ps.lcb.lcb(),
            features=features,
            playing=ps.playing,
            size_history_kbit=tuple(ps.size_history[-window:]),
            download_history_s=tuple(ps.dl_history[-window:]),
            sizes_ahead_kbit=sizes_ahead(ps, ladder),
        )
    return State(
        buffer_s=ps.buffer_s,
        last_rung=ps.last_rung,
        throughput_kbps=ps.tp_history[-1] if ps.tp_history else sample.bandwidth_kbps,
        throughput_history_kbps=tuple(ps.tp_history[-window:]),
        rtt_ms=sample.rtt_ms,
        lcb_kbps=ps.lcb.lcb(),
        features=features,
        playing=ps.playing,
    )


def n_segments_for(trace: Trace, ladder: LadderConfig) -> int:
    """Number of segments played over the trace duration."""
    video_s = trace.duration_s - (VIDEO_MARGIN_S if REAL_TIME_PLAYBACK else 0.0)
    return max(1, int(max(video_s, ladder.segment_duration_s) / ladder.segment_duration_s))


def simulate(
    policy: Policy,
    trace: Trace,
    ladder: LadderConfig,
    cfg: SimConfig | None = None,
) -> Session:
    """Run ``policy`` on ``trace`` and return the resulting :class:`Session` (chosen rungs + rebuffers).

    The policy sees only causal state (buffer, measured-throughput history, RTT, the conformal LCB, and the
    normalized feature window). Playback begins once the startup buffer fills and continues until the trace
    is exhausted.
    """
    cfg = cfg or SimConfig()
    extractor = FeatureExtractor(cfg.feature)
    ps = PlayerState(lcb=ConformalLCB(cfg.policy.step_delta))
    policy.reset()
    extractor.reset()

    rungs: list[int] = []
    rebuffers: list[float] = []
    buffers: list[float] = []
    downloads: list[float] = []
    decide_times: list[float] = []
    startup_s = 0.0
    for k in range(n_segments_for(trace, ladder)):
        sample = _sample_at(trace, ps.t_s)
        # the all-zero window is the honest cold-start input; whether the model is consulted
        # on it is the policy's decision (PolicyConfig.cold_start_model)
        feats = extractor.window_tensor()
        t0 = time.perf_counter()
        if cfg.physics == "v4" and k == 0:
            rung = 0                    # no measurement yet: the lowest rung, the policy is not consulted
        else:
            rung = policy.decide(build_state(ps, sample, cfg.feature.window, feats, cfg.physics, ladder))
        decide_times.append(time.perf_counter() - t0)
        buffers.append(ps.buffer_s)
        rung = max(0, min(ladder.n_rungs - 1, rung))
        was_playing = ps.playing
        step = player_step(ps, trace, ladder, rung, cfg.abandon)
        rung = step.rung
        if not was_playing:
            startup_s += step.download_time_s
        nsize, nratio = next_segment_size(ps, ladder, rung)
        extractor.update(RawTick(
            next_size_kbit=nsize,
            next_size_ratio=nratio,
            throughput_kbps=step.measured_tp_kbps,
            buffer_s=ps.buffer_s,
            rtt_ms=step.sample.rtt_ms,
            queue_delay_ms=step.sample.queue_delay_ms,
            jitter_ms=step.sample.jitter_ms,
            packet_loss=step.sample.packet_loss,
            cross_traffic=step.sample.cross_traffic,
            bitrate_kbps=step.bitrate_kbps,
            download_time_s=step.download_time_s,
            stall_events=ps.cum_stall_events,
            stall_duration_s=ps.cum_stall_s,
            switch_count=ps.cum_switches,
            time_since_switch_s=ps.time_since_switch_s,
            time_since_stall_s=ps.time_since_stall_s,
        ))
        rungs.append(rung)
        rebuffers.append(step.rebuffer_s)
        downloads.append(step.download_time_s)

    return Session(
        rungs=tuple(rungs),
        rebuffer_s=tuple(rebuffers),
        ladder=ladder,
        scenario=trace.name,
        seed=trace.seed,
        startup_s=startup_s,
        buffer_before_s=tuple(buffers),
        download_s=tuple(downloads),
        decide_s=tuple(decide_times),
        wrapped_s=max(0.0, ps.t_s - trace.duration_s) if REAL_TIME_PLAYBACK else 0.0,
        capped_downloads=ps.capped_downloads,
        abandons=ps.abandons,
    )
