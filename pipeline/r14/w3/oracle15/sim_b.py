"""sim_b: an immutable-state port of sim15._simulate15 for the 'svc' family (one consultation per NEW segment, replacement requests never abandoned),
used by the search oracle B.  Options fixed to the cand15 screen configuration: replace ON, abandon block ON, qc_delay_s 0.36, overhead 0, fetch rule =
the player rule A1 wrapped by physics v5 (penalized(fetch_a1, 0.5)).

The loop body of sim15 (one iteration = one media request) is copied statement by statement into ``_iterate``; ``advance(S, rung)`` runs the iterations that follow ONE
decision for new segment nmax+1 (the replacement requests of an up-switch, then the new segment) and returns a new immutable state, so cloning is exact by
construction; test_sim_b.py checks the port against sim15 itself (scripted rung sequences, bit for bit on the Session fields).
"""
from __future__ import annotations

import sys
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(W3 / "cand15"), str(W3 / "sim15"), str(W3 / "sim14")]

SAFE_FACTOR = 1.5
ABANDON_LOAD_S = 10.0
QC_DELAY_S = 0.36


@dataclass(frozen=True)
class St:
    t: float = 0.0
    buf: float = 0.0
    playing: bool = False
    last: int = 0
    nmax: int = -1
    ptr: int = 0
    abandon_until: float = -1e18
    pending: float = 0.0
    t_last_new: float = 0.0
    startup: float = 0.0
    abandons: int = 0
    capped: int = 0
    final: tuple = ()
    last_dl: tuple = ()

    def key(self) -> tuple:
        return (self.t, self.buf, self.playing, self.last, self.nmax, self.ptr, self.abandon_until, self.pending, self.final, self.last_dl)


@dataclass(frozen=True)
class Info:
    """What one decision produced (for the new segment idx)."""
    idx: int
    rung: int               # delivered rung of the new segment
    pre_buffer: float       # buffer at the iteration that fetched the new segment (sim15 buffers[])
    dl_s: float             # download time of the new segment
    rebuf: float            # stall charged to the new segment (rebuf[idx] of sim15: its own + pending replacement stalls)
    startup_inc: float      # startup delay added (while not playing)
    n_requests: int         # media requests of this decision (1 + replacements)
    redo_kbit: float = 0.0  # kbit of the replacement requests of this decision
    total_kbit: float = 0.0 # kbit of all media requests of this decision (abandonment partials not counted, as sim15)


class Env:
    """Window-independent constants + window trace."""

    def __init__(self, trace: Any, K: int = 50) -> None:
        import ladder14 as L
        from abr.config import Config
        from abr.eval import abandon
        from abr.eval.physics5 import penalized
        from abr.eval.simulator import REAL_TIME_PLAYBACK
        self.trace, self.K = trace, K
        self.ladder = Config().ladder
        self.L = L
        self.seg = self.ladder.segment_duration_s
        self.n = self.ladder.n_rungs
        self.startup_buf = self.ladder.startup_buffer_s
        self.fetch = penalized(abandon.fetch_a1, 0.5)
        self.rt = REAL_TIME_PLAYBACK
        self.sizes = [[float(self.ladder.real_sizes[r][i % len(self.ladder.real_sizes[r])]) for r in range(self.n)] for i in range(K)]
        self.vmaf = [[float(L.VMAF[r][i % len(L.VMAF[r])]) for r in range(self.n)] for i in range(K)]

    def init_state(self) -> St:
        return St(final=(-1,) * self.K, last_dl=(-1,) * self.K)


