"""R19e: restricted fix A. dash.js's AbandonRequestsRule on segment 0 as in ``startup_abandon``, but the abandonment is carried out only when the
projected startup saving reaches ``min_saving_s``. Off by default; builds on ``startup_abandon`` / ``startup_abandon_c`` (both unchanged).

At the moment dash.js's rule fires (same samples, same test, same new quality) the saving is dash.js's own estimate:

    saving_s = (bytes_remaining - size[new]) / measured_rate - rtt_s

i.e. the time to finish the request at the measured rate minus the time to fetch the lower rung (plus one round trip). When it is below
``min_saving_s`` the request is NOT abandoned and is left to finish (the rule is not asked again: dash.js abandons a segment at most once).
With ``min_saving_s`` = 0 the decisions equal r19b / r19c's (test). Overlay: the r19a fields plus ``fix_c``, ``lock_mirror``, ``min_saving_s``.
"""

from __future__ import annotations

import json
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from fcabr.abandon import Fetch
from fcabr.ttp import CapacityPath, deliver
from fcabr.variants import startup_abandon as SA  # noqa: N812
from fcabr.variants import startup_abandon_c as SC  # noqa: N812

VARIANTS = Path(__file__).resolve().parent / "configs" / "startabn_e"


@dataclass(frozen=True)
class StartupAbandonE:
    base_variant: SA.StartupAbandon
    fix_c: bool
    lock_mirror: bool
    min_saving_s: float

    @property
    def name(self) -> str:
        return self.base_variant.name

    @property
    def base(self) -> str:
        return self.base_variant.base


def load_variant(path: Path | str) -> StartupAbandonE:
    d = json.loads(Path(path).read_text())
    return StartupAbandonE(SA.load_variant(path), bool(d["fix_c"]), bool(d["lock_mirror"]), float(d["min_saving_s"]))


class RestrictedRule(SA.StartupAbandonRule):
    def __init__(self, inner: Any, v: SA.StartupAbandon, declared: Sequence[int], min_saving_s: float) -> None:
        super().__init__(inner, v, declared)
        self._min_saving = min_saving_s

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
                break
            tt = t
            while tt < t_next - 1e-12:
                tick_end = (int(tt / path.tick_s) + 1) * path.tick_s
                seg_end = min(tick_end, t_next)
                got += path.at(tt) * (seg_end - tt)
                tt = seg_end
            t, n = t_next, n + 1
            if buffer_s > v.stable_buffer_s:
                continue
            elapsed_ms = n * v.progress_s * 1000.0
            samples.append(float(SA._js_round(got * 1000.0 / elapsed_ms)))
            if len(samples) >= v.min_len and elapsed_ms > v.grace_ms and got < total:
                measured = SA._js_round(sum(samples) / len(samples))
                if measured <= 0:
                    continue
                if round(total / measured, 2) < seg_s * v.mult:
                    continue
                new = SA._quality_for_bitrate(self._declared, measured * v.safety)
                remaining = total - got
                if remaining > total * self._declared[new] / self._declared[rung]:  # dash.js's rule fires here (once per segment)
                    saving = (remaining - sizes[new]) / measured - rtt_s
                    if saving < self._min_saving:
                        self.segment0 = {"abandoned": False, "fired": True, "saving_s": saving, "to": new}
                        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
                    end2, _, capped2 = deliver(path, t, sizes[new], rtt_s)
                    self.segment0 = {"abandoned": True, "fired": True, "saving_s": saving, "from": rung, "to": new, "wasted_s": t - t0, "got_kbit": got}
                    return Fetch(new, end2 - t0, end2 - t, True, t - t0, capped2)
        self.segment0 = {"abandoned": False, "fired": False}
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)


class RestrictedController(SC.StartupAbandonCController):
    def __init__(self, cfg, seed: int, v: StartupAbandonE) -> None:  # noqa: ANN001
        super().__init__(cfg, seed, SC.StartupAbandonC(v.base_variant, v.fix_c, v.lock_mirror))
        old = self.abandon
        self.abandon = RestrictedRule(old._inner, v.base_variant, old._declared, v.min_saving_s)


def build_controller(seed: int, variant: Path | str):  # noqa: ANN201
    v = load_variant(variant)
    return RestrictedController(SA.derived_config(v.base_variant), seed, v)
