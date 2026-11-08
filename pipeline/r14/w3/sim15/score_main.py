"""Re-score stored v2 rows (copies + arrivals + playhead) with main's CURRENT metric code (pipeline/r14/metrics at main 53b0c107: Yin q = nominal ladder rate,
SSIM-dB / Puffer objective / Yin weight presets / byte totals), vendored in metrics_main/ (byte-identical, sha256 checked against the vendored MANIFEST = main's bytes).
Independent of sim14.score14 (frozen, old pins).  Pure function of a row: no simulator needed.

    rescore_row(row) -> (m, alt)     m = onscreen_tw metrics, alt = {last_download|strict_in_time: fields that differ from m}   (same layout as the sim writes)

Event log rebuilt from the row (W1's format): play_request t=0; first_frame/playing at the playhead's first breakpoint; waiting/playing at the playhead's flat pieces; one
segment_loaded per stored copy (bytes = the encode size of that rung/index, same table as the simulator's); session_end at first_frame + 100 s + stalls, media_time 100;
a flat playhead piece at the end of the media (position 2K: a tail replacement draining an empty buffer after the last segment) is the end of the stream, not a stall (the simulator does not charge it either); quality_change events at the wall instants the dominant copy changes between consecutive segments.
Modes (W1's vendored sim15/w1_ref/onscreen_af6f45bc.py gives the slices):
  onscreen_tw    vmaf_mean, yin_qoe_vmaf, Yin bitrate terms (nominal rate, delivered-bytes variant, weight presets), ssim_db_mean and puffer_objective: time-weighted quality sums over the
                 shown copies; smoothness / switch counts / P.1203 / SSIM abs change on the per-segment DOMINANT copy; yin_qoe_bitrate_twsplit (smoothness over the slices);
                 worst_segment_vmaf over the slices.  (W1's rule extended to the item-6 secondaries by the same construction; W1 specified vmaf and the Yin terms.)
  strict_in_time / last_download   main's score_session.score on a log whose played copy per index is W1's strict / lastdl copy (all copies stay in the log: byte totals are exact).
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import logging
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
MM = HERE / "metrics_main"
MAIN_COMMIT = "53b0c107"        # main commit of pipeline/r14/metrics being vendored (git log -1 -- pipeline/r14/metrics at the time)
_S: dict[str, Any] = {}


def load() -> Any:
    if "ss" in _S:
        return _S
    man = {l.split()[1].rsplit("/", 1)[1]: l.split()[0] for l in (MM / "MANIFEST.sha256").read_text().splitlines() if l.strip()}
    for f in ("cta2066.py", "yin_qoe.py", "p1203_inputs.py", "score_session.py"):
        assert hashlib.sha256((MM / f).read_bytes()).hexdigest() == man[f], f"vendored {f} differs from main's MANIFEST"
    assert hashlib.sha256((MM / "MANIFEST.sha256").read_bytes()).hexdigest() == "18396ee7c4026337e59c8a6ac9c3d579e0860eb2039ed832aae0db7b8ddba11e"
    assert "sim14" not in sys.modules and "cta2066" not in sys.modules, "do not mix with sim14's pinned metric modules in one process"
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(MM))
    import cta2066
    import score_session
    import yin_qoe
    for mod in (cta2066, score_session, yin_qoe):
        assert Path(mod.__file__).resolve().parent == MM.resolve(), mod.__file__
    sp = importlib.util.spec_from_file_location("w1_onscreen_af6f45bc", HERE / "w1_ref" / "onscreen_af6f45bc.py")
    w1 = importlib.util.module_from_spec(sp)
    assert hashlib.sha256((HERE / "w1_ref" / "onscreen_af6f45bc.py").read_bytes()).hexdigest() == "3fa692b7ab48a2260e58bc2dc897a41aaab30052364e9a8195e3deddce079c95"
    sp.loader.exec_module(w1)
    sp4 = importlib.util.spec_from_file_location("w1_onscreen_d0d4b21e", HERE / "w1_ref" / "onscreen_d0d4b21e.py")     # V4 (W1 d0d4b21e): primary rule, LEAD_S 0.33
    w1v4 = importlib.util.module_from_spec(sp4)
    assert hashlib.sha256((HERE / "w1_ref" / "onscreen_d0d4b21e.py").read_bytes()).hexdigest() == "d57cb66ab35d6f2c91b4edc4b57637e7eca093e93932abe56cb0d45a6533a111"
    sp4.loader.exec_module(w1v4)
    _S["w1v4"] = w1v4
    vmaf = json.loads((MM / "vmaf_table.json").read_text())
    ssim = json.loads((MM / "ssim_table.json").read_text())
    _S.update(ss=score_session, cta=cta2066, yin=yin_qoe, w1=w1, vmaf=vmaf, ssim=ssim, sizes=vmaf["sizes_bytes"], ladder=vmaf["ladder_kbps"])
    return _S


def _linear(qd, reb, st0, lam, mu, mus, seq=None):
    """W1's _linear (score_rows.py 9b26e43d): time-weighted quality sum, smoothness over `seq` (per-segment dominant values) or over the slices; = yin_qoe.linear_qoe for one full slice per segment."""
    n = sum(d for _, d in qd) / 2.0
    q = [x for x, _ in qd] if seq is None else seq
    smooth = sum(abs(b - a) for a, b in zip(q, q[1:]))
    return (sum(x * d / 2.0 for x, d in qd) - lam * smooth - mu * reb - mus * st0) / n


