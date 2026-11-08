# R19 simulator development check: r19e_s2 vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=6.449 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 6.449 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 20.26 |
| dashjs_throughput:rebuffer_ratio | 6.45 |
| dashjs_throughput:vmaf_mean | 23.66 |
| dashjs_bola:yin_qoe_bitrate | 21.87 |
| dashjs_bola:vmaf_mean | 29.87 |
| robustmpc:yin_qoe_bitrate | 39.31 |
| robustmpc:rebuffer_ratio | 22.85 |
| robustmpc:vmaf_mean | 24.17 |
| fugu:yin_qoe_bitrate | 8.40 |
| fugu:rebuffer_ratio | 27.57 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -67.045 [-86.52, -48.553]
- vmaf_p5 vs fugu: -0.82946 [-1.1332, -0.53184]
- total_bytes vs dashjs_bola: -2.8529e+05 [-5.6778e+05, -10012]
- ssim_db_mean vs fugu: -0.023455 [-0.042433, -0.0050119]
- ssim_db_abs_change vs fugu: -0.020339 [-0.027213, -0.01288]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00061934, z 2.13; fugu:vmaf_mean: advantage 0.24791, z 4.34

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | -0.75826 | [-3.7646, 1.8402] | 0.0 | 0.3104 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | 2.3769e-05 | [-0.00020373, 0.00021465] | 0.0 | 0.6234 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.10033 | [-0.13542, -0.068685] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | -0.75826 | [-3.7646, 1.8402] | 0.0 | 0.3104 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | -0.10033 | [-0.13542, -0.068685] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | -0.75826 | [-3.7646, 1.8402] | 0.0 | 0.3104 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | 2.3769e-05 | [-0.00020373, 0.00021465] | 0.0 | 0.6234 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.10033 | [-0.13542, -0.068685] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | -0.75826 | [-3.7646, 1.8402] | 0.0 | 0.3104 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | 2.3769e-05 | [-0.00020373, 0.00021465] | 0.0 | 0.6234 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 53,
 "changed_slow": 52,
 "segment0_abandoned_variant": 53,
 "segment0_abandoned_dashjs_throughput": 57,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [
  66,
  1426,
  2242,
  2924
 ],
 "changed_without_seg0_abandon": 0,
 "changed_ids_head": [
  164,
  256,
  274,
  292,
  338,
  352,
  370,
  424,
  780,
  810
 ]
}
```

## startup_time_s: ML advantage over dash.js arms (positive = ML starts faster)

| stratum | arm | vs Thr (s) | 95% CI | vs BOLA (s) | 95% CI |
|---|---|---|---|---|---|
| pooled | variant | 0.0008 | [-0.0015, 0.0043] | 0.0008 | [-0.0015, 0.0043] |
| pooled | R15 | -0.0359 | [-0.0542, -0.0196] | -0.0359 | [-0.0542, -0.0196] |
| slow | variant | 0.0015 | [-0.0031, 0.0087] | 0.0015 | [-0.0031, 0.0087] |
| slow | R15 | -0.0724 | [-0.1095, -0.0394] | -0.0724 | [-0.1095, -0.0394] |
| normal | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| normal | R15 | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |

Mean startup (s): {"pooled": {"variant": 0.6219014549999999, "R15": 0.6585632845, "dashjs_throughput": 0.6226578875000001, "dashjs_bola": 0.6226578875000001}, "slow": {"variant": 1.1088571189516128, "R15": 1.1827746159274193, "dashjs_throughput": 1.1103821844758064, "dashjs_bola": 1.1103821844758064}, "normal": {"variant": 0.14267524603174603, "R15": 0.14267276785714283, "dashjs_throughput": 0.14267524603174603, "dashjs_bola": 0.14267524603174603}}

## Paired variant - R15, every metric (mean variant - R15; p = one-sided that the variant is worse)

### pooled (n=2000, recordings=1894)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -0.75826 | [-3.7646, 1.8402] | 0.3104 |
| rebuffer_ratio | -2.3769e-05 | [-0.00021465, 0.00020373] | 0.6234 |
| vmaf_mean | -0.10033 | [-0.13542, -0.068685] | 0.0001 |
| p1203_o46 | -0.0013331 | [-0.0026848, -8.1892e-05] | 0.0180 |
| stall_count | -0.028 | [-0.061073, -0.0055442] | 0.9978 |
| stall_duration_s | -0.0001246 | [-0.022552, 0.027769] | 0.5401 |
| startup_time_s | -0.036662 | [-0.054658, -0.020548] | 1.0000 |
| delivered_bitrate_kbps | -3.2071 | [-5.3521, -1.5008] | 0.0001 |
| switch_count | -0.053 | [-0.081806, -0.027596] | 1.0000 |
| switch_magnitude_rungs | -0.07 | [-0.10285, -0.041437] | 1.0000 |
| switch_magnitude_kbps | -22.22 | [-38.715, -6.129] | 0.9958 |
| yin_qoe_vmaf | -0.0087395 | [-0.076786, 0.052125] | 0.4110 |
| worst_stall_s | 0.0031182 | [-0.01452, 0.029692] | 0.4436 |
| worst_segment_vmaf | -0.27491 | [-0.4047, -0.16356] | 0.0001 |
| vmaf_p5 | -0.37889 | [-0.55268, -0.22911] | 0.0001 |
| worst_segment_bitrate_kbps | -1.8217 | [-2.7887, -1.0185] | 0.0001 |
| worst_switch_step_rungs | -0.0135 | [-0.021717, -0.0055] | 0.9998 |
| redownload_bytes | 5525.8 | [1420.2, 10856] | 0.0008 |
| total_bytes | -34920 | [-61754, -13669] | 1.0000 |
| ssim_db_mean | -0.0091843 | [-0.012561, -0.0061497] | 0.0001 |
| ssim_db_abs_change | 0.00074902 | [-3.3906e-05, 0.0015976] | 0.0313 |
| puffer_objective | -0.0098685 | [-0.021913, -0.000831] | 0.0149 |
| ssim_db_switch_part | -0.0013665 | [-0.0022204, -0.0005875] | 0.9999 |

### slow (n=992, recordings=908)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -0.85431 | [-6.697, 4.2893] | 0.3988 |
| rebuffer_ratio | -4.7921e-05 | [-0.00043247, 0.00041862] | 0.6211 |
| vmaf_mean | -0.19338 | [-0.25788, -0.13316] | 0.0001 |
| p1203_o46 | -0.0020779 | [-0.0044651, 0.00016938] | 0.0377 |
| stall_count | -0.056452 | [-0.11898, -0.011111] | 0.9983 |
| stall_duration_s | -0.00025121 | [-0.04559, 0.057503] | 0.5408 |
| startup_time_s | -0.073917 | [-0.11055, -0.041539] | 1.0000 |
| delivered_bitrate_kbps | -5.838 | [-10.128, -2.6535] | 0.0001 |
| switch_count | -0.10786 | [-0.16366, -0.057259] | 1.0000 |
| switch_magnitude_rungs | -0.14315 | [-0.20676, -0.085654] | 1.0000 |
| switch_magnitude_kbps | -45.388 | [-78.578, -12.343] | 0.9949 |
| yin_qoe_vmaf | -0.007403 | [-0.1421, 0.1154] | 0.4730 |
| worst_stall_s | 0.0062867 | [-0.030063, 0.059919] | 0.4429 |
| worst_segment_vmaf | -0.49892 | [-0.73293, -0.29621] | 0.0001 |
| vmaf_p5 | -0.68871 | [-0.99607, -0.413] | 0.0001 |
| worst_segment_bitrate_kbps | -3.1557 | [-4.7705, -1.7868] | 0.0001 |
| worst_switch_step_rungs | -0.027218 | [-0.04431, -0.010225] | 0.9998 |
| redownload_bytes | 8540.1 | [1699.5, 18180] | 0.0023 |
| total_bytes | -65154 | [-1.2151e+05, -24199] | 1.0000 |
| ssim_db_mean | -0.017416 | [-0.023914, -0.011624] | 0.0001 |
| ssim_db_abs_change | 0.0014379 | [-0.00011538, 0.0031615] | 0.0358 |
| puffer_objective | -0.018725 | [-0.042858, -0.00053071] | 0.0222 |
| ssim_db_switch_part | -0.0027708 | [-0.0044484, -0.0011832] | 0.9997 |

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
