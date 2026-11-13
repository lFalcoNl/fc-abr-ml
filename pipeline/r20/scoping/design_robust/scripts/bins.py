"""python3 bins.py RUNFILE : paired differences vs committed R19n simulator rows by mean-capacity bin of the window (slow stratum)."""
import json,glob,sys
import numpy as np
tf=json.load(open('/home/user/r20_work/headroom/out/trace_features.json'))
ref={}
for f in glob.glob('/home/user/desc_work/sim/r19n.s*of4.jsonl'):
    for l in open(f):
        r=json.loads(l); ref[r['i']]=r
rows=[json.loads(l) for l in open(sys.argv[1])]
def cap(i):
    x=tf[str(i)] if isinstance(tf,dict) else tf[i]
    return x.get('mean_kbps',x.get('mean'))
B=[(0,500),(500,1000),(1000,3000),(3000,6600),(6600,1e9)]
for lo,hi in B:
    rs=[r for r in rows if r['stratum']=='slow' and lo<=cap(r['i'])<hi]
    if not rs: continue
    g=lambda k:(np.mean([ref[r['i']]['m'][k] for r in rs]),np.mean([r['m'][k]-ref[r['i']]['m'][k] for r in rs]))
    s=f'{lo}-{hi} n={len(rs)}'
    for n,k in (('qoe','yin_qoe_bitrate'),('vmaf','vmaf_mean'),('stl_s','stall_duration_s'),('stl_n','stall_count'),('worst','worst_stall_s')):
        a,b=g(k); s+=f' | {n} {a:.4g}{b:+.3g}'
    any0=np.mean([ref[r['i']]['m']['stall_count']>0 for r in rs]); any1=np.mean([r['m']['stall_count']>0 for r in rs]); s+=f' | any {any0:.3f}->{any1:.3f} | abandons {sum(r["st"]["abandons"] for r in rs)}'
    print(s)
