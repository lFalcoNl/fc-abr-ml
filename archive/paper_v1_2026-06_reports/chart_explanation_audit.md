# Chart Explanation Audit Report
Generated: 2026-06-06

All charts verified against real JSON data files in `charts/data/`.

---

## Figure 1 — Overall QoE by Difficulty Group

| Field | Detail |
|---|---|
| Chart filename | `charts/final/01_overall_qoe_by_difficulty.png` |
| Figure number | Figure 1 |
| Paper section | Results and Discussion |
| Data source | `charts/data/01_overall_qoe_by_difficulty_data.json` |
| Number of samples | 40 per algorithm (four-seed mean across 10 scenarios, grouped by difficulty) |
| Scenarios included | All 10 (grouped: Easy=2, Medium=3, Hard=5) |
| Algorithms included | Proposed QoE Aware ML ABR, EWMA Throughput ABR, Hybrid Buffer Throughput ABR |
| Metric shown | Quality of Experience (QoE, 0-100 scale) |
| Calculation method | Four-seed mean QoE per algorithm per difficulty group, from 120 validated JSON result files |
| Values raw/averaged/normalized | Four-seed averaged |
| Caption text (updated) | Figure 1. Aggregate Quality of Experience (QoE, 0-100 scale) by scenario difficulty group (Easy, Medium, Hard), comparing Proposed QoE Aware ML ABR, EWMA Throughput ABR, and Hybrid Buffer Throughput ABR. Values are four-seed means computed from 120 validated JSON result files. Higher values indicate better QoE. |
| Explanation paragraph location | After Figure 1 image (3 paragraphs added) |
| Main conclusion | ML achieves highest QoE in all three difficulty groups; gap widens from Easy (+10.9%) to Hard (+106.6%) |
| Actual values | Easy: ML=99.87, EWMA=90.01, Hybrid=84.66; Medium: ML=63.56, EWMA=34.77, Hybrid=34.06; Hard: ML=61.26, EWMA=29.64, Hybrid=27.06 |
| Limitation | Aggregation hides per-scenario variation; see Figure 3 |
| Explanation complete | YES |
| Manual review needed | NO |

---

## Figure 2 — QoE Improvement vs Best Practical ABR

| Field | Detail |
|---|---|
| Chart filename | `charts/final/02_qoe_improvement_vs_best_classic.png` |
| Figure number | Figure 2 |
| Paper section | Results and Discussion |
| Data source | `charts/data/02_qoe_improvement_vs_best_classic_data.json` |
| Number of samples | 10 scenarios, four-seed means |
| Scenarios included | All 10 scenarios |
| Algorithms included | Proposed QoE Aware ML ABR vs best practical comparator per scenario |
| Metric shown | Percentage QoE improvement over best practical ABR |
| Calculation method | ((QoE_ML - QoE_best_practical) / |QoE_best_practical|) × 100 |
| Values raw/averaged/normalized | Percentage, four-seed averaged |
| Caption text (updated) | Figure 2. Percentage QoE improvement of Proposed QoE Aware ML ABR over the strongest practical rule-based ABR comparator at each scenario... |
| Explanation paragraph location | After Figure 2 image (3 paragraphs added) |
| Main conclusion | Improvement ranges from 10.9% (Stable Wi-Fi) to 287.7% (Video call competition) |
| Actual values | Stable Wi-Fi: +10.9%; Office Wi-Fi: +11.0%; Home evening: +79.3%; Fake recovery: +56.5%; LTE/5G: +81.3%; Train tunnel: +87.8%; Stadium: +33.3%; DOCSIS: +66.6%; Video call: +287.7%; Starlink: +251.9% |
| Limitation | Large percentage gains in low-baseline scenarios are mathematically amplified by small denominators |
| Explanation complete | YES |
| Manual review needed | NO |

---

## Figure 3 — Per-Scenario QoE Comparison

