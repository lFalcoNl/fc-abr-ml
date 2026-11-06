"""The controller: one object per session, used unchanged by the simulator and the browser decider.

    ctl = Controller.build(seed=2)              # default configuration (configs/srch_abm.json)
    ctl.reset()
    r0 = ctl.first_rung()                       # segment 0
    rk = ctl.decide(obs)                        # each new segment k >= 1 (fcabr.state.Observation)
    ctl.abandon.start(...); ctl.abandon.check(...)   # the download in flight (browser, step by step)
    ctl.abandon.fetch(...)                      # or a whole download on a known path (simulator)

Besides the forecast and the search, the controller keeps a record of what the player has done, built only from
its own decisions and the observations:

* ``rungs[i]``: rung of the latest request of every buffered segment ``i < k``. The delivered rung of ``k - 1``
  is observed; segments that a decision's fastSwitch replacement re-requests take the new rung.
* the ABANDON_LOAD mirror: a clock that advances between two decisions by the larger of the playhead advance
  and the last download time. An abandonment is recognised at the next decision (the delivered rung is below the
  one chosen, and not because the mirror itself predicted a refused increase); dash.js then refuses increases for
  ``abandon_lock_s``, counted from ``abandon_lock_frac`` of the way between the two decisions.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np

from fcabr.abandon import build_abandon
from fcabr.batch_search import BatchSearch
from fcabr.config import DEFAULT_CONFIG, PACKAGE, Config, load_config
from fcabr.forecaster import build_forecaster
from fcabr.media import Media, load_media
from fcabr.objective import build_objective
from fcabr.planner import Plan, SwitchTable, choose, plan
from fcabr.player_model import PlayerModel, decision_state, with_abandon_cost
from fcabr.risk import build_risk
from fcabr.state import History, Observation
from fcabr.ttp import CapacityPath


@dataclass
class _LastDecision:
    rung: int  # rung chosen
    last: int  # rung of k - 1 at that decision
    refused: bool  # the mirror predicted that dash.js refuses the increase
    playhead_s: float


@dataclass
class DecisionLog:
    k: int
    buffer_s: float
    last: int
    rung: int
    n_replaced: int
    in_lock: bool
    values: list[list[float]] = field(default_factory=list)
    combined: list[float] = field(default_factory=list)
    fast_switch: bool = True


class Controller:
    """Forecast -> risk (scenarios) -> search on the player model, with the player-state record and the abandonment
    rule. The components are built from the configuration by ``build_forecaster``, ``build_risk``,
    ``build_objective`` and ``build_abandon``; the controller only wires them and keeps the session record."""

    def __init__(self, cfg: Config, seed: int, media: Media | None = None) -> None:
        self.cfg, self.seed = cfg, seed
        self.media = media or load_media()
        self.forecaster = build_forecaster(cfg, seed)
        self.risk = build_risk(cfg.risk)
        self.objective = build_objective(cfg.objective)
        pl = cfg.planner
        self.switch_table = SwitchTable(PACKAGE / "data" / pl.switch_table) if pl.switch_cost_per_db else None
        self.batch = (
            BatchSearch(self.media, cfg.player, pl, cfg.objective, self.switch_table) if pl.engine == "batch" else None
        )
        self.abandon = build_abandon(cfg, seed, lambda: self.history)
        self.log: list[DecisionLog] = []
        self.reset()

    @classmethod
    def build(cls, seed: int, config: Path | str = DEFAULT_CONFIG) -> Controller:
        return cls(load_config(config), seed)

    @property
    def name(self) -> str:
        return f"fcabr:{self.cfg.name}:s{self.seed}"

    def reset(self) -> None:
        """Start of a session."""
        self.history = History()
        self.rungs: list[int] = [self.cfg.player.first_rung]
        self.k = 1
        self._clock = 0.0
        self._lock_until = -1e18
        self._prev: _LastDecision | None = None
        self.last_fast_switch = True  # dash.js fastSwitch for the latest decision's request (N3; the player reads it)
        self.log = []

    def first_rung(self) -> int:
        return self.cfg.player.first_rung

    def target_s(self, last: int) -> float:
        p = self.cfg.player
        return p.top_buffer_target_s if last == self.media.n_rungs - 1 else p.buffer_target_s

    # ---- decision ------------------------------------------------------------------------------------------------
    def decide(self, obs: Observation) -> int:
        """Rung of new segment ``obs.k``."""
        k = obs.k
        if not 1 <= k <= len(self.rungs) + 1:
            raise ValueError(f"k={k} but {len(self.rungs)} segments recorded")
        if obs.last is None:
            raise ValueError("a decision k >= 1 needs the measurements of segment k - 1")
        if k >= self.cfg.player.n_segments:
            raise ValueError(f"k={k}: the configuration's video has {self.cfg.player.n_segments} segments")
        self.k = k
        del self.rungs[k:]
        while len(self.rungs) < k:
            self.rungs.append(obs.last_rung)
        self.rungs[k - 1] = int(obs.last_rung)

        last, buf, playing = int(obs.last_rung), float(obs.buffer_s), bool(obs.playing)
        seg, safe = self.media.segment_s, self.cfg.player.safe_factor * self.media.segment_s
        playhead = seg * k - min(buf, self.target_s(last))
        in_lock = self._update_lock(obs, playhead)
        lock_left = (self._lock_until - self._clock) if in_lock else 0.0

        self.history.add(obs.last)
        forecast = self.forecaster.forecast(self.history)
        state = decision_state(self.cfg.player.n_segments, k, buf, playing, last, self.rungs, lock_left)
        rtt_ms = float(obs.last.rtt_ms)
        cost = None
        if self.switch_table is not None:
            cost = self.cfg.planner.switch_cost_per_db * self.switch_table.switch_db(last, k)
        if self.batch is not None:
            paths = np.asarray(self.risk.scenarios(forecast))
            j = self.batch.values(paths, rtt_ms, state)
            comb_off = None
            if self.cfg.planner.fast_switch_action and state.playing:
                comb_off = self.risk.combine(self.batch.values(paths, rtt_ms, state, fast_switch=False))
            r, fs, comb = choose(self.risk.combine(j), comb_off, cost)
            p = Plan(r, j.tolist(), comb.tolist(), fs)
        else:
            models = self._scenario_models(forecast, rtt_ms)
            p = plan(models, state, self.cfg.planner, self.objective, self.risk, cost, self.switch_table)
        rung = max(0, min(self.media.n_rungs - 1, p.rung))
        self.last_fast_switch = p.fast_switch

        # fastSwitch (when on for this request): the decision re-requests segments cov..k-1 at the new rung
        cov = int((playhead + safe) // seg)
        n_rep = 0
        fs = p.fast_switch
        up = fs and rung > last and playing and not in_lock
        if up and buf >= safe and 0 <= cov <= k - 1 and self.rungs[cov] < rung:
            n_rep = k - cov
            self.rungs[cov:k] = [rung] * n_rep
        self._prev = _LastDecision(rung, last, in_lock and rung > last, playhead)
        self.log.append(DecisionLog(k, buf, last, rung, n_rep, in_lock, p.values, p.combined, fs))
        self.k = k + 1
        return rung

    def _scenario_models(self, forecast: Any, rtt_ms: float) -> list[PlayerModel]:
        ctx = self.abandon.context()  # the session context is fixed during one decision
        rule, media, player, ab = self.abandon, self.media, self.cfg.player, self.cfg.abandon

        def fetch(
            path: CapacityPath, t0: float, rung: int, sizes: Any, rtt_s: float, seg_s: float, buf: float, playing: bool
        ) -> Any:
            return rule.fetch(path, t0, rung, sizes, rtt_s, seg_s, buf, playing, ctx)

        out = []
        for kbps in self.risk.scenarios(forecast):
            path = CapacityPath(tuple(float(b) for b in kbps), rtt_ms)
            out.append(PlayerModel(path, media, player, with_abandon_cost(fetch, ab)))
        return out

    def _update_lock(self, obs: Observation, playhead: float) -> bool:
        """Advance the ABANDON_LOAD mirror to this decision; whether an increase is refused now."""
        pv, p = self._prev, self.cfg.player
        if pv is not None:
            dl = float(obs.last.time_s) if obs.last is not None else 0.0
            t0 = self._clock
            self._clock += max(max(0.0, playhead - pv.playhead_s), dl)
            delivered = int(obs.last_rung)
            if delivered < pv.rung and not (pv.refused and delivered == pv.last):
                self._lock_until = t0 + p.abandon_lock_frac * (self._clock - t0) + p.abandon_lock_s
        return self._clock < self._lock_until - 1e-9
