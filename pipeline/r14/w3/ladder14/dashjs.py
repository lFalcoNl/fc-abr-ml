"""dash.js ThroughputRule and BolaRule (+ InsufficientBufferRule, AbandonRequestsRule) as DEV-ONLY simulator ports.

Source: the vendored dash.js tree third_party/Dash-Industry-Forum/dash.js@a9a8542cd7e6257116be4046ebf16ac49e1cec91 (branch
claude/r14-fable; v5 line: ThroughputController/ThroughputModel, rules enabled by Settings.js ``abr.rules``). File:line citations below
are to that tree under src/streaming/. These are SIMULATOR PORTS (a different code path from the browser's dash.js): they are
for development only and are not the registered comparators of the test (that is unmodified dash.js in the browser).

Which rules act (Settings.js:1415-1470 defaults): throughputRule and bolaRule are alternatives (ABRRulesCollection.js:262-271
getBestPossibleSwitchRequest: only one of them is consulted; with bolaRule.active=false the ThroughputRule runs, with
throughputRule.active=false BOLA runs; AbrController.js:122-125, 983-985); insufficientBufferRule is also active, and the lowest
bitrate among the default-priority answers wins (ABRRulesCollection.js:196-225 getMinSwitchRequest). abandonRequestsRule is a fetch
rule (below). switchHistoryRule is active by default in dash.js but is NOT ported (its SwitchRequestHistory.js is not in the
vendored subset, and it acts only after >= 8 samples with a drop ratio > 7.5 %): OPEN DEVIATION. droppedFramesRule is off by default.

Input mapping from the simulator State (physics v4): one decide() call per downloaded segment, so each call ingests the latest
download: kbit size_history[-1], final download time size/throughput_history[-1], and rtt_ms (RTT of that download). dash.js measures
a request with the Resource Timing API: bytes = transferSize, time = responseEnd - responseStart, i.e. WITHOUT the time to first
byte (ThroughputModel.js:~140-170 _calculateThroughputValuesForXhr, useResourceTimingApi / useDeadTimeLatency true), so the sample is
kbit / (final_download_time - rtt).  The MPD ``bandwidth`` that dash.js ranks representations by is the NOMINAL ladder target
(145 ... 6000 kb/s), not the measured mean of the real sizes: ``declared_kbps``.

Documented deviations from the browser: no SwitchHistoryRule; BOLA's ``setTimeToLoadDelay`` pause cannot be requested from the
simulator (the player only waits for a full buffer), so the placeholder arithmetic is kept but the pause is dropped; the first
segment is the lowest rung (physics v4, as for every arm); progress events are modelled every 100 ms (abandonment).
"""
from __future__ import annotations

import math
from typing import Any

import ladder14 as L

# ---------------------------------------------------------------------------------------------- constants (cited)
BANDWIDTH_SAFETY = 0.9                      # Settings.js:~1474 abr.throughput.bandwidthSafetyFactor
EWMA_FAST, EWMA_SLOW = 3.0, 8.0             # Settings.js:~1482 ewma.throughputFastHalfLifeSeconds / SlowHalfLifeSeconds
EWMA_WEIGHT_PER_MS = 0.0015                 # ewma.weightDownloadTimeMultiplicationFactor (ThroughputModel.js addEntry)
IBR_SAFETY, IBR_IGNORE = 0.7, 2             # insufficientBufferRule.parameters throughputSafetyFactor / segmentIgnoreCount
BUFFER_TIME_DEFAULT = 12.0                  # stableBufferTime per coordinator (DECISIONS 22:45Z); v5 Settings.js:1288 bufferTimeDefault is 18
MINIMUM_BUFFER_S, MINIMUM_BUFFER_PER_BITRATE_LEVEL_S = 10.0, 2.0     # BolaRule.js:48-49
PLACEHOLDER_BUFFER_DECAY = 0.99             # BolaRule.js:53
ABANDON_MULT, ABANDON_MIN_MS, ABANDON_MIN_SAMPLES = 1.8, 500.0, 6    # abandonRequestsRule.parameters
PROGRESS_S = 0.1                            # assumed XHR progress-event spacing (not specified by dash.js)


def optimal(declared_kbps: tuple[float, ...], bitrate_kbit: float) -> int:
    """AbrController.js:224-252 getOptimalRepresentationForBitrate: highest rung with bitrateInKbit <= bitrate, else the lowest
    (``bitrate <= 0`` -> lowest)."""
    if bitrate_kbit <= 0:
        return 0
    best = 0
    for r, b in enumerate(declared_kbps):
        if b <= bitrate_kbit:
            best = r
    return best


