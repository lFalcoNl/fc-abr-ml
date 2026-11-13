"""Forecast diagnostics on a forecast log.
  python3 scripts/analyze_fc.py browser out/browser_fc_slow.npz [parity]
  python3 scripts/analyze_fc.py sim out/runs/r19n_A_fc.c*.npz
Prints: coverage of P05/P20/P50/P80 per horizon (overall and by subgroup), level/realised ratio, the under-use regime, goodput read bias (browser)."""
import glob
import json
import sys

import numpy as np

TAUS = [0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98, 0.99]
GRID = [1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 40, 48]
ROWS = {"P05": 2, "P20": 4, "P50": 7, "P80": 10}
HS = [1, 3, 5, 6, 8]  # grid columns 2, 4, 8, 12, 24 s
np.set_printoptions(linewidth=200, suppress=True)


def load(mode, files, parity=None):
    if mode == "browser":
        z = np.load(files[0])
        d = z["dec"]
        out = dict(i=d[:, 0].astype(int), k=d[:, 1], t=d[:, 2], buf=d[:, 3], last=d[:, 4], rung=d[:, 5], level=d[:, 6], rates=z["rates"], real=z["real"], dl=z["dl"])
    else:
        Z = [np.load(f) for f in files]
        sc = np.concatenate([z["sc"] for z in Z])
        out = dict(i=np.concatenate([z["win"] for z in Z]).astype(int), t=sc[:, 0], k=sc[:, 1], buf=sc[:, 2], last=sc[:, 3], rung=sc[:, 4], level=sc[:, 5],
                   rates=np.concatenate([z["rates"] for z in Z]), real=np.concatenate([z["real"] for z in Z]), dl=None)
    if parity is not None:
        m = out["i"] % 2 == parity
        for k in ("i", "k", "t", "buf", "last", "rung", "level", "rates", "real"):
            out[k] = out[k][m]
        if out["dl"] is not None:
            out["dl"] = out["dl"][out["dl"][:, 0].astype(int) % 2 == parity]
    return out


def cov(D, m, label):
    n = int(m.sum())
    if n < 50:
        print(f"  {label:38s} n={n} (too few)")
        return
    s = f"  {label:38s} n={n:6d} "
    for nm, r in ROWS.items():
        c = (D["real"][m][:, HS] < D["rates"][m][:, r][:, HS]).mean(0)
        s += f"| {nm} " + " ".join(f"{x:.3f}" for x in c) + " "
    print(s)


