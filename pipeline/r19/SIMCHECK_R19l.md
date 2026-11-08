# R19 simulator development check: r19l vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=6.834 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 6.834 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 29.87 |
| dashjs_throughput:rebuffer_ratio | 6.83 |
| dashjs_throughput:vmaf_mean | 33.98 |
| dashjs_bola:yin_qoe_bitrate | 31.72 |
| dashjs_bola:vmaf_mean | 41.34 |
| robustmpc:yin_qoe_bitrate | 57.86 |
| robustmpc:rebuffer_ratio | 32.83 |
| robustmpc:vmaf_mean | 34.43 |
| fugu:yin_qoe_bitrate | 13.13 |
| fugu:rebuffer_ratio | 38.63 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -38.699 [-52.279, -24.544]
- vmaf_p5 vs fugu: -0.79823 [-1.0349, -0.5593]
- total_bytes vs dashjs_bola: -2.8795e+05 [-4.9191e+05, -91441]
- ssim_db_abs_change vs fugu: -0.015872 [-0.020863, -0.010739]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.0004498, z 2.13; fugu:vmaf_mean: advantage 0.32763, z 8.27

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 22.986 | [19.735, 26.068] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | -3.5057e-05 | [-0.00019364, 0.00010766] | 0.0 | 0.3317 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.051763 | [-0.076708, -0.027514] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 22.986 | [19.735, 26.068] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | -0.051763 | [-0.076708, -0.027514] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 22.986 | [19.735, 26.068] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | -3.5057e-05 | [-0.00019364, 0.00010766] | 0.0 | 0.3317 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.051763 | [-0.076708, -0.027514] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 22.986 | [19.735, 26.068] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | -3.5057e-05 | [-0.00019364, 0.00010766] | 0.0 | 0.3317 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 4000,
 "changed_vs_R15": 1791,
 "changed_slow": 186,
 "segment0_abandoned_variant": 111,
 "segment0_abandoned_dashjs_throughput": 111,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [],
 "changed_without_seg0_abandon": 1680,
 "changed_ids_head": [
  0,
  1,
  3,
  5,
  8,
  11,
  12,
  13,
  14,
  15
 ]
}
```

## startup_time_s: ML advantage over dash.js arms (positive = ML starts faster)

| stratum | arm | vs Thr (s) | 95% CI | vs BOLA (s) | 95% CI |
|---|---|---|---|---|---|
| pooled | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| pooled | R15 | -0.0400 | [-0.0579, -0.0249] | -0.0400 | [-0.0579, -0.0249] |
| slow | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| slow | R15 | -0.0805 | [-0.1160, -0.0504] | -0.0805 | [-0.1160, -0.0504] |
| normal | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| normal | R15 | 0.0004 | [0.0000, 0.0010] | 0.0004 | [0.0000, 0.0010] |

Mean startup (s): {"pooled": {"variant": 0.60601066075, "R15": 0.6460436367499999, "dashjs_throughput": 0.60601066075, "dashjs_bola": 0.60601066075}, "slow": {"variant": 1.0707495829999998, "R15": 1.151209446, "dashjs_throughput": 1.0707495829999998, "dashjs_bola": 1.0707495829999998}, "normal": {"variant": 0.1412717385, "R15": 0.1408778275, "dashjs_throughput": 0.1412717385, "dashjs_bola": 0.1412717385}}

## Paired variant - R15, every metric (mean variant - R15; p = one-sided that the variant is worse)

### pooled (n=4000, recordings=3625)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 22.986 | [19.735, 26.068] | 1.0000 |
| rebuffer_ratio | 3.5057e-05 | [-0.00010766, 0.00019364] | 0.3317 |
| vmaf_mean | -0.051763 | [-0.076708, -0.027514] | 0.0001 |
| p1203_o46 | 0.0023996 | [0.00084039, 0.0038872] | 0.9983 |
| stall_count | -0.027 | [-0.04725, -0.010227] | 0.9997 |
| stall_duration_s | 0.01225 | [-0.0075302, 0.034644] | 0.1214 |
| startup_time_s | -0.040033 | [-0.057879, -0.024937] | 1.0000 |
| delivered_bitrate_kbps | 20.603 | [17.665, 23.433] | 1.0000 |
| switch_count | -0.2145 | [-0.23562, -0.19356] | 1.0000 |
| switch_magnitude_rungs | -0.03 | [-0.051206, -0.0087694] | 0.9977 |
| switch_magnitude_kbps | 1.8487 | [-13.278, 17.94] | 0.4070 |
| yin_qoe_vmaf | 0.026771 | [-0.024039, 0.074086] | 0.8648 |
| worst_stall_s | 0.0093981 | [-0.0063755, 0.029326] | 0.1523 |
| worst_segment_vmaf | -0.39892 | [-0.51729, -0.28926] | 0.0001 |
| vmaf_p5 | -0.39823 | [-0.55738, -0.24607] | 0.0001 |
| worst_segment_bitrate_kbps | -2.5627 | [-3.4777, -1.7242] | 0.0001 |
| worst_switch_step_rungs | 0.18125 | [0.16613, 0.19656] | 0.0001 |
| redownload_bytes | -2.2071e+05 | [-2.3178e+05, -2.098e+05] | 1.0000 |
| total_bytes | 21958 | [-10745, 52240] | 0.0878 |
| ssim_db_mean | 0.019582 | [0.016018, 0.02306] | 1.0000 |
| ssim_db_abs_change | -0.0014022 | [-0.0020221, -0.00077225] | 1.0000 |
| puffer_objective | 0.016056 | [0.0064847, 0.024645] | 0.9989 |
| ssim_db_switch_part | 0.00025542 | [-0.00031822, 0.00082699] | 0.1891 |

### slow (n=2000, recordings=1693)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 1.6335 | [-3.1714, 6.1569] | 0.7656 |
| rebuffer_ratio | 6.7999e-05 | [-0.00021332, 0.00037592] | 0.3401 |
| vmaf_mean | -0.17847 | [-0.22217, -0.13758] | 0.0001 |
| p1203_o46 | -0.0021127 | [-0.0046229, 0.00027794] | 0.0442 |
| stall_count | -0.0575 | [-0.096422, -0.025086] | 0.9998 |
| stall_duration_s | 0.0243 | [-0.014155, 0.067355] | 0.1137 |
| startup_time_s | -0.08046 | [-0.116, -0.050395] | 1.0000 |
| delivered_bitrate_kbps | -1.658 | [-5.716, 1.8979] | 0.1991 |
| switch_count | -0.0965 | [-0.13141, -0.063953] | 1.0000 |
| switch_magnitude_rungs | -0.0695 | [-0.11133, -0.029295] | 0.9997 |
| switch_magnitude_kbps | -4.3725 | [-30.808, 23.332] | 0.6234 |
| yin_qoe_vmaf | -0.033268 | [-0.1271, 0.056068] | 0.2412 |
| worst_stall_s | 0.019026 | [-0.012788, 0.057416] | 0.1389 |
| worst_segment_vmaf | -0.64057 | [-0.83568, -0.46269] | 0.0001 |
| vmaf_p5 | -0.85506 | [-1.1191, -0.61232] | 0.0001 |
| worst_segment_bitrate_kbps | -3.7876 | [-5.1603, -2.548] | 0.0001 |
| worst_switch_step_rungs | 0.014 | [-0.0015122, 0.029132] | 0.0419 |
| redownload_bytes | -17275 | [-25866, -8402.4] | 0.9996 |
| total_bytes | -42765 | [-93222, 302.17] | 0.9735 |
| ssim_db_mean | -0.01149 | [-0.016295, -0.0070477] | 0.0001 |
| ssim_db_abs_change | 0.0010896 | [-2.6352e-05, 0.0022452] | 0.0283 |
| puffer_objective | -0.022278 | [-0.039894, -0.0066074] | 0.0021 |
| ssim_db_switch_part | -0.0003053 | [-0.0013969, 0.00079012] | 0.7048 |

### normal (n=2000, recordings=1953)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 44.338 | [40.2, 48.356] | 1.0000 |
| rebuffer_ratio | 2.1149e-06 | [-1.3686e-05, 1.8493e-05] | 0.3629 |
| vmaf_mean | 0.074946 | [0.049831, 0.095846] | 1.0000 |
| p1203_o46 | 0.0069119 | [0.0049925, 0.0086194] | 1.0000 |
| stall_count | 0.0035 | [0.000499, 0.0074925] | 0.0203 |
| stall_duration_s | 0.00020118 | [-0.00142, 0.0018688] | 0.3638 |
| startup_time_s | 0.00039391 | [1.6666e-05, 0.00097084] | 0.0025 |
| delivered_bitrate_kbps | 42.864 | [38.85, 46.748] | 1.0000 |
| switch_count | -0.3325 | [-0.35579, -0.30943] | 1.0000 |
| switch_magnitude_rungs | 0.0095 | [-0.001999, 0.021163] | 0.0563 |
| switch_magnitude_kbps | 8.07 | [-7.4576, 24.338] | 0.1574 |
| yin_qoe_vmaf | 0.086809 | [0.05736, 0.11113] | 1.0000 |
| worst_stall_s | -0.00022949 | [-0.0022312, 0.0012994] | 0.5461 |
| worst_segment_vmaf | -0.15726 | [-0.29954, -0.047519] | 0.0025 |
| vmaf_p5 | 0.058595 | [-0.13704, 0.2155] | 0.7501 |
| worst_segment_bitrate_kbps | -1.3379 | [-2.6389, -0.31075] | 0.0041 |
| worst_switch_step_rungs | 0.3485 | [0.32515, 0.37151] | 0.0001 |
| redownload_bytes | -4.2414e+05 | [-4.3851e+05, -4.1009e+05] | 1.0000 |
| total_bytes | 86681 | [43386, 1.2719e+05] | 0.0002 |
| ssim_db_mean | 0.050655 | [0.045762, 0.055331] | 1.0000 |
| ssim_db_abs_change | -0.0038941 | [-0.0043376, -0.0034466] | 1.0000 |
| puffer_objective | 0.054391 | [0.049327, 0.059259] | 1.0000 |
| ssim_db_switch_part | 0.00081614 | [0.00054434, 0.001095] | 0.0001 |
