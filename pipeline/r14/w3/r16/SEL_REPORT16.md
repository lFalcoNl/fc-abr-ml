# R16 SEL re-rank — DESCRIPTIVE ONLY (sim untrusted for stall ranking; DECISIONS ff363cb6). SEL 1200 imod K76, B 10000

Under 'final', ML margins on the RobustMPC/Fugu rebuffer tests and the Yin tests are likely OVERSTATED (the final profile over-stalls the comparators on normal windows, R16-V). Thr-rebuffer z is shown but is not a ranking criterion here.

## profile: final

| cell | dVMAF vs R15 | dYin vs R15 | dRebuf vs R15 | other 9 all Holm-rejected | secondary_ok | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c01_R15_n3cb3 | +0.000 | +0.0000 | +0.00000 | True | True | 18.75 | 9.40 | 18.87 | 20.22 | 24.41 | 34.57 | 22.47 | 21.05 | 4.87 | 21.35 |
| c02_n8_k9.7 | +0.114 | +74.9315 | +0.00015 | True | False | 21.82 | 9.22 | 19.69 | 22.70 | 25.05 | 37.70 | 22.48 | 22.45 | 5.48 | 21.32 |
| c03_n8_k4.85 | +0.340 | +129.2745 | +0.00057 | True | False | 24.26 | 8.67 | 21.03 | 24.59 | 25.93 | 40.31 | 22.30 | 24.73 | 5.92 | 21.23 |
| c04_n3cb_k5.59_rdk0.000529 | +0.126 | +108.9584 | +0.00071 | True | False | 19.81 | 8.31 | 19.41 | 20.68 | 24.61 | 32.22 | 22.55 | 21.80 | 5.73 | 21.26 |
| c05_n3cb_k5.59_rdk0.00106 | +0.308 | +186.0068 | +0.00087 | True | False | 24.22 | 7.73 | 20.73 | 24.55 | 25.72 | 38.31 | 22.51 | 24.12 | 6.36 | 21.19 |
| c06_n3c_k5.59 | -0.002 | +77.1383 | +0.00088 | True | False | 18.69 | 6.56 | 18.61 | 19.83 | 24.06 | 31.79 | 21.57 | 20.61 | 5.48 | 21.14 |
| c07_base_j2 | -0.446 | -88.3217 | +0.00132 | True | True | 16.28 | 5.13 | 17.91 | 18.53 | 23.89 | 33.12 | 20.46 | 20.16 | 4.17 | 20.39 |
| c08_R14pick_f100 | -0.408 | -79.0132 | +0.00124 | True | True | 16.70 | 4.81 | 18.02 | 18.67 | 24.01 | 34.26 | 20.42 | 19.95 | 4.25 | 20.56 |
| c09_R15_bm0.3 | -0.059 | -10.9920 | +0.00008 | True | True | 18.44 | 9.81 | 18.70 | 20.07 | 24.33 | 35.43 | 22.89 | 20.86 | 4.78 | 21.33 |
| c10_R15_bm0.6 | -0.107 | -20.9217 | +0.00025 | True | True | 18.37 | 9.31 | 18.65 | 20.03 | 24.31 | 35.46 | 22.65 | 20.79 | 4.70 | 21.28 |
| c11_bro0.0188 | -0.013 | -7.7488 | +0.00004 | True | True | 18.48 | 9.63 | 18.79 | 19.95 | 24.33 | 34.48 | 22.61 | 20.89 | 4.81 | 21.43 |
| c12_bro0.0188_lrs0.96 | -0.106 | -39.9919 | -0.00025 | True | True | 17.36 | 10.36 | 18.40 | 19.20 | 24.09 | 33.89 | 22.88 | 20.34 | 4.55 | 21.42 |

## profile: none

| cell | dVMAF vs R15 | dYin vs R15 | dRebuf vs R15 | other 9 all Holm-rejected | secondary_ok | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c01_R15_n3cb3 | +0.000 | +0.0000 | +0.00000 | True | True | 17.87 | 7.41 | 18.59 | 19.01 | 23.86 | 34.13 | 20.25 | 20.19 | 4.35 | 21.27 |
| c02_n8_k9.7 | +0.113 | +76.6834 | +0.00008 | True | False | 20.96 | 7.23 | 19.35 | 21.50 | 24.45 | 37.38 | 20.26 | 21.44 | 4.94 | 21.25 |
| c03_n8_k4.85 | +0.341 | +137.2984 | +0.00065 | True | False | 23.19 | 5.98 | 20.64 | 23.31 | 25.39 | 39.85 | 19.69 | 23.57 | 5.41 | 21.17 |
| c04_n3cb_k5.59_rdk0.000529 | +0.125 | +118.5905 | +0.00065 | True | False | 19.36 | 5.36 | 19.14 | 19.91 | 24.14 | 32.55 | 20.10 | 21.17 | 5.25 | 21.31 |
| c05_n3cb_k5.59_rdk0.00106 | +0.304 | +192.4563 | +0.00089 | True | False | 23.50 | 5.17 | 20.47 | 23.44 | 25.24 | 38.16 | 19.90 | 23.38 | 5.82 | 21.18 |
| c06_n3c_k5.59 | +0.043 | +94.7551 | +0.00104 | True | False | 18.51 | 3.66 | 18.67 | 19.32 | 23.81 | 31.89 | 18.55 | 20.44 | 5.07 | 21.10 |
| c07_base_j2 | -0.457 | -79.4656 | +0.00110 | True | True | 15.20 | 4.00 | 17.54 | 17.43 | 23.25 | 32.49 | 18.68 | 18.43 | 3.76 | 20.51 |
| c08_R14pick_f100 | -0.450 | -85.7667 | +0.00134 | True | True | 14.90 | 3.39 | 17.53 | 17.14 | 23.31 | 32.44 | 18.58 | 18.62 | 3.71 | 20.63 |
| c09_R15_bm0.3 | -0.076 | -8.2002 | -0.00002 | True | True | 17.59 | 7.81 | 18.34 | 18.79 | 23.73 | 34.57 | 20.53 | 19.90 | 4.29 | 21.27 |
| c10_R15_bm0.6 | -0.112 | -14.5246 | +0.00011 | True | True | 17.47 | 7.52 | 18.29 | 18.85 | 23.74 | 35.16 | 20.48 | 19.90 | 4.25 | 21.16 |
| c11_bro0.0188 | -0.022 | -5.9340 | -0.00009 | True | True | 17.39 | 7.79 | 18.47 | 18.65 | 23.78 | 33.91 | 20.29 | 19.98 | 4.31 | 21.32 |
| c12_bro0.0188_lrs0.96 | -0.109 | -40.0209 | -0.00030 | True | True | 16.32 | 8.03 | 18.11 | 17.91 | 23.57 | 33.29 | 20.36 | 19.54 | 4.05 | 21.32 |

## Registered C1 kill check (prereg 11:18:34Z, evaluator = final, members 0+2)

- c09_R15_bm0.3: {'vmaf_part': False, 'other9_part': False, 'killed': False}
- c10_R15_bm0.6: {'vmaf_part': True, 'other9_part': False, 'killed': True}
