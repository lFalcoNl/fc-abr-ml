"""Unit tests of dashjs14 on hand-made states. Each expected value is derived from the cited 4.7.4 source line (src/ files of
dashjs-4.7.4.tgz, see ../notes14/SOURCES.sha256).   python3 -I -m pytest -q tests/test_dashjs14.py   (from sim14/)"""
from __future__ import annotations

import math
import sys
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parent.parent / "ladder14"))
import ladder14 as L  # noqa: E402

L.paths()
import dashjs14 as D  # noqa: E402

DEC = D.DECLARED_BPS


def st(buffer_s, last_rung, size, dl, rtt_ms=40.0, playing=True):
    return SimpleNamespace(buffer_s=buffer_s, last_rung=last_rung, size_history_kbit=(size,), download_history_s=(dl,), rtt_ms=rtt_ms,
                           playing=playing)


def mk(strategy="dynamic", abandon=False):
    return D.DashJs14(L.make_ladder(), strategy, abandon=abandon)


def hist(*thr, lat=1.0):
    h = D.ThroughputHistory()
    for x in thr:
        h.push(float(x), lat, 100.0)
    return h


# ---- initial quality: StreamProcessor.js:965-968 + AbrController.js:602 (1000 kbit/s), 808-814
def test_initial_quality_is_rung_2():
    assert D.quality_for_bitrate(DEC, 1000.0) == 2                 # 1000e3 >= 717700, < 1081000
    assert D.DashJs14.first_rung == 2


# ---- AbrController.js:792-815
def test_quality_for_bitrate_and_dead_time():
    assert D.quality_for_bitrate(DEC, 1081.0) == 3                 # bitrate*1000 >= 1081000 (equality counts)
    assert D.quality_for_bitrate(DEC, 1080.9) == 2
    assert D.quality_for_bitrate(DEC, 50.0) == 0                   # :814 default
    # :798-803 latency 200 ms, fragment 2 s: bitrate x (1 - 0.1)
    assert D.quality_for_bitrate(DEC, 1200.0, 200.0, 2.0) == 2     # 1080 < 1081
    assert D.quality_for_bitrate(DEC, 1200.0, 100.0, 2.0) == 3     # 1140 >= 1081
    assert D.quality_for_bitrate(DEC, 9000.0, 2500.0, 2.0) == 0    # :798 latency > fragment -> 0


# ---- ThroughputHistory.js:168-198, 206-218, 238-244
def test_sliding_window_4_samples():
    h = hist(100, 1000, 1000, 1000, 1000)                          # last 4 steady: ratio 1 -> no widening
    assert h.average() == 1000
    assert abs(h.safe_average() - 900) < 1e-9                      # :241 x 0.9


def test_sliding_window_1_3x_expansion():
    h = hist(1000, 500, 1000, 1000, 1000)                          # len 5 > 4; i=3: arr[-3]/arr[-4] = 1000/500 = 2 >= 1.3 -> size 5 (:188-189)
    assert h._sample_size(True) == 5 and abs(h.average() - 900) < 1e-9
    h = hist(1000, 1000, 1000, 1000, 2000)                         # i=1: 2000/1000 -> size 5 == len -> break (:190-192)
    assert abs(h.average() - 1200) < 1e-9
    h = hist(2000, 1000, 1000, 1000, 1000)                         # outside the window: stays 4
    assert h.average() == 1000
    h = hist(3000, 3000, 3000, 1000)                               # len 4 <= sampleSize 4: size = len (:182-183)
    assert h.average() == 2500


def test_latency_window_has_no_widening():
    h = D.ThroughputHistory()
    for lat in (10, 10, 10, 40, 40):
        h.push(1000.0, float(lat), 100.0)
    assert h.latency() == (10 + 10 + 40 + 40) / 4                  # :177 sample amount 4, no widening for latency (:184 isThroughput)


def test_sample_formation_dead_time():
    h = D.ThroughputHistory()
    h.push_download(1435.0, 0.54, 0.04)                            # :92 time = 500 ms, :103 round(1435*1000/500) = 2870
    assert h.thr == [2870.0] and h.lat == [40.0]


