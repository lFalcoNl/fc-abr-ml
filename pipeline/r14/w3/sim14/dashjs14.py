"""dash.js 4.7.4 comparators as DEV-ONLY simulator arms, re-ported from the 4.7.4 SOURCE (audit fix A).

Source: npm tarball dashjs-4.7.4.tgz (sha256 62a9c283837fc4600e35d54cac7dfd73361e779ea657e894f8d7cae5d3ba78ed, the same tarball as
W1's third_party/dashjs/MANIFEST.json), dist/dash.all.debug.js (sha256 159f0dfce836d6defc2ca08b506884eb759b4a30df817bf7193337c730ccfdc2)
and its source map dash.all.debug.js.map (sha256 b464230bd4573294f7d1f8d9a1c0d094e2f8b8da0e06153c0b0163fa1ebbe2b5), whose sourcesContent
holds the original src/ files. Citations "File.js:N" are line numbers in those src files (see notes14/SOURCES.sha256 for the
per-file sha256). The earlier ports (ladder14/dashjs.py) were written against the v5 tree (a9a8542) and are replaced by this.

What decides a rung (dash.js 4.7.4 defaults, Settings.js:1026-1072):
  ABRStrategy abrDynamic (Settings.js:1028), movingAverageMethod slidingWindow (:1027) [NOT the EWMA], bandwidthSafetyFactor 0.9 (:1042),
  useDeadTimeLatency true (:1044), additionalAbrRules insufficientBufferRule/switchHistoryRule/droppedFramesRule/abandonRequestsRule
  all true (:1029-1034), abandonRequestsRule {graceTimeThreshold 500, abandonMultiplier 1.8, minLengthToAverage 5} (:1036-1040),
  stableBufferTime 12 (:920), bufferTimeAtTopQuality 30 (:917), abandonLoadTimeout 10000 (:877), cacheLoadThresholds video 50 (:990-993).
  ABRRulesCollection.js:84-130 builds [BolaRule, ThroughputRule, InsufficientBufferRule, SwitchHistoryRule, DroppedFramesRule] and the
  abandon rule list [AbandonRequestsRule]; getMaxQuality (:203-209) asks every quality rule, keeps those with quality > -1 (:146-148)
  and getMinSwitchRequest (:155-201) takes the LOWEST quality within the highest priority present; every built-in rule creates its
  SwitchRequest with the default priority (SwitchRequest.js:49-57), so the combination is: the minimum over all rules that answer.
  Only one of BolaRule / ThroughputRule answers: each returns NO_CHANGE unless useBufferOccupancyABR matches (BolaRule.js:405-407,
  ThroughputRule.js:76). AbrController.js:150-174 sets that flag per strategy: abrBola -> true, abrThroughput -> false, abrDynamic ->
  starts false and _updateDynamicAbrStrategy (:854-874) flips it with hysteresis: on when buffer > stableBufferTime (12 s), off when
  buffer <= 0.5 x stableBufferTime (6 s).
  => DEFAULT STRATEGY OF 4.7.4 = abrDynamic: ThroughputRule while the buffer is low, BOLA once the buffer exceeds 12 s, until it falls to
  6 s; this is the native default arm ``dashjs_dynamic``.  W1's browser arms are NOT the default: realdash14/arms.js:12-13 sets
  ABRStrategy "abrThroughput" (dashjs_throughput) and "abrBola" (dashjs_bola) and nothing else; arms ``dashjs_throughput`` and
  ``dashjs_bola`` here match that.

First segment: StreamProcessor.js:965-968 (selectMediaInfo): bitrate = averageThroughput || AbrController.getInitialBitrateFor ->
  AbrController.js:602 DEFAULT_VIDEO_BITRATE = 1000 kbit/s (initialBitrate -1, initialRepresentationRatio -1, no saved bitrate in a fresh
  profile); quality = getQualityForBitrate(1000) = highest rung with MPD bandwidth <= 1 Mb/s (AbrController.js:808-814). W1's MPD
  declares bandwidth = round(actual mean kbps, 1 decimal) x 1000 (realdash14/mpd.py): 717.7 / 1081.0 kbit/s -> rung 2.

Mapping to the simulator (one decide() per downloaded segment; first_rung forced by install_sim()):
  * the throughput sample of a download is bytes / (finish - first progress event) = size / (download - rtt) (ThroughputHistory.js:92,
    99, 103: useDeadTimeLatency), the latency sample is the rtt (:91). The first chunk's bytes are counted though its time is not (small
    positive bias in the browser, not modelled).
  * a decision is taken when the buffer is below the target (12 s; 30 s at the top rung, ScheduleController.js:325-329); dash.js polls
    every 500 ms (Settings.js:955 defaultTimeout, ScheduleController.js:158), so the wait is rounded up to the 500 ms grid (POLL_S).
  * BOLA's pause (BolaRule.js:472-488 -> StreamProcessor.js:454 delayLoadingTime -> HTTPLoader.js:352-374) is implemented by the
    player_step hook of install_sim().
  * abandonment (AbandonRequestsRule.js:65-143) runs on simulated XHR progress events every 50 ms (Chrome's throttle; assumption) and the
    aborted transfer's partial throughput sample is pushed (HTTPLoader.js:265-275 onabort -> addHttpRequestMetric(true)).

NOT modelled (and why): DroppedFramesRule can never answer in the simulator (DroppedFramesRule.js:28-52 needs a dropped-frames history,
  totalFrames > 375 and dropped/total > 0.15 for one quality; the simulator has no frames, so its history is empty -> NO_CHANGE) -- in
  the browser W1 logs `dropped` per session; see the parity notes for what was observed.  CMSD/CMCD, LoL+/L2A (not default), live-only
  paths, portal-size / min / max bitrate limits (all off, -1 / false at defaults), fast-switch segment replacement (buffered segments
  re-downloaded on up-switches; W1 README), init-segment requests, video element quirks (buffer level measured from currentTime with
  gap tolerance), 500 ms buffer-level metric granularity.
"""
from __future__ import annotations

