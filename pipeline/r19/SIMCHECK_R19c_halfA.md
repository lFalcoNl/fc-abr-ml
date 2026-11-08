# R19 simulator development check: r19c vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=6.798 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 6.798 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 20.35 |
| dashjs_throughput:rebuffer_ratio | 6.80 |
| dashjs_throughput:vmaf_mean | 23.71 |
| dashjs_bola:yin_qoe_bitrate | 21.93 |
| dashjs_bola:vmaf_mean | 29.91 |
| robustmpc:yin_qoe_bitrate | 38.78 |
| robustmpc:rebuffer_ratio | 22.26 |
| robustmpc:vmaf_mean | 24.29 |
| fugu:yin_qoe_bitrate | 8.41 |
| fugu:rebuffer_ratio | 27.54 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -66.63 [-86.084, -48.122]
- vmaf_p5 vs fugu: -0.89014 [-1.2006, -0.585]
- total_bytes vs dashjs_bola: -2.9101e+05 [-5.7224e+05, -16491]
- ssim_db_mean vs fugu: -0.022654 [-0.041539, -0.0042784]
- ssim_db_abs_change vs fugu: -0.019667 [-0.026543, -0.012187]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00066021, z 2.40; fugu:vmaf_mean: advantage 0.25444, z 4.49

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | -0.18903 | [-3.1295, 2.2736] | 0.0 | 0.4751 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | 6.4637e-05 | [-8.3513e-05, 0.0002163] | 0.0 | 0.8107 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.093793 | [-0.12326, -0.065999] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | -0.18903 | [-3.1295, 2.2736] | 0.0 | 0.4751 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | -0.093793 | [-0.12326, -0.065999] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | -0.18903 | [-3.1295, 2.2736] | 0.0 | 0.4751 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | 6.4637e-05 | [-8.3513e-05, 0.0002163] | 0.0 | 0.8107 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.093793 | [-0.12326, -0.065999] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | -0.18903 | [-3.1295, 2.2736] | 0.0 | 0.4751 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | 6.4637e-05 | [-8.3513e-05, 0.0002163] | 0.0 | 0.8107 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 57,
 "changed_slow": 56,
 "segment0_abandoned_variant": 57,
 "segment0_abandoned_dashjs_throughput": 57,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [],
 "changed_without_seg0_abandon": 0,
 "changed_ids_head": [
  66,
  164,
  256,
  274,
  292,
  338,
  352,
  370,
  424,
  780
 ]
}
```

## startup_time_s: ML advantage over dash.js arms (positive = ML starts faster)

| stratum | arm | vs Thr (s) | 95% CI | vs BOLA (s) | 95% CI |
|---|---|---|---|---|---|
| pooled | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| pooled | R15 | -0.0359 | [-0.0542, -0.0196] | -0.0359 | [-0.0542, -0.0196] |
| slow | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| slow | R15 | -0.0724 | [-0.1095, -0.0394] | -0.0724 | [-0.1095, -0.0394] |
| normal | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| normal | R15 | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |

Mean startup (s): {"pooled": {"variant": 0.6226578875000001, "R15": 0.6585632845, "dashjs_throughput": 0.6226578875000001, "dashjs_bola": 0.6226578875000001}, "slow": {"variant": 1.1103821844758064, "R15": 1.1827746159274193, "dashjs_throughput": 1.1103821844758064, "dashjs_bola": 1.1103821844758064}, "normal": {"variant": 0.14267524603174603, "R15": 0.14267276785714283, "dashjs_throughput": 0.14267524603174603, "dashjs_bola": 0.14267524603174603}}

## Paired variant - R15, every metric (mean variant - R15; p = one-sided that the variant is worse)

### pooled (n=2000, recordings=1894)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -0.18903 | [-3.1295, 2.2736] | 0.4751 |
| rebuffer_ratio | -6.4637e-05 | [-0.0002163, 8.3513e-05] | 0.8107 |
| vmaf_mean | -0.093793 | [-0.12326, -0.065999] | 0.0001 |
| p1203_o46 | -0.001012 | [-0.0023557, 0.00020923] | 0.0531 |
| stall_count | -0.032 | [-0.064244, -0.009045] | 0.9999 |
| stall_duration_s | -0.0058232 | [-0.02298, 0.01069] | 0.7575 |
| startup_time_s | -0.035905 | [-0.054223, -0.019566] | 1.0000 |
| delivered_bitrate_kbps | -2.7914 | [-5.5981, -0.69505] | 0.0015 |
| switch_count | -0.041 | [-0.066567, -0.01924] | 1.0000 |
| switch_magnitude_rungs | -0.0525 | [-0.080931, -0.027707] | 1.0000 |
| switch_magnitude_kbps | -13.29 | [-23.642, -3.7732] | 0.9968 |
| yin_qoe_vmaf | 0.010716 | [-0.042943, 0.064187] | 0.6564 |
| worst_stall_s | -0.0031342 | [-0.015766, 0.011163] | 0.6935 |
| worst_segment_vmaf | -0.3008 | [-0.43116, -0.18587] | 0.0001 |
| vmaf_p5 | -0.43957 | [-0.63249, -0.27106] | 0.0001 |
| worst_segment_bitrate_kbps | -1.8227 | [-2.767, -1.0244] | 0.0001 |
| worst_switch_step_rungs | -0.012 | [-0.021117, -0.0034722] | 0.9972 |
| redownload_bytes | 5376.6 | [1176.7, 10543] | 0.0041 |
| total_bytes | -29197 | [-65258, -2409.9] | 0.9856 |
| ssim_db_mean | -0.0083835 | [-0.011709, -0.0055012] | 0.0001 |
| ssim_db_abs_change | 7.6461e-05 | [-0.00064007, 0.00078372] | 0.4117 |
| puffer_objective | -0.0061292 | [-0.01315, 0.00074046] | 0.0386 |
| ssim_db_switch_part | -0.00087277 | [-0.0015845, -0.00022039] | 0.9970 |

### slow (n=992, recordings=908)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 0.59575 | [-5.0495, 5.1074] | 0.6213 |
| rebuffer_ratio | -0.00013032 | [-0.00043567, 0.00016926] | 0.8143 |
| vmaf_mean | -0.1799 | [-0.23826, -0.12647] | 0.0001 |
| p1203_o46 | -0.0014184 | [-0.0037432, 0.00079488] | 0.1103 |
| stall_count | -0.064516 | [-0.12751, -0.018219] | 0.9999 |
| stall_duration_s | -0.01174 | [-0.046416, 0.021658] | 0.7647 |
| startup_time_s | -0.072392 | [-0.1095, -0.039449] | 1.0000 |
| delivered_bitrate_kbps | -4.6895 | [-10.083, -0.88452] | 0.0053 |
| switch_count | -0.083669 | [-0.13353, -0.039837] | 1.0000 |
| switch_magnitude_rungs | -0.10786 | [-0.16417, -0.057056] | 1.0000 |
| switch_magnitude_kbps | -27.384 | [-47.891, -7.7088] | 0.9964 |
| yin_qoe_vmaf | 0.031998 | [-0.071999, 0.14222] | 0.7236 |
| worst_stall_s | -0.006319 | [-0.032093, 0.021997] | 0.6991 |
| worst_segment_vmaf | -0.55112 | [-0.7875, -0.34225] | 0.0001 |
| vmaf_p5 | -0.81103 | [-1.1604, -0.49575] | 0.0001 |
| worst_segment_bitrate_kbps | -3.1577 | [-4.7079, -1.8208] | 0.0001 |
| worst_switch_step_rungs | -0.024194 | [-0.043, -0.0069716] | 0.9968 |
| redownload_bytes | 11917 | [3667.9, 22362] | 0.0004 |
| total_bytes | -46059 | [-1.1395e+05, 2229.4] | 0.9672 |
| ssim_db_mean | -0.01562 | [-0.022021, -0.010332] | 0.0001 |
| ssim_db_abs_change | 0.00021357 | [-0.0011989, 0.0015992] | 0.3840 |
| puffer_objective | -0.011133 | [-0.024874, 0.0028232] | 0.0589 |
| ssim_db_switch_part | -0.0017346 | [-0.0031884, -0.00044091] | 0.9957 |

### normal (n=1008, recordings=992)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -0.96136 | [-2.8985, 0] | 0.3662 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | -0.0090487 | [-0.027281, 0] | 0.3662 |
| p1203_o46 | -0.00061204 | [-0.0018453, 0] | 0.3662 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 2.4782e-06 | [0, 7.4716e-06] | 0.3662 |
| delivered_bitrate_kbps | -0.92345 | [-2.7842, 0] | 0.3662 |
| switch_count | 0.00099206 | [0, 0.002991] | 0.3662 |
| switch_magnitude_rungs | 0.0019841 | [0, 0.0059821] | 0.3662 |
| switch_magnitude_kbps | 0.58036 | [0, 1.7498] | 0.3662 |
| yin_qoe_vmaf | -0.010228 | [-0.030836, 0] | 0.3662 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | -0.05446 | [-0.1642, 0] | 0.3662 |
| vmaf_p5 | -0.073997 | [-0.2231, 0] | 0.3662 |
| worst_segment_bitrate_kbps | -0.50881 | [-1.534, 0] | 0.3662 |
| worst_switch_step_rungs | 0 | [0, 0] | 1.0000 |
| redownload_bytes | -1059.9 | [-3195.4, 0] | 1.0000 |
| total_bytes | -12603 | [-37998, 0] | 1.0000 |
| ssim_db_mean | -0.0012624 | [-0.0038062, 0] | 0.3662 |
| ssim_db_abs_change | -5.8469e-05 | [-0.00017628, 0] | 1.0000 |
| puffer_objective | -0.0012051 | [-0.0036334, 0] | 0.3662 |
| ssim_db_switch_part | -2.4652e-05 | [-7.4324e-05, 0] | 1.0000 |
