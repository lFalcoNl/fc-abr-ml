"""Coverage of the forecast quantiles conditional on CAUSAL session state (simulator forecast log): dip history, recent rise/drop, session start.
  python3 scripts/cond_cov.py "out/runs/r19n_A_fc.c*.npz" """
import glob, json, sys
import numpy as np
files = sorted(glob.glob(sys.argv[1])); Z = [np.load(f) for f in files]
sc = np.concatenate([z['sc'] for z in Z]); win = np.concatenate([z['win'] for z in Z]).astype(int)
rates = np.sort(np.concatenate([z['rates'] for z in Z]).astype(float), axis=1); real = np.concatenate([z['real'] for z in Z]).astype(float)
W = {w['i']: w['stratum'] for w in json.load(open('/home/user/desc_work/work/windows.json'))}
slow = np.array([W[i] == 'slow' for i in win]); N = len(win)
gp = sc[:, 7] / np.maximum(np.maximum(sc[:, 8] - sc[:, 9] / 1000, 0.5 * sc[:, 8]), 1e-3); level = sc[:, 5]; k = sc[:, 1]; buf = sc[:, 2]
dipfrac = np.zeros(N); since = np.zeros(N); maxlev = np.zeros(N); ratio_last = gp / level; mind = np.zeros(N)
st = 0
for n in range(N):
    if n == 0 or win[n] != win[n - 1]: st = n
    g = gp[st:n + 1]; lv = level[n]
    d = np.flatnonzero(g < 0.5 * lv)
    dipfrac[n] = len(d) / len(g); since[n] = (len(g) - 1 - d[-1]) if len(d) else 99; maxlev[n] = level[st:n + 1].max(); mind[n] = g.min() / lv
HS = [1, 3, 5, 6, 8]
def cov(m, label):
    if m.sum() < 80: print(f"  {label:44s} n={int(m.sum())} (few)"); return
    s = f"  {label:44s} n={int(m.sum()):6d}"
    for nm, r in (("P05", 2), ("P20", 4), ("P50", 7)):
        s += f" | {nm} " + " ".join(f"{x:.3f}" for x in (real[m][:, HS] < rates[m][:, r][:, HS]).mean(0))
    print(s)
print("horizons 2,4,8,12,24 s; nominal .05 .20 .50")
for nm, m0 in (("ALL STRATA (causal conditioning only)", np.ones(N, bool)), ("slow stratum", slow), ("normal stratum", ~slow)):
    print(nm); m0 = m0 & (k >= 4)
    for lo, hi in ((0, 1500), (1500, 6000), (6000, 1e9)):
        L = m0 & (level >= lo) & (level < hi); cov(L, f"level {lo}-{hi}: all")
        cov(L & (dipfrac == 0), "   no dip so far (all goodputs >= 0.5 level)"); cov(L & (dipfrac > 0) & (since >= 8), "   dip, last one >= 8 downloads ago")
        cov(L & (since < 8), "   dip within the last 8 downloads"); cov(L & (since < 3), "   dip within the last 3 downloads")
        cov(L & (ratio_last > 1.5), "   last goodput > 1.5 level (rise)"); cov(L & (ratio_last < 0.67), "   last goodput < 0.67 level (drop)")
        cov(L & (mind < 0.25), "   session min goodput < 0.25 level"); cov(L & (mind >= 0.5), "   session min goodput >= 0.5 level")
