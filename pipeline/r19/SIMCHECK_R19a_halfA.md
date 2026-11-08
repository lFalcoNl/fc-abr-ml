# R19 simulator development check: r19a vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=6.660 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 6.660 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 20.27 |
| dashjs_throughput:rebuffer_ratio | 6.66 |
| dashjs_throughput:vmaf_mean | 23.69 |
| dashjs_bola:yin_qoe_bitrate | 21.88 |
| dashjs_bola:vmaf_mean | 29.92 |
| robustmpc:yin_qoe_bitrate | 39.30 |
| robustmpc:rebuffer_ratio | 22.87 |
| robustmpc:vmaf_mean | 24.23 |
| fugu:yin_qoe_bitrate | 8.40 |
| fugu:rebuffer_ratio | 27.54 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -67.228 [-86.708, -48.743]
- vmaf_p5 vs fugu: -0.84119 [-1.1428, -0.54231]
- total_bytes vs dashjs_bola: -2.8304e+05 [-5.6514e+05, -7683.3]
- ssim_db_mean vs fugu: -0.024224 [-0.043236, -0.0059062]
- ssim_db_abs_change vs fugu: -0.020464 [-0.027324, -0.013056]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00067181, z 2.33; fugu:vmaf_mean: advantage 0.23889, z 4.18

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | -0.67962 | [-3.7191, 1.9698] | 0.0 | 0.3348 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | 7.6239e-05 | [-0.00015384, 0.00026856] | 0.0 | 0.7793 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.10934 | [-0.14516, -0.076497] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | -0.67962 | [-3.7191, 1.9698] | 0.0 | 0.3348 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | -0.10934 | [-0.14516, -0.076497] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | -0.67962 | [-3.7191, 1.9698] | 0.0 | 0.3348 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | 7.6239e-05 | [-0.00015384, 0.00026856] | 0.0 | 0.7793 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.10934 | [-0.14516, -0.076497] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | -0.67962 | [-3.7191, 1.9698] | 0.0 | 0.3348 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | 7.6239e-05 | [-0.00015384, 0.00026856] | 0.0 | 0.7793 | 1.0000 | False | 1.0000 | False |  |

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
| yin_qoe_bitrate | -0.67962 | [-3.7191, 1.9698] | 0.3348 |
| rebuffer_ratio | -7.6239e-05 | [-0.00026856, 0.00015384] | 0.7793 |
| vmaf_mean | -0.10934 | [-0.14516, -0.076497] | 0.0001 |
| p1203_o46 | -0.0011384 | [-0.0025524, 0.00014948] | 0.0417 |
| stall_count | -0.0375 | [-0.072537, -0.012012] | 1.0000 |
| stall_duration_s | -0.0057451 | [-0.028438, 0.022591] | 0.7012 |
| startup_time_s | -0.035905 | [-0.054223, -0.019566] | 1.0000 |
| delivered_bitrate_kbps | -3.3902 | [-5.5648, -1.665] | 0.0001 |
| switch_count | -0.055 | [-0.084374, -0.029618] | 1.0000 |
| switch_magnitude_rungs | -0.0735 | [-0.10673, -0.044544] | 1.0000 |
| switch_magnitude_kbps | -21.845 | [-38.206, -5.745] | 0.9961 |
| yin_qoe_vmaf | -0.0064558 | [-0.076889, 0.057235] | 0.4395 |
| worst_stall_s | 0.00043382 | [-0.017641, 0.027189] | 0.5357 |
| worst_segment_vmaf | -0.29627 | [-0.42695, -0.18235] | 0.0001 |
| vmaf_p5 | -0.39062 | [-0.5641, -0.23949] | 0.0001 |
| worst_segment_bitrate_kbps | -1.9179 | [-2.8908, -1.1034] | 0.0001 |
| worst_switch_step_rungs | -0.0155 | [-0.023976, -0.0074029] | 1.0000 |
| redownload_bytes | 5603.2 | [1516.6, 10898] | 0.0005 |
| total_bytes | -37168 | [-64378, -15930] | 1.0000 |
| ssim_db_mean | -0.0099541 | [-0.013495, -0.0067847] | 0.0001 |
| ssim_db_abs_change | 0.00087342 | [8.5518e-05, 0.0017275] | 0.0144 |
| puffer_objective | -0.008512 | [-0.020511, 0.00064308] | 0.0357 |
| ssim_db_switch_part | -0.0015767 | [-0.0025019, -0.0007699] | 1.0000 |

### slow (n=992, recordings=908)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -0.69576 | [-6.6323, 4.5523] | 0.4246 |
| rebuffer_ratio | -0.00015371 | [-0.00053961, 0.00031661] | 0.7790 |
| vmaf_mean | -0.21157 | [-0.28037, -0.1483] | 0.0001 |
| p1203_o46 | -0.0016855 | [-0.004235, 0.00072795] | 0.0875 |
| stall_count | -0.075605 | [-0.14488, -0.023373] | 0.9997 |
| stall_duration_s | -0.011583 | [-0.057109, 0.046896] | 0.7015 |
| startup_time_s | -0.072392 | [-0.1095, -0.039449] | 1.0000 |
| delivered_bitrate_kbps | -6.2071 | [-10.554, -2.9818] | 0.0001 |
| switch_count | -0.1119 | [-0.16783, -0.060976] | 1.0000 |
| switch_magnitude_rungs | -0.1502 | [-0.21348, -0.092182] | 1.0000 |
| switch_magnitude_kbps | -44.632 | [-76.366, -12.088] | 0.9962 |
| yin_qoe_vmaf | -0.0027987 | [-0.14296, 0.12663] | 0.5012 |
| worst_stall_s | 0.00087465 | [-0.036596, 0.055029] | 0.5284 |
| worst_segment_vmaf | -0.54199 | [-0.77747, -0.33476] | 0.0001 |
| vmaf_p5 | -0.71236 | [-1.0209, -0.43635] | 0.0001 |
| worst_segment_bitrate_kbps | -3.3497 | [-4.9553, -1.9682] | 0.0001 |
| worst_switch_step_rungs | -0.03125 | [-0.049001, -0.014242] | 1.0000 |
| redownload_bytes | 8696.1 | [1928.2, 18277] | 0.0018 |
| total_bytes | -69686 | [-1.2621e+05, -28436] | 1.0000 |
| ssim_db_mean | -0.018968 | [-0.025763, -0.012952] | 0.0001 |
| ssim_db_abs_change | 0.0016887 | [0.00011276, 0.0033907] | 0.0174 |
| puffer_objective | -0.01599 | [-0.040162, 0.0025036] | 0.0507 |
| ssim_db_switch_part | -0.0031946 | [-0.0049726, -0.0015089] | 0.9999 |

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
