# Browser-vs-simulator shrinkage from RP13 (DRAFT; T3)

Source: `pipeline/p13_runs/sealed_rp13/rows_final.jsonl` (4900 windows, 3142 recordings), the RP13 look the owner BURNED on 2026-11-03 20:10Z (open development data; RP13's result is not re-analysed or changed, its week can never again be a test week). For each window the ML slot (seed i mod 5) and each of the six R13 comparators have a `real` (browser) and a `sim` (simulator replay of the same window) metric vector.

diff = paired per-window difference, positive = ML better (comparator minus ML for lower-is-better metrics, claim14.HIGHER). **shrink = mean real diff / mean sim diff**; the 95% CI is the percentile CI of that ratio over 10,000 recording-clustered resamples (the clusters of `claim13.tests`, `common.recording_of`). var ratio = variance of the real window diffs / variance of the sim window diffs; SE ratio = clustered SE real / sim (the quantity used by the power table). Ratios with a sim mean near zero are unstable; read the CI.

## Primary metrics (qoe_lin, rebuffer_s)

| comparator | metric | real diff | sim diff | shrink | 95% CI | var ratio | SE ratio | 95% CI |
|---|---|---|---|---|---|---|---|---|
| fugu | qoe_lin | +9.0748 | +8.9949 | 1.009 | [1.01, 1.01] | 0.84 | 0.95 | [0.87, 1.06] |
| fugu | rebuffer_s | +0.4786 | +0.3960 | 1.208 | [0.97, 1.59] | 0.68 | 0.85 | [0.67, 1.34] |
| bba | qoe_lin | +1.3911 | +1.3773 | 1.010 | [0.99, 1.04] | 0.74 | 0.89 | [0.82, 1.02] |
| bba | rebuffer_s | +0.4739 | +0.4704 | 1.007 | [0.86, 1.25] | 0.57 | 0.78 | [0.67, 1.03] |
| mpc | qoe_lin | +0.9528 | +0.3174 | 3.002 | [2.84, 3.18] | 1.44 | 1.26 | [1.16, 1.36] |
| mpc | rebuffer_s | +0.1559 | +0.1456 | 1.070 | [0.93, 1.23] | 0.78 | 0.92 | [0.74, 1.17] |
| robustmpc | qoe_lin | +2.0565 | +0.9220 | 2.230 | [2.15, 2.31] | 0.96 | 0.96 | [0.91, 1.01] |
| robustmpc | rebuffer_s | +0.0153 | +0.0185 | 0.827 | [0.22, 1.62] | 1.23 | 1.22 | [0.88, 1.74] |
| bola | qoe_lin | +1.2752 | +0.8074 | 1.579 | [1.53, 1.62] | 0.94 | 0.92 | [0.88, 0.96] |
| bola | rebuffer_s | +0.0304 | +0.0264 | 1.152 | [0.74, 1.71] | 1.53 | 1.26 | [0.99, 1.86] |
| pensieve_puffer | qoe_lin | +0.5393 | +0.4121 | 1.309 | [1.24, 1.38] | 0.79 | 0.84 | [0.80, 0.89] |
| pensieve_puffer | rebuffer_s | +0.2411 | +0.3029 | 0.796 | [0.68, 0.93] | 0.53 | 0.71 | [0.58, 0.87] |

## Secondary metrics

| comparator | metric | real diff | sim diff | shrink | 95% CI | var ratio | SE ratio | 95% CI |
|---|---|---|---|---|---|---|---|---|
| fugu | rebuffer_ratio | +0.0017 | +0.0012 | 1.477 | [1.27, 1.74] | 1.93 | 1.50 | [1.16, 1.91] |
| fugu | stall_count | +0.3037 | +0.1569 | 1.935 | [1.61, 2.36] | 5.33 | 2.31 | [1.59, 3.24] |
| fugu | longest_stall_s | +0.1712 | +0.1306 | 1.311 | [1.09, 1.62] | 2.22 | 1.51 | [0.80, 2.55] |
| fugu | stalled | +0.0863 | +0.0627 | 1.378 | [1.26, 1.51] | 1.31 | 1.17 | [1.10, 1.25] |
| fugu | p1203 | +1.2567 | +1.2681 | 0.991 | [0.99, 1.00] | 1.06 | 1.01 | [0.96, 1.06] |
| fugu | startup_s | +0.0053 | +0.0000 | n/a | [n/a, n/a] | n/a | n/a | [n/a, n/a] |
| fugu | bitrate_mbps | +3.8214 | +3.7198 | 1.027 | [1.02, 1.03] | 1.12 | 1.06 | [1.04, 1.08] |
| fugu | ssim_db | +0.6071 | +0.5621 | 1.080 | [1.07, 1.09] | 1.24 | 1.11 | [1.04, 1.19] |
| bba | rebuffer_ratio | +0.0017 | +0.0014 | 1.198 | [1.05, 1.40] | 1.16 | 1.14 | [0.98, 1.41] |
| bba | stall_count | +0.3078 | +0.2239 | 1.375 | [1.17, 1.63] | 2.01 | 1.54 | [1.21, 1.96] |
| bba | longest_stall_s | +0.1103 | +0.0965 | 1.143 | [1.01, 1.31] | 1.14 | 1.09 | [0.94, 1.26] |
| bba | stalled | +0.0394 | +0.0361 | 1.090 | [0.97, 1.24] | 1.12 | 1.10 | [1.02, 1.18] |
| bba | p1203 | +0.0032 | +0.0347 | 0.091 | [-0.15, 0.28] | 1.30 | 1.14 | [1.07, 1.22] |
| bba | startup_s | +0.4240 | +0.3525 | 1.203 | [1.17, 1.24] | 1.05 | 1.02 | [1.01, 1.04] |
| bba | bitrate_mbps | +0.4916 | +0.5579 | 0.881 | [0.86, 0.90] | 1.09 | 1.03 | [1.00, 1.05] |
| bba | ssim_db | -0.1398 | -0.0972 | 1.439 | [1.38, 1.50] | 1.47 | 1.28 | [1.16, 1.42] |
| mpc | rebuffer_ratio | +0.0008 | +0.0007 | 1.080 | [0.95, 1.23] | 0.83 | 0.95 | [0.79, 1.16] |
| mpc | stall_count | +0.1445 | +0.1310 | 1.103 | [0.98, 1.24] | 1.10 | 1.06 | [0.93, 1.21] |
| mpc | longest_stall_s | +0.1097 | +0.0993 | 1.104 | [0.98, 1.25] | 0.88 | 0.97 | [0.83, 1.15] |
| mpc | stalled | +0.0755 | +0.0649 | 1.164 | [1.05, 1.29] | 1.19 | 1.10 | [1.02, 1.18] |
| mpc | p1203 | +0.0830 | +0.0306 | 2.715 | [2.37, 3.15] | 1.14 | 1.05 | [0.98, 1.13] |
| mpc | startup_s | +0.0024 | +0.0000 | n/a | [n/a, n/a] | n/a | n/a | [n/a, n/a] |
| mpc | bitrate_mbps | +0.8872 | +0.2419 | 3.667 | [3.47, 3.88] | 1.61 | 1.39 | [1.31, 1.49] |
| mpc | ssim_db | +0.1624 | +0.0217 | 7.482 | [6.15, 9.76] | 1.63 | 1.34 | [1.26, 1.42] |
| robustmpc | rebuffer_ratio | +0.0001 | +0.0001 | 0.855 | [0.26, 1.65] | 1.21 | 1.21 | [0.88, 1.71] |
| robustmpc | stall_count | +0.0033 | +0.0073 | 0.444 | [-0.17, 1.15] | 1.37 | 1.21 | [1.02, 1.43] |
| robustmpc | longest_stall_s | +0.0167 | +0.0180 | 0.926 | [0.35, 1.72] | 1.16 | 1.18 | [0.84, 1.71] |
| robustmpc | stalled | +0.0049 | +0.0065 | 0.750 | [0.20, 1.56] | 1.27 | 1.16 | [1.01, 1.34] |
| robustmpc | p1203 | +0.2597 | +0.0964 | 2.695 | [2.52, 2.90] | 0.93 | 0.99 | [0.94, 1.05] |
| robustmpc | startup_s | +0.0044 | +0.0000 | n/a | [n/a, n/a] | n/a | n/a | [n/a, n/a] |
| robustmpc | bitrate_mbps | +2.1493 | +0.9857 | 2.181 | [2.11, 2.26] | 0.89 | 0.92 | [0.88, 0.96] |
| robustmpc | ssim_db | +0.5278 | +0.1779 | 2.967 | [2.81, 3.14] | 0.93 | 1.02 | [0.95, 1.09] |
| bola | rebuffer_ratio | +0.0001 | +0.0001 | 1.099 | [0.70, 1.60] | 1.46 | 1.23 | [0.97, 1.76] |
| bola | stall_count | +0.0088 | +0.0094 | 0.935 | [0.48, 1.58] | 1.42 | 1.16 | [0.99, 1.38] |
| bola | longest_stall_s | +0.0236 | +0.0226 | 1.045 | [0.64, 1.52] | 1.59 | 1.27 | [1.06, 1.51] |
| bola | stalled | +0.0063 | +0.0073 | 0.861 | [0.39, 1.58] | 1.28 | 1.11 | [0.96, 1.29] |
| bola | p1203 | +0.1711 | +0.0598 | 2.861 | [2.65, 3.11] | 1.09 | 1.02 | [0.96, 1.09] |
| bola | startup_s | +0.0026 | +0.0000 | n/a | [n/a, n/a] | n/a | n/a | [n/a, n/a] |
| bola | bitrate_mbps | +1.3248 | +0.8513 | 1.556 | [1.52, 1.60] | 0.84 | 0.89 | [0.86, 0.92] |
| bola | ssim_db | +0.2990 | +0.1316 | 2.272 | [2.17, 2.38] | 0.94 | 0.93 | [0.88, 0.98] |
| pensieve_puffer | rebuffer_ratio | +0.0012 | +0.0015 | 0.811 | [0.70, 0.94] | 0.57 | 0.73 | [0.60, 0.89] |
| pensieve_puffer | stall_count | +0.2663 | +0.3271 | 0.814 | [0.70, 0.95] | 0.63 | 0.78 | [0.62, 0.94] |
| pensieve_puffer | longest_stall_s | +0.1121 | +0.1155 | 0.971 | [0.82, 1.14] | 0.55 | 0.80 | [0.60, 1.15] |
| pensieve_puffer | stalled | +0.0616 | +0.0612 | 1.007 | [0.91, 1.12] | 1.01 | 1.01 | [0.94, 1.09] |
| pensieve_puffer | p1203 | +0.1416 | +0.0868 | 1.632 | [1.49, 1.80] | 0.75 | 0.80 | [0.72, 0.87] |
| pensieve_puffer | startup_s | +0.0129 | +0.1044 | 0.124 | [0.07, 0.18] | 3.08 | 1.60 | [1.19, 2.22] |
| pensieve_puffer | bitrate_mbps | +0.4271 | +0.2371 | 1.801 | [1.69, 1.93] | 0.74 | 0.83 | [0.79, 0.87] |
| pensieve_puffer | ssim_db | +0.1385 | -0.0291 | -4.763 | [-7.65, -3.37] | 0.74 | 0.82 | [0.78, 0.86] |

Design effect of the real qoe_lin diffs (clustered SE^2 / iid SE^2): 1.25 to 1.52 over the six comparators (RP13: 4900 windows in 3142 recordings = 1.56 windows per recording).
