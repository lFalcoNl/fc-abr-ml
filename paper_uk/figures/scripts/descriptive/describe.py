#!/usr/bin/env python3
"""Descriptive statistics of R19 (browser + simulator) -> descriptive_r19.json. Inputs: work/windows.json, work/scores.jsonl.gz (kit scorer on the registered row selection), work/slim.json (logged values),
work/replay_*of4.json (browser trigger replay), work/sim_trigger.json, work/trigger_sensitivity.json, committed gate_ml.json / r19_verdict.json / CONF19_SIM.json (cross-checks only)."""
import json, gzip, math, collections
import numpy as np
W = '/home/user/desc_work/'; K = W + 'kit/pipeline/r19/results/'
ARMS = ['ml', 'dashjs_throughput', 'dashjs_bola', 'robustmpc', 'fugu']
wins = json.load(open(W + 'work/windows.json')); meta = json.load(open(W + 'work/assemble_meta.json'))
scores = {}
for l in gzip.open(W + 'work/scores.jsonl.gz', 'rt'):
    r = json.loads(l); scores[r['i']] = r['arms']
slim = json.load(open(W + 'work/slim.json')); SW = {int(k): v for k, v in slim['windows'].items()}
strat = {w['i']: w['stratum'] for w in wins}; reco = {w['i']: w['recording'] for w in wins}
gate = json.load(open(K + 'browser/gate_ml.json')); verdict = json.load(open(K + 'browser/r19_verdict.json')); simconf = json.load(open(K + 'sim/CONF19_SIM.json'))
Phi = lambda x: 0.5 * math.erfc(-x / math.sqrt(2.0))
rng = np.random.default_rng(190519)
def wilson(k, n, z=1.959964):
    if n == 0: return [None, None]
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return [(c - h) / d, (c + h) / d]
def cluster_boot(ids, vals, B=10000, stat='ci'):
    """Recording-clustered bootstrap of the mean of vals over windows ids (resample recordings with replacement; statistic = sum of values / number of windows in the resample)."""
    groups = collections.defaultdict(list)
    for i, v in zip(ids, vals): groups[reco[i]].append(v)
    s = np.array([sum(g) for g in groups.values()], float); c = np.array([len(g) for g in groups.values()], float); G = len(s)
    bm = np.empty(B)
    for b0 in range(0, B, 500):
        ix = rng.integers(0, G, size=(min(500, B - b0), G)); bm[b0:b0 + ix.shape[0]] = s[ix].sum(1) / c[ix].sum(1)
    return {'ci95': [float(np.quantile(bm, .025)), float(np.quantile(bm, .975))], 'se': float(bm.std(ddof=1)), 'n_recordings': G}
def rate(ids, flags):
    k, n = int(sum(flags)), len(flags)
    if n == 0: return {'k': 0, 'n': 0}
    cb = cluster_boot(ids, [float(f) for f in flags])
    return {'k': k, 'n': n, 'rate': k / n, 'ci95_wilson': wilson(k, n), 'ci95_recording_cluster_bootstrap': cb['ci95'], 'n_recordings': cb['n_recordings']}
def by_stratum(ids, flags):
    o = {'all': rate(ids, flags)}
    for s in ('slow', 'normal'):
        sub = [(i, f) for i, f in zip(ids, flags) if strat[i] == s]; o[s] = rate([a for a, _ in sub], [b for _, b in sub])
    return o
