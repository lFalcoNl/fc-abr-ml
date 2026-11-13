"""Offline test of the per-session quantile-level correction (lever `sess` of variants/r20_fcuse.py) on a simulator forecast log.
Outcome used for the update at decision t: the transfer goodput of the download observed at t, ranked in the forecast of decision t-1 (as the controller would).
Evaluation: coverage and pinball loss (log-capacity) of the scenario quantiles against the realised mean trace capacity over 4 s and 8 s, before/after.
  python3 scripts/sess_offline.py "out/runs/r19n_A_fc.c*.npz" [gamma shrink dmax_up dmax_dn]"""
import glob, json, sys
import numpy as np
from scipy.special import ndtr, ndtri
TAUS = np.array([0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98, 0.99]); GRID = np.array([1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 40, 48.])
files = sorted(glob.glob(sys.argv[1])); gamma, shrink, dup, ddn = (float(x) for x in (sys.argv[2:6] if len(sys.argv) > 5 else (0.15, 0.7, 0.6, 0.6)))
Z = [np.load(f) for f in files]; sc = np.concatenate([z['sc'] for z in Z]); win = np.concatenate([z['win'] for z in Z]).astype(int)
rates = np.sort(np.concatenate([z['rates'] for z in Z]).astype(float), axis=1); real = np.concatenate([z['real'] for z in Z]).astype(float)
W = {w['i']: w['stratum'] for w in json.load(open('/home/user/desc_work/work/windows.json'))}
slow = np.array([W[i] == 'slow' for i in win]); lt = np.log(np.maximum(rates, 1e-9))
def qat(n, u, j):  # log-rate at level u, column j, decision n (linear in u between rows; clipped to the outer rows)
    return np.interp(u, TAUS, lt[n, :, j])
N = len(win); delta = np.zeros(N); zs = np.full(N, np.nan)
m = 0.0; cnt = 0
for n in range(N):
    if n == 0 or win[n] != win[n - 1]:
        m, cnt = 0.0, 0; continue            # k = 1: no previous forecast
    size, tm, rtt = sc[n, 7], sc[n, 8], sc[n, 9]
    gp = size / max(tm - rtt / 1000, 0.5 * tm, 1e-3)
    j = int(np.argmin(np.abs(GRID - max(4.0, tm))))
    u = float(np.clip(np.interp(np.log(gp), lt[n - 1, :, j], TAUS), 0.01, 0.99)); z = float(ndtri(u)); zs[n] = z
    cnt += 1; m = z if cnt == 1 else (1 - gamma) * m + gamma * z
    if cnt >= 4: delta[n] = np.clip(shrink * m, -ddn, dup)
def pin(q, y, tau): d = y - q; return np.maximum(tau * d, (tau - 1) * d)
print(f"gamma {gamma} shrink {shrink} dmax_up {dup} dmax_dn {ddn}; decisions {N}; delta quantiles slow {np.quantile(delta[slow],[.05,.25,.5,.75,.95]).round(2)} normal {np.quantile(delta[~slow],[.05,.25,.5,.75,.95]).round(2) if (~slow).any() else ''}")
zz = zs[~np.isnan(zs)]; print(f"observed z (probit PIT of the next download goodput in the previous forecast): mean {zz.mean():.3f} sd {zz.std():.3f}; lag-1 autocorr within session "
      f"{np.corrcoef(zs[1:][(win[1:]==win[:-1]) & ~np.isnan(zs[1:]) & ~np.isnan(zs[:-1])], zs[:-1][(win[1:]==win[:-1]) & ~np.isnan(zs[1:]) & ~np.isnan(zs[:-1])])[0,1]:.3f}")
# session persistence: per-session mean z, first half vs second half of the session
a, b = [], []
for i in np.unique(win):
    s = zs[win == i]; s = s[~np.isnan(s)]
    if len(s) >= 20: a.append(s[:len(s)//2].mean()); b.append(s[len(s)//2:].mean())
print(f"per-session mean z, first half vs second half: corr {np.corrcoef(a,b)[0,1]:.3f}; sd of session means {np.std(a):.3f} / {np.std(b):.3f} (n={len(a)})")
groups = [('slow all', slow), ('slow level<1500', slow & (sc[:, 5] < 1500)), ('slow level 1500-6000', slow & (sc[:, 5] >= 1500) & (sc[:, 5] < 6000)), ('slow level>=6000', slow & (sc[:, 5] >= 6000)),
          ('slow buf<4', slow & (sc[:, 2] < 4)), ('slow buf>=10', slow & (sc[:, 2] >= 10)), ('normal all', ~slow)]
for name, g in groups:
    g = g & (sc[:, 1] >= 5)
    if g.sum() < 100: continue
    idx = np.flatnonzero(g); s = f"{name:22s} n={len(idx):6d}"
    for j, gl in ((3, '4s'), (5, '8s')):
        y = np.log(np.maximum(real[idx, j], 1e-9))
        for tau in (0.05, 0.2, 0.5):
            q0 = np.array([qat(n, tau, j) for n in idx]); q1 = np.array([qat(n, float(ndtr(ndtri(tau) + delta[n])), j) for n in idx])
            s += f" | {gl} P{int(tau*100):02d} cov {np.mean(y<q0):.3f}->{np.mean(y<q1):.3f} pin {pin(q0,y,tau).mean():.4f}->{pin(q1,y,tau).mean():.4f}"
    print(s)
