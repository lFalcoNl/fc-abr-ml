# R19 simulator development check: r19c vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=7.563 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 7.563 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 26.90 |
| dashjs_throughput:rebuffer_ratio | 7.56 |
| dashjs_throughput:vmaf_mean | 33.08 |
| dashjs_bola:yin_qoe_bitrate | 29.03 |
| dashjs_bola:vmaf_mean | 40.52 |
| robustmpc:yin_qoe_bitrate | 53.81 |
| robustmpc:rebuffer_ratio | 32.58 |
| robustmpc:vmaf_mean | 33.27 |
| fugu:yin_qoe_bitrate | 12.53 |
| fugu:rebuffer_ratio | 38.54 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -63.286 [-76.876, -49.421]
- vmaf_p5 vs fugu: -0.94944 [-1.1847, -0.70897]
- total_bytes vs dashjs_bola: -2.2047e+05 [-4.2564e+05, -23684]
- ssim_db_mean vs fugu: -0.018246 [-0.03143, -0.0046101]
- ssim_db_abs_change vs fugu: -0.017639 [-0.022704, -0.012459]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00053407, z 2.68; fugu:vmaf_mean: advantage 0.27132, z 6.80

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | -1.6308 | [-3.9154, 0.51881] | 0.0 | 0.0754 | 0.7539 | False | 0.5277 | False |  |
| dashjs_throughput | rebuffer_ratio | 4.9218e-05 | [-6.3568e-05, 0.00015624] | 0.0 | 0.8135 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.10808 | [-0.13237, -0.084631] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | -1.6308 | [-3.9154, 0.51881] | 0.0 | 0.0754 | 0.7539 | False | 0.5277 | False |  |
| dashjs_bola | vmaf_mean | -0.10808 | [-0.13237, -0.084631] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | -1.6308 | [-3.9154, 0.51881] | 0.0 | 0.0754 | 0.7539 | False | 0.5277 | False |  |
| robustmpc | rebuffer_ratio | 4.9218e-05 | [-6.3568e-05, 0.00015624] | 0.0 | 0.8135 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.10808 | [-0.13237, -0.084631] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | -1.6308 | [-3.9154, 0.51881] | 0.0 | 0.0754 | 0.7539 | False | 0.5277 | False |  |
| fugu | rebuffer_ratio | 4.9218e-05 | [-6.3568e-05, 0.00015624] | 0.0 | 0.8135 | 1.0000 | False | 1.0000 | False |  |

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
| yin_qoe_bitrate | -1.6308 | [-3.9154, 0.51881] | 0.0754 |
| rebuffer_ratio | -4.9218e-05 | [-0.00015624, 6.3568e-05] | 0.8135 |
| vmaf_mean | -0.10808 | [-0.13237, -0.084631] | 0.0001 |
| p1203_o46 | -0.0015598 | [-0.0027432, -0.00040162] | 0.0029 |
| stall_count | -0.03275 | [-0.052151, -0.016679] | 1.0000 |
| stall_duration_s | 0.00095231 | [-0.013794, 0.017538] | 0.4680 |
| startup_time_s | -0.040033 | [-0.057879, -0.024937] | 1.0000 |
| delivered_bitrate_kbps | -3.9836 | [-6.0425, -2.1194] | 0.0001 |
| switch_count | -0.0365 | [-0.052579, -0.021484] | 1.0000 |
| switch_magnitude_rungs | -0.04075 | [-0.05978, -0.02275] | 1.0000 |
| switch_magnitude_kbps | -9.5575 | [-18.918, 0.1394] | 0.9734 |
| yin_qoe_vmaf | -0.014844 | [-0.055642, 0.025126] | 0.2462 |
| worst_stall_s | 0.0014553 | [-0.0078825, 0.012297] | 0.4043 |
| worst_segment_vmaf | -0.3964 | [-0.51489, -0.28643] | 0.0001 |
| vmaf_p5 | -0.54945 | [-0.70524, -0.39753] | 0.0001 |
| worst_segment_bitrate_kbps | -2.5759 | [-3.4746, -1.7518] | 0.0001 |
| worst_switch_step_rungs | -0.00725 | [-0.013581, -0.00075188] | 0.9875 |
| redownload_bytes | 3408.8 | [619.33, 6667.6] | 0.0077 |
| total_bytes | -45517 | [-71283, -22084] | 1.0000 |
| ssim_db_mean | -0.0099002 | [-0.012509, -0.007379] | 0.0001 |
| ssim_db_abs_change | 0.00036388 | [-0.00017745, 0.00090184] | 0.0900 |
| puffer_objective | -0.010638 | [-0.01789, -0.0041706] | 0.0004 |
| ssim_db_switch_part | -0.00053257 | [-0.0010346, -4.2855e-05] | 0.9834 |

