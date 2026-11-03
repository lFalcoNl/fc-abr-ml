"""Monte Carlo of the estimate reported at an early stop, RP10's design (looks 1/3, 2/3, 1; nominal one-sided
levels 0.00068, 0.01609, 0.04518), normal approximation of a single paired-difference test.
Parameters from RP10 look 2's weakest test (robustmpc rebuffer_s: diff +0.0348, p 0.0025 at n=4000)."""
import numpy as np
from scipy.stats import norm
rng=np.random.default_rng(1)
obs=0.0348; p=0.0025; n2=4000
se2=obs/norm.isf(p)          # SE at 4000 windows implied by the one-sided p
sigma=se2*np.sqrt(n2)        # per-window sd of the paired difference
print(f"implied SE at 4000 windows {se2:.5f}; per-window sd {sigma:.3f}")
ns=np.array([2000,4000,6000]); zb=norm.isf([0.00068,0.01609,0.04518])
R=400000
print(f"{'true theta':>10s}{'P(stop1)':>9s}{'P(stop2)':>9s}{'P(pass)':>9s}{'E[est|stop2]':>13s}{'E[est|pass]':>12s}{'bias|stop2':>11s}{'E[est|fail]':>12s}")
for theta in [0.0, 0.010, 0.015, 0.020, 0.025, 0.030, 0.0348, 0.040]:
    # cumulative sums of iid N(theta, sigma^2) at the three looks
    inc = rng.normal(theta*np.diff(np.concatenate([[0],ns])), sigma*np.sqrt(np.diff(np.concatenate([[0],ns]))), size=(R,3))
    cum = inc.cumsum(1); est = cum/ns; z = est/(sigma/np.sqrt(ns))
    stop1 = z[:,0]>=zb[0]; stop2 = (~stop1)&(z[:,1]>=zb[1]); stop3 = (~stop1)&(~stop2)&(z[:,2]>=zb[2])
    passed = stop1|stop2|stop3
    est_at_stop = np.where(stop1, est[:,0], np.where(stop2, est[:,1], est[:,2]))
    print(f"{theta:10.4f}{stop1.mean():9.4f}{stop2.mean():9.4f}{passed.mean():9.4f}{est[stop2,1].mean() if stop2.any() else float('nan'):13.4f}{est_at_stop[passed].mean():12.4f}{est[stop2,1].mean()-theta if stop2.any() else float('nan'):11.4f}{est[~passed,2].mean() if (~passed).any() else float('nan'):12.4f}")
# the observed +0.0348 at look 2: what true theta makes E[est | stop at look 2] = 0.0348 ?
thetas=np.linspace(0.0,0.05,101); cond=[]
for theta in thetas:
    inc = rng.normal(theta*np.diff(np.concatenate([[0],ns])), sigma*np.sqrt(np.diff(np.concatenate([[0],ns]))), size=(100000,3))
    cum=inc.cumsum(1); est=cum/ns; z=est/(sigma/np.sqrt(ns)); stop1=z[:,0]>=zb[0]; stop2=(~stop1)&(z[:,1]>=zb[1])
    cond.append(est[stop2,1].mean() if stop2.sum()>50 else np.nan)
cond=np.array(cond); ok=~np.isnan(cond)
i=np.argmin(np.abs(cond[ok]-obs)); print(f"theta whose E[est|stop at look 2] equals the observed {obs}: ~{thetas[ok][i]:.4f} (conditional-bias-corrected point estimate)")
