# R19 simulator development check: r19m_c3 vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**FAIL** per the DECISIONS criterion: gate_holds=False, min primary z=5.875 (bar 4.0), 2 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 0 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | False | False |
| all 10 primary z >= 4.0 | min 5.875 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 22.58 |
| dashjs_throughput:rebuffer_ratio | 5.88 |
| dashjs_throughput:vmaf_mean | 24.61 |
| dashjs_bola:yin_qoe_bitrate | 23.87 |
| dashjs_bola:vmaf_mean | 30.75 |
| robustmpc:yin_qoe_bitrate | 41.67 |
| robustmpc:rebuffer_ratio | 22.37 |
| robustmpc:vmaf_mean | 25.69 |
| fugu:yin_qoe_bitrate | 8.86 |
| fugu:rebuffer_ratio | 27.57 |

## analysis14 80-cell cross-check violations

- pooled startup_time_s vs dashjs_throughput: ML advantage -0.03591, p_holm 0.00193
- pooled startup_time_s vs dashjs_bola: ML advantage -0.03591, p_holm 0.00193

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: False.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -38.128 [-57.503, -19.929]
- vmaf_p5 vs fugu: -0.28888 [-0.55716, -0.022199]
- total_bytes vs dashjs_bola: -3.9665e+05 [-6.7905e+05, -1.2332e+05]
- ssim_db_abs_change vs fugu: -0.017811 [-0.024623, -0.010423]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00054217, z 1.76; fugu:vmaf_mean: advantage 0.4077, z 7.44

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 25.983 | [22.981, 29.027] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | -5.3403e-05 | [-0.00021902, 5.3159e-05] | 0.0 | 0.2827 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | 0.059469 | [0.051699, 0.06808] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 25.983 | [22.981, 29.027] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | 0.059469 | [0.051699, 0.06808] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 25.983 | [22.981, 29.027] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | -5.3403e-05 | [-0.00021902, 5.3159e-05] | 0.0 | 0.2827 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | 0.059469 | [0.051699, 0.06808] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 25.983 | [22.981, 29.027] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | -5.3403e-05 | [-0.00021902, 5.3159e-05] | 0.0 | 0.2827 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 849,
 "changed_slow": 43,
 "segment0_abandoned_variant": 0,
 "segment0_abandoned_dashjs_throughput": 57,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [
  66,
  164,
  256,
  274,
  292,
  338,
  352,
  370,
  424,
  780,
  810,
  884,
  908,
  914,
  980,
  982,
  1120,
  1130,
  1294,
  1298
 ],
 "changed_without_seg0_abandon": 849,
 "changed_ids_head": [
  0,
  8,
  12,
  14,
  18,
  22,
  32,
  48,
  52,
  54
 ]
}
```

## startup_time_s: ML advantage over dash.js arms (positive = ML starts faster)

| stratum | arm | vs Thr (s) | 95% CI | vs BOLA (s) | 95% CI |
|---|---|---|---|---|---|
| pooled | variant | -0.0359 | [-0.0542, -0.0196] | -0.0359 | [-0.0542, -0.0196] |
| pooled | R15 | -0.0359 | [-0.0542, -0.0196] | -0.0359 | [-0.0542, -0.0196] |
| slow | variant | -0.0724 | [-0.1095, -0.0394] | -0.0724 | [-0.1095, -0.0394] |
| slow | R15 | -0.0724 | [-0.1095, -0.0394] | -0.0724 | [-0.1095, -0.0394] |
| normal | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| normal | R15 | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |

Mean startup (s): {"pooled": {"variant": 0.6585632845, "R15": 0.6585632845, "dashjs_throughput": 0.6226578875000001, "dashjs_bola": 0.6226578875000001}, "slow": {"variant": 1.1827746159274193, "R15": 1.1827746159274193, "dashjs_throughput": 1.1103821844758064, "dashjs_bola": 1.1103821844758064}, "normal": {"variant": 0.14267276785714283, "R15": 0.14267276785714283, "dashjs_throughput": 0.14267524603174603, "dashjs_bola": 0.14267524603174603}}

## Paired variant - R15, every metric (mean variant - R15; p = one-sided that the variant is worse)

### pooled (n=2000, recordings=1894)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 25.983 | [22.981, 29.027] | 1.0000 |
| rebuffer_ratio | 5.3403e-05 | [-5.3159e-05, 0.00021902] | 0.2827 |
| vmaf_mean | 0.059469 | [0.051699, 0.06808] | 1.0000 |
| p1203_o46 | 0.0043918 | [0.0032119, 0.005416] | 1.0000 |
| stall_count | 0.003 | [-0.00099851, 0.0075075] | 0.0912 |
| stall_duration_s | 0.0081831 | [-0.0058505, 0.030994] | 0.2737 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 25.71 | [22.916, 28.519] | 1.0000 |
| switch_count | -0.183 | [-0.2025, -0.16387] | 1.0000 |
| switch_magnitude_rungs | 0.0075 | [-0.001494, 0.019029] | 0.0681 |
| switch_magnitude_kbps | 9.0975 | [-1.6427, 22.145] | 0.0530 |
| yin_qoe_vmaf | 0.051537 | [0.0090669, 0.079173] | 0.9863 |
| worst_stall_s | 0.0058252 | [-0.012645, 0.033816] | 0.3824 |
| worst_segment_vmaf | -0.0050375 | [-0.014625, 0] | 0.1407 |
| vmaf_p5 | 0.16169 | [0.13598, 0.18894] | 1.0000 |
| worst_segment_bitrate_kbps | 0.087178 | [-0.039922, 0.30296] | 0.7694 |
| worst_switch_step_rungs | 0.192 | [0.17233, 0.21218] | 0.0001 |
| redownload_bytes | -2.2981e+05 | [-2.4477e+05, -2.1504e+05] | 1.0000 |
| total_bytes | 76447 | [50251, 1.0216e+05] | 0.0001 |
| ssim_db_mean | 0.030574 | [0.027409, 0.033845] | 1.0000 |
| ssim_db_abs_change | -0.0017798 | [-0.0022323, -0.0012528] | 1.0000 |
| puffer_objective | 0.029045 | [0.019385, 0.035844] | 1.0000 |
| ssim_db_switch_part | 0.00081766 | [0.00045796, 0.0012913] | 0.0001 |

### slow (n=992, recordings=908)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 3.8555 | [0.71824, 6.7251] | 0.9892 |
| rebuffer_ratio | 0.0001034 | [-0.00011584, 0.00043106] | 0.2846 |
| vmaf_mean | 0.014794 | [0.0068602, 0.025731] | 1.0000 |
| p1203_o46 | 0.0007627 | [0.00013446, 0.001442] | 0.9926 |
| stall_count | -0.0010081 | [-0.0060606, 0.002994] | 0.7450 |
| stall_duration_s | 0.016093 | [-0.012527, 0.061498] | 0.2795 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 4.8658 | [2.7701, 7.0466] | 1.0000 |
| switch_count | -0.032258 | [-0.048387, -0.018126] | 1.0000 |
| switch_magnitude_rungs | 0.0090726 | [-0.0050609, 0.029087] | 0.1771 |
| switch_magnitude_kbps | 9.4103 | [-6.1935, 29.425] | 0.1553 |
| yin_qoe_vmaf | -0.017325 | [-0.10014, 0.034375] | 0.3821 |
| worst_stall_s | 0.012207 | [-0.024851, 0.069834] | 0.3898 |
| worst_segment_vmaf | -0.010156 | [-0.029504, 0] | 0.1340 |
| vmaf_p5 | 0.032427 | [0.010005, 0.055905] | 0.9978 |
| worst_segment_bitrate_kbps | -0.026923 | [-0.081843, 0] | 0.3790 |
| worst_switch_step_rungs | 0.03629 | [0.023232, 0.050865] | 0.0001 |
| redownload_bytes | -30570 | [-41500, -20297] | 1.0000 |
| total_bytes | 22501 | [1007.6, 43284] | 0.0203 |
| ssim_db_mean | 0.0059696 | [0.0036723, 0.0084716] | 1.0000 |
| ssim_db_abs_change | 0.00024046 | [-0.00037338, 0.001119] | 0.3058 |
| puffer_objective | -0.00070306 | [-0.018716, 0.010506] | 0.4901 |
| ssim_db_switch_part | 0.00069843 | [0.00013484, 0.0015553] | 0.0017 |

### normal (n=1008, recordings=992)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 47.76 | [42.99, 52.519] | 1.0000 |
| rebuffer_ratio | 4.1962e-06 | [-2.7115e-05, 3.5914e-05] | 0.3571 |
| vmaf_mean | 0.10343 | [0.091584, 0.11533] | 1.0000 |
| p1203_o46 | 0.0079633 | [0.0057888, 0.0097951] | 1.0000 |
| stall_count | 0.0069444 | [0.00098912, 0.014837] | 0.0192 |
| stall_duration_s | 0.00039916 | [-0.0028142, 0.003598] | 0.3575 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 46.223 | [41.569, 50.9] | 1.0000 |
| switch_count | -0.33135 | [-0.36327, -0.2992] | 1.0000 |
| switch_magnitude_rungs | 0.0059524 | [-0.001996, 0.017804] | 0.1696 |
| switch_magnitude_kbps | 8.7897 | [-3.8854, 24.936] | 0.1245 |
| yin_qoe_vmaf | 0.11931 | [0.10485, 0.13403] | 1.0000 |
| worst_stall_s | -0.00045534 | [-0.0044924, 0.0025657] | 0.5397 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.28891 | [0.24495, 0.3339] | 1.0000 |
| worst_segment_bitrate_kbps | 0.19947 | [0, 0.60199] | 1.0000 |
| worst_switch_step_rungs | 0.34524 | [0.31182, 0.37857] | 0.0001 |
| redownload_bytes | -4.2588e+05 | [-4.4694e+05, -4.0524e+05] | 1.0000 |
| total_bytes | 1.2954e+05 | [82427, 1.7674e+05] | 0.0001 |
| ssim_db_mean | 0.054788 | [0.049457, 0.060096] | 1.0000 |
| ssim_db_abs_change | -0.003768 | [-0.0043256, -0.0032109] | 1.0000 |
| puffer_objective | 0.058321 | [0.052562, 0.064103] | 1.0000 |
| ssim_db_switch_part | 0.00093499 | [0.00054445, 0.0013289] | 0.0001 |
