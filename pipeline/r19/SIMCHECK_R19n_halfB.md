# R19 simulator development check: r19n vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**FAIL** per the DECISIONS criterion: gate_holds=True, min primary z=3.687 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 0 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 3.687 | False |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 21.97 |
| dashjs_throughput:rebuffer_ratio | 3.69 |
| dashjs_throughput:vmaf_mean | 25.97 |
| dashjs_bola:yin_qoe_bitrate | 23.26 |
| dashjs_bola:vmaf_mean | 30.71 |
| robustmpc:yin_qoe_bitrate | 44.49 |
| robustmpc:rebuffer_ratio | 25.62 |
| robustmpc:vmaf_mean | 25.73 |
| fugu:yin_qoe_bitrate | 10.02 |
| fugu:rebuffer_ratio | 28.53 |

## analysis14 80-cell cross-check violations

- none

## Confirmatory non-inferiority bar (12 cells, one-sided 95% lower bound, Holm 12): MET; dev-ready (minimum criterion + bar): False

| comparator | metric | margin | ML advantage | lower 95% bound | headroom (bound + margin) | Holm p | non-inferior |
|---|---|---|---|---|---|---|---|
| dashjs_throughput | startup_time_s | 0.25 | -0.04416 | -0.06911 | 0.1809 | 0.0012 | True |
| dashjs_throughput | stall_count | 0.05 | 0.246 | 0.1836 | 0.2336 | 0.0012 | True |
| dashjs_throughput | vmaf_p5 | 1.0 | 6.052 | 5.587 | 6.587 | 0.0012 | True |
| dashjs_bola | startup_time_s | 0.25 | -0.04416 | -0.06911 | 0.1809 | 0.0012 | True |
| dashjs_bola | stall_count | 0.05 | 0.1135 | 0.05583 | 0.1058 | 0.0012 | True |
| dashjs_bola | vmaf_p5 | 1.0 | 15.1 | 14.39 | 15.39 | 0.0012 | True |
| robustmpc | startup_time_s | 0.25 | 0 | 0 | 0.25 | 0.0012 | True |
| robustmpc | stall_count | 0.05 | 1.411 | 1.321 | 1.371 | 0.0012 | True |
| robustmpc | vmaf_p5 | 1.0 | 5.449 | 5.016 | 6.016 | 0.0012 | True |
| fugu | startup_time_s | 0.25 | 0 | 0 | 0.25 | 0.0012 | True |
| fugu | stall_count | 0.05 | 3.223 | 3.069 | 3.119 | 0.0012 | True |
| fugu | vmaf_p5 | 1.0 | -0.1741 | -0.3951 | 0.6049 | 0.0012 | True |

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -27.351 [-46.43, -8.5281]
- total_bytes vs dashjs_bola: -3.9967e+05 [-6.7923e+05, -1.2627e+05]
- ssim_db_abs_change vs fugu: -0.013472 [-0.020176, -0.0066278]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00028846, z 1.00; fugu:vmaf_mean: advantage 0.46487, z 8.95

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 27.421 | [23.981, 30.762] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | -8.5673e-05 | [-0.00029142, 9.877e-05] | 0.0 | 0.1857 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | 0.054321 | [0.041044, 0.064721] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 27.421 | [23.981, 30.762] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | 0.054321 | [0.041044, 0.064721] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 27.421 | [23.981, 30.762] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | -8.5673e-05 | [-0.00029142, 9.877e-05] | 0.0 | 0.1857 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | 0.054321 | [0.041044, 0.064721] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 27.421 | [23.981, 30.762] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | -8.5673e-05 | [-0.00029142, 9.877e-05] | 0.0 | 0.1857 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 895,
 "changed_slow": 52,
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
 "changed_without_seg0_abandon": 895,
 "changed_ids_head": [
  1,
  3,
  5,
  11,
  13,
  15,
  21,
  23,
  25,
  27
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
| yin_qoe_bitrate | 27.421 | [23.981, 30.762] | 1.0000 |
| rebuffer_ratio | 8.5673e-05 | [-9.877e-05, 0.00029142] | 0.1857 |
| vmaf_mean | 0.054321 | [0.041044, 0.064721] | 1.0000 |
| p1203_o46 | 0.0048398 | [0.0036048, 0.0058978] | 1.0000 |
| stall_count | 0.004 | [-0.0014933, 0.0105] | 0.0943 |
| stall_duration_s | 0.0094336 | [-0.017739, 0.0384] | 0.2370 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 27.415 | [24.502, 30.38] | 1.0000 |
| switch_count | -0.198 | [-0.22111, -0.17539] | 1.0000 |
| switch_magnitude_rungs | 0.0225 | [0.0039879, 0.043653] | 0.0094 |
| switch_magnitude_kbps | 23.42 | [0.51946, 48.671] | 0.0226 |
| yin_qoe_vmaf | 0.041922 | [-0.015916, 0.089636] | 0.9320 |
| worst_stall_s | 0.0079533 | [-0.017801, 0.037161] | 0.2815 |
| worst_segment_vmaf | -0.0028 | [-0.014401, 0.0069466] | 0.3232 |
| vmaf_p5 | 0.17529 | [0.12786, 0.2252] | 1.0000 |
| worst_segment_bitrate_kbps | -0.046874 | [-0.27573, 0.14521] | 0.3438 |
| worst_switch_step_rungs | 0.219 | [0.19833, 0.23968] | 0.0001 |
| redownload_bytes | -1.4419e+05 | [-1.5539e+05, -1.3338e+05] | 1.0000 |
| total_bytes | 1.8791e+05 | [1.5812e+05, 2.1805e+05] | 0.0001 |
| ssim_db_mean | 0.032109 | [0.028754, 0.035516] | 1.0000 |
| ssim_db_abs_change | -0.001487 | [-0.0019969, -0.00091978] | 1.0000 |
| puffer_objective | 0.029792 | [0.017963, 0.040511] | 1.0000 |
| ssim_db_switch_part | 0.0013167 | [0.00080703, 0.001929] | 0.0001 |

### slow (n=1008, recordings=902)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 3.1878 | [-0.79123, 6.9689] | 0.9446 |
| rebuffer_ratio | 0.00016922 | [-0.00019063, 0.00057833] | 0.1875 |
| vmaf_mean | 0.0013219 | [-0.020653, 0.015742] | 0.6025 |
| p1203_o46 | -0.00047287 | [-0.0025814, 0.0013178] | 0.3302 |
| stall_count | 0.0069444 | [-0.0030242, 0.019589] | 0.1285 |
| stall_duration_s | 0.018641 | [-0.033915, 0.076115] | 0.2455 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 4.8203 | [2.2691, 7.3663] | 0.9996 |
| switch_count | -0.021825 | [-0.048086, 0.0029912] | 0.9625 |
| switch_magnitude_rungs | 0.036706 | [0.0019646, 0.075204] | 0.0211 |
| switch_magnitude_kbps | 34.563 | [-6.2469, 78.282] | 0.0485 |
| yin_qoe_vmaf | -0.040311 | [-0.15403, 0.050558] | 0.2294 |
| worst_stall_s | 0.015703 | [-0.03385, 0.073394] | 0.2868 |
| worst_segment_vmaf | -0.0055556 | [-0.028459, 0.012457] | 0.3246 |
| vmaf_p5 | 0.043788 | [-0.032475, 0.12167] | 0.8715 |
| worst_segment_bitrate_kbps | -0.093004 | [-0.5399, 0.28739] | 0.3416 |
| worst_switch_step_rungs | 0.043651 | [0.029146, 0.05906] | 0.0001 |
| redownload_bytes | -15823 | [-22148, -10141] | 1.0000 |
| total_bytes | 44801 | [15691, 74584] | 0.0020 |
| ssim_db_mean | 0.0048484 | [0.0016906, 0.0078429] | 0.9989 |
| ssim_db_abs_change | 0.0009119 | [0.00018122, 0.0017866] | 0.0032 |
| puffer_objective | -0.0035015 | [-0.026061, 0.01603] | 0.3889 |
| ssim_db_switch_part | 0.0016118 | [0.00067539, 0.0027348] | 0.0001 |

### normal (n=992, recordings=987)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 52.045 | [47.027, 57.072] | 1.0000 |
| rebuffer_ratio | 7.8073e-07 | [0, 2.3493e-06] | 0.3562 |
| vmaf_mean | 0.10817 | [0.096946, 0.11984] | 1.0000 |
| p1203_o46 | 0.010238 | [0.0091384, 0.011329] | 1.0000 |
| stall_count | 0.0010081 | [0, 0.0030334] | 0.3562 |
| stall_duration_s | 7.8133e-05 | [0, 0.00023511] | 0.3562 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 50.373 | [45.688, 55.179] | 1.0000 |
| switch_count | -0.37702 | [-0.41171, -0.34242] | 1.0000 |
| switch_magnitude_rungs | 0.0080645 | [-0.0060484, 0.024145] | 0.1648 |
| switch_magnitude_kbps | 12.097 | [-9.0726, 36.217] | 0.1648 |
| yin_qoe_vmaf | 0.12548 | [0.11257, 0.13893] | 1.0000 |
| worst_stall_s | 7.8133e-05 | [0, 0.00023511] | 0.3562 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.30892 | [0.25852, 0.37174] | 1.0000 |
| worst_segment_bitrate_kbps | 0 | [0, 0] | 1.0000 |
| worst_switch_step_rungs | 0.39718 | [0.36391, 0.43161] | 0.0001 |
| redownload_bytes | -2.7464e+05 | [-2.9201e+05, -2.5779e+05] | 1.0000 |
| total_bytes | 3.3332e+05 | [2.8361e+05, 3.8382e+05] | 0.0001 |
| ssim_db_mean | 0.059808 | [0.054534, 0.065241] | 1.0000 |
| ssim_db_abs_change | -0.0039246 | [-0.0045489, -0.0032776] | 1.0000 |
| puffer_objective | 0.063623 | [0.05804, 0.069417] | 1.0000 |
| ssim_db_switch_part | 0.0010168 | [0.0006121, 0.0014792] | 0.0001 |
