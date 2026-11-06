# R18 do-no-harm SIM GATE (DECISIONS 21:47Z / 22:00Z). SEL 1200, members 0+2 (final), B 10000

| cell | profile | dVMAF | dYin | dRebuf pooled | dRebuf slow | min(z - z_R15) | gate_holds |
|---|---|---|---|---|---|---|---|
| r18F1 | final | -0.017 | +0.65 | -0.00011 | -0.00022 | -0.03 | True |
| r18A | final | -0.130 | -92.53 | -0.00014 | -0.00026 | -3.92 | True |
| r18F1 | none | -0.013 | +0.55 | -0.00012 | -0.00023 | -0.04 | True |
| r18A | none | -0.127 | -89.53 | +0.00003 | +0.00007 | -3.70 | True |

## Verdict (final evaluator; registered rule)

- r18F1: {'vmaf_ok': True, 'z_ok': True, 'slow_reb_ok': True, 'PASS': True}
- r18A: {'vmaf_ok': False, 'z_ok': False, 'slow_reb_ok': True, 'PASS': False}

Per-primary z (final): candidate vs R15:
- r18F1: dashjs_throughput:yin_qoe_bitrate 18.81/18.75, dashjs_throughput:rebuffer_ratio 9.84/9.40, dashjs_throughput:vmaf_mean 18.86/18.87, dashjs_bola:yin_qoe_bitrate 20.27/20.22, dashjs_bola:vmaf_mean 24.38/24.41, robustmpc:yin_qoe_bitrate 34.66/34.57, robustmpc:rebuffer_ratio 22.61/22.47, robustmpc:vmaf_mean 21.11/21.05, fugu:yin_qoe_bitrate 4.87/4.87, fugu:rebuffer_ratio 21.34/21.35
- r18A: dashjs_throughput:yin_qoe_bitrate 14.82/18.75, dashjs_throughput:rebuffer_ratio 9.44/9.40, dashjs_throughput:vmaf_mean 18.01/18.87, dashjs_bola:yin_qoe_bitrate 17.08/20.22, dashjs_bola:vmaf_mean 23.80/24.41, robustmpc:yin_qoe_bitrate 31.49/34.57, robustmpc:rebuffer_ratio 22.60/22.47, robustmpc:vmaf_mean 19.56/21.05, fugu:yin_qoe_bitrate 4.12/4.87, fugu:rebuffer_ratio 21.39/21.35
