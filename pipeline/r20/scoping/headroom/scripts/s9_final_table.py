"""Joint table: R19n (sim, browser), other arms (sim), clairvoyant planner variants, short-forecast MPC; per stratum, half and capacity bin."""
import json, os, numpy as np, sys
sys.path.insert(0, '/home/user/r20_work/headroom/scripts')
from common import *
S, W = browser(); sizes, V, _ = media(); F = json.load(open('/home/user/r20_work/headroom/out/trace_features.json'))
R = sim(keep_st=True)
O_ = '/home/user/r20_work/headroom/out/'
rows = {json.loads(l)['i']: json.loads(l) for l in open(O_ + 'oracle_rows.jsonl')}
for f in ('oracle_rows_extra.jsonl', 'mpc_rows.jsonl', 'mpc_causal_rows.jsonl'):
    if os.path.exists(O_ + f):
        for l in open(O_ + f):
            r = json.loads(l)
            if r['i'] in rows: rows[r['i']].update(r)
KEYS = ['yin_qoe_bitrate', 'yin_qoe_vmaf', 'vmaf_mean', 'nominal_kbps', 'stall_s', 'stalls', 'switches']
def simm(a, i):
    r = R[a][i]; m = r['m']; seq = np.array([c[-1][0] for c in r['st']['copies']])
    return dict(yin_qoe_bitrate=m['yin_qoe_bitrate'], yin_qoe_vmaf=m['yin_qoe_vmaf'], vmaf_mean=m['vmaf_mean'], nominal_kbps=float(LAD[seq].mean()), stall_s=m['stall_duration_s'], stalls=m['stall_count'], switches=m['switch_count'])
VAR_MAIN = ['qoe_dash', 'qoe_free30', 'vmafqoe_dash', 'vmafmax_dash', 'H10_g0', 'H10_g300', 'H20_g100', 'H10_g300_mu9000', 'perfect10_vmaf_mu40', 'causal_bitrate_mu9000', 'causal_bitrate_mu3000', 'causal_vmaf_mu40']
VAR_EXTRA = ['qoe_dash', 'qoe_dash_freefirst', 'qoe_stallx10_dash', 'vmaf40_dash', 'vmafqoe_dash', 'H10_g300_mu9000', 'causal_bitrate_mu9000']
VAR = VAR_MAIN
out = {}
def block(ids, label, VAR=VAR_MAIN):
    ids = [i for i in ids if all(v in rows[i] for v in VAR)]
    if len(ids) < 8: return
    o = {'n': len(ids)}
    for a in ARMS: o['sim_' + ('r19n' if a == 'ml' else a)] = {k: float(np.mean([simm(a, i)[k] for i in ids])) for k in KEYS}
    for v in VAR: o[v] = {k: float(np.mean([rows[i][v][k] for i in ids])) for k in KEYS}
    o['const_best_qoe'] = {k: float(np.mean([max(rows[i]['const'], key=lambda c: c['yin_qoe_bitrate'])[k] for i in ids])) for k in KEYS}
    base = o['sim_r19n']
    for v in VAR + ['const_best_qoe']:
        o[v]['any_stall'] = float(np.mean([(rows[i][v]['stall_s'] if v != 'const_best_qoe' else max(rows[i]['const'], key=lambda c: c['yin_qoe_bitrate'])['stall_s']) > 0 for i in ids]))
        o[v]['qoe_gain_pct_vs_r19n_sim'] = 100 * (o[v]['yin_qoe_bitrate'] / base['yin_qoe_bitrate'] - 1)
    o['sim_r19n']['any_stall'] = float(np.mean([R['ml'][i]['m']['stall_duration_s'] > 0 for i in ids]))
    bi = [i for i in ids if 'ml' in S[i]['arms'] and S[i]['arms']['ml'].get('vmaf_mean') is not None]
    o['browser_r19n'] = {'yin_qoe_bitrate': float(np.mean([S[i]['arms']['ml']['yin_qoe_bitrate'] for i in bi])), 'vmaf_mean': float(np.mean([S[i]['arms']['ml']['vmaf_mean'] for i in bi])), 'stall_s': float(np.mean([S[i]['arms']['ml']['stall_duration_s'] for i in bi]))}
    d = np.array([rows[i]['qoe_dash']['yin_qoe_bitrate'] - R['ml'][i]['m']['yin_qoe_bitrate'] for i in ids])
    o['qoe_headroom_per_window(qoe_dash - r19n sim)'] = {'mean': float(d.mean()), 'p10': float(np.percentile(d, 10)), 'p50': float(np.median(d)), 'p90': float(np.percentile(d, 90)), 'share_below_50': float((d < 50).mean()), 'share_negative': float((d < -1).mean())}
    pv = 'qoe_stallx10_dash' if 'qoe_stallx10_dash' in VAR else 'qoe_dash'
    orr = np.array([[int(c) for c in rows[i][pv]['rungs']] for i in ids]); srr = np.array([[c[-1][0] for c in R['ml'][i]['st']['copies']] for i in ids])
    o['kbps_by_segment (planner qoe_stallx10, r19n sim)'] = {f'{lo}-{hi}': [float(LAD[orr[:, lo:hi]].mean()), float(LAD[srr[:, lo:hi]].mean())] for lo, hi in ((1, 5), (5, 15), (15, 30), (30, 40), (40, 50))}
    o['rung_hist planner qoe_stallx10'] = (np.bincount(orr[:, 1:].ravel(), minlength=8) / orr[:, 1:].size).round(3).tolist(); o['rung_hist r19n sim'] = (np.bincount(srr[:, 1:].ravel(), minlength=8) / srr[:, 1:].size).round(3).tolist()
    out[label] = o
    print(f'\n== {label} n={len(ids)}   (browser R19n: QoE {o["browser_r19n"]["yin_qoe_bitrate"]:.0f} VMAF {o["browser_r19n"]["vmaf_mean"]:.2f} stall {o["browser_r19n"]["stall_s"]:.2f})')
    print(f"{'':24s}" + ''.join(f'{k[:12]:>13s}' for k in KEYS) + '    any_stall   QoE gain %')
    for nm in ['sim_r19n'] + ['sim_' + a for a in ARMS[1:]] + VAR + ['const_best_qoe']:
        print(f'{nm:24s}' + ''.join(f'{o[nm][k]:13.4g}' for k in KEYS) + (f"{o[nm].get('any_stall', float('nan')):13.3f}" + (f"{o[nm]['qoe_gain_pct_vs_r19n_sim']:+12.1f}" if 'qoe_gain_pct_vs_r19n_sim' in o[nm] else '')))
    print('  headroom/window', {k: round(v, 2) for k, v in o['qoe_headroom_per_window(qoe_dash - r19n sim)'].items()})
    print('  kbps by segment (planner ' + pv + ', r19n)', {k: [round(x) for x in v] for k, v in o['kbps_by_segment (planner qoe_stallx10, r19n sim)'].items()})
    print('  rung hist planner ' + pv, o['rung_hist planner qoe_stallx10'], 'r19n', o['rung_hist r19n sim'])
