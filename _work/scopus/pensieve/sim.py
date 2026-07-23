"""
Chunk-level ABR simulator for training a genuine Pensieve A3C/A2C agent.

Fidelity contract
-----------------
The environment reproduces Pensieve's published simulator (Mao, Netravali,
Alizadeh, SIGCOMM 2017, sim/env.py) in its *dynamics*:

    download_time = rtt + integral over the trace of (chunk_bits / bandwidth(t))
    rebuffer      = max(0, download_time - buffer)
    buffer        = max(0, buffer - download_time) + segment_duration
    if buffer > BUFFER_THRESH: sleep (in DRAIN_BUFFER_SLEEP_TIME steps) until under

...while the *inputs* are this project's own artefacts so that the agent is
trained on-distribution with the browser runner it will later be deployed in:

  * throughput series  = the 10 project network profiles at TRAINING seeds
                         {7, 42, 123, 999}, run through the exact effective
                         goodput mapping the project's DeterministicLoader
                         applies (frontend/public/js/network/deterministicLoader.js,
                         normalizeTraceSample()).  The queue/jitter/loss/cross
                         traffic factors shape the CHANNEL; they are never shown
                         to the agent, so Pensieve's information tier is intact.
  * chunk sizes        = real byte sizes of the encoded HLS segments in
                         backend/hls/v0..v7 (8 rungs, 60 segments each), the same
                         bytes the runner serves.
  * segment duration   = 4.004 s (repo EXTINF)
  * buffer cap         = 15 s (repo PLAYBACK_LIMITS.maxForwardBufferS)

Deviations from Mao et al. are listed in REPORT.md; the two structural ones are
the 8-rung ladder (Pensieve ships 6) and the 15 s buffer cap (Pensieve uses 60 s).

Seed discipline
---------------
This module refuses to load a trace whose filename carries one of the eight
EVALUATION seeds.  Training on them would be leakage.
"""

from __future__ import annotations

import json
import os
import glob
from dataclasses import dataclass, field
from typing import List, Sequence

import numpy as np

# --------------------------------------------------------------------------- #
# Constants (all sourced from the repo, not from Pensieve's defaults)
# --------------------------------------------------------------------------- #

VIDEO_BIT_RATE_KBPS = [200, 400, 800, 1500, 3000, 6000, 10000, 16000]
A_DIM = len(VIDEO_BIT_RATE_KBPS)

SEGMENT_DURATION_S = 4.004          # backend/hls/*/index.m3u8 EXTINF
BUFFER_THRESH_S = 15.0              # PLAYBACK_LIMITS.maxForwardBufferS
DRAIN_BUFFER_SLEEP_S = 0.5          # Pensieve DRAIN_BUFFER_SLEEP_TIME = 500 ms
TOTAL_VIDEO_CHUNKS = 30             # 30 x 4.004 s ~= the 120 s eval window
CHUNK_TIL_VIDEO_END_CAP = float(TOTAL_VIDEO_CHUNKS)

S_INFO = 6
S_LEN = 8

# Pensieve's linear QoE (paper eq. 5), the metric this project scores with.
MU_REBUF = float(__import__('os').environ.get('MU_REBUF', '4.3'))
SMOOTH_PENALTY = 1.0

BUFFER_NORM_FACTOR = 10.0
M_IN_K = 1000.0

TRAIN_SEEDS = (7, 42, 123, 999)
FORBIDDEN_EVAL_SEEDS = (8, 29, 47, 61, 13, 37, 71, 91)

_HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_TRACE_ROOT = os.path.join(_HERE, "traces_train")
DEFAULT_VIDEO_SIZES = os.path.join(_HERE, "video_sizes.json")


# --------------------------------------------------------------------------- #
# Trace loading + the project's effective-goodput mapping
# --------------------------------------------------------------------------- #

