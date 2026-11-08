# R19 simulator development check: r19n vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**FAIL** per the DECISIONS criterion: gate_holds=False, min primary z=6.961 (bar 4.0), 3 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 0 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | False | False |
| all 10 primary z >= 4.0 | min 6.961 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 30.38 |
| dashjs_throughput:rebuffer_ratio | 6.96 |
| dashjs_throughput:vmaf_mean | 34.32 |
| dashjs_bola:yin_qoe_bitrate | 32.13 |
| dashjs_bola:vmaf_mean | 41.73 |
| robustmpc:yin_qoe_bitrate | 58.68 |
| robustmpc:rebuffer_ratio | 32.82 |
| robustmpc:vmaf_mean | 35.63 |
| fugu:yin_qoe_bitrate | 13.30 |
| fugu:rebuffer_ratio | 38.61 |

## analysis14 80-cell cross-check violations

- pooled startup_time_s vs dashjs_throughput: ML advantage -0.04003, p_holm 8.85e-05
- pooled startup_time_s vs dashjs_bola: ML advantage -0.04003, p_holm 8.85e-05
- pooled total_bytes vs dashjs_bola: ML advantage -4.529e+05, p_holm 0.000396

## Confirmatory non-inferiority bar (12 cells, one-sided 95% lower bound, Holm 12): MET; dev-ready (minimum criterion + bar): False

| comparator | metric | margin | ML advantage | lower 95% bound | headroom (bound + margin) | Holm p | non-inferior |
|---|---|---|---|---|---|---|---|
| dashjs_throughput | startup_time_s | 0.25 | -0.04003 | -0.05466 | 0.1953 | 0.0012 | True |
| dashjs_throughput | stall_count | 0.05 | 0.2712 | 0.2189 | 0.2689 | 0.0012 | True |
| dashjs_throughput | vmaf_p5 | 1.0 | 5.794 | 5.471 | 6.471 | 0.0012 | True |
| dashjs_bola | startup_time_s | 0.25 | -0.04003 | -0.05466 | 0.1953 | 0.0012 | True |
| dashjs_bola | stall_count | 0.05 | 0.127 | 0.07804 | 0.128 | 0.0012 | True |
| dashjs_bola | vmaf_p5 | 1.0 | 15.17 | 14.65 | 15.65 | 0.0012 | True |
| robustmpc | startup_time_s | 0.25 | 0 | 0 | 0.25 | 0.0012 | True |
| robustmpc | stall_count | 0.05 | 1.391 | 1.322 | 1.372 | 0.0012 | True |
| robustmpc | vmaf_p5 | 1.0 | 5.47 | 5.166 | 6.166 | 0.0012 | True |
| fugu | startup_time_s | 0.25 | 0 | 0 | 0.25 | 0.0012 | True |
| fugu | stall_count | 0.05 | 3.279 | 3.161 | 3.211 | 0.0012 | True |
| fugu | vmaf_p5 | 1.0 | -0.2242 | -0.382 | 0.618 | 0.0012 | True |

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: False.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -31.686 [-45.079, -17.927]
- vmaf_p5 vs fugu: -0.22416 [-0.41214, -0.032269]
- total_bytes vs dashjs_bola: -4.5287e+05 [-6.5739e+05, -2.5632e+05]
- ssim_db_abs_change vs fugu: -0.015788 [-0.020752, -0.010636]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00045698, z 2.18; fugu:vmaf_mean: advantage 0.43622, z 11.40

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 28.043 | [25.7, 30.368] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | -2.787e-05 | [-0.00013874, 7.3033e-05] | 0.0 | 0.3028 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | 0.056828 | [0.049387, 0.063354] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 28.043 | [25.7, 30.368] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | 0.056828 | [0.049387, 0.063354] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 28.043 | [25.7, 30.368] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | -2.787e-05 | [-0.00013874, 7.3033e-05] | 0.0 | 0.3028 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | 0.056828 | [0.049387, 0.063354] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 28.043 | [25.7, 30.368] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | -2.787e-05 | [-0.00013874, 7.3033e-05] | 0.0 | 0.3028 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 4000,
 "changed_vs_R15": 1805,
 "changed_slow": 113,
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
 "changed_without_seg0_abandon": 1805,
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
| yin_qoe_bitrate | 28.043 | [25.7, 30.368] | 1.0000 |
| rebuffer_ratio | 2.787e-05 | [-7.3033e-05, 0.00013874] | 0.3028 |
| vmaf_mean | 0.056828 | [0.049387, 0.063354] | 1.0000 |
| p1203_o46 | 0.0050418 | [0.004264, 0.0057651] | 1.0000 |
| stall_count | 0.0025 | [-0.00075076, 0.0062097] | 0.0811 |
| stall_duration_s | 0.002884 | [-0.011479, 0.017994] | 0.3491 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 27.616 | [25.49, 29.741] | 1.0000 |
| switch_count | -0.2025 | [-0.21847, -0.18696] | 1.0000 |
| switch_magnitude_rungs | 0.01975 | [0.007513, 0.033534] | 0.0003 |
| switch_magnitude_kbps | 21.308 | [7.5863, 36.156] | 0.0007 |
| yin_qoe_vmaf | 0.057767 | [0.027651, 0.082788] | 0.9998 |
| worst_stall_s | 0.00082974 | [-0.012985, 0.015881] | 0.4644 |
| worst_segment_vmaf | -0.0034653 | [-0.011247, 0.0025798] | 0.1586 |
| vmaf_p5 | 0.17583 | [0.14651, 0.20613] | 1.0000 |
| worst_segment_bitrate_kbps | -0.11419 | [-0.34846, 0.096572] | 0.1486 |
| worst_switch_step_rungs | 0.22075 | [0.20576, 0.23616] | 0.0001 |
| redownload_bytes | -1.4847e+05 | [-1.5663e+05, -1.4042e+05] | 1.0000 |
| total_bytes | 1.8688e+05 | [1.6509e+05, 2.0894e+05] | 0.0001 |
| ssim_db_mean | 0.032466 | [0.030033, 0.034924] | 1.0000 |
| ssim_db_abs_change | -0.0014865 | [-0.0018814, -0.0010233] | 1.0000 |
| puffer_objective | 0.03277 | [0.02651, 0.038479] | 1.0000 |
| ssim_db_switch_part | 0.0013684 | [0.00097193, 0.0018426] | 0.0001 |

