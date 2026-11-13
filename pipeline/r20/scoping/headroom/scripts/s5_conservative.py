import json, pickle, gzip, numpy as np, sys
sys.path.insert(0, '/home/user/r20_work/headroom/scripts')
from common import *
S, W = browser(); cap, rtt, _ = traces(); sizes, V, _ = media()
X = pickle.load(gzip.open('/home/user/r20_work/headroom/out/sessions.pkl.gz', 'rb'))
slim = json.load(open('/home/user/desc_work/work/slim.json'))['windows']
capx = np.concatenate([cap, cap], axis=1); cum = np.concatenate([np.zeros((6000, 1)), np.cumsum(capx, 1)], 1)
def capmean(i, t, h=10.0):
    t = max(t, 0.0); a = np.interp([t, t + h], np.arange(cum.shape[1]), cum[i]); return (a[1] - a[0]) / h
rows = {st: {a: [] for a in ARMS} for st in ('slow', 'normal')}   # (i, k, t_req, rung, cap10, buffer_before, cap_prev5)
sess = {st: {a: [] for a in ARMS} for st in ('slow', 'normal')}
for i in range(6000):
    st = W[i]['stratum']
    if not all(a in X[i] and a in S[i]['arms'] and S[i]['arms'][a].get('vmaf_mean') is not None for a in ARMS): continue
    for a in ARMS:
        x = X[i][a]; t0 = slim[str(i)]['arms'][a]['play_request']; seen = set(); prevbuf = None; byt = 0.0
        for (t, idx, rung, buf, treq, by) in x['segs']:
            byt += by or 0
            if idx not in seen and idx < 50:
                seen.add(idx); tr = (treq - t0) / 1000 if treq is not None else np.nan
                if idx >= 1 and np.isfinite(tr):
                    rows[st][a].append((i, idx, tr, rung, capmean(i, tr), prevbuf if prevbuf is not None else np.nan, capmean(i, max(tr - 5, 0), min(5, max(tr, 0.01)))))
            prevbuf = buf
        tend = x['segs'][-1][0]
        sess[st][a].append((i, byt * 8 / 1000 / max(capmean(i, 0, tend) * tend, 1), S[i]['arms'][a]['delivered_bitrate_kbps'] / capmean(i, 0, 100)))
out = {}
for st in ('slow', 'normal'):
    o = {}
    for a in ARMS:
        r = np.array(rows[st][a], float); k = r[:, 1]; rung = r[:, 3].astype(int); c10 = r[:, 4]; buf = r[:, 5]; ratio = LAD[rung] / np.maximum(c10, 1)
        con = (c10 < 9000) & (k >= 3)                                  # link-constrained decisions (top rung would need > 2/3 of the next-10-s capacity)
        d = {'n_decisions': int(len(r)), 'share_constrained': float(con.mean())}
        def q(x): return {'p10': float(np.nanpercentile(x, 10)), 'p25': float(np.nanpercentile(x, 25)), 'p50': float(np.nanpercentile(x, 50)), 'p75': float(np.nanpercentile(x, 75)), 'p90': float(np.nanpercentile(x, 90)), 'mean': float(np.nanmean(x))}
        d['ratio_constrained'] = q(ratio[con]); d['ratio_constrained']['share_over_1'] = float((ratio[con] > 1).mean()); d['ratio_constrained']['share_under_0.5'] = float((ratio[con] < 0.5).mean())
        # could a higher rung have fitted?  highest rung with nominal bitrate <= 0.8 * cap10 vs the chosen one
        fit = np.searchsorted(LAD, 0.8 * c10, side='right') - 1; fit = np.clip(fit, 0, 7)
        d['rungs_below_0.8cap_fit_mean (constrained)'] = float((fit[con] - rung[con]).mean()); d['share_2plus_rungs_below_fit'] = float((fit[con] - rung[con] >= 2).mean()); d['share_above_fit'] = float((rung[con] > fit[con]).mean())
        for lo, hi in ((0, 4), (4, 8), (8, 12), (12, 99)):
            s = con & (buf >= lo) & (buf < hi)
            d[f'buffer[{lo},{hi})'] = {'share': float(s.sum() / max(con.sum(), 1)), 'ratio_p50': float(np.median(ratio[s])) if s.any() else None, 'below_fit_mean': float((fit[s] - rung[s]).mean()) if s.any() else None, 'share_over_1': float((ratio[s] > 1).mean()) if s.any() else None}
        d['buffer_before_request_all'] = q(buf[k >= 3]); d['buffer_share_below_4s'] = float((buf[k >= 3] < 4).mean()); d['buffer_share_below_2s'] = float((buf[k >= 3] < 2).mean())
        unc = (c10 >= 9000) & (k >= 3); d['unconstrained_share_top_rung'] = float((rung[unc] == 7).mean()) if unc.any() else None; d['unconstrained_n'] = int(unc.sum())
        for kk_ in (1, 2, 3, 4, 5):
            s = (k == kk_) & (c10 >= 9000); d[f'unconstrained_top_share_k{kk_}'] = float((rung[s] == 7).mean()) if s.any() else None
        se = np.array(sess[st][a]); d['session_bytes_over_capacity_p50'] = float(np.median(se[:, 1])); d['session_bitrate_over_meancap_p50'] = float(np.median(se[:, 2]))
        o[a] = d
    out[st] = o
    print('\n==', st)
    for a in ARMS:
        d = o[a]; rc = d['ratio_constrained']
        print(f"{a:18s} constrained {d['share_constrained']:.3f} ratio p10/p25/p50/p75/p90 {rc['p10']:.2f} {rc['p25']:.2f} {rc['p50']:.2f} {rc['p75']:.2f} {rc['p90']:.2f} >1: {rc['share_over_1']:.3f} <0.5: {rc['share_under_0.5']:.3f} | rungs below fit {d['rungs_below_0.8cap_fit_mean (constrained)']:+.2f} 2+below {d['share_2plus_rungs_below_fit']:.3f} above {d['share_above_fit']:.3f} | buf p10/p50/p90 {d['buffer_before_request_all']['p10']:.1f} {d['buffer_before_request_all']['p50']:.1f} {d['buffer_before_request_all']['p90']:.1f} <4s {d['buffer_share_below_4s']:.3f} <2s {d['buffer_share_below_2s']:.3f} | unconstr top {d['unconstrained_share_top_rung']:.3f} k1..5 " + ' '.join(f"{d[f'unconstrained_top_share_k{q_}']:.2f}" for q_ in (1, 2, 3, 4, 5)) + f" | bytes/cap p50 {d['session_bytes_over_capacity_p50']:.3f}")
        print('      by buffer:', {b: (round(d[b]['share'], 3), None if d[b]['ratio_p50'] is None else round(d[b]['ratio_p50'], 2), None if d[b]['below_fit_mean'] is None else round(d[b]['below_fit_mean'], 2), None if d[b]['share_over_1'] is None else round(d[b]['share_over_1'], 3)) for b in ('buffer[0,4)', 'buffer[4,8)', 'buffer[8,12)', 'buffer[12,99)')})
json.dump(out, open('/home/user/r20_work/headroom/out/s5_conservative.json', 'w'), indent=1)
