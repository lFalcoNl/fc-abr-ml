import json, numpy as np
spec=json.load(open('/home/user/r14media/media_spec.json')); SZ=spec['sizes_bytes']
sim=json.load(open('sim_states.json')); S=json.load(open('pens_sessions.json'))
B={o['i']:o for o in S}
# (1) bytes vs media table at index k-1
n=ok=0
for o in S:
    for d in o['dec']:
        k=d[0]; n+=1; ok+= d[7]==SZ[d[6]][(k-1)%76]
print('last_bytes == sizes[last_rung][k-1]:',ok,'/',n)
# (2) next-size row used: state row 4 at decision k equals sizes[.][k] /1e6 ; and bytes delivered at k+1 equal sizes[rung_k][k]
bs=json.load(open('browser_states.json'))
n=ok=0
for key,st in bs.items():
    for x in st:
        k=x['k']; row=np.array(x['s'][4]); n+=1; ok+=np.allclose(row,[SZ[r][k%76]/1e6 for r in range(8)])
print('state row4 == sizes[:,k]:',ok,'/',n)
n=ok=0
for o in S:
    for a,b in zip(o['dec'],o['dec'][1:]):
        n+=1; ok+= (b[6]==a[3])
print('delivered rung of seg k == decided rung k:',ok,'/',n)
# (4) buffer at decision
def q(a): a=np.asarray(a); return f"med {np.median(a):.2f} p90 {np.percentile(a,90):.2f} p99 {np.percentile(a,99):.2f} max {a.max():.2f}"
for strat in ('normal','slow'):
    ids=[i for i in B if sim[str(i)]['stratum']==strat]
    print(strat,'buffer at decision browser',q([d[1] for i in ids for d in B[i]['dec']]),' sim',q([d['buffer_s'] for i in ids for d in sim[str(i)]['decisions']]))
