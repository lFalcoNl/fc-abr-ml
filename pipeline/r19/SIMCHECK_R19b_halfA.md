# R19 simulator development check: r19b vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=6.586 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 6.586 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 20.27 |
| dashjs_throughput:rebuffer_ratio | 6.59 |
| dashjs_throughput:vmaf_mean | 23.71 |
| dashjs_bola:yin_qoe_bitrate | 21.88 |
| dashjs_bola:vmaf_mean | 29.91 |
| robustmpc:yin_qoe_bitrate | 39.31 |
| robustmpc:rebuffer_ratio | 22.86 |
| robustmpc:vmaf_mean | 24.25 |
| fugu:yin_qoe_bitrate | 8.40 |
| fugu:rebuffer_ratio | 27.57 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -67.105 [-86.538, -48.619]
- vmaf_p5 vs fugu: -0.84149 [-1.1438, -0.54289]
- total_bytes vs dashjs_bola: -2.8454e+05 [-5.6688e+05, -9063.4]
- ssim_db_mean vs fugu: -0.02398 [-0.043007, -0.0056078]
- ssim_db_abs_change vs fugu: -0.020511 [-0.027374, -0.013116]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00065011, z 2.25; fugu:vmaf_mean: advantage 0.24025, z 4.22

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | -0.65859 | [-3.6876, 1.9699] | 0.0 | 0.3392 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | 5.4541e-05 | [-0.00017619, 0.00024778] | 0.0 | 0.7203 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.10798 | [-0.14331, -0.075416] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | -0.65859 | [-3.6876, 1.9699] | 0.0 | 0.3392 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | -0.10798 | [-0.14331, -0.075416] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | -0.65859 | [-3.6876, 1.9699] | 0.0 | 0.3392 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | 5.4541e-05 | [-0.00017619, 0.00024778] | 0.0 | 0.7203 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.10798 | [-0.14331, -0.075416] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | -0.65859 | [-3.6876, 1.9699] | 0.0 | 0.3392 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | 5.4541e-05 | [-0.00017619, 0.00024778] | 0.0 | 0.7203 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 57,
 "changed_slow": 56,
 "segment0_abandoned_variant": 57,
 "segment0_abandoned_dashjs_throughput": 57,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [],
 "changed_without_seg0_abandon": 0,
 "changed_ids_head": [
  66,
  164,
  256,
  274,
  292,
  338,
  352,
  370,
  424,
  780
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
| yin_qoe_bitrate | -0.65859 | [-3.6876, 1.9699] | 0.3392 |
| rebuffer_ratio | -5.4541e-05 | [-0.00024778, 0.00017619] | 0.7203 |
| vmaf_mean | -0.10798 | [-0.14331, -0.075416] | 0.0001 |
| p1203_o46 | -0.001095 | [-0.0025052, 0.0001787] | 0.0493 |
| stall_count | -0.0365 | [-0.071358, -0.011038] | 0.9998 |
| stall_duration_s | -0.0034706 | [-0.026531, 0.024723] | 0.6365 |
| startup_time_s | -0.035905 | [-0.054223, -0.019566] | 1.0000 |
| delivered_bitrate_kbps | -3.2673 | [-5.4144, -1.556] | 0.0001 |
| switch_count | -0.056 | [-0.085471, -0.030044] | 1.0000 |
| switch_magnitude_rungs | -0.074 | [-0.10754, -0.04481] | 1.0000 |
| switch_magnitude_kbps | -23.317 | [-39.804, -7.222] | 0.9970 |
| yin_qoe_vmaf | -0.010568 | [-0.079644, 0.050794] | 0.3873 |
| worst_stall_s | 0.0020298 | [-0.015751, 0.028846] | 0.4789 |
| worst_segment_vmaf | -0.29627 | [-0.42695, -0.18235] | 0.0001 |
| vmaf_p5 | -0.39092 | [-0.56435, -0.2398] | 0.0001 |
| worst_segment_bitrate_kbps | -1.9179 | [-2.891, -1.1056] | 0.0001 |
| worst_switch_step_rungs | -0.0145 | [-0.022863, -0.006487] | 1.0000 |
| redownload_bytes | 5525.8 | [1420.2, 10856] | 0.0008 |
| total_bytes | -35673 | [-62432, -14481] | 1.0000 |
| ssim_db_mean | -0.0097092 | [-0.013122, -0.0065958] | 0.0001 |
| ssim_db_abs_change | 0.00092052 | [8.3321e-05, 0.0018238] | 0.0144 |
| puffer_objective | -0.009223 | [-0.021175, -6.4876e-05] | 0.0244 |
| ssim_db_switch_part | -0.0014819 | [-0.0023837, -0.00066562] | 0.9999 |

### slow (n=992, recordings=908)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -0.65336 | [-6.5336, 4.5022] | 0.4263 |
| rebuffer_ratio | -0.00010996 | [-0.00049908, 0.00036209] | 0.7199 |
| vmaf_mean | -0.20882 | [-0.27598, -0.14601] | 0.0001 |
| p1203_o46 | -0.0015979 | [-0.0040941, 0.00077809] | 0.0947 |
| stall_count | -0.073589 | [-0.14271, -0.021956] | 0.9997 |
| stall_duration_s | -0.0069972 | [-0.05279, 0.050958] | 0.6376 |
| startup_time_s | -0.072392 | [-0.1095, -0.039449] | 1.0000 |
| delivered_bitrate_kbps | -5.9593 | [-10.273, -2.7591] | 0.0001 |
| switch_count | -0.11391 | [-0.1712, -0.063072] | 1.0000 |
| switch_magnitude_rungs | -0.15121 | [-0.21608, -0.093279] | 1.0000 |
| switch_magnitude_kbps | -47.601 | [-80.765, -14.589] | 0.9965 |
| yin_qoe_vmaf | -0.01109 | [-0.1483, 0.11426] | 0.4543 |
| worst_stall_s | 0.0040923 | [-0.032293, 0.058039] | 0.4751 |
| worst_segment_vmaf | -0.54199 | [-0.77747, -0.33476] | 0.0001 |
| vmaf_p5 | -0.71295 | [-1.0213, -0.43729] | 0.0001 |
| worst_segment_bitrate_kbps | -3.3497 | [-4.9602, -1.9687] | 0.0001 |
| worst_switch_step_rungs | -0.029234 | [-0.046606, -0.012269] | 1.0000 |
| redownload_bytes | 8540.1 | [1699.5, 18180] | 0.0023 |
| total_bytes | -66672 | [-1.2306e+05, -25720] | 1.0000 |
| ssim_db_mean | -0.018474 | [-0.025017, -0.012595] | 0.0001 |
| ssim_db_abs_change | 0.0017837 | [0.0001122, 0.0035789] | 0.0189 |
| puffer_objective | -0.017423 | [-0.041645, 0.0011651] | 0.0344 |
| ssim_db_switch_part | -0.0030034 | [-0.0047877, -0.0013349] | 0.9999 |

### normal (n=1008, recordings=992)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -0.66374 | [-2.0011, 0] | 0.3662 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | -0.0087448 | [-0.026365, 0] | 0.3662 |
| p1203_o46 | -0.00060011 | [-0.0018093, 0] | 0.3662 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 2.4782e-06 | [0, 7.4716e-06] | 0.3662 |
| delivered_bitrate_kbps | -0.618 | [-1.8632, 0] | 0.3662 |
| switch_count | 0.00099206 | [0, 0.002991] | 0.3662 |
| switch_magnitude_rungs | 0.0019841 | [0, 0.0059821] | 0.3662 |
| switch_magnitude_kbps | 0.58036 | [0, 1.7498] | 0.3662 |
| yin_qoe_vmaf | -0.010055 | [-0.030315, 0] | 0.3662 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | -0.05446 | [-0.1642, 0] | 0.3662 |
| vmaf_p5 | -0.073997 | [-0.2231, 0] | 0.3662 |
| worst_segment_bitrate_kbps | -0.50881 | [-1.534, 0] | 0.3662 |
| worst_switch_step_rungs | 0 | [0, 0] | 1.0000 |
| redownload_bytes | 2559.4 | [0, 7716.4] | 0.3662 |
| total_bytes | -5165.6 | [-15574, 0] | 1.0000 |
| ssim_db_mean | -0.0010833 | [-0.003266, 0] | 0.3662 |
| ssim_db_abs_change | 7.1046e-05 | [0, 0.0002142] | 0.3662 |
| puffer_objective | -0.0011529 | [-0.0034759, 0] | 0.3662 |
| ssim_db_switch_part | 1.5557e-05 | [0, 4.6904e-05] | 0.3662 |
