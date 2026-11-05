"""Tie-break of LEDGER amendment 2: distribution of log(TCP rate / trace capacity at the end of the previous download) that the simulated Fugu receives,
ORIG vs R1, on the burned windows (every 4th), vs the browser's (tcp_browser_burned.npz); KS distance."""
import json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "w3" / "cand15"), str(HERE)]
import run15 as R
import simtcp_r1
import dataclasses
R.init()
import abr.policy.fugu13 as F
ORIG = F.SimTCP; R1 = simtcp_r1.make_class()
sys.path[:0] = ["/home/user/fc-abr/pipeline"]
from puffer4 import CACHE
from abr.data.traces import Trace, TraceSample
z = {s: dict(np.load(CACHE / f"windows6_{s}.npz")) for s in ("rp13", "rp9")}
L = json.load(open("/home/user/w1logs/burned.json"))[::4]
out = {}
for nm, base in (("orig", ORIG), ("r1", R1)):
    vals = []
    class Tap(base):
        def at_send(self, k):
            t = base.at_send(self, k)
            if k > 0:
                cap = self.trace.samples[int(max(0.0, self.t_dec[k] - 1e-3)) % len(self.trace.samples)].bandwidth_kbps
                vals.append(np.log(max(t[0] * 1500 * 8 / 1000, 1e-3) / max(cap, 1e-3)))
            return t
    for x in L:
        d = z[x["set"]]; p = x["pos"]
        tr = Trace(name=str(d["names"][p]), seed=0, samples=tuple(TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0,
                   packet_loss=0.0, cross_traffic=0.0) for b, r in zip(d["cap"][p], d["rtt"][p])))
        F.SimTCP = Tap
        try:
            R.sim15.session("released_fugu", tr, 0, R.SCREEN_OPTS)
        finally:
            F.SimTCP = ORIG
    out[nm] = np.array(vals)
br = np.load(HERE / "tcp_browser_burned.npz")["lr"]
def ks(a, b):
    g = np.sort(np.concatenate([a, b]))
    return float(np.abs(np.searchsorted(np.sort(a), g, "right") / len(a) - np.searchsorted(np.sort(b), g, "right") / len(b)).max())
res = {nm: {"n": len(v), "q10_50_90": [round(float(x), 3) for x in np.quantile(v, [0.1, 0.5, 0.9])], "KS_vs_browser": round(ks(v, br), 4)} for nm, v in out.items()}
res["browser"] = {"n": len(br), "q10_50_90": [round(float(x), 3) for x in np.quantile(br, [0.1, 0.5, 0.9])]}
print(json.dumps(res, indent=1))
(HERE / "out" / "tcp_ks.json").write_text(json.dumps(res, indent=1))
