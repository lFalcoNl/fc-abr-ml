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

The extended benchmark (benchmark_metrics, used from the RC-ABR v2 study on) adds:

* the QoE decomposition: utility (mean Mb/s), stall penalty, smoothness penalty, so a score difference
  can be read off its parts,
* stalls per minute of media and the longest single stall,
* the 10th percentile of segment bitrate and the share of segments at the lowest rung,
* mean switch size (rungs per switch) and oscillations (a switch reversed by the next switch within
  three segments),
* data downloaded (MB),
* the share of decisions (after the first) taken with less than 2 s of buffer, and the mean buffer then,
* the policy's decision time (ms, wall clock, descriptive only),
* P.1203 O35 (audiovisual quality without stalls) and O23 (stalling quality) next to O46.

Report-level tail metrics over sessions (tail_stats): median, 10th percentile and CVaR10 (mean of the
worst 10% of sessions).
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


def p1203_scores(session: Session) -> dict[str, float] | None:
    """P.1203 O46 (overall MOS), O35 (audiovisual quality) and O23 (stalling quality).

    None when itu-p1203 is not installed.
    """
    try:
        from itu_p1203 import P1203Standalone
    except ImportError:
        return None
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        r = P1203Standalone(p1203_input(session)).calculate_complete()
    return {k: float(r[k]) for k in ("O46", "O35", "O23")}


def p1203_o46(session: Session) -> float | None:
    """Overall MOS (1..5), or None when itu-p1203 is not installed."""
    r = p1203_scores(session)
    return None if r is None else r["O46"]


LOW_BUFFER_S = 2.0
OSC_WINDOW = 3         # a switch undone by the next switch within this many segments is an oscillation


def benchmark_metrics(session: Session) -> dict[str, float]:
    """The extended per-session benchmark (see the module docstring).

    Buffer, download and decision time metrics appear only when the simulator recorded them.
    """
    n = session.n_segments
    if n == 0:
        return {}
    lad = session.ladder
    seg_s = lad.segment_duration_s
    q = faithful_qoe(session, 16.0)
    wait = q.total_rebuffer_s + session.startup_s
    kb = sorted(lad.bitrates_kbps[r] for r in session.rungs)
    sw = [(i, session.rungs[i] - session.rungs[i - 1]) for i in range(1, n) if session.rungs[i] != session.rungs[i - 1]]
    osc = sum(1 for (i, d), (j, e) in zip(sw, sw[1:], strict=False) if d * e < 0 and j - i <= OSC_WINDOW)
    out: dict[str, float] = {
        "qoe_utility": q.mean_bitrate_mbps,
        "qoe_stall_pen": 16.0 * wait / n,
        "qoe_smooth_pen": q.smoothness_penalty,
        "stalls_per_min": 60.0 * q.stall_events / (n * seg_s),
        "longest_stall_s": max([*session.rebuffer_s, session.startup_s]),
        "p10_bitrate_mbps": kb[int(0.1 * (n - 1))] / 1000.0,
        "lowest_share": sum(1 for r in session.rungs if r == 0) / n,
        "switch_size": sum(abs(d) for _, d in sw) / len(sw) if sw else 0.0,
        "oscillations": float(osc),
        "data_mb": sum(lad.bitrates_kbps[r] for r in session.rungs) * seg_s / 8000.0,
    }
    if len(session.buffer_before_s) > 1:
        b = session.buffer_before_s[1:]      # the first decision is always at an empty buffer
        out["low_buffer_share"] = sum(1 for x in b if x < LOW_BUFFER_S) / len(b)
        out["mean_buffer_s"] = sum(b) / len(b)
    if session.decide_s:
        out["decide_ms"] = 1000.0 * sum(session.decide_s) / len(session.decide_s)
    return out


def tail_stats(values: Any) -> dict[str, float]:
    """Mean, median, 10th percentile and CVaR10 (mean of the worst 10%, at least one session)."""
    import numpy as np
    v = np.sort(np.asarray(values, dtype=float))
    k = max(1, int(np.ceil(0.1 * len(v))))
    return {"mean": float(v.mean()), "median": float(np.median(v)), "p10": float(np.percentile(v, 10)),
            "cvar10": float(v[:k].mean())}


def session_metrics(session: Session, trace: Trace | None = None, with_p1203: bool = True,
                    extended: bool = False) -> dict[str, float]:
    """Every per-session metric of the hard-scenario report, as plain floats.

    ``extended`` adds benchmark_metrics and the P.1203 O35/O23 sub-scores; the default keys are unchanged.
    """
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
    if extended:
        out.update(benchmark_metrics(session))
    if with_p1203:
        r = p1203_scores(session)
        if r is not None:
            out["p1203_o46"] = r["O46"]
            if extended:
                out["p1203_o35"], out["p1203_o23"] = r["O35"], r["O23"]
    return out


# (key, label, +1 if higher is better, -1 if lower is better, 0 descriptive) in report order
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

# the extended benchmark, appended after METRIC_TABLE in reports that use session_metrics(extended=True)
BENCH_TABLE: tuple[tuple[str, str, int], ...] = (
    ("qoe_utility", "QoE part: utility (Mb/s)", +1),
    ("qoe_stall_pen", "QoE part: stall penalty", -1),
    ("qoe_smooth_pen", "QoE part: smoothness penalty", -1),
    ("p1203_o35", "P.1203 O35 audiovisual quality", +1),
    ("p1203_o23", "P.1203 O23 stalling quality", +1),
    ("stalls_per_min", "stalls per minute", -1),
    ("longest_stall_s", "longest stall s", -1),
    ("p10_bitrate_mbps", "p10 segment bitrate Mb/s", +1),
    ("lowest_share", "lowest-rung share", -1),
    ("switch_size", "mean switch size (rungs)", -1),
    ("oscillations", "oscillations", -1),
    ("data_mb", "data downloaded MB", 0),     # descriptive: neither direction is better
    ("low_buffer_share", "decisions at buffer < 2 s", -1),
    ("mean_buffer_s", "mean buffer s", +1),
    ("decide_ms", "decision time ms", -1),
)
