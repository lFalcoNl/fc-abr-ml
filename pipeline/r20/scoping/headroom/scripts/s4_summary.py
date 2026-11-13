import json, numpy as np, sys
sys.path.insert(0, '/home/user/r20_work/headroom/scripts')
from common import *
S, W = browser(); sizes, V, _ = media(); F = json.load(open('/home/user/r20_work/headroom/out/trace_features.json'))
R = sim(keep_st=True); Rm = R['ml']
rows = [json.loads(l) for l in open('/home/user/r20_work/headroom/out/oracle_rows.jsonl')]
OBJ = ['qoe_dash', 'qoe_free30', 'vmafqoe_dash', 'vmafmax_dash']
def simrow(i):
    r = Rm[i]; m = r['m']; seq = np.array([c[-1][0] for c in r['st']['copies']])
    vm = V[seq, np.arange(50) % 76]
    return dict(yin_qoe_bitrate=m['yin_qoe_bitrate'], yin_qoe_vmaf=m['yin_qoe_vmaf'], vmaf_mean=m['vmaf_mean'], nominal_kbps=float(LAD[seq].mean()), stall_s=m['stall_duration_s'], stalls=m['stall_count'], startup_s=m['startup_time_s'],
                switches=m['switch_count'], bytes=m['total_bytes'], seq=seq, vm=vm)
def constbest(r, key):
    return max(r['const'], key=lambda c: c[key])
