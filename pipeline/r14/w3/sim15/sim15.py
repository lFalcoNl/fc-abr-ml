"""sim15 = sim14 + dash.js 4.7.4 fastSwitch REPLACEMENT (see SOURCE.md for the rule with file:line citations).  Development only.

sim14 (and abr_v2/frozen sim14/*) are NOT edited: this module imports sim14 for the arms, the window loader, the ladder install and
the pinned scoring, and owns its own session loop (simulator.simulate/player_step copied and extended).

What is added (all of it switchable; ``Opts(replace=False, abandon_block=False)`` reproduces sim14 bit for bit, tested in test_sim15.py):
  * one iteration of the loop = one media REQUEST (dash.js ScheduleController.schedule), not one new segment;
  * a per-segment executed-rung list; on a quality increase q > last requested rung, with the executed request covering playback time
    t + 1.5 x segment (= 3 s) of lower quality and buffer >= 3 s, the next requests are the buffered segments from that segment on, at
    q (real transfers, buffer drains, no new media), then the new media continues; the replaced segment counts as played at q if its
    download completes before playback reaches it;
  * the in-flight request is aborted by the switch only if one exists; dash.js decides between requests, so none exists (0 of 7787
    browser episodes), the abort is a no-op and nothing is wasted (SOURCE.md R5);
  * ABR consultation: native dash.js arms (dashjs_*) are consulted before every request and ingest every download; the W1 'svc:' arms
    (released_*, ml) are consulted once per NEW segment (arms.js getMaxIndex caches the answer until a new segment completed) and only
    see new-segment downloads (arms.js: completed[] guard), so their cached rung runs through the replacement;
  * AbandonRequestsRule state ABANDON_LOAD blocks quality increases for 10 s after an abandonment (AbrController checkPlaybackQuality);
  * optional per-request overhead ``overhead_s`` (D1: ~10 ms), default 0.
"""
from __future__ import annotations

import os
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path.insert(0, str(W3 / "sim14"))
import sim14  # noqa: E402

K = sim14.K
SAFE_FACTOR = 1.5            # StreamProcessor._prepareForFastQualitySwitch: safeBufferLevel = 1.5 x fragmentDuration
ABANDON_LOAD_S = 10.0        # settings streaming.abandonLoadTimeout


@dataclass(frozen=True)
class Opts:
    replace: bool = True           # fastSwitch replacement
    abandon_block: bool = True     # ABANDON_LOAD blocks up-switches for 10 s (only meaningful with a fetch rule that abandons)
    overhead_s: float = 0.0        # D1 optional per-request overhead (flag, default off)
    qc_delay_s: float = 0.0        # dead time of a quality change (browser logs: median 0.36 s between the previous completion and the next request
                                   # when the rung changes vs 5 ms otherwise; includes abandonment refetches); measured, not in dash.js source: flag, default off
    puffer_first_rung: int = 0     # first-request rung of the released Puffer arms (released_*): 0 = sim14/sim15 historical default; the cand15 screen
                                   # uses 2 (dash.js's default start rung, as the ML and the dash.js arms; panel item 1): flag, default unchanged
    log: bool = False              # record the per-index copies (rung, arrival wall time) and the playhead breakpoints in session.sim15 (for sim15/onscreen.py); default off
    bola_fix: bool = False         # V1 fix of the dashjs14 BOLA under replacement (port="dashjs14" only; default off = bit-identical): see sim14/dashjs14.py
    # R16 browser fidelity (LEDGER 'R16 browser-fidelity sim'; measured on calib300 half A; all default off = bit-identical):
    stall_floor_s: float = 0.0     # Chrome stalls ('waiting') with ~0.11 s still buffered; playback resumes when the next segment is appended
    dl_scale: float = 1.0          # transfer time of a request = time to move dl_scale x its bytes (HTTP/TCP goodput loss; bytes accounting unchanged)
    start_delay_s: float = 0.0     # wall time from play request to the first media request (page / MSE set-up); trace clock runs, counted in startup
    gap_s: float = 0.0             # dead time before every request k >= 3 (decision + IPC latency of the arm), drains the buffer
    gap1_s: float = 0.0            # ... before request k = 1
    gap2_s: float = 0.0            # ... before request k = 2
    port: str = "ladder14"         # native arms: "ladder14" (ladder14/dashjs.py, sim14 default) or "dashjs14" (sim14/dashjs14.py, 4.7.4 port;
                                   # as round8/gate14 run it: BOLA pause + 500 ms polling hook, applied here per request)


