"""Extract, from the R19 browser ML call logs, every first request of a new segment by R19n with its per-second progress (ml_checks).
-> out/b1_reqs.pkl : {window id: {"stratum", "reqs": [ {idx, rung, size_kbit, dur_s, buf_s, t_start_s, prog:[(k, got_kbit, late)], rtt_s, restart} ]}}"""
import json, pickle, statistics
W='/home/user/desc_work/work'
d=json.load(open(f'{W}/ml_calls.json')); win=json.load(open(f'{W}/windows.json'))
out={}
for wid,s in d.items():
    w=win[wid] if isinstance(win,dict) else win[int(wid)]
    first={}
    for r in s['requests']:
        if r['index'] not in first: first[r['index']]=r
    dec={x['k']:x for x in s['decisions']}
    chk={}
    for c in s['ml_checks']: chk.setdefault(c['index'],[]).append(c)
    ttf=[(r['first_byte']-r['start'])/1000 for r in s['requests'] if r.get('first_byte')]
    rtt=statistics.median(ttf) if ttf else 0.1
    t0=s['requests'][0]['start']
    reqs=[]
    for idx in sorted(first):
        r=first[idx]
        if not r.get('end'): continue
        cs=chk.get(idx,[])
        prog=[(c['k'],c['got_kbit'],c['late']) for c in cs]
        restart=any(prog[i+1][1]<prog[i][1]-1 for i in range(len(prog)-1))
        b=dec.get(idx,{}).get('buffer_s')
        dur=(r['end']-r['start'])/1000
        if cs and r.get('t_end') is not None:   # a retried request logs only its last attempt: true start = first check time - elapsed
            dur=max(dur,(r['t_end']-(cs[0]['t']-cs[0]['elapsed_s']*1000))/1000)
        reqs.append(dict(idx=idx,rung=r['rung'],size_kbit=r['bytes']*8/1000,dur_s=dur,dur_last=(r['end']-r['start'])/1000,buf_s=b,buf_end=r.get('buffer_s'),
                         t_start_s=(r['start']-t0)/1000,prog=prog,rtt_s=rtt,restart=restart,check=dec.get(idx,{}).get('check')))
    out[int(wid)]=dict(stratum=w.get('stratum'),reqs=reqs)
pickle.dump(out,open('/home/user/r20_work/design_robust/out/b1_reqs.pkl','wb'))
print(len(out))