class _Ewma:
    """ThroughputModel.js _updateEwmaValues + ThroughputController.js getEwma (useMin=True for bandwidth)."""

    def __init__(self) -> None:
        self.fast = self.slow = self.total = 0.0

    def add(self, value_kbps: float, download_ms: float) -> None:
        w = EWMA_WEIGHT_PER_MS * download_ms
        fa, sa = 0.5 ** (w / EWMA_FAST), 0.5 ** (w / EWMA_SLOW)
        self.fast = (1 - fa) * value_kbps + fa * self.fast
        self.slow = (1 - sa) * value_kbps + sa * self.slow
        self.total += w

    def average(self) -> float:
        if self.total <= 0:
            return math.nan
        f = self.fast / (1 - 0.5 ** (self.total / EWMA_FAST))
        s = self.slow / (1 - 0.5 ** (self.total / EWMA_SLOW))
        return float(round(min(f, s)))        # getAverageThroughput: Math.round


class _DashBase:
    """Shared plumbing: throughput model, InsufficientBufferRule, abandonment cooldown, full-buffer wait."""

    def __init__(self, ladder: Any, name: str, declared_kbps: tuple[float, ...] | None = None,
                 buffer_time_default: float = BUFFER_TIME_DEFAULT) -> None:
        self._lad = ladder
        self._name = name
        self.declared = tuple(float(x) for x in (declared_kbps or L.NOMINAL_KBPS))
        self.buffer_time_default = buffer_time_default
        self.fetch_rule: Any = None            # set by with_abandon()
        self.reset()

    @property
    def name(self) -> str:
        return self._name

    def reset(self) -> None:
        self.ew = _Ewma()
        self.ingested = 0
        self.prev_decision: int | None = None

    # -- helpers ---------------------------------------------------------------------------------------------------
    def _ingest(self, state: Any) -> float:
        """Add the latest download to the throughput model; returns that download's time (s)."""
        if not state.size_history_kbit:
            return 0.0
        size, tp = float(state.size_history_kbit[-1]), float(state.throughput_history_kbps[-1])
        dl = size / tp if tp > 1e-9 else float(state.download_history_s[-1])
        dl_ms = max(1.0, (dl - max(0.0, state.rtt_ms) / 1000.0) * 1000.0)
        self.ew.add(float(round(size / (dl_ms / 1000.0))), dl_ms)
        self.ingested += 1
        return dl

    def _wait_s(self, state: Any) -> float:
        """Idle time before the request: the player waits until one more segment fits under the cap (simulator.player_step)."""
        lad = self._lad
        tgt = L.target_s(int(state.last_rung), lad.n_rungs)      # 12 s, 30 s on the top rung (ladder14 docstring)
        if state.playing and state.buffer_s > tgt:
            return state.buffer_s - tgt
        return 0.0

    def _insufficient_buffer(self, buffer_s: float) -> int | None:
        """InsufficientBufferRule.js:~75-112: rung for  0.7 x average throughput x buffer / fragment duration."""
        if self.ingested < IBR_IGNORE:            # ignoreCount 2 is decremented per appended segment
            return None
        avg = self.ew.average()
        bitrate = avg * IBR_SAFETY * buffer_s / self._lad.segment_duration_s
        if math.isnan(bitrate) or bitrate <= 0:
            return None
        return optimal(self.declared, bitrate)

    def with_abandon(self, buffer_time_default: float | None = None) -> _DashBase:
        self.fetch_rule = make_abandon_rule(self.declared, self.buffer_time_default if buffer_time_default is None
                                            else buffer_time_default)
        return self


class DashThroughput(_DashBase):
    """ThroughputRule.js:55-90 getSwitchRequest: rung = optimal(getSafeAverageThroughput) (0.9 x EWMA(min of fast, slow))."""

    def __init__(self, ladder: Any, **kw: Any) -> None:
        super().__init__(ladder, kw.pop("name", "dashjs_throughput"), **kw)

    def decide(self, state: Any) -> int:
        self._ingest(state)
        wait = self._wait_s(state)
        buf = max(0.0, state.buffer_s - wait)
        safe = self.ew.average() * BANDWIDTH_SAFETY
        cur = int(state.last_rung)
        if math.isnan(safe):
            rung = cur
        else:
            rung = optimal(self.declared, safe)
        ib = self._insufficient_buffer(buf)
        if ib is not None:
            rung = min(rung, ib)             # ABRRulesCollection.getMinSwitchRequest: lowest bitrate at DEFAULT priority
        self.prev_decision = rung
        return rung