def _effective_sample(sample: dict) -> tuple:
    """Port of DeterministicLoader.normalizeTraceSample() -> (eff_bw_kbps, eff_rtt_ms).

    Kept line-for-line equivalent to the JS so the simulator's channel is the
    same channel the browser runner delivers.
    """
    bandwidth = max(80.0, float(sample.get("bw", sample.get("bandwidth")) or 3000.0))
    latency = max(5.0, float(sample.get("latency", sample.get("rtt")) or 80.0))
    queue_delay = max(0.0, float(sample.get("queue_delay", sample.get("queueDelay")) or 0.0))
    jitter = max(0.0, float(sample.get("jitter") or 0.0))

    loss_raw = max(0.0, float(sample.get("packet_loss", sample.get("loss")) or 0.0))
    packet_loss = loss_raw / 100.0 if loss_raw > 1.0 else loss_raw

    cross_traffic = max(0.0, min(1.0, float(sample.get("cross_traffic") or 0.0)))

    queue_factor = 1.0 - min(0.62, queue_delay / 620.0)
    jitter_factor = 1.0 - min(0.34, jitter / 620.0)
    loss_factor = 1.0 - min(0.72, packet_loss * 8.0)
    cross_factor = 1.0 - min(0.38, cross_traffic * 0.36)

    effective_bw = max(
        min(320.0, bandwidth),
        bandwidth * queue_factor * jitter_factor * loss_factor * cross_factor,
    )
    effective_latency = latency + queue_delay + jitter * 0.45 + packet_loss * 1400.0
    return effective_bw, effective_latency


@dataclass
class Trace:
    name: str
    seed: int
    bw_kbps: np.ndarray      # effective goodput per 1 s sample
    rtt_ms: np.ndarray       # effective latency per 1 s sample
    raw_bw_kbps: np.ndarray  # untouched trace bandwidth, for reporting only
    t_s: np.ndarray = field(default=None)

    def __post_init__(self):
        if self.t_s is None:
            self.t_s = np.arange(len(self.bw_kbps), dtype=np.float64)


def load_traces(root: str = DEFAULT_TRACE_ROOT,
                allowed_seeds: Sequence[int] = TRAIN_SEEDS) -> List[Trace]:
    """Load every <profile>/<profile>_seed<N>.json under `root`.

    Hard-fails on any evaluation seed: that mistake would silently invalidate
    every number downstream, so it must be loud.
    """
    paths = sorted(glob.glob(os.path.join(root, "*", "*_seed*.json")))
    if not paths:
        raise FileNotFoundError(f"no traces under {root}")

    traces: List[Trace] = []
    for p in paths:
        seed = int(os.path.basename(p).rsplit("_seed", 1)[1].split(".")[0])
        if seed in FORBIDDEN_EVAL_SEEDS:
            raise RuntimeError(
                f"LEAKAGE GUARD: {p} carries evaluation seed {seed}. "
                f"Training may only touch seeds {allowed_seeds}."
            )
        if seed not in allowed_seeds:
            continue
        doc = json.load(open(p))
        rows = doc["data"]
        eff = [_effective_sample(r) for r in rows]
        traces.append(Trace(
            name=doc.get("type", os.path.basename(os.path.dirname(p))),
            seed=seed,
            bw_kbps=np.array([e[0] for e in eff], dtype=np.float64),
            rtt_ms=np.array([e[1] for e in eff], dtype=np.float64),
            raw_bw_kbps=np.array([float(r["bw"]) for r in rows], dtype=np.float64),
        ))
    if not traces:
        raise RuntimeError(f"no traces with seeds {allowed_seeds} under {root}")
    return traces


def load_video_sizes(path: str = DEFAULT_VIDEO_SIZES) -> np.ndarray:
    """(A_DIM, n_chunks) real encoded byte sizes from backend/hls/v0..v7."""
    raw = json.load(open(path))
    mat = np.array([raw[str(i)] for i in range(A_DIM)], dtype=np.float64)
    if mat.shape[0] != A_DIM:
        raise ValueError(f"expected {A_DIM} rungs, got {mat.shape[0]}")
    return mat


# --------------------------------------------------------------------------- #
# Environment
# --------------------------------------------------------------------------- #

