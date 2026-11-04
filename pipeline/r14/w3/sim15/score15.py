"""sim15 scoring modes.  Development only.  Pinned metric code (sim14/score14 -> metrics_pinned/, sha256 checked) is called, never edited.

Three ways to turn a sim15 session (per-index copies with arrival times + playhead, session.sim15 recorded with Opts(log=True)) into metrics:
  onscreen_tw      PRIMARY.  The time-weighted copy-on-screen rule of onscreen.py: per segment the displayed copies, weighted by shown media time.
                   VMAF, the Yin bitrate term (delivered kbit/s of the copy), delivered bitrate, worst-segment values and the P.1203 I13 segments are
                   the display-time-weighted averages / the copies split into sub-segments in display order (one P.1203 segment per displayed copy,
                   duration = shown seconds, bitrate = that copy's delivered kbit/s).  Switch count/magnitude: the rendered rung changes along the
                   display timeline (consecutive equal rungs merged; a replacement that lands mid-segment is a switch at that instant).
                   Stalls, startup, rebuffer ratio: those of the simulator (identical in all three modes).
  last_download    sensitivity A: per index the LAST downloaded copy whatever its arrival time (what cta2066.played_segments / score_rows.py do).
  strict_in_time   sensitivity B: per index the latest copy that arrived before the playhead reached the segment start (sim15's session.rungs,
                   what every older row of cand15/runs holds).
last_download and strict_in_time are single-rung-per-index and go through score14.score14 unchanged.  onscreen_tw with exactly one copy shown per
segment equals score14.score14 of those rungs (tested: test_onscreen.py).
"""
from __future__ import annotations

