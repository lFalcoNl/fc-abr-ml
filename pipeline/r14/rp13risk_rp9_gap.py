import os, pathlib
HERE = pathlib.Path(__file__).resolve().parent
REPO = os.environ.get("FCABR_REPO") or str(next(q for q in HERE.parents if (q / "pipeline" / "lock_r13.py").is_file()))
"""RP9 week (2024-07, burned): real vs simulator, per window, r10b and the 6 comparators (rows_look3.jsonl, 3000 windows)."""
import json, sys, numpy as np
f=REPO+'/pipeline/p9_runs/sealed_rp9/rows_look3.jsonl'
rows=[json.loads(l) for l in open(f)]
print('rows',len(rows))
ctrls=['ml','ttp_mpc','ttp_mpc6','mpc','robustmpc','bola','pensieve_puffer']
mets=['qoe_lin','p1203','rebuffer_s','stall_count','longest_stall_s','stalled','bitrate_mbps','startup_s','abandons','switches']
def col(env,c,m): return np.array([r[env][c][m] for r in rows])
rec=[r['name'].split('#')[0] for r in rows]
ids=sorted(set(rec)); print('recordings',len(ids))
idx={c:np.flatnonzero(np.array(rec)==c) for c in ids}
def cl_se(d,B=2000,seed=1):
    rng=np.random.default_rng(seed)
    sums=np.array([d[idx[c]].sum() for c in ids]); cnts=np.array([len(idx[c]) for c in ids])
    pick=rng.integers(0,len(ids),size=(B,len(ids)))
    means=sums[pick].sum(1)/cnts[pick].sum(1)
    return means.std()
print('\n== per-controller means, real vs sim')
print('%-16s %-14s %9s %9s %9s'%('ctrl','metric','real','sim','real-sim'))
for c in ctrls:
    for m in mets:
        a=col('real',c,m); b=col('sim',c,m)
        print('%-16s %-14s %9.4f %9.4f %9.4f'%(c,m,a.mean(),b.mean(),a.mean()-b.mean()))
print('\n== ML-minus-comparator margins (positive = ML better), real vs sim, and the browser shift (real margin - sim margin) with clustered SE')
print('%-16s %-14s %9s %9s %9s %9s %7s'%('comp','metric','m_real','m_sim','shift','se_shift','z'))
for c in ctrls[1:]:
    for m in ['qoe_lin','p1203','rebuffer_s','stall_count','longest_stall_s','stalled','bitrate_mbps','startup_s']:
        hi = m in ('qoe_lin','p1203','bitrate_mbps')
        dr=(col('real','ml',m)-col('real',c,m)) if hi else (col('real',c,m)-col('real','ml',m))
        ds=(col('sim','ml',m)-col('sim',c,m)) if hi else (col('sim',c,m)-col('sim','ml',m))
        sh=dr-ds; se=cl_se(sh)
        print('%-16s %-14s %9.4f %9.4f %9.4f %9.4f %7.2f'%(c,m,dr.mean(),ds.mean(),sh.mean(),se,sh.mean()/se if se>0 else 0))
