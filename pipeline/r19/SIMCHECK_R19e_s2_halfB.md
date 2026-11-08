# R19 simulator development check: r19e_s2 vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=4.039 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 4.039 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 19.44 |
| dashjs_throughput:rebuffer_ratio | 4.04 |
| dashjs_throughput:vmaf_mean | 24.95 |
| dashjs_bola:yin_qoe_bitrate | 20.97 |
| dashjs_bola:vmaf_mean | 29.76 |
| robustmpc:yin_qoe_bitrate | 40.55 |
| robustmpc:rebuffer_ratio | 25.10 |
| robustmpc:vmaf_mean | 23.50 |
| fugu:yin_qoe_bitrate | 9.41 |
| fugu:rebuffer_ratio | 28.57 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -60.3 [-79.737, -40.961]
- vmaf_p5 vs fugu: -1.0069 [-1.3608, -0.65576]
- ssim_db_abs_change vs fugu: -0.016392 [-0.023156, -0.0095093]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00038503, z 1.35; fugu:vmaf_mean: advantage 0.28351, z 5.13

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | -3.6551 | [-7.1725, -0.56688] | 0.0 | 0.0091 | 0.0910 | False | 0.0637 | False |  |
| dashjs_throughput | rebuffer_ratio | 1.0897e-05 | [-0.00015102, 0.00015693] | 0.0 | 0.5718 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.12705 | [-0.16808, -0.090212] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | -3.6551 | [-7.1725, -0.56688] | 0.0 | 0.0091 | 0.0910 | False | 0.0637 | False |  |
| dashjs_bola | vmaf_mean | -0.12705 | [-0.16808, -0.090212] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | -3.6551 | [-7.1725, -0.56688] | 0.0 | 0.0091 | 0.0910 | False | 0.0637 | False |  |
| robustmpc | rebuffer_ratio | 1.0897e-05 | [-0.00015102, 0.00015693] | 0.0 | 0.5718 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.12705 | [-0.16808, -0.090212] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | -3.6551 | [-7.1725, -0.56688] | 0.0 | 0.0091 | 0.0910 | False | 0.0637 | False |  |
| fugu | rebuffer_ratio | 1.0897e-05 | [-0.00015102, 0.00015693] | 0.0 | 0.5718 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 53,
 "changed_slow": 48,
 "segment0_abandoned_variant": 53,
 "segment0_abandoned_dashjs_throughput": 54,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [
  2207
 ],
 "changed_without_seg0_abandon": 0,
 "changed_ids_head": [
  111,
  123,
  125,
  187,
  191,
  237,
  273,
  469,
  495,
  519
 ]
}
```

## startup_time_s: ML advantage over dash.js arms (positive = ML starts faster)

| stratum | arm | vs Thr (s) | 95% CI | vs BOLA (s) | 95% CI |
|---|---|---|---|---|---|
| pooled | variant | 0.0001 | [0.0000, 0.0004] | 0.0001 | [0.0000, 0.0004] |
| pooled | R15 | -0.0442 | [-0.0750, -0.0191] | -0.0442 | [-0.0750, -0.0191] |
| slow | variant | 0.0003 | [0.0000, 0.0009] | 0.0003 | [0.0000, 0.0009] |
| slow | R15 | -0.0884 | [-0.1522, -0.0395] | -0.0884 | [-0.1522, -0.0395] |
| normal | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| normal | R15 | 0.0008 | [0.0000, 0.0019] | 0.0008 | [0.0000, 0.0019] |

Mean startup (s): {"pooled": {"variant": 0.589219646, "R15": 0.6335239890000001, "dashjs_throughput": 0.5893634340000001, "dashjs_bola": 0.5893634340000001}, "slow": {"variant": 1.0314607767857145, "R15": 1.120145310515873, "dashjs_throughput": 1.031746070436508, "dashjs_bola": 1.031746070436508}, "normal": {"variant": 0.13984559375, "R15": 0.13905393649193548, "dashjs_throughput": 0.13984559375, "dashjs_bola": 0.13984559375}}

## Paired variant - R15, every metric (mean variant - R15; p = one-sided that the variant is worse)

### pooled (n=2000, recordings=1883)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -3.6551 | [-7.1725, -0.56688] | 0.0091 |
| rebuffer_ratio | -1.0897e-05 | [-0.00015693, 0.00015102] | 0.5718 |
| vmaf_mean | -0.12705 | [-0.16808, -0.090212] | 0.0001 |
| p1203_o46 | -0.0024038 | [-0.0044592, -0.00045423] | 0.0076 |
| stall_count | -0.0295 | [-0.052205, -0.010448] | 0.9995 |
| stall_duration_s | 0.01027 | [-0.013392, 0.038419] | 0.2315 |
| startup_time_s | -0.044304 | [-0.075318, -0.019259] | 1.0000 |
| delivered_bitrate_kbps | -5.5343 | [-8.5869, -2.8738] | 0.0001 |
| switch_count | -0.0375 | [-0.061153, -0.016425] | 0.9999 |
| switch_magnitude_rungs | -0.034 | [-0.060848, -0.0075223] | 0.9957 |
| switch_magnitude_kbps | -5.2475 | [-20.143, 9.9399] | 0.7582 |
| yin_qoe_vmaf | -0.054066 | [-0.11817, 0.0024641] | 0.0312 |
| worst_stall_s | 0.00437 | [-0.0075531, 0.021601] | 0.3079 |
| worst_segment_vmaf | -0.48312 | [-0.68378, -0.30492] | 0.0001 |
| vmaf_p5 | -0.65754 | [-0.91536, -0.42345] | 0.0001 |
| worst_segment_bitrate_kbps | -3.352 | [-4.9897, -1.9468] | 0.0001 |
| worst_switch_step_rungs | -0.002 | [-0.010967, 0.0070387] | 0.6798 |
| redownload_bytes | 11640 | [4555.1, 19811] | 0.0002 |
| total_bytes | -55638 | [-90874, -25888] | 1.0000 |
| ssim_db_mean | -0.012066 | [-0.016453, -0.0081276] | 0.0001 |
| ssim_db_abs_change | 0.0014334 | [0.0005634, 0.0023391] | 0.0005 |
| puffer_objective | -0.017579 | [-0.029877, -0.0071228] | 0.0006 |
| ssim_db_switch_part | -0.00032497 | [-0.0010467, 0.00040289] | 0.8113 |

### slow (n=1008, recordings=902)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -3.3293 | [-8.9993, 1.6897] | 0.1075 |
| rebuffer_ratio | -2.1622e-05 | [-0.00030664, 0.00030292] | 0.5768 |
| vmaf_mean | -0.20946 | [-0.28131, -0.14294] | 0.0001 |
| p1203_o46 | -0.0019955 | [-0.0052445, 0.0011303] | 0.1044 |
| stall_count | -0.058532 | [-0.10437, -0.019743] | 0.9993 |
| stall_duration_s | 0.020377 | [-0.025599, 0.076642] | 0.2199 |
| startup_time_s | -0.088685 | [-0.1523, -0.039806] | 1.0000 |
| delivered_bitrate_kbps | -7.1781 | [-11.959, -3.2299] | 0.0001 |
| switch_count | -0.076389 | [-0.12351, -0.033931] | 0.9997 |
| switch_magnitude_rungs | -0.076389 | [-0.13052, -0.027586] | 0.9988 |
| switch_magnitude_kbps | -10.903 | [-36.608, 16.533] | 0.7982 |
| yin_qoe_vmaf | -0.056652 | [-0.16999, 0.048288] | 0.1624 |
| worst_stall_s | 0.0086706 | [-0.014365, 0.041902] | 0.3047 |
| worst_segment_vmaf | -0.701 | [-1.0148, -0.42576] | 0.0001 |
| vmaf_p5 | -0.95313 | [-1.3573, -0.59177] | 0.0001 |
| worst_segment_bitrate_kbps | -4.3055 | [-6.6361, -2.3554] | 0.0001 |
| worst_switch_step_rungs | -0.011905 | [-0.02837, 0.0039254] | 0.9408 |
| redownload_bytes | 12615 | [3175.1, 24188] | 0.0016 |
| total_bytes | -74508 | [-1.313e+05, -28124] | 1.0000 |
| ssim_db_mean | -0.018547 | [-0.025771, -0.012129] | 0.0001 |
| ssim_db_abs_change | 0.0026322 | [0.00089818, 0.0044355] | 0.0008 |
| puffer_objective | -0.029278 | [-0.053327, -0.0094204] | 0.0011 |
| ssim_db_switch_part | -0.00089463 | [-0.0023721, 0.00050512] | 0.8960 |

### normal (n=992, recordings=987)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -3.9862 | [-8.1669, -0.67563] | 0.0078 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | -0.043309 | [-0.086634, -0.008701] | 0.0078 |
| p1203_o46 | -0.0028187 | [-0.0056414, -0.00056313] | 0.0078 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 0.00079166 | [3.2129e-05, 0.0019206] | 0.0078 |
| delivered_bitrate_kbps | -3.8641 | [-7.9393, -0.65161] | 0.0078 |
| switch_count | 0.0020161 | [-0.0020182, 0.0070779] | 0.2896 |
| switch_magnitude_rungs | 0.0090726 | [-0.0040323, 0.026183] | 0.1113 |
| switch_magnitude_kbps | 0.49899 | [-15.272, 14.411] | 0.4434 |
| yin_qoe_vmaf | -0.051438 | [-0.10293, -0.010414] | 0.0078 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | -0.26172 | [-0.52398, -0.055339] | 0.0078 |
| vmaf_p5 | -0.35718 | [-0.7147, -0.07276] | 0.0078 |
| worst_segment_bitrate_kbps | -2.3831 | [-4.7661, -0.51701] | 0.0078 |
| worst_switch_step_rungs | 0.0080645 | [0.001007, 0.017206] | 0.0191 |
| redownload_bytes | 10649 | [844.14, 23297] | 0.0196 |
| total_bytes | -36465 | [-82272, -4540.2] | 1.0000 |
| ssim_db_mean | -0.0054807 | [-0.010972, -0.0010441] | 0.0078 |
| ssim_db_abs_change | 0.00021526 | [3.5209e-06, 0.00058266] | 0.0078 |
| puffer_objective | -0.0056917 | [-0.011404, -0.001045] | 0.0078 |
| ssim_db_switch_part | 0.00025388 | [2.6469e-05, 0.00060622] | 0.0078 |