class DashBola(_DashBase):
    """BolaRule.js (BOLA-O in dash.js, STARTUP then STEADY states) + InsufficientBufferRule; bolaRule active, throughputRule off."""

    def __init__(self, ladder: Any, **kw: Any) -> None:
        super().__init__(ladder, kw.pop("name", "dashjs_bola"), **kw)

    def reset(self) -> None:
        super().reset()
        self.state = "STARTUP"
        self.placeholder = 0.0
        self._params()
        self.last_buf_after_wait: float | None = None

    def _params(self) -> None:
        d = self.declared
        util = [math.log(b * 1000.0) for b in d]
        self.util = [u - util[0] + 1.0 for u in util]                         # BolaRule.js:~170 normalised utilities
        hi = max(range(len(d)), key=lambda i: self.util[i])                  # first strictly greater, as the reduce()
        buffer_time = max(self.buffer_time_default, MINIMUM_BUFFER_S + MINIMUM_BUFFER_PER_BITRATE_LEVEL_S * len(d))
        self.gp = (self.util[hi] - 1.0) / (buffer_time / MINIMUM_BUFFER_S - 1.0)        # BolaRule.js:_calculateBolaParameters
        self.Vp = MINIMUM_BUFFER_S / self.gp
        self.buffer_time = buffer_time

    def _max_buf(self, r: int) -> float:             # _maxBufferLevelForRepresentation
        return self.Vp * (self.util[r] + self.gp)

    def _min_buf(self, r: int) -> float:             # _minBufferLevelForRepresentation
        q_b, q_u = self.declared[r] * 1000.0, self.util[r]
        lo = 0.0
        for i in range(r - 1, -1, -1):
            if self.util[i] < q_u:
                i_b, i_u = self.declared[i] * 1000.0, self.util[i]
                lo = max(lo, self.Vp * (self.gp + (q_b * i_u - i_b * q_u) / (q_b - i_b)))
        return lo

    def _from_buffer(self, level: float) -> int:     # _getRepresentationFromBufferLevel
        best, score = 0, math.nan
        for i, b in enumerate(self.declared):
            s = (self.Vp * (self.util[i] - 1.0 + self.gp) - level) / (b * 1000.0)
            if math.isnan(score) or s >= score:
                score, best = s, i
        return best

    def decide(self, state: Any) -> int:
        lad = self._lad
        dl = self._ingest(state)
        cur = int(state.last_rung)                           # bolaState.currentRepresentation = the chunk that was loaded
        # _onBufferEmpty (BolaRule.js:~85): a stall empties the buffer -> placeholder 0 (stall <=> download > buffer at request)
        if self.state == "STEADY" and self.last_buf_after_wait is not None and dl > self.last_buf_after_wait + 1e-9:
            self.placeholder = 0.0
        wait = self._wait_s(state)
        buf = max(0.0, state.buffer_s - wait)               # buffer level at the time dash.js calls getSwitchRequest
        safe = self.ew.average() * BANDWIDTH_SAFETY
        if self.state == "STARTUP":                         # _handleBolaStateStartup
            if math.isnan(safe):
                rung = cur
            else:
                rung = optimal(self.declared, safe)
                self.placeholder = max(0.0, self._min_buf(rung) - state.buffer_s)
                if state.buffer_s >= lad.segment_duration_s:      # lastSegmentDurationS known, bufferLevel >= it
                    self.state = "STEADY"
        else:                                               # _handleBolaStateSteady
            # _checkNewSegment (BolaRule.js:~120-145) ran when the last segment finished: decay and trim the placeholder
            self.placeholder *= PLACEHOLDER_BUFFER_DECAY
            at_request = state.buffer_s + dl                # estimate: buffer now + (finish - request)
            self.placeholder = min(max(0.0, self._max_buf(cur) - at_request), self.placeholder)
            self.placeholder += wait                        # _updatePlaceholderBuffer: delay since the segment finished
            level = buf + self.placeholder
            rung = self._from_buffer(level)
            thr = optimal(self.declared, safe) if not math.isnan(safe) else 0
            if rung > cur and rung > thr:                   # BOLA-O: do not move up to an unsustainable level
                rung = thr if thr > cur else cur
            delay = max(0.0, buf + self.placeholder - self._max_buf(rung))
            if delay <= self.placeholder:
                self.placeholder -= delay
            else:
                self.placeholder = 0.0                      # (the pause for the rest is not expressible in the simulator)
        ib = self._insufficient_buffer(buf)
        if ib is not None:
            rung = min(rung, ib)
        self.last_buf_after_wait = buf
        self.prev_decision = rung
        return rung


