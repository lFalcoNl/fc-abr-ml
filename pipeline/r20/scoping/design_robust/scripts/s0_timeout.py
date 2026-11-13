"""Start-up tail: segment 0 (rung 2) under dash.js's 20 s request timeout (abort, retry from byte 0 after ~1 s), on the trace (1-s ticks, no TCP model).
Predicted ML start-up = time until segment 0 is complete (startup buffer = one segment), compared with the browser's ML start-up; then the start-up T20 rule:
at whole second k >= k_min, r = max(last second, mean of last 3 s); doomed if got + r*(19-k) < size for 2 checks -> refetch segment 0 at rung 0."""
import json, gzip, numpy as np
z=np.load('/home/user/desc_work/kit/pipeline/r19/draw/draw19_windows.npz'); cap=z['cap']; rttm=z['rtt']
m=json.load(open('/home/user/desc_work/cand/pipeline/r14/fcabr/fcabr/data/media.json'))
S2=m['sizes_bytes']['2'][0]*8/1000; S0=m['sizes_bytes']['0'][0]*8/1000
rows={json.loads(l)['i']:json.loads(l) for l in gzip.open('/home/user/desc_work/work/scores.jsonl.gz')}
win=json.load(open('/home/user/desc_work/work/windows.json'))
def dl(c, t0, size, tmax=None):
    """finish time of a download of `size` kbit started at t0 on per-second capacities c (wraps); None if not done by t0+tmax. Also per-second got."""
    t=t0; rem=size; got=[]
    while True:
        i=int(np.floor(t)); dt=i+1-t; bw=c[i%len(c)]
        if bw*dt>=rem: return t+rem/bw
        rem-=bw*dt; t=i+1.0
        if tmax is not None and t-t0>=tmax: return None
def got_at(c,t0,k):
    t=t0; g=0.0
    while t<t0+k-1e-9:
        i=int(np.floor(t)); dt=min(i+1,t0+k)-t; g+=c[i%len(c)]*dt; t+=dt
    return g
def base(c,rtt):
    t=0.0
    for _ in range(12):
        e=dl(c,t+rtt,S2,20.0-rtt)
        if e is not None: return e
        t+=21.0
    return t
def rule(c,rtt,kmin,persist=2,T=19.0):
    t=0.0
    for a in range(12):
        run=0; g=[0.0]
        for k in range(1,20):
            e=dl(c,t+rtt,S2,max(1e-6,k-rtt))
            if e is not None: return e,False
            g.append(got_at(c,t+rtt,max(0.0,k-rtt)))
            if k>=kmin:
                r=max(g[-1]-g[-2],(g[-1]-g[max(0,len(g)-4)])/min(3,len(g)-1),1e-3)
                run=run+1 if g[-1]+r*(T-k)<S2 else 0
                if run>=persist and S2-g[-1]>1.5*S0:
                    return dl(c,t+k+rtt,S0),True     # refetch (assumed not to time out again; rung 0 is 5x smaller)
        t+=21.0
    return t,False
out={}
ids=[i for i in range(6000) if win[i]['stratum']=='slow' and 'ml' in rows[i]['arms'] and 'startup_time_s' in rows[i]['arms']['ml'] and 'startup_time_s' in rows[i]['arms'].get('dashjs_throughput',{})]
b=np.array([base(cap[i],rttm[i,0]/1000) for i in ids]); ml=np.array([rows[i]['arms']['ml']['startup_time_s'] for i in ids]); th=np.array([rows[i]['arms']['dashjs_throughput']['startup_time_s'] for i in ids])
print('n',len(ids),'trace-predicted seg-0 time vs browser ML start-up: corr',np.corrcoef(b,ml)[0,1],'| sessions predicted > 19 s:',int((b>19).sum()),'browser >19 s:',int((ml>19).sum()),'both:',int(((b>19)&(ml>19)).sum()))
print('browser: ML mean %.3f Thr mean %.3f gap %.3f'%(ml.mean(),th.mean(),(ml-th).mean()))
for kmin in (4,6,8,10,13):
    r=[rule(cap[i],rttm[i,0]/1000,kmin) for i in ids]; e=np.array([x[0] for x in r]); f=np.array([x[1] for x in r])
    d=e-b   # change of predicted seg-0 completion; applied to browser start-up as a shift
    new=ml+d
    hA=np.array([i%2==0 for i in ids])
    out[kmin]=dict(fires=int(f.sum()),fires_A=int((f&hA).sum()),fires_B=int((f&~hA).sum()),worse=int((d>0.05).sum()),mean_change_s=float(d.mean()),mean_change_A=float(d[hA].mean()),mean_change_B=float(d[~hA].mean()),
                   gap_after=float((new-th).mean()),p99_before=float(np.percentile(ml,99)),p99_after=float(np.percentile(new,99)),max_before=float(ml.max()),max_after=float(new.max()),worst_increase=float(d.max()))
    print('k_min',kmin,out[kmin])
json.dump(out,open('/home/user/r20_work/design_robust/out/s0_timeout.json','w'),indent=1)
