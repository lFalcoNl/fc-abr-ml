# cand15 screen: replacement-aware ML, 18 variants vs 4 comparators in sim15

Sim: sim15 replacement ON, abandon block ON, dash.js 4.7.4 port, qc_delay_s 0.36 for all arms. 486 windows (243 slow + 243 normal, pooled 50/50; rp13 week + rp9 minus every recording of reserve_fresh.json), ML seed = position % 5, cluster bootstrap by recording, B=2000, seed 14050, analysis14 ac375fb6be7619e6 from origin/main (hash-checked against HASHES14.json), default_tests (12 primaries, Holm).

Secondary violations = cells where a comparator is significantly better (95% CI of the ML advantage entirely < 0; startup excluded): pooled secondary metrics (p), slow/normal regime x (primary+secondary) metrics (r), stall-duration p90/p99/max tails (t). Holm column = analysis14.gate() cross-check (informational). Failures = (12 - primaries passed) + secondary violations; ranking = fewest failures, then pooled rebuffer ratio, then VMAF. Variant key `c<repl_scale>_g<guard>_q<qc_s>`; `c0_gnone_q0` is the sw15 baseline.

| rank | variant | primaries | sec. viol. (p/r/t) | Holm gate | rebuf slow | rebuf normal | re-dl/session | up-sw/session | mean VMAF | Yin QoE |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | c0.5_gnone_q0 | 9/12 | 7 (2/5/0) | FAIL (13) | 0.006963 | 5.658e-05 | 3.15 | 1.83 | 90.9 | 3289.8 |
| 2 | c0.5_g8_q0 | 9/12 | 8 (2/6/0) | FAIL (13) | 0.006895 | 9.274e-05 | 3.37 | 1.82 | 90.71 | 3286 |
| 3 | c0.5_gnone_q0.36 | 8/12 | 9 (3/6/0) | FAIL (14) | 0.006219 | 4.017e-05 | 3.21 | 1.6 | 90.64 | 3243.7 |
| 4 | c0.5_g8_q0.36 | 7/12 | 9 (3/6/0) | FAIL (14) | 0.006111 | 4.017e-05 | 3.49 | 1.59 | 90.41 | 3237.6 |
| 5 | c0.5_g12_q0 | 7/12 | 9 (3/6/0) | FAIL (15) | 0.006901 | 5.693e-05 | 3.56 | 1.7 | 90.31 | 3242.9 |
| 6 | c1_gnone_q0 | 8/12 | 13 (4/9/0) | FAIL (17) | 0.004428 | 5.658e-05 | 1.92 | 1.48 | 90.15 | 3191.2 |
| 7 | c0.5_g12_q0.36 | 7/12 | 14 (4/10/0) | FAIL (16) | 0.00643 | 0.0001438 | 3.86 | 1.51 | 90.09 | 3199.6 |
| 8 | c1_g8_q0 | 7/12 | 15 (4/11/0) | FAIL (17) | 0.004288 | 5.658e-05 | 2.22 | 1.5 | 89.94 | 3183.3 |
| 9 | c1_g8_q0.36 | 7/12 | 17 (4/13/0) | FAIL (20) | 0.004101 | 2.79e-05 | 2.35 | 1.27 | 89.03 | 3082.3 |
| 10 | c1_gnone_q0.36 | 7/12 | 17 (4/13/0) | FAIL (20) | 0.004317 | 2.79e-05 | 2.23 | 1.28 | 89.11 | 3078.5 |
| 11 | c1_g12_q0 | 7/12 | 18 (4/14/0) | FAIL (17) | 0.004546 | 0.0001576 | 2.22 | 1.42 | 89.76 | 3143.2 |
| 12 | c1_g12_q0.36 | 6/12 | 21 (5/16/0) | FAIL (21) | 0.004541 | 0.0001289 | 2.65 | 1.24 | 88.72 | 3036.8 |
| 13 | c0_gnone_q0 (sw15) | 6/12 | 46 (18/24/4) | FAIL (44) | 0.02737 | 0.0002631 | 7.34 | 4.2 | 90.37 | 3236.9 |
| 14 | c0_gnone_q0.36 | 6/12 | 47 (16/26/5) | FAIL (38) | 0.02828 | 0.000721 | 7.24 | 3.33 | 90.34 | 3252.5 |
| 15 | c0_g8_q0 | 6/12 | 47 (17/26/4) | FAIL (47) | 0.03165 | 0.000338 | 7.92 | 3.48 | 90.11 | 3218 |
| 16 | c0_g8_q0.36 | 6/12 | 48 (18/26/4) | FAIL (46) | 0.02977 | 0.0004522 | 7.83 | 2.97 | 90.19 | 3245.2 |
| 17 | c0_g12_q0 | 5/12 | 47 (15/25/7) | FAIL (44) | 0.03857 | 0.0002894 | 7.86 | 2.64 | 89.77 | 3146.8 |
| 18 | c0_g12_q0.36 | 5/12 | 52 (17/28/7) | FAIL (42) | 0.03698 | 0.0002258 | 7.99 | 2.35 | 89.86 | 3169.7 |

