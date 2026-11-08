# R19 simulator development check: r19h vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=6.259 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 6.259 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 21.81 |
| dashjs_throughput:rebuffer_ratio | 6.26 |
| dashjs_throughput:vmaf_mean | 24.11 |
| dashjs_bola:yin_qoe_bitrate | 23.20 |
| dashjs_bola:vmaf_mean | 30.29 |
| robustmpc:yin_qoe_bitrate | 40.66 |
| robustmpc:rebuffer_ratio | 22.52 |
| robustmpc:vmaf_mean | 24.87 |
| fugu:yin_qoe_bitrate | 8.67 |
| fugu:rebuffer_ratio | 27.62 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -50.298 [-69.794, -31.93]
- vmaf_p5 vs fugu: -0.80535 [-1.1192, -0.50256]
- total_bytes vs dashjs_bola: -2.94e+05 [-5.7377e+05, -19945]
- ssim_db_abs_change vs fugu: -0.018329 [-0.025182, -0.010877]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00061324, z 2.09; fugu:vmaf_mean: advantage 0.29028, z 5.17

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 16.242 | [12.576, 19.695] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | 1.7667e-05 | [-0.00020475, 0.00021367] | 0.0 | 0.5925 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.05795 | [-0.087887, -0.029059] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 16.242 | [12.576, 19.695] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | -0.05795 | [-0.087887, -0.029059] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 16.242 | [12.576, 19.695] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | 1.7667e-05 | [-0.00020475, 0.00021367] | 0.0 | 0.5925 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.05795 | [-0.087887, -0.029059] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 16.242 | [12.576, 19.695] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | 1.7667e-05 | [-0.00020475, 0.00021367] | 0.0 | 0.5925 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 783,
 "changed_slow": 83,
 "segment0_abandoned_variant": 57,
 "segment0_abandoned_dashjs_throughput": 57,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [],
 "changed_without_seg0_abandon": 726,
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
  56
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
| yin_qoe_bitrate | 16.242 | [12.576, 19.695] | 1.0000 |
| rebuffer_ratio | -1.7667e-05 | [-0.00021367, 0.00020475] | 0.5925 |
| vmaf_mean | -0.05795 | [-0.087887, -0.029059] | 0.0001 |
| p1203_o46 | 0.0016421 | [6.8937e-05, 0.0031093] | 0.9784 |
| stall_count | -0.0305 | [-0.062838, -0.0074999] | 0.9992 |
| stall_duration_s | 0.0017101 | [-0.02232, 0.030919] | 0.4807 |
| startup_time_s | -0.035905 | [-0.054223, -0.019566] | 1.0000 |
| delivered_bitrate_kbps | 13.54 | [10.081, 16.596] | 1.0000 |
| switch_count | -0.1665 | [-0.19649, -0.1399] | 1.0000 |
| switch_magnitude_rungs | -0.0485 | [-0.077917, -0.022088] | 1.0000 |
| switch_magnitude_kbps | -9.4425 | [-22.342, 3.9701] | 0.9220 |
| yin_qoe_vmaf | 0.037897 | [-0.027339, 0.10064] | 0.8768 |
| worst_stall_s | 0.0022019 | [-0.021173, 0.033367] | 0.4826 |
| worst_segment_vmaf | -0.30584 | [-0.43614, -0.19052] | 0.0001 |
| vmaf_p5 | -0.35478 | [-0.54886, -0.18671] | 0.0001 |
| worst_segment_bitrate_kbps | -1.7355 | [-2.7015, -0.91733] | 0.0001 |
| worst_switch_step_rungs | 0.117 | [0.098852, 0.13524] | 0.0001 |
| redownload_bytes | -1.8668e+05 | [-2.0116e+05, -1.7199e+05] | 1.0000 |
| total_bytes | -26211 | [-65796, 6333.4] | 0.9295 |
| ssim_db_mean | 0.011479 | [0.0073675, 0.015383] | 1.0000 |
| ssim_db_abs_change | -0.0012618 | [-0.00208, -0.00040322] | 0.9976 |
| puffer_objective | 0.012031 | [0.00040324, 0.021959] | 0.9787 |
| ssim_db_switch_part | -0.00062911 | [-0.0014171, 0.00015535] | 0.9449 |

