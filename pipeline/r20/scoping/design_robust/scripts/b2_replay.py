"""Offline replay of the rescue rule on the real per-second progress of R19n's browser downloads (R19, 6000 windows).
For a fire at second k with refetch rung j the refetch time is read from the ORIGINAL download's own later progress (time until size_j more kbit arrived,
after 2 session RTTs), so no trace model is used. Lock cost: later new-segment requests that would start within 10 s of the abandon are capped at j.
python3 b2_replay.py  -> prints a table per parameter set and half."""
import pickle, json, sys, math
import numpy as np
D='/home/user/r20_work/design_robust'
R=pickle.load(open(f'{D}/out/b1_reqs.pkl','rb'))
m=json.load(open('/home/user/desc_work/cand/pipeline/r14/fcabr/fcabr/data/media.json'))
NS=len(m['sizes_bytes']['0'])
SZ=np.array([[m['sizes_bytes'][str(r)][i]*8/1000 for r in range(8)] for i in range(NS)])
VM=np.array([[m['per_segment'][str(r)][i] for r in range(8)] for i in range(NS)])

def cum(prog, size, dur):
    """cumulative delivered kbit at each whole second (restarts counted as continued delivery), then the end point."""
    ks=[0.0]; cs=[0.0]; prev=0.0; c=0.0
    for k,g,late in prog:
        inc = g-prev if g>=prev-1 else g
        c+=max(0.0,inc); prev=g; ks.append(float(k)); cs.append(c)
    last_inc = size-prev if size>=prev else size
    if dur>ks[-1]: ks.append(dur); cs.append(c+max(0.0,last_inc))
    return np.array(ks), np.array(cs)

def rule(req, P):
    """first second at which the rule fires -> (k, j) or None. Same arithmetic as variants/r20_robust.py RescueRule._holds."""
    rung=req['rung']; sizes=SZ[req['idx']%NS]; size=sizes[rung]; buf=req['buf_s']
    if rung<P.get('min_rung',1) or buf is None: return None
    prev=0.0; rtt=req['rtt_s']
    for k,got,late in req['prog']:
        inc=got-prev; prev=got
        if k<P['min_k']: continue
        if P.get('max_got') is not None and got>P['max_got']*size: continue
        last=max(inc,0.0)/max(1e-3,min(1.0,k-rtt))
        avg=got/max(1e-3,k-rtt)
        r=max(last,avg,1e-3) if P.get('opt',True) else max(last,1e-3)
        left=max(0.0,buf-k); t_fin=(size-got)/r
        if t_fin-left<=P['stall_s']: continue
        t0=2*rtt+sizes[0]/r
        if P.get('lrm') is not None and left>P['lrm']*t0+P.get('lrm_margin_s',1.0): continue
        j=0
        if P.get('fit',0)>0:
            for c in range(rung-1,0,-1):
                if 2*rtt+sizes[c]/r<=P['fit']*left: j=c; break
        if 2*rtt+sizes[j]/r>t_fin-P['gain_s']: continue
        return k,j
    return None

