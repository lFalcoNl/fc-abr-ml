"""R19 fix A: dash.js's AbandonRequestsRule on segment 0 only, off by default.

The base configuration unchanged (R15: abandonment rule "never"), except that the download of segment 0 (the first
request of a session, made before playback starts) is checked by dash.js's AbandonRequestsRule exactly as the dashjs14
simulator arm checks it (``pipeline/r14/w3/sim14/dashjs14.py::make_abandon_rule``): progress events every ``progress_s``
after the first byte; per event the buffer must not exceed ``stable_buffer_s`` (it is 0 on segment 0), the sample is
``round(bytes x 8 / elapsed ms)``; from ``min_len`` samples and ``elapsed > grace_ms`` while the body is incomplete,
``measured = round(mean(samples))`` and ``est = total / measured``; nothing happens when ``est < mult x segment``;
else the quality for ``measured x safety`` is looked up on the declared bitrates and the request is abandoned when the
remaining bytes exceed ``total x declared[new] / declared[current]``; the segment is then re-requested at that
quality (rung 0 on every slow window of R18). Every later request goes to the base controller's rule unchanged ("never" for R15).

The first-download physics (``firstdl14``) is not installed in the evaluation simulator (``install_sim(first_dl=False)``),
so, as in the dashjs14 arm there, time to first byte is the plain rtt and the delivered bytes are not capped by slow start.

A variant is a JSON overlay ``{"name", "base", "rule", "grace_ms", "mult", "min_len", "safety", "stable_buffer_s",
"progress_s"}`` in ``configs/startabn``. Nothing of the base (weights, planner, risk, objective, player, files) changes; the
controller is a :class:`Controller` whose ``abandon`` attribute is wrapped (decisions are bit-identical to the base's).
"""

from __future__ import annotations

import json
import math
from collections.abc import Sequence
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

from fcabr.abandon import Fetch
from fcabr.config import CONFIGS, Config, load_config
from fcabr.controller import Controller
from fcabr.ttp import CapacityPath, deliver

VARIANTS = Path(__file__).resolve().parent / "configs" / "startabn"


@dataclass(frozen=True)
class StartupAbandon:
    name: str
    base: str  # configuration name in fcabr/configs
    rule: str  # "dashjs_segment0"
    grace_ms: float  # Settings.js:1037 graceTimeThreshold
    mult: float  # Settings.js:1039 abandonMultiplier
    min_len: int  # Settings.js:1038 minLengthToAverage
    safety: float  # Settings.js:1042 bandwidthSafetyFactor
    stable_buffer_s: float  # Settings.js:920 stableBufferTime
    progress_s: float  # assumed XHR progress spacing (dashjs14.PROGRESS_S)


def load_variant(path: Path | str) -> StartupAbandon:
    d = json.loads(Path(path).read_text())
    return StartupAbandon(
        str(d["name"]),
        str(d["base"]),
        str(d["rule"]),
        float(d["grace_ms"]),
        float(d["mult"]),
        int(d["min_len"]),
        float(d["safety"]),
        float(d["stable_buffer_s"]),
        float(d["progress_s"]),
    )


def _js_round(x: float) -> int:
    """Math.round (half up)."""
    return int(math.floor(x + 0.5))


def declared_bps(sizes_kbit: Sequence[Sequence[float]], segment_s: float) -> tuple[int, ...]:
    """Declared bandwidth of every rung as the dash.js manifest carries it: round(round(mean kbps, 1) x 1000)."""
    return tuple(
        int(round(round(sum(row) / (len(row) * segment_s), 1) * 1000)) for row in sizes_kbit
    )


def _quality_for_bitrate(declared: Sequence[int], kbps: float) -> int:
    """AbrController.getQualityForBitrate without latency (the abandon rule passes none)."""
    for i in range(len(declared) - 1, -1, -1):
        if kbps * 1000 >= declared[i]:
            return i
    return 0


