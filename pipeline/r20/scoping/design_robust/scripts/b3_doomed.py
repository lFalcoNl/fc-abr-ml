"""Browser replay of the 'doomed request' rescue: dash.js aborts a media request after fragmentRequestTimeout = 20 s and retries it from byte 0.
Rule at whole second k >= k_min of a new-segment download (rung >= 1, playing): r = max(rate of last second, mean rate of the last 3 s);
doomed = got + r * (T - k) < size  (T = 20 s - guard); fire after `persist` consecutive doomed checks, or at once when the progress counter fell
(a restart already happened). Refetch rung = highest j < rung with 2 RTT + size_j / r <= fit * max(left, seg_s), else 0."""
import sys, json
sys.path.insert(0,'/home/user/r20_work/design_robust/scripts'); sys.argv=['x']
import numpy as np, b2_replay as b2
R,SZ,VM,NS=b2.R,b2.SZ,b2.VM,b2.NS

def rule(q,P):
    rung=q['rung']; sizes=SZ[q['idx']%NS]; size=sizes[rung]; buf=q['buf_s']; rtt=q['rtt_s']
    if rung<1 or buf is None: return None
    hist=[0.0]; run=0
    for k,got,late in q['prog']:
        if got<hist[-1]-1:      # restart seen
            if P.get('on_restart',True): return k,pick(sizes,rung,max(got,1.0)/1.0 if False else max((got)/1.0,50.0),max(0.0,buf-k),rtt,P),'restart'
            hist=[0.0]
        hist.append(got)
        if k<P['k_min']: continue
        last=hist[-1]-hist[-2]; m3=(hist[-1]-hist[max(0,len(hist)-4)])/min(3,len(hist)-1)
        r=max(last,m3,1e-3)
        doomed = got + r*(P['T']-k) < size
        run = run+1 if doomed else 0
        if run>=P['persist']:
            left=max(0.0,buf-k)
            j=pick(sizes,rung,r,left,rtt,P)
            if size-got > P.get('rem_x',1.5)*sizes[j] + 2*rtt*r:
                return k,j,'doomed'
    return None

def pick(sizes,rung,r,left,rtt,P):
    for c in range(rung-1,0,-1):
        if 2*rtt+sizes[c]/r<=P['fit']*max(left,2.0): return c
    return 0

def evaluate(P,verbose=False):
    out=[]
    for wid,s in R.items():
        reqs=s['reqs']
        for qi,q in enumerate(reqs):
            if q['idx']<1 or q['buf_s'] is None or not q['check']: continue
            hit=rule(q,P)
            if hit is None: continue
            k,j,why=hit; sizes=SZ[q['idx']%NS]
            stall=max(0.0,q['dur_s']-q['buf_s'])
            ks,cs=b2.cum(q['prog'],q['size_kbit'],q['dur_s'])
            c_k=np.interp(k,ks,cs); need=c_k+sizes[j]
            if need<=cs[-1]: t_done=float(np.interp(need,cs,ks))
            else:
                rate=(cs[-1]-c_k)/max(1e-3,ks[-1]-k); t_done=ks[-1]+(need-cs[-1])/max(rate,1e-3)
            new_dur=k+2*q['rtt_s']+(t_done-k)
            new_stall=max(0.0,new_dur-q['buf_s'])
            shift=q['dur_s']-new_dur; t_ab=q['t_start_s']+k   # t_start_s is the LAST attempt's start for retried requests; lock estimate below uses request order only
            vm_seg=VM[q['idx']%NS][q['rung']]-VM[q['idx']%NS][j]
            lock=0.0; t=new_dur-k
            for q2 in reqs[qi+1:qi+8]:
                if t>=10.0: break
                if q2['rung']>j: lock+=VM[q2['idx']%NS][q2['rung']]-VM[q2['idx']%NS][j]
                t+=max(q2['dur_s'],0.3)+0.3
            out.append(dict(wid=wid,stratum=s['stratum'],half='AB'[wid%2],idx=q['idx'],rung=q['rung'],j=j,k=k,why=why,buf=q['buf_s'],dur=round(q['dur_s'],1),stall=round(stall,1),
                            new_dur=round(new_dur,1),new_stall=round(new_stall,1),vm_seg=round(vm_seg,1),vm_lock=round(lock,1)))
    return out

if __name__=='__main__':
    res={}
    grid={f'T19_k{k}_p{p}_fit{f}':dict(T=19,k_min=k,persist=p,fit=f) for k in (8,11,13,15) for p in (2,) for f in (0.0,0.5)}
    for name,P in grid.items():
        o=evaluate(P); res[name]=o
        for h in 'AB':
            oo=[x for x in o if x['half']==h]
            print(f"{name} half {h}: fires={len(oo)} (slow {sum(x['stratum']=='slow' for x in oo)}, restart-trig {sum(x['why']=='restart' for x in oo)}) stall {sum(x['stall'] for x in oo):.0f}s -> {sum(x['new_stall'] for x in oo):.0f}s ; slower-than-orig={sum(x['new_dur']>=x['dur'] for x in oo)} ; no-stall fires={sum(x['stall']==0 for x in oo)} ; would-have-timed-out(dur>20)={sum(x['dur']>20 for x in oo)} ; VMAF seg-units lost: seg {sum(x['vm_seg'] for x in oo):.0f} lock {sum(x['vm_lock'] for x in oo):.0f}")
    json.dump(res,open('/home/user/r20_work/design_robust/out/b3_doomed.json','w'),indent=1,default=float)
    for x in res['T19_k13_p2_fit0.5']: print({k:(round(float(v),1) if isinstance(v,(float,np.floating)) else v) for k,v in x.items() if k not in('stratum',)})