| Field | Detail |
|---|---|
| Chart filename | `charts/final/03_scenario_qoe_comparison.png` |
| Figure number | Figure 3 |
| Paper section | Results and Discussion |
| Data source | `charts/data/03_scenario_qoe_comparison_data.json` |
| Number of samples | 120 JSON files (40 per algorithm × 10 scenarios × 4 seeds) |
| Scenarios included | All 10 |
| Algorithms included | All 3 |
| Metric shown | QoE (0-100) per scenario per algorithm |
| Calculation method | Four-seed mean QoE per algorithm per scenario |
| Values raw/averaged/normalized | Four-seed averaged |
| Caption text (updated) | Figure 3. Per-scenario Quality of Experience comparison across all three reported algorithms... |
| Explanation paragraph location | After Figure 3 image (3 paragraphs added) |
| Main conclusion | ML consistently achieves highest QoE at every scenario; gap is largest for Video call competition and Starlink jitter |
| Actual key values | Video call: ML=52.25, EWMA=11.58, Hybrid=13.48; Starlink: ML=57.33, EWMA=12.68, Hybrid=16.29 |
| Limitation | Results are specific to this QoE formula, trace set, player config, and 120s session length |
| Explanation complete | YES |
| Manual review needed | NO |

---

## Figure 4 — Average Delivered Bitrate by Trace

| Field | Detail |
|---|---|
| Chart filename | `charts/final/04_average_bitrate_by_trace.png` |
| Figure number | Figure 4 |
| Paper section | Results and Discussion |
| Data source | `charts/data/04_average_bitrate_by_trace_data.json` |
| Number of samples | 120 JSON files |
| Scenarios included | All 10 |
| Algorithms included | All 3 |
| Metric shown | Mean delivered bitrate (kbps) |
| Calculation method | Four-seed mean of mean delivered bitrate per session |
| Values raw/averaged/normalized | Four-seed averaged |
| Caption text (updated) | Figure 4. Four-seed mean delivered bitrate (kbps) by scenario for each algorithm. Bitrate ladder: 707, 1390, 3937, 7435 kbps. Interpret alongside stall duration (Figure 5) and buffer stability (Figure 7). |
| Explanation paragraph location | After Figure 4 image (3 paragraphs added) |
| Main conclusion | ML selects 7,435 kbps in Easy scenarios but conservatively uses 707-919 kbps in Hard scenarios to avoid stalls |
| Actual key values | Easy: ML=7435, EWMA=5754-5765, Hybrid=5245-5249; Hard (Video call): ML=896, EWMA=876, Hybrid=915 kbps |
| Limitation | Higher raw bitrate does not imply better QoE in hard scenarios with stall penalties |
| Explanation complete | YES |
| Manual review needed | NO |

---

## Figure 5 — Mean Stall Duration by Trace

| Field | Detail |
|---|---|
| Chart filename | `charts/final/05_stall_duration_by_trace.png` |
| Figure number | Figure 5 |
| Paper section | Results and Discussion |
| Data source | `charts/data/05_stall_duration_by_trace_data.json` |
| Number of samples | 120 JSON files |
| Scenarios included | All 10 |
| Algorithms included | All 3 |
| Metric shown | Mean total stall duration per session (seconds) |
| Calculation method | Four-seed mean of total stall duration, from validated JSON files |
| Values raw/averaged/normalized | Four-seed averaged |
| Caption text (updated) | Figure 5. Four-seed mean total stall duration (seconds) per session by scenario, computed from 120 validated JSON result files. Lower values indicate better stall avoidance. Zero = no rebuffering recorded. Stall annotations validated against buffer depletion evidence. |
| Explanation paragraph location | After Figure 5 image (3 paragraphs added) |
| Main conclusion | ML achieves 0 stall duration in 9/10 scenarios; 1.50s in Video call competition (validated). Practical methods stall up to 22.77s (EWMA) and 29.80s (Hybrid) |
| Actual key values | Video call: ML=1.50s, EWMA=22.77s, Hybrid=29.80s; Starlink: ML=0, EWMA=17.75s, Hybrid=22.80s |
| Limitation | Stall annotations validated against buffer evidence; uncertain markers excluded |
| Explanation complete | YES |
| Manual review needed | NO |