class ChunkEnv:
    """Pensieve's segment-level environment over this project's traces."""

    def __init__(self,
                 traces: List[Trace],
                 video_sizes: np.ndarray,
                 total_chunks: int = TOTAL_VIDEO_CHUNKS,
                 random_start: bool = True,
                 seed: int = 0):
        self.traces = traces
        self.video_sizes = video_sizes
        self.total_chunks = total_chunks
        self.random_start = random_start
        self.rng = np.random.RandomState(seed)
        self.trace_idx = 0
        self.reset()

    # -- episode control ---------------------------------------------------- #

    def reset(self, trace_idx: int | None = None, start_ptr: int | None = None):
        if trace_idx is None:
            trace_idx = self.rng.randint(len(self.traces))
        self.trace_idx = trace_idx
        self.trace = self.traces[trace_idx]
        n = len(self.trace.bw_kbps)

        if start_ptr is None:
            # Pensieve picks a random position in the trace so the agent does not
            # memorise one phase alignment.  Deterministic eval passes 0.
            start_ptr = self.rng.randint(1, n) if self.random_start else 0
        self.ptr = int(start_ptr) % n
        self.frac_left_s = 1.0          # seconds left in the current 1 s sample

        self.buffer_s = 0.0
        self.chunk_idx = 0
        self.last_quality = 0
        return

    # -- core step ---------------------------------------------------------- #

    def _advance(self, seconds: float):
        """Move the trace read head forward by `seconds` of wall clock."""
        n = len(self.trace.bw_kbps)
        left = seconds
        while left > 0:
            if self.frac_left_s > left:
                self.frac_left_s -= left
                return
            left -= self.frac_left_s
            self.ptr = (self.ptr + 1) % n      # Pensieve loops the trace
            self.frac_left_s = 1.0

    def step(self, quality: int):
        """Download one chunk at `quality`.  Mirrors Pensieve get_video_chunk().

        Returns dict with delay (s), sleep (s), buffer (s), rebuf (s),
        chunk_size (bytes), next_chunk_sizes (bytes, A_DIM), end_of_video,
        chunks_remaining.
        """
        assert 0 <= quality < A_DIM
        n = len(self.trace.bw_kbps)
        size_bytes = self.video_sizes[quality, self.chunk_idx % self.video_sizes.shape[1]]
        remaining_bits = size_bytes * 8.0

        # Round-trip latency is paid once per chunk, exactly as the loader awaits
        # effectiveLatency before draining any bits.  The trace read head advances
        # through that wait too: the loader awaits wall clock and its replay
        # position is driven by wall clock, so a chunk that waits 1.4 s on a
        # lossy link starts draining against a LATER part of the trace.
        rtt_s = self.trace.rtt_ms[self.ptr] / 1000.0
        delay_s = rtt_s
        self._advance(rtt_s)

        # Integrate the trace forward until the chunk's bits are drained.
        while True:
            bw_bps = self.trace.bw_kbps[self.ptr] * 1000.0
            bits_this_sample = bw_bps * self.frac_left_s
            if bits_this_sample >= remaining_bits:
                used_s = remaining_bits / bw_bps
                delay_s += used_s
                self.frac_left_s -= used_s
                if self.frac_left_s <= 1e-9:
                    self.ptr = (self.ptr + 1) % n
                    self.frac_left_s = 1.0
                break
            remaining_bits -= bits_this_sample
            delay_s += self.frac_left_s
            self.ptr = (self.ptr + 1) % n     # Pensieve loops the trace
            self.frac_left_s = 1.0

        # Buffer dynamics.
        rebuf_s = max(0.0, delay_s - self.buffer_s)
        self.buffer_s = max(0.0, self.buffer_s - delay_s) + SEGMENT_DURATION_S

        # Playback stalls at the cap: the player stops requesting until the
        # buffer drains below the threshold.  Trace time keeps advancing.
        sleep_s = 0.0
        if self.buffer_s > BUFFER_THRESH_S:
            drain_s = self.buffer_s - BUFFER_THRESH_S
            sleep_s = np.ceil(drain_s / DRAIN_BUFFER_SLEEP_S) * DRAIN_BUFFER_SLEEP_S
            self.buffer_s -= sleep_s
            self._advance(sleep_s)

        self.chunk_idx += 1
        self.last_quality = quality
        end_of_video = self.chunk_idx >= self.total_chunks

        nxt = self.chunk_idx % self.video_sizes.shape[1]
        next_sizes = self.video_sizes[:, nxt].copy()

        return {
            "delay": delay_s,
            "sleep": sleep_s,
            "buffer": self.buffer_s,
            "rebuf": rebuf_s,
            "chunk_size": size_bytes,
            "next_chunk_sizes": next_sizes,
            "end_of_video": end_of_video,
            "chunks_remaining": self.total_chunks - self.chunk_idx,
        }


