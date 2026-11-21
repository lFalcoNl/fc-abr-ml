#!/usr/bin/env python3
"""descriptive_r19.json -> DESCRIPTIVE_R19.md"""
import json
d = json.load(open('/home/user/desc_work/descriptive_r19.json')); A = ['ml', 'dashjs_throughput', 'dashjs_bola', 'robustmpc', 'fugu']; N = {'ml': 'R19n (ML)', 'dashjs_throughput': 'ThroughputRule', 'dashjs_bola': 'BOLA', 'robustmpc': 'RobustMPC', 'fugu': 'Fugu'}
o = []; P = o.append
pc = lambda r: f"{100*r['rate']:.1f}% ({r['k']}/{r['n']}; 95% CI {100*r['ci95_recording_cluster_bootstrap'][0]:.1f}-{100*r['ci95_recording_cluster_bootstrap'][1]:.1f}, Wilson {100*r['ci95_wilson'][0]:.1f}-{100*r['ci95_wilson'][1]:.1f})"
s = d['selection']; t = d['1_trigger_firing_rate_k2']; b = t['browser']; sm = t['simulator']
P('# R19 descriptive statistics (computed from committed data)\n')
P('Nothing was unsealed, no verdict was re-run, and no browser or simulator session was played. All numbers are in `descriptive_r19.json` with a method string per item. Scripts are in `scripts/`.\n')
P('## Data used\n')
P(f"- Browser: {s['n_windows']} windows, {s['n_recordings']} recordings, selected with the kit's own registered rule from the 120 branches (original {s['sources']['r19']}, reassigned {s['sources']['r19R']}, re-played {s['sources']['r19H']} windows). All 120 branch tips equal `provenance.json`. Every used log matches its `row_sha256` ({s['row_sha256']['checked']} checked).")
P(f"- Finished sessions per arm: " + ', '.join(f"{N[a]} {s['per_arm_status'][a]['ok']}" for a in A) + '. The rest are timeouts (class ARM).')
P('- Simulator: the 6000 R19n rows on `lf/r19-sim` (`conf_r19_none_j0/r19n.s*of4.jsonl`).\n')
P('## 1. k=2 ramp trigger firing rate\n')
P('The trigger state is not logged. Browser decisions record only k, rung, check, buffer, latency and fast_switch. Simulator rows carry no trigger field. The decision service call log (RD14_CHECKLOG) is not on any R19 branch.\n')
P("So the rate was replayed, as the prereg (L116) words it. Browser: the k=1 and k=2 calls were rebuilt from the logged downloads and fed to the frozen controller (tree hash equals the frozen identity; seed = window id % 5, as logged). Simulator: the two downloads were rebuilt from the row's arrival times, the media sizes and the trace RTT. In both cases the controller's own flag was read after k=2.\n")
P(f"The threshold uses the real mean bitrate of the top rung, {t['constants']['top_rung_mean_bitrate_kbps']:.1f} kbps, not the nominal 6000. So the goodput condition is > {t['constants']['fast_threshold_kbps_1.5x']:.0f} kbps and the capacity condition is > {t['constants']['cap_threshold_kbps_3x']:.0f} kbps with goodput >= 6000 kbps.\n")
P('| | Browser | Simulator |\n|---|---|---|')
for lab, key in (('Fired, all windows', 'all'), ('Fired, slow', 'slow'), ('Fired, normal', 'normal')): P(f"| {lab} | {pc(b['fired'][key])} | {pc(sm['fired'][key])} |")
for lab, k2 in (('Goodput condition true, all', 'fired_goodput_condition'), ('Capacity condition true, all', 'fired_capacity_condition'), ('Fired by the capacity condition only, all', 'fired_capacity_condition_only')): P(f"| {lab} | {pc(b[k2]['all'])} | {pc(sm[k2]['all'])} |")
kb = [k for k in b if k.startswith('lever_active')][0]; ks = [k for k in sm if k.startswith('lever_active')][0]
P(f"| Fired and segment 1 still on the start rung (lever acts at k=2), all | {pc(b[kb]['all'])} | {pc(sm[ks]['all'])} |\n")
x = t['browser_vs_simulator_same_windows']; par = b['replay_parity_vs_logged_decisions']['by_k']; sens = b['sensitivity_to_unlogged_fetch_s']
P(f"- Browser denominators: {b['n_ml_sessions_with_log']} ML sessions with a log. The 3 ML timeouts (windows {', '.join(b['sessions_without_trigger_evaluation'])}) have no log. Counting them as not fired gives {100*b['denominator_6000_failed_ml_counted_as_not_fired']['rate']:.1f}% of 6000.")
P(f"- Same windows, both sides ({x['n']}): fired in both {x['both_fired']}, browser only {x['browser_only']}, simulator only {x['sim_only']}, neither {x['neither']}.")
P(f"- Prereg expectation: about 46% simulator-wide. Observed: simulator {100*sm['fired']['all']['rate']:.1f}%, browser {100*b['fired']['all']['rate']:.1f}%.")
P(f"- When the trigger fired in the browser, the lever was active for {b['mean_decisions_with_lever_active_k2_to_k8_given_fired']:.2f} decisions on average (it switches off once the player leaves the start rung).")
P(f"- Replay check, browser: the replayed rung equals the logged rung in {par['1']['rung_equal']}/{par['1']['n']} sessions at k=1 and {par['2']['rung_equal']}/{par['2']['n']} at k=2 (worst k of 1..9: {min(v['rung_equal'] for v in par.values())}/{par['1']['n']}). Simulator: {sm['replay_parity']['rung_segment1_equal']}/6000 and {sm['replay_parity']['rung_segment2_equal']}/6000.")
P(f"- Limits of the browser replay: one input (the start of the first request attempt) is not logged, and torch here is 2.15.0+cpu, not 2.14.1+cu130. Shifting the download time by 2, 5, 20 and 50 ms changes the flag in {sens['flag_flips_vs_delta0_ms']['2']}, {sens['flag_flips_vs_delta0_ms']['5']}, {sens['flag_flips_vs_delta0_ms']['20']} and {sens['flag_flips_vs_delta0_ms']['50']} sessions. The goodput condition alone uses logged values only and is exact.\n")
p = d['2_achieved_power']; p2 = p['p2_rebuffer_ratio_vs_throughput_browser']; ni = p['ni_stall_count_vs_bola_browser']
P('## 2. Achieved power (prereg L163 and section 8)\n')
P(f"Both registered items are already in the committed `r19_verdict.json` (`arms.ml.p2_achieved_power`, `arms.ml.ni_stall_vs_bola_power`). The audit finding C1 says only the NI key exists; that is not correct. The paper still does not report them. My recomputation gives the same values.\n")
P(f"- P2, rebuffer ratio vs ThroughputRule, browser, N=6000: bootstrap SE {p2['se_committed']:.3e} (my own bootstrap {p2['se_own_bootstrap']:.3e}). Power = Phi(effect/SE - 2.81): {p2['power_committed_se']['effect_0.00184']:.4f} at 0.00184 and {p2['power_committed_se']['effect_0.00092']:.3f} at 0.00092 (own SE: {p2['power_own_se']['effect_0.00092']:.3f}).")
P(f"- NI cell stall_count vs BOLA, browser, N=6000: SE {ni['se_committed_implied']:.4f} = (advantage {ni['advantage_committed']:.4f} - lower bound {ni['lower95_committed']:.4f})/1.6449 (own bootstrap {ni['se_own_bootstrap']:.4f}). Power = Phi((a+0.05)/SE - 1.645): " + ', '.join(f"{v:.3f} at {k.split('_')[1]}" for k, v in ni['power_committed_se'].items()) + '. Planned values were 0.90, 0.71, 0.47, 0.24.')
P('- Simulator: `CONF19_SIM.json` holds the same NI power with the simulator SE (R19n: ' + ', '.join(f"{v:.3f}" for v in p['simulator_committed_extra']['values']['/arms/r19n/ni_stall_vs_bola_power'].values()) + '). The prereg names no simulator effects, so this is an extra.\n')
T = d['3_tail_table_browser']
P('## 3. Tail table, browser (finished sessions, no imputation)\n')
for m, lab, f in (('startup_time_s', 'Startup time, s', '.3f'), ('stall_duration_s', 'Total stall seconds per session', '.3f'), ('stall_count', 'Stall count per session', '.2f')):
    P(f"**{lab}**\n\n| Arm | n | mean | p50 | p90 | p99 | max |\n|---|---|---|---|---|---|---|")
    for a in A:
        r = T['played'][m][a]; P(f"| {N[a]} | {r['n']} | " + ' | '.join(format(r[k], f) for k in ('mean', 'p50', 'p90', 'p99', 'max')) + ' |')
    P('')
