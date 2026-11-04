"""sim15 scoring modes.  Development only.  Pinned metric code (sim14/score14 -> metrics_pinned/, sha256 checked) is called, never edited.

Three ways to turn a sim15 session (per-index copies with arrival times + playhead, session.sim15 recorded with Opts(log=True)) into metrics:
  onscreen_tw      PRIMARY.  The time-weighted copy-on-screen rule of onscreen.py: per segment the displayed copies, weighted by shown media time.
                   This is W1's rule (claude/r14-w1 9b26e43d realdash14/score_rows.py, vendored for the equality test in w1_ref/): vmaf_mean and the Yin
                   quality sums are display-time-weighted over the shown copies; Yin smoothness, P.1203, switch count/magnitude, delivered bitrate and
                   vmaf_p5 use the per-segment DOMINANT copy (shown longest); yin_qoe_bitrate_twsplit (extra) counts mid-segment switches as switches.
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


def _clone(session: Any, rungs: list[int]) -> Any:
    return SimpleNamespace(rungs=tuple(rungs), rebuffer_s=session.rebuffer_s, startup_s=session.startup_s, abandons=session.abandons)


def _linear(qd: list[tuple[float, float]], reb: float, st0: float, lam: float, mu: float, mus: float, seq: list[float] | None = None) -> float:
    """W1's _linear (realdash14/score_rows.py 9b26e43d): Yin linear QoE with a time-weighted quality sum; smoothness over `seq` (per-segment dominant-copy
    values) when given, else over the slices.  With one full-length slice per segment it equals yin_qoe.linear_qoe exactly."""
    tot = sum(d for _, d in qd)
    n = tot / 2.0
    q = [x for x, _ in qd] if seq is None else seq
    smooth = sum(abs(b - a) for a, b in zip(q, q[1:]))
    return (sum(x * d / 2.0 for x, d in qd) - lam * smooth - mu * reb - mus * st0) / n


def score_onscreen(session: Any, copies: list, playhead: list, k_seg: int = sim14.K, with_p1203: bool = True) -> dict[str, Any]:
    """onscreen_tw = W1's rule (realdash14/score_rows.py 9b26e43d onscreen()/rule_metrics()): stalls/startup exact; vmaf_mean, Yin terms time-weighted over the
    shown copies; Yin smoothness, P.1203, switch counts, delivered bitrate, vmaf_p5 on the per-segment DOMINANT copy (shown longest); worst_segment_vmaf over the slices;
    plus yin_qoe_bitrate_twsplit (mid-segment switches count as switches)."""
    import ladder14 as L
    sc = sim14.score14
    ss = sc.load()
    import yin_qoe
    seg_s = sc.SEG_S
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
        m = ss.score(log, vmaf, list(L.BITRATES_KBPS)) if with_p1203 else sc.score14(ses, k_seg, False)
    finally:
        logging.disable(logging.NOTSET)
    pv = vmaf["per_segment"]
    sl_v = [(pv[str(r)][k], d) for k, sh in enumerate(shares) for r, d in sh.items()]
    sl_r = [(int(L.SIZES_BYTES[r][k]) * 8 / seg_s / 1e3, d) for k, sh in enumerate(shares) for r, d in sh.items()]
    dom_v = [pv[str(r)][k] for k, r in enumerate(dom)]
    dom_r = [int(L.SIZES_BYTES[r][k]) * 8 / seg_s / 1e3 for k, r in enumerate(dom)]
    reb, st0 = m["stall_duration_s"], m["startup_time_s"]
    m["vmaf_mean"] = sum(q * d for q, d in sl_v) / sum(d for _, d in sl_v)
    m["yin_qoe_bitrate"] = _linear(sl_r, reb, st0, yin_qoe.LAMBDA, yin_qoe.MU, yin_qoe.MU_S, dom_r)
    m["yin_qoe_bitrate_twsplit"] = _linear(sl_r, reb, st0, yin_qoe.LAMBDA, yin_qoe.MU, yin_qoe.MU_S)
    m["yin_qoe_vmaf"] = _linear(sl_v, reb, st0, yin_qoe.LAMBDA_V, yin_qoe.MU_V, yin_qoe.MU_S_V, dom_v)
    m["worst_segment_vmaf"] = min(q for q, _ in sl_v)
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
