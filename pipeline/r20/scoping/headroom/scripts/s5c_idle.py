"""Idle time: wall time between a segment arrival and the next request (> 0.25 s), split by whether the last loaded rung was the top rung; browser logs."""
import json, pickle, gzip, numpy as np, sys
sys.path.insert(0, '/home/user/r20_work/headroom/scripts')
from common import *
S, W = browser(); cap, rtt, _ = traces()
X = pickle.load(gzip.open('/home/user/r20_work/headroom/out/sessions.pkl.gz', 'rb'))
slim = json.load(open('/home/user/desc_work/work/slim.json'))['windows']
F = json.load(open('/home/user/r20_work/headroom/out/trace_features.json'))
out = {}
for st in ('slow', 'normal'):
    acc = {a: [] for a in ARMS}
    for i in range(6000):
        if W[i]['stratum'] != st or not all(a in X[i] and a in S[i]['arms'] and S[i]['arms'][a].get('vmaf_mean') is not None for a in ARMS): continue
        for a in ARMS:
            t0 = slim[str(i)]['arms'][a]['play_request']; segs = X[i][a]['segs']; idle_low = idle_top = 0.0; lost_kbit = 0.0
            for (p, n) in zip(segs[:-1], segs[1:]):
                if n[4] is None: continue
                g = (n[4] - t0) / 1000 - p[0]
                if g > 0.25:
                    if p[2] == 7: idle_top += g
                    else:
                        idle_low += g; ts = int(max(p[0], 0)); lost_kbit += cap[i][ts:ts + max(int(round(g)), 1)].mean() * g
            acc[a].append((idle_low, idle_top, lost_kbit, F[str(i)]['mean'], segs[-1][0]))
    o = {}
    print('\n==', st)
    for a in ARMS:
        r = np.array(acc[a]); o[a] = {'idle_below_top_s_mean': float(r[:, 0].mean()), 'idle_at_top_s_mean': float(r[:, 1].mean()), 'share_sessions_idle_below_top_over_10s': float((r[:, 0] > 10).mean()),
                                      'unused_capacity_while_idle_below_top_as_kbps_of_session': float((r[:, 2] / 100).mean())}
        for lo, hi in ((0, 3000), (3000, 6600), (6600, 20000), (20000, 1e9)):
            s = (r[:, 3] >= lo) & (r[:, 3] < hi)
            if s.sum() > 20: o[a][f'idle_below_top_s_mean meancap[{lo},{hi})'] = float(r[s, 0].mean())
        print(a, {k: round(v, 2) for k, v in o[a].items()})
    out[st] = o
json.dump(out, open('/home/user/r20_work/headroom/out/s5c_idle.json', 'w'), indent=1)