out = {}
KEYS = ['yin_qoe_bitrate', 'yin_qoe_vmaf', 'vmaf_mean', 'nominal_kbps', 'stall_s', 'stalls', 'switches', 'bytes']
def block(sel, label):
    if len(sel) < 5: return
    o = {'n': len(sel)}
    sr = [simrow(r['i']) for r in sel]
    o['r19n_sim'] = {k: float(np.mean([s[k] for s in sr])) for k in KEYS}; o['r19n_sim']['any_stall'] = float(np.mean([s['stall_s'] > 0 for s in sr]))
    br = [S[r['i']]['arms'].get('ml') for r in sel]; br = [b for b in br if b and b.get('vmaf_mean') is not None]
    o['r19n_browser'] = {'yin_qoe_bitrate': float(np.mean([b['yin_qoe_bitrate'] for b in br])), 'yin_qoe_vmaf': float(np.mean([b['yin_qoe_vmaf'] for b in br])), 'vmaf_mean': float(np.mean([b['vmaf_mean'] for b in br])), 'stall_s': float(np.mean([b['stall_duration_s'] for b in br])), 'stalls': float(np.mean([b['stall_count'] for b in br])), 'switches': float(np.mean([b['switch_count'] for b in br]))}
    for a in ARMS[1:]:
        o['sim_' + a] = {k2: float(np.mean([R[a][r['i']]['m'][k1] for r in sel])) for k1, k2 in (('yin_qoe_bitrate', 'yin_qoe_bitrate'), ('yin_qoe_vmaf', 'yin_qoe_vmaf'), ('vmaf_mean', 'vmaf_mean'), ('stall_duration_s', 'stall_s'), ('stall_count', 'stalls'), ('switch_count', 'switches'))}
    for ob in OBJ:
        o[ob] = {k: float(np.mean([r[ob][k] for r in sel])) for k in KEYS}; o[ob]['any_stall'] = float(np.mean([r[ob]['stall_s'] > 0 for r in sel]))
    o['const_best_qoe'] = {k: float(np.mean([constbest(r, 'yin_qoe_bitrate')[k] for r in sel])) for k in KEYS}
    o['const_best_vmafqoe'] = {k: float(np.mean([constbest(r, 'yin_qoe_vmaf')[k] for r in sel])) for k in KEYS}
    # headroom distribution per window (qoe_dash - r19n_sim) and how often R19n(sim) is within 2% / 100 units
    d = np.array([r['qoe_dash']['yin_qoe_bitrate'] - s['yin_qoe_bitrate'] for r, s in zip(sel, sr)])
    o['qoe_headroom_per_window'] = {'mean': float(d.mean()), 'p10': float(np.percentile(d, 10)), 'p50': float(np.median(d)), 'p90': float(np.percentile(d, 90)), 'share_negative(model/DP approximations)': float((d < -1).mean()), 'share_below_50': float((d < 50).mean())}
    dv = np.array([r['vmafqoe_dash']['vmaf_mean'] - s['vmaf_mean'] for r, s in zip(sel, sr)]); o['vmaf_headroom_per_window(vmafqoe_dash)'] = {'mean': float(dv.mean()), 'p50': float(np.median(dv)), 'p90': float(np.percentile(dv, 90))}
    # QoE headroom split in Yin terms (per segment): bitrate, switching, stall
    o['qoe_headroom_terms'] = {'bitrate': o['qoe_dash']['nominal_kbps'] - o['r19n_sim']['nominal_kbps'], 'stall': -60 * (o['qoe_dash']['stall_s'] - o['r19n_sim']['stall_s']),
                               'switching_and_rest': (o['qoe_dash']['yin_qoe_bitrate'] - o['r19n_sim']['yin_qoe_bitrate']) - (o['qoe_dash']['nominal_kbps'] - o['r19n_sim']['nominal_kbps']) + 60 * (o['qoe_dash']['stall_s'] - o['r19n_sim']['stall_s'])}
    # when: VMAF and kbps by segment index, oracle(qoe_dash) vs R19n sim
    segb = [(1, 5), (5, 15), (15, 30), (30, 50)]
    orr = np.array([[int(c) for c in r['qoe_dash']['rungs']] for r in sel]); srr = np.array([s['seq'] for s in sr])
    o['kbps_by_segment (oracle qoe_dash, r19n sim)'] = {f'{lo}-{hi}': [float(LAD[orr[:, lo:hi]].mean()), float(LAD[srr[:, lo:hi]].mean())] for lo, hi in segb}
    o['rung_hist_oracle_qoe_dash'] = np.bincount(orr[:, 1:].ravel(), minlength=8).astype(float).__truediv__(orr[:, 1:].size).round(3).tolist()
    o['rung_hist_r19n_sim'] = np.bincount(srr[:, 1:].ravel(), minlength=8).astype(float).__truediv__(srr[:, 1:].size).round(3).tolist()
    out[label] = o
    print(f'\n== {label} n={len(sel)}')
    print(f"{'':22s}" + ''.join(f'{k[:12]:>13s}' for k in KEYS))
    for nm in ['r19n_sim'] + OBJ + ['const_best_qoe', 'const_best_vmafqoe']:
        print(f'{nm:22s}' + ''.join(f'{o[nm][k]:13.4g}' for k in KEYS))
    print('  r19n browser', {k: round(v, 2) for k, v in o['r19n_browser'].items()}); print('  sim others QoE', {a: round(o['sim_' + a]['yin_qoe_bitrate']) for a in ARMS[1:]})
    print('  headroom/window', {k: round(v, 2) for k, v in o['qoe_headroom_per_window'].items()}, '| terms', {k: round(v, 1) for k, v in o['qoe_headroom_terms'].items()})
    print('  kbps by segment (oracle, r19n)', {k: [round(x) for x in v] for k, v in o['kbps_by_segment (oracle qoe_dash, r19n sim)'].items()}); print('  rung hist oracle', o['rung_hist_oracle_qoe_dash'], 'r19n', o['rung_hist_r19n_sim'])
for st in ('slow', 'normal'):
    sel = [r for r in rows if W[r['i']]['stratum'] == st]
    block(sel, st + '/all'); block([r for r in sel if r['i'] % 2 == 0], st + '/A'); block([r for r in sel if r['i'] % 2 == 1], st + '/B')
    for lo, hi in ((0, 1000), (1000, 3000), (3000, 6600), (6600, 20000), (20000, 1e9)):
        block([r for r in sel if lo <= F[str(r['i'])]['mean'] < hi], f'{st}/meancap[{lo},{hi})')
    for lo, hi in ((0, 0.25), (0.25, 0.5), (0.5, 99)):
        block([r for r in sel if lo <= F[str(r['i'])]['cv'] < hi], f'{st}/cv[{lo},{hi})')
json.dump(out, open('/home/user/r20_work/headroom/out/s4_oracle_summary.json', 'w'), indent=1)