### slow (n=2000, recordings=1693)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -0.70589 | [-4.7135, 3.0162] | 0.3742 |
| rebuffer_ratio | -9.8437e-05 | [-0.00031147, 0.00012349] | 0.8162 |
| vmaf_mean | -0.19002 | [-0.23393, -0.15006] | 0.0001 |
| p1203_o46 | -0.0014043 | [-0.0033259, 0.00049976] | 0.0731 |
| stall_count | -0.0655 | [-0.10376, -0.034483] | 1.0000 |
| stall_duration_s | 0.0019046 | [-0.027398, 0.035355] | 0.4720 |
| startup_time_s | -0.08046 | [-0.116, -0.050395] | 1.0000 |
| delivered_bitrate_kbps | -5.4605 | [-9.0386, -2.4056] | 0.0001 |
| switch_count | -0.072 | [-0.10447, -0.041729] | 1.0000 |
| switch_magnitude_rungs | -0.085 | [-0.12281, -0.049376] | 1.0000 |
| switch_magnitude_kbps | -17.755 | [-35.744, 0.62144] | 0.9715 |
| yin_qoe_vmaf | 0.00073376 | [-0.075684, 0.076878] | 0.5231 |
| worst_stall_s | 0.0029105 | [-0.01571, 0.024562] | 0.4097 |
| worst_segment_vmaf | -0.63554 | [-0.83122, -0.45715] | 0.0001 |
| vmaf_p5 | -0.88444 | [-1.1499, -0.64281] | 0.0001 |
| worst_segment_bitrate_kbps | -3.7134 | [-5.0676, -2.4999] | 0.0001 |
| worst_switch_step_rungs | -0.0185 | [-0.030739, -0.006629] | 0.9994 |
| redownload_bytes | 8060.8 | [2592.2, 14398] | 0.0006 |
| total_bytes | -58456 | [-1.0289e+05, -20326] | 0.9992 |
| ssim_db_mean | -0.016402 | [-0.020845, -0.012357] | 0.0001 |
| ssim_db_abs_change | 0.00077937 | [-0.00025494, 0.0018388] | 0.0723 |
| puffer_objective | -0.017928 | [-0.032018, -0.0054293] | 0.0020 |
| ssim_db_switch_part | -0.0010736 | [-0.0020638, -0.00011657] | 0.9870 |

### normal (n=2000, recordings=1953)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -2.5557 | [-4.9121, -0.73211] | 0.0025 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | -0.026132 | [-0.048483, -0.0085619] | 0.0025 |
| p1203_o46 | -0.0017153 | [-0.0032122, -0.00054925] | 0.0025 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 0.00039391 | [1.6666e-05, 0.00097084] | 0.0025 |
| delivered_bitrate_kbps | -2.5068 | [-4.8176, -0.69835] | 0.0025 |
| switch_count | -0.001 | [-0.0039841, 0.0010015] | 0.8562 |
| switch_magnitude_rungs | 0.0035 | [-0.0015076, 0.0090046] | 0.1041 |
| switch_magnitude_kbps | -1.36 | [-7.8826, 2.6233] | 0.6197 |
| yin_qoe_vmaf | -0.030423 | [-0.056788, -0.0099202] | 0.0025 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | -0.15726 | [-0.29954, -0.047519] | 0.0025 |
| vmaf_p5 | -0.21446 | [-0.399, -0.069918] | 0.0025 |
| worst_segment_bitrate_kbps | -1.4384 | [-2.7275, -0.4131] | 0.0025 |
| worst_switch_step_rungs | 0.004 | [0.00049975, 0.0085384] | 0.0184 |
| redownload_bytes | -1243.3 | [-2742.3, -197.91] | 0.9956 |
| total_bytes | -32578 | [-62384, -9167.4] | 1.0000 |
| ssim_db_mean | -0.0033981 | [-0.0064738, -0.0010361] | 0.0025 |
| ssim_db_abs_change | -5.1607e-05 | [-0.00023509, 0.00016258] | 0.7177 |
| puffer_objective | -0.0033475 | [-0.0063952, -0.00099823] | 0.0025 |
| ssim_db_switch_part | 8.4204e-06 | [-4.8451e-05, 7.8514e-05] | 0.4251 |
