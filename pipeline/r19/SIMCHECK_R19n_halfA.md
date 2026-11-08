# R19 simulator development check: r19n vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**FAIL** per the DECISIONS criterion: gate_holds=False, min primary z=6.442 (bar 4.0), 3 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 0 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | False | False |
| all 10 primary z >= 4.0 | min 6.442 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 22.94 |
| dashjs_throughput:rebuffer_ratio | 6.44 |
| dashjs_throughput:vmaf_mean | 24.65 |
| dashjs_bola:yin_qoe_bitrate | 24.16 |
| dashjs_bola:vmaf_mean | 30.78 |
| robustmpc:yin_qoe_bitrate | 41.91 |
| robustmpc:rebuffer_ratio | 22.29 |
| robustmpc:vmaf_mean | 25.58 |
| fugu:yin_qoe_bitrate | 8.91 |
| fugu:rebuffer_ratio | 27.56 |

## analysis14 80-cell cross-check violations

- pooled startup_time_s vs dashjs_throughput: ML advantage -0.03591, p_holm 0.00193
- pooled startup_time_s vs dashjs_bola: ML advantage -0.03591, p_holm 0.00193
- pooled total_bytes vs dashjs_bola: ML advantage -5.061e+05, p_holm 0.0126

## Confirmatory non-inferiority bar (12 cells, one-sided 95% lower bound, Holm 12): MET; dev-ready (minimum criterion + bar): False

