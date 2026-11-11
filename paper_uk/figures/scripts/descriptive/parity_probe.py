"""Probe: why the replayed rung at k=1 differs from the logged one in some browser ML sessions. Tries playing in {False, True} and fetch_s = final_s + delta (firstStart is Date.now() at FRAGMENT_LOADING_STARTED, not logged)."""
import sys, json, collections
W='/home/user/desc_work'
sys.path.insert(0, W+'/cand/pipeline/r14/fcabr')
import torch; torch.set_num_threads(2)
from fcabr.variants import named
from fcabr.adapters import DeciderSession
R={}
for s in range(4): R.update(json.load(open(f'{W}/work/replay_{s}of4.json'))['sessions'])
ml=json.load(open(W+'/work/ml_calls.json'))
bad1=[i for i,v in R.items() if v['status']=='ok' and v['parity']['1'][0]!=v['parity']['1'][1]]
DS={s_: DeciderSession(named.build_named(s_,'r19n')) for s_ in range(5)}
c=collections.Counter()
for i in bad1:
    m=ml[i]; d=m['requests'][0]; dec=m['decisions'][0]; fin=(d['end']-d['start'])/1000
    hit=None; ds=DS[R[i]['seed']]
    for delta in (0,1,2,3,5,8,12,20,40):
        for pl in (False,True):
            ds.session.reset(); ds.session.record(d['rung'], d['bytes']*8/1000, fin+delta/1000, fin, (d['first_byte']-d['start'])/1000)
            if ds.session.decide(float(dec['buffer_s']),pl)==dec['rung'] and hit is None: hit=(delta,pl)
    c[hit]+=1
print(len(bad1), sorted(c.items(), key=str))
