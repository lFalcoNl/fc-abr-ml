"""R19b / R19c: R19a (dash.js AbandonRequestsRule on segment 0) plus what the controller learns from an abandoned segment 0. Off by default.

Built on ``startup_abandon`` (unchanged; its variant r19a keeps its own tree hash). Two switches in the overlay, both acting at decision k = 1 only and only
when segment 0 was abandoned (delivered rung below the start rung):

* ``fix_c`` (R19b): the controller's first observation describes the delivered refetch alone, as dash.js's own throughput history does (it samples the delivered
  request only): ``Download(size, size / goodput, rtt, goodput)`` instead of ``time_s`` that includes the abandoned attempt. ``goodput`` is already
  size / the delivered request's duration (simulator: ``f.final_dl_s``; browser: ``final_s``), so the replacement needs nothing but the observation.
* ``lock_mirror`` (R19c): the ABANDON_LOAD mirror is told that decision 0 chose the start rung and was refused below it, so ``_update_lock`` sees the abandonment
  (dash.js and sim15 refuse up-switches for ``abandon_lock_s`` after it). The mirror's clock keeps using the whole fetch time (abandoned attempt included).

Every other decision, and every window whose segment 0 is not abandoned, is R19a's (= R15's).
Overlay: the r19a fields plus ``"fix_c": bool, "lock_mirror": bool`` (in ``configs/startabn_c``).
"""

from __future__ import annotations

import json
from dataclasses import dataclass, replace
from pathlib import Path

from fcabr.controller import Controller, _LastDecision
from fcabr.state import Download, Observation
from fcabr.variants import startup_abandon as SA  # noqa: N812

VARIANTS = Path(__file__).resolve().parent / "configs" / "startabn_c"


@dataclass(frozen=True)
class StartupAbandonC:
    base_variant: SA.StartupAbandon  # name / base / dash.js rule parameters
    fix_c: bool
    lock_mirror: bool

    @property
    def name(self) -> str:
        return self.base_variant.name

    @property
    def base(self) -> str:
        return self.base_variant.base


def load_variant(path: Path | str) -> StartupAbandonC:
    d = json.loads(Path(path).read_text())
    return StartupAbandonC(SA.load_variant(path), bool(d["fix_c"]), bool(d["lock_mirror"]))


class StartupAbandonCController(SA.StartupAbandonController):
    def __init__(self, cfg, seed: int, v: StartupAbandonC) -> None:  # noqa: ANN001
        self._c = v
        self._orig_last: Download | None = None
        super().__init__(cfg, seed, v.base_variant)

    def reset(self) -> None:
        super().reset()
        self._orig_last = None

    def decide(self, obs: Observation) -> int:
        self._orig_last = None
        if obs.k == 1 and obs.last is not None and obs.last_rung < self.first_rung():  # segment 0 was abandoned
            if self._c.lock_mirror:
                self._prev = _LastDecision(self.first_rung(), self.first_rung(), False, 0.0)
            if self._c.fix_c and obs.last.goodput_kbps > 0.0:
                self._orig_last = obs.last
                d = obs.last
                obs = replace(obs, last=Download(d.size_kbit, d.size_kbit / d.goodput_kbps, d.rtt_ms, d.goodput_kbps))
        return super().decide(obs)

    def _update_lock(self, obs: Observation, playhead: float) -> bool:
        if self._orig_last is not None:  # the mirror's clock advances by the whole fetch, abandoned attempt included
            obs = replace(obs, last=self._orig_last)
        return super()._update_lock(obs, playhead)


def build_controller(seed: int, variant: Path | str) -> Controller:
    v = load_variant(variant)
    return StartupAbandonCController(SA.derived_config(v.base_variant), seed, v)
