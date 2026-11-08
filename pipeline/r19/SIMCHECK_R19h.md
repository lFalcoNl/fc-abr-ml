# R19 simulator development check: r19h vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=7.244 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 7.244 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 28.87 |
| dashjs_throughput:rebuffer_ratio | 7.24 |
| dashjs_throughput:vmaf_mean | 33.65 |
| dashjs_bola:yin_qoe_bitrate | 30.80 |
| dashjs_bola:vmaf_mean | 41.04 |
| robustmpc:yin_qoe_bitrate | 56.51 |
| robustmpc:rebuffer_ratio | 32.79 |
| robustmpc:vmaf_mean | 34.03 |
| fugu:yin_qoe_bitrate | 12.94 |
| fugu:rebuffer_ratio | 38.60 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -46.852 [-60.378, -32.841]
- vmaf_p5 vs fugu: -0.86417 [-1.1006, -0.62372]
- total_bytes vs dashjs_bola: -2.2734e+05 [-4.3327e+05, -31449]
- ssim_db_abs_change vs fugu: -0.016194 [-0.021203, -0.011034]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00051059, z 2.47; fugu:vmaf_mean: advantage 0.30668, z 7.73

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 15.25 | [12.433, 17.98] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | 2.5733e-05 | [-0.00011454, 0.00015272] | 0.0 | 0.6628 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.072712 | [-0.097074, -0.048554] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 15.25 | [12.433, 17.98] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | -0.072712 | [-0.097074, -0.048554] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 15.25 | [12.433, 17.98] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | 2.5733e-05 | [-0.00011454, 0.00015272] | 0.0 | 0.6628 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.072712 | [-0.097074, -0.048554] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 15.25 | [12.433, 17.98] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | 2.5733e-05 | [-0.00011454, 0.00015272] | 0.0 | 0.6628 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 4000,
 "changed_vs_R15": 1549,
 "changed_slow": 152,
 "segment0_abandoned_variant": 111,
 "segment0_abandoned_dashjs_throughput": 111,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [],
 "changed_without_seg0_abandon": 1438,
 "changed_ids_head": [
  0,
  1,
  3,
  5,
  8,
  11,
  12,
  13,
  14,
  15
 ]
}
```

## startup_time_s: ML advantage over dash.js arms (positive = ML starts faster)

| stratum | arm | vs Thr (s) | 95% CI | vs BOLA (s) | 95% CI |
|---|---|---|---|---|---|
| pooled | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| pooled | R15 | -0.0400 | [-0.0579, -0.0249] | -0.0400 | [-0.0579, -0.0249] |
| slow | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| slow | R15 | -0.0805 | [-0.1160, -0.0504] | -0.0805 | [-0.1160, -0.0504] |
| normal | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| normal | R15 | 0.0004 | [0.0000, 0.0010] | 0.0004 | [0.0000, 0.0010] |

Mean startup (s): {"pooled": {"variant": 0.60601066075, "R15": 0.6460436367499999, "dashjs_throughput": 0.60601066075, "dashjs_bola": 0.60601066075}, "slow": {"variant": 1.0707495829999998, "R15": 1.151209446, "dashjs_throughput": 1.0707495829999998, "dashjs_bola": 1.0707495829999998}, "normal": {"variant": 0.1412717385, "R15": 0.1408778275, "dashjs_throughput": 0.1412717385, "dashjs_bola": 0.1412717385}}

## Paired variant - R15, every metric (mean variant - R15; p = one-sided that the variant is worse)

### pooled (n=4000, recordings=3625)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 15.25 | [12.433, 17.98] | 1.0000 |
| rebuffer_ratio | -2.5733e-05 | [-0.00015272, 0.00011454] | 0.6628 |
| vmaf_mean | -0.072712 | [-0.097074, -0.048554] | 0.0001 |
| p1203_o46 | 0.0014076 | [0.00012746, 0.0026421] | 0.9848 |
| stall_count | -0.032 | [-0.051591, -0.015714] | 1.0000 |
| stall_duration_s | 0.004719 | [-0.012995, 0.025284] | 0.3169 |
| startup_time_s | -0.040033 | [-0.057879, -0.024937] | 1.0000 |
| delivered_bitrate_kbps | 12.45 | [9.9187, 14.928] | 1.0000 |
| switch_count | -0.164 | [-0.18334, -0.14489] | 1.0000 |
| switch_magnitude_rungs | -0.04025 | [-0.060614, -0.020504] | 1.0000 |
| switch_magnitude_kbps | -10.999 | [-23.258, 1.3896] | 0.9590 |
| yin_qoe_vmaf | 0.019682 | [-0.026553, 0.063451] | 0.8093 |
| worst_stall_s | 0.0041233 | [-0.0098729, 0.021867] | 0.3253 |
| worst_segment_vmaf | -0.39892 | [-0.51729, -0.28926] | 0.0001 |
| vmaf_p5 | -0.46418 | [-0.62123, -0.31152] | 0.0001 |
| worst_segment_bitrate_kbps | -2.5756 | [-3.4879, -1.7391] | 0.0001 |
| worst_switch_step_rungs | 0.12125 | [0.1082, 0.13431] | 0.0001 |
| redownload_bytes | -1.8565e+05 | [-1.9607e+05, -1.7515e+05] | 1.0000 |
| total_bytes | -38647 | [-67132, -11754] | 0.9980 |
| ssim_db_mean | 0.010049 | [0.0068772, 0.013274] | 1.0000 |
| ssim_db_abs_change | -0.0010807 | [-0.0016721, -0.00047755] | 0.9997 |
| puffer_objective | 0.0092205 | [0.00042667, 0.016938] | 0.9795 |
| ssim_db_switch_part | -0.00038101 | [-0.00091889, 0.00016283] | 0.9158 |

### slow (n=2000, recordings=1693)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 1.1458 | [-3.09, 5.0779] | 0.7193 |
| rebuffer_ratio | -4.7149e-05 | [-0.00029567, 0.00022471] | 0.6546 |
| vmaf_mean | -0.18378 | [-0.22758, -0.14315] | 0.0001 |
| p1203_o46 | -0.0010995 | [-0.0030449, 0.00081534] | 0.1320 |
| stall_count | -0.066 | [-0.10396, -0.035] | 1.0000 |
| stall_duration_s | 0.0098865 | [-0.024445, 0.049441] | 0.3129 |
| startup_time_s | -0.08046 | [-0.116, -0.050395] | 1.0000 |
| delivered_bitrate_kbps | -3.1958 | [-6.8626, -0.030311] | 0.0244 |
| switch_count | -0.089 | [-0.12283, -0.057169] | 1.0000 |
| switch_magnitude_rungs | -0.081 | [-0.12076, -0.0425] | 0.9999 |
| switch_magnitude_kbps | -16.567 | [-38.909, 6.1159] | 0.9232 |
| yin_qoe_vmaf | -0.0091236 | [-0.095172, 0.074645] | 0.4290 |
| worst_stall_s | 0.0089652 | [-0.019066, 0.044088] | 0.3034 |
| worst_segment_vmaf | -0.64057 | [-0.83568, -0.46269] | 0.0001 |
| vmaf_p5 | -0.87496 | [-1.1386, -0.63254] | 0.0001 |
| worst_segment_bitrate_kbps | -3.8133 | [-5.1754, -2.5765] | 0.0001 |
| worst_switch_step_rungs | -0.002 | [-0.01596, 0.011506] | 0.6282 |
| redownload_bytes | -6696 | [-14162, 1124.4] | 0.9536 |
| total_bytes | -48271 | [-93670, -9839.4] | 0.9925 |
| ssim_db_mean | -0.013569 | [-0.018158, -0.0093466] | 0.0001 |
| ssim_db_abs_change | 0.00093829 | [-0.00017183, 0.0020769] | 0.0474 |
| puffer_objective | -0.018443 | [-0.034676, -0.0040873] | 0.0049 |
| ssim_db_switch_part | -0.00075831 | [-0.0018025, 0.00027739] | 0.9206 |

### normal (n=2000, recordings=1953)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 29.355 | [25.706, 32.783] | 1.0000 |
| rebuffer_ratio | -4.3172e-06 | [-1.5391e-05, 2.409e-06] | 0.7682 |
| vmaf_mean | 0.038353 | [0.013941, 0.058063] | 0.9983 |
| p1203_o46 | 0.0039147 | [0.002144, 0.0054314] | 0.9999 |
| stall_count | 0.002 | [0, 0.00501] | 0.1383 |
| stall_duration_s | -0.00044857 | [-0.0015901, 0.00024129] | 0.7682 |
| startup_time_s | 0.00039391 | [1.6666e-05, 0.00097084] | 0.0025 |
| delivered_bitrate_kbps | 28.095 | [24.55, 31.404] | 1.0000 |
| switch_count | -0.239 | [-0.25948, -0.21878] | 1.0000 |
| switch_magnitude_rungs | 0.0005 | [-0.0085, 0.0080362] | 0.4530 |
| switch_magnitude_kbps | -5.43 | [-17.42, 3.1866] | 0.8524 |
| yin_qoe_vmaf | 0.048488 | [0.019667, 0.071655] | 0.9992 |
| worst_stall_s | -0.00071852 | [-0.0023712, 0.00021143] | 0.7682 |
| worst_segment_vmaf | -0.15726 | [-0.29954, -0.047519] | 0.0025 |
| vmaf_p5 | -0.053397 | [-0.24725, 0.098514] | 0.2827 |
| worst_segment_bitrate_kbps | -1.3379 | [-2.6389, -0.31075] | 0.0041 |
| worst_switch_step_rungs | 0.2445 | [0.22445, 0.26527] | 0.0001 |
| redownload_bytes | -3.6461e+05 | [-3.7912e+05, -3.5018e+05] | 1.0000 |
| total_bytes | -29022 | [-67061, 5212.4] | 0.9483 |
| ssim_db_mean | 0.033667 | [0.02926, 0.037729] | 1.0000 |
| ssim_db_abs_change | -0.0030996 | [-0.0034834, -0.0027127] | 1.0000 |
| puffer_objective | 0.036884 | [0.03228, 0.041136] | 1.0000 |
| ssim_db_switch_part | -3.7235e-06 | [-0.0002005, 0.00018749] | 0.5094 |
