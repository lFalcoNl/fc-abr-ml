import json,gzip,zlib
out={}
for s in range(19):
    try:
        with gzip.open(f'rows/r{s}.logs.jsonl.gz','rt') as f:
            for l in f:
                d=json.loads(l); lg=d['logs'].get('pensieve')
                if not lg: continue
                ev=[e for e in lg.get('events',[]) if e.get('type') in ('segment_loaded','waiting','playing','first_frame','play_request')]
                out[f"{d['i']}_{d['rep']}"]=ev
    except Exception as e: print('slice',s,'err',e)
json.dump(out,open('pens_events.json','w')); print(len(out))