import logging
import sys
from pathlib import Path
from types import SimpleNamespace
from typing import Any

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
for _p in (HERE, W3 / "sim14"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
import onscreen as OS  # noqa: E402
import sim14  # noqa: E402

MODES = ("onscreen_tw", "last_download", "strict_in_time")
MIN_SUB_S = 0.0     # sub-segments shorter than this are dropped from the P.1203 input (0: none dropped)


def _clone(session: Any, rungs: list[int]) -> Any:
    return SimpleNamespace(rungs=tuple(rungs), rebuffer_s=session.rebuffer_s, startup_s=session.startup_s, abandons=session.abandons)


def _p1203_scores(log_dom: list[dict[str, Any]], shares: list[dict[int | None, float]], vmaf: dict[str, Any], seg_s: float) -> float | None:
    """P.1203 O46 with one I13 segment per displayed copy (same field formulas as pinned p1203_inputs.p1203_input)."""
    sim14.score14.load()
    import p1203_inputs as PI
    try:
        from itu_p1203 import P1203Standalone
    except ImportError:
        return None
    import contextlib
    import io
    import ladder14 as L
    rend = {int(r): {"codec": "h264", "fps": float(vmaf.get("fps", 24)), "resolution": res} for r, res in vmaf.get("resolution", {}).items()}
    inp = PI.p1203_input(log_dom, rend)
    segs, t = [], 0.0
    for k, sh in enumerate(shares):
        for r, d in sh.items():
            if r is None or d <= MIN_SUB_S:
                continue
            rr = {**PI.DEFAULT_REND, "resolution": PI.R14_RES.get(int(r), PI.DEFAULT_REND["resolution"]), **rend.get(int(r), {})}
            segs.append({"bitrate": round(int(L.SIZES_BYTES[r][k]) * 8 / seg_s / 1e3, 3), "codec": rr["codec"], "duration": round(d, 6),
                         "fps": rr["fps"], "resolution": rr["resolution"], "start": round(t, 6)})
            t += d
    inp["I13"] = {"segments": segs, "streamId": 1}
    logging.disable(logging.WARNING)                  # itu_p1203 warns "O21 has no scores" (no audio track) on every call
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            r = P1203Standalone(inp).calculate_complete()
    finally:
        logging.disable(logging.NOTSET)
    return float(r["O46"])


def score_onscreen(session: Any, copies: list, playhead: list, k_seg: int = sim14.K, with_p1203: bool = True) -> dict[str, Any]:
    import ladder14 as L
    sc = sim14.score14
    ss = sc.load()
    import cta2066
    import yin_qoe
    seg_s = sim14.score14.SEG_S
    shares = OS.onscreen_shares(copies[:k_seg], playhead, seg_s)
    miss = sum(sh.get(None, 0.0) for sh in shares)
    assert miss < 1e-6, ("seconds shown before any copy had arrived", miss)
    for sh in shares:
        assert abs(sum(sh.values()) - seg_s) < 1e-6, sh
    dom = [OS.dominant(sh) for sh in shares]
    ses = _clone(session, dom)
    vmaf = L.table()
    logging.disable(logging.WARNING)
    try:
        log = sc.session_log(ses, k_seg)
        m = ss.score(log, vmaf, list(L.BITRATES_KBPS))          # stalls/startup/ratio exact; the rung-dependent fields are replaced below
    finally:
        logging.disable(logging.NOTSET)
    v = [sum(d * vmaf["per_segment"][str(r)][k] for r, d in sh.items()) / seg_s for k, sh in enumerate(shares)]
    rate = [sum(d * (int(L.SIZES_BYTES[r][k]) * 8 / seg_s / 1e3) for r, d in sh.items()) / seg_s for k, sh in enumerate(shares)]
    reb, st0 = m["stall_duration_s"], m["startup_time_s"]
    m["vmaf_mean"] = sum(v) / len(v)
    m["yin_qoe_vmaf"] = yin_qoe.yin_vmaf_qoe(v, reb, st0)
    m["worst_segment_vmaf"] = min(v)
    m["vmaf_p5"] = sorted(v)[int(0.05 * (len(v) - 1))]
    m["yin_qoe_bitrate"] = yin_qoe.yin_bitrate_qoe(rate, reb, st0)
    m["delivered_bitrate_kbps"] = sum(rate) / len(rate)
    m["worst_segment_bitrate_kbps"] = min(rate)
    tl = OS.timeline(shares)
    qc = [{"type": "quality_change", "from_rung": a[0], "to_rung": b[0]} for a, b in zip(tl, tl[1:])]
    sw = cta2066.switches(qc, list(L.BITRATES_KBPS))
    m.update(sw)
    m["worst_switch_step_rungs"] = float(max((abs(e["to_rung"] - e["from_rung"]) for e in qc), default=0))
    if with_p1203:
        m["p1203_o46"] = _p1203_scores(log, shares, vmaf, seg_s)
    else:
        m["p1203_o46"] = None
    m["primary"] = {k: m[k] for k in ss.PRIMARY}
    m.update({"yin_qoe": m["yin_qoe_bitrate"], "stall_s": m["stall_duration_s"], "startup_s": m["startup_time_s"], "bitrate_kbps": m["delivered_bitrate_kbps"],
              "switches": m["switch_count"], "p1203": m["p1203_o46"], "n_segments": float(k_seg), "abandons": float(session.abandons)})
    return m


def score_modes(session: Any, k_seg: int = sim14.K, with_p1203: bool = True) -> dict[str, dict[str, Any]]:
    """{mode: metric dict} for the three modes; needs a session run with Opts(log=True)."""
    st = session.sim15
    copies, ph = st["copies"], st["playhead"]
    out = {"onscreen_tw": score_onscreen(session, copies, ph, k_seg, with_p1203)}
    out["last_download"] = sim14.score14.score14(_clone(session, OS.last_download(copies)[:k_seg]), k_seg, with_p1203)
    out["strict_in_time"] = sim14.score14.score14(_clone(session, OS.strict_in_time(copies, ph)[:k_seg]), k_seg, with_p1203)
    return out
