import json, numpy as np, sys
sys.path.insert(0, '/home/user/r20_work/headroom/scripts')
from common import *
S, W = browser(); R = sim()
names = np.load('/home/user/desc_work/kit/pipeline/r19/draw/draw19_windows.npz')['names']
assert all(S[i]['name'] == str(names[i]) for i in range(6000)), 'window order mismatch'
out = {}
for src in ('browser', 'sim'):
    for st in ('slow', 'normal'):
        for half in ('all', 'A', 'B'):
            ids = [i for i in range(6000) if W[i]['stratum'] == st and (half == 'all' or (i % 2 == 0) == (half == 'A'))]
            if src == 'browser':
                cc = [i for i in ids if all(a in S[i]['arms'] and S[i]['arms'][a].get('vmaf_mean') is not None for a in ARMS)]
                get = lambda i, a: S[i]['arms'][a]
            else:
                cc = [i for i in ids if all(i in R[a] for a in ARMS)]
                get = lambda i, a: R[a][i]['m']
            o = {'n_complete': len(cc), 'n': len(ids)}
            for a in ARMS:
                o[a] = {m: float(np.mean([get(i, a)[m] for i in cc])) for m in MET}
                o[a]['any_stall_share'] = float(np.mean([get(i, a)['stall_count'] > 0 for i in cc]))
                o[a]['stall_over_2s_share'] = float(np.mean([get(i, a)['stall_duration_s'] > 2 for i in cc]))
                o[a]['startup_p99'] = float(np.percentile([get(i, a)['startup_time_s'] for i in cc], 99))
                o[a]['stall_s_p99'] = float(np.percentile([get(i, a)['stall_duration_s'] for i in cc], 99))
            out[f'{src}/{st}/{half}'] = o
json.dump(out, open('/home/user/r20_work/headroom/out/s1_means.json', 'w'), indent=1)
for k in out:
    if not k.endswith('all'): continue
    print('\n==', k, 'n_complete', out[k]['n_complete'], 'of', out[k]['n'])
    print(f"{'metric':26s}" + ''.join(f'{a[:12]:>13s}' for a in ARMS))
    for m in MET + ['any_stall_share', 'stall_over_2s_share', 'startup_p99', 'stall_s_p99']:
        print(f'{m:26s}' + ''.join(f'{out[k][a][m]:13.4g}' for a in ARMS))
