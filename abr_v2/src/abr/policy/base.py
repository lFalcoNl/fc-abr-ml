"""Policy interface: the contract every controller (classic, neural, safety-wrapped) implements.

The evaluation harness drives every controller through this one protocol, so comparisons are on
byte-identical episodes with no controller-specific plumbing.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, runtime_checkable

import numpy as np
import numpy.typing as npt

F32Array = npt.NDArray[np.float32]


@dataclass(frozen=True)
class State:
    """The causal observation at one decision point.

    Carries both the low-level signals the classical controllers need and the normalized feature window
    the neural policy consumes. All fields are causally available (measured up to now, never the future).
    """

    buffer_s: float                      # playback buffer occupancy
    last_rung: int                       # previously chosen rung index
    throughput_kbps: float               # last measured goodput
    throughput_history_kbps: tuple[float, ...]  # recent goodput window (oldest..newest)
    rtt_ms: float                        # round-trip estimate
    lcb_kbps: float                      # a lower-confidence bound on near-future goodput (for the certificate)
    features: F32Array | None = None     # (window, n_features) normalized model input, None for classics
    playing: bool = True                 # False during the startup fill (no drain, so no stall is possible)


@runtime_checkable
class Policy(Protocol):
    """A bitrate controller: pick a rung index each segment."""

    @property
    def name(self) -> str:
        """Stable controller name for reports."""
        ...

    def reset(self) -> None:
        """Reset any per-session state (call at the start of each episode)."""
        ...

    def decide(self, state: State) -> int:
        """Return the chosen ladder rung index for this segment."""
        ...
