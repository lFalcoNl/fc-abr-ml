"""V1 BOLA validation helpers: browser logs and sim sessions reduced to the same per-index copies / playhead, scored by one rule.  Development only."""
from __future__ import annotations

import dataclasses
import glob
import hashlib
import json
import re
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(W3 / "cand15"), str(W3 / "sim15"), str(W3 / "sim14")]
K, SEG = 50, 2.0
VT = json.loads((W3 / "sim15" / "metrics_main" / "vmaf_table.json").read_text())
VM, SIZES, LADDER = VT["per_segment"], VT["sizes_bytes"], VT["ladder_kbps"]


def _w1onscreen():
    import importlib.util
    sp = importlib.util.spec_from_file_location("w1os", W3 / "sim15" / "w1_ref" / "onscreen_af6f45bc.py")
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


OS = _w1onscreen()


def iter_windows(path):
    data = Path(path).read_bytes()
    pos = 0
    while pos < len(data):
        d = zlib.decompressobj(31)
        out, ok = b"", False
        try:
            for c in range(pos, len(data), 4096):
                out += d.decompress(data[c:c + 4096])
                if d.eof:
                    ok = True
                    break
        except zlib.error:
            pass
        lines = out.split(b"\n")
        if not ok:
            lines = lines[:-1]
        for line in lines:
            if line.strip():
                try:
                    yield json.loads(line)
                except ValueError:
                    pass
        if ok:
            pos = min(len(data), c + 4096) - len(d.unused_data)
            continue
        nxt = data.find(b"\x1f\x8b\x08", pos + 1)
        pos = nxt if nxt > 0 else len(data)


def browser_logs(w1: str, run: str, name: str):
    """{window name: {arm: logs}} of one run (shard) file."""
    kind = run.split("_")[0]
    p = Path(f"{w1}/realdash14/results/{kind}/{run}.jsonl.logs.jsonl.gz")
    return iter_windows(p)


# ------------------------------------------------------------------ common reduction
def reduce_copies(copies, playhead_stalls, ff, mt):
    """copies {i: [(rung, t)]}, stalls [(a, b)], first-frame time ff (same clock, seconds), media time at the end mt (s)
    -> dict(rungs=[dominant rung per index], vmaf, kbps (delivered, tw), nominal)"""
    cb = {i: [{"t": t, "rung": r, "bytes": int(SIZES[str(r)][i]), "index": i} for r, t in cs] for i, cs in copies.items()}
    r = OS.onscreen(cb, ff, playhead_stalls, mt, SEG, ticks_per_s=1.0)
    tw = r["slices"]["tw"]
    tot = sum(d for _, d in tw)
    vm = sum(VM[str(c["rung"])][c["index"]] * d for c, d in tw) / tot
    dom = r["dominant"]
    kb = sum(int(SIZES[str(dom[i]["rung"])][i]) * 8 / SEG / 1e3 for i in dom) / len(dom)          # score_session.delivered_bitrate_kbps: bytes of the dominant copy per segment
    return dict(rungs={i: int(dom[i]["rung"]) for i in dom}, vmaf=vm, kbps=kb)


def browser_reduce(L):
    ev = L["events"]
    ff = next(e["t"] for e in ev if e["type"] == "first_frame") / 1e3
    end = next(e["t"] for e in ev if e["type"] == "session_end") / 1e3
    mt = next(e["media_time_s"] for e in ev if e["type"] == "session_end")
    stalls, w = [], None
    for e in ev:
        if e["type"] == "waiting" and w is None and e["t"] / 1e3 > ff:
            w = e["t"] / 1e3
        elif e["type"] == "playing" and w is not None:
            stalls.append((w, e["t"] / 1e3))
            w = None
    if w is not None:
        stalls.append((w, end))
    copies = {}
    for e in ev:
        if e["type"] == "segment_loaded":
            copies.setdefault(int(e["index"]), []).append((int(e["rung"]), e["t"] / 1e3))
    for i in copies:
        copies[i].sort(key=lambda c: c[1])
    out = reduce_copies({i: c for i, c in copies.items() if i < K}, stalls, ff, mt)
    out["stall_s"] = sum(b - a for a, b in stalls)
    out["stalls"] = len(stalls)
    out["rungs"] = [out["rungs"].get(i) for i in range(K)]
    out["ncopies"] = sum(len(c) for c in copies.values())
    out["redo"] = sum(len(c) - 1 for c in copies.values())
    out["abandons"] = len((L.get("extra") or {}).get("abandons") or [])
    out["mt"] = mt
    out["seq"] = [(int(e["index"]), int(e["rung"]), e["t"] / 1e3, (e.get("t_request_ms") or 0) / 1e3, e.get("buffer_s")) for e in ev if e["type"] == "segment_loaded"]
    return out


def sim_reduce(s):
    st = s.sim15
    ph = st["playhead"]
    stalls = [(t0, t1) for (t0, p0), (t1, p1) in zip(ph, ph[1:]) if abs(p1 - p0) < 1e-9 and t1 > t0 + 1e-9 and 1e-9 < p0 < 2.0 * K - 1e-6]
    copies = {i: sorted(cs, key=lambda c: c[1]) for i, cs in enumerate(st["copies"][:K])}
    out = reduce_copies(copies, stalls, ph[0][0], 2.0 * K)
    out["rungs"] = [out["rungs"].get(i) for i in range(K)]
    out["stall_s"] = sum(b - a for a, b in stalls)
    out["stalls"] = len(stalls)
    out["ncopies"] = sum(len(c) for c in copies.values())
    out["redo"] = st["redo_requests"]
    out["abandons"] = int(s.abandons)
    out["seq"] = [(i, r) for i, r in st["seq"]]
    return out


# ------------------------------------------------------------------ sim
_SIM = {}


def sim_init():
    if "mk" in _SIM:
        return _SIM
    import run15 as R
    import screen as S
    R.init()
    _SIM.update(R=R, mk=S.loader(), sim15=R.sim15)
    return _SIM


def opts_v2(**kw):
    S = sim_init()
    return dataclasses.replace(S["R"].SCREEN_OPTS_V2, **kw)


def run(arm, setname, pos, o):
    S = sim_init()
    w = S["mk"](setname, pos)
    return S["sim15"].session(arm, w, 0, o)


def digest(s):
    st = s.sim15
    return hashlib.sha256(json.dumps([list(s.rungs), [round(x, 9) for x in s.rebuffer_s], st["seq"], st.get("copies"), st.get("playhead")], default=str).encode()).hexdigest()