# --------------------------------------------------------------------------------------------- AbandonRequestsRule
def make_abandon_rule(declared_kbps: tuple[float, ...], buffer_time_default: float = BUFFER_TIME_DEFAULT,
                      progress_s: float = PROGRESS_S) -> Any:
    """AbandonRequestsRule.js:44-125 as a fetch rule (abandon.Fetch). Progress events every ``progress_s`` after the first byte
    (request + RTT). Evaluation from the 6th event (>= 6 traces and > 500 ms after the first byte, :70-73); throughput = bytes
    after the first trace / time after the first trace (:86-88); abandon if est. time >= 1.8 x segment duration and the rung is
    not the lowest (:93-96) and remaining bytes > bytes of the optimal rung (bytesTotal x optimal/current declared bitrate,
    :103-109); refetch at optimal(throughput) with NO safety factor; one abandonment per segment; nothing while the buffer
    exceeds bufferTimeDefault (:62-66). The v5 stale-bytes cost is added by physics5.penalized, as for every fetch rule."""
    from abr.eval.abandon import Fetch, _bw, _deliver

    def fetch(trace: Any, t0: float, rung: int, sizes: Any, rtt_s: float, seg_s: float, buffer_s: float, playing: bool,
              wrap: bool) -> Any:
        end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
        if rung == 0:
            return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
        total = sizes[rung]
        t_first = t0 + rtt_s
        # cumulative delivery sampled at the progress events
        got, t, n, got1, t1 = 0.0, t_first, 0, 0.0, t_first
        while t < end - 1e-9:
            t_next = min(t + progress_s, end)
            # integrate bandwidth over [t, t_next]
            tt = t
            while tt < t_next - 1e-12:
                tick_end = (int(tt / trace.tick_s) + 1) * trace.tick_s
                seg_end = min(tick_end, t_next)
                got += _bw(trace, tt, wrap) * (seg_end - tt)
                tt = seg_end
            t = t_next
            n += 1
            if n == 1:
                got1, t1 = got, t
            if t >= end - 1e-9 or got >= total - 1e-9:
                break
            if n >= ABANDON_MIN_SAMPLES and (t - t_first) * 1000.0 > ABANDON_MIN_MS:
                level = max(0.0, buffer_s - (t - t0)) if playing else buffer_s
                if level > buffer_time_default:
                    continue
                dt = max(t - t1, 0.001)
                tp = round((got - got1) / dt)                # kbit/s
                if tp <= 0:
                    continue
                est = total / tp
                if est < seg_s * ABANDON_MULT:
                    continue
                new = optimal(declared_kbps, tp)
                remaining = total - got
                total_for_new = total * declared_kbps[new] / declared_kbps[rung]
                if remaining > total_for_new and new != rung:
                    end2, _, capped2 = _deliver(trace, t, sizes[new], rtt_s, wrap)
                    return Fetch(new, end2 - t0, end2 - t, True, t - t0, capped2)
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)

    return fetch


def selftest() -> None:
    lad = L.make_ladder()
    # EWMA: constant samples converge to the sample (startup correction)
    e = _Ewma()
    for _ in range(5):
        e.add(4000.0, 500.0)
    assert abs(e.average() - 4000) <= 1
    assert optimal(L.NOMINAL_KBPS, 0) == 0 and optimal(L.NOMINAL_KBPS, 99999) == 7 and optimal(L.NOMINAL_KBPS, 2999) == 4
    assert optimal(L.NOMINAL_KBPS, 100) == 0

    class S:                                    # a minimal State
        def __init__(s, buf: float, tp: float, last: int = 0, playing: bool = True) -> None:
            s.buffer_s, s.last_rung, s.playing, s.rtt_ms = buf, last, playing, 40.0
            dl = 2.0 * L.BITRATES_KBPS[last] / tp + 0.04
            s.size_history_kbit = (2.0 * L.BITRATES_KBPS[last],)
            s.download_history_s = (dl,)
            s.throughput_history_kbps = (s.size_history_kbit[0] / dl,)

    t = DashThroughput(lad)
    r = [t.decide(S(8.0, 3000.0, 1)) for _ in range(6)]
    assert r[-1] == optimal(L.NOMINAL_KBPS, 0.9 * 3000 * 1.0), r        # ~2700 -> rung 4 (2000)
    b = DashBola(lad)
    assert b.buffer_time == 26.0 and abs(b.Vp * b.gp - 10.0) < 1e-9
    # at an empty buffer BOLA's score picks the lowest rung, at a large buffer the top one
    assert b._from_buffer(0.0) == 0 and b._from_buffer(26.0) == 7, (b._from_buffer(0.0), b._from_buffer(26.0))
    assert 0.0 < b._min_buf(7) < b._max_buf(7)
    print("dashjs selftest OK: EWMA, optimal(), Throughput, BOLA parameters (bufferTime 26 s, Vp*gp = 10)")
