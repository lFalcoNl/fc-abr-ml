"""Type I error of the registered percentile-bootstrap one-sided p (common.clustered_bootstrap: p = P*(mean* <= 0))
for stall-shaped paired differences under exact nulls (equal means), compared with the basic bootstrap p and a t-test.
Shapes matched to RP10 look 2 (PARTB8_REPORT 11e / FINAL_REPORT_2026 s.4): ML rebuffer 0.081 s over 0.027 stalls/window
(mean stall 3.0 s), RobustMPC 0.115 s over 0.036 (3.2 s). Null A: same shape both arms. Null B: comparator stalls more
often but shorter, equal mean rebuffer. Null C: comparator stalls rarer but longer, equal mean. iid windows (design
effects in RP9 real data were 1.00-1.06 for stall metrics)."""
import numpy as np
from scipy.stats import t as tdist
rng=np.random.default_rng(2)
n=6000; B=2000; S=1500
def arm(p, mu, size):
    return rng.random(size)<p
def sample(pc, muc, pm, mum):
    c = (rng.random(n)<pc)*rng.exponential(muc, n)
    m = (rng.random(n)<pm)*rng.exponential(mum, n)
    return c - m            # "comparator minus ML": positive = ML better; H1: mean > 0
scen = {"A same shape (p .03, mu 2.7)": (0.03,2.7,0.03,2.7),
        "B comp more often/shorter (p .045 mu 1.8 vs p .027 mu 3.0)": (0.045,1.8,0.027,3.0),
        "C comp rarer/longer (p .015 mu 5.4 vs p .027 mu 3.0)": (0.015,5.4,0.027,3.0)}
W = rng.multinomial(n, np.full(n,1/n), size=B)/n       # fixed bootstrap weights reused across sims (speed)
print(f"n={n} windows, B={B} resamples, S={S} simulations per null; one-sided levels 0.05 and 0.01609")
print(f"{'null':62s}{'skew(d)':>8s}{'pct@.05':>9s}{'basic@.05':>10s}{'t@.05':>7s}{'pct@.016':>9s}{'basic@.016':>11s}{'t@.016':>8s}")
for name,(pc,muc,pm,mum) in scen.items():
    rej=np.zeros((3,2)); sk=[]
    for s in range(S):
        d=sample(pc,muc,pm,mum); obs=d.mean()
        means = W@d
        p_pct=(1+np.sum(means<=0))/(B+1); p_basic=(1+np.sum(means-obs>=obs))/(B+1)
        p_t=tdist.sf(obs/(d.std(ddof=1)/np.sqrt(n)), n-1)
        for j,a in enumerate((0.05,0.01609)):
            rej[0,j]+=p_pct<a; rej[1,j]+=p_basic<a; rej[2,j]+=p_t<a
        sk.append(((d-obs)**3).mean()/d.std()**3)
    rej/=S
    print(f"{name:62s}{np.mean(sk):8.2f}{rej[0,0]:9.4f}{rej[1,0]:10.4f}{rej[2,0]:7.4f}{rej[0,1]:9.4f}{rej[1,1]:11.4f}{rej[2,1]:8.4f}")
