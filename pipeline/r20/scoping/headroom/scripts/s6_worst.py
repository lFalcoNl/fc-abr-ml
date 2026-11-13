import json, pickle, gzip, numpy as np, sys
sys.path.insert(0, '/home/user/r20_work/headroom/scripts')
from common import *
S, W = browser(); cap, rtt, _ = traces(); sizes, V, _ = media()
X = pickle.load(gzip.open('/home/user/r20_work/headroom/out/sessions.pkl.gz', 'rb'))
slim = json.load(open('/home/user/desc_work/work/slim.json'))['windows']
F = json.load(open('/home/user/r20_work/headroom/out/trace_features.json'))
ok = [i for i in range(6000) if all(a in X[i] and a in S[i]['arms'] and S[i]['arms'][a].get('vmaf_mean') is not None for a in ARMS)]
out = {}
# ---------- long stalls
st_ml = np.array([S[i]['arms']['ml']['stall_duration_s'] for i in ok]); n1 = max(1, int(round(0.01 * len(ok))))
worst = [ok[j] for j in np.argsort(-st_ml)[:n1]]
print('worst 1% by total stall time: n', n1, 'threshold', np.sort(st_ml)[-n1], 'strata', {s: sum(W[i]['stratum'] == s for i in worst) for s in ('slow', 'normal')})
print('share of all R19n stall seconds in these sessions:', st_ml[np.argsort(-st_ml)[:n1]].sum() / st_ml.sum())
rows = []
for i in worst:
    x = X[i]['ml']; t0 = slim[str(i)]['arms']['ml']['play_request']; segs = x['segs']
    stalls = [(b, (e if e is not None else x['end'])) for b, e in x['stalls']]; b0, e0 = max(stalls, key=lambda s: s[1] - s[0])     # longest stall
    # the request in flight when the longest stall began
    infl = None; before = [s for s in segs if s[0] <= b0]
    for s in segs:
        tr = (s[4] - t0) / 1000 if s[4] is not None else None
        if tr is not None and tr <= b0 + 0.3 and s[0] > b0: infl = (tr, s); break
    c = cap[i]; tb = int(b0)
    r = {'i': i, 'stratum': W[i]['stratum'], 'stall_total': S[i]['arms']['ml']['stall_duration_s'], 'n_stalls': len(stalls), 'longest': e0 - b0, 'onset_s': b0,
         'others_stall': {a: round(S[i]['arms'][a]['stall_duration_s'], 1) for a in ARMS[1:]}, 'mean_cap': F[str(i)]['mean'], 'min4': F[str(i)]['min4'],
         'cap_20s_before': float(c[max(tb - 20, 0):max(tb, 1)].mean()), 'cap_5s_before': float(c[max(tb - 5, 0):max(tb, 1)].mean()), 'cap_during': float(c[tb:int(e0) + 1].mean()), 'cap_10s_after_onset': float(c[tb:tb + 10].mean()),
         'last_rungs_before': [s[2] for s in before[-4:]], 'buffer_at_last_arrival': before[-1][3] if before else None}
    if infl:
        tr, s = infl; r.update(inflight_rung=s[2], inflight_kbit=s[5] * 8 / 1000, inflight_req_s=tr, inflight_dl_s=s[0] - tr, inflight_is_replacement=bool(any(q[1] == s[1] and q[0] < s[0] for q in segs)),
                               cap10_at_request=float(c[int(max(tr, 0)):int(max(tr, 0)) + 10].mean()), cap5_before_request=float(c[max(int(tr) - 5, 0):max(int(tr), 1)].mean()),
                               lowest_rung_would_take_s=float(sizes[0, s[1] % 76] * 8 / 1000 / max(c[int(max(tr, 0)):int(max(tr, 0)) + 10].mean(), 1)))
    rows.append(r)
out['stall_worst'] = rows
def med(k): 
    v = [r[k] for r in rows if r.get(k) is not None]; return float(np.median(v)) if v else None
