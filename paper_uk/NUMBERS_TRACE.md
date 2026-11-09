# NUMBERS_TRACE: джерело кожного числа статті `stattia_r19n_uk.md`

Файли результатів — гілка `claude/r19-results` (коміт d95e2a76); їх байт-ідентичні копії лежать у `paper_uk/figures/data/` (sha256 у `PROVENANCE.json`). Згенеровано `figures/scripts/trace_numbers.py`; колонка «У статті» перевіряє, що рядок дослівно присутній у тексті.

Таблиці 3–7 повністю згенеровано `figures/scripts/make_tables.py` з тих самих файлів (T3: `arms.ml.primary` + `gate.analysis.secondary.metrics`; T4: `gate_ml.json` `gate.analysis.secondary.metrics`; T5: `gate_r19n/gate.json` `analysis.secondary.metrics`; T6: `arms.ml.ni.cells` і `CONF19_SIM.json arms.r19n.ni.cells`; T7: `sensitivities`). Відсоток = `ml_advantage.<c>.mean / arms.<c>.mean × 100` (+ = краще для R19n). Таблиця 2 (хеші) — `r19_verdict.json provenance.draw_files_sha256`, `verdict.r19_bar_sha256`, `gate.analysis.analysis_sha256`; таблиця 8 і рис. 4 — DECISIONS.md.