def main():
    mode = sys.argv[1]
    files = sorted(sum((glob.glob(a) for a in sys.argv[2:] if not a.isdigit()), []))
    par = next((int(a) for a in sys.argv[3:] if a.isdigit()), None)
    D = load(mode, files, par)
    W = {w["i"]: w["stratum"] for w in json.load(open("/home/user/desc_work/work/windows.json"))}
    slow = np.asarray([W[i] == "slow" for i in D["i"]])
    r8 = D["real"][:, 5]
    print(f"mode {mode} parity {par} decisions {len(r8)} sessions {len(set(D['i']))}")
    print("coverage = share of decisions with realised mean capacity over g BELOW the forecast quantile; nominal .05/.20/.50/.80; horizons g = 2,4,8,12,24 s")
    for nm, m0 in (("slow", slow), ("normal", ~slow)):
        if m0.sum() < 50:
            continue
        print(nm)
        cov(D, m0, "all")
        for lo, hi in ((0, 500), (500, 1500), (1500, 3000), (3000, 6000), (6000, 12000), (12000, 25000), (25000, 1e9)):
            cov(D, m0 & (D["level"] >= lo) & (D["level"] < hi), f"level {lo}-{hi}")
        for lo, hi in ((0, 2), (2, 4), (4, 8), (8, 11), (11, 99)):
            cov(D, m0 & (D["buf"] >= lo) & (D["buf"] < hi), f"buffer {lo}-{hi} s")
        for lo, hi in ((1, 3), (3, 9), (9, 25), (25, 99)):
            cov(D, m0 & (D["k"] >= lo) & (D["k"] < hi), f"k {lo}-{hi}")
        # sharpness / bias: P50(8 s)/realised(8 s), level/realised
        m = m0
        for lo, hi in ((0, 500), (500, 1500), (1500, 3000), (3000, 6000), (6000, 9000), (9000, 15000), (15000, 30000), (30000, 1e9)):
            mm = m & (r8 >= lo) & (r8 < hi)
            if mm.sum() < 50:
                continue
            q = lambda x: np.quantile(x, [0.1, 0.5, 0.9]).round(2)
            print(f"  real8 {lo:6.0f}-{hi:9.0f} n={mm.sum():6d} level/real {q(D['level'][mm] / r8[mm])} P50/real {q(D['rates'][mm][:, 7, 5] / r8[mm])} "
                  f"P20/real {q(D['rates'][mm][:, 4, 5] / r8[mm])} P05/real {q(D['rates'][mm][:, 2, 5] / r8[mm])} "
                  f"rung mean {D['rung'][mm].mean():.2f} top {np.mean(D['rung'][mm] == 7):.2f} buf med {np.median(D['buf'][mm]):.1f}")
        # under-use regime
        mm = m & (r8 >= 9000) & (D["buf"] >= 10) & (D["rung"] < 7)
        tot = m & (r8 >= 9000) & (D["buf"] >= 10)
        if mm.sum() >= 30:
            P = D["rates"][mm]
            print(f"  UNDER-USE (real8>=9 Mbps, buffer>=10 s): rung<7 in {mm.sum()} of {tot.sum()} decisions; there: median P50(8s) {np.median(P[:, 7, 5]):.0f} P20 {np.median(P[:, 4, 5]):.0f} "
                  f"P05 {np.median(P[:, 2, 5]):.0f} P05(2s) {np.median(P[:, 2, 1]):.0f} level {np.median(D['level'][mm]):.0f} real8 {np.median(r8[mm]):.0f}; "
                  f"share P50(8s)<6000: {np.mean(P[:, 7, 5] < 6000):.2f}; share P20(8s)<6000: {np.mean(P[:, 4, 5] < 6000):.2f}; share P05(8s)<3000: {np.mean(P[:, 2, 5] < 3000):.2f}; "
                  f"share level<0.7 real: {np.mean(D['level'][mm] < 0.7 * r8[mm]):.2f}")
    if D["dl"] is not None:
        dl = D["dl"]
        sl = np.asarray([W[int(i)] == "slow" for i in dl[:, 0]])
        size, dur, tr, ttfb, capd, gap, new = dl[:, 3], dl[:, 4], dl[:, 5], dl[:, 6], dl[:, 8], dl[:, 9], dl[:, 10]
        gp_fc = size / np.maximum(np.maximum(dur - ttfb, 0.5 * dur), 1e-3)  # the forecaster's transfer goodput
        ok = (dl[:, 1] >= 1) & (capd > 0) & (dur > 0)
        print("GOODPUT READ BIAS (browser, ML arm): forecaster transfer goodput / mean trace capacity during the download; median [p10 p90] n")
        for clo, chi in ((0, 1500), (1500, 4500), (4500, 9000), (9000, 15000), (15000, 30000), (30000, 1e9)):
            s = f"  cap {clo:6.0f}-{chi:9.0f} "
            for slo, shi in ((0, 500), (500, 1500), (1500, 4000), (4000, 8000), (8000, 1e9)):
                m = ok & (capd >= clo) & (capd < chi) & (size >= slo) & (size < shi)
                s += f"| size {slo}-{shi if shi < 1e8 else 'inf'} kbit: " + (f"{np.median(gp_fc[m] / capd[m]):.2f} [{np.quantile(gp_fc[m] / capd[m], .1):.2f} {np.quantile(gp_fc[m] / capd[m], .9):.2f}] {m.sum()} " if m.sum() >= 30 else "- ")
            print(s)
        print("  by idle gap before the request (cap 6-30 Mbps, size 1500-8000 kbit):")
        for glo, ghi in ((-0.5, 0.05), (0.05, 0.5), (0.5, 1.5), (1.5, 99)):
            m = ok & (capd >= 6000) & (capd < 30000) & (size >= 1500) & (size < 8000) & (gap >= glo) & (gap < ghi)
            if m.sum() >= 30:
                print(f"    gap {glo}-{ghi} s: {np.median(gp_fc[m] / capd[m]):.2f} [{np.quantile(gp_fc[m] / capd[m], .1):.2f} {np.quantile(gp_fc[m] / capd[m], .9):.2f}] n={m.sum()}")


if __name__ == "__main__":
    main()
