# R19 simulator development check: r19g_m0 vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**FAIL** per the DECISIONS criterion: gate_holds=False, min primary z=6.846 (bar 4.0), 2 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 0 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | False | False |
| all 10 primary z >= 4.0 | min 6.846 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 28.92 |
| dashjs_throughput:rebuffer_ratio | 6.85 |
| dashjs_throughput:vmaf_mean | 33.87 |
| dashjs_bola:yin_qoe_bitrate | 30.81 |
| dashjs_bola:vmaf_mean | 41.32 |
| robustmpc:yin_qoe_bitrate | 56.76 |
| robustmpc:rebuffer_ratio | 32.69 |
| robustmpc:vmaf_mean | 35.20 |
| fugu:yin_qoe_bitrate | 13.03 |
| fugu:rebuffer_ratio | 38.62 |

## analysis14 80-cell cross-check violations

- pooled startup_time_s vs dashjs_throughput: ML advantage -0.04003, p_holm 8.85e-05
- pooled startup_time_s vs dashjs_bola: ML advantage -0.04003, p_holm 8.85e-05

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: False.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -42.869 [-56.361, -29.202]
- vmaf_p5 vs fugu: -0.31472 [-0.50431, -0.12129]
- total_bytes vs dashjs_bola: -2.7286e+05 [-4.7977e+05, -75638]
- ssim_db_abs_change vs fugu: -0.01583 [-0.020834, -0.010685]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00046137, z 2.15; fugu:vmaf_mean: advantage 0.41476, z 10.87

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 16.881 | [15.25, 18.54] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | -2.3485e-05 | [-0.00010645, 2.9657e-05] | 0.0 | 0.3294 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | 0.035365 | [0.03148, 0.039566] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 16.881 | [15.25, 18.54] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | 0.035365 | [0.03148, 0.039566] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 16.881 | [15.25, 18.54] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | -2.3485e-05 | [-0.00010645, 2.9657e-05] | 0.0 | 0.3294 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | 0.035365 | [0.03148, 0.039566] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 16.881 | [15.25, 18.54] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | -2.3485e-05 | [-0.00010645, 2.9657e-05] | 0.0 | 0.3294 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 4000,
 "changed_vs_R15": 1438,
 "changed_slow": 47,
 "segment0_abandoned_variant": 0,
 "segment0_abandoned_dashjs_throughput": 111,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [
  66,
  111,
  123,
  125,
  164,
  187,
  191,
  237,
  256,
  273,
  274,
  292,
  338,
  352,
  370,
  424,
  469,
  495,
  519,
  577
 ],
 "changed_without_seg0_abandon": 1438,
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
| pooled | variant | -0.0400 | [-0.0579, -0.0249] | -0.0400 | [-0.0579, -0.0249] |
| pooled | R15 | -0.0400 | [-0.0579, -0.0249] | -0.0400 | [-0.0579, -0.0249] |
| slow | variant | -0.0805 | [-0.1160, -0.0504] | -0.0805 | [-0.1160, -0.0504] |
| slow | R15 | -0.0805 | [-0.1160, -0.0504] | -0.0805 | [-0.1160, -0.0504] |
| normal | variant | 0.0004 | [0.0000, 0.0010] | 0.0004 | [0.0000, 0.0010] |
| normal | R15 | 0.0004 | [0.0000, 0.0010] | 0.0004 | [0.0000, 0.0010] |

Mean startup (s): {"pooled": {"variant": 0.6460436367499999, "R15": 0.6460436367499999, "dashjs_throughput": 0.60601066075, "dashjs_bola": 0.60601066075}, "slow": {"variant": 1.151209446, "R15": 1.151209446, "dashjs_throughput": 1.0707495829999998, "dashjs_bola": 1.0707495829999998}, "normal": {"variant": 0.1408778275, "R15": 0.1408778275, "dashjs_throughput": 0.1412717385, "dashjs_bola": 0.1412717385}}

## Paired variant - R15, every metric (mean variant - R15; p = one-sided that the variant is worse)

### pooled (n=4000, recordings=3625)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 16.881 | [15.25, 18.54] | 1.0000 |
| rebuffer_ratio | 2.3485e-05 | [-2.9657e-05, 0.00010645] | 0.3294 |
| vmaf_mean | 0.035365 | [0.03148, 0.039566] | 1.0000 |
| p1203_o46 | 0.0029674 | [0.0024524, 0.0034211] | 1.0000 |
| stall_count | 0.00075 | [-0.00099851, 0.0027316] | 0.2502 |
| stall_duration_s | 0.0037667 | [-0.0032318, 0.015183] | 0.3181 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 16.433 | [14.964, 17.957] | 1.0000 |
| switch_count | -0.1275 | [-0.1399, -0.11584] | 1.0000 |
| switch_magnitude_rungs | 0.0005 | [-0.0065082, 0.0078337] | 0.4614 |
| switch_magnitude_kbps | -1.4412 | [-9.6313, 6.1326] | 0.6313 |
| yin_qoe_vmaf | 0.034527 | [0.01231, 0.048487] | 0.9966 |
| worst_stall_s | 0.0026681 | [-0.0065305, 0.01716] | 0.3993 |
| worst_segment_vmaf | -0.0025188 | [-0.0075075, 0] | 0.1321 |
| vmaf_p5 | 0.085271 | [0.073873, 0.096746] | 1.0000 |
| worst_segment_bitrate_kbps | 0.000355 | [-0.13607, 0.14459] | 0.5271 |
| worst_switch_step_rungs | 0.1285 | [0.11728, 0.14006] | 0.0001 |
| redownload_bytes | -1.8906e+05 | [-1.989e+05, -1.7927e+05] | 1.0000 |
| total_bytes | 6870.1 | [-5782.7, 19920] | 0.1519 |
| ssim_db_mean | 0.019949 | [0.018198, 0.021761] | 1.0000 |
| ssim_db_abs_change | -0.0014445 | [-0.0016887, -0.0011646] | 1.0000 |
| puffer_objective | 0.019858 | [0.01481, 0.0234] | 1.0000 |
| ssim_db_switch_part | 0.00015156 | [-3.2036e-05, 0.0003921] | 0.0633 |