OUT = {'generated_for': 'R19 descriptive statistics (no unseal, no verdict re-run, no browser/simulator run)', 'branch_tips_used': meta['tips'],
       'other_refs': {'lf/main': '93ebc3f03f6c924fe658735c1331bfd61de7bcf2', 'lf/r19-results': 'd95e2a767cd12d0e009e5f32990d433ae0145e08', 'lf/r19-kit': 'fa87dddcb54af4bf47d4b4c2a0eed6334626f72a', 'lf/r19-sim': 'ba313d26b5cff4ee474e1ae5024a40d21cc89094', 'lf/r19-sim-cand': 'e437928739e850edff3dda61136df4d82d490741'}, 'selection': {'method': "kit code r19_report.load_sessions/assemble (lf/r19-results) fed with the files of the 120 branches claude/r19-K, r19R-K, r19H-K: per window the first source in order r19, r19R, r19H on which no arm needs a re-play, logs used only if a row's row_sha256 equals sha256(json.dumps(window log)); torn gzip members read up to the readable head (score_rows.iter_windows).",
       'n_windows': len(wins), 'n_recordings': len(set(reco.values())), 'sources': dict(collections.Counter(w['source'].split('/')[1].split('-')[0] for w in wins)), 'per_arm_status': meta['part']['per_arm'], 'row_sha256': meta['row_sha256'],
       'tips_equal_provenance_json': meta['tips'] == json.load(open(K + 'browser/report/provenance.json'))['tips'], 'strata': dict(collections.Counter(strat.values()))}}
# ---------- 1. trigger
R = {}
for s in range(4):
    d = json.load(open(W + f'work/replay_{s}of4.json')); R.update({int(k): v for k, v in d['sessions'].items()})
top = d['top_kbps']
ok = sorted(i for i, v in R.items() if v['status'] == 'ok'); notok = {i: R[i]['status'] for i in R if R[i]['status'] != 'ok'}
T = {'registered_definition': 'R19_PREREG.md L23 (trigger: segment-1 goodput > 1.5 x top-rung mean bitrate, OR forecaster capacity after two downloads > 3 x top rung with segment-1 goodput >= 6000 kbps; evaluated at k=2) and L116/L225 ("trigger firing rate (k=2) replayed from the recorded calls (expected ~46% simulator-wide, 12/40 in the smoke; no bar)").',
     'logged_directly': False,
     'logging_finding': "The trigger state is NOT logged anywhere. Browser: extra.decisions holds only {k, rung, check, buffer_s, ms, fast_switch}; extra.meta.candidate holds only the identity (config r19n, tree_sha256, config_sha256, seed); the decider's own call log (RD14_CHECKLOG) is not on any R19 branch. Simulator rows hold metrics and st.copies (rung, arrival time) but no trigger / cap_read field; CONF19_SIM.json, gate_ml.json and r19_verdict.json have no trigger key.",
     'constants': {'top_rung_mean_bitrate_kbps': top, 'fast_threshold_kbps_1.5x': 1.5 * top, 'cap_threshold_kbps_3x': 3 * top, 'guard_kbps': 6000.0, 'note': 'top = mean bitrate of the top rung over the 76 segments of the fcabr media table (5902.2 kbps), not the nominal 6000 kbps'}}
ids = ok; f = lambda key: [bool(R[i][key]) for i in ids]
B = {'method': "Replay from the recorded calls. Each ML session's k=1 and k=2 /decide calls were rebuilt from the page log exactly as arms.js builds them (last = first completed download of segment k-1 from extra.requests: bytes, final_s=(end-start)/1000, ttfb=(first_byte-start)/1000, fetch_s set to final_s; buffer_s from extra.decisions) and fed to the frozen controller (lf/r19-sim-cand pipeline/r14/fcabr, tree_sha256 4c6f982e... = the frozen identity, config r19n, seed = the session's logged meta.candidate.seed = window id % 5, arm svc:ml_s<seed>) through fcabr.adapters.DeciderSession; the controller's own flag (_cp_fast) and cap_read were read after the k=2 call. torch 2.15.0+cpu here vs 2.14.1+cu130 in the run. cond_fast (goodput part) uses logged values only and is exact; cond_cap needs the forecaster.",
     'n_ml_sessions_with_log': len(ids), 'sessions_without_trigger_evaluation': {str(k): v for k, v in notok.items()},
     'fired': by_stratum(ids, f('flag')), 'fired_goodput_condition': by_stratum(ids, f('cond_fast')), 'fired_capacity_condition': by_stratum(ids, f('cond_cap')),
     'fired_capacity_condition_only': by_stratum(ids, [R[i]['cond_cap'] and not R[i]['cond_fast'] for i in ids]),
     'lever_active_at_k2 (fired AND segment 1 delivered on the start rung 2)': by_stratum(ids, [bool(R[i]['flag'] and R[i]['seg1_rung'] == 2) for i in ids]),
     'mean_decisions_with_lever_active_k2_to_k8_given_fired': float(np.mean([len([k for k in R[i]['on_k'] if k <= 8]) for i in ids if R[i]['flag']])),
     'denominator_6000_failed_ml_counted_as_not_fired': {'k': int(sum(f('flag'))), 'n': 6000, 'rate': sum(f('flag')) / 6000},
     'seg1_goodput_kbps': {s: {q: float(np.quantile([R[i]['seg1_goodput_kbps'] for i in ids if s == 'all' or strat[i] == s], p)) for q, p in (('p10', .1), ('p50', .5), ('p90', .9))} for s in ('all', 'slow', 'normal')}}
