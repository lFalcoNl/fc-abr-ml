#!/usr/bin/env python3
"""QoE LOSS DECOMPOSITION (read-only) for the traces where LSTM trails the best classic.
For each losing trace, compare LSTM vs the v9-winning baseline (mean over held-out seeds
8/29/47/61): decompose the v9 gap into bitrate / stall / switch components, report exact
behavioral facts (mean rung, switches, stall-s), and classify CEILING vs FIXABLE."""
import json, glob, os, re, math
from collections import defaultdict
import numpy as np

dir_in = open("/tmp/phenom_dir_heldout.txt").read().strip()
LADDER=[200,400,800,1500,3000,6000,10000,16000]
def rung_idx(kbps): return min(range(8), key=lambda i: abs(LADDER[i]-kbps))
CLASSICS=['ewma_throughput','robust_mpc','bola_enhanced']; ALGOS=CLASSICS+['advanced_full']
LBL={'ewma_throughput':'EWMA','robust_mpc':'MPC','bola_enhanced':'BOLA','advanced_full':'LSTM'}
LOSING=['home_evening_mild_congestion','lte_5g_handover','stadium_congestion_collapse',
        'docsis_bufferbloat_upload','starlink_jitter_dropouts','competing_video_call','train_tunnel_fades']
PAT=re.compile(r"R\d+_("+"|".join(ALGOS)+r")_(.+)_seed(\d+)\.json$")

def v9_parts(BR,rr,sc,sw):
    base=(max(BR,1)/16000)**0.30*100; surv=math.exp(-8*rr)*math.exp(-0.04*sc); pen=min(15,sw*1.5)
    return base,surv,pen

# gather per (algo,trace) mean over seeds
data=defaultdict(lambda: defaultdict(list))
for f in glob.glob(os.path.join(dir_in,"R*_*.json")):
    if 'browser-log' in f: continue
    m=PAT.search(os.path.basename(f))
    if not m: continue
    a,t=m.group(1),m.group(2)
    if t not in LOSING: continue
    try:
        d=json.load(open(f)); s=d['summary']; r=d['results']
        ru=np.mean([rung_idx(x.get('delivered_bitrate',0) or 0) for x in r])
        data[(a,t)]['BR'].append(s.get('mean_delivered_bitrate',0) or 0)
        data[(a,t)]['rr'].append(s.get('rebuffer_ratio',0) or 0)
        data[(a,t)]['sc'].append(s.get('total_stalls',0) or 0)
        data[(a,t)]['ss'].append(s.get('total_stall_duration_s',0) or 0)
        data[(a,t)]['sw'].append(s.get('total_switches',0) or 0)
        data[(a,t)]['rung'].append(ru)
        data[(a,t)]['v9'].append(s.get('qoe_0_100_v9_survival',0) or 0)
    except: pass
def M(a,t,k):
    v=data[(a,t)][k]; return float(np.mean(v)) if v else float('nan')

