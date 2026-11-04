### T1. Stalls per arm (per session; official CTA-2066 = all waiting->playing; true = buffer_s < 1 at waiting)

| arm | windows | stall count (official) | stall s (official) | true stalls | true stall s | hiccup s | sessions with a true stall | slow: true s | normal: true s |
|---|---|---|---|---|---|---|---|---|---|
| ml | 235 | 1.277 | 1.437 | 1.068 | 1.397 | 0.039 | 0.413 | 2.817 | 0.014 |
| dashjs_throughput | 235 | 0.791 | 0.564 | 0.566 | 0.526 | 0.038 | 0.251 | 1.065 | 0.002 |
| dashjs_bola | 235 | 0.515 | 0.479 | 0.464 | 0.477 | 0.002 | 0.268 | 0.966 | 0.000 |
| robustmpc | 235 | 1.511 | 2.127 | 1.426 | 2.115 | 0.011 | 0.404 | 4.285 | 0.000 |
| fugu | 235 | 3.366 | 3.690 | 3.149 | 3.637 | 0.052 | 0.434 | 7.362 | 0.006 |

### T2. Requests: buffer at request, rung vs throughput, fast-switch replacement

| arm | B0 median (s) | B0 p10 (s) | share requests with B0<4 s | rung bitrate / last-segment thr, median | share >1 | rung bitrate / dash.js safe thr (0.9 x window), median | share >1 | mean rung | share rung > ThroughputRule | replacements/session | replacement byte share | replacement time share | share first requests after gap>1 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ml | 18.0 | 3.4 | 0.148 | 0.286 | 0.022 | 0.239 | 0.008 | 5.50 | 0.016 | 8.29 | 0.088 | 0.210 | 0.408 |
| dashjs_throughput | 16.6 | 3.3 | 0.133 | 0.289 | 0.018 | 0.241 | 0.002 | 5.45 | 0.000 | 8.97 | 0.095 | 0.225 | 0.419 |
| dashjs_bola | 16.7 | 3.4 | 0.129 | 0.276 | 0.019 | 0.223 | 0.004 | 5.34 | 0.004 | 10.77 | 0.094 | 0.235 | 0.419 |
| robustmpc | 11.7 | 2.9 | 0.155 | 0.262 | 0.018 | 0.205 | 0.012 | 5.03 | 0.018 | 18.58 | 0.182 | 0.303 | 0.265 |
| fugu | 13.3 | 2.3 | 0.281 | 0.325 | 0.053 | 0.273 | 0.032 | 5.75 | 0.048 | 6.30 | 0.069 | 0.171 | 0.274 |

Slow windows only (where the stalls are):

| arm | B0 median (s) | share requests with B0<4 s | share rung > ThroughputRule | mean rung | rung bitrate / dash.js safe thr, median | share >1 |
|---|---|---|---|---|---|---|
| ml | 5.7 | 0.285 | 0.034 | 3.88 | 0.549 | 0.017 |
| dashjs_throughput | 7.2 | 0.247 | 0.000 | 3.76 | 0.448 | 0.004 |
| dashjs_bola | 7.2 | 0.240 | 0.009 | 3.49 | 0.430 | 0.008 |
| robustmpc | 5.7 | 0.303 | 0.039 | 3.39 | 0.426 | 0.026 |
| fugu | 3.6 | 0.585 | 0.102 | 4.44 | 0.620 | 0.067 |

### T3. Up-switch bursts (consecutive replacement downloads after an up-switch)

| arm | bursts/session | P(true stall within burst+4 s) | segments replaced | burst time (s) | median buffer at burst | share bursts with new rung > ThroughputRule rung | P(stall) if rung > rT | P(stall) if rung <= rT |
|---|---|---|---|---|---|---|---|---|
| ml | 4.05 | 0.207 | 2.05 | 2.99 | 5.2 | 0.221 | 0.438 | 0.142 |
| dashjs_throughput | 3.03 | 0.111 | 2.96 | 4.32 | 7.9 | 0.000 | - | 0.111 |
| dashjs_bola | 3.16 | 0.098 | 3.41 | 4.39 | 7.1 | 0.000 | - | 0.098 |
| robustmpc | 6.86 | 0.166 | 2.71 | 2.57 | 6.5 | 0.111 | 0.715 | 0.097 |
| fugu | 5.09 | 0.439 | 1.24 | 2.03 | 3.7 | 0.425 | 0.607 | 0.314 |