---

## Figure 6 — Mean Stall Event Count by Trace

| Field | Detail |
|---|---|
| Chart filename | `charts/final/06_stall_events_by_trace.png` |
| Figure number | Figure 6 |
| Paper section | Results and Discussion |
| Data source | `charts/data/06_stall_events_by_trace_data.json` |
| Number of samples | 120 JSON files |
| Scenarios included | All 10 |
| Algorithms included | All 3 |
| Metric shown | Mean stall event count per session |
| Calculation method | Four-seed mean stall events per session |
| Values raw/averaged/normalized | Four-seed averaged |
| Caption text (updated) | Figure 6. Four-seed mean stall event count per session by scenario. Each event = one playback interruption. Lower is better. Zero = uninterrupted playback. Annotations validated per Data Cleaning section. |
| Explanation paragraph location | After Figure 6 image (3 paragraphs added) |
| Main conclusion | ML: 0 events in 9/10 scenarios, 0.5 in Video call. EWMA: up to 4.5 events. Hybrid: up to 5.75 events |
| Actual key values | Video call: ML=0.5, EWMA=4.5, Hybrid=5.75; Starlink: ML=0, EWMA=4.5, Hybrid=4.5 |
| Limitation | Stall count is conservative lower bound (uncertain markers excluded) |
| Explanation complete | YES |
| Manual review needed | NO |

---

## Figure 7 — Buffer Stability by Trace

| Field | Detail |
|---|---|
| Chart filename | `charts/final/07_buffer_stability_by_trace.png` |
| Figure number | Figure 7 |
| Paper section | Results and Discussion |
| Data source | `charts/data/07_buffer_stability_by_trace_data.json` |
| Number of samples | 120 JSON files |
| Scenarios included | All 10 |
| Algorithms included | All 3 |
| Metric shown | Buffer standard deviation (seconds) — lower is better |
| Calculation method | Four-seed mean of per-session buffer standard deviation |
| Values raw/averaged/normalized | Four-seed averaged |
| Caption text (updated) | Figure 7. Buffer stability by scenario, measured as standard deviation of playback buffer level (seconds) across 120-second session, averaged over four seeds. Lower standard deviation = more stable buffer. Volatility above 4s indicates significant oscillation with increased stall risk. |
| Explanation paragraph location | After Figure 7 image (3 paragraphs added) |
| Main conclusion | ML achieves lower buffer std in hard scenarios where it matters most; Video call: ML=3.88s, Hybrid=4.81s |
| Actual key values | Easy: all algorithms ~0.62-0.77; Video call: ML=3.88, EWMA=4.67, Hybrid=4.81 |
| Limitation | Lower std does not necessarily mean higher buffer — it means more consistent buffer management |
| Explanation complete | YES |
| Manual review needed | NO |

---

## Figure 8 — Switch Count by Trace

| Field | Detail |
|---|---|
| Chart filename | `charts/final/08_switching_by_trace.png` |
| Figure number | Figure 8 |
| Paper section | Results and Discussion |
| Data source | `charts/data/08_switching_by_trace_data.json` |
| Number of samples | 120 JSON files |
| Scenarios included | All 10 |
| Algorithms included | All 3 |
| Metric shown | Mean bitrate switch count per session |
| Calculation method | Four-seed mean switch count per session |
| Values raw/averaged/normalized | Four-seed averaged |
| Caption text (updated) | Figure 8. Four-seed mean bitrate switch count per session by scenario. Lower counts = smoother adaptation. Hybrid consistently produces the highest switch count, reflecting frequent oscillation. |
| Explanation paragraph location | After Figure 8 image (3 paragraphs added) |
| Main conclusion | ML: 0 switches in Easy, 1-6.25 in Hard. Hybrid: 6.75-8.75 across almost all scenarios |
| Actual key values | Stable Wi-Fi: ML=0, EWMA=3.0, Hybrid=6.75; Starlink: ML=1.5, EWMA=6.0, Hybrid=8.75 |
| Limitation | Switch count is a secondary metric; lower count only improves QoE when it avoids wasteful oscillation |
| Explanation complete | YES |
| Manual review needed | NO |