rows=[]
for t in LOSING:
    # winner = best classic by v9
    cl={a:M(a,t,'v9') for a in CLASSICS}
    w=max(cl,key=cl.get)
    L='advanced_full'
    BRl,BRw=M(L,t,'BR'),M(w,t,'BR'); rrl,rrw=M(L,t,'rr'),M(w,t,'rr')
    scl,scw=M(L,t,'sc'),M(w,t,'sc'); ssl,ssw=M(L,t,'ss'),M(w,t,'ss')
    swl,sww=M(L,t,'sw'),M(w,t,'sw'); rul,ruw=M(L,t,'rung'),M(w,t,'rung')
    v9l,v9w=M(L,t,'v9'),M(w,t,'v9')
    Al,Sl,Pl=v9_parts(BRl,rrl,scl,swl); Aw,Sw,Pw=v9_parts(BRw,rrw,scw,sww)
    # exact symmetric decomposition of (Aw*Sw - Al*Sl) + switch
    quality_c=(Aw-Al)*(Sw+Sl)/2      # >0 => winner higher bitrate (LSTM bitrate deficit)
    stall_c=(Sw-Sl)*(Aw+Al)/2        # >0 => winner better survival (LSTM stalls more)
    switch_c=(Pl-Pw)                  # >0 => LSTM switches more
    gap=v9w-v9l
    comps={'bitrate':quality_c,'stall':stall_c,'switch':switch_c}
    dom=max(comps,key=lambda k:comps[k])
    # classification
    more_stall = ssl>ssw+0.5
    lower_bitrate = BRl<BRw*0.97
    more_switch = swl>sww+1
    winner_stalls_more = ssw>ssl+0.5
    if dom=='stall' and more_stall:
        cls='FIXABLE'; mech='residual stalls (LSTM stalls %.1fs vs winner %.1fs on this fade) — damper/stall-veto not catching this pattern'%(ssl,ssw)
        recover=stall_c
    elif dom=='bitrate' and lower_bitrate and not winner_stalls_more:
        cls='FIXABLE'; mech='over-conservatism: LSTM mean rung %.2f vs winner %.2f with NO extra stalls — the higher rung is provably deliverable'%(rul,ruw)
        recover=quality_c
    elif dom=='switch' and more_switch:
        cls='FIXABLE'; mech='residual oscillation: LSTM %.0f switches vs winner %.0f'%(swl,sww)
        recover=switch_c
    elif dom=='bitrate' and lower_bitrate and winner_stalls_more:
        cls='CEILING'; mech='LSTM trades bitrate for safety: winner takes higher rung but stalls MORE (%.1fs vs %.1fs); LSTM loses only because v9 under-rewards the avoided stalls here (metric-dependent)'%(ssw,ssl)
        recover=0.0
    else:
        cls='CEILING'; mech='near-tie / no single recoverable deficit (winner ~optimal for the fades)'
        recover=max(0.0,gap)
    rows.append(dict(t=t,w=LBL[w],gap=gap,dom=dom,comps=comps,rul=rul,ruw=ruw,swl=swl,sww=sww,
                     ssl=ssl,ssw=ssw,BRl=BRl,BRw=BRw,v9l=v9l,v9w=v9w,cls=cls,mech=mech,recover=recover))

# ---- print table ----
print("\nQoE LOSS DECOMPOSITION — LSTM vs v9-winning classic (held-out mean, seeds 8/29/47/61)\n")
hdr="%-28s %-6s %5s | %-8s | rung L/W | sw L/W | stall-s L/W | class | recover"%('trace','winner','gapV9','dominant')
print(hdr); print('-'*len(hdr))
for r in rows:
    print("%-28s %-6s %5.1f | %-8s | %.1f/%.1f | %2.0f/%2.0f | %4.1f/%4.1f | %-7s | ~%.1f"%(
        r['t'][:28], r['w'], r['gap'], r['dom'], r['rul'],r['ruw'], r['swl'],r['sww'],
        r['ssl'],r['ssw'], r['cls'], r['recover']))
print("\nComponent split of each v9 gap (points; +bitrate=LSTM lower rung, +stall=LSTM stalls more, +switch=LSTM switches more):")
for r in rows:
    c=r['comps']; print("  %-28s bitrate=%+5.1f stall=%+5.1f switch=%+5.1f  -> %s"%(r['t'][:28],c['bitrate'],c['stall'],c['switch'],r['dom']))
print("\nClassification + specific mechanism:")
for r in rows:
    print("  [%-7s] %-28s %s"%(r['cls'],r['t'][:28],r['mech']))
nfix=sum(1 for r in rows if r['cls']=='FIXABLE'); rec=sum(r['recover'] for r in rows if r['cls']=='FIXABLE')
print("\nSUMMARY: %d/%d FIXABLE, %d CEILING. Approx recoverable v9 (sum over fixable traces, if fully closed): ~%.1f pts."%(
    nfix,len(rows),len(rows)-nfix,rec))
json.dump([{k:(v if not isinstance(v,dict) else v) for k,v in r.items()} for r in rows],
          open(os.path.join(os.path.dirname(dir_in),'..','..','scopus','work','qoe_loss_decomp.json') if False else '/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/scopus/work/qoe_loss_decomp.json','w'),indent=2,default=float)
