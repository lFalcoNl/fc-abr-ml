# R19 simulator development check: r19c vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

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
| dashjs_throughput:yin_qoe_bitrate | 19.53 |
| dashjs_throughput:rebuffer_ratio | 4.14 |
| dashjs_throughput:vmaf_mean | 24.96 |
| dashjs_bola:yin_qoe_bitrate | 21.06 |
| dashjs_bola:vmaf_mean | 29.76 |
| robustmpc:yin_qoe_bitrate | 40.68 |
| robustmpc:rebuffer_ratio | 25.11 |
| robustmpc:vmaf_mean | 23.54 |
| fugu:yin_qoe_bitrate | 9.42 |
| fugu:rebuffer_ratio | 28.44 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -59.942 [-79.316, -40.732]
- vmaf_p5 vs fugu: -1.0087 [-1.3634, -0.65732]
- ssim_db_abs_change vs fugu: -0.01561 [-0.02232, -0.008738]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00040793, z 1.45; fugu:vmaf_mean: advantage 0.28819, z 5.20

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | -3.0725 | [-6.7149, 0.28408] | 0.0 | 0.0380 | 0.3800 | False | 0.2660 | False |  |
| dashjs_throughput | rebuffer_ratio | 3.38e-05 | [-0.0001336, 0.00018776] | 0.0 | 0.6776 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.12236 | [-0.16129, -0.087014] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | -3.0725 | [-6.7149, 0.28408] | 0.0 | 0.0380 | 0.3800 | False | 0.2660 | False |  |
| dashjs_bola | vmaf_mean | -0.12236 | [-0.16129, -0.087014] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | -3.0725 | [-6.7149, 0.28408] | 0.0 | 0.0380 | 0.3800 | False | 0.2660 | False |  |
| robustmpc | rebuffer_ratio | 3.38e-05 | [-0.0001336, 0.00018776] | 0.0 | 0.6776 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.12236 | [-0.16129, -0.087014] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | -3.0725 | [-6.7149, 0.28408] | 0.0 | 0.0380 | 0.3800 | False | 0.2660 | False |  |
| fugu | rebuffer_ratio | 3.38e-05 | [-0.0001336, 0.00018776] | 0.0 | 0.6776 | 1.0000 | False | 1.0000 | False |  |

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
| yin_qoe_bitrate | -3.0725 | [-6.7149, 0.28408] | 0.0380 |
| rebuffer_ratio | -3.38e-05 | [-0.00018776, 0.0001336] | 0.6776 |
| vmaf_mean | -0.12236 | [-0.16129, -0.087014] | 0.0001 |
| p1203_o46 | -0.0021076 | [-0.004095, -0.00021173] | 0.0141 |
| stall_count | -0.0335 | [-0.056029, -0.013513] | 0.9997 |
| stall_duration_s | 0.0077279 | [-0.016586, 0.036395] | 0.3064 |
| startup_time_s | -0.044161 | [-0.07503, -0.019067] | 1.0000 |
| delivered_bitrate_kbps | -5.1759 | [-8.3193, -2.3424] | 0.0002 |
| switch_count | -0.032 | [-0.05334, -0.012401] | 0.9995 |
| switch_magnitude_rungs | -0.029 | [-0.054809, -0.0039623] | 0.9884 |
| switch_magnitude_kbps | -5.825 | [-22.198, 10.539] | 0.7637 |
| yin_qoe_vmaf | -0.040405 | [-0.10463, 0.016692] | 0.0860 |
| worst_stall_s | 0.0060448 | [-0.0064367, 0.023418] | 0.2301 |
| worst_segment_vmaf | -0.492 | [-0.69443, -0.31303] | 0.0001 |
| vmaf_p5 | -0.65933 | [-0.91764, -0.42501] | 0.0001 |
| worst_segment_bitrate_kbps | -3.3292 | [-4.9466, -1.9415] | 0.0001 |
| worst_switch_step_rungs | -0.0025 | [-0.011506, 0.0065525] | 0.7169 |
| redownload_bytes | 1440.9 | [-1761.8, 5783.3] | 0.2424 |
| total_bytes | -61836 | [-1.0138e+05, -26079] | 0.9999 |
| ssim_db_mean | -0.011417 | [-0.015624, -0.0075928] | 0.0001 |
| ssim_db_abs_change | 0.0006513 | [-0.00015783, 0.001477] | 0.0547 |
| puffer_objective | -0.015146 | [-0.027716, -0.0044257] | 0.0016 |
| ssim_db_switch_part | -0.00019237 | [-0.00091038, 0.00050667] | 0.6981 |