par = {}
for k in range(1, 10):
    xs = [R[i]['parity'].get(str(k)) for i in ids]; xs = [x for x in xs if x]
    par[str(k)] = {'n': len(xs), 'rung_equal': sum(x[0] == x[1] for x in xs), 'fast_switch_equal': sum(x[2] == x[3] for x in xs), 'check_equal': sum(x[4] == x[5] for x in xs)}
B['replay_parity_vs_logged_decisions'] = {'by_k': par, 'note': "Replayed rung / fast_switch / check vs the logged reply, k=1..9. The few differences are expected: firstStart (Date.now() at FRAGMENT_LOADING_STARTED, so fetch_s can be a few ms longer than final_s), the playing flag and the buffer before the synchronous call are not logged, and torch is 2.15.0+cpu here vs 2.14.1+cu130 in the run. The trigger uses neither buffer nor playing."}
B['sensitivity_to_unlogged_fetch_s'] = json.load(open(W + 'work/trigger_sensitivity.json'))
B['sensitivity_note'] = 'flag recomputed with time_s = final_s + delta ms for both downloads: flips vs delta 0 and number fired; plus sessions whose capacity read is decisive and within 1/5/10% of the threshold.'
T['browser'] = B
S = json.load(open(W + 'work/sim_trigger.json'))['sessions']; S = {int(k): v for k, v in S.items()}; sid = sorted(S); g = lambda key: [bool(S[i][key]) for i in sid]
T['simulator'] = {'method': "Reconstruction from committed values, no simulator run: sim rows (lf/r19-sim pipeline/r14/w3/cand15/runs/m/conf_r19_none_j0/r19n.s*of4.jsonl) carry st.copies = (rung, arrival time) per segment. Download 0 = (size of rung/segment from the fcabr media table, t_arrival0, trace rtt at t=0); Download 1 = (size, t_arrival1 - t_arrival0 - 0.36 s quality-change dead time if rung1 != rung0, trace rtt at the request second from pipeline/r19/draw/draw19_windows.npz); goodput = size/time as in sim15.py. Fed as Observation k=1, k=2 to the frozen controller with seed i % 5 ('imod'); flag = controller._cp_fast after k=2.",
     'n': len(sid), 'fired': by_stratum(sid, g('flag')), 'fired_goodput_condition': by_stratum(sid, g('cond_fast')), 'fired_capacity_condition': by_stratum(sid, g('cond_cap')),
     'fired_capacity_condition_only': by_stratum(sid, [S[i]['cond_cap'] and not S[i]['cond_fast'] for i in sid]), 'lever_active_at_k2 (fired AND segment 1 on the start rung 2)': by_stratum(sid, g('on_k2')),
     'replay_parity': {'rung_segment1_equal': sum(S[i]['replay_rung1'] == S[i]['row_rung1'] for i in sid), 'rung_segment2_equal': sum(S[i]['replay_rung2'] == S[i]['row_rung2'] for i in sid), 'n': len(sid)},
     'prereg_expected': '~46% simulator-wide (dev windows)'}
