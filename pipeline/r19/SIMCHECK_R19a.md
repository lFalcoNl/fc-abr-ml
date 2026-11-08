# R19 simulator development check: r19a vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=7.545 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 7.545 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 26.84 |
| dashjs_throughput:rebuffer_ratio | 7.55 |
| dashjs_throughput:vmaf_mean | 33.03 |
| dashjs_bola:yin_qoe_bitrate | 28.98 |
| dashjs_bola:vmaf_mean | 40.49 |
| robustmpc:yin_qoe_bitrate | 54.19 |
| robustmpc:rebuffer_ratio | 32.99 |
| robustmpc:vmaf_mean | 33.17 |
| fugu:yin_qoe_bitrate | 12.52 |
| fugu:rebuffer_ratio | 38.57 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -63.689 [-77.364, -49.784]
- vmaf_p5 vs fugu: -0.92459 [-1.1586, -0.69]
- total_bytes vs dashjs_bola: -2.2003e+05 [-4.265e+05, -22490]
- ssim_db_mean vs fugu: -0.019444 [-0.032619, -0.0057425]
- ssim_db_abs_change vs fugu: -0.018366 [-0.023478, -0.013218]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.0005515, z 2.69; fugu:vmaf_mean: advantage 0.25959, z 6.46

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | -1.847 | [-4.156, 0.36076] | 0.0 | 0.0517 | 0.5169 | False | 0.3619 | False |  |
| dashjs_throughput | rebuffer_ratio | 6.6644e-05 | [-7.2294e-05, 0.00019118] | 0.0 | 0.8421 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.1198 | [-0.14729, -0.093429] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | -1.847 | [-4.156, 0.36076] | 0.0 | 0.0517 | 0.5169 | False | 0.3619 | False |  |
| dashjs_bola | vmaf_mean | -0.1198 | [-0.14729, -0.093429] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | -1.847 | [-4.156, 0.36076] | 0.0 | 0.0517 | 0.5169 | False | 0.3619 | False |  |
| robustmpc | rebuffer_ratio | 6.6644e-05 | [-7.2294e-05, 0.00019118] | 0.0 | 0.8421 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.1198 | [-0.14729, -0.093429] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | -1.847 | [-4.156, 0.36076] | 0.0 | 0.0517 | 0.5169 | False | 0.3619 | False |  |
| fugu | rebuffer_ratio | 6.6644e-05 | [-7.2294e-05, 0.00019118] | 0.0 | 0.8421 | 1.0000 | False | 1.0000 | False |  |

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
| yin_qoe_bitrate | -1.847 | [-4.156, 0.36076] | 0.0517 |
| rebuffer_ratio | -6.6644e-05 | [-0.00019118, 7.2294e-05] | 0.8421 |
| vmaf_mean | -0.1198 | [-0.14729, -0.093429] | 0.0001 |
| p1203_o46 | -0.001694 | [-0.0029231, -0.0005086] | 0.0023 |
| stall_count | -0.03525 | [-0.056026, -0.018415] | 1.0000 |
| stall_duration_s | -0.00017194 | [-0.017109, 0.019102] | 0.5252 |
| startup_time_s | -0.040033 | [-0.057879, -0.024937] | 1.0000 |
| delivered_bitrate_kbps | -4.387 | [-6.288, -2.6136] | 0.0001 |
| switch_count | -0.049 | [-0.067511, -0.031508] | 1.0000 |
| switch_magnitude_rungs | -0.05875 | [-0.07996, -0.038346] | 1.0000 |
| switch_magnitude_kbps | -18.142 | [-29.138, -6.9768] | 0.9990 |
| yin_qoe_vmaf | -0.02708 | [-0.073451, 0.016095] | 0.1179 |
| worst_stall_s | 0.0012798 | [-0.01033, 0.016533] | 0.4601 |
| worst_segment_vmaf | -0.39187 | [-0.50996, -0.28275] | 0.0001 |
| vmaf_p5 | -0.5246 | [-0.67587, -0.37856] | 0.0001 |
| worst_segment_bitrate_kbps | -2.6434 | [-3.5606, -1.8008] | 0.0001 |
| worst_switch_step_rungs | -0.01075 | [-0.016721, -0.0047523] | 0.9998 |
| redownload_bytes | 8409.2 | [4253.2, 13037] | 0.0001 |
| total_bytes | -45962 | [-68059, -25586] | 1.0000 |
| ssim_db_mean | -0.011098 | [-0.013984, -0.0083681] | 0.0001 |
| ssim_db_abs_change | 0.0010908 | [0.00050536, 0.0017012] | 0.0002 |
| puffer_objective | -0.012098 | [-0.020361, -0.0048325] | 0.0002 |
| ssim_db_switch_part | -0.0010291 | [-0.0015917, -0.00049463] | 0.9999 |