def test_cached_responses_skipped_once_uncached_exist():
    h = D.ThroughputHistory()
    h.push_download(100.0, 0.06, 0.04)                             # 20 ms < 50: cached entry accepted when empty (:125-128)
    assert len(h.thr) == 1 and h.has_cached
    h.push_download(1435.0, 0.54, 0.04)                            # uncached after cached: history cleared (:129-131), then stored
    assert h.thr == [2870.0] and not h.has_cached
    h.push_download(100.0, 0.06, 0.04)                             # cached while non-cached entries exist: dropped (:121-124)
    assert h.thr == [2870.0]


# ---- ThroughputRule.js:53-89
def test_throughput_rule():
    p = mk("throughput")
    p.th = hist(3000, 3000, 3000, 3000)
    assert p.throughput_rule(False, False) == 4                    # 0.9*3000 = 2700 -> 1964.8 <= 2700 < 2946 (latency 1 ms: x0.9995)
    assert p.throughput_rule(True, False) == NC                    # :81 state must be BUFFER_LOADED
    assert p.throughput_rule(False, True) == NC                    # :80 ABANDON_LOAD
    q = mk("bola")
    q.th = hist(3000)
    assert q.throughput_rule(False, False) == NC                   # :76 useBufferOccupancyABR
    assert mk("throughput").throughput_rule(False, False) == NC    # :76 NaN throughput


NC = D.NO_CHANGE


# ---- InsufficientBufferRule.js:77-122
def test_insufficient_buffer_rule():
    p = mk()
    p.th = hist(3000, 3000, 3000, 3000)
    p.appended = 1
    assert p.insufficient_buffer_rule(4.0, False) == NC            # :99, :125-127 ignoreCount 2 not yet consumed
    p.appended = 2
    # :115 bitrate = 3000 x (4/2) x 0.5 = 3000 (x0.9995 dead time) -> 2946 <= 2998 -> rung 5
    assert p.insufficient_buffer_rule(4.0, False) == 5
    assert p.insufficient_buffer_rule(1.0, False) == 2             # 3000 x 0.5 x 0.5 = 750 -> 717.7
    assert p.insufficient_buffer_rule(10.0, True) == 0             # :103-106 BUFFER_EMPTY -> 0
    p.appended = 1
    assert p.insufficient_buffer_rule(10.0, True) == NC            # ignore wins over empty (:99)


# ---- SwitchRequestHistory.js + SwitchHistoryRule.js:24-48
def test_switch_history_rule():
    h = D.SwitchHistory()
    for _ in range(5):
        h.push(3, 3)
    assert h.rule() == NC                                          # 5 samples < 6 (:38)
    h.push(3, 2)                                                   # drop: {drops 1, noDrops 5}: 6 samples, 1/5 = 0.2 > 0.075
    assert h.rule() == 2                                           # :39 i>0 && drops>0 -> i-1
    h = D.SwitchHistory()
    for _ in range(6):
        h.push(3, 3)
    assert h.rule() == NC                                          # no drops: 0/6 not > 0.075
    h = D.SwitchHistory()
    h.push(2, 1)
    for _ in range(5):
        h.push(4, 5)                                               # idx 2: 1 drop; idx 4: 5 noDrops. i=2: 1 sample; i=4: 6 samples, 1/5
    assert h.rule() == 4                                           # triggers at i=4 whose own drops == 0 -> quality i (:39)
    h = D.SwitchHistory()
    h.push(3, 2)
    for _ in range(8):
        h.push(3, 3)                                               # the drop leaves the depth-8 window (SwitchRequestHistory.js:64-69)
    assert h.tot[3]["drops"] == 0 and h.rule() == NC
    h = D.SwitchHistory()
    h.push(3, NC)                                                  # :42-44 NO_CHANGE -> new = old
    assert h.tot[3]["noDrops"] == 1


# ---- BolaRule.js:85-111, 189-225
def test_bola_parameters_and_scores():
    p = mk("bola")
    assert abs(p.Vp * p.gp - 10.0) < 1e-12                        # :107 Vp = 10 / gp
    assert abs(p.gp - (p.util[7] - 1) / (26.0 / 10.0 - 1)) < 1e-12   # :99 bufferTime = max(12, 10 + 2 x 8) = 26; :106
    assert abs(p.util[0] - 1.0) < 1e-12 and abs(p.util[1] - (1 + math.log(360500 / 145200))) < 1e-12   # :118
    assert p.bola_from_buffer(0.0) == 0 and p.bola_from_buffer(26.0) == 7
    for lvl in (3.0, 8.0, 12.0, 17.0, 22.0):                       # argmax of (Vp(u+gp) - level)/bitrate, ties -> higher (:195)
        sc = [(p.Vp * (p.util[i] + p.gp) - lvl) / DEC[i] for i in range(8)]
        best = max(range(8), key=lambda i: (sc[i], i))
        assert p.bola_from_buffer(lvl) == best
    assert 0 < p.bola_min_buf(4) < p.bola_max_buf(4) and abs(p.bola_max_buf(7) - p.Vp * (p.util[7] + p.gp)) < 1e-12


