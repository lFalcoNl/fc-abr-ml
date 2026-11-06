"""Thin adapters from the two environments to :class:`fcabr.controller.Controller`.

* :class:`SimPolicy` - the evaluation simulator (sim15): its ``Policy`` protocol (``reset``/``decide(State)``) and
  its fetch-rule signature (a whole download on the trace, ``fetch_rule``).
* :class:`BrowserSession` - the browser decider: one ``/decide`` per new segment with the measurements of the
  previous download, one ``/progress`` per second of a download in flight.

Neither adds logic: both turn their inputs into :class:`~fcabr.state.Observation` and call the same controller.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from fcabr.abandon import Fetch
from fcabr.controller import Controller
from fcabr.state import Download, Observation
from fcabr.ttp import CapacityPath


class SimPolicy:
    """The controller as a simulator policy (decided once per new segment, counted from ``reset``)."""

    def __init__(self, ctl: Controller) -> None:
        self.ctl = ctl
        self._k = 1
        self._paths: dict[int, tuple[Any, CapacityPath]] = {}

    @property
    def name(self) -> str:
        return self.ctl.name

    @property
    def last_fast_switch(self) -> bool:
        """dash.js fastSwitch for the latest decision's request (sim15 reads it; R15 N3)."""
        return self.ctl.last_fast_switch

    def reset(self) -> None:
        self.ctl.reset()
        self._k = 1

    def decide(self, state: Any) -> int:
        last = Download(
            size_kbit=float(state.size_history_kbit[-1]),
            time_s=float(state.download_history_s[-1]),
            rtt_ms=float(state.rtt_ms),
            goodput_kbps=float(state.throughput_kbps),
        )
        rung = self.ctl.decide(
            Observation(self._k, float(state.buffer_s), bool(state.playing), int(state.last_rung), last)
        )
        self._k += 1
        return rung

    def fetch_rule(
        self,
        trace: Any,
        t0: float,
        rung: int,
        sizes: Sequence[float],
        rtt_s: float,
        seg_s: float,
        buffer_s: float,
        playing: bool,
        wrap: bool,
    ) -> Fetch:
        """One new-segment download on the simulator's trace under the controller's abandonment rule."""
        if not wrap:
            raise ValueError("the controller's transfer model assumes real-time (periodic) playback of the trace")
        hit = self._paths.get(id(trace))
        if hit is None or hit[0] is not trace:
            hit = self._paths[id(trace)] = (
                trace,
                CapacityPath(tuple(s.bandwidth_kbps for s in trace.samples), 0.0, trace.tick_s),
            )
        return self.ctl.abandon.fetch(hit[1], t0, rung, sizes, rtt_s, seg_s, buffer_s, playing)


class BrowserSession:
    """The controller behind the browser decider's ``/decide`` and ``/progress`` calls."""

    def __init__(self, ctl: Controller) -> None:
        self.ctl = ctl
        self.reset()

    def reset(self) -> None:
        self.ctl.reset()
        self._index = 0  # next segment to request
        self._last_rung = 0
        self._last: Download | None = None
        self._request: tuple[int, list[float], bool] | None = None

    def record(self, rung: int, size_kbit: float, fetch_s: float, final_s: float, ttfb_s: float) -> None:
        """A download finished: delivered rung, size, total time (abandoned attempt included), the delivered request
        alone, and that request's time to first byte."""
        self._last = Download(size_kbit, fetch_s, ttfb_s * 1000.0, size_kbit / final_s if final_s > 1e-9 else 0.0)
        self._last_rung = int(rung)
        self._index += 1

    def decide(self, buffer_s: float, playing: bool) -> int:
        """Rung of the next segment (the configured start rung for segment 0)."""
        k = self._index
        if k == 0:
            rung = self.ctl.first_rung()
        else:
            rung = self.ctl.decide(Observation(k, float(buffer_s), bool(playing), self._last_rung, self._last))
        self._request = (rung, self.ctl.media.size_row(k), bool(playing))
        return rung

    @property
    def fast_switch(self) -> bool:
        """dash.js fastSwitch for the request just decided (the player sets streaming.buffer.fastSwitchEnabled to it
        before the quality change is prepared; True for segment 0 and for every configuration without N3)."""
        return self._index == 0 or self.ctl.last_fast_switch

    @property
    def checking(self) -> bool:
        """Whether the download just decided is under the abandonment rule (above the lowest rung, while playing)."""
        return self._request is not None and self._request[0] > 0 and self._request[2]

    def check(self, sec: float, got_kbit: float, ttfb_s: float | None, buffer_s: float) -> bool:
        """Whether to abandon the download in flight at second ``sec`` (``buffer_s`` = buffer at its request)."""
        if not self.checking or self._request is None:
            return False
        if sec == 1.0:
            rung, sizes, playing = self._request
            self.ctl.abandon.start(rung, sizes, self.ctl.media.segment_s, buffer_s, playing)
        return self.ctl.abandon.check(sec, got_kbit, sec if ttfb_s is None else ttfb_s)

    @property
    def refetch_rung(self) -> int:
        return self.ctl.abandon.refetch_rung


class DeciderSession:
    """:class:`BrowserSession` with the surface of W1's decision service (``realplayer13/decider.answer``):
    ``record(Download)``, ``decide``, ``checking``, ``check``, ``rule``, ``policy``, ``meta`` and ``abandon`` (the rule:
    ``abandon.refetch``, ``abandon.net.prob`` for the decider's probability log)."""

    rule = "ml"  # the page asks /progress every second; dash.js's own AbandonRequestsRule never runs

    def __init__(self, ctl: Controller) -> None:
        self.session = BrowserSession(ctl)
        self.policy = ctl
        self.abandon = ctl.abandon
        self.meta = {"fcabr_config": ctl.cfg.name, "config_sha256": ctl.cfg.sha256, "seed": ctl.seed}

    def record(self, d: Any) -> None:
        """``d``: the decider's Download (rung, size_kbit, fetch_s, final_s, rtt_ms = time to first byte)."""
        self.session.record(d.rung, d.size_kbit, d.fetch_s, d.final_s, d.rtt_ms / 1000.0)

    def decide(self, buffer_s: float, playing: bool) -> int:
        return self.session.decide(buffer_s, playing)

    @property
    def checking(self) -> bool:
        return self.session.checking

    def check(self, sec: float, got_kbit: float, ttfb_s: float | None, buffer_s: float) -> bool:
        return self.session.check(sec, got_kbit, ttfb_s, buffer_s)

    @property
    def fast_switch(self) -> bool:
        """dash.js fastSwitch for the request just decided (R15 N3): the /decide reply carries it."""
        return self.session.fast_switch