---

## Figure 9 — Normalized Positive-Metric Radar Profile

| Field | Detail |
|---|---|
| Chart filename | `charts/final/09_positive_metric_pentagon.png` |
| Figure number | Figure 9 |
| Paper section | Results and Discussion |
| Data source | `charts/data/09_positive_metric_pentagon_data.json` |
| Number of samples | 120 JSON files (aggregated across all 10 scenarios and 4 seeds) |
| Scenarios included | All 10 (aggregated) |
| Algorithms included | All 3 |
| Metric shown | 5 normalized positive dimensions: QoE Score, Stall Avoidance, Buffer Stability, Recovery Behavior, Safe Bitrate Efficiency |
| Calculation method | Each dimension normalized to [0,1] relative to best and worst in comparison group |
| Values raw/averaged/normalized | Normalized (relative to comparison group) |
| Caption text (updated) | Figure 9. Normalized positive-metric radar profile aggregated across all 10 scenarios and four seeds. Each axis normalized to [0,1] relative to best and worst in comparison group. Higher = better. Note: normalization is relative to this comparison group only. |
| Explanation paragraph location | After Figure 9 image (3 paragraphs added) |
| Main conclusion | ML scores 1.0 on all 5 axes; EWMA scores 0.09-0.18; Hybrid scores 0.0 on all axes |
| Actual values | ML: all 1.0; EWMA: QoE=0.089, Stall=0.177, Buffer=0.018, Recovery=0.097, Bitrate=0.099; Hybrid: all 0.0 |
| Limitation | Scores are relative to this comparison group; adding a stronger baseline would reduce all scores proportionally |
| Explanation complete | YES |
| Manual review needed | NO |

---

## Figure 10 — Decision Window: Video Call Competition, Seed 7

| Field | Detail |
|---|---|
| Chart filename | `charts/final/10_decision_1_competing_video_call_7_panel.png` |
| Figure number | Figure 10 |
| Paper section | Decision-Timeframe Analysis |
| Data source | `charts/data/10_decision_1_competing_video_call_7_panel_data.json` |
| Number of samples | 25 seconds (seconds 49-74) |
| Scenarios included | Video call competition, seed 7 |
| Algorithms included | All 3 |
| Metric shown | Trace bandwidth, delivered bitrate, buffer level over 25-second window |
| Calculation method | Per-second values from JSON timeline slice |
| Values raw/averaged/normalized | Raw per-second values |
| Selection method | Objective rule: largest stall-avoidance contrast against best practical comparator |
| Window metrics | QoE diff: 51.40; buffer diff: 6.71s; stall diff: 17.00s |
| Caption text (updated) | Figure 10. Decision-centered analysis: Video call competition, seed 7, seconds 49-74... window QoE difference: 51.40; buffer difference: 6.71s; stall-duration difference: 17.00s |
| Explanation paragraph location | After Figure 10 image (3 paragraphs added) |
| Main conclusion | ML maintains buffer above zero while practical methods experience stalls due to bandwidth constraint |
| Limitation | Decision-centered window is selected for contrast illustration, not as proof of universal superiority |
| Explanation complete | YES |
| Manual review needed | NO |

---

## Figure 11 — Decision Window: DOCSIS Bloat, Seed 123