both = [i for i in ok if i in S]
T['browser_vs_simulator_same_windows'] = {'n': len(both), 'both_fired': sum(R[i]['flag'] and S[i]['flag'] for i in both), 'browser_only': sum(R[i]['flag'] and not S[i]['flag'] for i in both), 'sim_only': sum(S[i]['flag'] and not R[i]['flag'] for i in both), 'neither': sum(not R[i]['flag'] and not S[i]['flag'] for i in both)}
T['browser_vs_simulator_same_windows']['by_stratum'] = {s: {'n': sum(strat[i] == s for i in both), 'both_fired': sum(R[i]['flag'] and S[i]['flag'] for i in both if strat[i] == s), 'browser_only': sum(R[i]['flag'] and not S[i]['flag'] for i in both if strat[i] == s), 'sim_only': sum(S[i]['flag'] and not R[i]['flag'] for i in both if strat[i] == s)} for s in ('slow', 'normal')}
OUT['1_trigger_firing_rate_k2'] = T
# ---------- imputed vectors
def vec(metric, arm, impute=True):
    o = []
    for w in wins:
        i = w['i']; a = scores[i]
        if arm in a: o.append(a[arm][metric]); continue
        if not impute: o.append(None); continue
        vals = [a[x][metric] for x in a]; o.append(max(vals) if arm == 'ml' else min(vals))      # lower-better metrics: ML failure -> worst (max), comparator failure -> best (min)
    return o
allids = [w['i'] for w in wins]
# ---------- 2. power
P = {'registered_definition': "R19_PREREG.md L163 and section 8: P2 (rebuffer ratio vs ThroughputRule, browser) at the pre-named effects 0.00184 and 0.00092: Phi(effect/SE - 2.81); NI cell stall_count vs BOLA at true advantages +0.042, +0.020, 0.000, -0.020: Phi((a + 0.05)/SE - 1.645), with this run's bootstrap SE. No observed-effect power."}
p2 = next(t for t in gate['gate']['analysis']['primary'] if (t['comparator'], t['metric']) == ('dashjs_throughput', 'rebuffer_ratio')); se_p2 = p2['boot_sd']
nic = next(c for c in gate['ni']['cells'] if (c['comparator'], c['metric']) == ('dashjs_bola', 'stall_count')); se_ni = (nic['advantage'] - nic['lower95_onesided']) / 1.6449
dp2 = np.array(vec('rebuffer_ratio', 'dashjs_throughput')) - np.array(vec('rebuffer_ratio', 'ml')); dni = np.array(vec('stall_count', 'dashjs_bola')) - np.array(vec('stall_count', 'ml'))
b1 = cluster_boot(allids, dp2); b2 = cluster_boot(allids, dni)
P['p2_rebuffer_ratio_vs_throughput_browser'] = {'method': 'SE = boot_sd of the committed binding analysis (gate_ml.json gate.analysis.primary, B 10000, seed 19050); power = Phi(effect/SE - 2.81). Second column: SE from my own recording-clustered bootstrap (B 10000, other RNG) on the kit-scored, registered-imputed windows.',
    'n_windows': 6000, 'advantage_committed': p2['advantage'], 'advantage_recomputed': float(dp2.mean()), 'se_committed': se_p2, 'se_own_bootstrap': b1['se'],
    'power_committed_se': {'effect_0.00184': Phi(0.00184 / se_p2 - 2.81), 'effect_0.00092': Phi(0.00092 / se_p2 - 2.81)}, 'power_own_se': {'effect_0.00184': Phi(0.00184 / b1['se'] - 2.81), 'effect_0.00092': Phi(0.00092 / b1['se'] - 2.81)},
    'value_in_committed_r19_verdict_json': verdict['arms']['ml'].get('p2_achieved_power') if isinstance(verdict.get('arms'), dict) and 'ml' in verdict['arms'] else None, 'prereg_planning_values': {'effect_0.00184': '~1.00', 'effect_0.00092': '~0.84'}}