### slow (n=1008, recordings=902)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -1.9869 | [-8.081, 3.567] | 0.2656 |
| rebuffer_ratio | -6.7063e-05 | [-0.00036513, 0.00027108] | 0.6718 |
| vmaf_mean | -0.19998 | [-0.26583, -0.13956] | 0.0001 |
| p1203_o46 | -0.0013904 | [-0.0044635, 0.00157] | 0.1836 |
| stall_count | -0.066468 | [-0.11254, -0.026785] | 0.9995 |
| stall_duration_s | 0.015333 | [-0.031761, 0.072733] | 0.2935 |
| startup_time_s | -0.088399 | [-0.15222, -0.039456] | 1.0000 |
| delivered_bitrate_kbps | -6.2193 | [-11.131, -1.8204] | 0.0016 |
| switch_count | -0.060516 | [-0.10231, -0.021696] | 0.9989 |
| switch_magnitude_rungs | -0.0625 | [-0.1135, -0.012024] | 0.9932 |
| switch_magnitude_kbps | -8.2788 | [-37.793, 22.421] | 0.7037 |
| yin_qoe_vmaf | -0.030034 | [-0.1456, 0.077541] | 0.3168 |
| worst_stall_s | 0.011994 | [-0.012455, 0.04563] | 0.2251 |
| worst_segment_vmaf | -0.71862 | [-1.0324, -0.44261] | 0.0001 |
| vmaf_p5 | -0.95668 | [-1.3612, -0.59516] | 0.0001 |
| worst_segment_bitrate_kbps | -4.2603 | [-6.5195, -2.3627] | 0.0001 |
| worst_switch_step_rungs | -0.012897 | [-0.029384, 0.0039216] | 0.9468 |
| redownload_bytes | 4266 | [-1838.1, 12689] | 0.1140 |
| total_bytes | -70655 | [-1.3245e+05, -16684] | 0.9958 |
| ssim_db_mean | -0.017173 | [-0.023936, -0.011232] | 0.0001 |
| ssim_db_abs_change | 0.0013362 | [-0.00021205, 0.0028777] | 0.0446 |
| puffer_objective | -0.024615 | [-0.049196, -0.0043257] | 0.0068 |
| ssim_db_switch_part | -0.00042305 | [-0.0018876, 0.00096332] | 0.7226 |

### normal (n=992, recordings=987)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -4.1757 | [-8.3999, -0.85052] | 0.0078 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | -0.043491 | [-0.08699, -0.0087383] | 0.0078 |
| p1203_o46 | -0.0028364 | [-0.0056785, -0.00057541] | 0.0078 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 0.00079166 | [3.2129e-05, 0.0019206] | 0.0078 |
| delivered_bitrate_kbps | -4.1156 | [-8.2915, -0.79635] | 0.0078 |
| switch_count | -0.0030242 | [-0.0080727, 0] | 1.0000 |
| switch_magnitude_rungs | 0.0050403 | [-0.0050251, 0.015136] | 0.1749 |
| switch_magnitude_kbps | -3.3317 | [-15.908, 4.1364] | 0.6359 |
| yin_qoe_vmaf | -0.050944 | [-0.10183, -0.010136] | 0.0078 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | -0.26172 | [-0.52398, -0.055339] | 0.0078 |
| vmaf_p5 | -0.35718 | [-0.7147, -0.07276] | 0.0078 |
| worst_segment_bitrate_kbps | -2.3831 | [-4.7661, -0.51701] | 0.0078 |
| worst_switch_step_rungs | 0.0080645 | [0.001007, 0.017206] | 0.0191 |
| redownload_bytes | -1429.7 | [-3197.7, -152.21] | 0.9887 |
| total_bytes | -52875 | [-1.0628e+05, -10202] | 1.0000 |
| ssim_db_mean | -0.0055682 | [-0.011123, -0.0011135] | 0.0078 |
| ssim_db_abs_change | -4.4635e-05 | [-0.00038095, 0.00037119] | 0.6206 |
| puffer_objective | -0.0055245 | [-0.01107, -0.001037] | 0.0078 |
| ssim_db_switch_part | 4.2026e-05 | [-5.4035e-05, 0.0001707] | 0.2617 |