def test_bola_startup_and_steady():
    p = mk("bola")
    p.th = hist(3000, 3000, 3000, 3000)
    q = p.bola_rule(1.0, 0.0, None)                                # STARTUP :434-447: quality for safe throughput 2700 -> 4
    assert q == 4 and p.bola["state"] == "STARTUP"
    assert abs(p.bola["placeholder"] - max(0.0, p.bola_min_buf(4) - 1.0)) < 1e-12      # :440
    p.bola["lastSegDur"] = 2.0                                     # set by onMediaFragmentLoaded (:301)
    p.bola_rule(2.5, 0.0, None)
    assert p.bola["state"] == "STEADY"                             # :443-445 (bufferLevel >= lastSegmentDurationS)
    # STEADY :449-500, placeholder 0, buffer 12, plenty of throughput: pure buffer rule
    p.bola["placeholder"] = 0.0
    p.th = hist(*[20000] * 4)
    q = p.bola_rule(12.0, 0.0, None)
    assert q == p.bola_from_buffer(12.0)
    # throughput cap :463-467: lastQuality 0, safe throughput 450 kbit/s -> qualityForThroughput 1; BOLA wants more -> max(1, 0)
    p.bola["lastQuality"] = 0
    p.bola["placeholder"] = 0.0
    p.th = hist(*[500] * 4)
    assert p.bola_from_buffer(20.0) > 1
    assert p.bola_rule(20.0, 0.0, None) == 1
    # placeholder grows by the wait since the last segment finished (updatePlaceholderBuffer :244-247)
    p.bola["placeholder"] = 0.0
    p.bola["lastQuality"] = 7
    p.th = hist(*[20000] * 4)
    p.bola_rule(5.0, 3.0, None)
    assert p.bola["placeholder"] <= 3.0 + 1e-9 and p.bola["placeholder"] >= 0.0


def test_bola_pause_delay():
    p = mk("bola")
    p.th = hist(*[20000] * 4)
    p.bola["state"] = "STEADY"
    p.bola["lastQuality"] = 7
    q = p.bola_rule(40.0, 0.0, None)
    assert q == 7 and p.pending_delay == 0.0                       # :482 top quality: no pause
    p.bola["lastQuality"] = 0
    p.th = hist(*[500] * 4)                                        # throughput caps the rung at 1 (below top)
    q = p.bola_rule(40.0, 0.0, None)
    assert q == 1
    assert abs(p.pending_delay - (40.0 - p.bola_max_buf(1))) < 1e-9     # :472, :479, :484: setTimeToLoadDelay(1000 (buffer - maxBuf(q)))


# ---- ABRRulesCollection.js:155-201 (min over rules, all default priority) + dynamic strategy AbrController.js:854-874
def test_combination_min_and_dynamic_flag():
    p = mk("dynamic")
    # first decision (k=1) after segment 0 (rung 2, 1435 kbit, 0.54 s incl. 40 ms rtt): thr sample 2870 -> safe 2583 -> rung 4 (latency x0.98)
    r = p.decide(st(2.0, 2, 1435.0, 0.54, playing=False))
    assert r == 4 and p.reasons[-1].startswith("throughput=4,insufficient=-1") and p.reasons[-1].endswith("|T")   # IBR ignored (appended 1)
    # buffer jumps to 14 (playing, rung 4): wait 2.0 -> b_req 12; b_post 14 > 12 switches to BOLA (:861 newUseBufferABR)
    p.decide(st(14.0, 4, 3930.0, 1.5))
    assert p.use_bola and p.reasons[-1].endswith("|B")
    # a long download dips the buffer to 5 <= 6: back to the throughput rule (:861 switchOffThreshold)
    p.decide(st(7.0, 4, 3930.0, 7.0))
    assert not p.use_bola and p.reasons[-1].endswith("|T")
    # the final answer is the minimum over answering rules
    names = dict(kv.split("=") for kv in p.reasons[-1].split("|")[0].split(","))
    assert p.decisions[-1] <= min(int(v) for v in names.values() if int(v) > NC) or p.decisions[-1] == p.decisions[-2]


