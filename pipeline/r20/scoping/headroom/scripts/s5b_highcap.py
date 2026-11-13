import json, pickle, gzip, numpy as np, sys
sys.path.insert(0, '/home/user/r20_work/headroom/scripts')
from common import *
S, W = browser(); cap, rtt, _ = traces()
X = pickle.load(gzip.open('/home/user/r20_work/headroom/out/sessions.pkl.gz', 'rb'))
slim = json.load(open('/home/user/desc_work/work/slim.json'))['windows']
capx = np.concatenate([cap, cap], axis=1); cum = np.concatenate([np.zeros((6000, 1)), np.cumsum(capx, 1)], 1)
def capmean(i, t, h=10.0):
    t = max(t, 0.0); a = np.interp([t, t + h], np.arange(cum.shape[1]), cum[i]); return (a[1] - a[0]) / h
out = {}
for st in ('slow', 'normal'):
    R = {a: [] for a in ARMS}
    for i in range(6000):
        if W[i]['stratum'] != st or not all(a in X[i] and a in S[i]['arms'] and S[i]['arms'][a].get('vmaf_mean') is not None for a in ARMS): continue
        for a in ARMS:
            t0 = slim[str(i)]['arms'][a]['play_request']; seen = set(); pb = np.nan
            for (t, idx, rung, buf, treq, by) in X[i][a]['segs']:
                if idx not in seen and idx < 50 and idx >= 1 and treq is not None:
                    tr = (treq - t0) / 1000
                    R[a].append((idx, rung, capmean(i, tr), capmean(i, max(tr - 10, 0), max(min(10, tr), 0.01)), pb, cap[i][int(max(tr, 0)):int(max(tr, 0)) + 10].min() if tr < 230 else np.nan))
                seen.add(idx); pb = buf if buf is not None else np.nan
    o = {}
    print('\n==', st, ' share of decisions at the top rung / mean rung, by capacity of the NEXT 10 s (k>=6)')
    for lo, hi in ((0, 1500), (1500, 3000), (3000, 4500), (4500, 6000), (6000, 9000), (9000, 15000), (15000, 30000), (30000, 1e9)):
        row = {}
        for a in ARMS:
            r = np.array(R[a], float); s = (r[:, 0] >= 6) & (r[:, 2] >= lo) & (r[:, 2] < hi)
            if s.sum() < 30: continue
            row[a] = {'n': int(s.sum()), 'top_share': float((r[s, 1] == 7).mean()), 'mean_rung': float(r[s, 1].mean()), 'mean_kbps': float(LAD[r[s, 1].astype(int)].mean()), 'share_decisions': float(s.sum() / (r[:, 0] >= 6).sum()),
                      'past10_over_next10_p50': float(np.median(r[s, 3] / r[s, 2])), 'buffer_p50': float(np.nanmedian(r[s, 4]))}
        o[f'[{lo},{hi})'] = row
        if row: print(f'  cap10 [{lo},{hi}) share {row["ml"]["share_decisions"]:.3f} | top share ' + ' '.join(f"{row[a]['top_share']:.3f}" for a in row) + ' | mean kbps ' + ' '.join(f"{row[a]['mean_kbps']:.0f}" for a in row) + ' | buffer p50 ' + ' '.join(f"{row[a]['buffer_p50']:.1f}" for a in row))
    # ML in high-capacity moments: what distinguishes below-top decisions
    r = np.array(R['ml'], float); s = (r[:, 0] >= 6) & (r[:, 2] >= 9000)
    for nm, m in (('top', s & (r[:, 1] == 7)), ('below_top', s & (r[:, 1] < 7))):
        o['ml_highcap_' + nm] = {'n': int(m.sum()), 'past10_p50': float(np.median(r[m, 3])), 'past10_p10': float(np.percentile(r[m, 3], 10)), 'next10_p50': float(np.median(r[m, 2])), 'min_next10_p50': float(np.nanmedian(r[m, 5])), 'buffer_p50': float(np.nanmedian(r[m, 4])),
                                 'share_past10_below_9000': float((r[m, 3] < 9000).mean()), 'share_min_next10_below_6000': float((r[m, 5] < 6000).mean())}
        print('   ML cap10>=9000', nm, o['ml_highcap_' + nm])
    out[st] = o
json.dump(out, open('/home/user/r20_work/headroom/out/s5b_highcap.json', 'w'), indent=1)