T3b. P(stall) per burst by new-rung bitrate / dash.js safe throughput (n in brackets):

| arm | <0.5 | 0.5-0.7 | 0.7-0.9 | 0.9-1.0 | >1.0 |
|---|---|---|---|---|---|
| ml | 0.02 (124) | 0.09 (275) | 0.23 (323) | 0.35 (117) | 0.48 (113) |
| dashjs_throughput | 0.02 (109) | 0.12 (216) | 0.14 (329) | 0.05 (59) | - (0) |
| dashjs_bola | 0.05 (206) | 0.07 (208) | 0.16 (281) | 0.11 (47) | - (0) |
| robustmpc | 0.01 (880) | 0.10 (298) | 0.37 (238) | 0.69 (96) | 0.74 (99) |

### T4. Attribution of true-stall seconds per session (ordered rules, see d2_stalls.py docstring)


all windows

| arm | true stall s/session | replacement | abandon_refetch | over_prediction | aggressive | missed_abandon | other |
|---|---|---|---|---|---|---|---|
| ml | 1.397 | 1.112 (218) | 0.053 (2) | 0.066 (9) | 0.022 (1) | 0.000 (0) | 0.145 (21) |
| dashjs_throughput | 0.526 | 0.307 (95) | 0.090 (6) | 0.000 (0) | 0.000 (0) | 0.000 (0) | 0.129 (32) |
| dashjs_bola | 0.477 | 0.299 (79) | 0.054 (3) | 0.000 (0) | 0.000 (0) | 0.000 (0) | 0.124 (27) |

slow windows

| arm | true stall s/session | replacement | abandon_refetch | over_prediction | aggressive | missed_abandon | other |
|---|---|---|---|---|---|---|---|
| ml | 2.817 | 2.238 (215) | 0.107 (2) | 0.134 (9) | 0.044 (1) | 0.000 (0) | 0.294 (21) |
| dashjs_throughput | 1.065 | 0.620 (94) | 0.182 (6) | 0.000 (0) | 0.000 (0) | 0.000 (0) | 0.262 (32) |
| dashjs_bola | 0.966 | 0.605 (79) | 0.109 (3) | 0.000 (0) | 0.000 (0) | 0.000 (0) | 0.251 (27) |

normal windows

| arm | true stall s/session | replacement | abandon_refetch | over_prediction | aggressive | missed_abandon | other |
|---|---|---|---|---|---|---|---|
| ml | 0.014 | 0.014 (3) | 0.000 (0) | 0.000 (0) | 0.000 (0) | 0.000 (0) | 0.000 (0) |
| dashjs_throughput | 0.002 | 0.002 (1) | 0.000 (0) | 0.000 (0) | 0.000 (0) | 0.000 (0) | 0.000 (0) |
| dashjs_bola | 0.000 | 0.000 (0) | 0.000 (0) | 0.000 (0) | 0.000 (0) | 0.000 (0) | 0.000 (0) |

Cell = stall seconds per session (number of stalls).

Within `replacement`: sub-split by the up-switch that triggered the burst (s/session):

| arm | trigger rung > ThroughputRule rung | trigger rung <= ThroughputRule rung |
|---|---|---|
| ml | 0.629 | 0.483 |
| dashjs_throughput | 0.000 | 0.307 |
| dashjs_bola | 0.000 | 0.299 |

Excess ML minus ThroughputRule by cause (s/session, all windows):

