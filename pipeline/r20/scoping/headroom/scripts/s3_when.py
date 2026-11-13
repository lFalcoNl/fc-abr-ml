import json, pickle, gzip, numpy as np, sys
sys.path.insert(0, '/home/user/r20_work/headroom/scripts')
from common import *
S, W = browser(); sizes, V, _ = media()
X = pickle.load(gzip.open('/home/user/r20_work/headroom/out/sessions.pkl.gz', 'rb'))
A = json.load(open('/home/user/paper-wt/paper_uk/figures/data/avg_timelines.json'))
out = {'avg_timelines_bins': {}, 'per_segment_index': {}}
T = np.array(A['t_s']); bins = [(0, 10), (10, 30), (30, 60), (60, 101)]
for st in ('slow', 'normal'):
    o = {}
    for a in ARMS:
        d = A['strata'][st][a]; cs = np.array(d['cum_stalls'])
        o[a] = {f'{lo}-{hi}s': {'bitrate_mbps': float(np.mean(np.array(d['bitrate'])[lo:hi])), 'buffer_s': float(np.mean(np.array(d['buffer'])[lo:hi])), 'stalled_share': float(np.mean(np.array(d['stalled'])[lo:hi])),
                               'new_stalls': float(cs[min(hi, 100)] - (cs[lo] if lo > 0 else 0))} for lo, hi in bins}
    out['avg_timelines_bins'][st] = o
    print('\n== avg timelines', st)
    for b in [f'{lo}-{hi}s' for lo, hi in bins]:
        print(' ', b, '| bitrate Mbps', ' '.join(f"{o[a][b]['bitrate_mbps']:.3f}" for a in ARMS), '| buffer', ' '.join(f"{o[a][b]['buffer_s']:.1f}" for a in ARMS), '| stalled share', ' '.join(f"{o[a][b]['stalled_share']:.4f}" for a in ARMS), '| new stalls', ' '.join(f"{o[a][b]['new_stalls']:.3f}" for a in ARMS))
# per segment index: final copy (last loaded) rung -> vmaf, bitrate ; stall seconds by wall-time bin ; check vs scores
chk = []
for st in ('slow', 'normal'):
    ids = [i for i in range(6000) if W[i]['stratum'] == st and all(a in X[i] and a in S[i]['arms'] and S[i]['arms'][a].get('vmaf_mean') is not None for a in ARMS)]
    vm = {a: np.full((len(ids), 50), np.nan) for a in ARMS}; br = {a: np.full((len(ids), 50), np.nan) for a in ARMS}; stall = {a: np.zeros((len(ids), 4)) for a in ARMS}; nst = {a: np.zeros((len(ids), 4)) for a in ARMS}
    first_top = {a: [] for a in ARMS}
    for j, i in enumerate(ids):
        for a in ARMS:
            x = X[i][a]; last = {}
            for (t, idx, rung, buf, treq, by) in x['segs']: last[idx] = rung
            for k in range(50):
                if k in last: vm[a][j, k] = V[last[k], k % V.shape[1]]; br[a][j, k] = LAD[last[k]]
            for (b, e) in x['stalls']:
                e = x['end'] if e is None else e
                for q, (lo, hi) in enumerate(bins):
                    stall[a][j, q] += max(0, min(e, hi if q < 3 else 1e9) - max(b, lo)); nst[a][j, q] += (lo <= b < (hi if q < 3 else 1e9))
            if a == 'ml': chk.append((np.nanmean(vm[a][j]), S[i]['arms'][a]['vmaf_mean'], stall[a][j].sum(), S[i]['arms'][a]['stall_duration_s']))
    o = {'n': len(ids)}
    segb = [(0, 1), (1, 2), (2, 5), (5, 15), (15, 30), (30, 50)]
    for a in ARMS:
        o[a] = {'vmaf_by_seg': {f'{lo}-{hi}': float(np.nanmean(vm[a][:, lo:hi])) for lo, hi in segb}, 'kbps_by_seg': {f'{lo}-{hi}': float(np.nanmean(br[a][:, lo:hi])) for lo, hi in segb},
                'stall_s_by_time': {f'{lo}-{hi}s': float(stall[a][:, q].mean()) for q, (lo, hi) in enumerate(bins)}, 'stalls_by_time': {f'{lo}-{hi}s': float(nst[a][:, q].mean()) for q, (lo, hi) in enumerate(bins)}}
    # contribution to mean-VMAF gap ml - arm by segment bin (sum over bin / 50)
    o['vmaf_gap_contrib (ml - arm, VMAF points of session mean)'] = {a: {f'{lo}-{hi}': float(np.nanmean(np.nansum(vm['ml'][:, lo:hi] - vm[a][:, lo:hi], axis=1) / 50)) for lo, hi in segb} for a in ARMS[1:]}
    out['per_segment_index'][st] = o
    print('\n== per segment index', st, len(ids))
    for lo, hi in segb:
        k = f'{lo}-{hi}'; print(f'  seg {k:6s} VMAF', ' '.join(f"{o[a]['vmaf_by_seg'][k]:.2f}" for a in ARMS), '| kbps', ' '.join(f"{o[a]['kbps_by_seg'][k]:.0f}" for a in ARMS), '| gap contrib ml-arm', ' '.join(f"{o['vmaf_gap_contrib (ml - arm, VMAF points of session mean)'][a][k]:+.3f}" for a in ARMS[1:]))
    for lo, hi in bins:
        k = f'{lo}-{hi}s'; print(f'  time {k:8s} stall_s', ' '.join(f"{o[a]['stall_s_by_time'][k]:.3f}" for a in ARMS), '| stalls', ' '.join(f"{o[a]['stalls_by_time'][k]:.3f}" for a in ARMS))
c = np.array(chk); print('check my vmaf vs score: mean abs diff', np.abs(c[:, 0] - c[:, 1]).mean(), 'stall_s mean abs diff', np.abs(c[:, 2] - c[:, 3]).mean(), 'means', c.mean(0))
out['check'] = {'vmaf_mean_abs_diff': float(np.abs(c[:, 0] - c[:, 1]).mean()), 'stall_mean_abs_diff': float(np.abs(c[:, 2] - c[:, 3]).mean())}
json.dump(out, open('/home/user/r20_work/headroom/out/s3_when.json', 'w'), indent=1)
