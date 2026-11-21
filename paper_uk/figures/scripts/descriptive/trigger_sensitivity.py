#!/usr/bin/env python3
"""Sensitivity of the replayed browser trigger flag to the one unlogged input of the k=2 call: fetch_s = (end - firstStart), firstStart = Date.now() at FRAGMENT_LOADING_STARTED (>= 0 ms before the logged request start).
Direct evaluation of the trigger formula of startup_capacity_k2.py (cap = mean of the q50 scenario path over 6 s from the forecaster fed with both downloads) with time_s = final_s + delta for both downloads."""
import sys, json
import numpy as np
W='/home/user/desc_work'
sys.path.insert(0, W+'/cand/pipeline/r14/fcabr')
import torch; torch.set_num_threads(3)
from fcabr.variants import named
from fcabr.state import Download, History
R={}
for s in range(4): R.update(json.load(open(f'{W}/work/replay_{s}of4.json'))['sessions'])
ml=json.load(open(W+'/work/ml_calls.json'))
CT={s_: named.build_named(s_,'r19n') for s_ in range(5)}
for c_ in CT.values(): c_.reset()
ctl=CT[0]; m=ctl.media; TOP=sum(m.sizes_kbit[-1])/(len(m.sizes_kbit[-1])*m.segment_s); v=ctl._cp; G=ctl.cfg.forecast.regime_slow_median_kbps
def dl(r, delta):
    fin=(r['end']-r['start'])/1000; sz=r['bytes']*8/1000
    return Download(sz, fin+delta/1000, float(r['first_byte']-r['start']), sz/fin if fin>1e-9 else 0.0)
DELTAS=(0,2,5,20,50); out={}; maxdiff=0
for i,rec in R.items():
    if rec['status']!='ok': continue
    done=[]; seen=set()
    for r in ml[i]['requests']:
        if r['index'] in seen: continue
        seen.add(r['index']); done.append(r)
    res={}; ctl=CT[rec['seed']]
    for d in DELTAS:
        h=History(); h.add(dl(done[0],d)); D1=dl(done[1],d); h.add(D1)
        cap=float(np.mean(ctl.risk.scenarios(ctl.forecaster.forecast(h))[-1][:6]))/TOP
        gp=D1.goodput_kbps
        res[d]=[cap, bool(gp>v.fast_factor*TOP or (cap>v.cap_factor and gp>=G))]
    maxdiff=max(maxdiff, abs(res[0][0]-rec['cap_read'])); assert res[0][1]==rec['flag'], (i,res[0],rec['flag'],rec['cap_read'])
    out[i]=res
flips={d: sum(1 for r in out.values() if r[d][1]!=r[0][1]) for d in DELTAS}
fires={d: sum(1 for r in out.values() if r[d][1]) for d in DELTAS}
near={p: sum(1 for i,r in out.items() if not R[i]['cond_fast'] and R[i]['seg1_goodput_kbps']>=G and abs(r[0][0]/v.cap_factor-1)<p) for p in (0.01,0.05,0.10)}
json.dump({'n':len(out),'max_abs_diff_cap_read_vs_replay':maxdiff,'flag_flips_vs_delta0_ms':flips,'fires_at_delta_ms':fires,'cap_read_within_rel_band_of_threshold_and_decisive':near}, open(W+'/work/trigger_sensitivity.json','w'), indent=1)
print(len(out), maxdiff, flips, fires, near)