import math
from typing import Any

import ladder14 as L

# ---------------------------------------------------------------------------------------------------------- constants (cited)
NO_CHANGE = -1                                  # SwitchRequest.js:34
SAFETY = 0.9                                    # Settings.js:1042 bandwidthSafetyFactor
STABLE_BUFFER_S = 12.0                          # Settings.js:920 stableBufferTime
SW_SAMPLES_VOD, SW_SAMPLES_LAT = 4, 4           # ThroughputHistory.js:46-47
SCALE_UP = SCALE_DOWN = 1.3                     # ThroughputHistory.js:48-49
MAX_KEEP = 20                                   # ThroughputHistory.js:44
CACHE_MS = 50.0                                 # Settings.js:991 cacheLoadThresholds.video
IBR_SAFETY, IBR_IGNORE = 0.5, 2                 # InsufficientBufferRule.js:43-44
SH_MAX, SH_SAMPLE, SH_DEPTH = 0.075, 6, 8       # SwitchHistoryRule.js:14,18; SwitchRequestHistory.js:35
MIN_BUF_S, MIN_BUF_PER_LEVEL_S = 10.0, 2.0      # BolaRule.js:52-53
PLACEHOLDER_DECAY = 0.99                        # BolaRule.js:57
AB_MIN_LEN, AB_GRACE_MS, AB_MULT = 5, 500.0, 1.8   # Settings.js:1037-1039
ABANDON_LOAD_S = 10.0                           # Settings.js:877 abandonLoadTimeout 10000 ms
STALL_THRESHOLD_S = 0.3                         # Settings.js:922 (BUFFER_EMPTY below this)
POLL_S = 0.5                                    # Settings.js:955 scheduling.defaultTimeout
PROGRESS_S = 0.05                               # assumed XHR progress spacing (Chrome throttles to 50 ms); not in dash.js
DEFAULT_VIDEO_KBPS = 1000.0                     # AbrController.js:50,602

DECLARED_BPS = tuple(int(round(round(b, 1) * 1000)) for b in L.BITRATES_KBPS)    # realdash14/mpd.py bandwidth= round(b*1000)


def js_round(x: float) -> int:
    """Math.round (half up)."""
    return int(math.floor(x + 0.5))


def quality_for_bitrate(declared_bps: tuple[int, ...], bitrate_kbps: float, latency_ms: float | None = None,
                        fragment_s: float = 2.0) -> int:
    """AbrController.js:792-815 getQualityForBitrate (useDeadTimeLatency true, :795)."""
    if latency_ms and fragment_s:
        lat = latency_ms / 1000.0
        if lat > fragment_s:
            return 0
        bitrate_kbps = bitrate_kbps * (1 - lat / fragment_s)
    for i in range(len(declared_bps) - 1, -1, -1):
        if bitrate_kbps * 1000 >= declared_bps[i]:
            return i
    return 0


