import json, numpy as np, sys
sys.path.insert(0, '/home/user/r20_work/headroom/scripts')
from common import *
S, W = browser(); cap, rtt, _ = traces()
C = cap[:, :110]
def feats(i):
    c = C[i]; r10 = np.convolve(c, np.ones(10) / 10, 'valid'); r4 = np.convolve(c, np.ones(4) / 4, 'valid')
    drop = max((r10[t - 10] / max(r10[t], 1e-9)) for t in range(10, len(r10)))      # mean of 10 s before / mean of 10 s after
    return dict(mean=c.mean(), med=np.median(c), cv=c.std() / c.mean(), min10=r10.min(), min4=r4.min(), start5=c[:5].mean(), drop=drop, rtt=rtt[i, :110].mean(),
                frac_below_1100=float((c < 1100).mean()), frac_below_6000=float((c < 6600).mean()))
F = {i: feats(i) for i in range(6000)}
OTH = ARMS[1:]
out = {}
def terms(m):  # per-segment-normalised Yin terms
    return dict(sw=m['switch_magnitude_kbps'] / 50, stall=60 * m['stall_duration_s'], start=60 * m['startup_time_s'])
for st in ('slow', 'normal'):
    ids = [i for i in range(6000) if W[i]['stratum'] == st and all(a in S[i]['arms'] and S[i]['arms'][a].get('vmaf_mean') is not None for a in ARMS)]
    o = {'n': len(ids)}
    for met, sign in (('yin_qoe_bitrate', 1), ('vmaf_mean', 1), ('stall_duration_s', -1), ('stall_count', -1), ('startup_time_s', -1), ('delivered_bitrate_kbps', 1), ('yin_qoe_vmaf', 1)):
        ml = np.array([S[i]['arms']['ml'][met] for i in ids]); ot = np.array([[S[i]['arms'][a][met] for a in OTH] for i in ids])
        best = ot.max(1) if sign > 0 else ot.min(1); gap = sign * (best - ml)           # >0: some other arm beats R19n
        which = ot.argmax(1) if sign > 0 else ot.argmin(1)
        d = {'ml_mean': ml.mean(), 'best_other_mean': best.mean(), 'oracle_pick_mean(max incl ml)': (np.maximum(ml, best) if sign > 0 else np.minimum(ml, best)).mean(),
             'share_beaten': float((gap > 1e-9).mean()), 'share_tied': float((np.abs(gap) <= 1e-9).mean()), 'mean_gap_when_beaten': float(gap[gap > 1e-9].mean()) if (gap > 1e-9).any() else 0,
             'median_gap_when_beaten': float(np.median(gap[gap > 1e-9])) if (gap > 1e-9).any() else 0, 'regret_mean_all': float(np.maximum(gap, 0).mean()),
             'p90_gap': float(np.percentile(gap, 90)), 'p99_gap': float(np.percentile(gap, 99)),
             'beaten_by': {a: float(((gap > 1e-9) & (which == k)).mean()) for k, a in enumerate(OTH)},
             'per_arm_share_beating_ml': {a: float((sign * (ot[:, k] - ml) > 1e-9).mean()) for k, a in enumerate(OTH)},
             'per_arm_mean_diff(ml-arm)': {a: float((ml - ot[:, k]).mean()) for k, a in enumerate(OTH)}}
        o[met] = d
    # materially beaten on QoE: gap > 100 kbps-units (slow) ; describe those windows
    ml = np.array([S[i]['arms']['ml']['yin_qoe_bitrate'] for i in ids]); ot = np.array([[S[i]['arms'][a]['yin_qoe_bitrate'] for a in OTH] for i in ids]); gap = ot.max(1) - ml; wh = ot.argmax(1)
    thr = 100 if st == 'slow' else 20
    lose = gap > thr
    o['qoe_material_loss'] = {'threshold': thr, 'share': float(lose.mean()), 'share_of_total_regret': float(np.maximum(gap, 0)[lose].sum() / np.maximum(gap, 0).sum())}
    # term decomposition of the gap vs the winning arm on lost windows
    dec = {'bitrate': [], 'sw': [], 'stall': [], 'start': []}
    for j, i in enumerate(ids):
        if not lose[j]: continue
        a = OTH[wh[j]]; tm, ta = terms(S[i]['arms']['ml']), terms(S[i]['arms'][a])
        dsw, dstall, dstart = tm['sw'] - ta['sw'], tm['stall'] - ta['stall'], tm['start'] - ta['start']
        dec['sw'].append(dsw); dec['stall'].append(dstall); dec['start'].append(dstart); dec['bitrate'].append(gap[j] - dsw - dstall - dstart)
    o['qoe_material_loss']['mean_gap'] = float(gap[lose].mean())
    o['qoe_material_loss']['gap_terms_mean (positive = costs R19n)'] = {k: float(np.mean(v)) for k, v in dec.items()}
    o['qoe_material_loss']['dominant_term_share'] = {k: float(np.mean([max(dec, key=lambda q: dec[q][n]) == k for n in range(len(dec['sw']))])) for k in dec}
    o['qoe_material_loss']['winner'] = {a: float((wh[lose] == k).mean()) for k, a in enumerate(OTH)}
    # features: lost vs not lost
    ft = {}
    for k in F[0]:
        x = np.array([F[i][k] for i in ids]); ft[k] = {'lost_median': float(np.median(x[lose])), 'rest_median': float(np.median(x[~lose])), 'lost_p25': float(np.percentile(x[lose], 25)), 'lost_p75': float(np.percentile(x[lose], 75))}
    o['qoe_material_loss']['trace_features'] = ft
    # regret by capacity bin and by variability
    regret = np.maximum(gap, 0); mc = np.array([F[i]['mean'] for i in ids]); cv = np.array([F[i]['cv'] for i in ids]); dr = np.array([F[i]['drop'] for i in ids]); m4 = np.array([F[i]['min4'] for i in ids])
    def table(x, edges, lab):
        t = []
        for lo, hi in zip(edges[:-1], edges[1:]):
            s = (x >= lo) & (x < hi)
            if s.sum() == 0: continue
            row = {'bin': f'{lab} [{lo},{hi})', 'n': int(s.sum()), 'share_windows': float(s.mean()), 'share_lost': float(lose[s].mean()), 'mean_regret': float(regret[s].mean()), 'share_of_regret': float(regret[s].sum() / regret.sum()),
                   'ml_minus_bestother_qoe': float(-gap[s].mean())}
            for met in ('yin_qoe_bitrate', 'vmaf_mean', 'stall_duration_s', 'stall_count', 'switch_count', 'delivered_bitrate_kbps'):
                for a in ARMS: row[f'{met}/{a}'] = float(np.mean([S[i]['arms'][a][met] for i, q in zip(ids, s) if q]))
            t.append(row)
        return t
    o['by_mean_capacity_kbps'] = table(mc, [0, 500, 1000, 2000, 3000, 4500, 6600, 10000, 20000, 1e9], 'meancap')
    o['by_cv'] = table(cv, [0, 0.1, 0.25, 0.5, 1.0, 99], 'cv')
    o['by_drop_ratio'] = table(dr, [0, 1.5, 3, 10, 1e12], 'drop10s')
    o['by_min4s_capacity'] = table(m4, [0, 150, 400, 1100, 3000, 6600, 1e9], 'min4s')
    out[st] = o
