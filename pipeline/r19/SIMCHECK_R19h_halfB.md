# R19 simulator development check: r19h vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=4.140 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 4.140 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 20.96 |
| dashjs_throughput:rebuffer_ratio | 4.14 |
| dashjs_throughput:vmaf_mean | 25.40 |
| dashjs_bola:yin_qoe_bitrate | 22.39 |
| dashjs_bola:vmaf_mean | 30.16 |
| robustmpc:yin_qoe_bitrate | 42.72 |
| robustmpc:rebuffer_ratio | 25.11 |
| robustmpc:vmaf_mean | 24.05 |
| fugu:yin_qoe_bitrate | 9.74 |
| fugu:rebuffer_ratio | 28.44 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -43.406 [-62.886, -24.217]
- vmaf_p5 vs fugu: -0.92298 [-1.2768, -0.57036]
- ssim_db_abs_change vs fugu: -0.014059 [-0.020719, -0.0072708]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00040793, z 1.45; fugu:vmaf_mean: advantage 0.32308, z 5.84

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 14.259 | [10.022, 18.298] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | 3.38e-05 | [-0.0001336, 0.00018776] | 0.0 | 0.6776 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.087474 | [-0.1266, -0.051825] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 14.259 | [10.022, 18.298] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | -0.087474 | [-0.1266, -0.051825] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 14.259 | [10.022, 18.298] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | 3.38e-05 | [-0.0001336, 0.00018776] | 0.0 | 0.6776 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.087474 | [-0.1266, -0.051825] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 14.259 | [10.022, 18.298] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | 3.38e-05 | [-0.0001336, 0.00018776] | 0.0 | 0.6776 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 766,
 "changed_slow": 69,
 "segment0_abandoned_variant": 54,
 "segment0_abandoned_dashjs_throughput": 54,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [],
 "changed_without_seg0_abandon": 712,
 "changed_ids_head": [
  1,
  3,
  5,
  11,
  13,
  15,
  23,
  25,
  33,
  35
 ]
}
```

## startup_time_s: ML advantage over dash.js arms (positive = ML starts faster)

| stratum | arm | vs Thr (s) | 95% CI | vs BOLA (s) | 95% CI |
|---|---|---|---|---|---|
| pooled | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| pooled | R15 | -0.0442 | [-0.0750, -0.0191] | -0.0442 | [-0.0750, -0.0191] |
| slow | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| slow | R15 | -0.0884 | [-0.1522, -0.0395] | -0.0884 | [-0.1522, -0.0395] |
| normal | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| normal | R15 | 0.0008 | [0.0000, 0.0019] | 0.0008 | [0.0000, 0.0019] |

Mean startup (s): {"pooled": {"variant": 0.5893634340000001, "R15": 0.6335239890000001, "dashjs_throughput": 0.5893634340000001, "dashjs_bola": 0.5893634340000001}, "slow": {"variant": 1.031746070436508, "R15": 1.120145310515873, "dashjs_throughput": 1.031746070436508, "dashjs_bola": 1.031746070436508}, "normal": {"variant": 0.13984559375, "R15": 0.13905393649193548, "dashjs_throughput": 0.13984559375, "dashjs_bola": 0.13984559375}}

## Paired variant - R15, every metric (mean variant - R15; p = one-sided that the variant is worse)

### pooled (n=2000, recordings=1883)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 14.259 | [10.022, 18.298] | 1.0000 |
| rebuffer_ratio | -3.38e-05 | [-0.00018776, 0.0001336] | 0.6776 |
| vmaf_mean | -0.087474 | [-0.1266, -0.051825] | 0.0001 |
| p1203_o46 | 0.0011731 | [-0.00088608, 0.0031276] | 0.8707 |
| stall_count | -0.0335 | [-0.056029, -0.013513] | 0.9997 |
| stall_duration_s | 0.0077279 | [-0.016586, 0.036395] | 0.3064 |
| startup_time_s | -0.044161 | [-0.07503, -0.019067] | 1.0000 |
| delivered_bitrate_kbps | 11.36 | [7.6544, 14.93] | 1.0000 |
| switch_count | -0.1615 | [-0.18835, -0.13554] | 1.0000 |
| switch_magnitude_rungs | -0.032 | [-0.060169, -0.0040341] | 0.9893 |
| switch_magnitude_kbps | -12.555 | [-34.207, 7.6327] | 0.8863 |
| yin_qoe_vmaf | 0.0014676 | [-0.063343, 0.058478] | 0.5275 |
| worst_stall_s | 0.0060448 | [-0.0064367, 0.023418] | 0.2301 |
| worst_segment_vmaf | -0.492 | [-0.69443, -0.31303] | 0.0001 |
| vmaf_p5 | -0.57357 | [-0.83272, -0.33965] | 0.0001 |
| worst_segment_bitrate_kbps | -3.4157 | [-5.0362, -2.0089] | 0.0001 |
| worst_switch_step_rungs | 0.1255 | [0.10721, 0.14407] | 0.0001 |
| redownload_bytes | -1.8463e+05 | [-1.9885e+05, -1.703e+05] | 1.0000 |
| total_bytes | -51082 | [-93620, -11031] | 0.9941 |
| ssim_db_mean | 0.0086195 | [0.0036894, 0.013237] | 0.9996 |
| ssim_db_abs_change | -0.00089958 | [-0.0017563, -4.0266e-05] | 0.9788 |
| puffer_objective | 0.0064099 | [-0.0065346, 0.017599] | 0.8584 |
| ssim_db_switch_part | -0.00013292 | [-0.00086494, 0.0005988] | 0.6326 |

### slow (n=1008, recordings=902)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -0.28557 | [-6.4311, 5.4161] | 0.4743 |
| rebuffer_ratio | -6.7063e-05 | [-0.00036513, 0.00027108] | 0.6718 |
| vmaf_mean | -0.19756 | [-0.26365, -0.13663] | 0.0001 |
| p1203_o46 | -0.0012366 | [-0.0043579, 0.0017349] | 0.2131 |
| stall_count | -0.066468 | [-0.11254, -0.026785] | 0.9995 |
| stall_duration_s | 0.015333 | [-0.031761, 0.072733] | 0.2935 |
| startup_time_s | -0.088399 | [-0.15222, -0.039456] | 1.0000 |
| delivered_bitrate_kbps | -4.7277 | [-9.7572, -0.25665] | 0.0194 |
| switch_count | -0.075397 | [-0.11942, -0.033898] | 0.9998 |
| switch_magnitude_rungs | -0.0625 | [-0.1164, -0.0098805] | 0.9895 |
| switch_magnitude_kbps | -13.695 | [-50.647, 22.449] | 0.7658 |
| yin_qoe_vmaf | -0.027597 | [-0.14357, 0.079548] | 0.3324 |
| worst_stall_s | 0.011994 | [-0.012455, 0.04563] | 0.2251 |
| worst_segment_vmaf | -0.71862 | [-1.0324, -0.44261] | 0.0001 |
| vmaf_p5 | -0.95608 | [-1.358, -0.59463] | 0.0001 |
| worst_segment_bitrate_kbps | -4.4319 | [-6.6971, -2.5098] | 0.0001 |
| worst_switch_step_rungs | -0.00099206 | [-0.018757, 0.016966] | 0.5713 |
| redownload_bytes | -6205.6 | [-14561, 3667.3] | 0.9084 |
| total_bytes | -62483 | [-1.2498e+05, -7253.5] | 0.9865 |
| ssim_db_mean | -0.01526 | [-0.022098, -0.0091825] | 0.0001 |
| ssim_db_abs_change | 0.0013077 | [-0.00024789, 0.0028644] | 0.0515 |
| puffer_objective | -0.022674 | [-0.047209, -0.0024498] | 0.0123 |
| ssim_db_switch_part | -0.00033772 | [-0.0018241, 0.0010607] | 0.6734 |

### normal (n=992, recordings=987)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 29.038 | [23.311, 34.533] | 1.0000 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | 0.024387 | [-0.019355, 0.059668] | 0.8809 |
| p1203_o46 | 0.0036217 | [0.00068208, 0.006018] | 0.9915 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 0.00079166 | [3.2129e-05, 0.0019206] | 0.0078 |
| delivered_bitrate_kbps | 27.707 | [22.147, 33.003] | 1.0000 |
| switch_count | -0.24899 | [-0.27851, -0.22042] | 1.0000 |
| switch_magnitude_rungs | -0.0010081 | [-0.018109, 0.012168] | 0.5444 |
| switch_magnitude_kbps | -11.396 | [-34.161, 3.5383] | 0.8647 |
| yin_qoe_vmaf | 0.031001 | [-0.020197, 0.072469] | 0.8975 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | -0.26172 | [-0.52398, -0.055339] | 0.0078 |
| vmaf_p5 | -0.18489 | [-0.54213, 0.099485] | 0.1210 |
| worst_segment_bitrate_kbps | -2.3831 | [-4.7661, -0.51701] | 0.0078 |
| worst_switch_step_rungs | 0.25403 | [0.22558, 0.28384] | 0.0001 |
| redownload_bytes | -3.6593e+05 | [-3.8707e+05, -3.4614e+05] | 1.0000 |
| total_bytes | -39498 | [-1.0168e+05, 16271] | 0.9119 |
| ssim_db_mean | 0.032884 | [0.025866, 0.039401] | 1.0000 |
| ssim_db_abs_change | -0.0031425 | [-0.0037391, -0.0025297] | 1.0000 |
| puffer_objective | 0.035963 | [0.028795, 0.042752] | 1.0000 |
| ssim_db_switch_part | 7.5179e-05 | [-0.00024747, 0.00037977] | 0.3172 |
