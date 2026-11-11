"""Average playback timelines by stratum: for every R19 browser session (6000 windows x 5 algorithms) the bitrate of the
last loaded segment, the buffer level reported at the last segment arrival and the stall state are sampled once a second
from the play request; the script writes the per-stratum means to ../data/avg_timelines.json. Descriptive only.
Input: the selected browser logs assembled from the committed row branches (see DESCRIPTIVE notes)."""
import gzip, json, pickle, sys
import numpy as np
SEL, WIN, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
L = np.array([145, 365, 730, 1100, 2000, 3000, 4500, 6000]) / 1000.0
ARMS = ["ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"]; T = np.arange(0, 101)
W = {w["i"]: w for w in json.load(open(WIN))}
sel = pickle.load(gzip.open(SEL, "rb"))
acc = {st: {a: {k: np.zeros(len(T)) for k in ("bitrate", "buffer", "stalled", "cum_stalls")} | {"n": 0} for a in ARMS} for st in ("slow", "normal")}
for i, v in sel.items():
    st = W[int(i)]["stratum"]
    for a in ARMS:
        Lg = v["logs"].get(a)
        if not Lg: continue
        ev = Lg["events"]
        t0 = next((e["t"] for e in ev if e["type"] == "play_request"), None)
        ff = next((e["t"] for e in ev if e["type"] == "first_frame"), None)
        if t0 is None or ff is None: continue
        segs = sorted(((e["t"] - t0) / 1000, L[e["rung"]], e.get("buffer_s") or 0.0) for e in ev if e["type"] == "segment_loaded")
        if not segs: continue
        ts = np.array([s[0] for s in segs]); idx = np.searchsorted(ts, T, side="right") - 1
        br = np.where(idx >= 0, np.array([s[1] for s in segs])[np.clip(idx, 0, None)], 0.0)
        bf = np.where(idx >= 0, np.array([s[2] for s in segs])[np.clip(idx, 0, None)], 0.0)
        stalls, s0 = [], None
        for e in ev:
            if e["t"] <= ff: continue
            if e["type"] == "waiting" and s0 is None: s0 = e["t"]
            elif e["type"] == "playing" and s0 is not None: stalls.append(((s0 - t0) / 1000, (e["t"] - t0) / 1000)); s0 = None
        if s0 is not None: stalls.append(((s0 - t0) / 1000, 1e9))
        stl = np.zeros(len(T)); cum = np.zeros(len(T))
        for b, e in stalls:
            stl[(T + 1 > b) & (T < e)] = 1.0      # the second [t, t+1) overlaps the stall
            cum[T >= b] += 1
        A = acc[st][a]; A["bitrate"] += br; A["buffer"] += bf; A["stalled"] += stl; A["cum_stalls"] += cum; A["n"] += 1
out = {"method": __doc__, "t_s": T.tolist(), "strata": {st: {a: {k: (v / d["n"]).tolist() for k, v in d.items() if k != "n"} | {"n_sessions": d["n"]} for a, d in x.items()} for st, x in acc.items()}}
json.dump(out, open(OUT, "w"))
for st in out["strata"]:
    for a in ARMS: print(st, a, out["strata"][st][a]["n_sessions"], round(out["strata"][st][a]["cum_stalls"][-1], 3), round(float(np.mean(out["strata"][st][a]["bitrate"][5:])), 2))