P('- Share of finished sessions with at least one stall: ' + ', '.join(f"{N[a]} {100*T['share_sessions_with_any_stall_played'][a]:.1f}%" for a in A) + '.')
P('- Cross-check: with the registered imputation (n=6000 per arm) my means equal `gate_ml.json` to all printed digits, and my p90/p99/max equal its `secondary.tails` values when the quantile is taken as the inverse CDF (the default linear quantile differs in the 3rd-4th digit). The JSON has both tables and the per-stratum table.')
c = T['crosscheck_gate_ml_json_tails']
P(f"- Tail losses of R19n in `gate_ml.json`: startup p99 {c['startup_time_s_p99']['ml']['gate_ml_json']:.2f} s vs {c['startup_time_s_p99']['dashjs_throughput']['gate_ml_json']:.2f} s (ThroughputRule) and {c['startup_time_s_p99']['dashjs_bola']['gate_ml_json']:.2f} s (BOLA); stall-duration p99 {c['stall_duration_s_p99']['ml']['gate_ml_json']:.2f} s vs {c['stall_duration_s_p99']['dashjs_bola']['gate_ml_json']:.2f} s (BOLA). R19n stall count p99 is {T['played']['stall_count']['ml']['p99']:.0f} vs {T['played']['stall_count']['dashjs_bola']['p99']:.0f} (BOLA) and {T['played']['stall_count']['dashjs_throughput']['p99']:.0f} (ThroughputRule).\n")
F = d['4_fastswitch_replacements']
P('## 4. fastSwitch replacement downloads, all finished sessions\n')
P('| Arm | n | replacements per session (mean) | stall seconds overlapping a replacement (mean) | share of all stall seconds | slow: replacements | normal: replacements |\n|---|---|---|---|---|---|---|')
for a in A: P(f"| {N[a]} | {F['replacement_downloads'][a]['n']} | {F['replacement_downloads'][a]['mean']:.2f} | {F['stall_in_replacement_s'][a]['mean']:.3f} | {100*F['share_of_stall_seconds_overlapping_replacements'][a]:.1f}% | {F['by_stratum']['slow']['replacement_downloads'][a]['mean']:.2f} | {F['by_stratum']['normal']['replacement_downloads'][a]['mean']:.2f} |")
fs = F['ml_fast_switch_flag_per_decision']
P(f"\n- The audit (F2, 588 windows) reported 1.03 / 9.41 / 12.09 / 14.44 / 6.97 replacements and 0.013 / 0.130 / 0.109 / 0.529 / 0.479 s. The full-data figures have the same order and size.")
P(f"- R19n set fastSwitch on in {100*fs['share_true']:.1f}% of its {fs['n_decisions']} decisions and off in {fs['false']}. The overlap is a time overlap, not a proven cause.\n")
L = d['5_ml_decision_latency_browser']; q = L['ml_all_decisions']
P('## 5. ML decision latency, browser\n')
P(f"- {q['n']} decisions in {d['selection']['per_arm_status']['ml']['ok']} sessions: p50 {q['p50_ms']:.1f} ms, p90 {q['p90_ms']:.1f} ms, p99 {q['p99_ms']:.1f} ms, max {q['max_ms']:.0f} ms, mean {q['mean_ms']:.1f} ms. {L['ml_decisions_over_100ms']} decisions took more than 100 ms and {L['ml_decisions_over_1000ms']} more than 1 s.")
P(f"- By stratum: slow p50 {L['ml_by_stratum']['slow']['p50_ms']:.1f} / p99 {L['ml_by_stratum']['slow']['p99_ms']:.1f} ms, normal p50 {L['ml_by_stratum']['normal']['p50_ms']:.1f} / p99 {L['ml_by_stratum']['normal']['p99_ms']:.1f} ms.")
P(f"- The audit quotes 24 ms / 74 ms / 1.6 s over 354,090 decisions. The quantiles agree; my count is {q['n']} (k >= 2 only: {L['ml_k_ge_2']['n']}). I could not reproduce the audit's count.")
P(f"- For reference, all decisions: RobustMPC p50 {L['other_service_arms_all_decisions']['robustmpc']['p50_ms']:.1f} ms, p99 {L['other_service_arms_all_decisions']['robustmpc']['p99_ms']:.0f} ms; Fugu p50 {L['other_service_arms_all_decisions']['fugu']['p50_ms']:.1f} ms, p99 {L['other_service_arms_all_decisions']['fugu']['p99_ms']:.0f} ms.\n")
G = d['6_k1_latency_and_first_frame_gap']
P('## 6. First decision (k=1) latency and first frame minus segment 0\n')
P('| Arm | k=1 latency p50, ms | first_frame - segment 0 loaded p50, ms | range of the 60 per-slice medians, ms | n |\n|---|---|---|---|---|')
for a in A:
    k1 = f"{G['k1_latency'][a]['p50_ms']:.1f}" if a in G['k1_latency'] else 'no service call'; r = G['first_frame_minus_segment0_range_of_per_slice_medians_ms'][a]
    P(f"| {N[a]} | {k1} | {G['first_frame_minus_segment0_loaded'][a]['p50_ms']:.1f} | {r[0]:.1f}-{r[1]:.1f} | {G['first_frame_minus_segment0_loaded'][a]['n']} |")
