# R19 simulator development check: r19f vs R15 (do-no-harm: vmaf margin 0.5; old strict result alongside)

Development data only (the R18 draw windows); a pass is not evidence (DECISIONS 2026-11-08).

**FAIL** per the DECISIONS criterion: gate_holds=False, min primary z=7.086 (bar 4.0), 2 secondary violation(s) of 80, harmed vs R15 (vmaf margin 0.5) on 0 of 10 primary cells; the old strict rule: 0 of 10 (FAIL).

| criterion | value | ok |
|---|---|---|
| gate_holds | False | False |
| all 10 primary z >= 4.0 | min 7.086 | True |
| no primary cell significantly worse than R15 beyond its margin (vmaf 0.5; Holm 10, one-sided 0.05) | 0 cells | True |

## Primary z

| cell | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 27.51 |
| dashjs_throughput:rebuffer_ratio | 7.09 |
| dashjs_throughput:vmaf_mean | 33.48 |
| dashjs_bola:yin_qoe_bitrate | 29.55 |
| dashjs_bola:vmaf_mean | 40.96 |
| robustmpc:yin_qoe_bitrate | 54.79 |
| robustmpc:rebuffer_ratio | 32.44 |
| robustmpc:vmaf_mean | 34.65 |
| fugu:yin_qoe_bitrate | 12.73 |
| fugu:rebuffer_ratio | 38.54 |

## analysis14 80-cell cross-check violations

- pooled startup_time_s vs dashjs_throughput: ML advantage -0.04003, p_holm 8.85e-05
- pooled startup_time_s vs dashjs_bola: ML advantage -0.04003, p_holm 8.85e-05

## R19 target (DECISIONS 'R19 goal widened'; stricter than the minimum criterion)

**NOT MET**: (a) no 76-cell informational loss: False; (b) no comparator better on the excluded cells: True; (c) 80-cell cross-check clean: False.

Informational losses (ML advantage, 95% CI):

- delivered_bitrate_kbps vs fugu: -54.811 [-68.297, -41.04]
- vmaf_p5 vs fugu: -0.37106 [-0.5618, -0.17786]
- total_bytes vs dashjs_bola: -2.9794e+05 [-5.0507e+05, -99692]
- ssim_db_abs_change vs fugu: -0.016812 [-0.021881, -0.01163]

Excluded cells: dashjs_bola:rebuffer_ratio: advantage 0.00047613, z 2.28; fugu:vmaf_mean: advantage 0.38939, z 10.15

## Paired variant - R15 on the 10 primary cells (difference of ML advantages; positive = variant better)

| comparator | metric | diff | 95% CI | margin | p(worse beyond margin) | Holm p | harmed (new rule) | strict Holm p | strict | p non-inferior (vmaf; Holm 3) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 4.582 | [3.8298, 5.3549] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | rebuffer_ratio | -8.7257e-06 | [-2.2366e-05, 0] | 0.0 | 0.1308 | 1.0000 | False | 1.0000 | False |  |
| dashjs_throughput | vmaf_mean | 0.0099991 | [0.008225, 0.011803] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| dashjs_bola | yin_qoe_bitrate | 4.582 | [3.8298, 5.3549] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| dashjs_bola | vmaf_mean | 0.0099991 | [0.008225, 0.011803] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| robustmpc | yin_qoe_bitrate | 4.582 | [3.8298, 5.3549] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | rebuffer_ratio | -8.7257e-06 | [-2.2366e-05, 0] | 0.0 | 0.1308 | 1.0000 | False | 1.0000 | False |  |
| robustmpc | vmaf_mean | 0.0099991 | [0.008225, 0.011803] | 0.5 | 1.0000 | 1.0000 | False | 1.0000 | False | 0.0001 (0.0003) |
| fugu | yin_qoe_bitrate | 4.582 | [3.8298, 5.3549] | 0.0 | 1.0000 | 1.0000 | False | 1.0000 | False |  |
| fugu | rebuffer_ratio | -8.7257e-06 | [-2.2366e-05, 0] | 0.0 | 0.1308 | 1.0000 | False | 1.0000 | False |  |

## Windows

