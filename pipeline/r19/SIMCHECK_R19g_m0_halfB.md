# R19 simulator development check: r19g_m0 vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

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
| dashjs_throughput:yin_qoe_bitrate | 21.11 |
| dashjs_throughput:rebuffer_ratio | 3.99 |
| dashjs_throughput:vmaf_mean | 25.65 |
| dashjs_bola:yin_qoe_bitrate | 22.45 |
| dashjs_bola:vmaf_mean | 30.40 |
| robustmpc:yin_qoe_bitrate | 43.10 |
| robustmpc:rebuffer_ratio | 25.21 |
| robustmpc:vmaf_mean | 25.41 |
| fugu:yin_qoe_bitrate | 9.83 |
| fugu:rebuffer_ratio | 28.54 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -38.23 [-57.047, -19.265]
- ssim_db_abs_change vs fugu: -0.013408 [-0.020121, -0.0065447]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00037413, z 1.31; fugu:vmaf_mean: advantage 0.44544, z 8.64

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 17.331 | [15.171, 19.631] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | 0 | [0, 0] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | 0.034887 | [0.030125, 0.03982] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 17.331 | [15.171, 19.631] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | 0.034887 | [0.030125, 0.03982] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 17.331 | [15.171, 19.631] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | 0 | [0, 0] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | 0.034887 | [0.030125, 0.03982] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 17.331 | [15.171, 19.631] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | 0 | [0, 0] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 712,
 "changed_slow": 20,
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
 "changed_without_seg0_abandon": 712,
 "changed_ids_head": [
  1,
  3,
  5,
  11,
  13,
  15,
  23,
  25,
  33,
  35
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
| yin_qoe_bitrate | 17.331 | [15.171, 19.631] | 1.0000 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | 0.034887 | [0.030125, 0.03982] | 1.0000 |
| p1203_o46 | 0.0032807 | [0.0028213, 0.0037559] | 1.0000 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 16.536 | [14.479, 18.682] | 1.0000 |
| switch_count | -0.1295 | [-0.14697, -0.11266] | 1.0000 |
| switch_magnitude_rungs | -0.003 | [-0.014903, 0.007534] | 0.7130 |
| switch_magnitude_kbps | -6.73 | [-21.284, 4.5238] | 0.8466 |
| yin_qoe_vmaf | 0.041873 | [0.036045, 0.047938] | 1.0000 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.08576 | [0.070321, 0.10164] | 1.0000 |
| worst_segment_bitrate_kbps | -0.086468 | [-0.26124, 0] | 0.3738 |
| worst_switch_step_rungs | 0.128 | [0.11233, 0.14415] | 0.0001 |
| redownload_bytes | -1.8607e+05 | [-1.9997e+05, -1.7264e+05] | 1.0000 |
| total_bytes | 10754 | [-6954.2, 29203] | 0.1202 |
| ssim_db_mean | 0.020036 | [0.017609, 0.022572] | 1.0000 |
| ssim_db_abs_change | -0.0015509 | [-0.0018477, -0.001259] | 1.0000 |
| puffer_objective | 0.021556 | [0.018942, 0.024276] | 1.0000 |
| ssim_db_switch_part | 5.945e-05 | [-0.0001381, 0.000266] | 0.2844 |

### slow (n=1008, recordings=902)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 1.7013 | [0.67643, 2.9246] | 1.0000 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | 0.00242 | [0.00029432, 0.0048076] | 0.9863 |
| p1203_o46 | 0.00015371 | [-0.00013425, 0.00043915] | 0.8621 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 1.4916 | [0.64538, 2.5051] | 1.0000 |
| switch_count | -0.014881 | [-0.030489, -0.0019841] | 0.9936 |
| switch_magnitude_rungs | 0 | [-0.01957, 0.018943] | 0.5165 |
| switch_magnitude_kbps | -5.4167 | [-28.683, 12.056] | 0.6693 |
| yin_qoe_vmaf | 0.0024375 | [-0.0012336, 0.0059703] | 0.9099 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.00060417 | [-0.011634, 0.010688] | 0.5759 |
| worst_segment_bitrate_kbps | -0.17156 | [-0.52194, 0] | 0.3667 |
| worst_switch_step_rungs | 0.011905 | [0.005, 0.019861] | 0.0002 |
| redownload_bytes | -10472 | [-16140, -5694.5] | 1.0000 |
| total_bytes | 8172.9 | [731.71, 17534] | 0.0141 |
| ssim_db_mean | 0.0019129 | [0.00086577, 0.0031477] | 1.0000 |
| ssim_db_abs_change | -2.8434e-05 | [-0.00033989, 0.00025442] | 0.5664 |
| puffer_objective | 0.0019408 | [0.00081116, 0.0032682] | 1.0000 |
| ssim_db_switch_part | 8.533e-05 | [-0.00016511, 0.00039025] | 0.2801 |

### normal (n=992, recordings=987)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 33.214 | [29.295, 37.344] | 1.0000 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | 0.067878 | [0.058994, 0.077286] | 1.0000 |
| p1203_o46 | 0.0064581 | [0.0056252, 0.0073273] | 1.0000 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 31.823 | [28.058, 35.759] | 1.0000 |
| switch_count | -0.24597 | [-0.2752, -0.21774] | 1.0000 |
| switch_magnitude_rungs | -0.0060484 | [-0.018182, 0] | 1.0000 |
| switch_magnitude_kbps | -8.0645 | [-24.242, 0] | 1.0000 |
| yin_qoe_vmaf | 0.081944 | [0.071439, 0.093059] | 1.0000 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.17229 | [0.14453, 0.20166] | 1.0000 |
| worst_segment_bitrate_kbps | 0 | [0, 0] | 1.0000 |
| worst_switch_step_rungs | 0.24597 | [0.21818, 0.27475] | 0.0001 |
| redownload_bytes | -3.645e+05 | [-3.8543e+05, -3.4462e+05] | 1.0000 |
| total_bytes | 13376 | [-20875, 48937] | 0.2274 |
| ssim_db_mean | 0.038452 | [0.034017, 0.043079] | 1.0000 |
| ssim_db_abs_change | -0.0030979 | [-0.0035873, -0.0026211] | 1.0000 |
| puffer_objective | 0.041488 | [0.036765, 0.046441] | 1.0000 |
| ssim_db_switch_part | 3.3153e-05 | [-0.00026864, 0.00031247] | 0.4046 |