### slow (n=992, recordings=908)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 2.6003 | [-3.5977, 7.8223] | 0.8168 |
| rebuffer_ratio | -2.6914e-05 | [-0.00041682, 0.00041168] | 0.5737 |
| vmaf_mean | -0.16977 | [-0.22894, -0.1158] | 0.0001 |
| p1203_o46 | -0.00096012 | [-0.0033802, 0.0013147] | 0.2127 |
| stall_count | -0.065524 | [-0.12878, -0.019348] | 1.0000 |
| stall_duration_s | 0.0043522 | [-0.042838, 0.061891] | 0.4675 |
| startup_time_s | -0.072392 | [-0.1095, -0.039449] | 1.0000 |
| delivered_bitrate_kbps | -1.6392 | [-7.1823, 2.5371] | 0.2759 |
| switch_count | -0.10282 | [-0.15354, -0.057633] | 1.0000 |
| switch_magnitude_rungs | -0.099798 | [-0.15864, -0.046604] | 1.0000 |
| switch_magnitude_kbps | -19.486 | [-44.284, 6.723] | 0.9316 |
| yin_qoe_vmaf | 0.0096476 | [-0.12441, 0.13712] | 0.5650 |
| worst_stall_s | 0.005888 | [-0.041304, 0.069563] | 0.4521 |
| worst_segment_vmaf | -0.56128 | [-0.79918, -0.35394] | 0.0001 |
| vmaf_p5 | -0.79253 | [-1.1416, -0.47914] | 0.0001 |
| worst_segment_bitrate_kbps | -3.1847 | [-4.7354, -1.847] | 0.0001 |
| worst_switch_step_rungs | -0.0030242 | [-0.02439, 0.018127] | 0.6321 |
| redownload_bytes | -7194.3 | [-19330, 5765.8] | 0.8634 |
| total_bytes | -33830 | [-1.0185e+05, 16144] | 0.8818 |
| ssim_db_mean | -0.011852 | [-0.018473, -0.0060818] | 0.0001 |
| ssim_db_abs_change | 0.00056288 | [-0.0010699, 0.0021612] | 0.2503 |
| puffer_objective | -0.014144 | [-0.036988, 0.0045602] | 0.0741 |
| ssim_db_switch_part | -0.0011857 | [-0.0027758, 0.00036184] | 0.9375 |

### normal (n=1008, recordings=992)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 29.667 | [25.28, 33.817] | 1.0000 |
| rebuffer_ratio | -8.5658e-06 | [-3.0583e-05, 4.7847e-06] | 0.7635 |
| vmaf_mean | 0.052098 | [0.029524, 0.067659] | 0.9998 |
| p1203_o46 | 0.004203 | [0.0020833, 0.0059476] | 0.9998 |
| stall_count | 0.0039683 | [0, 0.0099502] | 0.1346 |
| stall_duration_s | -0.00089002 | [-0.0031596, 0.00047924] | 0.7635 |
| startup_time_s | 2.4782e-06 | [0, 7.4716e-06] | 0.3662 |
| delivered_bitrate_kbps | 28.478 | [24.244, 32.505] | 1.0000 |
| switch_count | -0.22917 | [-0.25771, -0.20157] | 1.0000 |
| switch_magnitude_rungs | 0.0019841 | [-0.0039841, 0.008008] | 0.3935 |
| switch_magnitude_kbps | 0.44147 | [-7.745, 6.9972] | 0.4440 |
| yin_qoe_vmaf | 0.065698 | [0.039339, 0.084308] | 0.9999 |
| worst_stall_s | -0.0014256 | [-0.0047117, 0.00041993] | 0.7635 |
| worst_segment_vmaf | -0.05446 | [-0.1642, 0] | 0.3662 |
| vmaf_p5 | 0.076008 | [-0.086943, 0.17015] | 0.8407 |
| worst_segment_bitrate_kbps | -0.30934 | [-1.5295, 0.59604] | 0.3967 |
| worst_switch_step_rungs | 0.23512 | [0.20693, 0.26389] | 0.0001 |
| redownload_bytes | -3.6331e+05 | [-3.8449e+05, -3.4277e+05] | 1.0000 |
| total_bytes | -18713 | [-62203, 21144] | 0.8116 |
| ssim_db_mean | 0.034438 | [0.029228, 0.0393] | 1.0000 |
| ssim_db_abs_change | -0.0030574 | [-0.0035309, -0.0025878] | 1.0000 |
| puffer_objective | 0.037791 | [0.032274, 0.043044] | 1.0000 |
| ssim_db_switch_part | -8.1374e-05 | [-0.00032374, 0.00015973] | 0.7500 |