| cause | ML | ThroughputRule | BOLA | ML - Thr | ML - BOLA |
|---|---|---|---|---|---|
| replacement | 1.112 | 0.307 | 0.299 | 0.805 | 0.813 |
| abandon_refetch | 0.053 | 0.090 | 0.054 | -0.037 | -0.001 |
| over_prediction | 0.066 | 0.000 | 0.000 | 0.066 | 0.066 |
| aggressive | 0.022 | 0.000 | 0.000 | 0.022 | 0.022 |
| missed_abandon | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| other | 0.145 | 0.129 | 0.124 | 0.016 | 0.021 |
| total | 1.397 | 0.526 | 0.477 | 0.871 | 0.921 |

Non-exclusive flags (stall seconds per session on stalls that carry the flag):

| flag | ML | ThroughputRule | BOLA |
|---|---|---|---|
| stall_follows_upswitch_replacement | 1.164 | 0.336 | 0.315 |
| replacement_time_before_ge_1s | 1.163 | 0.355 | 0.319 |
| forecast_fits (P10 or arm estimate <= B0 < D) | 0.082 | 0.000 | 0.000 |
| rung_above_ThroughputRule | 0.620 | 0.000 | 0.000 |
| rung_above_ThroughputRule_and_lower_fits | 0.620 | 0.000 | 0.000 |
| rung0_would_fit | 1.297 | 0.526 | 0.477 |
| gap_before_gt_1s | 0.276 | 0.194 | 0.186 |
| replacement_s with 5 s window | 0.990 | 0.212 | 0.189 |
| replacement_s with 10 s window (used) | 1.112 | 0.307 | 0.299 |
| replacement_s with 20 s window | 1.155 | 0.366 | 0.333 |
| G_rep_10s_stalls_with_G_ge_dur (all-or-nothing) | 1.032 | 0.247 | 0.271 |
| abandon_within_8s_before_stall | 0.146 | 0.215 | 0.170 |
| abandon_happened_on_culprit_index | 0.243 | 0.189 | 0.186 |

### T5. Abandonment

| arm | abandons/session | median buffer at abandon (s) | median elapsed at abandon (s) | median delay abandon->refetch request (s) | share refetch delay > 3 s | share followed by a true stall within 8 s |
|---|---|---|---|---|---|---|
| ml | 0.302 | 1.28 | 1.04 | 0.87 | 0.099 | 0.352 |
| dashjs_throughput | 0.409 | 5.44 | - | 0.87 | 0.085 | 0.208 |
| dashjs_bola | 0.255 | 6.01 | - | 0.99 | 0.069 | 0.267 |

### T6. ML planner forecast vs actual download time (first downloads, k>=2, replayed rung == logged rung)

Replay parity (rung replayed == rung logged): 13121/13909 = 0.9433. P50 = rtt + size/(median capacity forecast of the next segment), P10 = same with the 0.1 capacity quantile. Error = actual download time D - P50.

| gap since previous request | n | mean D (s) | mean P50 (s) | mean error D-P50 (s) | median D/P50 | p90 D/P50 | share D > 1.5 P50 | share D > P10 (nominal ~0.10) | share D > buffer |
|---|---|---|---|---|---|---|---|---|---|
| <0.05s (back-to-back) | 5912 | 1.012 | 0.966 | 0.046 | 0.993 | 1.333 | 0.064 | 0.145 | 0.0025 |
| 0.05-1s | 1039 | 0.993 | 0.922 | 0.071 | 0.996 | 1.455 | 0.088 | 0.156 | 0.0048 |
| 1-3s (buffer at target: paced/idle) | 5386 | 0.448 | 0.359 | 0.089 | 1.004 | 2.123 | 0.182 | 0.234 | 0.0000 |
| >3s (long idle) | 4 | 0.921 | 1.610 | -0.689 | 0.318 | 7.730 | 0.250 | 0.250 | 0.0000 |

Slow windows only:

