import json,sys,numpy as np
sys.path.insert(0,'/home/user/r20_work/cand20/tree/pipeline/r14/pensieve20')
import pensieve20 as P
spec=json.load(open('/home/user/r14media/media_spec.json')); sizes=[[x*8/1000 for x in r] for r in spec['sizes_bytes']]
S=json.load(open('pens_sessions.json')); sim=json.load(open('sim_states.json')); BS=json.load(open('browser_states.json'))
pol=P.PensievePolicy(sizes,50)
def one(lr,buf,kbit,dl):
    pol.reset(); pol.observe(lr,buf,kbit,dl); return pol.act(), pol.s.copy(), pol.last_probs
a=b=c=n=0; rowdiff=[]; pr=[]
for o in S:
    d=o['dec'][0]; s=sim[str(o['i'])]['decisions'][0]
    rb,sb,pb=one(d[6],d[1],d[7]*8/1000,d[8])
    rs,ss,ps=one(s['last_rung'],s['buffer_s'],s['kbit'],s['dl_s'])
    rx,_,_=one(d[6],d[1],d[7]*8/1000,s['dl_s'])          # browser k=1 inputs with the simulator's download time
    ry,_,_=one(s['last_rung'],s['buffer_s'],s['kbit'],d[8])  # simulator inputs with the browser's fetch time
    n+=1; a+= rb==d[3] and rs==s['rung']; b+= rx==s['rung']; c+= ry==d[3]
    rowdiff.append([np.abs(sb[r]-ss[r]).max() for r in range(6)])
    pr.append((pb[0],ps[0]))
print('k=1 reproduce both',a,'/',n,'| browser inputs + sim dl -> sim rung',b,'| sim inputs + browser fetch -> browser rung',c)
print('k=1 max |state diff| per row (0 lastbr,1 buf,2 tput,3 dl,4 sizes,5 left):',np.max(rowdiff,axis=0).round(4))
pr=np.array(pr); print('k=1 mean P(rung0) browser',pr[:,0].mean().round(3),'sim',pr[:,1].mean().round(3))
# P(rung 0) at k=1 as function of segment-0 throughput (kbps)
T=[]
for o in S:
    d=o['dec'][0]; T.append((d[7]*8/d[8]/1000, d[3]==0))
T=np.array(T); 
for lo,hi in ((0,500),(500,800),(800,1000),(1000,1200),(1200,1500),(1500,2000),(2000,1e9)):
    m=(T[:,0]>=lo)&(T[:,0]<hi); print(f'  seg0 tput {lo}-{hi} kbps: n {m.sum()} share rung0 {T[m,1].mean() if m.sum() else float("nan"):.2f}')
s0=np.array([sim[str(o['i'])]['decisions'][0]['kbit']/sim[str(o['i'])]['decisions'][0]['dl_s'] for o in S]); b0=T[:,0]
print('seg0 measured tput browser med',np.median(b0).round(0),'sim',np.median(s0).round(0),'ratio med',np.median(b0/s0).round(3))
