# R19 simulator development check: r19l vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**FAIL** per the DECISIONS criterion: gate_holds=True, min primary z=3.614 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 3.614 | False |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 21.52 |
| dashjs_throughput:rebuffer_ratio | 3.61 |
| dashjs_throughput:vmaf_mean | 25.62 |
| dashjs_bola:yin_qoe_bitrate | 22.94 |
| dashjs_bola:vmaf_mean | 30.35 |
| robustmpc:yin_qoe_bitrate | 43.59 |
| robustmpc:rebuffer_ratio | 25.17 |
| robustmpc:vmaf_mean | 24.29 |
| fugu:yin_qoe_bitrate | 9.85 |
| fugu:rebuffer_ratio | 28.47 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -36.478 [-55.889, -17.271]
- vmaf_p5 vs fugu: -0.86801 [-1.2218, -0.51484]
- ssim_db_abs_change vs fugu: -0.013858 [-0.020525, -0.0070834]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00029279, z 0.99; fugu:vmaf_mean: advantage 0.34135, z 6.19

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 20.177 | [15.302, 24.847] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | -8.1349e-05 | [-0.00030772, 0.00011447] | 0.0 | 0.2346 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.069203 | [-0.10902, -0.033493] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 20.177 | [15.302, 24.847] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | -0.069203 | [-0.10902, -0.033493] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 20.177 | [15.302, 24.847] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | -8.1349e-05 | [-0.00030772, 0.00011447] | 0.0 | 0.2346 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.069203 | [-0.10902, -0.033493] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 20.177 | [15.302, 24.847] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | -8.1349e-05 | [-0.00030772, 0.00011447] | 0.0 | 0.2346 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 885,
 "changed_slow": 87,
 "segment0_abandoned_variant": 54,
 "segment0_abandoned_dashjs_throughput": 54,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [],
 "changed_without_seg0_abandon": 831,
 "changed_ids_head": [
  1,
  3,
  5,
  11,
  13,
  15,
  23,
  25,
  27,
  33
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
| yin_qoe_bitrate | 20.177 | [15.302, 24.847] | 1.0000 |
| rebuffer_ratio | 8.1349e-05 | [-0.00011447, 0.00030772] | 0.2346 |
| vmaf_mean | -0.069203 | [-0.10902, -0.033493] | 0.0001 |
| p1203_o46 | 0.0014194 | [-0.0011927, 0.003841] | 0.8615 |
| stall_count | -0.025 | [-0.049181, -0.002985] | 0.9879 |
| stall_duration_s | 0.022141 | [-0.0073151, 0.05597] | 0.0812 |
| startup_time_s | -0.044161 | [-0.07503, -0.019067] | 1.0000 |
| delivered_bitrate_kbps | 18.288 | [14.056, 22.385] | 1.0000 |
| switch_count | -0.205 | [-0.23406, -0.17647] | 1.0000 |
| switch_magnitude_rungs | -0.015 | [-0.046524, 0.016137] | 0.8293 |
| switch_magnitude_kbps | 7.89 | [-19.412, 35.822] | 0.2874 |
| yin_qoe_vmaf | -0.0087123 | [-0.084792, 0.058024] | 0.4145 |
| worst_stall_s | 0.016105 | [-0.0027323, 0.041764] | 0.0581 |
| worst_segment_vmaf | -0.492 | [-0.69443, -0.31303] | 0.0001 |
| vmaf_p5 | -0.5186 | [-0.77767, -0.28274] | 0.0001 |
| worst_segment_bitrate_kbps | -3.39 | [-5.013, -1.9881] | 0.0001 |
| worst_switch_step_rungs | 0.1825 | [0.16142, 0.20347] | 0.0001 |
| redownload_bytes | -2.1698e+05 | [-2.3195e+05, -2.0221e+05] | 1.0000 |
| total_bytes | -3333.3 | [-51853, 41968] | 0.5497 |
| ssim_db_mean | 0.016974 | [0.011715, 0.022044] | 1.0000 |
| ssim_db_abs_change | -0.0011011 | [-0.0020201, -0.00018829] | 0.9890 |
| puffer_objective | 0.0091964 | [-0.0057729, 0.02233] | 0.8975 |
| ssim_db_switch_part | 0.00056596 | [-0.00022153, 0.0013574] | 0.0837 |

### slow (n=1008, recordings=902)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -1.1395 | [-8.6431, 5.7534] | 0.3895 |
| rebuffer_ratio | 0.00016141 | [-0.00022866, 0.00061236] | 0.2338 |
| vmaf_mean | -0.19162 | [-0.25755, -0.13047] | 0.0001 |
| p1203_o46 | -0.0035466 | [-0.0079636, 0.00050665] | 0.0437 |
| stall_count | -0.049603 | [-0.097537, -0.0050709] | 0.9878 |
| stall_duration_s | 0.04393 | [-0.012712, 0.11256] | 0.0735 |
| startup_time_s | -0.088399 | [-0.15222, -0.039456] | 1.0000 |
| delivered_bitrate_kbps | -3.4631 | [-9.4701, 1.7733] | 0.1103 |
| switch_count | -0.077381 | [-0.12363, -0.03356] | 0.9999 |
| switch_magnitude_rungs | -0.040675 | [-0.099706, 0.018037] | 0.9131 |
| switch_magnitude_kbps | 9.0129 | [-36.007, 56.534] | 0.3469 |
| yin_qoe_vmaf | -0.080448 | [-0.21895, 0.046027] | 0.1197 |
| worst_stall_s | 0.031955 | [-0.0047906, 0.081175] | 0.0544 |
| worst_segment_vmaf | -0.71862 | [-1.0324, -0.44261] | 0.0001 |
| vmaf_p5 | -0.93031 | [-1.3369, -0.56727] | 0.0001 |
| worst_segment_bitrate_kbps | -4.3809 | [-6.677, -2.4348] | 0.0001 |
| worst_switch_step_rungs | 0.015873 | [-0.0039723, 0.036489] | 0.0686 |
| redownload_bytes | -15918 | [-25811, -5184.6] | 0.9983 |
| total_bytes | -61667 | [-1.3629e+05, 2382.2] | 0.9709 |
| ssim_db_mean | -0.013302 | [-0.020567, -0.006742] | 0.0001 |
| ssim_db_abs_change | 0.0017152 | [8.4213e-05, 0.0033589] | 0.0199 |
| puffer_objective | -0.032555 | [-0.061399, -0.0081681] | 0.0022 |
| ssim_db_switch_part | 0.00041394 | [-0.0011559, 0.0019337] | 0.3015 |

### normal (n=992, recordings=987)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 41.838 | [35.614, 47.829] | 1.0000 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | 0.055194 | [0.011192, 0.091292] | 0.9921 |
| p1203_o46 | 0.0064655 | [0.0034878, 0.0089195] | 0.9998 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 0.00079166 | [3.2129e-05, 0.0019206] | 0.0078 |
| delivered_bitrate_kbps | 40.389 | [34.373, 46.148] | 1.0000 |
| switch_count | -0.33468 | [-0.36858, -0.30211] | 1.0000 |
| switch_magnitude_rungs | 0.011089 | [-0.01007, 0.031313] | 0.1474 |
| switch_magnitude_kbps | 6.749 | [-22.343, 34.441] | 0.3046 |
| yin_qoe_vmaf | 0.06418 | [0.012995, 0.10659] | 0.9920 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | -0.26172 | [-0.52398, -0.055339] | 0.0078 |
| vmaf_p5 | -0.10024 | [-0.45489, 0.18553] | 0.2676 |
| worst_segment_bitrate_kbps | -2.3831 | [-4.7661, -0.51701] | 0.0078 |
| worst_switch_step_rungs | 0.35181 | [0.31923, 0.38593] | 0.0001 |
| redownload_bytes | -4.2129e+05 | [-4.414e+05, -4.0164e+05] | 1.0000 |
| total_bytes | 55942 | [-11368, 1.1827e+05] | 0.0521 |
| ssim_db_mean | 0.047738 | [0.040323, 0.054784] | 1.0000 |
| ssim_db_abs_change | -0.0039627 | [-0.0046374, -0.0032836] | 1.0000 |
| puffer_objective | 0.051621 | [0.044006, 0.059014] | 1.0000 |
| ssim_db_switch_part | 0.00072044 | [0.00033379, 0.0011128] | 0.0003 |
