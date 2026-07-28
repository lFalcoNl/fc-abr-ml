"""Network traces: typed samples, a deterministic synthetic generator, and a real-trace loader.

A trace is a per-second sequence of channel samples (bandwidth plus cross-layer telemetry). The synthetic
generator is fully seeded and deterministic (for tests and smoke runs); the loader reads the project's
committed generated traces for the real evaluation.
"""

from __future__ import annotations

import hashlib
import json
import math
import random
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class TraceSample:
    """One second of channel state (all causally measurable)."""

    bandwidth_kbps: float
    rtt_ms: float
    queue_delay_ms: float
    jitter_ms: float
    packet_loss: float
    cross_traffic: float


@dataclass(frozen=True)
class Trace:
    """A named, seeded trace: a sequence of per-second samples."""

    name: str
    seed: int
    samples: tuple[TraceSample, ...]
    tick_s: float = 1.0

    @property
    def duration_s(self) -> float:
        """Total trace duration in seconds."""
        return len(self.samples) * self.tick_s

    def bandwidth_at(self, t_s: float) -> float:
        """Bandwidth (kbps) at time t seconds (clamped to the trace bounds)."""
        idx = max(0, min(len(self.samples) - 1, int(t_s / self.tick_s)))
        return self.samples[idx].bandwidth_kbps


def _stable_name_hash(name: str) -> int:
    """Process-stable 32-bit hash of a scenario name (``hash()`` is salted by PYTHONHASHSEED)."""
    return int.from_bytes(hashlib.blake2b(name.encode("utf-8"), digest_size=4).digest(), "big")


def synth_trace(name: str, seed: int, duration_s: int = 120, mean_kbps: float = 6000.0,
                volatility: float = 0.25, fade_prob: float = 0.03) -> Trace:
    """Deterministic synthetic trace: an AR(1) bandwidth process with occasional fades.

    Reproducible from ``(name, seed)`` ALONE and stable across processes: the per-scenario RNG is seeded
    from a process-stable hash of the name (never the salted builtin ``hash()``), so a clean re-run
    produces byte-identical traces. Fades model anticipatable deep drops (queue delay ramps before them).
    """
    rng = random.Random((seed * 1000003) ^ _stable_name_hash(name))
    samples: list[TraceSample] = []
    bw = mean_kbps
    fade_ttl = 0
    pre_fade = 0
    for _ in range(duration_s):
        # AR(1) around the mean
        bw = 0.85 * bw + 0.15 * mean_kbps + rng.gauss(0, volatility * mean_kbps)
        bw = max(200.0, bw)
        if fade_ttl == 0 and pre_fade == 0 and rng.random() < fade_prob:
            pre_fade = rng.randint(2, 4)  # precursor window before the fade
        queue = 40.0
        if pre_fade > 0:
            queue = 40.0 + (5 - pre_fade) * 60.0  # queue delay ramps up (the precursor)
            pre_fade -= 1
            if pre_fade == 0:
                fade_ttl = rng.randint(3, 8)
        if fade_ttl > 0:
            bw = max(150.0, mean_kbps * 0.08)  # deep fade
            queue = 400.0
            fade_ttl -= 1
        rtt = 40.0 + queue * 0.5 + rng.uniform(0, 10)
        jitter = abs(rng.gauss(0, 5)) + queue * 0.02
        loss = min(0.05, max(0.0, (queue - 100) / 8000.0)) + (0.01 if fade_ttl > 0 else 0.0)
        cross = min(1.0, max(0.0, (queue - 40) / 400.0))
        samples.append(TraceSample(bw, rtt, queue, jitter, loss, cross))
    return Trace(name=name, seed=seed, samples=tuple(samples))


def _sample_from_raw(d: dict[str, float]) -> TraceSample:
    def g(*names: str, default: float = 0.0) -> float:
        for n in names:
            if n in d and d[n] is not None:
                return float(d[n])
        return default

    return TraceSample(
        bandwidth_kbps=g("bw", "bandwidth", "throughput", "bandwidth_kbps", default=1000.0),
        rtt_ms=g("rtt", "latency", "rtt_ms", default=50.0),
        queue_delay_ms=g("queue_delay", "queue_delay_ms", default=40.0),
        jitter_ms=g("jitter", "jitter_ms", default=5.0),
        packet_loss=g("loss", "packet_loss", default=0.0),
        cross_traffic=g("cross_traffic", "cross", default=0.0),
    )


def load_trace(path: str | Path, name: str = "", seed: int = 0) -> Trace:
    """Load a committed generated trace JSON (a list of per-second sample dicts)."""
    p = Path(path)
    raw = json.loads(p.read_text())
    rows = raw["samples"] if isinstance(raw, dict) and "samples" in raw else raw
    if not isinstance(rows, list):
        raise ValueError(f"unrecognized trace format in {p}")
    samples = tuple(_sample_from_raw(r) for r in rows if isinstance(r, dict))
    if not math.isfinite(len(samples)) or not samples:
        raise ValueError(f"empty trace in {p}")
    return Trace(name=name or p.stem, seed=seed, samples=samples)
