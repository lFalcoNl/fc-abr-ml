# R19 simulator development check: r19b vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=7.400 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 7.400 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 26.82 |
| dashjs_throughput:rebuffer_ratio | 7.40 |
| dashjs_throughput:vmaf_mean | 33.04 |
| dashjs_bola:yin_qoe_bitrate | 28.95 |
| dashjs_bola:vmaf_mean | 40.49 |
| robustmpc:yin_qoe_bitrate | 54.12 |
| robustmpc:rebuffer_ratio | 32.96 |
| robustmpc:vmaf_mean | 33.18 |
| fugu:yin_qoe_bitrate | 12.52 |
| fugu:rebuffer_ratio | 38.59 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -63.711 [-77.316, -49.849]
- vmaf_p5 vs fugu: -0.92474 [-1.1589, -0.69]
- total_bytes vs dashjs_bola: -2.2023e+05 [-4.2718e+05, -22036]
- ssim_db_mean vs fugu: -0.019311 [-0.032465, -0.0056068]
- ssim_db_abs_change vs fugu: -0.01848 [-0.023559, -0.013322]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00052545, z 2.55; fugu:vmaf_mean: advantage 0.26084, z 6.51

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | -2.1186 | [-4.3417, -0.013602] | 0.0 | 0.0243 | 0.2430 | False | 0.1701 | False |  |
| dashjs_throughput | rebuffer_ratio | 4.0598e-05 | [-9.7279e-05, 0.00016612] | 0.0 | 0.7343 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.11856 | [-0.14583, -0.092477] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | -2.1186 | [-4.3417, -0.013602] | 0.0 | 0.0243 | 0.2430 | False | 0.1701 | False |  |
| dashjs_bola | vmaf_mean | -0.11856 | [-0.14583, -0.092477] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | -2.1186 | [-4.3417, -0.013602] | 0.0 | 0.0243 | 0.2430 | False | 0.1701 | False |  |
| robustmpc | rebuffer_ratio | 4.0598e-05 | [-9.7279e-05, 0.00016612] | 0.0 | 0.7343 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.11856 | [-0.14583, -0.092477] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | -2.1186 | [-4.3417, -0.013602] | 0.0 | 0.0243 | 0.2430 | False | 0.1701 | False |  |
| fugu | rebuffer_ratio | 4.0598e-05 | [-9.7279e-05, 0.00016612] | 0.0 | 0.7343 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 4000,
 "changed_vs_R15": 111,
 "changed_slow": 105,
 "segment0_abandoned_variant": 111,
 "segment0_abandoned_dashjs_throughput": 111,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [],
 "changed_without_seg0_abandon": 0,
 "changed_ids_head": [
  66,
  111,
  123,
  125,
  164,
  187,
  191,
  237,
  256,
  273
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
| yin_qoe_bitrate | -2.1186 | [-4.3417, -0.013602] | 0.0243 |
| rebuffer_ratio | -4.0598e-05 | [-0.00016612, 9.7279e-05] | 0.7343 |
| vmaf_mean | -0.11856 | [-0.14583, -0.092477] | 0.0001 |
| p1203_o46 | -0.0016848 | [-0.002917, -0.00048788] | 0.0021 |
| stall_count | -0.03375 | [-0.054537, -0.016788] | 1.0000 |
| stall_duration_s | 0.0025861 | [-0.014672, 0.021976] | 0.4088 |
| startup_time_s | -0.040033 | [-0.057879, -0.024937] | 1.0000 |
| delivered_bitrate_kbps | -4.4092 | [-6.2311, -2.7235] | 0.0001 |
| switch_count | -0.04725 | [-0.065868, -0.030126] | 1.0000 |
| switch_magnitude_rungs | -0.05475 | [-0.076174, -0.034852] | 1.0000 |
| switch_magnitude_kbps | -14.484 | [-25.525, -3.0914] | 0.9940 |
| yin_qoe_vmaf | -0.0318 | [-0.077595, 0.011046] | 0.0773 |
| worst_stall_s | 0.0027168 | [-0.0088017, 0.017781] | 0.3775 |
| worst_segment_vmaf | -0.39187 | [-0.50996, -0.28275] | 0.0001 |
| vmaf_p5 | -0.52475 | [-0.67608, -0.37874] | 0.0001 |
| worst_segment_bitrate_kbps | -2.6472 | [-3.5644, -1.805] | 0.0001 |
| worst_switch_step_rungs | -0.0085 | [-0.014724, -0.0024888] | 0.9968 |
| redownload_bytes | 8582.8 | [4372.2, 13321] | 0.0001 |
| total_bytes | -45760 | [-67108, -26169] | 1.0000 |
| ssim_db_mean | -0.010965 | [-0.013764, -0.0082718] | 0.0001 |
| ssim_db_abs_change | 0.0012055 | [0.0005925, 0.0018381] | 0.0001 |
| puffer_objective | -0.013181 | [-0.021441, -0.0058715] | 0.0001 |
| ssim_db_switch_part | -0.00090093 | [-0.0014788, -0.00034796] | 0.9991 |

### slow (n=2000, recordings=1693)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -1.9255 | [-5.8999, 1.7048] | 0.1650 |
| rebuffer_ratio | -8.1196e-05 | [-0.00032717, 0.00019544] | 0.7405 |
| vmaf_mean | -0.21122 | [-0.26073, -0.16583] | 0.0001 |
| p1203_o46 | -0.001669 | [-0.0036929, 0.00034477] | 0.0556 |
| stall_count | -0.0675 | [-0.10858, -0.034877] | 1.0000 |
| stall_duration_s | 0.0051722 | [-0.028875, 0.044203] | 0.4085 |
| startup_time_s | -0.08046 | [-0.116, -0.050395] | 1.0000 |
| delivered_bitrate_kbps | -6.5903 | [-9.6904, -3.9329] | 0.0001 |
| switch_count | -0.096 | [-0.13297, -0.061783] | 1.0000 |
| switch_magnitude_rungs | -0.115 | [-0.15696, -0.076224] | 1.0000 |
| switch_magnitude_kbps | -29.508 | [-50.259, -8.4817] | 0.9960 |
| yin_qoe_vmaf | -0.033018 | [-0.12107, 0.047571] | 0.2313 |
| worst_stall_s | 0.0054335 | [-0.017471, 0.036283] | 0.3792 |
| worst_segment_vmaf | -0.62648 | [-0.82096, -0.44964] | 0.0001 |
| vmaf_p5 | -0.83504 | [-1.0862, -0.60508] | 0.0001 |
| worst_segment_bitrate_kbps | -3.856 | [-5.2432, -2.6008] | 0.0001 |
| worst_switch_step_rungs | -0.021 | [-0.032762, -0.0099156] | 1.0000 |
| redownload_bytes | 10594 | [4367.8, 17911] | 0.0002 |
| total_bytes | -70831 | [-1.0883e+05, -38493] | 1.0000 |
| ssim_db_mean | -0.018666 | [-0.023494, -0.014257] | 0.0001 |
| ssim_db_abs_change | 0.0022685 | [0.0010662, 0.0035193] | 0.0001 |
| puffer_objective | -0.022958 | [-0.039546, -0.0087802] | 0.0004 |
| ssim_db_switch_part | -0.0019356 | [-0.0030778, -0.00082753] | 0.9999 |

### normal (n=2000, recordings=1953)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -2.3117 | [-4.505, -0.63105] | 0.0025 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | -0.025889 | [-0.04788, -0.0085141] | 0.0025 |
| p1203_o46 | -0.0017005 | [-0.0031606, -0.00055443] | 0.0025 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 0.00039391 | [1.6666e-05, 0.00097084] | 0.0025 |
| delivered_bitrate_kbps | -2.2281 | [-4.362, -0.57674] | 0.0025 |
| switch_count | 0.0015 | [-0.00050352, 0.0044933] | 0.1662 |
| switch_magnitude_rungs | 0.0055 | [-0.001004, 0.014028] | 0.0682 |
| switch_magnitude_kbps | 0.54 | [-7.3195, 7.4699] | 0.4025 |
| yin_qoe_vmaf | -0.030581 | [-0.057067, -0.0099802] | 0.0025 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | -0.15726 | [-0.29954, -0.047519] | 0.0025 |
| vmaf_p5 | -0.21446 | [-0.399, -0.069918] | 0.0025 |
| worst_segment_bitrate_kbps | -1.4384 | [-2.7275, -0.4131] | 0.0025 |
| worst_switch_step_rungs | 0.004 | [0.00049975, 0.0085384] | 0.0184 |
| redownload_bytes | 6571.9 | [1309.6, 13662] | 0.0067 |
| total_bytes | -20690 | [-43958, -3616.3] | 1.0000 |
| ssim_db_mean | -0.0032644 | [-0.0062254, -0.00098943] | 0.0025 |
| ssim_db_abs_change | 0.00014257 | [1.2338e-05, 0.00035354] | 0.0025 |
| puffer_objective | -0.0034041 | [-0.0064988, -0.0010057] | 0.0025 |
| ssim_db_switch_part | 0.00013376 | [1.8951e-05, 0.00030652] | 0.0025 |