## Comparators (same sim, same windows)

| arm | rebuf slow | rebuf normal | re-dl/session | up-sw/session | mean VMAF | Yin QoE |
|---|---|---|---|---|---|---|
| dashjs_throughput | 0.009758 | 0.000197 | 7.39 | 3.26 | 90.55 | 3234 |
| dashjs_bola | 0.00575 | 0.0001393 | 14.2 | 3.92 | 85.16 | 2642.9 |
| released_robustmpc | 0.04967 | 0.001098 | 13.6 | 7.72 | 89.94 | 2983.5 |
| released_fugu | 0.07909 | 0.00211 | 5.16 | 7.21 | 91.83 | 3123.6 |

## Best

Variants with all 12 primaries and no secondary violation: none.
Fewest failures: c0.5_gnone_q0 (10), then c0.5_g8_q0 (11), c0.5_gnone_q0.36 (13).

## Primary tests of the top 3 and of sw15

### c0.5_gnone_q0

| comparator | metric | type | reject | Holm p | estimate/advantage |
|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | sup | True | 0.01249 | 55.77 |
| dashjs_throughput | rebuffer_ratio | sup | True | 0.01249 | 0.001468 |
| dashjs_throughput | vmaf_mean | sup | False | 0.1154 | 0.3486 |
| dashjs_bola | yin_qoe_bitrate | sup | True | 0.005997 | 646.9 |
| dashjs_bola | rebuffer_ratio | ni | False | 0.3028 | -0.000565 |
| dashjs_bola | vmaf_mean | sup | True | 0.005997 | 5.74 |
| robustmpc | yin_qoe_bitrate | sup | True | 0.005997 | 306.3 |
| robustmpc | rebuffer_ratio | ni | True | 0.005997 | 0.02188 |
| robustmpc | vmaf_mean | sup | True | 0.005997 | 0.9629 |
| fugu | yin_qoe_bitrate | sup | True | 0.005997 | 166.2 |
| fugu | rebuffer_ratio | sup | True | 0.005997 | 0.03709 |
| fugu | vmaf_mean | sup | False | 1 | -0.9268 |

Secondary violations: pooled:delivered_bitrate_kbps vs fugu (adv -304.3); pooled:vmaf_p5 vs fugu (adv -4.894); normal:vmaf_p5 vs fugu (adv -1.032); slow:vmaf_mean vs fugu (adv -2.732); slow:delivered_bitrate_kbps vs robustmpc (adv -96.66); slow:delivered_bitrate_kbps vs fugu (adv -582.5); slow:vmaf_p5 vs fugu (adv -8.757)

### c0.5_g8_q0

