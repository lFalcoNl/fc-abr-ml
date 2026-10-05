"""Secondary per-session metrics for the hard-scenario comparison (HARD_SCENARIO_RULE.md).

The primary metric stays the faithful linear QoE (mu = R_max = 16, startup priced). Everything here is
reported next to it so no conclusion rests on one number:

* QoE re-scored at mu = 4.3 and mu = 50 (sensitivity to the stall weight),
* log QoE (Pensieve's QoE_log: log(R / R_min) utility, stall weight 2.66, log smoothness),
* HD QoE (Pensieve's QoE_hd: piecewise utility favouring HD rungs, stall weight 8),
* stall counts and seconds, startup delay, rebuffer ratio, any-stall indicator,
* bitrate, switches, share of segments at HD (>= 3 Mb/s) and at the top rung,
* bandwidth utilization (delivered bitrate over the trace's mean bandwidth),
* ITU-T P.1203 mode 0 overall MOS (O46), when the reference package is installed.
"""

from __future__ import annotations

import math
from typing import Any

from abr.data.traces import Trace
from abr.eval.metrics import Session, faithful_qoe, rebuffer_ratio

MU_LOG = 2.66          # Pensieve QoE_log stall weight
MU_HD = 8.0            # Pensieve QoE_hd stall weight
HD_KBPS = 3000         # 720p and above
# Pensieve's QoE_hd utility table maps its 6-rung ladder to 1,2,3,12,15,20; on this 8-rung ladder the
# same shape is kept: low rungs count their Mb/s, HD rungs get the large step.
_HD_UTIL = {200: 1.0, 400: 1.0, 800: 2.0, 1500: 3.0, 3000: 12.0, 6000: 15.0, 10000: 18.0, 16000: 20.0}
P1203_LADDER = {200: "256x144", 400: "426x240", 800: "640x360", 1500: "854x480", 3000: "1280x720",
                6000: "1920x1080", 10000: "2560x1440", 16000: "3840x2160"}


def _log_qoe(session: Session) -> float:
    kb = [session.ladder.bitrates_kbps[r] for r in session.rungs]
    n = len(kb)
    lq = [math.log(k / kb_min) for k, kb_min in zip(kb, [session.ladder.bitrates_kbps[0]] * n, strict=True)]
    smooth = sum(abs(lq[i] - lq[i - 1]) for i in range(1, n))
    wait = sum(session.rebuffer_s) + session.startup_s
    return (sum(lq) - MU_LOG * wait - smooth) / n


def _hd_qoe(session: Session) -> float:
    u = [_HD_UTIL.get(session.ladder.bitrates_kbps[r], session.ladder.mbps(r)) for r in session.rungs]
    n = len(u)
    smooth = sum(abs(u[i] - u[i - 1]) for i in range(1, n))
    wait = sum(session.rebuffer_s) + session.startup_s
    return (sum(u) - MU_HD * wait - smooth) / n


def p1203_input(session: Session) -> dict[str, Any]:
    """P.1203 mode 0 input from a simulated session.

    Each segment is media of segment_duration_s at its rung's nominal bitrate; a rebuffer before a
    segment becomes a stall at the media time reached; the startup wait is an initial-loading stall at
    media time 0 (the simulator prices it, so the MOS model sees it too).
    """
    seg_s = session.ladder.segment_duration_s
    segs: list[dict[str, Any]] = []
    stalls: list[list[float]] = []
    if session.startup_s > 0.05:
        stalls.append([0.0, round(session.startup_s, 6)])
    media_t = 0.0
    for rung, reb in zip(session.rungs, session.rebuffer_s, strict=True):
        if reb > 0.05:
            stalls.append([round(media_t, 6), round(reb, 6)])
        kbps = session.ladder.bitrates_kbps[rung]
        if segs and segs[-1]["bitrate"] == kbps:
            segs[-1]["duration"] += seg_s
        else:
            segs.append({"bitrate": kbps, "codec": "h264", "duration": seg_s, "fps": 30.0,
                         "resolution": P1203_LADDER.get(kbps, "1920x1080"), "start": media_t})
        media_t += seg_s
    for s in segs:
        s["duration"] = round(s["duration"], 6)
    return {"I11": {"segments": [], "streamId": 1},
            "I13": {"segments": segs, "streamId": 1},
            "I23": {"stalling": stalls, "streamId": 1},
            "IGen": {"device": "pc", "displaySize": "3840x2160", "viewingDistance": "150cm"}}


def p1203_o46(session: Session) -> float | None:
    """Overall MOS (1..5), or None when itu-p1203 is not installed."""
    try:
        from itu_p1203 import P1203Standalone
    except ImportError:
        return None
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return float(P1203Standalone(p1203_input(session)).calculate_complete()["O46"])


def session_metrics(session: Session, trace: Trace | None = None, with_p1203: bool = True) -> dict[str, float]:
    """Every per-session metric of the hard-scenario report, as plain floats."""
    q16 = faithful_qoe(session, 16.0)
    n = max(1, session.n_segments)
    kb = [session.ladder.bitrates_kbps[r] for r in session.rungs]
    out: dict[str, float] = {
        "qoe": q16.qoe,
        "qoe_mu4.3": faithful_qoe(session, 4.3).qoe,
        "qoe_mu50": faithful_qoe(session, 50.0).qoe,
        "log_qoe": _log_qoe(session),
        "hd_qoe": _hd_qoe(session),
        "bitrate_mbps": q16.mean_bitrate_mbps,
        "rebuffer_s": q16.total_rebuffer_s,
        "stall_events": float(q16.stall_events),
        "any_stall": 1.0 if q16.stall_events > 0 else 0.0,
        "startup_s": session.startup_s,
        "rebuffer_ratio": rebuffer_ratio(session),
        "switches": float(q16.switches),
        "smoothness": q16.smoothness_penalty,
        "hd_share": sum(1 for k in kb if k >= HD_KBPS) / n,
        "top_share": sum(1 for r in session.rungs if r == session.ladder.n_rungs - 1) / n,
    }
    if trace is not None:
        mean_bw = sum(s.bandwidth_kbps for s in trace.samples) / max(1, len(trace.samples))
        out["utilization"] = (sum(kb) / n) / mean_bw if mean_bw > 0 else 0.0
    if with_p1203:
        o = p1203_o46(session)
        if o is not None:
            out["p1203_o46"] = o
    return out


# (key, label, +1 if higher is better else -1) in report order
METRIC_TABLE: tuple[tuple[str, str, int], ...] = (
    ("qoe", "QoE mu 16 (primary)", +1),
    ("qoe_mu4.3", "QoE mu 4.3", +1),
    ("qoe_mu50", "QoE mu 50", +1),
    ("log_qoe", "log QoE", +1),
    ("hd_qoe", "HD QoE", +1),
    ("p1203_o46", "P.1203 O46 MOS", +1),
    ("bitrate_mbps", "bitrate Mb/s", +1),
    ("utilization", "bandwidth utilization", +1),
    ("hd_share", "HD share (>= 3 Mb/s)", +1),
    ("rebuffer_s", "rebuffer s", -1),
    ("stall_events", "stall events", -1),
    ("any_stall", "sessions with a stall", -1),
    ("rebuffer_ratio", "rebuffer ratio", -1),
    ("startup_s", "startup s", -1),
    ("switches", "switches", -1),
    ("smoothness", "smoothness penalty", -1),
)