# ---------------------------------------------------------------------------------------------------------- ThroughputHistory
class ThroughputHistory:
    """ThroughputHistory.js (sliding window, VoD: 4 samples, widened by the 1.3x rule)."""

    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        self.thr: list[float] = []
        self.lat: list[float] = []
        self.has_cached = False

    def push(self, throughput_kbps: float, latency_ms: float, download_ms: float) -> None:
        """ThroughputHistory.js:120-150 (after the sample is formed at :91-104)."""
        cached = download_ms < CACHE_MS                                   # :78-84 isCachedResponse
        if cached:
            if len(self.thr) > 0 and not self.has_cached:
                return                                                    # :121-124
            self.has_cached = True                                        # :127
        elif self.has_cached:
            self.reset()                                                  # :129-131 clearSettingsForMediaType
        self.thr.append(throughput_kbps)
        if len(self.thr) > MAX_KEEP:
            self.thr.pop(0)
        self.lat.append(latency_ms)
        if len(self.lat) > MAX_KEEP:
            self.lat.pop(0)

    def push_download(self, size_kbit: float, download_s: float, rtt_s: float) -> None:
        """Sample of a finished download: latency = rtt; time = download - rtt (:91-92, :99); throughput = round(8 B / ms) (:103)."""
        lat_ms = max(rtt_s * 1000.0, 1.0)                                 # :91 `|| 1`
        dl_ms = max((download_s - rtt_s) * 1000.0, 1.0)                   # :92 `|| 1`
        self.push(float(js_round(size_kbit * 1000.0 / dl_ms)), lat_ms, dl_ms)

    def _sample_size(self, is_thr: bool) -> int:
        arr = self.thr if is_thr else self.lat
        size = SW_SAMPLES_VOD if is_thr else SW_SAMPLES_LAT               # :168-178 (isDynamic false: VoD)
        if size >= len(arr):                                              # :182
            return len(arr)
        if is_thr:                                                        # :184-194 widen when samples vary a lot
            i = 1
            while i < size:
                prev, cur = arr[-i - 1], arr[-i]
                ratio = (cur / prev) if prev else (math.inf if cur > 0 else math.nan)
                if ratio >= SCALE_UP or ratio <= 1 / SCALE_DOWN:
                    size += 1
                    if size == len(arr):
                        break
                i += 1
        return size

    def _avg(self, is_thr: bool) -> float:
        n = self._sample_size(is_thr)                                     # :206-218 getAverageSlidingWindow
        arr = self.thr if is_thr else self.lat
        if n == 0 or not arr:
            return math.nan
        w = arr[-n:]
        return sum(w) / len(w)

    def average(self) -> float:                                           # :234 getAverageThroughput
        return self._avg(True)

    def safe_average(self) -> float:                                      # :238-244 getSafeAverageThroughput
        a = self._avg(True)
        return a * SAFETY if not math.isnan(a) else a

    def latency(self) -> float:                                           # :246 getAverageLatency
        return self._avg(False)


class SwitchHistory:
    """SwitchRequestHistory.js (running totals over the last 8 pushes, indexed by the OLD quality)."""

    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:                                              # :76-79
        self.tot: dict[int, dict[str, int]] = {}
        self.hist: list[tuple[int, int, int, int]] = []

    def push(self, old: int, new: int) -> None:                           # :41-70
        if new == NO_CHANGE:
            new = old
        t = self.tot.setdefault(old, {"noDrops": 0, "drops": 0, "dropSize": 0})
        diff = new - old
        drop = 1 if diff < 0 else 0
        size = -diff if drop else 0
        nod = 0 if drop else 1
        t["drops"] += drop
        t["dropSize"] += size
        t["noDrops"] += nod
        self.hist.append((old, nod, drop, size))
        if len(self.hist) > SH_DEPTH:
            o, nd, d, s = self.hist.pop(0)
            self.tot[o]["drops"] -= d
            self.tot[o]["dropSize"] -= s
            self.tot[o]["noDrops"] -= nd

    def rule(self) -> int:
        """SwitchHistoryRule.js:24-48 getMaxIndex."""
        drops = no_drops = 0
        for i in sorted(self.tot):                                        # the JS array is sparse and iterated in index order (:32)
            e = self.tot[i]
            drops += e["drops"]
            no_drops += e["noDrops"]
            ratio = (drops / no_drops) if no_drops else (math.inf if drops > 0 else math.nan)
            if drops + no_drops >= SH_SAMPLE and ratio > SH_MAX:          # :38
                return i - 1 if (i > 0 and e["drops"] > 0) else i         # :39
        return NO_CHANGE