### slow (n=2000, recordings=1693)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 1.8517 | [0.40358, 3.1835] | 0.9911 |
| rebuffer_ratio | 5.1288e-05 | [-5.9004e-05, 0.00021455] | 0.2904 |
| vmaf_mean | 0.0062444 | [0.0025067, 0.011658] | 1.0000 |
| p1203_o46 | 0.00030479 | [-1.2325e-05, 0.00063996] | 0.9703 |
| stall_count | -0.0005 | [-0.0030105, 0.0014911] | 0.7414 |
| stall_duration_s | 0.0079819 | [-0.0064149, 0.030622] | 0.2854 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 2.2647 | [1.4509, 3.1814] | 1.0000 |
| switch_count | -0.017 | [-0.02689, -0.0081091] | 1.0000 |
| switch_magnitude_rungs | 0.004 | [-0.0079094, 0.017695] | 0.2822 |
| switch_magnitude_kbps | 1.1875 | [-12.007, 14.325] | 0.4175 |
| yin_qoe_vmaf | -0.0098573 | [-0.051691, 0.016302] | 0.3732 |
| worst_stall_s | 0.0060547 | [-0.012382, 0.034505] | 0.3949 |
| worst_segment_vmaf | -0.0050375 | [-0.014867, 0] | 0.1379 |
| vmaf_p5 | 0.0094845 | [-0.0017771, 0.020913] | 0.9470 |
| worst_segment_bitrate_kbps | -0.099822 | [-0.29814, 0] | 0.1359 |
| worst_switch_step_rungs | 0.0165 | [0.010463, 0.023325] | 0.0001 |
| redownload_bytes | -14757 | [-19909, -10018] | 1.0000 |
| total_bytes | 10185 | [3209.2, 18195] | 0.0015 |
| ssim_db_mean | 0.002833 | [0.0017993, 0.0040062] | 1.0000 |
| ssim_db_abs_change | 0.00015893 | [-0.00018065, 0.00063214] | 0.2395 |
| puffer_objective | -0.00051551 | [-0.0094641, 0.0051587] | 0.4709 |
| ssim_db_switch_part | 0.00031526 | [1.7261e-05, 0.00077114] | 0.0151 |

### normal (n=2000, recordings=1953)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 31.911 | [29.132, 34.686] | 1.0000 |
| rebuffer_ratio | -4.3172e-06 | [-1.5391e-05, 2.409e-06] | 0.7682 |
| vmaf_mean | 0.064485 | [0.058314, 0.070731] | 1.0000 |
| p1203_o46 | 0.00563 | [0.0047036, 0.0064512] | 1.0000 |
| stall_count | 0.002 | [0, 0.00501] | 0.1383 |
| stall_duration_s | -0.00044857 | [-0.0015901, 0.00024129] | 0.7682 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 30.602 | [27.934, 33.264] | 1.0000 |
| switch_count | -0.238 | [-0.25837, -0.21787] | 1.0000 |
| switch_magnitude_rungs | -0.003 | [-0.01005, 0.002003] | 0.8750 |
| switch_magnitude_kbps | -4.07 | [-13.988, 2.3394] | 0.8279 |
| yin_qoe_vmaf | 0.078911 | [0.071381, 0.086629] | 1.0000 |
| worst_stall_s | -0.00071852 | [-0.0023712, 0.00021143] | 0.7682 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.16106 | [0.14228, 0.1804] | 1.0000 |
| worst_segment_bitrate_kbps | 0.10053 | [0, 0.30281] | 1.0000 |
| worst_switch_step_rungs | 0.2405 | [0.22082, 0.26096] | 0.0001 |
| redownload_bytes | -3.6337e+05 | [-3.779e+05, -3.4883e+05] | 1.0000 |
| total_bytes | 3555.4 | [-20694, 28144] | 0.3936 |
| ssim_db_mean | 0.037065 | [0.033938, 0.04023] | 1.0000 |
| ssim_db_abs_change | -0.003048 | [-0.0033794, -0.0027194] | 1.0000 |
| puffer_objective | 0.040232 | [0.036831, 0.043642] | 1.0000 |
| ssim_db_switch_part | -1.2144e-05 | [-0.00019884, 0.00016989] | 0.5421 |