def linear_qoe(quality: int, prev_quality: int, rebuf_s: float) -> float:
    """Pensieve's linear QoE, q(R) = R in Mb/s."""
    q = VIDEO_BIT_RATE_KBPS[quality] / M_IN_K
    qp = VIDEO_BIT_RATE_KBPS[prev_quality] / M_IN_K
    return q - MU_REBUF * rebuf_s - SMOOTH_PENALTY * abs(q - qp)


# --------------------------------------------------------------------------- #
# State builder (Pensieve S_INFO x S_LEN, normalised exactly as in the paper)
# --------------------------------------------------------------------------- #

class StateBuilder:
    """Rolling S_INFO x S_LEN state tensor.

    Row 0  last chunk bitrate      (last slot)
    Row 1  current buffer level    (last slot)
    Row 2  past-8 throughputs
    Row 3  past-8 download times
    Row 4  next-chunk size per rung
    Row 5  chunks remaining        (last slot)
    """

    MAX_BITRATE = float(max(VIDEO_BIT_RATE_KBPS))

    def __init__(self):
        self.state = np.zeros((S_INFO, S_LEN), dtype=np.float32)

    def reset(self):
        self.state = np.zeros((S_INFO, S_LEN), dtype=np.float32)
        return self.state.copy()

    def update(self, quality: int, obs: dict) -> np.ndarray:
        s = np.roll(self.state, -1, axis=1)
        s[0, -1] = VIDEO_BIT_RATE_KBPS[quality] / self.MAX_BITRATE
        s[1, -1] = obs["buffer"] / BUFFER_NORM_FACTOR
        # kilobyte per millisecond == megabyte per second
        s[2, -1] = (obs["chunk_size"] / 1000.0) / max(obs["delay"] * 1000.0, 1e-6)
        s[3, -1] = obs["delay"] / BUFFER_NORM_FACTOR
        s[4, :A_DIM] = obs["next_chunk_sizes"] / M_IN_K / M_IN_K
        s[5, -1] = min(obs["chunks_remaining"], CHUNK_TIL_VIDEO_END_CAP) / CHUNK_TIL_VIDEO_END_CAP
        self.state = s.astype(np.float32)
        return self.state.copy()


# --------------------------------------------------------------------------- #
# Episode driver shared by the agent and the reference policies
# --------------------------------------------------------------------------- #

def run_episode(env: ChunkEnv, policy, trace_idx: int, start_ptr: int = 0) -> dict:
    """Run one deterministic episode.

    `policy` is a callable (state, obs, last_quality) -> quality index, plus an
    optional .reset().  Returns per-episode aggregates and the action trace.
    """
    env.reset(trace_idx=trace_idx, start_ptr=start_ptr)
    sb = StateBuilder()
    state = sb.reset()
    if hasattr(policy, "reset"):
        policy.reset()

    quality = 0
    last_quality = 0
    total_reward = 0.0
    total_rebuf = 0.0
    total_bitrate = 0.0
    switches = 0
    actions: List[int] = []
    obs = {
        "delay": 0.0, "sleep": 0.0, "buffer": 0.0, "rebuf": 0.0,
        "chunk_size": 0.0,
        "next_chunk_sizes": env.video_sizes[:, 0].copy(),
        "end_of_video": False, "chunks_remaining": env.total_chunks,
    }

    while True:
        quality = int(policy(state, obs, last_quality))
        obs = env.step(quality)
        r = linear_qoe(quality, last_quality, obs["rebuf"])
        total_reward += r
        total_rebuf += obs["rebuf"]
        total_bitrate += VIDEO_BIT_RATE_KBPS[quality] / M_IN_K
        if quality != last_quality:
            switches += 1
        actions.append(quality)
        state = sb.update(quality, obs)
        last_quality = quality
        if obs["end_of_video"]:
            break

    n = len(actions)
    return {
        "reward_total": total_reward,
        "reward_per_chunk": total_reward / n,
        "rebuf_s": total_rebuf,
        "mean_bitrate_mbps": total_bitrate / n,
        "switches": switches,
        "chunks": n,
        "actions": actions,
    }