# ---------------------------------------------------------------------------------------------------------- the policy
class DashJs14:
    """dash.js 4.7.4 ABR: strategy 'dynamic' (the 4.7.4 default), 'throughput' (ABRStrategy abrThroughput) or 'bola' (abrBola)."""

    first_rung = 2

    def __init__(self, ladder: Any, strategy: str = "dynamic", name: str | None = None, abandon: bool = True,
                 declared_bps: tuple[int, ...] | None = None, poll_s: float = POLL_S) -> None:
        assert strategy in ("dynamic", "throughput", "bola")
        self._lad = ladder
        self.strategy = strategy
        self._name = name or f"dashjs_{strategy}"
        self.declared = tuple(declared_bps or DECLARED_BPS)
        self.poll_s = poll_s
        self.seg_s = float(ladder.segment_duration_s)
        self.fetch_rule: Any = make_abandon_rule(self) if abandon else None
        self.reset()

    @property
    def name(self) -> str:
        return self._name

    # -- state ------------------------------------------------------------------------------------------------------
    def reset(self) -> None:
        self.th = ThroughputHistory()
        self.sh = SwitchHistory()
        self.appended = 0                                  # media segments appended (InsufficientBufferRule.js:139-144)
        self.quality = self.first_rung                     # AbrController qualityDict (:677-700); chunk 0 = initial quality
        self.use_bola = self.strategy == "bola"            # isUsingBufferOccupancyAbrDict (AbrController.js:161-173)
        self.clock = 0.0                                   # request time of the next segment (s since the first request)
        self.abandon_until = -1.0
        self._finfo: dict[str, Any] | None = None
        self.prev_b_req = 0.0                              # buffer at the previous request (after waits)
        self.prev_playing = False
        self.bola: dict[str, Any] | None = None            # BolaRule.js bolaStateDict[video]; None until the first BOLA call
        self.pending_delay = 0.0
        self.decisions: list[int] = []                     # rung chosen per decision (before abandonment)
        self.reasons: list[str] = []
        self._init_bola_consts()
        if self.strategy == "bola":                        # abrBola: getMaxIndex already ran before segment 0 (no throughput yet)
            self.bola_rule(0.0, 0.0, None)

    def _init_bola_consts(self) -> None:
        b = self.declared
        u = [math.log(x) for x in b]                                       # BolaRule.js:85-87
        self.util = [x - u[0] + 1 for x in u]                              # :118
        hi = 0
        for i, x in enumerate(self.util):                                  # :92
            if x > self.util[hi]:
                hi = i
        self.bola_ok = hi != 0                                             # :94-97 (one bitrate -> BOLA_STATE_ONE_BITRATE)
        buf_time = max(STABLE_BUFFER_S, MIN_BUF_S + MIN_BUF_PER_LEVEL_S * len(b))     # :99
        self.gp = (self.util[hi] - 1) / (buf_time / MIN_BUF_S - 1)         # :106
        self.Vp = MIN_BUF_S / self.gp                                      # :107

    # -- BOLA helpers (BolaRule.js) ---------------------------------------------------------------------------------
    def bola_from_buffer(self, level: float) -> int:                       # :189-201
        q, score = 0, math.nan
        for i, b in enumerate(self.declared):
            s = (self.Vp * (self.util[i] + self.gp) - level) / b
            if math.isnan(score) or s >= score:
                score, q = s, i
        return q

    def bola_max_buf(self, q: int) -> float:                               # :204-206
        return self.Vp * (self.util[q] + self.gp)

    def bola_min_buf(self, q: int) -> float:                               # :209-225
        qb, qu = self.declared[q], self.util[q]
        mn = 0.0
        for i in range(q - 1, -1, -1):
            if self.util[i] < qu:
                ib, iu = self.declared[i], self.util[i]
                mn = max(mn, self.Vp * (self.gp + (qb * iu - ib * qu) / (qb - ib)))
        return mn

    # -- rules ------------------------------------------------------------------------------------------------------
    def throughput_rule(self, buffer_empty: bool, abandon_state: bool) -> int:
        """ThroughputRule.js:53-89: NO_CHANGE if throughput NaN, the buffer-occupancy rule is in charge, state is ABANDON_LOAD, or the
        buffer state is EMPTY; else getQualityForBitrate(safe throughput, latency)."""
        thr = self.th.safe_average()
        if math.isnan(thr) or self.use_bola:                               # :76
            return NO_CHANGE
        if abandon_state or buffer_empty:                                  # :80-81 (state BUFFER_LOADED required; not dynamic stream)
            return NO_CHANGE
        return quality_for_bitrate(self.declared, thr, self.th.latency(), self.seg_s)      # :82

    def insufficient_buffer_rule(self, buffer_s: float, buffer_empty: bool) -> int:
        """InsufficientBufferRule.js:77-122."""
        if self.appended < IBR_IGNORE:                                     # :99,125-127 ignoreCount 2
            return NO_CHANGE
        if buffer_empty:                                                   # :103-106
            return 0
        thr = self.th.average()                                            # :113 (unsafe average)
        bitrate = thr * (buffer_s / self.seg_s) * IBR_SAFETY               # :115
        if math.isnan(bitrate):
            return NO_CHANGE
        return quality_for_bitrate(self.declared, bitrate, self.th.latency(), self.seg_s)   # :117

    def bola_rule(self, buffer_s: float, wait_s: float, loaded: dict[str, Any] | None) -> int:
        """BolaRule.js:386-514 getMaxIndex (only called while useBufferOccupancyABR)."""
        self.pending_delay = 0.0                                           # :409 setTimeToLoadDelay(0)
        if self.bola is None:                                              # :411, getInitialBolaState :113-138
            self.bola = {"state": "STARTUP" if self.bola_ok else "ONE", "placeholder": 0.0, "lastSegDur": math.nan,
                         "lastQuality": 0, "abrQuality": 0, "finish_set": False, "pending_new": False}
        s = self.bola
        if s["state"] == "ONE":
            return NO_CHANGE
        thr = self.th.average()
        safe = self.th.safe_average()
        lat = self.th.latency()
        if math.isnan(thr):                                                # :428
            return NO_CHANGE
        if s["state"] == "STARTUP":                                        # :434-447
            q = quality_for_bitrate(self.declared, safe, lat, self.seg_s)
            s["placeholder"] = max(0.0, self.bola_min_buf(q) - buffer_s)
            s["lastQuality"] = q
            if not math.isnan(s["lastSegDur"]) and buffer_s >= s["lastSegDur"]:
                s["state"] = "STEADY"
            return q
        # STEADY :449-500
        s["placeholder"] += max(0.0, wait_s)                               # updatePlaceholderBuffer :241-252 (now - lastSegmentFinish)
        q = self.bola_from_buffer(buffer_s + s["placeholder"])             # :458
        q_thr = quality_for_bitrate(self.declared, safe, lat, self.seg_s)  # :462
        if q > s["lastQuality"] and q > q_thr:                             # :463
            q = max(q_thr, s["lastQuality"])                               # :467
        delay = max(0.0, buffer_s + s["placeholder"] - self.bola_max_buf(q))      # :472
        if delay <= s["placeholder"]:                                      # :475
            s["placeholder"] -= delay
            delay = 0.0
        else:
            delay -= s["placeholder"]
            s["placeholder"] = 0.0
            if q < len(self.declared) - 1:                                 # :482 getMaxAllowedIndexFor = top rung
                self.pending_delay = delay                                 # :484 setTimeToLoadDelay(1000 delay)
            else:
                delay = 0.0
        s["lastQuality"] = q                                               # :497
        return q

    def _bola_segment_loaded(self, rung: int, b_before_append: float, b_at_request: float, dl_s: float, empty_during: bool,
                             replacement: bool = False) -> None:
        """BolaRule.js onBufferEmpty (:262-272), onMediaFragmentLoaded (:288-306) + checkNewSegment (:332-355).
        ``replacement`` (only passed when sim15 runs with Opts.bola_fix): the download was a fastSwitch replacement of an already buffered segment
        (BolaRule.js 4.7.4 onMediaFragmentLoaded: start <= mostAdvancedSegmentStart -> lastSegmentWasReplacement), which grows the placeholder buffer by the
        segment duration in checkNewSegment ("compensate for segments that were downloaded but did not grow the buffer")."""
        s = self.bola
        if s is None or s["state"] == "ONE":
            return
        if empty_during and s["state"] == "STEADY":
            s["placeholder"] = 0.0                                         # :268-269
        s["lastSegDur"] = self.seg_s                                       # :301
        s["lastQuality"] = rung                                            # :302
        s["placeholder"] *= PLACEHOLDER_DECAY                              # :334
        at_req = b_before_append + dl_s                                    # :339 estimate: bufferLevel + (finish - request)
        s["placeholder"] = min(max(0.0, self.bola_max_buf(rung) - at_req), s["placeholder"])      # :340-342
        if replacement:
            s["placeholder"] += self.seg_s                                 # BolaRule.js (4.7.4 dist :48400-48440) checkNewSegment: lastSegmentWasReplacement

    # -- the per-segment decision ----------------------------------------------------------------------------------
    def _target(self, last_rung: int) -> float:
        return L.target_s(last_rung, self._lad.n_rungs)

    def decide(self, state: Any) -> int:
        """Decision for the next segment k >= 1 (segment 0 is the initial quality, forced by install_sim)."""
        seg = self.seg_s
        size, dl_total, rtt_s = float(state.size_history_kbit[-1]), float(state.download_history_s[-1]), max(0.0, state.rtt_ms) / 1000.0
        last_rung = int(state.last_rung)
        info, self._finfo = self._finfo, None
        try:                                               # first-download model (firstdl14): ttfb law + startup overhead are not in dash.js' sample
            import firstdl14 as F1
            if F1._ST["installed"]:
                rtt_s = F1.ttfb(rtt_s)
                if not self.th.thr and not self.th.lat:
                    dl_total -= F1.STARTUP_OVERHEAD_S
        except ImportError:
            pass
        # 1. the finished download enters the throughput history (HTTP_REQUEST metric -> AbrController.js:347-350)
        wasted = 0.0
        if info and info.get("abandoned"):
            wasted = info["wasted_s"]
            self.th.push(float(js_round(info["got_kbit"] * 1000.0 / (info["elapsed_s"] * 1000.0))), max(rtt_s * 1000.0, 1.0),
                         info["elapsed_s"] * 1000.0)                       # the aborted transfer's partial sample (HTTPLoader.js:265)
            self.th.push_download(size, dl_total - wasted - rtt_s, rtt_s)  # refetch: a second round trip is charged (physics5)
            self.sh.reset()                                                # AbrController.js:306-313 (abandon)
            self.sh.push(info["from"], last_rung)
            self.quality = last_rung
            self.abandon_until = self.clock + wasted + ABANDON_LOAD_S
        else:
            self.th.push_download(size, dl_total, rtt_s)
        self.appended += 1
        # 2. buffer trajectory since the previous request (post-wait buffer at that request: prev_b_req)
        playing_before = self.prev_playing
        dead = 0.0
        if _HOOK.get("bola_fix"):                           # sim15 Opts.bola_fix: the quality-change dead time sat between the consult and the request start (buffer drains, request-time buffer is lower)
            dead, _HOOK["dead"] = float(_HOOK.get("dead", 0.0)), 0.0
        b_dip = max(0.0, self.prev_b_req - dead - dl_total) if playing_before else self.prev_b_req
        empty_during = playing_before and b_dip < STALL_THRESHOLD_S and self.appended > 1
        # 3. wait for room in the buffer (ScheduleController.js:219-243 _shouldBuffer; polling grid 500 ms)
        tgt = self._target(last_rung)
        wait = 0.0
        if state.playing and state.buffer_s > tgt + 1e-12:
            raw = state.buffer_s - tgt
            wait = math.ceil(raw / self.poll_s - 1e-9) * self.poll_s if self.poll_s > 0 else raw
        wo = getattr(state, "wait_override", None)         # replay of a recorded session: the observed idle time before the request
        if wo is not None:
            wait = float(wo)
        b_post = float(state.buffer_s)
        b_req = max(0.0, b_post - wait) if state.playing else b_post
        self.clock += dl_total + wait
        # 4. dynamic strategy flag, updated on every buffer-level event (AbrController.js:854-874)
        if self.strategy == "dynamic":
            for lvl in (b_dip, b_post, b_req):
                self.use_bola = lvl > (0.5 * STABLE_BUFFER_S if self.use_bola else STABLE_BUFFER_S)
        # BOLA bookkeeping for the segment that just loaded
        rep, _HOOK["rep"] = bool(_HOOK.get("bola_fix") and _HOOK.get("rep")), False      # sim15 Opts.bola_fix: the finished request was a replacement
        self._bola_segment_loaded(last_rung, b_dip, self.prev_b_req, dl_total, empty_during, rep)
        if info and info.get("abandoned") and self.bola and self.bola["state"] != "ONE":      # BolaRule.js:367-384
            lvl_ab = max(0.0, self.prev_b_req - wasted) if playing_before else self.prev_b_req
            want = self.bola_min_buf(last_rung) if last_rung > 0 else MIN_BUF_S
            self.bola["placeholder"] = min(self.bola["placeholder"], max(0.0, want - lvl_ab))
        # 5. the rules
        buffer_empty = bool(state.playing) and b_req < STALL_THRESHOLD_S
        abandon_state = self.clock < self.abandon_until
        votes: list[tuple[str, int]] = []
        if self.use_bola:
            votes.append(("bola", self.bola_rule(b_req, wait, None)))
        else:
            votes.append(("throughput", self.throughput_rule(buffer_empty, abandon_state)))
        votes.append(("insufficient", self.insufficient_buffer_rule(b_req, buffer_empty)))
        votes.append(("switchhistory", self.sh.rule()))
        # DroppedFramesRule: never answers in the simulator (no frames); see module docstring
        active = [(n, q) for n, q in votes if q > NO_CHANGE]               # ABRRulesCollection.js:146-148
        new_q = min(q for _, q in active) if active else NO_CHANGE          # :155-201 (all DEFAULT priority)
        top = len(self.declared) - 1
        if new_q > top:                                                    # AbrController.js:653-655
            new_q = top
        old = self.quality
        fq = getattr(state, "force_quality", None)         # replay of a recorded session: apply the browser's own decision
        applied = new_q if fq is None else fq
        self.sh.push(old, applied)                                         # :657
        own = old
        if new_q > NO_CHANGE and new_q != old and (not abandon_state or new_q < old):       # :659
            own = new_q
        self.quality = own if fq is None else fq
        self.decisions.append(own)
        self.reasons.append(",".join(f"{n}={q}" for n, q in votes) + ("|B" if self.use_bola else "|T"))
        self.prev_b_req = b_req
        self.prev_playing = bool(state.playing)
        raw_wait = (state.buffer_s - tgt) if (state.playing and state.buffer_s > tgt + 1e-12) else 0.0
        if wo is not None:
            raw_wait = wait
        _HOOK["extra"] = max(0.0, wait - raw_wait) + self.pending_delay        # polling-grid excess + BOLA pause (see install_sim)
        self.clock += self.pending_delay
        return self.quality