| comparator | metric | type | reject | Holm p | estimate/advantage |
|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | sup | True | 0.01999 | 52.02 |
| dashjs_throughput | rebuffer_ratio | sup | True | 0.02999 | 0.001483 |
| dashjs_throughput | vmaf_mean | sup | False | 0.5037 | 0.157 |
| dashjs_bola | yin_qoe_bitrate | sup | True | 0.005997 | 643.2 |
| dashjs_bola | rebuffer_ratio | ni | False | 0.5037 | -0.0005495 |
| dashjs_bola | vmaf_mean | sup | True | 0.005997 | 5.549 |
| robustmpc | yin_qoe_bitrate | sup | True | 0.005997 | 302.5 |
| robustmpc | rebuffer_ratio | ni | True | 0.005997 | 0.02189 |
| robustmpc | vmaf_mean | sup | True | 0.005997 | 0.7713 |
| fugu | yin_qoe_bitrate | sup | True | 0.005997 | 162.5 |
| fugu | rebuffer_ratio | sup | True | 0.005997 | 0.03711 |
| fugu | vmaf_mean | sup | False | 1 | -1.118 |

Secondary violations: pooled:delivered_bitrate_kbps vs fugu (adv -306.4); pooled:vmaf_p5 vs fugu (adv -5.399); normal:worst_segment_vmaf vs dashjs_throughput (adv -0.4746); normal:vmaf_p5 vs fugu (adv -1.061); slow:vmaf_mean vs fugu (adv -3.082); slow:delivered_bitrate_kbps vs robustmpc (adv -95.7); slow:delivered_bitrate_kbps vs fugu (adv -581.5); slow:vmaf_p5 vs fugu (adv -9.738)

### c0.5_gnone_q0.36

| comparator | metric | type | reject | Holm p | estimate/advantage |
|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | sup | False | 1 | 9.703 |
| dashjs_throughput | rebuffer_ratio | sup | True | 0.005997 | 0.001848 |
| dashjs_throughput | vmaf_mean | sup | False | 1 | 0.08791 |
| dashjs_bola | yin_qoe_bitrate | sup | True | 0.005997 | 600.9 |
| dashjs_bola | rebuffer_ratio | ni | False | 0.09795 | -0.000185 |
| dashjs_bola | vmaf_mean | sup | True | 0.005997 | 5.48 |
| robustmpc | yin_qoe_bitrate | sup | True | 0.005997 | 260.2 |
| robustmpc | rebuffer_ratio | ni | True | 0.005997 | 0.02226 |
| robustmpc | vmaf_mean | sup | True | 0.005997 | 0.7022 |
| fugu | yin_qoe_bitrate | sup | True | 0.005997 | 120.1 |
| fugu | rebuffer_ratio | sup | True | 0.005997 | 0.03747 |
| fugu | vmaf_mean | sup | False | 1 | -1.187 |

Secondary violations: pooled:delivered_bitrate_kbps vs dashjs_throughput (adv -70.41); pooled:delivered_bitrate_kbps vs fugu (adv -364.5); pooled:vmaf_p5 vs fugu (adv -5.202); normal:vmaf_p5 vs fugu (adv -0.889); slow:vmaf_mean vs fugu (adv -3.278); slow:delivered_bitrate_kbps vs dashjs_throughput (adv -125.5); slow:delivered_bitrate_kbps vs robustmpc (adv -210.9); slow:delivered_bitrate_kbps vs fugu (adv -696.7); slow:vmaf_p5 vs fugu (adv -9.514)

### c0_gnone_q0

| comparator | metric | type | reject | Holm p | estimate/advantage |
|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | sup | False | 1 | 2.822 |
| dashjs_throughput | rebuffer_ratio | sup | False | 1 | -0.008838 |
| dashjs_throughput | vmaf_mean | sup | False | 1 | -0.1781 |
| dashjs_bola | yin_qoe_bitrate | sup | True | 0.005997 | 594 |
| dashjs_bola | rebuffer_ratio | ni | False | 1 | -0.01087 |
| dashjs_bola | vmaf_mean | sup | True | 0.005997 | 5.214 |
| robustmpc | yin_qoe_bitrate | sup | True | 0.005997 | 253.3 |
| robustmpc | rebuffer_ratio | ni | True | 0.005997 | 0.01157 |
| robustmpc | vmaf_mean | sup | False | 0.2069 | 0.4362 |
| fugu | yin_qoe_bitrate | sup | True | 0.005997 | 113.3 |
| fugu | rebuffer_ratio | sup | True | 0.005997 | 0.02678 |
| fugu | vmaf_mean | sup | False | 1 | -1.454 |