json.dump(out, open('/home/user/r20_work/headroom/out/s2_gaps.json', 'w'), indent=1)
json.dump({i: {k: float(v) for k, v in F[i].items()} for i in F}, open('/home/user/r20_work/headroom/out/trace_features.json', 'w'))
for st in out:
    o = out[st]; print('\n=====', st, o['n'])
    for met in ('yin_qoe_bitrate', 'vmaf_mean', 'yin_qoe_vmaf', 'delivered_bitrate_kbps', 'stall_duration_s', 'stall_count', 'startup_time_s'):
        d = o[met]; print(f"{met:24s} ml {d['ml_mean']:.4g} bestother {d['best_other_mean']:.4g} beaten {d['share_beaten']:.3f} tied {d['share_tied']:.3f} gap|beaten mean {d['mean_gap_when_beaten']:.4g} med {d['median_gap_when_beaten']:.4g} regret {d['regret_mean_all']:.4g} p99 {d['p99_gap']:.4g}")
        print('     beating share per arm', {a: round(v, 3) for a, v in d['per_arm_share_beating_ml'].items()})
    q = o['qoe_material_loss']; print({k: v for k, v in q.items() if k != 'trace_features'})
    for k, v in q['trace_features'].items(): print('   ', k, {a: round(b, 2) for a, b in v.items()})
    for tb in ('by_mean_capacity_kbps', 'by_cv', 'by_drop_ratio', 'by_min4s_capacity'):
        print(tb)
        for r in o[tb]:
            print(f"  {r['bin']:26s} n {r['n']:5d} lost {r['share_lost']:.3f} regret {r['mean_regret']:7.1f} shareReg {r['share_of_regret']:.3f} ml-best {r['ml_minus_bestother_qoe']:8.1f} | QoE " + ' '.join(f"{r['yin_qoe_bitrate/' + a]:.0f}" for a in ARMS) + ' | VMAF ' + ' '.join(f"{r['vmaf_mean/' + a]:.1f}" for a in ARMS) + ' | stall_s ' + ' '.join(f"{r['stall_duration_s/' + a]:.2f}" for a in ARMS) + ' | sw ' + ' '.join(f"{r['switch_count/' + a]:.1f}" for a in ARMS))