# ---------------------------------------------------------------------------------------------------------- AbandonRequestsRule
def make_abandon_rule(pol: DashJs14, progress_s: float = PROGRESS_S) -> Any:
    """AbandonRequestsRule.js:65-143 as a fetch rule (signature of abr.eval.abandon.fetch_a1). Progress events at t_first + n x 50 ms
    (t_first = request + rtt = first byte). Per event: skip while buffer > stableBufferTime (:82-86, before any sample is stored);
    sample = round(bytesLoaded x 8 / elapsed ms) (:105) for elapsed > 0; once >= 5 samples, elapsed > 500 ms and bytesLoaded < total
    (:108-110): measured = round(mean(samples)) (:112-113), est = total x 8 / measured / 1000 s (:114); do nothing if est < 1.8 x segment
    or the current quality is 0 (:116); else newQuality = quality for measured x 0.9 WITHOUT latency (:123); abandon if bytesRemaining >
    total x bw(new)/bw(current) (:126-128). One abandonment per segment (abandonDict :89,133)."""
    from abr.eval.abandon import Fetch, _bw, _deliver

    def fetch(trace: Any, t0: float, rung: int, sizes: Any, rtt_s: float, seg_s: float, buffer_s: float, playing: bool,
              wrap: bool) -> Any:
        pol._finfo = {"abandoned": False}
        end, _, capped = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
        if rung == 0:
            return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
        total = sizes[rung]
        fb, F1 = rtt_s, None
        try:
            import firstdl14 as F1
            if F1._ST["installed"]:
                fb = F1.ttfb(rtt_s) + (F1.STARTUP_OVERHEAD_S if F1.active() else 0.0)
            else:
                F1 = None
        except ImportError:
            F1 = None
        t_first = t0 + fb
        got, t, n, samples = 0.0, t_first, 0, []
        while True:
            t_next = t_first + (n + 1) * progress_s
            if t_next >= end - 1e-9:
                break                                                      # the last event delivers the whole body: loaded == total
            tt = t
            while tt < t_next - 1e-12:
                tick_end = (int(tt / trace.tick_s) + 1) * trace.tick_s
                seg_end = min(tick_end, t_next)
                got += _bw(trace, tt, wrap) * (seg_end - tt)
                tt = seg_end
            t, n = t_next, n + 1
            level = max(0.0, buffer_s - (t - t0)) if playing else buffer_s
            if level > STABLE_BUFFER_S:
                continue
            elapsed_ms = n * progress_s * 1000.0
            got_eff = F1.cap_got(t - t_first, got, _bw(trace, t_first, wrap), rtt_s) if F1 else got     # slow start on segment 0
            samples.append(float(js_round(got_eff * 1000.0 / elapsed_ms)))
            if len(samples) >= AB_MIN_LEN and elapsed_ms > AB_GRACE_MS and got < total:
                measured = js_round(sum(samples) / len(samples))
                if measured <= 0:
                    continue
                est = round(total / measured, 2)
                if est < seg_s * AB_MULT:
                    continue
                new = quality_for_bitrate(pol.declared, measured * SAFETY, None, seg_s)
                remaining = total - got_eff
                other = total * pol.declared[new] / pol.declared[rung]
                if remaining > other:
                    end2, _, capped2 = _deliver(trace, t, sizes[new], rtt_s, wrap)
                    pol._finfo = {"abandoned": True, "got_kbit": got_eff, "elapsed_ms": elapsed_ms, "elapsed_s": elapsed_ms / 1000.0,
                                  "wasted_s": t - t0, "from": rung, "to": new}
                    return Fetch(new, end2 - t0, end2 - t, True, t - t0, capped2)
        return Fetch(rung, end - t0, end - t0, False, 0.0, capped)

    return fetch