def events(row: dict[str, Any], chosen: list[int] | None, k: int = 50) -> list[dict[str, Any]]:
    """Event log of a row; `chosen[i]` = copy ordinal (by arrival) of index i to be the played one (placed last in list order among that index's events); None: all in arrival order."""
    S = load()
    st = row["st"]
    ph = st["playhead"]
    ff = ph[0][0]
    ev = [{"t": 0.0, "type": "play_request"}, {"t": ff * 1e3, "type": "first_frame"}, {"t": ff * 1e3, "type": "playing"}]
    tot = 0.0
    for (t0, p0), (t1, p1) in zip(ph, ph[1:]):
        if abs(p1 - p0) < 1e-9 and t1 > t0 + 1e-9 and 1e-9 < p0 < 2.0 * k - 1e-6:
            ev += [{"t": t0 * 1e3, "type": "waiting"}, {"t": t1 * 1e3, "type": "playing"}]
            tot += t1 - t0
    for i, cs in enumerate(st["copies"][:k]):
        order = sorted(range(len(cs)), key=lambda j: (cs[j][1], j))
        if chosen is not None:
            order.remove(chosen[i])
            order.append(chosen[i])
        for j in order:
            r, a = cs[j]
            ev.append({"t": a * 1e3, "type": "segment_loaded", "index": i, "rung": r, "bytes": int(S["sizes"][str(r)][i]), "media_duration_s": 2.0, "t_request_ms": a * 1e3})
    ev.append({"t": (ff + 2.0 * k + tot) * 1e3, "type": "session_end", "media_time_s": 2.0 * k})
    return ev


def _qc(ev: list[dict[str, Any]], rungs: list[int], row: dict[str, Any], w1: Any) -> None:
    k = len(rungs)
    ph = row["st"]["playhead"]
    stalls = [(t0, t1) for (t0, p0), (t1, p1) in zip(ph, ph[1:]) if abs(p1 - p0) < 1e-9 and t1 > t0 + 1e-9 and 1e-9 < p0 < 2.0 * k - 1e-6]
    _, wall = w1.playhead(ph[0][0], stalls, 1.0)
    for i in range(1, len(rungs)):
        if rungs[i] != rungs[i - 1]:
            ev.append({"t": wall(2.0 * i) * 1e3, "type": "quality_change", "from_rung": rungs[i - 1], "to_rung": rungs[i]})


def _score(ev: list[dict[str, Any]]) -> dict[str, Any]:
    S = load()
    logging.disable(logging.WARNING)
    try:
        return S["ss"].score(ev, S["vmaf"], list(S["ladder"]), ssim=S["ssim"])
    finally:
        logging.disable(logging.NOTSET)