summ = {k: med(k) for k in ('stall_total', 'n_stalls', 'longest', 'onset_s', 'mean_cap', 'min4', 'cap_20s_before', 'cap_5s_before', 'cap_during', 'buffer_at_last_arrival', 'inflight_rung', 'inflight_dl_s', 'cap10_at_request', 'cap5_before_request', 'lowest_rung_would_take_s')}
summ['others_stall_median'] = {a: float(np.median([r['others_stall'][a] for r in rows])) for a in ARMS[1:]}
summ['share_ml_worst_of_all_arms'] = float(np.mean([r['stall_total'] > max(r['others_stall'].values()) for r in rows]))
summ['share_ml_worse_than_both_dashjs'] = float(np.mean([r['stall_total'] > max(r['others_stall']['dashjs_throughput'], r['others_stall']['dashjs_bola']) for r in rows]))
summ['share_drop_ratio_ge_4 (cap 20 s before / cap during)'] = float(np.mean([r['cap_20s_before'] / max(r['cap_during'], 1) >= 4 for r in rows]))
summ['share_cap_during_below_145kbps (lowest rung impossible)'] = float(np.mean([r['cap_during'] < 145 for r in rows]))
summ['share_cap_during_below_400kbps'] = float(np.mean([r['cap_during'] < 400 for r in rows]))
summ['share_inflight_rung_ge_2'] = float(np.mean([r.get('inflight_rung', -1) >= 2 for r in rows]))
summ['share_inflight_rung_0'] = float(np.mean([r.get('inflight_rung', -1) == 0 for r in rows]))
summ['share_inflight_found'] = float(np.mean(['inflight_rung' in r for r in rows]))
summ['share_inflight_replacement'] = float(np.mean([r.get('inflight_is_replacement', False) for r in rows]))
summ['share_onset_first_10s'] = float(np.mean([r['onset_s'] < 10 for r in rows])); summ['share_onset_10_30s'] = float(np.mean([10 <= r['onset_s'] < 30 for r in rows]))
summ['share_buffer_below_4s_at_last_arrival'] = float(np.mean([(r['buffer_at_last_arrival'] or 0) < 4 for r in rows]))
out['stall_worst_summary'] = summ
print(json.dumps(summ, indent=1))
for r in rows[:25]:
    print(f"i {r['i']:5d} {r['stratum'][:4]} stall {r['stall_total']:5.1f} n {r['n_stalls']} longest {r['longest']:5.1f} @ {r['onset_s']:5.1f}s | others {r['others_stall']} | cap mean {r['mean_cap']:.0f} 20s-before {r['cap_20s_before']:.0f} 5s-before {r['cap_5s_before']:.0f} during {r['cap_during']:.0f} | last rungs {r['last_rungs_before']} buf {r['buffer_at_last_arrival']} | inflight rung {r.get('inflight_rung')} dl {r.get('inflight_dl_s', 0):.1f}s repl {r.get('inflight_is_replacement')}")
# ---------- all stalls of R19n in slow: class by what the in-flight request was
cls = {'n': 0, 'sec': 0.0, 'rung0_sec': 0.0, 'rung_ge1_sec': 0.0, 'repl_sec': 0.0, 'first10_sec': 0.0, 'lowcap_sec': 0.0}
for i in ok:
    if W[i]['stratum'] != 'slow': continue
    x = X[i]['ml']; t0 = slim[str(i)]['arms']['ml']['play_request']; segs = x['segs']
    for b, e in x['stalls']:
        e = x['end'] if e is None else e; d = e - b; cls['n'] += 1; cls['sec'] += d; cls['first10_sec'] += d * (b < 10)
        cls['lowcap_sec'] += d * (cap[i][int(b):int(e) + 1].mean() < 300)
        for s in segs:
            tr = (s[4] - t0) / 1000 if s[4] is not None else None
            if tr is not None and tr <= b + 0.3 and s[0] > b:
                if s[2] == 0: cls['rung0_sec'] += d
                else: cls['rung_ge1_sec'] += d
                if any(q[1] == s[1] and q[0] < s[0] for q in segs): cls['repl_sec'] += d
                break
