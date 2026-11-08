# R19 simulator development check: r19d_f15 vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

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
| dashjs_throughput:yin_qoe_bitrate | 19.91 |
| dashjs_throughput:rebuffer_ratio | 4.14 |
| dashjs_throughput:vmaf_mean | 25.09 |
| dashjs_bola:yin_qoe_bitrate | 21.42 |
| dashjs_bola:vmaf_mean | 29.88 |
| robustmpc:yin_qoe_bitrate | 41.24 |
| robustmpc:rebuffer_ratio | 25.11 |
| robustmpc:vmaf_mean | 23.69 |
| fugu:yin_qoe_bitrate | 9.50 |
| fugu:rebuffer_ratio | 28.44 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -55.485 [-75.009, -36.341]
- vmaf_p5 vs fugu: -0.98043 [-1.3357, -0.62894]
- ssim_db_abs_change vs fugu: -0.015175 [-0.02184, -0.0083363]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00040793, z 1.45; fugu:vmaf_mean: advantage 0.29794, z 5.38

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 1.565 | [-2.2358, 5.0629] | 0.0 | 0.8062 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | 3.38e-05 | [-0.0001336, 0.00018776] | 0.0 | 0.6776 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.11262 | [-0.15141, -0.077236] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 1.565 | [-2.2358, 5.0629] | 0.0 | 0.8062 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | -0.11262 | [-0.15141, -0.077236] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 1.565 | [-2.2358, 5.0629] | 0.0 | 0.8062 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | 3.38e-05 | [-0.0001336, 0.00018776] | 0.0 | 0.6776 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.11262 | [-0.15141, -0.077236] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 1.565 | [-2.2358, 5.0629] | 0.0 | 0.8062 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | 3.38e-05 | [-0.0001336, 0.00018776] | 0.0 | 0.6776 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 151,
 "changed_slow": 53,
 "segment0_abandoned_variant": 54,
 "segment0_abandoned_dashjs_throughput": 54,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [],
 "changed_without_seg0_abandon": 97,
 "changed_ids_head": [
  1,
  23,
  71,
  111,
  119,
  123,
  125,
  169,
  183,
  187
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
| yin_qoe_bitrate | 1.565 | [-2.2358, 5.0629] | 0.8062 |
| rebuffer_ratio | -3.38e-05 | [-0.00018776, 0.0001336] | 0.6776 |
| vmaf_mean | -0.11262 | [-0.15141, -0.077236] | 0.0001 |
| p1203_o46 | -0.0010522 | [-0.0030684, 0.00087455] | 0.1428 |
| stall_count | -0.0335 | [-0.056029, -0.013513] | 0.9997 |
| stall_duration_s | 0.0077279 | [-0.016586, 0.036395] | 0.3064 |
| startup_time_s | -0.044161 | [-0.07503, -0.019067] | 1.0000 |
| delivered_bitrate_kbps | -0.71874 | [-4.0169, 2.2813] | 0.3364 |
| switch_count | -0.0605 | [-0.083124, -0.039618] | 1.0000 |
| switch_magnitude_rungs | -0.03 | [-0.05608, -0.0049848] | 0.9899 |
| switch_magnitude_kbps | -6.825 | [-23.163, 9.6063] | 0.7949 |
| yin_qoe_vmaf | -0.028314 | [-0.092537, 0.028948] | 0.1759 |
| worst_stall_s | 0.0060448 | [-0.0064367, 0.023418] | 0.2301 |
| worst_segment_vmaf | -0.492 | [-0.69443, -0.31303] | 0.0001 |
| vmaf_p5 | -0.63102 | [-0.88951, -0.39693] | 0.0001 |
| worst_segment_bitrate_kbps | -3.3292 | [-4.9466, -1.9415] | 0.0001 |
| worst_switch_step_rungs | 0.0265 | [0.014851, 0.038636] | 0.0001 |
| redownload_bytes | -18183 | [-24722, -11506] | 1.0000 |
| total_bytes | -28296 | [-68778, 8012.9] | 0.9295 |
| ssim_db_mean | -0.0062824 | [-0.010694, -0.0022392] | 0.0011 |
| ssim_db_abs_change | 0.0002163 | [-0.00061034, 0.0010556] | 0.3020 |
| puffer_objective | -0.0095855 | [-0.02207, 0.001202] | 0.0473 |
| ssim_db_switch_part | -0.00011181 | [-0.00082752, 0.00059076] | 0.6137 |

### slow (n=1008, recordings=902)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -1.4928 | [-7.6268, 4.1174] | 0.3251 |
| rebuffer_ratio | -6.7063e-05 | [-0.00036513, 0.00027108] | 0.6718 |
| vmaf_mean | -0.19905 | [-0.26501, -0.13842] | 0.0001 |
| p1203_o46 | -0.0012418 | [-0.0043432, 0.0017227] | 0.2121 |
| stall_count | -0.066468 | [-0.11254, -0.026785] | 0.9995 |
| stall_duration_s | 0.015333 | [-0.031761, 0.072733] | 0.2935 |
| startup_time_s | -0.088399 | [-0.15222, -0.039456] | 1.0000 |
| delivered_bitrate_kbps | -5.7429 | [-10.677, -1.3229] | 0.0044 |
| switch_count | -0.0625 | [-0.10392, -0.023435] | 0.9991 |
| switch_magnitude_rungs | -0.0625 | [-0.1135, -0.012024] | 0.9932 |
| switch_magnitude_kbps | -8.2788 | [-37.793, 22.421] | 0.7037 |
| yin_qoe_vmaf | -0.02887 | [-0.14443, 0.078576] | 0.3237 |
| worst_stall_s | 0.011994 | [-0.012455, 0.04563] | 0.2251 |
| worst_segment_vmaf | -0.71862 | [-1.0324, -0.44261] | 0.0001 |
| vmaf_p5 | -0.95511 | [-1.3596, -0.59404] | 0.0001 |
| worst_segment_bitrate_kbps | -4.2603 | [-6.5195, -2.3627] | 0.0001 |
| worst_switch_step_rungs | -0.010913 | [-0.027505, 0.0059113] | 0.9114 |
| redownload_bytes | 2631.9 | [-4058.3, 11251] | 0.2631 |
| total_bytes | -66335 | [-1.2839e+05, -11813] | 0.9926 |
| ssim_db_mean | -0.016657 | [-0.023446, -0.010707] | 0.0001 |
| ssim_db_abs_change | 0.0012974 | [-0.00025247, 0.0028396] | 0.0485 |
| puffer_objective | -0.024061 | [-0.048559, -0.0038721] | 0.0084 |
| ssim_db_switch_part | -0.0004054 | [-0.0018641, 0.00097684] | 0.7150 |

### normal (n=992, recordings=987)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 4.6721 | [0.041993, 8.5422] | 0.9765 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | -0.024793 | [-0.068058, 0.0097021] | 0.0965 |
| p1203_o46 | -0.00085946 | [-0.0036875, 0.001392] | 0.2626 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 0.00079166 | [3.2129e-05, 0.0019206] | 0.0078 |
| delivered_bitrate_kbps | 4.3865 | [-0.1705, 8.193] | 0.9702 |
| switch_count | -0.058468 | [-0.073737, -0.044355] | 1.0000 |
| switch_magnitude_rungs | 0.0030242 | [-0.0080402, 0.014099] | 0.3109 |
| switch_magnitude_kbps | -5.3478 | [-19.354, 3.5383] | 0.7775 |
| yin_qoe_vmaf | -0.027748 | [-0.078374, 0.012614] | 0.1098 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | -0.26172 | [-0.52398, -0.055339] | 0.0078 |
| vmaf_p5 | -0.3017 | [-0.65744, -0.016818] | 0.0091 |
| worst_segment_bitrate_kbps | -2.3831 | [-4.7661, -0.51701] | 0.0078 |
| worst_switch_step_rungs | 0.064516 | [0.048533, 0.081818] | 0.0001 |
| redownload_bytes | -39334 | [-50169, -29295] | 1.0000 |
| total_bytes | 10356 | [-45081, 54848] | 0.3196 |
| ssim_db_mean | 0.0042591 | [-0.0016681, 0.0092359] | 0.9260 |
| ssim_db_abs_change | -0.00088221 | [-0.0013715, -0.00036399] | 0.9993 |
| puffer_objective | 0.0051236 | [-0.00091479, 0.010218] | 0.9555 |
| ssim_db_switch_part | 0.00018652 | [-6.6993e-06, 0.00039144] | 0.0298 |
