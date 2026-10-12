"""RC-ABR v4: session-level stall control on top of the v3 planner (riskctl3.PlanCellRiskMPC).

The v3 test (evidence/real10/v3/VERDICTS.md) met its per-SEGMENT stall budget (2.2% of segments, bound
3.2%) while 54% of its SESSIONS had a stall, twice BOLA's share. The budget alpha = 3% of segments allows
about two stalled segments in a 60-segment session, and every cell starts at level 14 (the 0.9 forecast
quantile), so the controller learns caution only from a stall. A viewer judges a session by whether it
stalled at all, and a first stall costs more than its seconds (the QoE with mu 50 and the P.1203 model
both weigh stall onsets). v4 changes what the controller protects:

* ``clean_z``: while the session has not stalled yet, the risk level is capped at clean_z (a lower
  forecast quantile), so the first stall of a session has a small probability per segment; after it, v3's
  levels apply unchanged. Lowering the level used by the action never raises the stall share, and the
  online updates of every level (and so every deterministic bound of v1 to v3) are untouched.
* ``clean_z_cells``: the same cap per cell of the player state (CELL_NAMES order: after a stall, low
  buffer, volatile, low level, calm); a single low cap also held back fast, stable links (d2), where a
  stall is unlikely at any rung.
* ``event_w``: the planning objective charges each stall ONSET this much (Mb/s units, as the QoE), on top
  of mu per second, so plans are scored by the expected number of stalls and not only their length. With
  the scenario average (or the recourse groups) this is event_w x the forecast probability of a stall.
* ``clean_event_w``: the onset cost while the session is still clean (default: event_w).
* ``recourse_min_buf``: the scenario-tree recourse is used only at this buffer or more (seconds).
* ``stall_z``: a level cap AFTER the session's first stall (d3: without it the controller went back to
  v3's bold plans and stalled longer than BOLA in sessions where both stall).
* ``fast_free``: no cap while the recent link rate (median of the last 5 segments) is at least
  fast_free x the top rung (d3: the cap cost bitrate on fast, stable 5G and 4G links).
* ``low_sw_w``: switch weight in planning in the low-level cell (d3: on 3G links the extra switches no
  longer bought bitrate once the cap was on).
* ``clean_open_loop``: no recourse until the session's first stall (the open-loop plan of v1/v2 prices
  every quantile scenario into one plan and stalled far fewer sessions on the Irish 4G set).
* ``slow_free``: no caps while the recent link rate (median of the last 5 segments) is below slow_free Mb/s
  (d8: the caps cost 3G sessions to BOLA, and 3G links often sit in the volatile or low-buffer cell, so
  freeing the low-level cell did not reach them). With fast_free this confines the caps to the mid-rate
  band, where the Irish 4G stalls happen. ``free_after_stall`` False ends both releases at the session's
  first stall (d9: on 3G train links with outages the uncapped planner kept stalling after the first one).
  ``band_window`` 0 measures the band on the session's median rate so far instead of the last 5 segments
  (d10: the recent median released the caps during the fades of Irish 4G sessions, the riskiest moments).
  ``slow_terminal_rel``: the end-buffer value on slow links (d11: a high buffer value everywhere protects
  fast, volatile 4G links, while slow 3G links are won with v3's low value).
* ``band_rtt_correct``: the band is measured on round-trip-corrected link rates (size / (download - rtt)).
* ``outage_kbps``, ``outage_z``, ``outage_terminal_rel``: once the player has measured a segment rate below
  outage_kbps, the session is outage-prone (train tunnels: d15, the three train scenarios no variant had
  won): the caps apply whatever the band, at outage_z at most, with outage_terminal_rel.
* ``outage_terminal_w``: an absolute end-buffer value once outage-prone; ``outage_rel``: a rate below
  outage_rel x the session median also marks the session outage-prone (a deep drop on any link type).
* ``band_start_free``: the first N decisions count as outside the band (d15: on fast links the caps bound
  before the link could be classified).
* ``floor_q``, ``floor_margin_s``: worst-case drain guard; a rung is fetched only if it would download
  within the buffer (minus a margin) at the floor_q quantile of the session's link rates.
* ``few_switch``: plans over cfg.horizon segments with at most few_switch rung changes (long, smooth plans).
* ``recover_buf``: after a stalled segment, the lowest rung until the buffer is back to recover_buf s.
* ``arm_buf``, ``arm_drop``, ``armed_terminal_rel``: the session caps act only once the session has shown
  risk (d6: every check the capped variants failed beyond the uncapped v3 recipe was on a link that rarely
  stalls, where the cap only cost bitrate). The caps arm when the buffer falls below arm_buf seconds
  during playback, when a measured segment rate falls below arm_drop x the previous one, or at the first
  stall; until then the planner is v3's, with terminal_rel; once armed, armed_terminal_rel. Both triggers
  are observed by the player; with both off (0) the session is armed from the start (v4 as before).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
from numpy.typing import NDArray

from abr.config import REAL_TIME_PLAYBACK, LadderConfig
from abr.policy.base import State
from abr.policy.riskctl import CUM_GRID_S, CapacityPredictor
from abr.policy.riskctl2 import CELL_NAMES
from abr.policy.riskctl3 import PlanCellRiskMPC, PlanConfig


@dataclass(frozen=True)
class SessionConfig(PlanConfig):
    """v3 settings plus the session-level stall control."""

    clean_z: float = 1e9          # level cap until the session's first stall (1e9: off, v3 exactly)
    clean_z_cells: tuple[float, ...] = ()   # per-cell caps in CELL_NAMES order (empty: clean_z everywhere)
    event_w: float = 0.0          # planning cost of a stall onset, Mb/s (0: v3 exactly)
    clean_event_w: float = -1.0   # onset cost while the session is clean (< 0: event_w)
    recourse_min_buf: float = 0.0
    clean_open_loop: bool = False
    stall_z: float = 1e9          # level cap after the first stall (1e9: off)
    fast_free: float = 0.0        # caps lifted at a recent rate >= fast_free x top rung (0: off)
    low_sw_w: float = -1.0        # switch weight in the low-level cell (< 0: sw_w)
    slow_free: float = 0.0        # caps lifted while the recent rate < slow_free Mb/s (0: off)
    slow_terminal_rel: float = -1.0   # terminal_rel while the link is slow (slow_free; < 0: unchanged)
    fast_terminal_rel: float = -1.0   # terminal_rel while the link is fast (fast_free; < 0: unchanged)
    recover_buf: float = 0.0      # after a stalled segment: lowest rung until the buffer is back to this (s; 0: off)
    band_rtt_correct: bool = False   # band rates corrected for the request round trip: size / (download - rtt)
    outage_kbps: float = 0.0      # a measured rate below this marks the session as outage-prone (0: off)
    outage_z: float = 1e9         # level cap once outage-prone, whatever the band (1e9: no extra cap)
    outage_terminal_rel: float = -1.0   # end-buffer value once outage-prone (< 0: unchanged)
    outage_terminal_w: float = 0.0      # extra ABSOLUTE end-buffer value once outage-prone (Mb/s per s of buffer)
    outage_rel: float = 0.0       # also outage-prone when a rate falls below outage_rel x the session median (0: off)
    outage_rel_band_only: bool = False   # the relative rule applies only while the link is inside the band
    outage_z_slow: float = 1e9    # level cap once outage-prone on a slow link (1e9: none)
    band_start_free: int = 0      # the first N decisions count as outside the band (no cap before the link is known)
    floor_q: float = 0.0          # worst-case drain guard: rate quantile of this session's link rates (0: off)
    floor_margin_s: float = 0.0   # the next segment must download at that rate within buffer - margin
    few_switch: int = 0           # > 0: plans over cfg.horizon segments with at most this many rung changes
    q_log_w: float = 0.0          # plan value adds q_log_w * ln(rate / lowest rate) per segment (0: off)
    cvar_w: float = 0.0           # share of the scenario weight moved to the lower tail (riskctl.scenario_weights; 0: off)
    cvar_beta: float = 0.25       # the lower tail: forecast quantiles TAUS <= cvar_beta
    band_window: int = 5          # segments whose median rate decides fast_free / slow_free (0: whole session)
    free_after_stall: bool = True  # False: slow_free and fast_free stop applying after the session's first stall
    arm_buf: float = 0.0          # caps arm once the buffer < arm_buf s during playback (0: off)
    arm_drop: float = 0.0         # caps arm once a segment rate < arm_drop x the previous one (0: off)
    armed_terminal_rel: float = -1.0   # terminal_rel once armed (< 0: terminal_rel)


def few_switch_sequences(n_rungs: int, horizon: int, max_step: int, max_switch: int) -> NDArray[Any]:
    """Every rung plan over ``horizon`` segments with at most ``max_switch`` changes, each within max_step.

    d23: on steady 2 to 5 Mb/s links the controller ties BOLA in stall-free sessions because it switches
    more (1.8 per session) for little extra bitrate; a 5-segment plan cannot see a low-switch cycle of
    holding a high rung while the buffer drains and a low one while it refills. Plans with few switches
    reach 10 segments at about the cost of today's 5-segment family.
    """
    out: list[list[int]] = []

    def grow(seq: list[int], switches: int) -> None:
        if len(seq) == horizon:
            out.append(seq)
            return
        last = seq[-1]
        grow(seq + [last], switches)
        if switches < max_switch:
            for r in range(max(0, last - max_step), min(n_rungs, last + max_step + 1)):
                if r != last:
                    grow(seq + [r], switches + 1)

    for r0 in range(n_rungs):
        grow([r0], 0)
    return np.asarray(out, dtype=np.int64)


class SessionRiskMPC(PlanCellRiskMPC):
    """The v3 planner with the session-level stall control."""

    def __init__(self, predictor: CapacityPredictor, ladder: LadderConfig, cfg: SessionConfig | None = None,
                 name: str = "rcabr_v4") -> None:
        super().__init__(predictor, ladder, cfg or SessionConfig(), name=name)
        c: SessionConfig = self.cfg     # type: ignore[assignment]
        if c.few_switch > 0:
            self._seqs = few_switch_sequences(ladder.n_rungs, c.horizon, c.max_step, c.few_switch)

    def reset(self) -> None:
        """v3's reset; a new session starts unarmed when an arming trigger is configured."""
        super().reset()
        cfg: SessionConfig = self.cfg     # type: ignore[assignment]
        self._armed = not (cfg.arm_buf > 0 or cfg.arm_drop > 0)
        self._recovering = False
        self._own_sizes: list[float] = []
        self._outage = False
        self._n_dec = 0
        self._sess_rates: list[float] = []

    def _is_armed(self) -> bool:
        """Session caps active: always without triggers, else after a trigger or the first stall."""
        return bool(getattr(self, "_armed", True)) or not self._clean()

    def _free(self) -> bool:
        """The recent link rate is outside the band where the caps act (fast_free, slow_free)."""
        cfg: SessionConfig = self.cfg     # type: ignore[assignment]
        if getattr(self, "_outage", False):
            return False
        if cfg.band_start_free > 0 and getattr(self, "_n_dec", 0) <= cfg.band_start_free:
            return True
        if not cfg.free_after_stall and not self._clean():
            return False
        return bool(getattr(self, "_fast", False) or getattr(self, "_slow", False))

    def _clean(self) -> bool:
        """No played segment of this session has stalled yet."""
        return not any(self.losses)

    def decide(self, state: State) -> int:
        """v3's decision; first records whether the link is fast enough to lift the caps."""
        cfg: SessionConfig = self.cfg     # type: ignore[assignment]
        hist = [x for x in state.throughput_history_kbps if x > 0]
        top = float(self._lad.bitrates_kbps[-1])
        # The policy keeps its own record of this session's link rates: the state carries only a short window
        # of measurements, so a "session" median over it was a recent median (d16: fast 5G links capped on
        # up to half of their decisions). At each decision the newest measurement belongs to the segment
        # this policy chose last time, whose size it knows, so it can also be corrected for the round trip.
        if hist and getattr(self, "_n_dec", 0) >= 1 and len(getattr(self, "_own_sizes", [])) >= 1:
            tp = hist[-1]
            if cfg.band_rtt_correct:
                size = self._own_sizes[-1]
                transfer = size / max(tp, 1e-9) - state.rtt_ms / 1000.0
                tp = size / transfer if transfer > 1e-3 else size / 1e-3
            self._sess_rates = [*getattr(self, "_sess_rates", []), tp]
        rates = getattr(self, "_sess_rates", None) or hist
        recent = rates[-cfg.band_window:] if cfg.band_window > 0 else rates
        med = float(np.median(recent)) if recent else 0.0
        self._fast = bool(cfg.fast_free > 0 and recent and med >= cfg.fast_free * top)
        self._slow = bool(cfg.slow_free > 0 and recent and med < cfg.slow_free * 1000.0)
        if cfg.outage_kbps > 0 and hist and hist[-1] < cfg.outage_kbps:
            self._outage = True
            self._armed = True
        in_band = not (self._fast or self._slow)
        if (cfg.outage_rel > 0 and hist and len(rates) >= 5 and hist[-1] < cfg.outage_rel * float(np.median(rates))
                and (in_band or not cfg.outage_rel_band_only)):
            self._outage = True
            self._armed = True
        self._n_dec = getattr(self, "_n_dec", 0) + 1
        if not getattr(self, "_armed", True):
            if cfg.arm_buf > 0 and state.playing and state.buffer_s < cfg.arm_buf:
                self._armed = True
            if cfg.arm_drop > 0 and len(hist) >= 2 and hist[-1] < cfg.arm_drop * hist[-2]:
                self._armed = True
        rung = super().decide(state)
        pend = getattr(self, "_pending", None)
        if pend is not None:
            self._own_sizes = [*getattr(self, "_own_sizes", []), float(pend[0])]
        return rung

    def _table_at(self, table: NDArray[Any], z: float) -> NDArray[Any]:
        """The level used by the action, capped while the session is clean (and after it, by stall_z)."""
        cfg: SessionConfig = self.cfg     # type: ignore[assignment]
        if self._free() or not self._is_armed():
            return super()._table_at(table, z)
        if not self._clean():
            z = min(z, float(cfg.stall_z))
        else:
            cap = float(cfg.clean_z)
            cell = getattr(self, "_cur_cell", None)
            if cfg.clean_z_cells and cell in CELL_NAMES:
                cap = float(cfg.clean_z_cells[CELL_NAMES.index(cell)])
            z = min(z, cap)
        if getattr(self, "_outage", False):
            z = min(z, float(cfg.outage_z))
            if getattr(self, "_slow", False):
                z = min(z, float(cfg.outage_z_slow))
        return super()._table_at(table, z)

    def _plan_chance(self, rates: NDArray[Any], safe_rate: NDArray[Any], state: State, seg_index: int) -> int:
        """v3's plan, except while recovering from a stall: the lowest rung until the buffer refills.

        A stall means the link has just failed to deliver; fetching large segments into it lengthens the
        stall (d13: Irish 4G and 3G train stalls lasted longer than BOLA's, which refills at a low rung).
        Choosing a lower rung never raises the stall risk, so every bound of v1 to v3 still holds.
        """
        cfg: SessionConfig = self.cfg     # type: ignore[assignment]
        if cfg.recover_buf > 0:
            if self.losses and self.losses[-1] > 0:
                self._recovering = True
            if getattr(self, "_recovering", False):
                if state.buffer_s >= cfg.recover_buf:
                    self._recovering = False
                else:
                    return 0
        rung = super()._plan_chance(rates, safe_rate, state, seg_index)
        if cfg.floor_q > 0 and state.playing and len(getattr(self, "_sess_rates", [])) >= 5:
            # d19: on 1.5 to 5 Mb/s links the deficit to BOLA is stall LENGTH: a large segment in flight when
            # the link collapses. Fetch a rung only if it would still arrive within the buffer at a
            # pessimistic rate, the floor_q quantile of this session's own link rates (a lower rung is
            # always allowed, so no stall bound is weakened).
            floor = max(float(np.quantile(self._sess_rates, cfg.floor_q)), 1.0)
            budget = state.buffer_s - cfg.floor_margin_s - state.rtt_ms / 1000.0
            col = seg_index % self._sizes.shape[1]
            while rung > 0 and float(self._sizes[rung, col]) / floor > budget:
                rung -= 1
        return rung

    def _plan_core(self, rates: NDArray[Any], safe_rate: NDArray[Any], state: State, seg_index: int) -> int:
        """v3's plan; the recourse is switched off below recourse_min_buf."""
        cfg: SessionConfig = self.cfg     # type: ignore[assignment]
        if state.buffer_s < float(cfg.recourse_min_buf) or (cfg.clean_open_loop and self._clean()):
            return super(PlanCellRiskMPC, self)._plan_chance(rates, safe_rate, state, seg_index)   # open loop
        return super()._plan_core(rates, safe_rate, state, seg_index)

    def _rollout(self, mean_rate: NDArray[Any], state: State, seg_index: int) -> tuple[NDArray[Any], NDArray[Any]]:
        """v3's rollout (riskctl3) with the stall-onset cost."""
        cfg: SessionConfig = self.cfg     # type: ignore[assignment]
        sw_w = float(cfg.sw_w)
        if cfg.low_sw_w >= 0 and getattr(self, "_cur_cell", None) == "low_level":
            sw_w = float(cfg.low_sw_w)
        gamma = float(cfg.stall_gamma)
        q_log = float(cfg.q_log_w)
        ev_w = float(cfg.event_w)
        if self._clean() and cfg.clean_event_w >= 0:
            ev_w = float(cfg.clean_event_w)
        lad = self._lad
        s_grid = np.concatenate([[0.0], CUM_GRID_S])
        c_grid = np.concatenate([[0.0], np.maximum.accumulate(CUM_GRID_S * mean_rate)])
        tail_rate = max(float(mean_rate[-1]), 1.0)

        def cap(t: NDArray[Any]) -> NDArray[Any]:
            inside = np.interp(t, s_grid, c_grid)
            return np.where(t > s_grid[-1], c_grid[-1] + (t - s_grid[-1]) * tail_rate, inside)

        def inv(c: NDArray[Any]) -> NDArray[Any]:
            cg = c_grid + np.arange(len(c_grid)) * 1e-6
            inside = np.interp(c, cg, s_grid)
            return np.where(c > cg[-1], s_grid[-1] + (c - cg[-1]) / tail_rate, inside)

        seqs = self._seqs
        n = len(seqs)
        seg = lad.segment_duration_s
        rtt = state.rtt_ms / 1000.0
        t = np.zeros(n)
        buf = np.full(n, state.buffer_s)
        playing = np.full(n, state.playing)
        last_q = np.full(n, self._q[state.last_rung])
        val = np.zeros(n)
        tot_stall = np.zeros(n)
        for h in range(cfg.horizon):
            r = seqs[:, h]
            size = self._sizes[r, (seg_index + h) % self._sizes.shape[1]]
            if REAL_TIME_PLAYBACK:
                wait = np.where(playing, np.maximum(0.0, buf + seg - lad.buffer_cap_s), 0.0)
                t = t + wait
                buf = buf - wait
            start = t + rtt
            dl = inv(cap(start) + size) - t
            was_playing = playing
            stall = np.where(playing, np.maximum(0.0, dl - buf), dl)
            buf = np.where(playing, np.maximum(0.0, buf - dl) + seg, buf + seg)
            buf = np.minimum(buf, lad.buffer_cap_s)
            playing = playing | (buf >= lad.startup_buffer_s)
            q = self._q[r]
            switch = np.abs(q - last_q) if (h > 0 or seg_index > 0) else np.zeros(n)
            onset = (was_playing & (stall > 1e-6)).astype(np.float64)
            val += q + q_log * np.log(q / self._q[0]) - gamma ** h * (cfg.mu * stall + ev_w * onset) - sw_w * switch
            tot_stall += np.where(was_playing, stall, 0.0)
            last_q = q
            t = t + dl
        val += cfg.terminal_w * buf
        r_h = min(float(np.interp(seg * cfg.horizon, CUM_GRID_S, mean_rate)) / 1000.0, float(self._q[-1]))
        hb = float(cfg.hold_bonus) + float(cfg.hold_rel) * r_h
        if hb > 0 and seg_index > 0 and (not cfg.hold_cells or getattr(self, "_cur_cell", None) in cfg.hold_cells):
            val += hb * (seqs[:, 0] == state.last_rung)
        rel = float(cfg.terminal_rel)
        if cfg.armed_terminal_rel >= 0 and self._is_armed() and not self._free():
            rel = float(cfg.armed_terminal_rel)
        if cfg.slow_terminal_rel >= 0 and getattr(self, "_slow", False) and self._free():
            rel = float(cfg.slow_terminal_rel)
        if cfg.fast_terminal_rel >= 0 and getattr(self, "_fast", False) and self._free():
            rel = float(cfg.fast_terminal_rel)
        if cfg.outage_terminal_rel >= 0 and getattr(self, "_outage", False):
            rel = float(cfg.outage_terminal_rel)
        val += rel * r_h * buf
        if cfg.outage_terminal_w > 0 and getattr(self, "_outage", False):
            # relative to the link the buffer value vanishes on slow links (d17: 3G train sessions stayed bold
            # after an outage); an absolute value per second of buffer keeps it there
            val += float(cfg.outage_terminal_w) * buf
        return val, tot_stall
