"""RC-ABR 10: RC-ABR 9 with a no-drain cap on the low rungs only (research step R9).

RC-ABR 9 (locked) caps every rung's median forecast download time at ``max_dl_ratio`` segment durations; the R9
candidates switch that cap off (100), because on fast links it costs bitrate. On a near-outage link, though, a step
from the lowest rung to the next ones gains little (0.2 to 0.4 or 0.8 Mb/s) while a download as long as the segment
drains the buffer, and the stall comes when the link falls back (``LEDGER.jsonl``, R9-r9d-test8). RC-ABR 10 adds the
cap for the rungs of at most ``low_kbps``: such a rung is allowed only if its median forecast download time is at
most ``low_dl_ratio`` segment durations. Everything else is RC-ABR 9's, unchanged.
"""
from __future__ import annotations

from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.policy.base import State
from abr.policy.rcabr9 import FINAL, MEDIAN, RCABR9, RCABR9Config, load_rcabr9


class RCABR10(RCABR9):
    """RC-ABR 9 whose low rungs (bitrate <= ``low_kbps``) must not drain the buffer at the median forecast."""

    def __init__(self, inner: RCABR9, low_kbps: float, low_dl_ratio: float) -> None:
        """Wrap a loaded RC-ABR 9 (its networks and settings) with the low-rung cap."""
        self.__dict__.update(inner.__dict__)
        self._low = np.asarray(self._lad.bitrates_kbps, dtype=np.float64) <= low_kbps
        self._low[0] = False                                          # the lowest rung is always allowed
        self._low_ratio = low_dl_ratio
        self._name = "rcabr10"

    def _segment_rates(self, rates: NDArray[Any]) -> NDArray[Any]:
        self._step_rates = super()._segment_rates(rates)              # kept for the low-rung cap
        return self._step_rates

    def scores(self, state: State) -> NDArray[Any] | None:
        """RC-ABR 9's scores, -inf for a low rung whose median forecast download outlasts its cap."""
        value = super().scores(state)
        if value is None:
            return None
        ahead = np.asarray(state.sizes_ahead_kbit, dtype=np.float64)
        median_dl = state.rtt_ms / 1000.0 + ahead[0] / self._step_rates[MEDIAN, 0]
        drains = self._low & (median_dl > self._low_ratio * self._lad.segment_duration_s)
        return np.where(drains, -np.inf, value)


def load_rcabr10(net_path: str, ttp_path: str, stall_path: str, cfg: RCABR9Config = FINAL,
                 low_kbps: float = 1500.0, low_dl_ratio: float = 1.0) -> RCABR10:
    """RC-ABR 10 from RC-ABR 9's three checkpoints and settings plus the low-rung cap."""
    return RCABR10(load_rcabr9(net_path, ttp_path, stall_path, cfg), low_kbps, low_dl_ratio)