def test_strategy_flags_fixed_for_native_arms():
    t, b = mk("throughput"), mk("bola")
    assert not t.use_bola and b.use_bola and b.bola is not None   # AbrController.js:161-168; bola state exists after the pre-segment-0 call
    t.decide(st(14.0, 4, 3930.0, 1.5))
    assert not t.use_bola                                          # only abrDynamic flips (:845-852)


def test_abandon_state_blocks_upswitch_only():
    p = mk("throughput")
    p.quality = 1
    p.th = hist(*[20000] * 4)
    p.abandon_until = 1e9                                          # AbrController.js:659 ALLOW_LOAD or newQuality < oldQuality
    r = p.decide(st(5.0, 1, 400.0, 0.2))
    assert r == 1                                                  # ThroughputRule silent in ABANDON_LOAD (:80), no other rule answers


# ---- AbandonRequestsRule.js:65-143
def _trace(kbps):
    from abr.data.traces import Trace, TraceSample
    return Trace("t", 0, tuple(TraceSample(kbps, 40.0, 0.0, 0.0, 0.0, 0.0) for _ in range(400)), 1.0)


def test_abandon_rule_fires_after_550ms_and_picks_quality_for_0_9_throughput():
    p = mk("throughput", abandon=True)
    size = 3930.0
    sizes = [size * DEC[r] / DEC[4] for r in range(8)]
    f = p.fetch_rule(_trace(400.0), 0.0, 4, sizes, 0.04, 2.0, 5.0, True, False)
    # :84 buffer 5 <= 12; 5 samples and elapsed > 500 ms first at event n=11 (550 ms); est = 3930/400 = 9.83 s >= 3.6 (:116);
    # quality for 0.9 x 400 = 360 kbit/s -> rung 0 (360500 > 360000), :123; bytesRemaining > total x bw0/bw4 (:126-128)
    assert f.abandoned and f.rung == 0 and abs(f.wasted_s - (0.04 + 0.55)) < 1e-9
    assert p._finfo["abandoned"] and p._finfo["from"] == 4 and abs(p._finfo["elapsed_ms"] - 550) < 1e-6


def test_abandon_rule_silent_cases():
    p = mk("throughput", abandon=True)
    sizes = [3930.0 * DEC[r] / DEC[4] for r in range(8)]
    assert not p.fetch_rule(_trace(400.0), 0.0, 4, sizes, 0.04, 2.0, 30.0, True, False).abandoned     # :84 buffer stays > 12 s all download
    late = p.fetch_rule(_trace(400.0), 0.0, 4, sizes, 0.04, 2.0, 13.0, True, False)                    # buffer drains below 12 s at ~1 s: samples start then
    assert late.abandoned and abs(late.wasted_s - (0.04 + 1.2)) < 1e-6   # first stored sample at event 20 (1.0 s), the 5th at event 24
    assert not p.fetch_rule(_trace(5000.0), 0.0, 4, sizes, 0.04, 2.0, 5.0, True, False).abandoned     # est 0.79 s < 3.6 s (:116)
    assert not p.fetch_rule(_trace(400.0), 0.0, 0, sizes, 0.04, 2.0, 5.0, True, False).abandoned      # quality 0 (:116)
    f = p.fetch_rule(_trace(900.0), 0.0, 4, sizes, 0.04, 2.0, 5.0, True, False)       # est 4.37 s >= 3.6; 0.9 x 900 = 810 -> rung 2
    assert f.abandoned and f.rung == 2
    # a download that completes inside 500 ms never abandons (:109)
    quick = [x / 20 for x in sizes]
    assert not p.fetch_rule(_trace(400.0), 0.0, 4, quick, 0.04, 2.0, 5.0, True, False).abandoned


def test_dropped_frames_rule_cannot_fire_without_frames():
    # DroppedFramesRule.js:31-33: an empty frame history returns NO_CHANGE; the policy never adds a vote from it
    p = mk("dynamic")
    p.decide(st(2.0, 2, 1435.0, 0.54, playing=False))
    assert all(not n.startswith("dropped") for n in p.reasons[-1].replace("|", ",").split(","))


def test_pure_arms_have_abandon_rule_and_names():
    for a in D.ARMS:
        pol = D.build(a, L.make_ladder())
        assert pol.name == a and pol.fetch_rule is not None