| Рядок у статті | Джерело | Шлях / розрахунок | Значення у файлі | У статті |
|---|---|---|---|---|
| 6000 вікон | `pipeline/r19/results/browser/r19_verdict.json` | `arms.ml.n_windows` | 6000 | так |
| 5139 записів | `pipeline/r19/results/browser/r19_verdict.json` | `arms.ml.n_recordings` | 5139 | так |
| z = 8,24 | `pipeline/r19/results/browser/r19_verdict.json` | `arms.ml.min_z` | 8.244061382490202 | так |
| 75,33 | `pipeline/r19/results/browser/r19_verdict.json` | `arms.ml.primary_z['robustmpc:yin_qoe_bitrate']` | 75.32729911881066 | так |
| 35,53 | `pipeline/r19/results/browser/r19_verdict.json` | `arms.ml.primary_z['dashjs_throughput:yin_qoe_bitrate']` | 35.527859973605 | так |
| z = 11,42 | `pipeline/r19/results/sim/CONF19_SIM.json` | `arms.r19n.min_z` | 11.422524297838779 | так |
| z = 11,00 | `pipeline/r19/results/sim/CONF19_SIM.json` | `arms.r15.min_z` | 10.997363916268926 | так |
| 2,81 | `pipeline/r19/results/browser/r19_verdict.json` | `arms.ml.bar.primaries.zbar` | 2.81 | так |
| z ≥ 4 | `pipeline/r19/results/sim/CONF19_SIM.json` | `arms.r19n.bar.primaries.zbar` | 4.0 | так |
| 7,5 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.yin_qoe_bitrate.ml_advantage.dashjs_throughput.mean / arms.dashjs_throughput.mean ×100` | 7.541 | так |
| 9,5 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.yin_qoe_bitrate.ml_advantage.dashjs_bola.mean / arms.dashjs_bola.mean ×100` | 9.529 | так |
| 17,1 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.yin_qoe_bitrate.ml_advantage.robustmpc.mean / arms.robustmpc.mean ×100` | 17.051 | так |
| 12,3 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.yin_qoe_bitrate.ml_advantage.fugu.mean / arms.fugu.mean ×100` | 12.282 | так |
| 35,7 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.stall_count.ml_advantage.dashjs_throughput.mean / arms.dashjs_throughput.mean ×100` | 35.747 | так |
| 18,0 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.stall_count.ml_advantage.dashjs_bola.mean / arms.dashjs_bola.mean ×100` | 18.003 | так |
| 70,8 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.stall_count.ml_advantage.robustmpc.mean / arms.robustmpc.mean ×100` | 70.76 | так |
| 85,3 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.stall_count.ml_advantage.fugu.mean / arms.fugu.mean ×100` | 85.305 | так |
| 7,1 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.vmaf_p5.ml_advantage.dashjs_throughput.mean / arms.dashjs_throughput.mean ×100` | 7.075 | так |
| 14,9 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.vmaf_p5.ml_advantage.dashjs_bola.mean / arms.dashjs_bola.mean ×100` | 14.91 | так |
| 8,5 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.vmaf_p5.ml_advantage.robustmpc.mean / arms.robustmpc.mean ×100` | 8.52 | так |
| 1,1 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.vmaf_p5.ml_advantage.fugu.mean / arms.fugu.mean ×100` | 1.081 | так |
| 7,7 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.p1203_o46.ml_advantage.dashjs_throughput.mean / arms.dashjs_throughput.mean ×100` | 7.686 | так |
| 9,1 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.p1203_o46.ml_advantage.dashjs_bola.mean / arms.dashjs_bola.mean ×100` | 9.068 | так |
| 13,0 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.p1203_o46.ml_advantage.robustmpc.mean / arms.robustmpc.mean ×100` | 12.967 | так |
| 14,1 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.p1203_o46.ml_advantage.fugu.mean / arms.fugu.mean ×100` | 14.133 | так |
| 55,3 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.switch_count.ml_advantage.dashjs_throughput.mean / arms.dashjs_throughput.mean ×100` | 55.281 | так |
| 57,8 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.switch_count.ml_advantage.dashjs_bola.mean / arms.dashjs_bola.mean ×100` | 57.759 | так |
| 68,7 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.switch_count.ml_advantage.robustmpc.mean / arms.robustmpc.mean ×100` | 68.682 | так |
| 69,6 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.switch_count.ml_advantage.fugu.mean / arms.fugu.mean ×100` | 69.577 | так |
| 5,6 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.startup_time_s.ml_advantage.dashjs_throughput.mean / arms.dashjs_throughput.mean ×100` | -5.641 | так |
| 5,5 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.startup_time_s.ml_advantage.dashjs_bola.mean / arms.dashjs_bola.mean ×100` | -5.478 | так |
| 10,0 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.startup_time_s.ml_advantage.robustmpc.mean / arms.robustmpc.mean ×100` | 10.005 | так |
| 11,5 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.startup_time_s.ml_advantage.fugu.mean / arms.fugu.mean ×100` | 11.549 | так |
| 5,8 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.delivered_bitrate_kbps.ml_advantage.dashjs_throughput.mean / arms.dashjs_throughput.mean ×100` | 5.758 | так |
| 7,6 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.delivered_bitrate_kbps.ml_advantage.dashjs_bola.mean / arms.dashjs_bola.mean ×100` | 7.579 | так |
| 6,8 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.delivered_bitrate_kbps.ml_advantage.robustmpc.mean / arms.robustmpc.mean ×100` | 6.826 | так |
| 0,5 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.delivered_bitrate_kbps.ml_advantage.fugu.mean / arms.fugu.mean ×100` | -0.47 | так |
| 1,0 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.total_bytes.ml_advantage.dashjs_throughput.mean / arms.dashjs_throughput.mean ×100` | 0.975 | так |
| 0,8 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.total_bytes.ml_advantage.dashjs_bola.mean / arms.dashjs_bola.mean ×100` | -0.781 | так |
| 1,0 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.total_bytes.ml_advantage.robustmpc.mean / arms.robustmpc.mean ×100` | 0.952 | так |
| 4,7 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.metrics.total_bytes.ml_advantage.fugu.mean / arms.fugu.mean ×100` | 4.657 | так |
| 7,5 | `pipeline/r19/results/sim/gate_r19n/gate.json` | `analysis.secondary.metrics.vmaf_p5.ml_advantage.dashjs_throughput.mean / arms.dashjs_throughput.mean ×100` | 7.461 | так |
| 21,4 | `pipeline/r19/results/sim/gate_r19n/gate.json` | `analysis.secondary.metrics.vmaf_p5.ml_advantage.dashjs_bola.mean / arms.dashjs_bola.mean ×100` | 21.435 | так |
| 6,8 | `pipeline/r19/results/sim/gate_r19n/gate.json` | `analysis.secondary.metrics.vmaf_p5.ml_advantage.robustmpc.mean / arms.robustmpc.mean ×100` | 6.774 | так |
| 0,5 | `pipeline/r19/results/sim/gate_r19n/gate.json` | `analysis.secondary.metrics.vmaf_p5.ml_advantage.fugu.mean / arms.fugu.mean ×100` | -0.501 | так |
| 5,8 | `pipeline/r19/results/sim/gate_r19n/gate.json` | `analysis.secondary.metrics.delivered_bitrate_kbps.ml_advantage.dashjs_throughput.mean / arms.dashjs_throughput.mean ×100` | 5.837 | так |
| 7,4 | `pipeline/r19/results/sim/gate_r19n/gate.json` | `analysis.secondary.metrics.delivered_bitrate_kbps.ml_advantage.dashjs_bola.mean / arms.dashjs_bola.mean ×100` | 7.365 | так |
| 6,3 | `pipeline/r19/results/sim/gate_r19n/gate.json` | `analysis.secondary.metrics.delivered_bitrate_kbps.ml_advantage.robustmpc.mean / arms.robustmpc.mean ×100` | 6.287 | так |
| 1,3 | `pipeline/r19/results/sim/gate_r19n/gate.json` | `analysis.secondary.metrics.delivered_bitrate_kbps.ml_advantage.fugu.mean / arms.fugu.mean ×100` | -1.298 | так |
| 1,3 | `pipeline/r19/results/sim/gate_r19n/gate.json` | `analysis.secondary.metrics.total_bytes.ml_advantage.dashjs_throughput.mean / arms.dashjs_throughput.mean ×100` | 1.342 | так |
| 0,2 | `pipeline/r19/results/sim/gate_r19n/gate.json` | `analysis.secondary.metrics.total_bytes.ml_advantage.dashjs_bola.mean / arms.dashjs_bola.mean ×100` | -0.197 | так |
| 2,9 | `pipeline/r19/results/sim/gate_r19n/gate.json` | `analysis.secondary.metrics.total_bytes.ml_advantage.robustmpc.mean / arms.robustmpc.mean ×100` | 2.917 | так |
| 6,3 | `pipeline/r19/results/sim/gate_r19n/gate.json` | `analysis.secondary.metrics.total_bytes.ml_advantage.fugu.mean / arms.fugu.mean ×100` | 6.348 | так |
| 27,1 | `pipeline/r19/results/sim/gate_r19n/gate.json` | `analysis.secondary.metrics.switch_count.ml_advantage.dashjs_throughput.mean / arms.dashjs_throughput.mean ×100` | 27.117 | так |
| 40,9 | `pipeline/r19/results/sim/gate_r19n/gate.json` | `analysis.secondary.metrics.switch_count.ml_advantage.dashjs_bola.mean / arms.dashjs_bola.mean ×100` | 40.93 | так |
| 66,6 | `pipeline/r19/results/sim/gate_r19n/gate.json` | `analysis.secondary.metrics.switch_count.ml_advantage.robustmpc.mean / arms.robustmpc.mean ×100` | 66.643 | так |
| 68,3 | `pipeline/r19/results/sim/gate_r19n/gate.json` | `analysis.secondary.metrics.switch_count.ml_advantage.fugu.mean / arms.fugu.mean ×100` | 68.329 | так |
| 68 і 66 мс | `pipeline/r19/results/browser/r19_verdict.json` | `arms.ml.ni.cells[startup_time_s].advantage (Thr, BOLA)` | -0.0677, -0.0658 | так |
| +0,066 | `pipeline/r19/results/browser/r19_verdict.json` | `arms.ml.ni.cells[dashjs_bola, stall_count].lower95_onesided` | 0.06558337464996854 | так |
| +0,75 | `pipeline/r19/results/browser/r19_verdict.json` | `arms.ml.ni.cells[fugu, vmaf_p5].lower95_onesided` | 0.7549233486305801 | так |
| 0,43 бала | `pipeline/r19/results/sim/CONF19_SIM.json` | `arms.r19n.ni.cells[fugu, vmaf_p5].advantage` | -0.42941966666666653 | так |
| −0,57 | `pipeline/r19/results/sim/CONF19_SIM.json` | `arms.r19n.ni.cells[fugu, vmaf_p5].lower95_onesided` | -0.5650525808853395 | так |
| 12 тестів неменшовартісності | `pipeline/r19/results/browser/r19_verdict.json` | `arms.ml.ni.all_noninferior_holm` | True | так |
| 35 збоїв алгоритмів | `pipeline/r19/results/browser/r19_verdict.json` | `provenance.classes.ARM` | 35 | так |
| R19n — 3, RobustMPC — 2, Fugu — 30 | `pipeline/r19/results/browser/r19_verdict.json` | `accounting.failure_causes_per_arm` | {"ml": {"ARM:did not finish (timeout)": 3}, "dashjs_throughput": {}, "dashjs_bola": {}, "r | так |
| 4,0 % | `pipeline/r19/results/browser/r19_verdict.json` | `provenance.natural_slow_share` | 0.04015 | так |
| 5969 | `pipeline/r19/results/browser/r19_verdict.json` | `sensitivities.complete_case.ml.n_windows` | 5969 | так |
| 9,83 | `pipeline/r19/results/browser/r19_verdict.json` | `sensitivities.complete_case.ml.min_z` | 9.8315671621686 | так |
| 5970 | `pipeline/r19/results/browser/r19_verdict.json` | `sensitivities.look1_fugu_whole_window_drop.ml.n_windows` | 5970 | так |
| 0,43 с | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.tails.stall_duration_s_p90.arms.ml.value` | 0.4265 | так |
| 12,10 с | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.tails.stall_duration_s_p90.arms.fugu.value` | 12.103299999999814 | так |
| 1,26 | `pipeline/r19/results/browser/gate_ml.json` | `gate.analysis.secondary.tails.stall_duration_s_p90.arms.dashjs_bola.value` | 1.2649000000003725 | так |
| 74 із 76 | `pipeline/r19/results/browser/gate_ml.json` | `gate.secondary_cells_checked − len(gate.w3_secondary_losses_informational)` | 74 | так |
| 73 із 76 | `pipeline/r19/results/sim/CONF19_SIM.json` | `76 − len(arms.r19n.secondary_losses_informational)` | 73 | так |
| 29,1 [27,2; 31,1] | `pipeline/r19/results/sim/CONF19_SIM.json` | `paired.pooled.metrics.yin_qoe_bitrate` | {'mean_diff': 29.12245006, 'ci95': [27.21374526265913, 31.064113008790915], 'p_variant_wor | так |
| 0,061 | `pipeline/r19/results/sim/CONF19_SIM.json` | `paired.pooled.metrics.vmaf_mean.mean_diff` | 0.0605467866666676 | так |
| 0,20 менше перемикань | `pipeline/r19/results/sim/CONF19_SIM.json` | `paired.pooled.metrics.switch_count.mean_diff` | -0.2035 | так |
| +0,22 щабля | `pipeline/r19/results/sim/CONF19_SIM.json` | `paired.pooled.metrics.worst_switch_step_rungs.mean_diff` | 0.21566666666666667 | так |
| [−0,002; 0,002] | `pipeline/r19/results/sim/CONF19_SIM.json` | `paired.pooled.metrics.stall_count.ci95` | [-0.0021666666666666666, 0.002006714143346596] | так |
| 0,35 % | `pipeline/r19/results/sim/CONF19_SIM.json + pipeline/r19/results/sim/gate_r15/gate.json` | `paired.pooled.metrics.total_bytes.mean_diff / gate_r15 arms.ml.mean` | 0.0034768621445432574 | так |
| 44,6 % | `pipeline/r19/results/sim/CONF19_SIM.json + pipeline/r19/results/sim/gate_r15/gate.json` | `paired.pooled.metrics.redownload_bytes.mean_diff / gate_r15 arms.ml.mean` | -0.44571127782201087 | так |
| 0,97 | `figures/data/sim_per_window + gate files` | `fig_results.fig10(): Pearson r over 92 cells` | 0.971 | так |
| 89 із 92 | `gate_ml.json + gate_r19n.json` | `fig_results.fig10(): sign agreement` | 89/92 | так |
| 11,0 % | `figures/data/sim_per_window.csv.gz (r19-sim ba313d26)` | `share of r19n windows with stall_duration_s > 0` | 0.1095 | так |
| 2,88 | `pipeline/r19/results/browser/r19_verdict.json` | `per_stratum['dashjs_throughput:yin_qoe_bitrate'].normal mean_advantage/se_cluster` | 2.88 | так |
| 97 із 100 | `figures/data/PROVENANCE.json` | `timelines_n_recovered` | 97 | так |
| 2940 | `figures/data/timelines_summary.json` | `slow.i` | 2940 | так |
| 4320 | `figures/data/timelines_summary.json` | `normal.i` | 4320 | так |
| 5220 | `figures/data/timelines_summary.json` | `drop.i` | 5220 | так |
| 2437 кбіт/с | `figures/data/timelines_summary.json` | `slow.ml.mean_kbps` | 2437.0 | так |
| 17 змін | `figures/data/timelines_summary.json` | `drop.robustmpc.switches` | 17 | так |
| 175 датованих записів | `DECISIONS.md (main)` | `count of '## 20…' headers (167) + dated bullets (8)` | 175 | так |
| 1 з 40 | `DECISIONS.md (main)` | `2026-11-08 12:30 (UTC+2) Browser smoke` | 1/40 | так |
| 12 з 40 | `DECISIONS.md (main)` | `2026-11-08 13:30 (UTC+2) R19n browser smoke` | 12/40 | так |
| 69 % | `DECISIONS.md (main)` | `2026-11-08 12:30 (UTC+2)` | about 69% of normal windows | так |
| z = 7,93 | `DECISIONS.md (main)` | `2026-11-06 03:19Z R15 CONF single look PASSES` | 7.93 | так |
| z = 0,33 | `DECISIONS.md (main)` | `2026-11-06 08:41Z R15 reserve_fresh FAILS` | 0.33 | так |
| 6,22 | `DECISIONS.md (main)` | `2026-11-07 17:20Z R18 BROWSER VERDICT` | 6.22 | так |
| 7,13 | `DECISIONS.md (main)` | `2026-11-07 18:50Z R18 simulator verdict` | 7.13 | так |
| 3,67 | `DECISIONS.md (main)` | `2026-11-05 16:54Z R14 result` | 3.67 | так |
| 238 файлів | `DECISIONS.md (main)` | `2026-11-08 18:00 (UTC+2) R19 FREEZE` | 238 | так |
| 25 мс | `DECISIONS.md (main)` | `2026-11-06 02:55Z R15 FREEZE LINE (latency p99 25 ms idle / 30 ms)` | 25/30 ms | так |
| 60 паралельних | `DECISIONS.md (main)` | `2026-11-09 00:00 (UTC+2) LAUNCH LINE: r19_run.sh K 60` | 60 | так |
| 13 із них запущено | `pipeline/r19/R19_PREREG.md §9 item 3` | `13 iterations run (a–i, k–n)` | 13 | так |

Перевірено рядків: 104; не знайдено дослівно: 0.
