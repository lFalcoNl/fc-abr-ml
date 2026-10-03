#!/usr/bin/env python3
"""Route coverage of each GPS scenario by OTHER recordings (own recording and the other nine
scenarios excluded), on a ~55 m grid. Says where a location map could give foresight."""
import json, glob, os, zipfile, math, sys
sys.path.insert(0,'.'); sys.path.insert(0,'src')
import scripts_gps_scenarios as g
R=g.ROOT
def cell(la,lo): return (round(la/0.0005), round(lo/0.0009))   # ~55 m x ~50-60 m
recs={}
for f in glob.glob(str(R/'norway_hsdpa_full/*/*.log')):
    mode=os.path.basename(os.path.dirname(f)).split('.')[0]
    recs[f"norway_3g/{mode}/{os.path.basename(f)[:-4]}"]=g._hsdpa_like(open(f).read())
with zipfile.ZipFile(R/'mobile_4g_lte/logs_all.zip') as z:
    for n in z.namelist():
        if n.endswith('.log'): recs['belgium_4g/'+n[:-4]]=g._hsdpa_like(z.read(n).decode())
with zipfile.ZipFile(R/'ireland_5g/5G-production-dataset.zip') as z:
    for f in z.namelist():
        if '/Download/' in f and f.endswith('.csv') and '__MACOSX' not in f:
            pts=[p for piece in g._ireland(z.read(f).decode()) for p in piece]
            recs['ireland_5g/'+f.split('/')[-1][:-4]]=pts
sc=json.load(open('evidence/gps_scenarios/scenarios.json'))['scenarios']
excl={s['recording'].split('_p')[0] if s['network']=='5G Ireland' else s['recording'] for s in sc}
for s in sc:
    own=s['recording'].split('_p')[0] if s['network']=='5G Ireland' else s['recording']
    cells={}
    for r,ser in recs.items():
        if r in excl: continue
        for x in ser:
            if abs(x[1])>1e-6: cells.setdefault(cell(x[1],x[2]),set()).add(r)
    # scenario window points
    if s['network']=='5G Ireland':
        with zipfile.ZipFile(R/'ireland_5g/5G-production-dataset.zip') as z:
            f=[n for n in z.namelist() if n.endswith(own.split('/')[1]+'.csv') and '__MACOSX' not in n][0]
            ser=g._ireland(z.read(f).decode())[int(s['recording'].split('_p')[1])]
    else: ser=recs[own]
    w=ser[s['start_s']:s['start_s']+240]
    hits=[len(cells.get(cell(x[1],x[2]),())) for x in w]
    cov=100*sum(h>0 for h in hits)/len(hits); trips=sorted(hits)[len(hits)//2]
    print(f"L{s['level']:2d} {s['network']:10s} {s['mode']:8s} path covered by other recordings: {cov:5.1f}%  median other trips per point: {trips}")
