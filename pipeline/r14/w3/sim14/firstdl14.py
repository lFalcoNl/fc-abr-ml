"""First-download model for the simulator (applies to EVERY arm; new module, nothing existing edited).

Why: the browser's first segment downloads slower than the simulator's raw link rate (new connection in slow start) and every request has a
time to first byte; W1 logs showed the simulator choosing higher first rungs than dash.js (parity14, 28/40 windows diverged at decision 1).
Calibrated on W1's browser logs of 12 RP13 windows x 5 slots (fit_firstdl14.py, notes14/FIRSTDL.md):
  * time to first byte = TTFB_A + TTFB_B x rtt for every request (replaces the plain rtt of the simulator);
  * the FIRST segment download of a session: TCP slow start from IW = 10 segments of 1460 B, doubling every rtt;
    time after first byte = max(size / bw, r_last x rtt + last flight / bw);  later downloads (keep-alive connection, observed/ideal
    transfer-time ratio median 1.01-1.02 in the logs) are unchanged;
  * STARTUP_OVERHEAD_S: manifest + init + first-frame time added to the first segment's fetch (so the simulator's startup_s is comparable).
install() patches the delivery function everywhere it is bound (abr.eval.abandon._deliver, physics5._deliver, simulator._download) and wraps
player_step to know when segment 0 is being fetched. Idempotent. Call after ladder14.install and before building/using policies.
"""
from __future__ import annotations

from typing import Any

TTFB_A, TTFB_B = 0.0210, 0.769          # fit on 4560 requests (MAE 14 ms), see FIRSTDL.md
IW, MSS = 10, 1460
STARTUP_OVERHEAD_S = 0.393              # median(browser startup - first segment request time) on the 12 calibration windows (fit_firstdl14.py)
_ST: dict[str, Any] = {"first": False, "installed": False}


def ttfb(rtt_s: float) -> float:
    return TTFB_A + TTFB_B * rtt_s


def flights(size_B: float, iw: int = IW) -> tuple[int, float]:
    """(number of full flights before the last one, bytes of the last flight)."""
    cum, r, cw = 0.0, 0, iw * MSS
    while cum + cw < size_B:
        cum += cw
        cw *= 2
        r += 1
    return r, size_B - cum


def t_after_first_byte(size_B: float, bw_kbps: float, rtt_s: float, iw: int = IW) -> float:
    r, last = flights(size_B, iw)
    return max(size_B * 8 / 1000 / bw_kbps, r * rtt_s + last * 8 / 1000 / bw_kbps)


def ss_got_kbit(tau_s: float, bw_kbps: float, rtt_s: float, iw: int = IW) -> float:
    """kbit that slow start has delivered tau seconds after the first byte (flight r is sent at r x rtt and arrives at link rate)."""
    got, r, cw = 0.0, 0, iw * MSS
    while r * rtt_s < tau_s:
        got += min(cw * 8 / 1000, bw_kbps * (tau_s - r * rtt_s))
        r += 1
        cw *= 2
        if r > 60:
            break
    return got


def active() -> bool:
    return bool(_ST["first"])


def cap_got(tau_s: float, got_kbit: float, bw_kbps: float, rtt_s: float) -> float:
    """For fetch rules that integrate progress themselves: delivered kbit at tau after first byte, capped by slow start on segment 0."""
    return min(got_kbit, ss_got_kbit(tau_s, bw_kbps, rtt_s)) if _ST["first"] else got_kbit


def install() -> None:
    if _ST["installed"]:
        return
    import abr.eval.abandon as AB
    import abr.eval.physics5 as P5
    import abr.eval.simulator as SIM
    orig = AB._deliver

    def deliver(trace: Any, t0: float, size: float, rtt_s: float, wrap: bool, stop_at: float | None = None) -> tuple[float, float, bool]:
        first = _ST["first"]
        fb = ttfb(rtt_s) + (STARTUP_OVERHEAD_S if first else 0.0)
        end, got, capped = orig(trace, t0, size, fb, wrap, stop_at)
        if first and size > 0 and not capped:
            t_fb = t0 + fb
            bw = AB._bw(trace, t_fb, wrap)
            ss_end = t_fb + t_after_first_byte(size * 1000 / 8, bw, rtt_s)
            if ss_end > end:
                if stop_at is not None and ss_end > stop_at:
                    return stop_at, min(got, ss_got_kbit(max(0.0, stop_at - t_fb), bw, rtt_s)), False
                return ss_end, size, False
            if stop_at is not None and end <= stop_at:
                return end, got, capped
        return end, got, capped

    AB._deliver = deliver
    P5._deliver = deliver
    prev_dl = SIM._download

    def download(trace: Any, t_start_s: float, size_kbit: float, rtt_s: float) -> tuple[float, bool]:
        e, _, c = deliver(trace, t_start_s, size_kbit, rtt_s, False)
        return e - t_start_s, c
    SIM._download = download if False else prev_dl      # non-abandon path unused by the R14 arms (sim_config(True)); left untouched
    step = SIM.player_step

    def player_step(ps: Any, trace: Any, ladder: Any, rung: int, abandon: bool = False) -> Any:
        _ST["first"] = ps.segment_index == 0
        try:
            return step(ps, trace, ladder, rung, abandon)
        finally:
            _ST["first"] = False

    SIM.player_step = player_step
    _ST["installed"] = True
