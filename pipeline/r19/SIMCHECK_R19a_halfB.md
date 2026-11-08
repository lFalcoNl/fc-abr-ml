# R19 simulator development check: r19a vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**PASS** per the DECISIONS criterion: gate_holds=True, min primary z=4.207 (bar 4.0), 0 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 3 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | True | True |
| all 10 primary z >= 4.0 | min 4.207 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 19.51 |
| dashjs_throughput:rebuffer_ratio | 4.21 |
| dashjs_throughput:vmaf_mean | 24.95 |
| dashjs_bola:yin_qoe_bitrate | 21.04 |
| dashjs_bola:vmaf_mean | 29.76 |
| robustmpc:yin_qoe_bitrate | 40.69 |
| robustmpc:rebuffer_ratio | 25.10 |
| robustmpc:vmaf_mean | 23.50 |
| fugu:yin_qoe_bitrate | 9.42 |
| fugu:rebuffer_ratio | 28.53 |

## analysis14 80-cell cross-check violations

- none

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: True.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -60.15 [-79.564, -40.898]
- vmaf_p5 vs fugu: -1.008 [-1.3626, -0.65707]
- ssim_db_abs_change vs fugu: -0.016267 [-0.023038, -0.009379]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00043119, z 1.52; fugu:vmaf_mean: advantage 0.2803, z 5.05

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | -3.0144 | [-6.6257, 0.37426] | 0.0 | 0.0408 | 0.4080 | False | 0.2856 | False |  |
| dashjs_throughput | rebuffer_ratio | 5.705e-05 | [-0.00010597, 0.00020526] | 0.0 | 0.7792 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | -0.13026 | [-0.17213, -0.092512] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | -3.0144 | [-6.6257, 0.37426] | 0.0 | 0.0408 | 0.4080 | False | 0.2856 | False |  |
| dashjs_bola | vmaf_mean | -0.13026 | [-0.17213, -0.092512] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | -3.0144 | [-6.6257, 0.37426] | 0.0 | 0.0408 | 0.4080 | False | 0.2856 | False |  |
| robustmpc | rebuffer_ratio | 5.705e-05 | [-0.00010597, 0.00020526] | 0.0 | 0.7792 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | -0.13026 | [-0.17213, -0.092512] | 0.5 | 1.0000 | 1.0000 | False | 0.0010 | True | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | -3.0144 | [-6.6257, 0.37426] | 0.0 | 0.0408 | 0.4080 | False | 0.2856 | False |  |
| fugu | rebuffer_ratio | 5.705e-05 | [-0.00010597, 0.00020526] | 0.0 | 0.7792 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 2000,
 "changed_vs_R15": 54,
 "changed_slow": 49,
 "segment0_abandoned_variant": 54,
 "segment0_abandoned_dashjs_throughput": 54,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [],
 "changed_without_seg0_abandon": 0,
 "changed_ids_head": [
  111,
  123,
  125,
  187,
  191,
  237,
  273,
  469,
  495,
  519
 ]
}
```

## startup_time_s: ML advantage over dash.js arms (positive = ML starts faster)

| stratum | arm | vs Thr (s) | 95% CI | vs BOLA (s) | 95% CI |
|---|---|---|---|---|---|
| pooled | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| pooled | R15 | -0.0442 | [-0.0750, -0.0191] | -0.0442 | [-0.0750, -0.0191] |
| slow | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| slow | R15 | -0.0884 | [-0.1522, -0.0395] | -0.0884 | [-0.1522, -0.0395] |
| normal | variant | 0.0000 | [0.0000, 0.0000] | 0.0000 | [0.0000, 0.0000] |
| normal | R15 | 0.0008 | [0.0000, 0.0019] | 0.0008 | [0.0000, 0.0019] |

Mean startup (s): {"pooled": {"variant": 0.5893634340000001, "R15": 0.6335239890000001, "dashjs_throughput": 0.5893634340000001, "dashjs_bola": 0.5893634340000001}, "slow": {"variant": 1.031746070436508, "R15": 1.120145310515873, "dashjs_throughput": 1.031746070436508, "dashjs_bola": 1.031746070436508}, "normal": {"variant": 0.13984559375, "R15": 0.13905393649193548, "dashjs_throughput": 0.13984559375, "dashjs_bola": 0.13984559375}}

## Paired variant - R15, every metric (mean variant - R15; p = one-sided that the variant is worse)

### pooled (n=2000, recordings=1883)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -3.0144 | [-6.6257, 0.37426] | 0.0408 |
| rebuffer_ratio | -5.705e-05 | [-0.00020526, 0.00010597] | 0.7792 |
| vmaf_mean | -0.13026 | [-0.17213, -0.092512] | 0.0001 |
| p1203_o46 | -0.0022496 | [-0.0043481, -0.00028039] | 0.0123 |
| stall_count | -0.033 | [-0.055444, -0.014035] | 0.9999 |
| stall_duration_s | 0.0054012 | [-0.018293, 0.033615] | 0.3773 |
| startup_time_s | -0.044161 | [-0.07503, -0.019067] | 1.0000 |
| delivered_bitrate_kbps | -5.3838 | [-8.597, -2.4884] | 0.0002 |
| switch_count | -0.043 | [-0.067932, -0.020582] | 0.9999 |
| switch_magnitude_rungs | -0.044 | [-0.072217, -0.017596] | 0.9996 |
| switch_magnitude_kbps | -14.44 | [-30.173, 0.94484] | 0.9690 |
| yin_qoe_vmaf | -0.047703 | [-0.11186, 0.0084625] | 0.0488 |
| worst_stall_s | 0.0021257 | [-0.0099917, 0.019132] | 0.4291 |
| worst_segment_vmaf | -0.48747 | [-0.68988, -0.30951] | 0.0001 |
| vmaf_p5 | -0.65858 | [-0.91671, -0.42417] | 0.0001 |
| worst_segment_bitrate_kbps | -3.3689 | [-5.0095, -1.9641] | 0.0001 |
| worst_switch_step_rungs | -0.006 | [-0.01445, 0.0024913] | 0.9232 |
| redownload_bytes | 11215 | [4452.7, 19303] | 0.0001 |
| total_bytes | -54757 | [-91286, -21976] | 0.9996 |
| ssim_db_mean | -0.012242 | [-0.016679, -0.0081524] | 0.0001 |
| ssim_db_abs_change | 0.0013083 | [0.00044463, 0.0022161] | 0.0012 |
| puffer_objective | -0.015685 | [-0.027979, -0.0052739] | 0.0009 |
| ssim_db_switch_part | -0.00048154 | [-0.0011732, 0.00020596] | 0.9166 |

### slow (n=1008, recordings=902)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -2.2505 | [-8.4666, 3.4009] | 0.2407 |
| rebuffer_ratio | -0.00011319 | [-0.00040199, 0.00021713] | 0.7721 |
| vmaf_mean | -0.21594 | [-0.28959, -0.14863] | 0.0001 |
| p1203_o46 | -0.0016987 | [-0.0050116, 0.0014903] | 0.1460 |
| stall_count | -0.065476 | [-0.11035, -0.027369] | 1.0000 |
| stall_duration_s | 0.010717 | [-0.035432, 0.067872] | 0.3585 |
| startup_time_s | -0.088399 | [-0.15222, -0.039456] | 1.0000 |
| delivered_bitrate_kbps | -6.9875 | [-12.271, -2.3427] | 0.0010 |
| switch_count | -0.08631 | [-0.13399, -0.040836] | 1.0000 |
| switch_magnitude_rungs | -0.092262 | [-0.14733, -0.038766] | 0.9997 |
| switch_magnitude_kbps | -25.372 | [-52.952, 3.8057] | 0.9563 |
| yin_qoe_vmaf | -0.044466 | [-0.15706, 0.059455] | 0.2229 |
| worst_stall_s | 0.0042177 | [-0.019587, 0.037627] | 0.4303 |
| worst_segment_vmaf | -0.70963 | [-1.021, -0.4353] | 0.0001 |
| vmaf_p5 | -0.9552 | [-1.3586, -0.59393] | 0.0001 |
| worst_segment_bitrate_kbps | -4.3391 | [-6.6648, -2.383] | 0.0001 |
| worst_switch_step_rungs | -0.018849 | [-0.034723, -0.0039216] | 0.9942 |
| redownload_bytes | 9789 | [1844.2, 20117] | 0.0036 |
| total_bytes | -76094 | [-1.3962e+05, -20761] | 0.9969 |
| ssim_db_mean | -0.018964 | [-0.026447, -0.012248] | 0.0001 |
| ssim_db_abs_change | 0.0024234 | [0.00073085, 0.0041887] | 0.0019 |
| puffer_objective | -0.025625 | [-0.049656, -0.0059945] | 0.0041 |
| ssim_db_switch_part | -0.0011275 | [-0.0025198, 0.00020845] | 0.9482 |

### normal (n=992, recordings=987)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | -3.7906 | [-7.7023, -0.67563] | 0.0078 |
| rebuffer_ratio | 0 | [0, 0] | 1.0000 |
| vmaf_mean | -0.043186 | [-0.08639, -0.0086834] | 0.0078 |
| p1203_o46 | -0.0028094 | [-0.0056277, -0.00056313] | 0.0078 |
| stall_count | 0 | [0, 0] | 1.0000 |
| stall_duration_s | 0 | [0, 0] | 1.0000 |
| startup_time_s | 0.00079166 | [3.2129e-05, 0.0019206] | 0.0078 |
| delivered_bitrate_kbps | -3.7541 | [-7.6617, -0.65161] | 0.0078 |
| switch_count | 0.0010081 | [-0.0020202, 0.0040487] | 0.3942 |
| switch_magnitude_rungs | 0.0050403 | [-0.0050251, 0.015136] | 0.1749 |
| switch_magnitude_kbps | -3.3317 | [-15.908, 4.1364] | 0.6359 |
| yin_qoe_vmaf | -0.050992 | [-0.10197, -0.010261] | 0.0078 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | -0.26172 | [-0.52398, -0.055339] | 0.0078 |
| vmaf_p5 | -0.35718 | [-0.7147, -0.07276] | 0.0078 |
| worst_segment_bitrate_kbps | -2.3831 | [-4.7661, -0.51701] | 0.0078 |
| worst_switch_step_rungs | 0.0070565 | [0.001007, 0.015121] | 0.0191 |
| redownload_bytes | 12665 | [2856.3, 26136] | 0.0078 |
| total_bytes | -33075 | [-72945, -4540.2] | 1.0000 |
| ssim_db_mean | -0.0054122 | [-0.010824, -0.0010441] | 0.0078 |
| ssim_db_abs_change | 0.00017517 | [-2.628e-05, 0.00053686] | 0.1240 |
| puffer_objective | -0.0055839 | [-0.011188, -0.001045] | 0.0078 |
| ssim_db_switch_part | 0.00017479 | [2.6469e-05, 0.00037273] | 0.0078 |
