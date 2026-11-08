# R19 simulator development check: r19b vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=4.092 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 4.092 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 19.44 |
| dashjs_throughput:rebuffer_ratio | 4.09 |
| dashjs_throughput:vmaf_mean | 24.94 |
| dashjs_bola:yin_qoe_bitrate | 20.98 |
| dashjs_bola:vmaf_mean | 29.75 |
| robustmpc:yin_qoe_bitrate | 40.55 |
| robustmpc:rebuffer_ratio | 25.08 |
| robustmpc:vmaf_mean | 23.50 |
| fugu:yin_qoe_bitrate | 9.41 |
| fugu:rebuffer_ratio | 28.53 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -60.317 [-79.737, -40.961]
- vmaf_p5 vs fugu: -1.008 [-1.3626, -0.65707]
- ssim_db_abs_change vs fugu: -0.01645 [-0.023221, -0.009589]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00040079, z 1.40; fugu:vmaf_mean: advantage 0.28142, z 5.07

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | -3.5786 | [-7.0817, -0.48917] | 0.0 | 0.0103 | 0.1030 | False | 0.0721 | False |  |
| dashjs_throughput | rebuffer_ratio | 2.6655e-05 | [-0.00013636, 0.00017789] | 0.0 | 0.6463 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.12913 | [-0.17053, -0.091722] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | -3.5786 | [-7.0817, -0.48917] | 0.0 | 0.0103 | 0.1030 | False | 0.0721 | False |  |
| dashjs_bola | vmaf_mean | -0.12913 | [-0.17053, -0.091722] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | -3.5786 | [-7.0817, -0.48917] | 0.0 | 0.0103 | 0.1030 | False | 0.0721 | False |  |
| robustmpc | rebuffer_ratio | 2.6655e-05 | [-0.00013636, 0.00017789] | 0.0 | 0.6463 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.12913 | [-0.17053, -0.091722] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | -3.5786 | [-7.0817, -0.48917] | 0.0 | 0.0103 | 0.1030 | False | 0.0721 | False |  |
| fugu | rebuffer_ratio | 2.6655e-05 | [-0.00013636, 0.00017789] | 0.0 | 0.6463 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 54,
 "changed_slow": 49,
 "segment0_abandoned_variant": 54,
 "segment0_abandoned_dashjs_throughput": 54,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [],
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
| yin_qoe_bitrate | -3.5786 | [-7.0817, -0.48917] | 0.0103 |
| rebuffer_ratio | -2.6655e-05 | [-0.00017789, 0.00013636] | 0.6463 |
| vmaf_mean | -0.12913 | [-0.17053, -0.091722] | 0.0001 |
| p1203_o46 | -0.0022745 | [-0.0043462, -0.000281] | 0.0115 |
| stall_count | -0.031 | [-0.053919, -0.011887] | 0.9998 |
| stall_duration_s | 0.0086429 | [-0.015407, 0.036812] | 0.2804 |
| startup_time_s | -0.044161 | [-0.07503, -0.019067] | 1.0000 |
| delivered_bitrate_kbps | -5.5511 | [-8.601, -2.8999] | 0.0001 |
| switch_count | -0.0385 | [-0.062187, -0.017215] | 0.9999 |
| switch_magnitude_rungs | -0.0355 | [-0.062812, -0.0090222] | 0.9968 |
| switch_magnitude_kbps | -5.65 | [-20.599, 9.5098] | 0.7748 |
| yin_qoe_vmaf | -0.053031 | [-0.11727, 0.0034762] | 0.0334 |
| worst_stall_s | 0.0034038 | [-0.0086799, 0.020654] | 0.3590 |
| worst_segment_vmaf | -0.48747 | [-0.68988, -0.30951] | 0.0001 |
| vmaf_p5 | -0.65858 | [-0.91671, -0.42417] | 0.0001 |
| worst_segment_bitrate_kbps | -3.3766 | [-5.0172, -1.973] | 0.0001 |
| worst_switch_step_rungs | -0.0025 | [-0.011466, 0.0065459] | 0.7180 |
| redownload_bytes | 11640 | [4555.1, 19811] | 0.0002 |
| total_bytes | -55848 | [-91011, -26070] | 1.0000 |
| ssim_db_mean | -0.012221 | [-0.016622, -0.0082634] | 0.0001 |
| ssim_db_abs_change | 0.0014906 | [0.00061467, 0.0024002] | 0.0002 |
| puffer_objective | -0.017139 | [-0.029444, -0.0066187] | 0.0006 |
| ssim_db_switch_part | -0.00032 | [-0.0010437, 0.0004064] | 0.8079 |

### slow (n=1008, recordings=902)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -3.1774 | [-8.8716, 1.8266] | 0.1197 |
| rebuffer_ratio | -5.2887e-05 | [-0.00034791, 0.00027862] | 0.6459 |
| vmaf_mean | -0.21359 | [-0.28619, -0.14679] | 0.0001 |
| p1203_o46 | -0.001739 | [-0.0050096, 0.0014207] | 0.1455 |
| stall_count | -0.061508 | [-0.10754, -0.022526] | 0.9999 |
| stall_duration_s | 0.017149 | [-0.029662, 0.073978] | 0.2638 |
| startup_time_s | -0.088399 | [-0.15222, -0.039456] | 1.0000 |
| delivered_bitrate_kbps | -7.2113 | [-11.991, -3.2698] | 0.0001 |
| switch_count | -0.078373 | [-0.12501, -0.035964] | 0.9998 |
| switch_magnitude_rungs | -0.079365 | [-0.13268, -0.030059] | 0.9990 |
| switch_magnitude_kbps | -11.701 | [-37.395, 15.897] | 0.8119 |
| yin_qoe_vmaf | -0.054598 | [-0.16823, 0.050119] | 0.1713 |
| worst_stall_s | 0.0067535 | [-0.016968, 0.040063] | 0.3583 |
| worst_segment_vmaf | -0.70963 | [-1.021, -0.4353] | 0.0001 |
| vmaf_p5 | -0.9552 | [-1.3586, -0.59393] | 0.0001 |
| worst_segment_bitrate_kbps | -4.3543 | [-6.68, -2.3996] | 0.0001 |
| worst_switch_step_rungs | -0.012897 | [-0.029499, 0.0029762] | 0.9526 |
| redownload_bytes | 12615 | [3175.1, 24188] | 0.0016 |
| total_bytes | -74923 | [-1.3188e+05, -28757] | 1.0000 |
| ssim_db_mean | -0.018855 | [-0.026067, -0.012426] | 0.0001 |
| ssim_db_abs_change | 0.0027456 | [0.0010093, 0.0045588] | 0.0007 |
| puffer_objective | -0.028405 | [-0.052341, -0.0086154] | 0.0016 |
| ssim_db_switch_part | -0.00088477 | [-0.0023618, 0.00051399] | 0.8928 |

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