P['ni_stall_count_vs_bola_browser'] = {'method': 'SE = (advantage - one-sided 95% lower bound)/1.6449 of the committed NI cell (gate_ml.json ni.cells), as r19_verdict.ni_stall_bola_power does; power = Phi((a + 0.05)/SE - 1.6449). Second column: SE = SD of my own recording-clustered bootstrap.',
    'n_windows': 6000, 'advantage_committed': nic['advantage'], 'lower95_committed': nic['lower95_onesided'], 'advantage_recomputed': float(dni.mean()), 'se_committed_implied': se_ni, 'se_own_bootstrap': b2['se'],
    'power_committed_se': {f'effect_{a:+g}': Phi((a + 0.05) / se_ni - 1.6449) for a in (0.042, 0.02, 0.0, -0.02)}, 'power_own_se': {f'effect_{a:+g}': Phi((a + 0.05) / b2['se'] - 1.6449) for a in (0.042, 0.02, 0.0, -0.02)},
    'value_in_committed_r19_verdict_json': verdict['arms']['ml'].get('ni_stall_vs_bola_power') if isinstance(verdict.get('arms'), dict) and 'ml' in verdict['arms'] else None, 'prereg_planning_values_N6000': {'+0.042': 0.90, '+0.020': 0.71, '0.000': 0.47, '-0.020': 0.24}}
def find(d, key, path=''):
    o = []
    if isinstance(d, dict):
        for k, v in d.items():
            if k == key: o.append((path + '/' + k, v))
            o += find(v, key, path + '/' + k)
    return o
P['simulator_committed_extra'] = {'note': 'Not among the pre-named browser effects of L163; CONF19_SIM.json carries the analogous NI power with the simulator SE (copied, not recomputed).', 'values': {p: v for p, v in find(simconf, 'ni_stall_vs_bola_power')}}
P['where_committed'] = [p for p, _ in find(verdict, 'p2_achieved_power')] + [p for p, _ in find(verdict, 'ni_stall_vs_bola_power')]
OUT['2_achieved_power'] = P
# ---------- 3. tails
def summ(x):
    x = np.array([v for v in x if v is not None], float)
    return {'n': int(len(x)), 'mean': float(x.mean()), 'p50': float(np.quantile(x, .5)), 'p90': float(np.quantile(x, .9)), 'p99': float(np.quantile(x, .99)), 'max': float(x.max())}
TT = {'method': "Per-session values of the kit scorer (realdash14/score_rows.py + pipeline/r14/metrics/score_session.py: startup_time_s, stall_duration_s = total stall seconds of the session, stall_count) on the registered row selection. 'played' = sessions that finished (no imputation); 'imputed_n6000' = the registered imputation (failed ML session = worst arm value of the window, failed comparator = best). Quantiles: numpy linear interpolation.", 'played': {}, 'imputed_n6000': {}, 'by_stratum_played': {}}
for mname in ('startup_time_s', 'stall_duration_s', 'stall_count'):
    TT['played'][mname] = {a: summ(vec(mname, a, False)) for a in ARMS}; TT['imputed_n6000'][mname] = {a: summ(vec(mname, a, True)) for a in ARMS}
    TT['by_stratum_played'][mname] = {s: {a: summ([v for v, w in zip(vec(mname, a, False), wins) if w['stratum'] == s]) for a in ARMS} for s in ('slow', 'normal')}
