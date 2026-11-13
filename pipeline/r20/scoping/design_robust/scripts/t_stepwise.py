"""Browser (stepwise) form of the t20 rule on the real /progress sequences of the 8 restarted R19n requests + all requests longer than 12 s:
ctl.abandon.start(...) then check(k, got_kbit, ttfb) exactly as realdash14/decider14 does."""
import sys, pickle, json
sys.path.insert(0,'/home/user/r20_work/design_robust/tree/pipeline/r14/fcabr')
from fcabr.variants.named import build_named
R=pickle.load(open('/home/user/r20_work/design_robust/out/b1_reqs.pkl','rb'))
raw=json.load(open('/home/user/desc_work/work/ml_calls.json'))
ctl=build_named(0,sys.argv[1] if len(sys.argv)>1 else 'rb_t20'); m=ctl.media
n=0; fires=[]
for wid,s in R.items():
    for q in s['reqs']:
        if q['idx']<1 or not q['check'] or q['buf_s'] is None or q['rung']<1 or not q['prog']: continue
        n+=1
        cs=[c for c in raw[str(wid)]['ml_checks'] if c['index']==q['idx']]
        ctl.abandon.start(q['rung'], m.size_row(q['idx']), m.segment_s, q['buf_s'], True)
        for c in cs:
            if ctl.abandon.check(float(c['k']), float(c['got_kbit']), float(c['ttfb_s'] if c['ttfb_s'] is not None else c['elapsed_s'])):
                fires.append((wid,q['idx'],q['rung'],ctl.abandon.refetch,c['k'],round(q['dur_s'],1),q['restart'])); break
print('requests checked',n,'fires',len(fires))
for f in fires: print(f)