# ---------------------------------------------------------------------------------------------------------- simulator glue
_HOOK: dict[str, Any] = {"extra": 0.0, "first": None, "wrapped": False}


def install_sim(startup_buffer_s: float = 2.0, first_rung: int | None = 2, first_dl: bool = False) -> Any:
    """Simulator v2 as in round7/sim7.py (ladder14.install(startup_buffer_s=2.0), segment 0 at ``first_rung``) plus the BOLA pause /
    500 ms polling hook: the extra wait requested by the policy is applied AFTER the buffer-cap wait (the player is idle while playback
    drains the buffer). Nothing else is touched. Returns the ladder."""
    lad = L.install(startup_buffer_s=startup_buffer_s)
    if first_dl:                                          # firstdl14: ttfb law + slow start on segment 0 + startup overhead (all arms)
        import firstdl14
        firstdl14.install()
    _HOOK["first"] = first_rung
    if not _HOOK["wrapped"]:
        import abr.eval.simulator as SIM
        prev = SIM.player_step

        def player_step(ps: Any, trace: Any, ladder: Any, rung: int, abandon: bool = False) -> Any:
            if ps.segment_index == 0 and _HOOK["first"] is not None:
                rung = _HOOK["first"]
            extra, _HOOK["extra"] = _HOOK["extra"], 0.0
            if extra > 1e-9 and ps.segment_index > 0:
                tgt = L.target_s(ps.last_rung, ladder.n_rungs)
                waits = []
                if ps.playing and ps.buffer_s > tgt + 1e-12:
                    waits.append(ps.buffer_s - tgt)                        # the buffer-cap wait, done here so the extra is additive
                waits.append(extra)
                for d in waits:
                    ps.t_s += d
                    if ps.playing:
                        ps.buffer_s = max(0.0, ps.buffer_s - d)
                        ps.time_since_switch_s += d
                        ps.time_since_stall_s += d
            return prev(ps, trace, ladder, rung, abandon)

        SIM.player_step = player_step
        _HOOK["wrapped"] = True
    return lad


