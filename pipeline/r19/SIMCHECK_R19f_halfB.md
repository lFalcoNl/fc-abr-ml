# R19 simulator development check: r19f vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**FAIL** per the DECISIONS criterion: gate_holds=True, min primary z=3.990 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 0 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 3.990 | False |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 20.06 |
| dashjs_throughput:rebuffer_ratio | 3.99 |
| dashjs_throughput:vmaf_mean | 25.35 |
| dashjs_bola:yin_qoe_bitrate | 21.49 |
| dashjs_bola:vmaf_mean | 30.12 |
| robustmpc:yin_qoe_bitrate | 41.61 |
| robustmpc:rebuffer_ratio | 25.21 |
| robustmpc:vmaf_mean | 25.04 |
| fugu:yin_qoe_bitrate | 9.59 |
| fugu:rebuffer_ratio | 28.54 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -50.309 [-69.192, -31.446]
- vmaf_p5 vs fugu: -0.3211 [-0.5874, -0.047722]
- ssim_db_abs_change vs fugu: -0.014524 [-0.021285, -0.0075985]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00037413, z 1.31; fugu:vmaf_mean: advantage 0.4203, z 8.13

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 4.6375 | [3.6122, 5.7214] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | 0 | [0, 0] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | 0.0097432 | [0.007369, 0.012288] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 4.6375 | [3.6122, 5.7214] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | 0.0097432 | [0.007369, 0.012288] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 4.6375 | [3.6122, 5.7214] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | 0 | [0, 0] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | 0.0097432 | [0.007369, 0.012288] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 4.6375 | [3.6122, 5.7214] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | 0 | [0, 0] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 97,
 "changed_slow": 4,
 "segment0_abandoned_variant": 0,
 "segment0_abandoned_dashjs_throughput": 54,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [
  111,
  123,
  125,
  187,
  191,
  237,
  273,
  469,
  495,
  519,
  577,
  581,
  679,
  793,
  799,
  837,
  1007,
  1029,
  1157,
  1369
 ],
 "changed_without_seg0_abandon": 97,
 "changed_ids_head": [
  1,
  23,
  71,
  119,
  169,
  183,
  211,
  239,
  241,
  355
 ]
}
```

## startup_time_s: ML advantage over dash.js arms (positive = ML starts faster)

| stratum | arm | vs Thr (s) | 95% CI | vs BOLA (s) | 95% CI |
|---|---|---|---|---|---|
| pooled | variant | -0.0442 | [-0.0750, -0.0191] | -0.0442 | [-0.0750, -0.0191] |
| pooled | R15 | -0.0442 | [-0.0750, -0.0191] | -0.0442 | [-0.0750, -0.0191] |
| slow | variant | -0.0884 | [-0.1522, -0.0395] | -0.0884 | [-0.1522, -0.0395] |
| slow | R15 | -0.0884 | [-0.1522, -0.0395] | -0.0884 | [-0.1522, -0.0395] |
| normal | variant | 0.0008 | [0.0000, 0.0019] | 0.0008 | [0.0000, 0.0019] |
| normal | R15 | 0.0008 | [0.0000, 0.0019] | 0.0008 | [0.0000, 0.0019] |

Mean startup (s): {"pooled": {"variant": 0.6335239890000001, "R15": 0.6335239890000001, "dashjs_throughput": 0.5893634340000001, "dashjs_bola": 0.5893634340000001}, "slow": {"variant": 1.120145310515873, "R15": 1.120145310515873, "dashjs_throughput": 1.031746070436508, "dashjs_bola": 1.031746070436508}, "normal": {"variant": 0.13905393649193548, "R15": 0.13905393649193548, "dashjs_throughput": 0.13984559375, "dashjs_bola": 0.13984559375}}

## Paired variant - R15, every metric (mean variant - R15; p = one-sided that the variant is worse)

### pooled (n=2000, recordings=1883)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 4.6375 | [3.6122, 5.7214] | 1.0000 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | 0.0097432 | [0.007369, 0.012288] | 1.0000 |
| p1203_o46 | 0.0010554 | [0.00081945, 0.0013063] | 1.0000 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 4.4571 | [3.4643, 5.5112] | 1.0000 |
| switch_count | -0.0285 | [-0.036018, -0.021382] | 1.0000 |
| switch_magnitude_rungs | -0.001 | [-0.0030242, 0] | 1.0000 |
| switch_magnitude_kbps | -1 | [-3.0242, 0] | 1.0000 |
| yin_qoe_vmaf | 0.012092 | [0.0090974, 0.015244] | 1.0000 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.02831 | [0.020835, 0.036542] | 1.0000 |
| worst_segment_bitrate_kbps | 0 | [0, 0] | 1.0000 |
| worst_switch_step_rungs | 0.029 | [0.021783, 0.036707] | 0.0001 |
| redownload_bytes | -19624 | [-25220, -14451] | 1.0000 |
| total_bytes | 33540 | [25471, 42213] | 0.0001 |
| ssim_db_mean | 0.0051345 | [0.0039432, 0.0063945] | 1.0000 |
| ssim_db_abs_change | -0.00043499 | [-0.00060564, -0.00026259] | 1.0000 |
| puffer_objective | 0.0055607 | [0.0042532, 0.0069362] | 1.0000 |
| ssim_db_switch_part | 8.0566e-05 | [6.5709e-08, 0.00016569] | 0.0251 |

### slow (n=1008, recordings=902)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 0.49405 | [0.029586, 1.1135] | 1.0000 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | 0.00093117 | [3.6627e-05, 0.0021147] | 1.0000 |
| p1203_o46 | 0.00014853 | [2.2396e-05, 0.00032933] | 1.0000 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 0.47636 | [0.024835, 1.0801] | 1.0000 |
| switch_count | -0.0019841 | [-0.00501, 0] | 1.0000 |
| switch_magnitude_rungs | 0 | [0, 0] | 1.0000 |
| switch_magnitude_kbps | 0 | [0, 0] | 1.0000 |
| yin_qoe_vmaf | 0.0011638 | [-1.3537e-05, 0.0027257] | 0.9695 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.0015734 | [0, 0.0037766] | 1.0000 |
| worst_segment_bitrate_kbps | 0 | [0, 0] | 1.0000 |
| worst_switch_step_rungs | 0.0019841 | [0, 0.00501] | 0.1291 |
| redownload_bytes | -1634.1 | [-4126.2, 0] | 1.0000 |
| total_bytes | 4320.3 | [310.44, 10617] | 0.0190 |
| ssim_db_mean | 0.00051609 | [1.7018e-05, 0.0011745] | 1.0000 |
| ssim_db_abs_change | -3.8804e-05 | [-9.5837e-05, 0] | 1.0000 |
| puffer_objective | 0.00055412 | [1.7018e-05, 0.0012644] | 1.0000 |
| ssim_db_switch_part | 1.7649e-05 | [-1.2977e-05, 5.6034e-05] | 0.1525 |

### normal (n=992, recordings=987)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 8.8478 | [6.9021, 10.943] | 1.0000 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | 0.018697 | [0.0142, 0.023699] | 1.0000 |
| p1203_o46 | 0.0019769 | [0.0015388, 0.0024387] | 1.0000 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 8.5021 | [6.619, 10.511] | 1.0000 |
| switch_count | -0.055444 | [-0.070352, -0.041456] | 1.0000 |
| switch_magnitude_rungs | -0.0020161 | [-0.0060606, 0] | 1.0000 |
| switch_magnitude_kbps | -2.0161 | [-6.0606, 0] | 1.0000 |
| yin_qoe_vmaf | 0.023196 | [0.017496, 0.029469] | 1.0000 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.055478 | [0.040902, 0.07197] | 1.0000 |
| worst_segment_bitrate_kbps | 0 | [0, 0] | 1.0000 |
| worst_switch_step_rungs | 0.056452 | [0.042466, 0.071573] | 0.0001 |
| redownload_bytes | -37905 | [-48683, -28025] | 1.0000 |
| total_bytes | 63231 | [48054, 79326] | 0.0001 |
| ssim_db_mean | 0.0098273 | [0.0075518, 0.012256] | 1.0000 |
| ssim_db_abs_change | -0.00083757 | [-0.0011713, -0.00050332] | 1.0000 |
| puffer_objective | 0.010648 | [0.0081619, 0.013295] | 1.0000 |
| ssim_db_switch_part | 0.0001445 | [-1.7759e-05, 0.00031203] | 0.0422 |
