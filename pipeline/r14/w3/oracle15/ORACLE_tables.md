### Oracle A (forecast oracle), all SEL windows (1200 windows: 600 slow + 600 normal)

| arm | slow VMAF | slow rebuffer | normal VMAF | normal rebuffer | pooled Yin (bitrate) | pooled Yin (VMAF) | gate: VMAF-slow / rebuf-slow / VMAF-normal / Yin (distance, + = pass) |
|---|---|---|---|---|---|---|---|
| dashjs_throughput (raw) | 84.52 | 0.0125 | 96.74 | 0.00026 | 3181.0 | 84.84 |  |
| dashjs_throughput (browser-cal) | 84.52 | 0.0137 | 96.74 | 0.00026 | 3176.7 | 84.70 |  |
| dashjs_bola (raw) | 74.71 | 0.0063 | 95.90 | 0.00012 | 2608.9 | 78.86 |  |
| dashjs_bola (browser-cal) | 74.71 | 0.0113 | 95.90 | 0.00012 | 2590.2 | 78.23 |  |
| released_robustmpc (raw) | 84.77 | 0.0479 | 95.79 | 0.00083 | 2973.7 | 80.45 |  |
| released_robustmpc (browser-cal) | 84.77 | 0.0419 | 95.79 | 0.00083 | 2994.1 | 81.13 |  |
| released_fugu (raw) | 88.79 | 0.0857 | 96.25 | 0.00136 | 3109.4 | 77.63 |  |
| released_fugu (browser-cal) | 88.79 | 0.0833 | 96.25 | 0.00136 | 3118.3 | 77.93 |  |
| ref f1_c1_Fnone_sw0.75 | 86.10 | 0.0059 | 97.08 | 0.00011 | 3264.6 | 87.28 | -3.189 X / +0.003 / +0.343 / +87.9 |
| ref f1_c1_Fnone_sw0.75_fs0.5 | 86.46 | 0.0100 | 97.07 | 0.00012 | 3348.5 | 86.78 | -2.831 X / -0.001 X / +0.327 / +171.8 |
| ref c0.4_gnone_q0 | 86.50 | 0.0092 | 97.02 | 0.00022 | 3344.5 | 86.85 | -2.789 X / +0.000 / +0.283 / +167.8 |
| ref c0.5_gnone_q0_vu1_nr04_ct | 86.83 | 0.0090 | 97.08 | 0.00004 | 3231.1 | 87.12 | -2.457 X / +0.000 / +0.343 / +54.4 |
| oA_sw24_vu0 | incomplete (132/1200) |||||||
| oA_sw48_vu0 | incomplete (132/1200) |||||||
| oA_sw96_vu0 | incomplete (131/1200) |||||||
| oA_sw192_vu0 | incomplete (130/1200) |||||||
| oA_sw384_vu0 | incomplete (130/1200) |||||||
| oA_sw24_vu1 | incomplete (130/1200) |||||||
| oA_sw48_vu1 | incomplete (130/1200) |||||||
| oA_sw96_vu1 | incomplete (129/1200) |||||||
| oA_sw192_vu1 | incomplete (129/1200) |||||||
| oA_sw384_vu1 | incomplete (129/1200) |||||||

### Oracle B (H6b1), subset 150 slow + 150 normal (seed 15100) (300 windows: 150 slow + 150 normal)

