# R19 simulator development check: r19l vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=6.243 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 0 of 10 (PASS).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 6.243 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 22.69 |
| dashjs_throughput:rebuffer_ratio | 6.24 |
| dashjs_throughput:vmaf_mean | 24.38 |
| dashjs_bola:yin_qoe_bitrate | 23.96 |
| dashjs_bola:vmaf_mean | 30.53 |
| robustmpc:yin_qoe_bitrate | 41.66 |
| robustmpc:rebuffer_ratio | 22.51 |
| robustmpc:vmaf_mean | 25.23 |
| fugu:yin_qoe_bitrate | 8.82 |
| fugu:rebuffer_ratio | 27.61 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -40.92 [-60.319, -22.48]
- vmaf_p5 vs fugu: -0.72844 [-1.0398, -0.42396]
- total_bytes vs dashjs_bola: -3.6746e+05 [-6.4908e+05, -96382]
- ssim_db_abs_change vs fugu: -0.017887 [-0.024717, -0.01049]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00060681, z 2.06; fugu:vmaf_mean: advantage 0.31391, z 5.60

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 25.794 | [21.681, 29.785] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | 1.1235e-05 | [-0.00021236, 0.00020836] | 0.0 | 0.5683 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.034324 | [-0.065176, -0.0050663] | 0.5 | 1.0000 | 1.0000 | False | 0.1030 | False | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 25.794 | [21.681, 29.785] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | -0.034324 | [-0.065176, -0.0050663] | 0.5 | 1.0000 | 1.0000 | False | 0.1030 | False | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 25.794 | [21.681, 29.785] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | 1.1235e-05 | [-0.00021236, 0.00020836] | 0.0 | 0.5683 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.034324 | [-0.065176, -0.0050663] | 0.5 | 1.0000 | 1.0000 | False | 0.1030 | False | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 25.794 | [21.681, 29.785] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | 1.1235e-05 | [-0.00021236, 0.00020836] | 0.0 | 0.5683 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 906,
 "changed_slow": 99,
 "segment0_abandoned_variant": 57,
 "segment0_abandoned_dashjs_throughput": 57,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [],
 "changed_without_seg0_abandon": 849,
 "changed_ids_head": [
  0,
  8,
  12,
  14,
  18,
  22,
  32,
  48,
  52,
  54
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
| yin_qoe_bitrate | 25.794 | [21.681, 29.785] | 1.0000 |
| rebuffer_ratio | -1.1235e-05 | [-0.00020836, 0.00021236] | 0.5683 |
| vmaf_mean | -0.034324 | [-0.065176, -0.0050663] | 0.0103 |
| p1203_o46 | 0.0033798 | [0.0016076, 0.0049908] | 0.9999 |
| stall_count | -0.029 | [-0.061669, -0.0055248] | 0.9975 |
| stall_duration_s | 0.0023599 | [-0.021844, 0.031623] | 0.4619 |
| startup_time_s | -0.035905 | [-0.054223, -0.019566] | 1.0000 |
| delivered_bitrate_kbps | 22.918 | [19.007, 26.59] | 1.0000 |
| switch_count | -0.224 | [-0.25548, -0.1956] | 1.0000 |
| switch_magnitude_rungs | -0.045 | [-0.074915, -0.01765] | 0.9998 |
| switch_magnitude_kbps | -4.1925 | [-19.1, 11.888] | 0.7167 |
| yin_qoe_vmaf | 0.062253 | [-0.0036888, 0.12535] | 0.9681 |
| worst_stall_s | 0.002691 | [-0.020834, 0.033927] | 0.4660 |
| worst_segment_vmaf | -0.30584 | [-0.43614, -0.19052] | 0.0001 |
| vmaf_p5 | -0.27787 | [-0.47251, -0.10769] | 0.0004 |
| worst_segment_bitrate_kbps | -1.7355 | [-2.7015, -0.91733] | 0.0001 |
| worst_switch_step_rungs | 0.18 | [0.15824, 0.20209] | 0.0001 |
| redownload_bytes | -2.2443e+05 | [-2.4015e+05, -2.0874e+05] | 1.0000 |
| total_bytes | 47250 | [3588.5, 86026] | 0.0175 |
| ssim_db_mean | 0.022191 | [0.01757, 0.026668] | 1.0000 |
| ssim_db_abs_change | -0.0017034 | [-0.0025473, -0.00082329] | 1.0000 |
| puffer_objective | 0.022916 | [0.011271, 0.032954] | 0.9999 |
| ssim_db_switch_part | -5.5115e-05 | [-0.0008748, 0.00076283] | 0.5605 |

### slow (n=992, recordings=908)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 4.4513 | [-2.0266, 9.9277] | 0.9210 |
| rebuffer_ratio | -2.6914e-05 | [-0.00041682, 0.00041168] | 0.5737 |
| vmaf_mean | -0.16511 | [-0.22506, -0.11092] | 0.0001 |
| p1203_o46 | -0.00065572 | [-0.0031, 0.0016494] | 0.3001 |
| stall_count | -0.065524 | [-0.12878, -0.019348] | 1.0000 |
| stall_duration_s | 0.0043522 | [-0.042838, 0.061891] | 0.4675 |
| startup_time_s | -0.072392 | [-0.1095, -0.039449] | 1.0000 |
| delivered_bitrate_kbps | 0.1763 | [-5.5823, 4.6574] | 0.5620 |
| switch_count | -0.11593 | [-0.16684, -0.069672] | 1.0000 |
| switch_magnitude_rungs | -0.09879 | [-0.15838, -0.04518] | 0.9999 |
| switch_magnitude_kbps | -17.974 | [-44.511, 9.3702] | 0.9081 |
| yin_qoe_vmaf | 0.014673 | [-0.11913, 0.14146] | 0.5954 |
| worst_stall_s | 0.005888 | [-0.041304, 0.069563] | 0.4521 |
| worst_segment_vmaf | -0.56128 | [-0.79918, -0.35394] | 0.0001 |
| vmaf_p5 | -0.77861 | [-1.1273, -0.46555] | 0.0001 |
| worst_segment_bitrate_kbps | -3.1847 | [-4.7354, -1.847] | 0.0001 |
| worst_switch_step_rungs | 0.012097 | [-0.010978, 0.034518] | 0.1533 |
| redownload_bytes | -18653 | [-32604, -4093.1] | 0.9926 |
| total_bytes | -23558 | [-95165, 29254] | 0.7553 |
| ssim_db_mean | -0.0096499 | [-0.016594, -0.0036117] | 0.0004 |
| ssim_db_abs_change | 0.00045403 | [-0.0011705, 0.002063] | 0.2960 |
| puffer_objective | -0.011836 | [-0.034572, 0.0069124] | 0.1238 |
| ssim_db_switch_part | -0.0010361 | [-0.0026389, 0.00049491] | 0.9104 |

### normal (n=1008, recordings=992)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 46.799 | [41.57, 51.896] | 1.0000 |
| rebuffer_ratio | 4.1962e-06 | [-2.7115e-05, 3.5914e-05] | 0.3571 |
| vmaf_mean | 0.094386 | [0.070624, 0.1127] | 1.0000 |
| p1203_o46 | 0.0073513 | [0.004837, 0.0095104] | 1.0000 |
| stall_count | 0.0069444 | [0.00098912, 0.014837] | 0.0192 |
| stall_duration_s | 0.00039916 | [-0.0028142, 0.003598] | 0.3575 |
| startup_time_s | 2.4782e-06 | [0, 7.4716e-06] | 0.3662 |
| delivered_bitrate_kbps | 45.299 | [40.233, 50.297] | 1.0000 |
| switch_count | -0.33036 | [-0.36228, -0.29781] | 1.0000 |
| switch_magnitude_rungs | 0.0079365 | [-0.0019841, 0.019881] | 0.0955 |
| switch_magnitude_kbps | 9.37 | [-3.2593, 25.545] | 0.0985 |
| yin_qoe_vmaf | 0.10908 | [0.081357, 0.13067] | 1.0000 |
| worst_stall_s | -0.00045534 | [-0.0044924, 0.0025657] | 0.5397 |
| worst_segment_vmaf | -0.05446 | [-0.1642, 0] | 0.3662 |
| vmaf_p5 | 0.21491 | [0.040511, 0.32283] | 0.9869 |
| worst_segment_bitrate_kbps | -0.30934 | [-1.5295, 0.59604] | 0.3967 |
| worst_switch_step_rungs | 0.34524 | [0.31182, 0.37857] | 0.0001 |
| redownload_bytes | -4.2694e+05 | [-4.4795e+05, -4.0617e+05] | 1.0000 |
| total_bytes | 1.1693e+05 | [63073, 1.6857e+05] | 0.0001 |
| ssim_db_mean | 0.053526 | [0.047547, 0.059369] | 1.0000 |
| ssim_db_abs_change | -0.0038265 | [-0.0043966, -0.0032651] | 1.0000 |
| puffer_objective | 0.057116 | [0.05081, 0.063278] | 1.0000 |
| ssim_db_switch_part | 0.00091033 | [0.00051091, 0.0013098] | 0.0001 |