out['slow_all_stalls_ml'] = {k: (v / cls['sec'] if k.endswith('_sec') else v) for k, v in cls.items()} | {'total_sec': cls['sec']}
print('all R19n stalls, slow:', out['slow_all_stalls_ml'])
# ---------- long start-up
su = np.array([S[i]['arms']['ml']['startup_time_s'] for i in ok]); worst = [ok[j] for j in np.argsort(-su)[:n1]]
rows = []
for i in worst:
    r = {'i': i, 'stratum': W[i]['stratum'], 'startup': {a: round(S[i]['arms'][a]['startup_time_s'], 2) for a in ARMS}, 'cap_first5': float(cap[i][:5].mean()), 'cap_first2': float(cap[i][:2].mean()), 'rtt_first5': float(rtt[i][:5].mean())}
    for a in ('ml', 'dashjs_throughput'):
        t0 = slim[str(i)]['arms'][a]['play_request']; s0 = [s for s in X[i][a]['segs'] if s[1] == 0][0]
        r[a] = {'seg0_req_s': (s0[4] - t0) / 1000 if s0[4] is not None else None, 'seg0_loaded_s': s0[0], 'seg0_rung': s0[2], 'ff_s': X[i][a]['ff'], 'seg0_bytes': s0[5]}
    rows.append(r)
out['startup_worst'] = rows
d = lambda a, k: float(np.median([r[a][k] for r in rows if r[a][k] is not None]))
ss = {'n': n1, 'threshold_s': float(np.sort(su)[-n1]), 'strata': {s: sum(r['stratum'] == s for r in rows) for s in ('slow', 'normal')}, 'cap_first5_median': float(np.median([r['cap_first5'] for r in rows])), 'rtt_first5_median': float(np.median([r['rtt_first5'] for r in rows])),
      'startup_median': {a: float(np.median([r['startup'][a] for r in rows])) for a in ARMS}, 'ml_minus_thr_median': float(np.median([r['startup']['ml'] - r['startup']['dashjs_throughput'] for r in rows])),
      'ml': {k: d('ml', k) for k in ('seg0_req_s', 'seg0_loaded_s', 'ff_s', 'seg0_rung')}, 'dashjs_throughput': {k: d('dashjs_throughput', k) for k in ('seg0_req_s', 'seg0_loaded_s', 'ff_s', 'seg0_rung')}}
# startup p99 per arm and paired tail
for a in ARMS: ss[f'p99_{a}'] = float(np.percentile([S[i]['arms'][a]['startup_time_s'] for i in ok], 99))
# whole population: components of startup difference ml - throughput
comp = []
for i in ok:
    v = {}
    for a in ('ml', 'dashjs_throughput'):
        t0 = slim[str(i)]['arms'][a]['play_request']; s0 = [s for s in X[i][a]['segs'] if s[1] == 0][0]
        v[a] = ((s0[4] - t0) / 1000 if s0[4] is not None else np.nan, s0[0] - ((s0[4] - t0) / 1000 if s0[4] is not None else np.nan), X[i][a]['ff'] - s0[0], s0[5])
    comp.append([v['ml'][k] - v['dashjs_throughput'][k] for k in range(4)] + [W[i]['stratum'] == 'slow'])
c = np.array(comp, float)
for s, nm in ((1, 'slow'), (0, 'normal')):
    m = c[:, 4] == s; ss[f'all_{nm}_ml_minus_thr: request_delay / seg0_download / loaded_to_first_frame / seg0_bytes'] = [float(np.nanmean(c[m, k])) for k in range(4)]
out['startup_worst_summary'] = ss; print(json.dumps(ss, indent=1))
for r in rows[:12]: print(r)
json.dump(out, open('/home/user/r20_work/headroom/out/s6_worst.json', 'w'), indent=1, default=float)