TT['share_sessions_with_any_stall_played'] = {a: float(np.mean([v > 0 for v in vec('stall_count', a, False) if v is not None])) for a in ARMS}
gt = gate['gate']['analysis']['secondary']['tails']; cc = {}
for key, val in gt.items():
    mname, q = key.rsplit('_', 1); cc[key] = {a: {'gate_ml_json': val['arms'][a]['value'], 'recomputed_imputed_linear': TT['imputed_n6000'][mname][a][q], 'recomputed_imputed_inverted_cdf': float(np.quantile(np.array(vec(mname, a, True), float), {'p90': .9, 'p99': .99, 'max': 1.0}[q], method='inverted_cdf'))} for a in ARMS}
    cc[key]['ml_advantage_gate_ml_json'] = {c: {'value': v['value'], 'ci95': v['ci95']} for c, v in val['ml_advantage'].items()}
TT['crosscheck_gate_ml_json_tails'] = cc
gm = gate['gate']['analysis']['secondary']['metrics']
TT['crosscheck_gate_ml_json_means'] = {mname: {a: {'gate_ml_json': gm[mname]['arms'][a]['mean'], 'recomputed_imputed': TT['imputed_n6000'][mname][a]['mean']} for a in ARMS} for mname in ('startup_time_s', 'stall_duration_s', 'stall_count')}
OUT['3_tail_table_browser'] = TT
# ---------- 4. fastSwitch replacements
def per_arm(fn, cond=lambda i: True):
    o = {}
    for a in ARMS:
        x = [fn(i, a) for i in allids if a in scores[i] and cond(i)]; x = [v for v in x if v is not None]
        o[a] = {'n': len(x), 'mean': float(np.mean(x)), 'p50': float(np.median(x)), 'p90': float(np.quantile(x, .9)), 'max': float(np.max(x)), 'sum': float(np.sum(x))}
    return o
F = {'method': "Per finished session, kit scorer fields (score_rows.onscreen): replacement_downloads = number of non-first completed downloads of a segment index (segment_loaded events with a request time); stall_in_replacement_s = stall seconds overlapping the in-flight interval [request, completion] of those downloads (overlap, not causation). Cross-check 'replacements_from_events' = my own count of non-first segment_loaded events per index.",
     'replacement_downloads': per_arm(lambda i, a: scores[i][a]['replacement_downloads']), 'stall_in_replacement_s': per_arm(lambda i, a: scores[i][a]['stall_in_replacement_s']),
     'replacements_from_events': per_arm(lambda i, a: SW[i]['arms'][a].get('replacements_events')),
     'by_stratum': {s: {'replacement_downloads': per_arm(lambda i, a: scores[i][a]['replacement_downloads'], lambda i: strat[i] == s), 'stall_in_replacement_s': per_arm(lambda i, a: scores[i][a]['stall_in_replacement_s'], lambda i: strat[i] == s),
                        'stall_duration_s_mean': {a: float(np.mean([scores[i][a]['stall_duration_s'] for i in allids if a in scores[i] and strat[i] == s])) for a in ARMS}} for s in ('slow', 'normal')},
     'share_of_stall_seconds_overlapping_replacements': {a: float(sum(scores[i][a]['stall_in_replacement_s'] for i in allids if a in scores[i]) / max(1e-12, sum(scores[i][a]['stall_duration_s'] for i in allids if a in scores[i]))) for a in ARMS},
     'share_sessions_with_any_replacement': {a: float(np.mean([scores[i][a]['replacement_downloads'] > 0 for i in allids if a in scores[i]])) for a in ARMS},
     'audit_F2_reference_588_windows': {'replacements': {'ml': 1.03, 'dashjs_throughput': 9.41, 'dashjs_bola': 12.09, 'robustmpc': 14.44, 'fugu': 6.97}, 'overlap_stall_s': {'ml': 0.013, 'dashjs_throughput': 0.130, 'dashjs_bola': 0.109, 'robustmpc': 0.529, 'fugu': 0.479}}}
