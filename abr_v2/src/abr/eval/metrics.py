"""Quality-of-experience metrics: the cited linear QoE (Yin/Pensieve) plus absolute breakdowns.

The primary metric is the committed linear QoE, ``mean(q) - mu * rebuffer/N - mean(|dq|)`` with q the chosen
bitrate in Mb/s, evaluated at mu = R_max (primary) and mu = 4.3 (sensitivity). This matches the frozen
scorer ``scripts/score_linear_qoe.py`` (a parity test pins them together). Absolute quantities (mean
bitrate, total and mean rebuffer seconds, stall events, switches) are always reported alongside so no
comparison rests on a percentage over a near-zero denominator.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import NamedTuple

from abr.config import LadderConfig


@dataclass(frozen=True)
class Session:
    """One controller's run on one (scenario, seed) episode.

    Per-segment records: the chosen rung and the rebuffer seconds incurred fetching that segment. This is
    the minimal, scorer-agnostic record from which every metric is computed.
    """

    rungs: tuple[int, ...]
    rebuffer_s: tuple[float, ...]
    ladder: LadderConfig
    scenario: str = ""
    seed: int = 0

    def __post_init__(self) -> None:
        if len(self.rungs) != len(self.rebuffer_s):
            raise ValueError("rungs and rebuffer_s must have equal length")

    @property
    def n_segments(self) -> int:
        """Number of segments (decisions) in the session."""
        return len(self.rungs)


class QoEBreakdown(NamedTuple):
    """A QoE score at a given mu with its absolute components."""

    qoe: float
    mean_bitrate_mbps: float
    total_rebuffer_s: float
    mean_rebuffer_s: float
    stall_events: int
    switches: int
    smoothness_penalty: float
    mu: float


def _bitrates_mbps(session: Session) -> list[float]:
    return [session.ladder.mbps(r) for r in session.rungs]


def linear_qoe(session: Session, mu: float) -> QoEBreakdown:
    """Committed linear QoE at rebuffer weight ``mu`` (Mb/s per rebuffer second), with absolute parts."""
    n = session.n_segments
    if n == 0:
        return QoEBreakdown(0.0, 0.0, 0.0, 0.0, 0, 0, 0.0, mu)
    q = _bitrates_mbps(session)
    mean_q = sum(q) / n
    total_rebuf = sum(session.rebuffer_s)
    smoothness = sum(abs(q[i] - q[i - 1]) for i in range(1, n)) / n
    qoe = mean_q - mu * total_rebuf / n - smoothness
    stall_events = sum(1 for x in session.rebuffer_s if x > 1e-6)
    switches = sum(1 for i in range(1, n) if session.rungs[i] != session.rungs[i - 1])
    return QoEBreakdown(
        qoe=qoe,
        mean_bitrate_mbps=mean_q,
        total_rebuffer_s=total_rebuf,
        mean_rebuffer_s=total_rebuf / n,
        stall_events=stall_events,
        switches=switches,
        smoothness_penalty=smoothness,
        mu=mu,
    )


def rebuffer_ratio(session: Session) -> float:
    """Parameter-free stall metric: rebuffer time over (rebuffer + play) time (Dobrian, Krishnan)."""
    total_rebuf = sum(session.rebuffer_s)
    play = session.n_segments * session.ladder.segment_duration_s
    denom = total_rebuf + play
    return total_rebuf / denom if denom > 0 else 0.0


def aggregate_qoe(sessions: Sequence[Session], mu: float) -> float:
    """Mean linear QoE over a set of sessions at weight ``mu``."""
    if not sessions:
        return 0.0
    return sum(linear_qoe(s, mu).qoe for s in sessions) / len(sessions)
