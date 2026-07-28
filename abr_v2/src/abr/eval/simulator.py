"""Chunk-level ABR simulator: run any Policy on any Trace, produce a scorable Session.

A faithful, tick-accurate download model (bytes are delivered against the trace's per-second bandwidth,
not a single averaged rate), the standard convention that the first segment is startup latency rather than
a rebuffer, and a buffer capped at the ladder cap. Every controller in the roster runs on identical
episodes through this one simulator, which removes the audit's three-disjoint-substrates finding: there is
a single decision surface. The simulator owns the causal feature window and the conformal LCB, and hands
the policy a fully-populated :class:`State`.
"""

from __future__ import annotations

from dataclasses import dataclass

from abr.config import FeatureConfig, LadderConfig, PolicyConfig
from abr.data.traces import Trace
from abr.eval.metrics import Session
from abr.features.pipeline import FeatureExtractor
from abr.features.schema import RawTick
from abr.policy.base import Policy, State
from abr.policy.lcb import ConformalLCB

_MAX_DOWNLOAD_S = 600.0  # hard cap so a pathological trace cannot spin forever


@dataclass(frozen=True)
class SimConfig:
    """Simulator physics not owned by the ladder (feature and LCB config live here for one call site)."""

    feature: FeatureConfig = FeatureConfig()
    policy: PolicyConfig = PolicyConfig()


def _download_time_s(trace: Trace, t_start_s: float, size_kbit: float, rtt_s: float) -> float:
    """Wall time to deliver ``size_kbit`` starting at ``t_start_s``, consuming per-second trace bandwidth."""
    remaining = size_kbit
    t = t_start_s + rtt_s
    while remaining > 1e-9:
        bw = trace.bandwidth_at(t)  # kbps == kbit/s
        if bw <= 1e-9:
            t += trace.tick_s
            if t - t_start_s > _MAX_DOWNLOAD_S:
                break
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
            break
    return t - t_start_s


def simulate(
    policy: Policy,
    trace: Trace,
    ladder: LadderConfig,
    cfg: SimConfig | None = None,
) -> Session:
    """Run ``policy`` on ``trace`` and return the resulting :class:`Session` (chosen rungs + rebuffers).

    The policy sees only causal state (buffer, measured-throughput history, RTT, the conformal LCB, and the
    normalized feature window). The first segment counts as startup latency, not a rebuffer, per the
    standard convention. Playback continues until the trace is exhausted.
    """
    cfg = cfg or SimConfig()
    seg_s = ladder.segment_duration_s
    extractor = FeatureExtractor(cfg.feature)
    lcb_est = ConformalLCB(cfg.policy.delta)
    policy.reset()
    extractor.reset()
    lcb_est.reset()

    rungs: list[int] = []
    rebuffers: list[float] = []
    buffer_s = 0.0
    last_rung = 0
    t_s = 0.0
    tp_history: list[float] = []
    cum_stall_events = 0.0
    cum_stall_s = 0.0
    cum_switches = 0.0
    time_since_switch = 0.0
    time_since_stall = 0.0
    playing = False  # startup phase: fill the buffer to the ladder threshold before playback begins

    n_segments = max(1, int(trace.duration_s / seg_s))
    for _seg_idx in range(n_segments):
        sample = trace.samples[min(len(trace.samples) - 1, int(t_s / trace.tick_s))]
        lcb_kbps = lcb_est.lcb()
        state = State(
            buffer_s=buffer_s,
            last_rung=last_rung,
            throughput_kbps=tp_history[-1] if tp_history else sample.bandwidth_kbps,
            throughput_history_kbps=tuple(tp_history[-cfg.feature.window:]),
            rtt_ms=sample.rtt_ms,
            lcb_kbps=lcb_kbps,
            features=extractor.window_tensor() if extractor.ready else None,
        )
        rung = policy.decide(state)
        rung = max(0, min(ladder.n_rungs - 1, rung))

        size_kbit = ladder.bitrates_kbps[rung] * seg_s
        dl_s = _download_time_s(trace, t_s, size_kbit, sample.rtt_ms / 1000.0)
        measured_tp = size_kbit / dl_s if dl_s > 1e-9 else sample.bandwidth_kbps
        t_s += dl_s

        # Startup: download back-to-back with no playback drain and no rebuffer until the buffer reaches
        # the ladder's startup threshold; only then does playback begin and downloads compete with drain.
        if not playing:
            rebuffer = 0.0
            buffer_s = min(ladder.buffer_cap_s, buffer_s + seg_s)
            if buffer_s >= ladder.startup_buffer_s:
                playing = True
        else:
            rebuffer = max(0.0, dl_s - buffer_s)
            buffer_s = min(ladder.buffer_cap_s, max(0.0, buffer_s - dl_s) + seg_s)

        switched = rung != last_rung
        cum_switches += 1.0 if switched else 0.0
        cum_stall_events += 1.0 if rebuffer > 1e-6 else 0.0
        cum_stall_s += rebuffer
        time_since_switch = 0.0 if switched else time_since_switch + dl_s
        time_since_stall = 0.0 if rebuffer > 1e-6 else time_since_stall + dl_s

        lcb_est.update(measured_tp)
        extractor.update(RawTick(
            throughput_kbps=measured_tp,
            buffer_s=buffer_s,
            rtt_ms=sample.rtt_ms,
            queue_delay_ms=sample.queue_delay_ms,
            jitter_ms=sample.jitter_ms,
            packet_loss=sample.packet_loss,
            cross_traffic=sample.cross_traffic,
            bitrate_kbps=float(ladder.bitrates_kbps[rung]),
            download_time_s=dl_s,
            stall_events=cum_stall_events,
            stall_duration_s=cum_stall_s,
            switch_count=cum_switches,
            time_since_switch_s=time_since_switch,
            time_since_stall_s=time_since_stall,
        ))
        tp_history.append(measured_tp)
        rungs.append(rung)
        rebuffers.append(rebuffer)
        last_rung = rung

    return Session(
        rungs=tuple(rungs),
        rebuffer_s=tuple(rebuffers),
        ladder=ladder,
        scenario=trace.name,
        seed=trace.seed,
    )
