"""What the player observes, and the controller's record of it.

The controller is consulted once per new segment ``k >= 1`` (segment 0 is requested at the configured start rung
before anything is measured). At that moment the player knows the buffer level, whether playback has started, the
rung actually delivered for segment ``k - 1`` (after any abandonment) and the measurements of that download.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Download:
    """Measurements of one completed media download (the new segment of the previous decision)."""

    size_kbit: float  # size of the delivered copy
    time_s: float  # wall time from the first request to the end of delivery (abandoned attempt included)
    rtt_ms: float  # round-trip time measured on that download
    goodput_kbps: float  # size / duration of the delivered request alone


@dataclass(frozen=True)
class Observation:
    """The decision input for new segment ``k``."""

    k: int
    buffer_s: float
    playing: bool
    last_rung: int  # rung delivered for segment k - 1
    last: Download | None  # the download of segment k - 1


@dataclass
class History:
    """The completed downloads of the session, oldest first (one entry per decision)."""

    sizes_kbit: list[float] = field(default_factory=list)
    times_s: list[float] = field(default_factory=list)
    rtts_ms: list[float] = field(default_factory=list)
    goodputs_kbps: list[float] = field(default_factory=list)

    def add(self, d: Download) -> None:
        self.sizes_kbit.append(d.size_kbit)
        self.times_s.append(d.time_s)
        self.rtts_ms.append(d.rtt_ms)
        self.goodputs_kbps.append(d.goodput_kbps)
