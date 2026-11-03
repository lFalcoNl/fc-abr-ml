import os, pathlib
HERE = pathlib.Path(__file__).resolve().parent
REPO = os.environ.get("FCABR_REPO") or str(next(q for q in HERE.parents if (q / "pipeline" / "lock_r13.py").is_file()))
"""realplayer11/runs pilots (RP9-week development windows, ML only): real vs sim for the ML; join with RP9 real comparator rows."""
import json, numpy as np
R=REPO+'/realplayer11/runs/'
rp9=[json.loads(l) for l in open(REPO+'/pipeline/p9_runs/sealed_rp9/rows_look3.jsonl')]
byname={r['name']:r for r in rp9}
byi={r['i']:r for r in rp9}
mets=['qoe_lin','p1203','rebuffer_s','stall_count','longest_stall_s','stalled','bitrate_mbps','startup_s','abandons','switches']
def se(d): return d.std(ddof=1)/np.sqrt(len(d))
for tag in ['r10b_obs','r10b_extra','r10b_extra2','r11a_pilot','r11c_pilot']:
    rows=[json.loads(l) for l in open(R+tag+'.jsonl')]
    idx=json.load(open(R+tag+'.indices.json'))
    names=set(r['name'] for r in rows)
    inrp9=sum(1 for n in names if n in byname)
    # window i in pilot rows: is it the RP9 index? check name match
    match_i=sum(1 for r in rows if r['i'] in byi and byi[r['i']]['name']==r['name'])
    labels=sorted(set(o[1] for r in rows for o in r['order']))
    print(f'\n===== {tag}: {len(rows)} rows, indices {len(idx)} (min {min(idx)} max {max(idx)}), names in RP9 look3 rows: {inrp9}, i-matched {match_i}; labels {labels[:6]}')
    print('%-14s %9s %9s %9s %9s'%('metric','real','sim','real-sim','se'))
    for m in mets:
        a=np.array([r['real']['ml'][m] for r in rows]); b=np.array([r['sim']['ml'][m] for r in rows])
        print('%-14s %9.4f %9.4f %9.4f %9.4f'%(m,a.mean(),b.mean(),(a-b).mean(),se(a-b)))
    # join with RP9 real comparators on the same windows (real r10b run in RP9 is another real run of the same window)
    if inrp9>0:
        comps=['robustmpc','bola','mpc','pensieve_puffer','ttp_mpc']
        print('-- ML (this pilot, real) minus RP9 real comparator on the same windows (positive = ML better); and RP9 real r10b on those windows')
        print('%-16s %-14s %9s %9s %9s %9s'%('comp','metric','m_pilot','se','m_r10b_rp9','sim_pilot'))
        for c in comps:
            for m in ['qoe_lin','p1203','rebuffer_s','stall_count','stalled','bitrate_mbps']:
                hi=m in('qoe_lin','p1203','bitrate_mbps')
                pr=[]; r10=[]; sm=[]
                for r in rows:
                    q=byname.get(r['name'])
                    if not q: continue
                    a=r['real']['ml'][m]; b=q['real'][c][m]; a10=q['real']['ml'][m]; s=r['sim']['ml'][m]; sc=q['sim'][c][m]
                    pr.append((a-b) if hi else (b-a)); r10.append((a10-b) if hi else (b-a10)); sm.append((s-sc) if hi else (sc-s))
                pr=np.array(pr); r10=np.array(r10); sm=np.array(sm)
                print('%-16s %-14s %9.4f %9.4f %9.4f %9.4f'%(c,m,pr.mean(),se(pr),r10.mean(),sm.mean()))