ARMS = ("dashjs_dynamic", "dashjs_throughput", "dashjs_bola")


def build(arm: str, ladder: Any | None = None) -> DashJs14:
    """Arm factory: 'dashjs_dynamic' (4.7.4 default), 'dashjs_throughput' (abrThroughput), 'dashjs_bola' (abrBola); all with
    AbandonRequestsRule as fetch rule."""
    if ladder is None:
        from abr.config import Config
        ladder = Config().ladder
    return DashJs14(ladder, arm.split("_", 1)[1], name=arm)


def play_window(arm: str, w: Any, pol: DashJs14 | None = None) -> dict[str, Any]:
    """One window of one arm (as ladder14/pilot.play_window): {"m": metrics14(session), "m50": metrics14(session, 50), "dec": ...}."""
    from p4 import sim_config
    from real_metrics import metrics14

    from abr.config import Config
    from abr.eval.abandon9 import use
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    pol = pol or build(arm)
    with use(penalized(pol.fetch_rule, 0.5)):
        s = simulate(pol, w, Config().ladder, sim_config(True))
    return {"m": metrics14(s), "m50": metrics14(s, 50), "rungs": list(s.rungs), "_rebuf": [float(x) for x in s.rebuffer_s], "decisions": [pol.first_rung, *pol.decisions],
            "reasons": list(pol.reasons)}


def selftest() -> None:
    assert DECLARED_BPS == (145200, 360500, 717700, 1081000, 1964800, 2946000, 4418000, 5902200), DECLARED_BPS
    assert quality_for_bitrate(DECLARED_BPS, DEFAULT_VIDEO_KBPS) == 2
    print("dashjs14 selftest OK: declared bandwidths, initial quality rung 2")
