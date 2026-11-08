# R19 simulator development check: r19e_s2 vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=7.251 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 7.251 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 26.81 |
| dashjs_throughput:rebuffer_ratio | 7.25 |
| dashjs_throughput:vmaf_mean | 32.99 |
| dashjs_bola:yin_qoe_bitrate | 28.95 |
| dashjs_bola:vmaf_mean | 40.45 |
| robustmpc:yin_qoe_bitrate | 54.12 |
| robustmpc:rebuffer_ratio | 32.97 |
| robustmpc:vmaf_mean | 33.10 |
| fugu:yin_qoe_bitrate | 12.52 |
| fugu:rebuffer_ratio | 38.62 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -63.673 [-77.271, -49.826]
- vmaf_p5 vs fugu: -0.91821 [-1.1512, -0.68368]
- total_bytes vs dashjs_bola: -2.2071e+05 [-4.2757e+05, -22436]
- ssim_db_mean vs fugu: -0.018971 [-0.032181, -0.0052501]
- ssim_db_abs_change vs fugu: -0.018366 [-0.023438, -0.013206]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00050219, z 2.42; fugu:vmaf_mean: advantage 0.26571, z 6.61

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | -2.2067 | [-4.4255, -0.11442] | 0.0 | 0.0194 | 0.1940 | False | 0.1358 | False |  |
| dashjs_throughput | rebuffer_ratio | 1.7333e-05 | [-0.00011761, 0.00014056] | 0.0 | 0.6184 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.11369 | [-0.1403, -0.087686] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | -2.2067 | [-4.4255, -0.11442] | 0.0 | 0.0194 | 0.1940 | False | 0.1358 | False |  |
| dashjs_bola | vmaf_mean | -0.11369 | [-0.1403, -0.087686] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | -2.2067 | [-4.4255, -0.11442] | 0.0 | 0.0194 | 0.1940 | False | 0.1358 | False |  |
| robustmpc | rebuffer_ratio | 1.7333e-05 | [-0.00011761, 0.00014056] | 0.0 | 0.6184 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.11369 | [-0.1403, -0.087686] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | -2.2067 | [-4.4255, -0.11442] | 0.0 | 0.0194 | 0.1940 | False | 0.1358 | False |  |
| fugu | rebuffer_ratio | 1.7333e-05 | [-0.00011761, 0.00014056] | 0.0 | 0.6184 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 4000,
 "changed_vs_R15": 106,
 "changed_slow": 100,
 "segment0_abandoned_variant": 106,
 "segment0_abandoned_dashjs_throughput": 111,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [
  66,
  1426,
  2207,
  2242,
  2924
 ],
 "changed_without_seg0_abandon": 0,
 "changed_ids_head": [
  111,
  123,
  125,
  164,
  187,
  191,
  237,
  256,
  273,
  274
 ]
}
```

## startup_time_s: ML advantage over dash.js arms (positive = ML starts faster)

| stratum | arm | vs Thr (s) | 95% CI | vs BOLA (s) | 95% CI |
|---|---|---|---|---|---|
| pooled | variant | 0.0005 | [-0.0007, 0.0022] | 0.0005 | [-0.0007, 0.0022] |
| pooled | R15 | -0.0400 | [-0.0579, -0.0249] | -0.0400 | [-0.0579, -0.0249] |
| slow | variant | 0.0009 | [-0.0014, 0.0044] | 0.0009 | [-0.0014, 0.0044] |
| slow | R15 | -0.0805 | [-0.1160, -0.0504] | -0.0805 | [-0.1160, -0.0504] |
| normal | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| normal | R15 | 0.0004 | [0.0000, 0.0010] | 0.0004 | [0.0000, 0.0010] |

Mean startup (s): {"pooled": {"variant": 0.6055605505, "R15": 0.6460436367499999, "dashjs_throughput": 0.60601066075, "dashjs_bola": 0.60601066075}, "slow": {"variant": 1.0698493624999998, "R15": 1.151209446, "dashjs_throughput": 1.0707495829999998, "dashjs_bola": 1.0707495829999998}, "normal": {"variant": 0.1412717385, "R15": 0.1408778275, "dashjs_throughput": 0.1412717385, "dashjs_bola": 0.1412717385}}

## Paired variant - R15, every metric (mean variant - R15; p = one-sided that the variant is worse)

### pooled (n=4000, recordings=3625)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -2.2067 | [-4.4255, -0.11442] | 0.0194 |
| rebuffer_ratio | -1.7333e-05 | [-0.00014056, 0.00011761] | 0.6184 |
| vmaf_mean | -0.11369 | [-0.1403, -0.087686] | 0.0001 |
| p1203_o46 | -0.0018685 | [-0.0031055, -0.00069019] | 0.0004 |
| stall_count | -0.02875 | [-0.048359, -0.012931] | 1.0000 |
| stall_duration_s | 0.0050727 | [-0.011914, 0.024017] | 0.3037 |
| startup_time_s | -0.040483 | [-0.058217, -0.025424] | 1.0000 |
| delivered_bitrate_kbps | -4.3707 | [-6.1903, -2.6889] | 0.0001 |
| switch_count | -0.04525 | [-0.063587, -0.02814] | 1.0000 |
| switch_magnitude_rungs | -0.052 | [-0.073195, -0.032054] | 1.0000 |
| switch_magnitude_kbps | -13.734 | [-24.693, -2.4304] | 0.9913 |
| yin_qoe_vmaf | -0.031403 | [-0.07647, 0.011029] | 0.0779 |
| worst_stall_s | 0.0037441 | [-0.007698, 0.018847] | 0.3187 |
| worst_segment_vmaf | -0.37902 | [-0.49593, -0.27022] | 0.0001 |
| vmaf_p5 | -0.51822 | [-0.66865, -0.37228] | 0.0001 |
| worst_segment_bitrate_kbps | -2.5868 | [-3.5009, -1.744] | 0.0001 |
| worst_switch_step_rungs | -0.00775 | [-0.01383, -0.0017469] | 0.9939 |
| redownload_bytes | 8582.8 | [4372.2, 13321] | 0.0001 |
| total_bytes | -45279 | [-66633, -25751] | 1.0000 |
| ssim_db_mean | -0.010625 | [-0.013424, -0.0079299] | 0.0001 |
| ssim_db_abs_change | 0.0010912 | [0.00048867, 0.0017066] | 0.0003 |
| puffer_objective | -0.013724 | [-0.021941, -0.0063937] | 0.0001 |
| ssim_db_switch_part | -0.00084573 | [-0.0014047, -0.00030814] | 0.9987 |

### slow (n=2000, recordings=1693)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -2.1017 | [-6.0884, 1.5436] | 0.1395 |
| rebuffer_ratio | -3.4666e-05 | [-0.00027476, 0.00024003] | 0.6224 |
| vmaf_mean | -0.20148 | [-0.25035, -0.15609] | 0.0001 |
| p1203_o46 | -0.0020364 | [-0.0040277, -6.2762e-05] | 0.0211 |
| stall_count | -0.0575 | [-0.096416, -0.026812] | 1.0000 |
| stall_duration_s | 0.010145 | [-0.023364, 0.048948] | 0.3000 |
| startup_time_s | -0.08136 | [-0.11689, -0.051411] | 1.0000 |
| delivered_bitrate_kbps | -6.5134 | [-9.6196, -3.8614] | 0.0001 |
| switch_count | -0.092 | [-0.12892, -0.05832] | 1.0000 |
| switch_magnitude_rungs | -0.1095 | [-0.1509, -0.070774] | 1.0000 |
| switch_magnitude_kbps | -28.008 | [-48.565, -6.9931] | 0.9948 |
| yin_qoe_vmaf | -0.032225 | [-0.11929, 0.048058] | 0.2347 |
| worst_stall_s | 0.0074882 | [-0.015314, 0.038251] | 0.3178 |
| worst_segment_vmaf | -0.60077 | [-0.7962, -0.4256] | 0.0001 |
| vmaf_p5 | -0.82198 | [-1.0742, -0.593] | 0.0001 |
| worst_segment_bitrate_kbps | -3.7352 | [-5.1356, -2.478] | 0.0001 |
| worst_switch_step_rungs | -0.0195 | [-0.031141, -0.0085043] | 1.0000 |
| redownload_bytes | 10594 | [4367.8, 17911] | 0.0002 |
| total_bytes | -69868 | [-1.0808e+05, -37490] | 1.0000 |
| ssim_db_mean | -0.017986 | [-0.022784, -0.013634] | 0.0001 |
| ssim_db_abs_change | 0.0020398 | [0.0008898, 0.0032604] | 0.0001 |
| puffer_objective | -0.024043 | [-0.040489, -0.0099082] | 0.0002 |
| ssim_db_switch_part | -0.0018252 | [-0.0029276, -0.00075737] | 0.9998 |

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