def _aliases(m: dict[str, Any], k: int = 50) -> dict[str, Any]:
    m["primary"] = {x: m[x] for x in load()["ss"].PRIMARY}
    m.update({"yin_qoe": m["yin_qoe_bitrate"], "stall_s": m["stall_duration_s"], "startup_s": m["startup_time_s"], "bitrate_kbps": m["delivered_bitrate_kbps"],
              "switches": m["switch_count"], "p1203": m["p1203_o46"], "n_segments": float(k)})
    return m


def rescore_row(row: dict[str, Any], k: int = 50) -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
    S = load()
    st = row["st"]
    w1 = S["w1"]
    ph = st["playhead"]
    stalls = [(t0, t1) for (t0, p0), (t1, p1) in zip(ph, ph[1:]) if abs(p1 - p0) < 1e-9 and t1 > t0 + 1e-9 and 1e-9 < p0 < 2.0 * k - 1e-6]
    cb = {i: [{"t": a, "rung": r, "bytes": int(S["sizes"][str(r)][i]), "index": i, "ord": j} for j, (r, a) in enumerate(cs)] for i, cs in enumerate(st["copies"][:k])}
    for i, cs in cb.items():                                   # ordinal = position in arrival order (stable by request order), as W1's sort
        cs.sort(key=lambda c: c["t"])
        for j, c in enumerate(cs):
            c["ord"] = j
    r = w1.onscreen(cb, ph[0][0], stalls, 2.0 * k, 2.0, ticks_per_s=1.0)
    ordinal = lambda c: c["ord"]          # noqa: E731
    dom = [r["dominant"][i] for i in range(k)]
    # ---- onscreen_tw
    ev = events(row, [ordinal(c) for c in dom], k)
    _qc(ev, [c["rung"] for c in dom], row, w1)
    m = dict(_score(ev))                                       # dominant copy: main's metric code (stalls, P.1203, switches, SSIM abs change, byte totals, ...)
    nom = S["ladder"]
    reb, st0 = m["stall_duration_s"], m["startup_time_s"]
    tw = r["slices"]["tw"]
    yin = S["yin"]
    qv = [(S["vmaf"]["per_segment"][str(c["rung"])][c["index"]], d) for c, d in tw]
    qn = [(float(nom[c["rung"]]), d) for c, d in tw]
    qd = [(c["bytes"] * 8 / 2.0 / 1e3, d) for c, d in tw]
    qs = [(float(S["ssim"]["ssim_db"][str(c["rung"])][c["index"]]), d) for c, d in tw]
    dn = [float(nom[c["rung"]]) for c in dom]
    dd = [c["bytes"] * 8 / 2.0 / 1e3 for c in dom]
    dv = [S["vmaf"]["per_segment"][str(c["rung"])][c["index"]] for c in dom]
    ds = [float(S["ssim"]["ssim_db"][str(c["rung"])][c["index"]]) for c in dom]
    m["vmaf_mean"] = sum(q * d for q, d in qv) / sum(d for _, d in qv)
    m["yin_qoe_bitrate"] = _linear(qn, reb, st0, yin.LAMBDA, yin.MU, yin.MU_S, dn)
    m["yin_qoe_bitrate_twsplit"] = _linear(qn, reb, st0, yin.LAMBDA, yin.MU, yin.MU_S)
    for p, (lam, mu, mus) in yin.WEIGHTS.items():
        if p != "balanced":
            m[f"yin_qoe_bitrate_{p}"] = _linear(qn, reb, st0, lam, mu, mus, dn)
    m["yin_qoe_bitrate_delivered"] = _linear(qd, reb, st0, yin.LAMBDA, yin.MU, yin.MU_S, dd)
    m["yin_qoe_vmaf"] = _linear(qv, reb, st0, yin.LAMBDA_V, yin.MU_V, yin.MU_S_V, dv)
    m["worst_segment_vmaf"] = min(q for q, _ in qv)
    m["ssim_db_mean"] = sum(q * d for q, d in qs) / sum(d for _, d in qs)
    m["puffer_objective"] = _linear(qs, reb, 0.0, yin.PUFFER_SSIM_DIFF_COEFF, yin.PUFFER_REBUFFER_LENGTH_COEFF, 0.0, ds)
    _aliases(m, k)
    # ---- sensitivities: main's metrics on the single played copy per index
    alt = {}
    for name, key in (("last_download", "lastdl"), ("strict_in_time", "strict")):
        ch = [ordinal(c) for c, _ in r["slices"][key]]
        e2 = events(row, ch, k)
        _qc(e2, [c["rung"] for c, _ in r["slices"][key]], row, w1)
        mm = _aliases(dict(_score(e2)), k)
        alt[name] = {f: v for f, v in mm.items() if m.get(f) != v}
    return m, alt


