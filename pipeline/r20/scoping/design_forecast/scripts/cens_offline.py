"""Offline test of a size/duration-aware goodput read ("censored read") on the R19 BROWSER histories of the ML arm (ml_calls.json).
Rule: a download whose transfer time (time - ttfb) is below TMIN seconds cannot measure a fast link; its transfer goodput is treated as a lower
bound: in the History passed to the (unchanged) forecaster its time is shortened so that its transfer goodput = max(own, median of the up-to-8
most recent non-censored transfer goodputs), if any exist. Compares the R19n forecast with the forecast on the corrected history, on decisions
where the level changed by > 2 %: coverage and pinball (log capacity) of P05/P20/P50 against realised mean trace capacity over 4 s and 8 s.
  python3 scripts/cens_offline.py STRATUM(slow|normal) TMIN [MAXN]"""
import json, sys
from pathlib import Path
import numpy as np
DF = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DF / "tree/pipeline/r14/fcabr"))
from fcabr.config import CONFIGS, load_config
from fcabr.forecaster import build_forecaster
from fcabr.state import Download, History
BASE = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
strat, TMIN = sys.argv[1], float(sys.argv[2]); maxn = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
cfg = load_config(CONFIGS / f"{BASE}.json"); fcs = [build_forecaster(cfg, s) for s in range(5)]
grid = np.asarray(fcs[0].net.grid_s, float)
cap = np.load(DF / "tree/pipeline/r19/draw/draw19_windows.npz", allow_pickle=True)["cap"]
W = {w["i"]: w for w in json.load(open("/home/user/desc_work/work/windows.json"))}
calls = json.load(open("/home/user/desc_work/work/ml_calls.json"))
R = []  # i,k,buf,rung_chosen,level0,level1,real4,real8, q0(3x2), q1(3x2)
n = 0
for key in sorted(calls, key=int):
    i = int(key)
    if W[i]["stratum"] != strat: continue
    v = calls[key]
    t0 = next((e["t"] for e in v["ev"] if e["type"] == "play_request"), None)
    if t0 is None or not v["requests"]: continue
    n += 1
    if n > maxn: break
    c = np.tile(cap[i], 4); cum = np.concatenate([[0.0], np.cumsum(c)]); tt = np.arange(len(cum), dtype=float)
    mcap = lambda a, b: (np.interp(b, tt, cum) - np.interp(a, tt, cum)) / (b - a)
    first_start, done, order = {}, {}, []
    for r in v["requests"]:
        te = (r["t_end"] - t0) / 1000.0; ts = te - (r["end"] - r["start"]) / 1000.0; idx = r["index"]
        first_start.setdefault(idx, ts)
        if idx not in done:
            done[idx] = dict(rung=r["rung"], size=r["bytes"] * 8 / 1000.0, fetch=te - first_start[idx], final=(r["end"] - r["start"]) / 1000.0,
                             ttfb=(r["first_byte"] - r["start"]) / 1000.0, te=te); order.append(idx)
    decs = {d["k"]: d for d in v["decisions"]}
    h0, h1, good = History(), History(), []
    fc = fcs[i % 5]
    for k in range(1, len(order) + 1):
        if order[k - 1] != k - 1 or k not in decs: break
        d = done[k - 1]
        dl = Download(d["size"], d["fetch"], d["ttfb"] * 1000.0, d["size"] / d["final"] if d["final"] > 1e-9 else 0.0)
        h0.add(dl)
        tr = max(d["fetch"] - d["ttfb"], 0.5 * d["fetch"], 1e-3); gp = d["size"] / tr
        if tr < TMIN and good and k - 1 >= 1:
            tgt = max(gp, float(np.median(good[-8:])))
            h1.add(Download(d["size"], d["size"] / tgt + d["ttfb"], d["ttfb"] * 1000.0, dl.goodput_kbps))
        else:
            h1.add(dl)
            if tr >= TMIN: good.append(gp)
        f0 = fc.forecast(h0); f1 = fc.forecast(h1) if h1.times_s != h0.times_s else f0
        t = max(d["te"], 0.0)
        row = [i, k, decs[k]["buffer_s"], decs[k]["rung"], f0.level_kbps, f1.level_kbps, mcap(t, t + 4), mcap(t, t + 8)]
        for f in (f0, f1):
            s = np.sort(np.asarray(f.rates, float), axis=0)
            row += [s[2, 3], s[4, 3], s[7, 3], s[2, 5], s[4, 5], s[7, 5]]
        R.append(row)
R = np.asarray(R, float); np.save(DF / f"out/diag/cens_{strat}_{TMIN}.npy", R)
pin = lambda q, y, tau: np.mean(np.maximum(tau * (y - q), (tau - 1) * (y - q)))
ch = np.abs(R[:, 19] / R[:, 13] - 1) > 0.02  # P50(8 s) changed by > 2 %
print(f"{strat} TMIN {TMIN}: sessions {len(set(R[:,0]))} decisions {len(R)}; level changed >2% in {ch.mean():.4f} of decisions, {len(set(R[ch,0]))} sessions; "
      f"median level ratio new/old there {np.median(R[ch,5]/R[ch,4]):.2f}")
for nm, m in (("changed, all", ch), ("changed, half A", ch & (R[:, 0] % 2 == 0)), ("changed, half B", ch & (R[:, 0] % 2 == 1)), ("changed & chosen rung<7", ch & (R[:, 3] < 7)),
              ("changed & k>=5", ch & (R[:, 1] >= 5)), ("ALL decisions", np.ones(len(R), bool))):
    if m.sum() < 50: print(f"  {nm}: n={int(m.sum())} few"); continue
    s = f"  {nm:26s} n={int(m.sum()):6d} real8 med {np.median(R[m,7]):7.0f} level old/real8 {np.median(R[m,4]/R[m,7]):.2f} new/real8 {np.median(R[m,5]/R[m,7]):.2f}"
    for hj, (rc, lab) in enumerate(((6, "4s"), (7, "8s"))):
        y = np.log(np.maximum(R[m, rc], 1e-9))
        for qi, tau in enumerate((0.05, 0.2, 0.5)):
            q0 = np.log(R[m, 8 + hj * 3 + qi]); q1 = np.log(R[m, 14 + hj * 3 + qi])
            s += f" | {lab} P{int(tau*100):02d} cov {np.mean(y<q0):.3f}->{np.mean(y<q1):.3f} pin {pin(q0,y,tau):.4f}->{pin(q1,y,tau):.4f}"
    print(s)