Secondary violations: pooled:p1203_o46 vs dashjs_throughput (adv -0.1005); pooled:stall_count vs dashjs_throughput (adv -0.4321); pooled:stall_count vs dashjs_bola (adv -0.7305); pooled:stall_duration_s vs dashjs_throughput (adv -0.9412); pooled:stall_duration_s vs dashjs_bola (adv -1.159); pooled:delivered_bitrate_kbps vs fugu (adv -214.8); pooled:switch_count vs dashjs_throughput (adv -0.9259); pooled:switch_magnitude_rungs vs dashjs_throughput (adv -1.537); pooled:switch_magnitude_kbps vs dashjs_throughput (adv -1182); pooled:yin_qoe_vmaf vs dashjs_throughput (adv -2.332); pooled:worst_stall_s vs dashjs_throughput (adv -0.6395); pooled:worst_stall_s vs dashjs_bola (adv -0.7695); pooled:worst_segment_vmaf vs dashjs_throughput (adv -2.725); pooled:vmaf_p5 vs dashjs_throughput (adv -3.406); pooled:vmaf_p5 vs fugu (adv -9.462); pooled:worst_segment_bitrate_kbps vs dashjs_throughput (adv -22.31); pooled:worst_switch_step_rungs vs dashjs_throughput (adv -0.1728); pooled:worst_switch_step_rungs vs robustmpc (adv -0.2737); normal:worst_segment_vmaf vs dashjs_throughput (adv -0.9109); normal:vmaf_p5 vs fugu (adv -1.718); normal:worst_segment_bitrate_kbps vs dashjs_throughput (adv -12.57); slow:rebuffer_ratio vs dashjs_throughput (adv -0.01761); slow:rebuffer_ratio vs dashjs_bola (adv -0.02162); slow:vmaf_mean vs fugu (adv -3.672); slow:p1203_o46 vs dashjs_throughput (adv -0.1887); slow:stall_count vs dashjs_throughput (adv -0.8807); slow:stall_count vs dashjs_bola (adv -1.461); slow:stall_duration_s vs dashjs_throughput (adv -1.876); slow:stall_duration_s vs dashjs_bola (adv -2.305); slow:delivered_bitrate_kbps vs fugu (adv -416.6); slow:switch_count vs dashjs_throughput (adv -1.881); slow:switch_magnitude_rungs vs dashjs_throughput (adv -2.984); slow:switch_magnitude_kbps vs dashjs_throughput (adv -2375); slow:yin_qoe_vmaf vs dashjs_throughput (adv -4.484); slow:worst_stall_s vs dashjs_throughput (adv -1.272); slow:worst_stall_s vs dashjs_bola (adv -1.53); slow:worst_segment_vmaf vs dashjs_throughput (adv -4.539); slow:vmaf_p5 vs dashjs_throughput (adv -6.024); slow:vmaf_p5 vs fugu (adv -17.21); slow:worst_segment_bitrate_kbps vs dashjs_throughput (adv -32.06); slow:worst_switch_step_rungs vs dashjs_throughput (adv -0.3498); slow:worst_switch_step_rungs vs robustmpc (adv -0.6708); tail:stall_duration_s_p90 vs dashjs_throughput (adv -3.018); tail:stall_duration_s_p90 vs dashjs_bola (adv -3.671); tail:stall_duration_s_p99 vs dashjs_bola (adv -11.28); tail:stall_duration_s_max vs dashjs_bola (adv -0.9762)
