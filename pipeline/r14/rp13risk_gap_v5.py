import os, pathlib
HERE = pathlib.Path(__file__).resolve().parent
REPO = os.environ.get("FCABR_REPO") or str(next(q for q in HERE.parents if (q / "pipeline" / "lock_r13.py").is_file()))
"""RP9's week (2024-07, burned): the browser (RP9 real rows, r10b + comparators under A1) against the R13 simulator
physics (v5, fill 0.5): r11c = p11_runs/t15_rp9 (5 seeds), comparators = p10_runs/comps_f0.5/rp9_0_3000.jsonl.
Per window join by name; the browser's ML unit is seed i mod 5 in RP10/RP13, so the v5 ML unit here is seed i mod 5 too
(and the 5-seed mean is shown)."""
import json, numpy as np
real=[json.loads(l) for l in open(REPO+'/pipeline/p9_runs/sealed_rp9/rows_look3.jsonl')]
v5ml={}
for l in open(REPO+'/pipeline/p11_runs/t15_rp9/rp9.jsonl'):
    r=json.loads(l); v5ml[r['row']['name']]=r['row']['m']
v5c={}
for l in open(REPO+'/pipeline/p10_runs/comps_f0.5/rp9_0_3000.jsonl'):
    r=json.loads(l); v5c[r['row']['name']]=r['row']['m']
rows=[r for r in real if r['name'] in v5ml and r['name'] in v5c]
print('joined windows',len(rows),'of',len(real))
rec=[r['name'].split('#')[0] for r in rows]; ids=sorted(set(rec)); idx={c:np.flatnonzero(np.array(rec)==c) for c in ids}
def cl_se(d,B=2000,seed=1):
    rng=np.random.default_rng(seed); sums=np.array([d[idx[c]].sum() for c in ids]); cnts=np.array([len(idx[c]) for c in ids])
    pick=rng.integers(0,len(ids),size=(B,len(ids))); means=sums[pick].sum(1)/cnts[pick].sum(1); return means.std()
mets=['qoe_lin','p1203','rebuffer_s','rebuffer_ratio','stall_count','longest_stall_s','stalled','bitrate_mbps','startup_s','abandons']
HI={'qoe_lin','p1203','bitrate_mbps'}
def ml_v5_unit(r,m): return v5ml[r['name']]['ml_s%d'%(r['i']%5)][m]
def ml_v5_mean(r,m): return np.mean([v5ml[r['name']]['ml_s%d'%k][m] for k in range(5)])
print('\n== ML means: browser (r10b, RP9) | v4 sim (RP9 rows) | v5 r11c seed i mod 5 | v5 r11c 5-seed mean')
for m in mets:
    a=np.array([r['real']['ml'][m] for r in rows]); b4=np.array([r['sim']['ml'][m] for r in rows])
    b5=np.array([ml_v5_unit(r,m) for r in rows]); b5m=np.array([ml_v5_mean(r,m) for r in rows])
    print('%-14s real %8.4f | v4 %8.4f | v5 unit %8.4f | v5 mean %8.4f | real/v5 %5.2f'%(m,a.mean(),b4.mean(),b5.mean(),b5m.mean(),a.mean()/b5.mean() if b5.mean() else float('nan')))
print('\n== comparator means: browser | v4 | v5 | real/v5')
for c in ['mpc','robustmpc','bola','pensieve_puffer']:
    for m in ['qoe_lin','p1203','rebuffer_s','stall_count','stalled','bitrate_mbps','abandons']:
        a=np.array([r['real'][c][m] for r in rows]); b4=np.array([r['sim'][c][m] for r in rows]); b5=np.array([v5c[r['name']][c][m] for r in rows])
        print('%-16s %-12s real %8.4f | v4 %8.4f | v5 %8.4f | real/v5 %5.2f'%(c,m,a.mean(),b4.mean(),b5.mean(),a.mean()/b5.mean() if b5.mean() else float('nan')))
print('\n== margins (positive = ML better): browser (r10b real) | v5 (r11c unit i mod 5) | shift = browser - v5 (clustered SE, z) | v5 5-seed mean | v4')
print('%-16s %-16s %9s %9s %9s %9s %6s %9s %9s'%('comp','metric','browser','v5_unit','shift','se','z','v5_mean','v4'))
out={}
for c in ['mpc','robustmpc','bola','pensieve_puffer']:
    for m in mets[:-1]:
        s=1 if m in HI else -1
        dr=np.array([s*(r['real']['ml'][m]-r['real'][c][m]) for r in rows])
        d5=np.array([s*(ml_v5_unit(r,m)-v5c[r['name']][c][m]) for r in rows])
        d5m=np.array([s*(ml_v5_mean(r,m)-v5c[r['name']][c][m]) for r in rows])
        d4=np.array([s*(r['sim']['ml'][m]-r['sim'][c][m]) for r in rows])
        sh=dr-d5; se=cl_se(sh); se_r=cl_se(dr)
        out[(c,m)]={'browser':dr.mean(),'se_browser_3000':se_r,'v5_unit':d5.mean(),'shift':sh.mean(),'se_shift':se,'v5_mean':d5m.mean(),'v4':d4.mean()}
        print('%-16s %-16s %9.4f %9.4f %9.4f %9.4f %6.2f %9.4f %9.4f'%(c,m,dr.mean(),d5.mean(),sh.mean(),se,sh.mean()/se if se else 0,d5m.mean(),d4.mean()))
json.dump({f'{c}|{m}':v for (c,m),v in out.items()},open(str(HERE)+'/rp13risk_gap_v5.json','w'),indent=1)
# hard-window share: windows where the ML abandons more in the browser than in v5
ab_r=np.array([r['real']['ml']['abandons'] for r in rows]); ab_5=np.array([ml_v5_unit(r,'abandons') for r in rows])
print('\nwindows where real abandons > v5 abandons: %d (%.1f%%); mean real abandons there %.2f vs v5 %.2f'%((ab_r>ab_5).sum(),100*(ab_r>ab_5).mean(),ab_r[ab_r>ab_5].mean(),ab_5[ab_r>ab_5].mean()))
# P.1203 drop of the ML in the browser vs v5, split by whether the ML abandoned more in the browser
p_r=np.array([r['real']['ml']['p1203'] for r in rows]); p_5=np.array([ml_v5_unit(r,'p1203') for r in rows])
h=ab_r>ab_5
print('ML P.1203 real-v5: all %.4f; windows with extra real abandons %.4f (n %d); others %.4f'%((p_r-p_5).mean(),(p_r-p_5)[h].mean(),h.sum(),(p_r-p_5)[~h].mean()))
q_r=np.array([r['real']['ml']['qoe_lin'] for r in rows]); q_5=np.array([ml_v5_unit(r,'qoe_lin') for r in rows])
print('ML QoE real-v5: all %.4f; extra-abandon windows %.4f; others %.4f'%((q_r-q_5).mean(),(q_r-q_5)[h].mean(),(q_r-q_5)[~h].mean()))