| comparator | metric | margin | ML advantage | lower 95% bound | headroom (bound + margin) | Holm p | non-inferior |
|---|---|---|---|---|---|---|---|
| dashjs_throughput | startup_time_s | 0.25 | -0.03591 | -0.0508 | 0.1992 | 0.0012 | True |
| dashjs_throughput | stall_count | 0.05 | 0.2965 | 0.2211 | 0.2711 | 0.0012 | True |
| dashjs_throughput | vmaf_p5 | 1.0 | 5.536 | 5.113 | 6.113 | 0.0012 | True |
| dashjs_bola | startup_time_s | 0.25 | -0.03591 | -0.0508 | 0.1992 | 0.0012 | True |
| dashjs_bola | stall_count | 0.05 | 0.1405 | 0.0685 | 0.1185 | 0.0012 | True |
| dashjs_bola | vmaf_p5 | 1.0 | 15.24 | 14.52 | 15.52 | 0.0012 | True |
| robustmpc | startup_time_s | 0.25 | 0 | 0 | 0.25 | 0.0012 | True |
| robustmpc | stall_count | 0.05 | 1.371 | 1.277 | 1.327 | 0.0012 | True |
| robustmpc | vmaf_p5 | 1.0 | 5.491 | 5.07 | 6.07 | 0.0012 | True |
| fugu | startup_time_s | 0.25 | 0 | 0 | 0.25 | 0.0012 | True |
| fugu | stall_count | 0.05 | 3.334 | 3.175 | 3.225 | 0.0012 | True |
| fugu | vmaf_p5 | 1.0 | -0.2742 | -0.5003 | 0.4997 | 0.0012 | True |

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: False.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -36.021 [-55.371, -17.785]
- vmaf_p5 vs fugu: -0.27421 [-0.54393, -0.0070856]
- total_bytes vs dashjs_bola: -5.0607e+05 [-7.8674e+05, -2.3499e+05]
- ssim_db_abs_change vs fugu: -0.018104 [-0.024942, -0.0107]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.0006255, z 2.17; fugu:vmaf_mean: advantage 0.40757, z 7.37

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 28.666 | [25.648, 31.79] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | 2.9932e-05 | [-4.4637e-05, 0.00012182] | 0.0 | 0.7486 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | 0.059335 | [0.051753, 0.066964] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 28.666 | [25.648, 31.79] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | 0.059335 | [0.051753, 0.066964] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 28.666 | [25.648, 31.79] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | 2.9932e-05 | [-4.4637e-05, 0.00012182] | 0.0 | 0.7486 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | 0.059335 | [0.051753, 0.066964] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 28.666 | [25.648, 31.79] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | 2.9932e-05 | [-4.4637e-05, 0.00012182] | 0.0 | 0.7486 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 910,
 "changed_slow": 61,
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
 "changed_without_seg0_abandon": 910,
 "changed_ids_head": [
  0,
  8,
  12,
  14,
  18,
  20,
  22,
  32,
  48,
  52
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
| yin_qoe_bitrate | 28.666 | [25.648, 31.79] | 1.0000 |
| rebuffer_ratio | -2.9932e-05 | [-0.00012182, 4.4637e-05] | 0.7486 |
| vmaf_mean | 0.059335 | [0.051753, 0.066964] | 1.0000 |
| p1203_o46 | 0.0052438 | [0.004267, 0.006172] | 1.0000 |
| stall_count | 0.001 | [-0.0025292, 0.0049311] | 0.3414 |
| stall_duration_s | -0.0036655 | [-0.01469, 0.0054191] | 0.7524 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 27.817 | [24.906, 30.796] | 1.0000 |
| switch_count | -0.207 | [-0.22796, -0.1864] | 1.0000 |
| switch_magnitude_rungs | 0.017 | [0.0029895, 0.035018] | 0.0062 |
| switch_magnitude_kbps | 19.195 | [4.7952, 35.475] | 0.0026 |
| yin_qoe_vmaf | 0.073612 | [0.053674, 0.094135] | 1.0000 |
| worst_stall_s | -0.0062938 | [-0.018589, 0.0021952] | 0.8896 |
| worst_segment_vmaf | -0.0041305 | [-0.013351, 0.0008821] | 0.3736 |
| vmaf_p5 | 0.17636 | [0.14375, 0.21171] | 1.0000 |
| worst_segment_bitrate_kbps | -0.18151 | [-0.60185, 0.19937] | 0.1859 |
| worst_switch_step_rungs | 0.2225 | [0.2012, 0.24422] | 0.0001 |
| redownload_bytes | -1.5274e+05 | [-1.643e+05, -1.4132e+05] | 1.0000 |
| total_bytes | 1.8586e+05 | [1.5511e+05, 2.1704e+05] | 0.0001 |
| ssim_db_mean | 0.032824 | [0.029558, 0.036192] | 1.0000 |
| ssim_db_abs_change | -0.0014861 | [-0.0020869, -0.00075373] | 0.9998 |
| puffer_objective | 0.035747 | [0.030932, 0.040865] | 1.0000 |
| ssim_db_switch_part | 0.00142 | [0.00086036, 0.002157] | 0.0001 |

### slow (n=992, recordings=908)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 5.9087 | [3.1984, 8.6378] | 1.0000 |
| rebuffer_ratio | -6.0194e-05 | [-0.00023371, 8.1223e-05] | 0.7603 |
| vmaf_mean | 0.010654 | [0.0024431, 0.018513] | 0.9938 |
| p1203_o46 | 0.00085989 | [-2.1448e-05, 0.0016804] | 0.9730 |
| stall_count | -0.0010081 | [-0.007085, 0.005015] | 0.7198 |
| stall_duration_s | -0.007353 | [-0.028545, 0.010014] | 0.7661 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 5.6527 | [3.2328, 8.1002] | 1.0000 |
| switch_count | -0.039315 | [-0.056854, -0.022379] | 1.0000 |
| switch_magnitude_rungs | 0.024194 | [-0.001, 0.057346] | 0.0338 |
| switch_magnitude_kbps | 20.292 | [-0.41477, 45.605] | 0.0284 |
| yin_qoe_vmaf | 0.022339 | [-0.013726, 0.060002] | 0.8880 |
| worst_stall_s | -0.012185 | [-0.035821, 0.0036387] | 0.8738 |
| worst_segment_vmaf | -0.0083276 | [-0.026879, 0.0017712] | 0.3790 |
| vmaf_p5 | 0.03834 | [0.0024844, 0.084913] | 0.9818 |
| worst_segment_bitrate_kbps | -0.56863 | [-1.2995, 0] | 0.0520 |
| worst_switch_step_rungs | 0.054435 | [0.038384, 0.071503] | 0.0001 |
| redownload_bytes | -25483 | [-34487, -17299] | 1.0000 |
| total_bytes | 38891 | [10931, 65491] | 0.0046 |
| ssim_db_mean | 0.0067716 | [0.0042334, 0.0094405] | 1.0000 |
| ssim_db_abs_change | 0.00055499 | [-0.00035728, 0.0018771] | 0.1800 |
| puffer_objective | 0.009169 | [0.0019214, 0.017195] | 0.9920 |
| ssim_db_switch_part | 0.0014305 | [0.00046604, 0.0027853] | 0.0001 |

### normal (n=1008, recordings=992)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 51.062 | [45.997, 56.065] | 1.0000 |
| rebuffer_ratio | -1.5091e-07 | [-5.5988e-05, 4.2794e-05] | 0.4562 |
| vmaf_mean | 0.10724 | [0.095453, 0.11936] | 1.0000 |
| p1203_o46 | 0.0095582 | [0.0079344, 0.011081] | 1.0000 |
| stall_count | 0.0029762 | [-0.00099404, 0.0078895] | 0.1257 |
| stall_duration_s | -3.6531e-05 | [-0.0057307, 0.0043269] | 0.4615 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 49.629 | [44.668, 54.556] | 1.0000 |
| switch_count | -0.37202 | [-0.40616, -0.33699] | 1.0000 |
| switch_magnitude_rungs | 0.0099206 | [-0.0019763, 0.023833] | 0.0711 |
| switch_magnitude_kbps | 18.115 | [0, 39.783] | 0.0254 |
| yin_qoe_vmaf | 0.12407 | [0.10765, 0.1412] | 1.0000 |
| worst_stall_s | -0.00049625 | [-0.0061374, 0.003871] | 0.5414 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.31219 | [0.26522, 0.36082] | 1.0000 |
| worst_segment_bitrate_kbps | 0.19947 | [0, 0.60199] | 1.0000 |
| worst_switch_step_rungs | 0.3879 | [0.35207, 0.42346] | 0.0001 |
| redownload_bytes | -2.7798e+05 | [-2.9591e+05, -2.5998e+05] | 1.0000 |
| total_bytes | 3.305e+05 | [2.7719e+05, 3.8542e+05] | 0.0001 |
| ssim_db_mean | 0.058464 | [0.052947, 0.063954] | 1.0000 |
| ssim_db_abs_change | -0.0034948 | [-0.004153, -0.002825] | 1.0000 |
| puffer_objective | 0.061903 | [0.055919, 0.067805] | 1.0000 |
| ssim_db_switch_part | 0.0014097 | [0.00092578, 0.001925] | 0.0001 |
