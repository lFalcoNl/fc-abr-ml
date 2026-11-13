import json,sys,numpy as np
sys.path.insert(0,'/home/user/r20_work/cand20/tree/pipeline/r14/pensieve20')
import pensieve20 as P
spec=json.load(open('/home/user/r14media/media_spec.json'))
sizes=[[x*8/1000 for x in row] for row in spec['sizes_bytes']]
S=json.load(open('pens_sessions.json'))
pol=P.PensievePolicy(sizes,50)
tot=dis=0; states={}
for o in S:
    pol.reset(); st=[]
    for d in o['dec']:
        k,buf,playing,rung,_,ms,lr,lb,fs,fin,tt=d
        pol.observe(lr,buf,lb*8/1000,fs); r=pol.act()
        tot+=1; dis+= r!=rung
        st.append({'k':k,'s':pol.s.tolist(),'p':pol.last_probs.tolist(),'rung':rung,'r':r})
    states[f"{o['i']}_{o['rep']}"]=st
print('decisions',tot,'disagree',dis)
json.dump(states,open('browser_states.json','w'))
