"""Near the decision boundary: cluster-wise subsamples of RP9's 3000 real windows (burned week), the registered
percentile p against the basic bootstrap p, a cluster sign-flip p and a cluster-robust t p, for the thin stall tests."""
import json, numpy as np
from scipy.stats import t as tdist
P="/home/user/fc-abr/pipeline/p9_runs/sealed_rp9/"
rows=[json.loads(l) for l in open(P+"rows_look3.jsonl") if l.strip()]
cl=np.array([r["name"].split("#")[0] for r in rows]); ids=sorted(set(cl)); G=len(ids)
cid={c:i for i,c in enumerate(ids)}; gi=np.array([cid[c] for c in cl])
B=10000; rng=np.random.default_rng(5)
def stats(diff, members):
    # members: list of cluster indices in the subsample (with multiplicity)
    sums=np.bincount(gi, weights=diff, minlength=G); cnts=np.bincount(gi, minlength=G)
    s=sums[members]; c=cnts[members]; N=c.sum(); obs=s.sum()/N; g=len(members)
    pick=rng.integers(0,g,size=(B,g)); means=s[pick].sum(1)/c[pick].sum(1)
    p_pct=(1+np.sum(means<=0))/(B+1); p_basic=(1+np.sum(means-obs>=obs))/(B+1)
    signs=rng.choice([-1.0,1.0],size=(B,g)); p_flip=(1+np.sum((signs*s).sum(1)/N>=obs))/(B+1)
    e=s-obs*c; se=np.sqrt(g/(g-1)*np.sum(e**2))/N; p_t=float(tdist.sf(obs/se,g-1))
    return obs,p_pct,p_basic,p_flip,p_t
tests=[("robustmpc","rebuffer_s"),("robustmpc","stall_count"),("robustmpc","longest_stall_s"),("bola","stall_count"),("bola","rebuffer_s")]
print(f"RP9 real rows: {len(rows)} windows, {G} recordings; 300 subsamples of 800 recordings each (about 1040 windows), B={B}")
print(f"{'test':30s}{'n_sub':>6s}{'med p_pct':>10s}{'med basic/pct':>14s}{'med flip/pct':>13s}{'med t/pct':>10s}{'pct<.05&basic>=.05':>20s}{'pct<.05&flip>=.05':>19s}{'pct<.05&t>=.05':>16s}{'reverse':>8s}")
for c,m in tests:
    a=np.array([r["real"]["ml"][m] for r in rows]); b=np.array([r["real"][c][m] for r in rows]); diff=b-a
    out=[]
    for k in range(300):
        members=rng.choice(G, size=800, replace=False)
        out.append(stats(diff, members))
    out=np.array(out); sel=(out[:,1]>0.002)&(out[:,1]<0.2)       # informative region (away from the 1e-4 floor)
    o=out[sel]
    print(f"{c+':'+m:30s}{len(o):6d}{np.median(o[:,1]):10.4f}{np.median(o[:,2]/o[:,1]):14.2f}{np.median(o[:,3]/o[:,1]):13.2f}{np.median(o[:,4]/o[:,1]):10.2f}"
          f"{np.mean((o[:,1]<0.05)&(o[:,2]>=0.05)):20.3f}{np.mean((o[:,1]<0.05)&(o[:,3]>=0.05)):19.3f}{np.mean((o[:,1]<0.05)&(o[:,4]>=0.05)):16.3f}{np.mean((o[:,1]>=0.05)&(o[:,2]<0.05)):8.3f}")