OFF = Opts(replace=False, abandon_block=False)
ON = Opts()


def is_native(arm: str) -> bool:
    return arm.startswith("dashjs")


def _fast_switch(pol: Any) -> bool:
    """R15 N3 (replacement-scope action; W1 18:34Z: dash.js 4.7.4 reads streaming.buffer.fastSwitchEnabled only at StreamProcessor.js:672 when the quality
    change is prepared): the ML may set `last_fast_switch` = False on its decision to make this up-switch WITHOUT the fastSwitch replacement.  Read on the
    policy or the wrapped one; absent (every comparator, every existing ML) = True = unchanged behaviour."""
    for x in (pol, getattr(pol, "inner", None), getattr(pol, "policy", None), getattr(pol, "pol", None)):
        if x is not None and hasattr(x, "last_fast_switch"):
            return bool(x.last_fast_switch)
    return True


def run_session15(pol: Any, rule: Any, w: Any, first_rung: int, native: bool, o: Opts = ON) -> Any:
    from abr.config import Config
    from abr.eval import abandon
    from abr.eval.abandon9 import use
    from abr.eval.physics5 import penalized
    from p4 import sim_config
    sim14.FIRST["rung"] = first_rung
    with use(penalized(rule or abandon.fetch_a1, 0.5)):
        return _simulate15(pol, w, Config().ladder, sim_config(True), first_rung, native, o)