### slow (n=2000, recordings=1693)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -1.4793 | [-5.6982, 2.411] | 0.2451 |
| rebuffer_ratio | -0.00013329 | [-0.00037872, 0.00014265] | 0.8447 |
| vmaf_mean | -0.21377 | [-0.2641, -0.16781] | 0.0001 |
| p1203_o46 | -0.0016922 | [-0.003744, 0.00033356] | 0.0511 |
| stall_count | -0.0705 | [-0.111, -0.038024] | 1.0000 |
| stall_duration_s | -0.00034389 | [-0.034039, 0.038848] | 0.5286 |
| startup_time_s | -0.08046 | [-0.116, -0.050395] | 1.0000 |
| delivered_bitrate_kbps | -6.6005 | [-9.8958, -3.6877] | 0.0001 |
| switch_count | -0.099 | [-0.1368, -0.064897] | 1.0000 |
| switch_magnitude_rungs | -0.121 | [-0.1637, -0.081956] | 1.0000 |
| switch_magnitude_kbps | -34.925 | [-56.172, -13.617] | 0.9989 |
| yin_qoe_vmaf | -0.023799 | [-0.11142, 0.057642] | 0.3033 |
| worst_stall_s | 0.0025596 | [-0.020584, 0.033385] | 0.4628 |
| worst_segment_vmaf | -0.62648 | [-0.82096, -0.44964] | 0.0001 |
| vmaf_p5 | -0.83475 | [-1.0859, -0.60479] | 0.0001 |
| worst_segment_bitrate_kbps | -3.8484 | [-5.235, -2.5955] | 0.0001 |
| worst_switch_step_rungs | -0.025 | [-0.036725, -0.014156] | 1.0000 |
| redownload_bytes | 9246.9 | [3530.4, 16031] | 0.0002 |
| total_bytes | -72916 | [-1.1387e+05, -36998] | 1.0000 |
| ssim_db_mean | -0.018966 | [-0.023974, -0.014377] | 0.0001 |
| ssim_db_abs_change | 0.002059 | [0.00089619, 0.003264] | 0.0003 |
| puffer_objective | -0.020846 | [-0.037462, -0.0066347] | 0.0009 |
| ssim_db_switch_part | -0.0021528 | [-0.0032904, -0.0010776] | 1.0000 |

### normal (n=2000, recordings=1953)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -2.2147 | [-4.2796, -0.55246] | 0.0025 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | -0.025827 | [-0.047711, -0.0084934] | 0.0025 |
| p1203_o46 | -0.0016959 | [-0.0031568, -0.00055091] | 0.0025 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 0.00039391 | [1.6666e-05, 0.00097084] | 0.0025 |
| delivered_bitrate_kbps | -2.1735 | [-4.2301, -0.54251] | 0.0025 |
| switch_count | 0.001 | [-0.00099751, 0.0030075] | 0.2213 |
| switch_magnitude_rungs | 0.0035 | [-0.0015076, 0.0090046] | 0.1041 |
| switch_magnitude_kbps | -1.36 | [-7.8826, 2.6233] | 0.6197 |
| yin_qoe_vmaf | -0.03036 | [-0.056583, -0.0099155] | 0.0025 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | -0.15726 | [-0.29954, -0.047519] | 0.0025 |
| vmaf_p5 | -0.21446 | [-0.399, -0.069918] | 0.0025 |
| worst_segment_bitrate_kbps | -1.4384 | [-2.7275, -0.4131] | 0.0025 |
| worst_switch_step_rungs | 0.0035 | [0.00049975, 0.0074963] | 0.0184 |
| redownload_bytes | 7571.5 | [1841.4, 14768] | 0.0025 |
| total_bytes | -19009 | [-39562, -3616.3] | 1.0000 |
| ssim_db_mean | -0.0032304 | [-0.0061633, -0.00098943] | 0.0025 |
| ssim_db_abs_change | 0.00012269 | [-5.4648e-06, 0.00033786] | 0.0440 |
| puffer_objective | -0.0033507 | [-0.0063906, -0.0010057] | 0.0025 |
| ssim_db_switch_part | 9.4538e-05 | [1.8951e-05, 0.00019363] | 0.0025 |
