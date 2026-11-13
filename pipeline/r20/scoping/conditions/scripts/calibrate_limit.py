"""How capacity relates to 'not at the top rung' in the R19 simulator rows (6 Mbit/s top), to extrapolate to higher tops.
python3 -I calibrate_limit.py OUT_JSON"""
import json, glob, sys, numpy as np
z = np.load('/home/user/desc_work/kit/pipeline/r19/draw/draw19_windows.npz', allow_pickle=True)
W = json.load(open('/home/user/desc_work/work/windows.json')); strat = np.array([w['stratum'] for w in W])
cap = z['cap'][:, :110] / 1000.0   # sim rows score 50 segments (~100 s)
c = np.cumsum(np.concatenate([np.zeros((len(cap), 1)), cap], 1), 1); m4 = (c[:, 4:] - c[:, :-4]) / 4
p10 = np.quantile(m4, .10, 1); med = np.median(cap, 1)
res = {}
for key in ('r19n', 'dashjs_throughput', 'dashjs_bola'):
    below = np.full(len(W), np.nan)
    for f in glob.glob(f'/home/user/desc_work/sim/{key}.s*of4.jsonl'):
        for l in open(f):
            r = json.loads(l); fin = [x[-1][0] for x in r['st']['copies']]
            below[r['i']] = np.mean([x < 7 for x in fin[2:]])     # share of segments (after the first two) below the top rung
    ok = ~np.isnan(below) & (strat == 'normal')
    o = {'n': int(ok.sum()), 'sessions_any_below_top_pct': round(100 * float((below[ok] > 0).mean()), 1), 'sessions_ge10pct_below_top_pct': round(100 * float((below[ok] >= .10).mean()), 1),
         'mean_share_below_top_pct': round(100 * float(below[ok].mean()), 2), 'by_p10cap_over_top': {}}
    for lo, hi in ((0, 1), (1, 1.5), (1.5, 2), (2, 3), (3, 5), (5, 1e9)):
        s = ok & (p10 / 6.0 >= lo) & (p10 / 6.0 < hi)
        o['by_p10cap_over_top'][f'{lo}-{hi}'] = {'n': int(s.sum()), 'ge10pct_below_top_pct': round(100 * float((below[s] >= .10).mean()), 1) if s.sum() else None,
                                                 'mean_share_below_pct': round(100 * float(below[s].mean()), 1) if s.sum() else None}
    res[key] = o; print(key, json.dumps(o))
# extrapolation: share of normal windows with p10(4-s capacity) < c x top
ok = strat == 'normal'; cap160 = z['cap'][:, :160] / 1000.0
c = np.cumsum(np.concatenate([np.zeros((len(cap160), 1)), cap160], 1), 1); p10b = np.quantile((c[:, 4:] - c[:, :-4]) / 4, .10, 1)
res['normal_share_p10_below_c_x_top_pct'] = {str(t): {str(k): round(100 * float((p10b[ok] < k * t).mean()), 1) for k in (1, 1.5, 2, 3)} for t in (6, 8, 12, 16, 20, 25, 35)}
print(json.dumps(res['normal_share_p10_below_c_x_top_pct']))
json.dump(res, open(sys.argv[1], 'w'), indent=1)