```
{
 "windows": 4000,
 "changed_vs_R15": 189,
 "changed_slow": 13,
 "segment0_abandoned_variant": 0,
 "segment0_abandoned_dashjs_throughput": 111,
 "variant_abandons_not_dashjs": [],
 "dashjs_abandons_not_variant": [
  66,
  111,
  123,
  125,
  164,
  187,
  191,
  237,
  256,
  273,
  274,
  292,
  338,
  352,
  370,
  424,
  469,
  495,
  519,
  577
 ],
 "changed_without_seg0_abandon": 189,
 "changed_ids_head": [
  1,
  23,
  71,
  102,
  106,
  119,
  169,
  183,
  196,
  198
 ]
}
```

## startup_time_s: ML advantage over dash.js arms (positive = ML starts faster)

| stratum | arm | vs Thr (s) | 95% CI | vs BOLA (s) | 95% CI |
|---|---|---|---|---|---|
| pooled | variant | -0.0400 | [-0.0579, -0.0249] | -0.0400 | [-0.0579, -0.0249] |
| pooled | R15 | -0.0400 | [-0.0579, -0.0249] | -0.0400 | [-0.0579, -0.0249] |
| slow | variant | -0.0805 | [-0.1160, -0.0504] | -0.0805 | [-0.1160, -0.0504] |
| slow | R15 | -0.0805 | [-0.1160, -0.0504] | -0.0805 | [-0.1160, -0.0504] |
| normal | variant | 0.0004 | [0.0000, 0.0010] | 0.0004 | [0.0000, 0.0010] |
| normal | R15 | 0.0004 | [0.0000, 0.0010] | 0.0004 | [0.0000, 0.0010] |

Mean startup (s): {"pooled": {"variant": 0.6460436367499999, "R15": 0.6460436367499999, "dashjs_throughput": 0.60601066075, "dashjs_bola": 0.60601066075}, "slow": {"variant": 1.151209446, "R15": 1.151209446, "dashjs_throughput": 1.0707495829999998, "dashjs_bola": 1.0707495829999998}, "normal": {"variant": 0.1408778275, "R15": 0.1408778275, "dashjs_throughput": 0.1412717385, "dashjs_bola": 0.1412717385}}

## Paired variant - R15, every metric (mean variant - R15; p = one-sided that the variant is worse)

### pooled (n=4000, recordings=3625)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 4.582 | [3.8298, 5.3549] | 1.0000 |
| rebuffer_ratio | 8.7257e-06 | [0, 2.2366e-05] | 0.1308 |
| vmaf_mean | 0.0099991 | [0.008225, 0.011803] | 1.0000 |
| p1203_o46 | 0.00087575 | [0.00064029, 0.0010884] | 1.0000 |
| stall_count | 0.0005 | [0, 0.0012557] | 0.1308 |
| stall_duration_s | 0.0010618 | [0, 0.0027161] | 0.1308 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 4.4914 | [3.7583, 5.231] | 1.0000 |
| switch_count | -0.03 | [-0.03575, -0.024299] | 1.0000 |
| switch_magnitude_rungs | -0.00025 | [-0.002008, 0.0015023] | 0.6627 |
| switch_magnitude_kbps | -0.25 | [-2.008, 1.5023] | 0.6627 |
| yin_qoe_vmaf | 0.01037 | [0.006547, 0.013534] | 1.0000 |
| worst_stall_s | 0.00048965 | [0, 0.0014797] | 0.3713 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.028929 | [0.023285, 0.034836] | 1.0000 |
| worst_segment_bitrate_kbps | 0.050266 | [0, 0.15213] | 1.0000 |
| worst_switch_step_rungs | 0.0305 | [0.025224, 0.035962] | 0.0001 |
| redownload_bytes | -21398 | [-25318, -17548] | 1.0000 |
| total_bytes | 31956 | [26235, 37953] | 0.0001 |
| ssim_db_mean | 0.0052646 | [0.0043832, 0.0061552] | 1.0000 |
| ssim_db_abs_change | -0.00046241 | [-0.00057622, -0.00034539] | 1.0000 |
| puffer_objective | 0.0052931 | [0.0041615, 0.0063632] | 1.0000 |
| ssim_db_switch_part | 5.2549e-05 | [-1.2896e-05, 0.00011854] | 0.0585 |

