import json, numpy as np, collections
sim=json.load(open('sim_states.json')); S=json.load(open('pens_sessions.json'))
B={o['i']:o for o in S}
# ml arm k=1 fetch in same windows
ml={}
for s in range(19):
    for l in open(f'rows/r{s}.jsonl'):
        d=json.loads(l)
        if 'pensieve' in d['arms'] and d['arms'].get('ml',{}).get('dec'):
            ml[d['i']]=d['arms']['ml']['dec']
r=[(B[i]['dec'][0][8], ml[i][0][8]) for i in B if i in ml and B[i]['dec']]
r=np.array(r); print('k=1 fetch_s pensieve vs ml same window (segment 0 rung 2): med ratio',np.median(r[:,0]/r[:,1]),'corr',np.corrcoef(r.T)[0,1],len(r))
for strat in ('slow','normal'):
    ids=[i for i in B if sim[str(i)]['stratum']==strat]
    def stats(seqs):
        ent=leave=n0=nn=0; first0=0; never_left=0
        for sq in seqs:
            first0+= sq[0]==0
            for a,b in zip(sq,sq[1:]):
                if a!=0: nn+=1; ent+= b==0
                else: n0+=1; leave+= b!=0
        return dict(k1_r0=first0/len(seqs), p_enter=ent/max(nn,1), p_leave=leave/max(n0,1))
    bseq=[[d[3] for d in B[i]['dec'][:49]] for i in ids]; sseq=[[d['rung'] for d in sim[str(i)]['decisions']] for i in ids]
    print(strat,'browser',stats(bseq)); print(strat,'sim    ',stats(sseq))
    # paired: browser r0 share - sim r0 share split by k1 rung
    for c in [(0,0),(0,1),(1,0),(1,1)]:
        sel=[(np.mean(np.array(b)==0),np.mean(np.array(s)==0)) for b,s in zip(bseq,sseq) if (b[0]==0)==c[0] and (s[0]==0)==c[1]]
        if sel: a=np.array(sel); print(f'   k1 r0 browser={c[0]} sim={c[1]}: n {len(a)} r0 share b {a[:,0].mean():.3f} s {a[:,1].mean():.3f}')
