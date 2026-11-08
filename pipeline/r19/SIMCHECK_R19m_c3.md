# R19 simulator development check: r19m_c3 vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**FAIL** per the DECISIONS criterion: gate_holds=False, min primary z=6.459 (bar 4.0), 3 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 0 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | False | False |
| all 10 primary z >= 4.0 | min 6.459 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 29.92 |
| dashjs_throughput:rebuffer_ratio | 6.46 |
| dashjs_throughput:vmaf_mean | 34.19 |
| dashjs_bola:yin_qoe_bitrate | 31.73 |
| dashjs_bola:vmaf_mean | 41.61 |
| robustmpc:yin_qoe_bitrate | 58.12 |
| robustmpc:rebuffer_ratio | 32.73 |
| robustmpc:vmaf_mean | 35.60 |
| fugu:yin_qoe_bitrate | 13.22 |
| fugu:rebuffer_ratio | 38.65 |

## analysis14 80-cell cross-check violations

- pooled startup_time_s vs dashjs_throughput: ML advantage -0.04003, p_holm 8.85e-05
- pooled startup_time_s vs dashjs_bola: ML advantage -0.04003, p_holm 8.85e-05
- pooled total_bytes vs dashjs_bola: ML advantage -3.335e+05, p_holm 0.0471

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: False.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -34.715 [-48.203, -20.988]
- vmaf_p5 vs fugu: -0.24878 [-0.43751, -0.055943]
- total_bytes vs dashjs_bola: -3.3346e+05 [-5.4012e+05, -1.3511e+05]
- ssim_db_abs_change vs fugu: -0.015509 [-0.020512, -0.010358]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00040058, z 1.83; fugu:vmaf_mean: advantage 0.43571, z 11.45

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 24.617 | [22.363, 26.841] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | -8.4276e-05 | [-0.0001946, 1.2585e-06] | 0.0 | 0.0276 | 0.2760 | False | 0.2760 | False |  |
| dashjs_throughput | vmaf_mean | 0.056313 | [0.051064, 0.061741] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 24.617 | [22.363, 26.841] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | 0.056313 | [0.051064, 0.061741] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 24.617 | [22.363, 26.841] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | -8.4276e-05 | [-0.0001946, 1.2585e-06] | 0.0 | 0.0276 | 0.2760 | False | 0.2760 | False |  |
| robustmpc | vmaf_mean | 0.056313 | [0.051064, 0.061741] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 24.617 | [22.363, 26.841] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | -8.4276e-05 | [-0.0001946, 1.2585e-06] | 0.0 | 0.0276 | 0.2760 | False | 0.2760 | False |  |

## Windows