| arm | slow VMAF | slow rebuffer | normal VMAF | normal rebuffer | pooled Yin (bitrate) | pooled Yin (VMAF) | gate: VMAF-slow / rebuf-slow / VMAF-normal / Yin (distance, + = pass) |
|---|---|---|---|---|---|---|---|
| dashjs_throughput (raw) | 83.39 | 0.0135 | 96.79 | 0.00011 | 3134.7 | 84.16 |  |
| dashjs_throughput (browser-cal) | 83.39 | 0.0149 | 96.79 | 0.00011 | 3129.9 | 83.99 |  |
| dashjs_bola (raw) | 74.45 | 0.0072 | 96.10 | 0.00004 | 2608.3 | 78.85 |  |
| dashjs_bola (browser-cal) | 74.45 | 0.0129 | 96.10 | 0.00004 | 2585.6 | 78.10 |  |
| released_robustmpc (raw) | 83.58 | 0.0471 | 95.75 | 0.00101 | 2924.6 | 79.86 |  |
| released_robustmpc (browser-cal) | 83.58 | 0.0412 | 95.75 | 0.00101 | 2944.5 | 80.53 |  |
| released_fugu (raw) | 87.61 | 0.0857 | 96.24 | 0.00192 | 3064.0 | 77.65 |  |
| released_fugu (browser-cal) | 87.61 | 0.0833 | 96.24 | 0.00192 | 3072.2 | 77.92 |  |
| ref f1_c1_Fnone_sw0.75 | 84.88 | 0.0086 | 96.92 | 0.00004 | 3181.9 | 86.10 | -3.228 X / +0.002 / +0.129 / +52.0 |
| ref f1_c1_Fnone_sw0.75_fs0.5 | 85.27 | 0.0102 | 96.94 | 0.00008 | 3277.8 | 85.98 | -2.846 X / +0.001 / +0.145 / +148.0 |
| ref c0.4_gnone_q0 | 85.16 | 0.0103 | 96.89 | 0.00030 | 3274.4 | 85.83 | -2.949 X / +0.001 / +0.092 / +144.6 |
| ref c0.5_gnone_q0_vu1_nr04_ct | 85.53 | 0.0119 | 96.98 | 0.00004 | 3155.1 | 85.90 | -2.581 X / -0.001 X / +0.187 / +25.2 |
| oB_H6b1_lam5 | incomplete (73/300) |||||||
| oB_H6b1_lam10 | incomplete (73/300) |||||||
| oB_H6b1_lam20 | incomplete (73/300) |||||||
| oB_H6b1_lam40 | incomplete (73/300) |||||||
| oB_H6b1_lam80 | incomplete (72/300) |||||||
| oB_H6b1_lam160 | incomplete (72/300) |||||||

### Oracle A on the B subset (for comparison) (300 windows: 150 slow + 150 normal)

| arm | slow VMAF | slow rebuffer | normal VMAF | normal rebuffer | pooled Yin (bitrate) | pooled Yin (VMAF) | gate: VMAF-slow / rebuf-slow / VMAF-normal / Yin (distance, + = pass) |
|---|---|---|---|---|---|---|---|
| dashjs_throughput (raw) | 83.39 | 0.0135 | 96.79 | 0.00011 | 3134.7 | 84.16 |  |
| dashjs_throughput (browser-cal) | 83.39 | 0.0149 | 96.79 | 0.00011 | 3129.9 | 83.99 |  |
| dashjs_bola (raw) | 74.45 | 0.0072 | 96.10 | 0.00004 | 2608.3 | 78.85 |  |
| dashjs_bola (browser-cal) | 74.45 | 0.0129 | 96.10 | 0.00004 | 2585.6 | 78.10 |  |
| released_robustmpc (raw) | 83.58 | 0.0471 | 95.75 | 0.00101 | 2924.6 | 79.86 |  |
| released_robustmpc (browser-cal) | 83.58 | 0.0412 | 95.75 | 0.00101 | 2944.5 | 80.53 |  |
| released_fugu (raw) | 87.61 | 0.0857 | 96.24 | 0.00192 | 3064.0 | 77.65 |  |
| released_fugu (browser-cal) | 87.61 | 0.0833 | 96.24 | 0.00192 | 3072.2 | 77.92 |  |
| ref f1_c1_Fnone_sw0.75 | 84.88 | 0.0086 | 96.92 | 0.00004 | 3181.9 | 86.10 | -3.228 X / +0.002 / +0.129 / +52.0 |
| ref f1_c1_Fnone_sw0.75_fs0.5 | 85.27 | 0.0102 | 96.94 | 0.00008 | 3277.8 | 85.98 | -2.846 X / +0.001 / +0.145 / +148.0 |
| ref c0.4_gnone_q0 | 85.16 | 0.0103 | 96.89 | 0.00030 | 3274.4 | 85.83 | -2.949 X / +0.001 / +0.092 / +144.6 |
| ref c0.5_gnone_q0_vu1_nr04_ct | 85.53 | 0.0119 | 96.98 | 0.00004 | 3155.1 | 85.90 | -2.581 X / -0.001 X / +0.187 / +25.2 |
| oA_sw192_vu0 | incomplete (33/300) |||||||
| oA_sw192_vu1 | incomplete (33/300) |||||||
| oA_sw24_vu0 | incomplete (33/300) |||||||
| oA_sw24_vu1 | incomplete (33/300) |||||||
| oA_sw384_vu0 | incomplete (33/300) |||||||
| oA_sw384_vu1 | incomplete (33/300) |||||||
| oA_sw48_vu0 | incomplete (33/300) |||||||
| oA_sw48_vu1 | incomplete (33/300) |||||||
| oA_sw96_vu0 | incomplete (33/300) |||||||
| oA_sw96_vu1 | incomplete (33/300) |||||||
