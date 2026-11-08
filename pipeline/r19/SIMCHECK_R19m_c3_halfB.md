# R19 simulator development check: r19m_c3 vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**FAIL** per the DECISIONS criterion: gate_holds=True, min primary z=3.476 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 0 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 3.476 | False |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 21.67 |
| dashjs_throughput:rebuffer_ratio | 3.48 |
| dashjs_throughput:vmaf_mean | 25.87 |
| dashjs_bola:yin_qoe_bitrate | 23.00 |
| dashjs_bola:vmaf_mean | 30.58 |
| robustmpc:yin_qoe_bitrate | 43.98 |
| robustmpc:rebuffer_ratio | 25.27 |
| robustmpc:vmaf_mean | 25.65 |
| fugu:yin_qoe_bitrate | 9.94 |
| fugu:rebuffer_ratio | 28.57 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -31.302 [-50.196, -12.409]
- ssim_db_abs_change vs fugu: -0.013207 [-0.019894, -0.006342]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00025899, z 0.86; fugu:vmaf_mean: advantage 0.46371, z 9.02

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 23.25 | [19.885, 26.511] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | -0.00011515 | [-0.00027347, -8.3599e-06] | 0.0 | 0.0060 | 0.0600 | False | 0.0600 | False |  |
| dashjs_throughput | vmaf_mean | 0.053158 | [0.046814, 0.059879] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 23.25 | [19.885, 26.511] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | 0.053158 | [0.046814, 0.059879] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 23.25 | [19.885, 26.511] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | -0.00011515 | [-0.00027347, -8.3599e-06] | 0.0 | 0.0060 | 0.0600 | False | 0.0600 | False |  |
| robustmpc | vmaf_mean | 0.053158 | [0.046814, 0.059879] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 23.25 | [19.885, 26.511] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | -0.00011515 | [-0.00027347, -8.3599e-06] | 0.0 | 0.0060 | 0.0600 | False | 0.0600 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 831,
 "changed_slow": 38,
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
 "changed_without_seg0_abandon": 831,
 "changed_ids_head": [
  1,
  3,
  5,
  11,
  13,
  15,
  23,
  25,
  27,
  33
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
| yin_qoe_bitrate | 23.25 | [19.885, 26.511] | 1.0000 |
| rebuffer_ratio | 0.00011515 | [8.3599e-06, 0.00027347] | 0.0060 |
| vmaf_mean | 0.053158 | [0.046814, 0.059879] | 1.0000 |
| p1203_o46 | 0.003527 | [0.0017881, 0.0049712] | 1.0000 |
| stall_count | 0.0085 | [0.0010015, 0.01839] | 0.0103 |
| stall_duration_s | 0.014413 | [0.00085731, 0.034379] | 0.0060 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 23.463 | [20.512, 26.326] | 1.0000 |
| switch_count | -0.173 | [-0.19369, -0.15292] | 1.0000 |
| switch_magnitude_rungs | 0.014 | [-0.0034791, 0.032762] | 0.0622 |
| switch_magnitude_kbps | 13.715 | [-7.9842, 36.094] | 0.1023 |
| yin_qoe_vmaf | 0.031693 | [-0.010504, 0.061475] | 0.9390 |
| worst_stall_s | 0.01006 | [-6.4324e-05, 0.028535] | 0.0375 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.14073 | [0.11835, 0.16478] | 1.0000 |
| worst_segment_bitrate_kbps | -0.060784 | [-0.26505, 0.075534] | 0.3198 |
| worst_switch_step_rungs | 0.185 | [0.16634, 0.20397] | 0.0001 |
| redownload_bytes | -2.1842e+05 | [-2.3288e+05, -2.0431e+05] | 1.0000 |
| total_bytes | 58503 | [28431, 85840] | 0.0003 |
| ssim_db_mean | 0.028391 | [0.025298, 0.03154] | 1.0000 |
| ssim_db_abs_change | -0.0017524 | [-0.0021621, -0.0013227] | 1.0000 |
| puffer_objective | 0.024343 | [0.015588, 0.031125] | 1.0000 |
| ssim_db_switch_part | 0.00075833 | [0.00040694, 0.0011601] | 0.0001 |

### slow (n=1008, recordings=902)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 0.84735 | [-3.7487, 4.3424] | 0.6879 |
| rebuffer_ratio | 0.00022847 | [1.6651e-05, 0.00053355] | 0.0063 |
| vmaf_mean | 0.0083536 | [0.0028023, 0.014318] | 0.9982 |
| p1203_o46 | -0.0021563 | [-0.0053862, 0.00046115] | 0.0617 |
| stall_count | 0.016865 | [0.001996, 0.036241] | 0.0101 |
| stall_duration_s | 0.028597 | [0.001705, 0.067566] | 0.0063 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 2.7562 | [-0.80749, 5.5096] | 0.9418 |
| switch_count | -0.016865 | [-0.037549, 0.0039605] | 0.9510 |
| switch_magnitude_rungs | 0.021825 | [-0.0070856, 0.053659] | 0.0797 |
| switch_magnitude_kbps | 17.292 | [-16.734, 53.892] | 0.1608 |
| yin_qoe_vmaf | -0.050414 | [-0.13089, 0.0059445] | 0.0799 |
| worst_stall_s | 0.019961 | [-0.00013486, 0.055923] | 0.0379 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.026374 | [0.0029201, 0.055347] | 0.9885 |
| worst_segment_bitrate_kbps | -0.1206 | [-0.53162, 0.1584] | 0.3180 |
| worst_switch_step_rungs | 0.02877 | [0.017699, 0.041339] | 0.0001 |
| redownload_bytes | -20184 | [-27755, -13332] | 1.0000 |
| total_bytes | 8988.1 | [-34081, 38356] | 0.2769 |
| ssim_db_mean | 0.0038709 | [0.00090905, 0.0064938] | 0.9930 |
| ssim_db_abs_change | 0.000379 | [-0.00015884, 0.00098577] | 0.0938 |
| puffer_objective | -0.0079395 | [-0.023897, 0.0036107] | 0.1244 |
| ssim_db_switch_part | 0.00083699 | [0.00024924, 0.0015397] | 0.0009 |

### normal (n=992, recordings=987)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 46.013 | [41.368, 50.791] | 1.0000 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | 0.098684 | [0.087773, 0.10993] | 1.0000 |
| p1203_o46 | 0.0093019 | [0.0083101, 0.010336] | 1.0000 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 44.505 | [40.096, 48.992] | 1.0000 |
| switch_count | -0.33165 | [-0.36502, -0.2994] | 1.0000 |
| switch_magnitude_rungs | 0.0060484 | [-0.012121, 0.024194] | 0.2767 |
| switch_magnitude_kbps | 10.081 | [-16.145, 36.29] | 0.2355 |
| yin_qoe_vmaf | 0.11512 | [0.10256, 0.12804] | 1.0000 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.25693 | [0.22118, 0.29512] | 1.0000 |
| worst_segment_bitrate_kbps | 0 | [0, 0] | 1.0000 |
| worst_switch_step_rungs | 0.34375 | [0.31187, 0.37677] | 0.0001 |
| redownload_bytes | -4.1986e+05 | [-4.4003e+05, -3.9997e+05] | 1.0000 |
| total_bytes | 1.0882e+05 | [66701, 1.5356e+05] | 0.0001 |
| ssim_db_mean | 0.053306 | [0.048232, 0.058493] | 1.0000 |
| ssim_db_abs_change | -0.0039181 | [-0.0044812, -0.003364] | 1.0000 |
| puffer_objective | 0.057146 | [0.051745, 0.062735] | 1.0000 |
| ssim_db_switch_part | 0.00067841 | [0.00030355, 0.0010547] | 0.0002 |
