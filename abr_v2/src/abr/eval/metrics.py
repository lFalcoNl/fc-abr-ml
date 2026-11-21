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
    # Seconds from the first request to the start of playback: the startup fill. Recorded
    # separately because nothing is playing during it, so it is not a stall in the player's
    # own accounting, yet the viewer is waiting. Pensieve's released environment starts with
    # an EMPTY buffer and charges that wait as rebuffering from the first chunk; leaving it
    # unpriced let a controller blast the startup at the top rung for free.
    startup_s: float = 0.0
    # optional per-segment records for the extended benchmark (empty when a caller does not record them):
    # buffer level when the decision was taken, download time, and the policy's wall-clock decision time
    buffer_before_s: tuple[float, ...] = ()
    download_s: tuple[float, ...] = ()
    decide_s: tuple[float, ...] = ()
    # explicit simulator edges (physics v4 reports them; PREREG4 section 3.4): seconds played past the end of
    # the trace (the trace continues from its start) and downloads ended by the 600 s cap
    wrapped_s: float = 0.0
    capped_downloads: int = 0
    abandons: int = 0             # downloads given up and refetched lower (abandonment rule A1)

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


def linear_qoe(session: Session, mu: float, startup_mu: float | None = None) -> QoEBreakdown:
    """Linear QoE at rebuffer weight ``mu`` (Mb/s per rebuffer second), with absolute parts.

    ``startup_mu`` prices the startup wait. By default it equals ``mu`` (the published form,
    matching Pensieve's released environment, where the startup wait is rebuffering) unless
    ABR_LEGACY_STARTUP_BLIND=1, which reproduces the startup-blind scores through v6.
    """
    if startup_mu is None:
        from abr.config import STARTUP_PRICED
        startup_mu = mu if STARTUP_PRICED else 0.0
    n = session.n_segments
    if n == 0:
        return QoEBreakdown(0.0, 0.0, 0.0, 0.0, 0, 0, 0.0, mu)
    q = _bitrates_mbps(session)
    mean_q = sum(q) / n
    total_rebuf = sum(session.rebuffer_s)
    smoothness = sum(abs(q[i] - q[i - 1]) for i in range(1, n)) / n
    qoe = mean_q - (mu * total_rebuf + startup_mu * session.startup_s) / n - smoothness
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


def faithful_qoe(session: Session, mu: float) -> QoEBreakdown:
    """The published linear QoE: the startup wait priced at the same weight as any stall.

    This is the form the Pensieve authors' released environment computes (empty initial
    buffer, so the first chunk's download is rebuffering) and the target every result from
    v7 on is measured against. Verified independently by verify_qoe.py, which imports nothing
    from this project.
    """
    return linear_qoe(session, mu, startup_mu=mu)