| Field | Detail |
|---|---|
| Chart filename | `charts/final/10_decision_2_docsis_bufferbloat_upload_123_panel.png` |
| Figure number | Figure 11 |
| Paper section | Decision-Timeframe Analysis |
| Data source | `charts/data/10_decision_2_docsis_bufferbloat_upload_123_panel_data.json` |
| Number of samples | 25 seconds (seconds 7-32) |
| Scenarios included | DOCSIS bufferbloat upload, seed 123 |
| Algorithms included | All 3 |
| Metric shown | Trace bandwidth, delivered bitrate, buffer level |
| Selection method | Largest single-step throughput drop (1481.3 kbps) |
| Window metrics | QoE diff: 7.42; buffer diff: 2.74s; stall diff: 2.00s |
| Caption text (updated) | Figure 11. Decision-centered analysis: DOCSIS bufferbloat scenario, seed 123, seconds 7-32... QoE difference: 7.42; buffer difference: 2.74s; stall-duration difference: 2.00s |
| Explanation paragraph location | After Figure 11 image (3 paragraphs added) |
| Main conclusion | ML conservatively stays at 707 kbps when others attempt higher bitrate after drop, causing buffer drain |
| Limitation | 7.42 QoE advantage is modest compared to other windows; conservative approach has bitrate cost |
| Explanation complete | YES |
| Manual review needed | NO |

---

## Figure 12 — Decision Window: Video Call Competition, Seed 42

| Field | Detail |
|---|---|
| Chart filename | `charts/final/10_decision_3_competing_video_call_42_panel.png` |
| Figure number | Figure 12 |
| Paper section | Decision-Timeframe Analysis |
| Data source | `charts/data/10_decision_3_competing_video_call_42_panel_data.json` |
| Number of samples | 25 seconds (seconds 38-63) |
| Scenarios included | Video call competition, seed 42 |
| Algorithms included | All 3 |
| Metric shown | Trace bandwidth, delivered bitrate, buffer level |
| Selection method | Largest short-horizon QoE advantage |
| Window metrics | QoE diff: 14.10; buffer diff: 2.08s; stall diff: 14.00s |
| Caption text (updated) | Figure 12. Decision-centered analysis: Video call competition, seed 42, seconds 38-63... QoE difference: 14.10; buffer difference: 2.08s; stall-duration difference: 14.00s |
| Explanation paragraph location | After Figure 12 image (3 paragraphs added) |
| Main conclusion | ML maintains 707 kbps and preserves buffer while Hybrid makes premature upgrade causing collapse |
| Limitation | All algorithms select 707 kbps through most of window; main difference is in buffer levels |
| Explanation complete | YES |
| Manual review needed | NO |

---

## Figure 13 — Decision Window: Video Call Competition, Seed 999

| Field | Detail |
|---|---|
| Chart filename | `charts/final/10_decision_4_competing_video_call_999_panel.png` |
| Figure number | Figure 13 |
| Paper section | Decision-Timeframe Analysis |
| Data source | `charts/data/10_decision_4_competing_video_call_999_panel_data.json` |
| Number of samples | 25 seconds (seconds 51-76) |
| Scenarios included | Video call competition, seed 999 |
| Algorithms included | All 3 |
| Metric shown | Trace bandwidth, delivered bitrate, buffer level |
| Selection method | Lowest buffer pressure point |
| Window metrics | QoE diff: 13.23; buffer diff: 0.13s; stall diff: 14.00s |
| Caption text (updated) | Figure 13. Decision-centered analysis: Video call competition, seed 999, seconds 51-76... QoE difference: 13.23; buffer difference: 0.13s; stall-duration difference: 14.00s. NEEDS MANUAL REVIEW: image not embedded |
| Explanation paragraph location | After Figure 13 caption (3 paragraphs added; no image currently embedded) |
| Main conclusion | ML avoids stall while Hybrid makes aggressive upgrade causing buffer collapse |
| Limitation | Near-zero ML buffer in this window shows limits of conservative strategy under extreme conditions |
| Explanation complete | YES (text), NO (image missing from docx) |
| Manual review needed | YES — Insert PNG from charts/final/ before submission |