cr = G['correlation_k1_latency_vs_first_frame_gap']
P(f"\n- Correlation of the k=1 latency with the gap: " + ', '.join(f"{N[a]} {cr[a]['pearson_r']:.3f}" for a in cr) + f". The gap exceeds the latency by about {cr['ml']['median_gap_minus_latency_ms']:.1f} ms (median).")
P('- This agrees with audit F1 (Thr 9-11, ML 30-33, RobustMPC 162-179, Fugu 192-219 ms): the pooled medians fall inside those ranges. The per-slice medians spread wider than the audit ranges.\n')
E = d['7_environment_recorded']
P('## 7. Environment facts that are recorded\n')
P('- Row `env` block, one value for all 6000 rows: ' + list(E['row_env_values'])[0] + '.')
P('- Log meta, all 29,965 session logs: dash.js 4.7.4, TCP congestion control bbr, sessions ended by play time. Rows also hold lane (0-3), arm order, per-arm cpu_busy and dropped frames.')
P('- cpu_busy mean per arm: ' + ', '.join(f"{N[a]} {E['cpu_busy_per_arm'][a]['mean']:.3f}" for a in A) + f". Maximum over all sessions {max(E['cpu_busy_per_arm'][a]['max'] for a in A):.3f}.")
P('- Simulator manifests: ' + json.dumps(E['simulator_manifest_env']) + '.')
P('- NOT recorded anywhere in rows, logs or branch files: CPU model, core count, RAM, OS or kernel, Python version of the browser workers. The paper cannot state them from the data.\n')
P('## Could not be computed\n')
P('- A directly logged trigger rate: the state was never logged. The rates above are replays.')
P('- The exact browser trigger for the 3 ML sessions that timed out (no log).')
P('- Hardware and OS of the workers (not recorded).')
P("- The audit's decision count of 354,090 and its 588-window subset (the subset is not identified in the audit).")
open('/home/user/desc_work/DESCRIPTIVE_R19.md', 'w').write('\n'.join(o) + '\n')
