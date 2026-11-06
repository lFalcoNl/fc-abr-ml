"""The planner's search, vectorised over scenario paths and first rungs (``planner.engine = "batch"``).

It computes exactly what :class:`fcabr.planner.Search` computes, for every (path, first rung) pair at once. Each array
element follows the same IEEE operations in the same order as the scalar code (:mod:`fcabr.player_model`,
:mod:`fcabr.ttp`, :mod:`fcabr.objective`), so the values are bit-identical (tests/test_batch.py). It covers the
configuration the R14 pick and its R15 levers use: beam 1, the ``never`` abandonment rule (every request completes),
the ``vmaf_stall`` objective, capacity paths on a 1-s tick; and the R15 levers fastSwitch off for the first request
(N3, ``values(..., fast_switch=False)``), the kbit prices (N3c-B/B2) and the switch cost on every continuation switch
(N8, ``switch_table``).

Transfers. A request drains the path tick by tick: ``remaining -= capacity`` per full tick, finishing inside the tick
where the capacity covers what remains. ``np.subtract.accumulate`` over a chunk of ticks performs exactly these
sequential subtractions, so long transfers through outages cost one array operation per chunk, not one per tick.

Sums. The scalar objective sums VMAF with Python's ``sum`` (Neumaier-compensated for floats since CPython 3.12);
the batch sum reproduces that algorithm.

Continuations. Every element evaluates all of its candidate rungs (hold and each change of at most ``jump``, clamped;
repeated candidates included) and keeps the first best: the scalar search de-duplicates repeated candidates, which
does not change its first-best choice.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray

from fcabr.config import ObjectiveConfig, PlannerConfig, PlayerConfig
from fcabr.media import Media
from fcabr.planner import SwitchTable
from fcabr.player_model import ModelState
from fcabr.ttp import MAX_DOWNLOAD_S

type F64 = NDArray[np.float64]
type I64 = NDArray[np.int64]
type B8 = NDArray[np.bool_]
CHUNK = 16  # full ticks drained per array operation


def _transfer(kbps: F64, pidx: I64, t0: F64, size: F64, rtt_s: float, capped_end: bool) -> F64:
    """Duration of each request (``ttp.deliver`` if ``capped_end`` else ``ttp.transfer_time``)."""
    n_ticks = kbps.shape[1]
    t = t0 + rtt_s
    rem = size.copy()
    out = np.empty_like(t0)
    # first, possibly partial, tick (dt = time to the tick's end)
    i = np.floor(t)
    tick_end = i + 1.0
    bw = kbps[pidx, i.astype(np.int64) % n_ticks]
    dt = np.maximum(1e-6, tick_end - t)
    fin = bw * dt >= rem
    t_new = np.where(fin, t + rem / bw, tick_end)
    rem = np.where(fin, 0.0, rem - bw * dt)
    capped = t_new - t0 > MAX_DOWNLOAD_S
    stop = fin | capped | (rem <= 1e-9)
    out[stop] = _result(t0[stop], t_new[stop], capped[stop], capped_end)
    act = np.flatnonzero(~stop)
    t_act, rem_act = t_new[act], rem[act]
    while act.size:
        # full ticks from the integer time t_act: capacity c_j, remaining before tick j = seq[:, j]
        cols = (t_act.astype(np.int64)[:, None] + np.arange(CHUNK)) % n_ticks
        cap = kbps[pidx[act][:, None], cols]
        seq = np.subtract.accumulate(np.concatenate([rem_act[:, None], cap], axis=1), axis=1)
        before = seq[:, :CHUNK]
        starts = t_act[:, None] + np.arange(CHUNK, dtype=np.float64)
        fin_j = cap >= before
        t_after = np.where(fin_j, starts + before / cap, starts + 1.0)
        cap_j = t_after - t0[act][:, None] > MAX_DOWNLOAD_S
        empty_j = before <= 1e-9  # the transfer ended exactly at a tick boundary before tick j
        stop_j = fin_j | cap_j | empty_j
        hit = stop_j.any(axis=1)
        j = np.argmax(stop_j, axis=1)
        rows = np.flatnonzero(hit)
        jr = j[rows]
        ended = empty_j[rows, jr]
        t_end = np.where(ended, starts[rows, jr], t_after[rows, jr])
        c_end = ~ended & cap_j[rows, jr]
        out[act[rows]] = _result(t0[act[rows]], t_end, c_end, capped_end)
        keep = np.flatnonzero(~hit)
        act, t_act, rem_act = act[keep], t_act[keep] + float(CHUNK), seq[keep, CHUNK]
    return out


def _result(t0: F64, t_end: F64, capped: B8, capped_end: bool) -> F64:
    if not capped_end:
        return t_end - t0
    return np.where(capped, (t0 + MAX_DOWNLOAD_S) - t0, t_end - t0)


@dataclass
class _Batch:
    """Player states of many rollouts (one row per element)."""

    t: F64
    buf: F64
    playing: B8
    last: I64
    nmax: I64
    ptr: I64
    lock: F64
    pending: F64
    final: I64
    last_dl: I64
    pidx: I64

    def take(self, idx: I64) -> _Batch:
        return _Batch(*(getattr(self, f)[idx] for f in self.__dataclass_fields__))


class BatchSearch:
    """Values of every first rung on every path, for one decision."""

    def __init__(
        self,
        media: Media,
        player: PlayerConfig,
        planner: PlannerConfig,
        objective: ObjectiveConfig,
        switch_table: SwitchTable | None = None,
    ) -> None:
        self.player, self.planner, self.obj = player, planner, objective
        self.table = switch_table.db if planner.switch_cost_in_rollout and switch_table is not None else None
        self.seg, self.n, self.k_max = media.segment_s, media.n_rungs, player.n_segments
        self.sizes = np.asarray([media.size_row(i) for i in range(self.k_max)], float)
        self.vmaf = np.asarray([media.vmaf_row(i) for i in range(self.k_max)], float)
        steps = [d for a in range(1, planner.jump + 1) for d in (-a, a)]
        self.offsets = np.asarray([0, *steps], np.int64)

    # ---- the player model, vectorised (fcabr.player_model.PlayerModel._request) ---------------------------------
    def _advance(
        self, b: _Batch, choice: I64, kbps: F64, rtt_s: float, fast_switch: bool = True
    ) -> tuple[_Batch, F64, F64, F64, F64]:
        """The states after the decision, and its stall, startup, replacement kbit and total kbit (``Step``)."""
        b = b.take(np.arange(len(b.t)))  # a copy
        m = len(b.t)
        stall, startup, redo, total = np.zeros(m), np.zeros(m), np.zeros(m), np.zeros(m)
        act = np.arange(m)
        while act.size:
            is_new, st, su, size = self._request(b, act, choice[act], kbps, rtt_s, fast_switch)
            stall[act[is_new]] = st[is_new]
            startup[act[is_new]] = su[is_new]
            total[act] = total[act] + size
            act = act[~is_new]
            redo[act] = redo[act] + size[~is_new]
        return b, stall, startup, redo, total

    def _request(
        self, b: _Batch, a: I64, choice: I64, kbps: F64, rtt_s: float, fast_switch: bool
    ) -> tuple[B8, F64, F64, F64]:
        p, seg, n = self.player, self.seg, self.n
        t, buf, playing, last = b.t[a], b.buf[a], b.playing[a], b.last[a]
        nmax, lock, pending = b.nmax[a], b.lock[a], b.pending[a]
        rung = np.clip(choice, 0, n - 1)
        cap = np.where(last == n - 1, p.top_buffer_target_s, p.buffer_target_s) + seg
        wait = playing & (buf + seg > cap)
        w = buf + seg - cap
        t = np.where(wait, t + w, t)
        buf = np.where(wait, buf - w, buf)
        rung = np.where((rung > last) & (t < lock), last, rung)
        idx = b.ptr[a].copy()
        up = (rung > last) & playing
        if fast_switch and up.any():
            pos = seg * (nmax + 1) - buf
            safe = p.safe_factor * seg
            cov = np.floor_divide(pos + safe, seg).astype(np.int64)
            inside = (cov >= 0) & (cov <= nmax)
            dl_cov = b.last_dl[a, np.clip(cov, 0, self.k_max - 1)]
            fs = up & inside & (dl_cov < rung) & (buf >= safe)
            idx = np.where(fs, cov, idx)
        if (idx >= self.k_max).any():
            raise AssertionError("request index beyond the session")
        is_new = idx == nmax + 1
        change = rung != last
        t = np.where(change, t + p.quality_change_s, t)
        qc_stall = np.where(change & playing, np.maximum(0.0, p.quality_change_s - buf), 0.0)
        buf = np.where(change & playing, np.maximum(0.0, buf - p.quality_change_s), buf)
        size = self.sizes[idx, rung]
        dl = np.empty_like(t)
        if is_new.any():
            dl[is_new] = _transfer(kbps, b.pidx[a][is_new], t[is_new], size[is_new], rtt_s, True)
        if (~is_new).any():
            dl[~is_new] = _transfer(kbps, b.pidx[a][~is_new], t[~is_new], size[~is_new], rtt_s, False)
        t = t + dl
        was_playing = playing
        # new segment
        reb_new = np.where(playing, np.maximum(0.0, dl - buf) + qc_stall, 0.0)
        buf_new = np.where(playing, np.minimum(cap, np.maximum(0.0, buf - dl) + seg), np.minimum(cap, buf + seg))
        playing_new = playing | (buf_new >= p.startup_buffer_s)
        # replacement
        reb_rep = np.maximum(0.0, dl - buf) + qc_stall
        buf_rep = np.maximum(0.0, buf - dl)
        lands = seg * (nmax + 1) - buf_rep <= seg * idx + 1e-9
        rows = a
        b.t[rows] = t
        b.buf[rows] = np.where(is_new, buf_new, buf_rep)
        b.playing[rows] = np.where(is_new, playing_new, playing)
        b.last[rows] = rung
        b.ptr[rows] = idx + 1
        b.last_dl[rows, idx] = rung
        set_final = is_new | lands
        b.final[rows[set_final], idx[set_final]] = rung[set_final]
        b.nmax[rows] = np.where(is_new, idx, nmax)
        stall = reb_new + pending
        startup = np.where(was_playing, 0.0, dl)
        b.pending[rows] = np.where(is_new, 0.0, pending + reb_rep)
        return is_new, stall, startup, size

    # ---- objective (fcabr.objective.VmafStall), vectorised --------------------------------------------------------
    def _path_value(self, b: _Batch, lo: int, cost: F64) -> F64:
        nmax = int(b.nmax[0])
        total, comp = np.zeros(len(b.t)), np.zeros(len(b.t))
        for i in range(lo, nmax + 1):  # CPython >= 3.12 sum() of floats: Neumaier compensated summation
            x = self.vmaf[i, b.final[:, i]]
            t = total + x
            comp = comp + np.where(np.abs(total) >= np.abs(x), (total - t) + x, (x - t) + total)
            total = t
        shown = np.where(comp != 0.0, total + comp, total)
        return shown - self.obj.stall_price * cost

    def _charge_kbit(self, value: F64, redo: F64, total: F64) -> F64:
        rk, tk = self.obj.redownload_price_per_kbit, self.obj.total_kbit_price
        if rk:
            value = value - rk * redo
        if tk:
            value = value - tk * total
        return value

    def _score(self, b: _Batch, value: F64) -> F64:
        o = self.obj
        if not o.terminal_value_per_s:
            return value
        if int(b.nmax[0]) >= self.k_max - 1:
            return value + 0.0
        return value + o.terminal_value_per_s * np.minimum(np.maximum(b.buf, 0.0), o.terminal_cap_s)

    # ---- the search ----------------------------------------------------------------------------------------------
    def values(self, paths_kbps: F64, rtt_ms: float, s: ModelState, fast_switch: bool = True) -> F64:
        """(paths, rungs) objective of every first rung on every path from decision state ``s`` (``fast_switch``:
        dash.js fastSwitch for the first request)."""
        n_paths, n, rtt_s = paths_kbps.shape[0], self.n, rtt_ms / 1000.0
        if not np.all(paths_kbps > 1e-9):
            raise ValueError("batch search needs positive path capacities")
        m = n_paths * n
        b = _Batch(
            t=np.full(m, s.t),
            buf=np.full(m, s.buf),
            playing=np.full(m, s.playing),
            last=np.full(m, s.last, np.int64),
            nmax=np.full(m, s.nmax, np.int64),
            ptr=np.full(m, s.ptr, np.int64),
            lock=np.full(m, s.abandon_until),
            pending=np.full(m, s.pending),
            final=np.tile(np.asarray(s.final, np.int64), (m, 1)),
            last_dl=np.tile(np.asarray(s.last_dl, np.int64), (m, 1)),
            pidx=np.repeat(np.arange(n_paths, dtype=np.int64), n),
        )
        first = np.tile(np.arange(n, dtype=np.int64), n_paths)
        lo = max(0, int((self.seg * (s.nmax + 1) - s.buf) // self.seg)) if s.playing else 0
        b, st, su, rd, tb = self._advance(b, first, paths_kbps, rtt_s, fast_switch)
        cost = st + su
        value = self._charge_kbit(self._path_value(b, lo, cost), rd, tb)
        sw = np.zeros(m)
        tab, kappa = self.table, self.planner.switch_cost_per_db
        k = len(self.offsets)
        for _ in range(self.planner.horizon):
            if int(b.nmax[0]) >= self.k_max - 1:
                break
            kids = np.clip(b.last[:, None] + self.offsets[None, :], 0, n - 1).reshape(-1)
            parent = np.repeat(np.arange(m), k)
            pb = b.take(parent)
            cb, st2, su2, rd2, tb2 = self._advance(pb, kids, paths_kbps, rtt_s)
            ccost = cost[parent] + st2 + su2
            cval = self._path_value(cb, lo, ccost)
            csw = sw[parent]
            if tab is not None:  # N8: kappa * |ssim_db[kid][i] - ssim_db[last][i - 1]|, i = the requested index
                i, n_idx = pb.ptr, tab.shape[1]
                d = kappa * np.abs(tab[kids, i % n_idx] - tab[pb.last, (i - 1) % n_idx])
                csw = np.where(kids != pb.last, csw + d, csw)
                cval = cval - csw
            crd, ctb = rd[parent] + rd2, tb[parent] + tb2
            cval = self._charge_kbit(cval, crd, ctb)
            best = np.argmax(self._score(cb, cval).reshape(m, k), axis=1)
            pick = np.arange(m) * k + best
            b, cost, value = cb.take(pick), ccost[pick], cval[pick]
            sw, rd, tb = csw[pick], crd[pick], ctb[pick]
        return self._score(b, value).reshape(n_paths, n)
