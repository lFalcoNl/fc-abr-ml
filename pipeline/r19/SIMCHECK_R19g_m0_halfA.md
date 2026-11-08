# R19 simulator development check: r19g_m0 vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**FAIL** per the DECISIONS criterion: gate_holds=False, min primary z=5.891 (bar 4.0), 2 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 0 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | False | False |
| all 10 primary z >= 4.0 | min 5.891 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 21.72 |
| dashjs_throughput:rebuffer_ratio | 5.89 |
| dashjs_throughput:vmaf_mean | 24.34 |
| dashjs_bola:yin_qoe_bitrate | 23.13 |
| dashjs_bola:vmaf_mean | 30.51 |
| robustmpc:yin_qoe_bitrate | 40.67 |
| robustmpc:rebuffer_ratio | 22.38 |
| robustmpc:vmaf_mean | 25.34 |
| fugu:yin_qoe_bitrate | 8.71 |
| fugu:rebuffer_ratio | 27.58 |

## analysis14 80-cell cross-check violations

- pooled startup_time_s vs dashjs_throughput: ML advantage -0.03591, p_holm 0.00193
- pooled startup_time_s vs dashjs_bola: ML advantage -0.03591, p_holm 0.00193

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: False.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -47.507 [-66.848, -29.21]
- vmaf_p5 vs fugu: -0.36579 [-0.63681, -0.098436]
- total_bytes vs dashjs_bola: -3.2319e+05 [-6.0439e+05, -50231]
- ssim_db_abs_change vs fugu: -0.018252 [-0.025076, -0.010849]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.0005486, z 1.78; fugu:vmaf_mean: advantage 0.38408, z 6.99

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 16.431 | [14.048, 18.76] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | -4.6971e-05 | [-0.00021158, 5.986e-05] | 0.0 | 0.3380 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | 0.035843 | [0.030019, 0.042685] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 16.431 | [14.048, 18.76] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | 0.035843 | [0.030019, 0.042685] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 16.431 | [14.048, 18.76] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | -4.6971e-05 | [-0.00021158, 5.986e-05] | 0.0 | 0.3380 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | 0.035843 | [0.030019, 0.042685] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 16.431 | [14.048, 18.76] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | -4.6971e-05 | [-0.00021158, 5.986e-05] | 0.0 | 0.3380 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 726,
 "changed_slow": 27,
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
 "changed_without_seg0_abandon": 726,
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
  56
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
| yin_qoe_bitrate | 16.431 | [14.048, 18.76] | 1.0000 |
| rebuffer_ratio | 4.6971e-05 | [-5.986e-05, 0.00021158] | 0.3380 |
| vmaf_mean | 0.035843 | [0.030019, 0.042685] | 1.0000 |
| p1203_o46 | 0.0026541 | [0.0017302, 0.0034372] | 1.0000 |
| stall_count | 0.0015 | [-0.002001, 0.0050609] | 0.2522 |
| stall_duration_s | 0.0075333 | [-0.0065371, 0.030234] | 0.3240 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 16.331 | [14.297, 18.418] | 1.0000 |
| switch_count | -0.1255 | [-0.14159, -0.10973] | 1.0000 |
| switch_magnitude_rungs | 0.004 | [-0.003, 0.014021] | 0.2388 |
| switch_magnitude_kbps | 3.8475 | [-3.4734, 13.567] | 0.1960 |
| yin_qoe_vmaf | 0.027181 | [-0.015142, 0.053798] | 0.9196 |
| worst_stall_s | 0.0053362 | [-0.013097, 0.033364] | 0.4009 |
| worst_segment_vmaf | -0.0050375 | [-0.014625, 0] | 0.1407 |
| vmaf_p5 | 0.084782 | [0.068088, 0.10161] | 1.0000 |
| worst_segment_bitrate_kbps | 0.087178 | [-0.039922, 0.30296] | 0.7694 |
| worst_switch_step_rungs | 0.129 | [0.11344, 0.14499] | 0.0001 |
| redownload_bytes | -1.9205e+05 | [-2.0572e+05, -1.7859e+05] | 1.0000 |
| total_bytes | 2986.2 | [-14981, 21219] | 0.3764 |
| ssim_db_mean | 0.019862 | [0.017418, 0.022328] | 1.0000 |
| ssim_db_abs_change | -0.0013382 | [-0.001734, -0.00085668] | 1.0000 |
| puffer_objective | 0.01816 | [0.0088088, 0.024453] | 0.9996 |
| ssim_db_switch_part | 0.00024366 | [-4.9979e-05, 0.00068155] | 0.0749 |