V4_TAG = "main@53b0c107+v4lead0.33"


def ssim_split(rungs: list[int], index: list[int]) -> dict[str, float]:
    """R15 gate smoothness cell (owner, DECISIONS; main 137dfa23; definition cand15/results/STAGE0_R15.md, = cand15/stage0.split): ssim_db_abs_change of the
    played (V4 primary) copies split into the SWITCH part (consecutive segments at different rungs) and the RUNG-MIX part (same rung); both / (K-1), sum = abs change."""
    ss = load()["ssim"]["ssim_db"]
    sd = [float(ss[str(r)][i]) for r, i in zip(rungs, index)]
    n = max(len(sd) - 1, 1)
    sw = sum(abs(b - a) for (a, b), r0, r1 in zip(zip(sd, sd[1:]), rungs, rungs[1:]) if r0 != r1) / n
    mix = sum(abs(b - a) for (a, b), r0, r1 in zip(zip(sd, sd[1:]), rungs, rungs[1:]) if r0 == r1) / n
    return {"ssim_db_switch_part": sw, "ssim_db_rungmix_part": mix}


def rescore_row_v4(row: dict[str, Any], k: int = 50) -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
    """Audit-1 V4 (W1 d0d4b21e, DECISIONS 02:00Z): PRIMARY = per segment the latest copy landed >= LEAD_S (0.33 s) before the playhead reached the segment start,
    whole segment -> main's metric code on that single copy per index (like strict / last_download).  alt = the differing fields of the sensitivities
    onscreen_tw (the former primary, rescore_row's m), last_download and strict_in_time."""
    S = load()
    m_tw, alt_tw = rescore_row(row, k)
    st = row["st"]
    ph = st["playhead"]
    stalls = [(t0, t1) for (t0, p0), (t1, p1) in zip(ph, ph[1:]) if abs(p1 - p0) < 1e-9 and t1 > t0 + 1e-9 and 1e-9 < p0 < 2.0 * k - 1e-6]
    cb = {i: [{"t": a, "rung": r, "bytes": int(S["sizes"][str(r)][i]), "index": i, "ord": j} for j, (r, a) in enumerate(cs)] for i, cs in enumerate(st["copies"][:k])}
    for i, cs in cb.items():
        cs.sort(key=lambda c: c["t"])
        for j, c in enumerate(cs):
            c["ord"] = j
    r = S["w1v4"].onscreen(cb, ph[0][0], stalls, 2.0 * k, 2.0, ticks_per_s=1.0)
    sl = r["slices"]["primary"]
    e = events(row, [c["ord"] for c, _ in sl], k)
    _qc(e, [c["rung"] for c, _ in sl], row, S["w1"])
    m = _aliases(dict(_score(e)), k)
    m.update(ssim_split([c["rung"] for c, _ in sl], [c["index"] for c, _ in sl]))
    full = {"onscreen_tw": m_tw, **{name: {**m_tw, **d} for name, d in alt_tw.items()}}
    alt = {name: {f: v for f, v in mm.items() if m.get(f) != v} for name, mm in full.items()}
    return m, alt