### slow (n=2000, recordings=1693)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 0.67115 | [0.17681, 1.2393] | 0.9967 |
| rebuffer_ratio | 7.8465e-06 | [0, 2.3886e-05] | 0.3722 |
| vmaf_mean | 0.002117 | [0.00086303, 0.0036487] | 1.0000 |
| p1203_o46 | 6.1018e-05 | [-0.00017271, 0.00025155] | 0.7329 |
| stall_count | 0.0005 | [0, 0.0015221] | 0.3722 |
| stall_duration_s | 0.0011442 | [0, 0.0034832] | 0.3722 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 0.74132 | [0.31179, 1.2616] | 1.0000 |
| switch_count | -0.0025 | [-0.0070035, 0.0020294] | 0.8898 |
| switch_magnitude_rungs | 0.0015 | [0, 0.00401] | 0.1341 |
| switch_magnitude_kbps | 1.5 | [0, 4.01] | 0.1341 |
| yin_qoe_vmaf | 0.00023504 | [-0.0050421, 0.0037268] | 0.5857 |
| worst_stall_s | 0 | [0, 0] | 1.0000 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.004853 | [0.0014232, 0.0095974] | 1.0000 |
| worst_segment_bitrate_kbps | 0.10053 | [0, 0.30603] | 1.0000 |
| worst_switch_step_rungs | 0.004 | [0.001497, 0.0070175] | 0.0003 |
| redownload_bytes | -3694.8 | [-6233.9, -1620.3] | 1.0000 |
| total_bytes | 3977 | [652.19, 7989.2] | 0.0082 |
| ssim_db_mean | 0.00090436 | [0.00038955, 0.0015231] | 1.0000 |
| ssim_db_abs_change | -5.7224e-05 | [-0.00011279, -8.785e-06] | 0.9891 |
| puffer_objective | 0.00050275 | [-0.00070989, 0.0014682] | 0.8237 |
| ssim_db_switch_part | 4.8526e-05 | [5.9792e-06, 0.00010353] | 0.0099 |

### normal (n=2000, recordings=1953)

| metric | mean diff | 95% CI | p(worse) |
|---|---|---|---|
| yin_qoe_bitrate | 8.4928 | [7.1252, 9.9237] | 1.0000 |
| rebuffer_ratio | 9.6049e-06 | [0, 2.8959e-05] | 0.3736 |
| vmaf_mean | 0.017881 | [0.014713, 0.021289] | 1.0000 |
| p1203_o46 | 0.0016905 | [0.0012861, 0.0020679] | 1.0000 |
| stall_count | 0.0005 | [0, 0.0015075] | 0.3736 |
| stall_duration_s | 0.0009793 | [0, 0.0029527] | 0.3736 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 8.2415 | [6.8998, 9.6382] | 1.0000 |
| switch_count | -0.0575 | [-0.068261, -0.047024] | 1.0000 |
| switch_magnitude_rungs | -0.002 | [-0.0050125, 0] | 1.0000 |
| switch_magnitude_kbps | -2 | [-5.0125, 0] | 1.0000 |
| yin_qoe_vmaf | 0.020506 | [0.015173, 0.025512] | 1.0000 |
| worst_stall_s | 0.0009793 | [0, 0.0029527] | 0.3736 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.053004 | [0.042448, 0.064141] | 1.0000 |
| worst_segment_bitrate_kbps | 0 | [0, 0] | 1.0000 |
| worst_switch_step_rungs | 0.057 | [0.04693, 0.067568] | 0.0001 |
| redownload_bytes | -39101 | [-46632, -31844] | 1.0000 |
| total_bytes | 59935 | [49078, 71037] | 0.0001 |
| ssim_db_mean | 0.0096249 | [0.0080048, 0.011312] | 1.0000 |
| ssim_db_abs_change | -0.00086759 | [-0.0010914, -0.00064611] | 1.0000 |
| puffer_objective | 0.010083 | [0.0082088, 0.01203] | 1.0000 |
| ssim_db_switch_part | 5.6573e-05 | [-6.3703e-05, 0.00017358] | 0.1717 |
