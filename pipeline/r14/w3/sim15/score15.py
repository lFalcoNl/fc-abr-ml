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
import onscreen as OS  # noqa: E402   (own implementation: kept as a cross-check, tested equal to W1's in test_screen_v2.py)
import sim14  # noqa: E402
import hashlib  # noqa: E402
import importlib.util  # noqa: E402

W1_ONSCREEN = HERE / "w1_ref" / "onscreen_af6f45bc.py"
W1_SHA256 = "3fa692b7ab48a2260e58bc2dc897a41aaab30052364e9a8195e3deddce079c95"        # git show af6f45bc:realdash14/onscreen.py (claude/r14-w1)
_W1: dict[str, Any] = {}


def w1_onscreen() -> Any:
    """W1's shared rule module, vendored byte-identical (sha256 checked); the scorer calls this, not onscreen.py."""
    if "m" not in _W1:
        assert hashlib.sha256(W1_ONSCREEN.read_bytes()).hexdigest() == W1_SHA256, "vendored W1 onscreen.py changed"
        sp = importlib.util.spec_from_file_location("w1_onscreen_af6f45bc", W1_ONSCREEN)
        mod = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(mod)
        _W1["m"] = mod
    return _W1["m"]


def w1_rule(session: Any, copies: list, playhead: list, k_seg: int) -> dict[str, Any]:
    """W1's onscreen() on a sim15 session (seconds clock): stall intervals = the flat pieces of the playhead after the first frame, session end = media 2K."""
    ph = playhead
    t_ff = None
    stalls = []
    for (t0, p0), (t1, p1) in zip(ph, ph[1:]):
        if abs(p1 - p0) < 1e-9 and t1 > t0 + 1e-9 and (t_ff is None or t0 > t_ff) and p0 > 1e-9:
            stalls.append((t0, t1))
    t_ff = ph[0][0]
    import ladder14 as L
    cb = {k: [{"t": a, "rung": r, "bytes": int(L.SIZES_BYTES[r][k]), "index": k} for r, a in cs] for k, cs in enumerate(copies[:k_seg])}
    return w1_onscreen().onscreen(cb, t_ff, stalls, sim14.score14.SEG_S * k_seg, sim14.score14.SEG_S, ticks_per_s=1.0)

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


def score_onscreen(session: Any, copies: list, playhead: list, k_seg: int = sim14.K, with_p1203: bool = True, rule: Any = None) -> dict[str, Any]:
    """onscreen_tw = W1's rule (realdash14/score_rows.py 9b26e43d onscreen()/rule_metrics()): stalls/startup exact; vmaf_mean, Yin terms time-weighted over the
    shown copies; Yin smoothness, P.1203, switch counts, delivered bitrate, vmaf_p5 on the per-segment DOMINANT copy (shown longest); worst_segment_vmaf over the slices;
    plus yin_qoe_bitrate_twsplit (mid-segment switches count as switches)."""
    import ladder14 as L
    sc = sim14.score14
    ss = sc.load()
    import yin_qoe
    seg_s = sc.SEG_S
    w1 = w1_rule(session, copies, playhead, k_seg) if rule is None else rule
    tw = w1["slices"]["tw"]
    assert len({int(c["index"]) for c, _ in tw}) == k_seg
    for k in range(k_seg):
        assert abs(sum(d for c, d in tw if c["index"] == k) - seg_s) < 1e-6, k
    dom = [int(w1["dominant"][k]["rung"]) for k in range(k_seg)]
    ses = _clone(session, dom)
    vmaf = L.table()
    logging.disable(logging.WARNING)
    try:
        log = sc.session_log(ses, k_seg)
        m = ss.score(log, vmaf, list(L.BITRATES_KBPS)) if with_p1203 else sc.score14(ses, k_seg, False)
    finally:
        logging.disable(logging.NOTSET)
    pv = vmaf["per_segment"]
    sl_v = [(pv[str(c["rung"])][int(c["index"])], d) for c, d in tw]
    sl_r = [(c["bytes"] * 8 / seg_s / 1e3, d) for c, d in tw]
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
    """{mode: metric dict} for the three modes (W1's slices); needs a session run with Opts(log=True)."""
    st = session.sim15
    w1 = w1_rule(session, st["copies"], st["playhead"], k_seg)
    out = {"onscreen_tw": score_onscreen(session, st["copies"], st["playhead"], k_seg, with_p1203, rule=w1)}
    out["last_download"] = sim14.score14.score14(_clone(session, [int(c["rung"]) for c, _ in w1["slices"]["lastdl"]]), k_seg, with_p1203)
    out["strict_in_time"] = sim14.score14.score14(_clone(session, [int(c["rung"]) for c, _ in w1["slices"]["strict"]]), k_seg, with_p1203)
    return out