fs = [x for i in allids for x in (SW[i]['arms']['ml'].get('dec_fs') or [])]
F['ml_fast_switch_flag_per_decision'] = {'n_decisions': len(fs), 'true': sum(1 for x in fs if x is True), 'false': sum(1 for x in fs if x is False), 'share_true': sum(1 for x in fs if x is True) / len(fs), 'note': 'extra.decisions[].fast_switch of the ML arm (the reply sets dash.js fastSwitchEnabled per decision); comparators run with fastSwitchEnabled=true (dash.js 4.7.4 default) throughout.'}
OUT['4_fastswitch_replacements'] = F
# ---------- 5/6 latency
def q(x):
    x = np.array(x, float); return {'n': int(len(x)), 'p50_ms': float(np.quantile(x, .5)), 'p90_ms': float(np.quantile(x, .9)), 'p99_ms': float(np.quantile(x, .99)), 'max_ms': float(x.max()), 'mean_ms': float(x.mean())}
def dec(a, kk=None, cond=lambda i: True, only_ok=False):
    return [ms for i in allids if cond(i) and (not only_ok or a in scores[i]) for ms, k in zip(SW[i]['arms'][a].get('dec_ms') or [], SW[i]['arms'][a].get('dec_k') or []) if ms is not None and (kk is None or k == kk)]
L5 = {'method': "extra.decisions[].ms of the ML arm = performance.now() around the synchronous XHR POST /decide in arms.js (page -> session proxy -> Unix socket -> decision service -> back), all decisions k>=1 of all ML sessions with a verified log in the registered selection.",
      'ml_all_decisions': q(dec('ml')), 'ml_all_decisions_finished_sessions_only': q(dec('ml', only_ok=True)), 'ml_k1': q(dec('ml', 1)), 'ml_k_ge_2': q([ms for i in allids for ms, k in zip(SW[i]['arms']['ml'].get('dec_ms') or [], SW[i]['arms']['ml'].get('dec_k') or []) if k >= 2]),
      'ml_by_stratum': {s: q(dec('ml', None, lambda i: strat[i] == s)) for s in ('slow', 'normal')}, 'ml_decisions_over_100ms': int(sum(1 for x in dec('ml') if x > 100)), 'ml_decisions_over_1000ms': int(sum(1 for x in dec('ml') if x > 1000)),
      'other_service_arms_all_decisions': {a: q(dec(a)) for a in ('robustmpc', 'fugu')}, 'audit_reference': 'p50 24 ms, p99 74 ms, max 1.6 s over 354,090 decisions'}
OUT['5_ml_decision_latency_browser'] = L5
def ffgap(a, cond=lambda i: True):
    return [SW[i]['arms'][a]['first_frame'] - SW[i]['arms'][a]['seg0_loaded'] for i in allids if cond(i) and SW[i]['arms'][a].get('first_frame') is not None and SW[i]['arms'][a].get('seg0_loaded') is not None]
L6 = {'method': "k=1 latency = extra.decisions[k==1].ms (service arms only; the dash.js-native arms make no service call). first_frame - segment 0 loaded = event time of 'first_frame' minus event time of the first 'segment_loaded' with index 0 (page clock, ms), sessions with both events.",
      'k1_latency': {a: q(dec(a, 1)) for a in ('ml', 'robustmpc', 'fugu')}, 'k1_latency_by_stratum_p50_ms': {s: {a: float(np.median(dec(a, 1, lambda i: strat[i] == s))) for a in ('ml', 'robustmpc', 'fugu')} for s in ('slow', 'normal')},
      'first_frame_minus_segment0_loaded': {a: q(ffgap(a)) for a in ARMS}, 'first_frame_minus_segment0_loaded_by_stratum_p50_ms': {s: {a: float(np.median(ffgap(a, lambda i: strat[i] == s))) for a in ARMS} for s in ('slow', 'normal')},
      'audit_F1_reference_ms': {'dashjs_throughput': '9-11', 'ml': '30-33', 'robustmpc': '162-179', 'fugu': '192-219'}}
sl = collections.defaultdict(lambda: collections.defaultdict(list))
for i in allids:
    for a in ARMS:
        r = SW[i]['arms'][a]
        if r.get('first_frame') is not None and r.get('seg0_loaded') is not None: sl[i % 60][a].append(r['first_frame'] - r['seg0_loaded'])