def evaluate(P, half=None, stratum='slow', verbose=False):
    tot=dict(n=0,fires=0,sess_fire=0,stall0=0.0,saved=0.0,vm_seg=0.0,vm_lock=0.0,harm=0,big0=0,big1=0)
    per=[]
    for wid,s in R.items():
        if s['stratum']!=stratum: continue
        if half is not None and wid%2!=half: continue
        tot['n']+=1; reqs=s['reqs']; st0=0.0; sv=0.0; f=0
        skip_until=-1
        for qi,q in enumerate(reqs):
            if q['idx']<1 or q['buf_s'] is None or not q['check']: continue
            stall=max(0.0,q['dur_s']-q['buf_s']); st0+=stall
            if q['t_start_s']<skip_until: continue
            hit=rule(q,P)
            if hit is None: continue
            k,j=hit; sizes=SZ[q['idx']%NS]
            ks,cs=cum(q['prog'],q['size_kbit'],q['dur_s'])
            c_k=np.interp(k,ks,cs); need=c_k+sizes[j]
            if need<=cs[-1]: t_done=float(np.interp(need,cs,ks))
            else:
                rate=(cs[-1]-c_k)/max(1e-3,ks[-1]-k); t_done=ks[-1]+(need-cs[-1])/max(rate,1e-3)
            t_ref=2*q['rtt_s']+(t_done-k)
            new_dur=k+t_ref
            if new_dur>=q['dur_s']:   # refetch would not have been faster: count as a harmful fire (keeps original stall, loses quality)
                tot['harm']+=1
            new_stall=max(0.0,min(new_dur,q['dur_s']+2*q['rtt_s'])-q['buf_s']) if new_dur<q['dur_s'] else stall
            sv+=stall-new_stall; f+=1
            tot['vm_seg']+=VM[q['idx']%NS][q['rung']]-VM[q['idx']%NS][j]
            # lock: following new-segment requests starting (in the shifted timeline) within 10 s of the abandon
            shift=q['dur_s']-min(new_dur,q['dur_s']); t_ab=q['t_start_s']+k
            for q2 in reqs[qi+1:]:
                if q2['t_start_s']-shift>=t_ab+10.0: break
                if q2['rung']>j: tot['vm_lock']+=VM[q2['idx']%NS][q2['rung']]-VM[q2['idx']%NS][j]
            skip_until=t_ab+10.0+shift
            if verbose: print(wid,q['idx'],'rung',q['rung'],'->',j,'k',k,'buf',q['buf_s'],'dur',round(q['dur_s'],1),'stall',round(stall,1),'new',round(new_stall,1))
        tot['fires']+=f; tot['sess_fire']+=f>0; tot['stall0']+=st0; tot['saved']+=sv
        per.append((wid,st0,st0-sv))
    n=tot['n']; a=np.array([p[1] for p in per]); b=np.array([p[2] for p in per])
    return dict(n=n,fires_per_100=100*tot['fires']/n,sess_fire_pct=100*tot['sess_fire']/n,harm=tot['harm'],stall0=tot['stall0']/n,stall1=(tot['stall0']-tot['saved'])/n,
                d_stall_pct=-100*tot['saved']/max(tot['stall0'],1e-9),p99_0=float(np.percentile(a,99)),p99_1=float(np.percentile(b,99)),
                gt5_0=100*float((a>5).mean()),gt5_1=100*float((b>5).mean()),d_vmaf=-(tot['vm_seg']+tot['vm_lock'])/50/n,d_vmaf_seg=-tot['vm_seg']/50/n,
                saved_s_per_fire=tot['saved']/max(tot['fires'],1))

if __name__=='__main__':
    base=dict(min_k=2,stall_s=4.0,max_got=None,gain_s=2.0,lrm=1.5,lrm_margin_s=1.0,fit=0.0)
    sets={'lrm1.5_s4':base,'lrm1.5_s4_got.5':{**base,'max_got':0.5},'lrm1.5_s2':{**base,'stall_s':2.0},'lrm1.5_s8':{**base,'stall_s':8.0},
          'lrm3_s4':{**base,'lrm':3.0},'lrm1_m0_s4':{**base,'lrm':1.0,'lrm_margin_s':0.0},'imm_k3_s6':{**base,'lrm':None,'min_k':3,'stall_s':6.0},'imm_k3_s6_got.5':{**base,'lrm':None,'min_k':3,'stall_s':6.0,'max_got':0.5},
          'lrm1.5_s4_fit.5':{**base,'fit':0.5},'lrm3_s4_fit.5':{**base,'lrm':3.0,'fit':0.5},'lrm1.5_s4_last':{**base,'opt':False},'lrm1.5_s4_r2':{**base,'min_rung':2}}
    res={}
    for name,P in sets.items():
        for h in (0,1):
            e=evaluate(P,h); res[f'{name}|{"AB"[h]}']=e
            print(f"{name:18s} {'AB'[h]} n={e['n']} fires/100={e['fires_per_100']:.1f} sess%={e['sess_fire_pct']:.1f} harm={e['harm']} stall {e['stall0']:.3f}->{e['stall1']:.3f} ({e['d_stall_pct']:+.0f}%) p99 {e['p99_0']:.1f}->{e['p99_1']:.1f} >5s {e['gt5_0']:.1f}->{e['gt5_1']:.1f}% dVMAF {e['d_vmaf']:+.3f} (seg {e['d_vmaf_seg']:+.3f}) saved/fire {e['saved_s_per_fire']:.1f}s")
    e=evaluate(base,None,'normal'); print('normal base',e)
    json.dump(res,open(f'{D}/out/b2_replay.json','w'),indent=1)
