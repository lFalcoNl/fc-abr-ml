"""Candidate 3 check: can R19n's FIRST decision (k = 1) be served from a precomputed table?
(1) rebuild the k=1 observation of every R19 browser session from ml_calls.json and run the real r19n controller: must equal the logged rung;
(2) build a (download time x time-to-first-byte) grid table per seed with the real controller, look up each session (nearest cell in log space), count mismatches."""
import sys, json, time
import numpy as np
sys.path.insert(0,'/home/user/r20_work/design_robust/tree/pipeline/r14/fcabr')
from fcabr.variants.named import build_named
from fcabr.state import Download, Observation
d=json.load(open('/home/user/desc_work/work/ml_calls.json'))
ctls={s:build_named(s,'r19n') for s in range(5)}
def dec(seed,size,t,rtt,buf=2.0,playing=False):
    c=ctls[seed]; c.reset()
    return c.decide(Observation(1,buf,playing,2,Download(size,t,rtt*1000.0,size/t)))
rows=[]; t0=time.time()
for wid,s in d.items():
    r0=s['requests'][0]; dc=s['decisions'][0]
    if dc['k']!=1 or not r0.get('first_byte'): continue
    t=(r0['end']-r0['start'])/1000; rtt=(r0['first_byte']-r0['start'])/1000; size=r0['bytes']*8/1000
    rows.append((int(wid),t,rtt,dc['rung'],dec(int(wid)%5,size,t,rtt,float(dc['buffer_s']))))
rows=np.array(rows); print('sessions',len(rows),'real controller == logged rung:',int((rows[:,3]==rows[:,4]).sum()),'ms/decision',1000*(time.time()-t0)/len(rows))
size=150661*8/1000
res={}
for nt,nr in ((160,12),(320,24)):
    T=np.exp(np.linspace(np.log(0.02),np.log(40),nt)); Rt=np.exp(np.linspace(np.log(0.003),np.log(1.0),nr))
    tab=np.zeros((5,nt,nr),int)
    for sd in range(5):
        for i,t in enumerate(T):
            for j,r in enumerate(Rt):
                tab[sd,i,j]=dec(sd,size,t,min(r,0.98*t))
    it=np.abs(np.log(rows[:,1])[:,None]-np.log(T)[None,:]).argmin(1); ir=np.abs(np.log(np.maximum(rows[:,2],1e-3))[:,None]-np.log(Rt)[None,:]).argmin(1)
    pred=tab[(rows[:,0]%5).astype(int),it,ir]
    for h in (0,1):
        m=rows[:,0]%2==h
        res[f'{nt}x{nr}|{"AB"[h]}']=dict(n=int(m.sum()),mismatch=int((pred[m]!=rows[m,4]).sum()),lower=int((pred[m]<rows[m,4]).sum()),higher=int((pred[m]>rows[m,4]).sum()))
    print(nt,nr,{k:v for k,v in res.items() if k.startswith(f'{nt}x')},flush=True)
    np.save(f'/home/user/r20_work/design_robust/out/k1_table_{nt}x{nr}.npy',tab)
json.dump(res,open('/home/user/r20_work/design_robust/out/k1_table.json','w'),indent=1)
