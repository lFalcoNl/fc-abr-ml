import json,numpy as np
S=json.load(open('pens_sessions.json')); sim=json.load(open('sim_states.json'))
rows=[]
for o in S:
    s=sim[str(o['i'])]
    if s['stratum']!='slow': continue
    b0=[d[7]*8/d[8]/1000 for d in o['dec'][:49] if d[6]==0]; s0=[x['kbit']/x['dl_s'] for x in s['decisions'] if x['last_rung']==0]
    bt=[d[8]/max(d[10],1e-3) for d in o['dec'][:49] if d[6]==0]
    if len(b0)>=5 and len(s0)>=5:
        rows.append((np.percentile(b0,90),np.percentile(s0,90),np.median(b0),np.median(s0),np.median(bt),np.median(s['bw_kbps'][:200])))
r=np.array(rows); print('slow windows with >=5 rung-0 downloads in both:',len(r))
print('p90 rung-0 tput browser/sim median ratio',np.median(r[:,0]/r[:,1]).round(3),' median tput ratio',np.median(r[:,2]/r[:,3]).round(3))
print('browser rung-0 fetch/ttfb median',np.median(r[:,4]).round(2))
print('rung-0 tput / window median capacity: browser',np.median(r[:,2]/r[:,5]).round(3),'sim',np.median(r[:,3]/r[:,5]).round(3))
# escape threshold: probability of leaving 0 vs measured tput, pooled
for name,pairs in (('browser',[(d[7]*8/d[8]/1000, d[3]!=0) for o in S for d in o['dec'] if d[6]==0]),('sim',[(x['kbit']/x['dl_s'], x['rung']!=0) for s in sim.values() for x in s['decisions'] if x['last_rung']==0])):
    p=np.array(pairs,float)
    print(name,' '.join(f"[{lo}-{hi}): n {int(((p[:,0]>=lo)&(p[:,0]<hi)).sum())} esc {p[(p[:,0]>=lo)&(p[:,0]<hi),1].mean() if ((p[:,0]>=lo)&(p[:,0]<hi)).sum() else 0:.3f}" for lo,hi in ((0,400),(400,600),(600,800),(800,1000),(1000,1e9))))
