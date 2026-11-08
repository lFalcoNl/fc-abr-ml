# R19 simulator development check: r19d_f15 vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=6.719 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 6.719 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 20.76 |
| dashjs_throughput:rebuffer_ratio | 6.72 |
| dashjs_throughput:vmaf_mean | 23.83 |
| dashjs_bola:yin_qoe_bitrate | 22.28 |
| dashjs_bola:vmaf_mean | 30.03 |
| robustmpc:yin_qoe_bitrate | 39.28 |
| robustmpc:rebuffer_ratio | 22.22 |
| robustmpc:vmaf_mean | 24.44 |
| fugu:yin_qoe_bitrate | 8.48 |
| fugu:rebuffer_ratio | 27.52 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -62.104 [-81.49, -43.55]
- vmaf_p5 vs fugu: -0.86059 [-1.1728, -0.55589]
- total_bytes vs dashjs_bola: -3.2138e+05 [-6.0212e+05, -48099]
- ssim_db_abs_change vs fugu: -0.019177 [-0.026031, -0.011724]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00064276, z 2.32; fugu:vmaf_mean: advantage 0.2647, z 4.68

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 4.3375 | [1.2576, 7.0162] | 0.0 | 0.9946 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | 4.7186e-05 | [-0.00010351, 0.00020147] | 0.0 | 0.7379 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.083538 | [-0.11307, -0.055415] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 4.3375 | [1.2576, 7.0162] | 0.0 | 0.9946 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | -0.083538 | [-0.11307, -0.055415] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 4.3375 | [1.2576, 7.0162] | 0.0 | 0.9946 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | 4.7186e-05 | [-0.00010351, 0.00020147] | 0.0 | 0.7379 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.083538 | [-0.11307, -0.055415] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 4.3375 | [1.2576, 7.0162] | 0.0 | 0.9946 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | 4.7186e-05 | [-0.00010351, 0.00020147] | 0.0 | 0.7379 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 149,
 "changed_slow": 65,
 "segment0_abandoned_variant": 57,
 "segment0_abandoned_dashjs_throughput": 57,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [],
 "changed_without_seg0_abandon": 92,
 "changed_ids_head": [
  66,
  102,
  106,
  164,
  196,
  198,
  202,
  220,
  256,
  274
 ]
}
```

## startup_time_s: ML advantage over dash.js arms (positive = ML starts faster)

| stratum | arm | vs Thr (s) | 95% CI | vs BOLA (s) | 95% CI |
|---|---|---|---|---|---|
| pooled | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| pooled | R15 | -0.0359 | [-0.0542, -0.0196] | -0.0359 | [-0.0542, -0.0196] |
| slow | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| slow | R15 | -0.0724 | [-0.1095, -0.0394] | -0.0724 | [-0.1095, -0.0394] |
| normal | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| normal | R15 | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |

Mean startup (s): {"pooled": {"variant": 0.6226578875000001, "R15": 0.6585632845, "dashjs_throughput": 0.6226578875000001, "dashjs_bola": 0.6226578875000001}, "slow": {"variant": 1.1103821844758064, "R15": 1.1827746159274193, "dashjs_throughput": 1.1103821844758064, "dashjs_bola": 1.1103821844758064}, "normal": {"variant": 0.14267524603174603, "R15": 0.14267276785714283, "dashjs_throughput": 0.14267524603174603, "dashjs_bola": 0.14267524603174603}}

## Paired variant - R15, every metric (mean variant - R15; p = one-sided that the variant is worse)

### pooled (n=2000, recordings=1894)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 4.3375 | [1.2576, 7.0162] | 0.9946 |
| rebuffer_ratio | -4.7186e-05 | [-0.00020147, 0.00010351] | 0.7379 |
| vmaf_mean | -0.083538 | [-0.11307, -0.055415] | 0.0001 |
| p1203_o46 | -0.00031593 | [-0.0017032, 0.0009713] | 0.3237 |
| stall_count | -0.031 | [-0.063222, -0.008024] | 0.9996 |
| stall_duration_s | -0.0036997 | [-0.021273, 0.013221] | 0.6720 |
| startup_time_s | -0.035905 | [-0.054223, -0.019566] | 1.0000 |
| delivered_bitrate_kbps | 1.7343 | [-1.2416, 4.1332] | 0.8914 |
| switch_count | -0.0725 | [-0.099252, -0.048937] | 1.0000 |
| switch_magnitude_rungs | -0.052 | [-0.080323, -0.027175] | 1.0000 |
| switch_magnitude_kbps | -12.79 | [-23.541, -2.8023] | 0.9941 |
| yin_qoe_vmaf | 0.019366 | [-0.034797, 0.073249] | 0.7661 |
| worst_stall_s | -0.0021549 | [-0.015032, 0.012337] | 0.6434 |
| worst_segment_vmaf | -0.3008 | [-0.43116, -0.18587] | 0.0001 |
| vmaf_p5 | -0.41002 | [-0.60131, -0.24227] | 0.0001 |
| worst_segment_bitrate_kbps | -1.7221 | [-2.7026, -0.90222] | 0.0001 |
| worst_switch_step_rungs | 0.02 | [0.0080401, 0.031723] | 0.0004 |
| redownload_bytes | -17795 | [-25146, -10100] | 1.0000 |
| total_bytes | 1175.6 | [-35708, 29537] | 0.4306 |
| ssim_db_mean | -0.0029887 | [-0.0065623, 0.00021043] | 0.0345 |
| ssim_db_abs_change | -0.00041336 | [-0.0011405, 0.00031118] | 0.8666 |
| puffer_objective | -0.0011038 | [-0.0083929, 0.0059302] | 0.3793 |
| ssim_db_switch_part | -0.00084824 | [-0.0015617, -0.00018101] | 0.9958 |

### slow (n=992, recordings=908)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 1.4469 | [-4.2522, 6.1168] | 0.7274 |
| rebuffer_ratio | -0.0001145 | [-0.00042112, 0.00018832] | 0.7841 |
| vmaf_mean | -0.17658 | [-0.23468, -0.12345] | 0.0001 |
| p1203_o46 | -0.0014463 | [-0.0038172, 0.00080746] | 0.1103 |
| stall_count | -0.063508 | [-0.12675, -0.017137] | 0.9996 |
| stall_duration_s | -0.0094335 | [-0.04399, 0.024158] | 0.7167 |
| startup_time_s | -0.072392 | [-0.1095, -0.039449] | 1.0000 |
| delivered_bitrate_kbps | -3.679 | [-9.1294, 0.25825] | 0.0361 |
| switch_count | -0.086694 | [-0.13678, -0.042042] | 1.0000 |
| switch_magnitude_rungs | -0.10484 | [-0.16156, -0.054026] | 1.0000 |
| switch_magnitude_kbps | -24.36 | [-45.391, -4.2309] | 0.9906 |
| yin_qoe_vmaf | 0.031289 | [-0.07407, 0.14121] | 0.7197 |
| worst_stall_s | -0.006319 | [-0.032093, 0.021997] | 0.6991 |
| worst_segment_vmaf | -0.55112 | [-0.7875, -0.34225] | 0.0001 |
| vmaf_p5 | -0.80285 | [-1.1532, -0.48868] | 0.0001 |
| worst_segment_bitrate_kbps | -2.955 | [-4.5569, -1.5422] | 0.0001 |
| worst_switch_step_rungs | -0.018145 | [-0.037261, 0] | 0.9758 |
| redownload_bytes | 6128.2 | [-3143, 17165] | 0.1139 |
| total_bytes | -42431 | [-1.1044e+05, 6606.2] | 0.9501 |
| ssim_db_mean | -0.014321 | [-0.020766, -0.0088446] | 0.0001 |
| ssim_db_abs_change | 0.00013763 | [-0.0012856, 0.0015292] | 0.4240 |
| puffer_objective | -0.010682 | [-0.024692, 0.0034887] | 0.0665 |
| ssim_db_switch_part | -0.0016547 | [-0.0031033, -0.00035719] | 0.9929 |

### normal (n=1008, recordings=992)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 7.1822 | [4.2916, 9.6705] | 1.0000 |
| rebuffer_ratio | 1.9057e-05 | [0, 5.7514e-05] | 0.3678 |
| vmaf_mean | 0.0080293 | [-0.01284, 0.020533] | 0.7974 |
| p1203_o46 | 0.00079654 | [-0.00076931, 0.0018619] | 0.8715 |
| stall_count | 0.00099206 | [0, 0.002994] | 0.3678 |
| stall_duration_s | 0.0019431 | [0, 0.0058641] | 0.3678 |
| startup_time_s | 2.4782e-06 | [0, 7.4716e-06] | 0.3662 |
| delivered_bitrate_kbps | 7.0617 | [4.2557, 9.5054] | 1.0000 |
| switch_count | -0.058532 | [-0.074405, -0.043738] | 1.0000 |
| switch_magnitude_rungs | 0 | [-0.0059465, 0.0059406] | 0.6555 |
| switch_magnitude_kbps | -1.4038 | [-5.9701, 1.7308] | 0.7625 |
| yin_qoe_vmaf | 0.0076312 | [-0.017706, 0.024033] | 0.7721 |
| worst_stall_s | 0.0019431 | [0, 0.0058641] | 0.3678 |
| worst_segment_vmaf | -0.05446 | [-0.1642, 0] | 0.3662 |
| vmaf_p5 | -0.023427 | [-0.18042, 0.062052] | 0.3668 |
| worst_segment_bitrate_kbps | -0.50881 | [-1.534, 0] | 0.3662 |
| worst_switch_step_rungs | 0.05754 | [0.043608, 0.072279] | 0.0001 |
| redownload_bytes | -41339 | [-52314, -30729] | 1.0000 |
| total_bytes | 44090 | [11575, 68649] | 0.0054 |
| ssim_db_mean | 0.0081633 | [0.0044965, 0.011231] | 1.0000 |
| ssim_db_abs_change | -0.00095559 | [-0.0012749, -0.00064848] | 1.0000 |
| puffer_objective | 0.0083225 | [0.004445, 0.011768] | 0.9998 |
| ssim_db_switch_part | -5.4608e-05 | [-0.00024815, 0.00012521] | 0.7169 |