for st in ('slow', 'normal'):
    ids = [i for i in rows if W[i]['stratum'] == st]
    block(ids, st + '/all'); block([i for i in ids if i % 2 == 0], st + '/A'); block([i for i in ids if i % 2 == 1], st + '/B')
    block(ids, st + '/all [extra subset]', VAR_EXTRA); block([i for i in ids if i % 2 == 0], st + '/A [extra subset]', VAR_EXTRA); block([i for i in ids if i % 2 == 1], st + '/B [extra subset]', VAR_EXTRA)
    for lo, hi in ((0, 3000), (3000, 6600), (6600, 20000), (20000, 1e9)):
        block([i for i in ids if lo <= F[str(i)]['mean'] < hi], f'{st}/meancap[{lo},{hi}) [extra subset]', VAR_EXTRA)
    for lo, hi in ((0, 1000), (1000, 3000), (3000, 6600), (6600, 20000), (20000, 1e9)):
        block([i for i in ids if lo <= F[str(i)]['mean'] < hi], f'{st}/meancap[{lo},{hi})')
    for lo, hi in ((0, 0.25), (0.25, 0.5), (0.5, 99)):
        block([i for i in ids if lo <= F[str(i)]['cv'] < hi], f'{st}/cv[{lo},{hi})')
if os.path.exists(O_ + 'oracle_fine.json'):
    fr = json.load(open(O_ + 'oracle_fine.json')); d = np.array([r['qoe_dash_fine']['yin_qoe_bitrate'] - rows[r['i']]['qoe_dash']['yin_qoe_bitrate'] for r in fr])
    out['grid_convergence (0.25 s grid minus 0.5 s grid, QoE of qoe_dash)'] = {'n': len(fr), 'mean': float(d.mean()), 'p10': float(np.percentile(d, 10)), 'p90': float(np.percentile(d, 90)), 'mean_abs': float(np.abs(d).mean())}; print(out['grid_convergence (0.25 s grid minus 0.5 s grid, QoE of qoe_dash)'])
json.dump(out, open(O_ + 's9_final_table.json', 'w'), indent=1)
