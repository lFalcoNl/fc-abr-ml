"""The time-weighted "copy on screen" rule (panel item 2), as a pure function.  Development only; stdlib only.

RULE.  For every segment index k, every copy c of k that was downloaded has an arrival wall time a_c (the end of its transfer).  The playhead
pos(t) is the media position shown at wall time t (flat during a stall, slope 1 while playing).  Segment k is on screen while the media
position is in [k*seg, (k+1)*seg).  The copy on screen at media position p is the copy that had ARRIVED by the wall instant at which the
playhead is at p, and if several had arrived, the one that arrived last (a later download overwrites the earlier one in the buffer).  So:
  * p_c = clip(pos(a_c), k*seg, (k+1)*seg) is the media position at which copy c takes over;
  * copy c covers the media interval [p_c, p_next) where p_next is the takeover position of the next copy by arrival time (or (k+1)*seg);
  * a replacement that arrives while the playhead is inside the segment covers only the remaining part of it;
  * a copy that arrives after the segment has finished displaying (pos(a_c) >= (k+1)*seg) covers nothing and counts for nothing;
  * a copy that arrives before the segment is reached takes over at its start (p_c = k*seg).
The weight of a copy is its display time in MEDIA seconds (shown seconds of the segment; the time the playhead stands still in a stall is not
shown time of any copy: the stall itself is scored as rebuffering).  Per segment the result is {rung: seconds shown}, summing to seg; per-segment
VMAF / bitrate / P.1203 inputs are the display-time-weighted average over these shares (see score15.py).  Seconds of the segment shown before
any copy had arrived (impossible in a session whose segment arrived before it was needed) are reported under the key None.

Input:  copies[k]   list of (rung, arrival_wall_t_s) for index k, any order (sorted here by arrival; ties keep the list order = request order);
        playhead    list of (wall_t_s, media_pos_s) breakpoints, wall time non-decreasing, linear between them, flat or slope 1 only; position is 0
                    before the first breakpoint and grows with slope 1 after the last one (the buffered media plays out; no more stalls);
        seg_s       segment duration (2.0).
Output: list (index k) of dicts {rung or None: shown seconds}, dict order = takeover order.
"""
from __future__ import annotations

from bisect import bisect_right
from collections.abc import Sequence

EPS = 1e-9


def playhead_pos(playhead: Sequence[tuple[float, float]], t: float) -> float:
    """Media position shown at wall time t (0 before the first breakpoint; slope 1 after the last one)."""
    if not playhead or t < playhead[0][0]:
        return 0.0
    ts = [x[0] for x in playhead]
    j = bisect_right(ts, t) - 1                                   # last breakpoint with time <= t
    t0, p0 = playhead[j]
    if j + 1 >= len(playhead):
        return p0 + (t - t0)
    t1, p1 = playhead[j + 1]
    return p0 + (p1 - p0) * (t - t0) / (t1 - t0) if t1 - t0 > EPS else p1


def onscreen_shares(copies: Sequence[Sequence[tuple[int, float]]], playhead: Sequence[tuple[float, float]], seg_s: float = 2.0) -> list[dict[int | None, float]]:
    out: list[dict[int | None, float]] = []
    for k, cs in enumerate(copies):
        lo, hi = k * seg_s, (k + 1) * seg_s
        order = sorted(range(len(cs)), key=lambda i: (cs[i][1], i))          # by arrival, ties by request order
        pts = [(min(max(playhead_pos(playhead, cs[i][1]), lo), hi), cs[i][0]) for i in order]
        sh: dict[int | None, float] = {}
        if not pts or pts[0][0] > lo + EPS:
            sh[None] = (pts[0][0] if pts else hi) - lo                         # nothing had arrived yet (diagnostic; 0 in a consistent session)
        for n, (p, r) in enumerate(pts):
            end = pts[n + 1][0] if n + 1 < len(pts) else hi
            d = end - max(p, lo)
            if d > EPS:
                sh[r] = sh.get(r, 0.0) + d
        out.append(sh)
    return out


def dominant(shares: dict[int | None, float]) -> int:
    """The rung with the most shown time (the earlier takeover wins a tie, as W1's max() over the slices)."""
    best, bv = None, -1.0
    for r, v in shares.items():
        if r is not None and v > bv:
            best, bv = r, v
    assert best is not None, shares
    return best


def timeline(shares: Sequence[dict[int | None, float]]) -> list[tuple[int, float]]:
    """Rung shown over display time, consecutive equal rungs merged: [(rung, shown seconds)] in display order."""
    seq: list[tuple[int, float]] = []
    for sh in shares:
        for r, v in sh.items():
            if r is None:
                continue
            if seq and seq[-1][0] == r:
                seq[-1] = (r, seq[-1][1] + v)
            else:
                seq.append((r, v))
    return seq


def last_download(copies: Sequence[Sequence[tuple[int, float]]]) -> list[int]:
    """Sensitivity A (the browser scorer's current rule, cta2066.played_segments): the last downloaded copy, whenever it arrived."""
    return [max(((a, i, r) for i, (r, a) in enumerate(c)))[2] for c in copies]


def wall_reach(playhead: Sequence[tuple[float, float]], m: float) -> float:
    """First wall time at which the playhead reaches media position m (stall-free before; for m inside a stall: the stall's start). = W1 wall(m)."""
    if not playhead or m <= EPS:
        return playhead[0][0] if playhead else 0.0
    for (t0, p0), (t1, p1) in zip(playhead, playhead[1:]):
        if p1 > p0 + EPS and p0 - EPS <= m <= p1 + EPS:             # a playing piece containing m (the earliest one: a stall at m is not included)
            return t0 + (m - p0) * (t1 - t0) / (p1 - p0)
    t, p = playhead[-1]
    return t + (m - p)


def strict_in_time(copies: Sequence[Sequence[tuple[int, float]]], playhead: Sequence[tuple[float, float]], seg_s: float = 2.0) -> list[int]:
    """Sensitivity B (W1 'strict'): the latest copy that had arrived when the playhead reached the segment start (arrival <= wall_reach(start) + 1 us);
    if none had, the first copy.  No mid-segment credit.  (A copy arriving during a stall that sits exactly at the segment start does not count.)"""
    out = []
    for k, cs in enumerate(copies):
        t_lo = wall_reach(playhead, k * seg_s)
        ok = sorted((a, i, r) for i, (r, a) in enumerate(cs) if a <= t_lo + 1e-6)
        out.append(ok[-1][2] if ok else cs[0][0])
    return out
