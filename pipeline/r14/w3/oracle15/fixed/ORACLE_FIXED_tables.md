### Oracle B, fixed rules, segment 0 = rung 2 (rule-consistent; PRIMARY)

| lambda | search | slow VMAF | slow rebuffer | normal VMAF | normal rebuffer | pooled Yin | d(slow VMAF) | d(slow rebuf) | d(normal VMAF) | d(Yin) | vs MPC slow VMAF | vs MPC pooled VMAF | vs Fugu Yin raw / cal | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 160 | H6b1 | 88.71 | 0.0051 | 97.32 | 0.00000 | 4111 | -0.81 X | +0.0058 | +0.06 | +437 | +3.17 | +1.69 | +851 / +832 | 1 fail |
| 40 | H6b1 | 89.26 | 0.0082 | 97.33 | 0.00005 | 4126 | -0.27 X | +0.0027 | +0.08 | +452 | +3.72 | +1.97 | +866 / +847 | 1 fail |
| 80 | H6b1 | 88.96 | 0.0056 | 97.33 | 0.00000 | 4125 | -0.56 X | +0.0053 | +0.07 | +452 | +3.42 | +1.82 | +865 / +847 | 1 fail |
| 160 | H6b4 | 89.52 | 0.0048 | 97.33 | 0.00000 | 4218 | +0.00 | +0.0061 | +0.08 | +544 | +3.99 | +2.11 | +957 / +939 | FEASIBLE |
| 40 | H6b4 | 89.83 | 0.0075 | 97.34 | 0.00002 | 4225 | +0.31 | +0.0035 | +0.08 | +551 | +4.29 | +2.26 | +965 / +947 | FEASIBLE |
| 80 | H6b4 | 89.63 | 0.0053 | 97.33 | 0.00001 | 4220 | +0.10 | +0.0056 | +0.08 | +547 | +4.09 | +2.16 | +960 / +942 | FEASIBLE |

### Oracle B, fixed rules, segment 0 chosen by the oracle (as the original oracle B)

| lambda | search | slow VMAF | slow rebuffer | normal VMAF | normal rebuffer | pooled Yin | d(slow VMAF) | d(slow rebuf) | d(normal VMAF) | d(Yin) | vs MPC slow VMAF | vs MPC pooled VMAF | vs Fugu Yin raw / cal | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 160 | H6b1 | 88.66 | 0.0049 | 97.73 | 0.00000 | 4186 | -0.87 X | +0.0060 | +0.48 | +513 | +3.12 | +1.87 | +926 / +908 | 1 fail |
| 40 | H6b1 | 89.45 | 0.0077 | 97.91 | 0.00003 | 4226 | -0.07 X | +0.0032 | +0.65 | +552 | +3.91 | +2.36 | +966 / +947 | 1 fail |
| 80 | H6b1 | 88.89 | 0.0055 | 97.84 | 0.00000 | 4199 | -0.63 X | +0.0054 | +0.59 | +525 | +3.35 | +2.04 | +938 / +920 | 1 fail |
| 160 | H6b4 | 89.36 | 0.0047 | 97.74 | 0.00000 | 4275 | -0.17 X | +0.0062 | +0.48 | +601 | +3.82 | +2.22 | +1015 / +997 | 1 fail |
| 40 | H6b4 | 90.02 | 0.0074 | 97.92 | 0.00002 | 4317 | +0.49 | +0.0035 | +0.66 | +643 | +4.48 | +2.64 | +1057 / +1039 | FEASIBLE |
| 80 | H6b4 | 89.62 | 0.0052 | 97.85 | 0.00001 | 4300 | +0.10 | +0.0057 | +0.59 | +626 | +4.08 | +2.41 | +1040 / +1022 | FEASIBLE |

### Comparators on the same 300 windows (start rung 2, on-screen time-weighted, main@53b0c107)

| arm | slow VMAF | slow rebuffer | normal VMAF | normal rebuffer | slow Yin | normal Yin | pooled Yin | pooled VMAF |
|---|---|---|---|---|---|---|---|---|
| dashjs_throughput (raw) | 84.05 | 0.0135 | 96.82 | 0.00011 | 1787 | 5570 | 3679 | 90.43 |
| dashjs_throughput (browser-cal) | 84.05 | 0.0149 | 96.82 | 0.00011 | 1777 | 5570 | 3674 | 90.43 |
| dashjs_bola (raw) | 75.02 | 0.0072 | 96.12 | 0.00004 | 774 | 5285 | 3030 | 85.57 |
| dashjs_bola (browser-cal) | 75.02 | 0.0129 | 96.12 | 0.00004 | 729 | 5285 | 3007 | 85.57 |
| released_robustmpc (raw) | 85.54 | 0.0479 | 97.11 | 0.00118 | 1627 | 5411 | 3519 | 91.32 |
| released_robustmpc (browser-cal) | 85.54 | 0.0419 | 97.11 | 0.00118 | 1667 | 5411 | 3539 | 91.32 |
| released_fugu (raw) | 89.02 | 0.0902 | 97.25 | 0.00202 | 987 | 5534 | 3260 | 93.14 |
| released_fugu (browser-cal) | 89.02 | 0.0877 | 97.25 | 0.00202 | 1023 | 5534 | 3279 | 93.14 |
| ML anchor srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2 | 86.16 | 0.0094 | 97.10 | 0.00009 | 2006 | 5588 | 3797 | 91.63 |

Targets: slow VMAF >= 89.52 (Fugu raw + 0.5); slow rebuffer <= 0.0109 (BOLA calibrated - 0.002); normal VMAF >= 97.25 (released_fugu); pooled Yin > 3674 (dashjs_throughput, calibrated). RobustMPC slow / pooled VMAF 85.54 / 91.32; Fugu pooled Yin raw / cal 3260 / 3279.

### Sensitivity: strict in-time scoring (comparators and oracle), slow VMAF / pooled Yin

| cell | slow VMAF on-screen | slow VMAF strict | pooled Yin on-screen | pooled Yin strict |
|---|---|---|---|---|
| oBf_H6b1_f2_lam160 | 88.71 | 88.59 | 4111 | 4101 |
| oBf_H6b1_f2_lam40 | 89.26 | 89.18 | 4126 | 4116 |
| oBf_H6b1_f2_lam80 | 88.96 | 88.85 | 4125 | 4114 |
| oBf_H6b1_free_lam160 | 88.66 | 88.55 | 4186 | 4176 |
| oBf_H6b1_free_lam40 | 89.45 | 89.38 | 4226 | 4216 |
| oBf_H6b1_free_lam80 | 88.89 | 88.78 | 4199 | 4189 |
| oBf_H6b4_f2_lam160 | 89.52 | 89.46 | 4218 | 4214 |
| oBf_H6b4_f2_lam40 | 89.83 | 89.80 | 4225 | 4222 |
| oBf_H6b4_f2_lam80 | 89.63 | 89.58 | 4220 | 4217 |
| oBf_H6b4_free_lam160 | 89.36 | 89.32 | 4275 | 4273 |
| oBf_H6b4_free_lam40 | 90.02 | 89.99 | 4317 | 4314 |
| oBf_H6b4_free_lam80 | 89.62 | 89.59 | 4300 | 4296 |
| Fugu raw | 89.02 | 88.62 | 3260 | 3198 |