| gap | n | mean error (s) | median D/P50 | p90 D/P50 | share D > P10 | share D > buffer |
|---|---|---|---|---|---|---|
| <0.05s (back-to-back) | 3900 | 0.057 | 0.998 | 1.337 | 0.168 | 0.0038 |
| 0.05-1s | 664 | 0.086 | 1.000 | 1.353 | 0.166 | 0.0075 |
| 1-3s (buffer at target: paced/idle) | 355 | 0.375 | 1.029 | 2.339 | 0.301 | 0.0000 |
| >3s (long idle) | 3 | -1.565 | 0.298 | 0.330 | 0.000 | 0.0000 |

Downloads that were the culprit of a true stall vs all other first downloads:

| group | n | median D/P50 | mean D-P50 (s) | share D > P10 | median gap before (s) | median buffer at request (s) | median planner p_stall of chosen rung |
|---|---|---|---|---|---|---|---|
| culprit_of_true_stall | 157 | 1.081 | 0.396 | 0.401 | 0.005 | 6.9 | 0.0045 |
| other_first_downloads | 12184 | 0.996 | 0.062 | 0.182 | 0.069 | 25.9 | 0.0001 |

### T7. Largest ML true stalls (attributed)

| window i | t_wait (s) | stall (s) | cause | why | culprit idx | rung | MB | dl (s) | B0 (s) | gap before (s) | replacement s in prior 10 s | rung ThroughputRule | P10 (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4563 | 117.7 | 10.50 | other | culprit_is_replacement rep_share=0.32 rest=other:no_forecast | 44 | 3 | 0.19 | 10.37 | 10.5 | 0.00 | 10.0 | 3 | - |
| 2347 | 99.6 | 8.41 | replacement | culprit_is_replacement rep_share=0.61 rest=aggressive:higher_than_ThroughputRule_and_lower_fits | 36 | 2 | 0.23 | 3.59 | 3.7 | 0.00 | 8.9 | 1 | - |
| 3476 | 38.5 | 6.82 | abandon_refetch | rep_share=0.00 rest=abandon_refetch:abandoned at buffer 8.184 | 9 | 0 | 0.03 | 0.40 | 10.1 | 16.45 | 0.0 | 7 | - |
| 579 | 103.7 | 6.72 | replacement | culprit_is_replacement rep_share=0.90 rest=aggressive:higher_than_ThroughputRule_and_lower_fits | 40 | 4 | 0.52 | 2.68 | 2.8 | 0.00 | 9.2 | 3 | - |
| 4004 | 60.4 | 6.72 | replacement | rep_share=1.00 rest=abandon_refetch:abandoned at buffer 0.087 | 19 | 0 | 0.04 | 0.60 | 4.0 | 6.30 | 6.7 | 6 | - |
| 4412 | 69.6 | 6.46 | other | rep_share=0.00 rest=other:no_forecast | 25 | 6 | 1.43 | 18.18 | 21.9 | 10.10 | 0.0 | 7 | - |
| 1177 | 68.8 | 5.65 | replacement | culprit_is_replacement rep_share=1.00 rest=aggressive:higher_than_ThroughputRule_and_lower_fits | 22 | 3 | 0.31 | 3.21 | 3.3 | 0.00 | 8.4 | 2 | - |
| 4231 | 37.0 | 5.64 | abandon_refetch | rep_share=0.00 rest=abandon_refetch:abandoned at buffer 4.85 | 8 | 0 | 0.02 | 0.46 | 5.6 | 10.68 | 0.0 | 7 | - |
| 2273 | 57.0 | 5.38 | replacement | culprit_is_replacement rep_share=0.80 rest=aggressive:higher_than_ThroughputRule_and_lower_fits | 17 | 4 | 0.63 | 3.13 | 3.3 | 0.00 | 6.7 | 3 | - |
| 213 | 21.6 | 4.71 | over_prediction | rep_share=0.00 rest=over_prediction:forecast_fits | 1 | 7 | 1.48 | 6.52 | 2 | 0.08 | 0.0 | 7 | 0.26 |
| 4004 | 103.2 | 4.70 | replacement | culprit_is_replacement rep_share=1.00 rest=other:no_forecast | 36 | 7 | 1.80 | 5.19 | 5.3 | 0.52 | 6.2 | 7 | - |
| 103 | 104.7 | 4.36 | replacement | culprit_is_replacement rep_share=1.00 rest=aggressive:higher_than_ThroughputRule_and_lower_fits | 41 | 5 | 0.76 | 2.43 | 2.5 | 0.00 | 10.0 | 4 | - |
| 1911 | 59.8 | 4.05 | replacement | culprit_is_replacement rep_share=1.00 rest=aggressive:higher_than_ThroughputRule_and_lower_fits | 18 | 4 | 0.51 | 2.79 | 2.9 | 0.00 | 9.3 | 3 | - |
| 2167 | 104.2 | 3.77 | replacement | culprit_is_replacement rep_share=1.00 rest=aggressive:higher_than_ThroughputRule_and_lower_fits | 40 | 4 | 0.52 | 2.36 | 2.5 | 0.00 | 9.4 | 3 | - |
| 4582 | 96.3 | 3.74 | replacement | culprit_is_replacement rep_share=1.00 rest=aggressive:higher_than_ThroughputRule_and_lower_fits | 37 | 6 | 1.08 | 2.12 | 2.2 | 0.01 | 8.8 | 5 | - |
| 4412 | 84.0 | 3.65 | over_prediction | rep_share=0.00 rest=over_prediction:forecast_fits | 28 | 0 | 0.04 | 5.35 | 2.1 | 0.25 | 0.0 | 7 | 1.07 |
| 561 | 95.9 | 3.47 | replacement | culprit_is_replacement rep_share=1.00 rest=other:no_forecast | 36 | 6 | 1.40 | 4.49 | 4.6 | 0.01 | 9.0 | 6 | - |
| 1087 | 110.1 | 3.44 | replacement | culprit_is_replacement rep_share=1.00 rest=aggressive:higher_than_ThroughputRule_and_lower_fits | 42 | 4 | 0.38 | 1.67 | 1.8 | 0.00 | 10.0 | 3 | - |
| 1177 | 102.4 | 3.29 | replacement | culprit_is_replacement rep_share=1.00 rest=aggressive:higher_than_ThroughputRule_and_lower_fits | 36 | 2 | 0.23 | 2.32 | 2.4 | 0.00 | 8.3 | 1 | - |
| 2519 | 65.4 | 3.15 | replacement | rep_share=1.00 rest=abandon_refetch:abandoned at buffer 0.93 | 22 | 0 | 0.04 | 0.93 | 6.3 | 4.05 | 3.8 | 7 | - |
| 1301 | 67.7 | 3.09 | replacement | culprit_is_replacement rep_share=1.00 rest=aggressive:higher_than_ThroughputRule_and_lower_fits | 22 | 6 | 1.27 | 2.52 | 2.6 | 0.00 | 9.0 | 5 | - |
| 795 | 98.1 | 3.00 | replacement | culprit_is_replacement rep_share=1.00 rest=other:no_forecast | 36 | 3 | 0.35 | 4.92 | 5.0 | 0.00 | 6.0 | 3 | - |
| 3759 | 98.5 | 2.99 | replacement | rep_share=1.00 rest=abandon_refetch:abandoned at buffer 0.089 | 39 | 0 | 0.04 | 0.37 | 3.1 | 2.66 | 4.4 | 7 | - |
| 3641 | 118.1 | 2.98 | other | rep_share=0.00 rest=other:unavoidable_rung0_does_not_fit | 41 | 0 | 0.04 | 4.94 | 2.1 | 0.03 | 0.0 | 0 | 4.26 |
| 1919 | 92.6 | 2.87 | replacement | culprit_is_replacement rep_share=1.00 rest=other:no_forecast | 34 | 5 | 0.76 | 2.74 | 2.8 | 0.00 | 8.1 | 5 | - |