```
{
 "windows": 4000,
 "changed_vs_R15": 1680,
 "changed_slow": 81,
 "segment0_abandoned_variant": 0,
 "segment0_abandoned_dashjs_throughput": 111,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [
  66,
  111,
  123,
  125,
  164,
  187,
  191,
  237,
  256,
  273,
  274,
  292,
  338,
  352,
  370,
  424,
  469,
  495,
  519,
  577
 ],
 "changed_without_seg0_abandon": 1680,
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
| pooled | variant | -0.0400 | [-0.0579, -0.0249] | -0.0400 | [-0.0579, -0.0249] |
| pooled | R15 | -0.0400 | [-0.0579, -0.0249] | -0.0400 | [-0.0579, -0.0249] |
| slow | variant | -0.0805 | [-0.1160, -0.0504] | -0.0805 | [-0.1160, -0.0504] |
| slow | R15 | -0.0805 | [-0.1160, -0.0504] | -0.0805 | [-0.1160, -0.0504] |
| normal | variant | 0.0004 | [0.0000, 0.0010] | 0.0004 | [0.0000, 0.0010] |
| normal | R15 | 0.0004 | [0.0000, 0.0010] | 0.0004 | [0.0000, 0.0010] |

Mean startup (s): {"pooled": {"variant": 0.6460436367499999, "R15": 0.6460436367499999, "dashjs_throughput": 0.60601066075, "dashjs_bola": 0.60601066075}, "slow": {"variant": 1.151209446, "R15": 1.151209446, "dashjs_throughput": 1.0707495829999998, "dashjs_bola": 1.0707495829999998}, "normal": {"variant": 0.1408778275, "R15": 0.1408778275, "dashjs_throughput": 0.1412717385, "dashjs_bola": 0.1412717385}}

## Paired variant - R15, every metric (mean variant - R15; p = one-sided that the variant is worse)

### pooled (n=4000, recordings=3625)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 24.617 | [22.363, 26.841] | 1.0000 |
| rebuffer_ratio | 8.4276e-05 | [-1.2585e-06, 0.0001946] | 0.0276 |
| vmaf_mean | 0.056313 | [0.051064, 0.061741] | 1.0000 |
| p1203_o46 | 0.0039594 | [0.0029564, 0.0048486] | 1.0000 |
| stall_count | 0.00575 | [0.0014936, 0.010911] | 0.0024 |
| stall_duration_s | 0.011298 | [-8.9579e-05, 0.026302] | 0.0262 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 24.587 | [22.54, 26.611] | 1.0000 |
| switch_count | -0.178 | [-0.1928, -0.16387] | 1.0000 |
| switch_magnitude_rungs | 0.01075 | [0.0010043, 0.0215] | 0.0171 |
| switch_magnitude_kbps | 11.406 | [-0.51739, 24.219] | 0.0304 |
| yin_qoe_vmaf | 0.041615 | [0.012528, 0.064017] | 0.9961 |
| worst_stall_s | 0.0079428 | [-0.0038725, 0.024709] | 0.1416 |
| worst_segment_vmaf | -0.0025188 | [-0.0075075, 0] | 0.1321 |
| vmaf_p5 | 0.15121 | [0.13325, 0.16947] | 1.0000 |
| worst_segment_bitrate_kbps | 0.013197 | [-0.12419, 0.15807] | 0.5751 |
| worst_switch_step_rungs | 0.1885 | [0.17463, 0.20257] | 0.0001 |
| redownload_bytes | -2.2412e+05 | [-2.3466e+05, -2.1369e+05] | 1.0000 |
| total_bytes | 67475 | [47380, 87204] | 0.0001 |
| ssim_db_mean | 0.029482 | [0.027224, 0.031763] | 1.0000 |
| ssim_db_abs_change | -0.0017661 | [-0.0020707, -0.0014337] | 1.0000 |
| puffer_objective | 0.026694 | [0.020359, 0.031718] | 1.0000 |
| ssim_db_switch_part | 0.00078799 | [0.00052624, 0.0010898] | 0.0001 |

### slow (n=2000, recordings=1693)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 2.3394 | [-0.36303, 4.6466] | 0.9580 |
| rebuffer_ratio | 0.00016644 | [-2.8561e-06, 0.00039293] | 0.0278 |
| vmaf_mean | 0.011548 | [0.0064362, 0.017858] | 1.0000 |
| p1203_o46 | -0.00070846 | [-0.0024063, 0.0006555] | 0.1838 |
| stall_count | 0.008 | [0, 0.018009] | 0.0255 |
| stall_duration_s | 0.022395 | [-6.7098e-05, 0.05328] | 0.0262 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 3.8026 | [1.6958, 5.5745] | 0.9997 |
| switch_count | -0.0245 | [-0.037129, -0.011483] | 1.0000 |
| switch_magnitude_rungs | 0.0155 | [-0.0014815, 0.034743] | 0.0370 |
| switch_magnitude_kbps | 13.383 | [-5.1921, 34.5] | 0.0836 |
| yin_qoe_vmaf | -0.034002 | [-0.092478, 0.009671] | 0.0796 |
| worst_stall_s | 0.016115 | [-0.0075817, 0.048729] | 0.1324 |
| worst_segment_vmaf | -0.0050375 | [-0.014867, 0] | 0.1379 |
| vmaf_p5 | 0.029376 | [0.012378, 0.048171] | 0.9999 |
| worst_segment_bitrate_kbps | -0.074138 | [-0.29125, 0.066643] | 0.2324 |
| worst_switch_step_rungs | 0.0325 | [0.023677, 0.042121] | 0.0001 |
| redownload_bytes | -25336 | [-31971, -19046] | 1.0000 |
| total_bytes | 15690 | [-8486.3, 34044] | 0.0847 |
| ssim_db_mean | 0.0049118 | [0.003013, 0.0067291] | 1.0000 |
| ssim_db_abs_change | 0.00031028 | [-0.00011944, 0.00084661] | 0.0939 |
| puffer_objective | -0.0043502 | [-0.016372, 0.0046405] | 0.2189 |
| ssim_db_switch_part | 0.00076826 | [0.00034025, 0.0013216] | 0.0001 |

### normal (n=2000, recordings=1953)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 46.894 | [43.516, 50.311] | 1.0000 |
| rebuffer_ratio | 2.1149e-06 | [-1.3686e-05, 1.8493e-05] | 0.3629 |
| vmaf_mean | 0.10108 | [0.092926, 0.10946] | 1.0000 |
| p1203_o46 | 0.0086272 | [0.0074388, 0.0097136] | 1.0000 |
| stall_count | 0.0035 | [0.000499, 0.0074925] | 0.0203 |
| stall_duration_s | 0.00020118 | [-0.00142, 0.0018688] | 0.3638 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 45.371 | [42.116, 48.663] | 1.0000 |
| switch_count | -0.3315 | [-0.35471, -0.30846] | 1.0000 |
| switch_magnitude_rungs | 0.006 | [-0.004008, 0.016865] | 0.1413 |
| switch_magnitude_kbps | 9.43 | [-4.9351, 24.851] | 0.0989 |
| yin_qoe_vmaf | 0.11723 | [0.10735, 0.12718] | 1.0000 |
| worst_stall_s | -0.00022949 | [-0.0022312, 0.0012994] | 0.5461 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.27305 | [0.24444, 0.30237] | 1.0000 |
| worst_segment_bitrate_kbps | 0.10053 | [0, 0.30281] | 1.0000 |
| worst_switch_step_rungs | 0.3445 | [0.32138, 0.3675] | 0.0001 |
| redownload_bytes | -4.2289e+05 | [-4.3726e+05, -4.088e+05] | 1.0000 |
| total_bytes | 1.1926e+05 | [86593, 1.5118e+05] | 0.0001 |
| ssim_db_mean | 0.054053 | [0.050316, 0.05782] | 1.0000 |
| ssim_db_abs_change | -0.0038425 | [-0.0042393, -0.0034415] | 1.0000 |
| puffer_objective | 0.057738 | [0.053688, 0.061783] | 1.0000 |
| ssim_db_switch_part | 0.00080772 | [0.00054391, 0.0010789] | 0.0001 |
