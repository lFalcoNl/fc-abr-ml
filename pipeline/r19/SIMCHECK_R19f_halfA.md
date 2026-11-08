# R19 simulator development check: r19f vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**FAIL** per the DECISIONS criterion: gate_holds=False, min primary z=6.306 (bar 4.0), 2 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 0 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | False | False |
| all 10 primary z >= 4.0 | min 6.306 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 20.68 |
| dashjs_throughput:rebuffer_ratio | 6.31 |
| dashjs_throughput:vmaf_mean | 24.07 |
| dashjs_bola:yin_qoe_bitrate | 22.21 |
| dashjs_bola:vmaf_mean | 30.24 |
| robustmpc:yin_qoe_bitrate | 39.30 |
| robustmpc:rebuffer_ratio | 22.08 |
| robustmpc:vmaf_mean | 24.91 |
| fugu:yin_qoe_bitrate | 8.52 |
| fugu:rebuffer_ratio | 27.48 |

## analysis14 80-cell cross-check violations

- pooled startup_time_s vs dashjs_throughput: ML advantage -0.03591, p_holm 0.00193
- pooled startup_time_s vs dashjs_bola: ML advantage -0.03591, p_holm 0.00193

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: False.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -59.312 [-78.719, -41.169]
- vmaf_p5 vs fugu: -0.42102 [-0.69168, -0.15282]
- total_bytes vs dashjs_bola: -3.5058e+05 [-6.3088e+05, -78312]
- ssim_db_abs_change vs fugu: -0.019101 [-0.025978, -0.01168]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00057812, z 1.98; fugu:vmaf_mean: advantage 0.35849, z 6.47

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 4.5265 | [3.4627, 5.6212] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | -1.7451e-05 | [-4.4732e-05, 0] | 0.0 | 0.1366 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | 0.010255 | [0.0077626, 0.013005] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 4.5265 | [3.4627, 5.6212] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | 0.010255 | [0.0077626, 0.013005] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 4.5265 | [3.4627, 5.6212] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | -1.7451e-05 | [-4.4732e-05, 0] | 0.0 | 0.1366 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | 0.010255 | [0.0077626, 0.013005] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 4.5265 | [3.4627, 5.6212] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | -1.7451e-05 | [-4.4732e-05, 0] | 0.0 | 0.1366 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 92,
 "changed_slow": 9,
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
 "changed_without_seg0_abandon": 92,
 "changed_ids_head": [
  102,
  106,
  196,
  198,
  202,
  220,
  280,
  356,
  394,
  458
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
| yin_qoe_bitrate | 4.5265 | [3.4627, 5.6212] | 1.0000 |
| rebuffer_ratio | 1.7451e-05 | [0, 4.4732e-05] | 0.1366 |
| vmaf_mean | 0.010255 | [0.0077626, 0.013005] | 1.0000 |
| p1203_o46 | 0.00069608 | [0.00029637, 0.0010335] | 0.9989 |
| stall_count | 0.001 | [0, 0.0025088] | 0.1366 |
| stall_duration_s | 0.0021235 | [0, 0.0054102] | 0.1366 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 4.5257 | [3.5097, 5.6116] | 1.0000 |
| switch_count | -0.0315 | [-0.040359, -0.022613] | 1.0000 |
| switch_magnitude_rungs | 0.0005 | [-0.0024926, 0.0035141] | 0.4442 |
| switch_magnitude_kbps | 0.5 | [-2.4926, 3.5141] | 0.4442 |
| yin_qoe_vmaf | 0.0086493 | [0.0018311, 0.014036] | 0.9916 |
| worst_stall_s | 0.0009793 | [0, 0.0029616] | 0.3664 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.029547 | [0.021392, 0.03873] | 1.0000 |
| worst_segment_bitrate_kbps | 0.10053 | [0, 0.30403] | 1.0000 |
| worst_switch_step_rungs | 0.032 | [0.024549, 0.03998] | 0.0001 |
| redownload_bytes | -23172 | [-28946, -17577] | 1.0000 |
| total_bytes | 30373 | [22305, 38912] | 0.0001 |
| ssim_db_mean | 0.0053948 | [0.0041602, 0.0066937] | 1.0000 |
| ssim_db_abs_change | -0.00048982 | [-0.00064327, -0.0003358] | 1.0000 |
| puffer_objective | 0.0050254 | [0.0032316, 0.0067078] | 1.0000 |
| ssim_db_switch_part | 2.4533e-05 | [-7.6668e-05, 0.00012357] | 0.3087 |

### slow (n=992, recordings=908)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 0.8511 | [-0.026806, 1.8317] | 0.9720 |
| rebuffer_ratio | 1.582e-05 | [0, 4.8089e-05] | 0.3790 |
| vmaf_mean | 0.003322 | [0.0010015, 0.006227] | 0.9997 |
| p1203_o46 | -2.7909e-05 | [-0.00047476, 0.00030851] | 0.4971 |
| stall_count | 0.0010081 | [0, 0.0030644] | 0.3790 |
| stall_duration_s | 0.0023069 | [0, 0.0070126] | 0.3790 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 1.0106 | [0.30127, 1.883] | 0.9994 |
| switch_count | -0.0030242 | [-0.011248, 0.0060423] | 0.7992 |
| switch_magnitude_rungs | 0.0030242 | [0, 0.0081054] | 0.1499 |
| switch_magnitude_kbps | 3.0242 | [0, 8.1054] | 0.1499 |
| yin_qoe_vmaf | -0.00070874 | [-0.011179, 0.0061414] | 0.4930 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.0081855 | [0.0013594, 0.017096] | 1.0000 |
| worst_segment_bitrate_kbps | 0.20269 | [0, 0.61613] | 1.0000 |
| worst_switch_step_rungs | 0.0060484 | [0.001998, 0.011168] | 0.0022 |
| redownload_bytes | -5788.6 | [-10128, -2193.1] | 1.0000 |
| total_bytes | 3628.2 | [-1103.3, 9091.2] | 0.0685 |
| ssim_db_mean | 0.0012989 | [0.00042826, 0.0023761] | 0.9992 |
| ssim_db_abs_change | -7.5942e-05 | [-0.00017146, 9.5853e-06] | 0.9522 |
| puffer_objective | 0.00045055 | [-0.0019051, 0.0022645] | 0.6952 |
| ssim_db_switch_part | 7.99e-05 | [1.1736e-06, 0.00018711] | 0.0232 |

### normal (n=1008, recordings=992)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 8.1435 | [6.2892, 10.12] | 1.0000 |
| rebuffer_ratio | 1.9057e-05 | [0, 5.7514e-05] | 0.3678 |
| vmaf_mean | 0.017078 | [0.012849, 0.021617] | 1.0000 |
| p1203_o46 | 0.0014086 | [0.00072322, 0.0019901] | 0.9999 |
| stall_count | 0.00099206 | [0, 0.002994] | 0.3678 |
| stall_duration_s | 0.0019431 | [0, 0.0058641] | 0.3678 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 7.9851 | [6.147, 9.9356] | 1.0000 |
| switch_count | -0.059524 | [-0.075248, -0.044821] | 1.0000 |
| switch_magnitude_rungs | -0.0019841 | [-0.005988, 0] | 1.0000 |
| switch_magnitude_kbps | -1.9841 | [-5.988, 0] | 1.0000 |
| yin_qoe_vmaf | 0.017859 | [0.0087879, 0.025641] | 0.9999 |
| worst_stall_s | 0.0019431 | [0, 0.0058641] | 0.3678 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.05057 | [0.036476, 0.066206] | 1.0000 |
| worst_segment_bitrate_kbps | 0 | [0, 0] | 1.0000 |
| worst_switch_step_rungs | 0.05754 | [0.043608, 0.072279] | 0.0001 |
| redownload_bytes | -40279 | [-50989, -30049] | 1.0000 |
| total_bytes | 56693 | [41777, 72470] | 0.0001 |
| ssim_db_mean | 0.0094257 | [0.0072025, 0.011789] | 1.0000 |
| ssim_db_abs_change | -0.00089712 | [-0.001191, -0.00060616] | 1.0000 |
| puffer_objective | 0.0095277 | [0.0068203, 0.012369] | 1.0000 |
| ssim_db_switch_part | -2.9956e-05 | [-0.00021825, 0.00014231] | 0.6261 |
