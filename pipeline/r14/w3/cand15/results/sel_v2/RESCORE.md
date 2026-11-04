# RESCORE: SEL, start-rung fix + on-screen scoring (metrics: main@53b0c107)

Four parts change between the old SEL scoring (results/sel) and the new one; they are separated by scoring the same sessions in steps:
- old: legacy rows (released arms start at rung 0), strict in-time rule, sim14 pins 52751f7e (Yin q = delivered kbit/s).
- A start0/strict: released arms still start at rung 0 (re-simulated with logging), strict in-time rule (W1's `strict`), main's CURRENT metrics (Yin q = nominal ladder rate).  old -> A = METRIC DEFINITION (main 53b0c107) + W1 strict definition (copy present when the playhead reaches the segment).
- B start2/strict: all arms start at rung 2.  A -> B = START-RUNG effect.
- C start2/onscreen_tw: time-weighted copy on screen (W1's rule).  B -> C = SCORING-RULE effect (same sessions).  D: last-download (sensitivity).
The ML sessions are identical in A, B, C, D (the ML always started at rung 2); only the comparators' sessions change from A to B.  min z = min over the 12 superiority tests (cal = browser-calibrated comparators).

## Per cell: min z raw/cal and VMAF advantage vs Fugu (raw, pooled, points)

| cell | min z old | min z A | min z B | min z C | min z D | VMAF adv vs Fugu old / A / B / C / D | passed C raw/cal (of 12) |
|---|---|---|---|---|---|---|---|
| srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2 | n/a/-4.91 | -4.91/-4.91 | -14.21/-14.21 | -15.27/-15.27 | -16.00/-16.00 | n/a / -0.453 / -1.443 / -1.582 / -1.729 | 9/9 |
| srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv5 | n/a/-5.61 | -5.61/-5.61 | -15.26/-15.26 | -16.52/-16.52 | -17.32/-17.32 | n/a / -0.510 / -1.501 / -1.645 / -1.799 | 9/10 |
| f1_c1_Fnone_sw0.75_fs0.5_vu1_nr04_ct_rqs | -7.77/-7.77 | -7.77/-7.77 | -20.17/-20.17 | -21.23/-21.23 | -21.73/-21.73 | -0.529 / -0.529 / -1.520 / -1.635 / -1.766 | 9/10 |
| c0.4_gnone_q0_vs1_la0.5_nr04_ct_rqs | -6.72/-6.72 | -6.72/-6.72 | -18.74/-18.74 | -19.80/-19.80 | -21.06/-21.06 | -0.479 / -0.479 / -1.470 / -1.572 / -1.694 | 9/9 |
| c0.4_gnone_q0_vs1_la0.5_nr04_ct | -5.89/-5.89 | -5.89/-5.89 | -17.90/-17.90 | -19.37/-19.37 | -20.42/-20.42 | -0.408 / -0.408 / -1.398 / -1.501 / -1.624 | 10/10 |
| c0_gnone_q0 | -16.60/-14.54 | -16.60/-14.54 | -19.91/-19.91 | -20.21/-20.21 | -20.50/-20.50 | -2.720 / -2.720 / -3.711 / -3.448 / -3.148 | 6/7 |
| imit_policy_lam40 | n/a/-18.52 | -18.52/-18.52 | -22.96/-22.96 | -23.28/-23.28 | -24.07/-24.07 | n/a / -4.029 / -5.020 / -4.826 / -4.595 | 5/5 |
| imit_policy_lam80 | n/a/-18.79 | -18.79/-18.79 | -23.18/-23.18 | -23.58/-23.58 | -24.47/-24.47 | n/a / -4.120 / -5.110 / -4.928 / -4.739 | 5/5 |
| c0.4_gnone_q0_vs1_la0.5_nr04_ct_imitprior_lam40_w0.5 | n/a/-7.03 | -7.06/-7.03 | -17.07/-17.07 | -18.22/-18.22 | -19.14/-19.14 | n/a / -0.622 / -1.613 / -1.680 / -1.774 | 8/8 |
| c0.4_gnone_q0_vs1_la0.5_nr04_ct_imitprior_lam40_w1 | n/a/-8.56 | -8.56/-8.56 | -17.16/-17.16 | -18.32/-18.32 | -19.59/-19.59 | n/a / -0.913 / -1.904 / -1.958 / -2.041 | 8/8 |
| c0.4_gnone_q0_vs1_la0.5_nr04_ct_imitprior_lam80_w1 | n/a/-9.73 | -9.73/-9.73 | -17.93/-17.93 | -18.86/-18.86 | -19.69/-19.69 | n/a / -1.045 / -2.035 / -2.092 / -2.182 | 8/8 |
| f1_c1_Fnone_sw0.75_fs0.5_vu1_nr04_ct_imitprior_lam40_w0.5 | n/a/-5.99 | -5.99/-5.99 | -17.18/-17.18 | -18.48/-18.48 | -19.47/-19.47 | n/a / -0.488 / -1.478 / -1.567 / -1.671 | 8/8 |
| f1_c1_Fnone_sw0.75_fs0.5_vu1_nr04_ct_imitprior_lam40_w1 | n/a/-6.54 | -6.54/-6.54 | -17.03/-17.03 | -18.31/-18.31 | -19.38/-19.38 | n/a / -0.544 / -1.534 / -1.621 / -1.719 | 8/8 |
| f1_c1_Fnone_sw0.75_fs0.5_vu1_nr04_ct_imitprior_lam80_w1 | n/a/-7.56 | -7.56/-7.56 | -17.38/-17.38 | -18.58/-18.58 | -19.68/-19.68 | n/a / -0.692 / -1.683 / -1.767 / -1.864 | 8/8 |

## Per arm: pooled means over the 1200 SEL windows (raw, uncalibrated)

Same column code. Yin = Yin bitrate QoE (old: delivered kbit/s as q; A-D: nominal ladder rate as q, so old vs A also contains that definition change).

| arm | VMAF old | A | B | C | D | Yin old | A | B | C | D | slow rebuffer old | A | B | C |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | 90.63 | 90.63 | 90.63 | 90.95 | 91.07 | 3181 | 3706 | 3706 | 3727 | 3744 | 0.0125 | 0.0125 | 0.0125 | 0.0125 |
| dashjs_bola | 85.30 | 85.30 | 85.30 | 85.58 | 85.65 | 2609 | 3036 | 3036 | 3033 | 3035 | 0.0063 | 0.0063 | 0.0063 | 0.0063 |
| released_robustmpc | 90.28 | 90.28 | 91.74 | 91.99 | 92.23 | 2974 | 3460 | 3504 | 3570 | 3638 | 0.0479 | 0.0479 | 0.0492 | 0.0492 |
| released_fugu | 92.52 | 92.52 | 93.51 | 93.69 | 93.88 | 3109 | 3625 | 3525 | 3586 | 3642 | 0.0857 | 0.0857 | 0.0859 | 0.0859 |
| srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2 | n/a | 92.07 | 92.07 | 92.11 | 92.15 | n/a | 3842 | 3842 | 3849 | 3855 | n/a | 0.0086 | 0.0086 | 0.0086 |
| srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv5 | n/a | 92.01 | 92.01 | 92.05 | 92.08 | n/a | 3812 | 3812 | 3820 | 3825 | n/a | 0.0070 | 0.0070 | 0.0070 |
| f1_c1_Fnone_sw0.75_fs0.5_vu1_nr04_ct_rqs | 91.99 | 91.99 | 91.99 | 92.06 | 92.11 | 3248 | 3802 | 3802 | 3808 | 3811 | 0.0083 | 0.0083 | 0.0083 | 0.0083 |
| c0.4_gnone_q0_vs1_la0.5_nr04_ct_rqs | 92.04 | 92.04 | 92.04 | 92.12 | 92.18 | 3247 | 3805 | 3805 | 3813 | 3819 | 0.0099 | 0.0099 | 0.0099 | 0.0099 |
| c0.4_gnone_q0_vs1_la0.5_nr04_ct | 92.11 | 92.11 | 92.11 | 92.19 | 92.25 | 3261 | 3821 | 3821 | 3829 | 3835 | 0.0103 | 0.0103 | 0.0103 | 0.0103 |
| c0_gnone_q0 | 89.80 | 89.80 | 89.80 | 90.25 | 90.73 | 3183 | 3712 | 3712 | 3766 | 3829 | 0.0345 | 0.0345 | 0.0345 | 0.0345 |

## Reading

- The binding test in every cell, old and new, is VMAF vs Fugu (one-sided with the registered margin); the only other negative z is rebuffer ratio vs dash.js BOLA (raw). min z is therefore the VMAF-vs-Fugu z.
- A equals old for VMAF in every cell and arm (same sessions, same strict rule): the logged re-run and W1's strict rule reproduce the old rows. The old -> A change in Yin is the item-6 metric definition only.
- START RUNG (A -> B): Fugu +0.99 VMAF, RobustMPC +1.46 VMAF (their segment 0 moves from rung 0 to rung 2); the ML and dash.js arms are unchanged. The VMAF advantage vs Fugu falls by about 1.0 in every cell.
- SCORING RULE (B -> C): every arm gains VMAF (Fugu +0.18, RobustMPC +0.25, Throughput +0.32, BOLA +0.28, ML +0.04 to +0.08, sw15 +0.45); the ML gains LESS than the comparators, so the advantage vs Fugu falls a further ~0.1. The panel's expectation that last-download favours the ML does not hold in this simulator on SEL (D is above C for every arm and the comparators gain more).
- Calibrated and raw min z are equal when the binding test is VMAF vs Fugu (calibration only scales stall metrics).
- Old raw min z is n/a where only calibrated old scores exist (results/sel has no raw file for those cells).

