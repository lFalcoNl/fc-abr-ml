import json, numpy as np, collections
sim=json.load(open('sim_states.json')); S=json.load(open('pens_sessions.json'))
B={o['i']:o for o in S}
def q(a): a=np.asarray(a); return f"med {np.median(a):.3f} p25 {np.percentile(a,25):.3f} p75 {np.percentile(a,75):.3f} mean {a.mean():.3f}"
for strat in ('slow','normal'):
    ids=[i for i in B if sim[str(i)]['stratum']==strat]
    br=[d[3] for i in ids for d in B[i]['dec'][:49]]; sr=[d['rung'] for i in ids for d in sim[str(i)]['decisions']]
    print(strat,len(ids),'decision rung share browser',np.bincount(br,minlength=8)/len(br),'\n   sim',np.round(np.bincount(sr,minlength=8)/len(sr),3))
    brall=[d[3] for i in ids for d in B[i]['dec']]; print('   browser all decisions r0', np.mean(np.array(brall)==0))
# k=1: identical segment 0 at rung 2
print('--- k=1 (segment 0 at rung 2 in both)')
rows=[]
for i in B:
    b=B[i]['dec'][0]; s=sim[str(i)]['decisions'][0]
    rows.append((b[8],s['dl_s'],b[10],s['rtt_ms']/1000,b[1],s['buffer_s'],b[3],s['rung'],b[7]*8/1000,s['kbit']))
r=np.array(rows,dtype=float)
print('size equal', np.allclose(r[:,8],r[:,9]))
print('browser fetch_s',q(r[:,0])); print('sim dl_s',q(r[:,1])); print('ratio b/s',q(r[:,0]/r[:,1]))
print('browser ttfb',q(r[:,2])); print('sim rtt',q(r[:,3])); print('ttfb/rtt',q(r[:,2]/r[:,3]))
print('buffer b',q(r[:,4]),'sim',q(r[:,5]))
print('k1 rung agree',np.mean(r[:,6]==r[:,7]), 'browser r0',np.mean(r[:,6]==0),'sim r0',np.mean(r[:,7]==0))