class StartupAbandonRule:
    """The base controller's rule, with dash.js's AbandonRequestsRule on the first request of a session."""

    def __init__(self, inner: Any, v: StartupAbandon, declared: Sequence[int]) -> None:
        self._inner, self._v, self._declared = inner, v, tuple(declared)
        self.requests = 0  # fetch calls of the session (the first is segment 0)
        self.segment0: dict[str, Any] | None = None  # outcome of the segment-0 check (diagnostics only)

    def reset(self) -> None:
        self.requests = 0
        self.segment0 = None

    def __getattr__(self, name: str) -> Any:  # start, check, context, refetch, ... : the base rule's
        return getattr(self._inner, name)

    def fetch(
        self,
        path: CapacityPath,
        t0: float,
        rung: int,
        sizes: Sequence[float],
        rtt_s: float,
        seg_s: float,
        buffer_s: float,
        playing: bool,
        ctx: Any = None,
    ) -> Fetch:
        first = self.requests == 0 and ctx is None  # planner rollouts pass a session context; they never count
        if ctx is None:
            self.requests += 1
        if first and not playing:
            return self._segment0(path, t0, rung, sizes, rtt_s, seg_s, buffer_s)
        return self._inner.fetch(path, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, ctx)

    def _segment0(
        self, path: CapacityPath, t0: float, rung: int, sizes: Sequence[float], rtt_s: float, seg_s: float, buffer_s: float
    ) -> Fetch:
        v = self._v
        end, _, capped = deliver(path, t0, sizes[rung], rtt_s)
        if rung == 0:
            return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
        total = sizes[rung]
        t_first = t0 + rtt_s
        got, t, n, samples = 0.0, t_first, 0, []
        while True:
            t_next = t_first + (n + 1) * v.progress_s
            if t_next >= end - 1e-9:
                break  # the last event delivers the whole body: loaded == total
            tt = t
            while tt < t_next - 1e-12:
                tick_end = (int(tt / path.tick_s) + 1) * path.tick_s
                seg_end = min(tick_end, t_next)
                got += path.at(tt) * (seg_end - tt)
                tt = seg_end
            t, n = t_next, n + 1
            level = buffer_s  # not playing: the buffer does not drain
            if level > v.stable_buffer_s:
                continue
            elapsed_ms = n * v.progress_s * 1000.0
            samples.append(float(_js_round(got * 1000.0 / elapsed_ms)))
            if len(samples) >= v.min_len and elapsed_ms > v.grace_ms and got < total:
                measured = _js_round(sum(samples) / len(samples))
                if measured <= 0:
                    continue
                est = round(total / measured, 2)
                if est < seg_s * v.mult:
                    continue
                new = _quality_for_bitrate(self._declared, measured * v.safety)
                remaining = total - got
                other = total * self._declared[new] / self._declared[rung]
                if remaining > other:
                    end2, _, capped2 = deliver(path, t, sizes[new], rtt_s)
                    self.segment0 = {"abandoned": True, "from": rung, "to": new, "wasted_s": t - t0, "got_kbit": got}
                    return Fetch(new, end2 - t0, end2 - t, True, t - t0, capped2)
        self.segment0 = {"abandoned": False}
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)


class StartupAbandonController(Controller):
    """:class:`Controller` whose abandonment rule is wrapped by :class:`StartupAbandonRule` (decisions unchanged)."""

    def __init__(self, cfg: Config, seed: int, v: StartupAbandon) -> None:
        super().__init__(cfg, seed)
        self.abandon = StartupAbandonRule(self.abandon, v, declared_bps(self.media.sizes_kbit, self.media.segment_s))

    def reset(self) -> None:
        super().reset()
        rule = self.__dict__.get("abandon")
        if isinstance(rule, StartupAbandonRule):
            rule.reset()


def derived_config(v: StartupAbandon) -> Config:
    """The base configuration under the variant's name (nothing else changes)."""
    if v.rule != "dashjs_segment0":
        raise ValueError(f"{v.name}: unknown rule {v.rule!r}")
    return replace(load_config(CONFIGS / f"{v.base}.json"), name=v.name)


def build_controller(seed: int, variant: Path | str) -> Controller:
    v = load_variant(variant)
    return StartupAbandonController(derived_config(v), seed, v)