### slow (n=2000, recordings=1693)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 4.5374 | [2.1689, 6.9205] | 0.9999 |
| rebuffer_ratio | 5.5429e-05 | [-0.00014227, 0.00027218] | 0.3044 |
| vmaf_mean | 0.0059506 | [-0.0063447, 0.01469] | 0.8667 |
| p1203_o46 | 0.00018818 | [-0.00097421, 0.0011848] | 0.6441 |
| stall_count | 0.003 | [-0.0030288, 0.01] | 0.2085 |
| stall_duration_s | 0.0057477 | [-0.022381, 0.036169] | 0.3498 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 5.2332 | [3.4731, 7.0411] | 1.0000 |
| switch_count | -0.0305 | [-0.045813, -0.015248] | 1.0000 |
| switch_magnitude_rungs | 0.0305 | [0.00798, 0.056367] | 0.0021 |
| switch_magnitude_kbps | 27.485 | [3.9689, 53.294] | 0.0090 |
| yin_qoe_vmaf | -0.0092369 | [-0.069094, 0.040051] | 0.3848 |
| worst_stall_s | 0.0018708 | [-0.024983, 0.0318] | 0.4630 |
| worst_segment_vmaf | -0.0069305 | [-0.022273, 0.0046837] | 0.1592 |
| vmaf_p5 | 0.041085 | [-0.0021933, 0.086816] | 0.9687 |
| worst_segment_bitrate_kbps | -0.32891 | [-0.76566, 0.021831] | 0.0340 |
| worst_switch_step_rungs | 0.049 | [0.03819, 0.060848] | 0.0001 |
| redownload_bytes | -20615 | [-26105, -15461] | 1.0000 |
| total_bytes | 41869 | [21543, 62235] | 0.0001 |
| ssim_db_mean | 0.0058023 | [0.0037365, 0.0078624] | 1.0000 |
| ssim_db_abs_change | 0.00073487 | [0.00011351, 0.0015464] | 0.0073 |
| puffer_objective | 0.0027831 | [-0.0091068, 0.013394] | 0.7043 |
| ssim_db_switch_part | 0.0015219 | [0.00081085, 0.002425] | 0.0001 |

### normal (n=2000, recordings=1953)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 51.549 | [47.891, 55.181] | 1.0000 |
| rebuffer_ratio | 3.1118e-07 | [-2.7426e-05, 2.1915e-05] | 0.4420 |
| vmaf_mean | 0.1077 | [0.099277, 0.11606] | 1.0000 |
| p1203_o46 | 0.0098954 | [0.0088799, 0.010854] | 1.0000 |
| stall_count | 0.002 | [0, 0.0045045] | 0.0666 |
| stall_duration_s | 2.0343e-05 | [-0.0028046, 0.0022116] | 0.4455 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 49.998 | [46.477, 53.476] | 1.0000 |
| switch_count | -0.3745 | [-0.3991, -0.3498] | 1.0000 |
| switch_magnitude_rungs | 0.009 | [0, 0.019019] | 0.0385 |
| switch_magnitude_kbps | 15.13 | [1.1294, 30.291] | 0.0195 |
| yin_qoe_vmaf | 0.12477 | [0.11398, 0.13571] | 1.0000 |
| worst_stall_s | -0.00021135 | [-0.0030398, 0.0020054] | 0.5315 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.31057 | [0.27427, 0.34948] | 1.0000 |
| worst_segment_bitrate_kbps | 0.10053 | [0, 0.30281] | 1.0000 |
| worst_switch_step_rungs | 0.3925 | [0.36771, 0.41762] | 0.0001 |
| redownload_bytes | -2.7632e+05 | [-2.8887e+05, -2.6417e+05] | 1.0000 |
| total_bytes | 3.319e+05 | [2.9427e+05, 3.693e+05] | 0.0001 |
| ssim_db_mean | 0.059131 | [0.055189, 0.063023] | 1.0000 |
| ssim_db_abs_change | -0.003708 | [-0.0041583, -0.0032346] | 1.0000 |
| puffer_objective | 0.062756 | [0.058557, 0.066969] | 1.0000 |
| ssim_db_switch_part | 0.0012148 | [0.00089685, 0.0015517] | 0.0001 |