def _simulate15(policy: Any, trace: Any, ladder: Any, cfg: Any, first_rung: int, native: bool, o: Opts) -> Any:
    import ladder14 as L
    from abr.eval import abandon
    from abr.eval.abandon import Fetch, _deliver
    from abr.eval.metrics import Session
    from abr.eval.simulator import (REAL_TIME_PLAYBACK, PlayerState, _download, _sample_at, build_state, next_segment_size)
    from abr.features.pipeline import FeatureExtractor
    from abr.features.schema import RawTick
    from abr.policy.lcb import ConformalLCB

    hook = None
    if native and o.port == "dashjs14":
        import dashjs14 as D
        hook = D._HOOK
        hook["extra"] = 0.0
        hook["bola_fix"], hook["rep"] = o.bola_fix, False
    extractor = FeatureExtractor(cfg.feature)
    ps = PlayerState(lcb=ConformalLCB(cfg.policy.step_delta))
    policy.reset()
    extractor.reset()
    seg_s = ladder.segment_duration_s
    n_rungs = ladder.n_rungs
    final: list[int | None] = [None] * K          # rung that is played
    last_dl: list[int] = [-1] * K                 # rung of the latest executed request of the index
    rebuf = [0.0] * K
    buffers: list[float] = []
    downloads: list[float] = []
    decide_times: list[float] = []
    startup_s = 0.0
    nmax, ptr = -1, 0
    cached = -1
    consulted_n = -1
    abandon_until = -1e18
    pending_rebuf = 0.0
    copies: list[list[tuple[int, float]]] = [[] for _ in range(K)]      # per index: every executed copy (rung, arrival wall time), in arrival order
    ph: list[tuple[float, float]] = []                                  # playhead breakpoints (wall t, media position), see _mark
    play_t0 = [None]

    def _bend() -> float:
        return seg_s * (nmax + 1)                                       # end of the buffered media; position = bend - buffer (sim15's own convention)

    def _mark() -> None:
        if o.log and ps.playing:
            ph.append((ps.t_s, _bend() - ps.buffer_s))

    def _pre(dt: float) -> None:
        """Before the wall clock advances by dt: mark the position now and, if the buffer empties inside dt, where the stall starts."""
        if o.log and ps.playing:
            ph.append((ps.t_s, _bend() - ps.buffer_s))
            f_ = flc[0]
            if dt > ps.buffer_s - f_ + 1e-12:
                ph.append((ps.t_s + ps.buffer_s - f_, _bend() - f_))

    st = dict(requests=0, redo_requests=0, redo_kbit=0.0, total_kbit=0.0, episodes=0, applied=0, wasted_redo=0, blocked=0,
              fast_switch_checks=0, redo_abandons=0)
    t_last_new = 0.0
    seq: list[tuple[int, int]] = []
    fl0 = o.stall_floor_s
    flc = [fl0]                                                        # the floor in force (0 once the last segment is appended: end of stream, plays out)
    if o.start_delay_s > 0:                                            # R16: play request -> first media request
        ps.t_s += o.start_delay_s
        startup_s += o.start_delay_s
    guard = 0
    while True:
        guard += 1
        if guard > 5000:
            raise RuntimeError("sim15 loop guard")
        first = nmax < 0
        tail = nmax >= K - 1
        fl = 0.0 if tail else fl0                                      # R16 stall floor: none after the last new segment (MSE end of stream)
        flc[0] = fl                       # every new segment requested: only a last ABR check remains
        if tail and ptr >= K and (not o.replace or not native):
            break                                  # svc arms: no decision past the last segment (arms.js k >= n_segments)
        sample = _sample_at(trace, ps.t_s)
        feats = extractor.window_tensor()
        t0p = time.perf_counter()
        if first:
            rung = 0
        elif native or consulted_n != nmax + 1:
            if not native and nmax + 1 >= K:
                rung = cached
            else:
                rung = policy.decide(build_state(ps, sample, cfg.feature.window, feats, cfg.physics, ladder))
                if not native:
                    cached, consulted_n = rung, nmax + 1
        else:
            rung = cached
        decide_times.append(time.perf_counter() - t0p)
        pre_buffer = ps.buffer_s
        rung = max(0, min(n_rungs - 1, rung))
        if first and first_rung:
            rung = first_rung
        hook_stall = 0.0
        if hook is not None and not first:             # dashjs14.install_sim player_step hook: 500 ms polling excess + BOLA pause
            extra, hook["extra"] = hook["extra"], 0.0
            if extra > 1e-9:
                tgt = L.target_s(ps.last_rung, n_rungs)
                waits = []
                if ps.playing and ps.buffer_s > tgt + 1e-12:
                    waits.append(ps.buffer_s - tgt)
                waits.append(extra)
                for d_ in waits:
                    if fl > 0 and ps.playing:                    # R16 stall floor: the wait can stall below the floor (logged, charged to this request)
                        _pre(d_)
                        s_ = max(0.0, d_ - max(0.0, ps.buffer_s - fl))
                        hook_stall += s_
                        ps.buffer_s = ps.buffer_s - d_ if s_ == 0.0 else min(ps.buffer_s, fl)
                        ps.t_s += d_
                        ps.time_since_switch_s += d_
                        ps.time_since_stall_s += d_
                        _mark()
                        continue
                    ps.t_s += d_
                    if ps.playing:
                        ps.buffer_s = max(0.0, ps.buffer_s - d_)
                        ps.time_since_switch_s += d_
                        ps.time_since_stall_s += d_
        # ---- idle until the buffer is under its target (simulator.player_step, install_v14 wrapper: 12 s / 30 s at the top rung)
        cap = L.target_s(ps.last_rung, n_rungs) + seg_s
        if REAL_TIME_PLAYBACK and ps.playing and ps.buffer_s + seg_s > cap:
            wait_s = ps.buffer_s + seg_s - cap
            ps.t_s += wait_s
            ps.buffer_s -= wait_s
            ps.time_since_switch_s += wait_s
            ps.time_since_stall_s += wait_s
        # ---- AbrController.checkPlaybackQuality: an increase is refused while the abandonment state is ABANDON_LOAD
        if o.abandon_block and not first and rung > ps.last_rung and ps.t_s < abandon_until:
            rung = ps.last_rung
            st["blocked"] += 1
        # ---- StreamProcessor._prepareForFastQualitySwitch
        idx = ptr
        if o.replace and not first and rung > ps.last_rung and ps.playing and _fast_switch(policy):
            st["fast_switch_checks"] += 1
            pos = seg_s * (nmax + 1) - ps.buffer_s                      # playback position
            safe = SAFE_FACTOR * seg_s
            cov = int((pos + safe) // seg_s)
            if 0 <= cov <= nmax and last_dl[cov] < rung and ps.buffer_s >= safe:
                if not (idx <= nmax and idx > cov):                      # (ptr already inside the span: restart at cov anyway)
                    pass
                idx = cov
                st["episodes"] += 1
        if idx >= K:
            break                                                        # tail check found no fast switch: done
        is_new = idx == nmax + 1
        assert idx <= nmax + 1, (idx, nmax)
        if is_new:
            buffers.append(pre_buffer)
        # ---- dead time of a quality change (flag; browser logs: median 0.36 s between the previous completion and the next request)
        qc_stall = hook_stall                                           # R16: 0.0 unless the stall floor is on
        qc_dead = 0.0
        if o.qc_delay_s > 0 and not first and rung != ps.last_rung:
            qc_dead = o.qc_delay_s
        nreq = st["requests"]                                          # R16 per-request dead time (decision + IPC), k = index of this request
        gap = 0.0 if first else (o.gap1_s if nreq == 1 else o.gap2_s if nreq == 2 else o.gap_s)
        dead = qc_dead + gap
        if dead > 0:
            _pre(dead)
            ps.t_s += dead
            ps.time_since_switch_s += dead
            ps.time_since_stall_s += dead
            if ps.playing:
                if fl > 0:
                    s_ = max(0.0, dead - max(0.0, ps.buffer_s - fl))
                    qc_stall += s_
                    ps.buffer_s = ps.buffer_s - dead if s_ == 0.0 else min(ps.buffer_s, fl)
                else:
                    qc_stall = max(0.0, dead - ps.buffer_s)
                    ps.buffer_s = max(0.0, ps.buffer_s - dead)
            _mark()
        # ---- the request
        sample = _sample_at(trace, ps.t_s)
        row_sizes = [float(ladder.real_sizes[r][idx % len(ladder.real_sizes[r])]) for r in range(n_rungs)]
        size_kbit = row_sizes[rung]
        rtt_s = sample.rtt_ms / 1000.0 + o.overhead_s
        abandoned = False
        f_rung = rung
        t_req = ps.t_s
        if is_new or native:
            fsz = row_sizes if o.dl_scale == 1.0 else [x * o.dl_scale for x in row_sizes]     # R16: goodput loss (timing only)
            f = abandon.fetch_a1(trace, ps.t_s, rung, fsz, rtt_s, seg_s, ps.buffer_s, ps.playing, REAL_TIME_PLAYBACK)
            f_rung, abandoned, capped, dl_s = f.rung, f.abandoned, f.capped, f.time_s
            size_kbit = row_sizes[f_rung]
            measured_tp = size_kbit / f.final_dl_s if f.final_dl_s > 1e-9 else sample.bandwidth_kbps
            if abandoned:
                ps.abandons += 1
                abandon_until = t_req + f.wasted_s + ABANDON_LOAD_S
        else:                                                            # svc replacement: never abandoned (arms.js completed[] guard)
            dl_s, capped = _download(trace, ps.t_s, size_kbit * o.dl_scale, rtt_s)
            measured_tp = size_kbit / dl_s if dl_s > 1e-9 else sample.bandwidth_kbps
        rung = f_rung
        seq.append((idx, rung))
        if hook is not None and o.bola_fix:
            hook["rep"] = not is_new                                     # tells the dashjs14 port whether this request replaces buffered media
            hook["dead"] = qc_dead
        st["requests"] += 1
        st["total_kbit"] += size_kbit
        observe = is_new or native
        if observe:
            ps.capped_downloads += int(capped)
            ps.last_rtt_ms = sample.rtt_ms
            ps.size_history.append(size_kbit)
            ps.dl_history.append(dl_s)
        _pre(dl_s)
        ps.t_s += dl_s
        was_playing = ps.playing
        copies[idx].append((int(rung), ps.t_s))
        if is_new:
            if not ps.playing:
                rebuffer = 0.0
                ps.buffer_s = min(cap, ps.buffer_s + seg_s)
                if ps.buffer_s >= ladder.startup_buffer_s:
                    ps.playing = True
                    play_t0[0] = ps.t_s
                    if o.log:
                        ph.append((ps.t_s, 0.0))
            elif fl > 0:                                                 # R16 stall floor: the last fl seconds are not played until the next append
                rebuffer = max(0.0, dl_s - max(0.0, ps.buffer_s - fl)) + qc_stall
                ps.buffer_s = min(cap, (ps.buffer_s - dl_s if dl_s <= ps.buffer_s - fl else min(ps.buffer_s, fl)) + seg_s)
            else:
                rebuffer = max(0.0, dl_s - ps.buffer_s) + qc_stall
                ps.buffer_s = min(cap, max(0.0, ps.buffer_s - dl_s) + seg_s)
            final[idx] = rung
            last_dl[idx] = rung
            nmax = idx
            t_last_new = ps.t_s
            downloads.append(dl_s)
        else:
            st["redo_requests"] += 1
            st["redo_kbit"] += size_kbit
            if abandoned:
                st["redo_abandons"] += 1
            if fl > 0:
                rebuffer = 0.0 if tail else max(0.0, dl_s - max(0.0, ps.buffer_s - fl)) + qc_stall
                ps.buffer_s = ps.buffer_s - dl_s if dl_s <= ps.buffer_s - fl else min(ps.buffer_s, fl)
            else:
                rebuffer = 0.0 if tail else max(0.0, dl_s - ps.buffer_s) + qc_stall
                ps.buffer_s = max(0.0, ps.buffer_s - dl_s)
            pos_end = seg_s * (nmax + 1) - ps.buffer_s
            last_dl[idx] = rung
            if pos_end <= seg_s * idx + 1e-9:                            # completed before playback reached the segment
                final[idx] = rung
                st["applied"] += 1
            else:
                st["wasted_redo"] += 1
        _mark()
        switched = rung != ps.last_rung
        ps.cum_switches += 1.0 if switched else 0.0
        ps.cum_stall_events += 1.0 if rebuffer > 1e-6 else 0.0
        ps.cum_stall_s += rebuffer
        ps.time_since_switch_s = 0.0 if switched else ps.time_since_switch_s + dl_s
        ps.time_since_stall_s = 0.0 if rebuffer > 1e-6 else ps.time_since_stall_s + dl_s
        if observe:
            ps.lcb.update(measured_tp)
            ps.tp_history.append(measured_tp)
        ps.last_rung = rung
        ptr = idx + 1
        ps.segment_index = ptr
        if is_new:
            if not was_playing:
                startup_s += dl_s
            rebuf[idx] = rebuffer + pending_rebuf
            pending_rebuf = 0.0
            nsize, nratio = next_segment_size(ps, ladder, rung)
            extractor.update(RawTick(
                next_size_kbit=nsize, next_size_ratio=nratio, throughput_kbps=measured_tp, buffer_s=ps.buffer_s,
                rtt_ms=sample.rtt_ms, queue_delay_ms=sample.queue_delay_ms, jitter_ms=sample.jitter_ms,
                packet_loss=sample.packet_loss, cross_traffic=sample.cross_traffic, bitrate_kbps=float(ladder.bitrates_kbps[rung]),
                download_time_s=dl_s, stall_events=ps.cum_stall_events, stall_duration_s=ps.cum_stall_s,
                switch_count=ps.cum_switches, time_since_switch_s=ps.time_since_switch_s, time_since_stall_s=ps.time_since_stall_s))
        else:
            pending_rebuf += rebuffer          # a stall while replacing ends with the next NEW segment: it is charged to it
    if hook is not None:
        hook["bola_fix"], hook["rep"], hook["dead"] = False, False, 0.0      # leave the shared hook clean for the next session / the sim14 path
    assert all(x is not None for x in final), final
    s = Session(rungs=tuple(int(x) for x in final), rebuffer_s=tuple(rebuf), ladder=ladder, scenario=trace.name, seed=trace.seed,
                startup_s=startup_s, buffer_before_s=tuple(buffers), download_s=tuple(downloads), decide_s=tuple(decide_times),
                wrapped_s=max(0.0, t_last_new - trace.duration_s) if REAL_TIME_PLAYBACK else 0.0,
                capped_downloads=ps.capped_downloads, abandons=ps.abandons)
    st["seq"] = seq
    if o.log:
        st["copies"] = [[(r, t) for r, t in c] for c in copies]
        st["playhead"] = _compress_playhead(ph)
        st["last_dl"] = list(last_dl)
        st["play_t0"] = play_t0[0]
    st["redo_bytes"] = st["redo_kbit"] * 1000 / 8
    st["total_bytes"] = st["total_kbit"] * 1000 / 8
    object.__setattr__(s, "sim15", st)
    return s


def _compress_playhead(ph: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """Drop breakpoints on a straight line; assert every piece has slope 0 (stall) or 1 (playing) and that time and position never go back."""
    pts: list[tuple[float, float]] = []
    for t, p in ph:
        if pts and abs(t - pts[-1][0]) < 1e-12 and abs(p - pts[-1][1]) < 1e-9:
            continue
        pts.append((t, p))
    for (t0, p0), (t1, p1) in zip(pts, pts[1:]):
        dt, dp = t1 - t0, p1 - p0
        assert dt >= -1e-9 and dp >= -1e-6, ("playhead goes back", (t0, p0), (t1, p1))
        assert abs(dp) < 1e-6 or abs(dp - dt) < 1e-6, ("playhead piece is neither a stall nor real-time", (t0, p0), (t1, p1))
    out: list[tuple[float, float]] = []
    for pt in pts:
        if len(out) >= 2:
            (ta, pa), (tb, pb) = out[-2], out[-1]
            if (abs((pb - pa) - (tb - ta)) < 1e-6 and abs((pt[1] - pb) - (pt[0] - tb)) < 1e-6) or (abs(pb - pa) < 1e-6 and abs(pt[1] - pb) < 1e-6):
                out[-1] = pt
                continue
        out.append(pt)
    return out


def policy_for15(arm: str, seed: int, port: str) -> tuple[Any, Any, int]:
    if port == "dashjs14" and arm in ("dashjs_throughput", "dashjs_bola"):      # as round8/run8.py install_ml()
        import dashjs14 as D
        key = f"dj14_{arm}"
        if key not in sim14._D["pols"]:
            sim14._D["pols"][key] = D.build(arm)
        pol = sim14._D["pols"][key]
        return sim14._watch(pol), pol.fetch_rule, sim14.DASH_FIRST_RUNG
    return sim14.policy_for(arm, seed)


def session(arm: str, w: Any, seed: int = 0, o: Opts = ON) -> Any:
    pol, rule, first = policy_for15(arm, seed, o.port)
    if arm.startswith("released") and o.puffer_first_rung:
        first = o.puffer_first_rung                      # start-rung fix (Opts.puffer_first_rung): the first request is this rung, nothing else changes
    if arm.startswith("released"):
        import released14 as rel
        import settings15
        pk = int(settings15.get("R15_PLAN_K", str(K)))
        if pk == K:
            rel.bind_sim(pol, w, sim14._D["C"]._W["tcp"])
        else:                                            # DECISIONS 10:35Z: bind the Puffer arm to the video length pk (the session itself still ends at K)
            import abr.eval.simulator as SIM
            f0 = SIM.n_segments_for
            SIM.n_segments_for = lambda trace, ladder: pk
            try:
                rel.bind_sim(pol, w, sim14._D["C"]._W["tcp"])
            finally:
                SIM.n_segments_for = f0
    return run_session15(pol, rule, w, first, is_native(arm), o)


def play(arm: str, i: int, w: Any, o: Opts = ON, all_seeds: bool = False) -> dict[str, Any]:
    sc = sim14.score14
    def one(sd: int) -> dict[str, Any]:
        s = session(arm, w, sd, o)
        return {**sc.score14(s, K), "sim15": dict(s.sim15)}
    if arm == "ml":
        seeds = range(5) if all_seeds else [i % 5]
        per = {str(sd): one(sd) for sd in seeds}
        unit = per[str(i % 5)]
        return {"arm": "ml", "i": i, "name": w.name, "seed": i % 5, "ml": unit, "m": unit, "per_seed": per}
    return {"arm": arm, "i": i, "name": w.name, "m": one(0)}