L6['first_frame_minus_segment0_range_of_per_slice_medians_ms'] = {a: [float(min(np.median(sl[k][a]) for k in sl)), float(max(np.median(sl[k][a]) for k in sl))] for a in ARMS}
L6['first_frame_minus_segment0_iqr_of_per_slice_medians_ms'] = {a: [float(np.quantile([np.median(sl[k][a]) for k in sl], .25)), float(np.quantile([np.median(sl[k][a]) for k in sl], .75))] for a in ARMS}
d = collections.defaultdict(list)
for i in allids:
    for a in ('ml', 'robustmpc', 'fugu'):
        r = SW[i]['arms'][a]
        if r.get('first_frame') is not None and r.get('seg0_loaded') is not None and r.get('dec_k') and r['dec_k'][0] == 1: d[a].append((r['dec_ms'][0], r['first_frame'] - r['seg0_loaded']))
L6['correlation_k1_latency_vs_first_frame_gap'] = {a: {'n': len(v), 'pearson_r': float(np.corrcoef(*zip(*v))[0, 1]), 'median_gap_minus_latency_ms': float(np.median([g - m for m, g in v]))} for a, v in d.items()}
OUT['6_k1_latency_and_first_frame_gap'] = L6
# ---------- 7. environment
cpu = {a: [SW[i]['arms'][a]['row'].get('cpu_busy') for i in allids if SW[i]['arms'][a]['row'].get('cpu_busy') is not None] for a in ARMS}
OUT['7_environment_recorded'] = {'method': 'Every field of the row env block and of the log meta of the 6000 selected windows; counts of distinct values.',
    'row_env_values': {k: n for k, n in slim['envs'].items()}, 'row_env_is_single_valued': len(slim['envs']) == 1,
    'recorded_fields': {'row': ['i', 'name', 'lane', 'order', 'arms{arm, cpu_busy, dropped, first_rung, tree_sha256(ml)}', 'first_rung', 'env{chrome_version, chrome_sha256, torch_version, torch_git, torch_build_sha}', 'row_sha256'], 'log': ['events', 'extra{requests, abandons, decisions, ml_checks, native, meta{settings, dashjs, wait_ms, loads, dup_index_count, ended_by, candidate(ml)}, tcp_cc}', 'server', 'link{delay_ms, queue_bytes}', 'played_s']},
    'log_meta_counts': slim['misc'], 'lanes': dict(collections.Counter(str(SW[i]['lane']) for i in allids)),
    'cpu_busy_per_arm': {a: {'n': len(v), 'mean': float(np.mean(v)), 'p50': float(np.median(v)), 'p99': float(np.quantile(v, .99)), 'max': float(np.max(v))} for a, v in cpu.items()},
    'dropped_frames_total_per_arm': {a: int(sum(SW[i]['arms'][a]['row'].get('dropped') or 0 for i in allids)) for a in ARMS},
    'ml_identity_logged': dict(collections.Counter(json.dumps({k: (SW[i]['arms']['ml'].get('candidate') or {}).get(k) for k in ('config', 'tree_sha256', 'frozen_verified', 'seed', 'config_sha256')}, sort_keys=True) for i in allids if SW[i]['arms']['ml'].get('candidate'))),
    'simulator_manifest_env': json.load(open(W + 'sim/r19n.s0of4.jsonl.manifest.json'))['env'],
    'NOT_recorded': 'CPU model, number of cores, RAM, OS / kernel version, Python version of the browser workers, mahimahi version (prereg L109 names mahimahi f1346c38 and Chrome for Testing 141.0.7390.37 as kit facts). None of these is in any row, log or branch file. The simulator manifests record python 3.13.18, numpy 2.5.3, torch 2.14.1+cu130, machine x86_64, torch_threads 1.'}
json.dump(OUT, open(W + 'descriptive_r19.json', 'w'), indent=1)
print('written')
