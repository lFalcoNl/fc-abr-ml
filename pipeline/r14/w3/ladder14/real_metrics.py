"""R14 metrics from a simulator Session on the real-media ladder: ``metrics14(session)``.

Primary (DECISIONS.md 2026-11-03 22:20Z):
  yin_qoe          Yin et al. SIGCOMM 2015 linear QoE, published Balanced weights (lambda 1, mu = mu_s = 3000 per s), q = delivered
                   kbit/s of each played segment; per-segment mean. W2's code, vendored unchanged (w2_yin_qoe.py), the same call as
                   W2's score_session.py: yin_bitrate_qoe(rates, stall_s, startup_s).
  rebuffer_ratio   CTA-2066 (as W2's cta2066.metrics): stall_s / (stall_s + media_s); media_s = played segments x 2 s.
  vmaf_mean        mean of vmaf_table.per_segment[rung][seg % 76] over the played segments (libvmaf vmaf_v0.6.1).
Secondary: stall_count, stall_s, startup_s, bitrate_kbps (delivered, bytes*8/duration), switches, switch_mag_rungs/kbps,
  yin_qoe_vmaf (W2's variant, NOT from Yin: q = VMAF, mu = mu_s = 100), p1203 (ITU-T P.1203 O46 via itu_p1203, video only, as
  W2's p1203_inputs: h264, 24 fps, per-segment delivered bitrate, resolution of the rung, 1920x1080 PC display; None if the package
  is missing), abandons.

Session-to-event-log mapping (the simulator has no event log): every simulated segment is a played segment (the harness's
convention: rebuffer_ratio there also uses n x segment_duration; content still in the buffer when the window ends is counted as
played); startup_s = Session.startup_s (time to fill the startup buffer = play_request -> first_frame); a stall is a segment
whose download outlasted the buffer (rebuffer_s > 1e-6), its duration is rebuffer_s; the segment index of position k is k
(the session starts at the beginning of the excerpt and loops after 76).

``max_segments`` truncates the session to its first N segments (rebuffer/rung lists; startup kept): metrics14(s, 50) is the
~100-s session the browser test will play.
"""
from __future__ import annotations

import contextlib
import io
from typing import Any

import ladder14 as L
import w2_yin_qoe as Y


def played(session: Any, max_segments: int | None = None) -> tuple[list[int], list[float]]:
    n = session.n_segments if max_segments is None else min(session.n_segments, int(max_segments))
    return list(session.rungs[:n]), [float(x) for x in session.rebuffer_s[:n]]


def p1203_input(rungs: list[int], rebuf: list[float], startup_s: float) -> dict[str, Any]:
    segs, stalls, t = [], [], 0.0
    if startup_s > 0:
        stalls.append([0.0, round(startup_s, 6)])
    for k, (r, rb) in enumerate(zip(rungs, rebuf, strict=True)):
        if rb > 1e-6:
            stalls.append([round(t, 6), round(rb, 6)])
        segs.append({"bitrate": round(L.SIZES_BYTES[r][k % L.N_SEG] * 8 / L.SEG_S / 1e3, 3), "codec": "h264",
                     "duration": L.SEG_S, "fps": 24.0, "resolution": L.RESOLUTION[r], "start": round(t, 6)})
        t += L.SEG_S
    return {"I11": {"segments": [], "streamId": 1}, "I13": {"segments": segs, "streamId": 1},
            "I23": {"stalling": stalls, "streamId": 1},
            "IGen": {"device": "pc", "displaySize": "1920x1080", "viewingDistance": "150cm"}}


def p1203_o46(rungs: list[int], rebuf: list[float], startup_s: float) -> float | None:
    try:
        from itu_p1203 import P1203Standalone
    except ImportError:
        return None
    import logging
    for n in list(logging.root.manager.loggerDict):
        if "p1203" in n.lower():
            logging.getLogger(n).setLevel(logging.ERROR)
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return float(P1203Standalone(p1203_input(rungs, rebuf, startup_s)).calculate_complete()["O46"])


def metrics14(session: Any, max_segments: int | None = None, with_p1203: bool = True) -> dict[str, float | None]:
    rungs, rebuf = played(session, max_segments)
    n = len(rungs)
    if n == 0:
        raise ValueError("empty session")
    startup = float(session.startup_s)
    stall_s = sum(rebuf)
    rates = [L.SIZES_BYTES[r][k % L.N_SEG] * 8 / L.SEG_S / 1e3 for k, r in enumerate(rungs)]      # kbit/s delivered
    vm = [L.VMAF[r][k % L.N_SEG] for k, r in enumerate(rungs)]
    media_s = n * L.SEG_S
    sw = [(a, b) for a, b in zip(rungs, rungs[1:]) if a != b]
    out: dict[str, float | None] = {
        "yin_qoe": Y.yin_bitrate_qoe(rates, stall_s, startup),
        "rebuffer_ratio": stall_s / (stall_s + media_s),
        "vmaf_mean": sum(vm) / n,
        "stall_count": float(sum(1 for x in rebuf if x > 1e-6)),
        "stall_s": stall_s,
        "startup_s": startup,
        "bitrate_kbps": sum(rates) / n,
        "switches": float(len(sw)),
        "switch_mag_rungs": float(sum(abs(b - a) for a, b in sw)),
        "switch_mag_kbps": float(sum(abs(L.BITRATES_KBPS[b] - L.BITRATES_KBPS[a]) for a, b in sw)),
        "yin_qoe_vmaf": Y.yin_vmaf_qoe(vm, stall_s, startup),
        "longest_stall_s": max([0.0, *rebuf]),
        "n_segments": float(n),
        "abandons": float(session.abandons) if max_segments is None else None,
    }
    out["p1203"] = p1203_o46(rungs, rebuf, startup) if with_p1203 else None
    return out
