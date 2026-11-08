# R19 simulator development check: r19d_f15 vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=7.512 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 7.512 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 27.45 |
| dashjs_throughput:rebuffer_ratio | 7.51 |
| dashjs_throughput:vmaf_mean | 33.25 |
| dashjs_bola:yin_qoe_bitrate | 29.53 |
| dashjs_bola:vmaf_mean | 40.67 |
| robustmpc:yin_qoe_bitrate | 54.54 |
| robustmpc:rebuffer_ratio | 32.55 |
| robustmpc:vmaf_mean | 33.47 |
| fugu:yin_qoe_bitrate | 12.64 |
| fugu:rebuffer_ratio | 38.53 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -58.794 [-72.369, -44.811]
- vmaf_p5 vs fugu: -0.92051 [-1.1559, -0.68077]
- total_bytes vs dashjs_bola: -2.5243e+05 [-4.5763e+05, -55907]
- ssim_db_abs_change vs fugu: -0.017176 [-0.022228, -0.012008]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00052535, z 2.62; fugu:vmaf_mean: advantage 0.28132, z 7.05

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 2.9512 | [0.55367, 5.2078] | 0.0 | 0.9909 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | 4.0493e-05 | [-7.2894e-05, 0.00014849] | 0.0 | 0.7663 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.098077 | [-0.12224, -0.074362] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 2.9512 | [0.55367, 5.2078] | 0.0 | 0.9909 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | -0.098077 | [-0.12224, -0.074362] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 2.9512 | [0.55367, 5.2078] | 0.0 | 0.9909 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | 4.0493e-05 | [-7.2894e-05, 0.00014849] | 0.0 | 0.7663 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.098077 | [-0.12224, -0.074362] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 2.9512 | [0.55367, 5.2078] | 0.0 | 0.9909 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | 4.0493e-05 | [-7.2894e-05, 0.00014849] | 0.0 | 0.7663 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 4000,
 "changed_vs_R15": 300,
 "changed_slow": 118,
 "segment0_abandoned_variant": 111,
 "segment0_abandoned_dashjs_throughput": 111,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [],
 "changed_without_seg0_abandon": 189,
 "changed_ids_head": [
  1,
  23,
  66,
  71,
  102,
  106,
  111,
  119,
  123,
  125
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
| yin_qoe_bitrate | 2.9512 | [0.55367, 5.2078] | 0.9909 |
| rebuffer_ratio | -4.0493e-05 | [-0.00014849, 7.2894e-05] | 0.7663 |
| vmaf_mean | -0.098077 | [-0.12224, -0.074362] | 0.0001 |
| p1203_o46 | -0.00068405 | [-0.0018821, 0.0004866] | 0.1397 |
| stall_count | -0.03225 | [-0.051771, -0.016172] | 1.0000 |
| stall_duration_s | 0.0020141 | [-0.012829, 0.018725] | 0.4125 |
| startup_time_s | -0.040033 | [-0.057879, -0.024937] | 1.0000 |
| delivered_bitrate_kbps | 0.50779 | [-1.633, 2.5134] | 0.6939 |
| switch_count | -0.0665 | [-0.083416, -0.050462] | 1.0000 |
| switch_magnitude_rungs | -0.041 | [-0.060168, -0.022825] | 1.0000 |
| switch_magnitude_kbps | -9.8075 | [-19.302, 0.064903] | 0.9742 |
| yin_qoe_vmaf | -0.004474 | [-0.045558, 0.035415] | 0.4259 |
| worst_stall_s | 0.0019449 | [-0.0073576, 0.012762] | 0.3656 |
| worst_segment_vmaf | -0.3964 | [-0.51489, -0.28643] | 0.0001 |
| vmaf_p5 | -0.52052 | [-0.67649, -0.36881] | 0.0001 |
| worst_segment_bitrate_kbps | -2.5257 | [-3.4318, -1.6947] | 0.0001 |
| worst_switch_step_rungs | 0.02325 | [0.014811, 0.031679] | 0.0001 |
| redownload_bytes | -17989 | [-22872, -12912] | 1.0000 |
| total_bytes | -13560 | [-39914, 10568] | 0.8504 |
| ssim_db_mean | -0.0046356 | [-0.0073733, -0.0019353] | 0.0005 |
| ssim_db_abs_change | -9.8526e-05 | [-0.00064818, 0.00046077] | 0.6397 |
| puffer_objective | -0.0053446 | [-0.01256, 0.0011885] | 0.0594 |
| ssim_db_switch_part | -0.00048002 | [-0.00099365, 1.2922e-05] | 0.9722 |

### slow (n=2000, recordings=1693)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -0.034739 | [-4.0642, 3.7222] | 0.5185 |
| rebuffer_ratio | -9.059e-05 | [-0.00030313, 0.00013103] | 0.7985 |
| vmaf_mean | -0.1879 | [-0.23182, -0.14796] | 0.0001 |
| p1203_o46 | -0.0013433 | [-0.0032738, 0.00057548] | 0.0863 |
| stall_count | -0.065 | [-0.10315, -0.034074] | 1.0000 |
| stall_duration_s | 0.0030489 | [-0.026269, 0.036259] | 0.4453 |
| startup_time_s | -0.08046 | [-0.116, -0.050395] | 1.0000 |
| delivered_bitrate_kbps | -4.7192 | [-8.3246, -1.6028] | 0.0008 |
| switch_count | -0.0745 | [-0.10721, -0.043607] | 1.0000 |
| switch_magnitude_rungs | -0.0835 | [-0.12127, -0.047666] | 1.0000 |
| switch_magnitude_kbps | -16.255 | [-34.479, 2.2428] | 0.9580 |
| yin_qoe_vmaf | 0.00096879 | [-0.075407, 0.077104] | 0.5245 |
| worst_stall_s | 0.0029105 | [-0.01571, 0.024562] | 0.4097 |
| worst_segment_vmaf | -0.63554 | [-0.83122, -0.45715] | 0.0001 |
| vmaf_p5 | -0.87959 | [-1.1445, -0.63778] | 0.0001 |
| worst_segment_bitrate_kbps | -3.6129 | [-4.9938, -2.3873] | 0.0001 |
| worst_switch_step_rungs | -0.0145 | [-0.027068, -0.0024888] | 0.9927 |
| redownload_bytes | 4366.1 | [-1627.6, 10948] | 0.0865 |
| total_bytes | -54478 | [-98967, -15993] | 0.9984 |
| ssim_db_mean | -0.015498 | [-0.01998, -0.011406] | 0.0001 |
| ssim_db_abs_change | 0.00072214 | [-0.00031291, 0.0017826] | 0.0892 |
| puffer_objective | -0.017425 | [-0.03153, -0.0049148] | 0.0023 |
| ssim_db_switch_part | -0.001025 | [-0.0020139, -6.3388e-05] | 0.9823 |

### normal (n=2000, recordings=1953)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 5.9372 | [3.1657, 8.3122] | 1.0000 |
| rebuffer_ratio | 9.6049e-06 | [0, 2.8959e-05] | 0.3736 |
| vmaf_mean | -0.0082508 | [-0.032008, 0.010556] | 0.2292 |
| p1203_o46 | -2.4838e-05 | [-0.0016127, 0.0012607] | 0.5056 |
| stall_count | 0.0005 | [0, 0.0015075] | 0.3736 |
| stall_duration_s | 0.0009793 | [0, 0.0029527] | 0.3736 |
| startup_time_s | 0.00039391 | [1.6666e-05, 0.00097084] | 0.0025 |
| delivered_bitrate_kbps | 5.7348 | [3.0171, 8.0615] | 1.0000 |
| switch_count | -0.0585 | [-0.069465, -0.047738] | 1.0000 |
| switch_magnitude_rungs | 0.0015 | [-0.0045023, 0.0075188] | 0.3338 |
| switch_magnitude_kbps | -3.36 | [-10.855, 1.6333] | 0.8512 |
| yin_qoe_vmaf | -0.0099169 | [-0.03764, 0.012479] | 0.2204 |
| worst_stall_s | 0.0009793 | [0, 0.0029527] | 0.3736 |
| worst_segment_vmaf | -0.15726 | [-0.29954, -0.047519] | 0.0025 |
| vmaf_p5 | -0.16145 | [-0.35032, -0.013368] | 0.0172 |
| worst_segment_bitrate_kbps | -1.4384 | [-2.7275, -0.4131] | 0.0025 |
| worst_switch_step_rungs | 0.061 | [0.050298, 0.072313] | 0.0001 |
| redownload_bytes | -40345 | [-48069, -32958] | 1.0000 |
| total_bytes | 27358 | [-4740, 53727] | 0.0442 |
| ssim_db_mean | 0.0062268 | [0.0027426, 0.0092298] | 0.9996 |
| ssim_db_abs_change | -0.00091919 | [-0.0012121, -0.00061841] | 1.0000 |
| puffer_objective | 0.0067359 | [0.0031374, 0.009873] | 0.9997 |
| ssim_db_switch_part | 6.4994e-05 | [-7.1533e-05, 0.0001991] | 0.1682 |
