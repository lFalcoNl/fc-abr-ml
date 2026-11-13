import json,sys,numpy as np
sys.path.insert(0,'/home/user/r20_work/cand20/tree/pipeline/r14/pensieve20')
import pensieve20 as P
spec=json.load(open('/home/user/r14media/media_spec.json')); sizes=[[x*8/1000 for x in r] for r in spec['sizes_bytes']]
S=json.load(open('pens_sessions.json')); EV=json.load(open('pens_events.json')); sim=json.load(open('sim_states.json'))
pol=P.PensievePolicy(sizes,50)
n=ch=0; diffs=[]; esc_b=esc_c=n0=0; strat_ch={'slow':[0,0],'normal':[0,0]}
for o in S:
    key=f"{o['i']}_{o['rep']}"
    if key not in EV: continue
    first={}
    for e in EV[key]:
        if e['type']=='segment_loaded' and e['index'] not in first: first[e['index']]=e['buffer_s']
    pol.reset(); st=sim[str(o['i'])]['stratum']
    for d in o['dec']:
        k,buf,playing,rung=d[:4]; lr,lb,fs=d[6],d[7],d[8]
        b2=buf if (k==1 or (k-1) not in first) else max(buf, first[k-1]+2.0)
        diffs.append(b2-buf)
        pol.observe(lr,b2,lb*8/1000,fs)
        u=pol.rng.randint(1,1000)/1000.0; p=pol.probs(pol.s); r2=int((np.cumsum(p)>u).argmax())
        n+=1; ch+= r2!=rung; strat_ch[st][0]+=1; strat_ch[st][1]+= r2!=rung
        if lr==0: n0+=1; esc_b+= rung!=0; esc_c+= r2!=0
d=np.array(diffs); print('sim-semantics buffer minus browser buffer: mean',d.mean().round(3),'p50',np.median(d).round(3),'p90',np.percentile(d,90).round(3),'share>0.5s',(d>0.5).mean().round(3))
print('one-step decisions changed',ch,'/',n, strat_ch)
print('at last_rung 0: escape browser',esc_b,'/',n0,' with sim-semantics buffer',esc_c)