### slow (n=992, recordings=908)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 2.0045 | [-0.78289, 4.3715] | 0.9323 |
| rebuffer_ratio | 0.0001034 | [-0.00011584, 0.00043106] | 0.2846 |
| vmaf_mean | 0.01013 | [0.0032144, 0.02066] | 0.9997 |
| p1203_o46 | 0.0004583 | [-9.3662e-05, 0.001066] | 0.9488 |
| stall_count | -0.0010081 | [-0.0060606, 0.002994] | 0.7450 |
| stall_duration_s | 0.016093 | [-0.012527, 0.061498] | 0.2795 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 3.0503 | [1.6769, 4.6098] | 1.0000 |
| switch_count | -0.019153 | [-0.031873, -0.0080564] | 0.9998 |
| switch_magnitude_rungs | 0.0080645 | [-0.0040528, 0.026945] | 0.2488 |
| switch_magnitude_kbps | 7.8982 | [-3.9761, 25.937] | 0.1698 |
| yin_qoe_vmaf | -0.02235 | [-0.10483, 0.028766] | 0.3570 |
| worst_stall_s | 0.012207 | [-0.024851, 0.069834] | 0.3898 |
| worst_segment_vmaf | -0.010156 | [-0.029504, 0] | 0.1340 |
| vmaf_p5 | 0.018508 | [-0.00032982, 0.038678] | 0.9738 |
| worst_segment_bitrate_kbps | -0.026923 | [-0.081843, 0] | 0.3790 |
| worst_switch_step_rungs | 0.021169 | [0.011179, 0.032487] | 0.0001 |
| redownload_bytes | -19111 | [-27861, -10992] | 1.0000 |
| total_bytes | 12229 | [961.37, 25317] | 0.0164 |
| ssim_db_mean | 0.0037679 | [0.0020197, 0.0058092] | 1.0000 |
| ssim_db_abs_change | 0.00034931 | [-0.0002255, 0.0012208] | 0.1977 |
| puffer_objective | -0.0030114 | [-0.020845, 0.0080797] | 0.3960 |
| ssim_db_switch_part | 0.0005489 | [5.2928e-05, 0.0013786] | 0.0034 |

### normal (n=1008, recordings=992)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 30.629 | [26.825, 34.484] | 1.0000 |
| rebuffer_ratio | -8.5658e-06 | [-3.0583e-05, 4.7847e-06] | 0.7635 |
| vmaf_mean | 0.061147 | [0.05289, 0.069701] | 1.0000 |
| p1203_o46 | 0.004815 | [0.003116, 0.0061862] | 1.0000 |
| stall_count | 0.0039683 | [0, 0.0099502] | 0.1346 |
| stall_duration_s | -0.00089002 | [-0.0031596, 0.00047924] | 0.7635 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 29.401 | [25.731, 33.111] | 1.0000 |
| switch_count | -0.23016 | [-0.25848, -0.20278] | 1.0000 |
| switch_magnitude_rungs | 0 | [-0.0059524, 0.0059524] | 0.6564 |
| switch_magnitude_kbps | -0.13889 | [-7.9163, 6.4089] | 0.5261 |
| yin_qoe_vmaf | 0.075925 | [0.065144, 0.08721] | 1.0000 |
| worst_stall_s | -0.0014256 | [-0.0047117, 0.00041993] | 0.7635 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.15 | [0.12475, 0.1763] | 1.0000 |
| worst_segment_bitrate_kbps | 0.19947 | [0, 0.60199] | 1.0000 |
| worst_switch_step_rungs | 0.23512 | [0.20693, 0.26389] | 0.0001 |
| redownload_bytes | -3.6225e+05 | [-3.8342e+05, -3.4179e+05] | 1.0000 |
| total_bytes | -6109.8 | [-40056, 28271] | 0.6421 |
| ssim_db_mean | 0.035701 | [0.03135, 0.04013] | 1.0000 |
| ssim_db_abs_change | -0.002999 | [-0.0034537, -0.0025405] | 1.0000 |
| puffer_objective | 0.038996 | [0.034265, 0.043856] | 1.0000 |
| ssim_db_switch_part | -5.6722e-05 | [-0.00029148, 0.00017736] | 0.6877 |
