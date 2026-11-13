import json,glob,collections
out=[]
for s in range(19):
    for l in open(f'rows/r{s}.jsonl'):
        d=json.loads(l)
        p=d['arms'].get('pensieve')
        if not p: continue
        out.append({'slice':s,'i':d['i'],'rep':d['rep'],'name':d['name'],'summary':p.get('summary'),'dec':p.get('dec'),'err':p.get('error') or p.get('player_error'), 'keys':list(p.keys())})
json.dump(out,open('pens_sessions.json','w'))
print(len(out), sum(1 for o in out if o['dec']))
print(collections.Counter(tuple(sorted(o['keys'])) for o in out).most_common(3))
# k consecutive?
bad=0
for o in out:
    if not o['dec']: continue
    ks=[x[0] for x in o['dec']]
    if ks!=list(range(1,len(ks)+1)): bad+=1
print('nonconsec',bad)
import statistics
print(collections.Counter(len(o['dec']) for o in out if o['dec']).most_common(8))