def _iterate(E: Env, S: St, cached: int, first: bool, fs: bool = True) -> tuple[St, dict[str, Any]]:
    from abr.eval.simulator import _download, _sample_at
    seg, n, K = E.seg, E.n, E.K
    t, buf, playing, last = S.t, S.buf, S.playing, S.last
    rung = max(0, min(n - 1, cached))
    pre_buffer = buf
    cap = E.L.target_s(last, n) + seg
    if E.rt and playing and buf + seg > cap:                       # idle until the buffer is under its target
        w = buf + seg - cap
        t += w
        buf -= w
    if not first and rung > last and t < S.abandon_until:         # ABANDON_LOAD refuses an increase
        rung = last
    idx = S.ptr
    if fs and not first and rung > last and playing:               # StreamProcessor._prepareForFastQualitySwitch (fs False: R15 N3, ML-set fastSwitchEnabled off)
        pos = seg * (S.nmax + 1) - buf
        safe = SAFE_FACTOR * seg
        cov = int((pos + safe) // seg)
        if 0 <= cov <= S.nmax and S.last_dl[cov] < rung and buf >= safe:
            idx = cov
    assert idx < K, idx
    is_new = idx == S.nmax + 1
    assert idx <= S.nmax + 1
    qc_stall = 0.0
    if not first and rung != last:                                 # dead time of a quality change
        t += QC_DELAY_S
        if playing:
            qc_stall = max(0.0, QC_DELAY_S - buf)
            buf = max(0.0, buf - QC_DELAY_S)
    sample = _sample_at(E.trace, t)
    row_sizes = E.sizes[idx]
    size_kbit = row_sizes[rung]
    rtt_s = sample.rtt_ms / 1000.0
    abandoned = False
    capped_inc = 0
    abandon_until = S.abandon_until
    t_req = t
    f_rung = rung
    if is_new:
        f = E.fetch(E.trace, t, rung, row_sizes, rtt_s, seg, buf, playing, E.rt)
        f_rung, abandoned, capped, dl_s = f.rung, f.abandoned, f.capped, f.time_s
        size_kbit = row_sizes[f_rung]
        if abandoned:
            abandon_until = t_req + f.wasted_s + ABANDON_LOAD_S
        capped_inc = int(capped)
    else:
        dl_s, _capped = _download(E.trace, t, size_kbit, rtt_s)
    rung = f_rung
    t += dl_s
    was_playing = playing
    nmax, t_last_new, startup, pending = S.nmax, S.t_last_new, S.startup, S.pending
    final, last_dl = list(S.final), list(S.last_dl)
    rebuffer = 0.0
    startup_inc = 0.0
    if is_new:
        if not playing:
            rebuffer = 0.0
            buf = min(cap, buf + seg)
            if buf >= E.startup_buf:
                playing = True
        else:
            rebuffer = max(0.0, dl_s - buf) + qc_stall
            buf = min(cap, max(0.0, buf - dl_s) + seg)
        final[idx] = rung
        last_dl[idx] = rung
        nmax = idx
        t_last_new = t
    else:
        rebuffer = max(0.0, dl_s - buf) + qc_stall                 # tail is never true for svc arms here
        buf = max(0.0, buf - dl_s)
        pos_end = seg * (nmax + 1) - buf
        last_dl[idx] = rung
        if pos_end <= seg * idx + 1e-9:
            final[idx] = rung
    last = rung
    ptr = idx + 1
    info = {"size_kbit": size_kbit, "is_new": is_new, "idx": idx, "pre_buffer": pre_buffer, "dl_s": dl_s, "rebuffer": rebuffer, "rung": rung}
    if is_new:
        if not was_playing:
            startup += dl_s
            startup_inc = dl_s
        info["rebuf_charged"] = rebuffer + pending
        pending = 0.0
    else:
        pending += rebuffer
    S2 = St(t=t, buf=buf, playing=playing, last=last, nmax=nmax, ptr=ptr, abandon_until=abandon_until, pending=pending, t_last_new=t_last_new,
            startup=startup, abandons=S.abandons + int(abandoned), capped=S.capped + capped_inc, final=tuple(final), last_dl=tuple(last_dl))
    info["startup_inc"] = startup_inc
    return S2, info


def advance(E: Env, S: St, choice: int, fs: bool = True) -> tuple[St, Info]:
    """One decision (rung ``choice`` for new segment S.nmax+1) and everything dash.js does until that segment is delivered."""
    first = S.nmax < 0
    nreq, redo, tot = 0, 0.0, 0.0
    while True:
        S, inf = _iterate(E, S, choice, first, fs)
        nreq += 1
        tot += inf["size_kbit"]
        if inf["is_new"]:
            return S, Info(idx=inf["idx"], rung=inf["rung"], pre_buffer=inf["pre_buffer"], dl_s=inf["dl_s"], rebuf=inf["rebuf_charged"],
                           startup_inc=inf["startup_inc"], n_requests=nreq, redo_kbit=redo, total_kbit=tot)
        redo += inf["size_kbit"]
        first = False
